# WRAP — losing the funded modulus, including on the other faces

## §0

Result: For §1’s short positive defect, outside power exceptions **every** denominator w of **every** solution loses a factor `>X^β`, `β=min(ρ,1/4−δ)/100≤1/400`, of the projected modulus D in `4w−p`, even for unbounded static and inverse labels and the larger p-free leg. §6 realizes D-keeping wraps on the exceptional set for `δ=1/8, 0<ρ≤1/(50L)` (L a Linnik exponent), constructing p after the geometry.

Label: PROVED relative to elementary divisor estimates, §1's smooth-divisor corollary also Mertens, prime populations in §§1,6 also fixed-progression PNT and §6 Linnik, Hensel and reciprocity. No assumption on RECUR's analytic supply. No priority claim.

Scope: A method obstruction on actual solutions, not ES failure. The exceptional set need not omit a prescribed prime. No lower bound for ES solution counts, no limit on changing the modulus completely.

Review: Independent hostile cross-lab Opus reviews, all ACCEPT-WITH-FIXES.

* [A](../../data/z136/xreview/REVIEW_WRAP_OPUS.md) `d2d3bdb98` and [B](../../data/z136/xreview/REVIEW_WRAP_OPUSB.md) `f352e48f6` on `95626ddb2`: hand checks of §§0–5 including all branches, cost exponents, the double-spacing balance and the RECUR parameter match, plus the **superseded** §6. Both replayed key identities symbolically; A also checked 20,000 spacing samples and completeness at six small primes. Both flagged the old example's missing coprimality normalization, corrected in `cf77e81d4`.
* [C](../../data/z136/xreview/REVIEW_WRAP_OPUSC.md) `0846577e6` on `cf77e81d4`: revised §§0,6 including normalization and both Linnik steps, §1 application, E=1 and orientation; spot checks only in §§2–5, not the cost sums. Toy §6 replay at `i=13` with probable primes and `N′=8`, not at the theorem's sizes.
* No numerical check of the asymptotic savings, priority search or re-audit of RECUR’s analytic supply here. Post-review clarifications not separately audited.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** At a prescribed prime `p≡1 (8)` take `s≡3 (4)`, `0<s<p`, `C=(s+1)/4`. In [RECUR](../z135/RECUR.md) the marked data are

    p+4q²E = s m,      D=m+4q²,      R=E D,       x=(p+R)/4=m(s+E)/4.

For `a₀=q²E<s`, a positive `T≡a₀ mod s` dividing `C²` pays `pC`. Indeed the remaining term `s/(pC)` splits using the ratio `pC/T≡−1 mod s`, its reduced numerator times denominator dividing `pC`. For `q⁴|C` and q prime this even funds two q's by RECUR §0. I tried the **other** representatives, not just `T=a₀`. A particularly relevant one is

    T=q²(s+E),       V=4T,            p+V=s D.                         (1)

If `T|C²`, it pays not only the static slot but also the **direct** slot `(p+D)/4`: with `w=pC/T` the latter is `pC(1+1/w)/s=(pC+T)/s`; the other denominator is `pC(1+w)/s`. These are integral by the reduced cost and congruence, and `D<p` by `T≤C²` and `3≤s<p`. More generally one might move to a multiple of D, not insisting on keeping the old x, or use a different face. This fails on a wide population even if a small part of D may be lost. Specifically, (2) excludes only labels retaining at least `D/X^β` of D. A wrap `T′=a₀+j s` at the original static label has direct label `m+4j`; (2) does not address it if it loses more than the stated factor of D.

Screens: F1, every prime dividing C has Jacobi symbol +1 at s (reciprocity and the supplement at two), so the exit requires `(p/s)=−1`; impossible at a coprime odd square. F2, `4C=s+1` and the coefficient 4 in (1) are used exactly; no extra even factor or payment at 8/131 or 8/241 follows. F3, primality is needed for the denominator dictionary; no transfer to 4545. F4, no universal claim for ★, López or a fixed field at 409, 2521 or 3361. Upper counts over p are only for testing a method.

## 1. Statement

Fix `0<ρ<δ<1/4`, `β=min(ρ,1/4−δ)/100`. Except at `O_{ρ,δ}(X^(1−β))` primes `X<p≤2X`, `p≡1 (8)`, simultaneously for **all** positive integral data in (1) satisfying

    s≡3 (4),   s≤X^δ,   2≤q≤X^(ρ/100),   q⁴|s+1,    2≤E≤s X^(−ρ),   D integral,

we have, for **every** denominator w of every ordinary positive solution of `4/p`,

    D / gcd(D,4w−p) > X^β.                                            (2)

No primality of q is required. In particular these data cannot pay the projected x itself. Nor can they pay any direct, static or inverse label divisible by D. The condition in (2) is on the **label**, not on the denominator or its factors. Compare [LAST](../z132/LAST.md) §§1–4 at fixed offset 16: we use its eliminations and an extra inverse count by spacing on *two* moduli. Here the offset varies, and we include the large p-free slot. For a different test, keeping a multiple of **m** itself in a bounded p-free slot, see [SQUARE](SQUARE.md) §1 (`8d0be388c`, parallel note; link resolves on joint integration).

**Application.** We use the parameter ranges stated in RECUR §§1,4 only. Its supply theorem is relative to Dirichlet GRH and other inputs there (review owed at our base; [since reviewed](../../data/z135/xreview/REVIEW_RECUR_OPUS.md) at `8a02db753`, see RECUR §0 at `42766c8a3`). Neither (2) nor this range check depends on that analytic proof. For any fixed `δ₀,α` in those ranges, take `δ₀<δ<1/4`, `ρ=δ₀ α/2`. Indeed there `T₀=p^δ₀`, `6T₀/P≤s≤24T₀`, `P≤T₀^(α/8)`, `q²E≤6T₀^(1−α)`, and even in §4 `q⁴≤T₀^(α/1000)`. This covers all aligned squares `h²` there, all residual e, and the full adaptive choice of the other parameters. No condition on `gcd(D,E)` is needed.

The exclusion `E=1` matters: if `E=1`, `4q²|C` already makes `T|C²`. On RECUR's actual family even `E=1` costs power exceptions (possibly a different exponent). Indeed there `P|p+4q²`, `P≥X^c` for some fixed `c>0`, all prime factors of P at most `(log X)^B` with B fixed. The sum of `1/P` over these P is `≪X^(−cθ)` for fixed `0<θ<1/(2B+2)`, by Rankin at `2θ` and the Euler product `exp(O((log X)^(2Bθ)+log log X))`. This suffices for `q≤X^(cθ/2)` by counting integers per class, since `P≤X`. For larger q just use `s|p+4q²`, `s≡−1 mod q⁴`; summing `O(X/s)` over these s costs `O(X log X/q⁴)` per q. Together the two ranges cost `≪X^(1−cθ/2)` primes, without assuming that any data have been supplied. Thus **even on soluble inputs** this approach cannot work universally: e.g. a positive proportion of primes `1 mod 840` have `11|p+1` and hence ★ by `p=4·1·u·3−1−u`, `u=(p+1)/11`.

For orientation, the small static slot itself poses an easier obstruction to *nonlinear* wraps. In RECUR (8), using its `G,u,v,h₁,j`, one has `a₀=G h₁ u+j`, `s=4Guv−1`, `u≥4jv`, hence `h₁<4ηv` when `a₀/s≤η`. The sum of `1/s` over these data at `s≤2X` is `≪η log³ X` by summing `1/(G j v²)` over `G,j,v≤2X` and the allowed `h₁`. Counting integers `p≡−4a₀ mod s` costs `O(X/s)` each. Here `η=X^(−.98ρ)` suffices. This argument alone gives no obstruction after moving off s.

## 2. Denominators and parameters for the proof of (2)

Use letters local to each calculation (in §§4–5 capital C without subscript is the dyadic scale of c, not the original static budget). We use the standard [Elsholtz–Tao parametrization](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt), Props. 2.2 and 2.6, with their d denoted G; we give the prime-case derivation below. For Type II the denominators are

    Gab, pGac, pGbc,         a+b=k c,      4Gab=p+k,
    r=4Gac−1,                r k=p+4Ga².                             (3)

For Type I they are

    Gac, Gbc, pGab,          a+b=r c,      4Gab=pr+1,      a<b,
    k=4Gac−p,   k′=4Gbc−p,   kr=4Ga²+1,   k′r=4Gb²+1,   kk′=p²+4Gc². (4)

All coordinates are positive integers and `a,b,c` pairwise coprime. Indeed p divides some denominator by clearing, but cannot divide all three since `4>3`. Write the two same-kind slots as `paH,pbH` or `aH,bH` with `(a,b)=1`, and the third as x or px. In II put `k=4x−p`; in I `p|4x−1` by clearing, put `r=(4x−1)/p`. Then `kHab=x(a+b)` or `rHab=x(a+b)`. Thus `ab|x`, and `k|a+b` or `r|a+b` since `(k,x)=1` or `(r,x)=1`. This gives the table with `G=x/(ab)` and `H=Gc`. Equal arms would give `a=b=1`, impossible since k or r is 3 mod 4. In (3), `Gab≍X` since `k≤a+b≤ab+1`; in (4), `0<k<p` since `kr=4Ga²+1` and `(k−p)r=2−4Ga(b−a)<0`, so `Gac≍X`. All variables have polynomial size. The labels in (2), after removing p factors coming from the formulas, are exactly `k,4Gac−1,4Gbc−1` in II and `k,k′,r` in I. Here `(p,D)=1` since `0<V<p`.

To violate (2) write

    D=B d,       B≤X^β,         p+V=n d,       n=s B,

with d dividing the relevant label. In particular `n,d` are odd, `(nd,V)=1`, and `(s,E)=1`. Fix B and use dyadic ranges `n∼S, q∼Q` (`Z∼Z₀` means `Z₀≤Z<2Z₀`); set `Z=64 S Q²`, so `V≤Z`. Thus

    X^ρ ≪ S ≤ X^(.25−99β),    Q≤X^(.01ρ),   d≍X/S,    Z²=o(d).

For fixed B there are `≪S/Q³` pairs `n,q` since `n≡−B mod q⁴`. Each allows `≪S X^−ρ` choices of E. We always allow `X^o(1)` for divisor bounds, dyadic subdivisions and constant-degree unit square roots at odd moduli (at most two choices per prime power). All estimates before summing B will save more than `2β` in the exponent.

Two useful exclusions are

* `V j−1 ∤ n` for every positive j;
* `z²−Vz+n/l=0` has no rational root for any positive integer l.

Indeed `n=h(Vj−1)` would imply `hj≪B/q²` and `s|h(4q²E j−1)`, a positive integer `≪B E=o(s)`. In the second case write a root `z=u/v` reduced, taking the smaller so `0<u≤Vv/2`. Then `n v²=l u(Vv−u)`, hence `n=h u(Vv−u)` by coprimality. Now `huv≪B/q²` so `s|h u(4q²E v−u)` whose absolute value is `≪B E+B²=o(s)`. Its vanishing would make u even, impossible since n is odd.

## 3. Two exact exceptions and their costs

Write `C_j=(j+1)/4` for positive `j≡3 mod 4`. We discard the primes for which **some** data as in §§1–2 and **some** j or r satisfy either condition below. The following union counts cost `O(X^(1−β))` primes even after summing B and dyads.

    T|C_j², j|n;        or        T|C_r², r=l d with l|n.            (5)

**Small j.** Write `n=j l`. For `l≥X^(10β)` enumerate `j≤2S X^(−10β)`; T and then q have divisor-many choices. Then `s+E=T/q²` is fixed and s has `O(1+S X^−ρ B/j)` choices by `j|sB`. The cost after summing and choosing `d≪X/S` is `≪X^(1−10β+o(1))`.

For `l<X^(10β)` write `T=F u²` with F squarefree, so `C_j=Fuv`. Then

    F u i = q²(B E−l),           i=B u−4q² l v.

Here i cannot vanish: `B E=l` would give `s=j E` with `(s,E)=1` and `E>1`. It cannot be negative since `F u≥q√s>q² l`. Thus `0<i≤B u X^−ρ`, `u≍q² l v/B`, and `F v²≪S B/(q² l)`. For fixed q,l the number of choices of `v,F,i` is at most

    ≪ ∑_{v≤2X} S B/(q² l v²) · q² l v X^−ρ ≪ S B X^−ρ log X.

They determine u,j,n. Summing q,l and choosing d still costs `≪X^(1−ρ/2)`.

**Large r.** For `H=s+E` put `b(H)=∏_{t|H prime} t^ceil(ν_t(H)/2)`. Then `q b(H)|C_r`, fixing d in one class modulo `4q b(H)` if possible. Since `q b(H)≪Q S≪X/S`, the cost per l is `O(X/(S q b(H)))`. Sum over `l|n` at divisor cost. For fixed H there are `O(S X^−ρ)` choices of s, since `S X^−ρ≫1`. Use `∑_{H≪S}1/b(H)≪log² X` by writing `H=F u²` with F squarefree. The q sum is harmonic. This gives `≪X^(1−ρ+o(1))`.

## 4. Direct and static labels, including the larger Type I leg

**Type II direct.** If `d|k` in (3), then `d|a+b,4Ga²−V,4Gb²−V`. Equality `4Ga²=V` gives `p+V=k r`, `r|n` and `T|C_r²`, discarded in (5); likewise for b. Otherwise one arm is at least `d/2`. Fix G and the other arm, determine d up to divisors, take the large arm in its class, then `k|a+b`. Since `Gab≪X`, counting dyadic boxes and summing `V≤Z` costs `≪X^o(1) Z S`.

**Type II static.** Take either ordering and `d|r`. Then `r b=p c+a` and

    d | a−V c,      4Ga²−V,       4G V c²−1.

The second dividend vanishing gives `r|p+V` by (3), hence the large case of (5). The first vanishing gives the same since `r|(p+V)c`, `(c,r)=1`, and `V|C_r`. For `a≤b` count on `G a c k≪X`: one of a,c is `≫d/Z`; fix G and the other, determine d by divisors and take the large variable in its class. For `a>b` use `G b c k≪X` and `d|(k−V)c−b≠0`. At least one of b,c,k is `≫min(√d,d/Z)≫√d`. For large b or k use `d|4G V c²−1` and then the linear class. For large c fix `G,b,k` and take `d|(k−V)²−4G V b²`, nonzero by odd k; use the unit square roots for c. Thus summing `V≤Z` costs `≪X^o(1) Z X / √(X/S)`.

**Type I direct.** For `d|k` or `d|k′`, write `y=G u c` for the relevant denominator (`u=a` or b), `r₀=4y−p`. Then

    d | c−V u,      4G u²+1,       4G c²+V².

Indeed `r₀|4G u²+1` implies `r₀|p u+c`. Equality `c=V u` gives `p+V=V(4Gu²+1)−r₀`, so `V j−1|n` for `j=(4G u²+1)/r₀`, impossible. Thus one of u,c is `≫d/Z`; the other and G determine d up to divisors. Take the large variable in its class, then `r₀|4G u²+1`. In dyads this costs `≪X^o(1) Y Z² S/X` for `y≍Y`, summed over `V≤Z`. This handles `u=a`; for `u=b` we have `Y≪X²/K` with `k∼K` by (4), since `Gc²≤Gac²≪X²`. So it also handles `K>S Z² X^(5β)`.

Now `u=b` and `d|k′`. Write `c∼C`. If `C>Z X^(5β)`, fix `G,a` and take `k|4Ga²+1`. Then `d|(k−V)²+4G a² V²` by `4G a c≡k−V mod d` and the preceding square congruence. With no unit assumption on a, `4G c²≡−V² mod d` specifies at most `X^o(1)` classes since `(V,d)=1`. Thus the cost is `≪X^o(1) X Z (S/X+1/C)`.

It remains to consider `C≤Z X^(5β)`, `K≤S Z² X^(5β)`. Define

    j=(4G c²+V²)/d,       w₀=a j−n c,      d w₀=a V²+c(k−V).       (6)

If `w₀=0`, then `a|n, c|V²` by primitivity, and `c>aV`. For fixed n,V and those divisor choices k is fixed; `(n/a)|4G c+V²/c` with `(n,c)=1`. Since `G≪X/(ac)`, the count is `≪X^o(1)(1+X/(nc))` per n,V. With `c>V≥4S/B` this costs `≪X^o(1)(S²+XB) X^−ρ`.

If `w₀≠0`, then `a≪C S` since `4G c²≥d−V²≫X/S`. Thus

    |w₀| ≪ C S² Z² X^(5β−1).

Fix `n,V,c,w₀`; then `a j=n c+w₀` leaves divisor-many a,j. Eliminating d from (6) and `k|4Ga²+1` gives

    k | (V a−c)(n(V a+c)−a j).

Indeed `c w₀(4Ga²+1)=j a² k+(V a−c)(n(V a+c)−a j)` by (6).

The first factor cannot vanish: it would make `d|k` by (6) and `(c,d)=1`, already treated. If the second vanishes then `w₀=n V a`, so `p V a=c(k−V)`, impossible since `p∤c`, `0<k<p`. Thus k is a divisor choice, then d follows. The total is

    ≪ X^o(1) (S² X^−ρ) C² S² Z² X^(5β−1)
    ≪ X^o(1) S⁸ Q⁸ X^(15β−ρ−1),

as required. This argument does not bound the height of the larger Type I slot by a constant times p.

## 5. Inverse labels of arbitrary size

Take (4) with `r=l d`; take dyads `G∼F,a∼A,c∼C,k∼K,r∼R`. Thus

    F A C ≍ X,    K ≍ X A/(C R),    l ≍ R S/X,     R ≫ X/S.

There is no smallness assumption on l. We give three counts, combining them only at the end.

**Shortening at small A.** Use the integer of [LAST](../z132/LAST.md) §3 (3), adapted to V:

    e=((k−V)a+c)/d=k l c−n a,        a|e²−V l c e+n l c².            (7)

Indeed `de≡c mod a`, `nd≡V−k mod a`, `e≡k l c mod a`; substituting gives the divisibility. If `e=0` then `c=(V−k)a` and `nd=p+V=(V−k)kr`, impossible by the rational-root exclusion at `z=k`. The dividend in (7) is also nonzero by that exclusion at `z=e/(lc)`. Since `4Ga²=kr−1≥r−1≫X/S` and `Gac≍X`, division gives `C≪S A`. Hence `|e|≪(K+Z) A S/X`. Fixing `n,V,l,c,e` fixes a up to divisors, then k,d,p. Thus for `K>Z` this costs

    ≪ X^o(1) (S² X^−ρ) (R S/X) C (K A S/X) ≪ X^o(1) S⁴ A² X^(−1−ρ).

This suffices if `A≤√X`. If `K≤Z` we will use only the consequence `A≫X/(Z S)` of `e≠0`.

**Spacing.** For fixed positive G the fractions `a/u` with `U≤u<2U`, `u|4Ga²+1` are spaced by `≫1/(U√G)`. For u,v in that dyad one has `(u−v)²≤uv/2`. For distinct pairs the expression

    [4G(av−b u)²+(u−v)²]/(u v)

is a positive integer by the two divisibilities (expand before dividing). Thus a real interval of length H gets `O(1+H U√G)` pairs, also for `u≍U` by a bounded subdivision.

For fixed `n,G,c` (at most `O(S/Q³)` admissible n by counting pairs `n,q`) apply this with `u=d` since

    4G c (a/d)=n+(k−V)/d.

Given `a,d` we have only divisor-many k by (4), then p. The cost is therefore

    ≪ X^o(1) (S/Q³) (F C+√F (K+Z)).                                (8)

For the second use fix also l but not k and take `u=r`. Write `y=a/r<c/2`. Then

    4G y(c−y)=n/l−V/r+1/r²,         J=Gc² l−n.

Since `V<d`, `J≥0`. When `J=0`, n fixes `G,c,l` up to divisors and `G(a−b)²=V r−1`. Thus `r=l d≤nd≪X`, `|a−b|≪√(Z X)`, and this difference fixes r by divisors, hence a,b,p. The total `≪X^o(1) S√(ZX)` suffices.

For `J>0` we have `c−2y≥√(J/(G l))` at every candidate; the left side of the equation for y has derivative `4G(c−2y)` between candidates. So y lies in an interval of length

    ≪ Z/(R G c) · √(G c² l/J).

For fixed `G,c,l` the last square-root weight summed over `n,q` costs `O(S/Q³)`. Indeed it is bounded if `G c² l>4S`. Otherwise for each q sum `O(√(S/J))` over positive `J≪S` in a single class modulo `q⁴`: this costs `O(√S+S/q⁴)`, sufficient as `Q≤S^.01` up to constants. Thus by spacing and (4) the count for positive J is

    ≪ X^o(1) (S/Q³) (R S/X) (F C+√F Z).                            (9)

The closeness on the second modulus is essential: (8) alone need not save at large K.

**Balance.** When `K≤Z`, (8) and `A≫X/(Z S)` give `F C≪S Z`, hence cost

    ≪ X^o(1) (S/Q³)(S Z+√(S Z) Z) ≪ X^o(1) S³.

For `K>Z` only `A>√X` remains, hence `F C≪√X`. The part of (8) without K costs `≪X^o(1)(S√X+S² X^.25)`. Bound the minimum of the K term and (9) by their geometric mean. Since `K R≍X²/(F C²)`, the cost is

    ≪ X^o(1) (S/Q³) √(X S) (F^(.25)/√C+√Z/C)
    ≪ X^o(1) (X^.625 S^1.5 + √X S²).

This saves a power throughout the stated range. Summing B and dyads in §§3–5 proves (2). ∎

## 6. A deformation and the remaining gap

The link with nonlinear wraps is literal: in RECUR (8) try `j=q²`. For `δ=1/8` and every fixed `0<ρ≤1/(50L)`, with L an absolute Linnik exponent, there are exceptional primes in (2) at infinitely many scales, even with prime residual e, an aligned square `h²` and a large smooth divisor P of s. This gives no quantitative lower bound for their number and no claim for ρ close to δ. Here we construct p last, on the classical Type II progression `p≡−16u² mod 16uv−1`. This is **not** a RECUR instance. Besides not forcing a three-prime cofactor `s/P` or a common menu of many s, our h and P exceed the joint size budget: here `h>P`, whereas RECUR §4 needs `h≤T₀^(α/1000)≤P^(16/1000)`. Both marks exceed the individual upper cutoffs for sufficiently small fixed α by the power bounds below.

Use `q=2`. At a given p the following is a sufficient exit: for positive v,H set

    u=16v+H,   s=16uv−1,    C=4uv,   E=1+Hu.

Seek `s|p+16u²`, `s<p`, `4E<s`. Then `T=4(s+E)=4u²|C²`, `T=4E+4s`. In RECUR (8) use squarefree coefficient 1, arms `2u,2v`, `h₁=2H`. The direct k in (3) is D: take `g=gcd(u,v)`, `G=4g²,a=u/g,c=v/g,k=D,b=cD−a`. Indeed `4Gab−p=D` and `(a,D)=1` by `p=sD−16u²` and `u<p`. Dividing u,v by g and putting its square in G is essential for the normalization of (3): `(a,c)=(b,c)=1` and `(a,b)=(a,D)=1`, even when u,v are not coprime. This construction can pay when the **first** representative `4E` fails.

To realize that outcome take `h=5^i` and P the product of primes `≡1 (4)` in `(7,i]`. We take i sufficiently large for `1<P<h` (by PNT `log P∼i/2`) and the size comparisons below. Choose `1≤H≪h⁴` by CRT with

    H≡0 mod 256·3·7·P,            H²≡h²−1 mod h³.

For the latter use a simple root modulo five and Hensel. Take a dyadic power `h^10≤N<2h^10` and put

    v=105 h³ n,         n≡0 mod N,           16v≡1 mod P.

These congruences fix `n≡n₀ mod NP`, with `N≤n₀≤NP−N`. Require the integer

    e=E/h²=(1+H²)/h² + 1680 H h n

to be prime. Its progression is reduced: the constant term is 1 modulo h and a unit at every prime of H, including `2,3,7` and those of P. The value at `n₀` lies strictly between 0 and the modulus since `(1+H²)/h²<1680 H h N`. Thus Linnik gives a **positive** such n of size `h^O(1)`, and `e>H²+1`. Hence `e∤uv` by `E=1+Hu=1+H²+16Hv`: the first representative fails. Meanwhile `256h²|s+1`, `E≡1 mod 256`, `P|s` and `E/s≪H/v≪s^(−1/3)` since `v≥h^13`.

Finally require

    p≡−16u² mod s,             p≡1 mod 840N′,

where `N′` is a dyadic power in `[s^10,2s^10)`. These classes are compatible and reduced since `(s,840u)=1`. With an absolute Linnik exponent `L≥1`, obtain `s^10<p≤s^(12L)` for large i. Thus these are within the hypotheses of (2) at `δ=1/8, 0<ρ≤1/(50L)`, `X=2p/3`: in particular `E/s≪s^(−1/3)≤X^(−1/(36L))`. The direct slot has `D/gcd(D,4Gab−p)=1`, so the constructed primes are among the exceptions, consistent with the upper bound in §1. Also `h,P=p^Θ(1)`, `τ(P)≥exp(c log p/log log p)` for some absolute `c>0`, and all primes of P are `O(log p)`, positive in character at p by reciprocity. The projection itself still needs correction: `R=E D<p` but `4q²/m` misses modulo R. The nonlinear wrap instead pays with the label **D**. Taking p much larger in these classes separately allows `s=p^o(1)`, giving the same mechanism without polynomial smallness of `E/s`. Neither choice gives supply at a prescribed prime.

In particular the bound on loss in (2) is not an absolute prohibition of wrap corrections. To escape on the polynomial-scale packets it is necessary, off the stated exceptions, to change even the best-matching label by more than this divisor loss. I cannot force a wrap after such a change, or after removing the short-defect condition, at a prescribed prime.
