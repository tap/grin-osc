<!-- Copyright 2026 Timothy Place -->
<!-- SPDX-License-Identifier: MIT -->

# Contributing to GRIN

Contributors retain their copyright. Submit original contributions under
the project's [MIT License](LICENSE) and identify any external source and
its terms in [PROVENANCE.md](PROVENANCE.md). Only contribute work you
have permission to submit. Keep existing notices and include the SPDX
identifier in new source files.

Keep the packet codec independently usable. Make storage ownership and
failure behavior explicit. For a public change, include an example, a
regression test and a measurement when cost or capacity changes. Identify
which of the C++ API, C ABI, wire format, interface behavior and catalogue
schema are affected. The package is pre-1.0 and these contracts evolve
separately. New target budgets require maintainer approval.

Build and run the [book](guide/README.md) after changing a public example.
On a Linux development host with GCC, CMake, Python 3 and GNU binutils,
run the following from the checkout root.

```sh
sh tests/portable.sh
python3 -B tools/check_license.py
python3 -B guide/check.py
```

The hosted checks use an isolated Python environment with the packages in
`hosted/test-requirements.txt`. Run `python3 -B -m unittest -v hosted.test_hosted`.
Bindings have a separate `python3 -B bindings/check.py` check. Specify
`--require-all` for release evidence. See [acceptance](ACCEPTANCE.md)
for SDK and hardware checks.

Use a topic branch and include the compiler, check level and results in
the pull request. Report skipped targets explicitly.
