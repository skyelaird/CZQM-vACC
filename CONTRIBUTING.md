# Contributing

Found a mistake but don't want to edit files? Open an [issue](../../issues/new) or say so on the CZQM/CZQX vACC Discord. Include the package name, the AIRAC and a screenshot.

## Where things go

| What | Where |
|---|---|
| Supported plugins, their settings, displays (ASR) and sounds | [`GNG/`](GNG/). GNG builds the EuroScope packages from this folder |
| Rates, taxi zones and SID intervals for the CDM plugin | `CDM/` |
| ATIS profiles | `vATIS/` |
| Map-building tools | `GroundRadar/tools/` and `TopSky/Tools/` |
| Legacy displays (CSiT, CAATS, CANscope) and VATCAN plugins | Not here. They are kept in GNG as they are and are not updated |
| Sector file, alias and profiles | Not here. They are edited in GNG. Open an issue |

## Making a change

1. Edit the file on GitHub (the pencil button), or in your own fork. GitHub makes a copy for you if you don't have write access.
2. Try it in EuroScope first.
3. Open a pull request. Say what you changed, why, and how you tested it. Keep one subject per pull request.

Every change to `main` goes through a pull request. A change in `GNG/` reaches controllers when a maintainer rebuilds and publishes the packages. **A change in `CDM/` is live as soon as it is merged.**

## Before you open it

This repository is public.

- **No passwords or logon codes.** Never add `TopSkyCPDLChoppieCode.txt`, `xpguard-token.txt`, or a `.prf` or settings file with your login. The one exception is the shared MAESTRO login in `MAESTROsettings.txt`, which is there on purpose.
- **No Navigraph data or sector files** (`.sct`, `.ese`, `isec.txt`).
- **No plugin files (`.dll`) without their author's agreement.** An open-source licence that allows it counts, as long as the licence and a link to the source go with the plugin.
- **Displays:** leave the `SECTORFILE:` and `SECTORTITLE:` lines blank. EuroScope fills them with a path from your computer.
- **Settings:** EuroScope saves your own window positions and list layouts in these files. Copy in only the lines you meant to change.
- **New file in `GNG/`:** add it to [`docs/gng-packages.csv`](docs/gng-packages.csv) with the packages it belongs in.
