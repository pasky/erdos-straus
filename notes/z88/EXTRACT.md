## §0
Result: At fixed p a quaternion difference gcd realizes every proper divisor of `4f²p+1` with variable square dilation; bounded dilations can lose arbitrarily many genuine marked outputs simultaneously. Label: PROVED (rel. two squares and Dirichlet; §3 quantitative corollary also Gauss and Siegel); EVIDENCE §5
Scope: Ordinary positive denominators, fixed hard prime p; no lower bound for ES or a fixed line at all p.
Review: none
Triage: NULL
STATUS delta: none

# Extracting a factor by rotating one quaternion

## 1. Initial screen

Keep p in the six Mordell classes. The exact gap transcript of `notes/z83/ES_JUGULAR.md` §6 has
`H=p−1−(p−r(r+1))²` with `r=⌊√p⌋`. So even after varying the four-square answer the resulting six-square representations have **two fixed coordinates**. There is no reason to carry them both. I tried replacing this with the entire three-square orbit of `P=ep`, e a positive level, and the nonlinear operation gcd of norms of differences. This needs actual integer representations, not an arbitrary selection oracle for Lagrange in a scalar PID. It is not the supersingular algebra of `QUATERNION_ES.md` §§2–3. It attacks K5 of `notes/z84/GEOM_LATTICE.md` §8 by free rotation of the pure quaternion, rather than factoring one norm by advice.

B1: use an unbounded set of representations and levels. B2: seek a gcd `G≡−1 mod 4ef` of `M=1+4f²P` (positive e,f). B3–4: bound multiplicity, including the losses from repeated gcd's, not just the number of representations. No signed collision or universal coset cover suffices. B5: Jacobi sign must be negative; the sphere alone is blind to squares. B6: no average over p. Also no pooling across shifts, relaxation transport or genus-to-class inference.

## 2. A collision with a built-in upper cutoff (elementary)

Write `S={u∈ℤ³: u·u=P}`, `R=|S|`. For distinct u,v put

    D=(P−u·v)/2=|u−v|²/4,    G=gcd(M,4D).

D can be a half-integer. In particular `1≤G≤2P<M`, since M is odd and `2D≤2P`. This avoids the ubiquitous fake collision at the full modulus. If `G≡−1 mod 4ef`, so also `M/G≡−1`, put

    b=(G+1)/(4ef), d=(M/G+1)/(4ef).

Then `pf+b+d=4efbd` and the three positive integers `ebd, pefb, pefd` give ES by multiplication (`GEOM_LATTICE` Thm 1). In particular there is no condition on how the **other** factors of M split. The single-line issue remains: this is Type II only.

**Pair lemma.** For any A dividing M the number of ordered distinct pairs with `A|G` is at least

    R²/ψ(A) − R,      ψ(A)=A∏_{ℓ|A}(1+1/ℓ).

Indeed at each `ℓ^a∥A`, represent Hamilton's i,j by `[0,1;−1,0]`, `[x,y;y,−x]` respectively with `x²+y²=−1`. A solution mod ℓ exists by intersection of the two sets of `(ℓ+1)/2` residues, and lifts at a nonzero coordinate. These matrices anticommute and square to −1, so determinant on their quaternion span is norm (verify by multiplication). For pure u the matrix `1+2fu` has determinant M and trace 2; some entry is a unit. Thus its image is a direct summand line over `ℤ/ℓ^a` by elementary operations. There are `ℓ^a+ℓ^{a−1}` such lines by counting primitive vectors modulo unit scaling. Equal images imply determinant zero for `2f(u−v)`, hence `A|G` on agreeing at every component. Cauchy on the product of the line sets, deleting the R diagonals, proves the bound. The converse is not needed (a collision need not have the same handedness at each prime).

In particular if `ψ(A)<R` and `Aℓ>2P` for every prime `ℓ|M/A`, there is an actual pair with `G=A`. This applies in particular to a prime cofactor. This is only an extraction statement; the hypothesis does **not** give the residue of A.

A first crude upper bound per ordered output `(e,f,b,d)` is `R²`, at most `P^{1+o(1)}` by slicing at one coordinate and the two-square divisor bound. This already shows what a large representation count can hide. The remaining step would need to control which **exact** gcd's occur, not just divisibility. Without the class condition the pair lemma is true at squares and for numerator eight as well.

## 3. Multiplicity by gluing, and an attempted descent

For the remainder take `e=1`, `p≡1 (4)` prime. Set `x=p−u·v`, so `G=gcd(M,x)`. For `0<x<2p`, `x≠p`, the number of ordered pairs at x is exactly

    24 r(x) r(2p−x),     r(n)=∑_{d|n} χ_{−4p}(d).                 (1)

In particular **at any exact gcd A>1 there are at most `p^{1+o(1)}/A` ordered pairs**. This uses the ordinary divisor bound, and the two omitted values x=p,2p only have gcd 1. Together with §2 this gives a useful quantitative extraction: for any fixed ε>0 and sufficiently large p, if `1<A|M`, `A≤p^{1/2−ε}` and `M/A` has no prime divisor below `p^ε`, then at least `p^{1−o(1)}/A` pairs give *exactly* A. Indeed `R=p^{1/2+o(1)}` by Gauss's three-square class number formula and Siegel's lower bound, `ψ(A)=A p^{o(1)}`, and the pairs with `Aℓ|G` for any such ℓ cost `≪p^{1+o(1)}/(Aℓ)` by the same count. Only `O(1/ε)` primes with `Aℓ≤2p` matter (use `M≤p^{O(1)}` here, e.g. `f≤p`; this range is imposed for the quantitative extraction). Ineffective and not a supply of A. The pair height cutoff, in contrast to §2's elementary version, need not exclude all multiples.

**Proof of (1).** Give an abstract rank-two lattice L the Gram matrix with diagonals p and off-diagonal `p−x`. Its determinant `Δ=x(2p−x)` is coprime to p. Its dual quotient is cyclic of order Δ, generated by the first dual vector whose norm is `p/Δ`. An embedding into the standard integer lattice of rank three has a saturation of index m over L. The latter is determined by the unique subgroup of order m, integral exactly when `m²|Δ`, by pairing the generator times `Δ/m` with itself. Put `D=Δ/m²`. The saturated lattice has cyclic dual quotient of order D with generator of norm `p/D` (multiply the initial dual generator by m).

Its primitive perpendicular in the ambient unimodular lattice has rank one. The ambient lattice between the orthogonal sum and its dual corresponds to a subgroup of the product of the dual quotients. It injects into each quotient, by primitivity of both summands. Its order squared equals the product of their orders, by determinant, so both orders are D and the subgroup is the graph of an isomorphism reversing the pairings modulo 1. Conversely every such graph gives an integral unimodular positive lattice. In rank three it is standard: Minkowski on the ball of radius just below √2 gives a unit vector, then repeat in the orthogonal complement. With perpendicular generator of norm D the graph choices are exactly `z²≡−p mod D`; the root is automatically a unit. Each graph gives 48 isometries to the standard lattice, counting an embedded ordered pair with *both* choices of sign on the primitive perpendicular generator, hence multiplier 24.

Summing the root count over `m²|Δ` is multiplicative in Δ. For odd primes ℓ it contributes one plus the exponent at split primes, and the indicator of even exponent at inert primes (Hensel lifting). At 2 it contributes 1, since `−p≡3 mod 4`. This gives `r(Δ)=r(x)r(2p−x)` since their gcd has no odd prime factor. This is a fixed-p identity, not an independence assumption.

**First failed descent.** I tried to use the whole collection of rotations to force smaller missing gcd's: if `A|G` rather than `G=A`, pass to another representation with the same A-line but a different ancillary line. Consider the actual Mordell prime `p=55609`, `f=732`, `A=2927`, `M/A=40719695`. It has the positive triple

    (13907, 40705788, 566095393716).

Every nondiagonal difference with `A|G` gives **14635=5A**, not A. The cofactor of A is above the difference cutoff. However at sphere `|u|²=|v|²=9p`, keeping M unchanged, **10848** ordered pairs have this exact gcd A. This led to the next test.

## 4. Can bounded square dilations recover the class?

At dilation h use `|u|²=|v|²=h²p` and still `G=gcd(M,|u−v|²)`. For an extraction keep only proper divisors. No factor of h has been added to the denominators. In fact one can make **any finite number of distinct genuine marked outputs invisible simultaneously to all bounded dilations**, on an infinite prime progression, but variable dilation can extract every divisor. Neither statement is an ES no-go.

**Loss (relative to Dirichlet).** Fix H and any finite list of distinct primes `k≡3 mod 4`, `k>7`. In any prescribed Mordell class impose `p≡−4 mod k` for all of them. Then

    A=(p+4)/k=4f−1,  b=1,  d=(p+k)/4,  f=(d+1)/k,
    M=4f²p+1=A(4fd−1).

These are actual Type II triples `d,pf,pfd`, distinct for sufficiently large p by the first coordinate. For every k, `h≤H` and `1≤j<2h²k` choose a fresh large prime ℓ with `−j(2h²k−j)` nonsquare modulo ℓ; e.g. use Dirichlet at `−1 mod 4j(2h²k−j)` and quadratic reciprocity. Impose

    ℓ ∥ (2h²k−j)A−8h² = 2h²p−jA.

This selects a nonempty residue choice mod ℓ² with `p≡4j/(2h²k−j)` nonzero mod ℓ and `A≠0 mod ℓ`. All restrictions thus admit infinitely many primes by CRT and Dirichlet. A nondiagonal collision divisible by A must have `h²p−u·v=jA` in the indicated range. But over the field mod ℓ, `u+v` is isotropic and perpendicular to `u−v`, whose norm squared is `2jA≡4h²p`. The binary complement is anisotropic since `−p` is nonsquare mod ℓ (determinant square class p). Thus `u+v≡0 mod ℓ`, contradicting the exact valuation of `|u+v|²=2(2h²p−jA)`. The other factor `4fd−1` exceeds `2H²p` for sufficiently large p. This even kills divisibility rather than just exactness for the indicated outputs; it does not kill other solutions at the same p.

**Recovery (elementary, relative to Fermat two squares for the initial vector).** For every `1<A<M`, `A|M`, some `h≤A² M^{o(1)}`, `(h,M)=1`, gives exact G=A. (The unmarked divisor 1 is also possible by the same construction with `q₀=0`, A=1.) In particular listing these differences can actually extract the entire divisor set without an oracle for its prime factorization. The proof uses A in establishing coverage; the enumeration need not know A.

Fix a pure integral quaternion y of norm p. For a pure q write `Q(q)=|q×y|²=p|q|²−(q·y)²`. Take integer t and `h=t²+|q|²`, `u=h y`, `v=(t+q)y(t−q)`. Both have squared length `h²p`, and `|u−v|²=4h Q(q)` by quaternion multiplication. At each prime ℓ dividing M, y is nonisotropic and the form on its perpendicular plane splits since `−p` is a square (`4f²p≡−1`). Thus Q has a nonsingular zero mod ℓ. For primes dividing A lift one such zero to its exact prime-power component of A by the nonsingular derivative, and combine to `q₀ mod A`, coordinates bounded by A. In `q=q₀+A n`, the polynomial `Q(q)/A` on three integer arguments n is integral and nonzero mod every ℓ dividing M: linear with nonzero derivative for `ℓ|A`, otherwise a translated quadratic of rank two. Choose n of size `M^{o(1)}` avoiding all zeros, and choose t of size `M^{o(1)}` avoiding `t²+|q|²≡0` at those primes. This proves the claim.

Here the avoidance uses no prime distribution theorem: specialize the variables one by one preserving a nonzero polynomial mod each prime, by retaining a nonzero coefficient in the remaining variables. This forbids at most two values at each ℓ, all odd. In an interval of length L inclusion-exclusion leaves at least `L·3^{−ω(M)}−3^{ω(M)}` choices, so `L=2·9^{ω(M)}=M^{o(1)}` suffices.

The recovery is not a class selector. In fact starting from a chosen class of q to force `A≡−1 mod 4f` before the gcd is taken would require controlling the class **after removing the coprime cofactor** of `Q(q)`. I have no such control. The scale of the lifting search should not be confused with the number of different witnesses: for each h the trivial pair bound is `(h²p)^{1+o(1)}` per marked output; at h=1 the sharper count (1) applies.

## 5. Checks and remaining question

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python scripts/z88_extract.py` (single-lane evidence). Direct sphere pairs vs (1) at 13 small primes including 409, 577, 3361, 5569, omitting only the diagonal, antipodal and orthogonal bins. Direct pair enumeration for the 55609 loss and rescue. Every reported denominator row checked by exact fractions. The panel test in `data/z58/screens` is **only** the decoded divisor test at `e=1,1≤f≤8`, not a census of G.

| screen | result |
|---|---|
| F1 odd squares | For a hit `A≡−1 mod 4ef`, `−ep` is a square mod A, whereas `(−e/A)=−1` by reciprocity. Thus `(p/A)=−1`; impossible at squares. This sign does not come from abundance of representations. |
| F2 numerator 8 | At `e=1` the normalized level is `gcd(b,d)²`, not necessarily odd. The decoder allows odd normalized level rather than imposing even level as required for 8 (`GEOM_LATTICE` §4); at 11,17,131,241 no all-even triple can occur. The 12 R₈ zeros all pass the bounded e=1 divisor test, not a result about 8/p. |
| F3 composites | 232/285 pass that bounded test. No representation count at composite p inferred from (1), and 4545 lacks strict Type II. |
| F4 primes | 11/14 star zeros and 32/38 G-star zeros pass that bounded test. 3361 already defeats the whole e=1 line. At `p=37=6²+1` the same line fails; no lower bound for near squares follows. |

**Gap and next attack.** A way to change the class *inside* the gcd, not just realize known marked levels, is missing. In the next attack try an independent nonpolynomial primitive on the complementary Type I side, where e itself rather than a factor of M has to be a nonresidue. The two sides need not have the same least level.
