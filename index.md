---
title: A dark companion to Gaia DR4 4144158418573343744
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

We start from DR4's table of binary masses, `nss_masses`. We take two files from it:

- {astra}`search.inputs.binary_masses`: every binary whose unseen companion is above one solar
  mass even at the lower end of its uncertainty. It holds both masses and the companion's
  flux ratio, its share of the system's light. The slice is broad, so the analysis makes
  its own cuts.
- {astra}`search.inputs.binary_mass_counts`: all the binaries with both masses, counted in bins,
  to show where any candidates sit among them.

## The search

A companion is a black-hole candidate if it is too heavy to be a neutron star and too dark
to be an ordinary star. Each of those is a decision.

**Heavy.** The heaviest well-measured neutron star has about 2.35 solar masses
{astra:cite}`search.prior_insights.heaviest_neutron_star`, and black holes are not seen below
about 5 {astra:cite}`search.prior_insights.black_hole_lower_mass_gap`. We keep companions above
5 solar masses even at their 16th percentile.

:::{astra} search.decisions.heavy_cut
:::

**Dark.** Gaia's flux ratio is the companion's light over the visible star's
{astra:cite}`search.prior_insights.flux_ratio_measures_companion_light`, and an ordinary star
this heavy would outshine the visible one many times over
{astra:cite}`search.prior_insights.heavy_stars_are_bright`. We keep systems whose flux ratio is
below 0.2 even at its 84th percentile.

:::{astra} search.decisions.dark_cut
:::

**Measured, not assumed.** Our first search used these two cuts alone, and found that a
third of its dark companions were dark only by assumption
{astra:cite}`search.prior_insights.dark_by_assumption`. Gaia knows their orbits from positions
alone, and for such orbits it has no flux ratio
{astra:cite}`search.prior_insights.flux_ratio_needs_velocities`: it records the ratio as 0, as
though the companion gave no light. We changed our minds, and made it a decision that the
flux ratio must have been measured:

:::{astra} search.decisions.darkness_evidence
:::

The search is a part of the analysis of its own, {astra}`search`, and leaves its
candidates in {astra}`search.outputs.candidates`. Among all of Gaia's
binaries they stand out at the top:

:::{astra} outputs.candidate_search
:label: fig-search
:::

The heaviest companion, around the red giant Gaia DR4 4144158418573343744, has
{astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates` solar masses
({astra:value col=m2_lower where="rank=1" sig=2}`search.outputs.candidates` to
{astra:value col=m2_upper where="rank=1" sig=2}`search.outputs.candidates` at the 16th and 84th
percentiles).

:::{astra} findings.heaviest_dark_companion
:compact:
:::

## The mass gap

Theory says a star should not leave a black hole much above 45 solar masses. Above
that, pair instability blows the heaviest stars apart, or strips them first, and the
gap's lower edge is robust to the star's composition, mixing and winds
{astra:cite}`prior_insights.pair_instability_gap`. Black holes are seen inside the gap,
but where two black holes merge {astra:cite}`prior_insights.gap_black_holes_from_mergers`,
which is hard to arrange for a companion quietly orbiting a giant. And the heaviest
stellar black hole known in the Milky Way before DR4, Gaia BH3, has 33 solar masses
{astra:cite}`prior_insights.heaviest_galactic_black_hole`. A companion of
{astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates` solar masses would be
remarkable:

:::{astra} findings.in_the_mass_gap
:compact:
:::

Gaia DR4 has a catalogue of its black holes as well, and our star is in it, as Gaia
BH15. There its companion has 37 solar masses, below the gap
{astra:cite}`prior_insights.dr4_black_hole_bh15`. The catalogue gives the visible star
0.8 solar masses, where the binary masses give it
{astra:value col=m1 where="rank=1" sig=2}`search.outputs.candidates`, a value it finds unreliable
{astra:cite}`prior_insights.dr4_primary_mass_unreliable`. So DR4 disagrees with itself:

:::{astra} findings.dr4_disagrees_with_itself
:compact:
:::

## The star's own data

The search fixes the star: its data is fetched for the first of the search's candidates,
as the baseline search made them. From the Gaia archive come its catalogue rows, every
position Gaia measured of it, and its radial velocities; from Pan-STARRS, its field.
Gaia also publishes the small windows of its CCDs around the star at each pass, its own
pictures of it:

:::{astra} outputs.sky_view
:label: fig-sky
:::

Gaia's samples are six times longer across its scan than along it, so each pass fixes the
star's position along the scan only. Over the mission, hundreds of such measurements, at
many scan angles, pin down its path.

## The orbit

Take away the star's drift across the sky and its yearly parallax, and an orbit is left:

:::{astra} outputs.wobble
:label: fig-wobble
:::

Gaia watched for less than one full orbit, so its positions alone leave the orbit's
period and shape loose. The radial velocities that Gaia's spectrometer measured
fix them. The fit uses both together ({astra}`outputs.orbit_fit`), and three choices in
it are decisions: which measurements to trust, how far to believe their stated errors,
and what counts as one measurement.

:::{astra} decisions.outliers
:::

:::{astra} decisions.noise
:::

:::{astra} decisions.measurements
:::

## Weighing the companion

Kepler's third law turns an orbit's size and period into the mass it encloses. Two inputs
stand between the fitted orbit and the companion's mass, and each is a decision. The
first is the visible star's own mass:

:::{astra} decisions.primary_mass
:::

GSP-Phot's mass for the visible star was a live option at first. A universe with it
reproduced the route to DR4's binary-mass value, which put the companion in the gap, and
DR4's black-hole catalogue finds
GSP-Phot unreliable for this star {astra:cite}`prior_insights.dr4_primary_mass_unreliable`,
so we excluded it {astra:cite}`prior_insights.gsp_phot_route`. The second input is the
distance, which turns the wobble's angle into a size; the mass goes roughly as its cube.
Gaia's parallaxes carry a known small offset {astra:cite}`prior_insights.gaia_parallax_offset`,
and the orbit gives a distance of its own, from the velocities and the wobble together:

:::{astra} decisions.distance
:::

The baseline universe takes the orbit's own distance, so Gaia's parallax calibration
doesn't enter. Two more universes each change the distance, for a reason: one to check
the answer with a second, independent distance, the calibrated parallax; one to see
whether it survives taking Gaia's parallax at face value.

:::{astra} findings.mass_from_the_orbit
:compact:
:::

:::{astra} outputs.distance_check
:label: fig-distance
:::

:::{astra} findings.two_distances_agree
:compact:
:::

:::{astra} findings.face_value_in_the_gap
:compact:
:::

:::{astra} findings.calibration_confirmed
:compact:
:::

## In the gap?

:::{astra} outputs.mass_gap
:label: fig-gap
:::

Here is the star and its dark companion, to scale, as the baseline weighs them:

:::{astra} outputs.orbit_animation
:label: fig-orbit
:::

And as Gaia's parallax at face value would have it, a larger orbit around a heavier
companion:

:::{astra} outputs.orbit_animation
:universe: universes.face_value_parallax
:::

## Conclusion

:::{astra} findings.conclusion
:::
