#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
set -eu
dest=${1:?pass an absolute output executable path}
shift
cd "$(dirname "$0")/../.."
"${CXX:-g++}" -std=c++17 -Iinclude -fno-exceptions -fno-rtti -O2 -Wall -Wextra -Wpedantic -Werror "$@" \
    devices/pico/host.cpp src/*.cpp -o "$dest"
