# WILD — an isolated determinant two at twice the least nonresidue

## §0

Result: At soluble hard primes with determinant zero excluded **globally**, **twice the least nonresidue** can be the unique minimizer of MIRROR’s determinant on an arbitrarily long initial interval, with value 2. All seven Elsholtz–Tao searches can miss throughout that interval. There is an exact two-family description of *all* low-cost trials there. The underlying prescribed-digit avoidance theorem has one exceptional slope, 221.

Label: PROVED relative to the seven-chart and one-prime-line results specified in §2 (Elsholtz–Tao, `Z66_UCOVER`), the divisor bound, elementary quadratic ideal theory, reciprocity and fixed-AP PNT. In §7, (b) uses Linnik; (a) uses Bombieri–Vinogradov, Mertens, the semilinear and upper-bound sieves. The additional one-denominator exclusion in §8 is CONDITIONAL on quantitative Hardy–Littlewood for finite affine prime tuples, relative also to Elsholtz–Tao Prop. 1.9 (Cited Theorem ET19), Dirichlet and the §3 norm bound. The fixed-letter exclusion in §9 is CONDITIONAL on qualitative Dickson and uses [DEDEKIND_ES Thm 4.5](../../DEDEKIND_ES.md). No computation is used as a proof input.

Scope: Ordinary integer ES. The minimum is over a **prefix**, NOT the whole graph. The prefix can exceed any prescribed function of the least nonresidue. Separately, without excluding zero globally, the prefix can contain every label up to an absolute constant times log p. No ES proof or disproof, no assertion about genuine global minimizers of cost 2. The exceptional slope means a profile hit, not a prime failure.

Review: cross-model, two Opus audits of `6436b8f1d`, both ACCEPT-WITH-FIXES; required wording, notation and scope fixes applied here, not re-reviewed.

* [Opus A](../../data/z126/xreview/REVIEW_WILD_OPUS.md), `cec679eb4`: §§1–6 line by line; §7 terminal identity, option (b) and structure/exponents of (a); §8 setup only. Appendix: independent symbolic checks, level-one census through `Z=40000`, `r221.py` formula check, small higher-level samples and `prefix.py` option-(b) examples with `T<Z²`. No reproof of `Z66_UCOVER` Lemma 1 or the ET sextuple bounds.
* [Opus B](../../data/z126/xreview/REVIEW_WILD_OPUSB.md), `b73263160`: §§6–9 and their §0/§1 claims by hand, including the sieve, (13), norm count and diagonalization, taking the digit lemma as input. Independent symbolic and finite checks of the lists and prime prefixes, plus a bounded `k=3` sample. Neither audit numerically certifies the asymptotic tail or sieve supply; no reproof of ET19 or the word decoder.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd squares | Every trial requires a negative unit. The selected prime Z gives an actual negative sign by reciprocity; the Jacobi analogue fails at odd squares. No assertion about their scaled triples. |
| F2 numerator eight | The D=1 exit uses the five-slot decoder for **four**, not an even-multiplier decoder. The independent solution in §7 uses `4acd−1`; d can be odd. No conclusion for 8/131, 8/241 or the C-even line. |
| F3 composites | The proof prescribes primes and uses a prime quadratic character. There is no positive inference on e.g. 105 or 4545. The use of auxiliary prime powers in counting is a count of sextuples, not a composite ES classification. |
| F4 restricted zeros | No universal assertion on ★, the López line, or the single-field family (in particular not at 409, 2521 or 3361). The adverse primes deliberately have a full Type II solution at a later period. |

**Screening and motivation.** At a prescribed prime the putative descent in [z111 MIRROR §18](../z111/MIRROR.md) uses all negative labels, not a bounded menu: for `1<q<p` with `(q/p)=−1` set

    r = [−p]q,    s = [−1/p]q,    D = (rs−1)/q,    v=(p+r)/q,    u=sv−D.     (1)

Brackets take the least positive representative. D is nonnegative. At D=1, `p=v(sr−1)−r`, a three-letter negative word; D=0 gives `q|p+1`. Both pay ordinary ES by [DEDEKIND_ES §4](../../DEDEKIND_ES.md). At D=2 the odd-v, `r,s≡1 (4)` case survives the local dyadic test. I tried to use the **minimum**, after generic graph reachability failed to supply a sign-changing reciprocal pair. I also tried to use simultaneous direct and inverse residues: at `(1)` they satisfy `qu=ps+1`, so the second reading is not an independent divisor supply. [z121 CROSS](../z121/CROSS.md) already excludes even growing intervals about six labels of a supplied D=2 trial, testing all divisors on three faces. That example need not be minimal even in a short prefix. Our unconditional exclusion tests **periods, not entire faces**, but enforces uniqueness of the prefix minimum. §8 addresses actual faces with an additional hypothesis.

The initial negative sign, the exact residues r and s, and the success of all lower-bound tests for this determinant throughout a long prefix still need not yield the tied divisor. There is no genus-to-class transfer, modular cofactor pooling, estimate for pointwise ES counts, or relaxation-to-ES step here. The counting variable in §§3–5 is an **auxiliary prime Z**, used only to construct actual counterexamples to a method. §7(a) and §8 also count input primes, solely for counterexamples to the method. No average estimate is invoked to recover an arbitrary input p. The seven-chart comparison is B1 in its specified scope, not a bound for unrestricted algorithms.

## 1. Statement for ordinary primes

Fix **any** integer `R≥5`, `R≡1 (4)`, `R≠221`. Take sufficiently large primes

    Z≡3 (4),       R | 4Z+1.                                               (2)

All but a power-saving exceptional set work: in `(X,2X]` there are `O_R(X^{1−δ})` possible exceptions with `δ=.00025`. The class (2) is reduced modulo `4R`, so by the fixed-AP PNT both R and Z may be taken arbitrarily large, **in that order**. Constants and onsets may depend on R. For each such good Z and every integer `T≥2Z`, there is a prime `p>T`, `p≡1 (840)`, with:

* Least quadratic nonresidue **Z**. Among all trials (1) with `q≤T`, the unique minimum is `D=2` at `q=2Z`, with `r=R`, `s=(4Z+1)/R`, v odd. At `q=Z` the determinant is 4. For `R>5` there is no 3 anywhere in the prefix.
* `H_ES(p)>T` in the seven-period convention of [z78 WILD_ES §6](../z78/WILD_ES.md), both orientations. Nevertheless p has an actual Type II solution of period between T and `2T` in chart II2.
* **Either option:** (a) no `D=0` at **any** negative `q<p`, with infinitely many p per fixed prefix; or (b) `log p≪T` with absolute implied constant. No simultaneous size bound in (a). Thus an argument testing all these comparisons through any prescribed function of Z, including iterated exponentials of Z, need not have seen anything else at the minimum or found a solution by any of the period searches.

For `R=5`, the prefix contains `D=3` exactly at `q=3Z` if `3Z≤T`, and not at all otherwise. Within `q≤T`, **all** negative trials with `0<D<Z/R` are just the following two lists, subject to the displayed integrality, positivity and `r,s<q`. In both `q=Zh`, `(h,Z)=1`; retain only that prefix.

1. `h|R+1`, `r=R`, `s=(1+hDZ)/R`.
2. `i≥1`, `i≡4 mod R`, `s=(1+iZ)/R`, `h|s+1`, `r=R+iZ`, `D=i(s+1)/h`.

So a descent need not be stalled for lack of exact comparisons: when `T≥2Z³` there are even the second-list trials at every positive `i≡4 (R)` with `i<Z/R` and `h=s+1`.

The key ingredient is a prescribed-digit result. The negative sign alone, as allowed by [z111 BLIND](../z111/BLIND.md), does not force the trial in §1: among the Z-adic units the desired first digit has measure `1/(Z−1)`. Nor does [Z66_UCOVER Cor. T.1](../../Z66_UCOVER.md), which permits a sparse set of exceptional first digits at each Z, settle a prescribed one. We use the special value `−R`, not a typical digit.

## 2. What must be avoided on the one-prime line

Let `π` have component 1 at every prime except Z, and component `g∈ℤ_Z^×` at Z. Require

    g ≡ −R mod Z.                                                          (3)

**Digit lemma.** For `R≠221` as in §1, a proportion `1−o_R(1)` of the cylinder (3) lies on **no** ET class, at any period, as Z tends to infinity through non-exceptional primes in (2). The exceptions in `(X,2X]` are the union of level-one hits (`≪ X^{.98+o(1)}` by §3) and the Markov exceptions of (7) (`≪ X^{1−δ₀/2}` by §§4–5), giving `δ=δ₀/2=.00025`. If `R=221`, for all sufficiently large Z in (2) **the whole cylinder** on this line lies in a single ET class (depending on Z).

We use exactly [Z66_UCOVER Lemma 1, §§2–2.2,4](../../Z66_UCOVER.md), including the counts there from Elsholtz–Tao §3, Prop. 1.7. For clarity write the portion needed here. A catch at some period implies one of the following generators at a level `k≥1`; put `N=Z^j`.

Denote the source's families F, E/D and A by `G_F`, `G_E` and `G_A`, distinct from the numerical labels F,E in (4) and the determinant D.

* `G_F`, `j=k` odd: `4acd=Z^k f+1`, `f|a+c`, `Z∤f`, `g≡−a/c mod Z^k`. Conversely these data give a catch.
* `G_E`, `j=k` odd, and `G_A`, `k≤j≤2k−1` (for `G_A`, `j=k+k₁`, `k−k₁` odd): use the Type II data

      a+b=ce,      4abd=N+e,      F=4acd−1,      E=4bcd−1.                (4)

  A catch requires `g≡−F` or `−E mod Z^k`, allowing both orders. Indeed `FE=4Nc²d+1`, so inversion just swaps the labels. For `G_A` the embedding in §2.2 of the cited note sends `(C,w,a′,d′)` to `(a,b,c,d)` in (4), hence `4a′d′C−1=F`.

We may order `a≤b` in (4). For bounds, each level has at most `O((Z^k)^{3/5+o(1)})` generators of `G_F`, `O((Z^k)^{2/5+o(1)})` of `G_E`, and `O((Z^j)^{2/5+o(1)})` of `G_A` per j. These are counts of all positive sextuples, with uniform `o(1)` as Z grows, as in the cited proof. Each compatible residue costs `Z^{1−k}` **conditional** on (3). Thus all `k≥4` together cost `o(1)` by geometric summation (worst exponent `3/5−k/5+o(k)`). At `k=2,3` all but the `G_A` terms `(k,j)=(2,3),(3,5)` also cost `o(1)`: in particular `G_F` and `G_E` are absent at 2. We need to exclude level one and to beat the estimates `Z^{6/5+o(1)}, Z^{2+o(1)}` on these two `G_A` terms, **inside one digit**.

## 3. Level one: a small resultant and a binary norm

All big-O constants below may depend on R. Put `S=(4Z+1)/R`; for large Z both `R,S` lie strictly between 1 and Z and are 1 modulo 4. In (4) at `N=Z`,

    F=(Zc+a)/b ≤2Z+1

since `c≤a+b` and `a≤b`. But `F≡3 (4)` and `F mod Z` must be R or S. Write `F=R+mZ` or `F=S+mZ`. Since `Z≡3 (4)`, `m≡2 (4)`; positivity gives `m≥2`. Thus `F≥2Z+5`, impossible. This excludes both `G_A` and `G_E`.

For a generator of `G_F` order `a≤c`. We may assume `(a,c)=1`: divide both by their gcd and multiply d by its square, since f is prime to that gcd. Set `w=(a+c)/f` and

    e=4adw−Z,    e′=4cdw−Z,
    ec=Za+w,     e′a=Zc+w,     ee′=Z²+4dw².                             (5)

We have `adw≪Z` (use `w(4ad−1)≤2Z`), and for one of `(A,B)=(R,1),(1,R)`,

    Ac ≡ Ba mod Z,       4B a²d ≡ A mod Z,       Bae ≡ Aw mod Z.          (6)

Equality `Ac=Ba` would force `a=1,c=R`, `f|R+1` and `f≡4 mod R` by `4R d=Zf+1` and (2). This requires `f=4`, impossible. Thus `c≫Z` and `e≪a`. Also `Z∤w` since `Z∤a c` and `A+B=R+1<Z`; hence `Z∤e` and `(a,e)=1`.

**The exact coincidence.** If `Bae=Aw`, then `e|AZ` by `Z=4adw−e`, so `e|A`. From `A c=a(AZ/e+B)` and primitivity we get `a|A` too. For `A=1` this gives `a=e=1`, `w=R`, `Z=4Rd−1`, impossible by (2). For `A=R`, we have `ae|R` and `ae=Rw`, so `w=1`, `ae=R`. Equations (5) and (2) imply

    4e≡1 mod a,     a≡4 mod e,     a≡e≡1 mod 4.

Here `e=1` would give `a|3`, impossible. Write `a=4+t e`; then `t≥1` as `e≥5`, and `t≡1 (4)`. Since `a|4e−1`, necessarily `t=1` and `(4e−1)/a=3` (positive, below four, 3 mod 4). Hence `e=13,a=17`, forcing `R=221`. Conversely at 221 take

    a=17,   c=(17Z+1)/13,   d=(Z+13)/68,   f=a+c.

These are integers by (2); `4acd−1=Zf`, `a/c≡221 mod Z`, `Z∤f` for large Z. The generator of `G_F` proves the exceptional assertion. This does **not** give all p with just that digit: the other components on the line are 1.

**All noncoincidences are sparse.** Count possible Z in `(X,2X]`.

* If `w≥X^.02`, sum over `ad≪X^.98` and the divisors Z of `4B a²d−A≠0` (parity). This costs `X^{.98+o(1)}`.
* Otherwise put `n=(Bae−Aw)/Z≠0`. If `ae≤X^{1.1}`, then `e≪X^.55`, `|n|≪X^.1`. For each `e,n,w`, `a|Aw−ne`, since `a(Be−4dwn)=Aw−ne`. This is nonzero by parity on the left. The divisor bound and `Z=(Bae−Aw)/n` give at most `X^{.67+o(1)}` choices.
* If `ae>X^{1.1}`, write `Ae′−Be=n′Z`. Since `e′≥e`, `e′≥Z` and `ee′≪X²`, now `dw(1+|n′|)≪X²/(ae)≪X^.9`. For each `d,w,n′`,

      (2Be+n′Z)²−((n′)²+4AB)Z²=16ABdw².

  This costs `X^{o(1)}` choices, hence `X^{.9+o(1)}` altogether.

For the uniform norm bound here and below, in `U²−Δ₀ V²=m₀≠0` all quantities are polynomially bounded in X. For positive square Δ₀ factor the left side over the integers. For nonsquare `Δ₀≠0` pass to the full quadratic integer ring: the principal ideal of `U+V√Δ₀` divides `(m₀)`, giving at most `τ(|m₀|)^{O(1)}` ideals by prime ideal factorization. Generators differ by units, with bounded torsion and in the real case `O(log X)` possible powers since both conjugate sizes are between reciprocal polynomial and polynomial and the absolute value of a real quadratic unit above 1 is uniformly bounded away from 1. This proves the claimed bound without any uniform estimate of class numbers.

## 4. Higher contacts: the extra integer

For `(k,j)=(2,3),(3,5)` we prove

    ∑_{X<Z≤2X} #{data (4) at N=Z^j with F≡R or 1/R mod Z} ≪ X^{k−δ₀}   (7)

for some absolute `δ₀>0`, summing over primes (2), and ordering `a≤b`. This suffices: outside `O(X^{1−δ₀/2})` primes the conditional cost at each such k is `O(X^{−δ₀/2})`. Only the following elementary estimates are needed for (7).

Take `η=.001`. Discard data with one of

    e,  ad,  ac,  cd  ≤ X^{k−1−η}.

For each Z the cost is `X^{k−1−η+o(1)}` by the ET divisor argument: e determines `4abd=N+e`; fixing any of the named pairs uses respectively `eF=N+4a²d`, `bF=Nc+a`, `FE=4Nc²d+1`. Also discard `F≤X^{k−η}` at the same cost: the two classes modulo Z leave `O(X^{k−1−η})` choices of F, and `4acd=F+1` leaves only divisor choices. Now `eF=N+4a²d≤2N+e` gives

    X^{k−η} < F ≪ X^{k+η},    e ≪ X^{k−1+η},    a,c,d ≪ X^{1+2η}.       (8)

For `(A,B)` as in (6), `A/B≡F mod Z` implies `A b≡B a mod Z` by `bF=Nc+a`. The useful extra integer is

    K=(A b−B a)/Z,
    A(Z^j+e)=4ad(K Z+B a).                                              (9)

At level two in the difficult size range the elementary count by `a,c,d` or by F in its class just touches the required exponent. Instead use `a,d,K`: fixing all but the **largest** of these gives an integer very close to a curve of controlled curvature. At level three use Z itself as abscissa and K as ordinate. It is important that (9) comes from an actual divisor split of the integer at that level.

**Elementary spacing rule.** For `m=2,3`, suppose distinct integers z in an interval of length H have integer ordinates y with `|y−φ(z)|≤Δ`. On their convex hull assume `λ/C≤|φ^(m)|≤Cλ` with continuous derivative, `λ>0`, `C≥1`. Take `c=1/(2^{m+2} C)`. If

    Δ≤c λ J^m,      λ H^{m(m+1)/2}≤c,

there are `O_m(1+J)` points for `J≥1`. Otherwise pick `m+1` spaced by at least J. By the mean value theorem the m-th divided difference of φ has magnitude between `λ/(C m!)` and `Cλ/m!`. Replacing φ by y costs at most `2^m Δ/(m! J^m)≤λ/(4C m!)`, by bounding the absolute denominator at point i (indexed from 0) below by `J^m i!(m−i)!`. Multiplication by the Vandermonde gives the integer determinant with columns `1,z,…,z^{m−1},y`, of absolute value strictly between 0 and 1.

## 5. Proof of (7)

**k=3.** Here `X^{2−η}<ad≪X^{2+4η}`. For fixed a,d the integer K differs from

    φ(Z) = A Z⁴/(4ad) − B a/Z

by `O(X^{−1+2η})`. The third derivative is `6A Z/(ad)+6B a/Z⁴ ≍ X/(ad)`. For each fixed pair take `λ=X/(ad)` and apply the rule with `m=3`, `J=X^.01`, `H=X^.04`. The worst bounds across pairs are `λ≫X^{−1−4η}` and `λ≪X^{−1+η}`, so both smallness conditions hold for large X. This costs `O(X^.97)` values of Z. Each Z gives at most one K, then b,e,c are determined from (9),(4). Sum over `O(X^{2+4η})` pairs.

**k=2.** Now

    X^{2−2η} ≪ ad(1+|K|) ≪ X^{2+η},       1+|K| ≪ X^{1+3η}.

Indeed `b≤ce` gives the last bound. For the upper product use `adb≪X³` and `a≤b`, and also `ad≪X^{2+η}`. For the lower, `b=(KZ+B a)/A≪(1+|K|)X^{1+2η}` and `adb≫X³`. Split `a,d,1+|K|` into dyadic boxes. The largest variable has scale M satisfying `X^.65≤M≤X^{1.004}` for large X. Fix the two others, including the sign if K is fixed. With `z=Z`, the variable ordinate is `K,d` or `a` itself, respectively, and is within

    Δ ≪ M X^{−2+η}

of the corresponding function

    K:    A z²/(4ad) − B a/z,
    d:    A z³/[4a(Kz+B a)],
    a:    z(√(K²+ABz/d)−K)/(2B).                                      (10)

These are the positive-root readings (for a,d) of (9) with e set to zero. For K of largest scale we necessarily have `K>0`, `ad≍X²/M` by (9) since `a≪X^{1+2η}`. For d the relative change is `O(e/Z³)`. For a subtract the two quadratic equations: the difference of the roots is `A e/[4d(B(a+φ)+KZ)]≤e/(4db)` by `Ba+KZ=A b`, giving the same estimate.

In every case `|φ''|≍M/X²` on the hull of the points in the box. For K the perturbation `2Ba/z³` is negligible. For d, `Kz+B a≥A a` on the hull by `b≥a`; with `u=Kz/(Kz+B a)` we have `1−B/A≤u≤1`, `zφ'/φ=3−u` and `z²φ''/φ=6−6u+2u²`. For a put `W=√(K²+ABz/d)`. Then

    z²φ''/φ=(1+K/W)(1−(1−K²/W²)/4).

If `K<0`, then `|K|Z≤B a` and `a²d≪X³` at an actual point, whence `K²≪X/d` and the first factor stays bounded below throughout. Both positive functions are increasing, so have size `≍M` on the hull.

Use the spacing rule with `λ=M/X²`, `m=2`, `J=X^.01`, `H=X^{1.04}/M`: the determinant upper bound is `O(X^{1.12}/M²)=o(1)`. The ordinate is unique at each Z by the error bound, and together with the two fixed integers determines b,e,c. The number of points is `O(M X^{−.03})`. Summing the boxes costs `X^{2+η−.03+o(1)}`. Including the discarded keys, this proves (7) for both k, e.g. with `δ₀=.0005`. This completes the digit lemma.

## 6. Every low determinant in the prefix

We first perform the residue tests (1) on π itself, for arbitrary `q≥2` (no size restriction). The prospective negative labels are exactly `q=Z^k h`, `k≥1` odd, `(Z,h)=1`: for primes congruent to π at the needed digits and 1 modulo 8 this follows by reciprocity, since

    (−R/Z)=−1,

using `(R/Z)=(Z/R)=(−1/R)=1` by (2), also for composite R. D=0 is impossible since `r≡R mod Z`. Write `r=h a−1`, `s=h b−1`, possible since `π≡1 mod h`. Then

    h a b−a−b=D Z^k,      ha≡R+1,  hb≡1+1/R,  a≡R b  mod Z.            (11)

**Removing higher k simultaneously.** Among (3), a proportion `1−o_R(1)` have *no* such trial with odd `k≥3` and `1≤D<Z/R`. Indeed `h a b≪D Z^k` since `(ha)⁻¹+(hb)⁻¹<1` and for integers `ha,hb≥2` this sum is at most `5/6` when strictly below 1. Thus the least product of two among `h,a,b` is at most `L=C Z^{2(k+1)/3}`.

Count *all* D in the interval at once. For `ha≤L` the product must lie in the stated class, leaving `O(1+L/Z)` products. The value of D is determined modulo `ha−1` by `D Z^k≡−a mod ha−1` since `ha−1≡R mod Z`; thus at most `1+Z/(ha−1)` choices, each determining b. Use the same argument for hb. For `ab≤L`, the number of pairs is `O((L/Z+√L) log(2L))` by fixing the smaller and using `a≡R b mod Z`. Here D is determined modulo ab by `D Z^k≡−a−b`, since Z divides neither a nor b. For the extra `Z/(ab)` or `Z/(ha−1)` costs the unrestricted harmonic sums suffice. Altogether the number of possibilities, allowing divisor choices of the two letters, is

    ≪ε L^ε (L/Z+√L+Z)

for every fixed `ε>0`. Each fixes the residue of g modulo `Z^k` by `−r`, so multiply by `Z^{1−k}`. Already at k=3 the exponent of Z is at most `−1/3+8ε/3`, and it decreases at least linearly for `0<ε<1/8`. Sum over all odd k. We can therefore choose g satisfying this exclusion **and** the digit lemma. It can be taken irrational in the Z-adic field since the surviving set has positive measure.

**The remaining k=1.** Put `r=R+iZ` and `R s=1+i′ Z`, so `i≥0,i′≥1` and `i′≡4 mod R`. If `i=0`, we get the first list since `h|R+1` and `i′=hD`. Otherwise

    R D h=i+R i′+i i′ Z,      h | i−i′.

The second follows by subtracting `r+1` and `R(s+1)` and using `(h,Z)=1`. As `R D<Z`, `h>ii′≥|i−i′|`, so `i=i′`. This gives the second list by `r+1=R(s+1)` and `rs−1=iZ(s+1)`. Conversely each list has `r≡R mod Z`, `s≡1/R mod Z`, `r≡s≡−1 mod h` (in list 1 use `(h,R)=1`), `(h,Z)=1`, and the stated determinant. The size restrictions make them the least representatives.

In list 2, `D≥i≥4`. In list 1, D=1 would require `h≡4 mod R` and `h|R+1`, impossible. D=2 requires `h≡2 mod R`, so `h=2`, and indeed it works. For D=3 one needs `3h=4+mR` with `m=1,2` and hence `h|4−m`; this forces `R=5,h=3`, which works if `3Z≤T`. Finally `h=1,D=4` works. On transfer to a prime in the progression the quotient `v=(p+R)/(2Z)` at the minimum is odd since `p+R≡2 mod 4`. This proves the claimed prefix description.

## 7. Realizing the prefix at actual primes

Impose `p≡π mod lcm(1,…,T)` (coordinatewise). Choose a prime `f₀≡23 (48)` in `(T,2T]`, possible by fixed-AP PNT, and impose `3p≡−2 mod f₀`. This defines one reduced class modulo `M₀=f₀ lcm(1,…,T)`. Every prime in the class exceeds T since all primes through T divide M₀. By Linnik and Chebyshev its least prime has `log p≪T`. It is 1 modulo 840 and the least nonresidue and the whole prefix in §6 are as stated. The period m in [z78 WILD_ES §6](../z78/WILD_ES.md) is the class modulus in each row. Thus for `m≤T`, p agrees modulo m with π, which lies on no ET class **at any period** by the §2 digit lemma and our choice in §6. For an independent solution take

    a=2,   c=3,   d=(f₀+1)/24,   e=(p+16d)/f₀,   b=3e−2.

Here `4acd−1=f₀`, d is odd, e is integral since `16d≡2/3 mod f₀`, and `4abd=p+e`, `a+b=ce`. Thus `abd,pacd,pbcd` are ordinary ES denominators. This is the II2 row of period f₀. Unlike `p≡−1 mod f₀`, this terminal condition does not impose determinant zero.

**Excluding zero globally, with M₀ fixed.** This is the classical half-dimensional sieve with a parity tail, cf. [z108 SEEDS §4](../z108/SEEDS.md) for a more elaborate version at a different shift. Put `x=(p+1)/2`. It is `1 mod 4` and coprime to M₀: at Z use `R>1`, at f₀ use `3p≡−2`, and at other odd primes use π. Having no prime `3 mod 4` in x is equivalent to no `D=0` at any negative label: for an odd prime `l|p+1`, `l<p` and `(l/p)=(−1/l)`, and 2 is positive.

Take `Y<p≤2Y` in this fixed class. Sieve away the primes `l≡3 (4)`, `l∤M₀`, dividing x through `z=Y^{1/2−ε}`, for a small fixed `0<ε<.02`. The sifted count is

    ≫_{M₀} √ε Y/(log Y)^{3/2},

with the implied constant independent of small ε for sufficiently large Y depending on both. Indeed the local factor removed is `1/(l−1)`, so the product has order `(log z)^{−1/2}` by Mertens in fixed progressions. Use the classical lower semilinear sieve at level `Y^{1/2−ε/2}`: at `s=(1/2−ε/2)/(1/2−ε)` its coefficient `2√(exp(γ)/(πs)) asinh√(s−1)` is `≫√ε`. The fixed-AP Mertens bound gives the dimension hypothesis (ratio at most `(log v/log u)^{1/2}(1+O_{M₀}(1/log u))` between u and v), and Bombieri–Vinogradov absorbs the errors over moduli `M₀ d` at this level, since each squarefree d tested prescribes one reduced class.

Any remaining unwanted factors must be exactly two with multiplicity by `x≡1 (4)` and size. Write `x=m r t` with r,t primes above z, `m≤2Y^{2ε}` supported on primes `1 mod 4`. For each m,r an upper-bound sieve on t with t and `2mrt−1` prime, dropping the progression condition, costs at most

    ≪ Y/(mr log²Y) ∏_{l|2mr}(1+C/l)

with absolute constants. Indeed the interval length bound `2Y/(mr)` is `≥z` when relevant, with two distinct forbidden classes off `2mr`; use the elementary dimension-two upper sieve through a sufficiently small fixed power of Y (integer remainders `O(2^ω(d))` at level `Y^.2` suffice). Sum r in `[z,2Y/z]` at reciprocal cost `O(ε)` by Mertens, and m by the split-prime Euler product at cost `O(√(ε log Y))`, including the displayed weights. Thus the tail is `O(ε^{3/2}Y/(log Y)^{3/2})`. Taking ε small in terms of M₀ proves option (a). Nothing here excludes an untested determinant one.

## 8. Leaving the completion arbitrary (conditional)

Can one complete **one** expression read from the unique prefix minimizer, without limiting the factorization or the period in the other two places?

**Additional result.** Assume the quantitative Hardy–Littlewood conjecture in this form: any fixed admissible list of m pairwise nonproportional integer affine linear forms of positive slope takes simultaneous prime values at `≫ X/(log X)^m` arguments in `(X,2X]`. Fix R,Z and a surviving π as above. There is a sequence of increasing primes converging profinitely to π, satisfying §1(a) for prefixes T tending to infinity, **without the Linnik size bound**, such that for every fixed `f∈ℚ(P)` only finitely many of the primes have any solution containing `f(p)`. This includes any fixed rational expression of the displayed minimizer's `p,q,r,s,u,v` (fixed R,Z), with unrestricted integral completion. The starting index depends on f. In particular every fixed level on all three faces eventually misses. No test on p of unbounded complexity is excluded.

The [z86 correction](../../data/z86/xreview/REVIEW_WILD_SUPPLEMENT_OPUS.md) §3.2 **stands for the original construction** in [z86 WILD §4](../z86/WILD.md). We remove its exception `P D(P), D(0)=1/4` here only for the family above. In this exceptional case, constant reduced numerator A needs the extra forms `pk+1`, for which qualitative Dickson suffices. Affine nonconstant A uses quantitative Hardy–Littlewood abundance; the inverse-face calculation adapts [z121 CROSS §4](../z121/CROSS.md). For degree at least two, the reduction to bounded first gap needs neither hypothesis (we still use the stripped-form construction to exclude bounded gaps on the sequence). The special digit gives the simultaneous minimum assertions and the absence of the three classical factor tests below.

**No polynomial triple.** Along primes tending to π, no fixed polynomial triple over ℚ can work infinitely often. Otherwise the identity holds in `ℚ(P)`, integrality is periodic on the integers, and positivity eventual. There would be a primitive progression through π solvable by polynomials. By Elsholtz–Tao Prop. 1.9 in the form of [Cited Theorem ET19](../../paper/es-coverings-note.tex), its large primes would lie in finitely many ET classes. Pass to a smaller progression through π missing them and apply Dirichlet. Also, a rational function integral at infinitely many integers tending to infinity must be a polynomial: after polynomial division the proper part tends to zero and the polynomial part takes values on a fixed rational grid.

**Setup of the sequence.** At stage T impose §7's congruences, retaining the independent prime f₀ there. For every integer `1≤k≤T/4` take the two forms `p+k, pk+1` (once only at k=1). At each prime `l≤3T+Z+10` **except f₀**, prescribe p close enough to π to fix all valuations of these forms. Neither vanishes at the indicated components. At f₀ use only §7's condition: `3k−2` and `3−2k` are nonzero of magnitude below f₀. Strip the resulting fixed prime powers, and ask that p and each stripped form be prime simultaneously. These are nonproportional affine forms in the progression parameter. Take the progression step with high enough valuations that their coefficients and constants are integral and that they stay units at all the indicated small primes. Outside that support the leading coefficients are units (all prime factors of k were included), and there are fewer forbidden roots than residues. Thus the tuple is admissible. For each fixed k the stripped part is eventually constant: off Z it is the corresponding part of `1+k`, and the valuation at Z stabilizes by irrationality. At the moving prime f₀ the valuation would be zero even at π. Below we select late enough prime values at each stage, using quantitative abundance only to avoid sparse exceptional completions.

In particular `(p+1)/2`, `(p+4)/5`, `(4p+1)/5` are all primes `1 mod 4` for large T by the prescribed valuations at π (Z divides none), so all three classical `3 mod 4` factor tests miss, including the global determinant-zero test.

**Three fixed faces.** For positive coprime A,B, writing `A/B` as two unit fractions is equivalent to

    B=t u v,      u+v=h A,      (u,v)=1,      u≥v>0,                      (12)

with positive integers `t,h`; the denominators are `htv,htu`. This follows by reducing their ratio and using `(u+v,uv)=1`. For fixed `k≡3 (4)`, `k>0`, put `X_k=(p+k)/4`, `Y_k=(pk+1)/4`. At an ES denominator `X_k, p Y_k, p(k+1)/4` for large p the remainders have `A=k`, `B=pX_k, Y_k, p(k+1)/4` respectively. Thus u,v,t must be drawn from finite lists of polynomials in p by the stripped primalities. On any infinite successful subsequence a fixed triple of choices would give a polynomial ES triple, impossible. In particular the least `4x−p` in a solution tends to infinity.

**Reduction for a polynomial output z.** Write `z=p^δ D`, `δ=0` when the polynomial has nonzero constant term and `δ=1` otherwise, D a rational-coefficient polynomial evaluated at p. D must be integral on any successful subsequence for all large p since its fixed coefficient denominator is prime to p. The reduced remainder after `1/z` has

    ordinary:      A=4D−p^{1−δ},  B=pD;
    exceptional:   A=(4D−1)/p,    B=D     if δ=1 and D(0)=1/4.

Indeed the ordinary case has `p∤A` eventually. Constant positive A reduces to the three fixed faces. If `A≫p²` (bounded below by a positive constant times `p²`), put `x=htv` from (12). Then

    0<4x−p=(4B−pA)/A + (4B/A)·v/u ≤ (4B−pA)/A +16B²/A³=O(1),

since `u≥A/2`, `4B−pA` is `p^{2−δ}` or 1, and `B≪pA`. This contradicts the preceding paragraph. Only `A=(αp+C)/q` affine, `α,q>0`, `α,C,q` fixed integers, remains. Symbols here are local to §8.

In the ordinary case D is affine. If `p∤uv`, then `uv|D`, `u≫p`, so v and `D/u` are bounded. If p divides one factor write the pair as `p d,w`. Then `dw|D` and `A|αw−C d`. When the latter difference is nonzero, one of d,w is `≫p`, so the other and `D/(dw)` are bounded. At equality the two coprime factors d,w are fixed. In each case u,v,t lie in finite polynomial lists, and h, integral on a successful subsequence, must also be polynomial there by the grid argument. This is impossible.

**Exceptional affine A.** Now `4tuv=p A+1`. For `P<p≤2P` let

    j=4thv−p=4x−p>0,       j A=4tv²+1.

The substitution `q A=αp+C` gives

    4tv(qv−αhj)=j(C−αj)−q.                                               (13)

Vanishing of the right side allows only finitely many fixed j and is already excluded by the fixed-face argument. For `j≤√P` with nonzero right side there are `P^{o(1)}` possibilities per j for t,v by divisibility; then h and p are determined. For larger j, `tv≪P` from `u≥A/2`, so `j A=4tv²+1` forces `v≫√P`. Also `thv≪P` since `u≥hA/2`. Hence `th≪√P`. For each such pair put `l=α t h²−q`. Then

    α t (u−v)²=l A²+C A−α.

At `l=0` there are boundedly many t,h, and `O(√P)` values of `u−v`, each fixing A (if C=0 there is no solution). Otherwise

    (2l A+C)²−4α t l (u−v)²=C²+4α l.

The norm bound of §3 costs `P^{o(1)}` per pair; if the constant vanishes, l is negative, forcing both squares zero and fixing A. Thus apart from the finitely many bounded j in (13), the possible inputs cost `P^{1/2+o(1)}`. This estimate does not require the prime-tuples hypothesis.

Finally enumerate the countably many exceptional affine polynomials A. At each stage exclude these sparse sets for the first T, taking the parameter sufficiently large: the progression and tuple are then fixed, so the quantitative prime-tuples lower bound dominates their union. Make the choices increasing. The fixed-j exclusions apply on the resulting sequence, not by an assumption of uniformity in k. This proves the additional result.

## 9. Remaining question

On §7(a)'s primes, the **global** minimum is either 1 or 2. Thus merely enlarging the prefix as a function of Z cannot settle the next step. A sharper test: on that family, is there always a negative cost-one label `q>T` for which at least one of the three letters `r,s,v` is bounded by a fixed power of `log p`? This asks for a real far-away reversal, not a local completion of the short label `2Z`. Even without a bound on the letters, no existence argument is supplied here.

**Fixed letters (CONDITIONAL on qualitative Dickson).** Only stripped-form primality and the no-polynomial-triple argument of §8 are needed, not quantitative abundance. At **D=1**, fixing r or s makes q a divisor of `p+r` or `ps+1`. For fixed v, use the identity from (1)

    D(p+v)=(D−1)(v−r)+r(vs−1).

Thus `p+v=r(vs−1)` at D=1; this last divisibility is not assumed for general D. In each case the indicated divisor comes from a finite polynomial list, and the remaining two letters follow by division and must be polynomial along an infinite successful subsequence by the grid argument. The negative three-letter decoder [DEDEKIND_ES Thm 4.5](../../DEDEKIND_ES.md) then gives a polynomial ES triple (choose a fixed slot on a subsequence), impossible. So individual fixed letters cannot replace the growing bound in this test.

The additional absence of primes `3 mod 4` dividing `p+4` or `4p+1` in §8 is only conditional; a second concrete test is to remove this hypothesis for simultaneous avoidance of those factors and determinant zero with a given prefix.
