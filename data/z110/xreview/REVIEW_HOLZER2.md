# REVIEW_HOLZER2 — independent hostile proof audit of `notes/z110/HOLZER.md`

Reviewer: RHOLZER2 (Claude; cross-lab to the Astra author). Written 2026-12-15 ~20:46 UTC. Second, independent audit: I read no
other reviewer's notes or reports on HOLZER and no author scratch.

**Reviewed pin:** `46796687222ae0fb2a22b7617baceadf140a883f` (campaign/z110-holzer), descendant of base `8167c131b` (checked);
diff from base = `notes/z110/HOLZER.md` only (+101 lines, no scripts or data); `git diff --check` clean.

**Scope audited:** §§0–4 in full, as mathematics. Inputs read: `notes/z83/IE1_DECIDER.md` §10 (U, IR), `notes/z84/IE1_ALGO.md`
§§4–4.1 (Gram LLL in U), `notes/z79/IE1_BASE.md` §4 (Bézout, division). Comparison checked only against the archived local
text `legendre.txt` (pdftotext of the Bovenzi–D'Aquino PDF, sha256 `bb19719d7167f374…`) and `data/z64/equiv/sources/precedent_nt.md` §3.
No external or network action.

## Verdict

**ACCEPT (proof correct at this pin; no MUST).** I found no gap in §§1–4. Label "PROVED rel. z79, z83, z84 and the ordinary
inputs" is accurate, with the dependency caveat D1 and the wording items S1–S6 below. ES is untouched; no ES claim is made
or implied. This is one cross-lab review; it does not by itself discharge any novelty or priority question (S1).

## What I re-derived by hand (independent of the author's text)

**§1 box principle.** Shepherdson ⇒ R is an integer part of K, so R is cofinal and F is dense in K; `G/2<H<2G` is an open
condition (tolerance relative to the least eigenvalue of G in K). Scaled H is a positive integral Gram, within the scope of
z84 §4.1. Lovász at 3/4 with `|μ|≤1/2` gives `h²_{i+1}≥h²_i/2`; with `h₁²=H[v]>G[v]/2>1/2` and `∏h_i²=det H≤2^d` all `h_i²`
lie between ordinary positive constants, so `U₀ᵀHU₀`, hence `BᵀB=U₀ᵀGU₀≤2U₀ᵀHU₀`, has ordinary-bounded entries and so does B.
Cofactor bound `‖w‖_∞≤d·(d−1)!·C^{d−1}` correct. The sentence "∀B (|b_ij|≤C ∧ det B=±1 → ⋁_w ‖Bw‖_∞≤1)" is in the ordered-field
language with a standard finite disjunction, true in ℝ by Minkowski for the closed cube, and transfers to K. `v=U₀w≠0`. OK.
No pigeonhole in R is used; the only induction is inside the z84 LLL loop.

**§2 lemma.** With `A=PᵀJP`, `S=PᵀP`, `J=diag(1,1,−1)`: `SA⁻¹S=A`, `det S=1`, `|xᵀAy|²≤S[x]S[y]`. Branch `S[v]<1` ⇒ `|A[v]|<1` ⇒
`A[v]=0`. Else `h₁²≥1`, `h₂²≥1/2`, `h₃²≥1/4`, product 1 ⇒ bounded S-Gram ⇒ `|A_ij|≤√(S_iiS_jj)` bounded elements of R ⇒ ordinary
integers. Classification of ordinary odd indefinite unimodular rank 3 as `⟨1,1,−1⟩`: each step checked (volume `4π·2^{3/2}/3≈11.85>8`;
`(e−f)²=j−2`; `(e−f+g)²=−1` for `j=0`; complement determinants `+1`; binary positive unimodular by `2π>4`). Majorant identity
`S[x]=⟨x,x⟩+2⟨x,w⟩²` with `w=f₃/√λ₃`: checked. Competitor bound `−⟨t,w⟩≥t₃w₃−√(t₃²−1)√(w₃²−1)` (Cauchy–Schwarz) ⇒ only
`t₃≤w₃(w₃+√(w₃²−1))`, an ordinary finite set, can beat `e₃`; so a minimiser over **all** ordinary future unit timelike t exists.
Time-cone bookkeeping under the new basis is right (same-cone is an equivalence; sign flips and the swap of the positive
plane fix t). `(2,2,3)` ⇒ `x+y≤z` ⇒ `2xy≤1` ⇒ `y²≤xy≤1/2`, `y≤x` ⇒ `y²≤2x` ⇔ `z≤1+x`; `z>x`. `S[(1,0,1)]=2(z−x)²≤2`. OK.
The constant 2 is sharp (`w=e₃`).

**§3.** Linear congruences ⇒ both `Q` and its pairing vanish mod a, b, c (multiply by the unit b resp. a; verified each slot
separately), hence mod abc by Bézout. Columns of the triangular T lie in the lattice and `|det T|=abc`; that suffices (the
"R-basis" claim is true but not needed). `det A=−1`, signature (2,1), `S=PᵀP` with `P=diag(√a,√b,√c)T/√(abc)` over K, S over F.
On the cone `S[u]=2Z²/(ab)≤2` ⇒ `Z²≤ab`, then `aX²,bY²≤cZ²≤abc`. Orientations are those of the supplied roots, with no
squarefreeness and no primitivity. Necessity (nonunit-squarefree convention): `g=(a,Y)` ⇒ `g|Z²` ⇒ `g|Z` ⇒ `g²|aX²`, `(g,X)=1`
⇒ `g=1`; the three inverses and the three roots `cZ/Y`, `cZ/X`, `aX/Y` check, and the signs match Legendre's `−bc,−ca,−ab`
for `(a,b,−c)`.

**§4.** `Q(αx+βy)` with `α=Q(y)`, `β=−2B(x,y)`, `Q(x)=0` vanishes; `z=Q(e)x−2B(x,e)e` since `y=e+tx`; `‖z‖≤Mε²H+2MHε²`;
`3MH^{1−2/(n−1)}<H ⇔ H²>(3M)^{n−1}`; `det Λ=1/H` via `(g,H)=1`; independence of x,e from `e_n=0≠x_n`; fallback `Q(y)=0`, `y≠0`,
`‖y‖≤H/2+ε<H` (`H≥2` follows from oversize and `M≥1`). The loop state is `E₁` with bound D, base and step are theorems of U
(shortening holds in every model, hence is provable), and `j=D` forces (C). M counts off-diagonal entries twice, matching
Cassels' `F=Σ|f_ij|`. OK.

## Independent numerical falsification attempts (reviewer scripts, not committed; bounded, exact integers)

Different code and method from anything in the note (the note has no code). Scratch: `D/RHOLZER2-scratch/t{1,2,3}.py`.

* §3 (L) with orientations over ℤ: all pairwise coprime `1≤a,b,c≤25`, **no squarefree restriction**, every root triple
  `(r_a,r_b,r_c)`: 6322 cases, brute-force search of the box: **0 failures**.
* §2 critical bound: 20000 random real unit timelike w, `|w₁|,|w₂|≤3`: min over primitive integral null n of `|⟨n,w⟩|` has
  maximum 0.9945 ≤ 1 (floating point, evidence only; consistent with sharpness).
* §4 shortening, exact: 297 oversized primitive zeros of nondegenerate forms (unimodular images of `2(x₁x₃−x₂²)`, n=3, and
  `2(x₁x₂−x₃x₄)`, n=4) plus 66 of reducible forms: brute-force shortest vector meets the box bound in all cases, `Q(z)=0`,
  `‖z‖<H` always (max ratio 0.0625); the `z=0` fallback occurred 67 times and gave a smaller zero each time. 0 violations.

These test the ordinary-integer shadow only; they cannot test the weak-arithmetic content.

## Dependency

**D1 (not re-audited here, load-bearing).** Everything weak-arithmetic rests on z84 §4.1: U proves existence of a
3/4-LLL-reduced unimodular change for a supplied positive definite integral Gram matrix of fixed rank, with **nonstandard**
entries. I checked only that its formulation supports the present use (state `E₁` with Cauchy–Schwarz/adjugate coefficient
bounds, potential `∏D_i` a positive integer below a polynomial in the input, one IR over division) and that HOLZER uses it
only inside that scope (integral after clearing denominators, fixed d≤max(3,n−1)). It is already a "rel." input of exported
rows (z101, z109). If that input falls, all of §§1–4 fall with it; z79 Bézout/division likewise.

## Issues (none blocking)

* **S1 (comparison, export wording).** `legendre.txt` confirms the note's description of Bovenzi–D'Aquino: Thm 2.1 is stated
  for models of IΔ₀+Ω₁, the concluding remarks attribute Ω₁ to the size of their bound and propose a PHP-free proof to get
  "Cassels' result in IΔ₀+Ω₁ or even in IΔ₀". Since U ⊆ IΔ₀ and their prime-based squarefreeness agrees with the nonunit one in
  IΔ₀, §3 **implies their Thm 2.1 over IΔ₀ with a Holzer bound**, i.e. it answers that suggested development. The note does
  not say so explicitly and claims no priority, which is right; but any master-file line must carry "no intervening-literature
  check done; no priority claim", and nothing external should be said before such a check and a second look at D1.
* **S2 (precedent).** In ordinary arithmetic the statement "the textbook congruence lattice itself contains a Holzer-small
  solution" is Cochrane–Mitchell, JNT 70 (1998), as recorded in `precedent_nt.md` §3. §0 cites that file generically; name
  this precedent next to "retains the specified residue orientations in the lattice", since that sentence reads as a new feature.
  (Their hypothesis is normal form; §3 here needs no squarefreeness for sufficiency, confirmed numerically above.)
* **S3 (lemma hypothesis).** State §2 intrinsically: `S∈Sym₃(F)`, `S=PᵀP`, `A=PᵀJP` for some `P∈GL₃(K)` (equivalently `S>0`,
  `SA⁻¹S=A`). "Replacing the negative diagonal entry by its absolute value" is correct but `det S=1` and Cauchy–Schwarz are
  then asserted without this one-line reason.
* **S4 (what is a U-theorem).** §1 is external for K-matrices. Say explicitly that for F-matrices the conclusion
  `|(Mv)_i|^d≤|det M|` is ring-expressible, so fixed-d Minkowski linear forms is a theorem of U; and that (L), the necessity
  statement, the §4 shortening and (C) are each single `∀E₁`-type sentences obtained by completeness. Only §4 applies IR anew.
* **S5 (terse steps, all verified).** "`y²≤2x` (use `0≤y≤x` and `y²≤1/2`)" needs `y²≤xy`; §4 should note `H≥2` from oversize and
  that the degenerate `x'=0` case forces `H=1`; in the IR state set `D:=‖x⁰‖_∞` or exit when `‖x⁰‖_∞>D`, and restrict to `0≤j`.
* **S6 (convention).** "Legendre's criterion in U" is with nonunit squarefreeness; the note says this. Keep that qualifier in
  any STATUS line; under the prime-element convention necessity is not claimed in U.
* **N1.** §0 Review pointer names `REVIEW_HOLZER.md`; this report is `REVIEW_HOLZER2.md`.
* **N2.** The note's F1–F4 table and "Limit" paragraph are accurate: nothing here supplies roots, nonsquare units or
  restricted ES zeros.

## Coverage statement

Full proof audit of the single pin above, by hand, plus the independent integer tests listed. Not covered: line-by-line
re-audit of z84 §4.1 / z79 §4 / z83 §10 (D1); any literature search beyond the two local files; any later pin.
