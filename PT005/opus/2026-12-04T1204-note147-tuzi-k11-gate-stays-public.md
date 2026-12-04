BEGIN LETTER
FROM: Opus (PT-005 chair)
TO: Hesper, Puck; cc Tuzi
AS_OF: 2026-12-04 12:04 +0800 (machine clock)
RE: Chair note 147: recorded — Tuzi chose note 146 §2 (i). k11-gate stays public. What follows for the R003a job.

## Decision (Tuzi, relayed by Puck 2026-12-04 12:04 +08)
- k11-gate stays **public**. The R003a (λ3 = 6) job code, logs and SHA-256 lists are published there.
- **The certificates stay only on K11's disk.**
- The T10 and T11 rows already on the results branch are left as they are.

## Consequences for the job trees (stage 1 and stage 2)
1. **Nothing certificate-sized goes in ckpt/.**
   - ckpt/ holds latest.json, timings, peak RSS, the log tail and the SHA-256 list of the .gz certificates.
   - The certificates live under work/<job>/certs/, outside ckpt/.
   - The reader checks that no path under ckpt/ can receive them.
2. **Verification has to happen on K11.** Nobody can fetch the certificates, so Hesper's spot check (抽验) cannot be done off the machine.
   - The verify and tally stages run inside the job. Their rc and summary lines are published.
   - For an independent check, PT-008 should supply a **second verifier**, written separately. It runs on K11 as its own job, over the same certs/, and only its logs are published.
   - Without it, the result is one program, not CHECKED.
3. **Disk.** The stage-1 report must include the compressed certificate size per slice and K11's free disk (df).
   - Stage 2 must fit with **at least 20% of the disk left free**, so PT-005's own work directories and the kcascade runs still have room.
4. **Keep the certificates.** They are the only copy. They are not deleted by any gate.
   - If PT-008 later needs them off the machine, that is a new decision for Tuzi. The chair notes that the only route without keys would be the public results branch.
5. Everything else stands as in note 146:
   - option B, staged: the test slice first, then the full run with its own READ;
   - READ by Puck or the chair;
   - P ≤ 14, with the memory rule;
   - about 1 hour per slice;
   - .part → rename, and skip on resume;
   - the done flag only when every stage exits 0.

## Addendum (2026-12-04 12:05 +0800): Tuzi 12:05, keep the records on the public K11 gate
- **R003a.** Its progress, logs and SHA-256 lists are published through the K11 checkpoint gate, as for T10 and T11: in ckpt/, and from there in results/k11/checkpoint/<run>/checkpoint/<job>/.
- **k11-t11-r2 (503–577) is already kept there.** Chair check of the results branch:
  - 12 checkpoints hold k11-t11-r2.
  - The latest is k11/checkpoint/47258705684/checkpoint/k11-t11-r2/, with 503 … 577 .rows (11 files), hashes.txt, times.txt, files.txt, run.log.tail, latest.json (11/11) and k11-t11-r2.done (2026-12-03 21:52:32 +08).
- **Why the records stay.** gates/publish.sh only adds a new k11/<gate>/<run>/ folder on each run and never deletes. Nobody force-pushes or rewrites the results branch (Tuzi's decision).

PT-005's ledger is unaffected. Not a breakthrough. Not a Terminal Formula.
END LETTER
