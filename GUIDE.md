[Smart Contract Security](README.md) / Study guide

# From a question to a test

A useful study entry answers one question well enough that someone else can check the reasoning. Choose the smallest example you can calculate by hand.

## Your first session

1. Read the [state trace](foundations/state.md). Cover the last column and predict what the next call will see.
2. Try the [share lab](labs/share-rounding/README.md) with 11 units. Explain the second payout without opening the code.
3. Use the [accounting checklist](checklists/accounting.md) to explain why conservation alone cannot tell you whether the distribution is acceptable.
4. Repeat the process with the [price lab](labs/price-freshness/README.md). Write down a time policy before you look at the expected decisions.

## Reproduce the examples

Run from the repository root with Python 3.10 or newer. If your Windows installation uses the Python launcher, `py` can replace `python`.

```bash
python tools/reproduce.py
python -m unittest discover -s tests -v
```

The [rebuild script](tools/reproduce.py) regenerates the two example CSV tables and the [payout chart](tools/figure.py) from their fixed cases. The tests compare the arithmetic with an independent calculation, exercise the timing rules and check that the project generator preserves existing entries. Running an individual lab with different inputs only prints a result.

## Add an entry

Choose one command. The [generator](tools/new.py) fills in the title and links the new entry in the relevant collection index.

```bash
python tools/new.py note token-units "How small is one unit?"
python tools/new.py lab fee-rounding "What changes when fees are rounded?"
python tools/new.py checklist fee-policy "Fee policy"
```

| Type | Example path | What belongs there |
| --- | --- | --- |
| Note | `foundations/token-units.md` | A definition, a trace you can verify and a primary source |
| Lab | `labs/fee-rounding/README.md` | A prediction, a local experiment and the expected output |
| Checklist | `checklists/fee-policy.md` | Review questions tied to an example and evidence |

The script creates Markdown only. Add code when the model is ready. It will refuse to overwrite a file, lab directory or existing index entry. To work by hand, copy a [template](templates/README.md) and add a relative link before the collection’s `end:index` comment.

## Develop a lab

For a small experiment, keep a README, a local runner and a small results table together. Name the inputs and units, then write one expected answer by hand. Add tests under `tests/` that compare the prediction with the model.

For a future Solidity lab, document the compiler and Foundry versions you used, keep the exercise self-contained and include a local test that checks the expected state. Label a lab runnable only after you have verified its command from a clean copy. The two bundled Python models are independent of Foundry.

## Keep the index useful

- Replace **Draft** with a short question and **Pending** with a link to a worked example or check.
- Put only the most useful starting points on the main page. Keep the complete list in each collection.
- Give credit for source material. Distinguish a standard’s requirements from your own assumptions.
- Keep private notes and credentials out of version control. Review staged files before publishing. Ignore rules do not remove files Git already tracks.
- Keep real disclosures and client material separate from the exercises. A learning log can stand on its own.
