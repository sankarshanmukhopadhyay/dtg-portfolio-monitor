---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2026-12-21T02:03:32.690046Z  
**Evidence through:** 2026-12-21T02:00:53Z  
**Source revision:** `45d01af79e1aa57ed90ca9d4aacfb2d6643c61b3` · **Collection run:** `50711367711` · **Publication state:** `workflow-generated`  
**Change units:** 825 · **Material:** 288  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 137
- **Review-required assertions:** 0
- **Watch assertions:** 9
- **Open findings:** 182

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Credentials and evidence**.

**Implementation and interoperability** — 170 material change units, led by delivery and maintenance, credentials and proof.
**Governed action** — 79 material change units, led by delivery and maintenance, protocol and interoperability.
**Credentials and evidence** — 4 material change units, led by delivery and maintenance, security and privacy.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 7 | 4 |
| Governed action | **Advancing strongly** | 128 | 79 |
| Implementation and interoperability | **Advancing strongly** | 498 | 170 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Governed action.** Material activity is present on both sides of the declared `supplies-evidence-to` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: specification and implementation are moving together.** The monitor observed 2 material specification change unit(s) and 130 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 65 material specification change unit(s) and 162 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 5 material specification change unit(s) and 162 material implementation change unit(s).

## Attention signals

- Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.
- Governed action has material activity while related capability Human trust and safety is quiet in this observation window. This is a coordination signal, not a finding of failure.

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-57B972BB5EB42308` | watch | moving-together | Credentials and evidence specification and implementation are moving together in this window. |
| `DTG-A-FFA7941F751512DF` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-64F3B6A244FE4B00` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-8578BA8EF6670F4C` | watch | observed | Material movement is present on both sides of the declared supplies-evidence-to relationship. |
| `DTG-A-76C1236C804C4A71` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-589155082BE72FE3` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-73340F71F1B006B9` | watch | observed | Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. |
| `DTG-A-E517313ADD6D9E3D` | watch | observed | Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window. |
| `DTG-A-A14BB7FDD01AD8FA` | watch | observed | Governed action has material activity while related capability Human trust and safety is quiet in this observation window. |

## What to watch next

1. Whether **Credentials and evidence** implementation experience feeds back into the associated specification work.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether activity resumes or remains intentionally stable in **Relationships and naming** while related work advances.
4. Whether activity resumes or remains intentionally stable in **Human trust and safety** while related work advances.
5. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
