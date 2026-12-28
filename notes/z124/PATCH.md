# PATCH — two-run rigidity, and the turn outside the midpoint orbit

## §0

Result: At each prime `p≡1 (8)` only `O_ε(p^(2/5+ε) L^(14/5+ε))` reduced Fricke centers admit at least one two-run symmetric change with intervening continuant `≤L`, even allowing all unreduced splits, either sign and free dyadic mates (SEAM §2). At 7681 the unique shortest half at `(155,52,67)` attains the global **symmetric** minimum and its double resists arbitrary signed two-run changes, SEAM, redistributed ORBIT and private I. A retained turn still pays asymmetric II, and both the diagonal swap and the dyadic mate have shortest approaches paying II by literal ORBIT folds. §5 gives a square-root two-box test for exterior turns of signed index −1.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [THREE](../z122/THREE.md) §8, [HALF](../z123/HALF.md) §§1–5, [SEAM](../z123/SEAM.md) §§1–2 and [ORBIT](../z123/ORBIT.md) §§1–4, ordinary ideal factorization and divisor estimates. Density and cost conclusions relative additionally to class numbers (Dirichlet and Siegel) and [FREEFORM](../z123/FREEFORM.md) §§6–12 including its §0 inputs and Duke. §4 numerical controls: exact EVIDENCE, [script](../../scripts/z124_patch.py), using the existing [VERIFY](../z123/VERIFY.md) §4 graph engine for shortest-pair counts and `ii_control` for the symmetric misses. The misses also in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12. No external priority claim.

Scope: Uniform bounds on which **specified** minima can interact; not a bound on the chance that the best minimum interacts. Since `m≥2w` for each intervening run length w (the continuant increases when extended at either end), the cap `m≤p^(1/28−δ)` excludes bridges over long runs from the scope of the density statement. No restriction on changing three or more runs, or on ways to leave symmetry generally. The finite obstruction does not rule out choosing another center. No ES or eventual ES claim.

Review: cross-model [Opus](../../data/z124/xreview/REVIEW_PATCH_OPUS.md) `ccdfaf552` and [Opus B](../../data/z124/xreview/REVIEW_PATCH_OPUSB.md) `dab78dbee`, both ACCEPT-WITH-FIXES at `6cd2458b2`; R1–R7 and F1–F6 addressed here. Both checked the §§1–3 proof and replayed the script; Opus also checked raw rows through `z<3p` at index one, Opus B independently checked §4 arithmetic including the 505 folds and all signed changes and audited §5 against direct enumeration. Both independently checked the three `II₁` misses. Shortest-pair counts and the private-I test retain single-engine coverage. The mate calibration is from Opus B F1/F3 with author replay; neither review covers the resulting edits, the upstream geometry, FREEFORM's proof or F2's multiplier claims.

Triage: BARRIER-SCOPED / METHOD-CX

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The negative cell requires `−p` square modulo an odd diagonal `3 (4)` coprime to p. This fails for squares with that coprimality. Also the final odd word needs the negative character.|
|F2 numerator eight|The two width-two shears give 4. By EISEN (7) the multiplier is the product of the coprime parts of the middle lengths: 74 at the 7681 retained turn `(37,2)`, but 5 at 193 `(1,5)`. There is no forced even multiplier at 241; 131 outside the prime class.|
|F3 composite zeros|The genuine-cell realization uses prime level; the small-index division in §5 uses `q<p` and coprimality with p. No inference of based positivity from an unbased turn at 4545.|
|F4 restricted|All three controls miss `II₁` but have general II. The test in §5 concerns the anchor of [MINWIND](../z115/MINWIND.md) §5, not all of II. It does not impose ★ or a `C=1` unbased incidence.|

**Screen.** One prime throughout, no average over p, no inference from genus or character to divisor class. §5 spells out the missing one-sided input on actual factors; no bounded menu or access argument supplies it.

## 1. Statement

For the directed graph take a prime `p≡1 (4)`; for dyadic mate closure and the density corollary take `p≡1 (8)`. Use `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D₀=diag(p,1)` and normalized positive tapes. A symmetric return has words `F,rev F`, i.e. `D₀ F` symmetric, and winding equal to the number of B-runs in F. A reduced center has relative chart `M=[a,z;z,c]` of determinant p, with `a,c≡1 (4)`, z even, `|z|<min(|a|,|c|)`. The reduction by level-two integral congruence, geometric realization and midpoint identification are HALF §1. Write `L_M` for the minimum of the doubled price through that center. Denote the minimum over negative centers by `r_sym` and the minimum over **all** odd based returns by r; `r≤r_sym≤L_M` for negative M. At negative M, `L_M` also bounds below the cost of *any* directed return through that cell by the two halves argument in ORBIT §3.

Allow the following generous change of a symmetric word:

* Pick any two runs `X R^i W S^j Z`, with R,S each A or B. Change i,j by arbitrary nonzero integers, even to zero or negative powers; all that is required for our upper bound is that `D₀ F′` still be symmetric. Changing just one run is impossible (§2).
* The index m is the absolute determinant of the two columns `W e_S, e_R`, with `e_A=(0,1)ᵀ`, `e_B=(1,0)ᵀ`. Thus adjacent powers have index 1. More generally m is the absolute continuant of the doubled powers of W, with recursion `K_i=2w_i K_{i−1}−K_{i−2}`, `K_0=1,K_{−1}=0`: multiply from the right, using that the next shear changes the other coordinate, with alternating signs. In particular it is nonzero and with one intervening power w is `2w`.

**Theorem.** For `L≥1`, at most

    O_ε(p^(2/5+ε) L^(14/5+ε))                                       (1)

reduced centers M admit such a change of index `≤L` on **some** symmetric return with midpoint M. The arithmetic bound (1) before mate closure holds at any prime (the displayed center parity already forces `p≡1 (4)`). We can include both ends, count even a change returning to the same reduced center, and include all raw mixed rows of HALF §§2–5 / ORBIT §4 at `m=1` even without a word realizing the row. We can also mark every center admitting [EXIT](../z123/EXIT.md) §5's Type I test and every negative center with `L_M=1`. Finally at `p≡1 (8)` we can take the closure of the marked set under signs of z, interchange of diagonals, and dyadic mates, all for the same bound. Here SEAM §2 (5) keeps the mate of a negative center negative in the required lift.

In particular, at each growing prime `p≡1 (8)`, for any fixed `0<δ<1/28`, a proportion `1−o(1)` of the negative centers have the following property. Even allowing any approaches to any of their mates for free, no first change with `m≤p^(1/28−δ)` exists. There is neither a symmetric unit endpoint nor that Type I exit anywhere in this orbit. **Simultaneously**, for any fixed ε>0 all of these centers and their mates except a proportion `o(1)` have `3≤L_M≤p^ε`. This follows from (1), the `h(−4p)=p^(1/2+o(1))` negative centers of FREEFORM §12 and that section's pointwise density result. The constants are ineffective. The free mate operation is only for the obstruction: SEAM is not being asserted applicable at an arbitrary point. This does not exclude other asymmetric exits on cheap paths to those cells.

## 2. Passing from nonconsecutive runs to one row

Split F just after `R^i`, writing `P=X R^i`, `Q=W S^j Z`. Then `M₀=Q^(−ᵀ) D₀ P` is an algebraic symmetric split since `Qᵀ M₀ Q=D₀ F`. Its reduction gives M, whether or not this particular split overlaps. For the altered exponents,

    M₀′ = (W S^(−Δj) W⁻¹)ᵀ M₀ R^Δi.

Put `u=W e_S, v=e_R`, and take coordinates in the basis `T=[u,v]` of index m. These are primitive columns, each a coordinate vector mod 2. The two shears fix u and v respectively, adding `±2m Δj` times u to v and `±2m Δi` times v to u. Hence, assuming symmetry and denoting the entries in the new basis by

    Tᵀ M₀ T=[a,z;z,c],         Tᵀ M₀′ T=[a′,z;z,c′],

we have

    ac=a′c′=N+z²,     N=m²p,       a′−a=±2m Δi z,    c′−c=±2m Δj z.  (2)

Here the top-right entry is fixed directly; symmetry fixes the other. A single shear alone cannot preserve symmetry since a and c are nonzero. The diagonals are odd. When `R=S`, `u≡v (2)` so m is even and z is **odd**; the count in §3 does not require z even. If z vanishes we just count the possible diagonal forms of determinant N. Otherwise sort the two first diagonal magnitudes, taking `0<|a|≤|a′|`. Factor

    |a|=x r₀,   |a′|=x s,   |c|=y s,   |c′|=y r₀,    (r₀,s)=1,
    D=x y,    η=sgn(a a′).

**Divisibility.** `gcd(x,y,2m z) | m`. For a prime ℓ in this gcd, ℓ is odd. If `t=ord_ℓ m=0` then `ℓ|z`, so `ℓ²|ac−z²=m²p`, impossible. If `t>0` and `ℓ^(t+1)|a,c`, then for `ℓ=p` we get the impossible valuation `ord_ℓ z²=2t+1`. Otherwise complete u to a unimodular basis `u,w`, write `v=d u±m w`, `ℓ∤d`, and use the cross entry `b=uᵀ M₀ w`, a unit at ℓ by the determinant. Now `c=d²a±2dm b+m² wᵀ M₀ w` has valuation exactly t, again impossible. This proves the claim. As `2mz` divides both `x(s−ηr₀)` and `y(s−ηr₀)`, it follows that `2z|s−ηr₀`. Negate the off-diagonal by a basis reflection if needed. With `z>0` the resulting row has the form

    s=2k z+ηr₀,     N=D r₀(2k z+ηr₀)−z²,      k≥1.                   (3)

Same sign and opposite sign are both retained. For adjacent changes at m=1, (2) also covers the abstract congruent factorizations of `p+z²` with the signed diagonals congruent modulo `2z`. In particular the opposite-sign case is HALF (5), and the counting argument allows the noncoprime splittings of HALF §4 by refactoring. No incidence is inferred merely from equality of abstract quadratic classes.

## 3. Counting *all* heights of the two splits

Abbreviate `r₀` by R in this section. We count the two positive definite forms, up to integral congruence and signs of the cross entries,

    [xR,z;z,ys],                  [xs,z;z,yR].

With R fixed reflect `z→z′=2kD R−z` and recompute `s′=2kz′+ηR`. This does not change either class: subtract `2ky` times the first vector from the second in the first form, `2kx` times the second from the first in the second form, then reflect the cross terms; the determinant fixes the remaining diagonal. In particular `s′>0`. When `z>kD R` this decreases the absolute cross entry. At `z′<0` necessarily `η=+1`, and we can swap `R,s′` and use `|z′|`; if positive simply re-sort the two factors, which for `η=−1` also just exchanges the two forms. Stop at zero (diagonal forms) or at

    0<z≤kD R,       R≤s.                                             (4)

In particular no bound on the heights of the original cuts was used. At (4), `DkRz≤2N`. For `η=+1` this follows immediately. For `η=−1` we have `k² D>1` by (3), and `1/k≤z/R≤kD`. The convex function `R/(kz)+z/(kD R)` is at most `1+1/(k²D)` there as a function of `z/R`. Divide (3) by `DkRz` to conclude. Also `z²≤2N`.

Every one of these four data determines `N^o(1)` possibilities for the remaining parameters:

* **z:** factor `N+z²=D R s`;
* **D,R:** `z|N−ηD R²`, nonzero by (3)–(4);
* **k,R:** `s|4k²N+R²` by (3);
* **D,k:** `B²−D(k²D+η)R²=−N`, `B=kD R−z`. The positive radicand lies strictly between neighboring squares (compare `(kD)²` and `(kD±1)²`). In the maximal order of the real quadratic field, the ideal of `B+R√(D(k²D+η))` divides `(N)`, with at most `τ(N)²` possible ideals by prime ideal factorization. Positive generators in the indicated polynomial range differ by units, with only `O(log(2N))` choices per ideal: the generators lie between 1 and `N^O(1)` by (4), and a ratio >1 with norm 1 has integral trace ≥3.

In each case splitting D as xy costs a divisor bound. The minimum of `z, D R, k R, D k` is `O(N^(2/5))` since the product of the last three times `z²` is `(DkRz)²`. Enumerating the smallest datum therefore costs `N^(2/5+o(1))`, using a divisor bound also for a small product. Diagonal forms cost `N^o(1)`.

For each class counted, the original determinant-p lattice is an overlattice of index m, with at most `σ₁(m)` possibilities by Hermite normal form (take subgroups of `(1/m)ℤ²` containing `ℤ²`, or dualize). Each such lattice yields only boundedly many reduced centers. Indeed between two oriented bases giving Gram matrix I mod 2, the change is identity or swap mod 2; level-two reduction in the open quadrangle is unique, and the swap is covered by `[0,−1;1,0]`. Allow orientation and overall sign as well. This is the form argument of FREEFORM §12. Summing `σ₁(m)(m²p)^(2/5+o(1))` over `m≤L` proves (1).

**Extra marks.** Every symmetric winding-one word admits an adjacent deletion to the identity: `F=A^u B^v A^w`, set the B power to zero and the last A power to `−u`. For EXIT §5 take `a=min(U,K)−|z|`, where U,K are the negative diagonal magnitudes. Then `a²≤p` and the test requires `p+a²=bV`, `a²|b+1`, with `b≡2 (4)`. We drop EXIT (9)'s further condition `V≡3 (4)` for this upper bound. Thus `a² V≤(b+1)V≤3p`. Fixing a gives only a divisor bound of centers since `p+a²=min(U,K)(U+K−2|z|)`. Fixing V gives `a²|p+V` and again a divisor bound. Hence `O_ε(p^(1/3+ε))` extra marks suffice. Finally on sorted magnitudes `(U,|z|,K)` the mate is `((U+K)/2−|z|,(K−U)/2,(U+K)/2+|z|)`; this is involutive, so closing the marks costs only a bounded factor. This proves the theorem.

## 4. Local obstructions at one prescribed minimizing center

Use normalized lists of powers starting A. All three examples have `r_sym=3`, since the exhibited doubles cost three and `II₁` fails. Each has `r=1` by the displayed asymmetric II pairs.

* **193.** At `(U,z,K)=(11,4,19)` the half `(25,3,1,3),(2,4,10)` transfers to `(25,3,1,2),(2,4,11)` at `(19,4,11)`. Both retain the earlier **formal** cut `(25,1),(2)` with matrix `[−7,10;50,−99]`; literal tilt 5 gives `(25,1,10),(2,5,5)`. All four ideal vertices map into `(−1,0)`: the cut itself does not overlap. It is the *output* which is a physical return by ORBIT §1. Here a transfer preserves a winning formal test; it does not produce one from nothing.
* **3361.** The SEAM §4 source `(872,1,1,1),(1,7,5)` at `(103,48,55)` has **no raw nontrivial row even at an arbitrary unreduced split**. The cut `(872),(1,7,1)` gives `[−59,52;−34,−27]` and the equal-cost transformation to `(873,1,1,1),(1,7,1,3)` at `(31,24,127)`. The latter admits an abstract row (`127−31=4·24`); we do not presume this B,B ending transfers as if it were mixed. The separate private I mark on a different shortest approach is SEAM §4. For `r=1` use `(1,290,29),(841,10,29)` from §5 below.
* **7681.** At `(155,52,67)` the unique shortest half-word pair is `(488,2,1),(4,4,3,1,1)`. It gives `F=(488,2,2,1,3,4,4)`. There is no raw row or EXIT §5 mark anywhere in the sorted mate pair `(67,52,155),(59,44,163)`. On **F itself**, even allowing arbitrarily large index, no change of one or two arbitrary signed powers keeps `D₀ F` symmetric. There is no SEAM §1 contact on any pair of formal prefix lengths of `F,rev F`. The only successful squared-gcd ORBIT folds are the `505` algebraic splits with lengths summing to 504, all with ratio one and only scale one; they reconstruct F. No turn on either tape passes SWITCH §2 private I. This is stronger than absence of a particular donor. It is not absence of all moves: the turn of exterior length **4** on the reverse tape still pays II by `(4,37,26),(481,2,74)` (§5).

**7681 calibration (Opus B F1/F3).** Only the raw index-one row and EXIT §5 misses above concern the whole mate pair. The arbitrary-index, SEAM, ORBIT and private-I exclusions are for the unique shortest pair at `(155,52,67)`, not the other cells. All of the following also have `L_M=3`:

* The **diagonal swap** `(67,52,155)` has two shortest approaches: `(31,42),(62,6,1,1,1)` and `(484,3,1,1),(4,8,2,1)`. The first has a cut `(31,9),(62)` with matrix `[−7,2;62,−1115]`, open since the images of `±1` straddle zero. Literal tilt 31 pays `(31,9,1922),(62,279,1)`.
* The **dyadic mate** has ten shortest approaches at `(59,44,163)` and ten at `(163,44,59)`. For instance `(17,39,2,5),(113,183,1)` at the former has the formal cut `(17),(113,6)` with matrix `[−3,−226;−2,−2711]`. Literal tilt `1/113` divides the g first run by 113 and multiplies its second by 113 in the f completion, paying `(17,678,1),(113,6,1921)`.

These are different choices of minimum, not a path operation reaching them from the specified word at O.

**Finite verification.** Run

```
ulimit -v 950000; timeout 60 uv run --offline --no-project python -B scripts/z124_patch.py
```

The script uses the exact graph, switch distances and tight predecessors of VERIFY §4 at the four specified 7681 cells, with the same note's `ii_control` for the `II₁` checks. The author replay includes the new swap and mate examples and the 3361 II pair by direct matrix multiplication. For the row obstruction at index 1 enumerate even `z≤√(2p)` after (4), factoring `p+z²` in both orders of the two forms, and include the diagonal case. The first diagonal magnitudes can be strictly sorted: an opposite-sign tie would have `R=s=kz`, impossible by parity. Reduction is repeated centered division of the cross entry modulo twice the smaller diagonal, allowing swap and sign. For the 21 pairs of changed positions on F, the equation `p F′₁₂−F′₂₁=0` in the increments is `Axy+Bx+Cy=0` with `ABC≠0` checked; enumerate both signs of divisors in `(Ax+C)(Ay+B)=BC`. For folds check every formal prefix pair, including empty, by the tests of ORBIT §1; at ratio one coprime exponent gcds force t=1. SEAM uses `|a+d|=|b−c|`. Tape exchange on the double exchanges the prefixes and reverses the order of the absolute centered turn labels. The private test uses the positive `4uv≡1` pairs and every admissible opposite divisor as in [SWITCH](../z121/SWITCH.md) §§1–2; it does not test all Type I solutions.

## 5. Joint failure on the surviving labels

For `H=(p−1)/4`, exterior labels `u|H` have signed coordinates `(u,−n)` with `n=H/u`, index `(−4un−1)/p=−1`. This is the label left on the reverse tape at 7681. An **exterior retention** here means a winding-one pair with the very same initial power u on one tape; the partner may be new. It need not use the old midpoint or even the same second letter length.

**Two-box rule.** Such retention is possible iff for some integer `1≤i≤√H/u`, putting `q=4ui−1`, the residue `−(n+i)` mod q occurs among the divisors of **either** `ui` or `u(n+i)`. Thus existence over all these labels is equivalent to

    for some 1≤m≤√H,   −W mod (4m−1) occurs in Div(gm) ∪ Div(gW),      (5)
    W=H+m,  g=gcd(m,H),

where Div denotes actual positive divisors. This is a compressed anchor test, not a new covering theorem.

*Proof.* Write the first tape `(u,t,w)` and the other middle length l. By EISEN (7) the conditions are `l|ut` and `4ut−1 | pl+u`. Indeed the latter fixes positive w; the remaining length `tw/l` is integral by multiplying the equation for w by t and using `(4ut−1,l)=1`. With `h=ut/l`, multiply the congruence by t and cancel l: it becomes

    n+t+h=(4ut−1)j,     h|ut,       j≥1.                              (6)

Multiplication by `4u` gives the equivalent classical congruence `p≡−4uh (mod 4ut−1)`, with `h|ut` and `u|H`. Since `n=4utj−j−t−h≥utj` (each subtracted term is at most `utj`), one of t,j is at most `√H/u`. At `i=t` this gives the first box. At `i=j`, rewrite (6) as `n+j+h=(4uj−1)t`; hence `h|u(n+j)`, giving the second box. Conversely at a second-box hit define t by this last equation. Now `q<p` and `4u(n+j)=p+q`, so `(q,u(n+j))=1`. Thus `h|ut` and (6) holds. The first box is direct. Finally write `m=ui`; for each `u|g` multiply the target by u, a unit modulo `4m−1`. Taking the union over u gives (5) since products of divisors of two integers run through all divisors of their product. ∎

Examples `(p,u,n,t,h,j)` are `(193,2,24,2,4,2)`, `(3361,1,840,290,29,1)` and `(7681,4,480,37,74,1)`. In the last case the actual divisor `74|4·481` at `q=15` recovers the length 37, not a short fold of the old half. At the second it is `29|841` at `q=3`.

**Pointwise gap.** If there is no such exit, at *every* `m≤√H` the residues `Div(m)∪Div(W)` and `−W/Div(g)` are disjoint mod `4m−1`. This includes the actual factors on both sides of the additive shift; it is not a statement on their characters. A sufficient non-averaged input, not known here, is a row where the two residue-set sizes sum to more than `φ(4m−1)`; even a direct overlap without size saturation suffices. Saturation requires `τ(m)+τ(W)+τ(g)>φ(4m−1)`, so by divisor and totient bounds it is only possible at `m=p^o(1)`. At 193, for example, the small first box gives a hit without any need to saturate. The true obstruction is that the shared factor g can be tiny and the other factors occur in different boxes. Neither subpower access nor the existence of the isolated sector proves any such overlap, or guarantees that a chosen minimum has one of the eligible exterior labels. The next test is to exploit *both* divisor boxes at a variable m rather than demand the same short second run or the same midpoint. The unrestricted minimum at an arbitrary prime remains open.
