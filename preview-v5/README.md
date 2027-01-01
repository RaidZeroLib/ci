# Preview V5

Posts a pull request comment with download links and instructions for trying programs and packages.
Later builds update the same comment.

## Matrix builds

The preview shows a **Download** link for a program or recipe with one artifact.
If multiple runners upload the same program or recipe, each link shows the runner's OS and architecture.

For V5 programs and `noarch` packages, one download is usually enough.
To build on every runner but upload from just one, set `upload-artifact` on [build-program](../build-program/README.md) or [build-package](../build-package/README.md) in your build workflow.

```yaml
with:
  upload-artifact: ${{ matrix.os == 'ubuntu-24.04' }}
```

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
