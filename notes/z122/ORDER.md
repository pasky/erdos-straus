# ORDER — the two Farey edges of each reflected interval

## §0

Result: Given strict overlap, the two approach ratios `Y/v` need only exceed `4/5` (or `2/3` with negative sign) to force either a payment or the same one-reversed-letter shape as THREE. Both thresholds are sharp for this dichotomy.

Label: PROVED (elementary, relative to [BRIDGE](../z121/BRIDGE.md) §§0,3 and [SPLICE](../z120/SPLICE.md) §§1–2 for the words; sharpness uses quadratic reciprocity and Dirichlet).

Scope: All `u,w` at a prescribed prime; no fixed `v`. A dichotomy at supplied pairs, **not** a proof of supply, ES or eventual ES. The sharpness examples are obstructions at the indicated pair, not counterexamples to ES.

Review: none

Triage: METHOD-CX / NULL (candidate-level criterion)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The negative label used for the stronger threshold requires a nontrivial character. Positive winding one has this sign automatically; widths alone are square-blind. |
| F2 numerator eight | The two shears use `4`, not an extra factor of two in the ET multiplier. E.g. BRIDGE §2 pays 241 at odd multiplier; 131 outside the prime class. |
| F3 composites | No supply or payment asserted at 4545. The prescribed level is prime, including for the centered inverses. |
| F4 restricted | No ★ restriction. At 409 e.g. `(u,v,w)=(117,2,1)` gives a payment. At 3361 the ordering permits both `(34,5,5)` and `(841,10,29)`. |

## 1. Farey vertices before choosing the partner

Use `p≡1 (4)` prime. For `1≤u≤(p−1)/2`, put

    S=⌈p/(4u)⌉,  E=4uS−p,   J=⌈2u/E⌉,   C=EJ−2u,
    Y_u=(2SJ−1)/C=p/(EC)+2S/E.

These are BRIDGE's ceilings since `E≡3 (4)`, `(2u,E)=1`. We have `E<min(4u,p)` (if `4u>p`, then `S=1`), `0<C<E`. Write r for the centered inverse of `4u mod p`, and set

    H=(4ur−1)/p,     ℓ=(EH−1)/(4u)=HS−r,
    x=H/(4u),        m=ℓ/E,         y=(2Jℓ−H)/(2C).                  (1)

The BRIDGE §3 interval `I_u=[y,x]` consists of **two Farey edges** `y<m<x`: the determinants are one by (1). In particular all these fractions are reduced and

    x−m=1/(4uE),     m−y=1/(2CE),    p m=r−S/E.

The **unique** rational of least denominator in the interior is m, since any interior point of a Farey edge has denominator at least the sum of its endpoint denominators. All intervals lie in `[-1/2,1/2]` since `|x|<1/2` and neither half can straddle a rational with denominator ≤2. No interval contains zero. Call m its center, not necessarily its midpoint.

In particular the unreflected intervals are laminar (disjoint interiors or nested). Indeed a strict interlacing of endpoints would force coincident centers: the broken arcs `y→m→x` in the upper half-plane would have to meet, Farey edges do not cross, and endpoint denominators are even unlike the centers. At a common center the two y's agree: the center fixes `4u mod E` and hence C and y. For reflected pairs the same arc argument shows that **strict** crossing requires a common center. BRIDGE §3 handles the one-sided equalities too.

Take a candidate as in BRIDGE: `1≤v<p`, `pt=4uvw−u−w` an integer multiple of p, `u,w` in range. Use `Z,W,J′,D` for `S,E,J,C` at w. A payment means (BRIDGE (1)) the two paired-positive three-run tapes at **these exponents**, not just solubility at p. Put

    Q=4uv−1,   q=4wv−1,    K=(vEW−SW−ZE)/p.                         (2)

K is integral since `v≡S/E+Z/W mod p`. It is the determinant of m and the reflected center at w, with an integer translation if there is wrap. Precisely, translate `−I_w` by `r_u+r_w−v`. The gap of the initial endpoints in the required order, x minus the translated `−x_w`, is `(v−1/(4u)−1/(4w))/p>0`. Thus **strict interior overlap** is exactly

    Y_u+Y_w > 2v.                                                      (3)

There is no translation in this case by the range above, so `v=r_u+r_w` and `K=ℓ_u W+ℓ_w E`. This permits working just with the two exterior lists and their order. Overlap does not imply the BRIDGE (5) order: one interval can contain the other.

## 2. A signed shape forced well below half approaches

Assume (3). Orient with `E≥W`, and put `ρ=min(Y_u,Y_w)/v`. **Theorem.** Under either test

    ρ>4/5,       or      ρ>2/3 and χ(Q)=(Q/p)=−1,

we have a payment or the following exceptional configuration:

    K=1,   E=W+4d,    u=nE+d,    w=hW−d,
    J=2n+1,  J′=2h,   C=W+2d,  D=2d,
    vW=(4n+1)S+Z−1,   hZ−nS=vd,          n,h,d positive.              (4)

Here `χ(Q)=χ(q)` since `Qq=4pvt+1`. The exact partner of `P=A^u B^v A^w` is `A^S B^n A^(−1) B^h A^Z`, not positive. These are [THREE](THREE.md) §1's equations (at `3c0957305`) **without** its final condition `S−Z>2vd`, equivalently `Y_u>v`. In particular `h>n` is not being imposed. The switch of THREE §2 under `d | (d,h)² Z` uses (4) only: indeed `(4hZ−1)w=ph+d`, and with `g=(d,h), a=d/g, b=h/g, f=w/g, B₀=g² Z/d`, one has `p=4B₀af−(a+f)/b` and denominators `B₀af,pbB₀a,pbB₀f`.

**Proof.** Introduce odd integers

    L=(4u K+W)/E,         M=(4w K+E)/W,      L,M≡1 (4).

Integrality follows from (2) modulo E and W, using `(S,E)=(Z,W)=1`. In particular

    vW=L S+Z−K,                 vE=M Z+S−K.                         (5)

If `K=0`, then `E=W` and `vE=S+Z`. If `M=1` and `K=−k<0`, then `E=W+4wk` and `vE=S+Z+k`. Both pay: `4uS=4w(Z−K)=p+E`, `vE=S+Z−K` imply `t=(u+w)/E`, `St=vw`, `(Z−K)t=vu` directly.

**Negative K.** Let `K=−k<0`. Then `L≤−k` since `4u>E≥W`. Thus `−L≥3` and `Z=vW−LS−k≥3S`. If `M=−j<0`, then `k=(E+jW)/(4w)<Z+j`, giving `vE<−(j−1)Z+S+j≤0` since `j≥3`. If `M≥5`, write `2Ck=iE−W` with i a positive odd integer, by `2C=2JE−4u`. Hence `2Ck≥E−W≥4wk` and

    Y_u/v=(p/C+2S)/(M Z+S+k)<(2Z+2S)/(5Z+S)≤1/2.

This leaves just the paid case above.

**Positive K.** Now `L>K` since `4u>E`. Set

    κ=2JK−L,       −b=2J′K−M,         2CK=κE+W,   2DK=E−bW.           (6)

Thus κ is odd, `1≤κ<2K`. In particular `m_u−(−m_w)=K/(EW)>1/(2CE)` so `−x_w<y_u`: these cases **never** pay at the candidate. Overlap (3) is exactly `W/(2C)+E/(2D)>K`, i.e. `κ b>−1`. Thus b is positive odd, `E>bW`. A useful divisibility is

    K | (κ b+1)/2.                                                    (7)

Indeed `C−κD=((κ b+1)/2) W/K`. Also subtract b times the first equation of (5) from the second, using (6): `2K v D=2K(J′Z−bJS)+(1+κ b)S+(b−1)K`. Since `(K,W,S)=1` by `E=bW+2KD`, `p=4uS−E` and `S<p`, (7) follows.

For `b≥3`, put `a=L−K≥1`. By `vW≥aS+Z`,

    Y_u/v=2(vW+κS−Z)/(v(W+κE)) < 2(1+κ/a)/(1+κ b) ≤ 2/3.

For the last inequality we need `κ(b−3/a)≥2`. At `b=3`, `a=1` would require `κ=(2J−1)K−1<2K`, hence `J=1` (K=1 would give `κ=0` or `κ≥2`), `κ=K−1`, `K≡0 (4)` by L, contradicting (7). With `a≥2` only `κ=1,b=3` needs care: then `K|2`, `L=2JK−1≡1 (4)` forces `K=1`, `J≥3`, `a≥4`.

**The remaining overlaps.** At `b=1`, (7) forces `κ=2K−1`. Write `A₀=J−1`. Then

    L=2A₀ K+1,   M=2J′ K+1,     E=W+2KD,
    2u=A₀ E+D,   2w=J′ W−D,     vD=J′Z−A₀S.                        (8)

In particular `A₀≥1` since `L>K`. Substitution in Q,q gives

    4t=4A₀ J′K+2(A₀+J′),   Q=4tZ−L,    q=4tS−M,   LM=4Kt+1.          (9)

For instance with the displayed right side for `4t` the two middle identities follow by (5),(8), and `Qq−1=4pvt` checks t. The exact partner is

    A^S B^(A₀/2) A^(−K) B^(J′/2) A^Z,                                (10)

by multiplying the shears of SPLICE §1: the top row is `(−Q,−2t)` and the lower-right entry `−q`, determining the other entry. Nonintegral half exponents in (10) denote rational shears, not allowed tape letters. When `K=1`, both exponents are integral by L,M, D is even by (8), and this is (4).

For `K≥2`, use `E>W` again:

    ρ≤Y_u/v < (2SJ−1)/((2(J−1)K+1)S+Z−K) ≤ 4/5.

The last bound is largest at `K=J=2,Z=1` for fixed S, by cross multiplication. Except at `K=J=2` it is at most `2/3` (check `K=2,J=3` and `K=3,J=2` at `Z=1`). At `K=J=2` the sign is positive. In fact at every (8)

    χ(Q)=−(t|Q)=−(t|L)=−(K|L)                                       (11)

with Jacobi symbols: `pt≡−u mod Q`, `(u|Q)=1` by reciprocity and the supplement at two; use `Q≡−L mod 4t` and then (9), `L≡1 (4)`. Now `L=5` at the putative exception. This proves the theorem.

## 3. Sharpness with genuine overlap

For each of `J=2,3` take `K=2`, `A₀=J−1`, `D=105 A₀`, `L=4A₀+1`. Take E arbitrarily large, `E≡−1 mod 840`, put `W=E−4D` and `u=(A₀E+D)/2`. With `Z=1` take

    S=(vW+1)/L,        p=4uS−E   prime,      w=(p+W)/4.

There are arbitrarily large such p in `1 mod 840`. Indeed `(L,W)=1`, so integrality uses one class of v modulo L, giving a progression for p of step `4uW`. The residues are `−E mod 4u`, `−2D mod W` (use `Lp=4u−LE mod W`); these are units since `(E,D)=(W,D)=1`. Also `(W,840)=1` and the prescription `p≡1 mod 840` is compatible, so apply Dirichlet.

For p sufficiently large with E fixed, `u,w` are in range and the asserted S,E,Z,W are their actual data. We have `vEW=2p+SW+ZE`, so the candidate congruence holds and `1≤v<p`. Put `J′=vD+A₀S`. Then `2w=J′W−D`, giving the required ceilings `J,J′` and `C=E−D`; thus (8) and strict overlap hold (`κ=3,b=1`). There is no payment at these candidates. As p tends to infinity first and E then tends to infinity,

    Y_u/v → 2J/L,        Y_w/v → ∞

in the iterated limit, by the formulas in §1. The two limiting ratios are `4/5` at positive sign and `2/3` at negative sign, respectively, by (11) (`L=5,9`). Neither partner has the shape (4): already their centers give K=2, whereas (4) implies K=1 by (5) or direct substitution.
