# Release

Creates a GitHub release and tag from the package version in `recipe.yaml`. Skips versions that already have a release.

Alpha, beta and release candidate versions such as `1.3.0a1`, `1.3.0b2` and `1.3.0rc1` are marked as prereleases.

## Example

```yaml
on:
  pull_request:
  push:
    branches: [main]

jobs:
  library:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: RaidZeroLib/ci/build-package@v2

  release:
    needs: [library]
    if: github.event_name == 'push'
    concurrency: release
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v7
      - uses: RaidZeroLib/ci/release@v2
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `recipe` | `recipe` | Folder with the `recipe.yaml` |

## Outputs

| Output | Description |
| --- | --- |
| `version` | Package version from the recipe, such as `0.1.3`. |
| `tag` | Git tag for that version, such as `v0.1.3`. |
| `created` | `true` if this run created the release, `false` if it already existed. |
