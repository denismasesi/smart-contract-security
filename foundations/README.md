[Smart Contract Security](../README.md) / Foundations

# Foundations

I use each note to connect one programming rule to something a person can observe. Start with the first two notes for an accounting walkthrough, or go straight to the topic you need.

## Notes

| Note | What to work out | Evidence |
| --- | --- | --- |
| [What does the next call remember?](state.md) | Predict the difference between a quote and a completed payment. | State trace |
| [Who gets the rounding difference?](vault-rounding.md) | Separate conservation from the distribution of payments. | [Lab](../labs/share-rounding/README.md) |
| [When is a price too old?](price-time.md) | Define which clock matters and whether the cutoff is inclusive. | [Lab](../labs/price-freshness/README.md) |
| [Who can change a fee?](permissions.md) | Give each role a precise responsibility. | Permission table |

<!-- end:index -->

## Keep reading

The [Solidity introduction](https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html) explains the execution model. The [ERC-4626 specification](https://eips.ethereum.org/EIPS/eip-4626) is a useful next step for separating ideal share conversions from previews of specific transactions.

[Add a note](../GUIDE.md#add-an-entry)
