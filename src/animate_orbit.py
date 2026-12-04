"""Animation: the red giant and its dark companion, circling their centre of mass.

Usage:
    python src/animate_orbit.py --fit results/baseline/orbit_fit.json \
        --mass results/baseline/companion_mass.json --out orbit.gif

The orbit is drawn face-on, to scale in AU, from this universe's fit and masses: the star
on an ellipse of semi-major axis a1, the companion on a1 * M1 / M2, opposite it. Frames are
evenly spaced in time over one period, so the star speeds up near periastron, as Kepler's
second law says. The orbits of Jupiter and Saturn are drawn for scale.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

import style
from orbit import eccentric_anomaly

N_FRAMES = 96
FPS = 12
PLANETS = {"Jupiter": 5.20, "Saturn": 9.54}  # AU
XLIM, YLIM = (-24.0, 12.0), (-18.0, 18.0)     # AU, the same in every universe, so sizes compare
ROUTE = {"orbital": (style.ORBITAL, "distance from the orbit itself"),
         "calibrated": (style.CALIBRATED, "distance from Gaia's calibrated parallax"),
         "uncalibrated": (style.UNCALIBRATED, "distance from Gaia's parallax at face value")}


def positions(P_yr: float, e: float, a_au: float, n: int):
    """The star's position in its orbital plane (AU) at n times evenly spread over a period,
    with periastron on the +x axis."""
    E = eccentric_anomaly(2 * np.pi * np.arange(n) / n, e)
    return a_au * (np.cos(E) - e), a_au * np.sqrt(1 - e**2) * np.sin(E)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--fit", type=Path, required=True)
    parser.add_argument("--mass", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    fit = json.loads(args.fit.read_text())["derived"]
    mass = json.loads(args.mass.read_text())
    P, e = fit["P_yr"]["median"], fit["e"]["median"]
    a1, m1, m2 = mass["a1_au"]["median"], mass["m1_msun"]["median"], mass["m2_msun"]["median"]
    d_kpc = mass["distance_kpc"]["median"]
    colour, route = ROUTE[mass["distance"]]

    xs, ys = positions(P, e, a1, N_FRAMES)
    xb, yb = -xs * m1 / m2, -ys * m1 / m2   # the companion, opposite, smaller by M1/M2

    style.apply_style()
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter

    fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=100)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.02, top=0.86)
    ax.set_xlim(*XLIM)
    ax.set_ylim(*YLIM)
    ax.set_aspect("equal")
    ax.set_axis_off()

    t = np.linspace(0, 2 * np.pi, 200)
    for name, r in PLANETS.items():
        ax.plot(r * np.cos(t), r * np.sin(t), color=style.GRID, lw=1.2)
        ax.text(0, -r - 0.9, f"{name}'s orbit", color=style.MUTED, fontsize=9, ha="center")
    full_x, full_y = positions(P, e, a1, 400)
    ax.plot(full_x, full_y, color=colour, lw=1.2, alpha=0.45)
    ax.plot([XLIM[1] - 7, XLIM[1] - 2], [YLIM[0] + 1.5] * 2, color=style.TEXT, lw=2)
    ax.text(XLIM[1] - 4.5, YLIM[0] + 2.2, "5 AU", color=style.TEXT, fontsize=10, ha="center")
    # key
    ax.plot(XLIM[0] + 1.5, YLIM[0] + 4.2, "o", ms=11, color="#ffd27a", mec="#fff4d6", mew=1.2)
    ax.text(XLIM[0] + 2.8, YLIM[0] + 4.2, "the red giant", color=style.TEXT, fontsize=10, va="center")
    ax.plot(XLIM[0] + 1.5, YLIM[0] + 2.4, "o", ms=8, color="#000000", mec=style.MUTED, mew=1.5)
    ax.text(XLIM[0] + 2.8, YLIM[0] + 2.4, "the dark companion", color=style.TEXT, fontsize=10, va="center")

    trail, = ax.plot([], [], color=colour, lw=2.5)
    star, = ax.plot([], [], "o", ms=15, color="#ffd27a", mec="#fff4d6", mew=1.5)
    hole, = ax.plot([], [], "o", ms=9, color="#000000", mec=style.MUTED, mew=1.5)
    clock = ax.text(XLIM[0] + 1, YLIM[1] - 1.5, "", color=style.MUTED, fontsize=11, va="top")

    fig.text(0.04, 0.955, "A red giant and its dark companion, to scale", color=style.TEXT, fontsize=15)
    fig.text(0.04, 0.915, f"companion {m2:.0f} M☉, star {m1:.1f} M☉, {d_kpc:.2f} kpc away",
             color=colour, fontsize=12)
    fig.text(0.04, 0.88, route, color=style.MUTED, fontsize=11)

    def frame(k):
        lo = max(0, k - 12)
        trail.set_data(xs[lo:k + 1], ys[lo:k + 1])
        star.set_data([xs[k]], [ys[k]])
        hole.set_data([xb[k]], [yb[k]])
        clock.set_text(f"year {P * k / N_FRAMES:.1f} of {P:.1f}")
        return trail, star, hole, clock

    animation = FuncAnimation(fig, frame, frames=N_FRAMES, blit=False)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    animation.save(args.out, writer=PillowWriter(fps=FPS))
    plt.close(fig)


if __name__ == "__main__":
    main()
