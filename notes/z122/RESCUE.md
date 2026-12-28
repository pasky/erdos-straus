# RESCUE — traps over an arbitrary small window, at the prescribed prime

## §0

Result: At **each** sufficiently large hard prime, over **every** small window and prescribed small factor (§1), one can force signed sites with no (15), no exit by any of the three pivots at either diagonal, and neither direct cut at any product divisor; with the Hu count one can also make the large primes of **all** the site variables disjoint from **all** ES denominators and pivot labels, and from all sufficiently low defects (§4).

Label: PROVED §§1–3 and §4 avoidance for prescribed short lists, rel. [UNWIND](../z120/UNWIND.md) §12.2 short quadratic twist (Burgess shift and Weil), second derivative, Erdős–Turán, Mertens, lower-bound sieve, Elsholtz–Tao Prop. 1.7 for Type II, [REM](../z121/REM.md) §4 for geometric activation and §7 for its row invariant. §4 application to **all** outputs CONDITIONAL on the subpower Egyptian-fraction counts at lengths 3 and 4 (Hu Thm 1.1 via rational-point truncated Vojta; [HU](../z108/HU.md) §§1–2, external input unrefereed).

Scope: Large reduced denominator `B`, growing defect, not the defect-five plants or global minimizers. No obstruction to unrelated-label solutions or to general multi-step walks. No inference of ES or eventual ES.

Review: none

Triage: BARRIER-SCOPED (defect resets)

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The sign of `q` is forced with the nonprincipal character of the prime p. A square has no negative unit sign.|
|F2 numerator 8|The pivot tests are for 4 only; in particular `k=4y−p≡3 mod 4` and its spacing from `4sdw` matter in §2. No positive implication for 8/131 or 8/241 or for the C-even line.|
|F3 composite zeros|The denominator orientation at `X_j` and the Type II count use primality. Nothing follows about 4545.|
|F4 restricted zeros|Both types are allowed in the exclusions. No positivity even of a restricted line is assumed at 409, 3361 or the other controls.|

**Screening.** The prime stays fixed, even in the sieves. Neither signs nor near contacts are promoted to a full class. There is no bounded-menu claim: the pivots below exclude **all** splits at the specified labels, not arbitrary labels. The Hu count is used only for exclusion. The main open point is selecting a different scale (§5).

## 1. Projection and failures

Take `p≡1 mod 24` prime, `ε=10⁻⁶`, `Z=p^.49`. Prescribe **any**

    1 ≤ d,s ≤ 2p^ε,      d≡3 mod 4,      s | (p+d)/4.

Thus the window `X_d=(p+d)/4=su` may be fixed first, even with its payment status known. Use [ESCAPE](../z121/ESCAPE.md) §1 with `F=d`. Choose `Z<w≤2Z` with `w≡−u mod d`, and form

    t=(u+w)/d,     q=4st−1=(p+4sw)/d,     v=ceil(q/(4w)),
    W=dv−s,        Q=4uv−1=(pv+W)/s,       r=4vw−q,
    b=4vt,         qQ=bp+r,                p+dr=4wW.                 (1)

**Projection theorem.** For all sufficiently large p and every prescription above, `≫ Z/(d log² p)` choices have all the following properties:

* `χₚ(q)=−1`, `2w<r<3w`, `(w,t)=1`. We have `p>16 max(w,r)²`, so these are active with the opposite pair compulsory given `(u,v)` by REM §4. The value v is least for positive defect at this `(q,w)`. No decrease is possible at fixed `(q,sw)` by REM (3).
* In lowest terms `r/b=A/B`, `A>1`, and **no** `m|Bp+A` satisfies `m≡−g mod 4B` for **any** `g|A`. Thus no path by the three REM (12) rows, even with arbitrary ratio-preserving moves and no intermediate height ceiling, can pay (REM §7).
* For **all** `m|qQ`, neither `m≡−1` nor `m≡−p mod 4br` holds (both direct tests (2) of ESCAPE; not all reduced-ratio tests). At `j=q,Q`, no ES triple contains **any** of

      X_j=(p+j)/4,      p C_j=p(j+1)/4,       p Y_j=p(pj+1)/4.       (2)

There is no prescription `p≡−1 mod L` or averaging over primes. In particular (15) failure and these simultaneous misses can occur over *any* successful small `X_d` as well. This differs from ESCAPE §§2–7: we fix p, have large exponents and do not minimize r. The cost of this freedom is that `b/r≫p`, far from REM §7's small-parameter obstruction.

**Basic size and row calculations.** Uniformly in (1),

    q ≍ p/d,  t ≍ p/(sd),  v ≍ p/(dZ),  W ≍ p/Z,  Q ≍ p²/(sdZ).

Both `q,Q` are units mod p by (1). The q's are distinct and so are the Q's: the derivative in w of `p/(4dw)+s/d` has absolute value `≫p^.02/d`. We will impose `2w<r<3w` and force a prime of r outside b in §3. Since `(r−1)/4<w`, the fixed-product floor follows. Also `B/A=b/r≫p²/(sd² Z²)≫p^(1.019)`. A forbidden m in (15) would be at least `4B−A`, with complement `n=(Bp+A)/m<p`. But `B|gn+A` and `0<gn+A≤A(p+1)<B`. This is a size obstruction for the **whole** reduced inventory.

For `m|qQ` put `n=qQ/m`. The II test would give `n+r≡0 mod b` with `n<p`, impossible. In the I test put `m=4brz−p`; then

    h=(pn+r)/b=4rzn−p  is a positive integer,
    n ≪ p/r,     h ≪ p²/(br)+1 ≪ sd²,      r | p+h.                (3)

This is a small *other* offset, not just a parity test. Each h leaves `p^o(1)` possible r by the divisor bound, and then `p^o(1)` possible w by `4w|p+dr`. Thus only `p^(3ε+o(1))` choices can pay this way. We use `p^o(1)` bounds uniformly for divisors of positive integers of polynomial size in p.

## 2. Changing scale: exact Type I obstructions

At each fixed prescription the number of w passing any test (2) at either diagonal is `O(p^.48)`. Here and below restrict to `2w<r<3w`. The proof uses the position of `q,Q` relative to the **same** p, including both sides of the hyperbola. Compare the fixed rational ray in [CUTS](../z120/CUTS.md) §11.1. We need moving rays and the second, much larger diagonal as well.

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

*Proof.* Take a sufficiently small fixed `ζ>0`, `z=p^ζ`, and `δ=ζ/4`. First sieve `d` and `u/3=(p+d)/12` free of primes `≤z`, with `d≡3 mod 8`, `p+d≡3 mod 9`. Both terms are units at 2 and 3. At each prime `5≤l≤z` there are two forbidden d-classes. The ordinary dimension-two lower sieve at level `p^(ε/2)` gives `≫p^ε/log² p` choices (the summed counting errors cost `p^(ε/2+o(1))`). Larger forbidden primes cost `O(p^δ(p^ε/z+1))`, negligible. Here and below use the lower-bound fundamental lemma with sufficiently large fixed ratio of log level to log z, and Mertens for the products.

At each retained d take `w≡2 mod 4`, `w≡1 mod 9`, `v≡1 mod 4`, `v≡1 mod 3` and choose a lift of v modulo 9 with `9∤r`. Indeed `d≡2, u≡0, t≡2, q≡1, Q≡−1, W≡1, r≡0 mod 3`, and `4w` is a unit modulo 3. These classes make all entries in (7) units at 2 and 3, with `3∥r`, `3∤b`. Sieve the last seven entries in (7) at primes `5≤l≤z`. Modulo l, d is a unit. At most three w classes are lost to `t,q,w`; at most three v classes to `v,Q,W`; and at each surviving w at most one more v class to r. Thus the local excluded fraction is `≤7/l` and strictly below one (at 5 at least two w classes and one v class survive). For squarefree products `n≤p^.00001` the joint density follows from (6) with `L=m=36n`, summed over at most `n²` class pairs per product. The total error is `≪ (Z/d)p^−.00009` even with a fixed divisor-power weight. The dimension-seven lower sieve gives `≫ Z/(d log⁷ p)` choices.

For a forbidden prime `l>z`, the conditions on `t,q,w` cost `O(Z/(dl)+1)` each by varying t (if `l|d` then `l∤w`). For r the raw count `O((Z/l+1)p^o(1))` from `w|(p+dr)/4` can lose a factor d, so we split the range. For `v,Q,W` each condition forbids at most one v class (a zero leading coefficient gives no roots).

* For `z<l≤p^.04`, the unsigned count on the whole w progression for a single v class is `O((Z/d)(1/l+p^−.0005))` by the untwisted argument of (6), replacing m by l. For r the condition is `4wv≡q mod l`. If `l∤d`, split the progression into l index classes: each allows at most one v class (at `l|w` the equation is impossible). If `l|d`, use the index t instead: `w≡−u` is a unit, and again each t class determines one v class. For this split use the second derivative test directly with `L=m=l`, frequencies through `p^.06`: the second derivative is `≍|h|p d l/Z³`, giving normalized error `O(p^−.15)` or better, including the inverse square-root term divided by `Z/(dl)`. Erdős–Turán thus gives `O((Z/d)(1/l+p^−.05))` after summing the l classes. These upper bounds ignore the 36-classes and sign.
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

**Full Type I cut on any scaling.** In §1 let `g=(b,r)`, `S=Bp+A=qQ/g`. Applying [SHORTCORE](../z120/SHORTCORE.md) (19a) to **any** positive integral scaling `(λA,λB)` requires `mD=λS`, `4|p+m`, `4λAB|D(p+m)`. Hence `4ABm|S(p+m)`, so `m|pS`. If `p|m`, write `m=pM`, `M|S`; as `(S,4AB)=1` this needs `M≡−1 mod 4AB`, impossible by (15). Otherwise `m|S` and `m≡−p mod 4AB`, which conversely suffice at every scaling. Thus **arbitrary rescaling adds no factor at all** for this test. By §4 the latter case too fails on the selected sites, conditionally, since `m>1` divides `qQ` and would pay at `X_m`.

There is an unconditional size boundary even for this wider test. With `n=S/m` write

    m=4ABz−p,   h=(pn+A)/B=4Anz−p,   (X_m,X_h,pBnz)=(ABz,Anz,pBnz).  (8)

These are actual Type I denominators. Here `p∤ABnz` since `p∤rb`, `p∤S` and `p∤m`. As in (3), `n≪p/A` and `0<h≪p²/(AB)+1≪sd²g²`. At any §1 prescription, among starts with `g≤p^.15` this leaves at most `p^(.45+3ε+o(1))` choices of w: enumerate g, h, then `A|p+h`, `r=gA`, `4w|p+dr`. These can be deleted at no change to the supply lower bound. Thus an exit of this form here needs a large common factor, not just a failed (15).

**Gap.** These are nonminimal traps. They cannot refute a selector working on **all** starts: §1 allows an entire classical window before either obstructed diagonal is chosen. Nor do they exclude a walk through higher defects introducing new prime factors. They show why even the actual failure of (15), with many further failed tests at the same prime, need not hand a rescue a usable factor.

For a different-scale approach one can instead select h first. At a positive `h≡3 mod 4` and `Anz=(p+h)/4`, `B=(pn+A)/h` needs integrality, equivalently `h|4n²z+1` (since `p≡4Anz mod h` and `(h,A)=1`). This gives (8) without preselecting a costly diagonal but is precisely the Type I divisor tie. A concrete next test for a descent is to target `g>p^.15` by **splitting the common factor**: since `g|qQ` and `g|4tv`, `(q,t)=(Q,v)=1` imply `g=(q,v)(Q,t)` by valuations. Try to prescribe one part *before* rounding, then use a factor of the complementary reduced product in (8). Requiring both original diagonals rough and disjoint as in §4 would preclude that strategy. There is no supply of the matching n here. Ordinary ES remains open.
