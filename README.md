# RaidZeroLib CI

Composable GitHub Actions for V5 projects and libraries built with pixi.

## Actions

| Action | Description |
| --- | --- |
| [`cache-rz-pros`](cache-rz-pros/README.md) | Cache the PROS kernel and LVGL that `rz-pros` downloads, for jobs that don't use `build-program`. |
| [`build-program`](build-program/README.md) | Build a V5 program, and upload its `.bin` and `.elf` to try. |
| [`build-library`](build-library/README.md) | Build a library's packages from its recipe and run its tests, and upload them to try. |
| [`comment-artifacts`](comment-artifacts/README.md) | Comment on a pull request with how to try what its run uploaded. |
| [`release`](release/README.md) | Tag and make a GitHub release of a recipe's new version. |

## Versioning

Reference an action as `RaidZeroLib/ci/<action>@<ref>`. Tags cover every action in the repository. Use a full tag
such as `v1.0.0` for a fixed release, or `v1` for compatible updates.

## Development and releases

`pixi run lint` checks the workflows with actionlint and the shell in workflows and actions with shuck. The lint
workflow runs it on pushes and pull requests.

Each action has a `<action> test` workflow in `.github/workflows/<action>-test.yml`. It runs on pull requests that
change the action's directory, or from the Actions tab.

To release, tag a tested commit as `vX.Y.Z` or create the release on GitHub. The release workflow then moves the major
tag, such as `v1`, to it.

```sh
git tag v1.2.0 && git push origin v1.2.0
```
