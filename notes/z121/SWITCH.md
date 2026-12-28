# SWITCH — opposite turns inside the undamaged graph

## 0. Result

Result: Opposite middle words pay I at 3361; for minimum odd winding `r>1` and unrestricted minimum m, a §4 target reversing distinct occurrences of one minimum odd path needs a strict majority of the cut crossings if `r>m` and is impossible if `r<2m−1`; at arbitrarily large primes `p≡1 (840)` with ★, a degree-three return can have no reusable turn even with every other slit available.
Label: PROVED (rel. `EISEN` §§5,6,8,10,13, `MINWIND` §1, `WINDSEMI` §§2,5; §6 additionally Dirichlet, Siegel–Walfisz and the divisor bound); §3 arithmetic CERTIFIED (exact matrix identities, `scripts/z121_switch.py` and independent Opus replay); finite §5 screen EVIDENCE.
Scope: Full graph, not a deletion. A loan traverses actual edges backwards and is not an ordinary directed splice. No pointwise existence of the matching turns or proof of ES.
Review: cross-model [Opus at `e3a5e287b`](../../data/z121/xreview/REVIEW_SWITCH_OPUS.md), ACCEPT-WITH-FIXES. §4 line by line; §§1–2 algebra checked, portal sign argument, simultaneous retiming and physical shortcut reviewed by reading only. §3 arithmetic independently replayed; §5 script replayed, II list and companions of (9,1027) independently checked, not the full I list. §6 checked by reading plus a separate numerical instance. No dual-graph reconstruction or independent F2 check.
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

Reversing traversal and reflecting `τ↦−conj(τ)` preserves directions, fixes the portals downstairs and reads rev. In the following tests `v+s>0`, so take v positive after swapping the inputs if necessary.

* **I.** Take v,s positive. The switch is `U=bar(V)`. Equivalently `e=f`, `e|u+r,v+s`, by (2): the off-diagonal entries are unique centered representatives and the remaining entry is fixed by determinant. These conditions give `4uv−1=4rs−1=pe`, exactly WINDSEMI §2 (3). In particular `k=gcd(u,r)`, `a=u/k`, `b=r/k`, `m=uv/(ab)` integral, `c₀=(a+b)/e` integral by coprimality with e, give `4mabc₀=p(a+b)+c₀`. Here and below the fractional-cut notation is only used for decoding. This tests the Type I gaps supported on private f slits in their portal positions: either positive gap longer than H in either run encounters a common side (apply the no-wrap rule from either end). Not all Type I solutions are claimed to have such a split.
* **II.** Take `s<0`, `v+s>0`. The test is

      z=−w,     U bar(V)⁻¹ = B^i A^(−t) B^j,     i<x, j<y, t>0.              (4)

  Exactly then (3) after reduction has the two directed three-run tapes, hence pays by EISEN §6. Necessity of `z=−w` follows because otherwise the A power separating the cores survives and U starts A and ends B; even for V empty there are two interior A runs. All Type II words occur. Indeed take their two f turns in order, negating both coordinates on the second (reversal). The no-wrap rule gives the f B-run length `v+s`; the two v,s cannot both be positive by the portal lemma below. This gives (3) and hence (4). In (4) one may actually discard the common suffix of U and `bar(V)` letter by letter. More generally cut the two g words at their maximal free cancellation in the middle of (3). Both cut points occur on the respective f diagonals by §1, in the same lifted g tile when the paths are joined at E. Join them inside that tile: the f run is the reduced `B^(v+s)`, and the retained g letters are directed. Thus this is a physical shortcut, not just a comparison of projected labels.

**Portal lemma.** Every visit to an O or E **projected f tile** on a directed based return can be retimed to visit the portal itself, simultaneously for all such visits. In particular at the minimum odd winding there is no internal projected O visit and at most one projected E visit. The same holds with the tapes exchanged.

Here are details. In the chart of an O tile, `D Q` meets only `B^j Q` among the g tiles: its real part lies between −p and p and it is outside the semicircles on `[−p,0],[0,p]`, hence outside all the little base semicircles under these translated strips. Interchange letters for E. On a nonempty stretch between consecutive projected portals the g word for the exact portal endpoints thus differs from the directed g word only by powers of the forced initial and final letters at the ends. Take the initial portal O by the color interchange of EISEN §13. The f word starts A and ends A or B according to the final portal, by the common-side rules; it cannot be pure by no-wrap. In an A-starting positive word containing B, the two entries of each column have the same strict sign and the columns have equal signs at an A ending, opposite at a B ending; this follows from the even negative continuant recurrence (or multiply alternating runs, noting that the newly changed column dominates the previous one in both absolute entries). The portal-to-portal g matrix has these same signs, by the positive diagonal factors. Thus in `B^i R B^j` or `B^i R A^j`, with R the remaining negative word, both end powers must be strictly negative. Explicitly in the first case R starts and ends in inverse A and has negative lower-left to lower-right ratio, forcing j negative to make the lower entries agree in sign; the upper to lower first-entry ratio is negative before applying the first power, forcing i negative. In the second case R starts inverse A and ends inverse B with lower entries of the same sign and upper/lower second entries opposite: again j and i must be negative. These signs follow by the same recurrence. An empty middle in the first case would force a pure B power, impossible. With empty middle in the second case use the signs of `B^i A^j`: the two entries in the second column have equal sign only for i negative, and the two bottom entries opposite only for j negative. Thus this case too is directed.

Join through all the true portals by geodesics as in MINWIND §1. The f tape is unchanged and the negative g words concatenate without cancellation, so it too is unchanged. At portals each nonempty leg has positive integral quarter-switch cost (MINWIND §1, EISEN §§6,13), additive across visits. An internal O visit splits off a smaller odd return. Two E visits would give either an odd return between them (exchange colors) or a deletable even return. This proves the lemma; a one-turn return in particular cannot visit E.

**No two whole forward gaps (rel. the portal lemma, reviewed by reading only).** Even on arbitrarily many directed returns one can never retain both entire projected f gaps for the I test, in the indicated portal labels. The portal lemma would make both `Y_u,Y_r` negative, impossible for the nonempty opposite cores. An individual two-run gap between projected portals is a consecutive leg (no intervening portal by the no-wrap rule). The obstruction is independent of the labels matching and is not a deletion example.

## 3. A switch on actual degree-three paths at 3361 (arithmetic CERTIFIED)

Use f run lists `(9,12,928)` and `(13,1,1516)`. Their g exponents starting in B, all negative, have absolute lists

    (94,1,1,1,1,1,2,1,1,3,1),     (66,3,1,1,1,1,1,1,1,1,1).

These are direct matrix identities `D P=Q D`, so both are actual winding-three returns. At the first f turns the labels are `(9,1027),(13,711)`, e=f=11. The two complete signed g axes have exponents

    (−93, 1, 1, 1,−1,−1),          (−65,−1,−1,−1, 1,−1).

Both joined cells after the first g power on the axis are on the given returns for suitable interleavings: these overlap by §1 and the words there are prefixes of both tapes, so join by generic geodesics. Leave the old paths here and use the rest of the two axes (second reflected and reversed). Thus no already-paying return is used as input. The first core equals the bar of the second. The gap ends do not even satisfy `i≡j` or `4ij≡i+j` modulo p for **any** of the four choices in FLOW §15. The output has `a=9,b=13,c₀=2,m=79`, giving denominators `pmab,mac₀,mbc₀`.

The new pieces matter. In their forward readings the continued f gaps use the projected exits after `A^9 B^n` and `A^13 B^n` for every `0≤n<1027` and `0≤n<711`, respectively. A whole-exit mask at any of those positions would kill the construction. The 3361 signed I example is not in the large-p range of FLOW §18.2 or an application of (31); its backwards segments cannot be retained as forward steps even with no deletions at all.

## 4. A global cut for paying reversals

Let r be the minimum odd winding and m the minimum winding of **all** nonempty directed O returns in the full graph. We ask what follows if `r>1`, thus `m≥2`. A target T is any walk from O back to O with winding one and net exit count at least one (forward O exits minus reversed O exits). No positivity, syllable lengths or ET shape are required of it. This includes (3) for the I test: all reversed steps there are in g at nonportal f tiles and its start leaves O.

The I walk (3) has ν=1. Indeed its g word is `Y_u A^(−z−w) Y_u⁻¹ B^(−x−y)` by the mirror identity. Use `Ω=(Φ+2 exponent sum)/3` of WINDSEMI §5, with product correction `−sgn(c_M c_N c_{MN})` for lower-left entries. Its value on the conjugated negative A power is −1: the two corrections cancel since the conjugate has lower-left entry `−2(z+w)e²<0` and the outer conjugating factors have opposite lower-left signs. The final B power adds zero. The f value is 3, giving ν=1 by EISEN (5).

**Majority cut theorem.** Suppose `r>1`. Take **any** minimum odd path P. T may use arbitrary forward edges, including new ones, but every backwards traversal must be the reverse of a different edge occurrence of P **downstairs**, in any order. If `r<2m−1`, not even one T can be financed this way. In all cases there are no two T's financed from disjoint sets of occurrences. In fact when `r>m` there are simultaneous cuts on the signed cover, crossed once by every P: a T must use backwards the crossing edges of P for a **strict majority** of the cuts. A single reversed stretch taken contiguously from P must include the same central crossing as every other such loan from P. No deck condition is assumed on the borrowing. When `m=r`, even unrestricted repetition of backwards edges from the unsigned union of **all** minimum odd paths is insufficient.

**Proof.** Lift an integral edge cochain for ν from EISEN §10, **subtracting m on each O exit**. Denote the result by c. There are no negative directed circuits, by EISEN §10 and splitting at visits to O. In the signed cover let d be the shortest c-distance from `O₊`; it is finite by strong connectivity. Put `D₀=r−m`. Then `d(O₋)=D₀`: any such path has an odd component at O costing at least `D₀` after subtraction, and P has just one O departure by minimality. Put

    δ(X)=d(X*)−d(X),      σ(X→Y)=c(X→Y)+d(X)−d(Y) ≥ 0,

where star denotes the other sheet. Along any P, σ is zero; δ decreases weakly from `D₀` to `−D₀` since `σ(e*)−σ(e)=δ(X)−δ(Y)`. Thus an occurrence of P can lend at most its δ drop to backwards traversals, even allowing the other sheet. On any T lifted from `O₊` the total σ on backwards edges minus the forward total is at least `D₀−(1−m)=r−1`. This gives the exclusion at `2D₀<r−1` and the stronger union statement at `D₀=0`. With `D₀>0` use the `2D₀` cuts `δ>j+1/2` for `−D₀≤j<D₀`. Each drop counts its crossed cuts exactly; `r−1>D₀` proves the majority. A contiguous stretch gives consecutive cuts, hence includes both central ones. More generally with at most k contiguous loans one can mark at most `2k−1` cuts in advance and at least one must be used: take the cuts numbered `⌈i D₀/k⌉`, `1≤i≤2k−1`, in order from one end. Every gap left has at most `D₀/k` unmarked cuts. ∎

Thus **two disjoint loans would force II**, even for targets with no individual decoder. This gives no way to choose the targets. In particular surjectivity of the signed period allows unrestricted backwards edges and does not provide this packing. For the specific I switch, (3) uses exactly one reversed corridor when U has all exponents of one sign, and as many reversed blocks as there are maximal same-sign blocks of U in general (the other core uses the reversed opposite signs). Their occurrence on a minimum path has not been shown.

## 5. Retaining one turn, with every other edge freely available

A particularly liberal descent rule retains **one** f or g turn from a supplied path (a switch of letter, not merely a point inside a run). Use only its projected label, allow all symmetries and take either `|u|` or `|v|` as an initial f exponent in the output I test or any output II. Indeed reflection changes both signs, color exchange interchanges the coordinates up to signs, and one can normalize the g tape to positive by exchanging A,B and inverting each. The rest of the graph is unrestricted; there is no requirement to use any old length, or to pick the second turn anywhere near the first. For II this permits **all** other data once the one exponent is kept; for I it refers to private gaps as in §2. Even this does not always pay at winding three.

**Finite check (EVIDENCE, one engine).** At 3361 use f exponents `(7,7,3,4,1,1,121)` and their reverse on the normalized g tape (starting with A). The two are related by `DXD⁻¹=Xᵀ` in the original chart. The f turns are

    (7,−120), (−655,−127), (−652,1589), (−1135,1585), (−1134,1619), (−121,1618).

The normalized second tape gives the same absolute choices by reversal: if `P=X Z` with `P₂₁≡0 mod p`, the bottom row of `rev(Z)` is projectively that of `bar(X)` mod p since `Z⁻¹=P⁻¹ X`. Possible initial exponents are `9,13,79,90,117,198,505,711,1027,1111` for the private I test and `1,5,25,29,34,170,841` for II. To check I take all `1≤u≤H` with positive centered v in (1), and test (2) against all others. For II take `u=k a`, `D₀=k m`, `(k,m)=1`, `e₀=4umb−p`, `e₀|a+b` in positive integers by EISEN §6. Then `umb≤(p+1)/3` since `a+b≤ab+1`. The enumeration uses these bounds, and the script checks §3 directly as well:

```
. ~/.bashrc; ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z121_switch.py
```

This path is **not** of minimum odd winding in the full graph. The cut of §4 is for the true minimum; at r=1 it gives no obstruction. The gap is to force an actual full-graph opportunity at the hypothetical minimum r>1, using the choice of new turns (or a different exit). The ability to fill in the entire signed axis at each turn does not by itself do this.

## 6. The unused-turn example persists at arbitrarily large primes p≡1 (840)

**Theorem (PROVED rel. Dirichlet, Siegel–Walfisz, the divisor bound and §1–2 inputs).** For arbitrarily large primes `p≡1 (840)` with an actual unrestricted ★ payment, there is a directed based return of odd winding 3, with no projected interior O or E on either tape, such that **not one** of its turns works in §5's rule. Even the I companion gap can be left unbounded, provided the retained gap is private. This time we do not restrict the new slits at all or specify a graph from which the return is taken. In particular a descent requiring at least one old turn at every step cannot take this return **directly** to 1 or to the I exit. Same-cost moves, or exploiting minimality in the full graph, are not excluded.

### 6.1. Supply in one progression

Choose arbitrarily large odd n with

    n≡2,1,3,1 modulo 3,5,7,11 respectively,      q=12n−5 prime.

Dirichlet applies to q since these conditions and oddness give a reduced class. Set `X=exp(n^(1/20))`. On primes in `(X,2X]` impose

    p≡1 (840),     p≡−1 (11),     5p≡1 (4n),     36p≡−1 (q).                    (5)

In addition require the centered residue of `−n/(4n−1)` mod p to be positive, and

    p≢ ±(4n−1) mod 4(3n−1),          p≢ ±(8n−3) mod 4(5n−2).                       (6)

There are `≫X/(n² log X)` such primes. Indeed (5) is a reduced class of modulus `O(n²)` by CRT; `4n−1` is coprime to this modulus. Exactly half its unit classes give the sign, since `−n/(4n−1)` is represented by `(L p−n)/(4n−1)` with `L p≡n mod 4n−1`, and we need the lower half of the reduced residues L. Apply Siegel–Walfisz to the combined classes (all moduli are fixed powers of log X or smaller). Each exclusion in (6) costs `O(X/n³)` integers even ignoring the sign, since the gcd of either modulus with that in (5) is bounded. The mod-11 condition gives ★ with outer letters `1,(p+1)/11` and multiplier 3.

Use the f word

    [n,1,1,1,1,1,w],         w=(3p+5n−2)/q.

The first six runs have matrix `[[5,−6],[10n−4,−q]]`. Thus w is integral by (5), and the completed matrix satisfies `D P D⁻¹=Pᵀ`, giving the reversed exponents on the normalized second tape and winding 3. At the six turns the primitive bottom rows are `(±2A,±B)` with absolute data

    (A,B) = (n,1), (n,4n−1), (3n−1,4n−1), (3n−1,8n−3),
            (5n−2,8n−3), (5n−2,q).                                            (7)

This also verifies no intermediate projected portal: the interior runs have length one, the initial and final A runs have length below H, and no turn has a zero coordinate. The absolute choices from the second tape are identical by reversal as in §5.

### 6.2. Large coordinates: rigidity of **any** companion

The absolute choices of §5 are given by the centered lifts of `A/B,B/(4A)` up to sign. Write

    h=(L p+δ A)/B,         j=(M p+η B)/(4A),         δ,η∈{−1,1},                    (8)

with h,j positive and at most H. Except for h=n in row 1, all these coordinate expressions have positive leading coefficients, `L,M≪n`, `(L,B)=(M,4A)=1`. We have `M≠1` in every row by (6) and `5p≡1 mod 4n` (within each pair of rows with the same A, consecutive B's sum to `4A`, and `M=1` requires `p≡±B mod 4A`). In row 2 the positive choice h has `δ=−1` by the sign condition. In row 1 the original centered pair has opposite signs, since `v=(1−5p)/(4n)`.

**II.** For either large coordinate write `h=(L p+δ A)/B`, renaming `(A,B,L,δ)` as `(B,4A,M,η)` for the second choice. If h works, §5 gives

    p=4h m b−E,     E=(h/k+b)/d,        k|h,    m,b,d,k>0.

Here `h≫p/n`, `m b≪n`. Thus `Δ=4m b L−B` cannot be negative. At zero, `E=δ A/L` forces `L=1` by coprimality since `L|B`; but 4 must divide B, so this is a second choice, excluded. At positive Δ we have `E≫p/n`, forcing `k,d≪n`. Then

    (4m b k d−1)(L p+δ A) = B(k d p+k b)

holds in both coefficients separately since every possible constant discrepancy is bounded by a fixed power of n, less than p. Hence `L=k d Δ`, `δ A=k b Δ`, and `Δ|B`. Since `(A,B)=1`, we have `Δ=δ=1`, `B≡3 (4)`, `A≤(B+1)/4`. This excludes every second choice and all remaining first choices by (7) and the sign in row 2.

**I.** Both coordinates of the retained private gap have to be h,j in (8) up to exchange, since `4hj≡1 mod p`; the original centered signs must agree. This excludes row 1 and forces `δ=η`. Put

    E=(4hj−1)/p = (LM p+δ(LB+MA))/(AB).

A companion `r,s` requires `rs=hj`, `h+r=c E`, `j+s=d E`, so

    c d E=c j+d h.                                                             (9)

The multipliers c,d are polynomially bounded in n even if the companion need not be private. In fact `h/E=A/M+O(n²/p)` and `j/E=B/(4L)+O(n²/p)` by (8). Both main terms are at distance `≫1/n` from an integer by coprimality, `M>1` and B odd. Thus `r,s≫E/n≫p/n³`. Their product is at most p², giving `c,d≪n⁵`. As in II, compare coefficients of (9) after clearing denominators:

    c d LM = c M B/4 + d L A,       c d (LB+MA) = c B²/4+d A².

The first identity times `B/M+A/L` contradicts the second, by the strictly positive cross terms. No other private gap with just the retained first coordinate is possible since its positive inverse coordinate is unique in the centered range.

### 6.3. The small coordinate n

It remains to arrange no II payment starting at n. The elimination of h=n cannot rely on leading terms since here many companions may be small. We bound the number of such p in (5) with no use of (6). A hit would give

    a|n,    k=n/a,    p=4n m (d E−a)−E,      5E=4n j−1,

where `b=d E−a>0` and the last condition follows from (5). Now `j≡4 mod 5` since `n≡1 mod 5`, so `E≥3n`, `b≥(2/3)d E` and `m d j ≪ X/n²` by `n m b≤(p+1)/3`.

Fix a and take dyadic boxes on m,d,j. A box with side scales `M,D,J` and largest side at least q contributes `O(M D J/q)` triples satisfying `36p≡−1 mod q`. Indeed this last congruence, substituting E above, is linear in each variable separately. Count in the largest variable unless its coefficient vanishes. The singular cases below also save q on the box, since the indicated variable then lies in one residue class with its first possible positive value `≫q`:

* For m free, `d E≡a` forces `36E≡1`, thus `60j≡41`.
* For d free, either `m≡0` or `E≡0`. In the latter case `60ma≡1`, whence `25m≡k` using `60n≡25`. Since `k≤n<q` and `5∤n`, equality `25m=k` is impossible, so `m≥q/25`.
* For j free, `4n m d≡1` forces the same `60ma≡1`.

Here all congruences in the box count are modulo q. The smaller boxes together cost `O(q³)` per a. Thus at most

    O(τ(n)(q³ + X(log X)³/(n² q))) = o(X/(n² log X))

integers interfere, using `τ(n)=n^o(1)` and our choice of X. This proves the theorem. No inference at a prescribed prime is made from the progression count. The pointwise statement remains §4's forced cost of backwards edges, not that any pair of turns matches.
