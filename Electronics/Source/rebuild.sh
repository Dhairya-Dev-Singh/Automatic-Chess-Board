#!/bin/bash
# Rebuild from source to a NEW destination so manual KiCad edits are preserved.
set -eu
cd "$(dirname "$0")/.."
: "${1:?Provide an unused absolute directory for a fresh project}"
[[ "$1" = /* ]] || { echo 'Use an absolute path.' >&2; exit 1; }
mkdir "$1"
mkdir "$1/Matrix"
cp Matrix/LED2020.step "$1/Matrix/"
cp -R Source "$1/"
cd "$1"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
export ROUTER="$work/router"
"${CXX:-c++}" -std=c++17 -O3 Source/routes.cpp -o "$ROUTER"
for board in bridge tile; do
 "${KP:-python3}" -c "import sys;sys.path.insert(0,'Source');import build as b;b.$board();b.schematic();b.route()"
done
bash Source/export.sh
python3 Source/check.py
python3 Source/drawing.py
