# REVIEW_HOLZER — independent hostile audit of `notes/z110/HOLZER.md`

Reviewer: Claude (Anthropic), cross-lab to the author (Astra). Role: hostile proof audit only; no original mathematics.
Reviewed pins (both on `campaign/z110-holzer`, ancestry from `8167c131b` verified, `git diff --check` clean):
* R1 `46796687222ae0fb2a22b7617baceadf140a883f` — whole note (+101 lines, no scripts, no data). §§1–5 below.
* R2 `5a54c535f925eae14dbca0563b3d649017c68f97` — **final clarification pin**, full diff from R1 read (one file,
  12 lines changed, no bound changed). §6 below. The scoped diff from base is still exactly `notes/z110/HOLZER.md`.

Audit: 15 Dec 2026, R1 20:38–20:48 UTC, R2 20:49–20:50 UTC. ES is open; nothing here concerns ES itself.

**Verdict: ACCEPT the mathematics of §§1–4 at the final pin `5a54c535f` (no MUST-fix at either pin). R1's SHOULD items
1, 2, 5 are resolved; item 1(b) contained a reviewer error, corrected in §6. Open for the orchestrator only: triage wording
and the priority check (§6). Priority/novelty is NOT verified and must not be implied at export.**

## 1. Coverage

| Part | What was done | Kind |
|---|---|---|
| §1 box principle | Every step re-derived by hand (density of F in K, open Loewner conditions, LLL bounds, cofactor bound, RCF sentence) | independent, analytic |
| §2 sharp ternary lemma | Every step re-derived; inline classification of ordinary unimodular (2,1) lattices checked case by case; critical inequality chain re-proved; two exact-rational numeric falsification runs | independent, analytic + own code |
| §3 Legendre/Holzer + orientations, necessity | Lattice index, integrality of form **and pairing** mod a, b, c (incl. even and non-squarefree moduli), (L) from (H), necessity argument all re-derived; brute force over all oriented root triples | independent, analytic + own code |
| §4 Cassels shortening + `IR` termination | Identity, norm bound, `z=0` branch, primitivity/determinant, `H≥2`, `n=2`, shape of the `IR` instance (base, step, indices past `D`) re-derived; exact random checks | independent, analytic + own code |
| Inputs z83 §10, z79 §4, z84 §§4–4.1 | Read for **applicability only** (statement matches use). Proofs not re-audited here; they carry earlier internal reviews (STATUS §1E/§2.4). | applicability |
| Comparison | `D/legendre.txt` (sha256 `bb19719d7167f374…`, pdftotext of the archived Bovenzi–D'Aquino PDF): Thm 2.1, Remark 2.2, the induction formula (47), concluding remarks. In-repo `data/z64/equiv/sources/precedent_nt.md` §3. | source check |
| Not covered | Any literature beyond those two local files; priority; the z84 Gram-LLL proof itself; Lean. No failed/suspended work was read. | — |

Numeric replays (reviewer's own scripts, exact integer/`Fraction` arithmetic, `ulimit -v 2000000`, in
`D/RHOLZER-scratch/`, not committed; none shares code with the author, who shipped none):

* `t_holzer.py 26`: all pairwise coprime `1≤a,b,c≤26` (squarefreeness **not** imposed) and **every** root triple
  `(r_a,r_b,r_c)`: 6680 oriented instances, 4318 of them non-squarefree; in each a nonzero solution in the box (L) with all
  three stated congruences exists. 0 failures.
* `t_horo.py`: 4000 random rational unit timelike `w` (`w₃≤60`): `min |⟨u,w⟩|` over nonzero integral null `u` is always
  `≤1`; worst value exactly 1 (149 equalities), consistent with `S[u]≤2` and with its sharpness.
* `t_min.py`: 1500 random `w` (`w₃≤8`): the note's actual procedure (minimiser `t`, integral orthonormal frame of `t^⊥`)
  always gives `|x|+|y|≤z` and `0<z−max(|x|,|y|)≤1`; max 1.
* `t_cassels.py`: 3000 random exact instances (`n=2..5`, rational `e,t`) of `z=Q(y)x−2B(x,y)y=Q(e)x−2B(x,e)e`, `Q(z)=0`,
  `‖z‖_∞≤3MH‖e‖²`; brute-force sanity of (C) on ~2000 small isotropic binary/ternary forms. 0 violations. (The brute
  force only sees zeros inside its box; it is a sanity check, not evidence for (C) beyond that.)

## 2. Step-by-step verification (what I tried to break)

**§1.** (i) *Density of F in K* is false for general ordered fields, so I checked the stated reason: `U ⊇ IOpen`, hence
(Shepherdson) R is an integer part of K, R is cofinal in K, and `⌊Nx⌋/N` with `N>1/ε` works for arbitrary positive
`ε∈K`, including infinitesimal ones. Correct. (ii) `G/2<H<2G` is an open condition by principal minors over an RCF;
`det H≤2^d` by Loewner monotonicity (RCF transfer). (iii) LLL at `δ=3/4` (z84 §4.1, supplied positive integral Gram,
scale invariant) gives `h_{i+1}²≥h_i²/2`; with `h₁²=H[v]>G[v]/2>1/2` and `∏h_i²≤2^d` all `h_i²` lie between positive
constants depending on d only; `|μ|≤1/2` then bounds the whole H-Gram, and `G<2H` bounds the columns of `B=MU₀`.
(iv) Ordinary Minkowski for the closed cube at critical volume is correct; `w=B⁻¹(Bw)` gives `‖w‖_∞≤d!C^{d−1}`.
(v) The transferred statement is one RCF sentence with a standard-finite disjunction, for each ordinary `d,C`. Correct.
The constant is sharp at `M=I`. For F-matrices the conclusion is `∀E₁` after clearing the d-th power (v is bounded by
adjugates), so it is a theorem of U by completeness.

**§2.** *Reduction:* `|xᵀAy|²≤S[x]S[y]` holds in the diagonalizing coordinates; `S[v]<1 ⇒ |A[v]|<1 ⇒ A[v]=0` by
discreteness; otherwise `h₁²≥1`, `h_{i+1}²≥h_i²/2`, `∏h_i²=1` bound the S-Gram, so the entries of A are bounded elements
of R, hence ordinary. The remark that reducing A alone (as in z109 MODEL §2) would not suffice is right: the later
finite comparison needs bounded `w`. *Ordinary change:* I checked all three branches of the first Minkowski vector
(square −1, +1, 0), the plane `[[0,1],[1,j]]`, the negative unit vector (`j−2`, plus 1 if `j=0`) and the positive binary
step (`2π>4`); the volume `4π·2^{3/2}/3≈11.85>8` is right. (This is also the classical fact that an indefinite odd
unimodular lattice is diagonal; rank 3 cannot be even.) *Critical bound:* `S−A=2(Aw)(Aw)ᵀ` with `A[w]=−1` is correct;
`w_i²=(S_ii−A_ii)/2` is bounded. Reverse Cauchy–Schwarz gives the stated lower bound, so only `t₃≤2w₃²` compete: a
standard-finite set, minimum exists in K. `(2,2,3)` in the new frame has `⟨·,t⟩=−3<0`, so it is a legitimate competitor
(same nappe) — the one place where orientation could have gone wrong; it does not. Then `x+y≤z`, `z²=1+x²+y²` give
`2xy≤1`, `y²≤1/2`, `y²≤2y≤2x`, and `z−x≤1 ⇔ y²≤2x`. `u=f₁+t` is an ordinary-integer combination of an R-basis, null,
with `S[u]=2(z−x)²≤2`. Sharp at `S=I`. The lemma genuinely needs S to be F-valued (for LLL); §3 supplies that.

**§3.** Units: b mod a, a mod b, a mod c (Bézout in U). Lattice index `abc` and the triangular `T` are correct (only
"columns in the lattice, `|det T|=abc`" is used). Multiplying by the unit: `b·B(v,v')≡(r_a²−bc)ZZ'≡0 (a)`,
`a·B≡(r_b²−ac)ZZ'≡0 (b)`, `a·B≡(r_c²+ab)YY'≡0 (c)`; no division by 2, no squarefreeness, so A is integral with
`det A=−1`, and `P=T⁻¹` is the simultaneous diagonalization. On the cone `S[u]=2Z²/(ab)≤2`, then `aX²,bY²≤cZ²≤abc`.
(L) is exactly Holzer's box in non-strict form, and `aX²+bY²+cZ²≤2abc` is attained (`a=b=1,c=2`). The orientation
congruences are those of the lattice, for each of the `2³` sign choices. `Z≠0` automatically. *Necessity:* the argument
`g=(a,Y) ⇒ g|Z² ⇒ g|Z ⇒ g²|aX² ⇒ g²|a ⇒ g=1` is correct with Bézout (each coprimality cancellation checked), and the
root `cZY⁻¹` is right; the two permuted cases (`(b,X)`, `(c,X)`) work the same way. The closing remark on the prime-only
convention is right: IE₁ proves `LE₁` (via `IU₁` by the reversal `x↦a−x`), so least nonunit divisors exist there.

**§4.** `Q(y)=Q(e)+2tB(x,e)`, `B(x,y)=B(x,e)` (using `Q(x)=0`), hence the two expressions for z agree; z is integral by
the first, small by the second: `‖z‖_∞≤M‖e‖²H+2MH‖e‖²`. Strictness `3MH^{1−2/(n−1)}<H` is exactly the negation of (C).
`M≥1` gives `H²>3`, so `H≥2` and `x'≠0`. Covolume `1/H` via `(g,H)=1` is correct; for `n=2` §1 is used with `d=1`
(trivial). `z=0` branch: x, e independent because `e_n=0≠x_n`; then `Q(y)=0`, `y≠0` (`y_n=tH` or `y=e`), and
`‖y‖_∞≤H/2+H^{−1/(n−1)}<H`. Shortening is a first-order sentence true in every model of U, hence a theorem of U. The `IR`
instance is bounded existential with open matrix (state bounded by D, signs by cases); base is the input; the step uses
the shortening **theorem** plus discreteness; for indices `j≥D` the second alternative is void and the step is trivial;
`j=D` forces (C). This is the rule on theorems exactly as in z83 §10; no hypothetical premise is discharged. (C) is
Cassels' constant `(3F)^{(n−1)/2}` for classically integral forms.

**Theory.** Everything external (K, real closure, standard-finite disjunctions, ordinary Minkowski) is used to show
truth in each model of U; U-provability then follows from Gödel completeness. `U⊆IE₁⁻⊆IE₁⊆IΔ₀` is the easy inclusion of
z83 §10 and suffices for the scope line; Kaye-style conservation is not needed for any claim in the note.

## 3. Statement checks

* §0 scope ("no varying dimension, no existence of modular roots, no ES") matches the proofs. Roots are hypotheses.
* F1–F4 table: accurate; nothing in the note asserts an ES solution, a numerator-specific line or a restricted count.
* Bovenzi–D'Aquino paraphrase is accurate: Thm 2.1 in `IΔ₀+Ω₁`; bound `b(3a/2)^{log₄a}(3b/2)^{log₄b}` is why Ω₁ is used;
  concluding remarks ask for "Cassels' result in `IΔ₀+Ω₁` or even in `IΔ₀`" without PHP. Their squarefreeness is
  prime-based and their residues existential (`ρ`), compatible with §3 via the last sentence of §3.
* "Does not prove unrestricted pigeonhole": correct; only fixed-dimension geometry after LLL is used.

## 4. Issues (all SHOULD; none blocks the mathematics)

1. **State the theorem-rule sentences explicitly.** (a) §3 sufficiency as one `∀E₁` sentence: coprimality given by
   supplied Bézout rows (or "no common nonunit divisor" — say that these agree in U by z79 §4), roots and congruence
   quotients as universally quantified data, outputs bounded by (L). (b) §3 necessity: say which sentence is meant and that it reaches IE₁⁻/IE₁/IΔ₀ by inclusion.
   > **Reviewer erratum (R2):** R1 of this report said here that necessity is "first-order but not `∀E₁`". That
   > classification was wrong; see §6. A bounded-universal hypothesis becomes a bounded-existential escape.
   (c) §4 (C) and §1 for F-matrices are `∀E₁`.
2. **Name the ordinary-integer precedent in the note.** Cochrane–Mitchell, JNT 70 (1998) 62–66 (already recorded in
   `precedent_nt.md` §3) prove over ℤ that the textbook congruence lattice itself contains a solution with
   `ax²+by²+cz²≤2abc`. The sentence "the diagonal bound retains the specified residue orientations in the lattice" should
   cite it, so that only the base theory can be read as possibly new. Likewise attribute §4's reflection step
   (Cassels 1955; Davenport's form). The reviewer did not open either paper; this rests on the in-repo source file.
3. **Priority and export wording.** Read together with Bovenzi–D'Aquino's closing question, the note amounts to an
   improvement of a published result (`IΔ₀+Ω₁` → `IΔ₀` and below, with a linear bound). No literature search was done by
   author or reviewer (e.g. later D'Aquino–Macintyre work on quadratic forms is unchecked). Per AGENTS §3 any STATUS
   wording implying that needs a priority check and a second independent review. Keep "no priority claim" at export.
4. **Triage.** HEADLINE does not match AGENTS §3 (not a theorem about ES or a listed relaxation), and the note's own
   STATUS delta is only an addition to the list of U-theorems in §2 item 4. Recommend the orchestrator treat it as that
   list addition; it gives no new information on `U ⊢ ES` (the note's "Limit" paragraph says so correctly).
5. **Small clarifications.** §1: say C depends on d only and that `det H≤2^d` is Loewner monotonicity. §2: say the
   competitor set is `t₃≤2w₃²` and that bounded elements of R are ordinary. §3: note `Z≠0` and that T need only be a
   sublattice basis of determinant `abc`. §4: note `H≥2` and `x'≠0` follow from `M≥1`; that A is the symmetric
   (classically integral) matrix, so a form with odd cross terms is handled by `2Q`; that the label is relative also to
   the **z84 Gram-LLL** theorem on which all four sections rest (it is in "Inputs", but it is the one load-bearing
   internal dependency and was not re-audited here).

## 5. Verdict

**ACCEPT (mathematics), §§0–4, at R1 `46796687222ae0fb2a22b7617baceadf140a883f` and at the final pin
R2 `5a54c535f925eae14dbca0563b3d649017c68f97` (§6).** PROVED rel. z79 §4, z83 §10, z84
§§4–4.1, Shepherdson, RCF transfer and ordinary Minkowski is a fair label after this one cross-lab review. Scope: weak
arithmetic adjacent to ES; no ES consequence; novelty unverified. Any pin after R2 needs its own coverage line.

## 6. Recheck R2: final clarification pin `5a54c535f925eae14dbca0563b3d649017c68f97`

Diff from R1 read in full (`git diff 467966872 5a54c535f`): one file, 12 lines replaced, text only. No statement, constant
or bound in (H), (L), (C) or §1 changed; the R1 numeric replays therefore still apply unchanged and were not rerun.

| Change | Check | Result |
|---|---|---|
| §0 Inputs: §3 sufficiency as one `∀E₁` search (roots, congruence quotients, coprimality rows supplied universally; bounded oriented solution returned) | Output quotients, e.g. `(bY−r_aZ)/a`, are polynomially bounded from (L) and the supplied data | correct; resolves R1 item 1(a) |
| §0 Inputs: necessity as "nonunit square divisor of a coefficient **or** reduced roots", given a nontrivial zero and coprimality rows | See below | correct; **and it corrects this report** |
| §0 Inputs: "completeness … and inclusion of U in the stronger theories, not conservation applied to an unbounded squarefreeness search" | Matches the proof; conservation is not needed anywhere | correct |
| §0: Cochrane–Mitchell, JNT 70 (1998) 62–66 named for the in-lattice bound over ℤ; §4 "classical Cassels reflection" | Agrees with `precedent_nt.md` §3 (paper itself not opened by the reviewer) | resolves R1 item 2 |
| §1: "determinant monotonicity on positive forms"; "C depending only on d" | as in R1 §2 | correct |
| §2 Lemma: "equivalently `A=Pᵀdiag(1,1,−1)P`, `S=PᵀP`" | Rescale the diagonalizing coordinates by square roots in K; converse immediate | correct |
| §2: `y²≤xy≤1/2` | from `0≤y≤x`, `2xy≤1` | correct |
| §3: Z cannot vanish at a nonzero null vector | `a,b>0` | correct |
| §4: double forms with odd cross coefficients; `H≥2` since `M≥1`; `x'≠0`; level `j≥0` | `x'=0` with x primitive forces `H=1`, excluded by `H≥2` | correct; resolves R1 item 5 |
| §0 Label: "pending independent audit" dropped; Review line now names `REVIEW_HOLZER.md` and `REVIEW_HOLZER2.md` | This report covers the label for R1/R2. `REVIEW_HOLZER2.md` is another reviewer's file; under my instructions I did not read it and cannot confirm its coverage or verdict | orchestrator to confirm the second pointer |
| §0 Triage: HEADLINE → BARRIER-BROAD | See below | orchestrator's call |

**Necessity with a bounded escape (the point I was asked to check).** With "squarefree" meaning that no square of a
nonunit divides, the hypothesis on a is `∀h≤a ∀q≤a ¬(h≥2 ∧ h²q=a)`: bounded universal with open matrix. Moving it across
the implication gives, for universally supplied `a,b,c>0`, pairwise Bézout rows and a nonzero `(X,Y,Z)` with
`aX²+bY²=cZ²`:

```
   ∃h,q (h≥2, h²q ∈ {a,b,c})   ∨   ∃ r_a,r_b,r_c reduced, with quotients:  r_a²≡bc (a), r_b²≡ac (b), r_c²≡−ab (c).
```

Every witness is polynomially bounded (`h,q` by the coefficient; reduced roots by the moduli; quotients by `a+bc` etc.).
This is a `∀E₁` sentence and it is **logically equivalent** to the displayed implication "squarefree ⇒ roots", not merely
a variant of it. It holds in every model of U by the §3 argument (if no escape exists the coefficients are squarefree and
the argument produces `cZY⁻¹` etc., reduced by division). So the note's statement is right, and R1 item 1(b) of this
report — "first-order but not `∀E₁`" — was a reviewer error: I classified the antecedent's quantifier without
contraposing it. Consequences: (i) necessity in the nonunit-square convention is `∀E₁`, so conservation would also apply,
though the note correctly does not need it; (ii) nothing in the note has to carry a "not `∀E₁`" label. The non-`∀E₁`
situation is only the **prime-only** convention of Bovenzi–D'Aquino (`σ(x)=∀y≤x(Pr(y)→¬y²|x)` with `Pr` itself bounded
universal, so the escape "a prime square divides" is not bounded existential); the note's last sentence of §3 treats
that case separately and correctly, via least divisors in IE₁.

**Remaining remarks (none mathematical, none blocking).**

1. *Triage.* BARRIER-BROAD in AGENTS §3 means "rules out a class of proofs not already excluded" and carries a FRONTIER
   §3 entry plus a §4 checklist line. The note proves properties every U-model must have ("necessary tools in every
   U-countermodel") but exhibits no construction or proof class that fails them, and its own STATUS delta is still only
   a list addition in §2 item 4. The label is closer than HEADLINE but still reads stronger than the content; a list
   addition (or at most a clause in the existing §4.18 logic screen) fits. Orchestrator's decision.
2. *Priority.* R1 item 3 stands for export: the note keeps "no claim about priority or the intervening literature", and
   no literature search was done. Any master-file wording that implies an improvement on Bovenzi–D'Aquino needs that
   check first.
3. *Nit.* "`∀E₁` refers to signed coding as in `IE1_DECIDER` §10": §10 is stated in the ordinary language and does not
   itself spell out signed coding (signed arithmetic is used in that note's §1 onward). Coding signs by a finite case
   split is routine; the pointer is merely loose.

**R2 verdict: ACCEPT (mathematics) at `5a54c535f925eae14dbca0563b3d649017c68f97`.** The label "PROVED rel. z79, z83,
z84 and the ordinary inputs" is supported by this review for §§1–4; the z84 Gram-LLL input was again not re-audited.
