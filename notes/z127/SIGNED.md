# SIGNED — which owner can use a short carry?

## §0

Result A: The least lift gives only negative Type II carries; on a given Type II triple the minimizing marker is `q=b` in §2's order, and if the minimum is `≤√p/2` the lift is `f+4T`, `(L,c,f)` occurs in (4) and the minimum is `4L²c³f≥4ℓ`, with ℓ the least nonresidue.

Result B: For each fixed `J≥1`, on a set of relative density one in each hard prime class, at least J slots from unpaid direct traces each have at least J completions of **each** type, with the selected Type I completions reached by negative carries from negative markers at entirely failed additive windows; on a positive lower relative density subset every direct packet (6) in range requires an owner change of height `>f^(1/6−δ)` to pay at n (§4).

Label: PROVED (elementary and quadratic reciprocity, §§1–3; the direct-packet interpretation uses [MINWIND §§6–7](../z115/MINWIND.md); §4 relative also to the divisor and totient bounds, fixed-progression PNT for the D and l lists, Chebyshev's inequality and Brun–Titchmarsh; no effective onset). CERTIFIED: individual numerical examples in §§2–4 by exact integer substitution and trial division, replay below and independent Opus checks as specified here.

Scope: Ordinary primes `p≡1 (4)`, `p≥29`. The marker convention is the cofactor placement of [WILD4 §§7–8](../z126/WILD4.md), allowing composite markers and both orders; not an arbitrary factor of a denominator. The Type II carry minimum **on a given triple** is not a construction at a prescribed prime. The rule (10) can be run in reverse without knowing a solution; its supply in §4.2 is density one, not pointwise. No assertion of ES or eventual ES, or priority claim.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z127/xreview/REVIEW_SIGNED_OPUS.md) `af52d15e2` on `ae0af1a75`: §§1–3 line by line, independent enumeration of all in-range slots at primes `29≤p≤8000`, `p≡1 (4)`, including both Type II orders and all markers in the squarefree convention, square-Δ tests and neighbors; all §§2–3 examples. [B](../../data/z127/xreview/REVIEW_SIGNED_OPUSB.md) `8b78af5c3` and [C](../../data/z127/xreview/REVIEW_SIGNED_OPUSC.md) `09cd51356` on `c62b19046`: §4 line by line, independent (8), (10) and reverse-rule samples and `18663409` window checks; both replayed the §3 examples. B also checked §2 numerically below 2600, 3361 and a C=5 end-to-end example; C checked the D construction on hard primes in `[10⁶,1.2·10⁶]`, not an end-to-end II census there. No upstream MINWIND/WILD4 proof audit, priority search or numerical realization of the asymptotic densities. Fixes applied below, not re-reviewed.

Triage: BARRIER-SCOPED (change of factorization on a square launch)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Type II requires `χ(Lf)=−1`; the direct packet has `χ(CD)=−1` as well. These unit Jacobi signs do not exist at a square. |
| F2 numerator eight | The two products have coefficient four, not eight. In the forward lemma (10) l is odd; the separate reverse payment allows even l. Neither `8/131` nor `8/241` follows. |
| F3 composite zeros | p is one prime, including in the all-solutions split and the discriminant argument; no Type II assertion for 4545. |
| F4 restricted | No ★, fixed gcd or symmetric minimum is assumed. The control at 3361 uses a full Type II solution, not `II₁`. |

**Other screens.** No inference from mere generation of a residue group, equality of local signs, a signed denominator or an unbased turn. The actual residue classes and valuations in §1 are still required, including near squares. No estimate for a distribution of p is used to get a solution at one p. A lift sign refers to the additive carry, **not** to the sign of a denominator.

## 1. Two discriminants, one slot

Fix p as above and write `χ=(·/p)`. For `p/4<n<p` put `f=4n−p`. Take positive integers

    T U = n²,       T=L c²,   U=L a²,   n=L a c.

Use a common squarefree L (the kernel of T) unless stated otherwise. The two payments **at this split** are

    I:   f | 4U+1,             II:   f | 4U+p.                       (1)

The second is unchanged by `U ↔ T`. Indeed `(f,4n)=1`, `4n≡p mod f`. In I use denominators `n,(pn+T)/f,(pn+p²U)/f`; in II use `n,p(n+T)/f,p(n+U)/f`. These are positive integral solutions by substitution. The test on all splits is exhaustive at n: in `(fy−pn)(fz−pn)=(pn)²` either both p's are on one factor or one on each. Every solution has such an n by taking a least denominator. This is the usual test, cf. [UNROLL §1](../z126/UNROLL.md) and [MIX §1](../z126/MIX.md).

Let `d=1` for I and `d=p` for II. Write

    b=(pa+c)/f   (I),      b=(a+c)/f   (II).

These are integers on payment by (1). The corresponding second denominator is `d L c b`. At a **marker** `q|b`, take `k=[−p]_{4q}` least positive. The signed carry V satisfies

    4qV=k(f−k)−4dT,       f²−16dT=(2k−f)²+16qV.                     (2)

Indeed `q | pn+dT`, so the quadratic `z²−fz+4dT` vanishes modulo `4q` at `z=−p` and hence k. This recovers WILD4's U for I. We include all `q≥1`, not just `q>k`. Neither local splitting of the polynomial nor integrality of V substitutes for (1).

## 2. A least-carry theorem on the Type II side

**Theorem.** On a Type II triple all carries (2) are strictly negative. Over both orders, all representations by `L,a,c` of this split and all markers, `|V|` is smallest for the squarefree L, `c<a`, `q=b`. On **any** order and at **any** of its markers,

    |V| ≤ √p/2   ⇒   k=f+4T<q,      |V|=4 L² c³ f · (b/q).          (3)

Here L need not be squarefree in (3). In particular `|V|≥4ℓ` in (3), for ℓ the least quadratic nonresidue. Conversely the exact minimum over all Type II solutions in this short range can be obtained before choosing the marker: list squarefree L, `1≤c`, `f≡3 (4)` positive with

    P=4L²c³ f ≤ √p/2,       p≡−f−4L c² mod 4L c f.                 (4)

Every entry pays II with carry `−P`. If the list is nonempty the unrestricted Type II minimum is its least P; otherwise that minimum exceeds the cutoff (infinity allowed).

**Proof.** From `f≤a+c≤n+1` we get `f≤(p+4)/3`, `a+c≤(p+4)/3`, `b≤(p+4)/(3f)`. In particular `a=c` is impossible: `f|2a` but `(f,2a)=1`. As `k<4q`,

    (pT/q)−f < −V ≤ pT/q + 4T,     −V > (3p/(p+4)−1)Tf.          (5)

For the upper bound use `k≤f+4T` since `p+f+4T=4L c f b`. For the last bound use `q≤b`, `T≥1`. This gives the sign. Any nonsquarefree L is obtained from the squarefree representation by shrinking both a,c by an integer factor and shrinking b by the same factor. Thus it can add no markers. For `q` a proper divisor of b the lower bound in (5) exceeds the upper bound at b: `pT/b>f+4T` since `3p/(p+4)>1+4/3` and `f≥3`. Finally at `c<a` one has `p/b=4Lacf/(a+c)−f/b≥(2Lc−1)f`. Thus

    p L(a²−c²)/b ≥ (2Lc−1)f L(2c+1) > f+4Lc²,

where the strict inequality already holds at `L=c=1, f=3`. This proves the claimed order by (5).

In the short range (5) gives `Tf < (2/3)|V|`, so `f+4T ≤ (7/3)Tf < 2|V|`. Also `q>pT/(|V|+f)>p/(2|V|)≥√p`. Hence the known representative `f+4T` is k itself. Substitution in (2) gives (3). For the nonresidue, `f≡4n mod p` gives `χ(f)=χ(L)χ(ac)`, hence `χ(Lf)=χ(ac)`. This is `−1`: indeed `χ(l)=(l/f)` for each prime l of `ac` by `p≡−f mod 4l` and reciprocity, including 2 by its supplement; now `a≡−c mod f`.

Conversely set `b=(p+f+4Lc²)/(4Lcf)` in (4), `a=f b−c`. Then `b>p/(4L c f)≥√p/2`, and in fact `b>p L c²/P≥2√p`. Thus `a>c`, `n=(p+f)/4<p`, and `k=f+4T<b` by the size of P. This realizes (3) at q=b. The minimum assertion follows from (3) on the minimizing order. ∎

**Why this order matters.** Even outside the short range one may take the *possibly nonleast* lift `f+4T` at `q=b`, giving price `4L²c³ f`. The true minimum at the least lift is comparable to this: for `c<a` one has `(2Lc−1)f≤p/b<4Lcf`, so (5) gives `L²c³ f/2 < |V| < 6 L²c³ f` at b (for `Lc=1` use the second lower bound). Within (3) the two prices are exactly equal at b. No arbitrary divisor of `Lcb` has been substituted for the cofactor marker.

List (4) is the classical Type II parametrization with a product cutoff. The threshold shortens the search at a specified p; it does not force the list to be nonempty. For instance at 3361 use the II triple at `n=841`, `f=3`, `L=29, a=29, c=1`, `b=10`. It gives `k=39` at q=10 and `V=−9782` by (2), outside (3). The short list is empty since `4ℓ>√3361/2`.

## 3. Fresh owners on a square-discriminant launch

If `f²−16dT` is a square, the roots of the quadratic in §1 are positive integers `A≡3 (4), B≡0 (4)` with `A+B=f, AB=4dT`. For II one root would be a multiple of p, impossible: `f<3p`, and p and `2p` have neither residue. For I the root test *before* payment is a direct packet, the square relaxation in WILD4 §8. Here is a useful way to change the split. Write

    A=D r²,     B=4C x²,      R=r x,       L=CD,      N=g²L,
    p=4gL R−A−B,       n=gL R,     T=L R²,      U=N.               (6)

Here C,D are squarefree, D is `3 mod 4`, `g≥1`. Indeed `AB/4|n²`, `(n,f)=1` imply `(A,B)=1`, and the displayed n follows by valuations. The direct legs are `x,y=gDr−x` with `4Cxy=p+D r²`; thus they pay directly at `(p+A)/4` if `r|g`. The transfer is instead at n. The three tests on the *two* owners are

| payment | exact criterion |
|---|---|
| I on U (square Δ) | `f ∣ 4N+1` |
| I on T (complement) | `f ∣ p²+4N`, equivalently `f ∣ A²−1` |
| II on either | `f ∣ g+R` |

Indeed `4T=AB≡−A² mod f` and `16NT≡p² mod f`. For II cancel `4gL`. Each test is constructive by (1); only the first is WILD4's split. The third uses `T=LR²`, not the `t=Cx²` of WILD4 §8's `J=1` Type II test `f∣n+t`. The second requires a mixed square root of one (`1<A<f−1`), hence f not a prime power. In (6) `χ(L)=−1` regardless of payment: `−CD` is a unit square modulo f by `D r²≡−4C x²`, and `p≡−f mod 4L` transfers `(L/f)` to `χ(L)` as in §2.

**Where the first and third tests can occur.** Even allowing unreduced direct packets in (6), these two tests force simultaneous reduction `x≤gDr/2, r≤2gCx`. If x exceeds its limit then `B>N A`; if r exceeds its limit then `A>N B`. Thus outside reduction `f>3(N+1)`, too large to divide `4N+1` since the quotient would be `3 mod 4`. If `g≤R` then AM–GM gives `f≥4√L R>2R≥g+R`; if `g>R` then `f>3(g²L+1)>2g>g+R`. Consequently for testing these transfers on an exchange orbit it suffices to reduce first ([MINWIND §6](../z115/MINWIND.md)). This does **not** apply to the second test. For two neighboring slots `f,f′` retaining A the product is `ff′=p²+4N A²`, and they cannot both pass that second test. In fact if both pass then both divide `A²−1`, forcing `(f,f′)>4N`. Yet `f+f′=4NA−2p` gives `p≡2NA mod (f,f′)`; with `A²≡1` and `p²≡−4N` this gives `(f,f′)|N+1`. The identical argument works retaining B.

**At hard primes, all three choices are real.** In the table `r=3, x=1`, so the supplied direct legs miss (`3∤g`); these are reduced, hence the same trace cannot pay directly by MINWIND §7. Each displayed transfer is the only one passing among the three tests, not necessarily among arbitrary refits.

|p|g|C|D|f|test|
|---:|---:|---:|---:|---:|---|
|35569|25|17|7|131|I on U|
|70009|28|11|19|215|I on T|
|76441|116|5|11|119|II|

**Range of the noncentral caveat.** Extend the slot test (1) to `n>p`, `p∤n` (the same factorization). At `p=49037, g=C=1, D=3, r=999, x=280`, one has `r>2gCx`, `n=839160, f=3307603`. The second test works, with the other denominators `12441,170648589351240`. No assertion here of noncentral necessity inside `n<p`. The four numerical checks are just substitution and trial division through 277 for primality.

## 4. Paying both types after a necessary change of factors

Here the cost is **not the carry**. On a given (6) allow any new `W|n²`. Its change of owner costs the lesser of the heights of `W/N` and `W/T`, with height the larger of numerator and denominator in lowest terms. Use `W` in place of U in (1). Thus cost one gives exactly §3's three tests. We do not restrict the prime supports or who supplies the other slot.

**Theorem.** Fix `0<δ<1/6`, `θ=1/6−δ`, a hard class modulo 840 and an integer `J≥1`. For each such fixed J, assertion 2 holds on a set of relative density one in the class. Both assertions hold together on a set of positive lower relative density. These sets may depend on J; only the density lower bound for their intersection is uniform in J (it may depend on δ and the class).

1. On *every* (6) with `n<p`, neither type pays at n with cost `≤ f^θ`.
2. There are at least J distinct such slots with `f>J` and `r=3`, reduced with `r∤g`. At each of the slots there are at least J distinct Type I and J distinct Type II completions. Each of the selected I completions receives a different marker `q>k`, `χ(q)=−1` from a **failed** additive window `(p+k)/4` (no triple contains that denominator), with a negative signed carry and nonsquare discriminant. These markers need not be prime. The II completions are at the same n; they need not share a marker with I.

This controls the **minimum over both types and all splits** only in the cost metric relative to N and T of the same (6), not relative to other owners at n. At `(p+A)/4` we impose only an unpaid supplied direct trace. The failed windows are at the **other** labels k. All offsets used to prove 2 may be bounded in terms of J and a desired density loss, **not** on a prescribed growing scale. No application of 2 to its exceptional primes is justified.

### 4.1. All cheap choices on all square launches

Fix a large cutoff H and restrict the hard class further to primes p that are unit squares at each odd prime `≤H`. This has positive relative density by CRT and fixed-progression PNT because all six classes are squares on the unit group. In this population the upper relative density violating 1 is

    ≪δ H^(−1/6−δ).                                                  (7)

Indeed `χ(L)=−1` by §3, and every prime through H has positive character here by reciprocity and `p≡1 (8)`. Thus at least one of C,D has a prime `>H`; in particular `f>H`. Work in `X<p≤2X`, `F≤f<2F` with dyadic F. Put `M=4L R=2√(L A B)` so that `p=M g−f`, `M≤f²`. We write the new owner as `u/v` times its starting value, with positive coprime `u,v≤(2F)^θ`. Since `W|n²`, `uv` is coprime to f. Only three tests are needed:

    (a) f | 4u g²L+v,     (b) f | u AB+v,     (c) f | u g+v R.    (8)

They follow from (1), with u,v exchanged in the Type II test from T.

**Large F, `F>X^(1/8)`.** One of `C,D,r,x` is `≫F^(1/3)`. Fix the other three and g. Their product is `≪X/F^(1/3)` because `n<p`. For each u,v the missing variable has `X^o(1)` possibilities:

* In (a), for r or x just use divisors of the displayed integer. For C or D respectively, f divides `u g²D²r²−v x²` or `16u g² C²x²−v r²` by `A+B=f`. Vanishing would give `W=uN/v=B/(4A)` or `A/(4B)` respectively, not integers since `(A,B)=1`, `A,B>1`.
* In (b) use `f|u A²−v` or `f|u B²−v`, whichever avoids the missing variable. Again equality would give one of the impossible fractions, this time using `W=uT/v`.
* In (c) the displayed test suffices for C or D. For r or x respectively use divisors of `D u² g²+4C v² x⁴` or `4C u² g²+D v² r⁴`.

Each dividend is polynomially bounded in X, and f determines the missing variable. Thus all large bands together cost at most `X^(1−δ/4+o(1))` inputs, even without the sign pins, by the divisor bound and `2θ−1/3=−2δ`.

**Smaller F.** For fixed `C,D,r,x`, use the progression `p≡−f mod M`; in (a),(c) g is also in at most `2^ω(f)` classes modulo f, since `(4uL,f)=1`. For either modulus `m=M,Mf`, the relative dyadic cost of one progression among our pinned primes is at most

    ≪ 2^ω(m)/φ(m)   ≪ε   F^ε/m.                                   (9)

For clarity, let Q be the lcm of 840 and all pinned primes. The pinned population occupies a Cartesian product of local sets of classes mod Q. Compatibility with the new progression retains at most a fraction `O(2^ω(m)/φ((Q,m)))` of them, allowing an absolute factor at 2,3,5,7. Use Brun–Titchmarsh on each retained class modulo `[Q,m]≤Q(2F)^3≤X^(1/2)` for X sufficiently large depending on Q. Divide by the fixed-AP PNT lower bound for the population and use `φ([Q,m])φ((Q,m))=φ(Q)φ(m)`. Nonunit classes contain no primes of this size. In particular (9)'s constant is independent of H.

For each u,v, (a),(c) therefore cost `≪ε F^(−1+ε)` after summing, since `∑1/M≪log⁴(2F)` over all four variables, using arbitrarily small losses. For (b) set `S=min(A,B)`, so the other entry is `≥F/2`. Given S, f divides the nonzero `u S²−v`, so there are `F^o(1)` choices of the other entry and hence of both factorizations. Write S as `d z²` or `4d z²` according as S is A or B. Since `L≥d`, the sum of (9) is bounded by

    ≪ε F^(−1/2+ε) ∑_{d z²≤2F} 1/(d z) ≪ε F^(−1/2+2ε).

Multiplying by the number of ordered pairs u,v and summing dyadic bands from `H/2` gives (7), with room by taking `2ε<δ`. The large-band error is negligible for each fixed H. This argument counts *possible* payments from above; no estimate on typical factor sizes was used to force a payment at an individual p.

### 4.2. Positive supply with a genuinely fresh owner

Here are actual **choices at p**. Every hard prime is `1 mod 24`. Take `C=2` if `9∤p+8`, otherwise `C=5`; thus `3∥p+4C`. For `C=2` try primes `D≡7 mod 24` dividing `p+8`. For `C=5` try primes D dividing `p+20` with `D≡3 mod 8, D≡p mod 5, D≡1 mod 3`. Take D greater than `max(J,7)`. In each case

    (p+4C)/D ≡ −9 mod 12C,        g=((p+4C)/D+9)/(12C)

is the required relation: the congruence follows modulo 8 and 3 in the first case, modulo 4,5 and 3 in the second. Hence `3∤g`. With `x=1, r=3` this is (6), reduced with unpaid direct trace. The n are in range for `9D+4C<3p`. In both cases `f=9D+4C≡7 mod 8`; thus n is even. At n any prime `l|n`, `l≡−1 mod f` pays II with `W=n/l`.

**Transfer lemma at a prescribed prime.** For the Type I hits the following rule works at *any* slot `p/4<n<p` with `p≡1 mod 8, f=4n−p≡7 mod 8`. Take a positive **odd** divisor `l|n` with `f | 16l+1`. Thus `2l|n` because n is even. Primality of l is used only in the supply argument. Form

    B₀=(f+1)/8,   e=(16l+1)/f,   m=(e+1)/2,   z=n/(2l),
    q=e z−2,       k=(q+z)/2.                                     (10)

Suppose

    m>4B₀,      k>17 B₀² m⁴,     some odd prime s | m has s∤B₀(p−1).

Then q is a negative marker moving from a failed window to an actual I payment at n. This miss criterion is for small f: the size assumptions and `q>k` below give `p>(4B₀−1)k>17(4B₀−1)B₀²(4B₀)⁴`, hence `p≫f⁷`. The new split is `L=l, a=2, c=z, U=W=4l` in §1 (here L need not be squarefree and no longer denotes the old `CD`). Indeed

    p=8l z−f,     2p+z=fq,     p=4B₀ q−k,      e k=m q+1,
    p e=8l q−1.

Thus `q=b, q/2<k<q`, the least lift, and `χ(q)=(q/e)=(−2/e)=−1` by reciprocity and `e≡7 mod 8` (also for the factor two). In WILD4's notation `ka−c=q`. Since `k>f` the carry (2) is negative. The discriminant `f²−16l z²` is negative too: `k<m z`, so `z>17 B₀² m³`. The marker divides both other denominators by §1 (`pn+p²U=p L a f b`).

**Why the old slot fails.** The s hypothesis implies `s∤q`, since `p e=8l q−1`, `e≡−1 mod s` and `p≢1 mod s`. Put `X=(p+k)/4=B₀ q`. We have `k<q<p` by `p=4B₀ q−k` and `X<p`, so `p∤X` and `(k,pX)=1` by `k=4X−p`. A payment at X needs positive `i j|X` with `k|i+j` or `k|p i+j`, by reducing the ratio of opposite divisors of `pX` ([MIX §1](../z126/MIX.md)). Since `m q≡−1 mod k`, in particular `(m,k)=1`, the test becomes

    k | α i+β j,      (α,β)=(1,1) or (−4B₀,m).

Equality to zero in the second case would force `s|i`, impossible since `s∤B₀ q`. As `m>4B₀`, both coefficients have absolute value at most m. A nonzero multiple of k thus requires `max(i,j)≥k/(2m)`. Exchange terms if necessary so the larger variable is i; this includes `(α,β)=(m,−4B₀)`. Put `w=X/i<4B₀ m`; then `j≤w`. Multiply by `m w` to obtain

    k | −α B₀+β m w j.

For `(1,1)` this is nonzero since `m>B₀`; otherwise α and β have opposite signs so the two summands have the same sign. The absolute value is at most `mB₀+16 B₀² m⁴<k`: in particular the exchanged case contributes `mB₀+4B₀ m w j<mB₀+64B₀³m³<mB₀+16B₀²m⁴`, again using `m>4B₀`. This contradiction proves the claim without any restriction on how the old inventory could be factored.

**Using the rule from a failed source.** Given `p≡1 mod 8`, `p=4B₀ q−k`, `q/2<k<q`, first form `z=2k−q`. For odd q one test `z|k+1` suffices to find a transfer, without factoring the new n. Indeed `e=(q+2)/z` is integral, `f=8B₀−1`, and `2(p+f)=(ef−1)z` forces `16|ef−1` by oddness of z. For even q add `16|ef−1` to the same test. In this **reverse** direction `l=(ef−1)/16` may be even or composite: `n=2l z<p` already guarantees `2l|n`, so `4l|n²` and `f|16l+1` give I by (1). We still have `e≡7 mod 8`, `pe=8l q−1`, hence `χ(q)=−1`. This gives payment and the character sign only: `k>f` and a negative carry are not automatic, and neither is failure at the source. This sufficient decoding itself is familiar: for odd q, z divides `(k+1)/4` and `q+z=2k`, precisely [OBSTRUCT §§1–2](../z89/OBSTRUCT.md)'s mixed incidence with `T=2` dividing `(p−1)/4`. What (10) adds is the entire-window miss criterion and the supply below, including composite markers. The size and s conditions are needed in our miss proof, not for the transfer.

**Prime marker example of (10), not a direct-packet example.** At `p=18663409` take `f=7, l=17, s=5`. Then `z=137231, e=39, m=20`, so `q=5352007` is prime, `k=2744619>17·20⁴`, `V=−411692`. The entire old window `X=q` fails. At `n=4665854`, (10) pays I, and `1259|n`, `1259≡−1 mod 7` gives II. The primality checks for p and q require trial division only through 4321.

Distinct l give distinct completions within each type: the two-term factorization is unique up to inversion, and in II these W are all below n. Also `q=(2p+z)/f` distinguishes the I markers at the same n, hence their failed windows since B₀ is fixed.

**Density, not selection at every p.** Split the hard class also mod 9. On each resulting progression use a finite list of eligible D's. For a fixed list, divisibility of `p+4C` by them has the product law with probabilities `1/(D−1)` in limiting prime density, by CRT and fixed-AP PNT. The reciprocal sum diverges by PNT in the indicated progression of D's. Thus a sufficiently long fixed list supplies at least J primes D with limiting proportion arbitrarily close to one (variance at most the mean). For each fixed D and thus fixed f, choose a fresh odd prime s outside `B₀ f` and the current modulus, including 840, 9, **every** D of the finite list and all previously chosen s and l primes. Exclude `p≡1 mod s` at relative cost `1/(s−1)`, arbitrarily small; take the sum of these losses over the finite D list as small as desired. For I use primes l with `16l≡−1 mod f` and `16l≡−(f+1) mod s`, omitting small l so `m>4B₀`. These are unit classes; they give `s|m`. For II just use `l≡−1 mod f`. Both lists have divergent reciprocal sums. Discard primes dividing the enlarged progression modulus or f. On each allowed progression, `l|n` specifies one unit class `p≡−f mod l`. The same finite-list argument gives at least J successes in each list with limiting proportion arbitrarily close to one; the k bound in (10) is automatic eventually for a fixed list. Letting s and the finite lists vary to make the loss arbitrarily small proves relative density one on the progression including D. Use the finite union bound for the chosen D's and then let the first loss tend to zero. This proves 2 and hence, by (7) for sufficiently large fixed H, the theorem.

**Exact replay of the individual examples (§§2–4).** The window check uses primality of p and q, so `pX` at `X=q` has just four divisors.

```sh
ulimit -v 600000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
def prime(p): return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def pay(p,n,W,d):
    f=4*n-p
    assert prime(p) and n*n%W==0 and (4*W+d)%f==0
    y=(p*n+d*(n*n//W))//f
    z=(p*n+p*p//d*W)//f
    assert 4*n*y*z==p*(n*y+n*z+y*z)
    return y,z
p=3361
pay(p,841,29**3,p)
assert (-p)%40==39 and 39*(3-39)-4*p*29==-9782*40
assert next(l for l in range(2,p) if pow(l,(p-1)//2,p)==p-1)==11
for p,g,C,D,r,x,j in [(35569,25,17,7,3,1,0),(70009,28,11,19,3,1,1),
                      (76441,116,5,11,3,1,2),(49037,1,1,3,999,280,1)]:
    L=C*D; A=D*r*r; f=A+4*C*x*x; n=g*L*r*x; N=g*g*L; T=L*(r*x)**2
    assert 4*n-p==f and [i for i,h in enumerate((4*N+1,A*A-1,g+r*x)) if h%f==0]==[j]
    y,z=pay(p,n,(N,T,N)[j],p if j==2 else 1)
    if p==49037: assert r>2*g*C*x and (n,y,z)==(839160,12441,170648589351240)
    else: assert 2*x<=g*D*r and r<=2*g*C*x and g%r
p,f,l=18663409,7,17
n=(p+f)//4; z=n//(2*l); e=(16*l+1)//f; m=(e+1)//2; q=e*z-2; k=(q+z)//2
assert prime(q) and (z,e,m,q,k)==(137231,39,20,5352007,2744619)
assert k>17*m**4 and (p-1)%5 and 4*q==p+k
assert k*(f-k)-4*l*z*z==-411692*4*q and pow(q,(p-1)//2,p)==p-1
assert all(w%q==0 for w in pay(p,n,4*l,1))
assert n%1259==0 and 1259%f==f-1
pay(p,n,n//1259,p)
S=(1,p,q,p*q)
assert all((a+b)%k for a in S for b in S)
PY
```

**Remaining question.** A short Type II carry in §2 already demands an actual class (4); on an unpaid direct packet the discriminant-square route can require a large change of factors even to exploit a slot that really does pay. A sharper next test at one p is to allow a *signed, nonsquare* (2) with the marker selected after the first factorization: can any strict lower bound on all Type II prices in (4) force an I divisor on a newly chosen owner rather than the original or complementary one? Neither (7) nor the conditional-on-the-factors recipes in §4.2 give that implication. No solution of ordinary ES follows.
