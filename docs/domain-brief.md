---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-06T07:44:05.045624Z  
**Evidence through:** 2026-12-06T07:28:39Z  
**Source revision:** `b7ba0a6f995cfc1dda07806344218feb5aa40580` · **Collection run:** `47624182374` · **Publication state:** `workflow-generated`  
**Change units:** 982 · **Material:** 291  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 22
- **Review-required assertions:** 1
- **Watch assertions:** 3
- **Open findings:** 52

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Portfolio coordination**.

**Implementation and interoperability** — 181 material change units, led by delivery and maintenance, protocol and interoperability.
**Governed action** — 74 material change units, led by delivery and maintenance, protocol and interoperability.
**Portfolio coordination** — 0 material change units, led by delivery and maintenance, human trust experience.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Active** | 6 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 3 | 0 |
| Governed action | **Advancing strongly** | 164 | 74 |
| Implementation and interoperability | **Advancing strongly** | 510 | 181 |
| Portfolio coordination | **Active** | 7 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: implementation movement is ahead of normative specification activity in this window.**
- **Governed action: specification and implementation are moving together.** The monitor observed 72 material specification change unit(s) and 173 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 1 material specification change unit(s) and 173 material implementation change unit(s).

## Attention signals

_No related-capability asymmetry met the current deterministic signal threshold._

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-407F9DD1A5691A7A` | review-required | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-857739778910AF32` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-14F98F6E95D8750E` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-E31986BFA468BA56` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |

## What to watch next

1. Whether normative work catches up with implementation movement in **Credentials and evidence**.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
