#!/bin/sh
# Copyright 2026 Timothy Place
# Linux release evidence. Missing toolchains and reference material are errors.
set -eu
reference=${1:?absolute OscTap reference checkout}
cd "$(dirname "$0")/.."
test "$(git -C "$reference" rev-parse HEAD)" = 7645f752f707060adcf535af9da6034395dfda24
test -z "$(git -C "$reference" status --porcelain --untracked-files=no)"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
export PYTHONDONTWRITEBYTECODE=1
sh tests/run.sh
sh tests/battery.sh
sh tests/codec.sh "$reference"
sh tests/components.sh
sh tests/breakout.sh
sh audits/probes/run.sh
python3 tests/python_osc.py
sh fuzz/run.sh smoke
CXX="${FUZZ_CXX:-clang++}" sh fuzz/run.sh campaign
sh bench/sweep.sh > "$d/sweep.csv"
cut -d, -f1-4,6 "$d/sweep.csv" > "$d/actual"
cut -d, -f1-4,6 bench/sweep.csv > "$d/expected"
diff -u "$d/expected" "$d/actual"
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
python3 examples/loopback.py --export "$d/mixer.json"
cmp "$d/mixer.json" examples/mixer.json
python3 bindings/check.py --require-all
cmake -S devices/pico -B "$d/pico"
cmake --build "$d/pico"
ctest --test-dir "$d/pico" --output-on-failure
python3 devices/check.py --jvm
sh devices/controller/apk.sh "$d/trace.apk"
cmake -S devices/pico -B "$d/board" -DGRIN_PICO_FIRMWARE=ON
cmake --build "$d/board" --target grin_pico
echo "Linux software checks passed. Hardware qualification is separate."
