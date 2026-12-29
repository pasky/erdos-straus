# DUAL — eliminating the other Jacobi tests on profiled complementary labels

## §0

Result: At fixed sufficiently large hard p, for each `1≤s≤log p`, on the profile `ω_M(4bs−1)≤.551 log₂p`, the exceptional b where the single product bit might not suffice for sign compatibility cost `≪L^{−D(.55)−.11}` in normalized DENSE weight. No profile of b is required.

Extension (§5): By changing the launch weight and selecting the label profile adaptively, at every sufficiently large hard prime two successive transfers between unrestricted direct minima can have drop factors `>4L^.58` and `>L^.35/2`, with the last minimum attainable in any prescribed residue class modulo any `D₀≤L^.0005`.

Label: §§1–4 PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character estimate, Mertens, Stirling, CRT, Bonferroni, reciprocity, Hensel and [FLIP](FLIP.md) §3.1 F-only moment at `56f6ae5e3` (using only ordinary prime upper bounds and CRT for that moment). §5 PROVED relative also to [DENSE](DENSE.md) §4 `c86bc08d7`, the counting argument of [COUNT](COUNT.md) §§2–3 `e3bf33684`, the profile theorem of [CORREL](CORREL.md) §§1–5 `032665d07`, [COVER](COVER.md) §§1–3 `d0f247406` and their applicable inputs (including CORREL's adaptation of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1), unrefereed, and [CHARGE](../z129/CHARGE.md) §3); no independent audit here of the determinant estimate. No effective onset or priority claim.

Scope: §§1–4 sign compatibility only, counting auxiliary b at fixed p; a bound on pairs is not a simultaneous rank result at every s for a single b. §5 jointly selected levels, not a minimum over levels, not compact or cumulative, no iteration to debt 1 or ES.

Review: none.

Triage: NULL (partial descent; §5 extension for FRONTIER §7).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative unit bit at a square. Rank alone does not supply one. §5 uses both DENSE's split prime 3 mod 4 and CORREL's prime-conductor twist.|
|F2 numerator eight|The square coefficient 4 and label `4bs−1` give the product parity; no even-factor requirement or prediction at 131,241.|
|F3 composites|Prime p for the sign and GRH projections; no prediction at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

The large counts are of auxiliary choices, not solutions. Even near squares, controlling every quadratic sign does not put a divisor in the final tied residue class. The relevant prior duality is [SIGN](../z129/SIGN.md) §3, [HEIR](../z130/HEIR.md) §§1,3–4. Here the letters are **unplanted**, and unlike the small direct level in FLIP, divisibility of a complementary label by f leaves a long progression of b even at `f≈√n`; we keep the F profile throughout.

## 1. Statement

Let p be prime in the six Mordell classes. Use [DENSE](DENSE.md) §1 at `76f61b8d4`:

    L=log p,   w=log L,   X=p^.05,   τ=1−η,   M=[L²⁰,exp(L^τ)],
    F=b²+4p,   n=4bs−1,   X<b<2X,   B|b,   1≤B,s≤L.

Fix `0<η≤.001`. Use any fixed partition of `[0,τ]` of positive widths `h_i≤.0005`, right-closed except for admitting zero in the first block; block i of M uses `(log log r)/w` in that interval. Write `ω_i` for the number of distinct prime factors in block i, `ω_M=∑ ω_i`, and

    W(b)=max_{y>0} #{P|F : y<P≤2y, P squarefree supported on M,
                            ω_i(P)=⌊α h_i w⌋ for all i}.

Take `α=.60` as in DENSE; the upper bounds below also hold at any fixed `α∈[.5,1]`. Put `ℓ=log 2`, `D_λ(z)=λ−z+z log(z/λ)` for `λ>0,z≥0` (continuous at 0), `D=D₁`.

Take binary Legendre sign columns `(r/l)` with **rows** indexed by all distinct primes `l|n` and **columns** indexed by primes `r∈M` dividing b. Identify sign + with 0. Call `(b,s)` bad if after some deletion of at most `10⁻⁶w` columns the remaining columns fail to span the hyperplane orthogonal to the valuation vector `(v_l(n) mod 2)_l`.

**Theorem.** Uniformly in B,s at sufficiently large p,

    (B/X) ∑_{b : (b,s) bad, ω_M(n)≤.551w} W(b) ≪ L^{−D(.55)−.11}.     (1)

In particular at `B=1, S=⌊L^.36⌋` the exceptional pairs have total W-weight `≪XS L^{−D(.55)−.11}`. More generally, at the exact profiles `ω_M(b)=vw, ω_M(n)=u w`, `0≤v,u≤100`, the normalized bad weight at fixed s is

    ≪ L^{−D_τ(v)−D_τ(u)−(v−u)ℓ + η + .0011 + o(1)} + L^{-2}.       (2)

**Use.** For a nonbad pair, even after the indicated deletion, there exists a squarefree product g of the remaining columns with `−pg` a unit square modulo n **iff** `(n/p)=−1`. Indeed for any odd prime `r|bs` reciprocity gives `(r/n)=(−n/r)=1`; for 2 dividing bs use `n≡7 mod 8`. Thus the columns belong to the stated hyperplane, nonvacuously defined since `n≡3 mod 4` is nonsquare. The target column of `−p` belongs to it exactly when `(−p/n)=−(n/p)=1`. Now use the span and lift the roots to all prime powers. As in HEIR §3, the product bit is necessary even allowing all `g|bs`.

## 2. Paying the W weight

Normalize counts by `B/X`. Write `t_i=ω_i(F)/(h_i w)` and `a_i=⌊α h_i w⌋/(h_i w)`. Omit `W=0`, so that `t_i≥a_i`. We use

    W(b) ≤ L^{.001 + ∑_i h_i D(t_i)}                                 (3)

outside normalized W-cost `O(L^{-2})`. To see this, apply FLIP §3.1's F-only variant with `ε=.001, A₀=100`. It gives the same bound outside normalized **unweighted** mass `O(L^{-100})`, with `∑ h_i D(t_i)` replaced by the maximum over prefixes of

    ∑ h_i [H(t_i,a_i)−1],    H(t,a)=t log t−a log a−(t−a) log(t−a).

This applies directly: the moment uses only `F` at multiples of B and the profiled subsets (no small-direct-level rank assertion). In fact `H(t,a)−1−D(t)=−D(t−a)−D(a)≤0`, proving the exponent comparison. Also the normalized second moment of W is `≤L^{6+o(1)}`: ignore proximity of two profiled divisors, take their lcm `p^{o(1)}`, and count the two or zero roots of F at each prime by CRT. The main terms are bounded by `∏_{r∈M prime}(1+6/r)` since each used prime has three membership choices. The normalized errors are power-small as there are only `p^{o(1)}` ordered pairs and roots. Cauchy–Schwarz converts the exceptional mass as required.

Discard also `ω_M(b)>100w` or `ω_M(F)>100w`. Each costs `O(L^{-100})` before weighting: sum choices of `j=⌊100w⌋` primes, using `(2w)^j/j!` by Mertens and CRT, again with power-small errors. Finally discard b with a common M-prime of n and F. Such r must divide `1+64ps²`, since `4bs≡1 mod r` and `b²≡−4p mod r`. There are `O(L)` such primes, each costing `1/r+O(B/X)` from `r|n`. Their total cost before weighting is `O(L^{-19})`. By the same second moment these discards all fit the additive `O(L^{-2})`. The other pairs of lists b,n,F are automatically disjoint in M.

## 3. Enumerating short obstructions

At a bad pair take a parity of rows annihilating the undeleted columns, different from zero and the valuation vector. It corresponds to a squarefree divisor d of n other than 1 and the squarefree part `∏_{v_l(n) odd} l`. Then

    1<f=min(d,n/d)≤√n,   f nonsquare,   (r/f)=1                     (4)

at all but `≤10⁻⁶w` of the M-primes of b. Indeed if `n/d` were square then d would be the squarefree part, and the symbols agree for d and `n/d` by the product parity. No coprimality between the two factors is used.

Fix `f≤√(8Xs)` odd nonsquare. Require `f|n`, so `(f,4Bs)=1` or there are no choices. This leaves one class modulo `Bf` of normalized cost `1/f+O(B/X)`. At primes `r∈M` dividing f we have an n-hit, not a b-hit, and on the retained set no F-hit. Their total reciprocal mass is `o(1)` uniformly. At every other prime in M, count hits in the four lists

    b positive, b negative       according as r|b and (r/f)=+1 or −1,
    n, F                         according as r|n, r|F respectively.

The respective sums of local probabilities for uniform b mod r, in each block i, are

    h_i w/2+o(w),   h_i w/2+o(w),   h_i w+o(w),   h_i w+o(w).

Indeed the first two partition the `1/r` mass using the nonprincipal character `(·/f)` (an imprimitive character is allowed); the n-hit has mass `1/r`, and the F-hit has mass `(1+(−p/r))/r`. Use Mertens and the GRH log-weighted prime-character error `O(√Y log²(p²Y))` for the two nonprincipal characters of moduli `≤p²`, by partial summation from `L²⁰`. Removing factors of f does not affect the estimates. The union mass is `3τ w+o(w)`, since the only possible overlaps occur at primes of `1+64ps²` and cost `o(1)` in total.

Fix counts `k=vw` for b, `m=u w` for n, `m_i=t_i h_i w` for F and put `j=ω_M(f)`. Necessarily `j≤m`. We claim the normalized count for this f on the retained set is at most

    f⁻¹ L^{−3τ+.0001+o(1)} (τ w/2)^k/k! · (τ w)^{m−j}/(m−j)!
                                       · ∏_i (h_i w)^{m_i}/m_i!    (5)

plus summable power-small errors. Here we retain the **full F profile** even for the largest f.

For details, list the distinct hit primes outside f in their disjoint lists. Multiply their local probabilities and require no other hits outside f. Upper Bonferroni through the next even order after `10⁴ w` on the unlisted primes gives the no-hit factor `≤L^{−3τ+o(1)}` in the independent residue model: the listed primes remove `o(1)` mass, and the first omitted absolute sum is `≤(4w)^a/a!` at that order a, negligible compared with the exponential. For actual b, all expanded terms are ordinary CRT counts with extra modulus `p^{o(1)}` coprime to `Bf`. There are `p^{o(1)}` terms and residue choices per f even summing all lists, since each uses `O(w)` primes `≤exp(L^τ)`, each with boundedly many local hit residues. Rounding costs `O(B/X)` per residue, hence `p^{−.025+o(1)}` in aggregate over all f. These costs stay power-small even after (3) for the retained profiles.

Now sum over ordered lists, dropping distinctness for the upper bounds and dividing by list factorials. For b sum over the positions of at most `10⁻⁶w` negative signs; for `k≤100w` this costs at most `∑_{i≤10⁻⁶w} binom(k,i)≤L^{.0001}` eventually by `binom(k,i)≤(ek/i)^i`. The stated masses give (5), uniformly because all counts are `O(w)` and the block widths are fixed.

For each `0≤j≤m`,

    ∑_{f≤√(8Xs), ω_M(f)=j} 1/f  ≤  L^{η+o(1)} (τ w)^j/j!.

Indeed the harmonic Euler product on primes outside M up to `√(8Xs)` costs `L^{η+o(1)}` by Mertens. Within M, allow all powers at each selected prime for mass `1/(r−1)`, then sum with the factorial. Convolving in j replaces the n term in (5) by `(2τ w)^m/m!`; in particular it costs `2^m`, **not** a full factor L. Stirling now gives unweighted normalized count

    ≤ L^{−D_τ(v)−D_τ(u)−(v−u)ℓ−∑_i h_i D(t_i)+η+.0001+o(1)}

apart from the rounding errors. Multiplying by (3), summing `L^{o(1)}` profiles and restoring exceptions proves (2).

## 4. Margin without any b-profile hypothesis

We have `D_τ(v)+vℓ≥τ/2`, with equality at `v=τ/2`. Also `D_τ(u)≥D(u)−η`, and `D(u)−uℓ` is decreasing through `.551`. Therefore the saving exponent in (2) for `u≤.551`, apart from `o(1)`, is at least

    D(.55) + .5 − .551ℓ − .0006 − 2.5η − .0011 > D(.55) + .11,

using `|log(.55)|<.6` and `ℓ<.694`. Summing the `O(w²)` possible k,m proves (1). ∎

In particular the bound is at the same weight as DENSE. To apply it one still needs many **negative** profiled labels at actual arrivals, and a short-root argument at a compatible label. Neither follows from (4).

## 5. Extension: adapting the exit profile to the incoming debt

This is a quantitative extension of the two-move argument using DENSE, COUNT, CORREL and COVER. We change the DENSE parameter from `.60` to `.85` and use (2), **not** the uniform (1). For b with fewer letters, we can afford fewer primes on the new label: the same b-profile which consumes sign rank improves the weight bound on exceptional sets.

### 5.1. Statement

For p prime in the six Mordell classes and `0<k<p, k≡3 mod 4, x=(p+k)/4`, minimize debt over **all** direct lifts

    T=1 or p,   G|x,   u>0,   k|T+4Gu²,
    d=(u,x/G),   credit=Gd,   debt=u/d.

The credit indicated below belongs to an exhibiting minimizing lift. For Type II (`T=p`) the complementary label is `(p+4Gu²)/k`.

**Theorem.** For all sufficiently large such p, there are at least `X L^{−.30}` distinct `b∈(X,2X)` with three Type II lifts attaining unrestricted minima at their respective levels, with (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4b L^.58,    Y<c<2Y,    Y=X L^{−.35}.   (6)

More precisely the first two levels may be held fixed for each such b. For **every** integer `1≤D₀≤L^.0005` there are at least `L^.21` integers `s≤L^.342` divisible by `D₀` such that, for **every** class modulo `D₀`, at least `L^.0004` different c in that class give the third lift in (6) at complementary label `n=4bs−1` (third levels may vary). The last minimum is still `p^(.05+o(1))`.

### 5.2. Launch and weight budget

Use `B=1, α=.85, 0<η≤.000005`, fixed widths `h_i≤.00001`, and put `Z=L^.58`. Let μ be counts divided by X, ν sums of W divided by X. Use DENSE §4 for the arrivals A with `32ZX<m=Pq=4H−1≤64ZX`, m dividing F; the two levels are `(p+4H²)/t` and `(p+4H²b²)/m` with the prime t of that note. Since `.85τℓ>.589` we have fixed slack for Z. This gives the first two minima in (6), and

    ν(A) ≥ L^{−η−τ D(.85)+o(1)} ≥ L^{−.01188}.                       (7)

Here is the changed COUNT bound. For sets E on one profile `ω_M(b)=vw≤100w`, uniformly if `μ(E)≤L^{−β}`, `0≤β≤1`,

    ν(E) ≪ L^{−1} + L^{.00003 − max{D(v), .04β+.96 D(v)}}.           (8)

Indeed, at the joint profiles `v,(t_i)_i` of §2 the unweighted mass is `≤L^{−D_τ(v)−I+o(1)}`, `I=∑ h_i D(t_i)`. This is COUNT §2 (4), independent of α: require the b and F lists only, with masses `τw+o(w)` and `h_i w+o(w)` respectively and no-hit factor `L^{−2τ+o(1)}`, by the same CRT proof as (5). Use the tails of §2 above and FLIP §3.1 with `ε=.00002, A₀=100`. Now

    H(t,.85)−1 ≤ .96 D(t)             (t≥.85),

since `D(t)−25[D(t−.85)+D(.85)]` is strictly concave, with derivative `log t−25 log(t−.85)` positive and `<.012` at `1.875`, negative at `1.876`, and value `<−.00057` at `1.875`. Apply the tangent at `1.875`. All elementary decimal log inequalities here can be verified with `log y=2∑_{j≥0} z^{2j+1}/(2j+1)`, `z=(y−1)/(y+1)`, 40 terms and tail `≤2|z|^81/(81(1−z²))`. By continuity on the bounded retained profile ranges the rounded entropy satisfies the same inequality up to `o(1)`, also at the lower endpoint. Hence even maximizing over prefixes gives `W≤L^{.00002+.96 I+o(1)}` outside negligible W-cost. The saving before `.00002+o(1)` is at least

    max{β, D_τ(v)+I}−.96 I ≥ max{D_τ(v), .04β+.96D_τ(v)}.

Use `D_τ(v)≥D(v)−η` and sum the `L^{o(1)}` profiles, as in COUNT §3, to get (8).

Discard `D(v)>.012` by (8) and the tail `v>100` of §2. On each remaining profile put

    δ(v)=.30−24D(v),       .012≤δ(v)≤.30,       .849<v<1.16.

By (8), **any** further deletion on profile v of μ-mass `≤L^{−δ(v)}` costs `≪L^{−.01197}` in ν. There are `O(w)` profiles v to consider. Also any set of μ-mass `≤L^{−.30}` across all b has ν-mass `≪L^{−.01195}`, by (8) and the same summation.

### 5.3. Choosing two exponents

On a remaining v choose ρ by rounding **down** to the nearest `.001` the number

    min(1, v+(D(v)−.015)/ℓ),       σ=ρℓ−.352,       γ=ρℓ−.001.

Then `.84≤ρ≤1`, since `vℓ+D(v)` increases for `v>.5` and its value at `.849` exceeds `.845ℓ+.014`. We have `0<σ<.342`, and

    D(v)+(v−ρ)ℓ ≥ .015,        σ−D(ρ) > δ(v)+.0015.                  (9)

For the second inequality the cap `ρ=1` is immediate. Otherwise `D(ρ)≤D(.84)<.014`, and

    ρℓ−D(ρ)−δ(v) ≥ vℓ+25D(v)−.015−.001ℓ−.014−.30 > .3535,

because the minimum of `vℓ+25D(v)` is `25(1−exp(−ℓ/25))≥ℓ−ℓ²/50>.68336`. Only finitely many triples `(ρ,σ,γ)` occur, independently of p.

### 5.4. Simultaneous multipliers and the third lock

Fix a profile v. For each `D₀≤L^.0005` take the multipliers

    S₀={1≤s≤L^σ : D₀|s},       M₀=|S₀| ≍ L^σ/D₀.

Use CORREL §1's profile theorem with its `A=B=1`, **on all b before restricting to v**. Require exactly `⌊ρw⌋−K` prime divisors from its `P₀∩M`, with K the fixed number of marked bands. Impose no condition on `P₀∖M`. The bands are inside M eventually, and the upper endpoint of M is below `X^{1/w²}`. Thus the marked labels have `ω_M(n)=⌊ρw⌋`. As in CORREL §5 (4b), the independent probability is `L^{−D_τ(ρ)+o(1)}` by Mertens and Stirling: reciprocal mass `τw+o(w)`, and collisions in `O(w)` draws negligible since the primes exceed `L¹⁹`. Here `D_τ(ρ)≤D(ρ)−η−log(1−η)<D(ρ)+.00001`. Consequently outside μ-mass

    ≪ M₀^{-1} L^{D(ρ)+.00005}

there are at least `2M₀ L^{−D(ρ)−.0001}` s in the set with `(n/p)=−1` and that profile. Summing exceptional masses over `D₀` costs `≪L^{−σ+D(ρ)+.00105}≤L^{−δ(v)}` eventually by (9). Intersect with profile v and apply (8). Separately delete b for which `r²|n` for some `r∈M` prime and some `s≤L`: the μ-cost is `O(L^{−18})` by summing `1/r²+O(1/X)`, so the ν-cost is `O(L^{−6+o(1)})` by §2.

By (2) at `u=⌊ρw⌋/w`, for each fixed s on this v, bad pairs with the required n-profile have ν-mass

    ≪ L^{−D(ρ)−.0138}.

Indeed `D(u)≥D(ρ)`, `u≤ρ` and the saving beyond `D(ρ)` is at least `.015−3η−.0011+o(1)` by (9). Thus b losing more than `M₀ L^{−D(ρ)−.0001}` s to rank at this profile cost `≪L^{−.0137}` in ν by summing over s and dividing. A union over all `D₀` still costs `≪L^{−.0132}` for this v. For each surviving b and each `D₀` we have at least

    M₀ L^{−D(ρ)−.0001} ≥ L^.21

compatible negative labels, since `σ≥.84ℓ−.352` and `D(ρ)<.014`.

Use COVER §§2–3 at each of the finitely many `(ρ,γ)` with its `A=30,K=2`, including the inverse multipliers of §3. Delete its exceptions, of μ-mass `O(L^{−30})` and negligible ν-cost by §2. All deletions together, summing over v where needed, have ν-cost `O(L^{−.01194})`. By (7) and the last conclusion of §5.2 this leaves at least `X L^{−.30}` distinct arrivals.

At any indicated label choose g by §1, a squarefree product of M-primes of b with `−4pg` square modulo n. We have `(D₀,n)=1` since `D₀|s`. For every prescribed class modulo `D₀`, COVER supplies roots `c²≡−4pg mod n` in that class in every open subinterval of `(Y,2Y)` of length

    D₀ n L^{−γ} ≤ 8X L^{.0005+σ−γ} = 8Y L^{−.0005}.

Packing disjoint intervals gives the asserted multiplicity. For clarity the third lift uses `G=g, d=bs/g, u=dc, k=(p+4gu²)/n`; then `x=bs V` with `nV=p+d c²`, hence `(c,V)=1`, and the credit and debt are `bs,c`. As in COVER §3 the direct level satisfies `k≥p^{.95−o(1)}`, `x/k≤p^{.05+o(1)}`, `gu²≤(bs c)²≤p^{.2+o(1)}` and both left sides of CHARGE §3 (2) are `≤p^{.7+o(1)}`. This locks the exhibited minimum and proves (6). ∎

**Limit.** Class choice permits, for example, the entry prescription of [TWIST](../z130/TWIST.md) §4 at `X′₁=Y` (its modulus has log `O(w^.8(log w)⁴)=o(w)`). It does not force any of the later Jacobi tests. These are selected noncompact transfers; the credit need not retain preceding credits. None reaches debt one.
