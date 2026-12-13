"""Rebuild the two example tables and the README chart from any working directory."""
import runpy
from pathlib import Path

from figure import draw

ROOT = Path(__file__).resolve().parents[1]
LABS = ROOT / "labs"


def main():
    for name in ("share-rounding", "price-freshness"):
        lab = runpy.run_path(str(LABS / name / "run.py"))
        lab["build"]()
        print(f"Rebuilt {name} table")
    draw(LABS / "share-rounding" / "results")
    print("Rebuilt payout illustration")


if __name__ == "__main__":
    main()
