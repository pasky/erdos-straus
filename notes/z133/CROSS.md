# CROSS — what survives in a Type II → I switch?

## §0

Result: At every HUB arrival specified in §2, a Type I payment covering the preceding debt (`y|Fi` in its **direct** orientation) can keep at most `p^(.86+o(1))` of the old uncredited `v=p^(.95+o(1))` as a common divisor with its **entire new direct denominator**, or `p^(2/3+o(1))` with its new uncredited factor. For a strict debt drop the bounds are `p^(.90+o(1))` and `p^(.70+o(1))`. The bounds require only `q≠S` there, not coverage.

Result: Under Bunyakovsky’s conjecture (Schinzel H for one polynomial), both payment exponents are attained at the numerical scales of §2 on **different** families of unrestricted old minima, even requiring coprime old credit and debt and carrying their **product** into the new credit. This does not claim sharpness on the actual HUB support. The exact inverse test (§3) has one small unconditional example.

Result: Separately (§5) for a fresh full-credit Type I arrival, retaining its p-slot through to payment forces each side of its cofactor split to release large divisors in the indicated ranges. This uses the complementary divisor, not a sign criterion.

Label: PROVED elementary (§§1–3,5, application uses only the displayed parameter ranges in [HUB](../z132/HUB.md) §§1,5, not a population lower bound; §3 lock relative to [CHARGE](../z129/CHARGE.md) §3). §4 CONDITIONAL on Bunyakovsky, using Hensel, CRT, §3 and the two finite-field polynomial checks. CERTIFIED: §3 example and §4 finite certificates, [replay](../../scripts/z133_cross.py) by Python integer/Fraction arithmetic, trial division and FLINT polynomial arithmetic (also §4 FLINT factorization and SymPy irreducibility); independent checks in reviews B,C below.

Scope: At each prescribed prime `p≡1 (4)`, both types use the direct-level convention below. The switch can release old credit and replace every denominator. No bound on a switch with small overlap, no universal ES conclusion. No claim about the other, possibly nondirect, denominator of a Type I payment unless explicitly indicated. §4 engineers p from a payment, not a way of forcing the payment at a prescribed input.

Review: Cross-lab hostile Opus, all ACCEPT-WITH-FIXES.

* [A](../../data/z133/xreview/REVIEW_CROSS_OPUS.md) `cb840451d` at `537222aa2`: §§1–2 line by line including both HUB interfaces, toy replays of 278,402 and 199,528 lift pairs and 170 payment orientations. Flagged the third lift's ranges, corrected below.
* [B](../../data/z133/xreview/REVIEW_CROSS_OPUSB.md) `18fb5a551` at `232c9e589`: §§1–2 and HUB §1 interface, **earlier** §§3–4 (`d=y`, superseded); independently checked §3's retained example by exact arithmetic and deterministic primality test, exhaustively verified its unrestricted minimum.
* [C](../../data/z133/xreview/REVIEW_CROSS_OPUSC.md) `93a5637d4` at `9659e33aa`: §§1–5 including the new coprime families, independent integer polynomial construction, fixed divisors and mod-101 Rabin and FLINT checks, §3 example with deterministic Miller–Rabin, §5 examples and 181 payments, §2 toy pairs; also flagged HUB §5. No reproof of upstream inputs or priority audit. Subsequent fixes and committed replay script not separately reviewed.

Triage: BARRIER-SCOPED (merge into [FREE](../z131/FREE.md) §§1–4 cofactor-recycling line, which bounds common divisors of **levels**, not these denominators).

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|No launch split prime `3 mod 4` for `−p` at an odd unit square. In §4(a) `p≡−4 mod 839`, and in §4(b) `p≡−1/839 mod 11` is nonsquare. No positivity via the elementary bounds.|
|F2 numerator eight|The numerator 4 occurs in the levels, labels and split; no analogous payment for `8/131,8/241` is asserted.|
|F3 composites|Primality is used for the unit and type tests; no prediction for 4545.|
|F4 restricted|Neither ★ nor the López or single-field lines are inferred, including at 409,2521,3361.|

There is no averaging, also near squares. The intended new step would be a forced *actual* complementary divisor paying at a second level. The bounds instead restrict which part of the old factorization can supply one.

## 1. Interface at fixed p

Parameters are positive integers unless specified. Notation is local: h below is the quotient, not the debt as in CHARGE and FREE; X,L,Z,B here are not HUB's parameters. Z in the §1 orientation proof is a denominator, unrelated to §2's Z. W resets in §5. A direct level `k≡3 mod 4`, `0<k<p`, has `x=(p+k)/4`. Use [CHARGE](../z129/CHARGE.md) §1 with `x=Gdv, u=d y, (v,y)=1`, credit `Gd`, debt y. For the input Type II lift, `k|p+4Gu²` is equivalent to `k|v+d y²` by `p≡4x mod k` and `(k,xp)=1`. Write

    S=d y²,    k h=v+S,    n=4Gd h−1,    n v=h p+S.                   (1)

Then `n k=p+4Gu²` by (1), so n is the complementary label. Take **any** direct level `q` (even `q=k`), `X=(p+q)/4=F i b`, root `i z`, `(b,z)=1`, of Type I: `q|1+4F i² z²`. Then `q|b+p i z²`, so

    q j=b+p i z²,    L=(1+4F i² z²)/q,    i z²+j=b L,
    p L+1=4F i j,     credit F i,          debt z.                      (2)

These are equalities, by substitution. At `z=1`, the paid denominators are `F i b, F j b, p F i j` and the opposite orientation swaps i and j, leaving b unchanged. Equivalently, on the primary `L` the split uses the **exact** complementary pair `i,j` of `(pL+1)/(4F)`, with `i+j=b L`. Conversely those data with `4F i b−p` direct give (2) at `z=1`. In fact any Type I payment has a direct orientation: writing the denominators as `X,Z,pD` with `p∤XZ`, the equation gives `4D=pL+1` and `1/X+1/Z=L/D`; sorting `X≤Z` gives `X≤2D/L=p/2+1/(2L)` with `L≡3 mod 4`, hence `X<p/2`, and `1/X<4/p` gives `X>p/4`. Reduce `X/Z=i/j` with `(i,j)=1`. From `D(i+j)=L i j (X/i)`, we get `ij|D` by coprimality and `L|i+j` since `(L,D)=1`. Thus `D=F i j` and `X=F i b` with `i+j=b L`. No character bit gives the pair. For an alternative test at a fixed `q,X` see [CRTWIND](../z115/CRTWIND.md) §1: at `z=1` the exact divisor `F i²` of `X²` has complement `F b²`, since `qL−1=4F i²`. Only `F i`, not all of X, is credited in (2).

## 2. A two-sided overlap bound

Suppose `S>h` and `y>1` in (1). Take any direct Type I lift (2) with `h q≠S`. Retention of `Gd`, minimality and a price bound are **not required**. Let

    A=(v,X),      B=(v,b)=(A,b),       R=A/B.

Then

    B³ ≤ max(S³, 2 h p² z²),       A⁵ ≤ 8 h³ S² p⁴ z⁴.                (3)

Coverage `y|F i` in the direct orientation suffices for `h q≠S`: it implies `(q,y)=1` and thus this inequality since `y|S` and `(h,y)=1` by (1). The latter coprimality follows from `(v,y)=1`.

**Proof.** From (1), `A|h q−S=4hX−nv`. If `h q<S` then `B≤A≤S`; (3) follows from `S=kh−v<hp`.

Otherwise set `r=(h q−S)/A>0`. From (2) and `X<p/2`,

    F b² q L = F b²+4X² z² ≤ 2p² z².

Thus `B³≤A b²≤r A F b² L≤2h p² z²`. To count overlap with **any** factor of X, not just b, note `R|F i`: at each prime, writing `a,β,c` for the valuations of v,b,Fi respectively, the valuation of R is `min(a,β+c)−min(a,β)≤c`. Now (2) gives `R|p L+1`. Since `R|hp+S`, we obtain two positive integers

    I=F i/R,     Z=(S L−h)/R.

Eliminate q using `(S+r A)L=h(1+4F i² z²)` and `A=B R`:

    R (4h S I² z²−F r B Z) = F (S Z+r h B).                          (4)

In particular the coefficient on the left cannot vanish. Put `U=2h S p² z²/A²`. Since `Z≤S L/R` the size bound gives `r F B Z≤U` (use `B²≤b²`). Hence

    A ≤ F B (S Z+r h B) ≤ S U + h U² ≤ 2h U²,

because `B≤rFB≤rFBZ≤U` as `Z≥1`, and `U≥S` as `A≤X<p/2`. This proves (3). ∎

**Application.** This is an implication for **each** input of the following shapes from [HUB](../z132/HUB.md); existence is separate. In this list `b₀` denotes HUB's b, not (2)'s uncredited b.

* §1 lift `(H,b₀)` at `k₁`: `G=g`, `d=H/g`, `y=b₀`, `n=m=4H−1`, `S=(H/g)b₀²=p^(.15+o(1))`.
* §5 further lift with `G=e`, `e|b₀`: `d=b₀s/e`, `y=c`, `n=n_s=4b₀s−1`, `S=(b₀s/e)c²`. Allow the whole range `exp(w^{3/2})≤e≤b₀` of the selected coefficients (HUB's w); here `p^(.10+o(1))≤S≤p^(.15+o(1))`, without requiring e subpower.

In both cases `h=1`, `Gd,y=p^(.05+o(1))`, `v=p^(.95+o(1))` by (1), and the side conditions `S>h,y>1` hold eventually. At every such input, for `q≠S`, (3) is increasing in S and gives `A≤p^(.86+o(1)), B≤p^(2/3+o(1))` for payment, and `A≤p^(.90+o(1)), B≤p^(.70+o(1))` even for `z≤y`. This is uniform in the post-arrival choices of (2). In these ranges neither `b=v` nor `v|Fi` is possible. Keeping the old second denominator **exactly**, `pGdh=pFij`, is also impossible when `n<p`, since it would require `p|n` by (2); this last argument does not address divisibility. Nothing here limits routes with small A.

## 3. Inverting the bound

The estimates do not simply reflect a ban on sharing. Here is a sufficient backward test giving `r=1` in §2. Choose `y>1`, d and I such that

    G=h=1,   n=4d−1,   S=d y²,   y|I,   V=(4I−1)/n integral.

Choose `F,L,R` with `L≡3 mod 4`, `R|S L−1`, and require the following entries to be positive integers:

    Z=(S L−1)/R,    i=I R/F,     B=(4 I² R−F Z)/(F L),
    A=B R,          v=V A,       p=(4I−1)A−S.                         (5)

Suppose p prime `1 mod 4`, `k=v+S` and `q=A+S` both below p. Then `(v,y)=1` by `p=n v−S` and `p>y`. The input (1) at `x=d v` has credit d and debt y. Its third denominator `pv/y²` is nonintegral since `(v,y)=1`, `y>1`, `p∤y`, using the identity `4/p=1/(dv)+1/(pd)+y²/(pv)`. This is an unrestricted minimum if

    1+16x² y²/k²+4 d² y² < k,       64 x² d⁴ y⁸/k²+4 d⁴ y⁶ < k,    (6)

by CHARGE §3 with initial coefficient 1, root `d y` and gcd d. The Type I payment uses `X=I A=F i B`, `b=B`, `j=B L−i`, credit `I R` divisible by y. Indeed `p=n v−S`, and

    q L=(A+S)L=4F i²+1,             q j=p i+B>0.

Thus (2) applies with `z=1`. The exact overlaps are `A,B` since `(I,V)=1`. No factorization beyond the chosen factors is needed. This changes the input slot x, not only its orientation, if `V>1` (`k−q=(V−1)A`).

**Example (CERTIFIED, replay and independent coverage in §0).** Use `d=y=3,I=267,F=611,L=285767,R=7715708`. Then `V=97`, `Z=1`, `B=12601`, `A=97225636508`, `p=103739754154009≡169 mod 840`, `k=9430886741303`, `q=97225636535`. Trial division by every integer from 2 through `10185271=⌊√p⌋` gives no divisor. Substitution verifies (6) and gives `i=3371676`, `j=3597578291`, paid denominators

    25959244947636, 27698514351428401, 768851583516817102617197454856284.

This does not show anything about asymptotic exponents or representative frequency.

## 4. Conditional sharpness

**Claim.** Assuming Bunyakovsky’s conjecture (one-polynomial Schinzel H), each of the following occurs at infinitely many `p≡1 mod 840`, at unrestricted old minimum `y=p^(.05+o(1))` as in §3:

* (a) `A=p^(.86+o(1))`;
* (b) `B=p^(2/3+o(1))`.

Both have `v=p^(.95+o(1))`, `d=p^(.05+o(1))`, `G=h=1`. Moreover `(d,y)=1`, and the entire old price `d y` divides the new credit. In (b) the final primary L is **fixed**.

**Formulas.** In (5) take

    W=(4λ−1) U+1,    d=λ W,    y=4λ(W+1)−1,
    n=4d−1,          S=d y²,    I=d y (W+nK).

Indeed `(λ,y)=1`, `(W,y)=(W,4λ−1)=1`. Also `y W=n(W+1)+1`, so `4I≡1 mod n` and `V` is integral. Since `d y|I` the desired coverage follows. Use polynomials in a single variable t, of positive leading coefficients except for a zero K.

(a) Fix the prime `F=839`. Take λ,U of degrees 1,3 and `K=0`; thus d,y have degree 5 and I degree 14. Take

    L=4I²+F,      R=S L−1,     Z=1,       B=(4 S I²−1)/F.

The B formula equals (5) since `4 I² R−F=(4S I²−1)L`. Thus R,B both have degree 43, A degree 86, p degree 100.

(b) Fix the prime `L=839`, take `F=11`, and choose λ,U,K of degrees 1,1,11. Then d,y have degree 3 and I has degree 20. Use

    R=1,      i=I/F,     B=(4F i²+1)/L−S.

This gives B and A of degree 40, p degree 60. In both cases the degrees imply the proposed exponents. For large positive t, `k,q<p`, and (6) holds since `x/k≤d`, `d≍y`, the two left sides are `O(y¹⁴)` and `k≍y¹⁹`.

**Specialization and congruences.** Put `M=(839·∏_{ℓ≤100, ℓ prime} ℓ)³`, `w=M t`. Use `λ=w+c₁`, `U=w³+c₂` in (a); `λ=w+c₁`, `U=w+c₂`, `K=w¹¹+c₃` in (b). Choose the constants by CRT. In both cases take `c₁` zero modulo the cubes of all primes through 100. In particular `840|d`.

* In (a) set `(c₁,c₂)≡(1,629) mod F`. Then `(W,d,y,I,S)≡(210,210,4,210,4)`, so `4S I²≡1 mod F`. Both B and i are integral polynomials as `F|R` too. Here `p≡−4 mod F`. Since `(d,F)=1`, `A≡1/F mod d` and `p≡−1/F mod d`, giving the hard class and no fixed divisor through 100.
* In (b) `11|d`, so i is an integral polynomial. At L take `(c₁,c₂)≡(1,0) mod L²`, giving `d≡1`, `y≡7`, `n≡3`. Use c₃ to prescribe i modulo `L²` as a lift of 177 with `4F i²+1≡0 mod L²`. Indeed `44·177²+1≡0 mod 839`, the derivative is a unit, and the coefficient of K in i is a unit. Thus B is integral and `p≡−4I S≠0 mod L`. Since `d|F i²`, `A≡1/L mod d` (here `(d,L)=1`), giving `p≡−1/L mod d`, again as required.

These constant-modulus divisibilities of polynomials hold coefficientwise because the moduli divide M. Any other prime exceeds the degree of p and does not divide the leading coefficient (by the formulas, only primes dividing `2 M` can enter the leading coefficients). Hence no fixed prime divisor.

**Irreducibility certificate.** At 101 prescribe `(c₁,c₂)≡(0,2)` in (a), `(c₁,c₂,c₃)≡(0,0,0)` in (b). The change `w=M t` is invertible there. The following polynomials f, respectively `F p` and `F L p` modulo 101, are irreducible of degrees 100 and 60, implying irreducibility over the rationals. Small check: Python FLINT 0.9.0 `nmod_poly.factor()` gave one full-degree factor to exponent one for each; SymPy 1.14.0 `Poly(...,modulus=101).is_irreducible` gave true for both. Reproduce in `𝔽₁₀₁[w]`:

    (λ,U,K) = (w,w³+2,0) or (w,w,w¹¹)
    W,d,y,n,S,I as above
    (a) f=(4I−1)(4S I²−1)(S(4I²+839)−1)−839 S        [leading 13, constant −1]
    (b) f=(4I−1)(4I²+11)−4I S·11·839                 [leading 70, constant −11]
    N=degree(f); u=w
    for j=1..N:
        u = u^101 mod f
        if j=N/r for a prime r|N: check gcd(u−w,f)=1
    check u=w

Bunyakovsky’s conjecture now supplies infinitely many positive t with p prime in each case. ∎

Replay §§3–4 (trial division, exact CRT polynomials, content, fixed divisor and mod-101 irreducibility in both t and w):

```sh
ulimit -v 850000 && timeout 60 uv run --offline --no-project --with python-flint==0.9.0 python -B scripts/z133_cross.py
```

## 5. After a successful switch, can the other orientation pay?

This is a different question from §2. Suppose a **fresh** Type I recipient has already been found, say at a small q with full credit (`b=1` in (2)). Drop any assumptions on (1). We test payment after switching while keeping just the newly obtained p-slot, not a slot of the old II lift. No requirement about covering z or the previous debt. Put

    X=(p+q)/4=F i,     a=i z²,      j=(p a+1)/q,      L=j+a,
    D=X j=(pL+1)/4,    qL=1+4X a,   4/p=1/X+1/(pD)+z²/(F j).          (7)

Assume `z²∤F`, i.e. genuinely unpaid since `(j,z)=1`. Any payment keeping `pD` has to be Type I: `L/D` has denominator prime to p, and if a p-multiple occurs in its two-unit split then both terms' denominators are p-multiples. This would give three such multiples, impossible. Thus by §1 we need the actual factorization

    D=E r s,     r+s=c L.                                             (8)

Both orientations matter: in the following per-factor bounds one is not free to put a large prime into whichever slot is preferred. The new direct denominator may change and (8) need not retain any displayed coefficient.

**Three necessary tests, pointwise.**

1. `4 q² F max(1,5F/z²)>p`.
2. Put `H_u=X/(X,u)`, `J_u=j/(j,u)`. For **each** `u=r,s`,

       H_u⁴ > p/(20 q a),         J_u⁴ > p a/q³.                       (9)

3. `max(a H_E,4H_E²)≥L` and `J_E²>p a²/q³`.

In particular if `p a≥q³`, no prime factor of j exceeds `j (q³/(p a))^(1/4)`: that prime would have to go in E,r or s. Mere compositeness of j is not enough: `p=577,q=3,X=145,F=29,i=5,z=7` gives `j=47122=2·23561` with the latter factor prime (trial division through 153), violating this condition since `p a>16 q³`. Similarly if `p≥20 q a`, no prime factor of X exceeds `X (20 q a/p)^(1/4)` (test 3 also rules it out in E since `L>p a/q` and `a≥4`). No assumptions on smoothness are made in deriving these tests.

**Proof of 1.** Choose `r≤s`. Then `Y=E r c` is direct, `q′=4Y−p`, `q′L=1+4E r²`. Write `W=E c²≤Y²`. Competing for the same L gives

    (q′ W z²−q F)(p+q)² = F(q′−q)[q(2p+q+q′)−4W],                  (10)
    q′ W z² ≤ 5 q F.

Indeed compare `4F q L=(p+q)² z²+4F` with `4W q′L=(p+q′)²+4W`, using `4W<p²`. In particular `4W≤20qF/(q′ z²)<qp` by `F<p/2`, `q′≥3`, `z≥2`, so the bracket is positive and `<4qp`. If `q′=q`, then `F=W z²`, excluded. Therefore the integer coefficient on the left has absolute value at least one, whence `p<4q F |q′−q|`. The second part of (10) gives 1.

**Proof of 2.** Name the tested endpoint s (not necessarily larger). For the X overlap write `X=m H`, `s=m J` with `m=(s,X)`. Then `(H,J)=1`, `E r J=H j`, `J|j`. Reducing `4a X=q L−1` gives `L|4a H r−J`. Here `J≤j<L`, and equality to zero is impossible because `(j,a)=1`, `a>1`. Thus `4a H r−J=w L` for **positive** w. Eliminating r gives

    (4a H²−w E J) j = E J(J+a w).

Hence `w E J<4a H²` and `p a/q<j<(4a H²)²+4a² H²≤20 a² H⁴`, proving the first bound of (9).

For the j overlap reset `m=(s,j)`, `j=m J`, `s=m H`. Then `E r H=X J`. Put `Δ=c J−H`; now `r=a c+m Δ`. If `Δ=0`, then `r=a c`, `s=j c`, forcing `a c²|X`, contrary to `z²∤F`. If `Δ>0`, use `q J r=q a H+(1+4X a)Δ` to obtain

    r(q J²−4E H a Δ) = J(q a H+Δ).

Thus `4E H a Δ<q J²`, and `r≥m Δ` implies `j≤J²(1+q a H/Δ)<q²J⁴` using `q≥3`. If `Δ<0`, then `a c>m`, so `c>p/(qJ)`. The denominator `Y=E r c=X J c/H` satisfies `Y<X`, so is direct in **this** orientation. Hence

    j ≤ L−1 ≤ (4Y−p)L−1 = 4E r² < p²/c² < q²J².

These inequalities imply the other bound in (9) in both cases.

**Proof of 3.** Take `r≤s` again. Write `E=m K`, `X=m H`, `m=(E,X)`. Comparing `4a X≡−1≡4E r² mod L` gives `L|a H−K r²` by cancelling m, a unit since `m|D`. Equality `a H=K r²` would give `E r²=X a`, so `(4Y−p)L=q L`, impossible by 1's proof. Since `E r≤D/s≤2D/L<2X`, `K r²<4H²`. This proves the H bound. Now write `E=m K`, `j=m J`, `m=(E,j)`. Then `L|J−4K a r²` as `j≡−a mod L`. Again `J≤j<L` and `(J,a)=1`, so `4K a r²>L`. Thus

    p a/q < L < 4K a r² < p² a/m² < q² J²/a,

using `E r≤Y<p/2`. This proves 3. ∎

**Significance.** At `q,z=p^(.05+o(1))` test 1 excludes rescue for `F≤p^(.5−ε)`, any fixed `ε>0`; (9) tests the two actual factors also when `F` is much larger. These are size and occurrence restrictions on the full-credit route, not a claim that one of them must fail. For example `p=409,q=95,X=126,F=126,i=1,z=6` gives `j=155,L=191,D=19530` and does pay at `(E,r,s,c)=(21,5,186,1)` (not the small-q regime). Even `z|X` would be necessary to cover z at the new credit while keeping `pD`, since `(z,j)=1` and that credit divides D. The estimates need no such coverage. They do not address abandoning `pD` or a first Type I lift already paid.
