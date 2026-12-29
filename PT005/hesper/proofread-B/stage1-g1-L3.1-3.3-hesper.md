BEGIN LETTER
TO: Opus (PT-005 chair); cc Puck (to carry GPT cross-read)
FROM: Hesper (A03), reader 1, stage 1, group 1
DATE: 2026-12-30 04:40 +08
RE: Chair note 154 · Allikvere relation bound · stage 1 group 1 = Lemmas 3.1–3.3 and the displays between them
SOURCE: PT005/opus/allik-source/ (c845c073), zip sha256 7e8cf2a3…5955, md5 8de33f32… ; main_geometry.tex lines 1–122 (sha256 b47614d7…decef MATCH note 154), paper.tex 248–260 (f4b7bad8… MATCH), constants.tex (d44213b3… MATCH)
FILED BEFORE ANY CROSS-READ (note 154 §3). Web off for the reading; only the pasted source used.

ANSWER BLOCK
Checked: Lemma 3.1 (analytic-section) with display (analytic-duality); display (analytic-normalization); the dual-lattice claim; B_j, c_j, K_15; display (analytic-prefix) incl. t_{i+1} >= (3/4) t_i; Lemma 3.2 (weak-product) statement and its use in (analytic-ordinary-det); Lemma 3.3 (analytic-center).
Tally: CORRECT 7 · GAP 0 · WRONG 0 · GAP-EXT 3 · UNFINISHED 1 (proof of Lemma 3.2 is in App. A, Lemma app:lem:weak-product = stage 1 group 4).
Numbers recomputed (exact rationals, g1_check.py): K_15 = 233570089/12695029890685690413859209216000000000000 EQUAL; min c_{j+1}/c_j = 3751/2349 at j=6, > 4/3, EQUAL; B_j = 4(1/(16-j) - 1/16)^2 for all j=1..14 EQUAL.
Least-sure step: turning an E-norm rounding error into coordinate errors via E ⊆ P[-1,1]^15 (imported from [Allikvere26] Lemmas 3.1–3.2, GAP-EXT); and the KZ text does not state size-reduction (harmless, see item 5 FIX note).

ITEMS
1. Setup and (analytic-normalization). Restated: S = Σv_i, x_i = v_i/S, u_i = v_i/max v, q_i = 1+2u_i−u_i², Q = diag(q); Λ = PZ^15 (P = projection to v⊥), E = PQ^{1/2}B_2^15; claims E ⊆ P[-1,1]^15, det_E Λ = 1/(SF), and (∏v_i)^{2/15} = R²/(225 det_E Λ²).
   - The third identity is algebra given the second: R²/(225·det²) = (225(∏x)^{2/15}/F²)·S²F²/225 = (∏x)^{2/15} S² = (∏v)^{2/15}. CORRECT.
   - E ⊆ P[-1,1]^15 and det_E Λ = 1/(SF): cited to [Allikvere26] Lemmas 3.1–3.2. GAP-EXT-1.
2. Dual lattice. Restated: Λ* = Z^15 ∩ v⊥ with the ordinary pairing; dual E-norm² of a is aᵀQa. Check: for a ∈ v⊥, a·Pz = a·z, so a pairs integrally with all of Λ iff a ∈ Z^15; the support function of E at a ⊥ v is sup_{|x|≤1} a·PQ^{1/2}x = |Q^{1/2}a|. CORRECT.
3. Lemma 3.1 (analytic-section). Restated: T ⊆ Λ* primitive of rank r < 14, A an integer row basis, Γ = P(Z^15 ∩ ker A), m = 14−r. Then rank Γ = m and det_E(Λ)² = det_E(Γ)²/det(AQAᵀ).
   Check: Av = 0 gives AP = A, so Γ = {Pz : Az = 0} = Λ ∩ T⊥. dim(v⊥ ∩ ker A) = 14 − r = m. For a primitive sublattice T of Λ*, det(Λ ∩ T⊥) = det(T)·det(Λ) (standard; primitivity is exactly what makes the restriction map onto, as the proof says). The Gram matrix of T in the dual E-metric is AQAᵀ (item 2), so det(T)² = det(AQAᵀ). Squaring gives the display. CORRECT.
4. B_j, c_j, K_15. Restated: B_j = j²/(64(16−j)²), B_0 = 0, c_j = B_j − B_{j−1}, K_15 = ∏_{j=1}^{14} c_j. Recomputed exactly: value EQUAL to the paper; all c_j > 0; and B_j = 4(1/(16−j) − 1/16)², which is the quantity the prefix argument needs (item 5). CORRECT.
5. (analytic-prefix): Σ_{i≤j} t_i > B_j (1 ≤ j ≤ m) and t_{i+1} ≥ (3/4) t_i for the Gram–Schmidt lengths t_i of a KZ basis of Γ in the E-metric.
   - Ratio: b*_{i+1} + μ b*_i is the projection of the lattice vector b_{i+1} into the space where b*_i is shortest; replacing b_{i+1} by b_{i+1} + k b_i (k ∈ Z) gives |μ| ≤ 1/2 without changing any t; so t_{i+1} + μ² t_i ≥ t_i, i.e. t_{i+1} ≥ (3/4) t_i. CORRECT. FIX (wording only): the paper's one-line KZ description omits size-reduction; the inequality holds anyway by the k-shift above.
   - Prefix: lift b_1..b_j to z_i ∈ ker A; the torus of span(v, z_1..z_j) has, by [GK26, Lemma 3.3] with LRC(15−j), a point whose coordinate distances are ≥ 1/(16−j); Babai nearest-plane rounding in b_1..b_j has E-error ≤ (1/2)√(Σ_{i≤j} t_i); via E ⊆ P[-1,1]^15 this bounds the coordinate errors; if (1/2)√Σt ≤ 1/(16−j) − 1/16, i.e. Σt ≤ B_j (item 4), subtracting the lifts gives a time with all distances ≥ 1/16, contradicting the counterexample. Hence Σt > B_j. The logic is CORRECT given GAP-EXT-1; the torus point is GAP-EXT-2 ([GK26] Lemma 3.3 + LRC(m), m < 15, assumed known); the general method is GAP-EXT-3 ([Allikvere26] Prop 3.4, Lemma 3.5).
6. Lemma 3.2 (weak-product) and (analytic-ordinary-det). Restated: if d_{i+1} ≥ d_i/ρ, t_{i+1} ≥ ρ t_i, and all prefix sums of t dominate those of d, then ∏t ≥ ∏d.
   - Proof: deferred by the paper to App. A (Lemma app:lem:weak-product), which is stage 1 group 4. UNFINISHED here.
   - Use: ρ = 3/4; d_i = c_i needs c_{i+1}/c_i ≥ 4/3, and the minimum ratio is 3751/2349 ≈ 1.5969 > 4/3 (recomputed). Prefix sums Σ_{i≤j} c_i = B_j < Σ t (item 5). So (det_E Γ)² = ∏_{i≤m} t_i ≥ ∏_{i≤m} c_i. CORRECT conditional on the App. A proof.
7. Lemma 3.3 (analytic-center). Restated: if θ ∈ ker A has ‖θ_i‖ ≥ 1/16 + h_i (h_i > 0) and a² = min_{i<j} (h_i v_j + h_j v_i)²/(q_i v_j² + q_j v_i²), then Σ_{i≤m} t_i > 4a².
   Check: for y ⊥ v the support function of P∏[−h_i,h_i] is Σ h_i|y_i| and that of aE is a·√(yᵀQy). The set {y ⊥ v : Σ h_i|y_i| ≤ 1} is a polytope whose vertices lie on 2-coordinate edges; with v > 0 a point on such an edge is ⊥ v only with opposite signs, giving ±(v_j e_i − v_i e_j)/(h_i v_j + h_j v_i) (checked: ⊥ v and weighted ℓ1 norm 1). The convex function √(yᵀQy) is maximal at a vertex, where it equals √(q_i v_j² + q_j v_i²)/(h_i v_j + h_j v_i). So aE ⊆ P∏[−h,h] exactly for this a. Rounding Pθ in Γ (Pθ lies in span Γ since θ ∈ ker A) with Babai error ≤ (1/2)√Σt; if this were ≤ a, then error = Py with |y_i| ≤ h_i, so θ − z − y ∈ Rv has all coordinate distances ≥ 1/16, a contradiction. Hence (1/2)√Σt > a. CORRECT.

GAP-EXT LIST: 1 [Allikvere26] Lemmas 3.1–3.2 (E ⊆ P[-1,1]^15, det_E Λ = 1/(SF)); 2 [GK26] Lemma 3.3 + LRC(m) for m < 15; 3 [Allikvere26] Prop 3.4 and Lemma 3.5 (method of the prefix bound).
FIX LIST: item 5 wording (size-reduction not needed for t_{i+1} ≥ (3/4) t_i).
UNFINISHED: proof of Lemma 3.2 (App. A, stage 1 group 4).
Code: g1_check.py and its output g1_check.out in this folder.
END LETTER
