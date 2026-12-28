# REVIEW_THREE_OPUSC: hostile cross-model review of THREE §§8–12 (R2: Fricke-symmetric donors, centred signed loans, one-loan descent)

Reviewer: Claude Opus 5.5 (independent of the Astra author). Commits reviewed:
* `0eb22ecf0`: §§8–10 (the first R2 round; `git diff 509953980..0eb22ecf0`);
* `db9fdcdde`: §11, the B-touch theorem (`git diff 0eb22ecf0..db9fdcdde`);
* `087c1e036`: **final pin**, which adds §12 (one loan, not two) and R2 §0 edits (`git diff db9fdcdde..087c1e036`, both commits `3e7133d54` and `087c1e036`).

**The verdict is on `087c1e036`.** Its scope is §§8–12 plus the §0 lines that describe them. The §§4–7 fixes in `3e7133d54` (the OPUSB items) are outside this scope and were not checked here. Earlier sections and upstream notes are taken as stated, and only their interfaces are checked. No lane scripts or data were added in these commits, so the replay below is the reviewer's own.

## Verdict: **ACCEPT-WITH-FIXES** (minor; none affects a theorem)

I found no mathematical error in §§8–12. I re-derived every displayed identity and every inequality step. The sharpest claims are the touch theorems (§9: `r≥8n+1`; §11: `r≥9`) and the §12 descent. Each closes as written, up to the small precision gaps listed under Fixes. **No CLAIMED proof of ES, and no major flaw.** Triage **NULL** (WAVES line only), STATUS delta none: I agree with the note.

## What I checked, line by line

### §8 (symmetric return, midpoint, existence, one donor)
* **Symmetry ⇔ `Dγ=γᵀD`.** With SPLICE's `Q=E D P D⁻¹ E` and `E Wᵀ E=rev W` (since `E Aᵀ E=A` and `E Bᵀ E=B`), `F=rev G` is equivalent to `D F D⁻¹=Fᵀ`. Hence `Dγ` is symmetric. For `r=1`, FLOW (19) with `F=rev G` forces `(u,v,w)=(r,t,s)`, so `k=m`, so `k=m=1`: this is `II₁`. Correct.
* **The half-turn.** Write `γ=[[a,b],[pc,d]]`. Then `Dγ=γᵀD` forces `b=c` and `WγW⁻¹=γ⁻¹`. So `(γW)²=W²` is scalar, and `γW` is an orientation-preserving involution with determinant p. The argument that the midpoint is not on a slit, and the disjointness of a private slit from its mate, are correct: two geodesics meet at most once, and a crossing point would be fixed.
* **(15).** I re-proved the separation chain myself. Start and `g_b` lie on the same side of `f_{a+1}`, because the P geodesic crosses `g_b` before the midpoint and `f_{a+1}` after it. So the far side of `f_{a+1}` lies beyond `g_b`, and a reduced (positive) g itinerary then contains P's prefix through b. Correct. This needs a **common starting lift**, which is implicit in "sharing that prefix".
* **(16).** I checked `det=p`, `U,K≡3 (4)` and `z` even from the lifts with diagonals `1 mod 4`. I checked that `x=(z+i√p)/U` satisfies `M(x)=−1/x` (computed). Quadrangle membership is equivalent to `|z|<U` and `|z|<K`. Q is invariant under `x↦−1/x`. Negative definiteness follows from `Dγ=YMYᵀ` and the diagonal sign `(−1)^{#B-runs}`, with `#B-runs=r` on each tape for a symmetric return (`4r=2k_f+2k_g`, `k_f=k_g`). The extreme cuts fail `|M₂₁|<|M₂₂|`, which I spot-checked on three-run words.
* **Existence at every p≡1 (4).** `(−p|U)=(−1|U)(p|U)=1`. K is `≡3 (4)`. The reduction preserves the determinant and both residue classes, and terminates. Then `Y=DXM⁻¹` is integral: the bottom row of X lies in the left kernel of `adj M` mod p. Y has `det 1`, is `≡I (2)`, and has diagonal `≡1 (4)`. I computed this mod 4 by hand and replayed it. `γ=XYᵀ` holds because `rev(E Y E)=Yᵀ`.
* **One donor.** `V*V=C*P⁻¹C` has winding `2c−r` by additivity and star, and is nonempty by parity. Correct.

### §9 (A-touch)
* **The reduction to `i=j=a` and `α,β≥1`.** This includes the identification of D* prefixes through `F_P=rev G_P`: the D* f-prefix is the D g-suffix, and the D* g-prefix is the D f-suffix. Correct.
* **The median-overlap argument.** I re-proved it independently: at most one of the three endpoints lies beyond any side of a tree median.
* **Shape.** The f letters `a,a+1` of P are A by the mate block, so by maximality the abutting donor letters are B. This gives nonempty f portions, nonempty g portions, `k_f+n_g=8`, hence `(3,5)` and the displayed shape.
* **The B-run count `2r+2=2r+4−#merges`.** It forces a whole A-run. This is a good argument, and correct.
* **(17).** Computed: `(8)` is `A^nB^S D A^uB^i=[[−E,−2(S−iE)],[2d,−(q₀+4id)]]`. Comparing `B^{−β}(8)` with (16) gives `z=2d`, `K=k`, `U=E−4βd` and `i₀U=S+βq₀+d`.
* **(18).** I re-derived the chart geometry. The entrance side `(−1,0)` comes from `A⁻¹Q`. Earlier g tiles are `BᵏQ=Q−2k`, left of `Re=−(2α−1)`. The images `M(−1)`, `M(0)` and `M(1)` are as stated, and the pole `K/2d` lies outside `[−1,1]` because `K>2d`.
* **The deduction to (19).** `β≥2` is impossible because `(β−4/3)K<−3d`. Then `α=1` and `i₀=1` (if `i₀≥2` then `U<2K/3`), and `U−K=S−3d<K/(4n)−3d`. Correct. The note's intermediate bound `−4βd+d` is weaker than what is available, which is harmless.

### §10
* `B⁻¹MA⁻¹` checked (computed).
* The bounds `x≥2m/(2m−1)` and `0<y≤2l/(2l+1)` hold by the all-2 comparison. I checked them on 4000 random words, and confirmed they are attained by all-ones exponents.
* The top-row formula is correct. `dx/dy` has numerator `KU−4d²=p` (computed).
* The boundary rearrangement to `U−K≥(K−2d)/2m+(K+2d)/(2l+1)+K/(2m(2l+1))` is correct (sympy solve). From there the chain gives `1/(2m)+1/(2l+1)<1/(4n)`, then `4/(2r+1)<1/(4n)`, then `r≥8n`, hence `r≥8n+1` by parity. `m,l≥1` because the whole mate run is preceded by B on both tapes.

### §11 (B-touch)
* **Abutting letters and run counts.** The abutting donor letters are A, and the f-cut lies in A. The run count gives `(k_f,n_g)∈{(3,5),(5,3)}`. **Full B-run:** the f split at a cuts a B-run (`+1`), and each retained end of the g run adds `+1`. Then `2r+2+e=2r+2` forces `e=0`. Correct.
* **(20), the no-B case and (22).** All computed: `z=−2S` and `−Q=1` contradict `Q=K+4βS>0`. In (22), `βU−z/2=i₀Q−u≥(3Q−1)/4`. The other end's second column is `(2(Jq₁−Z),−q₁)`.
* **(21).** Re-derived. The entrance `Re=1` comes from `B⁻¹Q`. Earlier g tiles lie inside the disk on `(0,1/(2α−1))`, since `A^{k}(Q)` has vertices `1/(2k±1)` and `1/2k`. The endpoint `−U/z` lies outside in both signs. The exit side gives the second inequality with `+2(β−1)z`.
* **(23).** `(2β−3)U+4d₀<1` is algebraically exact, and gives `β=1`, `U>4d₀` and `3K≤4U−4d₀+1`. Excluding five-run g: `d₀=2(Jq₁−Z)≥4q₁/3` and `q₁=K−2αd₀`, so `(2α−1)U<11d₀/4<4d₀`. Correct.
* **The three-run case.** `α=1`: from (21) and (23), `(6α−7)U<−6αd₀+2d₀+1`. `i₀=1` at both ends. The "smaller Q" strictness uses `K≥U+1` (integers), which suffices; see the Fixes list.
* **The formulas for u, w, `4uv` and `4wh`.** `h≥2` holds, and (24) holds, including `29x≤7(U+1)` (eliminating d₀).
* **`A⁻¹MB⁻¹` and `x=(U+z)s+(U−z)t+Ust`** (computed). The bounds `s≥1/(2m+1)` and `t≥1/(2l+2)` were checked on random words, including `m=0`.
* **The final chain.** `225x≥64U−60d₀`, then `180x≥49U−15`, then `161U≤1695`, contradicting `U≥11` (computed). Correct.

### §12 (one loan)
* **Splitting T.** For `P=IBJ` and `T=VB⁻¹W`, the returns `C=IW` and `D=VJ` are directed, with `ν(C)+ν(D)=r+1` by additivity. Both lie in `[2,r−1]` unless one of them pays Type II.
* **One-half loans.** D (or C) covers the midpoint coordinatewise, so §8 applies to D* (or C). It gives cost `2ν−r≤r−2` through the same fixed cell. Correct.
* **One-tape loans.** The f coverage gives `i≥j`. Then (15) and §8 force exact touch with `α+β≥2` uncovered letters inside the block, so a one-edge loan is impossible. I checked the claim that §§9–11 use **only the sum** `r+1`. It enters in the splice winding `ν(C)+ν(D)−r=1` and in the B-run total `2(ν(C)+ν(D))`. §8 payments become "cheaper symmetric return" instead of `II₁`, which is what the Corollary states. Correct.
* **Empty donors.** For `C=∅`, (15) with `i=0` puts the end cut in the first half. The net-exit count holds: forward exits plus backward entries equal forward entries plus backward exits on a closed walk. Hence net exits equal net arrivals, which justifies the star reduction. The deletion of an initial O-return of cost `≥2` is correct. `C=D=∅` would force `T=P⁻¹`, of winding `−r`, which is excluded (unstated but trivial).
* **The `r=3` conclusion.** A cheaper symmetric return has winding 1, i.e. `II₁`; otherwise a cost-1 donor gives Type II. Correct.

## Required fixes (all minor, form/scope)

1. **F4 and F2 screens (§0 table) are not updated for §12.** At `r=3`, §12's output can be any Type II via a cost-1 donor, not necessarily `II₁`. "R2's symmetric payment is `II₁`, so its sufficient coverage conditions cannot hold at 3361" is true for the half-cost donor tests of §§8–11. It is false as a description of §12, whose hypotheses could hold at a `II₁` zero that has some other winding-one return.
   * F4: scope the sentence to §§8–11, and state that §12 yields Type II, or a cheaper symmetric return through the same fixed cell, with no ★ or `II₁` guarantee.
   * F2: add that §12 asserts no even multiplier.
2. **§8, final sentence.** Make "At a symmetric odd minimum, no cheaper match is possible…" precise. As written, "cheaper" is ambiguous. The proved fact: if P is a minimum odd return and symmetric, then every directed return matching P beyond the midpoint on one tape has cost `≥r`, because `2c−r≥r`.
3. **§8, (15) and one donor.** State explicitly that "sharing a prefix" means from the common starting lift (terminal lift for suffixes). This is used throughout but implicit.
4. **§11, the "smaller Q" step.** "by `K>U>4d₀`" gives only `7K−12d₀−1>4U−1` over the reals. Add "and `K≥U+1` (indeed `K≡U (4)`)" for strictness.
5. **§12, the empty-donor paragraph.** Add the one-line exclusion of `C=D=∅`. Note that "net O departures" treats a loop edge at O, if any, as both an exit and an arrival; or state that there are none.
6. **Label and pins.** [LOAN](LOAN.md) is not in this branch's tree at `087c1e036` (it lives on `side-agent/z122-loan`), and LOAN has "Review: none" at `0cc1444e7`. The note says the needed arguments are supplied, which I confirm for §§9–12: the median overlap, shape and run count, the splice winding, and (4)'s `d`. Keep the pin, and add "self-contained modulo EISEN/WINDSEMI sign formula" so the label does not depend on an unreviewed note.
7. **§0 Review line.** Add this review for §§8–12 at the final pin.

## What was not checked
* **Upstream inputs, taken as stated.** These are FLOW §14.3, EISEN (5)/(7)/§§8,10 (the sign/winding formula, geodesic realization, strong connectivity), MINWIND §5 (the relative matrix as an exact downstairs invariant) and WINDSEMI §§5,18. Also the additivity of winding on cut concatenations, and the claim that generic broken geodesics with prescribed tree itineraries realize directed paths without crossing common slits.
* **No brute-force falsifier of the touch theorems or of §12.** I did not search actual returns in the dual graph at a prime; that would need the cell graph and word enumeration. All checks are symbolic, on random words, or on small explicit families.
* **Out of scope.** §§1–7, and the `3e7133d54` edits to §§0, 4–7.

## Replay (reviewer's own, not committed elsewhere)
The script is `/tmp/r3c/replay.py` (sha256 `fbd408100db1102616ff730555517465ea3b63424af3d5098540e9da3af8acbd`). It ran as `uv run --offline --no-project --with sympy` (sympy 1.14) under `ulimit -v 4000000`, `timeout 900`, as one process. Result: 22 OK and 0 FAIL. It covers:
* the symbolic identities (8), (17), §10 `B⁻¹MA⁻¹`, `dx/dy∝UK−4d²`, the §10 boundary formula, (20), (22), the §11 no-B case, the §11 other-end column, `A⁻¹MB⁻¹`, `x=(U+z)s+(U−z)t+Ust`, and the final §11 arithmetic;
* 4000 random words checking the §10 bounds on `x,y` and the §11 bounds on `s,t`, which are tight at all-ones exponents;
* the (16) reduction, admissible at all 383 primes `p≡1 (4)` below 6000;
* the lift `X,Y` in the level-two group with `Y⁻¹DX=M`, at 12 primes;
* all 196 `II₁` returns `A^aB^dA^b` with `a,b,d≤24`, prime `p=4ab−(a+b)/d`: `DF=FᵀD`, and among the cuts with `a+b=L` exactly one, an interior one, satisfies (16).

The first replay run had a FAIL on the `i₀U` line. It was a sign error in my test, not in the note; the corrected check passes.
