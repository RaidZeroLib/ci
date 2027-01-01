# Build program

Builds a registered V5 program and optionally uploads its `.bin` and `.elf` files.

- Pull request builds use `v5-program-<program>-<os>-<arch>-pr<number>-<run-number>`.
- Other builds use `v5-program-<program>-<os>-<arch>-<branch-or-tag>-<run-number>`.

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
