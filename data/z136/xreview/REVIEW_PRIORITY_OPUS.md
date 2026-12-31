# Hostile cross-lab review — z136 PRIORITY (Astra) at 20447af27

Reviewer: Claude Opus (side agent z136-rpriority), 2026-12-31. Target: `notes/z136/PRIORITY.md` at `20447af27`. The diff
`fe0055107..20447af27` contains no PRIORITY scripts or data. I compared against the BP text in
`.pi/side-agents/campaign-z136/bp/bar.txt` (lines 42–67, 68–160, 296–335, 436–470) and against THROAT at `a3a0aa944`
(§§0–2 head).

**Verdict: ACCEPT-WITH-FIXES** (fixes are to form and labels only; I found no mathematical error). Neither a CLAIMED proof
nor a major flaw. ES is untouched.

## 1. What was checked and how

### 1.1 The BP input against the source (§1 "Precise input")
* (V), pp. 1–2 (bar.txt 52–56): the inequality is `h_K ≤ η h_L + O(1)` off a proper closed Z, for smooth projective
  geometrically integral W over F, big L and rational η>0. It has no boundary and no truncated counting term. The note
  quotes it correctly. "Only η=1 for the affine results" is at bar.txt 68 and 850. The AI attribution is at line 13.
  BP state that (V) is Vojta's main conjecture for rational points with empty boundary and a special case of OAI26
  Thm A (unrefereed; there is a Lean formalisation, lines 59–67).
* Cor. 1.4 (bar.txt 134–137, p. 3): `A ⊂ V(Q)∩Z^s`, V closed of degree ≤ D, and `a⁺_log(Y) ≤ b` for every geometrically
  integral Y ⊂ V over ℚ with `A∩Y_sm≠∅`. The conclusion is `≪_{s,D,ε} P^{b+ε}`. The constant depends only on (s,D,ε). BP
  line 121 also says that the bounds do not involve the heights of V's equations. So the uniformity over the dilated
  cubics V_q is legitimate. The note's paraphrase is faithful. The deduction from Prop. 3.2 is on p. 8 (bar.txt 447–451),
  which matches the note's citation.
* (1.2) and Lemma 2.2 (bar.txt 97–106, 296–314) give the threshold as `inf{t≥0: K_R+B+tH pseff}`, where B is the
  *reduced* inverse image of infinity and is SNC. Points have threshold 0. The note quotes this correctly.
* Lemma 2.3 (bar.txt 316–335) gives `max(0,(2−2g−h)/deg Y)`. In the affine case the threshold is positive iff Y_K is the
  image of a nonconstant polynomial map. The note excludes polynomial maps over ℂ, which is stronger, so this is fine.
  Surjectivity A¹→Y holds because the normalisation is finite, so "through even one image point" is the right test.
* Thm 1.2 really is inapplicable: the leading form of M is `−abc`, which is isotropic mod every p. The note is right to
  avoid it.

### 1.2 The deduction (§1 "Deduction")
These were hand-checked and replayed in sympy:
* `(a+b+c)²=abc` on M, `(x+y)²=P₀(xy−x−y)` on L, and the inverse `x=(a+b+c)/a`.
* Injectivity, positivity and S-integrality of the images (M from the pair products; L from `x,y,xyz`).
* Denominators: q (the lcm of the reduced denominators) divides `den x·den y·den z ≤ H^{3A}`, and q consists of
  S-primes only. The bound `|q·coord| ≤ 4H^{3A}` holds: write each coordinate over the product denominator, then
  numerator ≤ 4H^{3A} for P₀ and ≤ H^{3A} for the others, and q/den ≤ 1.
* Rankin: `#{S-numbers ≤ X} ≤ X^σ∏(1−ℓ^{−σ})^{−1}`, and `#S ≤ B₀ log H/log 2` gives
  `log∏ = O_{B₀,σ}((log H)^{1−σ})`. This holds uniformly when S varies with H.
* Dilation `u↦qu` is a linear automorphism of ℙ³ fixing `w=0` and the hyperplane class. Thresholds, smoothness and
  polynomial-curve status are therefore invariant, and the degree stays 3.
* Summing over q gives `H^{3Aσ+o(1)}·(4H^{3A})^{ε}`, so the conclusion follows. No hidden common denominator is used.

### 1.3 Surface thresholds (§1.1)
All of the following were replayed in sympy (one process, under 45 s, `ulimit -v 2e6`, mktemp scratch):
* The affine singular loci are exactly the origin for both M and L.
* The singular points at infinity were found from the charts `{coord=1, w=0}`, which cover the plane at infinity. M has
  none. L has only the `P₀`-vertex, where the quadratic part `w(x+y)−xy` has determinant −1/4, so it is a node.
* M at the origin: the completion `4F = u² − ab(ab−4a−4b)` is an exact identity. The a-chart strict transform is
  `t² − a v(av−4−4v)`, and I factored it. The point is D4, with three A1 points on the first exceptional line at
  v=0, −1, ∞. The u-chart misses the exceptional set because `1 = αβ(…)` has no solution at u=0.
* L at the origin: `(1−x)²G = x⁴+tv` is an exact identity, and (x,t,v) are local coordinates (the Jacobian in
  (x,y,P₀) is invertible near 0). The point is A3. The note's chart claims hold: the x-chart has one A1 and the t- and
  v-charts are smooth.
* Crepancy: each centre has multiplicity 2 in a smooth threefold, so `K_{Bl}=π*K+2E` and `X'=π*X−2E`. The note's
  argument is correct.
* L boundary at the node: the multiplicity m of E in π*(w) satisfies `(L̃_x+L̃_y)·E + mE² = 0`. This gives `2−2m=0`,
  so m=1, which agrees with the note's direct argument. B is a 4-cycle (L_{P₀}, L̃_y, E, L̃_x) and is SNC. M's boundary is
  a 3-cycle, smooth with transverse vertices, and every line has multiplicity 1 because `abc` and `P₀xy` are reduced.
* So `K_R+B = π*(K_X̄+H_∞) = π*(−H+H) ∼ 0`, and both surface thresholds are 0. The geometric-integrality argument via
  isolated singularities is correct.

### 1.4 Curve thresholds (§1.2)
Checked by hand, with the flip coefficients and centre values replayed:
* **M.** The flip `c' = ab−2(a+b)−c` has `cc'=(a+b)²`, so it preserves positivity and polynomiality. Each coordinate is >4.
  * If k>j, the left side has exact degree 2k, so k=i+j and `deg c' ≤ 2j−k = j−i < k`.
  * If k=j>0, then i=0 (the right side has exact degree i+2k).
  * The conic centre `b=c=2a/(a−4)` and the central value `a³/(a−4)` are confirmed (the gradient vanishes there). The
    discriminant `a(a−4)>0` gives two independent linear factors, and a product of these that is a nonzero constant
    forces both to be constant. Correct.
* **L.** The flip `x' = (P₀−2)y−P₀−x` with `xx'=y(y+P₀)` is confirmed. So are the inequalities `x'>0`,
  `x'y−x'−y>0` and `x'>1`.
  * The constant-y case works: `x+y = y²/(y−1) ≠ 0` at a root of `(y−1)x−y`.
  * The constant-P₀ conic is confirmed, with central value `P₀²/(P₀−4)`.
  * In the all-nonconstant case the right side has exact degree `i+j+k`, so `k ≤ j−i` and `j>i`. The new degree
    `i+max(i,k)−j < j` is correct.
  * P₀ is invariant under the x/y flips, so the descent ends in an excluded case. The case i=j is impossible since k>0.
    Correct.
* The note correctly does not use BP's Lemma 2.5 or any classification of the exceptional set. It excludes every
  polynomial curve through a point of A directly. This covers curves in "moving" exceptional sets.

### 1.5 The all-numerator count (§1.3)
* `m ≤ 3n^{A+1}`. The normalised row satisfies `1/x+1/y+1/z=1` with height ≤ n^{2A+3}.
* S-integrality transfers because the S-primes are the primes of n. The weight is `∑_{ℓ|n} log ℓ ≤ log n`, so B₀=1.
* For fixed (x,y,z):
  * M: `2v_ℓ(m) ≤ v_ℓ(num xy)`, so m′ divides num(xy).
  * L: `v_ℓ(m) ≤ v_ℓ(num x)`.
  * Both give divisor-bound multiplicity. The S-part of m comes from Rankin.
* This is correct and matches THROAT §1 "Applications" items 1–2 at a3a0aa944.

### 1.6 The Hu comparison
* The example (4,12,3/2) is verified: the sum is 1, `xy,xz,yz = 48,6,18`, `xyz = 72`, and z is not integral. So for S=∅
  it satisfies M and L but is not an integral row. The falsifier for "literal instance of Hu Thm 2.2" holds.
* I did **not** check any statement about Hu's text: Thm 1.1, (1.3), Thm 2.2, Prop. 3.2, the AI statement on p. 4, or
  "v1 in the catalog". No Hu source was available offline to me.

## 2. Challenges and debate
1. **The hypothesis ladder is genuinely weaker but not cheaper.**
   * BP's (V) is the `D=0` specialisation of THROAT's (V), since `N⁽¹⁾(0,·)=0` and `α=η`. So THROAT's hypothesis
     implies BP's, and the PRIORITY route rests on a strictly weaker conjecture.
   * But it adds a dependency on BP's whole unrefereed, AI-written proof. That proof uses volume constructibility
     via HMX13, Lemma 2.5 and the fibre-power argument of §§4–5.
   * THROAT instead carries its own adaptation of Hu. Neither route dominates. The note says "keep both conditional",
     which is right, but it never states the nesting explicitly. It should (F3).
2. **§0 "needs only their empty-boundary height input"** is true of the *hypothesis* but could be read as "needs only
   (V)". The Label clause "including their unrefereed deduction" repairs this. However, (V) itself is never named in the
   Label as an assumption, together with its status (Vojta's main conjecture, empty boundary; claimed by OAI26 Thm A,
   unrefereed). F1.
3. **Uniformity is the crux, and it holds.** It needs the constant to be independent of V's coefficient heights. That
   is explicit in BP (line 121; Cor. 1.4 `≪_{s,D,ε}`; Northcott for P<C is uniform because it counts integer points in a
   box). If BP's uniformity claim fails, the q-dilation step fails as well. The note flags this ("matter"), which is
   adequate.
4. **A stress test of "A∩Y_sm".** Could a positive-threshold curve meet A only at singular points of Y and so escape the
   test? That is irrelevant here: §1.2 excludes polynomial curves through any image point, smooth or not, so the stronger
   statement holds.
5. **Points of A at singular points of V.** There are none: A consists of positive points, while the affine
   singularities are at the origin, and BP's test only concerns `A∩Y_sm`.
6. **The "external comparisons" title and the screen.** Only BP and Hu are compared. The Scope's "bounded public-source
   screen on 2026-12-31" records no queries or sources, so it is not replayable. F4.

## 3. Required fixes (by location)
* **F1 (§0 Label).** Name the hypothesis explicitly, for example: "CONDITIONAL on BP's (V) over ℚ (Vojta's main
  conjecture for rational points, empty boundary, η=1 claimed sufficient; claimed special case of OAI26 Thm A,
  unrefereed) **and** on the correctness of BP Cor. 1.4/Prop. 3.2 (unrefereed, AI-written, not audited here)."
* **F2 (§1 "Deduction").** Put "Assume (V) over ℚ" in the claim sentence itself ("The number … is ≪ H^ε"). Do the same for
  the §1.3 conclusion, so that neither displayed bound reads as unconditional when quoted.
* **F3 (§0 STATUS delta / §1.3 last paragraph).** State the nesting: THROAT's (V) implies BP's (V) (D=0). PRIORITY
  trades the weaker hypothesis for an external unrefereed proof. Any promoted THROAT row should read "CONDITIONAL on
  rational truncated Vojta (THROAT) or on BP (V) + BP Cor. 1.4 (PRIORITY)".
* **F4 (§0 Scope).** Either list the screened sources and queries of the "bounded public-source screen" or drop the
  phrase. As it stands it is unreplayable.
* **F5 (§1.2 L, minor).** Say "symmetrically if x is constant" (the equation is x↔y symmetric). Add one clause noting that
  i=j is excluded by k>0, so the descent never stalls.
* **F6 (§1.3 Hu paragraph, minor).** Give page or line pins for the Hu Thm 2.2 and Prop. 3.2 characterisations. I could not
  verify them.

## 4. Triage
DATA (comparison) plus an alternate conditional route to THROAT §1. This is acceptable as proposed: no separate STATUS
row, but credit it in the THROAT row with F3's wording. The mathematics of §§1–1.3 checks out completely relative to BP
Cor. 1.4. The label should be **CONDITIONAL** (on (V) and on BP), after F1–F2.

## 5. Coverage pin
* **Checked:** everything listed in §1.1–1.5, with sympy replay of every identity, the singular loci (affine and at
  infinity), the node determinant, the D4 chart, the flip coefficients, the centre values and the Hu example.
* **Not checked:**
  * BP's proofs (Prop. 3.2, Lemmas 2.4–2.5, §§4–6).
  * OAI26 and the Lean statement match.
  * Hu's text and the catalog state.
  * THROAT beyond §§0–2 head.
  * The other z136 notes in the diff.
  * The independent second-review status of THROAT.
