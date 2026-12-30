# LEASTDEBT — a simultaneous exclusion interval at a global minimum

## §0

Result: At global minimum debt J every active label q has `q≥3J`. For `q<7J/2`, `J>1`, active prime labels at `p≡1 mod 24` are `1 mod 3`. The prime-power constraint (6) holds for all active labels `q<4J`, adding information only at composite labels. The floor improves by a square-root term for reciprocal Type I activation (`J=H`) and for split labels (`J=D`, (7)): `q≡3 mod 4`, possibly composite, with `−p` square mod q. For `q>9`, `3J<q<4J`, §5 multiplies gains from short rotations: `(l+1)Δ<q` for each integer multiplier l, `Δ=q−3J`. The reciprocal application uses `J=H`; (9) uses `J=D, q³≤p`.

Label: PROVED elementary including (7) for `q³≤p`. Nonemptiness of H rel. Dirichlet and quadratic reciprocity. The asymptotic comparison in §1 and extension of (7) to all split `q<p` at sufficiently large p in §4 are PROVED rel. [z127 LEAST](../z127/LEAST.md) §§1–3 (effective Burgess, Linnik, Mertens, Brun–Titchmarsh, reciprocity and the finite fallback there); no numerical onset here.

Scope: At a prescribed prime; no averaging. The direct bound stays valid for the direct-only minimum D. The reciprocal bound uses the enlarged minimum H and is not asserted unchanged for D. The near-floor restrictions have force only for sufficiently large hypothetical minima; §5 is vacuous at `J=2`, and no prime with `H>1` is known. No contradiction with every H above one; not a bound on the first payment or a proof of ES.

Review: Independent cross-lab Opus, all **ACCEPT-WITH-FIXES** for the indicated scopes. Report links resolve on integration.

* [A](../../data/z133/xreview/REVIEW_LEASTDEBT_OPUS.md) `69f7e7595` reviewed §§1–2 at `c535c22c9` line by line, including the CHARGE and z127 interfaces. Replay: 2,519 active X/Y cases on eight primes and two square controls, including 192 small-debt Y checks, plus abstract modular tests including 68,854 toggle pairs. All eight primes had `D=1`; none of the real labels exercised §2 part 3's small-prime exclusion.
* [B](../../data/z133/xreview/REVIEW_LEASTDEBT_OPUSB.md) `9ac9196fe` reviewed the amended §0 and §§3–4 at `04882f632` line by line, re-deriving the cost and arc inputs from §§1–2. Replay: 4,708 root instances, 5,610 random and 8,394 exhaustive local cases, 16,224 modular tests of (7); `D=1` at 51 primes below 1,400.
* [C](../../data/z133/xreview/REVIEW_LEASTDEBT_OPUSC.md) `fbe6a18d8` reviewed §5 at `798652812` line by line, re-deriving (1)–(4) and the static inputs to (9), not re-auditing all earlier sections. The earlier pins are A and B above, not both `04882f632`. Replay: 26,326 row identities, 1,092 modular cases of (9), 1,564 of the reciprocal (8), and 2,038 qualifying generic edge trials of part 2(i); no separate generic replay of part 2(ii) beyond (9).

No independent audit of the z127 analytic inputs, priority or the post-review edits below.

Triage: NULL (partial restriction at a hypothetical counterexample).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The §2 theorem itself uses only unit labels, not primality or nonsquareness: it still holds at odd squares `n≡1 mod 8` with `(n,q)=1`, and asserts no solution. The split-prime input `q≡3 mod 4, (p/q)=−1` for Dirichlet nonemptiness of H is impossible at a coprime square. No assertion about mixed or scaled square solutions.|
|F2 numerator eight|The paired costs use `4X≡p`, `4Y≡1` and the integral multiplier 2. They give no extra even-factor requirement or assertion for 8/131 or 8/241.|
|F3 composites|Prime p is used at the slots and in choosing the split prime. No assertion for 4545.|
|F4 restricted|Neither minimum requires a single family such as ★, López or II₁. No restricted prediction at 409, 2521 or 3361.|

The step beyond a mere sign test is to compare **different** lifts at each of a whole set of labels with a *single* minimum. Near the end of the resulting interval, two small residues actually have to agree over the integers. This comparison needs no lower bound on `|p−m²|` (in particular it applies for a fixed nonzero offset from a square), but does not produce a divisor at a moving modulus ([FRONTIER](../../FRONTIER.md) §3, B2).

## 1. Which minimum?

Fix a prime `p≡1 mod 8`. At `q≡3 mod 4`, `q>0`, put

    X=(p+q)/4,     Y=(pq+1)/4.

All coordinates below are positive integers. Let `D` be the global minimum of h in the first two rows, over **all** `q<p`; let `H` use all three rows with no upper bound on q. In the first two rows require `p∤q`.

    row       product       equation
    X:II      X=Gab         qc=b+a h²
    X:I       X=Gab         qc=b+p a h²
    Y:I       Y=Gac         qb=c+a h²                              (1)

Set an empty minimum to infinity. The direct rows are [CHARGE](../z129/CHARGE.md) §1 at `k=q, x=X`, with `u=ah`, credit `Ga` and debt h when `(h,b)=1`. Indeed multiply the original congruence by b using `4Gab≡p mod q`. At any minimum in these rows `(h,b)=1`: a common factor j divides c as `(q,b)=1`; replace `(a,b,c,h)` by `(ja,b/j,c/j,h/j)`. Thus D uses both types, all coefficients and all credits. In the reciprocal row `k=4Gab−p=(1+4Ga²h²)/q` need not be below p. This row retains `pY` but can reselect **both** other denominators; it imposes no ordering on `Gab` and the possibly nonintegral `Gbc/h²`.

The rows give

    4/p = 1/(Gab) + 1/(pGac) + h²/(T Gbc),   T=p in II, 1 in I.    (2)

By definition `H≤D`, and (2) shows `H=1` suffices for ES. In fact payment at `pY` is exactly `Y:I` with `h=1`: the residual fraction is `q/Y`, reduced; a split into two units is equivalent to `ac|Y, q|a+c` by taking the coprime legs of their denominators. Conversely use (2). In `Y:I`, even if `p|q` we have `(q,Y)=1`. If `h⁴<p` then `p∤k`: otherwise `p|b`, say `b=pj`, so

    c+a h²=j(4Gac−1),    a(4Gcj−h²)=c+j.

Thus `a≤c+j≤2cj`, `h²≥4Gcj−c−j≥2Gcj`, and `h⁴≥2Gac=2Y>p`, impossible. In that small-debt range this is a genuine lift at a possibly large direct coordinate k, with the preceding gcd reduction if needed. The reason for allowing every k is **not** to transport a small-debt lift to `k<p`; it is that debt one pays in the larger space too.

A prime `q≡3 mod 4` with `(p/q)=−1` exists by Dirichlet and reciprocity. Then `−X≡−p/4` is square mod q, giving `X:II` with `a=G=1`. Thus H is finite without assuming any ES solution. For sufficiently large p, `D≪_ε p^{1/(4√exp(1))+ε}` also follows from [z127 LEAST](../z127/LEAST.md) §§1–3 (rel. effective Burgess, Linnik, Mertens, Brun–Titchmarsh, reciprocity and the finite fallback there). Indeed their odd-index assertion implies `−1` is in the image of the primes of X modulo squares, hence some divisor d of X has `−d` square mod q. Use §2 below. This comparison is not needed for the exclusions.

## 2. The same obstruction at every competing label

Write `|w|_q` for the distance of a residue to 0 modulo q. Call `N=X` or `Y` **active at q** if for some `d|N`, `−d` is a unit square modulo q. Use `p∤q` for X. This is equivalent to existence of a row in (1) at that N: the forward direction follows below. In reverse `−ab` is square for `X:II` and `−ac` for `Y:I` by (1); in `X:I`, substituting `p≡4Gab` gives `−G` square.

**Theorem.** Use `J=H` for both X and Y, or `J=D` for X alone with `q<p`. At **every** active label in that range put `Δ=q−3J`. Then

1. `Δ≥0`.
2. At Y one necessarily has `q≤9+2Δ²`.
3. At X every nonempty squarefree product e of primes of X with `q>9+4eΔ²` is neither a square nor a negative square modulo q. In particular any set of primes of X with product M such that `q>9+4MΔ²` gives independent classes modulo squares and sign. Its cardinality is at most `ω(q)−1`. At prime q this excludes **each** prime factor ℓ of X with `q>9+4ℓΔ²`.

In particular the bounds concern every label passing the quadratic test, *not* just a label at which J is attained. If a new activation violates one of them the construction gives a strict improvement, even if its credit shares nothing with the old lift.

**Proof.** Given `−d=r² mod q`, `d|N`, the following costs are available, taking least absolute representatives:

    r,     1/r,     t=1/(2r),      and at Y also 2r.                 (3)

At X use `X:II` with `(b,a)=(d,1),(1,d)` and `X:I` with `(b,a)=(X/d,1)`. For the last, `X/d≡p/(4d)`. At Y use `(c,a)=(d,1),(1,d),(Y/d,1),(1,Y/d)` since `Y/d≡1/(4d)`. The unlisted coefficient G is the residual factor. All quotients in (1) are positive. Reduction of a gcd in the X rows can only help. These are certificates on the **same integer** N, not a pooling of prime factors from different shifts.

Now `|t|_q, |2t|_q≥J` give `J≤|t|_q≤(q−J)/2`. Thus `Δ≥0` and one may choose a signed integer A with

    A≡3t mod q,     |A|≤Δ,     q | 9+4d A².                        (4)

Indeed if `u=|t|_q`, `−Δ≤3u−q≤Δ/2`. At Y also `|r|_q,|2r|_q≥J`, giving `B≡3r mod q` with `|B|≤Δ`. Hence `q|2AB−9`. This integer is odd, so cannot vanish. This proves part 2 without assuming a prime q.

If `−e` is square use (4) at `d=e`. Suppose instead e is a square modulo q. Remove squares from any activating d (retaining activation), set `j=(e,d)` and toggle the primes of e to obtain `d′=de/j² | X`. This too activates. Applying (4) at d and d′ gives

    j A² ≡ (e/j) A′² mod q.

For `q>9+4eΔ²` this is equality over the integers, with both A and A′ nonzero by (4). It would make the squarefree `e>1` a rational square. Thus the small prime classes are independent. The unit group modulo odd q modulo its squares has dimension `ω(q)` over the two-element field by CRT, and `−1` is nonsquare as `q≡3 mod 4`. This proves part 3. ∎

**Increasing the interval using known factors.** For instance, for a prime q at X, `q≡7 mod 8` implies `2|X` and gives `q≤9+8Δ²`. For `p≡1 mod 24` (including the hard classes), `q≡2 mod 3` gives `3|X`, hence `q≤9+12Δ²`. Thus for these p any X-active prime q with `q>9+12Δ²` must be `19 mod 24`. This is not an existence assertion for a prime near the floor.

## 3. Larger intervals at 3 and at every exact prime power

Keep N,J as in §2. For **every** activating divisor d, in addition to (3) we can use

    |2f t|_q for f|d,             |f t|_q for f²|d.                 (5)

For the first, the signed ratio `f/(d/f)` is `−(f/r)²` mod q. Use `(b,a)=(f,d/f)` at `X:II`, or `(c,a)=(f,d/f)` at `Y:I`; the second follows directly from (3) at `d/f²`. In particular if `3|d`, then `J≤|6t|_q≤2Δ` and `q≥7J/2`. If `9|d`, then `J≤|3t|_q≤Δ` and `q≥4J`.

* Below `7J/2` we must have `9∤N`: otherwise multiply an activating d prime to 3 by 9. And if `3|N`, the class of 3 cannot be in the span of sign and the primes of `N/3` modulo squares. Indeed a relation gives some squarefree product e of primes of `N/3` with `3e` a square or a negative square. In the first case toggle `3e` on a squarefree activating d as in §2; in the second use `3e` directly. Both give an activating divisor divisible by 3. In particular for `p≡1 mod 3`, `J>1`, any active **prime** `q<7J/2` must satisfy `q≡1 mod 3`: q cannot be 3 and otherwise `q≡2 mod 3` implies `3|N` and the sign alone spans all squareclasses.
* Even in the larger interval `q<4J`, `27∤N`: otherwise multiply a squarefree activating d by 9. When 3 is square modulo q and `3|N`, remove 3 from a squarefree activating d if necessary; this preserves activation. If `9|N`, multiplying the resulting d by 9 now gives a forbidden activating divisor. Thus `9∤N`. For a prime `q≡2 mod 3` here 3 is indeed square by reciprocity (`q≡11 mod 12`).

There is a simultaneous cost on **q itself**. Write `P∥q` here for the full power of a prime in q. For every active N with `q<4J`,

    Σ_{P∥q, P≠3} (P,3)/P  ≤  2Δ/q.                                 (6)

To see this take a single activating d and vary all CRT orientations of r. Each flip at P adds a fixed nonzero shift of exact additive order P to t: choose local signs once, then flip each chosen one independently. Thus it adds a shift of order `P/(P,3)` to `3t`. All resulting residues have representatives A in `[-Δ,Δ]` by (4). Since `4Δ<q`, the difference across an edge in a fixed direction, taken from the unflipped to the flipped choice, is the **same integer** whatever the other choices. Therefore the width of the A-values is the sum of the absolute differences in the independent directions (choose all positive or all negative increments). This is at least the left side of (6) multiplied by q. The P=3 term genuinely disappears in this argument. For prime `q>3`, (6) only says `Δ≥1`, already implied by (4); for `q=3` the sum is empty. The extra constraint concerns composite labels.

**Sharpness of the constant in the sixfold test itself.** For the costs `|t|,|2t|,|6t|` alone on the unit circle, the maximum of the minimum is 2/7: the upper bound was just proved; take `t=2/7`. This is not a sharpness example for the arithmetic constraints.

## 4. Split labels get the square-root gain even in the direct minimum

Suppose `q≡3 mod 4`, `q³≤p`, and `s²≡−p mod q`. Take `J=D`. Then

    q≤9+(q−3D)².                                                      (7)

Use §2 with `d=X`, `r=s/2`. It supplies costs `|s/2|,|1/s|,|2/s|` at X. A further cost `h=|s|_q` comes from a **changed** direct level with the static slot `pC`, `C=(q+1)/4`: use

    G=C,   a=c=1,   b=(p+h²)/q,   k=4G b−p=(p+(q+1)h²)/q.

This is `X:II` at k. Indeed it is positive, `k≡3 mod 4`, and `k<p` since `(q+1)h²≤(q+1)q²/4<(q−1)p`. Thus `D≤|s|_q` too.

Use the static row again with `h′=|2s|_q`, `G=c=1`, `a=C`, `b=(p+C h′²)/q`. Its level `k′=(p+4C² h′²)/q` is direct since `4C² h′²≤(q+1)²q²/16<(q−1)p`. Thus both `|s|,|2s|` and `|1/s|,|2/s|` are pairs of available costs. The arc argument in (4) gives `A≡3s, B≡3/s` with `|A|,|B|≤Δ`. If `q≥4D` then `Δ≥q/4`, and `q≤9+q²/16` gives (7) anyway. Otherwise `Δ<q/4`. The other pair `|s/2|,|s|` gives `A′≡3s/2` with `|A′|≤Δ`. Consequently `A=2A′` as integers, by `3Δ<q`. Thus `AB−9` is odd and divisible by q. This proves (7).

**PROVED rel. [z127 LEAST](../z127/LEAST.md) §§1–3 via §1** (effective Burgess, Linnik, Mertens, Brun–Titchmarsh, reciprocity and the fallback there): for all sufficiently large p, (7) holds also for split `q<p` without the cube cutoff. Indeed the only nontrivial range `q<4D` satisfies `q³≤p` by the §1 comparison. No numerical onset here.

Compared with the arc floor `q≥3D` and the exclusion of `Δ=0` for `q>3`, (7) excludes nothing new for `D≤5`: the only apparent extra case is `q=15, D=5`, already at `Δ=0`. The first new exclusion is `q=19` at `D=6`.

## 5. Short rational rotations cannot accumulate freely

Here a common lower bound is essential across all the chosen labels and roles. Take `q>9` odd, a positive integer J and a nonempty collection of units t modulo q, up to sign. In one space of rows on which J is a lower bound for debt, require for each t a row of debt at most `|t|_q` and a row of debt at most `|2t|_q`. We can take J equal to the global minimum in that space. Put `Δ=q−3J`. The arc argument in §2 gives `Δ>0` (equality would require `q|3t`). Assume also `q<4J`, i.e. `Δ<q/4`.

For **any** two units of the collection with

    t′≡±(α/β)t mod q,    (αβ,q)=1,    (α+β)Δ<q,    α,β>0,

we may take an edge of weight `α/β`, and the reverse edge of weight `β/α`. Then:

1. Every closed walk has product **one as a rational number**. Every walk product, after reduction, has numerator and denominator at most Δ.
2. Start two walks, independently, at `t,u` with `2tu≡±1`. Their respective products `V,W` must obey

       VW (q−9) ≤ 2Δ².                                                (8)

   If instead `tu≡±1` and `t/2` is also in the collection, the stronger `VW(q−9)≤Δ²` holds.

Indeed put `L_t=|3t|_q` in `[1,Δ]`. Across an edge we have `β L_{t′}≡±α L_t`; by positivity and size only equality with the plus sign is possible. Thus a walk of product V goes from `L_t` to `V L_t`. In the first case of part 2, `2L_t L_u≡±9`, and oddness gives `2L_t L_u≥q−9`. In the second, `L_t=2L_{t/2}` by the same edge argument, so `L_t L_u≡±9` gives `L_t L_u≥q−9`. This proves both assertions.

**Reciprocal application (`J=H`, `q>9`, `3H<q<4H`).** At `Y:I` start with any activating divisor `d|Y`, `r²≡−d`. For `m²|Y/d` with each prime factor l of m satisfying `(l+1)Δ<q`, walk from r to `mr` by multiplying by the primes in turn. At an intermediate product z the activating divisor `z²d` supplies `zr,2zr` by (3). Use `u=1/(2r)` for the other walk, of length zero. Thus

    m(q−9) ≤ 2Δ².

One may instead have `m=m₁m₂`, `m₁²|d, m₂²|Y/d`: start at `d/m₁²` with root `r/m₁`. Require `(l+1)Δ<q` for every prime l dividing either m₁ or m₂. There is no size requirement on m as a whole. Even **squarefree** factors work: require the entire product `e₁⋯e_v | Y/d` of positive factors, with multiplicity, and `e_i≡l_i² mod q`, `l_i>0`, `(l_i+1)Δ<q` for each i. Use `d e₁⋯e_i` and obtain the same bound at `m=∏l_i`. For example each occurrence of a prime `4 mod q` in `Y/d` can double m. One must have actual factor occurrences, not just generation of these classes.

**Two different integers at a split label.** In §4's range `q³≤p`, with `J=D`, `q>9` and `3D<q<4D`, take `m²|X, w²|C`. Assume all primes l dividing `mw` satisfy `(l+1)Δ<q`. Then

    mw (q−9) ≤ Δ².                                                     (9)

Indeed at `X` use the activating divisors `X/z²` for successive products z up to m. By (3) they allow a walk from `1/s` to `m/s`. At C, for each successive product z up to w, the pair `zs,2zs` comes from `C=Gac` at `(a,c)=(1,z²),(C/z²,1)` respectively. For any such root h in least absolute value, `b=(pc+a h²)/q` is integral and `k=(p+4G a² h²)/q` is direct since `G a²≤C²`. These use separately chosen `X:II` trials (possibly with repeated levels). Thus from s we can walk to `ws`; `s/2` was already available, proving (9). As before one can replace `m²|X` by `e₁⋯e_v | X`, with `m=∏l_i`, using `X/(e₁⋯e_i)` and the corresponding roots. Independently one can replace `w²|C` by `f₁⋯f_u | C`, with `w=∏l′_i`, taking `(a,c)=(1,f₁⋯f_i),(C/(f₁⋯f_i),1)`. Each **entire** product must divide its own integer with multiplicity; require `e_i≡l_i², f_i≡(l′_i)² mod q` in the respective lists, and `(l+1)Δ<q` for every positive integer multiplier l in either list. This does not move a prime from X to C or vice versa: each walk spends only its own factors, coupling via the initial modular inverses.

**Choice order and gap.** One can take a proposed lower bound J on H or D (even the cost of a candidate believed to minimize), then choose the labels, factorizations, walks and directions after seeing p. A violation yields a strictly lower cost by one of the explicit rows; there is no guarantee of covering the old debt, maintaining its credit or even retaining one denominator. This is a global variational test, not an iteration at a supplied debt. No argument here puts an active label close enough to `3J` with the required factors. At `J=2` the whole range `3J≤q<4J`, `q≡3 mod 4` consists of q=7, so §5 is vacuous (`q>9` is required). Even a failure at every larger level would not by itself supply activation at 7. This is where the proposed contradiction stops.
