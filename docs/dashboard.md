---
title: Dashboard
nav_order: 3
permalink: /dashboard/
---
# Portfolio dashboard

**Generated:** 2026-12-25T06:18:03.908718Z  
**Evidence through:** 2026-12-25T06:15:34Z  
**Source revision:** `bce1ece95c6f154267f37e8a7e2f9ef58f4ce48c` · **Collection run:** `51738049140`  

## Review now

**73 decision finding(s)** · **0 review-required assertion(s)**

### Decision findings

| Urgency | Repository | Finding | Impact | Evidence |
|---|---|---|---|---|
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `1051f0c6d1d6282764bd0e20` feat(vta-service)!: refuse key changes that strand a holder outside the VTA (VTI-KEY-230, VTI-KEY-231, VTI-KEY-233) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3425) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `25c0e983c05e649f9370f2a9` fix(approvals)!: scoped approval rules, approver authority, witness-change caps (VTI-APV-001/006/009, KEY-182, KEY-199) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3502) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `268e6a46d02ed1aaa409f24d` feat(vta-service)!: context-secrets-release, the authorization layer for vta/contexts/secrets 2.0 (VTI-CTX-030 – 037) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3476) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `81d2a2d4d953dfae9caf7228` fix(vti-oob-server)!: tell a decline reason only after the approver approved | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3477) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `820948c74844a95304ba628b` feat!: accept level-2 approvals signed for authentication (grant 0.5, approve-response 0.8, decision 0.3) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3464) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `b8d5f4dcc0e69b8afd439b76` feat(vti-oob-server)!: serve auth/oob claim 0.4 and prove 0.6 so a level-2 community answers wallet sign-in (VTI-KEY-087) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3417) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `c0b0108087d051c9a024103a` feat(vta-service)!: attestation grants on initiator entries, bounded by their writing entry (VTI-ACL-111, VTI-ACL-112) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3419) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `d6befb5f0bf7bca837d62ed6` feat(acl)!: replace the withdrawn hand-off with claimBy bootstrap entries (VTI-ACL-004/053/059, CLT-014/029) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3503) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e121b18291ff4d8f4d55fd81` chore: release | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3490) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e4f6b292ff18253423f63645` feat(vti-oob-server): serve auth/oob/redeem 0.7 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3482) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `ea2130a52e68c4b21857c07b` feat(acl)!: transfer or suspend what a departing writer wrote (VTI-ACL-074 – 079) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3515) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `03533609a212538d3701cefe` vtc-audit-v0.27.0 | unknown | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vtc-audit-v0.27.0) |

## Watch

**9 deterministic watch assertion(s)** · **35 other finding(s)**

- `DTG-A-49F2E1E1EBD4CBAD` — Credentials and evidence specification and implementation are moving together in this window.
- `DTG-A-9C271E4BDBB8726B` — Governed action specification and implementation are moving together in this window.
- `DTG-A-E3F98362BC822BBB` — Governed action specification and implementation are moving together in this window.
- `DTG-A-4EC3D4BBB35A4C63` — Material movement is present on both sides of the declared supplies-evidence-to relationship.
- `DTG-A-B503DF901BEF0DD5` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-5BC81EDC13318950` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-7B4DBF31BC8E598E` — Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window.
- `DTG-A-0713E983488B1357` — Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window.

## Recently disposed

_No explicit finding dispositions are represented in the current snapshot._

## Portfolio movement

**Change units:** 617 · **Material:** 191 · **Breaking:** 41 · **Tagged releases:** 176 · **Cross-repository:** 87  
**Duplicate representations consolidated:** 268

[Read the DTG Domain Brief]({{ '/domain-brief/' | relative_url }}){: .btn .btn-primary }

### Capability pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 6 | 3 |
| Governed action | **Advancing strongly** | 62 | 33 |
| Implementation and interoperability | **Advancing strongly** | 288 | 100 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

### Leading themes

- **Delivery and maintenance:** 394
- **Protocol and interoperability:** 178
- **Credentials and proof:** 160
- **Authority and delegation:** 158
- **Transport and routing:** 130

### Portfolio intelligence

- **Cross-capability convergence signals:** 3
- **Specification/implementation signals:** 3
- **Attention signals:** 3
- **Machine-addressable assertions:** 9
