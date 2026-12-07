# Verify Template

Checks a PROS template the way a user installs it: creates a new project, fetches and applies the template, and builds
the project. It catches templates that do not apply, headers missing from `TEMPLATE_FILES`, and code that no longer
compiles against the packaged headers.

Works with any template zip, such as the output of [`build-template`](../build-template/README.md), a release asset, or
a downloaded artifact. Requires the PROS CLI and Arm toolchain on `PATH`, so run [`setup-pros`](../setup-pros/README.md)
first.

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: RaidZeroLib/ci/setup-pros@v1
  - uses: RaidZeroLib/ci/build-template@v1
    id: template
  - uses: RaidZeroLib/ci/verify-template@v1
    with:
      template: ${{ steps.template.outputs.path }}
      files: src/main.cpp
```

## Inputs

| Input | Default | Description |
| --- | --- | --- |
| `template` | Required | Path to the template zip. |
| `working-directory` | `.` | Folder that `files` are relative to. |
| `files` | None | Newline-separated files copied into the new project at the same paths before it is built. Without them the new project builds its own `main.cpp`, which checks that the template applies and links but compiles none of your headers. A missing file fails the action. |
| `kernel` | Oldest kernel the template supports | Kernel for the new project: a version such as `4.2.3`, or `latest`. |

List files that use the library, such as `src/main.cpp`. Do not list library sources: they are already in the
template and would be compiled twice.

The default kernel comes from the template's `supported_kernels`, which `pros make template` sets to `^<your kernel>`.
Checking against that kernel keeps the result the same until you change the template. Use `latest`, for example in a
scheduled run, to check that the template still works on the newest kernel.

## Outputs

| Output | Description |
| --- | --- |
| `kernel` | Kernel version the template was checked against |

## Templates that depend on other templates

PROS templates cannot declare dependencies, so the new project only has the default libraries for its kernel (for PROS
4, `liblvgl`). If your headers need another template, such as `okapilib`, the check fails to compile. Skip this action
in that case, or vendor the dependency into your template.
