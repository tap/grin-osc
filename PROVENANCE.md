<!-- Copyright 2026 Timothy Place -->
<!-- SPDX-License-Identifier: MIT -->

# Source and redistribution

## First-party files

GRIN's [MIT License](LICENSE) covers the library, adapters, examples,
tools, warning settings and documentation. Preserve the applicable
copyright and permission notices when distributing copies or substantial
portions, including in your product's third-party notices where appropriate.

The two-file distribution carries the full notice in each source file.
The binding generator identifies its own template separately from the input
catalogue. A caller's paths, values and descriptions remain the caller's.
The CMake install includes `share/licenses/grin/LICENSE`. Run
`python3 tools/check_license.py` to check the source and generated notices.

## External material

GRIN is an independent implementation. The [OscTap reference](https://github.com/tap/OscTap/tree/7645f752f707060adcf535af9da6034395dfda24)
and python-osc are external interoperability checks. Neither implementation
is included in the portable library. The recorded probe results are observations
from the identified tools and platforms.

Before distributing a built artifact, inventory the exact components it
contains, their versions, terms and required notices. That inventory depends
on what is packaged.

| Optional artifact | Check separately |
|---|---|
| Hosted OSCQuery service or Python environment | [Runtime packages](hosted/requirements.txt) and their dependencies. Keep [test tools](hosted/test-requirements.txt) separate. |
| Android test application | Kotlin runtime, Android build tools and any packaged libraries in the [controller](devices/controller). |
| Pico firmware | Pico SDK, networking stack, wireless driver and firmware selected by the [board build](devices/pico/CMakeLists.txt). |
| Benchmarks and reference tests | External compilers, emulators, SDKs, runtimes and comparison checkouts. |

This source import distributes no third-party runtime, firmware image or
SDK. It makes no blanket licensing claim for those components.
