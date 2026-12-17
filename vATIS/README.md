# vATIS profiles — Moncton FIR (CZQM/CZQX)

Import in vATIS with **Profiles → Import**. Pick one of the two:

| Profile | Built by | Airport conditions / NOTAMs | RSC |
|---|---|---|---|
| **Standard** — "Moncton FIR 2027" | vATIS on your PC | as you set them in the vATIS window | paste from rsc.html, or the RSC Link plugin |
| **Auto** — "Moncton FIR 2027 auto" | the CZQM ATIS server | none | automatic, for the runways in use |

**Download** (always the current files):
- Standard: <https://github.com/skyelaird/CZQM-vACC/releases/download/vatis-latest/vATIS_Profile_-_Moncton_FIR_2027.json>
- Auto: <https://github.com/skyelaird/CZQM-vACC/releases/download/vatis-latest/vATIS_Profile_-_Moncton_FIR_2027_auto.json>

Both can be installed side by side.

**Updates are automatic.** Each profile carries an update address and a serial
(vATIS: General tab, "Profile Serial"). Each time vATIS starts it checks the
address and replaces the profile when a higher serial is published, keeping
your voice pack and any name you gave the profile. Copies imported before
serial 2026121401 have no update address: import once more.

The download links are republished automatically whenever the profiles change
on `main` (`.github/workflows/vatis-release.yml`); each version is also kept as
a dated `vatis-…` release.

Stations: CYHZ, CYQM, CYFC, CYZX (CZQM); CYYT, CYQX, CYYR (CZQX). Voice UK Female, 120 WPM.

## Standard profile

Built by vATIS: what you see in the vATIS window is what is transmitted.
Ticked and weather/online-activated airport conditions (LAHSO, LVP, PDC, …)
and typed text work as normal.

### RSC (runway surface condition)

vATIS cannot fetch NOTAMs, so the RSC goes in the **NOTAMs** box:

1. Open <https://atfm.momentaryshutter.com/rsc.html>, pick the airport and the
   runways in use, copy the line.
2. Paste it into the station's NOTAMs free text.

The line is already cut to what pilots set braking for: runway, condition
codes, contaminant and validity (e.g. `RSC 23 5/5/5 100 PCT WET. VALID DEC 14
1344 - DEC 14 2144.`); the profile's patterns speak it ("RUNWAY SURFACE
CONDITION TWO THREE. FIVE. FIVE. FIVE. ONE HUNDRED PERCENT WET. VALID DECEMBER
14 AT 1344 UNTIL DECEMBER 14 AT 2144.").

A EuroScope plugin (CZQM RSC Link, in testing) does this for you: it writes the
RSC for the active runways into the NOTAMs box and keeps it current, so it
stays visible in the vATIS window.

## Auto profile

The "old-fashioned" ATIS, built by the CZQM ATIS server
(<https://atfm.momentaryshutter.com>, source: github.com/skyelaird/vatis-atis-generator):

- the weather from the METAR;
- the runway preset's approach / departure text;
- the RSC for the runways in use, automatically.

Nothing else. It has no airport condition or NOTAM definitions (LAHSO, LVP,
PDC, …), and **anything you type in the Airport Conditions or NOTAMs boxes is
not published** — vATIS does not send those boxes to an external generator.
Change runways by changing the preset. If the server can't be reached, vATIS
reports the error and publishes no ATIS: switch to the standard profile.

## Notes for editors

- **Edit the standard profile only.** The auto profile is generated from it:
  run `python3 vATIS/tools/make_auto_profile.py` and commit both files. The
  publish workflow fails if the auto profile is out of step.
- **Raise `updateSerial` in the standard profile on every change** (format
  `YYYYMMDDnn`, e.g. `2026121402`); the auto profile takes the same serial.
  The workflow fails if a profile changes without a higher serial, because
  vATIS would never install it.
- `vATIS_Profile_-_Moncton_FIR_2027_local.json` is a copy of the standard
  profile (`cp` it after every change; the workflow checks), kept so that
  installs of the old "local" profile update to the standard one.
- Weather conditions need units: in vATIS a bare `rvr <= 1200` means metres;
  write `rvr <= 1200ft`.
- RSC voice relies on the station patterns (RSC, fractions of an inch, FT, PCT,
  RWY) and the `RSC` contraction. Check changes in the vATIS Sandbox with a
  real RSC.
- The ATIS server builds the auto profile's text from its own copy of the
  profile (atfm-tools `data/vatis/moncton-fir-2027.json`): keep the presets'
  approach / departure text in step with the standard profile.
