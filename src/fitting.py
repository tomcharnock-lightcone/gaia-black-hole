"""Fit the star's orbit to its positions and velocities together.

The period, eccentricity and time of periastron are found by nonlinear least squares;
for each trial of those three, everything else (position, proper motion, parallax, the
Thiele-Innes constants, the systemic velocity and the velocity amplitude) is solved
exactly by linear least squares. Three choices are the analysis's decisions:

- outliers: which position measurements to drop (DR4 warns of a few grossly deviating ones)
- noise: how to treat errors that are too small for the scatter
- measurements: each CCD as its own measurement, or each transit's CCDs averaged

The uncertainty comes from the fit's covariance, as draws from a multivariate normal.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import least_squares

from gaia_io import Positions, Velocities, per_transit
from orbit import (astrometric_design, orbital_parallax, rv_design,
                   thiele_innes_to_campbell)

OUTLIERS = {"clip_5_sigma": 5.0}
NOISE = {"inflate_per_dataset"}
MEASUREMENTS = {"per_ccd", "per_transit"}

NAMES = ["P_yr", "e", "tp_yr", "aT", "dT", "pmra", "pmdec", "plx", "A", "B", "F", "G",
         "gamma", "Kc", "Ks"]


@dataclass(frozen=True)
class JointFit:
    values: np.ndarray
    covariance: np.ndarray
    inflation_positions: float
    inflation_velocities: float
    n_clipped: int
    n_positions: int
    n_velocities: int
    chi2_positions: float
    chi2_velocities: float


def _residuals(params, pos, vel, fp, fv):
    P, e, tp = params[:3]
    rp = (pos.w_mas - astrometric_design(pos.t_yr, pos.theta_rad, pos.parallax_factor, P, e, tp) @ params[3:12])
    rv = (vel.rv_kms - rv_design(vel.t_yr, P, e, tp) @ params[12:15])
    return np.concatenate([rp / (pos.sigma_mas * fp), rv / (vel.sigma_kms * fv)])


def _linear(nonlinear, pos, vel, fp, fv):
    """For given (P, e, tp), the best linear parameters and the weighted residuals."""
    P, e, tp = nonlinear
    Dp = astrometric_design(pos.t_yr, pos.theta_rad, pos.parallax_factor, P, e, tp) / (pos.sigma_mas * fp)[:, None]
    Dv = rv_design(vel.t_yr, P, e, tp) / (vel.sigma_kms * fv)[:, None]
    lp, *_ = np.linalg.lstsq(Dp, pos.w_mas / (pos.sigma_mas * fp), rcond=None)
    lv, *_ = np.linalg.lstsq(Dv, vel.rv_kms / (vel.sigma_kms * fv), rcond=None)
    res = np.concatenate([pos.w_mas / (pos.sigma_mas * fp) - Dp @ lp, vel.rv_kms / (vel.sigma_kms * fv) - Dv @ lv])
    return lp, lv, res


def _best_nonlinear(pos, vel, fp, fv, P0, e0, tp0):
    best = None
    for dP in (0.9, 1.0, 1.1):
        for de in (-0.1, 0.0, 0.1):
            x0 = [P0 * dP, min(max(e0 + de, 0.0), 0.95), tp0]
            r = least_squares(lambda x: _linear(x, pos, vel, fp, fv)[2], x0,
                              bounds=([0.1, 0.0, tp0 - 30], [100.0, 0.99, tp0 + 30]))
            if best is None or r.cost < best.cost:
                best = r
    return best.x


def fit_joint(pos: Positions, vel: Velocities, *, P0_yr: float, e0: float, tp0_yr: float,
              outliers: str, noise: str, measurements: str) -> JointFit:
    if outliers not in OUTLIERS or noise not in NOISE or measurements not in MEASUREMENTS:
        raise ValueError(f"unknown option: {outliers}, {noise}, {measurements}")
    if measurements == "per_transit":
        pos = per_transit(pos)
    fp = fv = 1.0
    n_clipped = 0
    for iteration in range(4):
        nl = _best_nonlinear(pos, vel, fp, fv, P0_yr, e0, tp0_yr)
        lp, lv, res = _linear(nl, pos, vel, fp, fv)
        rp, rv = res[: len(pos.w_mas)], res[len(pos.w_mas):]
        if iteration == 0:
            keep = np.abs(rp) < OUTLIERS[outliers] * np.sqrt(np.mean(rp**2))
            n_clipped = int(np.sum(~keep))
            pos = Positions(*(field[keep] for field in (pos.t_yr, pos.theta_rad, pos.parallax_factor,
                                                         pos.w_mas, pos.sigma_mas, pos.transit)))
            continue
        # inflate_per_dataset: scale each data set's errors until its reduced chi-squared is 1
        fp *= np.sqrt(np.sum(rp**2) / (len(rp) - 12))
        fv *= np.sqrt(np.sum(rv**2) / (len(rv) - 6))
    nl = _best_nonlinear(pos, vel, fp, fv, P0_yr, e0, tp0_yr)
    lp, lv, _ = _linear(nl, pos, vel, fp, fv)
    final = least_squares(_residuals, np.concatenate([nl, lp, lv]), args=(pos, vel, fp, fv))
    covariance = np.linalg.inv(final.jac.T @ final.jac)
    res = final.fun
    return JointFit(
        values=final.x, covariance=covariance,
        inflation_positions=float(fp), inflation_velocities=float(fv),
        n_clipped=n_clipped, n_positions=len(pos.w_mas), n_velocities=len(vel.rv_kms),
        chi2_positions=float(np.sum(res[: len(pos.w_mas)] ** 2)),
        chi2_velocities=float(np.sum(res[len(pos.w_mas):] ** 2)),
    )


def draws(fit: JointFit, n: int, seed: int) -> dict[str, np.ndarray]:
    """Draws of the orbit's physical quantities, from the fit's covariance."""
    rng = np.random.default_rng(seed)
    x = rng.multivariate_normal(fit.values, fit.covariance, size=n, method="eigh")
    x = x[(x[:, 1] >= 0) & (x[:, 1] < 1)]
    a0, inc, omega, Omega = thiele_innes_to_campbell(*x[:, 8:12].T)
    K = np.hypot(x[:, 13], x[:, 14])
    return {
        "P_yr": x[:, 0], "e": x[:, 1], "tp_yr": x[:, 2], "plx_mas": x[:, 7],
        "a0_mas": a0, "inc_deg": inc, "omega_deg": omega, "Omega_deg": Omega, "K_kms": K,
        "plx_orbital_mas": orbital_parallax(a0, K, x[:, 0], x[:, 1], inc),
    }
