# RELEASE — the cost of retaining a Type II denominator

## §0

Result: At a prescribed large prime, the two forms in [HINGE](../z132/HINGE.md) §1 are exhaustive **without exceptional primes** at small shift price **and** debt. In the original paid orientation, releasing just a factor two replaces HINGE's short ★ by a different short Type II test (§3); the other form loses almost the entire old credit. The small-credit geometry of [HUB](../z132/HUB.md) instead has the explicit test in §4.

Label: PROVED, elementary relative to [EIGHTH](../z132/EIGHTH.md) §5 and HINGE §§1–2 (base `64dabdfcc`, algebra only), CRT and Dirichlet for §3's separation examples, the divisor bound for §4. No use of EIGHTH's exceptional set or of the analytic supply to prove the tests.

Scope: Positive integral lifts at selected levels at the **same** prime. Counts of incompatible choices or exact maps, not a population theorem supplying a paid level. The separation is from ★ with the same sum and from any preassigned finite sum bound, not from all ★ through a growing bound. No ES proof or disproof.

Review: none.

Triage: BARRIER-SCOPED (merge with HINGE/EIGHTH).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The exit gives positive Type II data; at squares this is excluded by T1 (FRONTIER §§3–4), not by the size estimates.|
|F2 numerator eight|The coefficient four enters `n`, the parity test and the payment. No implication for 8/131 or 8/241.|
|F3 composites|Primality is used for coprimalities and the lock. No prediction at 4545.|
|F4 restricted|The exact tests are not claimed to fire at 409, 2521 or 3361. No universal ★, López or single-field claim.|

There is no exclusion for near-squares in the fixed-prime arguments. The progression examples change the prime **only** to separate tests. The missing step against B2 is to produce a hit on one of the tied divisors below, not just a negative sign or a root at the same prime. No lower bound is inferred from the number of partial lifts.

## 1. Orientation

Let `p≡1 (4)` be prime. A direct lift at `k≡3 (4)`, `0<k<p`, `x=(p+k)/4` uses `G|x`, `u>0`, `k|T+4Gu²` with `T=1` (I) or `p` (II), all integral. Set `d=(u,x/G)`, credit `Gd`, debt `y=u/d`. Where required, minimal means minimum debt among **both** types and all lifts at this k. Fix an unpaid Type II lift, so for positive integers v,h we have

    Y=y²,   x=Gdv,   (v,y)=1,   kh=v+dY,   C=hGd,   n=4C−1,
    nv=hp+dY,    nk=p+4R,   R=Gd²Y,    Y∤pGvh,
    4/p = 1/x + 1/(pC) + Y/(pGvh).                                  (1)

In particular `y>1` and `(y,h)=1`. Assume `p∤C n`. For a payment with the **same** denominator `pC`, the two-unit split of `n/(pC)` gives

    C=F a t,      n b=pt+a,      R′=C a/t,      k′=(a+b)/t,
    x′=F a b=Ck′−R′,     p=4F a b−k′.                               (2)

Indeed, the two coprime factors in the split have product dividing `pC` and sum divisible by n; they cannot both come from C since `C+1<n`. Write them as `pt,a`. Conversely (2) requires just `at|C, n|pt+a`, and `(a,t)=1` may always be arranged by reduction. Then `t|a+b`, `R′|C²`, and the payment denominators are `x′, pC, pFbt`. Equivalently `R′|C²`, `n|p+4R′` suffice: reduce `R′/C=a/t`, so `at|C`, and `4C≡1 mod n` gives (2). The paid level is direct automatically if `k′<p` (it is positive and `3 mod 4`); this will hold in the applications below.

The **original** orientation gives new credit `F a=C/t`; the **swapped** orientation gives `F b=x′/a` instead. Indeed `a,b` are coprime, since a common prime divides `pt` and is coprime to t, and `p∤C`. Use the Type II lifts with coefficient F, root a or b, respectively. In the first orientation the multiplicative loss of old credit, defined as `(Gd)/(Gd,F a)`, is

    m=t/(h,t).                                                       (3)

Whole debt coverage means `y|F a` or `y|F b` in the respective orientations. We never require product divisibility by the old debt and credit together.

## 2. Two small heights remove all power exceptions

**Theorem.** Suppose `hv,y≤Z`, `20 Z¹¹<p`. No minimality or credit condition is needed. Every payment retaining `pC` has one of the following forms, where one must still impose `R′|C²` and `n k′=p+4R′` with positive integral parameters:

* Equal: `hk′=v`, `R′=dY/(4h)`.
* Strict: `h=1`, `N=v−k′>0`, `Y=4GN`, `R′=N/4`.

In particular `k′<p`. The point of the two heights is that neither row suffices as a pointwise classification with only the old shift price bounded (compare EIGHTH §§1–4).

**Proof.** Here `p∤C n` follows from `h<p`, `Gd|x<p`, `nv=hp+dY`, `y<p`. Use the algebra in EIGHTH §5. `R′=R` would imply `Y|h²G`, impossible. If `R′>R`, then `h a−dYt=i n` for a positive integer i. Put `f=C/a`; then `t|f`, `if<h` since `if n<h C`, and

    (h−4if)C=f(dYt−i),     d|if.

The coefficient of C cannot vanish: otherwise `i=dYt`, `h=4if` contradict `(h,y)=1`. Hence `C≤h³Y+h` and `p<4v C/h≤8Z⁵`.

For `R′<R` put `M=hk′−v`. If `M>0`, take the EIGHTH integers

    A=(k−k′)/4=(R−R′)/n,   B=h²GA/R′,   L=hY−4MB,   J=dL−hM.

Indeed `R′=GdM+A`, `B=h²G−M(C²/R′)/d` is integral since `d|4hR′+M`, and `hGJ=B(dY−M)>0`, `J(hGL−YB)=(2MB)²`. Thus `M,B≤hY/4`, `J,hGL−YB≤h²Y²/4`. **Both** factors of the old credit are bounded:

    d=(J+hM)/L≤h²Y²/2,       G≤hY²/2.

It follows that `p<4Gdv≤v h³ Y⁴≤Z¹¹`.

Now `4hR′=d(Y−4hGN)+N`, `N=−M`. This gives the equal row if `N=0`. For `N>0`, `4hGN<Y+N/d`, hence `G≤Z²`; also `R′|h²G² N²` by reducing the identity modulo `R′` and using `R′|C²`. Unless `Y=4hGN`, we obtain `d≤4h³G²N²+N`, so `p<4Gdv≤20 Z⁹` since `N<v`, `hv≤Z`. Thus `h=1` by `(y,h)=1` and the strict row follows. ∎

In the strict row, `C>p/(4v)`, `R′<v/4`, so `m=C/(C,R′)>p/Z²`. Coverage in the original orientation is equivalent to `y|C` and `16G|y`, since `R′=y²/(16G)`, `F a=(C,R′)`. In particular this is a real restriction beyond HINGE §4. Conversely if `Y=4GN`, `N<v`, `y|C`, `16G|y` and `h=1`, then `R′=y²/(16G)` divides `C²`, `k′=v−N` gives (2) and the credit covers y.

## 3. Small loss: a reduced Type II parameter, already two

Consider the equal row. Then `h|v`, and `h|d` by `kh=v+dY`, `(h,y)=1`. Normalize the old lift to

    w=v/h=k′,    E=h²G,    D=d/h,     C=ED,
    x=Cw,        k=w+D Y,       a/t=Y/(4E)   in lowest terms.       (4)

This changes neither the triple nor the debt (it raises the credit to C). Write `a=α r²`, `α` squarefree and `δ=2` if `4|t`, 1 otherwise. In any minimal start one necessarily has

    y=2αr/δ,       E=α t/δ².                                        (5)

Indeed `E=t y²/(4α r²)` is integral, forcing `2αr/δ | y` by valuations, including at 2 since `(t,a)=1`. Any larger multiple scales E by the square of that multiple. Replacing it by (5), and D by the corresponding larger divisor of C, preserves (4) and gives a lower debt with `(y,w)=1`, impossible. Moreover `h²|E`, `(y,h)=1` imply `h²|t` (including at 2 by (5)), so `m=t/h` and `h|m`. In particular loss one forces `t=1`; loss two forces `t=2, h=1` since `t=4, h=2` contradicts `h²|E`.

Here is the exact small-loss criterion. Fix an integer `1≤m≤p^.02` and take p sufficiently large. The following are equivalent:

1. An unpaid minimal Type II start with `hv,y≤p^.06` admits an original-orientation payment retaining `pC`, covering y and losing exactly m.
2. There are positive `a,b,F,t,h` with

       (a,t)=1,     w=(a+b)/t integral,    p=4F a b−w,    a<b,
       t=hm,     h|m,    h²w≤p^.06,
       1<y=2αr/δ≤p^.06,   E=α t/δ²,   h²|E,   (y,h)=1,   y|F a.      (6)

The last coverage condition says just `2|δ F r`. At `m=1` this is HINGE §6. At `m=2` it becomes `t=2`, odd a,b and even F, with `w=(a+b)/2` instead of `a+b`.

**Proof.** Necessity follows from §§1–2, (4)–(5) and `k=w+4C a/t<p=4C b/t−w` giving `a<b`. Conversely take (6) and put `C=Fat`, `D=C/E=F r²δ²`, `G=E/h²,d=hD,v=hw`. Then `(y,v)=1`: odd prime factors of y divide a and are coprime to w by primality and `a,b≤tw<p`; w is odd. The level `k=w+4C a/t` is direct since `b>a` and `C/t=F a> w/2` for large p (`p<4F a t w`, `t w≤p^.08`). We have (1), and it is unpaid: `Y|pGvh` would imply `Y|E`, hence `4a|t`, impossible except `a=1, 4|t`, where `y=1` is excluded. The payment (2) gives the desired credit and loss. It remains to check unrestricted minimality.

Use the h-normalized lift (4). Here `w,y≤p^.06` and `E w≤y m w h≤p^.14`. Every prime dividing y occurs in E with valuation at most one by (5). The lock in HINGE §2 extends as follows. We have `k≥D Y>pY/(4Ew)`, `x/k≤Ew/Y`, `pY≡−4Ew² mod k`, and `(D,w)=1` by primality in `p=(4Ew−Y)D−w`. For a competitor `x=J l V`, root `l z`, gcd l and debt `z≤y`, require

    I: k|YV−4Ew² l z²,          II: k|V+l z².

Vanishing in I forces `w²|V` since `(w,y)=1`, and so `w|D`, impossible (`w≥3`). Thus either `V≥k/(2Y)` or `l≥k/(8Ew²Y)` in both types. In the first case `J l²≤4(Ew)²`; then I requires `k|1+4J l² z²`, impossible by size. II requires `k|Y J l² z²−Ew²`, forcing equality, impossible since `Y∤E`. In the second case `J V²≤64 E⁴ w⁶`, and multiplication by JV and `xY≡−Ew² mod k` give

    I: k|Y² J V²+4E²w⁴ z²,       II: k|Y J V²−Ew² z².

Every dividend compared with k in these two cases has absolute value `<k`: the largest scale ratio is `O(E⁵ w⁷ Y/p)≤O(p^{.70+.12+.12−1})`. Thus only II and `Y|E z²` are possible, forcing `y|z` by the valuation property. This proves minimality. ∎

**Separation.** For any fixed integer `B≥1` there are infinitely many primes `p≡1 (840)` passing (6) with `m=2` but no ★ with sum w, nor with sum at most B. Take M divisible by 840 and every `4ij` for `i+j≤B`. Fix an odd prime `a>M` coprime to M with `a≡−1 mod M`. By Dirichlet choose a prime b arbitrarily large with `b≡−2−a mod 2M`; this is a unit class. Then `w=(a+b)/2≡−1 mod M`. Require `w>2aM+1`, `F=2M u`, and let `p=8M a b u−w` run over primes with u coprime to every prime through w. This is possible by CRT and Dirichlet: `(8Mab,w)=1`; at each other prime up to w avoid at most the two classes killing u or p. All bounds in (6) hold eventually. A ★ with `i+j=w` needs `ij|F a b`, hence `ij|2M a` since `i,j<w<b`. But `ij≥w−1>2Ma`. For `i+j≤B`, `p≡1 mod 4ij` is incompatible with `p≡−i−j mod 4ij` since `1+i+j<4ij`. This is not a separation from ★ with **all** sums `≤p^.06`.

## 4. An interface for small C and original orientation

Fix a Type II start (1) with `h=1`, coefficient `G=e`, `C=ed`, `p∤C n`, `1<C<p/4`. Here **no** bound on v is required. Then `n|y²+4pe`. To cover y in the original orientation requires `y|C`. Write `u=C/y` in that case, and suppose `n>16e u³`. Then the exact acceptance test is

    y|C,    16e|y.                                                   (7)

**Proof.** The split (2) requires `t|u` and `n|tY−4e a`, equivalently `n|t−64e a u²`. As `t≤u` the latter difference is strictly negative. Thus `a≥n/(64e u²)` and `l=C/a≤16e u²(1+1/n)`, so `l≤16e u²` by integrality. Multiplying the congruence by l gives `n|t l−16e u²`. Both terms are at most `16e u³<n`, so `a=t y/(16e u)` and `16e|y`. Conversely take `t=u, a=y/(16e)`; `at|C`, `n|pt+a` follow, and after reducing `a/t` the credit is a multiple of y. Here `k′=(p+4R′)/n<p` since `R′≤C²`, `C<p/4`, `C>1`. Sufficiency does not need `n>16eu³`. ∎

In HUB §5's notation take `C=bs`, `y=c`, `e|b` the product of primes above `L²⁰` selected from at most `100 log L` primes at most `exp(L^τ)`, `τ<1`, `L=log p`, `X=p^.05`. Then `e=p^{o(1)}`, `u=O(L^.37)` when integral. So (7) reduces to `c|bs, 16|c` since e is then coprime to u. Already `c|bs` forces

    n=4bs−1 | 1+64pe u²,                                          (8)

by multiplying the root condition by `16u²`. Hence at **each** fixed p there are only `p^{o(1)}` candidate b, even before requiring the earlier H: count e,u, then n by the divisor bound, then `bs=(n+1)/4`. This is an upper bound on the same distinct-b population as HUB, not on all possible payment methods. The number can be too small to force by a deletion-tolerant count of `X L^−.13` arrivals. With `e=g` and `u≤L`, the profiled input in [TAIL](../z132/TAIL.md) §§1–2 even forbids (8) since n must have a prime in the medium set omitting the factors of that integer. The restriction `u≤L` matters if one only assumes `s≤L` in TAIL (1).
