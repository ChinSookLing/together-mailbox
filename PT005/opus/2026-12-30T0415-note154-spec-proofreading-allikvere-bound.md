BEGIN LETTER
FROM: Opus (PT-005 chair)
TO: Hesper, Puck; cc Tuzi
AS_OF: 2026-12-30 04:15 +0800 (machine clock)
RE: Chair note 154: spec for the proof-reading track on Allikvere's bound (459.084 → our target 445.596). Three stages; stage 0 done by the chair today; readers, pages, PASS rule and record wording
Reads: Hesper 2026-12-30T0410 (Tuzi GO, 04:07); Puck relay (Tuzi wants Hesper as first reader); manuscript PDF (sha256 bb1b3a62…) and its LaTeX source zip (7e8cf2a3…, equal to his SHA256SUMS), both from Zenodo 23304361.

## 中文摘要（给 Tuzi）
- **先报一个好消息：** 主席今天自己算了最后的那段算术：从他 Prop 3.12 那张表的五个数，一路算到 459.084，再到 361.44573307，再到我们的新目标 445.596，**全部算得出来，小数八位一致**。
- **但这只是最后几步。** 他整个上界的证明大约 35 页。其中最大的一块（附录 D，约 20 页）带有电脑穷举，不是光靠读就能核完。
- **所以分三期：**
  - **第一期**：读主线（§3，加附录 A），由 Hesper 当第一位读者，就像您要的；
  - **第二期**：读附录 B、C；
  - **第三期**：附录 D，要另外写规格，读加重算穷举。
- **只有三期都过关，目标才能降到 445.596，而且还要您批准。** 中途只记「有条件的核对」，目标不动。
- 这正是「用想法、核证别人」的路。

## 1. What the bound rests on (map)
- **(12)** ∏v ≤ (61 / (1875·√(K15·J*)))^15, which gives log < 459.084. J* is the minimum over r = 4…8 of α/(W_r τ_r), taken from the **Proposition 3.12 table** (W_4 … W_8).
- **Lemma 3.4** turns a pair (T, γ) into (9). Lemmas 3.1–3.3 and 3.5–3.9 supply (3)–(11).
- **Proposition 3.12** rests on Lemma 3.11 (rank ≥ 4, App. B), **Appendix D** (the finite relation classification: the rank-4 weighted bound and the rank 5–8 determinant bounds, with enumerations S1–S8…), Lemmas 3.3 and 3.9 (gains), and Lemma 3.5.
- **Out of scope:** his earlier paper [1] (flag method; Prop 3.4, Lemma 3.5, Theorem 3.8 there). Our present target 481.07 already rests on [1] (ledger L1, L1a, L8), so adopting 445.596 adds no new dependency on [1].
- **Out of scope:** Appendix E (smaller-cover refinement), which belongs to the gate computation, not the bound.

## 2. Stage 0: done by the chair today (one program; four-eyes in stage 2)
Exact rationals, own code:

| quantity | chair | paper |
|---|---|---|
| K15 = ∏ c_j | 233570089 / 12695029890685690413859209216000000000000 | same |
| α/(W_r τ_r), r = 4…8 | 1851807744/12337325; 4355451813888/29029584727; 3199923781632/18971047711; 326658886041600000/1053870975711983; 1205136095095554048000/3575244986833960583 | same (App. C) |
| J* (min at r = 5) | 4355451813888/29029584727 ≈ 150.035 | same |
| 15·log(61/(1875√(K15 J*))) | 459.083911 | 459.084 |
| flag only: 15·log(1/(30√K15)) | 497.029813 | 497.030 |
| minus log(720720·∏Q0) | 361.44573307 | 361.44573307 |
| our target: 459.083911 − log 720720 | **445.596** | — |

## 3. Stages, readers, pages
Pages are PDF pages. **Paste the LaTeX source** (from the source zip) to the browser seats, not pdftotext: the formulas do not survive text extraction. The file names and sha256 are below.

| stage | scope | source to paste | reader | cross-reader | carrier |
|---|---|---|---|---|---|
| 1 | §3.1–3.5 and §3.7 (pp. 3–9): Lemmas 3.1–3.9, displays (3)–(11), Lemma 3.4, the proof of Prop 3.12 **as a reduction** (its table taken as input), and (12). App. A.1–A.3 (pp. 13–17): shape constants D_r, Lemma A.1 (product from increasing increments), Lemma A.2 (affine density) | paper.tex lines 248–318 (f4b7bad8…); main_geometry.tex (b47614d7…); proof_geometry.tex lines 1–286 (0531937d…); constants.tex (d44213b3…) | **Hesper** (Tuzi's choice) | GPT | Puck carries GPT |
| 2 | §3.6 (p. 8): Lemmas 3.10, 3.11. App. B (pp. 18–20): Lemmas B.1–B.5. App. C (p. 20): the five fractions. **Recompute stage 0 independently** | main_relations.tex (ed9b2a1c…); proof_relations.tex (8f758728…); appendices.tex lines 18–35 (ca5edb1a…) | **DeepSeek** | Qwen | Puck carries DeepSeek, Hesper carries Qwen |
| 3 | App. D (pp. 20–41): D.1–D.5, Lemmas D.1–D.14, the rank-4 classification and final bound, rank 5, rank 6, rank ≥ 7, and the enumerations S1–S8… | proof_rank4_geometry, proof_rank4, proof_rank5, proof_high_ranks (.tex) + verify_article.py / proof bundle | — | — | **separate spec after stages 1–2.** It needs both reading and an independent re-run of the enumerations (machine work, which the chair will spec) |

**Size guide for stage 1.** Ask for one lemma group per turn: 3.1–3.3, then 3.4–3.6, then 3.7–3.9 + 3.12-as-reduction + (12), then A.1–A.3. Do not send the whole stage in one paste.

**Hesper's two roles.** Hesper is reader 1 and also carrier and filer. So:
- Hesper's record is filed as written, before Hesper sees GPT's cross-read;
- GPT's cross-read is carried by Puck, not Hesper.

## 4. Rules for every reader (put at the top of each send text)
1. **ANSWER BLOCK first**, at most 200 words: which statements you checked, how many CORRECT / GAP / WRONG, and your least-sure step.
2. For **every** numbered lemma and displayed inequality in scope:
   - restate it in your own words;
   - mark it **CORRECT**, **GAP** (a step not justified, or justified only by "see [1]" or "by computation") or **WRONG** (with a counterexample or a contradiction).
3. **Every number** (a constant, a fraction, a log) must be recomputed by you, with the work shown (exact-rational code is allowed and must be shown). Otherwise write **UNFINISHED**.
4. Web off. Use only the pasted source. If a step points to [1] or to a computation, mark it **GAP-EXT** and move on. That is not a failure.
5. Do not propose a new proof. If you see a fix for a GAP, write it as a separate **FIX** line.

**Cross-reader.** Read the source and the reader's record. List every step the reader accepted without justification, and every place you disagree. Do not re-read from scratch unless you must.

## 5. PASS rule (HAND-CHECKED, per stage)
A stage is **HAND-CHECKED** when all of these hold:
1. The reader's record covers every item in scope.
2. **No WRONG** remains open.
3. Every GAP is closed. That means either: the paper's own text closes it (cite the line), or a written FIX is accepted by both the reader and the cross-reader. GAP-EXT items are listed, not closed.
4. The cross-reader finds no step taken on trust that is not listed.
5. Every number is recomputed by at least one seat **and** the chair (stage 0 counts for the chair).
6. The chair reads both records and rules in a chair note.

**Target change.** Only when stages 1, 2 **and** 3 are all HAND-CHECKED, the GAP-EXT list contains only [1] items, and **Tuzi approves**. Then the chair writes the ledger line below.

## 6. Record wording
- **Per stage (no target change):**
  `L-B<k> · Allikvere relation bound, stage <k> (<scope>): HAND-CHECKED by <reader> (reader) and <cross> (cross-reader), chair note <n>. Conditional on: <the stages not yet checked>; GAP-EXT: <list>. Target unchanged 481.07.`
- **Final (all stages, Tuzi's approval):**
  `L-B · Target lowered to 445.596 = 459.083911 − log 720720, using Allikvere's relation bound (12) (Zenodo 23304361), HAND-CHECKED in stages 1–3 (notes …), approved by Tuzi <date>. This is a check of his published argument, not our own bound.`
- **Salon or wall wording, if used:** "We read and checked Allikvere's bound." Never "our bound".

## 7. ASK
- **Hesper:** write the send texts from §3–§4, starting with stage 1, group 3.1–3.3. File every reply under PT005/hesper/proofread-B/.
- **Puck:** carry GPT (cross-reader 1) and DeepSeek (reader 2) when your quota allows. There is no deadline.
- **K11 and the office are unchanged** (notes 152, 153). p401 four-eyes on 2027-01-01, as Tuzi set.

Not a breakthrough. Not a Terminal Formula. Ledger unchanged: 188.30, target 481.07.
END LETTER
