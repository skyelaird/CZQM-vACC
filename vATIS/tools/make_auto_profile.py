#!/usr/bin/env python3
"""Build the "auto" vATIS profile from the standard one.

The auto profile is the standard profile with every preset's ATIS built by
the CZQM ATIS server in plain mode: the preset's own text, the weather and
the RSC for the runways in use. Nothing else: no airport condition or NOTAM
definitions (LAHSO, LVP, PDC, ...), so nothing reaches the ATIS that the
controller didn't see in the vATIS window - apart from the RSC, which is the
point of this profile. The definitions are removed from the profile too, so
the window offers nothing the ATIS would ignore.

    python3 vATIS/tools/make_auto_profile.py           write the auto profile
    python3 vATIS/tools/make_auto_profile.py --check   fail if it is out of date

Never edit the auto profile by hand: edit the standard one and run this.
"""
import json
import sys
import uuid
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
SRC = DIR / "vATIS_Profile_-_Moncton_FIR_2027.json"
DST = DIR / "vATIS_Profile_-_Moncton_FIR_2027_auto.json"
RAW = "https://raw.githubusercontent.com/skyelaird/CZQM-vACC/main/vATIS/"
SERVER_PARAMS = "&arptcond=$arptcond&notams=$notams"


def build(std: dict) -> dict:
    d = json.loads(json.dumps(std))
    d["id"] = str(uuid.uuid5(uuid.UUID(std["id"]), "auto"))
    d["name"] = std["name"] + " auto"
    d["updateUrl"] = RAW + DST.name
    d["updateSerial"] = std["updateSerial"]
    for st in d["stations"]:
        st["airportConditionDefinitions"] = []
        st["notamDefinitions"] = []
        for p in st["presets"]:
            eg = p.get("externalGenerator") or {}
            for k in ("textUrl", "voiceUrl"):
                url = eg.get(k) or ""
                if not url:
                    raise SystemExit(f"{st['identifier']} {p['name']}: no external generator {k}")
                url = url.replace(SERVER_PARAMS, "")
                if "&plain=1" not in url:
                    url += "&plain=1"
                eg[k] = url
            eg["enabled"] = True
            p["externalGenerator"] = eg
    return d


def render(d: dict, like: str) -> str:
    """Same layout as the standard file (indent, line endings, BOM)."""
    indent = 2
    for line in like.splitlines()[1:]:
        if line.strip():
            indent = len(line) - len(line.lstrip(" "))
            break
    out = json.dumps(d, indent=indent, ensure_ascii=False) + "\n"
    if "\r\n" in like:
        out = out.replace("\n", "\r\n")
    return out


def main() -> int:
    raw = SRC.read_text(encoding="utf-8-sig")
    out = render(build(json.loads(raw)), raw)
    if "--check" in sys.argv:
        cur = DST.read_text(encoding="utf-8-sig") if DST.exists() else ""
        if cur != out:
            print(f"{DST.name} is out of date: run python3 vATIS/tools/make_auto_profile.py")
            return 1
        print(f"{DST.name} is up to date")
        return 0
    DST.write_text(out, encoding="utf-8", newline="")
    print(f"wrote {DST.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
