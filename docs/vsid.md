# vSID for CZQM/CZQX

[vSID](https://github.com/Gameagle/vsid) (v0.16.0.1) writes runway, SID and initial climb into departure flight plans.
The files are in [`GNG/Plugins/vSID/`](../GNG/Plugins/vSID/) and install as `CZQQ\Plugins\vSID\`.

## Files
- `vSID.dll`, `RNAV_List.json` - unchanged from the v0.16.0.1 release (`files.zip`).
- `vSIDConfig.json` - release defaults except `airportConfigs: config`, `esePath: ../../../` (EuroScope root), `grp: ../GRP` and `preferTopsky: false` (CCAMS assigns squawks).
- `config/czqm.json` - airport rules (below).

`ICAO_Aircraft.json` is not included: `grp: ../GRP` makes vSID read the ground radar plugin's copy. vSID opens it only for SIDs with a weight limit (`mtow`), and none has one now.

## Sector file requirement
vSID reads EVERY .ese in `esePath` (the EuroScope root). Keep only the current CZQQ sector file there -
older CZQQ versions can give vSID two numbers for the same SID (number conflicts / wrong SID).
Other FIRs' .ese files are harmless (no config for their airports).

## Rules (CAP / GPH 200 SID texts; vSID priority: lower number wins)
| Airport | SID | Runways | Initial |
|---|---|---|---|
| CYHZ | CYHZ4 | all | 5000 |
| CYQM | CYQM5 | all | 5000 |
| CYFC | CYFC3 | all | 5000 |
| CYSJ | CYSJ6 | 05/14/23 | 5000 |
| CYSJ | MOWND2 | 32 | 5000 - westbound: first filed fix MOWND (Q806) |
| CYSJ | HAMTN4 | 32 | 5000 - everything else on 32 (northbound) |
| CYYG | CYYG3 | all | 5000 |
| CYQY | CYQY6 | all | 5000 |
| CYQX | CYQX6 | all | 5000 |
| CYYT | CYYT8 | all | 5000 |
| CYDF | CYDF1 | 07/25 | 6000 |
| CYZX | UDGOR1 08, DUVRO1 12, SEBET1 26, DAXIP1 30 | one per runway | 3000 |
| CYYR | MEALY1 08, GSBAY1 15, LABDR1 26, TRNGT1 33 | one per runway | 6000 |
| LFVP | ATLAN/AVRAX/SAVOL 3T (08) 3U (26), IMOSA3T (08) | by runway + first filed fix | none set (no French AIP data) |

- All Canadian SIDs: any route (`wpt: XXX`), RNAV and non-RNAV, equipment check off, except CYZX and CYYR: RNAV SIDs, equipment check on (non-RNAV departures show EQUIP). SID numbers come from the sector file.
- LFVP VM302x/VM401x SIDs lead to the LFVM initial approach fixes. They are left out (digit-bearing names parse as military fixed-number SIDs in vSID) - select manually.
- CYSJ6 confirmed current (Jeppesen 10-3B, eff 3 Sep 2026: vector, rwys 05/14/23, maintain 5000 or as assigned).
- LFVP omnidirectional departures (Jeppesen 10-3F, eff 6 Aug 2026) are not in the sector file - clear them by hand.

## Controller use
- Departure list columns: SID (item 641, left 741 set/reset suggested, right 742 SID menu), IC (640/740), DRWY (642/743), plugin "vSID".
- `.vsid auto` as the lowest station issuing clearances (towers at their own field) - one auto controller per airport; not persistent, retype each session.

## Automode

vSID only *suggests* a SID (white) until it is clicked. For the SID, runway and
CFL to be written into the flight plan automatically (so TopSky's DCL/PDC window
has a SID to send), type `.vsid auto` after logging on. It applies to every
airport whose `appSI` lists your position ID, and switches itself off at an
airport when a DEL/GND/TWR controller there is online. Flight plans that already
have a SID are left alone.

`appSI` (per airport in `config/czqm.json`) lists the APP and CTR position IDs
allowed to run automode there, closest unit first: the local APP, then the FIR's
CTR sectors, then the main CTR (`QM` / `QX`), then the other FIR (CZQM and CZQX back each other up).
