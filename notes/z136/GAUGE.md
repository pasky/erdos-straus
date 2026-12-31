# GAUGE — testing every subword at the same prime

## §0

Result: At selected soluble hard primes every large proper block continuant of **every** negative HJ word of record product through `T ≍ log p` has gcd `≤T p^.95` with the **entire denominator lcm of any solution**.

Label: PROVED rel. [CLASP](../z134/CLASP.md) §§1–2.4 (ET parametrization, reciprocity, divisor bounds; [Opus ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_CLASP_OPUS.md)), [BYPASS](../z133/BYPASS.md) §§6–8 (PROVED rel. its §0, Opus B–D ACCEPT-WITH-FIXES; not its §3 sketch or every-pair transfer), including OMEGA10–11,13, H4, [BLIND](../z111/BLIND.md) §§1–3, [z78 WILD_ES](../z78/WILD_ES.md) §§6–6.2 (seven-chart table including I3; Elsholtz–Tao, Shiu, Pólya–Vinogradov), [FREE](../z110/FREE.md) §1 and [STEER](../z111/STEER.md) §4's clean-scale transfer (Landau–Page, zero-free region, log-free zero density (7), smoothed explicit formula). The enlarged ET menu, coordinate restrictions for the adaptive forms and extra I3 probes are argued here in §§4–6, not covered by the BYPASS reviews.

Also used: [Z68_SIGN](../../Z68_SIGN.md) Lemma 1, [DEDEKIND_ES](../../DEDEKIND_ES.md) §2, [TRYHARD](../z113/TRYHARD.md) §2 NF1, [MESHES](../z135/MESHES.md) §§1–3,5 (upper square, probe method, elimination table), fixed-progression PNT, Mertens, Brun–Titchmarsh, reciprocity, divisor bounds, quadratic ideal factorization and unit theorem. The §2 inverse count is given here in full; [z122 WILD2](../z122/WILD2.md) §4 and [LOGJAM](../z135/LOGJAM.md) §6 are comparisons only. No GRH or prime tuple hypothesis. Internal, unrefereed; no effectivity or priority claim.

Scope: A method obstruction on **constructed** primes. No negative label of signed rational height through T pays on X,Y,S; least height paying on S is exactly `f>exp((log p)^κ)`, attained by a length-five word with a repeated root 2 (§1). Unrestricted completion at the tested labels; the lcm exclusion applies even after arbitrary changes of labels. It does not exclude using smaller pieces or fresh factors. Minima of record size, or of HJ length *within* a record bound, not a global length minimum. No conclusion that ES fails, nor a proof at every prescribed prime.

Review: Two independent hostile cross-lab Opus reviews of `034fae348`, both **ACCEPT-WITH-FIXES**. Clarifications below not separately re-audited. Replays are EVIDENCE for the identities, not asymptotic or minimality tests.

* [A](../../data/z136/xreview/REVIEW_GAUGE_OPUS.md) `6db3e9b92`: §§0–3,8 by hand and §4 exponents/interfaces. Checked 31,324 affine labels across 1,650 primes (no exceptional Y hits), 351,932 blocks in 3,000 random words, 267 records on 40 primes, 36,600 CF-length comparisons and one endpoint pair. No §§5–7 audit.
* [B](../../data/z136/xreview/REVIEW_GAUGE_OPUSB.md) `1a2d70146`: §§1–8 by hand, especially §§4–8 (precision, rough sieve and switch, Y elimination, probes, CLASP deductions, endpoints). Checked Y identities and Type I identities on 2,000 cases each, blocks of 3,000 random words, 8,341 instances of (3b) and four endpoints. B did not recheck MESHES's upper square or X elimination, BYPASS's D,P minimality beyond the pin change, STEER's character transfer or DEDEKIND_ES. Neither review re-proved the imported energy/envelope estimates, safe law, clean-scale input or CLASP's exceptional-set estimate.

Triage: BARRIER-SCOPED (whole HJ words and actual budgets; cf. z135 LOGJAM and TOLL).

STATUS delta: none.

## 1. Exit and statement

Fix a prime `p≡1 (8)`. Write ★ for the `c=1` Type II line, i.e. `p=4uBC−u−B` in positive integers ([FRONTIER §2.1](../../FRONTIER.md)). An eligible label is `0<R<p, R≡3 (4)`. It pays if at least one of the following denominators can occur in an actual ES triple. Write Z for the budget:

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
4. **No large piece of a moving block.** Take *all* negative words having a positive record `(v,u)` with `uv≤T`. For every proper block with continuant `Y>T`, and every ordinary solution with denominator lcm L′,

       gcd(Y,L′) ≤ T p^.95,      P⁺(gcd(Y,L′)) ≤ p^(5/12)             (P⁺(1)=1).

   Such Y are `≥p/T`; no solution's lcm contains `Y/m` for any divisor `m|Y` with `m≤p^.04`, since `Y/m≥p^.96/T>T p^.95` eventually. In these words all eligible smaller cross-products of consecutive records (their difference from the larger is p) also miss all three faces, **regardless of sign**, as does the label `buv−p` at the large central digit b if eligible. There is no assumption of squarefreeness, a cutoff on the solution denominators, or an opaque large factor.

Here a positive record of Q means a pair `(x,y)` with `1≤x,y<p`, `Q x≡y (p)` not weakly dominated in both coordinates by a distinct such pair. The height assertions are at the labels of the budgets, not the heights of the roots or an upper bound on the factors used in a completion. In particular part 3 leaves open small **integer** X and Y labels below f (apart from part 1). The length-three test and payment on the label itself are different tests. The distinction between minimal height and minimal length matters: these primes have a negative length-three word elsewhere.

**Idea.** A positive record `(v,u)` makes all but one HJ digit small. The entire chain of neighboring cuts then gives *affine* labels, even the inner blocks, with no restriction to a menu of transforms. At large affine labels the full budgets force small ET periods, except for a sparse inverse-face set; we include the resonant inverse case. At the small negative labels we must actually confront large prime factors. We combine the simultaneous energy construction in BYPASS and [MESHES](../z135/MESHES.md) §§1–3 with a sieve on both moving integers. Unlike [TOLL](../z135/TOLL.md) §5 and [REMDESC](../z116/REMDESC.md) §22 we discard the largest **digit group**, not the largest prime. This lets us spend a constant times `log p` on fixed digits. We do not obtain TOLL's paths or REMDESC's cap range. Unlike [LOGJAM](../z135/LOGJAM.md) §§1–7 there is no prime tuples input, but no arbitrary factoring and feedback into new labels either. For the lcm result we close the whole list of exact coincidences left by CLASP §1 at a varying collection of shifts read from all these words. This requires extra congruence probes for the last, nonlinear Type I coincidence (§§4,6–7).

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi seed at a square. The safe path starts with unit squares; no inference about mixed or scaled solutions.|
|F2 numerator eight|The budgets spend four and the short-word decoder uses four. No universal extra factor or conclusion at 8/131 or 8/241.|
|F3 composite zeros|The p letter is indivisible and the inverse permutation and prime-class transfer are at primes. No assertion at 105 or 4545.|
|F4 restricted primes|The ★ hit is planted separately, not asserted at arbitrary inputs such as 409, 2521 or 3361; the exclusions allow both types.|

## 2. A pointwise test for affine labels, and its sole exceptional branch

Use the seven ET rows with **actual** periods as in [z78 WILD_ES §6](../z78/WILD_ES.md). In the ET coordinates `a+b=ce`, a Type II tuple satisfies `4dab=p+e`, a Type I tuple `4dab=pe+1`. The relevant periods below are II1 and I4 (`4ab`), II2 (`4dac−1`), II3 (`4dae`), and I2 (`4ac(4dac−p)`). Both orientations are admitted.

Let `X<p≤2X` with X sufficiently large, `1≤H≤X^.01`. Here X in inequalities denotes the dyadic scale, distinct from the face X. Consider *all* eligible R with

    D R = A p + B,       1≤A,D≤H,     |B|≤H.                       (1)

An X or S hit forces a successful ET period `≤4H²`. So does a Y hit except on a set of `O(X^.56)` primes **in total**. In the forced cases all prime factors of the period divide `2ABD`. Here `B≠0` since `0<R<p` and `1≤D<p`, so `p∤DR`. This last assertion is about prime support, not divisibility by `2ABD` itself.

**X and S.** In each budget strip p from the ratio, and write the remaining coprime terms as u,v, the cofactor as d. In X without p, `p+R=4duv`, `u+v=tR`. Put `u≤v`, so `du≪H` since `R≫X/H`. Now `R|4d A u²−B`; this expression is `O(H³)` so vanishes. Hence

    D/A = (p+4du²)/R = 4dut−1,

an II2 period at `(a,b,c)=(u,v,t)`.

Otherwise `pu+v=tR`; this includes all of S since `uv≤(R+1)/4` alone precludes `R|u+v`. In X take `4duv=p+R`, giving Type I at `(a,b,c)=(u,t,v)`; in S take `4duv=R+1`, giving Type II at `(a,b,c)=(v,t,u)`. Indeed `R(u+t)=v(4du²+1)` in X, `R(v+t)=u(p+4dv²)` in S, so in each case `c|a+b` since `(R,uv)=1`; the claimed ET equations follow by substitution. In both `R|Av−Bu`. If the expression is zero, `(u,v,t)=(A,B,D)/j` for `j=gcd(A,B)` by primitivity. Use I4 or II1.

Otherwise at least one of u,v is `≫R/H`, and d times the smaller is `O(H²)`. In X, large v gives `R|4du²+1`, large u gives `R|B²+4d A² v²`, both impossible by size. In S, large v gives `R|A−4d B u²`, large u gives `R|4d A v²−B`. These expressions are `O(H^6)` so must vanish. In the former case the II2 period `4dut−1=(4du²p+1)/R=D/B` works (use the other orientation). In the latter `e=(p+4dv²)/R=D/A` and the II3 period `4dve` divides `BD`. All displayed periods satisfy the stated size and support; they are below p, so these hits are unit-class tests.

**Y.** Compare [z122 WILD2 §4](../z122/WILD2.md) and [LOGJAM §6](../z135/LOGJAM.md). Here we prove the count directly, retaining the integer resonance rather than imposing a discriminant restriction. No part of LOGJAM's conditional prime construction is used. Write `4duv=pR+1, u+v=tR, u≤v`, `(u,v)=1`. Then

    k=4dut−p=(4du²+1)/R,
    (A t k−D u)p=D(uk+t)−B t k.                                  (2)

If the coefficient vanishes, `A k²−B k+D=0` so `k|D`. Since `(u,t)=1`, `u/t=A/(D/k)` gives `u|A, t|D/k`. The tuple `(a,b,c)=(u,v,t)` is Type I with I2 period `4utk|4AD`. This also handles a repeated root of that quadratic.

Otherwise `k≤p+2/R` and `t/u=(p+k)/(kR−1)≪H/k`. Thus `k≪Hu`, `tk≪Hu` and the right side of (2) is `O(H²u²)`. Hence `u≫√X/H, dt≪H√X`. For fixed A,B,D,d,t let `E=A d t²−D`. Then

    A d (u−v)² = E R²+B R−A.

Negative E is impossible. At zero there are only `X^o(1)` choices of d,t per A,D, and `O(√(HX))` differences, each fixing R since `B≠0`. At positive E use

    (2E R+B)²−4A d E (u−v)²=B²+4AE>0.

This costs `X^o(1)` possibilities per fixed tuple: factor in the integers for a square coefficient, and otherwise in the real quadratic maximal order. The principal ideal of a solution divides the nonzero right side, with divisor-power many possibilities. Both conjugates have polynomial size and hence reciprocal polynomial lower bounds; per ideal there are `O(log X)` generators in this range by the absolute lower bound on real quadratic fundamental units. Summing d,t by their product and then all A,B,D costs `≪X^{1/2+o(1)}H⁴`, proving the claim.

**Consequence.** If `H(R)≤H` and `R>H`, (1) holds: take the reduced signed representative `B/D`; `0<R<p` gives `1≤A≤D`. On S a small `R≤H` itself gives II2 at period R by the above coordinates. Thus excluding all ET hits of period `≤4f²` supported on primes `<f`, and removing the exceptional Y set, proves all the exclusions of part 3. This works also for a small negative intercept in (1). In part 3, `R≥√p` is just a convenient sufficient range: the X,Y exclusions hold whenever `R>H(R)` and `H(R)<f`, in particular for `R>f>H(R)`. For X and S the affine test is pointwise, with no exceptional set.

## 3. What one record controls

By [FREE §1](../z110/FREE.md), a reduced positive `Q≡u/v mod p` with `uv<p` is an actual record `(v,u)` in the Euclidean lattice of Q. Equivalently [Z68_SIGN Lemma 1](../../Z68_SIGN.md) gives a cut of the word

    P, b, W,       K(P)=v, K(W)=u,
    p=b v u−i u−v j,                                                 (3)

where i,j delete the last of P and first of W respectively, with zero after deleting from the empty block. These records have products at least ℓ on negative words, since `χ(uv)=−1`. Equality is attained at Q=ℓ; the same reasoning gives minimum positive height ℓ.

At **every** cut of the whole word the prefix and suffix continuants x,y omitting the pivot satisfy `Q x≡y mod p`, `χ(xy)=−1`; consecutive records have cross determinant p. For the actual label-use test, take even a block containing b with flanking suffix and prefix continuants `v′≤v, u′≤u` of P and W. Write `i′,j′` for the same deletions. Its continuant R satisfies

    uv R = v′u′ p + v′u′(iu+vj)−uv(i′u′+v′j′).

If `u,v≤T`, all three coefficients in (1) have absolute value at most `4T⁴`. Thus every eligible such block is excluded by §2 and the period avoidance of part 3, since `4T⁴<f`. Every block omitting b is at most T by strict continuant growth. This proves the block assertions of part 2 using parts 1 and 3. The same argument excludes any other nonconstant affine expression (1) in those labels whose cleared coefficients are all strictly below f, not just literal subwords. It does **not** make a negative rational `−u/v` a positive record of height T.

**Which extra shifts?** For part 4 we take `uv≤T`, whence exactly one of u,v is divisible by ℓ. Reverse if necessary to put it in v. We shall arrange length `≤T^.03` on all these words. For a proper block Y containing b put

    A=v′u′,     B=u u′(i v′−v i′)+v v′(j u′−u j′),
    uv Y=A p+B,       h=A/(A,B),    w=B/(A,B).                        (3a)

Here `0<B/A<2uv`: trimming an outer digit block increases neither neighboring ratio `i/v,j/u`, with strict decrease on the trimmed side. In detail, for `P=P₀ P′` with nonempty `P₀` removed, `i v′−v i′=K(P₀ without last)>0` by the continuant determinant, also when `P′` is empty. The other side follows by reversal. Thus `Y≥p/T`, `h≤T, w≤2T², hw≤2T³`.

Every such shift `F=hp+w` satisfies

    ℓ | hw F.                                                        (3b)

If `ℓ∤A`, then `ℓ|F` directly. If `ℓ|A`, then `ℓ|v′` and in fact `v′=v`. Otherwise with `P₀` as above, `K(P₀ without last)` is a positive multiple of ℓ. Yet

    v ≥ K(P₀) v′ / (1+length(P₀)),

by the splitting formula `v=K(P₀)v′−K(P₀ without last)K(P′ without first)` and the bound `K(P₀ without last)/K(P₀)≤n/(n+1)` for length n (induct with digits ≥2). This contradicts `v≤T`, `ℓ>T^.99` and the length ceiling. With `v′=v` we have `ℓ²|B, ℓ∥A`, proving (3b).

For consecutive records `(x₁,y₁),(x₂,y₂)` in word order (prefix and suffix continuants omitting the pivot), `x₂y₁−x₁y₂=p`. Test the smaller product `R=x₁y₂`.

* If both pivots precede b, `x₁≤T` and `y₂` is a proper block containing b. By (3a), `uv R=x₁ A p+x₁ B` with A,B for that block. If both follow b, `y₂≤T` and `x₁` is such a block, giving `uv R=y₂ A p+y₂ B`. In both cases each coefficient is `≤4T⁵<f`; §2 and the base period exclusion below rule out payment if eligible.
* If the second pivot is b then `R=iu`; if the first is b then `R=vj`. These and `iu+vj=buv−p` are `≤2T`. Since `ℓ|v`, one has `ℓ|R` for `vj`, and `ℓ|p+R` for `iu` and `iu+vj` by (3).

For this reason we shall close *both* moving faces through `2T` at every label with `ℓ|R(p+R)(pR+1)`, and both divisor classes at the shifts (3a).

## 4. Simultaneous construction: profiles and whole-word length

We give the transfer details because an existence result at one modulus, or an exceptional set `o(π(X))`, would not allow these extra tests. All limiting estimates are along the clean scales U of STEER §4. Use `X=U^C`, C a sufficiently large absolute constant for that transfer, `L=log X`. Take constants

    max(κ,.18)<a<1/4,    max(a,λ)<b<1/3,        T=⌊c₀ L⌋

with `c₀>0` sufficiently small. We choose `.18` for convenience: it ensures `b<1/3<2a`, hence `log f<log g≤(log f)²` as in BYPASS §§7–8. The late-sieve loss in §6 when removing the probes needs only `a>.08`. Here a,b are exponents, not ET parameters or word digits; from now on W denotes the fixed modulus, not the right block of (3). Take primes `f≡−1 (96), g≡7 (8)` in the dyads starting at `exp(L^a), exp(L^b)` respectively. Prescribe

    p≡−3/2 mod f,       p≡−2 mod g.                               (4)

Our **base events** to avoid are:

* all seven ET unit atoms of period `m≤4f²` supported on primes strictly below f;
* the D,P lists of [BYPASS §7](../z133/BYPASS.md): unit classes `p≡−u mod n, u|n+1, 2≤n<g` or `p≡−x−y mod n, n=xy≥2, 1≤x,y<g, (x,y)=1`, in both cases retaining only classes with negative Jacobi sign on the odd part of n.

This avoids every shorter-height competitor for g by BYPASS §7. Here we reverse the f pin there. There is still no interference with ET or with the g pin (which divides no tested period). On f-multiples in D, both `u≡3/2` and `(n+1)/u≡2/3 mod f` have least representatives `≫f`; in P one coordinate is divisible by f, the other is `3/2 mod f`. Thus the **unconditioned** sum of reciprocal periods of compatible f-multiples is `≪(log g)²/f²`, using the harmonic sum in the two classes. This is the only pin-sensitive input to BYPASS §8's estimates.

**Choice of ℓ.** Fix `r=⌊.005 log T⌋`. For `2≤n≤T` let `N(n)` count HJ blocks of continuant n and length ≤r; include `N(1)=1`. Then

    ∑_{n≤T} N(n)/n ≤ T^.05 ∑_{i=0}^r (2^1.05 ∑_{j≥2} j^(−1.05))^i ≤ T^.1

for large T: the product of the digits is at most `2^i n` by the continuant recurrence. Choose a prime `T^.99<ℓ<2T^.99` such that `∑_{ℓ|n, n≤T} N(n)/n ≤ T^(−.8)`. This is possible by PNT since every such n has at most one such prime divisor. Require `p≡1 (840)` and every prime through T except ℓ positive in χ, with ℓ negative. Then the negative eligible integers through T are precisely `R=ℓm≤T, R≡3 (4)`, numbering `≍T^.01`.

After seeing the profile through `2T` define

    𝓡={R≤2T : R≡3 (4), ℓ|R(p+R)(pR+1)},       |𝓡| ≪ T^.01.

Use the forms `p+R, Rp+1` for these R and the primitive forms (3a) for all the words of part 4, calling their union `𝓕`. In making that list we can include every coprime pair `uv≤T, ℓ|v` and the formal split (3), irrespective of any later digits. Everything needed to choose this list depends just on `p mod ℓ`, `p mod uv` at the records and the signs. Specifically `i=[−p/u]_v, j=[−p/v]_u` by (3), using zero at modulus one. These give the reversed left and forward right words as `HJ(v/i), HJ(u/j)` with an empty word at `1/0`. Only b still depends on the later digits.

**Path.** Use the random safe path in BYPASS §8 through `Y₀=L^K`, K sufficiently large fixed. As there use BLIND for the **infinite** ET and D,P menus (in D,P remove the upper cutoffs and retain the sign filter). In particular all ET tests supported through `Y₀` are false there. Each step samples a **full l-adic unit**, not just the first digit, from Haar measure restricted to the permitted branches. Draw the initial square block with `1 mod 840` and good initial potential; at subsequent primes through `2T` impose the stated signs (use squares also from T to `2T`). These sign restrictions do not specify a unique lift: the sampled coordinate supplies all its higher digits. Thus by the time the path passes `2T`, even the residues modulo prime powers in `uv≤T` are known and the list 𝓕 is determined. Only later do we decide which initial strings of these coordinates to keep fixed for the prime transfer. At `2T<l≤Y₀` additionally require that no `F∈𝓕` vanish at l. If the list has more than `L^.08` entries ignore this additional restriction and discard that path later. Otherwise it removes at most `L^.08/(l−1)=o(1)` of the unit measure, so at each step after the initial block at least `1/4` of the total unit measure remains. The same cylinder estimate (11) in BYPASS holds on the path:

    Pr(p≡s mod n) ≪ 8^ω(n)/φ(n)                                   (5)

for n supported through `Y₀`. Here and below p in a profile test denotes its specified residues; the actual prime will be selected last.

With probability `1−o(1)` no negative word with `H₊≤T` can have length ≤r. Indeed (3) then has `ℓ|uv`; for each coprime u,v there are at most `N(u)N(v)` choices of the two blocks, fixing `p mod uv` by (3). By (5) their total probability is `≪ T^{o(1)} T^.1 T^(−.8)`. The calculation only needs agreement on these moduli. Three more conditions of probability `1−o(1)` allow an adaptive list.

* No positive pair `hw<T^.8` has `ℓ|hp+w`: use (5) at ℓ and `O(T^.8 log T)` pairs. Thus `R≥T^.8` in 𝓡, and `hw≥T^.8` in (3a) by (3b).
* Every part 4 word has length `≤T^.03`. There are `O(T^.01 log T)` candidate pairs `u,v` by writing `v=ℓs`. The right block has length `≤u≤T^.01`. For the left, (5) makes any given unit i at v cost `T^{o(1)}/v`. HJ length is at most one plus the ordinary continued-fraction digit sum of `i/v` ([DEDEKIND_ES](../../DEDEKIND_ES.md) §2). If any ordinary digit exceeds `M=T^.02`, a preceding convergent gives `ik≡z mod v`, `1≤k<v, 0<|z|≤v/(kM)`. For each k the possible z are multiples of `(k,v)` and each gives at most `(k,v)` values of i. Summing costs `O(v log v/M)` values in all. Since the ordinary length is `O(log v)` by Fibonacci growth, the union bound proves the assertion. Thus the number of forms is at most `L^.08`, including `O(T^.06)` blocks per candidate.
* Simultaneously for **all** primitive `F=hp+w, hw≤2T³`,

      D_F=∏_{l≤2T} l^{ord_l F}   satisfies   τ(D_F)≤T^.02,    l^{ord_l F}≤T^8   (l≤2T).           (6)

  Indeed `𝔼τ(D_F)^300≪(log T)^O(1)` by expanding `(e+1)^300` by nonnegative differences and using (5): each prime-power divisibility prescribes at most one unit class and the Euler factors are `1+O(1/l)`. The implied log exponent can be very large; only its fixedness matters. Use Markov and union over `O(T³ log T)` pairs, also at the first prime power above `T^8` for the second assertion.

**Projected loads.** We spell out the quantitative inputs to [BYPASS §§6–8](../z133/BYPASS.md). Set `β=1+1/log L`, `η=(3/4)log β`. On any uniform unit fibre fixing initial digits from the path through `Y₀` and both pins, a live event E at m has weight `x_E=β^{s_E}Pr(E)` where `s_E` counts primes still tested on free digits. Before the pins a common envelope on *every* such projection is

    β^ω(m)/φ(m) · ∏_{l^v∥m, l≤Y₀} ∑_{i=0}^v φ(l^i) [agreement mod l^i].

Delete incompatible f-multiples and multiply this by `f−1` on the rest of the f-multiples. The estimates (10)–(13) in BYPASS §8 apply with `t=log(4f²)` and exponent 3 for ET, `t=2 log g` and exponent 2 for D,P. Indeed the ET truncation only decreases the moments (10); the estimates use (5), `log Y₀=O_K(log t)`, `β=1+O(1/log t)` and the compatible pin sum above. The total expected envelope weighted by `1+log m_{Y₀}` (smooth part) is `≤L^{3a+o(1)}` or `≤L^{2b+o(1)}` respectively, using arbitrarily small fixed power losses throughout. The f-multiples alone cost `≪L^{O(1)}/√f`. The expected sum over `l>Y₀` of squared total incident envelopes off f-multiples is `≪_K L^{C₁}/Y₀` with `C₁` independent of K. These are envelope estimates prior to fixing any further precision, not conditional estimates assuming subsequent success.

**Extra probes, not base events.** The final Type I coincidence of §7 has a potentially large I3 period `m=4dck`: its parameter k need not be bounded by a power of T. Small k (`≤f^.8`) will already force a base event, and at `k≥X^.01` we can count away the exceptional primes directly. To treat the middle range, take **all** `1≤V₀≤2T`, positive c,d and integers k satisfying

    V₀ k=V₀²+4dc²,     f^.8 < k ≤ X^.01,     m=4dck.

Require `k≡3 (4), (k,4dc)=1`. Each unit root of `p²≡−4dc² (k)` joined by CRT to `p≡−k (4dc)` is a separate probe at m. This lists possible I3 hits without assuming the solution, its orientation or the adaptive list of shifts. For each probe discard incompatibilities with (4) and multiply the pre-pin envelope above by `∏_{s|m, s∈{f,g}}(s−1)`: only first digits are pinned, so any higher digits at these primes remain free. We require the **sum of these envelopes** to be `≤f^(−.1)`; this bounds the live weights uniformly on every projection and pays the integer count after deleting neighbours in §6. Indeed (5) bounds the expected envelope per class by

    β^ω(m) r₀ / φ(m) · ∏_{l^v∥m, l≤Y₀}(1+8v) ≪ r₀ m^{o(1)}/m,

up to an absolute constant, where `r₀=(m,fg)`: expand the product before averaging, apply (5) to the joint prescribed prefix, and cancel its totient. The `≤2^ω(k)` classes per triple are absorbed into `m^{o(1)}`. Since `m≤V₀ k²`, use `k^.02` for the combined subpower. Without pins sum `1/(dc)` through `X` and use `k^(−.98)≤f^(−.784)`.

If `s` is the larger pin present in m, then `k≥s/(2T)`. The harmonic sum over d,c costs `≪L² s^(−.3)`: for `s|dc` this follows by summing multiples, otherwise `s|k` gives `4dc²≡−V₀² mod s`. At least one of d,c exceeds `s^.3`, and for the larger variable, given the other, there are at most two classes with total harmonic cost `O(s^(−.3)+L/s)`. Thus the pinned contribution is `≪L^{O(1)} r₀ s^(−1.28)` per pin pattern, `≤f^(−.2)` eventually since `log g/log f→∞`. This proves the claimed option by Markov. These probes are **not** included in the digit energy bound.

By Markov choose a path with (6), all the length, list and size conditions, the probe bound, the two base weighted bounds up to small fixed power losses, total base f-multiple envelope below `η/4`, and every `l>Y₀` load off f-multiples below `η/4`. Fix both first-digit pins. For **every** prime l either `≤2T` or dividing some hw in 𝓕 (including `2T<l≤2T³`), fix the path modulo `l^j` with j least such that `l^j≥T^16`. This includes the full l-part of `4hw D_F`: the l-part of `4hw` is `≤8T³` and that of `D_F` is `≤T^8` by (6). In particular, even if `l²|w`, the class of `F/D_F mod 4hw` is fixed after division, not just its reduction modulo l. The extra primes are `≤2T³` and number `O(L^.08 log T)`, so cost `o(L)` in log modulus. As in BYPASS fix further digits whenever any `l≤Y₀` has total live base load above `η/2`, following this path. No deterministic event can hold (path safety off the pin, envelope below one on pin multiples). Each extra `log l` is charged to `2/η` times the incident envelopes times `log l`, and each event can be charged at l at most the exponent of l in its period. Thus for the final fixed modulus W and the remaining base events we have

    log W ≪ T+o(L),      ∑ x_E=o(L),      ∑ x_E log m_E=o(L),       (7)

with every load `≤η/2`; the last bound uses `4a,3b<1` with strict room. The leading cost in `log W` is the preload, `O(T)` by PNT with an absolute constant. In particular take `W≤U^.1` and `W≤X^.0001` by fixing `c₀` small. This fixed class preserves (6), the length exclusion, and the absence of all ET atoms whose periods divide `4hw D_F` for the respective forms by (6) and path safety. At every fixed prime above `2T` the forms are nonzero: this was imposed through `Y₀` and follows at f,g from (4), since `2w=3h` and `w=2h` are impossible at primitive pairs of product `≥T^.8`.

## 5. Selecting actual primes with rough tails

Write `H₀=g², Z₀=exp(L^.90)`. At primes `2T<l≤Z₀, l∤W` forbid all unit roots of `𝓕`, with `ρ_l` their number (`≤L^.08`). First include these events only through `H₀` in the base menu on the uniform unit fibre. This adds load `O(L^.08/l)=o(η)` at each such prime, `O(L^.08 log L)` to total mass and `O(L^.08 log H₀)=o(L)` to log-weighted mass by Mertens. Denote avoidance in this **early** menu by I with mean δ. It has `δ≥exp(−o(L))` by the local lemma; maximum log period and log number of atoms are `O(log g)` (use (10) of BYPASS), so the multiscale lemma [BYPASS §6](../z133/BYPASS.md) gives

    B₋ ≤ I ≤ B₊,       𝔼B₋≥.99δ,       𝔼B₊≤1.01δ,

with cell moduli `≤exp(o(L))` before adding W. For the upper polynomial use the same truncations and the square `B₊=(1−∑ I_j u_j)²` as in [MESHES §3](../z135/MESHES.md): on avoidance it equals one, and off avoidance the exact earlier indicators in place of `u_j` give zero inside the square. Cauchy and the same conditional squared error bound give the claimed excess, with the same log-level order.

At `H₀<l≤Z₀` use ordinary Bonferroni upper and lower polynomials `V₊,V₋` for joint avoidance, truncating by the **number of bad primes** at the even integer `2⌈L^.09⌉` and the next odd integer. With

    V=∏_{H₀<l≤Z₀} (1−ρ_l/(l−1)),

their means are `(1+o(1))V`, since total bad mass `s≪L^.08 log L`, `V≥exp(−2s)` and the difference costs at most `s^j/j!` for the odd order j. Log levels are `O(L^.99)=o(L)`. The two prime ranges are independent on this fibre. Therefore

    B₋ V₊ − B₊(V₊−V₋)

minorizes the complete avoidance indicator: first raise `B₋` to I and lower `B₊` to I, using `V₊≥0` and `V₊−V₋≥0`. Its mean is `≥.98δ V`, absolute first moment `≤1.03δ V` by comparison with the indicator.

Multiply by the fixed class modulo W. Every term factors through a modulus `≤W exp(o(L))≤U`, and every group character coefficient is bounded by the absolute first moment divided by `φ(W)`. Apply **exactly** [STEER §4](../z111/STEER.md)'s clean-scale inequality: the sum of absolute errors of the smooth prime-log sums over primitive characters of conductor through U is less than one fifth of the principal main term for C sufficiently large. Each primitive induces at most one character on the full finite unit group, and all its modulus primes are below X. Thus there are

    ≫ N₀ = X δ V / (φ(W)L)                                         (8)

primes in the interval satisfying the base exclusions, (4)–(7) and the sieve. In particular `N₀≥X^.999` eventually. Simply applying a prime progression error separately to every cell would not justify (8).

**Switch bound.** For any one form F and positive `u≤X^.70` supported on primes above Z₀, these primes with `u|F` number

    ≪ L^.10 N₀/u.                                                   (9)

We count **integers** in the fixed class and the one class at u, also sieving primality through Z₀. At early primes not dividing W, take the uniform residue law on **all** digits and add the forbidden first digit zero. Each old event is still a prefix cylinder and has probability no greater than in the unit law. The extra load `β/l` at `l>T` fits in the same slack in (7); the added weighted mass is `O(log H₀)`. Thus the early upper square applies again, with mean at most

    1.01 δ ∏_{l≤H₀, l∤W}(1−1/l).

Indeed the exact indicator has mean δ times the product by conditioning on units. The energy proof of BYPASS §6 uses only independent uniform digits, prefix cylinders and the load bounds; at an unfixed first digit it now has l rather than `l−1` possibilities. At later primes use the upper Bonferroni polynomial for bad mass `(1+ρ_l)/l`; its mean is `(1+o(1))V ∏_{H₀<l≤Z₀}(1−1/l)` by the local identity. Multiply the two nonnegative upper bounds. By Mertens the combined mean is `≪δ V W/(φ(W) log Z₀)`, since every prime of W is below `H₀`. This gives (9) after multiplying by `X/(Wu)` and using `L/log Z₀=L^.10`.

For precision on interval rounding, restrict the polynomial to the given progression mod `Wu` first. Every term is periodic there in the progression index with period `≤exp(o(L))`; primes dividing u never occur. A uniform residue in that index realizes the exact product laws on the remaining digits (at primes dividing W it realizes the free tails). Hence its additive Fourier expansion has at most `exp(o(L))` distinct frequencies, each coefficient bounded by the mean by nonnegativity. Each nonconstant frequency sums to `O(exp(o(L)))` by the geometric series. This relative rounding cost is negligible since `X/(Wu)≥X^.29`. No bound on the total coefficient norm in the original cells is needed.

## 6. Arbitrary splits on touched shifts

For `R∈𝓡` let `F=p+R` or `Rp+1`, so `N=F/4=D N′`, `D=D_F/4` with `N′` supported above Z₀. On X or Y, a hit uses digits `−1,0,1` on each prime occurrence of N and a digit on p (zero on Y). These really are the full tests, by §1. The residue of `N′ mod R` is fixed since W specifies F through `4D R`.

If all digits on `N′` are the same, this gives an ET hit at a period dividing `4R D_F`, excluded in §4. Here are details. Up to inversion the test reads

    p^i (N′)^h a/b ≡ −1 mod R,       D=Gab,       h=0,1,            (10)

with `i=−1,0,1` and `i≥0` when `h=0`, `i=0` throughout Y. On X these are rows II1, I2 for `h=0` and I1, II3, I3 respectively in increasing i for `h=1`, by the elimination table in MESHES §5: substitute `4N≡p`, keeping `p≡−R mod 4D`. On Y the first case is I4; the other gives `R|4G b²+1` and `4G b|p+(4G b²+1)/R` using `4N≡1`, hence I1. All required classes are units, since `N<p` on X and `p∤N` on Y. This handles the empty tail too.

We also exclude **both** NF1 tests of [TRYHARD §2](../z113/TRYHARD.md) on any `F=hp+w` of (3a): a positive divisor m with `m≡−1` (II) or `m≡−p` (I) modulo `4hw`. In fact m is odd; on `N′=F/D_F` this uses digits 0 or 1, and W fixes `N′ mod 4hw`. If these digits are constant we again have a period dividing `4hw D_F`: for `m|D_F` use II2 or I2 directly. For `s=F/m|D_F` use II1 with `(a,b,c)=(w,s,h)` or I4 with `(a,b,c)=(h,s,w)`, respectively, and `d=(m+1)/(4hw)` or `(m+p)/(4hw)`. These are actual unit classes; the auxiliary small factors divide `hw D_F` prime to p. Thus constant tail digits are impossible.

For any remaining hit, group the prime occurrences of `N′` by their three digits (use an empty third group for NF1). Eliminate a group of largest product using the fixed residue of `N′`. The other two groups have joint product

    1<u≤(N′)^(2/3)≤X^.70.

At least one occurrence in them is present; mark one prime t there. Given the digits on the small part and p, the eliminated digit, the marked digit and the other occurrences and their two groups, t satisfies a power equation of exponent of absolute value 1 or 2 modulo R. Indeed replace the contribution of the large group with digit j by `(N′)^j` times the other two groups to power `−j`; the new digits of the latter groups are their differences from j. The root count is `≤2^ω(R)` at odd R. In NF1 replace R here by `4hw`: the power is ±1, so at most one class (if m is odd, all selected small factors are units since `(F,hw)=1`). Writing J for either modulus, the harmonic cost for t is

    ≪ 2^ω(J) log L / φ(J) ≤ L^(−.8+o(1))

by Brun–Titchmarsh and partial summation on `Z₀<t≤X^.70`, since `T^.8≤J≤8T³`. For the two remaining groups after removing t the reciprocal sum, permitting arbitrary multiplicities and ignoring product cutoffs, costs

    ∏_{Z₀<l≤X^.70}(1−1/l)^(−2) ≪ L^.20

by Mertens. This enumeration overcounts splits even when the marked prime occurs in both groups. The digits on the small part have `≤τ(D_F)²≤T^.04` possible ratios. Summing (9), including all `O(L^.08)` forms, costs relative to (8) at most

    ≪ L^(.10+.08+.20+.04−.8+o(1))=o(1).

**Removing the probes.** At each live probe of §4 with modulus m, delete all early events sharing a free prime with m. Their total weight is `≤η ω(m)` so by the local lemma ([BYPASS §6](../z133/BYPASS.md)) the remaining avoidance has mean `≤δ β^ω(m)` on the uniform unit fibre. We may count **integers** without late sieve conditions, in the single progression modulo `[W,m]`. Impose the remaining early events with the same upper square as in (9), including nonunit exclusions at primes outside W not dividing m. Its mean is at most `1.01 δ β^ω(m)` because remaining events use no free digit of m. The same rounding estimate works since `m≤V₀ X^.02` with `V₀≤2T`. So the count costs

    ≪ X δ β^ω(m) (W,m)/(W m).

The factor `β^ω(m) (W,m)/m` on a compatible probe is bounded by the envelope of §4: clip each fixed precision to the exponent in m, using `φ(l^i)/φ(l^j)=l^(i−j)` for `1≤i≤j`, `1/φ(l^j)≥l^(−j)` otherwise. Thus the loss relative to (8) is `≪L f^(−.1)/V=o(1)` since `log(1/V)≪L^.08 log L` and `a>.08`. The use of a uniform upper square **after deleting neighbours**, not an absolute count at one prime progression, is important here.

This seals X and Y at all labels in 𝓡, both NF1 classes at every (3a), and every probe, on the same population. Remove also the Y exceptions of §2, using e.g. `H=2f`. This proves parts 1–2, the lower bounds in part 3 and the adjacent-label assertions of part 4.

## 7. Changing all slots: the lcm conclusion

Delete the `O(X^.998)=o(N₀)` exceptional primes of [CLASP §§1–2.4](../z134/CLASP.md). Its (1) gives primitive ET coordinates, with `a,b,c` pairwise coprime. Allow either order of a,b and write `k=4dac−p` in I. At any primitive `F=hp+w` of (3a) the hypothesis `hw≤X^.001` holds. If `gcd(F,L′)>X^.95` or this gcd has a prime `>X^(5/12)`, one of CLASP (2)'s coincidences must hold:

    II     ha=wc,    he=w,     h(4da²+e)=w;
    I      wa=hc,    we=h,     hk=w,          hwk=w²+4dh²c².       (11)

Since `Y | (A,B)F` and `(A,B)≤T` in (3a), it suffices to exclude these coincidences. This is the reason for the factor T in the gcd conclusion.

The first entry of each row is NF1 on F, excluded. The next equality in each row gives `e=w` with `h=1` in II or `e=h` with `w=1` in I by coprimality. Similarly `hk=w` gives `k=w, h=1`. All the resulting labels are `≤2T` (if `h=1`, use `w=B/A<2uv`; if `w=1`, `h≤T`). They belong to 𝓡 by (3b). These are respectively X, Y, X hits: in the first two use `e|a+b` at the respective budget `pabd` or `abd`; for the last, `p+k=4dac` and `kb=pa+c`. The last II equality has `h=1`, forcing `4da²+e=w≤2T`, hence a small II3 period `4dae`.

**Last Type I coincidence.** Here `h|w²` so `h=1`, and with `V₀=w≤2T` it reads

    V₀k=V₀²+4dc²,        V₀(p+V₀)=4dc Δ,        Δ=a V₀−c>0.

The identity `ek=4da²+1` implies `k | V₀² a²−c²=Δ(2c+Δ)` by multiplying by `c²`. Hence `p+V₀≤k Δ/c≤3Δ³`: use `Δ<c` and `Δ≥c` separately. Thus `dc≪T X^(2/3)`. For `k≥X^.01` remove all such primes: fixed V₀,d,c give k and restrict a to `≤2^ω(k)` classes modulo k, by the same identity and odd k. The interval for a has length `O(X/(dc))`. The total cost summed over V₀,d,c is `≪X^{.99+o(1)}=o(N₀)` by the divisor bound. For `k≤X^.01`, `p≡−k (4dc)`, `p²≡−4dc² (k)` and `(k,4dc)=1` by primality and `k<p`. These are the I3 classes at `m=4dck≤V₀ k²`. If `k≤f^.8` this is a period `<f²` supported below f since `4dc²=V₀(k−V₀)`, so was excluded with the base events. Otherwise it was removed by the probe bound. This completes the exclusion of (11).

## 8. Exact ends and gap

Put `d=(f+1)/24`, `b′=(2p+3)/f`. Then `4·3 b′·2 d=2p+3+b′` gives a Type II tuple at `a=3,c=2`, with II2 period f. The other static label is

    R=8 b′ d−1 = ((2(f+1)/3)p+1)/f.

It is eligible above `√p`, `χ(R)=χ(f)=−1` by (4) and reciprocity, and `R≡1/f mod p`. At S, `2p+b′=3R`, so `w=2p/b′` works. In fact `M=2b′/p ≡−4 mod R`, `4B(M)=8 b′p | Z=2p b′d` since `4|d`. This is a genuine repeated 2 at height f: `R≡1/f` gives `H(R)≤f`, while `Rv≡u` with `|u|,v<f` would force `v=fu` since `|v−fu|<p`, impossible for `0<v<f`. For the length claim the word of `p/R` reverses that of `p/f`, by the continuant matrix identity. The latter starts at `⌈p/f⌉`, with remaining digits `2,(f+7)/6,2,2` by the remainder `(f+3)/2`. At g, `p/g` has digits `(p+2)/g,(g+1)/2,2` with middle digit divisible by four; this gives ★ as in BYPASS §7, with `(u,B,C)=(2,(p+2)/g,(g+1)/8)` in §1. Its sign is negative by reciprocity. The D,P exclusion gives minimality, as claimed.

**Gap.** At a prescribed prime the short rational record supplies an entire Euclidean chain of simultaneous affine identities, not the small ET hit required by §2. Even using arbitrary fractional roots, changing M, or allowing direct completion without any root constraint at those labels cannot force the hit from that supply. A possible escape is a new label using only a *small piece* of a large cut entry, no longer a small affine expression; another is a word with no short positive record. The argument does not forbid either, nor all unforced small integer labels. The counting over p only constructs soluble examples against this method; it gives no inference from many words or quadratic signs to payment at an arbitrary p, including near squares. Ordinary ES remains open.
