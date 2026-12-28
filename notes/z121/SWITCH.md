# SWITCH — opposite turns inside the undamaged graph

## 0. Result

Result: Two different turns on actual paths can pay I by matching oppositely signed middle words; no two whole forward gaps can do so. At a hypothetical minimum odd period >1 all single backwards loans from minimum paths cross one canonical cut.
Label: PROVED (rel. `EISEN` §§5,6,8,10,13, `MINWIND` §1 and `WINDSEMI` §2 as specified below).
Scope: Full graph, not a deletion. A loan traverses actual edges backwards and is not an ordinary directed splice. No pointwise existence of the matching turns or proof of ES.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

`EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`, `WINDSEMI` = `notes/z116/WINDSEMI.md`, `FLOW` = `notes/z120/FLOW.md`. Fix a prime p ≡ 1 mod 4; all orders and costs are at that prime. Compare FLOW §§1,14–18. We use both orders on a whole tile, not strong connectivity after removing slits, a supply estimate, or a putative random intersection.

| Screen | Outcome |
|---|---|
| F1 odd squares | The odd sheet change uses the nontrivial Jacobi character; at odd squares it is impossible. |
| F2 8/131, 8/241 | 131 outside the prime class. At 241 the two width-two shears give 4, with no control of the extra factor two on the ET multiplier. |
| F3 4545 | No prime-level portal geometry assumed there; an odd minimum of 3 by itself does not give II (`EISEN` §9). |
| F4 restricted | No ★ restriction. At 3361, where both one-orbit tests in FLOW fail, §3 uses two different orbits. The switch does not require `II₁` or the least nonresidue. |

## 1. The two orientations of a turn

Use `A=[[1,0],[2,1]]`, `B=[[1,−2],[0,1]]`, `D=diag(p,1)`, `D′=diag(1,p)`, the two portals O,E with relative charts D,D′, the **original** f,g tapes (directed signs positive, negative), and the free lifts with diagonals 1 mod 4. We use the geometry and period of EISEN §§5,6,8,10,13. Write bar for negating all signed exponents (conjugation by `diag(−1,1)`), rev for reversing the word (`bar(M)⁻¹`). Put `H=(p−1)/2`. At an f turn the bottom row `[c:d]` of the incoming chart modulo p specifies the label

    u=c/(2d),    v=d/(2c),     −H≤u,v≤H,     4uv≡1 mod p.

Indeed neither c nor d vanishes: a B slit is common at the O label and an A slit at the E label. In an A run u increases by one, without wrap since at H the exit is common (`c+d=0`); in a B run v decreases by one, without wrap since at −H the exit is common (`d−c=0`). A zero in either order is a projected portal, not a turn. In particular these are integer distances, not just residues. Write

    e=(4uv−1)/p,     X_u=A^u B^v,     Y_u=D X_u D′⁻¹=[[p,−2v],[2u,−e]].       (1)

**Actual axis.** For positive u (either sign of v) there is a path O→E reading (1), allowing signed traversals. It can put **the entire g word** on the omitted f diagonal of the middle tile. The f part before it is directed; the f part after it is directed for v positive, backwards for v negative. No common slit need be crossed. To see this take the f tile `A^u Q`, `Q` the quadrangle with vertices `0,±1,∞`. Its diagonal goes from 0 to `1/(2u)`. In g coordinates this is 0 to `p/(2u)`, starting inside Q near 0 since `p/(2u)>1` (on the circle `|z|²=(p/(2u)) Re z`). In the terminal g chart the diagonal is `D′ B^(−v)` applied to the imaginary axis, tending to ∞ inside Q since `|2v|<p`. Thus it reads the reduced g word `Y_u` in that one f tile. At the two ends join to O,E by generic geodesic segments inside the respective g tiles. They read exactly the f runs by the quadrangle tree. This also follows by taking points very close to the ideal ends of the diagonal. Every maximal same-sign piece in the prescribed orientation or its reverse is a genuine directed path, hence occurs inside based odd returns by EISEN §8. This does **not** make a backwards piece free.

Write, for positive u,

    Y_u = B^(−x) U A^(−z),     x=nearest(v/e),    z=nearest(u/e).               (2)

Here x≥1, z has the sign of v and is nonzero, and U is empty or starts A and ends B, with arbitrary signs. Indeed the endpoints at infinity of `Y_u` and of its reversed word give the first and reversed last powers by nearest-even reduction (`p>2u,2|v|`); equivalently `U₂₂=−e`, `U₁₂=2(xe−v)`, `U₂₁=2(u−ze)` with absolute off-diagonals less than `|e|`. For `|e|=1` one gets the identity core, otherwise the stated exterior letters by free reduction. The rounding follows also from `p/(4u)=v/e−1/(4ue)` and its v analogue; e is odd. For v positive U cannot be empty since e ≡ 3 mod 4.

## 2. Two tests, using the same signed axes

Given two labels with positive first coordinates u,r, write their data `(v,e,x,z,U)` and `(s,f,y,w,V)`. Use the first axis followed by the **reflected reverse** of the second, so the two tapes of this based signed walk are

    A^u B^(v+s) A^r,          B^(−x) U A^(−z−w) rev(V) B^(−y).                  (3)

Reversing traversal and reflecting `τ↦−conj(τ)` preserves directions, fixes the portals downstairs and reads rev. In the following tests v is positive after swapping the inputs if necessary.

* **I.** Take v,s positive. The switch is `U=bar(V)`. Equivalently `e=f`, `e|u+r,v+s`, by (2): the off-diagonal entries are unique centered representatives and the remaining entry is fixed by determinant. These conditions give `4uv−1=4rs−1=pe`, exactly WINDSEMI §2 (3). In particular `k=gcd(u,r)`, `a=u/k`, `b=r/k`, `m=uv/(ab)` integral, `c₀=(a+b)/e` integral by coprimality with e, give `4mabc₀=p(a+b)+c₀`. Here and below the fractional-cut notation is only used for decoding. This tests the Type I gaps supported on private f slits in their portal positions: either positive gap longer than H in either run encounters a common side (apply the no-wrap rule from either end). Not all Type I solutions are claimed to have such a split.
* **II.** Take `s<0`, `v+s>0`. The test is

      z=−w,     U bar(V)⁻¹ = B^i A^(−t) B^j,     i<x, j<y, t>0.              (4)

  Exactly then (3) after reduction has the two directed three-run tapes, hence pays by EISEN §6. Necessity of `z=−w` follows because otherwise the A power separating the cores survives and U starts A and ends B; even for V empty there are two interior A runs. All Type II words occur. Indeed take their two f turns in order, negating both coordinates on the second (reversal). The no-wrap rule gives the f B-run length `v+s`; the two v,s cannot both be positive by the portal lemma below. This gives (3) and hence (4). In (4) one may actually discard the common suffix of U and `bar(V)` letter by letter. More generally cut the two g words at their maximal free cancellation in the middle of (3). Both cut points occur on the respective f diagonals by §1, in the same lifted g tile when the paths are joined at E. Join them inside that tile: the f run is the reduced `B^(v+s)`, and the retained g letters are directed. Thus this is a physical shortcut, not just a comparison of projected labels.

**Portal lemma.** Every visit to an O or E **projected f tile** on a directed based return can be retimed to visit the portal itself, simultaneously for all such visits. In particular at the minimum odd winding there is no internal projected O visit and at most one projected E visit. The same holds with the tapes exchanged.

Here are details. In the chart of an O tile, `D Q` meets only `B^j Q` among the g tiles: its real part lies between −p and p and it is outside the semicircles on `[−p,0],[0,p]`, hence outside all the little base semicircles under these translated strips. Interchange letters for E. On a nonempty stretch between consecutive projected portals the g word for the exact portal endpoints thus differs from the directed g word only by powers of the forced initial and final letters at the ends. Take the initial portal O by the color interchange of EISEN §13. The f word starts A and ends A or B according to the final portal, by the common-side rules; it cannot be pure by no-wrap. In an A-starting positive word containing B, the two entries of each column have the same strict sign and the columns have equal signs at an A ending, opposite at a B ending; this follows from the even negative continuant recurrence (or multiply alternating runs, noting that the newly changed column dominates the previous one in both absolute entries). The portal-to-portal g matrix has these same signs, by the positive diagonal factors. Thus in `B^i R B^j` or `B^i R A^j`, with R the remaining negative word, both end powers must be strictly negative. Explicitly in the first case R starts and ends in inverse A and has negative lower-left to lower-right ratio, forcing j negative to make the lower entries agree in sign; the upper to lower first-entry ratio is negative before applying the first power, forcing i negative. In the second case R starts inverse A and ends inverse B with lower entries of the same sign and upper/lower second entries opposite: again j and i must be negative. These signs follow by the same recurrence. An empty middle in the first case would force a pure B power, impossible. With empty middle in the second case use the signs of `B^i A^j`: the two entries in the second column have equal sign only for i negative, and the two bottom entries opposite only for j negative. Thus this case too is directed.

Join through all the true portals by geodesics as in MINWIND §1. The f tape is unchanged and the negative g words concatenate without cancellation, so it too is unchanged. At portals each nonempty leg has positive integral quarter-switch cost (MINWIND §1, EISEN §§6,13), additive across visits. An internal O visit splits off a smaller odd return. Two E visits would give either an odd return between them (exchange colors) or a deletable even return. This proves the lemma; a one-turn return in particular cannot visit E.

**No two whole forward gaps.** Even on arbitrarily many directed returns one can never retain both entire projected f gaps for the I test, in the indicated portal labels. The portal lemma would make both `Y_u,Y_r` negative, impossible for the nonempty opposite cores. An individual two-run gap between projected portals is a consecutive leg (no intervening portal by the no-wrap rule). The obstruction is independent of the labels matching and is not a deletion example.

## 3. A switch on actual degree-three paths at 3361

Use f run lists `(9,12,928)` and `(13,1,1516)`. Their g exponents starting in B, all negative, have absolute lists

    (94,1,1,1,1,1,2,1,1,3,1),     (66,3,1,1,1,1,1,1,1,1,1).

These are direct matrix identities `D P=Q D`, so both are actual winding-three returns. At the first f turns the labels are `(9,1027),(13,711)`, e=f=11. The two complete signed g axes have exponents

    (−93, 1, 1, 1,−1,−1),          (−65,−1,−1,−1, 1,−1).

Both joined cells after the first g power on the axis are on the given returns for suitable interleavings: these overlap by §1 and the words there are prefixes of both tapes, so join by generic geodesics. Leave the old paths here and use the rest of the two axes (second reflected and reversed). Thus no already-paying return is used as input. The first core equals the bar of the second. The gap ends do not even satisfy `i≡j` or `4ij≡i+j` modulo p for **any** of the four choices in FLOW §15. The output has `a=9,b=13,c₀=2,m=79`, giving denominators `pmab,mac₀,mbc₀`.

The new pieces matter. The continued f gaps pass through the projected exits after `A^9 B^n` and `A^13 B^n` for every `0≤n<1027,711` respectively. This is not a splice confined to masks imposing small second-run bounds. FLOW §18, including (31), is about **directed** winding-one payments only, not about the signed I test; the backwards segments cannot be retained as forward steps even with no deletions at all.

## 4. A global cut for paying reversals

Let r be the minimum odd winding in the full graph. Use the signed cover, and an integral edge cochain c for ν from EISEN §10, lifted from downstairs. Let d be the shortest c-distance from `O₊`. It is finite since the cover is strongly connected with no negative directed circuits. Put

    δ(X)=d(X*)−d(X),      σ(X→Y)=c(X→Y)+d(X)−d(Y) ≥ 0,

where star denotes the other sheet. Then δ is odd, runs from r to −r on every minimizing path `O₊→O₋`, and decreases weakly there since `σ(e*)−σ(e)=δ(X)−δ(Y)` and all minimizing edges are tight. Each such path has **one** crossing of the cut `δ>0`.

The I walk (3) has ν=1. Indeed its g word is `Y_u A^(−z−w) Y_u⁻¹ B^(−x−y)` by the mirror identity. Use `Ω=(Φ+2 exponent sum)/3` of WINDSEMI §5, with product correction `−sgn(c_M c_N c_{MN})` for lower-left entries. Its value on the conjugated negative A power is −1: the two corrections cancel since the conjugate has lower-left entry `−2(z+w)e²<0` and the outer conjugating factors have opposite lower-left signs. The final B power adds zero. The f value is 3, giving ν=1 by EISEN (5).

**Theorem.** Suppose r>1. For **any** signed based walk of winding 1, the total σ of edges used backwards, measured on the lifted walk, exceeds the forward total by exactly `r−1`. In particular backwards steps all on the signed union of minimizing paths cannot suffice, even allowing arbitrary new forward steps. For one contiguous reversed piece with both endpoints away from O, if it is borrowed from a minimum path downstairs it must cross the **unique cut edge on that path** in its lending orientation. This is simultaneous for the whole family of such loans. For any one minimum path at most `⌊2r/(r−1)⌋` walks can borrow disjoint sets of edge occurrences there (regardless of sheet; count all backwards traversals with multiplicity).

Indeed σ telescopes. On a minimum path the other-sheet σ sums to `2r`, proving the packing bound. For the single-piece assertion write the walk `L U⁻¹ R` and a minimum path `P U Q`, with L,R,P,Q directed and lifts of U on the latter running X→Y. The two new directed returns `P R` and `L Q` have total cost `r+1`. Neither can be empty by the endpoint hypothesis, which holds for the reversed cores of (3) since these keep the f label at a turn. Thus both costs are positive, hence even by minimality. With `b=c(PR)` we have `2≤b≤r−1`. L reaches `Y*` from `O₊`, so `δ(Y)≤c(L)−d(Y)=1−b<0`. R from `X*` leads to `O₋`, so `δ(X)≥r−b>0`. This proves the crossing assertion for interior loans. Conversely the cut alone gives no agreement of the middle words and no lower bound for the supply of loans.

## 5. Retaining one turn, with every other edge freely available

A particularly liberal descent rule retains **one** f or g turn from a supplied path (a switch of letter, not merely a point inside a run). Use only its projected label, allow all symmetries and take either `|u|` or `|v|` as an initial f exponent in the output I test or any output II. Indeed reflection changes both signs, color exchange interchanges the coordinates up to signs, and one can normalize the g tape to positive by exchanging A,B and inverting each. The rest of the graph is unrestricted; there is no requirement to use any old length, or to pick the second turn anywhere near the first. For II this permits **all** other data once the one exponent is kept; for I it refers to private gaps as in §2. Even this does not always pay at winding three.

**Finite check (EVIDENCE, one engine).** At 3361 use f exponents `(7,7,3,4,1,1,121)` and their reverse on the normalized g tape (starting with A). The two are related by `DXD⁻¹=Xᵀ` in the original chart. The f turns are

    (7,−120), (−655,−127), (−652,1589), (−1135,1585), (−1134,1619), (−121,1618).

The normalized second tape gives the same absolute choices by reversal, since its bottom rows are determined by the last runs of the first word read backwards with the signs flipped mod p. Possible initial exponents are `9,13,79,90,117,198,505,711,1027,1111` for the private I test and `1,5,25,29,34,170,841` for II. To check I take all `1≤u≤H` with positive centered v in (1), and test (2) against all others. For II take `u=k a`, `D₀=k m`, `(k,m)=1`, `e₀=4umb−p`, `e₀|a+b` in positive integers by EISEN §6. Then `umb≤(p+1)/3` since `a+b≤ab+1`. The enumeration uses these bounds, and the script checks §3 directly as well:

```
. ~/.bashrc; ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z121_switch.py
```

This path is **not** of minimum odd winding in the full graph. The cut of §4 is for the true minimum; at r=1 it gives no obstruction. The gap is to force an actual full-graph opportunity at the hypothetical minimum r>1, using the choice of new turns (or a different exit). The ability to fill in the entire signed axis at each turn does not by itself do this.
