# Build program

Builds a V5 program with `pixi run -e <environment> v5-cmake build` and uploads its `.bin` and `.elf` as an artifact, named after where it came
from and the run, such as `RaidZeroLib-program-pr12-57`. Compiler errors and warnings show as annotations on the lines
they are about.

Needs only pixi, which it sets up. When the project uses `rz-pros`, it also caches the PROS kernel and LVGL that
`rz-pros` downloads, with [`cache-rz-pros`](../cache-rz-pros/README.md).

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-program@v1
    with:
      environment: pros
```

The selected Pixi environment must contain `v5-cmake` and a V5 toolchain. Program artifacts are written to
`build/<environment>/programs/`.

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `environment` | Required | The Pixi environment containing the V5 toolchain. |
| `upload-artifact` | `true` | Upload the `.bin` and `.elf`. |
