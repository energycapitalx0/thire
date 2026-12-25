#!/usr/bin/env python3
from __future__ import annotations
import json, sys
from pathlib import Path
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]

def main():
    roots = [
        Path(__file__).resolve().parents[1],
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-THIRE-KLOUD-DOCS-PENTEST-WIRE-20261225"),
        Path("/opt/data/github-energycapitalx0/thire/PRODUCTIZATION-ECXI-THIRE/estate-bind"),
        Path("/opt/data/github-energycapitalx0/kloud/estate-bind"),
        Path("/opt/data/github-energycapitalx0/docs/estate-bind"),
    ]
    reg = None; trees = None; path = None
    for r in roots:
        for rel in ("oe/core/CORE-OE-STACKS.json", "registers/CORE-OE-STACKS.json",
                    "CORE-OE-STACKS.json", "estate-bind/CORE-OE-STACKS.json"):
            p = r / rel if not str(rel).startswith("estate") else (r.parent / rel if (r.parent / rel).exists() else r / rel)
            # simplify
        cands = [
            r / "oe/core/CORE-OE-STACKS.json",
            r / "registers/CORE-OE-STACKS.json",
            r / "CORE-OE-STACKS.json",
        ]
        for p in cands:
            if p.exists():
                reg = json.loads(p.read_text()); path = p; break
        if reg:
            break
    if not reg:
        # try PET path
        p = Path("/opt/data/github-energycapitalx0/thire/PRODUCTIZATION-ECXI-THIRE/oe/core/CORE-OE-STACKS.json")
        if p.exists():
            reg = json.loads(p.read_text()); path = p
    if not reg:
        print("FAIL no register"); return 1
    print("register", path)
    ids = [s.get("id") for s in reg.get("stacks") or []]
    for c in CORE:
        if c not in ids:
            print("FAIL missing", c); return 1
    # trees
    for r in roots + [Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-THIRE-KLOUD-DOCS-PENTEST-WIRE-20261225"), Path("/opt/data/github-energycapitalx0/_non_collabs2")]:
        for rel in ("oe/core/UPSTREAM-PENTEST-TREES-WIRE.json",
                    "registers/UPSTREAM-PENTEST-TREES-WIRE.json",
                    "pentest-trees/UPSTREAM-PENTEST-TREES-WIRE.json",
                    "knowledge-index/UPSTREAM-PENTEST-TREES-WIRE.json"):
            p = r / rel
            if p.exists():
                trees = json.loads(p.read_text()); break
        if trees:
            break
    if not trees or trees.get("n_trees", 0) < 20:
        print("FAIL pentest trees", trees.get("n_trees") if trees else None); return 1
    print("stacks", ids)
    print("trees", trees["n_trees"])
    print("all_core_up", reg.get("all_core_up"))
    print("PASS"); return 0
if __name__ == "__main__":
    raise SystemExit(main())
