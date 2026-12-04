---
title: A dark companion to a red giant in Gaia DR4, and the pair-instability mass gap
---

+++ {"part": "abstract"}

Among the binary stars whose masses Gaia DR4 estimates, the heaviest companion that gives
no measurable light orbits a red giant, Gaia DR4 4144158418573343744. DR4's table of binary
masses puts it at {astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$,
inside the pair-instability mass gap where stars are not expected to leave black holes;
DR4's black-hole catalogue, which lists the star as Gaia BH15, puts it at 37$\,M_\odot$,
below the gap. We fit the star's orbit to Gaia's individual position measurements and
radial velocities. With the distance taken from the orbit itself, the companion has
{astra:value col=m2_msun where="route=orbital" sig=2}`outputs.masses`$\,M_\odot$,
below the gap and in agreement with DR4's catalogue. The companion reaches the gap only if
Gaia's parallax is taken without its zero-point correction, or if the visible star is given
the mass of Gaia's photometric pipeline, which DR4's catalogue finds unreliable for this
star.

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

We search DR4's binary masses for heavy, dark companions, and weigh the heaviest ourselves.

## Selecting black-hole candidates

We start from DR4's table of binary masses, keeping the binaries whose companion is above
1$\,M_\odot$ ({astra}`the slice <search.inputs.binary_masses>`), and apply three cuts
({astra}`the search <search>`).

**Heavy.** The heaviest well-measured neutron star has 2.35$\,M_\odot$
{astra:cite}`search.prior_insights.heaviest_neutron_star`, and black holes are not seen
between about 2 and 5$\,M_\odot$ {astra:cite}`search.prior_insights.black_hole_lower_mass_gap`.
DR4 gives each mass with its 16th and 84th percentiles, its 1σ range, so we keep
{astra}`companions whose 1σ range lies above 5 M☉ <search.decisions.heavy_cut>`: then the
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
{astra:value col=m2 where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$
({astra:value col=m2_lower where="rank=1" sig=2}`search.outputs.candidates`–{astra:value col=m2_upper where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$),
and the visible star {astra:value col=m1 where="rank=1" sig=2}`search.outputs.candidates`$\,M_\odot$.
That puts the companion inside the gap, and half as heavy again as Gaia BH3
({astra}`in the mass gap <findings.in_the_mass_gap>`).

DR4's black-hole catalogue also lists the star, as Gaia BH15, with a companion of
37.4 ± 1.7$\,M_\odot$, below the gap {astra:cite}`prior_insights.dr4_black_hole_bh15`. It
gives the visible star 0.8 ± 0.1$\,M_\odot$, from the star's spectral energy distribution,
and finds the photometric pipeline's value unreliable: that pipeline overestimated the
star's distance, and so its luminosity and mass
{astra:cite}`prior_insights.dr4_primary_mass_unreliable`. DR4 thus gives two masses for one
companion, on either side of the gap ({astra}`two masses <findings.dr4_disagrees_with_itself>`).
To see which holds, and why, we weigh it from Gaia's measurements of the star.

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
{astra}`drop those beyond five times the typical residual <decisions.outliers>`, once. The
star is a pulsating giant, which can scatter its measurements beyond their stated errors,
so we {astra}`scale each data set's errors <decisions.noise>` until the fit is consistent
with them. And we {astra}`fit each CCD's measurement on its own <decisions.measurements>`.

Taking away the star's drift across the sky and its parallax leaves its orbit:

:::{astra} outputs.wobble
:label: fig-orbit-sky
:::

:::{astra} outputs.orbit_parameters
:label: tab-orbit
:::

The orbit has a period of
{astra:value col=median where="parameter=period" sig=4}`outputs.orbit_parameters` days and an
eccentricity of {astra:value col=median where="parameter=eccentricity" sig=2}`outputs.orbit_parameters`.
Its angular size, {astra:value col=median where="parameter=a0" sig=2}`outputs.orbit_parameters`
mas, becomes a size in AU through the star's distance.

## The mass

Kepler's third law gives the mass enclosed by an orbit from its size and period, and, with
the visible star's mass, the companion's. Two inputs therefore decide the companion's mass.

**The visible star's mass.** We take
{astra}`0.8 ± 0.1 M☉, from the star's spectral energy distribution <decisions.primary_mass>`,
as DR4's black-hole catalogue does. The photometric pipeline's 4.4$\,M_\odot$, the value
behind DR4's binary masses, is excluded: besides the catalogue's finding that it rests on a
wrong distance, using it reproduces the route to the mass in the gap
({astra}`with GSP-Phot's mass <prior_insights.gsp_phot_route>`).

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
{astra:value col=m2_msun where="route=orbital" sig=3}`outputs.masses`$\,M_\odot$
({astra:value col=m2_p16 where="route=orbital" sig=2}`outputs.masses`–{astra:value col=m2_p84 where="route=orbital" sig=2}`outputs.masses`$\,M_\odot$).
Gaia's parallax with its zero-point correction gives a distance
{astra:value col=tension_sigma where="route=calibrated" sig=1}`outputs.masses`σ from the
orbit's, and a companion of
{astra:value col=m2_msun where="route=calibrated" sig=3}`outputs.masses`$\,M_\odot$; at face
value, the parallax puts the star
{astra:value col=tension_sigma where="route=uncalibrated" sig=2}`outputs.masses`σ further
away than the orbit does, and the companion at
{astra:value col=m2_msun where="route=uncalibrated" sig=3}`outputs.masses`$\,M_\odot$,
inside the gap ({astra}`the orbit sides with the correction <findings.calibration_confirmed>`).

## Discussion

:::{astra} outputs.mass_gap
:label: fig-gap
:::

Our mass agrees with DR4's black-hole catalogue, and is less precise: Gaia alone covers
less than one orbit, so our period is uncertain by
{astra:value col=half_width_pct where="parameter=period" sig=1}`outputs.orbit_parameters`
per cent, while the catalogue added ground-based radial velocities and pins it to
2620.7 ± 3.5 days {astra:cite}`prior_insights.dr4_ground_velocities`. By the orbit's own
distance the mass rests on the period and the velocity amplitude
({astra}`why ours is wider <findings.why_ours_is_wider>`).

The two masses DR4 gives for this companion come from two inputs. With the photometric
pipeline's mass for the visible star, the companion is pushed up towards the gap; DR4's
catalogue replaces that mass, and the gap value goes with it. And with Gaia's parallax at
face value, the star sits further away, its orbit is larger, and the companion lands in
the gap. The orbit's own distance, which needs no parallax, sides with the zero-point
correction, though at
{astra:value col=tension_sigma where="route=uncalibrated" sig=2}`outputs.masses`σ this is a
preference rather than a proof.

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

Gaia DR4 4144158418573343744, Gaia BH15, holds a dark companion of
{astra:value col=m2_msun where="route=orbital" sig=2}`outputs.masses`$\,M_\odot$: heavier
than any other stellar black hole known in the Milky Way, but below the pair-instability
gap ({astra}`conclusion <findings.conclusion>`). It enters the gap only through Gaia's
parallax without its zero-point correction, or through a mass for the visible star that
rests on a wrong distance. The gap's lower edge survives this star.
