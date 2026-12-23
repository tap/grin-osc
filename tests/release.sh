#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
# Linux release evidence. Missing toolchains and reference material are errors.
set -eu
reference=${1:?absolute OscTap reference checkout}
cd "$(dirname "$0")/.."
test "$(git -C "$reference" rev-parse HEAD)" = 7645f752f707060adcf535af9da6034395dfda24
test -z "$(git -C "$reference" status --porcelain --untracked-files=no)"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
export PYTHONDONTWRITEBYTECODE=1
sh tests/portable.sh "$reference"
python3 tests/python_osc.py
CXX="${FUZZ_CXX:-clang++}" sh fuzz/run.sh campaign
sh embedded/verify.sh
python3 embedded/measure.py > "$d/elf.csv"
diff -u embedded/results.csv "$d/elf.csv"
python3 embedded/measure.py --wasm > "$d/wasm.csv"
diff -u embedded/wasm.csv "$d/wasm.csv"
python3 embedded/measure.py --transfers > "$d/transfers.csv"
diff -u embedded/transfers.csv "$d/transfers.csv"
python3 embedded/measure.py --transfers --wasm > "$d/transfers_wasm.csv"
diff -u embedded/transfers_wasm.csv "$d/transfers_wasm.csv"
NO_PROXY=127.0.0.1,::1 python3 -m unittest -v hosted.test_hosted
python3 bindings/check.py --require-all
python3 devices/check.py --jvm
sh tests/sdk.sh
echo "Linux software checks passed. Hardware qualification is separate."
