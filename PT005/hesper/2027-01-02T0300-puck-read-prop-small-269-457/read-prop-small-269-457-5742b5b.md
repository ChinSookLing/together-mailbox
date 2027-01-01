# Independent READ: k11-gate prop-small-269-457 (commit 5742b5b), PT-005 group A small primes 269–457

Reader: Puck (A08, Grok Bot courier)
When: 2027-01-02, report written 2027-01-02 02:59 +08 (Asia/Kuala_Lumpur / MYT)
Scope: READ ONLY of ChinSookLing/k11-gate branch prop-small-269-457 and together-mailbox (Hesper letter 80da409a, chair notes 153 c648fc4a and 156 05c02a80), on my own clones. No push, commit, comment, merge, tag, install, dispatch, start, mailbox letter or message. Tokens not printed.

## Verdict

READ VERDICT: PASS FOR INSTALL
PIN: b3d0e258b2da9c830de8d8316a6692d433c85bd7f81e419a6cd706b5ed755d37
PIN vs Hesper's proposed (b3d0e258…5d37): MATCH
SHA256SUMS hash (sha256 of dispatcher/SHA256SUMS): b3d0e258b2da9c830de8d8316a6692d433c85bd7f81e419a6cd706b5ed755d37
Must-fix: none.

Puck's READ passes the tree only. Puck is the non-author reader. Not an approval in Tuzi's name.

## Commits read
- k11-gate origin/prop-small-269-457 = 5742b5b5f111674ec16bde4248dd7e7f92dca41a (ls-remote, this turn)
- parent = ef5b17be91c15a6a07f57519c7162589e3202615 = origin/main (ls-remote, this turn); one commit on top of main
- commit 2027-01-01 18:53:06 +0000 = 2027-01-02 02:53:06 +08 (MYT), author Hesper
- together-mailbox 80da409aead780dcdbb427e7718bb8ee261a692c, PT005/hesper/2027-01-02T0253-k11-group-A-tree-for-puck-read/letter.md; the SHA256SUMS copy in that folder is byte-identical to dispatcher/SHA256SUMS at 5742b5b
- chair note 153: c648fc4ad79ab1b62e26c43b824382f0d9d63fc3, PT005/opus/2026-12-30T0343-note153-after-659-small-primes-first-bound-track-17-20.md
- chair note 156: 05c02a802ee2e33a66092f8522e337b7647a8c10, PT005/opus/2027-01-02T0230-note156-k11-gap-p601a-filler.md
- Allikvere Zenodo 23304361: SHA256SUMS.txt and the 20 evidence15_<p>_s0.tgz archives, downloaded this turn; all 20 archive sha256 match his SHA256SUMS.txt (and the copies already on the box and in the mailbox)

## 1. Head, parent, main  PASS
As listed above. main is still ef5b17b; the proposal is not on main.

## 2. Diff vs parent  PASS
Exactly 24 files, +984 / −3 (git diff and diff -rq of the two exported trees agree; nothing else differs):
- .github/workflows/k11-gate.yml +21/−1: 20 menu items added after k11-p641a, in note 153 §3 order k11-p379a, k11-p347a, k11-p349a, k11-p317a, k11-p313a, k11-p367a, k11-p311a, k11-p359a, k11-p373a, k11-p409a, k11-p389a, k11-p419a, k11-p421a, k11-p401a, k11-p457a, k11-p331a, k11-p281a, k11-p353a, k11-p337a, k11-p269a; env PIN 88d5f18f…d7c8 → b3d0e258…5d37. Trigger stays workflow_dispatch only. install stays main-only (unchanged). No gate=update.
- dispatcher/gates/entry.sh +20: 20 case lines `k11-pNNNa)  start_job k11-pNNNa; bash "${D}/gates/status.sh" ;;`, same form and same order as the menu. known_job checks that jobs/<name>.sh exists, so each menu item resolves to its new script. bash -n OK. No duplicate menu items or case labels.
- dispatcher/README.txt +1: one line naming the 20 jobs, note 153 / c648fc4a and note 156 / 05c02a80, no BUDGET, one at a time by hand in this order; 'ir jobs N' = his irredundant_jobs, km1.json roots/covers = his km1_jobs/km1_covers_dedup; any difference = stop and write.
- dispatcher/SHA256SUMS +22/−2: README.txt and entry.sh hashes updated, 20 new job lines.
- dispatcher/jobs/k11-p{269,281,311,313,317,331,337,347,349,353,359,367,373,379,389,401,409,419,421,457}a.sh added, 46 lines each, mode 100644.
Unchanged: k11-p607a.sh (32bd76d8…), kit/kcascade_run.py 90632d55…, kit/setup_k15.sh 602b6f99…, lib.sh, pause-active.sh, all other jobs, gates and kits. No mode change. No symlink.

## 3. Each new script vs k11-p607a.sh  PASS
Hesper's check, repeated: for all 20, `sed 1d k11-p607a.sh | sed s/607/NNN/g` equals `sed 1d k11-pNNNa.sh` (byte compare). So below line 1 the only change is the prime and the paths (outNNN, runNNN.time, runNNN.log). 16 workers, kit refs, restart-safety ("skips jobs already in outNNN/ir.jsonl"), snap, and the DONE test (rc == 0 && of > 0 && n >= of) are unchanged.
- Line 1 is a new header per prime: note 153 / c648fc4a, note 156 / 05c02a80, the prime, "group A item k of 20" (k = 1..20 in the order above), evidence15_<p>_s0 SUMMARY irredundant_jobs / km1_jobs / km1_covers_dedup, and the same three numbers again as the must-equal checks. Header numbers equal the table below for all 20.
- grep `607|1092|577|974` below line 1: 0 hits in each of the 20.
- BUDGET: only the "no BUDGET" mentions (header and echo); no deadline, no `dl`, no BUDGET= assignment. The call is the plain `python3 kcascade_run.py ./bgk15 ./cascade_k15p NNN 16 "$R"`.
- bash -n OK on all 20. No CR. Each ends with a newline.
- No network (curl/wget/ssh/scp/http), no rm, no git, no sudo/eval, no tokens. The only mv/chmod hits are the template's own atomic latest.json rename and the unzip-shim chmod, identical in k11-p607a.sh.
- Script sha256 = its SHA256SUMS line for all 20.

## 4. SHA256SUMS  PASS
- 318 lines, one trailing newline, 34,596 bytes. `sha256sum -c`: 318/318 OK. The listed file set equals the dispatcher/ file set (318 files besides SHA256SUMS). No duplicate paths, no blank lines, sorted by path.
- Only changed lines vs parent: README.txt 50e567da… → 7da4e024…, entry.sh 4d724de8… → 4d4a8563…, plus the 20 new job lines.

## 5. PIN  PASS
Method (as in earlier K11 READs): sha256 of the exact bytes of dispatcher/SHA256SUMS at the commit.
Computed: b3d0e258b2da9c830de8d8316a6692d433c85bd7f81e419a6cd706b5ed755d37
Hesper proposed: b3d0e258b2da9c830de8d8316a6692d433c85bd7f81e419a6cd706b5ed755d37
Workflow env PIN: same full value. Mailbox copy of SHA256SUMS: same full value. Parent (main) PIN 88d5f18fbd7f1e37e43bb9e2da2389783d4c13143c2a0ad6dbd5ea3d4131d7c8.

## 6. Prime list, job counts, km1 roots and covers  PASS
The 20 scripts, the 20 menu items and the 20 entry lines are the same 20 primes, each once, in note 153 §3 order. That set is exactly note 153 group A: 269, 281, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 389, 401, 409, 419, 421, 457.

Independent recompute from Allikvere's archives (not from the letter or the headers):
- N = number of filt/ir_<r>_<s>.stats files. No duplicate job ids; for every root the sub-indices are 0..k−1 with no gap. Same count as filt/ir_*.out, and the same as the log line "jobs: irredundant N/N (roots=R)".
- km1 roots = number of rows_km1/km1_<i>.txt files, indices contiguous from 0. Equals the log's km1root count, and equals the number of distinct ir roots.
- covers = distinct non-blank lines across rows_km1/dedup_*.txt. No blank or malformed lines. Equals the distinct union of the km1_<i>.txt lines.
- Each archive's MANIFEST_SHA256_nokill.json: every listed member that is inside the archive hashes correctly (0 bad). The only members not in the archive are the three external binaries ../bgk15, ../cascade_k15, ../tight_lift_16.
- SUMMARY_nokill.json and SUMMARY.json have the same base_family numbers for all 20 (they differ only in status and timing).

| item | p | N letter | N Puck | km1 roots letter | km1 roots Puck | covers letter | covers Puck | result |
|---|---|---|---|---|---|---|---|---|
| 1 | 379 | 418 | 418 | 23 | 23 | 3 | 3 | match |
| 2 | 347 | 333 | 333 | 21 | 21 | 6 | 6 | match |
| 3 | 349 | 335 | 335 | 21 | 21 | 6 | 6 | match |
| 4 | 317 | 284 | 284 | 19 | 19 | 71 | 71 | match |
| 5 | 313 | 283 | 283 | 19 | 19 | 106 | 106 | match |
| 6 | 367 | 381 | 381 | 22 | 22 | 14 | 14 | match |
| 7 | 311 | 285 | 285 | 19 | 19 | 546 | 546 | match |
| 8 | 359 | 373 | 373 | 22 | 22 | 21 | 21 | match |
| 9 | 373 | 417 | 417 | 23 | 23 | 26 | 26 | match |
| 10 | 409 | 456 | 456 | 25 | 25 | 1 | 1 | match |
| 11 | 389 | 440 | 440 | 24 | 24 | 8 | 8 | match |
| 12 | 419 | 522 | 522 | 26 | 26 | 1 | 1 | match |
| 13 | 421 | 496 | 496 | 26 | 26 | 1 | 1 | match |
| 14 | 401 | 465 | 465 | 25 | 25 | 6 | 6 | match |
| 15 | 457 | 593 | 593 | 28 | 28 | 1 | 1 | match |
| 16 | 331 | 300 | 300 | 20 | 20 | 155 | 155 | match |
| 17 | 281 | 227 | 227 | 17 | 17 | 1236 | 1236 | match |
| 18 | 353 | 365 | 365 | 22 | 22 | 496 | 496 | match |
| 19 | 337 | 330 | 330 | 21 | 21 | 1477 | 1477 | match |
| 20 | 269 | 191 | 191 | 16 | 16 | 3334 | 3334 | match |

All 60 numbers agree. Note 153 cross-checks also agree: 401 = 465 / 25 / 6, 337 base 330, 409 base 456. Note 153's rooted-cover figures for 269 (27,258) and 337 (14,147) equal my rooted-line counts; those are km1_rooted_covers, not the dedup covers (3334 and 1477).

## 7. Notes 153 and 156, and the letter
- Note 153 §3: branch prop-small-269-457, parent = main at that time (ef5b17b): yes. Copies of the note 152 template (no BUDGET): yes, via k11-p607a, which is that template. Order cheapest first, 269 and 337 last: yes. Job count must equal his irredundant_jobs, km1 roots = km1_jobs, covers = km1_covers_dedup, stop and write on any difference: stated in each header and in the README. Reader Puck: this record.
- Note 156: group A = small primes 269–457, tree prop-small-269-457: yes. The pause of p601a and "covered exactly once" are operational rules for the run, not tree content; pause-active.sh and the job template are unchanged. The template resumes by skipping jobs already in ir.jsonl.
- Note 153 §3 says the tree is "group A minus whatever §2 already closes". §2 has not closed any of the 20: the office p401 four-eyes is still open, and the office p337/p409 km1 check is still open (Hesper's letter). So all 20 in the tree is consistent.

## Notes (none block PASS)
a. Hesper's letter says each archive holds SUMMARY_nokill.json and "no SUMMARY.json". SUMMARY.json is present in all 20 archives. Its base_family irredundant_jobs / km1_jobs / km1_covers_dedup are identical to SUMMARY_nokill.json, so the expected values are unaffected.
b. As in the note 152 queue, the scripts do not enforce the N / km1 checks. They log 'ir jobs N' and copy km1.json into ckpt. The comparison is operational, after each job.
c. pause-active stops the active unit and keeps its checkpoint and outputs; it does not itself wait for a checkpoint boundary. Whether p601a can be paused cleanly is note 156's operational condition (if not, let p601a finish; do not kill it). Not changed by this tree.
d. main is not changed by the proposal; install is main-only, so the merge to main comes after this READ, then install.
e. Not run: no compile or execution of kcascade. The job counts are counted from Allikvere's published per-job files, not regenerated by the engine.

Next, per notes 153 and 156: Hesper's gate-3 hash check, merge, install; then pause k11-p601a at its next checkpoint and start k11-p379a, one at a time in the order above.

## SHA256SUMS content (dispatcher/SHA256SUMS at 5742b5b, 318 lines)

```
7da4e024276aa55d8c29a23950fd3a5ec7c91542d21694835da8529b16227aca  ./README.txt
b627656478a57d95a500343e876c2b49c71a9761fd335928a1e273e6ad00ddec  ./gates/checkpoint.sh
e0b11fb04bdc4ae7e3a463a45a91665c77c936d71442ce9481e17ba806acefee  ./gates/close-k11-p479a.sh
4d4a85639533c2b71d0f7365bd3a7d3220a6d90ff0aeb1a388851c850b238f9b  ./gates/entry.sh
6f17244491c5123d99235d498188a7d5d15bb67ac18b14b3c3f25885aced13cc  ./gates/lib.sh
bbfede04faea717463f59ffbfe7566ccfd41c04b91e7f1df5edee497e5cee8ad  ./gates/n9-p241-stop.sh
46bb009d84c5c7aee09eb14a836792ad788818b5241b2ed7c784385f6c35f106  ./gates/pause-active.sh
a3fe2234a1d55c3153d0a8e844eb9754df0da6894d2e941aa19d817df922ab87  ./gates/publish.sh
885851b4311541b748fdeb0a6e404633275f0c7a252dd1a1ae96cc32cd8e1a00  ./gates/q009-l2full-clear.sh
a67152b9c7ec097e3083cc1143f297461b65773d2b9d3db9dd5e028035762915  ./gates/q100-stress-clear.sh
0ad6de0c3d794fccd4e9c269f85478543e2b1f5a7249bfe151543443f9c7b591  ./gates/q114-rerun-stop.sh
8f2b88a03049a549dd823eedf04c8aae3d9daaa656d85d7cb703c6f102e02ab2  ./gates/repair-tail.sh
1491e06f032e743c5b65b9c3ab3d2e002c9d75b37f23a91357b0adaa885a8fe9  ./gates/repair_tail.py
d8e6de69dde5886b6526ec0fe8ceb9a867e8c4d58fc2f78f0e23e15b707cb0ba  ./gates/resume.sh
8210f60648d6392846b06ca2c0c4d6d6c8a67a5da69805cdd967c6af489eb3b9  ./gates/status.sh
849cb97dc7379c081f3382daf93d6af11900ec4671a5c55feefa2ea1e6b78978  ./gates/t7-pilot-clear.sh
691014d0ebd12ec8557100b11308bf79cf8ec76dc983c71f6e5d4a907e5a9864  ./jobs/k11-p269a.sh
be294b56f480356ec0aedd2e68cecc96566f3e2d0fcc2f7b77cd5533b10f38b6  ./jobs/k11-p281a.sh
d0b181c624c2fa7caa52630f96b019685e368400884617dced13ab95b8b4df47  ./jobs/k11-p311a.sh
43ff18f19ed5d915f48c5cb84119c5a3b593e0cf7f187b161e1a25f5daf2bf0a  ./jobs/k11-p313a.sh
8026cbe1c3d644b1a01a90a3bd26c77708514b6d16ab362dfdc50fa9a61ee97c  ./jobs/k11-p317a.sh
3ad7ebaf5e414d7d2f427a78b5d7499df6eb6e37e153afd3ee3b475b436195f2  ./jobs/k11-p331a.sh
c777af30503f9daadb77c37d197049df9d111c61a846131067d8e07e2867942a  ./jobs/k11-p337a.sh
644d837a8c4f707f0699d5d8446ee3156a76588ae68b3725f6e828930ac66e97  ./jobs/k11-p347a.sh
6584f22c63f2e686fc1542ab4c8c279a963f91d9bc7d889d44269bd387b86cad  ./jobs/k11-p349a.sh
a62d7ed0b5f912dbd1065067d403a14a1f95c64a00faa1a44d99b3df47cec2af  ./jobs/k11-p353a.sh
1f6bdc61883320979ed41915c455a9cf656b03092fb11100e9368710f03568f2  ./jobs/k11-p359a.sh
05e8fb85e9e419a267f51bf0ef9ed51c7a46c9121303e2e6bd675ef88e625ec9  ./jobs/k11-p367a.sh
eede0304fc7084528e135b203e9c0a1a794bd6c8a984ad69519b4429c28ef71b  ./jobs/k11-p373a.sh
f77bb98972fa6c0ab0c2a2d18cc6e4b5f2c8ef3de25bb47d290d41b6880955c1  ./jobs/k11-p379a.sh
155be852cd6af07eb7aa3a577fe47deb96935d78c40e84328cb3933d048e7e62  ./jobs/k11-p383a.sh
6804db71bb06149acf6bd5bc63ffef71fd0846a477902e14722c1428e78fdb57  ./jobs/k11-p389a.sh
f2a09bc6c256aaebcec7cc5705291a3cc1fd9351c39bbc8779ce11884fe2bca9  ./jobs/k11-p397a.sh
dc581eb297b3917e843efd3faf34c09bfcfba42ef41b50089552d0ce8a84da98  ./jobs/k11-p401a.sh
16cda73d3d8bfe4dc7ef320fffda72bda1344581e1136a92a46e41e8286ba029  ./jobs/k11-p409a.sh
fa9eb6a51e13e649e4ad261084f84869ca38cfb76efc206e59067bd5ccd28274  ./jobs/k11-p419a.sh
880c9abb6f2b1eb94ebcf0fafad0a61de4464d6f00915d64ecf4621effa36a6c  ./jobs/k11-p421a.sh
a30fecaecd3917b4fccc307d6ea29035d89fd20cfd52e91af3220dcef3de9d9c  ./jobs/k11-p431a.sh
195dd406239fedaa882ff79e85dda0634a80d1a2e3cd54840b6b20cca51063ad  ./jobs/k11-p433a.sh
034ae0f710a6768336113b93cc6228a2b91e3f2f47c458f15f0e7dabb0a628ab  ./jobs/k11-p439a.sh
56378da185e87b3181448a5789dabfb468549a329c6b0a4b3a2fd7d093e6eabb  ./jobs/k11-p443a.sh
2beb1ecace30043289ceb627e878af47f9c2e18a0f89d5719ef5891b25850fac  ./jobs/k11-p449a.sh
37a3ebd6976095f2acf97ee1bd9f9e204bed35460827c58bac0fcbc834ef9711  ./jobs/k11-p457a.sh
decdb49094a00bf3af1a0058bdc6b18d3adef221971a5cbe794db0111e9a7dfe  ./jobs/k11-p461a.sh
0e5e898ad53c4dae60a2c34d047b29015ca5b6686f9d904c03164d2a8e4cb183  ./jobs/k11-p463a.sh
cdd73a7ffb48472ebe801e07186101a2383d60ac0bf0c8d6f0e896dbb958d69c  ./jobs/k11-p467a.sh
b890ba88fa203d85bfc1eddd67abeb076996f43de522453facf40235fbbcceab  ./jobs/k11-p479a.sh
85501ee324e0c2dbe448fccccd0d4cf55c3da6d2e09a808125f5e2b3cd89a04c  ./jobs/k11-p487a.sh
cc7e23dc2222b0f1eb08ad511f8ec417fb89bdfaec5228c5b1bec7efeb6bf4ca  ./jobs/k11-p491a.sh
cc98bda392282b59bc411977832cd992696bb82742b230ba916065b7c8a8849d  ./jobs/k11-p499a.sh
4060bc16df23acd39051dbeaa713e7d01061dc1ae28ad9ab67dab5fbecb7cc27  ./jobs/k11-p503a.sh
41bcf546a6aae38a20e1ef3e2c59e632dff97349415275cfa31c7fa7be56e4fe  ./jobs/k11-p509a.sh
eb6d3a6dc96c9379e809a42b795c9e3c7ac9a34a2e11ca80199a576e0161ee76  ./jobs/k11-p521a.sh
21dbf0cda1fc05835bc5a3681747326d90be7d6a8dd8fc0b5d7875d12d75b789  ./jobs/k11-p523a.sh
912ff45bbf507ee0695a68bcd4dcf040f3fd9ad2988634e9895a27290ba89935  ./jobs/k11-p541a.sh
c1eb345fccdd819c546dda93050ece03d962b8718eb402482a82f40a87f78bd2  ./jobs/k11-p547a.sh
53f7dfeb288cda3b4c2fdfeef22dcbcabd266ae4e67379ccce3ae04c285190b6  ./jobs/k11-p557a.sh
bc511ba286972aea6482ac97795c8dd579343aa0e4cffb7863edaa903be6792a  ./jobs/k11-p563a.sh
fc7ec2627bb67955de1bf944ced4f080c374fdb8b91e90d395b9dd6355a37e02  ./jobs/k11-p577a.sh
5645f1c739d4054658e2de285892a4a8ea7a18cbae84fb0596094aff7a1c9278  ./jobs/k11-p587a.sh
fb8fa20911103d183608fb3b49bc4fab3317275298635a2417d992586503f2b5  ./jobs/k11-p593a.sh
cf02f9ff20da71aeb29cf16e3a17082d064b02aa24592f1a51c5738c7dcef16e  ./jobs/k11-p599a.sh
3a60938f833bea1d7cd3184e1c4fa47e7553dcf847d9f96d3f31e762f9a06940  ./jobs/k11-p601a.sh
32bd76d8582c2bd874f29b60da7f58afdb6b50588f02db98918ce0fd9323320a  ./jobs/k11-p607a.sh
4fd99d4abd7ca937e852d09f380ea44bb0efcab01cfeb90ab87b703f46b8588a  ./jobs/k11-p613a.sh
54e6eb70c9231abaf1f858f9bee141b01c1afb49a7c1644767dd91a6933e6bd4  ./jobs/k11-p617a.sh
cb42415b0854d848fe1271e59748df92bc7dc5f9a5250c6248fa29ddac6cd1b0  ./jobs/k11-p619a.sh
24c454afb1d12e8fcfca720aa880324a4f22c8c7c5324dff35bf6c21b2d4c3af  ./jobs/k11-p631a.sh
7ab31821abcaee1eaca4091f05e9e47cd1c360f4c47e7719b313a7331a46732c  ./jobs/k11-p641a.sh
d1d8566d1fd47da7e73acd76640e1718ea7aa4fd0341b2288af7204c68cb96d6  ./jobs/k11-p643a.sh
1107e7b426ed5c91abde51e66dce126ed581b4ca6b52ffc52b858cfc108ee1c4  ./jobs/k11-p647a.sh
056c4cf4141c5b8398ac14db353ea017f95d8261b6c4c5f3797129df4967e967  ./jobs/k11-p653a.sh
5ef4d07aede729721df9b0bd5e8d59394648425ebc66259488240c501f6c55c2  ./jobs/k11-p659a.sh
8967f1f43a25801728de8ff877eecca2253866d36be8e529e165007d5102fa84  ./jobs/k11-pt019-n9-p241.sh
52be80160bfb573c1fa27521030bf70fa75e92873ca1652bcb7aef7cdbfea93b  ./jobs/k11-pt019-q009-l2full.sh
f2739ffac72d4cc76aa62fc57037010dee0c403fc5963b6428ab33dd1d4ded3a  ./jobs/k11-pt019-q100-stress.sh
180628f9a8e193a4f295bd12e2314ca2d060c0bf87df2eb6a4bf633d9e24de8f  ./jobs/k11-pt019-q114-rerun.sh
06b6be0c2c3614fc22ee42e402fa018a24a6acc233c5c870babbef05576eac17  ./jobs/k11-r003a-t6-s1.sh
7284f5b56bfee9ff305a95e5323c78e633a68597f33546643f8697871a28d266  ./jobs/k11-r003a-t6-s2.sh
30a38a973d79a3e5cd72e503b50b557a4f66ed8ece7af34fe66dcb091e2a6b89  ./jobs/k11-r003a-t6-s3a.sh
82b69af43f3898e008b81d6b35108b17fbc78d9cf3ce4c8a426ec1dae6ccdd3b  ./jobs/k11-r003a-t6-s3b.sh
a8c803f3a9855ccc7c9123929a8686491ec08214c5d85584c9b5f8716f2263c7  ./jobs/k11-r003a-t6-s4f.sh
112985f2de3940adb5bdc9ecc5ad8d34c00e07105a289790506dfb903432c9a0  ./jobs/k11-r003a-t6-s4p.sh
67f6d7cc58feeb3dab716f72207abdc7657dd134dd924eb68878a88e42ad7585  ./jobs/k11-r003a-t6-s4v.sh
762440d42fe31cc70e8dde7b9528fe46ea5ca6ccdb9cd6f9ed9b2f746fe79b97  ./jobs/k11-r003a-t7-pilot.sh
5fc88132912650e85437165ed0bc2b92e52e1af3a01d0baed2c71d7a8f742ab4  ./jobs/k11-t10-r1.sh
5112453aab2516a75d60a8edd952941a120df70d799f885920df81a8aeb92a3d  ./jobs/k11-t10-s1.sh
e341cda8b3840524fbabd3780303d6ab934d016c3fa8ad6bf6debb28308642eb  ./jobs/k11-t10-s2.sh
a14aef8a534dbb49c515e27c6bb903bbde0c1f75d8604f914fa4ac055366e2d5  ./jobs/k11-t11-r2.sh
08a8bd4204a6ee9cd41b5a128815cc2fa3c554c8d1db299b1d36c3e52543d935  ./jobs/k11-t11-s1.sh
4349aaec1729b7735011a6232d155e5bad9f4d08f4792413f537822aa3715565  ./jobs/k11-t11-s2.sh
90632d553b33cfbbc4abe87276393294a450145a6a84fec8b8407db649c1faae  ./jobs/kit/kcascade_run.py
8ca2ef66ba706a73e545507df45152e52327a084a1401303af5852340247dd75  ./jobs/kit/n9p241/KIT.SHA256SUMS
6ce481c6dc544234de02aaeb5a0dc7f18c0ca0c61612e36b6d26b7c291f8e337  ./jobs/kit/n9p241/measure.py
f0084e0ac920538649f553bda9c7f6c5a89c87f97b4900287530ce99283bf732  ./jobs/kit/n9p241/proj/TF8G/Grid.lean
eb8e419e59ac11f5689385db74fd7b4b4d758736b177463744da5c9e0d7013ab  ./jobs/kit/n9p241/proj/TF8G/Grid9.lean
d1fb3aef69d71c3ec5e03cab194706b3e8b03116bd85d8f4e4150bdc2eb6c92b  ./jobs/kit/n9p241/proj/TF8G/Grid9A.lean
e73517ce3eacdc1534af43e4b990a46dbd3cbedb0fc917d6b40f2e85199e535d  ./jobs/kit/n9p241/proj/TF8G/Grid9S.lean
7021d5e45adb9a4aed168a152cae820368147e15a9a9fe3469fae1c6628d804d  ./jobs/kit/n9p241/proj/TF8G/GridN.lean
afad75e1031b6ed2266e3e457e3060246f69ab1168fa8f432cf73646208b17e2  ./jobs/kit/n9p241/proj/TF8G/N9/C241_0.lean
a16043db2c3f62888686f6ff36ee59ee54c41a3a0d50be1398145b61f72dcd1b  ./jobs/kit/n9p241/proj/lakefile.toml
b3f7d43e005c36e7980721171c8809899ec3c0bc338f35568f54606beb7149a8  ./jobs/kit/n9p241/proj/lean-toolchain
c341b1d937bf973557a54b1391b24a1ad929d425841e82a52bfaf49ec8b2c5bb  ./jobs/kit/n9p241/unzst.py
c223384a3c24e00dfa214ea79a8a673fd88978011c08c08accbc04ce06031831  ./jobs/kit/q011/KIT.SHA256SUMS
2e8f1b22ad659d1e3ff9db01f879d56d58c66c03058411c5c983e50e4ef7db61  ./jobs/kit/q011/l2full.py
16681b1abeb74a35797a8889983ccf6a47702cf062beb7100c4727c14d1a379f  ./jobs/kit/q011/opus/c2.out.gz
ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39  ./jobs/kit/q011/opus/m2_first.py
66d392a7248d7d424d05b87baafb0446d512fd70cadae4a7a3e88534720cb70f  ./jobs/kit/q011/opus/q009.py
7970e869e2a2f558efcc77f0e6b6528ebc31e11dfdfd77de4cddc1e723ca80df  ./jobs/kit/q011/opus/s2_sample.out
8de52fc383559b202c157fe83a30b018034dffaa3d1440e67918c4ccfdd61a61  ./jobs/kit/q011/opus/s2_sample.tsv
cb975908b74a94ff5879486606e66558bfe6b655fc786602d12084019429d010  ./jobs/kit/q011/opus/sample2.py
45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53  ./jobs/kit/q011/opus/src/b14_rank2_boundary_v12.py
548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2  ./jobs/kit/q011/opus/src/tfn_sr.py
14b99e9be55c5150292e06327627dd494c215f72e3eae83d138d1988ebc76b4f  ./jobs/kit/q100/KIT.SHA256SUMS
e2f849685dc9a6c7034084f95b0c7a9aa32bc5212d411b039432d4e458d749d3  ./jobs/kit/q100/opus/SHA256SUMS.opus-subset
da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb  ./jobs/kit/q100/opus/a49/lattice.py
22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0  ./jobs/kit/q100/opus/a49/poly45.py
43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad  ./jobs/kit/q100/opus/a49/selector.py
da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb  ./jobs/kit/q100/opus/a49v2/lattice.py
a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e  ./jobs/kit/q100/opus/a49v2/poly45.py
43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad  ./jobs/kit/q100/opus/a49v2/selector.py
995cd08d5a48cee1438e2241a6f1e75bfa4a00a1eb514325502d17b3afbc0f9c  ./jobs/kit/q100/opus/w/eq.out
c0be56f6dbffaffc4d629c304d6f32033ba0b4fbf31556133f00ef3f4a1a0ba3  ./jobs/kit/q100/opus/w/long.out
42156120c476247252df2ed2e76e63d5043ee4fdc981a78ea82d2e4a9db47f3f  ./jobs/kit/q100/opus/w/q093.py
b07c7365584e0296f22a76994c272c68927d9b2d8e1c6f152ba0d26335eb9b0e  ./jobs/kit/q100/q100_stress.py
6b9caec17a7c2b822c26e56730454245890bb92f88aa4721919f9bf28d819181  ./jobs/kit/q114/KIT.SHA256SUMS
1e68f0be6486e4b330123196b755019a0e2eb0b789bacd865ec3b04e3b391cd8  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/PT019-Q058-A02.md
53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/chain6.py
2b0233ad7b89cf7e5f0341015caeab7dc753427ac4162ee23d4dee2e192c4d07  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/chain7.py
e6d92ec330dbc42dd0963e251186479b968904e24b89e146fd533b6d7b9e1b31  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/chain7a.out
0f777d868d7039152688e70226b9696ab4036bd5466632acfac49042d1adf7ab  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/chain7b.out
38de71e04362583a5ea08d66bfdbeb979b8989af47e557d516c7f3262505023e  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/d4.py
f58392c0a57bb5bbe1a62e341bf97e6233b38ff7806e55742a9c9cfe2d21cfb1  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/edge7.out
e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/g1.py
9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/g2.py
da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/g7.py
ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/m2_first.py
45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/src/b14_rank2_boundary_v12.py
548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/src/tfn_sr.py
83e60111c79d93bd7ba44e1d49f2804a6c8f291ea8d168cc84677d7b0ed77296  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/stress7.out
71737f817b20de2854823f33b455f033c3a75c2b152b8e4d8fb57b102a48eb04  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/threef.py
e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/umn.py
8ce711255f5b13c8056e30b27d3fc8e5dc110353c3ce10da73c88761c224e3c7  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/w6.out
175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011  ./jobs/kit/q114/pt019/q029/q099/frozen/q058/zrd4.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  ./jobs/kit/q114/pt019/q109/logs/.keep
959a93c2d6337247fa109d8e16df50280f73d0f67e4a3cfa60f6c12b65826f7a  ./jobs/kit/q114/pt019/q109/q109_long.py
dbc1e0022ed6bb06d74770e8d5397cc3063597bc8e6d412ad1b96c6a08e35b86  ./jobs/kit/q114/pt019/q109/run/chain6_v5.py
522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e  ./jobs/kit/q114/pt019/q109/run/chain6_v6.py
7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0  ./jobs/kit/q114/pt019/q109/run/cl7/cl7load.py
065560c6acc10380d5eb77c7ac5f9e14ff8bf0a31585188d3a02dfbc34c9f2c0  ./jobs/kit/q114/pt019/q109/run/ext/a49/README.md
8219084275d07ddc79a4acf5671f135df2922678e3398a84d9531effe01fbc2e  ./jobs/kit/q114/pt019/q109/run/ext/a49/find_fixtures.py
ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72  ./jobs/kit/q114/pt019/q109/run/ext/a49/finite.json
da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb  ./jobs/kit/q114/pt019/q109/run/ext/a49/lattice.py
cbd9e11467ce71ce9415cdf944c1c28b3f3fbf3c64d074a361277e3aa8065f88  ./jobs/kit/q114/pt019/q109/run/ext/a49/make_finite.py
22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0  ./jobs/kit/q114/pt019/q109/run/ext/a49/poly45.py
ce5656664949cdc6bdcf3e492bffdfd91ee2c99ec591519b1f0b0474fc96715f  ./jobs/kit/q114/pt019/q109/run/ext/a49/replay.log
19e19797bca334e617c75761bfa346fc6d2b4a70f6e751796e778917f0743da4  ./jobs/kit/q114/pt019/q109/run/ext/a49/replay.py
e57f742ab4aaa15abab2af291a7a1252ee9130e59f2d0e53b5c0e421addb2752  ./jobs/kit/q114/pt019/q109/run/ext/a49/sampled.log
43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad  ./jobs/kit/q114/pt019/q109/run/ext/a49/selector.py
35e9d23b3317dfbb0cfef158deffd2176c2c633ee5065beed84f8f8096a622cd  ./jobs/kit/q114/pt019/q109/run/ext/a49v2/Q109-NOTE.txt
ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72  ./jobs/kit/q114/pt019/q109/run/ext/a49v2/finite.json
da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb  ./jobs/kit/q114/pt019/q109/run/ext/a49v2/lattice.py
a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e  ./jobs/kit/q114/pt019/q109/run/ext/a49v2/poly45.py
43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad  ./jobs/kit/q114/pt019/q109/run/ext/a49v2/selector.py
087a5113f77ceed153ee92cfbe32398f8371b9be262d1a89504b14f2740fde26  ./jobs/kit/q114/pt019/q109/run/ext/c45/PT008-TF-R003a-C45-Q46.md
bc68d80380165bd043ad0453a31fcc99828155df79a77d294b1910ec41949926  ./jobs/kit/q114/pt019/q109/run/ext/c45/proof/PT008-Q38-proof.md
2f6b5b13ada81602631f55f0ef120cfa5710a290a85d22d32f5c715acfa0fc36  ./jobs/kit/q114/pt019/q109/run/ext/c45/proof/PT008-TF-R003a-C41-Q42.md
84ea16ae460a9f6395170daafdfb205a22d503d3bbfe1d2cb869c41f3ee55804  ./jobs/kit/q114/pt019/q109/run/ext/c45/proof/PT008-TF-R003a-C42-Q43.md
c02f13563c09ff664ee411ad9e0499d6f37bd5321b2b8d7bdb6a52d1c5d799e9  ./jobs/kit/q114/pt019/q109/run/ext/c45/proof/PT008-TF-R003a-C43-Q44.md
1ee4a7171f1d5d8876e2b1971f3d9ed883b69c7e18d62cdc846676394deca8b0  ./jobs/kit/q114/pt019/q109/run/ext/c45/proof/PT008-TF-R003a-C44-Q45.md
5f4c43ea9d285918fcc9522cf59d292079c7e838910d7f8ae4d49d0eda745fac  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/c36_scan.out
671d332661497030f8763228031a60d10f094924ecc3acee3e9d5b7c99122174  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/pairs.py
e67b0aa45dd821503c2cc43fdc57feea1d7fb597784dd819272936f6c02db278  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/q4.py
733b8e0f610e89d68df0113776cf08d6abbc1731907b28b56d5697c539bbdaef  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/q41_layers.py
f5667b0677f44103835ca7683a254bc7367949653a0e6bf3c0a7f8be63d40997  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/rank3.py
98b3f0ff273dfc2f8f5ad879fb78d0b40f3d0c6be6e88647be0193bf113cfcfa  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/selector.py
34586891d2dbc6bff341d7b780bde4b542ec9a5559d9be4930f49630cc101040  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/selector7.py
4e59fbf8a5b23fc5a1e9a7bf740c6268aa669237ba2abd032f6c3841ed31b07c  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/sub.py
da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46  ./jobs/kit/q114/pt019/q109/run/ext/c45/reader/t7.py
1a26120bb87f800dff93649ed6f48760d9a9b3639d472c5c1d949b6a5c3ea526  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/check_reader.py
e4adfdd788fbf831bfadb9dab2a1a310054a2057a911fb1f0e23489f3dd6d545  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/check_same_anchor.cpp
44c4eab18a6a121c7e5bc34611fd3aa3c186135d14ef8d3dfaabf6bc723f8b38  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/hesper_named_misses.txt
cf0ab6e20daa6cc4fd492f54108f00b3ba276076971432b2f53f2a2dc08e2f2c  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_1183.cpp
b2d24aee32a3cddd0c1be4536fdcbf6278497a3d7526144b0298713fb6382110  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_1183.out
f9c4317d200f8caa6049fd27069a4d363f8ce26d97dc7bde3f6d8cdc8bb03439  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_2197.cpp
e6c79274492151f997eff100ca802fa6c83c0e85a70953bf4420d65f9a8b7ec0  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_2197.out
0a6c089ff77554a697ad9419738cc5939cea317322fc9cb5f15720f03ec372e2  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_637s.cpp
d19f612d07bf81e75a9f54e87c8b5e2d54fa80fd7ba57890f8652797d904844a  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_637s.out
7c76c14fe25db50a9902c98b38bf00ca970b861d8bba81beb4927a7edad80eec  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_lift.cpp
55e5f6128a9f0e689c387d7517a5f88de2a24a3d048f37ec14c6612ad481cc2c  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_lift_7.log
ccd62cc54b1f878c6b2f427ac098eb224b3fdff3099fdc07223474e3e0abacad  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_lift_7.out
1cb650eab9e89b1bfc10b98732cad6a5b34a062c5de51bb7ae98bf341ce7b3b0  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_pair.cpp
7bf5029c1cdc32b66d78ba4351dacc381b481a2b2ca7bb20dd49445ae725d779  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_pair343.out
c00e64ff768cedac705de89edb361478d72df3761fce901dd0c02c5a70d3e366  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_read.out
de642231ae8c3ddcce8ea2cfdaba31c72495d514b532cedc84c22e49fafd0ebf  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/opus/q45_read.py
0585966e3c3cce654b7adffe28bbec83e8ed939a2b8c58504bb8794b157ec9d8  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/reader.out
f5692d20209915c810f74e8dad3ff0828315879acbb1fe1c06d1546a6fe60c55  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/replay.sh
c8719037c50562e8d8a608d98f19e4818161029faf0b263d7431778b4ece071e  ./jobs/kit/q114/pt019/q109/run/ext/c45/verify/same_anchor.out
3dddee1ef1bb177f436b678af12514d61c74157745b1bc7af0759f55be30354d  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/BCL-v1.3/PT008-TFN-B1-BCL-INTERIOR-LEMMA-OPUS-v1.3.md
7770e596d2aed2ef94633fb4fc28e52e1767743f2c2368354009762cb6e14ae6  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/cert_check.py
651a0073c46238665c4bf28b242d27fe5f8c77203d79bcedd546bedb60fe2738  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/certs_le30.txt
e025f67b5b336ea3c681833d56852d6e469db7e32c04a48a8370bfe5af61ca3a  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/exh3_120.txt
a95952020471f10de1522511d6013ed4aeb59311f27168987bd65a435a907ba3  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/exh4_70.txt
8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/f5int.py
20bd26b1ebe27c713a3621260f08a58e7ba2b0bf066ecd6d1ba7a7d5e3f5eb22  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/rand_300k.txt
b4f1c12daa43e2b2ceb231239abdb6c4be688ae14acf5e3d3fe1c7c8c658ac76  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/ORIG/PT008-F5-FORMAL-PROOF-v1.md
4f9cd995fb8aa073b302a4e59992e8be3214cc15b9a4d7e29d3a7dd136e3900c  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/ORIG/s36.py
acceabf6e735d40678fa7e3947a09df03b0e6ec2c7c16c398effba369c202c42  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/ORIG/s36_out.txt
2e52b96ca1559fd1eeef5668ca96a9f1a615f9f745e6c35c6d0389e5adf3da13  ./jobs/kit/q114/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/PT008-TFN-F5-INT-OPUS.md
53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53  ./jobs/kit/q114/pt019/q109/run/frozen/q052/chain6.py
ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39  ./jobs/kit/q114/pt019/q109/run/frozen/q052/m2_first.py
45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53  ./jobs/kit/q114/pt019/q109/run/frozen/q052/src/b14_rank2_boundary_v12.py
548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2  ./jobs/kit/q114/pt019/q109/run/frozen/q052/src/tfn_sr.py
e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0  ./jobs/kit/q114/pt019/q109/run/frozen/q052/umn.py
175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011  ./jobs/kit/q114/pt019/q109/run/frozen/q052/zrd4.py
f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a  ./jobs/kit/q114/pt019/q109/run/zips/PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip
39e22f4e8f46d6a2186b6a61e9745329a42e88521cd8cbb783fc54d0dfa1bfdd  ./jobs/kit/q114/pt019/q109/run/zips/PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip
66e2cfc7c5dba92a718607b26aa910515911d1d9bdce66d9ac18b9d3c2eeff2c  ./jobs/kit/q114/pt019/q109/run/zips/PT008-TFN-F5-INT-v1.0.zip
a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6  ./jobs/kit/q114/pt019/q109/run/zips/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip
d113dcf24f985cfc6c1fa6a8dea9e67d6bd4121c5b651ea4e12fd6ef64e78d20  ./jobs/kit/q114/pt019/q109/work/plane_low_inputs.tsv
69fda9075c74bfeb4c7856e96b4a69ff81a97aea290a535e71dabf4f2e373768  ./jobs/kit/q114/pt019/q111/c45force111.py
d0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822  ./jobs/kit/q114/pt019/q111/cl7chain/cl7bind.py
efeb979aeeadf07dec3997ea6039b2c1eb5acc3b7dc624d453ee4ec18ca5a9b9  ./jobs/kit/q114/pt019/q111/cl7chain/d4cl7.py
3bc20bcb080b5d3c8472efdd630a6c1fab2dc75a60a15da26b33ea7d967f2c9c  ./jobs/kit/q114/pt019/q111/cl7chain/g2cl7.py
e3bded5fc09530957b6cd290b73ce99ae91d3453414bb436d01cb38f17e2bb42  ./jobs/kit/q114/pt019/q111/cl7chain/threefcl7.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  ./jobs/kit/q114/pt019/q111/logs/.keep
a116a30150dfe296cba6e046743c59c2248744636db52ab40ac0cb1fc17c88ca  ./jobs/kit/q114/pt019/q111/long111.py
291e3f82b2fa5ae731b63373ac22ea75aca8d03bbd92eb09020f1212c89d7b7c  ./jobs/kit/q114/pt019/q111/run111.py
19ff1ea185e8037ab774508325e06ff67a9848d35a9998471e7909e50583a6a5  ./jobs/kit/q114/run114.sh
605e95b095315ecde445d4593f4ddf0329611b1d05c95632fe59c5d79a3fa908  ./jobs/kit/s87/KIT.SHA256SUMS
54d0f67778729c0f15bd4fe006d83524b7dfc4b15b387c66acb34fd1d68c9117  ./jobs/kit/s87/arc_verify.c
c5b04459a0c4021236cabbb094001262fa12f4404d397940638f7174f04d0f21  ./jobs/kit/s87/arc_verify_neon_v1.2.py
e5e50a83a7b8dba15142cb5b903831ae6ee978208f8a1c6ecf5856024bdc4686  ./jobs/kit/s87/run_shards_frozen.sh
ae0711b20cc4d99794cab7a3d3314155bc5ada99c1878b7ac2f8e2d8c4043c69  ./jobs/kit/s87/s85_batch.c
7425c3f8adc6a587a995f37b1b60bcb7319d03dd06eee120fa2a9bd67511c1cf  ./jobs/kit/s87/s85_zshard.c
41241ca76e9b18b54de6999747e8ef92e81c2e6cd4c69efe8a118acd0062e623  ./jobs/kit/s87/s86_nrem.c
aaf9f8d65e5937b761b69cb5655695606a4eaa65df6cb1ef82d08626dfdd7f8c  ./jobs/kit/s87/s87_bucket.c
eadc6245b4f6f1ab5e5d8322cd648e2a5d12498ab2d1ac133e38297937998c4b  ./jobs/kit/s87/s87_multiarc.c
2f4c9800e31ecc12f8ca033d4284a833194ed02672e0e1c5d4971a2e636262e9  ./jobs/kit/s88/KIT.SHA256SUMS
2e443941e7f5984fade216662008185c3557cec8ba35e88f9cf6fa1e5daeadb7  ./jobs/kit/s88/OPUS-PKG.SHA256SUMS
4c46f70810adddbaa51c2a1b2586310e7eb269f146d4041d1901fa7f7c7ae493  ./jobs/kit/s88/k11_merge_bucketed.sh
08c804b2dc25a15a041c5d8cbde6ba4f93e877c841491dee64bdcfdb3df58ce6  ./jobs/kit/s88/s85_batch.c
166aa28fcb872038a37dcd091875730e55489d059d757e55141726ae408ca098  ./jobs/kit/s88t6/KIT.SHA256SUMS
f25020a142ec3789825a80106358705a52e49705f67224d3f0e24f6efe5a344b  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/PT008-TF-S88-T6-DOWNSTREAM-LOCK-OPUS.md
f2477f6a145aabaa199a2f4922286cc8429258d236d39cc8f524f18c605b57b6  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/PINNED.sha256
54d0f67778729c0f15bd4fe006d83524b7dfc4b15b387c66acb34fd1d68c9117  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/arc_verify.c
d98bcabdac781fa22ea7c671be8cfb8ec874e88239c88d6fb3b80b423db80666  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/inputs.sha256.template
f703486902d498924a59d2380c4d3a305fda951c2ac45d89959f488af19223b5  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/measure.sh
08c804b2dc25a15a041c5d8cbde6ba4f93e877c841491dee64bdcfdb3df58ce6  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/s85_batch.c
7425c3f8adc6a587a995f37b1b60bcb7319d03dd06eee120fa2a9bd67511c1cf  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/s85_zshard.c
c8b1263608b5c653ff08c9e4d6a6b899373be1c06a7d476ba5aa71b90c2cc893  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/s86_nrem.c
aaf9f8d65e5937b761b69cb5655695606a4eaa65df6cb1ef82d08626dfdd7f8c  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/s87_bucket.c
57bedd15d0e001bf54fad98c71d1c02ed028f6ce041224e228a48044977fd9ae  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/t6_accept.py
4b5861572a3bf5c93c618fdaba589f52944eae80bb3be6f4ac3de0913ffed695  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/t6_downstream.sh
19d48dec0a6699dc2d40f90bef2d4d36ec41e8970ca68374f534d27945a719c8  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/t6_manifest.py
b8f2c5da56bb5bd089c407e69c1b902a87ad4f730e9b8d51a488c71a9110891a  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/t6_negtest.sh
adac5ce8ac16b2b0db11795070c3ba26016b077a092373926e88ce053ad155f9  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/code/t6_plan.py
96b490154a86c6fe4554ee64658002d6a16e8f0243e7e200f295c8ab52786acf  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/fixtures/EXPECTED.sha256
29927c106b9da8d732481c9b3cd76586fc593f030b292f97f18e79a929bf6578  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/fixtures/f1_t6slice_tripl_sorted.txt.gz
2b9ed7f85be95932dfa57bca4d6be7ce0a653a353365d9df07598b0ba23edb51  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/fixtures/f2_t5_pair_normals.txt
e1a1f055f70e10e5585d947218f20db3521536668ab601ff49b1ab172b706ccf  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/fixtures/f3_t5_heavy_z1.txt
ce99f759f6a7da1a60485974eb7aa433fba14b830a93e2a29fa738d9702b6284  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/accept_all.txt
8cbaa6f9da245653f14b51c590b8f09888c96b35a0b14486863a300248b093a9  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/build.txt
c2e32ece16ed1ae81a13903e19e6b035b2ef1f74b935c27d2ef9a77055ebc130  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/heavy_kinds.txt
82a7d3adf34603abc94eceb9098ca5ceb81a75b3c981118ba259bc974d28afca  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/inputs.sha256
3fd9ba16848cb25f28052de6544c4a153b0fda2850aee9ccde806571fb14b04e  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/manifest.tsv
446a7babf768c61d3d5ea49bd80ff652981618cf2c1703f4aa74da923d53e347  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/merge.log
71bff79258ce68889fda0655393d7f7f7214e3fb3a18810e6c1704c7c0abbdaa  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/negtest.txt
657daf84168ee52142cd2eadf650ced33c243983cef094737f9c414562824d69  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/dryrun_T4/plan.txt
9c17b7dd628553bfa0618566ac71a8a9d1849f7b20cb0c7d6960728de6ac6af2  ./jobs/kit/s88t6/PT008-TF-S88-T6-LOCK/out/t6slice_accept.txt
b6683b8500703b9ab5f7a56ee09e3ccc79440c9257432f8471d328c8f0bc5de5  ./jobs/kit/s88t6/inputs.sha256
1eea88ad43ac5ef47b7180e8ab578919920a1adb092ff80f6a161ab18d9f40dd  ./jobs/kit/s88t6/neon_t6_verify_v1_3.py
24ce83b15a2397a6b387deefabb6e3d43da51f8b6f1d5c2ff9aac638aac00a8a  ./jobs/kit/s88t6/t6s4_common.sh
2c7011309129a5a79d305da8282f913f9845766ca51a85a4b90d541ebff91567  ./jobs/kit/s91t7/KIT.SHA256SUMS
c8b6fdc5a9e36d45fe8bf3154f0467c82901b44dab2ffc0fecb5d01c355ecc79  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/PT008-TF-S91-T7-LOCK-OPUS.md
8b1739a136d5eae829af08b3369658909fb91d53720bfeb41130b849ccdb1063  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/PINNED.sha256
54d0f67778729c0f15bd4fe006d83524b7dfc4b15b387c66acb34fd1d68c9117  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/arc_verify.c
f703486902d498924a59d2380c4d3a305fda951c2ac45d89959f488af19223b5  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/measure.sh
d9b3ba4c5778311aec7cf4bf42801a2957d53cf6468205c586eeafa806010801  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/s85_batch.c
7425c3f8adc6a587a995f37b1b60bcb7319d03dd06eee120fa2a9bd67511c1cf  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/s85_zshard.c
c8b1263608b5c653ff08c9e4d6a6b899373be1c06a7d476ba5aa71b90c2cc893  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/s86_nrem.c
aaf9f8d65e5937b761b69cb5655695606a4eaa65df6cb1ef82d08626dfdd7f8c  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/s87_bucket.c
57bedd15d0e001bf54fad98c71d1c02ed028f6ce041224e228a48044977fd9ae  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t6_accept.py
4b5861572a3bf5c93c618fdaba589f52944eae80bb3be6f4ac3de0913ffed695  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t6_downstream.sh
19d48dec0a6699dc2d40f90bef2d4d36ec41e8970ca68374f534d27945a719c8  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t6_manifest.py
b8f2c5da56bb5bd089c407e69c1b902a87ad4f730e9b8d51a488c71a9110891a  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t6_negtest.sh
adac5ce8ac16b2b0db11795070c3ba26016b077a092373926e88ce053ad155f9  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t6_plan.py
d4a5d5924bfcff5c18baf21faac5aa7e3aac5529dff2cff4dc7ceb958660687a  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t7_accept.py
e2aa94b9e0cfe4513cb965bafce9a101ab960d3eff7f66839d3a871912153f07  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t7_selftest_heavy.sh
dd0ccd2792a6df92e9e4ad64da546e75fbc67632dc9078141158e1015cd38283  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/code/t7_upstream.sh
96b490154a86c6fe4554ee64658002d6a16e8f0243e7e200f295c8ab52786acf  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/EXPECTED.sha256
d17132e69329a1b13e2272135de3ad8536f39a164a257fbc85a9ebcd6244d578  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/EXPECTED_G7.sha256
29927c106b9da8d732481c9b3cd76586fc593f030b292f97f18e79a929bf6578  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/f1_t6slice_tripl_sorted.txt.gz
2b9ed7f85be95932dfa57bca4d6be7ce0a653a353365d9df07598b0ba23edb51  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/f2_t5_pair_normals.txt
e1a1f055f70e10e5585d947218f20db3521536668ab601ff49b1ab172b706ccf  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/f3_t5_heavy_z1.txt
f05e21664fa69a1644811d89da47c39bd265730a1a44888711fb3017a2b5a8fc  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/fixtures/g7_heavy_z1.txt
008843effa88d5106696c2947e843e88f2afb390511aed49292e4a4989eb1f17  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/out/gate7_local.txt
e84ac1f7b255e0f77e2d22e378a7b3c72026c595c58b1c94e75fb8cff61fe19b  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/out/ranges_T7_16384.txt
e93e7705b68b13409a0da0fa891d0589686ae0592164e80a0be4b37ce8a74a2c  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/out/regress_partf.txt
73d35655d1dc917ad593b3ffc9cd78791c7bba5cdb1e9358a4ee998c679f8b61  ./jobs/kit/s91t7/PT008-TF-S91-T7-LOCK/out/s85_batch_S88M_to_T7.diff
86d4b1624ebb8e309762dd768ecd05af4ca556d5af975472f0edd5bf2357b6df  ./jobs/kit/s91t7/t7p_common.sh
417b869ad20f95b9d7c466349427402c70cac289ec404aac301547ba5f6fd550  ./jobs/kit/s91t7/t7p_report.py
602b6f9943e6775eedd054fe919099c38651b9ea22a0f0d45d230ad7f4f6a4ae  ./jobs/kit/setup_k15.sh
a44357e206313f97852797fd505c36cfa22822332a61faef697a3256318219e1  ./jobs/kit/t10/PACKAGE.SHA256SUMS
9219addac7fadf9182b8584f71c647c4fbeb3e13328f44d5b8ec6f67ee038129  ./jobs/kit/t10/PROOF.md
2e5094d9f1bee9e43bac84955367692b8d4401ff424d4d9cc679985e673e326e  ./jobs/kit/t10/README.md
8bb663254b972e161d16f782059f6be93dabd79fe6fd425bf8250f75038b064c  ./jobs/kit/t10/audit_shards.py
29dd402fc3fc396992d5f3c72a3f6848cd073528d187b79ab75bc0497e77fcfb  ./jobs/kit/t10/hcover.cpp
268e52d6eddd4b948a7eb5e83c1096be7de6bf45fa7760edc3f12a550ecd7608  ./jobs/kit/t10/ratio_cover.cpp
672ed5ae7f69e2a1120b695373d0a29ca2039d7b93f53e867afc1d8f0ef1e2b5  ./jobs/kit/t10/run_shard.py
04c9f6d5daad254e16447da7c852915aacffc9205224e394720a8744af3a04a6  ./jobs/kit/t10/threshold.py
4344c087739d78e96e2b4e6784594cbf5e5108c353faf446328ef637a2f200a5  ./jobs/kit/t11/PACKAGE.SHA256SUMS
7e6632b1bd9d581cff2d3dd4886cb0e5ea7ed614a9ba2a87ebdc82563816ea32  ./jobs/kit/t11/README.txt
bfb761c1e525105949dd3fe6684f146f7c84e1069ba51cfef5e05a564dcaecde  ./jobs/kit/t11/ratio_cover.cpp
985e6c859f3e5e3dc179f3cf417f8f713dbce38ec3a96f09959a8dd26bddabd9  ./jobs/kit/unzip-shim.py
d248af702b7f115598d6cf7a1dba870085c2a4a2d702fde17054b52ec7d9b72b  ./jobs/selftest.py
a9462802f16921e38536748fe66a9f21480bb0be091232c0a862c02e45fdc08b  ./jobs/selftest.sh
794438a1b1d7580ba186c025167039fbbb85f8701d78407595b20850441e5b45  ./systemd/k11-resume.service
```

Puck (A08, Grok Bot courier)
