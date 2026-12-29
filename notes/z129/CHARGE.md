# CHARGE — a common credit ceiling by locking the Type II quotient

## §0

Result: At every sufficiently large hard prime a direct Type II level has an exact minimum debt W over both types and **all** lifts with credit ≤p^.4, yet a second direct level under the same ceiling pays the entire old price W and has debt ≤W p^(−ρ/2), ρ=10^(−10).

Label: PROVED rel. [SWAP](../z128/SWAP.md) §§1–4 with its §0 inputs (including Dirichlet GRH, external Lean check reported, unrefereed, deduction not formalized); elementary divisor bound.

Scope: A jointly chosen pair. The old level is different from SWAP's: its direct root is short but **not** a compact REMDESC state. No iteration to payment, no ordinary ES conclusion.

Review: none

Triage: NULL (partial descent only)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|SWAP needs a negative letter at p, unavailable at a square; here also the split auxiliary prime 3 mod 4 uses a nontrivial character.|
|F2 numerator eight|The square coefficient 4 and specific 4-divisibilities are used. No assertion for 8/131 or 8/241.|
|F3 composites|Primality enters the coprimality and the sign supply; no application at 4545.|
|F4 restricted|Neither ★ nor a López or single-field witness is required or produced. No prediction of a restricted hit at 409, 2521 or 3361.|

All counts fix p. No growing family of partial payments is counted as solutions. The final divisor test is still tied to the moving level.

## 1. Locking a large direct level

Take p prime in the Mordell classes. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, use SWAP (1): positive integers

    T=1 (I) or p (II),     G|x,      k|T+4G u²,
    d=(u,x/G),     credit Gd,     debt h=u/d,     price Gu.

No squarefreeness or restriction on the lift in the minimum. Debt one suffices for ES.

**Lock.** Suppose `k=(p+4U²)/t` where `t≡3 mod 4`, `U>0`, and k is integral in range. Let `D=(U,x)`, `W=U/D`. For any ceiling C satisfying

    D≤C,          1+4C²W²<k,                                        (1)

the minimum debt is exactly W, attained by `G=1,u=U`. Indeed for credit ≤C and debt ≤W we have `4Gu²=4Gd²h²≤4C²W²`; this excludes I. In II necessarily `Gu²=U²`, by congruence and size. Then `G=b²`, `bu=U`, so `bd|D` and `h=U/(bd)≥W`. In particular we need no roughness of the old x and no count of its divisors.

## 2. Paying the full old price under the same ceiling

Put `Y=p^.07`, `K=Y p^(−ρ)`, `C=p^.4`, `L=log p`. Fix an odd prime `t≡3 mod 4` with `(−p/t)=1`, `t≤L^8`. This exists by precisely the GRH log-weighted prime estimate in SWAP §2: require `(−1/t)=(p/t)=−1`, two independent signs. Prescribe W in one of the two unit root classes `p+4W²≡0 mod t`.

Apply SWAP §§3–4 taking its variable W in this class. To specify the adaptation: replace its J by t, omit the auxiliary old quadratic Z and f entirely. Alternatively **retain** the entire SWAP construction and add this one prescription, choosing our t outside its original J and coprime to its ℓ, and excluding t from B. Indeed the sign count above gives many choices after these deletions. The combined J is still bounded by an absolute power of L; increase the constant in `n=⌈C₁ log L⌉` accordingly. At the extra prime t, W is a unit. If retaining Z, do not sieve Z at this one prime; require only `t∤k` for the *recipient* by inclusion–exclusion exactly as for SWAP's f, costing `1−1/t`. This is a fixed additional factor two in the error count, all progression moduli still `≤p^{2ρ}`. The deletion for `(W,M)=1` still works since `t∤W`. No conclusion about SWAP's original old level is needed. Thus at least `K p^{−o(1)}` distinct W in `(Y,2Y]` give distinct recipient levels

    K<k=4P W V−p≤2K,     P=ℓB=p^{o(1)},

with SWAP §4 full sign rank. Here ℓ is the least nonresidue, B the product of n auxiliary primes there.

At `k₀=(p+4W²)/t` take `U=W`. Then `x₀=(p+k₀)/4` satisfies `t x₀=p(t+1)/4+W²`. As `t≪L^8`, we may and do take `t>3` and impose `(W,t+1)=1` (already true by roughness). Hence `D=1`. This is a direct level, distinct for distinct W, and (1) holds since `4C²W²≪p^.94`. It is **not** a compact start in [REMDESC](../z116/REMDESC.md) §1: a positive partner `v≡−W mod k₀` has `Wv≥W(k₀−W)>x₀`.

At the recipient, for each T choose `G|P` with `−T/G` a unit square modulo k. Choose a positive r with

    4G(PW/G)²r²≡−T mod k,      (r,V)=1,      r≤k p^{o(1)}.

Indeed start with any unit root and add multiples of k. For each prime of V not dividing k there is one forbidden index class. With s such primes, inclusion–exclusion costs ≤`2^s` in rounding and the surviving fraction is ≥`2^(−s)`, so `2·4^s=p^{o(1)}` trials suffice by the divisor bound. Set `u=(PW/G)r`; the credit is **exactly** PW, below C, and the debt is r, at most `W p^{−ρ/2}` eventually. The whole old price W divides the recipient credit. The recipient admits the compact reading in SWAP §1 as `Gu²+Guk=o(p)`.

The small recipient debt comes from its much smaller level; the argument does not force any of these r to equal 1 or any unrestricted root to divide V. It does not show that the small level can be locked in turn.
