# RESCUE — traps over arbitrary small windows; a positive circuit of unbounded necessary rank

## §0

Result: At **each** sufficiently large hard prime, over **every** small window and prescribed small factor (§1), one can force signed sites with no exit by any of the three pivots at either diagonal and neither direct cut at any product divisor. Failure of REM (15) is automatic by size at **any** site with `b/r>p+1`, including these. With the Hu count one can also make all primes of the nine numbers (7) absent from all ES denominators and pivot labels and from every entry of every positive site of defect `≤p^(δ/2)` (§4).

R2 result: A balanced obstruction on one pivot pays at arbitrary rank; infinitely often the **complete** positive list there requires rank `≍ω(x)→∞` to obstruct, with exactly one completion, of Type II; under Dickson this can be the first paying label across all three slots.

Label: PROVED §§1–3 and §4 avoidance for prescribed short lists, rel. [UNWIND](../z120/UNWIND.md) §12.2 short quadratic twist (Burgess shift and Weil), second derivative, Erdős–Turán, Mertens, lower-bound sieve, Elsholtz–Tao Prop. 1.7 for Type II, [REM](../z121/REM.md) §4 for geometric activation and §7 for its row invariant. §4 application to **all** outputs CONDITIONAL on OAI26 Thm A (`K=ℚ, r=1`; Lean statement replayed, unrefereed) via Hu Thm 1.1 at `k=3,4` ([HU](../z108/HU.md) §§1–2). The `f₃(4,n)` specialization alone does not suffice: `k=4` is within the audited theorem, not HU's finite replay.

R2 label: PROVED §§6–8 rel. Chernoff, the cyclic-group root bound, the divisor mean, fixed-AP PNT, Linnik and the uniform PNT with Landau–Page exception (Montgomery–Vaughan I Cors. 11.20, 11.10 via [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) §5 (14)); alternative scale in §8 rel. Dirichlet GRH ([z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, Lean check reported, unrefereed). §9 CONDITIONAL on Dickson twice, for `(M,8M−1)` and then the full system of affine forms (also Dirichlet for the primes of R and Pólya–Vinogradov).

Scope: R1 large reduced denominator `B`, growing defect, not the defect-five plants or global minimizers. Asymptotic only, numerically vacuous at tested sizes, no onset (§1). No obstruction to unrelated-label solutions or to general multi-step walks. R2 rank **among projected positive columns of (9) at the indicated pivot**, not arbitrary relations or other pivots. The prescribed-p theorem is an extraction; supply in §§8–9 selects p. No inference of ES or eventual ES.

Review: R1 §§1–5 at `c770876b9`, cross-model [Opus review](../../data/z122/xreview/REVIEW_RESCUE_OPUS.md) (`320d15f2d`), ACCEPT-WITH-FIXES, §3 fixes applied. Hand check of the arguments and independent exact replay of identities and small-size shadows; cited inputs and sieve constants not independently verified (review §§2,4). R2 §0 lines and §§6–10 at `e937c829b`, cross-model [Opus 5.5 review](../../data/z122/xreview/REVIEW_RESCUE_OPUSC.md) (`beb819a6f`), ACCEPT-WITH-FIXES, F1–F5 applied. Hand check incl. §9 admissibility and LIFT interface; independent §6 bijection replay at 970 pivots and §§7–8 full-box and lift replay on one `n=4` instance. No short-word or Dickson replay, original analytic inputs and priority not checked (review §1).

Triage: BARRIER-SCOPED (defect resets; R2 pointwise extraction and sharp separation for positive columns)

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The sign of `q` is forced with the nonprincipal character of the prime p. In R2 the columns giving the inconsistent bits use primes dividing x. On an odd square with coprime k these all have `(r/k)=+1` by reciprocity and the supplement.|
|F2 numerator 8|The spacing of `k=4y−p` from `4sdw` matters in §2. R2 uses the charge 4, not 8: the obstructing columns have 2-valuation **two**, hence are not columns of the analogous 8-list. No positive implication for 8/131 or 8/241 or for the C-even line.|
|F3 composite zeros|The denominator orientation at `X_j` and the Type II count use primality, as does R2's full-box classification. Nothing follows about 4545.|
|F4 restricted zeros|Both types are allowed in the exclusions. R2 does not fix a ★ or López line; its unique completion is local to x. No forced success at any of the controls.|

**R1 screening.** The prime stays fixed in §§1–5, even in the sieves. Neither signs nor near contacts are promoted to a full class. There is no bounded-menu claim: the pivots below exclude **all** splits at the specified labels, not arbitrary labels. The Hu count is used only for exclusion. The main open point is selecting a different scale (§5).

## 1. Projection and failures

Notation is local to each calculation: in particular `h,Δ,G,M,I,A,B` are reused. Unqualified formula numbers refer to this note.

Take `p≡1 mod 24` prime, `ε=10⁻⁶`, `Z=p^.49`. Prescribe **any**

    1 ≤ d,s ≤ 2p^ε,      d≡3 mod 4,      s | (p+d)/4.

Thus the window `X_d=(p+d)/4=su` may be fixed first, even with its payment status known. Use [ESCAPE](../z121/ESCAPE.md) §1 with `F=d`. Choose `Z<w≤2Z` with `w≡−u mod d`, and form

    t=(u+w)/d,     q=4st−1=(p+4sw)/d,     v=ceil(q/(4w)),
    W=dv−s,        Q=4uv−1=(pv+W)/s,       r=4vw−q,
    b=4vt,         qQ=bp+r,                p+dr=4wW.                 (1)

**Projection theorem.** For all sufficiently large p and every prescription above, `≫ Z/(d log² p)` choices have all the following properties:

* `χₚ(q)=−1`, `2w<r<3w`, `(w,t)=1`. We have `p>16 max(w,r)²`, so these are active with the opposite pair compulsory given `(u,v)` by REM §4. The value v is least for positive defect at this `(q,w)`. No decrease is possible at fixed `(q,sw)` by REM (3).
* In lowest terms `r/b=A/B`, `A>1`. The size inequality `b/r>p+1` alone excludes REM (15): **no** `m|Bp+A` satisfies `m≡−g mod 4B` for **any** `g|A`. Thus no path by the three REM (12) rows, even with arbitrary ratio-preserving moves and no intermediate height ceiling, can pay (REM §7).
* For **all** `m|qQ`, neither `m≡−1` nor `m≡−p mod 4br` holds (both direct cuts of ESCAPE §1, equation (2) there; not all reduced-ratio tests). At `j=q,Q`, no ES triple contains **any** of the following three pivots:

      X_j=(p+j)/4,      p C_j=p(j+1)/4,       p Y_j=p(pj+1)/4.       (2)

There is no prescription `p≡−1 mod L` or averaging over primes. In particular REM (15) failure and these simultaneous misses can occur over *any* successful small `X_d` as well. This differs from ESCAPE §§2–7: we fix p, have large exponents and do not minimize r. The cost of this freedom is that `b/r≫p`, far from REM §7's small-parameter obstruction.

**Scale warning.** Already `3≤d≤2p^ε` requires `p≥1.5^1000000`. Even setting the d cutoff aside, for `d=3,s=1` the first term `(4w+3r)/v` of the `X_Q` error in §2 exceeds `120p^(−.02)/(1+32p^(−.51))` by `r>2w` and `v≤p/(12w)+4/3`. Thus even getting this term below 3 requires `p>10^77` for `p≥10⁶`. The review's shadow at `p≈10¹⁰`, `Z=p^.49` failed the size margins throughout. No asymptotic onset is supplied.

**Basic size and row calculations.** Uniformly in (1),

    q ≍ p/d,  t ≍ p/(sd),  v ≍ p/(dZ),  W ≍ p/Z,  Q ≍ p²/(sdZ).

Both `q,Q` are units mod p by (1). The q's are distinct by linearity in w. The derivative in w of `p/(4dw)+s/d` has absolute value `≫p^.02/d`, so the ceilings v and hence the Q's are distinct as well. We will impose `2w<r<3w` and force a prime of r outside b in §3. Since `(r−1)/4<w`, the fixed-product floor follows. Also `B/A=b/r≫p²/(sd² Z²)≫p^(1.019)`. A forbidden m in REM (15) would be at least `4B−A`, with complement `n=(Bp+A)/m<p`. But `B|gn+A` and `0<gn+A≤A(p+1)<B`. This is a size obstruction for the **whole** reduced inventory.

For `m|qQ` put `n=qQ/m`. The II test would give `n+r≡0 mod b` with `n<p`, impossible. In the I test put `m=4brz−p`; then

    h=(pn+r)/b=4rzn−p  is a positive integer,
    n ≪ p/r,     h ≪ p²/(br)+1 ≪ sd²,      r | p+h.                (3)

This is a small *other* offset, not just a parity test. Each h leaves `p^o(1)` possible r by the divisor bound, and then `p^o(1)` possible w by `4w|p+dr`. Thus only `p^(3ε+o(1))` choices can pay this way. We use `p^o(1)` bounds uniformly for divisors of positive integers of polynomial size in p.

## 2. Changing scale: exact Type I obstructions

At each fixed prescription the number of w paying any of the three pivots in this note's (2) at either diagonal is `O(p^.48)`. Here and below restrict to `2w<r<3w`. The proof uses the position of `q,Q` relative to the **same** p, including both sides of the hyperbola. Compare the fixed rational ray in [CUTS](../z120/CUTS.md) §11.1. We need moving rays and the second, much larger diagonal as well.

**Static denominator.** A completion at `p C_j` must be Type II: the remainder `j/(p C_j)` requires another multiple of p, and three multiples are impossible. Elsholtz–Tao Prop. 1.7 gives `p^(.4+o(1))` possible labels, so the same bound on w for either j.

**Direct denominator.** At `X=X_j`, in Type II there must be positive `a≤b'`, `ab'|X`, `j|a+b'` (the two-term test on `j/X` after multiplication by p, ESCAPE §2). Thus `j≤X+1`, excluding Q. For q put

    h=(d+1)/4,      Δ=h q−X_q=s w.

Writing `J=X_q/b'≪d`, we have `Δ≡aJ mod q`, impossible since `aJ≤J²≪d²` and `d²=o(Δ), Δ=o(q)`.

In Type I let y be the other nonmultiple of p. Write `G=j y−p X>0`; the last denominator `p X y/G` requires `G|X y`. As `(G,p)=1` and `j y=G+p X`, this gives `G|X²`. Since `G≡−4X² mod j` and `(j,X)=1`,

    4X²/G ≡ −1 mod j,           G ≤ 4X²/(j−1).                       (4)

For q let `M=(G+4Δ²)/q`, a positive integer `≪d²`. From `q(4hΔ−M)=4X_q Δ−G`, `(G,q)=1`, we have `G|(4hΔ−M)²`. But this square is nonzero and `≪d²s²Z²=o(q)` whereas `G≥q−4Δ²`. In particular this small-gap argument is uniform in the prescribed d and s.

**Not even reuse as a factor of the least denominator.** More generally there is no ES denominator `X≤3p/4` divisible by q, including the least denominator of any solution. Indeed write `X=h q`, now with `h≤d`, `j=4X−p=N q+4sw` and `N=4h−d`. Here `p∤X` and `j>0` force `N≥1` since d is odd. Then `j≥q`, `Δ=h j−N X=4hsw`. In II the preceding argument gives `Δ≡N aJ mod j` with `N aJ≪d³`, too small. In I replace M by `(N²G+4Δ²)/j≪d⁴` using (4). Then `j(4hΔ−M)=4N X Δ−N²G` still implies `G|(4hΔ−M)²`. This is a nonzero square `≪d⁴s²Z²`, smaller than `G≥(j−4Δ²)/N²` by the size range. This exclusion holds without the count hypothesis of §4.

For Q the integer `k=4y−p≡3 mod 4` satisfies

    0 < k−p²/Q=4G/Q ≤ (p+Q)²/(Q(Q−1))=1+o(1).

Yet `p²/Q` lies just below a multiple of four:

    4sdw−p²/Q = s[(4sw+dr)/v + pW/(v(pv+W))] = o(1),

by (1) and the displayed sizes. The next allowed k is too far. Neither direct denominator ever works here.

**Inverse denominator.** If `pY_j` pays, two opposite divisors modulo j of `Y_j` give

    Y_j=D a b',   a≤b',    a+b'=c j,     k=(4D a²+1)/j ∈ ℕ,
    4D a c=p+k,       4D c²(kj−1)=(p+k)²,      k | p²+4D c².         (5)

These follow by substitution; in particular `4D a²+1≡1−4Y_j mod j`. We have `k≤p` from `a²≤a b'`. Each k allows just `p^o(1)` tuples by factoring `p+k`, and each `D,c` just `p^o(1)` by the last divisibility. At `j=Q` use `D c² k≪p^(.49+2ε)`: count `k≤p^.25` first, else `D c²≪p^(.24+2ε)`. This costs `p^(.25+o(1))`.

At `j=q` we have `D c² k≪p^(1+ε)`. Count `k≤p^.47` and `k≥p^.53` as above, costing `≤p^(.47+ε+o(1))`. In between, `c>p^.08` costs `≤p^(.45+ε+o(1))` by summing `p^(.53+ε)/c²`. For the rest the **integer**

    I=d a−c k = c[(4sw−k)k−d]/(p+k)

has `|I|≪p^.14`, using `a(p+k)=c(kq−1)` and `dq=p+4sw`. For each such I and `c≤p^.08`,

    (4D c²−d) a = cp−I > 0

leaves just divisor-many choices, determining D, k and q. This handles the balanced range without a bound on the total Type I count. Distinctness now proves the stated loss.

## 3. Signed supply with p fixed

We record the distribution used twice. Write `f(w)=p/(4dw)+s/d`. On the progression `w≡−u mod d`, impose one further index class modulo `L≤p^.00002`; thus the w-step is `d L`. On this subprogression, for any `1≤m≤p^.00002`, ask for `v≡v₀ mod m` and `1/2<v−f(w)<3/4`. These last conditions are a single circular interval of length `1/(4m)` for `{f(w)/m}`. Require also `χₚ(q)=−1`. The count is

    Z/(d L) · (1/(8m)+O(p^−.00013)).                               (6)

In fact `χₚ(q)=χₚ(ds)χₚ(w)` is a fixed sign times a translated character on progression indices. For nonzero frequencies `|h|≤p^.001`, the second derivative in these indices has absolute size `≍|h|p(d L)²/(dm Z³)`; both normalized second derivative terms save `>p^.2` as factors. For the twisted sum use blocks of `⌊p^.29⌋` indices. The quadratic Taylor error is `O(|h|p(dL p^.29)³/(dm Z⁴))≪p^−.08`. Apply UNWIND §12.2's short quadratic twist `O(p^−.00015)` normalized on each block, also at zero frequency. The discarded end and rounding of progression lengths are negligible. Erdős–Turán on the selected sign gives (6).

For §1 choose a prime `11<l≪log p` not dividing `p d s u` (PNT). Modulo l take w avoiding `0,−u` and the root of `q=0`, then set `v=q/(4w)`. Thus `l|r`, `l∤b`. Also require `(w,u)=1`, equivalent to `(w,t)=1` since `(d,u)=1`. Inclusion-exclude on divisors `e|u` through `p^.000009`: the extra w-class and `e|w` give (6) with `L=le, m=l`. For larger e use `O(Z/(de)+1)` per divisor; `τ(u)=p^o(1)` makes this tail and the omitted main terms negligible. This gives `≫Z/(d l²)·φ(u)/u`. For the stated `log² p` denominator take `l≪log p` with **all** allowed w classes, gaining a factor `≫l`; the error is still negligible and `u/φ(u)≪log log p`. Subtract §1 (3) and §2. This proves §1.

## 4. Even arbitrary factor retention can miss

**Avoidance lemma (PROVED rel. §0).** There is an absolute `δ>0` such that, given *any* set of at most `p^δ` forbidden primes, one can take `s=1`, `p^ε<d≤2p^ε` in §1 so that **none** of those primes divides any of

    d,  u/3,  t,  v,  q,  Q,  w/2,  W/2,  r/3.                     (7)

All entries are integers greater than one. There are `≫ Z/log⁹ p` different `(d,w)` with these properties. In contrast to §3 the small window is now selected, not prescribed.

*Proof.* With ε fixed, take `ζ>0` sufficiently small in terms of ε for both sieve levels below (in particular `(ε/2)/ζ` sufficiently large), then `z=p^ζ` and `δ=ζ/4`. First sieve `d` and `u/3=(p+d)/12` free of primes `≤z`, with `d≡3 mod 8`, `p+d≡3 mod 9`. Both terms are units at 2 and 3. At each prime `5≤l≤z` there are two forbidden d-classes. The ordinary dimension-two lower sieve at level `p^(ε/2)` gives `≫p^ε/log² p` choices (the summed counting errors cost `p^(ε/2+o(1))`). Larger forbidden primes cost `O(p^δ(p^ε/z+1))`, negligible since `δ<ζ<ε`. Here and below use the lower-bound fundamental lemma with sufficiently large fixed ratio of log level to log z, and Mertens for the products.

At each retained d take `w≡2 mod 4`, `w≡1 mod 9`, `v≡1 mod 4`, `v≡1 mod 3` and choose a lift of v modulo 9 with `9∤r`. Indeed `d≡2, u≡0, t≡2, q≡1, Q≡−1, W≡1, r≡0 mod 3`, and `4w` is a unit modulo 3. These classes make all entries in (7) units at 2 and 3, with `3∥r`, `3∤b`. Sieve the last seven entries in (7) at primes `5≤l≤z`. Modulo l, d is a unit. At most three w classes are lost to `t,q,w`; at most three v classes to `v,Q,W`; and at each surviving w at most one more v class to r. Thus the local excluded fraction is `≤7/l` and strictly below one (at 5 at least two w classes and one v class survive). For squarefree products `n≤p^.00001` the joint density follows from (6) with `L=m=36n`, summed over at most `n²` class pairs per product. The total error is `≪ (Z/d)p^−.00009` even with a fixed divisor-power weight. The dimension-seven lower sieve gives `≫ Z/(d log⁷ p)` choices.

For a forbidden prime `l>z`, we already have `l∤d`, and the conditions on `t,q,w` cost `O(Z/(dl)+1)` each by varying t. For r the raw count `O((Z/l+1)p^o(1))` from `w|(p+dr)/4` can lose a factor d, so we split the range. For `v,Q,W` each condition forbids at most one v class (a zero leading coefficient gives no roots).

* For `z<l≤p^.04`, the unsigned count on the whole w progression for a single v class is `O((Z/d)(1/l+p^−.0005))` by the untwisted argument of (6), replacing m by l. For r the condition is `4wv≡q mod l`. Split the progression into l index classes: each allows at most one v class (at `l|w` the equation is impossible). For this split use the second derivative test directly with `L=m=l`, frequencies through `p^.06`: the second derivative is `≍|h|p d l/Z³`, giving normalized error `O(p^−.15)` or better, including the inverse square-root term divided by `Z/(dl)`. Erdős–Turán thus gives `O((Z/d)(1/l+p^−.05))` after summing the l classes. These upper bounds ignore the 36-classes and sign.
* Above `p^.04`, use distinctness of v and its range `O(p^.51/d)` for the v classes; for r the raw divisor estimate above suffices. All losses even summed over `p^δ` primes are negligible. Include the primes of `u/3` as additional exclusions **for w only**, costing `p^o(1)` tests; this enforces `(w,u)=1`.

Subtract the earlier pivot and direct-cut losses per d and sum. This proves the lemma. ∎

**Application (CONDITIONAL as in §0).** At the very same prime p, make every number in (7) coprime to all of the following positive integers simultaneously:

1. Every denominator of every ES solution, and every label `j` and `j+1` for which at least one of (2) occurs in a solution (`j≥1`, no size restriction).
2. All entries `s,t,u,v,q,Q,w,W,d,R` of **every** positive site in REM notation, with arbitrary positive `s,t,u,v`, `d=4su−p` and defect `1≤R≤p^(δ/2)`; impose no activation or character test there.

Indeed the first list has `p^o(1)` entries by Hu and each entry is polynomial in p (the elementary sorted-denominator bound suffices). For the second, at `R=1` use the Type II decoder or the following identity without the last term. At `G=(R−1)/4>0` use

    4/p = 1/(su) + 1/(p s t) + 1/(p u v) + G/(p s t u v).

Divide by G to count four-term representations of `4/(pG)` by Hu. Each ordered row determines the site up to factoring `su`, and the coordinates have polynomial size: `4su−p=s/v+u/t+G/(tv)≤s+u+G` gives `2su≤p+G`, then `wW=su+G(4su−p)`. Thus each R costs `p^o(1)` sites. The union of prime supports in both lists has size `≤p^(δ/2+o(1))` and fits the lemma.

In particular no arithmetic reset REM (1) at **any divisor** of the original `qQ` reaches the indicated low range, since its new diagonal must be `3 mod 4` and hence greater than one. Even the full three pivots miss on every label sharing *any prime* with (7), or with successor sharing one. This includes `d,rd`, and all `4va−1,4ta−1` with arbitrary positive a. No claim about the full support of nearby sums, e.g. a freely changed diagonal, is implicit.

## 5. Ratio-preserving moves, and the remaining bridge

**Full Type I cut on any scaling.** In §1 let `g=(b,r)`, `S=Bp+A=qQ/g`. Applying [SHORTCORE](../z120/SHORTCORE.md) (19a) to **any** positive integral scaling `(λA,λB)` requires `mD=λS`, `4|p+m`, `4λAB|D(p+m)`. Hence `4ABm|S(p+m)`, so `m|pS`. If `p|m`, write `m=pM`, `M|S`; as `(S,4AB)=1` this needs `M≡−1 mod 4AB`, impossible by REM (15). Otherwise `m|S` and `m≡−p mod 4AB`, which conversely suffice at every scaling. Thus **arbitrary rescaling adds no factor at all** for this test. By §4 the latter case too fails on the selected sites, conditionally, since `m>1` divides `qQ` and would pay at `X_m`.

There is an unconditional size boundary even for this wider test. With `n=S/m` write

    m=4ABz−p,   h=(pn+A)/B=4Anz−p,   (X_m,X_h,pBnz)=(ABz,Anz,pBnz).  (8)

These are actual Type I denominators. Here `p∤ABnz` since `p∤rb`, `p∤S` and `p∤m`. As in (3), `n≪p/A` and `0<h≪p²/(AB)+1≪sd²g²`. At any §1 prescription, among starts with `g≤p^.15` this leaves at most `p^(.45+3ε+o(1))` choices of w: enumerate g, h, then `A|p+h`, `r=gA`, `4w|p+dr`. These can be deleted at no change to the supply lower bound. Thus an exit of this form here needs a large common factor, not just a failed REM (15).

**Gap.** These are nonminimal traps. They cannot refute a selector working on **all** starts: §1 allows an entire classical window before either obstructed diagonal is chosen. Nor do they exclude a walk through higher defects introducing new prime factors. They show why even the actual failure of REM (15), with many further failed tests at the same prime, need not hand a rescue a usable factor.

For a different-scale approach one can instead select h first. At a positive `h≡3 mod 4` and `Anz=(p+h)/4`, `B=(pn+A)/h` needs integrality, equivalently `h|4n²z+1` (since `p≡4Anz mod h` and `(h,A)=1`). This gives (8) without preselecting a costly diagonal but is precisely the Type I divisor tie. A concrete next test for a descent is to target `g>p^.15` by **splitting the common factor**: since `g|qQ` and `g|4tv`, `(q,t)=(Q,v)=1` imply `g=(q,v)(Q,t)` by valuations. Try to prescribe one part *before* rounding, then use a factor of the complementary reduced product in (8). Requiring both original diagonals rough and disjoint as in §4 would preclude that strategy. There is no supply of the matching n here. Ordinary ES remains open.

## 6. R2: replace a common-factor drop by cancellation at one pivot

The large common factor of §5 does not enlarge the reduced inventory. Instead, put a common factor **in every signed payment at one x**, then cancel it. The distinction between a bounded number of selected directions and the *entire* positive list turns out to matter even for an x with a unique ordinary completion.

Use the projection of [LIFT](LIFT.md) §§1,6 (`0be2ef082`), with the full-list question of its §8 (`e47925dba`). We give the arguments needed here. Let `p≡1 (4)` and `k≡3 (4)` be primes, `k<p`, `x=(p+k)/4` even. On the primes of x the bits `b_r` are defined by `(-1)^{b_r}=(r/k)`. A completion is equivalent to a ratio `a/b≡−1 mod k`, `ab|px`, `(a,b)=1`, up to inversion. Indeed take `j=(a+b)/k` and denominators `x,jpx/a,jpx/b`; conversely reduce the ratio of the two remaining denominators and use `(k,px)=1`. Both others exceed x since `k<p`. Without p in the ratio this gives Type II. With p oriented in the numerator write `a=p a'`; replacing p by `4x` preserves the value mod k and gives the Type I test `4H≡−1`, `H|x²`. Here `H=x a'/b`; conversely reduce `H/x` by prime valuations.

The **full positive list** and lift test are

    C = {4H : H|x², 4H≡1 mod k},
    ∑_r h_r v_r(A)=0  (A in the tested list),       h_r≡b_r mod 2.    (9)

These are actual signed companions: exactly the representations `4/p=1/x+1/y−1/(p z)` with y,z positive integers, `p∤y`. Indeed for `G=x²/H` take `y=(px−G)/k`, `z=(pH−x)/k`. They are integral and positive since `G≡4x² mod k`, `x<p`; `xy=Gz`, `ky−px=−G`, and `p∤G`. Conversely `G=px−ky=xy/z` gives `G(x+kz)=px²`. Since `p∤xy`, we have `p∤G`, hence `G|x²`. With `H=x²/G` this gives `pH=x+kz`, so `4xH≡x mod k` and `4H≡1 mod k`. In particular we are not giving the procedure a pre-found ordinary ES triple. We impose the long relation of [BUDGET](../z121/BUDGET.md) §1 throughout, so `h_p=2h_2+∑ v_r(x)h_r` is already eliminated. All rank assertions below concern the columns in (9), **not** unrestricted signed combinations tested as new columns.

**Balanced test (PROVED, elementary).** Take any positive number n of columns `A_i∈C`, with valuation vectors `c_i`. Suppose there is a row `2e_i` for each i, and rows `e_i+e_j` on a connected graph of the indices. The private rows `2e_i` imply independence. Even n is needed only for the alternating signing in §7. Use any signs `s_i=±1` meeting

    |∑ s_i v_r(A_i)| ≤ 2v_r(x)        for every prime r.               (10)

In particular common factors of arbitrary size cost zero with a balanced signing. If (9) is impossible on these columns, x pays Type II. No size, depth or number-of-primes bound is involved.

Indeed in any integral vector `∑ z_i c_i` with rational coefficients the `2e_i` rows force half-integral coefficients; connectivity forces their fractional parts all equal. A lift exists iff the bits annihilate all such vectors mod two: extend a basis of the saturated span to an integral basis and lift the bit functional on the complement. The individual columns have even bit sum by positivity. Thus on failure the half-sum is integral of odd bit sum. Subtract the columns with negative sign to get the signed half-sum, still integral of odd bit sum. Its rational product is a square root of 1 mod k, hence −1 by the bits. Condition (10) supplies the Type II ratio. This is the saturation principle of BUDGET, here with an explicit translation that does not pay any common factor. Unlike rounding the unsigned half-sum, the test can work without any available Type I solution.

## 7. R2: exact size of a necessary positive certificate

**Theorem.** There are arbitrarily large prime inputs `p≡1 mod 840` with a forced prime pivot `k≡7 mod 8`, `(p/k)=−1`, and even x as in §6, with the following simultaneous properties:

* There is exactly **one** completion at x, of Type II. The test (10) pays it.
* The full C consists of n independent columns, `n≍ω(x)≍(log p)^(1/4)`, with **no** lift, but every proper sublist lifts. Thus the least obstructing rank is of the order of the number of available prime axes, the largest possible order. The witnessing denominator (in the coefficients of a saturated odd-bit vector) is just 2. There is not even a nonidentity positive rational word on primes of `px` of ℓ¹ valuation length `≤J=max(3,⌊n^.3⌋)` with residue **either** sign, irrespective of budgets.
* Alternatively one can get `n≍ω(x)≍√log p` under the Dirichlet GRH input of §0.

This is complementary to LIFT §8's collapse of *depth* at rank two. The common odd marker `v_D(A_i)=1` in (11) does not activate LIFT Theorem F: no proper sublist fails to lift, in particular none of rank ≤3. The doubled edge rows on LIFT §6.1's odd triangle preclude a signing satisfying (10); our even cycle permits alternation. Compare [SYNTHETIC](../z120/SYNTHETIC.md) §§15–16: there short triples suffice for a long hit. We use its generic-label and tail ideas, not that circuit. Here the number of **independent positive directions required after inspecting every factor** is unbounded, the actual completion is unique and even the short triples are absent. It is not a bound for detecting a hit directly, or for all pivots of p.

**The design.** Use sufficiently large even n and cyclic indices. Take n masks `S_h⊂{1,…,n}` each containing equally many odd and even indices. Require that for any nonzero integer vector u of ℓ¹ length ≤J, at least `n/8` masks have `∑_{i∈S_h}u_i≠0`. To see existence, independently choose each mask by sampling `⌊n/4⌋` indices uniformly from each parity. Since `J<n/2`, there are two same-parity coordinates with distinct values. The mask takes exactly one with probability ≥1/2, in which case swapping them ensures conditional probability ≥1/2 of nonzero sum. Chernoff gives failure probability `≤exp(−n/32)` per vector. There are `≤(2n+1)^J=exp(o(n))` vectors. Thus the masks can all be fixed.

Apart from the actual prime 2 take distinct odd primes denoted `G,D,a_i,B_i,C_i,L_h` (one `L_h` for each mask). Capital C with a subscript in the design is a prime, not the static window. Let R be their product, and `x=2RT` with `(T,2R)=1`. Use the columns

    A_i = 4 G² D a_i² B_{i−1} B_i C_{i−1}² C_i² ∏_{h:i∈S_h} L_h².    (11)

Assume for now the following exact label rule for all the tests in the theorem. After replacing p by `4x`, a product with exponent vector w on the displayed primes (including 2) can have residue ±1 only with **trivial net tail**, and only when, writing `u_i=w_{a_i}`,

    w_2 = w_G = 2w_D = ∑u_i,    2w_{B_i}=w_{C_i}=u_i+u_{i+1},
    w_{L_h}=∑_{i∈S_h}u_i.                                          (12)

Conversely (12) with trivial tail gives `(-1)^{u_1}`. In particular (11) lie in C. The private a rows and the B rows meet §6. The half-sum has odd bits by (12) at `u_i=1` (or multiply the labels below); every proper sublist lifts since omitting a column forces all the coefficients in the saturation argument to be integral. Alternating signs in (10) cancel **all** rows except the private ones.

For C or a Type I hit the exponents on the odd design primes are in `[0,2]`, with `2≤w_2≤4`. By (12) all `u_i` have the same parity; all odd is impossible by `w_G≤2`. Thus exactly one is 2 and the rest vanish. This gives exactly (11), and rules out Type I. In a Type II hit all exponents of the design are in `[−1,1]`, so every `u_i=±1`, and the C rows force alternating signs. This is exactly the ratio of the two alternating products of the `a_i`, up to inversion. It really does satisfy (12).

Finally in a word of length ≤J on `px` with p-exponent e, substitution would give `w_G=e+e_G`, `u_i=e+e_{a_i}` where the remaining raw exponents have total absolute value ≤`J−|e|`. Thus `(n−1)|e|≤J−|e|` by (12), forcing `e=0`. If u is nonzero the mask rows alone now cost `≥n/8>J`. Hence u is zero and so is the entire word.

## 8. R2: realization at primes, controlling the full list

Take large Y and the largest even n below `10⁻⁵ log Y`. Use a prime `Y<k≤2Y`, `k≡7 mod 8`, with the exception avoidance specified below. In `𝔽_k^×` take `Z,E,U_i,V_i,F_h` independent uniform units. Give the design primes these labels:

    G : Z,   D : E²,    B_i : U_i²,    C_i : V_i,    L_h : F_h,
    a_i : ε_i/(2 Z E U_{i−1} U_i V_{i−1} V_i ∏_{h:i∈S_h} F_h),
    ε_1=−1, ε_i=1 otherwise.

Test all `|w_r|≤4` on the design, and separately the design parts of post-substitution short words (p exponent `|e|≤J`, plus a vector of raw length ≤J). These number `≤9^(4n+3)+exp(O(J log n))`. If one of (12) other than the 2-coordinate fails, some random unit occurs with a nonzero exponent of size `O(nJ)`. After conditioning on the others the probability of either sign, even times a prescribed rational tail value, is `O(nJ/k)` by the polynomial root bound. Union over the indicated vectors and positive rationals of numerator and denominator at most `k^.1`; this costs `o(1)`. If only the 2-coordinate remains, `∑u_i=w_G`, so `|w_2−∑u_i|≤8+6J`. Multiplication by a rational tail with **odd** numerator and denominator of that size (height ≤`k^.1`) gives a sign only if `2^{w_2−∑u_i}` times the tail is 1 over the rationals, by size. Thus it requires `w_2=∑u_i` and the trivial tail. Fix labels with these properties. This also justifies the half-sum sign used in §7 directly by substitution (its exponents need not be short).

**Prime choices.** Write `l=4n+2`, `Z₀=Y^(L l+4)` with a sufficiently large absolute L, and `P=exp(C log² Z₀)` with C sufficiently large. Use the uniform prime number theorem with Landau–Page exception, [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) §5 (14), Montgomery–Vaughan I Cors. 11.20, 11.10. At both `P,2P` it applies through `Z₀` with errors `O(P/Z₀³)` in log mass. Avoid the prime factors of the possible exceptional conductors at these endpoints when choosing k and the l primes. There are `O(log² Y)` such factors, so the fixed-AP PNT supplies k. For each label, impose also a nonzero digit at a tag prime in `(Y⁴,2Y⁴)` and vary this digit. By Linnik there are `≫Y⁴` distinct realizations below `Y^L`, sufficient to take all the primes distinct and above `2Y` with the exclusions. A conductor dividing `1680` alone cannot be exceptional for large Y. As an alternative under Dirichlet GRH take `P=Z₀^8`, with no exclusions: the standard per-class prime-log error `O(√P log²(P Z₀))` is sufficient in place of `O(P/Z₀³)` below.

Take primes in `(P,2P]` with

    p≡1 mod 840,      p≡8R−k mod 16R,       (p/k)=−1.

The first two classes agree modulo 8, are reduced and give `x=2RT` with T odd. The combined modulus including k is at most `1680 R k≤Z₀`. Summing the prime lower bound over the `(k−1)/2` digits at k gives `≫P/(R log P)` primes. Set `N=P/R`; each `T≤N` determines p, and `log N≤log P=O(log⁴ k)`. Delete `(R,T)>1` at cost `O(Nl/Y)` even on integers, and `τ(T)>k^.01` at cost `O(N log(2N)/k^.01)` by the divisor mean. Since `2^ω(T)≤τ(T)`, we get `ω(T)≤.01 log k/log 2=O(n)`. The tail may dominate the count of prime axes, but `ω(x)=4n+3+ω(T)≍n`.

**The tail of (9) and the two types.** In Type II the tail is `a/b`, `ab|T` after reduction. For C and Type I it is a divisor of `T²`, thus `a b²`, `ab|T` by parity of the prime exponents. When `a,b≤k^.02` the label choice applies. For either sign and each w, given the smaller variable the larger lies in at most two unit classes mod k. Summing `N/(ab)` for multiples of `ab` with `max(a,b)>k^.02` costs

    ≪ N log(2N) ( k^−.02 + log(2N)/k )

by progression spacing in the reciprocal sum. Even times `9^(4n+3)` this is `o(N/log P)`. There is no assumption on independence or squarefreeness of the remaining factors.

**Unfunded short words.** For a length ≤J word as in §7 write the distinct tail primes used as `r_i`, with raw exponents `d_i`, and `T=t ∏r_i`; t may share factors with these primes. After substitution the tail value is `t^e ∏ r_i^{e+d_i}`. If every variable of nonzero exponent is at most `k^η`, `η=1/(100J²)`, the rational tail has height at most `k^.04` by the sum of absolute exponents. Otherwise keep one such large variable free, fixing the other variables. It lies in at most `2J` classes mod k for either specified residue since its exponent has magnitude at most `2J`. For each fixed pattern upper bound by counting unrestricted positive integer tuples of product ≤N, weighting by N divided by their product. The cost per choice of the free variable is

    ≪ J N (1+log N)^J (k^−η + log(2N)/k)

by spacing in the reciprocal sum. Including the choice of variable there are `exp(O(J log n))` patterns (encode the ≤J signed occurrences, numbering the used tail primes). Since `η log k ≫ n^.4` and `J log log P=O(n^.3 log n)`, the total is negligible. Thus a remaining prime has the exact rule (12) on all required tests. This proves §7.

## 9. R2: the first successful label, conditional on Dickson

**Theorem.** Assuming Dickson's prime tuples conjecture, for each sufficiently large even n there are arbitrarily large prime `k≡7 mod 8`, then arbitrarily large primes `p≡1 mod 840` with the following properties. At *every* `i≡3 mod 4`, `3≤i<k`, all three slots (2) miss. At k the static and inverse slots miss; the ordinary one has just the Type II solution from §7, and still needs n independent positive columns for a lift obstruction. In particular x is the smallest denominator prime to p across **all** ES solutions at p: every such denominator y has `y=X_i` for `i=4y−p>0`. Now C has exactly **one more** column, harmless for that obstruction. Every word of length ≤J as in §7 with either residue ±1 is an integral power of that extra column. This makes no claim that later pivots cannot pay with simpler tests.

Take k with `M=(k+1)/8` also prime (admissible pair `M,8M−1`). This time use `x=2MRT` where T will be prime. Give the additional prime M its true label `2^−3 mod k`. For fixed n and large k take the same generic choices as §8. The rule (12) is unchanged except for

    w_2−3w_M = ∑u_i.

Indeed this is just one more bounded exponent in the size argument. Choose the l primes of R in their classes above `k²+1` by Dirichlet. At k require `p` a nonsquare avoiding all `−i,−1/i` for the preceding i. Use `C_k=(k+1)/4=2M` in the slot convention. At most `k/4+o(k)` nonsquares are lost: only squares i can matter since `k≡3 mod 4`, and the progression `i≡3 mod 4` has `k/8+O(√k log k)` squares by Pólya–Vinogradov. Avoid also the negatives of all ratios of divisors of `2M`, a bounded cost; this shuts `p C_k` since divisors of `2M` alone have sums below k. Finally `T≡p/R mod k` is a unit. Exclude all nonzero T exponents of magnitude ≤`4J` in signed relations of either residue ±1 with the other exponents bounded by `4J`, by excluding their p digits. This costs `O_n(1)` more. A nonsquare digit remains.

Take p in the progression specified by that digit, by `p≡1 mod lcm(1,…,k−1)²` and by `p≡−k+4C_k R mod R²`, `C_k=2M`. Use the following prime forms on its progression parameter, with `C_i=(i+1)/4` now in the **slot** convention:

    p,    T=(p+k)/(4 C_k R),    X_i/C_i and Y_i/C_i  (i<k as above),    Y_k/C_k.

These are integral affine forms of positive slope with distinct roots in p. They are admissible: at primes below k the quotients by `C_i` or `C_k` are 1 modulo the prime before removing R, by the extra precision. At k use the chosen digit. At primes of R, T is 1, and all other forms are units since `p≡−k` and the primes exceed `k²+1`. Else the slopes are units and there are fewer than k forms. Dickson therefore gives arbitrarily large simultaneous primes, all quotient primes above k and outside R.

At each preceding i, `p≡1 mod i` and both residual prime factors in the moving slots are 1 mod i, so **every** divisor in any of the three inventories `p X_i,p C_i,Y_i` reduces to a divisor of `C_i`. The largest possible sum of two such representatives is less than i. The same argument applies to `Y_k` since `Y_k/C_k≡1 mod k`. This checks the full slots by the elementary two-term criterion, not just selected splits.

At x the G and edge conditions are unchanged, so the Type II negative ratios still alternate and require `w_M=w_2=0`. For the positive list or Type I, `w_G=0` permits just `w_M=1,w_2=3`, the extra column `8M`, while `w_G=2` requires `w_M=0,w_2=2` as before. No odd sign occurs. The M coordinate forces the coefficient of the extra column integral in any saturated relation, so it cannot replace any of the n columns. In a short word §7 still forces `e=0` and `u=0`, leaving only `w_2=3w_M` with all other exponents zero, as claimed. This proves the theorem.

## 10. Scope of the escape

The high-rank payment is not inferred from the *number* of nonpaying starts. It uses a specific odd sign and an alternating translation that leaves a funded ratio on one and the same pivot. The statement about necessary rank would be false with “positive list” replaced by arbitrary signed relations: the square of that final ratio is already such a relation. No auxiliary `p≡−1 mod L` is used to pay elsewhere. The cost is in choosing p itself; heuristically one should not expect several independent positive columns at typical late windows (compare LIFT §2).

**What remains open.** The factor split in §5 and the common charge in (11) have different jobs. In the first, rescaling cannot enlarge a fixed inventory. In the second one needs genuinely different signed companions, not repeated splittings giving the same column. A concrete unsolved step is to force an odd half-sum on some common pivot while arranging the overloaded rows to cancel in pairs as in (10). The construction here does so at selected primes, even at their earliest label conditionally, but gives no way to choose the needed divisors of `X_k²` for an arbitrary input p. No proof of ordinary ES results.
