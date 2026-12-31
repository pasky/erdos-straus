# STAND — positive linear remainders at one negative static label

## §0

Result: At a prescribed prime with growing least nonresidue ℓ, one negative static label Q divisible by ℓ admits positive packets with two ordinary remaining numerators `≤ℓ^(1−δ), ≤ℓ^ε`, `δ ≫ ε³`, product `≤Q`, even after allocating a prescribed small factor of the static budget. The corresponding rescaled lattice has a short basis in **both** directions.

Label: PROVED rel. PNT and Mertens, quadratic reciprocity, elementary planar (Gauss–Hermite) reduction, Bonferroni sieve and Fourier orthogonality (§§1–4); §5 also Legendre's continued fraction criterion and the divisor bound. Internal, no priority claim.

Scope: `p≡1 (8)` prime, `0<ε≤1/2` fixed, ℓ sufficiently large depending on ε (no claim for bounded ℓ); the product bound alone does not improve the trivial packet of §1. The estimates are uniform in p, not statements for almost all p. The numerators need not be squares or linked, and need not be one. No proof of ES or eventual ES.

Review: Independent hostile cross-lab [Opus ACCEPT-WITH-FIXES](../../data/z135/xreview/REVIEW_STAND_OPUS.md) `14c506b28` on `852a2f3f5`. Hand audit §§1–5, sample checks as specified in the report §2; no prior-art or asymptotic numerical verification. Wording fixes not separately audited.

Triage: NULL.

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

There are primes `σ,τ∈[X,2X]`, neither dividing `6LR`, and an integer e divisible by L such that

    d=στ,     q | 4de−1,     0<e≤q^(1−21δ).                       (4)

In particular `Q/q≤4d q^(−21δ)`, and `d≤4q^α`. We use high moments of a bilinear reciprocal sum; compare the root-set argument of [SELLING §3](../z114/SELLING.md). This is not a claim about a new general Kloosterman estimate.

**Proof.** In the field mod q let S consist of the inverses of the allowed primes, `N=|S|=X q^o(1)` by PNT (only `O_ε(1)` exclusions). The number `E_j` of equal sums of j elements of S on either side is at most `j! N^j`. In fact, after multiplying by the product of the `2j` primes the congruence lifts to equality by `2j(2X)^(2j−1)<q`. Equality of sums of reciprocal primes forces equal multiplicities by clearing **distinct** primes and reducing at each, as all denominators exceed j.

For nonzero a let `B=E_{x,y∈S} e_q(a x y)` (uniform probability; `e_q(z)=exp(2πiz/q)`). With μ the distribution of a sum of j samples minus another such sum, Jensen gives

    |B|^(2j) ≤ E_{z∼μ} E_{x∈S} e_q(a z x),
    |B|^(4j²) ≤ Σ_{z,w} μ(z) μ(w) e_q(a z w)
               ≤ √q · Σ_z μ(z)² ≤ √q E_j / N^(2j).

The second line applies Jensen in z, then Cauchy and Fourier orthogonality. Finally `Σ μ(z)²≤max μ=μ(0)=E_j/N^(2j)`, since μ is the autocorrelation of the j-sum law and Cauchy puts its maximum at zero. Since `j/(2j−1/2) − 1/2 > 1/(8j)`, this gives `|B|≤q^(−1/(32j³)+o(1))`. By interval completion (sum of absolute normalized Fourier coefficients `O(log q)` by the geometric series), some `x,y∈S` have the positive representative of `xy/(4L)` at most `⌊q^(1−21δ)/L⌋`: the interval has relative length `≫q^(−22δ)`. Multiply this representative by L to obtain e. ∎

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

## 4. Paying specified factors and shortening what remains

For **every** coprime A,B with `AB|L`, on this same label take `u=A y, v=B z`. The factors A,B cancel in (1). In the rescaled coordinates `(Ay/U,Bz/V)` the resulting lattice Λ has determinant `D′=AB D` since `AB` is a unit mod Q. Its shortest length `λ′` satisfies `D′/λ′≤q^(−4δ)` by §3; also `D′≪q^(−ε+α+2δ)` by `Q≪q^(1+α)` in both constructions.

**Shortening.** We can take a positive pair, primitive **in Λ**, satisfying

    y ≤ U/A,      z ≤ V/B,       yz ≤ Q.

Indeed take a shortest vector with unscaled coordinates `(r,±s)`, `r,s>0` (axis vectors have a nonzero coordinate at least Q, too long). Write `X₁=U/A, X₂=V/B`. We have `λ′²≤2D′/√3` as in §3, so `rs≤λ′² X₁ X₂/2<Q`. For the positive sign this proves the assertion. For the other sign complete `(r,−s)` to a lattice basis in unscaled coordinates, so `r z+s y=Q`. If `r/X₁≥s/X₂` take `1≤y≤r` by adding the first vector. Then `0<z≤Q/r`, `yz≤Q`, and `z/X₂≤√2 D′/λ′<1`. Otherwise take `1≤z≤s` and use the same bounds with coordinates exchanged. This proves the claim without requiring coprimality as an ordinary pair. In particular any further reduction of the fractions only improves the numerator bounds.

**Separate sifted supply, not subject to the product bound.** There are

    ≫_ε UV / (Q AB log² q)  > q^(ε/2)

pairs in the half-box of (3) such that `(du,v)=1` and the last two terms of (1) reduce to **exactly**

    y / (p(e/A)h),     z / ((C/B)h),                                  (6)

with `(y,z)=1`, `(yz,CQ)=1`, and **all** prime factors of `yz` in `(q^(cδ), q)` for an absolute `c>0`. Thus there are only `O_ε(1)` remaining prime factors, with multiplicity, all residues at p. This is a next step that can be forced: one can pay an arbitrary prescribed `AB≤q^δ` by taking `L=AB`, or prepay L and decide its allocation later. It does not preserve any previous packet's label or either numerator. The two large terms y,z in this sifted supply are deliberately **not** one.

**Proof.** The above estimate for `D′` gives the stated room above `q^(ε/2)`. On any sublattice of index I in Λ, the half-box count is

    1/(4ID′) + O(1+1/λ′).                                             (7)

Indeed, for its own shortest length l, slice in that direction at spacing `ID′/l`. Counting on each line costs an error `O(1)` and there are `O(1+l/(ID′))` lines. Replacing the sum of slice lengths by an integral costs `O(1/l)` in the count by bounded variation (the width function is concave on the projection). Use `l²≪ID′` as in §3 and `l≥λ′`.

Hereafter r denotes a prime, not a vector coordinate. For primes r forbid `r|yz`. The density on Λ is `g(r)=2/r−1/r²` for `r∤Q` and `1/r` otherwise. Indeed the allowed lattice coordinates y,z before this deletion run over the whole plane mod r or over one line with both coefficients units, respectively, and the reductions are independent between primes by CRT. For the latter case one can lift arbitrarily along the line by taking y first and solving for z modulo Q. Thus for squarefree w the joint forbidden conditions at its prime factors count

    (4D′)⁻¹ ∏_{r|w} g(r) + O(3^ω(w) (1+1/λ′))

by expanding each union of two sublattices.

Here are the lower sieve details to specify the uniformity. Take `Z=q^(cδ)`, split the primes up to Z in bins `(Z^(2^(−i−1)), Z^(2^(−i))]`, `i≥0`, and take even Bonferroni upper truncations at `n_i=2(K+i)` and lower ones at `n_i−1`. The product of upper truncations minus the sum of each upper-minus-lower difference times the other uppers is a pointwise lower bound by telescoping. Under independent deletions with probabilities `g(r)` each bin has bounded sum of probabilities by Mertens and survival bounded below absolutely (`g(r)≤3/4`). Its expected truncation difference is at most `O(1)^(n_i)/n_i!`. Choose K a large absolute integer so the sum of these differences divided by the respective survivals is below `1/2`. The independent lower expression then has expectation `≫1/log² Z`. All w used are `≤Z^(4K+4)≤q^δ` taking `c=1/(4K+4)`, with coefficients `O(1+log log Z)`. Thus (7) loses only `O(q^(δ+o(1))(1+1/λ′))`, negligible here. We have `≫_ε1/(D′ log² q)` pairs.

Remove factors `r>Z` of `C Q` from yz by the union bound with (7); there are `O_ε(1)` such primes and each costs `O(1/(Z D′)+1+1/λ′)`. For a common prime `r>Z` of y,z not dividing Q the point lies in `rΛ`, so `r≤2/λ′`; count as in (7) with shortest length `rλ′`. The total cost is `O(1/(Z D′)+(1+log q)/λ′)` since `λ′≥λ>q^(5δ)D≥q^(5δ)/(UV)`. This too is negligible. Now `(du,v)=1` since `(dA,B)=1`; the coprimalities in §1 and `(yz,CQ)=1` give (6). ∎

## 5. The remaining step and controls

**What the size gap costs at the chosen coefficient.** For any primitive pair `(du,v)=1` sought for the exit of §1, even `uv≤e` forces a one-sided ordinary continued fraction convergent. Put `t=[−p/d]_Q`, so `t v−u=Q w`, `w≥0`. Then `(w,v)=1` and

    0<t/Q−w/v=u/(Qv)≤e/(Qv²)<1/(2v²),

and use Legendre's criterion (allow `0/1`). Moreover if `u<u′` for two such candidate vectors, then `uv′<e` and `u′v−uv′≥Q` by the congruence and distinctness. Thus `u′/u` and `v/v′` are both `>Q/e≥3d`; equal first coordinates force identical vectors since `v,v′≤e<Q`. Consequently at the **lifted** coefficient (4) there are only `O_ε(1)` candidates even before the divisibility test. This constant bound uses §3’s **lifted** label (`d≥q^α`); for `Q₀` the same spacing gives only `O(log q)` candidates. This is for the indicated primitive pairs; neither another choice of d nor all other labels are being bounded. The separate large supply (6) is outside the product cutoff even before sifting, since `uv>UV/4>e` in its box. The positive shortening at `A=B=1` gets `uv≤Q`, not `uv|e` or even `uv≤e`, and primitivity in the lattice does not guarantee `(du,v)=1`.

One could instead put `L=lcm(1,…,J)` with `J=⌊(δ/2) log q⌋` by PNT. Any coprime `u,v≤J` on that label would pay. More generally the elementary exit `uv|e, (du,v)=1` does **not** need such a cutoff. Even (3) for all its congruence requests is short of forcing it: `D=Q/(UV)` becomes `Q/J²≫1` if one shrinks both sides to J, and the desired arbitrary divisor pairs of e number only `q^o(1)` by the divisor bound. Sifting away unpaid small primes is not sifting away **all** unpaid primes. I do not have a descent from the bounded number of remaining prime factors to zero. The residue signs of their individual primes at p do not provide such a descent either.

* F1: (2) uses the negative sign of the least nonresidue; the corresponding Jacobi condition is impossible at an odd unit square. This is not a scaling assertion.
* F2: the displayed budget is `(Q+1)/4`, not `(Q+1)/8`. At `p=241`, `Q=11,d=1,e=3,u=v=1,h=22` pays with odd denominator `723`. No 8 conclusion there or at `131` (outside the class).
* F3: the field sign, the least-nonresidue comparison and coprimality steps use prime p; there is no prediction for composites.
* F4: at 409 the negative-label packet `Q=7,d=1,e=2,u=1,v=2,h=117` pays without ★ (`p=4uBC−u−B`, FRONTIER §2.1). At 3361 the static `Q=11,d=1,e=3` has `u=5,v=1,h=306` but no primitive paid pair: `p≡6 mod 11` rules out `(1,1),(3,1),(1,3)`. At 2521 the same test fails with `p≡2 mod 11`. These small controls illustrate the exit, not the asymptotic construction or a negative conclusion on other labels.

The only averaging in the forcing argument is over free choices at this p. There is no main term for ordinary solutions here, no use of equidistribution in the input prime, and no assertion that a large family of small linear numerators or a finite profile solves the tied divisor problem. No exclusion for p near squares is required.
