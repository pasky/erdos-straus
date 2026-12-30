# Hostile review E: z133 SIGNATURE at 38a5aaa63 (Opus, independent; targeted recheck)

Reviewer: Claude Opus (cross-lab review of Astra work). Object: `git show 38a5aaa63:notes/z133/SIGNATURE.md`. The diff
`5db77630f..38a5aaa63` touches only that note: d5bbae881 changed §1 and §4, and 38a5aaa63 changed §6. No scripts or data
were added. The focus is the §6 h=1 sign correction that reviews C and D raised (R1/F1), and the other new text since
5db77630f.

**Verdict: ACCEPT-WITH-FIXES.**
* The §6 h=1 correction is right, and with it the h=1 branch closes in every case (§1 below).
* The new §1 and §4 text checks out.
* The remaining fixes are form and label items that C and D already raised and the patch has not yet applied (§3). None
  of them affects a deduction.

This is no CLAIMED proof of ES. The note is a restriction on one source of signed terms.

Triage: BARRIER-SCOPED, which I agree with. Merge it with the WALDS, SIGNED S1–S3 and CAT4 §7 line in FRONTIER §6.
STATUS delta: none, which I also agree with.

## 1. §6 h=1: does the corrected proof close?

**(12).** By (8), for a good prime m in class c, `V_ξ(m²)=1−ξ(m)m^−h+ξ(m)²m^(1−2h)`. With A=0, (11) times `m^h` gives
`−R(c)+m^(1−h)R(c²)≤0`, as the patch now states.
* For h=1 this reads `R(c²)≤R(c)` exactly, for every m. The phrase "letting m tend to infinity" is harmless there.
* Apply it at −c. Since h=1 makes ξ odd, `R(−c)=−R(c)`, so `R(c²)≤−R(c)`.
* Together: `R(c²)≤−|R(c)|`. ✓

**(13).** `avg_c R(c²)=Σ_ξ e_ξ·avg_c ξ²(c)=Σ_{ξ²=1}e_ξ`. ✓ The map e↦R is injective by orthogonality, so e≠0 gives
`avg|R|>0`, and the inequality is strict. ✓
* Side consequence: c²=1 forces `R(c)=0`, because R(1)=A=0. In a purely quadratic mixture this gives R≡0, which matches
  SIGNED S2.
* The branch is not vacuous. On `(ℤ/56)^×` I replayed D's example: R=−1 on the squares outside the 2-torsion, +1 on
  their negatives, 0 elsewhere. It is real and odd, has R(1)=0 and satisfies every corrected (12). It gives
  `avg R(c²)=−2/3≤−avg|R|=−1/6`. Under the old target this vector would have made the main term positive, so the
  correction was needed.

**The target.** `Σe_ξv_ξ=A+δΣ_{ξ²=1}e_ξ`.
* A=0, e≠0: the sum is δ·(negative)<0. ✓
* A<0: the sum is negative for δ<|A|/Σ|e_ξ|. ✓
* A finite menu takes the minimum δ. ✓
* Reachability: for real odd ξ the target `(1+δ)L^S(1,ξ)>0`, and the preliminary product is positive, so the real
  logarithm is available. For complex ξ, conjugate logarithms are used. Extending by zero on even characters gives a
  real odd class function, and greedy signs reach it because each class has a divergent reciprocal sum with terms
  tending to zero. ✓

**Case map.** Every case closes:

| case | how it closes |
|---|---|
| h≥2, A<0 | margin A+O(Y^−h) |
| h≥2, A=0 | R≥0 and R≢0 give margin ≤−2·max R·(2Y)^−h. The error O(Y^−2h+Y^(3−3h)) is o(Y^−h) iff h>3/2 ✓ |
| odd h≥3 | R odd and R≥0 force e=0 (C's F5), so only A<0 remains |
| h=1, A<0 or A=0 | as above |
| mixed menu | the h=1 signs lie beyond the h≥2 prescriptions up to Y³; the h≥2 tail error is independent of those signs |
| cusp part | at most O(X^(2−κ)) exceptions in the dyad, which is negligible against ≫_{Q}X/log X progression primes even at κ=3/2 |

**(11) itself.** I rechecked:
* the cusp term at κ=3/2 is O_m(√l+1) = o(ml) by the good T(l²) recurrence and Deligne;
* the unary scale-one coefficient ψ(ml)·ml with ψ odd cancels when the ml≡±1 progressions are averaged;
* other unary scales cannot hit (ml)², because m and l avoid the unary support primes;
* the factor V(l²) tends to 1 for h≥1.

**(14).** I checked by hand that the bound survives with the new target:
* the PV cut;
* the square-pair term X·log T/T, which is o(1) after dividing by X/log X with T=(log X)^5;
* the off-diagonal term X^(3/4+ε);
* Siegel–Walfisz at moduli ≤ Q·T²;
* the random-tail error E|Z−1|²=O(Σ_{ℓ>Y}ℓ^−2).

Markov's inequality then gives positive lower relative density. **Conclusion: R1 is fixed and the §5 first bullet is
proved as stated.**

## 2. Other new text since 5db77630f (d5bbae881)

**§1: k≤p.** `kf=b+d≤2bd≤2ebd=(p+k)/2`. Equality would need f=e=b=d=1 and so p=2. ✓ Also k≡3 mod 4 holds, so the KIT §1
lift with `G=e, u=b, T₀=p` is legal: `d_KIT=gcd(b,bd)=b`, credit eb, debt 1. ✓

**§1: the tuples.** I replayed all six exactly, using Fractions.
* 409, 2521, 3361, 241 and 131 all satisfy (1), the formulas for f, k, d and x, and the identity
  `4/p=1/x+1/(pebf)+1/(pedf)`. Their normalized levels `e·gcd(b,d)²` are 1, 11, 5, 1 and 1, all odd.
* 105 gives x=27 with gcd(27,105)=3. ✓
* "b=1 miss at 2521": exhaustive over all e and f, using the bound A≤p+4e. There is no b=1 solution, and the least b is 2,
  with (e,A)=(2,111) and (11,87). ✓
* The ★ miss at 409, the II₁ miss at 3361 and the 4545 failure are cited and were not replayed. GEOM_LATTICE's census
  says 3361 is the unique zero of II₁∪I_q, which is consistent.

**§1, F1 screen.** I checked by hand that A≡−1 mod 4e gives (−e/A)=−1 for e odd, and also for e even, where (2/A)=1
since A≡−1 mod 8. A square root of an odd square p=m² is a unit mod A, because gcd(A,4eb)=1. ✓

**§4: raw tuples.**
* Type II: d=(fn+b)/A>0 and 4ebd=n+k, so n≥2ebd, and (e,b,d,f) with f|b+d determines the tuple. ✓
* Type I: for b≤t, `n≥d(4ebt−1)/(2t)≥3ebd/2` (this uses ebt≥1), and `mk=4eb(b+t)−(4ebt−1)=4eb²+1`. ✓
* In both cases the totals are ≪X^(1+ε) by the divisor bound.
* The generalized (4) contradiction needs only ΣT≪X^(1+ε) and the same fibre count, because the decoder output is now a
  tuple rather than a solution. ✓

## 3. Required fixes (by location)

All of these are form or label fixes, and all are inherited from C and D.

1. **§0 Review.** Still "none". Update it to list C, D and this file as cross-model reviews, with R1 rechecked here.
2. **§0 Result** (C F2). "every nonzero Eisenstein vector is strictly negative" is a category slip. It should say: every
   menu member with nonzero Eisenstein vector has `a_p(F)<0`, cusp part included, on a common set of primes of positive
   lower relative density inside 1 mod M.
3. **§0 Label and §5 Inputs** (C F4, D F1). Name the inputs §7 uses: nonvanishing at 1 of L(φ) for twisted newforms, and
   holomorphy and nonvanishing on Re s=1 of `L(φ×φ̄′)` for φ≠φ′ (Jacquet–Shalika/Shahidi). Today it says only
   "standard L-function nonvanishing at one".
4. **§5 Theorem, second bullet**, "finitely many fixed indices". C and D disagree here. My view: the phrase is correct
   (with D), since the indices are the squarefree unit scales t of the finitely many unary components, where n=t·k² is
   squarefree only at k=1. But §7 never says so (C's point). Add a half-sentence in §7 naming them.
5. **Optional.** §0 Result and Scope could mention that §4 now also covers raw Type I and II tuples. The other optional
   items in C F5 and D F2–F5 still stand: overloaded symbols (A, e, J, H, R, Y), 8·840·N being redundant, the remark
   on Zagier's weight-3/2 series, and the explicit exclusions in the §5 scope.

## 4. Coverage and what was not checked

**Checked:**
* the full diff 5db77630f..38a5aaa63, line by line;
* §6 in full (the (11)–(14) logic and the case map), by hand;
* the KIT lift conditions against KIT §1;
* the C and D reports, read for comparison.

**Computations.** These ran in one mktemp scratch directory (`/tmp/tmp.vsBv4UOS0n`), as one process each, with
ulimit -v 1 GB and well under 45 s:
* exact replay of the six §1 tuples;
* exhaustive "b=1 miss at 2521";
* D's (ℤ/56)^× example under the corrected (12)–(13).

A random-R sampling on (ℤ/56)^× found no admissible vector, because the constraints are too tight for random sampling.
It found no violation either. It is not evidence either way.

**Not checked:**
* §§2, 3 and 5 beyond rereading for consistency with the patch;
* §5.2's spectral argument and §5.3's (9) and the bad-sum matrices, which D checked numerically;
* §7's Rankin–Selberg step, beyond rereading;
* the ★ and II₁ misses and the 4545 claim, which are cited only;
* priority and literature.
