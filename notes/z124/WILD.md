# WILD — transferring a mixed opposite pair through a square

## §0

Result: Mixed additive/inverse opposite pairs at k correspond to marked edges between additive labels k,c and to mixed contacts at a square label q with Jacobi sign `(p/q)=−1`.

Label: PROVED (elementary, §§1–3); example §3 EVIDENCE (direct arithmetic).

Scope: §§2–3 restate pivot-1/pivot-3 failure at k and c on the divisors carried by mixed records. No coverage beyond those pivots, supply theorem, ES or eventual ES claim. Priority unchecked.

Review: Cross-lab [Opus](../../data/z124/xreview/REVIEW_WILD_OPUS.md), audit `bfae2e96a` of `d77e9eb25`, ACCEPT-WITH-FIXES. Hand check of §§1–3; independent replay of 7,614 records at primes `p≡1 (4)` below 1200 with `k<3p`, odd squares through `79²` with the analogous cutoff, and the example. No priority or upstream proof audit. Fixes 1–4 applied: removed the false coprimality assertion, justified the splits prime by prime, identified the redundant example and pivot scope, and clarified (4)–(7).

Triage: NULL

STATUS delta: none

I use the three faces of [ESCAPE](../z121/ESCAPE.md) §2, not a putative supply of one-turn paths. The motivation was to cross between two *different* rows of the two-run cuts: a release on the static and additive rows gives the K4 legs of [MINWIND](../z115/MINWIND.md) §§1–2. In fact at label `k=4wt−1`, `t|(k+1)/4`, `x|(p+k)/4`, `x+t=vk` give `p=(4uv−1)k−4ut` with `u=(p+k)/(4x)`. Instead cross the **additive and inverse** rows. The square below is forced by the transport, not a place to assume ES at a square. No minimum (global, symmetric or at a fixed midpoint) enters.

| Screen | Where used |
|---|---|
| F1 odd squares | The square row has *only* Jacobi-positive divisors, as does the static row, so the extra p is essential in (4). A square p cannot give this mixed incidence at a coprime label. |
| F2 numerator 8 | The factors 4 in (1)–(5) are for 4/p. Neither 8/241 nor 8/131 follows. |
| F3 composite | The identities alone do not claim positivity at 4545. We allow either type, not a descent to II at composites. |
| F4 restricted | No ★, fixed multiplier, or fixed gcd. In particular no need for a symmetric one-turn or an unbased turn of a specified type. No assertion that even one edge succeeds at 3361. |

## 1. Three projections of one incidence

Take a prime `p≡1 (4)` and positive labels `j≡3 (4)`. Write

    X_j=(p+j)/4,  Y_j=(pj+1)/4,  S_j=(j+1)/4,  Z_j=(p²+j)/4.

Opposite divisors of **one** of `pX_j, Y_j, pS_j` modulo j pay ES: use the first denominator `X_j, pY_j, pS_j` respectively and split the remainder `j/N` at the indicated inventory N. For divisors u,v with `u+v=hj` the two new denominators are `hN/u,hN/v`. This sufficient direction needs no coprimality. Opposite divisors of X and Y on **different** inventories do not come with this argument.

Start with any record

    x|X_k,  y|Y_k,  x+y=kt,  a=X_k/x,  b=Y_k/y.                    (1)

All variables in this note are positive integers unless specified. Define

    c=4bt−p,   q=4at−1,   H=(kc−1)/4,   d=(qc−p)/(4t).

The full table of actual factorizations is

    X_k=a x,    Y_k=b y,    p t + y = q x,
    X_c=b t,    Y_c=d x,    p x + t = c y,                         (2)
    S_q=a t,    Z_q=d y,    b + d = c a.

Indeed `q x=(p+k)t−x`, `c y=(pk+1)t−py`, proving the first two sums and positivity of c. Expansion gives `d=4abt−ap−b=ca−b`. The sums give `4dx=pc+1` and `4dy=p²+q`. In particular `d>0` and `p∤q` since `p∤y`.

* **Edge projection.** Join k to c (loops allowed) iff

      H | X_k X_c.                                                  (3)

  Its records from k are *exactly* the splits `H=x b`, `x|X_k`, `b|X_c`. Indeed `H=xb` by `kc−1=4b(kt−y)`. Conversely `k X_c=Y_k+H` gives `b|Y_k`; put `y=Y_k/b,t=X_c/b` to recover `x+y=kt`. Thus the records at the reverse end are obtained by `k,c,x,y,t,a,b,d ↦ c,k,b,d,a,t,x,y`. This involution fixes q, since `S_q=X_k X_c/H`. In particular the labels satisfy

      qkc = p² + p(k+c) + q + 1.

  The edge set is finite: `c=(pk+p²+1+q)/(qk−p)` with positive denominator. For `k>p`, `q≥3` bounds c by `O(p)`; if `k≤p`, `qk≥2p` gives `O(p²)` directly and otherwise `q<2p` gives the same bound. Exchange k,c.
* **Square projection.** Equivalently take a positive label `q≡3 (4)` prime to p, and

      t|S_q,    y|Z_q,    p t + y ≡ 0 mod q.                       (4)

  These are in bijection with (1), with no cofactor search after (4). Put `x=(pt+y)/q, a=S_q/t, d=Z_q/y`. Then `k=4ax−p=(x+y)/t` and `c=(p+4td)/q=(px+t)/y`; the latter is integral since `4td y≡p²t≡−p y (q)` and y is a unit. Also `c≡−p (4t)` because `q≡−1 (4t)`, so `b=(p+c)/(4t)` is integral. Now `4by=pk+1` follows by the two sums. Reversing the edge **simultaneously complements** the two divisors `t,y` in (4).

The q’s in (4) all have `(p/q)=−1` (Jacobi symbol). For every odd prime `l|S_q Z_q`, `−q` is a unit square modulo l, so `(l/q)=1` by reciprocity. A factor 2 requires `q≡7 (8)` and also gives +1. Apply this to (4). Thus `(p/q)=−1` is necessary, not sufficient, for (4): for example at `p=5,q=43`, the possible `−pt` are 38 and 31 mod 43, while `Z_q=17` has only divisors 1 and 17.

## 2. Pivot failure on the edge splits

Suppose ES fails at p. At **every** edge (3), simultaneously,

    H ∤ X_k²,    H ∤ X_c²,    H ∤ Y_k²,    H ∤ Y_c².               (5)

Consequently no loop and no prime-power H can occur. More sharply set

    r=H/gcd(H,X_k),     s=H/gcd(H,X_c),     L=H/(rs).

Here `L` is integral by (3), but r and s need not be coprime under (3) alone: at `p=5,k=3,c=11` one gets `H=8,r=4,s=2`. All splits from k are

    x=s e,    b=r L/e,     e|L.                                    (6)

Indeed at each prime write `h,α,β` for its valuations in `H,X_k,X_c`. Then `h≤α+β`, so `ord(r)+ord(s)=max(0,h−α)+max(0,h−β)≤h`. The allowed exponents in x for `xb=H, x|X_k, b|X_c` run from `max(0,h−β)=ord(s)` through `min(α,h)=ord(sL)`. This proves integrality of L and (6) without any coprimality between r and s.

Also `gcd(H,X_c)=gcd(H,Y_k)` by `k X_c=Y_k+H`, since `gcd(k,H)=1`; likewise at c. Hence `H∤Y_k² ⇔ H∤X_c²` and `H∤Y_c² ⇔ H∤X_k²`: the four conditions (5) are two.

For *every* such split the entire following exclusion holds modulo k, where `D(N)` denotes the set of residues of positive divisors of N:

    x ∉ D(Y_k),    y ∉ D(pX_k),    b ∉ D(X_k),    p b ∉ D(X_k).     (7)

The first two follow by `x+y≡0`. For the last two, `4xb=kc−1` and `4ax=p+k` give `p b≡−a` (also by direct expansion). Thus either match gives opposite divisors of `pX_k`. This excludes the translated divisor set `r D(L)` from `D(X_k)`. In particular taking `e=L` gives `r∤X_k` and taking `e=1` gives `s∤Y_k`. The first says `H∤X_k²` since `max(0,h−α)≤α` iff `h≤2α`; the second similarly says `H∤Y_k²` by the gcd identity. This proves (5). Equivalently there must be distinct primes l,m of H with

    ord_l(H)>2 ord_l(X_k),     ord_m(H)>2 ord_m(X_c).

The two primes must differ: `h>2α` and `h>2β` at one prime would contradict `h≤α+β`. At each a strict majority of its copies in H is assigned to the *other* endpoint in **every** allocation. All exits in (5) and (7) are opposite-divisor tests at the original pivots `pX` or `Y` at k or c.

## 3. Product form of the same pivot restriction

For each k take the records reconstructed from (4) over **all** q landing there. Mark a directed step of multiplier y and cost x for each. The following holds under the same failure hypothesis. Take two lists of those steps with repetitions, of lengths of opposite parity, and write `x₊,y₊` and `x₋,y₋` for their respective products (empty products 1). Then

    x₊ | X_k,    x₋ | X_k    ⇒    y₊ ≢ y₋ mod k.                   (8)

Indeed `xᵢ≡−yᵢ (k)` makes `y₊≡y₋ (k)` exactly equivalent to `x₊≡−x₋ (k)` for lists of opposite parity. Thus (8) is just pivot-1 failure restricted to these products. It uses neither `yᵢ|Y_k` nor the square labels q. The rule with x,y and X,Y exchanged similarly restricts pivot 3.

**Example; direct arithmetic, not a census.** At `p=944329≡169 (840)`, `k=47`, `X_k=236094`, `Y_k=11095866`, take the following three square tests. The last columns give the induced records and the edge inventory.

|q|t|y|x|c|H|
|---:|---:|---:|---:|---:|---:|
|2932535|177|8262|57|6515|76551|
|34655|4|79|109|1302935|15309486|
|345144575|13888|652698|38|55|646|

These satisfy (4) by substitution, with `S_q/t=4142,2166,6213` and `Z_q/y=26983787,2822016756,341698`. None has H dividing either square at k (remainders of `X_k²,Y_k²` respectively `(72390,4029),(13847796,14185854),(38,476)`), and none has `x|Y_k` or `y|X_k`. The product calculation `8262·79=652698`, `57·109=6213` illustrates (8) but is redundant: **every row already violates (7)**. The three y’s agree modulo 47 with `327p,361,6213` respectively, all divisors of `pX_k`. In particular `6213` is the third row’s own cofactor `a₃=X_k/38`, so row 3 alone gives `38+6213=133·47` and denominators `236094,4772638766,780326438241`. This is one of the no-PC primes of [SUMPROD_EXPAND](../z84/SUMPROD_EXPAND.md) §5.

**Gap (Assessment).** I cannot force even a mixed edge with `H|X_k²` at a prescribed prime. Forcing a triangle `y₁y₂=y₃` with `x₁x₂|X_k` would already force the pivot-1 hit `x₁x₂+x₃≡0 (k)`; no easier independent supply has emerged. The parametrisation and sign in §1 do not overcome the tied-modulus obstruction.
