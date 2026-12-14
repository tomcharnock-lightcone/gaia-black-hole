# A dark companion to Gaia DR4 4144158418573343744

Gaia DR4 (December 2026) estimates the masses of over half a million binary stars. This
analysis searches them for a visible star orbiting something heavy and dark, and finds the
heaviest such companion around a red giant, Gaia DR4 4144158418573343744. DR4's binary
masses put it at 48 M☉ (1σ range 39–60 M☉), inside the pair-instability mass gap, where no
star should leave a black hole; DR4's black-hole catalogue, which calls the star Gaia BH15,
puts it below. We weigh the companion ourselves from Gaia's individual position
measurements and radial velocities. Gaia's parallax zero-point decides how far towards the
gap it lies: uncorrected, the companion has 53.3 (38.0–72.4) M☉, in the gap; corrected,
34.5 (24.8–46.3) M☉; by the orbit's own distance, which needs no parallax and leans towards
the correction, 38.7 (32.2–47.9) M☉, below the gap's edge and likely the most massive
stellar black hole known in the Milky Way. Gaia's five years cover less than one orbit, so
its data alone cannot place the companion firmly against that edge.

The analysis is written in [ASTRA](https://astra-spec.org) (`astra.yaml`) and run with
[lightcone-cli](https://github.com/LightconeResearch/lightcone-cli) (`lc`). Its findings,
with the evidence each rests on, are in `astra.yaml`; the paper is `index.md`.

## How it is built

- **`search/`**, a sub-analysis: Gaia DR4's binary masses (`search/data/gaia/`), three cuts
  (`heavy_cut`, `dark_cut`, `darkness_evidence`), each backed by the literature or by what an
  earlier version of the search found, and the resulting `candidates`.
- **The top analysis** reads the search by address. It fetches the first candidate's own
  data from the Gaia archive and CDS (`star_catalogue`, `star_positions`,
  `star_velocities`, `star_windows`, `star_field`), fits its orbit to the positions and
  velocities together (`orbit_fit`), and weighs the companion (`companion_mass`) in three
  universes:
  - `baseline`: each transit's CCD measurements averaged into one, the visible star's mass
    from its spectral energy distribution, and the distance from the orbit itself, so
    that Gaia's parallax and its zero-point correction don't enter;
  - `calibrated_parallax`: the distance from Gaia's parallax with its zero-point
    correction instead;
  - `face_value_parallax`: Gaia's parallax taken at face value.

  Excluded options are kept on record with the result that ruled each out: the positions
  alone and the velocities alone (each falls short), each CCD fitted on its own (the CCDs
  of one transit share their errors), and GSP-Phot's mass for the visible star.
- **Figures and tables:** `candidate_search`, `sky_view`, `wobble`, `distance_check`,
  `mass_gap`, `orbit_animation`, `ground_comparison`, `orbit_parameters` and `masses`, each
  in `results/` (per universe where it has one).
- **Code** lives in `src/` and `search/src/`, and every file a recipe runs or imports is a
  declared input, so a change to the code marks exactly the results it touches as stale.
- **History:** the analysis cites its own earlier states, each declared at a commit
  (`search.first_search`, `with_gsp_phot`, `with_positions_only`, `with_per_ccd`,
  `with_velocities_only`). Each holds a result that changed our minds.

## Running it

```bash
uv tool install lightcone-cli==0.6.0rc4  # a version that keeps figures in git (see below)
git clone <this repository> && cd gaia-black-hole
lc init .                              # the environment: Python and its libraries, git-annex
CLUSTER=$(lc compute launch --wait)
lc materialize "$CLUSTER"              # remakes whatever is missing or stale
astra validate . && astra status .
uv run pytest                          # the code's own tests
```

The results are committed with their records, so a clone holds them already, and
`lc materialize` only remakes what is missing or stale. The star's data is downloaded by
recipes from the Gaia archive and CDS; while DR4 is new, the archive can be slow or refuse
connections.

Keeping figures, metrics and tables in git, and data in git-annex, needs lc's storage by
output type, from lc 0.6.0rc4, a pre-release (December 2026). The paper renders with
`myst start`, which fetches the MySTRA plugin and the ASTRA article theme at the releases
pinned in `myst.yml`.

## Method notes

- **A dark companion.** The companion is taken to give no light, so the star's photocentre
  is the star itself.
- **The fit.** It is DR4's along-scan model for the positions and a Keplerian curve for the
  velocities, sharing period, eccentricity and time of periastron. Its uncertainties are
  the fit's covariance, propagated by Monte Carlo draws. This is not a full Bayesian
  inference: with less than one orbit, longer periods and heavier companions fit the data
  more easily than the covariance allows, so the true range is wider on the heavy side.
- **Gaia's data.** The analysis weighs the companion with Gaia's measurements. DR4's
  black-hole catalogue also used ground-based radial velocities, which cover more than one
  orbit and pin the period to 0.13 per cent against our 9; its mass, 37.4 ± 1.7 M☉, agrees
  with ours and is more precise.
- **The visible star's mass.** The 0.8 ± 0.1 solar masses from its spectral energy
  distribution is taken from DR4's black-hole catalogue (sect. 4.2), not derived here.
- **Gaia's windows.** For this star the Gaia archive serves only part of the 2-D CCD
  windows. AF1's 18 × 6 samples are complete, and those are what `sky_view` shows.

## Licence

The code is under the MIT licence (`LICENSE`). The data keep their own terms: Gaia's are
open and free to use with credit to ESA/Gaia/DPAC, and the Pan-STARRS image is credited
below.

## Acknowledgements

This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis
Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the
DPAC has been provided by national institutions, in particular the institutions
participating in the Gaia Multilateral Agreement.

The field image is from the Pan-STARRS1 Surveys (PS1, https://panstarrs.stsci.edu),
through the hips2fits service of CDS, Strasbourg.
