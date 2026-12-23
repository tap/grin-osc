#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
# Build local test images without signing, flashing or deployment.
set -eu
cd "$(dirname "$0")/.."
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
sh devices/controller/apk.sh "$d/trace.apk"
cmake -S devices/pico -B "$d/board" -DGRIN_PICO_FIRMWARE=ON
cmake --build "$d/board" --target grin_pico
echo "Android and Pico SDK builds passed"
