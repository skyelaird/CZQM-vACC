# GNG package source

This folder holds the files that GNG takes from GitHub for the CZQQ packages: the supported plugins (TopSky, ground radar, MAESTRO, CDM, RDF, VCH, vSID, XPGuard), their displays and settings, and the sounds.

`CZQM-CZQX-FULL-PACKAGE`, `CZQM_TopSky` and `CZQM-CZQX-UPDATE` are built every AIRAC. [`docs/gng-packages.csv`](../docs/gng-packages.csv) lists each file, where it comes from and the packages it goes in.

## Changing a supported file

1. Change it here through a pull request and merge it to `main`.
2. In GNG (CZQQ), open **Files > Upload** and click **Download GITHUB**. GNG does not update by itself.
3. If the file is new, tick it for the right packages on the same page and add it to `docs/gng-packages.csv`. Existing ticks are kept.
4. Rebuild the packages, check them, then publish.

**UPDATE must not replace a controller's own setup.** The profile, the `ASR/` displays, `Settings/QM/` and `Other/Login profiles.txt` go in FULL and TopSky, not in UPDATE. If one of them has to reach everyone, for example new positions in the login profiles, tick it in UPDATE for that build, say so in the GNG news, and untick it afterwards.

GNG settings (**NAV > Settings**, CZQQ): `Github_url` = `https://github.com/skyelaird/CZQM-vACC/zipball/main`, `Github_path` = `GNG/`. If the address is set but nothing has been downloaded yet, GNG's package lists fail to load.

## One copy of each file

GNG keeps uploads and GitHub files separately and lists both. A file that is in both places shows twice, with nothing to tell the copies apart. So:

- **Don't upload a file to GNG if it is in this folder.**
- **Don't add a file here if it is kept as an upload in GNG.**

## Kept as uploads in GNG

| Files | Why |
|---|---|
| CSiT, CAATS, CANscope and other older displays and settings, and the VATCAN plugins | Legacy. Kept for visitors who want them, not supported and not updated. FULL package only |
| Profiles (`.prf`), `CZQQ.rwy`, `ipaddr.txt` | GNG does not read them from GitHub. Reference copies are in `ROOT/` |
| Alias | Edited on GNG's Alias page. A reference copy is in `Alias/` |
| `Plugins/XPGuard/XPGuardES.dll` | Not published here without its author's agreement |
| `Plugins/isec.txt` | Navigraph data |

GNG generates `NavData/`, `ICAO/`, the sector files and `Settings/VoiceChannels.txt`.

## ICAO files

`ICAO/` is the only copy of the airline, aircraft and airport lists (`.txt`). GNG updates it every AIRAC. TopSky and GRP files of the same name hold one line that points to it, so don't put the data in a plugin folder. GRP reads only the airline list.

`ICAO_Aircraft.json` is different: GNG does not generate it and each plugin needs its own copy, except vSID, which reads the GRP copy. `ICAO_Airlines_Virtual.txt` holds only the few callsigns that GNG lacks; pick the rest in GNG under Fictional/Historic Airlines.

## CDM

`Plugins/CDM/` holds the plugin (2.32) and our `CDMconfig.xml`. Rates and taxi zones stay in [`CDM/`](../CDM/) and are read live from `main`, so don't copy them here. SID intervals are switched off in the config.

**To update the plugin:** replace `CDM.dll` and `colors.txt` with the files from the [official release](https://github.com/rpuig2001/CDM/releases), check the release notes for new config lines, and update `README.txt`. Leave out `CDM.pdb`. The licence is GPL v3, so keep `LICENSE.txt` and the source link with it.

## vSID

`Plugins/vSID/` holds the plugin (0.16.0.1) and our settings. The SID rules are explained in [`docs/vsid.md`](../docs/vsid.md). It is for `JOEL-TEST` only for now: the package profiles do not load it and the departure list has no vSID columns yet.

**To update the plugin:** replace `vSID.dll` and `RNAV_List.json` with the files from the [official release](https://github.com/Gameagle/vsid/releases), check the release notes for new config lines, and update `README.txt` and `docs/vsid.md`. The licence is GPL v3, so keep `LICENSE.txt` and the source link with it.

## MSAW

`Plugins/TopSky2.6/TopSkyMSAW.txt` is the 6 November 2026 build. It is not ticked in any package yet. The approach path altitudes (`APM_VERT_LIM`) are provisional.

## Rules

- **This repository is public.** Never add `TopSkyCPDLChoppieCode.txt`, `xpguard-token.txt`, or a `.prf` or settings file with a saved login.
- `MAESTROsettings.txt` includes the shared MAESTRO login on purpose. Controllers need it to run as MASTER. If the password changes on the server, change it here and rebuild the packages.
- Every ASR must have its `SECTORFILE:` and `SECTORTITLE:` lines blank or absent. They otherwise carry a path from someone's computer.
- Don't copy a live file over blindly. EuroScope saves your own window positions and list layouts in it.
- Git keeps these files byte for byte, including line endings.
