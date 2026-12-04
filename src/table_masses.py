"""Table: the companion's mass by each route to the star's distance, one route per row.

Usage:
    python src/table_masses.py --distances distances.json \
        --masses face_value.json calibrated.json baseline.json --out masses.csv

Each --masses file is a companion_mass result; its `distance` field names its route.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROUTES = ["orbital", "calibrated", "uncalibrated"]  # the order of the table:
# the orbit's own distance; Gaia's parallax with its zero-point correction; at face value
GAP_EDGE = 45  # M☉: the lower edge of the pair-instability gap (Farmer et al. 2019)


def rows(distances: dict, masses: dict) -> list[dict]:
    out = []
    for route in ROUTES:
        m = masses[route]
        tension = distances["tension_sigma"].get(f"{route}_vs_orbital", "")
        out.append({
            "route": route,
            "parallax_mas": round(m["parallax_mas"]["median"], 3),
            "distance_kpc": round(m["distance_kpc"]["median"], 2),
            "m1_msun": round(m["m1_msun"]["median"], 1),
            "m2_msun": round(m["m2_msun"]["median"], 1),
            "m2_p16": round(m["m2_msun"]["p16"], 1), "m2_p84": round(m["m2_msun"]["p84"], 1),
            "in_gap": "yes" if m["m2_msun"]["median"] > GAP_EDGE else "no",
            "tension_sigma": "" if tension == "" else abs(tension),
        })
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--distances", type=Path, required=True)
    parser.add_argument("--masses", type=Path, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    masses = {m["distance"]: m for m in (json.loads(p.read_text()) for p in args.masses)}
    table = rows(json.loads(args.distances.read_text()), masses)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)


if __name__ == "__main__":
    main()
