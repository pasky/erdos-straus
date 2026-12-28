# ORDER — the two Farey edges of each reflected interval

## §0

Result: The two approach ratios `Y/v` need only exceed `4/5` (or `2/3` with negative sign) to force a payment, the same reversed-letter shape as THREE, or exact tangency. At strict overlap the thresholds are sharp; at tangency the signed ratios can both approach one while all nine full pivot tests at the three contact denominators miss.

Label: PROVED (elementary, relative to [BRIDGE](../z121/BRIDGE.md) §§0,3 and [SPLICE](../z120/SPLICE.md) §§1–2 for the words, quadratic reciprocity; sharpness also uses Dirichlet; §5 also Siegel–Walfisz and the divisor bound, [SUMPROD_EXPAND](../z84/SUMPROD_EXPAND.md) §1 / [ES_JUGULAR](../z80/ES_JUGULAR.md) §11 for the two-unit-fraction criterion, [CROSS](../z121/CROSS.md) §3's harmonic method re-run below, [FRONTIER](../../FRONTIER.md) §2.1 for ★).

Scope: All `u,w` at a prescribed prime; no fixed `v`. Classification at supplied pairs, **not** a proof of supply, ES or eventual ES. The §5 obstruction is at soluble primes and concerns a supplied pair, not all pairs or neighboring labels.

Review: cross-model [Opus 5.5 §§0–3](../../data/z122/xreview/REVIEW_ORDER_OPUS.md), `e1143adba`, ACCEPT-WITH-FIXES on `fbdd37fa8`; F1–7 applied. Hand check of §§1–3, independent all-pairs replay at primes `1 mod 4` through 5981 and §3 family samples; upstream geometry and priority not re-audited. [Supplement S0–S6](../../data/z122/xreview/REVIEW_ORDER_OPUS.md) at `feda51834`: §§1–3 ACCEPT and §§4–6 ACCEPT-WITH-FIXES on `665ea4f18`; G1–4 applied. §4 and §6 checked by hand and finite replays, §5 construction and nine-slot tests sampled at 24 primes, asymptotic count audited by reading only.

Triage: METHOD-CX (§5; other results candidate-level only)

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

K is integral since `v≡S/E+Z/W mod p`. It is the determinant of m and the reflected center at w, with an integer translation if there is wrap. Precisely, translate `−I_w` by `(r_u+r_w−v)/p`. The gap of the initial endpoints in the required order, x minus the translated `−x_w`, is `(v−1/(4u)−1/(4w))/p>0`. Thus **strict interior overlap** is exactly

    Y_u+Y_w > 2v.                                                      (3)

There is no translation in this case by the range above, so `v=r_u+r_w` and `K=ℓ_u W+ℓ_w E`. This permits working just with the two exterior lists and their order. Overlap does not imply the BRIDGE (5) order: one interval can contain the other.

## 2. A signed shape forced well below half approaches

Assume (3). Orient with `E≥W`, and put `ρ=min(Y_u,Y_w)/v`. **Theorem.** Under either test

    ρ>4/5,       or      ρ>2/3 and χ(Q)=(Q/p)=−1,

we have a payment or the following exceptional configuration:

    K=1,   E=W+4d,    u=nE+d,    w=hW−d,
    J=2n+1,  J′=2h,   C=W+2d,  D=2d,
    vW=(4n+1)S+Z−1,   hZ−nS=vd,          n,h,d positive.              (4)

Here `χ(Q)=χ(q)` since `Qq=4pvt+1`. The exact partner of `P=A^u B^v A^w` is `A^S B^n A^(−1) B^h A^Z`, not positive. These are [THREE](THREE.md) §1's equations (at `3c0957305`) **without** its final condition `S−Z>2vd`, equivalently `Y_u>v`. In particular `h>n` is not being imposed. Configuration (4) never pays at its own candidate. THREE §2's size input `W>2(4n+1)d` is **not** available without `S−Z>2vd`; we use only the switch identity. The switch of THREE §2 under `d | (d,h)² Z` uses (4) only: indeed `(4hZ−1)w=ph+d`, and with `g=(d,h), a=d/g, b=h/g, f=w/g, B₀=g² Z/d`, one has `p=4B₀af−(a+f)/b` and denominators `B₀af,pbB₀a,pbB₀f`.

**Proof.** Introduce odd integers

    L=(4u K+W)/E,         M=(4w K+E)/W,      L,M≡1 (4).

Integrality follows from (2) modulo E and W, using `(S,E)=(Z,W)=1`. In particular

    vW=L S+Z−K,                 vE=M Z+S−K.                         (5)

If `K=0`, then `E=W` by integrality of L,M and `vE=S+Z`. If `M=1` and `K=−k<0`, then `E=W+4wk` and `vE=S+Z+k`. Both pay: `4uS=4w(Z−K)=p+E`, `vE=S+Z−K` imply `t=(u+w)/E`, `St=vw`, `(Z−K)t=vu` directly.

**Negative K.** Let `K=−k<0`. Then `L≤−k` since `4u>E≥W`. Thus `−L≥max(3,k)` by the parity class, and `Z=vW−L(S−1)−L−k≥3+3(S−1)=3S`. If `M=−j<0`, then `k=(E+jW)/(4w)<Z+j`, giving `vE<−(j−1)Z+S+j≤0` since `j≥3`. If `M≥5`, write `2Ck=iE−W` with i a positive odd integer, by `2C=2JE−4u`. Hence `2Ck≥E−W≥4wk` and

    Y_u/v=(p/C+2S)/(M Z+S+k)<(2Z+2S)/(5Z+S)≤1/2.

This leaves just the paid case above.

**Positive K.** Now `L>K` since `4u>E`. Set

    κ=2JK−L,       −b=2J′K−M,         2CK=κE+W,   2DK=E−bW.           (6)

Thus κ is odd, `1≤κ<2K` since `κE=2CK−W>−E` by `E≥W`, and `C<E`. In particular `m_u−(−m_w)=K/(EW)>1/(2CE)` so `−x_w<y_u`: these cases **never** pay at the candidate. Overlap (3) is exactly `W/(2C)+E/(2D)>K`, i.e. `κ b>−1`. Thus b is positive odd, `E>bW`. In fact `−y_w−m_u=b/(2DE)>1/(4uE)` since `4u>E>2D`, so at positive K the strict overlap is a proper containment `I_u⊂−I_w`. A useful divisibility is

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

For `K≥2`, use `C=W+(2K−1)D>W`:

    ρ≤Y_u/v < (2SJ−1)/((2(J−1)K+1)S+Z−K) ≤ 4/5.

For fixed S first set `Z=1` to maximize the last fraction, after which it decreases in J and K by cross multiplication. Its maximum is at `K=J=2,Z=1`. Except at `K=J=2` it is at most `2/3` (check `K=2,J=3` and `K=3,J=2` at `Z=1`). At `K=J=2` the sign is positive. In fact at every (8)

    χ(Q)=−(t|Q)=−(t|L)=−(K|L)                                       (11)

with Jacobi symbols: `pt≡−u mod Q`, `(u|Q)=1` by reciprocity and the supplement at two; use `Q≡−L mod 4t` (so `Q≡−L mod 8` when t even) and then (9), `L≡1 (4)`. Now `L=5` at the putative exception. This proves the theorem. With (3) we could even replace ρ by `Y_u/v`: all the exclusions bound this particular ratio.

## 3. Sharpness with genuine overlap

For each of `J=2,3` take `K=2`, `A₀=J−1`, `D=105 A₀`, `L=4A₀+1`. Take E arbitrarily large, `E≡−1 mod 840`, put `W=E−4D` and `u=(A₀E+D)/2`. With `Z=1` take

    S=(vW+1)/L,        p=4uS−E   prime,      w=(p+W)/4.

There are arbitrarily large such p in `1 mod 840`. Indeed `(L,W)=1`, so integrality uses one class of v modulo L, giving a progression for p of step `4uW`. The residues are `−E mod 4u`, `−2D mod W` (use `Lp=4u−LE mod W`); these are units since `(E,D)=(W,D)=1`. Also `(W,840)=1`. Writing `E=840m−1`, we have `4u=16 A₀(105m+13)`; thus `(4u,840)=8` and `p≡−E≡1 mod 8`, compatible with `p≡1 mod 840`. Apply Dirichlet.

For p sufficiently large with E fixed, `u,w` are in range and the asserted S,E,Z,W are their actual data. We have `vEW=2p+SW+ZE`, so the candidate congruence holds and `1≤v<p`. Put `J′=vD+A₀S`. Then `2w=J′W−D`, giving the required ceilings `J,J′` and `C=E−D`; thus (8) and strict overlap hold (`κ=3,b=1`). There is no payment at these candidates. As p tends to infinity first and E then tends to infinity,

    Y_u/v → 2J/L,        Y_w/v → ∞

in the iterated limit, by the formulas in §1. The two limiting ratios are `4/5` at positive sign and `2/3` at negative sign, respectively, by (11) (`L=5,9`). Neither family's candidates are in (4): already their centers give K=2, whereas (4) implies K=1 by (5) or direct substitution.

## 4. Without testing overlap: only one further obstruction

**Theorem.** Under either test of §2 but **without** (3), the only additional alternative is

    Y_u+Y_w=2v,     J,J′ odd,    C=D,      E+W=2KC.                   (12)

Here **both** ratios are tested, not the one-sided extension of §2. With `E≥W` the signed `2/3` test already forces payment if J is even (whatever J′); with opposite parities it gives the §2 dichotomy. In (12) the two y endpoints (with reflection and translation) are identical, called a tangency. A wrapped tangency needs `C=D=1` by the interval range in §1. Neither paid nor (4), it too has a simple partner test:

    L=2JK−1,  M=2J′K−1,   4t=4JJ′K−2J−2J′,   χ(Q)=−(K|L).

Indeed with `a=2JS−1`, `b′=2J′Z−1` we have `a+b′=2vC`. Equations (5) now give `Q=4tZ−L`, `q=4tS−M` and `LM=4Kt+1` by the calculation of (9), so (11) applies. In particular K is odd and a negative sign forces `K≡1 (4)`.

**Exclusion of a genuine gap.** Any `Y_u+Y_w≤2v` has `K≥W/(2C)+E/(2D)>0`. Thus (5)–(7) still hold algebraically, writing `λ=−b>0`; we have `κλ≥1`, with equality exactly at tangency. Equality implies `κ=λ=1`, giving (12) by (6) and the parities of L,M. There is no payment without (3), since the BRIDGE (5) order includes a strictly positive common subinterval.

Suppose `κλ>1`. Then `j=(κλ−1)/(2K)` is a positive integer by (7), and `κ,λ<2K` by (6), so both are odd and ≥3. The two inequalities `Y_u,Y_w>2v/3` give

    2a>κ b′−2jZ,             2b′>λ a−2jS,
    (κ−2jZ/b′)(λ−2jS/a) < 4.                                        (13)

For the first inequality expand `3a>2vC` by (5),(6); the second is symmetric. Both factors in the product exceed a third of their leading term. For instance `2jS/a<(κ/K)(S/a)λ`. If `J≥2`, use `S/a≤1/3` and `κ<2K`. If `J=1,S≥2`, use `S/a≤2/3` and `κ<K` by `L>K`. If `J=S=1`, then `Y_u=1/C>2v/3` gives `C=1`, `κ<2K/3` by (6). The same holds for the second end (`M>K`). Thus `κλ<36`.

Here is the small arithmetic check of (13). Sort `κ≤λ` just for the table, swapping J and J′ too if needed. Keep `K|(κλ−1)/2`, `2K>λ`. For either slot e use the least positive i with `2iK−e>K` and `2iK−e≡1 (4)`; discard K if impossible. Bound the respective `S/a` or `Z/b′` by `1/(2i−1)`, replacing 1 by `2/3` when `i=1` but `3e≥2K`, as above. The final column is the minimum product lower bound by those substitutions.

|`κ,λ`| surviving K | min |
|---|---|---|
|3,3|2,4|25/9|
|3,5|7|65/9|
|3,7|5,10|25/3|
|3,9|13|125/9|
|3,11|8,16|35/3|
|5,5|3|289/25|
|5,7|17|65/3|

At `κ=λ=3` restore `E≥W`. Since `2DK=E+3W≥4W`, `D<W` excludes `K=2`. At `K=4` we have `j=1`, `J′≥2` (otherwise `4w=(5W−E)/4≤W`). Thus `Z/b′≤1/3`, and (13) fails already if `S/a≤3/5`. This leaves `J=1,S=2` (S=1 excluded above). Then `3/C>2v/3` gives `C≤4`. Also `E>W` since `4u=(5E−W)/4>E`, and `3E+W=8C≤32`. Hence `E=7,W=3`, giving `p=9`. This proves the exclusion.

## 5. Tangencies can approach one at negative sign, with no rescue on any contact denominator

Without the sign there is a trivial wrapped tangency `u=w=1`, `v=(p+1)/2`, `Y_u=Y_w=v` at every p. Here is a different phenomenon at distinct exterior labels, with negative sign and no wrap.

**Theorem.** At arbitrarily large ★-soluble primes `p≡1 (840)` there are candidates satisfying (12) with `χ(Q)=−1`, `v→∞` and `ρ→1`. The center denominators E,W and the common half-denominator C tend to infinity. **No solution at all** contains **any** of the following nine denominators, even changing the type, and allowing arbitrary factorizations:

    X_k=(p+k)/4,       pY*_k=p(pk+1)/4,       pB_k=p(k+1)/4,
                         k∈{C,E,W}.                                 (14)

These are the three faces tested in [CROSS](../z121/CROSS.md) §2. Here the actual interval orders and all these obstructions are imposed simultaneously. In particular one may approach any fixed fraction below half of the candidate run at *both* ends (via BRIDGE (7)), with no direct exit at these levels.

**Construction.** Take arbitrarily large C satisfying

    C≡23 (32),    1155|C,     g=(9C+1)/16 prime.

This is possible by Dirichlet: g is odd and a unit at every odd prime of the step `2·9·1155`. Put

    E=(11C+1)/2,     W=(9C−1)/2=8g−1,     u=4g.

Both E and W are 7 mod 8, coprime to 1155 and to each other (`9E−11W=10`). Require

    p≡1 (840),     p≡−1 (11),     p≡−E (4u),     p≡W−2C (4W).        (15)

These give a reduced progression modulo `M₀=lcm(9240,4u,4W)≍C²`: `2u=W+1`, `22u=9E+1`, `(W,C)=1` and the dyadic residues agree on the overlaps. The second prescription gives ★ from `p=11·((p+1)/11)−1`. Let `X=exp(C^(1/24))`. There are `≫X/(M₀ log X)` primes in this progression in `(X,2X]` by Siegel–Walfisz.

Write `S=(p+E)/(4u)`, `Z=1`, `w=(p+W)/4`. The ceilings S,Z are correct since `4u=2(E−C)>E` and `4w>W`. The second J index `J′=(2w+C)/W` is odd by (15); `J=1` and `D=C` follow from `2u=E−C`, `0<C<W`. With `a=2S−1`, `b′=2J′−1` we have

    p=aE−2CS=b′W−2C,     E+W=10C.

Thus `a+b′≡0 mod 2C` since `(E,2C)=1`. Take `v=(a+b′)/(2C)`, tending to infinity with `v≍p/C²<p`. Then `vEW=5p+SW+E` by the preceding identities, so the candidate congruence holds and `K=5`. This gives (12), with `L=9` and negative sign. There is no wrap: an integer translate meeting at the far endpoints would require both at the boundary `±1/2` by §1, impossible for `C>1`. Finally `a/b′∼W/(2u)→1`, proving the claim about ρ.

**Deleting (14).** The following details use the harmonic count of CROSS §3 with different forced and free factors. The exact test for a completion at any of the three slots is opposite divisors modulo k of `pX_k, Y*_k, pB_k`, respectively. Indeed the residual is `k/N` with N that budget, coprime to k. Factoring `(ky−N)(kz−N)=N²` gives the ratio of two divisors of N congruent to `−1`, and conversely. In `pX_k,pB_k` allow the p-factor on neither side or on the first, by swapping. In `pB_k` a hit needs that factor by size. At `k=C,E` prescribing p in any one residue class modulo k costs `O((X/M₀)/C)` integers since `(k,M₀)=O(1)`; there are `C^{o(1)}` divisor ratios of `B_k`. At W one would need a ratio congruent to `−p≡2/9 mod W`; as `B_W=2g`, `g≡1/8 mod W`, all ratios have bounded rational dyadic representatives, none equal to `2/9` for large W.

For the other six slots put `P=X/M₀`. For `X_E,X_C` separate a fixed factor F, leaving R:

    X_E=4g·S,    X_C=2g·(2S−1),    X_W=1·w.

For the three inverse slots take `R=Y*_k` directly. In each case R on (15) is a progression of step T with `R≍PT`, `T≪C³` and `(R,T)=O(1)`.

* For the first two additive slots this uses `S≡4/9, 2S−1≡−1/9 mod W` from (15); T divides a constant times W. For w it uses `w≡−1/18 mod W` and `4w≡W−E=−C−1≡−8/9 mod g`.
* For the inverse slots the step is `k M₀/4`. The budget is prime to k. Modulo g we have `p≡1/9` and `C,E,W≡−1/9,−1/9,−1`, respectively, so `pk+1` is a unit. Modulo W use `p≡−2/9`, `C,E≡1/9,10/9`; at worst a fixed factor of 79 or 61 remains. All rational congruences use denominators coprime to the indicated modulus.

Write `R=xyz`, assigning prime copies to the two sides of the ratio and the unused copies, respectively. All are units modulo k. After fixing the two smaller factors d,e, the largest one is in one class modulo `T/(T,de)` and `(T,de)=O(1)`. It ranges on scale `PT/(de)≫X^{1/3−o(1)}`, so even imposing one further class modulo k costs no rounding loss. This gives `O(P/(de))` choices; when `(T,k)=O(1)` a prescribed extra class costs `O(P/(kde))`.

At `X_E,X_C`, the separated F contributes a ratio α of divisors, represented modulo k by one of boundedly many **fixed positive rationals** since `g≡1/88 mod E`, `g≡1/16 mod C` and g is prime. Likewise F itself has a fixed positive representative. The tests modulo k are

    α x+y≡0,     or     4Fα x²z+1≡0

by `p≡4FR`. If the largest variable occurs, there are `C^{o(1)}` possible classes for it (unit square roots at odd k or a linear equation), and `(T,k)=O(1)` in these two cases. The count is `≪P C^{−1+o(1)}log² X`. Otherwise keep the indicated condition on the smaller two variables.

At every inverse slot use `4xyz≡1 mod k`. According as the largest variable is z, y or x, the required `x+y≡0` gives a condition just on the two smaller factors:

    x+y≡0,       4x²z+1≡0,       4y²z+1≡0.

Likewise at `X_W` use `xyz≡−1/18` and `p≡−2/9 mod W`, obtaining the rows

    x+y≡0,       18x²z−1≡0,      18y²z−1≡0;
    9y−2x≡0,     4x²z+1≡0,       81y²z+1≡0.

The integer `9y−2x` cannot vanish since `3∤w` by (15).

In every remaining two-small-factor congruence the cleared integer is nonzero and of size `≪max(d,e)^3`. Thus `max(d,e)≫C^{1/3}`. Given the lesser factor, the other is in `C^{o(1)}` classes modulo k. The harmonic cost for it is `≪C^{o(1)}(C^{−1/3}+(log X)/C)`, by summing a progression. The lesser costs `O(log X)`. All the deletions together therefore cost at most `P C^{−1/3+o(1)} log² X=o(P/log X)` integers. This proves the simultaneous misses at some of the primes counted above.

## 6. What remains to force

Two tests for a further attack, neither a supply claim:

* **First mediant, no width hypothesis.** Seek an unshifted center `m_u` inside `−I_w` with `E≤W+2D`. Then it is either `−m_w` (payment) or the mediant of `−m_w,−y_w` (case (4); THREE's §2 switch test applies, with payment by that test iff `d|(d,h)²Z`, **not** automatic). Indeed `2D<4w`: if `J′=1` use `W<4w`, otherwise `D<W≤2w`. The Farey bound leaves just these two points; equality in the denominator bound on a Farey edge requires the mediant by unimodularity. The order fixes `v=r_u+r_w` in `1,…,p−1` since `x_u>m_u>−x_w`. In the second case `E=W+2D`, `K=1`; the intervals have strict overlap and (6) gives `b=1`. Conversely (4) gives `K=b=1`, `E=W+2D=W+4d`, strict overlap by (6), and `m_u=−m_w+1/(EW)` by (2), exactly that first mediant. This search needs no arm on the u side. The parity `D` odd excludes the mediant, since `E,W≡3 (4)`.
* **Transpose the same Farey numerators before choosing the smallest centers.** At `p≡1 (24)` take the *positive* inverse `H₊=[−1/p] mod 4u` and `F=(EH₊−1)/(4u)`. The unshifted center modulo one is `F/E` by (1); give that label the second center `F/H₊` too. Opposite second centers mod one give Type I: by reduction they have the same `H₊=k`; the identity `4uF≡−1 mod k` then forces the two indices to sum to zero modulo k, and they both divide `(pk+1)/4`. This pays the inverse face `pY*_k` at `k=H₊` (not a restriction to §5's three labels). Also, at **any** negative `χ(u)` a label with `F≤3` pays Type I by itself. Indeed `χ(u)=(u|E)` by reciprocity (if u even then `E≡7 (8)`), so `(F|E)=1`. For `F=2` this requires `E≡7 (8)`, for `F=3` it requires `E≡11 (12)`. In either case `F|X_E=uS`. Hence `R=uF` divides `X_E²`, and `4R≡−1 mod E`. Thus `pR/X_E≡−1 mod E` is an available divisor ratio of `pX_E`, with the p-factor on one side only. The same proof works for `F=1` or more generally `F|uS²`. Compare [MIRROR](../z111/MIRROR.md) §18's determinant D at modulus `4u` and [SWITCH](../z121/SWITCH.md) §2's opposite-core test. No bound `F≤3` has been established here.

A potential next step is to track the two reduced center lists jointly when passing to the first opposite-color descendant of a Farey edge: order by denominator in the first, and test a collision in the second **before** continuing to descendants with higher denominator. This would require using the actual residues of p, not arbitrary marked vertices of the tessellation. What is missing even for the first layout alone is a way to force shallow enough nesting or an endpoint hit somewhere at that p. Tangency, even with sign and both end ratios arbitrarily close to one, is insufficient for the indicated local tests.
