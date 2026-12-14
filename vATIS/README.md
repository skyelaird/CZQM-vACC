# vATIS profiles — Moncton FIR (CZQM/CZQX)

Import in vATIS with **Profiles → Import**. Both can be installed side by side.

**Download** (always the current files):
- Standard: <https://github.com/skyelaird/CZQM-vACC/releases/download/vatis-latest/vATIS_Profile_-_Moncton_FIR_2027.json>
- Local fallback: <https://github.com/skyelaird/CZQM-vACC/releases/download/vatis-latest/vATIS_Profile_-_Moncton_FIR_2027_local.json>

**Updates are automatic.** Both profiles carry an update address and a serial
(vATIS: General tab, "Profile Serial"). Each time vATIS starts it checks the
address and replaces the profile when a higher serial is published, keeping
your voice pack and any name you gave the profile. Copies imported before
serial 2026121401 have no update address: import once more.

The download links are republished automatically whenever the profiles change on `main`
(`.github/workflows/vatis-release.yml`); each version is also kept as a dated
`vatis-…` release.

| File | ATIS built by | Use |
|---|---|---|
| `vATIS_Profile_-_Moncton_FIR_2027.json` | the CZQM ATIS server (vATIS external generator) | **Standard profile.** Live RSC for the runways in use, PDC lines only when the issuing unit is online |
| `vATIS_Profile_-_Moncton_FIR_2027_local.json` | vATIS on the controller's PC | Fallback when the server is unreachable, or for typed free text |

Stations: CYHZ, CYQM, CYFC, CYZX (CZQM); CYYT, CYQX, CYYR (CZQX). Voice UK Female, 120 WPM.

The standard profile keeps the ID of the earlier 2027 profile, so importing it
replaces that one. `vATIS_Profile_-_Moncton_FIR_2027_beta.json` is superseded
and kept only so existing links work: if you imported "Moncton FIR 2027 beta",
delete it in vATIS and import the standard profile.

## Server-built profile: what is different

- **RSC** from NAV CANADA NOTAMs is added to the NOTAMs part for the preset's
  runways and kept current automatically.
- **Wording comes from the server's copy of the 2027 profile**, not from the
  imported file; voice, speech rate and frequencies still come from the import.
  XPGUARD and the ATFM test line are switched off on the server.
- **Airport conditions and NOTAMs you select or type in vATIS are not sent** to
  the server yet: it uses its own copy (so LAHSO and other ticked items don't
  appear). The profile already asks for them (`$arptcond`, `$notams`); a vATIS
  change adding those variables has been proposed. Until it ships, for a one-off
  item switch to the local profile.
- **If the server is unreachable** vATIS reports that it failed to build the
  ATIS: switch to the local profile.
- `[brackets]` appear as `(parentheses)`.

Server: <https://atfm.momentaryshutter.com> (preview and setup:
github.com/skyelaird/vatis-atis-generator).

## Notes for editors

- **Raise `updateSerial` in every profile you change** (format `YYYYMMDDnn`,
  e.g. `2026121402`). The publish workflow fails if a profile changes without
  a higher serial, because vATIS would never install it.

- Weather conditions need units: in vATIS a bare `rvr <= 1200` means metres;
  write `rvr <= 1200ft`.
- RSC voice relies on the station patterns (RSC, fractions of an inch, FT, PCT,
  RWY) and the `RSC` contraction. Check changes in the vATIS Sandbox with a
  real RSC.
- Wording lives in the server copy (atfm-tools `data/vatis/moncton-fir-2027.json`).
  Change it there and in the local profile together, or the two drift apart.
