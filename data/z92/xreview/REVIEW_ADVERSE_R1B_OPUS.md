# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R1b

**Assigned:** `404eaf7e6..596e4ed3a` (one commit, `596e4ed3a`). It changes `notes/z92/ADVERSE.md` (new §§5–8 plus R1a
fixes), `scripts/z92_adverse.py`, `scripts/z92_adverse_fixed.py` and `scripts/z92_adverse_splits.cpp`. I read everything
through `git show`. I did not review uncommitted changes.

**Dependencies:**
* `SIGNED_REFACTOR.md` §2, the signed p-adic valuation lemma. I re-read the proof at lines 67–82 and it is sound.
* `notes/z84/GEOM_LATTICE.md` Thm 1(I) and Thm 3(b). These give the Type I parametrisation and (e/p) = −1, hence e ≥ q.
  I re-read both proofs.
* Elsholtz–Tao Prop. 1.7, via an adapted proof that I checked line by line.
* Dirichlet's theorem, for the sharpness families.

**Replay coverage.**
* All three author scripts were replayed as committed: the two Python scripts take 6.3 s and 0.5 s, and the C++ scan
  modes `50000` and `4000000 exact` take 0.02 s and 1.8 s. They reproduce every printed number in the note.
* I wrote independent scratch code in `/tmp/rev92b`. It uses numpy sumsets, sympy `divisors`/`isprime`/`legendre_symbol`
  and exact `Fraction` arithmetic in ℚ/4ℤ, with different loops and membership tests. Each run took under 90 s with
  `ulimit -v 900000`.

**Verdict:**
* §5 (R refuted): **ACCEPT**. It is a correct counterexample, and I replayed it independently.
* §6 (recurrent bound C | U, p ∤ C, log U ≤ p^{3/5+o(1)}): **ACCEPT**. PROVED rel. the cited lemma.
* §7 (crossing conductor bounds): **ACCEPT**. PROVED rel. GEOM_LATTICE Thm 3(b). Both constants are sharp.
* §8: **ACCEPT**. The dual-split exhaustiveness at 3361 is correct, the largest recurrent set exists and the procedure
  computes it, and the pressure numbers are correct.
* The R1a fixes were applied.
* I found no mathematical errors. The only required changes are small text and label corrections (§E).
* There is no contradiction with earlier repository results, no CLAIMED item, and no master-file promotion is
  warranted. NULL triage is acceptable.

## A. §5: the counterexample to Test R

Independent check (numpy sumset; sympy primality and Legendre symbols):

| p | L | q | checks |
|---|---|---|---|
| 876481 | 43758 = 2·3²·11·13·17 | 13 | prime; ≡ 1 (24); ≡ 361 (840); gcd(L,p) = 1; (p/13) = −1; 13 is the **least** nonresidue; \|V\| = 88; \|V+V\| = 3399; V ⊆ V+V (so the largest T is V itself, which contains 1); −V ∩ (V+V) = ∅ (silent) |
| 2473 | 3813984 = 2⁵·3²·17·19·41 | 19 | prime; ≡ 1 (24); ≡ 793 (840), so not in 𝔐; (p/19) = −1; least nonresidue 5 ∤ L, as the note states; \|V\| = 284; \|V+V\| = 35070; closed; silent |

* **Split data.** p mod m = 1321 = 34+1287 and 1321·265 ≡ 1. For 2473, 2473 = 136+2337 and 2473·6169 = 4L+1. All
  summands are divisors of L, and my own addition-chain generation confirms that they are generated.
* **The stated ES triples** for both primes are exact (`Fraction` check). So R is false at the primitive level, with
  the entire grid closed, and the label "Test R (false, §5)" is correct.
* **The C++ discovery reduction is sound.** Three plain divisors sum to at most 3L < 4L. Three p-multiples reduce to
  that case. Mixed triples reduce, after multiplying by p or p⁻¹, to "m − h·t is a sum of two divisors", with u ≤ 2L.
* **Consistency with §6.** The closed V at L forces L | U(p). I checked this directly:
  * 3813984 | U(2473), 140 | U(577) and 20 | U(409) (U computed from my own signed-triple enumeration);
  * at 876481, for every prime power Q ∥ L (2, 9, 11, 13, 17), I ran the §6 minimum-weight argument constructively on V.
    Each time it produced an exact signed triple 4/p = 1/X + 1/Y − 1/Z with Q | den(p/Z).

## B. §6: the recurrent bound and the Elsholtz–Tao adaptation

* **Finiteness.** U is well defined. In a one-negative triple, the least positive denominator x satisfies x < p/2, and
  for each x, (M − |k|·s)(M + |k|·s′) = M² gives finitely many solutions.
* **C | U.**
  * The minimum-weight vertex t among those with Q | den forces one summand to have weight ≥ w(t). Hence m ≥ 1.
  * Write z = m·d(t). Then den(p/z) is an integer multiple of den(t). I checked both cases: p | d(t), and p ∤ d(t)
    with p | m.
  * p ∤ C follows from the valuation lemma.
  * The finiteness remark is correct: A itself is closed via 1/d = 1/(2d)+1/(2d).
* **Shapes.**
  * Type I: I re-derived `pN(t+σb) = gbt(4N−τ)`, which forces bt | N = ebt, then e | g, and finally
    `4ebdt = p(t+σb)+τd`.
  * Type II: `x(σd+τb) = gbd(4x−p)` forces bd | x, then e′ | g, and finally `kf = σd+τb`.
  * The bounds x < p/2 (both p-free positive), x < p/3 (σ = −) and x ≤ p/3 (II) are correct.
* **Counting.**
  * Type I identities: `kt = σpb+τd` and `Hk = 4σeb²+τ` hold, so `|Hk|(ed)²(bd) ≤ 5x³`. The four "fixers" are correct,
    including `k | σp²+4τed²` (from 4ed·kt) and `k | σpb+τd`, and both right-hand sides are nonzero (parity; p ∤ d).
    The five-factor AM–GM gives min ≤ (5p³)^{1/5}. This yields **p^{3/5+o(1)}**, matching the Elsholtz–Tao exponent.
  * Type II: I verified the identity `(4efb−σ)(4efd−τ) = 4ef²p+στ`, the divisibility `k | σp+4τeb²` and the inequality
    `k²(ef)(eb)(bf) ≤ 4x²`. These give p^{2/5+o(1)}.
  * Coordinates are polynomially bounded, so log U ≤ p^{3/5+o(1)}. ✓
* **Replay.**
  * Signed-triple enumeration by the divisor method agrees exactly with a brute-force Fraction search at 73 (46 triples)
    and 97 (64).
  * Counts for 11 primes up to 601 and for 2473 (191) and 3361 (488) are consistent with the bound.
  * p ∤ U in all cases. U has 106 bits at 73 and 2284 bits at 3361, matching the author.

## C. §7: crossing conductors and sharpness

* **Analytic checks.**
  * The step conductor divides C = lcm(x,y,z)/p: reduced denominators can only grow under the m-scaling, and v_p(lcm) = 1.
  * Type I: C = ebdt = x·t because b, t, d are pairwise coprime. e ≥ q gives ed ≥ q and eb ≥ q, so
    C ≤ (p+1)x²/(kq). The maximum of (p+k)²/k on [3, 2p] is at k = 3 when p ≥ 73.
  * Type II:
    * (f, bd) = 1, so C = xf.
    * k ≤ b+d ≤ x/e+1, so k ≤ (p+4)/3.
    * I re-derived χ_p(bd) = (bd/k) = (−1/k) = −1 using b ≡ −d (k), quadratic reciprocity with k ≡ 3 (4), and the
      2-adic case k ≡ −1 (8).
    * Hence χ_p(ek) = −1, so k ≥ q or e ≥ q.
    * (p+k)(p+k+4)/k is decreasing for k < p+2.
    * The k < q branch is below the bound: the difference after clearing denominators is 2p²+2pq+3q²+6p−9 > 0.
* **Numerical check.** I enumerated all 2914 ordinary solutions at the primes p ≡ 1 (24) below 6000:
  * (p+3)/4 ≤ x ≤ C ≤ bound holds with no violation;
  * the step-class conductor divides C every time;
  * no denominator is divisible by p²;
  * the maximum of C/bound is 0.99983 for Type I and **exactly 1** for Type II.
* **Sharpness families.** I built both explicitly at the first admissible primes. Type I at p = 26881 (q = 11, k = 3,
  gcd(b,t) = 1) gives C/bound = 0.99996. Type II at p = 5881 (q = 11) gives C = bound exactly. Both residues (8 and 7
  mod 11) are nonresidues. ✓
* **Labels.** The scope sentence "for individual crossings, not growth of the least successful conductor" is correct
  and needed.

## D. §8: dual-split supply at 3361, the largest recurrent set, pressure tests

* **Derivation.**
  * (c,d) = 1, because c+d is a unit mod 4L. So cd | L.
  * e = (pc−1)/d ∈ [1, p).
  * p(c+d)−1 = d(p+e), so 4L/d | p+e, which gives e ≡ 3 (4), c | (p+e)/4 and z | (p+e)/(4c).
  * L < p³/4.
* **Independent enumeration.** My loop is over c ≤ p/2 and d | pc−1. This loop structure is not the author's e-loop.
  The bound c ≤ p/2 follows from cd | (p(c+d)−1)/4. It found 87 candidate L and confirms **the only L is 2824080 =
  1680·1681 = (p²−1)/4, with splits 1680+1681**. All prime factors (2, 3, 5, 7, 41) are residues. So the exhaustive
  claim is now two-engine. "EVIDENCE, single engine" can be upgraded to **CERTIFIED (two independent enumerations)**.
* **"Such a factor would itself give (★) by the u=1 test."** I did not check this against the repository's definition
  of the u=1 test. I did verify that an ordinary solution exists: if ℓ ≡ 3 (4) and ℓ | p+1, then x = (p+ℓ)/4 and
  ℓ/(px) = 1/(x(p+1)/ℓ) + 1/(px(p+1)/ℓ). That is enough for "cannot force a new case".
* **Largest finite recurrent set.** The result is correct.
  * The union of closed finite sets on the finite U-grid is closed and finite.
  * The generation proof works: order by w. If w(u)+w(v)−w(t) = 4m with m ≥ 1, then t = p·m/(m·d(t)) ∈ W with
    r = m | gcd. Otherwise both summands are strictly lighter.
* **p = 73 replay.** My independent full-closure engine (exact ℚ/4ℤ membership by `(r+4ks) | ps`, no cap, no label
  arithmetic) gives W = 74 atoms, 261 generated, a core of 89, conductor 6580080, and a crossing present. This matches
  the note.
* **p = 3361 replay.** 488 one-negative triples and 15 ordinary triples. Every ordinary triple has an empty core on its
  own grid (my peeling engine). The values C/gcd(C,U) = 19 and 653 for (841, 942210, 91836266490) and
  (884, 16978, 1940143972) match. The note's disclaimer about the full saturated core at 3361 is appropriately scoped.

**3361 scope.** Everything at 3361 is stated as a finite, fixed-p fact. Nothing claims emptiness of the saturated
core, and nothing conflicts with STATUS. STATUS lists 3361 as the unique II₁ ∪ I_q miss; 3361 still has 15 ordinary
solutions, and ES holds there.

## E. Prior R1a fixes and remaining text and label issues

**R1a fixes.**
* The justification for opposite-pair positivity has been added ✓.
* The essential link restriction is now stated ✓.
* The rescoped "weak absence EVIDENCE" for the old L ≤ 1200 screen is present ✓.
* The tautological parameter checks have been removed, and F2/F4 now say so ✓.
* Not done (it was optional): citing Lemma CT as the motivation for (p/q) = −1.

**Required (text and labels only).**
1. In §3, the Test R paragraph still says "Conversely, producing such a T … would then force an actual solution …
   Neither part is proved." Since R is now false, mark that converse as moot or refuted. Otherwise a reader skimming §3
   meets a live-sounding implication.
2. The §5 counterexamples are exact finite computations, now replayed by two independent engines. Label them
   **CERTIFIED**, not "EVIDENCE (finite tests)". The same applies to the 3361 dual-split exhaustiveness (§D).
3. Update the §0 `Review:` line to include this R1b review.

**Optional.**
* In §3, mark "Attack R first on these simultaneous splits" as historical.
* Triage could be METHOD-CX, but R never reached a master file, so a WAVES line is enough, and NULL is defensible.
* Note in §6 that the signed count p^{3/5+o(1)} mirrors Elsholtz–Tao's f(p) bound, so that nobody reads it as a new
  exponent.

## F. Not checked
* The external literature, including whether the C | U statement or the §7 sharp conductor bounds have priority
  elsewhere. Classical size bounds of this type are folklore-adjacent.
* The repository's precise definition of the "u=1 test" behind the (★) claim in §8.
* The ordering, cap and stopping logic of `z92_adverse_fixed.py`'s generation for p > 73. I used my uncapped closure
  instead, at p = 73 only.
* Saturated cores at any p other than 73.
* Completeness of the C++ scan (none is claimed).
* GEOM_LATTICE Thm 3(b) beyond re-reading its proof.
