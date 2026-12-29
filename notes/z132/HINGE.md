# HINGE — the two surviving forms of a paid second denominator

## §0

Result: For **almost every** prime `p≡1 mod 4` there is a direct Type II transfer from a power-sized **unrestricted minimum** y to one that both credits y and retains the actual denominator `pC` of the old minimizing triple. Indeed `≫log p` parameter pairs in §3 work. This occurs at **equality** in [EIGHTH](EIGHTH.md) §5's necessary bound `hk′≤v` (outside its power exceptions). Below equality there is only one further algebraic form outside power exceptions, also attained at genuine minima on progressions.

Label: §§1–2 and §4 PROVED elementary, §1 relative to EIGHTH §5 at `aaa59e166` (divisor bound, CRT and Rankin), §4 progression supply relative to Dirichlet and CRT. §3 PROVED relative to Bombieri–Vinogradov, Brun–Titchmarsh, PNT, partial summation, Cauchy–Schwarz, elementary divisor and squarefree counts and CRT. The almost-all construction does **not** rely on the exclusions or analytic inputs of EIGHTH. No GRH or prime-values hypothesis.

Scope: Positive transfer on a distribution family, **not** at every prescribed prime. Counts of parameter pairs, not of distinct starting minima. Partial credit is essential to these examples. No ES exceptional-set improvement or priority claim. In the positive result the old minimum is manufactured from data giving a classical two-divisor payment already. No descent from arbitrary states.

Review: none.

Triage: NULL for STATUS (partial descent with independent payment).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No prescribed-input positivity; the variable prime m in §3 has a signed congruence and must divide `4p+y`. Distribution, not all inputs.|
|F2 numerator eight|The numerator enters both the two-divisor identity and the sign of the class of v. No claim for 131,241 with numerator eight.|
|F3 composites|Prime progression counts and primality exclude `v|d` in the old lock. No prediction at 4545.|
|F4 restricted|A Type II construction outside an exceptional set only. No implication at 409,2521,3361.|

The §3 count below produces actual tied divisors on the distribution family. It is not a lower bound at a fixed p or near a given square.

## 1. Completing the classification up to power exceptions

Use [EIGHTH](EIGHTH.md) §5, including its unpaid hypothesis and notation:

    x=Gdv=(p+k)/4,   k h=v+dY,   Y=y²,   (v,y)=1,   C=hGd,
    4/p=1/x+1/(pC)+Y/(pGvh).                                        (1)

We take `P<p≤2P` prime, `1≤hv≤Z≤P^.06`, `0<k<p`, `k≡3 mod 4`. A solution retaining `pC` necessarily supplies `R′|C²`, `n=4C−1`, `k′=(p+4R′)/n≡3 mod 4`, `x′=(p+k′)/4=C k′−R′`. Conversely these data give the integral solution with denominators

    x′, pC, p C x′/R′,                                               (2)

by direct subtraction and `R′|C²`. The third denominator is integral since `x′=C k′−R′`.

**Claim.** With at most the order of exceptions in EIGHTH (9), all such solutions are of the following two forms. In each row **still require** the stated divisibility `R′|C²` and integral `R′,k′>0` with `k′≡3 mod 4`.

* Equality: `hk′=v`, `R′=dY/(4h)`.
* Strict: `h=1`, `N=v−k′>0`, `Y=4G N`, `R′=N/4`.

Indeed EIGHTH gives `N=v−hk′≥0` off its exceptions, and the identities imply

    4h R′=d(Y−4hGN)+N.                                               (3)

Both rows give (3), which is equivalent to `n k′=p+4R′`. For `N>0` the vanishing coefficient of d forces `h=1` by `(y,h)=1`. We show all other `N>0` possibilities are sparse.

Fix h,v,N; there are at most `Z^{2+o(1)}` choices altogether. For `y>P^{1/6}`, `dY<hp` gives `O(hP^{5/6})` pairs y,d by summing the inverse squares. Now `R′|(dY+N)²` by (3) and `R′|C²`, leaving only divisor-many choices for R′. This first count can be sharpened on summing: `∑_{hv≤Z} hv≪Z² log(2Z)` bounds the sum of h over all the triples. These pairs cost `P^{5/6+o(1)} Z²`. For `y≤P^{1/6}`, positivity in (3) gives `G≪Y+1`. For fixed G,y we have `R′|h²G² N²` by substituting `d(Y−4hGN)≡−N mod R′` in `R′|C²`, and then d is fixed by (3). This costs `P^{1/2+o(1)}Z²`. In either case p is recovered from (1). Both errors fit EIGHTH (9). ∎

## 2. A lock with h=1

In (1) suppose h=1, G squarefree, `(G,v)=1`, `v>1`, `p` prime, `G,v,y≤p^.06`. Then for all sufficiently large p, y is the unrestricted minimum at k.

Here the proposed Type II lift is `F=G,u=dy`, with gcd d and debt y. For any competitor with debt `z≤y`, put `x=F a V`, `a=(u,x/F)`, `u=a z`. As in [ISLAND](ISLAND.md) (1), we require

    k | V+p^δ a z²,      δ=0 (II) or 1 (I),      pY≡−4Gv² mod k.

Here `k≥dY≥p/(4Gv)≥p^.88/4` and `x/k≤Gv`. In I exact equality `YV=4Gv²a z²` is impossible: `v²|V` would give `v|d` and then `v|p` by (1). In I we thus have `V≥k/(2Y)` or `a≥k/(8Gv²y²)`; in II take `V≥k/2` or `a≥k/(2y²)`.

For large V in either case, `F a²≤(2GvY)²≤4p^.48`. Thus in I, `k|1+4F a² z²` is impossible; in II, `k|Y F a² z²−Gv²` forces equality by size, hence `Y|G`, impossible for `y>1` and G squarefree.

For large a, `F V²≤(8G²v³y²)²` would be too crude. Instead use `x/k≤Gv/Y` from `k≥dY`, giving `F V²≤(8G²v³)²≤64p^.60`. Multiply the test by `F V`, using `xY≡−Gv² mod k`:

    I: k | Y² F V²+4G²v⁴ z²,       II: k | Y F V²−Gv² z².

Both dividends are `O(p^.84)` in absolute value. Thus only II and `Y|G z²` are possible. Squarefreeness gives `y|z`, proving the lock. ∎

## 3. Equality: both a retained denominator and credit of the old minimum

Take odd squarefree y and an odd prime m with `m>2y`, set `v=(m+y)/4≡3 mod 4` integral, and require

    4p+y=m(16yt−1),       t>0 integral.                              (4)

Then `p=4yt m−v`, `(y,v)=1`. Take `G=y,d=4t,h=1` in (1); `k=v+4t y²`, direct for large parameters as below, `x=4yt v, C=4yt`. The old third denominator `pv/y` is nonintegral when `1<y<p`. At the new direct level `k′=v` use the Type II lift

    x′=yt m,   F=t,   u=y,   gcd=y,    V=m,    R′=t y².

Indeed `m+y=4v`, so the new quotient is 4. Thus **the new credit ty is divisible by y**, and we have the exact payment

    4/p = 1/(yt m) + 1/(4pyt) + 1/(4ptm).                            (5)

This is an equality-row realization of §1, even without discarding the power exceptions. It also makes clear why (4) is substantial: it supplies an elementary ES solution on its own.

**Supply.** For all but `o(P/log P)` primes `P<p≤2P`, `p≡1 mod 4`, we get `≫log P` pairs y,m as above with

    P^.002<y≤P^.004,        P^.03<m≤P^.04.                           (6)

These satisfy §2, `v≤P^.06`, `0<k<p` and `0<k′<p` by the sizes and formulas. They are in the price range of §1. The proof counts primes p; we do not claim a power saving for the exceptional count. Positive density of any fixed reduced subclass inside these primes gives the same almost-all consequence there.

Let `𝒴` denote the odd squarefree y in (6). Count (4) by the simultaneous residue conditions

    p≡1 mod 4,      m≡−4p−y mod 16y,      4p≡−y mod m.                (7)

These are equivalent since `(16y,m)=1`; the first two imply `m+y≡−4 mod 16`. For the expectation calculations let p be a uniform unit on all needed residue rings, subject to `p≡1 mod 4`, using CRT. Equivalently use normalized measure on the units of the common lcm with this condition; only pairs of tests will be evaluated. For a fixed p residue define

    S(p)=∑_{y∈𝒴} ∑_{m≡−4p−y (16y)} 1/(m−1),

where inner sums are over primes in (6). **Condition on p modulo 4 and all y.** The larger primes m are independent of these coordinates. For the same m two distinct y cannot satisfy the last condition of (7), since `|y−y′|<m`. Hence the count of hits has conditional mean S and conditional variance at most S (independent indicators per m).

For every such residue p the class of m is a unit. Brun–Titchmarsh and partial summation give `S(p)≪∑_{y∈𝒴}1/φ(16y)≪log P` (use `∑_{n≤x}1/φ(n)≪log(2x)` by expanding `n/φ(n)`). In fact uniformly

    S(p) = [log(.04/.03)+o(1)] ∑_{y∈𝒴}1/φ(16y) ≍ log P.             (8)

To see this apply Bombieri–Vinogradov (BV) to m for moduli `16y≤16P^.004`, well below the square-root range at `P^.03`, with maximum over reduced classes and endpoints. On each dyadic m-interval of scale U the summed counting error is `≪_A U/(log P)^A` for any fixed A; partial summation and summing dyads cost at most one logarithm after weighting. The main term in (8) comes from integrating `1/((u−1)log u)`; odd squarefrees have positive density by Möbius inversion. Thus the model count has first moment `μ=(log(.04/.03))∑_{y∈𝒴}1/φ(16y)` up to `o(1)` and variance `O(log P)` (the absolute error in S is `o(1)`).

Transfer both moments to actual primes p by BV again. Each test with `m+y≡−4 mod 16` is one reduced class modulo `4ym` (invert 4 modulo the odd part y in the middle congruence), and impossible otherwise. Two tests are incompatible or give one reduced class modulo `4 lcm(y,y′) lcm(m,m′)≤4P^.088`. Their normalized prime main terms, dividing by `(Li(2P)−Li(P))/2`, are exactly the model probabilities. Each modulus q arises with multiplicity at most `τ(q)^4` for each moment, since y,y′,m,m′ divide it. For clarity write E(q) for the maximum absolute dyadic prime count error on reduced classes. Then

    ∑ τ(q)^4 E(q) ≤ (∑ E(q))^{1/2} (∑ τ(q)^8 E(q))^{1/2}
                   ≪_A P (log P)^{−A}

in this range: apply BV with a sufficiently high log saving, use `E(q)≪P/q` from trivial counting and `∑_{q≤P} τ(q)^8/q≪(log P)^256` by the Euler product (`τ(r)^8=256` at primes r). Normalizing by the actual number of primes in the class rather than the Li main term changes the moments by `o(1)` by PNT in the fixed class with log savings. Chebyshev now gives the assertion (in fact `O(P/(log P)²)` exceptional primes). ∎

## 4. The strict row is not empty

Fix `N₀` a multiple of 840, a prime `G>5` not dividing `N₀`, and a prime `k′>4G` congruent to 3 mod 4 not dividing `G N₀`. Put `v=k′+4G`, `y=4G`, `h=1`, and let

    p=4G k′ d−v ≡1 mod N₀

run over primes with positive integer d. There are infinitely many, indeed a positive lower relative density: `(v,4Gk′)=1`, `−v≡1 mod 4` and `(N₀,4Gk′)=4`. Then `k=v+d y²<p` eventually by `k′>4G`; `(v,y)=1`. The old triple is unpaid and y is its unrestricted minimum by §2. Here `N=v−k′=4G`, `Y=4G N`, `R′=G|C²` and the new lift at `x′=G(d k′−1)` has `F=G,u=1`, credit G and uses the same `pC=pGd` (quotient d). In contrast to §3 this lift does not credit y. These inputs already have the displayed elementary payment. ∎
