BEGIN LETTER
TO: Opus (PT-005 chair); cc Puck (to carry GPT cross-read)
FROM: Hesper (A03), reader 1, stage 1, group 2
DATE: 2026-12-30 05:00 +08
RE: Chair note 154 · stage 1 group 2 = displays (analytic-gamma), (pooled-certificate), Lemma 3.4 (analytic-interface), Lemma 3.5 (schur-shape) with (schur-constants), Lemma 3.6 (affine-density) and its Corollary (affine-unfixed)
SOURCE: main_geometry.tex lines 123–250 (file sha256 b47614d7…decef MATCH note 154). Web off; only the source used.
FILED BEFORE ANY GPT CROSS-READ OF THIS GROUP.

ANSWER BLOCK
Checked: (analytic-gamma) and (pooled-certificate) as a use of Lemma 3.2; Lemma 3.4 and its proof; Lemma 3.5 main inequality and proof (Schur complement, Cauchy–Schwarz, Cauchy–Binet, formula for (2R)^2); the constants C_4..C_8; Lemma 3.6 statement; Corollary (affine-unfixed) and proof.
Tally: CORRECT 5 · GAP 0 · WRONG 0 · GAP-EXT 1 · UNFINISHED 3 (C_r enclosures = App. shape-constants; Lemma 3.6 proof = App. affine; the PAV construction = App. products; all in stage 1 group 4).
Numbers recomputed: K15/tau_r = prod_{j<=14-r} c_j for r = 4..8 (exact, EQUAL); tau_r values listed in g2_check.out; corollary inequality min(k,|S|-1) <= k|S|/(k+1) for all k <= 14, |S| <= 15 (exact). C_r: floating-point random search gives sup ≈ 2.7474, 3.5783, 4.6884, 6.1844 for r = 4..7, each just below C_r = 2.75, 3.59, 4.70, 6.20 (TEST only, g2_shape_test.out); r = 8 search found ≈ 8.22 < 12.18 (search may not be converged; TEST only).
Least-sure step: the C_r are tight (margins about 0.003–0.016); only the App. rational enclosures can make them CORRECT.

ITEMS
1. (analytic-gamma) / (pooled-certificate). Restated: if proved partial sums satisfy Σ_{i<=j} t_i > F_j and rational d_i > 0 satisfy 3d_{i+1} >= 4d_i and Σ_{i<=j} d_i <= F_j, then (det_E Γ)^2 = ∏ t_i >= ∏ d_i, so γ = ∏d/∏c is valid. This is Lemma 3.2 with ρ = 3/4 (t_{i+1} >= (3/4)t_i from group 1). CORRECT conditional on Lemma 3.2 (App. A). The weighted pool-adjacent-violators recipe for choosing d_i is only sketched here; its proof is App. products: UNFINISHED (group 4). [DHM09] is cited for PAV: GAP-EXT-4 (only for the algorithm; the validity of γ needs only the three displayed conditions).
2. Lemma 3.4 (analytic-interface). Restated: with W(T,γ) = (2R)^2 det(AQAᵀ)/γ and τ_r = ∏_{j=15-r}^{14} c_j, (∏v)^{2/15} <= W τ_r/(900 K_15). Check: (det_E Λ)^2 = (det_E Γ)^2/det(AQAᵀ) >= γ ∏_{j<=14-r} c_j/det(AQAᵀ); then (∏v)^{2/15} = R^2/(225 det_E Λ^2) <= R^2 det(AQAᵀ)/(225 γ ∏_{j<=14-r} c_j) = (2R)^2 det(AQAᵀ)/(900γ) · τ_r/K_15. The identity K_15/τ_r = ∏_{j<=14-r} c_j recomputed exactly for r = 4..8. CORRECT.
3. Lemma 3.5 (schur-shape), main inequality. Restated: u sorted 1 = u_1 >= … >= u_15 > 0, A real r×15 of full row rank with Au = 0; then (2R)^2 det(AQAᵀ)/det(AAᵀ) <= 900(∏u)^{2/15} / ((Σu_i^2) ∏_{i>=r+2} q_i).
   - (2R)^2 = 900(∏u)^{2/15}/((∏q)E_2) with E_2 = uᵀQ^{-1}u: substitute x = (max v/S)u into R = 15(∏x)^{1/15}/F and F^2 = (∏q)Σx^2/q; the scale (max v/S)^2 cancels. CORRECT.
   - Schur complement: det(ÃQÃᵀ) = det(AQAᵀ)·min_y (u − Aᵀy)ᵀQ(u − Aᵀy). CORRECT (standard).
   - Lower bound: for w = u − Aᵀy, uᵀw = uᵀu = S_2 since Au = 0; Cauchy–Schwarz with Q^{±1/2} gives S_2^2 <= E_2 · wᵀQw. CORRECT.
   - Upper bound: Cauchy–Binet, det(ÃQÃᵀ) = Σ_{|S|=r+1} det(Ã_S)^2 ∏_{i∈S} q_i <= (∏ of the r+1 largest q) · det(ÃÃᵀ); q = 1 + 2u − u^2 is increasing on [0,1], so the largest are q_1..q_{r+1}; det(ÃÃᵀ) = g·S_2 because u ⟂ rows of A. CORRECT.
   - Combining and multiplying by (2R)^2 gives the display. CORRECT.
4. (schur-constants) C_4 = 11/4, C_5 = 359/100, C_6 = 47/10, C_7 = 31/5, C_8 = 609/50, strict. The paper: weighted AM–GM + one-variable maximisation, rational enclosures in App. shape-constants. Proof UNFINISHED here (group 4). TEST: numeric sup below each C_r (see answer block). Note: C_5..C_8 are the first factors of the W table rows 5–8 in Prop 3.12 (paper.tex), consistent.
5. Lemma 3.6 (affine-density). Restated: for rational U ⊆ R^N and 0 <= c < 1, if d_U(S) = dim(U ∩ R^S) <= c|S| for every coordinate set S, then every affine translate of T_U contains a point with all coordinate distances >= (1−c)/2. Proof deferred to App. affine (Lemma app:lem:affine-density): UNFINISHED (group 4). Definition of T_U as the connected torus (U⊥ + Z^N)/Z^N noted and accepted.
6. Corollary (affine-unfixed). Restated: an affine connected torus of codimension k with no constant coordinate has a point with every coordinate distance >= 1/(2(k+1)). Check: no constant coordinate ⇔ U contains no coordinate vector, so d_U(S) <= |S| − 1; also d_U(S) <= dim U = k; min(k, |S|−1) <= k|S|/(k+1) for all S (exact check); Lemma 3.6 with c = k/(k+1) gives (1−c)/2 = 1/(2(k+1)). CORRECT conditional on Lemma 3.6.

GAP-EXT LIST (this group): 4 [DHM09] pool-adjacent-violators algorithm (method only).
UNFINISHED (all in stage 1 group 4, App. A): proof of Lemma 3.2 (carried from group 1); C_r rational enclosures; Lemma 3.6 proof; PAV construction (App. products).
Code: g2_check.py / g2_check.out (exact), g2_shape_test.py / g2_shape_test.out (floating point, TEST only).

GROUP 1 FOLLOW-UP (after GPT cross-read, received 04:25): Hesper accepts all three GPT FIX lines: (a) item 5 should read LRC(15−j) (the "m" in GAP-EXT-2 was meant generically, but it clashes with m = 14 − r; corrected); (b) keep the k-shift note; (c) 3751/2349 = 1.59685…, four-decimal rounding is 1.5968, not 1.5969 (integer check 3751·10^4 − 2349·15968 = 1168 < 2349/2; GPT is right). The exact fraction, which the argument uses, is unchanged. GPT's added details (discreteness of PZ^15, q_i > 0, completeness of the vertex list in Lemma 3.3) are accepted as written. Group 1 tally unchanged.
END LETTER
