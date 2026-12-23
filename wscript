# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
"""Standalone GRIN waf build."""
from waflib.Tools import waf_unit_test


def options(opt):
    opt.load("compiler_cxx waf_unit_test")
    opt.add_option("--std", default="17", choices=("17", "20", "23"), action="store")
    opt.add_option(
        "--checks", default="boundary", choices=("boundary", "audit"), action="store"
    )


def configure(conf):
    conf.load("compiler_cxx waf_unit_test")
    conf.env.GRIN_LEVEL = conf.options.checks
    if conf.env.CXX_NAME == "msvc":
        mode = "latest" if conf.options.std == "23" else "c++" + conf.options.std
        conf.env.append_value("CXXFLAGS", ["/std:" + mode, "/EHs-c-", "/GR-", "/W4"])
    else:
        conf.env.append_value(
            "CXXFLAGS",
            [
                "-std=c++" + conf.options.std,
                "-fno-exceptions",
                "-fno-rtti",
                "-Wall",
                "-Wextra",
                "-Wpedantic",
                "-Werror",
            ],
        )


def build(bld):
    define = "GRIN_AUDIT=" + ("1" if bld.env.GRIN_LEVEL == "audit" else "0")
    bld.stlib(
        target="grin",
        source=bld.path.ant_glob("src/*.cpp"),
        includes=["include"],
        export_includes=["include"],
        defines=[define],
    )
    for name, source in (
        ("tests", "foundation"),
        ("codec", "osc"),
        ("interface", "interface"),
        ("events", "events"),
        ("framing", "framing"),
        ("control", "control"),
        ("schema", "schema"),
        ("session", "session"),
        ("stress", "stress"),
        ("space", "space"),
        ("remote", "remote"),
        ("transaction", "transaction"),
        ("adapt", "adapt"),
        ("lookup", "lookup"),
    ):
        bld.program(
            target="grin_" + name,
            features="cxx cxxprogram test",
            source=["tests/" + source + ".cpp"],
            use=["grin"],
            defines=[define],
        )
    for source in bld.path.ant_glob("tutorial/*.cpp"):
        bld.program(
            target="grin_book_" + source.name[:-4],
            features="cxx cxxprogram test",
            source=[source],
            use=["grin"],
            defines=[define],
        )
    bld.add_post_fun(waf_unit_test.summary)
    bld.add_post_fun(waf_unit_test.set_exit_code)
