# FLOOR — a high-remainder reset, and how expensive it is to reverse

## §0

Result: At every sufficiently large hard prime, one can force a strict signed drop **outside** the old diagonal product, erasing a power-size dyadic divisor of the B-exponent product; most of these sites cannot pay via §3's low-cost walks. The second jump in §4 exceeds that cost bound but adds no coverage or payment.
Label: PROVED rel. [z121 REM](../z121/REM.md) §4 for activation, [z121 PIVOT](../z121/PIVOT.md) §§1,4 for decoding and the elementary terminal count (recalled here), the divisor bound; §2 also PNT, standard second derivative and Erdős–Turán bounds and Dirichlet GRH (Lean verification reported, unrefereed; [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction here not formalized).
Scope: One prescribed-prime break through the dyadic obstruction and a lossy reduction to small floors, not an iteration to 1. The reverse bound is for **starting ratios**, not all paths, and permits arbitrary changes preserving that ratio. Many fresh jumps, unrestricted lifts, Type I escapes, and a single well-chosen start remain open. No proof of ES or eventual ES.
Label for §4 numerical path: CERTIFIED (author substitution and independent Opus replay); EVIDENCE only for the prospects of iteration.
R2 result: At every sufficiently large `p≡1 (8)` a common additive inventory connects `exp(Ω(log p/(log log p)²))` signed shifts and `exp(Ω(log p/log log p))` signed entrances in §5's graph. This is reachability, not a payment theorem. A proper `m|Q` satisfying (15) exists iff (16) holds, giving Type II at shift `d+4j`. The test is independent of R and not forced in §6; it characterizes all such payments only above §7's size cutoff.
R2 label and scope: PROVED (§§5–7, elementary except REM §4 activation, §6 also the §3 terminal bound, PNT and Dirichlet GRH as above). The §7 example is CERTIFIED (author script and independent Opus-C replay, [report §2](../../data/z122/xreview/REVIEW_FLOOR_OPUSC.md)): the unique paying `m≡3 (4)` divisor of Q, at shift `83≠D`. No inference for asymptotic instances; no proof or disproof of ordinary ES.
Review: cross-model [Opus](../../data/z122/xreview/REVIEW_FLOOR_OPUS.md) at `9aa7159d9`, ACCEPT-WITH-FIXES on `00dd46bb3` (§§1–4, scope and independent replays there; F1–5 applied at `d42f98a3b`). [Opus-C](../../data/z122/xreview/REVIEW_FLOOR_OPUSC.md) at `e18074e72`, ACCEPT-WITH-FIXES on `277cdaaf2` (R2 lines of §0, §§5–7 and `scripts/z122_floor.py` only; hand checks including CRT, Fourier and thinning, independent example and toy replays; §§1–4 and their fixes, REM activation, PIVOT count and GRH input taken as stated; F1–6 applied).
Triage: BARRIER-SCOPED (§3, merge with the existing PIVOT/REM reset incidence line); §1 valuation count DATA/NULL, §§2,4 scoped constructions only. R2: NULL/DATA (§§5–7, scoped construction, WAVES only).
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The two signs in §2 and the signed M,B of §§5–6 require negative characters; unavailable for the Jacobi character of an odd square.|
|F2 numerator 8|The Type II decoder needs no even multiplier; C in §7's example is odd. Neither the supply of near misses nor the reverse bound implies `8/131`, `8/241`, or a C-even hit.|
|F3 composite zeros|The sign and joint Fourier supplies are at primes. No inference from activation, projection or the drops to positivity at 4545.|
|F4 restricted zeros|Both levels are free at the terminal; (15) uses composite diagonals too and is only one possible exit. No (★) or single-line assertion at 409, 2521, 3361 or elsewhere.|

**Screening.** One prime throughout, no inference of an endpoint hit from a sign or a positive measure. We force two *open* rounding windows and all divisibility for a change of actual diagonal, not an average over p. §3 uses the scale gap in the opposite direction: most such choices cannot be recovered from any terminal by the indicated operations. The exact endpoint still needs a divisor (REM (1) at `R=1`); neither a finite menu nor a near-square identity is used.

## 1. What needs erasing

At a prime `p≡1 (8)` use positive integer sites

    q=4st−1,    Q=4uv−1,       w=qu−pt,       r=4vw−q=qQ−bp,
    b=4vt,      z=sw,          d=4su−p,       H=b/r.

Require `r>0, 16r²<p`, so activation follows from REM §4 even at `w≫√p`. Each site has its own four letters; there is no requirement to continue one word. The opposite orientation exchanges `(s,t)` with `(u,v)` and uses `W=dv−s` in place of `w=dt−u`. We have

    p+4z=qd,    4su=p+d,     4wW=p+rd.

In particular `d,W>0`. At a target diagonal `m≡3 (4)` and defect `R>0, R≡1 (4)`, put `U=(m+1)/4, V=(m+R)/4`. The arithmetic test for a landing with product `Z` is

    m | p+4Z,       Z | U V.                                          (1)

Indeed split `Z=S w'` with `S|U, w'|V`, then `T=U/S, v'=V/w', u'=(pT+w')/m` are integral; see REM §1. In particular `b'=4UV/Z`. The site pays at `R=1` by PIVOT §1.

**Two monotone quantities for the three REM (12) rows.** Direct substitution gives

    Z=U/H,    H'=H(1+m/R);   Z=V/(R H),   H'=H(1+m);   Z=4UV/(R H),   H'=H.     (2)

Since `R,r` are odd and `4|m+R,m+1`, `ν₂(b)` is preserved by the last row, or indeed any ratio-preserving move, and increases by **at least two** in each of the first two. No growth bound on w or restriction `m|qQ` is needed. Merely dropping `p>16w²` in PIVOT (7) cannot prolong that exact rule by more than one initial step: `w'=r/v` automatically restores the strong bound.

Here is a short quantitative consequence of the valuation. Among primes `p≤X`, at most `O(X log³(2X)/2^L)` admit **any** walk from anywhere to 1 by the three rows and arbitrary ratio-preserving moves with at least L first/second rows, even without the size guards. Indeed at the terminal PIVOT §1 gives

    p=4Djk−(j+k)/g,       g|j+k,      b_end=4Dg²,

so `4^L|Dg²`. We have `D≤X/(2jk)`. With `i=min(L,ν₂(g))` we must have `4^(L−i)|D`, `2^i|g`. For `n=j+k≤X` there are at most `τ(n/2^i)` choices of g if `2^i|n` and none otherwise. Use `Σ_{j+k=n}1/(jk)≪log(2X)/n`, `Σ_{a≤X} τ(a)/a≪log²(2X)` and sum `Σ_{0≤i≤L} 4^(i−L) 2^−i≪2^−L`. Thus for almost all primes even `L>(4+ε)log₂ log p` is impossible (base 2 outside). This average is **not** used to count paths at a prescribed prime. Nor does its constant exclude short PIVOT chains.

## 2. A forced fresh drop at every prescribed prime

**Theorem.** For every sufficiently large prime `p≡1 mod 8` there are `≫p^.47` pairs of sites with

* `χ(q)=χ(m)=−1`, `χ=(·/p)`, `m∤qQ`, `Z=z`, `v=v'=1`;
* `w≫√p`, `1<R=o(r)`, `16r²<p`, `H,H'≥p^.00003`;
* `2^J|t` for `2^J≍p^.00005`, but `T` odd, so `ν₂(b')=2`;
* `r<4t, R<4T`; `(w,t)=(w',T)=1` (gcd), so both are already at their respective REM (3) floors.

In particular the old `ν₂(b)≥J+2` would impose `2^J|Dg²` at every row-only terminal by §1. The `≫p^.47` lower bound holds even counting **distinct output ratios** (and separately distinct input ratios). This need not pay. Relative to the stated GRH input, the large p is arbitrary, not selected in a progression. The optional congruences in §4 give all these properties **and** a family of second drops, but those lose control of the incoming product.

**Mechanism.** Take `q_i=α q_*`, `n/α` integral, `r=q_* n−p`, `d_i=1+n/α`. Then

    s=v=1,   t=(q_i+1)/4,   u=(p+d_i)/4,   w=(q_i+r)/4,
    q=q_i,   d=d_i,         p+4w=q_i d_i.

Thus the third available large factor is **d**, not the opposite diagonal Q. Choose `β|d_i`, `m=d_i/β`, and `c|w,(m+1)/4`. At the new site take

    S=c,   T=(m+1)/(4c),   w'=w/c,   v'=1,   u'=(p+β q_i)/(4c).

These are (1) with `Z=w`. Writing `F_i=(q_i+r)/d_i=α(q_*−p/(n+α))`, we have exactly

    R = m(β F_i−c)/c,            H'=(1+1/m)/(β F_i−c).                (3)

The last small **absolute** discrepancy, not just relative agreement, will make the new guard hold. The signs cost four alternative values of c. We force all four together before selecting either sign.

### 2.1. Congruences and real centers

Write `x=p^(1/2000)` and `2^J≤x^.1<2^(J+1)`. Take three distinct primes `λ,h₀,h₁∈[x,2x]`, each `1 mod 4·2^J` with character −1. By Dirichlet GRH the weighted prime count is `x/(2φ(4·2^J))+O(√x log²(px))` by projection onto that progression and the negative sign; twisted characters are nonprincipal since `p∤4·2^J`. Prime powers are absorbed. For `i,j∈{0,1}` set `α=λ^i, β=h_i^j`. Choose also two distinct primes `log p<ℓ₀,ℓ₁≤log² p` not dividing `p−1` or any `α+1, p+αβ` (PNT; exclude `O(log p)` primes). All logarithms in the estimates are natural.

Choose four pairwise coprime odd integers `c_{ij}` prime to `λ h₀ h₁ ℓ₀ ℓ₁`, as follows:

    c_{i0} = α² x² + α x^.75 + O(α² x^.5),
    c_{i1} = h_i c_{i0} + e_i,         h_i x^−.1 < e_i < 2 h_i x^−.1.

Choose the two `c_{i0}` first. In addition require all four c prime to p, to the primes ≤1000, and to every nonzero `αp−γθ, αβ−γθ` for `(α,β),(γ,θ)` in our four choices. Each required interval has length `≫x^.5` and the integers to avoid have product `P=x^O(1)`; inclusion-exclusion costs `O(τ(P))=x^o(1)` against relative density `φ(P)/P≥1/τ(P)`. Now choose positive real `y,z₀` so

    α² y + α z₀ = c_{i0} + (e_i+x^−.1)/h_i         (i=0,1).

Subtracting λ times the first equation from the second shows `y=x²+O(x^.5)`, then `z₀=x^.75+O(x^.5)`.

Impose on `n,q_*` the following congruences, for **both** i and both j:

    n≡2 mod 8,          λ|n,                   q_*≡−1 mod 4·2^J,
    n≡−α mod h_i ℓ_i,                          q_*≡1 mod ℓ_i,
    n≡−α(1+β) mod c_{ij},                      αβ q_*≡−p mod c_{ij}.       (4)

They are compatible by the coprimalities. At each odd prime ≤1000 append one joint residue pair for `n,q_*` avoiding common divisibility of `t,u` at the two old sites and of `T,u'` at the four new ones: this omits at most six pairs, since each tested pair consists of separate affine functions with unit slopes. The progression steps N for n and M for `q_*` satisfy `N≤x^(17+o(1)), M≤x^(14.1+o(1))`: the four c have product `≍x^14`. We need

    n₀=√(p/y),    |n/n₀−1|<x^−7,       |q_*−p/n−z₀|<x^−7.            (5)

### 2.2. Rounding and verification

There are `≫p^.476` pairs in (4)–(5). Indeed in progression-index coordinates the n interval has length `K≥p^(.5−25/2000+o(1))`. The phase `(p/n+z₀−q_res)/M` with `q_res` the prescribed residue has second derivative `≍p N²/(M n₀³)` in absolute value, between `p^−.51` and `p^−.48` for large p. For nonzero frequencies through `p^.03`, both normalized terms in the second derivative estimate are `O(p^−.2)`. Erdős–Turán gives discrepancy `O(p^−.03)`, smaller than `x^−7/M≥p^(−21.1/2000+o(1))`. This proves the claimed count, without a p average.

Now `q_*≍√p x`, `n≍√p/x`, `r/n=q_*−p/n∼x^.75`; in particular `r∼√p x^−.25`. Also `q_*/n=y+O(x^−5)`, so

    β F_i = β (α² y+α z₀) + O(x^−2).

Indeed the denominator `1+α/n` contributes a negligible error and `β α²≪x³`. Thus `β F_i−c_{ij}≍x^−.1` in every case. Choose i so `χ(q_i)=−1` and then j so `χ(m)=−1`; neither integer is divisible by p and the available multipliers have negative character. Put `c=c_{ij}`.

By (4), `q_i≡−1 mod 4·2^J`, `d_i≡m≡3 mod 8`, `c|m+1`, `c|p+β q_i`. This gives the two integral sites above, including `c|w`, with T odd. The auxiliary `ℓ_i|m` divides neither `q_i` nor `Q=p+d_i−1`, proving freshness. The old `w≫√p` is odd. From (3), `m≍√p/(xαβ), c≍α² β x²`, so `1≪R≍m x^−.1/c=o(r)` with R tending to infinity. Both H bounds and both guards follow; `H=(q_i+1)/r`. For the stronger fixed-product floors, minimality of `v=v'=1` alone would not suffice.

### 2.3. Floors and multiplicity

We can keep a fixed positive fraction of (4)–(5) while requiring `(t,u)=1` and `(T,u')=1` at **all six** candidates, before sign selection. This is equivalent to the gcd assertions since `w≡−u mod t` and likewise at the new site. We give details because the two coordinates are not independent samples. A common prime l must divide both entries on the respective line:

    old: l|α q_*+1, n+α(p+1);       new: l|n+α(1+β), p+αβ q_* .          (6)

**Small l.** Primes through 1000 have been handled (at 2 use w and T odd), and the tags `ℓ_i` are excluded by their choice and (4). A prime dividing any c is impossible on the old side by `αp−γθ` and the `q_*` congruence for the corresponding choice `(γ,θ)`. Likewise it is impossible on a new side other than its own by `αβ−γθ` (the four products are distinct). On its own side this c has already been divided out of *both* T and u': the steps `N/(4αβc), αβ M/(4c)` are units at that prime. For primes other than `λ,h₀,h₁` not yet considered both affine slopes are units too. At those three exceptions at least the `q_*` constraint costs a factor l or is impossible, since `(M,λ h₀ h₁)=1`.

For `l≤p^.05` the resulting bound per candidate and prime relative to (5) is at most `2/l²` or `2/l` in the three exceptional cases. Indeed imposing one residue of progression indices at l on each tested variable (only the `q_*` variable if exceptional) just multiplies N and/or M by l. The new n list has length `≥p^.437`, the second derivative is between `p^−.56` and `p^−.38`, and through frequencies `p^.08` the normalized terms save `p^.14`. Discrepancy `O(p^−.08)` is smaller than the new window `≫p^−.061`, giving the bound by the main terms. Summing over the six tests loses less than a tenth.

**Intermediate l.** For `p^.05<l≤p^.4` forget all congruences except (6), and enlarge the n interval to `[n₀/2,2n₀]`. Both variables have specified classes mod l. The phase as in §2.2 now has second derivative `≍p^−.4985 l` and length `≍p^.4995/l`; through frequencies `p^.03` both normalized terms are `O(p^−.033)`. The window has width `O(1/l)`, so the cost summed over these primes is `O(p^.4695 log p)`.

**Large l.** For `l>p^.4`, group in dyads `l≍G`, so `G≪p^.501`. In the old case set `α q_*+1=a l`, in the new case `n+α(1+β)=a l`. Then `a≪p^.501/G` and `aG≫p^.4995`. For fixed a, (5)–(6) force the respective functions

    α(p+1)/l + α p/[l(a l−1−α z₀)],
    (p+αβ z₀)/l + αβ p/[l(a l−α(1+β))]

within `O(p^−.39)` of integers. Indeed approximate `n=p/(q_*−z₀)+O(1)` in the first case and `q_*=p/n+z₀+O(1)` in the second, then divide the other expression in (6) by l. Each a,l gives at most a bounded number of pairs. On the full dyadic interval of integers l the positive second derivatives are respectively `≍αp/G³, ≍p/G³` (the second summands have negligible second derivatives since `aG≫p^.4995`). Through frequencies `p^.04` the normalized terms are `O(p^−.05)`. Thus Erdős–Turán and summation over a cost `O(p^.461 log p)` in all. This finishes the thinning, with no equidistribution in the prime p assumed.

Now `0<r<4w`, `0<R<4w'` and the two gcd conditions give the fixed-product floors by REM (3). A supplied old site recovers `q_*,n` given i. A new one recovers them given i,j from `m,d'=β q_i` and `d_i=β m`. Hence the count of distinct sites loses at most a constant on either side. The guard lemma below then gives `≫p^.47` distinct H on each side.

## 3. The inverse cost at one prime

**Guard lemma.** Call a site guarded if `r≤4 max(t,v)`. Retain `16r²<p` throughout §3, including in (9). For any specified H, the number of guarded sites with this H is `p^o(1)`, in fact at most `exp(C log p/log log p)` uniformly. This count includes both orientations and high w.

Indeed all entries are polynomially bounded: `d=s/v+u/t+(r−1)/(4vt)≤su+1+r/4`, hence `su≪p`, `d≪p`; from `4wW=p+rd` we get `t=(w+u)/d≪p`, `v≪p` as well. Reduce `H=B/A` with `(A,B)=1`. Write

    g=(r,b)=(qQ,b)=hk,    h=(q,v), k=(Q,t),
    q=q₀h,   Q=Q₀k,   t=t₀k,    v=v₀h.

The gcd identity follows prime by prime since `(q,t)=(Q,v)=1` and both diagonals are odd. Then `r=A h k, 4t₀v₀=B, q₀Q₀=Bp+A`. Factor the last two products, at divisor cost. Orient so `r≤4t`. Then

    h≤4t₀/A,      q₀ h≡−1 mod 4t₀,       k|q₀ h+1.

Thus there is at most one h, then only divisor-many k. All other entries follow. This proves the lemma with the classical maximal divisor bound. Without the guard the same proof costs an extra `1+min(r/(4t),r/(4v))` on a range with a prescribed upper bound for this minimum, by the length of the interval for h.

**Fresh moves.** Require the landing guarded. From a guarded source with `r<4w` in its chosen orientation, allow *any* landing such that at least one of the source integers

    q,    z,    rd,    qQ                                             (7)

is a divisor of a member of the target list `m, mQ', Z, p+4Z, d', R d', (p+d')(p+R d')`. Here `Q',d'` refer to the target, as in §1. This includes §2, all exact z preservations, arbitrary refactorizations going from the old shift pair to the new primary shift `d'=rd`, and all changes preserving the diagonal product (not all jumps just to its divisors). Also allow `m|p+4z` with `z≤m`, **without** preserving z. In this last case m determines z by reduction. The list could be replaced by any bounded number of polynomially bounded positive integers specified by the target.

From a fixed output H the number of possible input ratios for a fresh move is `≤exp(C log p/log log p)`. Apply the guard lemma and use divisor bounds to recover one of (7). For q given, `t|(q+1)/4`, `w≡−pt mod q`, and `0<w<q`: if `v>1` use `r<4w`, if `v=1` use `r≤4t≤q+1`. Hence w and `v=⌈q/(4w)⌉` are determined after t. For z given, `q|p+4z` reduces to the preceding case. For `rd` given, recover `r,d`, then factor `p+d,p+rd` for `s,u,w,W` and recover `t,v`. For `qQ` given, r is determined modulo p hence exactly, and q and Q determine divisor lists for all letters. These are all uniform divisor costs.

**Theorem.** Fix `δ>0`. Start at any site with `H≥p^δ`. Consider the following moves, in any order, always keeping `16r²<p` but **not necessarily decreasing r**:

1. Arbitrary moves preserving H, including REM row 3, interchanges and rescalings.
2. REM rows 1 and 2 as in (2), any m. Require only in row 1 that the new `v'` be minimal in the orientation of (1), i.e. `R<4w'` (in particular the full fixed-product floor works).
3. The fresh moves above, with `H'≥p^δ` after each such move.

At this prescribed p the number of **distinct starting ratios** reaching `r=1` by walks with at most L fresh moves is at most

    p^(.4+o(1)) exp(C_δ (L+1) log p/log log p).                       (8)

In particular even `L≤c log log p` for sufficiently small c depending only on `δ=.00003` leaves a vanishing fraction of §2's output ratios able to pay. This is not a bound for unguarded moves or jumps to unrelated levels. It is a counting obstruction, like PIVOT §4: (8) and the analogous (9) compare terminal count times reverse degree with **any** family of starting ratios, giving a vanishing fraction already at `≫p^(.4+ε)` distinct ratios for `o(log log p)` changes and subpower cost. They do not address a single selected start.

*Proof.* Every row 1 landing satisfies `T/w'=U/Z=H`, so `R<4w'≤4T`, and `H'=4Tv'/R>H v'≥H²` since `v'=(m+R)/(4w')≥U/w'=S H`. In row 2 write `g₀=(A,R), K=R/g₀`. Then `Z/V=(A/g₀)/(B K)`, so `B K|V`, hence `m≥K(4B−g₀)≥3H R`. Thus `H'≥3H² R`, implying `4T v'≥3H²R²` and the guard. Either row has inverse cost `≤exp(C log p/log log p)` in H by the guard lemma: after recovering a landing site, the source H is specified by (2). Between fresh moves the number of such rows is bounded in terms of δ alone since `H≪p²`. Ratio-preserving moves vanish from the reverse count.

There are at most `p^(.4+o(1))` terminals, by the elementary part of PIVOT §4. To recall it, with `e=(j+k)/g` fix e and factor `4Djk=p+e`. Alternatively, ordering `j≤k`, we have `gjD≤p/e` since `2Djk≤p`. Any pair of `g,j,D` determines divisor-many possibilities by factoring `4g²Dp+1=(4gDj−1)(4gDk−1)`, `gp+j=k(4gDj−1)`, or `p+4Dj²=e(4gDj−1)`, respectively according to which letters are fixed. In dyadic boxes take the two smallest, giving the minimum of `e,(p/e)^(2/3)` up to subpower factors, including divisor-many splits of D, since `g j D≤D(j+k)j/e≤2Djk/e≤p/e`. This is at most `p^.4`. Counting backwards from their ratios, including the choices of move types, proves (8).

**Cost version, without a lower bound on H.** For a walk count just the changes of H. Allow either row in (2) with no minimality hypothesis. For the fresh moves remove both guards and the condition `r<4w`, and in the `m|p+4z` option allow arbitrarily large z. Charge on each change the product of these applicable factors (take an empty product as 1):

    all landings:       max(1,R/(4 max(T,v'))),
    fresh source:       max(1,r/(4q)) max(1,r/(4w)),
    m|p+4z option:      max(1,z/m).

With total **multiplicative** cost ≤C and at most J changes the bound becomes

    C p^(.4+o(1)) exp(C₀ (J+1) log p/log log p),                     (9)

with absolute `C₀`. Indeed use the unguarded guard-lemma estimate and dyadically sort the three displayed costs. In the reconstruction from q there are now `O(1+r/(4q))` possible w since `4w≤q+r`, and `O(1+r/(4w))` possible v since `v=q/(4w)+r/(4w)`; read the ratios here as upper endpoints of the assigned ranges. In the last option the residue for z costs `O(1+z/m)` possibilities. All entries are polynomially bounded by the retained `16r²<p` and the guard-lemma size calculation, so the dyad choices cost only `(log p)^O(1)` per change, absorbed as in (8). Thus for most §2 outputs even dropping the H bound and all guards, `J=o(log log p)` requires cost `>p^.06` for every such payment.

## 4. A genuinely lossy second jump, and the open bridge

**Simultaneous target choice.** This illustrates the cost lost in (9), not new coverage: (10) can be produced directly. In §2 one may prescribe any squarefree `E≤x^.1` with all its prime factors above `log³ p`. For every resulting output one can then make a **further** strict signed drop with diagonal `k` for *every* divisor `k≡3 mod 4` of E with `χ(k)=−1`. This includes the whole following small-side menu: for each `a|(k+1)/4`, take

    s''=(k+1)/(4a),     t''=a,    w''=least positive residue of −pa mod k,
    u''=(pa+w'')/k,     v''=⌈k/(4w'')⌉,         r''=4v''w''−k.         (10)

Thus `r''<4k≤4p^.00005`; minimizing further at fixed `(k,s''w'')` is allowed. No lower bound on H at this last site. One may for example simultaneously prescribe `≫log p/log log p` primes `3 mod 8` with negative sign in `[log⁸ p,2log⁸ p]` with sufficiently small implied constant (same GRH projection as in §2.1, then impose the product bound).

**Proof.** Append `n≡q_*≡0 mod E` to (4). In choosing the c's require each to be in one prescribed residue modulo E avoiding 0 and p at every prime divisor. In the inclusion-exclusion argument discard primes dividing E from the avoidance product, since the prescribed residue is already a unit; the progression lengths are still `≫x^.4`. All other congruences are compatible. The n and `q_*` steps both acquire E, so the second derivative in §2.2 increases by E, the list and the window both lose E, and the exponent in the main count is at least `.5−46.3/2000+o(1)>.476`. The same derivative ranges used there and for small l still hold: `N≪x^(17.1+o(1)), M≪x^(14.2+o(1))`, the n-list even after multiplication by `l≤p^.05` has length `≥p^.437`, and `x^−7/(M l)≥p^−.061`. Primes dividing E cost no losses in the thinning since t and u' are units there. The other ranges forgot (4) anyway.

We have `k|q_i`, `k|p+4Z` at the §2 output, while `m=d_i/β` is a unit modulo k and so is `Q'=4u'−1=(p+β q_i−c)/c`. Thus `k∤m Q'`. In (10), `4s''w''≡−p mod k`, i.e. `s''w''≡Z mod k`. All formulas now follow by substitution; the jump is strict because (3) gives `R≫√p x^−8.1` and `k≤x^.1`. It uses the last option of (9) with an enormous loss `Z/k≫√p` (the first reset has `Z=w≫√p x` in the Vinogradov lower-bound sense). The stationary-product obstruction of REM §7 does not apply to either jump.

**A full path as an arithmetic check** (CERTIFIED; not the asymptotic parameters; EVIDENCE only for the prospects of iteration). At `p=6780139385444881` of REM §6 the following rows are `(q,s,t,v,w,r)`; recover u as `(pt+w)/q`:

    534247087  1  133561772   1  136591693  12119685
     12691019 43      73785   1    3176551     15185
           31  8          1   1         18        41
           71  2          9  18          1         1

Direct substitution gives `p>16r²`, `(w,t)=1` and `q^((p−1)/2)≡−1 mod p` at each row; primality by the order of 29 as in REM §6. At each step `m|p+4z` but `m∤qQ`. The first two products are identical. In the third row the d-factor `218714173724047` is divisible by 71. The last row pays with denominators `2u,18p,18pu`, `u=859454288295830`. All checks here use just the displayed integers (author replay and [independent Opus replay §2](../../data/z122/xreview/REVIEW_FLOOR_OPUS.md)). The third row is not guarded. Taking the smaller defect 9 instead at 31 via `t=2,s=4,w=5,v=2` would lose this particular factor 71 since the new d differs by 16.

**Remaining gap.** The second move spends the cost in (9) by *forgetting* the quotient `(Z−s''w'')/k`. Its outputs (10) can already be written down from p and k, so a paid output would still require the exact tied divisor; there is no argument that even one chosen k pays. More sharply, under failure at k the next integer available for a similar drop is

    d''=(p+4s''w'')/k = (p+4Z)/k − 4 (Z−s''w'')/k.

It is the **difference**, not the planted cofactor `(p+4Z)/k`, which must supply a new diagonal.

**What lifts actually buy.** For any signed diagonal k and any desired signed `j≡3 (4)` with `40kj<√p`, even the incidence `j|d''` costs nothing if we allow an increase of defect. Use `s''=1, a=(k+1)/4` and replace `w''` by `w''+ik` with `j≤i<2j` chosen so `j|d''+4i`. This changes `u''` by i; use `v''=1`. The site is still active since its defect is between `4j` and `10kj`, and at j one can now drop to *any* of (10) with k replaced by j. In particular **both planted traps of REM §§7–7.1 can be exited** by resetting at their own small diagonal k=q in this way, then moving to `j=L` (their auxiliary prime with `p≡−1 mod L`). Both are negative by the planting and reciprocity. At j take `a=1`, giving `w''=1` in the new coordinates and defect 1. This deliberately uses the known separate (★) payment, exceeds the trap's defect budget and changes the divisor rule. It is not a new way to force such a j.

**Bridge for another attack.** A way to avoid that circular choice would be a contracting score for **unlifted** divisors `j≡3 mod 4` of `d''` with `χ(j)=−1`, or after a lift of controlled relative cost. For each j try the minimum over the whole menu (10) at j and subsequent floors, not just `j<r''/4` (which cannot persist through the least signed modulus). To retain information, one could instead enforce `j|d''+4i s''` at a prescribed **small** number i and select the payment side from *large* factors of that difference. The old congruences do not control these differences, and I have no indefinitely iterable contraction or ES conclusion.

## 5. R2: keep the entire cofactor and use the high orientation

The step `k|p+4Z` in §4 lost control of the *next* factorization. Here one can keep the **same Z exactly** down a divisor chain and expose a second large integer with a different factorization. Allowing detours at other Z gives return routes by signed **product-divisor** steps alone. There is also a way to pay after a change of shift, but I cannot force that last factor. Compare [FREEDOM](FREEDOM.md) §§1–3 (`f658207fc`, rebound and tangent) and [DUAL](DUAL.md) §§10–13 (`b57e75aba`, whole products and two-arm entries). The short bridge is FREEDOM §2's construction. Test (15) generalizes the coefficient in DUAL §11; sufficiency is the standard Elsholtz–Tao Type II parametrization ([Z57_BFII §1](../../Z57_BFII.md)). We prove the identities and bridge below. In particular the `Jp+r` arm below plays a similar role to DUAL's `4p+D`, but the second arm has the same J with the offset **equal to the entrance diagonal**, not the second D in DUAL (9).

Use §1; `X_n=(p+n)/4` for `n≡3 mod 4`. A signed integer is positive, 3 mod 4, with `χ=−1`. A step to **any** active site at signed m is allowed when m divides the current `qQ`, including a new choice at q itself. We need `16r²<p`, not least v at every intermediate site. All connectivity claims concern this choice of graph: its moves have no general monotonicity and do not imply payment. A landing at 1 would decode as in §1. In §§5–7 M and B are signed, `4M | B+1`, and

    D=M R,     R≡1 (4),   χ(R)=1,      16D²<p,
    P=X_D/B  integral,    M² | p+4P.                                (11)

### 5.1. The rectangle

Take **any signed divisor d of M**. Define

    J=(B+1)/d,    r=D/d,   q=(p+4P)/d,   Q=pJ+B.
    Then    qB=pJ+r,    4JP=q+r.                                     (12)

Take **any** `s|gcd(P,X_d)`; no restriction to a particular factorization of `X_d` within this intersection. There is an active pair of sites (letters in the order of §1):

|diagonal|s|t|u|v|w|opposite diagonal|defect|
|---|---:|---:|---:|---:|---:|---:|---:|
|B|d|J/4|(q+1)/4|1|(B+r)/4|q|r|
|q|s|(q+1)/(4s)|`X_d/s`|`sJ`|`P/s`|Q|r|

Indeed `q≡3 mod 4`, `M|q`, `d(q+1)/4=P+X_d`, `(s,d)=1`. At B, `B(q+1)/4−pJ/4=(r+B)/4`; at q, `qu−pt=P/s`, and (12) proves the remaining entries. Both q and Q are signed: `χ(P)=χ(D)χ(B)=1`, `χ(q)=χ(P)χ(d)` and `χ(Q)=χ(B)`. The lower row has exactly

    z=P,       W=sB,       wW=X_D,      H=(q+1)(B+1)/D.               (13)

If `D²<P` and `R>1`, **every** lower row is at its fixed-`(q,z)` floor. Indeed

    w/gcd(w,t) = P/gcd(P,(q+1)/4) = P/gcd(P,X_d) ≥ 4P/(D−d)

using `(P,d)=1` and `P|X_D`. Thus `r<4w/gcd(w,t)` as required by REM (3). In §6 we have `w≫√p` throughout these lower rows. By contrast in the opposite orientation `W=sB` can be very small; the proof does not freeze the other orientation.

**Actual moves.** B exposes `pJ+r` and reaches q in one step. At q the product is `qQ`, exposing **every signed divisor of Q**, while q itself has retained all of M. Every signed divisor of either exposed product can be used at any activated packet there. In particular, if `d|d'|M`, `d'>d` also signed, then `q_{d'}|q_d`, so stepping to the lower row at d' is a **strict** drop in r and in H. By (2) it is outside all three rows, with no change of z. For incomparable divisors the two lower rows still satisfy the fresh incidence (1) with the same z, but the divisor assertion need not hold. For `48MB≤√p`, from any lower row go to M and from there to any such B satisfying (11), including that of a different column or R. Here is the full short bridge from M: at M take `s=(M+1)/4`, `t=v=1`, `u=⌈p/M⌉+i` with `B≤i<2B`, `4u≡1 mod B`. Then `MB<w=Mu−p<2MB`, `0<r<8MB` and B divides `4u−1`. This gives the claimed step at B. The very same bridge gives entry from any signed k with `48k B≤√p`.

This is different from pooling formal sign lists. For instance, as R varies with B,d fixed, Q stays **exactly fixed** and the q's vary: every such packet can go to the common signed Q and return to the desired one via a packet at Q whose opposite diagonal is that particular q (exchange the two pairs in the lower row). The floor at q is not a sink. The return through M uses different moves and may go up in defect.

### 5.2. The remaining prime

Every B supplies an actual divisor `B|X_D` with `B≡−1 mod M`. A last drop by *the same* formula, replacing d by D, would require `D|B+1`, hence `R|B+1`. At prime `R>B+1` this cannot work. More generally, suppose that `M|B+1`, `B|X_D` and allow all splits of this inventory. To pay at D on Type II one needs a ratio of divisors of `X_D` equal to `−1 mod D` (cancel the common gcd, then use PIVOT §1). If `(R,M)=1`, the factors of `X_D` realizing the M-condition must solve the **R-condition at the same time**. The next construction supplies many choices, no control at this remaining prime. Section 7 instead releases Q to look at different shifts.

## 6. Programming many columns and full small-modulus coverage at one p

**Theorem (PROVED rel. Dirichlet GRH as in §0, the divisor bound, REM §4 activation, PNT for the examples and the PIVOT §4 terminal count recalled in §3 for the optional clause).** Put `L=log p, l=log L`. At each sufficiently large prime `p≡1 (8)` prescribe

* any signed `M≤exp(L/(10⁵ l))`;
* any `S≤p^.005`, `(M,S)=1`.

One can choose `≥exp(c L/l)` different signed B's in `[p^.02,p^.032]`, all `B≡4M−1 mod 4M²`, and a **common list** of `≫p^.42` primes `p^.47<R<2p^.47`, `χ(R)=1`, with (11) for **every pair** B,R. All of §5 applies, with `P≫p^.968`, `D²<P`, and `S|P` throughout. Thus all `s|gcd(S,X_d)` are simultaneously retained; every lower row even without the S restriction has `w≫√p`, by the thinning below. At each R, every unit class modulo M, with either χ-sign, has `≥exp(c L/l)` actual divisors of `X_D` representing it. Here c is a sufficiently small absolute constant.

For example one may take M the product of an odd number `≍L/l²` of negative primes `3 mod 8` in `[L¹⁰,2L¹⁰]`, with small enough implied constant. This gives `exp(Ω(L/l²))` different signed d in the rectangle, and one may take S divisible by **all** integers through `c' L` for small absolute c' by the prime number theorem. The common R is not programmed to pay. One may require that **no Type II additive shift is divisible by R**, and at every pair, no terminal diagonal divides `qQ` in a split `m=A C, A|q, C|Q` with `A≥p^.45`. This includes the whole q, but not all its divisors, the separate Q arm or Type I.

**Construction.** We use the same prime projection as §2.1: on a dyad of scale Y in a reduced class mod A, `p∤A`, prescribing either sign, the von Mangoldt main term is `Y/(2φ(A))`, error `O(√Y log²(p A Y))` including prime powers. Use two disjoint products T,V each of `n=⌊L/(1000l)⌋` distinct primes in `[L¹⁰,2L¹⁰]`, none dividing MS. Each product is at most `p^.011`.

Choose T arbitrarily. Among its divisors e take the largest group with common residue modulo `4M²` and common χ-sign. Its size is at least `2^n/(8M²)≥exp(c L/l)`. Take a prime `b₀∈[p^.02,2p^.02]` in the reduced class making `B=b₀ e≡4M−1 mod 4M²`, with the sign making B negative. We may omit all primes dividing any `X_d` at `d|M, d≡3 (4)` since they cost `p^o(1)` candidates. This gives the columns.

To choose V, take n independent uniform draws from the remaining eligible primes, for now allowing repeats. In the group of pairs `(unit mod M, sign)` every nonprincipal character on these primes has average `o(1)` uniformly by the same GRH estimate for individual characters (partial summation; the primes dividing MST cost `O(L)`). Thus the Fourier argument itself uses Dirichlet GRH at conductors as large as `Mp` on primes of size `(log p)¹⁰`, not only the progression counts; no unconditional substitute is supplied. For the law ν of a random subproduct, retaining each draw independently with probability one half, the Fourier coefficient at a nonprincipal character ψ is the product of `(1+ψ(π))/2` over the drawn primes π. Its expected absolute value is at most `.55^(n/2)` by the second moment and independence. Since `2M·.55^(n/2)=o(1)` and the chance of any repeated prime is `o(1)` by the dyadic PNT, we can have both distinct primes and sum of absolute nonprincipal coefficients `<1/2`. Fourier inversion then gives at least `2^n/(4φ(M))` subproducts in each class with each sign.

Put `K=b₀ S T V≤p^.048` for large p. Impose

    M R≡−p mod 4K,        R≡−4p mod M,       χ(R)=1.                 (14)

These are compatible reduced classes as `(K,M)=1`. In the stated R band we obtain `≥p^(.422−o(1))` primes by the projection estimate. We have `K|X_D`, hence `S V|P`. For `a=(B+1)/(4M)≡1 mod M` we have `B q_M=4ap+R`, giving `M|q_M` and thus (11). To ensure high w for **all** splits, if `s≥p^.45` divides `X_d` and P, then `s|M R−d`. If `(s,M)>1` this is impossible: a common prime would divide d and, since `s|X_d`, also p, whereas `M<p`. For each of the `p^o(1)` pairs d and `s|X_d` this deletes at most `1+2p^.47 M/s≤p^(.02+o(1))` choices of R. Thus `w=P/s≫p^.518` on all retained pairs. This proves the simultaneous construction.

For the optional last restriction, §3 counts at most `p^(.4+o(1))` Type II terminals. Their additive shifts are `O(p)` and thus each removes boundedly many primes R. For each terminal diagonal m there are `p^o(1)` splits into `A C` and `p^o(1)` pairs d,B. If `A|q` then `A|pJ+(M/d)R`. At `A≥p^.45` this costs at most `1+2p^.47 M/A≤p^(.02+o(1))` integers R, even forgetting (14). Thus the deletions cost at most `p^(.42+o(1))`, less than the supply. The fixed `.002` exponent margin uses both `K≤p^.048` and the `p^(.4+o(1))` Type II count. A `3/5` terminal exponent would lose the optional clause, not the main construction. This is a fixed-p comparison, not a prime-density extrapolation.

## 7. A crossover that pays, and the missing selection

A whole Q of §6 never pays as a terminal diagonal. In the algebraic setup of §5 a **proper** divisor can pay; this is not asserted for the asymptotic selection of §6. Here is an exact characterization in a range that includes huge composite diagonals. It is the large-divisor argument of REM §5 / DUAL §11 with different coefficients; we include the proof since the offset here is `3 mod 4`.

**Test.** For `m≡3 mod 4, m|Q`, `m>B J(B+J)`, payment at m as a terminal diagonal is equivalent to

    4JB | m+1.                                                       (15)

This is sufficient even below the cutoff. Indeed put `C=(m+1)/(4JB), h=Q/m`. Then `s=B C, t=J, u=h, v=J C, w=B` is terminal, hence signed and accessible. For necessity use (1) at `R=1` with `zz*=((m+1)/4)²`. Since `m|pJ+B` one gets `4Jz=B+i m`, `4Bz*=J+j m` (multiply the first congruence by `4z*`). Both indices are positive: `i=0` is impossible by parity and `j=0` by `(B,J)=1, B>1`. Then

    (ij−BJ)m=2BJ−Ji−Bj.

AM–GM gives `ij≤BJ`, hence `i,j≤BJ`, and the size bound forces `ij=BJ`, `i=B,j=J`. Integrality gives (15). For `m=Q` this requires `B|X_d`, impossible in §6 by the omission at b₀; the size test there follows from `J≤B+1, B≤p^.032, Q≥p`.

**Changing the shift.** The existence of a proper divisor satisfying (15), with no size restriction, is equivalent to finding an integer `j≥1` with

    h=4Jj+1,      B h | X_d+j.                                      (16)

Indeed `Q=4J X_d−1`, so `Q=h(4J B C−1)` gives `h≡1 mod 4J` and `X_d+j=B h C`; the converse follows by reversing the equalities. The new additive shift is `d+4j`, not D. The two conditions `B|X_d+j` and `h|X_d+j` alone need not pay the shared powers in (16).

**Arithmetic example (CERTIFIED, not an asymptotic instance).** Take

    p=100000000054921,     M=d=11,       B=43,      R=26261,
    D=288871,              P=581395350836,         J=4,
    q=9302325587115,       Q=400000000219727.

Use the two rows of §5.1 at `s=1` in the lower row. The second row really needs the high regime: `w=P>√p`. The first product is `43q`, the second `qQ`. Neither marking the first factors nor staying at the whole Q is needed: the second product supplies

    h=17²,   j=18,    m=Q/h=1384083045743,    C=2011748613.

Here `(m,43q)=1`, `m>40√p`, `688|m+1` but `688∤Q+1`. The drop from 26261 to 1 pays by (15), with denominators `B h C,p J B C,p J h C` at shift **83**. Replay `ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z122_floor.py` for all identities, activation, signs and primality by the order of 11. The [independent Opus-C replay, §2](../../data/z122/xreview/REVIEW_FLOOR_OPUSC.md) additionally tested REM (1) at defect 1 on **every** divisor `3 mod 4` of `Q=17²·249607·5545049`; m above is the unique paying one. This excludes no easier payment outside those divisors. The example uses no terminal as a starting packet; the input was selected for a successful proper divisor.

**Gap (Assessment).** The rectangle removes the need to choose a single signed d before the large factors are known. One can try (16) with every d,B, even after imposing the nonpayment clause in §6. But (14) only varies q, **not Q**, so selecting another R cannot make (16) true. To use the moving product one must actually change cuts: for example at `d=M`, `m|Bq=4ap+R`, a divisor `m≡−1 mod 16aR` pays by the same substitution with `J=4a,w=R`. Neither that class nor (16) is forced. The common small-modulus coverage says nothing about the particular R-residue of a chosen divisor of `X_D`. No induction or standard conjectural input here gets from these genuine signed descendants to even one payment at an arbitrary prime.
