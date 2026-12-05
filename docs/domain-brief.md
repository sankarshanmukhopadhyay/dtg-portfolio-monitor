---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-05T07:57:46.636154Z  
**Evidence through:** 2026-12-05T07:11:24Z  
**Source revision:** `e30f86177a6388462e13e1ef13595c4b5b893b1c` · **Collection run:** `47496523564` · **Publication state:** `workflow-generated`  
**Change units:** 807 · **Material:** 253  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 22
- **Review-required assertions:** 2
- **Watch assertions:** 3
- **Open findings:** 50

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Human trust and safety**.

**Implementation and interoperability** — 154 material change units, led by delivery and maintenance, protocol and interoperability.
**Governed action** — 71 material change units, led by delivery and maintenance, protocol and interoperability.
**Human trust and safety** — 1 material change unit, led by delivery and maintenance, protocol and interoperability.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Active** | 8 | 1 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 2 | 0 |
| Governed action | **Advancing strongly** | 177 | 71 |
| Implementation and interoperability | **Advancing strongly** | 476 | 154 |
| Portfolio coordination | **Active** | 7 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Human trust and safety ↔ Governed action.** Material activity is present on both sides of the declared `pressure-tests` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: implementation movement is ahead of normative specification activity in this window.**
- **Governed action: specification and implementation are moving together.** The monitor observed 70 material specification change unit(s) and 149 material implementation change unit(s).
- **Governed action: implementation movement is ahead of normative specification activity in this window.**

## Attention signals

_No related-capability asymmetry met the current deterministic signal threshold._

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-101E1C7434FC2505` | review-required | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-9E85B39D83525763` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-2FA2C52673298428` | review-required | implementation-ahead | Governed action implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-8D1B49F0D31EF2C8` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-2940DB4BA58642C0` | watch | observed | Material movement is present on both sides of the declared pressure-tests relationship. |

## What to watch next

1. Whether normative work catches up with implementation movement in **Credentials and evidence**.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether normative work catches up with implementation movement in **Governed action**.
4. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.
5. Whether the current convergence between **Human trust and safety** and **Governed action** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
