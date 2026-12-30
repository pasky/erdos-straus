# HOP — a difference of two squares between a guarded root and a small level

## §0

Result (§§1–3): At each sufficiently large hard prime one can jointly construct an opening level with displayed root and debt `H=p^{1−o(1)}` below half the level, and a polylogarithmic level with **polylogarithmic** debts of either type and credit divisible by H. The content is the guard (every opening debt exceeds `p^{1/4−ε}` for each fixed ε>0) and the solvability supplied by sign rank. The small debt bound then follows from the small level by taking representatives.

Label: PROVED relative to Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction not formalized), the classical GRH prime-character estimate, Mertens, the elementary divisor bound, quadratic reciprocity including Jacobi symbols, CRT and prime-power lifting, and the upper and lower fundamental lemma of the sieve in fixed dimension. In §§1–3 GRH supplies the polylogarithmic split primes, and the hard classes are used only through `p≡1 mod 8`. No effective onset. Compare [CHARGE](../z129/CHARGE.md) §§2–3, [RANK](../z131/RANK.md) §§1–3, [DILATE](../z131/DILATE.md) §§1–2 and [BACK](../z131/BACK.md) §1.

Scope (§§1–3): Jointly engineered levels. **Neither displayed lift is asserted to minimize.** The minimum values at the levels fall strictly, but the smaller one need not absorb the larger one. No iteration from given data or ES conclusion. The huge numerator of the opening rational error, and the large new credit, are permitted here. The terminal debt prescription is modular, not an individual target. No priority claim.

Additional result (§4): One complementary label and one fixed second denominator support `≫log p/log log p` strict **partial** drops between unrestricted direct minima, from power scale to polylogarithmic debt. Each new root equals the preceding minimum debt and its gcd removes a factor of that debt exactly. Constructed **backwards** from a polylogarithmic end (small because the label is small), the larger debts are that terminal debt times prescribed products: `y_{j+2}=4Ay_j`. No given power-scale minimum is treated. Label: PROVED relative to the elementary lock [CHARGE](../z129/CHARGE.md) §3 and the GRH inputs above. See §6 for a link; compare the single-label moves of [SMALL](../z131/SMALL.md) §§1–3,6. No claim that all of an old debt enters a single credit or that the last debt is paid.

Extension (§5): Above any polylogarithmic direct Type II end (label and raw root polylogarithmic, coefficient squarefree, any d,h) one may prepend unrestricted minimum debts with price ratio exactly `4A` (one step fits §5's cutoff iff `4Au≤p^.08`). PROVED rel. CHARGE §3. Only the application in §5.1 is CONDITIONAL additionally on [FALL](FALL.md) §§5–6 at `a1acb1396` (incl. Ankeny and GRH); (13) and the SMALL tests are not forced. Multiple roots at one m are not independent attempts.

Extension (§6): Link a long full-credit lift at §1's k to such a prefix and then to a **whole-debt** drop from its end. Only displayed debts decrease throughout: the unrestricted minimum rises after k (`≤2k` to `p^{a−o(1)}`). At polylogarithmic end the last credit can retain the preceding credit, or at power end the new credit is exactly `y_r`, hence divisible by `y_0,…,y_r` with `r≫log p/(log log p)²`. The final factor guaranteed is `≫log log p` in version 1 and `p^{o(1)}` in version 2. Label: PROVED rel. the above §§1–5 inputs except FALL, plus the GRH least-nonresidue bound, PNT and Erdős–Turán. See §6 for the precise ordering. The earlier debts are purposely nested by divisibility, not independent samples.

Separate result (§7): At every arrow down from `p^.0377` scale to polylogarithmic scale, the exhibited minimizing credit divides the preceding debt and exceeds its `.525` power, **at unrestricted level minima throughout**. Label: PROVED rel. GRH prime counts in progressions twisted by `(−p/·)`, the CHARGE lock, CRT, rational additive Weil and Erdős–Turán. Jointly chosen debts and labels, not a rule at arbitrary debts; the complementary part is uncredited. Numerically vacuous (necessary `log p≳8·10⁶` before any analytic error margins). No ES conclusion.

Review: Cross-lab Opus (links resolve on integration). [A](../../data/z133/xreview/REVIEW_HOP_OPUS.md) `161c5515b` and [B](../../data/z133/xreview/REVIEW_HOP_OPUSB.md) `58c802770` at `8b49e6278` checked §§1–3, including the sieve and replays of the arithmetic; both flagged the missing exclusion of `r|p+1`, now applied. [C](../../data/z133/xreview/REVIEW_HOP_OPUSC.md) `f460ab40e` at `07d9a8de4` accepted that fix, checked §§4–5.1 line by line at the cited interfaces, with 24 brute-force level minima and replays of the orbit and orientation identities; not FALL itself. [D](../../data/z133/xreview/REVIEW_HOP_OPUSD.md) `afcb15b81` checked §6 at `aa857fc3d`, including a version-1 arithmetic replay; no numerical test of version 2. [E](../../data/z133/xreview/REVIEW_HOP_OPUSE.md) `4bcef37eb` and [F](../../data/z133/xreview/REVIEW_HOP_OPUSF.md) `5dd6416b9` checked §7 at `05aa09888` line by line, including completion and the exponent margins; E replayed three minima and a toy arc. A–F ACCEPT-WITH-FIXES. See reports for coverage; later clarifications including the uniqueness observation not separately re-audited. No independent proof of external inputs or priority audit.

Triage: NULL (prescribed-prime partial transfers; §7 power-credit partial chain).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split bank primes `r≡3 mod 4` for `−p` at an odd unit square, in particular no b in §7.2.|
|F2 numerator eight|The square coefficient 4, exact parity of H and two complementary factors of `p+4H²` are used. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p enters character independence and all gcd reversals. No inference at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. The new step over a reciprocal arc is to make the opening factorization exact **by choosing the small level first**. Its two forced factors then have to pass a *joint* rank test. This beats a scale constraint for the link, not B2: even a polylogarithmic root need not divide the residual factor. A competing minimum need not travel along this link.

## 1. Interface and arithmetic

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`. At a direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use the positive-integer data

    T=1 (I) or p (II),     G|x,   k | T+4G u²,
    d=(u,x/G),   c=u/d (debt),   Gd (credit),   v=x/(Gd).

Equivalently, writing `α=p/T`,

    x=Gdv,     (v,c)=1,      kh=v+αd c²,     u=dc.                  (1)

Multiply the original congruence by v and use `4x≡p mod k` and `(k,px)=1`. The factor v of x outside the credit is called uncredited; the two orientations below choose either d or G from a small bank. The quotient h and **shift price** hv are as in [FORCE](../z132/FORCE.md) §1; the **lift price** is `Gu`. Debt one suffices: explicitly

    4/p = 1/x + 1/(p h Gd) + α c²/(p Gv h).

**Theorem.** Fix any positive integer J. There are constants `m,C` depending only on J, and for each sufficiently large p a product `P` of m distinct primes in `(L⁸,2L⁸]`, partitioned into J banks. With `U=L^C` one obtains `≫ U/(P log³ U)` distinct integers `U<t<2U` with the following simultaneous properties. Implicit constants may depend on J. The corresponding H, k and k₀ are each individually distinct within this construction (strictly increasing in t).

    a=t−P,    b=t+P,    k=ab,    x=(p+k)/4=PH,
    k₀=2H+b,    x₀=(p+k₀)/4,    (H,x₀)=(b,x₀)=1.                    (2)

* At k₀, Type II with `G=1, u=H<k₀/2` gives credit 1, debt and price H, with `H∼p/(4P)`. At k₀ even the **unrestricted minimum**, over both types and all lifts and credits, is `>p^{1/4−ε}` for each fixed ε>0 once p is large enough in terms of ε,J.
* At k the columns of **each bank separately** span all binary sign vectors at the distinct prime divisors of k: the column at r is `((r/q))_{q|k, q prime}` with Legendre symbols written as signs. Here `P=U^δ` with `δ=8m/C+o(1)` small. Both a and b have all their prime factors `>U^γ` for a constant `γ>8m/C`.
* After seeing the levels, select **any** divisor v of P leaving one whole bank free. For either T one may take **either** `d|P/v` (small gcd) **or** `G|P/v` (small coefficient), choosing the divisor by signs, with exact credit `x/v`, hence containing H. For any requested class modulo `M` coprime to `kv` one may take the exact debt c in that class with `1<c≤2kvM`. In particular `M≤L^A` for any fixed A leaves c polylogarithmic, and also hv polylogarithmic in II with small gcd. Taking v=1 gives full credit. No denominator is required to remain fixed.

**Opening proof.** We will have `P≡3 mod 4`, `t≡2 mod 4`, `t²≡−p mod P`. Then `k≡3 mod 8`, H is an odd integer, `a≡3 mod 4`, `b≡1 mod 4`, and both levels are direct by size. The point of the choice is

    p+4H²=(2H−a)(2H+b),       4x₀=(2P+1) k₀−b².                     (3)

Thus the opening lift exists with the stated debt by (2). The root is just below half its level. This is not a bound for a compact-state remainder.

For any competing debt `z≤p^{1/4−ε}` write `x₀=F D V` as in (1). Since `p≡−b² mod k₀` we have

    I: k₀ | V−b²D z²,                II: k₀ | V+D z².

Equality to zero in I would imply `b|x₀`. Hence `V≥k₀/2` or `D≥k₀/(2b²z²)`. In the first case `F D²≤(2x₀/k₀)²=p^{o(1)}`; the lift congruence requires divisibility of `1+4F D² z²` or `4F D² z²−b²` by k₀, impossible by size and the oddness of b. In the second case `F V²≤(2x₀ b² z²/k₀)²≤p^{1−4ε+o(1)}`. Multiply the displayed congruences by `4F V` to obtain

    I: k₀ | 4F V²+b⁴z²,             II: k₀ | 4F V²−b²z².

Both dividends are strictly smaller than k₀ in absolute value. Equality in II would require every prime of b to divide `2F V`, contradicting (2). This proves the guard. The distinction from equality of the old minimum with H is essential. For example, if k₀ has at least two distinct prime factors then the roots of `4u²≡b² mod k₀` also include mixed signs, and the guard does not identify a shortest one.

**Transfer proof.** For small d solve `c²≡−v/(αd) mod k`; for small G solve `c²≡−4Gv²/(αp) mod k` since `4Gvd≡p mod k`. All quantities are units. In either case, even after fixing arbitrary in/out choices on `P/v` outside one free bank, the latter supplies the signs at all primes of k. Thus a unit root exists modulo k. Lift by CRT to `c≡1 mod v` and the requested class mod M, adding `kvM` if the representative is 1 (that representative would already solve ES). Then `(v,c)=1` gives the exact gcd and debt as in (1). For `M≤L^A` the credit contains the displayed old price H. The new debt is polylogarithmic, compared with H for the exhibited arrow and `>p^{1/4−ε}` even for the old minimum. The new price `xc/v` exceeds H. No distribution of the chosen roots modulo k is needed. ∎

## 2. Supply with the two factors present

Choose in order: sufficiently small fixed `γ>0`, then sufficiently small `0<η<.05`, then sufficiently large odd m (partition into J nearly equal banks), then `C` so large that `P≤U^{min(γ,η)/10}` and `U^γ>L³` (for the deletion at primes above Z below). Take the primes of P all `7 mod 12`, split for `−p`, **excluding divisors of `p+1`**. To see availability, apply the Dirichlet GRH estimate for log-weighted prime sums to the progression projector and the sign `(−p/r)` on `(L⁸,2L⁸]`: all twisted characters remain nonprincipal by ramification at p. The error `O(L⁴ log²(p L⁸))` is negligible compared with the main term `≫L⁸`. The excluded primes cost at most `log(p+1)` in log weight. In particular `P≡1 mod 3` and `P≡3 mod 4`.

Choose one class of t modulo `4P` with the two requirements in §1. At each r the two opposite roots have **opposite** Legendre signs `(t/r)`, so we can make these signs nonconstant on every bank. Then by reciprocity

    (r/a)=−(t/r),       (r/b)=(t/r).                                  (4)

Here the left symbols are Jacobi. In particular neither total vector is trivial on a bank, nor is their product. The two numbers a,b are coprime since their difference is `2P` and each is a unit modulo `2P`.

### 2.1. Roughness, gcds and a divisor gap

Require `a,b,(a−1)/2` free of primes `≤Z=U^γ`. They are odd, and units at every prime r of P: in particular `a≡1 mod r` would imply `t≡1` and `r|p+1`, excluded above. At each odd prime l outside P the forbidden t classes are `P,−P,P+1 mod l`, giving `ν(l)=3` except `ν(l)=2` at divisors of `2P+1` (including 3); put ν=0 at 2P's prime divisors. For

    W(z)=∏_{l≤z prime}(1−ν(l)/l)

we have `W(Z)≫(log U)^{-3}` by Mertens. The lower fundamental lemma in dimension three gives at least

    c₀ (U/P) W(Z)                                                     (5)

survivors, for some absolute `c₀>0`. Indeed the dimension bound with uniform constant follows from `ν≤3`, treating 2,3 separately. At squarefree n supported on sieve primes the remainder is `O(3^ω(n))` by CRT on the chosen progression. Level `U^.1` suffices if γ is small enough, with negligible total error by the elementary divisor bound.

For these survivors `(b,x₀)=1`: `4x₀≡(4P+2)H mod b`, H is prime to b by `4PH=p+ab`, and `2P+1<Z`. A prime dividing `(H,x₀)` divides `a−1` by `4x₀=(4P+2)H−b(a−1)`; it is odd and must divide `p+2P+1` by reduction modulo that prime. Above Z these `O(L)` primes together exclude only `O(L(U/(PZ)+1))` choices by CRT, negligible in (5).

Discard also any t for which a or b has a divisor w in `[U^{1/2−η},3U^{1/2}]`. For each such w, necessarily free of primes through Z, requiring it to divide the selected factor gives one t class modulo `4P w`. Its length is `≫U^.4`; applying the same sieve (upper bound) to that progression costs `≪U W(Z)/(P w)` uniformly. The sum of `1/w` over these rough integers is `O_γ(η+1/log U)` by dyadic summation: the upper sieve for the integers gives `O_γ(D/log U)` in each dyad about D there. In both upper sieves one may use level `U^.1` as above. Thus choose η small enough after γ to lose at most a quarter of (5). In particular **every** divisor of a or b has its smaller member of the complementary pair `≤U^{1/2−η}`. Constants throughout these deletions are uniform in m,C subject to the size assumptions.

### 2.2. Rank deletion

In one bank with prime product B and number of columns n, failure would give a squarefree divisor `f>1` of k with all `(r/f)=1` there. Write `f=f_a f_b` according to a and b. For `j=a,b` put `s_j=min(f_j,j/f_j)`. By (4), `s_a=s_b=1` is impossible: the three nonempty choices of whole factors all have nontrivial sign. Otherwise the pair satisfies

    (r/s_a)(r/s_b)=(r/a)^i (r/b)^j        for every r of B,          (6)

for some `i,j∈{0,1}`, indicating the two complement choices. This holds even with prime powers dividing k, since Jacobi signs invert to themselves. Both s are 1 or Z-rough in `(Z,U^{1/2−η}]`; they are coprime. For fixed such s the congruences `s_a|a, s_b|b` give one progression modulo `4P s_a s_b`. Its length is `≫U^η`. On this progression the count surviving the roughness test is at most

    O_{γ,η}( U W(Z)/(P s_a s_b) ).                                   (7)

Indeed use upper sieve only to `Z′=U^{γ′}` with sufficiently small fixed `γ′<min(η/100,γ)`, level `U^{η/2}`; the relative product `W(Z′)/W(Z)` is bounded in terms of the exponents by the same dimension bound. No s removes any of the sieve primes. The accumulated remainder for each progression is negligible **relative to its own upper bound**.

For one nonunit s-variable (meaning here `s>1`) the total harmonic weight of Z-rough numbers in the range in any single reduced class modulo `4B` is `≪_γ 1/B`. Indeed each dyad starting at `D≥Z/2` costs `O_γ(1/(B log U))` by upper sieve to `U^{γ/100}` at level `U^{γ/2}` on the progression there; `B≤U^{γ/10}`. Removing the primes dividing `4B` from this sieve costs only an absolute factor, since the primes of B exceed `L⁸` and m is fixed. The same weight summed without classes is `O_γ(1)`. Hold one s fixed and vary a nontrivial one. For each choice of its odd class mod 4, (6) prescribes one Legendre sign at each prime dividing B by reciprocity. Therefore at most `2φ(B)/2^n` classes remain. Dropping coprimality after (7) for this harmonic upper bound, the sum of `1/(s_a s_b)` is `O_γ(2^{-n})` even after summing the four complement choices and which variable is nontrivial.

Consequently the loss relative to (5) is `O_{γ,η}(2^{-n})` per bank. Take m sufficiently large for all J together and C as specified. This proves §1. The repeated use of the divisor gap before (7) matters: bounding the product of the smaller factors by `√k` alone might leave a progression of length less than one. ∎

## 3. What remains

At v=1, II, small d, the last congruence is `k|1+d c²`, with `d|P`, exact debt c and `h=(1+d c²)/k`. The bank is composed of primes split for `−p`, but the terminal claim is only a choice of a square root and its lifts. Even when `d|x` this does not put c into the budget of x. The level `(2)` does not retain an integral slot by design; no cancellation of the factor `c²` in (1) is forced. Polylogarithmic shift price and debt alone also do not imply the retained-slot and nested-credit hypotheses of [HINGE](../z132/HINGE.md) §6. The proof does not transfer from an arbitrary incoming minimum, nor supply divisors for an independent accepting criterion at this same p.

## 4. A repeated split, with no new root-location test

This second result uses a different parameterization. Start at the **last** lift. Take positive `G₀,d₀,y₀` with `4|d₀`, both `G₀,d₀/4` squarefree, and

    A=G₀d₀,      n=4A−1,      n|4G₀ p+y₀²,      y₀>1.               (8)

These are the conditions at an arriving Type II lift of quotient h=1 (with the stated factor restrictions). Define for j increasing **backwards** from the end

    G_{j+1}=d_j/4,     d_{j+1}=4G_j,     y_{j+1}=d_j y_j,
    u_j=d_j y_j,       R_j=G_j u_j²,     k_j=(p+4R_j)/n.              (9)

Then `G_j d_j=A`, coefficients and gcds alternate with period two, and

    R_{j+1}=4A R_j,      y_{j+2}=4A y_j,      k_{j+1}=k_j+4R_j.     (10)

Suppose `n≤p^.06` and retain all j with `u_j≤p^.08`, assuming the first such j exists. For sufficiently large p, every k_j retained is a direct level and

    x_j=(p+k_j)/4=A V_j,    n V_j=p+d_j y_j²,    k_j=V_j+d_j y_j².

Indeed `4G_j d_j≡1 mod n` and (8) give integrality at j=0, then (10) at all j. The formulae follow by substitution; `R_j≤p^.22` and `n>1` give `k_j<p`. We have `(y_j,V_j)=1` by primality and size, so the displayed lift `G_j,u_j` has exact credit A and debt y_j. The second denominator `pA` is the same at every step. By [CHARGE](../z129/CHARGE.md) §3 (2) these are **unrestricted minimum debts** at their respective levels: the coefficient is squarefree, `x_j/k_j≤n`, `k_j≥p^.94`, and the two left sides are `O(p^.28)` and `O(p^.88)` respectively. The second exponent uses `.12+2·.22+4·.08=.88`.

Read (9) **forwards**, from `j+1` to j. The old debt `y_{j+1}` is literally the new raw root `u_j`; the exact gcd d_j removes a factor of it, at least four and dividing the new credit. Even the lift prices `A y_j` strictly fall. This is the first position `R′=R/(4A)` of SMALL §2, here used at every step without assuming the size cutoff in that classification. It is not a transition from arbitrary minima: (8) and the repeated product in the earlier debts are designed jointly. In particular a prime factor of y₀ not dividing A is never credited.

**Polylogarithmic end at every sufficiently large hard p.** There is a prime `L²⁰<n≤2L²⁰`, `n≡15 mod 32`, split for `−p`, with `B=(n+1)/16` squarefree. Indeed project onto this progression and sign by Dirichlet GRH as in §2. For each odd prime `l≤L²`, imposing `l²|B` costs the fraction `1/φ(l²)` of the main term by the same estimate, with log-weighted error `O(L¹²)` per l. The sum of fractions is at most `∑_{i≥3}1/(i(i−1))=1/2`. Larger squares cost `O((L²⁰/L²+L¹⁰) log L)` in log weight, counting integers, and B is odd. This proves existence.

Use `G₀=1,d₀=4B`. Choose any unit root of `−4p mod n` for y₀. Given **any** class modulo `M≤L^F` coprime to n (meaning `(M,n)=1`, F fixed), one can take y₀ in that class with `1<y₀≤2nM` by CRT. Then (9) has `≫log p/log log p` steps. At the largest retained j, `u_{j+1}=d_{j+1}u_j>p^.08`, hence `y_j>p^.08/(4A)` by (10), and the terminal minimum is polylogarithmic. This includes choosing y₀ divisible by any fixed power of A, but not an arbitrary individual y₀. At the same n, paying at `pA` still asks for positive `v w|A` with `n|p v+w`, exactly SMALL §1 (3) at t=1. The repeated lifts do not give that pair. The sign supply fails at unit squares as in F1; the arithmetic uses 4 throughout and has no implication on the other screens.

## 5. No factor hypotheses for a two-step compression

There is a simpler second-position variant of §4, useful also at an *existing* end. It corresponds to the second ratio of SMALL §2 (5); here we impose no size relation between the debt and the label, and calculate the entire backwards orbit inside the direct lock.

At any direct Type II lift with squarefree G put

    u=d y,    A=Gd h,    n=4A−1,    n k=p+4Gu²,
    x=Gd V,     n V=ph+d y²,         y>1.                             (11)

The equations follow from (1). For `i≥1` set `u_i=(4A)^i u`, `k_i=(p+4G u_i²)/n`, `x_i=(p+k_i)/4`. Assume `n≤p^.06` and retain indices with `u_i≤p^.08`. Since `4A≡1 mod n` all k_i are integral, strictly increasing and direct by size as in §4. Now

    n x_i/G=(A/G) p+u_i²,    d_i=(u_i,x_i/G)=A/G,
    credit A,   h_i=1,   debt y_i=4Gd (4A)^{i−1} y.                 (12)

Indeed `G|A`, `A/G|u_i`, `(p,u_i)=(n,u_i)=1`. The same lock estimate as in §4 applies at every retained index, as well as (11) if `u≤p^.08`. This works also with `y=1` in (11) when the starting data already pay (then minimum one is automatic).

Read this orbit downwards, with `y_i→y_{i−1}` for positive preceding indices, finally `y₁→y`. It retains the second denominator pA. Each arrow credits **A** from the old debt, except the final one which credits **Gd**. Unlike §4 the new raw root is **not** the old debt: it is `u_{i−1}=y_i/(4G)` (take `u₀=u`). The debt ratio is four times the new credit, while the price falls by **exactly `4A`** every time, including on the last step since the last price is `Gd y`. But the residual y need never divide A, and the same A is reused, not accumulated by multiplication. In particular with `h=1` and `(y,A)=1`, every positive-index debt is a multiple of A and **no** such debt is covered in full. At a polylogarithmic label and polylogarithmic starting u there are `≫L/log L` steps up to the cutoff and the largest debt is `≥p^{.08−o(1)}`. This does not derive small debt from an arbitrary large one: the choice of the end precedes that of the opening.

**Credits of the minimizers.** In (11) in the lock range (`y>1`), every minimizer has coefficient `G e²`, root `u/e`, gcd `d/e` and credit `Gd e` by the equality case of CHARGE §3. Hence `e|d` and `e|V`. Conversely each `e|(d,V)` gives such a lift since `(V,y)=1`. Now `(d,V)=(d,h)` by `nV=ph+d y²` and `(n p,d)=1`. Thus the largest available credit is `Gd (d,h)`; for `h=1` the minimizer is unique. This last assertion applies also to §7.

### 5.1. Application to [FALL](FALL.md) §§5–6 (at `a1acb1396`)

Use that note's letters locally, in its range of sufficiently large least nonresidue ℓ. Its supply and count statements are inputs, not rederived here. At its first label `n=4Gd−1`, take the squarefree reduction `G=G₀ a²`, root `a d H` and gcd `a d` in (11), so the coefficient there is G₀, quotient a and debt H. At the second label `m=4H−1`, take coefficient g, root `(H/g)b`, quotient 1 and debt b. At the additional standard-branch level with this same m, use coefficient g, root `4D w`, gcd `4D c`, quotient `4J/c` and debt `w/c`. This last quotient follows from `H=16gD J` **after** square reduction; FALL's `J/c` is for the unreduced coefficient `16g`. The parameters are polylogarithmic by its §5 including the GRH least-nonresidue bound. Thus (12) applies independently at all three ends regardless of square factors of any of the displayed gcds. In particular prepend it at n and the strict **whole** transfer `H→b` still works. Prepending instead at m does not make that transfer arrive at the top of the prepended chain.

At the standard b write `z=4D w` as in FALL. The *other* direct orientation for `m k₂=p+4g z²` is to take m itself as the level. It gives the lift `G=g,u=z` iff `g|p−1`, since `m≡−1 mod 4g`, g is squarefree and `p≡1 mod 8`, so `g|p−1` is equivalent here to `4g|p−1`. Its debt is `z/(z,(p+m)/(4g))`; thus this lift pays exactly when

    m≡−p mod 4gz   ⇔   p≡1 mod 16gD   and   w | (p+m)/(16gD).       (13)

This is the reduced-coefficient version of the complementary test of [BACKBANK](BACKBANK.md) §2 at `b75bf05ae`, not the test `w|J` of the original orientation. The unreduced coefficient `16g`, root `D w` would instead need `64gD w|p+m`. Neither y-scaling nor the second negative prime in FALL forces (13). At the **fixed second denominator** instead, `p(n+1)/4` pays iff some positive `s t|(n+1)/4` satisfy `n|4G t−s H²`, by SMALL §1 (3) and `H²≡−4pG mod n`. The analogous test at m is `s t|H, m|4g t−s b²`. These tests do not vary with the particular chosen root of the same quadratic; the many b at one m are not independent attempts on its fixed second denominator.

## 6. Linking the two scales and collecting several debts in one new credit

Notation is local to §6: a,b are exponents, F the final credit, D a fixed log exponent, J a prime count, Z a spacing parameter, t the auxiliary multiplier in (17), and q the large prime in §6.3. Write ℓ for the least quadratic nonresidue mod p. It is an optional marker for a subsequent sign test, not a payment certificate. Fix `0<a≤.08`, `f≥1`. Write `w=log L`. Take **one** k of §§1–2 (with `Cγ>100`, one bank suffices), and fix the orientation II with v=1 and a small gcd `d_*|P` giving `−1/d_*` square at k. Take n as at the end of §4, `A=(n+1)/4`. Thus `(A n,k)=1`. We will use (12) with `G=1,d=A,h=1` at the last lift and at all earlier indices. Here a is an exponent, not the factor in (2). Put

    y_i=(4A)^i y,     k_i=(p+4A² y_i²)/n,     i=0,...,j,
    j=floor(log(p^a/(2AX))/log(4A)),          c=(4A)^{j+1} y.        (14)

Here `k_i` are **not** the opening level `k₀` of (2), which we call `k_open` in this section. The following chains have one full-credit move from §1, a sequence of strict **partial** drops at **unrestricted** minima by §5 (the first of them has c as external input, not an asserted minimum at k), and then a strict **whole** move to another unrestricted minimum:

    k_open        k          k_j           ...     k_0      new level
    (1,H)  →  (PH,c)  →  (A,y_j)  →  ...  →  (A,y)  →  (F,z).          (15)

Pairs are exhibited credit and debt; the last arrow releases the second denominator. At k we use a **long** lift because c is chosen as a root in a prescribed class. It is **not** minimizing: §1 gives minimum `≤2k` there, whereas `c=p^{a+o(1)}` and the minimum at the following level is `y_j=p^{a+o(1)}`. Thus the minima are not monotone. Only `k_j,…,k_0` and the new level are locked here. Prices `H → PHc → Ay_j → … → Ay → Fz` are not monotone either; already `PHc=p^{1+a+o(1)}` and the shift price at k is `(1+d_* c²)/k=p^{2a+o(1)}`. The two versions are:

1. **Polylogarithmic end.** For a sufficiently large fixed D depending on f and the constants in §1, take `X=L^D`. We can have `X<y<2X`, `A|y`, `F=y`, `1<z<4y/⌊w⌋`. In particular the final move credits the whole last debt and retains the preceding credit as a divisor. One may require the least nonresidue ℓ to divide y as well.
2. **Larger final credit.** Take `X=p^b`, `0<b<min(a,.04)` fixed. Let

       J=⌊log X/(10⁴ w)⌋,    r=⌊J/(10⁵ w)⌋,    E=(4A)^r,    Z=exp(.001J).

   We can have `X<y<2X`, `F=Ey=y_r`, and `X/Z<z<2X/Z`. The last arrow can land in **any** prescribed residue class modulo `M≤Z` coprime to its complementary label `4F−1`, even after fixing that label. In particular it can require `ℓ|z` since every prime of the label in §6.3 exceeds ℓ. Here `1≤r<j` eventually, and the final credit absorbs **all** the debts `y_i` for `0≤i≤r`, and **all** lift prices `A y_i` for `0≤i<r`, by divisibility. It divides every older `y_i` in (14) and c. For any prescribed `δ<1` one can fix a,b with `b/a>δ`; then this divisor exceeds the δ-th power of each of those older debts. This is a fraction **of log height**, not a constant fraction of the integer. It does not cover H at the opening or give whole coverage at every intermediate arrow. The first and last debts in the repeated part are still powers in this version.

The factor catch-up is by a new chosen label, not a product of credits at past levels. It gives no extra descent just by counting the number of arrows: at debt `y_r` one could also take the final arrow immediately, without passing through `y_{r−1},...,y`.

### 6.1. Compatible classes

Both versions can impose `y≡v₀ mod D₀`, `D₀≤L^f`, with `(D₀,knE)=1`, `(4E v₀−1,D₀)=1`, additionally `(D₀,A ℓ lcm(1,...,⌊w⌋))=1` in version 1 where `E=1`. Use ℓ only here and for the optional marker in version 2; `ℓ≪L²` by the Dirichlet GRH least-nonresidue bound (as in [SWAP](../z128/SWAP.md) §2). Require

    n | 4p+y²,      k | 1+d_* c².                                      (16)

These are one or two local choices of orientation at each prime power of nk, and at least one of the opposite unit roots for y avoids `4E y≡1` at the underlying prime. Choose one such orientation at each. In version 1 impose `A ℓ lcm(1,...,⌊w⌋)² | y`. In version 2 there is no need to impose a condition at ℓ. These are compatible CRT conditions giving `y≡y_* mod B_*` with `B_*≤L^{2C+O_f(1)}`, `4E y_*−1` a unit modulo `4E B_*`. For version 1 use PNT for the lcm bound. This fixes a **root class**, not a lift minimizing at k.

For every such y, (16) gives (1) at k with `G=x/d_*,d=d_*,v=1`, exact debt c, credit PH. It also gives (11) at `k_0` of (14) and all the subsequent identities (12), since `4A≡1 mod n`. All retained `u_i=A y_i≤p^a` by j's definition, and `p^a/(2A)<c≤4p^a`. Thus the inequalities needed for (15) through y hold. In particular `c<H` for large p. The repeated levels are distinct, of size `∼p/n`; `k_open∼p/(2P)` is distinct as well by m large in §2 and the sizes of n,P. The new complementary label below is much larger than n and of size `p^{b+o(1)}` in version 2, polylogarithmic in version 1; it gives a direct level much larger than k and distinct from the opening (choose D large in version 1).

### 6.2. The last arithmetic test

Set `q₀=4F−1`. It suffices to find a positive integer t with `t²|F` and a z as desired, with

    q₀ | z²+4p t²,       (z,t)=1.                                    (17)

Indeed use `G=t², d=F/t², u=d z, K=(p+4G u²)/q₀` in II, so `x′=F V`, `q₀ V=p+d z²`, `(z,V)=1`. The coefficient-one reduction with root `t u` has the same debt z since `(t u,x′)=td`. The lift (17) itself has credit F and quotient one. The earlier lock applies after reduction: `q₀≤p^.06`, `t u=Fz/t≤p^.08`, since `b<.04` and `E,Z=p^o(1)`. Compare §4's size calculation, which requires only `k≥p^.94`, `x/k≤p^.06`, squarefree coefficient `≤p^.06`, root `≤p^.08` and debt above one. There is no claim of retaining a denominator in the new lift.

**Version 1.** Choose `X<y<2X` in the required class with `q₀=4y−1` prime split for `−p`. In its progression the GRH log-weighted main term is `≫X/B_*` with error `O(√X L²)` as in §2. Choose D larger than twice the exponent bound for `B_*` plus 20. Exclude all prime divisors of `1+4p i²` for `1≤i≤⌊w⌋`, costing `O(wL)` log weight. For a root z₀ of `−4p mod q₀`, the shortest circle gap among multiples `0,...,⌊w⌋` gives `1≤t′≤⌊w⌋`, `0<z′≤q₀/(⌊w⌋+1)`, `z′≡±t′z₀ mod q₀`. Divide both by their gcd (a unit mod q₀), giving t,z of (17); z cannot equal one by the deletion, and `t²|F` by construction. This proves version 1.

### 6.3. Collecting old factors with a prescribed last debt class

**Version 2.** Adapt [CHARGE](../z129/CHARGE.md) §4's CRT cosine argument. Choose J distinct primes in `(L^200,2L^200]` split for `−p`, avoiding `4E B_*`, and write S for their product. The same GRH estimate supplies them; `log S=(.02+o(1))log X`, `log E≤.0003J` eventually. Take

    q₀=S q=4E y−1,     X<y<2X,       y≡y_* mod B_*,

with q prime split for `−p`. This is one reduced progression modulo `4E B_*` for q. The primes are relatively equidistributed on units modulo S: on this interval of scale `Q=4EX/S=X^{.98+o(1)}` even the joint modulus `4E B_* S=X^{.02+o(1)}` permits the GRH error `O(√Q L²)` against log-weighted main term `≫Q/(4E B_* S)` per class. We may sample with log weights.

For each integer `1≤M≤Z` coprime to S and any class v mod M, take independent uniform root signs for `z²≡−4p mod q₀`. The normalized representatives of `(z−v)/M modulo q₀`, divided by q₀, have absolute Fourier coefficient at frequency i bounded by

    ∏_{l|S prime} |cos(2π i z_l (M(q₀/l))⁻¹/l)|,

where `z_l` is any fixed unit root mod l and the inverse is taken mod l. Indeed the translation contributes only a phase, and q's factor can be omitted. Here `q>Z`. For `1≤i≤exp(.03J)` only `o(J)` primes of S divide i. By the unit equidistribution in q, averaging the nonnegative product costs at most `exp(−.33J)` for large p: the inverses are independent uniform units in the model, with mean squared cosine at most 1/2 for each prime not dividing i. Markov at `exp(−.1J)` and a union bound over i,M therefore give a single q for which all these coefficients are small, uniformly also in v. Erdős–Turán bounds the discrepancy by `O(exp(−.03J))`. With `0≤v<M` the normalized arc for `X/Z<z<2X/Z` has length `X/(Z M q₀)≥1/(8 E Z²)` and lies inside the unit interval. This dominates the discrepancy and gives (17) with `t=1` for every required class. All of these choices are at the same p. ∎

## 7. A credit larger than the square root at **every** step

This version uses no prescribed old labels, slot retention, or non-minimizing lift. The key is to choose a product of **two** primes as the next label and estimate the inverse of that product **plus one**, not the product alone. We keep p fixed. In addition to the GRH and elementary inputs above, this uses the classical Weil bound for a one-variable rational additive sum over a prime field and completion of an interval, spelled out below. No Hughes input.

### 7.1. Statement

Put `η=.995`, `β=.89`, `M₀=p^.02`, `M_{i+1}=M_i^η`. Let R be the largest index for which `M_R≥L^10000`, so `R∼log L/|log η|`, `M_R<L^{10000/η}`. Even `p^.02≥L^10000` requires `log p` on the order of eight million or larger on this asymptotic branch. At all sufficiently large hard p there exists a chain of Type II direct lifts at distinct levels K_i, with **unrestricted minimum debt** `y_i` and exhibited credit `F_i` for `0≤i≤R`. Its properties are

    m_i=4F_i−1 ∈ (M_i,4M_i],       y_i ≍ M_i^(η+β) = M_i^1.885,
    y_i=F_{i+1} s_i,                M_i^β<s_i≤2M_i^β      (i<R),
    F_{i+1} > y_i^.525,             y_{i+1}/y_i ≪ M_i^(−.009425).      (18)

Thus the first minimum is `≍p^.0377`, the last polylogarithmic. The exhibited minimizer's new credit **itself divides the old debt** and exceeds its square root by a power (`.995/1.885>.527`), not just an upper bound allowing such credit. The other factor s_i is smaller but **not** carried. This is not a chain of whole-debt decreases. In particular the next debt is in general much larger than s_i. The prime factors of a new credit need not be new primes.

Construct forward, starting with m₀ only. At each step fix **any** one root `r_i` of `−4p mod m_i`, then choose `m_{i+1}` and settle the actual preceding debt `y_i≡r_i mod m_i` together. There are `≥M_i^.87` distinct next labels even with the following prescriptions on an auxiliary modulus `D≤M_i^.002`: specify any class of s_i modulo D and any class `f₀` of `F_{i+1}` modulo D with `(4f₀−1,D)=1`. Every such continuation meeting the two-prime conditions below can continue in turn. At the end take any one root `r_R mod m_R` and `y_R≡r_R` in any further class modulo `D≤M_R^.8`, `(D,m_R)=1`. For example one can require the least nonresidue ℓ in every debt and every credit after the first (`ℓ≪L²` as in §6).

**Arithmetic.** Each m_i will be a product of two distinct primes split for `−p`, of sizes `(M_i^.25,2M_i^.25]` and `(M_i^.75,2M_i^.75]`, respectively `1,3 mod 4`. The initial choice follows by the same GRH estimate as §2. With the indicated root data take

    G=1,   u=F_i y_i,   K_i=(p+4u²)/m_i,   x_i=F_i V_i,
    m_i V_i=p+F_i y_i².

These are (11) with h=1 since `4F_i≡1 mod m_i`, and the gcd is exactly F_i. The bounds `m_i≤p^.06`, `u≤p^.08` are immediate from (18), since `.02·2.885=.0577`. Thus §4's same lock estimate applies. The levels strictly increase since `K_i∼p/m_i` uniformly and `m_i/m_{i+1}≫M_i^.005`. At the terminal index CRT gives y_R in `(M_R^1.885,2M_R^1.885]` since `D m_R≤4M_R^1.8`. The size and drop in (18) follow from the dyads, with constants **independent of the index**, as does the power inequality. It remains to justify the simultaneous choices of a credit and a root on the previous level.

### 7.2. A product-inverse arc

Write `m=m_i`, `M=M_i`, `r=r_i`. For primes a,b in

    (U,2U], (V,2V],        U=M^(.25η),   V=M^(.75η),

require splitting for `−p`, and

    a≡1 mod 4D,     b≡4f₀−1 mod 4D.

These are unit classes; the sizes of the two allowed prime sets are `≫U/(D log M)` and `≫V/(D log M)`. Indeed the log-weighted main terms dominate `O(√U L²), O(√V L²)` uniformly since `M≥L^10000`, and the twist remains nonprincipal. Writing `m=q₁q₂` with primes in the indicated dyads in increasing order, `a≤2U=2M^.24875<M^.25<q₁` and `2q₁<b≤2V=2M^.74625<M^.75<q₂` eventually. Thus a,b are units mod m, `2U<q₁`, `M^.116<q₁` and `(D,m)=1`. Put `m_{i+1}=ab`. To settle y_i we require

    (ab+1) s_i ≡ 4r mod m.                                           (19)

Remove pairs with `(ab+1,m)>1`; at most `O(U(V/M^.25+1))` integer pairs are removed, negligible against the prime counts. This uses the two prime factors of m, each at least `M^.25`.

For **any unit** e mod m let `T(e)` sum `exp(2πi e·(ab+1)⁻¹/m)` over the remaining prime pairs. Then

    |T(e)|² ≪ V ( U V + U² √M log M ).                              (20)

Apply Cauchy–Schwarz with b as the outer variable and extend the outer nonnegative sum to every integer in its interval. Give summands with a nonunit denominator value zero. The diagonal costs `O(U V)` inside parentheses. For distinct a,a′, the inner b-correlation is an interval sum of the rational phase

    e ((a b+1)⁻¹−(a′ b+1)⁻¹) mod m.

At either prime dividing m, a,a′ are nonzero and distinct since `2U<M^.25` eventually. On completing in b, every linear twist has two distinct simple finite poles over that field, even at frequency zero. Hence the rational function is not of Artin–Schreier form (a pole of a nonconstant `f^l−f` in characteristic l has order divisible by l). The rational additive Weil bound (Bombieri–Perel'muter, sum of pole orders plus number of poles minus two) gives `≤4√l` for the complete sum excluding the poles: at most three simple poles including infinity, with at most a unit correction if infinity is regular. By CRT the complete sum at m is `O(√m)`, with the local scalar in the additive character a unit. The normalized Fourier coefficients of the b-interval have absolute sum `O(log m)` by the geometric series, since `V<m`. This proves (20) for arbitrary subsets of the indicated primes, with no character sum in p needed at this step.

Dividing by the surviving pair count gives relative bound

    ≪ D² (log M)^3 ( U^(−1/2)+M^.25 V^(−1/2) ) ≪ M^−.118.

Indeed the two powers before losses are `−.124375,−.123125`. Write `s_i=s₀+D j` in the desired class, `0≤s₀<D`. The normalized representatives of

    j≡D⁻¹(4r (ab+1)⁻¹−s₀) mod m

therefore have discrepancy `O(M^−.115)` by Erdős–Turán through `⌊M^.116⌋`: every frequency here is a unit since m's smaller prime exceeds `M^.25`. The target arc for s_i lies inside the representative range and has length `M^.89/(Dm)≥M^−.112/4`. Thus `≫U V M^−.112/(D² (log M)²) ≥ M^.87` pairs work for large p. They yield distinct labels by the disjoint prime dyads and unique factorization. Equation (19) proves the required root condition. All constants are uniform as the index changes because `M≥L^10000` throughout. This proves §7.1. ∎

**Why the inverse matters.** Prescribing m and the next label independently would leave a unique residue of s_i modulo m, on an interval shorter than m. Taking the crude CRT scale `s_i≍M_i` instead gives log-credit fraction `η/(1+η)≈.4987`; here it is `η/(.89+η)≈.5279`. Even ignoring marker and log losses, optimizing the split in this termwise bound alone with `η→1` gives relative saving at most `M^{−1/8}` in (20) after normalization (balance `U^{−1/2}` and `M^{1/4}V^{−1/2}` at `U=M^{1/4}`), hence a fraction approaching `1/(1+.875)≈.5333`, not one. This is a comparison of estimates, not an impossibility result. In contrast, (20) uses the **location** of the root induced by one factor of the new credit. It buys a power over the elementary CRT threshold here, not a single prescribed factor s_i, and it has no sign conclusion for the unknown primes of `p+K_i`. One cannot delete the final cofactor by setting `s_i=1`: the interval would then cost `1/m`, beyond the displayed discrepancy.
