# Cross-lab hostile review (Claude Opus): z103 `notes/z103/FOURIER.md` at aef5b53c2

Reviewer: Claude Opus 5.5 (cross-lab). Assigned commit **aef5b53c2c17f96910bce559a4ab6583997e5a1a**. I reviewed `notes/z103/FOURIER.md`,
`scripts/z103_fourier.py` and `data/z103/fourier/checks.txt`, extracted with `git archive aef5b53c2` into `/tmp/z103rev`
together with `data/z58/screens`, the replay input. I applied the reviewing brief
`campaign-z86/REVIEW.md` and compared against `55d81981a:notes/z99/LIT_UPDATE.md` §§4,6A and
`55d81981a:data/z99/xreview/REVIEW_APERY_OPUS.md`. No master edits and no new research. At most one compute process ran at a time,
under `ulimit -v` ≤ 4 GB.

**Verdict: ACCEPT as METHOD-CX (STATUS delta: none), with no required mathematical fixes.** Every positive, negative and
computational claim I checked holds within its stated scope. The replay is byte-identical. The independent recomputation agrees on every decisive number.
Promotion as a scoped FRONTIER §6 line (one line, merged by root cause) is warranted. A STATUS row is not, because nothing here bears on
ES at every hard p. No CLAIMED proof or disproof of ES appears, and the note does not suggest one. Three optional clarity edits are listed in §8.

## 1. Setup and the identity (§1)
* For u,v|L|K with u+v=ct I checked on A=(p+t)/4 that 4/p−1/K=t/(pK)=(u+v)/(cpK). On I=(pt+1)/4 I checked 4/p−1/(pK)=t/K=(u+v)/(cK).
  The denominators are integral. The identity does not use primality of p, so the §6 composite screens are legitimate. All 285 composites and all
  other list entries are ≡1 (mod 4), which I checked, so `(n+t)//4` and `(nt+1)//4` are exact. ✔
* **μ and the cap.** On a miss we have S∩−S=∅ and ‖f‖²=2D. The atom bound is (2D)²/(2D|G|)=D/h, the same as z99's 2D/φ(t). ✔
* **Original test = z99 §6A.** D M_B ≥ D_B J is the z99 inequality E|Σc(u)χ(u)|²≥D_i/D for c with Σc=1. The case Σc=0 is automatic
  because M_B is a moment matrix. The z99 corollary at prime occurrences is exactly the script's `base` test. At 3466849/43 both give 36/14 for the sum of
  real parts, and the maximum is 2.5. ✔
* **Leakage (PROVED).** D M_B equals Σ_{g∈H} x_g x_gᵀ, where x_g=(f(g̃u))_u (Gram/2, pairing ±g̃). Classes in A_{L/B} give all ones. For B>1 these
  are never isolated, because 1 and B are two distinct divisors. Isolated classes give e_u e_uᵀ, and everything else is PSD. A class counted in
  N_u cannot also lie in A_{L/B}, so nothing is counted twice. ✔
* **(1).** For B=q the matrix is exactly [[D, Σε_g],[Σε_g, D]], with ε_g=±1 over the H_q overlap classes, and at least D_q of these are +1.
  So 2D_q−H_q ≤ D·Eχ(q) ≤ H_q. Eχ(q) is real because f is real. Both endpoints also follow from the leakage PSD form with N_1=N_q=D−H_q. ✔
* **Duality.** The relaxation sets M_B(μ) to the moments of an arbitrary capped μ, which may be complex Hermitian. The affine image of the capped simplex is compact
  and the product of Hermitian PSD cones is closed and self-dual, so strict separation yields W_B ⪰ 0 with a negative maximum. The greedy fill to cap
  D/h is the correct maximiser of a linear functional over the capped simplex. ✔ "No common measure across rows" is respected throughout. ✔

## 2. §2 false negative before the full block (PROVED; checked line by line)
* **Cube.** Relations with entries in [−1,1] are constant vectors, so only the opposite corners are identified and D=2^s−1. The full window really is
  a hit (∏g_i=−1). Every proper subbox truly misses, because an opposite pair would need ε−ε′=±𝟙 while an omitted coordinate is 0 on both sides. ✔
* **Density.** Under U, E_Uχ(y)=[y=1]−[y=−1], and g_i≠±1. The density has mean 1, it is positive iff 2s≤D, and the cap holds iff 1+2s/D≤D. ✔
* **Moments.** For v supported on a proper block, v±e_i is constant only when (c=0, v=∓e_i), which gives the +1 cube edges, or when (c=±1, b=s−1, i omitted),
  which gives the single −1 edge between the all-zero and all-one block vertices. The [−2,2] promise covers every exponent that arises. ✔
* **PSD.** The extra edge E satisfies E ⪯ Id, so D·Id+Adj−δE ⪰ (D−δ)Id+Adj ⪰ (D+b−δ)P, because the complement eigenvalue is D−δ−b ≥ 0.
  Then (D+b−δ) ≥ 2^s holds iff b−δ ≥ 1, which is true for s≥3. Also D_B=2^{s−b}. ✔
* **Realisation.** With base 5, the digits after subtracting e_s lie in [−4,4], and |Σa_i5^{i−1}| ≤ 5^{s−1}−1 < h. Balanced-digit uniqueness then gives
  the promise. Dirichlet and CRT apply because the l_i are >7 and coprime to 840. ✔ The note correctly says that this fixes only a subbox of A.
* **p=8089, t=59 (replayed independently).** p is prime, p≡529 (840), and A=3·7·97. I reconstructed the §2 density on the 29 odd characters mod 59:
  its minimum is 0.244 and its maximum atom is 0.195·D/h. On **all six proper blocks** the smallest eigenvalue of 7M_B−D_BJ is ≥0: it is 0 on the singletons
  and 0.438 on the pairs. So every proper original test is feasible jointly. Leakage pins E Re χ(q)=4/7 at each of the three axes, and 12/7 > 3/2 = max Σcos
  for product −1. The 3/2 bound is proved correctly: 2z−(2z²−1) ≤ 3/2. The odd maximum is 1.269. The window is a genuine hit: 21+97=2·59. ✔
* Scope check: for general s, leakage at the cube pins E Re χ(g_i)=2^{s−1}/D (H_q=D_q). The sharp maximum s·cos(π/s) exceeds this for s≥4, so leakage separates
  only small cases like this one. That is consistent with §3, and the note claims nothing more.

## 3. §3 small projections fooled after leakage (PROVED; checked line by line)
* **Promise.** With base 9 and h>9^{s−1}, the digits after subtraction lie in [−8,8], and |Σ| ≤ 9^{s−1}−1 < h. This covers the exponents in [−4,4] that the P-expansion needs. ✔
* **m_v estimate.** The c=0 pairs (ε,ε+v) give 2^{s−k} *distinct* classes, since a duplicate would force ε∈{0,𝟙} with both ε±v binary, hence v=0. A
  nonzero c requires all v_i of one sign, gives at most 2^k pairs, and at most one sign is possible. Also 2^{s−k}/D−2^{−k}=2^{−k}/D. So
  |m_v−2^{−k}| ≤ (2^k+1)/D. ✔
* **P.** P(cos)=1+1.3c−0.4c³ is increasing on [−1,1], with range [1/10,19/10]. ✔
* **J and J⁻¹.** The coordinatewise 3×3 factor is [[1,0,0],[½,1,0],[½,0,1]]. T is down-closed under "extends", so the restricted inverse is the restricted
  tensor inverse with ½→−½. The row sums are (3/2)^k ≤ 2^b. ✔
* **Group error.** Only constant frequencies c𝟙, c∈[−4,4]∖{0}, survive. Their coefficient is ≤ ½ on each of at least s−2b=18b coordinates outside both supports and ≤1
  elsewhere, which gives ≤8·2^{−18b}. ✔ For |T|, using x=1/40 gives 40^b·1.05^{20b} ≤ (40e)^b ≤ 2^{7b}. ✔ The Neumann bound 8·2^{−10b}<½ gives
  ‖Q⁻¹‖ ≤ 2^{b+1}. ✔ I checked ‖m−Q_{·0}‖ ≤ (2^b+1)/D + 8·2^{−18b} ≤ 10·2^{−18b}, which gives ‖c‖ ≤ 20·2^{−17b}. ✔
* **Reality and symmetry.** U is invariant under conjugation and P has real coefficients, so Q is real. Uniqueness gives c_{−r}=c_r, and
  F_{−r}=conj F_r on the torus, so ρ is real. ✔ |F_r| ≤ 10^b F_0, and the perturbation is ≤ 20(10/1024)^b F_0 < F_0/5 because 0.1953<0.2. The cap
  (6/5)1.9^{20b} < 2^{20b}−1 holds, and the mass is m_0=1. ✔
* **Consequence.** Every block of ≤b axes has D M_B equal to the unsigned projective Gram, and the row proof gives leakage. This includes the upper endpoint of
  (1) and arbitrary weights, since the measure is common. The axis-inversion reindexing is a permutation P M Pᵀ (no phase is even needed). ✔
* **Projection guard.** For composite t=3·∏q_j with q_j≡1 (44), the 3-component fixes a representative. The relation digits satisfy e_j−e_s ≡ 0 (11) with
  |·| ≤ 8, so they are equal. The ratio digits lie in [−2,2], and 3d mod 11 for d∈{±1,±2} leaves this set, so the ratio set contains no nontrivial subgroup of H. ✔
* **Trivial detector and its removal.** The trivial detector is correct: an odd D gives a fixed class of u↦L/u. On a miss that forces L≡u², which contradicts (L/t)=−1.
  The removal is also correct. The spare axis y=−w (w of order 11) has Jacobi −1, and D doubles as a Cartesian product. Conditioned on global oddness,
  χ_new(w) is uniform and independent, by cyclic CRT in (ℤ/q_new)^× with 44|q_new−1. The law of the old z_i is unchanged, because only E z^w=[w const](−1)^c
  is used. The factor 1+Re z_new has first moment ½ and matches the {1,w} factor, and the cap doubles. ✔
* **Numerical toy (sanity only, not a proof check).** This was s=6, b=1, base 9 at t=118127, which is *below* the proof's s=20b. The
  moment equations (2) are solved exactly (error 4e−17), and the mass is 1. Each singleton sits at the leakage endpoint, D·E Re=H_q=D_q=32. The cap holds at
  0.74·D. However ρ dips to −0.0035 at some characters. This is expected, because the proof's margins need s ≥ 20b, so the toy neither confirms nor
  refutes the positivity constant. A first launch of this optional toy started from t≡1 (mod 4) with a +4 step, which looped. It was killed
  and rerun after the start was fixed to ≡3 (mod 4) and the congruence asserted. This affected none of the main checks.

## 4. §4 positive tests (computations replayed independently)
* **102001, t=31, A=2²·7·911.** I recomputed from raw residues, without logs: D=10, D_q=(7,7,6,6), H_q=(7,7,9,8). The claimed measure (13/40 at ±11, 7/20
  at 15, base 3) passes every original singleton: E Re = .551, .551, .282, .286 against the required .4, .4, .2, .2. The cap is 2/3. The leakage requirement is 2.1
  and the odd maximum is 2.000. The logs 24,24,28,19 mod 30 contain no ≤2-occurrence signed product equal to −1. The actual hits are 7+2·911 and 14+4·911
  ≡ 0 (31), which use three occurrences, so the certificate is sound. ✔
* **Shared label.** Reciprocity gives (q/t)=(q/p) on both charts, and q=2 works mod 8. The cross-type divisor tu−1 is correct. ✔
* **Two-row stress test.** Checked by sympy `isprime` and independently by the script's Lucas test: p ≡ 841 (1680), 4·73⁵·193³ | p+127,
  16·73 | 23p+1, and 127·23−1 = 40·73. In the A row (D=18, deletions 17 and 14), the weights 5:1 give a maximum of 4.8642 < 5 and the equal-weight test fails.
  In the I row on the rejected lift −4 (D=5), the weights 5:2 give 3.3868 < 3.4, a tight but strict margin that the script brackets over ℚ. The "Why optimize" mixtures are
  correct: (.826,.733) with j=1 > .955, and (.415,.654), (.841,−.416) with mass exactly at the 5/11 cap. Both private-bit boxes are genuine misses, which I checked by
  brute force (D=18 miss; {1,2,4,8,16} mod 23 miss). The i−4j argument is correct. ✔
* **Actual labels (see optional fix 1).** For every p in this family σ_73=(73/p)=(p/73)=(−127/73)=+1 is **forced by the defining congruence**
  (for the specific p I computed (73/p)=+1, (193/p)=−1, (2/p)=+1). So the "rejected σ=+" of row A *is* the actual arithmetic: A_127 is a genuine hit by
  73⁴·193 ≡ −1 (127). The actual I_23 subbox is a miss. The note's "Hostile reading" already says the power identity pays for the actual signs, and that
  label propagation cannot beat the separate systems. I agree with that reading. In particular the product-of-feasible-sets argument is correct, so the
  two-row table is a correctness stress test of the clause rule, not leverage. This is honestly scoped.

## 5. §5 cross-level inequality (PROVED; checked)
* For t′=mt with m≡1 (4), we have t′≡3 (4) and K′−K=t(m−1)/4. gcd(t,K)=1 gives C=gcd(K,(m−1)/4). π is onto, kernel size e, and the kernel avoids −1, so the fibre of
  H′→H also has size e. ✔
* **Same sign on R.** For a|C we have a|K. And K′/a ≡ K/a (mod t) with K/a|K, so both lifts agree. Every other class in A′∩π⁻¹A_K contributes ±2. So the inner product is
  ≥ 2(2|R|−W). By Plancherel, \widehat{f∘π} is supported on inflated characters with value e·f̂. Cauchy–Schwarz normalisation gives exactly
  2√(eDD′)Σ√(μμ′). Hence (3). √(xy) is jointly concave, so the feasible set is convex. ✔
* **p=73, 3→27 (replayed).** D=1, D′=3, e=9, C=1, |R|=2, W=3, so μ′(inflated) ≥ 1/27. 5 has order 18 and the true μ′=(1+2x)²/27 attains exactly 1/27
  at z=−1. The substitute ν′=(1+x)(1+4x²)/27 is 0 there. It is nonnegative, its maximum atom is .3256 < 1/3, and it preserves the moments |j|≤2 (z^{j±3} never hits 9ℤ). So it
  passes every single-row test at 27, yet it violates (3). The claim "cut, not infeasibility" is exactly right. ✔
* The "price" remarks (|R| ≤ 2τ((m−1)/4), e ≥ φ(m)) are correct.

## 6. §6 replay, controls and screens
* `(ulimit -v 900000; timeout 25 uv run … scripts/z103_fourier.py) | diff -u data/z103/fourier/checks.txt -` gives an **empty diff** (32 lines, <1 s).
* **Rounding audit.** cos(πa/h) ≤ cos(3.14159265a/h) because cos decreases on [0,π]. The degree-20 alternating partial sum is an upper bound on [0,π] because the terms decrease
  (π²<12). The ceiling at 10⁻⁸ goes outward, and the lower bounds are taken as −upper(h−a). Odd j ∈ [1,h] covers all odd characters up to conjugation (h is odd). The `base` and `leak`
  inequalities are strict, so every `base`/`leak` tag is a sound certificate that the window contains a hit (hence ES for that n). ✔
* **Independent replay.** My checker builds row data from raw divisor residues, with no logs, and uses float maxima. It agrees on D, D_q and H_q and on the separation status at
  3466849/43, 8089/59 (base no, leak yes), 102001/31 (base no, leak yes) and both stress rows. In each separated window it also confirms an actual opposite pair by
  brute force.
* **F1 control.** For n=m² every coprime-row divisor has Jacobi +1 mod t, so the miss is genuine and the tests *must* stay open. The script asserts this for
  nine squares. This is a good soundness control. ✔ The F2, F3 and F4 counts match the checks file. They are restricted-zero rescues of ordinary ES, not uniform coverage,
  as the note states.

## 7. Comparison with z99 LIT_UPDATE §6A
z103 strictly refines z99's deletion test: it adds the overlap/leakage diagonal (H_q in place of D, plus an exact upper bound), PSD duality, the
proper-block false negatives (§2, §3) and the cross-level affinity (§5). It contradicts nothing in z99. z99's Opus review remark that 3466849 already
shows D≠|S| still applies, and z103 does not use 3466849 as leverage. The brief's decisive test ("constructive leverage beyond checking a known
paying pair") is **not** met, and the note says so: §4 Hostile reading and §6 Decision. So triage METHOD-CX / no STATUS delta is correct.

## 8. Fixes
**Required:** none.
**Optional:**
1. §4 two-row table: state that σ_73=+1 is forced by p≡−127 (73⁵), that A_127 is therefore an actual hit and that I_23 is an actual miss. This stops a reader from taking
   "impossible to evade with one shared label" as evidence about unknown arithmetic.
2. §2: add one clause saying leakage pins E Re χ(g_i)=2^{s−1}/D on the cube, so the 8089 separation is special to s=3 (s cos(π/s) exceeds this for s≥4).
   This is consistent with §3 but would preempt over-reading §0.
3. §0 Review field: add this file.

## 9. Not checked
* The FRONTIER/STATUS placement wording (no export diff exists yet), and z84 `BUDGET_MULTI.md` §2 beyond the subgroup-containment claim used in the guard.
* The §3 realisation for real b≥1, i.e. s ≥ 20, t with h > 9^{19}. I checked it on paper only. The toy above is below the proof's range.
* The full per-n output for the 285 composites and 38 𝔊* zeros. I checked them only through the byte-identical replay, not through my independent checker (which covers the worked
  examples and the stress rows).

No provider, auth or quota error occurred. STOP was absent at the start and at the end.
