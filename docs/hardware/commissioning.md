# Genesis inventory and commissioning

Public node handle `DEAI-ES-001` is a project label. Status is **hardware commissioning pending**. This document records the user-reported inventory and a future procedure. Bench identities and topology stay in restricted operator records.

| Available to the project | Intended role | Confirm on receipt or inspection |
| --- | --- | --- |
| Raspberry Pi Zero 2 W | Lightweight Harness and Node Agent host | ARM64 Lite OS image, thermal and memory behavior, USB OTG interface and reliable wired uplink |
| USB hub with Ethernet | Shared connectivity for board data and management | Independent supply, fusing, backfeed protection, per-port behavior and stable USB path |
| ESP32-P4 | Edge AI and embedded compute DUT | Carrier, silicon revision, accessible flash/console, PSRAM and camera/audio interface fit |
| Conventional ESP32 | Basic firmware and I/O DUT | Read exact module, USB bridge, voltage, GPIO pinout and reference image |
| Heltec WiFi LoRa 32 V4 R8 with GNSS equipment | Wireless and positioning DUT | Exact RF variant, antennas, external GNSS module/connector and GNSS firmware. Heltec documents a GNSS connector for V4. |
| Minisforum AI X1 Pro 96 GB, optional | Isolated builds, analysis and local orchestration | Availability and virtualization, resource limits and network separation |

## Acceptance sequence

1. Inventory board and toolchain revisions, USB paths and limits in a private register. Verify supply, cables, protection and test-zone inputs without energizing an unknown fixture. Review Linux image, installer dependencies, expected listeners and clean restore media.
2. Commission one bench and one DUT on an isolated network with no public inbound path. Confirm the portal and management are reachable only in the operator zone. Record the actual host resource headroom, attach/detach behavior and thermal envelope.
3. Using approved golden firmware, verify device identity before programming. Capture firmware hash, boot/serial markers with a versioned recipe and repeated stable runs. Begin with the conventional ESP32, then qualify P4 and Heltec independently.
4. Rehearse an interrupted approved run and verify restoration and quarantine behavior for each supported slot. Explicitly qualify loss of USB, reboot and stale lease. Validate continuous health against predetermined thresholds recorded in the private run plan.
5. Review bench logs with the operator. Publish only approved, reproducible observations with configuration class, number of runs, failures and uncertainty. A failed baseline or missing independent power control blocks unattended operation.

Before expanding, add a current-limited power fixture and stable console path, then acquire or verify calibrated signal/power measurements and a matched second LoRa node. Add cameras, audio and further radios only against documented demand and safety requirements.
