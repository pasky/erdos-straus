# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R2c (final)

**Assigned range.** `bf8cedb21..4bd419316`, a single commit `4bd419316`. It touches:
* `notes/z92/ADVERSE.md`: §0 and the §13–14 relabels, plus the new §§15–17;
* `scripts/z92_adverse_mixed.py` (new).

I read these via `git diff`/`git show`. I did not review uncommitted changes.

**Dependencies.**
* The R2/R2b identities: the pinned equation `cN²−pbW²=E(b−pc)` and the §13 short-height bound (both checked in R2b).
* Pell theory: the unit group of an order is ±(cyclic), and solutions of x²−My² = 1 and = 4 are convergents.
* Legendre's convergent criterion.
* GEOM_LATTICE Thm 3: Type II gaps c have (c/p) = −1.
* Dirichlet.

**Replay coverage.**
* I replayed the author script as committed: `mixed.py`, 0.19 s, all lines reproduced.
* I also ran independent scratch code in `/tmp/rev92f`. Each run took under 90 s, under `ulimit -v ≤ 2 GB`:
  * my own continued-fraction unit finder, which searches norm 1 and norm 4 separately and picks the smaller unit by size, applied to both §16 examples;
  * an exhaustive test of the §15 payment rules over 31496 unit applications;
  * a sweep of condition (17) over 493,035 (b, c) pairs.

**Verdict.**

| Item | Verdict | Status |
|---|---|---|
| §15 budget, (16) invariance, two-label theorem | **ACCEPT** | PROVED |
| §15 seed and half-unit payment theorem | **ACCEPT** | PROVED |
| §16 examples | **ACCEPT** | upgradable from EVIDENCE to **CERTIFIED** (two engines) |
| §17 sufficiency of (17) and the c ≤ 27 obstruction | **ACCEPT** | PROVED |
| R2b fixes | applied | |

* I found no mathematical errors. Only small label and redundancy items remain (§E).
* There is no CLAIMED item and no contradiction with earlier results.
* None of this warrants promotion to the master files. Triage NULL is fine.

## A. §15: mixed roots, budget, norm action

**Budget.** For a point on (15) with W ≠ 0, W² ≡ 1 (c) and 4E | W², set D = W²/E.
* D ≡ E⁻¹ ≡ −p⁻¹ (c), so c | 1+pD, and a ≡ c⁻¹ ≡ 3 (4).
* Multiplying out gives `c·EF = E(b+pbD−pc) = c n²`, so n² = EF.
* n ≠ 0 because n² ≡ b² (p), hence F > 0.
* All three pair products are squares.
* Conversely, every triple has W² = DE ≡ −(ac−1) ≡ 1 (c).

**Action (16).**
* It preserves the form with factor U² − MV². This is a hyperbolic rotation in the coordinates (√c·n, √(pb)·W).
* For integral U, V: W′² ≡ U²W² ≡ W² (c).
* 4 | G and gcd(c, 4E) = 1 give 4E | n², so n and W are multiples of the minimal r with 4E | r². Payment is therefore invariant in both directions.

**Labels.**
* U² ≡ 1 (p), so U ≡ ±1. After normalising the sign at p, t′ ≡ σU·t (mod b).
* η = σU is multiplicative: (U₁U₂ + MV₁V₂) ≡ U₁U₂ mod pb.
* η² ≡ 1. The unit group is ±⟨ε⟩, so at most two labels arise. ✓

**Redundancy (optional).** Under the stated hypotheses (p ∤ c, b < p), v_p(M) = 1. So M is **never a square**. The "square M" clause in §15 is vacuous, and so is "M nonsquare" in §17.

**Seeds.** sympy-level algebra confirms `c(b+σp)² − pb(c+σ)² = −EG` for σ = ±1.

**Half-units.**
* u² − Mv² = 4 with u, v odd forces M ≡ 5 (8), hence E ≡ 4 (8).
* Both transformed entries are integral, since b ± p and c ± 1 are even.
* `2W′ = (u+σpv)(c+σ) + vE` is verified by expansion.
* `(u+σpv)(u−σpv) ≡ 4 (mod E)` because M ≡ p² (E). So at each odd prime ℓ | E, the odd ℓ-part of E divides W′² iff it divides (c+σ)².
* 2-adic part:
  * σ = +1 always gives W′ ≡ 2 (4), so the plus seed is never paid by a half-unit, even when it is already paid.
  * σ = −1 gives 4 | W′ iff u − pv ≡ 2 (4).
* E > 4 excludes simultaneous regular payment, because gcd((c−1)², (c+1)²) | 4.

**Exhaustive replay.** I took p ∈ {73, 97, 193}, all b < p, all c ≤ 119 with c ≡ 3 (4) and E > 0, the first ≤ 3 units of each order (integral and half), both seeds and both signs of V. That is 31496 applications: 25080 integral and 6416 half. **0 mismatches.**
* Integral units preserve the payment status of each seed.
* The half-unit rule predicts payment exactly. 16 half-unit applications are paid.

## B. §16: two genuine mixed lifts at 3361

**Independent engine.** It runs the continued-fraction expansion of √M, records separately the first norm-1 convergent and the first convergent of norm 4 with u, v both odd, and chooses the smaller unit by size. Both were scanned within a full period. The criterion is valid:
* `|u/v−√M| < 2/(v²√M) < 1/(2v²)` for √M > 8.
* A primitive norm-4 solution with M ≡ 1 (4) has u, v odd.
* Only the next convergent can halve the ratio v/h, because q_{k+2} > 2q_k.

The author's guard implements this.

**b = 39, c = 99, E = 500 (plus seed, already paid).**
* M = 12976821 ≡ 5 (8), but no norm-4 odd convergent exists, so the fundamental unit is integral.
* It is at index 47, with U of 77 bits.
* Both signs of V give paid points, with t ≡ 14 (39), t ≡ 1 (4) and 8b | t² − 1, of 74 and 78 bits.
* 14 ≡ 1 (13) and ≡ −1 (3), so the label is mixed. Also η = 14 and 14² ≡ 1 (39).
* Neither point is a solution, so t ≠ 1. ✓

**b = 51, c = 43031, E = 2191220 = 4·5·331².**
* (c/p) = −1.
* (c−1)²/E = 845, and (p−b)²/E = 5, so this pair is reachable by the direct search.
* An integral unit appears at index 12207, but the half-unit at index 4065 is smaller. U = u/2 has 7018 bits, so u has 7019, as stated.
* V < 0 gives a paid point, with t ≡ 16 (51) (≡ 1 mod 3, ≡ −1 mod 17) and |t| of 7023 bits.
* V > 0 is unpaid, with W ≡ 2 (4). Here u − pv ≡ 0 (4), exactly as the §15 rule predicts.
* 4E ∤ (c+1)², because 331 ∤ 43032.

So "no regular candidate at this b, c" holds, and so does the falsified inference from "coherent negative mixed data" to a solution at the same pair.

All coordinates match the author exactly. Since both are exact computations from two independent engines, the §16 label can become **CERTIFIED**.

## C. §17: the nearest-unit reduction and c ≤ 27

**Sufficiency.**
* In hyperbolic coordinates, unit powers translate z by L = log(U+V√M) and preserve payment.
* After moving into |z| ≤ L/2: n² ≤ EG·sinh²(L/2)/c = EG(U−1)/(2c).
* (17) then gives |n| < T = p√(8b+1) − b. By §13 this forces t = 1, which is an actual solution. ✓

**Obstruction.**
* G > 2pc/3, because b < p ≤ pc/3. Also T² < 9p²b. Together these give U−1 < 27pb/E.
* M = p(p+E), so U = pm+ε.
* U > pV gives m ≥ V. The case m = V would force EV = 2ε, which is impossible.
* From the expansion, `p(m−V)(m+V) = EV² − 2εm`.
* Case E > p: c < 54/(2−2/p). This is about 27.4 at p = 73.
* Case E ≤ p: V²/(m+V) ≤ m/2 and b ≤ 2p/c give 1 ≤ m−V < 27/c + 3/p. So c < 27/(1−3/p), about 28.2 at p = 73.
* With c ≡ 3 (4), **c ≤ 27** in both cases, for all p ≥ 73. ✓
* On primes p ≡ 1 (mod 8·∏_{3≤ℓ≤27}ℓ), every c ≤ 27 has (c/p) = (p/c) = +1. GEOM Thm 3 then excludes every such slot.

The progression conclusion is correct.

**Replay of (17).** For p ∈ {73, 97, 193, 241, 3361}, I took all b < p, all c ≡ 3 (4) up to 1999 with E > 0, and searched for the smallest integral unit with U < 1 + 2cT²/(EG). That is 493,035 pairs.
* Only one pair satisfies (17): at p = 73, with c = 3.
* None does at 97, 193, 241 or 3361.

So the bound c ≤ 27 holds with a wide margin. It is not shown to be sharp, and the note does not claim that it is.

**Scope sentences.** These are accurate:
* "c ≪ 1+K² for T ≤ Kp√b";
* the prime-power escape, where the true first root is about 2pb;
* the b = 39 failure even with T = 25p + b, which `mixed.py` asserts. I checked that t = 25 is the least nontrivial root: 25 ≡ 1 (3), ≡ −1 (13), and 624 = 16·39.

## D. Exact domains

| Section | Hypotheses | Remarks |
|---|---|---|
| §15 | 3 ≤ b < p; c > 0 with b, c ≡ 3 (4); p ∤ c; E > 0 | G > 0 is automatic. M is a nonsquare ≡ 1 (4). The half-unit statements need M ≡ 5 (8), which they derive. |
| §17 | the same, plus p ≥ 73 and any integral unit | c ≤ 27 is uniform in p ≥ 73. |
| §16 | specific exact instances at p = 3361 | The minimality claims are confined to "first unit". The mixed-lift identities do not depend on minimality, as the note says. |

## E. R2b fixes and remaining items

**R2b fixes**, all applied:
* the 3361 exclusion is now CERTIFIED for all branches and inputs;
* the pressure test cites two engines and 20513 primes;
* the §0 Review line cites R2b and says that §§15ff were unreviewed.

The optional items (stating the §F equivalence; a prime count printed by `pressure.cpp`) were not adopted. That is acceptable.

**Required (labels only).**
1. §16: change "EVIDENCE (one exact engine)" to **CERTIFIED**, citing the author script and the independent Opus CF/units engine (§B). Update the §0 label line.
2. §0 Review line: add this R2c review for §§15–17.

**Optional.**
* Drop or annotate the vacuous "square M" / "M nonsquare" clauses (v_p(M) = 1).
* Note that half-units never pay the plus seed, even when it is already paid. This is slightly stronger than "only if already paid".
* Note the empirical (17) margin: one admissible pair (c = 3, p = 73) across the sweep.

## F. Not checked
* Asymptotic sharpness of 27, or of the constants 54 and 27/c.
* Whether "well-centred" orbits occur systematically. The note correctly does not claim either way.
* External priority of the Pell orbit/label lemmas.
* Primes other than 3361 for §16.
