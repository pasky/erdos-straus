# LEVEL — a large compulsory prime on the Type I side

## §0

Result: At each sufficiently large hard prime, for `K=p^a`, `.4≤a≤.5`, one can select `K p^{-o(1)}` direct levels `k∈(K,2K]` with an actual prime `r|x=(p+k)/4`, `r>k p^δ`, dividing the coefficient of **every** Type I lift and of **no** Type II lift, both types present. All integral exits at this x are exactly two classes on the **same residual support** `Div((x/r)²)` (§1). Even `x/r<k p^{-δ}` is possible with `k<√p`. The classes themselves are not forced.

Result (§5): For `a=.5−δ` almost all the **selected levels at that p** have neither class hit. In fact no new direct level retaining r, hence none retaining any of the old I coefficients, has debt `≤p^δ` in either type. Even the growing signed boxes and additional rational multipliers in §5 cannot pay.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the GRH prime-character estimate, Mertens, the classical semilinear sieve with signed Rosser remainder specified in §3, Vaaler, Vaughan's identity, van der Corput differencing and second-derivative test, reciprocity, CRT and Hensel. §5's deletion uses only elementary counting and the divisor bound. No GLN result is assumed.

Result (§6): On a fresh supply retaining §§1,5, at the same k the primes of s generate **exactly** the quadratic kernel at q, and actual squarefree divisors of s hit both classes (3) after projection to **every quotient of that kernel of order ≤exp((log p)^.1)** separately. This includes the whole simultaneous small-prime part specified there. Label: CONDITIONAL on the preceding inputs and additionally Dedekind ERH and the uniform primitive Hecke estimate of [z132 KIT](../z132/KIT.md) §7.2 as stated there (external verification of Dedekind ERH reported in [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1, unrefereed; deductions not formalized), abelian class field theory, Kummer theory, conductor-discriminant and elementary character orthogonality, probability, Brun–Titchmarsh and divisor estimates.

Result: §7 localizes the cancellation on the **full divisor support** (3) to high-order characters in that finite group (same inputs as §6).

Scope: A one-prime orientation and reduction, **not** a payment, debt-one result, proof of ES or lower bound for either type's count of integral solutions. The forced side is I, not both sides as in [z132 SEAM](../z132/SEAM.md) at the smaller `√k` threshold. No assertion that the unrestricted minimum at k is Type I. No effective onset or priority claim. The exponents are numerically vacuous.

Review: none.

Triage: BARRIER-SCOPED (retaining the large compulsory prime).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The marker q requires `(p/q)=−1`; impossible also at unit odd squares.|
|F2 numerator eight|`p≡4x mod k` with 4 a square is used in the complementary sign and roots. No doubled divisibility at 131 or 241.|
|F3 composites|Primality enters sign independence and unit conditions; no implication at 4545.|
|F4 restricted|Neither class is claimed hit, here or on restricted lines at 409,2521,3361.|

The new step is a signed sieve level **beyond the interval length**, not a change of the Selberg exponent: use a free quadratic character to forbid *small* paying letters on one side, with parity forcing a large one, then rank at the remaining rows. All counts below, also near squares, hold p fixed. The remaining large-factor problem of FRONTIER §4.17 is localized, not solved.

## 1. Interface before counting

Take `p≡1 (8)` prime, in particular any Mordell-class prime. Write `δ=10^{-12}`, `K=p^a` with `.4≤a≤.5`, `Z=K p^{4δ}`. Use [z132 ISLAND](../z132/ISLAND.md) (1): at `0<k<p`, `k≡3 (4)`, `x=(p+k)/4`, a lift is

    T=1 (I) or p (II),     G|x,      k|T+4G u²,     u>0,
    d=(u,x/G),   h=u/d,    credit Gd,   v=x/(Gd).

Its debt is h. Set `α=p/T`, `j=(v+α d h²)/k` integral by multiplying the lift congruence by v. The resulting identity is

    4/p = 1/x + 1/(pGdj) + h²/(T G v j).                           (1)

In particular `h=1` pays. No incoming level or retained second slot is assumed.

**Theorem.** For sufficiently large p there are `K p^{-o(1)}` distinct such k in `(K,2K]` with one common prime `q|k`, `q≡3 (4)`, `(p/q)=−1`, and

    x=r s,     r prime,    r≥Z,    (r/q)=−1,
    (l/q)=+1 for every prime l|s.                                  (2)

In particular `r∤s`. At each k there is a lift of each type. Every I coefficient G contains r, hence every I credit exceeds `k p^δ`; every II coefficient divides s, though its credit need not. These statements hold for **all** lifts, so also for whichever lifts attain the unrestricted minimum over both types. The minimum in either type separately is `<k/2` by taking a least root up to sign. Different k have different r, since r exceeds the length of the interval for x. At `a=.5−δ` we have `k<√p` but `r>p^{.5+2δ}`, `s<k p^{-δ}`.

**Exact switch and payment test.** At any level with (2) and the q conditions, `4x≡p mod k` and `(x,k)=1`. At q, I requires `(G/q)=−1` and II requires `(G/q)=+1`; this gives the asserted sides. A II lift with coefficient g gives an I root at coefficient `x/g`, by `u′≡(2u)^{-1} mod k`, and conversely. This inversion acts on roots, not debts. In particular switching out of II **always** puts r in the I credit; the switch need not retain the old credit, let alone the old second denominator. At (2) the complete list of payment tests at x is

    I:   z≡−s/p mod k,      II:  z≡−p/4 mod k,        z|s², z>0.    (3)

Indeed every completion gives a debt-one lift: write the two remaining denominators as `D A,D B` with `(A,B)=1`. Then `kDAB=px(A+B)` implies `AB|px` and `k|A+B`. If p occurs in AB, orient `A=pu,B=v`; otherwise `A=u,B=v`. In either case `G=x/(uv)` is integral and `k|v+αu`, giving the lift. In I write `G=r g`; then `u|s/g` and `k|s+p g u²`. In II write `G=g|s`; if `r|u`, swap u and v, so now `u|s/g`, `k|p+4g u²`. Conversely any `z|s²` has `z=g u²` with `gu|s` (take squarefree g); the respective congruences give these lifts with `G=r g` or g. Equation (1) decodes them. Thus even when r is larger than k, one may remove it entirely from the candidate divisor set. Both targets have positive character at q. That bit does **not** place them in the divisor set modulo k.

Small arithmetic checks (substitution only, not the asymptotic construction): with `(p,k=q,r,s)` equal to `(409,19,107,1)`, `(2521,11,211,3)` or `(3361,11,281,3)`, all have the sign and factor pattern in (2), and **neither** class in (3) occurs. Here k itself is prime so each type has a root. At `(2521,23,53,12)`, both classes do occur, respectively `z=9,8`. These test whole integral exits with that x, not the existence of solutions at other x.

## 2. A reciprocal-phase lemma

Here p still denotes the given prime. Write `L=log p`, `w=log L`. Consider a semilinear Rosser weight on squarefree d composed of primes from a set `𝒫` in `[W,Z)`, `W=exp(w³)`, defined by restricting `μ(d)` to

    d=l₁⋯l_j≤D,   l₁>⋯>l_j,   l₁⋯l_{i−1} l_i²≤D  (i even),
    D=Z^{1+6δ}<K p^{8δ}.                                           (4)

Include `d=1`. For the prime tests defining `𝒫` allow an interval and residue classes modulo `q≤2L^{10}`. Let `M≤exp(w⁶)` and assume `(d,M)=1` throughout the support. For any residue b modulo M and `I=((p+K)/4,(p+2K)/4]`, the weight λ satisfies

    ∑_d λ_d ( #{x∈I : x≡b mod M, d|x} − |I|/(M d) ) ≪ K p^{-δ/2}.  (5)

Here `|I|` denotes real length. This is a **signed** assertion, not a distribution estimate with absolute remainders for all d. It addresses one congruence in x, not the residual class in (3).

**Exponential sums.** For `K p^{-δ}<N≤D` use any interval of d in `[N,2N]` intersected with this range, and for either endpoint R of I put `F(d)=h R/(M d)` with `1≤|h|≤p^{50δ}`. In each residue class mod M we have

    |∑ λ_d e(F(d))| ≪ N p^{-10^{-7}},                              (6)

where `e(t)=exp(2πit)`; the same bound holds unweighted. We detail the uniformity, since this is where one needs more than absolute rounding at the length K.

First, a free sum over an interval in `[A,2A]`, `p^{.11}≤A≤p^{.52}`, in any one progression of modulus `p^{o(1)}` used below, has cancellation `≪ A p^{-10^{-6}}` for phase `C/t` if `p^{.20}≤|C|/A≤p^{.64}`. In progression indices the scale B is A divided by the modulus; the derivatives of positive order i have constant signs and sizes comparable to `(|C|/A)B^{-i}`. Write `|C|/A=B^ν`. For p sufficiently large `.37<ν<6`. Take `j=max(2,round(ν+1))≤7`. Difference `j−2` times with positive shifts `≤B^{.01}`; the second derivative of each resulting phase has size between `B^{-1.7}` and `B^{-.4}`, with comparable upper and lower bounds for the given shifts, by integration of the j-th derivative. The second derivative test therefore gives `O(B^{1−.14})`. Taking square roots back (adding `O(B^{-.01})` inside each normalized square by van der Corput's inequality) proves the stated saving, uniformly for subintervals by zero extension in the differencing. This also handles (6) unweighted.

On dyadic products `m n≍N`, if both scales exceed `p^{.03}`, arbitrary separated weights bounded by `p^{o(1)}` admit a sum `≪N p^{-3·10^{-7}}`. Split any fixed progression restrictions into residue pairs (moduli at most `exp(O(w⁶))`); integer interval restrictions on mn can thus far be left in place. Apply Cauchy in the longer variable, of scale A at least `p^{.18}`. The diagonal costs proportion `O(p^{-.03+o(1)})` in the normalized square. The shorter variable has scale `B′≤p^{.26}`. On any unequal pair in it the long-variable phase is a reciprocal with amplitude comparable to `|h|R/(MN)` times the spacing divided by `B′`; it is in `[p^{.20},p^{.64}]` since `p^{.48}≤|h|R/(MN)≤p^{.63}`. Apply the free bound on the intersection interval for the long variable. This proves the bilinear assertion, with room for logarithmic losses.

To obtain separation for (4), first take `l₁>p^{.25}`. For each fixed remaining product, its factorization is unique; all restrictions on `l₁` are intervals and classes modulo `Mq`. The sum over that prime in its dyad of scale P is `≪P p^{-2·10^{-7}}`. Indeed apply partial summation to Λ, dropping prime powers of exponent ≥2 at a cost `O(P^{1/2} L²)`. In Vaughan's identity with both cutoffs `p^{.04}` the short convolutions have product `≤p^{.08}` and a free variable of length `≥p^{.16}` with weight 1 or log. Use the free estimate (and partial summation), summing the other coefficients with reciprocal weights; all coefficients are `p^{o(1)}` by the divisor bound. The remaining bilinear terms have both variables above `p^{.04}`; the bilinear bound applies with the initial fixed remaining product absorbed in the phase constant (the amplitude before differencing is still `≍|h|R/(MN)`). Progressions split into residue pairs there too. Sum over the `O(N/P)` remaining products and dyads.

Otherwise split at the first prefix of product `≥p^{.05}`. The prefix m lies below or at `p^{.30}` and the remaining product n exceeds `p^{.08}`. Smoothness is unnecessary: for each prefix length, factors of m and n are uniquely sorted internally. The first-crossing test and prefix inequalities are internal to m. Ordering across the cut is one comparison between its smallest prime and the largest of n. All the remaining even tests are one comparison `m≤B(n)`, taking the smallest of the integer upper bounds from the tests involving the suffix and the fixed prefix length (use `⌊D⌋` if no other bound). The two comparisons each separate with Fourier mass `O(L)`: on a cyclic group of order `>4p²` and `≤5p²`, use the indicator of the appropriate interval of differences of the two integer quantities in `[0,p²]`, by the geometric-sum bound. The phases at the two arguments separate. The Möbius sign separates on the ordered products. Applying the bilinear bound on dyads for each of `O(L)` possible prefix lengths proves (6).

**Rounding.** For `d≤K p^{-δ}` use the error at most one. For each larger d write `x=d y` and `y≡b/d mod M`. The two rounding functions have arguments `R/(M d)−b_d/M`, `b_d≡b/d mod M`. Use the Vaaler polynomial for the centered fractional part through `⌊p^{50δ}⌋`, separating residue classes modulo M so `b_d` is fixed. Its coefficients cost `O(L)` in absolute sum, and its pointwise error is majorized by a nonnegative Fejér polynomial of mean `O(p^{-50δ})` and absolute coefficient sum `O(1)`; the bound includes integers with the one-sided endpoint convention. For this error **drop** `|λ_d|≤1` by positivity and use the unweighted version of (6); for the main polynomial retain λ and use (6). The constant shifts from the two floors cancel. The error on the dyad is `≪M N (p^{-50δ}+L p^{-10^{-7}})`. Summing the dyads gives (5), since `M=p^{o(1)}`. ∎

## 3. Sifting x with q free, then supplying both types

Use `L,w,W` as above. Take one prime `L^{10}<q≤2L^{10}`, `q≡3 (4)`, `(p/q)=−1`. Choose `m=⌈100 w⌉` distinct odd primes t on `(L^{20},2L^{20}]` with `(t/q)=+1` for each and `(t/p)=−1` for at least one, and put B equal to their product. These selections follow by projecting sign characters using the standard Dirichlet GRH error `O(√Y log²(DY))` for a nonprincipal character of modulus D in a Λ-weighted sum through Y, removing prime powers. Nonempty products are nonprincipal by the distinct ramified prime factors (the sign at −1 for q uses modulus 4, and p is 1 mod 4). Thus `B=exp(O(w²))<W` eventually.

Require `x∈I` and `x≡0 mod B`, `k=4x−p≡0 mod q`, one class mod `Bq`. Write `k=q n`. Presieve for `n` free of primes `<W` and x free of prime divisors `l<W` with `(l/q)=−1`. At q this removes one lift to `q²` through the n test; at t dividing B no condition remains since `t∤k`; at 2 only the x test can intervene. At other primes `<W` at most two classes fail, distinct when both occur. Thus the product of surviving fractions is `≫(log W)^{-2}` by Mertens.

For the remaining x test use (4) with `𝒫={W≤l<Z : (l/q)=−1, l prime}`. We invoke the classical semilinear sieve main-coefficient bound (Friedlander–Iwaniec, *Opera de Cribro*, Thm 11.13, β=1; statements as used in [z83 G11_OMEGA2](../z83/G11_OMEGA2.md) §7 and Teräväinen arXiv:1611.08585v2 Thm 1.5 definitions and (6.4); primary source not rechecked). Precisely, the lower polynomial `∑_{d|x} λ_d` in (4) minorizes the sifted indicator and

    ∑ λ_d/d ≥ (f_{1/2}(1+6δ)+o(1)) ∏_{l∈𝒫}(1−1/l) ≫ L^{-1},
    f_{1/2}(s)=2√(exp(γ)/(πs)) asinh √(s−1),   1<s<2.

For uniformity the sieve product on `[U,V)`, `2≤U<V≤Z`, has inverse at most `(log V/log U)^{1/2}(1+C/log U)` with absolute C: from W onward this follows by partial summation from the same GRH estimate for `(·/q)` and Mertens (the prime-character error is `O(√Y log²(qY))` at every `Y≥W`); below W there are no such primes. The last lower bound displayed uses just the full Mertens product and fixed positive f.

For clarity, let `U₀,L₀` be the upper and lower Bonferroni polynomials for the presieve through orders `2⌈w²⌉` and `2⌈w²⌉−1`. A lower polynomial for the combined count is

    U₀ ∑_{d|x} λ_d − (U₀−L₀).

This follows from the pointwise upper and lower inequalities and the large-prime sifted indicator being between zero and one. For each expanded presieve term we have a progression modulo `M≤exp(w⁶)` (including `Bq`), by CRT, prime to every d under test. The number of terms after splitting classes is `exp(O(w⁵))`, so (5) absorbs all their errors, as does unit rounding on the subtraction. The main terms separate as in the independent CRT model relative to `Bq`; the presieve upper-lower gap has model mean `≤(O(log log W))^{2⌈w²⌉}/(2⌈w²⌉)! =o(L^{-10})`. We obtain `≫K/(Bq L²)` distinct k satisfying these tests. Since `(x/q)=(p/q)=−1`, some inert r must occur. Three occurrences are impossible by `Z³>p`; odd multiplicity therefore gives exactly one, proving (2).

**Rank deletion.** At primes of n the sign columns of `t|B` span the full binary space for all but `o(K/(BqL²))` of these levels. Indeed by reciprocity `(t/n)=(t/k)=(p/t)=(t/p)` since `k≡3 (4)`, `k≡−p mod t` and `(t/q)=1`. A failure gives a squarefree divisor `f>1` of n with `(t/f)=1` for all those t; `f<n` by the negative column. Thus `W≤j=min(f,n/f)≤√(2K/q)` and the signs `(t/j)` are either all + or the fixed list `(t/p)`. For fixed j modulo 4 this restricts j to at most `2φ(B)/2^m` classes mod B. On each dyad `j≍J≥W/2` this leaves `O(J/2^m)` integers as `B<W/2`. Each permits `O(K/(q B J))` levels by `qj|k` and `k≡−p mod 4B`, since `j` is coprime to `Bq` and `√K≫Bq`. Summing gives `O(KL/(Bq 2^m))`, as claimed. This is the sign-rank deletion of SEAM §4 adapted to one marker.

Now in II choose a divisor g of B making `−pg` a square at all prime divisors of n by the span. It is a nonzero square at q as well. In I use `G=r g′` with `g′|B` similarly chosen for `−r g′`. The q row again holds. CRT and Hensel give a root in each type, completing the proof of §1. ∎

## 4. Spectral comparison and scope

[POINTWISE_SPECTRAL](../../POINTWISE_SPECTRAL.md) §§3–5 gives width of order `1/p` already in its first tube. Increasing the width by a factor H averages over offsets of order H in the *input*, not the free character. In [TTL](../../EXCEPTIONAL_TYPEI_LOGLOG.md) §§5–6 the even characters modulo a sieve modulus Q are combined at level `4dQ²`; even deleting the exceptional spectrum leaves the separated-packet and box costs, e.g. the factor `Q (#Λ)^{1/2} (A√d)^{1/2}` in its displayed bound. The variable there called `cB−A` ranges through integers; the congruence in TTL is not a prescription of its exact value. [HN](../../paper/es-typei-heegner-note.tex) §§6,9 and [z132 GLN](../z132/GLN.md) §§1–3 do not give a one-point extraction here. Instead §2 averages over auxiliary divisors before choosing the free level k, not over p. It treats an ordinary interval discrepancy at a fixed p with phases `R/d`, not a modular hyperbola restricted by the height of a second coordinate. The thick target (2) retains many candidates but counts **no** solutions by itself. After the character split, a new bound placing an actual divisor in either class (3) at one of these k would still be needed. No such bound follows here from uniform temperedness.

## 5. The forced side can block the last move

Take `a=.5−δ` in §§1–3. The following holds after deleting `o(K/(Bq L²))` of the selected k at each p. Write `E=⌊L^{δ/20}⌋`. For **every** integer `p/4<x′≤p^{1+δ/4}` with `r|x′`, put `k′=4x′−p`. Then there is no congruence

    ∏_{l|p x′} l^{j_l} ≡ −A/C mod k′,
    |j_l|≤ E v_l(p x′),    A,C positive integers, AC≤p^δ, (C,k′)=1,      (7)

where l runs over primes. Also, at every direct `x′` divisible by r, **every** lift in either type has debt `>p^δ`. In particular none of these `x′`, even the slightly larger ones of (7), can occur in an integral solution. This is not a claim about still larger denominators containing r. No product of letters from different x's is tested.

**Proof.** Write `x′=r s′`. As `r≥p^{.5+3δ}`,

    s′≤p^{.5−11δ/4},    (r,s′)=1,   p∤x′,   (k′,px′)=1.

Replace r by `p/(4s′)` modulo k′ in (7). For fixed `s′,A,C` and all the digits this requires k′ to divide the numerator of a **strictly positive** rational (add `A/C` to the product after substitution) of numerator at most `p^{O(E)}`. Now k′ determines x′ and hence r; that prime determined the original k. The number of digits lists is `≤p^{δ/20+o(1)}` since it is at most `(2E+1)^{ω(s′)+2} τ(s′)`, and `ω(s′)≤(1+o(1))L/log L` by the factorial bound. There are `O(p^δ L)` choices of A,C.

An integer `N≤p^{O(E)}` has at most `p^{δ/5+o(1)}` divisors up to `4p^{1+δ/4}`: use Rankin at `σ=δ/8`, giving

    (4p^{1+δ/4})^σ ∏_{l|N}(1−l^{-σ})^{-1}.

The log of the product is `O_σ(1+ω(N)^{1−σ})=o(L)` by summing even over the first `O(E L)` integers starting at two. Thus the total deletions for (7) are at most `p^{.5−3δ/2+o(1)}`, negligible as claimed. This extends the omitted-digit argument of [z108 POWER](../z108/POWER.md) §7 to a forced **individual** prime and to all realignments retaining it in the stated range. The use of large but arbitrary k′ divisors here does not require the roughness used for the selected k.

Apply (7) also in the separate range `A=h², C=1, 1≤h≤p^δ` (same number of choices up to logs and same height, hence same deletion estimate). Any lift there with debt h would give `v/(α d)≡−h² mod k′` by (1) with x′ in place of x, within the signed box even at `E=1`. For an integral completion, the §1 two-unit split uses only `p∤x′` and `(k′,px′)=1`, so gives (7) at `A=C=1`. This proves both exclusions. ∎

Thus on these k the switch from II to I can always be made locally but **every possible I credit contains the same factor blocking cheap terminal retention**. The conclusion persists if a sequence of steps keeps r in the credit throughout. It says nothing against releasing r before the last move, or about I lifts at arbitrary other levels.

## 6. The same obstruction with full generation and small quotient hits

Here the large-modulus switch survives very strong character tests. We rerun §§1–3 at `a=.5−δ` with more planted primes, not on all the k of the first construction. This section uses the extra §0 inputs.

**Theorem.** Retain `K p^{-o(1)}` distinct k, all the conclusions of §§1,5, and put

    H=ker[(·/q):(ℤ/k)^×→{±1}],       J=exp(L^.1).

The primes of s generate **all of H**, so the primes of x generate `(ℤ/k)^×`. There is a squarefree divisor B of s such that in every quotient of H of order `≤J`, a uniformly chosen divisor of B has relative error `o(1)` from uniform, simultaneously for every quotient and class. In particular either target in (3) can be met by an actual divisor z of B in any such quotient. This includes projection onto the product of **all** primary components of H at primes `≤exp(L^.04)`. The divisor may depend on the target and quotient. Thus every small quotient test can succeed while the full class fails even at the realignment and debt budgets in §5.

### 6.1. A longer list, and keeping a second prime factor of n

Keep q of §3. Choose `m=⌈L^.15⌉` distinct primes t in `(L^{100},2L^{100}]`, each with `(t/q)=1`, and let B be their product. Require:

* At least `m/3` have `(t/p)=−1`.
* For every nontrivial character ψ of the **squares** at q, `|∑_{t|B} ψ(t)|≤m/2` (throughout §6, sums over t are over primes).
* Among primes `W≤z≤p`, `W=exp(L^.2)`, those for which all t lie in some subgroup of prime index `l>J` of `(ℤ/z)^×` satisfy `∑ 1/z≤ L^{-10}`.

Indeed draw the t independently from the indicated pool. For the first two conditions the sign and each nontrivial ψ have mean `O(L^{-40})` by Dirichlet GRH in the form of §3 (extend ψ to units, neither extension trivial; the p-twist retains ramification). The probability of failure is `O(q exp(−c m))` by ordinary bounded-variable concentration on real and imaginary parts. For each fixed z and l, membership in the unique subgroup of index l, when it exists, has probability at most `1/l+O(L^{-40})` by averaging the powers of a character of order l. Nontrivial powers remain nonprincipal even when twisted at q. The expected exceptional reciprocal mass is therefore `O(L² (L^{-39})^m)`, allowing `O(L)` prime indices per z. Markov and the negligible probability of repetitions give a list satisfying all three conditions.

Use the §3 sieve with these new m, B, W. In (5) now allow `M≤exp(L^.3)`; §2 is unchanged as all progression costs and lengths affected by them change by factors `p^{o(1)}`. The presieve of §3 through the same orders in w costs `exp(O(w² L^.2))` terms, with moduli in that range. Its upper-lower gap is still `o(L^{-10})` since `log log W=O(w)`. The small-prime product is `≫(log W)^{-2}=L^{-.4}`; the large-prime product is `≫(log W/log Z)^{1/2}≫L^{-.4}` by the GRH product estimate in §3. Thus there are `≫N/(B L^{.8})` levels with (2), where `N=K/q`. On them `k=q n`, `N<n≤2N`, `n≡−p/q mod B` (modular division), a unit class, and all primes of n are at least W. We may assume n is composite, squarefree, and `ω(n)≤100w`:

* Primes in that class cost `O(N/(B L))` by Brun–Titchmarsh since `φ(B)∼B`; repeated prime factors cost `O(N/W)` even forgetting B.
* On that progression `∑ 2^{ω(n)}≤∑ τ(n)≪NL/B`, by counting divisors up to `√(2N)` and using that they are units mod B. Thus excessive factor counts cost `o(N/(B L²))`.

In particular every `z|n` prime has `W≤z≤2N/W`. All subsequent exclusions can count the **ambient** n in that one class, without any further x test; the upper bounds use this same `N/B` scale.

### 6.2. Low orders, including mixed supports

Write `H=QR_q×∏_{z|n}(ℤ/z)^×` by CRT, with `QR_q` the squares. We show, after `o(N/(B L²))` deletions, that every nontrivial character χ of H of order `≤J` satisfies

    ∑_{t|B} (1−Re χ(t)) > m/100.                                   (8)

Suppose first every z-component has order ≤2. If the q-component is nontrivial, its square is too (`q≡3 mod 4`), so the second list condition applied to χ² proves (8) by `1−Re u²≤4(1−Re u)` for `|u|=1`. Otherwise `χ(t)=(t/f)` for some `f>1` dividing n. At `f=n` use the first list condition and the reciprocity formula of §3. When `f<n` use the rank deletion in §3 with `j=min(f,n/f)`: if (8) fails then the sign list at j can differ from one of the two indicated lists in at most `m/200` places. The extra binomial sum `∑_{i≤m/200} binom(m,i)≤exp(.1m)` is negligible against `2^m`, proving the deletion bound.

Now fix an active prime z of n where the local order d is **greater than 2**, `d≤J`. For counting fix `e=n/z`, the character ψ on the `q e` part of H, and a z-dyad `(U,2U]` starting at scales `≥W/2`. As z varies it is in one unit class `c≡−p/(qe) mod B`. Let `𝒯` be the list of t not dividing d, omitting at most `O(L^.1)=o(m)` primes. For a character θ of order d modulo z, use the nonnegative weight

    F(θ)=∏_{t∈𝒯} (2+Re(ψ(t)θ(t)))/3.

Failure of (8) for `χ=ψθ` implies `F≥exp(−m/100)` since `log(1−u/3)≥−u` on `[0,2]`. Its Fourier expansion uses only `θ(A)`, `A=∏_{t∈𝒯}t^{a_t}`, `a_t∈{−1,0,1}`, with absolute coefficient sum one and constant term `(2/3)^{|𝒯|}`.

**Local estimate.** For any nonconstant term and any Dirichlet character ξ modulo B,

    |∑_{U<z≤2U, z prime} ξ(z) ∑_{ord θ=d mod z} θ(A)|
           ≪ √U d⁶ L^C                                             (9)

for some absolute C. We detail the change from [KIT](../z132/KIT.md) §7.2: here **the twisting modulus contains the sampled letters**. Over `F₀=ℚ(ζ_d)` the radical `A^{1/d}` generates a cyclic extension of degree d, since at a letter with nonzero exponent the valuation is `±1` and that prime is unramified in `F₀`. Its Kummer character has order d. It cannot be canceled by `ξ∘Norm`: that character is invariant under complex conjugation of the field, whereas conjugation sends the Kummer character to its inverse (A is positive rational and one may use the positive real root). Equivalently this radical extension over ℚ is nonabelian since `d>2`, and a character cut out by a Dirichlet norm-lift would give an abelian subextension of a cyclotomic field. This is the reason for handling the quadratic case separately.

For clarity the input on a primitive nonprincipal Hecke character of conductor 𝔣 over `F₀` is the §0 uniform explicit formula used in KIT §7.2: the ideal von Mangoldt sum against the character on any partial dyad through `2U` costs

    ≪ √U (log(|disc F₀| Norm 𝔣) + [F₀:ℚ] log(2U))².

The norm-lift conductor divides `B𝒪_{F₀}`; `log|disc F₀|≤d log d`. Reducing exponents modulo d gives a positive integral radicand with log at most `d log B`, so the relative discriminant, hence by conductor-discriminant the Kummer conductor, has log norm `O(d³(log B+log d))` by the binomial polynomial discriminant. The omitted rational primes dividing `dB` are below U. Higher powers and degree ≥2 cost `O(d√U log²(2U))` by direct counting. A degree-one prime in the dyad lies over a split prime `z≡1 mod d`; its conjugates identify the d-th roots of unity modulo z in all possible ways, giving exactly the sum of the θ of order d, as in KIT. Partial summation gives (9).

**Counting.** Sum F over z in the progression and over θ, dropping other tests, including any coprimality with e, **before** expansion; ψ here just supplies fixed phases at the t. The constant term costs at most `(2/3)^{|𝒯|} O(d U/B)` by counting integers in the class. For nonconstant terms project by ξ and use (9) with total Fourier mass at most one. Hence the number of failing choices at fixed `e,ψ,U,d` is

    ≪ exp(m/100) ((2/3)^{|𝒯|} d U/B + √U d⁶ L^C) ≪ (U/B) exp(−m/4),

since `U≥W/2`, `log B=O(m w)`, `log d≤L^.1`. For fixed e the number of choices of ψ is `≤q (2J²)^{100w}` by cyclicity and the component order ceiling. There are `O(N/U)` possible e. Sum over `O(L)` dyads and `≤J` orders; all these extra log costs are `o(m)`. This proves (8), allowing the character and the active prime to depend on n.

### 6.3. Generation and actual coverage

If the t did not generate H, some nontrivial prime-order character would kill them. By (8) its order l must exceed J, hence q. Off `o(N/(B L²))` exceptions no such l divides `z₁−1,z₂−1` at two distinct primes of n. Indeed for `l>B L^{20}` drop the class of n and count multiples of `z₁z₂`: the reciprocal sum of integers `1<z≤2N` congruent to 1 mod l is `O(L/l)`, giving cost `O(N L²∑_{l>BL^{20}}l^{-2})`. For `J<l≤B L^{20}` put `n=e z₁ z₂`. At fixed `e,z₁`, count `z₂` through `2N/(e z₁)` in one class modulo `Bl`, since `l` exceeds every t. Nonempty ranges have upper endpoint at least `W≫Bl`, so the cost is `O(N/(e z₁ B l))`. Summing the reciprocals of e and of `z₁≡1 mod l` gives `O((N/B)L²/J)` after summing l.

A remaining offending character would be supported at one z. By the third list condition of §6.1 and `z≤2N/W`, its cost in n is `O(N/(B L^{10}))`: each z permits `O(N/(B z))` multiples by CRT. This proves generation by t; all primes of s lie in H, and r supplies the other coset. In particular the subgroup generated by actual primes of x contains `−1`.

The transform at χ of a uniform divisor of B is `∏_{t|B}(1+χ(t))/2`, with the division inside each factor. Its absolute value is `≤exp(−m/400)` for every character in (8). Thus in any quotient of order `≤J` the relative error for each class is `≤J exp(−m/400)` by character inversion. To include all small primary components write `S=exp(L^.04)`. For all but `o(N/(B L²))` n we may assume that for every prime `z|n` the part of `z−1` supported through S is at most `exp(L^.08)`. Otherwise it has a divisor D with prime factors `≤S` in `[exp(L^.08),S exp(L^.08)]` by multiplying successive factors. Counting n at each z as above and then summing even over integers `z≡1 mod D`, the cost is

    ≪ (N/B)L ∑_D 1/D ≪ (N/B)L exp(−L^.04+O(w)).

Indeed use Rankin at `1/log S` and Mertens: the log of `∏_{l≤S}(1−l^{-1+1/log S})^{-1}` is `O(log log S)`. Consequently the order of the product of all indicated primary components is at most `q exp(100w L^.08)<J`. Finally the §5 deletion still costs a negligible fraction because `B=p^{o(1)}`. This proves the theorem. ∎

**What this does not exclude.** Even at these p and k, it is not alleged that every *proper* quotient admits the required hit. The result isolates a growing set of quotient checks, at actual levels with a compulsory large letter in one orientation, while (7) survives. Compare [z117 CAT4](../z117/CAT4.md) §9 (all proper quotients, varying p on a designed progression), [z108 POWER](../z108/POWER.md) §7 (other growing boxes, k of order p), and KIT §§4,7 (a different payment group). A route using different levels, a large remaining prime component, or an exact class rather than separate projections is not blocked.

## 7. Exact deficit across the free character

At each k of §6 use **all** the candidate divisors for both orientations of (3). Write `μ` for the law on H of a uniform positive divisor of `s²`, and `μ̂(χ)=E_{z∼μ} χ(z)`. For either target a of (3),

    ∑_{χ∈Ĥ, ord χ>J} μ̂(χ) χ̄(a) = −1 + O(exp(−m/1000)),
    ∑_{χ∈Ĥ, ord χ>J} |μ̂(χ)|² ≥ K p^{-o(1)}.                          (10)

In particular the first estimate persists under **any** nonnegative probability weights on these k, even allowing the orientation to be chosen after k. Here it is order, not conductor, being cut off.

Indeed the t-factor of the transform now averages powers `0,…,2v_t(s)` of `u=χ(t)`. Pair consecutive powers. At least 2/3 are paired and the pair average has magnitude `≤1−(1−Re u)/4`. Thus by (8) every nontrivial transform through order J has magnitude `≤exp(−m/600)`. The number of characters through J is `≤q(2J²)^{100w}=exp(o(m))` as in §6.2. The full signed Fourier sum is `|H|μ(a)=0` by (3) and §5, proving the first estimate. Parseval gives at least `|H|/τ(s²)` for the full square sum, and `|H|=φ(k)/2≥K p^{-o(1)}`. This proves (10). It is a coherent negative contribution in a positive weighted average **at the prescribed prime**, precisely on an unpaid population. It is not a bound for unrestricted k.
