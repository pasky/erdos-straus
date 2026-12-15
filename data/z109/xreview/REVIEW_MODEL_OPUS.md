# z109 independent hostile review (Opus) — `notes/z109/MODEL.md` at `26b31ec59`

Reviewer: Claude Opus, cross-lab to the GPT author. Internal review only; not an external referee report.
Range: `main(=022a2180d)..26b31ec597359a8df794dc0eab0fbc2472784d01`. This is one commit that adds only `notes/z109/MODEL.md`
(117 lines, no scripts or data). I read it with `git show` and did no checkout.
**Not covered:** the later author commit `4b5acd88e` ("R2 §6 solves full K in U by rank-four indefinite gluing",
announced in `MODEL.live`). That is a separate follow-up and needs its own review. Nothing below certifies it.

Sources I read for the dependencies: z84 `IE1_ALGO.md` §§4, 4.1, 9; z83 `IE1_DECIDER.md` §10; z79 `IE1_BASE.md` §4 (Bézout
and division in U via one parameter-free IR block); z108 `COMPLEX.md` §§0–3, 6; z76 `IE1_BREAK.md` §4; STATUS §§1E, 2.4;
FRONTIER §4.18 and the z83–z84 sub-items; `data/z84/xreview/REVIEW_IE1_ALGO_OPUS2.md` §1 and the §4.1 bullet.

## Verdict: **ACCEPT WITH FIXES.** No mathematical gap found. Two SHOULD fixes and nits. No CLAIMED ES result: this is the right scope.

| claim (at 26b31ec) | verdict |
|---|---|
| §2 Lemma, positive case: fixed-rank unimodular positive Gram over a U-model is R-congruent to an ordinary matrix | **CORRECT** rel. z84 §4.1 Gram-LLL in U, which I re-derived (below) |
| §2 Lemma, indefinite case: rational |D|-metric, isotropic split, recursion | **CORRECT**; Bézout in U from z79 §4 |
| §2 transfer of van der Blij, applied only to the ordinary matrix | **CORRECT** |
| §3 rank three: (G) ⇒ −t is a nonsquare mod n | **CORRECT**; all pairings, determinant, characteristic vector and mod-8 arithmetic re-derived |
| §4 `−1` square mod g ⇒ `g≡1 (4)`; rank five under either local binary norm | **CORRECT**; the `n=3` control is correct |
| §1 syntax: a universal open exclusion with supplied witnesses | **CORRECT** (true in every U-model, hence U-provable by completeness) |
| §5 ES ⇒ (G) in U (COMPLEX §2.1 decoder) ⇒ nonsquare −t at primes `1 (4)`; `−1` at `3 (4)` | **CORRECT** |
| §5 "U ⊢ ES ⇒ U ⊢ nonresidues", via conservation of ES itself (not of the no-root search) | **CORRECT**, with the quantifier care right |
| §5 "COMPLEX §3 all-squares construction … is not such a model" | **UNSUPPORTED as written** (S1) |
| §0 Triage TARGET with "STATUS delta: none" | **inconsistent with AGENTS §3** (S2) |

## 1. Applicability of the U LLL theorem to abstract Gram matrices (the requested focus)

* **Which theorem.** I checked against z84 §4.1, the Gram version: a supplied integral symmetric `S` with positive leading
  minors and an independent basis. The Opus2 review verified the Euclidean U-loop (§4) and the §4.1 *trap* descent. Its text
  does not separately verify the two-sentence Gram U-loop, so I re-derived it.
  * Take the identity basis and `S' = cS`. The `D_i` are the leading minors of `S'`, so they are positive elements of R.
  * Swap and size reduction work exactly as in Opus2 §1.
  * The state bound is `|u_j|² ≤ (S'^{-1})_{jj}·S'[u] ≤ adj(S')_{jj}·kM`. It holds by Cauchy–Schwarz in the `S'` metric
    and `det S' ≥ 1`.
  * Base and step are IOpen theorems, so one IR application gives the result. **Applicability holds** for arbitrary
    nonstandard `S'` at each fixed rank.
* **Positivity.**
  * Definite case: the Gram of §3 (`4t>0`, `det B=nd>0`, `[nd]`) and the binary `[[g,z],[z,(1+z²)/g]]` in §4 pass the open
    positivity guard directly.
  * Indefinite case: `S = Pᵀ|D|P` is the pullback of the absolute-valued diagonal form, taken over `Frac R`. It is positive definite in the ordered
    field, and Sylvester inertia holds there. Clearing denominators uses one `c∈R⁺`. Lovász and size conditions are
    scale-invariant. `∏b_i = det S = |det A| = 1`.
* **Bases.**
  * The output columns of a unimodular `U` form an R-basis. In §3, `(v,f)` exists because `(n,4t)=1` and Bézout holds in U.
  * L ⊆ M via `v = ndG − 2ze₃`, or in §4 `e₃ = mH + be₄ − ae₅`. Then `ndM ⊆ L`, resp. `ndm·M ⊆ L`, with an odd multiplier.
    So `c` has R-integral coordinates in the new basis and stays characteristic.
* **Rank.**
  * Ranks 2, 3 and 5 are fixed.
  * Indefinite recursion runs 5 → 3 → 1, a finite external case analysis.
  * In the definite case `b_1 = S[v_1] = A[v_1] ≥ 1` automatically, so the isotropic branch never fires there, as §2 says.
* **The b₁ ≥ 1 branch.** `b_i ≥ 2^{1−i}` and `∏b_i = 1` bound every `b_i` and every `S[v_i]` by ordinary constants. Then
  `|v_iᵀAv_j|² ≤ S[v_i]S[v_j]` and discreteness make every entry ordinary. Correct.
* **The b₁ < 1 branch.** `|vᵀAv| ≤ b_1 < 1` gives `vᵀAv = 0`.
  * The row of `v` generates the unit ideal by cofactor expansion of `det = ±1`. Pairwise Bézout `2×2` changes
    (`det = (xa+yb)/h = 1`) give `(0,1,0,…)`.
  * `w − cv` makes `w² ∈ {0,1}` by division by 2. `x − (x·w)v` clears pairings with both `v` and `w`.
  * The plane `[[0,1],[1,ε]]` has `det −1`, and the complement is unimodular. All steps check.
* **Indefinite variant.** This is needed only for rank five (`ε,δ = ±1`). The signature `2+ε+2δ` is computed blockwise and
  agrees with the ordinary block by inertia over `Frac R ⊇ ℚ`.
* **van der Blij.** It is applied only to the ordinary matrix after reducing `w` modulo 8 coordinatewise. That reduction
  preserves the characteristic property (mod 2) and `wᵀAw` (mod 8). Correct, and no nonstandard use. Suggest citing
  precisely: Serre, *A Course in Arithmetic*, V §2; or Milnor–Husemoller II.5.
* **Universal and proof quantifiers.** The rank-3 and rank-5 statements are single sentences, universal open after
  supplying the gcd/Bézout row, roots, norm coordinates and quotients as universally quantified data. Each holds in every
  U-model, so U proves it.
  * Including `n=1` is legitimate. It yields the classical U-theorem "−t is never a square mod 4tu−1".
  * §5 correctly notes that "∀p ∃ nonsquare" is not `∀E₁`, so IE₁→U conservation is applied to ES, not to that sentence.

## 2. §§3–4 algebra (re-derived by hand; replay EVIDENCE)

* **§3:**
  * `Bv=(0,nd)`, `B[v]=4t·nd` and `G² = 4(t+z²)/(nd)`.
  * `G·f = f₂`, `G·e₃ = 2z` and the change determinant is `±1/(nd)`, so the new Gram has `det 1`.
  * `c=(u,0,1)` is characteristic: its residues equal the diagonal residues.
  * `c² = 4tu²+nd ≡ 8tu−n² ≡ 7 (8)` against signature 3.
* **§4:**
  * `H² = (εl+δ(a²+b²))/m`, and G's numerator vanishes mod `m` (by `−4δtl·δ = −4tl`) and mod `l²`.
  * The mutual pairing is integral modulo both `l` and `m`. The determinant `±1/(ndm)` gives `det = ε`.
  * `c² − sig ≡ 4 (8)` in both ε cases. This uses `n≡1 (4)`, `d≡3 (4)` and `4tu²−nd ≡ n² ≡ 1`.
  * The normalization by `g` keeps `n≡1 (4)` because `g` is a sum of two squares via §2.

**Replay** (`data/z109/xreview/rev_model_replay.py` → `.out`). Exact `Fraction`/SymPy arithmetic; about 4 s and under 200 MB.
* **A.** Brute force in ℤ over odd `n,d<300` without removing `g`, modulus 1 included. The rank-3 hypotheses occur in 17,586
  cases and the rank-5 hypotheses in 6,561 cases. There are **0 violations**. The `n=3,d=t=u=1` control behaves as
  stated.
* **B.** The gluings on sign-relaxed instances, where `d<0` lets the "impossible" root exist in ℤ: 575 rank-3 and 772
  rank-5 instances.
  * Every new Gram is integral with `det ±1`. Every `c` has integral coordinates and is characteristic.
  * `c² ≡ signature (8)` holds in all of them. That is van der Blij consistency, so the formulas are right and the sign
    really is what breaks the positive case.
  * No positive-`d` rank-3 instance and no positive `n≡1 (4)` rank-5 instance exists. Positive `n≡3 (4)` rank-5 instances
    do occur, which confirms that the class restriction is essential.
* **C.** For all 1,262 ES triples at primes `p≡1 (4)`, `p<700`, the §5 recipe yields (G) with `t|x`, `(d,t)=1` and
  `r²≡−t (d)`, and `−t` is a nonsquare mod `p`. The identity `(4ga−n)(4gb−n)=n²+4ck²` is asserted per triple.

The replay is EVIDENCE only. The nonstandard content is §2, which I checked by proof, not computation.

## 3. Scope versus z108 COMPLEX

The note correctly distinguishes three statements:
* COMPLEX §2.1's `K`, about `t`, which was an *assumed* universal sentence there;
* MODEL's `K⁻`, about `−t`, now a **U-theorem**;
* `K` under a supplied local binary norm (rank five), not full `K`.

`K⁻` also follows from the B₀ Jacobi laws, so COMPLEX's models are not contradicted. No claim of a nonresidue in U, of ES in
U, or of the converse is made. The "COMPLEX §9 PID is not a U-model construction" wording is fine.

## 4. Fixes

**S1 (SHOULD; §5, the sentence "The COMPLEX §3 all-squares construction over its weaker base is not such a model").**
Nothing cited shows that model fails U, so as worded this is an unproved assertion.
* COMPLEX checks no U-theorem for §3.
* IE1_BREAK §4 excludes external PIDs only for `IE₁` and `IE₁⁻`, not for U.

Repair (a), weakening: "…is not known to be a U-model; COMPLEX verifies no U-theorem there."

Repair (b), a sketch I checked (the author must confirm the edge coverage). U proves the Pell endpoint `H` of COMPLEX §6
by one parameter-free IR application on `V(k)`: some valid `(x,y)` with `x ≤ max(k,1)` and `3x+4y > k`. The step applies
`S` exactly when `3x+4y = k+1`. COMPLEX §6's unit argument (lines, rows, root steps, rank-four spheres) shows `H` fails at
infinite `h`, but it is stated only for the §5 models. If it is extended explicitly to the §3 tower, which uses the same
edge types, it shows that model is not a U-model.

**S2 (SHOULD; §0 Triage).** `TARGET` with `STATUS delta: none` contradicts AGENTS §3, which routes TARGET to STATUS §2.
Proposed delta, appended to STATUS §2 item 4 (Logic):
> "(z109 `notes/z109/MODEL.md`, PROVED rel. z84 Gram-LLL in U and van der Blij; cross-review owed) In `U` every fixed-rank
> unimodular Gram is congruent to an ordinary one; hence a genus certificate `n+d=4tu`, `(d,t)=1`, `r²≡−t (d)` forces `−t`
> nonsquare mod n. Thus ES at a prime `p≡1 (4)` yields a nonresidue in U, and a U-model with an all-squares prime
> `p≡1 (4)` would refute `U ⊢ ES` (equivalently `IE₁ ⊢ ES`). Unconditional nonresidue existence in U is open."

Alternatively keep TARGET and put a FRONTIER §4.18 screen line instead. The §2 structural lemma is also a broad screen for
U-countermodels: no nonstandard fixed-rank unimodular lattices. A FRONTIER §4.18 checklist line is merited.

**Nits.**
* N1: the van der Blij reference (above).
* N2: §5's "explicit nonzero nonsquare" should add "unit (`(n,t)=1`)".
* N3: lattice and genus proofs of reciprocity-type identities via van der Blij or Milgram are classical in spirit. "No
  priority claim" is right, and a one-line acknowledgement would help.
* N4: §2 states the Gram-LLL input as "z84 Gram-LLL existence theorem". Cite §4.1 explicitly and note that the identity
  basis meets the independence guard.

## 5. Coverage statement

* **Mathematical check:** all of `MODEL.md` at `26b31ec59`, every section, every displayed formula re-derived.
* **Dependencies:**
  * z84 §4.1 Gram U-loop: re-derived (not merely inherited).
  * z79 §4 Bézout in U and z108 COMPLEX §2.1 decoder: re-derived.
  * Inherited: the z83 §10 U/IE₁ conservation and van der Blij (classical).
* **Not covered:** `4b5acd88e` (R2 §6 full K) and any later commit.
