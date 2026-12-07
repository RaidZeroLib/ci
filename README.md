# RaidZeroLib CI

Composable GitHub Actions for PROS projects.

## Actions

| Action | Description |
| --- | --- |
| [`setup-pros`](setup-pros/README.md) | Install the PROS CLI and Arm GNU toolchain on Linux x64. |
| [`build-template`](build-template/README.md) | Build a PROS template with `pros make template`. |
| [`verify-template`](verify-template/README.md) | Check that a PROS template applies to and builds in a new project. |

## Versioning

Reference an action as `RaidZeroLib/ci/<action>@<ref>`. Tags cover every action in the repository. Use a full tag
such as `v1.0.0` for a fixed release, or `v1` for compatible updates.

## Development and releases

The lint workflow runs actionlint and ruff.

Each action has a `<action> test` workflow in `.github/workflows/<action>-test.yml`. It runs on pull requests that
change the action's directory, or from the Actions tab.

To release, tag a tested commit as `vX.Y.Z` and move the major tag to it:

```sh
git tag v1.2.0 && git tag -f v1 v1.2.0
git push origin v1.2.0 && git push -f origin v1
```
