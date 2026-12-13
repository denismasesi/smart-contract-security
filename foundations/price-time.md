[Foundations](README.md) / Market data

# When is a price too old?

A number can be unchanged while the information behind it ages. A model that uses only the number cannot tell whether it just arrived or was last updated an hour ago.

## Three times to keep separate

| Event | Fictional time, in seconds | Meaning |
| --- | ---: | --- |
| Observation | 935 | A market price was measured. |
| Publication | 940 | The source updated its record. |
| Decision | 1000 | The model read the record. |

The published record is **60 seconds** old. The observation is **65 seconds** old. Both calculations are correct, and they answer different questions.

The [Chainlink Data Feeds API reference](https://docs.chain.link/data-feeds/api-reference#latestrounddata) describes `updatedAt` as the time of a round update. This exercise uses fictional inputs and measures the age of the update. A single update timestamp cannot tell us the original observation time.

## Define the boundary

For the [clock lab](../labs/price-freshness/README.md), assume one clock, whole seconds and an inclusive limit of 60 seconds. A missing update gets its own label. A timestamp ahead of the clock also gets its own label. Only then does the model compare the age with the limit.

The 60-second cutoff is a teaching choice. Meeting it establishes one fact about time. It tells us nothing about whether the value is correct, whether its units match the calculation or whether the market is open.

**Prediction** · If the clock moves to 1001 and the update stays at 940, the age is 61. The decision changes even though the value has stayed the same.

[Run the clock lab](../labs/price-freshness/README.md) · [Review the clock assumptions](../checklists/price-time.md)
