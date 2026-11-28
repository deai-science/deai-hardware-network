# Proof of Physical Execution

Proof of Physical Execution (PoPE) is a provisional research term for evaluating evidence of a physical run. The research question is whether a verifier can establish a stated claim about a specific class of device, software and test under documented assumptions. Every claim must specify the observer, what it witnessed, the trust boundary, and the test's limits.

| Level | Claim supported under assumptions | Representative failure |
| --- | --- | --- |
| L0 · Self-reported | Firmware reported an output | A simulator, substituted device or malicious image can produce the same output. |
| L1 · Observed | A node observed a job lifecycle, programming and responses | A compromised operator or node can fabricate observations or misattribute a board. |
| L2 · Instrumented | An independently controlled instrument measured stated signals | Fixture substitution, spoofed stimuli and expired calibration can invalidate measurements. |
| L3 · Redundant | Independent operators repeated a recipe and agreed within a declared tolerance | Operators may collude, share a biased fixture or expose proprietary inputs. Site independence must be argued. |
| L4 · Advanced attestation | Specific statements may be bound to a chain of hardware trust and a fresh challenge | Attestation can miss physical surroundings, instrument truth, runtime substitution and side channels. Requires independent review and audit. |

Use a fresh verifier-bound challenge for replay experiments, compare independent measurement clocks, register keys separately from slot aliases, and record instrument calibration and the applicable procedure. Evaluate false accept/reject scenarios, hardware substitution, compromised nodes, fabricated logs, clock manipulation, stale evidence, held-back failures and incentive-driven collusion. Run blind reference jobs and publish method, tolerances, sample criteria and uncertainty when artifacts can be shared. Think separately about confidentiality: source, model weights, signals or exact location may need to remain private while a reviewer sees a narrow claim.

## Physical Execution Receipt draft

The [schema](../../schemas/evidence.schema.json) models receipt/job/capability/attempt linkage, assertion level, a challenge, status, pinned firmware and recipe hashes, node and device aliases, observation time window, measurements (for higher levels) and typed artifact digests. Its [fixture](../../examples/execution-receipt.example.json) is synthetic. Digests are illustrative. The draft format represents shapes and minimum evidence fields. Cryptographic encoding, signatures and key policy are future work.

Verify the receipt against the independently obtained job, lease, expected digest and recipe revision. Check challenge uniqueness/freshness and enforce precise time order. Require calibration and independent custody at L2, operator diversity and comparison method at L3, and explicitly scoped challenge/attestation policy at L4. Store raw evidence privately. Do not release low-entropy or sensitive digests that could be guessed from public commitments. A signature authenticates a statement and binds bytes; a chain anchor can support integrity and ordering. A trusted physical observation needs its own evidence and independently assessed assumptions. Payment status and evidence level are separate.

See [trust boundaries](../security/threat-model.md) and [references](references.md) for work to compare with existing HIL and attestation systems.
