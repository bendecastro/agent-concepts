#!/bin/sh
# Fail when package.json declares a dependency without a version range.
set -e
if grep -E '"[^"]+": ""' package.json; then
  echo "dependency without a version range" >&2
  exit 1
fi
echo ok
