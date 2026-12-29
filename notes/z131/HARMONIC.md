# HARMONIC — removing repeats of one correction at a terminal debt

## §0

Result: At every sufficiently large hard prime the two-drop supply can retain `≥X L^{κ−.0003}` **distinct (terminal debt, correction) pairs**, `κ>.005` as in COSINE §5. In a thinning of its incidence problem only collisions of **different** corrections, necessarily with disjoint large prime supports of the labels, remain to force a third drop. The key estimate is a summable `g^{−4/3}` bound for three short divisors in one common unit class (§2).

Label: PROVED relative to [COSINE](COSINE.md) §§1–3,5 at `daab2c924` and the inputs there, in particular [CORREL](CORREL.md) §§1,5,6 (also `48288297a`), Hughes arXiv:2612.15815v1 **as adapted there**, and Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens, CRT and elementary estimates. §2 does not use any of the analytic inputs. The third drop in §4 is CONDITIONAL on (6) below as well. §5 separately verifies (6) with an exceptional count, PROVED relative to Mertens and elementary CRT/profile estimates. No effective onset.

Result (§6, PROVED rel. the same profile and GRH inputs): At fixed p, **even allowing the correction to be chosen again** from the allowed columns, no preselected collection of `exp(L^.515)` correction values can serve a positive fraction of the actual pairs in §3. Even allowing the multiplier choice too, `exp(L^.024)` values miss almost all the actual b there.

Scope: At fixed p; the debt minimizes over both types, all lifts and all credits at each **selected** level, not over levels. We do not obtain inverse-log density of the debts alone or an ES conclusion. Not an estimate on every collision in the unthinned population of COSINE §5.

Review: none.

Triage: NULL for STATUS (pointwise partial descent); §6 BARRIER-SCOPED for limiting the collection of corrections.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime 3 mod 4 at launch or negative bit at a unit square.|
|F2 numerator eight|The square coefficient 4 and label `4bs−1` give the lift and product parity. No even-factor condition or claim at 131,241.|
|F3 composites|Primality in gcd and character projections. No prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling in §§1–4,6, even near squares, fixes p. §5 averages p to price the congruence cost only. The large counts are of unpaid minima. In the collision estimate the residue class is tied to the divisor, but we need only **upper** bounds; the final tied-divisor payment remains open.

## 1. Statement

For p prime in the six Mordell classes take `L=log p`, `w=log L`, `X=p^.05`, `Y=X L^−.0002`, `V=(Y,2Y)`. At a direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. Minimize the debt for

    T=1 or p,    G|x,    u>0,    k|T+4Gu²,    d=(u,x/G),    credit Gd,    debt u/d.

Use the joint profile and parameters selected in COSINE §§2–3, with `D₀=1`, `L^σ/2<s≤L^σ` and `κ=σ−D_τ(ρ)−β>.005` as in its §5. Write

    n=4bs−1,   F_g(c)=c²+4pg,   H₀=exp(w^{3/2}),   G_* = exp(w L^.599).

Consider the triples `(b,s,g)` counted at `c∈V` in COSINE §5: in particular `X<b<2X`, `g|b` squarefree, `g≤G_*`, `n|F_g(c)`, and thus `n≡−1 mod 4g`. We may select one g and one c per retained `(b,s)` to give `≥X L^{κ−.0003}` **different pairs `(c,g)`**, all with `g≥H₀`. Each comes from three Type II lifts attaining the unrestricted minima with respective (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4b,    Y<c<2Y.                     (1)

The first two lifts are those of DENSE §1; at the last, `G=g, u=(bs/g)c, k=(p+4gu²)/n`. This adds a multiplicity conclusion to the supply, not a third drop. In fact (1) is still at scale `p^(.05+o(1))`.

## 2. Three equal residues

For each integer `H₀≤g≤G_*` count ordered triples of **distinct** positive odd divisors `A₁,A₂,A₃` of `F_g(c)` such that

    A_i ≤ X^.1,     ω(A_i) ≤ 2w,    A₁≡A₂≡A₃ mod g,    (A₁,g)=1.     (2)

Here ω counts distinct prime factors. These triples, summed over all integers `c∈V`, number

    ≪ X L^{12} g^{−4/3}.                                              (3)

No profile, split prime or orientation hypothesis is needed. The unit class in (2) is **not** fixed in advance.

**Proof.** Write, with `{i,j,k}={1,2,3}`,

    A_i = B x_i y_j y_k,       [A₁,A₂,A₃] = B ∏ x_i y_i.

Here brackets mean lcm. Put each prime-power layer into B if common to all, into `x_i` if only in `A_i`, into `y_i` if only missing from `A_i`. Thus `(x_i,y_i)=1`, even when the A's have repeated prime factors. All these integers are units mod g and the three positive rational numbers `x_i/y_i` are distinct but equal modulo g. By CRT, for fixed A's with lcm D the number of c is at most

    2^{6w}(Y/D+1) ≪ X L^{6 log 2}/D.

Indeed `D≤X^.3<p` and the local roots are simple at odd primes outside pg. Thus B costs only `O(L)` in harmonic weight. For the other six variables take dyads `X_i≤x_i<2X_i`, `Y_i≤y_i<2Y_i` starting at 1, and put `Z_i=X_i Y_i`.

In one such box the number of coprime pairs with `x_i/y_i` in a given unit class modulo g is `O(1+Z_i/g)`. The real fractions are distinct, spaced by at least `g/(4Y_i²)` by their nonzero determinant and in an interval of length `O(X_i/Y_i)`. Hence each constrained box costs `O(1/Z_i+1/g)` in harmonic weight. Take the box of **smallest area free** to determine the class.

For feasible boxes, every pair has `Z_i Z_j≫g` by the determinant bound. Moreover `Z₁ Z₂ Z₃≫g²`: order the three fractions decreasingly, say in order 1,2,3, so `x₁y₂≥g` and `x₂y₃≥g`. Thus the product of the two larger areas is `≫g^{4/3}`. Even truncating those areas at g preserves this lower bound, since the middle area is `≫g^{1/2}`. The two constrained boxes together therefore cost `O(g^{−4/3})`. Sum over `O(L⁶)` dyad choices and restore B. This gives (3) since `7+6 log 2<12`. ∎

## 3. Thinning the actual supply

**A large correction is available.** Use the actual arrivals in COSINE §3 with s in the dyad of §1, as in COSINE §5. There are `≥X L^{κ−.0002}` pairs `(b,s)` available there with the following minor extra restriction:

    ω(n) = (ρ+o(1)) w.

Indeed in the Boolean test of CORREL §1 require **no** primes of `P₀` outside COSINE's `M=[L²⁰,exp(L^τ)]`, in addition to the stated exact count inside. Here `τ=1−10⁻⁷` and the fixed marked bands are inside M eventually. This costs just `L^{−10⁻⁷+o(1)}` extra in the independent probability by Mertens, as in CORREL §5 (4a); the primes outside the entire tested range contribute `o(w)` except on `O(X L^−2)` b there. Thus COSINE's lower count `2J L^{−D_τ(ρ)−.00005}` of negative bits before rank deletion still holds (`J` the dyad size), with the exceptional fraction still `o(L^−β)` by its (5). Rank-failure, square and spacing deletions are unchanged: their upper bounds need only the exact count in M, not the extra restriction.

Retain `⌊L^{σ−D_τ(ρ)−.0001}⌋` surviving multipliers at each of `≥X L^−β` such b; this still gives the stated pair lower bound. The number of squarefree correcting products of the `vw` allowed primes of b is then `2^{vw−ω(n)+1}` by full rank and the negative bit, so at least `L^.0004` by `(v−ρ) log 2≥.0005` in COSINE (5). At most `L^{o(1)}` choices can have product below `H₀`: each prime exceeds `L²⁰`, so at most `√w/20` primes can occur. We can select `g≥H₀`; COSINE's use of COVER is uniform for this choice. Select one c per pair as there. This gives (1).

**Few possible large parts.** Put `Z=X^{1/(1000w)}`, `t=⌊w/√(log w)⌋` and split `n=A Q` with A containing all powers of the primes `≤Z`. Except on `O(X L^−20)` integers `1≤n≤8XL`, we have

    A≤X^.1,     #{r>Z prime : r|Q}≤t,     #{r≤L prime : r|n+1}≤t.   (4)

For the first bound take `a=1/log Z`. The mean of `A^a` over these n is at most

    ∏_{r≤Z prime} (1−r⁻¹)/(1−r^{a−1}) ≪ 1.

Expand in nonnegative divisibility weights `r^{aj}−r^{a(j−1)}` at `r^j`; the logarithm of the product is `O(∑_{r≤Z} a(log r)/r)=O(1)` by Mertens. Markov at `X^{.1a}=L^{100}` suffices. For each of the other counts sum divisibility by products of t distinct primes; both ranges (`Z<r≤8XL`, `r≤L`) have reciprocal mass `O(log w)`. Counting n or `n+1` in an initial interval therefore costs proportion `O((C log w)^t/t!)`, smaller than any fixed inverse log power. Each discarded n costs at most L selected pairs, since s determines b.

For fixed `c,g` the number of possible Q in (4) is `L^{o(1)}`. In fact `Q|F_g(c)≤X²²`, whose prime factors above Z have total multiplicity at most `22000w`. Choose at most t of these primes and positive exponents of sum `≤22000w`; the number is at most

    ∑_{j≤t} binom(⌈22000w⌉,j)² = exp(o(w)).

Similarly for fixed n the number of possible s is `L^{o(1)}`: it divides `n+1`, is `≤L`, has at most t available primes by (4), and total multiplicity at most `w/log 2`. The number of exponent vectors is at most `binom(t+⌊w/log 2⌋,t)`.

**Completing the count.** For fixed `c,g,Q`, each surviving n has A in the **same unit class** `−Q⁻¹ mod g`. Also `ω(A)≤ω(n)≤2w`. If three or more A occur, charge their number to the number of ordered distinct triples (2). The possible repeated Q and s costs are `L^{o(1)}` as just proved. By (3), summed over g, all these groups together cost at most

    ≪ X L^{12+o(1)} H₀^{−1/3} = O(X L^−20)                          (5)

selected pairs. Delete them. Now each `(c,g)` has at most `L^{o(1)}` pairs remaining, proving the count in §1. ∎

## 4. What still has to collide

From the survivors keep one representative per `(c,g)`. Write `R(c)` for the number of distinct corrections represented at c. For two surviving representatives at one c, with `g₁≠g₂`, necessarily

    gcd(n₁,n₂) | g₁−g₂.

Indeed subtract their dividends, and each label is prime to `4p`. Thus in particular the large parts `Q₁,Q₂` are coprime since `Z>G_*` eventually. Also `n₁≠n₂` since each is larger than `G_*`. The same-g problem of §2 no longer arises.

For example a sufficient remaining estimate, for **some** such choice of the representatives at each p, is

    ∑_{c∈V} R(c)(R(c)−1) ≪ X L^{2κ+.16}.                             (6)

Indeed COSINE §5 gives a set of `O(X L^−.163)` exceptions to the next whole-debt strict transfer. By Cauchy–Schwarz the represented mass on these exceptions is at most their size plus `O(X L^{κ−.0015})`, smaller than §1's lower bound. This uses the same exponents as its (8), but only on the indicated thinned set and **different** corrections. Under (6) we would therefore get the third move, not debt one.

I have no estimate (6). In particular the disjointness of the large prime supports is not a CRT saving on c: a single unrestricted label already exceeds the length of V, and when the corrections differ the divisors are of *different* integers. For a common correction the short-divisor cost (5) exploited three equal residues **after** fixing Q. Distinct corrections cannot use that common large part. No bound here allows summing the remaining corrections by harmonic weight on the exceptional set.

## 5. Calibration with p averaged: even shared label factors fit

On any interval of length `T=P^.11` in `[P,2P]`, except for `O(T/(log P)^{1.07})` primes p, (6) holds even counting **all ordered pairs with different g** in COSINE §5's unthinned μ at c. This is an absolute exceptional count, simultaneous for all its eligible joint profiles. It is not a chain record: see [SIGN](../z129/SIGN.md) §5 for much longer chains with p varying. The point is to test the numerical budget of (6) on the actual congruences, including shared factors, rather than a model of independent endpoints.

**Proof.** Here use `X=P^.05, L=log P, w=log L` for bounds up to constants. Freeze all profile blocks at the interval's left endpoint: each of the fixed finite number of endpoints moves by at most `P^{−.89+o(1)}` across this interval, hence changes at most one prime. Allow `O(1)` changes to all counts, costing `o(1)` in log exponents by continuity. There are only `L^{o(1)}` profiles, as the partition is fixed and counts are `O(w)`. Enlarge b, c to `X<b≤3X, 0<c≤3X` and s to `L^σ/3≤s≤2L^σ`. Use COSINE §§2–3 notation, in particular `t=.599, τ=1−10⁻⁷, ℓ=log 2, d=D_t(v), I=∑h_i D(z_i)`. All correction sizes are `≤G=exp(2w L^.599)`.

Fix both triples, ignoring conditions involving p for the moment, and put `a=(n₁,n₂)`. Necessarily `a|g₁−g₂`, so `a≤G`. For each c the two congruences on p have at most one class modulo `N=n₁ n₂/a`, contributing at most

    ≪ T/N ≍ T a/(X² L^{2σ})                                         (7)

integers. Use (7) for a fixed **exact** gcd before enlarging the b-count to all `a|n₁,n₂`.

* A gcd containing a prime `>L²⁰/2` contributes `≪T X L^−15` in total. Indeed for fixed `g₁≠g₂` and a, each b has `O(X/(a g_i))` choices from `g_i|b_i, a|4b_i s_i−1` (coprimality is necessary). Summing s and c as well costs `≪T X/(a g₁ g₂)`. The sum of `1/a` over such divisors of `|g₁−g₂|` is `≪L^−19`: in the Euler product there are `O(log G)=O(L^.7)` large primes, each costing `O(L^−20)` for nontrivial powers, and the smaller primes together cost `O(w)` by Mertens. Sum over the g's with `∑1/g≪L`.
* Otherwise a is coprime to all profile primes and `∑1/a≪w`. At this a even the crude bound `L` on the correction count per b suffices for two discards. If some `r∈M` divides `n_i` and `F_j=b_j²+4p` (either j), then `c²≡g_i b_j² mod r`, at most two classes per r. There are `O(L)` possible r per pair. If `r∈M` outside N divides both F's, then `b₁≡±b₂ mod r` costs `O(1/r)` beyond `O((X/a)²)` choices, and the p class costs another `O(1/r)` in (7), since `N r≤P^{.10+o(1)}`. Thus the two discards cost `≪T X L^−15` by `∑_{r≥L²⁰/2} r^−2≪L^−20` and (7).

For fixed a with only small prime factors and the two multipliers, count each b in its class from `a|n` (if possible), imposing the b and n profiles. The cost per b is

    ≤ (X/a) L^{−d−D_τ(ρ)+o(1)}.

Indeed the `M′` b-hits and M n-hits are disjoint at each prime, of respective total masses `tw+o(w), τw+o(w)`. Each b allows at most `L^{vℓ+o(1)}` corrections. Now fix these data and c. In (7) retain the two F profiles and require that no M-prime divides p. This multiplies the bound by at most

    L^{−2I−τ+o(1)}.

To check this, omit primes of N (no F-hits left there). In each block the F-hit lists are disjoint by the discards, and each listed prime specifies a nonzero p class. At unlisted primes exclude the union of the three classes `0,−b₁²/4,−b₂²/4`. Its mass over M is `3τw+o(w)` unless `b₁=b₂`, in which case both F-hit lists would be empty, impossible since the selected F profile requires W positive. Otherwise overlaps and omissions at factors of `b₁b₂(b₁²−b₂²)N` cost `o(1)` harmonic mass.

Both profile bounds use the same CRT calculation as COSINE (2): upper Bonferroni to an even order `10⁴ w+O(1)` for the unlisted hits gives the exponential of minus the union mass up to `exp(o(w))` (next term bounded by `(4w)^j/j!` at the omitted order j). The list sums cost the corresponding harmonic masses to the listed counts divided by factorials; apply Stirling. All lists, moduli and residues beyond the initial progression cost `P^{o(1)}` since each uses `O(w)` primes `≤exp(L^τ)`. Thus termwise rounding errors are negligible relative to the estimates: the progression lengths are `≫P^{.05−o(1)}` for b and `≫P^{.01−o(1)}` for p.

Multiplying and summing gives total at most

    T X L^{−τ+2(vℓ−d−I−D_τ(ρ))+o(1)} + O(T X L^−15).

Here `vℓ−d−I−D_τ(ρ) = κ + e + (v−ρ)ℓ + .002 < κ+.043` by COSINE §§2–3 (`e≤.01933+o(1)` and its rounding rule). Markov at `X L^{2κ+.16}` and the profile count give the stated exceptions. ∎

Thus the gcd weight costs only `L^{o(1)}` **in this average**. At a single p, (7) has a rounding error of one per compatible pair and c, not a fraction of order `1/N`. The large-prime disjointness of §4 does not remedy that error.

## 6. A fixed-p obstruction to restricting the corrections

Return to the joint profile of §§1,3. Write `A₀=.01933`, `t=.599`, `ℓ=log 2`; retain `I,d,v,e` from COSINE §2, so `d=D_t(v)`, `β=d+I+e`, `d+e≤A₀+o(1)`. Let Γ be **any** collection of positive integers, allowed to depend on p and on the entire population. Count pairs `(b,s)` in the indicated ranges with the selected b and `F=b²+4p` profiles, and with `n=4bs−1` having `⌊ρw⌋` M-primes, none dividing F. Count a pair if **some** `g∈Γ`, a squarefree product of the M′-primes of b, makes `−pg` a unit square at every M-prime of n. No sign requirement at the other primes, no arrival or root-size test.

* For `|Γ|≤exp(L^.515)` there are `≪X L^{κ−.003}` such pairs. In particular even choosing anew, Γ misses a proportion `1−o(1)` of the pairs actually used in §3, and also of the representatives in §4.
* For `|Γ|≤exp(L^.024)` there are `≪X L^{−β−.002}` such pairs, hence at most this many distinct b even if s is chosen anew in the dyad under the same n profile. This misses a proportion `1−o(1)` even of the distinct b in §4: their number is at least `X L^{−β−.0002}` by §1's pair bound and §3's cap of `L^{σ−D_τ(ρ)−.0001}` selected multipliers per b.

**Proof.** Write `δ=.515` or `.024`, `u=δ+.0001`. Fix s and a candidate g with `j=ω(g)≤vw`. The cost of `g|b` is `1/g`, forcing j of the b-hits. At the other primes the b, n, F lists are disjoint on the counted pairs. The no-other-hit factor remains `L^{−t−2τ+o(1)}` as in COSINE (6): omitted factors of g and possible coincidences of n and F (primes dividing `1+64ps²`) have negligible reciprocal mass. The mass for n in the list numerator, however, is only `τw/2+o(w)` by GRH, since the nonprincipal character of `−pg` has conductor divisible by p and modulus at most `4pG_*`. Use the same estimate from `L²⁰` for the F-hit masses `h_i w+o(w)`. Thus, with `m=⌊ρw⌋`, `m_i=z_i h_i w`, the normalized count at fixed g is at most

    (1/g) L^{−t−2τ+o(1)} (tw)^{vw−j}/(vw−j)! · (τw/2)^m/m! · ∏_i (h_i w)^{m_i}/m_i!.

Here `L^{o(1)}` absorbs uniform `o(w)` errors in each mass. As in §5 the CRT transfer uses upper Bonferroni to an even order `10⁴ w+O(1)` for the unlisted hits (next term bounded by `(4w)^k/k!`), with power-small total rounding costs even summed over g since `G_*=p^{o(1)}`.

For fixed j the sum of `1/g` over the candidates is at most

    ((u+o(1))w)^j/j! + exp(L^δ−L^u).

Indeed above `exp(L^u)` use cardinality, below it use Mertens on the available primes. Convolution over j in the b term replaces `t` by `t+u` in its numerator only. By Stirling and summing s the pair count is at most

    X L^{σ−d−I−D_τ(ρ)−ρℓ+v log(1+u/t)+o(1)}.                       (8)

Compared to exponent κ the saving is `ρℓ−e−v log(1+u/t)`. By COSINE §3's rounding, `ρℓ≥vℓ−e−.00057`. Thus at `u=.5151` the saving is at least

    2D_t(v)+v log(2t/(t+u))−2A₀−.00057+o(1)
    ≥ 2t−√(2t(t+u))−2A₀−.00057+o(1) > .0034+o(1).

Compared instead to `−β`, the saving at `u=.0241` is at least

    D(v)+D_t(v)−v log(1+u/t)−A₀+.002−10⁻⁷+o(1)
    ≥ 1+t−2√(t+u)−A₀+.002−10⁻⁷+o(1) > .0029+o(1),

since `σ=ρℓ−.002`, `ρ≤v<1`, `D_τ(ρ)≥D(v)−10⁻⁷`. Both minima follow by differentiation; the final decimal comparisons follow by squaring. This proves the two bounds. ∎

This explains why a global restriction on g cannot simply erase the cost of summing corrections while retaining this supply. It does **not** preclude a small exceptional subpopulation with a fixed correction, another profile (in particular the nearly full split profile in [THIRD](THIRD.md) §2 at `a6b426195`), or counting a different statistic.
