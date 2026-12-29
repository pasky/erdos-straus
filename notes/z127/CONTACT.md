# CONTACT — forcing a genuine encounter from two moving ends

## §0

Result: Every global odd minimizer of winding r has `L ≤ p W(4r−2)+4p+(4r−2)(1+√p) = O(p log(2r)+r√p)` letters, hence `L = O(p log(2r))` relative to FREEFORM's `r ≪_ε p^ε` for fixed `ε>0` (ineffective, not uniform in ε). For four distinct exterior powers, halving the leading coefficient suffices unless there is a genuine physical same-sheet exchange; in general use exposed length (2). A genuine hit changes the corner product; strict interlacing versus strict nesting of the witnesses decides a strict drop versus a strict rise in at least one output.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10,13 (letter dictionary, character, realization, two portals and colors), [SWITCH](../z121/SWITCH.md) §§1–2 (no-wrap and projected portals), [SPLICE](../z120/SPLICE.md) §§1,12 (symmetries and slit alignment), [TIES](../z126/TIES.md) §§1,9 (same-sheet splices and τ reduction), [TILT](../z124/TILT.md) §1 and [DIAMOND](../z126/DIAMOND.md) §§4,7 (product and positivity). The effective first line of (3) uses [ORDER](ORDER.md) §1 (`b8a20fbbd`, signed chart injectivity) and TIES §9; the direction test uses ORDER §2. The contact implication (2) and second line of (3) do not need ORDER. [GRADE](../z124/GRADE.md) §2 for periodic ideal ends, [CURL](../z123/CURL.md) §3 for the empty-tape case; elementary totient sum. Elementary examples by substitution. The asymptotic `O(p log(2r))` form additionally uses [FREEFORM](../z123/FREEFORM.md) §§6–11, rel. its §0 inputs incl. Bourgain–Gamburd, REDUCE §§7–9 and STRIP §§1–5. Review sample results below: EVIDENCE only.

Scope: One prime `p≡1 (4)`, full undeleted graph, including asymmetric minima, no tie assumption. We force contact **above a length threshold**, not at every minimum or just from large winding. Even the product drops preserve the winding at an odd minimum; no Type I or ES claim.

Review: Cross-model, both ACCEPT-WITH-FIXES on `50ccbc450`. [Opus A](../../data/z127/xreview/REVIEW_CONTACT_OPUS.md) `5b52a5e2b` checked §§1–3 by hand except the child-arrow step, E entrance and upstream geometry; exact bounded replay, 6,170 returns with `J≤2500` at 12 primes from 13 to 109, 108,632 nonportal runs, sampled splices and 12,438 nested separator tests. [Opus B](../../data/z127/xreview/REVIEW_CONTACT_OPUSB.md) `d979ab397` checked deductions and frames, all ones at 36 primes `13≤p<400` and bounded/sampled higher returns (≈120,000 runs, ≈8,000 chart tests incl. four separated cross-slot cases); chart equality, not physical retiming, no independent geometric proof. Both replayed the two exchanges; neither tested a global odd minimum above one, re-audited the upstream proofs or reviewed these edits. A F1–7 and B F1–6 addressed below (small-r comparison qualified). ORDER §§1–2 checked against final `b8a20fbbd`; see its §0 for Opus A on §1 at `15512fde2`, B and C on §2 at `17595a827` (C also §1), all ACCEPT-WITH-FIXES.

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd return uses the nontrivial Jacobi sheet by EISEN (5). The overlap bound also uses irrational `√p`. |
| F2 numerator 8 | The two shears have width 2. No extra even ET multiplier is enforced or preserved. At 241 even `F=(1,9,62), G=rev F` winds one, with odd multiplier; 131 outside the prime class. |
| F3 composite | The two portal fans, degree-one cusps and private-slit lifting are prime-level inputs. Not a shortening from a formal three, e.g. at 4545. |
| F4 restricted | Winding one at O pays full II, not just ★ or symmetric `II₁` (misses at 409 and 3361 respectively). Products can vary already at one. |

This is a fixed-p selection and recombination test. It does not import [SYNC](../z126/SYNC.md)'s many paths at a common nonminimum cost, or infer a loan from a tie ([VERIFY](../z123/VERIFY.md) §1). There is no conversion from parity to divisor class: one-turn refits for a given J still require [DIAMOND](../z126/DIAMOND.md) (3), a divisor of `1+4pJ` in a class modulo `4J/s` with `s²` the largest square dividing J.

## 1. Statement

Use normalized positive tapes F,G with `H F=G H`, where

    A=[1,0;2,1],    B=[1,−2;0,1],    H=[0,1;p,0].

For one based pair P take its four images under τ (exchange) and ρ (reverse both), including P. Work with the first tape of each image, so the four lists are `F,G,rev F,rev G`. Powers are undoubled. All tapes start and end A. The winding r is one quarter the total switches of F and G together. Set `J=F₁₂ F₂₁/(4p)`; it is invariant on these four images. Use **global minimum odd** r from now on except where explicitly relaxed.

For prefixes f,g the normalized chart is `N=g⁻¹ H f`, fixed by τ iff `tr N=0`; O has chart H and E has `[0,p;1,0]`. The original-g chart is `M=[0,1;1,0] N`, fixed by τ iff `M₁₂=−M₂₁` (TIES §9). Visiting E means that some physical cut is at this cell.

A gap is a cut **between identical consecutive letters** inside any run other than the two exterior A runs of that tape. There is one gap per unit excess of that power over 1. Take a maximum set of these gaps with mutually distinct literal first-tape prefixes, and also mutually distinct literal first-tape suffixes. Denote its size by B₀. This is just a bipartite matching number; every lower bound from a subset works. In particular it need not be known whether the *second* words at a prospective encounter will be different.

Let `W(n)` be the sum of the n largest elements of the multiset

    1/[d(d+2b)],    d≥1 odd,   1≤b≤d,   gcd(b,d)=1,    eight copies each.       (1)

**Long-path test.** If the minimum visits the opposite portal E, or if

    B₀ > p W(8r−4),                                                          (2)

there is a physical same-sheet encounter of two of the images with distinct prefix pairs and distinct suffix pairs. It gives a different symmetry orbit **and a different J** among global minimizers. In particular on a maximum-J global minimizer it supplies a strictly smaller J without first finding a different minimizer. More precisely §2 tests each slot individually; exceeding the capacity of even one suffices.

Put `L=|F|+|G|` and subtract the four exterior powers to get `L_int`. With **four distinct exterior powers** every gap across the four images already has different prefix and suffix from every other gap (the exterior powers can be read in them). Thus `B₀=2(L_int−(4r−2))`. Compare the following bounds:

    L_int ≤ p W(4r−2) + 2p + (4r−2)(1+√p)               always,
    L_int ≤ p W(8r−4)/2 + 4r−2                          four distinct, no genuine hit.  (3)

Each exterior power is below `p/2` by no-wrap. We have

    W(n) = (8 log 3 / π²) log n + O(1).                                      (4)

At the true odd minimum `r=p^o(1)` by FREEFORM, so the error `O(r√p)` in (3) is `o(p)`. The coefficient comparison concerns unbounded r, not a sharpness claim. The first line need not improve no-wrap for small r. For example, with no E the immediate total bound is `(2r+1)p`; the displayed §0 bound costs `14p/3+O(√p)` at one, `6.8p+O(√p)` at three (`W(10)=2.8`), and less than `8p+O(√p)` at five. The improvement over that benchmark at three needs sufficiently large p if retaining the `2p` portal allowance. The threshold (2) is at least `4p/3`, not on the `√p` scale. In Opus A's 134 winding-one minima it never fired, though eight had a genuine same-slot pair. There is no demonstrated supply at (2).

If E is visited, exchange there. Its normalized chart is `[0,p;1,0]`, fixed by τ. Identical tapes up to E would give `H X=X[0,p;1,0]`, hence `X₁₂=X₂₁`; impossible for a path from O to E starting A and ending B, whose two columns have opposite signs by even continuants. Indeed at E the f tile has row `[1:0]` modulo p; its cusp 0 is G-type, so the A entrance incident to it is common and cannot be crossed (EISEN §8). The reversed path excludes identical suffixes. Both prefixes give the same lift by TIES §9. Thus this is a genuine contact; see also DIAMOND §8. Hence below we assume no internal projected E or O (SWITCH §2). No restriction on E is needed to apply the local test to runs staying off zero.

## 2. The slot of a complete run

Here are the bookkeeping and the forced overlap. On any of the four first tapes put a run of length k in a **fan**. For A runs use the centered representatives of `c/(2d₀) mod p` for bottom row `[c:d₀]` of a prefix. For B runs use `−d₀/(2c)`. These indices increase by one without wrap. Write `[l,l+k]` for the index range. For an interior run without a portal these indices are all strictly positive or all strictly negative.

Use the base lift of O for A, and for B the E lift with f tile `[1,(p−1)/2;2,p]` and normalized g tile `[1,2;(p−1)/2,p]` (multiply by H on the left of the first and by E's chart on the right of the second). A projected f tile at index t is the f tile of the chosen lift advanced by t letters of the specified name (integer powers of either sign). Indeed the f row at the portal is `[0:1]` or `[1:0]`, respectively, and the row determines the projected tile by the lower-left divisibility test. Lift the run onto this row of tiles, by a **single** deck map in `Θ=Γ(2)∩Γ₀(p)` projectively. Record the sign of that map in the character cover, i.e. χ of its lower right entry. The map is unique by trivial tile stabilizers. This normalization works separately on each image, starting that image over the same signed O. Thus equal fan and sign allow splices with no further parity test *if the opposite tiles meet*.

In the chosen portal charts (normalized g) take real boundary coordinates

    A: x=1/f, y=g;         B: x=−f, y=−1/g;          y=x/p.                    (5)

Indeed the portal maps from f to normalized g are `1/(pf)` and `p/f`. Use the corresponding isometries, with conjugation for negative determinant. The f slits in the run are verticals `x=2t+1`, `l≤t<l+k`. In y the g tiling is the standard Farey quadrangle tiling with positive directed steps (the rotation `−1/g` exchanges letter names). The two ideal endpoints we use are the **f cusp 0 of the initial and terminal O lifts**, translated along with the whole path. They belong to the closures of the respective f and g tiles. Call their y-coordinates X,Y. Then

    2l ≤ pX < 2l+1,          2(l+k)−1 < pY ≤ 2(l+k).                          (6)

In the f chart at the start of the run the preceding entrance is B for an A run and A for a B run. This puts the initial ideal witness in `[0,1]` after the change to x and subtraction of `2l`, by the two-tree itinerary. At the end the following exit gives `[−1,0]` after subtraction of `2(l+k)`. The inner endpoints have color 1, impossible for these witnesses. These closed-interval observations also follow by following the initial and terminal tiles outward in the tree. In the opposite tiling neither witness has color 1: the two original colors agree before normalizing g, and the changes in (5) preserve the distinction from color 1.

**Parent.** Work in `(0,1)` or `(−1,0)` according to (6). Take the smallest closed g-slit interval containing both X and Y in the closure of this half. Root at its full unit interval and repeatedly pass to a child slit interval containing both, until impossible. The three children partition a parent; widths on an infinite descent tend to zero by the Farey denominator sums. There is a unique such parent for `X<Y`. Call its color-1 endpoint the **pole** `c/d` in lowest terms, `d>0` (both c,d odd), and write `a/b` for its other endpoint, `b>0`. The slot of the run is

    (A or B, sign, c/d, side of c/d containing the parent).                    (7)

It does **not** record the actual other endpoint a/b. Each gap at t in this run, `l<t<l+k`, occupies in that slot the interval between its two slit abscissae

    I_t = ((2t−1)/p, (2t+1)/p).                                               (8)

**Capacity.** Suppose `a/b<c/d`. The ordered vertices of the quadrangle under the parent are

    a/b,      (2a+c)/(2b+d),      (a+c)/(b+d),      c/d.

In fact X is in the middle child and Y in the last child (closed containment suffices). To see this, the g tree itinerary must contain this quadrangle: otherwise the entire itinerary is beyond a single side, hence both witnesses are in a child, or both at parent endpoints, impossible by minimality or color. Moreover it cannot be the initial or terminal g tile. Every vertical of this f run enters the open quadrangle: its abscissa is strictly between the endpoints of the parent, so it crosses the parent side transversely. At an initial g tile this would allow the f crossing with g still empty, by joining inside that tile from the starting cell to the crossing. This is impossible for an interior f run: the only f tiles meeting the initial g tile are pure A translates ([CURL](../z123/CURL.md) §3, SWITCH §2); reverse for the terminal case. Thus the g path enters and leaves through two of the three child sides (the outside side would require an endpoint at a parent vertex; at `a/b` that slit is common since this witness is F-type, and `c/d` is excluded by color). The parent is an entrance: the arrow on its semicircle points from left to right, with the inside on its right. Hence the child entrances consist of just the middle one. The order `X<Y` gives the last child for the exit. For `c/d<a/b` reflect and reverse traversal: X lies in the child at `c/d` and Y in the middle child. In either case all occupied intervals are within distance

    2/[d(2b+d)]

of `c/d`. The same bound with b replaced by its **least possible** positive value `b₀` holds throughout the slot, since `cb≡±1 mod d` with the sign fixed by the side.

**Forced meeting.** Two runs in the same slot using the same index t admit a physical same-sheet meeting at that f gap. Indeed, the g tree intervals of the two complete paths in these lifts intersect. Otherwise a g slit separates them. It cannot be common since they traverse the same private f slit. Thus no witness of (6) can be on the separator (private g endpoints are G-type). The separator would strictly separate the two pairs of ideal points. Their real intervals overlap by (8); this is possible only for nested intervals, with the bounded separator interval enclosing the inner pair. By minimality and nesting of g shadows that interval must contain the inner pair's parent, hence the slot endpoint `c/d`. But that endpoint lies on the same exterior side of **both** intervals, so the separator also encloses the outer witness on that side, impossible.

For the actual cut take the subtree of g tiles meeting the open f tile at t. It is connected by convexity and meets each g tree interval. Helly on these three subtrees gives a common g tile with open overlap. Join generically through that cell on both paths to realize both cuts. This is the SPLICE §12 argument with **two moving ends** on each occurrence: no identification of encounters on arbitrary asynchronous rectangles, nor a need to guess an interleaving. The same proof gives the exact test *without* the slot requirement: for any common gap at the same fan, sign and index, the two full g intervals intersect iff there is no g slit strictly separating the two ideal pairs. A strict separator necessarily separates the open endpoint tiles, hence the entire intervals. In particular, given a common gap and matching fan and sign, strict partial interlacing of the two f index intervals already works by (6).

If both gaps were selected in B₀, both first-tape prefixes and both suffixes differ. Thus the meeting is genuine. For exchange against τ the same-sheet encounter reduces to the single physical projected-row coincidence of TIES (19), with the mismatches intact (including at the meet of an inverted rectangle). For a reversing image the two physical cuts are ordered by TIES §§9–10. On the very same image a repeated signed cut is impossible by [ORDER](ORDER.md) §1; we do not need that exclusion for the implication to a contact.

## 3. Counting, order and limits

In the absence of a genuine meeting the selected gap intervals within each slot have disjoint interiors. By (8) and the capacity their number is at most `p/[d(2b₀+d)]`. For each odd d greater than 1 the possible c's in `(-d,d)` run once through the units modulo d: of two lifts just one is odd. On either side `b₀` therefore runs once through the same units in `[1,d]`. For `d=1` use `c=±1` with just the inward side each. With two fan names and two signs this gives precisely the multiplicities in (1) as an upper inventory. Across all four images there are `8r−4` interior runs: F,G have together `4r+2` runs, four exterior. This proves (2). Both inputs to a selected exchange have the same J, so DIAMOND §7 gives a change and TIES §1 gives another orbit; no assumption on a second supplied minimizer entered the proof.

For (4) let `S(x)` sum all weights (1) with `d≤x`. There are `8∑_{d≤x odd} φ(d) ≍ x²` of them by the elementary totient estimate. Hence `S(c√n) ≤ W(n) ≤ S(C√n)` for fixed sufficiently small c and large C: for the upper bound there are already n inventory entries with `d≤C√n/2`, each heavier than any entry with `d>C√n`. Möbius inversion and an integral comparison give

    ∑_{b≤d,(b,d)=1} 1/[d(2b+d)] = φ(d) log(3)/(2d²) + O(τ(d)/d²),
    ∑_{d≤x odd} φ(d)/d² = (4/π²) log x + O(1).

The latter follows by writing `φ(d)/d=∑_{j|d} μ(j)/j`, with odd j. This gives (4).

**Unconditional bound in (3).** Use F and G only, on P and τP. Discard interior runs through index zero: by SWITCH §2 at most one on each tape, costing at most `2p` altogether. Within either image the occupied intervals in a slot are disjoint by the forced meeting and signed injectivity (ORDER §1). There is also a short bound on the overlap **between** the two families, without assuming that hits are trivial.

Suppose runs on the two images use a common gap t in a slot. Let U,V be the two **first-tape** prefixes at that gap, i.e. prefixes of F and G. Then `V⁻¹ H U` has trace zero, even though taking U,V simultaneously on P has not been justified. Indeed at the physical meeting we compare a cut on P and the τ image of a second cut on P. By TIES §9 either those two cuts coincide and the matrix is τ-fixed (trace zero), or their meet has that property and the two words across the rectangle are identical. In the latter case U,V are the prefixes at the meet, or both extended by the same word, which just conjugates the matrix.

Put x as in (5) on **both** local normalized tapes after U,V, with zero at the tile of the gap. This conjugates `V⁻¹ H U` to an integral matrix `[a,b;c,−a]` of determinant `−p`. In particular `c≠0`, and its two real fixed points are `2√p/|c|` apart. Use the repelling and attracting ideal endpoints of the periodically repeated pair, now using the **same** boundary point on F and on G (not the two separate f-cusp witnesses in (6)). Their itineraries follow by repeated positive and inverse words, as in GRADE §2; they are irrational since the full matrix is hyperbolic unimodular. For corresponding local coordinates `x,y` we have `(cx−a)(cy−a)=p`, so one fixed point lies between them. If the two run ranges are `[l,h],[l′,h′]`, both incoming coordinates are below `2(max(l,l′)−t)+1` by the entrance arcs, both outgoing above `2(min(h,h′)−t)−1`. Thus the two fixed points are different, giving

    min(h,h′)−max(l,l′)−1 < √p.

This bounds the number of duplicated gaps for the pair of runs. Each intersecting pair can be charged to the later left end in the slot, breaking ties consistently; a left end pays at most once by within-family disjointness. Thus the union costs `≤p W(4r−2)` and multiplicity adds `≤(4r−2)√p`. Add the discarded runs and one per interior run to prove (3).

**Off-minimum caveat.** Do not apply this reasoning to arbitrary returns. Opus B's `p=101` input `F=(7,27,3,9,1)` has `G=(4,1,1,1,2,1,1,1,1,1,1,12,26)` by multiplication. Its winding is four, and the length-27 and length-12 B runs give `[18,45]` and `[22,34]` in the same slot (negative sign in the chosen E frame, pole 1, left), so 11 duplicated gaps exceed `√101`. Opus A also found trace-zero failures on **odd** nonminima (24 of 208 checks). Neither permits discarding the global hypothesis in the trace-zero argument.

**Direction test (also ORDER §2).** For two selected gaps colliding in §2 **at the global odd minimum, with no internal projected O**, strict interlacing of `[X,Y]` and `[X′,Y′]` lowers J on at least one recombination, and strict nesting raises J on at least one. Indeed the two starts and the two finishes occur in separate blocks in the common f tile (the shared run gives the same entrance and exit). In either block, both ideal ends of each O axis have the same order against both ends of its competitor, by ORDER §2's prefix incomparability argument using no internal O. The four-product law there gives the comparison. Equivalently, writing f prefixes and suffixes as I,V, the two factors `|F₁₂|,|F₂₁|` of `4pJ` are the absolute determinants of `I⁻¹ w,V w` for `w=0,∞` in primitive columns. For either w, linking the original endpoints gives larger product than linking the swapped ones by the determinant identity, with the opposite comparison for nesting. The ordering observation was also reached here; ORDER has the general signed-chart statement, including formal cuts. Thus on a **least**-J global minimum the forced encounters here must be nested, not axis crossings. The new input is the slot supply even for nested encounters. One cannot read the product direction from just the two moving witnesses for arbitrary returns: all nine exceptions in [Opus A §3](../../data/z127/xreview/REVIEW_CONTACT_OPUS.md) had an internal projected O on an even input (e.g. at 13, nested with `817·840 > 341550·2`).

**Examples at actual global minima.** At `p=109`, take `(14,2,7);(2,7,4)`. Its two B runs have index intervals `[-37,−35], [−41,−34]`. The ideal pairs are these endpoints times `2/109`, both with minimal parent `[−1,−1/2]`, pole `−1`, right side. At index `−36` the cuts after one and five B's give the original-g chart `[−3,2;−2,−35]`, fixed by τ, with open overlap (opposite signs at 0 and ∞). The two projected signs agree since the bottom left entries before B are `28,4`, ratio 7 a square modulo 109. Exchanging gives `(14,3,4);(2,6,7)`, raising J from 14 to 18. At `1009≡169 (840)`, use `(253,8,11);(1,88,23)` with intervals `[336,344], [252,340]`, with respective minimal parents `[1/2,1]` and `[0,1]` (the pairs are again the endpoints times `2/p`). These are **different parents but the same slot**, pole 1, left side: the other endpoint is not part of (7). The ratio 253 is square since `4·253≡3 mod 1009`. At index 338 after two and 86 B's the chart is `[−3,10;−10,−303]`; exchange gives `(253,4,23);(1,92,11)`, lowering J from 704 to 368. All four word equations follow by multiplication; each winds one. These illustrate local collisions, not a sharpness claim for the summed threshold.

**Gap.** A shorter odd winding is not supplied even by an advantageous exchange in J. The packing bound concerns length, not a lower bound on the number of long runs of a global minimizer. In particular `2√p+o(√p)` letter supply at *some* odd cost is not enough. The next local test is to keep the **actual** residue b and both run endpoints in each slot at a least-J minimizer. If many nested intervals occur there, their two entering ends are ordered opposite to their two leaving ends; exchanging one gives a higher J. Can the two swapped words and the other nested gaps together give a linked collision in another slot whose product goes below the original minimum, or force an opposite divisor of Type I? No such step, nor a compulsory slot overflow below (2), has been established.
