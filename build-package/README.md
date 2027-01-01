# Build package

Builds and tests a package recipe and optionally uploads the resulting Pixi channel.

- Pull request builds use `v5-package-<recipe-name>-<os>-<arch>-pr<number>-<run-number>`.
- Other builds use `v5-package-<recipe-name>-<os>-<arch>-<branch-or-tag>-<run-number>`.

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-package@v3
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `recipe` | `recipe` | Folder with the `recipe.yaml` |
| `channels` | RaidZeroLib's channel, then conda-forge | Channels the recipe's dependencies come from, in order, separated by spaces |
| `upload-artifact` | `true` | Upload the channel. |

## Outputs

| Output | Description |
| --- | --- |
| `output-dir` | Project relative path to the built Pixi channel. |
