# STRIP — no counting error for thin cells between opposite arrows

## §0

Result: For the fixed-band flow of [UNWIND](../z120/UNWIND.md) §§2–3, even with fixed phase holes, the only cell count in (3)–(4) is `N(X)=N_{J,θ}(X)` of **non-sandwiched** compact cells; compared with UNWIND (4), the imbalance bound (3) also includes `H·P_H` from the retained cut mass.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,8,11 and UNWIND §§2–3 (geometric flow and compact-edge loss), with the fixed-band hypotheses in §1.

Scope: All cuts at sufficiently large primes `p≡1 (4)`, on the actual signed dual graph. Not a bound on the non-sandwiched population, odd winding, Type II or ES on its own. No deletion of same-sign cusp passages in this lemma.

Review: cross-model [Opus](../../data/z123/xreview/REVIEW_STRIP_OPUS.md) (`35e76ab8d` reviewing `82ff013d9`), ACCEPT-WITH-FIXES, F1–F5 addressed here. §§1–5 checked line by line, including (2)–(4); independent floating-point spot checks of chart conjugations, opening-cusp cases and axis formulas. No actual prime-overlay replay, re-audit of EISEN or UNWIND, or review of a bound on `N(X)`.

Attribution: in-wave collaboration with **RAMIFY** (private internal communication, not in the RAMIFY note), particularly the simpler deletion rule in §3 and the opening-cusp choice in §4.

Triage: NULL as a separate lemma; for use in the pressure argument.

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | Local estimates do not discriminate squares. The intended application uses EISEN's signed cover with nontrivial sheet change, impossible at odd square levels. |
| F2 numerator 8 | Level-two slit orientations; no claim about the extra multiplier parity needed at 241. The prime 131 is outside this class. |
| F3 composites | The circulation inputs use prime-level common sides and cusp types. No shortening at 4545; even odd winding 3 there need not pay. |
| F4 restricted | No assumption of ★, `II₁` or Fricke symmetry. In particular no `II₁` inference at 3361. |

## 1. Statement and flow conventions

Use the signed cover of EISEN §11. A **cell** lifts to the intersection of two open Farey quadrangles, one in each chart f,g; the primal private slit segments give directed dual edges, left to right across the arrows. The f slits point **to** color 1, the g slits **from** color 1. Common slits are cut, not crossed. Local incidences and multiplicities can always be taken in a fixed lift of the cell. The degree is at most eight, by convexity. Compactness at cutoff J means having a point (closure allowed for cells, interior point of the primal segment for edges) with the two maximal primitive cusp heights at most J, as in UNWIND §1.

Write `U=B_f+B_g` for UNWIND §2's continuous potential and `F(u)=1/(1+exp(−u))`. On a private segment U increases weakly, and the total variation of `F(U)` there is at most the original μ of UNWIND §1 (μ uses terminal heights 0,1). Use a finite union I of open intervals in `[-R,R]`, R fixed, with component lengths bounded below by a fixed positive number. Endpoints of I are immaterial. This allows removal of any fixed finite union of closed phase intervals, with constants chosen afterwards. Let w be the circulation obtained by integrating level crossings against `1_I(u) F′(u) du`. Indeed the corresponding clamped height obtained by integrating this density up to U is constant on each of the two kinds of boundary, and differences telescope. We use `0≤w≤μ` and work at generic levels (plateaus, crossing levels and arc-end contacts are null).

Recall the following **path decomposition**, from UNWIND §§2–3. Fix a sufficiently large constant D in terms of R. At a high point of the band with both heights >1 and product >D, the two heights are >10 and cusp signs opposite. In primitive coordinates at the two cusps the determinant-one relative transformation has absolute lower-left entry h; after real translations it is `z↦−1/(h²z)`. For `h≤1/(2√D)` use the whole high arc of each level, a single directed path; it runs between two endpoints at height product D. All other level crossings are compact singleton edges, including any with `h>1/(2√D)` (height product ≤4D there). For a fixed `J₀` all singleton crossings and arc endpoints are `J₀`-compact. Regard each whole arc as one compressed edge between its end cells; this preserves divergence at every cell, since intervening traversals cancel there. Empty paths can be omitted. Expanding means putting the actual directed path back with its weight, **not** allowing a shortcut in the distance graph.

A high arc has length `O(1/h)`. For a general lifted cell the possible cusp pairs at its endpoints number at most 16: in each chart the cusp must be one of the four vertices of the corresponding quadrangle. For sandwiches §2 sharpens this to two. At each end its f abscissa in that cusp chart is a constant plus

    ±exp(±u/2) √(1−D h²) / h,                                      (1)

with fixed signs on the branch. Hence abscissa width W costs `O(h W)` in mass for a bounded number of intervals, and each end cell has width at most two. These statements hold per lifted cell with multiplicity; the stabilizer of the ordered distinct cusps is trivial. By UNWIND §3, the total loss of w on **each** fixed-compact edge from removing whole arcs with `h<H` is `O(H)` as `H→0`. The phase restriction only decreases this loss. The removed endpoint mass at a fixed cell is `O(H)` by (1).

### Sandwiches

For a lifted cell choose a side of its f quadrangle and a side of its g quadrangle. In each chart send the side's color-1 vertex to ∞ and its other vertex to 0 by an integral unimodular map of positive determinant. This straightening is unique projectively. In the new coordinates let `z_g=M z_f`, where

    M = [[a,b],[c,d]],       det M=1,       t=max(|b|,|c|).

For fixed compactness J, call a J-compact cell a **sandwich** if some such pair has `t≤θ` and the two quadrangles lie on opposite real-part sides of their respective vertical axes. Here θ is a sufficiently small fixed positive constant. The same θ is used at all compactness cutoffs in the lemma. This is equivariant; the chosen sides need not initially be assumed to bound actual cell edges. The criterion aligns color 1 with color 1, so the two arrows oppose one another along the nearby axes. A same-arrow near alignment is **not** discounted here.

**Strip lemma.** Fix the preceding parameters up through `J₀`, and any fixed K for comparison edges. There exists fixed `J≥max(K,J₀)` such that for every sufficiently small fixed θ and `H=o(1)`, `H>0`, there is a cut-independent measure `0≤w_H≤w` on actual directed edges with the following properties. For any cut and **either** side X write

* `N(X)` for the number of J-compact cells in X that are not sandwiches;
* `P_H` for the total cut mass of `w_H` in both directions;
* `V_H(X)` for the sum of `w_H` on all edges with tail in X.

Then, uniformly for large p,

    w_H(e) ≥ w(e) − O(H)                on every K-compact edge e,  (2)
    |out_{w_H}(X)−in_{w_H}(X)| ≪ H (N(X)+P_H),                     (3)
    V_H(X) ≪ N(X)+P_H/H.                                            (4)

In particular let Q count μ across any subset of K-compact cut edges with `μ≥σ, w≥κ μ`. If `C H≤κσ/2` for the loss constant C in (2), then `w_H≥κμ/2` there and `P_H≥κ Q/2`. The intended application uses **fixed** `σ,κ>0` at each stage, so `H=o(1)` suffices and `P_H≫Q`. For varying thresholds one can instead impose `H=o(κσ)` with all geometric parameters fixed. No assumption that the cut has a small side is needed. Constants may depend on all fixed choices; no count of labels with one or several near-alignments occurs.

## 2. Local geometry and endpoints

At any fixed compactness cutoff, M for a pair of quadrangle sides is bounded with bounded inverse. Indeed, each straightened quadrangle is one of finitely many possibilities (the sides in the standard quadrangle, with their two incident tiles), and its compact truncation is compact in the plane. M takes a point in one such compact to another and the point stabilizer is compact. Thus for a sandwich we can choose signs so `a,d>0` and `a,d≍1`, since `ad=1+bc`. Also `b,c≠0` at sufficiently large p: before normalization the matrix has integral entries and determinant p; a zero off-diagonal would make one diagonal divisible by p, contradicting bounded normalized entries.

On the J-compact portion of a sandwich, including its boundary, both real parts are `O_J(t)`. Indeed in these compact coordinates the transformation differs by `O_J(t)` from the positive dilation `z↦(a/d)z`, and the two real parts have opposite weak signs. Every such point is therefore within `O_J(t)` of both axes. On a fixed compact, distinct slits of one tessellation are uniformly separated near any one of these axes by local finiteness and disjointness. Consequently:

1. The defining pair is unique for small θ. The only possible J-compact sides of the cell are on these two axes. Crossing either of them at a J-compact interior point leads to a **non-sandwich** J-compact cell. Indeed a sandwich on the other side would have to use the very same two axes by separation at that point, yet just one of the two real-part signs changed.
2. All compact singleton incidences of this cell point **in**, or all point **out**. In the case `Re z_f>0, Re z_g<0`, the f arrow points upwards and the g arrow downwards, giving two incoming sides. The reversed signs give outgoing sides.
3. An arc endpoint here has both compact heights >10, so each relevant cusp is at an end of its respective axis. To see this, in a primitive chart of the endpoint cusp an `O_J(t)`-near slit must be vertical: nonvertical Farey slits have height ≤1/2. The two cusps correspond to the **same** ends of the axes (both ∞ or both 0), because their signs are opposite, with g orientation reversed. This leaves at most two ordered cusp pairs for the sandwich, with `h=|c|` or `|b|`, respectively. In either chart with that cusp vertical the real part at the endpoint is `O_J(t)` from the matched side, by compactness, including after inversion at 0. Formula (1) now bounds each endpoint mass by `O_J(ht)`. The deleted `h<H` endpoint mass per sandwich is `O_J(Ht)` and the total **length times mass** of retained arcs starting there is `O_J(t)`.

These facts do not require a unique nearly aligned pair in a ball around the tile: only the pair sandwiching the cell is unique. With K fixed, the parameter order is `R → D → J₀ → Y₀ → η → J → θ → H`, using the geometry in §4. The phase holes can be fixed after J but before θ. For `J₀`-compact cells the sandwich definition itself does not change on enlarging J.

## 3. Delete tiny cells in the compressed measure

First remove every whole arc with `h<H`. Call a `J₀`-compact sandwich **medium** if some retained positive-length arc has an endpoint there on an active generic level of I, and **tiny** otherwise. At each tiny cell delete all incident compact singleton portions as well. This is the entire additional deletion. Expand all remaining arcs to define `w_H`.

In the original compressed circulation the compact singleton incidences at a tiny cell point the same way, by §2. Their **total** mass is thus at most the deleted arc endpoint mass there, `O(Ht)`. The singletons connect to non-sandwiches. Each edge loses at most `O(H)` from this additional deletion and a fixed non-sandwich vertex loses at most `O(H)` from neighboring tiny cells by bounded degree. This proves (2) using the high-arc loss in §1. The divergence after deletion is zero at tiny cells, `O(H)` at non-sandwiches, and `O(Ht)` at medium cells. It vanishes away from the compressed vertices; internal traversals on retained high paths do not change this accounting. In particular the assertion about tiny cells is not that every real edge incident to them is gone.

## 4. A medium cell pays on a side even with phase holes

We prove that every medium cell C has a J-compact edge to a non-sandwich of retained mass `≫t`. Use any one of its active retained arc endpoints. Simultaneously exchange the two ends of both axes by `z↦1/conj z` if necessary to put this cusp pair at ∞, and reflect both charts in the imaginary axis if necessary so the cell is on the right in f and the left in g. These changes just permute `a,d` and `b,c` or negate both off-diagonals. Wherever both cusp heights exceed one and the signs are opposite, `U=±log(Y_f/Y_g)` by definition, independently of these changes. Exchanging the ends swaps which signs occur at ∞.

At the chosen endpoint write `z_f=x+iy`; `x=O_{J₀}(t)` and `y=√D exp(±u/2)≍_R√D` at phase `u∈I`, so `y≍1` with constants depending on R,D. We have

    y² / |c z_f + d|² = D,          |c|≥H.

The numerator of the g real part is `(a x+b)(c x+d)+ac y²`, strictly increasing in x near the axis. Since `x>0` and `Re z_g<0`,

    bd+ac y² < 0.                                                   (5)

We can choose an **opening cusp** with `c=−h<0, h≍t, h≥H`, after perhaps once more exchanging the two ends of the axes. Indeed:

* If `c>0`, then `−b/c>a y²/d=D(1+O(t²))>1` by (5), `x=O(t)` and `ad=1+bc`. Exchange ends, making the new c equal to the old b.
* If `c<0` and `b≥0`, (5) gives `b/|c|<a y²/d=D(1+O(t²))`, so the present end works. If both are negative, choose the larger magnitude, exchanging ends if needed.

Keep the new notation `a,b,c,d` and let `U′=±U` be signed to equal `log(Y_f/Y_g)` at the **opening** end; take `I′` with this sign. Put `U*=2 log d`. The original retained endpoint has signed phase

    U′_end = U* + O(t²).                                            (6)

Without the last exchange this follows from `log|c z_f+d|²`, `x=O(t)` and bounded y. With the exchange it follows by negating the phase and using `−2 log a = 2 log d + O(t²)` in the new coordinates. We do **not** require the opening end to be the original arc end.

In the opening coordinates `|b|≤D(1+O(t²))h`. Also `a,d≍_R1` once θ is sufficiently small: before the last exchange, `|c z_f+d|²=exp(±u)=d²+O(t²)` at the endpoint, and `ad=1+bc`; the exchange just swaps the diagonals. The error constants here may depend on D and `J₀`. Thus we can take `Y₀=C_R√D` for a sufficiently large fixed `C_R`, then choose small fixed `η>0`. On each vertical axis at own heights

    Y₀ ≤ Y ≤ η/√h,

the axis really bounds C, with no intervening crossing. For the f axis the opposite abscissa and height are

    (bd−ahY²)/(d²+h²Y²),           Y/(d²+h²Y²);

for the g axis they are

    (dhY²−ab)/(a²+h²Y²),           Y/(a²+h²Y²).

Since `|b|≪h`, large `Y₀` makes the first abscissa negative and the second positive and both opposite heights >2; small η and then small θ make both absolute abscissae <1. These points are therefore in the required neighboring vertical strips of the opposite quadrangles, whose widths are one or two. The open intersection locally on the right side in f and left in g is the given cell by convexity. The two edges meet a fixed compact at `Y=Y₀`; choose J large enough to include these points using just the bounds at `J₀`. Their opposite incident cells are non-sandwiches by §2.

The signed phases along the two intervals are respectively

    log(d²+h²Y²),          −log(a²+h²Y²).

Their initial values differ from `U*` by `O(t²)`, and their last values exceed `U*+c₀t` and fall below `U*−c₀t`, respectively, for a fixed `c₀>0` by `h≍t`. By (6), the active component of `I′` containing the retained endpoint extends at least a fixed positive length in one of the two directions from `U′_end`. Taking θ sufficiently small, **one** of the edge intervals therefore contains active phases of length `≫t`. There is no need to cover the possible `O(t²)` gap between the intervals. The density of the flow on these active levels is bounded below.

These crossings survive both deletions. If high, the two unique cusps are exactly the opening pair, with `h≥H`. If compact singletons, neither incident cell is tiny. Thus the selected edge has `w_H≳t` as claimed. This is a lower bound for the **whole edge** that meets a fixed compact, not for its portions inside that compact alone.

## 5. Cut accounting

For any cut side X, use §4 on medium cells in X. The opposite endpoint of each paying edge is a J-compact non-sandwich. If it lies in X, charge t to that cell; otherwise charge t to `P_H` through the paying edge. Bounded incidence gives

    ∑_{C medium in X} t(C) ≪ N(X)+P_H.                              (7)

Sum the divergence bounds of §3 over X to obtain (3). For (4), compact singleton volume from non-sandwiches costs `O(N(X))`. Remaining singleton tails are medium and their edges go to non-sandwiches, so cost `O(N(X)+P_H)` by the same adjacent-or-cut split, without needing a bound on the number of medium cells. Retained high paths starting in X cost `O(N(X)+P_H)` in total expanded volume, by (1), §2 and (7). Paths starting outside X that contribute any tail in X cross the cut, with total such path mass at most `P_H`; their lengths are `O(1/H)`. This proves (4).

In particular one can pay medium cells from **this stage's** retained cut, not from comparisons at progressively smaller phase or weight thresholds. What is still needed for a winding bound is control of `N(X)` (or the occupied part of that count) for a suitable side of every relevant cut, including near rational alignments. The regular comparison and rational-neighborhood treatment in [FREEFORM](FREEFORM.md) §§6 ff. are separate ingredients, not conclusions of this lemma.

This is not a direct substitution into UNWIND (2). To use its ordinary count to bound `N(X)` one would have to match the compact cutoffs and show that its narrow cells are sandwiches here, choosing σ sufficiently small compared with θ. Moreover UNWIND §1.3 counts cells at the exceptional labels of §1.2 as ordinary; using that estimate unchanged would retain its `p^{1+ε}σ³` allowance for those labels. STRIP dispenses with a separate count of sandwiches, not with the need to handle those other cells.
