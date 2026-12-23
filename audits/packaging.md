<!-- Copyright 2026 Timothy Place -->
<!-- SPDX-License-Identifier: MIT -->

# Standalone package checks

A consumer should be able to encode a gain message, call the C API or
run a tutorial using only the installed package and a compiler. The
[isolation test](../tests/breakout.sh) uses a fresh installation prefix.
It builds the consumers outside the source tree so an accidental include
path in a local build cannot hide a missing installed header.

## Reproduce the checks

From a GRIN checkout on Linux with CMake 3.25 or newer, GCC and Python 3,
run the following commands.

```sh
sh tests/breakout.sh
python3 -B tools/check_license.py
python3 -B guide/check.py
```

| Boundary | What the check exercises |
|---|---|
| Installed targets | A C++ program requests version 0.1.0, links `grin::grin` and round-trips a gain message. A C program links `grin::grin_c`. |
| Tutorials | The twelve programs build against the installation. The book check compares their excerpts with the sources. |
| Two-file distribution | Two generations must match byte for byte. A consumer compiles and runs with C++17, 20 and 23 at both check levels. |
| Notices | The installed license must match the original. The [notice check](../tools/check_license.py) also inspects both generated source files and the binding templates. |

For the full book test, run the [build instructions](../guide/README.md)
with Python available at configure time. CTest compares program output and
checks the generated WAV file. The [portable checks](../tests/portable.sh)
include the isolation test. The [SDK checks](../tests/sdk.sh) require
separate toolchains. See the [acceptance record](../ACCEPTANCE.md) for
the scope of the measurements and remaining hardware work.
