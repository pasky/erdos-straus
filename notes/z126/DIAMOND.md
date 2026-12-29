# DIAMOND — all shuffle flips on one return

## §0

Result: **R2 (§§7–10):** The four recombinations at any genuine same-sheet crossing of global odd minimizers (`I≠K` entering and `V≠W` leaving as word pairs, even for two cuts of one return) cannot have one corner product. At a simultaneous H,T exchange at least one of the two moves strictly lowers that product. For an exchangeable complete-run cut the product difference factors, and is nonzero at every opposite-portal cut. **R1:** Every two-step refit on the same length-tiebroken odd winding minimum obeys one exclusion interval. Erasing arbitrary rows and columns with endpoint-preserving rescaling gives an exact nonlocal shortening test; compression to one through **each** cell needs just equal opposing gap products dividing the label and a parity check. At degree three with unit internal powers, one extraneous prime factor can pay even when that compression misses. At `62253361` repeated refits of up to two switches **preserving winding three by construction** never leave the unique up-to-symmetry least-letter odd pair. The same-product test and §5's listed label-retention test miss there, but **the opposing-middle difference 74 pays**.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1–3, hence [EISEN](../z114/EISEN.md) §§5,6,8,10, [SPLICE](../z120/SPLICE.md) §1 and [SWITCH](../z121/SWITCH.md) §1; §5 additionally [EXIT](../z123/EXIT.md) §6's lower bound, [WINDSEMI](../z116/WINDSEMI.md) §§1–2 and standard ET parametrization. §5 finite exclusions: CERTIFIED (one C engine for the 325 ET tuples, Python checks; independent coverage below). R2 uses Sanov freeness of ⟨A,B⟩ and SPLICE §1 (1) for the recombination parity in §7. The K4 three of [MIN](MIN.md) §3 (`6e991fc9f`) is reproved here for `p≡1 mod 8` under §8's divisor hypothesis; §9 takes the H,T definitions from [TIES](TIES.md) §2 (`092b7292a`) and rechecks the moves.

Scope: Prescribed prime `p≡1 (4)`, full paired-positive based cone. §§7–10 do not require a symmetric or length-minimal representative. They do not force a crossing or exchange in general, or a payment at the changed product. No proof of Type II or ES. No priority claim.

Review: R2 cross-model at `a85c0a915`, both ACCEPT-WITH-FIXES. Both audited §§7–10 by hand and independently replayed bounded exact-integer checks. [Opus C](../../data/z126/xreview/REVIEW_DIAMOND_OPUSC.md), `0ff00495e`: §7 parity fibers `N<400` (2,111,348 triples), 5,256 exchanged cuts, 5,764 K4 instances, 23,088 H and 204 T moves. [Opus D](../../data/z126/xreview/REVIEW_DIAMOND_OPUSD.md), `43a1dc149`: parity fibers `N<1200`, 672,536 interior even-depth cuts incl. 94,676 exchanges, 8,272 K4 instances, (6) on 628,673 readings, 180,677 H and 47,865 T product checks. Both tested simultaneous activation only at `9627601`; no R1 or upstream re-audit, minimum-three supply check, priority check or review of subsequent edits. C F1–7 and D 1–6 addressed below.

R1 cross-model at `0524054c3`, both ACCEPT-WITH-FIXES. [Opus A](../../data/z126/xreview/REVIEW_DIAMOND_OPUS.md), `4539249a2`, audited §§1–4, ran 930 formal rectangles incl. subset and compression checks, independently checked §5 refit closure by explicit joins, the flat list and exclusion of short one-turn pairs. [Opus B](../../data/z126/xreview/REVIEW_DIAMOND_OPUSB.md), `23733a201`, §§1–5 by reading and finite replays incl. an independent source/target rewrite, small-prime ET brute-force comparisons at 119 primes and one-turn length formula tests at 15, and detected the flip match. Both replayed the pipeline; no independent 325-tuple enumeration at this p, no upstream re-audit or review of subsequent edits. A D1–8 and B R1–6 addressed below (B R6 by dropping the unreplayable comparison; B R1 by correcting the scope and adding a replay).

Triage: NULL (R2 structural descent; no ES supply), METHOD-CX / NULL (R1)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The starting odd period uses EISEN (5), impossible at a square. Neither convexity nor §7's integral matrix argument alone would detect this. |
| F2 numerator 8 | Two width-two tapes give four. No even ET multiplier follows from a change of J, including at 241; 131 outside the prime class. |
| F3 composites | The formal inequalities do not require a prime. At 4545 **even an all-unit-label** odd three need not yield a formal one (`6e991fc9f:notes/z126/MIN.md` §4, and EISEN §9 for a different three). No claim that §3 or §4 always fires, even after the R2 moves. The full graph, the prime ET exhaustiveness in §5 and the no-wrap/unit inputs are used at primes. |
| F4 restricted | Winding one allows full Type II, not just ★ or the symmetric one-turn `II₁`; at 3361 the unrestricted minimum is one, despite the symmetric miss. No specified-center assumption; minimizing J in §9 is over **all** odd winding minimizers. |

No averages or transparent factor proxies. The varying modulus in §2 remains `2 lcm(a,c)`; neither an equality of real costs nor a quadratic sign is a substitute for the indicated *actual* divisors.

## 1. Simultaneous ordering, not just one height estimate

Use [TILT §1](../z124/TILT.md): two alternating normalized tapes starting and ending at A with even switch counts n,m; positive even digits `a_i,b_j` are **twice** the powers. The winding is `(n+m)/4`. Write `E(i,j)` for the full positive array on `0≤i≤n,0≤j≤m`, with corners `E(0,0)=E(n,m)=1`. Along a line the sum of two neighbors equals the center times the corresponding digit `a_{i+1}` or `b_{j+1}`. In each unit square

    a  q                     q q′ = p + a c.
    q′ c

Here the top edge and the left edge each advance one index. All entries are prime to p. A shuffle is any northeast path in these indices, without an overlap condition.

**Strict Monge law.** Every square has `q+q′−a−c≥2`. In fact take a horizontal difference `h_j=E(i+1,j)−E(i,j)` for fixed i. It starts positive and ends negative since the two opposite boundaries are positive continuants in opposite directions. Also `h_{j−1}+h_{j+1}=b_{j+1} h_j`. If `h_j≤h_{j+1}` with `h_{j+1}≥0`, the sequence stays nondecreasing and nonnegative from there on, impossible; with `h_{j+1}<0`, read backwards to get the opposite contradiction. The differences are odd by checkerboard parity. The vertical argument is identical. In particular for each i there is exactly one j with `h_j>0>h_{j+1}`. There are no flat edges, although opposite middle labels in a square may tie.

**Global flip law.** In square `(i,j)` (initial indices), put `D(i,j)=E(i+1,j)−E(i,j+1)`. It increases strictly with i and decreases strictly with j: horizontal differences are nondecreasing in i by line convexity and vertical ones strictly decrease in i by the preceding law; similarly for j. Put horizontal step `H_i` before vertical `V_j` iff `D(i,j)≤0`, and order each family by its own index. This defines a total order: for each i the earlier V steps form an initial segment, of length nondecreasing with i. Either choice on **each** zero works by the strict inequalities. The order minimizes every layer separately: along a layer the successive differences, increasing i, are precisely D on the preceding layer, strictly increasing; the order's prefix of that length has nonpositive difference on the left and nonnegative on the right, whenever present. Indeed a left comparison uses the last used H and the first unused V, and conversely for a right comparison. Thus each layer has a unique minimum or a tie of two adjacent entries. The zeros of D lie on a strictly increasing chain in both indices, so all ties are independent. Sorting any shuffle by adjacent inversions reduces the sum of its labels, strictly except for the chosen ties. Local optimality against strictly decreasing flips alone suffices: assign the zero comparisons as in that shuffle; a nonsorted list would have an adjacent strict inversion.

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

The two mixed readings by themselves tie identically. A *third*, interior hit or a genuine lower-degree substitution is not forced by (1). At r=3 simply deleting ten switches and reinstalling two between depth-one arms leads back to the original payment problem. Here is a different operation on all the cuts at once.

## 3. Delete rows and columns, including eight switches at a time

Take any two strictly increasing index lists `0=i₀<⋯<i_N=n`, `0=j₀<⋯<j_M=m` with N,M positive even. Retain the selected submatrix, scaling its rows and columns independently by positive factors. Require the result to be the *full* rectangle of a new positive return, from the same base. This does not prescribe that any old letter, turn, segment, or midpoint survives. In particular with `n+m−N−M=8` a hit on any minimum odd return of degree ≥3 would directly contradict that minimum. Compare the arbitrary six-ray test in [WINDSEMI §§8–10](../z116/WINDSEMI.md). Here the retained rows and columns are ordered, both axes are kept and higher outputs are also allowed.

Write `K` for the negative continuant, `K(∅)=1`. Define the gap numbers (indices start at 0)

    U_h = K(a_{i_h+2},…,a_{i_{h+1}}),       V_k = K(b_{j_k+2},…,b_{j_{k+1}}).

**Test.** Start `λ₀=μ₀=1`, form `λ_{h+1}=1/(U_h λ_h)` and `μ_{k+1}=1/(V_k μ_k)`, and set `R(h,k)=λ_h μ_k E(i_h,j_k)`. First require `λ_N μ_M=1`. For the first axis `A_h=R(h,0)` form half-digits

    A₁/2;     (A_{h−1}+A_{h+1})/(2A_h)    (1≤h<N).

Place the first and the even-h entries in list L, odd-h entries in list H. Do the same for the second axis `R(0,k)` **interchanging** L and H. Require every product of one element of L and one of H to be integral. These conditions are necessary and sufficient.

**Proof.** Each selected adjacent square has determinant `−p U_h V_k` by applying the straight recurrence to its row gap and then its column gap (in either direction the minor starts at 0, then the unit-gap minor). Thus after setting both first factors to one, as allowed by `E(0,0)=1`, the new determinant constraint forces the product of successive row factors to be `t/U_h`, that of successive column factors `1/(t V_k)` with *one* t. This multiplies the odd λ's by t and the odd μ's by `1/t`. The far corner must be one, giving the first test. The digits on the axes divided by two are now `t L` and `H/t`; t may be taken rational and exists exactly by the product test (at each prime take the negative of the least valuation in L). Thus both axes are positive even-digit continuants. They determine the interior uniquely from the unit-square determinant and positivity. Equivalently, all parallel lines obey the same straight recurrence, since subtracting consecutive equal determinants makes the sum of neighboring rows proportional to the center on each adjacent pair of columns. Hence this is the TILT rectangle of those digits. The final corner one at even/even closes it by TILT §1. ∎

**Collapse to one.** Keep just `0,i,n` and `0,j,m`, any strictly interior i,j. Write `u=U₀,u′=U₁,v=V₀,v′=V₁`, `q=E(i,j)`. Then the *entire* preceding test reduces to

    uv=u′v′=:W,      W|q,      e=q/W ≡ 3 mod 4.                       (2)

In particular no unspecified factor search is needed for this particular compression. Necessity follows from the far corner and the center `e` of the new one-turn rectangle (`e=4us−p` in initial-power notation). To prove sufficiency write `σ=E(i,0), τ=E(0,j), σ′=E(i,m), τ′=E(n,j)`. By TILT (1) and reversal

    σ τ = p u v + q,        σ′ τ′ = p u′ v′ + q.

Since `(σ,u)=(τ,v)=1` by the continuant determinant, `v|σ,u|τ` and likewise at the other end. Taking `t=u/v` makes the two exterior labels along each line through the selected center equal to

    ℓ₁=σ/v, ℓ₃=σ′/v′;    ℓ₂=τ/u, ℓ₄=τ′/u′;        ℓ₁ℓ₂=ℓ₃ℓ₄=p+e.

Both `ℓ₁+ℓ₃` and `ℓ₂+ℓ₄` are divisible by e. For example, putting `v₀=K(b₂,…,b_{j−1})` (use 0 if `j=1`),

    v E(i,j−1) = σ + v₀ q.

So `E(i,j−1)≡ℓ₁ mod e`; the reversed formula gives `E(i,j+1)≡ℓ₃ mod e`; their sum is a multiple of q. The other axis is identical.

If i,j are odd all four labels are even. The two indices cannot both be even, since W would be even and q odd. If i is odd, j even, then `ℓ₂,ℓ₄` are odd, so `4|ℓ₁,ℓ₃` since `4|p+e`. Halving t replaces the four labels (in subscript order) by `ℓ₁/2,2ℓ₂,ℓ₃/2,2ℓ₄`. Their halves are positive integers and their opposite sums are still divisible by e because e is odd. The middle half-digits are `(ℓ₁+ℓ₃)/(4e)` and `(ℓ₂+ℓ₄)/e`, also integers. Interchange the axes for the other case. Thus in all cases the adjusted labels are even, and each opposite sum, being even and divisible by e, is a multiple of `2e`. These give the four exterior doubled powers and, upon division of the sums by e, the two middle doubled powers: the straight recurrences or EISEN (7) verify the output. ∎

Thus on a hypothetical minimum `r>1` **every** cell with equal opposing products fails one of the last two tests of (2). In the symmetric case `n=m=2r` the full line `i+j=n` has equal opposing products; (2) there with odd indices produces a symmetric one-turn pair. This specialization cannot pay at 3361.

## 4. What to do when the selected rectangle misses

There is a conserved product. Put `A=E(n,0), B=E(0,m)` and

    AB=1+4p J,      4J=K(a₂,…,a_n) K(b₂,…,b_m).

This follows from TILT (1). It survives every compression of §3 by the far-corner condition. On the other hand **one may change the actual prime-factor allocation** without insisting on that compression. If `s²` is the largest square dividing J, a one-turn word with this J exists exactly when

    1+4pJ has a divisor ≡ −1 mod 4J/s.                               (3)

This is the classical fixed-product Type II condition: the middle powers v,t have `vt=J`, and each new corner plus one is divisible by `4 lcm(v,t)` by EISEN (7), with `J/s | lcm(v,t)`. Conversely take `v=s,t=J/s`. The complementary divisor has the same residue; dividing the two increments by `4v` for the first exterior pair, `4t` in reverse order for the second gives (7). No global supply from this reformulation is intended.

**Flat strips.** The zero-curvature case on every straight interior triple is especially explicit. All internal powers are one, so with first digits `1+X,1+Y`, X,Y positive odd,

    E(i,j)=1+iX+jY−ij L,      L=p−XY=X/m+Y/n,
    A=1+nX,     B=1+mY,       4J=nm.                                (4)

Indeed the first formula follows from both linear recurrences, the second from closure. The terminal digits are `1+mY/n,1+nX/m`. If `n=m=2r` with r **odd** then `A,B≡1+2r mod 4r`. For any divisor of either corner congruent to `−1 mod r`, (3) fires: if needed multiply it by the **other whole corner** to get `3 mod 4`. In contrast (2) is exactly the test that some complementary `i+j=2r`, i,j odd, have `j|A, i|B`: the four gaps are `i,n−i,j,m−j`, so equality and `ij|q` are equivalent to this test by the cross divisibilities in §3. Odd indices are required by the sum and (2); `e≡3 mod 4` then follows from `ℓ₁ℓ₂=p+e` in the proof of (2).

For any prime `p≡1 mod 12` admitting a flat **winding-three** word the alternatives are as follows. The middle powers on the output are not required to be even.

* `n=m=6`: either some prime factor of `36p+1` is `2 mod 3`, in which case there is a one-turn word by (3), or **all** its prime factors are `1 mod 3`, in which case none with `J=9` exists. In particular a prime `p≡4 mod 5` with this flat word is paid: 5 is available, also giving (2) since one corner has it. This need not be a factor of a label on a minimizing shuffle.
* `n=2,m=10` up to exchange: by the terminal digits `5|X`, so both corners of `20p+1` are `11 mod 20`. If (3) fails, the **entire** prime list with multiplicity, besides `1,11 mod 20`, consists of either one `3` and one `7` or `17`, or two `3` and two `17` in these residues, with no `11` in the latter case. Conversely both lists miss (3). Here at least one of the `3` occurrences is the prime 3 itself. Thus e.g. `9·7|20p+1` at such a flat word forces a one-turn return.
* `n=4,m=8` or vice versa is impossible by parity of the terminal digits in (4).

For the second assertion use the unique unit representation `3^i 11^j mod 20` with i modulo 4 and j modulo 2. In each of the two bags A,B **no subset** can have i-sum 2: it or its product with the opposite bag would be `19 mod 20`, exactly (3). Hence the only nonzero i's in either bag are at most one `+1` and one `−1`, both present or both absent as the total is zero. One bag contains 3 since `3|20p+1`. If both are active, both `+1` entries must be `3 mod 20` (not `13`, by multiplying by the actual 3), and `11` cannot occur since `3·3·11≡19`. The total of each bag forces its `−1` entry to be `17`. Conversely the first list lacks i-sum 2, and in the second the only ways to make that sum are the two `3` or the two `17`, each giving `9`. This proves the alternatives. Both failures occur together on soluble inputs: at `47881≡1 mod 840`, the two products are `20p+1=3·7·31·1471` and `36p+1=727·2371`; the listed factors are prime by trial division. Use corners `31,30891` and `727,2371` respectively, verifying (4). A different payment is Type I `4Dabc=p(a+b)+c` with `(a,b,c,D)=(1,4354,13,921)`.

The first assertion genuinely goes beyond (2). For example take `p=1790401`, `X=1321,Y=1355`, n=m=6. Neither `1+6X` nor `1+6Y` is divisible by 5; neither by 3. But `47|36p+1` and `47≡−1 mod 12`. This gives Type II with the same product, middle powers both 3, not by rescaling any of the nine odd/odd submatrices of (2). These examples need no supposition about global minimality.

## 5. Losing all the labels at one prime

**Finite method control (coverage below).** At `p=62253361 ≡121 mod 840` take the **undoubled** powers

    F=(3927,1,1,1,1,1,3964),     G=rev F.

Indeed (4) holds with `X=7853,Y=7927,L=2630`. Both `47119,47563` in `36p+1=47119·47563` are primes `1 mod 3`, so *all* same-J refits miss, not just the compressions (2). Also `20p+1=3·415022407` with the large factor prime, no `11 mod 20` divisor. By §4 this exhausts **all** degree-three pairs with internal powers one, up to exchange: in the `6,6` case the factors are forced and so are both terminal digits.

The length here is `15792=2⌈√(p+3)⌉+10`. By [EXIT §6 (11)](../z123/EXIT.md) this is the absolute lower bound at winding three, and all longer odd windings cost more. Equality at three requires every internal power to be one. The least length among one-turn pairs is **17760**, computed below. Thus the displayed pair and its exchange are all the **least-letter odd returns**, as word pairs. In particular every sequence of edits starting here through odd returns nonincreasing in total length, or through degree-three pairs retaining zero total internal excess over one, stays in this pair of orientations. Yet the **global odd winding minimum is one**. For example `a=1054,b=2461,c=37,D=6` give `4Dabc=a+b+pc`. No local property of the example premised on minimizing *winding* is claimed.

**The pair is closed even when cost increases are allowed.** In each move take an arbitrary complete-run prefix pair and, independently, a reversed suffix pair from either orientation. Allow arbitrary tape exchange and reversal of the sources (here reversal already exchanges the orientations), and independently rescale both arms by **any** admissible TILT §2 factors. Between those cuts reinsert `b=0,1,2` steps, **refitting the seam digits** as in TILT §§1,3; allow either starting depth parity. Require a positive based pair with twelve switches, i.e. the outer depths sum to `12−b`. There is no cost restriction or requirement that the selected cuts were consecutive in the old rectangle. These moves, iterated arbitrarily, never leave the two orientations.

Indeed write the exterior cut labels `a,c` and choose **either** neighbor x of a toward the beginning and **either** neighbor z of c toward the reversed beginning. The action from either end to its cut is given by §2. The following **necessary**, not asserted sufficient, tests enumerate even more possibilities than the moves:

* `b=0`: `a=c, 2a|x+z` by reversal, add no cost.
* `b=1`: `2a|c+x, 2c|a+z` by the straight recurrence, add `S(a,c)`.
* `b=2`: a middle label d divides `(a+c)/2` or `p+ac` by the straight or mixed identities and `2a|d+x, 2c|d+z`. Add `S(a,d)+S(d,c)`.

The first step's direction fixes which neighbor is used on the left, and the last fixes the right; these tests even drop the requirement of consistent tape choices. At a boundary the ghost entries of TILT §1 are `p j, p i` on the two axes by (4)'s unit powers. For an arm of depth at least two both scaling groups occur (f A/g B versus f B/g A); the script iterates every admissible scale in TILT §2, scaling the labels and their neighbors by TILT (4) and using §2's action on the scaled digits. The two-step tests iterate candidates in the combined CRT class modulo `2 lcm(a,c)` up to each tested integer.

At depth one allow the first label a to be **any** positive even integer below p (no-wrap on the output by SWITCH §1). By reversal take this case on the left; `x∈{1,p}`. With no bridge `a=c`. With one step `a|(c+x)/2`. With two, enumerate `d≡−z mod 2c` through `(p+c)/2` and take `a|(d+x)/2`. This covers every straight test. For a mixed square use the smaller of the two intermediates, `d≤√(p+ac)≤(p+c)/2` since `a≤p−1` and `c≤p−4` (checked); both orders are available. The added action is identical in either order. These tests are made with both exterior actions **as exact rationals**. Every surviving sum is `31584`, twice the length above. Hence every actual output is again length-minimizing at three, proving closure. In particular no part of this trap relies on a nonunit adjacent difference: those differences in (4) are nonzero and of magnitude below p.

**Free final refit, retaining a label only.** Now even dropping all constraints on the output length or its locations, test any one match between the following two sets of **residues modulo p**:

1. Source: a product or quotient of any two entries of the full rectangle, repetitions allowed, or any horizontal or vertical first difference (`X−jL, Y−iL`) or the mixed **second** difference `−L`. This list does **not** include the opposing-label differences `D(i,j)` of §1 as a rule. Allow inversion and either sign throughout. This includes every entry itself and every projected turn on both tapes: at the f switch i the bottom row up to the two signs is the pair of consecutive axis continuants, so `2u,2v` of SWITCH (1) are ratios up to sign; similarly after tape exchange.
2. Target: over all canonical ET tuples `a≤b,(a,b)=1`, write `h=(a+b)/c`, with

       I:   4Dab=ph+1;              II:  4Dab=p+h.

   Include all `2ka,2kb,2kc` for every divisor `k|D`, and additionally

       I:   h, 4Dac−p, 4Dbc−p;      II:  h, 4Dac−1, 4Dbc−1.

   The II list includes all non-base entries of **every** one-turn rectangle and both middle digits by EISEN (7). The I list includes the two additive shifts and the inverse shift, and all doubled Type I gap powers in [WINDSEMI (3)](../z116/WINDSEMI.md), even nonprivate. Indeed with the two gap products equal and h dividing the two sums, reduce the ratio of first coordinates to `a:b`; the coordinates are then `ka,kb` and the others `(D/k)b,(D/k)a`. The fractional powers' numerators in (3) are `(D/k)c,kc`. For the II list the exterior powers are likewise `ka,kb,(D/k)b,(D/k)a`, the middle powers `(D/k)c,kc`. To see uniqueness of the reduced ratio, take the indicated two unit denominators in I or the two p-multiples in II, whose ratio is `a:b` in these conventions. No restriction to a particular factorization of D is made.

There are **1602** source and **3965** target residues. The intersection is **empty**. In particular the listed 1602 residues are unusable for the indicated one-coordinate rule, even with arbitrary changes of everything else or free switches to Type I. This is stronger at this input than just testing the two ends of [EXIT §9](../z123/EXIT.md), or even all the individual projected turns in [SWITCH §§5–6](../z121/SWITCH.md). It does not extend the latter's infinitude assertion or EXIT's density assertion. More general combinations and changes of cost are not excluded.

**Correction and positive control (Opus B R1).** The phrase “mixed first difference” at `0524054c3` was incorrect for `−L`. Adding `D(i,j)=X−Y+(i−j)L` and allowing both signs and inverses adds **44** residues, giving **two** intersections. In particular `−D(i,i)=Y−X=74` hits `2kc` at the very least-length II tuple displayed above (`k=1`) and also `2ka` at the Type I tuple `(37,533312,171,2460)` (`k=1`). Its inverse `9253878 mod p` hits `2kb` on that same Type I tuple at `k=2460`. The match to `2c` is a label on a refit of the same tuple, not a claim that the `k=2` minimizing realization itself has that label. These are matches, not a supply rule for the required partners.

**Replay.** Exact C and Python integers, with coverage in §0. Neither the exploration of the near-square family nor the choice of this input is a frequency claim. Run [C](../../scripts/z126_diamond.c) then [checks](../../scripts/z126_diamond.py):

```sh
(ulimit -v 680000; d=$(mktemp -d) &&
 timeout 15 cc -O3 -Wall -Wextra -Werror -std=c11 scripts/z126_diamond.c -o "$d/enum" &&
 timeout 120 "$d/enum" > "$d/rows" &&
 timeout 15 uv run --offline --no-project python -B scripts/z126_diamond.py < "$d/rows")
```

In I the sorted unit denominators are `Dac,Dbc`, and the third is `pDab`. Thus `p/4<Dac≤3p/4`; for given a,c,D the only possible b is `(pa+c)/(4Dac−p)`. In II the unit denominator is `Dab`, and the others `pDac,pDbc`. Here `p≥4Dab−a−b≥4Da²−2a`, so iterate a,D and `p/(4Da)<b≤(p+a)/(4Da−1)` with `a≤b`. Each canonical `a:b` fixes D and c by the denominators. These are the standard prime ET forms; no claims about exhausting composite-denominator solutions. The C program enumerates these lists; the Python script checks every equation and rational solution by cross multiplication and enumerates all k. The total length on a one-turn pair is `(k+D/k)(a+b+c)` by the powers above; the minimum occurs for example at the displayed II tuple with `k=2`. The replay output is

```text
bridge length, necessary hits, cost: 0 98 31584
bridge length, necessary hits, cost: 1 84 31584
bridge length, necessary hits, cost: 2 140 31584
distinct labels, projective products/ratios: 28 1570
canonical tuples: Counter({'I': 225, 'II': 100})
least length, a,b,c,D,k: (17760, 1054, 2461, 37, 6, 2)
source, target, intersection: 1602 3965 0
added flip residues, new intersection: 44 [74, 9253878]
```

## 6. R1 gap

The preserved corner product is a severe restriction: even allowing all reallocations at that product, (3) is still tied to the word. Conversely the action (1) can test changes of that product without any feasibility-of-retiming hypothesis, but it does not force any such change. An eight-switch improvement by §3 would suffice on a hypothetical global minimum, not necessarily through the middle and not necessarily directly to one. A concrete next test at three is to leave the class closed in §5 by allowing **three-step bridges** after both content changes, then try (2) or (3) on the *new* product. To make this noncircular require both exterior depths ≥3 and do not start from a paid pair. The two-step closure proof would then need an interior pair, not just a single divisor. The example in §5 demands that a successful sequence through degree three actually increase the cost or introduce a new source; on that example no argument relying on direct descent from the least length or a universal retention of one of the **original 1602** residues can work. At prescribed p I cannot force a refit on the minimum-winding family that produces the new divisors, or exclude a singleton family failing all these tests.

## 7. R2: a fixed product never fills a genuine crossing

Here the cost is **odd winding**, with no control of total length. Compare TIES §1 (`092b7292a`), which excludes one symmetry orbit. We exclude **one J**, including arbitrary allocations of both the diagonal and off-diagonal factors, by a different argument.

At any same-sheet meeting of two global odd minimizers, write the word pairs as `I V, K W` and recombine into `I W, K V`. This includes equal formal charts with the sheet test of [SPLICE §1](../z120/SPLICE.md): the two winding changes are opposite and even by its (1), so both outputs are odd, positive and still at the minimum. Call the crossing **genuine** if `I≠K` and `V≠W` as word pairs. This includes two shifted cuts on one return (`I V=K W`); the final parity step below rules out a common product even then. At a genuine crossing **at least two values of J occur** among the four. In particular if the inputs have the same J, at least one of the outputs changes it. This applies at arbitrary depths, not just at a pair of run boundaries.

**Proof.** Write `X,T,U,Q` for the f matrices of `I V, K V, I W, K W` respectively, each with its overall sign chosen to have positive entries. Such lifts exist by the even continuants ([EISEN §6](../z114/EISEN.md)), and each is identity mod 2. Equality projectively of f matrices of two returns gives equal f words by freeness, and then equal g words by the paired equation. Thus `X≠T, X≠U` by cancellation. We have

    L = T X⁻¹ = [u,v; w,z],     L U = ±Q.

Suppose all four have common diagonal product `N=1+4pJ`; these are the two corners by §4 up to order. The off-diagonal product is `N−1`. For any such matrix `Y=[a,b;c,d]`, `m(Y)=ab` determines Y: a divides N and b divides `N−1`, which are coprime. Also `v,w` are both nonzero, since v zero would give proportional primitive first rows of T and X, hence identical first rows, which with the common N forces T=X. Similarly w zero would force T=X by their second rows.

If LY still has diagonal product N, expansion of `(ua+vc)(wb+zd)=ad` gives

    u w m² + v w (2N−1) m + v z N(N−1) = 0.

Two different m's, those of X and U, must solve this, so `u≠0` and `u(m(X)+m(U))=−v(2N−1)`. Write `X=[a,b;c,d]`, `T=[e,f;g,h]`, `U=[A,B;C,D]`. Then

    (LU)₁₁ B = u A B + v(N−1) = −u a b − v N     = −a f,
    (LU)₁₂ A = u A B + v N     = −u a b − v(N−1) = −b e.

Once more separate the factors from N and `N−1`. Hence `Q₁₁=a, Q₁₂=b, B=f, A=e`, i.e. `Q=X, U=T`. This would give `L²=−I`. But L has odd diagonal and even off-diagonals, so each diagonal entry of its square is 1 mod 4. ∎

Thus among all odd-winding minimizers with **one** chosen J, any genuine crossing forces an exit from that fiber at the **same** minimum. This does not claim that the exit lowers J. The next two tests give a direction.

## 8. Exchangeable cuts: the exact product difference

Symbols `A,B,D,d,E,S,U,V` are local to each of §§8 and 9; in particular §8's label d becomes a deleted-first continuant in §9. J remains the scalar of §4, not the exchange matrix `J₀`.

Take a positive return and a cut strictly inside both axes, of **even** depth. The complete left lists have continuants `A,B` and deleted-first continuants `U,V` respectively; the right lists read backwards have `C,D` and deleted-first `R,S`. The one free seam digit on each tape is on neither list. Thus

    d=AB−pUV=CD−pRS.

With x,y the two earlier neighbors of d, keeping the left lists and exchanging the two right lists is feasible with refitted seam digits iff `x≡y mod 2d`: apply [TILT (3)](../z124/TILT.md), since the indices have matching parities. It preserves winding. With primes on symbols denoting the exchanged output, the answer for §4's J is

    4(J−J′) = ((AU−BV)/d) ((DS−CR)/d).                              (5)

**Both factors are integers.** Each vanishes exactly for two identical lists on its own side. Consequently, unless one side already has identical tapes, orienting the two sides by this test gives a strict improvement in one direction. The two orientations cost exactly the same total length too: the two seam digits have unchanged sum. No hypothesis about achieving an actual overlapping pair of tiles is needed.

For the proof put `A₋,U₋` for the f continuants one step earlier, using zero for the deleted-first continuant of the empty prefix. The continuant determinant gives `A₋ U−A U₋=1`, hence

    Ax−A₋ d=pV,      Ux−U₋ d=B,      Vy−V₋ d=A.

In particular `BV≡AU mod d`. If equality holds over the integers then `(x−y)/d=U₋/U−V₋/V`. The left side is an even integer and both right fractions lie in `[0,1)` and are reduced. Thus `U=V`, so `A=B`. The two lists are identical by uniqueness of the negative continued fraction `A/U` (successive ceilings, all digits at least two). Apply the reversed argument to the right lists.

For the first corner, let X be the corresponding earlier neighbor from the right, and `R₋` the preceding deleted-first continuant on that side. The first seam digit is `(x+X)/d`. Expanding the first axis through its penultimate digit, using the reversed identity `R X−R₋ d=D`, gives

    E(n,0) = (A(x+X)/d−A₋) R − A R₋ = (AD+pVR)/d.

The other corner is `(BC+pUS)/d`. Exchange `C,D` and `R,S`, multiply and subtract to get (5). ∎

**An unconditional split given an opposite-portal cut.** If `d=1` at odd, odd indices, exchange is automatic. Identical tapes on either side would give `1=A²−pU²` with A even and U odd, impossible mod 4. Thus the product always changes. This is the opposite portal, not an internal O return. In particular the least-J representative at the unrestricted odd minimum must use the strictly smaller ordering at every such cut.

**Example of supply at three.** The hypotheses here come from MIN §3 (`6e991fc9f`); here is a direct construction and the extra product conclusion. Suppose p is `1 mod 8`, has a K4 representation `p=K(a,b,c,e)` in **doubled** digits, and has `q|p+16`, `q≡5 mod 8`. Set `w=(p+16)/q`, also `5 mod 8`. Take the following two pairs of exterior lists, again all digits doubled:

    f list (K(b,c,e)),                     g list (a,b,c),
    f list (2,2,2,(q+3)/4,(w+3)/4,2,2),   g list ((w+3p)/4).

The first has label 1 by `K(b,c,e)K(a,b,c)−pK(b,c)=1`. On the second take three f steps, f, g, then three f. Immediately before the middle two the data are `d=4,x=3,y=3p`. The middle two give labels `q,4` with final neighbors `w,q`; the last three give `3,2,1` by the straight recurrence. Thus both pairs have label 1 at odd, odd indices. Write their respective final neighbors as `(x,y),(X,Y)`. Append the second pair reversed, inserting seam digits `x+X,y+Y` (or `x+Y,y+X` when also exchanging the second pair). Either join gives winding `(4+8)/4=3`. By (5) the two products differ. Hence **either Type II already holds or there are at least two distinct corner products on the unrestricted minimum** under these arithmetic hypotheses. This does not assume K4 at all primes. In particular q can be 5 at `p≡4 mod 5`.

**Check (Opus C F6).** At `p=257`, `(a,b,c,e)=(2,2,4,26)`, `q=13`, `w=21`, the joins in doubled digits are

    (180,12,2,2,6,4,2,2,2) ; (2,2,4,222,198)             J=662704,
    (180,206,198) ; (2,2,4,28,2,2,6,4,2,2,2)             J=1471149.

Both values follow by §4's omitted-end continuants.

## 9. Two competing early moves force a strict drop

In §9 use **undoubled powers** in the words; K of a list of powers means the continuant of the corresponding doubled digits. Write

    F=(u,v,a,…),     G=(S,t,…),     E=4uS−p,   q=4uv−1,   z=Ev−S=qS−pv.

Thus `E,q,2z` are the positive labels at `(1,1),(2,0),(2,1)` respectively. We use H and T of TIES §2 (`092b7292a`), rechecking the moves and the necessary price here. They are at the **same** end. Exchange tapes if needed so that the T test `x|uv` is on the f tape. The tests are:

* **T:** `x=pv mod q` in `[1,q−1]` divides `uv`. Here `p∤q` by TILT §1 and `(v,q)=1`.
* **H:** a different factorization `uS=U s` with `U≡u mod E`.

**Strict alternative.** If both tests pass, then **for each H solution U**, at least one of that H move and the T move gives **strictly smaller J at the same winding**. This works at *any* winding, also with the ends reversed. In particular at the minimum of J over **all** odd winding minimizers the two tests cannot both pass. No uniqueness of that minimum is assumed. The shorter-in-J move may increase total length.

**Price and moves.** Use the remaining lists after the cut `(2,1)` omitting the terminal A on each tape. Write `C,D` for their K's and `c,d` for the deleted-first K's (empty list has values `1,0`). Put `α=c/C, β=d/D`, both in `[0,1)`. Expand the final label one by the two recurrences from this cut:

    2z = E α + q β − 2u α β + 1/(CD).                               (6)

Given T, set `k=uv/x`, `ℓ=(z+x)/q`, `h=(p−4ux)/q`. These are integers by the test and `4uv≡1 mod q`; `k,ℓ>0`. Thus `2z≥2q−2uv>q`. If `E≤2u`, (6) gives `2z≤q−(q−2u)/D+1/(CD)≤q` since `q−2u≥1`. Hence `E>2u`, and

    2z < E+q−2u,

because the gap is `(E−2u)(1−α)+(q−2u)(1−β)+2u(1−α)(1−β)−1/(CD)>0`. We have `S=x+vh+ℓ`, `E=h+4uℓ`. Consequently `h>(2ℓ−1)(q−2u)−2x≥−1`; `h≡3 mod 4` gives `h>0`.

With H also present we necessarily have `U>u`, since `E>2u`. Write `U=u+jE, S=s+iE` with `i,j>0`, `iu=js` (integrality follows by cancelling u mod E, since `gcd(u,E)=1` by the unit first label). Then `z=(v−i)E−s>0`. The moves in powers are

    H:  (U,v−i,a,…) ; (s,t+j,…),
    T:  (u+kh+a,…)  ; (x,k,ℓ,t,…).

To verify, at H the prefixes `(u,i);(S)` and `(U);(s,j)` have equal relative charts `(J₀ g J₀)⁻¹ diag(p,1) f` for the prefix matrices f,g, with `J₀=[0,1;1,0]`. Both are `[−E,−2s;2u,1−4iu]` by multiplication. Keep the continuation. At T apply the same identity with `(i,S,E,s,j)` there replaced by `(v,x+vh,h,x,k)`; the remaining powers start A on each tape. Thus the outputs satisfy the paired equation and are positive. T cannot leave f pure A since the paired g matrix would be an upper shear, impossible for a word starting and ending A with a B-run (so a passing T forces `n≥4` f switches). Consequently H keeps both switch counts, T moves two switches to g; both have the original winding.

**Product calculation.** Write `J_in` for the initial scalar J here, `J_H,J_T` for the outputs. By the omitted-first and omitted-last formula of §4,

    4J_in = (2v C−c)D,
    4J_H = (2(v−i)C−c)(D+2j d),
    4J_T = c ((4kℓ−1)D−2k d).

If neither lowers J, subtraction forces both

    s/u = i/j ≤ β(2(v−i)−α),       x/u = v/k ≤ α(2ℓ−β).

The sum on the right is strictly less than `2(v−i+ℓ−1)` by `v−i,ℓ≥1` and `(1−α)(1−β)>0`. But

    s+x = (v−i)E + ℓ q − 2z
        > (v−i−1)E + (ℓ−1)q + 2u ≥ 2u(v−i+ℓ−1),

a contradiction. ∎

For a check on the direction, use the TIES example at `9627601` with powers `(16,49,1,1,133989);(150480,1,1,1,1,1,2,7,18)`. Direct continuants give `E=3119, q=3135, z=2351, i=48, j=k=ℓ=1, s=768, x=784, h=3055`; both moves lower J, from `18980` to `698,171` respectively (replay: Opus D appendix, `chk.py` and `t4.py`). This is an illustration, **not** an assumption that this input minimizes winding.

## 10. R2 gap

The tests above do not need an unproved supply of three-step bridges; I did not obtain such a supply. Even when all the words at an odd minimum are allowed, I cannot force a same-sheet crossing with both parts distinct, nor make a changed product pass (3). At a putative minimum three one may now minimize J: no simultaneous H,T can be active at either end of that representative, and at every exchangeable cut the lower ordering must already be in use. Neither restriction excludes isolated words. In particular §8's supplied pair under K4 and the divisor condition may have two different *unpaid* products. An argument relating divisor classes across different products, or a switch to an actual Type I partner, is still needed.
