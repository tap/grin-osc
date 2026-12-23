<!-- Copyright 2026 Timothy Place -->
<!-- SPDX-License-Identifier: MIT -->

# Standalone GRIN checks

The direct GCC tests use [local warning settings](../tools/warnings).
The Pico host resolves its source directory from the script path.
Run the hosted benchmark with `python3 -B -m bench.hosted` and check book
links with `python3 -B guide/check.py`. The [portable checks](../tests/portable.sh)
and [SDK builds](../tests/sdk.sh) can be run separately.

## Results and limits

On x86-64 Linux with GCC 14.2 and CMake 3.31.6, both check levels
passed 28 tests each with the C API and book. Standalone waf passed
26 tests at audit level.

Both OscTap and python-osc passed 1,024 interoperability cases. The
hosted suite passed ten tests. The P8 run checked 909 HTTP responses
and six discovery cases. The portable, generated-code and book checks
exercise their own outputs. These results do not certify a board, an
Android application, live audio deadlines or a release. See the
[acceptance record](../ACCEPTANCE.md) for the remaining evidence.
