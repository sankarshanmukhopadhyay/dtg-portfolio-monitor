---
title: Dashboard
nav_order: 3
permalink: /dashboard/
---
# Portfolio dashboard

**Generated:** 2026-12-09T11:36:42.438659Z  
**Evidence through:** 2026-12-09T11:30:48Z  
**Source revision:** `ac1e1714940d830aabe124eb92b2bc4eac167a90` · **Collection run:** `48292798524`  

## Review now

**18 decision finding(s)** · **1 review-required assertion(s)**

### Decision findings

| Urgency | Repository | Finding | Impact | Evidence |
|---|---|---|---|---|
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `289a6535904c48b722027474` security(keys)!: free-standing key names are unique per owner (VTI-B084) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3173) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `4102168fe35531a71b0afe97` security(vta-service)!: a vtaPin verifier that cannot make a proof | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3018) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `53fbb9cba28a7d63536ff15f` vta-service-v0.100.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-service-v0.100.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `84c4be7dc6dabcc249e09fff` feat(vta): serve rooms/keys/present/0.3 - an earlier leaf end and an audited grantId | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3176) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `877d1f4a714007d0f9dabb01` feat(vta)!: ask for passkey attestation when enrolling a verification method (enroll-challenge 0.2) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3106) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `9e234d9fb59111c9df60aab2` vta-sdk-v0.107.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-sdk-v0.107.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `c46080eb17fddd97a5353bc5` feat!: hidden vetting, voting and events on PCS 0.2 (pcreds) | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3007) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e121b18291ff4d8f4d55fd81` chore: release | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3175) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e71a26dd73fd037076ace0e0` vta-service-v0.98.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-service-v0.98.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `f5f1be3e46ed093f616b54a0` vta-sdk-v0.105.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-sdk-v0.105.0) |
| **elevated** | `OpenVTC/vta-agent-memory` | `cb19852688489221778e460b` chore(deps): Bump vta-sdk from 0.87.0 to 0.88.1 | potentially-breaking | [source](https://github.com/OpenVTC/vta-agent-memory/pull/59) |
| **elevated** | `OpenVTC/vta-browser-plugin` | `3f5aea23813dd9ff0c3503e4` Security: prove a PIN with a signature, so the agent's verifier cannot make one | potentially-breaking | [source](https://github.com/OpenVTC/vta-browser-plugin/pull/484) |

### Review-required assertions

| Assertion | State | Statement | Evidence |
|---|---|---|---|
| `DTG-A-AAB6ECACC68C36F2` | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. | [source](https://github.com/OpenVTC/dtg-credentials/pull/56) |

## Watch

**8 deterministic watch assertion(s)** · **18 other finding(s)**

- `DTG-A-B904922D638162DB` — Governed action specification and implementation are moving together in this window.
- `DTG-A-72D7BC509C2FCE45` — Governed action specification and implementation are moving together in this window.
- `DTG-A-8DA720A7E70025FD` — Material movement is present on both sides of the declared supplies-evidence-to relationship.
- `DTG-A-3ED9A4529B89D21E` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-1DBFA56EEEE220F1` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-D623035436286666` — Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window.
- `DTG-A-ECF1036753EC9310` — Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window.
- `DTG-A-A6139ED0227E5B7F` — Governed action has material activity while related capability Human trust and safety is quiet in this observation window.

## Recently disposed

_No explicit finding dispositions are represented in the current snapshot._

## Portfolio movement

**Change units:** 863 · **Material:** 278 · **Breaking:** 54 · **Tagged releases:** 285 · **Cross-repository:** 52  
**Duplicate representations consolidated:** 299

[Read the DTG Domain Brief]({{ '/domain-brief/' | relative_url }}){: .btn .btn-primary }

### Capability pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 8 | 2 |
| Governed action | **Advancing strongly** | 69 | 42 |
| Implementation and interoperability | **Advancing strongly** | 497 | 195 |
| Portfolio coordination | **Active** | 3 | 0 |

### Leading themes

- **Delivery and maintenance:** 564
- **Protocol and interoperability:** 256
- **Authority and delegation:** 230
- **Credentials and proof:** 229
- **Security and privacy:** 214

### Portfolio intelligence

- **Cross-capability convergence signals:** 3
- **Specification/implementation signals:** 3
- **Attention signals:** 3
- **Machine-addressable assertions:** 9
