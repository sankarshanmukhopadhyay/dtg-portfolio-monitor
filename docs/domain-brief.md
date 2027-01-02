---
title: DTG Domain Brief
nav_order: 2
permalink: /domain-brief/
---
# DTG Domain Brief

**Generated:** 2027-01-02T06:37:42.587715Z  
**Evidence through:** 2027-01-02T06:27:58Z  
**Source revision:** `f16a67dab0c99be68a3f159036258db9ca0b2932` · **Collection run:** `53261001421` · **Publication state:** `workflow-generated`  
**Change units:** 1042 · **Material:** 271  

This is the situational-awareness view of the monitored DTG portfolio. It interprets observed GitHub evidence through the declared [DTG domain model]({{ '/domain-model/' | relative_url }}). It is not an official ToIP architectural statement.

## Review queue

- **Decision findings:** 130
- **Review-required assertions:** 1
- **Watch assertions:** 8
- **Open findings:** 164

Review-required items are deterministic coordination or alignment signals. They are not automatic declarations of specification failure.

## Where DTG is moving

The strongest observed movement is currently concentrated in **Implementation and interoperability, Governed action, and Credentials and evidence**.

**Implementation and interoperability** — 167 material change units, led by delivery and maintenance, authority and delegation.
**Governed action** — 70 material change units, led by delivery and maintenance, protocol and interoperability.
**Credentials and evidence** — 3 material change units, led by delivery and maintenance, security and privacy.

## Portfolio pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Active** | 1 | 1 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 10 | 3 |
| Governed action | **Advancing strongly** | 142 | 70 |
| Implementation and interoperability | **Advancing strongly** | 542 | 167 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

> **Quiet is not a failure state.** It means no activity was observed in the monitored GitHub streams during this window; the capability may be stable, on a different cadence, or active elsewhere.

## Cross-workstream convergence

- **Governed action ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Implementation and interoperability.** Material activity is present on both sides of the declared `exercised-by` relationship around authority and delegation, credentials and proof.
- **Credentials and evidence ↔ Governed action.** Material activity is present on both sides of the declared `supplies-evidence-to` relationship around authority and delegation, credentials and proof.
- **Human trust and safety ↔ Governed action.** Material activity is present on both sides of the declared `pressure-tests` relationship around authority and delegation, credentials and proof.
- **Human trust and safety ↔ Credentials and evidence.** Material activity is present on both sides of the declared `pressure-tests` relationship around authority and delegation, credentials and proof.

## Specification and implementation alignment

- **Credentials and evidence: specification and implementation are moving together.** The monitor observed 2 material specification change unit(s) and 114 material implementation change unit(s).
- **Governed action: specification and implementation are moving together.** The monitor observed 70 material specification change unit(s) and 164 material implementation change unit(s).
- **Governed action: implementation movement is ahead of normative specification activity in this window.**

## Attention signals

- Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. This is a coordination signal, not a finding of failure.

## Machine-addressable assertions

| Assertion | Class | State | Statement |
|---|---|---|---|
| `DTG-A-255EDDAA68B6A97F` | watch | moving-together | Credentials and evidence specification and implementation are moving together in this window. |
| `DTG-A-3905667C94453D9E` | watch | moving-together | Governed action specification and implementation are moving together in this window. |
| `DTG-A-1577AD6C46C80467` | review-required | implementation-ahead | Governed action implementation movement is ahead of normative specification activity in this window. |
| `DTG-A-5FAD7091B0375E02` | watch | observed | Material movement is present on both sides of the declared supplies-evidence-to relationship. |
| `DTG-A-0058EF8C7DB88072` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-69DC2402FB140F4A` | watch | observed | Material movement is present on both sides of the declared exercised-by relationship. |
| `DTG-A-934C01F61CEE2504` | watch | observed | Material movement is present on both sides of the declared pressure-tests relationship. |
| `DTG-A-57E9719E20B949B2` | watch | observed | Material movement is present on both sides of the declared pressure-tests relationship. |
| `DTG-A-5F21EB000C066B44` | watch | observed | Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window. |

## What to watch next

1. Whether **Credentials and evidence** implementation experience feeds back into the associated specification work.
2. Whether **Governed action** implementation experience feeds back into the associated specification work.
3. Whether normative work catches up with implementation movement in **Governed action**.
4. Whether activity resumes or remains intentionally stable in **Relationships and naming** while related work advances.
5. Whether the current convergence between **Governed action** and **Implementation and interoperability** creates new cross-repository dependencies or review needs.

## Evidence trail

Use the [Dashboard]({{ '/dashboard/' | relative_url }}) for capability-level indicators and the [Portfolio Status]({{ '/portfolio-status/' | relative_url }}) for the canonical event register and source links.

The machine-readable awareness snapshot is persisted under `data/awareness/`. Assertions carry stable IDs, deterministic confidence and direct evidence URLs so each published interpretation can be reproduced from versioned evidence and configuration.
