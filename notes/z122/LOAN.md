# LOAN — what can actually be borrowed from an odd path?

## §0

Result: Cheaper complementary even returns supply actual backwards loans, obstructed at a minimum odd path by the parity-trivial cheaper-even graph. **R2:** opposite-tape §7 exceptional loans on two *different* retimings of one odd return force a strictly cheaper odd return unless already at one (§§8–10). At fixed p even the entire bounded-winding supply is subpower in *projected word pairs*, conditionally.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [WINDSEMI](../z116/WINDSEMI.md) §§5,18, [SPLICE](../z120/SPLICE.md) §§1,12, [SWITCH](../z121/SWITCH.md) §§1–2 and Dirichlet (§4); §5 count CONDITIONAL on rational truncated Vojta (OAI26 Thm A, `K=ℚ, r=1`) via Hu's unrefereed Thm 2.2 and [HU](../z108/HU.md) §4 **Extension S** (campaign deduction for nondegenerate signed rows with no height cap, Astra-reviewed, priority not cleared), also using the elementary divisor bound. R2 (§§7–10) PROVED rel. §§2–3 (rectangle and retiming, signed cost and (4)), EISEN §§8,10 (realization and edge cochain), SPLICE §1 (relative states and symmetries) and MINWIND §5. ORDER and THREE motivate the exceptional class but are not proof inputs.

Scope: Undeleted graph. R2 uses the explicit `K=1` shape and ratio of §7, not arbitrary 3+5 loans or a theorem supplying these loans. In §4 the path is **not** of minimum odd winding; the primes already have ★. The count is not for interleavings. No ES or eventual ES claim.

Review: cross-model [Opus §§1–4 at `0cc1444e7`](../../data/z122/xreview/REVIEW_LOAN_OPUS.md), ACCEPT-WITH-FIXES (`f624bcc12`; F1–8 addressed). Parity and Euler arguments, median geometry, (4) symbolically, §4 arithmetic independently replayed at three primes. Interval monotonicity and ordered retiming checked only for plausibility; general signed cost and exterior signs not independently verified. Upstream inputs not re-audited. §5 and R2 not included in that review.

§5 review: cross-model [Opus H at `0cc1444e7`](../../data/z122/xreview/REVIEW_LOAN_OPUSH.md), ACCEPT-WITH-FIXES (`bd32df13c`; F1–4 addressed). Arithmetic lemma, Extension S hypotheses, application and consequences checked; symbolic top-coefficient replay and exact overlap checks in a `3p` box for p=5,13,17. No audit of OAI26 or Hu's proof, §3 sign formula taken as input; cusp types checked by hand only.

R2 review: cross-model [Opus C at `4f38616bf`](../../data/z122/xreview/REVIEW_LOAN_OPUSC.md), ACCEPT-WITH-FIXES (`0fbf451b1`; fixes 1–6 addressed). §0 R2 edits and §§7–10 line by line, independent bounded arithmetic and local rectangle replay, including nine 1–1 conflicts resolving with both remaining words empty. §§1–5 interfaces only; no re-audit of §2 or upstream inputs, no exhaustive shape bound or test for actual P admitting a pair.

Triage: BARRIER-SCOPED; §5 conditional upper bound for the winding relaxation

STATUS delta: none proposed separately

| Screen | Test |
|---|---|
| F1 odd squares | The odd input uses the nontrivial character by EISEN (5); impossible at squares. The upper bound has no lower implication. |
| F2 numerator 8 | Width two on each projection gives 4. No guarantee of an even ET multiplier (in §4 it is 1); 131 outside the prime class, no transfer at 241. |
| F3 4545 | Prime degree in the directed graph and private-cusp argument. Winding 3 in isolation does not imply II there. |
| F4 restricted | No ★ or `II₁` requirement on the shorter path; §4 is deliberately special, not a way to cover the zeros such as 409 (★) or 3361 (`II₁`). R2's `v=1` is on a **signed** target, not a ★ solution. |

## 1. The cheaper-even graph

Fix a prime `p≡1 (4)`. Use the full directed dual of EISEN §8, based cell O and normalized positive tapes of SPLICE §1:

    A=[[1,0],[2,1]],   B=[[1,−2],[0,1]],   H=[[0,1],[p,0]],   H F = G H.

G exchanges the two letters and inverts each in the original g tape. A nonempty directed O-return costs its winding ν, one quarter the total switches; cost one is exactly Type II. Write `r` for minimum **odd** cost and `m` for minimum cost. A target T is as in SWITCH §4: signed O-walk, winding one, net O exits at least one, backwards steps each reversing a distinct occurrence on a specified minimum odd return P (no sheet restriction). A loan below is the part reversed, not the entire target.

Suppose `r>1`. Mark all directed edges occurring in **any** O-return of cost `<r`. Then:

1. Every directed walk in the marked graph starting and ending at O has even cost. In particular P has an unmarked edge, in **every** retiming.
2. If the set of occurrences reversed by a target is a single contiguous stretch of P, it contains **every unmarked occurrence** of P, regardless of traversal order. The same holds for any target if `r=2m−1` (in particular `r=3,m=2`). At `r<2m−1` no target exists.
3. In general a target leaving an unmarked occurrence unreversed must leave it in a detached directed component of total winding at most `r+1−2m` in the circulation `P+T`.

For 1, all prefixes of marking witnesses arriving at the same vertex agree in the parity cover based at `O₊`. Otherwise exchanging the two suffixes gives two odd based returns of total cost `<2r`. This consistently labels every marked edge by its lift. For 2–3 cancel the backwards steps against P, retaining multiplicities. Every connected component of the remaining directed circulation has an Euler tour. The O-component splits at O into at least two nonempty returns and the total cost is `r+1`. Other components have strictly positive cost (EISEN §10, MINWIND §6: each cyclic tape is mixed). Thus every return in this split costs at most `r+1−m<r`. If the cancelled P occurrences form one contiguous stretch, every surviving P occurrence is in the old prefix or suffix, both incident with O, hence is marked. No order assumption on T is needed here. This proves all claims. Unlike the majority in SWITCH §4, the compulsory positions in 2 can be found **without computing any cuts on the signed cover**.

## 2. Exact loans from two even donors

Let C,D be any nonempty directed returns of costs `<r` with

    ν(C)+ν(D)=r+1.                                                   (1)

Write `a=(a_f,a_g)` for the two longest common prefix lengths of C and P **in letters**, `b=(b_f,b_g)` for the tape lengths of P minus the longest common suffix lengths with D. The two prefixes are measured separately; no shared interleaving is requested.

**Loan rule.** There is a target reversing a contiguous stretch of some actual retiming of P. On each tape it borrows exactly the interval

    (a_i,b_i]   if a_i<b_i,   nothing otherwise.                       (2)

A **single-stretch target** in this section means `T=T₁ V⁻¹ T₂` with both arms directed and V a contiguous segment of P, hence reversed in one uninterrupted traverse. Conversely every such target comes from a pair (1), with possibly nonmaximal prefix/suffix matches and allowing cyclic rebasing at O. In particular at `r=3,m=2` **any two degree-two returns** work, even two copies of the same one. They do not thereby supply two disjoint loans.

**Geometry.** Work upstairs with the three base lifts at the beginning of P, end of P and end of C, starting C in the same cell as P. The two tile-tree medians give exactly a. Their open quadrangles overlap. Otherwise an open side half-plane of the first tile separates its interior from the second tile's interior: the latter is connected and would lie beyond a single side. At least two of the three base lifts lie on the first-tile side (median property). A generic geodesic between their interior points stays on that side but must visit the second median tile, impossible. Thus a is a dual cell simultaneously available on P and C. Use the other end for b, placing the terminal lifts of P and D together.

If a and b are incomparable, **the entire rectangle between them** is available on P. Indeed, along the first-tape interval the second-tape tiles meeting a given first tile form an interval, by convexity and the tree. Its two extremes are nondecreasing: any feasible tile pair can be visited by retiming through it using generic geodesics before and after the visit. Such a retiming must pass every earlier and later first tile in order. Thus the intervals across the rectangle contain both inverted endpoint indices. Ordered feasible visits can be realized together by joining the successive cells in the same way. All assertions concern interiors; shared ideal endpoints alone are not meetings.

**Proof of the rule.** In fact `a≥b` coordinatewise is impossible even without (1), for any two cheaper returns. Splicing the prefix of D to the suffix of C at b gives the element `D P⁻¹ C`, of odd cost `<r`. The meeting is at one and the same downstairs cell: C agrees with P in both prefixes up to b and D agrees in both suffixes from b, so the common lifts used above suffice. Equivalently in each free group the product reduces to a positive word; the identity is excluded by parity.

Otherwise take `x=min(a,b)` coordinatewise. Travel on D to the position with P's suffix from b, then backwards along P from b to x, then follow the rest of C from x. The geometry realizes these actual edges: if `x≠a`, x is in the rectangle and precedes a on a retiming of C as well (the prefix pair is shared). The walk represents `D P⁻¹ C`, giving one turn by (1). No O exit of P is reversed: P has no internal O by minimality, and `x=(0,0)` would force `b=(0,0)` since `a≥(1,1)` (both tapes start A). This would give `D=D′P` as directed walks after retiming and `ν(D)≥r`, impossible. Thus the used prefix of D is nonempty: otherwise b would be an O visit on P, neither its start nor (by nonemptiness of D) its end. The net exits are at least those of this prefix. This proves (2).

**Converse and endpoint caveat.** Write `P=P₁ V P₂`. Splicing yields `C=P₁ T₂` and `D=T₁ P₂` with the required prefix and suffix. Their combined exits are at least two. If C is empty then `P₁,T₂` are empty and D splits into at least two returns at O. Its first such return lies in `T₁` since `P₂` is a suffix of P with no internal O. Move this first return to the end of T, rebasing T cyclically at O without changing the loan. This gives two nonempty donors. If D is empty, similarly move the last return of `T₂` to the front. Their costs sum to `r+1` by cancellation and are each `<r` since `m≥2`. The rebase allowance matters: for example at the hypothetical `r=3,m=2`, taking `T=E E P⁻¹` with E of degree two would give the empty C before rebasing.

**Two loans.** For any supplied odd P of cost `r₀` and two donor pairs with cost sums `r₀+1`, if `b₁≤a₂` on both tapes then `D₁ P⁻¹ C₂` freely reduces to positive words, unless trivial. Indeed on each tape the two cancellations cover all of `P⁻¹`. If nontrivial these are paired positive words with the correct exterior letters (all remaining letters are private, and normalized B is common at O), so SPLICE §1 realizes a physical directed return. For equal costs of `C₁,C₂` it has winding one. More generally for a minimum P the entire down-set of prefix matches with *all* cheaper returns and up-set of suffix matches are disjoint, as just proved. Knowing that each tape separately can be covered is not a proof of simultaneous coverage. The median argument turns an uncovered interval into a loan, not into a forward shortcut.

## 3. What an arbitrarily long single-run loan can give

Consider any signed winding-one O-walk whose backwards steps form **one power of one letter** on one tape (in particular, a one-edge loan; also (2) if only one interval is nonempty and contains no switch). After free reduction, either there is already II, or up to exchange of tapes their entire shape is

    F=A^u B^v A^w,       G=A^S B^n A^j B^h A^Z,                      (3)

with **one** of `v,n,j,h` negative, all other exponents positive. The negative exponent need not be assumed to have magnitude one. This includes the signed pattern behind [BRIDGE](../z121/BRIDGE.md) §4 (`j=−1` in [THREE](THREE.md) §§1–2), but does not require either half approach. The calculation and exit are given here independently.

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

The pairs `(C,D*)` and `(D,C*)` in the order of §2, using the displayed cuts (not necessarily maximal matches on the other tape), give `K e⁻¹ R` and its star. They use e and e* separately. Both normalize to the same (3), with `d∤Z`. Crossing the pairs gives `K M K*`, a directed 3+3 return of winding one, i.e. ordinary Type II. Explicitly it pays ★ (`p=4abc−a−b`) with `a=U,b=3,c=1`. In particular these are reversals on different tapes, not two formal subtractions of the same crossing. The obstruction of §1 really uses minimality. For an independent arithmetic replay including the smallest admissible `d=14330`, see [Opus §§1,4](../../data/z122/xreview/REVIEW_LOAN_OPUS.md).

## 5. How many different loans can there be?

**Conditional sparsity.** At any prescribed prime as above and any two prescribed dual cells, the number of different **pairs of freely reduced tapes** of walks between them with at most N runs in total is `≪_{N,ε} p^ε` for fixed N and every `ε>0`, conditional as in §0. Here **walks are in the dual graph on the cut surface Z of EISEN §8**: no common slit may be crossed, even backwards. The count is not for arbitrary pairs satisfying a matrix identity. No condition on the signs or relative costs is needed. Consequently:

* The entire based directed supply at any bounded winding is subpower, not just at one. Thus a common winding with a fixed positive power of p distinct words, as in [FLOW](../z120/FLOW.md) §§7,13, must tend to infinity.
* Even all winding-one signed targets with at most k negative **syllables** in the normalized reduced words, for any fixed k, have only subpower many reduced tape pairs: the sign formula and forced endpoint letters in §3 give at most `6+2k` runs (any bound in k suffices). In particular only subpower many projected slit labels can be the single reversed letter of a one-edge loan **not already giving II by reduction**. The word fixes the label, not the segment of that slit. This does not bound the number of actual interleavings by a subpower.

**Arithmetic lemma.** Let a fixed-length product of unipotents `I+x_i N_i` with fixed intervening invertible factors be prescribed, all 2 by 2, the `N_i` nonzero square-zero. The rational data (including the prescription) have multiplicative heights `≤p^B` for fixed B. The variables are nonzero integers. At a solution, transport each line `im N_i` by the prefix before its factor. Among solutions with pairwise distinct transported lines, there are `≪_{N,B,ε}p^ε` tuples. No initial height restriction on the variables.

To prove it, suppose some variables have already been fixed to values polynomial in p. With at least two remaining, multiply the product on the right by the inverse prescription, take trace and subtract 2. The coefficient of the product of **all** remaining variables is nonzero if any admissible solution remains. Indeed expand in increments around that solution. The normalized product is the ordered product of `I+Δ_i U_i`, where `U_i` is `N_i` conjugated by its prefix (use `N_i²=0`). The top coefficient is `tr(∏ U_i)`. Writing `U_i=v_i λ_i` with `ker λ_i=span v_i` gives the cyclic product of `λ_i(v_next)`, nonzero. Translation of a multiaffine polynomial preserves this top coefficient. Cyclically consecutive distinctness suffices at this step, but we retain pairwise distinctness because fixing variables can make previously nonconsecutive lines adjacent in the next step. For a single remaining variable the matrix equation itself is injective.

Dividing by the top monomial gives a bounded list of terms

    1 = Σ c_J / ∏_{i∈J} x_i,           J nonempty,

with nonzero rational coefficients of height polynomial in p. Choose an inclusion-minimal sublist still summing to one. Take H₀ the product of the absolute reduced numerators of its coefficients. Dividing by H₀ gives a signed unit-fraction row for `1/H₀`, with **integral** denominators and no vanishing subsum. Apply Extension S in HU §4 with numerator 1, denominator `H₀` and row length at most `2^N`. Its count is uniform in `H₀`, so there are only subpower many such ordered rows since `H₀≤p^{O(1)}`. Even unconditionally their denominator sizes are polynomial by the elementary size lemma there. Thus for one retained term its nonempty product of unknown integers has subpower many possible values, all polynomial in p. The divisor bound fixes all its factors up to subpower many choices. Recurse; the depth and the number of sublists at each stage are bounded solely in terms of N. This proves the lemma (take the input ε sufficiently small at each of the boundedly many stages).

**Application.** Use original g coordinates and integral determinant-p relative matrices M,N′ at the two cells. Their entries are `O(p)`. Indeed in each overlap the two ideal quadrangles must have a transverse side crossing. Without such a crossing, a side entering the other quadrangle's interior would have both ideal endpoints at its vertices, hence be a diagonal. But relative matrices preserve colors modulo 2. Each side joins color 1 to 0 or ∞, whereas the diagonals join 0 to ∞ or 1 to 1. Thus neither boundary could enter the other's interior, forcing equality by the open overlap. They cannot coincide: the orientation-preserving symmetries of the standard quadrangle are the four cyclic rotations, generated projectively by `z↦(z−1)/(z+1)`, so the determinant square class would be 1 or 2, not the odd prime p. Straighten the two crossed standard sides to the imaginary axes by bounded integral unimodular maps. The resulting determinant-p matrix has columns of opposite slopes in the sense that their real projective points straddle 0; its determinant is the sum of two positive absolute products, bounding every entry by p.

For reduced words X,Y the identity is `M X (N′)⁻¹ Y⁻¹=I` in the lifts with diagonal entries 1 mod 4 (each relative chart is of the form `V⁻¹ diag(p,1) U` for the two tile matrices U,V). The line for a shear is its fixed cusp. Within either block the transported lines are distinct: two distinct run positions with the same letter would require the intervening subword to stabilize that cusp, impossible by freeness and the cyclic stabilizer in `Γ(2)/±`; different letters have different colors. Across the blocks they have different **types**. Undo the starting g chart and work on the original surface. In the X block each line is an endpoint of a private f slit (F-type). In the inverse Y block one reads backwards from the terminal g tile, since `M X (N′)⁻¹=Y`. The corresponding line is an endpoint of a private g slit (G-type). Free reduction in a tile tree only deletes traversals, so all these slits are still private. This proves distinctness and the claim by the lemma. The argument does not count signed paths with freely inserted backtracks.

## 6. Gap at the first pin (`0cc1444e7`)

The cheap-even supports above are *all* of them, not an adversarial supply. Even if `r=3,m=2` were granted, the one indispensable task here is to cross the parity obstruction in §1 or change type. The §4 example does not produce the two complementary pairs at a prescribed prime. For a different attack on the intersection case, look at the **unmarked edge corridor** in §1. At `r=3` every interval (2) contains it on its own retiming. Check whether two such intervals, one confined to each tape on different retimings, force a Type I exit at the crossing of their projected slits: their grid cuts must be incomparable whenever they could otherwise be used in succession, so the inverted rectangle of §2 is physical. A single shared projected label, without these two complementary completions on both sides, need not give a switch. I cannot show that such opposite loans exist or that the remaining crossing forces the opposite core.

## 7. Round two — opposite exceptional loans synchronize

Use normalized tapes throughout, keeping the labels f and g. Here is the precise class of loans. Use (3) with

    j=−1,   u,v,w,S,n,h,Z>0,     E=4uS−p,   W=4wZ−p,
    R=4nS−1,   q=4hZ−1,    d=pn−Ru>0,
    W>2d,               Y=(R+2S)/(W+2d)>2v/3.                      (5)

The class of **exceptional loans** is closed under reflection with traversal reversed (reverse both lists) and under tape exchange. In the displayed orientation the reversed g step `A⁻¹` must be taken at an f prefix `A^u B^i`, `0≤i≤v`. In the opposite orientation its position is counted from the other end. The model is the `K=1` exception of [ORDER](ORDER.md) §2 (other lane, pin `665ea4f18`), with [THREE](THREE.md) §3's middle-street positions (other lane, pin `aa274a9fc`). No need for the stronger `Y>v` or an upper bound on the other approach. We use only the displayed hypotheses and the paired matrix equation; the required consequences are verified below.

A return P **admits** the loan if on some actual retiming P traverses the **very same open dual edge**, forward, that the target uses backwards. Given a realizable target at that edge, only availability of its tail and head at the corresponding adjacent positions in P's prefix grid is needed: the §2 ordered-visit rule realizes the crossing there. No agreement with any further part of the target is required. We test two loans on opposite tapes. Their retimings, positions, exponents and orientations may be different, and neither of the direct switches in §3 is required to succeed.

**Theorem.** If the two tape words of P admit opposite exceptional loans on any two retimings, then, allowing the indicated loans to change position, they can be used on **one and the same retiming**. For P of odd degree `r₀>1` this constructs a strictly cheaper odd directed O-return; at degree three it gives degree one, hence Type II. Thus no minimum odd return of degree `r>1` admits such a pair. At a minimum this last conclusion follows from synchronization alone: by §1 item 2 each loan would have to reverse the unique unmarked occurrence of the common retiming, impossible on opposite tapes. The descent of §10 also covers non-minimal inputs.

The proof is not that any two separately available segments can be used in sequence. We locate the crossed slits in the **universal cover** and use determinant growth in two different directions depending on which endpoints interlace. The two types must not be interchanged: on the real boundary of the normalized charts the relative map has **negative** determinant.

### 7.1. Signed coordinates at the loan

From (4),

    E=W+4d,   u=nE+d,    w=hW−d,   q−R=4vd,
    vW=R+S+Z,    vE=q+S+Z.                                         (6)

For instance `pn−Ru=u−nE`, and `vW=4Z(vw)−vp` gives the displayed expression; the other follows by reversal. Write subscript 0 for parameters in the orientation with positive d. For a reversed list interchange `u,w; S,Z; n,h; E,W; R,q`, send `d→−d`, and use i measured from the **current** start, hence `i→v−i` in reversing. Equations (6) still hold. Put

    k=R+4id,     m₀=(v−i)W−Z=S−iE+k,
    N=[[2d,−k],[−W,−2m₀]],    A₀=W+2d,    B₀=k−2m₀.                  (7)

Here `m₀` is a local coordinate, unrelated to minimum cost. The relative matrix **at the tail of the forward loan edge** is N: after the inverse A on the target it is `(A^S B^n A⁻¹)⁻¹ H A^u B^i`. For an f loan use (7) with the tapes exchanged. All these targets have winding one by §3; the loan does not start at O by the top-left entry of N. Thus they qualify as targets for §1. The lifts of 0,1 at the ends of the g-A exit have f coordinates

    x₀=k/(2d),          x₁=B₀/A₀.

Below we need that `k>2|d|`. Indeed with the positive-d data, `3(R+2S)>2(R+S+Z+2vd)` gives `R+4S>2Z+4vd`, hence `R>2vd` since `4S≤R+1`; k ranges between the original R and q. Also `Y<2v` by (6). In the orientation of (5), `x₁=2i−Y`; after reversal, `x₁=Y−2(v−i)` with the **original** Y. In that last case `x₁>−1`: the open loan slit must meet the standard f quadrangle, while `x₀<−1`, so the other endpoint must be strictly to the right of −1. Equivalently before reflection it is `2i−1<Y` at the original position, also immediate from `x₀>1` there.

## 8. The conflict rectangle and its 0–0 crossing

On the prefix grid of P let the two forward loan occurrences be

    f: (α,β)→(α+1,β),           g: (γ,δ)→(γ,δ+1).                    (8)

If the end of one is ≤ the start of the other coordinatewise, take both on a single retiming by §2. Otherwise, reversing the whole picture with reflection if needed, `γ≤α, β≤δ`. The **entire** rectangle `[γ,α+1]×[β,δ+1]` is available by §2 applied to the two incomparable endpoints `(α+1,β),(γ,δ+1)`. Let X be the f word from γ to α, and Z′ the normalized g word from β to δ. These are positive, possibly empty. In particular the rectangle runs through `X A` and `Z′ A` on its two tapes.

Let C be the normalized relative matrix at `(α,δ)`, mapping the f chart to the g chart on the boundary. Give each loan its own data (7); call the matrices `N_g,N_f` with the loan tape always treated as the second one. Then

    C_g=C=N_g X,           C_f=p C⁻¹=N_f Z′.                       (9)

Indeed advancing the first tape multiplies on the right, and exchange acts by `M→pM⁻¹`. The last f and g slits **cross**: all four choices of sides occur in the four adjacent open cells. Their forward sides in the two charts are the half-disks on `(0,1)`. The real map C is decreasing on the projective circle in its oriented sense. Hence precisely one of the following holds, simultaneously on both sides of (9):

* `C_g⁻¹(0), C_f⁻¹(0) ∈ (0,1)`;
* `C_g⁻¹(1), C_f⁻¹(1) ∈ (0,1)`.

In fact if g's 0 lies inside the f exit, going right across that point *leaves* the g exit, so f's 0 is inside the g exit as well. If g's 1 lies inside, going right enters the g exit instead.

**Exclusion of 0–0.** Treat either side of (9), writing `C_τ=N U` for `τ∈{f,g}` and omitting the loan index on the parameters. The point `x₀=U(z)` for some `0<z<1`. Positive words send this interval into `(0,1)` or `(-∞,−1)` according to their first letter, by the two shear formulas. Since `|x₀|>1`, we have `d<0` and U starts with `B^a`, where `a>v−i`: the image is in `(−2a,−2a+1)`, and `x₀=−2(v−i)−R₀/(2|d|)` (R₀ in the original positive-d order). In the top row of `N U`, the absolute first entry is at most `2|d|`. Indeed the row annihilates `(z,1)` and its first entry in magnitude times the absolute denominator of `U(z)` before reduction equals `2|d|`, by determinant one. This denominator is at least one: reading from the right, B leaves it unchanged and `A^a` multiplies its magnitude by `|2a x+1|≥1` on both intervals just given.

On the other hand, after the initial `B^a` the bottom row is

    (−W, 2(S₀+(a−(v−i))W)),

since in this order `m₀=(v−i)W−S₀` with `S₀` the original S. Its second entry exceeds `2W`. Subsequent alternating runs starting with A cannot decrease its absolute value, by dominance of the newly updated entry. But the absolute second diagonal on either side of (9) is the absolute first on the other. The two inequalities in both directions contradict `W>2|d|` on each side.

## 9. The 1–1 crossing forces *both* terminal placements

Again write `C_τ=N U`. This time `x₁=U(z)`, `0<z<1`. Remove an initial `B^a` from U by advancing the loan's other tape by a positions. Indeed if `a>0`, then `x₁∈(−2a,−2a+1)` so only the positive-d orientation is possible by §7.1. We get `2(i+a)−Y∈(0,1)`, whence `i+a≤v` by `Y<2v`. The loan can still be taken at this new position: move the inverse A across those B's in the target, using the available rectangle to move on the two sides of the slit. The prefix and suffix still read the same words on their respective tapes. Equivalently the formula (9) just replaces N by `N B^a`. Do this independently on both sides. The remaining U's are empty or start A. Thus with the new i,

    0<B₀<A₀,      L=k−2d>0,       L>k/2,       k>L/2.               (10)

For `L>k/2` in the positive-d case use `i≥1`, `k=R+4id`; the last bound follows from `k>2|d|`.

**Initial ratios.** There are only the following options:

    ordinary:   B₀ ≤ 2L/3;
    terminal:   v=i=1,   m₀=−Z,    B₀<3L/2,   B₀≤5k/3,
                k+2L ≥ 2B₀−1.                                       (11)

To check this, use the original positive-d data R,S,Y for the next comparisons. If in the positive-d orientation `i≥2`, then `B₀=2i A₀−(R+2S)<(R+2S)/(2i−1)` since `Y>2i−1`. This is at most `5L/9` since `R≥3S` and `L≥R`. For the reflected orientation with `t=v−i≥1`, we have `Y<2t+1`, giving `B₀=R+2S−2t A₀<(R+2S)/(2t+1)≤5L/9`. With `t=0`, `Y<1` forces `v=1`.

It remains to check positive d with `i=1<v`. Here `Y<2` forces `v=2`. Then `B₀=Z+4d−S`, `L=R+2d`, so `3B₀−2L<Z+S−R` by `R+4S>2Z+8d`. For `n≥2`, `R>6S` implies `Z+S<R` by the same inequality. For `n=1`, `Z≤hZ=S+2d` gives `Z<2S` by substitution, hence `Z+S≤R` again.

In either terminal order use the **current signed parameters**. We have `k=q=4hZ−1`, `B₀=k+2Z`, `L=(q+R)/2`, `A₀=L+S+Z`. Since `S+Z≤(L+1)/2`, strict `B₀<A₀` gives `B₀<3L/2`; `k≥3Z` gives `B₀≤5k/3`. Also `nS≥Z`: for negative d use `nS=hZ−d`; for positive d use `A₀−B₀=S−Z−2d>0`. Thus `k+2L−2B₀=R−4Z≥−1`.

**Transport to the crossing.** For either matrix `C_τ=N U` put

    κ=|(C_τ)₁₂|,   L′=|(C_τ)₁₁+(C_τ)₁₂|,    B′=|(C_τ)₁₂−(C_τ)₂₂|.

By (9) the two κ's agree, and the two values `L′,B′` are exchanged. We have

    B′≤B₀,    L′≥L,     L′≥L+2k unless U=(AB)^s, s≥0.              (12)

For the first inequality start the row `(A₀,−B₀)` (difference of the rows of N). At any prefix its root is the image of z by the remaining word. Thus just before a B run the absolute first entry is strictly smaller than the second (root `<−1`), and just after, the new absolute second entry is strictly smaller than that first (root in `(0,1)`). An A run leaves the second entry alone. Hence the inequality is strict if any B occurs.

For the other inequalities start the row `(2d,−k)=(k−L,−k)`. A block `A^a B^b` takes it, up to sign, to `(t,−k′)`, where

    t=L+(2a−1)k,      k′=2bt−k,      L_new=k′−t=(2b−1)t−k.

Hence k increases, L never decreases and a nonunit a or b increases L by at least `2k`. A final unpaired `A^a` gives absolute row sum `L+2ak`. This proves (12).

It follows that **neither side is ordinary**: otherwise one ratio `L′/B′` is at least `3/2` and the other strictly greater than `2/3`, whereas their product is one. On both terminal sides we must have `U=(AB)^s`: otherwise `L+2k>(2/3+6/5)B₀` by (11), again impossible. In fact if one exponent s is positive, so is the other. With `s>0`, `κ≥k+2L≥2B₀−1` and `B′≤B₀−1`. But an empty opposite word would give `κ=k_other<2L_other=2B′`.

If both are empty, the adjusted loans share a tail, and each target after reversing its one step can start on the other tape with A (the remaining power `A^w` since `i=v`). Thus move the f reversal past the first such g step using the last square of the rectangle. On P one can now take the g loan and then the f loan. This last interchange may take the reversed edge out of the original middle street into the first letter of the last A-run; the two signed tape words are unchanged. So a conflict could persist only with `s≥1` on **both** sides.

## 10. The last rectangle is not physical

The **other end** of the rectangle matters. On the adjusted rectangle the words from its lower-left corner to the last two slits are `X=(AB)^{s_g}, Z′=(AB)^{s_f}`, `s_g,s_f≥1`. In particular directly before the adjusted g loan at the upper-left corner, with its f tile held fixed, the last g step was **B**. This follows by going straight up the left edge of the rectangle; it is not an assumption about the supplied interleaving. Such an entrance requires the open f tile, transformed by `N_g`, to meet the g side `[1,∞]` (the B entrance).

But at that corner the terminal case of §9 gives

    N_g=[[2d,−k],[−W,2Z]].

Its real images of `0,∞,−1,1` are respectively

    −k/(2Z),    −2d/W,    (−2d−k)/(W+2Z),    L/(W−2Z).

All four are strictly below 1. Indeed `W>2|d|`, `k>2|d|`, and `W−2Z=L+(A₀−B₀)>L>0`. Thus the entire open ideal quadrangle lies strictly to the left of the vertical at 1, by convexity. This contradicts the required crossing. In particular the alternating algebraic rectangle is not a license to use a signed edge without checking the actual tile.

**Actual descent.** On the common retiming write `P=P₀ e₁ P₁ e₂ P₂`, with targets `T_i=U_i e_i⁻¹ V_i` in that order. Then

    P₀ V₁,      U₁ P₁ V₂,      U₂ P₂

are three nonempty directed O-returns (both arms of each target contain letters), of total winding `r₀+2` by the period homomorphism, or simply cancellation of the edge cochains. If `r₀>1` is odd, at least one is odd. If just one, the other two cost at least two each, and if all three are odd their minimum is at most `(r₀+2)/3`. Either way a smaller odd return is explicitly obtained, proving §7.

**Outstanding bridge.** This removes the ordering issue for the indicated class of *opposing* single-edge loans, at the true odd minimum, not only for a Fricke-symmetric path. It does not supply the loans. By §2 one route would be to force opposite one-letter gaps in the prefix and suffix data from complementary cheaper returns, verifying (5) at each gap. Even existence of the two signed tape pairs away from that path would not locate their reverse edges on it. In particular I cannot start this argument in the absence of cheaper even returns, nor handle arbitrary multi-run gaps or force a Type I exit from the common cut. No proof of ES.
