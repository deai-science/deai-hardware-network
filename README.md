# deAI Hardware Network

**The physical execution layer for AI agents.**

Real hardware. Programmable access. Verifiable results. Onchain payments.

> **Early-stage research and development — Hardware commissioning pending.** This is the project's Phase 0 foundation. The lab is awaiting commissioning. There are no validated physical runs, official benchmarks, external nodes, paying customers, demonstrated revenue, or deployed Ethereum integrations. The service catalog is a research plan.

An agent can change firmware or reason about a circuit in simulation. A physical bench adds observations of boot behavior, real signals, timing, radio and recovery. deAI Labs is defining a way for developers and agents to request bounded tests on real embedded devices and inspect the evidence. DeAI supplies the agents, DePIN is the long-term model for independently operated labs, and Ethereum provides potential identity and payment rails. DeFi is a later research subject for productive infrastructure. The program starts with one laboratory and has no planned early token, chain or DAO.

```mermaid
flowchart LR
    A[Developer or agent] --> B[Scoped REST and MCP]
    B --> C[Policy, orchestration and exclusive lease]
    C --> D[Private Node Agent]
    D --> E[Harness adapter and physical lab]
    E --> F[Observations and instruments]
    F --> G[Private results and evidence receipt]
    C -. future reconciliation .-> H[Ethereum commerce]
```

### Genesis lab

Available inventory includes a Raspberry Pi Zero 2 W, a USB hub with Ethernet, an ESP32-P4, a conventional ESP32 and a Heltec WiFi LoRa 32 V4 R8 with GNSS equipment reported by the project. The exact module, antenna and board revision will be recorded while commissioning. A Minisforum AI X1 Pro with 96 GB RAM is optional for isolated compilation and local orchestration. [Inventory and commissioning](docs/hardware/commissioning.md).

The proposed service profiles are **Edge AI** (ESP32-P4 compute, memory and inference), **Embedded Systems & IoT** (ESP32 regression, GPIO, serial and network protocols), and **Wireless & GNSS** (Heltec commissioning, positioning and LoRa under controlled conditions). Each capability needs a fixture, reference workload and validation protocol before publication as available. [Service catalog](docs/hardware/capabilities.md).

### Engineering and research

- [System architecture](docs/architecture/system.md), [node and fixture design](docs/hardware/node-and-fixture.md), and [Embedded AI Harness review](docs/architecture/upstream-harness.md). Harness is the upstream project by Andreas Spiess and contributors. deAI plans to use a private adapter around its interfaces.
- [Proof of Physical Execution](docs/research/physical-execution.md) studies how observations, measurements and independent reproduction affect confidence. A signature authenticates a declaration. A chain commitment helps check its integrity and timing. Physical truth still depends on the observer, instrument and procedure.
- [Ethereum integration](docs/ethereum/integration.md) evaluates ERC-8004 for identity and feedback, x402 for payments, facilitator-dependent Bazaar discovery, Base Sepolia for experiments, and Base/USDC as candidates for later settlement.
- [Threat model](docs/security/threat-model.md), [security policy](SECURITY.md) and [API and acceptance specifications](docs/specifications/initial-api.md). Harness stays on a private bench network. Public interfaces would expose approved jobs and results under independently enforced permissions.
- [Roadmap and decision gates](ROADMAP.md), [development backlog](docs/backlog.md), [research references](docs/research/references.md) and [architecture decisions](docs/decisions/adr-0001-foundation.md).

### Collaborate

Start with [Contributing](CONTRIBUTING.md) and the [issue tracker](https://github.com/deai-science/deai-hardware-network/issues). The project welcomes embedded, TinyML, Ethereum, DePIN and open-hardware contributors. Use the `examples/` fixtures and [local validation](CONTRIBUTING.md#local-validation) without a device. See the [project page in English](https://deai.science/projects/hardware-network/) or [in Spanish](https://deai.science/es/projects/hardware-network/).

Original project material is released under the [MIT License](LICENSE). See [NOTICE](NOTICE) for upstream attribution.
