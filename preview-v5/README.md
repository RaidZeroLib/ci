# Preview V5

Posts a pull request comment with download links and instructions for trying programs and packages.
Later builds update the same comment.

## Example

Replace `Build` with the name of your build workflow.

```yaml
name: Comment

on:
  workflow_run:
    workflows: [Build]
    types: [completed]

jobs:
  comment:
    if: >-
      github.event.workflow_run.event == 'pull_request' &&
      github.event.workflow_run.conclusion == 'success'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      actions: read
      pull-requests: write
    steps:
      - uses: RaidZeroLib/ci/preview-v5@v2
```
