# THREE — the two diagonals behind a forbidden half approach

## §0

Result: The exceptional case of BRIDGE §4 is exactly a five-run partner with a single inverse A and an explicit size test. Its inner diagonals have opposite signs. One direct switch to Type II pays all of BRIDGE's sharpness examples. On each g slit the displayed reversal corridors nest. Arbitrarily near that sharp threshold a pair can share **none of its six turns** with any winding-one pair, SWITCH private I gap, or different half pair with `min(Y_u,Y_w)/v>1+(log p)^(−10)`. This does not exclude other changes, e.g. through non-half or sub-threshold candidates, higher-winding returns, loans or non-private I. **R2:** on a Fricke-symmetric odd path, strict one-tape coverage by half-cost donors pays `II₁`; at exact touch a gap consisting of **any single run** still pays for winding below nine. In particular at winding three, any one single-run loan (§12) gives Type II.

Label: PROVED rel. [BRIDGE](../z121/BRIDGE.md) §§3–4 (including its splice inputs), [EISEN](../z114/EISEN.md) §§5–6 and quadratic reciprocity; §3 also EISEN §§8,10, [MINWIND](../z115/MINWIND.md) §5 and [SWITCH](../z121/SWITCH.md) §§1,4; §§4–7 also SWITCH §§2,5–6 (retention tests; counting argument adapted here), Dirichlet, Siegel–Walfisz, Weil–Estermann and the divisor bound. §§8–12 (R2) additionally use [FLOW](../z120/FLOW.md) §14.3's Fricke geometry, [WINDSEMI](../z116/WINDSEMI.md) §§5,18 and Dirichlet. [LOAN](LOAN.md) §§1–3 at `0cc1444e7` inspired the loan argument, not an additional theorem input. Within the stated graph and Fricke setup the loan argument here is self-contained modulo the EISEN/WINDSEMI sign formula.

Scope: At a supplied candidate; the isolation primes have ★. No existence of a pair at every prescribed prime, or supply of R2's projected matches; no claim of ES or eventual ES.

Review: §§1–3 cross-model Opus 5.5 [REVIEW_THREE_OPUS](../../data/z122/xreview/REVIEW_THREE_OPUS.md) at `47a1831c3`, reviewing `3c0957305` and `aa274a9fc`: ACCEPT-WITH-FIXES, F1–7 applied. Checked arithmetic line by line with finite replay; geometry of (7) read only, upstream results taken as stated. §§4–7 cross-model Opus [REVIEW_THREE_OPUSB](../../data/z122/xreview/REVIEW_THREE_OPUSB.md) at `933ac5253`, reviewing `26b2ebbca`: ACCEPT-WITH-FIXES, items 1–8 applied. Line-by-line review and finite identity replay on six plants; no verification of §4.1's analytic inputs, asymptotic replay or re-audit of §§1–3. §§8–12 and their §0 statements: cross-model Opus 5.5 [REVIEW_THREE_OPUSC](../../data/z122/xreview/REVIEW_THREE_OPUSC.md) at `3c6325bfc`, reviewing `0eb22ecf0` (§§8–10), `db9fdcdde` (§11) and final pin `087c1e036` (§12): ACCEPT-WITH-FIXES, items 1–7 applied. Line-by-line review and symbolic, random-word and small-case replays; no exhaustive graph search, upstream re-audit or review of §§1–7 (including the `3e7133d54` edits).

Triage: BARRIER-SCOPED (§§4–7 turn isolation; §§1–3,8–12 candidate/loan-level results NULL)

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|The inner diagonals have opposite Jacobi signs, impossible on units at a square; §3's ν=1 walks need the negative character by EISEN (5). R2 uses a negative fixed form; no assertion on scaled solutions.|
|F2 numerator eight|The switch needs no even ET multiplier and does not ensure one. The `II₁` multiplier in §§8–11 is odd; §12 asserts no even multiplier. No implication at 241; 131 outside the prime class.|
|F3 composite zeros|Prime-level slit geometry and strong connectivity; no guarantee of a pair or switch at 4545.|
|F4 restricted|The two B lengths may both change; §3 uses no ★. No claim of ★ or of the López line. The sufficient half-cost coverage tests in §§8–11 pay `II₁`, so cannot hold at 3361 or other `II₁` zeros. §12 gives Type II or a cheaper symmetric odd return through the same fixed cell, with no ★ or `II₁` guarantee.|

## 1. The exceptional partner

Use a prime `p≡1 (4)` and positive integers `u,w≤(p−1)/2`, `v<p` with

    pt=4uvw−u−w,          q=4vw−1,       Q=4vu−1.

Set `S=⌈p/(4u)⌉, E=4uS−p, J=⌈2u/E⌉, c=JE−2u, Y_u=(2SJ−1)/c`. Use `Z,W,J′,c′,Y_w` at w. These are BRIDGE's strict ceilings: `(E,2u)=1` and `E≡3 mod 4`; likewise at w. For both `Y_u,Y_w>v`, BRIDGE §4 forces a payment at winding one except possibly when a side, say u, fails its (6), `Y_u<2v−1/(2w)`. Such a failure really excludes every positive partner.

**Normal form.** The exceptional case, oriented with the failure at u, is exactly the following data with `n,h,d` positive integers:

    E=W+4d,       u=nE+d,         w=hW−d,
    hZ−nS=vd,     vW=(4n+1)S+Z−1,       S−Z>2vd.                     (1)

Here

    J=2n+1,  J′=2h,   c=W+2d,  c′=2d,     t=4nh+n+h,
    q=4St−(4h+1),                     Q=4Zt−(4n+1).                 (2)

In particular `h>n`. In [SPLICE](../z120/SPLICE.md) §1's normalized letters the exact signed partner of `P=A^u B^v A^w` is

    H P H⁻¹ = A^S B^n A^(−1) B^h A^Z,       H=[[0,1],[p,0]].         (3)

**Proof.** From BRIDGE §4's proof, `c=W+c′`, `E=2c−W`, `J` odd at least three, `J′` even and `G=2vc−(2SJ−1)=2Z(J′+1)−1`. This gives the first line of (1) with `d=c′/2,n=(J−1)/2,h=J′/2`, and

    v(W+2d)=(2n+1)S+(2h+1)Z−1.

Also `Su−Zw=d`, so `(hZ−nS)W=((4n+1)S+Z−1)d`. Together these give the equalities of (1) by substitution. Now `c(Y_u−v)=S−Z−2vd`. Conversely define `p=4uS−E`; this equals `4wZ−W` since `4W(nS−hZ)+4dvW=0`. Still impose primality, `p≡1 (4)` and the size hypotheses on u,v,w above. Then (1) gives `W>2(4n+1)d`, hence the stated ceiling values and `Y_u>v`. At w, `4hZ−1>2vd` gives `Y_w>v`. The identities `vu+n=(4nh+n+h)Z`, `vw+h=(4nh+n+h)S` follow by multiplication. Substituting in `pt=4uvw−u−w` and using `(4h+1)u+w=(4nh+n+h)E` proves (2). Since `vw=tS−h` with `0<h<t`, this is not winding one by EISEN (7), and `J` odd fixes the failing side by BRIDGE. Finally direct multiplication in (3) gives the same top row `(−Q,−2t)` and bottom right `−q` on both sides; the determinant fixes the last entry.

## 2. A sign change and a genuine switch

Write `q₀=4nS−1, q₁=4hZ−1`. Then

    q₀ u=pn−d,        q₁ w=ph+d,        q₁−q₀=4vd.                  (4)

These follow immediately from (1). Both diagonals are smaller than p since `w=hW−d` and `W>2(4n+1)d`. Each is coprime to d, by (4) and coprimality with its own n or h. For `χ=(·/p)`,

    χ(q₀)=(d|q₀),         χ(q₁)=−(d|q₁)=−χ(q₀),       χ(Q)=−1.       (5)

Here `(·|·)` is Jacobi. Indeed `(a|4ab−1)=1` by reciprocity and the supplement at two; apply this to n and h in (4). Since `q₁≡q₀ mod 4d` the two symbols of d agree. For the last sign use `pt≡−u mod Q` and `Q≡−L mod 4t`, `L=4n+1`. For positive t, the Kronecker character `(t|·)` is even of modulus dividing `4t` (including the supplement at two for even t). Thus `(t|Q)=(t|L)=1` since `4t≡−1 mod L`, `L≡1 mod 4`. In particular the external negative sign does **not** screen out any of the exceptions.

**Switch.** Put `g=(d,h)`. If

    d | g² Z,                                                        (6)

then a positive Type II pair at the same p exists. Indeed set `a=d/g, b=h/g, f=w/g`, all integral by (1). Then `q₁=4abD−1`, `D=g²Z/d`, and `q₁f=pb+a`. Therefore `p=4Daf−(a+f)/b` and the denominators are `Daf,pbDa,pbDf`. The new tapes may be taken to be `(f,Db,a)` and `(Da,b,Df)` by direct substitution in EISEN (7). For `d=1` this keeps w as the first A run of `(w,hZ,1)` and always works. This **different candidate**, with B length `hZ>v`, pays the prime, not the failed BRIDGE candidate. In BRIDGE §4's entire sharpness progression `c′=2`, so this supplies the missing switch **away from** its unpaid candidates. This is not a class-from-sign inference: (6) is the cost of fitting the reduced opposite pair `a,pb` on the single static budget `(q₁+1)/4=hZ`. For example at `p=1217, (u,v,w)=(45,1,313)`, one has `(S,Z,E,W)=(7,1,43,35)`, `(n,h,d)=(1,9,2)`; (1) holds but (6) would require `2|1` (also replayed in the Opus review).

## 3. Same-slit rigidity and nested loans

Use (1) **without** its last inequality; still require the ceilings in (2), and `Y_u≥v/2` (used only via `Y_u≥1/2` below; v/2 displays the approach scale). This includes the signed exceptions of [ORDER](ORDER.md) §2 at `fbdd37fa8` (their reduction not needed here). In particular `2d<W` by `c′<W`. Use the original g chart of SWITCH and its convention for the relative matrix: `D=diag(p,1)` and `M=Y⁻¹ D X` at tiles X,Y, with equality downstairs detected by the relative matrix. This usage of D is separate from §2. In this chart (3) reads

    f: A^u B^v A^w,           g: B^(−S) A^(−n) B A^(−h) B^(−Z).

Only the single B in g is backwards. A **loan** is the forward edge whose reversal is used there. We take all its positions with X in the middle f street, and allow also the reflected reverse walks of SWITCH. This is a geometric test on the whole projected g slit, not an equality of two selected interleavings.

**Theorem.** For these walks a projected g slit supporting any loan determines `(E,W,d)` uniquely, and cannot support both orientations (original and reflected reverse). Its sets of available segments for individual walks are nested. Thus even if many targets use one slit there is always a single common segment. In particular two such targets cannot by their sets of eligible segments alone demand **disjoint** loans on the same slit; the walk with smallest q₀ contains their full union and that with largest q₀ realizes their intersection. This says nothing against a minimum path visiting that slit more than once or using different slits. The disjointness in SWITCH §4 concerns actual occurrences, not equality of projected labels.

**Positions.** In the y coordinate of BRIDGE §1 (B slits at `2i−1`), the normalized g coordinate after removing `A^S B^n` is

    x=(2d y+q₀)/(2S−Ey),

by applying the inverse word to `(2u−1/y)/p`. The inverse A side has endpoints `x=0,−1`, hence `y=−q₀/(2d),Y_u`. In this f street the open slit meets exactly the following tiles:

    X=A^u B^i,       0≤i≤v,       2i−1<Y_u.                           (7)

Indeed at i=0 it crosses the imaginary axis. For positive i it enters the strip of this tile precisely by crossing the vertical at `2i−1` above the real line. That vertical is a side of the open tile's closure along its entire length, so such a crossing suffices. The tile lies in the strip. Every such position works: cross the g slit there, and join to the O lifts by generic geodesic segments, whose two tree itineraries are the prescribed prefix and suffix. Only this slit is backwards. The winding is one by EISEN (5): `(Φ+2e)/3` is 3 on f and −1 on g, since the two negative A powers contribute −1 each and their product correction with the intervening B is +1 (all three lower-left signs negative). The backwards step does not touch O since `X₂₁=2u` is nonzero mod p. Thus the walks qualify in SWITCH §4: two distinct occurrences financing such loans on one minimum odd O return would force winding one in the positive cone.

In original g coordinates, at the two ends of the backwards traversal the matrices are respectively

    M=[−E,−2l; 2d,−k],        N=[−W,−2(l+k); 2d,−k],
    k=q₀+4id,                 l=S−iE.                               (8)

Indeed `Y=B^(−S) A^(−n)` before this step and `N=B⁻¹M`. For fixed `(E,d)`, `p=Ek+4dl` makes (8) depend only on k, and k has one class mod `4d` since `(E,d)=1`. Also `q₀+2d Y_u=p/(E−2d)` and `Y_u<2v` by (1). Thus (7) gives **all** k in that class from q₀ up to the common strict upper bound `p/(E−2d)+2d`. This proves nesting at fixed `(E,d)`; reflecting all the walks preserves it.

**Why the whole slit suffices.** At any two loans on the same projected g slit use `i=0` on each walk, not necessarily the actual loan segments under comparison. Then `H₀=M₁⁻¹M₂` is integral. Indeed the g tiles on the specified side of the slit agree downstairs, so `Y₁Y₂⁻¹` is in the g deck group projectively (trivial oriented edge stabilizer). Hence `D⁻¹Y₁Y₂⁻¹ D` is integral, and the f tiles on the right and left of this expression are unimodular. No agreement of the f positions has been presumed.

First take two original walks; order them by `E₂≥E₁`, and abbreviate `k_j=q₀` for walk j **at `i=0`**. By (8)

    (H₀)₂₂=(4d₁ S₂+E₁ k₂)/p ∈ (0,(E₁+4d₁/3)/E₂).

Indeed `k₂ E₂<p`, `4S₂≤(4/3)k₂` and `d₁<E₁/4` make this less than `4/3`. Thus this diagonal is 1 and `E₂/E₁<4/3`. The other diagonal is similarly in `(0,(E₂+4d₂/3)/E₁)⊂(0,2)` and equals 1. Hence an off-diagonal vanishes. The lower-left entry zero gives `E₁d₂=E₂d₁`, so the coprime pairs agree. The upper-right entry zero gives `S₁/k₁=S₂/k₂`; since `(S_j,k_j)=1`, both parameters agree. Then `p=k_jE_j+4d_jS_j` fixes d modulo k. In fact `d<k` since `(2SJ−1)≥c/2>2d` and `2SJ−1=k+2S≤5k/3`. Again both pairs agree.

Finally let walk 2 be reflected. Its first matrix at this position is projectively the reflection of N, namely `[−W₂,2(S₂+k₂);−2d₂,−k₂]`. The diagonal numerators of `p H₀` are

    k₁ W₂−4S₁ d₂,       W₁ k₂−4d₁ S₂.

Both are positive since `W_j>2d_j`, `k_j≥3S_j`. If `E₁≥W₂` the first is below p; otherwise the second is below p. This contradicts integrality. ∎

## 4. An isolated exceptional pair, even allowing other exceptional pairs

Call a candidate with `Y_u,Y_w>v` a half pair. By §§1–2 both tapes have three runs at a paid pair, and at an unpaid pair there are three on one and five on the other, signed as in (3). Use a **turn label** up to sign and taking `x↦1/(4x) mod p`, as in SWITCH §§1,5. Equivalently a nonzero label gives the two possible positive magnitudes of its centered coordinates. On either normalized tape read the first coordinate as the first A exponent; B powers subtract their exponent from the second coordinate, A powers add theirs to the first, in the field. Thus for a three-run tape the labels are its two exterior exponents, the last up to sign by reversal. At an exceptional pair the complete list, without taking equivalences yet, is

    u, w, S, Z, E/(4d), W/(4d).                                      (9)

Indeed after `A^S B^n` the first coordinate is `−S/q₀≡uS/d≡E/(4d)` by (4), and subtracting one gives the other inner label. The normalized g tape uses the same labeling by color exchange. Only field labels are needed, not privacy of intervening gaps on a signed tape.

**Isolation theorem.** At arbitrarily large primes `p≡1 (840)` with ★, there is an exceptional pair with `d=2`, `v→∞`, `min(Y_u,Y_w)/v→6/5`, such that:

* No different half pair with `min(Y_u,Y_w)/v>1+(log p)^(−10)` shares **even one** turn label with it (either tape, any roles; reversing the same pair does not count). No winding-one pair at p keeps any of the six labels, **without** a threshold. The other end and both B lengths are completely free.
* No label gives even a private I gap of SWITCH §2 with the companion allowed unbounded. This is not a test of every way of paying I.

Here reversing a pair means reversing both tapes, including the signed tape. The ratio statement gives actual approaches of length `⌈λv+β⌉` for each `λ<3/5` positive and fixed β by BRIDGE (7). Thus the switch at `d=1` cannot extend to `d=2` by any sequence of label-sharing changes through half pairs above this weaker threshold or winding-one pairs: the first move already fails. No other detours are tested. We use a large modulus chosen **before** p to prove a method obstruction, never to supply a pair at a prescribed prime.

### 4.1. Planting

Take an arbitrarily large prime W with

    W≡3 mod 8, W≡4 mod 9, W≡1 mod 5 and mod 7, W≡2 mod 11.

Use Dirichlet. Put

    u=W+10,      E=W+8=u−2,       e=(3u−1)/2,
    R=W^(1/10),       X=exp(W^(1/100)).

Choose an integer `W/2<Z<3W/4`, coprime to `840·11·u·E·e·(eW−1)·(u−1)`, with `(Z−1,u)=1` and `(4Z)⁻¹ mod W` in `(0,W/2)`. We also exclude `116Z≡1 mod W`, and require

    if 1≤m≤R, a|Z and ma≡±2 mod W, then ma=2.                         (10)

Except at `ma=2`, each m and sign fixes `a<W` of size `≫W/R`, hence `O(R)` multiples. These exclusions cost `O(R²)` choices. We shall also discard `O(W^{9/10})` possible Z's in §§5,7 **before** choosing p. Enough Z remain by the rectangular modular inverse estimate (complete Kloosterman sums bounded by Weil–Estermann and interval completion). To spell out the inputs: with modulus N, a unit multiplier and two intervals in `[1,N]`, the number of inverse pairs with product that multiplier is `φ(N)` times the two relative lengths plus `O(N^{1/2+o(1)})`. This follows by completion with Fourier weights `O(1/(1+|k|))` at centered frequencies and bound `τ(N)√(N gcd(k,l,N))`, summing over divisors of N for the gcd factor, also on the two nonconstant axes. For the coprimality tests use inclusion-exclusion on Z. Each progression has step prime to W, so in completion its interval weights are just permuted in magnitude by a unit. The integers being sieved against have polynomial size in W, so there are `W^o(1)` classes in inclusion-exclusion. The main term is `W^{1−o(1)}` since at most two classes per prime are excluded, only one at two.

Now impose on primes `X<p≤2X`

    p≡1 mod 840,   p≡−1 mod 11,
    p≡−E mod 4u,   p≡−W mod 4Z,   p≡−8Z mod W.                       (11)

Define

    S=(p+E)/(4u),    w=(p+W)/(4Z),    v=(5S+Z−1)/W,    h=(w+2)/W.

All are integral: `5S≡1−Z mod W` and `w≡−2 mod W`. In addition require the least positive representative of S mod E to lie in `(E/4,E/2)` with `(4S)⁻¹ mod E` in `(0,E/2)`. The reduced classes in (11) agree by the choices above, and the extra prescription on S is compatible precisely at `S≡2 mod 3` among unit classes (`3∥E`, and E has no other common prime with the combined modulus). This leaves `≫φ(E)` choices by the same rectangular estimate, restricting S to that progression: completion works identically on the progression by parameterizing it with step 3. More explicitly its normalized Fourier weights are `O(1/(1+|3k|_E))`, where `|·|_E` means centered absolute value, and the exceptional frequencies `0,±E/3` when the other frequency is zero give the count of units in the chosen progression. Equivalently first count units in the S interval and progression by inclusion-exclusion and use the Kloosterman estimate only for **nonzero** inverse frequency, when the gcd factor can be bounded using that frequency alone. Siegel–Walfisz on the resulting classes gives `≫X/(W³ log X)` primes, ineffectively: all moduli are fixed powers of log X or smaller. The condition mod 11 pays ★ by `p=11·((p+1)/11)−1` with exterior letters `1,(p+1)/11`, multiplier 3.

Here `S,w` are odd. Substitution gives (1) with `n=1,d=2`, including `hZ=S+2v`; `S−Z>4v` for W large. All four exponents are in the required ranges, `v∼5S/W`, the ceilings and (2) hold directly (`J=3, J′=2h`). Thus `Y_u/v=(6S−1)/((W+4)v)→6/5`, `Y_w/v=(4hZ−1)/(4v)→∞`. The two signs are `χ(q₀)=−1, χ(q₁)=1` by (5), since `S,hZ` are odd. In (6) **just a factor of two** is missing. In the rest of the proof we discard `o(X/(W³ log X))` integers from (11).

## 5. Excluding Type II at any of the labels

For an initial exponent H at winding one, EISEN (7) gives

    p=4H m b−G,        G=(H/k+b)/D,         k|H,   m,b,k,D positive.   (12)

Every exterior magnitude at a paid pair can be put in this position. In particular `Hmb≤(p+1)/3` since `H/k+b≤Hb+1`. The two **small** possible magnitudes from (9) are u and Z. The others have the following form, with α positive, δ a sign, and `(A,B)=1`:

    H=(αp+δ A)/B,         α,A,B ≪ W.

Use the following list; inverses mean the centered `1/(4x)` and the listed H's are absolute values. All entries follow from (11). Set `M=(4S)⁻¹ mod E`, `L=(4Z)⁻¹ mod W`, both positive below half the modulus.

| x | H from x | H from its inverse |
|---|---|---|
| u | u | `(ep+1)/(4u)` |
| w | `(p+W)/(4Z)` | `((3W−1)p/8−Z)/W` |
| S | `(p+E)/(4u)` | `(Mp−u)/E` |
| Z | Z | `((4ZL−1)p/W−1)/(4Z)` |
| E/8 | `(3p−E)/8` | `(Mp−2)/E` |
| W/8 | `(3p−W)/8` | `(Lp+2)/W` |

For instance `e E≡1 mod 4u` since `u≡5 mod 8`; `M p≡2 mod E` and `L p≡−2 mod W`. In the Z row `(4ZL−1)/W` is positive below `2Z`. The centered sign pairs are `(+,+)` for u, `(+,-)` for w, S, Z, `(-,-)` for E/8 and `(-,+)` for W/8. Every winding-one exterior exponent is at most `(p+1)/3` by (12), and every half-pair exterior exponent is below `p/2` by the initial bounds and ceilings. Thus we can test the actual magnitudes.

**Large magnitudes.** As in SWITCH §6.2 let `Δ=4mbα−B`; `mb≪W` and `Δ≥0` by (12). At zero one needs `G=δ A/α`, so `δ=1, α=1` by coprimality, leaving just S and w. If positive, `G≫p/W` and `k,D` are polynomially bounded in W. Hence

    (4mbkD−1)(αp+δ A)=B(kDp+kb)

holds in both coefficients separately. This forces `α=kDΔ`, `δ A=kbΔ`, hence `Δ=δ=1`, `B≡3 mod 4`, `α|(B+1)/4`. Only `(Lp+2)/W` could work. But with `t₀=(W+1)/(4L)` integral we would have `Z≡t₀ mod W`, impossible by size.

At `Δ=0`, S would require a divisor of `uS` congruent to `−u mod E`: indeed `S/k≡−b mod E`, `b|u`, so multiply by `u/b`. Similarly w requires a divisor of `Zw` congruent to `−w mod W` (use `w/k≡−b mod W`, `k|w`, `b|Z`, multiply by k). The latter is `2 mod W`. For S we can use **either** `−u` or `−S` as opposite by complementation.

We exclude the following slightly larger lists; all variables in a product splitting are positive:

1. `aT≡−u mod E` or `aT≡u mod E` with `a|u, T|S`, except `aT=u` and `aT=2` on the plus side.
2. A divisor of `Zw` congruent to `2 mod W`, or one congruent to `Z mod W` other than Z.

For list 1, `T≡±u/a mod E` and necessarily `T≫W` by `u=E+2` (for proper a with `u/a` small, the plus case `T=u/a` is excluded). In `S=T R₁`, S lies in one **unit** class mod `WZ` by (11), and `(E,WZ)=1`. Dyadically, on a box of sides `T₀,R₀` the count is `O(T₀ R₀/W³)`: use the joint class on T when it is larger, otherwise use `T₀/E` choices for T and the `WZ` class on the larger factor. In all such counts the larger factor dominates every fixed power of W by the size of the product. Since `T₀R₀≪X/W`, even after summing `W^o(1)` divisor choices and `O(log² X)` boxes the cost is negligible.

For list 2, `w=T R₁` is in a unit class mod `uW` (`Zw≡−2 mod u`). For the first congruence take the complementary divisor, which is `−Z mod W` since `w≡−2`. Both cases thus read `aT≡±Z mod W`, `a|Z`, excluding `aT=Z`. Then `T≡±Z/a mod W`, `T≫W` since `Z<3W/4`, and `(Z/a)R₁≡∓2 mod W`. By (10), `R₁>R` since it and Z are odd. Each factor is now in one class mod W, so the smaller costs a saving at least `≫R` in its dyadic range; the larger is in one class mod `uW`. This costs `O(X log² X·W^o(1)/(W³R))` in total.

**Small magnitudes.** For `x=u,Z` in (12), let `P=E,W` respectively. Set `a=x/k`. Write

    G=P+4xj,   b=D G−a>0,     p=4x m (D G−a)−G,       j≥0.            (13)

Since `b≫DG` (at `x=u,j=0,D=1`, `a=u` is impossible), we have `mD(j+1)≪X/W²`. Let N be the product of W and the **other** small magnitude. Then `N≍W²` and (11) fixes `p≡T mod N` in a unit class. Work on dyadic boxes of `m,D,j+1`. Count by the largest variable; the coefficient in (13) is fixed by the other two. Let g be its gcd with N; count for each fixed `g|N` (`W^o(1)` choices). Boxes with largest side below N (in particular below `N/g`) have only polynomially many tuples in W, negligible. Otherwise the largest variable costs a factor `O(g/N)` of its range. Each of the two remaining variables lies separately in **one class mod g**, up to a divisor choice:

* m largest: `G≡−T, DG≡a mod g`;
* `j+1` largest: `4xmD≡1, 4xma≡−T mod g`;
* D largest: `mG≡0, 4xma+G≡−T mod g`. Since T is a unit we can split `g=g₁g₂` with `(g₁,g₂)=1`, `g₁|m, g₂|G`; again both variables are fixed mod g.

We show that after the extra exclusions on Z the product of those two remaining variables (using `j+1`, not j) is always at least `g/W^.8`. Then the two class filters together cost a factor `O(min(1,W^.8/g))` of the box, since `min(A,g)min(B,g)≥min(AB,g)` for `A,B≥1`. This gives the required count `O(X W^{−3.2+o(1)} log³ X)` including the divisor choices.

**Exclusions for short products.** Below g and its factors are divisors of N. A short product requires `g>W^.8`. For `x=u` the factor other than W in N is Z itself; when a large divisor `l>W^.8` of Z divides a specified nonzero integer of polynomial size in W, this leaves `O(W^{.2+o(1)})` choices of Z. For `x=Z` the other factor is u; a single linear class of Z modulo such a large `l|u` costs the same upper bound even summing over l. We apply those observations **before** Z is selected; there is no assumption of uniformity in a prescribed prime.

1. `j+1` largest, `mD<g/W^.8`. Write `4xmD=1+i g`, `1≤i≪W^.2`. If `x=Z`, then `g|uW` and `Z|1+i g`, leaving `W^{.2+o(1)}` choices by the divisor bound. If `x=u` and `W∤g`, then `g|Z`, and `mD≪W^.2` with `g|4u mD−1`, handled above. If `x=u` and `W|g`, then `40mD≡1 mod W`, hence `mD≫W` and `l=g/W≫W^.8` divides Z. Modulo u we have `10i l≡1`; each i determines at most one `l<u`, costing `W^{.4+o(1)}` possible Z altogether. The same divisor estimates hold with constant multiples of the thresholds.

2. m largest, `D(j+1)<g/W^.8`. First let `x=u`. If `W∤g`, then `g|Z`, `j≪W^.2`, and `g|8+4u j`. If `W|g`, then `Z≡1+5j mod W`. Discard `O(W^.7)` choices with `j≤W^.7`. Otherwise `D≪W^.5`; `D(8+40j)≡a mod W` fixes j modulo W and hence Z, for each such D and `a|u`. Now let `x=Z`. If `W∤g`, then `g|u` and `g|4Z j−8`, with `j≪W^.2`; here j is nonzero and `(j,g)|8`. If `W|g`, then `j≡2 mod W`. When `j>2` there are `O(W^.2)` possible j and `l=g/W≫W^.8` divides u and `4Z j−8`, again handled above. At `j=2` we have `l=g/W|8(Z−1)`, hence `l=1` by `(Z−1,u)=1`. In particular `D≤W^.85`. We have `8D(Z/a)≡1 mod W`. Sum by dyadic `b₀=Z/a∼B₀`: there are at most `O(W^.85 B₀/W+1) W^o(1)` pairs by factoring `8D b₀=1+iW` with `i>0`. Thus `B₀≫W^.15`; multiplying by `O(W/B₀)` choices gives `O(W^{.85+o(1)})` exclusions.

3. D largest. Since `g₁|m`, necessarily `g₂>W^.8`, `j+1<g₂/W^.8`, `g₂|P+4xj`. With `W∤g₂` we have `j≪W^.2`; use the divisor observation at `x=u`, or the class `4Zj≡10 mod g₂` with `g₂|u` at `x=Z`. With `W|g₂` and `x=u`, `8+40j≡0 mod W`, so `j≫W`, `g₂/W≫W^.8`, and for each of the `O(W^.2)` such j the large factor divides Z and `E+4uj`. With `W|g₂` and `x=Z`, `W|j`, and if `j>0` the same size argument applies to `g₂/W|u` and `4Zj−10`. At `j=0` we have `g₂=W`; write `m=g₁ t` with `t<W^.2`. Here `ma≡2 mod W` and both are odd (for m use `p=4Zm(DW−a)−W≡1 mod 8`). Each `g₁|u` and t specifies a single `a<W` dividing Z. Necessarily `a≫W^.35`: for `g₁≤W^.45` use `g₁ta≥W+2`, and otherwise use `5ta≡u/g₁ mod W` with equality impossible since `5∤u`. The possible multiples cost `O(W^{.85+o(1)})` exclusions. This completes the extra exclusions.

## 6. Private I

In SWITCH's private I test, the two centered coordinates must have matching signs. This leaves only the rows u and E/8 of the table. For absolute magnitudes H,J₀ on such a row write `F=(4H J₀−1)/p`. The test needs `r s=H J₀`, `H+r=c F`, `J₀+s=b F` for positive integers, so `cb F=c J₀+b H`.

At E/8 one has `F=(3M p−E M−6)/(2E)`. The ratios `H/F,J₀/F` are within `W^{O(1)}/p` of `E/(4M),2/3` respectively, both nonintegral. Hence `r,s≫F/W`, so b,c are polynomially bounded in W. Compare coefficients separately as in §5:

    12cbM=8cM+3bE,            4cb(EM+6)=16c+bE².

Multiplying the first equation by `E/3+2/M` contradicts the second by the positive cross terms.

At u, `F=e`, `J₀=(ep+1)/(4u)`. Factor `u=a b₀`, `J₀=T R₁`, `r=aT`, `s=b₀R₁`. Then

    T≡−b₀ mod e,         4b₀ R₁≡−3 mod e

since `3u≡1 mod e`. Thus `T≫W` and `R₁≫√W`: if `b₀>√u`, use `4R₁≡−9a mod e` instead. The integer `J₀` occupies one unit class modulo `WZ` since substitution in (11) gives `4uJ₀≡1−116Z mod W`, `4uJ₀≡1−eW mod Z`. Moreover `(e,WZ)=1`. In dyadic boxes of product `O(X)` the larger of T and `R₁` is fixed in a class mod `eWZ`, the smaller costs a saving at least `≫√W` by its class mod e. Thus `O(X W^{−3.5+o(1)} log² X)` integers interfere. This proves the I assertion.

## 7. No first move through another half pair

It remains to exclude **unpaid** competitors. Temporarily use stars on their oriented data. They satisfy (1), so `S*>Z*` and `W*>10d*`. Hence

    W*≤v* W*=(4n*+1)S*+Z*−1≤2q₀*,          E*<1.4W*.

Since `q₀* E*<p`, both offsets are `O(√p)`. On any of the four exterior exponents of a competing signed pair the *two opposite A exponents* have product `(p+E*)/4` or `(p+W*)/4`. Thus if an exponent H from the table occurs, it has a partner I with

    4H I−p ∈ {E*, W*}.

For **large** H this forces `4α I=B` and `δ A/α` equal to the respective offset, by the size separation (`I≪W`); so just S or w is possible, with partner u or Z. Thus one of u,Z is also retained. Although the opposite exponent need not generally be the ceiling when the tapes are exchanged, we do know the exact product on each side.

For u,Z retained on the **three-run tape**, Z has `J_Z=2` since `W/2<Z<3W/4`, impossible as the even J there is `2h*≥4`. At u we have `J=3`, so `n*=1, d*=2, E*=E, W*=W` and `S*=S`. By (1), `Z*≡Z mod W` is a divisor of `Zw`, forcing `Z*=Z` by list 2 of §5. This recovers the original pair. For w retained on that tape, its even ceiling index forces `h*=h`, `W*=W`, `d*=2`. Hence `u*≡2 mod E`, `u*≥E+2`, `u*|uS`; list 1 gives `u*=u`. S cannot occur there: its ceiling partner is u with offset E, and the imposed class of S mod E gives odd J and remainder `d*>E/4` in `S=n* E+d*`, impossible.

For u or Z retained on the **five-run tape**, the opposite three-run exponent H could a priori be new. The offset is not necessarily the first positive lift. Here we use the threshold: BRIDGE (9) gives `n*≤R` since `Y_{u*}/v*<1+1/(4n*+1)` and `log p∼W^.01`. If `S*=x∈{u,Z}`, then `v*,d*,Z*<x` by (1), and these parameters with `S*,n*` determine `W*` and p, costing only polynomially many integers in W.

It remains to treat `Z*=x∈{u,Z}`. **Local notation for (14) and its box counts only.** Use `N,T,P` as in (13) (so T is the prescribed class of p and `P=E,W` respectively). Rebind A, B and D independently of the table and (12), and H as the dyadic scale of A. Write `n=n*, L₀=4n+1, A=W*, D=d*, U=u*=n A+L₀D, V=v*, B=S*`. Then

    A=P+4xj,   j≥0,   A≤O(√X),    D<A/(8n),    V≍X/A²,
    L₀ B=V A−x+1,    x|nB+VD,      p=4BU−A−4D
                                     =(4nB−1)A+4D(VA−x).             (14)

These follow from (1), `x<B` and the bounds on `E*/W*`. In particular `VA≍nB`, `p≍nBA`.

For dyadic `A∼H>W^10`, fix n,V and set `g=(VA−x,N)`. Necessarily `A≡−L₀ T mod g`: indeed `L₀ B≡1 mod g` and `T≡(4nB−1)A mod g`. Thus A costs `O(H/(xg))` choices. The two tests `p≡T mod N` and `x|nB+VD` fix D modulo `N/g` and `x/(V,x)`. Since `(V,x)|n` by (14) (`B` is a unit at every common prime), this costs `O(Hg/(Nx))` choices of D: the length `D<A/(8n)` cancels the loss `(V,x)≤n` in the x-test. The two counts ignore some integrality constraints, which is harmless. Summing over `V≪X/H²` costs `O(X/(N x²))` per n, g and box.

For `H≤W^10`, fix n,A,D and count V in classes modulo `L₀`. On an integral class V increases by `L₀`, B by A, `nB+VD` by U and p by `4AU`. Since `L₀(nB+VD)=VU−n(x−1)`, `(U,x)|n` is necessary. For `g=(AU,N)` there are therefore `O((X/H²)·ng/(Nx))` choices of V **over all** classes (the length dominates every polynomial in W). Split `g=g₁g₂` with `g₁|A, g₂|U`; they are coprime. Indeed at a common prime of A,U dividing N we would have `L₀D≡0`, `p≡−4xD`, hence `L₀≡0`, contradicting `L₀ B=VA−x+1` and `(x−1,N)=1` by §4.1.

By (14),

    A≡0, 4xD≡−T mod g₁;         A≡−L₀ T, D≡nT mod g₂.

Consequently the number of choices of A,D is `O((1+H/(xg))(1+H/(ng)))`. Except for the original pair we may assume `g≤H²/W^.5`, as proved just below. Multiplying gives the bound per box, n and divisor choices

    ≪ X/(Nx) [ng/H² + 1/H + n/(Hx) + 1/(xg)] ≪ X W^(−3.4),

since `H≫W`. Both ranges summed over n, boxes and divisors cost `o(X/(W³ log X))`.

**Extra exclusions.** If `g>H²/W^.5`, then `H≪W^1.25, j≪W^.25`, `W|g` and `g/W≫W^.5`. At `x=u` we have `A≡8+40j≠0 mod W`, hence `A≡8L₀Z mod W`; exclude this choice of Z for each j,n. At `x=Z` we must have `j=0` or `j=2L₀` by reduction modulo W. At zero, `A=W` and `D≡2 mod W` forces `D=2`. Then `g/W|g₂` and `g/W|u` gives `2≡2n mod g/W`, hence `n=1`. These values determine the original S,w and v. At `j=2L₀` at least one of `A,A+2L₀` is divisible by a divisor of u of size `≫W^.25`, by the two classes modulo `g₁,g₂` and `T≡2 mod u`. Since `A≡8L₀ Z−10 mod u`, the gcd of `8L₀` with that divisor is at most 10. For each n this excludes `O(W^{.75+o(1)})` choices of Z. In total these exclusions cost `O(W^{.85+o(1)})` as allowed.

**Finally the two new inner turns.** The fractions in (9) for the planted pair and their inverses under the label equivalence have positive rational representatives of height `O(W)` (use `S≡E/(4u)`, `w≡W/(4Z)`). Equality up to sign with an inner fraction `E*/(4d*)` or `W*/(4d*)` lifts to positive rational equality by the `O(√p)` height bound. These fractions exceed one and have **reduced** denominators divisible by four; of the planted representatives only `E/8,W/8` qualify. Thus `d*=2`. Matching the offsets in the same role forces both offsets equal. Then `u*|uS, u*≡2 mod E, u*≥E+2` forces `u*=u` by list 1, which gives the same pair as above. If `W*=E`, then `w*|uS` is `−2 mod E`, excluded by list 1. If `E*=W`, then `u*|Zw` is `2 mod W`, excluded by list 2. This proves the theorem. ∎

**Residual bridge.** The arithmetic determines an inexpensive **direct** way back when (6) holds, and §3 says exactly how much freedom changing a loan's position gives for the indicated signed targets. I cannot force two half approaches at a prescribed prime. Nor does an arbitrary supply of them with the external negative sign force (6). A different route would be to use two distinct projected loans on an actual minimum odd return: locate two occurrences at the positions (7) after **one simultaneous** retiming, or prove that avoiding these segments forces a cheaper odd return. SWITCH §4 then needs no retained turn at all. The isolated examples do not test minimality or that joint positioning.

## 8. R2: a symmetric odd return at every prime and a one-sided payment

The rest is a separate argument in the **undeleted** directed graph. Normalize both tapes as in §1. A star reverses a path and applies Fricke `z↦−1/(pz)`, so its two normalized words are the reversed words with tapes exchanged (FLOW §14.3). Write `rev` for reversing the order of the letters, keeping signs. A symmetric based return P means `F_P=rev G_P` on its two tapes. Take odd winding r; it need not be minimum. For `r=1` this is exactly `II₁`, Type II with multiplier one: equality with the reverse on three-run tapes forces equal middle powers and conversely `D₀=1` in EISEN §6 gives that equality.

**Midpoint.** Throughout §§8–12, shared prefixes are read from a common starting lift and shared suffixes from a common terminal lift. There is a distinguished cut `(a,b)` on P, with `a+b=L`, the common letter length of the tapes. At every feasible cut `(i,j)`, i.e. a pair of prefix lengths realizable together by retiming P,

    i>a  ⇒  j≥b,           j>b  ⇒  i≥a.                              (15)

In particular the f letter numbered `a+1` by itself, with its projected prefix, forces **the entire midpoint** on any other directed path sharing that prefix. The corresponding g assertion holds at `b+1`.

To see this use original g coordinates, `D=diag(p,1)` and `γ=F_P`, so `Dγ=γᵀD`. The lift of Fricke followed by γ is a half-turn interchanging the starting and ending cells. Indeed it exchanges these cells and squares projectively to the identity by the matrix relation. Use the geodesic between a generic starting point and its image, as in FLOW §14.3. It reads P by positivity and the two free tile trees. Its midpoint cannot lie on a private slit: a half-turn preserves any line through its center but exchanges the two slit systems. A common slit also cannot be crossed. Thus the fixed point gives an open cell, and the two pre-midpoint counts a,b add to L by symmetry. A private slit and its image under the half-turn are **disjoint**: if they crossed, their unique intersection would be fixed. In particular f letter `a+1` is separated from the starting cell by the g slit numbered b, its mate. Any directed lift crossing that f slit first reaches the g prefix through b, by the g tree. The same holds with the tapes exchanged, and the last pre-midpoint and first post-midpoint letters in each order exist: if one prefix length were zero the other would be L. The tile bound (16) just below excludes these two extreme cuts.

Explicitly a cell with f and original g prefixes `X,Y` has relative matrix `M=Y⁻¹DX`. The star on cells transposes M, since the chart pairs go to `Y^(−ᵀ),X^(−ᵀ)`; the integral lifts have diagonal entries `1 mod 4`. At the midpoint

    M=[−U,z; z,−K],      UK−z²=p,      |z|<min(U,K),     U,K>0.       (16)

Indeed `γ=X Yᵀ` by the reversed words, so `Dγ=Y M Yᵀ`; `Dγ` is negative definite by the negative sign of the diagonals at odd r (the number of B runs of each tape is r). The fixed point in f coordinates is `(z+i√p)/U`, inside the quadrangle `|Re x|<1, |x|²>|Re x|`, giving the bounds. For `X=I,Y=DγD⁻¹` the matrix is `Dγ⁻¹`, for `X=γ,Y=I` it is `Dγ`. In either case `|M₂₁|<|M₂₂|` fails: the lower-left entry of `γ=A^i B^j⋯A^k` strictly dominates both diagonal entries in magnitude by the positive even continuants.

**Existence of symmetric odd P.** This does not require `II₁`. Take an odd prime `U≡3 mod 4` with `(p|U)=−1` by Dirichlet, and an even z with `z²≡−p mod U`. Choose `|z|<U` and set `K=(p+z²)/U≡3 mod 4`. If necessary exchange U,K and reduce z modulo twice the smaller diagonal. This terminates with (16): whenever `|z|>K`, `K<U`; exchange and reduce, preserving determinant and both diagonal classes. Such a matrix gives a genuine cell. Choose X in the level-two shear group with bottom row spanning the row line of M modulo p, possible since the two shears generate `SL₂` over the prime field. Then `Y=D X M⁻¹` is integral by that line, of determinant one, level two with the prescribed lift modulo four, so also in the group. In the f quadrangle the point of (16) and its M-image are interior points (the latter equals `−1/x` at x the fixed point). The cell is Fricke fixed. Reach it from O by strong connectivity, choosing the resulting X,Y lift instead; M is unchanged. Follow the path by its star: `Dγ=Y M Yᵀ` forces negative diagonals, hence odd winding, and symmetry is automatic.

**One donor.** If a directed O-return C of winding c shares the f prefix of P through `a+1` or the g prefix through `b+1`, then a directed symmetric return of winding `2c−r` exists. More generally the two prefix lengths `i,j` shared separately suffice if `i≥a, j≥b`. Both prefixes can be used up to the open midpoint cell by retiming (join interior points by generic geodesic segments; both free tree itineraries are preserved). Writing `P=J J*` and `C=J V` at that cell gives `V* V` of the asserted cost by additivity on cycles and star symmetry. Equivalently its element is `C* P⁻¹ C`. It is nonempty by parity. In particular a donor of cost `(r+1)/2` pays `II₁`. If P minimizes winding among symmetric odd returns, any directed O-return matching beyond the midpoint on even one tape has cost `c≥r`, since `2c−r≥r`. This applies in particular if a minimum odd return is symmetric.

## 9. Two donors at a touch

Let C,D be directed O-returns both of cost `(r+1)/2`. Write i for the longest common f prefix of C,P and `L−j` for the longest common f suffix of D,P (lengths in letters). If `i>j`, one exceeds the corresponding midpoint length and §8 pays by C or `D*`. Suppose `i=j`. We may assume `i=j=a`, and that the g prefix and suffix lengths are `b−α,a−β`, respectively, with `α,β≥1`; otherwise §8 again pays. Thus on g the **uncovered** letters are from `b−α+1` through `b+β` inclusive.

**Touch theorem.** Suppose these uncovered g letters are all A. Then either there is a payment as in §8, or

* `α=β=1`; the uncovered block is a whole A-run, on each tape under star;
* the signed loan has shape `A^u B^v A^w, A^S B^n A^(−2) B^h A^Z` after possible reversal, and **`r≥8n+1≥9`** in the orientation below.

In particular one-sided coverage, even non-strict, suffices with this gap at any odd `r<9`. Exchange tapes throughout for the other projected test. The gap hypothesis concerns only projected letters, not the financing of an edge at a specified retiming.

**Actual loan.** As in LOAN §2 the two shared cuts `(a,b−α)` and `(a,b+β)` give open cells on P. For the first take the common starting lift of P and C. In each tile tree the prefix endpoint is the median of the three tiles of this starting cell and the two ending cells. The median tiles overlap: otherwise an open side half-plane of one separates its interior from the other, while at least two of the three endpoint cells lie on the median's side. A geodesic joining these two must visit the other median's interior, impossible. Use terminal lifts for D. Retiming P through these ordered cells and the midpoint is possible by the same tree argument. Follow D up to the second cut, g **backwards** to the first, then C to the end. This is the walk of `D P⁻¹ C`, winding one.

On g the reversed A's survive reduction: the preceding and following letters if present must be B by maximality. On f the remaining word is positive, starts and ends A and is nonempty, since the two projections determine one another and the winding is nonzero. The f letters immediately on either side of the cut must be B when present: the corresponding P letters are A by star. Hence neither f portion is empty. The g word also has positive outer A powers: it starts and ends in A up to signs by the common-side rule, and all its entries are of the same strict sign because those of the positive f word are. An exterior A power of negative sign would give opposite signs in the relevant column or row by dominance of the changed column of an alternating product of doubled nonzero powers (reverse for the other end). Thus both g portions are present. By EISEN (5) or LOAN §3, four times the winding is the sum of f exponent signs plus the sum of g exponent signs **excluding both ends**. Indeed in `(Φ+2e)/3` initial and final original B powers contribute zero, and multiplying by successive alternating runs gives the sum of the remaining signs by the continuant recurrence (WINDSEMI §§5,18). Therefore the total number of runs is eight: at least three on f and five on g, forcing precisely

    A^u B^v A^w,       A^S B^n A^(−α−β) B^h A^Z.

Here all letters except the indicated negative power have positive exponents. The f cut is after `A^u B^i₀` with `0<i₀<v`. Moreover the reversed stretch was the **whole** g A-run of P. Indeed in C,D combined the number of B-runs is `2r+2`. The used parts of P contribute `2r` (no B split or lost); the retained D prefix and C suffix each supply two more B-runs. On f both joins are A against B, so the two necessary merges must both be on g. This forces B immediately before and after the block on P. The same holds at the mate run on f by star.

**The centered equation.** Write `q₀=4nS−1`, `q₁=4hZ−1` and `d=pn−q₀u=q₁w−ph` by multiplication as in LOAN (4) (or compare `vp=q₀Z+q₁S+(α+β)q₀q₁`, `vu=−n(α+β)+(n+h+4nh(α+β))Z` and the reversal). It cannot vanish: `q₀|p` would contradict `q₀≡3 mod 4`. Reversing both walks if necessary, with donor roles exchanged, take `d>0` and relabel α,β. Just before reversing the g letters the relative matrix in original g coordinates is (8) with `E=4Su−p, l=S−i₀ E, k=q₀+4i₀d`. Going backwards β letters to the midpoint multiplies this matrix on the left by `B^(−β)`. Comparing with (16) gives

    z=2d,   K=q₀+4i₀d,    U=E−4βd,    i₀ U=S+βq₀+d.                 (17)

In the f chart of the midpoint the last A entrance has endpoints `−1,0`. It must be crossed **before** the α g A letters on the approach to the midpoint, on a retiming through the first cut. These g letters are positive translations through verticals in the original g chart. Thus an interior point of that f side maps under M to the left of the vertical at `−(2α−1)`. The real images of its endpoints are `−(U+2d)/(K+2d)` and `−2d/K`. Similarly the outgoing f A side on `0,1` is crossed **after** the β g letters, and has endpoint images `−2d/K,(U−2d)/(K−2d)`. There is no pole on these intervals, so the inequalities are strict:

    U>(2α−1)K+4(α−1)d,           U>(2β−1)K−4(β−1)d.                 (18)

But `S≤q₀/3` and (17) give `U≤(β+1/3)K−4βd+d`. The second inequality rules out `β≥2`. Thus `K<U≤4K/3−3d`, so also `α=1` and `i₀=1`. In fact

    U−K=S−3d < K/(4n)−3d.                                         (19)

## 10. The forced cost at the center

Delete the final A on each midpoint prefix. The remaining positive normalized words end in B by §9. Let their numbers of B-runs be m and l, so `m+l=r`. Use X for the remaining f prefix and Y for the **original** g prefix (before normalization). Algebraically, with no new overlap required,

    Y⁻¹ D X=B⁻¹ M A⁻¹=[4K−U, 2d−2K; 2d+2K, −K],

where D here is the diagonal matrix, not a donor. The terminal ratios obey

    x=−X₁₂/X₁₁ ≥ 2m/(2m−1),          0<y=−Y₁₂/Y₁₁ ≤ 2l/(2l+1).

Indeed x is the negative continued fraction of the doubled powers in reverse, dropping the initial A; y is the reciprocal of the negative continued fraction of all `2l` doubled powers in reverse on the normalized tape. Each is bounded by taking all the digits 2, by monotonicity of `t↦2−1/t` and the corresponding larger-digit maps. Taking the top row gives

    x=(2(K−d)−yK)/(4K−U−2y(K+d)).

The denominator is positive by (19); the ratio increases with y by determinant p. Thus using the upper bound for y and the lower bound for x gives

    U−K ≥ (K−2d)/(2m)+(K+2d)/(2l+1)+K/(2m(2l+1)).

Combine with (19). Since `2d/(2m)≤d`, we have `1/(2m)+1/(2l+1)<1/(4n)`. The left side is at least `4/(2r+1)`, proving the touch theorem. ∎

## 11. The other single-run loan

**B-touch theorem.** Under the same coverage hypotheses as §9 but with uncovered g letters **all B**, either there is a payment as in §8 or `r≥9`. Again the latter case requires `α=β=1`, the uncovered block a full B-run. Together with §9, at `r=3,5,7` this proves the payment for **either** single-run gap. No bounds on the lengths of any input runs are required.

**Proof.** Make the same signed splice as in §9, so the positive f word and signed g word together have eight runs and on g it is an interior B power that goes backwards. The f cut is in A (possibly at the very beginning or end): the adjacent P letters are B by symmetry, so any retained donor letters abutting that cut are A. The g cut too has A portions on both sides. The reversed g block must be the full B-run on P: the signed output has two **positive** B-runs in total, so C and D already have `2r+2` B-runs if that B-run on P was removed entirely. Retaining one or both of its ends would only increase their total, with no B merges at the joins.

Use the previous midpoint notation (16). Before traversing the reversed block on the signed walk the relative matrix is now `A^β M`, since the forward g steps are inverse A in the original chart. It is

    [−U, z; z−2βU, −Q],              Q=K−2βz.                        (20)

Read backwards by reflection for the other end, exchanging α and β and negating z. We have `z≠0` by `UK−z²=p` and the integral lift `U,K≡3 mod 4`. As in (18), necessity of crossing the last f entrance **before** the α g steps and next f exit **after** the β g steps gives

    K>(2α−1)U−2(α−1)z,             K>(2β−1)U+2(β−1)z.                (21)

Indeed the f entrance at `1,∞` maps to endpoints `(U−z)/(K−z),−U/z` and must intersect the open disk on `0,1/(2α−1)` of the first required g step in this chart. The latter endpoint is outside by (16); by convexity the first must be strictly inside. Reflect for the other inequality.

At either end where the normalized g prefix of the signed walk is a single `A^S`, compute (20) as `(B^(−S))⁻¹ diag(p,1) X` with X the f prefix. If X has no B (including the empty word), then `z=−2S`, `−Q=1`, impossible. If `X=A^u B^v A^i₀` with all powers positive, then

    Q=4uv−1,        βU−z/2=i₀ Q−u ≥ (3Q−1)/4.                     (22)

If the full signed g word has five runs, orient it so the negative B is first among its B-runs. Then X has at most one B because the full f word has three runs; hence (22). At the other end the f prefix has no B and the normalized g prefix has the form `A^Z B^h A^J` with positive powers. With `q₁=4hZ−1` the analogous relative matrix has second column `(2(Jq₁−Z),−q₁)` by multiplication. Thus `z<0`.

If instead the signed g word has three runs, (22) applies **at both ends**: both g prefixes are single A powers, so the f cut must be interior to the middle A-run of the five-run f word. Choose the orientation with `z<0` here too. Write `z=−d₀`, `d₀≥2` even. Equations (21)–(22) give

    (2β−3)U+4d₀<1,        hence β=1,   U>4d₀,   3K≤4U−4d₀+1.       (23)

Indeed at β=1 the strict inequality gives `U≥4d₀` and U is odd. This excludes the five-run g case: there `d₀≥4q₁/3` by `Z≤q₁/3`, and `q₁=K−2αd₀`. But `K>(2α−1)U+2(α−1)d₀` would require `(2α−1)U<11d₀/4`.

In the three-run g case, (23) and (21) also give `α=1`. At both ends the f exponent `i₀` in (22) is 1. Otherwise even the smaller Q, `K−2d₀`, gives `(7Q−1)/4>U−d₀/2` by `U>4d₀` and `K≥U+1` (indeed `K≡U mod 4`), and the larger Q gives `(7Q−1)/4>U+d₀/2`. Writing `x=K−U`, we thus have

    u=x+3d₀/2,    w=x−3d₀/2,      4uv=K+2d₀+1,    4wh=K−2d₀+1,

where `v,h` now denote the positive B lengths of the f word. Since `h=1` would make `4u>K+2d₀+1`, we have `h≥2`. Consequently

    3x≤U−4d₀+1,          7x≤U+10d₀+1,         29x≤7(U+1).            (24)

Finally strip the full central B on both tapes. Use X and original Y for the prefixes remaining before it as in §10; their normalized numbers m,l of B-runs may be zero, with `m+l=r−1`. This time `X` and the normalized g prefix end in A. With `D=diag(p,1)` we have

    Y⁻¹ D X=A⁻¹ M B⁻¹=[−U,z−2U;z+2U,4U−K],
    s=1−X₁₂/X₁₁ ≥ 1/(2m+1),    t=1−Y₁₁/Y₁₂ ≥ 1/(2l+2).

These inequalities follow by the same all-2 comparison as §10: the two subtracted terms are reciprocal negative fractions of lengths `2m,2l+1`, with zero for the empty list. Taking the top row gives

    x=(U+z)s+(U−z)t+Ust.

If `r≤7`, then `s+t≥4/15` and `st≥4/225` since the two denominators sum to `2r+1`. Hence `225x≥64U−60d₀`, which by (24) gives `180x≥49U−15` and `161U≤1695`. This is impossible since `U>4d₀≥8` and `U≡3 mod 4`. ∎

## 12. One loan, not two

The preceding tests have a version with **no search for complementary donors**. Let P be any symmetric odd return of winding `r>1`. Take a signed walk T of winding one from O to O, net O departures at least one (forward O exits minus reversed such exits; a loop edge at O, if any, counts as both an exit and an arrival). Require just that all its backwards steps are a single contiguous stretch of one actual retiming of P, traversed in reverse. No signed shape or sign of d is required.

**Corollary.** In any of the following situations one obtains either Type II already or a strictly cheaper symmetric odd return **through the same Fricke midpoint**. Thus at `r=3` one obtains Type II.

* A single backwards edge, at any r.
* A backwards stretch on just one tape with no switch, at `r≤7`.
* At any r, a backwards stretch on either or both tapes **contained in one half** of P, i.e. the terminal cut of the borrowed forward stretch is coordinatewise at or before `(a,b)`, or its initial cut is coordinatewise at or after `(a,b)`.

**Proof.** Write `P=I B J` for the borrowed piece B (here a path, not a generator), `T=V B⁻¹ W`. If T has no backwards steps it pays directly. Otherwise `C=I W` and `D=V J` are directed returns of total cost `r+1`. Suppose neither is empty. If one costs one we are done, so both costs are below r. A loan in the first half gives D a common suffix through the midpoint, so §8 applied in reverse gives a strictly shorter symmetric odd path; likewise C for a loan in the second half. The shorter path `V₀* V₀` of §8 goes through the same fixed cell, since `V₀` starts there and that cell is fixed by Fricke.

For the other two cases suppose the loan is on g, exchanging tapes if necessary. The f prefix and suffix lengths cover that tape, since B makes no f moves. The unmatched g interval is contained in the borrowed block by construction. If neither donor reaches or passes the midpoint on both tapes in its respective direction, then (15) and §8 force exact touch on f and `α,β≥1` as in §9. Thus even a one-edge loan is impossible in this last case. For the one-run test use §§9–11: those exclusions used **only the sum** `r+1` of the two donor costs, both in the winding of the splice and in counting runs. Again there is no such touch at `r≤7`.

The two donors cannot both be empty: that would give `T=P⁻¹` of winding `−r`. Finally if C is empty then `I=W=∅`. The forward B starts at O. In the one-tape cases its end cut is in the first half by (15) since one index is zero. In the last case that is true directly. Therefore J has the full suffix from the midpoint. The net exit condition forces at least two forward O departures on V (the reversed B subtracts at least one). Delete a nonempty initial O-return of V before its last such departure. Unless it already paid, it cost at least two, so the remaining directed return with J still attached costs at most `r−1`. This gives the same descent as before. For `D=∅`, take stars of both P and T, exchanging the two ends and swapping the tapes. Net exits after star equal net **arrivals** of the original walk, hence equal its net exits since it is closed. This reduces the case to `C=∅`. ∎

**Gap for R2.** Even the minimum odd cost among symmetric returns need not be the unrestricted minimum. What is missing is a donor touching or exceeding the midpoint, or a signed target whose reversal is available on an actual symmetric path at the indicated cost. One could try to force an available loan on a shortest path from O to a *specified* negative fixed cell: a loan in the first half has no switch or length restriction and §12's descent retains that cell. The crossed prefix test need not keep any turn of an independently supplied exceptional pair. It does not settle mixed gaps across the center or give a switch for every `d>1` in ORDER's broader regime.
