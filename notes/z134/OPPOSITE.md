# OPPOSITE — what survives at the complementary level, and a one-unit change

## §0

Result: For `F=p+V=mD`, V even and `p^o(1)`, `m≤p^(1/5−ε)`, a payment at **any** `p/4<x≤3p/4` divisible by D is possible iff some `m′|m` is `−1 mod 4V`. All such payments are II. Sections 1–3 classify **all** `p^o(1)`-debt lifts at `k=nD+c` with `n>0`, `|c|=p^o(1)` in this x range, including changes of type, coefficient and gcd. Section 4 gives a different Type I exit at `c=−1`: even an odd character trivial on p and **every** divisor of F can coexist with this exit, at unbounded hard primes with arbitrarily many prescribed split factors.

Label: PROVED elementary §§1–3 and §4's exit; the infinite examples in §4 also relative to Dirichlet, quadratic reciprocity, Bombieri–Vinogradov, the classical lower semilinear sieve, upper sieve and Mertens. Comparison with [CHARGE](../z129/CHARGE.md) §3, [GRAFT](../z133/GRAFT.md) §§1–3, [MICRO](../z131/MICRO.md) §5 and [FUSE](../z133/FUSE.md) §1; inverse calculations here are self-contained.

Scope: At each sufficiently large prescribed hard p, including near squares; ε positive and fixed. Prime supply in the examples chooses p **last**, not an assertion about FUSE's incidence weights. Neither a payment nor even a sign at a prescribed bank is forced. No effective onset, priority claim or ES conclusion.

Review: none.

Triage: BARRIER-SCOPED (affine levels); NULL for forcing.

STATUS delta: none.

## 1. Payment and the full affine inverse

Fix a prime p in `{1,121,169,289,361,529} mod 840`, and positive integers

    F=p+V=mD,    V even, V=p^o(1),    m≤p^(1/5−ε),    0<ε<1/5 fixed.

For **any** `p/4<x≤3p/4`, write `k=4x−p`, so `k≡3 mod 4`, `k≤2p`, `(k,4px)=1`. We say x pays if `4/p−1/x` is the sum of two positive unit fractions. Use the usual positive lifts

    x=Gdv,     u=d y,     (v,y)=1,    credit Gd,   debt y,
    I: k|1+4Gu²,             II: k|p+4Gu².

Equivalently `k|v+αd y²`, with `α=p,1` respectively, by multiplying by v, using `4x≡p`, and cancelling units. At `h=(v+αd y²)/k` one has

    4/p=1/x + 1/(pGdh) + α y²/(pGvh).                               (1)

Payment is exactly the existence of debt one: in reverse write the last denominators `C i,C j`, `(i,j)=1`. Then `kCij=px(i+j)`, so `ij|px`, `k|i+j`; if `p|ij` orient them `i=pd,j=v` (I), otherwise `i=d,j=v` (II), with `G=x/(dv)`. No incoming denominator, coefficient or credit is prescribed.

**Cofactor theorem.** There is such a paying x with `D|x` iff

    m′|m,        m′≡−1 mod 4V                                         (2)

for some positive m′. In fact exactly the possible x are `x=(m′+1)(F/m′)/4` with (2); `k=V+F/m′<p` there, and I cannot pay there. In particular this covers either non-p slot of a Type I solution **when in the stated x range**. It does not impose that range on both slots.

**General inverse.** Allow instead `k=nD+c` with integral `n>0`, `|c|=p^o(1)` (zero allowed). First divide m and n by `gcd(m,n)` and multiply D by the same gcd; in the rest of the inverse use the resulting notation, so `(m,n)=1`. Put

    A=mc+nV,      4n x=(m+n)k−A.                                     (3)

For every `y=p^o(1)` all lifts are exactly as follows (as always with `x=Gdv,(v,y)=1`):

* **I:** `nv=A d y²`. Equivalently, for existence at debt y, one needs exactly

      A>0,     n=s y²,     sA|x,      (A,y)=1.                        (4)

  Necessarily `A|m+n` and `A|V−c`. Thus I is impossible at **every** `c>0`. At `c=0` it requires `n=y=1` and `V|x` and these suffice.
* **II:** one of the following two rows, both requiring `A>0`:

      (a) n=1,     4G d² y²=A,             4Gd|m+1;
      (b) 4n G v²=A y²,                    (m+n)v/A integral.         (5)

  For `c≠V` both rows require `4nA | (V−c)² y²`. In particular for `c>0`, `c≠V`, one must have `4mc≤(V−c)² y²`. At `c=0`, **both** rows require `n=1`.

Here and below the asymptotic statements hold uniformly given any fixed subpower upper envelopes for V, `|c|`, y; there is no assumption that n is squarefree or subpower. The division in (3) leaves `n≤3m` since `k≤2p`.

**Proof.** Write `P₀=p^o(1)` in estimates to absorb products of any fixed number of subpower bounds. Then `k≫np/m`, `x/k≪m/n`, `|A|≤m P₀`. For I use `np=mk−A` to get `k|nv−A d y²`. If the dividend is nonzero then `nv≥k/2` or `|A|d y²≥k/2`. In the first range `Gd²≤(x/v)²≪m²`, excluding the original I test by size. In the second, `Gv²≤(x/d)²≪m⁴ P₀/n²`. Multiplying by `4nGv` and using (3) gives

    k | 4n²Gv²+A² y²,

also impossible: the positive dividend is `≪m⁴ P₀=o(k)`, since `m⁵ P₀=o(p)`. Thus `nv=A d y²`. Substituting into the **undilated** quotient gives `h=m d y²/n`, so `n|d y²`. Write `Q=d y²/n`; then `v=AQ` and `(Q,y)=1`. Consequently `y²|n`, `n=s y²`, `d=sQ`, giving (4). Conversely take `Q=1`, `G=x/(sA)`, obtaining `h=m`. Also `A|x`, so `A|m+n` by (3) and `(x,k)=1`. Then `(A,n)=1`, and `A=c(m+n)+n(V−c)` gives `A|V−c`. For positive c one has `A>m+n` since `V≥2`; for zero c one has `n|A` so `n=1`. This gives the stated I consequences.

In II, `k|v+d y²` gives `v≥k/2` or `d y²≥k/2`. In the first range `Gd²≪m²/n²`, hence `k|4nGd² y²−A` forces equality. Now `n(p+4Gd² y²)=mk`, so the **original** divisibility forces `n|m`, i.e. `n=1`; multiplying by n and not returning to this test could create spurious targets. Also `m=4Gdh−1`. Conversely (a) gives the lift. Here `4A|y²(m+1)²` and `c(m+1)=A−(V−c)`, so `4A|y²(V−c)²` (use `4|A`).

In the second range `Gv²≪m² P₀/n²`, so `k|4nGv²−A y²` by (3) and the quotient, again forcing equality. The identity

    4nGv(v+d y²)=(m+n)k y²

then gives `h=(m+n)v/A`, proving (b) in both directions. Thus `hA=(m+n)v`, `4nGvh=(m+n)y²`. At `c=0`, `A=nV`, hence `n|v` and `n|y²` and so `n=1`. At `c≠V`, `m+n | h(V−c)` since `(m+n,n)=1`. Writing `j=h(V−c)/(m+n)` we get `v=jA/(V−c)` and `4nGA j²=(V−c)² y²` as required. ∎

## 2. Undrifted cofactor: the exact obstruction even for nonsquare n

Take `c=V`, so

    H=(m+n)/4,     x=HD,     k=V+nD,     (m,n)=1.

H is integral since D is odd. Conversely if the **original** D divides x, then `n=4x/D−m` before normalization gives this shape: negative n is impossible by size, zero gives even k. In (5a) `n=1` and `Gd² y²=HV`; in particular `Gd|H`. In (5b) write `v=Vj`, `j=h` a positive integer. The identities become

    nGVj²=Hy²,       Vj²|H,       n|y²,       y²/n|D,
    G=H y²/(nVj²),     d=D j/(y²/n).                                (6)

Indeed `(Vj,y)=1`, `(H,n)=1` and `x=Gdv` give all these divisibilities. Conversely these formulas with `(Vj,y)=1` suffice. In particular (b) implies `V|H`. At debt one also (a) forces `V|H` by `Gd|H` and `Gd²=HV`. Thus payment requires `n=1`, `m≡−1 mod 4V`. In reverse at any (2) take `m=m′, D=F/m′, n=1, j=1` in (6). This gives a payment, with `x` divisible by the original D, `m′≥4V−1` and hence `0<k<p` for large p. This proves §1's cofactor theorem.

For `n>1` let `r=sf(n)` be its squarefree part (`n/r` a square), **not** its radical. A subpower debt requires `n=p^o(1)` and

    V|H,      r|D.                                                     (7)

Under these conditions with subpower n the minimum over both types and all lifts is exactly

    y₀=√(nr),     realized with j=1 and credit HD/V.                   (8)

Indeed `n|y²` is equivalent to `y=y₀ l` with l integral, so `y²/n=r l²`; and `(V,y₀)=1` from `V|H` and `(H,n)=1`. Apply (6) and exclude every smaller competitor by §1. The minimum uses a divisor

    m*=m r | F,     m*≡−y₀² mod 4V;                                  (9)

this is exactly GRAFT's donor shape at `k=V+(F/m*) y₀²`, not a new sign-free set of classes. If the **original** m is odd squarefree and the original n is `y²`, `y>1` subpower, normalization by `e=(m,y²)` in original notation leaves `n′=y²/e>1`, `sf(n′)=e`, even if y shares primes with m. Thus when `4V|m+y²` and y is a unit at V, (7) holds and the minimum is y, with the original m in (9). In particular one cannot omit a prime of V just by choosing n nonsquare. The extra primes in (9) must really occur in F.

## 3. Opposite targets: sign versus payment

At `c=0` and `V=4g t₀²`, g squarefree, write `b=4g t₀`. By (5) at debt one, II requires `n=1` and `V/4|x²`, i.e. `b|4x`. The latter equivalence follows prime by prime, using squarefreeness of g. Since `4x=(m+1)D−V` and `(D,b)=1`, this is `b|m+1`. Conversely it suffices with `n=1`: take `G=g,u=t₀`. Type I requires `V|x` so adds nothing to existence here. This is the [FUSE](../z133/FUSE.md) §1 orientation `k=F/m`. The other orientation `k=m` for **small m** is not a large-cofactor level: `m≡−p mod b` suffices at that k by the same lift, but no converse for all lifts there is claimed. In the full divisor set the two target tests are equivalent by complementation (`F≡p mod b`), not necessarily on a small sublist.

For `V` even, `A₀=4V`, denote by `[z]` the residue mod 8 and all Legendre signs on odd primes of V, viewed as a binary vector on units (`8|A₀`). Its kernel consists of the unit squares mod `A₀` by Hensel at odd primes and the dyadic square criterion. All prime factors of F are units here. For any list of distinct prime factors, including every affordable prime if desired, **both** sign tests `−1` and `−p` fail on subset products iff one quadratic character χ modulo `A₀` has

    χ(−1)=−1,     χ(p)=1,      χ(q)=1 for every listed q.               (10)

Indeed this is separation of `[−1]` from the span of the columns and `[p]`: adding this last single vector gives precisely the two possible targets. These are simultaneous subset tests with unrestricted parity; for p hard and q all `7 mod 8`, either target requires an odd number of q. If the only other primes allowed are tags `3 mod 8`, the tags must have even count as well. If the orientations are taken modulo b instead, use the actual unit squareclasses there (at `4∥b` keep only the mod-4 factor). One should not blindly replace `[F]` by `[p]` at `A₀`: for `4∥V` they differ mod 8, though `F≡p mod b`. At `8|V` they agree in the sign group, not necessarily modulo `A₀`. A joint veto on all primes dividing F when `8|V` is therefore just the all-factor negative veto. On a truncated list neither complement nor the vector `[p]` is automatically in the supply.

In (9), even if m is not squarefree, removing squares preserves its vector and gives an actual squarefree divisor. Thus (10) precludes the branch `n>1` when the prime factors of `mr` are listed. For `n=1` a subpower lift of (5a) crediting a positive B requires `4B|m+1`, not just a simultaneous square condition. For `c=V` this branch has `Gd² y²=HV`; its existence need not require `V|H` unless it pays. The negative-square donor can be used after choosing B at a fixed p only if its sign and its **actual** congruence mod B are both achieved. At any positive B coprime to p, if one includes its prime coordinates in a sign comparison, the same character argument applies to the joint unit modulus (use only primes of F not dividing B). Without `(B,p)=1` the second target need not even be a unit.

For the literal Type I donor switch `m≡−p y² mod 4V`, put `G=(m+p y²)/(4V)` and `d=F/m`. The level would be `k=V+p d y²`, never `<p` and even `>2p` unless `d=y=1`. Complementing into a II donor at `F/m` instead requires `−F/m` square (check the dyadic component) and gives `k=V+m y²`, small for m,y subpower. The unrestricted large-level minimum proved here does not transfer to that k. Thus (10) is one obstruction but **absence** of (10) alone does not give a direct unrestricted minimum with the desired credit.

## 4. A negative drift can pay despite the full veto

At `c=−1`, `(m,n)=1`, the exact Type I payment criterion in §1 is

    A a=V+1,     m=nV−A,      4n | (an−1)D−a,                         (11)

with A,a positive. Indeed `A|V+1` in (4), and `4x=A[(an−1)D−a]`. Conversely (11) gives `G=x/(nA)`, `d=n`, `v=A`, `h=m`, `k=nD−1`, so the denominators are

    x,       p G n m,      G A m.

For this implication no asymptotic size restriction is needed if k is in range. The shift price `hv` is `mA`, the lift price `Gu=x/A`; the latter can be very large. Both integral non-p slots can change. One has `D≡−a mod n`, hence `p≡1 mod n`. This is a genuine extra companion condition on the **same** factorization, not a way of specifying n after seeing unrelated divisors of `p−1`. At a FUSE shift `b|V`, `m≡−A mod b` may differ from both payment targets. A character in (10) on these primes then requires `χ(A)=−1` when χ factors through b.

**Infinite separation.** For arbitrarily large fixed primes `r≡3 mod 4`, use `g=1`, `V=4t₀²`, `b=4t₀`, with `r|t₀`. There are choices and arbitrarily large hard p such that (11) pays while `(·/r)` is +1 on p and **every prime of F**, hence vetoes both squareclasses even modulo b. One may require m to be a product of any fixed positive **odd** number of distinct primes `7 mod 8` and any fixed even number of distinct primes `3 mod 8`. They all divide the same F, hence split for `−p`. The parameters through m are fixed before the final prime supply. In particular these are **not** FUSE's asymptotic scale, tag-selection tests, launch or μ.

Take `r>17`, `r≡3 mod 17` as well, by Dirichlet. Then `(17/r)=−1` by reciprocity. Choose `t₀` a multiple of `210r` with `t₀≡2 mod 17`. Thus `840r|V`, `A=17|V+1`, `a=(V+1)/17`. Require

    n≡0 mod 840r,      n≡1 mod V+1.

These compatible classes specify `m=nV−17` in a unit class modulo `V·840r·(V+1)`: on primes of V it is `−17`, on primes of `V+1` it is `−18`, a unit since `6|V`. In particular `m≡7 mod 8`, `(m/r)=1`, `(n,m)=1` and `(n,a)=1`. Choose all but the last `7 mod 8` prime of m (including all desired tags) distinct in their specified mod-8 classes, equal to 1 mod r and prime to the displayed modulus. Choose the last prime by Dirichlet to complete the product in that class. It is `7 mod 8` with positive r-sign. We may take m as large as desired, then n is fixed and `n<m`.

Prescribe `D≡−a/(1−an) mod 4n`, a unit class, so that (11) holds. Then `p=mD−V≡1/(1−an) mod 4n`, hence `p≡1 mod 840r` and D has positive r-sign. For arbitrarily large prime p here, `0<k=nD−1<p`. We still need that every prime of D has positive r-sign. Here is a sieve proof, with all constants allowed to depend on the fixed data.

Refine the D class to a unit class mod W, where W is a multiple of `4n` containing all primes of `mV`; retain `mD−V` a unit there. At new primes of `mV` every unit D works since `(m,V)=1`. Count `N<D≤2N` in this progression with p prime. For bad primes l, i.e. `(l/r)=−1`, outside W, the density for `l|D` is `1/(l−1)`: it adds a single reduced prime class at l to the base class mod `mW` for p. This multiplies at squarefree indices. Use the lower semilinear sieve through `z=N^(.5−δ)` at level `N^(.5−δ/2)` for fixed small `δ>0`. The needed sum of absolute remainders is `≪_C N/(log N)^C` for every fixed C by Bombieri–Vinogradov, since the base modulus is fixed and the progression for p exactly enforces integrality and the class of D. The half-dimension product bound follows by Mertens in fixed progressions (with `1+O(1/log u)` relative error on intervals starting at u); the lower function at `1<s=(.5−δ/2)/(.5−δ)<2` is `2√(exp(γ)/(πs)) asinh√(s−1)` (Friedlander–Iwaniec, *Opera de Cribro*, Thm 11.13, as in [G11_OMEGA2](../z83/G11_OMEGA2.md) §7). Hence at least `≫√δ N/(log N)^(3/2)` remain, with constant independent of small fixed δ once N is sufficiently large in terms of δ.

Any bad prime remaining must occur among exactly two bad factors counted with multiplicity, since D has positive sign and `z³>2N`. Write `D=e l l′`, `e≤2N^(2δ)` with only good prime factors, `z≤l≤2N^(.5+δ)` and `l′≥z`. For fixed e,l count l′ with both l′ and `m e l l′−V` prime by the elementary upper sieve, dropping the progression and both sign restrictions on l,l′. Since `(e l,V)=1` on our original set, these two linear forms have two forbidden classes at primes outside `2mVe l` and at least one elsewhere. Thus the count is

    ≪ N/(e l log² N) · ∏_{s|e, s prime}(1+C₀/s)

for absolute `C₀` sufficiently large. Indeed the interval length is `N/(e l)≫N^(.5−3δ)`, one may sieve to a fixed small power of N at level `N^.1` by the dimension-two upper sieve, and CRT rounding costs `≪N^.1 log N` from `2^ω` per squarefree index, absorbed here. The primes counted are larger than the sieve cutoff. The length and constants are uniform for `δ<.01`. Summing the l reciprocal costs `O(δ)` by Mertens, and the e sum including its product costs `O(√(δ log N))` by the Euler product on the good primes through `2N^(2δ)` and fixed-progression Mertens. This subtracts `O(δ^(3/2) N/(log N)^(3/2))`. Choose δ sufficiently small to leave a positive count. This proves the claimed all-factor veto and simultaneous payment. ∎
