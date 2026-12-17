#!/usr/bin/env python3
"""Bring every station of the Moncton FIR 2027 vATIS profile to one construct.

One shared ATIS format, contraction list and pattern list; per-airport data
(name, magnetic variation, approaches, PDC units) from the tables below. The
construct follows NAV CANADA MATS 2.13 (TWR) "ATIS Format":

  aerodrome name, code letter, weather (time, wind with gusts, visibility,
  weather, sky with ceiling, temperature, dew point, altimeter), approach in
  use, landing and departing runway, aerodrome conditions (RSC), NOTAM,
  restrictions (low visibility), "INFORM ATC THAT YOU HAVE INFORMATION X".
  No RVR on the ATIS.

    python3 vATIS/tools/normalize_profile.py            rewrite the standard profile
    python3 vATIS/tools/normalize_profile.py --check    fail if it is not normalised

Edit the tables here, not the profile, for anything this script owns.
"""
import copy
import json
import re
import sys
import uuid
from pathlib import Path

PROFILE = Path(__file__).resolve().parent.parent / "vATIS_Profile_-_Moncton_FIR_2027.json"

# ---------------------------------------------------------------- airports
# name: spoken aerodrome name. var: magnetic variation applied to the wind (deg W). vATIS adds it
# without rounding, and the ATIS gives the wind to the nearest 10 degrees, so this is the CFS
# variation (17-20 W here) rounded to 10: 20 everywhere.
AIRPORTS = {
    "CYHZ": dict(name="HALIFAX INTERNATIONAL", city="HALIFAX", var=20, lvp=True),
    "CYZX": dict(name="GREENWOOD", city="GREENWOOD", var=20, lvp=False),
    "CYQM": dict(name="MONCTON INTERNATIONAL", city="MONCTON", var=20, lvp=False),
    "CYFC": dict(name="FREDERICTON INTERNATIONAL", city="FREDERICTON", var=20, lvp=False),
    "CYYT": dict(name="SAINT JOHNS INTERNATIONAL", city="SAINT JOHNS", var=20, lvp=True),
    "CYQX": dict(name="GANDER INTERNATIONAL", city="GANDER", var=20, lvp=False),
    "CYYR": dict(name="GOOSE BAY", city="GOOSE BAY", var=20, lvp=False),
}
# Who owns each airport, in EuroScope's order: the owner chains of the airport's DEL, GND and TWR
# sectors in the vACC .ese (CZQQ-CZQM-CZQX 2605-0001). The first one online owns the airport, so it
# is the unit that would issue a PDC. Local DEL/GND/TWR take a wildcard (relief logins such as
# CYHZ_1_TWR); every other position is matched exactly, because high, oceanic and specialty
# sectors with the same prefix (CZQM_1_CTR, CZQM_DG_CTR, CYHZ_FI_APP ...) own no airport.
OWNERS = {
    "CYHZ": ["CYHZ_*DEL", "CYHZ_*GND", "CYHZ_*TWR", "CYHZ_APP", "CZQM_L_APP", "CZQM_CTR", "CZQX_CTR"],
    "CYZX": ["CYZX_*DEL", "CYZX_*GND", "CYZX_*TWR", "CYZX_APP", "CYHZ_APP", "CZQM_L_APP", "CZQM_CTR", "CZQX_CTR"],
    "CYQM": ["CYQM_*GND", "CYQM_*TWR", "CYQM_APP", "CYSJ_APP", "CZQM_L_APP", "CZQM_CTR", "CZQX_CTR",
             "CZQM_C_CTR", "CZQM_R_CTR"],
    "CYFC": ["CYFC_*GND", "CYFC_*TWR", "CYSJ_APP", "CYQM_APP", "CZQM_L_APP", "CZQM_CTR", "CZQX_CTR"],
    "CYYT": ["CYYT_*GND", "CYYT_*TWR", "CYYT_APP", "CZQX_L_CTR", "CZQX_S_CTR", "CZQX_CTR", "CZQX_N_CTR",
             "CZQM_CTR", "CZQM_R_CTR"],
    "CYQX": ["CYQX_*GND", "CYQX_*TWR", "CYQX_APP", "CZQX_L_CTR", "CZQX_S_CTR", "CZQX_N_CTR", "CZQX_CTR",
             "CZQM_CTR", "CZQM_R_CTR"],
    "CYYR": ["CYYR_*DEL", "CYYR_*GND", "CYYR_*TWR", "CYYR_APP", "CZQX_L_CTR", "CZQX_N_CTR", "CZQX_CTR",
             "CZQM_CTR", "CZQM_R_CTR"],
}
# PDC is offered "FROM" the owning unit's callsign prefix (the station a pilot asks by datalink).
UNIT_VOICE = {"CYHZ": "HALIFAX", "CYZX": "GREENWOOD", "CYQM": "MONCTON", "CYSJ": "SAINT JOHN",
              "CYFC": "FREDERICTON", "CYYT": "SAINT JOHNS", "CYQX": "GANDER", "CYYR": "GOOSE BAY",
              "CZQM": "MONCTON CENTRE", "CZQX": "GANDER CENTRE"}

# Approaches advertised per runway (checked against AIRAC 2612 navdata).
# RNAV advertised -> pilots inform ATC of their requested approach on initial contact (MATS 2.13
# "RNAV Approaches on ATIS"). Wording stays generic ("ATC", no unit or frequency): vACC positions
# and frequencies differ from real world, and the line keeps its MATS place before the runways.
APCH = {
    "CYHZ": {"05": "RNAV Z OR Y OR LOC", "14": "RNAV Z OR Y OR ILS", "23": "RNAV Z OR Y OR ILS", "32": "RNAV Z OR Y"},
    "CYZX": {"08": "RNAV", "12": "RNAV", "26": "RNAV OR ILS", "30": "RNAV"},
    "CYQM": {"06": "RNAV Z OR Y OR ILS", "11": "RNAV Z OR Y", "24": "RNAV Z OR Y", "29": "RNAV Z OR Y OR ILS"},
    "CYFC": {"09": "RNAV Z OR Y OR ILS", "15": "RNAV Z OR Y", "27": "RNAV Z OR Y", "33": "RNAV Y"},
    "CYYT": {"10": "RNAV Z OR Y OR ILS", "16": "RNAV Z OR Y OR ILS", "28": "RNAV Z OR Y OR ILS", "34": "RNAV Z OR Y"},
    "CYQX": {"03": "RNAV OR ILS", "13": "RNAV OR ILS", "21": "RNAV", "31": "RNAV"},
    "CYYR": {"08": "RNAV OR ILS", "15": "RNAV", "26": "RNAV", "33": "RNAV"},
}
REQ = "INFORM ATC OF REQ APCH ON INITIAL CTC"


def preset_name(name):
    """One spelling for preset names: 'RWY 05', 'RWY 05 / 32', 'RWY 23 CAT II', 'RWY 24D / 29A'."""
    rw = re.findall(r"\b\d{2}[AD]?\b", name)
    cat = re.search(r"\bCAT (II|III)\b", name)
    return "RWY " + " / ".join(rw) + (f" CAT {cat.group(1)}" if cat else "")


GEN = "https://atfm.momentaryshutter.com/api/v1/atis/{icao}/{kind}?preset={preset}&metar=$metar&letter=$atiscode&arr=$arrrwy&dep=$deprwy&arptcond=$arptcond&notams=$notams"


def preset_text(icao, name):
    """Approach and runway statement for a preset, from its name."""
    m = re.search(r"\bCAT (II|III)\b", name)
    rwys = re.findall(r"\b(\d{2})([AD]?)\b", name)
    if m:  # CAT II / III preset: single runway
        cat = {"II": "2", "III": "3"}[m.group(1)]
        r = rwys[0][0]
        return f"APCH ILS CAT {cat} RWY {r}. LDG AND DEP RWY {r}."
    if any(f for _, f in rwys):  # LAHSO preset, e.g. 24D / 29A
        dep = [r for r, f in rwys if f == "D"][0]
        arr = [r for r, f in rwys if f == "A"][0]
        a = APCH[icao][arr]
        req = f", {REQ}" if "RNAV" in a else ""
        return f"APCH {a} RWY {arr}{req}. LDG RWY {arr}, DEP RWY {dep}."
    rs = [r for r, _ in rwys]
    parts = [f"{APCH[icao][r]} RWY {r}" for r in rs]
    apch = "APCH " + ", ".join(parts)
    if any("RNAV" in APCH[icao][r] for r in rs):
        apch += (", " if len(rs) == 1 else ". ") + REQ
    rw = " AND ".join(rs)
    return f"{apch}. LDG AND DEP RWY {rw}."


# ---------------------------------------------------------------- shared format
def fix_format(f, var):
    f["surfaceWind"]["magneticVariation"] = {"enabled": True, "magneticDegrees": var}
    sw = f["surfaceWind"]
    sw["speakWindSpeedGroupFormat"] = True   # EIGHTEEN GUSTING TWENTY-EIGHT, as in MATS 2.13
    sw["standard"]["template"]["voice"] = "WIND {wind_dir} AT {wind_spd}"
    sw["standardGust"]["template"]["voice"] = "WIND {wind_dir} AT {wind_spd} GUSTING {wind_gust}"
    sw["variable"]["template"]["voice"] = "WIND VARIABLE AT {wind_spd}"
    sw["variableGust"]["template"]["voice"] = "WIND VARIABLE AT {wind_spd} GUSTING {wind_gust}"
    sw["variableDirection"]["template"]["voice"] = "VARIABLE BETWEEN {wind_vmin} AND {wind_vmax}"
    sw["calm"]["template"]["voice"] = "WIND CALM"
    vis = f["visibility"]
    vis["fractionVoice"] = {k: v.rstrip(".") for k, v in vis["fractionVoice"].items()}
    cl = f["clouds"]
    cl["types"]["FEW"]["voice"] = "{altitude} few"
    cl["types"]["VV"]["voice"] = "vertical visibility {altitude}"
    f["dewpoint"]["template"]["voice"] = "DEW POINT {dewpoint}"
    f["observationTime"]["template"]["voice"] = ", WEATHER AT {time} ZULU {special}"
    f["closingStatement"] = {"autoIncludeClosingStatement": True,
                             "template": {"text": "INFORM ATC INFO {letter}",
                                          "voice": " INFORM A T C THAT YOU HAVE INFORMATION {letter|word}."}}


# Template: the weather elements one by one so that RVR is left out (MATS 2.13: no RVR on the ATIS).
TEMPLATE = ("{icao} ATIS [ATIS_CODE] [OBS_TIME] [WIND] [VIS] [PRESENT_WX] [CLOUDS] [TEMP] [DEW] [PRESSURE] "
            "[ARPT_COND] [NOTAMS]")

# ---------------------------------------------------------------- contractions and patterns
def contractions(icao):
    c = [
        (icao, icao, AIRPORTS[icao]["name"]),
        ("ATIS", "ATIS", "INFORMATION"),
    ]
    for a, d in AIRPORTS.items():
        if a != icao:
            c.append((a, a, d["city"]))
    c += [
        ("ATC", "ATC", "A T C"),
        ("APCH", "APCH", "APPROACH"),
        ("LDG", "LDG", "LANDING"),
        ("DEP", "DEP", "DEPARTING"),
        ("RNAV", "RNAV", "R NAV"),
        ("ILS", "ILS", "I L S"),
        ("LOC", "LOC", "LOCALIZER"),
        ("REQ", "REQ", "REQUESTED"),
        ("CTC", "CTC", "CONTACT"),
        ("W", "W", "WHISKEY"),
        ("X", "X", "X RAY"),
        ("Y", "Y", "YANKEE"),
        ("Z", "Z", "ZULU"),
        ("LAHSO", "LAHSO", "LAND AND HOLD SHORT OPERATIONS"),
        ("RSC", "RSC", "RUNWAY SURFACE CONDITION"),
        ("CRFI", "CRFI", "FRICTION INDEX"),
        ("PCT", "PCT", "PERCENT"),
        ("AVBL", "AVBL", "AVAILABLE"),
        ("AUTH", "AUTH", "AUTHORIZED"),
        ("OPS", "OPS", "OPERATIONS"),
        ("NM", "NM", "NAUTICAL MILES"),
        ("PRLL", "PRLL", "PARALLEL"),
        ("CNTR", "CNTR", "CENTRE"),
        ("FRM", "FRM", "FROM"),
        ("VISL", "VISL", "VISUAL"),
    ]
    return [{"variableName": re.sub(r"\W", "_", t), "text": t, "voice": v} for _, t, v in c]


MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
FULL = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER",
        "NOVEMBER", "DECEMBER"]

PATTERNS = [
    # RSC, condensed form when all thirds are reported the same (MATS 2.13 RSC Condensed Phraseology).
    (r"RSC (\d{1,2}[LCR]?) ([0-6])/([0-6])/([0-6]) ([^,.]+)\.",
     "RUNWAY SURFACE CONDITION RUNWAY $runway($1), CONDITION CODE $2 $3 $4, ALL THIRDS REPORTED AS $5."),
    (r"RSC (\d{1,2}[LCR]?) ([0-6])/([0-6])/([0-6])",
     "RUNWAY SURFACE CONDITION RUNWAY $runway($1), CONDITION CODE $2 $3 $4,"),
    (r"\bSN\b", "SNOW"),
    (r"\b1/8IN\b", "ONE EIGHTH INCH"),
    (r"\b1/4IN\b", "ONE QUARTER INCH"),
    (r"\b3/8IN\b", "THREE EIGHTHS INCH"),
    (r"\b1/2IN\b", "ONE HALF INCH"),
    (r"\b3/4IN\b", "THREE QUARTERS INCH"),
    (r"\b1IN\b", "ONE INCH"),
    (r"\b(\d+)IN\b", "{$1} INCHES"),
    (r"\b1FT\b", "ONE FOOT"),
    (r"\b(\d+)FT\b", "{$1} FEET"),
    (r"\b(\d{1,3}) PCT\b", "{$1} PERCENT"),
    (r"\bRWY\b(?!\s*\d)", "RUNWAY"),
    (r"\bCAT 2\b", "CATEGORY TWO"),
    (r"\bCAT 3\b", "CATEGORY THREE"),
    (r"CY([ADR])([0-9]+)", "C Y $1 $digits($2)"),
    (r"VALID ([A-Za-z]{3}) ([0-9]{1,2}) ([0-9]{4}) - ([A-Za-z]{3}) ([0-9]{1,2}) ([0-9]{4})",
     "VALID $1 $2 at $3 until $4 $5 at $6."),
] + [(rf"(?<=VALID |until ){m}\b", f) for m, f in zip(MONTHS, FULL) if m != f]


# Dry runway proxy for LAHSO: no precipitation reported (MATS 2.13: LAHSO needs a dry runway,
# ceiling 1000 ft or more and visibility 3 SM or more). The controller still ticks it.
LAHSO_WX = "ceiling >= 1000ft AND visibility >= 3sm AND weather EXCLUDES RA,DZ,SN,SG,PL,GR,GS,IC,UP,TS"
LAHSO = {"CYHZ": None, "CYQM": ("29", "24")}

# ---------------------------------------------------------------- airport conditions
def definitions(icao, old):
    a = AIRPORTS[icao]
    defs, pats = [], []

    def add(text, cond=None, wx=None, enabled=True):
        d = {"text": text, "ordinal": len(defs) + 1, "enabled": enabled}
        if cond:
            d["onlineCondition"] = cond
        if wx:
            d["weatherCondition"] = wx
        defs.append(d)

    # LAHSO: ticked by the controller, and only shown when the weather allows it.
    if icao in LAHSO:
        pair = LAHSO[icao]
        hs = f" LDG RWY {pair[0]} HOLD SHORT RWY {pair[1]}," if pair else ""
        add(f"LAHSO IN EFFECT,{hs} INFORM ATC ON INITIAL CTC IF UNABLE.", wx=LAHSO_WX, enabled=False)
    # One PDC line at a time, from whichever unit owns the airport (OWNERS order).
    chain = OWNERS[icao]
    units = []                       # prefix -> list of "(these) NOT (earlier)" terms
    for i, cs in enumerate(chain):
        unit = cs.split("_")[0]
        if not units or units[-1][0] != unit:
            units.append((unit, [], chain[:i]))
        units[-1][1].append(cs)
    terms = {}
    for unit, mine, earlier in units:
        t = "(" + ", ".join(mine) + ")" + (" NOT (" + ", ".join(earlier) + ")" if earlier else "")
        terms.setdefault(unit, []).append(t)
    for unit, ts in terms.items():
        add(f"DATALINK PDC AVBL FRM {unit}.", cond=ts[0] if len(ts) == 1 else " OR ".join(f"({t})" for t in ts))
        pats.append((rf"DATALINK PDC AVBL FRM {unit}\.",
                     f"PRE DEPARTURE CLEARANCE AVAILABLE BY DATALINK FROM {UNIT_VOICE[unit]}."))
    # Stop bars (XPGuard) where the profile had them, same wording everywhere.
    xp = [x for x in old if "XPGUARD" in (x.get("text") or "")]
    if xp:
        add("XPGUARD STOP BARS IN USE, SEE XPGUARD.NET.", enabled=False)  # off by default: most controllers don't run it
        pats.append((r"XPGUARD STOP BARS IN USE, SEE XPGUARD\.NET\.",
                     "STOP BARS IN USE."))
    # ATFM tool notice, kept as it was set (on/off), spoken properly.
    at = [x for x in old if re.search(r"\bATFM\b|FLOW MANAGEMENT", x.get("text") or "")]
    if at:
        add("ATFM IN USE, UPDATE YOUR TOBT AT VATS.IM/VDGS.", enabled=False)  # off by default: tick when ATFM is running
        pats.append((r"ATFM IN USE, UPDATE YOUR TOBT AT VATS\.IM/VDGS\.",
                     "AIR TRAFFIC FLOW MANAGEMENT IN USE, UPDATE YOUR TARGET OFF BLOCK TIME, SEE VATS DOT I M SLASH V D G S."))
    # Low visibility (MATS 2.13 item 8): a NOTAM definition so it follows the RSC, at the
    # airports with low visibility operations.
    notams = []
    if a["lvp"]:
        notams.append({"text": "LOW VISIBILITY PROCEDURES IN EFFECT.", "ordinal": 1, "enabled": True,
                       "weatherCondition": "rvr <= 1200ft AND rvr >= 600ft"})
        notams.append({"text": "LOW VISIBILITY PROCEDURES IN EFFECT. ARR AND DEP NOT AUTH.", "ordinal": 2,
                       "enabled": True, "weatherCondition": "rvr < 600ft"})
        pats.append((r"ARR AND DEP NOT AUTH\.", "ARRIVALS AND DEPARTURES NOT AUTHORIZED."))
    return defs, notams, pats


def normalise(profile):
    p = copy.deepcopy(profile)
    base_format = copy.deepcopy(p["stations"][0]["atisFormat"])
    for st in p["stations"]:
        icao = st["identifier"]
        a = AIRPORTS[icao]
        st["atisFormat"] = copy.deepcopy(base_format)
        fix_format(st["atisFormat"], a["var"])
        defs, notams, extra = definitions(icao, st.get("airportConditionDefinitions", []))
        st["airportConditionDefinitions"] = defs
        st["notamDefinitions"] = notams
        st["airportConditionsBeforeFreeText"] = False
        st["notamsBeforeFreeText"] = False
        st["contractions"] = contractions(icao)
        pats = extra + PATTERNS
        st["patterns"] = [{"pattern": pt, "text": "$0", "voice": v} for pt, v in pats]
        for pr in st["presets"]:
            pr["name"] = preset_name(pr["name"])
            pr["airportConditions"] = preset_text(icao, pr["name"])
            eg = pr.setdefault("externalGenerator", {"enabled": False})
            q = pr["name"].replace(" ", "%20").replace("/", "%2F")
            eg["textUrl"] = GEN.format(icao=icao, kind="text", preset=q)
            eg["voiceUrl"] = GEN.format(icao=icao, kind="voice", preset=q)
            pr["template"] = TEMPLATE.format(icao=icao)
            pr["notams"] = ""
    return p


def render(d, like):
    """Same layout as the existing file (indent, line endings)."""
    indent = 2
    for line in like.splitlines()[1:]:
        if line.strip():
            indent = len(line) - len(line.lstrip(" "))
            break
    out = json.dumps(d, indent=indent, ensure_ascii=False) + "\n"
    return out.replace("\n", "\r\n") if "\r\n" in like else out


def main():
    raw = PROFILE.read_text(encoding="utf-8-sig")
    out = normalise(json.loads(raw))
    if normalise(out) != out:
        raise SystemExit("normaliser is not idempotent")
    text = render(out, raw)
    if "--check" in sys.argv:
        if text != raw.lstrip("\ufeff"):
            print(f"{PROFILE.name} is not normalised: run python3 vATIS/tools/normalize_profile.py")
            return 1
        print(f"{PROFILE.name} is normalised")
        return 0
    if "--print" in sys.argv:
        sys.stdout.write(text)
        return 0
    PROFILE.write_text(text, encoding="utf-8", newline="")
    print("wrote", PROFILE.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
