"""The values behind the search's decisions, by option id (see astra.yaml)."""

# heavy_cut: the companion's mass must exceed this, in solar masses, at its 16th percentile.
HEAVY = {"above_5_msun": 5.0}

# dark_cut: the companion's flux ratio must stay below this at its 84th percentile.
DARK = {"below_0_2": 0.2}
