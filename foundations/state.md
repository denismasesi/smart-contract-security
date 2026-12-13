[Foundations](README.md) / EVM state

# What does the next call remember?

A holder asks for a quote, then comes back to collect a payment. Both actions can calculate the same number. Only one should change the pool.

The [Solidity introduction to the EVM](https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html#storage-memory-and-the-stack) describes persistent contract storage and the temporary memory of a call. Think of storage as where the pool can record a balance that later calls must see. A temporary calculation can use the stack or memory. Calculating a result does not by itself update the stored balance.

## A two-call example

The pool starts with ten units and three shares. For this exercise, a quote just returns an amount. A completed redemption pays that amount and retires one share.

| Action | Starting units / shares | Returned amount | Units paid | Stored units / shares afterward |
| --- | --- | ---: | ---: | --- |
| Request a quote | 10 / 3 | 3 | 0 | 10 / 3 |
| Complete a redemption | 10 / 3 | 3 | 3 | 7 / 2 |
| Request a second quote | 7 / 2 | 3 | 0 | 7 / 2 |

The first and last quotes are both three. Looking only at the quoted amount would hide the fact that the pool changed between calls.

**Check yourself.** Suppose the second action were also a quote. What would the third call observe?

<details>
<summary>Compare your answer</summary>

It would observe ten units and three shares. All three calls would return three, and nobody would receive a payment.

</details>

[Next · Who gets the rounding difference?](vault-rounding.md)
