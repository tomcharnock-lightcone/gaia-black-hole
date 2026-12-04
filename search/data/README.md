# data/

Declared inputs live here, and `astra.yaml` references them by path. git-annex holds the
bytes and git holds a pointer, so the repository records exactly which data produced a
result without carrying its size.

## gaia/

From the Gaia archive (ESA/Gaia/DPAC, Gaia DR4), https://gea.esac.esa.int. Use is subject to
ESA's terms (https://www.cosmos.esa.int/web/esdc/terms-and-conditions); acknowledge Gaia as
https://www.cosmos.esa.int/web/gaia-users/credits asks.

| File | What it is | How it was fetched |
|---|---|---|
| `binary_masses.csv` | 43,139 binaries from `gaiadr4.nss_masses` whose unseen companion is above 1 M☉ even at its 16th percentile: both masses with their 16th and 84th percentiles, the flux ratio, and how the masses were derived | `python src/fetch_binaries.py`, 2026-12-04 (UTC), asynchronous TAP; the query is in the script |
| `binary_mass_counts.csv` | All 558,610 binaries in `gaiadr4.nss_masses` with both masses, counted in bins of 0.05 dex in each mass (`log_m1_bin = floor(20 log10 m1)`, likewise for m2) | as above |
