# STEEP — linking the least nonresidue can preclude the funded pair

## §0

Result: Infinitely often at soluble hard primes, **simultaneously on every linked X and Y prime-power shift**, no two distinct integral roots are funded at any integral M; at arbitrary polylogarithmic-height rational M not even one integral and one rational root are jointly funded, repeats allowed. The remaining two-rational test at such M is confined to a narrow range of R (§1).

Label: PROVED rel. Dirichlet GRH (as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; external Lean verification reported there, unrefereed; transfer not formalized), the classical GRH prime number theorem in progressions, PNT, quadratic reciprocity, CRT, elementary divisor bounds, Mertens, Selberg upper-bound sieve and Shiu's theorem (forms specified below). Internal, no priority or effective onset claim.

Scope: Method obstruction, **not ES failure**. Two positive reduced ratios with disjoint costs in the sense of divisibility, not necessarily coprime to one another; both global signs, X with or without the p-letter. No exclusion of all payments on linked shifts, of arbitrary M with both roots rational at all heights, or of shifts not linked to the least nonresidue. Precise exceptions for repeats below. No lower bound at an input assumed insoluble.

Review: pending.

Triage: BARRIER-SCOPED (the prime-shift proposal in [VEER](../z134/VEER.md) §§6–7 with an extra least-nonresidue link).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The negative sign at ℓ cannot be imposed at a unit square.|
|F2 numerator eight|Division by four in both shifted integers and the separately planted ★ use numerator four. No transport to 8/131 or 8/241.|
|F3 composite zeros|The sampling and X-letter argument are for primes, not 4545.|
|F4 restricted controls|No universal ★, López or single-field claim at 409,2521,3361. Solubility of the counterexamples to a method is imposed separately.|

## 1. Exit and quantifiers

Take a prime `p≡1 (840)` with least positive quadratic nonresidue ℓ. For a prime power `R≡3 (4)` use one row:

|face|N|Z|restriction|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|`N`|none|

**Linked** means `ℓ|N` (not necessarily `ℓ|M`): `R≡−p` or `−1/p mod ℓ` respectively. This really does force `−ℓ` to be a unit square mod R. Indeed `(ℓ/R)=(−R/ℓ)=−1` by reciprocity and the link, so `(−ℓ/R)=1`; the exponent of the odd prime power R is odd, and Hensel applies. The question is whether the other factors can realize the roots. For `w>0` rational let `B(w)` be numerator times denominator in lowest terms. Ask for

    B(M) B(r) B(s) | Z,       r² ≡ s² ≡ −M  (mod R),                 (1)

all three positive rationals. A pair suffices for ES at **this p**, with no prior history. The sign `r≡εs (R)` is global, `ε=±1`. For minus use `r/s`, for plus `rs/M`; each gives a ratio `−1 mod R` of cost dividing Z. The direct payment is [VEER §6](../z134/VEER.md): for coprime terms U,V with `UV|N` put `A=N/(UV), t=(U+V)/R`. The triples are `N,pAUt,pAVt` in X and `AUt,pN,AVt` in Y. For terms `pU,V` in X use `A=N/(UV), t=(pU+V)/R` and `N,pAUt,AVt`. These equalities follow by substitution. In particular signs, inversions and cancellation need no separate integrality conjecture. The **supply** is the issue.

**Theorem.** Fix any constant `b≥2`. For each sufficiently large X (scale, as distinct from the face X) write `L=log X, w=log L` and choose any prime

    10^−5 L ≤ ℓ ≤ 2·10^−5 L.

Among primes `X<p≤2X`, `p≡1 (840)` with this least nonresidue, a proportion `1−o(1)` have *all* the following restrictions simultaneously, on both faces and every linked prime power R above. A positive proportion also have ★. In particular there are arbitrarily large **soluble** examples.

1. No (1) with **M,r,s integral and r≠s**, even with M chosen last. By inversion the same holds with all three reciprocal integers.
2. For **any** `B(M)≤L^b`, (1) requires that **neither** root nor its reciprocal is an integer; it also requires `r≠s` and

       L^1.03 < R < L^2.7.                                          (2)

   This includes `M=ℓ` and all adaptations of M within the bound, whether or not they spend ℓ. In particular, even a repeated integral root (the single-root double-cost test) fails here.
3. For unrestricted rational `M,r,s` with `r≠s`, (1) requires `R>L^1.0001`.

These are exclusions of *pairs*. A single divisor representing a root, at single cost, is a different target. At unrestricted M one must not drop `r≠s`: for example a direct hit `M≡−1` always gives the repeated root 1. The proof does not exclude repetitions of nonunits there either. The X assertion includes the p-letter anywhere allowed by the stated shapes, positive or negative exponent in a ratio; it does not split p. No conclusion for arbitrary composite R with mixed local signs.

The proof uses varying p only to disprove uniform **method** assertions. It first counts on actual shifted integers, then finds soluble primes in the same population. There is no assumption of random factorization or of independence between shifts. Compare [FALL](../z133/FALL.md) §§5,8–9, [DASH](../z133/DASH.md) §§1,5 and [CONTRARY](../z133/CONTRARY.md) §§5–7: small labels and a further negative factor do not directly give a payment. Here R need not lie in a fixed prefix, and for (1) no part of the complementary factor is opaque.

## 2. Population and coordinates

Let `𝒫` be the population in §1. At each prime `7<q<ℓ` require `(p/q)=1`, and at ℓ require `(p/ℓ)=−1`. This gives exactly the desired least nonresidue by reciprocity, since the nonzero residues of all smaller primes are squares at p. Put

    W=840 ∏_{7<q≤ℓ}q,       Δ=2^(−#{7<q≤ℓ}),

with prime indices. By PNT `W≤X^.00003`, `Δ=X^−o(1)`. Uniformly,

    |𝒫| ∼ XΔ/(φ(840)L).                                              (3)

Indeed the GRH error `O(√X log²(Xm))` per reduced class modulo m is enough even summing over all the classes of W. Also a positive proportion have a prime `L²<f≤L⁴`, `f≡3 (4)` dividing `p+1`: apply the same estimate with one and two such primes adjoined, still only polylogarithmically many additional tests. The mean count tends to `(log 2)/2` by PNT in the fixed class, and the second moment stays bounded, giving the assertion by Cauchy. Then `p=4·1·V·J−1−V`, `V=(p+1)/f, J=(f+1)/4`, is ★. This is separate from the linked tests.

We can discard all `R≤ℓ`: equality ℓ is impossible and for each other R the link fixes one nonzero class at ℓ, costing `O(1/ℓ)` by (3)'s argument. There are `O(ℓ/log ℓ)` prime powers. Put

    T=L^b,        K=100000(b+1),        Z₀=L^(4K).

For clarity the notation for the seven possible **integer slots** is

    M=A/B,   r=C/D,   s=E/F,       N=ABCDEFG.                          (4)

In X, if p is used, insert it into the indicated numerator or denominator of (4) **only in forming the ratios**, not in forming N. This is exact since `p∤N`; otherwise p is unused. When p is absent in X, no restrictions on G besides the product are implicit. All slots are units modulo R. With

    ρ=0 (X),  1 (Y)

the product has size `≍X R^ρ`, and Y requires `4ABCDEFG≡1 mod R`. For X substitute `p≡4ABCDEFG mod R`. In the small range `ℓ<R≤L^K` we put **one** mandatory factor ℓ in any of the slots in N, removing it before counting their remaining parts. There are at most seven choices, and no condition that the other parts be ℓ-free. Call the remaining parts slots as well; the fixed factor is restored in every polynomial test. For a bound `B(M)≤T`, A and B have size at most T, and no p-letter can occur in M.

## 3. Weighted count at polylogarithmic R

Here `ℓ<R≤L^K`. The following detail matters: at four free large slots the exponents just tie. A loss of an unspecified power of `log L` would not suffice.

Set `χ(q)=(−R/q)` for `7<q<ℓ`, and `J_R=∑_{7<q<ℓ}χ(q)/q`. Use two weights `θ₀,θ` in `[1/10,1]`, writing `v_q=θ₀` at primes `q≤T`, `v_q=θ` otherwise. For an integer d let `v(d)=∏_{q|d}v_q`; use one factor per **distinct** prime. Write `d=N/ℓ`. We normalize expectations over 𝒫, with zero contribution if `ℓ∤N`. The slots in d are divided into:

* m **long** slots `>Z₀`, with prescribed unit classes modulo R for all of them;
* h **short** slots `≤T`, without prescribed classes, if needed;
* optionally further slots `≤Z₀` in bounds allowed to lose `L^o(1)`.

There are at most seven slots in all; `m≥1` by size. Take any one choice of position for a largest slot. If the short slots have been fixed with product S (empty product 1), then, summing `v(d)` over the factorization choices and averaging over 𝒫, the bound per tuple of prescribed long classes is

    ≪ R^(ρ−m) /ℓ · L^(mθ−1) w^(m(θ₀−θ)) exp((mθ₀−1)J_R) · f(S)/S,    (5)

where `f` is multiplicative with `f(q^j)=v_q c_q exp(O(1/q))` for `j≥1`, `c_q=1+χ(q)` on `7<q<ℓ` and 1 elsewhere. The O constant may be replaced by a sufficiently large absolute positive constant; bounds are uniform at the indicated fixed parameters. Here S includes **all** fixed short slots, even ones up to `Z₀`. For h slots up to T, summation of `f(S)/S` costs at most

    ≪ w^(hθ₀) exp(hθ₀ J_R).                                        (6)

Indeed at each q the contribution from total exponent one is `h f(q)/q`, and higher exponents give a summable `O(1/q²)` by fixed slot count. Truncate the Euler product at T and use Mertens. With all short slots up to `Z₀` the cost is `L^o(1)` by the same calculation, even using `|J_R|≪log w`. The tuple of long residue classes can depend on the exact short slots.

### Proof of (5)

Fix everything except a largest slot H; write `d=P H`. The H interval is contained in an interval of length `O(Y)` with `Y=XR^ρ/(ℓP)`, and we only need `Y≫X^.13`. The dependence of p on H is `4ℓPH−R` or `(4ℓPH−1)/R`. Use the given class modulo R, dropping it if not integral in Y (the face). For q in `7<q<ℓ`, if `q∤P` this affine function permutes residues; at `H=0` the residue is `−R` or `−1/R`. The density for p a nonzero square, weighting the zero of H by `θ₀`, is therefore

    (q−1)/(2q) · (1−(1−θ₀)c_q/(q−1)).

If `q|P` the density instead is `c_q/2` and there is no new weight at q. Keep the restrictions at `7<q<ℓ` by exact CRT with R; we can omit the tests through 7 and at ℓ (the single ℓ has already been extracted). These moduli are coprime since R is a prime power and its prime may be below ℓ **only for higher powers**. In the latter case omit also the single base prime of R from the CRT and all sieves, at bounded factor cost, since `(P H,R)=1`.

At `ℓ<q≤X^.001`, `q∤PR`, exclude `p=0` and give `H=0` weight `v_q`; these are distinct classes. The upper-bound sieve thus costs

    ≪ ∏_{ℓ<q≤X^.001, q∤PR} (1−(2−v_q)/q).

For instance independently forbid the H-zero class with probability `1−v_q`, keep the p-zero prohibition, use the Selberg upper-bound sieve of dimension at most two, and average. On each CRT progression above the remaining interval can be enlarged to length comparable to `Y/(R∏q)` (product over the retained CRT primes), at least `X^.12`. A squarefree sieve divisor e has at most `2^ω(e)` classes, hence that rounding error. The usual upper bound through primes `≤X^.001` with remainder `≪∑_{e≤X^.04} 3^ω(e)2^ω(e)` suffices: the dimension bound follows from `≤2/q` and Mertens, and the remainder is negligible even against the full product. Equivalently use the upper fundamental lemma at this fixed level ratio. Missing primes dividing P above ℓ cost `∏_{q|P} exp(O(1/q))`. We discarded weights beyond the sieve only on H, not on P.

Multiplying the two local counts, by Mertens the H sum with the weight on P included is at most

    ≪ (Y/R) Δ L^(θ−2) w^(θ₀−θ) exp((θ₀−1)J_R) f₁(P),

with `f₁` of the form f. In particular no `2^ω(P)` loss is charged for all the small-prime signs. Divide by (3).

For each of the other long slots a remaining harmonic sum, in its prescribed class, costs at most

    ≪ R^−1 L^θ w^(θ₀−θ) exp(θ₀ J_R),                               (7)

with a bounded change of the `O(1/q)` in f on the remaining variables. Here are details accounting for overlaps. When summing a slot n with remaining product m′ fixed, write `f₁(nm′)=f₁(m′)g(n)` where g is multiplicative, with prime-power values 1 on primes of m′ and `f₁(q^j)` elsewhere (if `f₁(m′)=0` all terms vanish). On each dyad `U<n≤2U`, `U≥Z₀/2`, Shiu's theorem gives the harmonic bound

    ≪ [φ(R) log U]^−1 exp(∑_{q≤2U} g(q)/q).

This is the comparable-length form of P. Shiu, *A Brun–Titchmarsh theorem for multiplicative functions*, Thm 1; `R≤U^.3` and the nonnegative multiplicative functions satisfy uniform `g(q^j)≤C^j, g(n)≪_η n^η` by bounded prime-power values. Since `φ(R)≫R`, Mertens and summation of `(log U)^(θ−1)` over dyads through `O(X L^K)` give (7) times `∏_{q|m′} exp(O(1/q))`. Absorb this into `f₁(m′)` and repeat at most six times. The classes are fixed before these sums, so enlarging ranges incurs no independence assumption. This proves (5).
