# Smart Contract Security

[**Denis Masesi**](https://github.com/denismasesi) · [Foundations](foundations/README.md) · [Labs](labs/README.md) · [Review checklists](checklists/README.md) · [Study guide](GUIDE.md)

I’m a quantitative researcher learning smart contract security. In a financial model, I can give three people exactly one third of a pool. In a contract, I have to tell the computer what to do with the last indivisible unit.

That’s where I like to start. I write down what each person should be able to claim, work through a small example by hand, then turn the rule into a test.

## Who gets the tenth unit?

Three people own one share each in a pool holding ten units. Each person redeems separately. The pool divides its remaining balance by the number of shares still outstanding and rounds down.

![The first two holders receive three units each. The last receives four. After each payment the balance falls to seven, four and zero.](labs/share-rounding/results/payouts.svg)

**The books balance. The payouts differ.** If a test checks only that ten units went in and ten came out, it will pass. To understand the rule, I also need to ask what happens when the same person goes first instead of last.

[Read the reasoning](foundations/vault-rounding.md) · [Try another balance](labs/share-rounding/README.md) · [Inspect the numbers](labs/share-rounding/results/payouts.csv)

## Where to start

| Question | Learn the idea | Put it to work |
| --- | --- | --- |
| What does the next call remember? | [EVM storage and memory](foundations/state.md) | [Trace a balance change](checklists/accounting.md) |
| Who receives a rounding remainder? | [Shares and whole units](foundations/vault-rounding.md) | [Run the payout lab](labs/share-rounding/README.md) |
| When is a price too old? | [Price timestamps](foundations/price-time.md) | [Test the time boundary](labs/price-freshness/README.md) |
| Who can change a fee? | [Roles and permissions](foundations/permissions.md) | [Review a permission change](checklists/permissions.md) |

## Questions on my desk

- **Vault accounting** — If the pool keeps two extra decimal places, how much does the rounding difference shrink in token terms?
- **Market data** — How should a model distinguish the time a price was observed from the time it became available?
- **Solidity** — Which parts of a calculation should survive the end of a call? How would I show that in a small Foundry test?

## Run the labs

Use Python 3.10 or newer from the repository root. The examples run locally with the standard library. No wallet, network connection or market data is needed.

```bash
python labs/share-rounding/run.py --units 11 --shares 3
python labs/price-freshness/run.py --now 1000 --updated 939 --limit 60
```

Expect payouts of **3, 4 and 4** in the first example. The second reads **too old** because the update is 61 seconds old.

[Rebuild the figures and run the tests](GUIDE.md#reproduce-the-examples) · [Add a study entry](GUIDE.md#add-an-entry) · [Browse the templates](templates/README.md)

---

These are learning exercises using fictional rules and small models. I keep formal audit reports and disclosures separate. Corrections are welcome, especially a small example that changes a conclusion.
