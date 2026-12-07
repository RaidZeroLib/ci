# Setup PROS

Installs the PROS CLI and Arm GNU toolchain on GitHub-hosted Linux x64 runners, caches the toolchain, and adds both
tools to `PATH` for the rest of the job. Self-hosted runners also need `gh`, `curl`, `unzip`, `tar`, and `python3`.

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/setup-pros@v1
  - run: pros make --verbose
```

## Inputs

| Input | Default | How to pin |
| --- | --- | --- |
| `pros_cli_version` | Latest PROS CLI release | Pass the exact tag from [PROS CLI releases](https://github.com/purduesigbots/pros-cli/releases). |
| `arm_toolchain_version` | Latest version from [PROS toolchain releases](https://github.com/purduesigbots/toolchain/releases) | Pass the Arm release version, such as `14.3.rel1`. The equivalent PROS version `14.3.1` is also accepted. |

## Outputs

Both resolved versions are available as outputs under the same names as the inputs:

```yaml
  - uses: RaidZeroLib/ci/setup-pros@v1
    id: pros
  - run: echo "Built with PROS CLI ${{ steps.pros.outputs.pros_cli_version }}"
```
