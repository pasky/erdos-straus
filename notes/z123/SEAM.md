# SEAM — changing the Fricke midpoint inside the path

## §0

Result: The contact `a+d=±(c−b)` changes a negative midpoint to its dyadic mate while keeping the prefix, with a two-division test for all alternating terminal contacts at mixed B,A approaches (§5) and a strict decrease to one on a family (§3).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5 and [THREE](../z122/THREE.md) §8 for the graph, winding and fixed cells, [SWITCH](../z121/SWITCH.md) §§1–2 for the private I gap interpretation, Dirichlet for the fixed-E progression alone. Minimum three at 3361 also rel. the `II₁` miss in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12; uniqueness of the input word pair there is the separate [VERIFY](VERIFY.md) §4 computation (`f12dfa0b8`), also independently replayed in the review below. Numerical example identities in §§3–5 CERTIFIED by direct substitution ([script](../../scripts/z123_seam.py)); review coverage below.

Scope: A transformation with an explicit contact and price test, not a way to force the contact with favorable price on a minimizing path at arbitrary p. At 3361 neither the input nor seam output passes the private-I turn test; an auxiliary test finds a **different** shortest pair at the new center passing SWITCH §2 I (signed axes, not a directed traversal). Not an iteration to one. No ES or eventual ES claim.

Review: cross-model [Opus](../../data/z123/xreview/REVIEW_SEAM_OPUS.md) at `0fc728065`, ACCEPT-WITH-FIXES on `64e1ddcab` and `a4de1562a` (final verdict on the latter; R1–R4 addressed here). Read §§1–5, replayed both script pins, independently checked contact transformations, §3 algebra and selected minima, the 3361 minima, turns and payment, and §5 on over 100,000 mixed word pairs in the review's finite ranges. No re-audit of the upstream graph, midpoint or `II₁`-miss proofs or the comparisons to other lanes. No Lean check.

Triage: NULL

STATUS delta: none

| Screen | Where used |
|---|---|
| F1 odd squares | A doubled negative cell requires an odd return, hence a negative sheet by EISEN (5); at squares the Jacobi sheet character is trivial. The contact identity alone has no such force. |
| F2 numerator 8 | Two width-two shears give 4. In §3 the output multiplier is one, not the even multiplier for the 8-Type-II decoder. No transfer at 241; 131 outside the prime class. |
| F3 composite zeros | The physical graph uses the prime-level private/common slit classification, the field of row labels and the two boundary trees. No positive inference from an odd word alone at 4545. |
| F4 restricted | §3 works at the ★ zero 577. This symmetric lowering to one cannot be universal: e.g. 13,37,97,181,193,3361 miss `II₁`. §4 changes the center then **leaves** the symmetric family via I. |

**Screen.** One prime throughout, no average or character-to-class inference. The mark at the changed center still needs an exact moving divisor if supplied via §4. No bounded-trace replacement is claimed universal (MINWIND §9); a variable contact may involve a whole tail. Compare [CRTWIND](../z115/CRTWIND.md) §§7–8,12–13 for the dyadic swap of *forms* and the missing marks even with unrestricted packet connectivity. Compare the independent [REDUCE](REDUCE.md) §1 and [FREEFORM](FREEFORM.md) §§1–2 for the quarter-turn and longer-string estimates. Compare also [EXIT](EXIT.md) §§1–2 at `aabfde090` for the independently obtained switch/repeat rotation on paths and the cost at the opposite portal. Here we retain a supplied prefix from O and change the terminal strings **on both tapes** at a fixed open cell. Applying the same rotation to the entire path would change O.

## 1. A contact in the interior

Take a prime `p≡1 (8)`. Use the original relative chart `N=Y⁻¹ D X` with

    A=[1,0;2,1],   B=[1,−2;0,1],   D=diag(p,1),   E₀=[0,1;1,0].

The two positive lists are X and `G=E₀ Y E₀`, called f and g, so a g letter A uses `B⁻¹` in Y, a g letter B uses `A⁻¹`. We use the undeleted directed dual, start O with chart D, and actual cuts: the standard open ideal quadrangle Q on `0,1,∞,−1` meets `N Q`. Matrices in this proof may be projective; the canonical determinant-p lifts have both diagonals `1 mod 4`. A directed pair from one such cell to another exists with given positive strings F,L if the charts obey

    N_end = (E₀ L E₀)⁻¹ N_start F.

Indeed start with an actual lift of the first chart. In those two tile trees the final tiles are prescribed, and overlap by the second chart. A generic geodesic between the two cells reads exactly the reduced itineraries, hence is directed and crosses no common slit. This also realizes successively ordered intermediate overlapping cuts. These are the realization and equality rules of MINWIND §5, EISEN §§8,10; the empty string on either tape is allowed.

Define

    H=[1,1;1,−1],     S=[0,−1;1,0],
    τ(N)=p E₀ N⁻¹ E₀,      T_{i,j}(N)=τ(S^j H N H⁻¹ S^i),

where i,j are bits. H on the upper half-plane acts by the anti-Möbius map; H and S permute Q. Tape exchange τ also preserves overlap (E₀ preserves Q with the anti-Möbius convention). On a positive word W put `c_k(W)` equal to W with the first letter exchanged A↔B iff `k=1`, the second exchanged iff `k=0`, and so on alternately. The positions are individual letters, not runs.

**Tail rule.** From a physical contact `N=[a,b;c,d]` of either indicated sign, use the following bits:

    a+d= c−b:     (i,j)=(1,0);
    a+d= b−c:     (i,j)=(0,1).                                      (1)

Keeping everything up to N, replace any directed piece with f,g words F,L by

    c_j(L),    c_{1−i}(F).                                          (2)

Its new endpoint is `T_{i+|F|,j+|L|}(N_end)` modulo two in the indices. Every actual intermediate cell remains an actual cell under the corresponding transformation. In particular this is a replacement **with both endpoints kept** if the last chart is another (1) with the resulting bits. Independently of such a second contact, (2) replaces each internal switch on a tape by a repetition and each repetition by a switch, exchanging the tapes.

*Proof.* Direct multiplication gives `T_{i,j}(N)=N` at (1), projectively. On the first branch `S^0 H N H⁻¹ S` has entries `[a,−c;−b,d]`; on the second use the negative of that matrix. Also, projectively,

    H A H⁻¹=B S,       H B H⁻¹=A S,
    H A⁻¹ H⁻¹=A⁻¹ S,   H B⁻¹ H⁻¹=B⁻¹ S.

Commuting S to the right exchanges A,B and likewise their inverses. Thus before τ each f step `N→N A` or `N→N B` has the transformed positive letter with toggle `1−i`, changing bit i. Each g step uses toggle j and changes bit j. Then τ exchanges the **normalized** tapes. This proves the formulas. Integrality of all new charts follows from the initial contact and these integral transitions, not from H being integral-unimodular. They all overlap by the isometries of Q, so the step-by-step realization follows from the rule above. In particular a common slit cannot silently enter the replacement. This is path-dependent; it asserts no new automorphism of the six-cusp overlay of [UNWIND](../z120/UNWIND.md) §6. ∎

**Supply without any known payment.** On the first branch (1) gives

    (d−b)(c+d)=p+2d².                                                (3)

Conversely suppose `r s=p+2d²` with positive odd r,s,d and `3d<r+s`, `d<min(r,s)`. Use `b=d−r`, `c=s−d`, `a=r+s−3d`. The determinant is p, and after simultaneous sign choice the diagonals are 1 mod 4. This is a true cell: the images of 0 and ∞ are of opposite signs so the open image diagonal crosses the imaginary axis. As in THREE §8 choose an f tile X whose bottom row spans the row line modulo p, possible since the shears generate mod p. Then `Y=D X N⁻¹` is integral by that row line, determinant one and in the level-two lift. Strong connectivity gives a directed path to this cell. The other branch follows by tape exchange. At d=1 the contact is in the actual initial fan itself:

    r=2s₀+1,  s=2u+1,       X=A^u,    G=A^s₀.

Thus at every hard prime the split `p+2=3·((p+2)/3)` works, in either order. These claims supply actual contacts and allow arbitrary subsequent destinations by connectivity, **not** short paths through them. The 3361 contact in §4 is not obtained with d=1.

## 2. A new midpoint with a price, not a reversed loan

Write the terminal negative fixed cell and its negative chart as in THREE §8:

    M=[−U,z;z,−K],   U,K≡3 mod 4,    0<|z|<min(U,K),   UK−z²=p.

Every directed path J from O to M doubles by Fricke reversal to a symmetric odd return `J J*`; `r_M` is the minimum doubled cost **at this prescribed cell**. The minimum r over ordinary odd returns and the minimum `r_sym` over all symmetric odd returns obey `r≤r_sym≤r_M`. We do not assume any equality. For nonempty half words F,L starting A, write

    R(F,L)=(sw(F)+sw(L)+[last(F)≠last(L)])/2.                        (4)

This is the doubled winding by THREE §8 and EISEN (6), since the first full word is F followed by reverse L and the second is its reverse. Both halves are nonempty on each tape by THREE §8.

Suppose J has prefix words X,G ending at (1), and tails F,L. The bits at M after transformation are equal: `H M H⁻¹` is integral and identity mod 2, whereas unequal bits would give the nonidentity transposition mod 2, impossible for the transformed chart. As the bits at (1) differ, the two tails to M have **odd total length**. Thus the new center M′ is obtained by applying τ, and optionally conjugating by S, to

    H M H⁻¹ = [−(U+K)/2+z,(K−U)/2; (K−U)/2,−(U+K)/2−z].              (5)

These are still negative fixed cells. The diagonal magnitudes strictly exceed `|K−U|/2`; `U=K` would force `U=(p+1)/2≡1 mod 4`. The diagonal entries in (5) are `1 mod 4`: when `z≡0 mod 4` use `K≡U mod 8`, otherwise `K≡U+4 mod 8` from the determinant. Thus no accidental choice of the positive lift is involved.

The **exact** new winding is

    R(X c_j(L),G c_{1−i}(F)).                                      (6)

For instance with both tails nonempty their internal switch sum changes from t to `|F|+|L|−2−t`; keep the two prefix joins and the midpoint join in (4) when comparing prices. This provides a strict drop to another prescribed minimum whenever J was minimizing and (6) is smaller. One can also just double the new pair without knowing minimality. The unit price in this symmetric sector is `II₁`, i.e. Type II with multiplier one (THREE §8), **not** ordinary Type II in general. An equal price may still change the set of available approaches, as in §4.

## 3. Actual lowering to one, including away from small dyadic diagonals

Let `l≥5`, `l≡1 (4)`, `E≥3`, `E≡3 (4)`. Suppose

    p=(2l−1)E²+4l E−4

is prime. It is 1 mod 8. Put `v=((2l−1)E+1)/4`, `s=(v+l)E−1`. Take the following approach, specified without any input based return of winding one:

    f: A B^v,       g: A^s followed by the alternating string of l letters starting A.

Cut immediately before the final alternating string (inside the first g run). The chart there is

    N=[−E, 2−2lE; 2,−(2l−1)E],

a contact of the second kind. It overlaps by opposite signs at the images of 0,∞. The endpoint and its transform are

    M=[−l(E+2)−2, (l−1)E+2l; (l−1)E+2l,−l(E+2)+2],
    M′=[−E,2;2,−(2l−1)E−4l].

Indeed (2) replaces the alternating g tail by `B^l` on f, giving M′ by multiplication. The final bits are both zero so `M′=τ(H M H⁻¹)`; inversion gives the displayed M. Both endpoints satisfy §2's strict inequalities. Hence the words and the contact are physical. Formula (4) gives `(l+1)/2` before and one after. The new full words have lists `(1,v+l,s)` and their reverse, paying by `p=4s−(1+s)/(v+l)`.

In fact `r_M>1`. Here is a short check independent of length enumeration. At a putative unit price take the two full three-run lists `(u,t,w),(w,t,u)`. The terminal f and g letters at M are A,A or B,B or mixed. For A,A one prefix is pure A and the other has all three runs. If g is pure, the bottom row of M is that of `A^u B^t A^h`, giving `K=4ut−1` and `z=2u−2hK`, impossible since `h≥1` and `|z|<K`. For pure f interchange the tapes, negating z. For B,B write the prefixes `(u,i),(w,j)` with `i+j=t`; multiplying gives `4uw=p+U`, `2u=2jU+z`, `2w=2iU−z`. Then `K=(4uw−U+z²)/U≥4U−1` by `i,j≥1`, whereas `K<U`. In the mixed case the lists are `(u,t),(w)` up to exchange. Thus `2u=|z|, K=4ut−1`, which requires `2|z|` to divide `K+1`. Here `2|z|>K+1` since `l≥5,E≥3`. This proves the exclusion (compare [REDUCE](REDUCE.md) §2). At `l=5` the input is therefore shortest and `r_M=3→r_M′=1`. This gives `p=577` at `E=7`, and `p=121321≡361 (840)` at `E=115`; the new smaller diagonal E scales as `√p` on this slice. No infinitude claim for the quadratic slice. For fixed `E=115`, `l≡5 (420)` gives infinitely many primes by Dirichlet: the progression starts at the prime 121321, coprime to the step `420·2E(E+2)`. At these inputs the supplied price need not be shortest, but the strict minimum inequality holds by the same exclusion. This progression is already soluble by the fixed exterior parameter 1 and fixed offset E in the explicit tuple; this is a transfer example, not new coverage.

## 4. Changing the center at 3361, then testing a different shortest pair

Take `p=3361` and use lists starting A. The approach

    X=(872,1,1,1),       G=(1,7,5),      M=[−103,48;48,−55]

has doubled price three. At the cut `(872),(1,7,1)` its matrix is

    N=[−59,52;−34,−27],   a+d=c−b.

This is an actual contact by the opposite signs at 0,∞. The tails `BAB,AAAA` change to `ABAB,BBB`. Thus the new lists and center are

    X′=(873,1,1,1),      G′=(1,7,1,3),   M′=[−31,24;24,−127].

Both costs are three and both minimal by the `II₁` miss. In fact the first center has only one shortest word pair by VERIFY §4. No freely surviving shortest half loan from it is presumed. The seam output `(X′,G′)` has **no** turn passing the private-I test either. The next step is a separate arithmetic search for a different pair at M′, not an exit supplied by the seam alone.

Here is the arithmetic test at a new center `M′=[−U,z;z,−K]` with `z>0`. In the mixed branch ending B,A, try terminal lengths `i,j` and three internal unit powers:

    F=(u,1,1,i),    L=(s,1,j).

Use the least possible j, `j=⌊U/(2z)⌋+1`, and set

    b=2jz−U,     u=(b+1−z/2)/3,     s=(b+3p)/(12u−4).

Indeed the top-left entry before the final B and A powers must be b, and multiplication gives it as `(12u−4)s−3p`; the bottom left is `2(b−3u+1)=z`. Thus `2jz>U` in this shape since `b=z/2+3u−1>0` in every successful test. Compute the bottom-right entry a of this shorter matrix and set `i=(K+a)/(2z)`. Require positive integers throughout the lists. Then restoring the terminal powers fixes the two diagonals and bottom left, hence the matrix by determinant; only the endpoint, not the simultaneous cut before both powers, needs to overlap. This is a conditional test, not a claim that the displayed divisions succeed generally.

Here `j=1,b=17,u=2,s=505,a=689,i=17`, giving a **different** shortest pair at M′ by (4). At the original center the same test instead needs `s=10172/260` from `b=89,u=22`, nonintegral. The new g turn `u₀=505` gives `v₀=198` from `4u₀v₀≡1 (mod p)` and `e=(4u₀v₀−1)/p=119`. To switch use SWITCH §2 I: among divisors r of `u₀v₀` satisfying `r≡−u₀ mod e`, take `r=90`, with companion `1111`. All four are positive and below `p/2`, giving the actual signed axes there, **not** a forward traversal of both gaps. With gcd 5 the parameters are `a₀=101,b₀=18,c₀=1,m=55`, giving

    4/3361 = 1/336066390 + 1/5555 + 1/990.

For comparison none of the six turns on the original symmetric path supports the private I test, even permitting a new partner. Up to absolute centered signs and exchange of the coordinates, they are

    (872,741), (1394,742), (1393,1435), (244,1436), (249,847), (1,840).

Reversal and tape exchange give the same list. The corresponding list on the seam output is `(873,821), (1105,822), (1106,1192), (248,1196), (249,847), (1,840)`; neither order works at any of these turns. The following replay checks the numerical examples in §§3–5, including both negative turn tests here. It does not search the graph, establish uniqueness, or machine-check the §3 unit exclusion or the §5 theorem.

```
ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z123_seam.py
```

**Gap.** The contact gives a route from the *same* prefix to a different negative fixed cell. It need not occur at all on a prescribed shortest path, or leave enough alternating letters there to lower the price. Even if it does, (5) alone cycles among dyadic mates up to signs and swaps. §4 uses an extra inexpensive approach at the second center and an actual divisor; neither that approach nor a payable divisor at one of its turns is forced. No conclusion about the unrestricted minima in general follows.

## 5. R2: two divisions detect all alternating terminal contacts

Now let J from O to M have **mixed** final letters, f ending B and g ending A. This forces `z>0`: for the terminal ratios `t,w>1` below, `w=(Ut−z)/(zt−K)` would be negative at `z≤0`. Tape exchange handles the opposite orientation by negating z. Write

    A₀=U−z,   B₀=K−z,   2Q₀=A₀+B₀,   h=(B₀−A₀)/2,   P₀=Q₀+2z.

Thus `p=2Q₀ z+A₀ B₀=P₀ Q₀−h²`, `|h|<Q₀`, `Q₀≡3 mod 4` by §2. Let M₁,M₂ count the **letters** in the longest alternating suffix of the f,g words, respectively. Test

    (2M₁ Q₀+A₀) | p+2Q₀²      or      (2M₂ Q₀+B₀) | p+2Q₀².            (7)

**Theorem.** A passing division determines a pair `m,n≥0` from

    (2m Q₀+A₀)(2n Q₀+B₀)=p+2Q₀²,                                  (8)

putting `m=M₁` or `n=M₂` respectively. The other length is automatically integral and **strictly below** its own maximum. These pairs give exactly all contacts (1) on an actual retiming such that the two remaining strings to M are alternating, allowing one empty. All use the second sign. The change eliminates exactly

    (m+n−1)/2                                                     (9)

units of doubled winding, and `m+n≡1 (4)`. In particular at `m+n>1` this is a strict descent even at a shortest approach (the mate then has strictly smaller minimum). A test uses the supplied positive approach and one small expression on it, not any other positive or signed donor. Neither division is asserted to pass generally.

**Terminal fractions.** Let X,Y be the matrices at the end of J, in the original charts. Set

    t=−X₁₂/X₁₁,   w=Y₁₂/Y₁₁,   s=1/(t−1),   v=1/(w−1).

Both t,w exceed one. In fact t is the negative continued fraction of the doubled f powers in reverse, excluding the initial A power; w uses the doubled g powers in reverse **including** the initial power. This follows by right multiplication (B subtracts twice its power from the first-row ratio, A acts by adding to its reciprocal, and Y uses the negative powers in exchanged order). From `D X=Y M` we have `(zt−K)(zw−U)=p`, or

    (2Q₀ s+A₀)(2Q₀ v+B₀)=p.                                      (10)

These are the terminal ratios underlying the near-corner bound of REDUCE §2 (there up to tape exchange). Here we need the fractional parts as well:

    M₁−1 ≤ s < M₁−1/2,       M₂−1 ≤ v < M₂−1/2,                     (11)

except that `v=M₂` when the entire g word has unit runs. Indeed each leading digit 2 of the reversed fraction adds one to `1/(CF−1)`, counting the empty remaining list as zero, and a leading digit ≥4 leaves this quantity strictly between zero and one half. A maximal alternating suffix includes one letter of the first nonunit run encountered; f can always include one letter of its initial A. This proves (11).

**Arithmetic.** A division in (7) gives the other factor in its required class mod `2Q₀` since `p≡A₀ B₀ mod 2Q₀` and both entries are units there (odd, and any common divisor with `Q₀` divides p while `Q₀<p`). A positive number in that class has nonnegative index. In (8) the indices have opposite parity, since

    z+Q₀=m B₀+n A₀+2mn Q₀.

In any (8) exactly one index exceeds its real counterpart s,v, and the other is strictly smaller. At least one exceeds by (10); any positive excess over s or v is **greater than 1/2** by (11). If `m>s` then

    n−v = [Q₀−(m−s)(2Q₀ v+B₀)]/(2m Q₀+A₀).

This is strictly below 1/2 as `m≥1`; equality `n=v` would require v a positive integer and the numerator strictly negative. The symmetric argument applies if `n>v`. In the range `m≤M₁,n≤M₂`, the exceeding side is therefore exactly at its maximum and the other side is strictly below its own. Conversely if `m=M₁` in (8), it exceeds s, so `n<v≤M₂`. If `n=M₂` then either it exceeds v and `m<s<M₁`, or it equals v, just excluded. Thus (7) finds exactly the in-range pairs.

**Geometry, including the cut before the two tails.** Back off alternating lengths m,n with opposite parity. Temporarily assume only that these fit on the words, not that this simultaneous cut overlaps. Let F,L denote the tails. For a contact of sign ε (`+1` first sign, `−1` second) the new strings (2) are pure powers of the same letter when nonempty: F,L both start B if m odd, both start A if m even. Here and below a statement about the first letter ignores an empty word. At final bits `(1,1)` they become A powers and the new center is

    M₀=[−P₀,h;h,−Q₀].

At bits `(0,0)` they become B powers and simultaneous conjugation by S gives A powers and the same M₀. Conjugation by S preserves both contact equations. Write `N₀` for the transformed cut, also conjugating in the latter case. Backing off the pure powers gives

    N₀=B^(−m) M₀ A^(−n)
      =[4mn Q₀−P₀+2(m−n)h, h−2m Q₀; h+2n Q₀, −Q₀].

Consequently its contact equation is

    ((2m−ε)Q₀−h)((2n−ε)Q₀+h)=p+2Q₀².                               (12)

For ε positive an empty tail gives one negative factor. With both nonempty each factor is at most the corresponding one in (10), by (11) and `A₀=Q₀−h, B₀=Q₀+h`. Thus only ε negative is possible, precisely (8). This proves necessity; opposite parity was already forced by the bits at M.

Conversely take any pair from (7). The preceding computation with ε negative is a matrix identity even for formal cuts: the letter identities in §1 send the original cut and tails to the transformed cut and tails whether or not the cut is fixed. Thus `N₀` satisfies the second contact equation. Undo the optional S conjugation. The result is `T_{0,1}` of the original cut and is fixed by `T_{0,1}`. As this transformation is invertible projectively, the original cut is the same matrix. Already the two new positive words reach the new open center, so they are physical by the realization rule of §1, even before checking that particular cut.

For positive m,n, the top-left entry of `N₀` equals `(1−2m−2n)Q₀` and its off-diagonals have opposite signs. Thus the image of the imaginary axis crosses that axis. For `n=0` we have m odd, no S conjugation, the transferred g word ends A and f ends B provided the remaining f prefix is nonempty and ends B. This last assertion follows because `m>s` is a complete alternating suffix starting B, while the tape starts A. Hence `h>0`: at a mixed B,A ending with chart `[−P₀,h;h,−Q₀]` the top ratios would otherwise obey `w=(P₀t−h)/(ht−Q₀)<0`, impossible. Similarly `m=0` gives n odd and before the S conjugation the center is `[−Q₀,−h;−h,−P₀]`, with f ending B and g ending A. The remaining g prefix is nonempty as the exceptional all-unit case was excluded. Hence `h<0`. In both cases the off-diagonals in `N₀` again have opposite signs. Conjugation by S preserves overlap. The original J can therefore be retimed through this very cut, and (2) can be performed there.

**Price.** With both tails present, both old prefixes before them are nonempty. The g word cannot be wholly consumed by (11) and the equality exclusion. If f were wholly consumed then m would be even (the word starts A), so the transformed f tape would start B, impossible at O. Just one alternating tail is complete, hence exactly one prefix-to-tail join switches. Each new tail starts with the opposite of the old common initial letter, so the two new joins still have exactly one switch. The old internal switches `m+n−2` disappear and the mixed midpoint join becomes an equal-letter join. This gives (9) by (4). With one tail absent the complete side used to continue a run and the new pure power continues the opposite run on the other tape, as in the preceding paragraph. The midpoint stays mixed and the `m+n−1` internal switches disappear, again giving (9). Both doubled prices are odd, proving the congruence.

**Example with both tails active.** At the hard prime `p=446401≡361 (840)` start at the genuine minimum three

    f=(259,1,1,1),     g=(432,1,1),      (U,z,K)=(2071,1898,1955).

For minimality use `U>K`, `2z>K+1` and §3's unit exclusion. Here `M₁=4` (suffix `ABAB`), `M₂=3` (suffix `ABA`), `Q₀=115`, `A₀=173`, `B₀=57`. The f maximum fails: `472851≡675 mod 1093`. At the g maximum `p+2Q₀²=747·633`, giving `n=3,m=2`. The contact is `[−115,−632;518,−1035]` and the tails `AB,ABA` become `BBB,BB`. The new lists `(259,4),(431,2)` reach `(115,58,3911)` at price one; the payment is `p=4·259·431−(259+431)/6`. Here it is the **full g alternating suffix**, not the full f alternating suffix, that detects the drop.

**Remaining question.** A mixed minimum with no cheaper dyadic mate cannot use a nontrivial contact in (7). Does such a failure force a fresh tilt or Type I mark through a nonalternating approach? The test does not handle arbitrary tails, and even a transfer can land at another minimum above one. In particular it does not resolve 3361; the different move in §4 is essential.
