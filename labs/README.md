[Smart Contract Security](../README.md) / Labs

# Labs

Make a prediction before running the model. Change one input and compare the outcome with the rule you wrote down.

## Experiments

| Lab | One thing to change | Evidence |
| --- | --- | --- |
| [Splitting indivisible units](share-rounding/README.md) | Start with 9, 10, 11 or 12 units. | [Payouts](share-rounding/results/payouts.csv) |
| [A price at the time limit](price-freshness/README.md) | Move the update by one second. | [Decisions](price-freshness/results/decisions.csv) |

<!-- end:index -->

These exercises model arithmetic and policy with Python integers. They omit EVM execution, gas, fixed-width overflow, live prices and network interactions.

[How to run and extend a lab](../GUIDE.md) · [Checks in the test suite](../tests/test_models.py)
