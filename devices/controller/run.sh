#!/bin/sh
# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
kotlinc ../../bindings/generated/Mixer.kt Controller.kt Main.kt -jvm-target 1.8 -include-runtime -d "$tmp/trace.jar"
java -jar "$tmp/trace.jar" "$@"
