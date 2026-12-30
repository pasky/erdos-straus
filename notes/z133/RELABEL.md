# RELABEL — changing both the uncredited factor and the quotient

## §0

Result: Fix a sufficiently large hard prime, `X=p^.05`, `U=p^{o(1)}≥1`, `0<ε<.04`. Outside `O(Xp^{−δ(ε)})` **odd** arrivals `X/U≤y≤XU`, for every squarefree `1≤g≤U` neither p-slot label of **any debt-one Type II solution** has gcd above `p^(.90+ε)` with `4pg+y²`. The same deletion excludes that overlap on the designated integral p-slot label `r=4FHD−1` at odd outgoing debts `1<z≤p^{ε/4}` (§1). No quotient cutoff is needed.

Result (§§4–5): At small old shift price with primitive `(h,v)=1`, **release the second slot but keep credit and cover debt**. This has an exact pointwise short-level criterion (8), allowing an arbitrary new quotient. For infinitely many `K=2s+9G` this move takes the old unrestricted minimum `6G` to one, keeping **exactly** the same credit but abandoning both integral old denominators in either orientation, with **no ★ of short level through any bound prescribed after K**, at infinitely many hard primes. Both G and the quotient can grow. The payment is supplied independently by a progression; there is no assertion at every prescribed prime, or exclusion of ★ through a power of p.

Result (§6): Outside at most `P T^{o(1)}(T^{−1/6}/log P+(log P)/T)` primes per dyad, every datum (8) at `T≤K<2T`, `2≤T≤P^.1`, already has a ★ at exactly K. The transfer interpretation retains §4’s hypotheses `hv,y≤p^.06` and `(h,v)=1`. Absolute, not relative among primes failing ★.

Result (§7): For every large S and suitable `G,s` primes of order S, the same no-slot transfer at `K=2s+9G` from minimum `6G` coexists with `H_ES>S^2.01` in all seven charts at infinitely many hard primes. No improvement as a function of p.

Result (§8): For `(h,v)>1` with `y>1` minimal at k and `hv,y≤p^.06`, the only credit-retaining alternative to §4 uses the same reduced shift; at old shift price `≍T` this costs at most `(P/log P) T^{−1/4+o(1)}` primes per dyad regardless of ★.

Label: §7 PROVED relative to §4, the Elsholtz–Tao chart and unit-square inputs as in [z78 WILD_ES](../z78/WILD_ES.md) §6 and [z111 BLIND](../z111/BLIND.md) §2, CRT, Dirichlet, fixed-AP PNT, elementary divisor and root counts; §§6,8 PROVED relative to Brun–Titchmarsh, PNT, the divisor and totient bounds, §8 also elementary root counting, and for its example CRT, Dirichlet and the proof of HINGE §2 adapted to nonsquarefree `G′=9`; §4 PROVED elementary relative to [HINGE](../z132/HINGE.md) §2; §5 PROVED relative also to CRT, Dirichlet, PNT in fixed progressions, Brun–Titchmarsh and the elementary squarefree sieve. §2 PROVED elementary; §3 PROVED relative to van der Corput differencing, the second derivative test and Erdős–Turán. The application to real unpaid minima uses [HUB](../z132/HUB.md) §1 or [COSINE](../z131/COSINE.md) §1 with their §0 inputs, including Dirichlet GRH and for COSINE Hughes v1 internals as adapted, unrefereed. No independent review of those inputs here.

Scope (§§1–3): Reusing a large divisor on a **p-slot label**, not arbitrary changes of level, gcd of the denominators themselves, or two payments using disjoint labels. No requirement of coverage, nesting, minimization or small outgoing shift price. The exceptional set need not be empty; the result does not exclude dedicated choices within it, other intersections, or Type I. No ES conclusion.

Review: Independent hostile cross-lab Opus, all ACCEPT-WITH-FIXES. Pin and coverage by report:
* [A](../../data/z133/xreview/REVIEW_RELABEL_OPUS.md) `3ec1d1804` at `292690e35`: §§1–3, including the lock, deletion, two orientations, HUB/COSINE statements only; replayed the example, 11,631 lift tests and 2,024 converse instances.
* [B](../../data/z133/xreview/REVIEW_RELABEL_OPUSB.md) `5c109ebfe` at `865080ec6`: §§4–5 and their §0 edits; bounded checks of necessity, full progression examples at `G=1`, transfer algebra only at `G=145`. Used HINGE §2 as input.
* [C](../../data/z133/xreview/REVIEW_RELABEL_OPUSC.md) `ff51ee8e7` at `0a10f7b67` **and** `481d3a3d9`: §§6–7, associated §0/screens and the Brun–Titchmarsh correction to (13), needed for the logarithmic threshold. Checked 1,598 ★-free tuples, both divisor counts and five toy plantings; ET and HINGE inputs not re-audited, no numerical §7 period exclusion.
* [D](../../data/z133/xreview/REVIEW_RELABEL_OPUSD.md) `2eab98593` at `dd0860926`: §8 and §0 edits, §4 necessity, §6 including the `481d3a3d9` prime saving, squarefree uses in HINGE §2. Symbolic checks and four small-prime minimum/payment replays.

No numerical test of the asymptotic ranges, priority audit or separate review of the final wording fixes.

Triage: §§1–3 BARRIER-SCOPED (cofactor recycling; compare [FREE](../z131/FREE.md) §§1–5); §§4–5,7 METHOD-CX for reducing a changed p-slot to short ★ or small ET periods; §§6,8 BARRIER-SCOPED (sparsity of non-★ and imprimitive exits). Merge the latter items with HINGE §6.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|In §§1–3 no positivity argument. The actual supply needs a prime `3 mod 4` split for `−p`, impossible at an odd unit square.|
|F2 numerator eight|The label is `4FHD−1`, with four used also in the parity exclusions. Nothing inferred for `8/131,8/241`.|
|F3 composites|Primality in passing from direct lifts to the factorizations; no assertion of supply at 4545.|
|F4 restricted|An exclusion for one reuse mechanism, no restricted success predicted at 409,2521,3361.|

All sampling and deletions in §§1–3 fix p, also near squares. The surviving exact branch has an actual divisor test, not just a reciprocity sign. No lower bound for that tied test is supplied. For §§4–5, F1: the progressions use `p≡−9G mod s`, where `(−9G/s)=−1` by the choices and reciprocity. F2: the old square is exactly `4GA` and direct levels use numerator four. F3: primality and the prescribed progressions are essential. F4: the positive examples prescribe a Type II payment, not a universal line at the control primes. The same scopes hold for §7, where at least one of the s,G digits must be nonsquare: `(−9G/s)(−2s/G)=−1` by the chosen prime classes. §6 and §8 give upper bounds only; §8’s example supplies a separate ★ in a prime progression.

## 1. Which orientation is new?

Write `p≡1 mod 4` prime. A direct Type II lift at `0<k<p`, `x=(p+k)/4` integral has coefficient `G|x`, root u with `k|p+4Gu²`, gcd `d=(u,x/G)`, credit `Gd`, debt `y=u/d` and uncredited factor `v=x/(Gd)`. Equivalently, with all entries positive integers,

    x=Gdv,     (v,y)=1,      hk=v+d y²,
    n=4Ghd−1,  m=4Ghv−y²,    n m=4G h² p+y²,       n v=hp+d y².       (1)

Indeed multiply by v and use `4x≡p mod k` in either direction, noting `(k,px)=1`; the identities follow by substitution. The three denominators are `x, pGhd, pGhv/y²`. Thus at y=1 interchanging d and v keeps the triple but can change the credit; it just interchanges n,m. For `y>1` the same interchange need not preserve `hk=v+dy²`; m is `3 mod 4` when y is odd but `0 mod 4` when y is even.

Fix `0<ε<.04` and set `X=p^.05`. Let `U=p^{o(1)}≥1` be any fixed subpower envelope. At each odd arrival `X/U≤y≤XU` allow any squarefree `1≤g≤U` and set

    A=4g,    Y=y²,    P=A p+Y.

The intended incoming data in (1) use `h=1,G=g`; one may choose them **after** the deletion below. For an arbitrary new Type II direct lift denote the entries `G,d,v,h,y,k` instead by `F,D,V,H,z,K`. Thus

    x′=FDV=(p+K)/4,      K H=V+D z²,      (V,z)=1,
    r=4F H D−1,          r V=H p+D z².                                  (2)

The **p-slot label** r is four times the new second denominator divided by p, minus one. The new credit is FD and the new debt z. A Type II **payment** means `z=1`. Both p-slots are then tested by allowing arbitrary orientations of D and V, not by imposing a credit condition on both. For `z>1` the test is only on r.

Indeed every Type II solution has this debt-one form. Write its denominators `x′,ptD,ptV` with `(D,V)=1`. Then `K=4x′−p>0`, `K/x′≤2` so `x′≤p/2` and `K<p`, and `KtDV=x′(D+V)`. Thus `x′=FDV` with `F|t` by `(K,x′)=1`. Take `H=t/F` in (2).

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

* If `H≥p^.65`, then `K≤2p^.37`. Since `V+D Z=KH≥3H`, either `V≥H` or `D Z≥H`. The former gives `FD≤p^.35`, so the first test is `≪p^(.001+.02+2·.35)+p^.101`. The latter gives `FV≤p^.37`, so the fourth is `≪p^(.02+2·.371)+p^(.001+.74+.101)` by `FV²≤(FV)²`. Both are too small.
* Otherwise `H Y<s`. Failing (4) requires `A D Z≥s` and hence `F V≤p^.121`. If `H≤p^.25`, the second test is too small. If `p^.25<H<p^.65`, then `K≤2p^.77` and the third is too small (`.101+.121+.65<.90`).

Thus (4) is necessary. Since `(H,z)=1` by (2), we have `z|y`. Write

    l=y/z,    c=(A,l²),    a=A/c,    b=l²/c.

Then for some positive integer j,

    D=bj,     H=aj,     r≡−1 mod 4ab j²,     r|ap+b z²,
    M=(ap+b z²)/r,    V=j M,     K=(M+b z²)/a.                         (6)

Indeed substitute in (2), using `(j,r)=1`. Also `FD=F bj` divides `F j² b`; replacing j by 1 and F by `F j²` keeps all three denominators and z, and only increases credit by divisibility. Conversely given `z|y`, `(a,z)=1` and any `r>p^.90` dividing `ap+b z²` with `r≡−1 mod 4ab`, take

    F=(r+1)/(4ab),     D=b,     H=a,     V=M.

Then `(M,z)=1`, `4FDV−p=(M+b z²)/a` is positive and `<p` by the sizes and (2) holds. This is a genuine lift, not asserted minimal. Such an r divides P. It covers y precisely when `y|Fb` in this orientation, with F the normalized coefficient (`Fj²` before renaming). In particular at z=1 with `(y,g)=1` it suffices to find a large divisor `r|4gp+y²` congruent to `−1 mod 16g y²`; `D=y²` then covers y and **a square of y** divides the direct denominator. No old denominator was required. The cost of the new congruence, not the mere availability of a factorization (1), is the issue.

**One exact branch example** (EVIDENCE for nonvacuity of the algebra, not the asymptotic sizes). At the prime `p=32089≡169 mod 840` take `g=3,d=9,v=302,h=1,y=5`. Then `k=527`, `x=8154`, `n=107`, `m=3599`. Set `r=m`, `F=3,D=25,V=107,H=12,z=1`. The new level is `K=11`, the credit 75, the integral solution `8025,900p,3852p`. The old denominators were `8154,27p,906p/25`; none was kept, and `27∤75`. The old debt five is attained uniquely as the unrestricted minimum **at level `k=527`**. Small replay over both types and all lifts of debt at most five: trial-divide p through 179; for `G|8154, d|8154/G, 1≤y≤5` with `(y,8154/(Gd))=1`, loop over `T=1,p`, returning `(G,d,y,T)` when `527|T+4Gd²y²`. Only `(3,9,5,p)` is returned. Interchanging D,V on the payment loses the coverage of five.

## 3. Deleting the exact branch

For `s>p^(.90+ε)` and `z≤p^{ε/4}`, (6) implies

    ‖A p/l²‖ ≤ M/b ≤ p^{−ε/2+o(1)}.                                 (7)

Here `‖·‖` denotes distance to the nearest integer: `M≡−ap mod b` and `M/b=(Ap/l²+z²)/r≤5U³z²p^{−ε}`, using `l≥X/(Uz)`. The reduction by `z|y` matters: we can sum the cost of (7) over all z harmonically, not by the number of possible new quotients.

For clarity, fix g,z and work in dyads `N<l≤2N` covering `[X/(Uz),XU/z]`. We have `p^.039≤N≤p^.051` eventually. On each dyad the fractional parts of `Ap/l²` have discrepancy `O(p^{−10^−12})`. Here are margins, as in [TAIL](../z132/TAIL.md) §7.2. Take `k` the nearest integer to `log p/log N−1` (subtract 1 after the ratio), so `19≤k≤25` in this range. At each integer frequency `1≤i≤p^{10^−11}` the kth derivative of `iAp/t²` on the dyad has fixed sign, bounded ratio of extreme magnitudes, and magnitude between `N^−1.52` and `N^−.48` eventually: it has size `≍_k iAp/N^{k+2}`. Difference `k−2≤23` times with positive shifts up to `J=⌊N^.005⌋`. By repeated integration, for each tuple the second derivative on the common interval retains bounded ratio and fixed sign and has magnitude comparable to some λ between `N^−1.53` and `N^−.35`. The normalized second derivative bound `O(√λ+1/(N√λ))` is `O(N^−.17)`. Van der Corput differencing takes a square root at each preceding step with `O(1/J)` added inside the square root (all intervals have length `N−O(23J)`), yielding `O(N^{−.005/2^23})=O(p^{−2·10^−11})`. Erdős–Turán at the indicated cutoff proves the claimed discrepancy.

Thus at fixed g,z the dyadic total satisfying (7) is `≪(XU/z)(p^{−ε/2+o(1)}+p^{−10^−12})`. Sum over z and over `g≤U` to get (3), for example with `δ=min(ε/4,10^−13)`. This is not a useful numerical onset. The bound fixes p throughout and needs no independence of either g or z from the incoming y. ∎

## 4. A pointwise converse when only the credit is retained

Reset the notation, writing `Y=y²`. Fix a sufficiently large prime `p≡1 mod 4`, uniformly for `1≤T≤p^.06`. Use a direct Type II start (1) with `hv,y≤T` and **primitive** `(h,v)=1`. We want an unrestricted minimum `y>1` there and a Type II payment (2) at a direct level K whose credit FD is divisible by both `C=Gd` and y. **No** requirement on the new quotient H, shift price, or second slot.

**Criterion.** Such a transfer exists iff the following test succeeds for some positive integers `A,W,C,V,D,b,G`:

    p=4CW−K,      K=A+W≤T,       A<W,       A=G b²,   G squarefree,
    V|W,        2G b | C W/V,        D | C W/V,        K | D+V.         (8)

Moreover the input and output are forced from these data, with `G|C` automatic:

    Old:   h=1,   v=K,   d=C/G,    y=2G b,     k=K+4CA,    x=CK.
    New:   z=1,   H=(D+V)/K,       F=C W/(D V),           x′=CW.

Exact same credit means `V=W`. In this case the new freedom is just

    2G b | C,          D=A+jK | C,          H=1+j,          j≥0.         (9)

Thus `j=0` is the HINGE §6 exit; `j>0` offers a different divisor of C. In Elsholtz–Tao notation this payment has `(a,b,c,d)=(D,V,H,F)`, since `Hp=4DVHF−D−V`. In (9), `j=0` is exactly the `c=1` (★) presentation; `j>0` by itself does not exclude other ★ presentations. For the general (8), using the opposite orientation of the same payment requires testing the credit and `V|W` again. The primitive hypothesis is on the old lift only; cancelling a common factor of h and v may change the specified old credit, so we do not impose it without comment on other populations.

**Necessity.** Let `FD=Cw`, `W=wV`, so `x′=CW` and `v/2<W<2v` by the direct ranges. `W=v` would pay at the old x, impossible. Write

    L=Y+4hG(W−v),     hK=v+dL,      K=k+4C(W−v),      D=HK−V,
    D | G w(Hv−hV),              D | d w(Hk−V).                       (10)

The divisibilities follow by multiplying `hD` by `G w` and D by `d w`, respectively, and using `D|Gdw`. The first right side is nonzero: otherwise `h|H`, `v|V`, `v|W`, impossible. Hence `D≤6G H T²` using `V,w≤2v` and `hv≤T`.

If `W>v`, write `J=W−v`. Then `D≥4HC−V≥2HC` since `C>p/(4T)`. Thus `d≪T²`, `k≤v+dY≪T⁴`, and the second right side of (10) is `O(H T⁷)=o(HC)`. This forces `V=Hk`, `D=4HCJ`, so `D V|C W` gives `4H²Jk|W`. Consequently `v/J=W/J−1` is an integer `≡−1 mod k` dividing x. This already pays at the old level: in (1) take gcd 1, uncredited factor `v/J`, coefficient `x/(v/J)`, debt 1. Contradiction.

If `W<v`, positivity `v+dL>0` gives `4hG(v−W)<Y+v/d≤2T²`. Thus `G≪T²` and `d≫p/T³`, forcing `L≥0`. If `L≥1`, `D≥Hd/h−V≫Hp/T⁴` contradicts `D≤6G H T²≪H T⁴`. Thus `Y=4hG(v−W)`. Since `(h,y)=1` by (1), we have `h=1`, `K=v`. Put `A=v−W`. Now `k=K+4CA<p=4CW−K` gives `A<W`. As in HINGE §6, G must be squarefree: if `q²|G` at a prime q then `q|y` and replacing `(G,d,y)` by `(G/q²,q²d,y/q)` preserves (1) at smaller debt. Therefore `A=G b²`, `y=2Gb`. All requirements of (8) follow.

**Sufficiency.** In (8) we have `(K,W)=1` by primality and `K≡3 mod 4`. Hence `(K,A)=1`, `G|C` because `G|CW/V`, `(G,W)=1`. With the displayed old data, `y=2G b≤2A<K`, `(y,v)=1`, `k=v+d y²<p` since `4C(W−A)>2K` for large p. The old third denominator is `pK/(4A)`, nonintegral. HINGE §2 gives the **unique unrestricted minimum** here: G squarefree, `(G,K)=1`, `G,K,y≤p^.06`, `K>1`. The new data satisfy (2) at z=1 by substitution; their credit `CW/V` does both jobs. ∎

## 5. A changed quotient can beat every fixed short ★ test

**Theorem.** For arbitrarily large squarefree G and then infinitely many K of the form `2s+9G` with s prime as below, take **any** integer cutoff `B≥K`. There are infinitely many primes `p≡1 mod 840` with the following simultaneous properties:

* A transfer (9) with this K from the unique old minimum `6G` to one, keeping exactly the old credit but abandoning both integral old denominators x and pC in either orientation of the payment. The new quotient can be required to exceed B.
* No `p=4u t w−u−w` with positive `u,w≤B`, t arbitrary. In particular no ★ as in HINGE (15) with `u+w≤B`.

The order `G,K,B,q,p` matters. In (11), `p>4M/s^e`, `s^e≤B` and `log M∼B` by PNT. Thus `B≤(1+o(1))log p` as B grows: the cutoff supplied by this construction is at most logarithmic, not `p^.06`. This is a relative separation of tests, not a way of populating (8) from arbitrary unpaid data.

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

    P T^{o(1)} (T^(−1/6)/log P + (log P)/T)                          (13)

primes with data (8) (replace its upper bound on K by this dyad) but **without** a ★ `p=4u t v−u−v` with `u+v=K`. This counts primes admitting the displayed arithmetic data through `T≤P^.1`. For the interpretation as an exclusion on primitive transfers, apply §4 only within its original hypotheses, in particular `hv,y≤p^.06`; then `K=v≤p^.06`. In particular this is power-sparse for power-growing T, and negligible among primes of the dyad if `T≥(log P)^(2+ε)` for fixed `ε>0`. No relative estimate among primes failing short ★. The count cannot disprove a route specifically targeting those exceptional primes. It also says nothing against populating a transfer that *sometimes* implies ★ without having to assume ★ beforehand.

**Proof.** Write

    r=G b,     A=r b,     W=V w,       K=A+W,      C=r n,
    D=H K−V,   d₁=(D,r),   d₂=(D,w).

Indeed `r|C` by (8) and `(A,W)=1`. We have `W≍T`, `(K,rw)=1`, `(r,w)=1`, `rw≤AW≤K²/4≤T²`. If `A|C` there is already ★ at K; thus `A>1`. If `Hw=1` then `D=A|C`, also excluded. Consequently `D≥HK/2`: for `H≥2` use `V<K`, otherwise `V≤W/2`. Also `H≪P`, since `D|Cw` and `C W=(p+K)/4`. Given `r,b,V,w,H`, count n by

    n≪P/(r T),        D/(d₁ d₂) | n.

There is no rounding loss for positive multiples. This counts at most `O(P/T²)` times the weight `d₁d₂/(rH)`. For `H≤T³` we can and do multiply this bound by `T^{o(1)}/log P` by Brun–Titchmarsh: p lies in the single class `−K` modulo `m=4W r D/(d₁d₂)≪T⁶≤P^.6`. This class is reduced by `(K,rW)=1`, `(K,D)=(K,V)=1` and K odd; `m/φ(m)=T^{o(1)}`. We suppress `T^{o(1)}` factors below, all from divisor or totient bounds on **fixed powers of T**, or logarithms in T.

First take `H>T^{1+δ}` for `δ=1/6`. For each `d₁|r,d₂|w`, H is in a single class modulo `d₁d₂` because `D≡0` there. Thus

    ∑ d₁d₂/H ≪ log P + d₁d₂/T^{1+δ} ≪ log P + T^{1−δ}

for each choice, by summing the progression. For `H>T³` alone the same argument gives `O(log P+T²/T³)=O(log P)`; for `H≤T³` the first estimate has `log T` in place of `log P`, and we use the extra prime saving above. The r,b sum with weight `1/r` costs `T^{o(1)}` since `b|r`; the `V,w` count costs `T^{1+o(1)}`. This gives (13) for this range.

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

contradicting (14)'s nonvanishing. Thus the right side is **nonzero**, which suffices. For fixed `H,u,v,e,b,V` there are `T^{o(1)}` signed divisor pairs, each determining `d₁,d₂`, then `r=A/b` and `w=W/V`. The weight without `1/H` is at most `d₂≤2T`. Hence this range costs `T^{1+5δ+o(1)}` per H before that factor. Summing `1/H` over the short range gives only a logarithm in T. Since `1+5δ=2−δ`, multiplication by `O(P/T²)` with the extra prime saving proves (13). ∎

## 7. A simultaneous separation in all seven charts

This version uses two independent primes. It keeps both K and the old minimum on the same growing scale. We test the **actual** seven periods of [z78 WILD_ES](../z78/WILD_ES.md) §6, as in [z111 BLIND](../z111/BLIND.md) §2; it is not a statement about every search height.

**Theorem.** For every sufficiently large S there are `G,s` prime in `(S,2S]`, `(12S,24S]` respectively and infinitely many primes `p≡1 mod 840` such that:

* (9) holds with `A=9G, W=2s, K=2s+9G`. The transfer is from the unique unrestricted old minimum `6G` to one, keeping exactly the same credit but abandoning both integral old denominators in either orientation.
* `H_ES(p)>S^2.01`. In particular no ★ with both variables `≤S^1.004`, and no Type II p-slot label `4FHD−1≤S^2.01` of any payment.

In fact the pair can be chosen from almost all pairs in the prime classes used below. This is not a record as a bound in p. The point is to have the prescribed transfer **simultaneously**. As in §5 the payment is planted, here using one extra prime after all the small-period tests. No control on the proportion of primes p.

**Proof.** Take `G≡1 mod 8`, `s≡3 mod 4`, `s≡1 mod 3`. Write `T=S^2.01`. Choose these primes independently and uniformly; each pool has size `≫S/log S`. Prescribe

    p≡1 mod 840,     p≡−K mod 16sG,     p≡3−K mod 9.                   (16)

These are compatible unit prescriptions: `K≡7 mod 8`, `K≡2 mod 3`, `(K,sG)=1`. At primes through T other than s,G draw independent uniform square units, conditioned at `2,3,5,7` on (16). These finite prescriptions have bounded cost (the 2-adic class is `1 mod 8`). At s and G take independent uniform lifts of the specified first digits. Only the digits through the maximal prime powers in periods `≤T` are needed.

Use the seven-chart table, repeating it here to make the separation check unambiguous. All entries use positive integers and unit classes. Discard non-units, require the coprimalities in z78 §6, and split roots into individual residues. The table counts a residue as an atom even if the corresponding solution would be imprimitive.

    row   period m      test
    I1    4ad           p≡−f (m),    f|4a²d+1
    I2    4acf          p≡−f (4ac),  ap≡−c (f),       (4ac,f)=1
    I3    4cdf          p≡−f (4cd),  p²≡−4c²d (f),    (4cd,f)=1
    I4    4ab           pe≡−1 (m),   e|a+b
    II1   4ab           p≡−e (m),    e|a+b
    II2   4acd−1        p≡−4a²d (m)
    II3   4ade          p≡−4a²d−e (m),                (4ad,e)=1.

There are `S^{o(1)}` atoms per m by the divisor bound and root count (all the auxiliary dividends are polynomially bounded). If `s,G∤m` in the sense that **neither** divides m, the unit-square obstruction excludes the atom. If just s divides m, for a fixed atom at most `O(1)` primes s in the pool divide m. Given s, the residue `−9G mod s` fixes G up to `O(1)` possibilities. Thus the probability over the pair is `≤S^{−2+o(1)}` before all other digit tests. Given such a pair, the remaining cost in probability is `≤S^{1+o(1)}/m` by uniform higher digits at s and the bounded local square indices elsewhere (`4^{ω(m)}=S^{o(1)}`). The same bound with s,G interchanged uses `−2s mod G`. The expected total of these incidences is `≤S^{−1+o(1)}` by harmonic summation.

**Both primes in m.** Here `m=t sG`, `t≤S^.01`. We show that only `o(S²/log²S)` pairs have even one such hit. In what follows one may fix t and any factorization of its small part in a table row at total cost `S^{.01+o(1)}`. Each of s,G occurs just once. A fixed number of assignments of s and G to the monomial factors is sufficient in all rows except II2, where they divide `4acd−1`, not acd. The following two elementary counts will be used:

1. If `K R=1+j sG` for any integer R and `1≤j≪S^.52`, then `K | 2−9jG²`. Given G,j this allows `S^{o(1)}` possibilities for K, hence s, by the divisor bound. In particular this covers all `R≪S^1.52` satisfying `K R≡1 mod sG`.
2. If `L=K+j sG`, `0≤j≪S^.5`, then `s(2+jG)≡−9G mod L`. Thus `L|1+c s^u G^v`, with fixed small positive c and `1≤u,v≤2`, implies

       L | (2+jG)^u + c (−9)^u G^{u+v}.

   The dividend is nonzero modulo G. For fixed `G,j,c,u,v` this again allows only `S^{o(1)}` choices of L, hence s. Likewise `L|(1+t sG)²` forces `L|(2+jG−9tG²)²`, with the same conclusion. In these counts c is determined by the small factors of the row.

Now check the table:

* **I1.** If `f≤S^2.5`, apply count 2 to `f≡K mod sG` and `f|1+4a²d` (both prime exponents in `4a²d` are in `{1,2}`). Otherwise `R=(4a²d+1)/f≪S^1.52` because `4a²d≪T²`. Apply count 1.
* **II2.** Set `L=4a²d≡K mod sG`. If `L≤S^2.5`, use count 2 and `L|(m+1)²`. Otherwise `R=(m+1)²/L≪S^1.52`; use count 1.
* **I4 and II1.** First suppose `a=a₀s, b=b₀G` up to order. Then `e≤a+b≪S^1.01`. I4 uses count 1. In II1 we need `e=K`, so `a₀s+b₀G=cK` with `c≪S^.01`. Reducing separately at both primes gives `a₀=2c,b₀=9c`. Now `9|m` and `p≡−K mod 9`, impossible by (16). In the other distribution, `a=a₀sG, b=b₀` up to order. In II1 set `J=e`, in I4 set `J=(a+b)/e`. Then `J|a+b` and `J≡d₀K mod sG` with `d₀=1` or `b₀` respectively. If `J=d₀K` then `K|2b₀−9a₀G²`, a nonzero dividend giving the same divisor bound at fixed G. Otherwise `J≥sG`, `(a+b)/J=c≪S^.01`. This forces `c d₀ K≡b₀ mod sG`, impossible by size.
* **I2 and I3.** If both divide `m/f`, then `f≡K mod sG` is too small. If both divide f then in I2 we need `aK≡c mod sG`, impossible by size; in I3 we need `s|81G²+4c²d`, leaving divisor-many s at fixed G and small factors. Otherwise write `K=λr+μl` where `(r,l)` is `(s,G)` or `(G,s)`, `r|m/f`, `l|f`. Now `f≡K mod r` gives `f=μl` by size. Since f is odd, `r=s,l=G,μ=9`. In I2, if `a=a₀s`, then `G|2a₀s²−c`, leaving divisor-many G at fixed s. If `c=c₀s`, then `G|2a−c₀`, so `c₀=2a`; now `9|a(p+2s)` and `(a,9)=1`, contradicting (16). In I3, `G|s²+c²d`. If `c=c₀s`, this forces `G|1+c₀²d`, impossible by size. If `d=d₀s`, it gives `G|s+c²d₀`, again a divisor bound.
* **II3.** Both in `4ad` would give `K≡e mod sG` and both in e would give `K≡4a²d mod sG`, both impossible by size. For the split use the preceding notation with `r|ad,l|e`. Again `e=μl`. If `a=a₀r`, then `l|4a₀²rd−λ` gives a nonzero dividend at fixed r. If `d=d₀r`, then `l|4a²d₀−λ` is impossible since `λ=2` or 9.

The counts are `≤S^{1+.52+.01+o(1)}` pairs in total. Thus for almost every pair there is a choice of residue digits with no hits: the expected one-prime incidences tend to zero and the two-prime pairs were removed absolutely. Fix those digits. Take a fresh prime `q>T` with `q≡3 mod K`, imposing `p≡−K mod q` as in §5. CRT and Dirichlet yield infinitely many p. We have `16·3·G·s·q|p+K`, and the same (9) gives the transfer, since `A<W`, `T` is fixed before p grows and all §4 size conditions eventually hold. Finally, ★ with both variables `≤S^1.004` would trigger II1 at period `≤4S^2.008<T`; a debt-one Type II payment (`z=1`) in (2) has `r=4F H D−1` and `p≡−4FD² mod r` by `r V=H p+D`, hence triggers II2 at period r if r is small. ∎

## 8. The nonprimitive alternative is also sparse

There is one way out of the proof of (8) if the old `(h,v)=1` is dropped. It gives the new payment’s label `4FHV−1=m/L` with `m<gy²` on the reduced shift `ap+b` in (18). In particular it cannot systematically supply the complementary branch to §6 at power-growing **old shift price** either, irrespective of whether ★ holds. The payment's K need not be small in this alternative.

**Theorem.** Suppose instead `g=(h,v)>1`, with `hv,y≤p^.06` and all the other requirements of §4. In a dyad `P<p≤2P` at `T≤hv<2T` there are at most

    (P/log P) T^{−1/4+o(1)}                                         (17)

such primes. The argument requires both `C|FD` and that `y>1` attain the unrestricted minimum at k. Minimality excludes an old-level payment in §4 and forces r squarefree below. We do not need `y|FD`.

**Algebra.** The proof of §4, with its size parameter `p^.06`, requires `Hv=hV` here: otherwise the same argument forces `h=1`. Since `(h,y)=1`, `g|d` in (1). Put

    h=g a,    v=g b,    d=g d₀,    M=ab,    H=t a,   V=t b,
    FD=Cw,    j=t w,    W=j b,    g/2<j<2g,   j≠g.

The integer t exists by `(a,b)=1`. Now (10) gives

    D=t d₀ L,   L=y²+4GgM(j−g)>0,    t L|Gg w,    (L,g)=1.

Thus `L|G j`, excluding `j>g` since then `L>4Gg M`. Replacing `(G,h,v,d)` by `(Gg²,h/g,v/g,d/g)` preserves all old denominators and y in (1), but increases the credit from C to `gC`. As `w≤j<g`, the payment covers C but never this larger primitive credit. The **other** paid p-slot label satisfies

    m=4Gg²M−y²=4Gg M j−L,        m d₀=a p+b,
    4F H V−1=m/L≡−1 mod 4M,      m<g y².                          (18)

Indeed `F=Ggw/(tL)`; the last bound uses `y²−L=4Gg M(g−j)`. This is a label on the same reduced shift `ap+b`, not generally a short ★. Also `m≍GT` since `L≤Gj` and `j>g/2`. By (18), `m<g p^.12≪P^.15`, so fixed data for `m,a,b` cost `≪(P/log P)(GT)^{o(1)}/(GT)` primes by Brun–Titchmarsh: the class modulo m is reduced by the displayed equation and `(a,b)=1`, `p>m` (incompatible classes can simply be dropped).

**Counting the data.** Write

    r=(G,L)=(G,y²),    G=r E,     L=r l,    y=r z,   l|j.

Here r is squarefree: a prime square dividing r would allow exactly the debt reduction used in §4. Then

    r z²=l+4E g M(g−j),     z≪√(ET/r),     g² M≍T.                     (19)

We count `g,M,j,r,E,l,z` with weight `(GT)^{o(1)}/G`, including divisor costs for `a,b` with product M. No multiplicity from t is needed, since (18) determines the tested progression without it.

* For `l≤(GT)^{1/4}`, fix r and take a dyad `E≍U` starting at 1. Given `l≪(rUT)^{1/4}` and `z≪√(UT/r)`, factor the **positive** integer `(r z²−l)/4` in (19) as `E g M(g−j)` at cost `(rUT)^{o(1)}`. The weight sum for this r and dyad is therefore

      ≪ T^{3/4} r^{−5/4} U^{−1/4} (rUT)^{o(1)}.

  Even with these divisor losses the sum over r and dyads U is `≪T^{3/4+o(1)}`: bound each subpower by a sufficiently small fixed power, then take that power to zero. This also covers G very large compared with T.
* Otherwise `G≪T` since `l|j<g≪√T`. Write `j=u l`; then `u≤g T^{−1/4}` and

      r z² ≡ 4E g² M mod Λ,          Λ=4E g M u−1 ≫ E√T.

  With `r,E,g,M,u` fixed, the right side is a unit. Thus r must be a unit as well, and there are at most `2^{ω(Λ)}` root classes, each containing boundedly many z by (19). Each z determines l. All parameters are polynomially bounded in T here. The `g,M,u` count is `≪∑_{g≪√T}(T/g²)g T^{−1/4}≪T^{3/4} log(2T)`. Summing the `1/(rE)` weight costs only logarithms.

The two estimates and the progression bound give (17). ∎

**Example where the branch is real.** Take arbitrarily large primes `p=239d₀−10≡1 mod 840` with `11|d₀`, possible by Dirichlet and CRT. Use `G=1,h=3,v=30,d=3d₀,y=11`, `k=121d₀+10`, `x=90d₀`. Here `g=3,a=1,b=10`, and `t=1,w=j=2,L=1` give `F=6,H=1,V=10,D=d₀`, `K=d₀+10`. The credit `6d₀` covers both `3d₀` and 11. The old minimum is 11, **not** with a unique minimizing lift: the same denominators have `G′=9,h′=1,v′=10,d′=d₀,y′=11`. Apply the proof of HINGE §2 at these latter data: in the large-V case `11²|9` is impossible; in the large-gcd case `11²|9z²` still gives `11|z` for the competing debt. These are the only squarefreeness uses before uniqueness, and its size and coprimality hypotheses otherwise hold for large p. The payment does not retain the **larger** old credit `9d₀`. It is itself a classical ★ at the large K, consistent with (18).
