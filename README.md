# CZQM / CZQX vACC — Controller Resources

Source files and tools for Moncton (CZQM) and Gander Domestic (CZQX) controllers on VATSIM.

## Download the controller package

**Get the EuroScope package from GNG, not from this repository:**

### [files.aero-nav.com/CZQQ](https://files.aero-nav.com/CZQQ)

You need a VATSIM account and a free Navigraph account to download it.

| Package | Use |
|---|---|
| `CZQM-CZQX-FULL-PACKAGE` | Everything, ready to control. Install it once |
| `CZQM-CZQX-UPDATE` | Every AIRAC after that. Sector file, navdata and plugins; keeps your profile, displays, lists and login profiles |

The TopSky Complete, TopSky Data and Ground Radar releases that used to be published here are obsolete. Don't install them.

## Other tools

| Tool | What it is | Where |
|---|---|---|
| Runway Advisor | Runway selection from wind, weather and traffic | [Open](https://atfm.momentaryshutter.com/runway-advisor/) |
| Airspace 3D | 3D view of the CZQM and CZQX sectors | [Open](https://skyelaird.github.io/CZQM-vACC/Airspace3D/) |
| vATIS profiles | ATIS profiles for the Moncton FIR stations | [Instructions and downloads](vATIS/) |

## What's in this repository

| Folder | Contents |
|---|---|
| `GNG/` | The supported files in the GNG packages: plugins, displays, settings and sounds ([how it works](GNG/)) |
| `TopSky/Tools/rf-arc-generator/` | Draws RNAV approaches with RF legs as TopSky maps ([guide](TopSky/Tools/rf-arc-generator/)) |
| `CDM/` | Rates, taxi zones and SID intervals for the CDM plugin |
| `vATIS/` | vATIS profiles |
| `Airspace3D/` | 3D airspace viewer |
| `RunwayAdvisor/` | Redirect to the Runway Advisor |
| `GroundRadar/` | Tools that build the ground radar maps and stands, and their design notes |
| `docs/` | [List of files in each GNG package](docs/gng-packages.csv), TopSky walkthrough and logos |

### For maintainers

- **Don't move or rename `CDM/`, `vATIS/`, `Airspace3D/` or `RunwayAdvisor/`.** Plugins, vATIS and web links read them at their current addresses on `main`.
- **A change to `CDM/` on `main` is live as soon as it is merged.** The CDM plugin reads the files directly.
- **Never commit credentials.** `TopSkyCPDLChoppieCode.txt` is ignored by git. EuroScope can save your login in a `.prf`, so check the `LastSession` lines before committing one.

## Feedback

Report a problem or suggest a change in [Issues](../../issues), or on the CZQM/CZQX vACC Discord. See [CONTRIBUTING.md](CONTRIBUTING.md) to submit a change.

Maintained by Joel Morin (VE1ATM), CZQM/CZQX vACC.

## Legal

For flight simulation on the VATSIM network only. Not for real-world air traffic control or navigation.

This project is licensed under the [GNU General Public License v3.0](LICENSE). That covers the vACC's own files, not the plugins: TopSky, MAESTRO, Ground Radar, EuroScope and the other plugins are copyright of their respective authors.

Airspace data and procedures are based on publicly available NAV CANADA data.
