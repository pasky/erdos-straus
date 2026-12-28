# OFFAXIS — changing the parabolic center without changing the trace

## §0

Result: At a prime `p≡1 (4)`, on the exact `c=1` square-root channel of [CAP_TO_ZERO](../z84/CAP_TO_ZERO.md) §1, **all** splittings at fixed `J/p=N` together have at most two reduced exchange orbits, with an explicit switch between them. There is at most one unordered Type I payment there, and even an **unbased** directed one-turn circuit of the same trace is impossible. The switch can take a minimum root `5545` to `1` at a hard prime; even two orbits need not pay.

Label: PROVED rel. [MINWIND](../z115/MINWIND.md) §§6–7 for the direct channel, the Elsholtz–Tao prime parametrization, freeness of the level-two shear group and quadratic reciprocity. The signed winding identification in §2 additionally uses [EISEN](../z114/EISEN.md) §§5–6 and [WINDSEMI](../z116/WINDSEMI.md) §§5–6 (Ω and its product law); §§3–4 do not depend on that identification. The examples in §§4–5 are hand-checkable arithmetic by direct substitution and trial division, with no committed replay script. No priority claim.

Scope: All positive packets (1) at a prescribed prime; no restriction to a selected path, a short conjugating word, private gaps or a prescribed real field. A result about the **signed period group**, not a claim that the words are directed, lie in the common-slit cut graph, or can be borrowed from an odd minimum. No general supply of a successful switch, ES or eventual ES.

Review: cross-model Opus [A](../../data/z124/xreview/REVIEW_OFFAXIS_OPUS.md) at `1b6ac3b3e` and [B](../../data/z124/xreview/REVIEW_OFFAXIS_OPUSB.md) at `759b40e9e`, both ACCEPT-WITH-FIXES on `e054a6963`. A F1–7 and B F1–7 addressed here (scope, attribution, proof details and controls). A checked §§1–4,6, the examples and Ω arithmetic, relying on the signed-period identification; B independently checked §§1–4 including that identification, and replayed §5, not §6. Both compared the direct conventions, enumerated reduced packets, replayed the mark algorithm and checked injectivity on finite ranges (see §2 of each report for ranges). Not a fresh review of the upstream proofs, geometric path realization, external priority or these edits.

Triage: BARRIER-SCOPED (same-trace transfers); positive transfer example §5

STATUS delta: none

|Screen|Where used|
|---|---|
|F1 odd squares|The inverse trace requires a negative unit character at K by §1. The signed loop has odd winding. No claim about scaled solutions.|
|F2 numerator eight|The two width-two shears give 4, not an extra two in the ET multiplier. The §5 example uses odd multiplier 11. At 241 no inverse trace even has a second orbit (EVIDENCE: exhaustive reduced-packet enumeration in review A §§2,4, F7); the theorem gives no numerator-eight solution. 131 is outside the prime class.|
|F3 composite zeros|The two-eigenline step uses a field. At `2465=5·17·29`, `N=18723=3·79²`, (1) with `h=79` has **three** reduced orbits: `(x,r)=(1,301),(2,109),(9,23)` with `y=79r−x` (review A §2, by substitution). No conclusion at 4545.|
|F4 restricted|All Type I and full Type II are allowed, not just `II₁`, ★ or `I_q`. At 3361 the two known private-switch examples have distinct traces `79·22²` and `55·119²`; §4 applies to both. No `C=1` unbased incidence is required.|

**Screen.** One prime throughout, no average. The input can be an unpaid rational triple with *provably unpayable* old root orbit. We do not request an integral solution as a donor. The new comparison is across all choices on one trace, not just the two involutions for fixed parameters. [SWITCH](../z121/SWITCH.md) §§1–4 and [SEAM](../z123/SEAM.md) §4 use two signed axes of a Type I solution. WINDSEMI §§16–17 analyzes two parabolic traces at a fixed coprime label pair; its §13 bounds Type II payments at one inverse **label**, not exchanges at fixed trace. Here it is **one** hyperbolic trace and two different choices of a parabolic factor on the other tape, changing the coprime pair. The kernel, adjugate and centralizer argument in §3 transfers MINWIND §6's two-eigenline rigidity to this inverse channel. The additional steps are the many-run signed word (6), the Fourier bound on its marks and the Type I trace injectivity in §4. The divisor cost that remains is made explicit in §6; no inference from the quadratic layer to a particular class. In contrast with [EXIT](../z123/EXIT.md) §§5,9, neither a factor of a supplied centered level nor any exterior exponent has to be retained.

## 1. Two channels

Write `A=[1,0;2,1]`, `B=[1,−2;0,1]`, using the original (not normalized) second tape. Let `Γ=〈A,B〉`, with lifts having diagonal entries 1 mod 4; in projective calculations this sign can always be restored. Let `p≡1 mod 4` be prime. A trace means the parameter `N` in the SL₂ trace `2−4N`. Write `N=K s²` uniquely with K squarefree. The inverse channel consists of positive integers

    h | s,    n=s/h,    4Kxy=ph+r²,    x+y=s r,    (r,h)=1.                    (1)

If r were even then `4|h` by (1), contradicting coprimality. Thus `r²≡1 mod 4` and `ph≡−1 mod 4`, so `h≡3 mod 4` and `N≥9K` (`K>1` below). This is a square-root packet, not necessarily integral:

    4/p = 1/(K n r x) + 1/(K n r y) + r²/(p K x y).                         (2)

The conic parameter `J=z(X+Y)²/(XY)` for the three displayed denominators `X,Y,z` is `pN`. For comparison with CAP_TO_ZERO §1 and [GEOM_LATTICE](../z84/GEOM_LATTICE.md) Prop. 11, start with `4kab=ph+r², a+b=htr`, exact root prime to `p k a b`. A common prime of r and h would divide `kab`. Write `k=K j²`; use `x=ja, y=jb, n=jt`. This neither changes (2) nor its two exchanges. The converse exactness on (1) follows below. In particular every ordinary Type I solution occurs with `r=1`, by the ET identity `4kab=ph+1, h|a+b`. Its trace is `k(a+b)²`; no bound on either private gap is imposed.

Use the exchanges

    x ↔ y,      r ↦ 4K s x−r       (keep x and reset y=s r−x).                  (3)

They preserve (1): the product of the r-roots is `4Kx²+ph`, positivity of the other y follows from (1), and the new r is `−r mod h`. A reduced point has `x≤y` and `r≤2Ksx`. Every orbit has exactly one such point: decrease either coordinate x or r until impossible. After a strict increase from a reduced point the other exchange strictly increases as well (its root sum has strictly increased); induct on alternating exchanges, ignoring an initial fixed move. Thus the reduced root really is the least r. This is the stopping argument of CAP_TO_ZERO, not a way of changing orbits.

At reduction `1/√N≤2√K x/r≤√N`, whence

    ph=4Ksxr−4Kx²−r² ≥ 2Ksxr (1−1/N),    p>K n x r.                        (4)

In particular `p∤K n x r`, and also `p∤y` by (1). From (1) a common prime of r and `Kxy` divides `ph`, hence is impossible. Put `F=4K n r x−p=(4Kx²+r²)/h`. Then `F≡3 mod 4`, `(F,2Kx)=1` and `−K` is a unit square modulo F. Thus `(K/F)=−1` in Jacobi notation, and `(K/p)=−1` by the even quadratic character of conductor dividing `4K` and `F≡−p mod 4K`. Now `p|h` would make `−K` a square mod p by (1), impossible. So `p∤N`, `K>1`. For any point of the orbit the coprimalities continue to hold: on a root change `r r′=4Kx²+ph` is a p-unit if x is, and (1) then gives the other claims. This proves exactness.

The **direct** channel at N means an unbased directed circuit of winding one, as in MINWIND §6, including circuits missing O altogether. Its reduced packet has

    K=CD,    p=4Cxy−D r²,    x+y=sD r

with the notation of MINWIND §7 after squarefree normalization. Payment is `r|s` there, not the test `r=1` in (1). Do not identify these r's.

## 2. Turning a root into an off-axis period

Use the same cyclic f word at every splitting:

    X=A^s B^(Ks).

Choose `τ≡−Kx/r mod h`, and form

    M = [(r+4τ y)/h, −2(Kx+τr)/h;  2y,−r],
    Z = B^(−Kn),     Y= Z B^(−τ/h) A^(−nh²) B^(τ/h).                        (5)

Then M is integral by (1), of determinant p, identity mod two, and `M X=Y M` by multiplication. The two diagonal entries of M have the same class mod four, so an overall sign suffices. The last three factors of Y combine into `W A^(−n) W⁻¹` where W has second column `±(2τ,h)ᵀ`. Indeed `(τ,h)=1` from (1), and one can complete this column to a matrix in Γ projectively by Bézout and choice of parity. This explains the *off-axis* condition: the center of the conjugate parabolic is `2τ/h`, not the original 0. No fractional shear is being declared an allowed letter.

This gives a signed period at p: write `M=V⁻¹ diag(p,1) U` with U,V in Γ projectively, by taking the bottom row of U on the row line of M mod p (the shears generate mod p, and the adjugate formula then makes V integral). Thus the two projections after change of frames are conjugates of X,Y. Its winding is one. For clarity, use the function Ω of WINDSEMI §§5–6 with product correction `−sgn(c₁c₂c₁₂)` on lower-left entries. Its homogenization `Ω∞(G)=lim Ω(G^j)/j` is conjugacy-invariant by bounded defect; on the actual two projections `4ν` is the difference of these homogenizations by EISEN (5). For X, Ω is 1, the trace is below −2 and the lower-left positive, so `Ω(X^j)=2j−1` by alternating lower-left signs. For Y the conjugated A power has Ω equal to −1 (the two product corrections cancel since its lower-left is negative and the conjugators have opposite lower-left signs); Z adds zero. Thus `Ω(Y^j)=−2j+1` by the same sign computation. This is a **signed** period on the level group. Realizing a cut as an open cell, staying off common slits or keeping only forward edges would require more.

Remove any initial B power and terminal A power of W: the latter commutes with the central A and the former conjugates the entire Y by a B power, applied also on the left of M. This just changes τ by a multiple of h. The remaining W is nonempty since `h>1`, starts A and ends B. Consequently

    Y = B^(−Kn) W A^(−n) W⁻¹                                               (6)

is cyclically reduced, in **runs**, and genuinely signed. The A and B exponent sums are `−n,−Kn`. At `r=1` these are the two exterior totals implicit in the SWITCH §4 parabolic formula, after squarefree redistribution.

**Conversely**, if `M X=Y M` at determinant p with M identity mod two, and Y is displayed as (6), the magnitude of the lower-right entry of W is h by comparing traces. Its second column therefore gives τ, up to simultaneous sign. Write `−r` for the bottom-right of M, choosing the sign of M to make `r>0`; put `2y=M₂₁`, `x=sr−y`. Conjugate the second tape by `B^(τ/h)` to obtain `Z A^(−nh²)`. Comparing the first column and lower-right entries of the matrix equation gives

    B^(τ/h) M = [r/h, −2Kx/h; 2y,−r].

Thus (1) follows from the determinant, except provisionally for coprimality; `xy>0` and `x+y>0` give both positive. A prime of `(r,h)` would divide y by the first entry of (5) since τ is a unit at h, hence would divide p by the bottom row. So coprimality is automatic when `p∤h`, in particular at any second factorization of a supplied (1).

## 3. All alternatives at a trace

**Theorem.** If (1) occurs at N, then:

1. No direct-channel circuit exists at N, **even** if it is permitted to avoid both portals. Every inverse packet has the same h.
2. There are at most two reduced inverse packets. Starting with any one, the following algorithm recovers all, with no divisor or height search on r. Form (5)–(6). On the cyclic run list put the initial mark at a B-run. Test that this run is `−Kn`, the antipodal run is `−n` on A, and the two intervening strings are inverses. Besides the original mark **at most one** passes. Rotate to each passing mark by writing `Y=L Y₁`, `Y_new=Y₁ L`, and use `M_new=L⁻¹ M`. Apply the converse above and reduce by (3). Duplicate orbits, if any, can just be discarded.

**Proof.** The line `ker M mod p` is an eigenline of X. For the two choices `x,y` and `y,x` these lines have slopes `2y/r` and `2x/r` by the bottom row and §1. These exhaust the choices: X is nonscalar mod p since `p∤2s`, and the discriminant of its characteristic polynomial is `16N(N−1)` with `K(x−y)²=(N−1)r²−ph`. If `x≡y mod p` then `p|(N−1)r²`, hence `p|N−1` and the discriminant vanishes, giving just one eigenline. Otherwise the two orientations realize both eigenlines. Thus any other packet can be oriented to use the **same** kernel as the starting one. For equal kernels `M₂ M₁⁻¹` is integral by the adjugate formula, hence in Γ projectively by its parity. The second words are therefore conjugate.

For a direct circuit MINWIND §§6–7 supply a chart with exactly this X and cyclically negative second word `B^(−sC) A^(−sD)` in the squarefree convention of §1. Match its kernel by orienting the inverse packet. Conjugacy to (6) would give `sD=n` and `sC=Kn=CDn` by the two exponent sums. Already the first forces `hD=1` since `s=nh`, impossible; together they would also give `D²=1` against `D≡3 mod 4`. For two inverse packets conjugacy fixes n by the A exponent sum, hence fixes h. This step compares *every* splitting, not only private switches sharing labels.

For the count let `2m` be the number of cyclic runs of (6); m is odd since W starts A and ends B. Number the B-runs modulo m with exponents `b_i`. A successful mark at position j forces `b_j=−Kn` and `b_{j+i}=−b_{j−i}` for every nonzero i. With `ζ=exp(2πi/m)` put `T=Σ b_i ζ^i`. Then

    Re(ζ^(−j) T)=−Kn.

A line meets that nonzero circle in at most two points. This proves the claimed bound **before** checking any A-runs. It also proves Y is not a proper power: otherwise rotation by its shorter cyclic period would give at least three marks, as the repetition count divides the odd m. Here the cyclic runs are well defined since both letters occur, and a rotational symmetry respects run boundaries.

Finally, for the same kernel and identically marked word, `M₂ M₁⁻¹` centralizes Y. A primitive nontrivial word in the sense of not being a proper power generates its centralizer in the free group (act on its translation axis). Thus `M₂=±M₁ X^j`. Right multiplication by X sends the bottom row `[2y,−r]` to `[−2x,4Ksx−r]`: after sign this is (3) and an exchange of x and y. Hence these changes do not affect the reduced orbit. Conversely any conjugate cyclically reduced word starting at the marked B-run is a cyclic rotation, and the algorithm uses the corresponding conjugator. The converse of §2 proves that every passing mark really gives a packet. ∎

## 4. At most one payment

**Theorem.** At a prime `p≡1 (4)`, the following map from unordered ES triples to N is injective, with disjoint Type I and Type II images:

* Type I `(X,Y,Z)`, Z the unique p-multiple: `N=Z(X+Y)²/(pXY)=K(x+y)²` in (2) at `r=1`.
* Type II `(X,pY,pZ)`, X the unique p-unit: `N=Y+Z`.

These are **different rational functions** of the triple. What they share is that `2−4N` is the SL₂ trace of the intertwined word `A^s B^(Ks)` with `N=K s²` and K squarefree. The two types exhaust the possibilities: clearing denominators forces at least one p-multiple, and three would give `4≤3`.

For Type I use §1 at `r=1`, sorting `x≤y`. Then `4Kx(s−x)=ph+1`, and h has already been pinned by §3 part 1. Thus x,y and (2) are unique. MINWIND §7 part 1 gives the Type II correspondence to canonical squarefree direct packets and uniqueness there. This same correspondence and §3 part 1 give disjointness. For the examples at 3361 use `(K,n,h,x,y)=(79,2,11,9,13),(55,1,119,18,101)` with `r=1`. The signs and axes there are those of SWITCH §3 and SEAM §4. This proof includes nonprivate solutions too. It does not say that the whole group has just one conjugacy class per trace, or that different traces cannot have the same real field.

## 5. A genuine change of orbit

Take `p=16101961≡1 mod 840` (prime by trial division through 4012), `K=11, n=6, h=42771, s=256626`. Start with

    r=5545,     y=11,     x=1422991159,     M₂=[15,−735688;22,−5545].

This is reduced up to sorting by (4)'s preceding test. In particular **no exchange on this orbit pays**. Put `P=A B`, `R=P A^(−6) P⁻¹`, `Z=B^(−66)`; direct multiplication gives

    W₂=R⁻¹ Z P=[19249,−28910;28478,−42771],
    M₂ X M₂⁻¹=Z R⁻¹ Z R Z⁻¹ R.

Changing the mark to the next displayed Z gives `Z R Z⁻¹ R Z R⁻¹`, with `W=R Z⁻¹ P`. In fact, setting `L=Z R Z⁻¹ R`, the cyclic list before rotation is `(Z R⁻¹) L`, after it `L (Z R⁻¹)`. Thus one may left multiply by L instead of the inverse prefix, as these differ on M by a right X power. Reduce:

    L M₂ X⁻¹ = [206175,−52;313618,−1].

Now `r=1, y=156809, x=99817`, giving the Type I denominators `6587922,10349394,2772342953767770163`. These short matrix identities and (1) can be checked directly; no paid word enters the mark test. This is an example of a switch, not new prime coverage.

Both orbits can fail. At `p=733, K=2, n=1, h=219`, take `(x,r)=(1,97),(4,23)` and `y=219r−x`. Both satisfy (1), both are reduced and neither has root one. Thus by §§3–4 **every** inverse and direct opportunity at `N=95922` misses. This prime is soluble elsewhere (`733=4·184−3`, `3|1+2`, `2|184`). The example concerns one trace, not a lower bound across traces.

## 6. What simultaneous failure requires

At a prescribed prime failing ES, on **every** supplied (1), after both reductions of §3 each resulting `r>1`. The two roots, when distinct, cannot be dismissed as two starts of the same conic recurrence. There is also a test off that trace using the actual factors on each side. For either order x,y, put `F=4K n r x−p`, and for any positive integer m let `Div(m)` be the set of residues of its positive divisors modulo F. The following disjointness is **necessary** for ES failure, not asserted sufficient: a nonempty intersection pays, while an empty one does not rule out payments elsewhere.

    Div(K x²)  ∩  r² {1,p⁻¹} Div(K n² r²)  = ∅       (mod F).                  (7)

Indeed `F|4Kx²+r²` gives `p x/(n r)≡−r² mod F`. With `σ|K x², ρ|K n² r²` the ratio `xρ/(n r σ)` has every prime exponent between the negative and positive valuations of `K n r x`: use one copy of K in each direction and the indicated squared allowances. If `σ≡r²ρ`, multiply this ratio by p; if `σ≡r²ρ/p`, use it unchanged. Either way a ratio of divisors of `B=pK n r x` is `−1 mod F`. Reducing the ratio to `a/b` gives `ab|B, F|a+b`, so `F/B=1/(Ba⁻¹(a+b)/F)+1/(Bb⁻¹(a+b)/F)` pays the remainder of (2) after the first term. All modular divisions are by units by §1.

The single inventory per side is the classical B2 test, not an independent forcing input. The point of the orbit theorem is that an initial minimum, even one rigorously larger than 1, can miss a **second** mark with a completely different pair of inventories. A sufficient non-averaged test would force, on at least one unpaid exact-root trace, that a second mark has `|M₂₂|=1` after the elementary reduction, or that one of its new inventories meets the shifted divisor class. Neither condition follows from the sign, the existence of an arbitrary signed period, or a count of the words at one trace. I have no general mechanism forcing it. In particular the independent power of the sign in (7) matters: a single unrestricted residue in the subgroup generated by these factors is not the prescribed divisor.
