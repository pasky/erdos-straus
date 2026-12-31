# CUBE — closing the exchanges and changing the divisor at the same square shift

## §0

Result: The two single-root exchanges close in the eight-term G₂ Y-system; changing the divisor at fixed C has an exact additive payment test, very few choices at `C ≫ p²`, and a no-repair range even inside the sharp interval for paid C.

Label: PROVED elementary (including reciprocity) except for Dirichlet for progressions, Siegel for the two-state bound, Roth for the no-repair bounds, fixed-AP PNT and Linnik for §6. Internal, no priority claim.

Scope: At a prescribed prime this tests **all** `k|T³` at the chosen C, and payment by the corresponding oriented word itself. Not exclusion of a different C, other words at the Y label, or other routes to ES. Neither a universal integral Y root nor ES is proved.

Review: none.

Triage: BARRIER-SCOPED. STATUS delta: none.

**Exit first.** For a prime `p≡1 (4)` use positive integers

    C≡3 mod 4,   (p,C)=1,   T=(p²+C)/4,   k|T³,   C|p³+4k.         (1)

By [BILATERAL](BILATERAL.md) §1 this is exactly supply of one integral root on Y (rational reserve allowed), not necessarily paid. To force a paying choice it suffices, and at that C is necessary, to get

    C = p d + 4z,           d|T,           z|(T/d)².                 (2)

This is *not* needed just to get (1). In particular arbitrarily many genuine asymmetric hits can coexist without (2). The question of changing k is substantive: at `p=3361, C=588279, T=2971150`, both `k=875` and `k=16T³/7062848` work (the second is interpreted by the formulas in §1); see §3 for the exact check and a payment. We will not assume a covering by such coincidences.

The director and JUNCTION communicated the two `4F+1,16g+1` projections; the director also found both Vieta relations independently. I give the cyclic form, the arithmetic guard and what *other* k can accomplish. Compare [HPARITY](../z116/HPARITY.md) §2 for rank-one four-term rectangles with a **different** distribution of p.

## 1. The four labels are one cycle

Put

    K=4k,    K′=16T³/k,    B=(p³+K′)/C,    B′=(p³+K)/C,
    R=(B+B′+3p)/C,         x=(p+B)/4,      x′=(p+B′)/4,
    N=(1+pR)/4.

Indeed `K K′=(p²+C)³` gives the second congruence by inversion; both B's are `3 mod 4` and prime to p. Directly

    RC=B+B′+3p,                BB′=p³R+C+3p².                        (3)

Thus `CR,p³R` integral imply R integral, then `R≡3 mod 4`. In particular

    C²R = K+K′+2p³+3Cp.                                              (4)

**Closure.** Put `(Y₀,Y₁,Y₂,Y₃)=(pR,B/p,C/p²,B′/p)` with cyclic indices and `Z_i=Y_{i−1}Y_i−1`. Then `Y_i Y_{i+2}=Y_{i−1}+Y_{i+1}+3` and

    Y_{i−1}Y_i=1+Z_i,          Z_i Z_{i+1}=(1+Y_i)³.                (5)

For the latter expand the product and substitute the former twice. These are the rank-two G₂ Y-system relations; no periodicity theorem is needed. The entries are positive (`Z₂,Z₃` by construction, `Z₁,Z₀` by the products). Given any consecutive two in `…,Z_i,Y_i,Z_{i+1},Y_{i+1},…`, (5) determines its neighbors in both directions. Thus even without checking which intermediate orientations are legal, iterated exchanges in (5) cannot escape this eight-term list.

In particular

    (Z₀,Z₁,Z₂,Z₃)=(16g,4F,K′/p³,K/p³),     Fg=N³,
    F=(BR−1)/4,        g=(B′R−1)/16,          F K′=16x³.

Integrality of g will follow below. One also has

    NT=xx′,               4=1/N+p/x+p/x′+p²/T.                    (6)

Indeed `(1+Y₀)(1+Y₂)=(1+Y₁)(1+Y₃)=Σ(1+Y_i)` by (3). In [BILATERAL](BILATERAL.md) §1's orientation `w+1=RCT/(pT+k)=RT/x′=Rx/N`, hence **`w=F/N`**, the inverse of `N/F` if the other orientation is used.

## 2. Primitive directions and the dyadic guard

Normalize the rank-one rectangle (6):

    N=λac,   x=λbc,   x′=λad,   T=λbd,   (a,b)=(c,d)=1.

This is unique by reducing the ratios `x/N=b/a, x′/N=d/c` (or dividing each column by its gcd). All five factors are p-units by §1. Equation (6) becomes

    4λabcd=(b+pa)(d+pc).

Since `(b+pa,ab)=(d+pc,cd)=1`, there are positive integers e,h with

    d+pc=eab,          b+pa=hcd,           eh=4λ.                     (7)

Also `(eab,cd)=(hcd,ab)=1`. By substitution in (3) and (7),

    BR−1=eh²c³,         B′R−1=e²h a³,
    BC−p³=e²h b³,       B′C−p³=eh²d³.                              (8)

For example `BR−1=4(xR−N)` and `bR=a+h c²` by (7); `d B=e b²+p²c` and `d+pc=eab` give the third identity by expanding `BC−p³`. Interchange the two directions for the others.

Thus `k=λh d³, T³/k=λ e b³/4, F=λh c³, g=λ e a³/4`. The divisibility guard on k is **`4|λe`**: if b is odd this follows immediately, while for b even we have c,d odd, h odd, so `4|e`. In particular g is integral. Conversely, primitive p-unit data as in (7) with `4|λe` give (1) with these formulas: `pR=4λac−1` is divisible by p by (7), and `(6)` implies positivity of `B,B′,C` (each term strictly less than 4). Then (8) applies. In particular swapping the two directions preserves the unguarded rectangle but need not preserve the oriented hit.

Since `F|N³`, the reduced numerator of `w=F/N` divides `N²` and its denominator divides N. The word pays iff **`F|N²`**, directly by valuations. In (7) this is `4c|e a²`, i.e.

    c=1 and 4|e.                                                      (9)

Indeed c is coprime to `ea`, and if a is even then c,d,h are odd. Likewise `k|T²` iff `d=1 and 4|e`, a different condition. A payment gives denominators `pN, x, N(1+1/w)/R` for `4/p`; writing `e=4D`, the three are `pDha, Dhb, Dab`.

**Proof of (2).** With (9), write `z=D b²`. Then

    d=4Dab−p,   hd=pa+b,    T=D b(pa+b),    C=p d+4z.

Here `z|(T/d)²`. Conversely (2) forces `d≡3 mod 4`; with `X=(p+d)/4` we have `T=pX+z`, hence `z|X²` as `(z,p)=1`. Write `X=Dab, z=Db²` using `a/b=X/z` in lowest terms (if `j=(X,z)` then `b|j` and `D=j/b`). Now `T=D b(pa+b)` and `(d,X)=1` imply `d|pa+b`. Take `c=1, e=4D, h=(pa+b)/d`. All are p-units because `p∤T X`. This gives the guarded rectangle and (9). ∎

The payment is Type I. There is no gain in first forcing all of (2) by assumption; its use below is to exclude repairs at (1), including changes of R.

## 3. Sharp scale of C at payment

Every prime of T has Jacobi + at C by `−C≡p²` there and reciprocity (if T is even then `C≡7 mod 8`). Hence (1) gives `(p/C)=(C/p)=−1`. At (9), `C≡4D b² mod p`, so `D≥ℓ`, the least nonresidue at p. Put

    B=4Dhb−p,        Bd=p²+4z,             b=p(a+h)/(4Dah−1).       (10)

These follow from (7). For the six hard classes, `ℓ≥11`, we have the sharp bounds

    3p+44 ≤ 3p+4ℓ ≤ C ≤ p³/3+(p+3)³/132 = (15/44+o(1))p³.           (11)

The lower bound follows from (2). For the upper use `C=p³/B+4z(1+p/B)`. If `B=3`, then `4z=(p+3)²/(4D h²)≤(p+3)²/44`; otherwise `B≥7` and (10) gives `b≤2p/(4D−1)`, so `4z≤176p²/1849`. This last bound gives less than the displayed upper bound. Both outer bounds are attained for every prime `p≡1 mod 840, p≡8 mod 11`: put `v=(p+3)/44≡2 mod 3`. For the lower take `(D,a,b,d,h)=(11,v,1,3,(pv+1)/3)`; for the upper `(11,(p+v)/3,v,4Dab−p,1)` with the d entry evaluated after the others. Both satisfy (7),(9), with coprimality since `(p,v)=1`. Dirichlet gives infinitude.

For the opening example, `d=175,z=26`, so `D=26,b=1,a=34,h=653`; `K′=16D² h=7062848`. The two hits have `min(K,K′)=3500,7062848` respectively. The former cannot itself pay since a paid hit satisfies

    K=4D d(hd)² ≥ 12ℓ p²,        K′=16D² h b³=16z x > 4ℓ p.           (12)

All checks use only substitution; 3361 is prime by trial division through 57. Thus the same-C switch can genuinely rescue a word.
