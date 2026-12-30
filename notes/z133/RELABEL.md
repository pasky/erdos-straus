# RELABEL — changing both the uncredited factor and the quotient

## §0

Result: At a fixed sufficiently large hard prime, for all but power-sparsely many **odd** arrivals y on the HUB or COSINE scale, neither p-slot label of **any Type II payment** has gcd above `p^(.90+ε)` with the incoming quadratic `4pg+y²`. More generally the same deletion precludes the designated integral p-slot label at all sufficiently small odd outgoing debts (§1). Even an arbitrarily large new quotient is covered.

Result (§§4–5): At small old shift price with primitive `(h,v)=1`, **release the second slot but keep credit and cover debt**. This has an exact pointwise short-level criterion (8), allowing an arbitrary new quotient. At arbitrarily large fixed K one can have an unrestricted minimum `6G→1` by this move, keeping **exactly** the same credit and changing all three denominators, with **no ★ of short level through any bound prescribed after K**, at infinitely many hard primes. Both G and the quotient can grow. The payment is supplied independently by a progression; there is no assertion at every prescribed prime, or exclusion of ★ through a power of p.

Result (§6): Outside at most `P T^{o(1)}(T^{−1/6}+(log P)/T)` primes per dyad, every such primitive transfer ending at `K≍T` already has a ★ at exactly K. Absolute, not relative among primes failing ★.

Label: §6 PROVED elementary (including the divisor bound); §4 PROVED elementary relative to [HINGE](../z132/HINGE.md) §2; §5 PROVED relative also to CRT, Dirichlet, PNT in fixed progressions, Brun–Titchmarsh and the elementary squarefree sieve. §2 PROVED elementary; §3 PROVED relative to van der Corput differencing, the second derivative test and Erdős–Turán. The application to real unpaid minima uses [HUB](../z132/HUB.md) §1 or [COSINE](../z131/COSINE.md) §1 with their §0 inputs, including Dirichlet GRH and for COSINE Hughes v1 internals as adapted, unrefereed. No independent review of those inputs here.

Scope (§§1–3): Reusing a large divisor on a **p-slot label**, not arbitrary changes of level, gcd of the denominators themselves, or two payments using disjoint labels. No requirement of coverage, nesting, minimization or small outgoing shift price. The exceptional set need not be empty; the result does not exclude dedicated choices within it, other intersections, or Type I. No ES conclusion.

Review: none.

Triage: BARRIER-SCOPED (cofactor recycling; compare [FREE](../z131/FREE.md) §§1–5); §§4–5 METHOD-CX for reducing a changed p-slot to ★ at bounded level in terms of the old shift price.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No positivity argument. The actual supply needs a prime `3 mod 4` split for `−p`, impossible at an odd unit square.|
|F2 numerator eight|The label is `4FHD−1`, with four used also in the parity exclusions. Nothing inferred for `8/131,8/241`.|
|F3 composites|Primality in passing from direct lifts to the factorizations; no assertion of supply at 4545.|
|F4 restricted|An exclusion for one reuse mechanism, no restricted success predicted at 409,2521,3361.|

All sampling and deletions in §§1–3 fix p, also near squares. The surviving exact branch has an actual divisor test, not just a reciprocity sign. No lower bound for that tied test is supplied. For §§4–5, F1: the progressions use `p≡−9G mod s`, where `(−9G/s)=−1` by the choices and reciprocity. F2: the old square is exactly `4GA` and direct levels use numerator four. F3: primality and the prescribed progressions are essential. F4: the positive examples prescribe a Type II payment, not a universal line at the control primes.

## 1. Which orientation is new?

Write `p≡1 mod 4` prime. A direct Type II lift at `0<k<p`, `x=(p+k)/4` integral has coefficient `G|x`, root u with `k|p+4Gu²`, gcd `d=(u,x/G)`, credit `Gd`, debt `y=u/d` and uncredited factor `v=x/(Gd)`. Equivalently, with all entries positive integers,

    x=Gdv,     (v,y)=1,      hk=v+d y²,
    n=4Ghd−1,  m=4Ghv−y²,    n m=4G h² p+y²,       n v=hp+d y².       (1)

Indeed multiply by v and use `4x≡p mod k` in either direction, noting `(k,px)=1`; the identities follow by substitution. The three denominators are `x, pGhd, pGhv/y²`. Thus at y=1 interchanging d and v keeps the triple but can change the credit; it just interchanges n,m. For y>1, exchanging the labels can be a genuine arithmetic demand since m need not even be `3 mod 4`.

Fix `0<ε<.04` and set `X=p^.05`. Let `U=p^{o(1)}≥1` be any fixed subpower envelope. At each odd arrival `X/U≤y≤XU` allow any squarefree `1≤g≤U` and set

    A=4g,    Y=y²,    P=A p+Y.

The intended incoming data in (1) use `h=1,G=g`; one may choose them **after** the deletion below. For an arbitrary new Type II direct lift denote the entries `G,d,v,h,y,k` instead by `F,D,V,H,z,K`. Thus

    x′=FDV=(p+K)/4,      K H=V+D z²,      (V,z)=1,
    r=4F H D−1,          r V=H p+D z².                                  (2)

The **p-slot label** r is four times the new second denominator divided by p, minus one. The new credit is FD and the new debt z. At z=1 both p-slots are tested by allowing arbitrary orientations of D and V, not by imposing a credit condition on both.

**Theorem.** For all sufficiently large p one can discard at most `O(X p^{−δ})` odd integers y for some `δ=δ(ε)>0`, after which **simultaneously** for every allowed g and every (2) with odd `1≤z≤p^{ε/4}` one has

    (P,r) ≤ p^(.90+ε).                                                  (3)

No bound on H other than (2) is assumed. The simpler problem where the intersection is with the **new direct level K** instead of r is different: FREE §1.1 already deals with it at `.85+ε` for payment on its population. FREE §1.4 tests labels of the special shape `4yj−1` with **small** j; the relabel here may have arbitrarily large multiplier or not credit y at all.

In HUB §1 take `B=2` and odd class, for instance `Z=1`. This gives at least `X/(2(log p)^.13)` distinct y (its b) at each sufficiently large hard prime, even off our deletion. Or use the `≥X exp(−(log p)^.60)` distinct odd c of COSINE §1 at `D₀=2`, losing a negligible proportion. Their displayed unrestricted Type II minima use (1) with `h=1`: the label is four times their displayed credit minus one; the coefficient is squarefree and subpower. Take U sufficiently large for either interface, including the dyad and log losses. In both applications `n=p^(.05+o(1))`, `m=p^(.95+o(1))`. Thus (3) forbids even keeping **a multiple of m** as either p-slot label of a payment, with no restriction on the other p-slot. These are counts of distinct incoming integers, not histories, and we do not assert that every possible paying arrival survives the deletion.

## 2. A lock with no quotient bound

Suppose `s=(P,r)>p^.90`, with the parameters above, and allow odd `1≤z≤p^.01`. Then

    A D z² = H Y.                                                       (4)

To see this write `Z=z²`. From (2) we have `A D Z≡H Y mod s`. Since `4F H D≡1` and `A K≡Y+4A F D V` there, s divides each of

    4A F D² Z−Y,                       4F H² Y−A Z,
    A K Z−Y(Z+4F H V),                Z(A K−Y)²−4A F V² Y.              (5)

None vanishes. The first, third and fourth are odd; the second would give `F(H y)²=g z²`, forcing `H y|z` by squarefreeness, impossible. These four tests exclude both extremes of H. For large p use `A≤p^.001`, `Y≤p^.101`, `Z≤p^.02` and `FDV<p`.

* If `H≥p^.65`, then `K≤2p^.37`. Since `V+D Z=KH≥3H`, either `V≥H` or `D Z≥H`. The former gives `FD≤p^.35` and the first test is too small; the latter gives `F V≤p^.37` and the fourth test is too small (`.001+2·.37+.101<.90`, `.02+2·.371<.90`).
* Otherwise `H Y<s`. Failing (4) requires `A D Z≥s` and hence `F V≤p^.121`. If `H≤p^.25`, the second test is too small. If `p^.25<H<p^.65`, then `K≤2p^.77` and the third is too small (`.101+.121+.65<.90`).

Thus (4) is necessary. Since `(H,z)=1` by (2), we have `z|y`. Write

    l=y/z,    c=(A,l²),    a=A/c,    b=l²/c.

Then for some positive integer j,

    D=bj,     H=aj,     r≡−1 mod 4ab j²,     r|ap+b z²,
    M=(ap+b z²)/r,    V=j M,     K=(M+b z²)/a.                         (6)

Indeed substitute in (2), using `(j,r)=1`. Also `FD=F bj` divides `F j² b`; replacing j by 1 and F by `F j²` keeps all three denominators and z, and only increases credit by divisibility. Conversely given `z|y`, `(a,z)=1` and any `r>p^.90` dividing `ap+b z²` with `r≡−1 mod 4ab`, take

    F=(r+1)/(4ab),     D=b,     H=a,     V=M.

Then `(M,z)=1`, `4FDV−p=(M+b z²)/a` is positive and `<p` by the sizes and (2) holds. This is a genuine lift, not asserted minimal. Such an r divides P. It covers y precisely when `y|Fb` in this orientation. In particular at z=1 with `(y,g)=1` it suffices to find a large divisor `r|4gp+y²` congruent to `−1 mod 16g y²`; `D=y²` then covers y and **a square of y** divides the direct denominator. No old denominator was required. The cost of the new congruence, not the mere availability of a factorization (1), is the issue.

**One exact branch example** (EVIDENCE for nonvacuity of the algebra, not the asymptotic sizes). At the prime `p=32089≡169 mod 840` take `g=3,d=9,v=302,h=1,y=5`. Then `k=527`, `x=8154`, `n=107`, `m=3599`. Set `r=m`, `F=3,D=25,V=107,H=12,z=1`. The new level is `K=11`, the credit 75, the integral solution `8025,900p,3852p`. The old denominators were `8154,27p,906p/25`; none was kept, and `27∤75`. The old debt five is the unique unrestricted minimum. Small replay: trial-divide p through 179; for `G|8154, d|8154/G, 1≤y≤5` with `(y,8154/(Gd))=1`, loop over `T=1,p`, returning `(G,d,y,T)` when `527|T+4Gd²y²`. Only `(3,9,5,p)` is returned. Interchanging D,V on the payment loses the coverage of five.

## 3. Deleting the exact branch

For `s>p^(.90+ε)` and `z≤p^{ε/4}`, (6) implies

    ‖A p/l²‖ ≤ M/b ≤ p^{−ε/2+o(1)}.                                 (7)

Here `‖·‖` denotes distance to the nearest integer: `M≡−ap mod b` and `M/b=(Ap/l²+z²)/r`, with `l≥X/(Uz)`. The reduction by `z|y` matters: we can sum the cost of (7) over all z harmonically, not by the number of possible new quotients.

For clarity, fix g,z and work in dyads `N<l≤2N` covering `[X/(Uz),XU/z]`. We have `p^.039≤N≤p^.051` eventually. On each dyad the fractional parts of `Ap/l²` have discrepancy `O(p^{−10^−12})`. Here are margins, as in [TAIL](../z132/TAIL.md) §7.2. Take `k` the nearest integer to `log p/log N−1` (subtract 1 after the ratio), so `19≤k≤25` in this range. At each integer frequency `1≤i≤p^{10^−11}` the kth derivative of `iAp/t²` on the dyad has fixed sign, bounded ratio of extreme magnitudes, and magnitude between `N^−1.52` and `N^−.48` eventually: it has size `≍_k iAp/N^{k+2}`. Difference `k−2≤23` times with positive shifts up to `J=⌊N^.005⌋`. By repeated integration, for each tuple the second derivative on the common interval retains bounded ratio and fixed sign and has magnitude comparable to some λ between `N^−1.53` and `N^−.35`. The normalized second derivative bound `O(√λ+1/(N√λ))` is `O(N^−.17)`. Van der Corput differencing takes a square root at each preceding step with `O(1/J)` added inside the square root (all intervals have length `N−O(23J)`), yielding `O(N^{−.005/2^23})=O(p^{−2·10^−11})`. Erdős–Turán at the indicated cutoff proves the claimed discrepancy.

Thus at fixed g,z the dyadic total satisfying (7) is `≪(XU/z)(p^{−ε/2+o(1)}+p^{−10^−12})`. Sum over z and over `g≤U` to get (3), for example with `δ=min(ε/4,10^−13)`. This is not a useful numerical onset. The bound fixes p throughout and needs no independence of either g or z from the incoming y. ∎

## 4. A pointwise converse when only the credit is retained

Reset the notation. Fix a sufficiently large prime `p≡1 mod 4` and any `1≤T≤p^.06`. Use a direct Type II start (1) with `hv,y≤T` and **primitive** `(h,v)=1`. We want an unrestricted minimum `y>1` there and a Type II payment (2) at a direct level K whose credit FD is divisible by both `C=Gd` and y. **No** requirement on the new quotient H, shift price, or second slot.

**Criterion.** Such a transfer exists iff the following test succeeds for some positive integers `A,W,C,V,D,b,G`:

    p=4CW−K,      K=A+W≤T,       A<W,       A=G b²,   G squarefree,
    V|W,        2G b | C W/V,        D | C W/V,        K | D+V.         (8)

Moreover the input and output are forced from these data, with `G|C` automatic:

    Old:   h=1,   v=K,   d=C/G,    y=2G b,     k=K+4CA,    x=CK.
    New:   z=1,   H=(D+V)/K,       F=C W/(D V),           x′=CW.

Exact same credit means `V=W`. In this case the new freedom is just

    2G b | C,          D=A+jK | C,          H=1+j,          j≥0.         (9)

Thus `j=0` is the HINGE §6 exit; `j>0` offers a different divisor of C. For the general (8), using the opposite orientation of the same payment requires testing the credit and `V|W` again. The primitive hypothesis is on the old lift only; cancelling a common factor of h and v may change the specified old credit, so we do not impose it without comment on other populations.

**Necessity.** Let `FD=Cw`, `W=wV`, so `x′=CW` and `v/2<W<2v` by the direct ranges. `W=v` would pay at the old x, impossible. Write

    L=Y+4hG(W−v),     hK=v+dL,      K=k+4C(W−v),      D=HK−V,
    D | G w(Hv−hV),              D | d w(Hk−V).                       (10)

The divisibilities follow by multiplying `hD` by `G w` and D by `d w`, respectively, and using `D|Gdw`. The first right side is nonzero: otherwise `h|H`, `v|V`, `v|W`, impossible. Hence `D≤6G H T²` using `V,w≤2v` and `hv≤T`.

If `W>v`, write `J=W−v`. Then `D≥4HC−V≥2HC` since `C>p/(4T)`. Thus `d≪T²`, `k≤v+dY≪T⁴`, and the second right side of (10) is `O(H T⁷)=o(HC)`. This forces `V=Hk`, `D=4HCJ`, so `D V|C W` gives `4H²Jk|W`. Consequently `v/J=W/J−1` is an integer `≡−1 mod k` dividing x. This already pays at the old level: in (1) take gcd 1, uncredited factor `v/J`, coefficient `x/(v/J)`, debt 1. Contradiction.

If `W<v`, positivity `v+dL>0` gives `4hG(v−W)<Y+v/d≤2T²`. Thus `G≪T²` and `d≫p/T³`, forcing `L≥0`. If `L≥1`, `D≥Hd/h−V≫Hp/T⁴` contradicts `D≤6G H T²≪H T⁴`. Thus `Y=4hG(v−W)`. Since `(h,y)=1` by (1), we have `h=1`, `K=v`. Put `A=v−W`. Now `k=K+4CA<p=4CW−K` gives `A<W`. As in HINGE §6, G must be squarefree: if `q²|G` at a prime q then `q|y` and replacing `(G,d,y)` by `(G/q²,q²d,y/q)` preserves (1) at smaller debt. Therefore `A=G b²`, `y=2Gb`. All requirements of (8) follow.

**Sufficiency.** In (8) we have `(K,W)=1` by primality and `K≡3 mod 4`. Hence `(K,A)=1`, `G|C` because `G|CW/V`, `(G,W)=1`. With the displayed old data, `y=2G b≤2A<K`, `(y,v)=1`, `k=v+d y²<p` since `4C(W−A)>2K` for large p. The old third denominator is `pK/(4A)`, nonintegral. HINGE §2 gives the **unique unrestricted minimum** here: G squarefree, `(G,K)=1`, `G,K,y≤p^.06`, `K>1`. The new data satisfy (2) at z=1 by substitution; their credit `CW/V` does both jobs. ∎

## 5. A changed quotient can beat every fixed short ★ test

**Theorem.** For arbitrarily large squarefree G and then arbitrarily large integers K, take **any** integer cutoff `B≥K`. There are infinitely many primes `p≡1 mod 840` with the following simultaneous properties:

* A transfer (9) with this K from the unique old minimum `6G` to one, keeping exactly the old credit, changing **all three denominators**. The new quotient can be required to exceed B.
* No `p=4u t w−u−w` with positive `u,w≤B`, t arbitrary. In particular no ★ as in HINGE (15) with `u+w≤B`.

The order of choices matters: no absence through `p^.06` is claimed. This is a relative separation of tests, not a way of populating (8) from arbitrary unpaid data.

**Parameters.** Use `G≡1 mod 72`, squarefree, with `t₀=(9G+1)/2` prime. There are arbitrarily large such G. Indeed take primes `t₀≡5 mod 324`. This gives the prescribed class of `G=(2t₀−1)/9`. Excluding `l²|G` at any fixed initial segment of primes `l≥5` leaves a positive fraction among these primes by the fixed-AP PNT and CRT: each forbids one unit class at `l²` and the product of `1−1/φ(l²)` converges to a positive value. For `G≤N` and remaining `l≤N^{1/4}` the upper bound `O(N/(l² log N))` per l follows by Brun–Titchmarsh at modulus `324l²` (use a sufficiently large fixed initial segment); beyond `N^{1/4}` the integer count `∑_{N^{1/4}<l≤√N}(N/l²+1)≪N^{3/4}` suffices.

Choose a prime `s>9G+1` in the classes

    s≡−t₀ mod 8,          s≡1 mod 9,         2s≡−1 mod G.

Dirichlet and CRT apply. Since `G≡1 mod 8`, `t₀≡1 mod 4`, so `s≡3 mod 4`. Also `(G/s)=(s/G)=(−2/G)=1` by reciprocity. Put

    A=9G,       W=2s,       K=2s+9G,       b=3.

Thus `16|K+1`, `3∥K+1`, `G|K+1`, `K≡2 mod 3`. After B choose a prime `q>B` so large that `q=3+λK` with positive integer λ and `1+3Gλ>B`. Require p to be a sufficiently large prime in the following reduced class, writing `M=lcm(1,…,B)` and `s^e∥M`:

    p≡1 mod 4M/s^e,          p≡−9G mod s^e,          p≡−K mod q.         (11)

Since `s>7`, the class gives `p≡1 mod 840` for our large parameters. It is soluble by CRT and has infinitely many primes by Dirichlet. In particular `p+K` is divisible by `16·3·G·s·q`, with exactly one factor of 3. Thus

    C=(p+K)/(8s),    6G|C,    D=3G q=9G+3Gλ K | C.

This is exactly (9), with `H=1+3Gλ` and `F=C/D`. The new p-slots are `p C H` and `p F W H`; neither equals the old `pC`, since H exceeds one and `W H` is even whereas D is odd. The old third denominator is nonintegral and both direct denominators are distinct and below p. Thus changing the orientation does not recover the old second slot. This population is deliberately planted: (11) already supplies the payment.

**Exclusion of ★.** Suppose `u,w≤B` and `4utw=p+u+w`. Then `(u,w)=1` since `p>B`. If `s∤uw`, we have `p≡1 mod 4uw` by (11), contradicting `1+u+w<4uw`. Interchange u,w if necessary, writing `u=s^j a`, `s∤aw`, `j≥1`. Necessarily `j≤e`. Then (11) gives

    a|w+1,             w|s^j a+1,             w≡9G mod s^j.            (12)

The **whole power** `s^j` enters here, not just s. If `w=9G`, then `a|2t₀`, so `a∈{1,2,t₀,2t₀}`; yet `s^j≡1 mod 9` would force `a≡−1 mod 9`, impossible since `t₀≡5 mod 9`. Otherwise `w≥s^j+9G`. Put `c=(w+1)/a`. Then `w|s^j+c`, and `1≤c≤w+1` forces `s^j+c=w`. Hence `c=w−s^j|s^j+1`. The last congruence in (12) and `9G>1` now force `c=9G`, again impossible modulo 9. ∎

## 6. The cost of the new branch

One cannot populate the **non-★** transfer of §4 at almost every prime by making K run over power-sized dyads. The following absolute count includes arbitrary quotient H and every way of increasing the credit in (8).

**Theorem.** For `P<p≤2P` prime and `T≤K<2T`, `2≤T≤P^.1`, there are at most

    P T^{o(1)} (T^(−1/6) + (log P)/T)                                (13)

primes with data (8) (ignore its upper bound K≤T, using this dyad instead) but **without** a ★ `p=4u t v−u−v` with `u+v=K`. In particular this is power-sparse for power-growing T, and negligible among primes of the dyad if `T≥(log P)^(2+ε)` for fixed `ε>0`. No relative estimate among primes failing short ★. The count cannot disprove a route specifically targeting those exceptional primes. It also says nothing against populating a transfer that *sometimes* implies ★ without having to assume ★ beforehand.

**Proof.** Write

    r=G b,     A=r b,     W=V w,       K=A+W,      C=r n,
    D=H K−V,   d₁=(D,r),   d₂=(D,w).

Indeed `r|C` by (8) and `(A,W)=1`. We have `W≍T`, `(K,rw)=1`, `(r,w)=1`. If `A|C` there is already ★ at K; thus `A>1`. If `Hw=1` then `D=A|C`, also excluded. Consequently `D≥HK/2`: for `H≥2` use `V<K`, otherwise `V≤W/2`. Also `H≪P`, since `D|Cw` and `C W=(p+K)/4`. Given `r,b,V,w,H`, count n by

    n≪P/(r T),        D/(d₁ d₂) | n.

There is no rounding loss for positive multiples. This counts at most `O(P/T²)` times the weight `d₁d₂/(rH)`, so we need only sum the weights. We suppress `T^{o(1)}` factors below, all from divisor bounds on **fixed powers of T**, or logarithms in T.

First take `H>T^{1+δ}` for `δ=1/6`. For each `d₁|r,d₂|w`, H is in a single class modulo `d₁d₂` because `D≡0` there. Thus

    ∑ d₁d₂/H ≪ log P + d₁d₂/T^{1+δ} ≪ log P + T^{1−δ}

for each choice, by summing the progression. The r,b sum with weight `1/r` costs `T^{o(1)}` since `b|r`; the `V,w` count costs `T^{1+o(1)}`. This gives (13) for this range.

For each fixed `H≤T^{1+δ}` observe

    d₁ | Hw−1,             d₂ | H A−V.                                (14)

Indeed `D=HA+(Hw−1)V`, `(r,V)=1`. Both right sides are nonzero: `A|V` is impossible as `A>1`, `(A,W)=1`. On `d₁≤T^{1−δ}` bound it trivially by the cutoff. For each fixed r,b,V sum `d₂` over `w≤2T/V` by (14): each divisor `d₂|HA−V` divides w, so contributes at most `2T/V`. Summing V harmonically and r,b as above costs `T^{2−δ+o(1)}` before the `1/H` factor. On `d₂≤T^{1−δ}` reverse the reasoning: with V,w fixed, the sum of `d₁/r` over r,b is `T^{o(1)}` by `d₁|Hw−1`, `d₁|r`, `b|r`. This gives the same bound.

There remain `d₁,d₂>T^{1−δ}`. Put

    u=A/d₁,       v=W/d₂,       e=D/(d₁d₂).

Then `u,v≪T^δ`, `e≪T^{3δ}`. There are only divisor-many choices for `b|u` and `V|v`. Now `e d₁d₂=H(u d₁+v d₂)−V`, so

    (e d₁−H v)(e d₂−H u)=H²u v−e V.                                 (15)

The right side cannot vanish. Equality after multiplication by `d₁d₂` would imply

    H²A W = (H(A+W)−V)V,     i.e.     H² A w = H(A+V w)−V,
    (Hw−1)(H A−V)=0,

contradicting (14)'s nonvanishing. Thus the right side is **nonzero**, which suffices. For fixed `H,u,v,e,b,V` there are `T^{o(1)}` signed divisor pairs, each determining `d₁,d₂`, then `r=A/b` and `w=W/V`. The weight without `1/H` is at most `d₂≤2T`. Hence this range costs `T^{1+5δ+o(1)}` per H before that factor. Summing `1/H` over the short range gives only a logarithm in T. Since `1+5δ=2−δ`, multiplication by `O(P/T²)` proves (13). ∎
