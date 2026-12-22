---
title: Dashboard
nav_order: 3
permalink: /dashboard/
---
# Portfolio dashboard

**Generated:** 2026-12-22T06:50:29.249790Z  
**Evidence through:** 2026-12-22T06:47:51Z  
**Source revision:** `15aca3d2f25b9f535f76e1ec787853907b87ee11` · **Collection run:** `50993769913`  

## Review now

**114 decision finding(s)** · **0 review-required assertion(s)**

### Decision findings

| Urgency | Repository | Finding | Impact | Evidence |
|---|---|---|---|---|
| **elevated** | `OpenVTC/verifiable-git-infrastructure` | `a67f1449dc671143ed865e48` fix(did-git-sign): name a persona key with its owner (VTI-B084); release 0.45.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-git-infrastructure/pull/240) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `1051f0c6d1d6282764bd0e20` feat(vta-service)!: refuse key changes that strand a holder outside the VTA (VTI-KEY-230, VTI-KEY-231, VTI-KEY-233) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3425) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `28b2df054b37e02bb2744018` feat(sealed-transfer)!: Trust Tasks carry the v3 ML-KEM-1024 recipient key | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3327) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `6f69d03e4f5550059d04241e` vta-sdk-v0.112.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-sdk-v0.112.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `820948c74844a95304ba628b` feat!: accept level-2 approvals signed for authentication (grant 0.5, approve-response 0.8, decision 0.3) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3464) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `8948832d7f7b4d9741570b2d` feat(vta)!: keys/sign-http-message — RFC 9421 HTTP message signatures from a VTA-held key | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3341) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `8b4fa3be4f26abd7aecc5870` vta-signing-v0.4.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-signing-v0.4.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `9354d716fd72a2f355bd76f9` feat(vta)!: serve vta/webvh/dids/update/1.2 — list or remove the derived X-Wing key-agreement key | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3333) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `98db28fde33bf5df8e2851d7` vta-service-v0.105.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-service-v0.105.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `af94febe2304bf0e44eb0c2a` fix(vta-sdk): verify attest replies against a fresh DID document; one spelling of a sign-attestation grant (#3368) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/commit/d6430c9cb344bf058fd202883aec8a5bba479f55) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `b89dbd518fb3f4c5e8efe460` vta-key-roles-v0.5.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-key-roles-v0.5.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `b8d5f4dcc0e69b8afd439b76` feat(vti-oob-server)!: serve auth/oob claim 0.4 and prove 0.6 so a level-2 community answers wallet sign-in (VTI-KEY-087) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3417) |

## Watch

**9 deterministic watch assertion(s)** · **44 other finding(s)**

- `DTG-A-9BCE9C5A2DB6158C` — Credentials and evidence specification and implementation are moving together in this window.
- `DTG-A-FDD62C1C0DFC8EE8` — Governed action specification and implementation are moving together in this window.
- `DTG-A-59CE62922BDEA5DD` — Governed action specification and implementation are moving together in this window.
- `DTG-A-0DBD0B0072653797` — Material movement is present on both sides of the declared supplies-evidence-to relationship.
- `DTG-A-3876E52A107ACF4B` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-C9D32CBC32466FD8` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-6896C64E2188EA35` — Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window.
- `DTG-A-C605A230E83767D3` — Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window.

## Recently disposed

_No explicit finding dispositions are represented in the current snapshot._

## Portfolio movement

**Change units:** 786 · **Material:** 263 · **Breaking:** 52 · **Tagged releases:** 319 · **Cross-repository:** 121  
**Duplicate representations consolidated:** 311

[Read the DTG Domain Brief]({{ '/domain-brief/' | relative_url }}){: .btn .btn-primary }

### Capability pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Advancing** | 8 | 5 |
| Governed action | **Advancing strongly** | 124 | 78 |
| Implementation and interoperability | **Advancing strongly** | 445 | 141 |
| Portfolio coordination | **Quiet this window** | 0 | 0 |

### Leading themes

- **Delivery and maintenance:** 477
- **Protocol and interoperability:** 229
- **Credentials and proof:** 221
- **Authority and delegation:** 172
- **Transport and routing:** 139

### Portfolio intelligence

- **Cross-capability convergence signals:** 3
- **Specification/implementation signals:** 3
- **Attention signals:** 3
- **Machine-addressable assertions:** 9
