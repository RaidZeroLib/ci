# Cache PROS

Caches the PROS kernel and LVGL that `pros` downloads the first time a project configures. The cache is kept for
the `pros` version in the project's `pixi.lock`, so changing other dependencies keeps it. A project without `pros`
caches nothing.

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
| `lockfile` | `pixi.lock` | The project's `pixi.lock` |
