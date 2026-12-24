#!/usr/bin/env python3
"""Draw RNAV approaches with true RF legs as TopSky map blocks.

Reads the procedure data in your own Little Navmap Navigraph database, which holds
the real centre fix of every RF leg. Nothing is guessed from the shape of the route.

    python rf_legs.py CYFC              all RNAV Y runways
    python rf_legs.py CYFC 33           one runway
    python rf_legs.py CYVR --suffix X   another version of the approach
    python rf_legs.py CYHZ --out cyhz.txt

The result goes to the screen, or to the file given with --out. TopSkyMaps.txt is
never changed: check the blocks, then paste them in.
"""
import argparse
import math
import os
import sqlite3
import sys

DEFAULT_DB = os.path.join(os.environ.get("APPDATA", ""), "ABarthel", "little_navmap_db",
                          "little_navmap_navigraph.sqlite")


def dms(value, positive, negative):
    """Decimal degrees to EuroScope format, for example N045.50.34.349."""
    hemisphere = positive if value >= 0 else negative
    ms = round(abs(value) * 3600000)
    degrees, ms = divmod(ms, 3600000)
    minutes, ms = divmod(ms, 60000)
    return f"{hemisphere}{degrees:03d}.{minutes:02d}.{ms // 1000:02d}.{ms % 1000:03d}"


def latlon(point):
    return f"{dms(point[0], 'N', 'S')}:{dms(point[1], 'E', 'W')}"


def distance_bearing(a, b):
    """Distance in NM and true bearing from a to b (flat earth, fine over a few NM)."""
    dx = (b[1] - a[1]) * 60 * math.cos(math.radians((a[0] + b[0]) / 2))
    dy = (b[0] - a[0]) * 60
    return math.hypot(dx, dy), math.degrees(math.atan2(dx, dy)) % 360


def find_centre(db, name, start, end):
    """Position of an RF centre fix. The database gives only its name, and names repeat around
    the world, so take the one that is equally far from both ends of the leg."""
    best = None
    for point in db.execute("select laty, lonx from waypoint where ident = ?", (name,)).fetchall():
        r1, r2 = distance_bearing(point, start)[0], distance_bearing(point, end)[0]
        if max(r1, r2) < 30 and abs(r1 - r2) <= 0.05 and (best is None or abs(r1 - r2) < best[0]):
            best = (abs(r1 - r2), point)
    return best[1] if best else None


def read_legs(db, table, key, value):
    """Legs as (kind, fix, position, centre, clockwise). kind is 'RF' or 'P' (a plain point)."""
    missed = " and is_missed = 0" if table == "approach_leg" else ""
    rows = db.execute(
        f"select type, fix_ident, fix_laty, fix_lonx, turn_direction, recommended_fix_ident "
        f"from {table} where {key} = ?{missed} order by {table}_id", (value,))
    legs, previous = [], None
    for kind, fix, lat, lon, turn, centre_fix in rows.fetchall():
        if lat is None:
            continue
        centre = None
        if kind == "RF" and previous:
            centre = find_centre(db, centre_fix, previous, (lat, lon))
            if not centre:
                print(f"WARNING: no usable centre fix for the RF leg to {fix}; drawn straight", file=sys.stderr)
        previous = (lat, lon)
        legs.append(("RF" if centre else "P", fix, (lat, lon), centre, turn == "R"))
    return legs


def draw(legs, names):
    lines, previous = [], None
    for kind, fix, position, centre, clockwise in legs:
        if kind == "RF" and previous:
            r1, start = distance_bearing(centre, previous)
            r2, end = distance_bearing(centre, position)
            lines.append(f"COORD_AF:{latlon(centre)}:{(r1 + r2) / 2:.2f}:2.0:{start:.1f}:{'>' if clockwise else '<'}:{end:.1f}")
        by_name = names and not fix.startswith("RW")
        lines.append(f"COORD:{fix if by_name else latlon(position)}")
        previous = position
    return lines + ["COORDLINE"]


def build(db, airport_ident, suffix, runways, names):
    airport = db.execute("select airport_id from airport where ident = ?", (airport_ident,)).fetchone()
    if not airport:
        sys.exit(f"{airport_ident} is not in the database")
    blocks = []
    approaches = db.execute("select approach_id, runway_name from approach where airport_id = ? and type = 'RNAV' "
                            "and suffix = ? order by runway_name", (airport[0], suffix)).fetchall()
    for approach_id, runway in approaches:
        if runways and runway not in runways:
            continue
        final = read_legs(db, "approach_leg", "approach_id", approach_id)
        transitions = [read_legs(db, "transition_leg", "transition_id", t) for (t,) in db.execute(
            "select transition_id from transition where approach_id = ? order by fix_ident", (approach_id,)).fetchall()]
        routes = [r for r in [final] + transitions if len(r) > 1]
        arcs = sum(leg[0] == "RF" for r in routes for leg in r)
        if not arcs:
            print(f"{airport_ident} RNAV {suffix} {runway}: no RF legs, skipped", file=sys.stderr)
            continue
        print(f"{airport_ident} RNAV {suffix} {runway}: {len(transitions)} transitions, {arcs} RF legs", file=sys.stderr)
        block = [f"MAP:{airport_ident} RNAV {suffix} {runway}", f"FOLDER:{airport_ident}",
                 f"ACTIVE:RWY:ARR:{airport_ident}{runway}:DEP:*", "ZOOM:7", "COLOR:RNPAR"]
        for route in routes:
            block.append("// final" if route is final else f"// transition {route[0][1]}")
            block += draw(route, names)
        fixes = {leg[1]: leg[2] for r in routes for leg in r if not leg[1].startswith("RW")}
        block += [f"SYMBOL:FIX:{f if names else latlon(fixes[f])}" for f in sorted(fixes)]
        blocks.append("\n".join(block))
    return blocks


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("airport", type=str.upper, help="ICAO code, for example CYHZ")
    parser.add_argument("runways", nargs="*", type=str.upper, help="runways, for example 05 23 (default: all)")
    parser.add_argument("--suffix", default="Y", type=str.upper, help="approach letter (default: Y)")
    parser.add_argument("--coords", action="store_true", help="write coordinates instead of fix names, for fixes missing from the sector file")
    parser.add_argument("--db", default=DEFAULT_DB, help="Little Navmap Navigraph database")
    parser.add_argument("--out", help="write to this file instead of the screen")
    args = parser.parse_args()
    if not os.path.exists(args.db):
        sys.exit(f"Little Navmap Navigraph database not found: {args.db}\nGive its location with --db")
    db = sqlite3.connect(f"file:{args.db}?mode=ro&immutable=1", uri=True)
    blocks = build(db, args.airport, args.suffix, args.runways, not args.coords)
    if not blocks:
        sys.exit("Nothing to draw")
    text = "\n\n".join(blocks) + "\n"
    if args.out:
        with open(args.out, "w", encoding="cp1252", newline="\r\n") as f:
            f.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
