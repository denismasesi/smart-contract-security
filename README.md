# Security Research & Vulnerability Engineering Log

Structured study notes, vulnerability pattern analyses, and executable proof-of-concept (PoC) labs focused on smart contract security and EVM protocol auditing.

## Repository Map

| Directory | Focus Area | Contents |
| :--- | :--- | :--- |
| [`/foundations`](./foundations) | Protocol & EVM Mechanics | Low-level notes on storage layout, opcodes, and DeFi primitives. |
| [`/bug-classes`](./bug-classes) | Vulnerability Patterns | Root-cause breakdowns, invariant checks, and remediation patterns. |
| [`/exploit-labs`](./exploit-labs) | Practical Exploitation | Runnable Foundry PoCs for wargames, CTFs, and historical hacks. |

---

## Vulnerability Pattern Index (`/bug-classes`)

| Bug Class | Core Invariant Broken | Key Mitigations | Status |
| :--- | :--- | :--- | :--- |
| [Reentrancy](./bug-classes/reentrancy.md) | State updates before external calls | CEI pattern, `ReentrancyGuard` | Complete |
| [Oracle Manipulation](./bug-classes/oracle-manipulation.md) | Spot price resistance | TWAPs, Chainlink heartbeat/staleness checks | In Progress |
| [Precision & Rounding](./bug-classes/precision-and-rounding.md) | Share/asset inflation & dust theft | Virtual offsets, rounding in protocol's favor | Complete |
| [Access Control](./bug-classes/access-control.md) | Privileged function authorization | Role-based modifiers, initializer locks | Complete |

---

## Exploit Labs & Wargames (`/exploit-labs`)

All exploit PoCs are built and verified using [Foundry](https://getfoundry.sh/).

### Running the Labs
```bash
cd exploit-labs
forge install
forge test -vvv