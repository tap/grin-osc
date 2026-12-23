#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
set -eu
cd "$(dirname "$0")"
: "${1:?absolute OscTap checkout required}"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cxx=${CXX:-g++}
sh ../run.sh "$1"
python3 ../faults.py
sh ../review-wire/run.sh
sh ../review-minimal/measure.sh
"$cxx" -std=c++17 -O2 -Wall -Wextra -Wconversion -Wsign-conversion -Werror -pedantic -fno-exceptions -fno-rtti ../review-time/check.cpp -o "$d/time"
"$d/time"
python3 alternatives.py
python3 cells.py
python3 scale.py > "$d/fresh.csv"
cat "$d/fresh.csv"
