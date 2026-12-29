# Hostile cross-lab review of z126 WILD3 (Opus, reviewer B)

Object: `1f51cacba:notes/z126/WILD3.md`. The diff `c284767f2..1f51cacba` touches only this note: no scripts and no data.
Author lane: Astra (OpenAI). Reviewer: Claude Opus, independent, with no contact with other reviewers.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in Theorems A–D. The fixes below concern scope, labels,
the novelty statement, and the missing FRONTIER text. **No CLAIMED proof of ES. No major flaw.**
Triage: **BARRIER-BROAD (narrow)**. Merge it as an extension of the existing FRONTIER "B1 with oracles" / z108 NUMERATOR §4
line, not as a new §3 entry. STATUS delta: none (agree).

## 1. What was checked (coverage)

| item | how | outcome |
|---|---|---|
| Identities (1), (2) and the ★ planting in §5 | by hand, plus a randomized exact-arithmetic replay (Appendix): 2520 instances of (1) and 1463 of (2) over random A,B,C,m,u,e, and 165 ★ instances | all correct |
| Strictness/coprimality in §3: (Q,u)=(Q,d)=1 ⇒ (Q,v)=1; (Q,rcd)=1 in (2); the parity exception | by hand, including the S-conditions `v_s(r+1)=v_s(m)` and `r≢−1 (s)` | correct; the parity exception (m odd, Q even) is unavoidable and correctly stated |
| Mordell/ET consistency of the donor: Q(α)≡−u mod r with r≡−1 mod 4u must be a nonsquare at r, while the P-digit is a square | reciprocity by hand; replay over 3403 (u,r) pairs, 0 violations | consistent. The s∥Ch+B trick does make the digit's quadratic character nonconstant on the r-progression (s∤M₀M, odd order, s∤A·e) |
| Lemma B: the constants F(−1) ∈ {u−1, b−A, 1−4A²d, 1+4A²d}, coprimality of slope with F(−1), at most two roots per prime power after dividing by g=(M,F(−1)) | by hand (Hensel at l∣M, unit slope, quadratic coefficient ≡0 mod l); coprimality claims replayed | correct. τ(F)≤τ(g)τ(F/g), τ(g)≤τ(F(−1)), and F(−1)≠0 off u∈{1,4} |
| Row forms (7) against the z78 `WILD_ES.md` §6 table (I1: r∣d or r∣a; I4/II1: rA+b; II2: ru+1, τ₃((ru+1)/4)≤τ(ru+1)²) and the coprime-pair reduction for e∣a+b | by hand against the table and against ET p. 8 | correct. The reduced atom (period 4a′b′) *contains* the original, so avoiding the reduced one suffices, even though it may end at a smaller prime |
| §1 potential: q-part = D²w_q², the density bound, persistence of V≤1, the tail Σ_v W([u,v]) Euler factor (j+1+1/(l−1)) | by hand against BLIND §§2–3 (constant-D version) | correct. The explicit good-set measure is ≥1/2−2/32−1/8=5/16, so the density is ≤16/5≤D |
| §4 planting step: hit probability O(C₀H(r)/k^J), the fresh bound on later potential via (5) rather than via the old V, the C₀ inflation O(R/k^J), J>4(K+3), and compactness (closed conditions, nested supports, finite-valuation trick for F(α_l)≠0) | by hand | correct. The key point is fine: the later potential is re-bounded from (5) plus the empty-history tail, not from V_old (V_old would inflate by R/k^J) |
| §3 clean-scale PNT (Landau–Page iteration at U_{i+1}=U_i², R=exp(log²U), truncation at height in [U,U²]) | by hand | correct. The moduli ≤exp(C₁(log R)^{1/4})=exp(C₁√log U)≤U are in range, and the error R·exp(−c log U)·log²U beats φ(d) |
| Theorem C: freezing (floors, gcd, the Bézout inverse with j<D₁), growing queries forced to be affine with B≠0, all paths handled simultaneously, blocking of rational outputs via ET Prop. 1.9 plus Dirichlet, derangement/Chebotarev for T-degree ≥2, ★ planting at a fresh f, least-nonresidue control by reciprocity | by hand. The inverse claim was replayed on 5366 random coprime evaluations of random coprime polynomial pairs, 0 failures | correct |
| ET definition of "solvable by polynomials" and Prop. 1.9 | read from `sources/elsholtz-tao-1107.1010.pdf`, pp. 7–8 | rational-coefficient polynomials with positive integer values on the class are allowed, which is exactly C's use. Seven families (4 Type I + 3 Type II) |
| Corollary D (under H) | by hand against `POINTWISE_SIZE.md` Theorem M | correct as a sketch. It needs u with P+u not among the collected h (stated via h(−u)≠0) and no fixed prime divisor (modulus primes through Σdeg) |
| Novelty within the repo | `Z53_NONCRTLOGIC.md` §0, `POINTWISE_SIZE.md` §§0, 3, `notes/z108/NUMERATOR.md` §4, `notes/z111/BLIND.md` §§0–3, FRONTIER around line 1309 | see §3 below |

**Not checked:**
* the polylog moment (3) beyond BLIND §2, which is cross-reviewed and which I take as an input;
* the full details of Lemma B's u>R⁴ "fix r" range and its Rankin restoration, and of the exponent-≥2 √R bound (I checked the structure, not every constant);
* the divisor-count bounds for the I2/I3/II3 rows (taken from z78/BLIND);
* the explicit-formula constants;
* any external literature search for priority.

## 2. Substance: the sharpest claims, stressed

1. **Is A self-consistent with Mordell/ET?** A implies that every affine image Q(α), B≠0, is a nonsquare somewhere and lies in
   ET classes for every m, while α itself is sterile. The construction forces this at the donor prime r, where
   (−u/r)=−1 by reciprocity. Dilations (B=0) must be excluded: for 8/(2P)=4/P a polynomial solution would contradict
   sterility. The note excludes them and says the intercept is essential (F2 row). No contradiction.
2. **Sterility mechanism.** A point worth making explicit: since α is a square at every prime except L, every atom whose
   period is prime to L is avoided *automatically*. Only atoms with L∣period are live. The potential machinery is correct
   but more than is needed; saying this would make the construction easier to audit (optional fix O1).
3. **Planting cost.** The crucial danger is the τ-inflation of r+1-type divisors on r≡−1 mod M. Lemma B handles it
   correctly by dividing out g=(M,F(−1)) and paying τ(F(−1))^{O(1)}, which is a harmless harmonic weight over u. The
   averaging over good r has density ≫1/(M₀M log R), which costs only an extra log R and a fixed M₀; this is absorbed
   by k^J=(log R)^{J/4}.
4. **C's adversary is honest.** Every growing valid query is affine with B≠0 (a higher degree exceeds p, and an integral
   rational multiple of a large prime has an integral multiplier). A supplies polynomial witnesses through the *same*
   α for all (A,B,C,m) at once, and these are actual positive solutions at the actual p. Constant queries get the true
   finite lists. There are never failure symbols at growing queries. The answers are consistent on repetitions, and
   accidental coincidences of distinct formal descriptions occur only finitely often. I find no hole.
5. **The lower-segment precondition argument** (end of C's statement) is valid and unconditional. If "lower segment
   soluble ⇒ the tree succeeds for all legitimate oracles" held for all large p with a checked base, then ES would hold by
   induction, every precondition would be true, and C would be contradicted. So such a transfer is false. Good.
6. **D.** Correct as an H-conditional sketch. Its scope ("infinitely many such primes", not a progression tail) is
   correctly stated.

## 3. Novelty and significance

* Within the repo the increment is real and precise:
  * `POINTWISE_SIZE`/`Z53_NONCRTLOGIC` (B1) cover programs whose oracles are functions of p only;
  * `notes/z108/NUMERATOR.md` §4 covers oracle calls guaranteed to be at *primes*, which forces only constants or p, and
    expressly leaves composites open.

  WILD3 allows ES-witness queries at **arbitrary smaller inputs, composites included**, built adaptively from earlier
  replies. That is the natural "strong induction / least counterexample with a bounded transfer" class, and it needs the
  new Theorem A.
* The oracle-free core of C (the Hilbert/Chebotarev blocking and the reduction to ET Prop. 1.9) is known in substance
  (`POINTWISE_SIZE` §3: Mordell/Schinzel via ET p. 8). The note should say so in one sentence.
* External: I know of no literature treating ES induction trees with witness oracles. No external search was done, so the
  note should state "no priority claim / literature unchecked".
* **Significance and limits.** The barrier rests on **adversarial choice** among legitimate replies. It does not touch
  * canonical oracles (the least or lexicographically first witness, or "all witnesses" at q, which are honest functions of
    q and need not be polynomial on any progression);
  * unbounded searches or loops;
  * unconditional factorization;
  * non-polynomial arithmetic of p (modular square roots, p=a²+b² decompositions, orders, primitive roots, discrete logs),
    other than through finite-outcome branch tests;
  * reductio arguments.

  The note mentions some of these exclusions but not all of them, and it does not put them in §0.

## 4. Required fixes (by location)

* **R1 (§0 Result).** Insert the two load-bearing qualifiers into the Result sentence itself: replies are adversarially
  chosen among legitimate ones, and the tree is finite and fixed before p (and before L). Without them, "obstructs bounded
  adaptive induction trees" can be over-read as "no bounded induction from smaller cases proves ES".
* **R2 (§0 Scope).** List the exclusions explicitly:
  * canonical, least-witness or full-list oracles at growing q;
  * modular square roots, binary-form representations, orders, discrete logs and primitive roots as numeric registers;
  * unconditional factorization (only D, under H);
  * unbounded loops or searches;
  * reductio from an assumed failure (already stated).
* **R3 (§0 Label).** Cite the BLIND review files (`data/z111/xreview/REVIEW_BLIND.md`, `REVIEW_BLIND2.md`) for the
  "BLIND distortion argument" input. State that A's proof is a condensed sketch: §2's u>R⁴ and exponent≥2 estimates are
  given in outline.
* **R4 (novelty).** Add one sentence on the increment over NUMERATOR §4 and B1 (§3 above), noting that the oracle-free
  core is known in substance (Mordell/Schinzel via ET p. 8; `POINTWISE_SIZE` §3). Add "no external priority search".
* **R5 (triage/export).** BARRIER-BROAD requires proposed FRONTIER text, which the note lacks. Supply
  * one sentence extending the existing FRONTIER "B1 with oracles"/NUMERATOR line, scoped "bounded trees, adversarial
    ES-witness oracle at all smaller inputs incl. composites, true least nonresidue, arbitrary finite tests; PROVED rel.
    ET 1.9, BLIND, Landau–Page, Hilbert, Chebotarev; factorization only under H";
  * one §4 checklist line: "an induction step using smaller ES witnesses must use non-adversarial (canonical) replies,
    unbounded search, or non-polynomial arithmetic of p".
* **R6 (§5, Theorem C item 1/statement).** Define ★, or point to the master definition (the II/c=1 line used in
  FRONTIER/`data/z58/screens`). The planted formula `u=1, d=(f+1)/4, v=(p+1)/f` is correct, but the symbol is
  undefined in this note.

## 5. Optional improvements

* **O1 (§1/§2).** Note that atoms with L∤period are automatically avoided, so H(r) may be restricted to L∣u.
* **O2 (§1).** Give the explicit good-set measure 5/16 and density ≤16/5 in the sampling step.
* **O3 (§2).** Say that r in Lemma B ranges over primes, and that §4 applies B with the odd M=(l₁⋯l_J)^k, majorizing the
  subprogression mod mhM (m may be even).
* **O4 (§5).** "Three-unit witnesses" means "three unit fractions"; reword.

## Appendix: replay script (run in a fresh `mktemp -d`, `ulimit -v 2000000`, `timeout 120`, one process, <1 s)

Run as `uv run --offline --no-project --with sympy python -B chk.py`. Its output:

```
identity (1) ok 2520 bad 0  (2) ok 1463 bad 0
star planting checks 165
II2 (-u/r) nonsquare checks 3403 violations 0
Lemma B coprimality claims ok
Bezout inverse j-claim tests 5366 fails 0
```

The script does the following.
* It draws random A∈[1,5], C∈[1,5], B∈[−9,9]∖0, m∈[1,9] and u,e∈[1,30], with primes r≡−1 mod mu (resp. r≡−1 mod e,
  (r,m)=1).
* It searches P near 10⁶ with C∣AP+B and Q≡−u (resp. mr∣Qe+1), and checks m/Q equals the reciprocal sum exactly
  (Fractions). Instances with no solvable class (gcd(A,C)∤B) are skipped.
* ★: for f∈{3,…,43} prime ≡3 (4) and primes p≡−1 (f) near 10⁵, it checks 4/p=1/(vd)+1/(pd)+1/(pvd).
* Legendre check: (−u/r)=−1 for u<60 and primes r=4ut−1.
* Bézout: it builds random coprime (A,B) in ℤ[X] and integral U,V with UA+VB=D₁ from sympy `gcdex`, and checks that some
  0≤j<D₁ has D₁∣U+jB and D₁∣V−jA at every coprime evaluation with B>0.

These checks are sanity replays of algebra, not of the analytic estimates.
