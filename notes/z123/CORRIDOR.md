# CORRIDOR — the unmarked part of every retiming

## §0

Result: On a minimum odd directed return, at most four cheaper directed returns determine **all** marked occurrences over all retimings. Each boundary corner has one switch. Two incomparable corners are attached either inside runs (one pure arm) or at simultaneous switches (a mixed pair then forces a unit initial block and a large determinant coordinate). With both antichains of the same kind, separate projected coverage forces exact double touch. **§5:** on any odd O-return P of winding r, take directed O-returns C,D with `ν(C)+ν(D)=r+1` and proper matches with P on both words and both tapes. If the prefix and suffix matches touch strictly inside an A-run of P on one tape and leave an A-block gap of length m on the other actual normalized tape, `m≥3` is impossible at every r and `m=2` forces `r≥9`. **§6:** with B in place of A and `m≥2`, winding three is impossible.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–6, [SPLICE](../z120/SPLICE.md) §1, [SWITCH](../z121/SWITCH.md) §2 and [LOAN](../z122/LOAN.md) §§1–3 (including its signed-winding input from [WINDSEMI](../z116/WINDSEMI.md) §§5,18). §§5–6 extend the centered argument of [THREE](../z122/THREE.md) §§9–11 without its symmetry assumption.

Scope: Full undeleted prime graph. The minimum in §§1–4 is **not** restricted by symmetry, cell, supply or interleaving. The nontrivial case there assumes that minimum exceeds one; no assertion that this ever happens. §§5–6 require actual complementary donors and proper matches, not global minimality. §5 does not treat B gaps (§6 is separate) or recover THREE §9's `r≥8n+1` dependence. Neither theorem covers a touch at a switch, a multi-run gap or strict overlap rather than touch. No ES or eventual ES claim.

Review: cross-model [Opus §§0–5](../../data/z123/xreview/REVIEW_CORRIDOR_OPUS.md) (`a1e9f6650`, verdict on `b5e0be5dd` superseding `545fa55ee`): ACCEPT-WITH-FIXES, required items 1–7 addressed. Hand review line by line, independent bounded §3 interval checks, §5 displayed-orientation symbolic algebra, random slope checks and a small signed-target search (no feasible split found; budget test not exercised). No re-audit of upstream inputs, prime realization or tape-exchanged §5 computations. This first review excludes §6; fixes at `0b659f265`.

§6 review: cross-model [Opus C](../../data/z123/xreview/REVIEW_CORRIDOR_OPUSC.md) (`81a78a92e`, only `b5e0be5dd..6fe41a868`: §6, its §0 edits and §5 end mark): ACCEPT-WITH-FIXES, F1–5 addressed. Line-by-line §6 review, symbolic and Gröbner checks, bounded signed-target and center enumeration, numerical slope sampling. The earlier sections (including (5) and the switch bounds) were interfaces only, with a random rotation check; no audit of upstream inputs or actual paths and donors realizing the hypotheses. Neither audit covers subsequent edits.

Triage: NULL (§§1–4); BARRIER-SCOPED (§§5–6, merge with THREE §§9–11 touch in FRONTIER §6)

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

For C a donor let `a(C)` be its longest common prefix lengths with P, independently on each tape. For D let `b(D)` be the lengths of P minus the longest common suffix lengths with D. As in LOAN §2, `a(C), b(D)` are feasible by the median argument, also available on the donors at the corresponding matches. The matches are proper on **both words being compared on each tape**. Indeed a whole projected prefix would be a projected O visit, hence an actual O visit after retiming by SWITCH §2. An internal O visit on P splits off a cheaper odd return. Conversely, if P's f word is a proper prefix of C's, retime C at the projected O using the same portal lemma. This splits `C=C₁C₂` with `f(C₁)=f(P)`, hence `γ_{C₁}=γ_P` by injectivity and `ν(C)=r+ν(C₂)>r`, impossible. The other tape works identically. Equality on one whole tape forces equality of the pair. The suffix case follows by reflection and reversal. Thus all prefix and suffix matches have positive length (shared A) with a genuine divergence.

**Mark rule.** On the feasible grid put

    L = {z : z≤a(C) for some donor C},     U = {z : z≥b(D) for some donor D}.

The sets are disjoint. A cell at z is marked iff `z∈L∪U`. An occurrence `x→y` is marked iff `y∈L` or `x∈U`. In particular on **each** retiming the unmarked edges are one nonempty contiguous interval, the whole path if there are no donors.

For the proof use the integral period cochain of EISEN §10. The two endpoints on P are immediate (marked exactly if there is any donor). At an interior marked z on P, write `P=P₁P₂, C=C₁C₂` split at this cell and compare the costs of `C₁` and `P₁`. If the difference is even, replacing P's prefix by the donor's cannot save, by odd minimality. Thus the splice `P₁C₂` costs at most `ν(C)` and witnesses `z∈L`. If odd, the donor's suffix differs in cost from P's suffix by an even amount; interchanging prefix and suffix makes `C₁P₂` the donor witnessing `z∈U`. For an edge do exactly the same comparison, retaining the shared edge, since the prefix cost differences at the two ends are equal. Conversely for `z≤a(C)` both tiles at z coincide for P and C in a common starting lift, so feasibility transfers to C. Retime through z using the same prefix; the suffix case uses a common terminal lift, and one can retain a specified edge of the shared part as well (LOAN §2). If `b(D)≤a(C)`, crossing them gives a directed odd return of cost `ν(D)+ν(C)−r<r` (LOAN §2). This proves disjointness. The interval assertion follows by monotonicity on every retiming.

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

Suppose two a-cuts are incomparable. Take their meet z, the coordinatewise minimum, and their join w, the maximum. All of `[z,w]` is physical by the rectangle rule of LOAN §2. P and both donors pass through z. On each tape rotate the chart there, independently, to name P's **next** letter A.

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

No hypothesis of complementary donor costs was imposed on these results. At `r=3` with donors, each donor costs two. In the double-touch case, for either tape τ take C realizing the maximum prefix and D realizing the minimum suffix-start on τ. These same-side cuts satisfy `a(C)_τ=b(D)_τ`, and `a(C)<b(D)` on the other tape by disjointness. Thus the actual loan of LOAN §2 reverses only the interval on that other tape. None of the coverage tests has yet been forced, and a compulsory projected reversal is not itself a Type I solution or a shorter directed return.

## 5. An asymmetric inside touch with a long A loan

Here P is **any** odd O-return of degree r, not necessarily minimizing. Take nonempty directed O-returns C,D of total degree `r+1`, with all the matches in §1 proper on both words and both tapes. Suppose the f prefix of C and suffix of D **touch** on P: `a(C)_f=b(D)_f`. The g tape has an uncovered block of A's of length `m≥2` (indices from `a(C)_g+1` through `b(D)_g`). We may exchange f and g. Both words are the actual normalized tapes; one must not change the meaning of A by exchanging the portals. For this theorem we **assume** the f touch lies strictly inside an A-run of P. By the switch rule, which needs only proper matches, both g boundaries are switches and the block is a full A-run.

**Theorem.** Under these hypotheses `m=2` and `r≥9`. No Fricke symmetry of the two words, the midpoint or the donor pair is required.

### 5.1. The signed target and the two slopes

Cut the loan as in LOAN §2. Explicitly the matched cuts are ordered on P, so realize them in order and reverse the g interval between them after the prefix of D, before the suffix of C. This signed target has winding one by cancellation. The negative A-run on g survives in full: proper divergence gives adjacent B's on both sides. The f tape is positive and the f join merges two powers of the letter opposite to the one at the touch on P. By LOAN §3, the tapes are

    F=A^x B^t A^w,      G=A^S B^n A^(−m) B^h A^Z,

all displayed variables positive integers. Here S is an exponent, not the §2 test point, and m is the gap length, not LOAN's minimum cost. The relative matrix M below is taken at the loan center, not the fork of §3. Apply LOAN §3 (4) with dictionary `(u,v,R,q,j) → (x,t,q,q′,−m)`; our j below will instead count letters remaining at the center. Write

    q=4nS−1,   q′=4hZ−1,    d=pn−qx=q′w−ph,    q′−q=4td,
    E=4xS−p,   W=4wZ−p,     E=W+4md,   x=nE+d,    w=hW−d.             (4′)

For example `tE=q′+S+Z` and `tW=q+S+Z` would be the equations for `m=1`; for general m they read `tE=mq′+S+Z`, `tW=mq+S+Z`, by substitution into LOAN (4). In particular `E,W>0`. Also `d≠0`, since otherwise `q|p` by coprimality with n, impossible mod four.

Split the g block on P into l and j letters in forward order, with `l,j≥1`, `l+j=m`. Take the center cut with those l letters read and j remaining, keeping f stationary. In the signed target the same center occurs after reversing j letters. The adjacent letters on P are A in both charts. Write the relative matrix up to sign as

    M=[[u,b],[c,−v]],          p=bc+uv.

The incoming and outgoing ideal point pairs of P from §2 in these charts are

    (−1/I,−1/J),   (1/I′,1/J′),    I,I′>1,   J=2l−1+e,   J′=2j−1+e′,
    0<e,e′<1.

Indeed the whole g block has B before and after. On reading the prefix backwards into its own chart, the preceding B gives an argument above 1 and `A^(−l)` sends it into `(-1/(2l−1),−1/(2l))`. Read the future by reflection for the other end. Thus

    c=bIJ−uJ−vI=bI′J′+uJ′+vI′,
    p=(bI−u)(bJ−v)=(bI′+u)(bJ′+v).                                  (5)

For later use put `s=I−1, s′=I′−1`. For the four numbers `s,e,s′,e′` one has lower bounds `1/(N+1)` with N respectively the numbers of switches on the corresponding f,g prefixes and suffixes of P. They sum in N to `4r` (no switches at this center). To see the bounds, the magnitude of the reciprocal for a last A, or the magnitude for a last B, is a negative continued fraction of the doubled run lengths read backwards, with the innermost digit increased by a positive amount because the initial test point is negative. At a first A-run alone this is `2k+1/|z|`, `z<0`. Each next run sends the old quantity a to `2k−1/a`. Replacing the first digit by two and every subsequent digit by two, except retaining the true doubled final length, gives at least that final digit minus `N/(N+1)` by induction. Reflection gives the same bounds on the suffixes.

### 5.2. The central reading

The f join merges B's. Write `t=i+i′`, `i,i′≥1` for the split. At the center use

    M=−(A^S B^n A^(−j))⁻¹ H A^x B^i.

This is the actual relative matrix up to sign by the cut construction. Direct multiplication gives

    u=−2d,  b=q+4id=q′−4i′d,  c=E−4jd,   v=−2(S−ic+jq),
    q=b+2iu,   q′=b−2i′u,   ic=S+jq+v/2,    i′c=Z+lq′−v/2.           (6)

The last identity follows by reversal, which simply negates u,v. Thus `b>0` and `|u|<b/2` by positivity of `q,q′`. As these are at least three, and `d≠0`, `b≥7`.

### 5.3. No symmetry needed to control the center

Normalize `U=u/b, V=v/b, R=c/b`. By (5), `J−V>0, J′+V>0`; in particular `−2j<V<2l`. The two bounds on R from (6), using `Z≤(q′+1)/4`, `S≤(q+1)/4`, are

    R ≤ (l+δ−V/2)/i′ − 2(l+1/4)U ≤ l+δ−V/2 − 2(l+1/4)U,
    R ≤ (j+δ+V/2)/i  + 2(j+1/4)U ≤ j+δ+V/2 + 2(j+1/4)U,
    δ=(b+1)/(4b)≤2/7.                                               (7)

Both numerators being divided are positive. Compare the first line with (5) at entry and the second at exit. This gives

    e(1−U)+s(J−V) ≤ 1−l+δ−3U/2+V/2,
    e′(1+U)+s′(J′+V) ≤ 1−j+δ+3U/2−V/2.                            (8)

The left sides are positive. Addition forces `l=j=1` since `2δ<1`. Moreover `|3U−V|<2δ`. By (5), `R>1+|U+V|` since each expansion has strictly positive remainder on the left of (8); (7) now gives `|U+V|<δ`. Thus `|U|<3δ/4<1/4`, `|V|<5δ/4<3/8`.

If `r≤7`, the four switch denominators from §5.1 have sum at most 32. The sum of the left sides in (8) equals

    e(1−U)+s(1−V)+e′(1+U)+s′(1+V)+se+s′e′.

By Cauchy the first four terms total at least

    (√(1−U)+√(1+U)+√(1−V)+√(1+V))²/32 > (1.984+1.963)²/32;

these decimal lower bounds at `1/4,3/8` follow by squaring. Also `se+s′e′≥1/32` by AM–GM on each pair of denominators, then convexity. Together this is greater than `16/31`.

But (8) gives at most `2δ≤4/7`, even before retaining the following savings in (7). If i or i′ exceeds one, the loss from that division alone is at least `(1+1/4−3/16)/2=17/32`. Hence `i=i′=1`. If n or h exceeds one, the loss from `S=(q+1)/(4n)` or `Z=(q′+1)/(4h)` is at least `(1−2|U|)/8>1/16`, again impossible. Thus `n=h=1` and subtracting the last two equations of (6) gives `4u+v=Z−S=−u`. Hence `4|U|=|U+V|<δ`; since `|u|≥2`, this requires `b>31`. Now `2δ≤16/31`, the final contradiction. ∎

## 6. The corresponding B gap at r=3

**Theorem.** Under §5's proper-match and complementary-cost hypotheses, if f touches inside B and g leaves a pure B gap of length `m≥2`, then `r≠3`. In particular at the hypothetical global odd minimum three, an inside touch cannot leave a multi-letter pure gap of the **same letter**. This says nothing about a touch at a switch, a one-letter gap, or mismatched letters.

By the §2 switch rule both g boundaries are switches, so on P the gap is a **full** B-run flanked by A's. As before, the signed target F,G merges on f (now A) and has a surviving `B^(−m)` on g. Rotate **both** charts by `L=[[0,−1],[1,0]]` just at the center. This exchanges the letters and gives (5) with `J=2l−1+e`, `J′=2j−1+e′`. Read the four switch bounds in the **unrotated** charts, where the initial test points are negative: §5.1's last-B magnitudes become the reciprocals in the rotated charts, so the bounds transfer. The actual tape names below are those before rotation. In these charts choose the sign so `c>0`. Then

    |u|<b,     |v|<c,     c>(2l−1)(b−u)−v,     c>(2j−1)(b+u)+v.       (9)

Indeed in addition to the incoming and outgoing P points we have the forward endpoint of C and backward starting point of D in the center charts. The first is at `x<−1` on f (the retained C tail starts in the rotated letter B), with image y negative of magnitude less than `1/(2l)`: the g reading **from** the center begins with l inverse rotated A's followed by a positive rotated B. The second has `x>1` and `0<y<1/(2j)` by reversal. Thus the four points in increasing order are the C point, P incoming, P outgoing, D point. M reverses the cyclic order. From the negative incoming image `−1/J` to the positive outgoing image `1/J′` the decreasing arc passes through infinity, so `M⁻¹(∞)∈(−1/I,1/I′)`. Thus `c≠0` and the pole `v/c` lies strictly between −1 and 1. Hence `|v|<c` and the numerator `ux+b` is positive at both outside points, giving `|u|<b`. Now (5) gives `bJ−v,bJ′+v>0`; substituting `I,I′>1` there proves (9).

### 6.1. A pure prefix on both signed tapes is impossible

By LOAN §3 the tape lengths in runs are 3 and 5 in some order. Orient by reversal so G starts `A^S B^(−m)`. In the case of three runs on G we may choose either end. Suppose F through its join is just `A^i`, so the **whole** initial run is `A^x` with `x≥i+1`. The center is represented by

    −A^j L⁻¹ (A^S)⁻¹ H A^i L,
    u=2S,   b=p−4iS,   c=1+2ju,   v=2i−2jb.

The sum of (9) gives `m(b−u)<b+1`, and the first lower bound gives `2i>(2m−1)(b−u)−1`. Thus `b≤4S` by `m≥2`, and `E=4xS−p≥4S−b≥0`. E is odd, hence `E≥1`. We obtain

    2(x+mE)+b > (4m+2)S+1.                                         (10)

Indeed substitute `2i≤2x−2` and add `2mE≥8mS−2mb`.

If `G=A^S B^(−m) A^y B^h A^Z`, write `F=A^x B^t A^w`. The equations of LOAN (4) give

    tE=S+Z−y(4hZ−1),       t(x+mE)=hZ+mS.

In particular `S>2hZ` since `4hZ−1≥3hZ`. Thus the left side in (10) is below `(2m+5)S`, impossible. If instead G has three runs, put `F=A^x B^t A^k B^z A^w`, `Q=k(4zw−1)−w`. Comparing `F₁₁=G₂₂` and `F₂₁=pG₁₂` gives `tQ=mS+zw`, `x+mE=Q`. Since `3zw≤Q+1` this gives `2Q≤3mS+1`, also contradicting (10).

### 6.2. The other prefixes

At any end where G starts `A^S B^(−m)` and F through the join is `A^x B^t A^i`, put `E=4xS−p, q=4tx−1`. Multiplying `A^j L⁻¹ (A^S)⁻¹ H A^x B^t A^i L` gives

    u=2(tE−S),  b=E−2iu,   c=q+2ju,   v=2(iq−x−jb).                 (11)

The sign here will be verified in each use. First suppose G has five runs as in §6.1. The F join must be in the last run by §6.1. With `q′=4hZ−1` we have `u=−a`, `a=2(yq′−Z)>0`, `q=q′+2ma`, by the two displayed identities just after (10). Thus `c=q′+2la>0`, verifying the sign. Since `Z≤(q′+1)/4` and `y≥1`, `a≥(3q′−1)/2`, hence `q′≤3a/4` as `q′≥3`. Also `yq′−Z≥3Z−1≥2`, so `a≥4`. Summing the two inequalities in (9) gives `(m−1)b<q′+ma`. But the second alone, with (11), gives

    2x+b>(2i−1)q+a≥q′+(2m+1)a.

Using `2x≤(q+1)/2`, this requires `b>q′/2+(m+1)a−1/2`, which exceeds `(q′+ma)/(m−1)` already for `m=2` (use `q′≤3a/4` and `a≥4`) and still more for larger m. This excludes the five-run G case.

Thus at **any r**, G has three runs and the F join lies in the middle A-run by §6.1 at both ends. Write `F=A^x B^t A^k B^z A^w`, `G=A^S B^(−m) A^Z`. Apply (11) at the reversed data `(w,z,k−i,Z,l)` in place of `(x,t,i,S,j)`, denoting the results by primes. Direct multiplication gives

    L⁻¹ B^(−l) A^Z H (A^(k−i) B^z A^w)⁻¹ L = [[−u′,b′],[c′,v′]].

The left side uses the unused suffix and equals the front product in (11) by `HF=+GH`, with the exact sign (also `F₁₁=G₂₂>0`). Hence `u′=−u, v′=−v, b′=b, c′=c`. In particular `q=c−2ju`, `q′=4zw−1=c+2lu`, so `(l+j)c=lq+jq′>0`, verifying the sign in (11). Also `u≠0`: `tE=S` would give `p=qE`, impossible by `q≡3 mod 4`. Hence `b≥3` by (9) and `|u|≥2`.

Use the notation `U,V,R` of §5.3. As `x≤(q+1)/4`, (11) gives

    (i−1/4)(c−2ju) ≤ jb+v/2+1/4,
    R ≤ 2jU+(4j+2V+1/b)/3.

Use also the reversed form and compare with (5). As in (8) this gives

    e(1−U)+s(J−V) ≤ 1−2l/3−U+V/3+1/(3b),
    e′(1+U)+s′(J′+V) ≤ 1−2j/3+U−V/3+1/(3b).                        (12)

Suppose `r=3`. The sum of the four switch denominators is 16. By Cauchy the sum of the left sides in (12) exceeds `1/4`: the weights `1−U,1+U` are positive with sum two, and `J−V,J′+V` positive with sum greater than two. The right sides sum to at most `2/(3b)≤2/9` if `m≥3`. Thus `j=l=1`. Then `|3U−V|<1+1/b` by (12) and `1+|U+V|<R≤(4+1/b)/3` by (5) and the two upper bounds on R. Hence `|U|<(1+1/b)/3`, `|V|<(1+1/b)/2`. With `|u|≥2` the first implies `b≥6`. In particular both absolute values are below `3/5`. Replacing `J,J′` by one in the left sides, Cauchy now gives a lower bound `4(√(2/5)+√(8/5))²/16=9/10`. The right sides sum to at most `7/9`, a contradiction. ∎

**Gap.** For an arbitrary O-minimum there need not be a supplied touch of either kind. Even when both antichains of §4 force exact double touch subject to no rigid index, the two middle blocks can be mixed or the exterior and gap letters different. The proofs use the actual donor branches, not signed words presumed to coincide with unsupplied segments. They do not force a Type I solution or settle the global odd minimum.
