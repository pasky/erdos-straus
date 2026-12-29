# DUAL — eliminating the other Jacobi tests on profiled complementary labels

## §0

Result: At fixed sufficiently large hard p, for each `1≤s≤log p`, on the profile `ω_M(4bs−1)≤.551 log₂p`, the exceptional b where the single product bit might not suffice for sign compatibility cost `≪L^{−D(.55)−.11}` in normalized DENSE weight. No profile of b is required.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), its classical prime-character estimate, Mertens, Stirling, CRT, Bonferroni, reciprocity, Hensel and [FLIP](FLIP.md) §3.1 F-only moment at `56f6ae5e3` (using only ordinary prime upper bounds and CRT for that moment). No effective onset or priority claim.

Scope: Sign compatibility at a complementary label, not a negative bit on arrivals, a short root, a second strict drop or ES. Counts auxiliary b at fixed p; a bound on pairs is not a simultaneous rank result at every s for a single b.

Review: none.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative unit bit at a square. Rank alone does not supply one.|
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

In particular the bound is at the same weight as DENSE. To apply it one still needs many **negative** low-profile labels at actual arrivals, and a short-root argument at a compatible label. Neither follows from (4). A successful second transfer would remain a partial payment between selected levels, not a descent to debt one.
