# DIAMOND — all shuffle flips on one return

## §0

Result: The full continuant rectangle is strictly Monge. Equal-depth optima fit together and arbitrary descents by strictly improving adjacent swaps need only a tie convention. A common edge cost on **every** shuffle of the same return gives simultaneous two-switch exclusion intervals on one length-tiebroken winding minimum.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1–3, hence [EISEN](../z114/EISEN.md) §§5,6,8,10, [SPLICE](../z120/SPLICE.md) §1 and [SWITCH](../z121/SWITCH.md) §1. Elementary after these inputs.

Scope: Prescribed prime `p≡1 (4)`, full paired-positive based cone. Not a proof that a cheaper hit exists, of Type II or of ES. No priority claim.

Review: none

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The starting odd period uses EISEN (5), impossible at a square. The convexity argument alone would not detect this. |
| F2 numerator 8 | Two width-two tapes give four. No even ET multiplier is forced, including at 241; 131 outside the prime class. |
| F3 composites | The formal inequalities do not require a prime. The unit/portal and odd-supply inputs are prime-level. The odd three at 4545 does not pay II (EISEN §9). |
| F4 restricted | Winding one allows full Type II, not just ★ or the symmetric one-turn `II₁`; at 3361 the unrestricted minimum is one, despite the symmetric miss. No specified-center assumption. |

No averages or transparent factor proxies. The varying modulus in §2 remains `2 lcm(a,c)`; neither an equality of real costs nor a quadratic sign is a substitute for the indicated *actual* divisors.

## 1. Simultaneous ordering, not just one height estimate

Use [TILT §1](../z124/TILT.md): two alternating normalized tapes starting and ending at A with even switch counts n,m; positive even digits `a_i,b_j` are **twice** the powers. The winding is `(n+m)/4`. Write `E(i,j)` for the full positive array on `0≤i≤n,0≤j≤m`, with corners `E(0,0)=E(n,m)=1`. Along a line the sum of two neighbors equals the center times the corresponding digit `a_{i+1}` or `b_{j+1}`. In each unit square

    a  q                     q q′ = p + a c.
    q′ c

Here the top edge and the left edge each advance one index. All entries are prime to p. A shuffle is any northeast path in these indices, without an overlap condition.

**Strict Monge law.** Every square has `q+q′−a−c≥2`. In fact take a horizontal difference `h_j=E(i+1,j)−E(i,j)` for fixed i. It starts positive and ends negative since the two opposite boundaries are positive continuants in opposite directions. Also `h_{j−1}+h_{j+1}=b_{j+1} h_j`. If `h_j≤h_{j+1}` with `h_{j+1}≥0`, the sequence stays nondecreasing and nonnegative from there on, impossible; with `h_{j+1}<0`, read backwards to get the opposite contradiction. The differences are odd by checkerboard parity. The vertical argument is identical. In particular *every* horizontal edge has a unique opposite pair of rows where its slope changes sign. There are no flat edges, although opposite middle labels in a square may tie.

**Global flip law.** In square `(i,j)` (initial indices), put `D(i,j)=E(i+1,j)−E(i,j+1)`. It increases strictly with i and decreases strictly with j: horizontal differences are nondecreasing in i by line convexity and vertical ones strictly decrease in i by the preceding law; similarly for j. Put horizontal step `H_i` before vertical `V_j` iff `D(i,j)≤0`, and order each family by its own index. This defines a total order: for each i the earlier V steps form an initial segment, of length nondecreasing with i. Either choice on **each** zero works by the strict inequalities. The order minimizes every layer separately: along a layer the successive differences, increasing i, are precisely D on the preceding layer, strictly increasing; the order's prefix of that length has nonpositive difference on the left and nonnegative on the right, whenever present. Indeed a left comparison uses the last used H and the first unused V, and conversely for a right comparison. Thus each layer has a unique minimum or a tie of two adjacent entries. Zero comparisons have distinct i,j, strictly increasing together, so all ties are independent. Sorting any shuffle by adjacent inversions reduces the sum of its labels, strictly except for the chosen ties. Local optimality against strictly decreasing flips alone suffices: assign the zero comparisons as in that shuffle; a nonsorted list would have an adjacent strict inversion.

## 2. A length test at *all* two-step cuts

For neighboring positive labels define

    S(a,b) = a/b + b/a + p/(ab).

**Action identity.** On any shuffle, the sum of S up to a cut with [TILT (2)](../z124/TILT.md) state `(d,x,y,z)` is the sum of the digits used so far plus `(x+y)/d`. For a horizontal step to `b=td−x` the new neighbors are `d,(p+b y)/d`. Adding t and changing the boundary term therefore adds exactly `S(d,b)`; vertical steps interchange x,y. Initially the boundary term vanishes. At the end it is precisely the sum of the two remaining digits, so the total is **twice the total letter length**, on *every* shuffle, irrespective of how large the labels are.

Take the global minimum odd winding r and **among all those pairs** minimize total letter length. This is not a shortest symmetric half, or a length minimum taken over arbitrary odd winding. Consider every two-step interval of every shuffle starting at odd depth, with exterior labels a,c and middle label b. Use TILT §3's normalized odd cuts `(a;x,y),(c;X,Y)`, the latter read backwards. Let Q consist of all positive divisors q of **either** `(a+c)/2` or `P=p+ac` satisfying either selector

    q≡−x (2a), q≡−X (2c)       or       q≡−y (2a), q≡−Y (2c).

Then b belongs to Q. Simultaneously for all intervals on this one return,

    Q ∩ (min(b,P/b), max(b,P/b)) = ∅.                                 (1)

Indeed every hit is an admissible replacement, possibly exchanging the tapes on one side, with the same winding and unchanged outer label sequences. The only variable cost is

    S(a,q)+S(q,c) = (1/a+1/c) (q+P/q).

It is strictly lower exactly inside (1). In particular all tied replacements have middle b or `P/b`, the latter not assumed integral on a straight triple. This does not require the two-step interval to be on any preferred shuffle of §1, or to have the smallest outer sum at its split as in TILT §5.

**Current gap.** The two mixed readings by themselves tie identically. A *third*, interior hit or a genuine lower-degree substitution is not forced by (1). The strongest obstruction is already at r=3, where retaining starts and ends of a bypass deleting eight net switches and reinstalling two reaches the depth-one selectors on both sides. The unrestricted minimum could in principle be one even when all prescribed endpoints fail.
