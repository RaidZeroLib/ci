# Build program

Builds a registered V5 program and optionally uploads its `.bin` and `.elf` files.

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/build-program@v2
    with:
      program: competition
  - uses: RaidZeroLib/ci/build-program@v2
    with:
      program: skills
      upload-artifact: false
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `program` | Required | Program name in `pixi.toml`. |
| `upload-artifact` | `true` | Upload the BIN and ELF. |

## Outputs

| Output | Description |
| --- | --- |
| `bin` | Project relative path to the BIN. |
| `elf` | Project relative path to the ELF. |
