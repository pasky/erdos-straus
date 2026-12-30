# RELEASE — the cost of retaining a Type II denominator

## §0

Result: The two forms of [HINGE](../z132/HINGE.md) §1 are exhaustive at `hv,y≤Z`, `20Z¹¹<p` with **no exceptional primes**; low loss still forces a small prime nonresidue (§3), and on the [SCALE](../z131/SCALE.md) middle lift its bank rules out retaining `pA` with `y|x′` (y = SCALE's b) at every sufficiently large p where this input is present (§§7–9).

Label: PROVED relative to [EIGHTH](../z132/EIGHTH.md) §5 and HINGE §§1–2 (base `64dabdfcc`, algebra only), CRT, Dirichlet and quadratic reciprocity (§3), divisor bounds and elementary root counting (§§4–6), quadratic ideal factorization and the elementary unit gap as in SCALE §4 (§§7,9), reciprocity and the specified bank properties (§§8–9). The tests do not use EIGHTH's exceptional set or analytic supply. The HUB/TAIL upper bounds use only the stated sizes and profile restrictions. §4's optional independent 16-condition uses [COVER](../z131/COVER.md) §§2–3; the population and pair-count application is relative to [HUB](../z132/HUB.md) §§1–5 including its [HARMONIC](../z131/HARMONIC.md) §§2–3 thinning and §0 inputs (Dirichlet GRH and Hughes as adapted there, unrefereed). The obstruction in §8 is unconditional given the shape and bank; SCALE's supply is CONDITIONAL on its CM count (1), with Dirichlet GRH and its §0 inputs. §9's optional stronger bank selection is CONDITIONAL on the Dirichlet GRH prime estimate of SCALE §3 (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed).

Scope: Selected levels at the **same** prime, not a supply of payments. Releasing a factor two in the original orientation changes the short Type II test but still forces a prime nonresidue `<p^.08`; separation is only from ★ with the same sum and from any preassigned finite sum bound. At HUB's small-credit starts, original coverage has the test in §4 and swapped coverage is power-exceptional (§6). On the SCALE shape **without** its bank, retention with `y|x′` costs at most `P^{1/4+o(1)}` primes per dyad, or `P^{1/4+3κ+o(1)}` with `λ=y/(y,x′)≤p^κ`, `0≤κ<1/4`. The pointwise lower bounds on λ in §9 are subpower: `exp(.004m₀)` if the bank divides x′, `exp(.29m₀)` for the optional stronger bank. No exclusion of all uncovered payments, no ES proof or disproof.

Review: Independent cross-lab Opus, **ACCEPT-WITH-FIXES** in each scope below (links resolve on integration). See reports for finite replay ranges; no asymptotic-scale or priority check, no independent reproof of the analytic supplies. Final post-review changes not separately audited.
* At `109214b5c`: [A](../../data/z133/xreview/REVIEW_RELEASE_OPUS.md) `3b1c98989` and [B](../../data/z133/xreview/REVIEW_RELEASE_OPUSB.md) `f43db5b6e` checked §§1–4 including the pointwise bounds, lock, separation and original-orientation test. The cancellation in §3, repaired at `8fd12e62b`, avoids B's suggested `(E,w)=1` (false in general, as A notes). On A's R3, §4 spells out why the size test holds on HUB's retained profile, not from `e|b` alone, as B and E confirm.
* At `2a483f9d0`: [C](../../data/z133/xreview/REVIEW_RELEASE_OPUSC.md) `daca4cde6` and [D](../../data/z133/xreview/REVIEW_RELEASE_OPUSD.md) `451bed663` checked the §3 swapped variant and §§5–9 including the growing-e alternatives, exponents, Pell counts, SCALE sign obstruction and optional bank calculation, not the CM or GRH inputs.
* [E](../../data/z133/xreview/REVIEW_RELEASE_OPUSE.md) `0a7e51c44` checked only the changes `2a483f9d0..8fd12e62b`, including the reduced-split convention, repaired cancellation, uniformity in m and §4's independent 16-condition at the COVER/HUB interfaces.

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

**Convention: all exact losses below use the reduced split**, i.e. the most credit among the split lifts of this payment in the indicated orientation. The **original** orientation gives new credit `F a=C/t`; the **swapped** orientation gives `F b=x′/a` instead. Indeed `a,b` are coprime, since a common prime divides `pt` and is coprime to t, and `p∤C`. Use the Type II lifts with coefficient F, root a or b, respectively. In the first orientation the multiplicative loss of old credit, defined as `(Gd)/(Gd,F a)`, is

    m=t/(h,t).                                                       (3)

Whole debt coverage means `y|F a` or `y|F b` in the respective orientations. We never require product divisibility by the old debt and credit together. For clarity, an unreduced paid lift for the same ordered triple has `(a,b,t,F)` replaced by `(l a,l b,l t,F/l²)` with `l²|F`: indeed `R′/C` fixes `a/t`, then (2) fixes the rest. Such a lift divides either credit by l, so cannot improve coverage or decrease loss. Thus upper thresholds on the allowed loss work unchanged among all such split lifts. Deliberately wasting credit could change an *exact* loss.

## 2. Two small heights remove all power exceptions

**Theorem.** Suppose `hv,y≤Z`, `20 Z¹¹<p`. No minimality or credit condition is needed. Every payment retaining `pC` has one of the following forms, where one must still impose `R′|C²` and `n k′=p+4R′` with positive integral parameters:

* Equal: `hk′=v`, `R′=dY/(4h)`.
* Strict: `h=1`, `N=v−k′>0`, `Y=4GN`, `R′=N/4`.

In particular `k′<p`. We do not extend the classification to bounded shift price alone (compare EIGHTH §§1–4, including its examples conditional on Schinzel H).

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

Here is the exact small-loss criterion, with §1's reduced-split convention. Take p sufficiently large and any integer `1≤m≤p^.02`. The following are equivalent:

1. An unpaid minimal Type II start with `hv,y≤p^.06` admits an original-orientation payment retaining `pC`, covering y and losing exactly m.
2. There are positive `a,b,F,t,h` with

       (a,t)=1,     w=(a+b)/t integral,    p=4F a b−w,    a<b,
       t=hm,     h|m,    h²w≤p^.06,
       1<y=2αr/δ≤p^.06,   E=α t/δ²,   h²|E,   (y,h)=1,   y|F a.      (6)

The last coverage condition says just `2|δ F r`. At `m=1` this is HINGE §6. At `m=2` it becomes `t=2`, odd a,b and even F, with `w=(a+b)/2` instead of `a+b`.

**Proof.** With `Z=p^.06` the strict row costs `>p/Z²=p^.88>p^.02` by §2. Necessity follows from the equal row, (4)–(5) and `k=w+4C a/t<p=4C b/t−w` giving `a<b`. Conversely take (6) and put `C=Fat`, `D=C/E=F r²δ²`, `G=E/h²,d=hD,v=hw`. Then `(y,v)=1`: odd prime factors of y divide a and are coprime to w by primality and `a,b≤tw<p`; w is odd. The level `k=w+4C a/t` is direct since `b>a` and `C/t=F a> w/2` for large p (`p<4F a t w`, `t w≤p^.08`). We have (1), and it is unpaid: `Y|pGvh` would imply `Y|E`, hence `4a|t`, impossible except `a=1, 4|t`, where `y=1` is excluded. The payment (2) gives the desired credit and loss. It remains to check unrestricted minimality.

Use the h-normalized lift (4). Here `w,y≤p^.06` and `E w≤y m w h≤p^.14`. Every prime dividing y occurs in E with valuation at most one by (5): odd primes divide a and not t; if y is even then `δ=1`, `4∤t` and `(α,t)=1`. The lock in HINGE §2 extends as follows. We have `k≥D Y>pY/(4Ew)`, `x/k≤Ew/Y`, `pY≡−4Ew² mod k`, and `(D,w)=1` by primality in `p=(4Ew−Y)D−w`. For a competitor `x=J l V`, root `l z`, gcd l and debt `z≤y`, require

    I: k|YV−4Ew² l z²,          II: k|V+l z².

Vanishing in I gives `D Y=4J w l² z²` on using `J l V=E D w`. Hence `w|D` since `(w,y)=1`, impossible (`w≥3`). This cancellation matters because w may share factors with E. Thus either `V≥k/(2Y)` or `l≥k/(8Ew²Y)` in both types. In the first case `J l²≤4(Ew)²`; then I requires `k|1+4J l² z²`, impossible by size. II requires `k|Y J l² z²−Ew²`, forcing equality, impossible since `Y∤E`. In the second case `J V²≤64 E⁴ w⁶`, and multiplication by JV and `xY≡−Ew² mod k` give

    I: k|Y² J V²+4E²w⁴ z²,       II: k|Y J V²−Ew² z².

Every dividend compared with k in these two cases has absolute value `<k`: the largest scale ratio is `O(E⁵ w⁷ Y/p)≤O(p^{.70+.12+.12−1})`. Thus only II and `Y|E z²` are possible, forcing `y|z` by the valuation property. This proves minimality. ∎

**Swapped variant.** At swapped loss `m′≤p^.02` the criterion is exactly (6) with `y|F b` replacing `y|F a`, and `m′=a m` (m is now auxiliary). Indeed `(b,at)=1` by reduction and `b=tk′−a`; in both rows `h|t`, so `(C/h,F b)=F`. In the strict row `m′=at=C/F>p/v²≥p/Z²` since `F≤R′<v/4`. In the equal row we can use the same proof since `m≤m′`. Even permission to ask only `y|x′` does not relax the low-height size classification in §2, which assumed no coverage at all.

**Separation.** For any fixed integer `B₀≥1` there are infinitely many primes `p≡1 (840)` passing (6) with `m=2` but no ★ with sum w, nor with sum at most B₀. Take M divisible by 840 and every `4ij` for `i+j≤B₀`. Fix an odd prime `a>M` coprime to M with `a≡−1 mod M`. By Dirichlet choose a prime b arbitrarily large with `b≡−2−a mod 2M`; this is a unit class. Then `w=(a+b)/2≡−1 mod M`. Require `w>2aM+1`, `F=2M U₀`, and let `p=8M a b U₀−w` run over primes with U₀ coprime to every prime through w. This is possible by CRT and Dirichlet: `(8Mab,w)=1`; at each other prime up to w avoid at most the two classes killing U₀ or p. All bounds in (6) hold eventually. A ★ with `i+j=w` needs `ij|F a b`, hence `ij|2M a` since `i,j<w<b`. But `ij≥w−1>2Ma`. For `i+j≤B₀`, `p≡1 mod 4ij` is incompatible with `p≡−i−j mod 4ij` since `1+i+j<4ij`. This is not a separation from ★ with **all** sums `≤p^.06`.

**The small-nonresidue barrier persists.** Equation (6) is `tp=4ab(tF)−a−b`, the quotient-t Type II line. In either orientation and throughout the low-loss range, `(ab/p)=−1`. Indeed for every odd prime ℓ dividing ab, `(ℓ/p)=(−w/ℓ)=(ℓ/w)` by reciprocity since `p≡1, w≡3 mod 4`; for `2|ab` use `p≡−w mod 8`. As `(a,w)=1` and `b≡−a mod w`, multiplication gives `(ab/p)=(−a²/w)=−1`. Thus a prime nonresidue is `<tw≤p^.08` even on the released branch. This does not bypass the tied-divisor or small-nonresidue problem of HINGE §6.

## 4. An interface for small C and original orientation

Fix a Type II start (1) with `h=1`, coefficient `G=e`, `C=ed`, `p∤C n`, `1<C<p/4`. Here **no** bound on v is required. Then `n|y²+4pe`. To cover y in the original orientation requires `y|C`. Write `u=C/y` in that case, and suppose `n>16e u³`. Then the exact acceptance test is

    y|C,    16e|y.                                                   (7)

**Proof.** The split (2) requires `t|u` and `n|tY−4e a`, equivalently `n|t−64e a u²`. As `t≤u` the latter difference is strictly negative. Thus `a≥n/(64e u²)` and `l=C/a≤16e u²(1+1/n)`, so `l≤16e u²` by integrality. Multiplying the congruence by l gives `n|t l−16e u²`. Both terms are at most `16e u³<n`, so `a=t y/(16e u)` and `16e|y`. Conversely take `t=u, a=y/(16e)`; `at|C`, `n|pt+a` follow, and after reducing `a/t` the credit is a multiple of y. Here `k′=(p+4R′)/n<p` since `R′≤C²`, `C<p/4`, `C>1`. Sufficiency does not need `n>16eu³`. ∎

In HUB §5's notation take `C=bs`, `y=c`, `e|b` the product of primes above `L²⁰` selected from at most `100 log L` primes at most `exp(L^τ)`, `τ<1`, `L=log p`, `X=p^.05`. Then `e=p^{o(1)}`, `u=O(L^.37)` when integral. So (7) reduces to `c|bs, 16|c` since e is then coprime to u.

**What can be imposed after choosing the label?** On the actual good `(b,s,e)` choices in the proof of HUB §5, **before** choosing c, the `16|c` alone is available independently. Use COVER §§2–3 with the very same `ρ=.525, γ=.363, K=2` and exponent-one primes, now `D=16`, a unit at n. The full-circle conclusion is simultaneous, so no further exceptional set is needed. The required length `16 n L^−.363` fits inside `(X L^−θ,2X L^−θ)⊂(1,b)` for large p by `n≤8X L^σ`, `σ+θ≤.3622` in both rows of HUB. This gives another unrestricted minimum of the stated size (not necessarily the same level), preserving the launch and the drop to b, then the whole-debt drop from b to this c. The size comparison is asymptotic only. Test (7) requires `16|c` **and** `c|bs`, hence also `16|bs`. The change does **not** show that c still divides bs if a different c did; nor does it assert any repeated-state bound after changing c.

Already `c|bs` forces

    n=4bs−1 | 1+64pe u²,                                          (8)

by multiplying the root condition by `16u²`. Hence at **each** fixed p there are only `p^{o(1)}` candidate b, even before requiring the earlier H: count e,u, then n by the divisor bound, then `bs=(n+1)/4`. This is an upper bound on the same distinct-b population as HUB, not on all possible payment methods. The number can be too small to force by a deletion-tolerant count of `X L^−.13` arrivals. With `e=g` and `u≤L`, the profiled input in [TAIL](../z132/TAIL.md) §§1–2 even forbids (8) since n must have a prime in the medium set omitting the factors of that integer. The restriction `u≤L` matters if one only assumes `s≤L` in TAIL (1).

## 5. Original orientation with arbitrary e

Keep `h=1`, `C=ed`, `p∤C n`, `1<C<p/4`. Again require `y|C`, `u=C/y`, but impose only `n>1024 u⁵`, **not** an upper bound on e. Then an original-orientation payment retaining `pC` and covering y exists iff

    16e|y       or       [ d|4u² and 4|d y ].                         (9)

**Proof.** By (2) we need `at|C, t|u, n|tY−4e a`. Using `4C≡1 mod n` and `y=C/u` this last congruence is equivalent to `n|t d−16u² a`. Put `a/d=A/B` in lowest terms; `AB|C` since `a,d|C`. We have `n|t B−16u² A`.

* Equality `t B=16u² A` gives `a=t y/(16eu)`, hence `16e|y`, and §4 proved sufficiency.
* If `t B−16u² A≥n`, then `C/B<t`, `A≤C/B`. Multiply the congruence by `4C/B` to get `n|t−64u² A(C/B)`. The dividend is negative with magnitude `<64u⁴<n`, impossible.
* If `16u² A−t B≥n`, then `C/A<16u²`, `B≤C/A`. Multiply by `C/A` to get `n|t B(C/A)−4u²`. Both terms are `<n`, so necessarily `t d C/a=4u²`.

In the last case let `U=u/t`. Then `a=d y/(4U)` and `F=C/(at)=4U²/d`. Conversely any `U|u` with `4U|d y`, `d|4U²` gives the requested split by these formulas and `t=u/U`, since `tY=4e a`. Reduction of the ratio if needed only raises the credit. Such U exists iff the bracketed conditions in (9) hold: use the least U with `d|4U²`, whose prime exponents are `max(0,⌈(v_ℓ(d)−v_ℓ(4))/2⌉)`. These fit `4U|d y` by the displayed conditions, including at 2. ∎

At fixed p and `C,y=X^{1+o(1)}`, `X=p^.05`, (9)'s second branch leaves only `X^{o(1)}` candidate C: `d≤4u²`, `n|d+16pu²` by (8). Even with arbitrary e the **whole** test `y|C` leaves `≤X^{1/2+o(1)}` candidate C: fix u and the smaller of e,d, then use (8) or `n|d+16pu²`. This last count does not need (9).

## 6. Swapped orientation: there must be a large fresh divisor, with one exception

Use `h=1`, `C=ed`, `C,y=X^{1+o(1)}`, `y<C`, `X=p^.05`. These are scale bounds (e.g. any fixed log-power tolerances), uniform over the allowed choices. No prescribed incoming chain, profile or minimality is required. Keep `pC` but ask for coverage by the **other** paid credit. Here is a pointwise test on the supplied data. For each `C=Fat`, `(a,t)=1`, put

    g=(y,F),   z=y/g,    f=F/g,     D=fat=C/g.

Then the exact condition is `nz|pt+a`: this gives (2) with `z|b`, equivalent to `y|F b`. In particular `(z,D)=1` since `(z,f)=1` by reduction and `(b,at)=1` by (2). The root condition `n|y²+4pe` implies

    n | z²−64e a³ f² t,        n | d z²−16a³ f² t.                  (10)

Indeed `n|tY−4e a`; multiply by `(4D)²`, use `4Dg≡1 mod n` and divide by t. Multiplication by d gives the second. Conversely on the given start the first congruence alone implies `n|pt+a`, so the remaining condition is the divisibility of the actual quotient by z, not just another sign. `k′<p` follows as in §4.

**Subpower corrections**, `e=X^{o(1)}`, as for HUB §5. Uniformly at each p every such payment must have

    z≥X^{1/3−o(1)}.                                                (11)

Moreover among primes `P<p≤2P` at most `P^{.975+o(1)}` admit **any** such payment, even varying C, e and y. Hence this proposed join cannot work at each sufficiently large hard prime: by the prime number theorem in fixed progressions, those number `≫P/log P` per dyad.

**Proof.** The first dividend in (10) is nonzero: equality and `(z,D)=1` force `a=f=t=1`, `z²=64e`, contradicting `y<C`. Since `D=z C/y=z X^{o(1)}`, its absolute size is at most `X^{o(1)} z³`, proving (11).

Now count across the dyad, using `X=P^.05` in scale estimates. For `Z≤z<2Z`, the number of tuples `(C,e,a,t,y)` before imposing `nz|pt+a` is at most

    X^{o(1)} min(X,Z²).                                             (12)

For the first bound, given C, the divisors e,a,t cost `X^{o(1)}` and `tY≡4e a mod n` allows at most `2^{ω(n)}` roots modulo n since n is odd and all factors are units. Each has `X^{o(1)}` possible lifts in range. For the other bound, choose z and `D≤Z X^{o(1)}`, then its factorization `D=fat` and e. The first nonzero dividend in (10) gives only divisor-many choices for n, and `g=C/D` and y are fixed. Every candidate gives at most one class of p modulo nz since `(t,nz)=1`. As `nz≪X^{2+o(1)}`, the number of possible p is at most

    P X^{o(1)} min(1/Z,Z/X) ≤ P X^{−1/2+o(1)}.

Sum over logarithmically many dyads. The count used all integers in each class and gives no information about solubility by other means. ∎

**Growing e.** Even allowing arbitrary `e|C`, either

* `z≤4`, `d z²=16a³ f² t`, `Y=16e R′`, `k′=v−4R′` (the strict form), or
* `z≥X^{1/6−o(1)}`, and only `P^{.9875+o(1)}` primes in the dyad can admit this second alternative.

Indeed the first dividend remains nonzero. Vanishing of the second forces `z²|16` by `(z,D)=1`, and `dY=16C R′` since `R′=F a²`. Subtraction of `p+4R′` from `nv=p+dY` then gives the strict form. Otherwise use the dividend in (10) corresponding to the smaller of e,d (at most `X^{1/2+o(1)}`), giving the bound on z. In (12) one may still count e by divisors once C is fixed; the other bound becomes `X^{1/2+o(1)} Z²` by choosing the smaller of e,d before n and the indicated nonzero dividend. This gives `P X^{o(1)} min(1/Z,Z/√X)≤P X^{−1/4+o(1)}`. In the strict alternative there are just `X^{o(1)}` candidate C per p: `D=X^{o(1)}` so a,t are subpower, then `n|pt+a`.

**One fixed p, either orientation.** Even without coverage, only `X^{2/3+o(1)}` values of C in this range admit a payment retaining `pC`: choose the two smallest of F,a,t, whose product is at most `X^{2/3+o(1)}`, and use one of `n|pt+a`, `n|4pFt²+1`, `n|p+4F a²` to recover n at divisor cost. The two latter tests follow from `4Fat≡1 mod n`. Each `C=bs` leaves divisor-many HUB parameters b. Thus allowing the swapped orientation still selects a power-small subpopulation before testing coverage. Neither this bound nor the dyadic exception estimates exclude any particular prime.

## 7. A balanced input: a stronger obstruction even to `y|x′`

In (1) take `d=h=1, G=C=A, v=q` so that

    k=y²+q,    x=Aq,    n=4A−1,    p=nq−y².

Suppose `q=p^{o(1)}`, `y=p^{1/2+o(1)}`, `y²<n`, `1<A<p/4`. No conditions on the factorization of A. Keep `pA` in a payment. Then either

* `k′=q`, possible precisely if `2|y, y/2|A` (without coverage); or
* `k′>q`. If additionally `y|x′`, there are at most `p^{o(1)}` candidate y at each fixed p and at most **`P^{1/4+o(1)}` primes** `P<p≤2P` admitting any such case, varying q, y, A and both payment orientations.

Here as in §6 the `o(1)` size allowances are uniform. In SCALE §§1,3–5 take `y=b`, `L=log p`, `q≍L¹⁴`, `y≍√p/L⁶⁰`; `p+q≡4 mod 16`, so the first branch has `x′=(p+q)/4` odd and cannot have `y|x′`. Indeed the supplied `4|y`, odd A forbid that branch even without coverage. Thus the power exception bound applies to **all** payments retaining this slot and covering the debt, with no restriction on the old credit released. **Assessment:** Prescribing more divisors of A via congruences at subpower levels cannot give an every-prime payment retaining this slot with this coverage, on this shape.

**Proof.** Here `p∤An` for large p (`n<p`), and (2) gives `k′<p` as in §4. Write

    j=(t y²−a)/n,     b=tq−j,     r=k′−q=(a−j)/t,
    y²=4F a j+r,      a=tr+j,     A=Fat.                              (13)

Since `a≤A<n`, `j≥0`; zero would give `y²|A`, excluded by the unpaid hypothesis. Also `j<t` by size. Thus `r≥0`. At zero `y²=4F a²`, i.e. `F=l²`, `y=2la`, so `y/2|A`. Conversely for `y=2a`, `a|A` take `F=1`, `t=A/a`, `j=a`. Then `t y²−a=n a`, giving the split (reduce if needed) and `k′=q`.

Now `r>0`, `y|x′`. Put

    g=(y,F a),   H=(g,F),   β=g/H,   F=H f,   y=g z,   b=z w.

H here is **not** SCALE's opening parameter. Since `x′=F a b`, we have `z|b`. Also `g|A,y` gives `g|p+q`. As `y|p+k′`, `g|r`, and `β|a` implies `β|j` by (13). Hence the stronger `gβ|r` follows from `r=y²−4F a j`. Write

    r=gβρ,   j=βJ,     f ρ w² < A q² / y² = p^{o(1)}.                  (14)

The bound follows from `A>F t² r`, `t>z w/q` and `F r= g² fρ`. In SCALE it is `O(L^134)`. At fixed p choose q, then `g|p+q`, `β|g` and ρ. This determines r and leaves only divisor-many choices for `y|p+q+r`, proving the fixed-prime count.

For the dyad, combine `z w=tq−βJ` with (13) to obtain the independent equation

    H [(tq−βJ)²−4fβρ w² tJ] = w²(4 f J²+ρ).                        (15)

Indeed `H z²=4 f J (tHβρ+J)+ρ` by dividing (13) by `gβ`. All variables are polynomially bounded in P. Since `βJ=j<t` and `A>g² fρ t²`, we have `Hβ² J≤√A≤√P` for large P in this dyad. Fix `q,f,ρ,w` at subpower cost.

* When `J≤H`, choose `β,J` with `βJ≤P^{1/4}`. Then H divides the nonzero right hand side of (15), leaving at most two t from the quadratic.
* When `H<J`, choose `β,H` with `βH≤P^{1/4}`. With `U=Hq²`, `V=Hβ(q+2 fρ w²)` and `Δ=V²−U(Hβ²−4 f w²)>0`, (15) becomes

      (U t−V J)²−Δ J²=U w²ρ.

  If Δ is a square use factor pairs. Otherwise each solution gives a principal ideal in the real quadratic field of norm `U w²ρ`, hence at most `τ(U w²ρ)²=P^{o(1)}` ideals in all. Both embeddings of the generator are nonzero and of size between reciprocal polynomial and polynomial, since their product is a nonzero integer. For one ideal the generators differ by units, so at most `O(log P)` choices occur: a positive unit above one is at least the golden ratio by its integral trace and norm `±1`; allow both signs. The element recovers J and t.

In each case there are `P^{1/4+o(1)}` possibilities at most. Then (13)–(15) recover A, y, p. ∎

**Assessment:** Even an independent supply of balanced factors of A, or small-prime divisibility of y, therefore cannot close the second-slot route on this particular family. This does not address the different exit in SCALE §5, a new level changing all denominators, or an active shift outside these size and parity hypotheses.

## 8. The actual SCALE bank forbids the overlap pointwise

Use the §7 shape with `p≡1 (8)`, `p+q≡4 mod 16`, `4|y`, `q≍L¹⁴`, `y≍√p/L⁶⁰`, `L=log p`. Thus A is odd. Suppose y is divisible by a bank of odd primes ℓ prime to `p q A` satisfying both conditions:

1. at least one `χ(ℓ)=(ℓ/p)=−1`;
2. for every odd nonsquare `1<s≤exp(.01⌊(log L)³⌋)` coprime to the bank, the Jacobi symbols `(ℓ/s)` do **not** equal `χ(ℓ)` at all bank primes simultaneously.

These are among the actual conditions of SCALE §3: its `P|y`, `P` prime to `qN` with `N=(p+q)/4` imply `P` prime to A since `4qA=p+q+y²`. We require no analytic input for the following implication.

**Theorem.** For all sufficiently large p under these conditions there is **no** payment retaining `pA` with `y|x′`, in either orientation, regardless of how much credit is released.

**Proof.** Assume one and use (13)–(14), with `r>0` as above. Then `r≡−p−q≡−4 mod 16` since `4y|p+k′`. The integers `F,a,t,H,β,f` are odd. Since `r=Hβ²ρ`, we have `ρ/4≡−H mod 4`. Also `F a j≡1 mod 4` by `16|y²` and (13); since `j≡a mod 4` we get `F≡1 mod 4`. Consequently

    s=q f ρ/4 ≡ H f = F ≡ 1 mod 4,     1≤s≪L^148,

by `q≡3 mod 4` and (14). Thus s fits the bank bound eventually.

At every bank prime ℓ, `ℓ|x′=Fab` and `ℓ∤Fa`, so `ℓ|b`. Hence `a/t≡k′≡−p`, `A=Fat≡−Fpt²`, while `4qA≡p+q≡−r` modulo ℓ. Cancelling H gives

    β²ρ ≡ 4f p q t² mod ℓ.

Every factor on the right is a unit. Therefore s is prime to the bank, `s≡p(f q t/β)² mod ℓ`, and by reciprocity `(ℓ/s)=(s/ℓ)=(p/ℓ)=χ(ℓ)`. For a nonsquare s this contradicts condition 2. At a square, including 1, use condition 1. ∎

Thus the very local data for forcing the next **unpaid** drop obstruct this particular shortcut. The size of A's two prescribed factors and any further CM congruences are immaterial as long as these conditions persist.

## 9. Even partial coverage costs

On the shape in §7 with `k′>q`, allow an uncovered factor `λ=y/(y,x′)`. For any fixed `0≤κ<1/4`, retaining `pA` with `λ≤p^κ` occurs at most at `P^{1/4+3κ+o(1)}` primes in the dyad. Thus in §8's size and parity regime, even **without the bank**, at almost all primes one cannot share `≥p^{1/4+ε}` of y as a divisor of x′, for any fixed ε>0. At any one p there are at most `p^{3κ+o(1)}` candidate y.

In fact keep (13)–(15) with `w=b/z` **rational**. Since `g=(y,Fa)` gives `(z,Fa/g)=1`, the reduced denominator is exactly λ. Also `g|r` still holds by (13) directly. Write `w=W/λ`; the bound in (14) becomes `fρW²<λ² A q²/y²`. Thus there are `P^{3κ+o(1)}` choices of `λ,f,ρ,W` in all (sum the divisor bound for the product through `P^{2κ+o(1)}` for each λ). The fixed-p argument uses `y|λ(p+q+r)`. In (15), after clearing `λ²`, H still divides `W²(4 f J²+ρ)` and the quadratic discriminant computation is the same with `U=H λ² q²`, `V=H β(λ² q+2 fρ W²)`, `Δ=V²−U(H λ² β²−4 f W²)>0` and norm `U W²ρ`. The rest of the count is unchanged.

**Quantitative bank version.** Put `m₀=⌊(log L)³⌋`. On §8's inputs, if every bank prime divides x′ then necessarily `λ>exp(.004 m₀)` for large p. Indeed keep the same s as in §8. One no longer has `4|x′`, but `4|r` since `k′,q≡3 mod 4`. Hence `j≡a mod 4` and `r/4≡−F a j≡−F mod 4` by (13). This yields `ρ/4≡−f mod 4`, `s≡1 mod 4` and `s≪L^148 λ²` by the rational version of (14). For smaller λ, s is still inside the tested range and the last paragraph of the proof of §8 applies.

There is an optional modification of the bank (conditional on Dirichlet GRH; still only a subpower bound) with the stronger implication `λ>exp(.29 m₀)` **without** asking that it divide x′. This is a statement about a bank one can choose, not every bank in SCALE. Choose as in SCALE §3, but require that for **every** `1≤s≤exp(.60 m₀)`, `s≡1 mod 4`, at least `.005m₀` bank primes have `(s/ℓ)≠χ(ℓ)`. The preceding proof on each bank prime dividing x′ excludes a mismatch there. If `λ≤exp(.29 m₀)`, s is in range and every mismatching prime divides λ, forcing `λ≥(L²⁰)^(.005 m₀)>exp(.29 m₀)` eventually.

For this optional choice use SCALE's `N=(p+q)/4` and its `m₀` independent draws of split primes in `(L²⁰,2L²⁰]`. Under the same Dirichlet GRH input the match probability at each draw is at most `.51`, uniformly: both the character `χ(·)(s/·)` on odd primes and its twist by `−N` retain the conductor prime p (`p∤sN`), hence are nonprincipal; use the prime estimate in SCALE §3, with log conductors `O(L)`. The zeros of the character cannot count as matches. Thus for a fixed s the failure probability is at most

    ∑_{i≤.005 m₀} binom(m₀,i) .51^{m₀−i} ≤ exp(−.63 m₀)

for large `m₀`, by `binom(m,i)≤(em/i)^i` for positive i. The union cost is `o(1)`. It can be added to the `o(1)` costs in SCALE §3, including collisions, without changing its bank size or prime ranges. No proof of the CM supply is assumed here.
