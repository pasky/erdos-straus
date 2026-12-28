# Hostile cross-lab review: z121 BUDGET (Opus 5.5)

Reviewer: Opus 5.5 (Claude), side agent `z121-rbudget`, 2026-12-28 (after 02:46 +01:00).
Object: `notes/z121/BUDGET.md`, Astra-authored, ordinary Erdős–Straus.
* Pin 1: `6c2588204` (2026-12-28 02:28 +01:00), diff `11bdbc0f9..6c2588204`. This covers §§0–5: the §1 integer-lift theorem, the §2 depth example, the §3 shared-lift clash and §4 (Maynard/GRH).
* Pin 2, **the final object of this verdict**: `54364d06c` (02:40 +01:00), diff `6c2588204..54364d06c`. It changes §2's congruence so the list primes divide x exactly once, and adds §2B (flow transfer and separation), the p=3368401 prefix example in §3, §3B (Dickson) and a closing remark in §4.

The lane committed no scripts or data. Everything numerical below was replayed by new throw-away scripts (uv, sympy 1.14,
`ulimit -v` ≤ 3 GB, one process, each run under 25 min). Those scripts are not committed, as instructed. Their logic is
described below so they can be rewritten.

## Verdict: **ACCEPT-WITH-FIXES** (on `54364d06c`)

I found no mathematical error in any proof. Every decisive finite claim replays, and the randomized stress tests of the
§1 and §2B theorems produced no counterexample. The controls show that the stated hypotheses are needed. The required
fixes are about wording and labels: §4's GRH dependence leaks into "unconditional" wording, and some terms are undefined.
No major claim is made. ES is correctly stated as open. Triage METHOD-CX with STATUS delta none is appropriate.

## 1. What was checked, section by section

**§1 (integer lift on positive kernel columns ⇒ hit). Proof checked line by line: correct.**
* Saturation: (1) is feasible iff b annihilates W mod 2. I checked this via a basis of ℤ^N completing W.
* Failure gives w∈W with b·w odd. Then ((q−1)/2)·w = Cz′ has value −1, by Euler's criterion.
* Iterated rounding (Beck–Fiala type). A dropped row has active degree d ≤ v+1 at its drop time, and every active
  variable is in (0,1). So the change is < d, and integrality gives ≤ v.
* Regime 1: the double count forces |S|=|F|, every surviving degree is exactly v_i+2, and the weights form a doubly
  stochastic matrix. Birkhoff/Hall then gives the matching.
* Regime 2:
  * If the long column were inactive, the pair columns' weights would be ≤ 2/3 each, a contradiction.
  * Each non-2 row receives exactly v_i from the long column. This uses the "full list, true budgets" assumption,
    including p with budget 1. So that row needs ≥2 from pairs, and the count 2(|F|−1) forces equality.
  * Row 2 is then matched to the long column, and the others by Hall with weights |C|/2.
* Final step: the target is strictly between two extremes that differ by v+2 ≥ 3. So only one extreme can violate the
  budget, and fixing the matched variable avoids it.
* Correspondence with z120 §15, eq. (20): ζ = i₀^h gives exactly (1) mod 4. Pin 2 correctly restricts this to length ≤3.
  So §1 implies Theorem L, and §2 shows the implication is strict.

Independent randomized replay (lattice feasibility by Smith normal form plus a GF(2) span test; hits by exhaustive box
enumeration). Random q≡3 (4) below 140, 2–5 random letter residues, budgets 1–3, two seeds:
* Regime 1, all ℓ¹≤3 kernel columns: 900 instances, 173 lift failures, **0 failures without a hit**.
* Regime 1, all weight-admissible columns up to ℓ¹=5: 651 instances, 138 failures, **0 without a hit**.
* Regime 2 (long column overdrawing row 2 by 2, plus all ℓ¹≤2 kernel columns): 900 instances, 125 failures, **0 without a hit**.
* Controls:
  * Overdrawing by 3, the numerator-8 analogue: **3 failures without a hit** out of 134 failures. This confirms the F2
    remark that "three extra twos break it".
  * ℓ¹≤4 columns with unit budgets: **1 failure without a hit**. The weight condition is not decorative.
* Consistency check of the engine: integer feasibility equals brute-force feasibility mod 32 in 400/400 small instances.

**§2 (depth example). Correct.**
* Cycle sum: the triples of the cycle sum to K·Σh(a_i) ≡ 0 mod 2K, while Σb(a_i) is odd.
* Genericity argument: a test product equal to ±1 over ℚ has z-exponent 0 and a common exponent r on the a's. Each letter
  touches at most one coordinate mod K, so a support below n forces K | r, and r is then even.
* Pin 2's class `4R−q mod 4R²` indeed gives v_r(x)=1 for every list prime. It is compatible with `1 mod 840`, since both
  are 1 mod 4. This makes "unit digits" the true budget on the list, which improves the statement.
* **Replayed at K=4, n=4** (20 letters; q=10039, a value that the author's genericity condition admits):
  * the explicit prefix-rule lift satisfies all 32 positive ℓ¹≤3 columns mod 4;
  * the integer lift is infeasible;
  * no hit on fewer than 4 letters, while the 4-letter product is −1.
* Then realized as actual primes, with each list prime > q in its class. The result is a 196-digit p≡1 (840) that is a
  BPSW probable prime, with p ≡ 4R−q (4R²) and p a nonsquare mod q. Each list prime divides x exactly once, x lies in the
  window, and the 4-prime product is ≡ −1 mod q.
* Also replayed at K=8, n=4 (36 letters, q=10267), at the residue level: mod-8 lift yes, integer lift no, no hit on
  fewer than 4 letters, 4-letter hit yes.

**§2B (flow transfer, pin 2). Proof correct.**
* B is a totally unimodular incidence matrix. So g exists iff Dᵀh ⊥ ker B, using integer potentials on a spanning forest.
* Rounding keeps the vertex rows exact. A fractional edge set with integral demands has no leaf, so it has positive
  cycle rank. Then (5) leaves a nonzero null direction.
* The output satisfies Bm=0, so the auxiliary factors cancel and Φ(Dm)=1. I re-derived each step.
* Randomized replay: random paid letters and vertex residues, with edges drawn from all (u,w,D) with ℓ¹(D)≤2 and
  w≡u·r^D, 2–7 edges, and (5) tested over all edge subsets.
  * With (5) holding: 1298 instances, 167 failures of (4), **0 without a hit**.
  * Control with (5) violated: **3 failures without a hit**. So (5) is necessary for the statement.
* Separation example, replayed at the residue level for n=4 (q=1031):
  * U=V=−1, UV=1 and U/V=1;
  * the two cycles together are infeasible, while each cycle alone is feasible;
  * no positive ℓ¹≤3 column exists and there is no ±1 on fewer than 4 letters, so the triple test (1) is feasible.
* Checked by hand but **not replayed**: the auxiliary-prime size bookkeeping (edge ratios within [1/2,2]), the t-intervals
  of donors with ≫p choices, and the Elsholtz–Tao avoidance of successful donors.

**§3 (clash on 3, and the pin-2 prefix example). All numbers replay.**
* p=129361 is prime and ≡1 (840).
  * q=59: x=3²·5·719. q=743: x=2·3²·13·139.
  * 719²≡3 (59) and 139²≡3 (743).
  * (719/59)=−1 and (139/743)=+1, while 3 has bit 0 in both rows.
  * p^{(q−1)/2} ≡ −1 in both rows, and both full boxes miss.
  * Bits of the letters of x agree with (r/p), as reciprocity predicts.
* p=3368401 is prime and ≡1 (840).
  * The six listed factorizations of x at k=3,7,11,15,19,23 are exact, with all listed factors prime.
  * All six full boxes miss; k=15 is composite, and the divisor-residue test is still valid there.
  * The counts "1,2,5,4,8,10" are exactly |S|, the number of divisor residues.
  * 2³≡1 (7) and 140351≡5 (23), with 5²≡2 and (5/23)=−1.
  * (p/7)=+1, so the 7-row is indeed not forced, and (p/23)=−1.

**§3B (Dickson, pin 2). Proof checked: correct as a CONDITIONAL statement.**
* q≡11 (12) gives 3 | A_q and makes 3 a square mod q. The two square roots of 3 have opposite Legendre signs.
* The square test needs max(a,b)≫√K. The two divisibilities `1−3(4b²c)²` and `(4a²c)²−3` re-derive correctly from
  a≡1/(4bc) and b≡1/(4ac). Hence only O(√K log K) values of q are lost.
* Choosing d≡1 (4) keeps k≠d, and d+q>K. Pólya–Vinogradov leaves ≫K choices, and only O(τ(A_q)²) are excluded.
* At j=0, all letters of A_q are positive, so e must be odd, which the square test excludes.
* F_q ≡ c_q/r_q, and the p and F_q digits combine to |j|,|e| ≤ 2.
* At the other k, p≡F_k≡1 mod k and the Jacobi symbols are positive, so the boxes miss.
* Dickson admissibility: every prime ≤K is in the modulus, and the forms are units there and at r_q (|k−q|<r_q).
  Beyond K there are fewer forms than residues.
* The aside about the fresh prime t is fine: at offset t the letter p≡−1 itself hits.

**§4 (Maynard / GRH). Proof checked against my knowledge of Maynard's Theorem 3.1 and Hypothesis 1. I did not re-read the
arXiv source, but `notes/z81/GEOM_COMB.md` §2 records the same statement as having been checked there.**
* Window placement: L_i(n) ∈ [Q,2Q] for X≤n<2X. Every L_i(n) > 5Q/4, and above the upper bound is ≤ ~1.55Q+A.
* Ratio bound: A_i/A ≤ (1+δ)^{2k} with δ=p^{−η}/(100k).
* Forms: admissible (t≡0 off p, t=1 at p), primitive (p∤A_i), with positive coefficients ≤X². Here A=p^{.06}, X=p^{.94−η}.
* Distribution:
  * Each class mod A_i·d is reduced. The twist by (·/p) is nonprincipal, since p∤A_i·d.
  * The total discrepancy exponent is ≈ .235+.5 < .94−η, a power saving.
  * The density works out as (φ(A_i)/A_i)·#P_i ~ X/(2 log Q) ≈ .47·X/log X > δX/log X with δ=1/4. This needs
    k > e⁴, which is covered by "k large".
* Deletion step: Elsholtz–Tao gives f(p) ≪ p^{3/5+o(1)}, and k·f(p) is far below X/log^k X. Since x_i determines n, this
  deletion is valid.
* Shared bits:
  * the J rows share a common t;
  * the bits of a, b, 2, the primes of t and p agree across rows;
  * the long columns differ only at a and b by ±2(i−j).
* Contradiction: since 2^H>2k, 2^{H−1}∤(i−j).
* The prime pair a, b of opposite signs in a short interval needs RH and GRH: the interval has length ≍p^{2η}, against an
  error of p^{1.5η}log²p.

**§5 screens.** F1 (odd squares, unit rows): every letter has Jacobi symbol +1, so h=0 solves (1). It also solves (4),
with g=0. F2: confirmed numerically above.

## 2. Attempts to break the strongest claim

The strongest claims are the §1 theorem, which is the positive sufficient condition, and the §2B transfer.
* Neither has a counterexample, by proof and by about 3000 random instances.
* The natural weakenings do fail: overdraw 3, ℓ¹=4 at unit budget, and dropping (5). So the hypotheses are close to sharp.
* §4 cannot be broken short of breaking Maynard or GRH. Its conclusion is a *negative* methodological one (a joint-lift
  test gives false positives), so it has no ES consequence to overstate.
* §2B's separation is honest about its limits. It closes by saying that the two cycle products are *programmed*, and
  that unrestricted paths are not supply.

Critiques of substance. None of these is an error.
1. **§2B is §1 on cycle columns.** (4) is equivalent to (1) with C = D·ker_ℤB. What is new is (a) where the relations come
   from, namely integers ≡x mod q (q | 4Y−p), and (b) the rounding criterion (5) for long cycle columns, which regime 1
   would not accept. In the separation example the relations used are just UV and U/V, two positive relations of length
   2n on the paid list. The Result clause "cancel unpaid labels by flows" is accurate, but readers should not take it as
   a new source of positive relations at a general p.
2. **The separation's "(1) with all positive triples is feasible" is vacuous.** By genericity there are no positive ≤3
   columns at all. The statement is true but weak, and this should be said.
3. **§1 regime 2 needs the full list and true budgets** (every odd row gets exactly v_i from the long column). The note
   states this. Any downstream use with a partial list is invalid.
4. **The rounding argument is standard.** It is iterated rounding of the Beck–Fiala / linear-discrepancy kind. "No priority
   claim" is stated, but a one-line attribution should be added.

## 3. Required fixes, by location (`54364d06c`)

1. **§0 Result:** the clause "false positives even at each sufficiently large prescribed input" rests on §4, so add "(rel.
   Dirichlet GRH, §4)". **§0 Scope:** "selected families of offsets for the *unconditional* obstruction" is wrong for §4,
   which is GRH-relative. Write "for the Dickson-free obstructions: §3 (finite), §2B (Dirichlet, PNT, ET), §4 (rel. GRH)".
2. **§0 Label:**
   * The worked numerical rows of §3 (p=129361 and p=3368401) are exact finite computations. Label them CERTIFIED
     (author's inline script; independently replayed in this review) instead of folding them into "elementary".
   * Make "Lean verification reported" read "Dirichlet GRH Lean-checked as reported in `notes/z84/LIT_SCOUT.md` §2".
3. **§2 / §3B:** define "hard prime" (p≡1 (840)) and "forced" offset ((p/q)=−1) on first use.
4. **§3, pin-2 example:** "support sizes are 1,2,5,4,8,10" should say "|S|, the number of divisor residues of px mod q, is
   1,2,5,4,8,10". I verified that this is what the numbers are. Also say that q=15 is composite, so "all q=3,…,23" means
   all offsets k≡3 (4), k≤23.
5. **§2B:**
   * Replace "donor pairs … of actual first denominators" with "integers in (p/4,3p/4]". The proof uses only Y_e≡Z_e≡x mod
     q; successful donors are excluded later, in the separation.
   * Add that in the separation example (1) is feasible vacuously, since there are no positive ≤3 columns.
6. **§4 closing remark:** label it Assessment.
7. **§5:** add one line covering §2B and §3B, to the effect that F1 holds with h=0, g=0 on unit rows of squares, and that
   no numerator-8 claim is made.

Recommended, not required: attribute the §1 rounding to Beck–Fiala-type iterated rounding, and state critique 1 (the
equivalence of §2B with §1 on cycle columns) in §2B.

## 4. Not independently checked

* The original texts of Maynard's Theorem 3.1 and Hypothesis 1 and of Elsholtz–Tao Prop. 1.7. Their use was checked
  against my recollection and against the statements recorded in the repository.
* Analytic bookkeeping that cannot be replayed:
  * §4 asymptotics; the GRH short-interval choice of a and b;
  * the §2B size and t-interval estimates and the ET avoidance;
  * the §3B Dickson, Pólya–Vinogradov and fixed-AP PNT counts.
  All of these were verified by hand only.
* No full instance of §2B with physical auxiliary primes, an actual p and donors, and no Dickson instance of §3B.
* Primality of the 196-digit p in the §2 replay is BPSW probable-prime only. This does not affect the note, which uses
  Dirichlet.
