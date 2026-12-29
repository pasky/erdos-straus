# CONTROL — all turns, two prescribed heads, and the price of an extreme head

## §0

Result: The extra turn test already modulo 3 eliminates 141, 561 and 4545 at **every** winding but not 3537; at primes every pair of complete-run prefixes has an exact extension test, with subpower extra switch cost at a small prescribed cut label d and a sharp price at small complementary λ.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1,4 (elementary rectangle identities and small shuffle), [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive graph, realization, signs and Type II), [SWITCH](../z121/SWITCH.md) §1 (turns), [THREE](../z122/THREE.md) §8 (symmetry), and, for §§4–7 upper bounds and §7 applications to the global minimum, [FREEFORM](../z123/FREEFORM.md) §§1,3,4,6–13 with their inputs, especially the **actual-edge** estimate (14) at ordinary compact ends. No effective onset. CERTIFIED: §2 finite arithmetic by [the author script](../../scripts/z126_control.py), independent extinction replays A,B,C and 3537 control from A rechecked here.

Scope: §2 includes formal composite controls. §§3–7 at primes `p≡1 (4)`, including both hard and easy classes. All switch prices are on the full based graph at O; prescribing initial runs is a constraint, not a way of computing the unrestricted odd minimum. No descent to one, no proof or disproof of ES (even restricted to large primes), no priority claim.

Review: Cross-lab Opus 5.5, all ACCEPT-WITH-FIXES on `f6bf5b9ce`. [A](../../data/z126/xreview/REVIEW_CONTROL_OPUS.md) `900a65bc9`: §§1–3 necessity, §§6–7 algebra, own extinction, 12,028 prime pairs and 3537 discovery. [B](../../data/z126/xreview/REVIEW_CONTROL_OPUSB.md) `0db1d43e3`: §§1–7 incl. §3 geometric supply and §4 transfer relative to FREEFORM, extinction, 819 prime pairs, 386,766 further §3 comparisons on VERIFY's graph and two exact prescribed-start price tables. [C](../../data/z126/xreview/REVIEW_CONTROL_OPUSC.md) `f0d349fca`: §§1–3 and §§5–7, arm algebra, independent extinction and winding-one replays, formal comparison on 1,095,419 prescriptions and §7 states at 1009. Upstream geometry and FREEFORM hierarchy not re-audited; §4 compactness/clearance reviewed by comparison with FREEFORM §13 and row calculation, not an independent proof. A 1–8, B F1–9 and C F1–7 addressed by scope, citation and notation clarifications below (B F5: CORNERS permits padding); edits not independently reviewed.

Triage: METHOD-CX (composite controls and fixed-row matching; §§3–7 also give constrained supply and prices).

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd squares | The odd sheet change uses the nontrivial character of EISEN (5); impossible at an odd square. The algebra of the cuts alone does not give it. |
| F2 numerator eight | Winding one decodes numerator four. Numerator-eight Type II would require an **even** multiplier D, not imposed here and absent at 241 (EISEN §6); 131 is outside the prime class. |
| F3 composites | At 4545 a unit three need not give any formal one; at 3537 a **turn-unit** three need not give a **unit** one (§2). The crossing supply needs prime-level realization and connectivity (§3). |
| F4 restricted | Winding one decodes general II; symmetric one only `II₁`. At 3361 the starts `(1,841)` and finishes `(29,29)` in undoubled powers work together: `(1,290,29),(841,10,29)`. `II₁` fails there ([CORNERS](../z125/CORNERS.md) §§2–3); no deduction of ★ or `II₁` from the supply. |

One prime throughout each positive application. Letters are local to a section: e as offset (§§2,5) vs new step label (§3), r,s as residues (§3) vs s as power (§§2,5–6), a,b as ET parameters (§2), chart ratios (§4) or doubled powers minus one (§6). No averaging, no parity-to-class inference and no finite collection of shifts presumed to cover. In particular even simultaneous access to **every divisor** in the windows of §5 does not imply a pair opposite modulo the actual moving offset. Compare [CORNERS](../z125/CORNERS.md) §§2–3. The extension problem refines [UNWIND](../z120/UNWIND.md) §9 (one prescribed word or an exterior exponent and a restricted second word). The small-complement price uses the alternating-tail principle of [REDUCE](../z123/REDUCE.md) §2 and [GRADE](../z124/GRADE.md) §3, here at arbitrary formal cuts via an integral product and a small-label completion.

## 1. Conventions

Use `n≡1 (4)`, `n>1`, `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `J=[0,1;1,0]`, `D_n=diag(n,1)`. A **formal return** has two positive alternating run lists F,G starting and ending at A and containing B, with

    D_n F = (J G J) D_n.

G is normalized. Its original word is `J G J`, in `B⁻¹,A⁻¹`. **Digits are doubled powers**, all positive even. The lists have lengths `N+1,M+1`; the winding is `(N+M)/4`. This is integral: the signs of the two first diagonal entries are `(-1)^(N/2),(-1)^(M/2)` by even continuants. At a prime the formal returns are precisely the actual based positive pairs of [EISEN](../z114/EISEN.md) §§6,8,10 in [SPLICE](../z120/SPLICE.md) §1 normalization.

A prescription of lengths `i,j` fixes **complete** initial runs, leaving at least one further run on **each** tape. Its depth `i+j` charges the switch after each of these runs. With K the negative continuant (diagonal digits, adjacent entries −1, empty value 1), write

    E_ij = K(F[1:i]) K(G[1:j]) − n K(F[2:i]) K(G[2:j]),

with inclusive ranges and deleted-first value **zero** at length zero. On the rectangle `0≤i≤N, 0≤j≤M` use `d=E_ij`, `x=E_(i−1,j)`, `y=E_(i,j−1)`, `z=E_(i−1,j−1)`. Starting at `(1,0,0,−n)`,

    xy−dz=n;    f digit L: (d,x,y,z) → (Ld−x,d,Ly−z,y).              (1)

Interchange f,g and x,y for a g update. The rectangle of a formal return has positive labels and ends at `d=1`, x,y the two final digits, and the reversed words give the reversed rectangle. These are the algebraic identities of TILT §1, not invoking prime graph realization. In particular d and z have parity `1+i+j`, x and y the other parity, by (1). Two positive prescriptions at the same d with matching i,j parities and opposite x,y modulo `2d` can be joined using the second one backwards; the two central digits are `(x+X)/d,(y+Y)/d` where X,Y are its neighbors. Require nonzero total depth. At a prime the output is a genuine return. A prescription with positive d has a positive prefix rectangle by the decreasing ratios of negative continuants. The neighbors x,y are positive away from the origin, and opposite in parity to d.

## 2. Composite controls: the missing cusp at each switch

Call a rectangle **unit** when every `E_ij` is coprime to n. This is equivalent to every prefix continuant through the penultimate digit on both axes being a unit, by reduction modulo n. Call it **turn-unit** if in addition every difference of two edge-adjacent labels is a unit. Given the first condition, this tests only **one more integer per switch**, `K_i−K_(i−1)` on the relevant tape, by the same reduction. No test on the letters strictly inside a run is needed.

**Necessity at primes (PROVED rel. EISEN §8).** Every prime-level return is turn-unit. For the labels use TILT §1 or the common-side argument of SWITCH §1. For the difference use the bottom rows of the normalized f prefix, up to common sign, obtained successively by the shear recurrence:

    after A, next B:   (K_i,K_(i−1)) · (−1,1)ᵀ = K_(i−1)−K_i,
    after B, next A:   (K_(i−1),−K_i) · (1,1)ᵀ = K_(i−1)−K_i.

These columns are the ideal ends −1 and 1 of the respective exit slits. If the denominator vanishes modulo p, the slit is common by EISEN §8, impossible in a positive itinerary. Exchange tapes for G (the formal equation is preserved by exchange). Numerical checks in A and B corroborate but do not prove this. This is not a primality test: for `e=7+12t`, `t≥0`, `n=19e−4` with `17∤n`, put `W=5e−1`. The symmetric pair `F=(2,10,2W), G=rev F` works at winding one. Indeed `n=4W−(W+1)/5`, `19W−5n=1`, and the four differences to test are `1,17,2W−1,18W−1`, units by the identity and `17∤n`. These n are multiples of 3.

By contrast, requiring **all** partial first-run slit denominators to be units is exactly testing primality in the presence of a formal return. For first powers u,s on the two tapes we have `4us>n` by `E_11>0`, so `max(u,s)>√n/2`. The longer A-run already tests `2t+1` for `0≤t<max(u,s)`, including the least prime divisor if n is composite. At prime level all these exits are private as above. This stronger filter (director's observation) would therefore remove the composite falsifier by assumption.

**Certificates at the controls.** The first two inputs were supplied by the director (RPLAN); the third was found by MIN and independently in this lane. The script checks the exact matrix identities, positive unit rectangles and winding three:

| n | F | G | gcds with n of the extra integers, F then G |
|---|---|---|---|
|141|`(16,2,46)`|`(10,[2]×9,4)`|all 3|
|561|`(4,[2]×5,178)`|`rev F`|all 3|
|4545|`(2,6,14,2,2,20,2482)`|`rev F`|`1,9,3,3,3,3; 3,3,3,3,9,1`|

These are primitive in both of the following senses: each of the two mixed gcds on undoubled powers (F-A with G-B, F-B with G-A) is 1, and there is no nontrivial based factorization. For the latter the script checks that the bottom-left entry on either tape is never 0 modulo n at the end of a proper nonempty letter prefix ending A. The 4545 five `F=(302,4,2606), G=(16,[2]×15,12,4,2)` is also unit. In contrast the three from EISEN §9 is `F=(2,6,4132), G=(2480,[2]×10)`, **not** unit (`5|2480`). At 4545 there is a unit three but no formal one, refuting the universal smaller-odd-formal step. Strengthening the input to turn-unit does not guarantee a unit one either, by 3537 below.

For clarity, at winding one write **powers** `(u,v,w),(s,t,z₀)`. Following EISEN (7), `v=cm, t=ck, gcd(m,k)=1`, `u=kb,w=ka,s=ma,z₀=mb`. With `D=mk`, `X=Dab=us`,

    n=4Dab−e,    e=(a+b)/c>0.

The full unit condition is now precisely `gcd(n,X)=1` (identically `gcd(n,X)=gcd(n,e)` since `e=4X−n` and n is odd), the ET coprimality of [Z58_WILDCARD](../../Z58_WILDCARD.md) §1, **not** just the imposed `gcd(m,k)=1`. Indeed the initial powers test X and `(4uv−1)(4st−1)=1+4nvt` tests the other two nontrivial continuants. To exhaust the formal ones, use `n/4<X≤(n+1)/3` since `e≤a+b≤ab+1≤X+1`. Try all `a≤b, ab|X`, retaining `e|a+b`. Here is the full list `(a,b,c,D;e)` up to interchanging a,b; take every coprime split of D:

    141   (1,2,1,18;3) (3,3,2,4;3) (3,6,3,2;3) (3,12,5,1;3) (6,6,4,1;3)
    561   (1,47,16,3;3) (3,12,1,4;15) (6,24,2,1;15)
    4545  none.

**All-winding exclusion.** At each of these three n, even a unit return with all the differences merely **nonzero modulo 3** is impossible. No bound on word length, height or winding. All three have `3|n`: on unit rectangles this mod-3 condition is equivalent to `K_i≡(−1)^i (3)` on both axes because adjacent values must be distinct and nonzero. By the recurrence this means first digit `2 mod 3`, every subsequent non-final digit `1 mod 3` (in particular no internal 2). Thus their exclusion does not need the **difference** test at prime factors ≥5.

Take a shuffle from corner to corner minimizing the sum of labels. On every consecutive triple `(a,b,c)` the following hold:

* same tape twice: `2b|a+c`, `2b≤a+c`;
* different tapes: `b|ac+n`, and `2b|ac+n` if b is even (the other corner of the diamond has the same parity as b). By the choice of shuffle `b²≤ac+n`.

Consequently every step has absolute difference `<√n`: a rise `δ=b−a≥√n` would force at least the same next rise even in the mixed case, by `c≥b+δ+(δ²−n)/a`, impossible at the terminal 1. Reverse to handle falls. This is TILT §4's elementary argument also at composites.

With `R=⌊√(n−1)⌋`, start the upper sets of ordered pairs at `(1,b)`, even `2≤b≤1+R`, `gcd(n,b)=1`, `3∤b−1`. Replace `(a,b)` by **all** `(b,c)` with c positive, `|c−b|≤R`, `c−b` odd and nonzero modulo 3, `gcd(n,c)=1` and either of the two divisibilities above (for even b in the mixed case use the stronger one). These upper sets omit the inequalities; adding them changes 561's penultimate size from 2 to 1. No pair has second entry 1 before extinction. The successive set sizes, including the empty set, are

    141   2 2 0
    561   4 3 3 2 2 0
    4545  10 12 8 4 1 1 0.

This is enough since every return supplies the full walk. In fact only the first 3, 6, 7 steps respectively have to be tested, or fewer if the walk ends earlier. To replay all certificates, including every pair in the upper sets:

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_control.py)
```

**What survives (Opus A).** At `n=3537=3³·131` take

    F=(2,4,4,4,28,58,4,94,2),   G=(2042,142,4,58,1778).

This is a **turn-unit** three, primitive in both senses above. All 38 ordered one-turn pairs are nonunit: the enumeration above gives the following tuples before orientation and coprime splitting:

    (1,5,2,177;3) (1,59,20,15;3) (1,74,5,12;15) (2,148,10,3;15)
    (8,37,3,3;15) (9,99,4,1;27) (3,60,1,5;63).

In particular there **is** a smaller odd formal winding. The arithmetic rule of §3 accepts at all 45 cuts, the centered λ has minimum 106 over `d>1`, and (8) where applicable and (12) hold there. On the unique minimum-sum shuffle the labels are `1,2,7,26,37,2,19,8,13,8,19,2,1` and `μ<n` throughout, not a claim for off-shuffle cells. `review_control()` independently rechecks these assertions including the forced digits and all unit differences. This does not extend the prime-level sufficiency argument to 3537.

## 3. Exact extension by forced digits or a crossing

Now fix a prime `p≡1 (4)` and put `n=p`. Start with **arbitrary** positive even-digit prescriptions on the two tapes; either may be empty. Ask for some return extending them as complete runs, not an upper bound on the winding. If there is one, there is an odd one by concatenating an odd return from EISEN §8 or THREE §8 if necessary (the final A runs, which may merge, were left free).

At each step reject if `d≤0` or `p|d`. Otherwise let

    r ≡ d−x,   s ≡ d−y   mod 2d,       0<r,s<2d,
    μ = min{rs, (2d−r)(2d−s)}.                                      (2)

Here r,s are odd, `rs≡p mod 2d` by (1) (equivalently `(p−(d−x)(d−y))/d=x+y−d−z` is even). In this section r is a residue, **not** a winding.

**Theorem.** If `μ<p`, accept. Otherwise:

* If `r>d>s`, append to F the digit `(x+r−d)/d` and repeat with new label `r−d`.
* If `s>d>r`, do the exchanged operation.
* In the remaining cases reject.

Each appended digit is compulsory in **every** completion, even if the other tape runs first. This decides the question by strict decrease. In particular **every positive prescription with `d<√p` extends**, since the smaller product in (2) is at most `d²` (use the pair with sum at most `2d`). The algorithm is not asserted fast in bit complexity.

**Forced step.** For a new f label `e=d+δ>0`, the exact allowed congruence is `δ≡r mod 2d`. The new residues modulo `2e` are

    δ,     (e s−p)/d.                                               (3)

Every such e is possible as a formal next switch since `(e+x)/d` is positive even. In particular residue agreement is sufficient for taking the step, even with arbitrarily large actual x. The inverse step with the residues negated is legal algebraically as well: the shift is `−δ` and the second residue goes back to `−s`. Use exchange on g.

Suppose `r,s<d` and `rs≥p`. Every f move has `δ≥r`, hence `0<δ<e` and `0<(es−p)/d<e`; the new product is at least p since

    δ(es−p)/d − p = e(δs−p)/d ≥ 0.

The same holds on g. No return to 1 is possible. If both residues exceed d and `μ≥p`, the reversed, negated prefix would start in that same trap and reach 1, impossible. These arguments use only the recurrences on positive labels. Equality of r or s with d would imply `d|p`, hence `d=1` here, already accepted.

Let `r>d>s`, `μ≥p`. The remaining run list must have at least one further f **switch**: with only g moves the g residue stays below the label, the f residue stays positive and below twice the label by (3) exchanged, and the product stays at least p. The labels strictly increase. In the complete rectangle take that next f switch **first**. Its only decreasing option has `δ=r−2d`. Every other choice has `δ≥r` and leads to the first trap by the same inequalities. This proves necessity; sufficiency of the recursion is immediate from the new prescription. For example, at 37, first f digit 24 forces first g digit 2, reaching `d=11, x=2,y=24`, `r=s=9`; this is a rejection.

**Crossing supply.** Choose `R,S₀` representing r,s, either both positive or both negative, with `0<R S₀<p`. Set `x₀=d−R, y₀=d−S₀, z₀=(x₀ y₀−p)/d`. In the rotated charts of TILT §1, with next f and original g letters `B,B⁻¹`, use

    C=[y₀,z₀;d,x₀],     g=C f,      (d f+x₀)(d g−y₀)=−p.              (4)

Undo the right S when i is even and the left S when j is odd, `S=[0,−1;1,0]`. This gives an integral determinant-p chart, I modulo 2, with both diagonals 1 modulo 4 after a common sign: (1) and the parities give the mod-2 claim (`z₀` has the parity of d), and the determinant gives the mod-4 claim. It is an actual tile pair by the row-line argument of THREE §8: choose a first chart X in the shear group with bottom row spanning the matrix row line mod p, possible by generation over the prime field. Then for the unrotated matrix M, `Y=D_p X M⁻¹` is integral by the adjugate formula and in the same level-two group.

The vertical exits `Re f=−1, Re g=1` cross transversely: in `w=d f+x₀` the first line has real part `−R`, and the second is a semicircle on `0,−p/S₀`. The lines are the full sides of their respective standard tiles. They must be private: a common slit could not cross a side of its own tessellation transversely. Just before the crossing there is an open overlap of those tiles, and one can traverse the diamond through both indicated letters. By EISEN §8 extend in both directions to O. In the resulting return, remove from the two prefixes before the crossing the terminal powers, if any, of the indicated next letters. The numbers of complete runs now have the prescribed parities, since these next letters fix them. The relative chart is a cell invariant in the quotient (FREEFORM §1: a change of simultaneous lift cancels in `Y⁻¹D_p X`); hence the rotated chart at this complete-run cut differs from (4) only by integral B powers on the left and right. Thus the label is d (positivity fixes the projective sign), and the neighbors are `x₀,y₀ mod 2d`. Join the original prescription to the reversed complementary portion of this witness by §1 (TILT (3)). If needed make the witness longer first by appending another return. This proves the claimed supply, without presuming that the original prescription already reached the crossing. ∎

**Finite sanity check, not an input.** The §2 script compares this rule against the letter graph from [VERIFY](../z123/VERIFY.md) §4. On both tapes match all prescribed letters and one next letter of the opposite name (A if empty); either tape is unconstrained once its match finishes. Reachability of both matches suffices by EISEN §8. At primes `5,13,17,29,37,41,53,61`, try every ordered pair from the union of single powers `1,…,(p+1)/2` and lists of length 0 through 3 with powers at most 3. Agreement on all 23,576 prescriptions, including respectively `57,108,115,161,145,161,206,204` positives. Different algorithms in one script, not independent review.

## 4. Small-label completion with subpower *extra* cost

**Theorem (PROVED rel. FREEFORM (14)).** For every fixed `ε>0` there are `c_ε>0` and `p₀(ε)` such that for every prime `p≡1 (4)`, `p≥p₀(ε)`, the following holds uniformly in both prescriptions. Any prescribed complete-run prefix pair with

    0 < d ≤ c_ε √p                                                     (5)

can be finished at either winding parity with `O_ε(p^ε)` **additional switches**, i.e. `4ν−i−j≪_ε p^ε`. One may simultaneously prescribe an arbitrary pair of reversed terminal prefixes satisfying (5), charging their depths separately. In the latter statement all the prescribed runs at opposite ends are disjoint. No bound on their lengths, individual heights or on x,y is needed.

Here are details of the transfer from FREEFORM §§4,12,13, including which outgoing directions matter. We use its (14): between arbitrary ordinary compact cells of the chosen hierarchy, with either pair of lifts in the character cover, the full directed graph needs `≪p^(4ξ) log p` **letters**. First take `0<ξ<min(ε/8,1/16)`. We build an exit to such an ordinary cell with `O(log p)` new switches. It will have one new pure run on f and on G a new run followed by bounded powers. This last assertion is about the arms constructed below, not about arbitrary shortest connectors.

Use the rotated charts of (4), now with the **actual** x,y,z from the prescription. Write `a=x/d, b=y/d, T=p/d²`, so

    g=b−T/(f+a).

Let `ω∈(0,1)` be a fixed badly approximable number with infinite even negative expansion, bounded digits and bounded runs of 2, for example `1/[4,4,…]⁻=2−√3`. Choose an integer l with `3≤2l−b<5`; put `h=2l−ω−b∈(2,5)`. Take the endpoint

    g=2l−ω+i₀ t,    L/T≤t≤2L/T,    f=−a−T/(h+i₀ t),                   (6)

where `i₀=√(−1)` and L is a sufficiently large fixed constant. Uniformly for T large, the endpoint is in an f tile `B^k Q` with

    2k=a+T/h+O(1),             Im f ≍ L,

where Q is the quadrangle on `−1,0,1,∞`; avoid vertical sides by varying t. This variation needs no uniform clearance in f, only avoidance; uniform side clearance is used on g. In the g chart it lies in a tile with itinerary `B^(−l)` followed by inverse powers starting at A, bounded in size and numbering `O(1+log T)`. This is the vertical ray calculation in FREEFORM §4 with signs reflected: translate the high point by `2l`, descend at `−ω`, and use the even convergents. The ray from the initial tile at that abscissa starts across the little side `[-1,0]`. Both k,l are positive. Choose t with g uniformly clear of all sides: the descending ray stays in a compact part modulo level two at heights ≤1 by bad approximation (bound `t/|qg−m|²` using `|qω−m′|≫1/|q|`). On a segment of length `log 2` some point has a fixed clearance, since otherwise a limiting segment would lie on a slit and its entire forward ray in the compact part, impossible for a geodesic tending to a cusp. The choice can be perturbed in an open interval.

After undoing the S rotations, these positive continuations switch to the next required letter on both normalized tapes. We have **not** supposed the two tiles at the bare prescription intersect. The final tiles do intersect by (6); join generic interior points from O to this endpoint. Both reduced tile itineraries are the prescribed products, hence all steps directed by EISEN §§8,10. No common slit can be traversed because its two required orientations would conflict (FREEFORM §§4,13). This addresses very unequal x,y as well as very unequal projected word lengths.

**Ordinary clearance.** In the f endpoint chart, up to S on the right, a row of the normalized lattice `ℤ² C B^k/√p` is

    V₁=(w+v b)/√T,      V₂=(a−2k)V₁−v√T,      v,w∈ℤ.

As `T→∞`, a bounded nonzero row cannot have `V₁=o(1)`. It would give `v=o(√T)` and `w+v(b+h)=O(1/√T)`, impossible since `b+h=2l−ω` (for `v=0` it forces `w=0`). Thus no limiting lattice has a nonzero vertical row, or horizontal in the swapped chart. This is the clearance test of FREEFORM §13. More explicitly the witnesses are jointly compact by the height bounds in (6) after translation and the bad-approximation bound on g. Take the initial compact cutoff to include them. Uniform interior clearance on g excludes a sandwich for sufficiently small tolerance. By compactness the limiting marked lattices are disjoint from the finite rational center list in FREEFORM §§7,12 (a rational-up-to-scale lattice has rows in both coordinate directions). Choose a small enough exclusion radius and then `T≥T₀(ε)` so that the endpoints are ordinary. The same proof includes **reflected** endpoints for terminal prescriptions: the charts are conjugated by `diag(−1,1)` and the row-direction exclusion is unchanged. Choose the hierarchy once for both: ε, then ξ, then ω and L, then a compact cutoff `J_*` including these witnesses, the sandwich tolerance, the exclusion radius, `T₀`, `c_ε≤1/√T₀`, finally `p₀(ε)`. As in FREEFORM §13 the finite rational list is fixed before the last radius and T threshold.

Finally use (14) between the endpoint of the outgoing arm and that of the reflected terminal arm, reversing the latter to enter O. Reflection reverses both directions and the return uses the original reversed letter lists, as in SWITCH §2. Choose lifts by following the prescribed arms out of the initial and back from the desired terminal sheet. The connector costs `O_ε(p^ε)` switches including bounded joins; `T≤p`. The empty pair (`d=1`) is allowed at either end. Every prescribed last run has already changed to the next letter before any merging. This proves the theorem. ∎

## 5. All starts and independent finishes in the small-offset windows

For `u,s` positive **undoubled** powers prescribe just `(2u),(2s)`. Then `d=e=4us−p`, `x=2s,y=2u,z=1`. Thus at a given sufficiently large p:

1. For **every** `0<e≤c_ε√p`, `e≡3 (4)`, and every ordered factorization `us=(p+e)/4`, one can require precisely these two starts. One may simultaneously require **any** two finishes from **any** other or the same such row. There is a based return of either winding parity, `ν≪_ε p^ε`, with **no internal O visit even after retiming**.
2. In [CORNERS](../z125/CORNERS.md) §2 notation (`S_j` over **all** symmetric pairs, as in its `r+2` padding argument; “first word” means the f tape), there exists **one common odd** `j≪_ε p^ε` with `S_j((p+e)/4)` the entire divisor set for **all** these e simultaneously. Here the donors are symmetric and padding is allowed; this uniform-j assertion is **not** about first returns.

For 1 use §4. In the interior, A powers on either normalized tape are `o(√p)`: all long translations in (6) are f-B and G-B since `i=j=1`, the remaining tails have bounded powers, and the connecting path has `O(p^(4ξ) log p)` letters. Any internal O visit would split the pair into two nonempty based returns. The new start after that visit has powers `u′,s′` with `4u′s′>p` by positivity of `E_11` on the second return. One of the two merged internal A runs would exceed `√p/2`, impossible. The other run at a seam cannot be exterior either since both returns use B on both tapes.

For 2 first apply 1 with a smaller exponent, say `ε/3`, reducing `c_ε` as necessary. For each distinct winding obtained keep one representative. To the right of each donor append the representatives for **all other** windings in that list. All starts are preserved; the common winding is the sum of the distinct windings, `O_ε(p^(2ε/3))`. Append a symmetric odd return of winding `O_ε(p^(ε/3))` (FREEFORM §0, §§1,3,11), then the star of the entire padded donor (reverse the words and exchange tapes). Winding adds, the final pair is symmetric and its first word has ends u,s. This proves 2.

In particular the activation preceding (2) of CORNERS can be made simultaneous, without selecting winning windows first. But with full pools the two tests below are **exactly the classical opposite-divisor criterion** at that X (II or I), not an additional constraint towards its satisfaction. In particular `e|u+w` is **not** implied at a prescribed X. For example `p=231961`, `e=27<√p`, `X=57997` has every factor split available at some odd cost already by §3; concatenation as above gives full symmetric coverage at a common odd cost. Its divisor residues `{1,5,11}` miss both the II and mixed I tests of CORNERS §3 (here `p≡4 mod 27`). No asymptotic threshold or numerical `c_ε` is needed for this particular use of §3.

## 6. The cost at the opposite boundary

The extra-switch cost in §4 need not stay small at a large d. Here is a uniform price with an additive subpower error, at arbitrary complete-run prescriptions. Let `d>0`. In the **raw** version put `X=x,Y=y`; in the **centered** version require `d>1, p∤d` and take the residues `X,Y` of `x,y` in `[0,2d)`. Put

    U=d−X,   V=d−Y,   λ=(p−UV)/d.                                 (7)

In the raw version `λ=x+y−d−z`. In either version assume `λ>0`. For any return extending the prescription of depth H,

    4ν−H+2 > (U+V+2√p)/λ.                                         (8)

For each ε>0 there is `b_ε>0` such that if also `U,V≥−λ` and `λ≤b_ε√p`, then at every sufficiently large prime `p≡1 (4)` an extension exists, and the least `4ν−H`, with either chosen winding parity or without parity restriction, is

    (U+V+2√p)/λ + O_ε(p^ε).                                        (9)

**Proof.** With neighbors X,Y use the formal state `[Y,(XY−p)/d;d,X]`. Reading positive digits from it has the same labels (starting with d) as from the actual state upon **adding** `(x−X)/d,(y−Y)/d` respectively to the first f,g digits, by (1). Conversely for the continuation of an actual return one can subtract these even increments: e.g. for its first f digit L we have `Ld−x≥0`. This is a label inside the rectangle or, if the digit is terminal, nonnegative by the decreasing ratios and the zero after that digit at the far side. If `X>0` this suffices for positivity after subtraction. In the centered version `X,Y>0` follows from `d>1`, `p∤d` and `xy≡p mod d`; in the raw version nothing is subtracted.

Append i digits 2 on f and j digits 2 on g in this state, with `i,j≥1`. The new label by (1) is

    d′ = d+iU+jV−ijλ,       (λi−V)(λj−U)=p−λd′.                    (10)

For the lower bound take the numbers of remaining runs **including both final runs** of an extension, so `i+j=4ν−H+2`. The fully extended label is `−p` by (1). Use the remaining digits after the above subtraction, with negative continued fractions P and Q (full continuant divided by deleted-first continuant). By (1) the sign of this label is the sign of

    (dP−X)(dQ−Y)−p.

Replacing the digits by 2 decreases or preserves each fraction, by monotonicity of the negative continued fraction. The sign stays negative: if both factors finish negative their product is smaller than `UV<p` since `P,Q>1`; if just one is negative it is automatic, otherwise the product has not increased. Thus `d′<0` for (10). The two factors in (10) are positive: they cannot both be negative since then their product would be less than `UV<p`. This gives (8).

For the upper bound take `i+j=⌈(U+V+2√p)/λ⌉`, so the sum S of the factors in (10) is in `[2√p,2√p+λ)`. Vary i through integers, letting the first factor take the first grid point **strictly above**

    S/2 + √(S²/4−p).

Both factors are `√p+O(√(λ√p)+λ)`, thus positive and `>λ` if `b_ε` is small. This ensures `i,j≥1` by the hypotheses. The deficit in their product below p is positive and at most `2λ√(S²/4−p)+λ²`. Hence `0<d′≪√(λ√p)+λ`. Shrinking `b_ε` gives `d′≤c_ε√p`. The extended prefix rectangle is positive by its last label; §4 completes it with the requested parity. This proves (9). ∎

**Specialization.** For the two starts of §5 let `a=2u−1,b=2s−1`. Then `λ=p−ab`, `U=a−λ,V=b−λ`. Any actual pair has `ab<p<4us` by the full-list ratio test and `E_11>0`. Conversely throughout `0<λ≤b_ε√p` the latter inequality is automatic for small `b_ε`, since `a+b≥2√(p−λ)`. Thus for these prescribed starts the least winding, also the least **odd** winding, is

    (a+b+2√p)/(4λ) + O_ε(p^ε).                                    (11)

At the largest possible first exponent `u=(p−1)/2`, the other exponent must be `s=1`. The true price is `(p−1+2√p)/8+O_ε(p^ε)`. More generally for every odd `1≤h` with `h+1≤b_ε√p`, taking `u=(p−h)/2` forces `s=1` and gives price `(p+2√p)/(4(h+1))+O_ε(p^ε)`. This concerns a constrained minimum, not a lower bound for global odd returns.

## 7. A simultaneous cut test

At **every** cut `d>1` in a prime return the centered λ is positive. Indeed `UV≥p` would give the §3 trap, either forwards (`U,V>0`) or backwards (`U,V<0`); the product of the opposite representatives is even larger. Reversal negates U,V since the neighbors are negated modulo `2d`. The reverse depth is `N−i+M−j=4ν−H`, excluding the next free run on both tapes. Thus (8) in both directions gives

    λ > √p/(ν+1),      2√p−(H+2)λ < U+V < (4ν−H+2)λ−2√p.             (12)

In particular at the global odd minimum there is a uniform lower bound `λ≫_ε p^(1/2−ε)` **at every d>1 in the rectangle**, not just at a prescribed midpoint (use FREEFORM §§6–11). This does not say all its labels d are small.

**Sharpness at prescribed states.** For each even `2≤λ≤b_ε√p`, prescribe any odd U,V with `|U|,|V|≤λ` and `UV≡p mod λ`. This is nonempty for every such λ (take `U=1` and a centered odd representative for V). Set `d=(p−UV)/λ`. One can prescribe either pair of index parities compatible with `d≡1+i+j mod 2`. The least winding through this formal complete-run state (d, centered U,V and parities), also imposing either winding parity if desired, is

    √p/λ + O_ε(p^ε).                                                 (13)

Here as before p is sufficiently large, and one may reduce `b_ε`. These are formal cuts, not specified physical cells. This shows why even the all-cuts lower bound in (12) cannot just be made larger. Compare [EXIT](../z123/EXIT.md) §§1–3 for the rotated-portal price at scale `√p/2`.

To check existence without assuming a prefix, `λ<d<p` for small enough `b_ε`. Start at the abstract state with `x=d−U, y=d−V, z=d−U−V−λ`. Carry out the unit-digit extension of (10), choosing i,j as in the §6 upper bound, as an abstract computation to the small d′ there. Its entire grid is positive: the expression in (10) is bilinear in the two counts, so it suffices to check the four corners. Besides d,d′ the labels are `(p+U(λi−V))/λ, (p+V(λj−U))/λ` for the chosen i,j. They are positive since `|U|,|V|≤λ` and the factors in (10) are `<2√p+λ`, with `λ(2√p+λ)<p` for small `b_ε`. The parities and determinant propagate by (1).

At d′ take the reversed state (negate the two residues in (2), keep the index parities reached there). It occurs on a return: `d′<√p`, so use the crossing supply in §3, which constructs an occurrence given **only** the two residues, label and parities. The matrix integrality and lift conditions there hold by the parity and determinant identities, unchanged by simultaneous negation of the neighbors. From this actual prefix read the chosen grid moves backwards, prescribing their labels and tape names, not necessarily digits 2. These are legal positive digits by the inverse rule (3), reaching a prescription with centered data `−U,−V` at d. Its depth may be large. Apply (9) **to this prescription**: from the far end of the resulting return we obtain a prefix with the desired data `U,V` and depth `(2√p−U−V)/λ+O_ε(p^ε)`. Now apply (9) once more, with the desired final parity. Adding the two prices proves (13); the lower bound is (12). No claim that these constructions minimize over states.

**Strict crossings along a shuffle.** Every label-sum minimizing shuffle of §2 stays in `μ≤p`. If `ν≤√p/2−1`, it stays in `μ<p`; in particular this holds on every such shuffle at the global odd minimum for all sufficiently large p. The crossing is in the sense of (2)–(4): one can realize the cut state by crossed slits, possibly on a different word. There is no claim of an actual simultaneous crossing on the given return.

Here is the proof. A state with `μ>p` has `d>√p`. Suppose first it was entered by f with a positive rise a. Then `a<√p` by §2 and `r=a` since the new f neighbor is the previous label. We have `s>d` by the trap test. A g move would have to decrease by `b=2d−s` by the step bound, but then

    d²−(d−a)(d−b) = [rs+(2d−r)(2d−s)]/2 > p,

violating mixed optimality. A straight f move continues the same rise a, since any other congruent shift is out of range. At its new label `e=d+a` one has `r′=a`, `s′=s+(as−p)/d` by (3), with `s<s′<2e`. Both products stay strictly above p: `as′>as` and `2e−s′>2d−s` since `as−p<2da`. Thus the rise continues indefinitely, impossible. The same proof works on g. A positive **outgoing** rise a on f at a bad state likewise has `r=a`, so the very next state is bad with a positive incoming rise. A negative incoming step gives a positive outgoing step on reversal; the two endpoint labels are 1. This covers every case. Finally `μ=p` requires that the smaller-product pair be `1,p` in some order. We have `d≤(p+1)/2`: at the largest label b the step parities force a strict peak, necessarily mixed, so `b²≤p+(b−1)²`. Hence `d=(p+1)/2`, the centered residues are `±1,∓1`, and `λ=2`, excluded by (12) in the claimed range.

**What remains.** A price-one certificate must satisfy (8) at *all* its oriented cuts with `λ>0`, including the reversed cuts. For the two starts this gives `6λ>a+b+2√p` at cost one. Thus the regime in which the large price (11) is forced cannot itself pay. In the opposite regime (5), the prime input supplies not just one head, but arbitrary re-pairings of both ends on first returns, and full simultaneous symmetric divisor pools. At `X=(p+e)/4` the classical II/I tests simply ask for distinct or equal ordered starts `us=wz=X` from those pools with

    u+w ≡ 0    or    u+p w ≡ 0    mod e.

These are exact tied divisibilities; see CORNERS §§2–3. For a cost test not confined to the first two switches, take TILT §5's middle-split minimum of `a+c` at a hypothetical unrestricted odd minimum `ν>1`. For any surviving middle join, (12) must hold on **both entire exterior rectangles**, with their depths measured from their respective ends, including all substitutions of other prefixes of the same depth and state (§1). Even the unrestricted-shuffle cuts there have this test. Can the (12)-admissible interiors and all the necessary shrink misses TILT (11) coexist at that sum minimum without a Type I exit? The supply in §§3–5 has no such minimum property. In particular re-testing the two first switches at winding three is not an argument for an earlier successful join. Neither a uniform contradiction nor a paying row is proved here.
