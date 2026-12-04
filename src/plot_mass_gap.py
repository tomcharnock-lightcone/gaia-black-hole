"""Figure: the companion's mass, by each route, against the mass gap and DR4's black holes.

Usage:
    python src/plot_mass_gap.py --black-holes dr4_black_holes.csv --candidates candidates.csv \
        --masses face_value.json calibrated.json baseline.json --out mass_gap.png

Left: Gaia DR4's 26 confirmed black holes, lightest to heaviest. Right, for this star: DR4's
two masses (the binary masses, the first candidate of the search; and the black-hole
catalogue), then the distribution of our mass by each of the three distances.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

import style

GAP = (45, 130)       # solar masses: pair-instability gap (Farmer et al. 2019; Woosley 2017)
GAP_COLOUR = "#d28e05"  # the palette's fourth slot, used only for the gap
STEP_HOLES = 0.55       # x spacing of DR4's black holes
STEP_STAR = 2.8         # x spacing of this star's five masses
OURS = [  # companion_mass's `distance`, label, colour
    ("uncalibrated", "ours:\nparallax at\nface value", style.UNCALIBRATED),
    ("calibrated", "ours:\ncalibrated\nparallax", style.CALIBRATED),
    ("orbital", "ours:\nthe orbit's\nown distance", style.ORBITAL),
]
STAR = "4144158418573343744"


def read_csv(path: Path) -> list[dict[str, str]]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--black-holes", type=Path, required=True)
    parser.add_argument("--candidates", type=Path, required=True)
    parser.add_argument("--masses", type=Path, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    holes = sorted(read_csv(args.black_holes), key=lambda r: float(r["m2"]))
    first = read_csv(args.candidates)[0]
    masses = {m["distance"]: m for m in (json.loads(p.read_text()) for p in args.masses)}

    style.apply_style()
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(14, 7.5), layout="constrained")
    ax.axhspan(*GAP, color=GAP_COLOUR, alpha=0.14, lw=0)
    ax.text(0.3, GAP[0] + 1.5, "pair-instability mass gap: theory says no star leaves a black hole here",
            color=GAP_COLOUR, fontsize=13)

    # DR4's black holes
    for i, r in enumerate(holes):
        x = i * STEP_HOLES
        m, lo, hi = float(r["m2"]), float(r["m2_lower"]), float(r["m2_upper"])
        ours = r["source_id"] == STAR
        ax.errorbar(x, m, yerr=[[m - lo], [hi - m]], fmt="o", ms=7, color=style.TEXT if ours else style.MUTED,
                    mec=style.SURFACE, elinewidth=1.5, capsize=0)
        name = r["gaia_black_hole_name"].replace("Gaia-", "")
        if name in ("BH1", "BH3") or ours:
            ax.annotate(name + (" (this star)" if ours else ""), (x, hi), xytext=(0, 6),
                        textcoords="offset points", ha="center", fontsize=12,
                        color=style.TEXT if ours else style.MUTED)
    ax.text((len(holes) - 1) * STEP_HOLES / 2, -9, "Gaia DR4's 26 black holes,\nlightest to heaviest",
            ha="center", color=style.MUTED, fontsize=13)

    # This star: DR4's two masses, then ours
    x0 = len(holes) * STEP_HOLES + 2.0
    m, lo, hi = (float(first[k]) for k in ("m2", "m2_lower", "m2_upper"))
    bh15 = next(r for r in holes if r["source_id"] == STAR)
    dr4 = [("DR4:\nbinary\nmasses", m, lo, hi),
           ("DR4:\nblack-hole\ncatalogue", float(bh15["m2"]), float(bh15["m2_lower"]), float(bh15["m2_upper"]))]
    for i, (label, m, lo, hi) in enumerate(dr4):
        x = x0 + STEP_STAR * i
        ax.errorbar(x, m, yerr=[[m - lo], [hi - m]], fmt="D", ms=9, mfc="none", mec=style.TEXT,
                    color=style.TEXT, elinewidth=1.5, capsize=0)
        ax.text(x, -3, label, ha="center", va="top", fontsize=12, color=style.TEXT)
    for i, (key, label, colour) in enumerate(OURS):
        x = x0 + STEP_STAR * (2 + i)
        draws = np.array(masses[key]["draws_m2_msun"])
        parts = ax.violinplot([draws], positions=[x], widths=1.8, showextrema=False)
        for body in parts["bodies"]:
            body.set_facecolor(colour)
            body.set_edgecolor(colour)
            body.set_alpha(0.55)
        med = masses[key]["m2_msun"]["median"]
        ax.plot([x - 0.6, x + 0.6], [med, med], color=style.TEXT, lw=2)
        ax.text(x, -3, label, ha="center", va="top", fontsize=12, color=style.TEXT)
    ax.text(x0 + STEP_STAR * 2, -16.5, "this star", ha="center", color=style.MUTED, fontsize=13)

    ax.set_xlim(-0.8, x0 + STEP_STAR * 4 + 1.6)
    ax.set_ylim(0, 90)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_ylabel("Mass of the dark companion (M☉)")
    ax.grid(axis="y")
    ax.set_title("Is it in the mass gap? Only if Gaia's parallax is taken at face value", loc="left", pad=14)
    style.save(fig, args.out)


if __name__ == "__main__":
    main()
