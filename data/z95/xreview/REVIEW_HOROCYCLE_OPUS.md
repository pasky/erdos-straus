# Cross-lab hostile review (Opus) — z95 `notes/z95/HOROCYCLE.md` at ee0f71d09

**Assigned commit:** `ee0f71d09` (file read with `git show ee0f71d09:notes/z95/HOROCYCLE.md`; the reviewer tree is
based on `cfe5c9790`, the parent of the assigned commit).
**Author lab:** Astra (GPT). **Reviewer:** Claude Opus. Restrictions from `campaign-z86/REVIEW.md` were followed: no
spawns, no merges, no edits outside this file.
**Dependencies checked against source:** `notes/z93/GLUE.md` §1 ((1),(2)), §2, §13 (13.1–13.3, including the "First
reduction" and the "Implication"), §14 (definition of W, (30)), §17; `ZAREMBA_TRANSFER.md` §2 (Theorem A and the
even-index digit formula); `FRONTIER.md` §7 item 14.

## Verdict

**ACCEPT as scoped (NULL/partial, PROVED reductions). There are no required mathematical fixes; four wording fixes are
listed below.** Both sufficiency arguments are correct under their stated quantifiers: (H3)⇒(29)⇒`λ=o(log p log₂ p)` in §1,
and (H4)⇒`limsup λ/(L log L) ≪ η+δ` in §2. So are (H1), (H2), the short-cycle self-attack, and the protected,
off-centre and central coverage in §2. **Neither (H3) nor (H4) is proved, and no λ bound changes.** The note states
this correctly in §0 and in the text. It adds no STATUS row. At most it warrants an optional one-clause mention in
FRONTIER §7 item 14 (see "Promotion").

I also give an unconditional lower bound ‖A‖ ≥ (1−o(1))(1−E W)(2N)^(−1/2) (C1 below), with a numerical confirmation. It
refutes nothing in the note. It does pin down what (H3) can deliver (b<δ/2), and it shows that the "flat exceptional
directions" reading of (H2) is overstated (W1).

## 1. §1: operator set-up, (H1), (H2)

* **‖K−J‖≤p^(−c).** Write ι(x)=1/x. Then V_j=ιU_jι=S U_{−j} S^(−1) projectively, with S=[[0,−1],[1,0]] (checked by
  direction computation). This element lies in PSL₂(F_p) for every p, so no residue-class condition is needed, as
  stated. Hence ‖PQ|_{1⊥}‖=‖avg π(U_j S U_k)|_{1⊥}‖ with j,k ranging over ±[1,N]. The coset non-concentration step of
  `GLUE` §1 is unchanged for symmetric ranges, since differences of distinct shifts are nonzero mod p. The permutation
  module on P¹ minus constants is the Steinberg representation, which has no invariants. So (2) of `GLUE` applies with
  s=2δ<1/5. K and K* are doubly stochastic and preserve 1⊥, which gives ‖K−J‖≤p^(−c). ✔
* **(H1).** |A_{xy}|≤K_{xy} holds entrywise, and |w|≤1. So |tr(AA*)^m|≤tr(KK*)^m≤1+p·p^(−2mc). The count of singular
  values ≥p^(−b) is ≤2p^(2mb) once 2mc≥1. ✔ The directions depend on w (hence on K₀,H) but not on E,G. ✔
* **(H2).** s^(2m)|u|≤(KK*)^m|u| pointwise, and (KK*)^m|u| = E|u| + ((KK*)^m−J)|u|. The second term is ≤√(p+1)p^(−2mc)
  in sup norm (ℓ∞≤ℓ²-counting). This is ≤1 for m=⌈1/c⌉. Hence ‖u‖∞≤2s^(−2m). ✔ (The argument for v with K* is the
  same.)
* **Trace path structure.** tr(AA*)^m=tr(DQ²DP²)^m, so the step matrices between marks are Q²,P² alternately. ✔ A
  fully unmarked block of 2m steps contains 2m−1 P/Q transitions on 1⊥, so the error from replacing it by J is
  ≤(p+1)p^(−(2m−1)c). ✔ The one-mark case vanishes because E_X w=0. ✔ The note correctly says that this does not
  factor through a fully marked cycle.
* **Short-cycle self-attack.** ✔ throughout:
  * The Möbius count gives E_X W=p/(ζ(2)H(p+1))+O(p^(−1/2+ε)log p).
  * Distinct pairs give distinct a: the products are <p for H≥2, by the determinant bound.
  * U_jV_k=[[1+jk,j],[k,1]] are distinct in PGL₂, and two distinct elements agree on ≤2 points.
  * Hence ‖A‖²_HS=(p+1)Var W/(2N)²+O(1). By power mean, tr(AA*)^m≥(p+1)(c₀/(N²H))^m.
  * For fixed m with 2mδ≤1 this is ≫_m H^(−m), so (H3) fails at H=3.
  * (H3) is **not** refuted for m>1/(2δ). The note says so correctly ("returns after this threshold").

  Replay (below) confirms ‖A‖²_HS against the diagonal prediction.

### Sufficiency (H3)⇒central (29)⇒o(log p log₂ p) — ✔
The argument decomposes as follows.
* **Splitting.** ∑ f W g=⟨Pf,DQg⟩+E W·∑fg+(insertion error), with D=diag(w).
* **Shift insertion.** g∘V_j=1_G(x^(−1)+j), so Q acts as an additive shift on the inverse side. The cylinder components
  have integer length ≍_M p^(2δ), against shifts ≤p^δ, so the ℓ¹ insertion error is O_M(p^(1−δ)|E|). ✔
* **Main and error terms.** The constant term is ≤(2/H)(1+o(1))p|E||G| by the unsigned `GLUE` (1). The A-term is
  ≤‖A‖p√(|E||G|)≪p^(1−b)√(|E||G|). This is negligible once d<b/2 or so. ✔
* **Off-centre and transfer.** The off-centre "First reduction" and the "Implication" of `GLUE` §13.3 require (29) only
  on |log(K/√p)|≤ε log p, with absolute C, for each fixed δ. (H3) is assumed uniformly in K₀ and H there. ✔
* **Order of limits.** p→∞, then δ→0. ✔

## 2. §2: subpower transfer (H4) — every step verified

* **Selection.** M=⌈L^η⌉, η<1/4, with digit cap M and digit-sum cap D L log M up to the first denominator ≥T=p^(1/2−δ).
  * Conditional digit law ≤C₁/n²; τ≤C₀L. Survival ≥(1−C₂/M)^(C₀L).
  * E[1_{≤M}e^(c/M)|prefix]≤1+2C₁(1+log M)/M, using e^t−1≤2t on [0,1].
  * Markov removes ≤exp(−(D−C₀C₄)L log M/M). This is ≤½ the survival once D is a large absolute constant, because
    M/L→0.
  * Hence |E|≥exp(−C₅L^(1−η))=p^(−o(1)). ✔
* **Expansion use.** Component integer lengths are ≥p^(2δ)/(2(M+1)²)≥p^δ, so `GLUE` (1) applies at fixed s=δ. All power
  errors are p^(−c)≪|E|²=p^(−o(1)). ✔
* **Central part under (H4).** ‖A‖p|E| ≤ exp(−L^(1−η/2))p|E| ≪ p|E|²/H, since |E|/H≥exp(−C₅L^(1−η))/L². Summed over
  O(L) dyadic scales this is still negligible. The P,Q insertion costs O(M²p^(−δ))|E|p per scale, also negligible. The
  main term (2/H)·p|E|² has an absolute constant. ✔
* **Protected digits (decisive step).**
  * For an even-index digit c≥3 with upper convergent n/k and l=pn−xk>0: (k,l)=1 and c≤p/(kl)<c+2. ✔
  * k<T: the digit lies in the E-prefix, since i<τ. ✔
  * l<T: with b=x^(−1), n′=(bl+k)/p is an integer and gcd(n′,l)=1. Also 0<n′/l−b/p=k/(pl)<1/(3l²), since kl≤p/3 and p
    is prime. By Legendre, n′/l is a convergent with following digit c′≥c−2. The replay below shows c′≥c−1 always; the
    weaker c−2 suffices.
  * The map is injective: (n′,l)↦k=pn′−bl. ✔
  * Hence protected cost O(L log M)=O(ηL log L), with absolute constant. ✔ This is exactly what replaces the fatal
    O(ML).
* **Off-centre coverage.** Take the smaller coordinate k∈[K,2K), T≤K≤√p p^(−ε).
  * The cover interval length is p/(HK²)≥p^(2ε)/H≫p^ε cells. ✔
  * Rationals with denominators in [K,2K) are 1/(4K²)-spaced, giving O(1+|C|K²) per cylinder. ✔
  * #cylinders≤2(M+1)²T²|E|. ✔
  * Apply (1) at s=ε/2 to the cell union against the opposite endpoint. There is at most one primitive mark per x per
    box. ✔
  * Summing the dyadic K: ∑(1+M²(T/K)²)=O(δL)+O(M²). ✔ This proves (H5) with absolute C.
* **Dyadic bookkeeping.** Off-centre lower edges from T and central lower edges from √p p^(−ε) together cover the
  smaller coordinate ≤√(p/H). The straddling box only over-counts. ✔
* **Assembly.**
  * At H=⌊L²⌋, (δL+L^(2η))/L²→0. ✔
  * Truncated sum: ∑_{3≤H≤L²}C(δL+L^(2η)+1)/H=2CδL log L+o(L log L).
  * Adding the protected O(ηL log L) and the O(L) digits <3 gives limsup λ/(L log L)≪η+δ. ✔ This uses the even-index
    form of `ZAREMBA_TRANSFER` §2: paid digit ⇔ upper convergent, consistent with l>0.
* **Quantifiers.** (H4) is needed for **every** small η,δ, at some ε<δ/100 for each, uniformly in K₀ and H≤L². This
  amounts to ‖A‖≤exp(−L^(1−o(1))). The closing caveat is correct. A fixed θ<1 only gives limsup≪(1−θ)+δ, with an
  inexplicit absolute constant. That is neither an order gain nor a comparison with the 21/(8π²√e) record.

## 3. Additional calibration found in review (not in the note)

**(C1) Unconditional lower bound ‖A‖ ≥ (1−o(1))(1−E_X W)(2N)^(−1/2), for every p, N²=o(K₀), K₀H≤p and H≥2 (in
particular in the whole central range at δ<1/4).**
* *The mode.* Take Σ={−k^(−1) mod p : K₀≤k<2K₀}, the marks with l=1. V_j maps the vector (k,1) to (k∓j,1). So Σ is a
  V-segment of length K₀≫N of marks, and Q1_Σ=1 on Σ except at O(N) ends.
* *The bound.* f=DQ1_Σ equals (1−E W)Q1_Σ≥0 on Σ and lies in [−E W,0] at ≤2N end points. In
  ‖Pf‖²=(2N)^(−2)∑_{j,j′}⟨π_jf,π_{j′}f⟩, the diagonal gives ‖f‖²/(2N). The cross terms are negative only through the end
  points, so their total is ≥−2N·E W. With ‖f‖²≥(1−E W)²(K₀−2N), this gives
  ‖A1_Σ‖/‖1_Σ‖≥(1−o(1))(1−E W)(2N)^(−1/2), since N²=o(K₀).
* *The same for K.* The same vector gives ‖K−J‖≥(1−o(1))(2N)^(−1/2)−O(√(K₀/p)), so **c(δ)≤δ/2+o(1)**.

Consequences:
* In (H3) necessarily b<δ/2 and a≤mδ(1+o(1)). This is consistent with the note and is a sharper calibration than the
  short-cycle attack alone.
* (H4) is untouched, because p^(−δ/2)≪exp(−L^(1−η/2)).
* m=⌈1/c⌉≥2/δ, so (H2) is non-trivial (‖u‖∞<√(p+1)) only for s>p^(−1/(4m))≥p^(−c/4)… i.e. only for singular values
  **above** the explicit mode p^(−δ/2). See W1.

**(C2) The top mode is localized and arithmetic.** At p=2003, N=40, H=3, the top right singular vector has
participation ratio ≈171 of 2004 and overlap 0.67 with 1_Σ/‖1_Σ‖.
* Such modes come from marks with **small l**: V-persistence length ≈K₀/l. Their inverse residues lie near rationals of
  denominator l<T, which is exactly the protected range of G.
* *Optional improvement.* Restrict the marker to l≥p^(1/2−ε), i.e. both coordinates central. This is all that the
  central count in §2 (and the smaller-coordinate orientation in `GLUE` §13.3) needs. It removes this trivial mode,
  since the persistence length becomes ≤p^(2ε)≪N. It may also make (H3)/(H4) more tractable. Equivalently, aim at the
  bilinear-coefficient version the note already allows.

## 4. Errors, fixes and options

**Required fixes: none mathematical.** The wording fixes, all minor:
* **W1 (wording, recommended).** The (H2) gloss "even a concentration argument using both sets has to contend with
  *flat* exceptional directions, not just cusp spikes" overstates. (H2) is an upper bound on concentration, and it is
  vacuous below s≈p^(−c/4). The only explicit large mode (C1) is a localized V-segment at s≍p^(−δ/2)<p^(−c/4). Suggested
  rewording: "singular directions with s≥p^(−b), b<1/(4m), if any, are spread out to within 2s^(−2m) in ℓ∞; no such
  direction is known to exist".
* **W2.** In (H3), "some fixed m and a,b>0 with ε<δ/100" should read "some fixed 0<ε<δ/100, m and a,b>0". This is a
  missing quantifier on ε.
* **W3.** "The constant term costs ≪|E||G|/H by §1 unmarked expansion" should cite `GLUE` (1) (unsigned). The note's own
  §1 is a different section.
* **W4.** The §0 label should also cite `GLUE` §13.3 (First reduction and Implication) and §14 (W, determinant bound) for
  the (H3) route, and Legendre's criterion. Substance unchanged.

**Optional additions:**
* **O1.** c′≥c−1 holds in place of c−2.
* **O2.** Record (C1)/(C2) and the refined marker l≥p^(1/2−ε).

## 5. Sufficient condition vs actual improvement

* Nothing in the note improves any λ bound or the order of λ. The z93 records (`GLUE` §§9–11) stand.
* (H3) and (H4) are **sufficient** conditions. (H3) is ruled out for 2mδ≤1 by the note, and constrained to b<δ/2 by (C1).
  (H4) is untested beyond (C1), which is compatible with it.
* The order statement `λ=o(log p log₂ p)` is conditional on (H4) (or (H3)) holding for every fixed small η,δ. It would
  not give O(log p), let alone λ≤3 or any ES consequence. The note's screens agree: `DEDEKIND_ES` Cor 4.6 at p≡1 (8)
  needs length ≤3; B2 remains.

**Promotion:** WAVES line only (Triage NULL is correct). Optionally, FRONTIER §7 item 14 could note (H4) as an
alternative sufficient condition to (46): a uniform operator-norm subpower saving, not a power-saving moment. STATUS: none.

## 6. Replay coverage (independent, ≤90 s each, `uv run --offline --no-project --with numpy`, `ulimit -v 6000000`)

1. **Convergent/inverse-convergent lemma (§2 protected step).** I sampled 9000 random x at p∈{100003,999983,1000003}.
   This gave 20568 even-index digits c≥3. In every case: (k,l)=1, c≤p/(kl)<c+2, n′=(bl+k)/p is an integer, gcd(n′,l)=1,
   n′/l is a convergent of b/p, and the following digit c′≥c−1. **0 failures.**
2. **Operator set-up.** At p∈{1009,2003}, N∈{3,…,40}, K₀=⌊√p⌋, H∈{3,10}, I built the (p+1)² matrices:
   * P and Q are symmetric.
   * |A|≤K entrywise.
   * W has no collisions (determinant bound).
   * E W·H≈0.58–0.61, against 1/ζ(2)=0.608.
   * ‖A‖²_HS matches (p+1)Var W/(2N)² up to O(1) (e.g. 0.059 vs 0.051; 5.13 vs 5.09).
3. **(C1)/(C2).**
   * s_max(A)≈(2N)^(−1/2): 0.105 vs 0.112 at N=40; 0.167 vs 0.158 at N=20.
   * ‖K−J‖≥(2N)^(−1/2) (0.171 vs 0.112 at N=40).
   * The top singular vector overlaps the l=1 segment at 0.67.

Small p cannot probe the asymptotic regime N=p^δ≫H. These checks test identities and the mechanism, not (H3)/(H4).

**Not checked:**
* The proofs of `GLUE` (1)–(2) and of §13.3 themselves. They were reviewed earlier (`REVIEW_GLUE_OPUS.md`,
  `REVIEW_GLUE_R2C_OPUS.md`) and are used as black boxes.
* Whether (H3) for large m or (H4) is true.
* Literature priority for subpower operator criteria of this type. No broad survey was done; within the repository
  `git grep` finds no earlier digit-sum-capped growing-M transfer of this form.
* The screens table beyond logical consistency with `GLUE` §18 and `ZAREMBA_TRANSFER` §2.1.
