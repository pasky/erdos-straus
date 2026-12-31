# FERRY — a forced negative factor does not fund the signed shifts

## §0

Result: At infinitely many soluble hard primes with growing least nonresidue ℓ, **every** signed [FALL](../z133/FALL.md) / [DASH](../z133/DASH.md) shift of §1 misses even with **all** its prime factors available separately. Often even one funded square root is impossible. The standard shifts miss both terminal divisor classes, also with all factors. For the linked samplers specified in §§5–6 even changing the shift arbitrarily through §7's superpolylogarithmic cutoff cannot pay on X/Y/S if the new budget retains almost all of the label, credit **or debt**. At the complementary label itself, the full X/Y/S veto requires the opening (10). For standalone FALL, S misses, while §1 on X/Y only excludes small (1) and forces all three factors of a payment above `B₀` of §2 (see §5).

Label: PROVED (internal review only) relative to the clean-scale prime estimate [z79 WILD_ES](../z79/WILD_ES.md) §8 (4) (Montgomery density, Landau–Page, zero-free region, smoothed explicit formula), Brun–Titchmarsh, PNT in fixed progressions, Mertens, quadratic reciprocity and elementary divisor estimates (the bounded-block estimate is proved in §5). No Dickson. Application to the **supply** from [FALL §§5–6](../z133/FALL.md) and [DASH §§1–7](../z133/DASH.md) additionally relative to their respective §0 inputs, including [CHARGE §3](../z129/CHARGE.md) for the minimum locks and Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed). [VEER](../z134/VEER.md) §6 used for the payment interpretation and [FALL](../z133/FALL.md) §1 for the seven periods in §6. No priority claim.

Scope: A method obstruction at selected soluble primes `p≡1 (840)`, `log p ≍ ℓ log ℓ`, i.e. `ℓ≍log p/log log p`, with every prime below ℓ a quadratic residue. The linked sampler debts in §1 here are `≫log p`. This defeats universal supply over all sufficiently large ℓ, **not** supply in the smaller-ℓ regimes giving `o(log p)` debts (e.g. `ℓ≤(log p)^{1/5−ε}` for linked FALL or `ℓ≤(log p)^{4/13−ε}` for adaptive DASH). Neither a lack of solutions at p nor a guarantee that arbitrary primes have any of these misses. The labels and sizes matter. The full veto at the complementary label requires the indicated opening, and the shifted veto requires actual retention as in §§5–6. In particular at the new primes of §2 the adaptive DASH sampler uses its independent branch; with prescribed g the opening used in §§5–7 takes `q=q₀`, not arbitrary q. Only the indicated large-ℓ samplers, not bounded-ℓ compactness.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_FERRY_OPUS.md), `572ffa47e` on `ebb9948f2`, ACCEPT-WITH-FIXES. Line-by-line §§0–5 including sampler interfaces, (10)–(12) and the shared-coordinate and exceptional-class steps; §6 gcd, retention reduction, z compatibility and size losses; §7 scale change and k=1 moment argument. Toy checks of S without p for `R<3000` and sample ★ identities. No reproof of z79 §8 (4) or FALL/DASH supply, no check of §6's seven-period interpretation or §8, no asymptotic numerical test. Author checked §6 against FALL §1 below. Fixes not separately re-audited.

Triage: BARRIER-SCOPED. Suggested FRONTIER §6, merge with FALL/BYPASS: On selected soluble primes, full veto on the signed shifts and standard divisor tests, and with §5's opening even at the complementary label m or on arbitrary X/Y/S shifts through `exp(exp(√(l log l)))` retaining `m/h, H/h` or `z/h` under §§5–7, `h≤exp(.02√l log l)` (`l=log ℓ`).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit sign at ℓ there. Counting covers actual words, not generated groups.|
|F2 numerator eight|The slots use division by four; the separate ★ pin uses no even-middle constraint. No inference at 131,241.|
|F3 composite zeros|The p letter is one prime, and the counted population consists of primes. No prediction at 4545.|
|F4 restricted controls|★ on the selected inputs is imposed elsewhere, not deduced on a restricted line at 409,2521,3361.|

**Exit first.** At a given prime `p≡1 mod 8`, let `R≡3 mod 4`, `0<R<p`, and use

    X: N=(p+R)/4,  Z=pN;       Y: N=(pR+1)/4,  Z=N;       S: Z=p(R+1)/4.

For a positive rational `r=u/v` in lowest terms let `B(r)=uv`. A positive `w≡−1 mod R` with `B(w)|Z` pays by VEER §6 with incoming divisor 1. Equivalently this tests completion of the slot (X: N; Y: pN; S: Z): after removing that slot the residual is `R/Z`, so `(Ry−Z)(Rt−Z)=Z²` for the two remaining denominators, and `w=(Ry−Z)/Z` gives the test. In particular this budget **already** allows every successful VEER discharge on the face even if obtained via a change of path, orientation, signs, or factorization. Here the credit-divisibility request is relaxed to 1, so a miss also rules out any stronger request. For a single funded root at `M>0` we ask only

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

Take clean scales U of z79 §8 and `P=exp(C₀ log U log log U)` with `C₀` large enough for its (4). Put `L=log P`. Take a prime `(.05 log U)<ℓ<(.1 log U)` by PNT. Write `q₀` for the next prime, below `1.1ℓ` for large ℓ. Impose on primes `P<p≤2P` the profile

    p≡1 mod 840,     (p/q)=+1 at primes 7<q<ℓ,       (p/ℓ)=(p/q₀)=−1.

This realizes the least nonresidue by reciprocity. Write Δ for the proportion of allowed reduced classes at `W=840 ∏_{7<q≤q₀}q` (products over q in this section are over primes), and measure counts in units of `ΔP/L`. We have `L≍ℓ l`. There are `≫1/l` units with ★: also impose `p≡−1 mod t` for **some** prime `1.2ℓ<t≤2ℓ`, `t≡3 mod 4`. This costs a factor `≍1/l` in reduced class measure by CRT and fixed-AP PNT. The combined modulus including all t is `<U` by PNT. For each reduced class of this modulus the smooth log-weighted prime count is `(I+o(1))P/φ(modulus)` uniformly by z79 §8 (4): each character induces from a distinct primitive one and primes in the bump are larger than the modulus. The lower bound follows. For ★ use `u=1, B=(p+1)/t, C′=(t+1)/4`, so `p=4uBC′−u−B`.

Let `f(n)=2^{#{q|n:q≤ℓ}}` counting distinct primes. For fixed `η>0`, an additional class modulo `b≤P^{1−η}` costs at most

    ≪_η l f(b)/b                                                       (2)

units. Nonunit classes cannot contribute. At the W-coordinates in common lose at most the factor `O(f(b))` in relative density; on the others use the profile. Brun–Titchmarsh applies modulo `[W,b]≤P^{1−η/2}`; summing the compatible classes gives `O_η(f(b)/φ(b))`, yielding (2) by Mertens. This does not require independence of any shifted factorizations.

Use the elementary bounds, with `B₀=ℓ^{10(C+1)}` and `1≤R≤ℓ^{3C+1}`:

    Σ_{n≤P²} f(n)/n ≪ L l,         Σ_{n≤B₀} f(n)/n ≪_C l²,
    Σ_{B₀<n≤P², n≡a (R)} f(n)/n ≪_C L l⁴/R     for (a,R)=1.           (3)

For the first two expand over squarefree divisors supported through ℓ and use Mertens. For the third write `f(n)=2^{ω′}` and take `d₀` to be the product of the `⌊ω′/2⌋` smallest counted primes. Then `d₀≤√n` (the remaining counted primes have product at least as large) and

    f(n) ≤ 2·4^{ω(d₀)} = 2 Σ_{d|d₀} 3^{ω(d)}.

Enlarge this sum to all squarefree `d|n`, `d≤√n`, supported through ℓ. On a dyad `n∼X`, each d contributes `O(1/(dR))` before its weight by CRT and `X≫R²`. Sum over d by `∏_{q≤ℓ}(1+3/q)≪l³` from Mertens, and then over the dyads. Thus in this last bound any lower cutoff `≥R²` works.

## 3. Count words, separating the one large factor which determines p

In the following rows R is the modulus of the **word**, not necessarily a VEER modulus. Use either

    direct:  N=(p+h)/c,        inverse: N=(hp+1)/c,
    R|h,    1≤h,R≤ℓ^{3C+1},    c∈{1,4},     (c,R)=1.                  (4)

Use only integral N, `R>1`. Take a list of rows fixed before p, with at most `ℓ^{o(1)}` entries per R. For fixed positive integer D let `j=−D,...,D`. Test

    N=∏_j n_j,       p^i ∏_j n_j^j ≡ −1 mod R,                         (5)

where `|i|≤D`, `i=0` in inverse, all `n_j` positive, at most k of them exceeding `B₀`, `1≤k≤2D+1`. Call `n_j` the bin for digit j. Bins need not be pairwise coprime: each prime occurrence can be assigned a digit, zero included. Thus without the size-count restriction on bins this covers every integer exponent of each prime between `−D` and D times its valuation (divide the exponent among that many occurrences). Require one of two settings:

1. `d|N` for some d in a fixed list `𝒟`, each `d≤ℓ²`, `ℓ|d`, with `W_d:=Σ_{d∈𝒟}(2(2D+1))^{Ω(d)}/d ≤ ℓ^{−1+o(1)}` (Ω counts with multiplicity);
2. `ℓ|R` for every row, with `𝒟={1}`, `W_d=1`.

For some constants `δ>0`, `K≥2` depending only on C,D, the union of successes costs in §2 units at most

    O(ℓ^{−δ} + l^K W_d L^{k−1} Σ_rows K^{ω(R)}/R).                     (6)

**Proof.** Split `d=∏ d_j`, `n_j=d_j u_j`, possible with at most `(2D+1)^{Ω(d)}` allocations. Let `u_s` be largest, so `u_s≥P^{1/(2D+1)−o(1)}`. Hold all the other `u_j` fixed. Put `F=d∏_{j≠s}u_j=N/u_s`. In direct `p=c F u_s−h`. In inverse `h p+1=c F u_s`, necessarily `(cF,h)=1`, so p is in one class modulo `c F`. Also `F≤P^{1−1/(2D+1)+o(1)}`. Thus the cost from (2) in either case is

    ≪ l f(d)/d · ∏_{j≠s} f(u_j)/u_j,                                 (7)

with an extra factor `O(f(R)/R)` if in direct `u_s` has one required class modulo R. Indeed all factors of N are units there. In (7) the other variables are `≤P²`, and at most `k−1` exceed `B₀`.

In direct eliminate p modulo R by `p≡cN`; the exponent on `u_s` becomes `s+i`. If nonzero, fixing the others gives `O_D(K₀^{ω(R)})` classes for `u_s` by cyclicity at odd prime powers and the two cyclic factors at powers of two, for a constant `K₀=K₀(D)`. Sum (7) with the extra factor using (3). This costs the second term of (6), since `f(d)≤2^{Ω(d)}` and only `k−1` harmonic sums can incur L.

Otherwise direct has `i=−s`. In inverse eliminate `n_s` by `cN≡1 mod R`. In both cases the remaining condition is exactly

    c^{−s} ∏_{j≠s} (d_j u_j)^{j−s} ≡ −1 mod R.                      (8)

Every remaining exponent is nonzero. If some `u_j>B₀`, hold the others fixed and sum on this one in `O_D(K₀^{ω(R)})` unit classes. The third bound of (3) gives the same total cost as before.

If instead all remaining variables are small, do **not** sum (7) separately for each R. For the fixed data in (8) the modulus divides the sum of numerator and denominator of a positive rational of polynomial height in ℓ. Thus there are at most `ℓ^{o(1)}` rows by the divisor bound, even if the shifts h differ. In setting 1 the small harmonic sums in (3) and `W_d` now give `ℓ^{−1+o(1)}`. In setting 2 all `d_j=1`. At least one `u_j≥ℓ^{δ₀}`, say `δ₀=1/(100(D+1)²)`, or the positive sum would be below ℓ. For fixed other variables (8) modulo ℓ permits at most `2D` classes of this `u_j`. Its weighted harmonic cost through `B₀` is `≤ℓ^{o(1)} O_D(ℓ^{−δ₀}+l/ℓ)` by the divisor bound on f. The row multiplicity and remaining small sums cost only `ℓ^{o(1)}`. This proves (6). ∎

## 4. Applying the count

Use `D=3`. For any fixed `K′≥2`, harmonic sums of `(K′)^{ω(n)}` to `ℓ^{O_C(1)}` cost `l^{O_{C,K′}(1)}` by Euler products. For `Z₀≥1` the sum with weight `1/n²` above `Z₀` in the same range costs `l^{O_{C,K′}(1)}/Z₀`. For tagged integers we may take d to be ℓ times a product of `J=⌊√l⌋` distinct primes through `exp(l^.21)`; these d are `≤ℓ²`. For any constant K′,

    Σ_d (K′)^{Ω(d)}/d ≤ (K′/ℓ) (O_{K′}(log l))^J / J!
                        ≤ ℓ^{−1} exp(−c₁√l log l)                   (9)

for some `c₁>0` by Mertens and Stirling. In particular the harmonic sum of `(K′)^{ω(R)}` on tagged R in the indicated polynomial range is bounded by the right side times a power of l, by summing multiples of d.

* For square shifts use `c=4, h=R`, setting 1 with `d=ℓ`. For `z≥Z₀`, the row sum in (6) is `≪ l^{O(1)}/Z₀` by summing on g and z. Take `Z₀=ℓ^{k−2} l^A`, `k=3,4,5,7`. Then (6) is `o(1/l)` for A sufficiently large. A payment uses only digits `−1,0,1` and a possible p letter. In (1), assign each occurrence used by r the digit `±2` and each used by M the digit `∓1`, according to `r²/M`. This works even if there is cancellation; the cost hypothesis makes the assignments possible. For small `B(M)` or `B(r)` at most three bins can be large, likewise for both integral; with just one integral at most four. The unrestricted doubled and tripled boxes are (5) with five and seven bins, including the p letter separately on X.
* Standard: use `R=4gz, h=4gz², c=1`, both rows. At fixed R the multiplicity is `≤τ(R)` per row type, and the row sum is at most a power of l by summing in g,z. Use (9) in setting 1, `k=2`: a divisor congruent to `−1` uses digits 0 and 1, and direct `−p` just changes i. Again the cost is `o(1/l)` with no cutoff on z.
* Label: use `c=4,h=R` in setting 2. At all multiples of ℓ the row sum is `≪ l^{O(1)}/ℓ`, so use `k=1`; for tagged multiples use (9) and `k=2`. A payment has precisely the available bins `u,v,N/(uv)`; if one is small (5) applies with `k=2`. A root and M both small apart from p give `k=1`.
* For S put `N=(R+1)/4`. Without p the Jacobi symbol at R excludes a hit: every odd prime divisor q of N has `(-R/q)=1`, hence `(q/R)=1`; if even, `R≡7 mod 8`. With p the ordinary target determines one class of p modulo R per signed ratio of divisors, hence costs `≪ l f(R) τ(N)²/R` units by (2). Even in the tripled box there are at most `O(3^{ω(R)} τ(N)^6)` classes, by the same root bound as in §3 and allocating occurrences. This includes (1). For both the square shifts in range and the multiples of ℓ the sum is `≤ℓ^{−1+o(1)}` by the divisor bound.

These losses together are smaller than the soluble population in §2. This proves §1.

## 5. Use the actual opening: a full veto at m and on dense changes of shift

Here is a stronger simultaneous conclusion on the same population after discarding another `o(1/l)` units. It is important to use the **joint** relation with the opening label n to do this. Require

    m=4H−1≤ℓ^C,     ℓ|m,    at least 2⌊√l⌋ distinct primes ≤exp(l^.21) in m,
    n=4Gd−1≤ℓ^C,    n|H²+4pG,     (m,n)∈{1,ℓ},                         (10)
    either  ℓ|n, n≥ℓ²,     or  q₀|n, G≤2l¹⁰.

All parameters here are positive integers. **No X, Y or S payment occurs**

* at `R=m`, or
* at **any** `R≡3 mod 4`, `1<R≤ℓ^C`, such that `m/h` divides the new Z for some `h|m`, `h≤exp(.02√l log l)`.

In particular the second case permits complete release of every other factor, arbitrary new letters, a different face, and a shift unrelated to the old square form. It is not a theorem about retention in the lcm of all three slots. Condition (10) holds for the linked FALL construction. It also holds for DASH with adaptive g, since §2's profile makes `q₀` its least negative prime beyond ℓ. With prescribed g take `q=q₀` in DASH §3 (a permitted choice); the full §5 veto is not asserted for arbitrary q there. The n congruence uses G **before** square reduction.

**Removing short factors in the payment.** At `R=m` the k=2 label test of §4 already excludes every X/Y payment having even one of its three factors `≤B₀` (the proof gave this larger cutoff). For the second case put `a=m/h`. Then `a` is tagged: `h<ℓ`, and losing `⌊√l⌋` distinct primes would require `h≥⌊√l⌋!`. Apply (6) to **all** `R≤ℓ^C`, `R≡3 mod 4`, `c=4, h` in (4) equal to R, now in setting 1 with the list in (9) and `k=2`. The row sum costs a power of l, so this also excludes every X/Y payment with even one small factor. S in the second case requires `ℓ|R+1`, giving the same static estimate as at multiples of ℓ in §4.

**A joint count.** Fix `R≤ℓ^C`, `a≤ℓ^C` (take `a=1` in the first case), odd `n≤ℓ^{2C}` and a unit residue `v mod n` for p; allow `n=1` and ignore (10) for this count. With `k=2,3`, the cost of X/Y payments with `a|N` and exactly k of the three factors above `B₀` is at most

    ≪ L^{k−1} l^{O(1)} τ(anR)^{O(1)} (a,n)/(a n R).                   (11)

Only `k=3` is still needed in this section; the other cases will be used in §§6–7. Necessarily `(a,R)=1`. To see (11), take `j=−1,0,1` in (5), `h=R,c=4` in (4). As in §3 split `a=∏ d_j`, `n_j=d_j u_j`, and vary the largest `u_s`, taking `F=a∏_{j≠s}u_j`. The bin indexed by s must exceed `B₀`. In the case of (8) we already have a restriction on the other two variables modulo R, giving at most `O(2^{ω(R)})` choices of a unit class of one given the other. The extra class of p mod n on top of its class mod `4F` costs in (7) an additional factor at most `f(n)(F,n)/n` by (2), since n is odd.

In direct with `s+i≠0`, first use the `O(2^{ω(R)})` classes of `u_s mod R`. The weight in (7) has the extra factors `f(R)/R` and `f(n)(FR,n)/n`. Write `b=(R,n)`, so `(FR,n)=b(F,n)`. We must not lose b when `R=m` and the labels share ℓ. Compatibility at b gives a second test on the two other factors: substitute `p≡v` and `n_s≡v/(4∏_{j≠s} n_j)` into (5) modulo b. Their exponents are `j−s`, both nonzero, giving at most `O(2^{ω(b)})` unit classes of either factor given the other. This recovers the b loss. All these uses of (2) have moduli dividing `4FRn≤P^{1−η}` for a fixed η by the largest-factor bound.

In detail, for the remaining sum let r be R for (8), b for the compatibility test (trivial for `b=1`); let `n′` be the part of n coprime to R. Name the two varying factors `u_j` other than `u_s` by x,y. All factors of N are units modulo R. Bound

    (F,n) ≤ (a,n) (xy,n′) ≤ (a,n) ∑_{e|n′, e|xy} e.

Split `e=e₁e₂` with `e₁|x, e₂|y`. After substitution the reciprocal weights cancel e, at a cost `f(e₁)f(e₂)`. Choose y from an original bin exceeding `B₀`; then `y/e₂>B₀/ℓ^{3C}≥r²` because at most one factor of a and one of e were removed. The test on the second shortened variable still gives `O(2^{ω(r)})` unit classes modulo r given the first. If k=2, `x≤B₀`. Thus (3) bounds the two harmonic sums by `O(2^{ω(r)} L^{k−1} l⁶/r)`. The choices for e and the allocations of e and a and all the f and root-count losses are absorbed by the divisor powers in (11). This proves (11), with the factor `1/r` supplying `1/R` or cancelling b respectively.

For `k=1`, summed over **all** `R≤ℓ^C`, the cost instead is `≤ℓ^{o(1)} (a,n)/(a n)`. Indeed in (8) the other bins are small so there are only `ℓ^{o(1)}` possible R as in §3. In the nonzero-exponent case omit the compatibility test and sum `(R,n)/R` at cost `≤ℓ^{o(1)}` by expanding the gcd over divisors. In both cases the remaining small harmonic sums with `(xy,n)` cost `≤ℓ^{o(1)}` by the same e-split, with no class condition needed. These statements require a,n,v independent of R.

**Bounded-block estimate used below and in §§6–7.** For fixed positive integers J,B, real `T≥2` and `1≤u≤T^J`,

    τ(u)^B ≪_{J,B} Σ_{d|u, d≤T} τ(d)^{(2J+1)B}.

Indeed, list prime factors **with multiplicity**, setting aside the at most J occurrences above T. Greedily group the others into blocks of product at most T, starting a new block exactly when the next occurrence would exceed that cutoff. This splits a power `q^e>T` of `q≤T` if necessary. Adjacent blocks have joint product above T, so there are at most `2J+1` blocks by considering disjoint pairs. Submultiplicativity bounds `τ(u)` by `2^J` times the largest block divisor count raised to `2J+1`; use `d=1` if there is no block. This proves the estimate. A fixed multiplicative constant in `u≪T^J` is absorbed by increasing J.

**Sum over the openings.** The unit class v is fixed by (10), since `(4G,n)=1`; discard any nonunit class. For each fixed B,

    Σ_{n,G} τ(n)^B/n ≪_B l^{O_B(1)}/ℓ,
    Σ_{m}   τ(m)^B/m ≤ ℓ^{−1} exp(−.3√l log l)                        (12)

with the bounds and structural restrictions in (10), omitting the p condition. Constants can depend on C. For m use (9) with just `⌊√l⌋` switches; `τ(uv)≤τ(u)τ(v)` and fixed divisor harmonic moments cost only a power of l. For `q₀|n` with small G the first sum follows by taking multiples of `q₀`. For `n=ℓ t`, `t≥ℓ`, the number of G at given n costs `≤τ(ℓ t+1)`. On `T≤t<2T`, `T≥ℓ`, its second moment is `≪T (log(2T))^{O(1)}`. Indeed `ℓ t+1≤3T²`; by the bounded-block estimate bound the square by `O(∑_{d|ℓ t+1,d≤T} τ(d)^{O(1)})`. Each d permits at most `O(T/d)` choices. Fixed divisor moments here and in the other sums follow from `τ(u)^j≤τ_{2^j}(u)` for integral j and the harmonic divisor sum. Cauchy with the moment of `τ(t)^B` proves (12).

At `R=m`, (11) with `a=1` and (12) suffice since `L≍ℓ l`. In the second case the sum over `h|m` and replacing `1/a` by `h/m` cost at most an extra `τ(m) exp(.02√l log l)`. It remains to justify the R sum when `(a,n)=ℓ`. Then `ℓ|N` and the prescribed class of p modulo n force **one** class of R modulo ℓ in each row. For fixed B the sum `∑_{R≤ℓ^C} τ(R)^B/R` is at most a power of l. Thus except for `O(ℓ/l⁵)` unit classes w modulo ℓ,

    Σ_{R≤ℓ^C, R≡w (ℓ)} τ(R)^B/R ≪ ℓ^{−1} l^{O_B(1)}.

Use B large enough for (11). Discard p with `−p` or `−1/p` in those exceptional classes at cost `O(l^{−4})` by (2). Now the R sum recovers `(a,n)=ℓ`; for `(a,n)=1` just sum over all R. Equations (11)–(12) again give `o(1/l)` units. All deletions are simultaneous and leave soluble primes. ∎

## 6. Debt or credit retention on an arbitrary new short shift

In fact (10) lets us retain **neither** the credit H **nor** the terminal debt on these shifts. Precisely, make the following additional simultaneous exclusions on the primes being constructed. Put `D₀=exp(.02√l log l)` and take (10).

* For `m≥ℓ^{2.3}`, no X/Y/S payment at **any** `R≤ℓ^C` with `H/h|Z` for any `h|H, h≤D₀`.
* Independently, take `1≤g≤E=exp(√l)`, `λ=1` or 4, `1≤z≤ℓ^C` with `m|p+λg z²`. When `(n,m)=ℓ`, require also `z≥ℓ n`. No X/Y/S payment at **any** `R≤ℓ^C` with `z/h|Z` for any `h|z, h≤D₀`.

These assumptions cover both shapes in the linked samplers of §5. In particular linked FALL has `n=ℓ^{3+o(1)}`, `z=ℓ^{5+o(1)}`; the specified DASH choices here have coprime labels. For `b=2gz` or `4gz` the second clause rules out retaining `b/h′` for `h′|b, h′≤D₀`, by taking `h=(h′,z)`. This addresses near-whole payment even with no obligation to retain m. The omitted divisor in these statements is **multiplicatively** bounded, not a count of primes.

**Credit.** Put `a=H/h`. For S use `(R+1)/4≡0 mod a` and sum the static estimate of §4 over R, costing `≤ℓ^{o(1)}/a`. For X/Y with `k=1,2` use the joint count with modulus 1 and sum over R. The total including S for this a costs `≪L l^{O(1)}τ(a)^{O(1)}/a` (the k=1 and S factors `ℓ^{o(1)}` fit inside L). For `k=3` use n and its class from (10); `(H,n)=1` by that congruence, so (11) gives the bound `L² l^{O(1)}τ(an)^{O(1)}/(an)` after summing R. Here and below fixed powers of τ on R cost only a power of l in harmonic sums.

For fixed B we have the second bound of (12) also with weight `τ(H)^B/H` instead of `τ(m)^B/m`, restricting to `m≥ℓ^{2.3}`. Indeed take a d of (9) in m, so `d=ℓ^{1+o(1)}` and `m=d t` with `t≥ℓ^{1.3−o(1)}`. On dyads `t∼T` the mean of `τ(dt+1)^B` costs a power of l by the identical bounded-block proof of (12), since `T≥d`. Sum harmonically in t and then by (9) over d. Thus summing over h (at most `τ(H)` choices, loss `≤D₀` in the weight), m and where needed n,G gives `o(1/l)` units by (12).

**Debt.** Put `a=z/h`. We have `(z,m)=1` and a prescribed unit class `p≡−λg z² mod m`. For X/Y with `k=1,2`, apply the joint count at **modulus m**, independently of the opening. After summing R the cost is `≪ L l^{O(1)} τ(am)^{O(1)}/(am)`. Summing h and z costs at most `D₀ l^{O(1)}` beyond the m weight, by `τ(a)≤τ(z)`, `1/a≤D₀/z`. Sum over g,λ and m by (12): `E D₀` is absorbed by the tag saving. On S for each m,g,λ,R there are `≤D₀ τ(R+1)` choices of z since `a|(R+1)/4`. Combining the two p conditions modulo m and R costs `≤ℓ^{o(1)} (m,R)/(mR)` per choice, by (2) and the static count. Even `∑_{R≤ℓ^C}(m,R)/R≤ℓ^{o(1)}` suffices.

For `k=3` combine the two prescribed classes of p modulo m and n, skipping inconsistent ones. Put `s=(m,n)`. Use (11) with modulus `mn/s`. Since `(a,m)=1`, after summing R the bound is

    ≪ L² l^{O(1)} τ(amn)^{O(1)} s (z,n)/(a m n).

The `s=ℓ` loss is recovered from compatibility at the shared coordinate: `λg z²≡H²/(4G) mod ℓ` fixes at most two classes of z. Indeed, for any fixed B, over the allowed z,

    Σ_z τ(z)^B (z,n)/z ≪ τ(n)^{O_B(1)} l^{O_B(1)}/s.

To see this expand the gcd over `e|n, e|z` and write `z=e t`. For `s=1` sum harmonically as usual. For `s=ℓ`, `ℓ∤e` and `e≤n/ℓ`, so `t≥ℓ²`. In one class modulo ℓ on each dyad `T≤t<2T`, `T≥ℓ²`, the sum of `τ(t)^B` is `≪ T l^{O_B(1)}/ℓ`. Use the block proof of (12) at cutoff `√T`; each divisor `d≤√T` contributes `O(T/(dℓ))` possibilities by CRT since the class is a unit. Finally `τ(z)≤τ(e)τ(t)`. This proves the bound. The sum over h costs at most `D₀ τ(z)` as before. Apply (12), absorbing `E D₀`; once again the cost is `o(1/l)` units. ∎

**Direct interpretation (PROVED relative to the preceding vetoes and [FALL §1](../z133/FALL.md)).** Use local letters `G,a,b,λ` from that table, unrelated to the old linked labels. A direct payment at debt one has `x=Gab`, `k=4x−p`, credit `Ga` and `kλ=b+αa` with `α=p` in I, `α=1` in II. Thus its denominators are `Gab, pGaλ, pGbλ/α`. In I write `n′k=1+4Ga²`; multiplying `kλ=b+pa` by `4Ga` gives `4Gaλ=1+pn′`, and then `n′b=λ+a`. In II write `n′=4Gaλ−1`, so `n′k=p+4Ga²`. Both labels are `3 mod 4`. At k the slot x gives X; at `n′` the slot `pGaλ` gives Y in I and S in II. Whenever the corresponding label is `≤ℓ^C`, this is in range and the budget Z is divisible by the credit. Hence if that credit contains one of the excluded partial credits of §§5–6 (against the old m, H or terminal debt, under the respective hypotheses), **both** labels must exceed `ℓ^C`.

For clarity, these are the periods M from the applicable rows of FALL §1 at debt one, with the label bounded by `M²` in each:

|Row|M|Bound|
|---|---|---|
|I1|`4Ga`|`k≤1+4Ga²≤M²` by `n′k=1+4Ga²`|
|I2, I3|`4abk, 4Gbk` respectively|`k≤M`|
|I4|`4aλ`|`n′≤λ+a≤2aλ` by `n′b=λ+a`|
|II1|`4ab`|`k≤a+b≤2ab` by `kλ=b+a`|
|II2|`4Gaλ−1`|`n′=M`|
|II3|`4Ga k`|`k≤M`|

Thus every applicable period of **that payment** exceeds `ℓ^{C/2}`. This says nothing about other solutions at these primes.

## 7. Longer changes of shift

In the **new** shift exclusions of §§5–6 one can replace `R≤ℓ^C` by

    R≤V=exp(exp(√(l log l))).

Keep all old parameters and hypotheses there, in particular `n,m,g,z≤ℓ^C`. This is a uniform increase of the shift range, not a seven-period record (compare [STEER](../z111/STEER.md) §1 for much higher periods of **all** solutions). Small R need not mean a small period: all three factors on a moving face can be large. Here the two labels in the direct interpretation must both exceed V for any retaining payment. The new input required for the extension is an average instead of the pointwise divisor bound on the small-bin case of (11).

**Details.** Put `v₀=log V` and change the cutoff for a large bin in the joint count only to `V^{10}`. We have `v₀^{O(1)}=exp(o(√l log l))`, absorbed by (12) even after `E D₀`, while `V=P^{o(1)}`. Thus all the modulus bounds for (2) still hold. In (11) for `k=2,3` replace powers of l by powers of `v₀`; (3) still applies in its proof since the shortened large variable is `>R²` and the small-variable harmonic sum is `≪v₀ l`. The summed R divisor powers and the exceptional-class Markov bound in §5 cost powers of `v₀` likewise (keep the exception count `O(ℓ/l⁵)`). For retention of `m/h` use (11) also at `k=2` and its k=1 variant below, with modulus 1 instead of n for both; the m sum of (12) absorbs `L D₀` times these log losses. Thus we do not need (6) at expanded R. The new k values classify **all** payments afresh.

For `k=1`, the union still costs `≤ℓ^{o(1)} (a,n)/(an)`. In the nonzero-exponent case sum `τ(R)^B (R,n)/R` for fixed B: expansion of the gcd gives at most `τ(n)^{B+1} v₀^{O_B(1)}=ℓ^{o(1)}` by harmonic moments. For (8), instead of the pointwise divisor bound one needs the weighted mean number of possible R. After the same e-split as in (11), write t,u for the remaining variables. R divides an integer of the form

    A t+B u      or      1+A t u²,       1≤A,B≤ℓ^{O_C(1)}

(up to exchange, from the three choices of s). The harmonic sum over `t,u≤V^{10}` weighted by `f(t)f(u)` and the divisor count of this integer costs `ℓ^{o(1)}`. Up through `t,u≤ℓ` this follows pointwise. Otherwise use dyads with larger variable of scale T at least `ℓ/2`. Both integers are `O(T^{O_C(1)})`, so the bounded-block proof in (12) reduces their divisor second moments in this variable to divisors `d≤T` with weights `τ(d)^{O_C(1)}`. For `1+A t u²` varying u, there are at most `2·2^{ω(d)}` classes (a root requires `At` a unit, with at most four roots on the 2-part). Varying t gives a linear congruence: no solutions if `(Au²,d)>1`, exactly one class otherwise. For the linear one there are at most `(A,d)` classes if varying t, or `(B,d)` if varying u; expanding the gcd costs `ℓ^{o(1)}` just as for R above. Thus each second moment is `≤T ℓ^{o(1)}` uniformly. Use Cauchy with `f≤τ` and sum the `O(v₀²)` dyad pairs. This justifies the claimed k=1 bound.

Finally for S the needed harmonic sums of `τ(R)^B τ(R+1)^B/R` restricted by `d|R` or `d|R+1` cost `≤ℓ^{o(1)}/d` for any `1≤d≤ℓ^C`. Through `R≤4ℓ^{2C}` use pointwise divisor bounds. On larger dyads of scale T, use Cauchy: for the multiple of d extract `τ(d)^B` by submultiplicativity and use ordinary moments, and for its neighbor use the bounded-block argument with cutoff `√T`, as each divisor up to this cutoff costs `O(T/(d·divisor))` by CRT. This gives the stated bound after summation. It treats S for `a|Z` with `a=m/h,H/h` directly. For `a=z/h`, use the same sum with `d|R` after expanding `(R,m)` as in the debt count (the number of z choices still costs `≤D₀ τ(R+1)`). All S losses remain `o(1/l)` units. ∎

## 8. What can move

The factor ℓ can be retained across many rows in (6); a successful word using **all** the private factors would still have been counted. For example, an X receiving family specified before p with `Σ K^{ω(R)}/R≪ℓ^{−1−ε}` in the polynomial range cannot guarantee payment using `ℓ|N`: take `k=3`. A sparse **p-dependent** selection does not have this consequence unless its whole possible list satisfies the bound. Section 5 instead uses a common constraint on two actual labels to handle even dense adaptive choices. It is not a statement about retaining only ℓ on those dense families.

For arbitrary new shifts one could release more of m or use R above the range. On the named standard bank even splitting every factor cannot give the two divisor classes; that does not ban general signed words there or transfers with a different target. At m without the specified opening the all-large-factor case is unresolved. There is no proof here that one forced sign can be turned into a funded dependence at an arbitrary prescribed prime.
