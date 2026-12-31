# CUBE — closing the exchanges and changing the divisor at the same square shift

## §0

Result: The G₂ cycle closes; for each fixed `δ,ε>0` and all sufficiently large primes `p≡1 (4)`, each `C≥δp²` has ≤2 states (≤4 values of k), each `C≥(1/(∛12−1)+ε)p²` has ≤1 (≤2 k), and if the former C supports payment then every hit there has `min(4k,16T³/k) ≫_δ √(pℓ)`.

Label: PROVED (rel. Elsholtz–Tao Prop. 2.3 for Type I, Dirichlet, fixed-AP PNT, Linnik, Siegel's integral-point theorem, Roth). The §4 two-state threshold `p₀(δ)` and §5 implied constants are ineffective here. Internal, no priority claim.

Scope: At a prescribed prime this tests **all** `k|T³` at the chosen C, and payment by the corresponding oriented word itself. Not exclusion of a different C, other words at the Y label, or other routes to ES. Neither a universal integral Y root nor ES is proved.

Review: Cross-lab [Opus A](../../data/z136/xreview/REVIEW_CUBE_OPUS.md) `9178777cc` and [Opus B](../../data/z136/xreview/REVIEW_CUBE_OPUSB.md) `a8877fc8d`, both ACCEPT-WITH-FIXES on `1746c2ec6`. A checked §§0–6 by hand, B §§1–6 (cycle algebra, not provenance of the moves); both checked Siegel and Roth steps, symbolically verified §4 relabelling and independently replayed §§1–3 on 381 hits each at `p=5,13,17,29,37,41` (A: `3≤C<p³//2+p²`, B: `C≤min(p³,30000)`, all eligible C and k). Both replayed 3361, §3 attainment (A two primes, B four), §6 first family (A three primes, B six, including complete k tests there), and §6 CRT examples (A J=2, B J=3). See A's appendix for scripts and B §1 for coverage. No priority or explicit threshold audit; these edits not separately reviewed.

Triage: BARRIER-SCOPED. STATUS delta: none.

**Exit first.** For a prime `p≡1 (4)` use positive integers

    C≡3 mod 4,   (p,C)=1,   T=(p²+C)/4,   k|T³,   C|p³+4k.         (1)

By [BILATERAL](BILATERAL.md) §1 this is exactly supply of one integral root on Y (rational reserve allowed), not necessarily paid. To force a paying choice it suffices, and at that C is necessary, to get

    C = p d + 4z,           d|T,           z|(T/d)².                 (2)

This is *not* needed just to get (1). In particular arbitrarily many genuinely asymmetric hits can coexist without (2). Separately, changing k can matter: at `p=3361, C=588279, T=2971150`, both `k=875` (divides `T²`, not genuinely asymmetric) and `k=16T³/7062848` work; see §3 for the exact check and a payment. We will not assume a covering by such coincidences.

The director and JUNCTION communicated the two `4F+1,16g+1` projections; the director also found both Vieta relations independently. I give the cyclic form, the arithmetic guard and what *other* k can accomplish. Compare [HPARITY](../z116/HPARITY.md) §2 for rank-one four-term rectangles with a **different** distribution of p.

## 1. The four labels are one cycle

Put

    K=4k,    K′=16T³/k,    B=(p³+K′)/C,    B′=(p³+K)/C,
    R=(B+B′+3p)/C,         x=(p+B)/4,      x′=(p+B′)/4,
    N=(1+pR)/4.

Indeed `K K′=(p²+C)³` gives `K′≡−p³ mod C` by inversion; both B's are `3 mod 4` and prime to p. Directly

    RC=B+B′+3p,                BB′=p³R+C+3p².                        (3)

Thus `CR,p³R` integral imply R integral, then `R≡3 mod 4`. In particular

    C²R = K+K′+2p³+3Cp.                                              (4)

**Closure.** Put `(Y₀,Y₁,Y₂,Y₃)=(pR,B/p,C/p²,B′/p)` with cyclic indices and `Z_i=Y_{i−1}Y_i−1`. Then `Y_i Y_{i+2}=Y_{i−1}+Y_{i+1}+3` and

    Y_{i−1}Y_i=1+Z_i,          Z_i Z_{i+1}=(1+Y_i)³.                (5)

For the latter expand the product and substitute the former twice. These are the rank-two G₂ Y-system relations; no periodicity theorem is needed. The entries are positive (`Z₂,Z₃` by construction, `Z₁,Z₀` by the products). Given any consecutive two in `…,Z_i,Y_i,Z_{i+1},Y_{i+1},…`, (5) determines its neighbors in both directions. Thus even without checking which intermediate orientations are legal, iterated exchanges in (5) cannot escape this eight-term list. Only `Y₂` has p-valuation `−2`, so a new reading at the same prime must keep C and can at most interchange K and K′. This reversal gives an eligible `k′=4T³/k` exactly when `4|k`.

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

Thus `k=λh d³, T³/k=λ e b³/4, F=λh c³, g=λ e a³/4`. The divisibility guard is **`k|T³ ⇔ 4|λe b³ ⇔ 4|λe`**: for b even we have c,d odd, h odd, so `4|e` is forced. In particular g is integral. Conversely, primitive p-unit data as in (7) with `4|λe` give (1) with these formulas: `pR=4λac−1` is divisible by p by (7), and `(6)` implies positivity of `B,B′,C` (each term strictly less than 4). Then (8) applies. In particular swapping the two directions preserves the unguarded rectangle but need not preserve the oriented hit.

Since `F|N³`, the reduced numerator of `w=F/N` divides `N²` and its denominator divides N. The word pays iff **`F|N²`**, directly by valuations. In (7) this is `4c|e a²`, i.e.

    c=1 and 4|e.                                                      (9)

Indeed c is coprime to `ea`, and if a is even then c,d,h are odd. Likewise `k|T²` iff `d=1 and 4|e`, a different condition. A payment gives denominators `pN, x, N(1+1/w)/R` for `4/p`; writing `e=4D`, the three are `pDha, Dhb, Dab`.

**Proof of (2).** With (9), write `z=D b²`. Then

    d=4Dab−p,   hd=pa+b,    T=D b(pa+b),    C=p d+4z.

Here `z|(T/d)²`. Conversely (2) forces `d≡3 mod 4`; with `X=(p+d)/4` we have `T=pX+z`, hence `z|X²` as `(z,p)=1`. Write `X=Dab, z=Db²` using `a/b=X/z` in lowest terms (if `j=(X,z)` then `b|j` and `D=j/b`). Now `T=D b(pa+b)` and `(d,X)=1` imply `d|pa+b`. Take `c=1, e=4D, h=(pa+b)/d`. All are p-units because `p∤T X`. This gives the guarded rectangle and (9). ∎

**Some C supports payment iff p has a Type I solution.** The paid triple has exactly one p-multiple. Conversely, [Elsholtz–Tao, Prop. 2.3](../../sources/elsholtz-tao-1107.1010.pdf) (also [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §2 Thm 1(I)) supplies `4Dabh=p(a+h)+b` with `p∤b` (their `(a,b,c,d)` is our `(a,h,b,D)`). Reducing mod p gives `p∤Dah`. Set `d=4Dab−p`, positive since `hd=pa+b`. Then `C=pd+4Db²` is `3 mod 4` and prime to p, and `T=Db(pa+b)=Dbhd` gives (2) with `z=Db²`. No pairwise coprimality is needed for this implication. Thus (2) at a specified C tests one part of the Type I parametrization, not a weaker global existence problem.

## 3. Sharp scale of C at payment

Every prime of T has Jacobi + at C by `−C≡p²` there and reciprocity (if T is even then `C≡7 mod 8`). Hence (1) gives `(p/C)=(C/p)=−1`. At (9), `C≡4D b² mod p`, so `D≥ℓ`, the least nonresidue at p. Put

    B=4Dhb−p,        Bd=p²+4z,             b=p(a+h)/(4Dah−1).       (10)

These follow from (7). The bounds below hold on all six hard classes (`ℓ≥11`); sharpness is for their union, with attainment shown on `p≡1 mod 840, p≡8 mod 11` only:

    3p+44 ≤ 3p+4ℓ ≤ C ≤ p³/3+(p+3)³/132 = (15/44+o(1))p³.           (11)

The lower bound follows from (2). For the upper use `C=p³/B+4z(1+p/B)`. If `B=3`, then `4z=(p+3)²/(4D h²)≤(p+3)²/44`; otherwise `B≥7` and (10) gives `b≤2p/(4D−1)`, so `4z≤176p²/1849`. This last bound gives less than the displayed upper bound. Both outer bounds are attained for every prime `p≡1 mod 840, p≡8 mod 11`: put `v=(p+3)/44≡2 mod 3`. For the lower take `(D,a,b,d,h)=(11,v,1,3,(pv+1)/3)`; for the upper `(11,(p+v)/3,v,4Dab−p,1)` with the d entry evaluated after the others. Both satisfy (7),(9), with coprimality since `(p,v)=1`. Dirichlet gives infinitude.

For the opening example, `d=175,z=26`, so `D=26,b=1,a=34,h=653`; `K′=16D² h=7062848`. The two hits have `min(K,K′)=3500,7062848` respectively. The former cannot itself pay since a paid hit satisfies

    K=4D d(hd)² ≥ 12ℓ p²,        K′=16D² h b³=16z x > 4ℓ p.           (12)

All checks use only substitution; 3361 is prime by trial division through 57. Thus the same-C switch can genuinely rescue a word.

## 4. How many different exchanges fit at large C?

Call `m=min(K,K′)` the **state** at fixed p,C: it determines the unordered pair and R; there are at most two orientations. Write `u=1+p²/C`. Uniformly for `C≥p^(27/14)`, (4) gives

    R = u³ C/m + o(1),             m ≤ (1/3+o(1))u³ C,                (13)

since `m≤(p²+C)^(3/2)` and `R≥3`. Every m is a multiple of four congruent to `−p³ mod C`. Consequently for every fixed ε>0 and sufficiently large p, at most **one** state occurs if

    C ≥ (1/(∛12−1)+ε)p².

**Two-state theorem.** For every fixed `δ>0` and every prime `p≡1 (4)` above an ineffective `p₀(δ)`, each `C≥δp²` has at most **two** states (at most four k). If two occur along an unbounded sequence, the smaller m has `R→∞`; after taking a subsequence, for fixed positive n and fixed `r≡3 mod 4` we have

    C/p² → 1/(∛(4nr)−1),       m_large−m_small=4n C,       R(m_large) = r.

**Proof.** By (13) differences divided by C are bounded and any state except the smallest has bounded R. Also R decreases strictly with m by (4). It remains to rule out two distinct states with both R's bounded. Take a subsequence with `R₁>R₂` fixed, `m₂−m₁=M C`, `M>0` fixed. For `Q_i=(p³+m_i)/C` put `L=Q₁+p`, `H=R₁ Q₁−1, P=1+pR₁`. Using (3) or (5),

    R_i m_i=C+Q_i²+3pQ_i+3p²,       H m₁=L³,     H C=L²+pL+p²P.       (14)

Since `Q₂=Q₁+M`, subtract and multiply by H. The integers p,L lie on

    (R₁−R₂)L³ − M R₂(L²+pL+p²P) + M H(2L+p+M)=0.

The leading form is `(R₁−R₂)L³−M R₁R₂ p³`, with three distinct points at infinity. There is no line component even over the complex numbers. Such a line would have `L=A p+D₀`, `A³=M R₁R₂/(R₁−R₂)>1`, so `A≠1`. Where `H=0` on it, `P=R₁ L` and `L²+pL+p²P=R₁L³`; hence `L=0`. Thus `L=A(p+1/R₁)`. The same argument applies after interchanging 1,2 and negating M (the polynomial changes sign on replacing `L` by `L+M` and making those changes). Hence `L+M=A(p+1/R₂)`. This implies `A=M R₁R₂/(R₁−R₂)=A³`, impossible.

So the cubic is geometrically irreducible. Siegel's theorem on integral points applies: its normalization has at least three geometric places at infinity, since the leading form has distinct factors. Thus only finitely many integer pairs occur. This proves the bound, and the same finiteness forces `R→∞` at the smaller state in any sequence of doubles. Now `m_small/C→0` by (13); applying (13) to the larger state gives the claimed limit. ∎

## 5. No repair, even by replacing k without restriction

**Theorem.** Suppose C has at least one paying choice. Then every hit (1) at that C, paid or not, satisfies the following.

* For each fixed `δ>0`, if `C≥δp²` then `m ≫_δ √(pℓ)`.
* For each fixed `M₀>0`, if `m≤M₀` then `C ≪_{M₀} p^(27/14)`.

Thus an extreme hit costs more than just its own lack of payment in (12): it can make the square shift unusable. This theorem does not require the Siegel argument in §4.

**Proof.** It suffices to consider arbitrarily large p; at fixed p, paid C is bounded by (11) in the hard classes, and in general by the same calculation using `D≥ℓ≥2` in (10). Work at `C≥p^(27/14)` so `u≤1+p^(1/14)`. In the first result take `m≤√(pℓ)` (otherwise done); in the second take `m≤M₀`. By (12) the given m is strictly smaller than the paid state `m_*`, for which we use (9)–(10) and the notation R. The two different states force `C<(1/(∛12−1)+ε)p²<p²` by §4 for fixed small ε and large p, so `u≥2`. With n a positive integer write

    m_*=m+4nC,    Q=(p³+m_*)/C,    P=1+pR,    H=RQ−1,    s=4nR.

By (13), `s∼u³`, since `m/C=o(1)` and `m_*/C≥4`. Also `R≪u³`, `Q=p³/C+O(u³)`, hence `H/P ≍ u`. These comparisons do not assume R bounded. Now (14) at Q gives

    R³m−s = ((P+H)³−s P³)/H − s(3P+H).                              (15)

Indeed `R²HC=P³+H(3P+H−1)` and `R³ H m_*=(P+H)³`.

If `Q=B′`, then `H/P=4D a²=j` is integral by (8). Since `R³m>0`, (15) forces `(1+j)³−s≥1`. Hence

    R³m ≥ P²/j − s(3+j)P ≫ P²/u,

because `u⁵=o(p)`. This gives `m≫p²/u⁴`, impossible in both regimes (`ℓ<p`).

So `Q=B`. This time `P=4Dah, H=4D h², h/a≍u`. Equation (15) is

    R³m−s = 4Dh [4D((a+h)³−s a³) − s(3a+h)].                       (16)

If the bracket is nonzero, `4Dh=√(4DP h/a) ≫ √(ℓ p R u)`, much larger than `s≪u³`. Positivity then gives

    m ≫ √(ℓ p u)/R^(5/2) ≫ √(ℓ p)/u⁷.

This proves the first assertion there, and for `m≤M₀` yields `u≫_{M₀} p^(1/14)`, as required for the second.

**Exceptional equality.** Suppose the bracket vanishes. We have `m R³=s`. At `C≥δp²`, s and m are bounded. It therefore suffices in both cases to exclude the equality for bounded m, allowing s to grow. Now `R ≍_{M₀} u`, `a+h=bR` by (7), and `b≍_{M₀} a`. Put

    S=b³−m a³>0,           4D S=m(2a+bR).

Since `(a,h)=1`, `(a,2a+bR)=1`; reducing `R³ S` mod `2a+bR` shows `(S,2a+bR)|8+mR³`. Hence `S≤m(8+mR³)`. On the other hand `S≫_{M₀} a^(3/4)`: for a noncube m apply Roth's theorem with exponent `2+1/4` to `b/a` and `∛m` and factor the difference of cubes; for a cube use the integer gap. There are only finitely many m to consider. Thus

    a ≪ R⁴,    D ≪ R a^(1/4),    p=(4Dah−1)/R ≪ R a^(9/4) ≪ R¹⁰,

with constants depending on the bound for m, impossible as `R≪u≪p^(1/14)`. This proves the theorem; no effective thresholds are claimed. ∎

## 6. Actual hits on unusable shifts

**Inside the payment scale.** Take primes `p≡1 mod 840, p≡10 mod 19`. Put `C=(p²−4p+16)/19`, integral and `7 mod 8`. Then `p³+64=(p+4)19C`; `T` is even, so `k=T³/4` works by `K′=64` and inversion. For all sufficiently large p in this progression, `m=64`, `k∤T²`, and `C∼p²/19` is inside the bounds (11). By §5 *no* k pays there (64 is a cube, so the exceptional case needs no Roth). As a cross-check, infinitely many second states would force `nr=2000` in §4, impossible as all odd divisors of 2000 are `1 mod 4` whereas `r≡3 mod 4`. One can impose `p≡8 mod 11` in addition, ensuring solubility by the §3 Type I identities at both extrema elsewhere. These primes exist by Dirichlet.

**Many genuinely asymmetric choices.** For each fixed `A>0` there are arbitrarily large soluble hard primes with

    C ≍_A (log p/log log p)^A,
    #{hits k at C with k∤T²} ≥ exp(c_A log p/log log p),

but no k pays there. One can instead have `C≥p^η` and any prescribed fixed number of such choices, for some η depending on that number.

Take J growing, C prime `11 mod 12` of size `≍ J^A`, and an auxiliary prime between `2J` and `5J` different from C (fixed-AP PNT or ordinary PNT as appropriate). Take J distinct primes `q_i≡1 mod C` larger than 840 and `≪_A J^{O_A(1)}`, using J distinct nonzero classes at the auxiliary prime and Linnik. By reciprocity `−C` is a square at each `q_i`. Prescribe a root of `p²+C` modulo each `q_i`, **not** lifting it to a root modulo `q_i²`. Also take `p³≡−4 mod C` (cubing is a bijection), `p≡1 mod 840, p≡8 mod 11`; take C larger than 11 and avoid 11 among the auxiliary divisors. These conditions are compatible by CRT. Linnik gives a prime `p` with `log p≪_A J log J`. Conversely `∏ q_i|T` and every `q_i>C` give `log p≫_A J log J`, so `C<3p`. Each `k=∏q_i^{e_i}` with `0≤e_i≤3` and at least one digit 3 now works in (1) and fails to divide `T²`, giving `4^J−3^J` choices. Here *all* k fail to pay simply because `C<3p+4ℓ` by construction and (11), not by the inside-scale obstruction of §5. Solubility follows from §3 at the different shift `3p+44`. For the power claim, fix sufficiently large `J≥4` first, let C increase, and keep the auxiliary prime fixed. The same proof gives `C<p≤C^{O_J(1)}`.

**Screens and gap.** F1: the sign `(p/C)=−1` excludes odd unit squares. F2: the dyadic guard uses four, not eight; no common evenness is forced and no solution at `8/131,8/241` follows. F3: no prediction on composite zeros such as 4545. F4: neither ★, a fixed field nor a particular direct window is required at 409,2521,3361. No distance-from-square assumption is used. The chosen progressions in §6 are controls, not evidence for a prescribed prime. I cannot force even (1) for every hard p: folding both arms leaves exactly the positive rectangle with (7) and the guard, not a way to manufacture its factors. Supplying (2) somewhere is exactly Type I existence by §2. The restrictions on which C can pay do not settle that question, nor do they exclude other moves.
