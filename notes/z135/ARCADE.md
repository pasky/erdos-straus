# ARCADE — how much joint residue information can miss the first payment?

## §0

Result: On actual primes in common dyads one can retain exact independent moments of restricted residue tests of any fixed order through `c log p` (even with prescribed quadratic signs), yet miss **every** ET payment below period `exp((log p)^κ)`, `κ<1/4`; the local resolution cutoff is sharp in its secondary scale.

Label: PROVED relative to the seven-chart dictionary and harmonic estimates of [z78 WILD_ES §6](../z78/WILD_ES.md), [Elsholtz–Tao](../../sources/elsholtz-tao-1107.1010.pdf) (ET) Props 1.4, 1.6, 1.9 and Cor 7.4, the fibre-to-prime argument of [z111 STEER §§3–4](../z111/STEER.md) including its internal ordered-square, local lemma, clean-scale, zero-free, explicit-formula and log-free density inputs, Mertens, PNT, and Linnik for sharpness. No GRH. Internal only, no priority claim.

Scope: A one-sided test obstruction, not ES or a lower bound at any new prescribed prime. The exact law has nonnegative real weights; an unweighted version has small error. The primes are soluble. The period is the seven-chart period, **not** the size of the first denominator or of one VEER shift. There is also an all-period **profile** theorem, not realized at one integer.

Review: none.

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

**Theorem.**

* There is a probability law on profiles `(z_q)∈∏ ℤ_q^×` satisfying (2) and avoiding **every** one of the seven lists at **all periods**. It has `z≡1 mod 840` and unit squares through b.
* Fix `η>0`. There are unbounded primes `f≡3 mod 4` and dyads `(X,2X)`, independent of the tests and signs, with

      L=log f,      R=L^{4+η},      log X ≍_{A,η} R,

  on which the following holds for all choices at `b<q≤R`. Let the functions there use only residues mod `q^{h_q}`, `h_q=⌊A log R/log q⌋`. There is a probability law on actual primes `p∈(X,2X)` satisfying (2) for those primes q, with `z_q=p`. Every p in its support has the indicated signs, `p≡1 mod 840`, unit squares through b, and

      p≡−1 mod f,                     H_ES(p)=f.                       (3)

  Thus `f>exp((log p)^κ)` if `κ<1/(4+η)` and f is large. For any fixed `0<ζ<1`, by choosing the scales also depending on ζ, one can instead use the uniform law on a set of `≥X^{1−ζ}` distinct such primes with error `≤X^{−1+ζ}` in total variation on the tested digits compared with the exact law.

**Simultaneous narrow prescriptions.** In particular one may prescribe any one list of primes obeying the product restrictions in (2), and at *each* of them demand an arbitrary subset of relative mass `≥exp(C l(q))/q` in the indicated support, at the tested precision. There exists an actual prime satisfying all these demands and (3), with the prescribed signs even at the other primes through R. Indeed shrink each subset if necessary to a mass between that threshold and twice it (a single residue costs at most `2/(q−1)`). Test the two-cell partitions: (1) holds and the joint mass is positive by (2). At precision one this allows sets of only `exp(O_A(l(q)))` residues each, not the much larger local sets allowed by STEER at **every** successive prime. We do not allow arbitrary dependence on the previously realized residues here.

**Test consequence.** Let W be *any real linear combination* of the products in (2), allowing constants, negative weights and cancellations between moduli. If `W(p)>0` implies an ET hit of period `<f` on the indicated primes (even allowing the endpoint congruence in (3) as a hypothesis), then its independent mean is nonpositive. This is immediate by taking the exact expectation. It also applies to nonlinear combinations whose **expanded** functions belong to the span. No bound on coefficient sizes is needed. A pointwise sign fibre may be chosen to match the signs of some other fixed prime at all the indicated q away from that prime; this does not match that prime's actual residue vector. The conclusion is not that every prime with those signs misses.

For instance, on a sign coset modulo q one can take the real and imaginary parts of any `≪q exp(−C l(q))` multiplicative characters respecting (1): after removing duplicate restrictions up to scalar and closing under conjugation, the complex orthonormal characters have modulus one. On unconditioned units one can take arbitrary additive frequencies mod `q^{h_q}` (including negatives and zero) in number `d≤q exp(−C l(q))/2`. Distinct columns have inner product at most `1/(q−1)` in absolute value by the prime-power Ramanujan sum, so `K_q≤2d`. These examples need not be used together. The theorem permits arbitrary bounded-resolution partitions as well as Fourier spaces.

**Sharpness in the scale l(q).** One cannot replace C by every small positive absolute constant, even at rank two on **one** negative prime coordinate. Let P be the product of the first j odd primes. Linnik gives `q≡−1 mod 4P` prime with `log q≪j log(2j)`, so `2^j≥exp(c l(q))` for an absolute `c>0` and large j. For every `a|P` the distinct residues `−a mod q` give the opening payment with `c`-letter 1 and `d=(q+1)/(4a)`. All lie in the negative coset: `(s/q)=1` by reciprocity for every odd prime `s|P`. In that coset their union has mass `2^{j+1}/(q−1)=o(1)`. The span of 1 and its indicator has `K_q=(q−1)/2^{j+1}`. Its strictly positive independent mean cannot be retained on any avoider law when `q≤R<f`, or on all-period avoiding profiles. This compares **orders, not constants**; no assertion that the hits of interest always use one prime.

Compared with [BLIND §§1–3](../z111/BLIND.md), [STEER](../z111/STEER.md) and [z133 BYPASS §§4,6–8](../z133/BYPASS.md), the question is not whether one path can obey local choices of positive density. It is whether a common law on actual avoiding primes can preserve **all** the listed correlations exactly, even for cells of relative measure only `q^{−1+o(1)}`. We cannot simply force every such cell at every step. The proof below corrects rare failures **in aggregate**, then corrects again after imposing the cost of realizing primes.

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

    D^{ω(u₁)} τ(u₁)^{a−1}/φ(u₁) · exp(O(D 2^a log log(3V))).

At `s^v∥u₁`, after removing `D/φ(s^v)`, sum by the maximum excess j of the other exponents over v (zero if none). The result is at most `(v+1)^{a−1}∑_{j≥0}(j+1)^{a−1}/s^j`. At `s∤u₁` use `1+2D∑_{j≥1}(j+1)^{a−1}/s^j`. The Euler estimate of (5) gives the displayed cost. Finally `m₁` determines q; absorb constant powers of `τ(m₁)` into (6) for large a. This proves (8).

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

For actual primes use the finite ET list of periods `<f` and draw the path of §§2–3 through `Y=L^K` with K a sufficiently large fixed constant. Specify the required spaces and signs through R, constants with no sign request thereafter. Use the same `β=1+1/log L` and projection envelopes as [STEER §3](../z111/STEER.md). For an atom E with modulus m put `u=m_Y` (full Y-smooth part),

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

## 5. Realization on primes and the final correction

Take `0<σ<η`, `ρ=(3/4) log β`. For any fixed `J′>0` and K sufficiently large in terms of `J′,η`, except on path probability `≤L^{−J′}` one has

    S_* ≤ L^{3+σ},     ∑_{E:q|m_E} Z_E ≤ ρ  for every q>Y.             (15)

Use (12) with `aσ>J′+2` for the first assertion. For the other use [STEER §3 (5)](../z111/STEER.md): the expected sum of squared late loads is `≪_K L^{C₁}/Y`, with `C₁` independent of K. That calculation only needs (9) in place of its (3); replacing its constant local distortion by D changes only constant divisor powers and log-log factors. Take `K>C₁+J′+10`, also `K>4+η`.

**Interface with STEER.** For every retained path we can preload `h_q` digits through R (at 2 at least three) at log cost `O_A(R)` by `π(R)≪R/log R`. Under independent unit digits conditioned on this preload, whenever the total live `β^{number of free primes} × probability` load at a prime through Y exceeds ρ, fix one further digit there along the path. On every such projection `Z_E` bounds that weight by taking the summand at the current depth clipped at the tested depth. No deterministic event can hold because the path avoids all atoms supported through Y. By (15) no larger prime needs to be touched. Every appended `log q` costs at most `ρ^{−1} log q` times the sum of the incident envelopes, each charged at most `v_q(m_E)` times at q. Thus on the resulting fibre, with fixed modulus Q,

    log Q ≪_A R + S_*/ρ ≪_A R,     total live weight S ≤ S_*.

Now apply the **fibre argument**, not only the headline theorem, of [STEER §4](../z111/STEER.md). All atom periods are `<f`, every prime load is ≤ρ, and `8|Q`. Its ordered-square minorant of avoidance on that fibre has mean `μ≥.99 exp(−4S/3)`, first absolute moment `≤1.03μ` and cell log level `O(L(L+S))=o(R)`. Append `p≡−1 mod f`, `p≡1 mod r₀` at a prime `exp R<r₀<2 exp R` as there. The combined fixed modulus `Q′=Q f r₀` and the conductor bound have logs `O_A(R)`, uniformly. On the unbounded clean scales U of STEER §4 (reset U), take `X=U^{A₀}` for its fixed large `A₀`, and f by fixed-progression PNT with `R∼c₁ log U`, `c₁>0` sufficiently small. The conductor bound is ≤U. The smoothed prime-log sum of the extended minorant on `(X,2X)` is `≫X μ/φ(Q′)` by that argument, uniformly for **each** retained path. Since the minorant is ≤1 and nonpositive on failures of avoidance or of the fibre conditions, this gives at least `≫X μ/(φ(Q′) log X)` distinct primes on each such choice. They satisfy (3) by the opening payment at `a=c=1, d=(f+1)/4` and by avoidance of every smaller chart. No assertion about all dyads is used.

**Restore (2).** Before deleting paths, let B denote `B_R` above. By (11) its Gram matrix is `≥(1/2) R^{−(A+1)}I` and `sup|B|≤R^{A+1}`. Take `J′>10(4+η)(A+2)`. With `G=𝔼[1_retained BBᵀ]` and `w=𝔼[1_deleted B]`, we still have `G≥(1/4)R^{−(A+1)}I` and `|w|≤L^{−J′}R^{A+1}`. Replace the path measure by the density

    1_retained (1+Bᵀ G⁻¹ w).

The parenthesis is uniformly `1+o(1)`. All first moments of B, including the constant, are restored exactly. Group by the finitely many tested digit vectors and realize each positive-mass vector by one of its primes above. This proves the exact statement. For the uniform version choose `c₁` smaller so that every vector has at least `X^{1−ζ/4}` available primes and there are at most `X^{ζ/4}` possible vectors, by the preload cost. Allocate `⌊X^{1−ζ/2}⌋` primes in proportion to the exact masses, rounding each allocation to an adjacent integer with the same total. Different vectors have disjoint pools. Total variation costs at most `X^{ζ/4}/⌊X^{1−ζ/2}⌋`, as required.

## 6. Scope and remaining gap

* **F1.** Only the initial prefix uses squares to exclude hits; later signs may all be negative, or their exact correlations fixed before choosing the laws. The payment's Jacobi obstruction at odd unit squares is not being ignored. No near-square restriction on prescribed p is supplied by the construction.
* **F2.** The opening payment uses 4, not a divisibility guarantee for 8. No implication at `8/131,8/241` or C-even zeros. **F3–4.** Prime selection, no extension to 105 or 4545. No universal ★, López or single-field claim at 409, 2521 or 3361.
* **What the obstruction leaves open.** The test is genuinely joint and may involve all the trial primes through R, but it does not retain exact residues one by one, moments of unbounded complexity at comparable primes, or the full arithmetic of the larger moduli. In particular tests at the *same* q multiply inside `V_q` only when their product belongs to it. Actual divisors of `p+R′` or `pR′+1` in a VEER test can read digits far beyond the restricted spaces. Neither a whole-shift miss nor failure of ES follows. The signed test consequence is exact, with no error to compare to a polylogarithmic main term; a proof at fixed p still needs a source of positivity outside this information, for example exploiting precise residue coincidences rather than just their low-resolution correlations. No such input is proved here.
