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

## One construct for every station

All seven stations follow one construct, NAV CANADA MATS 2.13 (TWR) *ATIS
Format*: aerodrome name and letter; weather (time, wind with gusts, visibility,
weather, sky with ceiling, temperature, dew point, altimeter); approach in use;
landing and departing runways; airport conditions; RSC; low visibility
procedures; "INFORM A-T-C THAT YOU HAVE INFORMATION …". No RVR on the ATIS.

`tools/normalize_profile.py` owns that construct: the shared ATIS format, the
contractions and patterns, the preset names and approach text, and the
airport-condition definitions (PDC, LAHSO, XPGuard, ATFM, LVP). Change the
tables at the top of that script, not the profile, then run it.

- Approaches per runway come from the `APCH` table (AIRAC navdata). More than
  one approach on offer → "INFORM ATC OF REQ APCH ON INITIAL CTC".
- PDC: one line at a time, from the unit that owns the airport — the owner
  chains of the airport's DEL/GND/TWR sectors in the vACC .ese (`OWNERS`
  table), first online wins. Exact callsigns, so high and specialty sectors
  (CZQM_1_CTR, CZQM_DG_CTR, CYHZ_FI_APP …) never trigger it; relief logins of
  the airport's own DEL/GND/TWR (CYHZ_1_TWR) do. Update `OWNERS` when the
  .ese ownership changes.
- LAHSO: ticked by the controller, and shown only with ceiling ≥ 1000 ft,
  visibility ≥ 3 SM and no precipitation reported.
- Low visibility procedures (CYHZ, CYYT): automatic from RVR, placed after the
  RSC.
- Magnetic variation 20° W at every station: vATIS applies it unrounded and the
  wind is given to 10°, so the CFS values (17–20° W) round to 20.

## Notes for editors

- **Edit the standard profile only, through the normaliser.**
  `python3 vATIS/tools/normalize_profile.py`, then
  `python3 vATIS/tools/make_auto_profile.py`, then copy to `_local`, and
  commit all three. The publish workflow fails if the standard profile is not
  normalised or the auto profile is out of step.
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
