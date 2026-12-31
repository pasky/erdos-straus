# STAND — positive linear remainders at one negative static label

## §0

Result: At a prescribed prime with growing least nonresidue ℓ, one negative static label divisible by ℓ admits positive packets with two ordinary remaining numerators `≤ℓ^(1−δ), ≤ℓ^ε`, `δ ≫ ε³`, even requiring a small prescribed factor of the static budget. The corresponding rescaled lattice has a short basis in **both** directions.

Label: PROVED rel. PNT, elementary planar reduction and Fourier orthogonality (§§1–3). Internal, no priority claim.

Scope: `p≡1 (8)` prime, `0<ε≤1/2` fixed, ℓ sufficiently large depending on ε. The estimates are uniform in p, not statements for almost all p. The numerators need not be squares or linked, and need not be one. No proof of ES or eventual ES.

Review: none.

Triage: NULL for ES; pointwise partial on the restricted packet search.

STATUS delta: none.

## 1. Exit and bound

Write `q=ℓ`, `χ=(·/p)`. For positive integers take

    Q=4de−1,     C=de,     Q h = d u + p v.

Then

    4/p = 1/(p C) + u/(p e h) + v/(C h).                          (1)

**Actual exit:** `u | p e h` and `v | C h`. For `(du,v)=1`, `u<p`, this is exactly `uv | e`: indeed `(v,h)=1`, `(v,d)=1`, `(u,h)=1`. This is the S budget of [VEER §6](../z134/VEER.md), with terms `du,pv`. Equivalently a sufficient construction would find two positive coprime terms in the congruence with `uv | e, (d,v)=1`. The lattice below does not assume these divisibilities.

The sign requirement distinguishes the problem from permitting an arbitrary numerator 2. At `C=(p+3)/4`, `1/C+1/(pC)+2/(pC)=4/p` but `Q=4C−1=p+2` has **positive** sign. With `Q<p` negative and `d` coprime to 6, even the *unreduced* pairs `{u,v}={1,2}` or `{1,3}` in (1) would already pay. Indeed `(d/Q)=1` by reciprocity for each prime of `C` (at two use `Q≡7 mod 8` when `2|C`). Hence `(uv/Q)=1` for those pairs, since `p≡−du/v mod Q`, `(p/Q)=χ(Q)=−1`. This forces `Q≡−1 mod 8` or `Q≡−1 mod 12` respectively. Thus `uv|e`. This argument concerns the displayed pairs, not arbitrary cancellation in a nonprimitive packet.

**Theorem.** Put `j=⌈3/ε⌉`, `δ=1/(2000 j³)`, `U=q^(1−δ)`, `V=q^ε`. Let `1≤L≤q^δ` be any integer, allowed to depend on p. For sufficiently large q there exist d,e such that

    q | Q,    Q ≤ q^(1+ε/2) < p,    χ(Q)=−1,    L | e,    (d,6L)=1.    (2)

In coordinates `(u/U,v/V)` the lattice `du+pv≡0 (Q)` has a basis of Euclidean lengths `≪q^(−5δ)`. Thus (1) holds for many `0<u≤U, 0<v≤V` on this **same** label. For example, even after prescribing arbitrary `u,v mod M`, `1≤M≤q^(2δ)`, subject to `du+pv≡0 mod (M,Q)`, the number in `(U/2,U] × (V/2,V]` is

    UV (M,Q)/(4Q M²) · (1+O(q^(−3δ))).                             (3)

This controls the **larger** ordinary numerator by a power less than one in q without making the smaller larger than `q^ε`. It is not a product improvement over allowing a single numerator `O(q)` and another equal to one. For example with `Q=q` or `3q` chosen `3 mod 4`, `d=1`, simply take `v=1, u=[−p]_Q`. Compare [BYPASS §§1,5](../z133/BYPASS.md) for a different problem, two **square** numerators priced by the product of their square roots. The new issue for two ordinary positive numerators is the cone: a short signed vector need not give a positive pair even up to overall sign. At `d=1`, `p≡2 mod q` for instance, every positive pair costs `u+2v≥q` even for multiples Q of q. The change of the funded coefficient d below is essential to the argument.

## 2. Forcing a factor d considerably larger than the cofactor Q/q

We will use this supply with one excluded integer `R`, `0<|R|≤q²`. Put

    X=q^(1/(2j−1/2)),    α=2/(2j−1/2)<.36 ε.

There are primes `s,t∈[X,2X]`, neither dividing `6LR`, and an integer e divisible by L such that

    d=st,     q | 4de−1,     0<e≤q^(1−21δ).                       (4)

In particular `Q/q≤4d q^(−21δ)`, and `d≤4q^α`. The second moment method here is a high-moment bilinear reciprocal estimate; compare the root-set argument of [SELLING §3](../z114/SELLING.md), not a claim about a new general Kloosterman estimate.

**Proof.** In the field mod q let S consist of the inverses of the allowed primes, `N=|S|=X q^o(1)` by PNT (only `O_ε(1)` exclusions). The number `E_j` of equal sums of j elements of S on either side is at most `j! N^j`. In fact, after multiplying by the product of the `2j` primes the congruence lifts to equality by `2j(2X)^(2j−1)<q`. Equality of sums of reciprocal primes forces equal multiplicities by clearing **distinct** primes and reducing at each, as all denominators exceed j.

For nonzero a let `B=E_{x,y∈S} e_q(a x y)` (uniform probability; `e_q(z)=exp(2πiz/q)`). With μ the distribution of a sum of j samples minus another such sum, Jensen gives

    |B|^(2j) ≤ E_{z∼μ} E_{x∈S} e_q(a z x),
    |B|^(4j²) ≤ Σ_{z,w} μ(z) μ(w) e_q(a z w)
               ≤ √q · Σ_z μ(z)² = √q E_j / N^(2j).

The second line applies Jensen in z, then Cauchy and Fourier orthogonality. Since `j/(2j−1/2) − 1/2 > 1/(8j)`, this gives `|B|≤q^(−1/(32j³)+o(1))`. By interval completion (sum of absolute normalized Fourier coefficients `O(log q)` by the geometric series), some `x,y∈S` have the positive representative of `xy/(4L)` at most `⌊q^(1−21δ)/L⌋`: the interval has relative length `≫q^(−22δ)`. Multiply this representative by L to obtain e. ∎

## 3. Opposite short-vector obstructions cannot coexist

For a label `Q` and coefficient d call a nonzero signed pair `(r,s)` an obstruction if

    dr + p s ≡ 0 mod Q,     |r|≤q^(5δ) Q/V,     |s|≤q^(5δ) Q/U.       (5)

Both coordinates are then nonzero when `(pd,Q)=1`: the two bounds are less than Q. For the starting label take `Q₀=q m₀`, where `1≤m₀≤4L` and `q m₀≡−1 mod 4L`, with `d₀=1`. For the other use (4), so `Q=q m`. At both, the multipliers `m₀,m` are less than q, hence positive in χ by leastness, giving (2). Here `q<√p`: otherwise `p=bq+r`, `0<b,r<q`, contradicts `χ(r)=χ(−bq)=−1`.

If (5) fails to exist at the starting label, keep it. Otherwise fix such a pair `r₀,s₀`, and use (4) with `R=r₀` so `d` is coprime to `r₀`. Now

    |r₀|≤4 q^(1−ε+6δ),       |s₀|≤4 q^(7δ).

If (5) occurs at the second label too, then

    |r|≤4 d q^(1−ε−16δ),    |s|≤4 d q^(−15δ),
    d r s₀ ≡ r₀ s mod q.

This congruence is equality since `|d r s₀|+|r₀ s| ≪ q^(1−ε+2α−9δ)=o(q)`. But then `d|s`, impossible. Thus one label has **no** (5), even allowing both signs.

The rescaled lattice there has covolume `D=Q/(UV)`, and shortest Euclidean length `λ>q^(5δ) D` by the absence of (5). Complete a shortest vector to a basis and reduce the other vector along it. Its squared length is at most `λ²/4+D²/λ²`, at least `λ²`, so both lengths are `O(D/λ)`. This proves the mesh claim. For (3), a compatible residue pair has a lift by the linear congruence since `(d,Q)=1`. Its difference lattice has index `M²/(M,Q)` in the original lattice, by counting compatible residues. It contains M times that lattice; each coset of the latter has mesh `O(M q^(−5δ))`. Tiling by the basis parallelograms, the boundary strip of the rescaled half-box costs that much in area, a relative `O(q^(−3δ))`. Sum over the `(M,Q)` cosets. ∎
