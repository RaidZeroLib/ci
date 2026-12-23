# Build package

Builds and tests a package recipe and optionally uploads the resulting Pixi channel.

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-package@v2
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
