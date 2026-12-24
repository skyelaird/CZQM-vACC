# GNG package source

This folder is the source of the CZQQ packages on GNG. Change a file here first, then send it to GNG.

`CZQM-CZQX-FULL-PACKAGE`, `CZQM_TopSky` and `CZQM-CZQX-UPDATE` are built every AIRAC. [`packages.csv`](packages.csv) lists each file and the packages it goes in.

## Changing a file

1. Change it here and merge to `main`.
2. In GNG, open **Files > Upload** and click **Download GITHUB**. GNG does not update by itself.
3. If the file is new, tick it for the right packages on the same page, and add it to `packages.csv`.
4. Rebuild the packages.

If someone changes a file directly in GNG, copy the change back here.

## GNG settings

Set these in **NAV > Settings**, for each FIR:

| Setting | Value |
|---|---|
| `Github_url` | `https://github.com/skyelaird/CZQM-vACC/zipball/main` |
| `Github_path` | `GNG/` |

## What GNG reads

| Folder | How it gets to GNG |
|---|---|
| `ASR`, `Plugins`, `Settings`, `Sounds`, `Other` | **Download GITHUB** |
| `ROOT` | Upload by hand to the ROOT folder in **Files > Upload** |
| `Alias` | Copy by hand into GNG's Alias page |

## Package files that are not here

| File | Why | Where it comes from |
|---|---|---|
| `Plugins/XPGuard/XPGuardES.dll` | Not published here without its author's agreement | GNG upload |
| `Plugins/isec.txt` | Navigraph data | GNG upload |
| `NavData/`, `ICAO/`, sector files, `Settings/VoiceChannels.txt` | GNG generates them for each AIRAC | GNG |

GNG also holds old files that are in no released package (vSMR, CANscope.dll, a screenshot and `~` backups). They are not kept here.

## Not in GNG yet

These files are newer here than in GNG (23 December 2026). Remove each line once GNG has the file.

- `Plugins/TopSky2.6/TopSkyMSAW.txt`: 6 November build. GNG still has the September version, which gives false alerts. The approach path altitudes (`APM_VERT_LIM`) are provisional.
- `Plugins/TopSky2.6/TopSkySoundSTCA.wav`
- `ASR/CZQM_CTR_TS.asr`, `ASR/NF_APP_TS.asr`, `ASR/QM_LO_APP_TS.asr`
- `ASR/GND/CYQM_GND.asr`, `ASR/GND/CYHZ_GRP_GND.asr`
- `Settings/QM/General.txt`
- `Plugins/GRP/ICAO_Airlines_Virtual.txt`: new, so it also has to be ticked for its packages.

## Legacy displays

The CSiT and CAATS profiles, with the displays and settings they use, are kept for visitors who want them. They are not supported and not updated, and some of their boundary names no longer exist in the sector file. They go in `CZQM-CZQX-FULL-PACKAGE` only. Leave them in this folder as they are, so the repository and GNG hold the same copy.

## Rules

- **This repository is public.** Never add `TopSkyCPDLChoppieCode.txt`, `xpguard-token.txt`, or a `.prf` or settings file with a saved login. The vSMR password on line 26 of `CAATS Plug-in settings.txt` and `CSIT Plug-in settings.txt` is blank on purpose.
- `MAESTROsettings.txt` includes the shared MAESTRO login on purpose. Controllers need it to run as MASTER. If the password changes on the server, change it here and rebuild the packages.
- Git keeps these files byte for byte, including line endings.
- Every ASR must have its `SECTORFILE:` and `SECTORTITLE:` lines blank or absent. They otherwise carry a path from someone's computer.
- Don't copy a live file over blindly. EuroScope saves your own window positions and list layouts in it.
