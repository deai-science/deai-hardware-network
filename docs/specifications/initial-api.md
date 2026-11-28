# Product and API draft

**Target users:** embedded engineers integrating regression checks into CI, agent developers requesting approved test recipes, and operators managing a bounded physical bench. Initial acceptance targets are reliable listing, safe reservation and recovery, readable evidence, and clear error states. A paid self-serve service depends on separate commercial gates.

| Proposed route | Contract |
| --- | --- |
| `GET /v1/capabilities` | Versioned public discovery. Separate inventory and readiness. Expose no internal endpoints. |
| `POST /v1/quotes` | Tenant + capability/version + recipe + requested limits. Return opaque quote, policy snapshot, expiry and availability state. |
| `POST /v1/jobs` | Verify tenant, capability, quote, inspected artifact digest and idempotency key. Return `202` plus job handle, or policy/capacity error. Future payment constraint is a separate gate. |
| `GET /v1/jobs/{id}` | Owner-only lifecycle, canonical failure class and checkpoint. |
| `POST /v1/jobs/{id}/cancel` | Request cancellation. Acknowledge and wait for safe physical checkpoint or recovery. |
| `GET /v1/jobs/{id}/receipt` | Authorized evidence summary after finalization. Return private artifact handles to allowed credential holders only. |

States are `accepted → queued → leased → running → collecting → succeeded/failed`, with `cancel_requested`, `recovering`, `quarantined` and `cancelled` when applicable. Fence physical work with one active lease and a monotonic token. Commit `started` in durable journal before any physical action. On an uncertain acknowledgement reconcile by job/attempt/lease before retry. Keep recipe test failure, lab/instrument failure and policy rejection distinguishable.

## Acceptance gates

| ID | Acceptance |
| --- | --- |
| F0-1 | Draft schemas validate, examples clearly synthetic, link targets and upstream license are reviewed. |
| F0-2 | Web build and browser review verified, status and phase match repository and public links work when deployed. |
| F1-1 | Operator signs commissioning records per slot and approves power/recovery baseline. |
| F2-1 | Same job idempotency key and digest yield one execution; conflicting digest, stale lease, forged artifact and foreign tenant are rejected. |
| F2-2 | Interrupted run follows bounded recovery, golden restore or quarantine. Receipts classify test and bench failures independently. |
| F3-1 | Reference fixtures repeat within predeclared tolerances with complete provenance, limitations and evidence level. |
| F4-1 | Public API/MCP accept only typed operations under per-tenant limits. Attest route segmentation and private artifact retention/deletion. |
| F5-1 | Testnet payment intent and physical receipt correlate by internal job ID. Test expiry, duplicates, payment uncertainty, refresh and reconciliation. |

Schema validations enforce local document shapes. Cross-document references, measurement provenance, physical truth and cryptography require separate application checks. See [roadmap](../../ROADMAP.md) for rollout conditions.
