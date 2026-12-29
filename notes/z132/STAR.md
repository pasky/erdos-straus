# STAR — steering by all the other offsets before the signed comparison

## §0

Result: The conditional third strict transfer survives a correction selector reading **all** `L^.68`-scale labels simultaneously at medium primes through `exp(L^.28)` and retaining as little as a fraction `L^−.035` of the pilot-compatible corrections at each label. The raw comparison admits a different number of extra marks in two prime ranges.

Label: §2 CONDITIONAL on the raw inputs of [INTERSECT](../z131/INTERSECT.md) §§6–10, rerunning its shear proof, not citing its estimate at the enlarged mark counts. §§3–4 CONDITIONAL on §2 and the inputs of [SIDESTEP](../z131/SIDESTEP.md) §§1–3,5–7, including its unmasked (4); §1 additionally CONDITIONAL on the [z131 THREE](../z131/THREE.md) §0 inputs. §5 construction PROVED (elementary), interpretation Assessment. Inputs include Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) proof internals, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens, Stirling, CRT, elementary linear algebra and moments. All z131 references at `471e59584`; SIDESTEP there postdates THREE's cited `c8f7eced4`, with (H) renamed (SM), review and assessment changes but the §§5–7 argument unchanged. This is not a new verification of Hughes or of the three adapted estimates named in THREE. Numerically vacuous, no effective onset.

Scope: Two signed offsets, not three. Uniform onset for every admissible selector; lifts can depend on the selector. The pilots see divisibility, not the giant cofactors, labels as integers, or the preceding lift. Unrestricted minima over both types, all credits and lifts **at each selected level**; each exhibited minimizer credits at least the previous debt in divisibility order. No fourth strict drop, no decrease over all levels, no debt one or ES. §5's obstruction is for a conditional moment model only.

Review: Internal cross-lab Opus ACCEPT-WITH-FIXES, both at `a667c1ed1`. [A](../../data/z132/xreview/REVIEW_STAR_OPUS.md) `6190c7726` checked the §§2–4 shear, selector and moment changes (split-count estimate only at order-of-magnitude level), §5 and the z131 interfaces; replayed local variation, label classes, exponents and §5. [B](../../data/z132/xreview/REVIEW_STAR_OPUSB.md) `1a5c7f4c0` checked §§0–5 line by line, mark dependence, SIDESTEP interfaces and last lock; replayed two-group truncation, exponents, reciprocity, lifts and §5. Neither re-proved Hughes, INTERSECT's star bound or SIDESTEP (4), re-audited the unchanged THREE stack, or checked asymptotic-scale instances. Fixes below not independently re-reviewed.

Triage: NULL for STATUS (conditional partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in class 3 mod 4 at an odd unit square. No negative product bit there; the twisted prime comparison in SIDESTEP (4) needs ramification at p. The raw shear alone is blind.|
|F2 numerator eight|The label `4cs−1` and square coefficient 4 are used literally. No even-factor assertion or conclusion for 131,241.|
|F3 composites|Primality in the twists, unit and lock arguments. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. The large counts are of unpaid minima: no inference at a final tied divisor.

## 1. Pilot selector and conclusion

Use [THREE](../z131/THREE.md) §§1–2 and [REACH](../z131/REACH.md) §1 with the same growing partition, common parameters, exclusions and bank D. Thus p is prime in `{1,121,169,289,361,529} mod 840`,

    L=log p,   w=log L,   ℓ=log 2,   X=p^.05,   V=(X/4,X/2),
    g|D,   F_g(c)=c²+4pg,   S=L^.68,   𝒮=(S/2,S]∩ℕ,   n_s=4cs−1.

The set M of medium primes for g lies in `[L^{10⁹},exp(L/exp(w^.98))]`, off the K bands of [SIDESTEP](../z131/SIDESTEP.md) §1. In particular omit prime factors of `1+64pg j²` for `1≤j≤L`. Split M at `exp(L^.28)` into early `M₀` (pilot) and late `M₁`. Use integer c in V. Work on a REACH profile Φ of `F_g(c)` and c, with rate I for the former, total former count `≤100w`, `I≤1.80`, `v=ω_M(c)/w∈[.2,100]`. Test all `R=2^d` squarefree products e of the first `d=min(vw,⌊.9w⌋)` primes of M dividing c (empty product allowed), indexing by subsets of `[1,d]`. These are **not** the divisors of D.

A deterministic selector can read:

* g and the entire lists of M-primes dividing c and `F_g(c)`;
* the entire array of sets `{r∈M₀:r|n_j}`, **all** `j∈𝒮`.

The lists indicate prime names, not powers or quotient digits. At each s with exactly `m₀=⌊.28w⌋` pilot primes, call e compatible if `λ_e(r)=(−pe/r)=1` for every one. Keep a subset of the compatible indices of cardinality at least `⌈L^−.035 · #compatible⌉`. This requirement applies to every input array, including synthetic lists; on otherwise unspecified arrays keep all compatible indices. A rule for each g may depend on p; there is no other access to c. At other s the choice is irrelevant. For example one may rank e by conflicts of their Legendre signs with those required at the *other* labels, using all the indicated lists before taking an initial segment. The surviving indices need not be the same at different s.

**Conclusion.** For every sufficiently large hard p and every such family of rules there are four Type II lifts with (credit, minimum debt)

    (1,H) → (H,b) → (bq,c) → (cs,z),
    H>4b,    X<b<2X,    c∈V,    X L^−.005<z<2X L^−.005.

Here q is THREE's second multiplier (`1≤q≤L`, not necessarily prime), with `4bq−1|F_g(c)`, `g|D`. At this very g we have `s∈𝒮`, a **kept** index e with all primes of `n_s` split for `−pe`, and `n_s|z²+4pe`. In fact `n_s=P k` with k prime, P squarefree consisting of the `m₀` pilot primes, `⌊w⌋−m₀` late primes, and one prime from each band. There are `≥X L^−.391` distinct b and `≥X L^−1.80` distinct c, not a product count.

Here at `k_*≡3 mod 4`, `0<k_*<p`, `x=(p+k_*)/4`, the minimum ranges over positive `G|x,U`, `k_*|T+4GU²`, `T=1` or p, credit `G(U,x/G)`, debt `U/(U,x/G)`; the displayed lifts use `T=p`. The estimates are uniform over the allowed functions of the lists, even p-dependent ones. Neither a common lift kept by every rule nor additional inputs (b, c itself, late or band label factors, primes through S, exponents or giant cofactors) are allowed by this conclusion. In particular the theorem does **not** imply most pilot-compatible e work at the successful s.

## 2. Two mark budgets in the raw shear

We give the changes to [INTERSECT](../z131/INTERSECT.md) §§6–10 needed for its (9). Use all its lengths, unmasked graph parameters, coefficient bounds and notation, writing `R_*` for the trace order there. At each marked prime keep the shared observation `−ν`; allow up to

    A₀=⌈4 L^.68⌉   ordinary marks on M₀,
    A₁=⌈exp(w^.90)⌉ ordinary marks on M₁,

all avoiding `0,−ν`. The same estimate (9), with error `≪xY L^−1000`, holds for arbitrary bounded `F_{m,m′,a,b}` as there. The `A₁` extension is unused generality: §3 uses at most three ordinary marks on `M₁`. No marks on the band primes themselves are added.

**Single-prime costs.** Use the exact same absolute degree and filter bounds of INTERSECT §7 on the arithmetic graph. The vertex deletions do not depend on these new observations. In §8 at a zero upper coordinate the edge deletions charge at most `O(L max A_i)` filters per vertex, each of degree `≤L^−10⁸`; they are still negligible in the pairing. On remaining edges the hit probability is `≤(2A_i+1)/r` for `r∈M_i`. At any fixed shear digit, the hit degree in either direction is at most `(2A_i+1)L^−10⁸` by the displayed nontrivial filters of §8. The local mean comparison in §8 costs `O(A_i²/r²)` except on `≤A_i²` ratio classes, each charged at `O(A_i/r)` and having degree `≤L^−10⁸`. Indeed simultaneous ordinary hits at marks C,C′ force `b/a=(C′+ν)/(C+ν)` modulo r in INTERSECT notation. There are at most `A_i²` such classes, each a §7 filter, and at most `A_i` coincident pairs per class since C determines C′. Compare against independent hits, retaining the shared `−ν` hit exactly. At primes dividing an upper coordinate the total error summed on each edge is `O(L max A_i L^−10⁹)`. Multiplying by the degree bound L where necessary and using `∑1/r≤2w` leaves the row and column mean comparison `≪L^−10⁷`. The independent-record law of (9) can equally use one shared W and fresh ordinary records **conditional** on W in the two copies: a W-hit suppresses the ordinary marks and otherwise each has probability `1/(r−1)`; the variation cost is `O(A_i/r²)` per prime against the absolute raw mass `≪xY L⁴`.

**Projection and transfer.** In the extra shear space project to degrees at most

    B_i=⌈10⁹ R_* w A_i⌉    in M_i separately.

The sector inequality in (11) now costs `B₀+B₁≤L^.69` eventually. Replace the hit-degree bound in that argument by `δ=O((max A_i)L^−10⁸)` and the sum of probability bounds by `O(w max A_i)`. The same one-digit telescoping and Cauchy estimate gives compressed norm

    ≪ ((L w max A_i+(B₀+B₁)δ)(B₀+B₁)δ)^{1/2} ≪ L^−10000.

Indeed the first vector bound in (11) uses only the sum of probability bounds on the coordinate-independent part and the fixed-digit degree on the rest. The second uses only the fixed-digit degree and total sector degree.

For a path through `≤2R_*` edges divide the product of centered masks by `2^{#edges}`. It is now bounded by one. In group i let `N_i` count primes with any hit on this path. Truncate subset inversion on the union of observations **separately** in the two groups, at orders `<B_i`. The absolute error is bounded by

    Z₀+Z₁+Z₀Z₁,    Z_i=(1+3^{B_i}) binom(N_i,B_i).

For example write each truncation as identity plus error; the coordinate groups commute and, with the other group fixed, the error costs `Z_i` times the supremum. The squared mean of each `Z_i` is `≤L^−10⁷R_*` by the proof of INTERSECT (8): the individual probabilities sum to `≤12 R_* w A_i`, and the bound is `4(9/1000)^{B_i} exp(4000·12 R_* w A_i)`. The groups are independent. This gives the high-degree tail bound of §9 up to absolute factors, before the `(2L)^{O(R_*)}` losses, so the projected-word insertion there applies. The product polynomial has the required two degree limits. Integral shears and boundary costs in §10 are unchanged, since the deletions and observations are still equivariant under those shears. For the polynomial and positive error majorant, expanding in individual residue classes costs in log

    O(B₀ L^.28 + B₁ L/exp(w^.98)) = o(L),

including prime choices and coefficients. This is the reason not to apply the larger degree budget to all primes. Thus §10's integer average agrees with the independent-digit average up to `x^{−.2+o(1)}` on each such expansion. The degree bound L and normalized vertex count of §§7,10 absorb the errors on all paths as there. The same trace Hölder bound, with unchanged endpoints and auxiliary averaging, proves (9) in this form. No arithmetic graph transfer with a new large modulus in Hughes Lemma 35 is being used.

## 3. Signed comparison after selection

Use the **Single** convention of SIDESTEP §§1,5–7 without an anchor, `Z=X^{1/w²}`, and keep its condition that at least one of the `m=⌊w⌋` medium primes exceed `exp(L/exp(2w^.98))`. In its `M_{se}` require our exact pilot and late counts, and that e is kept. As there `I_s` avoids all primes through S; on `(S,Z]` require exactly these medium and band hits, all split and to exponent one. Put on Φ (and zero off Φ)

    A_s=I_s∑_e M_{se},
    E_s=I_s∑_e M_{se} [P₁(k)(1−χ(n_s))/c_Z−1],
    P₁(k)=(log k)1_{k prime},  χ=(·/p),  c_Z=∏_{r≤Z prime}(1−1/r)⁻¹,

where `k=n_s/P` on a passing term. Write `A_s^*` for the version without the selector, keeping the separate counts. Expectations are for uniform c in V. For distinct s,u,

    |𝔼 1_Φ E_s E_u| ≪ L^−100.                                      (1)

Here is the interface check. Follow SIDESTEP §7 at a fixed pair of subset indices. Use `t=m′′k=4su c−u`, `m′′=uP`, `ν=u−s`, `t+ν=a h′=s n_u` (thus `m′′` plays the short m of the determinant). On M the ordinary records C contain the c and `F_g` hits as in SIDESTEP. On `M₀` add for every `j∈𝒮` other than s,u the ordinary class

    t=su/j−u mod r.

They avoid `0,−ν` and are mutually distinct; an overlap with an original mark can simply use a single recorded class with both meanings. There are at most `A₀` classes. The s-pilot record is determined by the medium factors of `m′′/u` since k is Z-rough. The u-pilot record is the pilot part of W (the shared `−ν` record). Thus the product of the two selector decisions can go **entirely in the short-coordinate coefficient** `α_{m′′}(C,W)`. It would not be legitimate to put the extra ordinary records in the eliminated coefficient γ. At fixed synthetic C,W, the new α is still an arbitrary bounded coefficient of `m′′` only; the band coefficient `ξ_a(C,W)` still includes just the needed u-side split tests and possible twist. Upon squaring as in SIDESTEP §6 the product of these coefficients and the conjugate copy is precisely an allowed function in §2. The same shared W is used in both. The conditional mean estimate follows by Jensen from SIDESTEP (4), first fixing W and then C; allowing W also in α changes nothing. All synthetic tests can be extended boundedly to impossible inputs.

Everything else in SIDESTEP §7 is unchanged: the upper-subinterval requirement places the short coordinate in §5's window, both β choices have the required roughness and unit classes, the giant test on `h′/s` is in the unobserving γ, and the dyad, Perron, coefficient, index and progression costs fit the `L^{30}` allowance there. The new selector is not expanded into individual records in this deduction. This gives (1).

## 4. Paying for the adaptive choice

Let π be the independent-digit probability of Φ as in SIDESTEP, and put `a=R L^−ℓ`. We give details because a lower bound for each fixed selector **on average** need not survive the first two drops.

**Unsigned law.** In any one- or two-label unsigned moment below one may use the independent prime digits of c, with the pilots of **all** labels, at absolute error `O(L^−60)` even with all indices summed. One may separate the c and F registers together from all label digits. One may also make the pilot, late and band records independent across distinct labels. Keep the actual joint law of `I_s,I_u` and of their remaining no-hit tests outside these ranges. To check the first assertion, use the union inversion of SIDESTEP §2 separately on pilot primes (cut at `⌈L^.70⌉`) and all other tested primes (cut at `⌈w^{3/2}⌉`). In the two groups the hit-probability sums are respectively `O(w L^.68)` and `O(w)`, using just two labels outside the pilot. At most one observation vector per prime is used, even at overlapping classes, allowing powers through the square for the exact tests. Prime digits are independent across the two groups; the error formula of §2 here and the factorial bounds `𝔼 binom(N,t)≤(∑p_r)^t/t!` make the independent errors smaller than any fixed inverse log power. Transfer the polynomials and the positive majorants. The log cost of terms, absolute coefficients, residues and moduli is `O(L^.70 L^.28+w^{3/2}log Z+S)=o(L)`, allowing squared moduli (twice the prime log) and even the complete period `exp(O(S))` through S. Thus the rounding errors sum to `X^{−1+o(1)}`. This works also for arbitrary bounded functions of the observed hit records used in the conditional means below. At primes through S only the two indicators for the labels under test need be read, not all the digits or the pilots' selectors there. For the second and third assertions, at pilot primes all label classes are distinct and disjoint from c,F by the exclusions in §1. The variation cost of independent copies is `O((1+S)^2/r²)`; the same bound suffices at the other medium primes and bands, whose floors make the sum negligible. All costs tolerate fixed log powers here. The primes in `(S,Z]` outside M and the bands impose only no-hit conditions, with joint ratio `1+O(1/S)` versus independent copies at two distinct labels by the disjoint classes and `∑_{r>S}1/r²≪1/S`.

Condition in this model on the c,F registers, **all** pilot lists including their exact-exponent flags, and digits through S. Given them, let `D_s,D_s^*` be the means of `A_s,A_s^*` over all remaining digits. Use these same bounded functions of the observed data on the actual integers, with bounds `≤R`. Then pointwise

    D_s ≥ L^−.035−o(1) D_s^*.                                        (2)

Indeed a pilot square or `I_s=0` kills the entire s, and otherwise every compatible e at the required pilot count has remaining probability `L^{−.72ℓ+o(1)}` uniformly, including at fixed c,F registers. In the separated model these registers do not exclude late hits; even omitting their listed primes would remove only `O(w L^{−10⁹})` reciprocal mass by the count bounds. Before observing the pilot, without the selector or `I_s`, the probability at a given index (at fixed column list) is `L^{−ℓ+o(1)}` and with distinct e,f required at the same label is `≤L^{−2ℓ+o(1)}`. To see all three assertions repeat SIDESTEP §2 (2): pilot and late masses are `.28w+o(w),.72w+o(w)`, halved or quartered at one or two split tests by the GRH prime estimate. The two products have nonsquare ratio and each individual character retains p; primes of the products cost negligible reciprocal mass. Multiply the no-hit product, taking the two elementary symmetric sums at their separate quotas. Stirling gives the stated exponents. The factorial prefactors for the two exact counts cost only `w^{O(1)}`. The actual late mass is shortened by `w^.98+o(w^.98)`; one must allow `exp(o(w))`, not just a polynomial in w, for the change in the powers of the masses (a relative `o(1)` change raised to `O(w)`). The bands cost `exp(O(K))`, the unused interval up to Z costs `exp(o(w))`, and the upper subinterval is in the late range with growing mass `≫w^.98`. The selector preserves the required fraction before those late tests. This proves (2).

The following bounds hold with the same RHS for starred versions where defined:

    𝔼 1_Φ [∑_s(A_s−D_s)]² + 𝔼 1_Φ [∑_s E_s]²
         ≤ π S a L^{o(1)} + O(L^−20).                               (3)

For the signed term use (1) off diagonal; on the diagonal `|E_s|≪w² A_s^*` by Mertens and the prime weight. For either diagonal use the one- and two-index probabilities, hence cost per s at most `π L^{o(1)}(a+a²)+O(L^−60)` since `a≤1`; for squared means use Jensen in the model. For the unsigned off-diagonal terms, conditional on the displayed records only the last no-hit ratio in the unsigned law can correlate the suffixes. Thus the conditional covariance in that model is at most `O(1/S) D_s^* D_u^*` in absolute value. Impossible simultaneous label hits at a medium prime have already been charged as an **absolute** variation error above, before conditioning. Equivalently, for two independent late split lists at fixed indices and the required counts, the probability of such an overlap relative to their joint success is `O(m² L^{−10⁹})`: each draw from either normalized split mass has maximal atom `O(L^{−10⁹})`, and conditioning on no within-list repeats and the upper-subinterval test costs a bounded factor. No relative error against a possibly zero covariance is needed. Averaging this uses `𝔼 1_Φ D_s^* D_u^* ≤ π a² L^{o(1)}` in the model, since pilot records at distinct labels were separated and we may discard the I factors. This proves (3). Independently of the selector,

    𝔼 1_Φ [∑_s(A_s^*−I_s a_*(c))]² ≤ π S a L^{o(1)}+O(L^−20),        (4)

where `a_*(c)=L^{o(1)}a` is the sum over indices of the one-label means without `I_s`, computed at the given column list. This is the unsigned estimate of SIDESTEP (3), or the same covariance calculation conditioning just on the c,F lists and digits through S.

By SIDESTEP §3, except on mass `O(L^−30)`, `∑ I_s≫S/log S`. Equations (2)–(4) and Chebyshev imply `∑(A_s+E_s)>0` except on Φ-mass

    ≤ π L^{.07+o(1)}/(S a) + O(L^−7).                                (5)

Explicitly (4) gives an unselected total `≥S a L^−o(1)`, then starred (3) gives this for `∑D_s^*`. Apply (2), and use (3) twice at a sufficiently small constant times the resulting lower bound `S a L^−.035−o(1)`. The implicit deterministic subpower losses can be fixed uniformly by the preceding estimates. The additive remainders fit since `S a≥L^{.68−.8ℓ+o(1)}`. By SIDESTEP (2), `π≤L^{−I−𝒟(v)+o(1)}`, `𝒟(v)=1−v+v log v`. Hence the saving beyond I is at least `.5−(ℓ−.68)−.07+o(1)>.405` in the main term. The additive error also fits REACH (B).

A positive term gives a kept e, k prime and `χ(n_s)=−1`. Since `e|c`, `(e/n_s)=1` by reciprocity and `n_s≡−1 mod 4c`. Thus `(−pe/n_s)=1`; the other primes are split and so is k. This is exactly REACH (B) with the selector. Its §§2–3 and THREE §2 now apply verbatim, choosing one incoming tuple per b, deleting per `(c,g)` with that same g, and using the interval coverage for **every** eligible e before the final choice. In particular the bad tuples cost `O(X L^−.399)` against `≥X L^−.391` with the strict exponent slack of THREE. The last lock uses `G=e,U=(cs/e)z,k_*=(p+4eU²)/n_s`; it changes neither the selector nor the labels. This proves §1.

## 5. Why two signed labels are still a limitation

**Moment model only.** Even after revealing arbitrary unsigned data in a row, suppose T candidate labels still need a private unbiased sign each, with all pairs independent conditionally. For every `T≥1` one can make every sign wrong simultaneously with conditional probability `≥1/(2(T+1))`: take a uniform binary vector in dimension `⌈log₂(T+1)⌉` (base 2 here), use distinct nonzero linear forms, and declare zero wrong at each label. This works for arbitrary candidate lists and desired signs chosen from the revealed data. All one- and two-label laws with **any** functions of those data agree with full independence. At `T=2^{o(w)}` they do not imply an `exp(−Ω(w))` tail. This is not a model enforcing one fixed character at the same prime across different rows. In the actual shear proof, a third giant sign would read an affine form along the integral shear modulo p, not one of the medium records. No estimate here transfers it, even averaged over the additional offset.
