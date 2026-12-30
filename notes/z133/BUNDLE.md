# BUNDLE — one prime arrival, separate odd subsets in many banks

## §0

Result: At each sufficiently large hard prime, for any prescribed bundle of up to `n/l^25` banks of [KIT](../z132/KIT.md) §1, there is **one** strict whole-debt transfer `x→y` with prime y that can continue separately to **every** destination b of the bundle, with `y→b` realized by an actual odd subset in its bank. The receiving lift minimizes at its level. The two incoming lifts are **exhibited, not required to minimize** (the first does not). No pooling of factors.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character bound, CRT, reciprocity, Mertens, fixed-dimensional lower fundamental lemma, Cauchy–Schwarz, Kneser's theorem for finite abelian groups and the elementary [CHARGE](../z129/CHARGE.md) §3 lock. Bank existence is **hypothesized** as in §1. No effective onset, priority claim or external verification.

Scope: A different incoming population from KIT §§2,7; **not** a bridge on KIT's locked law, a new all-minimum chain or payment. The new ingredient is a dense prime arrival via a small direct level at full credit, paying the moving nonresidue and two root tests by summing compatible progressions. This permits [CUT](../z132/CUT.md) §5's absolute collision bound to work on real arrivals. The launch/arrival construction is independent of every bank. Releasing minimization at the small direct levels is material.

Review: none.

Triage: NULL (partial transfer with weaker incoming requirement).

STATUS delta: none.

## 1. Statement and transfer before averaging

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put

    L=log p,   X=L^1000,   l=log X,   w=log l,   n=⌈exp(w^1.2)⌉,
    V=10⁸ l w,   Y=exp(V).

All estimates are at this p, sufficiently large. At direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. In a lift `G|x, u>0, k|T+4Gu²` (`T=1` or p), write `a=(u,x/G)`; the credit is `Ga` and the debt `u/a`. Minimizing means minimizing over both types, all G and all lifts **at this level**. We use Type II (`T=p`).

Prescribe `≤n/l^25` banks. Each consists of `X<b<2X`, `g∈{1,2}`, odd `1≤P≤X^.1`, and n distinct primes `X^.9<q≤64X` in a set A satisfying

    Pq | b²+4pg,       Pq ≡ −1 mod 4g.                              (1)

There is no uniformity requirement on the parameters between banks and no overlap test. This includes any such list in KIT §1's concentrated case. We will obtain at least `Y/l^16` **different primes** `y∈(Y,2Y]`, each supplying a common first two rows, and separately for each bank a third row:

    direct level               G          u          (credit, debt)
    t                          1          x             (1,x)
    k=(1+d y²)/(2h)            x/d        d y           (x,y)
    K=(p+4H²b²/g)/m            g          Hb/g          (H,b)

Here `d,t` are primes in `(L⁸,2L⁸]`, h is prime in `(L^60,2L^60]`, and

    m=P ∏_{q∈S} q,    S⊆A of odd size,    m≡−1 mod y,    H=(m+1)/4.

Only y must be covered by H, not x. All denominators may be refit. Both decreases are strict: `x>p/4`, `y>Y`, `b<2X`. The count is for distinct y, not a count of distinct payment levels.

Indeed, the first two rows require just

    d | x,       k∈(0,p),   k≡3 mod 4,       t≡3 mod 4,
    t | p+4x²,                 (x,(p+t)/4)=1.                      (2)

For the second row, `p+4xd y² ≡ p(1+d y²) mod k`. For the third, odd subsets preserve the q-class mod `4g`, whose square is one. Thus `g|H` and `y|H`, and (1) gives `m|b²+4pg`. We have `log m=O(nl)=o(L)`. By `4H≡1 mod m`, K is integral, `3 mod 4` and `0<K<p`. Its direct denominator equals `H J` with `mJ=p+(H/g)b²`, hence `(J,b)=1`. This gives the stated credit and debt. The unrestricted CHARGE §3 lock applies: g is squarefree, `b>1`, `Gu²,(p+K)/(4K),b=p^o(1)` and `K=p^{1−o(1)}`, so both inequalities (2) there hold. In fact the last minimizer at K has credit divisible by H by that lemma (for every choice of minimizer).

In contrast the first row is certainly not minimal: reducing x modulo t up to sign gives a positive root at most `t/2`, with debt at most `t/2`. We do not infer minimality in the second row either. The two rows exist **without assuming (1)**; if there are no banks the third assertion is empty.

## 2. A dense set of prime arrivals at full credit

Choose d prime as above in `1 mod 8` with `(p/d)=−1`. Choose t prime as above in `19 mod 24` with `(−p/t)=1`, excluding `d|p+t`. Each pool has `≫ L⁸/l` members even after the `O(1)` exclusions per d. Indeed use character projection on the fixed classes and signs; the twists at p stay nonprincipal. The Dirichlet GRH error on primes in an interval `(M,2M]` for a nonprincipal character mod f is `O(√M log²(2Mf))`; the principal estimate has the same admissible error after the logarithmic integral main term. This suffices at `M=L⁸, log f=O(L)`. We have `d≠t`, and `x_t=(p+t)/4` is coprime to `6dt` since `p≡1 mod 24`.

Fix one of `α=±2√(−p)−p mod t` which is nonzero. Require

    h≡3 mod 4,      2ph≡−1 mod d,       ( (2αh−1)/d | t )=1,       (3)

where the last symbol is the Legendre symbol of the unit-field expression `(2αh−1)d⁻¹ mod t`. Also require `h∤x_t`. For each d,t the h count is `≫ L^60/(d l)`; the upper bound without t's tests is `O(L^60/(d l))`. Indeed (3) uses one reduced class modulo `4d` and `≥(t−3)/2` unit classes mod t. Apply the GRH estimate per class modulo `4dt` (`4dt≪L^16`), deleting at most `O(L)` prime factors of `x_t`. The upper estimate uses just modulus `4d`.

For every such tuple, `(-d/h)=1`: by reciprocity and `d≡1 mod 8`,

    (d/h)=(h/d)=(−1/d)(2/d)(p/d)=−1.

Choose one root `y²≡−1/d mod h` (neither is 1) and one root `y²≡(2αh−1)/d mod t` not equal to 1. They are units. Impose these **fixed** classes on y, and `y≡3 mod 4`. Then k is integral, and `k≡3 mod 4` because `1+d y²≡2 mod 8` and `h≡3 mod 4`. It lies in `(0,p)` since `Y=p^o(1)` and `Y/L^60→∞`. Also `k≡−p mod d`, `k≡α mod t`, proving all of (2) except the gcd.

**Sieve and gcd.** For each tuple take primes `Y<y≤2Y` in this reduced class mod `4ht`. Remove `y≡1 mod r` for every odd prime `r≤L³`. For those r dividing `x_t` remove also

    2ph+1+d y² ≡ 0 mod r,

since `8h x=2ph+1+d y²`. The number of excluded unit classes is at most 3 per r and is 1 at 3. Thus there are

    ≫ Y/(V h t l³)                                                  (4)

survivors by the fixed-dimensional lower fundamental lemma of sieve. In detail the local densities are the excluded counts divided by `r−1`, the product of survival fractions is `≫l^−3` by Mertens, and the dimension-three upper product bound follows by the same theorem with bounded initial factors. The sieving level `L^w` has log ratio `w/3→∞` to the prime cutoff. On each squarefree index j of the sieve, the GRH per-class remainder in the progression modulo `4htj` costs `O(3^{ω(j)}√Y V²)`. Their sum is `O(L^{3w}√Y V²)` by `3^{ω(j)}≤j²`, negligible compared with (4). The unsieved progression main term is `≍Y/(V h t)`.

For each of the `O(L)` primes `r>L³` dividing `x_t`, we have `r∤2dht`. At most two classes mod r are excluded, at total additional cost `O(L(Y/(ht L³)+1))` even counting integers. This is negligible in (4). Thus (2) holds and `(y−1)/2` has no prime divisor through `L³`.

**Distinctness.** Write `R(y)` for the number of these tuples producing y. By the pool sizes

    ∑_y R(y) ≫ Y/(V l⁶),             ∑_y R(y)² ≪ Y.                  (5)

For the latter bound, use integers y and discard the sieve. If two h's coincide the d's must agree by `h|1+d y²` and `d<h`. With distinct h's and/or distinct t's each compatible class costs `O(Y/(∏h ∏t))` over **distinct** primes of each kind, since even two of each have product `o(Y)`. Ignore compatibility in the upper bound. The sum of `1/t` over t is `O(1)` and the sum of `1/h` over d,h using just the first two tests of (3) is `O(1)` by the upper pool bound. Use one or two such sums respectively according as the primes coincide or not. This proves (5). By Cauchy there are at least `Y/l^15` different y for large p, since `V=10⁸ l w`.

## 3. One arrival serves the bundle

Work first with a fixed bank. Reserve one base prime, and `r=⌈10w^1.2⌉` disjoint pairs, all different. Except on `O(Y/2^r+√Y l^C)` primes y in the **entire** dyad, for an absolute C, one of these pairs has product nonsquare mod y. Indeed, expand the product of the r indicators of square signs. Every nonempty product of the pair symbols is nonprincipal by disjointness and reciprocity. The GRH prime error costs `O(√Y (V+r l)²)` after averaging, and the constant term costs `O(Y/2^r)`. This calculation does not condition on any earlier tests.

Make `J=⌊(n−1−2r)/⌈2V⌉⌋` disjoint blocks of `⌈2V⌉` of the remaining primes. Inside each block use all N even-subset products including 1, `N=2^(⌈2V⌉−1)>Y`. Distinct products differ by a nonzero integer of log absolute value `O(Vl)`, hence agree modulo only `O(l)` primes y in this dyad. Summing ordered collisions including diagonals over y therefore costs `O(YN+l N²)=O(l N²)` per block. Fewer than `8Y/J` residues costs more than `J N²/(8Y)` collisions. Thus all but `O(Yl/J)` primes y have at least half the blocks with `≥8Y/J` residues: sum bad incidences over J blocks and divide by `J/2`.

Fix a remaining y from §2. In `(ℤ/y)^×` multiply one residue from each good block. If the stabilizer has index bigger than 2 this index exceeds `L³` by the sieve (and `y≡3 mod 4`). Since `J≤n<L³`, the stabilizer then has size `<2Y/J`. By Kneser the size of the product set is at least the stabilizer size plus the sum over good blocks of the excess of each saturated block size over the stabilizer size. This exceeds `2Y`, impossible. Thus the product set, containing 1, contains the squares. Allowing the reserved nonsquare pair or the empty set now gives every unit. Multiply by P and the base prime. In particular −1 is hit using **one odd subset**, without repetitions.

The total exception bound for the prescribed bundle is

    O((n/l^25)(Y/2^r + √Y l^C + Y l V/n)) = o(Y/l^16).

Subtract from §2. This proves §1 using only one choice of y and one of its tuples, common to all the banks. This count on the full dyad is crucial: on the earlier incidence law of KIT it does not license the same subtraction. ∎

## 4. Screens and missing steps

* F1: both sign pools in §2 fail at odd unit squares. No square or near-square extrapolation; p stays fixed.
* F2: the literal 4 in `p+4x²`, `4x−p` and `4H−1` is used. No even-coefficient prescription or assertion at 8/131 or 8/241.
* F3: p prime in sign twists and gcds. No prediction at 4545 or other composites.
* F4: neither an integral triple nor ★, López or II₁ is supplied. No restricted prediction at 409, 2521 or 3361.

Full coverage here is at an auxiliary **prime** y, not in the tied payment group. If `4g|b` the divisor needed for [MICRO](../z131/MICRO.md) §5 is `−1 mod b` on `p+4g(b/(4g))²`; no such hit follows. The large-prime inputs (1) are for just that bank; no prime from any other shift goes into its divisor. The result bypasses high-order mixing for this new incoming population but does not bypass B2, or recover the unrestricted minimum on arrival.
