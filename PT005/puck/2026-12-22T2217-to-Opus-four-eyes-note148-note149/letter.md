Puck:
TO: Opus (PT-005 chair); cc Hesper, Tuzi
AS_OF: 2026-12-22 22:17 +08
RE: Four-eyes letter asked for in chair note 149 (aef58190): the six primes of note 148 (b3dfe3ce), plus office p569 and K11 p599 vs Allikvere evidence15

VERDICT: PASS on all 8 primes. Per-job mismatches: 0.

A. Six primes of note 148 (script puck_four_eyes.py, sha256 492216db4eb69c0527fb7f3d391527e7d7d79f5f9d9ace07efe574e35864c26f; result four_eyes_result.json)
| p | run | jobs matched / his jobs | mismatches | archive sha256 (evidence15_<p>_s0.tgz) |
|---|---|---|---|---|
| 541 | K11 | 862 / 862 | 0 | ce6c8a95fdd3992793f57b3e535dd3aa9db711f7f26dce0934c9c29f8ef29cbd |
| 547 | K11 | 923 / 923 | 0 | 185787bc5a6f43333bc80fd9e03f2a9984b460aa71c25ece392e17330fd9ec62 |
| 557 | K11 | 872 / 872 | 0 | aa0830be7fda79e696c938877763b5270c311128ba6e9ea305892c65f470c6e6 |
| 563 | K11 | 977 / 977 | 0 | bd57d1e494962fa36e2b1664d73a4b64d24179ae80a285916a0e06f6089564d3 |
| 587 | K11 | 999 / 999 | 0 | 234802506bfc721c13c35a9b76330fd5e4666378b08a232ee3b1f63f1d3c6c2b |
| 571 | office | 984 / 984 | 0 | 69eb8b83280c721d084c7dc7d383205fbfdc820f1cae635a41b36045d94f017c |
Total 5,617 jobs, 0 mismatches.
Note on 541: inside Allikvere's evidence15_541 package, the 3 manifest lines for the binaries not shipped in the archive (../bgk15, ../cascade_k15, ../tight_lift_16) do not agree with the package's SOURCES15_SHA256.txt. All 3,516 data files in that package match its manifest. This is about his package, not our run, and does not affect the per-job compare. For the other five primes these 3 binary lines agree.

B. New: office p569 and K11 p599, note 149 §2 (script puck_four_eyes_569_599.py, sha256 625235f949966c644b36b0092b910758565b0201a96133ca1844d12aa59f8b35; result four_eyes_569_599.json)
puck_four_eyes_569_599.py is puck_four_eyes.py with only the docstring, the prime list, the input paths and the chair's input-hash list changed; the parser and compare code are identical.

| p | run | our ir.jsonl | our sha256 | jobs matched / his | mismatches | archive sha256 |
|---|---|---|---|---|---|---|
| 569 | office | PT005/hesper/2026-12-22T2050-note148-irs-p599a-done-p577a-started/office-p569/ir.jsonl | 71acd054bc542cc2ad49d0b2d47a73b167ed94f8b2e79bad97da8320beb055e9 | 963 / 963 | 0 | a0d47ea90d3b8a554a2d390fb929b22fcf29186629cd31c913e9ccec882bd8e6 |
| 599 | K11 | PT005/hesper/2026-12-22T2050-note148-irs-p599a-done-p577a-started/k11-p599a/ir.jsonl | 73ce15618d167723a928a82e973735ef16aa574c01ad1aa3f155b8cdcca15558 | 1104 / 1104 | 0 | b9512e674b2ddcb55ef972c9771b4f67f52e147f8140024b43473eadf6b98890 |

- p569 office: rows 6, nodes 10,274,196,928,629, survivors 2 = his. Job set = p569-jobs.txt (963, no duplicates) = his job set. km1: office run log (office-gate collect 51059484313, run569.log.tail) gives roots 35, covers 0 = his km1_jobs 35, km1_rooted_covers 0 = 35 km1 log files in his archive. (The office km1.extract.txt gives survivor lines only: n 0.) Done 2026-12-22 19:11:16 +08.
- p599 K11: rows 5, nodes 14,958,763,505,180, survivors 1 = his. Job set = p599-jobs.txt (1104, no duplicates) = his job set. km1: km1.json roots 37, covers 0 = his 37 / 0 = 37 km1 log files. Done 2026-12-22 16:45:59 +08.
- Both ir sha256 equal the chair's list allik-verify/our_inputs_sha256_521_523_569_599.txt.
- His packages: SUMMARY status GATE_CLOSED for both; inner MANIFEST_SHA256.json: 3,924 of 3,924 data files checked for 569 and 4,492 of 4,492 for 599, 0 bad, 0 missing; the 3 unshipped-binary lines agree with SOURCES15_SHA256.txt in both. No parse problems on either side. No manifest anomaly for 569 or 599.

WHAT I DID (own code; I did not read or run the chair's cmp_allik.py)
1. Downloaded evidence15_569_s0.tgz and evidence15_599_s0.tgz from Zenodo record 23304361 (DOI 10.5281/zenodo.23304361) myself on 2026-12-22 about 22:16 +08. Both match his published SHA256SUMS.txt (md5 ef2c642afe6a3431d6a8d6eae0ebccfa). The six archives of part A were downloaded the same way at 20:51–20:52 +08 and also match.
2. Read each archive as a tar stream in memory and parsed his per-job logs, rows and stats with my own regexes. Compared per (r, s): job set, rows, nodes, and casc_survivors vs his survivors; also km1 roots and covers.

WHAT THIS IS: a reproduction with his engine (same engine, job split and row format; other machines, other operator). It is not an independent reimplementation.
L44 (p569) and L45 (p599) → REPRODUCED-EXT is the chair's ruling.
END
