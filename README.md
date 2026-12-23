# RaidZeroLib CI

Composable GitHub Actions for V5 projects and libraries built with Pixi.

## Actions

| Action | Description |
| --- | --- |
| [`setup-v5`](setup-v5/README.md) | Install Pixi and the V5 CLI for custom workflows. |
| [`cache-pros`](cache-pros/README.md) | Cache PROS downloads for custom build workflows. |
| [`build-program`](build-program/README.md) | Build a V5 program, and upload its `.bin` and `.elf` to try. |
| [`build-package`](build-package/README.md) | Build a recipe's packages and run its tests, and upload them to try. |
| [`list-artifacts`](list-artifacts/README.md) | Find the pull request and artifact links for a custom preview. |
| [`preview-v5`](preview-v5/README.md) | Preview V5 programs and library channels on pull requests. |
| [`release`](release/README.md) | Tag and make a GitHub release of a recipe's new version. |

## Versioning

Reference an action as `RaidZeroLib/ci/<action>@<ref>`. Tags cover every action in the repository. Use a full tag such
as `v1.0.0` for a fixed release, or `v1` for compatible updates.

## Development and releases

`pixi run lint` checks the workflows with actionlint and the shell in workflows and actions with shuck. The lint
workflow runs it on pushes and pull requests.

Integration tests run as GitHub Actions workflows in [`.github/workflows/`](.github/workflows/).

To release, tag a tested commit as `vX.Y.Z` or create the release on GitHub. The release workflow then moves the major
tag, such as `v1`, to it.

```sh
git tag v1.2.0 && git push origin v1.2.0
```
