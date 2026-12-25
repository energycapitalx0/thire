"""thire + kloud + docs multi-substrate CORE OE bind."""
from __future__ import annotations
import json
from pathlib import Path

SERIES = "ECXIOSX-ECXIBOT-CORE-OE-THIRE-KLOUD-DOCS-PENTEST-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]
URLS = {"thire": "https://github.com/energycapitalx0/thire", "thire_plane": "https://github.com/energycapitalx0/thire/tree/main/PRODUCTIZATION-ECXI-THIRE", "kloud": "https://github.com/energycapitalx0/kloud", "docs": "https://github.com/energycapitalx0/docs", "non_collabs2": "https://github.com/energycapitalx0/_non_collabs2"}


def _reg_paths():
    here = Path(__file__).resolve()
    return [
        here.parents[4] / "registers" / "CORE-OE-STACKS.json",
        Path("/opt/data/ECXIOSX-ECXIBOT-CORE-OE-THIRE-KLOUD-DOCS-PENTEST-WIRE-20261225/registers/CORE-OE-STACKS.json"),
        Path("/opt/data/github-energycapitalx0/thire/PRODUCTIZATION-ECXI-THIRE/oe/core/CORE-OE-STACKS.json"),
        Path("/opt/data/github-energycapitalx0/kloud/oe/core/CORE-OE-STACKS.json"),
        Path("/opt/data/github-energycapitalx0/docs/oe/core/CORE-OE-STACKS.json"),
    ]


def load_register() -> dict:
    for p in _reg_paths():
        if p.exists():
            return json.loads(p.read_text())
    raise FileNotFoundError("CORE-OE-STACKS.json")


def verify() -> dict:
    reg = load_register()
    ids = [s.get("id") for s in reg.get("stacks") or []]
    ok = all(c in ids for c in CORE) and reg.get("pentest_trees_n", 0) >= 20
    return {
        "ok": ok,
        "ids": ids,
        "pentest_trees_n": reg.get("pentest_trees_n"),
        "all_core_up": reg.get("all_core_up"),
        "substrates": list((reg.get("substrates") or {}).keys()),
        "series": reg.get("series"),
    }


def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.thire_kloud_docs_core",
        "series": SERIES,
        "verdict": "THIRE_KLOUD_DOCS_CORE_OE_WIRED" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "urls": URLS,
        "attribution": ATTR,
    }
