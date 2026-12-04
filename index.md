---
title: Gaia's parallax zero-point and the mass of the Milky Way's most massive stellar black hole
---

+++ {"part": "abstract"}

Among the binary stars whose masses Gaia DR4 estimates, the heaviest companion that gives
no measurable light orbits a red giant, Gaia DR4 4144158418573343744 (Gaia BH15). DR4's
table of binary masses puts it at
{astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$ (1σ range {astra:value col=m2_lower where="rank=1" sig=2}`search.outputs.candidates`–{astra:value col=m2_upper where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$), inside the
pair-instability mass gap, where stars are not expected to leave black holes. We fit the
star's orbit to Gaia's position measurements and radial velocities. Gaia's parallax
zero-point decides how far towards the gap the companion lies: with the parallax at face
value it has
{astra:value col=m2_msun where="route=uncalibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=uncalibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=uncalibrated" sig=2}`outputs.masses`)$\,M_\odot$, in
the gap; with the zero-point correction,
{astra:value col=m2_msun where="route=calibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=calibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=calibrated" sig=2}`outputs.masses`)$\,M_\odot$.
The orbit gives a distance of its own, with no parallax at all, and it leans towards the
correction: the companion then has
{astra:value col=m2_msun where="route=orbital" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=orbital" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=orbital" sig=2}`outputs.masses`)$\,M_\odot$, below the
gap's lower edge, and is heavier than Gaia BH3, the most massive stellar black hole known in
the Milky Way before DR4, in
{astra:value col=heavier_than_bh3_pct where="route=orbital"}`outputs.masses` per cent of our
draws. Gaia's five years cover less than one orbit, so its data alone cannot place the
companion firmly against the gap's edge.

+++

:::{note} Reading this page
This paper is built from the analysis in `astra.yaml` and its results. Each figure, table
and number measured from the data is read from a result when the page is built. Links
in the text lead to the record of each choice, its reasons and the evidence it rests on.
:::

## Introduction

A star in a binary moves around the system's centre of mass. If its companion is dark,
the star's own motion is all a telescope sees: a small ellipse on the sky, traced over the
orbital period, and a radial velocity that rises and falls with it. Gaia, ESA's astrometry
mission, measures both. Its fourth data release (DR4, December 2026) turns such orbits into
masses for over half a million binaries.

A companion heavier than any neutron star that gives no light is a black-hole candidate.
Black holes formed by single stars should not exist above about 45$\,M_\odot$: in the
heaviest stars pair instability triggers an explosion, or strips the star, before a black
hole can form, and the lower edge of this pair-instability mass gap is robust to the star's
composition, mixing and winds {astra:cite}`prior_insights.pair_instability_gap`. Black holes
are found inside the gap where two black holes have merged
{astra:cite}`prior_insights.gap_black_holes_from_mergers`, which is hard to arrange for a
companion quietly orbiting a star. The heaviest stellar black hole known in the Milky Way
before DR4, Gaia BH3, has 33$\,M_\odot$ {astra:cite}`prior_insights.heaviest_galactic_black_hole`.

We search DR4's binary masses for heavy, dark companions, and weigh the heaviest ourselves
from Gaia's measurements of the star.

## Selecting black-hole candidates

We start from DR4's table of binary masses, keeping the binaries whose companion is above
1$\,M_\odot$ ({astra}`the slice <search.inputs.binary_masses>`), and apply three cuts
({astra}`the search <search>`).

**Heavy.** The heaviest well-measured neutron star has 2.35$\,M_\odot$
{astra:cite}`search.prior_insights.heaviest_neutron_star`, and black holes are not seen
between about 2 and 5$\,M_\odot$ {astra:cite}`search.prior_insights.black_hole_lower_mass_gap`.
DR4 gives each mass with its 1σ confidence interval, so we keep
{astra}`companions whose whole interval lies above 5 M☉ <search.decisions.heavy_cut>`: then the
uncertainty of a mass is unlikely to let a neutron star through.

**Dark.** An ordinary star of 5$\,M_\odot$ or more would add as much light as the visible
star, or far more {astra:cite}`search.prior_insights.heavy_stars_are_bright`. DR4 gives the
companion's share of the light as the flux ratio
{astra:cite}`search.prior_insights.flux_ratio_measures_companion_light`, which for heavy
companions it measures with a 1σ uncertainty of typically 0.04 to 0.14. We keep
{astra}`systems whose flux ratio's 1σ range lies below 0.2 <search.decisions.dark_cut>`,
which a dark companion measured that well satisfies and an ordinary star of several
$M_\odot$ does not.

**Measured darkness.** Gaia measures a flux ratio only where it combines positions with
velocities. For an orbit known from positions alone it has none, and records the ratio's
bounds as zero, as if the companion were dark
{astra:cite}`search.prior_insights.flux_ratio_needs_velocities`. With the first two cuts
alone, a third of the heavy, dark companions pass in this way
({astra}`our first search <search.prior_insights.dark_by_assumption>`), on an assumption
rather than a measurement, so we require
{astra}`the flux ratio to have been measured <search.decisions.darkness_evidence>`.

:::{astra} outputs.candidate_search
:label: fig-search
:::

The heaviest companion left ({astra}`the candidates <search.outputs.candidates>`) orbits a
red giant, Gaia DR4 4144158418573343744. DR4's binary masses give it
{astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates` ({astra:value col=m2_lower where="rank=1" sig=2}`search.outputs.candidates`–{astra:value col=m2_upper where="rank=1" sig=2}`search.outputs.candidates`)$\,M_\odot$,
with the visible star at
{astra:value col=m1 where="rank=1" sig=2}`search.outputs.candidates` ({astra:value col=m1_lower where="rank=1" sig=2}`search.outputs.candidates`–{astra:value col=m1_upper where="rank=1" sig=2}`search.outputs.candidates`)$\,M_\odot$. That puts the
companion inside the gap, and half as heavy again as Gaia BH3
({astra}`in the mass gap <findings.in_the_mass_gap>`). To see whether it holds, we weigh it
from Gaia's measurements of the star.

## The star

From the Gaia archive we take the star's
{astra}`catalogue entries <outputs.star_catalogue>`,
{astra}`every position Gaia measured of it <outputs.star_positions>` and
{astra}`its radial velocities <outputs.star_velocities>`. Gaia also publishes
{astra}`the small CCD windows <outputs.star_windows>` it recorded around the star at each
pass:

:::{astra} outputs.sky_view
:label: fig-sky
:::

Gaia's pixels are much longer across its scan than along it, so each pass measures the
star's position along the scan only. Many passes, at many scan angles, fix its path.

## The orbit

We fit the star's positions and radial velocities together: DR4's model of the
along-scan position, a star's position, proper motion and parallax plus a Keplerian orbit,
and a Keplerian curve for the velocities, with the period, eccentricity and time of
periastron shared ({astra}`the fit <outputs.orbit_fit>`). Three choices go into it. A few of
Gaia's position measurements deviate grossly, a known issue of DR4, so after a first fit we
{astra}`drop those beyond five times the typical residual <decisions.outliers>`, once.
Gaia measures the star on up to nine CCDs at each pass, and those of one pass share part
of their error ({astra}`in our own fit <prior_insights.ccds_share_errors>`), so we
{astra}`average each pass's CCDs into one measurement <decisions.measurements>`. And since
Gaia's stated errors can be too small for a given star, we
{astra}`scale each data set's errors <decisions.noise>` until the fit is consistent with
them.

Taking away the star's drift across the sky and its parallax leaves its orbit:

:::{astra} outputs.wobble
:label: fig-orbit-sky
:::

:::{astra} outputs.orbit_parameters
:label: tab-orbit
:::

The orbit has a period of
{astra:value col=median where="parameter=period" sig=4}`outputs.orbit_parameters` ({astra:value col="-1σ" where="parameter=period" sig=4}`outputs.orbit_parameters`–{astra:value col="+1σ" where="parameter=period" sig=4}`outputs.orbit_parameters`) days and an
eccentricity of {astra:value col=median where="parameter=eccentricity" sig=2}`outputs.orbit_parameters` ({astra:value col="-1σ" where="parameter=eccentricity" sig=2}`outputs.orbit_parameters`–{astra:value col="+1σ" where="parameter=eccentricity" sig=2}`outputs.orbit_parameters`).
Its angular size, {astra:value col=median where="parameter=a0" sig=2}`outputs.orbit_parameters` ({astra:value col="-1σ" where="parameter=a0" sig=2}`outputs.orbit_parameters`–{astra:value col="+1σ" where="parameter=a0" sig=2}`outputs.orbit_parameters`)
mas, becomes a size in AU through the star's distance. Gaia watched for less than one full
orbit, which is why the positions and velocities are fitted together
({astra}`which measurements <decisions.fit_data>`): each alone falls short, as we show below.

## The mass

Kepler's third law gives the mass enclosed by an orbit from its size and period, and, with
the visible star's mass, the companion's. Two inputs therefore decide the companion's mass.

**The visible star's mass.** We take
{astra}`0.8 ± 0.1 M☉, from the star's spectral energy distribution <decisions.primary_mass>`,
as DR4's black-hole catalogue derives it. The photometric pipeline's
{astra:value col=m1 where="rank=1" sig=2}`search.outputs.candidates` ({astra:value col=m1_lower where="rank=1" sig=2}`search.outputs.candidates`–{astra:value col=m1_upper where="rank=1" sig=2}`search.outputs.candidates`)$\,M_\odot$, the value
behind DR4's binary masses, rests on a distance that pipeline overestimated, and so on too
high a luminosity {astra:cite}`prior_insights.dr4_primary_mass_unreliable`; with it, our fit
reproduces the route to the binary masses' value in the gap
({astra}`with GSP-Phot's mass <prior_insights.gsp_phot_route>`), so we exclude it.

**The distance.** The mass goes roughly as the cube of the distance, so a small error in
the parallax matters. Gaia's parallaxes carry a zero-point offset of a few tens of
microarcseconds, which depends on a star's magnitude, colour and position
{astra:cite}`prior_insights.gaia_parallax_offset`; DR4 gives a correction for each star. The
orbit also gives a distance of its own, with no parallax at all: the velocities give the
orbit's size in kilometres, the positions give it in milliarcseconds, and their ratio is
the parallax. We take
{astra}`the orbit's own distance <decisions.distance>`, which no parallax offset can touch,
and compare it with the two others: Gaia's parallax with its zero-point correction, and
Gaia's parallax at face value.

:::{astra} outputs.distance_check
:label: fig-distance
:::

:::{astra} outputs.masses
:label: tab-masses
:::

By the orbit's own distance, the companion has
{astra:value col=m2_msun where="route=orbital" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=orbital" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=orbital" sig=2}`outputs.masses`)$\,M_\odot$.
Gaia's parallax with its zero-point correction gives a distance
{astra:value col=tension_sigma where="route=calibrated" sig=1}`outputs.masses`σ from the
orbit's, and a companion of
{astra:value col=m2_msun where="route=calibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=calibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=calibrated" sig=2}`outputs.masses`)$\,M_\odot$; at face
value, the parallax puts the star
{astra:value col=tension_sigma where="route=uncalibrated" sig=2}`outputs.masses`σ further
away than the orbit does, and the companion at
{astra:value col=m2_msun where="route=uncalibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=uncalibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=uncalibrated" sig=2}`outputs.masses`)$\,M_\odot$,
in the gap ({astra}`the orbit leans towards the correction <findings.calibration_confirmed>`).

**Positions or velocities alone.** The velocities alone give the orbit's size in
kilometres but not its inclination, and so only a minimum mass, with no distance needed at
all. On their own they put it far above any neutron star, but bound it only loosely from
below and hardly from above ({astra}`the velocities alone <prior_insights.velocities_alone_loose>`).
The positions alone leave the mass unconstrained
({astra}`the positions alone <prior_insights.positions_alone_fail>`). Together they pin it
down.

## Discussion

:::{astra} outputs.mass_gap
:label: fig-gap
:::

The zero-point correction decides how far towards the gap this black hole lies. Taken at
face value, Gaia's parallax puts the star further away, its orbit is larger, and the
companion lands in the gap; corrected, it lies below the gap's edge. The orbit gives an
independent check: its own distance, which uses no parallax at all, lies
{astra:value col=tension_sigma where="route=calibrated" sig=1}`outputs.masses`σ from the
corrected parallax and
{astra:value col=tension_sigma where="route=uncalibrated" sig=2}`outputs.masses`σ from the
uncorrected one. It leans towards the correction, without settling the question
({astra}`the orbit leans towards the correction <findings.calibration_confirmed>`).

DR4's binary masses put the companion in the gap for a different reason. They use no
parallax: like our own route, they take the orbit's size from its velocities. But they
take the visible star's mass from the photometric pipeline, which overestimated that star's
distance and so its luminosity and mass ({astra}`two masses in DR4 <findings.dr4_disagrees_with_itself>`).

By the orbit's own distance, the companion is heavier than Gaia BH3 in
{astra:value col=heavier_than_bh3_pct where="route=orbital"}`outputs.masses` per cent of our
draws ({astra}`likely the heaviest <findings.likely_heaviest>`); with the corrected parallax,
which leaves the mass to depend on the orbit's angular size as well, in
{astra:value col=heavier_than_bh3_pct where="route=calibrated"}`outputs.masses` per cent.

The star and its companion to scale: by the orbit's own distance (left), and by Gaia's
parallax at face value (right).

::::{grid} 1 1 2 2

:::{astra} outputs.orbit_animation
:label: fig-orbit-own-distance
:::

:::{astra} outputs.orbit_animation
:universe: universes.face_value_parallax
:label: fig-orbit-face-value
:::

::::

## Conclusion

Gaia's parallax zero-point decides how far towards the pair-instability gap Gaia's data put
Gaia DR4 4144158418573343744, Gaia BH15. Without the correction, the companion would weigh
{astra:value col=m2_msun where="route=uncalibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=uncalibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=uncalibrated" sig=2}`outputs.masses`)$\,M_\odot$, where
theory says no star leaves a black hole; with it,
{astra:value col=m2_msun where="route=calibrated" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=calibrated" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=calibrated" sig=2}`outputs.masses`)$\,M_\odot$;
and by the orbit's own distance, which needs no parallax and leans towards the correction,
{astra:value col=m2_msun where="route=orbital" sig=2}`outputs.masses` ({astra:value col="-1σ" where="route=orbital" sig=2}`outputs.masses`–{astra:value col="+1σ" where="route=orbital" sig=2}`outputs.masses`)$\,M_\odot$:
below the gap's lower edge, and likely the most massive stellar black hole known in the
Milky Way ({astra}`conclusion <findings.conclusion>`).

Gaia's five years cover less than one orbit, which leaves the period uncertain by
{astra:value col=half_width_pct where="parameter=period" sig=1}`outputs.orbit_parameters`
per cent and limits how firmly Gaia's data alone can place the companion against the gap's
edge. Our uncertainties are the fit's Gaussian approximation. With less than one orbit,
longer periods, and so heavier companions, fit the data more easily than that approximation
allows, so sampling the full posterior would widen the mass's range on the heavy side; we
leave that to future work.

DR4's black-hole catalogue added ground-based radial velocities taken after Gaia's mission,
pinning the period to 2620.7 ± 3.5 days {astra:cite}`prior_insights.dr4_ground_velocities`,
and finds 37.4 ± 1.7$\,M_\odot$ {astra:cite}`prior_insights.dr4_black_hole_bh15`: the same
mass as ours, more precisely ({astra}`why ours is wider <findings.why_ours_is_wider>`),
below the gap, and heavier than Gaia BH3's 32.7 ± 0.8$\,M_\odot$ by about 2.5σ.

:::{astra} outputs.ground_comparison
:label: fig-ground
:::
