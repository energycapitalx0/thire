#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "oe" / "packages"))
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def test_reg():
    r = json.loads((ROOT / "oe/core/CORE-OE-STACKS.json").read_text())
    assert [s["id"] for s in r["stacks"]] == CORE
    assert r["pentest_trees_n"] >= 20

def test_trees():
    t = json.loads((ROOT / "oe/core/UPSTREAM-PENTEST-TREES-WIRE.json").read_text())
    assert t["n_trees"] >= 20

def test_pkg():
    from ai.ecxi.thire_kloud_docs_core import productization_package
    assert productization_package()["verdict"] == "THIRE_KLOUD_DOCS_CORE_OE_WIRED"

def test_longitudinal_untouched():
    assert (ROOT / "longitudinal-thire").is_dir()
    assert (ROOT / "longitudinal-thire/LEDGER.csv").is_file()

def main():
    failed=0
    for t in [test_reg, test_trees, test_pkg, test_longitudinal_untouched]:
        try:
            t(); print("PASS", t.__name__)
        except Exception as e:
            failed += 1; print("FAIL", t.__name__, e)
    print(f"RESULT {4-failed}/4 fail={failed}")
    return 0 if failed==0 else 1
if __name__ == "__main__":
    raise SystemExit(main())
