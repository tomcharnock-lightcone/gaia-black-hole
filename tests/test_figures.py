"""Every figure: it renders, it is big enough to project, and a rerun gives the same bytes."""

import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "search/data/gaia"
SEARCH_SRC = ROOT / "search/src"


def run(script, *args, src=ROOT / "src"):
    result = subprocess.run([sys.executable, str(src / script), *map(str, args)],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return result


def candidates_csv(tmp_path):
    out = tmp_path / "candidates.csv"
    run("select_candidates.py", "--binaries", DATA / "binary_masses.csv",
        "--heavy-cut", "above_5_msun", "--dark-cut", "below_0_2",
        "--darkness-evidence", "measured_flux_ratio", "--out", out, src=SEARCH_SRC)
    return out


def test_candidate_search(tmp_path):
    candidates = candidates_csv(tmp_path)
    pngs = []
    for name in ("a.png", "b.png"):
        run("plot_candidate_search.py", "--candidates", candidates,
            "--counts", DATA / "binary_mass_counts.csv", "--cuts", SEARCH_SRC / "cuts.py",
            "--heavy-cut", "above_5_msun",
            "--out", tmp_path / name)
        pngs.append(tmp_path / name)
    with Image.open(pngs[0]) as image:
        assert image.width >= 1600
    assert pngs[0].read_bytes() == pngs[1].read_bytes()
