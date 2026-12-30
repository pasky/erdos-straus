# RELABEL — changing both the uncredited factor and the quotient

## §0

Result: At a fixed sufficiently large hard prime, for all but power-sparsely many **odd** arrivals y on the HUB or COSINE scale, neither p-slot label of **any Type II payment** has gcd above `p^(.90+ε)` with the incoming quadratic `4pg+y²`. More generally the same deletion precludes the designated integral p-slot label at all sufficiently small odd outgoing debts (§1). Even an arbitrarily large new quotient is covered.

Label: §2 PROVED elementary; §3 PROVED relative to van der Corput differencing, the second derivative test and Erdős–Turán. The application to real unpaid minima uses [HUB](../z132/HUB.md) §1 or [COSINE](../z131/COSINE.md) §1 with their §0 inputs, including Dirichlet GRH and for COSINE Hughes v1 internals as adapted, unrefereed. No independent review of those inputs here.

Scope: Reusing a large divisor on a **p-slot label**, not arbitrary changes of level, gcd of the denominators themselves, or two payments using disjoint labels. No requirement of coverage, nesting, minimization or small outgoing shift price. The exceptional set need not be empty; the result does not exclude dedicated choices within it, other intersections, or Type I. No ES conclusion.

Review: none.

Triage: BARRIER-SCOPED (cofactor recycling; compare [FREE](../z131/FREE.md) §§1–5).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No positivity argument. The actual supply needs a prime `3 mod 4` split for `−p`, impossible at an odd unit square.|
|F2 numerator eight|The label is `4FHD−1`, with four used also in the parity exclusions. Nothing inferred for `8/131,8/241`.|
|F3 composites|Primality in passing from direct lifts to the factorizations; no assertion of supply at 4545.|
|F4 restricted|An exclusion for one reuse mechanism, no restricted success predicted at 409,2521,3361.|

All sampling and deletions fix p, also near squares. The surviving exact branch has an actual divisor test, not just a reciprocity sign. No lower bound for that tied test is supplied.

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
