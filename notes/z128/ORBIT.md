# ORBIT — one numerical path per two-color orbit

## §0

Result: The pointwise minimum shuffle profile is a complete invariant of the two-color reflection orbit of a directed portal leg; (1)–(3) recover all the directed members, including endpoint choices. A single bit on the odd positions decides whether a shortening works at O.

Label: PROVED rel. [ORDER](../z127/ORDER.md) §§4–5 (reflection group, reduction of any directed orbit to one leg up to exchange, geometric folds), [EISEN](../z114/EISEN.md) §§5,6,8,10,13 and [MINWIND](../z115/MINWIND.md) §1 (normalized portal dictionary, switch counts and geometry), [SWITCH](../z121/SWITCH.md) §§1–2 (private slits), [TILT](../z124/TILT.md) §§1,4, [MIN](../z126/MIN.md) §1 and [DIAMOND](../z126/DIAMOND.md) §§1–2 (continuant calculus, minimum shuffle and length). The use of these inputs includes their prerequisites. No priority claim.

Scope: One prime `p≡1 (4)`, both types of directed leg starting at O, unrestricted odd minimum for assertions explicitly about that minimum. Not a proof that a shortcut must exist, not ES. No prime with unrestricted minimum above one is known here.

Review: none

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Odd winding **returning to O** uses the negative sheet character. The local identities alone do not supply that character. |
| F2 numerator eight | The two shears have width two. There is no even ET multiplier condition; 241 is no test of sufficiency for 8 and 131 is outside the prime class. |
| F3 composites | The level-p realization, private slits and two-portal orbit theorem are prime inputs. No formal drop `3→1` at 4545 ([MIN §4](../z126/MIN.md)). |
| F4 restricted | A one at O pays full Type II, not just ★ or symmetric `II₁` (misses including 409 and 3361 respectively). A one at E is K4, not the same target. |

## 1. Erase the tape names

Use normalized positive tapes F,G with `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `H=[0,1;p,0]`, `H′=[0,p;1,0]`. A nonempty leg starts A on each tape; both end A with `HF=GH` (O), or both end B with `HF=GH′` (E). These are actual directed legs by the portal dictionary. Let n,m count switches on F,G; `L=n+m=4ν` where ν is the positive cost. Use the actual SL₂ words. All **digits** below are twice the powers. At i,j complete initial runs, `0≤i≤n,0≤j≤m`, use TILT's label `d=E(i,j)` and its previous neighbors x on F, y on G, z on both. Recall

    d = K(F[:i]) K(G[:j]) − p K(F[1:i]) K(G[1:j]),
    xy−dz=p,    (d,x,y,z) starts at (1,0,0,−p),
    F digit t:   (d,x,y,z) → (td−x,d,ty−z,y),

with half-open slices, deleted-first continuant 0 on an empty prefix, negative continuants K, and exchange x,y for G. The far corner is 1, all labels are positive and prime to p. This includes E: in F the continuant through the penultimate digit and the one omitting both ends are the absolute entries `F₂₁,F₁₁` in this case, and similarly on G. Thus the corner equals `|F₂₁ F₁₂|−|F₁₁ F₂₂|=1` by the cross-leg equation and signs. The next neighbor after appending either last digit is zero by that equation, so the two last digits are exactly the corner neighbors, and reversal reverses the array as in TILT §1 (exchange A,B when reversing an E leg). Positivity follows by the same decreasing continuant ratios. As at O, vanishing of a prefix continuant mod p at a switch would put the next slit at a common slit, impossible (one may first complete the E leg to an O return via its color translate).

Conversely a sequence of positive-label steps reaching 1 after `L=4ν>0` steps completes by appending x,y. They are positive even by the recurrence, and the two indices have equal parity. TILT §1 gives O at even/even; at odd/odd the final rotated matrix is again `[0,1;−p,0]`, now undoing the two rotations gives the other portal. Equivalently multiply the positive words to get `HF=GH′` up to sign, fixed by the upper-right entry mod 4. We need *both* terminal types in what follows.

On an arbitrary shuffle (monotone path in i,j), forget the names of the steps. The admissible numerical paths are exactly positive lists `d₀,…,d_L` of units mod p with endpoints 1, alternating odd and even starting odd, satisfying the following local test. At each internal depth s write `(a,b,c)=(d_{s−1},d_s,d_{s+1})` and choose **either** allowed instruction:

    S :  2b | a+c;           M :  b | p+ac, and 2b | p+ac if b even.       (1)

S continues on the same tape as the preceding step; M changes tapes. The initial tape is free. To see sufficiency, suppose the last step was F. Then `x=a`, and `y` is determined mod `2b` by `a y ≡ p mod b`, the parity opposite b, and, for b even, `a y ≡ p mod 2b` (z even). Here `(a,b)=1` by the determinant and `p∤b`. Thus (1) is exactly `c≡−x` or `−y mod 2b` respectively. The digit obtained by addition and division is automatically positive even. This proves induction, and the same check proves necessity. The endpoint bit is

    E = 1, O = 0:     sum of [M at s] over odd s, mod 2.                   (2)

Indeed the parity of the number of G steps is unchanged by exchanging both names and flips for each change of the name on an odd-length suffix.

Call an internal depth **free** when both instructions work. Given at least one, this is equivalent to `x≡y mod 2b`, or just `a²≡p mod b` with modulus strengthened to `2b` if b is even. A free odd depth is black; a free even depth is white. In particular *one* free odd depth lets us specify either endpoint.

## 2. The whole orbit, including the unequal-distance companions

Take `W₂` of ORDER §§4–5 acting on the terminal edge with the initial edge fixed. For any one leg let its **profile** be the sequence of minima on the antidiagonals `i+j=s`. By MIN §1, DIAMOND §1 these are simultaneous on a shuffle. Both proofs use just the positive rectangle algebra and end conditions of §1 here, so apply equally to E. A shuffle is minimizing iff `b²≤p+ac` at every M, the local flip criterion. On such a shuffle `|a−b|<√p` throughout and `b²≤p+ac` at **every** step, strictly at S (MIN §1). A tie of the two possible minimum positions at s is exactly equality: it flips that M corner. Ties are isolated from one another and independent.

**Orbit theorem.** Two directed legs belong to the same orbit iff their profiles are identical. In fact (1) with arbitrary choices on that profile and either initial name gives exactly its directed members. With f free internal depths and t ties there are

    2^(1+f−t) distinct ordered word pairs.                                (3)

If there is a black depth, half end at each portal. Otherwise all end at the same one. All have the same total letter length by DIAMOND §2's action identity (the terminal neighbors pay the last digits also for E). In particular ORDER's one-fold existence test may be used on **any** input, without reduction, at **every** cost. Price minimization is not needed to see the other portal.

**The possible fold depths.** At any complete-run cut with `x≡y mod 2d`, the position is the **unique** antidiagonal minimum. For `d=1` this follows either from the adjacent determinant and strict convexity along that diagonal or at a boundary trivially. Otherwise set `X=x mod 2d` in `[0,2d)`, `u=d−X`. Then `u²<p`. Indeed if `u≥√p`, either next label is at least `d+u` by the residue, and on a minimum-sum shuffle **of the remaining rectangle** such a rise would propagate to the end by straight convexity or the mixed comparison `b²≤p+ac` (TILT §4). The endpoint 1 forbids this. For `−u≥√p` reverse: the two residues change sign, and X is nonzero since `d∤p`. Each adjacent antidiagonal competitor `d′` satisfies `dd′=p+UV` for one next and one previous neighbor. Here `U≥d+u, V≥d−u`, so `d′>d`. The consecutive differences on the antidiagonal strictly increase (DIAMOND §1), proving uniqueness.

Write `M=[a,b;c,e]` for the *original* relative chart, `M=[0,1;1,0] g⁻¹ H f₀` at the two letter prefixes `f₀,g`. White fixes `b=−c`, black fixes `a=e` (ORDER). At an aligned pair of runs, meaning their names agree for white and differ for black, let i,j be the numbers of earlier complete runs and advance I,J letters inside the respective runs, allowing endpoints. The fixed-chart condition is exactly

    x−2Id = y−2Jd.                                                        (4)

Indeed the TILT rotation is `S₀^j M S₀^(1−i)` projectively with `S₀=[0,−1;1,0]`, equal to `[y,z;d,x]` before these letters. The letters subtract `2Jd,2Id` from the two diagonal entries. At the aligned parities equality of those entries is precisely the indicated fixed-chart condition. Whenever the residues agree we can take `I=(x−X)/(2d), J=(y−X)/(2d)` for their common least residue X. These fit by positivity of the next labels (or the zero-or-positive extended labels on a terminal row, by reversal and convexity). More explicitly, on a row with no further F switch the final F digit t has `td−x≥0`: the extended labels start from zero at the far corner and increase backwards by the recurrence. Similarly on G.

At this cut swap the two remaining pieces, interchanging A,B in them for black. This is the ordinary reflection fold of ORDER §§4–5: at white the normalized chart `N=g⁻¹ H f₀` has trace zero, so `pN⁻¹=N`; at black it is symmetric and `−S₀(pN⁻¹)S₀⁻¹=N`. These involutions take the two portal charts to themselves or exchange them respectively. The terminal edge changes by the reflection with matrix `f₀ g⁻¹ H` or `f₀ S₀ g⁻¹ H` respectively, acting with conjugation as there. This uses only matrix identities, including from E to O. In run digits the first new F digit is the old G digit plus `(x−y)/d`, and conversely. Subsequent digits are exchanged. Thus on a shuffle through the position this just switches the tape names **after** it, retaining all subsequent labels: the first new digit on either tape exactly compensates the changed neighbor. Formally one may choose the exchanged sequence by (1), which inductively gives the same positive digits, including by the terminal-neighbor rule if no step remains on a tape. There is no zero-length seam in the interior: `I,J` above stop before the ends unless `X=0` and a terminal extension vanishes, possible together only at the terminal corner (`X=0` forces `d=1`, and a boundary label 1 is a corner by strict continuant growth). At the initial or terminal corner (4) just exchanges the whole pair or changes nothing. The output is independent of the choice realizing (4) since only `I−J` enters.

Conversely **every** separating fold used in ORDER's reduction is of this form. It occurs at a fixed chart and preserves the total number of switches. To see that one can use aligned runs even at a run boundary, add a sentinel initial A and a terminal letter of the required name to each tape. Include those sentinels in the comparison, transforming the terminal ones with the tails. For black rename all letters of the second tape by the opposite name when comparing. The fold then exchanges continuations. If the two left incident names differ and the two right incident names differ, the total switch count changes by two, impossible. Hence choose the aligned runs on the left or on the right, with a sentinel interpreted as the corresponding exterior run. Equation (4) applies and the position is on every minimizing shuffle by uniqueness just proved. Switching that shuffle after this depth keeps it minimizing, since `b²≤p+ac` holds there and everywhere else.

**Conclusion.** The profile is unchanged under all separating folds and exchange of tapes. ORDER §5 reduces every directed member to the same leg up to exchange, proving invariance on the entire orbit. Conversely any change of the initial tape is exchange, and toggling a free instruction is exactly (4) on a minimizing shuffle. This gives transitivity on the choices. Each ordered pair is counted `2^t` times because that many shuffles realize the minima, distinguished by their tape-name sequences; this proves (3). The endpoint count follows from (2). ∎
