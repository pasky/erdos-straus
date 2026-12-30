# PERIOD — a hybrid marked CM period at one integer

## §0

Result: The full Type II detector has an exact signed sum of smooth CM packet periods, exchanging the transverse shell for auxiliary levels; the maximal **auxiliary modulus × transverse frequency scale** needed to detect zero in the remaining scalar residual of length H is `H^(1/2+o(1))` in the linear class of §3.

Label: PROVED (elementary §§1–3); Assessment for the spectral implications.

Scope: One prescribed p, no p-average. The lower bound on complexity is for a universal one-sided **scalar** test with positive counting-measure mass and polynomial budgets, not for estimating the periods or for arithmetic minorants valid only on the actual CM set. No ES positivity or new lower tail proved.

Review: none.

Triage: BARRIER-SCOPED / NULL for ES.
STATUS delta: none.

The geometry is that of [POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §§1–2,4,8–9 and [z90 BRIDGE](../z90/BRIDGE.md) §§1–3. The new step tried against B3/B6 is to stay at one discriminant per d and pay for much less archimedean resolution by summing **different** congruence covers, without thickening the p variable. This is a form of the divisor-switching delta method. The signed sum has geometric support exactly on paid states. No statement about GLN is assumed; in particular this is not an application of an eigenvalue bound in place of a microscopic equidistribution theorem.

## 1. Transfer and the marked residual

Take n odd positive (the application is a prime `p≡1 (4)`), c,d positive integers, `D=dn`, `Y=√(n/d)`. Use positive definite, primitive integral **matrices**

    Q = [A B; B C],     AC−B²=D,     A≡−1 (4cd),    B≡0 (2d).

Primitivity means `gcd(A,B,C)=1`. We have `d|C`; define the integer

    r(Q) = (2cB−A−1)/(4cd) = B/(2d) − (A+1)/(4cd).                 (1)

**Before any averaging**, `r=0` is an ordered Type II witness in the unnormalized parametrization. Put `a=B/(2d)=(A+1)/(4cd)>0`, `e=C/d`, `b=ce−a`. Then `Ae=n+4da²`, `4dab=n+e`, so `b>0`, `a+b=ce`. Thus

    k=e,     x=dab=(n+k)/4,       4/n = 1/x + 1/(n c d a) + 1/(n c d b).

This is payment (debt one), not an incoming descent hypothesis. At a prime it is direct: `k≤a+b≤2ab` gives `k≤n`, with equality only if `d=a=b=c=1`, `n=2`; hence `x<n`. Conversely a positive `4abcd=a+b+nc` gives the matrix just displayed, primitive since `2cB=A+1`. Summing unrestricted c,d counts unnormalized ordered quadruples; `g=gcd(a,c)` divides b, and dividing a,b,c by g and multiplying d by `g²` is the usual normalization, with at most `τ(d_normalized)` preimages per normalized tuple. We do not require primitivity of the tuple. The moving divisor in B2 is still `A | 4c²dn+1`, `A≡−1 (4cd)`.

**F1 already in the marked packet, not only after projection.** `χ_{−4d}(A)=(−d/A)=−1` by the congruence (Kronecker character modulo `4d`). For odd `n=m²`, any prime `ℓ|A` is odd and prime to d. If `(−d/ℓ)=−1`, then `v_ℓ(B²+dm²)=2 min(v_ℓ(B),v_ℓ(m))` (no cancellation in the tie). As `ℓ|A` this forces `ℓ|B`, hence `ℓ∤C` by primitivity, so `v_ℓ(A)` is even. This contradicts the character. In particular there is no square-packet main term to rescue. For a prime p, if `p∤A`, one has `(p/A)=−1` from `B²≡−dp (A)`. At a hit coprimality is automatic, but we have not inserted a level p to impose it off the hit.

**Moving the width.** On `z_Q=(−B+i√D)/A=x_0+iy`, use coordinates `t=log y`, `u=(x_0+1/(2c))/y`; the hyperbolic area is `du dt`. Then

    r(Q)=r_c(z_Q),    r_c(z)=−Yu/2−1/(4cd).

The analytic shell scale in u is now `1/Y` rather than `1/(c√D)`, because we have already imposed `A≡−1 (4cd)`. This is not a free gain: it changes the packet and the covering group. The power gain over **that** archimedean frequency Y below costs varying auxiliary levels.

## 2. A signed sum with exact one-sided support

Take `H=max(16,Y)`, `T=√H`. Let `w≥0` be smooth supported in `(1,2)` with positive integral and `Z=Σ_{j≥1} w(j/T) ≍ T` for large H (take w positive on `[5/4,7/4]` to ensure positivity even at `T≥4`). Let `Φ` be smooth supported in `(−1,1)`, `Φ(0)=1`. For **every** integral r,

    1_{r=0} = (1/Z) Σ_{1≤q≤2T, q|r} Ψ_q(r/H),
    Ψ_q(s) = Φ(s) [w(q/T) − w(|s|T/q)].                           (2)

For nonzero r in the support, the second sum cancels the first by `q↔|r|/q`; for zero only the first remains. Thus even the sign of a surviving contribution is exact after summing q. For each q the s-derivatives of order j are `≪_j V_q^j`, `V_q=max(1,T/q)`; the support has length `O(1/V_q)` and the L² norm is `O(V_q^(−1/2))`. In particular `q V_q ≤ 2T`.

Here is the classical period precisely, so neither the class of the split vector nor a missing marking is implicit. Use any nonnegative `W∈C_c^∞(ℝ)` in the t coordinate, fixing a height band. Set `L_q=4cdq`, `Γ=Γ(L_q)` projected to `PSL₂(ℤ)`. In the set of matrices in §1 satisfying `q|r(Q)`, take one representative of every Γ-orbit under change of basis. Call this finite list `𝒞_q`; finiteness follows from binary reduction and finite index. The conditions are invariant because the matrix entries are fixed modulo `L_q` and primitivity is invariant. For a seed f on ℍ set

    P_q f(z)=Σ_{γ∈Γ} f(γ z),      ℒ_q(f)=Σ_{Q∈𝒞_q} P_q f(z_Q).

Each term is a CM evaluation on a congruence cover (a marked packet, not asserted to be a full class group). The compact seeds here give locally finite sums. The roots transform by the inverse Möbius map; `Γ(L_q)` has trivial stabilizers in ℍ (an elliptic nonidentity lift has trace `0,±1`, impossible modulo `L_q≥4`). Conversely equal roots with the same determinant and positive sheet have identical matrices. Hence unfolding counts **each actual matrix once**. For `f_q(z)=W(t) Ψ_q(r_c(z)/H)`, the geometric identity is

    (1/Z) Σ_{q≤2T} ℒ_q(f_q) = Σ_{Q in §1, r(Q)=0} W(log Im z_Q).      (3)

The RHS is nonnegative, and strict positivity pays at n. No condition on `q` being coprime to the discriminant. These auxiliary levels and the bases on each cover are the only summations besides the freely chosen c,d and height bands. For large Y the u derivatives have the bounds above, with t derivatives costing only W. For example `y∂_{x_0}=∂_u`, `y∂_y=∂_t−u∂_u`, so in the bounded u range the same derivative accounting works in the hyperbolic frame **on the seed**. This says nothing for free about lags of t, packet size, overlap in the periodization or level loss. The family has `L_q V_q ≪ cd√H`, not an estimate of the analytic conductor of any unspecified L-function.

## 3. Sharp scalar barrier, including one-sided amplification

Can one instead use arbitrary residue weights at each auxiliary modulus, with both very small levels and very smooth tests? The following estimate does not need them to be positive, nor to give equality (2).

**Lemma.** For a growing H write `F(r)=Σ_j F_j(r/H) e(a_j r/q_j)` for integers r, `e(t)=exp(2πit)`, with positive integers `q_j`, integral `a_j`, smooth profiles supported in `[−1,1]`, `V_j≥1`. For each fixed k suppose

    Σ_j ||F_j^(k)||_∞ V_j^(−k) ≪_k H^B

with the **same fixed B** for all k. Suppose F is real, `F(r)≤0` for all `r≠0`, and `Σ_r F(r)≥H^(−B)` (increase B if needed). Then for every fixed ε>0 and sufficiently large H,

    (max q_j)(max V_j)>H^(1−ε),    hence max_j q_j V_j>H^((1−ε)/2).

**Proof.** Write `M=max q_j`, `V=max V_j`. At every real ξ,

    Re Σ_r F(r)e(−ξr) ≥ Σ_r F(r),

since each nonzero coefficient is nonpositive. But `ξ=1/(2M)` has circle distance at least `1/(2M)` from all `a_j/q_j`. Summing by differences k times gives an upper bound for the absolute value of `O_k(H^(1+B) (MV/H)^k)`: the k-th difference of a sampled profile has size at most `H^(−k)||F_j^(k)||_∞`, over `O_k(H)` terms, and each summation costs `O(M)`. For `MV≤H^(1−ε)` take fixed `k>(1+2B)/ε`, a contradiction. Both M and V are at most `max_j q_j V_j`. ∎

Formula (2), expanding each divisibility test by all additive characters, attains the two scales up to constants. The sharpness is for the **auxiliary** levels, not the baseline mark `4cd`. This restricts a method of moving analytic complexity, not a proof via the actual spectrum: the true local distribution of r need not be counting measure. Nor does it rule out a signed test with nonpositive counting-measure mean and positive correlations with that distribution.

## 4. Screens and missing input

* F1: see §1. At `p=m²+j` merely having a small j gives no positivity. The congruence `B²≡−d(m²+j) (A)` is retained, not replaced by a squarefree mean.
* F2: the output uses 4 in (1). For numerator eight one may restrict d to be even, by absorbing the extra factor two into d; the unrestricted family is not that restriction. No claim at `8/131,8/241`, nor for the even subfamily at the zeros in `FRONTIER.md` §4.
* F3: no positivity at composites including 4545. F4: at 409 the c=1 sum vanishes in every band, at 2521 the a=1 route misses, at 3361 the d=1 packet never pays. The identity requires none of those subfamily lower bounds. See `FRONTIER.md` §§2.4,4 for the restricted-family checks.
* B1–6: no fixed finite selection, small-prime cover, signed reflection, local-global step, or estimate averaged over p. The count after dividing by Z has no power multiplicity from the auxiliary q. What is missing is a lower bound for a signed sum **before** cancellation in (3), for some c,d and band or jointly over them. A matching heuristic main term or absolute bounds on individual cusp periods would not by themselves be that assertion.
