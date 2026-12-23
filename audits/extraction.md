<!-- Copyright 2026 Timothy Place -->

# Standalone build rehearsal

On 23 December 2026 the library built and installed in a fresh directory.
The distribution review covers O15, O103 and O104. On x86-64 Linux with
GCC 14.2 the release build with the C boundary passed 28 tests at each
check level, and the installed package passed all 13 tutorial checks.
Standalone waf passed 26 at audit level. Both Pico host tests and all ten
hosted loopback tests passed.

## Four packaging checks

- Check that a clean checkout has the warning settings for direct GCC builds.
- Build the Pico host from a directory with an arbitrary name.
- Run the hosted benchmark from the repository root.
- Validate the introduction and both scheduling chapters against local examples.

## Remaining work

Review the license and notices before distribution. Test an installed
CMake package from an independent project and keep the C++ interface
provisional. Separate portable tests from checks that require an SDK.
The [delivery gates](../docs/design/osc/delivery.md) still apply to live
audio, embedded budgets and physical boards.
