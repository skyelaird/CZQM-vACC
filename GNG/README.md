# GNG source files

GNG reads this folder when someone clicks **Files > Upload > Download GITHUB** for the FIR.

| GNG setting (NAV > Settings) | Value |
|---|---|
| `Github_url` | `https://github.com/skyelaird/CZQM-vACC/zipball/main` |
| `Github_path` | `GNG/` |

GNG only reads these folders here: `ASR`, `ATIS`, `Plugins`, `Settings`, `Sounds`, `Other`.

- GNG does not update by itself. After merging a change here, click **Download GITHUB** in GNG, then rebuild the package.
- This folder holds only the plugin data files the vACC maintains. Plugin DLLs, documentation, ASR files, settings and sounds stay as uploads in GNG.
- **This repository is public.** Never add `TopSkyCPDLChoppieCode.txt`, `MAESTROsettings.txt` (it holds the upload password), `xpguard-token.txt` or a `.prf` with a saved login.
