# Release

Tags and makes a GitHub release whenever the package version in a recipe has been updated.

A version ending in an alpha, beta or release candidate number, such as `1.3.0a1`, `1.3.0b2` or `1.3.0rc1`, is a
prerelease. Its GitHub release is marked as one and the registry publishes it to `raidzerolib-beta`.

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
      - uses: RaidZeroLib/ci/build-library@v1

  release:
    needs: [library]
    if: github.event_name == 'push'
    concurrency: release
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v7
      - uses: RaidZeroLib/ci/release@v1
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `recipe` | `recipe` | Folder with the `recipe.yaml` |
