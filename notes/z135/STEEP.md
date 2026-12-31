# STEEP — linking the least nonresidue can preclude the funded pair

## §0

Result: For each fixed `b≥2`, infinitely often at soluble primes `p≡1 (840)` with large least quadratic nonresidue ℓ as below, **simultaneously on every linked X and Y prime-power shift**, no two distinct integral roots are funded at any integral M; at rational `B(M)≤L^b` not even one integral and one rational root are jointly funded, repeats allowed. The remaining two-rational test at such M is confined to the polylogarithmic window `L^1.03<R<L^2.7`, `L=log X` for `X<p≤2X` (§1).

Label: PROVED rel. Dirichlet GRH (as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; external Lean verification reported there, unrefereed; transfer not formalized), the classical GRH prime number theorem in progressions, PNT, quadratic reciprocity, CRT, elementary divisor bounds, Mertens, Selberg upper-bound sieve and Shiu's theorem (forms specified below). Internal, no priority or effective onset claim.

Scope: Method obstruction, **not ES failure**. For one prescribed prime `10^−5 L≤ℓ≤2·10^−5 L` the population with that least nonresidue occupies relative proportion `∼2^{−(π(ℓ)−4)}=X^−o(1)` among primes `1 mod 840` in the dyad (§2); this tends to zero. No typical-prime or bounded-ℓ inference: the factor `1/ℓ≍1/L` is essential at the four-slot boundary. Two positive reduced ratios with disjoint costs in the sense of divisibility, not necessarily coprime to one another; both global signs, X with or without the p-letter. No exclusion of all payments on linked shifts, or of arbitrary M with both roots rational at all heights. For unlinked shifts only the tail specified in §1 applies. Precise exceptions for repeats below. No lower bound at an input assumed insoluble.

Purely asymptotic: the §5 saddle estimate is `O_b((log log X)^−.01)` (hence also `O_b((log log log X)^−.01)`); the Rankin step in (12) uses `(log Q)^.0001` eventually dominating even `10³ log log Q`. No finite-range consequence or numerical test of the onset.

Review: Hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_STEEP_OPUS.md) `7773a5805` on `64db28e9c`, ACCEPT-WITH-FIXES. Hand audit §§1–6 including payments, population, weighted counts, rank tables, Hölder, four-slot saddle, repeats and tail; symbolic check of the corner identities and exponent arithmetic including §7's bound. Shiu/Selberg at hypothesis level, sieve remainder and GRH errors at order-of-magnitude level; Y large triples by collinearity, not every basis choice, X reduction by symmetry not independently checked. No recheck of source-note references, ★ convention, Lean-GRH provenance or finite census. These scope and §6 fixes not separately reviewed.

Triage: BARRIER-SCOPED (the prime-shift proposal in [VEER](../z134/VEER.md) §§6–7 with an extra least-nonresidue link).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The population requires `(p/ℓ)=−1`; replacing p by an odd square gives symbol 0 or +1, so the linked-square argument does not start.|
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

Items 1–2 hold even without the link when `R>L^K`, `K=100000(b+1)`: §6 then excludes the indicated pairs altogether. The link is used for the smaller shifts; item 3 is only an exclusion through `L^1.0001` for linked shifts and needs no §6.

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

## 4. Rank and nonzero short relations

The following bookkeeping also serves for larger R. At fixed R use the two monomial equations `r²/M=s²/M=−1`. Before p insertion their exponent columns are

    A:(−1,−1), B:(1,1), C:(2,0), D:(−2,0), E:(0,2), F:(0,−2), G:(0,0).

In Y adjoin a 1 to every column for the product constraint. In X if p is used add its slot's vector to every vector, from `p≡4N`. Constants, including any removed ℓ, are units. Write k for the rank on the m long slots minus ρ. There are at most `O(R^(m−k−ρ))` choices of the classes in (5): fix all but a maximal independent set of columns, and eliminate by a nonzero minor. Each residual bounded nonzero power has boundedly many preimages in the cyclic units of the odd prime power R. This argument also applies to any subset of slots, and if all its sizes exceed R saves a factor `≫R^(k+ρ)` over counting integers in dyadic ranges at that R.

Use three configurations:

* I: integral distinct roots, integral M; `B=D=F=1`.
* II: `AB≤T` and one root integral or reciprocal integral. By simultaneous inversion and swapping the roots take `D=1` and r integral. Neither A nor B can be long; p, if used, is in C, E or F.
* III: all seven slots, either `AB≤T` (at most five long) or general (distinct roots required in the latter).

The counts can drop coprimalities except for units at R. The only required global distinction is that `r≠s` in I and in unrestricted III. For each dyad `Q≤R<2Q` we use the following rules:

* `m≥4` gives `k=2`. For `m=3` either `k=2`, or **R divides a nonzero expression in the short slots** and `k=1`.
* `m=2` gives `k≥1`. In I and in `AB≤T` (II or III), if `k=1` we again have a nonzero short expression.
* `m=1` gives `k≥0`; if `k=0` we have a nonzero short expression in every configuration.

Here and below a short expression does not use any of the long variables, even via p. It may use ε; we sum over the two signs.

**Three long.** The collinear triples in the displayed plane are exactly `ABG, CDG, EFG, CEB, DFA` (none extends to four). Y loses a rank only on these triples. X loses it only there, with the additional condition that the translated line pass through zero. The first three then have respective short expressions

    CF−εDE,      BE²+AF²,      BC²+AD².

In X the p-letter is absent or on the same axis. In the first case A,B long requires unrestricted III, so the first expression is nonzero. For `CEB, DFA` the expressions are respectively

    4A²D²F²G+ε,      4B²C²E²G+ε.

Indeed `rs/M≡−ε`. In Y use `4N≡1`; in X the translation forces the p-letter into `A,D,F` or `B,C,E` respectively, giving the same expressions by substitution. The factor 4 precludes zero. For one long, rank loss `k=0` in X requires no p and long G, or p in the opposite slot to the long one (`A,B` or `C,D` or `E,F`). In either face use the other root equation if a root slot is long, either root equation for G, and `CF−εDE` if a coefficient slot is long. In the last case the actual roots are distinct and p is not in them.

**Two long, Y.** In I we have `C≡εE`, `A≡−E²`, `4A²G≡−ε`. In II and III with small M use (4) and `CF≡εDE`, `BC²≡−AD²`, `BE²≡−AF²`. For each omitted pair in the left column the right column is a nonzero multiple of R:

|I|expression|`AB≤T`|expression|
|---|---|---|---|
|C,E|`4A²G+ε`|C,D|`BE²+AF²`|
|C,A|`4GE⁴+ε`|E,F|`BC²+AD²`|
|E,A|`4GC⁴+ε`|C,E|`4A²D²F²G+ε`|
|C,G|`E²+A`|D,F|`4B²C²E²G+ε`|
|E,G|`C²+A`|C,F|`4AB D²E²G−ε`|
|A,G|`C−εE`|D,E|`4AB C²F²G−ε`|
| | |G and one root slot|other root equation|

**Two long, X.** For I, with no p, the rank-one pairs are G and one of A,C,E; use `C−εE` for A, the other root equation for C,E. With p in A, the pairs are `A,G` and `C,E`; use `C−εE` and `4A²G+ε`. With p in C (or symmetrically in E), only `C,G` have rank one; use `E²+A`. For small M without p the rank-one sets lie on one root axis including G, so use the other root equation. With p, by inversion and swapping take p in C, and use the full diagram even if a slot is 1. The translated directions give exactly the maximal rank-one sets

    C,D,G ;   D,E ;   D,F .

Use respectively `BE²+AF²`, `4AB C²F²G−ε`, `4B² C²E²G+ε`, by `r/s≡4AB C²F²G` and `BE²≡−AF²`. This proves the rules. The rank statements alone for two long in unrestricted III follow from distinctness of the plane points (at most one zero after translation).

## 5. Counting the short shifts

When `R≤L^K` is restricted to divisors of a nonzero short expression, at fixed short slots it has `L^o(1)` choices, by the divisor bound for an integer polynomially bounded in L. Using (5) with both weights 1 and summing the short slots by the harmonic bound, the total expected count in a dyad is then

    ≪ L^(m−1+o(1)) / (ℓ Q^k).                                     (8)

This immediately handles `m=1,k=0` and `m=2,k=1` when the short expression is available. If k is larger no short expression is needed for `m=1` (use `O(Q)` moduli). For `m=3,k=1` we will use weighting as well as (8)'s short restriction.

**Hölder bound.** For `m≥2`, choose `0<u<1`, and initially take `θ₀=θ=m^(u−1)`. Let `I_R` be the event of at least one of the factorizations in the chosen configuration and long/short pattern, with some given slot marked for ℓ. Apply Hölder to the weighted count in (5) and to the moment of `v(d)^(−u/(1−u))`, both on `ℓ|N`. This bounds `Pr(I_R)` by the first expectation to power u times the second to power `1−u`, since a hit has count at least one. For the second expectation use

    (m^u)^ω(d) ≤ ∑_{n₁⋯n_m=d} θ^ω(d).

Indeed allocating whole prime powers gives `m^ω(d)` such terms. Apply (5) with m slots, no root conditions, and `m′≤m` long slots. There are at most `R^(m′−ρ)` choices of long classes (for Y one prescribed product), giving the bound `L^(mθ−1+o(1))/ℓ`. For the first expectation the rank bound instead gives `L^(mθ−1+o(1))/(ℓ R^k)`.

Consequently with `a=log Q/w` the total probability over the dyad is at most

    L^[m^u−2 + a(1−ku) + o(1)].                                    (9)

When a nonzero short expression is available, **subtract `au`** from the exponent: sum both expectations over the dyad *before* Hölder, using only `L^o(1)` choices instead of `O(Q)` in the first. Thus `m=3,k=1` costs a negative power by `u=1/2`. This avoids conditioning a moment of d on a particular small divisor. All powers with fixed negative margin sum over `O_K(w)` dyads. Dyads may be clipped at the endpoints; `1−o(1)≤a≤K`.

* For I and II, the remaining cases have `k=2, m≤4`. At `m≤3` use `u=1/2`. Four is critical and treated below.
* For III with `AB≤T`, `k=2, m≤5`, use `u=.15` through `a≤1.03+o(1)` and `u=.75` at `a≥2.7−o(1)`. The respective exponents in (9) are at most `5^.15−2+.70·1.03<−.005` and `5^.75−2−.50·2.7<−.006`, up to `o(1)`.
* For unrestricted III use `u=.014` for `k=2, m≤7`, `a≤1.0001+o(1)`; `7^.014−2+.972·1.0001<−.00028`. At `m=2,k=1` even without a short restriction `u=.5` suffices here.

### The four-long boundary

Take `|u−.5|≤.01` and use

    θ=4^(u−1),     θ₀=6^(u−1).

The distinction at T pays for the **two adaptive coefficient slots** in II. In I there are no short slots, in II at most two, both ≤T. By (5)–(6) the first expectation is

    ≪ (ℓ R²)^−1 L^(4θ−1) w^(6θ₀−4θ) exp((6θ₀−1)J_R).               (10)

Using the two extra short slots as an upper bound when fewer are present is valid up to a constant: `log w+J_R≥−O(1)` by Mertens. For the second expectation allocate prime powers to four slots as before but apply (5) with weights `θ` and **`6^u/4`** on large and small primes respectively. They are in the allowed range. This gives (10) **without** `R^−2`, since `4·6^u/4=6θ₀`. Terms with fewer than four long have a fixed power saving in L (the other losses are at most fixed powers of w) and can be absorbed. Hence Hölder bounds the probability at R by

    ≪ ℓ^−1 R^(−2u) L^(4^u−1) w^(6^u−4^u) exp((6^u−1)J_R).           (11)

**Averaging the sign cost.** Uniformly for `0≤c≤2` on the dyads here,

    ∑_{R prime power ∼Q, R>ℓ} exp(c J_R) ≪ Q w^−.98.               (12)

To see this, first bound the 100th moment over **all integers** R using the same prime sum, allowing zero symbols. For `y=exp((log Q)^.9999)` the primes above y cost `≪(log Q)^.02` by Mertens since `ℓ≤2Q`. For the remaining primes above 400 majorize `exp(100cχ(q)/q)` by `(1+100cχ(q)/q)exp(O(1/q²))`. The finitely many smaller primes cost a constant. Expand the product. For squarefree `1<d≤√Q` the character in R has zero sum on a full period d, so the total absolute rounding cost is at most `∑_{d≤√Q}200^ω(d)≤Q^(.5+o(1))`. The absolute coefficient mass for larger d is bounded by

    Q^(−1/(2 log y)) ∏_{q≤y}(1+200 q^(1/log y)/q) = o(1),

since the negative log grows as a positive power of `log Q` and the positive log is `O(log log y)`. Thus the full moment is `≪Q(log Q)^.02`. Hölder with `O(Q/log Q)` prime powers proves (12), since `log Q≍_K w`.

Put `a₀=log 4`. The exponent `4^u−2+a(1−2u)` vanishes at `u=.5`; its derivative there is `2(a₀−a)` and the second derivative is bounded by 5 in the chosen interval. Taking `u=.5+sgn(a−a₀) min(.01,|a−a₀|/5)` makes it at most `−c_K(a−a₀)²` for some fixed positive `c_K`, by Taylor's formula and `a≤K`. Throughout `6^u−4^u<.47`. By (11)–(12) each dyad therefore costs

    ≪ w^(.47−.98) exp(−c_K w(a−a₀)²).

The a-spacing is `(log 2)/w`, so summing costs `O_K(w^−.01)=o(1)`. This is why the prime-power restriction and the small-prime tilt both matter to the argument.

**Repeats at small M.** To finish the small range of §1(2), if `r=s` then a p-letter in the roots is impossible and `B(r)²|N`. If `B(r)≤Z₀`, at fixed `A,B,C,D≤Z₀` a divisor of `BC²+AD²` supplies R, so only G is long and (8) applies. For larger `B(r)` we use a sparse-square estimate as follows. Write `n=B(r)`, and fix R. For `Z₀<n≤X^.1`, the condition `n²|N` imposes a reduced class of p modulo `n²` (otherwise impossible), since `(R,N)=1`. Counting integers by CRT with W costs at most

    ≪ X Δ · 3^ω(n)/n².

Indeed each prime of W dividing n costs at most a bounded factor 3 relative to uniform at that prime (absorb the fixed 840), and the combined modulus is `≤X^.101`. This also follows by counting the admissible classes of W compatible with the specified class. For `n>X^.1` count integers N up to `O(XL^K)` by the same square divisibility without the CRT, giving `O(X^.9 L^K)` per R. Divide by (3), sum over `R≤L^K`, and use the divisor bound for the convergent tail starting at `Z₀=L^(4K)`; the result is `o(1)`. No control of individual large prime factors of a cofactor has been assumed.

## 6. The tail: integer boxes and elimination

Here `Q≤R<2Q`, `Q≥L^K/2`. We no longer extract ℓ or even require the link. Treat I and **all** `AB≤T`, including both rational roots, repetitions and either X-letter sign. The expressions of §4 are now in the full slots. We give the details to keep the large-R assertion independent of any classification at unrestricted rational M.

First `R≪X²`. In Y the payment of §1 has `U<V`, `N=A′UV` and `R|4A′U²+1`. Since `4A′U²<4N=pR+1`, the quotient k of `4A′U²+1` by R is at most p. Then `4A′Ut=p+k≤2p`, so `R≤4A′U²+1≤p²+1`. In X the bound is automatic.

Use dyadic boxes of the seven slots (a slot fixed to 1 costs 1), with sizes also denoted by the slot letters in estimates. Their product is `≍XQ^ρ`; `O(L⁷)` boxes suffice per Q. The number of p is bounded by the number of tuples including R. We describe first the **volume savings** ignoring population restrictions. Two devices:

* For a specified R, fixing all but independent columns saves `≫∏min(Q,V)` over volume, V their sizes, by the bounded-minor argument in §4 and `O(1+V/Q)` choices per class. Summing over R costs `O(Q)`.
* If R divides a nonzero expression in fixed coordinates of sizes `≤Q`, there are instead only `Q^o(1)` choices of R by the divisor bound. This is used **before** freeing the omitted variables. Coefficients `A,B` in the small-M case are `≤T≤Q^.00002` and always fixed for the purpose of elimination there.

**X.** If the columns of sizes `>Q` have rank two, sum over R saving `Q²`. Otherwise in the following list a nonzero expression omits the entire rank-one set (subsets allowed). It also applies when that set contains just a zero column or is empty.

* I with p absent: the three sets `AG, CG, EG` and expressions of §4. With p in A: `AG, CE` of §4. With p in C: `CG, E, A` respectively use `E²+A`, `4AC²G−ε`, `4C²E²G+ε`. Swap for p in E.
* Small M with p absent: each root axis together with G, using the other root equation. With p in C by inversion and swapping: the three sets and expressions in §4.

Explicitly let S be the slots of size `>Q`. We must save on a **nonzero** column omitted from the expression fixing R. If S contains a nonzero column, take any listed set containing S, and save on that column in S. In particular with p in A in I this uses `C−εE` for `S⊆AG`, but `4A²G+ε` for `S⊆CE`. The cost of choosing R is `Q^o(1)` and the saving is `≫Q`.

Otherwise S is empty or consists only of a zero column. First locate a nonzero column of size `≫Q^.3` by a divisibility, then **use a different expression** omitting both that column and S to choose R:

* I without p: `S⊆G`. Take the larger of C,A by `R|C²+A`. If C, fix R from `E²+A`; if A, from `C−εE`.
* I with p in A: S is empty. Take the larger of C,E by `R|C−εE`, and fix R from `4A²G+ε`. With p in C: S is empty. Take the larger of E,A by `R|E²+A`; if E fix R from `4AC²G−ε`, if A from `4C²E²G+ε`. Interchange the roots for p in E.
* Small M without p: `S⊆G`. Take the larger of C,D by `R|BC²+AD²`, and fix R from `BE²+AF²`. With p in C: `S⊆D`. Take the larger of E,F by `R|BE²+AF²`. If E fix R from `4AB C²F²G−ε`, if F from `4B² C²E²G+ε`. To reach this case, exchange the roots if p occurs in the second, and invert both roots and M if p occurs in the denominator of the first; this preserves cost, sign and `AB≤T`.

The locating expressions are nonzero multiples of R, using distinctness in I and the bound on A,B in small M. Thus the sizes claimed follow. The second expressions use only sizes `≤Q`, so R costs `Q^o(1)` and the saved factor is `≫Q^.3`. This handles X.

**Y, I.** If at least three slots exceed Q then their columns have rank three by §4; save `Q³` and sum R. Otherwise omit the largest two slots and use §4's table; R costs `Q^o(1)`. The larger size is `≫Q` by `C−εE` (take C larger), the second `≫√Q` by `A+E²`. The saving is `≫Q^1.5`.

**Y, small M.** For three sizes exceeding Q, either use three independent columns or the triple is `CDG` or `EFG`. In the latter cases obtain R from the other root equation in the remaining small slots and save `Q²` on two of the large slots. Four such sizes always give rank three. Now assume at most two exceed Q. Each of `max(C,D),max(E,F)` exceeds `Q^.499` by the root equations for sufficiently large Q. If the two largest sizes among `C,D,E,F,G` have product `≥Q^1.005`, omit them. The small-M table gives `Q^o(1)` choices of R and the saving is `≫Q^1.005` even after clipping both sizes at Q.

**The remaining Y corner.** All five sizes are now `≤Q^.507`. Among the four root slots the product of the smaller entry from each root is `≥Q^.24`: for **any** one entry from each, the table gives a nonzero multiple of R of shape `4G` times their squared product times a coefficient `≤T²`, plus or minus one. Thus the product of the three largest root sizes exceeds `Q^1.11` eventually. Swap the roots and invert both with M if needed to make D the smallest. Put

    nR=BC²+AD²,    iR=CF−εDE,    jR=BCE+εADF.

These are integers, `n>0`, `n,|i|,|j|≤Q^.016` for large Q. Fix A,B,D,G,n,i,j. The linear equations give

    nF=BCi+εDj,        nE=Cj−εADi.

Reduce `4A²D²GF²+ε≡0` after multiplying by `n²` and using `BC²≡−AD²`. We get `S+U C≡0`, where

    S=4A²D⁴G(j²−ABi²)+ε n²,       U=8ε A²B D³G i j.

Hence `R|B S²+A D² U²`. The dividend is positive: if i vanishes then `ε=+1` and `S>0`, if j vanishes then `ε=−1` and `S<0`; otherwise U is nonzero. This gives `Q^o(1)` choices of R, then C from n, and E,F above. The three omitted root sizes cost `Q^(.048+o(1))` instead of `≥Q^1.11`. This argument does not divide by n modulo R or assume the roots distinct.

### Paying for the population restriction

After the modulus count, all the savings just proved give `≪X Q^(−.005+o(1))` per box. For `Q>X^.01` this suffices even against (3) after summing boxes and dyads. For `Q≤X^.01` we explain how to retain a factor Δ at log-power cost. The small corner above is then impossible since a largest slot H is `≫X^.14` by the product. In every remaining count we can leave H to be chosen **last**, in one specified class modulo R or unrestricted: in the full-rank cases with the sum over R choose an independent basis among sizes `>Q` including H if its column is nonzero. In the rank-deficient cases the expression fixing R omits every slot of size `>Q`; choose H as a saved column in X if nonzero, and among the two saved in Y. When the X column is zero, H remains free. In all cases the other saved columns have at most boundedly many class choices jointly with H after fixing R and the remaining slots.

Write P for the product of the other slots. Then in the progression for H the input `p=4PH−R` or `(4PH−1)/R` permutes residues at every prime `7<q≤ℓ` not dividing PR (in Y integrality was already imposed). Counting by CRT with W therefore gains at least the factor expressed by the following upper bound on the new count relative to the old interval bound:

    ≪ Δ · 2^ω(P).

Indeed at most one base prime of R is omitted besides primes of P; the period in H is at most `RW≪H`. For an unrestricted X column one can just count without prescribing a class. To sum the extra weight, use `2^ω(P)≤∏_{V≠H}2^ω(v)` over the other slots v. A saved slot of size `≤Q²` costs only `Q^o(1)` by the divisor bound. A saved larger slot has mean `≪L` in each prescribed unit class by Shiu as in (7), since `R≪V^.5`. Unrestricted slots have the same mean bound by the ordinary divisor sum. The estimates for R fixed by short slots were uniform in those slots. Thus the population count per dyad including boxes is `≪XΔ L^14 Q^(−.005+o(1))`. The definition of K gives `o(|𝒫|)` on summation. This proves §1.

## 7. Remaining exit

On these examples, to use **the forced square `−ℓ` itself** in the disjoint pair test one needs two genuine fractions (both numerators and both denominators greater than one) on one and the same integer in (2). The proof does not rule that out. In fact (9) with five long slots has optimized exponent positive around `a=1.8`: its minimum over `0≤u≤1` is attained at `5^u=3.6/log 5` and exceeds .2. This is a limit of the upper bound, not a predicted lower bound. Conversely a second nonresidue in N or a freely generated root class supplies neither fraction. For the unrestricted-M escape one could instead seek a direct `−1` ratio, permitting a repeated root or changing the link; (1) with unrestricted repeated 1 is just that original payment. The estimates above do not show that the remaining alternatives can be forced at a prescribed prime.
