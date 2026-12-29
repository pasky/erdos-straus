# Hostile review: z131 COUNT at `e3bf33684` (Opus)

Reviewed: `git show e3bf33684:notes/z131/COUNT.md`. The diff `a0563abc2..e3bf33684` contains only this note: no
scripts and no data. Inputs taken as given: DENSE §§1–3 at `76f61b8d4` and FLIP §3.1 (the "uniform variant") at
`56f6ae5e3`.

This review is independent. I did not read the separate Opus review `REVIEW_COUNT_OPUSB.md` (`71c12f81c`) before
writing it.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are form and scope only, and the theorem is unchanged.

* Triage NULL (partial descent input) is right, and so is STATUS delta none.
* Nothing here is a CLAIMED proof of ES, and nothing in it bears on the ES conclusion.
* I found no mathematical error in §§1–3 relative to the stated inputs.
* Every decimal claim was replayed (§3 below).

## 1. What the note does, and why it is correct

**The ledger.** Write μ for the normalized count and ν for the normalized W-sum. Fix a joint profile (v,t), where v is
the M-prime count of b and t_i is the per-block count of F-primes.

* COUNT (4) bounds the profile class by `L^{−D_S(v)−I(t)}`, with `I(t)=Σ_i h D(t_i)`.
* FLIP §3.1 bounds `W≤L^{ε+Δ}`, where Δ is the prefix maximum of `Σ_{i≤s} h(H_a(z_i)−1)`.
* The pointwise inequality (6) gives `Δ≤c I+o(1)` with `c=.579`. For every s, `Σ_{i≤s}≤c Σ_{i≤s} h D(z_i)≤c I`
  because D≥0, and rounding `z_i` versus `t_i` costs `O(1/(hw))=o(1)`.
* So
  `ν(E∩(v,t)) ≤ L^{ε+o(1)−[max(β,D_S+I)−cI]}`,
  and the bracket is at least `max(D_S, (1−c)β+cD_S)`. Take either the second entry alone, or the convex combination
  with weights `(1−c, c)`.

This is (7). It is valid for arbitrary E, because the only fact about E that it uses is `μ(E∩class)≤min(μ(E),
class mass)`. I checked the remaining steps.

* **Bookkeeping.** `D_S(v)≥D(v)−η`, because `D_S−D=−η−v log(1−η)≥−η`. The losses are `ε+η=.000025<.00003`. There are
  `L^{o(1)}` profiles because N is fixed and each count is `O(w)`.
* **Deletions.**
  * The tail `ω_M(b)+ω_M(F)>100w` has μ-mass at most about `(3e/100)^{100w}≈L^{−250}`.
  * FLIP's exceptional set has μ-mass `O(L^{−100})`.
  * Both are moved into ν by Cauchy–Schwarz against `E[W²]≤∏(1+6/r)=L^{6S+o(1)}`. Three membership states per used
    prime, each at most `2/r`. This is correct.
* **The joint profile bound (4).**
  * The hit events `r|b` and `r|b²+4p` are disjoint, since `r∤4p`.
  * The hit masses are `Sw+o(w)` for b, and `hw+o(w)` per block for F, using GRH from `L²⁰`.
  * Poisson/Stirling gives `L^{−D_S(v)}·∏L^{−hD(t_i)}`.
  * The Bonferroni truncation at order about `10⁴w`, against `exp(−2Sw)`, is fine.
  * All lists use `O(w)` primes at most `exp(L^S)`, so moduli and term counts are `p^{o(1)}`.
* **Interface with FLIP.**
  * COUNT's `h=S/N≤.00001=ε/2` with `ε=.00002`.
  * α=.60 lies in `[.5,1]`; `η≤.01`; `B≤L`.
  * It uses FLIP's unrounded `max(t_i,α)` option; A₀=100.
  * The W definition (DENSE §1, equal blocks of `[0,S]`) is the same object in both notes.
* **Interface with DENSE.**
  * COUNT uses the first inequality of DENSE (1), valid for η≤.01.
  * `η+S D(.6)≤.0935092<.09351`, with margin 4·10⁻⁷, which is fine since it is fixed against `o(1)`.
  * `B≤L^.15` holds in (3).
* **The (3) argument.**
  * Deleting `O(L^{−.09355})`, `O(L^{−1})` and `O(L^{−47})` leaves `(1−o(1))L^{−.09351}`. Pigeonhole over `O(w)`
    values of v follows.
  * (2) with β=0 forces `D(v)≤.09355`, since `.00003−.09355=−.09352<−.09351`.
  * The contradiction with `β=.2222−1.375D(v)` leaves saving `.0935162+.000125D(v)>.09351`.
  * The conclusion holds exactly, with no o(1), for large p, uniformly in v and B.

**The sharpness of the interpolation.** The constant is essentially optimal. The best c in
`H_.6(z)−1≤cD(z)` is `c*=.5789919`, at `z*=1.914435`.

* Against FLIP's bound, (1) and (2) are therefore sharp for this method. Consider the adversarial class
  `t_i=z*` on a prefix of blocks with `I=β`. If W attains FLIP's bound there, then `ν≈L^{−(1−c*)β}`.
* The limits of the method are `β>(.0980+ε)/.421=.23283` for (1), so `.233` is near-tight. For (3) the limit is
  `D(.6)/(1−c*)=.222097`, so `.2222` keeps `10⁻⁴` of slack, consumed by `.00003` and the `.09351` rounding.
* Across `a∈[.5,1)` the quantity `D(a)/(1−c*(a))` is minimized near a≈.6:

  | a | D(a)/(1−c*(a)) |
  |---|---|
  | .55 | .2230 |
  | .60 | .2221 |
  | .65 | .2272 |
  | .70 | .2377 |
  | .90 | .3229 |
  | →1 | about .386 |

* As a→1 we have `c*→1`. Indeed `H_1(z)−1−D(z)=z−2−(z−1)log(z−1)≤0`, with equality at z=2. So DENSE §4's `a_i=1`
  route gives nothing for distinct counts. The choice a=.60 is near-optimal for COUNT's purpose as well as FLIP's.

## 2. Critique and debate

**D1. Calibration COUNT supplies but does not state (a recommended fix).**
* (2) with β=0, summed over v, gives total `ν(all b)≤L^{.00003+o(1)}`. Indeed `max_v L^{−D(v)}=1`.
* DENSE (`a2037c810` calibration) gives `ν(all)≥1−o(1)`.
* So the total W-mass is `L^{o(1)}` up to `L^{ε+η}`. DENSE's arrivals then carry a share of at least `L^{−.09351}` of
  the total W-mass.
* This is the cleanest statement of what DENSE (1) means. It is a better upper calibration than DENSE's
  incidence-mass bound `L^{S(1−D(.6))}`. It should be one sentence in COUNT §1.

**D2. `.2222` is the W-only worst case, not the expected truth. The note's scope already says this, but it should be
quantified.**
* The argument allows all arrivals to sit at the profile `t≡z*≈1.914`, where W is largest relative to its cost.
* DENSE's lower bound, however, is an **incidence** count `(P,q,b)`. Heuristically, the expected incidences on a profile
  t are about `L^{Σh(H_a(t_i)−D(t_i))−1}`. This is strictly concave with maximum `−D(.6)` at `t≡1+a=1.6`.
* DENSE nearly attains it (loss η). So the incidences should concentrate near `t≡1.6`, where W is at most
  `L^{S(H(1.6)−1)}=L^{.0585}`.
* Proving a matching **profiled first-moment upper bound** for incidences would give `μ(A)≥L^{−D(1.6)−O(√η)}=L^{−.152}`,
  better than `.2222`.
* That upper bound is non-trivial: `m=Pq>X/B` exceeds the period, so an equidistribution of short-interval roots jointly
  with the M-profile is needed. It is not owed by this note.
* A naive heuristic for the true distinct count is about `L^{−D(t₀)}=L^{−.1008}`, where `H_.6(t₀)=1` and `t₀=1.4815`.
  So even heuristically, an **unweighted `.10` target at a=.60 is slightly out of reach**: .1008>.10.
* All of D2 is **Assessment/heuristic**, by my hand computation. It is not a claim against the note. It matters for
  target-setting: do not set "unweighted X/(BL^.10) arrivals at a=.6" as a target.

**D3. Applications.**
* FLIP (1) bounds the non-good set by `ν≪L^{−.13}`, which is smaller than `L^{−.09355}`. COUNT (3) therefore gives at
  least `X/(B L^{.2222})` distinct **good** arrivals for FLIP's `B=lcm(1..A)²≤L^.15`.
* This sharpens FLIP's stated `X^{1−o(1)}`. COUNT should state this corollary explicitly, because it is the main
  downstream use.
* (1) is useful only for bad sets controlled in μ alone. Sets already controlled in ν (like FLIP's) do not need it.
  Its threshold `L^{−.233}` is below the arrival count `L^{−.2222}`, so **a bad set must be relatively sparse even
  among arrivals** (factor `L^{−.011}`) before (1) can discard it. The note's sentence "(1) can be used to charge a bad
  set before choosing the profile" is true but should carry this caveat.

**D4. Stress points that held up.**
* Prefix maximum versus the full sum: handled by D≥0.
* `t_i<a` rounding: handled.
* β-uniformity: β enters only linearly, and no constant depends on it.
* The deletion of ν-mass `O(L^{−.09355})` is strictly lower order than `L^{−.09351}`.
* The v-range `(.599,1.49)`: the true roots of `D=.09355` are `.599911` and `1.46272`, so the stated range is correct
  and loose above.
* The "v≤.61 ⇒ L^{−.101}" claim: the value is `−.10054`, and D decreases on (0,1).
* B-uniformity holds.

## 3. Independent replay

Scratch was `mktemp -d`. I ran `uv run --offline --no-project --with mpmath`, with 40-digit mpmath plus exact
`Fraction` evaluation of the note's 40-term log series and tail bound, under `ulimit -v 2000000` and `timeout 60`. Each
run took under 1 s.

| claim | replay | ok |
|---|---|---|
| f(z)=H_.6−1−.579D, f'(1.91434)>0 | f' = +5.136e−5 | ✓ |
| f'(1.91454)<0 | −5.682e−5 | ✓ |
| \|f'(1.91444)\|<4e−6, f(1.91444)<−2e−6 | f'=−2.731e−6, f=−2.6616e−6 (series tail ≤1.4e−42) | ✓ |
| global max f | −2.6616e−6 at z=1.914435 | ✓ |
| concavity | f''=1/z−1/(z−a)−.579/z<0 (hand) | ✓ |
| D(.60)<.093505 | .0935046257 | ✓ |
| η+S D(.6)<.09351 | .0935092 | ✓ |
| .421·.233=.098093 | exact | ✓ |
| .421·.2222−.00003=.0935162 | exact; .579−.421·1.375=.000125 | ✓ |
| D(.599)>.09355, D(1.49)>.09355 | .094016, .104176 | ✓ |
| −.2222+1.375D(.61)≥−.101 | −.100541 | ✓ |

## 4. Required fixes (by location)

1. **(6) proof wording.** The tangent at the midpoint bounds f only near that point. State that concavity and the
   endpoint derivative signs place the maximizer in `[1.91434,1.91454]`, where the tangent error is at most
   `4·10⁻⁶·10⁻⁴`. The step is correct as intended, but "apply the tangent" alone does not prove a global bound. Also
   record that `c*=.578992`, so `.579` is the near-optimal constant.
2. **(2) quantifier.** Write `ν(E∩{ω_M(b)=vw})`, or "E contained in the profile-v class". Say that the implied constant
   is uniform in β, v and E.
3. **§0 Result.** State the ranges (`B≤L` for (1), `B≤L^.15` for (3)) and the mesh hypotheses `η≤5·10⁻⁶`, `h≤10⁻⁵`.
   The Result sentence currently omits them.
4. **§1 calibration (D1).** Add "(2) at β=0 gives `ν(all)≤L^{.00003+o(1)}`", so that DENSE's arrivals are at least a
   `L^{−.0935}` share of the total W-mass.
5. **§1 applications (D3).** State the corollary that there are at least `X/(BL^{.2222})` distinct FLIP-good arrivals.
   Caveat the "charge a bad set" sentence: the threshold `.233` exceeds the count exponent `.2222`.
6. **Sharpness remark (one line).** Add that `.2222` is the W-only worst case (the adversarial profile `t≡z*`). It is
   not an estimate of the arrival density; the heuristic is about `L^{−.10}`.
7. **Links and integration.** At `e3bf33684` the tree contains neither `DENSE.md` nor `FLIP.md` in `notes/z131/`, so
   the relative links are dead on this branch. Integrate after DENSE and FLIP. The pins `76f61b8d4` and `56f6ae5e3`
   are correct and should stay. The later DENSE §4 and its calibration edits do not alter §§1–3's theorem, which I
   checked against `c86bc08d7` and `a2037c810`.
8. **Review line.** Cite this review and OPUSB after the fixes. Both are Claude reviews of Astra work, which meets the
   cross-lab requirement. The label stays "PROVED relative to …". Note that the inputs DENSE and FLIP §3.1 are
   themselves internal-review-only.

## 5. Coverage

**Checked:**
* every line of §§0–3;
* every numeric claim (replayed);
* the interface conditions with FLIP §3.1's stated variant and DENSE (1);
* the Poisson/Bonferroni/CRT transfer, at the level of rigour of FLIP §2.2;
* the deletion arithmetic;
* the sharpness of the interpolation and the choice of a.

**Not checked:**
* the proof of FLIP §3.1 itself: the pivot and summation-by-parts moment bound, which is taken as the input;
* DENSE §§1–3, which was reviewed separately (`10d970796`, `a3aeb2754`);
* the GRH, Mertens and Bonferroni error terms beyond plausibility;
* the D2 heuristics, which are unproved and labelled Assessment;
* any Lean formalization (none exists).
