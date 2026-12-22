# Setup V5

Makes `pixi` and `pixi v5` available to subsequent steps in the job.

## Example

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/setup-v5@v2
  - run: pixi v5 programs
  - run: pixi v5 build competition
```
