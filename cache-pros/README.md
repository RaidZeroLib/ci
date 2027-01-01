# Cache PROS

Caches the PROS kernel and LVGL downloads.
The cache key comes from the `pros` builds in `pixi.lock`.
If the lockfile has no `pros` package, the action skips caching.

The action requires Python 3.8 or newer as `python3`.
Standard GitHub hosted Ubuntu, macOS, and Windows runners include it by default.

## Cache directory

If `XDG_CACHE_HOME` is set and nonempty, PROS uses `$XDG_CACHE_HOME/v5/pros` on all platforms.

| Platform | Default directory |
| --- | --- |
| Linux | `$HOME/.cache/v5/pros` |
| macOS | `$HOME/Library/Caches/v5/pros` |
| Windows | `%LOCALAPPDATA%\v5\pros` |

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: prefix-dev/setup-pixi@v0.11.4
  - uses: RaidZeroLib/ci/cache-pros@v2
  - run: pixi run -e pros v5-cmake build
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `lockfile` | `pixi.lock` | Path to the Pixi lockfile. |
