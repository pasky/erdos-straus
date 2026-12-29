# TIES — what the full odd minimum can exchange

## §0

Result: At the **global** odd minimum, a same-sheet meeting whose two prefixes and two suffixes both differ as word pairs gives inequivalent minimizers. Predecessor exchanges through the first half-turn, iterated on the resulting words, form either a divisor clique or an alternating path of at most `2⌊√r⌋` edges at winding r. At three, a two-edge path forces one of two explicit shapes. Interacting exchanges supply divisors at a common offset; §7 gives an example closed under a specified larger refit menu at a soluble prime, not evidence for a high miss rate on minima. **R2:** on one pair, physical meetings with either traversal-reversing image require ordered cuts; same-sheet tape-exchange meetings at two physical cuts on a global odd minimum reduce to one projected-row coincidence at a physical cut.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive-word dictionary, character, slit and omitted-edge colors, realization and connectivity), [SPLICE](../z120/SPLICE.md) §1 (coordinates and symmetries), [FLOW](../z120/FLOW.md) §1 (integer lifts), [LOAN](../z122/LOAN.md) §§2,5 (suffix median, transverse sides), [CURL](../z123/CURL.md) §§1,3–4 (polar angle and early ties), [TILT](../z124/TILT.md) §1 (positive continuant rectangles), [SWITCH](../z121/SWITCH.md) §1 (private turns), [THREE](../z122/THREE.md) §8 and [ORBIT](../z123/ORBIT.md) §3 (midpoint), [DELETE](../z124/DELETE.md) §5 (other sign). Inherited caveat per CURL §0: interval monotonicity for LOAN §2's inverted rectangle was reviewed only for plausibility. This caveat does not apply to R2 §§9–10, which use the direct quadrant argument. R2 uses LOAN §5, CURL §1 (strict angle and closed cochain), the §1 rectangle lemma and ORBIT §3. Finite controls including the §5 realization, §7 and §11 calibration: EVIDENCE, exact Python arithmetic, review coverage below.

Scope: At a prescribed prime `p≡1 (4)`. §1 and the uniqueness deductions use the actual unrestricted shortest odd graph. The half-turn classification and price inequalities apply to **any** return, not just minima; the finite prime example is **not** a minimum. R2 §§9–10 concern physical cuts on a single return only; §11 gives a separate arithmetic example. No avoidance claim for all deep ties, no proof of a compulsory hit, no ES or eventual ES claim.

Review: cross-model [Opus A](../../data/z126/xreview/REVIEW_TIES_OPUS.md) (`8a69f2248`, §§1–4) and [Opus B](../../data/z126/xreview/REVIEW_TIES_OPUSB.md) (`f73ca2ad1`, §§5–8 and finite claims), both ACCEPT-WITH-FIXES on `092b7292a`, fixes incorporated here. A checked proofs by reading, all 24 orbit assignments algebraically, and samples of exchanges, brackets, path prices and mixed-end counts (using two lane helpers); not a separate proof check of early completeness, `t²=1` or the `E_i` distinctness formula. No lane machine check of §§1–4. B checked §§5–6 algebra, replayed §7, independently checked charts and 4545 absence, and tested recovery from literal-prefix decompositions (not scaled). Neither re-audited upstream results. The R1 fixes at `3b16ac35a` postdate A and B.

R2 review: cross-model [Opus C](../../data/z126/xreview/REVIEW_TIES_OPUSC.md) (`badb89504`) and [Opus D](../../data/z126/xreview/REVIEW_TIES_OPUSD.md) (`a19e806a4`), both ACCEPT-WITH-FIXES on `e316c57b8`, fixes incorporated here. Both checked §§9–10 by hand and §11 arithmetic. C independently replayed 3,488 returns through winding three at 13, 17, 29, 37 with exact cusp interleaving; not DIAMOND inputs. D used Klein clipping with a float prefilter, checked inverted meetings on roughly 280 sampled returns, 242 minima at 73–197 and the 2621 and 3529 grids, and checked the R1 3529 completion and windows. At 62253361 and 9627601 D checked the word equations but not the grids. Neither replay included a global odd minimum above one or re-audited the upstream lemmas or §§1–8 beyond interfaces and the stated examples.

Triage: NULL (structural); METHOD-CX (§7)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd sheet needs the nonsquare character of EISEN (5). Even in the four-word calculation, `(a−d)²=p(b−c)²` uses nonsquareness. R2 star uses `p|z² ⇒ p|z`. |
| F2 numerator eight | Two width-two shears give 4, not the extra multiplier parity. No 8-output at 241; 131 outside the prime class. (19) does not impose even multiplier. |
| F3 composite | Even *all* positive unit labels in the formal rectangle do not force a drop at three: 4545, §7 (MIN control). No prime graph or class-from-unit inference there; R2 uses prime determinant in the inverted rectangle. |
| F4 restricted | Winding one at O pays full Type II, not just ★ or `II₁`. At 3361 that minimum is one, not the symmetric minimum three. The second test of §5 allows Type I, also in §11. A star hit in (19) gives symmetry, not winding one. |

One p throughout. No averaging input; §4's sparse count is an upper bound on **where the exchange can even be active**, not a transfer to a chosen prime. The modulus in the additional exit is `Z=q+h+1` in §5, on actual divisors of `(p+Z)/4`, not on the group they generate. There is no assumption of many paths at a minimum from [FREEFORM](../z123/FREEFORM.md) §§6–11. The graph is undeleted, without a prescribed lift at a midpoint or any assumption of a complementary cheaper donor.

## 1. An arbitrary tight crossing is not just more symmetry

Use normalized positive tapes

    A=[1,0;2,1],   B=[1,−2;0,1],   H=[0,1;p,0],   D=diag(p,1),
    HF=GH,     M(f,g)=(JgJ)⁻¹ D f,   J=[0,1;1,0].                    (1)

M is the original relative chart of two prefixes. A nonempty return to O has both words starting and ending A, with `n,m≥1` B-runs respectively. Its winding is `r=(n+m)/2`; (1) with these words is sufficient including actual path realization. Odd winding gives a negative character on either diagonal of F modulo p. Count word pairs, **not** retimings. Use τ for tape exchange and `ρ(F,G)=(rev F,rev G)` for reversal of each word, so `*=τρ`. On matrices `rev X=JXᵀJ`. Calligraphic distinctions are suppressed: H in (1) is a matrix, whereas an H move below refers to (3). The four symmetries here are just `1,τ,ρ,*`; rational rescaling need not be a symmetry in this sense.

First take r to be **minimum odd**. At a meeting of two minimizers on the same character sheet, swap the suffixes. The two outputs still have winding r: both are odd, positive and the sum is `2r` (FLOW §1). Equivalently, all paths arriving there in the shortest odd diagram have identical full period, even if they did not use the same last letters. This also follows for formal simultaneous cuts with equal chart and even prefix-period difference by the group computation of SPLICE §1. Opposite-sheet meetings alone give no such conclusion.

**Rectangle lemma.** If the two prefixes differ as word pairs and the two suffixes differ as word pairs, the four paths cannot lie in one symmetry orbit. Thus under uniqueness up to symmetry, all meetings in the full shortest diagram are either common prefixes or common suffixes of the two words, allowing independent retiming. This applies at arbitrary depth; there is no half-turn condition in this lemma.

Indeed write the inputs `P=I V, Q=K W` and outputs `U=I W, V₁=K V`. Each output differs from both inputs, by cancellation. The f projection is injective. Its four possibilities in one orbit are

    X=[a,b;pc,d],   Y=[d,c;pb,a],   R=[d,b;pc,a],   S=[a,c;pb,d],

with the actual SL₂ lifts. Here `a≠d` since otherwise `a²≡1 mod p` gives positive character. All entries have the same strict sign within each matrix by the even continuants, so `a²≠d²`; also `b²=c²` only in the symmetric case `X=S`, when there are just two words in the orbit and no room for an output.

We can exchange the roles of the input and output pairs by the same cut, so any coincidence within a pair may be taken to be `U=V₁`. If `U=V₁` then `P=L U, Q=L⁻¹ U` for `L=I K⁻¹`. Equal nonzero traces force `tr L=2` by Cayley–Hamilton. But the traces of quotients of distinct orbit members are among

    2+(a−d)²,     2−p(b−c)²,     2+(a−d)²−p(b−c)²,

none two. If all four are distinct, we need `P V₁⁻¹=U Q⁻¹`. No matching of two disjoint ordered pairs works. Up to taking the two inverses and interchanging sides compare `XY⁻¹` with `RS⁻¹` or its inverse: the first diagonal would give `a²=d²` or `b²=c²`. For `XR⁻¹` against `YS⁻¹` or its inverse compare first diagonal then upper right, forcing `a²=d²` or `(a−d)(b−c)=0`. For `XS⁻¹` against `YR⁻¹` or its inverse the same comparisons give `b²=c²` or `(a−d)(b−c)=0`. ∎

One consequence concerning **all tight predecessors**: if a proper vertex in the shortest diagram has two distinct incoming word pairs and two distinct outgoing word pairs (whole words to and from that vertex), taking the four combinations forces two orbits. This is stronger than counting paths by last letters, but two independent predecessors alone are not this hypothesis. At a negative Fricke midpoint on a global minimum, the doubled prefix and doubled reversed suffix are odd and have mean r, so both cost r ([ORBIT](../z123/ORBIT.md) §3). Thus there a single predecessor tie suffices by star. In the unique-orbit case a visit to such a midpoint forces the orbit to be symmetric and the approach unique in words. This does **not** promote a minimum at an arbitrary negative midpoint to a global one.

## 2. Two exchanges, with no supplied competitor

Now let P be **any** return, with initial lists `(u,v,...)`, `(S,t,...)` in positive **undoubled** powers starting A. Write

    E=4uS−p,   q=4uv−1,   z=Ev−S=qS−pv.

Then `E,z>0` by the rectangle at `(1,1),(2,1)`. Also

    p > (2u−1/(2v−1))(2S−1/(2t−1)),
    2z < E+(q−2u)/(2t−1).                                           (2)

Write `ρ_f,ρ_g` for the negative continued fractions on the **full** doubled f list and the doubled g list **through the penultimate** run. Then `ρ_f ρ_g=p`: extending the terminal label one a further step on f gives zero (the preceding label equals the last doubled f power); use TILT §1's difference-of-products label formula. Each fraction is greater than the corresponding positive displayed bound, since every nonempty tail has value greater than one. This proves the first inequality; expanding gives the second.

Here are two operations at the initial end. Always include their tape exchanges, and separately use reversal for the terminal end.

**H (hold the two run counts).** For **every** factorization `uS=U s` with `U≡u mod E`, `U>u`, write

    U=u+jE,   S=s+iE,   iu=js=L,   Q=4L−1,   p=QE+4us.

Indeed E and `uS` are coprime (the two initial exponents are below p by no-wrap). Substitute

    (u,v,...) ; (S,t,...)   →   (U,v−i,...) ; (s,t+j,...).             (3)

Here `v−i>0` since `Ev>S`. For the opposite inequality on U exchange tapes. These moves make a clique on precisely the divisor class of u: the altered second powers are determined by the two first powers, and shifts add. The common chart at the prefixes `(u,i);(S)` and `(U);(s,j)` is

    [−E,−2s;2u,−Q].                                                 (4)

The remaining words start B on both tapes. This is the same-side phenomenon of CURL §§4–5; we allow nonadjacent divisors.

**T (transfer a B-run).** Test the single residue

    x = pv mod q in [1,q−1],       x | uv.                            (5)

Here `p∤q` by no-wrap, `(v,q)=1`. If (5) holds put

    k=uv/x,    h=(p−4ux)/q,    ℓ=(z+x)/q,    W=u+kh.

Both h and ℓ are integers by (5); `ℓ≥1`, `S=x+vh+ℓ`, `E=h+4uℓ`. In fact `h>0`. From (2),

    h > (2ℓ−1)(q−2u)−2x ≥ q−2u−2x ≥ −1,

and `h≡3 mod 4`. The common chart at the prefixes `(u,v);(x+vh)` and `(W);(x,k)` is `[−h,−2x;2u,−q]`. Thus one can replace

    (u,v,a,...) ; (S,t,...)   →    (W+a,...) ; (x,k,ℓ,t,...).         (6)

The common continuation starts A on each tape. This changes `(n,m)` to `(n−1,m+1)` and does not change r. Necessarily `n≥2`: otherwise the new first tape is pure A, impossible in (1). From `z≥q−uv=3uv−1` and (2) we also get

    E>2uv+2u−1,       S>uv.                                         (7)

The latter bound follows from `E<2u+2S−1`. Thus the sending tape starts with the smaller exponent. At most one T edge is incident at a given word, including exchanges of tapes. The inverse transfer uses the other tape.

Both common charts are **actual** cells by crossing their imaginary axes (the images of 0 and ∞ have opposite signs), and both approaches are tight at their first lift by CURL §§1,3. The displayed substitutions are matrix identities, or follow by keeping the same continuation at those cells. No divisibility of a *later*, unsupplied word is being presumed. The **other** sign in (5), `y=−pv mod q` dividing uv, pays Type II outright by [DELETE](../z124/DELETE.md) §5: replace the tail after `(u,v)` and refit the other tape. The two signs are incompatible; in fact `(p/q)=+1` in (5) since `p≡4ux mod q` and each factor of `(q+1)/4` has Jacobi symbol +1 at q. Paying via the other sign would require −1.

**Completeness through π.** Use CURL §1's strictly increasing lift of `arg(M₁₁+M₂₂+i(M₂₁−M₁₂))` from zero. Consider an arbitrary nontrivial exchange of the prefix for another arrival at the same chart through lifted angle π inclusive, retaining a common completion to O. By CURL §3 both prefixes have at most two runs on each tape. Strip longest common suffixes independently; the cut is physical by the two-tree suffix median of LOAN §2. Explicitly, in a common ending lift the start tiles of the common suffixes are the two tree medians. Their interiors overlap by the separating-side argument there. An empty tape in an original arrival forces pure A on the other, unique by its chart and CURL (5) (the two-nonempty pure case has different off-diagonals and a B gives negative bottom right).

For nonempty tapes use CURL (5). The first powers have a fixed product `(p+E)/4`, move in their fixed classes modulo E, and determine both B lengths. If different, the B lengths change strictly in opposite directions, since E is nonzero. After stripping, one pair ends B,A and the other A,B, necessarily of form (4) with `E>0` by CURL §4's negative-E overlap exclusion (not its adjacency assumption). The remaining common continuation must use both tapes since the two arrivals differ in their final letters on each tape and both completed tapes must end A. Its next letters must agree: otherwise the two switch totals would differ by two, impossible modulo four. If B,B this is H, if A,A this is T. Conversely (3),(6) realize just such exchanges. This describes the *activated* early ties at all retimings; one cannot count every cell in CURL §4 as active on a given word.

## 3. Shape of the exchange graph; the singleton alternative

Hold the winding fixed, do not identify symmetries, and take connected components using all initial H and T edges. An H clique without T is one possibility, including a singleton. Every other component is a **path**, alternating H and T, with T always transferring in the same direction as one goes down the path. A single T edge is allowed.

Here is the constraint which prevents a tree of choices. Suppose (5) and a nontrivial H are both available. By (7) there is no smaller positive representative than u in its class, so H is as in (3). From (2),

    (2(v−i)−1) E < 2s+q−2u ≤ 2ui+4uv−1−2u < 6uv.

By (7) this forces `v=i+1`, so H is unique. Now `z=E−s < s+q−2u < q+uv`; since `x≤uv` this gives `ℓ=1`. Thus

    q=Q+4u,   h=E−4u,   x=q+s−E,    δ=x+s−2u=Q+2u+2s−E>0.           (8)

Strict positivity follows again from (2) with `z=E−s`. In particular E exceeds `2L` and hence s: the other end of H has the smaller initial exponent s on the other tape. Therefore at a second T beyond this H, the sending tape in the traversal direction is the same as it was at the first T (the edge back would send from the other tape). The number n is strictly monotone at all T steps, and unchanged on H. This proves the path assertion and excludes cycles.

**Consequences for a unique orbit of global minimizers.** Return to minimum odd r. Every edge above produces another global minimizer. T always gives an inequivalent one since `n+m=2r` and changing n by one cannot swap n and m. H also does, with only the following possible exception:

    n=m=r,     F=A^u B^i R,    G=A^(u+iE) R,     p=(4iu−1)E+4u²,    (9)

where R starts B and ends A. In fact (3) preserves the two terminal powers and changes the two initial ones. It cannot be reversal or star: applying the corresponding exchange of ends twice would then leave the two initial powers unchanged. For τ to work the two words in (3) must become precisely one another, forcing `s=u`, `i=j`, and the common R. If this happens the initial exponents differ, so no analogous exception can occur at the terminal end. This argument uses all words, not just shortest paths with a fixed center. In particular a symmetric unique orbit is completely free of early exchanges at **both** ends (its reversed exchange would be an exception at the other end as well).

There is additional rigidity in (9). Write R up to sign as `[a,b;−c,−d]`, all magnitudes positive by even continuants. Then `bc−ad=1` and (1) gives

    R H R⁻¹=[2u,−Q;−E,−2u],     Q=4iu−1,
    a²−pb²=−Q,    c²−pd²=E,     a/b < √p < c/d.                    (10)

In particular the common tail must bracket √p by adjacent rationals, not just satisfy a Pell congruence. Indeed multiply the two prefixes at (4) in the normalized chart `J M`.

This pins all but the first run of R **without a search**. Its `2r` doubled powers in reverse order have negative continued fraction `a/b`; omitting the last digit gives `c/d` by the continuant recurrence. Any irrational strictly between these endpoints has that same prefix of `2r−1` digits by successive ceilings: vary the last argument continuously from the last digit to infinity, keeping the previous digits. Thus the first `2r−1` negative continued-fraction digits of √p must be even. In particular E is forced by the corresponding convergent `c/d`. Moreover the residue of u mod E is forced too: changing the leading B power of R by t adds `2t(c,d)` to `(a,b)`, shifting `u=(ac−pbd)/2` by `tE`. Hence **all** such exceptions at one odd winding (orient as in (9)) use the same divisor class in (3). This does not assert existence of (9) from the continued fraction. The shape itself is nonvacuous: at `p=2621`, `(14,7,1,1,1,1,26);(47,4,1,1,1,1,26)` has `E=11` and winds three (Opus A); no minimum assertion.

Also put `g=gcd(f A powers, g-tape B powers)` on the **whole** pair, and `h₀` the opposite gcd. All scales `t=T/g`, `T|g h₀`, multiplying the first set by t and dividing the other by t, give integral pairs of the same winding by diagonal conjugation. Under uniqueness `g h₀` must be 1 or prime. For `t≠1` the scaled pair cannot be pure reversal (gcd unchanged under reversal), or τ (diagonals unchanged on scaling, swapped on τ and unequal). Only star is possible, necessarily at `t=h₀/g`. This gives the divisor bound and forces scaled reversal symmetry when the product is prime. For `r>1` this latter case cannot have (9): internal A powers in the common tail would agree with their reversed list multiplied by t, hence `t²=1`. Thus a unique orbit either has both contents one or is very rigid under exchange; even the primitive case allows no T, and has **singleton divisor classes at both ends** except possibly the single bracket (9). We have not excluded primitive tie-free pairs.

## 4. Quadratic law and the price of an alternating path

For an H edge in (3) attach `(B,k₀)=(L,E)`; for a T edge in (6) use `(B,k₀)=(uv,h)`. Here B is an integer, not a letter. In both cases for the two indicated factors `w,w′` (respectively `u,s` and `u,x`) we have

    w,w′ | B,        p=(4B−1)k₀+4ww′.                             (11)

For an alternating path with at least two edges put `w_i` equal to the smaller initial power at each vertex; these are exactly those factors on every edge by (7) and the large E in §3. Number the edge from i to `i+1` by i and write `σ_i=+1` on T, `−1` on H. Then

    Z=4B_i+k₀ᵢ  is constant;    D₀=(Z−1)/2,
    B_i−B_{i−1}=σ_i w_i,
    w_{i+1}−w_{i−1}=σ_i (4(B_i+B_{i−1})−Z−1).                      (12)

These are (8) at the common vertex, independent of which order the edges are read in. Adding the last relation at i and `i+1` gives `4(w_{i+1}−w_i)` on the right, so **all second differences of the w's are the same positive δ**. In particular a new interacting pair at the initial end of a word is an exceptional arithmetic event even without minimality. At `p≤X`, (7) and (11) give `L≪√X`. For each L, choose `u,s|L` and `x|L+u`. Equation (8) fixes E and then p. Thus only `O_ε(X^(1/2+ε))` possible p have *any* word at *any* winding with interacting H,T (elementary divisor bound). A long chain cannot be presumed at a general prime.

**Price at every junction.** For n,m as in §2 orient the sending tape first. At the formal cut `(2,1)` on the common word in (8) the TILT data `(d,x₀,y₀,z₀)` are

    (2(E−s), E, q, 2u),    α=E−2u>0,    β=q−2u=Q+2u>0.

In particular `α+β=2D₀` and `αβ+2uδ=p`. Let `K_f,K_g` be negative continuants of the doubled remaining lists, **omitting the last A** of each word. Their lengths are `2n−2,2m−1`. Put `a_f=K_f−K_f^−`, where the superscript deletes the first remaining digit, likewise `a_g`. Set `X=K_f/a_f`, `Y=K_g/a_g`. Then

    1 = −δ K_f K_g + α a_f K_g + β a_g K_f + 2u a_f a_g,            (13)
    δ > α/X+β/Y,              X≤2n−1,   Y≤2m.

Indeed expand the terminal label one using TILT (2) from the cut: the coefficients on `K_f K_g, K_f^− K_g, K_f K_g^−, K_f^− K_g^−` before collecting are `d,−x₀,−y₀,z₀`. The last positive term in (13) is at least two. The bounds on X,Y follow by comparison with all twos in the negative fractions. In particular `δ(4r−1) > (√α+√β)²`. We will use the slightly different bound

    4r δ > 2D₀+2√p.                                                (14)

For this, include the final A on g only in the following boundary interpretation: act on 0 by the remaining f and original g words **with** their terminal powers. Write the two values as `1−1/X` and `−1+1/Y′`, respectively. On f the final A fixes 0, giving exactly the X above; on g the original remaining word starts in inverse A and ends in inverse B, and the absolute value at 0 is the reciprocal of the negative fraction on all `2m` doubled powers. Thus `Y′≤2m+1`. The chart at the cut is `[−E,2(E−s);2u,−q]`; it maps the first value to the second by the remaining word identity. Hence `(δX−α)(δY′−β)=p`, with both factors positive by the rearrangement `δXY′=αY′+βX+2u`. AM–GM gives the weak form of (14), which is strict since p is nonsquare and the factors rational. This is the two-tie version of the corner calculation in [GRADE](../z124/GRADE.md) §2.

**Length bound.** Every initial path has at most `2⌊√r⌋` edges. It suffices to show `r≥(k+1)²` for a subpath of odd length `2k+1`, `k≥1`. Write `S₀=w_k+w_{k+1}`. On any edge, eliminating its neighbor in (12) gives

    4B_i = D₀+1+σ_i (w_i+w_{i+1}−δ/2).

This works at the two ends too by using the inward junction. By the quadratic law the two outside w's sum to `S₀+k(k+1)δ`, the two one step in to `S₀+k(k−1)δ`. Use the bounds `w_0≤B_0, w_{2k+1}≤B_{2k}` and add. For T ends this gives `D₀≥S₀−1+(k²+2k+1/2)δ`; for H ends the stronger `D₀≥3S₀−1+(3k²+2k−1/2)δ`. Also by (11) on the middle edge, `p=D₀²−(S₀−δ/2)²+4w_k w_{k+1}`, so `√p>D₀−S₀−δ/2`. Now (14) gives `r>k²+2k+1/4+(S₀/2−1)/δ`, as required. This is not a bound for the size of one H clique.

### Both ends simultaneously

In fact if a word has initial and terminal components of sizes `N_L` and `N_R`, iterating **both kinds of end exchange**, in arbitrary order at either end, gives exactly **`N_L N_R` distinct ordered word pairs**. This counts before quotienting by the four symmetries. It does not bound the number of unrelated components at the same winding.

First, different vertices of an initial component have different ordered initial powers. This is immediate for a clique and a single edge. Along an alternating path of at least two edges the smaller initial exponent switches tapes at every edge. Also, on **both** readings of every T edge, `ℓ=1` in (6). Indeed orient it from an H,T junction with parameters (8), and let `b=uv=L+u`. If the reverse reading had `ℓ′≥2`, §2's bound on h would give

    q+s−x−4u = h > 3(q−2x)−2u,
    2q+2u < 5x+s ≤ 6b−u,

impossible since `q=4b−1`. Thus at each vertex i its initial offset `E_i` is `k₀` on the incident H, or `k₀+4w_i` on the incident T. Using the formula for `4B_i` above gives

    E_i = D₀ + w_i + w_{i+e} − δ/2,

where e is the direction (`±1`) of H at that vertex. If only T is present take e opposite to T and extend the same quadratic sequence by one term: `w_{i+e}=2w_i+δ−w_{i−e}` gives exactly the T formula. Vertices with equal ordered starts would have equal parity, hence the same e, and the same `E_i,w_i`. But `w_{i+e}−w_i` is strictly monotone in i by positive second difference. This proves distinctness.

Second, every initial step preserves the terminal powers and every terminal step preserves the initial powers. The steps at one end preserve applicability of the steps at the other and commute. For H, the *test* uses only the first powers; any overlap of updates of the same B-run is additive. For T the test additionally uses the sending tape's first B-run. It cannot be the only B-run by §2. An opposite-end H therefore cannot change this test. With the same sending tape and only two B-runs there, the first T step would leave the opposite T test unchanged (it reads only that end's initial A and B). The intermediate pair is a return, so §2's positivity argument would apply to this second test and require at least two B-runs still present, a contradiction. With three or more, the two updates are disjoint. With opposite sending tapes the receiving update uses only the outer A and prepends a B and an A on that end; it cannot interfere with the sending update from the other end. This verifies commutation directly in (3),(6), including when one end step is applied *backwards*, since the inverses are of the very same types. Hence any sequence orders with initial steps first, and all choices are possible independently. Distinct initial and terminal powers as just proved distinguish their product. ∎

## 5. Both signs and a common window outside the path

Do not just try the two levels in (11). On an individual edge take `Z=4B+k₀` in (11), so `M=(p+Z)/4=ww′+B(k₀+1)`. On an alternating path of length at least two, this is the **same M** on every edge:

    Z=q+h+1≡3 mod 4,    M=(p+Z)/4=w_i w_{i+1}+B_i(k₀ᵢ+1),           (15)

where `q,h` here are the T-edge labels of any junction, not variables averaged over p. In particular **every w divides the same M**. We may also use `B_i` itself whenever `B_i|w_i w_{i+1}`. More generally one can mix arbitrary divisor factors from different edges, checking the valuation budget in M. The window is nontrivial: `q,h≥3`, `p=qh+4ux` gives `Z<p`.

If ES fails, on this entire supply, simultaneously with the usual misses on the initial and terminal windows, one must have

    Div(M) ∩ (−Div(M) ∪ −p Div(M)) = ∅  modulo Z.                    (16)

Indeed if `a,b|M` and `a+t b≡0 mod Z` with `t=1,p`, let `c=(a+t b)/Z`. At `t=1` use `M,p(M/a)c,p(M/b)c`; at `t=p` use `M,p(M/a)c,(M/b)c`. Substitution proves the assertion, including the different types since p divides neither M nor Z. This is the ordinary window criterion, **not** a new lower bound for success at an arbitrary Z. The increment is that interlocking exchanges supply the offset together with guaranteed divisors **before** asking for the other sign, even when the individual tie windows miss. There is no guarantee these divisors pay.

**Actual Type I change.** At `p=3529≡169 mod 840` take `L=12,u=4,s=12,i=3,j=1,E=71,x=4`. The H,T charts have diagonal magnitudes `(71,47),(55,63)`. In particular `Z=119`, `M=912`. At the common endpoint

    [−71,118;8,−63]

there are the three prefixes `(4,4);(225)`, `(75,1);(12,1)`, `(224);(4,4,1)`. It is an open overlap: `0` maps below `−1` and `1` to `−47/55`, strictly between `−1` and 0, so that side crosses the open g tile. An explicit common completion, found by directed search, is to append the following **run lengths**, starting A on f and B on g, merging consecutive like letters at the join:

    f: fourteen 1's, 2,1,8,1,883;       g: thirteen 1's, 3,449,1.

All three products in (1) close and wind nine. The other two arms differ by exactly H and T from `(4,4);(225)` with the indicated suffixes at their respective charts. Indeed from the H chart the path to the common endpoint already uses f B, and from the T chart it uses g A. Hence the respective B,B and A,A continuation choices in §2 are forced. Both types miss at **all four** offsets `47,71,63,55`. At the new offset the two budgets are 12 and 16, both dividing M, and `16+12p≡0 mod 119`. This gives Type I whereas Type II still misses at 119. This establishes non-vacuity, not productivity or global minimality: 11 of the 100 positive offsets `3 mod 4` below 400 pay, beginning at 7, with 119 only the seventh.

## 6. The first open cost: a two-edge path at three

Suppose `r=3`, with both H and T active at the same end. By §4 we are at a longest possible path if both edges are used. Use the orientation (8). Then

    s=L/j,     x=(L+u)/k,     j,k≥1.

The only possibilities are

* `j=k=1`: **`p=(4L−1)²+(16L−3)u`**, `L=iu`, `4|u`. The common window has `Z=8L+3u−1`, `M=4i(i+1)u²`. Here `n∈{2,3,4}`.
* `j=2,k=1`: **`p=(4L−1)(7L/2+3u−1)+2uL`**, with `n=m=3`. The initial common word in undoubled powers must have the form

      (u,i+1,1,1,1,1,w) ; (L/2+iE,1,1,1,1,(b+1)/2,21u−5),
      b odd ≥3,  L even,  u | (5b+1)/2,    2L=(21b+3)u−(5b+1).        (17)

To prove this, put `N=2n−1`, `R=2m`, so `N+R=11`, `N∈{3,5,7,9}`. In (13) use

    δ=(1/j+1/k)L−(2−1/k)u,
    α=(4+1/j−1/k)L+(2−1/k)u−1,   β=4L+2u−1.

Consequently

    1/j+1/k > (4+1/j−1/k)/N + 4/R.                                 (18)

The left side minus the right is increasing in both reciprocal variables. At `(j,k)=(1,2)` and `(3,1)` (18) fails at all four N (equality at `3,1,5`); at `2,1` it requires `N=5`, and at `1,1` it excludes `N=9`. This gives both formulas for p by (8) and (11), and `4|u` in the first case by `E≡3 mod 4`.

For `j=2`, keeping X,Y in place of N,R gives `3/2>7/(2X)+4/Y`, so `X>4`, `Y>5`. Thus all doubled digits in the two remaining lists of §4 are two, with the possible exception of the last digit of each. Indeed a digit ≥4 at position a counting from one gives a reciprocal negative fraction there of less than `1/3`; prepending a two increases the parameter `1/(1−ratio)` by exactly one. This bounds the parameter by `a+1/2`, with digit positions at most 4 and 5 respectively. Both last digits cannot be exceptional: this gives `X≤4+1/3,Y≤5+1/3` (the last ratio at most `1/4`), contradicting the same inequality.

If only the f last digit varies, write it `b+1`, b positive odd. Then `(K_f,a_f,K_g,a_g)=(4b+1,b,6,1)`. Equation (13) becomes

    20b+4 = u(80b+16−(10−2b)i).

Hence `b=1,3`. At 1, `u(12−i)=3` makes L odd. At 3, `u(64−i)=16`; `E≡3 mod 4` requires `L≡6u mod 8`, leaving `(i,u)=(60,4),(62,8),(63,16)`. The three p have factors `269,17,17`, respectively. In the other case `(K_f,a_f,K_g,a_g)=(5,1,5b+1,b)` gives `20b+4=u(84b+12−8i)`. This is (17); to recover the last g power evaluate the terminal label one g step earlier, replacing `5b+1,b` by `5,1` on the right of (13). The result `42u−10` is the doubled power. As above `b=1` gives odd L and is impossible. ∎

Both shapes occur: §7 for the first, and for (17) take `p=944233, b=3, u=8, i=32`, with tapes `(8,33,1,1,1,1,1450);(29536,1,1,1,1,2,163)` (Opus B). Here `s=128, x=264`, and offset 887 already pays Type I.

Thus at a hypothetical minimum three, continued shallow exchange cannot keep changing the shape. In the actual two-edge case the new common M is not just an unconstrained height. But even in the first family, forcing (16) to fail would be too strong a *local* assertion, as follows.

## 7. A maximal path closed under further short joins (EVIDENCE)

Use the following three positive word pairs at `p=9627601≡361 mod 840`, and include all their τ and ρ images. These are **three different symmetry orbits**, twelve words in total. Powers are undoubled.

    (16,49,1,1,133989)    ; (150480,1,1,1,1,1,2,7,18)
    (3135,1,1,1,133989)   ; (768,2,1,1,1,1,2,7,18)
    (3072,1,133989)       ; (784,1,1,1,1,1,1,1,2,7,18)

This is §6's first family with `u=16,i=48`. The first pair moves to the second by H (`E=3119,Q=3071`), to the third by T (`q=3135,h=3055`); the common offset is `Z=6191`. They all have winding three. Neither type hits at any of the five indicated offsets. The actual *global* minimum is one: `1,62` are opposite divisors at 7.

**Selection and calibration.** The example was selected by searching short tails in (13), not by sampling primes. A small reproducible slice giving the selection: take `n=2,m=4`, first family, with remaining lists in §4 undoubled `1,1` and `1,1,1,1,1,2,b`. Then (13) is `u((50−i)b−8)=14b−2`. For `1≤b≤7` there are six positive `(i,u,b)` with `4|u`, two primes, and this one alone is a square class modulo 840. Recover the terminal powers from the two neighbors of the final 1. This is not a census of all tails tried. In Opus B's comparison box `4|u, 1≤u≤40, 1≤i<200`, **245 of 363** first-family prime parameter pairs miss the five offsets (without requiring realization). At 9627601, **80 of 5000** offsets `3 mod 4` from 3 to 19999 pay, but **0 of 2000** just above each of 500000 and 1800000. These are descriptive base rates, not an independence model. Most tested offsets are large; their misses are no evidence of an unusual obstruction, nor is the hit at 31 below unexpected. The prime already occurs in `data/z53/lit/invwin_2e6_1e7.tsv`.

**Stronger closure test.** On this input do all of the following, with no geometric overlap restriction on the cuts:

1. Take a pair of run prefixes at any cut `(i,j)` of the TILT rectangle (through the penultimate runs inclusive). On any prefix of depth `i+j≥2` allow **every** integral rational scale of §3 applied to that prefix, independently at the two ends. Keep depth one literal; arbitrary scaling there discards the given input completely.
2. From two such prefixes, take one at the left and the other backwards at the right. Between them insert one positive power per tape, plus **up to two more powers in total**, maintaining alternation. Allow any resulting nonempty based pair of winding at most three. This includes literal regluings at arbitrary partial powers of two positive donors: at a like-letter join the two partial powers merge, at unlike letters they use two runs, and if a piece is empty one can reserve a terminal run from the other piece. Here we may freely **refit** those middle powers. Outputs may be reused, but the cost bound is required at each step.
3. Test both types by the full divisor test (16) at **every** positive offset `3 mod 4` among the resulting prefix labels d, at every `4ab−p>0` with a,b independently selected from the eight exterior powers, and at the five offsets above. Also allow whole-pair diagonal scalings (both gcds are one throughout).

All pair outputs stay among the same twelve, and all indicated windows miss. There are 1,529 distinct scaled prefix pairs (including the empty pair), 258 different labels d and 16 of them `3 mod 4`. The window tests do not force retention of a particular splitting. This is a closure under *specified* exchanges, not under arbitrary borrowing. In particular the single old power 18 with **free** partner 133720 gives offset 239, with `3|18`, `3343|133720` and `239|3+3343`. Even this example does not obstruct retaining just one end.

**Breaking this trap using the extra [CONTROL](CONTROL.md) §2 test** (adjacent-unit suggestion from that lane, `f6bf5b9ce`; testing the gaps as offsets here is additional). A genuinely different menu is to use the absolute *differences* of adjacent labels as offsets. Modulo p the difference between adjacent f labels is the difference of the two f continuants times the unchanged g continuant. The former is a signed sum or difference of the bottom entries at the projected switch. Here every gap on the literal twelve rectangles is a unit. Among the 44 distinct gaps the only one `3 mod 4` paying by the two-type window test is **31**, and both types work: `31=2·16−1` is the very first gap. At `M=(p+31)/4=2406908`, use `2+85961` for II or `7+p` for I, each divisible by 31 with the displayed coefficients dividing M. This uses more than coprimality. It also shows why the failure of every label d in the specified test does not justify discarding its neighbors.

**Replay and coverage.** Run

```sh
(ulimit -v 680000; timeout 60 uv run --offline --no-project python -B scripts/z126_ties.py)
```

The script uses the TILT state `(d,x,y)` plus the run parities at each cut and direct arithmetic. For clarity, write `(D,X,Y)` for the other side. With no additional switches require `d=D` and `x+X,y+Y` divisible by `2d`, using the corresponding two powers by TILT (3). For one extra switch its tape is determined by parity; a first f digit must be `(D+x)/d`, and likewise on g. With two extra switches on a single tape the intermediate label must divide `(d+D)/2` by the continuant recurrence. With one each the two possible intermediate labels multiply to `p+dD` by the adjacent determinant identity. Enumerate the smaller through the square root in both orientations. For example for f then g, label b after f must satisfy `b≡−x mod 2d`, `b≡−Y mod 2D`; the g-first label satisfies the analogous `y,X` tests. These are necessary by the first update and the last reversed update. Check closure again after inserting the two digits, and verify every output by matrix multiplication. This is the algebra of TILT §§1,3 also used at even depths, retaining both parities. The script orders the two depths, which is enough by reversal. Only switch totals `4,8,12` are eligible. No untested height cutoff on the extra digits.

**F3 replay.** For `n=4545` the [MIN](MIN.md) lane supplied the two inputs below (see §4 at `f4a824c28`); the same script checks both word equations, positivity and coprimality to n of **every** rectangle label, and absence of any formal one-turn output by the full tuple criterion (`k=4M−n|a+b`, `ab|M`, hence `k≤M+1`).

    (1,3,7,1,1,10,1241) ; its reverse
    (1,2,11,2,3,9,1147) ; (1301,1,4,10,1,27,1)

The formal criterion here is EISEN §6 (7), purely algebraic: write the two middle powers as `dm,dh` with `(m,h)=1`; the exterior powers in order are `hb,ha` and `ma,mb`, giving `n=4mhab−(a+b)/d`. Conversely every `M=mhab, k=4M−n>0, k|a+b` gives such a pair with `d=(a+b)/k` (take `h=1`). Merely requiring `a,b|M` separately can give false positives at a composite because common factors cannot always be cancelled from `k|a+b`. Even primitive all-unit three cannot alone force a shorter odd formal return. Both composite inputs **fail** the extra adjacent-unit test immediately: the first g gaps `2481,2601` have gcds `3,9` with n. This is not a no-ES example or a test of the prime graph. The prime assumptions above concern realization, no-wrap, the factor exclusions leading to (17), and the distinction between the payment types, not an unproved assertion that a large prime has enough shallow ties.

## 8. Remaining gap

The full shortest-path no-rectangle test and §3 singleton constraints attack uniqueness, not the existence of a second orbit at every p. In particular we cannot exclude an asymmetric primitive minimum with no active early ties. Even when there is interaction at three, the sharp path bound and (13) do not imply a smaller return. The §7 trap already has the largest possible number of *successive different* shallow exchange types at that cost.

A sharper next test at `r=3` is to seek a **new mixed cut in the full tight diagram**, rather than a two-switch join or a fresh pair at arbitrary cost. At a nonsymmetric primitive minimizer with singleton start and end classes, and no passing test (5) at either end, can one force a same-sheet crossing in §1 between two symmetry images, with both unmatched parts nonempty and different, **or** force a Type I exit? At a unique orbit, every such crossing is excluded by §1, even deep beyond the two half-turns. In the single bracket case (10), the common tail narrows that test to consecutive rationals enclosing √p. With a new orbit, a further argument is still needed to get a paid partner; (16) on the first orbit alone will not do. No contradiction to joint failure of the two ES types is obtained here.

## 9. Round two — synchronizing the four images

The issue in §8 involves **two cuts on the same pair** P: at the first one meet a symmetry image of the second. Use letter indices, one per tape. Call a cut physical when the two open tiles overlap. The following holds in the actual undeleted graph.

* For **either traversal-reversing image** ρ and star the two physical cuts must be coordinatewise ordered, at **any** cost.
* At the global odd minimum every **same-sheet τ meeting at two physical cuts** reduces to a τ-fixed physical cut: either it is one, or it is the two incomparable corners of a rectangle with τ-fixed meet and join. In the latter case the two words across the rectangle are identical, letter for letter. The meeting has different prefixes and different suffixes iff the fixed meet does. Thus for τ the whole two-cut test of §8 reduces to a **single projected-row test at a physical cut** below.
* For ρ at a same-sheet meeting on any odd P, write the ordered factorization `P=I L V` in word pairs, with L between the two physical cuts. Then `L≠ρL`. If P is a **global odd minimum**, `I≠ρV` suffices for a new orbit. Thus under uniqueness up to symmetry at that minimum **every** such meeting comes from a literal common exterior, not merely two equal chart labels. For star a negative symmetric projected hit at a physical cut of an asymmetric global odd minimum already supplies another orbit. Here asymmetric means `*P≠P`.

Here are the tests and proof. Use `R=diag(1,−1)`, and write

    M=[a,b;c,d],       N=JM=g⁻¹Hf,       det N=−p.

At **every physical cut**, `|b|,|c|<p` (in fact every entry has magnitude at most p). To see this take a transverse side crossing of the two quadrangles, which exists by [LOAN](../z122/LOAN.md) §5: without a transverse crossing a side entering an interior would be a diagonal, impossible by cusp colors, and coincident quadrangles have determinant square class 1 or 2. Rotate either or both charts by `z↦−1/z` so the sides are vertical at `σ,τ₀=±1`. In these rotated entries put

    A₀=a−τ₀c,   C₀=c,   D₀=d+σc,   B₀=b+σ A₀−τ₀d.

After translations the imaginary axes cross, so `p=|A₀D₀|+|B₀C₀|` with nonzero entries and opposite product signs. Thus `|a|≤|A₀|+|C₀|≤p`, similarly `|d|≤p`, and `|c|<p`. In `b=B₀−σ A₀+τ₀D₀−στ₀ C₀`, the middle and outer pairs have products `−στ₀A₀D₀` and `−στ₀B₀C₀` of opposite signs. Thus the four terms are not all of one sign and `|b|≤|A₀|+|B₀|+|C₀|+|D₀|−2≤p`. Undo the signed permutations: every original entry has magnitude at most p, strictly less for the even off-diagonals since p is odd.

Consequently a **single** modular coincidence, not two independent projected tests, gives a full fixed chart:

    f₂₁ g₂₂−f₂₂ g₂₁ ≡ 0 mod p    ⇔    b=−c    ⇔   τ fixes M,
    f₂₁ g₂₂+f₂₂ g₂₁ ≡ 0 mod p    ⇔    b= c    ⇔   star fixes M.       (19)

Indeed `N≡[g₂₂,−g₂₁]ᵀ[f₂₁,f₂₂]` modulo p, and `b±c` are even of magnitude less than `2p`. This is not a promotion of projected meetings at arbitrary asynchronously chosen nonphysical cuts. At a τ-fixed cut the prefix of P and its tape exchange arrive with identical lifted angle since `τ M=[a,−c;−b,d]` preserves CURL's angle at every step including interpolations. Hence they are on the same sheet. At a star-fixed cut require also `a<0`: star sends M to its transpose, and this is a negative Fricke midpoint, so §1 applies. In particular the asymmetric pair cannot be the only orbit there. Equivalently, the lifted angle at this cut on a global odd minimum must be `πr`: the two doubled halves both cost r.

**Inverted rectangles.** Suppose two physical cuts on P are incomparable, say `(i,j),(k,l)` with `i<k,j>l`. The whole rectangle between them is physical (LOAN §2). Here is a direct check avoiding interval monotonicity. In common starting lifts, take any f slit in the intervening f word X and any g slit in the intervening g word Y. The starting and terminal cells and the two given cuts give points in all four strict sign combinations for these two geodesics, by separation in each tile tree. Thus they cross transversely. Around their crossing all four adjacent tile pairs overlap, giving the full rectangle as we vary the two steps. Now let M,N denote the charts at `(i,l)`; at the two given corners the normalized charts are `Y⁻¹N, NX`.

For τ the equality says `Y⁻¹N=p(NX)⁻¹`, whence `N²/p=YX⁻¹` is integral. By Cayley–Hamilton and `det N=−p`, `p|tr N`, since N cannot vanish modulo p. Thus `b=−c` by (19) and `Y=X`. This uses **both corners physical** to obtain the entry bound at the meet, but not minimality or same-sheet agreement. Both meet and join are τ fixed. In the prefixes at the meeting one compares `(f,gX)` to `(g,fX)`; in the suffixes one compares `(Xh,t)` to `(Xt,h)` where `(h,t)` is the pair from the join to O. This proves the equivalence claimed.

One cannot drop physicality from the cost-independent inverted assertion. At `p=13` take undoubled run lists `(1,1,1,3,2,7,2);(5,6,1,3,1,1,2)` (Opus C). This return of winding three has formal charts `[−7,−10;−82,−119]` and `[−7,82;10,−119]` at letter cuts `(1,11)` and `(14,10)`. These are τ images but both violate the physical entry bound, and X and Y have lengths 13 and 1. This is not a minimum: 1 and 2 pay II at offset 3.

For **strictly ordered** distinct cuts the lifted angles on P are strictly increasing by CURL §1. Its shear cross-product calculation is algebraic on all determinant-p charts, including nonphysical ones. The interpolation over each formal grid square using commuting left and right shears gives zero boundary increment, so the lift is well defined throughout the formal rectangle. At a same-sheet τ meeting of minimizers these angles would agree by §1 and τ invariance. This proves the entire τ assertion.

For star the matching in original charts says `(JYJ)⁻¹M=XᵀMᵀ`. Thus `M M⁻ᵀ=JYJ Xᵀ` has integer trace `2−(b−c)²/p`, so `b=c` at the meet. Then `JYJ Xᵀ=1`, impossible since transposing gives the positive nonempty word `X rev(Y)`. This direction does not require minimality. The remaining, ρ, case needs a different argument.

## 10. Round two — the terminal inequalities excluding an inverted ρ meeting

Retain the inverted rectangle of §9. In normalized charts ρ acts by `N↦−RNR` (SPLICE §1). Thus

    Y⁻¹N=−R N X R,        N (X R)=−(Y R)⁻¹ N.                        (20)

This intertwines two orientation-reversing maps. Strip matching outer letters on X and independently on Y until the remaining words are empty, single letters, or start and end differently. Indeed `X=C X′ rev(C)` gives `X R=C (X′ R) C⁻¹`; doing likewise with prefix D on Y replaces N by `D⁻¹ N C`, precisely the new lower corner. Every remaining pair of slits still crosses.

A word starting and ending differently can be rotated (on its own tape) by `z↦−1/z` to start A and end B. For such a word `X R`, up to overall sign, has matrix

    T=[a,b;c,d],      0<a<min(b,c),    d>max(b,c),    bc−ad=1.         (21)

For instance this follows by growing the even continuants of the doubled runs: up to sign `d` is the full continuant, `b,c` omit one end each, and a omits both, with empty continuant one. In particular the trace is nonzero. Empty and single-letter words instead have trace zero after adjoining R. By (20) these two kinds cannot mix.

If both traces vanish, the reflection axes must correspond. With a single letter its axis is the exit slit of that letter (endpoints `0,1` or `∞,−1`); with the empty word it is the omitted edge `0,∞`. A slit cannot match an omitted edge by cusp colors, and two matching slits contradict transversality. If both words stripped to empty, the central chart matches the omitted edges. It must be diagonal in original charts by reduction modulo 2, hence `diag(p,1)` or `diag(1,p)` by the determinant and lift. Each original nonempty stripped palindrome had even length, so this cell has both a preceding and a following step on each tape in the full rectangle. At O the incoming f slit and outgoing g slit lie in opposite real half-planes and cannot cross. The normalized incident letters are forced A at O by the common-slit rule (SPLICE §1, EISEN §§8,10), a property of the cell even on an internal visit. Likewise at E the letters are forced B after simultaneous rotation. This excludes the empty case too.

It remains to consider both nonzero traces. Rotate as in (21) independently, retaining N for the new normalized map from f to g (still of negative determinant). Write `S=[A,B;C,D]` for the analogue of T on Y, with capital letters now entries. Then

    N T=−S⁻¹ N=[D,−B;−C,A] N.                                     (22)

The other projective sign after rotation would give `tr T=tr S⁻¹=−tr S<0`, contradicting (21). In the real projective line the forward arcs of the **first and last** slits of X are

    I=(0,1),     I′=(a/c,(b−a)/(d−c)) ⊂ I.

Indeed the last arc is `T((−1,∞))`, since the last letter is B and `B⁻¹` takes its exit arc to `(-∞,1)` (here B denotes the letter). Also `d−c−b+a=((c−a)(b−a)−1)/a≥0`, with possible equality at the right endpoint. Use `J₀=(0,1), J′=(A/C,(B−A)/(D−C))` on Y. Write `α,β` for the fixed points of T. Then `α∈I′`, `β<−1` by (21) and `T(I)⊂I′`; likewise `α′∈J′, β′<−1` for S. Since T contracts at α and S at α′, (22) gives

    N(α)=β′,    N(β)=α′.

In particular `N(0)` is finite in `(β′,α′)`: the orientation-reversing real projective map decreases from α′ to β′ on `(β,α)`. By crossing the first f slit with **both** the first and last g slits, one of `N(0),N(1)` lies in `J′` and the other outside the closed `J₀`. Here and below transverse crossings mean strict separation of endpoints. Write `t=N(0)`.

* Suppose `t∈J′`. Write the bottom row of N as `(w,z)`, `z≠0`. The lower right equality in (22) gives `Ct=−bw/z+A−d`. Since `t>A/C`, the pole `q=−z/w` satisfies `0<q<b/d<1`. Since N stays finite on `[β,α]`, the pole is outside this interval, hence `α<q`. Therefore `N(1)>α′` (it is on the other side of the pole and before β in circular order), and in fact `N(1)>1`. Normalize

      N=[s,−qt;1,−q],     Cs=cq−a+A,      Cqt=b+(A−d)q.               (23)

  Now `s−qt>1−q` gives `(c+d+C−A)q>a+b+C−A`. Substituting the larger `b/d` requires `1>(d−b)(C−A)` by `bc−ad=1`, impossible for positive integers.
* Suppose `N(1)∈J′`. Then `t<0` and `N(1)>α′` by circular order, with the pole `q∈(α,1)`. Since `N⁻¹(0)∈(β,0)`, the crossing of the last f slit with the first g slit forces `N⁻¹(1)∈I′`. The preimage of 1 lies on the circular arc from q to β, since N is below `β′` from α to q and below `α′` from β to α. As `I′⊂(0,1)`, this gives `q<N⁻¹(1)<(b−a)/(d−c)`. But (23) and `t<0` require `d>A` and `q>b/(d−A)`. These strict bounds would imply `1>A(b−a)`, again impossible.

This proves the ordering assertion for ρ. Finally take the ordered case `P=I L V` on an odd return at a same-sheet meeting. Splicing with the reversed path gives `I ρ(L) ρ(I)` of odd cost. Thus `L≠ρL`, since a reversal-invariant odd return is impossible by §1. Also the suffixes `LV` and `ρ(L)ρ(I)` cannot agree (compare the first L-length piece on each tape). The prefixes are I and `ρV`; when P is a global odd minimum, §1 now proves the stated sufficient condition. ∎

## 11. Round two — scope of the reduction

The tests in (19) work at a **specified physical cut**, including cuts inside powers. At a global odd minimum unique up to symmetry with `*P≠P`, the first row coincidence can occur only where the two prefixes or the two suffixes agree literally, and the second cannot occur with negative leading entry. For the other same-sheet meetings §9 removes all ordering ambiguity, but does not force any nontrivial ordered meeting. The remaining issue is to obtain a projected hit **in the overlap grid with the indicated sign and mismatches**, a nontrivial ordered meeting, or a Type I payment. Neither the cut prices nor the rational bracket of §3 have supplied that step. Even a new orbit alone would not finish the descent.

A difference not supplied by (15) can still lead to a window paying both types. The opposing mixed difference 74 on [DIAMOND](DIAMOND.md) §5 (input at `0524054c3`, observation of [its Opus B reviewer](../../data/z126/xreview/REVIEW_DIAMOND_OPUSB.md) at `23733a201`) is **not** from (15). Both orientations have both first B powers one, precluding even H by (3). But taking `37=3964−3927` and the least positive offset `e≡3 mod 4` making `37|(62253361+e)/4` gives `e=27`; here `M=37·17·109·227`, `p≡1 mod 27`, so `37+17` pays both signs of (16). For calibration, offsets 3, 11, 19 and 23 already pay **both** types, and 18 of the 50 positive offsets `3 mod 4` below 200 pay at least one (direct `windows` in `scripts/z126_ties.py`, also Opus D). The global odd winding minimum is one, as in DIAMOND §5. This is a separate numerical hit, not evidence for a forcing rule. No conclusion on ordinary ES is obtained.
