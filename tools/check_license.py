# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
"""Check portable source headers and the notices that travel with generated files."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SPDX = "SPDX-License-Identifier: MIT"
BINDINGS = {"mixer.h", "mixer.rs", "mixer.ts", "Mixer.kt", "mixer.md"}


def check_headers():
    for pattern in ("include/grin/*.h", "src/*.cpp", "capi/*.h", "capi/*.cpp", "bindings/*.h"):
        files = list(ROOT.glob(pattern))
        if not files:
            raise ValueError(f"No sources matched {pattern}")
        for file in files:
            header = file.read_text(encoding="utf-8").splitlines()[:5]
            if not any(line.startswith("// Copyright ") for line in header) or f"// {SPDX}" not in header:
                raise ValueError(f"Missing copyright or MIT identifier in {file}")


def check_output(folder, expected, notice):
    if {p.name for p in folder.iterdir()} != expected:
        raise ValueError(f"Unexpected output set in {folder}")
    for file in folder.iterdir():
        text = file.read_text(encoding="utf-8")
        if text.count(notice) != 1 or SPDX not in text.split(notice)[0]:
            raise ValueError(f"Missing or duplicate MIT notice in {file}")
        if expected == BINDINGS and "GRIN template only" not in text.split(notice)[0]:
            raise ValueError(f"Notice does not distinguish the input catalogue in {file}")


def main():
    notice = (ROOT / "LICENSE").read_text(encoding="ascii")
    if not notice.startswith("MIT License\n\nCopyright ") or "Permission is hereby granted" not in notice:
        raise ValueError("Expected the MIT license and copyright in LICENSE")
    check_headers()
    check_output(ROOT / "bindings/generated", BINDINGS, notice)
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        python = [sys.executable, "-B"]
        subprocess.run([*python, ROOT / "tools/amalgamate.py", tmp / "pair"], check=True)
        check_output(tmp / "pair", {"grin.h", "grin.cpp"}, notice)

        # Exercise a caller's own catalogue as well as the checked-in examples.
        catalogue = json.loads((ROOT / "examples/mixer.json").read_text(encoding="utf-8"))
        catalogue["parameters"][0]["path"] = "/studio/level"
        source = tmp / "studio.json"
        original = json.dumps(catalogue).encode("ascii")
        source.write_bytes(original)
        subprocess.run([*python, ROOT / "bindings/emit.py", source, tmp / "studio"], check=True)
        check_output(tmp / "studio", BINDINGS, notice)
        if source.read_bytes() != original:
            raise ValueError("Generator changed its input catalogue")
    print("MIT source headers, amalgamation and generated binding notices passed")


if __name__ == "__main__":
    main()
