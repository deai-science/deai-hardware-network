# System architecture

| Layer | Responsibility | Trust boundary |
| --- | --- | --- |
| Physical infrastructure | Genesis Pi, wired hub, DUTs, future fixtures, instrument and independent power | Keep DUT traffic and instrumentation separate from customer and personal networks. |
| Node Agent | Identify node and slot, report capability versions and heartbeats, execute leases, record evidence and recover | Node initiates a private mutually authenticated connection. Private adapter is the only component that can reach Harness. |
| Orchestration | AuthZ, admission, artifact verification, lease fencing, bounded compilation, lifecycle and redelivery | Validate ownership and capability at every action. Compile off-bench. Keep artifacts tenant-scoped. |
| Agent access | Scoped REST and MCP, later SDK, CI integrations, discovery, quotes and results | Public surface exposes versioned capability IDs and typed requests. No arbitrary commands, hosts, ports or tools. |
| Ethereum commerce | Identity, x402 verification and settlement, receipts and reconciliation | Payment identity has separate authority and lifecycle. No payment may authorize a physical action on its own. |
| Physical evidence | Hash and classify artifacts, record observation provenance and sign statements when specified | Treat firmware, logs and metadata as untrusted input. Keep signing keys outside the DUT and build worker. |
| Distributed DePIN | Enroll operators, qualify nodes, allocate work and cross-check claims | Independent administrative, measurement and economic domains are required before claims of decentralization. |

Draft interfaces are defined in [API and acceptance](../specifications/initial-api.md). Use a durable database transaction for the reservation and initial state transition. Combine a per-slot fencing epoch with a persistent node journal. A stale controller cannot resume a physical action after an expired lease. Timeouts during flash or physical activity yield an unknown state requiring observation or quarantine. Release a slot only after fixture cleanup and golden-image health checks. Preserve distinct integrity, outcome and recovery states.

Keep compilation, customer identity, evidence, payment and device administration separate. Evaluate Python for the bench, TypeScript for clients, and a PostgreSQL implementation for transactional leasing. A managed PostgreSQL service is an option only after tenant isolation, data residency, backups and failure behavior are verified. Short-lived build workers receive a pinned toolchain and dependencies, sandbox quotas, no lab routes and no secrets. Use private object storage with service-verified digests and tenant-scoped download authorization. No live infrastructure is implemented in Phase 0.

## Distributed expansion

Enroll an operator with a verified identity and a node key distinct from wallet identity. Require a device manifest, documented calibration, standardized reference recipe and commissioning repeat. Assign by capability version, jurisdiction, supported load and reliability. Compare redundant runs using recipe-specific tolerances and blind replay challenges where appropriate. Publish aggregate quality only after defining sample size, dispute paths and privacy controls. Start with manual QA and operator compensation based on accepted runs and agreed liability. Study reputation, fees, appeals, governance and DeFi financing only after measuring the economics and independence of operators.
