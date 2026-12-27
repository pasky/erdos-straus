# SPLICE — simultaneous cuts at one common odd winding

## 0. Result

Result: At every sufficiently large prime `p≡1 (4)` one can supply `≫p^(8/11)` prefix-free returns at one odd `p^ξ ≪ r ≪ p^(1/11)` (`ξ=1/100000`) with **no lower odd based winding and no unbased winding one** even allowing arbitrary reuse of all supplied B-edge labels on either tape, including reversal, and all A edges; `18/23,1/23` in place of `8/11,1/11` relative also to FLOW/UNWIND.
Label: PROVED (rel. `EISEN` §§5–6,8,10–12, `MINWIND` §§6,8 and `WINDSEMI` §19 and their inputs including congruence expansion and the finite pressure check; §7.1 and the improved clauses in §§1,8,10,11 rel. also to the concurrent `FLOW` §§2–8,13, pin `5c803b534`; ineffective); EVIDENCE (finite tests).
Scope: A supplied-family obstruction at the z116 scale, **not** absence in the whole graph. Both versions in §1 allow arbitrary retiming, any number of cuts and new products. §2 gives a positive mixed-arm decoder, §9 a genuine two-jump example at 409. §10 gives a sharp exterior exponent even under logarithmic exclusion (no priority claim). In the undeleted graph §11 simultaneously supplies every two-run prescription through `q≤p^(24/209)` at one odd `R≤p^(1/11)` relative to FLOW/UNWIND. No forcing of the paying conditions, ES, eventual ES or universal Type II claim.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

`EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`, `WINDSEMI` = `notes/z116/WINDSEMI.md`. Compare `notes/z119/SWEEP.md` §3. No external preprint in that sweep is an input. In particular no pair correlation estimate for random residues is being used at the scale of a rare exact contact.

| Screen | Outcome |
|---|---|
| F1 odd squares | The χ cover must be connected (odd turns); it is not at odd squares. The positive test would give actual Type II, not just genus. |
| F2 8/131, 8/241 | 131 outside the theorem; at 241 the decoder uses 4 from two steps of size 2, not the extra even multiplier for 8. |
| F3 4545 | Odd turns do not pay there. No prime comparisons or two-lift geometry asserted at this composite. |
| F4 restricted | All Type II words allowed including the non-★ lines. The blocked set counts **even unbased** one-turn shapes. |

## 1. Operations, relative turns and theorem

Use `A=[[1,0],[2,1]]`, `B=[[1,−2],[0,1]]`, `D=diag(p,1)`, `E=[[0,1],[1,0]]`, `H=ED`. Normalize the two tapes to **both** be positive words

    P=fγ,   Q=E(gγ)E,   HP=QH.

Both start and end A, with at least one B-run apiece. These are precisely nonempty paired positive words with this equation: the geodesic realization in `EISEN` §10 and prohibition on crossing common slits (§8) force the exterior letters. A pure power would be incompatible with positivity on the other tape. As there, the total number of switches is `4ν`. Use the actual SL₂ lifts, diagonal entries 1 mod 4.

**Cuts.** At prefix pair `(X,Y)` the relative state is

    M=Y⁻¹ H X.

Joining two such cuts with equal M is exact, with no sign ambiguity (one can also use the projective matrix since `M₁₂≡1 mod 4`). The first-tape transition between lifts is `X₁ X₂⁻¹∈Θ`, with `Θ=Γ(2)∩Γ₀(p)` projectively. When the quadrangles overlap this is equality of dual vertices by `MINWIND` §5. Without overlap it still licenses an algebraic splice if cuts are ordered on each tape. A path can also move one positive letter at a time in this larger space, right multiplying M by a letter or left multiplying by its inverse. Tape exchange sends `M→pM⁻¹`; reversal reads paths backwards with `M→−J₀ M J₀`, `J₀=diag(1,−1)`. These preserve actual directed paths (reflection and the chart interchange of `MINWIND` §5) and the set of positive returns. For a reversed *word* the matrix is `J₀ X⁻¹ J₀`.

**Exact relative turns.** Choose any one occurrence `X_M` at each state and write `h(c)=ν(X X_M⁻¹)` at occurrence c. A walk from the beginning of a supplied return to the end of one, all of winding r, taking any number of forward pieces with ordered cuts on each piece, has winding

    r + Σ (h(c)−h(c′)),                                               (1)

summing over the jumps `c→c′` between pieces. Indeed the new first tape telescopes to the product of `X_c X_c′⁻¹` over the jumps followed by the last whole return. The parity of each summand is determined by the two sheets at that meeting, by `EISEN` (5). For nonempty outputs the total is positive. Thus a single odd discrepancy cannot lower to a smaller **odd** value; several odd discrepancies in the permitted order could. A sum `1−r` pays by §2. There is no assumption that different jumps can be ordered independently. In the actual graph one can just take all paths in the union, with unlimited edge reuse. This even allows extra full visits to the base.

**A stronger terminal test.** The row space of M modulo p is the projective bottom row `[c:d]` of X. The other projection uses `pM⁻¹` and the bottom row of Y. A **marker** is this label immediately *before* a B on its own tape. Use `t=d/c` projectively. Iterating B subtracts 2; reversal of a B edge gives `2−t`. In particular every cut splice as above inherits all its markers from the inputs, letter by letter. This is still true with arbitrary interleavings before or after a splice and with iterated splicing; even free reduction of backtracks only deletes edges. We allow all A edges without testing them and allow **any** reuse of the two supplied marker sets, taking their union and closing under reversal. We still require an actual paired-positive return, or for an unbased circuit the actual two cyclic tapes with their true projected labels. There is no claim against introducing new B edges on new labels.

**Theorem.** For all sufficiently large `p≡1 (4)` prime:

* One can choose the `WINDSEMI` §19.7 supply itself (including edge-disjoint middles in the χ cover), still with `≫p^(8/11)` prefix-free words at one odd `r≪p^(1/11)`, so the projected-marker test excludes **every winding-one directed circuit anywhere**, and **all based returns of winding below `⌊p^ξ⌋/2`** for an absolute ξ>0. For the based power gap alone one can even allow all markers except `O(√p)` suitably chosen ones; `p^(1/2+o(1))` deletions suffice for both exclusions.
* Separately, one can supply that many prefix-free words of one such r with the same exclusions, and **no based return of smaller odd winding** passing the projected-marker test. This part does not promise disjoint middles. It does not exclude smaller even winding above the stated power threshold.
* Both conclusions hold with `18/23,1/23` relative to the additional §7.1 inputs. Compare `FLOW` §9 (pin `b880ef9ed`): its whole-slits mask blocks based winding one for `p≡1 (12)`; its power gap uses simultaneous segments, not arbitrary reinterleaving. The distinction here is that the **power gap** uses only whole projected slits, and that we can also exclude every **smaller odd** based period for the second family. The construction is at every sufficiently large prime `1 (4)`.

The main trick is a *second marker*: whenever the large initial A-run would lead to a B edge found on the protected arms, a small rational lift **forces a convergent on the other tape**. Either its last B is missing or there is a forbidden inverse pair across two of the arm prefixes. Thus one of just two whole slits can be removed while keeping the arms available. This works even for very long words.

This differs from `WINDSEMI` §§8–10 (keeping projective rays from products of two given words). Here even the projected-marker test permits many new words, no bounds on the number, order, sizes or traces of substitutions, and in particular does not demand keeping six old rays. It targets the original two tapes, **not** arbitrary six-run rational nullwords paying either ET type.

## 2. A positive two-arm splice

**Arbitrary-depth rule.** From a first input take a prefix Y of its second tape; from a second input take a prefix W of its **reversed first tape**. Require both to end in a complete B-run; let their numbers of runs be i,j. Write

    Y=[[a,b],[c,d]],    W=[[e,h],[k,d′]].

Then for a splice of the form `(P,Q)=(A^u reverse(W), Y A^z)` the exact test is

    |d|=|d′|     and     p b h ≡ −1 mod |d|.

The resulting winding is **`(i+j)/4`**, so this lowers a common odd winding r to a smaller odd one if `i+j<4r` and `i+j≡4 (8)`. Compare the endpoint rule for a single loop in `EISEN` §9; the extra point is that the two long pieces fit *inside the supplied inputs*, even though the other tapes may be much longer.

Indeed `reverse(W)=[[d′,h],[k,e]]`. The equation `HPH⁻¹=Q` forces `d′=d` and

    2u d = p b−k,     2z d = p h−c.

Conversely equal absolute d's give equality since both are 1 mod 4. The congruence gives integrality in both equations by unimodularity and parity. They suffice by the determinant. The ratios `b/d,h/d` are in `(0,1)` and `c/d,k/d` in `(−1,0)`, by the negative even continuants. Thus u,z are positive. If the first tape of the first input starts `A^U`, its first-column ratio bottom/top is `<2U`. On the normalized second tape its second-column ratio top/bottom is therefore `<2U/p`, and is at least `b/d` since Y ends at a complete B-run (the finite convergents from below). So `U>p b/(2d)>u−1/2`, giving `U≥u`. Reverse and exchange for the other end. This proves that the cuts exist and the winding follows by counting switches.

In the original g chart (undo E) the seam matrix up to sign is `[[e₀,C],[K₀,q]]` with `C=|c|, K₀=|k|, q=|d|, e₀=(p+C K₀)/q`. If `q≤√p` then `e₀>K₀, q>C`. A point `iy` on the f axis maps into the g quadrangle if

    C(q−C)/(e₀(e₀−K₀)) < y² < q(q−C)/(K₀(e₀−K₀)).

These inequalities say squared absolute value exceeds real part and real part is less than 1. The interval is nonempty since `e₀q>C K₀`. Use generic geodesic segments through this cell to realize the two original paths, as in `MINWIND` §5. No overlap is needed for the algebraic version.

**Payment.** Here is an exact way a relative turn `1−r` can occur. In one supplied return suppose the **second** tape starts with complete runs `A^s B^t`; in another the **first** tape ends with complete runs `B^v A^w`. Assume

    st=vw,     q=4st−1,     q | p+4sw.                               (2)

Then one can splice these arms to a winding-one return, with an actual common dual cell for suitable realizations if `q≤√p`. The two-run pieces in (2) need not be shared by the other tapes. The inputs may be distinct high returns; no assertion that (2) holds for a particular supply.

Indeed write `s=ma,w=ka,(m,k)=1,t=kd,v=md`. Then `b=(pd+a)/q` is integral, since `4swd≡a mod q`. Take `u=kb,z=mb`. The splice uses

    first prefix   (A^u, A^s B^t),      second suffix   (B^v A^w, A^z).

The resulting words satisfy the equation by `EISEN` (7), equivalently `vw=ts, vu=tz, pt=4uvw−u−w`. These equalities also force (2) for this shape. The output pays by

    p=4mkab−(a+b)/d,     4/p = 1/(mkab) + 1/(pdmka) + 1/(pdmkb).

For **any** based winding-one output in (1), the three runs per tape follow from the switch count and the same equations decode it. In particular one is not inferring positivity from a character.

The fit and geometric clause are the arbitrary-depth rule with `Y=A^s B^t`, `W=A^w B^v`: the inverse test becomes `4ptv≡−1 mod q`, or `q|p+4sw`. It is a tied residue, not an independence condition on two randomly chosen cuts.

## 3. Sparse set of unbased turn markers

Fix `K=400`, `L=2K+3`. Let `T` contain the first L markers (or all if fewer) of the lone cyclic B-run on either tape of **every** unbased one-turn circuit. Include their images under `t→2−t`. Then

    |T| ≤ p^(1/2+o(1)).                                               (3)

Use `MINWIND` §6 with first tape `A^a B^b` and second `A^{a′} B^{b′}` in cyclic order. Its notation translated here is

    a=g h j,    b=g v m,    a′=g v j,    b′=g h m,    C=hv,    D₁=jm,
    p=4gCD₁ r₁ x−D₁ r₁²−4C x²,   y=gD₁ r₁−x.                         (4)

The `r₁` here is a packet variable, not the winding. That note proves both cyclic words are mixed, and provides a reduced packet with `x≤y`, `r₁≤2gCx`, `gCD₁ r₁ x<p`. Hence `min(Cx,D₁r₁)≤√p`. Given `C,x`, both `D₁` and `r₁` divide `p+4C x²`; given `D₁,r₁`, both `C,x` divide `p+D₁ r₁²`. In either case g is fixed after these choices. Divisor bounds give at most `p^(1/2+o(1))` packets including splittings. At fixed cyclic first word at most two projective starting rows are possible (left eigenlines mod p; the matrix is nonscalar since `0<a,b<p`). Likewise on the second. This proves (3).

We need **which** lines, not just their number. The first marker of the first tape, possibly after reversing the circuit, has representative

    t = m r₁/(2h x) ∈ (0,b]                                         (5)

using a reduced packet. Indeed the intertwiner in the original g chart in `MINWIND` §6 has lower row `(2h y,−m r₁)`, so after the initial `A^a` it is `(−2h x,−m r₁)`. In the reduced packet these entries are nonzero mod p. One can equivalently start directly with the eigenline calculation: the choices `x,y` give the two first-marker values modulo p, with sum `2b` by `4Cxy≡D₁r₁² mod p`. They are distinct since `x≠y`, `x,y<p`, as there. Reversal sends the first value to `2b−t` (reverse the **last** marker). This handles the reduction even if the original joins were at entirely different cells. The real inequality in (5) uses `r₁≤2gCx`.

## 4. A variable first digit and protected arms

We keep the large supply construction, but reserve a set of initial and final paths which can survive *additional* exclusions. The growing parabolic block below is inspired by the concurrent `FLOW` §10.1 (`git show b880ef9ed:notes/z120/FLOW.md`); the extra first digit J is what lets us forbid both signs of inverse contact on the arms. Let `δ>9/11` be the fixed pressure exponent of `WINDSEMI` §19.6. Choose constants

    0<ξ<λ<1/22,        9/11 < σ < (1−2λ−2ξ)δ.

Set `N=⌊p^λ⌋, F=⌊p^ξ⌋`, let `J∈[N,2N]` be an integer to be chosen, and prefix the separated bounded-digit system there by the digit J followed by F digits equal to 1:

    z = φ_J φ_1^F(z₀),          φ_j(u)=1/(2j−u).

The initial list thus has F+1 digits. The `z₀` are chosen **before J**, separated by at least `C (NF)²/p` for a large fixed C. They can number `≫ (p/(NF)²)^δ`, by stopping the fixed-block system at this scale as in `EISEN` §11 Step 3. Thus the z have spacing `≫1/p`, with as large a fixed spacing constant as needed: the derivative on the original compact subinterval of (0,1) is comparable to `(JF)^−2`. After J every digit is `≤K`, and consecutive 1's are bounded in number **in the original tail**.

Use the `MINWIND` §8.2 arms in the `−1/(pτ)` coordinate for the second chart (τ in the first upper half-plane). They go high horizontally towards `−z`, then vertically to height between `H₀/p` and `2H₀/p`, then make the bounded shift there. On a forward arm the first tape is `A^i` with `i=pz/2+O(1)`; the second is a prefix of

    A^J B A B A ...       (F alternating unit powers, then the original tail).   (6)

Indeed the chart applies a sign reflection to the normalized second tape. Reflect and reverse to obtain the incoming arms. Use distinct anchors, thinning by a constant where necessary. Fix `η=10^−6`. We check the uniformity issues caused by J,F, in particular that we can make the arm height as small a fixed multiple of `√p` as we need.

* For integer `b≠0`, `‖bz‖≫1/(|b|+JF)` where bars with double strokes denote distance to an integer. In fact write z as the image of `z₀` by the integral determinant-one matrix of `φ_J φ_1^F`, of norm `O(JF)` and with denominator `D≍JF` there (by `φ_1^F(x)=1−1/(F+1/(1−x))`). For `|bz−a|≤1/D` the integral numerator of `bz−a` has coefficient of `z₀` equal to `b/D+O(1)` by the determinant. Apply uniform bad approximation of `z₀` (`MINWIND` §8.2) or use a nonzero constant numerator. Hence no bounded nonzero vector `((pa+2i b)/√p,b/√p)` of a shifted or reflected lattice can have `b=o(√p)`, exactly as needed in `MINWIND` §8.2. The same compactness/no-horizontal proof gives the fixed core constants and the good bounded shift.
* The shift clearance still holds. At heights `t` between any two fixed positive multiples of `1/p`, the heights `t/|b(−z+it)+a|²` for primitive `(b,a)` are uniformly bounded: for `0<|b|≤JF` the bound is `O(t(JF)²)` and for larger b use `‖bz‖²+b²t²≫t`. Thus every pointed vertical limit at these scales stays in a fixed compact for all fixed geodesic times. The closed-slit argument of `MINWIND` §8.2 applies: an entire limiting geodesic in the compact cannot have a segment on a cusp-to-cusp slit. The resulting uniform clearance for a segment of log-length `log 2` permits the same choice of large fixed `H₀` (a fixed rescaling of the heights only translates the limit geodesics). The f compact, bounded shifts, and the final finite retention tests can be chosen in the order of that note. Forward and reflected f labels are disjoint since `i≍p/J` and `0<i<p/2`.
* For any prefix `W=[[a₀,b₀],[c₀,d₀]]` of (6) read along the arm put `h(W)=max(|c₀|,|d₀|)`. Then **`h(W)≤η√p`** by taking `H₀` a large enough fixed constant. Indeed each crossed second slit has endpoint denominators Q,R and height at most `1/(2QR)`, with `−z` between the ends. Its width `1/(QR)` gives `R≪Q+JF` by the first Diophantine bound and similarly with the ends exchanged. Since `QR≤p/(2H₀)`, both denominators are `O(JF+√(p/H₀))` with constant independent of `H₀`. There are no vertical slits on this descent. The two columns just after the crossing are bounded integral combinations of those endpoints (one of two fixed exit slits in the current chart). This proves the estimate; choose `H₀` before the compact comparison paths as in `MINWIND` §8.2.
* After the first B and thereafter `|d₀|≥4J−1`, `0<b₀/d₀<1`. Every time a B occurs `|d₀|` grows strictly; A leaves this column unchanged. When the last B is **beyond the fixed F unit letters**, we also have

      |z−b₀/d₀| ≪ |d₀|⁻².                                           (7)

  In fact `b₀/d₀` is the negative even convergent through the last B, allowing its run to be partial. At a complete run the remaining tail is bounded away from 1 by the original tail's bounded runs of 1's: in the determinant-one formula `d−α d_prev≫d` for `d=|d₀|`, previous denominator `d_prev<d`, and such a tail α. For partial `B^l` replace that final `2l` in the continued fraction by the complete real tail at that digit, which is larger by `O(K)`; the denominator only increases. This proves (7). Only `O(log p)` further letters are read after the J-run and F unit letters, since denominators then increase at least geometrically in the number of complete runs. The prefix-free slit separation in `WINDSEMI` §19.7 is unchanged: at denominators `≍η′√p` for fixed small η′ the relevant ratios and approximation constants are uniform, since `JF=o(√p)`.

Here and below arm *prefixes* include intermediate individual letters. The shift adds no second-tape letter. The forward arms, their tape exchanges, and the incoming reversals of both are called protected. We next choose J and prune the tail points to exclude certain coincidences.

### 4.1. No low-height payment and no diagonal contact

We impose the following two exclusions for all the prefixes of (6) in use. In the first, the variables are those of (4), and the equality is rational, not modulo p.

1. No prefix W immediately before a B, **ending in A**, has `d₀/c₀=m r₁/(2h x)` for a reduced packet with `b,b′≤L`.
2. No prefix W with `|d₀|>1` has `d₀ | p b₀² ± 1`.

For each fixed `z₀` the number of J violating either is at most `p^(ξ+o(1))=o(N)`. To see this take any of the `F+O(log p)` possible tail prefixes R, independent of J (take a fixed large multiple of `log p` letters beyond the F unit powers). Then `W=A^J R`, and

    c₀=2J R₁₁+R₂₁,     d₀=2J R₁₂+R₂₂,     b₀=R₁₂.

All coefficients have polynomial size in p: the initial alternating unit powers grow only linearly by the all-2 continuant recurrence, and only logarithmically many bounded digits follow. In 2, `R₁₂` is nonzero and the divisor assertion has only `p^o(1)` possibilities by the divisor bound.

In 1, `g,h,v,m≤L` by (4), and `(r₁,x)=1` since a common factor squared would divide p. Thus for an integer `l≠0`, `|l|≤2hm`, we have `2h x=l c₀`, `m r₁=l d₀` (the row is primitive). Substitute in

    p+4C x² = D₁ r₁(4gC x−r₁).

Both x and `r₁` are now rational affine functions of J with bounded denominators. At least one of the two factors `r₁,4gC x−r₁` is nonconstant since `R₁₁≠0`. Clearing bounded denominators, its nonzero integral linear value divides a fixed integer multiple of `p+4C x²` at a hit. For clarity write the factor after clearing as `aJ+b_*` and the numerator of x as `uJ+v_*` with denominator s. Multiplying through by `a²s²`, the divisor must divide a bounded multiple of

    a²s²p + 4C(a v_*−u b_*)²,

strictly positive and of polynomial size. The divisor bound proves the assertion. Consequently **one common J** works after losing `o(1)` of the points by averaging over J. This averaging selects auxiliary paths, never the prime.

### 4.2. No off-diagonal contact

Write `b₀/d₀=k/n` with `n=|d₀|>1`, `0<k<n` in (7). We can further ensure that no two such arm prefixes of common n have

    p k k′ ≡ ±1 (mod n).                                             (8)

The `k=k′` case was 2 above. A denominator n arising from a B among the fixed F unit letters has **just one** possible k: the common digits fix the column, and every later B increases n. For all remaining columns (7) applies. For each k there are at most two candidate `k′`, since `n≪√p` and the fractions are reduced. Thus for each point only `O(log p)` potentially conflicting columns remain. A conflict with `k≠k′` requires the two underlying real points to lie within `O(1/n²)` of distinct fractions separated by `≥1/n`.

Use the finitely many shells `p^θ≤n<p^(3θ/2)` starting at `θ=λ/2` and multiplying θ by `3/2` up to covering `O(√p)`. In each shell divide `[0,1]` into intervals of length `p^(−7θ/4)` (truncate the last). Retain intervals independently with probability `1/log²p`, also independently across shells, keeping points retained at every scale. Conditional on retaining a given point, each of its `O(log p)` candidate partner neighborhoods lies in at most two intervals in the relevant shell, both different from the point's interval. The probability of any surviving conflict for that point is `O(1/log p)`. Discard points in conflicts; expectation leaves a choice retaining at least an inverse polylogarithmic fraction. We still have `≫p^σ` separated points and hence forward and backward anchors in the retained comparison core. No mutual independence of the conflicts is assumed.

## 5. Marker exclusion (arbitrary retiming)

Allow all B markers outside T and, inside T, **only** the B markers of the protected arms, on either tape, including their reversals. Denote the resulting symmetric rule by S. Every A edge is allowed. No unbased winding-one circuit satisfies S.

Suppose otherwise. Its first `min(L,b)` markers on the first tape are in T and therefore supplied by arms. Before a forward B its arm ratio has form

    t₀−2j,      0<t₀<1,     0≤j<K,

by the last A-run and j previous letters in that B-run of (6); a reversed marker has form `2+2j−t₀`. These are primitive rational lifts with numerator and denominator `≤3η√p` in absolute value by §4, including the reversal `t→2−t`. The pure-A part of an arm has no B. Since the next marker along a B-run subtracts 2 modulo p, the lifts must also decrease by 2 **over the rationals**: the cross-product discrepancy is at most `36η²p<p`. The whole allowed interval has length less than `4K+2`, so `b<L`. Similarly `b′<L`. This argument does not require the markers to come from the same arm.

Use (5), reversing if necessary. Its numerator and denominator are at most `2L√p` since `r₁²≤2gCx r₁<2p/D₁` and `x²≤gD₁ r₁ x/2<p/(2C)`. Thus equality of its value to the first arm marker also lifts **exactly**, by `12Lη<1`. All the markers `t−2j` along the run have the same real class modulo 2. A forward and a reversed marker cannot share this class, by the two open intervals just displayed. They cannot all be reversed: `0<t≤b` would put the last at `≤2−b≤1`. Thus the first is forward, and `t>0` means no previous B in that run. It is the prefix ending in A excluded by §4.1(1). This proves the terminal exclusion. In particular S is not merely a constraint on assembling three runs from three old, unsplit runs.

## 6. The second marker and how to select the blocked slits

Let U denote the set of B markers on the protected arms, including both tapes and reversal. We prove two stronger facts:

1. Given the larger initial A exponent u of **any** based paired return (after exchange if needed), one can specify **one marker not in U** that the return must use. The choice depends on u and the protected set, not on the rest of the return.
2. All based windings below `F/2` can therefore be excluded by forbidding `O(√p)` markers outside U. This is a covering estimate for the *first deviations* from a long initial pattern, not a count of the words.

### 6.1. From the first marker to a compulsory second marker

Call the larger-initial-run tape P and the other Q, with initial A exponents u and s. At
`x=Q₁₂/Q₂₂=P₂₁/(pP₁₁)` the negative even continued fractions give

    0 < x < 1,      px=2u−θ,       1/x=2s−θ′,      0<θ,θ′<1.

In particular `2u>√p`, and the first B marker on P is `[2u:1]`. If not in U, use that marker. Otherwise choose a realizing protected prefix, from a forward arm W immediately before a B, or using the reversal of this marker. For a forward instance let R=W, for a reversed instance let R=WB. Write `D₀=|R₂₂|`, and choose signed `c=±R₂₁` so that our marker is `[c:D₀]`: this is possible since reversal replaces `d/c₀` by `(2c₀−d)/c₀`. Thus

    2uD₀−c = p n,      |c|,D₀ ≤ η√p,       (c,D₀)=1.

Here n is even, D₀ odd, and `(n,D₀)=1`. We have

    D₀² |x−n/D₀| ≤ (D₀²+D₀ |c|)/p ≤ 2η².

Moreover `n>0` since `2u>√p`, and `n<D₀` since x is less than one and equality is impossible by parity. In particular `D₀>1`. The chosen prefix R on the bounded-tail arm has fraction `k/D₀=R₁₂/R₂₂` in (7). Unimodularity gives

    p n k ≡ ±1 (mod D₀).                                              (9)

**Which convergent?** By Legendre's criterion `n/D₀` is a regular convergent of x (including x itself). Its parities force it to be an **even-index negative convergent**. Indeed x reads the even negative digits of Q through the last B-run, since the final A leaves the second column unchanged. For negative digits `d₁,…,d_l` (`l≥2` even), let the convergent columns be `v₀=(0,1),v₁=(1,d₁),v_i=d_i v_{i−1}−v_{i−2}`. They alternate even/odd and odd/even. Convert to the regular fraction

    [0;d₁−1,1,d₂−2,1,…,d_{l−1}−2,1,d_l−1].

The columns are successively `v_i−v_{i−1},v_i` for `i<l`, then `v_l`, by the two recurrences. The skipped intermediate columns are odd/odd. Eliminating internal zeros by joining their two neighbors, and absorbing a final 1 if needed, only removes columns. Thus `n/D₀` occurs at the end of a full B-run of Q.

The reduced fraction fixes the entire word Z through that B: the negative digits are unique by the ceiling algorithm. **Take the marker of its last B.** This is the promised second marker and depends only on u and our choice from U. We show it is not in U. Write `Z=Z₀ B`. The bottom row of Z has largest entry in absolute value `D₀` by continuant growth; that of Z₀ has height at most `3D₀`. If its marker is in U, equality modulo p lifts to equality of rational row directions since `18η²<1`. It cannot come from a reversed arm: the ratio immediately before any B in the forward word Q is in `(0,1)−2j` for some `j≥0`, disjoint from all reversed ratios. The bottom row therefore coincides with that of a forward arm prefix, since the rows are primitive and their last entries are 1 mod 4. Two such A-starting positive words with equal bottom rows coincide: their quotient on the left is an upper unipotent B power, and a nonzero such power is impossible by freeness. So Z itself is a prefix of a forward arm. Its fraction `n/D₀` contradicts (8) by (9). This also treats the case of the same arm.

This conclusion needs no bound on ν. It is crucial to use a **compulsory** second label of the return being blocked. A random deletion of one edge of one realization would not exclude all the other realizations of the same words.

**Positive version: one projected coincidence forces the other tape.** Forget U and its avoidance restrictions. Take any paired input as above with larger u on P, and a second input whose reversed first tape has prefix R through a **complete** B-run. Suppose `D₀=|R₂₂|<√p/2` and

    [2u:1] = [−R₂₁:R₂₂] mod p.                                      (10)

This says the *one-tape* directed edge at the first B of P agrees with the edge in the other input at the beginning of the indicated B-run read forward. It does **not** assume an equality at a dual vertex. Since `−R₂₁/R₂₂∈(0,1)`, take `c/D₀=−R₂₁/R₂₂`, so `0<c<D₀`. Now `D₀²|x−n/D₀|<2D₀²/p<1/2` and the same convergent proof forces Z on Q. Moreover the sign in (9) is **negative** by `R₁₂ R₂₁≡−1 mod D₀`. Thus §2 applies with `Y=Z,W=R`, cutting exactly at u, giving an actual common cell and the turn count there. The second input does not have to be comparable on the other tape. If only R is supplied, not a full second input, the same formulas still *construct* the paired return, but may use new edges.

At `D₀<√p/2` a fixed u has at most one such R: two lifts `c/D₀` are equal by the determinant bound, and the negative digits of `D₀/c` recover the runs of R in reverse order by the bottom-row recurrence. The converse construction takes any such primitive even/odd `c,D₀` with `0<c<D₀` and `2uD₀≡c mod p` for which `D₀/c` has all even negative digits: the length is even by parity. To find this candidate, take ordinary convergents of `2u/p`: `|2u/p−n/D₀|=c/(pD₀)<1/p`, so one must be `n/D₀`; recover c by subtraction. This gives a direct test at u with **no** search over the rest of the second tape. For a winding-one splice both the expansion here and the forced one must have length two.

### 6.2. A power gap with only whole slits

We can now force the long unit prefix of (6) on **every** surviving based return, not just on the attached arms. This is the point of using the second marker. It upgrades a logarithmic prefix-cover argument, and differs from `FLOW` §9.2's deletion of *segments* according to their two concurrent tile labels. In particular no interleaving changes our exclusion.

Fix u,s as in §6.1 and name the tapes accordingly. All the following forbidden lists are symmetrized under marker reversal and apply on both tapes. Never forbid a marker in U.

1. Since `(2s−1)^2<p`, forbid the first-B markers `[2s:1]` for all `s≤√p` except `s=J`. These are indeed outside U. A match with a protected marker lifts to equality of rational row directions since the discrepancy is at most `(2√p+1)3η√p<p`. The ratio `1/(2s)` cannot be a reversed one. By the equal-row argument of §6.1, the arm has to begin with exactly that A-run, hence `s=J`.
2. Suppose the first deviation in the **interior** of Q from the F alternating unit powers after J is a B-run of exponent at least 2. Forbid its second B marker. It is determined by the position of the deviation. If instead the first deviation is an interior A-run of exponent `2≤l≤M=⌈p^(1/2−2λ)⌉`, forbid the first B marker immediately after that A-run. These lists have size `O(FM)=o(√p)`. The rows have height `O(JFM)=o(√p)`, by the all-2 recurrence and at most one extra A power of size M. Thus any match with U lifts exactly, again cannot be reversed, and would identify the full prefix right up to and including the tested B. Neither deviation is possible on an arm. The subsequent B in the A case exists by the interior qualification.
3. For an interior A-run of size `l>M` at this first deviation, suppose the prefix before it has j runs. Its fraction x₀, through the preceding B, has denominator `d=j(2J−1)+1` by the continuant recurrence. Then

       0 < x−x₀ ≪ 1/(M d²).

   This follows by the determinant-one formula since the next real digit is `2l−α` with `0≤α<1`. As `px=2u−θ`, this leaves `O(1+p/(M J² j²))` integer candidates u. Summing costs `O(F+p/(M J²))=O(√p)`. For each feasible u forbid the **one** marker of §6.1. Here merely forbidding the marker `[2u:1]` without checking U would be unjustified.
4. Finally exclude the case where Q has fewer than 2F switches, starts with exponent J and has only unit interior runs. Its fraction x ignores the final A-run. Hence there are `O(F)` possible values of x and u, and we again use §6.1. After 1–3 this includes any Q terminating before the test has inspected F interior runs.

The lists in 3–4 require no feasibility oracle: on a candidate u with `[2u:1]∈U`, try the second marker by the displayed reconstruction. Omit the deletion if the required tests fail, including if that marker is in U; this cannot skip any feasible u. All costs above count projected B slits, **not** the number of segments into which they are subdivided. Thus the total is `O(√p)`.

Every surviving Q begins with J and then F interior unit runs. The same holds at the end for the smaller terminal tape by reversal. If both are on the same tape and overlap with fewer than 2F switches on it, all interior runs are unit and 4 applies. Otherwise the two ends account for at least 2F switches, in total. Therefore

    ν ≥ F/2.

This power gap alone uses only the `O(√p)` list of this section. To also exclude **unbased** winding one impose §5's rule S, costing in total `p^(1/2+o(1))` by (3). Neither cost affects the next proof.

## 7. The robust middle-path input

Here are details on using `WINDSEMI` §19 after exclusions. Work in the χ cover there. Mark as unavailable any set of dual edges of total original μ weight `≤c p^σ` for sufficiently small fixed c, **on the middle paths only**. In particular this can include every f or g slit with B label in T: a whole private slit has weight 1, each oriented marker specifies the projected side up to a bounded multiplicity (bottom row of the chart modulo p specifies the f label; exchange for the other tape), and the cover costs a factor two. Thus the loss for T is `O(p^(1/2+o(1)))`. This uniform control of a sparse set of moving slits, not a length estimate per slit, is important.

For cuts S of cells separating a fixed positive multiple of `p^σ` retained forward and backward anchors on either side, the **original** μ outflow Q is `≫p^σ` by `WINDSEMI` (32) and exact balance. Its proof uses expansion inside the retained core, not a lower bound on the density of the particular anchor subset. For arbitrary S the same note's §§19.2–5 give

    min(V(S),V(Sᶜ)) ≪ T_* Q + p log p/T_*       (10≤T_*≤√p/10),

with V the original μ volume; the imbalance bound there is applied to the original graph, not to our punctured graph. At the separating cuts use `T_*=√(p log p/Q)` to get `Q≫min(V(S),V(Sᶜ))²/(p log p)`.

Consequently there remain `≫p^σ` edge-disjoint directed middles with distinct endpoints, each of length `O(p^((1−σ)/2)√log p)`. To spell out the modification to §19.7: give available directed edges unit capacity and cost, with unit-capacity zero-cost attachments at the anchors to a new source and sink. For minimum-cost integral flow of value `k≤c′p^σ`, on a residual distance cut at integer j from zero to one below the sink distance there are no **used** arcs entering (reverse would cost at most zero), so at most k used arcs leave. All but k source anchors are inside and all but k sink anchors outside. The same holds for the reachable set if the sink is not reachable, an impossibility since removing unavailable edges and used arcs still leaves at least `Q/2` outflow for small c,c′. There are no negative residual cycles by minimality. The available unused outflow across every such distance cut has tails at level j and weight at least `Q/2`. Hence the level volume is

    ≫ max(p^σ, min(V(S),V(Sᶜ))²/(p log p)).

Summing as in §19.5 gives the stated distance bound: below `M=p^((1+σ)/2)√log p` on either end at most `O(1+M/p^σ)` levels, and in each band `Z…2Z` above M at most `O(1+p log p/Z)`. Nonpositive sink distances already obey the upper bound. Augmenting by one and re-minimizing bounds total cost by the distance bound times the flow value. Decomposition at `⌊c′p^σ⌋` gives the claimed paths after keeping the cheaper half.

Attach the prescribed arms. The initial J identical letters have no extra switch charge, and each arm uses `≤F+O(log p)` switches. Thus each resulting based winding is odd and `≪F+p^((1−σ)/2)√log p ≪p^(1/11)`. For the first part of the theorem forbid T and the §6.2 list on the middles, of total weight `p^(1/2+o(1))`. Then every return satisfies both marker rules, and they can be taken distinct: the second-tape prefixes contain slits with shadow of length `O(1/p)` about their selected real points by §4 and `WINDSEMI` §19.7. Thin by a bounded factor to ensure incomparability (or choose large enough initial spacing). Pigeonholing the odd values retains `≫p^(8/11)` words. The construction does not say the minimum in the whole graph is greater than one.

### 7.1. Transfer to the simultaneous z120 bounds (PROVED relative also to the stated sibling inputs)

In `notes/z120/FLOW.md` as of `5c803b534`, §§2–8 and §13 (the latter using the stronger UNWIND pressure threshold), the cut comparison works with `σ>19/23` and a single nonnegative measure w of bounded mass per whole slit. We take those inputs as stated, not as reviewed here. More explicitly use `δ>19/23` from its §13, increase fixed K to the digit bound there, reduce η until `12Lη<1`, and choose `0<ξ<λ<1/23` sufficiently small that `19/23<σ<(1−2λ−2ξ)δ`. All §4 estimates hold, with O(F+log p) initial and terminal switches.

For cuts separating the two large anchor lists the same constant-compact comparison of its §6 gives `B≫p^σ`, B the two-way w mass. The other estimates of `FLOW` §8.4 use no special position of the anchors: choosing T there with exponent `(1−σ)/4+ε` gives `Q≥B/4` and `min(V(S),V(Sᶜ))≪p^((1−σ)/4+ε′)B` for outward w mass Q and w volume V, with arbitrarily small fixed loss ε′. The **original** w is used also on cuts in the restricted residual graph. For `≤c p^σ` whole slits removed and `k≤c′p^σ`, bounded w mass per slit and per edge again leaves at least `Q/2` available and unused. Thus §7's level argument, now summing the linear volume bound over `O(log p)` dyadic ranges as in `FLOW` §7, gives middles of length `O(p^((1−σ)/4+ε′) log p)` and `≫p^σ` of them. Since `ξ,(1−σ)/4<1/23`, the losses can be absorbed. This is precisely the robust input needed for both conclusions, including every stage of §8. No assumption on how the two tapes were interleaved is imposed on the marker exclusions.

**Explicit ξ in both versions.** The tangent sums in `WINDSEMI` §19.6 (respectively `FLOW` §13) bound the sum of derivative powers from below by `1.0025` uniformly at `s=9/11` (respectively `19/23`). Each conjugated derivative is `≥10^−16`, since `j,k≤2800` and `b+ct≤10^8` in the notation there. Thus the sum still exceeds one at `δ=s+1/20000` since `1.0025·10^(−16/20000)>1`. The same bounded-distortion blocking as there applies. This permits `λ=1/80000, ξ=1/100000`: `(1−2λ−2ξ)δ>s` in both versions. This does not evaluate the onset.

## 8. Blocking *all* lower odd projected splices at one winding

Start with the forbidden marker set of §§5–6. At each stage choose a based paired return of **minimum odd winding** using no forbidden marker. Such a return exists with the bound in §7 while there are at most `c′′p^σ` forbidden markers for a sufficiently small fixed `c′′>0`: the construction can be rerun at each step, since all the forbidden markers are outside U and remove only bounded μ apiece on the middle paths. Delete the compulsory marker of §6.1 for this return and its marker reversal, i.e. forbid both on **both** tapes. This excludes every realization of this pair of words and keeps the forbidden list disjoint from U.

Repeat `⌊c′′p^σ/4⌋` times. The initial `p^(1/2+o(1))` cost is negligible. The odd minimum is nondecreasing. At some value r a consecutive block contains `≫p^(8/11)` distinct pairs. At the **start** of the block they were all available and r was already minimum among all odd paired returns allowed there. Thus arbitrary reuses of their combined markers, including reversal and tape exchange, cannot produce any smaller odd winding. In particular (1) precludes every orderable sequence of jumps giving negative even total in a nonempty output. These returns also retain the exclusions of §§5–6. This is an existence argument for bad supplies; it need not be an efficient algorithm to find the block.

**Prefix-freeness at fixed winding.** In fact distinct paired returns of the same winding cannot have comparable words on either tape. Suppose P is a proper prefix of `P′=P Z`. Then Z starts in A: in the f quadrangle after P the B exit is common, and the geodesic realizing `P′` crosses no common slit. It also ends in A. Up to sign Z has a nonnegative unimodular lift by `EISEN` §6 (a pure A power is allowed). Thus `H Z H⁻¹` too has a nonnegative lift which is integral since both returns belong to the group. In the unique nonnegative L,R factorization (here L is the lower unit shear and R its transpose), the normalized second tape Q therefore projects to a prefix of the corresponding word for Q′. The number of R letters cannot decrease; it is exactly twice the B-run count on that tape by `EISEN` §6. On the first tape the B-run count increases strictly unless Z is a pure A power. In the latter case `H Z H⁻¹` is a nonidentity upper shear and adds R letters strictly. The switch formula therefore gives a strictly larger winding. Tape exchange proves the other case. This finishes the theorem.

## 9. Two relative jumps that really do pay (finite checks, EVIDENCE)

At `p=409`, list run exponents starting in A on both normalized tapes. For a single §2 example take

    (118,192,4)                     (1,2,2,9,1,1,1,1,1,1,26)
    (26,1,1,1,1,1,1,2,15,2,1)     (4,283,117).

Both have winding 3. Condition (2) gives `(117,2,1)` and `(1,2,117)`, cutting **inside** the first run 118. Reversing and exchanging tapes and swapping the two inputs gives (10) with `u=117`, `D₀=7`, `c=2`, `n=4`: this time the other prefix `4/7` is forced.

For the genuinely multiple example take the following three returns of winding 3:

    L   (2,15,110)                   (52,1,1,1,1,1,1,1,1,4,1)
    M   (1,5,1,2,1,1,1,1,1,10,1)    (108,26,105)
    R   (36,13,28)                   (3,2,1,1,1,1,1,3,1,1,4).

At prefix lengths **in letters**, jump as follows:

    L at (9,52) → M at (10,123);    M at (12,127) → R with (25,4) letters left.

In the original g chart the two common states are `[[-7,−6],[4,−55]]` and `[[9,8],[−50,1]]`. These are actual overlaps: `2i` and `i/20` respectively map into the open g quadrangle. The cuts in M are ordered on both tapes. Use generic geodesic segments between selected interior points as in §2. Each jump used alone gives winding 2 (relative change `−1`); together they give winding 1. The output `(2,8,26), (52,4,4)` pays with `(a,b,d,mk)=(26,2,4,2)`. This is not ★.

**Necessity of three sources in a one-pass graph.** Take *all* pairs of prefixes of each of these inputs, with arbitrary interleaving, even without geometric overlap; include all reversals and exchanges. Put in the directed transitions for a single next letter on either tape. In this fixed graph repeated edge use is allowed. No two inputs together have any path spelling **any** winding-one based return. This check does not add the new edges that might be obtained by retiming outputs after taking some jumps. The replay stores respectively 66,124, 43,340, 11,124 distinct edges, enumerates all 20 target pairs at 409, and for each two-source union checks each target grid of prefix lengths by forward reachability. Completeness of the target list follows from §2: assume `a≤b`, write `D=mk`, use `1≤4Dab−p≤a+b` so `(4Da−1)a≤p+a` and `p/(4Da)<b≤(p+a)/(4Da−1)`, then check divisibility of `a+b` and the coprime splits. Reverse to allow the other order.

```
. ~/.bashrc
ulimit -v 650000
timeout 30 uv run --offline --no-project python -B scripts/z120_splice.py
```

One exact engine, not cross-reviewed. It also checks the absence of Type II at 9,25,49,121,625,4545 and the missing even multiplier at 131,241. The simple arithmetic test (2) finds a payment with `st≤60` at all 14 ★ zeros and at 193,241,2521,3361,66529 by direct search, **not** by constructing the large-p supplies; at 3361 the words are `(34,5,5),(25,1,170)` and at 241 the multiplier is odd. To challenge (10) separately, `challenge()` takes the three-run first tape `(u,v,w)`, `u≤(p−1)/2`, `v<p`, `1≤w<p` forced by integrality when possible, and strips nearest even multiples on the partner through 63 steps. At 17,41,73,97,193,241,409,577 this gives 7,071 positive controls; in both orientations as applicable it checks 192 small rational lift hits in (10), 49 of output degree greater than one, confirming the compulsory convergent and the reconstructed pair by exact matrices. These counts are not counts of distinct orbits. The finite computations are not inputs to §§1–8.

## 10. How rich can a blocked family be? A sharp exterior exponent

Distinct words at fixed winding can be multiplied to inflate their number. Instead measure **distinct first choices**: the larger of the two initial A exponents, denoted u in §6, and similarly the larger terminal A exponent by reversal.

Let `Δ` be the supremum of s for which, at some fixed block length n, a finite family of n-fold compositions W of

    ψ_{j,k}=φ_1^(j−1) φ_k,       j≥1,  k≥2,

has `Σ_W (inf_[0,1] W′)^s>1`. Then `9/11<Δ<1`. The lower inequality is `WINDSEMI` §19.6. For the upper, `Σ sup ψ′ = Σ_{j,k} (2j(k−1)+1)^−2 < ζ(2)²/4 < 1` as in `MINWIND` §8. The sum of the suprema to power s converges for `s>1/2`, so the strict upper bound persists for some `s<1`, and submultiplicativity applies to every block length.

**Corollary (PROVED rel. the same inputs).** At a prescribed prime `p≡1 (4)` tending to infinity, the number of possible u over **all** based paired returns, even allowing unbounded winding, is `p^(Δ+o(1))`. Even under the following simultaneous requirements one can realize a set I of `p^(Δ+o(1))` distinct choices:

* every pair in `I×I` is realized as (larger initial exponent, larger terminal exponent) at the **same odd winding `≤p^(1/11)`**;
* the combined projected markers admit no based winding `≤.03 log p` and no unbased winding one. In fact for each fixed exponent loss in `|I|≥p^(Δ−ε)` the logarithmic exclusion may be replaced by `⌊p^ξ⌋/2` as in §1, with ξ depending on ε.

This last version allows products and need not exclude shorter odd windings **above** the logarithmic threshold. It asserts the exponent, not a constant fraction of all possible u's or uniformity over pairs of *both tapes' initial* exponents.

**Upper bound.** By §6.1 it suffices to cover all finite even negative fractions (any length) at resolution `ε=1/p`, since `px=2u−θ` with `0<θ<1`. For a word W of the blocks ψ write `R_W=sup W′`, including `R_empty=1`. For `s>Δ`,

    Σ_W R_W^s < ∞.

Indeed `sup W′/inf W′≤9/4` by the continuant formula: the final digit is at least 4, so the penultimate denominator is at most one third of the last. For any `Δ<s₀<s`, at each fixed length the sum of the infima to power `s₀` is at most 1, by the definition using finite subfamilies. Sum geometrically using `R_W≤9^(−length)`.

At every node with `R_W≥ε` cover its terminal tails of 1's and its children `Wψ` with `R_{Wψ}<ε` (including their subtrees). Every finite expansion is covered this way. In local coordinates put `ρ=ε/R_W`. It suffices to cover the points `φ_1^l(0)=l/(l+1)` and `ψ_{j,k}(0)` at resolution ρ: applying W costs at most ε per interval, and extending into a small child adds at most ε by its own derivative bound. This point set needs `O(ρ^(−1/2) log(2/ρ))` intervals. Indeed `ψ_{j,k}(0)` is within `O(1/(j² k))` of `(j−1)/j`, by the derivative of `φ_1^(j−1)` on `[0,1/3]`. For `j>1/√ρ` take a single strip of length `O(√ρ)` near 1. At each smaller j count `k≤1/(j√ρ)` individually and cover the tail in length `O(√ρ/j)`. The terminal points are included. Thus the local expense is `O_s(ρ^−s)`, summable to `O_s(ε^−s)` over W. This proves the upper exponent.

**Lower bound.** Run §§4–8 for any `9/11<σ<Δ`, choosing a finite block system giving some `δ>σ` in the same argument. It is uniformly contracting, separated, and has bounded digits and bounded runs of 1's, exactly as required in `MINWIND` §8 and `WINDSEMI` §19. Increase K to its digit bound if necessary, take `L=2K+3` and decrease η until `12Lη<1` and `η≤10^−6`. The greedy run in §8 produces `≫p^σ` **distinct u**, since deleting the §6.1 marker precludes every subsequent word with that u. These words together satisfy the two exclusions at the start of the run. Their costs lie in an odd integer set B of maximum `H_*≪F+p^((1−σ)/2)√log p`.

**Common odd cost without a power loss.** For any finite family of odd costs B bounded by H₊, let D be a maximal subset of B with all its subset sums distinct. Then `2^|D|≤1+H₊|D|`, so `|D|=O(log(2H₊))`. Every b in B is a sum of elements of D with coefficients in `{−1,0,1}`, since otherwise D could be enlarged. Thus `S=Σ_{d∈D}d` has the property that **every** `S−b` is a nonnegative sum of available costs. Make S odd if necessary by adding one element of B. This gives a common odd total of order at most `H₊ log(2H₊)`, by padding on the right, and preserves **all** the distinct u.

Apply this to the greedy list with H₊ equal to its maximum cost. Concatenate a padded word for any first choice, one fixed padded word, then the reversal of a padded word for any last choice. Interior B-runs ensure the outside exponents do not change; there are no new projected markers. The new common winding is at most `p^(1/11)` for sufficiently large p by the strict margin in σ, or `p^(1/23)` using §7.1 with `19/23<σ<Δ` and its better bound on H₊. Letting σ approach Δ (fixed for each requested exponent) proves the stated exponent for the maximal size of I. This does not claim that padding implements the hard lowering.

## 11. Positive consequence in the **undeleted** arithmetic graph

The inverse contact in §2 is **the only requirement**, even with the two source returns chosen from a single common high winding in advance of the contact, at the following scales. Here we do not use the bad arm set of §§4–6.

**Theorem (rel. §7 inputs; improved clauses rel. FLOW/UNWIND as in §7.1).** Consider **all** even-run positive words W starting A and ending B with denominator `q=|W₂₂|≤p^κ`, and write l for the maximal run count requested. There is a common odd degree R where one can prescribe any such W as a prefix ending with a **complete** run of either normalized tape, and independently any such word at the reversed end of either tape. The initial (respectively final) *factor* realizing this prescription can be taken to have no proper nonempty based prefix (respectively suffix), to have more than one turn and to continue beyond W by arbitrarily many further switches as p increases. For all sufficiently large primes `p≡1 (4)`:

* With just the z116 pressure and geometry, for `0<κ<1/2` and any fixed `0<σ<(1−2κ)δ` with δ as in §4, one can take `R≪(l+p^((1−σ)/2)√log p) log p`.
* With the §7.1 inputs, use `δ>19/23` there and `R≪_ε(l+p^((1−σ)/4+ε)) log p` in the range `7/11<σ<(1−2κ)δ`, `0<κ<1/2` (where the parameters of FLOW §§2–8 apply). In particular `R≤p^(1/22)` for **all** such W through `q≤p^(1/209)`; or `R≤p^(1/11)` through **`q≤p^(24/209)` on all two-run W**.

Consequently any depth-two hit (2) in the last range can be obtained from *distinct high inputs* at that R: neither input has to already start or end with the desired return. For example one can arrange that the first input starts in the specified second tape with `A^s B^t` followed by a bounded A-run, whereas the output needs `A^z` with `z>p v/q`. The two sources need not be equal, and changing the cuts to the overlapping-cell realizations is allowed. No claim that this range contains a hit at every p.

**Proof.** For each prescribed W, prefix the formula for the real points of §4 by the actual sequence of its exponents **instead** of J and the parabolic block. The map on the original compact limit set has unimodular matrix entries `O(q)` and real denominator comparable to q by the continuants. Use the same spaced tail set at scale `C q²/p`; this yields `≫(p/q²)^δ` points. The proof of §4 gives `‖bz‖≫1/(|b|+q)` and the same compact comparisons, uniformly since `q=o(√p)`. Also `z,1−z≫1/q` (take b=1), so both margins of the horizontal f index tend to infinity. The second-tape prefix includes all of W and the next A: the crossed slits through that step have denominators `O(q)` by the continuant recurrence, and the prescribed limiting real point is at distance `≫1/q²` from each endpoint by the same Diophantine bound. Thus they are crossed above the stopping height by the semicircle formula. The next A-run is completed too, since the argument includes any fixed number of further bounded runs. The switches used are `O(l+log p)`: after the prescribed run list the tail is uniformly bounded in digits and gaps between digits greater than 1. In fact at least `c_κ log p` further switches occur since each further bounded digit increases continuants by at most a fixed factor and `q≤p^κ`.

Use §7 (or §7.1) with these arms. For `σ≤9/11` the same §7 proof works verbatim with `0<σ<1`: the cutoff `T_*` is admissible by the positive power lower bound on Q. In §7.1 at `σ>7/11`, the scale `p^((1−σ)/4+ε)` is below `p^.2` as required, and the other losses in FLOW §8.4 can be made arbitrarily small. For the middle avoid also all f edges incident to the projected base f quadrangle label (only boundedly many whole slits). Then the f itinerary never returns to its initial label in the interior: on the arms it follows A for strictly less than p letters ending at, or starting from, a nonzero f index. This rules out a nonempty proper paired factor returning to O at that end, **in every retiming**. It does not assert avoidance of a loop at some other base. Thus each W gets a primitive-at-the-end odd factor at the stated cost before synchronization. Take, for instance, two different such factors per W by §7's prefix separation. Exchange and reverse for the other prescriptions.

Apply the common-cost construction of §10 **once to the whole list**. Concatenating the chosen padded initial word, a fixed padded word and a reversed padded word gives R and both independent prescriptions. For a given prescription and tape choice, distinct first factors from the construction cannot become identical upon padding: on the tape where interior visits to the projected base label were forbidden, neither factor can be a proper prefix of the other. Finally the arithmetic of the exponents is `(1−2/209)·19/23=9/11` and `(1−48/209)·19/23=7/11`, with strict room from δ. For the smaller cutoff `l≤q` by the all-2 recurrence, and for the larger use `l=2`. This proves the bounds.

**What is still missing.** The strong and weak supplies differ arithmetically, not just by counts. Even the full exterior exponent and an entire square of cross-choices in §10 do not ensure the inverse pair. Conversely in §11 no accidental agreement of the middle paths is needed once the inverse pair is known. At the terminal depth the missing condition is still the exact residue `q|p+4sw` with `s,w|(q+1)/4`. A concrete next experiment in the full graph is to use (10) as a **forced insertion** on the first newly introduced B slit: enumerate the compelled opposite prefix before looking for a second jump, and track its signed relative turn by (1). The two-jump example shows why testing each discrepancy for an even drop separately loses information. To force a drop this way one must use positions not covered by the avoidance construction, or a mechanism that restores new labels; no such forcing at arbitrary p has been proved.
