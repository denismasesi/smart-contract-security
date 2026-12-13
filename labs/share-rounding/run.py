"""Recalculate the value of one equal share after each payout, using whole units."""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def redeem(balance: int, shares: int):
    """Yield (turn, starting balance, remaining shares, payout, balance left)."""
    if type(balance) is not int or type(shares) is not int or balance < 0 or shares < 1:
        raise ValueError("Use a nonnegative integer balance and a positive integer share count.")
    for turn in range(1, shares + 1):
        outstanding = shares - turn + 1
        payout = balance // outstanding
        yield turn, balance, outstanding, payout, balance - payout
        balance -= payout


def build():
    path = HERE / "results" / "payouts.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["initial_units", "turn", "balance_before", "shares_before", "paid", "balance_after"])
        for initial in (9, 10, 11, 12):
            for row in redeem(initial, 3):
                out.writerow([initial, *row])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--units", type=int, default=10)
    parser.add_argument("--shares", type=int, default=3)
    args = parser.parse_args()
    if not 1 <= args.shares <= 1000 or args.units < 0:
        parser.error("Choose 1 to 1000 shares and a nonnegative number of units.")
    for turn, before, count, paid, left in redeem(args.units, args.shares):
        print(f"Turn {turn}: {before} units / {count} shares -> {paid} paid, {left} left")


if __name__ == "__main__":
    main()
