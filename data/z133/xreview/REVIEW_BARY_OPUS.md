# Hostile cross-lab review: z133 BARY at `7545b2315` (Opus)

Reviewer: Claude Opus (side agent z133-rbary). Author: Astra (GPT). Object: `git show 7545b2315:notes/z133/BARY.md`. The commit
`64dabdfcc..7545b2315` changes only this note for BARY: there are no BARY scripts or data. Interfaces were read at their pins:
MOMENT `2feab59b6` (§§1–8.1), CROWD `2c6526d7b` (§§2–3), ONETAG `dcb546e53` (§§2–3,5–7), QUADRATIC (A),(B) at `64dabdfcc`,
SMOOTH (1)–(4) at `64dabdfcc`, and REFRESH (3),(4) and the scale comparisons at `d1473cfc5`.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL, as proposed. STATUS delta none. No CLAIMED proof, and ES remains open.

The packet theorem (2) and its proof in §3 are correct; I re-derived every step below. The conditional transfer to (PT) in
§§4–5 is sound at the interface level. The main substantive flaw is in the framing. Given (2) and the tail bound, (R1) and
(Rn) are **equivalent** (up to constant factors) to unerased, restricted forms of QUADRATIC (A) and (B). So the packet theorem
does no logical work in the §§4–5 implication, and "residual" overstates the reduction. Required fixes F1–F3 are below.

## 1. Coverage

**Checked line by line, by hand:**
* §1 arithmetic: d=A₀/g, (V,c)=1, credit and debt, and integrality.
* §2 definitions and normalisation of (1)–(2). M(A) against the BT sum, ρ(qA)D_q as the expected root-class count.
* §2.1 Poisson identity, the |t|>F tail, the exact U|t identity giving Λ(U)H(P), and the erasure bookkeeping.
* All of §3: the size checks, the CRT sign grid, the BT transfer, the exceptional index, the moment expansion, the pivot and
  rank count, the Littlewood–Offord/Sperner step, the free-coordinate and Hölder step, the mesh and the m-th root.
* §4.1 contamination bookkeeping, §4.2 against ONETAG §7.1, §4.3 against CROWD (B₀)/(4)/§3, and the §5 charging and division
  argument against MOMENT §8 and §8.1.

**Scale comparisons checked:**
* Fixed length: α_i=.99−.01/2^{i−1}. So k₁(log w)²=o(b₀/log w), σ_i=o(R) and b₀=o(wδ_i) for i≥2.
* REFRESH: σ_i=T_i/τ, k₁=T_i/√τ, so k₁ log τ=σ_i√τ log τ≫σ_i. Also T_i=w^{.98+o(1)}=o(R) with R=w^{.985}/log w.

**Replay** (one numpy process, ulimit 2 GB, under 45 s, scratch in `mktemp -d`; the script is not committed). Monte Carlo of
E_x max_θ|∑_j b_j e(jθ)∏_r cos(2π(t₀+ja)x_r)|. Setup: v=16 primes near 2·10⁵, x_r uniform nonzero, t₀ random in
[10¹²,10¹³], random step a, N=⌊2^v e^{−R}⌋, max over θ via an 8N-point FFT, 150 samples.

| R | N | E max\|f\| |
|---|---|---|
| 1 | 24109 | 2.03 |
| 2 | 8869 | 1.13 |
| 3 | 3262 | 0.60 |
| 4 | 1200 | 0.32 |
| 6 | 162 | 0.075 |

This tracks e^{−R/2}·√(log N), as (2) predicts in shape. It is a sanity check of the scaling only, not a verification of the
constant c₀ or of the asymptotic regime.

**Not checked (taken at the interfaces):**
* QUADRATIC §2 grid lemma, QUADRATIC §3 positive expansion and (3).
* ONETAG §2/§5 simultaneous separation (the "≤4 choices per marked prime" claim used in §4.1).
* The CROWD §3 matrix and prefix calculation behind (7).
* SMOOTH (17), the MOMENT §5 tangent bound I(u)≥I₀+.30δ, MOMENT §8's actual baseline and the CROWD §6 (9) supply.
* The GRH/Hughes/REFRESH forward stack. Priority.

## 2. The packet theorem (§§2–3): correct

The reconstruction below is mine; every step agrees with the note.

* **The sign grid.** By CRT, B_q(t) equals e(t·y_q)·∏_{r|A} cos(2πt x_r), where x_r=[ζ_r(EqA/r)^{−1}]_r/r. The roots of F_g are
  ±ζ, so averaging the two A-roots gives the cosines. The q-coordinate phase e(t y_q) and the ψ-translate e(−tD_q x) are linear
  in t, so on t=t₀+ja they are absorbed into θ in (3). This holds for each q-root separately, so "fix one q-root arbitrarily"
  is valid. After max_θ the quantity depends on q only through q mod A, and x_r is uniform nonzero and independent across r.
  BT per class mod KA (with (K,A)=1 and KA=p^{o(1)}) gives ∑ρ(qA)D_q G(q) ≪ M(A)·E_unif G for G≥0. Passing from nonzero to
  full grids costs ∏r/(r−1)=1+o(1) on |f|^m≥0.
* **The exceptional index.** N<r and (a,r)=1, so each r divides at most one t_j. Two indices with more than v/2 inactive
  coordinates would therefore share an inactive r, so at most one index is exceptional. For it, E∏|cos|≤(1/2+O(1/r))^{active/2}
  with active≥b₀ (or w^.98). Primes above F cannot divide 0<|t|≤F. This gives 2^{−b₀/2}≪e^{−c₀R}.
* **The moment count.** E|f|^m≤2^{−mv}·#{(j,c): ∀r ∑_i c_{r,i}t_{j_i}≡0 (r)}, since the expectation of each term is an
  indicator, so the phases can be dropped.
  * At a pivot r, the integer ∑_i c_{r,i}j_i is pinned because |·|≤mN<r/2 and a is a unit mod r. That gives ≤N^d index tuples
    via a nonsingular k×k minor.
  * Nonpivot columns lie in V=span(pivots), giving ≤2^k of them.
  * The total is exp(O(m²+m log v))·(N/2^v)^d·2^{dk}·[extra factor]. This matches the note; the 2^{dk}≤2^{m²} is absorbed.
* **The extra factor.** There are two cases.
  * If some dependent form involves t≥e^{500} injective coordinates, Erdős–Littlewood–Offord (Sperner) gives
    |V∩{±1}^m|≤2^k·2·binom(t,⌊t/2⌋)2^{−t}≤2^k·4/√t. This applies to every nonpivot column.
  * Otherwise there are ≤d e^{500}<m/100 non-free injective coordinates, using d<100v/R and m=2⌈e^{1000}v/R⌉. Counting active
    entries (≥mv/2) gives ≥v/3 positions with ≥m/4 active rows. Of these, ≥m/4−m/50>m/5 are free.
  * Conditional on the non-free coordinates, the free signs are i.i.d. and enter linearly with unit coefficients mod r. Fourier
    inversion plus Hölder (each unit coefficient permutes u) gives ≤(1/r)∑_u|cos 2πu/r|^s≪s^{−1/2}+1/r<e^{−200}.
  * So the total is ≤exp(O(m²+m log v))·e^{−200(v/3−m)}≤e^{−60v}, and e^{−100v+o(v)} in the large-d branch.
* **The mesh.** |f′|≤πN², so e^{8v} mesh points cost N²e^{−8v}≤e^{−6v}. The union over the mesh, and over ≤e^w packets in the
  max version, is fine because w≤2v. Taking the m-th root gives e^{−52v/m}=e^{−Θ(e^{−1000})R}.
* **Size checks.**
  * D₀^{−1}≍E X₋SU/X_i≤L²U, so log F≤104w+2 log U.
  * The top ⌈2b₀/(hw)⌉ blocks of P have log r≥L e^{−w^.98−2b₀−hw}. Extras sit below L e^{−w^.98−4b₀}, and hw≍w^.9=o(b₀).
  * j=⌊hw(1+δ)⌋ per block gives ≥b₀ primes of P there. Many is the same with 10w^.98 against 3w^.98.
  * N≤2^{102w}<L^{10⁹}≤r.

**Remarks (no fix needed):**
* c₀ is an absolute constant of size about e^{−1000}. "Exponential saving" is purely asymptotic, which is consistent with the
  rest of the ineffective stack.
* The result is a standard random-Riesz-product moment bound made inhomogeneous in t₀. The new points are the pinning of the
  integer ∑c_{r,i}j_i at pivots, which handles arbitrary t₀, and the Littlewood–Offord dichotomy. It is correct but not deep.
  The note claims no priority, which is appropriate.

## 3. §2.1 and the residuals: the main issue

* **What (R1) actually is.** H(PU)−Λ(U)H(P)=Pkt({t: U∤t}), exactly, over all t. Combine this with the tail ≪L^{−100}M and the
  erased parts ≪M e^{−3c₀R/4} from (2). Then (R1) is *equivalent*, up to a factor 2 in the error, to

      |H(PU)−Λ(U)H(P)| ≲ M(PU) e^{−c₀R/2}

  on the ONETAG strip, off PK, below the top-block cutoff. That is QUADRATIC (A) restricted to this range at a much weaker
  saving than (A)'s e^{−w^.99}. The erasure option ("some allowed erasure for each test") never changes the requirement.
* **Where the weaker saving comes from.** The weakening e^{−w^.99}→e^{−ω(k₁ log w)} does not come from (2). It comes from the
  slack already in ONETAG §7.1: the coefficient loss there is exp(O(k₁ log w)), and k₁ log w=o(b₀).
* **(Rn) is even more idle.** Re Pkt(nonzero, minus erased)≤M e^{w^1.05} is equivalent to H(H₀W)≤M(H₀W)·e^{w^1.05}(1+o(1)),
  because the zero term and the erased parts are O(M). So (Rn) is QUADRATIC (B) on common-H₀ cells with prime q and (K,W)=1.
  §4.3 uses it only to deduce the weighted CROWD (B₀) by summing over H₀. A per-H₀ bound carrying the factor 1/L is
  **stronger** than (B₀). The Many case of the packet theorem therefore contributes nothing, even cosmetically.
* **Net effect on §§4–5.** The implication is really: (A) restricted to the strip at sub-(A) saving, off K and below the
  cutoff, plus (B₀) on (K,W)=1 classes, implies (PT). That is a legitimate comparison result, new relative to MOMENT §2 and
  §8.1, and a correct NULL. But the note does not say it.
* **Wording that overstates.** The note presents (R1),(Rn) as a "residual high-frequency sum" left after the deletion. It
  says "partial analytic input", and §0 says "the passage to (PT)… is CONDITIONAL on the residual bounds". A reader would infer
  that the hypothesis was shrunk. It was not. To its credit, the Assessment concedes that the size order is not reduced, that
  F/N is huge and that the gain is 2^{ω(U)} rather than U.

## 4. §§4–5: the conditional transfer (sound at the interfaces)

* **§4.1.**
  * Per label: ≤100w marked primes, each with ≤4 choices (ONETAG §2, simultaneous), so ≤400w contaminated choices. There are
    ≫e^{.9σ} choices with ψ=1. The window [4/3,5/3] is a constant fraction, and X_i/X₋≥e^{−w^.98} with w^.98=o(σ).
  * Exceptional labels O(XL^{−17}) with ≤2^{J+w^.3+1}≤L outputs each, since 2^J=L^{(log 2)(1+δ−η)}.
  * Deleting cells with C>2C′ costs ≤2·(5).
  * Dividing (5) by e^{.9σ} gives w𝓝e^{O(T_{i−1})−.9σ}≤𝓝e^{−C_PT T_{i−1}}, since T_{i−1}=o(σ). Correct.
* **§4.2.**
  * The total of hits off PK below the cutoff is ≤N(c) always. The mean is μ=m₀−O(b₀). The threshold shift needs b₀=o(wδ_i),
    which holds for i≥2 on both schedules.
  * Each monomial error is |H(PU)−Λ(U)H(P)|, and M(PU)=M(P)Λ(U). This reproduces ONETAG (7.3) with e^{−c₀R/2} in place of
    e^{−b₀}. The loss is exp(O(k₁ log w)+O(b₀δ)), and b₀δ=o(k₁).
  * The savings dominate σ in both schedules (§1 above). The pre-saving cost exp(σ+O(w^.98)) is consistent with record
    mass ≈𝓝e^{σ}X_i/X₋. Correct.
* **§4.3.**
  * On clean n-tuples, positive-expansion terms with (K,W)>1 vanish, as in ONETAG §4. They can be dropped before cleanliness
    is dropped.
  * Summing over H₀ uses ∑Λ(H₀)≤e^{O(w^.98)}≤L. The CROWD §3 penalty arithmetic matches MOMENT §4/§6.2. Correct, given (7)
    from CROWD §3 (not re-audited).
* **§5.**
  * Outside deleted cells, C≤2C′ and (C′)_n≥(C/4)^n once C>4n. With R_u as defined, the mass is X/(DE)e^{−wI+wZ−(n−1)T_i+o(nT_i)}.
    This is negligible because nT_i≫w^{1.08}≫wZ.
  * Score failure with C≤R_u forces C≤4n (Z=Δ_low) or C≤e^{T_i} (floor branch, I≥0).
  * The high-N tail uses CRT×cells×e^{T_i}. It is beaten by −.30wδ_i, because T_i, log D, B, σ and w^.98 log w are all
    o(wδ_i), and so is wδ_{i−1}.
  * Every failed label's ≥e^{.9σ} ψ=1 records fall into charged classes. Correct, and it parallels MOMENT §8.1 with uniform
    weights instead of μ_d.
* **Quantifiers against ONETAG and MOMENT.**
  * (R1) is needed pointwise for every One test: P, U in the strip, the class K, the q-dyad, g and s. That matches ONETAG
    (7.1) restricted to U off PK and below the cutoff.
  * (Rn) is needed for every common-H₀ cell, low tuple and (K,W)=1 class, but by the above only (B₀) is used.
  * Selection: c is chosen after the parent and offer cuts, as MOMENT §8 requires. The note states this.

## 5. Required fixes, by location

* **F1 (§0 Result and Label, §2.1 after (R1)/(Rn), Assessment).** State explicitly that, given (2) and the tail bound:
  * (R1) is equivalent to the unerased strip comparison |H(PU)−Λ(U)H(P)|≲M(PU)e^{−c₀R/2}, i.e. QUADRATIC (A) restricted to
    the ONETAG strip, off PK, below the top cutoff, at a weaker saving;
  * (Rn) is equivalent to QUADRATIC (B) on common-H₀ cells with (K,W)=1;
  * the packet theorem therefore does not weaken the hypothesis of §§4–5.

  Replace "residual high-frequency sum" and "residual bounds" by wording that does not suggest a reduced problem. Credit the
  sub-(A) saving to ONETAG §7.1's slack (any e^{−ω(k₁ log w)} suffices), not to (2). Phrase the §§4–5 result as
  "restricted (A) at saving e^{−ω(k₁ log w)} plus (B₀) on (K,W)=1 classes implies (PT)".
* **F2 (§4.3, §2 Many).** Replace (Rn) by the weaker CROWD (B₀) (ψ-weighted, (K,W)=1 classes), which is all that §4.3 uses.
  Alternatively, keep (Rn) and note that it implies (B₀) and is strictly stronger as a per-H₀ statement. Mark the Many case of
  (2) as unused in the chain, or drop it.
* **F3 (§0 Label).** Split "PROVED §§2–3" into: (2), the §2.1 identities and tail, and §3 are PROVED; (R1),(Rn) as displayed in
  §2.1 are open hypotheses. Add that §3's size checks use the block quotas and cutoffs of MOMENT §1/§6, CROWD §2 and SMOOTH (5).

**Recommended (minor):**
* **F4 (§2.1).** State the strength of (R1) independently of the tiny proof constant c₀≈e^{−1000}, for example "saving
  exp(−ω(k₁ log w))", so that the hypothesis does not depend on the proof of (2).
* **F5 (notation).**
  * The packet length N collides with N(c) and 𝓝.
  * d is used for (u₀,x/G), for the codimension in §3 and for MOMENT's carrier.
  * k is used for the level and for the rank. m is used for the moment order and the cell variable (the second is flagged).
  * The RECIP pin "for comparison" has no comparison in the text: add one or drop the pin.
* **F6 (§4.1/§4.2).** Cleanliness is not needed for "total ≤ N(c)", which always holds. Say that it is used only for the
  (K,W)=1 restriction in §4.3 and for C′.
* **F7 (§0 Result).** The comparison "longer than the entire original sign cube" is accurate but compares with 2^{ω(P)}. The
  relevant Fourier width is 1/D_q≍U·2^J·e^{−σ}, which exceeds N by a factor of roughly U/2^{ω(U)}. Put this scale beside the
  claim, not only in the Assessment.

## 6. Falsifiers and screens

* F1–F4 are present and correctly non-predictive. Everything is upper bounds at fixed p, with no sign or witness claim.
* No numerical falsifier applies: there is no finite claim to test.
* The only risk to the PROVED part is the asymptotic size bookkeeping in §3, and I found no failure there. All the needed
  inequalities hold with polynomial gaps in w.
