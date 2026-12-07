"""Check that a PROS template applies to and builds in a new project."""

import json
import os
import re
import shutil
from pathlib import Path
from tempfile import mkdtemp

from common.github import fail, group, run_action, set_outputs
from common.pros import SEMVER, Template, read_template, require_tools, run

# Ranges whose lowest allowed version is the version itself. pros make template writes ^<project kernel>.
LOWER_BOUND = re.compile(r"(?:\^|~|>=|==)?\s*([0-9]+\.[0-9]+\.[0-9]+)")


def resolve_kernel(requested: str, template: Template) -> str:
    if requested:
        if requested != "latest" and not SEMVER.fullmatch(requested):
            fail(f"kernel must be a kernel version such as 4.2.3, or latest, got {requested!r}.")
        return requested
    # Default to the oldest kernel the template claims to support. That is the kernel it was built against, so a
    # new PROS release cannot change the result for an unchanged template.
    match = LOWER_BOUND.fullmatch(template.supported_kernels.strip())
    if not match:
        fail(
            f"Cannot pick a kernel from supported_kernels {template.supported_kernels!r} in {template.path.name}. "
            "Set kernel to a version or latest."
        )
    return match.group(1)


def read_inputs() -> tuple[Template, Path, list[str], str]:
    require_tools()

    template_input = os.environ["VERIFY_TEMPLATE_TEMPLATE"].strip()
    if not template_input:
        fail("template is required: pass the path to a template zip, such as build-template's path output.")
    template = read_template(Path(template_input).resolve())

    root = Path(os.environ["VERIFY_TEMPLATE_WORKING_DIRECTORY"] or ".").resolve()
    if not root.is_dir():
        fail(f"working-directory {str(root)!r} does not exist.")
    files = [line.strip() for line in os.environ["VERIFY_TEMPLATE_FILES"].splitlines() if line.strip()]
    for name in files:
        path = (root / name).resolve()
        if not path.is_relative_to(root):
            fail(f"files entry {name!r} is outside {root}.")
        if not path.is_file():
            fail(f"files entry {name!r} does not exist in {root}.")

    kernel = resolve_kernel(os.environ["VERIFY_TEMPLATE_KERNEL"].strip(), template)
    return template, root, files, kernel


def project_templates(project: Path) -> dict:
    return json.loads((project / "project.pros").read_text(encoding="utf-8"))["py/state"].get("templates", {})


def verify(template: Template, root: Path, files: list[str], kernel: str) -> str:
    project = Path(mkdtemp(prefix="verify-template.", dir=os.environ["RUNNER_TEMP"])) / "verify"

    with group(f"Create a project with kernel {kernel}"):
        run(
            ["pros", "conduct", "new-project", str(project), template.target, kernel],
            project.parent,
            f"Creating a project with kernel {kernel}",
        )
    # pros conduct can exit 0 after an error, so check each result instead of the exit code.
    if not (project / "project.pros").is_file():
        fail(f"Could not create a project with kernel {kernel}. See the step log for details.")
    used_kernel = project_templates(project).get("kernel", {}).get("version", "")
    print(f"The project uses kernel {used_kernel}")

    with group(f"Apply {template.identifier}"):
        run(["pros", "conduct", "fetch", str(template.path)], project, "pros conduct fetch")
        run(["pros", "conduct", "apply", template.identifier], project, "pros conduct apply")
    if project_templates(project).get(template.name, {}).get("version") != template.version:
        fail(
            f"{template.identifier} was not applied to a project with kernel {used_kernel} "
            f"(it supports kernels {template.supported_kernels or 'any'}). See the step log for details."
        )

    for file in files:
        destination = project / file
        destination.parent.mkdir(parents=True, exist_ok=True)
        # Plain copy, not copy2: a copied file keeping an old mtime looks older than the objects new-project
        # already built, and make would skip it.
        shutil.copyfile(root / file, destination)
        print(f"Copied {file}")

    with group("Build the project"):
        run(["pros", "make", "clean"], project, "pros make clean")
        run(["pros", "make"], project, f"Building a project with {template.identifier} applied")

    print(f"{template.identifier} applies to a new project with kernel {used_kernel} and builds.")
    return used_kernel


def main() -> None:
    template, root, files, kernel = read_inputs()
    set_outputs(kernel=verify(template, root, files, kernel))


if __name__ == "__main__":
    run_action(main)
