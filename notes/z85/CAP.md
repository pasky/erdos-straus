Result: A power-saving dispersion estimate after removing low conductors gives a polylogarithmic **log cap** without Chowla; at a hard prime with least nonresidue q one may take scale log q, and with Dirichlet GRH also keep the same window polynomial in q.            Label: PROVED (rel. §1–3: Heath-Brown identity, primitive multiplicative large sieve, rational-function Weil, Gallagher (G) as in H4_NOT_POLYLOG, PNT; §4–6 also z80 TZ/Stark prime supply, z81 I/P and z84 §6 packet algebra; smaller radical scale and polynomial-q window rel. Lean-checked Dirichlet GRH per z84 LIT_SCOUT §2, unrefereed).
Scope: Pointwise positive capped relaxation, not bounded cap, not ES. Absolute large power C, not every C>2 as under Chowla. No effective onset or external priority claimed.
Review: cross-model Opus ACCEPT WITH MINOR FIXES (`data/z85/xreview/REVIEW_CAP_OPUS.md`, candidate 68419f0a3; C2–C7 and exposition addressed here); independent second Opus audit of §§1–3 only (`data/z85/xreview/REVIEW_CAP_DISPERSION_OPUS2.md`, same candidate; grouping and harmonic loss clarified).
Triage: RECORD (repository comparison)
STATUS delta: §1B capped relaxation: PROVED rel. CAP §§1–6 inputs: for some absolute C, log(1+e) ≪ (log U)^C at U=log rad(n) (root 1 or prime power), and at hard primes at U=log q for q the least nonresidue (unrestricted root); rel. Dirichlet GRH also at U=log₂ rad(n) with root 1 or prime power, and the log q bound simultaneously with m=q^O(1). This is a polylog **log-cap** (cap ≤ exp(O((log U)^C))), not a constant cap; effectivity not claimed. Keep Chowla for every C>2 and the quantitative refinement.

# Sparse smooth moduli and short products of window primes

## 0. What is improved

For `4/n=1/x+1/y+1/z` require `x,y` positive integers and `z` positive rational of reduced denominator `r²`, `(r,2n)=1`, `rad r|y`. Cap is `max v_l(r)` (zero for `r=1`). All logs are natural, `log_j` iterated. The following are asymptotic upper bounds with an absolute constant `C`:

* **Theorem A.** For every integer `n>1`, as `R=rad(n)→∞`, one packet with `r=1` or `r=s^e` for a single prime `s` has

      log(1+e) ≪ (log U)^C,       U=log R,       log s ≪ U.

  Relative to Dirichlet GRH one can take `U=log₂ R` instead. On the prime-power construction at the chosen prime factor `p|R`, even the window `m=4x−p` before scaling satisfies `log m ≪ U`.
* **Theorem B.** At every hard prime `p` (the six Mordell classes), with least quadratic nonresidue `q→∞`, one packet satisfies

      log(1+cap) ≪ (log U)^C,     U=log q,       log(4x−p) ≪ U²/log U.

  Relative to Dirichlet GRH one can **simultaneously** take `log(4x−p) ≪ U`. The root may be composite. For bounded `q` a bounded cap and bounded window depending on `q` already follow from z81 P. Here `q` itself is not bounded. At the GRH polynomial window, `q≪log²p` also puts the first coordinate in `p/4+O((log p)^O(1))`; the other coordinates need not be small.

The former `exp(o(log U·log₃U/log₂U))` bound on the log cap is in `notes/z81/CAP_ZERO.md` I and `notes/z84/CAP_TO_ZERO.md` §6. The new input is **not** to substitute a thin prime family into Maynard's log-error estimate: the family below loses a fixed power in density. Instead we keep power savings in a Zhang/Polymath dispersion argument by projecting in *only one* factor of the modulus. The zero Fourier mode then costs a large common divisor; no Siegel–Walfisz in a sparse family is required. The short product step and a many-digit correction basis avoid spending the entire supply on the window. Only auxiliary primes are averaged. The conditional `C>2` result under Chowla in `notes/z82/CAP_CONST.md` Q remains stronger in its power.

## 1. Removing small conductors without removing small prime factors

Here and in §2 let `0<δ≤10^−6` be fixed, `X` a large integer, `T=X^δ`. Write `D` for the range `[X^(.5+δ), X^(.5+2δ)]` and `𝒟` for its odd squarefree integers all of whose prime factors are `≤X^δ`. Write `χ*` for the primitive inducer, `c(χ)` for its conductor. For any sequence `f` supported in `(X,2X]` let

    E_d(f) = 1/φ(d) Σ_{χ mod d, c(χ)>T} Σ_n f(n)χ(n).

**Proposition D (power saving).** For each fixed `δ` in the stated range, `ψ` either character modulo 4 (`ψ₀` principal, `ψ₄` nonprincipal) and `f(n)=Λ(n)ψ(n)1_{X<n≤2X}`,

    Σ_{d∈𝒟} |E_d(f)| ≪ X^(1−δ/2).                                (1)

We prove this, rather than invoke a log-saving estimate. Compare D.H.J. Polymath, [*New equidistribution estimates of Zhang type*, arXiv:1402.0811](https://arxiv.org/abs/1402.0811), §§3,5, in particular the factorization `d=qr`, completion of the long variable and reciprocal phases (5.29). The discard in their Lemma 5.2 would lose the very moduli used here. For related dispersion with small conductors subtracted see S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method* (Proc. LMS, 2017). These are method comparisons, not invocations of (1). Throughout, `X^o(1)` absorbs fixed divisor powers, powers of logs and absolute constants. Bounds below are uniform in the bounded-complexity dyadic decompositions. All bilinear arrays may be restricted to an arbitrary subfamily of `𝒟`.

**Reduction.** Use the Heath-Brown identity with parameter 3, truncation `Z=(2X)^(1/3)`, i.e. for `n≤2X` the sum for `Λ(n)` over `1≤j≤3` with coefficients `(-1)^(j−1) binom(3,j)` of the convolutions of `j` copies of `μ 1_{≤Z}`, `j−1` copies of `1` and one `log`; this follows by expanding `Λ*(ε−(ε−μ_{≤Z}*1)^{*3})` with `ε` the convolution identity (`ε−μ_{≤Z}*1` is supported above `Z`). Twist every factor by `ψ` and dyadically subdivide. If one scale is `>X^.60`, that factor is `1` or `log` before twisting. At fixed product of the other factors (of size `≪X^.40`), the full class sum `n≡1 (d)` differs from its principal term by `X^o(1)` on the remaining interval, by periodicity modulo 4 on the progression and inclusion-exclusion on the coprime average. A nonprincipal conductor `c≤T` gives at most `c X^o(1)` for the inner twisted sum: remove primes of `d` not in `c` by inclusion-exclusion, use complete periods mod `4c` (nonprincipal as `c` is odd), and partial summation for the log. There are `≤T τ(d)` such characters. Thus even `O(X^(.40+o(1))(1+T²/φ(d)))` per `d` suffices upon summation.

Otherwise, if a factor has scale in `[X^.32,X^.60]`, take it alone; if all scales are `<X^.32`, take an initial product first reaching `X^.32`, hence `≤X^.64`. Group the rest together and sort: `MN ≍ X`, `X^.32 ≪ N ≤ M`. Write the grouped coefficients as `α(m),β(n)` on `m≍M,n≍N`, bounded by `X^o(1)` by the divisor bound.

For `s=1/log X+it`, put `α_sχ=Σ_m α(m)m^(−s)χ(m)` and similarly for `β`. Truncated Perron gives the product-restricted twist as

    (1/2π) ∫_{−X^6}^{X^6} [(2X+1/2)^s−(X+1/2)^s] (α_sχ)(β_sχ) dt/s + O(X^(−4+o(1))).

Indeed `mn≍X` is an integer at distance ≥1/2 from each cutoff, giving `O(X^−5)` per pair. Even summing the normalized errors over `d` is negligible. Sum over the projected characters for each `d` first, then move the absolute value inside the `t` integral: the scalar kernel has `L¹` norm `O(log X)`, and uniformly in `t` the twisted coefficients still obey the same bounds. Thus it suffices to treat unrestricted products `αχ · βχ`, `αχ=Σ_m α(m)χ(m)` etc., for arbitrary such coefficients.

**Projection split.** Choose for each `d` a factorization `d=ru`, `(r,u)=1`,

    N X^(−11δ) ≤ r ≤ N X^(−10δ)

by multiplying prime factors until reaching the lower endpoint. Work in dyads `r≍R, u≍Q`, `RQ` between constant multiples of the endpoints of `D`. In particular `Q ≫ X^(11δ)`. First take the part with `c(χ_u)≤T²` but `c(χ)>T`, where `χ_u` is the component at `u`. The higher cutoff on this component gives spare room after squaring. This implies `T<c(χ)≪RT² ≪ √X X^(−8δ)`. For a dyad `c(χ)≍J`, write `d=ck`. At fixed `k≍RQ/J`, the twists are primitive twists mod `c` of the sequences restricted to integers coprime to `k`. Cauchy and the primitive multiplicative large sieve bound this whole dyad, even taking absolute values character by character, by

    X^o(1) √(MN) √((M+J²)(N+J²))/J
        ≪ X^(1+o(1))(1/J + 1/√N + J/√X) ≪ X^(1−δ+o(1)).

Indeed `1/φ(d)≤ X^o(1)/(RQ)` and there are `O(RQ/J)` choices of `k`. This handles **all** the removed components still belonging to (1), without any assumption on their signs.

The remaining part is exactly the sum with `mn≡1 mod r` and weight `λ_u(mn mod u)`, where `λ_u` vanishes off the units and on the units is

    λ_u(a)=1[a=1]−(1/φ(u)) Σ_{χ mod u, c(χ)≤T²} χ(a).

It has `ℓ¹` norm `≤ X^o(1)` (counting measure): for each conductor `c|u`, sum the characters of exact conductor by Möbius inversion on divisors of `c`. Each sum of all characters factoring through one divisor, divided by `φ(u)`, has norm 1. Also the Fourier support consists only of characters of conductor `>T²` at `u`. Both properties matter.

Insert arbitrary unimodular weights `w_{r,u}` (or zero) to obtain the absolute sum. Apply Cauchy in `(r,m)` with a smooth compact nonnegative majorant `W(m/M)≥1` on the support. The square of the bound is at most `X^o(1) RM Σ`, where

    Σ=Σ_r Σ_m W(m/M) |Σ_u w_{r,u} Σ_n β(n) 1[mn≡1 mod r] λ_u(mn mod u)|².

We show `Σ ≪ MN²/R · X^(−2δ+o(1))`. Expand in `u₁,u₂`, `n,n'` and unit residues `a_i mod u_i` with weights from `λ`. Put `g=(u₁,u₂)`, `l=[u₁,u₂]`. For consistent data the inner `m` sum is on a single unit class `γ mod rl`, so by Poisson it is

    M/(rl) Σ_h Ŵ(hM/(rl)) e_{rl}(hγ),      e_d(z)=exp(2πiz/d).

**Zero mode.** For each `n,n'` and pair `u₁,u₂`, the zero mode after summing the `λ` weights vanishes if `g≤T²`: it is `M Ŵ(0)` times the complete average of the two conditions with their weights in `m mod rl`. On units, a surviving character of either side must factor through the common modulus `rg`, contradicting the Fourier support at `u_i`. Nonunit `m` contributes zero; nonunit inputs at their corresponding moduli also give zero. When `g>T²`, at fixed unit residues and `n`, compatibility requires `n'` in a single class mod `rg` by both copies of the `r` condition and the common part at `g`. Hence at most `O(N(N/(rg)+1))` pairs. With `O(Q²/g²)` choices of the moduli pair per `g`, the total zero mode is

    ≪ X^o(1) Σ_{g>T²} R (Q²/g²) (M g/(RQ²)) N (N/(Rg)+1)
    ≪ X^o(1) MN²/R · (1/T²+R/N).

Here the `+1` in the pair count costs `Σ_{T²<g≪Q}1/g ≪ log X`, included in the `X^o(1)` multiplying `R/N`.

## 2. Nonzero modes: isolate a smooth piece of the common modulus

We give a short differencing argument to keep a power throughout. With `n'=n+kr`, `|k|≪N/R` (including `k=0`), imposing `n` a unit at `r`, the residue at `r` contributes `e_r(h l^−1 n^−1)`. All the rest of the phase and the compatibility and unit tests at `u₁,u₂` form a bounded function of `n mod l`, for fixed data including `r,k`. Inverses here are modular and a failed unit test gives zero. Remove the common factor `M/r` from the expression, retaining `1/l` in the weights. By rapid decay, at negligible total error restrict to

    0<|h| ≤ H l/Q²,        H=C₀ X^δ Q²R/M ≪ X^(16δ),
    H/Q² ≪ X^(−9δ),

with fixed sufficiently large `C₀` (use `QR≪X^(.5+2δ)`, `N/R≪X^(11δ)`). The weights at any fixed `(l,h)` have total absolute value `≤X^o(1)/l` since `u₁,u₂|l` and the two `ℓ¹` norms cost only `X^o(1)`, hence total `≤H X^o(1)` over all pairs.

The factor `Ŵ(hM/(rl))` stays inside these weights and depends on `r`; only its uniform majorant `‖W‖₁` is used when counting exceptional `r`. At fixed `r,k`, Cauchy in `n` removes `β(n) β̄(n+kr)` at squared cost `N X^o(1)`; the remaining second moment `B_{r,k}` is the sum over the `n` interval of the squared modulus of the weighted phase sum. In its expansion two pairs `(l,h),(l',h')` give an interval sum of the form

    Σ_n 1[(n,r)=1] e_r(A/n) F(n mod L),
    L=[l,l'],   A≡h/l−h'/l' (mod r),   |F|≤1,   (L,r)=1.         (2)

Here `rL` is squarefree, `X^δ`-smooth and `≪ RQ⁴ ≪ X^1.041` (use `(RQ)^4/R³ ≪ X^(2+8δ−.96+33δ)`). This use of one common `r` avoids needing any nondegeneracy of the other phases, even if the `a_i` vary with the moduli.

**Differencing bound.** If `(A,r)≤ X^.01`, (2) is `≪N X^−.0002`. Indeed choose `r₀|r` prime to `A` in `[X^.10,X^.11]` by accumulating factors (`r≫ X^(.32−11δ)`). By CRT keep `1[(n,r₀)=1] e_{r₀}(A₀/n)` with `A₀` a unit. The other factor is a bounded function modulo `rL/r₀`. Here it is important to use its **product structure**: the tests and phases at `l,l'` in (2) factor over individual primes by CRT, since the compatibility of the two congruences, unit tests and the determination of the class at each prime are all local. The same holds for the rest of `r`. The assertion is used only for such `F`, not arbitrary bounded functions of a composite digit. Split the remaining modulus `≤X^.941` greedily into `j≤4` coprime blocks `d_i≤X^.24` (each completed block except possibly the last has size `≥X^(.24−δ)`).

At step `i` write the current sum on an interval `I` of length `O(N)` as `S_I=Σ_{n∈I} f_i(n)G(n)` with `f_i` the `d_i`-periodic factor. Put `P=⌊X^.01⌋`. Exactly

    S_I = Σ_n f_i(n) P^−1 Σ_{t=1}^P (1_I G)(n+d_i t).

The outer support lies in an interval of length `≤|I|+d_i P=O(N)`. Cauchy removes `f_i`; expand the square, pairing `t_i<t_i'` by symmetry and writing `s_i=d_i(t_i'−t_i)`. The diagonal contributes `O(1/P)` after normalization, giving

    |S_I/N|² ≪ 1/P + max_{t_i<t_i'} |Σ_{n∈I∩(I−s_i)} G(n+s_i) Ḡ(n)|/N.

Use this intersection as the next interval (empty costs zero), always normalizing by the original `N`. Products of translates retain the remaining local factors.

At the last stage complete whole periods mod `r₀` with error `O(r₀)`. CRT factors each complete sum into prime sums: `e_{r₀}(z)=∏_{v|r₀} e_v(z·(r₀/v)^−1)` over primes, and the shifted unit tests also factor. At every prime `v|r₀` with `v>32` and `v∤∏(t_i'−t_i)`, the phase is a nonzero multiple of the alternating sum of the `2^j` fractions `1/(n+Σ_{i∈I}s_i)` over subsets `I`. Even with collisions it has a simple pole: the signed counts at offsets mod `v` are the coefficients of `∏(1−Z^{s_i})` modulo `Z^v−1` over `𝔽_v`. The product has vanishing order exactly `j<v` at 1, whereas `Z^v−1=(Z−1)^v`. Thus some pole coefficient survives. Rational-function Weil gives `O(√v)` with absolute constant (bounded degree, a simple pole excludes Artin–Schreier, at most 32 excluded shifts). The remaining primes have product `≤32!·∏|t_i'−t_i|≤32! X^.04`. Thus the good-prime product `G₀≫X^.06`, and the complete sum divided by `r₀` is bounded by `C₀'^{ω(r₀)}/√G₀ ≤ X^(−.03+o(1))` for an absolute constant `C₀'` (use the divisor bound). Adding `O(r₀/N)` and taking at most four successive square roots with the diagonal errors gives `≪ X^−.0002` after normalization. The case `j=0` just completes directly.

**Exceptional pairs.** For rational inequality `h/l≠h'/l'`, at most `X^o(1)(R X^−.01+1)≪R X^(−.01+o(1))` possible `r` violate the gcd cutoff, by summing multiples of divisors `>X^.01` of the nonzero integer `hl'−h'l` of polynomial size. The weight majorants and the ranges in `(l,h)` are independent of `r`. In case of rational equality use the trivial bound for all `r`: at fixed `l,l'` there are at most `2H gcd(l,l')/Q²` matching pairs of nonzero frequencies, by reducing the common fraction. Their total weight is `≤X^o(1)H/Q²`, since `Σ_{l,l'≪Q²}(l,l')/(ll')≪log³(2Q)` by summing over common divisors. Consequently uniformly in `k`,

    Σ_r B_{r,k} ≪ X^o(1) RN (H/Q²+H² X^−.0002) ≪ RN X^(−9δ+o(1)).

By Cauchy over `r`, reinstating `M/r` and summing over `k`, the nonzero-mode contribution to `Σ` is `≪(M/R)(N/R) RN X^(−4.5δ+o(1))`. Together with the zero mode this proves the desired variance bound and (1), including the dyadic and Perron losses. ∎

## 3. Synchronized supply at polylogarithmic log cost

**Lemma S.** For some absolute `C` and `γ>0`, at every large `X` there is an odd `h` divisible by 3 with `log h ≪ (log X)^C`, and at least `X^(.5+γ)` distinct primes `t∈(X,2X]` in one class `τ∈{3,7} mod 8` with `(t−1)/2 | h`.

This is a Prachar/Alford–Granville–Pomerance type supply argument (compare Alford, Granville and Pomerance, *There are infinitely many Carmichael numbers*); (1) lets the divisor scale exceed `X^.5`. Take `δ=min(10^−6,δ_G)` with `δ_G>0` sufficiently small in terms of Gallagher's fixed constants below, `C=100/δ`, `z=(log X)^C`. Make `d` from `v=⌈(.5+1.5δ)log X/log z⌉` distinct primes of `(z/2,z]`, omitting at most one specified prime. Then `d=X^(.5+1.5δ+o(1))` lies in `𝒟`. By PNT and the binomial lower bound there are at least `X^{(.5+1.5δ)(1−1/C)+o(1)}` choices, since `log((π(z)−π(z/2)−1)/v)=(1−1/C+o(1))log z`.

For clarity, use Gallagher's primitive-character `ϑ` estimate (G0),(G1) exactly as stated in `H4_NOT_POLYLOG.md` around (20), Montgomery–Vaughan *Multiplicative Number Theory III* draft Thm 28.19 with the parameter qualifications there and in `POINTWISE_OMEGA9.md`. At endpoints `X,2X` and common conductor limit `4T`, the sum of absolute errors over primitive characters is `≤.01X` at each endpoint, for fixed sufficiently small `δ` and then large `X`: `a=log X/log(4T)∼1/δ`, so the ordinary bound divided by `X` is `O(e^{−a/κ}+a²/(4T))`, the exceptional bound `O(a(e^{−a}+a/(4T)))` after removing its exceptional main term. Fix the admissible `κ` first and choose `δ_G` so `6cδ_G<1` (hence `(4T)^{6c}≤X` eventually) and `2C_G max(e^{−1/(κδ)},e^{−1/δ}/(κδ))<.005` throughout `0<δ≤δ_G`; in (G1) use `(1−β)log X≤a/κ`. Omit from the `d` alphabet one odd prime of the exceptional conductor if present (the same limit and threshold at both endpoints); if no odd prime divides it, no such character with conductor dividing `4d` can be exceptional for large `X` since the fixed characters mod 4 have no zero at 1.

For each chosen `d`, project the `1 mod d` prime-power sum with `3 mod 4` restriction onto `c(χ)≤T` at `d`, i.e. `(ψ₀−ψ₄)/2` times the character expansion at `d`, keeping those conductors. The primitive twists after either mod-4 character are distinct, of conductors `≤4T`; the trivial character occurs once positively. The imprimitive prime deletions cost `O(log(4d))` per character, higher powers `O(√X log² X)` per character, and there are at most `2T τ(d)` of them before division by `2φ(d)`. Thus this low part is `≫X/φ(d)`, uniformly. Alternatively under Dirichlet GRH use the individual `O(√X log²(4TX))` error and take `δ=10^−6`, `C=10^8` with no deletion.

Summing gives `≥ X^{1−(.5+1.5δ)/C+o(1)}` mass, dominating the total high part in (1). The total actual higher powers cost `X^(.5+o(1))` since each is counted at most `τ(n−1)` times. There are `≤X^(.5−1.5δ+o(1))` possibilities for `b=(t−1)/(2d)`, always odd. Fix the most frequent `b` and then the more frequent class mod 8. Distinct `d` give distinct primes here, so `γ=δ` works. Take `h=3b∏_{z/2<v≤z} v` with the product over primes. This proves S. ∎

## 4. Short squarefree products and Theorem A

Use S at `X=⌊U^A⌋`, fixed `A>10⁴/γ`; call its pool `𝒯`, of size `P`. Put `ρ=γ/100`. A nonprincipal primitive character is bad if `|Σ_{t∈𝒯} χ(t)|>P X^−ρ`. At conductors in `[Z,2Z]` with `X^{100/γ}≤Z≤exp(U³)` there are `≪ Z^(1−γ)` bad characters. Indeed use the primitive large sieve on ordered `j=⌊2 log Z/log(2X)⌋`-fold products, length `≤Z²`, squared coefficient sum `≤j!P^j` by unique factorization. The count is `≪ Z²(j X^{2ρ}/P)^j`; `log j≤(4/A)log X`, so `log(P/(j X^{2ρ}))/log(2X)≥.5+.97γ` eventually. Rounding down costs at most `γ/100` in the exponent in base `Z` (use the lower bound on `Z` and `P≤2X`).

Here is the shortening used repeatedly below. In a pool of `N≥.4P` primes, if the relative mean of a given unit character is `≤4 X^−ρ` in absolute value, its Fourier coefficient on the product of a **uniform k-subset** is at most `X^{−ρ k/2}` for `1≤k≤U³`. In fact expand the ordered distinct sum by partition inclusion-exclusion (equivalently, sum permutations with their signs and a power sum per cycle). A permutation with `i` nonfixed positions contributes after division by `N^k` at most `(4X^−ρ)^{k−i}N^{−i/2}`. There are at most `k^i` such permutations; the normalization `N^k/(N)_k=1+o(1)`. This gives the bound including small `k`. It avoids treating repeated primes as independent legal letters.

**A.** As in z81 I, if there is a prime factor outside the hard classes, scale its classical integral solution (Mordell); otherwise take a hard prime factor `p|R`. Choose a prime `√V<s≤V=exp(DU)`, `s≡1 (4)`, `(s/p)=−1`, `s∤R`, with no bad character mod `s`. For `U=log R` one fixed eligible class mod `4p` gives `≫V/((4p)² log V)` candidates before the small-prime cutoff by `notes/z80/BEYOND_34.md` §11 candidate lists (Thorner–Zaman 1.4 and degree-two Stark in a harmful exceptional class). Increase the absolute `D` for `≥V^(1−γ/4)` candidates after deletions. For `U=log₂ R` use instead the Dirichlet GRH prime-character estimate on the two signs at `4,p`, with error `O(√V log²(4pV))` in log weights; large `D` suffices even after deleting `O(log R)` primes. The bad count summed over dyads is smaller in both cases.

Keep `t` with `η(t)=(t/s)=−1`, deleting divisors of `F=s²−s+1`. At least `.4P` remain and every character mod `s` other than `1,η` has relative mean `≤4X^−ρ` by subtracting the `η` twist and deleting `O(log s)` primes. Choose odd `k` just above `6 log V/(ρ log X)`. The subset bound and Fourier inversion give a product `m₀≡−p mod s`: both `1,η` contribute positively since `η(−p)=−1`. Now `t|s^h+1` by reciprocity and Euler. Use z81 Lemma I: `m=m₀` or `m₀F` to make `s∥K=(p+m)/4` (`F≡1−s mod s²`, `F|s³+1`, `F≡1 mod 4`). Indeed `p∤F` since a nonresidue at `p≡1 (8)` cannot have order dividing 6. Thus `log m≪U`, `m|s^h+1`, and

    x=K,    y=pK(1+s^h)/m,    z=y/s^h

has root `s^((h−1)/2)`. Scaling by `n/p` preserves this root and linkage. S proves A. ∎

## 5. Polynomial-height correction basis

For B put `U=log q`, keeping `X,A,ρ` as in §4. We need a switch prime `b≡1 mod 4`, nonsquare mod 3 and 7, with `(b/q)=−(−1/q)`, `b≠p`, and no bad character of conductor `b`. If `(b/p)=−1`, §4's subset construction already works with `s=b` (choose the odd subset size just above `6 log b/(ρ log X)`, giving `log m≪U`), so suppose `(b/p)=+1`. We need distinct primes `v_i` disjoint from `p,q,b,𝒯,3,7`, with `D=∏v_i`, such that

1. no bad primitive conductor involving a `v_i` divides `b²D`;
2. products `∏v_i^{2d_i}`, `0≤d_i<J=⌈U⌉`, cover **all squares mod q**.

All these primes exceed `2X`. Here are two constructions. The first is a radix variant of z84 §6; the second saves an entire power of `log q` up to the log-log factor.

* Without GRH take `V₁=q^B`, `V₂=q^E` for sufficiently large absolute `B,E`, `E>100 B/γ`. Choose `b` in `(√V₁,V₁]` by one fixed class mod `84q` and §4's TZ/Stark argument, with `≥V₁^(1−γ/4)` candidates before bad deletion. Let `g` generate the squares mod `q`. For `0≤i<k=⌈log((q−1)/2)/log J⌉`, prescribe `v_i²≡g^{J^i} mod q`, `v_i≡3 mod 4`. In each slot one class mod `4q` gives `≥V₂^(1−γ/4)` primes in `(√V₂,V₂]`. Draw independently uniformly from those lists. The digits give the required coverage by the radix-`J` expansion, `log(b²D)≪U²/log U`.
* Relative to Dirichlet GRH take `V₁=X^B`, `V₂=X^E`, with the same inequalities and `B>1000/γ`. Choose `b` in `(V₁/2,V₁]` by the signs and progression stated above, using the prime-character error `O(√V₁ log²(q V₁))` for a bounded number of twists mod `84q`; again there are enough candidates. For `k=⌈10 U/log U⌉` choose `v_i` independently uniformly among primes in `(V₂/2,V₂]`. Then `log(b²D)≪U`. To prove coverage, on the cyclic group of squares let `χ` have order `a>1`. For a random slot `v` put `L_χ(v)=J^−1 Σ_{0≤d<J} χ(v²)^d`. Expanding the second moment and using the GRH estimate on `v↦χ(v²)^j` (nonprincipal exactly for `a∤j`) gives

      E|L_χ(v)|² ≤ 1/a + 1/J + O(V₂^−1/2 log²(qV₂)).

  Indeed at most `J(1+J/a)` pairs differ by a multiple of `a`. Hence the expected sum over all nontrivial characters of `∏ |L_χ(v_i)|` is `o(1)`: at most `J²` characters have `a<J`, costing `J²(.51)^{k/2}`, and the rest cost `≤q(3/J)^{k/2}`. With probability `1−o(1)` the sum is below 1; Fourier inversion on the square group gives strict positivity at every target.

In either construction the independently drawn slots meet condition 1 and distinctness with probability `1−o(1)`. Repeats cost `O(k² V₂^(−1+γ/4))`. For a bad conductor involving precisely `j≥1` slots on the distinct event, its size is between `√V₂` and `M=b² V₂^j`. By §4 there are `O(M^(1−γ))` such candidate conductors, and the probability of containing any given one of the indicated form is at most `(k V₂^(−1+γ/4))^j` (assign the specified large prime factors to slots). The sum over `j` tends to zero since `b²≤V₂^(γ/50)`, `k≤U²` and `log M≤U³`. This does **not** test primitive conductor `b²` alone.

## 6. Exact lift and payment at one window

Put `η(t)=(t/b)`, and retain `𝒯₋={t∈𝒯: η(t)=−1}`. As in §4 it has size `≥.45P`. On this pool all characters mod `b` except `1,η`, and all characters mod `b²D` with nontrivial `D` component, have relative mean `≤4X^−ρ` even after `O(U)` deletions, by testing them and their `η` twists on `𝒯`. We detail the z84 §6 lift with short subsets, since uniformity at conductor `b²` cannot simply be assumed.

Reserve products `F₁,F₂` of `j=⌊(2 log b−1)/log(2X)⌋` distinct primes of `𝒯₋` each (so `η(F_i)=(−1)^j`), equal mod `b` but different mod `b²`: all products are distinct integers below `b²`, and there are `≥(.45P/j)^j>b` choices by `log j≤(4/A)log X` and `b≥X^{500/γ}` eventually (take `B` strictly larger than `1000/γ` in both versions). Remove the union of their supports. We seek `S≡−p/q mod bD`, avoiding this class mod `b²`, with `qS≡3 mod 8`. The required `η` value of `S` is `(b/q)` by `(b/p)=+1` and reciprocity. Let `ν∈{0,1}` satisfy `(-1)^ν=(b/q)`. If `q τ^ν≡3 (8)` take `u=1`; otherwise include `u∈{3,7}` in class `5τ mod 8`, possible since `τ∈{3,7}`. This optional prime has negative `η` and is below `q` since `q>7`. Indeed `q τ^ν≡3 mod 4` by the chosen sign, so the extra factor relative to `τ` only needs to flip the mod-8 lift.

Take a uniform `k'`-subset of the remaining pool, product `Z`, with `k'` the smallest integer above `8 log(b²D)/(ρ log X)` such that `k'+j+1[u≠1]≡ν mod 2`. Thus `1≤k'≤U³`. The probability of `Z≡−p/(quF₁) mod b` is at least `1/φ(b)` by §4: `1,η` both contribute positively and the sum of absolute errors is less than 1 before division. Fix a lift `z₀ mod b²` of this digit of probability at least `1/(bφ(b))`. Select `F∈{F₁,F₂}` so `uFz₀` avoids `−p/q mod b²`. For any specified `D` digit, its joint probability with `z₀` differs from the marginal divided by `φ(D)` by at most `X^{−ρ k'/2}` by Fourier inversion (only characters nontrivial on `D` remain). This is smaller than the main term. Take the digit `−p/(quF) mod D`. Then `S=uFZ` works, and `log S≪log(b²D)`.

Put `m=qS`, `K=(p+m)/4`. Thus `K` is odd, `b∥K`, `D|K`, `(m,pK)=1` and `m` is squarefree (all primes of `S` are below `q`). Let `G` be the squarefree kernel of `K/b` retaining just odd valuations. Then `(G/q)=(-1/q)` since `(K/q)=−1`. At each `t|S`, `(K/t)=(p/t)=+1` by minimality of `q` and reciprocity, whereas `(b/t)=−1`; hence `(G/t)=−1`. Use §5 to choose digits representing `−1/G mod q`, and set

    w=(G ∏ v_i^{2d_i})^h.

This equals `−1 mod q` by oddness of `h` and `−1 mod t` for every `t|S` by Euler's criterion, since `(t−1)/2|h` with odd quotient (including the optional 3 or 7). The primes of `w` divide `K`, with exponents at most `(2J+1)h` and of the same parity as their valuations in `K`. At the omitted `b` the exponent is zero. Therefore

    x=K,       y=pK(1+w)/m,       z=y/w

satisfies the identity exactly. At each prime of `w` the valuation of `y` is that of `K`; the positive excess is even and its half is at most `⌈(2J+1)h/2⌉`. There are no other denominator primes. This is the **actual** linked box at `m`, not group membership without a budget. As `log J≪log U`, S and the window estimates prove B. ∎

## 7. Falsifiers and remaining gap

* **F1:** a unit square cannot supply the negative symbol at `s` in A's prime construction or at `q` in B. Composite scaling is different and allowed, including at odd squares.
* **F2:** B's §6 construction has `p+m≡4 mod 8`, so `(p+m)/8` is not integral. A (also B's possible early exit at `b`) uses `4K=p+m`, not an integral numerator-eight transfer. No `8/11,8/17,8/131,8/241`, nor even-`C` witness at `1590284203561,6955940568721`, is inferred.
* **F3:** B uses a prime, not `4545`, any of the eight `Z₇`, or `17401609`. A's scaling says nothing about strict Type II or `U₇` there.
* **F4:** at all fourteen `(★)` zeros in `data/z58/screens/star_prime_zeros.txt`, and e.g. `2521,3361,21841,76441,113035442521,3153419441929,3189177846574333650961`, no integral line hit or clearing of an earlier seed is asserted. The estimates are asymptotic; at bounded least nonresidue the z81 P fallback is positive cap, not a way around fixed-window failures.

FRONTIER §4: shifts are not pooled; §6 uses the actual factorization of one `K` after securing the planted primes. No two-sided pointwise count, reflection, thin-family transfer, local-global or logical principle is used. Near squares require the same signs as other hard primes. The window exponent in B is a large absolute constant in the GRH version, not below the z84 §4 Dickson obstruction. The proofs are analytic/algebraic, with no numerical certificate or priority assertion. The subgroup step corrects a prescribed target **before** the common odd power. That power still costs cap; in a full synchronized alphabet there are at most `τ(h)` distinct primes with `(t−1)/2|h`, and the inverse full-group method alone needs `≫log s` of them (z81 I). Neither cap zero nor bounded cap follows. ES remains open.
