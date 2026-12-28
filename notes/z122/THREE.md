# THREE — the two diagonals behind a forbidden half approach

## §0

Result: The exceptional case of BRIDGE §4 is exactly a five-run partner with a single inverse A and an explicit size test. Its inner diagonals have opposite signs. One direct switch to Type II pays all of BRIDGE's sharpness examples, but has a divisibility cost in general. On any one projected g slit all its displayed reversal corridors nest, even in the wider §3 regime.

Label: PROVED rel. [BRIDGE](../z121/BRIDGE.md) §§3–4 (including its splice inputs), [EISEN](../z114/EISEN.md) §§5–6 and quadratic reciprocity; §3 also EISEN §§8,10, [MINWIND](../z115/MINWIND.md) §5 and [SWITCH](../z121/SWITCH.md) §§1,4.

Scope: At a supplied candidate, not existence of a pair of approaches. No claim of ES or eventual ES.

Review: none

Triage: BARRIER-SCOPED (§3 same-slit rigidity; §§1–2 candidate-level positive result)

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|The two inner diagonals have opposite Jacobi signs, impossible on units at a square. No assertion on scaled solutions.|
|F2 numerator eight|The switch needs no even ET multiplier and does not ensure one. No implication at 241; 131 outside the prime class.|
|F3 composite zeros|The input is prime; no guarantee of a pair or switch at 4545.|
|F4 restricted|The two B lengths may both change; no claim of ★, of the López line, or of any fixed restriction at 3361 or the other controls.|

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

Also `Su−Zw=d`, so `(hZ−nS)W=((4n+1)S+Z−1)d`. Together these give the equalities of (1) by substitution. Now `c(Y_u−v)=S−Z−2vd`. Conversely (1) gives `W>2(4n+1)d`, hence the stated ceiling values and `Y_u>v`. At w, `4hZ−1>2vd` gives `Y_w>v`. The identities `vu+n=(4nh+n+h)Z`, `vw+h=(4nh+n+h)S` follow by multiplication. Substituting in `pt=4uvw−u−w` and using `(4h+1)u+w=(4nh+n+h)E` proves (2). Since `vw=tS−h` with `0<h<t`, this is not winding one by EISEN (7), and `J` odd fixes the failing side by BRIDGE. Finally direct multiplication in (3) gives the same top row `(−Q,−2t)` and bottom right `−q` on both sides; the determinant fixes the last entry.

## 2. A sign change and a genuine switch

Write `q₀=4nS−1, q₁=4hZ−1`. Then

    q₀ u=pn−d,        q₁ w=ph+d,        q₁−q₀=4vd.                  (4)

These follow immediately from (1). Both diagonals are smaller than p since `w=hW−d` and `W>2(4n+1)d`. Each is coprime to d, by (4) and coprimality with its own n or h. For `χ=(·/p)`,

    χ(q₀)=(d|q₀),         χ(q₁)=−(d|q₁)=−χ(q₀),       χ(Q)=−1.       (5)

Here `(·|·)` is Jacobi. Indeed `(a|4ab−1)=1` by reciprocity and the supplement at two; apply this to n and h in (4). Since `q₁≡q₀ mod 4d` the two symbols of d agree. For the last sign use `pt≡−u mod Q` and `Q≡−L mod 4t`, `L=4n+1`. Thus `(t|Q)=(t|L)=1` by reciprocity (`4t≡−1 mod L`). In particular the external negative sign does **not** screen out any of the exceptions.

**Switch.** Put `g=(d,h)`. If

    d | g² Z,                                                        (6)

then a positive Type II pair at the same p exists. Indeed set `a=d/g, b=h/g, f=w/g`, all integral by (1). Then `q₁=4abD−1`, `D=g²Z/d`, and `q₁f=pb+a`. Therefore `p=4Daf−(a+f)/b` and the denominators are `Daf,pbDa,pbDf`. The new tapes may be taken to be `(f,Db,a)` and `(Da,b,Df)` by direct substitution in EISEN (7). For `d=1` this keeps w, changes the B length to `hZ`, and always works. In BRIDGE §4's entire sharpness progression `c′=2`, so this supplies the missing switch **away from** its unpaid candidates. This is not a class-from-sign inference: (6) is the cost of fitting the reduced opposite pair `a,pb` on the single static budget `(q₁+1)/4=hZ`.

## 3. Same-slit rigidity and nested loans

Use (1) **without** its last inequality; still require the ceilings in (2), and only `Y_u≥v/2`. This includes the signed exceptions of [ORDER](ORDER.md) §2 at `fbdd37fa8` (their reduction not needed here). In particular `2d<W` by `c′<W`. Use the original g chart of SWITCH and its convention for the relative matrix: `D=diag(p,1)` and `M=Y⁻¹ D X` at tiles X,Y, with equality downstairs detected by the relative matrix. This usage of D is separate from §2. In this chart (3) reads

    f: A^u B^v A^w,           g: B^(−S) A^(−n) B A^(−h) B^(−Z).

Only the single B in g is backwards. A **loan** is the forward edge whose reversal is used there. We take all its positions with X in the middle f street, and allow also the reflected reverse walks of SWITCH. This is a geometric test on the whole projected g slit, not an equality of two selected interleavings.

**Theorem.** For these walks a projected g slit supporting any loan determines `(E,W,d)` uniquely, and cannot support both orientations (original and reflected reverse). Its sets of available segments for individual walks are nested. Thus even if many targets use one slit there is always a single common segment. This says nothing against meeting that slit more than once or using different slits.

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

First take two original walks; order them by `E₂≥E₁`, and abbreviate `k_j=q₀` for walk j. By (8)

    (H₀)₂₂=(4d₁ S₂+E₁ k₂)/p ∈ (0,(E₁+4d₁/3)/E₂).

Indeed `k₂ E₂<p`, `4S₂≤(4/3)k₂` and `d₁<E₁/4` make this less than `4/3`. Thus this diagonal is 1 and `E₂/E₁<4/3`. The other diagonal is similarly in `(0,(E₂+4d₂/3)/E₁)⊂(0,2)` and equals 1. Hence an off-diagonal vanishes. The lower-left entry zero gives `E₁d₂=E₂d₁`, so the coprime pairs agree. The upper-right entry zero gives `S₁/k₁=S₂/k₂`; since `(S_j,k_j)=1`, both parameters agree. Then `p=k_jE_j+4d_jS_j` fixes d modulo k. In fact `d<k` since `(2SJ−1)≥c/2>2d` and `2SJ−1=k+2S≤5k/3`. Again both pairs agree.

Finally let walk 2 be reflected. Its first matrix at this position is the reflection of N, namely `[−W₂,2(S₂+k₂);−2d₂,−k₂]`. The diagonal numerators of `p H₀` are

    k₁ W₂−4S₁ d₂,       W₁ k₂−4d₁ S₂.

Both are positive since `W_j>2d_j`, `k_j≥3S_j`. If `E₁≥W₂` the first is below p; otherwise the second is below p. This contradicts integrality. ∎
