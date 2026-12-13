"""A fictional clock rule. All times use whole seconds on the same clock."""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def classify(now: int, updated: int | None, limit: int) -> str:
    if type(now) is not int or type(limit) is not int or now < 0 or limit < 0:
        raise ValueError("The clock and age limit must be nonnegative integers.")
    if updated is None:
        return "missing"
    if type(updated) is not int or updated < 0:
        raise ValueError("An update time must be a nonnegative integer or None.")
    if updated == 0:
        return "missing"
    if updated > now:
        return "future"
    return "within limit" if now - updated <= limit else "too old"


def build():
    path = HERE / "results" / "decisions.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["clock_s", "updated_s", "age_s", "limit_s", "decision"])
        for updated in (None, 1001, 1000, 941, 940, 939):
            status = classify(1000, updated, 60)
            age = "" if status in ("missing", "future") else 1000 - updated
            out.writerow([1000, updated, age, 60, status])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--now", type=int, default=1000)
    parser.add_argument("--updated", type=int, default=940, help="Use 0 for missing.")
    parser.add_argument("--limit", type=int, default=60)
    args = parser.parse_args()
    try:
        decision = classify(args.now, args.updated, args.limit)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Clock {args.now}, updated {args.updated}, limit {args.limit} -> {decision}")


if __name__ == "__main__":
    main()
