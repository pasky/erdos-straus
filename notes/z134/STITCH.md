# STITCH — two large cofactors anywhere across the last triple

## §0

Result: Two large parts of shifted integers can enter the **whole denominator lcm** of a payment only at one of the explicit joins in §2. Distinct shifts with a common prime in their reduced numerators forbid all these joins. In particular two distinct same-debt HUB shifts `p+dᵢc²` cannot both keep their uncredited factors anywhere across an ES triple, even allowing a power-sized loss, either type, no credit constraint and no retained slot.

Label: PROVED elementary, §4's examples also relative to CRT, Dirichlet and [CHARGE](../z129/CHARGE.md) §3. The application in §3 is pointwise given the displayed sizes; the optional supply of *unpaid* pairs is relative to [PAIR](../z133/PAIR.md) §5 and its §0 inputs (including Dirichlet GRH and Hughes as adapted, unrefereed). No distribution theorem for payments.

Scope: Prescribed sufficiently large primes `1 mod 4`. The bound is on the part of a **product** carried into an lcm, not a ban on all uses of two factorizations. A Type I payment can actually join different coprime debts (§4); there p is selected last. No mechanism forcing such a pair at given p. No ES conclusion, effective onset or priority claim.

Review: none

Triage: BARRIER-SCOPED (cofactor recycling; compare [CROSS](../z133/CROSS.md) §2 and [RELABEL](../z133/RELABEL.md) §§1–3).

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|At an accepted Type I direct level q the sign `(F/p)=−1` is necessary (§1). The upper bound is not a positivity argument.|
|F2 numerator eight|The joins use `4X=p+q`, and §4 takes `4F=st` without requiring `8F=st`. No inference at 131 or 241 for numerator eight.|
|F3 composites|Primality in the split and unit tests. No assertion for 4545.|
|F4 restricted|Neither type, ★, López nor any field is presumed universal, including at 409, 2521 or 3361.|

**Comparison.** CROSS bounds overlap of one uncredited factor with the direct denominator of Type I. [FREESLOT](../z133/FREESLOT.md) §§2,4 and RELABEL study reuse on **labels**. [DIFFERENCE](../z133/DIFFERENCE.md) §§1–3 and PAIR §7 test particular combinations of two arrivals. Here no combination rule is imposed: even inventing three new denominators and freely placing the two factors prime by prime is subject to the same test. The price is requiring *both* large parts. We do not infer a class hit from signs, average over p to force an exit, or exclude near-squares.

## 1. Payment and retention before estimating anything

Fix a prime `p≡1 (4)`. Use positive integers and any direct `0<q<p`, `q≡3 (4)`, writing

    X=(p+q)/4=F i b,      Z=z²,      (b,z)=1.

Allow a lift of debt z with root `i z`, credit `Fi`. The exit is **z=1** in either row:

    II: q j=b+i Z       →     X, p F i j, p F b j/Z,
    I:  q j=b+p i Z     →     X, p F i j,   F b j/Z.                 (1)

These are the three denominators by substitution. With z=1 the two rows exhaust ordinary ES here. Indeed the smallest denominator is `<p`, so clearing denominators shows one or two p-multiples. With two, the p-free denominator X satisfies `p/4<X<p/2` by the equation. With one p-multiple `pD` we have `4D=pL+1` for an integer `L≡3 (4)` by reduction at p. The smaller p-free X then satisfies `p/4<X≤2D/L<p/2+1/2` and is strictly below `p/2` by integrality. The two remaining terms split `q/(p X)`; reducing the ratio of their denominators to coprime legs gives product dividing `p X` and sum divisible by q. Separate the p factor when present to get (1), as in [ROUTE](../z133/ROUTE.md) §1. In I, `q|1+4F i² Z` by multiplication by `4Fi`, so `(F/q)=−1` in Jacobi notation. Every prime of F has the same symbol at q as at p by `p≡−q mod 4F` and reciprocity, also at two since even F gives `−q≡p mod 8`. This explains F1.

Write `M=Xj`. The lcm of all the denominators at payment divides `pM`, also true of the *numerators* of the three denominators reduced as rationals at general z. We allow all of M. No credit requirement or prescription of old slots is involved.

Take two shifts `s=B₁/A₁`, `t=B₂/A₂` in lowest terms, `s≠t`, and put

    P=(A₁p+B₁)(A₂p+B₂)=D p²+S p+R,      H=(P,M),    C=P/H.         (2)

Thus `D=A₁A₂`, `S/D=s+t`, `R/D=st`. In our ranges `p∤P`. If `Vᵢ|(Aᵢp+Bᵢ)` then the **lcm** of the parts of `V₁,V₂` present in the new denominator lcm divides H. If the parts must be available with their joint multiplicities, their product divides H instead. We study large H, not large pairwise overlaps with any preassigned slot.

## 2. A two-shift test at one p

Suppose `Aᵢ=p^o(1)`, `Bᵢ≤p^{sᵢ+o(1)}`, `z≤p^{δ+o(1)}` with fixed

    .10≤sᵢ≤.20,     σ=s₁+s₂,     0≤δ≤.05,
    0<γ≤.20,        γ+σ+2δ≤.50.

Upper exponents only: small constants are allowed. For every fixed `ε>0`, at sufficiently large p, if

    H ≥ p^{2−γ+ε},                                                     (3)

then the following alternatives are necessary. Interchange s,t freely.

* **II:** `s=q` and `t=q+4F i² Z` or `t=q+4F b²/Z`.
* **I:** either `L=(p+s+t)/(st)` where `L=(1+4F i² Z)/q`, or one of

      q=s,      4F b²= Z t(s−t),
      q=s+t,    4F b²= Z st.                                        (4)

In particular if `(B₁,B₂)>1` then `H≤p^{2−γ+o(1)}`. A common prime ℓ divides both reduced numerators and neither denominator. In II it would divide q as well as `Fi` or `Fb`, impossible by `(q,X)=1`. In I the L alternative would give `R L=Dp+S`, impossible mod ℓ. Either row of (4) gives `ℓ|q,4F b²`; yet `q|p² Z+4F b²` and `(q,pZ)=1` by (1).

**Exact exits.** At `z=1` these short lists can be tested without assuming a solution. In II take `q=s`, `t−s=4F i²`, `4Fi|p+q`, `q|p+4F i²`. In I (4) require `4F b|p+q`, `q|p²+4F b²`. In both keep q direct and the parameters integral, and use (1): in II multiply `b+i` by `4Fi`, in I multiply `b+p i` by `4F b`, both units at q. In the other I case require L a positive integer `3 mod 4`, `ij | (pL+1)/4`, `L|i+j`; then `F=(pL+1)/(4ij)`, `b=(i+j)/L` give (1) with `q=4F i b−p` (order i,j to make X smaller). These are classical split tests; check retention separately if desired. Neither a large uncredited cofactor alone nor this reduction supplies the necessary divisors.

### Proof in II

Write `g=γ−ε/2` (we can decrease ε). Then `C≤p^g` and `Hᵢ=(H,Aᵢp+Bᵢ)≥p^{1−g}` eventually by (2)–(3). Since `j≥H/X`, with `u=min(i,b)` we get

    F u q ≤ (1+Z) X/j ≤ p^{g+2δ+o(1)}.

Multiplying the first row of (1) by `4Fu` gives

    4Fu q j = W(p+q)+N,     (W,N)=(1,4F i² Z) if u=i,
                                      (Z,4F b²) if u=b.

Thus each `Hᵢ` divides

    (Aᵢq−Bᵢ) [ W(Aᵢq−Bᵢ) + Aᵢ N ]                                  (5)

by multiplying by `4X=p+q`. The absolute value is at most

    p^o(1) Z [ (q+p^{sᵢ})² + (q+p^{sᵢ})(F u)² ].

The first term costs exponent `≤.70+o(1)`. For the second use `q≥1` and the bound on `F u q`: the exponent is at most `sᵢ+2g+6δ+o(1)<1−g`, since `sᵢ≤σ−.10` and `3γ+6δ≤1.5−3σ`. Hence (5) vanishes in both rows. As the shifts differ, one is q and the other `q+N/W`.

### Proof in I

Here the same j can be much larger. Instead use all of

    4M=b(pL+1),      i Z+j=b L,       4F b² q L=Z(p+q)²+4F b²,       (6)

by (1). Set `T=4M/H`; then `P T=C b(p L+1)` and

    a=(R T−C b)/p ∈ ℤ,        a P=C b(R L−Dp−S).                   (7)

The second equality follows by eliminating T. At `a=0` we have the L alternative.

If `a<0`, then `C b≥p`, so `Fi<p^g` and `q L≤p^{2g+2δ+o(1)}`. Since `H|4M` and `b|X`, each `Hᵢ` divides

    (Aᵢq−Bᵢ)(Aᵢ−Bᵢ L).

This costs exponent at most `2sᵢ+2g+2δ+o(1)<1−g`, using `2sᵢ−σ≤.10` and `2γ≤.40`. Both products must vanish. With a common prime in the B's this is impossible, since `Aᵢ=Bᵢ L` cannot hold and `q=s=t` is excluded. Without a common prime the remaining possibility is one shift q and the other `1/L`.

Suppose `a>0`, set `E=4F b²`, `J=C R Z`. By (6)–(7),

    4F b q a P = J (p+q)² + C E [R−q(Dp+S)].                         (8)

The bracket is negative; hence `4F b q a≪J` and `b,q≪J≤p^{.5−ε/2+o(1)}`. The leading terms now have to agree **exactly**:

    K=4D F b q a−J=0.

Indeed `K P=J[(2Dq−S)p+Dq²−R]+D C E[R−q(Dp+S)]`. Since `E q≪J b`, one has `|K|≪p^{o(1)} J(q+p^.20+b)/p=o(1)` (use `C E q=C·4F b q·b` with the sharper `4F b q≪J/C` if available). We detail this estimate below.

With `K=0`, (8) gives

    D E [q(Dp+S)−R] = R Z [(2Dq−S)p+Dq²−R].                        (9)

Positivity forces `S≪D q`, so `R≤S²/(4D)≪D q²`. Also `q≤p^{o(1)} max(p^.20,C√(RZ))`: if `q>2S/D` then (9) gives `E≫R Z/D`, and `4F b≥2√E` in (8) gives the bound. Finally

    D² E q−R Z(2Dq−S)
        = R Z (Dq−S)(Dq²−S q+R) / [q(Dp+S)−R].                      (10)

The right side is `≪p^{o(1)} R Z q²/p=o(1)` by `σ+2δ+2g+σ+2δ<1` and `σ+2δ≤.50`. The left side is integral. Thus `q=s+t` or `q=s,t`; substitution gives (4). ∎
