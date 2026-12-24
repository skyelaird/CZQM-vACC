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
| `Plugins/Maestroplugin_1.1/MAESTROsettings.txt` | Holds the shared upload login | GNG upload. Copy [`MAESTROsettings.template.txt`](MAESTROsettings.template.txt) and fill in the two `System_Web_..._UL` lines |
| `Plugins/XPGuard/XPGuardES.dll` | Not published here without its author's agreement | GNG upload |
| `Plugins/isec.txt` | Navigraph data | GNG upload |
| `NavData/`, `ICAO/`, sector files, `Settings/VoiceChannels.txt` | GNG generates them for each AIRAC | GNG |

GNG also holds old files that are in no released package (vSMR, CANscope.dll, a screenshot and `~` backups). They are not kept here.

## Rules

- **This repository is public.** Never add `TopSkyCPDLChoppieCode.txt`, `MAESTROsettings.txt`, `xpguard-token.txt`, or a `.prf` or settings file with a saved login. The vSMR password on line 26 of `CAATS Plug-in settings.txt` and `CSIT Plug-in settings.txt` is blank on purpose.
- Git keeps these files byte for byte, including line endings.
- In 30 ASR files the `SECTORFILE` path is blank. GNG blanks it anyway when it builds a package.
