---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-05T20:38:42.899558Z  
**Evidence through:** 2026-12-05T20:35:52Z  
**Source revision:** `78bee78ccbd9e01eb85038d8f866145026f0a083` · **Collection run:** `47566410679` · **Publication state:** `workflow-generated`  
**Change units:** 738 · **Material:** 238  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 22
- **Review-required assertions:** 2
- **Watch assertions:** 3
- **Open findings:** 49

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Human trust and safety**.

**Implementation and interoperability** — 141 material change units, led by delivery and maintenance, credentials and proof.
**Governed action** — 72 material change units, led by delivery and maintenance, protocol and interoperability.
**Human trust and safety** — 1 material change unit, led by delivery and maintenance, protocol and interoperability.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Active** | 8 | 1 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 2 | 0 |
| Governed action | **Advancing strongly** | 169 | 72 |
| Implementation and interoperability | **Advancing strongly** | 435 | 141 |
| Portfolio coordination | **Active** | 7 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Human trust and safety ↔ Governed action.** Material activity is present on both sides of the declared `pressure-tests` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: implementation movement is ahead of normative specification activity in this window.**
- **Governed action: specification and implementation are moving together.** The monitor observed 71 material specification change unit(s) and 136 material implementation change unit(s).
- **Governed action: implementation movement is ahead of normative specification activity in this window.**

## Attention signals

_No related-capability asymmetry met the current deterministic signal threshold._

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-38E7E1F545C3299D` | review-required | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-857739778910AF32` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-635CC650C58D9536` | review-required | implementation-ahead | Governed action implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-E31986BFA468BA56` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-C9BFEA03BF23BA36` | watch | observed | Material movement is present on both sides of the declared pressure-tests relationship. |

## What to watch next

1. Whether normative work catches up with implementation movement in **Credentials and evidence**.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether normative work catches up with implementation movement in **Governed action**.
4. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.
5. Whether the current convergence between **Human trust and safety** and **Governed action** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
