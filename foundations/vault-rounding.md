[Foundations](README.md) / Vault accounting

# Who gets the rounding difference?

Imagine a pool with **10 indivisible units** and **3 equal shares**. Three people hold one share each. There are no fees, deposits, gains or losses during withdrawals.

Each person’s initial claim is 10/3 units. For each redemption the pool divides the remaining balance by the remaining share count and rounds down.

| Redemption | Balance before | Shares before | Exact claim | Paid | Balance after |
| --- | ---: | ---: | ---: | ---: | ---: |
| First | 10 | 3 | 3⅓ | 3 | 7 |
| Second | 7 | 2 | 3½ | 3 | 4 |
| Last | 4 | 1 | 4 | 4 | 0 |

The fractions left by the first two payments stay in the pool. The final holder receives the extra unit because the pool recalculates the claim after each withdrawal.

## Two checks, two different answers

**Did the pool account for every unit?** Yes. At each step, cumulative payments plus the remaining balance equal ten.

**Did equal shares receive equal payouts?** No. The last holder receives one more unit than either earlier holder. Changing the order changes who receives it.

Whether that outcome is acceptable depends on the agreed rule. The example makes the distribution explicit.

## How large is a unit?

Suppose a pool still holds ten tokens, but the smallest amount it can pay is now 0.01 token. Repeat the calculation with 1,000 small units.

| Smallest payment | First | Second | Last | Largest gap |
| --- | ---: | ---: | ---: | ---: |
| 1 token | 3 | 3 | 4 | 1 token |
| 0.01 token | 3.33 | 3.33 | 3.34 | 0.01 token |

The gap is one payment unit in both cases. Its value in tokens changes by a factor of 100.

## Connection to Solidity

[Solidity integer division](https://docs.soliditylang.org/en/latest/types.html#division) rounds toward zero. With unsigned integer operands, this means rounding down. For example, `uint256(10) / uint256(3)` gives three.

[ERC-4626](https://eips.ethereum.org/EIPS/eip-4626#converttoassets) specifies downward rounding for `convertToAssets`. That conversion describes an idealized amount. The toy rule here also chooses a payment order and a way to update the pool. The standard does not prescribe this entire example.

[Run the model](../labs/share-rounding/README.md) · [Review the accounting](../checklists/accounting.md)
