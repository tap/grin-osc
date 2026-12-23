#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
# Linux host checks. An optional absolute OscTap checkout adds reference comparisons.
set -eu
cd "$(dirname "$0")/.."
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
export PYTHONDONTWRITEBYTECODE=1
sh tests/run.sh
sh tests/battery.sh
sh tests/codec.sh "$@"
sh tests/components.sh
sh tests/breakout.sh
sh audits/probes/run.sh
sh fuzz/run.sh smoke
sh bench/sweep.sh > "$d/sweep.csv"
cut -d, -f1-4,6 "$d/sweep.csv" > "$d/actual"
cut -d, -f1-4,6 bench/sweep.csv > "$d/expected"
diff -u "$d/expected" "$d/actual"
python3 examples/loopback.py --export "$d/mixer.json"
cmp "$d/mixer.json" examples/mixer.json
cmake -S devices/pico -B "$d/pico"
cmake --build "$d/pico"
ctest --test-dir "$d/pico" --output-on-failure
python3 devices/check.py
python3 tools/check_license.py
echo "Linux host checks passed"
