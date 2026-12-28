# CORRIDOR — the unmarked part of every retiming

## §0

Result: On a minimum odd directed return, at most four cheaper directed returns determine **all** marked occurrences over all retimings. Each boundary corner has one switch. Two incomparable corners are attached either inside runs (one pure arm) or at simultaneous switches (a mixed pair then forces a unit initial block and a large determinant coordinate). With both antichains of the same kind, separate projected coverage forces exact double touch.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [SPLICE](../z120/SPLICE.md) §1, [SWITCH](../z121/SWITCH.md) §2 and [LOAN](../z122/LOAN.md) §§1–2 (precise uses below).

Scope: Full undeleted prime graph. The minimum here is **not** restricted by symmetry, cell, supply or interleaving. The conclusion in the nontrivial case is subject to that minimum exceeding one; no assertion that this ever happens, no ES or eventual ES claim.

Review: none

Triage: NULL

STATUS delta: none

|Screen|Test|
|---|---|
|F1 odd squares|The input odd return uses the nontrivial theta character (EISEN (5)); none on units at odd squares.|
|F2 numerator eight|The two width-two shears give four; no requirement that an eventual solution have even ET multiplier. No transfer at 241; 131 outside the prime class.|
|F3 composite 4545|Prime-level cell, private slit and projected portal geometry (EISEN §8, SWITCH §2); no inference from the odd word alone at 4545.|
|F4 restricted|A directed return paying one gives **full** Type II, not merely ★ or `II₁`. No claim to cover 409 by ★ or 3361 by `II₁`.|

## 1. Matches, not just projected marks

Work at a fixed prime `p≡1 (4)`. Use the normalized positive tapes of SPLICE §1:

    A=[[1,0],[2,1]],   B=[[1,−2],[0,1]],   H=[[0,1],[p,0]],    H F=G H.

They start and end A on any nonempty directed O-return; winding is the number of switches on the two tapes together divided by four (EISEN §§6,8,10). Let P have **minimum odd winding** r. Existence uses EISEN §8. If `r=1`, EISEN §6 pays Type II. Suppose `r>1`. Call all nonempty directed O-returns of winding `<r` donors. They have even winding. There need not be any in the argument. Use LOAN §1's marks: an edge downstairs belongs to some donor. Similarly mark cells belonging to donors. In the prefix grid of P a cut is a pair of prefix lengths in **letters**, called feasible if simultaneously realizable by an actual retiming. At comparable feasible cuts one may travel between them in order on a retiming; between incomparable feasible cuts the entire rectangle is feasible (LOAN §2). The labels of an edge include the other tape's position, not just the projected slit.

For C a donor let `a(C)` be its longest common prefix lengths with P, independently on each tape. For D let `b(D)` be the lengths of P minus the longest common suffix lengths with D. As in LOAN §2, `a(C), b(D)` are feasible by the median argument, also available on the donors at the corresponding matches. The matches are proper on **both words being compared on each tape**. Indeed a whole projected prefix would be a projected O visit, hence an actual O visit after retiming by SWITCH §2. An internal O visit on P splits off a cheaper odd return. A whole P prefix on the donor costs at least r: the other word up to that visit is forced by the first. Equality on one whole tape forces equality of the pair. The suffix case follows by reflection and reversal. Thus all prefix and suffix matches have positive length (shared A) with a genuine divergence.

**Mark rule.** On the feasible grid put

    L = {z : z≤a(C) for some donor C},     U = {z : z≥b(D) for some donor D}.

The sets are disjoint. A cell at z is marked iff `z∈L∪U`. An occurrence `x→y` is marked iff `y∈L` or `x∈U`. In particular on **each** retiming the unmarked edges are one nonempty contiguous interval, the whole path if there are no donors.

For the proof use the integral period cochain of EISEN §10. The two endpoints on P are immediate (marked exactly if there is any donor). At an interior marked z on P, compare the cost of the donor's prefix reaching z to that of P. If the difference is even, replacing P's prefix by the donor's cannot save, by odd minimality. Thus P's prefix followed by the donor's suffix is a donor, giving `z∈L`. If odd, the donor's suffix differs in cost from P's suffix by an even amount; interchange prefix and suffix in the argument, giving `z∈U`. For an edge do exactly the same comparison, retaining the shared edge, since the prefix cost differences at the two ends are equal. Conversely any indicated mark is realized by retiming the matching donor using the same two prefix or suffix words and open cells, as in LOAN §2. If `b(D)≤a(C)`, crossing them gives a directed odd return of cost `ν(D)+ν(C)−r<r` (LOAN §2). This proves disjointness. The interval assertion follows by monotonicity on every retiming.

In particular, the occurrences of a specified letter of P (fixed index, **not** arbitrary recurrences of the downstairs slit) are all unmarked exactly for indices

    max_C a(C)_τ < i ≤ min_D b(D)_τ,       τ=f or g.                    (1)

Use the endpoints 0 and the tape length for empty donor sets. Outside (1) at least one retiming marks the letter by going through the relevant match. Inside (1) it is a compulsory projected reversal in any single-stretch target at the minimum by LOAN §1. Marks on different retimings need not be simultaneously usable.

## 2. Two sides, four donors

Write `F_C, G_C` for C's word matrices. In the real projective boundary, use ideal test points

    S=−1,       T=F_P(1),       T_C=F_C(1),       S_D=F_P F_D⁻¹(−1).

These record which sides of finitely many slits are used, not proposals to cross at an ideal point. On the other tape the test points transform by H, which **reverses** circular order. All forward terminal points in their own starting charts have positive inputs on both tapes. Similarly initial points read from the ends use negative inputs. In particular S and T lie strictly on the initial and terminal sides, respectively, of *every* slit traversal of P: in either tape A sends both `(0,1)` and `(−∞,−1)` into `(0,1)`, B into `(−∞,−1)`, and A sends positive inputs to `(0,1)`. For inverse letters the two entrance intervals are `(-1,0)` and `(1,∞)`; the analogous assertion starts with inverse A at a negative input.

Call the increasing arc from S to T the left side, the other the right side (each ordered from S to T). A prefix donor C is left if `T_C<T` and right otherwise. A suffix donor D is left if `F_rev(D)(1)<F_rev(P)(1)`, where rev reverses both words, and right otherwise. These are precisely the sides of `T_C,S_D`: in the terminal chart S and `S_D` become `−F_rev(P)(1)` and `−F_rev(D)(1)` by `rev(F)=diag(−1,1)F⁻¹diag(−1,1)`. These comparisons are strict by the proper divergences and the disjoint exit intervals.

**Order rule.** On each side the a-cuts form a chain; the b-cuts form a chain; and **every a-cut precedes every b-cut on that side**, weakly in both coordinates, strictly in at least one. Hence there are at most two maximal a-cuts and two minimal b-cuts, realized by at most four actual donors.

Indeed each traversed slit of P has one endpoint on each arc. For an a-cut the letters counted are exactly those with slit endpoint on that arc before `T_C`: a shared traversal separates S from `T_C`, whereas after divergence `T_C` is strictly outside all further exit intervals in that tree. For a b-cut count those before `S_D`, by reversing the suffix test. This is a simultaneous ordering even across the two tapes; coincident endpoints on one tape cause no issue. Reverse order of `T_C,S_D` would give `a(C)≥b(D)`, excluded in §1. Equality of both counts is excluded as well. The grid is finite.

**Switch rule.** At any left a-cut P switches on f but not g, and the donor switches on g but not f. On the right exchange f and g. Here a switch at index i is between letters i and `i+1`. The identical statements hold at b-cuts, with indices in P and the aligned suffix.

To see this, in one tape rotate the chart after the common prefix so the preceding letter is A: apply `z↦−1/z` for a preceding B. This rotation exchanges both letter names, preserves circular order and permutes the four sides of the quadrangle. Starting from the incoming point in `(-1,0)` in the new chart, the two forward exit intervals occur in the order `(0,1)`, `(−∞,−1)`, that is, continuation then switch. So a left donor (earlier terminal point on f) continues on f, P switches. The g order is reversed. For suffixes apply the same proof to rev. In particular a prefix corner and suffix corner at the same f or g coordinate must have the same side.

## 3. Fork arithmetic

Suppose two a-cuts are incomparable. Take their meet z, the coordinatewise minimum, and their join w, the maximum. All of `[z,w]` is physical by §1. P and both donors pass through z. On each tape rotate the chart there, independently, to name P's **next** letter A.

Let X,Y be the f,g words from z to w, with initial runs `A^k,A^l`, respectively. A fork is one of two kinds:

* **Inside.** P's previous letter is A on both tapes. The left a-cut is the f maximum and the right a-cut the g maximum. X,Y start inside runs and end at switches of P. The relative map from f to g has, up to sign, the form

      M=[[a,b],[c,−d]],   a,b,c,d>0,   c>a+b+d,   p=ad+bc.            (2)

  **At least one of X,Y is a single run.** More precisely if X has a B after k initial A's then `2kd>c` and `d>(2l−1)(a+(2k−1)b)`; exchange `a,d` and `k,l` for the other case.
* **Switching.** P's previous letter is B on both tapes. The assignments are reversed: the right a-cut is the f maximum and the left a-cut the g maximum. X,Y start at switches and end inside runs. The form is

      M=[[a,−b],[c,−d]],   a,b,c,d>0,   p=ad−bc,
      b<min(a,d),          b+|a−d|<c<a+d−b.                          (3)

  If neither arm is pure, then `min(k,l)=1` and `p<(2kb−a)(2lb−d)<b²`.

The same conclusions apply to a suffix antichain in reversed coordinates.

**Proof.** In the new coordinates the three continuations at z are `A/A, A/B, B/A`: on each tape the shorter match diverges there, and the longer one continues. Use the same ideal test points as in §2. The switch rule on the two incomparable corners shows that the previous letters at z agree: each coordinate of z comes from a different one of the opposite sides, so the two switch indicators at z are equal. Those at w are both the opposite. This also proves the side assignments. The matrix M is the relative matrix of SPLICE §1 with possibly independent integral rotations on the left and right, hence integral of determinant `−p`. On f start the circle at the incoming point (in `(-1,0)` or `(1,∞)`). The `A/A` and `A/B` points are in `(0,1)` and the `B/A` point in `(−∞,−1)`. On g the `A/A` and `B/A` points are in `(0,1)` and `A/B` is in `(−∞,−1)`. In particular the interval between `A/A` and `B/A` on f **avoiding the incoming point** maps into `(0,1)` on g. It contains the entire entrance interval opposite to the incoming one. The analogous statement holds on the other tape.

**Inside.** Both M and its inverse send `[1,∞]` into `(0,1)`. Normalize the lower left c positive, so evaluating both maps at infinity gives `0<a,d<c` in (2). The incoming point in `(-1,0)` maps into `(-1,0)`, forcing `b>0`; then `M(1)<1` gives `c>a+b+d`. The `A/B` point on f has `0<x<d/c` by `M(x)<−1`. If X contains a B, it is shared through `A^k B` with this donor, so `x>1/(2k)`. The terminal `A/A` point on f has `0<x_P<1/(2k−1)` with `0<M(x_P)<1/(2l−1)`; thus

    c>(2k−1)d+(2l−1)(a+(2k−1)b).

Combining gives the second inequality asserted for a mixed X. This also rules out both mixed: `2kd>c, 2la>c` would make the first two linear terms alone exceed c.

**Switching.** Now both maps send `[-1,0]` into `(0,1)`. Normalize the lower right `−d` negative. At zero this gives `0<b<min(a,d)` in (3); at `−1` it gives `c>b+|a−d|`. If `c≥a+d−b`, M maps every real `x>1` below one: `c>d` and `cx−d>ax−b`. This contradicts the incoming pair. Again the `A/B` point on f must satisfy `M(x)<−1`, which puts it strictly between `(b+d)/(a+c)` and `d/c`. On assuming both arms mixed, the first B shadow gives

    (b+d)/(a+c) < x < 1/(2k−1),       (b+a)/(d+c) < 1/(2l−1)

by exchange. Adding the cross-multiplied inequalities forbids `k,l≥2` simultaneously by (3). The `A/A` point has

    1/(2k)<x_P<b/a,        1/(2l)<M(x_P)<b/d.

Indeed its f coordinate precedes the `A/B` point in `(0,1)` since the incoming point lies on `(1,∞)` and the `A/A` point is the middle one of the three in the order cut at the incoming point; equivalently the `A/B` branch is the right prefix donor (larger terminal point on f). Thus `x_P<d/c`, and positivity gives `x_P<b/a`. The assertion on g follows by inversion, or monotonicity on `[0,x_P]`. Also `b/a<x<1/(2k−1)` and symmetrically `b/d<1/(2l−1)`. Hence `0<2kb−a,2lb−d<b`. Finally `M(1/(2k))>1/(2l)` gives `4klb−2kd−2la+c>0`, proving the product inequality by `ad−bc=p`. ∎

## 4. Separate coverage

If there is no index (1) on either tape, at least one of the two boundaries must have incomparable corners, by disjointness. If **both** have two incomparable corners of the **same kind** in §3, the maximum prefix and minimum suffix-start on each tape come from the same side: the reversal for the suffix converts maxima into minima, preserving the left/right convention of §2. Hence §2 gives

    max_C a(C)_τ ≤ min_D b(D)_τ,     τ=f,g.

Absence of (1) now forces both equalities. The common pair of indices is a physical cut (the prefix join and suffix meet), and P switches on both tapes there in the inside case, neither in the switching case. Conversely if both boundaries are two-corner but of **different kinds**, absence of (1) forces strict overlap on both tapes: equality is excluded by the switch rule, since the corresponding sides differ. The latter case is not ruled out here.

No hypothesis of complementary donor costs was imposed on these results. If `r=3` and donors exist, every donor has cost two, so LOAN §2 turns the extremal pairs on each covered tape into actual backwards loans on the opposite tape. None of the coverage tests has yet been forced, and a compulsory projected reversal is not itself a Type I solution or a shorter directed return.
