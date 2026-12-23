# Cache PROS

Caches the PROS kernel and LVGL downloads based on the `pros` package in `pixi.lock`. Skips caching if the lockfile has
no `pros` package.

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: prefix-dev/setup-pixi@v0.11.3
    with:
      cache: true
  - uses: RaidZeroLib/ci/cache-pros@v2
  - run: pixi run -e pros v5-cmake build
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `lockfile` | `pixi.lock` | Path to the Pixi lockfile. |
