"""Install the PROS tools used by the setup-pros composite action."""

import argparse
import os
import platform
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp

CLI_REPOSITORY = "purduesigbots/pros-cli"
TOOLCHAIN_REPOSITORY = "purduesigbots/toolchain"
COMPILER = Path("bin", "arm-none-eabi-gcc")


def latest_release(repository: str) -> str:
    return subprocess.check_output(
        ["gh", "api", f"repos/{repository}/releases/latest", "--jq", ".tag_name"], text=True
    ).strip()


def append_environment_file(name: str, *lines: object) -> None:
    with Path(os.environ[name]).open("a", encoding="utf-8") as output:
        output.writelines(f"{line}\n" for line in lines)


def resolve_versions() -> None:
    cli_version = os.environ.get("PROS_CLI_VERSION") or latest_release(CLI_REPOSITORY)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", cli_version):
        sys.exit(f"Expected an exact PROS CLI release tag, got {cli_version!r}.")

    requested = os.environ.get("ARM_TOOLCHAIN_VERSION") or latest_release(TOOLCHAIN_REPOSITORY)
    # PROS may publish 14.3.1 while the Arm archive uses 14.3.rel1.
    arm_version = re.sub(r"\.(?:rel)?([0-9]+)$", r".rel\1", requested)
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.rel[0-9]+", arm_version):
        sys.exit(f"Expected an Arm GNU toolchain version such as 14.3.rel1, got {requested!r}.")

    print(f"PROS CLI: {cli_version}")
    print(f"Arm GNU toolchain: {arm_version}")
    append_environment_file(
        "GITHUB_OUTPUT",
        f"pros_cli_version={cli_version}",
        f"arm_toolchain_version={arm_version}",
        f"toolchain_dir={Path.home() / '.cache' / 'setup-pros' / f'arm-{arm_version}'}",
    )


def install_cli() -> None:
    install_dir = Path(mkdtemp(prefix="pros-cli.", dir=os.environ["RUNNER_TEMP"]))
    archive = install_dir / "pros.zip"
    subprocess.run(
        [
            "gh",
            "release",
            "download",
            os.environ["PROS_CLI_VERSION"],
            "--repo",
            CLI_REPOSITORY,
            "--pattern",
            "*-lin-64bit.zip",
            "--output",
            archive,
        ],
        check=True,
    )
    subprocess.run(["unzip", "-q", archive, "-d", install_dir], check=True)
    archive.unlink()
    # Zip archives drop the executable bit.
    for executable in [install_dir / "pros", *install_dir.glob("intercept-*")]:
        executable.chmod(executable.stat().st_mode | 0o111)
    append_environment_file("GITHUB_PATH", install_dir)


def install_toolchain() -> None:
    install_dir = Path(os.environ["TOOLCHAIN_DIR"])
    cached = os.access(install_dir / COMPILER, os.X_OK)
    if not cached:
        download_toolchain(os.environ["ARM_VERSION"], install_dir)
    append_environment_file("GITHUB_PATH", install_dir / "bin")


def download_toolchain(arm_version: str, install_dir: Path) -> None:
    url = (
        f"https://developer.arm.com/-/media/Files/downloads/gnu/{arm_version}/binrel/"
        f"arm-gnu-toolchain-{arm_version}-x86_64-arm-none-eabi.tar.xz"
    )
    install_dir.parent.mkdir(parents=True, exist_ok=True)
    # Stage on the same filesystem so the rename is atomic. No partial installs get cached.
    with TemporaryDirectory(prefix="arm.", dir=install_dir.parent) as staging:
        archive = Path(staging, "arm.tar.xz")
        extracted = Path(staging, "toolchain")
        extracted.mkdir()
        subprocess.run(
            ["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "3", "--output", archive, url],
            check=True,
        )
        subprocess.run(["tar", "-xJf", archive, "-C", extracted, "--strip-components=1"], check=True)
        if not os.access(extracted / COMPILER, os.X_OK):
            sys.exit("The Arm toolchain archive did not contain an executable GCC.")
        extracted.rename(install_dir)


COMMANDS = {
    "resolve": resolve_versions,
    "install-cli": install_cli,
    "install-toolchain": install_toolchain,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=COMMANDS)
    args = parser.parse_args()

    if (platform.system(), platform.machine()) != ("Linux", "x86_64"):
        sys.exit("setup-pros requires Linux x64.")

    try:
        COMMANDS[args.command]()
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"setup-pros: {error}")


if __name__ == "__main__":
    main()
