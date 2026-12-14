# Build program

Builds a V5 program with `pixi run build` and uploads its `.bin` and `.elf` as an artifact, named after where it came
from and the run, such as `RaidZeroLib-program-pr12-57`. Compiler errors and warnings show as annotations on the lines
they are about.

Needs only pixi, which it sets up. When the project uses `rz-pros`, it also caches the PROS kernel and LVGL that
`rz-pros` downloads, with [`cache-rz-pros`](../cache-rz-pros/README.md).

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-program@v1
```

The project's `build` task must leave the program in `build/<preset>/`, as the templates' presets do.

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `upload-artifact` | `true` | Upload the `.bin` and `.elf`. |
