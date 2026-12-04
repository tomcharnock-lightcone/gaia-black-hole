# A dark companion to Gaia DR4 4144158418573343744

Gaia DR4 (December 2026) estimates the masses of over half a million binary stars. This
analysis searches them for a visible star orbiting something heavy and dark, and finds the
heaviest such companion around a red giant, Gaia DR4 4144158418573343744. DR4's binary
masses put it at 48 M☉ (1σ range 39–60 M☉), inside the pair-instability mass gap, where no
star should leave a black hole; DR4's black-hole catalogue, which calls the star Gaia BH15,
puts it below. We weigh the companion ourselves from Gaia's individual position
measurements and radial velocities. Whether it lands in the gap turns on Gaia's parallax
zero-point: uncorrected, the companion has 53.5 (40.8–69.2) M☉, in the gap; corrected,
34.6 (26.7–44.4) M☉, or with the orbit's own distance, which needs no parallax and sides
with the correction, 36.9 (32.1–42.9) M☉, below it, and likely the most massive stellar
black hole known in the Milky Way. The distance and the visible star's mass are
decisions of the analysis, with the alternatives kept on record.

The analysis is written in [ASTRA](https://astra-spec.org) (`astra.yaml`) and run with
[lightcone-cli](https://github.com/LightconeResearch/lightcone-cli) (`lc`). Its findings,
with the evidence each rests on, are in `astra.yaml`; the paper is `index.md`.

## How it is built

- **`search/`**, a sub-analysis: Gaia DR4's binary masses (`search/data/gaia/`), three cuts
  (`heavy_cut`, `dark_cut`, `darkness_evidence`), each backed by the literature or by what an
  earlier version of the search found, and the resulting `candidates`.
- **The top analysis** reads the search by address. It fetches the first candidate's own
  data from the Gaia archive and CDS (`star_catalogue`, `star_positions`,
  `star_velocities`, `star_windows`, `star_field`), fits its orbit (`orbit_fit`), and
  weighs the companion (`companion_mass`) in four universes:
  - `baseline`: positions and velocities together, the visible star's mass from its
    spectral energy distribution, and the distance from the orbit itself, so that Gaia's
    parallax and its zero-point correction don't enter;
  - `calibrated_parallax`: the distance from Gaia's parallax with its zero-point
    correction instead;
  - `face_value_parallax`: Gaia's parallax taken at face value;
  - `velocities_only`: the radial velocities alone, which give a minimum mass with no
    distance at all.

  The positions alone were tried too, and excluded: they left the mass unconstrained (the
  analysis cites that result at its commit, `with_positions_only`).
- **Figures and tables:** `candidate_search`, `sky_view`, `wobble`, `distance_check`,
  `mass_gap`, `orbit_animation`, `orbit_parameters` and `masses`, each in `results/` (per
  universe where it has one).
- **Code** lives in `src/` and `search/src/`, and every file a recipe runs or imports is a
  declared input, so a change to the code marks exactly the results it touches as stale.
- **History:** the analysis cites two of its own earlier states. Each is declared at a
  commit, `search.first_search` and `with_gsp_phot`, and holds a result that changed our
  minds: assumed darkness in the first search, and GSP-Phot's stellar mass as the route
  into the gap.

## Running it

```bash
uv tool install lightcone-cli          # a version that keeps figures in git (see below)
git clone <this repository> && cd gaia-black-hole
lc init .                              # the environment: Python and its libraries, git-annex
CLUSTER=$(lc compute launch --wait)
lc materialize "$CLUSTER"              # remakes whatever is missing or stale
astra validate . && astra status .
uv run pytest                          # the code's own tests
```

The results are committed with their records, so a clone holds them already, and
`lc materialize` only remakes what is missing or stale. The star's data is downloaded by
recipes from the Gaia archive and CDS; while DR4 is new, the archive can be slow.

Keeping figures, metrics and tables in git, and data in git-annex, needs lc's storage by
output type, which is not in a release yet (December 2026). The paper renders with
`myst start`, with a MySTRA built against `@astra-spec/sdk` 0.2.0-rc2 or later.

## Method notes

- **A dark companion.** The companion is taken to give no light, so the star's photocentre
  is the star itself.
- **The fit.** It is DR4's along-scan model for the positions and a Keplerian curve for the
  velocities, sharing period, eccentricity and time of periastron. Its uncertainties are
  the fit's covariance, propagated by Monte Carlo draws; this is not a full Bayesian
  inference.
- **Gaia's data.** The analysis weighs the companion with Gaia's measurements. DR4's black-hole
  catalogue also used ground-based radial velocities, which cover more than one orbit and
  pin the period to 0.13 per cent against our 7; its mass, 37.4 ± 1.7 M☉, agrees with ours
  and is more precise.
- **The visible star's mass.** The 0.8 ± 0.1 solar masses from its spectral energy
  distribution is taken from DR4's black-hole catalogue (sect. 4.2), not derived here.
- **Gaia's windows.** For this star the Gaia archive serves only part of the 2-D CCD
  windows. AF1's 18 × 6 samples are complete, and those are what `sky_view` shows.

## Acknowledgements

This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis
Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the
DPAC has been provided by national institutions, in particular the institutions
participating in the Gaia Multilateral Agreement.

The field image is from the Pan-STARRS1 Surveys (PS1, https://panstarrs.stsci.edu),
through the hips2fits service of CDS, Strasbourg.
