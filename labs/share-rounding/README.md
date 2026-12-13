[Labs](../README.md) / Vault accounting

# Splitting indivisible units

**Question** · What changes when a pool has one more unit but the same number of shares?

In the [worked example](../../foundations/vault-rounding.md), each holder redeems one share. After each payment, the pool subtracts the payment and retires that share. The number of units divided by the outstanding shares determines the next payout, rounded down.

## Predict, then run

With 11 units instead of ten, who gets the second extra unit? Run the following commands from the repository root.

```bash
python labs/share-rounding/run.py --units 10 --shares 3
python labs/share-rounding/run.py --units 11 --shares 3
```

| Starting units | First | Second | Last | Largest gap |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 3 | 3 | 3 | 0 |
| 10 | 3 | 3 | 4 | 1 |
| 11 | 3 | 4 | 4 | 1 |
| 12 | 4 | 4 | 4 | 0 |

With 11 units, the first holder gets three. The next two divide eight evenly. By the time the pool reaches 12 units, everyone can receive four.

## What must stay true?

- After each turn, total payments plus the current balance equal the starting units.
- After the last turn, the balance is zero.
- Under these assumptions, no two payouts differ by more than one unit.

To see the third rule, write the starting balance as `n × base + r`, where `n` is the share count and `0 ≤ r < n`. Paying `base` leaves the same remainder spread across fewer shares. The first `n − r` holders get `base`. The last `r` holders get `base + 1`. The [tests](../../tests/test_models.py) compare this prediction with the step-by-step calculation.

## Change one assumption

Try `--units 2 --shares 3`. The first turn pays zero while the arithmetic still balances. Whether a zero payment should retire a share is a policy question this toy model intentionally leaves for discussion.

Changing the command-line inputs prints a trace and leaves the published table intact. The [rebuild command](../../GUIDE.md#reproduce-the-examples) regenerates the four fixed cases.

[Python model](run.py) · [All twelve payments](results/payouts.csv) · [Accounting checklist](../../checklists/accounting.md)
