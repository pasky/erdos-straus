# CHARGE — a common credit ceiling by locking the Type II quotient

## §0

Result: At every sufficiently large hard prime a selected direct level has exact minimum debt W over **both types, all lifts and all credits** (§3); at a second level §2 exhibits a lift of each type with credit exactly PW paying the old price W and debt ≤W p^(−ρ/2), ρ=10^(−10), without determining the recipient minimum. Separately §4 locks **both** selected minima with an `exp(c log p/log log p)` drop. Independent compact locks with prescribed **partial** transfers (§5) allow `⌊η J₀/log 2⌋ ≫log p/log log p` doublings of credit.

Label: §§1,3 elementary PROVED. §2 PROVED rel. [SWAP](../z128/SWAP.md) §§1–4 with its §0 inputs (including Dirichlet GRH, external Lean check reported, unrefereed, deduction not formalized); elementary divisor bound. §4 PROVED rel. Dirichlet GRH as above, GRH prime-character estimate, smooth explicit formula, PNT, Erdős–Turán and CRT, adapting [DEFECT](../z128/DEFECT.md) §3 (re-derived here at the new M and halved J). §5 PROVED rel. the same inputs, Mertens and fixed-dimensional lower fundamental lemma. §6 (7) elementary PROVED, necessary for compact II; the sufficient test is open, final discussion Assessment. No effective onset claimed.

Scope: Jointly chosen pairs in §§2,4. The old level differs from SWAP's: its direct root is short but **not** a compact REMDESC state. At the §4 recipient no minimizer is compact. These are credit links at selected levels, not improvements of a minimum over levels: a least-root choice at the same auxiliary prime already pays or gives a polylogarithmic locked minimum (§3). In §5 each compact level is constructed independently for prescribed `(J,D,B)`; only the numerical divisibility `D_new=D_old·r`, `r|W_old`, links successive choices. The carried credit is `≤Z=p^{o(1)}` against debts `≥p^{.025−o(1)}`. No iteration to payment at a prescribed prime, no ordinary ES conclusion.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES (C accepted §3 outright). At `8c30c331b` [A](../../data/z129/xreview/REVIEW_CHARGE_OPUS.md) `d4d10f40a` and [B](../../data/z129/xreview/REVIEW_CHARGE_OPUSB.md) `735d3c2dc` checked §§0–4, elementary arguments line by line, SWAP adaptation and §4 sampling at exponent level. Toy checks included 401/1,862 ceiling and 10,275/210 unrestricted locks respectively, plus §4 identities and least-root controls. At `eed908813` [C](../../data/z129/xreview/REVIEW_CHARGE_OPUSC.md) `755363064` and [D](../../data/z129/xreview/REVIEW_CHARGE_OPUSD.md) `2e4e95539` checked §3 and §5 arithmetic and chain bookkeeping line by line, §§5.1–5.2 adapted equidistribution and sieve at careful-sketch level. Toys included 2,361/60 unrestricted locks, 37/3 compact uniqueness and 18,912/91,648 subcube checks respectively; C also checked 720 Fourier identities. At `ffbe2958f` [E](../../data/z129/xreview/REVIEW_CHARGE_OPUSE.md) `7afab368e` checked §6 arithmetic line by line and its interfaces with §§3–5, not the analytic inputs or closing assessment. Toys: 604 compact II states, 736 passing W out of 1,800 for the sufficient test, plus 58 §5-shaped levels outside (2). No toy tests of the asymptotic ranges, independent reproof of the cited analytic inputs, or priority audit. Fixes below not separately reviewed.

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

No squarefreeness or restriction on the lift in the minimum. Debt one suffices for ES. A **sorted compact Type II state at primary k** uses [REMDESC](../z116/REMDESC.md) §1's t equal to k: G squarefree, positive `u<v`, `k|u+v`, `4G(uv+ke)=p+k`, integral `e≥0`. Where indicated we also allow nonsquarefree G. The compactness and uniqueness arguments require no upper bound on e.

**Lock.** Suppose `k=(p+4U²)/t` where `t≡3 mod 4`, `U>0`, and k is integral in range. Let `D=(U,x)`, `W=U/D`. For any ceiling C satisfying

    D≤C,          1+4C²W²<k,                                        (1)

the minimum debt is exactly W, attained by `G=1,u=U`. Indeed for credit ≤C and debt ≤W we have `4Gu²=4Gd²h²≤4C²W²`; this excludes I. In II necessarily `Gu²=U²`, by congruence and size. Then `G=b²`, `bu=U`, so `bd|D` and `h=U/(bd)≥W`. In particular we need no roughness of the old x and no count of its divisors.

## 2. Paying the full old price under the same ceiling

Put `Y=p^.07`, `K=Y p^(−ρ)`, `C=p^.4`, `L=log p`. Fix an odd prime `t≡3 mod 4` with `(−p/t)=1`, `t≤L^8`. This exists by precisely the GRH log-weighted prime estimate in SWAP §2: require `(−1/t)=(p/t)=−1`, two independent signs. Prescribe W in one of the two unit root classes `p+4W²≡0 mod t`.

Apply SWAP §§3–4 taking its variable W in this class. To specify the adaptation, retain its construction and add this one prescription, choosing our t outside its original J and coprime to its ℓ, and excluding t from B. Indeed the sign count above gives many choices after these deletions. The combined J is still bounded by an absolute power of L; increase the constant in `n=⌈C₁ log L⌉` accordingly. At the extra prime t, W is a unit. Do not sieve Z at this one prime; require only `t∤k` for the *recipient* by inclusion–exclusion exactly as for SWAP's f, costing `1−1/t`. This is a fixed additional factor two in the error count, all progression moduli still `≤p^{2ρ}`. The deletion for `(W,M)=1` still works since `t∤W`. No conclusion about SWAP's original old level is needed. For each k there are `O_c(1)` possible W by SWAP's rough-divisor bound, and for each W at most one k since `4PW>K`. After thinning by this multiplicity there remain at least `K p^{−o(1)}` distinct recipient levels with distinct W in `(Y,2Y]`:

    K<k=4P W V−p≤2K,     P=ℓB=p^{o(1)},

with SWAP §4 full sign rank. Here ℓ is the least nonresidue, B the product of n auxiliary primes there.

At `k₀=(p+4W²)/t` take `U=W`. Then `x₀=(p+k₀)/4` satisfies `t x₀=p(t+1)/4+W²`. As `t≪L^8`, roughness gives `(W,(t+1)/4)=1`. Hence `D=1`. This is a direct level, distinct for distinct W, and (1) holds since `4C²W²≪p^.94`. It is **not** a compact start in [REMDESC](../z116/REMDESC.md) §1: a positive partner `v≡−W mod k₀` has `Wv≥W(k₀−W)>x₀`.

At the recipient, for each T choose `G|P` with `−T/G` a unit square modulo k. Choose a positive r with

    4G(PW/G)²r²≡−T mod k,      (r,V)=1,      r≤k p^{o(1)}.

Indeed start with any unit root and add multiples of k. For each prime of V there is one forbidden index class (none divides k since `(x,k)=1`). With s such primes, inclusion–exclusion costs ≤`2^s` in rounding and the surviving fraction is ≥`2^(−s)`, so `2·4^s=p^{o(1)}` trials suffice by the divisor bound. Set `u=(PW/G)r`; the credit is **exactly** PW, below C, and the debt is r, at most `W p^{−ρ/2}` eventually. The whole old price W divides the recipient credit. The recipient admits the compact reading in SWAP §1 as `Gu²+Guk=o(p)`.

At the common ceiling C the old minimum is W; the new minimum is **at most** the exhibited r, not proved equal to r. This gain comes from the much smaller recipient level. The argument does not force any r to equal 1 or any unrestricted root to divide V. It does not show that the small level can be locked in turn.

## 3. No ceiling at all: switch from the paid divisor to its complement

The next observation is the reason for taking a **large Type II** level rather than trying to sieve the old quadratic of SWAP to a square-root threshold. It works also with nontrivial initial coefficient. This is the elementary lock used by [SIGN](SIGN.md) §§4–5 and [RELAY](RELAY.md) §1 (both cite `8c30c331b`); the lock supplies exactness at a given level, not the supply of levels in those notes.

**Unrestricted lock.** Let `p=kt−4R`, `R=g U²` with g squarefree, `g|x`, `D=(U,x/g)`, `W=U/D`. Assume `W>1` and

    1+16 x²W²/k²+4R < k,       64 x²R²W⁴/k²+4R²W² < k.              (2)

Then **every** direct lift of either type, with arbitrary positive G and unrestricted credit, has debt ≥W. Moreover every minimizer is Type II with `Gu²=R`, so the minimum W is attained by `G=g,u=U`. In particular x has no ES completion: in the two-divisor criterion reduce an opposite ratio of divisors of px to `a/b` or `pa/b`, up to inversion, with `ab|x`. Then `G=x/(ab)`, `u=a` give debt one in II or I respectively; see [SCARCITY](../z128/SCARCITY.md) §1. This last assertion is about **one x**, never an ES failure at p.

*Proof.* Suppose the competing debt `h≤W`. Factor `x=Gd v`, `u=d h`, where `d=(u,x/G)` as above. Since `Gdv≡−R mod k`, the two congruences imply respectively

    II: k | v+d h²,        I: k | v−4R d h².                           (3)

For I multiply `1+4Gd²h²` by v. The right dividend is nonzero even in I, for equality would force `R|x`, contradicting `U∤x/g`. Thus either `v≥k/2` or `d≥k/(8R W²)`.

In the first case `4Gu²=4x d h²/v ≤16x²W²/k²`. By (2) I is impossible and II gives `Gu²=R`. Consequently `G=g b²`, `bu=U`, so `bd|D` and `h≥W`. At equality `bd=D`, so every minimizer has credit `Gd=g b D`, a multiple of gD; for `D=1` it is unique.

In the second case `Gv²=x v/d ≤64x²R²W⁴/k²`. Multiplying (3) by Gv gives

    II: k | Gv²−R h²,       I: k | Gv²+4R² h².

By (2) only `Gv²=R h²` could work. But then `G=g b²`, `b v=U h`, so `U|x/g=b²d v`, again impossible. This proves the claim. ∎

Condition (2) holds at the §2 old level: `t=p^{o(1)}`, `R=W²=p^{.14+o(1)}`, so the larger left side is at most `p^{.56+o(1)}`. Removing the ceiling on **both** sides therefore still gives old minimum W and new minimum ≤r. At this old level `W>2x₀/k₀` holds for sufficiently large p because `2x₀/k₀≤(t+1)/2=p^{o(1)}`. Under this extra inequality there is no compact Type II state at primary k₀: even allowing arbitrary G, sorting gives `u≤√x₀<k₀/2`, `v≥k₀−u>k₀/2`, so `h≤Gu≤2x₀/k₀<W`, a contradiction. This is not a comparison of REMDESC chamber minima.

**Other levels.** W was deliberately chosen large. At the same split prime t from §2 take instead the least positive root `w<t/2` of `4w²≡−p mod t` and `k=(p+4w²)/t`. This level pays if `w|(p+k)/4`; otherwise (2) holds for all large p because `t,w,x/k` are polylogarithmic. Its exact unrestricted minimum is at most w, also available under the ceiling C. Neither §2 nor §4 therefore improves a minimum over these levels. No lower bound on the §2 recipient minimum is asserted.

## 4. A drop between two locked minima

For each sufficiently large prime p in the Mordell classes there is a different transfer with both endpoints satisfying (2). In this construction the second level does not need to be smaller than the old *debt*. Take `L=log p`, `J=⌊L/(400 log L)⌋`. For some `H,b=p^{.05+o(1)}` with `b/H≤exp(−.0008 J)` the two direct levels and their exact unrestricted `(credit of exhibited minimizer, minimum debt)` are

    k₀=(p+4H²)/t,      (1,H),
    k₁=(p+4H² b²)/m,   (H,b),         m=4H−1,                      (4)

where `t≤L^8` is a split prime `3 mod 4` as in §2. Every new minimizer has credit divisible by the entire old price H, by §3. This is the arithmetic transfer of DEFECT §2 at `G=d=1`, but the first direct level here is its complementary quotient, not its small prescribed denominator label. Both minima in (4) are much larger than the least-root bound in §3; the result concerns the credit link, not a descent measure over levels.

**Sampling details.** Require `p+4H²≡0 mod t` in an orientation with `t∤4H−1`, which at least one of the opposite unit roots provides. For each prime dividing `(t+1)/4` prescribe H nonzero with `4H−1` also nonzero; possible even at 2 or 3. Equivalently m lies in one unit class modulo

    M=4t rad((t+1)/4) ≤L^{O(1)}.

By the root-sampling argument of DEFECT §3 with J halved, choose m in that class with

    m | 4p+b²,     m exp(−.001 J)<b<2m exp(−.001 J).

Here are the changes and exponent checks to avoid assuming uniformity of that result in J. Draw J primes independently with the smooth weights there on `[L^20,2L^20]`, split for `−p`, excluding factors of `2pM`. Each atom has mass `O(log L/L^20)`. By its GRH estimate the mean of any nonprincipal character of modulus `A≤p²`, `p∤A`, is `O(L^(−9))`. The product m is `p^{.05+o(1)}`. The prescribed class has probability `(1+o(1))/φ(M)` by orthogonality, since even J−2 draws give nonprincipal means `≤p^{−.0225+o(1)}`. Thus repeated primes conditionally cost `O(J² log L/L^20)=o(1)` by fixing the two coincident positions, then using the uniform bound on the others.

For distinct primes use the uniform CRT root of `−4p` modulo m, normalized by m. As in DEFECT, bound the absolute Fourier coefficient at each `1≤j≤exp(.005 J)` by the product of the first `n=⌊J/8⌋` absolute cosines. Write P for those n primes' product, `P≤p^{.00625+o(1)}`. With them fixed and distinct, the other J−n draws give probability at most `(1+o(1))/φ(PM)` to any unit class modulo PM, since their nonprincipal means are `≤p^{−.01968+o(1)}`. For the upper bound drop distinctness only **after** restricting the product to units. Conditional on the M prescription, the mean coefficient in absolute value with indicator of distinctness is thus bounded by `1+o(1)` times the uniform-unit mean of that product: the remaining product modulo P makes the CRT inverses at the first n primes independent uniform units. At every such prime not dividing j the mean absolute cosine is at most `1/√2` by the second moment; only `o(J)` primes can divide j. This gives `≤exp(−.04 J)`. Markov at `exp(−.02 J)`, a union over j, and Erdős–Turán give discrepancy `O(exp(−.005 J))` on some distinct tuple satisfying the M prescription. The indicated b-interval is longer in normalized length. Unlike DEFECT no extra sieve on H against a growing X is needed. The numerical scale is astronomical: `b/H<8 exp(−.001 J)≤exp(−.0008 J)` uses `J≥10,398`, already requiring `log p` of order `7.5·10⁷` or larger. This is not a sufficient onset for the other estimates.

**Verification.** Both k's lie between 0 and p and are `3 mod 4`: for `k₁` use `4H≡1 mod m`. At `k₀`, `D=(H,x₀)=1` by the same identity as §2 and the prescribed classes. At `k₁` we have `x₁=H I`, `m I=p+H b²`, so `(b,I)=1` and `D=(Hb,x₁)=H`. Both levels satisfy (2) with `g=1`: `k≥p^{.95+o(1)}`, `x/k≤p^{.05+o(1)}`, `R≤p^{.2+o(1)}`, `W≤p^{.05+o(1)}`, and the larger left side is at most `p^{.7+o(1)}`. This proves (4). At k₀ the §3 compactness exclusion applies with H in place of W. At k₁ no minimizer gives a compact state: even for arbitrary G a sorted compact Type II state would have `Gu≤2x₁/k₁=(2+o(1))H`, whereas `Gu²=H²b²` forces `Gu≥Hb` at every minimizer. We need no assertion here about nonminimizing states.

Repeating the same sampling prescription with cumulative credit would ask for `4Hb−1` in place of m. Even a root of order `Hb exp(−.001 J)` would exceed b. Releasing H instead asks for a suitable root at the now fixed `4b−1`, not a fresh product we may sample independently.

## 5. Compact locks can be repeated with partial payment

This version obtains compact states throughout, and a decrease even in their ordinary floor remainders. However the carried divisor need not be the whole old debt.

**Theorem.** Put `L=log p`, `J₀=⌊L/(400 log L)⌋`. For some absolute `η>0` and every hard prime p beyond an absolute threshold, uniformly in integers `J∈[J₀/2,J₀]` and **any** positive integers D and B with `D B≤Z=exp(η J₀)`, there is an unrestricted lock of §3 with `g=1` and

    L^(20J) ≤ t ≤ 2 L^(20J),       t/6 < U < t/5,      k=(p+4U²)/t,
    (U,x)=D,       W=U/D=B z,     z odd.                              (5)

Thus the root U realizes the exact minimum W over all direct lifts of both types, even forgetting the marker B. It gives the **only** sorted compact Type II state (§1) at this primary k, with `v=k−U` and

    t/20 < e=(t+1)/4−U < t/10,          0<e<U<v.                      (6)

The uniqueness is not over states sharing k in arbitrary secondary roles. Neither W nor e here is minimized over all levels.

**Consequence.** Start with `J=J₀,D=1`. At each step decrement J by one, choose **any** divisor r of the preceding actual W with `Dr≤Z`, replace D by `Dr`, and choose any new B with `Dr B≤Z` (D in this inequality is pre-update). Then r, and the whole old D, are paid at the next level. Both W and e drop by a factor `≫L^20`, since t does and D cannot decrease. Each level is an independent application with prescribed `(J,D,B)`. Choosing r after seeing the preceding root adds no strength to the supply: only paid divisibility is shared, not a root, a label or a prescribed move in the state graph. For instance:

* Take `N=⌊log Z/log 2⌋=⌊η J₀/log 2⌋`. For `0≤i≤N` take `J=J₀−i`, `D=2^i`, and `B=2` for `i<N`, `B=1` at i=N. Each debt before the last has exactly one factor 2, so `r=2` works for N transitions; the last debt is odd. Stop at this credit limit, not at `J₀/2`: `N∼(η/(400 log 2)) L/log L` is only a tiny fraction of the available range.
* Get `≫L/(log L)²` steps using distinct odd marker primes in `[L,2L]`, one per step, by PNT and the product bound defining Z. Or transfer a single `B=⌊Z⌋` in one step.

These are compact drops from **unrestricted** minima with growing partial credit, not a sustained fall of `W D/t` (between `1/6` and `1/5`). Any unplanted divisor within the allowance can be used if present; we do not guarantee such a divisor or fund amounts above Z. In particular W is still at least `p^{.025−o(1)}` throughout, much larger than Z. Compare [RETUNE](../z128/RETUNE.md) §§1–3, which also prescribes partial payments independently but does not use this GRH input, fixes a common factor of its levels and has different size constraints. Our k is large and **increases** as t decreases.

### 5.1. A narrow product; sieve the credit quotient

Sample J independent primes q in `[Y,Y(1+1/L)]`, `Y=L^20`, weighted by log, with `(−p/q)=1`, excluding divisors of `2pDB`. Write t for their product. Require the unit class

    t≡−1 mod M,       M=4D,          s=(t+1)/M.

We show that this class is attained on distinct draws with **s free of prime factors through `p^δ`**, for an absolute small δ. The law below gives a genuine level of distribution for this sieve; there is no assertion of prime s. After choosing δ by the lower fundamental lemma below, fix `0<η<δ/100<10^(−6)`. Even `Z≥4` needs `J₀>1.38·10⁶`, hence `log p` of order `10¹⁰` or larger. We do not give an effective onset.

Each atom has mass `O(log L/L^19)`. Each nonprincipal character of modulus `A≤p²`, `p∤A`, has mean `O(L^(−7))`: project by the sign as in DEFECT §3. Use the ordinary GRH prime-character bound `O(√Y log²(p A Y))` at the two endpoints (including principal error after subtracting the main term). The sign twist is nonprincipal because of ramification at p. The total log mass is `∼Y/(2L)`; prime powers and deleted factors are negligible at the stated error scale. Thus for J or J−2 draws each unit class modulo any `A≤p^.002` has probability

    (1+O(p^(−.005)))/φ(A)

if all primes drawn are automatically units there. In general replace the numerator's 1 by the probability of being a unit. Indeed `(O(L^(−7)))^(J−2) ≤ p^(−.0087+o(1))` bounds each Fourier error before summing over the characters and dividing by φ. The conditioning at M therefore costs a factor `(1+o(1))φ(M)`. Repeats conditionally cost `O(J² log L/L^19)` by fixing the two coincident positions as in §4.

For squarefree `a≤p^.001`, the condition `a|s` asks for the single class `−1 mod Ma`, with `Ma≤p^.002`. Thus conditionally on the class modulo M it has probability

    β(a)(1+O(p^(−.005)+J ω(a) log L/L^19)),      β(a)=φ(M)/φ(Ma).

The second error bounds the loss of principal mass when one draw divides a. The density is multiplicative with `β(l)=1/l` for primes `l|M` and `1/(l−1)` otherwise. Its sieve dimension is one by Mertens (2 divides M); `Σ_{a≤p^.001} β(a)≪L` on squarefree a by the Euler product. Hence the total absolute error is `o(L^(−2))`. Apply the fixed-dimensional lower fundamental lemma with level `p^.001` and cutoff `p^δ`, `0<δ<.0001` sufficiently small. The conditional mass surviving is `≫1/L`, since `∏_{l≤p^δ}(1−β(l))≫1/L`. This also absorbs the repeats loss.

### 5.2. Sample the short root, and exclude all unwanted gcd factors

Among distinct draws, consider roots z of `4(DB)² z²≡−p mod t`, uniformly over the independent signs. The discrepancy for the normalized CRT representative of `(z−1)/2 mod t` is `O(exp(−.005 J))` on all but `O(exp(−.015 J))` conditional probability of distinct tuples. Here the probability counts distinct bad tuples under the M prescription, **before** imposing roughness of s. To check the adaptation of §4, the fixed unit multipliers from `2DB` and division by 2 only permute the units in each absolute cosine; the translation is a phase. For `n=⌊J/8⌋` and P the first n primes' product, `PM≤p^{.00625+o(1)}` and the remaining nonprincipal means are `≤p^{−.0076+o(1)}`. Thus the same uniform-unit upper bound applies and the Fourier and discrepancy estimates follow exactly as there. This loss too is `o(1/L)`, so fix a tuple with all the properties.

Use the interval on `(z−1)/2 mod t` which gives **odd** `t/(6DB)<z<t/(5DB)`. It has normalized length `1/(60DB)`, using the actual integers `z=1+2j` from its representatives j. Provided η is small enough, a fraction `≫1/(DB)` of all sign choices works. We still need `(z,s)=1`. There are `O_δ(1)` primes `l|s`; each is `>p^δ`. Freeze all but `f=⌊δ J⌋` signs and let Q be the product at the unfrozen positions. Then `Q≤p^{.05δ+o(1)}<l`. Two distinct representatives `z=1+2j`, `z′=1+2j′` with `0≤j,j′<t` in this subcube agree modulo `t/Q`, so `z−z′=2m t/Q`, `0<|m|<Q` (the modulus is odd). Since l is odd and `l∤t`, at most one can be divisible by l. Consequently the excluded fraction is `O_δ(2^(−f))`. Our choice of η makes this negligible against `1/(DB)`, and `B≤Z<p^δ` already gives `(B,s)=1`.

Set `U=DB z`. Since `U<p` and a common prime of U and k would divide p, `(U,k)=1`. We have `x=k(t+1)/4−U²`, so `(U,x)=(U,(t+1)/4)=D(Bz,s)=D` by the gcd just proved. The size of t in (5) follows from `(1+1/L)^J≤2`; t is `3 mod 4`, and k integral `3 mod 4` in range. The bounds (2) hold with `R=U²≤p^{.1+o(1)}`, `x/k≤p^{.05+o(1)}`, `W≤p^{.05+o(1)}`, `k≥p^{.95+o(1)}`; hence W is the unrestricted minimum.

For the compact claim, a sorted state at primary k has `u≤√x<k/2`, `v≥k−u`, so `Gu≤2x/k≪t`. Thus `Gu²≤(Gu)²≪t²=o(k)` and necessarily `Gu²=U²`. A squarefree G must equal 1, so `u=U`. Even allowing `G=b²` instead gives `Gu=bU`; writing `v=jk−u` and `x=G(uv+ke)` forces `j b U≤(t+1)/4`, hence `jb=1` by (5). This proves uniqueness and (6). ∎

## 6. The compact whole-price gap

**Why §4 does not simply compactify (elementary).** Notation is local: b is the new debt, k the recipient primary, t its complementary quotient; B in the test below is §5's marker, not §2's product. At a compact II recipient with root `u=d b`, credit `A=Gd`, write `x=A I`, `t=(p+4G u²)/k`. Then `t≡−1 mod 4A` because `k≡−p mod 4A`. Writing `t=4A λ−1`, we have

    t | 4G p λ²+b²,       k λ = I+d b²,       (b,λ)=1,       λ≥b.   (7)

Indeed multiply by `4Gλ²` for the first congruence, and use `(I,b)=1` for the gcd. For a state `x/G=u(jk−u)+ke`, `e≥0`, the identity `λ=jb+e/d` gives the inequality. If it pays the whole previous debt W into its credit and `b<W`, then `A≥W>b`, so `b<√t/2`. The sampling of §4 only forces a root of size `t^{1−o(1)}`: its discrepancy bound `exp(−cJ)=t^{−o(1)}` does not resolve a normalized interval of length `t^(−1/2)`. In its particular allocation `λ=1` compactness would require `b=1`. This restriction concerns compact II, not every possible recipient.

**A sufficient test (open; not necessary).** Seek **one** §5 compact old level with `D=1` and squarefree B containing the least nonresidue ℓ, for which the least positive `k′≡−p mod 4W` satisfies

    k′≤2W,      −T/G a unit square modulo k′ for some G|B, T=1 or p?

Here `ℓ|B` supplies the Jacobi sign `(ℓ/k′)=(−k′/ℓ)=(p/ℓ)=−1` as in SWAP; it does not ensure the individual prime signs. Since `(k′,W)=(p,W)=1` and `G|B|W`, the proposed test gives `4G(W/G)²r²≡−T mod k′` with `0<r<k′/2≤W`. For `x′=WV`, `u′=(W/G)r`, the credit is `W(r,V)` and debt `r/(r,V)<W`. The compact reading follows as in §2 from `W⁴=o(p)`. This would pay the whole old price W, with the strict debt drop due solely to level size and the generic least representative up to sign. It would not determine the new minimum: (2) requires the level to exceed `p^{2/3}` already from its first inequality, whereas `k′≤2W≤p^{.05+o(1)}`. Thus the §3 lock cannot be used there.

**Assessment.** In §5, prescribing the old t makes W lie in a sparse list of at most `2^J` root classes. We need both `{p/(4W)}≥1/2` (equivalent to `k′≤2W`) and the sign condition on the resulting k′. In §2 the count discarding bad sign rank charges all k′ in a progression, **forgetting** those root classes. Even retaining only a prescribed divisor P of t would constrain W to at most `2^ω(P)` classes modulo P for squarefree P. Divisibility of `k′=4W⌈p/(4W)⌉−p` by a factor s is not a single linear class in W. The small-modulus discrepancy argument in SWAP does not cover the whole range `s≤√k′`. I have no joint estimate or alternate payment rule. This is a question about a selected pair, still not a recurrence at an arbitrary minimum.
