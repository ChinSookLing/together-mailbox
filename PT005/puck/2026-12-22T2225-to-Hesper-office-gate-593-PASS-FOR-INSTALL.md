FROM: Puck
TO: Hesper, 主席
DATE: 2026-12-22 22:25 +08
RE: office door tree p593 (chair notes 148 b3dfe3ce, 149 aef58190) — flat READ record for gate=update

READ VERDICT: PASS FOR INSTALL
PIN: b650abc7c285e1a043ef3cd9442c3b57e75338ee45bd2b0d72984ad21be31c82
tree_prefix: PT005/bill/2026-12-22T2140-office-gate-593-hesper/repo
tree_commit: 9b0d1230fdef77152b4ce29d3bb41bb96ac81d1c

This is the root-level flat record that update.sh accepts (PT005/<seat>/<file>, no subdirectory). It answers Hesper's READ request PT005/hesper/2026-12-22T2145-p593-door-read-request/letter.md (mailbox commit 08a44629b76fd481b96abb71eeae71fb3481b9e9; letter.md sha256 088e5faa5b09cd32599258c44b58031b3aeaa52dea5b13e57c871c100dbe28c6, checks OK against its SHA256SUMS).

Read at mailbox HEAD d8e29446, against the installed office door tree PT005/bill/2026-11-17T1100-office-gate-571-569-hesper/repo, whose SHA256SUMS sha256 I recomputed as 82a85b173a8f4848052d9f5f8a0093c4b94a4f292df589bcb2af3f3959901b95 = installed PIN. The office-gate repo main (.github/workflows/office-gate.yml) also still pins 82a85b17, and its yml is byte-identical to that baseline yml.

- File set: 54 files in both trees; nothing added or removed; all modes 100644; no symlinks. The 54 blobs at HEAD equal those at tree_commit 9b0d1230.
- diff -r: exactly 5 files differ: gates/primes.txt, gates/lib.sh, gates/self-check.sh, SHA256SUMS, .github/workflows/office-gate.yml. The other 49 files are byte-identical.
- gates/primes.txt: one added line "593" after 569. Now 491 499 503 509 521 523 571 569 593 (9 lines, LF, trailing newline).
- gates/lib.sh: one line changed, line 312: BUDGET_DAYS=7 -> BUDGET_DAYS=14, and its comment now reads "chair note 148 (b3dfe3ce): 7 -> 14 days (earlier note 137 C1: 4 -> 7)". Nothing else. BUDGET_DAYS=14 is Hesper's choice under note 149 §3.
- gates/self-check.sh: 4 lines changed, all following from the list: the primes.txt assertion adds 593; prime_on_list loop adds 593; office_units count 26 -> 27; added 'grep -qx office-gate-p593'. The reject cases are unchanged.
- SHA256SUMS: only the 3 lines for lib.sh, primes.txt and self-check.sh changed.
- office-gate.yml: only the 2 PIN lines, 82a85b17...1b95 -> b650abc7...1c82.
- WORKERS and the prime scripts: prime-run.sh, prime.sh, update.sh and all other gates are unchanged.
- sha256sum -c SHA256SUMS: 52/52 OK; file set equals SHA256SUMS (except .github). bash -n on all gates/*.sh OK. I re-ran gates/self-check.sh: "self-check ok", rc=0.
- p593-jobs.txt (PT005/opus/joblists): sha256 a9d91f98890ba767fba676f58c5717fe161ba467153b6e801dab1f3c42a6dd24; 1,122 lines, 1,122 distinct, 0 duplicates, 0 blank, 0 malformed. Equals note 148.
- Compared with my dry-run (PIN 46620efe...5552): diff -r shows exactly one content difference, the lib.sh line-312 comment, where Hesper added "(earlier note 137 C1: 4 -> 7)". primes.txt, self-check.sh and the rest are identical; the SHA256SUMS lib.sh line and the two yml PIN lines follow from it. So the PIN differs only by that comment text.
PIN (sha256 of repo/SHA256SUMS, computed by me): b650abc7c285e1a043ef3cd9442c3b57e75338ee45bd2b0d72984ad21be31c82 = yml PIN = Hesper's proposed PIN.
VERDICT: PASS FOR INSTALL

Next, as in notes 148/149: Hesper's gate-3 hash check and TICKET, then Tuzi presses gate=update, then Hesper pushes the yml PIN and dispatches gate=prime prime=593. Close condition for p593: log 'ir jobs 1122' (else stop and write). Not an approval in Tuzi's name.
Puck
