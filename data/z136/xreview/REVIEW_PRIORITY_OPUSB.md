# Hostile review — z136 PRIORITY (`notes/z136/PRIORITY.md` at 20447af27)

Reviewer: Claude Opus (cross-lab, independent of the Astra author). Date 2026-12-31.
Object: `git show 20447af27:notes/z136/PRIORITY.md` (72 lines, the only file in commit 20447af27). Sources: the BP text
`.pi/side-agents/campaign-z136/bp/bar.txt` (+ `hu.txt`), THROAT at `a3a0aa944:notes/z136/THROAT.md`.

**Verdict: ACCEPT-WITH-FIXES.** The §1 deduction is correct *given* Barreto–Price (BP) Corollary 1.4. I found no
mathematical gap in the parts the note proves itself: the maps, the dilation/denominator bookkeeping, the Rankin count,
the surface threshold, the curve descent, the all-numerator transfer and the Hu comparison. The fixes are about labels
and framing (F1–F5) plus one cosmetic item (F6). Nothing here is a CLAIMED proof of ES, and the scope claimed is not
over-broad.

## 1. What was checked, and how

### 1.1 Precise input (BP)
* (V), pp. 1–2: empty boundary, `h_K ≤ η h_L + O(1)` off a proper closed set. BP state that "only the case η=1"
  enters Theorems 1.1–1.3 (bar.txt l.~70), so it also enters Cor. 1.4. ✔ The note's paraphrase is accurate.
* Cor. 1.4 (l.134–138): `A ⊂ V(ℚ)∩ℤ^s`, V of degree ≤D, b bounds `a⁺_log(Y)` for every geometrically integral Y⊂V over ℚ
  with `A∩Y_sm≠∅`; count `≪_{s,D,ε} P^{b+ε}`. The note quotes it correctly. The constant depends only on (s,D,ε). BP
  claim explicitly that the bounds "do not involve the heights of the equations of V" (l.~122). ✔ This uniformity is
  **essential** to the note, because the dilated cubics `V_q` have coefficients up to `H^{3A}`.
* Cor. 1.4 ⇐ Thm 1.3 is trivially correct: sum over the `U_i ⊂ (Y_i)_sm` that meet A. Thm 3.1/Prop 3.2 are on p. 8. ✔
  The page references in the note are correct. Lemma 2.2 (threshold independent of resolution) and Lemma 2.3 (curve
  formula; positive in the affine case iff polynomial curve) are quoted correctly.
* **Not checked:** the proof of BP Prop. 3.2/Thm 1.3 (§§4–5, the congruence-hyperplane and fibre-power argument), BP's
  claim that (V) is a special case of OAI26 Thm A, and any Lean statement match. The note also disclaims these.

### 1.2 Deduction (§1, "Deduction")
* Identities, checked by hand and with sympy. `xy+yz+zx=xyz`, so `a+b+c=xyz` and `(a+b+c)²=abc`; inverse
  `x=(a+b+c)/a`. ✔ For L, `P₀F=(x+y)²` with `F=xy−x−y`, which expands as `x²y²−(xy+x+y)(xy−x−y)=(x+y)²`. ✔ Both maps
  are injective. ✔
* Denominators. The lcm q of the reduced denominators divides `x₂y₂z₂ ≤ H^{3A}`, and `|q·yz| ≤ x₂y₁z₁ ≤ H^{3A}`. For L
  the common denominator of P₀ is `x₂y₂z₂`, so `|qP₀| ≤ 4H^{3A}`. ✔ q is S-supported because it is the lcm of
  denominators of S-integers. ✔
* Rankin. `#{S-supported q ≤ X} ≤ X^σ ∏(1−ℓ^{−σ})^{−1}`. Write log ∏ ≍ Σ_{ℓ∈S} ℓ^{−σ}; since the ℓ are distinct
  integers ≥2, this sum is at most Σ_{n≤#S+1} n^{−σ} ≪ (#S)^{1−σ}, and #S ≤ B₀ log H/log 2. So the count is `H^{o(1)}`,
  uniformly in S. ✔
* Dilation. `[a:b:c:w]↦[qa:qb:qc:w]` is a ℚ-automorphism of ℙ³ that fixes the hyperplane at infinity. It therefore
  preserves thresholds and gives a bijection on subvarieties and smooth loci. ✔ The total count is
  `H^{3Aσ+o(1)}·(4H^{3A})^{ε'}`, which gives `≪_{A,B₀,ε} H^ε` uniformly in S. ✔
* BP Thm 1.2 (anisotropic leading form) is correctly *not* used: the form abc has nontrivial zeros mod every p.

### 1.3 Surface threshold (§1.1)
* Singular loci of the projective closures, computed with a sympy Gröbner basis in every chart (scratch mktemp,
  <45 s):
  * M: only the affine origin.
  * L: the affine origin and `[x:y:P₀:w]=[0:0:1:0]`.
  
  This matches the note exactly. Both surfaces are geometrically integral by the note's argument. ✔
* Types (my identification; the note does not name them):
  * M at the origin. After completing the square (identity checked: `(2c+2(a+b)−ab)²−ab(ab−4a−4b)=4·eq`) we get
    `u²+4ab(a+b)+…`, a **D4** point. The a-chart has nodes at v=0,−1. The u-chart misses the exceptional set
    (it reduces to `1=0` there). ✔
  * L at the origin. `x⁴+tv` (identity checked: `x⁴+tv=(1−x)²·eq`; the Jacobian of (x,t,v) is triangular) is an
    **A3** point. The x-chart has a node; the t- and v-charts are smooth. ✔
  * L at `[0:0:1:0]`. The quadratic part `w(x+y)−xy` has Gram determinant −1/4≠0, so this is an **A1** point on the
    boundary. ✔
  
  All three are du Val, so the minimal resolutions are crepant. The note's argument via the multiplicity-2 blowup
  formula is also correct.
* Boundary.
  * M. Vertex charts: `∂_w=1`, the surface is the graph `w=bc/(1+b+c)²`, and the two lines through the vertex are
    transverse. Open edges: `∂_a=−bc≠0`. So the boundary is an SNC triangle in the smooth locus. ✔
  * L, x/y vertices. The linear term is w, giving a graph and transverse lines. Open edges: `−P₀y`, `−P₀x` and `−xy`
    are all ≠0. ✔
  * L, node at infinity. The coefficient of E in `π*(w=0)` is the m-adic order of w, which is 1 because w is a nonzero
    linear form and the equation lies in m². The line `w=0` meets the conic transversally at the two points where
    `xy=0`. The strict transforms of `x=0` and `y=0` hit E at these distinct points. So B is a reduced 4-cycle, it is
    SNC, and `B=π*H_∞`. ✔
* Hence `K_R+B = −π*H+π*H ∼ 0` on both surfaces, and the surface threshold is 0. ✔

### 1.4 Curve thresholds (§1.2)
I redid the descent line by line.
* The polynomial map A¹→Y is finite, so the rational positive point of `A∩Y_sm` is hit by some complex t₀. Flips are
  polynomial automorphisms that preserve positivity, by the root products `(a+b)²` and `y(y+P₀)`. So no flipped
  coordinate is ever identically 0, and the descent is well-founded.
* M:
  * k>j. Then 2k=i+j+k. The mate has degree ≤ 2j−k = j−i < k. ✔
  * k=j>0. Then i=0. The constant a>4 because `a=(a+b+c)²/bc>(b+c)²/bc≥4`. The conic has discriminant a(a−4)≠0 and
    centre value `a³/(a−4)` (sympy ✔). A product of two linear forms equal to a nonzero constant forces both forms to
    be constant. ✔
* L:
  * y constant. At a root of `(y−1)x−y`, `x+y=y²/(y−1)≠0`, a contradiction. ✔
  * P₀ constant. The central value is `P₀²/(P₀−4)` (sympy ✔).
  * General case. `deg F=i+j` gives `k≤j−i`, and the x-mate has degree ≤ `i+max(i,k)−j < j`. ✔
  * The case split is exhaustive, given WLOG `deg y≤deg x`.
* Points have threshold 0, and the surface has threshold 0. So b=0 in Cor. 1.4. ✔ The note's statement "including
  curves in moving exceptional sets" is correct: the test covers **all** curves through a positive point.

### 1.5 All numerators (§1.3)
* `m≤3n^{A+1}`. The normalized heights are ≤ `3n^{2A+1}`, so A has to be enlarged; the note says "a larger fixed A". ✔
* S-integrality transfers because m/n is an S-unit times an integer. ✔
* The coprime-to-n part m′ satisfies `m′² | num(n²xy)` (M) or `m′ | num(nx)` (L). The divisor bound gives
  `n^{o(1)}` choices for m′, and Rankin gives `n^{o(1)}` for the S-part. ✔ This is identical to THROAT §1
  "Applications".

### 1.6 Hu comparison
* The example (4,12,3/2) sums to 1. Its pair products are 48, 6, 18 and its triple product is 72, all integral, while
  z∉ℤ (sympy ✔). So the M/L sets are not literal instances of Hu Thm 2.2, which requires `v_p(t_i)≥0` for every slot
  (hu.txt l.262–270). ✔
* Hu Prop 3.2 is stated with D the slot-pole divisor (l.388–391). ✔
* "Remains at v1 in the catalog": not checked (no network).

### 1.7 Falsifier screen (numerical, cheap)
This tests the essential uniformity in the dilation parameter q. I counted integer points `0<A≤B≤C≤3000` of
`q(A+B+C)²=ABC` for q ∈ {1,2,3,4,5,6,12,30,60,210}, by numpy in one process, <45 s. Counts: 26, 35, 56, 50, 71, 69,
85, 94, 81, 16. These are polylog-sized, and there is no sign of a q with a power-sized cluster. This is weak evidence
only, since it covers small q and small boxes, but it found nothing.

## 2. Critique and required fixes

**F1 (§0 Label — required).** "CONDITIONAL on BP Corollary 1.4 (including their unrefereed deduction…)" mixes a
hypothesis with an unaudited theorem. State it as two separate inputs:
1. (V)_BP, i.e. Vojta for rational points with empty boundary, η=1;
2. the correctness of BP's unrefereed proof of Prop. 3.2/Thm 1.3. This proof is AI-generated ("entirely due to GPT-6.3
   Astra"), not audited here, and includes the uniformity in the coefficients of V that the dilation step needs.

Do not write "PROVED rel. BP" unless BP's proof is audited.

**F2 (§0/§1 — required).** Add an epistemic-independence caveat. Calling this a "second route" invites the reading
"independent corroboration of THROAT". It is not:
* BP was generated by GPT-6.3 Astra, Hu by GPT-6.3, and THROAT and PRIORITY by the Astra lane.
* The BP route replaces THROAT §§3–4 by an external fibre-power/congruence argument of the same lineage. It moves the
  risk; it does not halve it.

**F3 (§0 Triage / STATUS delta — required).** "DATA (comparison); §1 alternate conditional input to THROAT" is not an
AGENTS class. Suggested: **RECORD-support, merged into the THROAT row** (no separate STATUS row). I agree with the
STATUS delta "none separately". Strengthen its framing:
* (V)_BP is the D=0 special case of THROAT's truncated (V), hence a **weaker** hypothesis.
* BP was public on 2026-12-15, and §1 shows the THROAT §1 count is a short corollary of BP Cor. 1.4.

So any promoted row should lead with "conditional corollary of BP Cor. 1.4 (+ geometric checks)". It should mention
THROAT's Hu adaptation only as a second conditional route under truncated (V), and should make no method/priority claim
for THROAT §§3–4.

**F4 (§0 Scope — required, small).** "a bounded public-source screen on 2026-12-31 UTC" is not documented: no queries,
catalog endpoints or hit list are given. Either record the screen or delete the phrase. In its absence, only BP and Hu
were compared.

**F5 (links — required at merge).** `notes/z136/THROAT.md` does **not** exist in the tree of 20447af27 (a3a0aa944 is
not an ancestor). The relative link `[THROAT](THROAT.md)` and the "THROAT §§0–1" references dangle until THROAT lands.
Either merge THROAT first or pin the reference as `a3a0aa944:notes/z136/THROAT.md`.

**F6 (optional, cosmetic).**
* §1.1: name the singularities (D4 on M at the origin, A3 on L at the origin, A1 on L at `[0:0:1:0]`) and cite du Val
  ⇒ crepant. This makes the check a one-liner for future readers.
* §1.3: state the normalized height bound `3n^{2A+1}` explicitly.

Points challenged and found sound:
* Does the subset restriction `A∩Y_sm≠∅` really discard the polynomial curves on the special loci, for example the
  parabola `a=4`, which has ~P^{1/2} integral points? Yes: they contain no positive points, and Cor. 1.4 restricts by
  A.
* Does Thm 1.3's ε-dependent covering conflict with the infinitely many flipped special curves of growing degree? No:
  only those of degree ≤ ~1/ε matter, and the covering may depend on ε.
* Is dilation per q legitimate given BP's integral (not S-integral) setting? Yes, but only because of the uniformity
  in V.

## 3. Coverage

* **Checked:** every step of §1 by hand; singular loci, key identities, central values and the Hu example in sympy; one
  numerical uniformity screen.
* **Not checked:**
  * BP §§4–5 (the core proof) and the reduction of BP's (V) to OAI26 Thm A;
  * the Lean statements;
  * the Hexagon catalog status;
  * the parts of THROAT outside §§1–2, including §§3–5 and the doubled-word/cap-one decoders, which are only cited
    here.

Triage recommendation: RECORD-support (merge into the THROAT conditional row after F1–F5); not HEADLINE; ES remains
open.
