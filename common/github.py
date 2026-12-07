"""Talk to the GitHub Actions runner: error annotations, log groups, step outputs and PATH."""

import os
import subprocess
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import NoReturn


def action_name() -> str:
    """Name of the running action: the folder its script is in, such as setup-pros."""
    return Path(sys.argv[0]).resolve().parent.name


def _escape(message: str) -> str:
    # Workflow commands end at a newline, so encode the characters the runner decodes.
    return message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def fail(message: str) -> NoReturn:
    """Stop the action with an error.

    The message becomes an annotation, shown on the run summary and the pull request checks instead of only in the log.
    """
    print(f"::error title={action_name()}::{_escape(message)}", flush=True)
    sys.exit(1)


@contextmanager
def group(title: str) -> Iterator[None]:
    """Fold the log lines printed inside the block under a title."""
    print(f"::group::{_escape(title)}", flush=True)
    try:
        yield
    finally:
        print("::endgroup::", flush=True)


def _append(variable: str, lines: list[str]) -> None:
    with Path(os.environ[variable]).open("a", encoding="utf-8") as file:
        file.writelines(f"{line}\n" for line in lines)


def set_outputs(**outputs: object) -> None:
    """Set step outputs. Values must be single lines."""
    lines = []
    for name, value in outputs.items():
        text = str(value)
        if "\n" in text or "\r" in text:
            raise ValueError(f"Output {name} must be a single line.")
        lines.append(f"{name}={text}")
    _append("GITHUB_OUTPUT", lines)


def add_path(directory: Path) -> None:
    """Put a directory on PATH for the following steps of the job."""
    _append("GITHUB_PATH", [str(directory)])


def run_action(main: Callable[[], None]) -> None:
    """Run an action's main function, turning file and subprocess errors into an error annotation."""
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        fail(str(error))
