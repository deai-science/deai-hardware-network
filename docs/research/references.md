# Research references and related work

Checked 2026-11-28. Prefer fixed revisions for experiments and record the reviewed version in every replication package.

| Source | Research relevance |
| --- | --- |
| [Embedded AI Harness v1.0.1](https://github.com/SensorsIot/Embedded-AI-Harness/releases/tag/v1.0.1) | Physical bench, automation and recovery baseline. |
| [Raspberry Pi Zero documentation](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/zero/zero-models.adoc) · [ESP32-P4 datasheet](https://documentation.espressif.com/esp32-p4_datasheet_en.html) · [Heltec documentation](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v4/) | Board constraints and assumptions to qualify. |
| [PlatformIO Remote](https://docs.platformio.org/en/latest/plus/pio-remote.html) | Existing collaboration, remote flashing, monitoring and test workflows. Compare account and execution models. |
| [LAVA](https://docs.lavasoftware.org/lava/) | Job definitions, dispatcher-based boot/testing, deployments and health checks for physical devices. Compare fixture and failure handling. |
| [Zephyr Twister documentation](https://docs.zephyrproject.org/latest/develop/twister/index.html) | Embedded test matrix and hardware mapping. Evaluate reuse for future standardized test recipes. |
| [IETF RATS architecture, RFC 9334](https://www.rfc-editor.org/rfc/rfc9334) | Evidence, appraisal and identity boundaries for later attestation experiments. |
| [Ethereum Foundation dAI team](https://ai.ethereum.foundation/) · [Ethereum Research forum](https://ethresear.ch/) | Ecosystem research context. Relevance denotes a citation. |
| [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) · [x402 v2 specification](https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md) · [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) | Protocol references and status captured in [integration notes](../ethereum/integration.md). |

Compare these systems on fault recovery, physical test exclusivity, measurement independence, reviewer access, artifact provenance and tenant restrictions. The working hypothesis is that a narrow agent-facing job interface and verifiable evidence can complement existing bench tools. A comparative claim on performance, cost or reproducibility needs measured data.
