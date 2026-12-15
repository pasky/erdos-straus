## §0

Result: With both heights allowed to be `P^{1+o(1)}`, fixed-delay pairs specialize at **any positive rate** under §7 (7) (e.g. comparable height multipliers) or when `m+1` is a prime other than p; two-pole ratios are eventually identical even without matching above the sharp rates `1/14` (`1/35` for primes `p≥13`).  Label: CONDITIONAL on rational-point truncated Vojta as in `notes/z108/GEOM.md` (4) for rigidity; examples PROVED unconditionally.
Scope: A fixed prime, h=4 or 8, j→1 profinitely, no assumption on the second phase. The constants are sharp for **ratio equality**, not for specializing to p. No existence theorem for a prescribed insoluble or unknown input.
Review: cross-model, `data/z109/xreview/REVIEW_PAIR_OPUS.md` (`a0b36a9bc`, ACCEPT at stated labels on `63c57536d` and `899619655`; finite coverage and incomplete optional enumeration there). Clarifications applied.
Triage: METHOD-CX (sharp fixed-delay repulsion and its exceptions)
STATUS delta: none

# PAIR — the second row really can move

## 1. Statement

Use `notes/z108/GEOM.md` §§1–2,8–10 (base `022a2180d8b8184b7e13393b710ad13ca3dc8871`). Throughout fix `p≥5` prime, `h∈{4,8}`, `m≥1`; let `j→∞`, `j→1` in `ℤ̂`, `s=j+m`, `P=p^j`. At each order `i=j,s` take positive `u∈ℤ[1/p]^3` with `t_l=1/u_l`, `Σ t_l=h`, `v_p(t_l)∈{0,i}` with both values present and the sum of the terms of valuation i also of valuation i. Require `t₁,t₂≥η>0`, `max u_l≤(p^i)^{1+o(1)}`. Suppose

    ‖t(j)−t(s)‖∞ ≪ P^{-δ},     δ>0 fixed.                         (1)

**Theorem.** Under (4) of GEOM, if both rows have two poles, their ratios `v=t₁(j)/t₂(j)`, `w=t₁(s)/t₂(s)` eventually coincide whenever

    δ > max(1/35, 1/(2d_p)),                                       (2)

where `d_p=p` for `p≡3 mod 4` and `d_p=3p` for `p≡1 mod 4`. In particular `δ>1/14` always suffices and `δ>1/35` suffices at `p≥13` (both 13 and 17 are 1 modulo 4). Even **arbitrarily small** positive δ suffices for equality unless a divisor `e|m+1` in §3 allows a signed totient balance or an exceptional quadratic splitting. For instance no exception is possible if `m+1<7` or if `m+1` is a power of an odd prime other than p. At odd m no two-pole second rows are possible eventually.

Under (2), allowing either pole type, existence of pairs (for some fixed m and some `δ` as in (2)) is equivalent to `E(h,p)`, i.e. `h/p` a sum of three positive integer reciprocals. The old fixed-delay condition asked for `max u_l=O(p^i)`; replacing this by `≤(p^i)^{1+o(1)}` is the point here. The old (stronger height) criterion at **any** positive rate is unchanged. For the new height at small δ we distinguish two questions: does the second ratio have to equal the first (no, §5), and must the first itself be bounded in height? Equality is only a sufficient mechanism.

**Reduction.** One pole in the first row already specializes along an infinite subsequence by GEOM §8. One pole in the second row likewise supplies a fixed rational target for the first row on a subsequence, by GEOM §§2,8; use §1 B there, with the stated Vojta hypothesis. For two poles write

    v=A/B,   w=A'/B'    in lowest terms,     v,w ≍ 1,
    N₁=1+k₁P,     N₂=1+k₂p^m P,    kᵢ∈ℕ,   p∤kᵢ,   kᵢ=P^{o(1)},
    hAB|N₁,  k₁|A+B,  p∤A+B;     hA'B'|N₂,  k₂|A'+B',  p∤A'+B'.   (3)

This is exactly GEOM (3) at each order; the integer u-coordinate must be third by the two lower bounds. Conversely (3) gives the rows with third share `h/Nᵢ`. An even order n in such a row is impossible. Indeed its k satisfies `k≡−1 mod 4` and `A≡−B mod k` (using generic A,B for this row). Every odd prime `q|AB` has `(-k/q)=1` by `q|1+kp^n`, hence `(q/k)=1` by reciprocity. If `2|AB`, `8|1+kp^n` forces `k≡7 mod 8`, hence `(2/k)=1` too. This contradicts `(AB/k)=(-1/k)=−1` (Jacobi symbols). Thus m is even.

When `v=w`, the cancellation using **both** rows is

    hAB | k₂p^m−k₁ ≠ 0,     |k₂p^m−k₁| ≤ p^m(A+B).                (4)

Hence both A and B, and then both k's, are bounded, without using any height bound on the rows here. On a constant subsequence specialize `hAB|1+k₁p^j` to `hAB|1+k₁p` by the order of p modulo `hAB`. This gives the solution at p. The forward implication uses GEOM §2 with a period m and any `δ<1`.

## 2. Reducing the mismatch to signed factors

Here are details on the needed extension of GEOM §§9–10; no effective exceptional set is used. Work along any subsequence with `v≠w`. Use the symbols of GEOM §9 with `c₁=k₁, c₂=k₂p^m, x=P, r=w/v` (inverting their r makes no difference). Their (9) holds, `|r−1|≪P^{-δ}` and `c₁≠c₂` with heights `o(log P)`. Their relative-dimension-two argument uses only these facts and (4) of GEOM, not a phase condition on s. In relative dimension one the same generic-curve argument through GEOM (12) supplies, on an infinite subsequence, a degree d independent of the index and rational `T_i` with

    x=αT_i^d,    r=R(T_i),   supp(div R) ⊂ {0,∞, 1+c₁αT^d=0, 1+c₂αT^d=0}.

All coefficients have logarithmic height `o(log P)` and degrees are bounded. This is the **moving** Stein-base version of (12): its inputs are rational truncated Vojta on the resolutions there, characteristic-zero resolution and generic smoothness, the height machine and generic-curve Riemann–Roch. It is not obtained by applying a fixed-coefficient exceptional set separately at each index. Shrink the base as there. `ord_p T_i=(j−ord_p α)/d→∞`; the first binomial is irreducible since `ord_p(c₁α)≡j≡1 mod d` eventually. Thus

    r=γ T_i^a N₁^b Q(T_i),

with bounded integer exponents, Q a product of bounded signed powers of irreducible factors of the second binomial, each normalized to constant 1. These factors have coefficient heights `o(log P)` by fixed-degree polynomial factor height bounds (or Gauss's lemma and the root bound), as does γ. Since `ord_p r=0` and `Q(T_i)` has p-valuation zero eventually, `a=0`.

For clarity, outside no moving bad set, the sum over primes l of `max(0, |ord_l Q(T_i)|−C ord_l N₂) log l` is `o(log P)` for some fixed C: bound negative valuations of each evaluated factor using its coefficients and `d ord_l T_i=−ord_l α` at `l≠p`, then positive valuations by the product of all factors, `N₂`. Consequently GEOM (13)'s prime-wise split gives `h(v N₁^b)=o(log P)` (h here denotes logarithmic height): where `ord_l N₁≤ord_l N₂` use `|ord_l v|≤ord_l N₁`, otherwise use `v N₁^b=w/(γQ(T_i))`. The overlap costs `O(log gcd(N₁,N₂))=o(log P)` by (4)'s difference even without ratio equality. Thus `b=0` by `v≍1` and `v` itself has subpower height.

In fact **all remaining powers in Q are 0 or ±1**. The second binomial is squarefree; the logarithmic overlap between any two different factor values is `o(log P)` by their Bézout identity with coefficient heights `o(log P)` (invert a bounded Sylvester matrix, and again use the valuation of `T_i` away from p). Each nonconstant factor of degree l has absolute value `P^{l/d+o(1)}` by dominance of its leading term, with negative finite valuations of total weight `o(log P)`. Thus it has `≫log P` positive valuation mass, almost all private, where `|ord_l w|≤ord_l N₂` bounds the absolute exponent by one since `v,γ` have small height. More explicitly, on primes where that factor has positive order n, the excess `(|exponent|−1)n` is bounded by the valuations of v,γ in absolute value and a constant times the sum of other absolute factor valuations; discard primes where any other absolute valuation exceeds n (the lost n costs `o(log P)` by overlap and negative mass). Sum with log weights.

The degrees in the numerator and denominator of Q agree by `r≍1`. Change variable to `T=T_i Z`; the normalized factors now multiply to `1+k₂p^s Z^d`. Each factor has **positive** leading coefficient (no positive real roots, constant 1) of modulus `(k₂p^s)^{l/d}` since all roots have the same modulus. Hence the leading ratio is 1, and `Q(T_i)=1+O(P^{-1/d+o(1)})` by expanding in inverse roots of the same size, or simply by the coefficient bounds before change of variable. Thus `γ=1` eventually by rational spacing, since `r−1` is power-small. We have proved

    w/v = F(1)/G(1),    F G | 1+k₂p^s Z^d,    deg F = deg G,         (5)

with F,G relatively prime products of different irreducible factors normalized to constant 1. These factors are integral by Gauss's lemma. Importantly, the leading term removes γ from **w/v**, not v from w. The argument applies on a further infinite subsequence of any putative countersequence.

## 3. Rational factors and the exceptional halves

Set `e=gcd(d,{ord_l(k₂p^s): l prime})`, `D=d/e`, `a=(k₂p^s)^{1/e}`. Since `p∤k₂`, `e|s`; eventually `e|m+1` by the first phase, so e is odd. Also `a≡3 mod 4`, `ord_p a=s/e` odd. Let `d₀` be its squarefree part; then `d₀≡3 mod 4`, `p|d₀`, `d₀≥d_p`. Use

    1+(a Z^D)^e = ∏_{u|e} Φ_{2u}(a Z^D).                           (6)

Each term is irreducible over ℚ **except** when `2|D` and `d₀|u`; in that case it splits into two irreducibles of equal degree. To verify, over `K=ℚ(ζ_u)` take `Z^D=−ζ_u/a` for a primitive u-th root of unity. By the binomial irreducibility criterion (Capelli), no odd prime `q|D` can cause splitting: otherwise `a^{1/q}` lies in a cyclotomic field upon adjoining roots of unity. Yet some valuation of a is not divisible by q by definition of e, so `X^q−a` is irreducible and the positive real root generates a nonnormal extension. The `−4K⁴` exception is impossible by valuation above 2, unramified in K, since a is odd. For even D the square test is `√(−a)∈K`, i.e. `d₀|u` by the quadratic conductor criterion (fundamental discriminant `−d₀`). In this case each square-root equation of degree `D/2` is irreducible by the same test: an additional square would put `a^{1/4}` in a cyclotomic field, again impossible by its odd p-valuation and nonnormality; the 2-adic unit test is unchanged. Taking the orbit over ℚ proves the assertion, since any root already recovers `ζ_u`.

Assign to each irreducible the weight `1,−1,0` according as it belongs to `F,G,neither`. There are two cases.

**Equal weights within every split pair.** Then (5) is a product `∏_{u|e} Φ_{2u}(a)^{ε_u}` with `ε_u∈{0,±1}`, `Σ ε_u φ(u)=0`, not all zero. In §4 we prove that the contact rate is exactly `1/R` on a fixed-pattern subsequence for some odd `R|e`, `R≥35`.

**Different weights within a split pair.** Here `d₀|e`, so `d₀` and all orbit patterns can be fixed on a subsequence. In the variable `Y=√a Z^{D/2}`, the roots are `±iρ` with `ρ^e=1`. For ρ of exact order u, `ρ=ζ_u^b`, the difference of the weights at `+iρ` and `−iρ` is zero unless `d₀|u`; when `d₀|u` it is `Δ_u χ(b)` with `χ` the primitive quadratic character of conductor `d₀`. Indeed in `Z^{D/2}` the two signs multiply `ρ/√(−a)`, and Galois acts on the square root by χ. Denote this weight difference function on e-th roots by f. It is not identically zero. Its discrete Fourier sums `S_n=Σ f(ρ)ρ^n` have some nonzero entry by invertibility. Since `f(ρ^b)=χ(b)f(ρ)` for units b modulo e, such an entry at n implies one at `g=gcd(n,e)` and `d₀|e/g`: the stabilizer `b≡1 mod e/g` must be in the kernel of χ. Thus some **odd** `g≤e/d₀` works.

The log expansion of the normalized, equal-degree ratio at `Y=√a` has order-n coefficient `−Σ weight(root) root^n/n` in `Y^{-1}`; for odd n this is `−i^n S_n/n`. The first nonzero coefficient therefore occurs no later than g. Patterns are fixed and `a=P^{1/e+o(1)}`, so `|w/v−1|=P^{-β+o(1)}` for some `β≤1/(2d₀)`. This includes the case where an even term appears earlier. Together with §4 this proves (2). For an odd prime power `m+1` prime to p no splitting can occur, and `1,φ(q),φ(q²),…` are superincreasing for odd q, precluding a balance.

## 4. Sharp signed totient gap

In the first case of §3 expand the product by Möbius inversion into `∏_{r|e}(1+a^{e/r})^{b_r}`. Then

    Σ b_r/r = 0,      E_t := Σ_{r|t} b_r = ε_{e/t} ∈ {0,±1}   (t|e).

The largest `R` with `b_R≠0` gives a nonzero leading term `b_R a^{-e/R}` after the degree cancellation. We claim `R≥35`.

Suppose `R<35` and restrict indices to divisors of the lcm of the support. If a maximal prime power `q^a` in that lcm occurs only in the index `q^a`, clearing denominators gives `q|b_{q^a}`, impossible since `|E_{q^a}−E_{q^{a−1}}|≤2`. Thus the only possible prime powers are `3,9,5,7,11`. For q=7 or 11 the only multiples are q and 3q. Clearing denominators now gives

    0 ≡ 3b_q+b_{3q} = 2(E_q−E₁)+(E_{3q}−E₃) mod q,

with absolute value at most 6 (if only q occurs use the preceding single-index test). So these terms contribute exactly zero to the rational sum and can be dropped, preserving the E bounds on the restricted divisors. Do this for both q. Then 9 if present occurs only alone and is impossible. What remains is supported on divisors of 15, with totients `1,2,4,8`, so all remaining E's vanish by degree balance. In particular `E₁=E₃=0` if the q-pairs were dropped (indices absent from the lcm may be included with zero b). Their displayed equations now force `E_q=E_{3q}=0`, so the original support was empty. This proves the claim without a search.

## 5. Two actual counterexamples to exact equality at the endpoints

Take `j=1+n!` for n large, `k₁=k₂=1`, `A=B=1`. Both examples work for **each** h=4 and 8. We give `A',B'` whose ratio differs from 1 by the claimed order, so the max share distance does too by (3). All heights are even `O(p^i)`.

* `p=7`, `m=6`, `X=7^{(j−1)/14}`. Take `A'=F(X)`, `B'=F(−X)` where `F=343X⁶+343X⁵+147X⁴+49X³+21X²+7X+1`. Then `N₂=(1+7X²)F(X)F(−X)`. Both values are positive odd, 1 mod 7; their resultant has absolute value `2⁶·7²¹`, so they are coprime. The omitted factor is divisible by 8. The ratio defect is asymptotic to `2/X`, of rate **1/14**.
* `p=23`, `m=104`, `X=23^{s/105}`. Take `A'=Φ₃₀(X)Φ₁₄(X)`, `B'=Φ₄₂(X)Φ₆(X)`. Their product divides `N₂=1+X^{105}` with a cofactor divisible by `1+X`, hence by 8; both values are positive and 1 mod 23. The resultant is `18225=3⁶·5²`; `B'=X¹⁴−X⁷+1` has no root modulo 5 and modulo 3 can vanish only at `X≡−1`, where `A'` is nonzero modulo 3. Both products are monic of degree 14 and `A'−B'` has leading term `−X¹¹`, giving rate **1/35**.

These are not false positives for `E(h,p)`; both first rows already come from a solution. The two examples show why interpreting a sharp contact theorem as eventual equality at every positive rate would be incorrect. See §7 for specialization even without equality.

## 6. Screens, dependencies, replay

| `data/z58/screens` | Scope |
|---|---|
| F1 odd squares | Not prime inputs; even orders for (3) excluded by the Jacobi argument in §1. |
| F2 numerator 8 | No numerator-uniform existence claim. Both **sharpness** examples work for 8; no critical pairs above (2) at the failures 131,241 under the stated input. No restriction to the C-even line at `r8_zeros_1e10`. |
| F3 composite zeros | No composite base, in particular none of `composite_zeros_le8e6`; one p-valuation is essential. |
| F4 prime zeros | No restriction to (★) or 𝔊* at any `star_prime_zeros` or `gstar_zeros`; only arbitrary full solutions transfer. |

Dependencies: GEOM (4) is a hypothesis, not discharged by any Lean verification here. Classical other inputs in §§2–3: Capelli's binomial criterion, cyclotomic Galois theory and the quadratic conductor formula. The exceptional splitting is classical Aurifeuillian factorization; no priority claim. No Hu count, Kummer GRH or uniform-in-p input. Replay the two finite polynomial checks in §5 with `ulimit -v 900000; timeout 30 uv run --offline --no-project python scripts/z109_pair.py` (SymPy, one author engine). No census or exceptional-set computation.

## 7. Arbitrarily small rates: matching or separation of heights

Keep the hypotheses of §1, **without** (2). Here is an extension in terms of actual heights. Write `H_i=max(2,(max u_l)/p^i)` at order i. These may a priori grow arbitrarily fast subject to `log H_i=o(i)`. On two-pole rows `H_j≍2+k₁`, `H_s≍2+k₂`, since the integer coordinate is `N/h` and the others are bounded.

**Matched-height theorem.** Under the same Vojta input, if for some `0<ε<δ<1`

    H_j ≫ H_s^{1−δ+ε},         log H_j = O(log H_s),               (7)

then pairs with the stated fixed delay imply `E(h,p)`. In particular comparability of the heights, or `log H_j ∼ log H_s`, suffices. For two poles **both multipliers are eventually bounded** under (7), even though equality of the ratios can fail. The converse with some fixed delay satisfying (7) follows from the same lifts as in §1 (one can always use comparability). This upgrades the absolute constant ceilings of GEOM §8 to a condition on growth relative to each other. No uniformity of implied constants over p or m is asserted. For an alternative with **no** matching rule and any `δ∈(0,1)`, ask for some fixed delay with `m+1` prime different from p: this too is equivalent to `E(h,p)` by §1, since Dirichlet gives such `m` divisible by any required lift period. Neither argument allows m to vary between pairs.

Here are the stronger separation laws behind (7). It suffices to study two-pole pairs; use the one-pole reductions of §1 otherwise. On any subsequence with `max(A+B,k₂)→∞`, (4) and `k₂|A+B` in the equal-ratio case exclude equal ratios eventually, so pass to the fixed patterns of §§2–3. Put

    S=A+B,     g=gcd(k₁,k₂),    D₀=k₁−p^m k₂≠0.

First, **the square** in the following divisibility cannot just be omitted in the argument:

    hAB | (D₀/g)²,      S ≪ |D₀|/g.                             (8)

Indeed `v=w G(1)/F(1)` gives `AB|A'B' F(1)G(1)` after reduction, so `hAB|N₂²` by (3),(5). Also `hAB|N₁`. Use `D₀ P=N₁−N₂` and `g|k₁`, so `gP` is coprime to `hAB`. Comparability of A,B gives the inequality. A prime in A could occur both in `A'` and `G(1)`; merely knowing that `F(1)G(1)|N₂` does not prevent this.

Second, for the actual ratio defect `|w/v−1|=P^{-β+o(1)}`, so `β≥δ`, we have a positive integer L with

    L | k₂,      L | S,       L ≍ k₂^β.                          (9)

The reason is a return at **zero** of exactly the same order as the contact at infinity. Write `k₂=l^e`, `a=l p^{s/e}` as in §3. In the equal-weight case set `U=a`, `b=e`, `l₀=l`. Then F(1),G(1) are values of fixed products of cyclotomic polynomials in U, constant 1. In the unequal-weight case set

    b=2e,    l₀=√(l p/d₀),    U=√(a/d₀)=l₀ p^{(s/e−1)/2}.

Here `d₀` is the squarefree part of `lp` because `s/e` is odd, so `l₀` is integral, `l=(d₀/p)l₀²`, and F(1),G(1) are values of fixed integral polynomials in U, constant 1. Indeed these are precisely the rational products from the root orbits in §3 written with `Y=√d₀ U`; they divide `1+(d₀ U²)^e` with constant 1, so are integral by Gauss. The variable `U=P^{1/b+o(1)}`.

In either case write these fixed polynomials `f(U),g₀(U)`. In the first case their roots are on the unit circle; in the second this holds in variable Y. Each is real, with no positive root; conjugation then pairs inverse roots on the circle, and the leading coefficient in the unit-circle variable is 1. Thus the equal-degree polynomials are self-reciprocal in that variable. If their degree is n and `f−g₀` has degree `n−r₀`, the difference has order **exactly** `r₀` at 0 as well, unchanged by the constant rescaling. Hence `β=r₀/b`, `1≤r₀≤b`. Take `L=l₀^{r₀}`. This divides `k₂`, is comparable to `k₂^β` (the possible `d₀|m+1` in the split case are bounded), and divides `f(U)−g₀(U)`. Now `k₂|A'+B'` implies `k₂|A f(U)+B g₀(U)`. Since `f(U)≡g₀(U)≡1 mod l₀`, we obtain `L|A+B`, as required. This uses the order at zero, not just the value there.

**Growing second coefficient.** As `k₁|S`, (8)–(9) give

    L k₁/g ≤ S ≪ (k₁+p^m k₂)/g.

Therefore if `k₂→∞`, then `k₁≪k₂^{1−β}≤k₂^{1−δ}` on this subsequence, contradicting the first part of (7). If `k₂` is bounded then (7) directly bounds `k₁`. These two cases exclude any subsequence with an unbounded multiplier, by passing to one where the maximum tends to infinity and using `k₁|S`. This proves the theorem.

**Growing first coefficient only.** There is another conclusion even without the upper restriction in (7). Suppose only `H_j ≫ H_s^{1−δ+ε}`. On any escaping subsequence of two-pole ratios `S→∞`, necessarily `k₂` stays bounded and `k₁→∞`. By (8) and `S≥k₁`, both

    d=S/k₁,     q=D₀²/(AB)

are bounded positive integers, `h|q`. Pass to constant `d,q,k₂`. Every limit v₀ of these escaping first ratios satisfies

    (1+v₀)² = q d² v₀,     (−q/p)=−1.                           (10)

The first assertion follows from `S²/(AB)=q d²(k₁/D₀)²`. For the second, `p∤q` since `p∤k₁`. Each odd prime `r|AB` has `(-k₁p/r)=1` by (3) and odd j, hence `(r/k₁p)=1` by `k₁p≡−1 mod 4` and reciprocity. For 2 use `k₁p≡−1 mod 8` when `2|AB`. Thus `(AB/p)=(AB/k₁)=(-1/k₁)=−(-1/p)`. Since `qAB=D₀²` this gives (10). Moreover `h²|q` if neither F nor G uses the `u=1` factor of (6), in particular when `p∤m+1`: in the full-weight case `ε₁=0` by parity of the totient balance. All the other factors are odd at evaluation since `Φ_{2u}(1)=1` for odd `u>1`; hence `ord₂ AB=ord₂ A'B'`, so `ord₂ D₀≥ord₂(hAB)`.

The list (10) is finite even with no a priori bound on the implied constants: `q d²≤h²/(η(h−η))` by the share bounds in the limit. A rational root of the monic integral quadratic must be 1, which requires `q d²=4`, `h=4`, `p≡3 mod 4` by (10), already soluble by (3) with `A=B=k₁=1`. Thus under the lower restriction alone, any cluster point outside the finite list of **irrational** quadratic exceptions implies `E(h,p)`. For instance it suffices to have `H_s≪H_j` and a rational or transcendental limit. For a fixed exceptional triple there is an exact Pell constraint: write `q=ab z²` with a,b squarefree coprime, `A=a x², B=b y²` by the square relation and coprimality. Since `D₀>0` eventually,

    a x²+b y²−d ab z x y = d p^m k₂.

This necessary condition is not a construction: the two order-dependent divisibilities in (3) must still hold.

**What remains.** For arbitrary asymmetric subpower growth and arbitrarily small δ this does not settle the implication to `E(h,p)`. A countersequence must survive either the growing-`k₂` bound and exact perfect-power and divisor restrictions, or the bounded-`k₂` Pell alternative. The equal leading coefficients in §2 do not fix v: they fix the scalar of **w/v**. All screens in §6 apply unchanged; no additional numerical input is used.
