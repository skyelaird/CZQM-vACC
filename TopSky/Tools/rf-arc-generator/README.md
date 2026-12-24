# RF leg maps

`rf_legs.py` writes TopSky map blocks for RNAV approaches, with the RF legs drawn as true arcs (`COORD_AF`).

It reads the procedures from your own Little Navmap Navigraph database, which names the centre fix of every RF leg. It replaces the November 2025 `topsky_rf_generator.py`, which worked out the arcs from the sector file and could draw a straight leg as a curve.

## You need

- Python 3. No other packages.
- [Little Navmap](https://albar965.github.io/littlenavmap.html) with the Navigraph database installed and up to date.

## Use

```
python rf_legs.py CYFC                all RNAV Y runways with RF legs
python rf_legs.py CYFC 33             one runway
python rf_legs.py CYVR --suffix X     another version of the approach
python rf_legs.py CYHZ --out cyhz.txt write a file instead of the screen
```

`--coords` writes coordinates instead of fix names, for fixes that are missing from the sector file. `--db` gives the location of the database if it isn't in the usual place.

The tool never changes `TopSkyMaps.txt`. To use the result:

1. Paste the blocks into `GNG/Plugins/TopSky2.6/TopSkyMaps.txt`, in place of the old arcs for that runway.
2. Set `FOLDER:` to match the other maps for the airport. The colour `RNPAR` is already defined in the file.
3. Look at it in EuroScope, against the chart, before you open a pull request.

A warning means an RF leg had no usable centre fix and was drawn straight. Fix that leg by hand.

Don't commit the database. It is Navigraph data.
