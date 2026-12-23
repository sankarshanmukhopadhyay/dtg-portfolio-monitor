---
title: Dashboard
nav_order: 3
permalink: /dashboard/
---
# Portfolio dashboard

**Generated:** 2026-12-23T19:05:44.839815Z  
**Evidence through:** 2026-12-23T18:49:01Z  
**Source revision:** `d687785d0fc510209ef0241dcd90ec33625b2e59` · **Collection run:** `51414053143`  

## Review now

**119 decision finding(s)** · **0 review-required assertion(s)**

### Decision findings

| Urgency | Repository | Finding | Impact | Evidence |
|---|---|---|---|---|
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `1051f0c6d1d6282764bd0e20` feat(vta-service)!: refuse key changes that strand a holder outside the VTA (VTI-KEY-230, VTI-KEY-231, VTI-KEY-233) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3425) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `25c0e983c05e649f9370f2a9` fix(approvals)!: scoped approval rules, approver authority, witness-change caps (VTI-APV-001/006/009, KEY-182, KEY-199) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3502) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `268e6a46d02ed1aaa409f24d` feat(vta-service)!: context-secrets-release, the authorization layer for vta/contexts/secrets 2.0 (VTI-CTX-030 – 037) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3476) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `6f69d03e4f5550059d04241e` vta-sdk-v0.112.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-sdk-v0.112.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `81d2a2d4d953dfae9caf7228` fix(vti-oob-server)!: tell a decline reason only after the approver approved | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3477) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `820948c74844a95304ba628b` feat!: accept level-2 approvals signed for authentication (grant 0.5, approve-response 0.8, decision 0.3) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3464) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `8b4fa3be4f26abd7aecc5870` vta-signing-v0.4.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-signing-v0.4.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `98db28fde33bf5df8e2851d7` vta-service-v0.105.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-service-v0.105.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `af94febe2304bf0e44eb0c2a` fix(vta-sdk): verify attest replies against a fresh DID document; one spelling of a sign-attestation grant (#3368) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/commit/d6430c9cb344bf058fd202883aec8a5bba479f55) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `b89dbd518fb3f4c5e8efe460` vta-key-roles-v0.5.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-key-roles-v0.5.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `b8d5f4dcc0e69b8afd439b76` feat(vti-oob-server)!: serve auth/oob claim 0.4 and prove 0.6 so a level-2 community answers wallet sign-in (VTI-KEY-087) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3417) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `bb1fb9ab112fb994be2b23ab` vti-common-v0.88.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vti-common-v0.88.0) |

## Watch

**9 deterministic watch assertion(s)** · **48 other finding(s)**

- `DTG-A-E62319194749A8C4` — Credentials and evidence specification and implementation are moving together in this window.
- `DTG-A-B2C9B40A1883E50C` — Governed action specification and implementation are moving together in this window.
- `DTG-A-6BE851E6772881D7` — Governed action specification and implementation are moving together in this window.
- `DTG-A-7F28615A95577557` — Material movement is present on both sides of the declared supplies-evidence-to relationship.
- `DTG-A-C4A9BF51151566B8` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-40B26509012A83C4` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-A1BD31AD7E6007F7` — Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window.
- `DTG-A-0806F008C3D7A7E0` — Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window.

## Recently disposed

_No explicit finding dispositions are represented in the current snapshot._

## Portfolio movement

**Change units:** 825 · **Material:** 275 · **Breaking:** 48 · **Tagged releases:** 312 · **Cross-repository:** 132  
**Duplicate representations consolidated:** 329

[Read the DTG Domain Brief]({{ '/domain-brief/' | relative_url }}){: .btn .btn-primary }

### Capability pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 7 | 4 |
| Governed action | **Advancing strongly** | 120 | 70 |
| Implementation and interoperability | **Advancing strongly** | 446 | 147 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

### Leading themes

- **Delivery and maintenance:** 500
- **Protocol and interoperability:** 249
- **Credentials and proof:** 221
- **Authority and delegation:** 210
- **Transport and routing:** 157

### Portfolio intelligence

- **Cross-capability convergence signals:** 3
- **Specification/implementation signals:** 3
- **Attention signals:** 3
- **Machine-addressable assertions:** 9
