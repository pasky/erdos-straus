# FAN — early exits from an opposite-diagonal chain

## §0

Result: (§3) At every sufficiently large hard prime a signed active fan can have `exp(Ω(log p/log log p))` distinct defects covering all eligible classes on an actual `M|W`, `log M≍√log p`; (§4) at relative density one **no** superpolylogarithmically rich fan anywhere pays (2); (§2) at relative density one **no site** on any full CRT schedule of z121 PIVOT §7's dyadic-band shape (4) pays even with both cuts and `≤⌊(log log log X)²/20⌋` extra maps.

Label: PROVED (§§1–2 elementary divisor moments, Chebyshev and Mertens; fixed-AP PNT for density; §3 relative to Burgess's least nonresidue bound, fixed-AP PNT, van der Corput and Erdős–Turán, activation relative to [REM §4](../z121/REM.md); §4 elementary and Mertens). Nonvacuity of the scheduled sources relative to [PIVOT §7](../z121/PIVOT.md), with the dependencies and two sign options there. All asymptotic; no effective range claimed.

Scope: §2 treats all adaptive choices within the particular construction, **not** arbitrary paths obeying its reset. Its extra depth is `o(J)`, so it misses long paths after early departures. Replacing the dyadic prime bands by `[H^E,H^((1+ε)E)]` for fixed `ε>0` defeats the count in (5). §3 has `W≍p^.499`, not congruence control on all of W. §4's arbitrary-t upper bound is for II in (3) and I on an eligible diagonal; its extra-steps version uses a size bound on the initial t. No exclusion of small fans or fresh products, no conclusion that ES fails, no proof of ES at a prescribed prime.

Review: Cross-model Opus [REVIEW_FAN_OPUS](../../data/z122/xreview/REVIEW_FAN_OPUS.md) at `e9354b615`, ACCEPT-WITH-FIXES on `d990c4078` §§1–2 (algebra, adaptive CRT, Hölder, incidence and union bound, small replay; PIVOT supply taken as cited). F1–6 applied and confirmed. [Supplement S1](../../data/z122/xreview/REVIEW_FAN_OPUS.md) at `dd3a1840c`, ACCEPT-WITH-FIXES on `467da94f4` §§3–4 (line-by-line algebra and estimates, small replays of the fan and both cuts, §4 bridge; activation and standard inputs taken as cited; priority unchecked). G1–5 applied.

**Round two (§§5–7, after `ec359c309`).** Result: Pre-paying prescribed parts of both Type I levels leaves exactly the classical tied-modulus test (12). At each sufficiently large hard p, for every fixed `0<β≤1/2` one can do this with `b≍p^β`, `4|g`, and squarefree rough residual s (§6). In a second range (small W, large b) s is prime; there are also nearby lifts with both entire levels split (§7). Label: PROVED unconditionally for the §5 algebra; §§6–7 relative to reciprocity, van der Corput, Erdős–Turán, lower fundamental lemma, Mertens, divisor bound, Weil–Estermann, quadratic Gauss sums and elementary ideal factorization, with Dirichlet GRH used only for the size of q and §7's primes s and A ([z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed). Scope: the two ranges differ; the nearby split lifts need not be the centered lift. No solution forced, no effective range. Heuristic only: expected payments tend to zero in both prescribed families (§7 end).

Review (round two): Cross-model Opus [REVIEW_FAN_OPUSC](../../data/z122/xreview/REVIEW_FAN_OPUSC.md) at `bfc478e66`, ACCEPT-WITH-FIXES on `1a422b1d5` (diff from `ec359c309`, §0 and §§5–7 only). Algebra, exponent and sieve checks, Fourier derivation, exact example and 234-instance replay; identified missing mod-4 pins in both existence proofs. Standard inputs taken as cited; no asymptotic replay, independent LIULIFT comparison or priority check. R1–5 applied below; supplement S1 (`622cf4e0c`) ACCEPT on `4c2716a54` for the corrected locations, including a 200-prime replay of §7, not an all-roots sweep.

Triage: BARRIER-SCOPED (§§1–2,4); NULL (§§5–7: re-encoding of Type I with pre-paid factors, ends at B2; WAVES only). §3 construction also WAVES only.

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The signed source is unavailable: §§3,5–7 use a least nonresidue. The II cut below requires a diagonal of negative Jacobi sign by [Z57_BFII §2](../../Z57_BFII.md); no unconditional positivity is inferred from a sign.|
|F2 numerator 8|The II multiplier in §2 need not be even. In §5 the charge q is odd and `q b W` odd, so halving does not work. No universal successes at 131 or 241.|
|F3 composite zeros|The count discards primality only for upper bounds. §§5–7 use a prime and its quadratic character. No implication at 4545.|
|F4 restricted zeros|Neither the ★ line, a López line, nor a prime diagonal is required. The round-two exit lies on the q-charge I line and is not asserted to exist, in particular not at 3361 ([z84 GEOM_LATTICE §12](../z84/GEOM_LATTICE.md)).|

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

## 5. Round two — choose the two levels together

**Notation resets for §§5–7.** X,Y are inventories; m,H the ordinary and inverse levels; W the ordinary cofactor; D a product of prescribed factors; J an error. The symbols v,A,R in §7 are local to the norm calculation. Here q is the least nonresidue at the prescribed large hard prime p, **not** a diagonal.

The algebra in this section is unconditional. The size `q≪log² p` from Dirichlet GRH is used for the constructions in §§6–7, not for the dictionary. We use the Type I charge `C=q` (not necessarily exact gcd after primitive normalization), release the eligibility of §1, and retain `4|g`. The new m is the offset on the **b** side, not the g side at the end of §4. The criterion (12) is classical: [GEOM_LATTICE §2, Theorem 1 (I.b)/(I.d)](../z84/GEOM_LATTICE.md) with `e=q` and its `j=W`; see also [LIULIFT §1](../z120/LIULIFT.md). We pre-pay the d₂ part of m and d₁ part of the complementary level H, without requiring the old diagonal eligibility, a shared multiplier or a prefix.

Take coprime odd `d₁,d₂>1`, `D=d₁d₂`, `(D,pq)=1`. Prescribe any root `z mod D` of `4qz²≡−1`. For the power bands below such data exist: use powers of `4q+1,36q+1` (coprime since their common divisor divides 8), lifting the simple roots 1 and 3. Their bases are polylogarithmic. Take positive `b≡z mod D`, `(b,2pq)=1`, and W with

    W≡−pb mod 4d₂,     m=4qbW−p=d₂ s>0,     (s,pD)=1,     8m d₁<b.      (9)

Then m is forced to be the **first** positive offset for `qb`. Match the other side by choosing H nearest `F/m` on the progression

    F=4qb²+1,        pH≡−1 mod 16qb,         H≡0 mod d₁,
    g=(pH+1)/(4qb),   J=WH−g−b=(mH−F)/(4qb).                           (10)

This works because the two independent congruences leave a progression of step `16qbd₁<F/(2m)`. In §§6–7 we will have `m d₁=o(b)`. The labels are positive and `4|g`. In particular

    X=(p+m)/4=qbW,     Y=(pH+1)/4=qbg,
    d₂ | pb+W,        d₁ | b+g,          (bg/p)=−1.                     (11)

For the d₁ test reduce `4qbg≡1≡−4qb²` there. The last symbol follows from `4qbg≡1 mod p`. We have simultaneous partial alignment on **two actual inventories**, at exactly the same p, b and q. Both levels m,H have Jacobi symbol `(-q/·)=+1`: the character on odd units is defined modulo `4q` and m,H are `−p,−1/p` there.

**Centered error and the actual exit.** By (9)–(11), `J≡0 mod 4D`: use `WH≡b mod 4`, `4|g`, and `D|mH,F`. On (10) the integer `j=J/(4D)` runs in one progression of step s, so `|j|<s/2` by centering and oddness. In particular `|J|<2d₁m<b/4` and `H>b`. At these data

    H | b+g   ⇔   j=0   ⇔   s | F   ⇔   s | p²+4q W².                (12)

Indeed `mH−F=16qbD j` with `(s,16qbD)=1`; multiply F by `4qW²` modulo s for the last test. Here `(W,s)=1` since `p∤s`. The first equivalence uses `|J|<H`. More precisely

    4/p − 1/(qbW) − 1/(qgW) − 1/(pqbg) = J/(qbgW).

So a zero pays without any additional parity, coprimality or size test. The outstanding condition is on an integer j in a **single centered interval**, not a prescribed Chinese remainder of a free integer: at nonzero j one cannot vary H in (10) to make it zero for the same `b,W`.

**Arithmetic examples (direct checks, not the asymptotic ranges).** For `(q,d₁,d₂,z,W,m,s)=(11,3,5,11,9,155,31)`, two rows `(p,b,H,g,j)` are

    1501081    3791    4079703    36713536      0
    1667401    4211    4101351    36908728    −13

Both p are 1 modulo 840 and 9 modulo 16, `(p/11)=−1`. Trial division through 1300 checks primality of both inputs and both `H/3`; direct substitution checks (9)–(11) with `|j|<31/2`. Both entire levels split as in §7 below. The first is a true payment outside the eligible I test (`p≢1 mod 4g`); in the second `p²+4qW²≡15 mod 31`. This is a miss of that pair only.

## 6. Modest b, no prescribed prime band in its factors

**Theorem.** Fix `0<β≤1/2`. There exist `η,c>0` depending only on β such that, for every sufficiently large hard prime p, for **any** data as in §5 with `p^η≤d_i≤p^(2η)`, (9)–(11) hold with

    p^β<b≤2p^β,     b p^(−20η)<m<2b p^(−20η),
    b,s squarefree, all their prime factors >p^c.                     (13)

There are `≫_β p^(β−35η)` different b. Thus (12) still tests a divisor class of one integer at the nonresidue charge q, with a bounded number of distinct residual primes, while `H` has the prescribed d₁ part paid and `|J|/b≪p^(−18η)`. This is not a lower bound for payments: the extra constraints on `X,Y` cost more than the small **relative** discrepancy saves in the heuristic at the end of §7. No sign is imposed on the nonzero discrepancy. The construction is at each p, not an average over p.

**Proof.** Write `P=p^β`. Fix b in one residue modulo `L₀=4qD²`, extending `z mod D` by any lift prime to `2q`. This fixes b modulo **4** as well as modulo `d₂D`. Fix `W mod L₁=4d₂D` extending `W≡−pb mod 4d₂` so that `s=(4qbW−p)/d₂` is coprime to D. This is possible since varying W in steps `4d₂` changes s in steps `16qb`, a unit mod D. These tests are preserved for all b in the chosen class. Use `W=⌈p/(4qb)⌉` and put `I=(p^(−20η)/(4q),2p^(−20η)/(4q))`. We seek `W−p/(4qb)∈I`.

For `l≤p^(100η)`, `(l,2qD)=1`, prescribe any pair of extra residues of b and W modulo l. With U the resulting W class modulo `L₁l`, the test is

    {(U−p/(4qb))/(L₁l)} ∈ I/(L₁l),    b in one class mod L₀l.

The count is

    T/l² + O(P p^(−500η)),         T=P |I|/(L₀L₁) ≥ p^(β−34η−o(1)).      (14)

Here and in this proof choose η sufficiently small in terms of β. For detail, put `k=⌈(1−β)/β⌉+1≥2`, `θ=kβ−(1−β)∈[β,2β)`. In progression-index coordinates of length `N≍P/(L₀l)` the kth derivative of the phase, before frequencies, has constant sign and magnitude

    ≍ p/(q P L₁ l N^k)=p^(−θ+O_k(η)+o(1)).

Choose `σ=min(θ,2β−θ)/(100(k+1))` **before** η. For each frequency through `⌊p^σ⌋` difference `k−2` times with every positive shift at most `⌊p^σ⌋`. By integration the second derivative has magnitude comparable on its interval to the old kth derivative times the frequency and shifts. It thus lies between `p^(−2β+20σ)` and `p^(−20σ)` for small η and large p; the relative shortening is negligible. The normalized second derivative bound `O(√λ+1/(N√λ))` is `O(p^(−8σ))`. Repeated van der Corput (`|average|²≪p^(−σ)+max |differenced average|` per step) and Erdős–Turán give discrepancy `O(p^(−σ/2^k))`, covering `k=2` also. Taking `500η<σ/2^k` and `500η<β` proves (14) including rounding.

For a prime `l∤2qD`, `l|bs` on exactly `2l−1` pairs of residues: b zero, or b nonzero and `4qbW=p mod l` (our primes are below p). Apply the lower fundamental lemma to exclude these primes through `p^c` at level `p^(100η)` with c sufficiently small. The dimension-two product is `≫1/log² p` by Mertens since each local surviving proportion is `(1−1/l)²`; for squarefree products the errors in (14) sum to `≪P p^(−200η)` even counting `l²` classes per modulus l. This leaves `≫T/log² p` choices. The excluded support is harmless: b avoids `2qD`, s avoids it by (9) and `m≡−p mod4q`.

For squares of primes in `(p^c,p^(50η)]` use (14) at their squares, now with at most twice the modulus many classes (b zero, or W uniquely prescribed at a unit b). The cost is `O(T p^(−c)+P p^(−200η))`. Larger squares cost `≪P p^(−50η+o(1))` by counting multiples up to `4P` in b and s; each s permits `p^o(1)` b by `b|p+d₂s`. The claimed supply follows. ∎

## 7. A single residual prime with both split levels (different scale)

**Theorem.** In §5 take `p^.001≤d_i≤p^.002` with the same root hypothesis. Now put the modest factor on **W**: `W≍p^.03`. One can make `s` prime in `[p^.10,2p^.10]`, with `b=p^(.97+o(1))`, and so arrange (9)–(12) with **one** remaining prime test. Additionally at the same `b,W,m` there are `>p^.8` distinct positive lifts `H=d₁ h` on the progression of (10) satisfying

    |WH−g−b| ≪ b p^(−κ),    h squarefree, (h,D s)=1,
    all primes of h above p^κ and split in ℚ(√−q),                       (15)

for some absolute `κ>0`. All primes of **m and H** are then split, with the two prescribed roots still paid in (11). The centered H need not be among (15); (12) concerns that centered H only. No claims of many different ES solutions from varying the lift. Compare [LIULIFT §10 G](../z120/LIULIFT.md), which forces an actual marked prime on the ordinary side with a rough split *product* remaining there. Here we reverse the order to choose that ordinary residual itself prime and then approach the inverse match. We give the norm count for this box, adapting the argument of LIULIFT §10.2.

**The ordinary label.** Extend z to an odd `z' mod 4qD` prime to q. Choose any `p^.03≤W≤2p^.03` satisfying

    W≡−p z' mod 4d₂,       W≡−2p z' mod d₁,       W≡1 mod q.

These are compatible unit classes and the modulus is `≤p^(.004+o(1))`. Require

    p+d₂s ≡ 4qW z' mod 16q²WD.

This is one unit class for s modulo `16q²W d₁`: compatibility at d₂ uses the prescribed root and the first W condition; at d₁ the right side is `2p`, and at primes of `2qW` it is zero. Its modulus `≤p^(.032+o(1))` is below the square-root range at the requested s. The Dirichlet GRH prime number theorem in progressions (error `O(√x log²(2xM))` in the von Mangoldt sum for modulus M, subtract prime powers) gives a prime s in the band. Now `b=(p+d₂s)/(4qW)` is as claimed and `b≡z' mod 4qD`. In particular `W≡−pb mod 4d₂`, including the mod-4 pin needed for `4|J`, so (9) holds. The sign `(-q/m)=1` of §5 and splitting on d₂ imply `(-q/s)=1`. In particular (12) asks whether the actual b lands on one of the two allowed roots, not just whether either root exists.

**The other label.** Set `h₀=F/(m d₁)` so `p^(1.836−o(1))≤h₀≤p^(1.838+o(1))`. Let `v=−1/(p d₁) mod 16qb`. Then `(-q/v)=1` as d₁ is split. Choose a prime `A≡v mod 16q` of polylogarithmic size by the same GRH estimate, for instance in a dyad at `log^8 p`. Choose `|B|≤A` with `B²≡−q mod A`, and put

    R(x,y)=A x²+2B xy+((B²+q)/A)y².

This primitive form has determinant q and polylogarithmic coefficients. Impose `(x,y)≡(1,0) mod 16q`; we need `R(x,y)≡v mod b` as well. Choose a small constant c by the sieve below, then `0<κ<min(c/4,.001)`. Take a square box of side `V=√h₀ p^(−κ)/(log p)^30` at `(√(h₀/A),0)`. Its values satisfy `R=h₀(1+O(p^(−κ)))`. This is a relative approximation to the actual complementary level, giving the first inequality of (15).

Here are details on the simultaneous arithmetic constraints. Modulo odd b prime to q the unit-level set `R=v` has size `b∏_{l|b}(1−(-q/l)/l)=b^(1+o(1))` (product over primes: the split or nonsplit norm count modulo l and smooth lifting). Its unnormalized Fourier coefficients at `(i,j)` are

    ≪ b^(.5+o(1)) gcd(b,i,j)^(.5).

Indeed use CRT on prime powers, diagonalize the nonsingular form there, and enforce the unit level by additive orthogonality. At `l^a` the additive parameter of exact valuation e gives zero unless `l^e|i,j`; after dividing by `l^e` the two Gauss sums cancel the quadratic characters in the unit parameter, leaving after normalization a Kloosterman sum modulo `l^(a−e)` with unit linear coefficient `−v` and prefactor of magnitude `l^e`. Weil–Estermann and summing e give the bound, including the zero parameter at the zero frequency.

For squarefree `k≤p^.02` prime to `2qb`, impose `k|R`. The vector count is

    M₀ ∏_{l|k} ρ(l) + O(k^(1+o(1)) b^(.5+o(1))),
    M₀=(V/(16q))² · #{R=v mod b}/b²,
    ρ(l)=(2l−1)/l² or 1/l² according as (−q/l)=+1 or −1.

Indeed the split lines or anisotropic zero give `k²∏ρ(l)≤k·2^ω(k)` pairs. On each resulting progression of step `16qk` in each coordinate, completion modulo b gives the stated error per pair without the k factor. For clarity, interval coefficients normalized by b have absolute sum on nonzero frequencies divisible by any `e|b` bounded by `O(log(2b)/e)` by the geometric series; the zero coefficient is at most 1 since `V<b`. Summing the two-dimensional nonzero frequencies with the gcd weight costs `b^o(1)` by summing `√e/e` over divisors. The step is a unit mod b and the zero-mode rounding error per pair is `O(1)`.

Here `M₀=h₀ p^(−2κ+o(1))/b ≥ p^(.864−o(1))`. The errors through the stated level sum to `≤p^(.525+o(1))`. Thus the lower fundamental lemma in dimension at most two (`ρ(l)≤2/l`, Mertens) leaves `≫M₀/log² p` vectors avoiding primes through `p^c` for sufficiently small absolute c; the support of `2qb` was already excluded. Each value costs `p^o(1)` vectors: `A R=(Ax+By)²+q y²` and there are at most `τ(AR)` ideals of the indicated norm in the maximal order, with at most six generators per principal ideal.

For the remaining values count square divisors `l²` for primes `p^c<l≤h₀^(1/3)` by the progression mod `16qb`, costing `O(h₀/(b p^c)+h₀^(1/3))`. Above this cutoff write `R=n l²`, `n≤2h₀^(1/3)`. For each such n the unit square-root test modulo `16qb` leaves `p^o(1)` classes of l, costing in total `≪p^o(1)(h₀^(1/3)+h₀^(2/3)/b)`. Both losses are power smaller than `M₀`. Exclude primes dividing `D s` above `p^c` by the same progression estimate (`O(h₀/(b p^c)+1)` per prime). Each remaining h is squarefree; the form would require an inert factor to divide both coordinates, so all primes are split. This proves (15). ∎

**What is still missing at the prescribed p.** In §6 the j-test still occupies one point out of s. In §7 each allowed W gives many choices of s, but for **fixed W** the integer `p²+4q W²` is fixed. A divisor s of that integer in the class `−p/d₂ mod 4qW` is exactly the tied-modulus event B2. Neither a progression theorem nor the sieve constructing the candidates supplies that incidence.

**Heuristic only (not a bound on payments).** Even before the roughness restrictions, the following uniform-residue estimates predict `o(1)` payments in either prescribed family. They are for fixed prescribed data at each p, also allowing a polylogarithmic list of choices, **not** a union over all possible d-data.

* In §6, pooling lifts of the prescribed classes suggests about `P p^(−20η)/(16q D d₂)` candidates: b costs `1/D`, W costs `1/(4d₂)` and the rounding window `p^(−20η)/(4q)`. With `s≍P p^(−20η)/d₂`, even allowing a heuristic `2^ω(s)/s` for root choices gives `p^(−2η+o(1))` or less. Pre-paying the factors saves d₂ in the residual test but costs `D d₂` in the candidate population.
* In §7 there are about `p^.03/(4qD)` choices of W. Treating prime divisors in the s-band as uniform in unit classes modulo `16q²W d₁` gives at most `p^o(1)/(W d₁)` per W on that model, hence a total `p^o(1)/(D d₁)≤p^(−.003+o(1))`. The extra inverse lifts do not change the prime test.

Thus the candidate counts alone do not suggest a pointwise proof even heuristically. Ordinary ES remains open.
