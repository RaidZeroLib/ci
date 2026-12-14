# Comment artifacts

Posts one comment on a pull request with download links and expiration dates for each build artifact. Later builds
update the same comment.

The comment also explains how to upload a program from [`build-program`](../build-program/README.md) to a brain or try
packages from [`build-library`](../build-library/README.md) in a project.

## Setup

Pull requests from forks get a read-only token. To support forks, use a separate `workflow_run` workflow to post the
comment after a successful build. It reads artifact metadata without checking out the pull request's code or downloading
the artifacts.

### 1. Cancel older builds

Add `concurrency` to your existing build workflow so an older build can't finish late and overwrite the comment for a
newer build.

```yaml
name: Build

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

### 2. Add a comment workflow

Create `.github/workflows/comment.yml` on your default branch. In `workflows`, use the build workflow's `name`
(here, `Build`). The action takes no inputs and needs no checkout.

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
      actions: read
      pull-requests: write
    steps:
      - uses: RaidZeroLib/ci/comment-artifacts@v1
```
