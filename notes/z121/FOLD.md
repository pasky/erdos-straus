# FOLD — two cusp changes at the first excess

## §0

Result: At every sufficiently large prime `p≡1 (4)` many signed first-excess cells admit no local one-turn; on selected primes a specified descent reaches the base with unbounded winding (§4), and on others a translated contact cannot be based at its trace or paid by **either** type at its slot (§5), although ★, ES and based winding-one returns hold at both families.
Label: PROVED rel. `notes/z114/EISEN.md` §§5–6,8,10, `notes/z115/MINWIND.md` §§6–7, `notes/z120/SPLICE.md` §1, `notes/z120/UNWIND.md` §§9,12; §3 uses the latter’s short twist/discrepancy bound and standard quadratic ideal theory, §§4–5 Siegel–Walfisz. No effectiveness claim.
Scope: Same degree p throughout. Obstructions for specified cusp transports, not all changes of slit, trace or denominator. No ES proof or disproof.
Review: cross-model (Opus 5.5, [data/z121/xreview/REVIEW_FOLD_OPUS.md](../../data/z121/xreview/REVIEW_FOLD_OPUS.md), pin `2c39ed526`). ACCEPT-WITH-FIXES on §§1–5, scope and presentation fixes incorporated. Algebra and counts reviewed, bounded exact replays in §§1–2,4–5; geometric realization, winding formula, discrepancy, generators-per-ideal and Siegel–Walfisz steps accepted relative to inputs, tails remark not independently checked.
Triage: BARRIER-SCOPED
STATUS delta: none

| Test | Scope |
|---|---|
| F1 odd squares | The signed supply uses a prime character, not the trivial square symbol. A positive odd based winding would contradict `EISEN` (5) at a square. |
| F2 numerator 8 | No even-multiplier requirement: the payment in §2 allows odd multipliers. 131 is outside the geometry; nothing gives the extra parity at 241. |
| F3 composites | The packet reduction uses primality, including the two eigenlines of `MINWIND`. At 4545 an odd return without Type II is already known; §4 is at actual primes. |
| F4 restricted zeros | Neither initial B exponent is fixed to 1. The slot test in §5 permits every divisor, not just ★ or one splitting; it is **not** absence of solutions elsewhere at p. No restricted line is assumed at 409, 577, 5569 or 3361. |

## 1. The actual translated chart

Use `SPLICE` normalization: `A=[[1,0],[2,1]], B=[[1,−2],[0,1]], H=[[0,1],[p,0]]`. For prefixes U,V the relative chart `V⁻¹ H U` maps the first plane to the second by acting on the complex conjugate. Matrices may be taken up to overall sign. A simultaneous A-fan has gap the absolute top right entry (invariant under both A-shifts); for B-fans take the bottom left. These are determinants between the indicated cusps after transporting one primitive column by the degree-p chart, **without** dividing out content.

Let p be prime `1 mod 4`. Take the `UNWIND` §12.1 regime

    q=4st−1,  u=⌈pt/q⌉,  w=qu−pt,  0<2w<q,  p>200v²q²,
    r=4vw−q>1,       a=⌈w/r⌉,       e=ar−w.

All digits are positive integers. Thus `(q,w)=(r,e)=1`, `0<e<r`, and `r≡1 (4)`. The complete Q prefix `(s,t)` is compulsory at the first P marker u and the minimum third P run at v is a, attainable with another B. Stripping the two cylinders **at this minimum** gives

    T=4su−p=(p+4sw)/q,   C=vT−s=(vp+sr)/q,    F=4aC−T,
    M=(A^s B^t)⁻¹ H A^u B^v A^a = [[2e,r],[F,2C]],    rF−4eC=p.     (1)

Equivalently the residual tails Z on P and z on Q satisfy `F z+r Z−2C z Z=2e`. Indeed with `D=4va−1`, the even negative fractions are `x=(2t−z)/(q−2s z)`, `y=(2a−Z)/(D−2v Z)`. Subtracting their constant terms in `p x+y=2u` gives

    p z/[q(q−2s z)] + Z/[D(D−2v Z)] = 2e/(qD).

Clear denominators and use `qF=Dp+4se`, `Dr=q+4ve` and `qC=vp+sr`. The original `r=1` contact is at zero tails with e=0, **not** merely small e. Also `4tC=4vu+r−1`.

Here `C≫r`, in fact `C≥vp/q`, `r<2vq`, `s<q`, `T≤C+s`, so `F>2C+2r`. The full cut (1) is a dual vertex **iff** `2e<r`. Indeed the standard tile has vertices `−1,0,1,∞`. If `2e>r`, all four images lie strictly in `(0,1)`, outside the other tile in the same open half-disk. If `2e<r`, the images of −1 and 1 straddle 0, so their joining geodesic crosses the imaginary axis in the tile interior. The second argument also gives overlap for `|2e|<r, F>2|C|+2r` with arbitrary C. A pair of positive word segments between specified overlapping chart pairs can be realized by a generic geodesic, since both reduced itineraries are then prescribed in the two quadrangle trees (`EISEN` §§8,10; `MINWIND` §5). Thus in the overlap case the minimum return can actually be retimed through M. The preceding cut `(A^s B^t)⁻¹ H A^u=−[[2w,q],[T,2s]]` also overlaps by the same test. The gap change `q→r` can therefore be realized by `B^v A^a` on the first tape alone. Equalities of matrices alone below do not assume overlap where it has not been checked.

## 2. Which translated turns could pay?

Use any chart of shape (1) with `r>1, 0<2e<r, F>2|C|+2r, rF−4eC=p` (allow C of either sign and either odd r class). The following tests a one-turn circuit **through the chart**, not one whose prefix must also start at H. It will be important to allow a longer A-run here, even when (1) came from the minimum.

**Local rule.** Seek positive X,Y with `M X=Y M` and winding one. Their general form is

    X=A^i B^β A^l,    Y=A^j B^δ A^λ,   α=i+l,   γ=j+λ,
    i,j,λ≥0,   l,β,δ,γ>0.

Set `x=l r−e, h=i r+e`. Then for some positive integer b

    x+h=α r=δ b,              y=C+λr>0,     z=jr−C>0,
    y+z=γ r=β b,              m=(p+br)/4=xy=hz.                    (2)

Conversely (2) suffices. Here b is the other cusp gap: `A^(−j) M A^i B^β` has lower left `−b` (independent of the B suffix), whether or not that particular interleaving is realized. The trace parameter is `N=αβ=γδ`.

**Proof.** By `MINWIND` §6 the cyclic words are mixed hyperbolic, each with a single run of each letter cyclically. The attracting fixed point lies in `(0,1)` or `(−∞,−1)` according as the word starts A or B, and the repelling point in `(−1,0)` or `(1,∞)` for a word ending A or B. These are the four first-slit shadows for the forward and inverse words, with irrational endpoints of the axes. M sends `(1,∞)` into `(0,1)`, ruling out X ending B. It sends `(−∞,−1)` inside `(−1,1)`; for `C≥0` it sends `(0,1)` into the positive line. Thus if Y starts B then `C<0`. In that case the repelling point of X in `(−1,0)` has negative image, so Y ends A. This proves the claimed shapes, including possible `j=0`.

Rotate the words to `A^α B^β, A^γ B^δ`. The new intertwiner `A^λ M A^(−l)` has rows `(-2x,r),(-b,2y)`. The equality of lifts follows from the equal signs of traces. Equating top rows gives `α r=δ b` and `β h=δ y`; trace gives `αβ=γδ`. The determinant gives m. In particular y is positive and `z=γ r−y=xy/h`. Also `α y=γ h`, so the lower left of the switched cut differs from `−b` by `4(α y−γ h)=0`. These equations imply both lower-row equations by multiplication, proving the converse (the determinant fixes the lower left of the rotated intertwiner). The geodesic argument at (1) realizes the loop, and the cyclic switch formula gives one turn.

**Immediate switch** (`i=0`, raw (1)). Now `b≤lr` and `4(lr−e)C≤p+br`, whence

    l ≤ F/(4C−r) = a−(T−ar)/(4C−r) < a,                            (3)

since `ar<w+r<3vq<T`. Thus a genuine translated minimum into a one-turn circuit would **strictly decrease** this A length. There is none when `a=1`. At `l<a`, test `b|lr`, `b≡3 (4)`, and `x,e|m`. These suffice provided `y=m/x≥C`: then `y≡C, z=m/e≡−C (mod r)` by (1), and `b|y+z` since `b|x+e` and `(b,e)=1` by `b≤lr<w<p` and (2)'s product. Thus `λ=(y−C)/r` and `j=(z+C)/r` are nonnegative integers, `δ=lr/b` and `β=(y+z)/b`, determining all runs.

**Payment.** Write `x=g X₀, h=g H₀, y=d H₀, z=d X₀` with `(X₀,H₀)=1`. When `b,r<p`, `(g d,br)=1` by (2) and primality. Then

    X₀+H₀=A₀r=B₀b,    α=g A₀,    δ=g B₀.

If `b|α` (in particular if `(b,r)=1`), then `br|X₀+H₀`. This pays Type II at the original p with outer letters `X₀,H₀`, multiplier `g d` and cofactor `(X₀+H₀)/(br)`, via `EISEN` (7). Otherwise (2) by itself gives only `br|(X₀+H₀)²`. Neither a decreasing length nor reaching a one-turn circuit pays this missing factor; see §5.

## 3. At each p many signed first excesses cannot even turn locally

**Theorem.** For every sufficiently large prime `p≡1 (4)` and every `1≤v,t≤p^.00001`, set `a=⌊p^.00003⌋`. There are `≫p^.4899` distinct first markers u satisfying §1, `v|s, χ_p(q)=−1`,

    p^.49≤q≤2p^.49,       1/4<e/r<1/3,

with v the minimum first B length. Among **all** such data at fixed p,v,t,a at most `O(p^.474)` allow **any** one-turn circuit through the actual vertex M, including `i>0`. Thus this obstruction does not rely on shielding selected paths. No exclusion at other markers or other translated cells is intended.

**Supply.** In `UNWIND` §12.2 use `s=v n` and the interval for `w/q={−pt/q}` traced by

    1/(4v−1/(a−θ)),     1/4<θ<1/3.

Its length `≍1/(v²a²)≫p^(−.00008)` dominates that section’s normalized discrepancy `O(p^(−.001)+p^(−.00015) log p)` on the negative-sign subsequence. Here θ is exactly `e/r`; `4(v−1)w<q`. Thus the count is `≫p^.49/(t v³ a²)` and the markers are distinct by the step size there. This uses the discrepancy calculation, not just the particular interval in (28) of that note. On this set `r=q/(4v(a−θ)−1)≫p^.48996`.

**Cost of a turn.** In (2), `x≥2r/3`, `h≥r/4`. Since `b≤X₀+H₀` once `g|δ`, first justify the size without presupposing coprimality. From `b=(x+h)/δ` and `xy=hz` one has

    br/(4xy) = r g/(4δd) · (1/x+1/h).

Even without primality, `β/δ=y/h=d/g`, so `δ d/g=β≥1`. For `i≥1` the ratio is at most `5/8`. For `i=0`, `β=δy/e≥C/e>3`, again it is below `5/8`. Thus `4xy≪p`, `b<p` for large p, and §2's coprimality applies. In particular

    x≪p/C≪p^.49,    d A₀=(y+z)/r≪p/r²<p^.021,
    λ≪p/r²<p^.021,      b B₀=X₀+H₀≪p/r<p^.511.

For `g≤p^.06` choose `g,d,A₀` and the smaller of `b,B₀` (at most `p^.256`). This costs `≤p^(.337+o(1))`. At given b,

    (4g d A₀ X₀−b)(4g d A₀ H₀−b)=4g d A₀² p+b²

gives only `p^o(1)` choices. At given `B₀`, put `n=2g d A₀ B₀−1`. Then

    X₀²−2n X₀H₀+H₀²=−p A₀ B₀.

The case `n=1` is impossible. Otherwise take the norm of `X₀−(n+√(n²−1))H₀` in the real quadratic field. There are `≤τ(p A₀B₀)` integral ideals of that norm in the maximal order by prime splitting, and `O(log p)` possible generators per principal ideal within our bounds: both embeddings are polynomially bounded above and inversely polynomially bounded below by the norm, and every real quadratic unit of absolute value >1 is at least the golden ratio in absolute value there. This costs `p^o(1)` as well. These data determine r and `e≡−x (mod r)`, hence q.

For `g>p^.06`, `X₀≪p^.43`. Choose `X₀,d,A₀,λ`. By `y=d(A₀r−X₀)=C+λr` and (1), with `U=4t(d A₀−λ)−1`,

    4vu−1=U r−4td X₀,      q(4vu−1)=4vt p+r.

Thus `U>0` and `4vu−1` divides `4vt p U+4td X₀`. Each divisor determines r and q. This costs `p^(.472+o(1))`, proving the bound.

## 4. A genuinely positive decreasing algorithm and where it can end

At an overlapping chart (1) with `0<2e<r` one can center C by `A^(−j)` on the left with j nearest to `C/r`. In the raw chart j is positive. Write C again for the centered value, so `|2C|<r` and `F=(p+4eC)/r`. When `p>10r²`, this is an actual cell. The following reduction is possible whenever `0<2e<r` in this centered chart:

    n=⌈r/(4e)⌉,      R=4ne−r,
    I=nearest(e/R),  J=nearest((nF−C)/R),
    M′=−A^(−J) M B^n A^I.

Indeed `0<R<r`: if `4e<r` use `R<4e`, otherwise `n=1`. The top row is `(2(IR−e),R)` and half the lower right entry is `nF−C−JR`. Both new signed half-entries have magnitude `<R/2` by oddness. The lower left is forced by the determinant, so the two tiles overlap again; `I≥0,J>0`. The simultaneous steps are actual positive steps by §1. **The sign `IR−e>0` need not persist**, and even reaching `R=1` (then M′ is H) does not refund any switches.

**Theorem.** On arbitrarily large primes `p≡1 (840)` this reduction can run strictly down to 1 at a signed minimum (1), giving winding `1+2L` tending to infinity. For all but a vanishing proportion of the primes in the specified progression **within the moving window `P<p≤2P` below**, as L increases, there is **no unbased one-turn circuit at any of the first `⌊√r⌋` centered cells**. Neither t nor v needs to stay bounded. These primes have ★, hence ES and based winding-one returns: `1+2L` is the winding of this particular descent, not a lower bound for based returns at p.

Take `v≡1 (1155)` and `L≡1 (1155)` a multiple of v, with `v≤L^.1`, letting both increase. Set

    r=8L+1,  e=4L,  w=12L+2,  a=2,  q=(6v−1)r+2v,
    s=v,    t=(q+1)/(4v),   p≡−r (mod q).

Here t is integral, `q≡47 (1155)`, `(r,q)=1`, `pt≡−w (mod q)`. For large such p, §1 holds and v is minimal since `r<4w`. The sign is negative: `(q/p)=(−r/q)=−(2v/r)=−1` by `r≡1 (8v)`. In the algorithm `n=I=1`, `R=r−2`, `IR−e=(R−1)/2`. Repeat until 1. The f tape adds exactly `4L` blocks BA and the other only A's. Thus the turn is `1+2L` by `EISEN` (6), and even an alternative based one-turn with the same first marker is impossible: the compulsory prefix forces `v′w=st` but `st/w<v`.

To exclude local turns, take `P=exp(r^.01)` and primes `P<p≤2P` in the stated progression combined with `1 mod 840` and `−1 mod 11` (so they have ★ with outer letters `1,(p+1)/11` and multiplier 3). Siegel–Walfisz gives `≫P/(v r log P)` primes. For a fixed gap `R=r−2j≍r` of the first `⌊√r⌋` cells, ignore the value of centered C altogether. Apply §2 with `e=(R−1)/2`. In (2), `x,h≥(R−1)/2`. If `i=0,l=1` then `br/(4xy)` (with R replacing r) is `R²/(β(R²−1))`, so `β≥2` by positivity of p. Otherwise one of `x,h` is at least `(3R−1)/2`. In either case `4xy≪P`, so `b<p` and §2 applies.

Now `d A₀=(y+z)/R≪P/R²`. For each such `d,A₀`, choose `b|R A₀`. Since `max(X₀,H₀)≥A₀R/2`, the smaller of x,h is `≪P/(d A₀ R)` and in a specified one of two classes `±e (mod R)`. For each choice take `g` dividing this smaller integer; the whole pair `X₀,H₀` and p are determined. Put `W=P/(d A₀R²)≫1`. These choices cost `≪ W r^o(1) log P`: for `W≤R` use the individual divisor bound on `O(R²)`-sized integers. For `W>R` sum over divisors through `O(√(RW))`, doubling, with at most `O(W/d′+1)` terms per divisor d′ since the classes are units. Summing with `τ(R A₀)≤τ(R)τ(A₀)` costs

    ≪ (P/r²) r^o(1) (log P)^4

per cell, by harmonic sums. Even after multiplying by `√r` this is smaller than the prime supply. This proves the assertion. It does not exclude other paths on the surface.

## 5. Even a translated one-turn can fail at **every** splitting of its slot

The previous example had many steps with no local one-turn. Now require an actual one-turn at the raw cut and try to transport **that** contact, permitting a change to Type I.

**Theorem.** Take any fixed odd `v,t` prime to 105 with `(t,(4v−1)(8v−1))=1`. At arbitrarily large primes `p≡1 (840)` there are signed minimum cells (1) with `a=2, e=1` and these v,t, satisfying both conclusions below. More precisely, they hold for all but a vanishing proportion of the primes in (4) **with `Z<D≤2Z`**, as B increases along the specified progression. These primes have ★, hence ES and based winding-one returns elsewhere.

* A translated one-turn exists taking the next B immediately on the first tape (`i=0`). It is unique in this role. In (3) the new length is 1 and the other cusp gap b satisfies `1<b<r<q`.
* Even allowing `i>0`, **every** one-turn through this cell has the same `b` and the same slot `m=(p+br)/4`. No such trace parameter N pays based at H. No ordinary ES triple of **either type** retains m, even without requiring the same trace or factors.

**Construction.** Fix a prime `ℓ≡3 (4)` not dividing `105vt` and L a multiple of `105ℓ(4v−1)`, `L≡7 (8)`, `(L,vt)=1`. Take a large integer B (a number except in matrix words) so that

    r=L B,   q=(8v−1)r−4v≡−1 (mod 4vt),   B≡0 (mod |(8v−1)L−16v²t|).

These are compatible progressions since the last modulus is coprime to `4vt`. Thus `r≡1 (4)`, `B≡3 (4)`. Put

    w=2r−1,  s=(q+1)/(4t),  x₁=r−1,  k=B r,
    p=4x₁ D−k,    p≡−w/t (mod q),   p≡1 (105),   p≡−1 (ℓ).         (4)

Here `q` is coprime to `105 ℓ x₁ k`: at `x₁` use `q≡4v−1`. Also `p≡1 (8)` automatically and the last condition supplies ★ as in §4 with multiplier `(ℓ+1)/4`. These conditions put D in a single progression modulo `105 ℓ q`, reduced even modulo q: there `4vt x₁ D≡r(4vt B−1)/4` and `(4vt B−1,q)=1` by the last condition on B. The induced progression for p of step `420 ℓ q x₁` is reduced. With `Z=exp(B^.01)`, there are `≫ Z/(B log Z)` primes from `Z<D≤2Z` by Siegel–Walfisz.

We have §1, v minimal, and `(q/p)=−1`: indeed `p≡−r/(4vt) (mod q)`, `(vt/q)=1` by `q≡−1 (4vt)`, and `(r/q)=(−4v/r)=1` by `r≡1 (4v)`. With `i=0` (3) forces `l=1`. Take `b=B`, `x=x₁`, `h=1`, `m=x₁D`, `y=D>C` (use `q−4vx₁=(4v−1)r`), `z=m`. This passes (2), with `β=LD, δ=L, γ=D`. Any other b would require `x₁|b−B` while `1≤b≤r`, impossible. Even the gap b at the switched cut is physical here: `A^(−j) M B^β` has rows `(2,r−4β), (−B,2y)`. It takes ∞ into `(−1,0)` and 0 to the left of −1, so the image of the imaginary axis crosses the vertical tile boundary at −1 and enters the tile. The two parts can be retimed through this cut.

**Ruling out other slots at this M.** For `i≥1`, `x=l r−1≥r−1, h=i r+1>r`. Again `br/(4xy)=r(1/x+1/h)/(4β)` is bounded away from 1. Hence `4xy≪p`, `l≪1` by `y≥C`, and `d A₀≪Z/B`. Constants may depend on the fixed v,t,L.

For `l≥2`, `4xy≥4(2r−1)vp/q` exceeds p by a fixed proportion, so `br≫p`. Thus `β=d B₀` is bounded. For each `g|x`, d and `B₀` we have

    B₀ p=4d x B₀(A₀ r−X₀)−A₀ r².

Modulo `x₁`, the coefficient of `A₀` is the nonzero bounded integer `4d B₀(l−1)−1`, and p is fixed there. This gives `O((Z/B²+1) B^o(1))` possibilities in total.

For `l=1`, (2) and (4) require `b≡B (mod x₁)`. Write `A₀=c n, B₀=c j₀`, `(n,j₀)=1`. Then `j₀|r`, `b=n r/j₀`, `n≡B j₀ (mod x₁)`. For `b≠B` we have `n≫B`: indeed `L n≡j₀ (mod x₁)`, and `L n=j₀` gives `b=B`; as `j₀≤r` the case `L n≤j₀−x₁≤1` is impossible. For each `g|x, j₀|r`, sum the choices `d c≪ Z/(B n)` over this progression of n. The harmonic n sum is `O((log Z)/B)`, so the cost is `≪ Z B^(−2+o(1)) (log Z)²`. These exclusions are negligible against the prime supply.

**No resplit at m.** Since `4m=p+k`, a completion requires a divisor of `(pm)²` congruent to `−pm (mod k)` by factoring the two-unit-fraction equation. With `p∤m` and `(m,k)=1`, either

    II:   u₁+u₂≡0 (mod k),    u₁u₂|m,
    I:    4u+1≡0 (mod k),      u|m².

Indeed when the p-valuation of the divisor is 1, divide it by pm, reducing a ratio of divisors of m; otherwise take the factor of valuation 2 and use `p≡4m`. Write `D=d₀ d₁ d₂`. In II split `u_i=c_i d_i` with `c₁c₂|x₁`; in I write `u=c d₁ d₂²`, `c|x₁²`. These splittings are possible prime by prime, without coprimality of D and `x₁`.

In either test `max(d₁,d₂)≥B^.2`. Otherwise II is impossible by size. In I, `4u+1=k n` gives `n≪B^.6` and `c′=x₁²/c≪B^.6`; multiplying by c′ yields `4d₁ d₂²+c′≡0 (mod B)` since `x₁²≡1 (mod B)`, again impossible.

Count at fixed c-data (`B^o(1)` choices). All variables are units modulo q and k. If the largest of the three d's is `d₁` or `d₂`, fix the others: this largest variable lies in one class modulo q by (4) and at most `2^ω(k)` classes modulo k by the test. The interval allowance `2Z/(product of the others)` is at least `Z^(1/3)`, so CRT costs `≪ Z B^o(1)/(q k)` times the two harmonic sums. If `d₀` is largest, count it similarly with just q. Of the others choose one `≥B^.2`, which at fixed companion lies in at most `2^ω(k)` classes modulo k. Its reciprocal sum costs `≪ B^o(1)(B^(−.2)+(log Z)/k)`. Both totals are `o(Z/(B log Z))`, as claimed.

**Trace check.** All surviving turns have `l=1,b=B`. Their `MINWIND` §6 packets are

    C_packet=g d,   D_packet=L,   g_packet=A₀,   r_packet=B,
    X₀+H₀=A₀ L B,    N=A₀² g d L.

They are reduced: `2 A₀ g d min(X₀,H₀)≥B` if `i≥1` by the sizes of x,h, and if `i=0` by `d=D`. The squarefree normalization of `MINWIND` §7 multiplies B by the removed square root from L and multiplies `A₀` by that and the removed square root from `g d`, coprime to B. Thus payment at this N would require `B|A₀`, already a II resplit at m since `k|X₀+H₀`. This finishes the proof.

**Small slot check (EVIDENCE, illustration only, without the extra progressions).** Engine: Python exact integers via uv, no saved lane script; independent SymPy/Python replay in the [Opus audit](../../data/z121/xreview/REVIEW_FOLD_OPUS.md), appendix `replay3.py`. At `p=409992752401` (primality by trial division), `v=t=1,s=8268,u=12397350` give `q=33071,r=4725,e=1,C=12398531`. The `i=0` turn has `l=1,b=3,β=34173296325,δ=1575,j=21695363,λ=1968`. At `k=14175`, `m=102498191644=2²·1181·2393·9067`, one can check both exclusions by looping over `z=2^a·1181^b·2393^c·9067^d` with `0≤a≤4,0≤b,c,d≤2` and testing that neither `z+m` nor `4z+1` vanishes modulo k. This example is not used to justify the prime construction.

**Remaining gap.** The decreasing procedure of §4 changes the actual two cusps with no change of level, but passage to H only controls the last matrix, not the winding already spent. Even testing a fresh local one-turn, (2)–(3) need the particular two divisibilities at m, and §5 rules out repairing an arbitrary success by retaining its trace (II) or slot (I or II). I cannot force a paying switch somewhere else at the prescribed prime.
