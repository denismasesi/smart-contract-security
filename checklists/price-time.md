[Checklists](README.md) / Market data

# Price timestamps

- [ ] Name the clock, units and timestamp meaning for each input.
- [ ] State what counts as missing information and how it differs from a future timestamp.
- [ ] Specify the maximum age, its rationale and whether equality is allowed.
- [ ] Record results immediately before, exactly at and immediately after the boundary.
- [ ] Separate the timestamp outcome from any judgment about the price or its denomination.
- [ ] Describe what the caller should observe if no valid time exists.

**Worked check** · With the [clock lab’s inclusive rule](../labs/price-freshness/README.md), ages 59, 60 and 61 seconds give within limit, within limit and too old.

**Decision to document** · If observation and publication times differ, which delay does the policy intend to limit?
