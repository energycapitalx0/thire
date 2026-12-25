"""ECXIBOT bind for thire/kloud/docs/pentest CORE knowledge."""
from __future__ import annotations
SERIES = "ECXIOSX-ECXIBOT-CORE-OE-THIRE-KLOUD-DOCS-PENTEST-WIRE-20261225"
ATTR = "POWERED BY ECXI · MANAGED BY ENERGY CAPITAL LLC"
CORE = ["traefik", "authentik-lqhe", "globexdata-appstack", "perplexica-xlet"]


def runtime_depends() -> dict:
    return {
        "class": "CORE_KNOWLEDGE_RUNTIME",
        "substrates": ["thire", "kloud", "docs", "_non_collabs2"],
        "stacks": list(CORE),
        "mo": "THIRE-CONTROLLER-360",
    }


def verify() -> dict:
    r = runtime_depends()
    return {"ok": len(r["stacks"]) == 4 and len(r["substrates"]) == 4, "runtime": r}


def productization_package() -> dict:
    v = verify()
    return {
        "package": "ai.ecxi.ecxibot_thire_kloud_docs",
        "series": SERIES,
        "verdict": "ECXIBOT_THIRE_KLOUD_DOCS_BOUND" if v["ok"] else "INCOMPLETE",
        "verify": v,
        "attribution": ATTR,
    }
