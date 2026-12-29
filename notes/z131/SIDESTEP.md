# SIDESTEP — counting all terminal corrections, not demanding full rank

## §0

Result: The parity-sensitive prime-pair moment (SM), called SIDESTEP (H) at the review pins (not MANY (H)), suffices for [REACH](REACH.md) §1 (B). Its exponent margin is `.08185…` before and `.01185…` after the `.07` loss. In the **single giant prime** convention §§5–7 reduce (SM) to (FR); the later proposed proof of (FR) is [INTERSECT](INTERSECT.md) `1b266c1ea` §6 (9) and its corollary, using the raw shear rather than the transfer blocked in §4. See [THREE](THREE.md) `b9602d57a` for the separate conditional composition.

Label: The implication (SM) ⇒ (1) ⇒ (B), estimates (2)–(3) and §3 sieve are PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Mertens, Stirling, CRT, reciprocity, the dimension-one lower fundamental lemma and bounded differences, adapting [MANY](MANY.md) §§3–4 `a39a06ba3`, [WIDE](WIDE.md) §§8.3–4 `eab23f878` and [MESH](MESH.md) §3 `03718f530`. §5 and §6's mean bound are PROVED relative also to INTERSECT §2 (unmasked), [REGISTER](REGISTER.md) §2 `01dc06d31`, WIDE §§2,7, [CORREL](CORREL.md) §§2,6 `5b03c1cca`, [SIEVE](SIEVE.md) §2.1 (4) `ba2361845`, including Hughes arXiv:2612.15815v1 **proof internals** §§4–9 (especially Lemmas 31,35 and §8; unrefereed), Dirichlet polynomial mean value, GRH prime-character bounds, Lindelöf under Dirichlet GRH, Perron and elementary Rankin and divisor bounds. §7 uses CORREL §3. Here (1) and (B) are CONDITIONAL on (SM), obtained in Single CONDITIONAL on (FR) and these inputs; the third decrease additionally needs REACH `e19625138` including (A), MANY and MESH at their applicable pins. §§4,6 discussion of methods: Assessment. No effective onset or formal check.

Scope: Fixed sufficiently large hard p; unrestricted minima at individually selected levels, not over levels. No third-decrease claim here independent of (FR) or (SM), no descent from arbitrary states, debt one or ES. The anchor alternative is not used in §§5–7.

Review: Internal cross-lab Opus, all ACCEPT-WITH-FIXES. Links resolve on integration; pins identify reviewed texts, not subsequent edits.

* §§1–4 at `4a6e06976`: [A](../../data/z131/xreview/REVIEW_SIDESTEP_OPUS.md) `f00952c51` checked reciprocity, joint correction diagonal, model moments, sieve, exponents and §4 identities; [B](../../data/z131/xreview/REVIEW_SIDESTEP_OPUSB.md) `e70af2b25` checked the implication, sign algebra, scale, Chebyshev and prime-pair issue, moments in outline. Both replayed reciprocity and exponents; no detailed subset-inversion or mixed-anchor transfer audit.
* Diff through `c8f7eced4`: [C](../../data/z131/xreview/REVIEW_SIDESTEP_OPUSC.md) `16de99c23`, [D](../../data/z131/xreview/REVIEW_SIDESTEP_OPUSD.md) `94f9efadd`, [E](../../data/z131/xreview/REVIEW_SIDESTEP_OPUSE.md) `2a369ca62` checked the upper-subinterval change, §5 lengths and rough-term comparison, §6 Jensen and local algebra and §7 deduction. D replayed identities, shear, exponents and onset; C,E by hand. No full reproof of the inherited minor arcs, external inputs, or verification of (FR) in these reports. See INTERSECT §0 for the separate four star-method reviews and THREE §0 for composition. The original unmasked pins were INTERSECT `92b2e8b0c`, REGISTER `bb6b9af85`, WIDE `643c46606`, CORREL `48288297a`; updated WIDE clarifies the growing-K and large-value arguments, not a verbatim copy.

Triage: NULL (conditional partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square on unit labels, χ=1 gives `E_s=−A_s`; with the same unsigned supply in a nonnegligible cell, (3) and §3 would contradict (SM). The twisted major arc requires nonprincipality.|
|F2 numerator eight|The label `4cs−1` and square coefficient 4 are used literally. No even-factor prescription or claim for 131,241.|
|F3 composites|The local implication uses primality of k and Jacobi reciprocity for unit labels, not primality of p. Prime p ensures units and ramification here and enters the REACH/CHARGE locks. No application to 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, even near squares, fixes p. The large counts involve unpaid states and do not produce a divisor at the last tied modulus.

## 1. A sufficient signed moment

Use REACH §1: `L=log p, w=log L, ℓ=log 2, X=p^.05, V=(X/4,X/2)`, with uniform integer c in V. Fix `g|D` there, `F=c²+4pg`. Use its growing partition, `M=M_g` with `C=10⁹` and omit the K bands of MANY §1 as well as primes dividing `1+64pg s²` for any `1≤s≤L`. These deletions cost `O(w^.3)` in reciprocal mass. The bands are `(exp(w_i),exp(2w_i)]` with `K=⌈w^.3⌉, w₁=exp(w^.7), w_{i+1}=16w_i`. Fix the count cell Φ of REACH (B): counts `t_i h w` for F in each M-block, `v w` for c in M, `I=∑h 𝒟(t_i)≤1.80`, total F-count `≤100w`, `.2≤v≤100`, `𝒟(t)=1−t+t log t`. Write π for its probability on independent uniform c-digits, shared between F and c at each prime.

At c in this cell use the first `d=min(vw,⌊.9w⌋)` primes of M dividing c, in increasing order. Test **every** squarefree product e of them, including 1. Equivalently index e by a subset of `[1,d]`; the integer at that index varies with c. There are `R=2^d` indices. This is not a bank with `R` fixed integer values.

Put `S=L^.68, 𝒮=(S/2,S]∩ℕ, n_s=4cs−1, χ=(·/p), Z=X^{1/w²}`. Write `λ_e(r)=(−pe/r)` on odd primes r. Require the following small-prime test for `(s,e)`:

* no prime `≤S` divides `n_s` (indicator `I_s`);
* on `(S,Z]`, exactly `m=⌊w⌋` primes in M and one in each band divide `n_s`, all to exponent one and all with `λ_e(r)=1`, and **no other** hits (indicator `M_{se}`).

Also require in `M_{se}` that at least one of the m primes exceed `exp(L/exp(2w^.98))`. When both tests pass let P be the product of those `m+K` primes. Use either convention consistently:

* **Single:** q runs over the singleton 1.
* **Anchor:** q runs over primes in `Q=(X^{2/w²},X^{3/w²}]` dividing `n_s`, with `λ_e(q)=1`.

Let `J_{se}` be the number of q (defined even without the small-prime tests), and take `k=n_s/(Pq)`. Define `P₁(k)=(log k)1_{k prime}`, `c_Z=∏_{r≤Z prime}(1−1/r)⁻¹`. On Φ define

    A_s = I_s ∑_e M_{se} J_{se},
    E_s = I_s ∑_e M_{se} ∑_q [P₁(k)(1−χ(n_s))/c_Z − 1].

Omit failed terms before forming k and set both sums to zero off Φ. Always `P≤exp(O(w L/exp(w^.98)))=X^{o(1)}`, `k=X^{1−o(1)}` in log scale and `J_{se}≪w²`. In particular `P₁(k)/c_Z≪w²` by Mertens. This is a prime **versus rough** comparison: on these terms `1` is exactly `Λ_Z(k)/c_Z` in the notation of SIEVE §2, not an assertion that the prime probability is `1/log X` after the small tests.

Set `a=L^{−ℓ}R`. The sufficient hypothesis, needed only for one convention, is the one-sided bound

    ∑_{s≠u in 𝒮} 𝔼 1_Φ E_s E_u ≤ L^.07 π S a + O(L^−10).            (SM)

It is enough, for example, to have `≪L^−15` for each pair before summing. We do not assume any estimate on correlations conditional on having arrived, or on every subset of V. Alongside the linked prime terms (§4), (SM) involves the *actual* prime divisors of c.

**Implication.** If `A_s+E_s>0` then k is prime and `χ(n_s)=−1`. Since `(e/n_s)=1` by reciprocity at the odd primes of `e|c`, we get `(−pe/n_s)=1`. Every factor other than k is already split, so k splits too. Thus this gives (B)'s local condition, with `m≥⌊.995 w⌋` primes in M to exponent one. Under (SM) the exception count in this cell is

    ≤ X L^{−I−𝒟(v)−min(.9,v)ℓ + (ℓ−.68) + .07 + o(1)} + O(X L^−7).   (1)

Here `𝒟(v)+vℓ≥.5` by minimization at `.5`, and `.9ℓ>.62`; hence the first term saves at least `.4168+o(1)` beyond I, and the second fits too. In particular (B) follows. Together with (A), REACH gives the three strict decreases in its (4). See §7 for the Single deduction of (SM).

## 2. Unsigned moments and the signed diagonal

For fixed integer e in a realization of the c-column list, let `a_e` be the expectation of `M_{se} J_{se}` on **independent** prime digits for one integer in place of `n_s`. Let `a_{ef}` be the mean with both splitting requirements at the medium and band hits for distinct products e,f, omitting J. Uniformly

    a_e = L^{−ℓ+o(1)},      a_{ef} ≤ L^{−2ℓ+o(1)},
    π ≤ L^{−I−𝒟(v)+o(1)}.                                             (2)

Indeed the log of the no-hit product through Z above S is `−w+o(w)`. The reciprocal mass of M is `w−w^.98+O(K+log w)`. For M-primes of a single allowed sign it is `(1/2+o(1))w`, for two signs `(1/4+o(1))w`. Project on the signs and use the GRH prime-character error `O(√y log²(p³ y))` from `y≥L^C` by partial summation: each single twist retains p and the product is nonprincipal because ef is nonsquare. Primes of ef have negligible reciprocal mass. The same calculation gives mass bounded above and below by positive constants per band for the single sign. The weight for each required prime to exponent one relative to no hit is `1/r`. Use the m-th elementary symmetric sum, equal to the m-th power of the mass divided by `m!` up to relative `o(1)` by bounding collisions, then Stirling. For one sign the upper subinterval above `exp(L/exp(2w^.98))` contributes `(1/2+o(1))w^.98` to the mass; missing it among the m weighted draws has probability `exp(−(1+o(1))w^.98)`. For the two-sign upper bound drop this condition. Band factors cost `exp(O(K))`, and the optional anchor count has mean `∼(log(3/2))/2`, independently. For π, the F and c hits are disjoint at each M-prime, with masses `(1+(−pg/r))/r` and `1/r`. The no-hit product has log `−2w+o(w)`; the F masses per block are `hw+O(K+log w)` by Mertens and GRH, and c has total `w+o(w)`. Bound the hit-list sums by the ordered powers divided by the factorials as in MANY (2), dropping disjointness only for the upper bound. Replacing the F masses by `hw` costs `O((100/h+N)(K+log w))=o(w)` in the log. This proves (2).

Let `a(c)=∑_e a_e` on Φ. Then

    𝔼 1_Φ [∑_{s∈𝒮}(A_s−I_s a(c))]² ≤ π S a L^{o(1)} + O(L^−20),
    ∑_{s∈𝒮} 𝔼 1_Φ E_s²               ≤ π S a L^{o(1)} + O(L^−20).      (3)

Here are details on the variable list. The unsigned one- and two-label expectations transfer to independent prime digits of c with absolute error `O(L^−80)` per pair of indices. Allow arbitrary bounded functions of the hits of c, F and the labels, including the choice of e,f from the **entire** c hit list and the corresponding `a_e,a_f`. Expand anchor counts first, at most two primes, each `≤X^{3/w²}`; coefficients imposing their split signs are functions of the c hits. Include prime squares in the tests through Z, using the local outcome “none, exact, higher” for label divisibility. As in MANY §3 apply subset inversion on the union of hit primes through Z, truncating below `T=⌈w^{3/2}⌉`: for functions normalized to modulus ≤1, if H primes hit the error is at most `(1+3^T) binom(H,T)`. Indeed it vanishes for `H<T`; otherwise the absolute truncated sum is bounded by `∑_{j<T} 2^j binom(H,j) ≤ 3^T binom(H,T)` using `binom(H,j)≤binom(H,T)binom(T,j)`. The model mean of the binomial is at most `(6w)^T/T!` by the bounded number of classes per prime; anchor incidences have bounded first and second model moments independently of these outcomes after dropping the signs. The polynomials and error majorant transfer termwise, with at most `Z^{O(T)} X^{O(1/w²)}=X^{o(1)}` terms and residue classes (even using full squared moduli), coefficients `X^{o(1)}`, rounding `O(1/X)` per class. This also handles `I_s,I_u`; the classes at small primes need not be distinct. The same argument applies with only one label and without anchors.

In the joint model separate the c and F lists as a single register from the labels. At each M-prime the register hit classes are disjoint from the two label hit classes by the exclusions in §1. The error in total variation from making the register independent is `O(∑_{r≥L^C}1/r²)`; apply this before evaluating any function of the register, dropping the bounded-model-moment anchor counts in the error. Thus the change of centering due to register dependence is included in the absolute error (even after `S² R²` terms it is `O(L^−20)`); in the independent comparison, conditional on the register, e,f are fixed. At distinct s,u the label classes above S are disjoint. On M and the bands the same absolute-error comparison suffices. For Q use the expansion into anchor primes: a shared prime is impossible for both labels, with independent error `O(∑_{q∈Q}1/q²)`. At all remaining primes in `(S,Z]` only no-hit events are allowed; the joint no-hit ratio against independent copies is `1+O(1/S)` by multiplying `1+O(1/r²)`. Hence the off-diagonal centered unsigned moment costs `≪π sup_{e,f}(a_e a_f)/S` using the uniform upper bounds in (2), plus the absolute errors; the I factors are independent of all these tests. Summing gives `≪π S a² L^{o(1)}+O(L^−20)`.

For the diagonal, `|E_s|+A_s≪w⁴ I_s∑_e M_{se}` pointwise. The joint model bound at equal s, also for the centered unsigned sum, thus costs at most

    π L^{o(1)}(R L^{−ℓ}+R² L^{−2ℓ}) + O(L^−30) ≤ π a L^{o(1)} + O(L^−30)

by (2) and `d≤.9w`. This proves (3). In particular there is **no** diagonal loss of a second full factor R for the number of possible corrections.

## 3. Paying for the input profile

The sieve in MANY §4 applies with `B=1,z=S` and interval V: off mass `O(L^−30)` we have `∑ I_s≫S/log S`. Indeed sift the s dyad through `S^δ` for small fixed δ by the dimension-one lower fundamental lemma at level `S^{1/2}`; then fix those c digits. Each survivor persists through S with probability bounded below by Mertens. The remaining independent digits have sum of squared bounded-difference costs `≪S^{2−δ}` since one digit changes the count by at most `2(S/r+1)`. Transfer the resulting exponentially small lower-tail probability using the full period `exp(O(S))=X^{o(1)}`.

Since `a(c)≥a L^{−o(1)}` uniformly on Φ, failure there on this good set forces either `|∑(A_s−I_s a(c))|` or `|∑ E_s|` to be `≥S a L^{−o(1)}`. By (3), (SM) and Chebyshev the failure mass is `≤π L^{.07+o(1)}/(S a)+O(L^−7)`, as `S a≥L^{.68−ℓ}`. Now use (2), proving (1).

## 4. Why the earlier determinant transfer alone does not suffice

**Assessment.** In Single, expansion of `E_s E_u` includes an untwisted centered prime-pair correlation on `uP_s k_s−sP_u k_u=s−u` and prime pairs weighted by `χ(n_s)χ(n_u)`, as well as mixed terms. Against the nominal off-diagonal scale `π S² a²`, the allowance is relatively `L^.07/(Sa)` up to subpower factors in L: exponents about `−.055` at `v=.2`, `−.263` at `.5`, `−.541` at `v≥.9`. This concerns the combination, not a required asymptotic for each term. A constant-factor upper sieve by itself would miss that precision; even at fixed corrections one cannot simply cite a GRH prime estimate or INTERSECT (1) for the untwisted comparison.

For the single convention, `χ(n_s)=χ(P)χ(k)` and the centered prime weight separates into a prime-minus-rough term and a `χ(k)`-twisted prime term. In particular there is **no e-dependent twist of the distinguished prime**. Even with the anchor, take `χ(Pq)χ(k)`; the price is the extra test `λ_e(q)=1`. Writing `mk=u n_s`, `mk+u−s=s n_u=a′ h′` with `a′` the product of the u-side band primes, these comparisons suggest SIEVE §2.1 with the mask of INTERSECT §1. Neither input alone supplies (SM):

* One needs the split tests at the marked factors of **both** labels for coefficients selected from c. The n-hit classes in `mk` are `0,−(u−s)` at medium primes, excluded by INTERSECT (1). REGISTER (1) allows the second class but not the first or arbitrary joint `(m,C)` dependence: `m mod r` need not give `D mod r` for individual `D|m`. One also needs to account for the band primes themselves. A mask on c and F alone does not insert these joint tests.
* Without the anchor `m=uP` is at most `exp(O(w L/exp(w^.98)))`, below the determinant length floor in INTERSECT (1). Merely shrinking that floor in the statement loses its §5 transfer check: the union of the extra primes along a path costs `O(B log max M)` in the log with `B≈10⁸ R_* w`, `R_*=⌈exp(w^.86)⌉` the trace parameter. The resulting budget `10⁸R_*w L/exp(w^.98)` exceeds even the upper bound for `log m` on the dyads used, not just `log A` in §5. The anchor makes both lengths fit **INTERSECT (1)**, not SIEVE §2.1 (both lengths there at least `z^{1/6}`, with rough short variable and comparison on the long α side). Here §5 puts the comparison on the long rough β side and removes the **unmasked** length issue. With an anchor, on the u side one then needs the split symbol at a specific large factor `q′|h′/s`; it is not determined by the product bit and the medium tests, since there are now **two** primes left.
* Arbitrary `γ_{h′}` depending on the c-hit list is not an innocuous extension of Cauchy in `h′`. In fact any hit `r|c` above `4Y` (Y the band-product dyad, `a′≤4Y`) determines `a′` uniquely given `h′`, by `a′h′≡−s mod r` since `n_u=4cu−1`. Thus this dependence could read the supposedly eliminated variable. The required structured split masks are much more specific.

These objections concern the earlier masked transfer through Lemma 35. They do not apply to INTERSECT §§6–10's separate raw shear proof of (FR): that argument controls the arithmetic graph before averaging over the long coordinate, and never gives γ access to the register. No independence of the residual signs is assumed.

## 5. Unmasked comparison even when P is short

Use variables local to §§5–6. Write `x=MN′`, `p^.049≤x≤p^.051`, `l=log x`, and take

    A=exp(L/exp(3w^.98)),     A≤M≤exp(L/exp(.5w^.98)),    0<|ν|≤L.

Here M is the length of the **short** variable m, not the set of primes. Write `𝒜` for products of one prime from each of the K bands in §1, `V_i` for the individual reciprocal prime sums and `ψ₀` for Hughes's smooth dyadic partition. Use dyads Y with some `a∈𝒜∩[Y,4Y]`. For arbitrary 1-bounded `α_m,ξ(a)` and `m∈(M,2M], k∈(N′,2N′]` put

    Q_Y(α,ξ)=(∏ V_i^−2) ∑_{h′≥1} |∑_{mk+ν=ah′, a∈𝒜} ξ(a) ψ₀(a/Y) α_m β_k|².

On an interval and one **unit** class mod `d₀′≤L^10`, take β equal to `k^{−σ+iτ}/L` times either

    P₁(k)−Λ_Z(k),          χ(k) P₁(k),      Λ_Z(k)=c_Z 1[P⁻(k)>Z],

and zero off these restrictions, `0≤σ≤1, |τ|≤x⁵`, `Z=X^{1/w²}` as in §1. Both β are 1-bounded for large p. Then uniformly

    Q_Y(α,ξ) ≪ x Y L^−5000.                                         (4)

**Minor arcs.** Use Hughes pp. 30–36 through (8.12) as in INTERSECT §2, with its parameters `J=⌊exp(w^.8)⌋, R_*=⌈exp(w^.86)⌉, U=L^300, T=U^1000` and `w_i,K` as here. The proof before the major arcs uses just the size bounds and roughness of β: `Z>exp(l^.95)` eventually, including for the rough term. For arbitrary ξ keep the two factors `ξ(a) conjugate(ξ(b))` in both edge kernels with `σ=1` in Hughes (8.3), by REGISTER §2: in the ordered clean block they multiply the columns and rows by contractions; all dirty-sector bounds are absolute. No multiplicative factorization of ξ is used.

Here is the change for the new lengths. Both `d₀ Y M,N′` in Hughes Lemma 35 are at least A (`d₀` here denotes the auxiliary list dyad). Use cube side `A^−1/2000`. The joint modulus of **band** primes in the trace, total absolute path mass, number of boundary pieces and the derivative bounds in WIDE §2.2 all have logs `o(log A)`: in those counts `log Y≤exp(w^.75)`, `log d₀≪J exp(w^.75)`, so even `O(R_* K(J+1)(exp(w^.75)+log(J+1))+R_* log(U R_* d₀Y))=exp(O(w^.86))`. In particular `log A=exp(w−3w^.98)` needs `w>3^50` just for a positive inner exponent, not a sufficient onset. Thus the normalized transfer errors after path costs are `≪A^−1/3000` by Lemma 35 (interior `A^{−1/100+3/2000+o(1)}`, boundary `A^{−1/2000+o(1)}`). This is negligible against `U^{−1900 R_*}`. The model moment estimates, single-edge bad-state bound and passage from trace to pairing are unchanged from INTERSECT §2: in particular `log(d₀Y)+K(J+1)w=o(R_*)`. Thus the minor-arc bound `≪xY U^−940` in WIDE §2.2 applies. This argument does **not** insert any additional sieve primes in Lemma 35.

**Major arcs.** Keep WIDE §§2.3,7 and Hughes (8.13)–(8.15); `q≤UT` is an arc denominator and `s₀|q^∞` a part of m supported on its primes. The normalized factors are `B_λ(t), M_α^{(s₀)}(t), N_β(t)` there, including the arc characters. In particular `|M_α^{(s₀)}|≪1/s₀`, `|B_λ|≪1`, and (8.14) holds with constants bounded by a fixed log power, regardless of the M-length. The tails of (8.13) cost arbitrary inverse log powers times `(s₀s′₀)^−1/2` as in WIDE §2.3. On the central interval `|t|≤2x T U³` we show for each fixed H that

    ∫ |B_λ M_α^{(s₀)} N_β|² dt ≪_H L^−H /s₀.                       (5)

By WIDE §7 (7), the set there with `|B_λ|>L^−H′` has measure `x^{o(1)}` for each fixed H′. The high-moment proof still works: `j=⌊log(x²)/log(4Y)⌋`, the product multiplicity is at most `(j!)^K` independently of ξ, and `log Y+j(Kw+H′w)=o(log x)` since `log Y≫exp(w^.7)`. Off this set (8.14) suffices with H′ large in terms of H. Any term of `N_β` bounded uniformly by `x^−.1` suffices on the set. The χ-twisted prime case has that bound by CORREL §2.2, projecting the unit class by characters: `qd₀′<p` retains ramification at p. The shift of height by τ and the weight `k^−σ` cost at most log powers by twisted Perron and partial summation, not a factor of τ.

For the prime-minus-rough case, the Rankin tail bound alone in **sup norm** is not enough on this exceptional set. Instead expand `Λ_Z(k)` as `c_Z ∑_{e|k,P⁺(e)≤Z} μ(e)` and truncate at `e≤x^.01`. The part removed has negligible **product mean square** on the whole central interval. Indeed for any `1≤H₀≤4x` the number of integers `j≤H₀` having a divisor `e>x^.01, P⁺(e)≤Z` is

    ≤ H₀ x^{−.01/log Z} ∏_{r≤Z prime}(1−r^{−1+1/log Z})^−1
    ≪ H₀ exp(−c w²)

for some absolute `c>0`, by Mertens. Thus in `M_α^{(s₀)} N_{tail}` the coefficient at `s₀ j≤4x` vanishes unless j has such a divisor and is `≪τ(j)²/x` (τ here is the divisor function). By Cauchy and `∑_{j≤H₀} τ(j)^8≪H₀ L^{255}`, the sum of squared coefficients is `≪exp(−c′ w²)/(s₀ x)` for some `c′>0`. The mean value theorem for Dirichlet polynomials costs `O(4xTU³+4x)` on this central interval, proving the claim. Thus we can treat the truncated term globally on or off the exceptional set.

For the truncated comparison project the original class and combine with the arc character, giving characters modulo `d=[q,d₀′]`. For any such character ψ, on the common k-interval I the prime sum before normalization has main term `1[ψ principal] ∫_I y^{−σ+i(t+τ)}dy` and error `O((N′)^.75 L^{O(1)})` by GRH. For multiples of e, `(e,d)=1`, the analogous unweighted sum (no prime condition) has main term `1[ψ principal] φ(d)/(d e) ∫_I y^{−σ+i(t+τ)}dy` and error `O((N′/e)^.75 x^{o(1)})`, uniformly. These are precisely the two Perron estimates in SIEVE §2.1 (4): half-integer endpoints and height `x^9`, move to `3/4`, using the logarithmic derivative for prime powers and GRH Lindelöf for the Dirichlet L-function off its possible pole; remove prime powers and use partial summation for the real power. For the multiples write `k=e j` before Perron and shift the endpoints of `I/e` to half-integers retaining the same integers, costing `O(1)` in the main integral per e. The height covers `|t+τ|≤2xTU³+x⁵`. The errors after summing and normalizing by `L N′` are `≪x^−.1` since `N′=x^{1−o(1)}`.

The full principal coefficient for the rough term is

    c_Z (φ(d)/d) ∑_{(e,d)=1, P⁺(e)≤Z} μ(e)/e = 1,

because every prime of d is below Z. Its truncation changes this by `≪exp(−c′′w²)` by the same Rankin estimate. This remaining mismatch times `(N′)^−1 ∫_I y^{−σ+i(t+τ)}dy` is negligible in (5) since the last factor is `≪(1+|t+τ|)^−1`, uniformly in I. This proves (5), also for the conjugate copy. Cauchy in (8.13) now pays for all fixed log powers of the arcs, characters and λ lengths, using `∑_{s₀|q^∞}s₀^−1/2≤τ(q)²`. This proves (4). ∎

**Strength check (Assessment).** The minor-arc argument used only bounded rough β; on the major arcs the principal term would not cancel for `Λ_Z` alone, nor would the twist give the needed saving for a principal square character. Pairing (4) with a prime indicator on h′ tests linked prime pairs averaged over subpower dilation families. One should expect parity-sensitive prime-pair strength, but (4) is a comparison to a rough model, **not** a Hardy–Littlewood asymptotic asserted here. It relies on the imposed band factorization of the shifted variable, not a uniform saving for every multiplicative function as in the obstruction of Hughes Prop. 4, and on the short-M adaptation of his unrefereed minor arcs.

## 6. Exact frozen-row interface

Take distinct `s,u∈𝒮`, `ν=u−s`, `x≍Xsu`, and use §5. In this section 𝓜 denotes the medium set of §1. Observe the following lists on `t=mk=4su c−u` at primes of 𝓜, also for rational `c=(t+u)/(4su)`:

* C consists of the hits of `c=0` or `c²+4pg=0`; these are at most three classes avoiding `0,−ν` in t by §1.
* W consists of the hits of `t=−ν`, i.e. `r|n_u`.

Use a coefficient `α_m(C) ξ_a(C,W)` with each function bounded by one, and β as in §5. Write `Q_Y^obs` for the Cauchy square of §5 with this replacement. Define the synthetic law as in REGISTER §3: choose W independently at each r with probability `1/r`; given W draw C by taking t uniform outside `−ν` at every r not in W, and no C-hit at W. On a copied edge use the **same W**, two independent C lists conditional on W. Define

    Q_Y^mean = 𝔼_W (∏ V_i^−2) ∑_{h′≥1}
        |𝔼_{C|W} ∑_{mk+ν=ah′} α_m(C) ξ_a(C,W) ψ₀(a/Y) β_k|² .

Here the expectation inside the square uses one synthetic C for the sum, independent of all the variables of summation. Jensen and (4) yield `Q_Y^mean≪xY L^−5000`, since each fixed C,W gives an ordinary α and an arbitrary weight on a. The required centered estimate is

    Q_Y^obs − Q_Y^mean ≪ xY L^−1000.                                 (FR)

Require this uniformly in distinct s,u and the indicated ν, all §5 dyads M,N′,Y and ranges, all 1-bounded functions `α_m(C), ξ_a(C,W)`, both β choices, their interval, unit class and modulus, `0≤σ≤1, |τ|≤x⁵`. This includes the m-class modulo `4su`, Perron twists of m, all cells and both correction indices. Since `0≤Q_Y^mean≪xY L^−5000`, (FR) is equivalent to `Q_Y^obs≪xY L^−1000`; centering describes a proof strategy, not a weaker fluctuation hypothesis. Only an upper bound is needed. This is a stronger sufficient input for (SM), not a converse.

**Later proof at INTERSECT `1b266c1ea` §6 (9), corollary.** Expand the squares using the product of the two indicated coefficients (second conjugated) as the raw-edge function and the conjugate β on the second copy. The lengths coincide and `log Z>(log x)^.95` eventually. The independent-record mean there differs from our conditional mean by `O(1/r²)` in variation per prime (a W hit suppresses C and C′ only at conditional cost `O(1/r)`; otherwise each class probability changes by `1/(r−1)−1/r`). The sum of these errors against the absolute raw mass `≪xY L⁴` is negligible. Thus (9) gives (FR), without any unmasked mean estimate as input. This is the new route past §4, not an invocation of INTERSECT §1.

**Local motivation only (not used in §7).** To see why this is the relevant mean, freeze the upper row `(U,C₀)` of the root matrix of Hughes Lemma 31. The second row varies by adding an integer multiple j of this upper row. For positions `P,Q` on a raw edge with respective upper coordinates `P₁=Dbm, Q₁=Dam′` in Hughes notation, `t=P₁Q₂/(Db)`, `t′=Q₁P₂/(Da)` satisfy `b(t+ν)=a(t′+ν)`. Since D,a,b here are products of band primes, `r∤Dab` at each medium prime r. Modulo r the coefficient of j in t is `P₁Q₁/(Db)`. Thus where both upper coordinates are units t is uniform for uniform j. The only possible simultaneous ordinary C-hits require `b(C₁+ν)=a(C₂+ν)` modulo r, with the C's now denoting marked t-classes. Away from these coincidences the joint law differs from the synthetic law by `O(1/r²)` in variation: W is shared exactly and conditional on no W there are disjoint C-hits. At a nonunit upper coordinate one of t,t′ is zero, so both are fixed. Outside the analogous coincidences allowing `0` on one side, all hits are then absent; the cost `O(1/r)` sums to `O(L^{1−10⁹})` over `r|P₁Q₁` at actual positive positions of polynomial size. The exceptional coincidences and passage through paths are part of (FR), **not** bounded just by this local calculation.

## 7. Deduction of (SM) from (FR), single convention

Fix a cell and two subset indices, one for each label. Expand the two sums in (SM) at these indices. Split each label's `E` into an unsigned comparison `P₁(k)−Λ_Z(k)` and a twisted term `−χ(n_s)P₁(k)`, divided by `c_Z` and multiplied by its small tests. On the s side write `m=uP` with P the product in §1; take `k=n_s/P`. Require `m/u` to consist of exactly the prescribed distinct primes with the upper-subinterval test. Requiring k to be Z-rough now enforces **all** the avoidance, no repetitions included. There is only one possible factorization, and it has

    exp(L/exp(2w^.98))≤m≤L exp(O(w L/exp(w^.98))).

Consequently every dyadic length meeting it satisfies §5. On each unit class of k modulo `4su` require the corresponding class of m from `mk≡−u mod 4su`; this enforces integral c in `(mk+u)/(4su)` and `u|m`. The residues of k are units by roughness. The split tests at the factors of `m/u` and the cell condition are in `α_m(C)`; the s-side index determines its product e from C alone. The twisted term puts `−χ(m/u)` there and `χ(k)` in β. Thus the two β's are precisely those of §5, paying `L/c_Z` externally.

On the u side put `s n_u=a h′` with a the product of the K band primes; require `s|h′`. In `h′/s` require no band primes, exactly the prescribed m-count of distinct medium primes to exponent one with the upper-subinterval test, and no other primes through Z. The giant cofactor is determined by `h′/s` alone, after dividing by its medium part. The prime or rough weight there and `χ(h′/s)` if needed belong to an ordinary `γ(h′)` independent of the registers. This factorization too is unique. The split tests at the primes of a and at all medium primes of `h′/s` go into `ξ_a(C,W)` using the u-side index and the list W: the latter is exactly the medium support of `n_u`, since `r∤s a` on 𝓜. Include `−χ(a)` here for the twisted term. Off Φ take zero, and evaluate all synthetic tests as bounded functions even on impossible combinations. No access to W by γ is required.

Split m,k into dyads and insert the smooth a-partition. The sharp interval cut on mk from `c∈V` separates by the truncated Perron argument of CORREL §3 (half-integer endpoints, height `x⁴`, line `1/log x`, coefficient mass `O(log x)`, multiplying each of m,k by its corresponding complex power). The integrand has the allowed α,β up to bounded scalars. The sharp-cut error per box is `O(x^−2 L^{O(1)})` since there are `O(x)` pairs, bounded log-power coefficients and at most one allowed a for each. At fixed data Cauchy in `h′≪x/Y` costs `O((x/Y)^{1/2})` times the square root of the observed square up to `L^{o(1)}`. By (FR) and (4) this is `≪x L^{−499}` before the external factors. Even allowing `L^{30}` for dyads, classes, Perron, normalizations, indices (`R²≤L²`) and conversion by `x/|V|≪L²` gives `|𝔼 1_Φ E_s E_u|≪L^−100`. This proves (SM), hence (B), subject to (FR). ∎
