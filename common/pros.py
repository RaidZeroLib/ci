"""PROS helpers shared by the actions: version checks, required tools, commands and template metadata."""

import json
import re
import shutil
import subprocess
import zipfile
from dataclasses import dataclass
from pathlib import Path

from common.github import action_name, fail

# PROS parses template and kernel versions with semantic_version, which needs a full semantic version.
SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?")


@dataclass
class Template:
    path: Path
    name: str
    version: str
    target: str
    supported_kernels: str

    @property
    def identifier(self) -> str:
        return f"{self.name}@{self.version}"


def require_tools() -> None:
    """Fail unless the PROS CLI and Arm toolchain are on PATH."""
    missing = [tool for tool in ("pros", "arm-none-eabi-gcc") if shutil.which(tool) is None]
    if missing:
        fail(
            f"{', '.join(missing)} not found on PATH. {action_name()} needs the PROS CLI and Arm toolchain: "
            "add RaidZeroLib/ci/setup-pros before this step."
        )


def run(command: list[str], cwd: Path, what: str) -> None:
    """Run a command with its output in the log, and fail naming what went wrong if it exits nonzero."""
    print(f"$ {' '.join(command)}", flush=True)
    if subprocess.run(command, cwd=cwd).returncode != 0:
        fail(f"{what} failed. See the step log for details.")


def read_template(path: Path) -> Template:
    """Read a template zip's metadata from the template.pros inside it."""
    if not path.is_file():
        fail(f"Template {str(path)!r} does not exist.")
    try:
        with zipfile.ZipFile(path) as archive:
            state = json.loads(archive.read("template.pros"))["py/state"]
        return Template(
            path=path,
            name=state["name"],
            version=state["version"],
            target=state.get("target") or "v5",
            supported_kernels=state.get("supported_kernels") or "",
        )
    except (KeyError, ValueError, zipfile.BadZipFile) as error:
        fail(f"{path.name} is not a PROS template zip: {error}")
