# SKEW — paying for the uncredited factor in a moving shift

## §0

Result: At each sufficiently large hard prime p, with least nonresidue ℓ, there is a direct Type II lift at **shift price** `hv≪_ε min(ℓ^(1+θ+ε),p^(θ+ε))`, `θ=1/(4√exp(1))`. Relative to Dirichlet GRH one can use `hv≪ℓ log²(2ℓ)` and require 3 in the credit. More generally one can prescribe an incoming credit divisor `D≤p^(1/3−ε)` with a cost depending on its radical. These are lifts, **not** unrestricted minima or payments. In the inverse-five residual, a Type II payment keeping the exact gcd of the reversed orientation needs at least the price of the first INVERSE example (§4).

Label: §§1,4 PROVED elementary (including reciprocity); §2 PROVED rel. Burgess, Mertens, Brun–Titchmarsh (BT), effective Linnik and CRT; §3 PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; transfer not formalized), its classical smooth prime-character estimate, Mertens, Hensel, the divisor bound and CRT.

Scope: Prescribed p throughout. Positive results on the distribution of an auxiliary prime, not over p. No strict drop or ES conclusion, no effectivity or priority claim.

Review: none.

Triage: NULL (partial lift); §4 BARRIER-SCOPED at most.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The choice of v has negative Jacobi sign at p, not available at a square. The factor `Q≡11 (20)` in §4 would give `(p/Q)=(−5/Q)=−1`, likewise impossible.|
|F2 numerator eight|The CRT pays divisibility by `4hv` and the identities use 4. No guarantee of an extra dyadic digit for a numerator-eight payment. No prediction at 131 or 241.|
|F3 composite controls|Primality is used in the sign and factor tests. No result for 105,4545.|
|F4 restricted primes|No universal payment, in particular none on ★, Type A or a single field at 409,2521,3361. At 2521 the inverse-five factorization is `5p+1=6·11·191`; see §4.|

**Screen.** This bypasses [z132 FORCE](../z132/FORCE.md)'s small-price obstruction for *lift existence* by letting the quotient respond to the uncredited factor and using the **whole** shift as divisor. In contrast with activation alone we solve the moving square congruence including its 2-part and enforce the height cutoff. Under Dickson a constant multiple of ℓ cannot suffice even for this relaxed task (FORCE §§1–3). Not a B2 bypass at debt one: the same choices must then satisfy an extra divisibility, not a local sign. No near-square restriction. No signed reflection, cross-shift pooling or inferred population of payments.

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

Use the residual of [INVERSE §1](INVERSE.md): `5p+1=6Qm`, `Q,m≡11 mod 20`, every prime of Qm equal to 1 modulo 5. Thus no divisor of `5p+1` is 4 modulo 5. The reversed orientation uses `d=6Q`. Consider **any** Type II payment of debt one at a direct level with that exact gcd, allowing every quotient h and uncredited factor v, with no slot-retention condition. Then

    k=(6Q a+1)/5,       a≡9 mod 20,      1≤a<m,
    v=hk−6Q,            v | (m+a)/20.                                (4)

Indeed `6Q|x`, so `5k−1=20x−(5p+1)` is a positive multiple `6Qa`, and `(m+a)/20=x/(6Q)` is integral. Conversely (4) with `v,h>0` gives (1) at `G=(m+a)/(20v)` and debt one. The bound `a<m` is equivalent here to `k<p` since `6Q(m−a)>2`. Its credit contains 3.

Thus `hv≥v≥(24Q+1)/5`, with equality only at `h=1,a=9`: precisely the first divisor test of INVERSE. In particular `m+9≥96Q+4` is necessary, since `(m+a)/20≥(6Qa+1)/5−6Q` and `a≥9`. More generally, if any factor `B|5p+1` divides the new gcd d then `B|h−5v` by `d|hp+v`; at debt one this difference cannot be zero. Otherwise `d=v(5k−1)`, giving `5p+1=(20Gv²−1)(5k−1)` with a forbidden divisor. Thus `max(h,5v)≥B`. If instead `B|v`, then `B|h−5d y²`, and equality to zero forces `y=1` since `(h,y)=1`, then `v=d(5k−1)` and the same contradiction with d in place of v. In particular for `v=ℓ|5p+1` and `h<ℓ`, a whole-shift lift with `d=1` has `5y²≥ℓ+h`. This explains why short-price square roots need not be short enough to pay the old three.

At `2521`, `Q=11,m=191` have `m+9=200<1060=96Q+4`, so even with variable h this exact-gcd form fails. This is not a veto on the `3a,b` test of INVERSE or on arbitrary changes of gcd. ∎
