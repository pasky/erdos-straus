# HALF — moving the half-cut, and an exact one-step descent

## §0

Result: At **any adjacent pair of runs** in a symmetric odd return one can change the center with the same winding by every positive factor transfer (3), also outside the reduced strip. An adjacent zero deletion lowers the cost by exactly one; §5 gives a whole-triple divisibility test without sign or height restrictions on the quotient and shows that iteration preserves shortestness through the changing cells. Such a deletion through a sign-changing factorization exposes an unbased turn of the special `C=1` kind in MINWIND. Conversely **every** such turn links two genuine Fricke cells of opposite signs whose minimum costs differ by exactly one, with explicit paths in both directions.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5–6,8,10, [MINWIND](../z115/MINWIND.md) §§5–7, [SWITCH](../z121/SWITCH.md) §1 and [THREE](../z122/THREE.md) §8. The in-strip change in §2 was also found independently by ORBIT (same wave).

Scope: At a prime 1 mod 4, in the undeleted directed graph. A decrease to **even** winding need not help, and an unbased turn need not go through O. The results are conditional in application on the indicated arithmetic data; no claim of ES, Type II or eventual ES.

Review: none

Triage: NULL (candidate-level descent)

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The starting odd return needs the negative character (EISEN (5)). No inference for scaled solutions.|
|F2 numerator eight|Two width-two shears, no additional even multiplier. In particular a symmetric winding one has ET multiplier 1. No transfer at 241; 131 outside scope.|
|F3 composite zeros|The center realization uses transitivity and index p at prime level, and the strip transfer uses prime-level private slits. No assertion that a turn at 4545 can be based.|
|F4 restricted|The input need not have ★. The possible winding-one endpoint **within the symmetric class** is only `II₁`, which fails e.g. at 3361. §4 gives a real descent at that prime but does not land at winding one.|

## 1. Paths and cuts

Use `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D=diag(p,1)`, `E=[0,1;1,0]`. For positive normalized prefix words `X,Y` the **original** relative matrix is `M=(E Y E)⁻¹ D X`. The original second letters are `B⁻¹,A⁻¹` respectively. Use the integral lifts (diagonals 1 mod 4). Star reverses a path with Fricke, hence reverses and interchanges its normalized words. A symmetric return has words `F,rev F`. For such a return split

    F=X rev Y,                  M=(E Y E)⁻¹ D X.                    (1)

This split need not be a feasible cut. Nevertheless `M` is symmetric: `rev Y=(E Y E)ᵀ`, so `D F=(E Y E) M (E Y E)ᵀ`. Conversely if M is symmetric, `DF` is symmetric so `F,rev F` obey the two-tape equation. If the words are positive and nonempty they give a physical O-return by EISEN §§6,8,10 (take generic geodesic itineraries in both trees). Its winding is the number of B-runs in F. The sign of M is positive at even winding and negative at odd winding: the determinant is p, and both diagonals of F have sign `(-1)^{#B-runs}` by the even continuants.

Write `L(M)` for the minimum of `ν(J J*)` over directed paths `J:O→M`, at a **reduced** definite symmetric cell M. This includes `L(O)=0`. Such paths exist by strong connectivity. Every value has the parity given by the sign just described. This is not the unrestricted odd minimum, or even the minimum over negative cells. The cost difference for two choices of J is twice the integral period of their difference (use that star preserves winding on closed paths). Thus minimizing this cost agrees with a shortest path using the period cochain with these fixed endpoints.

A symmetric determinant-p matrix `[a,z;z,b]` in the indicated lifts reduces by congruence with `A^i` or `B^i` until `|z|<min(|a|,|b|)`. Reduce z modulo twice the smaller absolute diagonal whenever needed; this strictly decreases `|z|`, and there is no half tie since z is even. Each move changes just the tile charts, not the underlying Fricke center. Indeed in current f coordinates its half-turn is `S M`, `S=[0,−1;1,0]`; changing M to `Rᵀ M R` conjugates this by `R⁻¹`. A reduced matrix is an actual fixed cell: realize `M=V⁻¹ D U` in level-two charts as in THREE §8 (choose the bottom row line of U mod p; then `V=D U M⁻¹` is integral), and `−z/a+i√p/|a|` and its M-image are interior points of the two quadrangles by the strict inequalities. For (1) the underlying half-turn in the starting f frame is `X S M X⁻¹=F S D`. Thus reducing that M gives exactly the midpoint cell of the symmetric path, not a possibly unrelated center with the same discriminant. This last assertion also follows by joining a generic point of O upstairs to its half-turn image, as in THREE §8. It applies at either sign.

## 2. Positive transfer beyond the strip

Start with any odd symmetric return. Pick **any** two consecutive runs `B^b A^h` in F (reverse F by tape exchange for the other order). In (1) put the split between those runs, so `X=X₀ B^b`, `Y=Y₀ A^h`. Write

    M=[−U,z;z,−K],      UK=p+z²,     U,K>0,
    N=(E Y₀ E)⁻¹ D X₀=[a,t;z,c],       M=B^h N B^b.

Then

    z>0,   (z,p)=1,      a=2zh−U>0,    c=2zb−K>0.                  (2)

Indeed put `x=−X₁₂/X₁₁>1`, `y=Y₂₂/Y₂₁∈(0,1)`. By alternating even continued fractions, `x≤2b`, `y≥1/(2h)` (equality allowed, including a pure Y). The top row of `D X=(E Y E) M` gives `x=(K−zy)/(z−Uy)`. Thus z is positive. If the denominator were negative, `K<zy<z` and `U>z`. But the ratio then increases with y up to `(z−K)/(U−z)<1` by `UK>z²`, impossible. Hence `x>K/z` and `y<z/U`, giving (2). For coprimality, the bottom-left entry of X is nonzero mod p since a B on that projected tile must be private and does not change it (SWITCH §1); the bottom-right of Y is likewise nonzero mod p since the final A is private. If `p|z`, one of U,K is divisible by p. In the first case M has first column zero mod p, contradicting the X condition by `D X=(E Y E) M`. In the second apply the exchanged equation with `p E M⁻¹ E=[−U,−z;−z,−K]` to Y. This uses the private projected slits on the original words, not the feasibility of the split.

For **every** positive factorization

    U′ K′=p+z²,     K′≡K mod 2z,
    b′=b+(K′−K)/(2z),           h′=h+(U′−U)/(2z)                     (3)

one gets a symmetric odd return of the same winding by substituting `B^b′ A^h′`. Indeed `U′≡U mod 2z` by coprimality, and both new powers are positive by (2). The new M has diagonals `−U′,−K′`, lower-left z, and thus also upper-right z by determinant. Apply §1. If `min(U′,K′)<z` this gives a path through a cell with strictly smaller absolute off-diagonal **than z**. In particular, starting at an actual mixed midpoint the tie-breaking parameter strictly drops in that case. The first reduction enters the neighboring A or B run, but further shifts are allowed. There is no assertion of a drop relative to the old *reduced* height if one started away from the midpoint. The inverse transfer at that word split restores the old powers.

For instance at a genuine midpoint where both ending letters of J are A, one can move the algebraic split either to the start or to the end of the A-run straddling that midpoint before performing (3); both adjacent B's exist unless the A-run is exterior. For the other order exchange tapes. These changes do not assert that a displaced cut is a cell or that it can finance an individual reversed edge.

## 3. Deleting a run

Allow the two new powers to be nonnegative and at least one zero. The exact test for `h′=0` is

    b′=(t−z)/(2a) ∈ ℤ_{≥0};                                        (4)

for `b′=0` it is `h′=(t−z)/(2c) ∈ ℤ_{≥0}`. This follows by requiring the upper-right of `B^h′ N B^b′` to equal z. The resulting symmetric return is positive (allow the identity) and has winding one less: a deleted B disappears, or deleting its A neighbor merges two B runs. In the latter case the neighbor on the far side must exist, since otherwise the new nonempty positive F would end in B, impossible by §1. Deleting both runs also loses one B. No word cancellation with negative powers is used.

In particular the new matrix is `[a′,z;z,c′]` positive definite. The old and new diagonals obey `U≡−a′, K≡−c′ mod 2z`. Factor them as

    a′=x r,   U=x s,   K=y r,   c′=y s,       (r,s)=1,
    r+s=2z k,       p=xy r s−z².                                   (5)

Use `x=gcd(a′,U)` and the equal products, then coprimality with `2z`. The two differences of the B and A exponents, old minus new, are `y k,x k` respectively. In (5) all entries are positive and `r,s,x,y` odd, `xy≡3 mod 4`. Therefore (4) in fact exposes a **directed unbased one-turn** packet. In MINWIND §6 notation this is

    g=k,    C=1,   D₀=xy,    x_packet=z/2,
    p=4k D₀ r (z/2)−D₀ r²−4(z/2)².                                 (6)

The `C=1` here refers to a free cyclic packet, **not** to the ★ line. Conversely (5) supplied with the two relevant symmetric splits on the same exterior words and the shifts `yk,xk` gives an adjacent deletion when a new power vanishes. We next give a geometric converse requiring no exterior words at all.

## 4. Every packet (6) links two actual centers

Given **any** (6) with positive parameters, even z, and `s=2zk−r` (automatically positive), choose a splitting `xy=D₀` so `xr,ys≡1 mod 4`. This is always possible: `r,s` have opposite classes modulo four, so use `1,D₀` in the appropriate order. Coprimality of r,s is unnecessary in this direction. Set

    M₊=[xr,z;z,ys],    M₋=[−xs,z;z,−yr],   i=xk,  j=yk.

Then `M₋=B^i M₊ B^j`, `M₊=A^j M₋ A^i`. If both are reduced these are the two directed paths

    M₊→M₋ : (B^j,A^i),        M₋→M₊ : (A^i,B^j)                     (7)

in normalized words, by generic geodesics joining the open cells. Their concatenation has one cyclic B-run on each tape, hence winding one.

**Unreduced endpoints.** The conclusion still holds between the *reductions* of the displayed forms: the arms may change, but are exchanged by star and their concatenation is the same unbased turn up to choice of origin. To see it, work in the f frame for M₊ (realize the charts as in §1 without requiring their interiors to overlap). The two half-turns are `S M₊` and `B^j S M₋ B^(−j)`. They represent the same downstairs Fricke involution. Indeed, in a frame `M=V⁻¹ D U`, the half-turn `U S M U⁻¹` is `U Vᵀ S D`, where `U Vᵀ` belongs to the level group by the diagonal conjugation condition, equivalently by symmetry of `D U Vᵀ=V M Vᵀ`. Use the frames `U B^j,V B^(−i)` at the second point. The product of the second half-turn with the first is projectively `B^j A^i`, by (7)'s matrix identities. In the original g frame the product is `B^(−i) A^(−j)`. It is hyperbolic since `ij=k²D₀≥3`.

The axis of this product contains both centers. Its two tree itineraries are the periodic repetitions of the indicated cyclic words, precisely as in MINWIND §6: each is a double-infinite reduced itinerary invariant under translation, hence the translation axis in the corresponding tree. No common slit can be crossed. Neither center lies on a private slit (the half-turn exchanges the two slit systems and preserves each geodesic through its center); the reduced cells are those in §1. Take the segment joining the centers in the positive direction of the product, resolving any simultaneous crossings generically. Follow it by its star, using the image under the second half-turn with traversal reversed. These two segments cover one period and give the claimed directed circuit. This construction needs no simultaneous occurrence of the unreduced frames as open tile pairs.

**Distance law.** Write `M̄₊,M̄₋` for the reductions. Then

    |L(M̄₊)−L(M̄₋)|=1.                                               (8)

Indeed append one arm to a shortest J for its source. Its symmetric completion gains exactly one by the turn just constructed; apply the same proof at the other end and use opposite parities. Thus there is a step down by one in this two-vertex graph, without specifying which way. An incident turn need not lower the cost at a prescribed vertex. In particular, it is not enough to have a packet at a selected negative center.

**Example by multiplication.** At `p=3361` take `F=(865,27,2,7,1,9,1)` (powers from A); at the indicated `27,2` use `X₀=A^865`, `Y₀=(1,9,1,7)`. The matrices of §§2–3 are `M=[−67,18;18,−55]`, `N=[5,68;18,917]`. Equation (4) gives `b′=5,h′=0`, hence `F′=(865,12,1,9,1)` with winding two, not one. Here `(x,y,r,s,k)=(1,11,5,67,2)`; the positive matrix `[5,18;18,737]` is unreduced. The example uses neither a supplied degree-one return nor a projected edge as a donor. It illustrates the possible *even* descent only.

**Scope.** By MINWIND §§6–7, the canonical squarefree version of a packet (6) still has `C=1`. Therefore rebasing at fixed trace by that test alone, if successful, gives `II₁`: the squarefree `C` is the kernel of the Type II multiplier, and a square multiplier is absorbed by multiplying both outer letters and the ET denominator-of-the-sum parameter by its square root. In particular no such self-basing on this family can pay 3361. To reach full II one could try to meet a differently split packet *along* (7), not merely reduce its quadratic form or iterate the same cyclic word.

## 5. Divisibility alone splices a whole unbased turn out of a shortest path

Here is a strengthening of §3. It works at **both signs**, and needs neither a nonnegative quotient nor a prior turn to be supplied. A successful deletion can be iterated at any *new* position on the shorter word. In this section let `n≥1` be the original winding of any symmetric positive pair (1). Set `σ=(−1)^(n+1)` and use the hatted matrices

    M̂=σ M=[−U,z;z,−K],     N̂=σ N=[a,t;z,c]

at a split `B^b A^h` as in §2. Statement (2) still holds: multiplying both matrices by σ does not change the ratio argument, the positivity on the words, or private-slit tests. In particular both a and c are coprime to `2z`, by oddness and determinant p.

**Whole-triple test.** On this pair of runs, each of the following is a sufficient operation for an actual cost drop `n→n−1`:

* `a | p+z²`: set `h′=0`, `b′=(t−z)/(2a)`;
* `c | p+z²`: set `b′=0`, `h′=(t−z)/(2c)`.

No bound on the new powers is imposed. Merge with the adjacent like letter. Apart from the identity at `n=1`, a **strictly positive** word of the stated cost results. In each case the test is also necessary if the operation is to restore the matrix equation with the specified zero and with integral powers. In particular once one case succeeds at an odd `n>1`, a success anywhere on the new word gives an odd descent by two. Starting at the minimum through a specified cell, the output at *each step* realizes the minimum through its own center, even if the original split had to be taken far from the midpoint.

**Integrality.** Since `ac=p+zt`, each test is exactly the corresponding divisibility of `t−z` by `2a` or `2c` (t and z even). Equation (4) and its companion follow as before. Let `M̂′=B^h′ N̂ B^b′`; one diagonal is a or c, and both are positive by symmetry and determinant. Hence `D F′` on the merged first word is definite of sign σ, opposite to the old sign. Here and below (1)'s matrix argument, including the identity for the half-turn, is valid for signed algebraic splits even when the words only become positive after merging.

**Why negative quotients cause no problem.** When deleting h the next B must exist. Otherwise `Y₀=I`, so `p|a,t` while `p∤z`, impossible. Thus we replace a triple `B^b A^h B^l` by `B^(b′+l)`. When deleting b we replace `A^l B^b A^h` by `A^(l+h′)`. In either case a negative combined exponent is impossible. Indeed for any nonzero signed runs in an alternating word from A to A with m B-runs the bottom-left entry has sign

    (−1)^m · product of the signs of all exponents;

the bottom-right omits just the last exponent sign and the top-left omits just the first (for `m=0` both diagonal signs are positive). This is the ordinary continuant dominance with all digit magnitudes at least two; the upper-right, for `m>0`, omits both exterior signs. An interior negative gives both diagonal signs `−σ` with `m=n−1`, impossible. A negative exterior gives opposite diagonal signs; in the pure-power case symmetry of `D F′` requires identity. If the combined exponent vanishes internally, merging again gives a positive word of winding `n−2`, also the wrong sign. If it vanishes at an exterior, the positive remainder, unless empty, starts or ends B, impossible by the based geometry. This proves positivity and the exact reduction.

**Geometric deletion, not just cost accounting.** In the hatted matrices the argument (5) gives `b−b′=j, h−h′=i`, with `i,j>0`, independently of the sign σ. The two half-turns in the common frame are exactly those of §4, since changing the sign of a lift does not change a half-turn. They act on the two actual fixed cells, whose signs are those of the unhatted matrices. For clarity write `X′=X₀ B^b′`, `Y′=Y₀ A^h′`. In the starting frame

    F F′⁻¹ = X′ (B^j A^i) X′⁻¹.                                    (9)

The half-turn about the **new** center is `F′ S D`; the one about the old center is `F S D`. Thus their product in old-times-new order is (9), projectively. Take a retiming `P′=J′ J′*` of the shorter word through its actual midpoint as in §1 (use O itself for the identity). Insert there the path V along the axis from the new to the old center and V* back, as in §4. The resulting directed return `J′ V V* J′*` represents `(F F′⁻¹) F′=F`, so it is an actual retiming: both tape words are positive and fixed by the element, and no common slit is crossed. This proof uses neither a signed edge as a free edge nor an unattainable split as a loan. By (8) the new minimum is `n−1` if the old minimum was n. In particular successive tests starting at such a minimum expose a **chain of unbased contacts with strictly decreasing true costs**. No implication about existence of a first test is used.

**Two distinct contacts in sequence.** The following small example is a check of the mechanics, **not independent supply**: I found the center chain by examining (5) in both directions, including at a paid endpoint. At `p=521` take `F=(1,9,5,6,1,36,134)`, `G=rev F`. For `(6,1)` the hatted M has `(U,z,K)=(19,12,35)`, `N̂=[5,2;12,109]`. Deleting h gives `b′=−1`, so §3's nonnegative test at this split would not suffice. The next 36 absorbs the debt and `F′=(1,9,5,35,134)`. Its positive center is the reduction of `[5,12;12,133]`, namely `[5,2;2,105]`. In `rev F′` use `(35,5)`; `M̂=[−5,2;2,−105]`, `N̂=[15,2;2,35]`. Both powers become zero, giving `(134,9,1)`. The terminal center in this orientation is `[−15,−2;−2,−35]`, i.e. `[−15,2;2,−35]` on swapping the tapes back. The two cyclic trace parameters `ij` are 7 and 175. All identities follow by multiplying the displayed short words.

The initial return is genuinely shortest at its cell. At the reduced midpoint of a winding-one word with positive z and negative M, one must have `X=A^u B^v` and `Y=A^s` or `A^s B^h`, with all shown powers positive. There are no other reduced possibilities: if X is a pure A then the upper-right equation `0=−K Y₂₁+z Y₂₂` is impossible by `z<K` for Y ending A, or by opposite signs for Y ending B. With Y pure A, the lower row of X is `(z,−K)`, ruling out an A ending. Both prefixes are nonempty by THREE §8. In the first case `K+1=2zv`, impossible at `35,12`. In the second `4us=p+U`, `u=hU+z/2` by the top-left and bottom-left equations. No divisor of 135 is `6 mod 19`. Thus the costs are exactly `3,2,1` at the three centers. The actual winding-one solution is `p=4·134·1−(134+1)/9`. This check does not assert that a descent can be selected at an arbitrary prime.
