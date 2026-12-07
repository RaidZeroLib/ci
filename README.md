# RaidZeroLib CI

Composable GitHub Actions for PROS projects.

## Actions

| Action | Description |
| --- | --- |
| [`setup-pros`](setup-pros/README.md) | Install the PROS CLI and Arm GNU toolchain on Linux x64. |

## Versioning

Reference an action as `RaidZeroLib/ci/<action>@<ref>`. Tags cover every action in the repository. Use a full tag
such as `v1.0.0` for a fixed release, or `v1` for compatible updates.

## Development and releases

The lint workflow runs actionlint and ruff.

Each action has a `<action> test` workflow in `.github/workflows/<action>-test.yml`. It runs on pull requests that
change the action's directory, or from the Actions tab.

### Shared code

Code shared by the actions lives in `common/`. Each action should:

- Run its script with `PYTHONPATH="$GITHUB_ACTION_PATH/.."` so it can import from `common/`.
- List `common/**` in its test workflow's path filters, so its tests run when `common/` changes.

A workflow that uses an action downloads the whole repository at that ref, so `common/` always matches the action's
version.

To release, tag a tested commit as `vX.Y.Z` and move the major tag to it:

```sh
git tag v1.2.0 && git tag -f v1 v1.2.0
git push origin v1.2.0 && git push -f origin v1
```
