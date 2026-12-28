#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
"${CXX:-c++}" -std=c++11 -Wall -Wextra -Werror -Itest/fakes test/sim.cpp -o "$tmp/sim"
"$tmp/sim"
python3 -B test/verify.py
.venv/bin/python test/console.py
