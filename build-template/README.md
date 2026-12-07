# Build Template

Builds a PROS template with `pros make template` and reports where the zip is. To check that the template installs
and builds in a new project, follow it with [`verify-template`](../verify-template/README.md). Uploading, releasing,
and commenting are separate steps too; see the example below.

Requires the PROS CLI and Arm toolchain on `PATH`, so run [`setup-pros`](../setup-pros/README.md) first.

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/setup-pros@v1
  - uses: RaidZeroLib/ci/build-template@v1
    id: template
    with:
      version: 1.2.0
  - run: echo "Built ${{ steps.template.outputs.path }}"
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `working-directory` | `.` | Folder that contains the PROS project. |
| `version` | `VERSION` in the Makefile | Passed to make as `VERSION`. Must be a semantic version, such as `1.2.0` or `0.0.0-pr.42.7`, without a leading `v`. |

## Outputs

| Output | Description |
| --- | --- |
| `path` | Absolute path to the template zip |
| `name` | Template name, read from the built template |
| `version` | Template version, read from the built template |

## Example: PR builds, releases and a download link

Give PR builds a pre-release version that increases with every run. PROS skips pre-releases unless they are asked for
by exact version, so a PR build never replaces a release on upgrade.

```yaml
on:
  push:
    branches: [main]
    tags: ['v*']
  pull_request:

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: write       # gh release create
      pull-requests: write  # PR comment
    steps:
      - uses: actions/checkout@v7
      - uses: RaidZeroLib/ci/setup-pros@v1

      - name: Template version
        id: version
        env:
          PR: ${{ github.event.number }}
        run: |
          case "$GITHUB_EVENT_NAME:$GITHUB_REF_TYPE" in
            pull_request:*) echo "version=0.0.0-pr.$PR.$GITHUB_RUN_NUMBER" ;;
            *:tag)          echo "version=${GITHUB_REF_NAME#v}" ;;
          esac >> "$GITHUB_OUTPUT"

      - uses: RaidZeroLib/ci/build-template@v1
        id: template
        with:
          version: ${{ steps.version.outputs.version }}

      - uses: RaidZeroLib/ci/verify-template@v1
        with:
          template: ${{ steps.template.outputs.path }}
          files: src/main.cpp

      - uses: actions/upload-artifact@v7
        id: upload
        if: github.event_name == 'pull_request'
        with:
          path: ${{ steps.template.outputs.path }}
          archive: false
          retention-days: 14

      - name: Comment template link
        if: github.event_name == 'pull_request'
        continue-on-error: true  # PRs from forks get a read-only token
        env:
          GH_TOKEN: ${{ github.token }}
          PR: ${{ github.event.number }}
          URL: ${{ steps.upload.outputs.artifact-url }}
          TEMPLATE: ${{ steps.template.outputs.name }}@${{ steps.template.outputs.version }}
          SHA: ${{ github.event.pull_request.head.sha }}
        run: |
          gh pr comment "$PR" --edit-last --create-if-none --body "\
          **Template for ${SHA::7}:** [$TEMPLATE.zip]($URL)
          \`pros c fetch $TEMPLATE.zip && pros c apply $TEMPLATE\`"

      - name: Release
        if: github.ref_type == 'tag'
        env:
          GH_TOKEN: ${{ github.token }}
          TEMPLATE_PATH: ${{ steps.template.outputs.path }}
        run: gh release create "$GITHUB_REF_NAME" "$TEMPLATE_PATH" --generate-notes
```

`archive: false` uploads the zip itself rather than a zip containing it, so the link downloads a file that
`pros c fetch` accepts. The artifact link requires a GitHub login.
