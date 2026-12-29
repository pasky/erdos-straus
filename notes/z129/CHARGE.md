# CHARGE — a common credit ceiling by locking the Type II quotient

## §0

Result: At every sufficiently large hard prime a direct Type II level has an exact minimum debt W over **both types, all lifts and all credits**, yet a second direct level pays the entire old price W and has debt ≤W p^(−ρ/2), ρ=10^(−10). Separately one can lock the exact unrestricted minimum at **both** ends with an `exp(c log p/log log p)` drop. Repeated compact locks with **partial** transfer allow `≫log p/log log p` successive doublings of credit.

Label: §§1,3 elementary PROVED. §2 PROVED rel. [SWAP](../z128/SWAP.md) §§1–4 with its §0 inputs (including Dirichlet GRH, external Lean check reported, unrefereed, deduction not formalized); elementary divisor bound. §4 PROVED rel. [DEFECT](../z128/DEFECT.md) §3's root sampling (Dirichlet GRH as above, smooth explicit formula, PNT, Erdős–Turán and CRT). §5 PROVED rel. the same inputs, GRH prime-character estimate, Mertens and fixed-dimensional lower fundamental lemma.

Scope: Jointly chosen pairs in §§2,4. The old level is different from SWAP's: its direct root is short but **not** a compact REMDESC state. In §4 even the recipient is noncompact. In §5 both endpoints are compact but the whole price is not transferred. No iteration to payment, no ordinary ES conclusion.

Review: none

Triage: NULL (partial descent only)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|SWAP needs a negative letter at p, unavailable at a square. At a square a product of odd split primes for −p cannot be 3 mod 4.|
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

## 5. Compact locks can be repeated with partial payment

This version obtains compact states throughout, and a decrease even in their ordinary floor remainders. However the carried divisor need not be the whole old debt.

**Theorem.** Put `L=log p`, `J₀=⌊L/(400 log L)⌋`. There is an absolute `η>0`. For each integer `J∈[J₀/2,J₀]`, and **any** positive D and B with `D B≤Z=exp(η J₀)`, there is an unrestricted lock of §3 with `g=1` and

    L^(20J) ≤ t ≤ 2 L^(20J),       t/6 < U < t/5,      k=(p+4U²)/t,
    (U,x)=D,       W=U/D=B z,     z odd.                              (5)

Thus the root U realizes the exact minimum W over all direct lifts of both types, even forgetting the marker B. It is also the **only** sorted compact Type II state at this primary k, with `v=k−U` and

    t/20 < e=(t+1)/4−U < t/10,          0<e<U<v.                      (6)

The uniqueness is not over states sharing k in arbitrary secondary roles. Neither W nor e here is minimized over all levels.

**Consequence.** Start with `J=J₀,D=1`. At each step decrement J by one, choose **any** divisor r of the preceding actual W with `Dr≤Z`, replace D by `Dr`, and choose any new B with `Dr B≤Z` (D in this inequality is pre-update). Then r, and the whole old D, are paid at the next level. Both W and e drop by a factor `≫L^20`, since t does and D cannot decrease. Nothing requires the new root to equal the old one; the shared quantity is paid divisibility, not a label. For instance:

* Get `≫L/log L` consecutive doublings of credit by requesting `B=2` and taking `r=2` until the last step, then `B=1`. Each debt before the last has exactly one factor 2, the last has none.
* Get `≫L/(log L)²` steps using distinct odd marker primes in `[L,2L]`, one per step, by PNT and the product bound defining Z. Or transfer a single `B=⌊Z⌋` in one step.

These are compact drops from **unrestricted** minima with growing partial credit, not a sustained fall of `W D/t` (between `1/6` and `1/5`), or a way of funding any unmarked factor. In particular W is still at least `p^{.025−o(1)}` throughout, much larger than Z. Compare [RETUNE](../z128/RETUNE.md) §§1–3, which also prescribes partial payments independently but does not use this GRH input, fixes a common factor of its levels and has different size constraints. Our k is large and **increases** as t decreases.

### 5.1. A narrow product; sieve the credit quotient

Sample J independent primes in `[Y,Y(1+1/L)]`, `Y=L^20`, weighted by log, with `(−p/ρ)=1`, excluding divisors of `2pDB`. Write t for their product. Require the unit class

    t≡−1 mod M,       M=4D,          s=(t+1)/M.

We show that this class is attained on distinct draws with **s free of prime factors through `p^δ`**, for an absolute small δ. The law below gives a genuine level of distribution for this sieve; there is no assertion of prime s. Fix first `η≤.0001` and decrease it after choosing δ.

Each atom has mass `O(log L/L^19)`. Each nonprincipal character of modulus `A≤p²`, `p∤A`, has mean `O(L^(−7))`: project by the sign as in DEFECT §3. Use the ordinary GRH prime-character bound `O(√Y log²(p A Y))` at the two endpoints (including principal error after subtracting the main term). The sign twist is nonprincipal because of ramification at p. The total log mass is `∼Y/(2L)`; prime powers and deleted factors are negligible at the stated error scale. Thus for J or J−2 draws each unit class modulo any `A≤p^.002` has probability

    (1+O(p^(−.005)))/φ(A)

if all primes drawn are automatically units there. In general replace the numerator's 1 by the probability of being a unit. Indeed `(O(L^(−7)))^(J−2) ≤ p^(−.0087+o(1))` bounds each Fourier error before summing over the characters and dividing by φ. The conditioning at M therefore costs a factor `(1+o(1))φ(M)`. Repeats conditionally cost `O(J² log L/L^19)` by fixing the two coincident positions as in §4.

For squarefree `a≤p^.001`, the condition `a|s` asks for the single class `−1 mod Ma`, with `Ma≤p^.002`. Thus conditionally on the class modulo M it has probability

    β(a)(1+O(p^(−.005)+J ω(a) log L/L^19)),      β(a)=φ(M)/φ(Ma).

The second error bounds the loss of principal mass when one draw divides a. The density is multiplicative with `β(l)=1/l` for primes `l|M` and `1/(l−1)` otherwise. Its sieve dimension is one by Mertens (2 divides M); `Σ_{a≤p^.001} β(a)≪L` on squarefree a by the Euler product. Hence the total absolute error is `o(L^(−2))`. Apply the fixed-dimensional lower fundamental lemma with level `p^.001` and cutoff `p^δ`, `0<δ<.0001` sufficiently small. The conditional mass surviving is `≫1/L`, since `∏_{l≤p^δ}(1−β(l))≫1/L`. This also absorbs the repeats loss.

### 5.2. Sample the short root, and exclude all unwanted gcd factors

Among distinct draws, consider roots z of `4(DB)² z²≡−p mod t`, uniformly over the independent signs. The discrepancy for the normalized CRT representative of `(z−1)/2 mod t` is `O(exp(−.005 J))` on all but `O(exp(−.015 J))` conditional probability of distinct tuples. Here the probability counts distinct bad tuples under the M prescription, **before** imposing roughness of s. To check the adaptation of §4, the fixed unit multipliers from `2DB` and division by 2 only permute the units in each absolute cosine; the translation is a phase. For `n=⌊J/8⌋` and P the first n primes' product, `PM≤p^{.00625+o(1)}` and the remaining nonprincipal means are `≤p^{−.0076+o(1)}`. Thus the same uniform-unit upper bound applies and the Fourier and discrepancy estimates follow exactly as there. This loss too is `o(1/L)`, so fix a tuple with all the properties.

Use the interval on `(z−1)/2 mod t` which gives **odd** `t/(6DB)<z<t/(5DB)`. It has normalized length `1/(60DB)`, using the actual integers `z=1+2j` from its representatives j. Provided η is small enough, a fraction `≫1/(DB)` of all sign choices works. We still need `(z,s)=1`. There are `O_δ(1)` primes `l|s`; each is `>p^δ`. Freeze all but `a=⌊δ J⌋` signs and let Q be the product at the unfrozen positions. Then `Q≤p^{.05δ+o(1)}<l`. Two distinct representatives `0<z<t` in this subcube differ by a nonzero multiple of `t/Q` with multiplier of absolute value `<Q`. Since `(t,l)=1`, at most one can be divisible by l. Consequently the excluded fraction is `O_δ(2^(−a))`. Taking `η<δ/100` makes this negligible against `1/(DB)`, and `B≤Z<p^δ` already gives `(B,s)=1`.

Set `U=DB z`. We have `x=k(t+1)/4−U²`, so `(U,x)=(U,(t+1)/4)=D` by the gcd just proved. The size of t in (5) follows from `(1+1/L)^J≤2`; t is `3 mod 4`, and k integral `3 mod 4` in range. The bounds (2) hold with `R=U²≤p^{.1+o(1)}`, `x/k≤p^{.05+o(1)}`, `W≤p^{.05+o(1)}`, `k≥p^{.95+o(1)}`; hence W is the unrestricted minimum.

For the compact claim, a sorted state at primary k has `u≤√x<k/2`, `v≥k−u`, so `Gu≤2x/k≪t`. Thus `Gu²≤(Gu)²≪t²=o(k)` and necessarily `Gu²=U²`. A squarefree G must equal 1, so `u=U`. Even allowing `G=b²` instead gives `Gu=bU`; writing `v=jk−u` and `x=G(uv+ke)` forces `j b U≤(t+1)/4`, hence `jb=1` by (5). This proves uniqueness and (6). ∎

## 6. The compact whole-price gap

**Why §4 does not simply compactify (elementary).** At a compact II recipient with root `u=d b`, credit `A=Gd`, write `x=A I`, `t=(p+4G u²)/k`. Then `t≡−1 mod 4A` because `k≡−p mod 4A`. Writing `t=4A λ−1`, we have

    t | 4G p λ²+b²,       k λ = I+d b²,       (b,λ)=1,       λ≥b.   (7)

Indeed multiply by `4Gλ²` for the first congruence, and use `(I,b)=(k,b)=1` for the gcd. For a state `x/G=u(jk−u)+ke`, `e≥0`, the identity `λ=jb+e/d` gives the inequality. If it pays the whole previous debt W into its credit and `b<W`, then `A≥W>b`, so `b<√t/2`. The sampling of §4 only forces a root of size `t^{1−o(1)}`, and in its particular allocation `λ=1` compactness would require `b=1`. This restriction concerns compact II, not every possible recipient.

**A precise alternative test (open).** Take just **one** §5 compact old level with `D=1` and `B` including the least nonresidue ℓ. For some such W, can one make the least positive `k′≡−p mod 4W` satisfy

    k′≤2W,      −T/G a unit square modulo k′ for some G|B, T=1 or p?

This would give compact-to-compact payment with a strict drop from the old unrestricted minimum. Indeed solve `4G(W/G)²r²≡−T mod k′` with `0<r<k′/2≤W`. For `x′=WV`, `u′=(W/G)r`, the credit is `W(r,V)` and debt `r/(r,V)<W`. The compact reading follows as in §2 from `W⁴=o(p)`; one can require B squarefree. No lock at the recipient is needed for this test.

The obstruction in combining the supplies is quantitative. In §5, prescribing the old t makes W lie in a sparse list of root classes. In §2 the count discarding bad sign rank charges all k′ in a progression, **forgetting** those root classes. Even retaining only a prescribed divisor P of t would constrain W to at most `2^ω(P)` classes modulo P for squarefree P. Divisibility of `k′=4W⌈p/(4W)⌉−p` by a factor s is not a single linear class in W. The small-modulus discrepancy argument in SWAP does not cover the whole range `s≤√k′`. I have no joint estimate or alternate payment rule. This is a question about a selected pair, still not a recurrence at an arbitrary minimum.
