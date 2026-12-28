# WILD — transferring a mixed opposite pair through a square

## §0

Result: Mixed opposite pairs between the additive and inverse inventories at k run through *two* additive labels k,c and one square label q. Failure of ES forces every edge inventory to escape both endpoint squares, and forces a simultaneous parity separation on products of the transported divisors, even across different q’s.  
Label: PROVED (elementary, §§1–3); example §3 EVIDENCE (direct arithmetic).  
Scope: A necessary condition at one prescribed prime and a multi-edge sufficient test; no supply of the requisite dependence, and no ES or eventual ES claim.  
Review: none  
Triage: NULL (new joint test, forcing open)  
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
* **Square projection.** Equivalently take a label q prime to p, and

      t|S_q,    y|Z_q,    p t + y ≡ 0 mod q.                       (4)

  These are in bijection with (1), with no cofactor search after (4). Put `x=(pt+y)/q, a=S_q/t, d=Z_q/y`. Then `k=4ax−p=(x+y)/t` and `c=(p+4td)/q=(px+t)/y`; the latter is integral since `4td y≡p²t≡−p y (q)` and y is a unit. Also `c≡−p (4t)` because `q≡−1 (4t)`, so `b=(p+c)/(4t)` is integral. Now `4by=pk+1` follows by the two sums. Reversing the edge **simultaneously complements** the two divisors `t,y` in (4).

The q’s in (4) all have `(p/q)=−1` (Jacobi symbol). For every odd prime `l|S_q Z_q`, `−q` is a unit square modulo l, so `(l/q)=1` by reciprocity. A factor 2 requires `q≡7 (8)` and also gives +1. Apply this to (4). This sign is not the prescribed divisor class in (4).

## 2. A joint failure implication: two private blocks and the entire interval

Suppose ES fails at p. At **every** edge (3), simultaneously,

    H ∤ X_k²,    H ∤ X_c²,    H ∤ Y_k²,    H ∤ Y_c².               (5)

Consequently no loop and no prime-power H can occur. More sharply set

    r=H/gcd(H,X_k),     s=H/gcd(H,X_c),     L=H/(rs).

Then `gcd(r,s)=1` by (3), and `L` is integral. All splits from k are

    x=s e,    b=r L/e,     e|L.                                    (6)

Indeed `gcd(H,X_c)=gcd(H,Y_k)` by `k X_c=Y_k+H`, since `gcd(k,H)=1`; likewise at c. Therefore `x|X_k,b|Y_k` for a split `xb=H` mean exactly `x|sL,b|rL`, proving (6).

For *every* such split the entire following exclusion holds modulo k, where `D(N)` denotes the set of residues of positive divisors of N:

    x ∉ D(Y_k),    y ∉ D(pX_k),    b ∉ D(X_k),    p b ∉ D(X_k).     (7)

The first two follow by `x+y≡0`. For the last two, `4xb=kc−1` and `4ax=p+k` give `p b≡−a` (also by direct expansion). Thus either match gives opposite divisors of `pX_k`. This excludes a **translated full divisor interval** `r D(L)` from `D(X_k)`, not merely the one divisor that led to the edge. In particular `r∤X_k` and `s∤Y_k`. The first says `H∤X_k²`, the second `H∤Y_k²`; the exchanged assertions follow immediately. Equivalently there must be distinct primes l,m of H with

    ord_l(H)>2 ord_l(X_k),     ord_m(H)>2 ord_m(X_c).

At each of those primes a strict majority of its copies in H is assigned to the *other* endpoint in **every** allocation. The conclusion was derived for actual mixed incidences, not arbitrary local classes at q. It uses no estimate for how many of them occur.

## 3. Combining different square labels

For each k take the records reconstructed from (4) over **all** q landing there. Mark a directed step of multiplier y and cost x for each. The following holds under the same failure hypothesis. Take two lists of those steps with repetitions, of lengths of opposite parity, and write `x₊,y₊` and `x₋,y₋` for their respective products (empty products 1). Then

    x₊ | X_k,    x₋ | X_k    ⇒    y₊ ≢ y₋ mod k.                   (8)

Indeed equality would give opposite divisors `x₊,x₋` of X by (1). The same rule holds with x,y and X,Y exchanged. Products of the **foreign** coordinates on the right need not fit *any* inventory. Both lists may use any splits of any edges; distinct q are not required. In walk language on the unit classes mod k, steps starting at 1 that stay within the x valuation budgets can never reach a class at both parities (`y` is a unit since `4Y_k≡1`). This charges factors only on one side, independently on each walk. It is not enough just to have a dependence among the y’s with no control of x.

**Example; direct arithmetic, not a census.** At `p=944329≡169 (840)`, `k=47`, `X_k=236094`, `Y_k=11095866`, take the following three square tests. The last columns give the induced records and the edge inventory.

|q|t|y|x|c|H|
|---:|---:|---:|---:|---:|---:|
|2932535|177|8262|57|6515|76551|
|34655|4|79|109|1302935|15309486|
|345144575|13888|652698|38|55|646|

These satisfy (4) by substitution, with `S_q/t=4142,2166,6213` and `Z_q/y=26983787,2822016756,341698`. None has H dividing either square at k (remainders of `X_k²,Y_k²` respectively `(72390,4029),(13847796,14185854),(38,476)`), and none has `x|Y_k` or `y|X_k`. Yet `8262·79=652698`, while `57·109=6213` and `38` divide X. These two X-divisors sum to `133·47`, giving denominators `236094,4772638766,780326438241`. No claim that other single-row tests fail there. This is one of the no-PC primes of [SUMPROD_EXPAND](../z84/SUMPROD_EXPAND.md) §5.

**Missing non-averaged input (Assessment).** One concrete target independent of finding a same-budget opposite pair in advance: on the graph (3), force an edge with no two strict-majority primes as in (5), or a star whose square records have a multiplicative triangle `y₁y₂=y₃` with `x₁x₂|X_k`. The latter need not use the same q twice. I have no lower bound for either configuration at one prescribed prime, or even a supply of mixed edges that would suffice to test for them. The transfer itself cannot treat the local sign at q as supply, and neither an odd winding nor a route to a chosen cell forces (8) to break. This is a geometric-arithmetic bypass attempt only, not a proof of ES.
