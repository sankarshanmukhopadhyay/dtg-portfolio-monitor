---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-25T06:18:03.908718Z  
**Evidence through:** 2026-12-25T06:15:34Z  
**Source revision:** `bce1ece95c6f154267f37e8a7e2f9ef58f4ce48c` · **Collection run:** `51738049140` · **Publication state:** `workflow-generated`  
**Change units:** 617 · **Material:** 191  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 73
- **Review-required assertions:** 0
- **Watch assertions:** 9
- **Open findings:** 108

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Credentials and evidence**.

**Implementation and interoperability** — 100 material change units, led by delivery and maintenance, authority and delegation.
**Governed action** — 33 material change units, led by delivery and maintenance, protocol and interoperability.
**Credentials and evidence** — 3 material change units, led by security and privacy, delivery and maintenance.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 6 | 3 |
| Governed action | **Advancing strongly** | 62 | 33 |
| Implementation and interoperability | **Advancing strongly** | 288 | 100 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Governed action.** Material activity is present on both sides of the declared `supplies-evidence-to` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: specification and implementation are moving together.** The monitor observed 1 material specification change unit(s) and 72 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 26 material specification change unit(s) and 96 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 2 material specification change unit(s) and 96 material implementation change unit(s).

## Attention signals

- Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Governed action has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-49F2E1E1EBD4CBAD` | watch | moving-together | Credentials and evidence specification and implementation are moving together in this window. |
| `DTG-A-9C271E4BDBB8726B` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-E3F98362BC822BBB` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-4EC3D4BBB35A4C63` | watch | observed | Material movement is present on both sides of the declared supplies-evidence-to relationship. |
| `DTG-A-B503DF901BEF0DD5` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-5BC81EDC13318950` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-7B4DBF31BC8E598E` | watch | observed | Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. |
| `DTG-A-0713E983488B1357` | watch | observed | Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. |
| `DTG-A-BB360CBC683476AE` | watch | observed | Governed action has material activity while related capability Human trust and safety is quiet in this observation window. |

## What to watch next

1. Whether **Credentials and evidence** implementation experience feeds back into the associated specification work.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether activity resumes or remains intentionally stable in **Relationships and naming** while related work advances.
4. Whether activity resumes or remains intentionally stable in **Human trust and safety** while related work advances.
5. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
