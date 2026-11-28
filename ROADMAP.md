# Roadmap

**Current phase: 0 · Project Foundation.** Movement between phases depends on evidence and operator review. Parallel preparation is possible. Each gate is a GO only once its dependency and evidence are reviewed. A NO-GO keeps the affected surface disabled.

| Phase | Depends on | Deliverable | GO evidence and blocking condition |
| --- | --- | --- | --- |
| 0 · Project Foundation | Reviewed upstream and owner | Public repository, core architecture, threat model, draft contracts, backlog and website | A verified public repo and web integration, passing checks, documented gaps. Incomplete remote verification keeps the phase open. |
| 1 · Hardware Commissioning | Bench components, isolated LAN and operator | Configured Pi, stable slots, approved reference firmware, serial and recovery records | Repeat the baseline and recover from a controlled interruption on the isolated bench. Unexpected USB, power, RF or identity stops acceptance. |
| 2 · Node Agent | 1 for real runs | Harness adapter, inventory, heartbeat, bounded jobs and receipts | Simulated and physical end-to-end jobs, lease fencing after restart, bounded recovery and quarantine drill. No duplicate physical side effects on retry. |
| 3 · Physical Benchmarks | 1–2, reference fixtures and permitted radio environment | Firmware, P4, IoT, GNSS and independent measurement experiments | Versioned reference workloads, documented uncertainty, reproducibility and raw evidence under operator review. Unvalidated profiles stay planned. |
| 4 · Remote Hardware Services | 2–3 and security review | Scoped REST, reservations, private storage, SDK/MCP, CI example and operator dashboard | Cross-tenant, egress, recovery and MCP policy checks pass. No public Harness reachability. |
| 5 · Ethereum Testnet Integration | 4 and payment threat review | Base Sepolia pilot spanning identity, discovery, x402, reconciliation and a real hardware job | Test-only payments with duplicate request, expiry, partial failure and reorganization checks, and a linked physical receipt. |
| 6 · Private Alpha | 4–5 and support owner | Selected users and CI workflows, demand and failure reports | Agreed objectives met in an invitation-only cohort with approved isolation and retention. |
| 7 · Commercial Beta | 6 and legal, fiscal and security reviews | Limited real payments, billing, quotas, privacy, support and refund terms | Reviewed terms and funds controls, documented refund drills and reliable service recovery. |
| 8 · Official Mainnet Launch | 7 and commercial acceptance | Validated catalog, published identity, documentation and measured operating objectives | Publish measurement windows and incident contacts. Require operational owner and production evidence. |
| 9 · Distributed DePIN Network | Real independent operator and proven repeatability | Node installer, enrollment, QA, allocation, operator compensation and cross-checks | Two independent operators can repeat one capability with auditable disagreements and safe isolation. |
| 10 · Advanced Research and DeFi | 9 plus research, legal and security review | Advanced attestation, escrow and productive infrastructure financing studies | Pilot only with testable trust assumptions, audited controls, approved economics and operator governance. |

The [backlog](docs/backlog.md) prioritizes offline contracts, baseline design and negative tests while the bench is incomplete.
