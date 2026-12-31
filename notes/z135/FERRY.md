# FERRY — a forced negative factor does not fund the signed shifts

## §0

Result: At infinitely many soluble hard primes with growing least nonresidue ℓ, **every** signed [FALL](../z133/FALL.md) / [DASH](../z133/DASH.md) shift of §1 misses even with **all** its prime factors available separately. Often even one funded square root is impossible. The standard shifts miss both terminal divisor classes, also with all factors. The complementary label has a different obstruction.

Label: PROVED relative to the clean-scale prime estimate [z79 WILD_ES](../z79/WILD_ES.md) §8 (4) (Montgomery density, Landau–Page, zero-free region, smoothed explicit formula), Brun–Titchmarsh, PNT in fixed progressions, Mertens, quadratic reciprocity and elementary divisor estimates. No Dickson. Application to the **supply** from the named samplers additionally relative to their §0 inputs, including Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed). [VEER](../z134/VEER.md) §6 used for the payment interpretation. No priority claim.

Scope: A method obstruction at selected soluble primes `p≡1 (840)`, `log p ≍ ℓ log ℓ`. Neither a lack of solutions at p nor a guarantee that arbitrary primes have any of these misses. The labels and sizes matter. In particular X/Y **at the complementary label** need not miss unrestricted payment. Only the indicated large-ℓ samplers, not bounded-ℓ compactness.

Review: none.

Triage: BARRIER-SCOPED. Suggested FRONTIER §6, merge with FALL/BYPASS: On selected soluble primes, full X/Y veto on the signed sampler's square shifts retaining ℓ, and full standard divisor veto with the sampler's small tags (FERRY §§1–5); no full X/Y veto at the complementary label.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit sign at ℓ there. Counting covers actual words, not generated groups.|
|F2 numerator eight|The slots use division by four; the separate ★ pin uses no even-middle constraint. No inference at 131,241.|
|F3 composite zeros|The p letter is one prime, and the counted population consists of primes. No prediction at 4545.|
|F4 restricted controls|★ on the selected inputs is imposed elsewhere, not deduced on a restricted line at 409,2521,3361.|

**Exit first.** At a given prime, let `R≡3 mod 4`, `0<R<p`, and use

    X: N=(p+R)/4,  Z=pN;       Y: N=(pR+1)/4,  Z=N;       S: Z=p(R+1)/4.

For a positive rational `r=u/v` in lowest terms let `B(r)=uv`. A positive `w≡−1 mod R` with `B(w)|Z` pays by VEER §6 with incoming divisor 1. Equivalently this tests completion of the indicated slot: after removing that slot the residual is `R/Z`, so `(Ry−Z)(Rt−Z)=Z²` for the two remaining denominators, and `w=(Ry−Z)/Z` gives the test. In particular this budget **already** allows every successful VEER discharge on the face even if obtained via a change of path, orientation, signs, or factorization. For a single funded root at `M>0` we ask only

    r²≡−M mod R,     B(M) B(r) | Z,       r,M positive rationals.          (1)

This does not pay automatically. The alternative standard exit is a divisor `−1` or `−p mod 4gz` of `p+4gz²` ([ROUTE](../z133/ROUTE.md) §1; take `gz` and `z` small relative to p as below). No terminal coefficient or old slot has to be retained. The obstruction below uses averages over p only to **disprove universal supply** of those exits, not to recover a solution at one prescribed prime.

## 1. Simultaneous vetoes

Write `l=log ℓ`. Call an integer **tagged** if divisible by ℓ and at least `⌊√l⌋` distinct primes `≤exp(l^.21)`. Fix a constant `C≥10`. Take `1≤g,z≤ℓ^C`. There is a constant `A=A(C)>0` such that, at infinitely many primes as in §0, the following all hold.

* **Square shifts.** Take `R=g z²≡3 mod 4`. Test X and Y separately, **when ℓ divides that row's N**. If `z≥ℓ l^A`, no payment occurs in that row. There is not even one (1) with either `B(M)≤ℓ^C` or `B(r)≤ℓ^C`, or with M and r both integers (no size restriction). If `z≥ℓ² l^A`, one of M and r integral suffices for exclusion. If `z≥ℓ³ l^A`, (1) is impossible **without any restrictions**, even allowing any word up to twice every valuation of Z to try to reach −1. At `z≥ℓ⁵ l^A` even three times every valuation misses. On S for the same R at `z≥ℓ l^A` we do not need `ℓ|N` on either row to exclude ordinary payment.
* **Standard shifts.** Whenever `p+4gz²` is tagged, no divisor whatsoever is `−1` or `−p mod 4gz`. This needs no lower bound on z. Also no divisor of `4gz²p+1` is `−1 mod 4gz` if that integer is tagged.
* **At the label itself.** For **every** `R≡3 mod 4`, `R≤ℓ^C`, `ℓ|R`, S misses payment. If R is tagged, in both X and Y any payment `w=p^i u/v` with `p∤uv`, `(u,v)=1` requires **each** of `u,v,N/(uv)` to exceed `ℓ^C`. Here `i=0,±1` on X and 0 on Y. Even without tags, there is no (1) with `B(r), B(M)≤ℓ^C` after removing any p letter from either.

**Which samplers this covers.** In [FALL](../z133/FALL.md) §§5–6 (including standalone) and [DASH](../z133/DASH.md) §§1–7 use the actual m from the proofs, not any m satisfying only a subset of the output conditions. In both shapes `m=4H−1` contains ℓ and the `⌈1000√l⌉` distinct prime switches, all below `exp(l^.21)` eventually. Thus m is tagged. In the standard shape `m|p+4gz²`; in the signed shape `m|(p+gz²)/4`. In particular on that X the *second* negative prime is also available individually (the receiving integer has positive sign since `g<ℓ`, yet the valuation at ℓ is one). Neither its actual residue nor any combination of actual factors can pay.

Indeed, writing `E=exp(√l)`, `T=exp(l/√(log l))`, the signed `b=2gz>H/E²` gives `z>m/(8gE²)` with `g≤E^{o(1)}`. FALL standalone has `m≥ℓ T`, and linked `m≥ℓ⁵ T¹⁰`. DASH prescribed-g has `m≥ℓ⁴ T¹⁰`; adaptive-g §5 has `m≥ℓ^{5/2}` eventually, and `m=ℓ^{13/4+o(1)}` in its shared branch. The respective `z≥ℓ^a l^A` tests therefore apply for `a=1,5,3,2` (3 in the shared adaptive branch). All these labels and g,z lie below `ℓ^C`. The same veto applies if a different construction supplies comparable inputs, with or without the minimum locks. The Y assertions require their own divisibilities, which these X constructions need not give. See §5 on changing R.

## 2. A prime population and a counting tool

Take clean scales U of z79 §8 and `P=exp(C₀ log U log log U)` with `C₀` large enough for its (4). Put `L=log P`. Take a prime `(.05 log U)<ℓ<(.1 log U)` by PNT. Impose on primes `P<p≤2P` the profile

    p≡1 mod 840,     (p/q)=+1 at primes 7<q<ℓ,       (p/ℓ)=−1.

This realizes the least nonresidue by reciprocity. Write Δ for the proportion of allowed reduced classes at `W=840 ∏_{7<q≤ℓ}q` (products over q in this section are over primes), and measure counts in units of `ΔP/L`. We have `L≍ℓ l`. There are `≫1/l` units with ★: also impose `p≡−1 mod t` for **some** prime `ℓ<t≤2ℓ`, `t≡3 mod 4`. This costs a factor `≍1/l` in reduced class measure by CRT and fixed-AP PNT. The combined modulus including all t is `<U` by PNT. For each reduced class of this modulus the smooth log-weighted prime count is `(I+o(1))P/φ(modulus)` uniformly by z79 §8 (4): each character induces from a distinct primitive one and primes in the bump are larger than the modulus. The lower bound follows. For ★ use `u=1, B=(p+1)/t, C′=(t+1)/4`, so `p=4uBC′−u−B`.

Let `f(n)=2^{#{q|n:q≤ℓ}}` counting distinct primes. For fixed `η>0`, an additional class modulo `b≤P^{1−η}` costs at most

    ≪_η l f(b)/b                                                       (2)

units. Nonunit classes cannot contribute. At the W-coordinates in common lose at most the factor `O(f(b))` in relative density; on the others use the profile. Brun–Titchmarsh applies modulo `[W,b]≤P^{1−η/2}`; summing the compatible classes gives `O_η(f(b)/φ(b))`, yielding (2) by Mertens. This does not require independence of any shifted factorizations.

Use the elementary bounds, with `B₀=ℓ^{10(C+1)}` and `1≤R≤ℓ^{3C+1}`:

    Σ_{n≤P²} f(n)/n ≪ L l,         Σ_{n≤B₀} f(n)/n ≪_C l²,
    Σ_{B₀<n≤P², n≡a (R)} f(n)/n ≪_C L l⁴/R     for (a,R)=1.           (3)

For the first two expand over squarefree divisors supported through ℓ and use Mertens. For the third, at least half the small prime factors by count have product `d≤√n` (take the smaller half by size, rounding down). Thus `f(n)≤2∑4^{ω(d)}` over the same divisors with `d≤√n`. On a dyad `n∼X`, each d contributes `O(1/(dR))` before its weight, by CRT and `X≫R²`. Sum over d by Mertens and then the dyads.

## 3. Count words, separating the one large factor which determines p

In the following rows R is the modulus of the **word**, not necessarily a VEER modulus. Use either

    direct:  N=(p+h)/c,        inverse: N=(hp+1)/c,
    R|h,    1≤h,R≤ℓ^{3C+1},    c∈{1,4},     (c,R)=1.                  (4)

Use only integral N, `R>1`. Take a list of rows fixed before p, with at most `ℓ^{o(1)}` entries per R. For fixed positive integer D let `j=−D,...,D`. Test

    N=∏_j n_j,       p^i ∏_j n_j^j ≡ −1 mod R,                         (5)

where `|i|≤D`, `i=0` in inverse, all `n_j` positive, at most k of them exceeding `B₀`, `1≤k≤2D+1`. The factors need not be pairwise coprime. Each prime occurrence can be assigned a digit, zero included. Require one of two settings:

1. `d|N` for some d in a fixed list `𝒟`, each `d≤ℓ²`, `ℓ|d`, with `𝓓:=Σ_{d∈𝒟}(2(2D+1))^{Ω(d)}/d ≤ ℓ^{−1+o(1)}` (Ω counts with multiplicity);
2. `ℓ|R` for every row, with `𝒟={1}`, `𝓓=1`.

For some constants `δ>0`, `K≥2` depending only on C,D, the union of successes costs in §2 units at most

    O(ℓ^{−δ} + l^K 𝓓 L^{k−1} Σ_rows K^{ω(R)}/R).                     (6)

**Proof.** Split `d=∏ d_j`, `n_j=d_j u_j`, possible with at most `(2D+1)^{Ω(d)}` allocations. Let `u_s` be largest, so `u_s≥P^{1/(2D+1)−o(1)}`. Hold all the other `u_j` fixed. Put `F=d∏_{j≠s}u_j=N/u_s`. In direct `p=c F u_s−h`. In inverse `h p+1=c F u_s`, necessarily `(cF,h)=1`, so p is in one class modulo `c F`. Also `F≤P^{1−1/(2D+1)+o(1)}`. Thus the cost from (2) in either case is

    ≪ l f(d)/d · ∏_{j≠s} f(u_j)/u_j,                                 (7)

with an extra factor `O(f(R)/R)` if in direct `u_s` has one required class modulo R. Indeed all factors of N are units there. In (7) the other variables are `≤P²`, and at most `k−1` exceed `B₀`.

In direct eliminate p modulo R by `p≡cN`; the exponent on `u_s` becomes `s+i`. If nonzero, fixing the others gives `O_D(K₀^{ω(R)})` classes for `u_s` by cyclicity at odd prime powers and the two cyclic factors at powers of two, for a constant `K₀=K₀(D)`. Sum (7) with the extra factor using (3). This costs the second term of (6), since `f(d)≤2^{Ω(d)}` and only `k−1` harmonic sums can incur L.

Otherwise direct has `i=−s`. In inverse eliminate `n_s` by `cN≡1 mod R`. In both cases the remaining condition is exactly

    c^{−s} ∏_{j≠s} (d_j u_j)^{j−s} ≡ −1 mod R.                      (8)

Every remaining exponent is nonzero. If some `u_j>B₀`, hold the others fixed and sum on this one in `O_D(K₀^{ω(R)})` unit classes. The third bound of (3) gives the same total cost as before.

If instead all remaining variables are small, do **not** sum (7) separately for each R. For the fixed data in (8) the modulus divides the sum of numerator and denominator of a positive rational of polynomial height in ℓ. Thus there are at most `ℓ^{o(1)}` rows by the divisor bound, even if the shifts h differ. In setting 1 the small harmonic sums in (3) and `𝓓` now give `ℓ^{−1+o(1)}`. In setting 2 all `d_j=1`. At least one `u_j≥ℓ^{δ₀}`, say `δ₀=1/(100(D+1)²)`, or the positive sum would be below ℓ. For fixed other variables (8) modulo ℓ permits at most `2D` classes of this `u_j`. Its weighted harmonic cost through `B₀` is `≤ℓ^{o(1)} O_D(ℓ^{−δ₀}+l/ℓ)` by the divisor bound on f. The row multiplicity and remaining small sums cost only `ℓ^{o(1)}`. This proves (6). ∎

## 4. Applying the count

Use `D=3`. For any fixed `K′≥2`, harmonic sums of `(K′)^{ω(n)}` to `ℓ^{O_C(1)}` cost `l^{O_{C,K′}(1)}` by Euler products. For `Z₀≥1` the sum with weight `1/n²` above `Z₀` in the same range costs `l^{O_{C,K′}(1)}/Z₀`. For tagged integers we may take d to be ℓ times a product of `J=⌊√l⌋` distinct primes through `exp(l^.21)`; these d are `≤ℓ²`. For any constant K′,

    Σ_d (K′)^{Ω(d)}/d ≤ (K′/ℓ) (O_{K′}(log l))^J / J!
                        ≤ ℓ^{−1} exp(−c₁√l log l)                   (9)

for some `c₁>0` by Mertens and Stirling. In particular the harmonic sum of `(K′)^{ω(R)}` on tagged R in the indicated polynomial range is bounded by the right side times a power of l, by summing multiples of d.

* For square shifts use `c=4, h=R`, setting 1 with `d=ℓ`. For `z≥Z₀`, the row sum in (6) is `≪ l^{O(1)}/Z₀` by summing on g and z. Take `Z₀=ℓ^{k−2} l^A`, `k=3,4,5,7`. Then (6) is `o(1/l)` for A sufficiently large. A payment uses only digits `−1,0,1` and a possible p letter. In (1), assign each occurrence used by r the digit `±2` and each used by M the digit `∓1`, according to `r²/M`. This works even if there is cancellation; the cost hypothesis makes the assignments possible. For small `B(M)` or `B(r)` at most three bins can be large, likewise for both integral; with just one integral at most four. The unrestricted doubled and tripled boxes are (5) with five and seven bins, including the p letter separately on X.
* Standard: use `R=4gz, h=4gz², c=1`, both rows. At fixed R the multiplicity is `≤τ(R)` per row type, and the row sum is at most a power of l by summing in g,z. Use (9) in setting 1, `k=2`: a divisor congruent to `−1` uses digits 0 and 1, and direct `−p` just changes i. Again the cost is `o(1/l)` with no cutoff on z.
* Label: use `c=4,h=R` in setting 2. At all multiples of ℓ the row sum is `≪ l^{O(1)}/ℓ`, so use `k=1`; for tagged multiples use (9) and `k=2`. A payment has precisely the available bins `u,v,N/(uv)`; if one is small (5) applies with `k=2`. A root and M both small apart from p give `k=1`.
* For S put `N=(R+1)/4`. Without p the Jacobi symbol at R excludes a hit: every odd prime divisor q of N has `(-R/q)=1`, hence `(q/R)=1`; if even, `R≡7 mod 8`. With p the target determines one class of p modulo R per signed ratio of divisors, hence costs `≪ l f(R) τ(N)²/R` units by (2). For both the square shifts in range and the multiples of ℓ the sum is `≤ℓ^{−1+o(1)}` by the divisor bound.

These losses together are smaller than the soluble population in §2. This proves §1.

## 5. What can move

The factor ℓ can be retained across many rows in (6); a successful word using **all** the private factors would still have been counted. For example, an X receiving family specified before p with `Σ K^{ω(R)}/R≪ℓ^{−1−ε}` in the polynomial range cannot guarantee payment using `ℓ|N`: take `k=3`. A sparse **p-dependent** selection does not have this consequence unless its whole possible list satisfies the bound. At the complementary m, simply trying all the short representatives of the generated roots also fails: (1) with short M up to a p letter and short r is excluded, even before requiring two representatives. This does not exclude long representatives on X/Y at m. The pricing of actual words, not a rank deficiency of arbitrary residue representatives, is what enters (6).

The proof needs either a marker in N or a marker in R for the small-factor case. It gives no veto for arbitrary new dense families, no unrestricted X/Y veto at m and no claim that two large free factors in the standard test besides the one determining p can be excluded. There is no proof here that one forced sign can be turned into a funded dependence at an arbitrary prescribed prime.
