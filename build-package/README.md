# Build package

Builds a recipe's packages, such as a library's or a tool's, with rattler-build, which also runs the recipe's tests.
Compiler errors and warnings show as annotations on the lines they are about.

It uploads the packages as an artifact that is a channel named after the recipe, where it came from and the run 
(e.g. `raidzerolib-packages-pr12-57`).

Needs only pixi, which it sets up. When the repository's `pixi.lock` has `rz-pros`, it also caches the PROS kernel and
LVGL that `rz-pros` downloads, with [`cache-rz-pros`](../cache-rz-pros/README.md).

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-package@v1
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `recipe` | `recipe` | Folder with the `recipe.yaml` |
| `channels` | RaidZeroLib's channel, then conda-forge | Channels the recipe's dependencies come from, in order, separated by spaces |
| `rattler-build-version` | `0.81.*` | rattler-build version to build with |
