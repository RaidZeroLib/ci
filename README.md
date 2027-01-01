# RaidZeroLib CI

Composable GitHub Actions for V5 projects and libraries built with Pixi.

## Actions

| Action | Description | Target runners |
| --- | --- | --- |
| [`setup-v5`](setup-v5/README.md) | Install Pixi and the V5 CLI for custom workflows. | Linux x64/ARM64, macOS ARM64, Windows x64 |
| [`cache-pros`](cache-pros/README.md) | Cache PROS downloads for custom build workflows. | Linux x64/ARM64, macOS ARM64, Windows x64 |
| [`build-program`](build-program/README.md) | Build a V5 program. | Linux x64/ARM64, macOS ARM64, Windows x64 |
| [`build-package`](build-package/README.md) | Build and test a recipe's packages. | Linux x64/ARM64, macOS ARM64, Windows x64 |
| [`list-artifacts`](list-artifacts/README.md) | List a workflow run's artifacts and identify its pull request. | Linux x64 |
| [`preview-v5`](preview-v5/README.md) | Preview V5 programs and library channels on pull requests. | Linux x64 |
| [`release`](release/README.md) | Tag and make a GitHub release of a recipe's new version. | Linux x64 |

## Versioning

Reference an action as `RaidZeroLib/ci/<action>@<ref>`.
Tags cover every action in the repository.
Use a full tag such as `v2.0.2` for a fixed release, or `v2` for compatible updates.

## Development and releases

Use `pixi run format` to format the repo and `pixi run lint` to check your changes.

Checks and integration tests run as GitHub Actions workflows in [`.github/workflows/`](.github/workflows/).

To release, tag a tested commit as `vX.Y.Z` or create the release on GitHub.
The release workflow then moves the major tag, such as `v2`, to that commit.

```sh
git tag v2.1.0 && git push origin v2.1.0
```
