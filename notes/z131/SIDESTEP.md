# SIDESTEP — counting all terminal corrections, not demanding full rank

## §0

Result: For the third strict move of [REACH](REACH.md) §1 `454061169`, a single centered second moment (H) suffices. Its diagonal, unsigned reference measure and conversion to (B) fit with more than `.07` in the exponent to spare. There is a version testing a **single giant prime**, and one with an extra anchor. The off-diagonal in (H) is open here.

Label: §§1–3 PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Mertens, Stirling, CRT, reciprocity, the dimension-one lower fundamental lemma and bounded differences. We adapt [MANY](MANY.md) §§3–4 `889501821`, [WIDE](WIDE.md) §§8.3–4 `643c46606` and the profile count of [MESH](MESH.md) §3 `dd56f954c`. The third decrease is CONDITIONAL on (H) and REACH's inputs, including the adaptations of Hughes arXiv:2612.15815v1 (unrefereed). §4 is an interface analysis, not a proof of (H). No effective onset.

Scope: At fixed sufficiently large hard p, unrestricted minima at individually selected levels, not over levels. No claim of a third decrease without (H), descent from arbitrary states, debt one, or ES.

Review: none.

Triage: NULL (conditional partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The split-prime test here requires a negative bit at p by reciprocity, impossible at an odd unit square.|
|F2 numerator eight|The label `4cs−1` and square coefficient 4 are used literally. No even-factor prescription or claim for 131,241.|
|F3 composites|Primality in the GRH sign projections and REACH locks; no application to 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even near squares, fixes p. The large counts involve unpaid states and do not produce a divisor at the last tied modulus.

## 1. One missing estimate

Use REACH §1: `L=log p, w=log L, ℓ=log 2, X=p^.05, V=(X/4,X/2)`, with uniform integer c in V. Fix `g|D` there, `F=c²+4pg`. Use its growing partition, `M=M_g` with `C=10⁹` and omit the K bands of MANY §1 as well as primes dividing `1+64pg s²` for any `1≤s≤L`. These deletions cost `O(w^.3)` in reciprocal mass. The bands are `(exp(w_i),exp(2w_i)]` with `K=⌈w^.3⌉, w₁=exp(w^.7), w_{i+1}=16w_i`. Fix the count cell Φ of REACH (B): counts `t_i h w` for F in each M-block, `v w` for c in M, `I=∑h 𝒟(t_i)≤1.80`, total F-count `≤100w`, `.2≤v≤100`, `𝒟(t)=1−t+t log t`. Write π for its probability on independent uniform c-digits, shared between F and c at each prime.

At c in this cell use the first `d=min(vw,⌊.9w⌋)` primes of M dividing c, in increasing order. Test **every** squarefree product e of them, including 1. Equivalently index e by a subset of `[1,d]`; the integer at that index varies with c. There are `R=2^d` indices. This is not a bank with `R` fixed integer values.

Put `S=L^.68, 𝒮=(S/2,S]∩ℕ, n_s=4cs−1, χ=(·/p), Z=X^{1/w²}`. Write `λ_e(r)=(−pe/r)` on odd primes r. Require the following small-prime test for `(s,e)`:

* no prime `≤S` divides `n_s` (indicator `I_s`);
* on `(S,Z]`, exactly `m=⌊w⌋` primes in M and one in each band divide `n_s`, all to exponent one and all with `λ_e(r)=1`, and **no other** hits (indicator `M_{se}`).

When both pass let P be the product of those `m+K` primes. Use either convention consistently:

* **Single:** q runs over the singleton 1.
* **Anchor:** q runs over primes in `Q=(X^{2/w²},X^{3/w²}]` dividing `n_s`, with `λ_e(q)=1`.

Let `J_{se}` be the number of q (defined even without the small-prime tests), and take `k=n_s/(Pq)`. Define `P₁(k)=(log k)1_{k prime}`, `c_Z=∏_{r≤Z prime}(1−1/r)⁻¹`. On Φ define

    A_s = I_s ∑_e M_{se} J_{se},
    E_s = I_s ∑_e M_{se} ∑_q [P₁(k)(1−χ(n_s))/c_Z − 1].

Omit failed terms before forming k and set both sums to zero off Φ. Always `P≤exp(O(w L/exp(w^.98)))=X^{o(1)}`, `k=X^{1−o(1)}` in log scale and `J_{se}≪w²`. In particular `P₁(k)/c_Z≪w²` by Mertens. This is a prime **versus rough** comparison: on these terms `1` is exactly `Λ_Z(k)/c_Z` in the notation of [SIEVE](SIEVE.md) §2 `4e557c060`, not an assertion that the prime probability is `1/log X` after the small tests.

Set `a=L^{−ℓ}R`. The sufficient hypothesis, needed only for one convention, is the one-sided bound

    ∑_{s≠u in 𝒮} 𝔼 1_Φ E_s E_u ≤ L^.07 π S a + O(L^−10).            (H)

It is enough, for example, to have `≪L^−15` for each pair before summing. We do not assume any estimate on correlations conditional on having arrived, or on every subset of V. The problem in (H) is the dependence on the *actual* prime divisors of c.

**Implication.** If `A_s+E_s>0` then k is prime and `χ(n_s)=−1`. Since `(e/n_s)=1` by reciprocity at the odd primes of `e|c`, we get `(−pe/n_s)=1`. Every factor other than k is already split, so k splits too. Thus this gives (B)'s local condition, with `m≥⌊.995 w⌋` primes in M to exponent one. Under (H) the exception count in this cell is

    ≤ X L^{−I−𝒟(v)−min(.9,v)ℓ + (ℓ−.68) + .07 + o(1)} + O(X L^−7).   (1)

Here `𝒟(v)+vℓ≥.5` by minimization at `.5`, and `.9ℓ>.62`; hence the first term saves at least `.4168+o(1)` beyond I, and the second fits too. In particular (B) follows. Together with (A), REACH gives the three strict decreases in its (4); we have not proved (H).

## 2. Unsigned moments and the signed diagonal

For fixed integer e in a realization of the c-column list, let `a_e` be the expectation of `M_{se} J_{se}` on **independent** prime digits for one integer in place of `n_s`. Let `a_{ef}` be the mean with both splitting requirements at the medium and band hits for distinct products e,f, omitting J. Uniformly

    a_e = L^{−ℓ+o(1)},      a_{ef} ≤ L^{−2ℓ+o(1)},
    π ≤ L^{−I−𝒟(v)+o(1)}.                                             (2)

Indeed the log of the no-hit product through Z above S is `−w+o(w)`. For M-primes of a single allowed sign the reciprocal mass is `(1/2+o(1))w`, for two signs `(1/4+o(1))w`. Project on the signs and use the GRH prime-character error `O(√y log²(p³ y))` from `y≥L^C` by partial summation: each single twist retains p and the product is nonprincipal because ef is nonsquare. Primes of ef have negligible reciprocal mass. The same calculation gives mass bounded above and below by positive constants per band for the single sign. The weight for each required prime to exponent one relative to no hit is `1/r`. Use the m-th elementary symmetric sum, equal to the m-th power of the mass divided by `m!` up to relative `o(1)` by bounding collisions, then Stirling. Band factors cost `exp(O(K))`, and the optional anchor count has mean `∼(log(3/2))/2`, independently. For π, the F and c hits are disjoint at each M-prime, with masses `(1+(−pg/r))/r` and `1/r`. The no-hit product has log `−2w+o(w)`; the F masses per block are `hw+O(K+log w)` by Mertens and GRH, and c has total `w+o(w)`. Bound the hit-list sums by the ordered powers divided by the factorials as in MANY (2), dropping disjointness only for the upper bound. Replacing the F masses by `hw` costs `O((100/h+N)(K+log w))=o(w)` in the log. This proves (2).

Let `a(c)=∑_e a_e` on Φ. Then

    𝔼 1_Φ [∑_{s∈𝒮}(A_s−I_s a(c))]² ≤ π S a L^{o(1)} + O(L^−20),
    ∑_{s∈𝒮} 𝔼 1_Φ E_s²               ≤ π S a L^{o(1)} + O(L^−20).      (3)

Here are details on the variable list. The unsigned one- and two-label expectations transfer to independent prime digits of c with absolute error `O(L^−80)` per pair of indices. Allow arbitrary bounded functions of the hits of c, F and the labels, including the choice of e,f from the **entire** c hit list and the corresponding `a_e,a_f`. Expand anchor counts first, at most two primes, each `≤X^{3/w²}`; coefficients imposing their split signs are functions of the c hits. Include prime squares in the tests through Z, using the local outcome “none, exact, higher” for label divisibility. As in MANY §3 apply subset inversion on the union of hit primes through Z, truncating below `T=⌈w^{3/2}⌉`: if H primes hit, the error is bounded by `(1+3^T) binom(H,T)`. The model mean of the binomial is at most `(6w)^T/T!` by the bounded number of classes per prime; anchor incidences have bounded first and second model moments independently of these outcomes after dropping the signs. The polynomials and error majorant transfer termwise, with at most `Z^{O(T)} X^{O(1/w²)}=X^{o(1)}` terms and residue classes (even using full squared moduli), coefficients `X^{o(1)}`, rounding `O(1/X)` per class. This also handles `I_s,I_u`; the classes at small primes need not be distinct. The same argument applies with only one label and without anchors.

In the joint model separate the c and F lists as a single register from the labels. At each M-prime the register hit classes are disjoint from the two label hit classes by the exclusions in §1. The error in total variation from making the register independent is `O(∑_{r≥L^C}1/r²)`; apply this before evaluating any function of the register, dropping the bounded-model-moment anchor counts in the error. Conditional on the register, the e,f are fixed. At distinct s,u the label classes above S are disjoint. On M and the bands the same absolute-error comparison suffices. For Q use the expansion into anchor primes: a shared prime is impossible for both labels, with independent error `O(∑_{q∈Q}1/q²)`. At all remaining primes in `(S,Z]` only no-hit events are allowed; the joint no-hit ratio against independent copies is `1+O(1/S)` by multiplying `1+O(1/r²)`. Hence the off-diagonal centered unsigned moment costs `≪π sup_{e,f}(a_e a_f)/S` using the uniform upper bounds in (2), plus the absolute errors; the I factors are independent of all these tests. Summing gives `≪π S a² L^{o(1)}+O(L^−20)`.

For the diagonal, `|E_s|+A_s≪w⁴ I_s∑_e M_{se}` pointwise. The joint model bound at equal s, also for the centered unsigned sum, thus costs at most

    π L^{o(1)}(R L^{−ℓ}+R² L^{−2ℓ}) + O(L^−30) ≤ π a L^{o(1)} + O(L^−30)

by (2) and `d≤.9w`. This proves (3). In particular there is **no** diagonal loss of a second full factor R for the number of possible corrections.

## 3. Paying for the input profile

The sieve in MANY §4 applies with `B=1,z=S` and interval V: off mass `O(L^−30)` we have `∑ I_s≫S/log S`. Indeed sift the s dyad through `S^δ` for small fixed δ by the dimension-one lower fundamental lemma at level `S^{1/2}`; then fix those c digits. Each survivor persists through S with probability bounded below by Mertens. The remaining independent digits have sum of squared bounded-difference costs `≪S^{2−δ}` since one digit changes the count by at most `2(S/r+1)`. Transfer the resulting exponentially small lower-tail probability using the full period `exp(O(S))=X^{o(1)}`.

Since `a(c)≥a L^{−o(1)}` uniformly on Φ, failure there on this good set forces either `|∑(A_s−I_s a(c))|` or `|∑ E_s|` to be `≥S a L^{−o(1)}`. By (3), (H) and Chebyshev the failure mass is `≤π L^{.07+o(1)}/(S a)+O(L^−7)`, as `S a≥L^{.68−ℓ}`. Now use (2), proving (1).

## 4. Where the analytic gap lies

For the single convention, `χ(n_s)=χ(P)χ(k)` and the centered prime weight separates into a prime-minus-rough term and a `χ(k)`-twisted prime term. In particular there is **no e-dependent twist of the distinguished prime**. Even with the anchor, take `χ(Pq)χ(k)`; the price is the extra test `λ_e(q)=1`. Writing `mk=u n_s`, `mk+u−s=s n_u=a′ h′` with `a′` the product of the u-side band primes, these comparisons suggest SIEVE §2.1 with the mask of [INTERSECT](INTERSECT.md) §1 `23d29bcd8`. Neither input supplies (H):

* One needs the split tests at the marked factors of **both** labels for coefficients selected from c. The n-hit classes in `mk` are `0,−(u−s)` at medium primes, excluded by INTERSECT. One also needs to account for the band primes themselves. A mask on c and F alone does not insert these joint tests.
* Without the anchor `m=uP` is at most `exp(O(w L/exp(w^.98)))`, below the determinant length floor in INTERSECT. Merely shrinking that floor in the statement loses its §5 transfer check: the union of the extra primes along a path costs `O(B log max M)` in the log with `B≈10⁸ R_* w`, `R_*=⌈exp(w^.86)⌉` the trace parameter. This bound is larger than even the upper bound for `log m`. The anchor makes both lengths fit but on the u side one then needs the split symbol at a specific large factor `q′|h′/s`; it is not determined by the product bit and the medium tests, since there are now **two** primes left.
* Arbitrary `γ_{h′}` depending on the c-hit list is not an innocuous extension of Cauchy in `h′`. In fact any hit `r|c` above `4Y` (Y the band-product dyad, `a′≤4Y`) determines `a′` uniquely given `h′`, by `a′h′≡−s mod r` since `n_u=4cu−1`. Thus this dependence could read the supposedly eliminated variable. The required structured split masks are much more specific.

This explains why the centered second moment above, not unweighted cancellation at two labels, is the missing assertion. No estimate here uses an independence assumption for these residual signs.
