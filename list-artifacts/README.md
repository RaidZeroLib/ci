# List artifacts

Lists artifacts and download links for the current workflow run.
When triggered by `workflow_run`, it lists artifacts from the run that triggered the workflow.

## Example

Replace `Build` with the name of the workflow that uploads the artifacts.

```yaml
on:
  workflow_run:
    workflows: [Build]
    types: [completed]

jobs:
  preview:
    runs-on: ubuntu-latest
    permissions:
      actions: read
      pull-requests: read
    steps:
      - uses: RaidZeroLib/ci/list-artifacts@v2
        id: build
      - if: steps.build.outputs.pr
        env:
          ARTIFACTS: ${{ steps.build.outputs.artifacts }}
        run: jq -r '.[] | select(.expired == false) | .url' <<< "$ARTIFACTS"
```

## Outputs

| Output | Description |
| --- | --- |
| `pr` | Pull request number, or an empty string if no single pull request matches the workflow run. |
| `sha` | Head commit of the workflow run. |
| `run-url` | Link to the workflow run. |
| `artifacts` | JSON array of objects with `id`, `name`, `url`, `expires_at` and `expired`. |
