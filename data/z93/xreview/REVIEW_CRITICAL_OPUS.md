# REVIEW_CRITICAL_OPUS: independent hostile audit of `notes/z93/CRITICAL.md` at `36d838f62`

**Exact text audited:** `git show 36d838f62:notes/z93/CRITICAL.md`, 81 lines. This is the only revision of the note.

**Reviewer:** Claude Opus. The author is GPT (Astra), so this is a cross-lab review. I used no other review as input.

**Sources read directly** with `pdftotext -layout`:

| source | pages | what |
|---|---|---|
| `sources/z53_lit/shkredov-2603.14116.pdf` (Shk, v2) | 16 | Assumption 22, Definition 24, Prop. 23 |
| | 24–32 | Lemma 32 and its proof (97)–(111), Lemma 33, Cor. 34 (116)–(118), Prop. 35 and its proof (119)–(129), §5.1 (130)–(136) |
| | 33–35 | the application of Prop. 35, and §5.4 with `A=Z_M(t)∩Z_{M*}(tH)` |
| `sources/z53_lit/zhang-2605.02518.pdf` (Zh) | 11–12 | the outline, including (4.1) |

The (24) definition of `Z_M(t)` was located by grep.

**Repository dependencies:**
* `notes/z93/GLUE.md` §§1–2, as an input statement only;
* `ZAREMBA_TRANSFER.md` §2, the HJ length/parity convention;
* a grep of the master files for Shkredov, Zhang and Zaremba.

## Verdict

* **The mathematics is correct as scoped.** Each item was checked by hand and, where marked, replayed:
  * the signed-minor relation (§1);
  * the free-digit and mate lemma (§2);
  * the excursion lemma, relative to GLUE (1);
  * the universal-alternative construction (§3);
  * the Type II split identity, its converse, and the impossibility in the refined box (§4).
* I found no FATAL or MAJOR error.
* **Literature statements:** every concrete statement about Shk and Zh matches the printed pages. This includes the
  parameters, the symbol identifications and the parity swap in Shk (134)–(135).
* The note correctly draws **no** conclusion that either theorem is false.
* **Triage:** METHOD-CX, STATUS delta none: agreed.
* **No immediate correction** is needed to any repository result or master claim (§6).
* Two wording items are recommended (W1, W2) to keep the scope from being misread.

## 1. What the signed-minor obstruction affects, precisely

**Symbols and sizes.**

| Shk | this note |
|---|---|
| q | p (prime) |
| N | `q^{2ε}` (§5.1) |
| t | `√(q/N)` |
| H | `N^{9/20}` |
| S = tH | `√q N^{−1/20}` |
| \|I\| in (120) | `≍ N/(M̃H²) ≍ N^{1/10} = L` |

* δ and M̃ are fixed (p.35: `M̃=10δ^{−60}≤2^{70}`).
* `ε<1/18` is (151).
* Prop. 35's x-range is `[√(Nq)/H, N^{1/1000}T]` with `T=√q N^{2/7}`, where `√(Nq)/H=√q N^{1/20}≥S`.
* y and z are M̃-critical in `[tH,√q]`.
* `X₂=q/(M̃y)=√q` uses the *redefined* M̃ with `M̃y=√q` (p.29; Shk overloads the symbol).
* `X₁=2I*x` and `X₃=2I*z` as in (121)–(122), and `C_j=2√(12X₁X₂X₃/t)/X_j` as on p.29.

All of these match the note.

**The relation.**
* The minors of the rows `(r,s,u)` and `(x,y,z)` satisfy `αx+βy+γz≡0` identically.
* `|α| ≤ yz(|s/y−b/p|+|b−c|/p+|c/p−u/z|) ≤ yz(1/y²+J/p+1/z²) ≪ Jyz/p`, using `y,z≥S` and `p/S²=L≍J`.
* Coefficient exponents: `.1+b₀+c₀`, `.1+a₀+c₀`, `.1+a₀+b₀`. C exponents: `.25+(c₀−a₀)/2`, `.35+(a₀+c₀)/2`,
  `.25+(a₀−c₀)/2`.
* The worst ratios are `−.15+b₀+(a₀+c₀)/2 ≤ −.15+(2/7+.001)/2 = −.0066`, and `−.25+(a₀+c₀)/2 ≤ −.107`.
* So every triple in the stated ranges is C-dependent, over ℤ and hence also mod q in the sense of Definition 24. ✔
* **Replay:** 300 random instances with `p≈10¹⁶`, J up to 50, and random convergents of a, b, c. The identity held
  exactly and the bound held in every case (0 violations).

**What this does, and does not, touch in Shk.**
* Prop. 35's proof applies Cor. 34 (second part, with `a=b`) to the Lemma 32 output `(x,y,z)`, with C given by (116) at
  that x. The minors show that **no** triple in these ranges is independent for that C, or for any larger C. So the
  final step "apply Cor. 34 with (116)" can never have its hypothesis satisfied as written.
* The proof routes this through Lemma 32 with a **fixed** vector C, and Lemma 32 itself chooses x. I checked both readings
  of Lemma 32 against its printed proof:
  * **Reading B.** (102) is needed in both branches, since (110) contradicts (102) and the proof uses x in both windows.
    * Take C at the early x. Then (102) holds; Shk verifies it only for the early branch, at (129). But the minors make
      every early triple dependent, with ratios `≤N^{−.125}`. So the output must be a late x, independent only with
      respect to the early C.
    * At the late x, Cor. 34 needs larger `C₂,C₃`, which ∝√x. With those, the minors again give dependence.
    * With C at the late x instead, (102) fails: `C₃q/(x_{s*}∆) ≍ N^{.25−1/7} ≈ N^{.107} ≫ L`, before even counting the
      `25δ^{−60}` and `N^{1/100}` factors. The note's computation is right.
  * **Reading A.** The late branch holds without (102), as the statement's wording suggests. Then the printed proof of
    Lemma 32 does not establish that branch, because its only contradiction is with (102).
* So the obstruction pins down a **concrete step of the printed argument that does not go through as written**: the
  C-vector quantifier between Lemma 32 and Cor. 34 inside Prop. 35.
* It does **not** refute:
  * Lemma 32, read literally; it may hold vacuously, since its hypotheses include Prop. 35's assumption;
  * Prop. 35, or Theorems 6–8;
  * a repaired argument, for example other X_j, other k, or a different repulsion.

  The note says exactly this ("not the truth of a differently quantified Lemma 32, Prop.35's disjunction, or the
  preprints' theorems"). ✔
* The `y₀→y` switch on p.29 is real. Lemma 32 supplies independence for `(x,y₀,z)`, but Cor. 34 is applied with the
  maximal `y≤√q`. The note's remark is accurate.
* **Zh.** (4.1) has `x′∈[tN^{11/20},tN^{3/4}] = [√q N^{1/20},√q N^{1/4}]`, which lies inside the note's range, and the
  coefficient sizes there are unspecified ("small"). The statement "to use the Shk repulsion sizes there would face the
  same calculation" is accurate and conditional. ✔

## 2. §2: the free digit, the mate lemma and the excursion lemma

**Parity.** For a convergent `r/v=p_k/q_k` of `a/p=[0;c₁,…]`, `av−pr>0` iff k is even, and then the next digit `c_{k+1}`
has odd index. HJ length `r(p/a)` counts only even-index digits of `a/p` (`ZAREMBA_TRANSFER` §2). So "odd = free" is
correct.

**Mate lemma.**
* `bw≡±v` holds with the same sign.
* `vw<p/2` gives Legendre's criterion on both sides.
* `gcd(v,w)=1` follows from `gcd(r,v)=1` together with `v<p`.
* The next digits are `p/(vw)+O(1)`.
* **Replay:** 3988 cases with `p≈10⁹–10¹⁰`, testing congruence, the convergent property, `|digit−p/(vw)|≤2` and parity.
  Every failure was the trivial `w=1` case (`q₀=1`), which is an artefact of my convergent list.

**Shk (134)–(135).** Under Shk's convention (1) (`c_s≥2`), plain reversal is `+a^{−1}` for **odd** s and `−a^{−1}` for
even s. That is the opposite of the printed parity labels.
* Example: `2/5=[0;2,2]`, s=2, and `2^{−1}=3`, while (134) would give 2.
* **Replay:** 400 random cases. Reversal equals `a^{−1}` in all 200 odd-s cases and in none of the even-s cases. The (135)
  form `[0;1,c_s−1,…]` equals `a^{−1}` in all 200 even-s cases.
* So this is a harmless label typo in Shk. Its uses (136)–(137) are via Lemma 10 and absolute values, which the note
  also observes.
* GLUE pairs `−1/a` with `−B`, so it counts `a^{−1}∈B` ✔.

**Excursion lemma.**
* The pieces have relative length ≍1/D inside each bounded S-stop cylinder, so their rescaled length is
  `≍ p/(S²D) = N^ρ`.
* The total is `≥ pN^{−d}/D`.
* (1) holds with `s=ερ`: the components have length `N^ρ=p^{2ερ}` and `L=p^{.2ε}`, both `≥p^{ερ}`.
* (1) beats its error exactly when `ε(.1−ρ+2d)<c(ερ)`, as stated. The fallback `ρ>.05` with `c(.05ε)` is fine.
* Remaining cost:
  * `w≍SN^ρ`;
  * the telescoping product of digits whose incoming remainder is `≥S` is `≤w/S`;
  * below S, the inverse S-stop gives `x|ax|_p≥p/(M+2)` by best approximation, so those digits are `≤M+2`.
  * Total: `O(log p+N^ρ)`. ✔

The note rightly says this is not competitive. `N^ρ` is a power of p.

## 3. §3: testing the universal alternative

* Scales: `t≪V=√pN^{−1/4}≪DV≪S` with `D=N^τ` and `τ<.01`.
* The b-pieces have length `N^{.5−τ}` and total `pN^{−d−τ}`.
* The a-side mate has its preceding denominator `≍√pN^{.25−τ}` and its next one `≍√pN^{.25}`. Both lie strictly
  inside Prop. 35's window `[√pN^{1/20},√pN^{1/2}]`.
* The (1) argument at `s=.01ε` matches GLUE §2's, with the condition `ε(2d+τ)<c(.01ε)`. ✔
* The reading of Prop. 35 is accurate. Its second alternative concerns some `a∈I∩Z_M^{−1}(t)`, and its proof assumes the
  digit bound for **all** such a. The §5.4 refined set `A=Z_M(t)∩Z_{M*}(tH)` restricts only the points used later.
* The note claims no error. It says only that the construction puts that alternative within reach, and that it does
  not decide the full hypothesis. This is correctly scoped and consistent with GLUE §2.

## 4. §4: the Type II split from the very minor

* `pm=Δxy−Uy−Vx` holds by substitution, and I replayed it.
* If `4mUV|Δ`, then with `A=Uy`, `B=Vx` and `X=dAB`: `4X−p=(A+B)/m`, and
  `4/p = 1/X+1/(mpX/A)+1/(mpX/B)`. ✔
* **Converse.** From `p=4dAB−(A+B)/m` with `A,B<p/2`, set `x=B`, `y=A`, `a≡1/x`, `c=a−4md`. Then:
  * `U=V=1`;
  * the recovered m matches;
  * both fractions pass Legendre's test;
  * the ES triple checks out.

  **Replay:** 1034 constructed cases, 0 failures.
* **Impossibility in the inverse-S-good box.** `xU,yV ≥ min(p/(M+2),S²) ≥ p/L`, so `xyUV≥p²/L²`. The rule then forces
  `p ≥ (4−o(1))xyUV`, which contradicts `L²=o(p)`. ✔ The scope ("this direct split", "same mUV") is precise.

## 5. §0, §5 and the screens

* **Result line.** Accurate.
* **Label** "PROVED (construction rel. GLUE §1); Assessment of applicability". The §1 minors and §4 are **elementary**
  PROVED, independent of GLUE. Only §§2–3 are relative to GLUE (1). See W2.
* **Scope.** "A fixed-power saving on the crude critical cap" is unclear. The lemma forces an unpaid digit of size
  `N^{.1−ρ}` at total cost `O(log p+N^ρ)`, which is still a power of p. That is neither a saving against any recorded
  bound nor a length result. See W1.
* **Screens.** B6 and B3 are fine, and F1–F4 are consistent. The F2 "8mUV" remark is a correct necessary-form statement,
  not a claim.
* **Review/Triage/STATUS.** Agreed.

## 6. Repository and master impact

* `FRONTIER.md` l.601 and l.608–609 already list the Shkredov/Zhang Zaremba results as *claimed*, unrefereed, with "only
  the statements were checked here, not the proofs". STATUS has no Zaremba entry.
* No repository result uses Prop. 35, Lemma 32 or Theorems 6–8 as an input. I grepped `*.md` for uses relative to or via
  Shkredov/Zhang. The only proof-use is the elementary Shk Lemma 10 in `DISCOVERIES.md` (ZQ_M reduction), which is
  unaffected. GLUE §1 replaced Cor. 16 by its own proof.
* **Hence no immediate correction is required.** At the next export, an optional FRONTIER §6 or literature line could
  read: "printed Shk Prop.35 route: Lemma 32 fixed-C vs Cor.34 x-dependent C is inconsistent at these scales (signed
  minors, z93 CRITICAL §1; Assessment, no claim about the theorem)". Do not phrase it as a refutation.

## 7. Items

**Recommended (wording):**
* **W1.** Rewrite the Scope phrase "fixed-power saving on the crude critical cap" as, for example: "a construction of a
  free power-size digit (`N^{.1−ρ}`) with other cost `O(log p+N^ρ)`; not a length bound or record". Add: "§1 identifies
  a C-vector quantifier step in the printed proof of Shk Prop.35 that cannot be instantiated as written; it does not
  show any stated lemma, proposition or theorem of Shk/Zh false".
* **W2.** Split the Label: "PROVED elementary (§1 minors, §4 split and converse); PROVED rel. GLUE (1) (§§2–3);
  Assessment (applicability to Shk/Zh)".

**Optional:**
* State explicitly that Shk overloads M̃ on p.29, since `X₂=√q` depends on it.
* Record the reading-A/reading-B dichotomy of Lemma 32 from §1 of this review.
* Note that (134)–(135) is a label typo that does not affect Shk's absolute-value uses.

## 8. Not checked

* Shk pages outside 16, 24–35: §§1–3 and Lemmas 10, 13 and 19–31, beyond the statements quoted.
* Whether any repair of Prop. 35 exists.
* Zh beyond pp.11–12.
* GLUE (1) itself, which I took as input.
* External priority.

Replays were bounded scratch scripts, each under 90 s.
