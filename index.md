---
title: A dark companion to Gaia DR4 4144158418573343744
astra_universe: universes.baseline
---

:::{note} Reading this page
This page is built from the analysis in `astra.yaml` and its results. Figures, decisions
and findings are embedded from there, and every measured number is read from a result
when the page is built, so none is typed by hand. The analysis is written as it is
done. Its history shows how it got here, and what changed our minds on the way.
:::

## The question

Gaia, ESA's astrometry mission, measures the positions of about two billion stars, many
times over. A star that orbits an unseen companion traces a small ellipse on the sky as it
moves, and Gaia's Data Release 4 (DR4, December 2026) turns such orbits into masses for
hundreds of thousands of binary stars. A companion that is heavy but gives no light could
be a black hole. So we ask: is there a black hole among Gaia's binaries?

## Data

We start from DR4's table of binary masses, `nss_masses`. We take two files from it
({astra}`inputs`):

- {astra}`inputs.binary_masses`: every binary whose unseen companion is above one solar
  mass even at the lower end of its uncertainty. It holds both masses and the companion's
  flux ratio, its share of the system's light. The slice is broad, so the analysis makes
  its own cuts.
- {astra}`inputs.binary_mass_counts`: all the binaries with both masses, counted in bins,
  to show where any candidates sit among them.

## The search

A companion is a black-hole candidate if it is too heavy to be a neutron star and too dark
to be an ordinary star. Each of those is a decision.

**Heavy.** The heaviest well-measured neutron star has about 2.35 solar masses
{astra:cite}`prior_insights.heaviest_neutron_star`, and black holes are not seen below
about 5 {astra:cite}`prior_insights.black_hole_lower_mass_gap`. We keep companions above
5 solar masses even at their 16th percentile.

:::{astra} decisions.heavy_cut
:::

**Dark.** Gaia's flux ratio is the companion's light over the visible star's
{astra:cite}`prior_insights.flux_ratio_measures_companion_light`, and an ordinary star
this heavy would outshine the visible one many times over
{astra:cite}`prior_insights.heavy_stars_are_bright`. We keep systems whose flux ratio is
below 0.2 even at its 84th percentile.

:::{astra} decisions.dark_cut
:::

**Measured, not assumed.** Our first search used these two cuts alone, and found that a
third of its dark companions were dark only by assumption
{astra:cite}`prior_insights.dark_by_assumption`. Gaia knows their orbits from positions
alone, and for such orbits it has no flux ratio
{astra:cite}`prior_insights.flux_ratio_needs_velocities`: it records the ratio as 0, as
though the companion gave no light. We changed our minds, and made it a decision that the
flux ratio must have been measured:

:::{astra} decisions.darkness_evidence
:::

The search leaves the candidates in {astra}`outputs.candidates`. Among all of Gaia's
binaries they stand out at the top:

:::{astra} outputs.candidate_search
:label: fig-search
:::

The heaviest companion, around the red giant Gaia DR4
{astra:value col=source_id where="rank=1"}`outputs.candidates`, has
{astra:value col=m2 where="rank=1" sig=2}`outputs.candidates` solar masses
({astra:value col=m2_lower where="rank=1" sig=2}`outputs.candidates` to
{astra:value col=m2_upper where="rank=1" sig=2}`outputs.candidates` at the 16th and 84th
percentiles).

:::{astra} findings.heaviest_dark_companion
:::

## Next

Is a dark companion of this mass odd? The next step looks at what is known about black
holes in this mass range.
