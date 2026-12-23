<!-- Copyright 2026 Timothy Place -->
<!-- SPDX-License-Identifier: MIT -->

# GRIN implementation evidence · 23 December 2026

[Delivery gates](docs/design/osc/delivery.md) ·
[Decision register](docs/design/osc/decisions.md) ·
[Design review ledger](docs/audits/grin-response.md)

GRIN is a provisional implementation under the [MIT License](LICENSE).
The [package checks](audits/packaging.md) exercise standalone consumers.
Keep the host limits active. Deployment and release remain open.

## What was exercised

| Stage | Executable evidence | Limit of the result |
|---|---|---|
| S4 | [Cursor checks](tests/run.sh), [ELF and WebAssembly](embedded/README.md) | 111/163/168 bytes against approved host limits 128/192/192. Prepared M0/M0+ and M4/M33 equal the manual text size. Across packets and transfers, 240 ELF images linked, 210 ran, and 30 Wasm modules ran. Embedded budgets remain a trial. |
| S5–6 | [Codec](tests/codec.sh), [traversal](tests/transaction.cpp), [fuzzing](fuzz/README.md) | 1,024 pairs each against OscTap and python-osc. Four times 100,000 coverage-guided executions and four times 40,000 deterministic cases plus seeds. Tagged profile. No universal legacy, extension or OSC 1.1 compatibility claim. |
| S7–8 | [Composite space](tests/space.cpp), [pattern oracle](tests/stress.cpp), [index](tests/lookup.cpp) | Owned registration, duplicate rejection, 84,568 short wildcard comparisons plus set, negation, range and alternative fixtures. The independent exhaustive oracle covers only a finite alphabet and length. |
| S9 and S14 | [Remote](tests/remote.cpp), [session](tests/session.cpp), [admission](tests/transaction.cpp) | Transport-bound scalar operations with replay and expiry, gaps, collisions and whole-group rejection. External authentication, datagram identity and larger distributed policy remain application responsibilities. |
| S10–11 | [Event windows](tests/events.cpp), [timetags](tutorial/time.cpp), [offline render](tutorial/schedule.cpp) | All 128 partitions of an eight-frame window preserve paired updates and tie order. Immediate and absolute edits land at frames 67 and 94 in the timing example. The offline render checks the exact edit frame. Live synchronization and deadlines remain application responsibilities. |
| S12 | [Embedded links](embedded/verify.sh) | CDC, UART, SPI, lwIP-style buffer chains and shared memory tested with host drivers. DMA, cache behavior and interrupts require boards. |
| S13 and S15 | [Hosted tests](hosted/test_hosted.py) | Ten tests including IPv4/IPv6, DNS-SD, backpressure, independent HTTP peers and WebSocket subscriptions. Scalar OSCQuery subset. Loopback only. |
| S16 | [ABI](tests/capi.c), [generation](bindings/README.md) | C, TypeScript and Kotlin consumers passed. Rust syntax checked. A standalone Linux test invokes rustc where installed. Native Rust execution remains unverified here. |
| S17 | [Controller and serial test](devices/README.md), [Pico test](devices/pico/README.md) | Kotlin/JVM through a real TCP socket and pseudo-terminal to the board host passed. Android SDK, Pi 5 and Pico 2 W still need separate hardware runs. |
| S18 | [Isolated builds](tests/breakout.sh), [P0–P8](bench/README.md) | Both package consumers link. Source pair is reproducible. Costs include [55 input cases](bench/sweep.md) and a [matched P8 baseline](bench/hosted.md). Hardware cycles, full stack bounds and release decisions are outstanding. |

The Linux x86-64 run used GCC 14.2, C++17/20/23, both check levels, CMake
3.31.6 and waf 2.1.4. Isolated CMake passed 15 tests including C, isolated
waf passed 14. These counts exclude the optional Rust leg. Direct checks used
ASan/UBSan with leak detection disabled under tracing and separate TSan
runs. The hosted Clang 18 checks covered the GRIN core and test translation
units. The newer Clang front end reproduced the AppleClang return warnings
and checked the revised return paths locally. The GitHub matrix must be
evaluated at its own revision.

The combined [Linux release driver](tests/release.sh) requires a clean,
pinned OscTap checkout. It uses
the installed Linux x86-64 GNU and embedded toolchains, Python dependencies documented
per experiment, libFuzzer, Rust, Node, Kotlin, the Android SDK and Pico
SDK. Missing legs are errors. Run the helper scripts individually for
partial evidence. The combined release driver has not passed end to end
in this environment. It builds local test images only, without signing,
flashing, deployment or publication.

## Getting Started, Guide and public API review

The preceding counts describe the earlier implementation run. With the
[book](guide/README.md) enabled, separate Linux Release builds with GCC 14.2,
CMake 3.31.6, Python and the C boundary passed 28 tests at each check level.
The 13 added tests run twelve chapters and compare the excerpts, transcripts
and audio with their expected results. All twelve programs also passed against
the installed CMake package. Standalone waf 2.1.4 passed 26 tests at audit level.

GCC ran the programs in C++17, 20 and 23 at both check levels. The C++17
runs included ASan and UBSan with leak detection disabled. Moving the edit
one NTP tick later failed the explicit frame assertion. Changing the expected
output, a source excerpt or a chapter link independently failed the book check.

All six [public API findings](audits/public-api.md) have dispositions and
regression checks. Five fixes cover actual forwarded IDs, insertion from a
pending payload, raw-word type checking, declaration completeness and periodic
conversion. The sixth retains replay through the original deadline and tests
the capacity boundary. Run `sh audits/probes/run.sh` from the GRIN directory.
The [ergonomics study](audits/ergonomics.md) also covers generated paths.

After the changes, the Linux tests passed at both levels under GCC 14.2
in C++17, 20 and 23. The S4 text sizes remained 111/163/168 bytes. All 55
scaling configurations kept their checksums. The 112 ELF and 14 WebAssembly
rows in the primary embedded experiment matched the recorded CSVs. The
periodic adapter grew in the isolated host probe. See the review for details.
No ceiling, release status or board qualification changed.

## Client API measurements · 23 December

Named access flags, `get()`, `watch()`, `set(float)` and local
`writer_for<space, slot>` are in the public C++ headers. Existing Boolean
and generic intent calls remain supported. The [client comparison](audits/ergonomics.md)
produced identical 124-byte streams with four extra linked text bytes for
the combined example. The S4 cursor sizes remained 111/163/168 bytes.
Changing the number of declared gains from 1 to 128 left the isolated
single writer at 1,191 code and 143 read-only bytes on this host.

All twelve examples, 48 excerpts, transcripts and the WAV checks passed
under GCC 14.2 in C++17, 20 and 23 at both GRIN levels. C++17 included
ASan and UBSan with leak detection disabled. Removing write permission,
duplicating a leaf and supplying an integer to a float writer each
produced the expected diagnostic.

## Implementation review and regressions

Separate AI reviewers inspected the control, transport and scheduling code
and supplied counterexamples. This is additional internal review. The
original 25 design findings remain traceable in the design ledger.

| Finding | Change and check |
|---|---|
| Unknown enum values bypassed dynamic configuration and operation checks | Reject invalid intent, role, unit, range and framing mode. Control, space and remote tests cover forged configuration. |
| A copied ID source issued colliding requests | Make the session and remote owners noncopyable. Check distinct peer bindings with the same downstream ID. |
| A first watch message could be mistaken for a change | Use /grin/snapshot for the initial reply. A premature update makes the subscription stale. |
| Aliasing transaction scratch exposed rejected partial changes | Keep scratch and the per-message apply operation private. Reject messages spanning authorities or nested groups. |
| A coroutine used as a permission predicate could be treated as true | Require explicit synchronous approval and test denial. WebSocket data must also match the requested path and tags. |
| A new serial client could complete a stale frame or reuse an old session | Discard a partial frame before handshake and require a strictly increasing nonce. Reject controller-originated handshakes. |

## Compatibility and release decisions

| Surface | Current contract |
|---|---|
| C++ source | Provisional C++17 headers, borrowed descriptors, level-specific namespace. Rebuild all objects when changing levels. Use `reply_map::forward` for bridging, arrays for method paths and unsigned 32-bit words for prepared writers. |
| C ABI | Optional v1, target C layout, fixed-width status codes and caller buffers. No cross-architecture binary portability guarantee. |
| Wire | Tagged OSC and selected optional tags, bounded bundles, explicit transport framing. The /grin request and board handshake conventions are opt-in. |
| Interface | Compare full paths, type, unit, range, default and policy before writable binding. Reject unknown or incompatible semantics. |
| Behavior | Distinct snapshots, updates and accepted targets. A commit reserves work. An audio report establishes effective state. |
| Resources | Enforce only approved configurations. Neither emulated instructions nor average lookup time establishes a live deadline. |
| Export | Version 1 readable and writable float declarations. [Negative fixtures](bindings/check.py) detect semantic changes despite equal wire signatures. |

**O103.** GRIN owns the portable library, optional adapters, devices,
bindings, tests and book. Package 0.1.0 is provisional. Pin an exact commit
while evaluating the C++ interface.

**O104.** The maintainer selected MIT on 23 December 2026.
The [decisions](docs/design/osc/decisions.md#licensing-and-provenance)
cover distribution and contributions. Third-party terms remain separate.
