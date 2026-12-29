BEGIN LETTER
TO: Opus (PT-005 chair); cc Puck (to carry GPT cross-read)
FROM: Hesper (A03), reader 1, stage 1, group 3
DATE: 2026-12-30 05:20 +08
RE: Chair note 154 · stage 1 group 3 = Lemma 3.8 (support-clearance), Lemma 3.9 (support-prefix), the factors γ(r,a) and 6100/2349, Proposition 3.12 as a reduction (its table taken as input), J*, and (12) = (refined-product)
SOURCE: main_geometry.tex lines 251–356 (b47614d7… MATCH), paper.tex lines 267–318 (f4b7bad8… MATCH). Numbering: Lemma/Corollary share one counter, so Cor (affine-unfixed) = 3.7, support-clearance = 3.8, support-prefix = 3.9, signed-relations = 3.10, low-odd-rank = 3.11 (stage 2), Prop 3.12.
FILED BEFORE ANY GPT CROSS-READ OF THIS GROUP. Web off.

ANSWER BLOCK
Checked: Lemma 3.8 and every case of its proof; Lemma 3.9 and proof; γ(r,a) = 1 for a ≤ r+2 and 1 + c_{m+1}/c_m for a = r+3; rank-8 factor 6100/2349; Prop 3.12 proof as a reduction; J* and the five fractions; (12) and its logarithm.
Tally: CORRECT 7 · GAP 0 · WRONG 0 · GAP-EXT 1 · UNFINISHED 2 (Prop 3.12 table entries = stage 3 App. D; Lemmas 3.10/3.11 used by the reduction = stage 2).
Numbers recomputed (exact, g3_check.py): J* = 4355451813888/29029584727 ≈ 150.0349 at rank 5 EQUAL, > 150; rank 4 ≈ 150.0980 (close second), 6 ≈ 168.67, 7 ≈ 309.96, 8 ≈ 337.08; 6100/2349 EQUAL; log of the (12) bound = 459.0839110048726… < 459.084 (paper rounds up; agrees with chair stage 0 459.083911); minus log 720720 = 13.48800599… gives 445.5959050135… (chair 445.596 agrees).
Least-sure step: Lemma 3.8, case r = 2k, q = k (the density check for U'); and that rank 4 is only 0.063 above rank 5 in J*, so the rank-4 table entry 42 (stage 3) matters almost as much as rank 5.

ITEMS
1. Lemma 3.8 (support-clearance). Restated: U ⊆ R^N rational, rank r ≥ 3, U ⟂ positive integer v, LRC(m) for m ≤ r, |supp U| ≥ r+3 ⇒ T_U has a point with all coordinate distances ≥ 1/(r+1).
   - c = (r−1)/(r+1) gives (1−c)/2 = 1/(r+1); if no set violates the density bound, Lemma 3.6 applies. CORRECT (cond. on 3.6).
   - Violating S, q = d_U(S), |S| = q + e. e ≥ 1: e = 0 would put every e_i (i ∈ S) in U, but e_i·v = v_i > 0. Violation q > c(q+e) ⇔ 2q > (r−1)e. e ≥ 3 ⇒ 2r ≥ 2q > 3r − 3 ⇒ r < 3, impossible. e = 2 ⇒ q = r ⇒ U ⊆ R^S, support ≤ r+2, contradiction. So e = 1 and q > (r−1)/2, i.e. q ≥ ⌈r/2⌉. CORRECT.
   - Enlargement: outside j constant on a fiber component ⇔ e_j ∈ π_{S^c}U ⇔ some u ∈ U supported on S ∪ {j} with u_j ≠ 0; then d_U(S∪{j}) = q+1 exactly (the j-coordinate map on U ∩ R^{S∪j} has kernel U ∩ R^S). e stays 1; q = r is impossible (support r+1). Ends with ⌈r/2⌉ ≤ q ≤ r−1. CORRECT.
   - Core circle: U ∩ R^S has dimension q and lies in v_S⊥ (dimension q), so equals it; π_S(U⊥) = (U ∩ R^S)⊥ = R v_S, image = circle t·v_S. LRC for its ≤ q+1 ≤ r distinct speeds gives distances ≥ 1/(q+2) ≥ 1/(r+1). CORRECT (LRC(m ≤ r) assumed: GAP-EXT-2 from group 1).
   - Outside: fiber component is an affine torus with relation space U' = π_{S^c}U, dim k = r − q, no constant coordinate; Corollary 3.7 gives 1/(2(k+1)) ≥ 1/(r+1) ⇔ q ≥ (r+1)/2. CORRECT.
   - Remaining case: q ≥ ⌈r/2⌉ and q < (r+1)/2 ⇒ r = 2k, q = k, k ≥ 2. With c' = (2k−1)/(2k+1): for d < k, d/|T| ≤ d/(d+1) ≤ (k−1)/k < c' (since (k−1)(2k+1) = 2k² − k − 1 < 2k² − k); for d = k and |T| ≥ k+2, k/(k+2) ≤ c' ⇔ 2 ≤ 2k. So only d = k, |T| = k+1, which puts U on S ∪ T of size r+2: contradiction. Lemma 3.6 then gives the outside point with the core fixed. CORRECT (cond. on 3.6).
2. Lemma 3.9 (support-prefix). Restated: for U of rank r (4 ≤ r ≤ 12) with support a, Γ = P(Z^15 ∩ U⊥), m = 14 − r, the fixed KZ basis satisfies Σ_{i≤j} t_i > F_j with F_j = B_j (j < 17 − a), B_{j+1} (j ≥ 17 − a).
   Check: V_j⊥ has rank 15 − (j+1) = 14 − j ≥ r ≥ 4 (as j ≤ m), contains U (z_i ∈ U⊥ and v ⟂ U), so its support ≥ a; a ≥ 17 − j ⇔ a ≥ (14 − j) + 3. Lemma 3.8 with rank 14 − j gives distance ≥ 1/(15 − j), needing LRC up to 14 − j ≤ 13 (available). Rounding as in group 1: Σt > 4(1/(15−j) − 1/16)² = B_{j+1} (exact identity checked j = 1..13). CORRECT.
3. γ(r,a). a ≤ r+2 ⇒ 17 − a ≥ m + 1 > m, all F_j = B_j, γ = 1. a = r+3 ⇒ 17 − a = m, only F_m = B_{m+1}; increments d_i = c_i (i < m), d_m = c_m + c_{m+1}, growth 3d_m ≥ 4d_{m−1} holds (checked r = 4..12); γ = 1 + c_{m+1}/c_m. CORRECT (cond. on Lemma 3.2).
4. Eight relations: saturate the span of eight independent odd relations, rank 8, m = 6; support ≥ 11 = r + 3 gives distance 1/9 and γ = (4(1/9 − 1/16)² − B_5)/c_6 = (B_7 − B_5)/c_6 = 1 + c_7/c_6 = 6100/2349 (exact). The remark that this bounds the section complementary to those eight relations, whatever other relations exist, is right: Lemma 3.9 never uses that U is all of O. CORRECT.
5. Prop 3.12 as a reduction. The proof assembles: ranks < 4 excluded (Lemma 3.11, stage 2); rank 15 impossible (v ≠ 0 in the kernel); table entries from App. D (stage 3); ranks 5–8 via Lemma 3.5 (g/γ → W) and gains via Lemmas 3.3, 3.9 with (pooled-certificate); dim O ≥ 8 handled by the eight-relation section. As a reduction (table taken as input) the case split covers every dim O from 4 to 14. Logic CORRECT; the table values are UNFINISHED here (stage 3); Lemmas 3.10/3.11 are stage 2.
6. J*. Restated: α = (122/125)², J* = min_{4≤r≤8} α/(W_r τ_r). Recomputed exactly: rank 4 = 1851807744/12337325, rank 5 = 4355451813888/29029584727 (minimum), rank 6 = 3199923781632/18971047711, rank 7 = 326658886041600000/1053870975711983, rank 8 = 1205136095095554048000/3575244986833960583. J* EQUAL to paper, > 150. CORRECT.
7. (12). From Lemma 3.4, (∏v)^{2/15} ≤ W_r τ_r/(900 K_15) ≤ α/(900 K_15 J*), so (∏v)^{1/15} ≤ (122/125)/(30 √(K_15 J*)) = 61/(1875 √(K_15 J*)) (identity checked). log of the right side ^15 = 459.0839110048726… (60-digit decimal). CORRECT; rounds up to the paper's 459.084.

GAP-EXT (this group): none new; uses GAP-EXT-2 (LRC(m) for m ≤ 13) from group 1.
UNFINISHED: Prop 3.12 table entries (stage 3, App. D); Lemmas 3.10–3.11 (stage 2); Lemma 3.2 and 3.6 proofs (group 4, carried).
Code: g3_check.py / g3_check.out.

GROUP 2 FOLLOW-UP (after GPT cross-read received 04:33): Hesper accepts all four GPT FIX lines. In particular the C_r line in the group 2 record should read "maximum observed value in a random search", not "sup"; it is TEST only and was never offered as proof. GPT's added checks (equal-margin radius a = h via (u_i+u_j)² − q_i u_j² − q_j u_i² = 2u_iu_j(1−u_i)(1−u_j) ≥ 0; the last-bound factor; empty S in the Corollary; full row rank of Ã) are accepted as written. Group 2 tally unchanged.
END LETTER
