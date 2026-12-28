# THREE — the two diagonals behind a forbidden half approach

## §0

Result: The exceptional case of BRIDGE §4 is exactly a five-run partner with a single inverse A and an explicit size test. Its inner diagonals have opposite signs. One direct switch to Type II pays all of BRIDGE's sharpness examples, but has a divisibility cost in general.

Label: PROVED rel. [BRIDGE](../z121/BRIDGE.md) §§3–4 (including its splice inputs), [EISEN](../z114/EISEN.md) §§5–6 and quadratic reciprocity.

Scope: At a supplied candidate, not existence of a pair of approaches. No claim of ES or eventual ES.

Review: none

Triage: NULL (candidate-level positive result)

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
