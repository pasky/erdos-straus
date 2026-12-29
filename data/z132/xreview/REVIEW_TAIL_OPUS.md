# Hostile cross-lab review of z132 TAIL (Opus) at `65863a2cc`

Reviewed: `git show 65863a2cc:notes/z132/TAIL.md` (165 lines; the only file in `git diff 471e59584..65863a2cc`, with no scripts or data).
Inputs read for the interfaces at the same commit: z131 THREE (all), SIDESTEP (all), MANY §§1,3–6 (targeted lines), MESH §§1,4 (Δ, (7)),
REACH §2, and HARMONIC §2 at `282c544aa` (an ancestor of `65863a2cc`). z131 inputs were taken as stated, with their hypotheses.

**Verdict: ACCEPT-WITH-FIXES.** Triage: **NULL** for STATUS, as proposed (conditional pointwise partial transfer). I agree with STATUS delta: none.
There is no CLAIMED proof of ES, no major flaw and no service issue.

## 1. What the note claims (restated)

Assume a two-drop supply at cost θ (`≥X L^{−θ−o(1)}` distinct b with (1)). TAIL then claims the following.
1. §3 restricts the third-landing columns to primes `≤exp(L^t)` and uses SIDESTEP's actual pair bound instead of (SM). This retains
   `X L^{−θ−o(1)}` b with a third Type II minimum z in `(Y,2Y)`, where `Y=X L^{−δ/2}`, the correction is `e≤exp(wL^t)`, and `t>2θ`.
2. §§4–5 put weight on the extensions so that every (z,e) has weight `≤L^{B+o(1)}`, with B as in (3). This uses an entropy bound
   `rΔ≤I+K_r` and the three-equal-residues lemma of HARMONIC at the class `PQ≡−1 mod e`.
3. §0 and §1 give `≥X exp(−L^γ)` distinct z for any `γ>4ℓ−2`. This uses §2's smaller-bank re-run of MESH/MANY, which reaches any `θ>2ℓ−1`.
4. §6 gives a fourth strict move, conditional on two things: a hypothetical supply with `θ+B<.5`, and the different-correction collision bound (10).

## 2. Line-by-line checks of the main deductions (all pass)

* **Lift algebra (§3 end).** `k=(p+4eu²)/n` with `u=(cj/e)z`. Integrality follows from `4cj≡1 (n)` and `n|z²+4pe`. Also
  `x=cjV′`, `nV′=p+(cj/e)z²`, `k≡3 (4)` from `p≡1 (8)`, and with `G=e` one gets `d′=(cj/e)(z,V′)`. Hence credit cj and debt z when
  `(z,V′)=1`, and `(z,V′)=1` holds since a common prime would divide p.
  *Replayed* on 400 random instances (p of about 10⁷–10⁸ in the six classes, e a squarefree divisor of c, z found by brute force).
  All the identities held, and credit=cj, debt=z held in every case. The size bounds `eu²≤p^{.2+o(1)}` and `k≥p^{.95−o(1)}` are correct.
* **Scales.** `n≤2XL^{ℓ−δ}`, so the arc gap `nL^{−ℓ+δ/3}≤2XL^{−2δ/3}<Y`. `2Y<X/4`, so `z<c`. At the fourth move,
  `8YL^{−2δ′/3}<YL^{−δ′/2}` once `L^{δ′/6}>8`. `x≍Xjj′≤XL^{2ℓ}` lies in `[p^.049,p^.051]`. In SIDESTEP §7 the allowance
  `x/|V|≤L^{1.39}≤L²`, `R²≤L^{1.25}` and `S²≤L^{1.39}` pairs all fit within `L^{30}`.
* **SIDESTEP without (SM).** I confirmed from SIDESTEP §7 that the proof gives `|𝔼1_Φ E_sE_u|≪L^{−100}` per pair before it
  weakens to (SM). The `.07` loss is therefore a presentation artefact, and dropping it is legitimate. `a₀=L^{−ℓ}R` does not depend
  on S, since the no-hit product over `(S,Z]` and the exact-m Stirling count are unchanged. The sieve period `exp(O(S))` is
  `X^{o(1)}`. The positive sum `∑(A_s+E_s)` has terms `≤2w²` in the Single convention. So the pair-count extraction "at least
  `L^{A−δ−o(1)}` pairs" is valid. In cells with `A(v)≤δ`, (6) is vacuous and the per-quadruple mass bound still holds with ≥1 pair (fix 5).
* **Cell masses (5).** The column count is Poisson-like with mean `tw+o(w)`. Mertens on `[L^{10⁹},exp(L^t)]∩M_g` gives
  `D_t(v)=t−v+v log(v/t)`. The F and c hits are disjoint, because a common prime would divide 4pg. Correct.
* **Handoff.** `min_v D_t(v)+vℓ=t/2` at `v=t/2`, and `.9ℓ=.6238>1/2`. Exceptional c times `m(c,g)≤L^Δ` with `Δ≤I` gives
  `≤XL^{−t/2+δ}` b, which is `o(XL^{−θ})` when `δ<t/2−θ`. The zero-column cell and the `O(XL^{−7})`, `O(XL^{−30})` terms
  times `L^{Δ}≤L²` are harmless. Correct.
* **(7) retention.** b in a cell `≤X L^{−I−D_t(v)}·L^{Δ}`, so cells violating (7) by ε lose `XL^{−θ−ε+o(1)}`. Valid with the slowly
  vanishing tolerance described. It uses only upper bounds, so no independence conditional on arrival is involved. Correct.
* **Entropy bound `rΔ≤I+K_r`.** Unprofiled: the concave maximum is at `y=2^r`, with value `2^r−1−r`. Profiled with a=1: the
  derivative `r log(y/(y−1))−log y` is strictly decreasing. The prefix-sum argument (width `Nh=1−η<1`, `K_r≥0`, nonnegative suffix
  costs) is correct. The profiled H is exactly MESH's `H_a` (MESH Δ(t) line 62 and (7)). REACH §2 is the `2^{m_i}` relaxation of the same bound,
  so "keeping `binom(m_i,j₀)`" is the honest undo. Replacing a by 1 is trivial, since `a=⌊hw⌋/(hw)=1−O(w^{−.9})`.
* **B formula.** From (7) and `rΔ≤I+K_r`: `(r−1)Δ≤K_r+θ−D_t(v)`. The minimum of `D_t(v)+(r−1)vℓ` is at `v=t2^{1−r}`, with value
  `t(1−2^{1−r})`. The cap needs `.9ℓ(r−1)≥1−2^{1−r}`, which fails for `r<r₀=1.30954` (computed). All three rows (1.43, 1.8, 2) are
  above `r₀`. Correct.
* **§5 repeats.** `n≡−1 (e)` because `e|c`, so `P≡−Q^{−1} (e)`. That is one class per Q, with `(Q,e)=1`. The 23-giant bound is
  generous: `z²+4pe≤X^{20+o(1)}` gives at most 20. The HARMONIC §2 proof uses only `(P_i,2pe)=1`, `lcm≤X^{.3}<Y`, squarefree Venn
  parts and the determinant/spacing argument. I re-derived three things:
  - primitive lattice points in a box with pairwise determinants `≥e` number `O(1+Z/e)`;
  - `∏Z_i≥e²` from consecutive *positive* determinants;
  - the cost `e^{−4/3}`, extremal at `Z_i=e^{2/3}`.
  Summing over all `e≥L^{10⁹}` gives `XL^{12−10⁹/3}`. The `n+1` many-prime deletion saves every power of L, and the exponent-vector
  j count is `exp(o(w))`. The multiplicity is at most 46·L^{o(1)} quadruples at each (z,e). Correct.
* **§6.** `(∑_{z∈E}R)²≤|E|∑_zR²` splits into a diagonal part `M L^B` and the off-diagonal part (10). The resulting requirement is
  `θ+B+δ′<.5` and `δ′<ε`. Disjoint giants: `gcd(n,n′)|4p(e−f)` reduces to `gcd|e−f<Q`. *Replayed* on 19,966 random
  `(p,z,e≠f)`: the odd, p-free part of `gcd(z²+4pe,z²+4pf)` always divides e−f. For (9): `D_1(.5)+.5ℓ=.5`.

## 3. Numerical replays (mpmath, 40 digits; a single process of a few MB, under 5 s)

|claim|replay|status|
|---|---|---|
|`4ℓ−2=.772588…`, `2ℓ−1=.386294…`|.7725887222, .3862943611|✓|
|THREE cost `2ℓ−1+.004`|.3902943611 (≤ .3904)|✓ (see fix 2)|
|`K_{1.43}=2^{1.43}−2.43`|.2644672|✓|
|r=1.8 zero in (2.50363, 2.50365); K<.43784|y*=2.5036362, sign change confirmed; K=.4378315|✓ (margin 8.5e−6)|
|r=2 zero `(3+√5)/2`; K<.58046|y*=2.6180340; K=.5804576|✓ (margin 2.4e−6)|
|cap `.9ℓ(r−1)>1−2^{1−r}`|.2682>.2577; .4991>.4257; .6238>.5|✓|
|t=.7813, δ=.0001, r=2: `X L^{−.971}`|θ+B=.97071|✓|
|t=1: `X L^{−.862}`|θ+B=.86136|✓|
|`δ<t/2−θ` at t=.7813|.00025>.0001|✓|
|§6: θ≤.145 unprofiled, ≤.215 profiled (δ=.0001)|thresholds .145614, .215406|✓|
|vanishing-δ thresholds >.14564, >.21544|.1456441, .2154505|✓|
|row optimality (not claimed)|best r for the threshold: 1.43 (unpr.), ≈1.795 (prof.)|rows are essentially optimal|
|row optimality at the actual supply (not claimed)|t=1, δ=0: best r≈2.14 gives B=.4658 versus .4710 at r=2|optional improvement (fix 6)|

The atanh-series error formula `2|u|^{81}/(81(1−u²))` is the correct tail bound.

## 4. Critique, challenges and debate

1. **The headline constant rests on the least-reviewed part.** `γ>4ℓ−2` requires §2's re-run of MESH and MANY at bank exponent
   α<.002. THREE as pinned gives only `θ=.390294…`, hence `γ>.780589`. I spot-checked every α-sensitive step of MANY that the note
   lists and found α-uniform margins:
   - §5 spacing: `w−d/6+d/138.6≤w−d/8`, `l=⌊d/20⌋`, `log(m′/l)=O(log log w)`;
   - (4) at `q≤.04 log w` costs `w^{.56}=o(d)`;
   - `T_*`, `3d/q=O(d/log w)`;
   - the different-g discard `2^{−w+5d/3}`;
   - (5) errors `o(d)`.

   So I accept the adaptation **as a sketch**. It is still a modification of the proofs, not a citation, and §0 should say so (fix 1).
2. **§3 is likewise a re-run rather than an invocation.** It changes S (to `L^{ℓ−δ}`), the column set (shortened, nonempty subsets),
   the COVER arc (all m medium primes, exponent `ℓ−δ/3`), and the bound used (the §7 pair bound instead of (SM)). None of these
   changes breaks a hypothesis that I could find: `S<L`, the lower cutoff exceeds S, `R≤L^{.624}`, and the §5 short-variable range
   does not depend on S. However, the COVER spacing lemma at fixed arc slack `δw/3` (failures `exp(−Ω(δ w log w))`, union over
   `≤L^{1.4}` pairs) was not re-derived in the note. I checked it only in outline against MANY §5's version.
3. **§6 is structurally out of reach, not just numerically.** Every currently available supply goes through MESH's launch, whose
   profile cost is `D(2)=2ℓ−1=.386`. That is far above the `.215` (profiled) or `.1456` (unprofiled) needed for `θ+B<.5`. The note
   says only that the `.3904` supply "does not fit". It should state that the gap is the launch-cost barrier and is not closed by
   tuning r, t or δ. At the actual supply, even r-optimised, `θ+B≈.856`.
4. **What the distinct-z gain is worth.** `X exp(−L^γ)=X^{1−O(L^{γ−1})}`. Before TAIL, the trivial division over e already gave
   `X^{1−o(1)}` distinct z (with `exp(−L^{1−o(1)})`). The improvement is in the second-order exponent. The structural content is
   the per-(z,e) bound (3), which §0 correctly says is "not an inverse log density". The note does not overstate this. I record it so
   that nobody later promotes "distinct z" as a density gain.
5. **Falsifier screens.** F1–F4 are appropriate. Nothing in TAIL predicts a solution at 131, 241, 4545, 409, 2521 or 3361, and p is
   held fixed throughout.

## 5. Required fixes (by location)

1. **§0 Label.** Add that §2 (MESH/MANY at a smaller bank α) and §3 (SIDESTEP §§1–3,7 and COVER §§1–2 at `S=L^{ℓ−δ}`,
   shortened nonempty-subset columns, all-m arc, §7 pair bound instead of (SM)) are **new, unreviewed proof adaptations made in this
   note**. Add to §0 Result: "with THREE as pinned, `γ>.780589…`; the constant `4ℓ−2` uses §2's smaller bank".
2. **§1, "At the actual THREE supply".** Write `θ=2ℓ−1+.004=.390294…(≤.3904)` instead of the bare `.3904`.
3. **§6.** Either give a source for "`.1433` … if it were the cost of (1)" or delete it. The number appears nowhere else in `notes/`.
4. **§6.** Add one sentence: any supply via MESH's launch costs `θ≥2ℓ−1=.386>.2155`, so the diagonal test fails structurally for the
   current launch family.
5. **§3, after (6).** For cells with `A(v)≤δ`, say that (6) is vacuous (the whole cell may count as exceptional), and that "≥`L^{A−δ}`
   pairs" means ≥1 there. §4's mass bound remains valid.
6. **§5, first paragraph (minor).** The "equivalently … when `(z,e)=1` (the forward implication is always valid)" detour is
   confusing. `PQ≡−1 (e)` follows directly from `e|c`, and `(z²+4pe)/n≡−z² (e)` holds unconditionally. Optionally, note in §1 that
   r≈2.14 gives `θ+B≈.856` at t=1.
7. **§0 Result (wording).** Change "The label has a giant prime" to "the label `n=4cj−1` has a prime factor `Q=X^{1−o(1)}`".

## 6. Coverage: what was checked and what was not

Checked:
* every displayed deduction in §§1, 3 (interfaces), 4, 5 and 6, by hand;
* the numerics of §§1, 4 and 6, by replay;
* the lift identities and the gcd/disjoint-giant lemma, by toy replay;
* the HARMONIC §2 proof of the e^{−4/3} lemma, re-derived;
* MESH Δ/H_a and REACH (5)/(6) for the profiled undo;
* the SIDESTEP §7 pair bound;
* MANY's α-sensitive lines.

**Not checked:**
* the proofs of INTERSECT (1),(9), SIDESTEP (4), Hughes internals, GRH inputs, MESH §§3–5 and MANY §§2–4 beyond the α-dependence;
* COVER's spacing lemma at fixed arc slack (outline only);
* the CHARGE §3 lock;
* the identity of MANY's 𝓜* with M_g, taken from the note (consistent with MANY §1's allowance of extra deletions);
* any asymptotic-scale or effective-onset question (the note claims none).

No compute beyond the two scripts above (each under 90 s, in an mktemp scratch directory).
