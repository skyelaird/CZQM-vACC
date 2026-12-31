vSID plugin for EuroScope, version 0.16.0.1
Author: Gameagle
Source: https://github.com/Gameagle/vsid
Release: https://github.com/Gameagle/vsid/releases/tag/v0.16.0.1
Licence: GNU GPL v3, see LICENSE.txt

vSID.dll and RNAV_List.json are unchanged from the release.
vSIDConfig.json and config/czqm.json are set up for CZQM/CZQX.

vSID reads every .ese in the main EuroScope folder. Keep only the current CZQQ
sector file there. An older one can give two numbers for the same SID.
Files from other FIRs are fine.

Suggested SIDs are white until you click them. To have them written into the
flight plans, type:   .vsid auto
Type it again each session. Only one controller per airport should use it.

CYZX, CYYR and LFVP SIDs need RNAV or GNSS. Other departures there show EQUIP.

Rules and maintenance: https://github.com/skyelaird/CZQM-vACC/blob/main/docs/vsid.md
