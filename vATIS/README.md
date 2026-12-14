# vATIS profiles — Moncton FIR (CZQM/CZQX)

Import in vATIS with **Profiles → Import**. Both can be installed side by side.

| File | ATIS built by | Use |
|---|---|---|
| `vATIS_Profile_-_Moncton_FIR_2027.json` | vATIS on the controller's PC | Standard profile, and the fallback for the beta |
| `vATIS_Profile_-_Moncton_FIR_2027_beta.json` | the CZQM ATIS server (vATIS external generator) | Same wording, plus live RSC for the runways in use and PDC lines only when the issuing unit is online |

Stations: CYHZ, CYQM, CYFC, CYZX (CZQM); CYYT, CYQX, CYYR (CZQX). Voice UK Female, 120 WPM.

## Beta: what is different

- **RSC** from NAV CANADA NOTAMs is added to the NOTAMs part for the preset's
  runways and kept current automatically.
- **Wording comes from the server's copy of the 2027 profile**, not from the
  imported file; voice, speech rate and frequencies still come from the import.
  XPGUARD and the ATFM test line are switched off on the server.
- **Typed free text is not sent** to the server by vATIS. For a one-off item,
  switch to the standard profile.
- **If the server is unreachable** vATIS reports that it failed to build the
  ATIS: switch to the standard profile.
- `[brackets]` appear as `(parentheses)`.

Server: <https://atfm.momentaryshutter.com> (preview and setup:
github.com/skyelaird/vatis-atis-generator).

## Notes for editors

- Weather conditions need units: in vATIS a bare `rvr <= 1200` means metres;
  write `rvr <= 1200ft`.
- RSC voice relies on the station patterns (RSC, fractions of an inch, FT, PCT,
  RWY) and the `RSC` contraction. Check changes in the vATIS Sandbox with a
  real RSC.
- After changing the standard profile, the server copy must be updated too
  for the beta to follow.
