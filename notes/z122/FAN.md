# FAN — early exits from an opposite-diagonal chain

## §0

Result: (§3) At every sufficiently large hard prime a signed active fan can have `exp(Ω(log p/log log p))` distinct defects covering all eligible classes on an actual `M|W`, `log M≍√log p`; (§4) at relative density one **no** superpolylogarithmically rich fan anywhere pays (2); (§2) at relative density one **no site** on any full CRT schedule of z121 PIVOT §7's dyadic-band shape (4) pays even with both cuts and `≤⌊(log log log X)²/20⌋` extra maps.

Label: PROVED (§§1–2 elementary divisor moments, Chebyshev and Mertens; fixed-AP PNT for density; §3 relative to Burgess's least nonresidue bound, fixed-AP PNT, van der Corput and Erdős–Turán, activation relative to [REM §4](../z121/REM.md); §4 elementary and Mertens). Nonvacuity of the scheduled sources relative to [PIVOT §7](../z121/PIVOT.md), with the dependencies and two sign options there. All asymptotic; no effective range claimed.

Scope: §2 treats all adaptive choices within the particular construction, **not** arbitrary paths obeying its reset. Its extra depth is `o(J)`, so it misses long paths after early departures. Replacing the dyadic prime bands by `[H^E,H^((1+ε)E)]` for fixed `ε>0` defeats the count in (5). §3 has `W≍p^.499`, not congruence control on all of W. §4's arbitrary-t upper bound is for II in (3) and I on an eligible diagonal; its extra-steps version uses a size bound on the initial t. No exclusion of small fans or fresh products, no conclusion that ES fails, no proof of ES at a prescribed prime.

Review: Cross-model Opus [REVIEW_FAN_OPUS](../../data/z122/xreview/REVIEW_FAN_OPUS.md) at `e9354b615`, ACCEPT-WITH-FIXES on `d990c4078` §§1–2 (algebra, adaptive CRT, Hölder, incidence and union bound, small replay; PIVOT supply taken as cited). F1–6 applied and confirmed. [Supplement S1](../../data/z122/xreview/REVIEW_FAN_OPUS.md) at `dd3a1840c`, ACCEPT-WITH-FIXES on `467da94f4` §§3–4 (line-by-line algebra and estimates, small replays of the fan and both cuts, §4 bridge; activation and standard inputs taken as cited; priority unchecked). G1–5 applied.

Triage: BARRIER-SCOPED

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed source is unavailable: §3 uses a least nonresidue. The II cut below requires a diagonal of negative Jacobi sign by [Z57_BFII §2](../../Z57_BFII.md); no unconditional positivity is inferred from a sign.|
|F2 numerator 8|The II multiplier in §2 need not be even. No universe of successes is claimed for either numerator at 131 or 241.|
|F3 composite zeros|The count discards primality only for upper bounds. It gives no implication at 4545.|
|F4 restricted zeros|Neither the ★ line, a López line, nor a prime diagonal is required. No claim of success on control primes, including 3361.|

**Screening.** The count over inputs below is used only to *disprove* universal success within the specified architecture. The loss is on the population of inputs reachable by **any** choices, not a small fraction of good starts at a prescribed input. The missing lower bound is an actual divisor in a moving class; no appeal to reciprocity beyond parity, BM sufficiency, unbounded shots, power-sized main terms, polynomial menus or signed reflection.

## 1. What a fan can change

**Notation.** Here x is a product, not the least ES denominator; X is the input dyad, `L=log X` there, not the level `4t_J` or the growth variables of PIVOT.

Write `q=4st−1, Q=4uv−1, w=qu−pt, r=4vw−q` with positive integral parameters and `w,r>0`. For the reset [PIVOT §7 (7)](../z121/PIVOT.md) put

    x=qu,   a=q/v,   c=uv,   g=4t,   W=4w−a=r/v,   N=aQ=gp+W.

Require `v|q`. Each `δ|a` with `m=δQ≡−1 mod 4g` gives `q'=m, u'=b=a/δ, t'=g, w'=W`. Thus even **the entire next product**, not just the error, is independent of the branch:

    x'=q'u'=N=4x−a,                a|x.                               (1)

In particular after arbitrary re-splitting at fixed product there is no δ-fan left. Over *all* re-splittings, (1) with arbitrary `a|x` is an upper envelope, not necessarily attainable.

A child can pay `r'=1` iff `4W|m+1`. Since `m b=gp+W` implies `(W,g)=1` whenever `m≡−1 mod 4g` and `b` is prime to g (indeed `b|q`), this is exactly

    m≡−1 mod 4gW,     equivalently   b≡−(gp+W) mod 4gW                (2)

for these branches: `b` is coprime to W as well when `p∤q` (assume this for the equivalence with the b-test). The one-level search is the Type II `(W,g)` slice of [Z57_BFII §1](../../Z57_BFII.md), with the extra restriction `b|a`. In particular `g` is a multiple of four. Success at (2) need not be positivity on the ★ line.

## 2. Two exits and the counting statement

Allow **any** `E D=N` and test

    II: E≡−1 mod 4gW;          I: E≡−p mod 4gW.                        (3)

In II take `C=(E+1)/(4gW)`; then `p=4CWD−(W+D)/g`, with denominators `CWD,pgCW,pgCD`. In I put `Z=(p+E)/4`; the denominators are `Z,pDZ/W,DZ/g`. This is [ESCAPE §1 (2)](../z121/ESCAPE.md) on the **reduced** inventory. It includes both original cuts there on `qQ=vN` for `v<p` prime-to-p: each successful E is prime to v by its congruence, so divides N and satisfies (3). The II cut includes all the paying children from §1, even if `p|q`.

**Theorem.** Write `L=log X, y=log L`, `X<p≤2X`. Use any full z121 PIVOT §7 simultaneous schedule of the dyadic shape (4) before the final choice of signs, at **any site** `i=0,…,J`, including both ends. Retain only `x=q_i u_i` (unchanged by the sign adjustment). Now:

* Allow `0≤k≤⌊(log y)²/20⌋` further maps (1), with **arbitrary** divisor `a|x` at every step. Ignore every geometric, congruence and sign restriction.
* At the resulting x allow **any positive t** with `w=x−pt>0`. Test either `r=1` at any split `x=qu` with `q=4st−1`, or form `W=4w−a, N=4x−a` with **any** `a|x` and `0<W<p` and test both cuts (3) at `g=4t`.

The number of primes passing even one of these tests is `≪X exp(−c y^(3/2))` for some absolute `c>0`. The bound `W<p` in the last test is automatic on actual continuations at `t=4^k t_i`, since initially `w_i≪√p` and each positive error grows by at most four. The statement includes an immediate departure at `i=0` **if the full scheduled divisibilities are present**. It does not impose them on starts outside that supply theorem.

### 2.1. Sparsity in both directions

Here are the exact hypotheses used from PIVOT's proof, even dispensing with the final rounding prescription. Put `H=log p`, `E_j=100·20^j`, `J` the largest even integer with `20^J≤H^(1/4)`. For `0≤j<J` take

    V_j prime in [H^(E_j),2H^(E_j)],     D_j=b_j^(a_j)≤H^(E_j/5), a_j≥0,
    d_j=V_j D_j,     q_{j+1}=4d_j u_j−D_j,     u_{j+1}=q_j/d_j.        (4)

Require the `b_j` to be **distinct odd primes ≤H** as in PIVOT. Thus the `d_j` are pairwise coprime and odd, and `∏d_j=X^o(1)` uniformly. All variables in (4) are integral. Require `q_i,u_i=X^(.5+o(1))` and `x=q_i u_i≤X L²` at the chosen site. These estimates follow there from the bounds in “Signs, sizes and strictness” and `x=pt_i+w_i`; there are no conditions here on the extra `h_j` or on the twist.

At fixed `i` and fixed parameters (4), the integral pairs `q_i,u_i` lie in one product of progressions with modulus product `∏d_j`, or the set is empty. Indeed for `j≥i` use `q_j≡0 mod d_j`. Express `q_j` as an affine function of one of `q_i,u_i` by the steps preceding j starting at i: all intervening denominators and slopes are units modulo the fresh odd `d_j`. For `j<i` use `q_{j+1}≡−D_j mod d_j`, running backwards by `q_l=d_l u_{l+1}, u_l=(q_{l+1}+D_l)/(4d_l)` for `l>j`. The same unit assertion holds. CRT proves the necessary restriction. Both coordinates exceed every modulus here. In dyadic boxes of product `≪X L²` the pair count altogether is thus `≪X L⁴/∏d_j`.

Over the entire input interval the possible V's at j lie in `[L^(E_j),3L^(E_j)]` for large X, since `E_j≪L^(1/4)`. Their reciprocal sum is `≪1/(E_j y)` by Chebyshev; the allowed D's have reciprocal sum `≪1+log y` by Mertens. After applying CRT we may ignore coprimality in summing these weights. Since `J≍y`, summing over **all** choices, including i and J, gives for the set of possible initial products

    |S₀| ≪ X L⁴ (J+1)² ∏_{0≤j<J} O((1+log y)/(E_j y))
         ≪ X exp(−c₀ y²).                                           (5)

Here one may take the maximum over eligible J in the first bound. No primality or congruence of p was used to count these pairs. The backward conditions are needed at the last site and the forward ones at the first.

### 2.2. Growing continuation

All products through the allowed depth are `≤Y=X L³` since (1) costs at most a factor four. Let `S_k` denote the possible products after k maps. Then `|S_{k+1}|≤∑_{x∈S_k}τ(x)`. For positive integers n,

    ∑_{x≤Y}τ(x)^n ≤ ∑_{x≤Y}τ_{2^n}(x) ≤ Y(1+log Y)^(2^n−1).

The first inequality assigns the prime-power exponents of n selected divisors to nested threshold subsets of the n indices (each level of a prime goes to the subset using it); this is an injection into ordered factorizations. The second follows by harmonic summation in all but one factor. With `n=⌊log y⌋`, Hölder shows that `B_k=log(Y/|S_k|)` satisfies

    B_{k+1} ≥ (1−1/n) B_k − (2^n/n) log(1+log Y).

Empty sets may be dropped. By (5), `B₀≫y²`; the total loss term is `O(2^n y)=O(y^1.7)`, whereas `(1−1/n)^k≥y^(−.1)` for all the stated k. Thus `B_k≫y^1.9`.

### 2.3. Paying on a sparse product set

All admissible t are at most `L³`. For fixed t,x, an immediate `r=1` requires `w|(q+1)` for some `q|x`, so costs at most `∑_{q|x}τ(q+1)` choices of p. In (3) we have `x=ac`, `N=a(4c−1)`. Necessarily

    II: W|E+1;              I: W|D+g.

For I use `W|E+p`, `W|ED−gp`, hence `W|p(D+g)`, and `(p,W)=1` because `0<W<p` and p is prime. Once a and W are chosen, `p=(4x−a−W)/g` is determined. Thus each cut costs at most

    F_h(x)=∑_{ac=x} ∑_{z|a(4c−1)} τ(z+h),        h=1 or g.

Uniformly for `1≤h≤4L³`,

    ∑_{x≤Y} F_h(x)² ≪ Y L^O(1).                                      (6)

Indeed the number of summands `K(x)` is at most `∑_{ac=x}τ(a)τ(4c−1)`; `∑K(x)^3≪Y L^O(1)` by Hölder inside the sum (`τ(x)²≤τ(a)²τ(c)²` as a moment factor), then dyadic boxes and the fixed divisor moments of §2.2 on `a,c,4c−1`. For the fourth powers of the individual summands, split `z=d f, d|a, f|4c−1` and overcount by all splits. At `c∈[C,2C)`, `f≤8C` is odd and leaves `O(C/f)` choices of c, while `d≤Y/C` costs `O(Y/(Cd))` choices of a. Thus their fourth-power sum is

    ≪ Y log(2Y) ∑_{z≤8Y} τ(z)τ(z+h)^4/z ≪ Y L^O(1)

by dyadic Cauchy and fixed divisor moments (the initial `z≤4L³` may be bounded trivially). Cauchy applied to `F_h(x)²≤K(x)^(3/2)(∑τ(z+h)^4)^(1/2)` gives (6). The immediate count is included in `F₁` by `c=1`. Now apply Cauchy on each `S_k` and sum the logarithmic costs of k and t. This proves the theorem, with room in the exponent. ∎

**Gap.** None of this prevents one from generating outside (5), switching to a fresh product unrelated by (1), or paying after more than `⌊(log y)²/20⌋=o(J)` extra maps. Only the **specific prime bands and small-prime-power corrections** in z121's proof, not the length of the chain alone, gave (5): on `[H^E,H^((1+ε)E)]` the prime reciprocal weight is of constant order for fixed ε by Mertens, removing the saving (no supply assertion there). The method is a thin-catalogue incidence bound, not a new barrier class (compare [z75 PROOF_WILD](../z75/PROOF_WILD.md) and [PROOF_WILD2](../z75/PROOF_WILD2.md)).

## 3. Unscheduling: an adjustable signed fan at every large hard prime

**Theorem.** For every sufficiently large prime p in a Mordell hard class, let `L=log p, y=log L`. Given any integer `0≤k≤10^(−5)L/y`, there is a parent with `t=1,v=5` and at least `2^k` eligible branches with pairwise distinct child defects R. The **total** number of divisors of `a=q/v` can be required `≪2^k`, with an absolute constant. Alternatively we can impose the following simultaneous coverage in place of that upper bound:

* For a prime `l∈{11,17}` and `M=l^floor(.001√L/log l)`, we have `M|W`. For **each** residue `R≡1 mod 4` prime to M, modulo `4M`, at least `2^k` distinct child defects are in the class. In particular this targets 1 inside the actual moving modulus. The order `exp(Ω(L/y))` at the top k is maximal up to constants in the log by the divisor bound for this size of q.
* In both versions `√p≤q≤2√p`, `W≍p^.499`. The parent and all counted children have negative diagonal character, positive exponents, the least activating v at their respective sites, and `p>16 max(error,defect)²` there. Thus they have the activation and opposite-prefix compulsion of [REM §4](../z121/REM.md). All are **strict** drops. This is REM §4's (11) regime, not the short sites of REM §1. No REM (3) floor, coverage on the complementary modulus or mandated payment is claimed.

### 3.1. Make the choices before W is known

Write `χ=(·/p)`. By Burgess's bound `n_p≪_ε p^(1/(4√e)+ε)`, the least nonresidue is a prime `P≤p^.152` for sufficiently large p. The hard classes have `χ(3)=χ(5)=χ(7)=1`. Take `h=P r₀≡1 mod 16`, `r₀` a product of bounded powers of 3 and 5 (they generate the units). Then `χ(h)=−1`.

For the width-only version use `M=T=1`. For the other version choose l as in the theorem not dividing h. There is a positive `T≡1 mod 16`, `(T,M)=1`, `χ(T)=1`, `log T≤.00001 L`, with **positive-character** divisors `d≡1 mod 16` covering every unit modulo M. Indeed take a generator z modulo M and `J=⌈log₂ φ(M)⌉` (base 2). For `0≤j<J` choose `1≤z_j≤16M`, `z_j≡1 mod 16`, `z_j≡z^(2^j) mod M`. Use

    T=945 ∏ z_j².

Products of the squares cover the squares. Here `945=3³·5·7≡1 mod 16` is a nonsquare modulo both 11 and 17, giving the other coset; `log T≤log 945+2J log(16M)` suffices. No distribution of primes in growing progressions is needed.

Form A from the smallest even number `≥k+1` of **distinct primes** in `(.004L,.008L]`, 1 modulo 16, all with the same χ sign, none dividing `h T M`. This is possible by fixed-AP PNT: there are `(.0005+o(1))L/y` primes before exclusions, T removes `≤(.00001+o(1))L/y`, and h and M remove boundedly many. Now `χ(A)=1`, `A≤p^.002`. At least `2^k` divisors e of A have `χ(e)=1` by the even-subset count.

Set `B=75h A T≤p^.155`, `Z=p^.25/√B ≥ p^.1725`. Among primes in `[Z,√2 Z]` select a largest class S sharing both residue `z₀ mod 4M` and χ sign. By PNT and pigeonhole `|S|≫ Z/(M log p)`. Take `q=B n n'` with distinct `n,n'∈S`, so `q≡3 mod 4`, `χ(q)=−1`, and `5|q`. Seek `u≡1 mod 4` with

    p^(−.001) < u−p/q−1/20 < 2p^(−.001),         4q u−4p−q/5≡0 mod M.  (7)

The congruences fix **one** class U modulo `4M`, independent of the pair since `q≡B z₀² mod M` and `(5B z₀,M)=1`.

### 3.2. Bilinear rounding without inserting a large square

On `S×S` test

    f(n,n')=(U−1/20−p/(B n n'))/(4M)

for fractional part in `(p^(−.001)/(4M),2p^(−.001)/(4M))`. This is precisely existence of the u in (7). We claim discrepancy `≪p^(−.00125+o(1))`. All estimates are uniform in the chosen residue and sign class.

For frequencies `1≤j≤p^.0015` apply Cauchy in n, extending the squared sum to all integers in `[Z,√2 Z]`. Expand the square, obtaining inner phases `G(n)=j(f(n,n')−f(n,n''))`. Pairs `|n'−n''|<Z p^(−.01)` cost a fraction `≪p^(−.01+o(1))` by the size of S. Otherwise `|G'''(n)|≍j√p |n'−n''|/(M Z⁴)` with constant sign. For shifts `1≤r≤p^.005`, the second derivative of `G(n+r)−G(n)` has magnitude comparable to

    λ=j r √p |n'−n''|/(M Z⁴),      p^(−.26−o(1)) ≪ λ ≪ p^(−.011).

Here `M=p^o(1)`. The normalized second derivative bound is `≪√λ+1/(Z√λ)≪p^(−.0055)`. Van der Corput differencing to `⌊p^.005⌋` gives for each such pair a normalized inner sum `≪p^(−.0025)`. Thus the original sum divided by `|S|²` has square at most `O((Z/|S|)(p^(−.01+o(1))+p^(−.0025)))`, retaining the outer Cauchy factor `|S|`. Erdős–Turán proves the claim. The interval width dominates the discrepancy and the diagonal fraction `1/|S|`, so a distinct pair exists.

### 3.3. All the indicated residues at the same parent

Now `w=qu−p∼q/20`, `W=4w−q/5≍p^.499`, `r=5W`, `M|W`. Take `Q=20u−1≡3 mod 16`; it is positive and less than p. Choose `ε∈{0,1}` with `χ(h^ε Q)=−1` and use

    δ=5 h^ε e d,                 m=δQ,

with the e and d of §3.1 (`d=1` in the width-only case). They satisfy `δ|a`, `m≡−1 mod 16` and `χ(m)=−1`. For each e the choice of d covers all the required residues of `−m mod 4M` since `Q` is a unit modulo W by `aQ=4p+W`. Different e's give distinct δ's by coprimality with T; choose just one d per requested class per e. All `δ≤5h A T<W` at large p. Thus the least positive `R≡−m mod 4W` are distinct as well. With `v'=⌈m/(4W)⌉` they satisfy `1≤R<4W<r<4w`. The sizes of w and W give all the site inequalities. In the width-only case `τ(a)≤τ(15 h)τ(A)τ(n n')≪2^k`. ∎

## 4. A richness obstruction without a schedule

**Theorem.** There is an absolute A such that at relative density one of the primes in every hard class the following holds simultaneously for **all** `g=4t,W>0,N=gp+W`. If any split `ED=N` pays II in (3), or pays I there with `E≡−1 mod 4g`, then `τ(N)≤(log p)^A`. Hence no fan with `τ(q/v)>(log p)^A` anywhere at those primes can pay by the requested congruence, or by I on an eligible fan diagonal. There are no size or sign conditions on the parent. This is a sufficient ceiling for obstruction, **not** a sharp log exponent. The extra eligibility in I is real: it requires `p≡1 mod 4g`.

### 4.1. A fixed divisor moment observation

Use the elementary Landreau argument as in [z78 WILD_ES](../z78/WILD_ES.md) (paragraph “Some finite high moment”). On an interval of length `O(Z)`, a primitive linear polynomial or a quadratic with constant coefficient `−1` and leading coefficient divisible by 4, with `0<|F(n)|≪(2Z)^C` on the tested arguments, satisfies for fixed positive integer s

    ∑ τ(|F(n)|)^s ≪_{C,s} Z log^O_{C,s}(2Z)                          (8)

for `Z≥1` (fixed size constant). For the quadratic, modulo odd prime powers `l^j` the number of roots is at most `2 l^floor(j/2)`: when the leading coefficient is a unit complete the square and use the square-root count, otherwise any root is simple. At 2 there are no roots for even linear term, and otherwise only simple roots. For a primitive linear form the count is ≤1. Strip primes above Z and greedily group the others into blocks of product ≤Z, with `O_C(1)` primes stripped and blocks formed since consecutive blocks have joint product >Z (bounded Z is trivial). By submultiplicativity this bounds the summand by `O(∑_{d|F(n),d≤Z}τ(d)^K)` for fixed K. Counting `O(Z/d)` per root gives an Euler product of factors `1+O_K(1/l)` by the prime-power bounds, sufficient by Mertens. We also use the trivial version on a coordinate variable.

### 4.2. II: both orientations of the shift

Count tuples at `X<p≤2X`, discarding primality, with weight `τ(N)≤τ(E)τ(D)`. For II let `E=4gCW−1`, `D+W=g j`, so `p=4CWD−j`. Hence `CWD≤X` since `j≤W+D≤2WD`. We show the total weight is `≪X log^O(1) X`.

* If `D≥W`, use the four free variables `C,W,g,j` with `CWg j≤2X`, `D=g j−W`. In dyadic boxes the second moment of `τ(E)` costs only the volume times log powers by (8) on the largest of `C,W,g`. Likewise for D on the largest of `g,j,W`: the shifted linear form may have content if g or j is largest, but its content divides W, so remove a factor `τ(W)²` and sum that moment on W. When W is largest the form is primitive. Apply Cauchy.
* If `W>D`, use `C,D,g,j` with `CDg j≤2X`, `W=g j−D`. Now `E=4gC(g j−D)−1`. On the largest coordinate the form is primitive linear for C or D (for C retain `g j>D`), and also for j since `gcd(4g² C,4gCD+1)=1`. On g it is quadratic of the form in (8). This again gives the moment bound; the D weight is elementary.

In each application the value is bounded by a fixed power of the largest active side; only positive values are counted. There are only log-power many boxes.

### 4.3. I: the nested Type II requirement

Write `E+p=4gWC` and use `ED=gp+W`. Then `E(D+g)=W(4g²C+1)`. For a fan we have `(E,W)=1` when `W<p`; more generally this holds unless `p|W`. For **every** I test in (3), `p|W` is impossible, without using eligibility: it would make `p|E`, say `W=pW₁, E=pE₁`, and then `E₁ D=g+W₁` and `E₁+1=4gW₁ C`, contradicting `4gW₁−1>g+W₁` for `g≥4`.

Thus `H=(D+g)/W` is integral and `EH=4g²C+1` in every I test. Only now do we use the extra eligibility: it implies `E=4g e−1, H=4g h−1`. So

    C=4e h−(e+h)/g,     D=(4g h−1)W−g,    p=4gCW−E.

In particular C itself has a Type II tuple. We have `C≥2e h` and `p≥4gW e h`. Drop the remaining restrictions and sum in boxes of `g,W,e,h` of product `≤X` as before. E is primitive linear on the longer of `g,e`. For D take the longest of `g,h,W`; the form is primitive on g and on W. On h its content divides `g+W`, costing `τ(g+W)²` for the second moment; the average of this is polylogarithmic by summing on the longer of g and W. Thus the total weight in I is also `≪X log^O(1) X`. Markov and fixed-AP PNT prove the theorem. ∎

### 4.4. The very rich case: even repeated re-splitting

**Corollary.** Fix `0<θ<1`. Outside `O_θ(X exp(−L^(.8θ)))` inputs in `X<p≤2X`, `L=log X, y=log L`, there is no success in §2's tests, **including I without eligibility**, starting at **any**

    x≤X exp(L^(θ/3)),       τ(x)≥exp(L^θ),

with up to `θ² y²/20` extra maps (1). In particular this excludes even such adaptive repairs of *any* fan of §3 at its top k (take any fixed θ below one, since `a|x`), including all immediate siblings. This scope needs the displayed size bound on the initial product, but there is no CRT or rounding assumption.

Indeed take `Y=X exp(2 L^(θ/3))`, so all reached products are ≤Y. The first divisor moment gives `B₀≥(1−o(1))L^θ` in §2.2. Use `n=⌊θ y⌋`; now `(1−1/n)^k≥L^(−.1θ)` over the stated depth and the summed errors are `O(2^n y)=o(L^(.8θ))`. This leaves `B_k≫L^(.9θ)`. The bound (6) with `h≤4Y/X` costs at most `Y exp(O(L^(θ/3)))` instead, simply taking `z≤4Y/X` trivially. This absorbs summation over `t≤Y/X` after Cauchy exactly as in §2.3. ∎

**Open step.** The wide fan is a bad place to demand the last residue, even after preparing a large actual quotient. The width-only version of §3 with `k=O(log log p)` can have an ordinary divisor budget, but there is no reason for the last congruence there. Neither the freedom to vary t before launching nor the extra sheet in (3) justifies extrapolating from a wide fan.

**Bridge for a different reset (Assessment; elementary algebra).** Suggested next step: retain a modest complementary letter b, not x, and release the eligibility of the I diagonal. On `m b=gp+W`, `0<W<p`, the exact I exit with `E=m,D=b` asks only for

    H=(b+g)/W integral,        m H≡1 mod 4g².

Indeed `g(m+p)=m(b+g)−W`, and necessity of the division by W is §2.3. To change products, choose `H≡3 mod 4` with `4b|pH+1` first, then seek

    g | (pH+1)/(4b),       g≡−b mod H,        4|g.

This suffices: put `W=(b+g)/H`, `C=(pH+1)/(4bg)` and `m=4gWC−p`; then `mb=gp+W>0`. Thus b can be taken from a parent and H from the progression it imposes; all the g-candidates use divisors of one actual integer without prescribing the old product or `p≡1 mod 4g`. This is a restricted dual Type I search, not new coverage. The test for another lane is whether the choice of b **before** the last H-progression can exploit the existing factorization of the parent (e.g. try different `b|a` in parallel), rather than generating H by the sparse map (1). No theorem here forces the last residue.
