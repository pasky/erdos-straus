# SEAM — changing the Fricke midpoint inside the path

## §0

Result: A contact `a+d=±(c−b)` on a genuine approach allows a new directed approach to the **dyadic mate** of the negative midpoint, keeping the prefix and interchanging switches and repetitions on the tail. This strictly lowers a prescribed minimum to one on a family (§3), and at 3361 escapes a unique minimum to a different center admitting a direct Type I turn (§4).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5 and [THREE](../z122/THREE.md) §8 for the graph, winding and fixed cells, [SWITCH](../z121/SWITCH.md) §§1–2 for the private I gap interpretation, Dirichlet for the fixed-E progression alone. Minimum three at 3361 also rel. the `II₁` miss in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12; uniqueness of the input there is **only** the separate [VERIFY](VERIFY.md) §4 computation (`f12dfa0b8`). The displayed paths and payments are by direct substitution, not dependent on that engine.

Scope: A transformation with an explicit contact and price test, not a way to force the contact with favorable price on a minimizing path at arbitrary p. Not an iteration to one. No ES or eventual ES claim.

Review: none

Triage: NULL on forcing; method and examples

STATUS delta: none

| Screen | Where used |
|---|---|
| F1 odd squares | A doubled negative cell requires an odd return, hence a negative sheet by EISEN (5); at squares the Jacobi sheet character is trivial. The contact identity alone has no such force. |
| F2 numerator 8 | Two width-two shears give 4. In §3 the output multiplier is one, not the even multiplier for the 8-Type-II decoder. No transfer at 241; 131 outside the prime class. |
| F3 composite zeros | The physical graph uses the prime-level private/common slit classification, the field of row labels and the two boundary trees. No positive inference from an odd word alone at 4545. |
| F4 restricted | §3 works at the ★ zero 577. This symmetric lowering to one cannot be universal: e.g. 13,37,97,181,193,3361 miss `II₁`. §4 changes the center then **leaves** the symmetric family via I. |

**Screen.** One prime throughout, no average or character-to-class inference. The mark at the changed center still needs an exact moving divisor if supplied via §4. No bounded-trace replacement is claimed universal (MINWIND §9); a variable contact may involve a whole tail. Compare [CRTWIND](../z115/CRTWIND.md) §§7–8,12–13 for the dyadic swap of *forms* and the missing marks even with unrestricted packet connectivity. Compare the independent [REDUCE](REDUCE.md) §1 and [FREEFORM](FREEFORM.md) §§1–2 for the quarter-turn and longer-string estimates. Here we retain a supplied prefix from O and change the terminal strings **on both tapes** at a fixed open cell. Applying the same rotation to the entire path would change O.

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

Suppose J has prefix words X,G ending at (1), and tails F,L. The bits at M after transformation are equal: `H M H⁻¹` is integral and identity mod 2, whereas unequal bits would give the nonidentity transposition mod 2, impossible for the transformed chart. Thus the new center M′ is obtained by applying τ, and optionally conjugating by S, to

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

In fact `r_M>1`. Here is a short check independent of length enumeration. At a putative unit price take the two full three-run lists `(u,t,w),(w,t,u)`. The terminal f and g letters at M are A,A or B,B or mixed. For A,A one prefix is pure A and the other has all three runs. If g is pure, the bottom row of M is that of `A^u B^t A^h`, giving `K=4ut−1` and `z=2u−2hK`, impossible since `h≥1` and `|z|<K`. For pure f interchange the tapes, negating z. For B,B write the prefixes `(u,i),(w,j)` with `i+j=t`; multiplying gives `4uw=p+U`, `2u=2jU+z`, `2w=2iU−z`. Then `K=(4uw−U+z²)/U≥4U−1` by `i,j≥1`, whereas `K<U`. In the mixed case the lists are `(u,t),(w)` up to exchange. Thus `2u=|z|, K=4ut−1`, which requires `2|z|` to divide `K+1`. Here `2|z|>K+1` since `l≥5,E≥3`. This proves the exclusion (compare [REDUCE](REDUCE.md) §2). At `l=5` the input is therefore shortest and `r_M=3→r_M′=1`. This gives `p=577` at `E=7`, and `p=121321≡361 (840)` at `E=115`; the new smaller diagonal E scales as `√p` on this slice, not as `p^.32`. No infinitude claim for the quadratic slice. For fixed `E=115`, `l≡5 (420)` gives infinitely many primes by Dirichlet: the progression starts at the prime 121321, coprime to the step `420·2E(E+2)`. At these inputs the supplied price need not be shortest, but the strict minimum inequality holds by the same exclusion. This progression is already soluble by the fixed exterior parameter 1 and fixed offset E in the explicit tuple; this is a transfer example, not new coverage.

## 4. Escaping a unique minimum to Type I at 3361

Take `p=3361` and use lists starting A. The approach

    X=(872,1,1,1),       G=(1,7,5),      M=[−103,48;48,−55]

has doubled price three. At the cut `(872),(1,7,1)` its matrix is

    N=[−59,52;−34,−27],   a+d=c−b.

This is an actual contact by the opposite signs at 0,∞. The tails `BAB,AAAA` change to `ABAB,BBB`. Thus the new lists and center are

    X′=(873,1,1,1),      G′=(1,7,1,3),   M′=[−31,24;24,−127].

Both costs are three and both minimal by the `II₁` miss. In fact the first center has only one shortest word pair by VERIFY §4. No freely surviving shortest half loan from it is presumed. We now **use** the change of center, rather than continuing to fold (5) back and forth.

Here is the arithmetic test at a new center `M′=[−U,z;z,−K]` with `z>0`. In the mixed branch ending B,A, try terminal lengths `i,j` and three internal unit powers:

    F=(u,1,1,i),    L=(s,1,j).

Use the least possible j, `j=⌊U/(2z)⌋+1`, and set

    b=2jz−U,     u=(b+1−z/2)/3,     s=(b+3p)/(12u−4).

Indeed the top-left entry before the final B and A powers must be b, and multiplication gives it as `(12u−4)s−3p`; the bottom left is `2(b−3u+1)=z`. Thus `2jz>U` in this shape since `b=z/2+3u−1>0` in every successful test. Compute the bottom-right entry a of this shorter matrix and set `i=(K+a)/(2z)`. Require positive integers throughout the lists. Then restoring the terminal powers fixes the two diagonals and bottom left, hence the matrix by determinant; only the endpoint, not the simultaneous cut before both powers, needs to overlap. This is a conditional test, not a claim that the displayed divisions succeed generally.

Here `j=1,b=17,u=2,s=505,a=689,i=17`, giving a **different** shortest pair at M′ by (4). At the original center the same test instead needs `s=10172/260` from `b=89,u=22`, nonintegral. The new g turn `u₀=505` gives `v₀=198` from `4u₀v₀≡1 (mod p)` and `e=(4u₀v₀−1)/p=119`. To switch use SWITCH §2 I: among divisors r of `u₀v₀` satisfying `r≡−u₀ mod e`, take `r=90`, with companion `1111`. All four are positive and below `p/2`, giving the actual signed axes there, **not** a forward traversal of both gaps. With gcd 5 the parameters are `a₀=101,b₀=18,c₀=1,m=55`, giving

    4/3361 = 1/336066390 + 1/5555 + 1/990.

For comparison none of the six turns on the original symmetric path supports the private I test, even permitting a new partner. Up to absolute centered signs and exchange of the coordinates, they are

    (872,741), (1394,742), (1393,1435), (244,1436), (249,847), (1,840).

Reversal and tape exchange give the same list. This small claim and the arithmetic above can be replayed as follows; no graph search or proof of the uniqueness claim is in this check.

```
ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z123_seam.py
```

**Gap.** The contact gives a route from the *same* prefix to a different negative fixed cell. It need not occur at all on a prescribed shortest path, or leave enough alternating letters there to lower the price. Even if it does, (5) alone cycles among dyadic mates up to signs and swaps. §4 uses an extra inexpensive approach at the second center and an actual divisor; neither that approach nor a payable divisor at one of its turns is forced. No conclusion about the unrestricted minima in general follows.
