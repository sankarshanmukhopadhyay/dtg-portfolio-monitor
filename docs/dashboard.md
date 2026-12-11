---
title: Dashboard
nav_order: 3
permalink: /dashboard/
---
# Portfolio dashboard

**Generated:** 2026-12-11T05:58:24.412880Z  
**Evidence through:** 2026-12-10T21:57:10Z  
**Source revision:** `73bee3674c4e7d5e7954ef59f126a2876253f7de` · **Collection run:** `48724342519`  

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
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e121b18291ff4d8f4d55fd81` chore: release | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/pull/3175) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `e71a26dd73fd037076ace0e0` vta-service-v0.98.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-service-v0.98.0) |
| **elevated** | `OpenVTC/verifiable-trust-infrastructure` | `f5f1be3e46ed093f616b54a0` vta-sdk-v0.105.0 | potentially-breaking | [source](https://github.com/OpenVTC/verifiable-trust-infrastructure/releases/tag/vta-sdk-v0.105.0) |
| **elevated** | `OpenVTC/vta-agent-memory` | `cb19852688489221778e460b` chore(deps): Bump vta-sdk from 0.87.0 to 0.88.1 | potentially-breaking | [source](https://github.com/OpenVTC/vta-agent-memory/pull/59) |
| **elevated** | `OpenVTC/vta-browser-plugin` | `3f5aea23813dd9ff0c3503e4` Security: prove a PIN with a signature, so the agent's verifier cannot make one | potentially-breaking | [source](https://github.com/OpenVTC/vta-browser-plugin/pull/484) |
| **elevated** | `OpenVTC/vta-browser-plugin` | `6b4842002792079e043994a3` feat(extension): approve a console's key authorization with the device's UV decision | potentially-breaking | [source](https://github.com/OpenVTC/vta-browser-plugin/pull/487) |

### Review-required assertions

| Assertion | State | Statement | Evidence |
|---|---|---|---|
| `DTG-A-00C0AFEC4D61C29E` | implementation-ahead | Credentials and evidence implementation movement is ahead of normative specification activity in this window. | [source](https://github.com/OpenVTC/dtg-credentials/pull/56) |

## Watch

**8 deterministic watch assertion(s)** · **20 other finding(s)**

- `DTG-A-A6B25D721A234A35` — Governed action specification and implementation are moving together in this window.
- `DTG-A-5C7799EDDE765A0B` — Governed action specification and implementation are moving together in this window.
- `DTG-A-FEACE82B663D6D8F` — Material movement is present on both sides of the declared supplies-evidence-to relationship.
- `DTG-A-3CE1A96430BA506C` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-7D97424D7CD23350` — Material movement is present on both sides of the declared exercised-by relationship.
- `DTG-A-D623035436286666` — Credentials and evidence has material activity while related capability Relationships and naming is quiet in this observation window.
- `DTG-A-ECF1036753EC9310` — Credentials and evidence has material activity while related capability Human trust and safety is quiet in this observation window.
- `DTG-A-6FB925C0760CBE58` — Governed action has material activity while related capability Human trust and safety is quiet in this observation window.

## Recently disposed

_No explicit finding dispositions are represented in the current snapshot._

## Portfolio movement

**Change units:** 751 · **Material:** 238 · **Breaking:** 47 · **Tagged releases:** 194 · **Cross-repository:** 50  
**Duplicate representations consolidated:** 283

[Read the DTG Domain Brief]({{ '/domain-brief/' | relative_url }}){: .btn .btn-primary }

### Capability pulse

| Capability | Pulse | Change units | Material |
|---|---|---:|---:|
| Human trust and safety | **Quiet this window** | 0 | 0 |
| Relationships and naming | **Quiet this window** | 0 | 0 |
| Credentials and evidence | **Active** | 8 | 2 |
| Governed action | **Advancing strongly** | 53 | 28 |
| Implementation and interoperability | **Advancing strongly** | 414 | 169 |
| Portfolio coordination | **Active** | 3 | 0 |

### Leading themes

- **Delivery and maintenance:** 513
- **Protocol and interoperability:** 224
- **Security and privacy:** 205
- **Authority and delegation:** 204
- **Credentials and proof:** 198

### Portfolio intelligence

- **Cross-capability convergence signals:** 3
- **Specification/implementation signals:** 3
- **Attention signals:** 3
- **Machine-addressable assertions:** 9
