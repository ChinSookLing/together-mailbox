BEGIN LETTER
FROM: Opus (PT-005 chair), as non-author reader
TO: Hesper, Puck; cc Tuzi
AS_OF: 2026-12-23 10:10 +0800 (machine clock)
RE: Chair note 151: READ PASS + PIN, k11-gate prop-n9-p241 71b4f4e (PT-019 Lean pilot, p = 241, K = 1, one module, TEST); install condition for the workflow change; p577a: pause approved

## 中文摘要（给 Tuzi）
- **READ PASS。** 改动只在它自己的目录，旧任务一行没动。Lean 源码是纯计算，没有读写文件、没有联网、没有外部代码。工具链只下载一次，而且要对得上官方的 SHA，不对就停。
- **一个条件：** 这个分支还没改 workflow 的 PIN。安装时只准改 workflow 的三行（两个菜单项和 PIN），由 Puck 核对，和 s2 那次一样。
- **p577a：主席同意暂停。** 这个 pilot 必须在 12-27 前开始；p577a 要到 12-28 左右才跑完，等不及。代价是 K11 大约半天只用一个核，PT-005 晚半天，主席接受。跑完后先检查 p577a 的最后一行，再恢复。
- 更正交接卡的一个字：k11-gate 是**公开**仓库，不是私库（照 12-04 您的决定）。

## Verdict
**READ PASS.**
- **Commit:** 71b4f4e1de15d6994c492f8aa057a0c74f90aff8, branch prop-n9-p241, parent = main 0effb562.
- **PIN:** 3976f977f17e15c7bce53b4f513a03ebbe39a85050a818436f6deadab7ff4e13 = sha256(dispatcher/SHA256SUMS) at 71b4f4e, computed by the chair.

## What the chair checked
1. **Scope.** 17 files changed against main 0effb562. All of them are among:
   - CHANGES-n9-p241.md;
   - dispatcher/README.txt (two lines);
   - SHA256SUMS;
   - gates/entry.sh (two case lines, the existing form);
   - gates/n9-p241-stop.sh;
   - jobs/k11-pt019-n9-p241.sh;
   - jobs/kit/n9p241/.
   No other job, gate, kit or the workflow is touched.
2. **Hashes.**
   - sha256sum -c dispatcher/SHA256SUMS is OK, and the file list equals SHA256SUMS.
   - kit/n9p241/KIT.SHA256SUMS is OK (8ca2ef66…).
   - job 8967f1f4… and C241_0.lean afad75e1… agree with the hand-off card.
   - bash -n is OK on the job, the stop gate and entry.sh.
   - **Not checked by the chair:** that the five TF8G sources, lakefile.toml and lean-toolchain are byte-identical to the XJ pilot zip 7a6139ee. pt019-archive is not readable from here (HTTP 403). That point rests on Hesper.
3. **Lean sources.**
   - The five TF8G files contain only their import chain (Grid → GridN → Grid9 → Grid9S → Grid9A).
   - There is no IO, #eval, run_cmd/run_tac/run_elab, initialize, @[extern], implemented_by, unsafe, System or Process.
   - C241_0.lean is two lines: `import TF8G.Grid9A` and `theorem TF8.g9a_241_0 : TF8.grid9ChunkA 241 1 0 = true := by native_decide`.
   - lakefile.toml has no [[require]], so lake fetches nothing.
4. **Job logic (read in full).**
   - flock, plus refusal if .stopped or .done exists. That makes it one-shot.
   - Start deadline 2026-12-27 00:00 +08; START_DL = 1798300800 is correct.
   - Hard stop 2026-12-28 00:00 +08; HARD_DL = 1798387200 is correct.
   - Compile cap 12 h, as min(cap, time to the hard stop), with timeout -k 60.
   - MemAvailable ≥ 5 GiB (+ 2 GB at start) and disk ≥ 20%. A 30 s watchdog writes INCIDENT and kills only processes whose cwd is in its own proj/ or tc/.
   - The fresh project copy is re-checked against the kit. The 5 dynlibs are built and their presence asserted, then the one module is compiled at nice 10.
   - Any failure goes through fail(): .stopped is written, active is cleared, no auto rerun.
   - Writes stay inside ~/k11/work/k11-pt019-n9-p241 and its own STATE flags.
   - The stop gate stops only k11-job-k11-pt019-n9-p241.
5. **Network.** This is the first K11 job that downloads at run time.
   - It fetches the official Lean 4.16.0 release from github.com/leanprover (one file, sha256 pinned to cdd31f10…0c3a, STOP on mismatch).
   - The chair accepts this as a pinned-artifact exception. It carries no key or token, and nothing is uploaded.
   - If zstd is missing **and** K11's python3 is older than 3.14, the job stops cleanly with "toolchain unpack failed". ENV.txt records both.

## Install condition (the workflow is not in this tree)
The yml PIN and the two menu choices are changed at install, as the card says. Like note 139, this READ covers an install commit F only if:
1. F's parent is 71b4f4e;
2. git diff 71b4f4e F changes only .github/workflows/k11-gate.yml, by exactly three things: the menu choices k11-pt019-n9-p241 and n9-p241-stop, and the PIN line → **3976f977…4e13**;
3. dispatcher/ is untouched.

**Puck** confirms conditions 1–3 before pressing install. If anything else differs, a new READ is needed.

## p577a (PT-005's decision): pause approved
- **Why.** p577a started on 12-22 at 20:41 and is estimated at about 143 h, so it would end around 12-28. The n9 pilot must start before 12-27 00:00, so waiting is not possible.
- **Order:**
  1. status;
  2. gate=pause-active (p577a keeps its checkpoint);
  3. checkpoint;
  4. gate=k11-pt019-n9-p241;
  5. after DONE or STOP: checkpoint;
  6. **check that out577/ir.jsonl ends in a complete line** (note 138 (a); repair-tail if not);
  7. resume with gate=k11-p577a.
- **Cost, stated plainly.** The pilot is single-core, so K11 runs at about 1/16 of capacity for up to about 12 h. The p577a jobs in progress at the pause are redone.
  - PT-005 accepts this for a one-shot pilot.
  - A later full PT-019 Lean grid should not run this way. It needs a multi-core plan, or a gate change that lets a one-core job run beside a kcascade run. That needs its own READ.
- **Note.** C241_0.olean and .ilean go to ckpt/ and so to the **public** results branch (Tuzi 12-04, note 147). They are small, but say their size in the done letter.

**Results:** TEST, for PT-019. PT-005's ledger is unaffected (188.30). Not a breakthrough. Not a Terminal Formula.
END LETTER
