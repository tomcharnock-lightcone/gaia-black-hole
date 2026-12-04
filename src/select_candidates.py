"""Select the binaries whose unseen companion is heavy and dark, heaviest first.

Usage:
    python src/select_candidates.py --binaries data/gaia/binary_masses.csv \
        --heavy-cut above_5_msun --dark-cut below_0_2 --out candidates.csv

The two cuts are the analysis's decisions `heavy_cut` and `dark_cut`; their values are
in cuts.py. A companion passes if its mass is above the heavy cut even at its 16th
percentile, and its flux ratio is below the dark cut even at its 84th percentile. A
binary with no flux-ratio estimate does not pass: its darkness is unknown.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from cuts import DARK, HEAVY


def read_binaries(path: Path) -> list[dict[str, str]]:
    """The rows of the binary-mass slice, as text."""
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def select(rows: list[dict[str, str]], *, heavy: float, dark: float) -> list[dict[str, str]]:
    """The rows that pass both cuts, by companion mass, heaviest first."""
    kept = [
        row for row in rows
        if row["m2_lower"] and float(row["m2_lower"]) > heavy
        and row["fluxratio_upper"] and float(row["fluxratio_upper"]) < dark
    ]
    return sorted(kept, key=lambda row: (-float(row["m2"]), row["source_id"]))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--binaries", type=Path, required=True)
    parser.add_argument("--heavy-cut", choices=sorted(HEAVY), required=True)
    parser.add_argument("--dark-cut", choices=sorted(DARK), required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    rows = read_binaries(args.binaries)
    kept = select(rows, heavy=HEAVY[args.heavy_cut], dark=DARK[args.dark_cut])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["rank", *rows[0].keys()], lineterminator="\n")
        writer.writeheader()
        for rank, row in enumerate(kept, start=1):
            writer.writerow({"rank": rank, **row})


if __name__ == "__main__":
    main()
