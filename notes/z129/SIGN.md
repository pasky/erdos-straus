# SIGN — after paying the first minimum, only one bit per multiplier for the second

## §0

Result: At every sufficiently large hard prime, one can transfer between two unrestricted direct minima `H→b` with **all** of H paid, arranging that, simultaneously for every `s≤(log p)^.1`, a second such drop at complementary label `4bs−1` is available precisely when that label is a nonresidue at p.

Label: PROVED relative to Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; deductions not formalized), its classical prime-character estimate, PNT, reciprocity, CRT and Erdős–Turán. Uses [CHARGE](CHARGE.md) §3 at `8c30c331b` (lock, elementary). The sampling adapts [DEFECT](../z128/DEFECT.md) §3, and the rank count [REVERSE](../z128/REVERSE.md) §3.

Scope: The equivalence concerns Type II recipients at the indicated label, with **arbitrary** lifts. No guarantee that the bit is favorable, no compactness, no iteration to debt 1 and no ES proof or disproof. New credit absorbs the previous debt, not all previous credits or their product. The common feature of these minima is the link between them; small unlinked minima cost much less.

Review: pending.

Triage: NULL (partial forcing).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No prime `3 mod 4` split for `−p`, and no negative bit.|
|F2 numerator eight|The coefficient 4 is a square; `4bs−1` gives the reciprocity of every letter, including 2. No even multiplier or conclusion at 131,241.|
|F3 composites|Prime p used for the sign projections and gcds. No prediction at 4545.|
|F4 restricted|Even a second drop need not give an integral solution, much less ★ or II₁. No assertion about a small p or a prescribed first denominator.|

**Screen.** This does not infer a single tied divisor from a count of unrelated roots. The second transition uses *only factors of the actual first unpaid integer*, chosen after it is known. Its bit is not replaced by a random sign. The estimates are asymptotic and numerically vacuous at accessible sizes.

## 1. Statement

For one prime p in the six Mordell classes and `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Minimize the debt over the direct data of [SWAP](../z128/SWAP.md) §1:

    T=1 or p,  G|x,  u>0,  k|T+4G u²,  d=(u,x/G),  debt=u/d,  credit=Gd.

All variables are positive integers; G need not be squarefree. Debt 1 suffices for ES. In II (`T=p`) call `t=(p+4Gu²)/k` the complementary label. Then `t≡−1 mod 4Gd` since `k≡−p mod 4Gd` and `p∤Gd` (indeed `x<p`). Write `χ=(·/p)`. For a given minimum h we require `h|Gd` at the successor and a strictly smaller minimum, allowing it to release the earlier credit. We do not require a fixed coefficient or a shared label.

**Theorem.** Set `L=log p`, `X=p^.05`, `A=⌈L^.35⌉`, `B=(A!)³`, `S=⌊L^.1⌋`. For sufficiently large p there are `X^{1−o(1)}` distinct b in `(X,2X)` divisible by B, each with a pair of levels

    k₀=(p+4H²)/t,      k₁=(p+4H² b²)/m,      m=4H−1∈(32X,64X],          (1)

where `t≤L^8` is a common prime and the indicated II lifts with G=1 have `(credit, minimum debt)=(1,H),(H,b)` respectively. Thus the first move pays the entire old price H. For each of these b and **each** `1≤s≤S`, put `n=4bs−1`. The following are equivalent:

1. `χ(n)=−1`.
2. There is a Type II recipient with complementary label n, credit a multiple of b and debt `≤4bs/(A+1)`, attaining the unrestricted minimum at its own direct level.
3. There is any Type II direct lift with complementary label n.

The credit in 2 can be taken between b and bs, and exactly b for `s=1`. All the indicated minima are over both types, with no ceiling on credit. The second improvement when available is at least a factor `≫L^.25`. The new direct levels in the theorem mean the levels of the indicated lifts, not minima across different levels.

## 2. Many arrivals with a common auxiliary product

Fix a prime `t≡3 mod 4` with `χ(t)=−1` in `(L^8/2,L^8]`. Throughout, a split prime l means `(−p/l)=1`. Such t exist by the PNT and the log-weighted prime-character error `O(√Y log²(DY))` under GRH at size Y and nonprincipal modulus D, expanding the two signs modulo 4 and p. The same estimate supplies more than `J=⌈L^.6⌉` distinct split primes in `(L^20,2L^20]`; fix J of them and let P be their product. In particular `PB=p^{o(1)}`.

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

choices of b, because `(f,Bs)=1` is necessary. To avoid a loss from P choose its primes in §2 **also avoiding** all `64p s²+1`, `1≤s≤S`. This removes `O(S L)` primes at most, negligible in the GRH pool. A common prime of f and P would give `4bs≡1` and `b²≡−4p`, impossible. Thus `(f,P)=1`, and the first term absorbs 1 since `f≤√(8XS)`.

Summing gives `≪X 2^J S L/(P B 2^r)` bad b, negligible against (2) even after charging all their q's. This proves the claimed simultaneous span at `X^{1−o(1)}` distinct b.

## 4. A favorable bit pays the entire intervening debt

The indicated levels k in (1) are `3 mod 4`, `0<k<p`. For the first x use `t x=p(t+1)/4+H²`, so `(H,x)=1`. For the second, `x=H I`, `m I=p+H b²`, giving `(I,b)=1`. Thus the debts are H and b. Both attain the unrestricted minimum by CHARGE §3: in its notation `R=Gu²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `W≤p^{.05+o(1)}`, and `k≥p^{.95+o(1)}`. The two left sides of its (2) are at most `p^{.7+o(1)}`. The same bounds apply below after extracting squares from G.

For 3 ⇒ 1, any Type II lift at n has `G| (n+1)/4`, so `(G/n)=1` by reciprocity (if G even then `n≡7 mod 8`). Hence `1=(−p/n)=−χ(n)` using `n|p+4Gu²`, `p≡1 mod 4`.

Conversely take `χ(n)=−1`. By §3 choose a squarefree product g of primes ≤A giving the sign vector of `−p` at the primes of n. Thus there is a unit root `z²≡−4p g s² mod n`, by prime-power lifting. By pigeonhole (Dirichlet approximation) take `1≤a≤A`, positive `c=|az−j n|≤n/(A+1)` with `(a,j)=1` after division by their gcd. Since `a|b`, this gives `(a,c)=1`. Use

    G=g a²,   D=b/G,   u=D c,     k=(p+4G u²)/n.                    (4)

Indeed `g a²|B|b`. Then `4bs≡1 mod n` and `c²≡−4pG s² mod n` give integrality. Again `0<k<p`, `k≡3 mod 4`, and `x=b V` where `n V=p s+D c²`. Thus `(c,V)|s` since `c<p`. The displayed lift has credit `b(c,V)` and debt `h=c/(c,V)`. Extracting the square from G gives the canonical coefficient g and root `a u`. As `(a,c)=1`, the new gcd is `aD(c,aV)=aD(c,V)`, so h is unchanged. For `h>1` CHARGE §3 with that coefficient and the size bounds above proves minimality. At `h=1` it is automatic. This proves 2, and 2 ⇒ 3 is immediate. ∎

**Missing step.** The second move would follow from a single `χ(4bs−1)=−1` on the surviving b's. Our lower bound gives only a polynomial-in-L loss relative to all the classes (3) combined. GRH estimates the sign on each whole progression of primes, not on this selected subset of roots. We have not proved that a bit is favorable, much less that the successor can repeat at still lower debt.
