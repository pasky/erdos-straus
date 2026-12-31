# REVIEW_CUBE_OPUSB — independent hostile review of `notes/z136/CUBE.md` at 1746c2ec6

Reviewer: Claude Opus (side agent z136-rcubeb), cross-lab review of Astra-authored work. Read from `git show 1746c2ec6:notes/z136/CUBE.md`,
with `BILATERAL.md` §1 at the same commit for definitions. `fe0055107..1746c2ec6` ships **no** CUBE scripts or data; every replay below is mine,
run in a `mktemp -d` scratch directory under `ulimit -v ≤3 GB`, one process, each run under 45 s (sympy via `uv --offline`).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no major flaw. Every main deduction I checked holds (§§1–6, including the Siegel
irreducibility step and the Roth bookkeeping). The fixes are about framing and labels. The most important one: a payment at some C is
*exactly* an Elsholtz–Tao Type I solution, so "force (2) somewhere" is the open Type I existence problem. The note should say this.
**Triage: BARRIER-SCOPED (agree). STATUS delta: none (agree).**

## 1. Replays (exact, integer/Fraction arithmetic)

1. **Identities §1–§2 on every hit in a box.** p ∈ {5,13,17,29,37,41}, all C ≡ 3 (4) with C ≤ min(p³, 30000) and (p,C)=1, all k | T³ with
   C | p³+4k: 381 hits at 177 values of C, 40 of them paid. **0 failures** for all of the following:
   * B, B′ ≡ 3 (4) and prime to p; R integral and ≡ 3 (4);
   * (3), (4), the cyclic relation Y_iY_{i+2}=Y_{i−1}+Y_{i+1}+3 and (5);
   * (Z₀..Z₃)=(16g,4F,K′/p³,K/p³), Fg=N³, FK′=16x³, with g and F integral;
   * NT=xx′ and (6);
   * the unique rectangle normalization, (7) with eh=4λ, all four lines of (8), and k=λhd³, T³/k=λeb³/4, F=λhc³;
   * the guard 4|λe;
   * F|N² ⇔ (c=1 ∧ 4|e), i.e. (9), and k|T² ⇔ (d=1 ∧ 4|e);
   * for paid hits: 4/p = 1/(pDha)+1/(Dhb)+1/(Dab), C=pd+4z, B=4Dhb−p, Bd=p²+4z, D≥ℓ, and both halves of (12);
   * the existence of a direct (2)-representation (enumerating d|T) agrees exactly with (9) at all 177 values of C;
   * (C/p) = −1 at every C with a hit.
   Box limit: for p=37 and 41 the cutoff is C ≤ 30000 < p³.
2. **Opening example.** p=3361 is prime and T=2971150=2·5²·7·13·653. Both k=875 and k=16T³/7062848 satisfy (1).
   * The rectangle for the second k is (a,b,c,d,λ,e,h)=(34,1,1,175,16978,104,653). So D=26 and z=26, it pays, and R=687, m=7062848.
   * k=875 has m=3500 and R=1385859. It does not pay, as (12) predicts (3500 < 4ℓp = 147884). Note that 875 | T², so this k is *not*
     "genuinely asymmetric" in the note's later sense. It is harmless, but the opening sentence pairs the two ideas.
   * Cross-check with §4: n=(7062848−3500)/(4C)=3 exactly and r=687. Then ∛(4nr)−1 = 19.20, against p²/C = 19.20. This is consistent
     with the two-state limit law.
3. **§3 extremes.** For p ∈ {26881, 45361, 54601, 63841}, the first four primes ≡ 1 mod 840 and ≡ 8 mod 11, ℓ=11 and v ≡ 2 (3). Both
   tuples satisfy (7) and (9). C=3p+44 and C=p³/3+(p+3)³/132 are hits (1) with a (2)-representation. C/p³ → 15/44 as claimed.
4. **§6 first family.** For the first six primes p ≡ 1 mod 840, p ≡ 10 mod 19 (5881 … 229321), C=(p²−4p+16)/19 ≡ 7 (8) and T is even.
   k=T³/4 is a hit with k∤T². *All* hits at that C were enumerated (2 per prime, one state {64,T³}), and **no** (2)-representation
   exists. So the asymptotic no-pay conclusion already holds at these small p.
5. **§6 second construction, toy.** C=47, J=3, q=(941,1129,1223), CRT plus a prime search gave p≈7.1·10²⁴. Each q_i ∥ T. Exactly 64
   products ∏q_i^{e_i} (e_i ≤ 3) are hits, 37 = 4³−3³ of them have k∤T², and no k pays (C<3p).
6. **Symbolic.** The §4 polynomial satisfies f(R₂,R₁,−M; L+M) = −f(R₁,R₂,M; L) identically (sympy expand = 0). This is the symmetry the
   line-exclusion step uses.

## 2. Hand checks of the sharp claims, line by line

* **Reciprocity, §3.** For an odd q|T, (−C/q)=1 and reciprocity with C ≡ 3 (4) give (q/C)=1. For q=2, C ≡ 7 (8). Hence (k/C)=1 and
  (p/C)=−1 (see also replay 1). D≥ℓ follows because C ≡ 4Db² (mod p). ✓
* **(11).**
  * Lower bound: d≥3 and z≥D≥ℓ. ✓
  * Upper bound: C=p³/B+4z(1+p/B). In the B=3 branch, 4z=(p+3)²/(4Dh²). For B≥7, (a+h)/(4Dah−1) ≤ 2/(4D−1) holds for all a,h≥1,
    and 16D/(4D−1)² is decreasing. ✓
  * Attainment: both tuples satisfy the coprimality conditions (eab,cd)=(hcd,ab)=1 and are p-units (I checked by hand; see also replay 3). ✓
* **(13) and one state.** The error terms m/C² ≤ u^{3/2}C^{−1/2}, p³/C² and p/C are all o(1) when C ≥ p^{27/14}. All states are ≡ −p³
  (mod C) and ≡ 0 (mod 4), so they differ by multiples of 4C. Two states would force u³ > 12−o(1). ✓
* **Two-state theorem.**
  * Strict monotonicity of R in m holds because m ≤ √(KK′).
  * The derivation of the cubic from (14) checks: subtract R₁m₁ from R₂m₂ and multiply by H.
  * The leading form is (R₁−R₂)L³−MR₁R₂p³, with three distinct linear factors over ℂ. A reducible cubic has a line component of the form
    L=Ap+D₀ with A³=MR₁R₂/(R₁−R₂)>1.
  * On H=0, P=R₁L and L²+pL+p²P=R₁L³ (verified by hand), which forces the line through (−1/R₁,0). Symmetry (replay 6) forces the line
    through (−1/R₂,−M). Together these give A=A³, a contradiction.
  * Siegel then applies, since there are ≥3 places at infinity whatever the genus. A sequence of doubles with both R bounded gives
    infinitely many integral (p,L) on one of finitely many curves.
  * The limit law follows from (13). ✓
  * The bound is **ineffective** (Siegel), and the note does not say so (fix F1).
* **§5.**
  * m_*>4ℓp>√(pℓ) by (12).
  * One-state uniqueness gives u≥2, so H/P≍u, s∼u³ and R≪u³.
  * (15) follows from R²HC=P³+H(3P+H−1) and R³Hm_*=(P+H)³. ✓
  * Q=B′: j=4Da². If (1+j)³−s≤0 then the RHS < −s < LHS, a contradiction; otherwise m≫p²/u⁴. ✓
  * Q=B: (16) checked. 4Dh=√(16D²h²)≫√(ℓpRu)≫u³≫s, so a negative bracket is impossible. A positive bracket gives m≫√(ℓpu)/R^{5/2}. ✓
  * Exceptional equality:
    * 4DS=m(2a+bR) is checked, and (a,3a+h)=(a,h)=1.
    * The congruence R³S ≡ −a³(8+mR³) mod G gives (S,G) | 8+mR³.
    * S ≤ m(8+mR³) holds because S/g | m(G/g) with (S/g,G/g)=1.
    * Roth with exponent 9/4 gives S≫a^{3/4}, so a≪R⁴, D≪Ra^{1/4} and p≪R^{10} ≪ p^{10/14}. ✓
  * Roth (or anything better than Dyson) is genuinely needed in regime (ii). Thue's exponent 5/2 gives p≪R^{16+} and Dyson's √6 gives
    about R^{14.4}. Neither beats the R≪p^{1/14} bookkeeping. In regime (i) everything is bounded, and Thue's finiteness would suffice.
* **§6.**
  * In the first family, p³+64=(p+4)·19C, K′=64 and inversion give the hit.
  * The no-pay conclusion also follows **independently from §4**: a second state would need C/p² → 1/(∛(4nr)−1)=1/19, i.e. nr=2000 with
    r ≡ 3 (4). Every odd divisor of 2000 is ≡ 1 (4), so this is impossible. It is worth adding as a cross-check.
  * In the second construction, q_i ≡ 1 (mod C) makes k ≡ 1 (mod C), so p³≡−4 is exactly the needed condition, and k=1 also works.
  * Size of the second construction: log p≍J log J comes from Linnik for the upper bound and from q_i>C≍J^A for the lower bound.
    4^J−3^J choices, and C<3p kills payment by (11). ✓

## 3. Substantive challenge: payment *is* Type I

§2 shows that a paid hit gives 4/p = 1/(Dab)+1/(Dhb)+1/(pDha), with 4Dabh = p(a+h)+b. This is exactly the Elsholtz–Tao Type I
parametrization (4abcd = n(b+c)+a). The **converse** also holds, with no coprimality needed. Take any such tuple, put d=4Dab−p (so d>0
and d ≡ 3 (4)) and C=pd+4Db². Then T=Db(pa+b)=Dbhd, so d|T and z=Db² | (T/d)². So "some C has a paying choice" ⇔ "p has a Type I
solution". The note says only "The payment is Type I". Consequences that need to be stated:

* The closing "gap" sentence asks for (2) at some non-excluded C. That is precisely asking for a Type I solution at p, which is open in
  general and is not made any easier here.
* (11) is a bound on Type I parameters. It is probably classical, so check priority (the note says "no priority claim", which is fine).
* §5 and §6 are statements about *which square shifts* carry a Type I solution. They give no information about Type I existence.

The BARRIER-SCOPED triage stays right; this identification makes the scope sharper.

## 4. Required fixes (by location)

* **F1 §0 Label.** Use the AGENTS form "PROVED (rel. Dirichlet, PNT in AP, Linnik, Siegel's integral-point theorem, Roth)". State that
  the §4 threshold p₀(δ) and the §5 implied constants are **ineffective**. Today only §5 says "no effective thresholds".
* **F2 §2 end / §6 "gap".** Add the Type I equivalence of §3 above, with the Elsholtz–Tao citation. Reword the gap: supplying (2) at some
  C ⇔ a Type I solution of p.
* **F3 §0 Result.** Make "very few choices at C≫p²" precise:
  * for p ≥ p₀(δ), at most 2 states, hence at most 4 values of k, when C≥δp²;
  * at most 1 state (≤2 k) when C≥(1/(∛12−1)+ε)p² ≈ 0.776p².
* **F4 §3.** Change "sharp bounds for the six hard classes" to say that the bounds hold for all six classes, but attainment is shown only
  for p≡1 mod 840, p≡8 mod 11 (ℓ=11).
* **F5 §4.** Replace "at every sufficiently large such prime" with "every sufficiently large prime p≡1 (4)".
* **F6 §5.** "The large-C uniqueness of §4 allows C≤p²" should read "forces C<(0.776+ε)p²<p² once two states exist".
* **F7 §1 opening.** The k=875 example divides T². Say so, so that it is not read as a genuinely asymmetric hit.
* **F8 Review line.** Add this file. Ship a replay script for the 3361, §3 and §6a numerics (none are in the diff), or cite this review's
  coverage.

Optional: add the §4 cross-check of §6a (nr=2000) and the 3361 consistency of the limit law (n=3, r=687), and note that Roth is
necessary for the 1/14 bookkeeping.

## 5. Coverage and what was not checked

* **Checked:**
  * all displayed identities of §§1–2 (exhaustively in the box of replay 1);
  * the §3 bounds, by hand, with attainment at four primes;
  * every step of the §§4–5 proofs, by hand, plus the symbolic symmetry;
  * the §6 families, the first at six primes and the second as a toy with J=3.
* **Not checked:**
  * whether the "two single-root exchanges" of the Y surface (from earlier notes) are exactly the moves in (5); I checked only the
    algebra of the 8-cycle;
  * the genus of the §4 cubic (not needed);
  * the Linnik and PNT size bookkeeping in §6 beyond the hand check;
  * a full sweep of the (11) upper bound over all paid C at a hard prime;
  * priority against the Type I literature;
  * any asymptotic claim numerically, since none can be tested at feasible p.
