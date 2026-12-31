# ARCADE — how much joint residue information can miss the first payment?

## §0

Result: Actual primes in common dyads can retain exact independent moments of restricted residue tests of any fixed order both through `c log p` (even with prescribed quadratic signs) and on a high prime band inside the searched range, yet miss **every** seven-chart (`H_ES`) payment below period `f>exp((log p)^κ)`, `κ<1/4`; the small-prime resolution cutoff is sharp in its secondary scale.

Label: PROVED relative to [z78 WILD_ES §6](../z78/WILD_ES.md) (seven-chart dictionary and harmonic estimates), [Elsholtz–Tao](../../sources/elsholtz-tao-1107.1010.pdf) (ET) Prop 1.9 for that dictionary, Prop 1.6 for square exclusion in §2, Prop 1.4 and Cor 7.4 for (14), [z111 STEER §§3–4](../z111/STEER.md) (late loads, β-local lemma via [POINTWISE_OMEGA13 Lemma 1.1](../../POINTWISE_OMEGA13.md), clean-scale, zero-free, explicit-formula and log-free density inputs), [z79 WILD_ES §9.2](../z79/WILD_ES.md) cylinder and digit energy bounds, Mertens, PNT, the classical maximal divisor bound, Linnik for sharpness and Bombieri–Vinogradov for §8. The §6 exact-quadrature step is new relative to STEER §4 and z79 §9.3. No GRH. Internal only, no priority claim.

Scope: A one-sided test obstruction, not ES or a lower bound at any new prescribed prime. The exact law uses nonnegative real weights, **not** uniform prime sampling. It matches restricted products, with no prescribed signs on the high band `√f<q<f`; each period `<f` contains at most one such q and to exponent one. Only the approximate version uses a uniform subset of primes. The primes are soluble. The period is the seven-chart period, **not** the size of the first denominator or of one VEER shift. There is also an all-period **profile** theorem, with no integer realization asserted.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_ARCADE_OPUS.md) `ce9f969a2`, ACCEPT-WITH-FIXES on `23963203e` (including `c9e0edfaa`). Hand checks of the §0 exit, §1 resolution and sharpness, §2 potential, §3 online tilt, §4 projected moments and II2 (I2/II3 structurally), §5 costs, (15a) exponents and tilt, §6 quadrature and brackets, §7 Taylor transfer and rounding, §8 signs, main-term order and deletion. Replays: 2,000 exit instances, local partition and Ramanujan tests, 21 sharpness primes, toy Taylor algebra at 101, §8 residues at `q≡3 mod 4` in `[10⁴,1.4·10⁴]`. Not audited: ET uniformity in (14) or I3 root reduction, (4) or all of (5), full (11) constants, STEER late-load distortion substitution, analytic input (16), BV error weighting or Linnik. No sweep; these fixes not re-reviewed.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Exit tried.** At a prescribed hard prime one sufficient payment is `q=4acd−1`, `p≡−4a²d mod q`, `a,c,d>0`: indeed `B=(pc+a)/q` is integral and `4aBcd=pc+a+B`, giving denominators `aBd,pacd,pBcd`. For `c=1` this is ★. We tried to force a positive count by combining trial moduli before minorizing, using correlated tests of `p` at several nearby primes with the quadratic obstruction removed first. A sufficient input would be a joint test nonpositive on all misses and positive at the specified p. The theorem below obstructs **positive average on the sign fibre** as a way to make that test; it applies even to implications valid only on actual primes of the indicated size. It does not bound tests at individual inputs by their averages.

## 1. Statement

Use all seven unit-atom lists in [WILD_ES §6, Lemma E](../z78/WILD_ES.md), with both orientations and I3 split into individual roots. `H_ES` is their least hit period (possibly infinite). Write

    l(q) = log q / log log q.

Fix `A≥1`. There are sufficiently large constants `C=C(A)` and `b=b(A)≥7` with the following property. At each prime `q>b` let `λ_q` be normalized Haar measure on the q-adic units or on **either** prescribed Legendre sign there, independently at each prime. Use any finite-dimensional space `V_q` of real locally constant functions on that support, containing 1. For an orthonormal basis `φ_q=(1,f_q)` in `L²(λ_q)` assume

    K_q := sup_z |φ_q(z)|² ≤ q exp(−C l(q)).                       (1)

Here the square is the sum of squares. This is basis independent: `K_q` is the maximum squared norm of point evaluation. On a partition into cells it is the reciprocal of the smallest cell mass for the space of all cell functions.

The joint moments to retain are

    𝔼 ∏_i v_i(z_{q_i}) = ∏_i ∫ v_i dλ_{q_i},      v_i∈V_{q_i},       (2)
    b<q₁<...<q_n,              ∏_{j<i} q_j ≤ q_i^A   for every i.

This includes **all** products on at most `⌊A⌋+1` primes, without a comparability condition. The spaces, signs and coefficients can be selected jointly in advance, not after seeing the random digits.

**Theorem.** Choose C and then b sufficiently large in terms of A, including its choices of k below, the higher order `2j` of §8 and the exponent B of (15a) via §7. Neither depends on η or the spaces.

* There is a probability law on profiles `(z_q)∈∏ ℤ_q^×` satisfying (2) and avoiding **every** one of the seven lists at **all periods**. It has `z≡1 mod 840` and unit squares through b.
* Fix `η>0`. There are unbounded primes `f≡3 mod 4` and dyads `(X,2X)`, independent of the tests and signs, with

      L=log f,      R=L^{4+η},      log X ≍_{A,η} R,

  on which the following holds for all choices at `b<q≤R`. Let the functions there use only residues mod `q^{h_q}`, `h_q=⌊A log R/log q⌋`. There is a probability law on actual primes `p∈(X,2X)` satisfying (2) for those primes q, with `z_q=p`. Every p in its support has the indicated signs, `p≡1 mod 840`, unit squares through b, and

      p≡−1 mod f,                     H_ES(p)=f.                       (3)

  Thus `f>exp((log p)^κ)` if `κ<1/(4+η)` and f is large.
* **High band, same law.** Simultaneously at **every prime `√f<q<f`** take `λ_q` uniform on all units mod q (no sign prescription), with `V_q` functions mod q satisfying the same (1). Retain the identity in (2) for *all* products on at most `k=⌈2(A+1)⌉` distinct such primes, even **conditionally on the tested small-prime digit vector**. In particular all mixed products with a low part from (2) and a high part of this bounded order have the independent means. This works for the trial primes q themselves, not just for small factors of trial moduli. It does **not** preserve individual hit sets: the nonempty period-q trial sets contain only `exp(O(l(q)))` residues by the divisor bound on `τ₃((q+1)/4)` (§2), too few for admissible cells in (1) with C sufficiently large. See Sharpness and §9.
* If the high spaces include the local Legendre symbols, every p used can additionally have **sign-corrected mean `≫L²` for the opening payment on the high primes**, yet actual count zero there (§8). This does not amount to prescribing every high sign.
* For any fixed `0<ζ<1` the scales (including `c₁` in §6) may be chosen also depending on ζ so that a uniform set of `≥X^{1−ζ}` distinct such primes retains all **unconditional** moments above to error `≤X^{−1+ζ}` for any test in their span bounded by 1. The same error bound holds in total variation on the **small** tested digit vector (compared with the exact law).

**Simultaneous narrow prescriptions.** In particular one may prescribe any one list of small primes through R obeying the product restrictions in (2), and at *each* of them demand an arbitrary subset of relative mass `≥exp(C l(q))/q` in the indicated support, at the tested precision. One may simultaneously impose the same mass rule on any k distinct high primes. There exists an actual prime satisfying all these demands and (3), with the prescribed signs even at the other primes through R. Indeed shrink each subset if necessary to a mass between that threshold and twice it (a single residue costs at most `2/(q−1)`). Test the two-cell partitions: (1) holds and the joint mass is positive by (2). At precision one this allows sets of only `exp(O_A(l(q)))` residues each, not the much larger local sets allowed by STEER at **every** successive prime. We do not allow arbitrary dependence on the previously realized residues here.

**Test consequence.** Let W be *any real linear combination* of the allowed low, high and mixed products, allowing constants, negative weights and cancellations between moduli. If `W(p)>0` implies a seven-chart (`H_ES`) hit of period `<f` on the indicated primes (even allowing the endpoint congruence in (3) as a hypothesis), then its independent mean is nonpositive. This is immediate by taking the exact expectation. It also applies to nonlinear combinations whose **expanded** functions belong to the span. No bound on coefficient sizes is needed. A pointwise sign fibre may be chosen to match the signs of some other fixed prime at all the indicated small q away from that prime; this does not match that prime's actual residue vector. The conclusion is not that every prime with those signs misses.

For instance, on a small-prime sign coset modulo q one can take the real and imaginary parts of any collection of multiplicative characters respecting (1): after removing duplicate restrictions up to scalar and closing under conjugation, the complex orthonormal characters have modulus one. On unconditioned units one can take arbitrary additive frequencies mod `q^{h_q}` (including negatives and zero) in number `d≤q exp(−C l(q))/2`. Distinct columns have inner product at most `1/(q−1)` in absolute value by the prime-power Ramanujan sum, so `K_q≤2d`. These examples need not be used together. Analogously on the high band one can use multiplicative modes up to its rank cutoff, or additive modes up to half that cutoff. The theorem permits arbitrary bounded-resolution partitions as well as Fourier spaces.

**Sharpness of (1) in the scale l(q).** One cannot replace C by every small positive absolute constant, even at rank two on **one** negative prime coordinate. Let P be the product of the first j odd primes. Linnik gives `q≡−1 mod 4P` prime with `log q≪j log(2j)`, so `2^j≥exp(c l(q))` for an absolute `c>0` and large j. For every `a|P` the distinct residues `−a mod q` give the opening payment with `c`-letter 1 and `d=(q+1)/(4a)`. All lie in the negative coset: `(s/q)=1` by reciprocity for every odd prime `s|P`. In that coset their union has mass `2^{j+1}/(q−1)=o(1)`. The span of 1 and its indicator has `K_q=(q−1)/2^{j+1}`. Its strictly positive independent mean cannot be retained on any avoider law when `q≤R<f`, or on all-period avoiding profiles. This compares **orders, not constants**; no assertion that the hits of interest always use one prime.

Compared with [BLIND §§1–3](../z111/BLIND.md), [STEER](../z111/STEER.md) and [z133 BYPASS §§4,6–8](../z133/BYPASS.md), the question is not whether one path can obey local choices of positive density. It is whether a common law on actual avoiding primes can preserve **all** the listed correlations exactly, even for cells of relative measure only `q^{−1+o(1)}`. We cannot simply force every such cell at every step. The proof below corrects rare failures **in aggregate**, then corrects again after imposing the cost of realizing primes.

**Local notation.** The opening letters `a,B,d` are separate from the moment order a, residue a in `J_{q,a}`, lcm d and forbidden mass `d_q`. B denotes a test column in §§3,5 except for the scalar exponent B in (15a) and §7. The distortion `D=16` is unrelated to the dyadic `D′` in (14), loads `D₁,D_*` or matrix `D_q` (locally D in §7). U is a smooth cutoff in §4 and a clean scale in §6. T is a summation cutoff in (4)–(5) and §8, but Taylor degree in §7; t in §6 is the bracket truncation level.

## 2. Saving almost a full prime on most histories

Write `N_m` for the number of indexed atoms of period m. Recall the first moment and record the higher moments with order dependence:

    ∑_{m≤T} N_m/m ≪ (log T)³ (log log T)^{O(1)}                       (4)

for large T ([WILD_ES §6.2](../z78/WILD_ES.md)), and for every positive integer a,

    ∑_{m≤T} N_m^a τ(m)^{2a}/m ≤ exp(C₀^a) (log(3T))^{C₀^a}.            (5)

Here and below constants like `C₀` are absolute, enlarged as needed. To check growth in (5), use the proof of [BLIND §2](../z111/BLIND.md). Powers `τ(n)^j` alone have Euler factors bounded by `(1−1/s)^{−2^j}` at prime s: a tuple of j exponents from `[0,v]` gives the counts of each subset of exponents ≥i over `1≤i≤v`, which recover the tuple. This suffices for the `τ₃(h) 2^{ω(h)}` bounds at `m=4h` and `τ₃(h)` at `m=4h−1`, using Cauchy for the shift. The other bounds are `∑_{rs=h}τ(F)` for `F=r+s,4r²s+1`. Raising to a costs `τ(h)^{a−1}` times the sum of a-th powers. By Cauchy in harmonic measure on r,s we need only `τ(F)^{2a}` apart from ordinary divisor moments. In dyads fix the smaller-scale variable; write Z for the larger scale. For `Z≥2`, `F≤Z^{O(1)}` and it has at most two roots mod each prime power as polynomial in the larger variable. Strip primes exceeding Z with multiplicity and group the others successively in maximal blocks of product ≤Z. Two consecutive blocks have product >Z so there are absolutely boundedly many blocks. Bound by the largest divisor count of a block, giving

    τ(F)^{2a} ≤ 2^{O(a)} ∑_{d|F, d≤Z} τ(d)^{O(a)}.

The count per d is `O(2^{ω(d)}Z/d)`. Euler products and the logarithmic number of dyads prove (5), also covering bounded Z by increasing constants.

Take `V<q≤2V` dyadic and `a=⌊c₀ log log V⌋`, `c₀>0` sufficiently small. We start beyond a sufficiently large b. Then

    ∑_{P⁺(m)≤2V} N_m^a τ(m)^{2a}/m ≤ V^{o(1)}.                      (6)

Up to `log m≤log³(2V)` use (5); above it double this log bound successively and use Cauchy with (5) at `2a` and the smooth harmonic tail above `log m>t`, bounded by `exp(−t/log(2V))(log V)^{O(1)}` by Rankin and Mertens. Take `C₀^{2a}≤(log V)^{1/3}`. These bounds are summable also after the doubling.

**Potential.** Fix `D=16`. At a history revealing whole prime coordinates through some cutoff, sum over all future `q>b` and ordered a-tuples of atoms ending at q, i.e. with periods `m_i=q^{e_i}u_i`, `P⁺(u_i)<q`, `e_i≥1`. Take `d=[u₁,...,u_a]` (lcm). Discard incompatibilities on d and contradictions with the history. Do **not** test mutual compatibility at q. Give each remaining term weight

    ∏_i D/φ(q^{e_i}) · ∏_{s^v∥d still unrevealed} D/φ(s^v).            (7)

At empty history the part for `V<q≤2V` is at most

    V^{1−a+o(1)}.                                                     (8)

Indeed majorize the product of the `N_{m_i}` by the average of their a-th powers and use symmetry, keeping the first period. The other q-exponents each cost `O(1/V)`. The sum over all other old parts costs at most

    D^{ω(u₁)} τ(u₁)^{a−1}/φ(u₁) · V^{o(1)}.

At `s^v∥u₁`, after removing `D/φ(s^v)`, sum by the maximum excess j of the other exponents over v (zero if none). The result is at most `(v+1)^{a−1}∑_{j≥0}(j+1)^{a−1}/s^j`. At `s∤u₁` use `1+2D∑_{j≥1}(j+1)^{a−1}/s^j`. For `s≤4^a`, after extracting the displayed factors, allow `a^{O(a)}` per prime by summing against `2^{−j}`. Together these cost at most `exp(O(4^a a log(2a)))=V^{o(1)}` for small `c₀`. For `s>4^a`, use `j+1≤2^j` to bound the remaining factor by `1+O(D 2^a/s)`; Mertens gives `V^{o(1)}` again. Finally `m₁` determines q; absorb constant powers of `τ(m₁)` into (6) for large a. This proves (8).

Draw square units through b, with `1 mod 840`, conditioning the future potential to be at most `1/2`. This has probability at least `1/2` before conditioning for large b by (8): each unit cylinder has cost at most `6^{ω(d)}/φ(d)` in the prefix. All atoms ending there fail by square exclusion. At each subsequent q keep only choices avoiding current atoms and for which the new potential is at most the old one plus `q^{−2}`. It thus stays ≤1. Write E for the excluded subset in the q-coordinate. Its **unit Haar** measure is at most `2/D`: the current part of the potential is `(Dw)^a`, with `w=∑1/φ(q^{e_i})` over individual atoms now activated on their old digits. Hence `w≤1/D`. Among the strictly later terms those using q have expected new value under unit Haar exactly `1/D` times their previous value; the others do not change. By Markov the increment restriction excludes at most another `1/D`. Consequently `λ_q(E)≤1/4` even with a prescribed sign.

**Rare histories.** Suppose each transition so far was supported on the allowed set with density ≤D relative to unit Haar. In particular any class on any previously exposed modulus d has probability at most

    2D^{ω(d)}/φ(d).                                                  (9)

For any fixed `J>0`, there is `H=H(J)` such that at every next q, uniformly in those transitions,

    Pr(λ_q(E)>q^{−1} exp(H l(q))) ≤ q^{−J}.                           (10)

In fact by (9) the expected remaining potential on any future dyad is at most twice its empty-history bound (8). This gives `𝔼 w^a≤V^{1−a+o(1)}` for the current q. Markov at a fixed constant times the threshold in (10) costs `q^{1−c₀H+o(1)}`. The mean Haar measure violating the increment restriction is at most `q²` times the expected new potential on strictly later terms when the q-digit is drawn by unit Haar. By (8)–(9) that is smaller than every inverse power of q. Another Markov inequality and `λ_q≤2` times unit Haar prove (10). The potential sums are nonnegative countable sums; the conditional choices below are measurable.

## 3. Correct the missing moments online

Choose `J=20(A+2)`, `C>2H(J)` in (1), and b sufficiently large. A history just before q is bad if it is in the event of (10). On bad histories take `λ_q` restricted to `Eᶜ` and normalized. On the others we can prescribe the vector y of conditional expectations of `f_q` at cost `|y|≤q^{−6}`. Indeed put

    T=∫_{Eᶜ} φ_q φ_qᵀ dλ_q,      density = 1_{Eᶜ} φ_qᵀ T⁻¹ (1,y)ᵀ

relative to `λ_q` (in this formula `(1,y)ᵀ` denotes a column). Since `‖I−T‖≤λ_q(E) K_q=o(1)` and `|(I−T)e₀|≤λ_q(E)√K_q` for the constant column, the density on `Eᶜ` is `1+O(λ_q(E)K_q+√K_q |y|)=1+o(1)` uniformly. It is positive there, gives the requested normalization and moments, and `𝔼[f_q f_qᵀ | history] ≥ .9 I` in quadratic-form order. Both transitions obey the density bound used in (9).

Let `B_t` be the column of all products of one nonconstant basis member at each prime in a support as in (2) through t, including the empty product. By (1),

    sup |B_t|² ≤ ∑_{m≤t^{A+1}} m ≤ t^{2(A+1)},

because the product m determines the support. Denote the number of primes in a column's support by r. We maintain the lower Gram bound

    𝔼|uᵀ B_t|² ≥ λ(t) ∑_j 2^{−r_j}|u_j|²,       λ(t)=1−∑_{b<q≤t} 2q^{−3} ≥ 1/2.   (11)

Before adding q take B to consist of the previous columns that can be multiplied by one `f_q` entry in (2): these have support product at most `q^A`, so `sup |B|≤q^A`. Let

    G=𝔼[1_good BBᵀ],       M=𝔼[1_bad B f_qᵀ].

The latter matrix uses just the bad transition already specified. By (10)–(11), `G≥(q^{−A}/2−q^{2A−J}) I` (use `2^r≤q^A`) and `‖M‖≤q^{A+1/2−J}`. Take `yᵀ=−Bᵀ G⁻¹ M` on good histories. Its norm is `O(q^{3A+1/2−J})≤q^{−6}`, so the prescription works. Now `𝔼[B f_qᵀ]=0` **exactly**. All new nonconstant products have zero expectation; old ones are unchanged.

To verify (11) decompose a test as `F₀+f_qᵀ F₁`, with old coefficients in `F₀` and one old polynomial per new basis member in `F₁`. On good histories the conditional squared norm is at least

    (1−q^{−3}) |F₀|² + .6 |F₁|²

by the small y bound. Drop bad histories. Replacing the last display's restricted expectation by the full old one costs at most `q^{2(A+1)−J}` times the sum of all squared coefficients by the sup estimate. Relative to the weighted coefficient norm in (11) this costs at most `q^{3(A+1)−J}`, since `2^r≤q^{A+1}`. The inductive bound applies to each old polynomial, and `.6≥1/2` pays for the new support factor. Thus (11) persists from its trivial initial case. This proves (2) by expansion, including arbitrary lengths allowed there. Successive kernels give the profile law; every atom is excluded at its last prime.

The extra Gram bound matters: matching just moments at each q would not prove independence, while requiring the requested moments on **every history** could be impossible on the bad histories.

## 4. Paying for the height cutoff with superpolynomial confidence

For actual primes use the seven-chart (`H_ES`) atoms of period `<f` and draw the path of §§2–3 through `Y=L^K` with K a sufficiently large fixed constant. Specify the required spaces and signs through R, constants with no sign request thereafter. Use the same `β=1+1/log L` and projection envelopes as [STEER §3](../z111/STEER.md). For an atom E with modulus m put `u=m_Y` (full Y-smooth part),

    Z_E = β^{ω(m)}/φ(m) · ∏_{q^v∥u} ∑_{i=0}^v φ(q^i) [chosen class agrees with E mod q^i],
    S_* = ∑_E Z_E (1+log u).

**Claim.** For every fixed positive integer a,

    𝔼 S_*^a ≤ L^{3a+o(1)}.                                             (12)

The first-moment estimate of STEER alone does not let us erase the costly paths while preserving the joint moments. Here the large power moment needs the *first*-moment exponent per copy. We give that argument in detail.

For an a-tuple of atoms use (9) on each compatible intersection of projected prescriptions. The product of the selected totients divided by the totient of the lcm of the selected moduli costs at most `∏ u_i/[u₁,...,u_a]`: at each prime cancel a largest selected totient and then increase selected depths to full depths. Choices of depths, the factors D in (9) and `1+log u_i` cost `O(log Y) τ(u_i)^{O(1)}` per atom. Thus, writing `V(n)=β^{ω(n)} n/φ(n)` and

    T(u)=∑_{uv<f, P⁻(v)>Y} N_{uv} V(v)/v            (include v=1),

we have

    𝔼 S_*^a ≪_a (log Y)^a ∑_{u₁,...,u_a smooth} ∏_i (τ(u_i)^c T(u_i)) / [u₁,...,u_a]
             ≪_a (log Y)^{O_a(1)} ∑_{u smooth} τ(u)^{O_a(1)} T(u)^a/u.                 (13)

Here smooth means Y-smooth, c is an absolute constant absorbing also `V(u)`. The second bound is the same arithmetic-geometric mean and prime-by-prime lcm calculation as for (8), now with fixed a.

Crude bounds in the last sum are `L^{O_a(1)}` by Jensen in the v-sum (total reciprocal weight ≤`1+L`), (5), and ordinary harmonic divisor moments with Cauchy. This works also after any fixed increases of powers on `N_{uv},τ(u),V(v)`. In particular `u>U=exp((log L)³)` contributes less than any inverse power of L, by Cauchy over u with the smooth reciprocal tail `≪_K exp(−c_K(log L)²)`. The portion with `uv≤U⁴` costs only `(log L)^{O_a(1)}` by the same crude bounds with log cutoff `4 log U`. Split T before taking powers.

**First moment on a prescribed smooth part.** For `u≤U` we use

    T₀(u) := ∑_{U⁴<uv<f, P⁻(v)>Y} N_{uv}/v ≪ τ(u)^{O(1)} L³ (log L)^{O(1)}.             (14)

For even periods `uv=4h` one must have `4|u`; put `h=(u/4)v`. Distribute the factors of `u/4` among the two or three parameter letters, in `≤τ₃(u)` ways, and sum over the remaining letters with their reciprocal weights. Once the allocation is fixed we may enlarge the free ranges. We use dyadic ranges with smallest scale 1, all letters ≤f.

* I2, II3 cost three harmonic sums. For I4, II1 sum `τ(r x+s y)` with `rs=u/4`, `xy=v`. For x on the larger scale X, `X≫U^{3/2}`, the coefficients of the linear polynomial are polynomially bounded in X. By ET Cor 7.4 the average over x is `≪τ((r,s y)) log(3X)≤τ(u) O(L)`; interchange roles as needed. For I1 the corresponding divisor count is `τ(4r²s x² y+1)`. By ET Prop 1.4 its average on a dyadic rectangle is `≪L log(1+4r²s)`, since `4r²s` is polynomial in the larger scale. The two dyad sums now give (14).
* For I3 write `c=c₀ c′, d=d₀ d′, f₁=f₀ f′` for the three letters of `4cdf₁` (`f₁` is not the endpoint prime), `c₀d₀ f₀=u/4`. On the allowed coprime parameters the number of roots equals `ρ_d(f₁)` where `ρ_d(m)` counts roots of `4d x²+1 mod m`, by inversion and scaling at odd unit primes. This is at most `τ(f₀) ρ_d(f′)` by the prime-power root formula. For each dyad `d′∼D′` we have

      ∑_{d′∼D′} ∑_{f′≤f} ρ_{d₀ d′}(f′)/f′
          ≤ (2/f) ∑_{d′≤2D′} ∑_{x≤f} τ(4d₀ d′ x²+1) ≪ D′ L log(1+4d₀).

  Indeed each root occurs at least `f/(2f′)` times, and the last bound is ET Prop 1.4 again. Pay the dyads of d′ and the harmonic c′ sum. This avoids replacing the twisted root count by a full extra log.
* II2 has odd u and multiplicity `≤τ₃((uv+1)/4)` on its progression. On `v∼V′`, `V′≫U³`, the product j of the two smallest factors is `≤(uV′)^{2/3}≤V′` for large L. For `j|(uv+1)/4`, v is in at most one class mod `4j`, so its count is `O(V′/j)`. Sum with weight `6τ(j)` to get `O(V′ L²)` and sum the dyads.

This proves (14). To reinsert `V(v)` on this remaining range, use three-factor Hölder as in WILD_ES §6.2: for fixed `0<t<1` the weighted sum is at most

    T₀(u)^{1−t} (∑ N_{uv}²/v)^{t/2} (∑_{v≤f} V(v)^{2/t}/v)^{t/2},

with the middle sum on the same rough range. The last parenthesis is `≤L^{1+o(1)}` by Euler products (`β^{2/t}=1+O_t(1/log L)`). Insert (14) into (13). The harmonic u-sum of fixed divisor powers alone is `(log Y)^{O_a(1)}` by smoothness; that of a-th powers of the middle sum with the same divisor weights is `≤L^{O_a(1)}` by the crude estimate. Hölder in u therefore gives exponent `≤3a+O_a(t)+o(1)` for (13). Let t be arbitrarily small. This proves (12).

## 5. Selecting fibres and restoring the low moments

Take `0<σ<η`, `ρ=(3/4) log β`. For any fixed `J′>0` and K sufficiently large in terms of `J′,η`, except on path probability `≤L^{−J′}` one has

    S_* ≤ L^{3+σ},     ∑_{E:q|m_E} Z_E ≤ ρ  for every q>Y.             (15)

Use (12) with `aσ>J′+2` for the first assertion. For the other use [STEER §3 (5)](../z111/STEER.md): the expected sum of squared late loads is `≪_K L^{C₁}/Y`, with `C₁` independent of K. That calculation only needs (9) in place of its (3); replacing its constant local distortion by D changes only constant divisor powers and log-log factors. Take `K>C₁+J′+10`, also `K>4+η`.

**Interface with STEER.** For every retained path we can preload `h_q` digits through R (at 2 at least three) at log cost `O_A(R)` by `π(R)≪R/log R`. Under independent unit digits conditioned on this preload, whenever the total live `β^{number of free primes} × probability` load at a prime through Y exceeds ρ, fix one further digit there along the path. On every such projection `Z_E` bounds that weight by taking the summand at the current depth clipped at the tested depth. No deterministic event can hold because the path avoids all atoms supported through Y. By (15) no larger prime needs to be touched. Every appended `log q` costs at most `ρ^{−1} log q` times the sum of the incident envelopes, each charged at most `v_q(m_E)` times at q. Thus on the resulting fibre, with fixed modulus Q,

    log Q ≪_A R + S_*/ρ ≪_A R,     total live weight S ≤ S_*.

Append `p≡−1 mod f`, giving a fixed residue mod `Q′=Qf`, disjoint from all earlier coordinates at f. Let F be the indicator of avoiding all seven-chart (`H_ES`) atoms of period `<f`, and δ its mean on this uniform unit fibre. By the local lemma in [STEER §4](../z111/STEER.md), `δ≥exp(−4S/3)`: the free digits are independent, every event has a prefix support at each prime, and the total load at any prime is ≤ρ. We will realize each such fibre on primes with **additional** high-band moments (§§6–7).

**One more check on retained paths.** High primes `√f<q<f` are beyond Y. Every period `<f` contains at most one, to exponent one. Fix the digits at all other primes, calling them old. For each high q let `E_q` be the set of forbidden unit residues at q from atoms activated on their old digits, and let `d_q=λ_q(E_q)`. Write `𝔼_F` for expectation under Haar conditioned on F on the given fibre; set `D_* = max_q K_q d_q`. With `a=⌊c₃ log L⌋`, `0<c₃<min(c₀/2,1)`, we can require for any prescribed fixed B, by choosing `C=C(A,B)` sufficiently large in (1),

    𝔼_F D_*^a ≤ f^{−B}.                                              (15a)

Here B will depend only on A. The additional paths deleted have probability `≤f^{−B}`. Indeed expand `d_q^a` using the sum over activated atoms divided by `q−1` as upper bound on `d_q`. For an a-tuple as in §2 with old lcm d and compatible old digits, the conditional probability of their joint prescription is at most

    β^{ω(d)}/φ(d) · ∏_{s^v∥d, s≤Y} ∑_{i=0}^v φ(s^i) [chosen class agrees mod s^i].

This follows from the cylinder bound of [z79 WILD_ES §9.2](../z79/WILD_ES.md) (conditional on avoidance a cylinder costs ≤β per free prime times its probability) and projection as above; f does not divide d. Its expectation over paths restricted to (15), **without normalizing**, is `≤2(β D)^{ω(d)} τ(d)/φ(d)` by (9). Thus on `V<q≤2V` in the band the sum of these path expectations of `𝔼_F d_q^a` is `≤V^{1−a+o(1)}` by (6)–(8). The same proof applies: the extra factor `τ(d)` costs `τ(u₁)` and changes the excess sum exponent `a−1` to a, and the dyadic a here is no larger than in (6). Since `l(q)≥l(f)/2`, after multiplying by `K_q^a` and summing dyads the bound is `f^{1−Cc₃/2+o(1)}`. Markov gives (15a).

**Restore (2) on small primes.** Before deleting paths, let B denote `B_R` above (reset B). By (11) its Gram matrix is `≥(1/2) R^{−(A+1)}I` and `sup|B|≤R^{A+1}`. Take `J′>10(4+η)(A+2)`. With `G=𝔼[1_retained BBᵀ]` and `w=𝔼[1_deleted B]` after both deletions, we still have `G≥(1/4)R^{−(A+1)}I` and `|w|≤2L^{−J′}R^{A+1}`. Replace the path measure by the density

    1_retained (1+Bᵀ G⁻¹ w).

The parenthesis is uniformly `1+o(1)`. All first moments of B, including the constant, are restored exactly. Group by the finitely many small-prime digit vectors and keep one retained fibre per positive-mass vector. These masses are the mixing weights for §7.

## 6. Exact quadrature on primes, and what it buys on the fibre

On the unbounded clean scales U of [STEER §4](../z111/STEER.md) (reset U) take `X=U^{A₀}` for its fixed sufficiently large `A₀`. For the nonnegative smooth bump g of integral I supported in `(1,2)` there, give primes initial weights `μ_p=(log p)g(p/X)/(IX)`. The cited smoothed estimate is

    ∑_{χ primitive, cond χ≤U} |∑_p μ_p χ(p) − [χ principal]| < 1/5.     (16)

There is a positive reweighting by factors in `[3/4,5/4]` which gives **exactly** uniform unit probabilities at all moduli `≤√U`. Indeed take the characters with primitive conductor `≤√U` on the units mod the lcm of all those moduli. All primes in the sum are units. Their character Gram matrix for μ is identity with absolute column errors summing to `<1/5` per column: in any one column all character ratios have distinct primitive inducers of conductor ≤U. Invert on the constant column by a Neumann series. The resulting coefficients differ in `ℓ¹` from the constant vector `e₀` by at most `1/4`; the linear combination of the characters with those coefficients is the required multiplier (take its real part by conjugation symmetry). In particular the reweighted measure has mass one. No uniformity at all scales is used.

Choose f by fixed-progression PNT with `R∼c₁ log U`, `c₁>0` sufficiently small depending on A,η. Then `log Q′≪_A R` allows us to take `Q′≤U^{1/4}` on **all** retained fibres. Condition the prime measure on any one of these fibres (probability `1/φ(Q′)`), and denote its expectation by `𝔼_P`, versus `𝔼_H` for Haar on that fibre. They agree on all cells of modulus `≤U^{1/4}` by the lcm rule.

**Bracketing.** For any avoidance indicator G on the fibre of at most `f³` prefix atoms with absolute periods `<f` there are `B₋≤G≤B₊` made of cells of log modulus `O(L(S+L²))=o(R)` with

    𝔼_H(B₊−B₋) ≤ δ exp(−2L²).                                        (17)

Here δ always refers to F, not G. Use [z79 WILD_ES §9.2](../z79/WILD_ES.md): order the indicators `I_j`, and on `I_j=1` truncate the earlier avoidance `G_j` to digit log level `t=C₂L(S+L²)`, calling it `u_j`. Its conditional mean-square error is `≤2^{−t/(2L)}` by the digit energy inequality, which needs no load bound. Omit dead atoms, and use zero brackets for a deterministic true atom. Take

    B₋=1−∑_i I_i(1−∑_{j<i} I_j u_j)²,       B₊=(1−∑_j I_j u_j)².

At the first true atom the subtracted term is one, and with no true atom both expressions are one. With `u_j=G_j` both equal G. By Cauchy both mean errors together cost at most `2f⁹ 2^{−t/(2L)}`: on a miss of avoidance they are sums of squares of partial or full errors `∑ I_j(u_j−G_j)`. Each cell costs log modulus `≤3L+2t`. This proves (17) for a sufficiently large absolute `C₂`. Consequently

    |𝔼_P G W−𝔼_H G W| ≤ 2 ‖W‖∞ δ exp(−2L²)                             (18)

for any W depending on residues of combined log modulus `o(R)` as used below. Indeed the two measures agree on `B₋W` and `B₊−B₋`.

## 7. Correcting a whole band inside the search

Return to the notation at (15a), with F avoiding precisely the seven-chart (`H_ES`) atoms of period `<f`. Conditional on the old digits under F, the high digits are **independent**, each uniform off `E_q`. With `D₁=∑_q d_q`, we have

    𝔼_F exp(D₁) ≤ 1/δ                                                (19)

by `Pr_H(F | old)≤∏(1−d_q)`. This avoids a worst-case bound on the **sum** of the loads. Set `l=l(f)`, `M=100(k+1)`, `J₀>10(M+2)/c₃`, `ε=exp(−J₀ l)`, and use `B=100(M+2+J₀)` in (15a). Call the old digits regular if `D_*≤ε⁶`. By (15a) their complement has F-probability at most `f^{−B} ε^{−6a}≤f^{−B/2}`.

**One analytic parameter.** For `φ=φ_q` as in (1), put `D_q=∫_{E_q} φφᵀ dλ_q` and

    w_q(z)=(1−z d_q) φᵀ (I−zD_q)⁻¹ e₀,      P(z)=∏_q √w_q(z).

The square roots start at 1 for `z=0`. Use the **variable** disk `|z|≤r=ε/(D_*+√D_*)` (if `D_*=0`, simply `P=1`). The factors w are within `O(|z| K_q d_q)=O(ε)` of 1, using `‖D_q‖≤K_q d_q`, `|D_q e₀|≤√K_q d_q`. On regular old digits `r≥1/ε`; then `w_q(1)>0` is a density relative to the allowed law with `𝔼_allowed[w_q(1)φ]=e₀`, by integration. Its nonconstant basis Gram is `≥.9 I`, as in §3. Thus `P_*²`, where `P_*=P(1)` on regular old digits and zero otherwise, restores all high product means after normalization. No value at 1 is needed on irregular old digits.

We approximate `P_*` by the same formal Taylor rule everywhere, including the irregular old digits. On the variable disk, writing `d=d_q`, `D=D_q`, for `d<1/2` we have

    𝔼_allowed |w_q(z)−1|² ≪ |z|² K_q d²,
    𝔼_allowed w_q(z) = (1−z d)/(1−d) · [1+(z−1)e₀ᵀD(I−zD)⁻¹e₀]
                      = 1+O((|z|+|z|²) K_q d²).

The first bound uses orthonormality before restriction, with cost `1/(1−d)`; for the second use `e₀ᵀD(I−zD)⁻¹e₀=d+O(|z|K_q d²)` and cancel the linear terms. Since `|w|≤Re w+O(|w−1|²)` near 1 and `(r+r²)D_*≤2ε`, the conditional expectation of `|w_q|` is `≤1+O(ε d)`. For `d≥1/2` use the pointwise `1+O(ε)` instead. By independence,

    𝔼_F[|P(z)|² | old] ≤ exp(O(ε) D₁),      𝔼_F exp(O(ε) D₁) ≤ 2.

The second bound holds for every fixed implied constant by Jensen and (19), since `log(1/δ)≪L^{3+σ}`. Put `T=⌈(M+2) log L/J₀⌉` so `4T≤a` eventually, and let P₀ be the Taylor polynomial through T evaluated at 1. By Cauchy's formula in conditional `L²` on the radius r the squared norm of coefficient j is `≤r^{−2j} exp(O(ε) D₁)`. On regular digits this bounds the squared error by `O(ε^{2T}) exp(O(ε) D₁)`. On the complement bound the squared norm of P₀ itself by

    (T+1)² max(1,r^{−2T}) exp(O(ε) D₁) ≤ f^{2M+5}(1+D_*^{2T}) exp(O(ε) D₁).

Its expectation there is `≪f^{2M+5−B/4}` by Cauchy, using `𝔼_F[1_irregular(1+D_*^{4T})]≤2 f^{−B/2}+f^{−B}` from (15a). Thus `‖P₀−P_*‖₂≤f^{−M}` and the squares differ in `L¹(F)` by at most `3f^{−M}`.

**Cost of the old-digit dependence.** For each high q and unit a, the indicator `J_{q,a}=[a∈E_q]` is one minus an avoidance indicator of old prefix atoms: take the old parts of all q-atoms prescribing a. Both `d_q` and `D_q` are linear in these indicators. A Taylor coefficient at degree j uses at most j such factors (with repetitions) and at most j high digits. More explicitly, expand `(I−zD_q)⁻¹` geometrically, then the square root about 1 by the binomial series. A coefficient of positive order j of `w_q−1` uses `D_q^j` or `d_q D_q^{j−1}`; for the root sum over compositions of j, and in the product distribute j among ≤j primes. All matrix dimensions, entries of φ, numbers of residue choices and numbers of primes are ≤f. Thus `P₀²` is a sum of products of ≤`2T` indicators J times functions of ≤`2T` high digits, with sum of sup norms of those functions `≤f^{O((T+1)²)}` (also a pointwise bound on `P₀²`). In `F P₀²` expand each J as one minus avoidance. Products with F are now single avoidance indicators of at most `(2T+1) f²≤f³` atoms, since the original list has `<f²` atoms by (4). This avoids expanding a long union by inclusion-exclusion on its individual atoms.

Let Z be the column of high products from nonconstant local bases on at most k primes, including the constant. `sup|Z|²≤f^{2k+2}` by summing squared evaluations over supports. Apply (18) termwise to `F P₀²` and its products with any entry of Z or `ZZᵀ`. Even after the `2^{2T}` expansion, the error is at most `δ exp(−L²)`, since `L(T+k+1)²=o(L²)` and each remaining high function has log modulus `≤(2T+2k)L=o(R)`. The prime weight `F P₀²` has mass `(1+O(f^{−M/2}))δ` on the prime fibre, and after normalization its Z moments and Gram matrix differ entrywise by `≤f^{−M/2}` from those for normalized `P_*²` on F, by the preceding `L¹` bound and `𝔼_F P_*²≥1−f^{−B/2}`. In the latter law different supports are orthogonal conditionally on old digits and each block is a tensor product with least eigenvalue `≥.9^k`. Thus the normalized prime Gram G is `≥(.9^k/2) I` since the dimension is `≤f^{2k+2}`. If m denotes the normalized prime mean of Z, multiply by `1+ZᵀG⁻¹(e₀−m)`. This is uniformly `1+o(1)` and restores all required means exactly, retaining a Gram lower bound `.9^k/3` for large f. Mixing these fibre laws by §5 gives the theorem, including (3) by the opening payment with `a=c=1, d=(f+1)/4`.

**Uniform set.** Each prime has final mass at most `O((log X)/X) φ(Q′) δ^{-1} f^{O((T+1)²)}` using the worst retained fibre. Take `c₁` smaller so this is `≤X^{−1+ζ/4}` and there are `≤X^{ζ/4}` possible small tested digit vectors by the preload cost. Multiply the masses by `N=⌊X^{1−ζ/2}⌋`. In the box `[0,1]` per prime, keep the resulting weighted totals for every product of a small-vector indicator and an entry of Z. These constraints include the total N and span all asserted unconditional tests. An extreme point has at most `X^{ζ/4} f^{2k+2}` fractional entries, since otherwise those columns admit a dependence. Round those entries to zeros and ones preserving N. Dividing by N, the error against any test in this span bounded by one is at most `X^{ζ/4} f^{2k+2}/N≤X^{−1+ζ}`. Only primes of positive original mass are used.

## 8. A positive main term on the very trials that all miss

Here the high tests include `χ_q=(·/q)`. For each high q keep just the opening payments with `a,c≤q^{1/10}`, `(a,c)=1`, `4ac|q+1`. Their residues `−a/c` are distinct by the small determinant. All have `χ_q=−1`: at odd primes dividing ac use reciprocity and `q≡−1 mod 4ac`; if `2|ac` then `q≡7 mod 8`. With w(q) their number divided by `q−1`, the **independent Haar** mean on conditioning just on the observed high signs (not the expectation in the constructed law) is

    M_f(p)=∑_{√f<q<f} w(q)(1−χ_q(p)).

It vanishes at unit squares. We may impose `M_f(p)≥μ/2`, `μ=∑ w(q) ≍ L²`, throughout the support of the theorem, even though (3) forces every one of these trials to miss.

Indeed on a full dyad `(V,2V]` in the band, freeze both cutoffs at `V^{1/10}` for a lower bound and `(2V)^{1/10}` for an upper bound. Count primes in `−1 mod 4ac` by Bombieri–Vinogradov. The dyadic contribution is `≍log V`: the main term uses `∑_{a,c≤T,(a,c)=1}1/φ(4ac) ≍ log² T` by the coprime harmonic sum and `∑_{n≤T}1/φ(n)≪log T`. The total prime counting error weighted by `τ(m)` at `m≤4(2V)^{1/5}` is `o(V)` by Cauchy with BV at an arbitrarily high log saving and `∑ τ(m)² |error_m| ≪ V(log V)^{O(1)}` from the trivial progression bound. Divide by V and sum dyads, enlarging the partial dyads for the upper estimate. Also `max w(q) ≪ f^{−.4}` by counting pairs.

To impose the extra condition run §§5–7 first with the high order increased to `2j`, `j=100(k+1)` (choose all constants including C,b accordingly). On each prime fibre the `2j`-th moment of `M_f−μ` is the independent-sign moment: expand and use `χ_q²=1`. Pairing the indices gives at most `(2j)! (∑ w(q)²)^j`, hence the probability of `M_f<μ/2` is `≤f^{−.4j+o(1)}`. Delete this set, then correct the moments for the original k by the same Gram tilt as in §5, using `sup|Z|²≤f^{2k+2}` and the positive lower bound of §7 for its Gram as a principal block. The correction factor is `1+o(1)` uniformly. This precedes mixing and the optional uniform rounding. BV here counts **trial primes q** only, never giving a positive payment by an average over p.

## 9. Scope and remaining gap

* **F1.** Only the initial prefix uses squares to exclude hits; signs at the other small primes through R may all be negative, or their exact correlations fixed before choosing the laws. The payment's Jacobi obstruction at odd unit squares is not being ignored. No near-square restriction on prescribed p is supplied by the construction.
* **F2.** The opening payment uses 4, not a divisibility guarantee for 8. No implication at `8/131,8/241` or C-even zeros. **F3–4.** Prime selection, no extension to 105 or 4545. No universal ★, López or single-field claim at 409, 2521 or 3361.
* **What the obstruction leaves open.** The test is genuinely joint and may involve all the trial primes through R, but it does not retain exact residues one by one, moments of unbounded complexity at comparable primes, or the full arithmetic of the larger moduli. In particular tests at the *same* q multiply inside `V_q` only when their product belongs to it. Actual divisors of `p+R′` or `pR′+1` in a VEER test can read digits far beyond the restricted spaces. Neither a whole-shift miss nor failure of ES follows. The test consequence is exact, with no error to compare to a polylogarithmic main term. It covers the small and high bands but leaves the intermediate primes `R<q≤√f` unrestricted. A proof at fixed p still needs a source of positivity outside this information, for example exploiting precise residue coincidences rather than just their low-resolution correlations. No such input is proved here.
