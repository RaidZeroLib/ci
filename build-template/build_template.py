"""Build a PROS template with pros make template."""

import os
from pathlib import Path

from common.github import fail, run_action, set_outputs
from common.pros import SEMVER, read_template, require_tools, run


def read_inputs() -> tuple[Path, str]:
    require_tools()

    project = Path(os.environ["BUILD_TEMPLATE_WORKING_DIRECTORY"] or ".").resolve()
    if not (project / "project.pros").is_file():
        fail(f"{project} is not a PROS project (no project.pros). Set working-directory to the project folder.")

    version = os.environ["BUILD_TEMPLATE_VERSION"].strip()
    if version and not SEMVER.fullmatch(version):
        hint = " Drop the leading v." if version.startswith("v") else ""
        fail(f"version must be a semantic version such as 1.2.0 or 0.0.0-pr.42.7, got {version!r}.{hint}")

    return project, version


def build(project: Path, version: str) -> Path:
    # make template rewrites <name>@<version>.zip in the project root. Compare before and after so a zip
    # left over from an earlier build is never picked up.
    before = {zip_file: zip_file.stat().st_mtime_ns for zip_file in project.glob("*@*.zip")}
    command = ["pros", "make", "template"]
    if version:
        command.append(f"VERSION={version}")
    run(command, project, "pros make template")

    built = [zip_file for zip_file in project.glob("*@*.zip") if before.get(zip_file) != zip_file.stat().st_mtime_ns]
    if len(built) != 1:
        fail(f"Expected pros make template to write one <name>@<version>.zip, found {[p.name for p in built]}.")
    return built[0]


def main() -> None:
    project, version = read_inputs()
    template = read_template(build(project, version))
    if version and template.version != version:
        fail(f"Asked for version {version}, but the template was built as {template.version}.")
    print(f"Built {template.path}")
    set_outputs(path=template.path, name=template.name, version=template.version)


if __name__ == "__main__":
    run_action(main)
