# Hostile review — z131 DILATE at `2e340c38d` (Opus, cross-lab of Astra work)

Object: `git show 2e340c38d:notes/z131/DILATE.md` (the only file in `a0563abc2..2e340c38d`; no scripts or data).
Dependencies read: FLIP at `5adf09fca` (whole note, §§1,6 line by line, §§2–5 for interfaces only), COVER at
`d0f247406` §§1–2 (and its diff to main `34d59edc1`), CHARGE §1 (definitions), DENSE §0 on main.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw. §1 is correct and elementary; the small example
replays exactly. §2 is a correct adaptation of FLIP §6 and COVER §1, *relative to an unreviewed, unmerged FLIP*. The
required fixes cover the label, the dependency state and how §1's value is framed. **Triage: NULL** (agree). The
METHOD-CX label for the §1 example is acceptable, but it should merge into an existing FRONTIER §6 line (FLIP's "Limit").

## 1. What was checked and how

### 1.1 Equivalence (1) — hand check, PASS
Take `u=dh`, `d=(u,x/G)`. Then `x/G=de` and `d=(dh,de)=d·(h,e)`, so `(e,h)=1`. Multiplying `T+4Gd²h²` by the unit e
(`(x,k)|p`, `k<p`) and using `4x≡p` gives `Te+p d h²≡0`. Cancelling T (a unit) gives `e+αdh²≡0` with `α=p/T`, i.e. α=p
for Type I and α=1 for Type II. The converse reverses each step, and `(dh,de)=d` recovers the gcd. "Pays b ⇔ e|x/b" is
immediate from `Gd=x/e`.

### 1.2 Lemma — hand check of every row, PASS
* Row 1: `1+αf(zh/e)²=1+αdh²/e≡0`.
* Row 2 (I→II): `1+g(2tdh)²=1+4Gu²≡0`. This is the original congruence itself; it does **not** use `p≡4gt²de`, contrary to
  "the last two use".
* Row 3 (II→I): `1+p g h²/(4t²g²e²)=1+p h²/(4Ge²)≡1+dh²/e≡0` using `p≡4Gde`.
* `FM²|x` holds from `M³|x` (`1+2j≤3j`). The A+1 points `j·y/(rM)`, j=0..A, are distinct (j|M is a unit and y is a unit),
  so some circular gap is ≤k/(A+1). This gives `0<c₀≤k/(A+1)` with `c₀≡±j y/(rM)`.
* Then `d′=F(M/j)²|x`, `e′=1`, `u′=d′c` and `d′c²≡Fy²`, so (1) holds and `(u′,x/G′)=(d′c,d′)=d′`. The debt is exactly
  c, and `r|c`.
* The squarefree part of d′ is F. `min(f,g)≤√(fg)≤√x` gives `d′≤M²√x` for one of the two choices. This holds for every r,
  so "with r=1" is superfluous.
* The pay-b clause is `c≤rk/(A+1)<4rb/(A+1)≤b`. ✓
* Zero-cost cases: `e|d` gives `1+α(d/e)h²≡0`, and `x/(d/e)=Ge²`. `4d|e` in I gives `1+4Gd²h²≡0`, and
  `x/(4Gd²)=e/(4d)`. ✓
* Application: `M³=e^{3ψ(A)}=L^{.12+o(1)}≤L^{.15}`, which is inside FLIP §6's range `B≤L^.15`. `B|b|x` and `k<4b` give the
  pay-b clause for every lift. ✓

### 1.3 Lemma — machine replay, PASS
Scratch `mktemp -d` (`/tmp/dilrev.8vTA`), `uv run --offline --no-project`, `ulimit -v 1e6`, each script under 90 s.
* Setup: random prime p, `k≡3 (4)`, `0<k<p`, `x=(p+k)/4` with `M³|x` for A=2,3,4,5 (40 levels each, x≤1.5·10⁵).
* I enumerated **all** lifts with debt h≤40 from the original definition (`k|T+4G(dh)²`, `(dh,x/G)=d`): 220 input lifts.
* For each input I ran both rows, for r∈{1,2,3,5} coprime to k, with the circle-gap construction: 1,650 outputs.
* Every output re-verified from the original definition: credit exactly x, debt exactly c, `r|c`, `c≤rk/(A+1)`,
  squarefree part of `d′` equal to F, and `min d′≤M²√x`.
* The two zero-cost cases fired 86 times and all verified.

### 1.4 Small example — independent replay, PASS (exactly as stated)
* `p=75721≡121 (840)` is prime by trial division (√p≈275.2). `V=11`, `x=19008`, `k=311`, `M³=1728=b`.
* I enumerated debts h=1..7 by the original definition, all G|x, d|x/G and both T.
* Debts 1 and 3 have no lifts. h=2 has only `(G,d,e)=(22,32,27)`, Type I, credit 704. h=4 has only `(88,8,27)`, Type I.
* h=5 has 13 lifts. Among them is the full-credit `(G,d)=(8,2376)` Type II, i.e. `(d,e,α)=(2376,1,1)`, and also
  `(144,12)` with credit 1728, which pays b.
* So the least debt paying b and the least full-credit debt are both 5, and the unrestricted minimum is 2 with credit
  704∤… not divisible by 1728.
* The pseudocode version gives the same lists.
* The lemma applied to the minimizer gives debt 46 (same type, d′=864) and 32 (switched, d′=352). Both are ≤⌊311/5⌋=62.

### 1.5 §2 algebra, full credit and multiplicity — PASS
* Full credit, hand check: with `G=x/g`, `u=gc` we get `T+4xgc²≡T+pgc²`, so `k|1+αgc²` and `d=(gc,g)=g`. Credit x, debt c.
  Price `Gu=xc`, `u≤p^{.05+o(1)}` and `Gu²=xgc²≤p^{1.1+o(1)}` are all correct (`log g≤100w L^{1−η}=o(L)`).
* Full credit, machine check: 4,754 random instances (prime p, all squarefree g|x, both types) re-verified credit x and
  debt c from the original definition.
* **Relation to FLIP row 2** (not stated in the note, and useful):
  * The g-set: `−αg` square ⇔ `−T′g` square for T′ the *other* type. So the type-α lifts of §2 use exactly FLIP row 2's g
    for the opposite type.
  * The roots correspond by `c_D≡±p^{[T=p]}(2g)⁻¹c_F mod k`, i.e. §1 rows 2/3 with j=M applied to FLIP's row. Machine
    check: 3,796 instances. Root existence agreed in every case.
  * The multiplier is a large unit, not one of COVER's `±D^{±1}`, `D≤L^K`. So FLIP's spacing does **not** transfer
    directly, and re-running COVER is genuinely needed. The re-run is valid because `z_l` depends only on (α,g), with no
    b-dependence. That is simpler than FLIP row 1.
* Spacing proof, checked line by line against FLIP §6:
  * the probability `≤1/(g₁g₂Q)`;
  * the conditional uniform nonzero `k/l mod l` via the bijection `V↦4bV−p mod l²`;
  * the shift `[2D⁻¹z_l(k/l)⁻¹]_l/l`, re-derived by flipping c at l alone (`c′−c≡0 mod k/l`, `≡−2z mod l`);
  * COVER §1's hypothesis `r>L^C` with C=19 vs 𝓜 starting at L²⁰ (needed `C>2ρlog2+γ+2≈3.3`);
  * the necessity of local failure for a global miss (so adaptive choice of g, orientations and translation is harmless);
  * the union over `D≤L^K`, two types and lists, with `∏(1+3/l)≤L^{3+o(1)}`;
  * the transfer of weighted to unweighted exceptions via W's second moment `L^{6+o(1)}` (Cauchy–Schwarz). ✓
* Rank supplies g: the target `(g/l)=(−α/l)` at each prime of k (k odd; squareness of a unit mod odd prime powers is
  decided mod l), with ≤10⁻⁶w prescriptions. ✓
* Multiplicity: for fixed (c,α), g ranges over `p^{o(1)}` integers, `1+αgc²` has `p^{o(1)}` divisors k, and k fixes x with
  `τ(x)=p^{o(1)}` choices of b. So `X^{1−o(1)}` arrivals give `X^{1−o(1)}` distinct c. ✓
* The remark on FLIP's other row is also right, using the fixed dividend `p²c²+4Tg` (not `T+4x²c²/g`, which moves with k).

## 2. Findings

### Required fixes
* **R1 (§0 Label, dependency state).**
  * §2 is stated relative to "FLIP §§1–3,5–6". The rank theorem FLIP (1), which §2 uses for g, is proved in FLIP §§2–5,
    and §5 consumes FLIP §4's bounds (8),(9). So the dependency is **FLIP §§1–6**.
  * The label should also say that FLIP `5adf09fca` has *Review: none* and lives only on the unmerged branch
    `side-agent/z131-flip`. DILATE §2's PROVED is therefore relative to an unreviewed note.
  * At `2e340c38d` the tree's `notes/z131/` contains **only** DILATE.md. The links FLIP.md, DENSE.md, COVER.md and
    CORREL.md are all dangling in this commit. CORREL `032665d07` is only on the unmerged `side-agent/z131-correl`.
  * Merge DILATE only after FLIP and CORREL (or mark the CORREL pointer as pending), or the master tree gets broken links.
* **R2 (§0 Result / §1 Application, framing).**
  * At FLIP §6 good arrivals, FLIP row 2 already gives full-credit lifts of both types with debt `≤5bL^{−γ}`, and §2
    reproduces this. The lemma's `k/(A+1)≍b/log log p` is quantitatively dominated.
  * Say so. The lemma's distinct content is that it is elementary and GRH-free: at any level with `M³|x`, one lift
    certifies the two quadratic conditions for F∈{f,g} and tracks the squarefree part. As written, "safeguard … applies
    even to every unrestricted minimizer" reads like a new capability at FLIP arrivals.
* **R3 (§1 Lemma statement, precision).**
  * Replace "preserve the original root orientation up to a common sign … this does not just solve the sign equations
    anew" with the exact statement: `(M/j)c≡ε·zh/e mod k` for one ε∈{±1} at all prime powers.
  * Drop "with r=1" (d′ does not depend on r).
  * Correct "the last two use `p≡4gt²de`": only row 3 does.
* **R4 (Label/Review).** "Small example … not independently replayed" is now replayed (§1.4 here). Update the Review line.

### Recommended (non-blocking)
* §2: add the FLIP-row-2 correspondence from §1.5, both the g-set swap and the multiplier, with the reason the spacing must
  be re-run. It explains "complementary gcd" concretely.
* §2: the assertion is vacuous once `DkL^{−γ}≥b`, i.e. for `D≳L^γ b/k≥L^γ/4`. State the fit condition as COVER §3 now does
  on main.
* §0 Scope: "with the bank below" is undefined jargon. In the Result, "This can cost debt even in the best choice of a
  companion" should become "the full-credit minimum can exceed the unrestricted minimum (5 vs 2 in §1's example)".
* Triage: the example is at small p, not at a verified DENSE/FLIP arrival (the note says so). Record it by merging into
  FLIP's "Limit" root cause (small-level minimizers need not be the constructed lifts) rather than as a new §6 line.

## 3. Sharpest claims, stress points

* **"Every lift … has a full-credit companion of each type":** true, but "companion" overstates the link. The output
  debt c is unrelated to h; the input lift serves only to certify the residue condition. This is not an error.
* **Iteration (§3):** I agree it does not iterate. Type II's `k|1+gc²` still has g|x tied to k, and the `X^{1−δ}`
  discard does not beat CORREL's log-power exceptional fraction. Labelled Assessment, which is correct.
* **Falsifier screens:** F1–F4 are adequate. The lemma presupposes a lift, and rank/DENSE supply fails at unit squares.
  No numerical predictions at 131, 241, 4545, 409, 2521 or 3361.

## 4. Coverage — what was NOT checked
* FLIP §§2–5 (weighted rank theorem and multiplicities) and FLIP §6's "enough letters of k" deletion: interfaces only,
  not re-proved.
* DENSE (the arrival supply). FLIP pins `76f61b8d4`; main's DENSE has since been revised and its §0 still gives
  `X/(BL^.10)` for small η.
* COVER §1's proof: relied on its two Opus reviews.
* The FLIP §2.1 arc transfer, and the GRH, Mertens and PNT inputs.
* No asymptotic-range numerics (the parameters are beyond computation), no priority check, no Lean.
* Machine replays (§1.3–1.5) cover small toy levels only.
