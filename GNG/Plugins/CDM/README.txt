CDM plugin for EuroScope, version 2.32
Author: Roger Puig (rpuig2001)
Source: https://github.com/rpuig2001/CDM
Release: https://github.com/rpuig2001/CDM/releases/tag/v2.32
Licence: GNU GPL v3, see LICENSE.txt

CDM.dll and colors.txt are unchanged from the release of 14 December 2026.
CDMconfig.xml is set up for CZQM/CZQX.

Rates and taxi zones are not in this folder. The plugin reads them from
https://github.com/skyelaird/CZQM-vACC/tree/main/CDM

You start as a slave and only see the times. One controller per airport is the
master:   .cdm master CYHZ
Release it before you log off:   .cdm slave CYHZ