#!/usr/bin/env bash
# Create a small PROS library project to test the template actions with.
# Usage: make-fixture.sh <dir> [overlay...]
# Overlays are folders in overlays/ whose files are copied over the fixture.
set -euo pipefail
dir=$1
shift
here=$(dirname "$0")

pros conduct new-project "$dir" v5 --no-default-libs
cp -r "$here/fixture/." "$dir"
for overlay in "$@"; do
  cp -r "$here/overlays/$overlay/." "$dir"
done

sed -i -E 's/^IS_LIBRARY:=.*/IS_LIBRARY:=1/; s/^LIBNAME:=.*/LIBNAME:=fixture/; s/^VERSION:=.*/VERSION:=0.0.1/' "$dir/Makefile"
for line in IS_LIBRARY:=1 LIBNAME:=fixture VERSION:=0.0.1; do
  grep -qx "$line" "$dir/Makefile" || { echo "::error::PROS Makefile layout changed; update make-fixture.sh"; exit 1; }
done
