# LEASTDEBT — a simultaneous exclusion interval at a global minimum

## §0

Result: At global minimum debt J every active label q has `q≥3J`. Below `7J/2` when J>1, active prime labels in the hard classes are `1 mod 3` and the small prime-power factors of composite labels obey (6). The floor improves by a square-root term for split labels and, with the non-direct levels admitted in §1, for reciprocal Type I activation. These are simultaneous constraints, without keeping any slot of a minimizing triple.

Label: PROVED elementary (nonemptiness can use Dirichlet and quadratic reciprocity; explicit asymptotic comparison in §1 relative to z127 LEAST as there).

Scope: At a prescribed prime; no averaging. Two different global minima are specified. The direct bound stays valid for the direct-only minimum. The reciprocal bound uses the enlarged minimum and is not asserted unchanged for the direct-only one. No contradiction with every H above one; not a bound on the first payment or a proof of ES.

Review: none.

Triage: NULL (partial restriction at a hypothetical counterexample).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The split-prime input `q≡3 mod 4, (p/q)=−1` is impossible for a coprime square. The unit-label arguments are not statements about mixed or scaled square solutions.|
|F2 numerator eight|The paired costs use `4X≡p`, `4Y≡1` and the integral multiplier 2. They give no extra even-factor requirement or assertion for 8/131 or 8/241.|
|F3 composites|Prime p is used at the slots and in choosing the split prime. No assertion for 4545.|
|F4 restricted|Neither minimum requires a single family such as ★, López or II₁. No restricted prediction at 409, 2521 or 3361.|

The step beyond a mere sign test is to compare **different** lifts at each of a whole set of labels with a *single* minimum. Near the end of the resulting interval, two small residues actually have to agree over the integers. This works also near squares, but does not produce a divisor at a moving modulus (B2).

## 1. Which minimum?

Fix a prime `p≡1 mod 8`. At `q≡3 mod 4`, `q>0`, put

    X=(p+q)/4,     Y=(pq+1)/4.

All coordinates below are positive integers. Let `D` be the global minimum of h in the first two rows, over **all** `q<p`; let `H` use all three rows with no upper bound on q. In the first two rows require `p∤q`.

    row       product       equation
    X:II      X=Gab         qc=b+a h²
    X:I       X=Gab         qc=b+p a h²
    Y:I       Y=Gac         qb=c+a h²                              (1)

Set an empty minimum to infinity. The direct rows are [CHARGE](../z129/CHARGE.md) §1 at `k=q, x=X`, with `u=ah`, credit `Ga` and debt h when `(h,b)=1`. Indeed multiply the original congruence by b using `4Gab≡p mod q`. At any minimum in these rows `(h,b)=1`: a common factor j divides c as `(q,b)=1`; replace `(a,b,c,h)` by `(ja,b/j,c/j,h/j)`. Thus D uses both types, all coefficients and all credits. In the reciprocal row `k=4Gab−p=(1+4Ga²h²)/q` need not be below p. This row can reselect **both** other denominators of the slot `pY` and in particular can put the rational one first in size.

The rows give

    4/p = 1/(Gab) + 1/(pGac) + h²/(T Gbc),   T=p in II, 1 in I.    (2)

Consequently `H≤D`, and `H=1` suffices for ES. In fact payment at `pY` is exactly `Y:I` with `h=1`: the residual fraction is `q/Y`, reduced; a split into two units is equivalent to `ac|Y, q|a+c` by taking the coprime legs of their denominators. Conversely use (2). In `Y:I`, even if `p|q` we have `(q,Y)=1`. If `h⁴<p` then `p∤k`: otherwise `p|b`, say `b=pj`, so

    c+a h²=j(4Gac−1),    a(4Gcj−h²)=c+j.

Thus `a≤c+j≤2cj`, `h²≥4Gcj−c−j≥2Gcj`, and `h⁴≥2Gac=2Y>p`, impossible. In that small-debt range this is a genuine lift at a possibly large direct coordinate k, with the preceding gcd reduction if needed. The reason for allowing every k is **not** to transport a small-debt lift to `k<p`; it is that debt one pays in the larger space too.

A prime `q≡3 mod 4` with `(p/q)=−1` exists by Dirichlet and reciprocity. Then `−X≡−p/4` is square mod q, giving `X:II` with `a=G=1`. Thus H is finite without assuming any ES solution. For sufficiently large p, `D≪_ε p^{1/(4√exp(1))+ε}` also follows from [z127 LEAST](../z127/LEAST.md) §§1–3 (rel. effective Burgess, Linnik, Mertens, Brun–Titchmarsh, reciprocity and the finite fallback there). Indeed their odd-index assertion implies `−1` is in the image of the primes of X modulo squares, hence some divisor d of X has `−d` square mod q. Use §2 below. This comparison is not needed for the exclusions.

## 2. The same obstruction at every competing label

Write `|w|_q` for the distance of a residue to 0 modulo q. Call `N=X` or `Y` **active at q** if for some `d|N`, `−d` is a unit square modulo q. Use `p∤q` for X. This is equivalent to existence of a row in (1) at that N: the forward direction follows below. In reverse `−ab` is square for `X:II` and `−ac` for `Y:I` by (1); in `X:I`, substituting `p≡4Gab` gives `−G` square.

**Theorem.** Use `J=H` for both X and Y, or `J=D` for X alone with `q<p`. At **every** active label in that range put `Δ=q−3J`. Then

1. `Δ≥0`.
2. At Y one necessarily has `q≤9+2Δ²`.
3. At X every nonempty squarefree product e of primes of X with `q>9+4eΔ²` is neither a square nor a negative square modulo q. In particular any set of primes of X with product M such that `q>9+4MΔ²` gives independent classes modulo squares and sign. Its cardinality is at most `ω(q)−1`. At prime q this excludes **each** prime factor r of X with `q>9+4rΔ²`.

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

**Increasing the interval using known factors.** For instance, for a prime q at X, `q≡7 mod 8` implies `2|X` and gives `q≤9+8Δ²`. If also `p≡1 mod 3`, then `q≡2 mod 3` gives `3|X`, hence `q≤9+12Δ²`. Thus at a hard prime any X-active prime q with `q>9+12Δ²` must be `19 mod 24`. This is not an existence assertion for a prime near the floor.

## 3. Larger intervals at 3 and at every exact prime power

Keep N,J as in §2. For **every** activating divisor d, in addition to (3) we can use

    |2f t|_q for f|d,             |f t|_q for f²|d.                 (5)

For the first, the signed ratio `f/(d/f)` is `−(f/r)²` mod q. Use `(b,a)=(f,d/f)` at `X:II`, or `(c,a)=(f,d/f)` at `Y:I`; the second follows directly from (3) at `d/f²`. In particular if `3|d`, then `J≤|6t|_q≤2Δ` and `q≥7J/2`. If `9|d`, then `J≤|3t|_q≤Δ` and `q≥4J`.

* Below `7J/2` we must have `9∤N`: otherwise multiply an activating d prime to 3 by 9. And if `3|N`, the class of 3 cannot be in the span of sign and the primes of `N/3` modulo squares. Indeed a relation gives some squarefree product e of primes of `N/3` with `3e` a square or a negative square. In the first case toggle `3e` on a squarefree activating d as in §2; in the second use `3e` directly. Both give an activating divisor divisible by 3. In particular for `p≡1 mod 3`, `J>1`, any active **prime** `q<7J/2` must satisfy `q≡1 mod 3`: q cannot be 3 and otherwise `q≡2 mod 3` implies `3|N` and the sign alone spans all squareclasses.
* Even in the larger interval `q<4J`, `27∤N`: multiply a d with `v₃(d)≤1` by 9. When 3 is square modulo q and `3|N` we can choose d with `v₃(d)=v₃(N)`, so `9∤N`. For a prime `q≡2 mod 3` here 3 is indeed square by reciprocity (`q≡11 mod 12`).

There is a simultaneous cost on **q itself**. Write `P∥q` here for the full power of a prime in q. For every active N with `q<4J`,

    Σ_{P∥q, P≠3} (P,3)/P  ≤  2Δ/q.                                 (6)

To see this take a single activating d and vary all CRT orientations of r. Each flip at P adds a fixed nonzero shift of exact additive order P to t: choose local signs once, then flip each chosen one independently. Thus it adds a shift of order `P/(P,3)` to `3t`. All resulting residues have representatives A in `[-Δ,Δ]` by (4). Since `4Δ<q`, the difference across an edge in a fixed direction, taken from the unflipped to the flipped choice, is the **same integer** whatever the other choices. Therefore the width of the A-values is the sum of the absolute differences in the independent directions (choose all positive or all negative increments). This is at least the left side of (6) multiplied by q. The P=3 term genuinely disappears in this argument.

**Sharpness of the constant in the sixfold test itself.** For the costs `|t|,|2t|,|6t|` alone on the unit circle, the maximum of the minimum is 2/7: the upper bound was just proved; take `t=2/7`. This is not a sharpness example for the arithmetic constraints.

## 4. Split labels get the square-root gain even in the direct minimum

Suppose `q≡3 mod 4`, `q³≤p`, and `s²≡−p mod q`. Take `J=D`. Then

    q≤9+(q−3D)².                                                      (7)

Use §2 with `d=X`, `r=s/2`. It supplies costs `|s/2|,|1/s|,|2/s|` at X. A further cost `h=|s|_q` comes from a **changed** direct level with the static slot `pC`, `C=(q+1)/4`: use

    G=C,   a=c=1,   b=(p+h²)/q,   k=4G b−p=(p+(q+1)h²)/q.

This is `X:II` at k. Indeed it is positive, `k≡3 mod 4`, and `k<p` since `(q+1)h²≤(q+1)q²/4<(q−1)p`. Thus `D≤|s|_q` too.

Use the static row again with `h′=|2s|_q`, `G=c=1`, `a=C`, `b=(p+C h′²)/q`. Its level `k′=(p+4C² h′²)/q` is direct since `4C² h′²≤(q+1)²q²/16<(q−1)p`. Thus both `|s|,|2s|` and `|1/s|,|2/s|` are pairs of available costs. The arc argument in (4) gives `A≡3s, B≡3/s` with `|A|,|B|≤Δ`. If `q≥4D` then `Δ≥q/4`, and `q≤9+q²/16` gives (7) anyway. Otherwise `Δ<q/4`. The other pair `|s/2|,|s|` gives `A′≡3s/2` with `|A′|≤Δ`. Consequently `A=2A′` as integers, by `3Δ<q`. Thus `AB−9` is odd and divisible by q. This proves (7).

For all sufficiently large p, (7) holds also for split `q<p` without the cube cutoff: the only nontrivial range `q<4D` satisfies it by the §1 comparison. No numerical onset from that comparison is used. Even when `q>3D`, the contradiction would need an **actual** split q close enough, or a violation of the constraints of §§2–3. In particular at `D=2` the exclusions are largely silent. I cannot force such a violation.
