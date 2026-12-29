# SIGN — after paying the first minimum, only one bit per multiplier for the second

## §0

Result: At every sufficiently large hard prime, one can transfer between two unrestricted direct minima `H→b` with **all** of H paid, arranging that, simultaneously for every `s≤(log p)^.1`, a second such Type II drop at complementary label `4bs−1` is available precisely when that label is a nonresidue at p.

Result (§5): In a different table, whole-debt links between unrestricted minima repeat any fixed number of times down to debts of order `(log H)^β`, β>1, off a power-saving exceptional count per H consecutive integers. For a growing number of steps the saving weakens. Below log exponent 1 a power saving for these bands fails.

Label: §5 PROVED rel. PNT in the fixed class 3 mod 4, CHARGE §3 and elementary Bernoulli moments; sharpness obstruction additionally rel. Dirichlet GRH. §§1–4 PROVED relative to Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; deductions not formalized), its classical prime-character estimate, PNT, reciprocity, CRT and Erdős–Turán. Uses [CHARGE](CHARGE.md) §3 at `8c30c331b` (lock, elementary). The sampling adapts [DEFECT](../z128/DEFECT.md) §3, and the rank count [REVERSE](../z128/REVERSE.md) §3.

Scope: The equivalence concerns Type II recipients at the indicated label, with **arbitrary** lifts. No guarantee that the bit is favorable, no compactness, no iteration to debt 1 and no ES proof or disproof. New credit absorbs the previous debt, not all previous credits or their product. The common feature of these minima is the link between them; small unlinked minima cost much less.

Scope (§5): Almost all only at primes `p≡1 (4)`, absolute exception count relative to interval length H, not to the prime population (which at a large shift could be smaller than the allowance). Power saving is for the chain relaxation only, not for the ES exceptional set. No pointwise assertion in §5.

Review: Independent cross-lab Opus reviews, all ACCEPT-WITH-FIXES. [A](../../data/z129/xreview/REVIEW_SIGN_OPUS.md) `d6356e692` and [B](../../data/z129/xreview/REVIEW_SIGN_OPUSB.md) `46fb38c14` checked §§1–4 at `d7d5ef947` and CHARGE §3 by hand, including the rank obstruction; A replayed 183 locks and 1,232 §4 toy constructions. CHARGE was separately reviewed and integrated at `885ec88aa`. [C](../../data/z129/xreview/REVIEW_SIGN_OPUSC.md) `1a0f551cb` and [D](../../data/z129/xreview/REVIEW_SIGN_OPUSD.md) `271887f8b` checked §5 at `caf8aa316`, its arithmetic, lock input, conditional moments and transfer including the growing lengths, with toy replays (C: eight exact minima). Neither asymptotics nor external inputs are certified by the replays. Edits below not re-reviewed.

Triage: NULL (partial forcing).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No prime `3 mod 4` split for `−p`, and no negative bit.|
|F2 numerator eight|The coefficient 4 is a square; `4bs−1` gives the reciprocity of every letter, including 2. No even multiplier or conclusion at 131,241.|
|F3 composites|Prime p used for the sign projections and gcds. No prediction at 4545.|
|F4 restricted|Even a second drop need not give an integral solution, much less ★ or II₁. No assertion about a small p or a prescribed first denominator.|

**Screen.** This does not infer a single tied divisor from a count of unrelated roots. The second transition uses *only factors of the actual first unpaid integer*, chosen after it is known. Its bit is not replaced by a random sign. In §5 even a single link requires a square root of the negative input times 4 at a prime 3 mod 4 larger than its positive successor, impossible for an odd square. The gcd test there uses primality of p; no numerator-eight or restricted-line payment is inferred. The estimates are asymptotic and numerically vacuous at accessible sizes.

## 1. Statement

For one prime p in the six Mordell classes and `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Minimize the debt over the direct data of [SWAP](../z128/SWAP.md) §1:

    T=1 or p,  G|x,  u>0,  k|T+4G u²,  d=(u,x/G),  debt=u/d,  credit=Gd.

All variables are positive integers; G need not be squarefree. Debt 1 suffices for ES. In II (`T=p`) call `t=(p+4Gu²)/k` the complementary label. Then `t≡−1 mod 4Gd` since `k≡−p mod 4Gd` and `p∤Gd` (indeed `x<p`). Write `χ=(·/p)`. For a given minimum h we require `h|Gd` at the successor and a strictly smaller minimum, allowing it to release the earlier credit. We do not require a fixed coefficient or a shared label.

**Theorem.** Set `L=log p`, `X=p^.05`, `A=⌈L^.35⌉`, `B=(A!)³`, `S=⌊L^.1⌋`. For sufficiently large p there are `X^{1−o(1)}` distinct b in `(X,2X)` divisible by B, each with a pair of levels

    k₀=(p+4H²)/t,      k₁=(p+4H² b²)/m,      m=4H−1∈(32X,64X],          (1)

where `t≤L^8` is a common prime and the indicated II lifts with G=1 have `(credit, minimum debt)=(1,H),(H,b)` respectively. Thus the first move pays the entire old price H. For each of these b and **each** `1≤s≤S`, put `n=4bs−1`. The following are equivalent:

1. `χ(n)=−1`.
2. There is an exhibited Type II lift (possibly nonsquarefree coefficient) with complementary label n, credit a multiple of b and debt `≤4bs/(A+1)`, attaining the unrestricted minimum at its own direct level.
3. There is any Type II direct lift with complementary label n.

The credit in 2 can be taken between b and bs, and exactly b for `s=1`. All the indicated minima are over both types, with no ceiling on credit. The second improvement when available is at least a factor `≫L^.25`. The new direct levels in the theorem mean the levels of the indicated lifts, not minima across different levels.

## 2. Many arrivals with a common auxiliary product

Fix a prime `t≡3 mod 4` with `χ(t)=−1` in `(L^8/2,L^8]`. Throughout, a split prime l means `(−p/l)=1`. Such t exist by the PNT and the log-weighted prime-character error `O(√Y log²(DY))` under GRH at size Y and nonprincipal modulus D, expanding the two signs modulo 4 and p. The same estimate supplies more than `J=⌈L^.6⌉` distinct split primes in `(L^20,2L^20]`; discard those dividing any `64p s²+1` for `1≤s≤S` (at most `O(S L)` primes), fix J of the remaining primes and let P be their product. In particular `PB=p^{o(1)}`.

As in CHARGE §4, prescribe m in one reduced class modulo `M=4t rad((t+1)/4)` so that `m≡3 mod 4`, `p+4H²≡0 mod t`, `(H,(t+1)/4)=1`. At t choose an orientation avoiding `4H≡1`; at odd primes of `(t+1)/4` avoid `H≡0,1/4`; at 2 take H odd. This uses `(P,M)=1`. Take `m=Pq` with q a split prime in `(32X/P,64X/P]` in the resulting class modulo M. There are `≫X/(P φ(M)L)` choices, and q is equidistributed on units modulo P to relative error `p^{−.025+o(1)}` in each class, by the same GRH estimate in the combined progression (the twist ramified at p is nonprincipal). The primes of PB are smaller than q and `(B,m)=1`.

For each q consider the `2^{J+1}` roots z mod m of `B²z²≡−4p`. We count all of them, including both signs. The discrepancy on `[0,1)` of the fractions `z/m` with `0<z<m` is `≪exp(−.01J)` for all but an `o(1)` fraction of the q. Indeed, at frequency `1≤j≤exp(.02J)`, the absolute Fourier coefficient for uniform z is bounded by

    ∏_{l|P} |cos(2π j z_l ((P/l)q)^{-1}/l)|,

where `z_l` is either local root and the inverse is modulo l. This is the CRT formula omitting the q factor. At most `o(J)` of the l divide j. On averaging over q the inverse units are independent up to the relative error above, and each remaining absolute cosine has mean ≤`1/√2` by its second moment. The mean is therefore `≤exp(−.3J)`. Markov at `exp(−.1J)`, a union bound and Erdős–Turán give the claim.

The open interval `(X/(Bm),2X/(Bm))` has length `≥1/(64B)≫exp(−.01J)`. Put `b=Bz` there. Since `m|4p+b²`, (1) is integral (`4H≡1 mod m`). The number of pairs `(q,b)` obtained is

    ≫ X 2^J/(P B φ(M)L).                                             (2)

Conversely, each b has at most `O(1)` such q since `q=X^{1−o(1)}` divides `4p+b²≪p`. Crucially every b counted satisfies

    b≡0 mod B,          b²≡−4p mod P,                                 (3)

which restricts b to **exactly** `2^J` classes mod PB. We retain this restriction in the next count rather than losing P or bounding the cost of the root signs by a divisor estimate.

## 3. No missing signs except the product

Fix `s≤S`. At the distinct prime divisors of `n=4bs−1`, take the binary Legendre sign columns of all primes `l≤A`. Every column has even sum **weighted by valuations in n**, by `(l/n)=(−n/l)=1` for odd l and `n≡7 mod 8` for 2. We show that after a negligible deletion from (2) these columns span precisely that hyperplane for every s. The parity vector of n is nonzero as `n≡3 mod 4`.

If not, some squarefree divisor h of n other than 1 and the squarefree part of n has `(l/h)=1` for every such letter. Thus `f=min(h,n/h)` is **nonsquare**, `f≤√n` and `(l/f)=1` throughout. There is no assumption that the two factors are coprime. For `f≤exp(L^.07)` this is impossible: the nonprincipal character `(·/f)` has log-weighted sum over primes through A of size `≪√A log²(fA)=o(A)` by GRH, whereas all primes through A are units and have sign +.

For larger f test only `r=⌊L^.04⌋` odd primes ≤A, product `E=exp(o(L^.07))`. On fixing f mod 4, reciprocity leaves a fraction `2^{−r}` of the unit classes mod E. Thus on each dyad the number of such f is `≪2^{−r}` times its length (use full dyads of the indicated sizes). For each f and each class (3), `f|4bs−1` costs at most

    X (f,P)/(P B f)+1

choices of b, because `(f,Bs)=1` is necessary. The exclusions in §2 prevent any loss from P. A common prime of f and P would give `4bs≡1` and `b²≡−4p`, impossible. Thus `(f,P)=1`, and the first term absorbs 1 since `f≤√(8XS)`.

Summing gives `≪X 2^J S L/(P B 2^r)` bad b, negligible against (2) even after charging all their q's. This proves the claimed simultaneous span at `X^{1−o(1)}` distinct b.

## 4. A favorable bit pays the entire intervening debt

The indicated levels k in (1) are `3 mod 4`, `0<k<p`. For the first x use `t x=p(t+1)/4+H²`, so `(H,x)=1`. For the second, `x=H I`, `m I=p+H b²`, giving `(I,b)=1`. Thus the debts are H and b. Both attain the unrestricted minimum by CHARGE §3: in its notation `R=Gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `W≤p^{.05+o(1)}`, and `k≥p^{.95+o(1)}`. The two left sides of its (2) are at most `p^{.7+o(1)}`. The same bounds apply below after extracting squares from G.

The direction 3 ⇒ 1 is the general reciprocity test, not the new assertion. Any Type II lift at n has `G| (n+1)/4`, so `(G/n)=1` by reciprocity (if G even then `n≡7 mod 8`). Hence `1=(−p/n)=−χ(n)` using `n|p+4Gu²`, `p≡1 mod 4`.

For the substantive direction 1 ⇒ 2 take `χ(n)=−1`. Use D below only as the factor b/G, not the gcd in CHARGE. By §3 choose a squarefree product g of primes ≤A giving the sign vector of `−p` at the primes of n. Thus there is a unit root `z²≡−4p g s² mod n`, by prime-power lifting. By pigeonhole (Dirichlet approximation) take `1≤a≤A`, positive `c=|az−j n|≤n/(A+1)` with `(a,j)=1` after division by their gcd. Since `a|b`, this gives `(a,c)=1`. Use

    G=g a²,   D=b/G,   u=D c,     k=(p+4G u²)/n.                    (4)

Indeed `g a²|B|b`. Then `4bs≡1 mod n` and `c²≡−4pG s² mod n` give integrality. Again `0<k<p`, `k≡3 mod 4`, and `x=b V` where `n V=p s+D c²`. Thus `(c,V)|s` since `c<p`. The displayed lift has credit `b(c,V)` and debt `h=c/(c,V)`. Extracting the square from G gives the canonical coefficient g and root `a u`. As `(a,c)=1`, the new gcd is `aD(c,aV)=aD(c,V)`, so h is unchanged. Only the displayed coefficient G, not necessarily its squarefree reduction, is claimed to give credit divisible by b. For `h>1` CHARGE §3 with that coefficient and the size bounds above proves minimality. At `h=1` it is automatic. This proves 2, and 2 ⇒ 3 is immediate. ∎

**Missing step.** The second move would follow from a single `χ(4bs−1)=−1` on the surviving b's. Our lower bound gives only a polynomial-in-L loss relative to all the classes (3) combined. GRH estimates the sign on each whole progression of primes, not on this selected subset of roots. We have not proved that a bit is favorable, much less that the successor can repeat at still lower debt. In particular there is no guarantee of `B|h` in (4), so the argument does not supply §3's letters again.

## 5. Whole transfers through prime bands, with an exceptional set

**Different experiment.** H,T,J are local to §5 (interval length, debt scale and half the moment order). Allow p to vary. Instead of the factorial and the fixed P, insist that each successive `4b−1` is prime and that the *chosen short root itself* gives the next such prime (except at the end). This removes the issue of choosing a representative which can start again. We count complete chains, not individual short roots. The proof uses the private-prime moment idea of [RELAY](RELAY.md) §§2–3 at `a25cbebb2`, but the random variables of interest are now linked across layers. Compared with RELAY this gives a stronger exception estimate and much tighter control of the credit and multiplier, **not** arbitrary prescribed arrows, and most importantly no terminal debt 1.

**Theorem.** Take any H consecutive positive integers, `U=log H`, `T=U^β`, β fixed greater than 1. For

    2≤r≤(β−1) log U/(4 log log U)

all but `O_β(H exp(−c_β U/r))` primes `p≡1 (4)` in the interval admit r direct levels, each with a Type II lift attaining its unrestricted minimum. For `0≤i<r` the credit is `b_i`, the debt is `b_{i+1}`, the complementary label is the prime `m_i=4b_i−1`, and

    8^{r−i} T < b_i ≤ 2·8^{r−i} T       (0≤i≤r).                     (5)

These are r−1 strict transfers of the **entire** previous minimum to the next credit, none cumulative. All lengths `2≤r≤R` in this range hold simultaneously off `O_β(H exp(−c_β U/R))` exceptions: keep the suffixes of a length-R chain. The terminal integer may be restricted to any fixed-in-advance subset of at least T/3 integers in its band. In particular this is a power saving for each fixed r. One can restrict to hard primes, though the construction works also for `p≡1 (4)` outside the hard classes.

**Proof.** Discard `p≤H^.5`. For each adjacent pair require

    m_i | 4p+b_{i+1}²,    k_i=(p+4b_i² b_{i+1}²)/m_i.                (6)

This gives `x_i=b_i V_i`, `m_i V_i=p+b_i b_{i+1}²`, whence `(b_{i+1},V_i)=1`. The lift `G=1, u=b_i b_{i+1}` works and the lock of §4 applies with all `b_i,m_i` of size `U^{β+o(1)}`, far below any fixed positive power of p. Thus the credit and minimum are exact, and each individual x is sterile. In fact the minimizer is unique: writing `b=b_i, c=b_{i+1}`, the lock forces `G=e²`, `eu=bc` and `ed=b`. But `V_i≡−p mod b`, hence `(V_i,b)=1` and `e²|x_i` implies `e²|b`. Thus `b/e²|u,x_i/e²`, and since `(u,x_i/e²)=b/e` and `x_i/e²=(b/e²)V_i`, we get `e|V_i`, i.e. `e=1`. At this lift `m_i=4b_i λ−1` with `λ=1`, less than the debt, so it is not compact ([CHARGE](CHARGE.md) §6 at `ffbe2958f`). The congruence implies `χ(m_i)=−1`, the required bit.

First sample the input as independent uniform digits at every prime in the r disjoint bands for `m_i`. Use all primes of the given form in those bands. Let `N_i` count paths from layer i to the allowed terminal set, whose size is `N_r`. For each fixed prime in layer i, the digits for distinct possible successors are disjoint: positive successors are below `m_i/2`, with distinct squares. Thus by backward induction the count of allowed tails from any **individual** vertex is either 0 or 1. This is why a successful digit adds just one path, not a random multiplicity. Given all later layers, `N_i` is a sum of independent Bernoulli variables of mean `a_i N_{i+1}`, where

    a_i=Σ_{m_i} 1/m_i ≍_β 1/log U.

This follows from the fixed-AP PNT, uniformly since the endpoint ratio tends to 2. Thus the unconditional means `μ_i` satisfy

    μ_i≥μ₀=N_r ∏_{i<r} a_i ≥ U^{1+(β−1)/2}

for large H. Uniform digits, not prime-conditioned digits, are essential here: no PNT for the sampled inputs or equidistribution of actual roots at each p has been used.

Choose `J=⌊δ U/(r log U)⌋` for a small constant δ depending on β. With `D_i=‖N_i−μ_i‖_{2J}/μ_i`, conditional centering and the triangle inequality give

    D_i ≤ D_{i+1}+ C ( √(J(1+D_{i+1})/μ_i) + J/μ_i ).                (7)

Indeed for a Bernoulli sum of mean λ the centered `2J` norm is `≤C(√(Jλ)+J)` by the exponential moment bound `exp(Cλt²)` at `|t|≤1`, integrating the two-sided tail as in RELAY §3. Apply this conditionally and use `‖a_i N_{i+1}‖_J≤μ_i(1+D_{i+1})`. Starting at `D_r=0` the increments on the right as long as `D_{i+1}≤1` sum to `O_β(r U^{−(β−1)/4})` or less, so by induction `D₀≤U^{−(β−1)/5}`.

Transfer `((N₀−μ₀)/μ₀)^{2J}` to the uniform integer interval. There are `≤U^{C_β r}` possible paths (at most `U^{β+1}` vertices per layer) and each event has period `≤U^{C_β r}`; the centered normalized path count is the sum of their indicators divided by `μ₀`, minus one. The expansion thus has interval expectation error `≤U^{O_β(rJ)}/H≤H^{−.8}` for sufficiently small δ, by bounding the product periods by the products of the individual periods. The model moment is at most `exp(−2J(β−1) log U/5)`. This bounds the proportion with `N₀=0` after adding the transfer error, as required. ∎

**Scope of the logarithmic threshold.** For fixed `0<β<1`, even the last band for a single complementary label in (5) can fail on `H^{1−o(1)}` primes in `(H,2H]` relative to Dirichlet GRH. Take all primes 1 modulo `840` times the product of primes through `100T`; the modulus is `H^{o(1)}` by PNT, so GRH in that progression gives the claimed count. Every possible last `m_{r−1}` has positive character at such p. Thus no power saving at this scale is possible for the specified bands, even on hard primes. The endpoint β=1 is left open. This is the classical primorial obstruction; compare the related but different threshold problems [EXSET_LINNIK_CAPS](../../EXSET_LINNIK_CAPS.md) §2 and [CAP_CONST](../z82/CAP_CONST.md) §3. There is no lower bound here for the unrestricted minimum over levels (or for arbitrary complementary labels). This proof needs the free terminal band: one terminal value gives mean at most `∏ a_i`, and a payment at the very last prime in (6) would require a prime divisor of `4p+1` in its band. Thus adding another fixed number of steps would not address the endpoint.
