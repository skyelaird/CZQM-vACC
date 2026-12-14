# vATIS profiles — Moncton FIR (CZQM/CZQX)

Import in vATIS with **Profiles → Import**.

**Download** (always the current files):
- Standard: <https://github.com/skyelaird/CZQM-vACC/releases/download/vatis-latest/vATIS_Profile_-_Moncton_FIR_2027.json>

**Updates are automatic.** The profile carries an update address and a serial
(vATIS: General tab, "Profile Serial"). Each time vATIS starts it checks the
address and replaces the profile when a higher serial is published, keeping
your voice pack and any name you gave the profile. Copies imported before
serial 2026121401 have no update address: import once more.

The download links are republished automatically whenever the profiles change on `main`
(`.github/workflows/vatis-release.yml`); each version is also kept as a dated
`vatis-…` release.

Stations: CYHZ, CYQM, CYFC, CYZX (CZQM); CYYT, CYQX, CYYR (CZQX). Voice UK Female, 120 WPM.

**The standard profile is built by vATIS on your PC** (since serial 2026121406):
what you see in the vATIS window is what is transmitted, ticked airport
conditions and typed text work as normal.

`vATIS_Profile_-_Moncton_FIR_2027_local.json` is now the same profile and is
kept only for existing installs. `vATIS_Profile_-_Moncton_FIR_2027_beta.json`
is superseded and kept only so existing links work: delete "Moncton FIR 2027
beta" in vATIS if you have it.

## RSC (runway surface condition)

vATIS cannot fetch NOTAMs, so the RSC goes in the **NOTAMs** box:

1. Open <https://atfm.momentaryshutter.com/rsc.html>, pick the airport and the
   runways in use, copy the line.
2. Paste it into the station's NOTAMs free text.

The line is already cut to what pilots set braking for: runway, condition
codes, contaminant and validity (e.g. `RSC 23 5/5/5 100 PCT WET. VALID DEC 14
1344 - DEC 14 2144.`); the profile's patterns speak it ("RUNWAY SURFACE
CONDITION TWO THREE. FIVE. FIVE. FIVE. ONE HUNDRED PERCENT WET. VALID DECEMBER
14 AT 1344 UNTIL DECEMBER 14 AT 2144."). An automatic version (a EuroScope
plugin that fills the NOTAMs box for the runway in use) is in development.

## Server-built ATIS (optional, not used by these profiles)

Each preset still carries the CZQM ATIS server's address with the external
generator switched off. The server builds the same ATIS plus the RSC
automatically (<https://atfm.momentaryshutter.com>, setup:
github.com/skyelaird/vatis-atis-generator), but vATIS sends it nothing you
tick or type, and its window does not show what the server transmitted.

## Notes for editors

- **Raise `updateSerial` in every profile you change** (format `YYYYMMDDnn`,
  e.g. `2026121402`). The publish workflow fails if a profile changes without
  a higher serial, because vATIS would never install it.

- Weather conditions need units: in vATIS a bare `rvr <= 1200` means metres;
  write `rvr <= 1200ft`.
- RSC voice relies on the station patterns (RSC, fractions of an inch, FT, PCT,
  RWY) and the `RSC` contraction. Check changes in the vATIS Sandbox with a
  real RSC.
- The ATIS server keeps its own copy (atfm-tools `data/vatis/moncton-fir-2027.json`).
  Keep it in step if the server-built ATIS is to stay usable.
