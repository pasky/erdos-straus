# OFFSET — the exceptional surface of a funded pair on the reciprocal shift

## §0

Result: On the reciprocal shift Y, `N=(pR+1)/4`, distinct funded rational roots of [VEER](../z134/VEER.md) §6 related by a **global** sign require an even divisor V of N congruent to `−1 mod R`, off `≪P(log 2P)⁶Q^{−.0002}` primes `P<p≤2P` per dyad `Q≤R<2Q`. Conversely every such V provides two distinct funded roots there. Outside this escape the power saving holds per dyad of R even for `R>p`, with no upper bound on the root heights apart from the budget.

Label: PROVED elementary relative to the divisor bound. Internal, no priority claim. Scope: a count of **inputs admitting a specified method**, not of ES failures. The count cannot rule out a single prescribed prime. No assertion here about repeats, mixed orientations, or paths with overlap. No forced existence.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_OFFSET_OPUS.md) `d0cbf452d`, ACCEPT-WITH-FIXES at `332125421`. Hand audit of the full counting argument including the corner and the escape; no numerical replay, priority check or external validation. Post-review wording and notation edits not re-audited.

Triage: BARRIER-SCOPED (compare [VEER](../z134/VEER.md) §§6–7 and the z135 X calculation in ALLOY).

STATUS delta: none.

## 1. Payment first

For prime `p≡1 (8)` take `R≡3 (4)`, `N=(pR+1)/4`. Use positive reduced fractions

    r=a/b,   s=c/d,   M=e/f,   N=h a b c d e f,
    r≠s,     r≡σs,      r²≡s²≡−M   (mod R),    σ∈{1,−1}.          (1)

All seven variables are positive integers and units at R. The budget permits common factors across fractions, with actual valuations paid. All prime powers R are included (then the sign is automatic); R need not be a prime power. At σ negative the ratio `r/s`, and at σ positive the ratio `rs/M`, is −1 modulo R. Write it in either order as `U/V` reduced, `U<V`. Then `UV|N`; with `A=N/(UV), z=(U+V)/R`, the denominators are `AUz,pN,AVz`. This is the Type I payment of VEER §1. The equality `4N=pR+1` and ordering give `AUz<p`; similarly `p∤AVz` since `p∤N` and `z≤AUz`. No earlier lift is needed.

**Escape at R:** some even `V|N` has `R|V+1`. Then take

    r=V/2,       s=1/2,        M=N/V.

Indeed `4M≡−1 mod R` and these are distinct and funded. This must not be excluded by a size count. Equivalently `p=j₀k₀R−j₀−k₀` with `j₀=(V+1)/R` odd and `k₀=(4M+1)/R≡3 (4)`, both positive (expand `(j₀R−1)(k₀R−1)=pR+1`). These are real residual Type I problems, not supplied by the counting argument. For instance, for any odd prime `k₀≡3 (4)` dividing `p+1`, put `R=1+(p+1)/k₀`, `j₀=1`; here `R≡3 (4)` and `V=R−1` works. On a density-one set of primes `1 mod 840` one can even take `R≥p/W(p)` for any `W(p)→∞`: first use finitely many `k₀>7`, the PNT in fixed progressions and CRT for the missing proportion `∏(1−1/(k₀−1))`, then divergence of prime reciprocals in that class. This illustration uses those additional classical inputs only.

**Theorem.** For `P<p≤2P` and `Q≤R<2Q`, the number of p admitting (1) at an R **without** an escape at that R is

    ≪ P (log(2P))⁶ Q^−.0002.                                       (2)

In particular, off a relative `o(1)` of the primes `1 mod 840`, for **every** `R≥(log P)^40000`, distinct funded roots of (1) exist iff there is an escape. The cutoff here is not optimized. An escape at one R says nothing about another. The theorem does not rule out non-escape constructions at smaller R.

Screens: F1, on substituting an odd square for p all prime divisors of N have Jacobi + at R by reciprocity (`2|N` implies `R≡7 mod 8`); this gives Jacobi `(−M/R)=−1`, contradicting `r²≡−M`. F2, the budget and residue use 4 exactly and give no lift to 8/131 or 8/241. F3, primality is used in the Type I interpretation, not a claim for other numerators at composites. F4, no universal prime-window claim at 409/2521/3361. The count varies p only for a method obstruction. No small-R hit, asymptotic threshold or parallel lower bound for ES is inferred from averaging.

## 2. Two free variables and the exceptional equation

Write the congruences as

    ad≡σbc,    fac≡−σebd,    fa²≡−eb²,    fc²≡−ed²,
    4habcdef≡1.                                                       (3)

Thus `p` is determined by the variables and R. We have `R≪P²`: the payment gives `pR+1=4AUV` and `R|U+V`, so `R|4AU²+1` and `4AU²<pR+1`. More explicitly `K=(4AU²+1)/R`, and `4AUz=p+K`; now `4AU²<pR+1` gives `K≤p`, and `AU≤(p+K)/4≤p/2`, giving `R≤4AU²+1≤p²+1`. Therefore there are `O(log⁶(2P))` dyadic boxes of `(a,b,c,d,e,f,h)` per P,Q (product comparable to PQ). Write sizes in a box by the same letters in estimates. Constant dyadic factors are harmless. Below `Q^{o(1)}` costs can be made smaller than any fixed power, uniformly in P. Bounded Q can always use the trivial input count.

**Pair elimination.** Fix any five variables. Up to swapping the two roots and inverting both together with M, these are the missing pairs and nonzero multiples of R:

|missing|multiple|
|---|---|
|`a,b`|`fc²+ed²`|
|`a,c`|`4h(ebd)²+σ`|
|`a,d`|`4hef b²c²−σ`|
|`a,f`|`4h(ebd)²+σ`|
|`a,e`|`4hf² b²c⁴+σd²` (exception below)|
|`e,f` or `e,h`|`ad−σbc`|
|`a,h`|`fc²+ed²`|

These follow by (3), in particular for `a,e` by replacing e with `−fc²/d²` in `4hef b²c²≡σ`. The difference `ad−σbc` is nonzero by distinctness. If the `a,e` entry vanishes then `σ=−1`, `h=w²`, `d=2w f b c²`; coprimality forces `c=1`. Hence `R|2wfa+1` from (3), and `V=2wfa` is an even divisor of N: precisely the escape we allow. Since the escape depends only on N and R, this also covers the other vanishing entries after swapping and/or inverting. This explains the different conclusion for signed fractions versus integral r,s,M.

At known R and fixed other variables, the missing pair is prescribed modulo R up to `Q^{o(1)}` choices. Indeed the three exponent rows given by `ad/(bc),fa²/(eb²),4habcdef` have columns `(x,y,1)` with

    a:(1,2), b:(−1,−2), c:(−1,0), d:(1,0), e:(0,−1), f:(0,1), h:(0,0).

Every two columns are independent; take a nonzero minor and raise units to eliminate one at a time. A fixed nonzero bounded power has `O(1)^{ω(R)}` preimages in odd-modulus units by cyclicity at prime powers. The same applies to three noncollinear columns.

Set `ρ=.0004`. When the two largest sizes have product at least `Q^{1+ρ}`, eliminate those two. The second largest is `≫Q^{1/3}`: one of `fc²+ed²`, `fa²+eb²`, `ad−σbc` omits any prescribed variable and is a nonzero multiple of R. If all five fixed sizes are `≤Q`, there are `Q^{o(1)}` candidate R by the table and divisor bound. For each, the saving on the two largest sizes D,E over their unrestricted count is at least

    min(D,Q) min(E,Q) Q^{-o(1)} ≫ Q^{1+ρ−o(1)}.

This suffices since the unrestricted volume is `O(PQ)`. If three sizes exceed Q and there is a noncollinear such triple, sum over all R and save `Q^{3−o(1)}` on that triple. Otherwise the only triples of large sizes possible are `abh,cdh,efh,acf,bde` by the displayed points, none extendible to four. The respective entries for `a,b`, `c,d`, `e,f`, `a,c`, `b,d` omit the entire triple. They again give `Q^{o(1)}` choices of R, and the two-column estimate suffices. This treatment never takes the divisor bound of a number of size P when P can be much larger than Q.

## 3. Small determinants in the remaining boxes

Now every pair product is `≪Q^{1+ρ}`. In particular every variable is `≤Q^.67` for Q sufficiently large. By swapping the roots take `ad≥bc`; then `ad≥Q/2`, so `a,d≫Q^.33`. Put

    t=(ad−σbc)/R,    u=(fac+σebd)/R,
    j=(fa²+eb²)/R,   k=(fc²+ed²)/R.                                   (4)

Here t,j,k are positive integers, `t≪Q^ρ`, and u may vanish. Use

    jk=u²+ef t²,           jc=au−σebt,       jd=σbu+fat,              (5)

by expansion. In particular given e,f,t,u there are just `Q^{o(1)}` pairs j,k.

**Large cross product.** If `fac≥Q^{1+5ρ}`, fix h,e,b,d. Then `R|4h(ebd)²+σ`, giving `Q^{o(1)}` choices. Also `gcd(a,c)|t` since a,c are units at R. For each of `O(Q^ρ)` possible gcd values l, there are `O(1+ac/(l²Q))` choices of the reduced fraction `a/c≡σb/d`. Indeed two distinct fractions are separated by at least R divided by the product of their denominators. Their interval has length `O(a/c)`. For each such choice f is fixed modulo R by (3), so unique in range. The cost `≪Q^{2ρ}` instead of `fac` suffices. If `ebd≥Q^{1+5ρ}`, invert the roots and M (interchange a,b and c,d) and use the identical argument with `|t|`. Hence we may take `|u|≪Q^{5ρ}`.

**Saving b or c.** Fix e,f,h,t,u,j,k and b. Then (5) determines c,d from a. Modulo R, `fa²≡−eb²` and

    j²≡4hef ab(au−σebt)(σbu+fat)
       ≡−4σh e² b⁴(u²−ef t²)−8he² f ab³ut.

Thus with `W=j²+4σh e² b⁴(u²−ef t²)`, R divides

    W²+64 h² e⁵ f b⁸ u² t².

This is strictly positive even for `u=0` (then `σ=−1`). It gives `Q^{o(1)}` choices of R and then `fa²=jR−eb²` fixes a. By swapping and inverting one can instead fix c and save b; the new t,u have the same absolute sizes. Since `ad≫Q` and `P≍h e f b c ad/Q`, fixing b and recovering a,c,d gives count `≪P Q^{6ρ+o(1)}/c`, and the swapped frame replaces c by b in this bound. This suffices when `max(b,c)≥Q^.006`.

**Saving h.** Suppose `b,c≤Q^.006` and `h≥Q^.05`. With b,c,e,f,t,u,j,k fixed, if `u≠0` the first linear equation of (5) determines a and the second d. Then R is fixed by t, and h is fixed modulo R, hence unique. For `u=0`, we have `a/d=eb/(fc)` and `gcd(eb,fc)≤bc` by `(e,f)=1`. Thus the product of the reduced numerator and denominator is at least `ef/(bc)`. There are `O(√(Q^{1+ρ}bc/(ef)))` choices for a,d. Since `R|4hef b²c²−σ` we have `ef≫Q/(h b²c²)`, so this costs `O(Q^{ρ/2}(bc)^{3/2}√h)`. Again R and h follow. Including t,u this saves at least `Q^{.025−.018−6.5ρ−o(1)}` over P.

## 4. The balanced corner

Remain `b,c≤Q^.006`, `h≤Q^.05`. Write

    g=(4hef b²c²−σ)/R,       1≤g≤Q^.076.

Now `ef≫Q^.926`, so both e,f exceed `Q^.25`. By swapping and inverting take `f≥e`, keeping ad and the small b,c bounds. The integer

    J=(j+σg e b²)/f

exists since `j g R=g(fa²+eb²)` and `gR≡−σ mod f`. We have `|J|≪Q^.34`: indeed `j/f=(a²+(e/f)b²)/R`, and `g e b²/f≤Q^.088`. If `J=0`, then `σ=−1`, `j=g e b²`, so (5) gives `e|u²`. Since `|u|≪Q^{5ρ}` and `e>Q^.25`, this forces `u=0`. Thus `fac=ebd` and `jc=ebt`, so `t=g b c`. Now `ad+bc=tR=bc(4hef b²c²+1)`, giving `d²=4h f² b²c⁴` by the ratio of a and d. This is exactly the escape case in §2. Thus J is nonzero.

When `J≠0` fix b,c,h,e,t,u,g,J. Now

    j | J u² + σg e² b² t²

by (5). This dividend is nonzero since `|J u²|≪Q^{.34+10ρ}` while `e²>Q^.50`. Thus there are `Q^{o(1)}` choices of j, then f, R and a are fixed, and `ad=tR+σbc` fixes d. Instead of f of size `≫Q^.463`, this costs `Q^{.076+.34+6ρ+o(1)}`, sufficient for (2).

This finishes (2) by summing the boxes: the smallest exponent saving before subpower factors is ρ in §2. ∎

**What remains.** A proof via distinct signed pairs with a global sign must get around either the small-R problem or the even V problem on most inputs. This is a restriction on such a proof, not an obstruction to just one hit at a moving small R. In particular a prime R in a fixed compatible progression does not by itself supply any of the factors in (1). The R tied to an already known solution in the escape construction must not be counted as independent evidence of a source of solutions.
