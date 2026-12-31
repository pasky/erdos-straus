# GAUGE — testing every subword at the same prime

## §0

Result: At selected soluble hard primes no negative label of **signed rational height** through `T ≍ log p` pays on any of X,Y,S. In particular every negative subcontinuant of every HJ word with a positive record of height through T misses, without a length cutoff. The least height paying on S is exactly `f>exp((log p)^κ)`, attained by a length-five word with a repeated root 2 (§1).

Label: PROVED rel. [BYPASS](../z133/BYPASS.md) §§6–8 (including its internal, unrefereed digit energy inputs OMEGA10–11, H4, [BLIND](../z111/BLIND.md) §§1–3, [z78 WILD_ES](../z78/WILD_ES.md) §§6–6.2: Elsholtz–Tao, Shiu, Pólya–Vinogradov, and [FREE](../z110/FREE.md) §1), [STEER](../z111/STEER.md) §4's clean-scale transfer (Landau–Page, zero-free region, log-free zero density (7), smoothed explicit formula), fixed-progression PNT, Mertens, Brun–Titchmarsh, reciprocity, divisor bounds, quadratic ideal factorization and unit theorem. No GRH or prime tuple hypothesis. Internal, no effectivity or priority claim.

Scope: A method obstruction on **constructed** primes. Unrestricted completion at the tested labels, not at arbitrary further labels made with new factors. Minima of record size, or of HJ length *within* a record bound, not a global length minimum. No conclusion that ES fails, nor a proof at every prescribed prime.

Review: none (director to arrange).

Triage: BARRIER-SCOPED (whole HJ words and actual budgets; cf. z135 LOGJAM and TOLL).

STATUS delta: none.

## 1. Exit and statement

Fix a prime `p≡1 (8)`. An eligible label is `0<R<p, R≡3 (4)`. It pays if at least one of the following denominators can occur in an actual ES triple. Write Z for the budget:

|face|denominator|Z|
|---|---|---|
|X|`(p+R)/4`|`p(p+R)/4`|
|Y|`p(pR+1)/4`|`(pR+1)/4`|
|S|`p(R+1)/4`|`p(R+1)/4`|

**Actual exit.** It suffices to find *one* positive rational `w≡−1 (R)` with `B(w)|Z`, B the product of numerator and denominator in lowest terms. Indeed the remainder is `R/Z` reduced; use denominators `Z(1+w)/R,Z(1+1/w)/R`. Conversely the ratio of the two remaining denominators works: for coprime terms i,j of that ratio and common multiplier d one has `R d i j=Z(i+j)`, so `ij|Z, R|i+j`. In particular `r²≡−M, B(r)² B(M)|Z` suffices with `w=r²/M` ([VEER](../z134/VEER.md) §6). Even allowing arbitrary overlaps, changing the reserve after the cuts, or switching the type does not bypass the necessary test at R.

Call Q negative if `χ(Q)=(Q/p)=−1`. Use height

    H(Q)=min max(|u|,v)  over  v≥1, p∤v, Qv≡u mod p,

and `H₊` for the same minimum with `u>0`. Take the HJ expansion of `p/Q` for `0<Q<p` (ceiling quotients, digits ≥2). A block is any nonempty contiguous subword, with negative continuant K (`K(∅)=1`).

**Theorem.** Fix `0<κ<1/4, 0<λ<1/3`. For infinitely many primes `p≡1 (840)` with ★ there are `T ≍ log p`, primes `f<g` with `f>exp((log p)^κ), g>exp((log p)^λ)`, and the following simultaneous properties:

1. **Small records.** The least nonresidue ℓ is `≍ T^.99`, the only negative prime through T. At **every** eligible R with `H(R)≤T` and `χ(R)=−1` all three faces miss. This includes `≫T^.01` negative eligible integers through T alone.
2. **All cuts.** For *every* negative Q with `H₊(Q)≤T`, the word has length `≫log T`. Every eligible **negative** block continuant misses all three faces. In fact every eligible block continuant exceeding T misses even without the sign condition. This includes the whole search from all minimum positive record-height or record-product words, their reversals, and all words minimizing length under that height cutoff. No bound on intermediate word lengths is needed within the cutoff.
3. **Remote labels.** Every eligible `R` with `H(R)<f` misses S, and if `R≥√p` it misses X and Y as well, regardless of sign. The least H on S is **exactly f**, even requiring `R≥√p`, negative sign, and payment by a repeated 2 with `M≢−1 (R)`. Its word has length five. In contrast the least `H₊` of a negative word of length at most three is g. The least successful seven-chart ET period is f.

The height assertions are at the labels of the budgets, not the heights of the roots or an upper bound on the factors used in a completion. In particular part 3 leaves open small **integer** X and Y labels below f (apart from part 1). The length-three test and payment on the label itself are different tests. The distinction between minimal height and minimal length matters: these primes have a negative length-three word elsewhere.

**Idea.** A positive record `(v,u)` makes all but one HJ digit small. The entire chain of neighboring cuts then gives *affine* labels, even the inner blocks, with no restriction to a menu of transforms. At large affine labels the full budgets force small ET periods, except for a sparse inverse-face set; we include the resonant inverse case. At the small negative labels we must actually confront large prime factors. We combine the simultaneous energy construction in BYPASS and [MESHES](../z135/MESHES.md) §§1–3 with a sieve on both moving integers. Unlike [TOLL](../z135/TOLL.md) §5 and [REMDESC](../z116/REMDESC.md) §22 we discard the largest **digit group**, not the largest prime. This lets us spend a constant times `log p` on fixed digits. We do not obtain TOLL's paths or REMDESC's cap range. Unlike [LOGJAM](../z135/LOGJAM.md) §§1–7 there is no prime tuples input, but no arbitrary factoring and feedback into new labels either.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi seed at a square. The safe path starts with unit squares; no inference about mixed or scaled solutions.|
|F2 numerator eight|The budgets spend four and the short-word decoder uses four. No universal extra factor or conclusion at 8/131 or 8/241.|
|F3 composite zeros|The p letter is indivisible and the inverse permutation and prime-class transfer are at primes. No assertion at 105 or 4545.|
|F4 restricted primes|The ★ hit is planted separately, not asserted at arbitrary inputs such as 409, 2521 or 3361; the exclusions allow both types.|

## 2. A pointwise test for affine labels, and its sole exceptional branch

Use the seven ET rows with **actual** periods as in [z78 WILD_ES §6](../z78/WILD_ES.md). In the ET coordinates `a+b=ce`, a Type II tuple satisfies `4dab=p+e`, a Type I tuple `4dab=pe+1`. The relevant periods below are II1 and I4 (`4ab`), II2 (`4dac−1`), II3 (`4dae`), and I2 (`4ac(4dac−p)`). Both orientations are admitted.

Let `X<p≤2X`, `1≤H≤X^.01`. Consider *all* eligible R with

    D R = A p + B,       1≤A,D≤H,     |B|≤H.                       (1)

An X or S hit forces a successful ET period `≤4H²`. So does a Y hit except on a set of `O(X^.56)` primes **in total**. In the forced cases all prime factors of the period divide `2ABD`. Here `B≠0` by eligibility. This last assertion is about prime support, not divisibility by `2ABD` itself.

**X and S.** In each budget strip p from the ratio, and write the remaining coprime terms as u,v, the cofactor as d. In X without p, `p+R=4duv`, `u+v=tR`. Put `u≤v`, so `du≪H` since `R≫X/H`. Now `R|4d A u²−B`; this expression is `O(H³)` so vanishes. Hence

    D/A = (p+4du²)/R = 4dut−1,

an II2 period at `(a,b,c)=(u,v,t)`.

Otherwise `pu+v=tR`; this includes all of S since `uv≤(R+1)/4` alone precludes `R|u+v`. In X take `4duv=p+R`, giving Type I at `(a,b,c)=(u,t,v)`; in S take `4duv=R+1`, giving Type II at `(a,b,c)=(v,t,u)`. In both `R|Av−Bu`. If the expression is zero, `(u,v,t)=(A,B,D)/j` for `j=gcd(A,B)` by primitivity. Use I4 or II1.

Otherwise at least one of u,v is `≫R/H`, and d times the smaller is `O(H²)`. In X, large v gives `R|4du²+1`, large u gives `R|B²+4d A² v²`, both impossible by size. In S, large v gives `R|A−4d B u²`, large u gives `R|4d A v²−B`. These expressions are `O(H^6)` so must vanish. In the former case the II2 period `4dut−1=(4du²p+1)/R=D/B` works (use the other orientation). In the latter `e=(p+4dv²)/R=D/A` and the II3 period `4dve` divides `BD`. All displayed periods satisfy the stated size and support; they are below p, so these hits are unit-class tests.

**Y.** This uses the inverse-face count of [z122 WILD2 §4](../z122/WILD2.md) and [LOGJAM §6](../z135/LOGJAM.md), retaining the integer resonance rather than imposing a discriminant restriction. Write `4duv=pR+1, u+v=tR, u≤v`, `(u,v)=1`. Then

    k=4dut−p=(4du²+1)/R,
    (A t k−D u)p=D(uk+t)−B t k.                                  (2)

If the coefficient vanishes, `A k²−B k+D=0` so `k|D`. Since `(u,t)=1`, `u/t=A/(D/k)` gives `u|A, t|D/k`. The tuple `(a,b,c)=(u,v,t)` is Type I with I2 period `4utk|4AD`. This also handles a repeated root of that quadratic.

Otherwise `k≤p+2/R` and `t/u=(p+k)/(kR−1)≪H/k`. Thus `k≪Hu`, `tk≪Hu` and the right side of (2) is `O(H²u²)`. Hence `u≫√X/H, dt≪H√X`. For fixed A,B,D,d,t let `E=A d t²−D`. Then

    A d (u−v)² = E R²+B R−A.

Negative E is impossible. At zero there are only `X^o(1)` choices of d,t per A,D, and `O(√(HX))` differences, each fixing R since `B≠0`. At positive E use

    (2E R+B)²−4A d E (u−v)²=B²+4AE>0.

This costs `X^o(1)` possibilities per fixed tuple: factor in the integers for a square coefficient, and otherwise in the real quadratic maximal order. The principal ideal of a solution divides the nonzero right side, with divisor-power many possibilities. Both conjugates have polynomial size and hence reciprocal polynomial lower bounds; per ideal there are `O(log X)` generators in this range by the absolute lower bound on real quadratic fundamental units. Summing d,t by their product and then all A,B,D costs `≪X^{1/2+o(1)}H⁴`, proving the claim.

**Consequence.** If `H(R)≤H` and `R>H`, (1) holds: take the reduced signed representative `B/D`; `0<R<p` gives `1≤A≤D`. On S a small `R≤H` itself gives II2 at period R by the above coordinates. Thus excluding all ET hits of period `≤4f²` supported on primes `<f`, and removing the exceptional Y set, proves all the exclusions of part 3. This works also for a small negative intercept in (1). For X and S it is pointwise, with no exceptional set.

## 3. What one record controls

By [FREE §1](../z110/FREE.md), a reduced positive `Q≡u/v mod p` with `uv<p` is an actual record `(v,u)` in the Euclidean lattice of Q. Equivalently [Z68_SIGN Lemma 1](../../Z68_SIGN.md) gives a cut of the word

    P, b, W,       K(P)=v, K(W)=u,
    p=b v u−i u−v j,                                                 (3)

where i,j delete the last of P and first of W respectively, with zero after deleting from the empty block. These records have products at least ℓ on negative words, since `χ(uv)=−1`. Equality is attained at Q=ℓ; the same reasoning gives minimum positive height ℓ.

At **every** cut of the whole word the prefix and suffix continuants x,y omitting the pivot satisfy `Q x≡y mod p`, `χ(xy)=−1`; consecutive records have cross determinant p. For the actual label-use test, take even a block containing b with flanking suffix and prefix continuants `v′≤v, u′≤u` of P and W. Write `i′,j′` for the same deletions. Its continuant R satisfies

    uv R = v′u′ p + v′u′(iu+vj)−uv(i′u′+v′j′).

If `u,v≤T`, all three coefficients in (1) have absolute value at most `4T⁴`. Thus every eligible such block is excluded by §2 and the period avoidance of part 3, since `4T⁴<f`. Every block omitting b is at most T by strict continuant growth. This proves the block assertions from parts 1 and 3. The same argument excludes any other nonconstant affine expression (1) in those labels whose cleared coefficients are all strictly below f, not just literal subwords. It does **not** make a negative rational `−u/v` a positive record of height T.
