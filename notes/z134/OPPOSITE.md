# OPPOSITE — what survives at the complementary level, and a one-unit change

## §0

Result: For `F=p+V=mD`, V even and `p^o(1)`, `m≤p^(1/5−ε)`, payment at **some** `p/4<x≤3p/4` divisible by D is possible iff some `m′|m` is `−1 mod 4V`, and all such payments are II.

Label: PROVED elementary §§1–3 and §4's exit; the infinite examples in §4 also relative to Dirichlet, quadratic reciprocity, Bombieri–Vinogradov, the classical lower semilinear sieve, upper sieve and Mertens. Comparison with [CHARGE](../z129/CHARGE.md) §3, [GRAFT](../z133/GRAFT.md) §§1–3, [MICRO](../z131/MICRO.md) §5 and [FUSE](../z133/FUSE.md) §1; inverse calculations here are self-contained.

Label §5: CONDITIONAL on [FIBRE](FIBRE.md) §§1–5 and all their §0 inputs (base `523e83d29`, terminal correction and review history below): the sparse join at `λ=t²` needs only **one** sign divisor of size `≤p^(1/5−ε)` besides its 100λ small primes; the divisor may use those primes too. This widens the sign budget, not the scope of the bank supply. Even ignoring the sign, either bank hypothesis holds on at most a fraction `≪_C (log x)^{−C}` of hard primes up to x for each fixed C, by FIBRE §6 at `83faf7972` (its necessary small-prime condition still applies here). Sibling links resolve on integration.

Scope: At each sufficiently large prescribed hard p, including near squares; ε positive and fixed. Section 1 classifies all `p^o(1)`-debt lifts at `k=nD+c` with `n>0`, `|c|=p^o(1)` in this x range; §§2–3 specialize to `c=V` and `c=0`. Section 4's Type I examples at `c=−1` choose p **last** and say nothing about FUSE's incidence weights. Neither a payment nor even a sign at a prescribed bank is forced. No effective onset, priority claim or ES conclusion.

Review: [Internal hostile cross-lab Opus](../../data/z134/xreview/REVIEW_OPPOSITE_OPUS.md), `9b5e26500` on `930a83fe9` (including `e54d40eb2`), ACCEPT-WITH-FIXES. Checked §§1–4 by hand including the guard, signs, companion criterion and sieve structure; §5's interface to FIBRE `523e83d29`, not the imported proofs. Replayed 104,220 guarded inverse cases, four shared-prime minima, the §4 example and the `r=71` residue construction. No independent verification of the standard sieve inputs or book citation, numerical δ constants, asymptotic uniformity beyond the guard or §3's donor-switch commentary. Post-review edits not independently re-audited.

Dependency review: FIBRE `523e83d29` was unreviewed at the OPPOSITE review. [Separate Opus review](../../data/z134/xreview/REVIEW_FIBRE_OPUS.md) `30e6ee790` on `5cb0554ea` (including `523e83d29`), ACCEPT-WITH-FIXES, checked the PINCH interface, deletions, pool, Kneser and locks, not the inherited analytic inputs. Compared the imported passages through `83faf7972` below; its thinness proof and other post-review edits were not independently re-audited.

Triage: BARRIER-SCOPED (§§1–3); METHOD-CX (§4: an all-factor quadratic veto on F does not block payment at `c=−1`); NULL (§5).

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

for some positive m′. In fact exactly the possible x are `x=(m′+1)(F/m′)/4` with (2); `k=V+F/m′<p` there, and I cannot pay there. In particular this covers either non-p slot of a Type I solution **when in the stated x range**. It does not impose that range on both slots. Sufficiency here and in §3's `c=0` test uses the classical Elsholtz–Tao Type II parametrization (2013, Prop. 2.7; see [MICRO](../z131/MICRO.md) §5). The point of the inverse is **exclusivity** under the size guard.

**General inverse.** Allow instead `k=nD+c` with integral `n>0`, `|c|=p^o(1)` (zero allowed). First divide m and n by `gcd(m,n)` and multiply D by the same gcd; in the rest of the inverse use the resulting notation, so `(m,n)=1`. Put

    A=mc+nV,      4n x=(m+n)k−A.                                     (3)

For every `y=p^o(1)` all lifts are exactly as follows (as always with `x=Gdv,(v,y)=1`):

* **I:** `nv=A d y²` and `n|d y²`. Equivalently, for existence at debt y, one needs exactly

      A>0,     n=s y²,     sA|x,      (A,y)=1.                        (4)

  Necessarily `A|m+n` and `A|V−c`. Thus I is impossible at **every** `c>0`. At `c=0` it requires `n=y=1` and `V|x` and these suffice.
* **II:** one of the following two rows, both requiring `A>0`:

      (a) n=1,     4G d² y²=A,             4Gd|m+1;
      (b) 4n G v²=A y²,                    (m+n)v/A integral.         (5)

  For `c≠V` both rows require `4nA | (V−c)² y²`. In particular for `c>0`, `c≠V`, one must have `4mc≤(V−c)² y²`. At `c=0`, **both** rows require `n=1`.

Here and below the asymptotic statements hold uniformly given any fixed subpower upper envelopes for V, `|c|`, y; there is no assumption that n is squarefree or subpower. The division in (3) leaves `n≤3m` since `k≤2p`. For the inverse at one finite datum, the following single guard in normalized notation suffices instead of the asymptotic size bounds:

    1+(1+|A|)² y⁴ (1+16n² x²/k²) < k.                               (5′)

It holds in the displayed range as the left side is `≪m⁴ p^o(1)` versus `k≫np/m`. In the proof it bounds each dividend compared with k, using `Gd²≤(x/v)²`, `Gv²≤(x/d)²` at the indicated cutoffs.

**Proof.** Write `P₀=p^o(1)` in estimates to absorb products of any fixed number of subpower bounds. Then `k≫np/m`, `x/k≪m/n`, `|A|≤m P₀`. For I use `np=mk−A` to get `k|nv−A d y²`. If the dividend is nonzero then `nv≥k/2` or `|A|d y²≥k/2`. In the first range `Gd²≤(x/v)²≪m²`, excluding the original I test by size. In the second, `Gv²≤(x/d)²≪m⁴ P₀/n²`. Multiplying by `4nGv` and using (3) gives

    k | 4n²Gv²+A² y²,

also impossible: the positive dividend is `≪m⁴ P₀=o(k)`, since `m⁵ P₀=o(p)`. Thus `nv=A d y²`. Substituting into the **undilated** quotient gives `h=m d y²/n`, so `n|d y²`; conversely this divisibility makes the quotient integral. Write `Q=d y²/n`; then `v=AQ` and `(Q,y)=1`. Consequently `y²|n`, `n=s y²`, `d=sQ`, giving (4). Conversely take `Q=1`, `G=x/(sA)`, obtaining `h=m`. Also `A|x`, so `A|m+n` by (3) and `(x,k)=1`. Then `(A,n)=1`, and `A=c(m+n)+n(V−c)` gives `A|V−c`. For positive c one has `A>m+n` since `V≥2`; for zero c one has `n|A` so `n=1`. This gives the stated I consequences.

In II, `k|v+d y²` gives `v≥k/2` or `d y²≥k/2`. In the first range `Gd²≪m²/n²`, hence `k|4nGd² y²−A` forces equality. Now `n(p+4Gd² y²)=mk`, so the **original** divisibility forces `n|m`, i.e. `n=1`; multiplying by n and not returning to this test could create spurious targets. Also `m=4Gdh−1`. Conversely (a) gives the lift. Here `4A|y²(m+1)²` and `c(m+1)=A−(V−c)`, so `4A|y²(V−c)²` (use `4|A` and `2|V−c` since m is odd).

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

At `c=0` and `V=4g t₀²`, g squarefree, write `b=4g t₀`. By (5) at debt one, II requires `n=1` and `V/4|x²`, i.e. `b|4x`. The latter equivalence follows prime by prime, using squarefreeness of g. Since `4x=(m+1)D−V` and `(D,b)=1`, this is `b|m+1`. Conversely it suffices with `n=1`: take `G=g,u=t₀`. Type I requires `V|x` so adds nothing to existence here. This is the [MICRO](../z131/MICRO.md) §5 / [FUSE](../z133/FUSE.md) §1 orientation `k=F/m`: `m≡−1 mod b` suffices here, whereas retaining the large cofactor in x in (2) requires the stronger `m′≡−1 mod 4V`. The other orientation `k=m` for **small m** is not a large-cofactor level: `m≡−p mod b` suffices at that k by the same lift, but no converse for all lifts there is claimed. In the full divisor set the two target tests are equivalent by complementation (`F≡p mod b`), not necessarily on a small sublist.

For `V` even, `A₀=4V`, denote by `[z]` the residue mod 8 and all Legendre signs on odd primes of V, viewed as a binary vector on units (`8|A₀`). Its kernel consists of the unit squares mod `A₀` by Hensel at odd primes and the dyadic square criterion. All prime factors of F are units here. For any list of distinct prime factors, including every affordable prime if desired, **both** sign tests `−1` and `−p` fail on subset products iff one quadratic character χ modulo `A₀` has

    χ(−1)=−1,     χ(p)=1,      χ(q)=1 for every listed q.               (10)

Indeed this is separation of `[−1]` from the span of the columns and `[p]`: adding this last single vector gives precisely the two possible targets. These are simultaneous subset tests with unrestricted parity; for p hard and q all `7 mod 8`, either target requires an odd number of q. If the only other primes allowed are tags `3 mod 8`, the tags must have even count as well. If the orientations are taken modulo b instead, use the actual unit squareclasses there (at `4∥b` keep only the mod-4 factor). One should not blindly replace `[F]` by `[p]` at `A₀`: for `4∥V` they differ mod 8, though `F≡p mod b`. At `8|V` they agree in the sign group, not necessarily modulo `A₀`. A joint veto on all primes dividing F when `8|V` is therefore just the all-factor negative veto. On a truncated list neither complement nor the vector `[p]` is automatically in the supply.

In (9), even if m is not squarefree, removing squares preserves its vector and gives an actual squarefree divisor. Thus (10) precludes the branch `n>1` when the prime factors of `mr` are listed. For `n=1` a subpower lift of (5a) crediting a positive B requires `4B|m+1`, not just a simultaneous square condition. For `c=V` this branch has `Gd² y²=HV`; its existence need not require `V|H` unless it pays. The negative-square donor can be used after choosing B at a fixed p only if its sign and its **actual** congruence mod B are both achieved. At any positive B coprime to p, if one includes its prime coordinates in a sign comparison, the same character argument applies to the joint unit modulus (use only primes of F not dividing B). Without `(B,p)=1` the second target need not even be a unit.

For the literal Type I donor switch `m≡−p y² mod 4V`, put `G=(m+p y²)/(4V)` and `d=F/m`. The level would be `k=V+p d y²`, never `<p` and even `>2p` unless `d=y=1`. Complementing into a II donor at `F/m` instead requires `−F/m` square (check the dyadic component) and gives `k=V+m z²` for a **new** root `z²≡−F/m mod 4V`, small for m,z subpower. The unrestricted large-level minimum proved here does not transfer to that k. Thus (10) is one obstruction but **absence** of (10) alone does not give a direct unrestricted minimum with the desired credit.

## 4. A negative drift can pay despite the full veto

At `c=−1`, `(m,n)=1`, the exact Type I payment criterion in §1 is

    A a=V+1,     m=nV−A,      4n | (an−1)D−a,                         (11)

with A,a positive. Indeed `A|V+1` in (4), and `4x=A[(an−1)D−a]`. Conversely (11) gives `G=x/(nA)`, `d=n`, `v=A`, `h=m`, `k=nD−1`, so the denominators are

    x,       p G n m,      G A m.

This sufficiency direction is the standard Type I identity (1); no asymptotic size restriction is needed if k is in range. The shift price `hv` is `mA`, the lift price `Gu=x/A`; the latter can be very large. In fact at `m=nV−A`, `Aa=V+1`, the last condition of (11) is equivalent to

    n|p−1,        (p−1)/n ≡ a mod 4.                                 (11a)

Indeed multiply `(an−1)D−a` by m, a unit modulo `4n`; this gives `(an−1)p+1`. Use `p≡1 mod 4`. In particular n carries the exact 2-part of `p−1`. Thus (11) uses a companion divisor of `p−1` tied by `m=nV−A` to an actual divisor m of F, not a second freely specifiable sign. At a FUSE shift `b|V`, `m≡−A mod b` may differ from both payment targets. A character in (10) on these primes then requires `χ(A)=−1` when χ factors through b.

**Infinite separation.** For arbitrarily large fixed primes `r≡3 mod 4`, use `g=1`, `V=4t₀²`, `b=4t₀`, with `r|t₀`. There are choices and arbitrarily large hard p such that (11) pays while `(·/r)` is +1 on p and **every prime of F**, hence vetoes both squareclasses even modulo b. One may require m to be a product of any fixed positive **odd** number of distinct primes `7 mod 8` and any fixed even number of distinct primes `3 mod 8`. They all divide the same F, hence split for `−p`. The parameters through m are fixed before the final prime supply. In particular these are **not** FUSE's asymptotic scale, tag-selection tests, launch or μ.

Take `r>17`, `r≡3 mod 17` as well, by Dirichlet. Then `(17/r)=−1` by reciprocity. Choose `t₀` a multiple of `210r` with `t₀≡2 mod 17`. Thus `840r|V`, `A=17|V+1`, `a=(V+1)/17`. Require

    n≡0 mod 840r,      n≡1 mod V+1.

These compatible classes specify `m=nV−17` in a unit class modulo `V·840r·(V+1)`: on primes of V it is `−17`, on primes of `V+1` it is `−18`, a unit since `6|V`. In particular `m≡7 mod 8`, `(m/r)=1`, `(n,m)=1` and `(n,a)=1`. Leaving one `7 mod 8` prime for last, choose all the other primes of m (including all desired tags) distinct in their specified mod-8 classes, equal to 1 mod r and prime to the displayed modulus. Choose the last prime by Dirichlet to complete the product in that class. It is `7 mod 8` with positive r-sign. We may take m as large as desired, then n is fixed and `n<m`.

Prescribe `D≡−a/(1−an) mod 4n`, a unit class, so that (11) holds. Then `p=mD−V≡1/(1−an) mod 4n`, hence `p≡1 mod 840r` and D has positive r-sign. For arbitrarily large prime p here, `0<k=nD−1<p`. We still need that every prime of D has positive r-sign. Here is a sieve proof, with all constants allowed to depend on the fixed data.

Refine the D class to a unit class mod W, where W is a multiple of `4n` containing all primes of `mV`; retain `mD−V` a unit there. At new primes of `mV` every unit D works since `(m,V)=1`. Count `N<D≤2N` in this progression with p prime. For bad primes l, i.e. `(l/r)=−1`, outside W, the density for `l|D` is `1/(l−1)`: it adds a single reduced prime class at l to the base class mod `mW` for p. This multiplies at squarefree indices. Use the lower semilinear sieve through `z=N^(.5−δ)` at level `N^(.5−δ/2)` for fixed small `δ>0`. The needed sum of absolute remainders is `≪_C N/(log N)^C` for every fixed C by Bombieri–Vinogradov, since the base modulus is fixed and the progression for p exactly enforces integrality and the class of D. The half-dimension product bound follows by Mertens in fixed progressions (with `1+O(1/log u)` relative error on intervals starting at u); the lower function at `1<s=(.5−δ/2)/(.5−δ)<2` is `2√(exp(γ)/(πs)) asinh√(s−1)` (Friedlander–Iwaniec, *Opera de Cribro*, Thm 11.13, as in [G11_OMEGA2](../z83/G11_OMEGA2.md) §7). Hence at least `≫√δ N/(log N)^(3/2)` remain, with constant independent of small fixed δ once N is sufficiently large in terms of δ.

Any bad prime remaining must occur among exactly two bad factors counted with multiplicity, since D has positive sign and `z³>2N`. Write `D=e l l′`, `e≤2N^(2δ)` with only good prime factors, `z≤l≤l′`, hence `l≤√(2N/e)`. The upper count includes `l=l′`. For fixed e,l count l′ with both l′ and `m e l l′−V` prime by the elementary upper sieve, dropping the progression and both sign restrictions on l,l′. Since `(e l,V)=1` on our original set, these two linear forms have two forbidden classes at primes outside `2mVe l` and at least one elsewhere. Thus the count is

    ≪ N/(e l log² N) · ∏_{s|e, s prime}(1+C₀/s)

for absolute `C₀` sufficiently large. Indeed the interval length is `N/(e l)≫N^(.5−3δ)`, one may sieve to a fixed small power of N at level `N^.1` by the dimension-two upper sieve, and CRT rounding costs `≪N^.1 log N` from `2^ω` per squarefree index, absorbed here. The primes counted are larger than the sieve cutoff. The length and constants are uniform for `δ<.01`. Summing the l reciprocal costs `O(δ)` by Mertens, and the e sum including its product costs `O(√(δ log N))` by the Euler product on the good primes through `2N^(2δ)` and fixed-progression Mertens. This subtracts `O(δ^(3/2) N/(log N)^(3/2))`. Choose δ sufficiently small to leave a positive count. This proves the claimed all-factor veto and simultaneous payment. ∎

**Small check (EVIDENCE for nonvacuity, not the height bound).** Take `t₀=36, V=5184, A=17, a=305, n=72, m=373231, D=8263`, `p=3084002569≡529 mod 840`. Trial division through the respective square roots verifies primality of p,m,D. All three are 1 mod 3 and `3|b=144`, so `(·/3)` vetoes both classes even with all factors. Yet `k=594935, x=771149376, G=630024` satisfy (11), and substitution gives `4/p=1/x+1/(pGnm)+1/(GAm)`. This uses sufficiency only, not (5′).

## 5. Widening the FIBRE donor: one affordable sign, not an affordable basis

Use [FIBRE](FIBRE.md) `523e83d29` at its original `λ=t²` and deletion allowance, with the **corrected optional terminal bound** from `5cb0554ea` as clarified at `83faf7972`. The later wider λ range and stronger incidence estimates are not needed: the §2 deletion bounds still suffice, the §§3–4 prime scale U here is the renamed `W₀` there, and the ordinary terminal calculation is unchanged. The two banks may coincide but are not multiplied together at one level. We use FIBRE §§2–4, not its §5 donor lock at a larger height. The join is conditional on all applicable §0 inputs there including PINCH (also §3.1 for the diffuse case), CHARGE, DIRECT §1, Dirichlet GRH, the prime-character estimate, reciprocity, CRT and §4's adapted [BACKBANK](../z133/BACKBANK.md) §10 using Kummer, Dedekind ERH, the uniform Hecke explicit formula of [KIT](../z132/KIT.md) §7.2 and Kneser. No Hughes input given the banks.

### Statement

Put `L=log p, t=log L, X=L^1000, λ=t², Y=exp λ`, `J′=2⌊.00005λ/log λ⌋`, `Z=exp(.00001J′)`. Use FIBRE §1's actual union

    Ω={Y<B≤2Y odd : P′|B²+4pg′, every prime of B exceeds Z},
    |Ω| ≍ R Y/(P′ log Z),   R=2^J′,   P′=Y^{.002+o(1)},

prepared by [PINCH](../z133/PINCH.md) §§1,5.1 with `D=1` there and no extra avoidance. Thus `Z` exceeds every fixed power of L eventually. Fix **before B**:

1. An even `V≤X³`, `F=p+V`, `A₀=4V`, at least `100λ` distinct primes `≤X³` dividing F, and **one** positive divisor `m₀|F` such that

       m₀≤p^(1/5−ε),             −m₀ a unit square mod A₀.              (12)

   There is no upper bound `X³` on the prime factors in (12). A sufficient test is membership of `[−1]` in §3's span using the primes of F through `p^((1/5−ε)/r₀)`, where `r₀=2+ω(V/2^ord₂(V))`: a basis has at most `r₀` columns. We need not charge that worst-case norm if a cheaper witness is known.
2. A terminal bank of FIBRE §1: `X<b<2X`, `g=1` or 2, `4g|b`, `P=X^o(1)` odd positive, at least `exp((log t)^1.15)` distinct primes q in `(X^.9,64X)` with `Pq|b²+4pg`, `Pq≡−1 mod 4g`.

For **all** B in Ω off `o(|Ω|/log λ)` exceptions, there is a squarefree divisor m of F and a squarefree y supported on primes in `(t^10000,2t^10000]` with

    Y^.79 < y < Y^.81,     Y³ < m ≤ m₀ exp(O(t³)) ≤ p^(1/5−ε/2),
    m≡−y² mod A₀B,           (y,A₀B)=1,                               (13)

and a terminal odd subset S with `M=P∏_{q∈S}q≡−1 mod y`. At `k=V+(F/m)y²` the unrestricted minimum y has a lift crediting B, and at a new level the unrestricted minimum b has a lift crediting y. Thus in PINCH §3.1's diffuse case (`I(B)≤114` on its good set), this appends two strict whole moves to the **actual** first arrows at `≫|Ω|/log λ` distinct B, giving `D₁→B→y→b`. This does not impose any sign on the terminal bank. With FIBRE §5's **additional** GRAFT terminal assumptions including `I_b≥t^465` and GRAFT §3 (4), its optional terminal switch remains available in place of b. If using the GRAFT incidence result, the count is required **after** removing its absolute μ-exception, not merely on a possibly rare tier before deletion.

### Proof

Replace m₀ by a subproduct of its distinct prime factors with the same sign vector, of at most `r₀=O(t)` primes: remove squares and then delete a nonempty dependent subset until independent. Call that subproduct C. It still has (12); we retain the original m₀ for the upper bound. Set C aside, **not** an arbitrary full basis of large primes. Among the remaining small primes take three disjoint blocks of `h=⌈10λ⌉` distinct primes each. This is possible even if m₀ used all small primes before thinning. On each block the binary sign map on subsets has kernel of size at least `2^(h−r₀)`. In the first block use fixed padding with zero sign and at least `h−r₀` members: remove a representation of the full block vector using a basis of that block. Its product exceeds `Y³` since `(h−r₀)log 2>3λ`. For each of the other blocks take a largest residue fibre `W_i` mod `A₀` **inside its zero-sign kernel**. By unique factorization,

    N_i=|W_i| ≥ 2^(h−r₀)/A₀ > Y⁵.

Multiply C, the padding and one product from each of the two fibres to make m. It is squarefree; its residue mod `A₀` is fixed and its negative has a fixed unit square root ρ there. All factors besides C have total log `O(λ log X)=O(t³)`. This is the size and donor-sign part of (13). No padding or correction has required signs of individual q's to be random. In particular with only `7 mod 8` q's and `3 mod 8` tags in the entire product, its parity is exactly as in §3. With other prime classes present, it is the **whole** m that must be `7 mod 8`, not necessarily an odd subproduct of a designated q-list.

Delete B sharing a prime with C. At each of the `O(t)` such primes z that exceeds Z, counting multiples in the R classes mod P′ costs `O(R(1+Y/(P′z)))` (zero if `z|P′`). Thus the loss relative to Ω is `O(t log Z(P′/Y+1/Z))=o(1/log λ)`. All other factors of m are automatically units at B, as are p and `A₀`. Delete nonsquarefree B as in FIBRE §2. Use independent uniform draws on the two fibres. Precisely, off another `o(|Ω|/log λ)` exceptions we have

    ∑_χ |E_m χ(m)| ≤Y^.0025,        ∑_{χ²=1, χ≠1}|E_m χ(m)|=o(1)       (14)

for characters modulo B. To verify the imported estimate, take each `W_i` separately in FIBRE §2 (3)–(4). Its elements have log `O(t³)`; nonzero differences have that same log upper bound and only `exp(O((log t)²))` possible rough B divisors since `ω(B)=O(log t)`. Distinct elements have nonsquare product because they are distinct squarefree subsets. All their prime factors lie below Z. These are precisely the hypotheses of the all-order collision summation and the order-two dyad estimate there, with `N_i>Y⁵`; the kernel restriction changes none of them. Cauchy gives (14) since the fixed C and padding contribute unit phases. In particular **do not** estimate divisors of differences after adjoining C, or the conductor of a symbol with the large fixed multiplier left in it.

FIBRE §3 now applies verbatim with `A=A₀`, root ρ and (14). More explicitly its random prime pool has `j=⌊.8λ/log U⌋` blocks of `⌈t^100⌉` draws from `(U,2U]`, `U=t^10000`; y takes one draw per block. With probability `1−o(1)` the draws are distinct units at `A₀BP`. No avoidance of C is needed (one could exclude its `O(t)` primes as well). Since `(A₀,B)=1`, for `χ mod B, ψ mod A₀`, `χ²ψ` is nonprincipal unless `χ²=1,ψ=1`. For nonprincipal twists that section bounds the expected absolute empirical coefficient on y by `Y^−.0039`. Summing the weighted errors using (14) costs `A₀ Y^(.0025−.0039)=o(1)`. The principal twists except the trivial pair cost `o(1)` by (14). Markov and inversion therefore give, with probability `1−o(1)`,

    φ(A₀)φ(B) Pr_{m,y}[ y≡ρ mod A₀, m≡−y² mod B ] = 1+o(1).

This implies an actual (13); the size follows from the unchanged pool. FIBRE §4 covers the whole pool by the terminal bank with probability `1−o(1)`, using fibres in the **separate** terminal alphabet, hence the events intersect. Its assumptions depend on the terminal data and the pool, not on C or the donor height. In particular one may use the same prime at different levels, never twice in one subset.

Finally set `D=F/m`, `G=(m+y²)/(4V)`, `x=GDV`, `d=D`, `v=V`, `u=D y`. Here `k=4x−p=V+D y²`, `p^(4/5+ε/2)≤k<p` by (13) for large p, `k≡3 mod 4`, and `k=v+d y²`. The credit GD is divisible by B by (13); the gcd is d. The last assertion of §2 on squarefree original m applies with ε/2, proving **unrestricted** minimality even if y shares a factor with m. This is where the upper height `1/5−ε` is paid. For the terminal choice M, `H=(M+1)/4` is divisible by g and y: odd products preserve the q-class mod `4g` since its square is 1. Then FIBRE §5's unchanged terminal level `(p+4H²b²/g)/M` has the claimed credit H and minimum b (one may first thin the bank to `log #bank=o(t)`). Under its optional hypotheses use the padding, terminal tag choice and terminal lift in that section instead: they require only that this same pool be covered and `y|H`, not any extra bound on the donor m. Use `t³<log M<t^466` from the padding and block count, **not** the base pin's `t^100` upper bound. This still gives `log M=o(L)`, so the optional terminal level and lock have the sizes checked in FIBRE §5 at `83faf7972`. This proves §5. ∎

## 6. Gap and screens

The class in (2) is stronger than the negative class mod b when `V=b²/(4g)`. The latter can pay at a different x. Equation (11) bypasses even the all-factor veto, but one would have to find a divisor m for which the **same** D passes the second congruence, not just derive a new sign. No positive lower bound for such a divisor on the **actual** FUSE law, including its extreme tier, is proved. Section 5 buys a larger sign budget; a good bank is not supplied at an arbitrary prescribed prime (compare FIBRE §6's engineered family and thinness result). None of the per-B exceptional counts is an assertion on a rare tier conditioned after sampling, and no payment at debt one is extracted from the size of the unpaid population.

* F1: the inverse alone is an exclusion, not positivity. In §4 a prime `q≡7 mod 8` dividing `p+(2t₀)²` and prime to `2t₀` cannot occur at a unit odd square. The PINCH first launch in §5 also needs a `3 mod 4` split prime for `−p`.
* F2: the literal 4 in (1), (3), (11), (13) and in the terminal parity is used; no extra evenness prescription or result for 8/131 or 8/241.
* F3: primality of p in the direct units and orientation, prime progression and sign estimates. No conclusion at 105 or 4545.
* F4: neither ★, López nor II₁ is forced at 409, 2521 or 3361. No universal existence claim on any such line.
