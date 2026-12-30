# CROSS — what survives in a Type II → I switch?

## §0

Result: At the HUB arrivals a Type I payment covering the preceding debt can keep at most `p^(.86+o(1))` of the old uncredited `v=p^(.95+o(1))` as a common divisor with its **entire new direct denominator**, or `p^(2/3+o(1))` with its new uncredited factor. A strict debt drop instead of payment still costs a power in each bound.

Result: Both exponents are sharp at the numerical scales of §§1–2, on **different** input families of genuine unrestricted old minima. This does not claim sharpness on the actual HUB support. The exact inverse test (§3) has one small unconditional example; the prime families (§4) are conditional.

Result: Separately (§5) for a fresh full-credit Type I arrival, retaining its p-slot through to payment forces each side of its cofactor split to release large divisors in the indicated ranges. This uses the complementary divisor, not a sign criterion.

Label: PROVED elementary (§§1–3,5, application uses only the displayed parameter ranges in [HUB](../z132/HUB.md) §§1,5, not a population lower bound; §3 lock relative to [CHARGE](../z129/CHARGE.md) §3). §4 CONDITIONAL on Schinzel H, relative also to Hilbert irreducibility over the rationals, Hensel, CRT and §3.

Scope: At each prescribed prime `p≡1 (4)`, both types use the direct-level convention below. The switch can release old credit and replace every denominator. No bound on a switch with small overlap, no universal ES conclusion. No claim about the other, possibly nondirect, denominator of a Type I payment unless explicitly indicated. §4 engineers p from a payment, not a way of forcing the payment at a prescribed input.

Review: none

Triage: BARRIER-SCOPED (cofactor recycling; compare [FREE](../z131/FREE.md) §§1–4, which bounds common divisors of **levels**, not these denominators).

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|No launch split prime `3 mod 4` for `−p` at an odd unit square. In §4(a) `p≡−1 mod 839`, and in §4(b) `p≡−1/839 mod 11` is nonsquare. No positivity via the elementary bounds.|
|F2 numerator eight|The numerator 4 occurs in the levels, labels and split; no analogous payment for `8/131,8/241` is asserted.|
|F3 composites|Primality is used for the unit and type tests; no prediction for 4545.|
|F4 restricted|Neither ★ nor the López or single-field lines are inferred, including at 409,2521,3361.|

There is no averaging, also near squares. The intended new step would be a forced *actual* complementary divisor paying at a second level. The bounds instead restrict which part of the old factorization can supply one.

## 1. Interface at fixed p

All parameters positive integers. A direct level `k≡3 mod 4`, `0<k<p`, has `x=(p+k)/4`. Use [CHARGE](../z129/CHARGE.md) §1 with `x=Gdv, u=d y, (v,y)=1`, credit `Gd`, debt y. For the input Type II lift, `k|p+4Gu²` is equivalent to `k|v+d y²` by `p≡4x mod k` and `(k,xp)=1`. Write

    S=d y²,    k h=v+S,    n=4Gd h−1,    n v=h p+S.                   (1)

Take **any** other direct level `q`, `X=(p+q)/4=F i b`, root `i z`, `(b,z)=1`, of Type I: `q|1+4F i² z²`. Then `q|b+p i z²`, so

    q j=b+p i z²,    L=(1+4F i² z²)/q,    i z²+j=b L,
    p L+1=4F i j,     credit F i,          debt z.                      (2)

These are equalities, by substitution. At `z=1`, the paid denominators are `F i b, F j b, p F i j` and the opposite orientation swaps i and j, leaving b unchanged. Equivalently, on the primary `L` the split uses the **exact** complementary pair `i,j` of `(pL+1)/(4F)`, with `i+j=b L`. Conversely those data with `4F i b−p` direct give (2) at `z=1`. In fact any Type I payment has a direct orientation: writing the denominators as `X,Z,pD` with `p∤XZ`, the equation gives `4D=pL+1` and `1/X+1/Z=L/D`; sorting `X≤Z` gives `X≤2D/L=p/2+1/(2L)` with `L≡3 mod 4`, hence `X<p/2`. Reduce `X/Z=i/j` with `(i,j)=1`. From `D(i+j)=L i j (X/i)`, `ij|D`, so `D=F i j` and `X=F i b` with `i+j=b L`. No character bit gives the pair. For an alternative test at a fixed `q,X` see [CRTWIND](../z115/CRTWIND.md) §1: here the exact divisor `F i²` of `X²` has complement `F b²`, since `qL−1=4F i²`. Only `F i`, not all of X, is credited in (2).

## 2. A two-sided overlap bound

Suppose `S>h` and `y>1` in (1). In (2) require `y|F i`, but **no** retention of `Gd`, minimality or price bound. Let

    A=(v,X),      B=(v,b)=(A,b),       R=A/B.

Then

    B³ ≤ max(S³, 2 h p² z²),       A⁵ ≤ 8 h³ S² p⁴ z⁴.                (3)

In fact the estimates need only `h q≠S`, in place of `y|F i`: coverage implies `(q,y)=1` and thus this inequality since `y|S` and `(h,y)=1` by (1). The latter coprimality follows from `(v,y)=1`.

**Proof.** From (1), `A|h q−S`. If `h q<S` then `B≤A≤S`; (3) follows from `S=kh−v<hp`.

Otherwise set `r=(h q−S)/A>0`. From (2) and `X<p/2`,

    F b² q L = F b²+4X² z² ≤ 2p² z².

Thus `r A F b² L≤2h p² z²`, proving the B bound. To retain part of v in **any** factor of X, not just b, use the other orientation in (2): `R|F i`, so `R|p L+1`. Since `R|hp+S`, we obtain two positive integers

    I=F i/R,     Z=(S L−h)/R.

Eliminate q using `(S+r A)L=h(1+4F i² z²)` and `A=B R`:

    R (4h S I² z²−F r B Z) = F (S Z+r h B).                          (4)

In particular the coefficient on the left cannot vanish. Put `U=2h S p² z²/A²`. Since `Z≤S L/R` the size bound gives `r F B Z≤U` (use `B²≤b²`). Hence

    A ≤ F B (S Z+r h B) ≤ S U + h U² ≤ 2h U²,

because `U≥S`. This proves (3). ∎

**Application.** Either the second or the third displayed lift of [HUB](../z132/HUB.md) §§1,5 has `h=1`, `G=p^o(1)`, `d,y=p^(.05+o(1))`, `v=p^(.95+o(1))`, `S=p^(.15+o(1))`; this follows from `n=4Gd−1` and (1). In particular all side conditions above hold eventually. At every such input (3) gives the §0 payment bounds, and `A≤p^(.90+o(1)), B≤p^(.70+o(1))` even for `z≤y`. This is uniform in the post-arrival choices of (2) and does not infer a scarce success merely by comparing populations. A proposed switch using the same uncredited factor v as b cannot do it; letting b change but carrying v into the **credited** part is not enough either. Even carrying the old second denominator `pGdh` into a Type I payment is impossible when `n<p`, since it would require `p|n` by (2). Nothing here limits routes with small A.

## 3. Inverting the bound

The estimates do not simply reflect a ban on sharing. Here is a sufficient backward test giving `r=1` in §2. Choose `y>1` and `T≥0`, put

    G=h=1,   d=y,   n=4y−1,   S=y³,   I=y(1+nT),   V=(4I−1)/n=1+4yT.

Choose `F,L,R` with `L≡3 mod 4`, `R|S L−1`, and require the following entries to be positive integers:

    Z=(S L−1)/R,    i=I R/F,     B=(4 I² R−F Z)/(F L),
    A=B R,          v=V A,       p=(4I−1)A−S.                         (5)

Suppose p prime `1 mod 4`, `v` coprime to y, `k=v+S` and `q=A+S` both below p. Then the input (1) at `x=y v` has credit and debt both y. Its third denominator `pv/y²` is nonintegral (`p>y`), using the identity `4/p=1/(yv)+1/(py)+y²/(pv)`. This is an unrestricted minimum if

    1+16x² y²/k²+4 y⁴ < k,       64 x² y¹²/k²+4 y¹⁰ < k,           (6)

by CHARGE §3 with initial coefficient 1, root `y²` and gcd y. The Type I payment uses `X=I A=F i B`, `b=B`, `j=B L−i`, credit `I R` divisible by y. Indeed `p=n v−S`, and

    q L=(A+S)L=4F i²+1,             q j=p i+B>0.

Thus (2) applies with `z=1`. The exact overlaps are `A,B` since `(I,V)=1`. No factorization beyond the chosen factors is needed. This changes the input slot x, not only its orientation, if `T>0` (`V=1+4yT>1+nT`).

**Example (integer check).** Use `y=3,T=8,F=611,L=285767,R=7715708`. Then `I=267`, `Z=1`, `B=12601`, `A=97225636508`, `p=103739754154009≡169 mod 840`, `k=9430886741303`, `q=97225636535`. Trial division by every integer from 2 through `10185271=⌊√p⌋` gives no divisor. Substitution verifies (6) and gives `i=3371676`, `j=3597578291`, paid denominators

    25959244947636, 27698514351428401, 768851583516817102617197454856284.

This does not show anything about asymptotic exponents or representative frequency.

## 4. Conditional sharpness

**Claim.** Subject to the inputs in §0, each of the following occurs at infinitely many `p≡1 mod 840`, at unrestricted old minimum `y=p^(.05+o(1))` as in §3:

* (a) `A=p^(.86+o(1))`;
* (b) `B=p^(2/3+o(1))`.

Both have `v=p^(.95+o(1))`, `d=y`, `G=h=1`, hence the same exponents of all the sizes in §2. In (b) the final primary L is **fixed**. The equality `d=y` is special, not hypothesized in §2.

**Formulas.** Use two specializations of (5). Polynomial degrees below are in a single unbounded variable t; y,T have positive leading coefficients.

(a) Fix the prime `F=839`. Choose y,T of degrees 5 and 4 respectively, making I of degree 14. Take

    L=4I²+F,      R=S L−1,     Z=1,       B=(4 S I²−1)/F.

The B formula equals (5) since `4 I² R−F=(4S I²−1)L`. Thus R,B both have degree 43, A degree 86, p degree 100.

(b) Fix the prime `L=839`, take `F=11`, and choose y,T of degrees 3 and 14. Then I has degree 20. Use

    R=1,      i=I/F,     B=(4F i²+1)/L−S.

This gives B and A of degree 40, p degree 60. In both cases the degrees imply the proposed exponents. The leading coefficients are positive for large positive t, `k,q<p`, and (6) holds since `x/k≤y`, the two left sides are `O(y¹⁴)` and `k≍y¹⁹`.

**Irreducibility before specialization.** With I an independent indeterminate, the respective expressions for p are

    (4I−1)(4S I²−1)(S(4I²+F)−1)/F − S,
    (4I−1)(4I²/F+1)/L − 4I S.

Both are primitive in S over `ℚ[I]`: in (a) the constant is `(4I−1)/F` and the linear coefficient does not vanish at `I=1/4`; in (b) the constant is nonzero at `I=0`. For (a) the quadratic in S has discriminant, after multiplying the polynomial by F,

    [(4I−1)(8 I²+F)+F]²−16 I²(4 I²+F)(4I−1)²
      = F²(4I)² + 16F I²(4I−1).

This is not a square in `ℚ(I)` (a simple linear factor). Its root has norm `1/[4 I²(4I²+F)]`, not a cube by the valuation at I. Thus the root cannot be a cube in the quadratic extension. Adjoining a cube root therefore has degree three over that extension, proving irreducibility upon `S=y³` in (a). In (b) the unique root has a simple pole at I, and the same cubic test applies. Thus both are irreducible in `ℚ[I,y]`.

Substitute `I=y(1+(4y−1)T)`: this is an invertible linear change over `ℚ(y)`, and possible new content can occur only at `y=0,1/4` by invertibility after localization. Neither gives zero identically: at the first I is zero and p nonzero; at the second I equals `1/4` and `p=−S≠0`. Thus we have irreducibility in `ℚ[y,T]`.

**Specialization and congruences.** For the degrees e,f prescribed in each case put `y=(M t)^e+c`, `T=(M t)^f+c′` with `M=(839·∏_{ℓ≤100, ℓ prime} ℓ)³`. These translations are an automorphism after adjoining t, so the resulting polynomial is irreducible over `ℚ(c,c′)` as a polynomial of positive degree in t. By Hilbert irreducibility fix integral c,c′ in the following progressions preserving irreducibility (use the affine changes in c,c′ parametrizing the progressions before specialization). Take c zero modulo the cubes of all primes through 100. In particular `840|y`.

* In (a) put `y≡1 mod F` and choose T so `I≡1/2 mod F`; `n≡3 mod F` is a unit. Then R and `4S I²−1` are both zero modulo F, so B,i are integral polynomials. Here `p≡−1 mod F`. Since `(y,F)=1` and `A≡1/F mod y`, `(v,y)=1` and `p≡−1/F mod y`, giving the hard class and no fixed divisor through 100.
* In (b) `11|y`, so i is an integral polynomial. At L take `y≡1 mod L²` and prescribe i modulo `L²` as a lift of 177 with `4F i²+1≡0 mod L²`. Indeed `44·177²+1≡0 mod 839`, the derivative is a unit, and T is free to prescribe i. Thus B is integral and `p≡−4I S≠0 mod L`. Since `y|F i²`, `A≡1/L mod y` (here `(y,L)=1`), giving `(v,y)=1` and `p≡−1/L mod y`, again as required.

All divisibilities of polynomials here hold coefficientwise because the prescribed moduli divide M. Any other prime exceeds the degree of p and does not divide the leading coefficient (by the formulas, only primes dividing `2 M` can enter the leading coefficients). Hence no fixed prime divisor. Schinzel H supplies infinitely many positive t with p prime. This proves the claim. ∎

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
