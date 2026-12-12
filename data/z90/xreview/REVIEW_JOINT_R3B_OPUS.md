# z90 JOINT R3b — Opus hostile cross-lab supplement

**Exact range `27d122964..ac621e81c`** (single commit `ac621e81c`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0 R3a/R3b lines and Review line; §18–19 edits for Q1–Q4; new §§20–22) and
  `scripts/z90_joint_twist.py`.
* Base review: `REVIEW_JOINT_R3_OPUS.md` (4d98b1e95).
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.** The variable-e construction in §21 is **PROVED relative to the §18 inputs**: Dirichlet GRH
(unrefereed), Erdős–Turán(–Koksma in two dimensions), the linear sieve and Mertens. I checked every exponent, sign and
lift step:
* the exchange identities in (9);
* the exact-exit criterion H | S;
* the B-count p^{.18−o(1)};
* the character exceptions;
* the mixing budget;
* the two-coordinate Fourier coefficient;
* the Markov/union exponents;
* the windows, the absorption lifts, the sieve remainder and the valuation step at r | B.

I found no error. The finite panel reproduces exactly, both from the author's script and from my own brute-force replay,
and both "partial payment" examples are genuine ES identities. Triage NULL and STATUS delta "none" are right. **No
CLAIMED.** As §22 says, the construction controls short positions on the modular hyperbola and leaves exactly the price
w | z unpaid.

## Earlier requirements
* **Q1 applied.** The R3a label now cites `e9de73b0c:notes/z90/BRIDGE.md` §§2,17.
* **Q2 applied.** The note states the astronomical onset (V ≥ 10⁴; m ≥ 10⁸ log L for s ≥ 1) and says that the §19 panel
  has no quantitative bearing on the theorem.
* **Q3, Q4 applied.** The note now says p ≡ 1 (8), "whole row by this pair only for h = 1", and states the trivial
  identity.
* The Review line is updated.
* The older optional items (R2b P2/P3, R2c O2–O4) remain unapplied. They are still optional.

## Required (wording, §0)
* **S1.** The R3b Result reads "For variable e up to p^.01, … exact absorption of prescribed omitted factors". In §21,
  a nontrivial omitted C needs C ≡ 1 mod 4e and C ≤ exp(.001m) = p^{o(1)}. So absorption with C > 1 is available only
  for 4e < exp(.001m), as the theorem itself says. For e up to p^{.01} only C = 1 is guaranteed. The two ranges should
  be separated in §0, because §0 is the text that gets quoted. Also add that the §18 onset caveat (Q2) applies to §21
  unchanged.

## Optional
* **S2.** "There are ≥ p^{.18−o(1)} different squarefree B … The following holds for each such B": state that these are
  the B in the 1 − o(1)-mass good set of the discrepancy statement. The count is unaffected.
* **S3.** The label could name the GRH prime count for C (the prime C in [exp(.0008m), 2exp(.0008m)]) explicitly. It is
  covered by "§18 inputs".

## Verification detail

**(9) and the exit.**
* From 4etf ≡ 1 and pf ≡ −t (mod B): B | p + 4et² and B | 4epf² + 1.
* Conversely the linked roots satisfy 4et·(−t/p) − 1 ≡ 0.
* With A′ = BH and H | S: A′ | pf + t and A′ = 4eft − 1, so 4eftv = pf + t + v. This gives
  4/p = 1/(etv) + 1/(petf) + 1/(pevf), which is the GEOM_LATTICE Type II normal form.
* Absorption of C | (H,S) is correct. H = C means w = 1 and an actual paid exit.

**Early control at 3361.**
* The Type II triples (841,290,8410) and (850,25,170) normalise to e = 29 (b,d,f) = (1,29,10) and e = 5 (5,34,1).
* Their coefficients are 1159 = 19·61, 33639 = 3·11213, 99 = 3²·11 and 679 = 7·97. Each contains a prime ≡ 1 (4) or 3²,
  or a prime that is positive at 3361 ≡ 1 (mod 840). So the §18 pool cannot produce them, as stated.

**§21 count and characters.**
* Projectors: (1−χ₄)/2 and (1+χ_{−ep})/2. On a modulus 4eP < p² with (P,4ep) = 1, the twists ψχ_{−ep} and ψχ₄χ_{−ep}
  carry p, so they are nonprincipal. Hence only ψ ∈ {1, χ₄} are exceptions; I also checked the cases e even (χ₈ twists)
  and e a square.
* Pr[B ≡ −1 mod 4e] = (2+o(1))/φ(4e), since B ≡ 3 (4) is forced by m odd.
* Point mass: p^{−.19+o(1)}, since m log L ≈ .01L. So #B ≥ p^{.19−.01−o(1)}.
* Mixing budget: (4eP)·L^{−9(m−a−1)} ≤ exp((1 + 5 − 6.75 + o(1)) m log L), using 4e ≤ 4p^{.01} = exp((1+o(1)) m log L).

**Two-coordinate discrepancy.**
* i·t + j·f ≡ (j − pi)·f (mod B′) by the linking, so the coefficient has one cosine per prime.
* j − pi ≠ 0 for 0 < ‖(i,j)‖∞ ≤ exp(.02m) < p. It has O(L/log L) pool-prime factors, and the chance that a pool draw hits
  one is O(L⁻¹⁹).
* Mean |cos| ≤ 1/√2 on the other primes, giving E ≤ (1/√2 + o(1))^{m/4} ≤ exp(−.085m).
* Markov at exp(−.03m), with a union over the exp(.04m) frequency pairs, M ≤ exp(.007m) and the m+1 choices of B′, gives
  exp((.077 − .085 + o(1))m) → 0.
* 2D Erdős–Turán–Koksma with J = exp(.02m) then gives O(exp(−.019m)).

**Absorption, sieve, valuation.**
* The lifts mod C² exist: put f ≡ −t/p (mod C²), so pf + t ≡ 0 (mod C²). Then v_ℓ(4etf−1) = v_ℓ(4et²+p), which is 1 for
  ℓ−1 of the ℓ lifts of t, since the derivative 8et is a unit.
* Window: t = b + C²s with s in an interval of normalised length η/C² inside one period. The same holds for f, so the
  joint main term is ρ = η²/C⁴ ≥ exp(−.008m).
* l | H costs φ(l)/l² (φ(l) pairs (t,f) with 4etf ≡ 1 mod l), with M = C²l ≤ exp(.007m) exactly at the budget. The
  remainder is Σ_{l≤e^{.005m}} φ(l)·e^{−.019m} ≤ e^{−.009m}, which is below ρ/log Z ≥ e^{−.008m}/m. The margin is thin
  but adequate.
* At r | B: exactly r of the r² lifts mod r² have 4etf ≡ 1 (mod r²), since the condition is linear and nondegenerate.
  Using B′ = B/r with M = C²r², each lift has window η/(C²r), so the bad mass is ρ/r. Summing gives
  m·ρ/L²⁰ = o(ρ/log Z). Note that Z ≫ L²⁰, so this step really is needed.
* w is coprime to 2e (from 4etf − 1) and to C (by the lift).
* w ≡ 1 (mod 4e) from BC ≡ −1.
* Ω(w) = O(log L).
* The prime C: GRH count with modulus 4e ≤ 4exp(.0001m) and the character at p. Reciprocity gives (−ep/C) = 1 from
  C ≡ 1 (mod 4e) and (C/p) = 1, including (2/C) = 1 when e is even. The main term exp(.0007m) dominates
  exp(.0004m)·L².
* The two-pool-prime alternative: inverse classes c, c⁻¹ ≡ 3 (mod 4); prescribe (p/r) = (−e/r).

**§22.** BCw = 4etf − 1 < 4eBC forces w < 4e, hence w = 1. The window gives η²B/C < tf/(BC) < 4η²B/C. The e-shift
identity 4e′tf − 1 = BC(w + 4tfj), with z unchanged, is correct.

**Replays and real examples.**
* The author's `z90_joint_twist.py` (0.8 s) reproduces every figure:
  * 3361: 2/388 paid, first (679,5,34,1), H = 1;
  * 11119687681: 9/387, (39,5,2,1);
  * 3153419441929: 300 labels, 14 paid, exactly one coprime H > 1: (719,20,212,17,401);
  * 3189177846574333650961: (263,2,31,35,33);
  * F4: 4, 7, 5 at 409, 577, 8813281;
  * shift example (167,3,58,6): w = 25, 25199401 ≡ 25 (mod 1392) divides z, e′ = 3023204.
* Independent brute-force replay (`/tmp/rj/r3b/indep_twist.py`). I found t by scanning 4et² ≡ −p (mod B), not by
  `sqrt_mod`. The label, paid and extra counts match at all six primes, every paid triple is an exact-fraction ES
  identity, and the shift example verifies.
* Both proper-subproduct examples are genuine Type II ES triples (exact fractions):
  * at 3153419441929: (788357594800, 227298473374242320, 199350834116933868444700), with H = 401 ≡ 1 (mod 80) prime;
  * at 3189…961: H = 33 = 3·11 ≡ 1 (mod 8).
* In both, B is a single prime ≡ 3 (4) with (−ep/B) = 1, so they lie in the §21 pool law. "B alone unpaid for any e′"
  also holds for 719: there is no divisor d of ((B+1)/4)² with 4d ≡ −p (mod B).

## Per-item verdicts

| item | verdict |
|---|---|
| (9) dictionary, exit criterion, C-absorption algebra | PROVED, elementary |
| §21 Theorem (count, two-sided windows, absorption, w roughness, sign freedom on C) | PROVED rel. §18 inputs + 2D ETK; S1 scope wording |
| prime-C and two-pool-prime instantiations | PROVED rel. GRH as in §18 |
| §22 analysis (w \| z outstanding; tf < BC ⇒ w = 1; e-shift) | correct |
| §22 panel and real exits | EVIDENCE, reproduced and independently replayed; the examples are genuine ES triples |

Triage NULL is confirmed. If FRONTIER records R3a, it can add that with variable e a near-full two-sided window is
constructible and that exactly one rough price w | z remains. Nothing for STATUS.

## Not checked
* The constants in the 2D Erdős–Turán–Koksma inequality, and in the sieve at s = 100.
* GRH effectivity.
* The §22 "next point of attack" beyond the single shift example.
* `notes/z84/BUDGET_MULTI.md` and `notes/z86/PAYMENT.md` comparisons.
