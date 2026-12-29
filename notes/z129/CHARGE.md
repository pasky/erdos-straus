# CHARGE — a common credit ceiling by locking the Type II quotient

## §0

Result: At every sufficiently large hard prime a direct Type II level has an exact minimum debt W over **both types, all lifts and all credits**, yet a second direct level pays the entire old price W and has debt ≤W p^(−ρ/2), ρ=10^(−10). Separately one can lock the exact unrestricted minimum at **both** ends with an `exp(c log p/log log p)` drop.

Label: §§1,3 elementary PROVED. §2 PROVED rel. [SWAP](../z128/SWAP.md) §§1–4 with its §0 inputs (including Dirichlet GRH, external Lean check reported, unrefereed, deduction not formalized); elementary divisor bound. §4 PROVED rel. [DEFECT](../z128/DEFECT.md) §3's root sampling (Dirichlet GRH as above, smooth explicit formula, PNT, Erdős–Turán and CRT).

Scope: Jointly chosen pairs. The old level is different from SWAP's: its direct root is short but **not** a compact REMDESC state. In §4 even the recipient is noncompact. No iteration to payment, no ordinary ES conclusion.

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

Apply SWAP §§3–4 taking its variable W in this class. To specify the adaptation, retain its construction and add this one prescription, choosing our t outside its original J and coprime to its ℓ, and excluding t from B. Indeed the sign count above gives many choices after these deletions. The combined J is still bounded by an absolute power of L; increase the constant in `n=⌈C₁ log L⌉` accordingly. At the extra prime t, W is a unit. Do not sieve Z at this one prime; require only `t∤k` for the *recipient* by inclusion–exclusion exactly as for SWAP's f, costing `1−1/t`. This is a fixed additional factor two in the error count, all progression moduli still `≤p^{2ρ}`. The deletion for `(W,M)=1` still works since `t∤W`. No conclusion about SWAP's original old level is needed. Thus at least `K p^{−o(1)}` distinct W in `(Y,2Y]` give distinct recipient levels

    K<k=4P W V−p≤2K,     P=ℓB=p^{o(1)},

with SWAP §4 full sign rank. Here ℓ is the least nonresidue, B the product of n auxiliary primes there.

At `k₀=(p+4W²)/t` take `U=W`. Then `x₀=(p+k₀)/4` satisfies `t x₀=p(t+1)/4+W²`. As `t≪L^8`, we may and do take `t>3` and impose `(W,t+1)=1` (already true by roughness). Hence `D=1`. This is a direct level, distinct for distinct W, and (1) holds since `4C²W²≪p^.94`. It is **not** a compact start in [REMDESC](../z116/REMDESC.md) §1: a positive partner `v≡−W mod k₀` has `Wv≥W(k₀−W)>x₀`.

At the recipient, for each T choose `G|P` with `−T/G` a unit square modulo k. Choose a positive r with

    4G(PW/G)²r²≡−T mod k,      (r,V)=1,      r≤k p^{o(1)}.

Indeed start with any unit root and add multiples of k. For each prime of V not dividing k there is one forbidden index class. With s such primes, inclusion–exclusion costs ≤`2^s` in rounding and the surviving fraction is ≥`2^(−s)`, so `2·4^s=p^{o(1)}` trials suffice by the divisor bound. Set `u=(PW/G)r`; the credit is **exactly** PW, below C, and the debt is r, at most `W p^{−ρ/2}` eventually. The whole old price W divides the recipient credit. The recipient admits the compact reading in SWAP §1 as `Gu²+Guk=o(p)`.

The small recipient debt comes from its much smaller level; the argument does not force any of these r to equal 1 or any unrestricted root to divide V. It does not show that the small level can be locked in turn.

## 3. No ceiling at all: switch from the paid divisor to its complement

The next observation is the reason for taking a **large Type II** level rather than trying to sieve the old quadratic of SWAP to a square-root threshold. It works also with nontrivial initial coefficient.

**Unrestricted lock.** Let `p=kt−4R`, `R=g U²` with g squarefree, `g|x`, `D=(U,x/g)`, `W=U/D`. Assume `W>1` and

    1+16 x²W²/k²+4R < k,       64 x²R²W⁴/k²+4R²W² < k.              (2)

Then **every** direct lift of either type, with arbitrary positive G and unrestricted credit, has debt ≥W. Moreover every minimizer is Type II with `Gu²=R`, so the minimum W is attained by `G=g,u=U`. In particular x has no ES completion: in the two-divisor criterion reduce an opposite ratio of divisors of px to `a/b` or `pa/b`, up to inversion, with `ab|x`. Then `G=x/(ab)`, `u=a` give debt one in II or I respectively; see [SCARCITY](../z128/SCARCITY.md) §1. This last assertion is about **one x**, never an ES failure at p.

*Proof.* Suppose the competing debt `h≤W`. Factor `x=Gd v`, `u=d h`, where `d=(u,x/G)` as above. Since `Gdv≡−R mod k`, the two congruences imply respectively

    II: k | v+d h²,        I: k | v−4R d h².                           (3)

For I multiply `1+4Gd²h²` by v. The right dividend is nonzero even in I, for equality would force `R|x`, contradicting `U∤x/g`. Thus either `v≥k/2` or `d≥k/(8R W²)`.

In the first case `4Gu²=4x d h²/v ≤16x²W²/k²`. By (2) I is impossible and II gives `Gu²=R`. Consequently `G=g b²`, `bu=U`, so `bd|D` and `h≥W`.

In the second case `Gv²=x v/d ≤64x²R²W⁴/k²`. Multiplying (3) by Gv gives

    II: k | Gv²−R h²,       I: k | Gv²+4R² h².

By (2) only `Gv²=R h²` could work. But then `G=g b²`, `b v=U h`, so `U|x/g=b²d v`, again impossible. This proves the claim. ∎

Condition (2) holds at the §2 old level: `t=p^{o(1)}`, `R=W²=p^{.14+o(1)}`, so the larger left side is at most `p^{.56+o(1)}`. Thus the comparison in §2 holds without a ceiling on **either** side. This also shows what was paid for the lock. The old level is too large to contain any compact Type II state at all: such a sorted state has `u≤√x<k₀/2`, `v≥k₀−u>k₀/2`, hence `Gu≤2x/k₀=p^{o(1)}<W` (here x is the old denominator, v the positive partner).

## 4. A drop between two locked minima

There is a different transfer with both endpoints satisfying (2). In this construction the second level does not need to be smaller than the old *debt*. Take `L=log p`, `J=⌊L/(400 log L)⌋`. For some `H,b=p^{.05+o(1)}` with `b/H≤exp(−.0008 J)` the two direct levels and their exact unrestricted `(credit of exhibited minimizer, minimum debt)` are

    k₀=(p+4H²)/t,      (1,H),
    k₁=(p+4H² b²)/m,   (H,b),         m=4H−1,                      (4)

where `t≤L^8` is a split prime `3 mod 4` as in §2. The new **minimum itself** has paid the entire old price H. This is the arithmetic transfer of DEFECT §2 at `G=d=1`, but the first direct level here is its complementary quotient, not its small prescribed denominator label. The distinction is essential for the minimum.

**Sampling details.** Require `p+4H²≡0 mod t` in an orientation with `t∤4H−1`, which at least one of the opposite unit roots provides. For each prime dividing `(t+1)/4` prescribe H nonzero with `4H−1` also nonzero; possible even at 2 or 3. Equivalently m lies in one unit class modulo

    M=4t rad((t+1)/4) ≤L^{O(1)}.

By the root-sampling argument of DEFECT §3 with J halved, choose m in that class with

    m | 4p+b²,     m exp(−.001 J)<b<2m exp(−.001 J).

Here are the changes and exponent checks to avoid assuming uniformity of that result in J. Draw J primes independently with the smooth weights there on `[L^20,2L^20]`, split for `−p`, excluding factors of `2pM`. Each atom has mass `O(log L/L^20)`. By its GRH estimate the mean of any nonprincipal character of modulus `A≤p²`, `p∤A`, is `O(L^(−9))`. The product m is `p^{.05+o(1)}`. The prescribed class has probability `(1+o(1))/φ(M)` by orthogonality, since even J−2 draws give nonprincipal means `≤p^{−.0225+o(1)}`. Thus repeated primes conditionally cost `O(J² log L/L^20)=o(1)` by fixing the two coincident positions, then using the uniform bound on the others.

For distinct primes use the uniform CRT root of `−4p` modulo m, normalized by m. As in DEFECT, bound the absolute Fourier coefficient at each `1≤j≤exp(.005 J)` by the product of the first `n=⌊J/8⌋` absolute cosines. Write P for those n primes' product, `P≤p^{.00625+o(1)}`. With them fixed and distinct, the other J−n draws give probability at most `(1+o(1))/φ(PM)` to any unit class modulo PM, since their nonprincipal means are `≤p^{−.01968+o(1)}`. For the upper bound drop distinctness only **after** restricting the product to units. Conditional on the M prescription, the mean coefficient in absolute value with indicator of distinctness is thus bounded by `1+o(1)` times the uniform-unit mean of that product: the remaining product modulo P makes the CRT inverses at the first n primes independent uniform units. At every such prime not dividing j the mean absolute cosine is at most `1/√2` by the second moment; only `o(J)` primes can divide j. This gives `≤exp(−.04 J)`. Markov at `exp(−.02 J)`, a union over j, and Erdős–Turán give discrepancy `O(exp(−.005 J))` on some distinct tuple satisfying the M prescription. The indicated b-interval is longer in normalized length. Unlike DEFECT no extra sieve on H against a growing X is needed.

**Verification.** Both k's lie between 0 and p and are `3 mod 4`: for `k₁` use `4H≡1 mod m`. At `k₀`, `D=(H,x₀)=1` by the same identity as §2 and the prescribed classes. At `k₁` we have `x₁=H I`, `m I=p+H b²`, so `(b,I)=1` and `D=(Hb,x₁)=H`. Both levels satisfy (2) with `g=1`: `k≥p^{.95+o(1)}`, `x/k≤p^{.05+o(1)}`, `R≤p^{.2+o(1)}`, `W≤p^{.05+o(1)}`, and the larger left side is at most `p^{.7+o(1)}`. This proves (4). Neither minimum is a compact state; for the second, a sorted compact Type II state would have `Gu≤2x₁/k₁=(2+o(1))H`, whereas a minimizer has `Gu≥Hb`.
