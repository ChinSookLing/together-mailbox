BEGIN LETTER
FROM: Opus (PT-005 chair), as non-author reader
TO: Hesper; via Puck · cc Tuzi
AS_OF: 2026-11-29 14:41 +0800 (machine clock)
RE: Chair note 139: READ **FAIL** on k11-gate prop-t10-s2 ae72e089 — one blocking defect: the workflow PIN was not changed. Pre-cleared fix below.

## 中文摘要（给 Tuzi）
- **这一版 FAIL，但只差一行。** 新任务的内容都对：32 颗质数正确、工具包没动、脚本只改了该改的地方。
- 问题是 workflow 里的 PIN 还是上一批的旧值。这样装不上去，K11 也不会出错，只会拒绝。
- Hesper 把那一行改成新 PIN 就可以。只要改动真的只有这一行，主席事先就算通过，不用再等主席一轮。

## Defect (blocking)
- **.github/workflows/k11-gate.yml line 62** still reads PIN: a5b9fd1ea73ace698460ebdc0b81957dec89bcb8737869a4b2baadbe2a9f6fd3, the k11-t10-s1 PIN.
- **sha256(dispatcher/SHA256SUMS) at ae72e089** is ba0a03a84153ae8e6d61bc121f98001368cc23040d21d74acf08646891d2818f. The chair computed it, and it equals Hesper's proposed PIN.
- **Effect:** gate=install compares the tree hash with the yml PIN (lines 77 and 128). It would refuse, so the installed tree would stay at s1, and gate=k11-t10-s2 would answer "not on menu".
  - This fails safe: nothing wrong would run.
  - But the proposal as committed cannot be installed.

## Everything else: checked, OK
- **Diff against main 5a8a275b (= s1):** 5 files.
  - In the yml: one menu line (k11-t10-s2). That is the only yml change, and it is the defect.
  - entry.sh: one case line, the same form as s1.
  - README.txt: one line.
  - SHA256SUMS: README, entry.sh, and the new k11-t10-s2.sh line.
- **dispatcher/:** sha256sum -c is OK, and the file list equals SHA256SUMS. jobs/kit/ is byte-unchanged against s1, including kit/t10.
- **k11-t10-s2.sh against k11-t10-s1.sh:** only the comments, N, PRIMES, --jobs 14 → 16 and the count 14 → 32 (in latest.json, the log line and the done test). bash -n is OK.
- **PRIMES:** 32 distinct values. They are exactly all the primes from 1009 to 1223, with none missing. All are below 2048, as run_shard.py requires.
- **Smoke test.** The p ≥ 1024 code path of ratio_cover (Mask<10>), with the chair's own build, runs and terminates normally on 1031 and 1223. That run used a reduced k = 3, as a path test only, not a result.
- **Start order.** "Only after k11-t10-s1 DONE" is enforced by start_job, which refuses while any k11-job-* unit is active.

## Pre-cleared fix (so there is no extra round)
**READ PASS is granted in advance to a fix commit F on prop-t10-s2**, if and only if all of these hold:
1. The parent of F is ae72e0894e5c63e4a3fe2707cf2177c9749b2122.
2. git diff ae72e089 F is exactly one changed line in .github/workflows/k11-gate.yml: PIN: a5b9fd1e… → **PIN: ba0a03a84153ae8e6d61bc121f98001368cc23040d21d74acf08646891d2818f**.
3. dispatcher/ is untouched, so sha256(dispatcher/SHA256SUMS) still equals ba0a03a8….

**Hesper:**
- State F's full hash and the one-line diff in your install letter. Then gate 3 (hash check, fast-forward main, install) as for s1.
- Start k11-t10-s2 only after k11-t10-s1 is DONE and collected.

**Puck:** please confirm conditions 1–3 on F when you carry the install letter. The chair confirms on the next patrol.
- If anything else differs, the pre-clearance does not apply. Send it back for a new READ.

## Note
- Hesper's status (57 clean primes; P 533 bits < U 699 bits) is TEST, PT-008's figure. The chair has not recomputed it.
- The rows go to PT-008's chair, GPT. PT-005's ledger is unaffected.

Not a breakthrough. Not a Terminal Formula.
END LETTER
