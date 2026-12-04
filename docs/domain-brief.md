---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-04T13:28:33.849362Z  
**Evidence through:** 2026-12-04T08:35:56Z  
**Source revision:** `06800c565183cec867387dcefbd48edc60588c5c` · **Collection run:** `47343787567` · **Publication state:** `workflow-generated`  
**Change units:** 895 · **Material:** 263  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 29
- **Review-required assertions:** 2
- **Watch assertions:** 3
- **Open findings:** 59

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Human trust and safety**.

**Implementation and interoperability** — 161 material change units, led by delivery and maintenance, credentials and proof.
**Governed action** — 70 material change units, led by delivery and maintenance, protocol and interoperability.
**Human trust and safety** — 5 material change units, led by protocol and interoperability, delivery and maintenance.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Advancing** | 19 | 5 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 3 | 0 |
| Governed action | **Advancing strongly** | 178 | 70 |
| Implementation and interoperability | **Advancing strongly** | 549 | 161 |
| Portfolio coordination | **Active** | 5 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Human trust and safety ↔ Governed action.** Material activity is present on both sides of the declared `pressure-tests` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: implementation movement is ahead of normative specification activity in this window.**
- **Governed action: specification and implementation are moving together.** The monitor observed 70 material specification change unit(s) and 157 material implementation change unit(s).
- **Governed action: implementation movement is ahead of normative specification activity in this window.**

## Attention signals

_No related-capability asymmetry met the current deterministic signal threshold._

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-2756E1D25B49247E` | review-required | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-1A0F42A962CFB2E5` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-17F3A535C0D52CF4` | review-required | implementation-ahead | Governed action implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-C782DD585FA28E5C` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-5623592498C5C5B9` | watch | observed | Material movement is present on both sides of the declared pressure-tests relationship. |

## What to watch next

1. Whether normative work catches up with implementation movement in **Credentials and evidence**.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether normative work catches up with implementation movement in **Governed action**.
4. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.
5. Whether the current convergence between **Human trust and safety** and **Governed action** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
