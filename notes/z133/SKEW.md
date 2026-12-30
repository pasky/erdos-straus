# SKEW — paying for the uncredited factor in a moving shift

## §0

Result: At each sufficiently large prime p in the six Mordell classes `1,121,169,289,361,529 mod 840`, with least nonresidue ℓ, there is a direct Type II lift at **shift price** `hv≪_ε min(ℓ^(1+θ+ε),p^(θ+ε))`, `θ=1/(4√exp(1))`. Relative to Dirichlet GRH one can use `hv≪ℓ log²(2ℓ)` and require 3 in the credit. More generally one can prescribe an incoming credit divisor `D≤p^(1/3−ε)` at shift price `≪ℓ min(D,rad(D) log(2D)) 2^ω(D) log²(2ℓD)` under the same GRH input. These are lifts, **not** unrestricted minima or payments. In the inverse-five residual, a Type II payment keeping the exact gcd of the reversed orientation needs at least the price of the first [INVERSE](INVERSE.md) example (pin `3616e78e8`, §4 below).

Result: §§5–7 remove **all** gcd and credit requirements except `Q|x`. For a prime `Q≥47` in `5p+1=6Qm` on the residual, a Type II payment at any such direct x requires `3m≥44Q+169` (attained); there is also a divisor-size bound for composite Q. On balanced prime pairs `m=Q+L` with fixed sufficiently large gap, even Type I retention costs power sparsity. Conditional simultaneous traps have no payment of either type at **any** x with `0<4x−p≤2p` sharing even one prime of Qm, including every possible least denominator with that property, despite a separate ★ hit. §§8–9 strengthen the traps to two actual unrestricted minima three, also excluding Q,m in **any slot** of a Type II payment and all denominators `≤p^(7/6−ε)` for either type.

Label: §§1,4–5 PROVED elementary (including reciprocity), §5's sharpness example EVIDENCE via trial division. §2 PROVED rel. Burgess, the Burgess–Vinogradov least-nonresidue bound, Mertens, Brun–Titchmarsh (BT), Linnik, quadratic reciprocity and CRT (variant of [z127 LEAST §2](../z127/LEAST.md) with test primes restricted to `3 mod 4`); §3 PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; transfer not formalized), its classical smooth prime-character estimate, Mertens, Hensel, the divisor bound and CRT. §6 and §§8–9 counts PROVED rel. elementary ideal arithmetic in quadratic fields and the divisor bound. §§7–9 prime supply CONDITIONAL on quantitative Schinzel H, also Dirichlet, CRT and reciprocity.

Scope: §§1–5 at prescribed p, §6 exception **count** on a polynomial locus, §7 constructed primes. §§8–9 impose further simultaneous conditions by power-saving deletions on §7's locus under the same conditional supply; §9 deletes at most `X^(1−3ε+o(1))` further exceptions per dyad for fixed `0<ε<1/6`. No exclusion of Type I Q/m-slots above `p^(7/6−ε)` (test (14) open). No strict drop or general ES conclusion, no effectivity or priority claim.

Review: Cross-lab hostile Opus, all ACCEPT-WITH-FIXES. Review fixes here, including the §5 parity correction and full six-case argument, not separately re-audited.

* [A](../../data/z133/xreview/REVIEW_SKEW_OPUS.md) `50c03acaa` at `44baded82`: §§1–4 by hand, bounded replays of §2.2, §3 and §4's exact-gcd and B tests, not the asymptotic thresholds.
* [B](../../data/z133/xreview/REVIEW_SKEW_OPUSB.md) `d506bd655` at `15a3fabb2`: §§5–8 and associated §0 by hand, including admissibility but not the quantitative H input. Replayed §5 examples, small cases and 867 subthreshold splits, §8.1 on six balanced instances, §§5–6 across the stated x range on two; §8.2 by hand only. Identified the two §5 proof errors corrected below.
* [C](../../data/z133/xreview/REVIEW_SKEW_OPUSC.md) `17052d9d7` at `5664fa628`: §9 and associated §0, including the uses of §§6.1,6.3,6.4,7,8.2 (not a fresh review of §§1–8 or ideal-count uniformity). Symbolic identities, bounded (13) search and limited (14) converse replay; no trap-supply check.

Triage: NULL (partial lift); §§4–9 BARRIER-SCOPED (inverse-factor retention).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The choice of v has negative Jacobi sign at p, not available at a square. The factor `Q≡11 (20)` in §4 would give `(p/Q)=(−5/Q)=−1`, likewise impossible.|
|F2 numerator eight|The CRT pays divisibility by `4hv` and the identities use 4. No guarantee of an extra dyadic digit for a numerator-eight payment. No prediction at 131 or 241.|
|F3 composite controls|Primality is used in the sign and factor tests. No result for 105,4545.|
|F4 restricted primes|No universal payment, in particular none on ★, Type A or a single field at 409,2521,3361. At 2521 the inverse-five factorization is `5p+1=6·11·191`; see §4.|

**Screen.** §§5–9 concern residual prime splits, with simultaneous traps only on a constructed locus; no prediction for 8/131, 8/241 or the composite controls 105,4545. The lift construction bypasses [z132 FORCE](../z132/FORCE.md)'s small-price obstruction for *lift existence* by letting the quotient respond to the uncredited factor and using the **whole** shift as divisor. In contrast with activation alone we solve the moving square congruence including its 2-part and enforce the height cutoff. Under Dickson a constant multiple of ℓ cannot suffice even for this relaxed task (FORCE §§1–3). Not a B2 bypass at debt one: the same choices must then satisfy an extra divisibility, not a local sign. No near-square restriction. No signed reflection, cross-shift pooling or inferred population of payments.

## 1. The transfer at one p

Take p in the six Mordell classes and use [FORCE §1](../z132/FORCE.md) for Type II:

    x=Gdv=(p+k)/4,   k≡3 mod 4,   0<k<p,    kh=v+d y²,    (y,v)=1.

The lift has coefficient G, root `u=dy`, gcd d, credit Gd, debt y, quotient h and uncredited factor v. Thus `k|p+4Gu²` (multiply by v), and

    4/p = 1/x + 1/(pGdh) + y²/(pGvh).                               (1)

Its shift is `hp+v=d(4Ghv−y²)` and shift price is `hv`, **not** the price Gu. For a prescribed positive integer D require D in the credit. We use `d=1`, `m=hp+v` and solve

    y² ≡ −m mod 4hvD,       (h,v)=1,      v<p,      v+y²<hp.            (2)

Then `(y,v)=1` and

    G=(m+y²)/(4hv),    D|G,    k=(v+y²)/h=4Gv−p.

These give (1) with `p/4<x<p/2`. The payment test on (1) itself is `y²|pGvh`; for `y<p`, `(y,hv)=1` this is `y²|G`. In particular we are not claiming that a solution of (2) provides the required divisor of m. We can drop old denominators and credit; any previous debt dividing D enters the new credit. A strict displayed decrease from D would require `y<D`, which the period `4hvD` in (2) does not give.

## 2. Unconditional prices for D=1

In the following bounds a sufficiently small fixed `ε>0` suffices. We obtain both bounds, possibly by different choices, with `y≤4hv`, `k≤17hv²`. We check `hv²=o(p)` below; this makes every least positive representative in (2) small enough.

### 2.1. The auxiliary primes

We use the following variant of [z127 LEAST §§2–3](../z127/LEAST.md). For any sufficiently large odd prime P, write `χ_P=(·/P)`. Fix `0<κ<θ` and put `Y=P^(θ+ε)`. If no odd negative prime `q≤P^κ` exists and `χ_P(2)=1`, there is a negative prime `P^κ<q≤Y` with a **bounded prime** `s≡3 (4)` satisfying `(s/q)=−1`. The bound depends only on κ and ε.

Indeed choose `ξ>0` with `1<(1/4+ξ)/(θ+ε)<√exp(1)`. Burgess at `Z=P^(1/4+ξ)` gives `(1/2+o(1))Z` negative integers. Those with prime factor exceeding Y cost at most `Z(log(log Z/log Y)+o(1))` by Mertens, leaving a positive proportion. By counting multiples this gives reciprocal mass `≫_ε 1` of negative q in the stated interval. For any fixed list of N distinct primes `s≡3 (4)` the q positive at every test `(s/q)` occupy a `2^(−N)` fraction of the unit classes modulo four times their product, by fixing q modulo 4 and using reciprocity. By BT on dyads their reciprocal mass is `O_κ(2^(−N))` for P sufficiently large (the fixed modulus is less than the square root of the dyad). Increase N to finish.

### 2.2. The ℓ-form

For `ℓ≡3 (4)` take `h=1,v=ℓ`; then `−m` is a square modulo ℓ and zero modulo four. For `ℓ≡5 (8)` take `h=2,v=ℓ`; now `−m≡1 (8)` and `(−2p/ℓ)=1`. Here and below `p≡1 (8)` and `(p/ℓ)=−1`.

Suppose `ℓ≡1 (8)` and large. Let A be a Linnik exponent at least 1, and take `κ=θ/(4A)`. If available, take a prime h below or equal to `ℓ^κ` negative at ℓ. Otherwise apply §2.1 at `P=ℓ` for such a prime h through `ℓ^(θ+ε)` with the bounded s there. In either case h is odd. For `h≡3 (4)` put `v=ℓ`. For `h≡1 (4)` put `v=ℓs`, using §2.1's s for the large h and, at small h, a prime `s≡3 (4)` with `(s/h)=−1` of size `≪h^A` by CRT and Linnik. Thus `s<ℓ`, so `(p/s)=1`. We have in both cases `hv≪_ε ℓ^(1+θ+ε)`, `m≡0 (4)` and `(−hp/ℓ)=1`. At h we need `(−v/h)=1`: here `(ℓ/h)=−1` and either `h≡3 (4)` or the extra s reverses the sign. When present, s also gives `(−hp/s)=1` since `(h/s)=(s/h)=−1`. This pays (2) by CRT.

For bounded ℓ one can always use `v=ℓ` and a bounded odd prime `h≡−ℓ (4)` with `(h/ℓ)=−(−1/ℓ)` by CRT and Linnik; then `(−ℓ/h)=1`, `(−hp/ℓ)=1` and `m≡0 (4)`. Since `ℓ≤p^(θ+ε)` for all sufficiently large p by the Burgess–Mertens argument above, `hv²≤(hv)²≪_ε ℓ^(2+2θ+2ε)=o(p)`.

### 2.3. The p-form

If `ℓ≤p^.05` the preceding bound already suffices. Otherwise apply §2.1 with `P=p`, `κ=.05`. Put `v=q`, and take `h=1` if `q≡3 (4)`, or `h=s` if `q≡1 (4)`. Then `(−hp/q)=1`, at s when used `(−q/s)=1`, and `m≡0 (4)`. Hence `hv≪_ε p^(θ+ε)` and `hv²=o(p)`. This proves the unconditional claims. ∎

## 3. Paying for a moving D

Under the inputs of §0, uniformly for **every** `1≤D≤p^(1/3−ε)` as p grows, one can take in (2)

    v=ℓ,       h prime,       h ≪ min(D,rad(D) log(2D)) · 2^ω(D) · log²(2ℓD),
    y ≤ 4hℓD,      k ≤ 17hℓ²D².                                      (3)

Thus any fixed D, e.g. 3, costs only a constant on the `ℓ log²(2ℓ)` price scale. D can be chosen after p. In particular (3) works at **every** inverse-five residual p in the range, without prescribing a prime in the opposite credit of [INVERSE](INVERSE.md). This is only a credit link, not its payment. No unrestricted minimum is claimed at the recipient.

Take `h≡−ℓ (4)` with `(h/ℓ)=−(−1/ℓ)`, so `(−hp/ℓ)=(−ℓ/h)=1` by reciprocity. To lift at 2 require `hp+ℓ≡−4 mod 32`: `−m/4≡1 mod 8` is a square to all precisions. At 3 impose `hp+ℓ≡−9 mod 27`, a unit class of h since `ℓ≥11`; then `−m/9≡1 mod 3` is a square to all precisions there too. At every other prime `r|D`, `r≠ℓ`, require `−hp−ℓ` to be a **nonzero** square mod r, giving at least `(r−3)/2` of the `r−1` unit classes; when `r∥D` also allow zero, giving at least `(r−1)/2`. All the required roots exist at the needed precisions by Hensel at nonzero residues. This is the entire extra cost in local conditions.

Here are details on the size of h. Let M be `32·27` times the product of those other primes r. The set of allowed units A modulo M has density `δ=|A|/φ(M)≫2^(-ω(D)) ∏_{r|M,r≥5}(1−2/(r−1))`. Expand its indicator in characters; the sum of absolute coefficients is at most `√(φ(M)δ)` by Parseval. Multiply by the projector `(1±(·/ℓ))/2`, omitting h equal to ℓ. Only the principal-principal term has a main term, as `(M,ℓ)=1`. With a fixed nonnegative smooth bump of positive integral supported on `(1,2)` at scale T and log prime weights, Dirichlet GRH gives error `O(√T log(2MℓT))` per character, including prime powers and exclusions, by the classical smooth explicit formula. The main term is `≍δT`; thus

    h ≪ φ(M) δ^(−1) log²(2Mℓ)

suffices (take a sufficiently large absolute constant). In `φ(M)/δ` a prime `r≥5` contributes at most `2(r−1)` when `r∥D` and `2(r−1)²/(r−3)` otherwise. These are at most `2r^{ord_r(D)}`; alternatively use `2r(1+1/r+4/[r(r−3)])` at each prime, costing only `O(log(2D))` beyond `rad(D) · 2^ω(D)` by Mertens. This proves the claimed price bound. Finally the same GRH estimate for the nonprincipal character at p gives `ℓ≪log²(2p)`, so `hℓ²D²=p^{o(1)} O(D³)=o(p)` by the divisor bound. A positive root in one period now works as in §1. ∎

## 4. What moves if one keeps the reversed gcd?

Use the residual of [INVERSE §1](INVERSE.md) at `3616e78e8`: `p≡1,121,361 mod 840`, `5p+1=6Qm`, `Q,m≡11 mod 20`, every prime factor of Qm equal to 1 modulo 5. This section's algebra also works for the other three Mordell classes given the same factorization hypotheses. Thus no divisor of `5p+1` is 4 modulo 5. The reversed orientation uses `d=6Q`. Consider **any** Type II payment of debt one at a direct level with that exact gcd, allowing every quotient h and uncredited factor v, with no slot-retention condition. Then

    k=(6Q a+1)/5,       a≡9 mod 20,      1≤a<m,
    v=hk−6Q,            v | (m+a)/20.                                (4)

Indeed `6Q|x`, so `5k−1=20x−(5p+1)` is a positive multiple `6Qa`, and `(m+a)/20=x/(6Q)` is integral. Conversely (4) with `v,h>0` gives (1) at `G=(m+a)/(20v)` and debt one. The bound `a<m` is equivalent here to `k<p` since `6Q(m−a)>2`. Its credit contains 3.

Thus `hv≥v≥(24Q+1)/5`, with equality only at `h=1,a=9`: precisely the first divisor test of INVERSE. In particular `m+9≥96Q+4` is necessary, since `(m+a)/20≥(6Qa+1)/5−6Q` and `a≥9`. More generally take `B>1` dividing `5p+1`. If `B|d` then `B|h−5v` by `d|hp+v`; at debt one this difference cannot be zero. Otherwise `d=v(5k−1)`, giving `5p+1=(20Gv²−1)(5k−1)` with a forbidden divisor. Thus `max(h,5v)≥B` **at debt one**. If instead `B|v`, then `B|h−5d y²`, and equality to zero forces `y=1` since `(h,y)=1`, then `v=d(5k−1)` and the same contradiction with d in place of v. Hence `max(h,5d y²)≥B` **at every debt**. In particular for `v=ℓ|5p+1` and `h<ℓ`, a whole-shift lift with `d=1` has `y≥√((ℓ+h)/5)` while payment in (1) requires `y²|G`.

At `2521`, `Q=11,m=191` have `m+9=200<1060=96Q+4`, so even with variable h this exact-gcd form fails. This is not a veto on the `3a,b` test of INVERSE or on arbitrary changes of gcd. ∎

## 5. Releasing even the incoming three

We keep the same residual hypotheses and p in `1,121,361 mod 840`, in particular `p≡1 (5)`. Consider **every** direct `x=Q T`, `0<k=4x−p<p`. Thus

    5k=1+nQ,     20T=6m+n,     n≡14 mod 20,     14≤n<6m.                (5)

There is no requirement `3|x` as in [INVERSE §§4–6](INVERSE.md), pin `3616e78e8`. In particular a payment here need not receive a debt three at all. For Type II we need `x=F A B, A+B=h k`, with all entries positive, using either orientation of (1). We record two consequences.

**Composite bound.** Write `D_Q=max{d|Q : d≤√Q}`. Then

    T ≥ max(k/(2√(5Q)), k/(10D_Q)).                                   (6)

Indeed assume `A≥B` and distribute the factors of Q arbitrarily, `Q=R S P` with `A=R u, B=S w, F=P f`, so `T=fuw`. We have `u≥kh/(2R)` and `R|5B−h`. Equality `5B=h` would imply `A=nQB` and `5p+1=nQ(20F B²−1)`, impossible since `n≡4 mod 5`. If `h≥R`, then `T≥k/2`. Otherwise `B≥R/5`, so `T≥k/(10S)` as well as `T≥k/(2R)`. Now `min(R,5S)≤√(5Q)` and `min(R,S)≤D_Q`. In particular (6) also reads as a lower bound for m via `6m=20T−n`.

**Prime edge.** Suppose Q is prime, `Q≥47`. Then

    3m ≥ 44Q+169.                                                     (7)

At equality the Type II payment is possible and necessarily has `n=14`, `3∤x`. We give an example below. This is different from the stronger threshold with `3|x` in INVERSE (9). The reduction to i below is theirs; the smaller n needs the additional parity, prime and residue screens.

If `Q|F`, then `T≥AB≥k−1`. This suffices strictly when `n≥34`, by (5). For `n=14` we have `T≡4 mod 6`; `T=k−1` would give `6m=56Q−30`, impossible modulo 3. Therefore `T≥2(k−2)`: either `AB≥2(k−2)` (use `A+B≥2k` or `min(A,B)≥2`), or `AB=k−1` and the multiplier is at least two. This too gives (7) strictly.

Otherwise take `A=Q u` by symmetry and put

    i=(5B−h)/Q,       5u=nh−i,          6m=4F u(iQ+h)−n.               (8)

Here i is integral, and nonzero by the same forbidden divisor. If `i<0`, then `h≥Q+5B` and `u>nQ/5`, enough for `n≥34`. At `n=14` and `B≥2` use `T≥2u`; at `B=1` use `u=14+|i|k`. If `|i|=1`, u is odd and T even, so again `T≥2u`; otherwise `u≥2k`. All are strict.

For `i>0`, `ui≥4(n−4)/5`: by concavity of `i(nh−i)/5` one need only test `nh−5` and the lower endpoints `4,3,2,1` for `h=1,2,3,≥4`, since `i≡−h mod 5`. This proves (7) strictly at `n≥34` by (8), and at `n=14` the same conclusion follows if `Fui≥24` since `Q≥47`.

It remains to consider `n=14, Fui<24`. From (8) and odd Q we have `B≡u+h mod 2`. Thus **for even h** we have `Fu` even, since `T=FuB` is even. For `i≥5` concavity gives `ui≥14h−5` on `5≤i≤14h−5`, so `h≤2`. The only admissible triples `(h,i,u)` with `ui<24` here are `(2,23,1)` and `(1,9,1)`. The former forces `F=1`, contradicting parity of Fu. In the latter case `F=1` would give `6m=36Q−10`, impossible modulo 3; `F=2` gives `m=12Q−1` and `5p=(12Q+1)(6Q−1)`, impossible at a prime p. For `i=1,2,3,4` we must have `h=5−i` (the next admissible h already gives `ui≥25`). Directly from (8) the four respective u are `11,8,5,2`. The cases are:

* `i=1` gives `F=2` and equality in (7).
* `i=2` gives `F=1`, `3m=32Q+41`, `5p=64Q²+82Q−1`. Substitution `Q=1+5t` gives `p≡4 (5)`.
* `i=3` is impossible by parity of Fu.
* `i=4` gives `F=1` or 2. The former gives `3m=16Q−3`, impossible modulo 3. The latter gives `3m=32Q+1`, `5p=64Q²+2Q−1`, hence `p≡3 (5)`.

Conversely at equality take `F=2, A=11Q, B=(Q+4)/5, h=4`, giving `x=22Q B`, `k=(14Q+1)/5`, `(A+B)/k=4`. As `T≡4 mod 6`, there is no 3 in the credit. A finite equality example: `Q=30871, m=452831, p=16775214961≡1 mod 840` (check the three primes by trial division through their square roots). No minimality or inactivity claim. The lower range matters: at `p=2521,Q=11,m=191`, `T=58, k=31, x=638`, the choice `F=11, A=2, B=29` pays, also without a 3. ∎

## 6. Balanced inverse splits: changing to Type I

The Type I edge in [INVERSE §§5–6](INVERSE.md) shows why the other type cannot be omitted. Here is a different regime. Fix a signed integer L with `20|L, |L|≥1000`. Let Q run in `(X,2X]` with

    m=Q+L,      5p+1=6Qm,

and the residual hypotheses of §5 including Q prime. Among these Q, **at most `X^(2/3+o(1))`** admit *any* Type I payment at *any* x divisible by Q with `0<k=4x−p≤2p`. The same bound with m in place of Q holds if m is also prime, by exchanging them and negating L. Constants may depend on L. Absolute counts only. There are no Type II payments at such x for large X, by §5: (5) now has `n<12m` but the proof did not use the former upper bound.

This slightly longer range includes every least denominator x. Indeed at least one of the three denominators is a multiple of the prime p, so `4/p≤2/x+1/p` and `x≤2p/3`. For an x in the stated range, `x<p` and `(k,px)=1`. By the reduced two-unit split (e.g. [z132 ISLAND §2](../z132/ISLAND.md)), every integral completion needs `x=F A B` with `k|A+B` (II) or `k|pA+B` (I): divide the two remaining denominators by their gcd, obtaining coprime factors whose product divides px and whose sum is a multiple of k, then allocate p to one or neither. Thus we lose no solution at x by counting lifts of debt one. No assertion about a **larger** denominator beyond the stated bound.

### 6.1. Three cases and the size budget

Use (5) with `n<12m`. In type I, `k|p A+B` gives `k|4F A²+1` by multiplication by `4FA` and `p≡4x mod k`. As in INVERSE §5 there are positive integers i,w such that

    4T²=w(ik+c),    c=−1, n, or −n².                                  (9)

Specifically:

* `Q|B`: take `w=F(B/Q)²`, `ik=4F A²+1`, `c=−1`, `i≡3 (4)`.
* `Q|F`: take `w=(F/Q)B²`, `ik=4(F/Q)A²−n`, `c=n`, `i≡2 (4)`. Indeed multiplying `4F A²+1` by n gives the divisibility since `nQ≡−1 mod k`. The difference is greater than `−k` and nonzero mod 4, so i is positive.
* `Q|A`: take `w=F B²`, `ik=4F(A/Q)²+n²`, `c=−n²`, `4|i`, now by multiplying by `n²`.

At least one case holds. All quantities have polynomial size in X. Unless `c=−n²` and `i k<2 n²`, one has `ik+c≫ik`, so `niw≪X` by `T≪X`, `k≫nX`. We will count by fixing **any two** of n,i,w. The product of the two smallest is `≪X^(2/3)`. There are `O(X^(2/3) log X)` pairs to consider. The cancellation range is treated separately below.

### 6.2. Two divisor counts

Let `C=n²+6Ln−6`; then `20nT=30k+C`. For fixed n,i, (9) gives

    ik+c | (iC−30c)².

Indeed multiply by `100n²i²`. The right side does not vanish: `C|30c` would imply `|C|≤1080` since `(C,n)|6`. In fact `|C|>1080` since `n≥14`, `n+6L≡14 mod 20` and one of `n,|n+6L|` is at least `3|L|`. Hence only `X^o(1)` values of k, so of Q, are possible.

For fixed n,w, (9) instead gives

    k | C²−100n²wc.

This integer is nonzero for negative c; for `c=n` equality to zero would require `n|C`, impossible. The same count follows.

### 6.3. The conic for fixed i,w

Write `s=iw`. Multiplying (9) by 100 gives

    (6Q+6L+n)²=20s(nQ+1)+100wc.

Completing the square in Q, put `z=18Q+3(6L+n)−5sn`. Then

    z²=5s(5s−6)n²−180sL n+180s+900wc = a n²+b n+e,                    (10)

where c has been replaced by the appropriate polynomial in n. In each case `a≠0` and `b²−4ae≠0`:

* At `c=−1`, vanishing discriminant would give `9iL²=(5s−6)(i−5)`, so `i|30`. Since `i≡3 (4)` and `i>5`, only 15 remains. But `135L²=10(75w−6)` is impossible modulo 25.
* At `c=n`, vanishing would require `9(5−iL)²=i²(5s−6)`, impossible modulo 2.
* At `c=−n²`, `a=5w[i(5iw−6)−180]`. The bracket is `4 mod 8` as `4|i`; in particular it is neither zero nor `9iL²` as vanishing discriminant would require.

Thus (10) has at most `X^o(1)` solutions of the permitted sizes. For clarity, write

    (2a n+b)²−a(2z)²=b²−4ae≠0.

For square a factor directly. Otherwise use the quadratic field with square root of a and count ideals of norm `|b²−4ae|` in its maximal order, at most the ordinary divisor count by the prime splitting possibilities. For each principal ideal generators differ by units; imaginary quadratic fields have at most six units, and in a real field the ratios of generators with the prescribed signed norm have norm one. A ratio with absolute value greater than one at a chosen embedding has absolute trace at least three, giving uniform multiplicative spacing. Both embeddings are polynomially bounded above, hence also below by inverse powers of X from the norm, giving at most `O(log X)` generators per ideal. Finally n,z recover Q. This finishes the `niw≪X` range.

### 6.4. Cancellation

In the remaining case `c=−n²`, `0<ik−n²<n²`, so `i<10n/Q≪1`, `n≫X`. Put `r=iQ−5n`. Thus

    ik−n²=(n r+i)/5.

The integer r is nonnegative for X large since i is bounded. It cannot be zero: `4|i`, whereas `n≡2 mod 4`. Hence `rw≪X`, and we need only fix the smaller along with i. For fixed w use §6.3. For fixed r substitute `n=(iQ−r)/5` into (9). The divisor `25(ik−n²)=irQ+5i−r²` divides `(100T)²`, where `100T=(30+i)Q+30L−r`. Therefore it divides the square of

    30r(r+iL)−5i(30+i).

This is nonzero: `n<12m` gives `i≤121` eventually, and if `r(r+iL)>0` then it is at least `1+i|L|`. The divisor bound finishes with `X^(1/2+o(1))` possibilities in this range. ∎

## 7. Both orientations can be sterile simultaneously

Assume quantitative Schinzel H in the following form: for a fixed admissible list of t pairwise nonproportional irreducible positive-leading-coefficient integral polynomials of positive degree, there are `≫X/(log X)^t` simultaneous prime arguments in `(X,2X]` for all large X, with a list-dependent constant. Qualitative infinitude alone does not suffice for this argument.

Fix any positive integer N and price cutoff `J≥5` integral. There are, subject to this hypothesis, infinitely many primes `p≡1 mod lcm(N,840)` with all of these properties:

1. `5p+1=6Qm`, with Q,m distinct primes `11 mod 20` tending to infinity, differing by a **fixed** L. Only `5p+1` is active among primitive shifts through price J. There is no [z113 TRYHARD NF1](../z113/TRYHARD.md) payment at these small prices or at any price with a negative label of `5p+1` as NF1 divisor.
2. At every `x` with `0<4x−p≤2p` and `(x,Qm)>1` there is **no** ES completion of either type. In particular neither orientation of INVERSE (2), even allowing all A,B in its (3), is a paid receiver. Nor can one move x within this range and retain even one of Q,m. Every least denominator of every ES solution is coprime to Qm.
3. There is a separate ★ hit.

No old unrestricted minimum is needed here. In particular the balanced regime is outside `9·10000 Q⁵≤p` used for ISLAND in INVERSE §1. Section 8 will supply both minima separately. We do not exclude x coprime to Qm receiving the previous debt.

**Construction.** We adapt [INVERSE §2](INVERSE.md)'s inactivity and label screens to two growing primes. Take all primitive pairs `(a,b)` of positive integers with `ab≤J`, except `(5,1)`, in a set S. For an integer L to be fixed, take as polynomials in Q the list

    Q,   m=Q+L,   p=(6Qm−1)/5,   (p+Q)/4,   (p+m)/4,
    (ap+b)/(a+b)    ((a,b)∈S).                                      (11)

They will be integral after restriction to a progression. Choose a cutoff H greater than their total degree, all primes dividing N, `20J` and 100. At all odd primes through H prescribe `Q=m=1` to sufficiently high precision, and at 2 prescribe `Q=3, m=1/3` to sufficiently high precision. In all cases p is 1 locally; both normalized quarters are units (at 2 they are 1 and `1/3`). Every normalized shift is a unit. Retain enough precision beyond each denominator to preserve these properties, the required p class, `p≡1` at every modulus through `4J`, the coefficients' integrality after restriction and `Q,m≡11 mod 20`. These are simultaneous conditions on Q and `L=m−Q` by CRT.

Additionally choose a fixed integer `R>J` and a prime `f≡−1 mod 4R` larger than H and `100R(J+1)`. At f prescribe `Q=1, m=(1−5R)/6` so `p=−R`. All entries of (11) are units there by size and `aR>b`. This plants ★: `u=R,B=(p+R)/f,t=(f+1)/(4R)` give `p=4uBt−u−B`.

Choose L positive in the prescribed classes, `20|L`, sufficiently large in terms of J, in particular `L≥1000`. Then restrict Q to the indicated progression. All remaining primes exceed the total degree and divide no leading coefficient (apart from progression factors the numerator primes are ≤`6J`), proving admissibility. The polynomials are pairwise nonproportional by their coefficients and the distinct ratios `b/a`. For the shifts and p (include `(1,0)`) the discriminants before rational rescaling are

    (6aL)²−24a(5b−a),

between successive squares for L large since `5b≠a`. For the two quarters they are `(6L±5)²+24`, likewise nonsquare. Irreducibility is unchanged by the invertible rational affine substitution. Thus the hypothesis supplies the simultaneous prime values. A dyadic interval of the progression parameter gives `Q≍X` up to fixed constants. Delete the `X^(2/3+o(1))` exceptions of §6 in both orientations; this proves item 2 and leaves the asserted infinite supply.

To check item 1, each shift in S factors as `a+b` times its large prime, all of positive Legendre sign at p since `a+b≤2J`, p has the prescribed small digits and `χ_p(ap+b)=χ_p(b)=1`. In contrast `χ_p(Q)=χ_p(m)=−1` by reciprocity. An NF1 payment at price ≤J needs a divisor `q≡−1 mod 4ab` since `p≡1` there. Nonprimitive pairs reduce to primitive by cancelling the common factor, prime to q. At the primitive pairs such a q is negative by the sign calculation of [FORCE §1](../z132/FORCE.md); at `5p+1` it is impossible modulo 5. At any price the negative labels of `5p+1` are `Q,m` times `1,2,3,6`; modulo 4 only Q and m can serve as NF1 divisors. For Q we need `X₀≡5Y₀ mod Q` with `X₀Y₀` dividing `(Q+1)/4` (II) or `(p+Q)/4` (I). In II, equality over the integers is impossible modulo 5; a nonzero difference requires `5Y₀>X₀` and `Y₀>Q/5`, hence `X₀=1`, `5Y₀=Q+1`, also impossible. In I, by the quarter-prime condition the possible ratios modulo Q are `1,−1/20,−20`, all different from 5 for large Q. The argument at m is identical. ∎

The exclusion in item 2 uses whole prime factors of a **specific inverse shift**, not all negative primes at p, not other slots, and not arbitrary paid triples. It is not a statement about every individual Q in the progression: §6 explicitly discards a power-size exceptional set before the conditional supply is used.

## 8. Two actual minima, and all Type II slots

In §7 we can impose both further conclusions below. These are **joint** with §7. We count additional exceptions in §6's setting with X sufficiently large for the same fixed signed L, then again apply the same quantitative Schinzel H lower bound after imposing the progression. We also take both Q and m prime, to allow reversal.

### 8.1. Both inverse-five minimum debts are three

Take `n=54`, `k=(54Q+1)/5`, `T=6(m+9)/20`, so `x=Q T`, `T=(.3+o(1))Q`, `3∥T`. The full-credit Type II lift in [INVERSE (2)](INVERSE.md) uses `G=T/6, d=6Q, v=1, h=5, y=3`. It is unpaid since `3∤G`. Section 7 excluded payments at x. It remains to exclude **every** debt two at this k, regardless of type or credit. Write `x=FAB`, root `2A`, gcd A, so B is odd.

In Type II we would have `4A+B=h k` by (1). If `Q|F`, then `4A+B≤4T+1<k`. If `Q|A`, put `A=Q u`, `5B=h+iQ`, `20u=54h−i`. A negative i gives `u>54Q/20>T`; zero would make `10|h` and B even. For positive i, i is even, so `T≥uB≥2Q/5`, impossible. Finally if `Q|B`, put `B=Q u`, `20A=h+iQ`, `5u=54h−i`. A negative i is again too large in magnitude to allow `u≤T`; zero forces `B=216Q A` although `9∤T`. At positive i, `iu≥40` by (8)'s concavity, implying `T≥uA≥2Q`.

In Type I the same calculation as (9), now from `k|16F A²+1`, gives `16T²=w(ik+c)`, with positive i,w and the same three offsets. As n is fixed and k grows, `iw≪X`; fix the smaller. In §6.2 the two divisibilities now have right sides `4(iC−30c)²` and `4C²−100n²wc`. The only new nonvanishing check, at `c=n` in the latter, follows from `n∤2C` since `n=54` and `(n,C)|6`. Thus at most `X^(1/2+o(1))` Q need discarding, also after interchanging Q and m.

This proves unrestricted minimality at both levels, **not** isolation in a graph of rational denominators. In particular the incoming debt in the two orientations really is three even though neither level permits an integral receiver.

### 8.2. No Type II denominator contains Q or m

After §7 the only way a Type II solution can retain Q in any denominator is via the quotient h. Indeed at its least denominator x we have `x=F A B`, `A+B=h k`, with coprime A,B, and the p-slots are `pFAh,pFBh` by the exact split. Take `A≤B`; we already have `Q∤x`. If `h=Qt`, then `B=ktQ−A≥ktQ/2`, giving `FAkt≪X`. The equation is

    6Q²+(6L−20F A k t)Q + 20F A²+5k−1=0.                            (12)

We count by fixing the three smallest of F,A,k,t; their product is `≪X^(3/4)`, giving `X^(3/4+o(1))` choices. The remaining variable and Q have `X^o(1)` possibilities in all cases:

* Leaving t out, Q divides the nonzero constant `20F A²+5k−1` and then t is fixed.
* Leaving k out, `4F A t Q−1` divides `5p+20F A²` by (12), so divides `6+6L(4F A t)+(20F A²−1)(4F A t)²`, nonzero modulo four. This fixes Q up to divisor factors and then k.
* Leaving F out, `ktQ−A=B` divides `5p+5k`, hence divides `6A²+6L A kt+(5k−1)(kt)²`. If this vanished, `A/(kt)` in lowest terms would be a root of `6z²+6Lz+5k−1=0`. Coprimality follows from `(A,B)=1`, so `kt|6`, forcing `k=3`. But `3z²+3Lz+7` has nonsquare discriminant `9L²−84` for these L. Thus again use the divisor bound; F follows from x.
* Leaving A out, complete the square in (12):

      (6Q+3L−10Fkt A)² = 20F(5Fk²t²−6) A² − 60Fkt L A + 9L²−6(5k−1).

  The leading coefficient is positive and the discriminant is `80F[54L²+6(5Fk²t²−6)(5k−1)]>0`. Apply the elementary conic count of §6.3.

This proves the exclusion for Q after the indicated deletion, and likewise for m. The proved claim here does not concern a nonleast Type I denominator.

## 9. Extending the other type past linear height

Fix `0<ε<1/6`. On the **same traps**, after deleting a further `O_ε(X^(1−3ε+o(1)))` exceptions per dyad, no denominator of **either** type up to `p^(7/6−ε)` contains Q or m. We give the additional count and the exact remaining large-slot test. Unlike a count over an ambient distribution of primes, this is a deletion on the polynomial family of §7 itself. It still requires that section's quantitative H supply.

Sections 6–7 already treat `0<k≤2p`. By symmetry it suffices to treat a denominator x divisible by Q with `2p<k=4x−p`, `x≤p^(7/6−ε)`. It cannot contain p since `pQ≫p^(3/2)`. Thus `(k,px)=1`, and the same two-unit test of §6 applies. We need only handle I: in II one would have `k≤A+B≤AB+1≤x+1` in the notation of §5, impossible here. Put `Y=X^(1/3−2ε)` for the remainder of this section. We have `X≪n≪XY`, `T≍n` in (5) with no former upper bound on n. Section 6.1 and (9) are unchanged; in particular `n<k`. Outside cancellation we have `iw≪n/X≪Y`. Fixing both i,w costs `X^o(1)` solutions per pair by §6.3, hence at most `Y X^o(1)` overall.

In cancellation we have `i≪n/X≪Y`. As in §6.4, `r=iQ−5n>0` (now use `i≪n/X`), `r≡2 mod 4`, `rw≪n≪XY`. There are `O(Y√(XY))=O(X^(1−3ε))` choices for i and the smaller of r,w. For fixed i,w again use §6.3; for fixed i,r the only possible obstruction to the §6.4 divisor count is

    6r(r+iL)=i(30+i).                                                (13)

**Unit check.** The letters D and s (discriminant parameter and exponent), and a,b in the unit calculation, are local to this paragraph; they are unrelated to the earlier credit and conic variables or the split in (14). Put `D=9L²+6`, positive nonsquare, `z=6r+3Li`. Then (13) yields

    z²=D i²+180i,    U=D i+90,    U²−D z²=90².

The norm-one unit `e=3L²+1+|L|√D` allows an integer s such that

    90/√e ≤ (U+z√D)e^s = U′+z′√D < 90√e.

Both coefficients are integers, including for negative s, and the conjugate satisfies the corresponding bounds. Thus `90≤U′≤90√e<270|L|`. But `U′≡(−1)^s 90 mod D`, since multiplication by e or its inverse acts on the constant coefficient modulo D by `3L²+1` and `90(3L²+2)=30D`. For `|L|≥1000` this forces `U′=90`, s even and `z′=0`. Write `e^(−s/2)=a+b√D`; here `L|b`. Squaring gives `U=90(1+2D b²)`, so `i=180b²` is divisible by 16. This contradicts (13), whose left side has 2-adic valuation three. The resultant therefore never vanishes. All divisor and conic arguments above still involve numbers of polynomial size in X. This proves the claimed count. ∎

**Remaining slot.** On the survivors the following is an exact test for *some* solution with Q in any denominator. In positive integers c,q and a nonzero signed integer s, set

    a=5c+sQ>0,     b=Q(cq−s)≥a,     4ab | p(5+qQ)+1.                  (14)

Indeed, put `F=(p(5+qQ)+1)/(4ab)`; since `a+b=c(5+qQ)`, the denominators are `F a c,F b c,p F a b`. Conversely take an existing solution retaining Q, necessarily Type I by §8. With the least denominator `x₀=F a c`, the reduced split of §6 has `(a,c)=1`, `h=(p a+c)/(4x₀−p)` and denominators `x₀,F c h,p F a h`; put `b=h`. Then `b≥a`, `Q∤x₀` so `Q|b`. We get `a≡5c mod Q` and `c|a+b` since `p∤c`. Thus `a,b` are as in (14) with integral q; q is positive since `Q>5` and `(a+b)/c=(4F a²+1)/(4x₀−p)≡3 mod 4`. If `s=0`, coprimality gives `c=1,a=5`, forcing `4x₀−p=20F−p≡4 (5)` to divide `5p+1`, impossible. Finally `F b c>p^(7/6−ε)`, and `p F a b>F b c` since `c≤x₀<p`. Subtracting `1/x₀` shows `4x₀−p≪p^(5/6+ε)`. This last divisibility (14) is not controlled here. In particular there is **no claim** that large Type I slots cannot reuse the prime.
