---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-26T06:05:55.129986Z  
**Evidence through:** 2026-12-26T06:01:44Z  
**Source revision:** `8b6cff545126cdf77597922bf4edbaff70b3caec` · **Collection run:** `51906689166` · **Publication state:** `workflow-generated`  
**Change units:** 543 · **Material:** 186  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 71
- **Review-required assertions:** 0
- **Watch assertions:** 9
- **Open findings:** 105

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Credentials and evidence**.

**Implementation and interoperability** — 94 material change units, led by delivery and maintenance, authority and delegation.
**Governed action** — 31 material change units, led by delivery and maintenance, protocol and interoperability.
**Credentials and evidence** — 4 material change units, led by security and privacy, delivery and maintenance.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 7 | 4 |
| Governed action | **Advancing strongly** | 61 | 31 |
| Implementation and interoperability | **Advancing strongly** | 240 | 94 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Governed action.** Material activity is present on both sides of the declared `supplies-evidence-to` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: specification and implementation are moving together.** The monitor observed 2 material specification change unit(s) and 64 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 24 material specification change unit(s) and 90 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 2 material specification change unit(s) and 90 material implementation change unit(s).

## Attention signals

- Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Governed action has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-A7C1CC724714C4BC` | watch | moving-together | Credentials and evidence specification and implementation are moving together in this window. |
| `DTG-A-B0FA46F1DEDAA337` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-0E9D2F5D8FF71006` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-D61871D0B48FC645` | watch | observed | Material movement is present on both sides of the declared supplies-evidence-to relationship. |
| `DTG-A-4EDF32F323905461` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-09697BD7B248BCDC` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-8EF027DB2FF81BAB` | watch | observed | Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. |
| `DTG-A-6E68FA1345A56B94` | watch | observed | Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. |
| `DTG-A-3D405F8782901047` | watch | observed | Governed action has material activity while related capability Human trust and safety is quiet in this observation window. |

## What to watch next

1. Whether **Credentials and evidence** implementation experience feeds back into the associated specification work.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether activity resumes or remains intentionally stable in **Relationships and naming** while related work advances.
4. Whether activity resumes or remains intentionally stable in **Human trust and safety** while related work advances.
5. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
