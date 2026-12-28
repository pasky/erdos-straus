# LOAN — what can actually be borrowed from an odd path?

## §0

Result: Every pair of cheaper complementary even returns supplies an **actual** backwards loan from a minimum odd path; all such loans must reverse every occurrence outside the cheaper-even graph. At `r=2m−1` even arbitrary fragmented loans have this common obstruction. Two disjoint one-letter loans do pay on an infinite family of degree-three paths. At fixed p even the entire bounded-winding supply is subpower in *projected word pairs*, conditionally.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [WINDSEMI](../z116/WINDSEMI.md) §§5,18, [SPLICE](../z120/SPLICE.md) §§1,12, [SWITCH](../z121/SWITCH.md) §§1–2 and Dirichlet (§4); §5 count CONDITIONAL on rational truncated Vojta and Hu's unrefereed deduction of Thm 2.2 as in [HU](../z108/HU.md) §§1,4, also using the elementary divisor bound.

Scope: Undeleted graph. No forcing of the last overlap at every p. In §4 the path is **not** of minimum odd winding; the primes already have ★. The count is not for interleavings. No ES or eventual ES claim.

Review: none

Triage: BARRIER-SCOPED; §5 conditional upper bound for the winding relaxation

STATUS delta: none proposed separately

| Screen | Test |
|---|---|
| F1 odd squares | The odd input uses the nontrivial character by EISEN (5); impossible at squares. The upper bound has no lower implication. |
| F2 numerator 8 | Width two on each projection gives 4. No guarantee of an even ET multiplier (in §4 it is 1); 131 outside the prime class, no transfer at 241. |
| F3 4545 | Prime degree in the directed graph and private-cusp argument. Winding 3 in isolation does not imply II there. |
| F4 restricted | No ★ or `II₁` requirement on the shorter path; §4 is deliberately special, not a way to cover the zeros such as 409 (★) or 3361 (`II₁`). |

## 1. The cheaper-even graph

Fix a prime `p≡1 (4)`. Use the full directed dual of EISEN §8, based cell O and normalized positive tapes of SPLICE §1:

    A=[[1,0],[2,1]],   B=[[1,−2],[0,1]],   H=[[0,1],[p,0]],   H F = G H.

G exchanges the two letters and inverts each in the original g tape. A nonempty directed O-return costs its winding ν, one quarter the total switches; cost one is exactly Type II. Write `r` for minimum **odd** cost and `m` for minimum cost. A target T is as in SWITCH §4: signed O-walk, winding one, net O exits at least one, backwards steps each reversing a distinct occurrence on a specified minimum odd return P (no sheet restriction). A loan below is the part reversed, not the entire target.

Suppose `r>1`. Mark all directed edges occurring in **any** O-return of cost `<r`. Then:

1. Every directed O-walk in the marked graph ending at O has even cost. In particular P has an unmarked edge, in **every** retiming.
2. A target reversing a single contiguous stretch of P must reverse **every unmarked occurrence** of P. The same holds for any target if `r=2m−1` (in particular `r=3,m=2`). At `r<2m−1` no target exists.
3. In general a target leaving an unmarked occurrence unreversed must leave it in a detached directed component of total winding at most `r+1−2m` in the circulation `P+T`.

For 1, all prefixes of marking witnesses arriving at the same vertex agree in the parity cover based at `O₊`. Otherwise exchanging the two suffixes gives two odd based returns of total cost `<2r`. This consistently labels every marked edge by its lift. For 2–3 cancel the backwards steps against P, retaining multiplicities. Every connected component of the remaining directed circulation has an Euler tour. The O-component splits at O into at least two nonempty returns and the total cost is `r+1`. Other components have strictly positive cost (EISEN §10, MINWIND §6: each cyclic tape is mixed). Thus every return in this split costs at most `r+1−m<r`. For one contiguous stretch the whole remainder is connected at O: it consists of the old prefix followed by T's final arm, and T's first arm followed by the old suffix. This proves all claims. Unlike the majority in SWITCH §4, the compulsory positions in 2 can be found **without computing any cuts on the signed cover**.

## 2. Exact loans from two even donors

Let C,D be any nonempty directed returns of costs `<r` with

    ν(C)+ν(D)=r+1.                                                   (1)

Write `a=(a_f,a_g)` for the two longest common prefix lengths of C and P **in letters**, `b=(b_f,b_g)` for the tape lengths of P minus the longest common suffix lengths with D. The two prefixes are measured separately; no shared interleaving is requested.

**Loan rule.** There is a target reversing a contiguous stretch of some actual retiming of P. On each tape it borrows exactly the interval

    (a_i,b_i]   if a_i<b_i,   nothing otherwise.                       (2)

Conversely every single-stretch target comes from a pair (1), with possibly nonmaximal prefix/suffix matches. In particular at `r=3,m=2` **any two degree-two returns** work, even two copies of the same one. They do not thereby supply two disjoint loans.

**Geometry.** Work upstairs with the three base lifts at the beginning of P, end of P and end of C, starting C in the same cell as P. The two tile-tree medians give exactly a. Their open quadrangles overlap. Otherwise an open side half-plane of the first tile separates its interior from the second tile's interior: the latter is connected and would lie beyond a single side. At least two of the three base lifts lie on the first-tile side (median property). A generic geodesic between their interior points stays on that side but must visit the second median tile, impossible. Thus a is a dual cell simultaneously available on P and C. Use the other end for b, placing the terminal lifts of P and D together.

If a and b are incomparable, **the entire rectangle between them** is available on P. Indeed, along the first-tape interval the second-tape tiles meeting a given first tile form an interval, by convexity and the tree. Its two extremes are nondecreasing: any feasible tile pair can be visited by retiming through it using generic geodesics before and after the visit. Such a retiming must pass every earlier and later first tile in order. Thus the intervals across the rectangle contain both inverted endpoint indices. Ordered feasible visits can be realized together by joining the successive cells in the same way. All assertions concern interiors; shared ideal endpoints alone are not meetings.

**Proof of the rule.** In fact `a≥b` coordinatewise is impossible even without (1), for any two cheaper returns. Splicing the prefix of D to the suffix of C at b gives the element `D P⁻¹ C`, of odd cost `<r`. The meeting is at one and the same downstairs cell: C agrees with P in both prefixes up to b and D agrees in both suffixes from b, so the common lifts used above suffice. Equivalently in each free group the product reduces to a positive word; the identity is excluded by parity.

Otherwise take `x=min(a,b)` coordinatewise. Travel on D to the position with P's suffix from b, then backwards along P from b to x, then follow the rest of C from x. The geometry realizes these actual edges: if `x≠a`, x is in the rectangle and precedes a on a retiming of C as well (the prefix pair is shared). The walk represents `D P⁻¹ C`, giving one turn by (1). Neither the used prefix of D nor the used suffix of C is empty: otherwise the corresponding cut would already be O, and P has no internal O by minimality. At the two outer endpoints the same conclusion follows from `x<b` in at least one coordinate and nonemptiness of C,D. A reversed O exit costs at most one, so the net exits suffice. This proves (2). Conversely the two returns formed by cancellation in §1 have precisely the required common prefixes/suffixes and costs; the two returns must both be nonempty by net exits.

**Two loans.** For any supplied odd P of cost `r₀` and two donor pairs with cost sums `r₀+1`, if `b₁≤a₂` on both tapes then `D₁ P⁻¹ C₂` is directed after reduction, unless trivial. For equal costs of `C₁,C₂` it has winding one. More generally for a minimum P the entire down-set of prefix matches with *all* cheaper returns and up-set of suffix matches are disjoint, as just proved. Knowing that each tape separately can be covered is not a proof of simultaneous coverage. The median argument turns an uncovered interval into a loan, not into a forward shortcut.

## 3. What an arbitrarily long single-run loan can give

Consider any signed winding-one O-walk whose backwards steps form **one power of one letter** on one tape (in particular, a one-edge loan; also (2) if only one interval is nonempty and contains no switch). After free reduction, either there is already II, or up to exchange of tapes their entire shape is

    F=A^u B^v A^w,       G=A^S B^n A^j B^h A^Z,                      (3)

with **one** of `v,n,j,h` negative, all other exponents positive. The negative exponent need not be assumed to have magnitude one. This includes the signed pattern behind BRIDGE §4 (`j=−1` in [THREE](THREE.md) §§1–2), but does not require either half approach.

Indeed free reduction only deletes slit traversals. Both tapes start and end in A up to signs, since normalized B is common at O. A pure power is impossible by H-conjugation; neither tape is empty. The positive tape has all entries of the same strict sign by the continuant recurrence. So does the other; its outer exponents are then positive. To check the latter, before appending the last A power the second column strictly dominates the first in each row in absolute value, by the recurrence with all doubled digits of magnitude ≥2. The sign of the final power must therefore be positive. Apply the same argument to the reversed tape (diagonals exchanged, off-diagonals unchanged). By EISEN (5), WINDSEMI §§5,18,

    4ν = sum of exponent signs on F + sum on G excluding the two exterior runs.

In fact Ω on the original g word ignores B ends and sums the remaining signs, reversed from the normalized ones. Hence for one negative internal exponent there are eight runs total, giving (3).

**All branches.** Put `R=4nS−1`, `q=4hZ−1`, `t=n+h−4njh`. Matrix equality gives

    vp=RZ+qS−jRq,        vu=nj+tZ,       vw=hj+tS,
    d=pn−Ru=qw−ph=(hZ−nS)/v,       q−R=4vd.                        (4)

The second line follows by substituting the first. Here `d≠0`: otherwise `R=q>0` and `R|p` since `(R,n)=1`, impossible mod 4. Reverse both tapes if necessary to take `d>0`; then `h>0` (if `h<0` we have `n,v>0`). The direct exit of THREE §2 works **in all four placements**: if `d|g²Z`, `g=gcd(d,h)`, then

    a=d/g,  b=h/g,  f=w/g,  D=g²Z/d,      p=4Daf−(a+f)/b.

Indeed `w=h(4wZ−p)−d` by (4); divide `qw=ph+d` by g. This is Type II. Neither the criterion nor (2) forces the divisibility.

## 4. Two disjoint one-edge loans without a paying donor

There are arbitrarily large primes `p≡1 (840)` with a degree-three return P such that **two disjoint one-edge loans from that very path** work, neither signed output satisfying §3's divisibility test. Even the four degree-two donors and P have no internal O. This is a demonstration of the operation, not a new soluble family.

Take `p=67d+11`, `d≡426 (869)`, `p≡1 (840)`, d large. This is a reduced progression by CRT (`869=11·79`, `gcd(28553,67·869)=1`, `gcd(67·869,840)=1`); apply Dirichlet. Set

    u=6d+1,  L=(d+3)/11,  U=u+L=(p+3)/11,  Z=17d+3,
    t₀=(5d+3)/79,   a=(20p+31)/79.

These are integers. Write tapes as lists of powers starting A unless otherwise indicated. Star means reverse traversal with Fricke (reverse both lists and exchange), preserving directedness. Use these paths, with the indicated endpoints:

    J: O→X     (1,20,t₀)         (a,1,1,1)
    e: X→Y     empty             A
    K: O→Y     (u)               (3,1)
    R: X→O     B^17 A            B A^Z
    M: Y→Y*    A^L               A^L.

For a prefix pair F,G the relative matrix is `G⁻¹ H F`. Direct multiplication gives

    X=[[2d,−11],[−(d+1),−28]],      Y=[[2d,−11],[−(5d+1),−6]]=A⁻¹X.

They give actual cells: in the normalized charts the real images of 0 and ∞ have opposite signs, so the image of the imaginary axis crosses the other imaginary axis inside both quadrangles. Matrices fixing the same relative state give the same downstairs cell by MINWIND §5. For R check that `K e⁻¹ R` has equal terminal charts by (4)'s first line with `v=17,w=n=h=1,j=−1,S=3` (the diagonal equations and one nonzero off-diagonal suffice). For M use `K M K*`: it has lists `(U,1,3),(3,1,U)` satisfying the matrix equality by `11U=p+3`. Thus all prescribed legs are realized by generic geodesics between the indicated lifts: the two reduced itineraries fix the crossings and their directions. In particular the single e is a real dual edge, crossing no common slit.

Now take

    P=J e M e* J*,       C=J R,       D=J e M K*.

P has lists `(1,20,t₀+L+1,1,1,1,a)` and its reverse. C has `(1,20,t₀,17,1),(a,1,1,2,Z)`; D has `(1,20,t₀+L,1,3),(a,1,1,1,U+1)`. These give costs 3,2,2. For no internal O it suffices to check no intermediate f prefix has lower left zero mod p. It can first happen during an A run; in the second A run the half-entry is `1−79i` of magnitude `<p` for the whole run. In P the next A gives `3(79(t₀+L+1)−1)−79` strictly between 0 and p for large d. In the last A run the end is O and its length is `<p`. This works also after star since star fixes O.

The pairs `(C,D*)` and `(D,C*)` in the order of §2, using the displayed cuts (not necessarily maximal matches on the other tape), give `K e⁻¹ R` and its star. They use e and e* separately. Both normalize to the same (3), with `d∤Z`. Crossing the pairs gives `K M K*`, paying ★. In particular these are reversals on different tapes, not two formal subtractions of the same crossing. The obstruction of §1 really uses minimality.

## 5. How many different loans can there be?

**Conditional sparsity.** At any prescribed prime as above and any two prescribed dual cells, the number of different **pairs of freely reduced tapes** of walks between them with at most N runs in total is `≪_{N,ε} p^ε` for fixed N and every `ε>0`, conditional as in §0. No condition on the signs or relative costs is needed. Consequently:

* The entire based directed supply at any bounded winding is subpower, not just at one. Thus a common winding with a fixed positive power of p distinct words, as in [FLOW](../z120/FLOW.md) §§7,13, must tend to infinity.
* Even all winding-one signed targets with at most k negative **syllables** in the normalized reduced words, for any fixed k, have only subpower many reduced tape pairs: the sign formula in §3 gives at most `6+2k` runs. In particular only subpower many projected slit labels can be the single reversed letter of a one-edge loan **not already giving II by reduction**. The word fixes the label, not the segment of that slit. This does not bound the number of actual interleavings by a subpower.

**Arithmetic lemma.** Let a fixed-length product of unipotents `I+x_i N_i` with fixed intervening invertible factors be prescribed, all 2 by 2, the `N_i` nonzero square-zero. The rational data (including the prescription) have multiplicative heights `≤p^B` for fixed B. The variables are nonzero integers. At a solution, transport each line `im N_i` by the prefix before its factor. Among solutions with pairwise distinct transported lines, there are `≪_{N,B,ε}p^ε` tuples. No initial height restriction on the variables.

To prove it, suppose some variables have already been fixed to values polynomial in p. With at least two remaining, multiply the product on the right by the inverse prescription, take trace and subtract 2. The coefficient of the product of **all** remaining variables is nonzero if any admissible solution remains. Indeed expand in increments around that solution. The normalized product is the ordered product of `I+Δ_i U_i`, where `U_i` is `N_i` conjugated by its prefix (use `N_i²=0`). The top coefficient is `tr(∏ U_i)`. Writing `U_i=v_i λ_i` with `ker λ_i=span v_i` gives the cyclic product of `λ_i(v_next)`, nonzero. Translation of a multiaffine polynomial preserves this top coefficient. For a single remaining variable the matrix equation itself is injective.

Dividing by the top monomial gives a bounded list of terms

    1 = Σ c_J / ∏_{i∈J} x_i,           J nonempty,

with nonzero rational coefficients of height polynomial in p. Choose an inclusion-minimal sublist still summing to one. Take H₀ the product of the absolute reduced numerators of its coefficients. Dividing by H₀ gives a signed unit-fraction row for `1/H₀`, with **integral** denominators and no vanishing subsum. By Extension S in HU §4 there are only subpower many such ordered rows, uniformly since `H₀≤p^{O(1)}`. Even unconditionally their denominator sizes are polynomial by the elementary size lemma there. Thus for one retained term its nonempty product of unknown integers has subpower many possible values, all polynomial in p. The divisor bound fixes all its factors up to subpower many choices. Recurse; the depth and the number of sublists at each stage are bounded solely in terms of N. This proves the lemma (take the input ε sufficiently small at each of the boundedly many stages).

**Application.** Use original g coordinates and integral determinant-p relative matrices M,N′ at the two cells. Their entries are `O(p)`: two distinct overlapping ideal quadrangles have a transverse side crossing (otherwise containment or disjoint interiors; equal area rules out proper containment). They cannot coincide: the orientation-preserving symmetries of the standard quadrangle are the four cyclic rotations, generated projectively by `z↦(z−1)/(z+1)`, so the determinant square class would be 1 or 2, not the odd prime p. Straighten the two crossed standard sides to the imaginary axes by bounded integral unimodular maps. The resulting determinant-p matrix has columns of opposite slopes in the sense that their real projective points straddle 0; its determinant is the sum of two positive absolute products, bounding every entry by p.

For reduced words X,Y the identity is `M X (N′)⁻¹ Y⁻¹=I` in the lifts with diagonal entries 1 mod 4 (each relative chart is of the form `V⁻¹ diag(p,1) U` for the two tile matrices U,V). The line for a shear is its fixed cusp. Within either block the transported lines are distinct: two distinct run positions with the same letter would require the intervening subword to stabilize that cusp, impossible by freeness and the cyclic stabilizer in `Γ(2)/±`; different letters have different colors. Across the blocks they have different **types**. Undo the starting g chart and work on the original surface. In the X block each line is an endpoint of a private f slit (F-type). In the inverse Y block one reads backwards from the terminal g tile, since `M X (N′)⁻¹=Y`. The corresponding line is an endpoint of a private g slit (G-type). Free reduction in a tile tree only deletes traversals, so all these slits are still private. This proves distinctness and the claim by the lemma. The argument does not count signed paths with freely inserted backtracks.

## 6. Gap

The cheap-even supports above are *all* of them, not an adversarial supply. Even if `r=3,m=2` were granted, the one indispensable task here is to cross the parity obstruction in §1 or change type. The §4 example does not produce the two complementary pairs at a prescribed prime. For a different attack on the intersection case, look at the **unmarked edge corridor** in §1. At `r=3` every interval (2) contains it on its own retiming. Check whether two such intervals, one confined to each tape on different retimings, force a Type I exit at the crossing of their projected slits: their grid cuts must be incomparable whenever they could otherwise be used in succession, so the inverted rectangle of §2 is physical. A single shared projected label, without these two complementary completions on both sides, need not give a switch. I cannot show that such opposite loans exist or that the remaining crossing forces the opposite core.
