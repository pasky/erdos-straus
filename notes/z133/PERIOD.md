# PERIOD — hybrid sums over marked CM sets at one integer

## §0

Result: An exact signed sum of `P_q f_q` over marked CM sets detects integral Type II witnesses; relative to Lean-checked Dirichlet GRH, on certain d=1 bands the projection through principal indices `p^.04` gives an explicit positive main term at every sufficiently large prime `p≡1 (4)`, but the remaining indices cancel it up to `O(p^(−.009))` on a density-one set of these primes in the log-thin test (§9.1).

Label: PROVED (elementary §§1–3,5–7 including Poisson; §8 relative to BV, BT, Siegel–Walfisz, Mertens and PNT; §9 relative to Dirichlet GRH, explicit formula and Mertens, §9.1 also BT and PNT); Assessment for the spectral implications. Dirichlet GRH: external Lean checks as cited in §9, unrefereed, deduction not formalized.

Scope: The identities and (4), (7), (9), (10) keep p fixed; the falsifiers §§8,9.1 average over p. Their CM points sit high in a cusp: at hits in §8, `k=e≪(log log X)^(1/4)`, `a≍p^(1/4)`; even the power shifts of §9 are small compared with `√p`. They do not test bulk windows `e≍√p`. These are congruence-marked sets, not a toric-period formula for L-values. The sharp `H^(1/2+o(1))` auxiliary modulus × transverse frequency scale of §3 concerns a universal one-sided **scalar** test with positive counting-measure mass and polynomial budgets, not arithmetic minorants valid only on the actual CM set. No ES positivity or new lower tail proved.

Review: cross-lab Opus, all ACCEPT-WITH-FIXES (pre-fix pins, no separate review of the edits below).

* [A](../../data/z133/xreview/REVIEW_PERIOD_OPUS.md) `636e0c98e` on `a22b91b54`: §§1–3 by hand, (2) at five H, bounded matrix/Type II and square checks, §4 F4 controls and (3) at nine prime/parameter pairs; no spectral estimates.
* [B](../../data/z133/xreview/REVIEW_PERIOD_OPUSB.md) `cd02604db` on `a22b91b54..7e13fd711`: §§5–8 by hand (P, (6), (7), Z), sampled local orbits at 2,3,5, complete local averages in selected cases at 2,3 and numerical taper checks. See report §2 for ranges and exclusions.
* [C](../../data/z133/xreview/REVIEW_PERIOD_OPUSC.md) `06601b17f` on `7e13fd711..d2e78d6e8`: §§9–9.1 including the S-variant, L and the two aggregates by hand, taking P as input; sampled local means and the e-sum residue at two primes and 13 M (numerical check of the coefficient, not in P's parameter range). No end-to-end numerical check of (4), Lean audit or priority claim.

Triage: BARRIER-SCOPED / NULL for ES.

STATUS delta: none.

The geometry is that of [POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §§1–2,4,8–9 and [z90 BRIDGE](../z90/BRIDGE.md) §§1–3. The new step tried against B3/B6 is to stay at one discriminant per d and pay for much less archimedean resolution by summing **different** congruence covers, without thickening the p variable. Formula (2) is the Duke–Friedlander–Iwaniec δ-identity, not new. The contributions here are its transfer to the marked sets on `Γ(4cdq)`, a hybrid one-sided optimality lemma, and the projection calculations and tests below. External priority unchecked. Only integral witnesses survive the signed sum. No statement about GLN is assumed; in particular this is not an application of an eigenvalue bound in place of a microscopic equidistribution theorem.

## 1. Transfer and the marked residual

Take n odd positive (the application is a prime `p≡1 (4)`), c,d positive integers, `D=dn`, `Y=√(n/d)`. Use positive definite, primitive integral **matrices**

    Q = [A B; B C],     AC−B²=D,     A≡−1 (4cd),    B≡0 (2d).

Primitivity means `gcd(A,B,C)=1`. We have `d|C`; define the integer

    r(Q) = (2cB−A−1)/(4cd) = B/(2d) − (A+1)/(4cd).                 (1)

**Before any averaging**, `r=0` is an ordered Type II witness in the unnormalized parametrization. Put `a=B/(2d)=(A+1)/(4cd)>0`, `e=C/d`, `b=ce−a`. Then `Ae=n+4da²`, `4dab=n+e`, so `b>0`, `a+b=ce`. Thus

    k=e,     x=dab=(n+k)/4,       4/n = 1/x + 1/(n c d a) + 1/(n c d b).

All three denominators are integral; no incoming descent hypothesis is needed. For `n≠2` the level is direct: `k≤a+b≤2ab` gives `k≤n`, with equality only if `d=a=b=c=1`, `n=2`; hence `x<n`. Conversely a positive `4abcd=a+b+nc` gives the matrix just displayed, primitive since `2cB=A+1`. Summing unrestricted c,d counts unnormalized ordered quadruples; `g=gcd(a,c)` divides b, and dividing a,b,c by g and multiplying d by `g²` is the usual normalization, with at most `τ(d_normalized)` preimages per normalized tuple. We do not require primitivity of the tuple. The moving divisor in B2 is still `A | 4c²dn+1`, `A≡−1 (4cd)`.

**F1 already in the marked packet, not only after projection.** `χ_{−4d}(A)=(−d/A)=−1` by the congruence (Kronecker character modulo `4d`). For odd `n=m²`, any prime `ℓ|A` is odd and prime to d. If `(−d/ℓ)=−1`, then `v_ℓ(B²+dm²)=2 min(v_ℓ(B),v_ℓ(m))` (no cancellation in the tie). As `ℓ|A` this forces `ℓ|B`, hence `ℓ∤C` by primitivity, so `v_ℓ(A)` is even. This contradicts the character. In particular there is no square-packet main term to rescue. For a prime p, if `p∤A`, one has `(p/A)=−1` from `B²≡−dp (A)`. At a hit coprimality is automatic, but we have not inserted a level p to impose it off the hit.

**Moving the width.** On `z_Q=(−B+i√D)/A=x_0+iy`, use coordinates `t=log y`, `u=(x_0+1/(2c))/y`; the hyperbolic area is `du dt`. Then

    r(Q)=r_c(z_Q),    r_c(z)=−Yu/2−1/(4cd).

The analytic shell scale in u is now `1/Y` rather than `1/(c√D)`, because we have already imposed `A≡−1 (4cd)`. This is not a free gain: it changes the packet and the covering group. The power gain over **that** archimedean frequency Y below costs varying auxiliary levels.

## 2. A signed sum with exact one-sided support

Take `H=max(16,Y)`, `T=√H`. Let `w≥0` be smooth supported in `(1,2)` with positive integral and `Z=Σ_{j≥1} w(j/T) ≍ T` for large H (take w positive on `[5/4,7/4]` to ensure positivity even at `T≥4`). Let `Φ` be smooth supported in `(−1,1)`, `Φ(0)=1`. For **every** integral r,

    1_{r=0} = (1/Z) Σ_{1≤q≤2T, q|r} Ψ_q(r/H),
    Ψ_q(s) = Φ(s) [w(q/T) − w(|s|T/q)].                           (2)

This is the rescaled Duke–Friedlander–Iwaniec δ-symbol identity (*Invent. Math.* 112, 1993; see also Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, *J. reine angew. Math.* 481, 1996). For nonzero r in the support, the second sum cancels the first by `q↔|r|/q`; for zero only the first remains. Thus even the sign of a surviving contribution is exact after summing q. For each q the s-derivatives of order j are `≪_j V_q^j`, `V_q=max(1,T/q)`; the support has length `O(1/V_q)` and the L² norm is `O(V_q^(−1/2))`. In particular `q V_q ≤ 2T`.

Here is the sum over marked CM sets precisely, so neither the class of the split vector nor a missing marking is implicit. We do not decompose the marks into ray-class characters or invoke Waldspurger. Use any nonnegative `W∈C_c^∞(ℝ)` in the t coordinate, fixing a height band. Set `L_q=4cdq`, `Γ=Γ(L_q)` projected to `PSL₂(ℤ)`. In the set of matrices in §1 satisfying `q|r(Q)`, take one representative of every Γ-orbit under change of basis. Call this finite list `𝒞_q`; finiteness follows from binary reduction and finite index. The conditions are invariant because the matrix entries are fixed modulo `L_q` and primitivity is invariant. For a seed f on ℍ set

    P_q f(z)=Σ_{γ∈Γ} f(γ z),      ℒ_q(f)=Σ_{Q∈𝒞_q} P_q f(z_Q).

Each term is a CM evaluation on a congruence cover (a marked packet, not asserted to be a full class group). The compact seeds here give locally finite sums. The roots transform by the inverse Möbius map; `Γ(L_q)` has trivial stabilizers in ℍ (an elliptic nonidentity lift has trace `0,±1`, impossible modulo `L_q≥4`). Conversely equal roots with the same determinant and positive sheet have identical matrices. Hence unfolding counts **each actual matrix once**. For `f_q(z)=W(t) Ψ_q(r_c(z)/H)`, the geometric identity is

    (1/Z) Σ_{q≤2T} ℒ_q(f_q) = Σ_{Q in §1, r(Q)=0} W(log Im z_Q).      (3)

The RHS is nonnegative, and strict positivity pays at n. No condition on `q` being coprime to the discriminant. These auxiliary levels and the bases on each cover are the only summations besides the freely chosen c,d and height bands. For large Y the u derivatives have the bounds above, with t derivatives costing only W. For example `y∂_{x_0}=∂_u`, `y∂_y=∂_t−u∂_u`, so in the bounded u range the same derivative accounting works in the hyperbolic frame **on the seed**. This says nothing for free about lags of t, packet size, overlap in the periodization or level loss. The family has `L_q V_q ≪ cd√H`, not an estimate of the analytic conductor of any unspecified L-function.

## 3. Sharp scalar barrier, including one-sided minorants

Can one instead use arbitrary residue weights at each auxiliary modulus, with both very small levels and very smooth tests? The following estimate does not need them to be positive, nor to give equality (2).

**Lemma.** For a growing H write `F(r)=Σ_j F_j(r/H) e(a_j r/q_j)` for integers r, `e(t)=exp(2πit)`, with positive integers `q_j`, integral `a_j`, smooth profiles supported in `[−1,1]`, `V_j≥1`. For each fixed k suppose

    Σ_j ||F_j^(k)||_∞ V_j^(−k) ≪_k H^B

with the **same fixed B** for all k. Suppose F is real, `F(r)≤0` for all `r≠0`, and `Σ_r F(r)≥H^(−B)` (increase B if needed). Then for every fixed ε>0 and sufficiently large H,

    (max q_j)(max V_j)>H^(1−ε),    hence max_j q_j V_j>H^((1−ε)/2).

**Proof.** Write `M=max q_j`, `V=max V_j`. At every real ξ,

    Re Σ_r F(r)e(−ξr) ≥ Σ_r F(r),

since each nonzero coefficient is nonpositive. But `ξ=1/(2M)` has circle distance at least `1/(2M)` from all `a_j/q_j`. Summing by differences k times gives an upper bound for the absolute value of `O_k(H^(1+B) (MV/H)^k)`: the k-th difference of a sampled profile has size at most `H^(−k)||F_j^(k)||_∞`, over `O_k(H)` terms, and each summation costs `O(M)`. For `MV≤H^(1−ε)` take fixed `k>(1+2B)/ε`, a contradiction. Both M and V are at most `max_j q_j V_j`. ∎

For a growing `H≤Y`, expressing this in u-frequency units `Ω_j=YV_j/H` gives `(max q_j)(max Ω_j)≥Y^(1−ε)` and `max_j q_jΩ_j≥Y^(1/2−ε)`. Thus shrinking H does not evade the barrier. This is the same point-mass uncertainty principle as [Z53_HYPKLOOST](../../Z53_HYPKLOOST.md) Thms B(b), C(b); the distinction here is the hybrid modulus × real smoothness form at fixed p on the per-matrix residual r. No priority claim.

Formula (2), expanding each divisibility test by all additive characters, attains the two scales up to constants. The sharpness is for the **auxiliary** levels, not the baseline mark `4cd`. This restricts a method of moving analytic complexity, not a proof via the actual spectrum: the true local distribution of r need not be counting measure. Nor does it rule out a signed test with nonpositive counting-measure mean and positive correlations with that distribution.

## 4. Screens and missing input

* F1: see §1. At `p=m²+j` merely having a small j gives no positivity. The congruence `B²≡−d(m²+j) (A)` is retained, not replaced by a squarefree mean.
* F2: the output uses 4 in (1). For numerator eight one may restrict d to be even, by absorbing the extra factor two into d; the unrestricted family is not that restriction. No claim at `8/131,8/241`, nor for the even subfamily at the zeros in `FRONTIER.md` §4.
* F3: at the odd nonsquare `n=4545` the RHS of (3) vanishes for every c,d and band (`FRONTIER.md` §2.4, CONV-II census). So §1 alone, including the quadratic sign at coprime A, cannot give threshold-free positivity; a prime-only argument would need more. F4: at 409 the c=1 sum vanishes in every band, at 2521 the a=1 route misses, at 3361 the d=1 packet never pays. The identity requires none of those subfamily lower bounds. See `FRONTIER.md` §§2.4,4 for the restricted-family checks.
* B1–6: no fixed finite selection, small-prime cover, signed reflection, local-global step, or estimate averaged over p. The count after dividing by Z has no power multiplicity from the auxiliary q. What is missing is a lower bound for a signed sum **before** cancellation in (3), for some c,d and band or jointly over them. A matching heuristic main term or absolute bounds on individual cusp periods would not by themselves be that assertion.

**Spectral cost (Assessment, not a bound for individual bands).** For fixed c,d and height band, let N count marked matrices with `|r|<H`. With roughly uniform residuals the expected target is of order `N/H` (heuristically `1/(cd)` per unit-length band up to local factors), versus an absolute-value budget of order `N/T` in (2)–(3): on this model each lobe selects order-one divisors per matrix on average before dividing by Z. Thus one needs cancellation by a factor `T=(p/d)^(1/4)` when `H=Y`. The transverse frequency falls from Y to at most `√Y`, but the level rises from `4cd` to as much as `8cd√Y`. Compare the fixed-discriminant Weyl-sum saving `D^(1/4)` under Lindelöf *before* level and Sobolev losses ([POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §4.4). No known or conditional estimate is shown here to give the required total saving.

## 5. R2: the full low-cover contribution in a moving window

Here there is an actual calculation with (3), including cancellation between q. I use `d=1`, `p≡1 (4)` prime, `H=√p`, `T=p^(1/4)`, and fixed nonnegative smooth `U,V` supported in `(1,2)` with positive integrals. Take

    E≥1,      R=p/(E T),       W(t)=V(E exp(−t)/√p)=V(AE/p) at z_Q.

Write `𝒟` for (3) summed with weights `U(c/R)`. At a hit, `A≍p/E`, `c≍R`, `B=2a≍T`, `e=C=(p+B²)/A≍E`, so `e≡3 (4)`, `a|x=(p+e)/4`. This is a genuine subwindow (there is no immediate mismatch between the height cutoff and the claimed arithmetic). Weights can be bounded by one; in particular this is **not** a power amplification of each payment. Compare [z84 GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2,6–8,14 for the fragility of this single-field family.

For each positive integer M, project the Poincaré kernel in every summand to the part invariant by `Γ(2M)` and write `𝒟_M` for the resulting sum. Use the common cover of principal level `lcm(4cq,2M)` if necessary and **average**, not sum, over the corresponding finite deck subgroup. Thus this includes **all** archimedean modes on that subspace, not merely a cut at a Laplace eigenvalue or the contribution of the constant eigenfunction. It is an orthogonal projection by finite-group averaging; no equidistribution estimate is used.

**Geometry of this projection.** Invert the CM point: `−1/z_Q=(B+i√p)/e`. In the support below its height `√p/e≥√p/(20E)` is much larger than `2M` when `ME≤T p^(−σ)`. At fixed e each B-progression modulo `2eM` runs over the translates of one point by the horizontal period `2M` on that cover. The Poisson step in §6 keeps only the horocycle zero frequency up to a rapidly decreasing error. Thus despite the absence of an archimedean spectral cutoff, the evaluation is a cusp constant-term and local-density calculation, not control of cuspidal mass in the compact part.

**Theorem P (PROVED, elementary including Poisson summation).** Uniformly for `ME≤T p^(−σ)` with any fixed `σ>0`, put `ρ(e)=#{z mod e : z²≡−p (e)}`, `I_U=∫U(t) dt/t`. For every ε>0,

    𝒟_M = I_U Σ_{e≡3 (4)} (ρ(e)/e) V(E/e) 𝔅(M,e)
           + O_ε(p^ε ME/T).                                          (4)

The implied constants may depend on the fixed smooth functions and σ. For odd primes ℓ other than p let `χ_ℓ=(−p/ℓ)`. With `r_ℓ=1/ℓ`, `x=(p+e)/4`,

    𝔅(M,e) = ∏_{ℓ≠p} b_{ℓ,v_ℓ(M)}(e),
    b_{ℓ,0} = 1+1/[ℓ(ℓ+χ_ℓ)]    (ℓ odd),      b_{2,0}=1,
    b_{ℓ,ν} = 1                                           (ν≥1, ℓ|e),
              (1−r_ℓ) Σ_{i=0}^{ν−1} 1_{ℓ^i|x} + 1_{ℓ^ν|x}   (ν≥1, ℓ∤e).

In particular every factor is positive. At the added levels one sees the valuations of the *actual* `p+e`, not just the discriminant. Formula (4) is for each M even chosen after p; §7 also evaluates the sign of a **joint** sum of exact-level projections. This does not control their complement.

### 5.1. Unfolding the projection

Use all integral matrices of determinant p as in §1 but retaining only `A≡3 (4), B` even; call this set 𝒜. They are automatically primitive, and 𝒜 is `Γ(2)`-stable by direct substitution. In the unfolding the finite mark to average is

    1_{4cq | 2cB−A−1}.                                                 (5)

Indeed this is precisely the remaining mark of §2 on 𝒜. The projection replaces it by the probability of (5) after `Q↦gᵀ Q g`, with g uniform in the image of `Γ(2M)` modulo `4cq`. To see this directly, expand the projected kernel as an average of `P_q f_q(gz_Q)`. Each summand runs over the same list of matrices transformed by the inverse change of basis: the principal subgroup in `P_q` is normal, and the change is by a bijection on 𝒜. Inversion does not affect the averaging law. This description uses **no** assumption that the Heegner points themselves are evenly distributed.

By CRT and surjectivity of `SL₂(ℤ)` onto `SL₂(ℤ/N)` (elementary matrices over each local factor), the probabilities factor. At 2 with M odd the lifts have `A` uniform in `−1 mod 4` and B uniform even, independently. Indeed diagonalize by a shear trivial mod 2. For the resulting diagonal `A₀,C₀` both `3 mod 4`, any desired leading coefficient `3 mod 4` is achieved by a first column `(x,y)` with x odd and `y=0` or 2: choose y to match modulo 8, then take the square root of the unit `1 mod 8`. Extend to a basis trivial mod 2 and shear by an even multiple to fix B. The last entry is forced by the determinant. Thus the 2-factor of (5) is `2^(−v₂(cq))` in this case.

For `ν=v₂(M)≥1` the lifts fix A modulo `2^(ν+2)`, B modulo `2^(ν+1)` by substitution. They run uniformly over all such pairs: the diagonal matrices with upper left entry `1 mod 2^(ν+1)` realize all permitted A (squares of such units fill `1 mod 2^(ν+2)` by lifting one digit at a time); a shear changes B freely by multiples of `2^(ν+1)`. Thus, for `i=v₂(c), j=v₂(q), h=min(ν,i+j)`, the 2-factor multiplied by `2^(i+j)` is

    D₂ = 2^h 1_{2^h|c(B/2)−(A+1)/4}.

This also holds for `ν=0`.

At an odd `ℓ|cq` (so `ℓ≠p` for large p here), with `i=v_ℓ(c), j=v_ℓ(q), ν=v_ℓ(M)`, the law modulo `ℓ^(i+j)` is uniform among determinant-p matrices **agreeing with Q modulo `ℓ^min(ν,i+j)`**. At the first power with ν=0, nonsingular binary forms of prescribed determinant over the finite field are one `SL₂` orbit: diagonalize, represent a prescribed nonzero first entry by intersection of the two translated/scaled square sets (sizes `(ℓ+1)/2`), then extend the basis and shear. For each further lift the trace-zero first variation `X↦Xᵀ Q+QX` is onto the determinant tangent space by `X=Q^(−1)S/2` for a symmetric tangent S. Such infinitesimal basis changes lift in `SL₂` by the local elementary-matrix description. This proves transitivity and uniformity. Normalize each local probability by multiplying by `ℓ^(i+j)` and call it `D_ℓ`; for `i+j=0` it is 1. Thus the total probability is `(∏_{ℓ≠p} D_ℓ)/(cq)`, with the division by `cq` made only once.

### 5.2. The two finite averages

Eventually we average c in complete residue classes, and B over `B²≡−p mod e`, `B` even, modulo `2eM`, where `e=C≡3 mod 4` and `A=(p+B²)/e`. Here and below a local average over c means the uniform law including all valuations, not a unit average. If `ρ(e)=0` there is no contribution. These B laws separate by CRT (for odd `ℓ|eM` one takes B to precision `v_ℓ(e)+ν` to determine A modulo `ℓ^ν`; at 2 take `B/2 mod 2^ν` to determine `(A+1)/4 mod 2^ν`). Write `d_{ℓ,j}` for the complete mean of `D_ℓ` for fixed j. The following calculations also give the size and period controls needed in §6.

* **Odd ℓ, ν=0.** At `i≥1` the mark gives a unit `A=2cB−1`, hence `D_ℓ=1/(1+χ_ℓ/ℓ)`. The denominator uses the `ℓ²+ℓχ_ℓ` determinant-p matrices modulo ℓ (count separately `A=0`), with each lift multiplying their number by `ℓ²`. At `i=0,j≥1`, put `N=4c²p+1`. The mark gives the equation `A(4c² C−A−2)=N` modulo `ℓ^j`, with B forced. Counting by `v_ℓ(A)` gives

      D_ℓ = [(1−r_ℓ) Σ_{k=0}^{j−1} 1_{ℓ^k|N} + 1_{ℓ^j|N}] / (1+χ_ℓ/ℓ).

  For `k≥1` there are `1+χ_ℓ` roots for c modulo `ℓ^k`, all units. Including the `ℓ|c` case gives

      d_{ℓ,0}=1−χ_ℓ/[ℓ(ℓ+χ_ℓ)],    d_{ℓ,j}=b_{ℓ,0}    (j≥1).

* **Odd ℓ, ν≥1.** If `i+j≤ν` the normalized weight is `ℓ^(i+j)` times the indicator on Q. Beyond ν it is `ℓ^ν` times the mod-`ℓ^ν` indicator whenever A is a unit or `ℓ|c` (a miss at ℓ is included here): the determinant allows free A,B lifts at a unit A. The exceptional `A≡0 (ℓ)`, c unit case may depend on c modulo `ℓ^j`, but B is then a unit and `A+1` a unit. For `j>ν` its mean over **all** c is 1, by fixing each lifted matrix first and solving for c; no nonunit c contributes. This is the same mean as that of the mod-`ℓ^ν` formula. In particular for `j≥ν` the complete c-average at fixed Q is

      ℓ^k 1_{ℓ^k|A+1},      k=min(ν,v_ℓ(B)).

  If `ℓ|e`, B is a unit. Otherwise B is uniform and `ℓ^k|A+1 ⇔ ℓ^k|p+e` since `ℓ^k|B`. This gives `d_{ℓ,j}=b_{ℓ,ν}` for all `j≥ν`.

  For all j, `d_{ℓ,j}≪(ν+2)²` with an absolute constant. Indeed for `j<ν`, each `i≤ν−j` contributes at most `ℓ^k` to the c-average at fixed Q: solve the one linear congruence, dropping the exact valuation condition on c. The remaining i together are bounded in the same way using modulus `ℓ^ν`. Average `ℓ^k` over B to get at most `1+ν`. The same argument bounds the mean at fixed B by `O((ν+2)ℓ^k)`, and the pointwise weight for `j≤ν` by `ℓ^ν`.

* **At 2** use the displayed `D₂`. The variable `B/2` is uniform modulo `2^ν`. At `j≥ν` the c-average at fixed Q is `2^k 1_{2^k|(A+1)/4}`, with `k=min(ν,v₂(B/2))`. Since `e(A+1)/4=x+(B/2)²` and e is odd, averaging gives exactly `b_{2,ν}`. The bound `O((ν+2)²)` at smaller j follows by the same valuation split as at odd primes with `B/2` in place of B.

Consequently, for the completed mean `d(q)=∏_{ℓ≠p} d_{ℓ,v_ℓ(q)}`, write

    d(q)=Σ_{m|q} λ(m),     Σ_m λ(m)=𝔅(M,e),
    Σ_m |λ(m)| m^(1−η) ≪_η M^(1+η)           (0<η<1).               (6)

Indeed take local differences in j (`d_{ℓ,0}` as the zeroth coefficient); away from M only the first difference can be nonzero, of size `O(ℓ^(−2))`. At primes of M the differences stop at ν with polynomial costs in ν, absorbed by the divisor bound. The absent p-factor has zeroth coefficient one and nothing else.

## 6. Completing the marked periods

We justify the replacement by `d(q)` and then evaluate the remaining signed sum. From the support of V and `|r|<H` one has `|B|≤3H` and `E/3≤e≤20E` for large p. The matrix in 𝒜 is now given exactly by

    e≡3 (4),   B even,   B²≡−p (e),   A=(p+B²)/e.

For fixed `c,q,e` put `s=(B/2−(A+1)/(4c))/H`, viewing B as real for integration. The coefficient from (5), apart from `1/(cq)`, depends only on B modulo `2eM` and is bounded by a fixed power of p (even the trivial `cq` suffices). The seed `V(AE/p)Ψ_q(s)` is supported in `|B|≤3H`, with derivatives of order j bounded by `O_j(T^(−j))`, since `V_q≤T`, `H=T²`, `(A+1)/c=O(T)` on support. On each admissible progression modulo `2eM` Poisson summation therefore replaces its sum by the integral divided by `2eM` with total error `O_N(p^(−N))` for any fixed N, **including** after summing all other parameters. Indeed `(2eM)/T≪p^(−σ)` and all counts and prefactors are polynomial. There are `Mρ(e)` progressions, hence a prefactor `ρ(e)/(2e)` and the finite B-average of §5.2.

For c, the factors at primes dividing qM after this B-average form a nonnegative function periodic modulo `K=[M,q]` (lcm), because the formulas in §5.2 need at most `max(ν,j)` digits. Its mean is the corresponding product of `d_{ℓ,j}`, at most `p^o(1)` by §5.2. The remaining factors on c are

    ∏_{ℓ|c, ℓ∤2Mq} (1+χ_ℓ/ℓ)^(−1) = Σ_{m|c} g(m),

with g supported on squarefree m prime to `2Mq` and `|g(m)|≪_η m^(−1+η)`. Take the p-factor as 1 since `c<p`. In the variable `c/R` the seed times U has bounded first derivative: the varying part of r and its derivative are `O(T)` while `Ψ_q` is tested at scale at least `1/T` in s. For each `m≤2R`, summing over multiples of m with the periodic factor and measure `1/c`, the elementary progression-to-integral error is `O(p^o(1) K/R)`: do this on each class modulo K and sum the **nonnegative** coefficients. The integral multiplier is its period mean divided by m. Summing with g, and bounding the tail `Σ_{m>2R}|g(m)|/m`, gives the full multiplier `d(q)` with error `O_ε(p^ε Mq/R)`. After integration over B and summing q this costs at most

    ≪_ε p^ε (H/Z) Σ_{q≤2T} q^(−1) Mq/R  ≪_ε p^ε ME/T,

using `R=T³/E`. The `e`-sum `Σ ρ(e)/e≪p^o(1)` is absorbed by taking smaller ε; `ρ(e)≤2^ω(e)` here by Hensel and `e<p`.

Finally for fixed c in the integral and fixed e use `dB=2H ds/(1−B/(ce))`. Only the increasing branch in `|B|≤3H` is used: `ce≍p/T`, and at its endpoints `|s|>1`. The other branch near `B=2ce` is excluded by V since it would require `A≍c²e≫p/E` with a power gap. Set

    G(s)=Φ(s) V(AE/p)/(1−B/(ce)),
    F(v)=[w(v) ∫ G(s)ds − ∫ G(s)w(|s|/v)ds]/v             (v>0).

The `C^j` norms of G are bounded independently of c,e,p for each fixed j, by implicit differentiation in `B/H`. Moreover `G(0)=V(E/e)+O(1/H)` since there `B≪T`. F extends smoothly from the right to 0 with uniformly bounded derivatives (substitute `s=vt`), is supported in `[0,2]`, and

    ∫_0^∞ F(v)dv=0,    F(0)=−2G(0) I_w,     I_w=∫_0^∞ w(t)dt.

The integral vanishes by Fubini with `t=|s|/v`. Thus the q-sum after pulling out `2H` is

    (1/T) Σ_m λ(m) Σ_{j≥1} F(mj/T)
       = (1/T) [ G(0) I_w 𝔅(M,e) + O_η(T^(−1+η) M^(1+η)) ].

Indeed the trapezoidal rule gives the inner sum `−F(0)/2+O(min(1,m/T))` (for large spacing just bound directly), so (6) applies. Using `Z=T I_w+O_N(T^(−N))` by Poisson gives (4), with `η` chosen small in terms of ε. ∎

In particular the positive archimedean coefficient comes from an **endpoint term after cancellation**, not the sum of absolute masses of the two lobes.

## 7. A simultaneous taper across finite conductors

A positive projection for each M is not by itself positivity of their span. Here is a joint version. For each `(c,q)` the orthogonal projections `P_M` onto `Γ(2M)`-invariants on a common principal cover satisfy `P_M P_N=P_gcd(M,N)`; the local groups are nested at each prime, by CRT. Thus the differences

    P_m^* = Σ_{M|m} μ(m/M) P_M

are mutually orthogonal projections: locally take successive differences in the nested chain, then multiply over primes. Level here refers only to the **principal congruence filtration**, not to the arithmetic conductors of newforms. Write `𝒟_m^*` for the corresponding contribution. On the original `Γ(4cq)` kernel a common cover can be taken separately for each finite sum. Let `H_j=Σ_{k≤j}1/k` and take integer `J≥1`.

**Corollary (PROVED).** For `E J²≤T p^(−σ)`, the weighted joint contribution

    𝒯_J = Σ_{m≤J} [H_{⌊J/m⌋}/H_J] 𝒟_m^*

satisfies

    𝒯_J ≥ (c₀ I_U/H_J) Σ_{e≡3 (4)} (ρ(e)/e) V(E/e)
             − O_ε(p^ε E J²/T)                                      (7)

with absolute `c₀>0`. In particular the weights on **all** principal indices m through `√J` are bounded below by an absolute positive constant.

**Proof.** The total error follows by summing (4) over divisors and m. For the main coefficient of a fixed e, put `b_j=b_{ℓ,j}` at each prime other than p. After factoring out `𝔅(1,e)≥1` the exact-level coefficients form a multiplicative function α with `α(ℓ^j)=(b_j−b_{j−1})/b_0` for `j≥1` (zero at powers of p). The numerator with the harmonic weights is

    Σ_{n≤J} γ(n),      γ(n)=Σ_{m|n} (m/n) α(m).

At 2 all `γ(2^j)=1_{2^j|x}` are nonnegative by the same recurrence below with `u=0`; powers of p are beyond J. At odd ℓ write `r_ℓ=1/ℓ`, `u=b_0−1=1/[ℓ(ℓ+χ_ℓ)]`. If `ℓ|e`, `γ(ℓ^j)=r_ℓ^(j−1)(r_ℓ−u/b_0)>0`. Otherwise, for `j≥1`,

    b_0 γ(ℓ^j) = 1_{ℓ^j|p+e} − u(1−r_ℓ)r_ℓ^(j−1).

This follows by substituting the finite sum in (4), or using `b_0 γ(ℓ^j)=b_j−b_{j−1}+r_ℓ b_0 γ(ℓ^(j−1))`. Negative prime-power entries at each prime have total absolute size at most u. Each n splits uniquely into its prime powers with positive entries and those with negative entries (omit zero terms). For every fixed positive part through J, the total possible adverse multiplier from **nonempty** negative parts is at most

    ∏_{ℓ odd}(1+1/[ℓ(ℓ−1)])−1 ≤ exp(Σ_{k≥3}1/[k(k−1)])−1 = exp(1/2)−1 < 1.

This estimate only overcounts after imposing coprimality and the cutoff. The empty negative part is present and the positive parts include 1. Hence `c₀=2−exp(1/2)` works. ∎

## 8. Positive projected sums can coexist with an empty growing window

**Theorem Z (PROVED relative to Bombieri–Vinogradov, Brun–Titchmarsh, Siegel–Walfisz and fixed-AP Mertens/PNT; ineffective).** Take primes `X<p≤2X`, `p≡1 (4)`, and `λ=log log X`. Choose V positive on `[1.1,1.6]` and take the sums of §5, §7 over `E=(4/3)^j`, `0≤j`, `E≤λ^(1/4)`, denoted by a superscript `Σ`. For a relative density tending to one of these primes, also within each fixed Mordell class,

* `𝒟^Σ=0`, i.e. **none** of the windows pays;
* `𝒟_1^Σ ≫ log log λ`, and simultaneously `𝒟_M^Σ>0` for every `M≤p^(.24)`;
* `𝒯_J^Σ ≫ (log log λ)/log(2J)` simultaneously for `1≤J≤p^(.12)`.

This is purely asymptotic: the prime set in the projected-mass proof below is empty until `log log X≥33⁴>10⁶`, already beyond any feasible numerical check of Z; this is not an onset bound. The exponents are only convenient strict inequalities. This is a falsifier of positivity transfer from the indicated projections, **not** absence of d=1 solutions at other scales. In particular it cannot be used to replace a pointwise calculation by an average over p. All pointwise formulas preceding this section keep p fixed.

**Proof: the missing divisor.** A payment in these windows would give `x=(p+e)/4=ab` where `e≡3 (4)`, `1≤e≤20λ^(1/4)` and `T/8<a<T/2`, `b≍X^(3/4)` for all sufficiently large X, by the compact supports inside `(1,2)` and `a=(A+1)/(4c)`. It suffices to rule out even such factorizations for most p. This uses the classical Erdős–Tenenbaum multiplication-table argument with the elementary Turán–Kubilius second moment, applied to shifted primes; compare Ford, *The distribution of integers with a divisor in a given interval*, Thm 6, for a fixed shift ([PARITY_AUDIT](../../PARITY_AUDIT.md) A4). The only possible novelty in this part is the **uniformity in e**; priority unchecked.

For fixed such e let `ω_0(n)` count distinct primes `ℓ≤X^(1/40)`, `ℓ∤2e`, dividing n. On primes `p≡1 (4)` the mean of `ω_0(p+e)` is `μ_e+o(1)`, `μ_e=Σ_ℓ 1/(ℓ−1)=(1+o(1))λ`, and its mean square deviation from `μ_e` is `O(λ)`. Indeed expand one and two indicators and apply Bombieri–Vinogradov at the moduli `4ℓ,4ℓℓ′` for distinct primes, all `≪X^(.05)`, with at most two ordered pairs per such product and a reduced class in every case. The diagonal costs `O(λ)`. One can take arbitrary fixed log-power saving in these summed progression errors. Primes dividing `2e` remove `o(λ)` even by their number. The expected number of these ℓ with `ℓ²|p+e` is `O(1)` by Brun–Titchmarsh. Hence off relative `O(1/λ)` exceptions we have `ω_0(p+e)≤1.2λ` and at most `.2λ` repeated small primes.

For integers `m≍Y_0` with `Y_0=X^(1/4)` or `X^(3/4)`, at most `O(Y_0/λ)` have `ω_0(m)<.8λ`: the same variance proof with densities `1/ℓ` has total rounding cost `O(X^(.05))` in the second moment sum. The prime count arising from such a bad factor m in the indicated ranges is at most

    ≪ (X/log X) Σ_{bad m} 1/φ(4m) ≪ X/(√λ log X)

by Brun–Titchmarsh applied to `p≡−e (4m)` (a nonunit class is impossible here), then Cauchy and `Σ_{m≍Y_0} (m/φ(m))²≪Y_0`. The last bound follows by expanding the Euler factors as `1+O(1/ℓ)` and counting multiples. Outside both exceptional sets a product `ab` would have `ω_0(ab)≥1.6λ−.2λ`, impossible. Summing over the allowed e still costs `o(X/log X)` primes.

**Proof: available projected mass.** Use just primes `ℓ≡3 (4)`, `11≤ℓ≤λ^(1/4)/3` for e. The windows cover these with `Σ_j V(E_j/ℓ)≫1`. On this set `ρ(ℓ)=1+(−p/ℓ)`. The weighted character sum `Σ_ℓ (−p/ℓ)/ℓ` has bounded mean square over the prescribed primes p, separately on each hard class as well: the diagonal converges and the off-diagonal main terms vanish by CRT, with negligible errors by Siegel–Walfisz at moduli `840ℓℓ′` (or `4ℓℓ′`). Thus by Mertens and Chebyshev the nonnegative weighted root sum in (4), (7) is `≫ log log λ` off a relative `o(1)` set. Every `𝔅(M,e)≥φ(M)/M≫1/log(2M)` by its factors and Mertens. Apply (4), (7), with a fixed σ and sufficiently small ε; all accumulated errors are power small uniformly in the stated ranges, with **no** union bound over levels needed. ∎

**Reading (Assessment).** Z tests positivity transfer only for the high-cusp windows of §5. It is a multiplication-table obstruction to inferring a divisor from a positive local-density prediction, not evidence about cancellation of cuspidal or Hecke spectral mass in bulk windows with `e≍√p`. The complement to the joint taper in (7) must cancel at least that much in Theorem Z. This complement includes the unretained proportion of lower modes as well as higher modes; no localization of the negative mass to newly ramified cuspidal representations is asserted. In particular (4) is not a two-sided prediction of (3). The power-size family of c near `p^(3/4)/E` has been used to take real and finite averages under the projection, not to manufacture copies of a hit.

## 9. R3: all low principal modes at power shifts, without a taper

Now sum over the actual free shifts e in a whole power band, **at prescribed p**. The resulting average of the valuation factors in (4) has a useful cancellation: its main term is independent of M, uniformly for M up to a fixed power of p subject to the size condition below. Use the same `d=1` setup as §5. In this section only, one may replace `R=p/(ET)` by `R=p/(E S)` for any `4≤S≤T`. Indeed `c≤2R<p`, the derivative bounds in §6 use only `(A+1)/c=O(T)` on support and `ce≫p/T` in the integrals, and the c completion error only improves. The true band now has `a≍S`. We can also allow U and V depending on p with every fixed-order derivative (including order zero) bounded by a fixed power of `log p` depending on the order; the errors in §§5–6 use only finitely many such bounds for fixed σ,ε and absorb the losses.

**Theorem L (PROVED relative to Dirichlet GRH, externally Lean-checked as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed, deduction not formalized; also §5 and standard Dirichlet explicit formula).** Let `χ=χ_{−4p}`, `I_V=∫ V(t)dt/t`,

    𝔅_p := ∏_{ℓ odd, ℓ≠p} (1+1/[ℓ(ℓ+χ_ℓ)]),
    𝔐_p(U,V)=(2/π²) 𝔅_p I_U I_V L(1,χ).                          (8)

Here `𝔅_p=𝔅(1,e)` and `1≤𝔅_p≤∏_{ℓ odd}(1+1/[ℓ(ℓ−1)])`. Whenever `ME≤T p^(−σ)` as in P,

    𝒟_M = 𝔐_p(U,V) + O_ε(p^ε [ME/T + E^(−1/2)]).                  (9)

For example at **every sufficiently large p** in our prime domain, for `p^.10≤E≤p^.14`, `J=⌊p^.04⌋`,

    |𝒟_1−𝔐_p(U,V)| + Σ_{2≤m≤J} |𝒟_m^*|  ≪ p^(−.009).              (10)

This controls the **entire** contribution at each principal index, after summing c,q and the height test, not absolute values inside those contributions. It is not a bound for the unprojected count. For fixed U,V as in §5 the projected sum through J is `≫1/log log p`. For example, summing over dyadic E in that range and dyadic S from `p^.10` to T gives a projected sum `≫log²p/log log p` with bounded multiplicity in the underlying weighted detector: the supports of V and U select at most one E then one S for each witness. This is a main term on a projection, not a record claim or a lower bound for Type II.

**Proof.** In (4) the ℓ-factor at `ℓ^ν||M` is a sum of a constant `1−1/ℓ`, the term `(1/ℓ) 1_{ℓ|e}`, and the terms `1_{ℓ^j|x}` for `1≤j≤ν` with coefficients `1−1/ℓ` for `j<ν`, 1 for `j=ν`. This uses `e<p` on support; the only primes in M are prime to p. Thus in expanding the product we have `p^o(1)` terms with bounded coefficients. Each term imposes `g|e` for odd squarefree g, and `e≡−p mod 4t`, where `(g,4t)=1`, `gt|M`; the latter includes `e≡3 (4)`. Extend each expanded term to all positive integers e with the same smooth weight. Use normalized character orthogonality at `4t` (the sum of absolute coefficients is one).

For a character ξ modulo `4t` the Dirichlet series of `ρ(e) ξ(e)` is

    L(s,ξ) L(s,ξχ) / L(2s,ξ²).

Indeed at an odd `ℓ≠p` the local positive-power counts are `1+χ_ℓ`; at p they are 1 for exponent one and zero above it. At each `ℓ|g` restricting to positive exponents multiplies the series by `(1+χ_ℓ)z/(1+χ_ℓ z)`, `z=ξ(ℓ)ℓ^(−s)`. Insert Mellin inversion for `V(E/e)/e` and shift the series variable to `Re s=1/2+η` for fixed small η. The integrated error per normalized character is `≪_η E^(−1/2+η) p^η` (arbitrarily small powers are meant). Indeed the denominator is bounded on inversion by absolute convergence, finite modifications cost `p^o(1)`, and Dirichlet GRH gives Lindelöf to the right of that line uniformly in conductor. For clarity, for a primitive nonprincipal character of conductor f, on a disc about `2+iv` of radius `3/2−η/2` the analytic log is `O_η(log(2f(2+|v|)))` by Borel–Carathéodory using radius `3/2−η/4`, the zero-free half-plane and the polynomial bound by summing periods. On radius `1/2` it is bounded by the Euler product. Three circles at `3/2−η` gives a strictly sublinear power of this logarithm. Principal ζ on the integration line needs only a polynomial bound in v. Imprimitive Euler factors in this strip cost at most `O_η(1)^ω(4tp)`; the Mellin transform has arbitrary fixed power decay with polylogarithmic losses. These bounds justify the shift and the claimed error, reducing η first if needed.

Only principal ξ gives a pole at 1: the p-component of `ξχ` cannot cancel. Without local restrictions except `e≡3 (4)`, the residue times the Mellin weight is

    (1/2) (1−1/2) L(1,χ) I_V / [(1−2^(−2)) ζ(2)]
      = (2/π²)L(1,χ) I_V.

To average the remaining factors at this residue, local conditions at distinct primes multiply by CRT and Euler products. For an odd `ℓ|M` the residue share on `ℓ∤e` is the reciprocal of `1+(1+χ_ℓ)/(ℓ−1)`, namely `(ℓ−1)/(ℓ+χ_ℓ)`; among units the classes are uniform by the principal character. Thus the share on `ℓ^j|x` is `ℓ^(1−j)/(ℓ+χ_ℓ)` for `j≥1`. At 2 the share on `2^j|x` is `2^(−j)`, conditional on `e≡3 (4)`. Substitution gives **mean `b_{ℓ,0}` at every depth ν**. This proves (9) by (4). Möbius inversion cancels the common term identically for `m>1`; summing the errors costs `≪_ε p^ε(E J²/T+J/√E)`, proving (10). Finally `L(1,χ)≫1/log log p` is the standard GRH lower bound: the explicit formula `Σ_{ℓ≤y}χ(ℓ)log ℓ≪√y log²(2py)` over primes allows truncation of the prime sum in `log L` at `(log p)^6` with bounded error by partial summation; apply Mertens. ∎

### 9.1. A direct high-level cancellation test

**Corollary (PROVED relative to L and Brun–Titchmarsh/PNT).** Take primes `X<p≤2X`, `p≡1 (4)`, set `E=X^(1/8), S=T`, and choose `V(v)=V₀((v−3/2) log X)` with `V₀` a fixed nonnegative smooth bump supported in `(−1,1)` with positive integral. Keep U fixed. The following holds for a relative density tending to one, also inside each Mordell class:

    𝒟=0,     Σ_{m>⌊p^.04⌋} 𝒟_m^* = −𝔐_p(U,V) + O(p^(−.009)),
    𝔐_p(U,V) ≫ 1/(log p log log p).

Here **no low modes have been left in the remainder** for this filtration. For each `(c,q)` the kernel is already invariant under `Γ(4cq)`, and its exact principal indices in §7 divide `2cq` by the local projection identities. Their full sum is the identity on that kernel. Hence (10) gives the second assertion on every miss.

Indeed at a hit `a≍X^.25` and `E/e=3/2+O(1/log X)` by `A=(p+4a²)/e`. For each such pair `a,e`, `p≡−4a²−e (4ae)` by §1, a unit class whenever a hit occurs since `4ae<p`. By Brun–Titchmarsh these possibilities cost

    ≪ (X/log X) Σ_{a,e} 1/φ(4ae) ≪ X/log²X.

The a sum of `1/φ(a)` is bounded and the e sum is `O(1/log X)`: expand `n/φ(n)=Σ_{d|n} μ²(d)/φ(d)` and count multiples on the indicated intervals. This proves the claimed scarcity. The window still has power-sized choices of both e and a; the logarithmic thinning was used only to make the exception statement density one. With fixed sufficiently small width h instead, the same proof costs `O(h X/log X)`, leaving a positive relative density of misses even with fixed smooth weights. ∎

**Aggregate consequence, with selection after p.** Keep the logarithmically thinned V. Take *all* dyadic `X^.11≤E≤X^.13`, `X^.11≤S≤X^.24`, so (10) applies. The same proof, now with `a≍S` and `4ae≪X^.37`, bounds the relative proportion of primes hitting each band by `O(1/log X)`, uniformly. Thus at almost every such p the fraction of bands with a hit is `o(1)` by Markov. On the **remaining bands**, selected using actual emptiness, the total projected main is `≫log p/log log p` and the sum over `m>⌊p^.04⌋` is its negative up to `O(p^(−.009)log²p)`. For fixed small h instead, at least half the bands are empty on a positive relative proportion of primes, with projected main on those bands `≫_h log²p/log log p`. This shows the cost of allowing arbitrary subcollections in a uniform signed estimate; it does not estimate the sum over all bands together.

**Where this leaves the one-prime problem.** A positive joint low-level term is genuinely available. Controlling the remaining principal indices **from below after adding many windows**, or bypassing them, is the missing step. Treating them as a uniformly tiny perturbation in every cell is false by §9.1. Neither a Ramanujan bound for each representation nor (10) supplies their signed sum. Undoing the projections in the present chart restores `a | (p+e)/4` with `4a²≡−p mod e` and the matching sizes: B2. I have no estimate at that last step and no ES proof.
