[Labs](../README.md) / Market data

# A price at the time limit

**Question** · If an update can be at most 60 seconds old, what happens at exactly 60?

The [clock note](../../foundations/price-time.md) distinguishes the observation time from the update time. This exercise uses the update time. Times are integer seconds on one fictional clock. Zero stands for a missing update.

## Move the update by one second

```bash
python labs/price-freshness/run.py --now 1000 --updated 940 --limit 60
python labs/price-freshness/run.py --now 1000 --updated 939 --limit 60
```

| Updated at | Age | Expected decision |
| ---: | ---: | --- |
| Missing | — | Missing |
| 1001 | — | Future |
| 1000 | 0 | Within limit |
| 941 | 59 | Within limit |
| 940 | 60 | Within limit |
| 939 | 61 | Too old |

At the cutoff the inclusive rule accepts the timestamp. With the second input, one extra second changes the decision.

## Generalize the check

For any positive recorded update that is no later than the clock, moving the clock forward cannot turn a late update into a timely one. A new update or a change to the limit would define a different experiment.

Try `--now 1000 --updated 1000 --limit 0`. Only an update at the current second falls within that rule. Try `--updated 0` to see how missing information is handled.

**Scope** · This is a timing policy exercise. It does not evaluate the price itself or recommend a cutoff for a production feed.

[Python model](run.py) · [All decisions](results/decisions.csv) · [Time checklist](../../checklists/price-time.md)
