# z108 FAMILY — evidence audit of openai/math family 385 (Beal, FLT, EMW, Nagell–Ljunggren, rational Catalan) and an ES transfer screen

## §0
Result: Source map with exact quantifiers for all four family-385 manuscripts at openai/math `d8a83e95f278…`. Only Beal's conjecture and FLT have a Lean formalization, and that proof differs from the paper's. EMW, Nagell–Ljunggren, signed rational Catalan and the two general height papers are paper claims with replayable finite searches. Round 1 found no way to bring a family-385 inequality to bear on ES witnesses (§4, scoped line by line). Round 2 (§7) tested the z99 ENDPOINT contacts. With the published rates and the placements we enumerated, no 385 inequality yields a contradiction there or a smaller cutoff. Those contacts need abc-type input with κ close to 1, as far as our exponent bookkeeping shows. For EMW, a contradiction would need the simple part of an auxiliary integer to be small, and the box does not supply that. On Beal cover D a single deep term falls 0.0199 per unit log short of the height cost even with zero losses. On cover X the generic box regime is negative before losses, and the extreme regimes are **undecided** because paper B does not price the needed losses (§7.4). Within ENDPOINT's present chain, a drop-in replacement for its abc input must have δ<1/5000 (cutoff formula in §7.2). We do **not** claim that no other method could give a smaller cutoff.            Label: Assessment (audit and §7 budgets; the §7.2 bookkeeping is heuristic except the Q3 computation, which is conditional on its stated regime); the monotonicity lemma in §4.1 is PROVED (elementary); the §4.2 data are EVIDENCE; the §3 replays are CERTIFIED (our own single engines: the full 2^57 Beal search with exact count match, and the EMW table low end ≤ 10^12).
Scope: Reading and static inspection only. We did not build the Lean library, did not run Comparator, and did not replay the external C++ searches. Nothing here is a referee verdict on the height inequalities. ES is untouched: open.
Review: cross-model hostile review in progress (`D/REVIEW_FAMILY_ASTRA.md.live`); its early MUST items are addressed in §8.
Triage: NULL (audit) + BARRIER-SCOPED (§7: family-385 inequalities vs. the ENDPOINT contacts; §4 is a scoped screen only)
STATUS delta: none. Proposed FRONTIER §6 line in §5. The WAVES line is for the orchestrator.

Provenance. TeX sources are in `D/sources/*/build/main.tex` (blob SHAs in `D/sources/paths`) with
`D=.pi/side-agents/campaign-z108` in main. Raw GitHub files were fetched read-only at the pinned SHA:
`lean/docs/385.md`, `lean/ComparatorChallenges/{Beal,FermatLastTheorem}.{lean,json}`, the two verification READMEs,
the EMW step-1 table (copied to `data/z108/family/emw_step1_pairs_d8a83e95.tsv`), and the Lean closure in §2.
The scratch copy is in `/tmp/z108family`, outside the repo. Untrusted sources were treated as data and no fetched code was executed.

## 1. Map of the four manuscripts (precise quantifiers)

**(B) "Beal's conjecture and primes of order three"** (3928 lines).
* Thm 1.1 (Beal): x,y,z ∈ ℤ_{>0}, i,j,k ≥ 3, x^i+y^j=z^k ⇒ some prime divides x,y,z. FLT follows by dividing out the gcd.
  The paper does n=3 by classical descent (Lemma cubic), and n ≥ 4 by Thm 1.2 plus the finite search below.
* Thm 1.2 ("primes of order three"). Take any primitive sum T₁+T₂+T₃=0 (pairwise coprime nonzero integers) of **3-full** integers.
  Put M=max|T_i| and P(T)=∏_{p≥5, v_p(T)=3} p. Then M < 2^65·P(T_iT_j)^{37500/5027} for i≠j, and M < 2^42·P(T₁T₂T₃)^{17550000/4362877}.
  If two of the terms are 4-full away from the prime 3, then M < 2^57.
* Thm (Eisenstein): every primitive sum of 4-full Eisenstein integers has H < 37.54 and M < 2^55.
* The proof of Beal (§2) depends on Thm 1.2, Lemma "Finite computation" and the cases of two cubes:
  * Lemma "Finite computation": no primitive x^i+y^j=z^k < 2^57 with at most one exponent equal to 3. The search covers
    |S|=23 299, |T|=546 773 and 271 433 350 pairs, with 425 hits, none primitive. The supplement says it was replayed with GCC and Clang.
  * Two cubes, x³+y³=z^k. For k with an odd prime d ≥ 7, the paper uses a trace/congruence argument with the Eisenstein theorem.
    d=3 is the classical descent. **d=4,5 cite Bruin's computer-assisted theorems**, and the supplement explicitly does
    not verify Bruin.
* The height machinery: two covers D (degree 6) and X (degree 12) of ℙ¹ with the same six flags; the absolute
  spectral height inequality (paper H, Thm 3.3); and the product formula (paper EMW, Thm 6.6). Local gains at
  2 and 3 are handled by explicit computation.
* §8, Thm "Prime orders in repunits": for x ≥ 2 and n ≥ 12, N_n(x)=(x^n−1)/(x−1) has a prime of order 1 or 2. Corollary
  (positive Nagell–Ljunggren): N_n(x)=y^q with x,y>1, n>2, q≥2 has only (3,11,5,2), (7,20,4,2) and (18,7,3,3). This also
  rests on **earlier published results and computations** that the supplement does not re-verify.
* §9, Thm (signed rational Catalan): x,y ∈ ℚ^×, ε,δ=±1, i,j ≥ 2, (i,j)≠(2,2), εx^i+δy^j=1 ⇒ {εx^i,δy^j}={9,−8}.
  The proof uses Beal for the cases with all three exponents ≥ 3, and for the square cases Cor "repeated exponent"
  (|A^m±B^m|≠Z^n for m≥4, n≥2), Lemmas quartic-square and cube-square (v²=u³±1).

**(EMW) "The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions"** (15434 lines).
* Thm 1.1: for n>d>0 with n−d, n, n+d all powerful, d ≥ 3. Hence there are no three consecutive powerful integers.
* Thm 1.2, with β=1−3/√10 and χ=5/3−√(5/2):
  (i) d > n^β/52 for powerful progressions;
  (ii) for every N ≥ 2, P(N−1)P(N)P(N+1) > N^χ/1173 and P(N)P(N²−1) > N^χ/2345.
  Here **P = the product of the simple primes** (p‖m), a different P from paper B.
* The sharpest general lemma is Thm "Progressions" (A:progression). For **all coprime N>D>0**,
  A log N + A₀ log(W_*(N)/N) < C₂(N,D) + Y log P(N) + (R/2) log P(N²−D²) + (5R/6) log D.
  At b=√3 the constants are A=A₀≈0.1717, Y≈0.845, R≈4.04 and C₂ ≤ 15.63. W_* rewards primes of order ≥ 3 (W_*(p³)=p^{6.09}).
  The paper derives it from the spectral inequality (A:spectral) on a degree-12 cover z⁶−z⁻⁶=2ix of ℙ¹ with targets over ℚ(√3),
  and that inequality in turn from the window product formula (F:PF = Thm 6.6). The "first-order lift" in Fontaine's ring
  (ξ=p−[p^♭]) is the arithmetic analogue of the derivative in Mason–Stothers: a contact of order ≥ 2 survives the
  first-order lift, a simple one does not.
* Thm A:cut: d ∈ {1,2} ⇒ ns³ ≤ W_*(n) < 2^{112.15} (d=1) or 2^{127.35} (d=2). This is closed by two ideal-lattice searches
  (Prop V:finite) up to ns³ ≤ 2^114 and 3·2^126, which find 46 and 15 distinct pairs. Each pair has a certified prime p‖(n∓d).
* Cor A:wieferich: there are > 0.119 log X/log a − 11 odd non-Wieferich primes to base a up to X. This is unconditional as stated.
  In the standard literature this infinitude was known conditionally on abc (Silverman). Compare family 383's effective abc. We did not check novelty.

**(H) "Absolute spectral height inequalities on the projective line"** (17332 lines).
* Thm E (2.1): for E/ℚ finite Galois, L ∈ SL₂(ℝ), and stable data (marks P(u) and orders a(u) on finitely many frequency
  intervals, rational target lines α_v with weights w_v), we have Σ_v n_v(G_v − w_v h(α_v)) ≤ ∫a h(P) dR + ½(C_P+D_P).
  There is no term depending on the degree of the marks. "Stable" means that no line carries more than half the total mass.
* Thm 3.3 (W-stability): if every mark is nonrational, the weights are unrestricted after h(α_v) is replaced by max{h(α_v), −B/2}.
* Thm 1 (opening) is the two-layer bound at 0,∞ for x ∉ ℚ: Σ n_v b₂(c_v,d_v) < 2h₂(x) − 0.8588. Its content beyond
  the product formula is only the constant, because b₂ ≤ d ≤ c and Σc_v ≤ 2h. The real force is in the weighted multi-target version.

**(A) "Simultaneous adelic comparison and arithmetic tensor geometry"** (12281 lines).
* Thm 1.3 (A3): there is one geometric tensor functional H over ℚ̄ and, for each p, one probability law on local
  functionals of scale 1 such that P_λ(T) ≤ H(T) and Σ_p 𝔼[H(T)−P_λ(T)] ≤ λ h_∞(T) for every nonzero integral placed
  tensor T and every λ>0. Limits over finite rings give "measurements on frequency intervals". The paper also depends on the
  Dec 11 "Arithmetic tensor geometry" (family 382) and on Adelic Thm A.1 and ERH §4.3, from earlier releases.

**Dependency chain:** A (Thm 1.3) → EMW (Thm 6.6 window product formula) → H (Thm E/3.3) → B (Thm 1.2, Eisenstein) → Beal/FLT.
EMW's own Thm 1.1 uses A:spectral → A:progression → A:cut → the lattice searches. The README says the Beal proof
is independent of the enumeration of powerful pairs.

## 2. What is formally or independently verified

| claim | formal | finite searches | independent (non-OpenAI) |
|---|---|---|---|
| Beal (gcd form), FLT | **Lean claims a full proof** (`lean/docs/385.md`): `OAI.NumberTheory.Beal.conjecture` → `GCD` → `fermatLastTheorem`; Comparator targets `Beal.lean` (Formal-Conjectures statement) and Mathlib's `FermatLastTheorem`, axioms propext/Quot.sound/Classical.choice. **The Lean proof differs from the paper's**: its `Main.lean` uses `Spectral.inequality` plus Pair/TwoCubes/Edwards (3,4,5)/Mordell (3,4)/Klein (3,4,7) modules, and cites no Bruin axiom | paper §2: 2^57 search (GCC+Clang logs), **independently replayed by this lane (§3), exact count match**. §7: 36 322 495 092 pairs below 2^74, not used by the proof. Independent bounded two-cube check in `finite/` | none found by this lane (parent covers news, e.g. Sutherland) |
| Thm 1.2, Eisenstein, H, A, EMW product formula | not formalized (doc: "does not cover the main results of the other three papers"). The *Lean* `SpectralInequality` is a single-band, single-point version proved inside the Beal library | — | none |
| EMW Thm 1.1 | no Lean | two lattice searches, 2 198 step-2 job logs, Pratt certificates, `check.sh`/`replay.sh` | prior Lean check (Mian–Siddique) of no consecutive triple ≤ 10^14, cited by the paper |
| Nagell–Ljunggren, rational Catalan | none | partial (the supplement excludes the published NL computations and Bruin) | relies on published literature |

**Static audit of the Lean closure (this lane).** We followed the `import` lines from `Beal.Main`, `Beal.GCD` and
`Beal.FermatLastTheorem` through all `OAI.*` modules: 925 files, 8 662 599 bytes, concatenation sha256
`5663fd06…fb15`. The closure includes `Transcendence/*` (family 382), `ExtendedRiemannHypothesis/Price/*` and
`ABC/Witt/*`, `ABC/LogRootDiscriminant`. We found 0 `sorry`, 0 `axiom`, 0 `native_decide`/`implemented_by`/`extern`/
`addDecl`/`skipKernelTC`. There are two `opaque` definitions (definitions, not axioms) and custom `elab_rules` tactics, whose
output terms the kernel still checks. **We neither built the library nor ran Comparator.** So the formal status is:
*publisher claims a kernel-checked proof, the static scan is clean, and no build or Comparator replay has been done by us.*
A replay would need a Mathlib build or cache outside the worktrees (LANE forbids Lean caches here), which is for the orchestrator to decide.

## 3. Independent finite checks (CERTIFIED)
**Beal Lemma "Finite computation" (2^57), full range.** `scripts/z108_family_beal57.c` is our own C implementation, written
from the paper's pseudocode without consulting `direct.cpp`. It runs in 19 s. It reproduces every published count exactly:
|S|=23 299, |T|=546 773, 271 433 350 pairs, 167 sum hits, 258 difference hits, **0 primitive**
(`data/z108/family/beal57.txt`). The supplement says this is the only machine search used by the paper's Beal proof. So this replays that declared search. It does not
replay any hand or congruence verifications inside Lemma "large", and it does not replay Thm 1.2, the Eisenstein theorem or Bruin.

**EMW step-1 table, low end only.**
`scripts/z108_family_emw_lowend.py` enumerates all powerful numbers ≤ 10^12 by brute force (2 158 391 of them) and lists
the pairs (n, n+1) with 4|n. It finds exactly 14 pairs, equal to the published step-1 rows with n ≤ 10^12, and for every
published row it verifies the claimed witness p‖(n−1). Output: `data/z108/family/emw_lowend.txt`. This covers only
the low end of a search that goes to ns³ ≤ 2^114, and it does not check the reduction to lattice searches.

## 4. Transfer to ES: screen and the barrier

The candidate lemmas were Thm 1.2 of paper B (explicit, small constants), A:progression (all coprime N>D),
Thm 1.2(ii) (P(N−1)P(N)P(N+1)), the repunit lemma, and the non-Wieferich corollary. We asked whether any of them yields an ES witness, or a contradiction from an ES failure.

### 4.1 Lemma (monotonicity; PROVED, elementary)
Fix the ES witness predicates W_u(m) := "m has a divisor ≡ −1 (mod 4u)". These are the (★) line u with m=p+u. The
divisor form "d | 4Cp+1, d ≡ −1 (mod 4C)" and López's Type A "p+4d has a divisor ≡ −1 (mod 4d)" have the same shape.
If m | m' then W_u(m) ⇒ W_u(m'), and in particular W_u(rad m) ⇒ W_u(m). So **multiplicity only creates witnesses**.
Conversely, every multiplicity-weighted inequality of family 385 has a right-hand side increasing in the simple parts
P(·). On squarefree arguments it is automatically satisfied: in A:progression, P(N)=N gives Y log N ≥ A log N since Y≈0.845 > A≈0.17.
In Thm 1.2 the hypothesis of being 3-full fails. **Scope of this lemma (erratum to round 1's wording).** It holds line by line, for one u at a time. It does *not*
show that an ES failure forces no powerful structure. Failure is a joint condition on all lines and all ES
families at once, and auxiliary integers other than p+u (for example the ENDPOINT box quantities in §7) are not covered. What
it shows is narrower: on a single line, extra multiplicity is never what blocks a witness, so a contradiction argument
would have to get its deep contacts from elsewhere. §7 tests the one place where deep contacts *are* forced (the r-powers
in the ENDPOINT boxes). **Erratum (review):** the earlier sentence "powerfulness of n kills (★)" was false. T1 concerns **odd squares** only. General powerful
n need not be (★)-zeros, e.g. 125=5³=4·1·42·1−1−42 (u=1, B=42, C=1). T1 is a square/quadratic-character phenomenon, not a
powerfulness phenomenon.

### 4.2 Data (EVIDENCE)
`scripts/z108_family_powerful.py 200 280` compares the 14 (★) zeros (`data/z58/screens/star_prime_zeros.txt`, all
re-confirmed witness-free on lines u ≤ 60) with 280 random control primes ≡ 1 (4) at the same scales. Over u ≤ 200 the
squarefree fraction of p+u is 0.6086 at the zeros and 0.6066 in the control. The mean of log(powerful part)/log(p+u) is 0.1148 at the
zeros and 0.1132 in the control. They are indistinguishable on this axis. This is EVIDENCE about p+u for u ≤ 200 at 14 primes only, and not a statement about other
auxiliary integers or about failure in general. Output: `data/z108/family/powerful_profile.txt`.

### 4.3 F1–F4 screen of the would-be mechanism "385 height bound ⇒ ES witness by contradiction"
| screen | outcome |
|---|---|
| F1 odd squares (T1) | the 385 inequalities are unconditional statements, true at m², so any non-square input must come from the missing forcing step. Not supplied |
| F2 numerator 8 at 131, 241 | the inequalities are numerator-blind. No step names where 4 enters |
| F3 R₈ zeros in [10^10, 1.1·10^10] | no step to test. The mechanism stops at §4.1 before any numerator-specific step |
| F4 285 composite zeros ≤ 8·10^6 | same. The §4.2 profile shows no forced multiplicity |

Verdict (round 1, superseded in scope by §7): no transfer found along this axis. The family's real novelty is the first-order (second-layer) lift together with small explicit
constants. It bounds configurations with many repeated primes. ES needs existence of a divisor in a tied residue
class (B2), and that existence is monotone in multiplicity in the opposite direction. Height principles at the level of
integral points or approximation are a separate question (lane GEOM). Powerful gaps and failed windows belong to lane POWER.

### 4.4 Side remarks for the orchestrator
* CAP_GROWING §4 / CAP_TWO name an "(e+1)-free layer on a binary recurrence (Wieferich-type)" as open. 385's
  Cor A:wieferich and Thm 1.2(ii) give **lower bounds for simple parts**, i.e. that some prime is simple. They do not give an
  (e+1)-free orbit element. The old remark "abc controls the powerful part, not every exponent" stands with 385 in place of abc.
  Its uncited "Wieferich-type open" clause may deserve an erratum pointer *only if* the 385 non-Wieferich corollary
  is accepted. It concerns only the infinitude of non-Wieferich primes and does not change the (e+1)-free claim.
* No master-file error found.

## 7. Round 2: family-385 parameters against the z99 ENDPOINT contacts

Target: `notes/z99/ENDPOINT.md`, notation as there (weights p,q, u=pq, D=q−p, the prime r, levels U=r^L, F=r^k, and
T=10000rpqK·V^{10δ}). The question is whether the sharp family-385 inequalities, which reward high r-powers and charge
only simple parts, can replace the tower-constant abc input (1) and give a smaller cutoff than (2). **Answer: no.** The
quantitative reasons follow. All numbers are from `scripts/z108_family_budget.py` (`data/z108/family/budget.txt`).
Rates are quoted from paper B (§§4–7, eq:rates, T_0, T_X) and from EMW Thm A:progression; we did not re-derive them.

### 7.1 The contacts
* **P1** (ENDPOINT §2): m t²+4ue = N(rmH²−4u), with N=U²/r and t=pa−qb. It is the sum of (UH)²−t²=4uab and Mb=N+e.
  In the box U/T² ≤ ma² ≤ TUa (from (6)), and w:=rmH²−4u ≈ q²U²/(r·ma²) lies between q²U/(rTa) and q²T²U/r. So the deep
  part N≈U² is the fraction ρ=2/3 of log C when ma²≍U. In the extreme M=ma≍U with a=U^α we get w≍U^{1−α} and ρ=2/(3−α), and then
  m≍U^{1−α}, e≍a, so the simple primes of m and e still have total volume ≈log U.
* **Q1**: pma²+q = F·g with F≈mac, so g≈pa/c. **Q2**: pf²+qmc² = F·R. **Q3**: t²+4umc² = F²·w with t=pf−qf*, |t|≤TF²/f.
  In the t-dominant regime w≈(F/f)².

### 7.2 The contacts need κ close to 1 (exponent bookkeeping; Assessment. Q3 is computed explicitly in its stated regime)
Replace (1) by C ≤ K·rad(ABC)^κ. Then (3) becomes V₀ ≤ G·K·h^{κ−1}(r·rad XY)^κ.
* **Q3**: F² ≤ K′F^{2−2κ}|t|^{3κ−2}, so f^{3κ−2} ≤ K″T^{3κ−2}F^{4κ−4}, i.e. f ≤ (bounded data)·F^{(4κ−4)/(3κ−2)}.
  This holds in the t-dominant regime t² ≥ 4umc²; G ≤ 4uD² is absorbed into the bounded data. In the other regime w is smaller and the contact can be
  stronger, which we did not analyse. In the t-dominant regime f ≤ F+2 holds trivially, so the contact is **void for κ ≥ 2**. At κ=4.023 (the Thm 1.2 exponent, even if it applied) the F-exponent is 1.20.
* **P1**: the U-powers cancel exactly at κ=1 (U⁴ against U⁴), which is how ENDPOINT's a ≤ T⁸e arises. For κ>1 the bound loses a positive
  power of U. In the regime a≍1 (m≍U) the right side grows as U^{3κ−1} against U². We have not bounded the loss in all regimes.
* **Q1** is critical in the same way. ENDPOINT gets F ≤ T⁴ma, while F≈mac identically, so the only content is c ≤ T⁵. A
  bound F ≤ (ma)^{κ′} with κ′>1 fixed gives only c ≤ (ma)^{κ′−1}·const, not c ≤ T^{O(1)}, which is what the present chain uses.
* With an explicit pair (K,δ), ENDPOINT's chain (as written; we have not re-optimised it) closes if 5000δ<1, with cutoff
  **V ≤ (10000·r·p·q·K)^{500/(1−5000δ)}** (526.3 at δ=10⁻⁵ and 1000 at δ=10⁻⁴). The chain stays the same: T absorbs V^{10δ},
  and the contradiction is V>T^{500}. This is the formula for NEWS's abc41/mitaa comparison: only (K,δ) with δ<2·10⁻⁴ plug in unchanged.

### 7.3 The family-385 budgets
| machinery (paper rates) | placements enumerated | gain per log of the deep r-power | cost terms | verdict |
|---|---|---|---|---|
| EMW A:progression, b=√3 (b_*) | In A:progression *as stated*, only the **centre** gains; neighbours only avoid cost, so the deep term must be the centre. A three-term contact fills 3 of the 4 targets N, N±D, D; the 4th is an auxiliary integer ≍ max term | (A+1.801A₀) = 0.481 (0.490), asymptotically in the exponent | aux as neighbour: (R/2)=2.02 (2.11)·log **P**(aux). This is not a forced cost: P(aux) ≤ aux, and P(aux) may be small. Aux as step D: 5R/6=3.37 (3.51)·log. In P1's two-squares form (UH)²−t²=4uab the step is D=|t|≍UH, and likewise Q3 when w=□ | Step placement: deficit ×7.0, since D is an actual size and the cost is forced. Neighbour placement: a contradiction needs P(aux) ≲ aux^{0.24}, i.e. a nearly powerful aux, and the box conditions do not supply this. The ×4.2 holds only when P(aux) is of full size. Otherwise the inequality gives a **lower bound on P(aux)** |
| Beal cover D (published rates) | one high-power term | T₀/2=0.146745 | height 1/6=0.166667. Order-≤2 primes are allowed in **one** term only, at 0.235/log | short by 0.0199·H even at zero losses. ENDPOINT contacts have ≥2 terms with order-≤2 primes |
| Beal cover X (published rates) | measured largest term at high order (we did not test measuring mt²: G(2) is not tabulated) | T_X=0.1162675 | height 1/12, so the deep share must exceed ρ>0.7167. The paper **prices order-1/2 primes in unmeasured terms only for 3-full data (none present)** | P1: ρ=2/(3−α); the zero-loss margin is −0.0175 (α=0, also the generic case ma²≍U), +0.0075 (α=0.3), +0.024 (α=½), +0.066 (α=1) per log U, against a simple-prime volume ≈log U, so break-even loss ≤0.066/log even with order-2 primes free. Q1: margin 0.0329 per log m against the simple primes of m. Q3: needs f>F^{0.605}. With D's 0.235/log as proxy, all are void by a factor ≥3.5 (P1, α=1) or ≥7 (Q1). **Not decided by the published rates** |
| Height Thm E/3.3 (untruncated or two-layer approximation) | Q3 as x=t/(2c√−um) ∈ ℚ(√−um) approaching ±1 at the places over r; P1 as Mb/e = 1+N/e approaching **1** at r (r∤e), with contact log N against height ≈ log(Mb) | contact/height ≈1 (Liouville level) | the two-target untruncated bound of Thm 1 (Σb ≤ 2h) is implied by the product formula at this level | satisfied for these single-contact readings. **We did not check the weighted multi-target specializations of Thm E/3.3** |

### 7.4 Verdict, what would close it, and the open residue
* **No smaller cutoff from family 385 with the published rates and the enumerated placements** (Assessment). ENDPOINT's contacts carry one deep r-power, and every
  other factor is generic, square-times-generic or bounded. Their information sits in lower-order factors (a, e, c, f),
  so they need κ=1+o(1). Family 385 is sharp only where several terms (or the centre and both neighbours) carry multiplicity ≥2 or ≥3.
  There its effective exponents are 4.02–7.46 (3-full), the gap exponent is 0.051, and the margins are 0.02–0.03 per log. Within ENDPOINT's
  present chain, a drop-in improvement needs an explicit abc pair with δ<1/5000 (§7.2 formula; NEWS lane). Other methods (re-optimised chains,
  other covers, the general Thm E) are not excluded.
* **Residue that is honestly open.** The exact cover-X loss for order-1 and order-2 primes in *unmeasured* terms is not
  stated in paper B. If it were ≤0.066/log for simple primes with order-2 primes free, P1 in the extreme regime M≍U with a ≥ U^{0.3} and Q1 at
  bounded m would give explicit inequalities of the shape deep ≤ cofactor^{2.53}·e^{O(1)}. Even then they would be power-saving
  rather than factor-level, so it is unclear that they close ENDPOINT's chain. Deciding this needs the X local lemmas (B §§5–6) re-run
  for non-full unmeasured terms. That is a computation inside paper B, not a new idea.
* This analysis does **not** claim that ES failures carry no powerful structure. It concerns only these contacts with these published rates.

## 5. Proposed FRONTIER §6 line (for the orchestrator; HOLD pending the cross-lab review)
"Family-385 weighted heights against the z99 ENDPOINT contacts, with the published rates and the enumerated placements: no cutoff gain. EMW A:progression
needs a nearly powerful auxiliary integer (neighbour placement) or loses ×7 (step placement). Beal cover D falls short by 0.0199/log for one deep term. Cover X is
negative in the generic box regime and undecided in the extreme regimes, where paper B leaves the losses unpriced. The ENDPOINT chain accepts only explicit abc with δ<1/5000
(`notes/z108/FAMILY.md` §7; Assessment)."

## 6. Replay
```
uv run --offline --no-project --with sympy python scripts/z108_family_powerful.py 200 280
uv run --offline --no-project --with sympy python scripts/z108_family_emw_lowend.py data/z108/family/emw_step1_pairs_d8a83e95.tsv 1e12
uv run --offline --no-project python scripts/z108_family_budget.py      # §7 constants and exponent tables
```
Dependencies: sympy (factorint) only. Both scripts run in under 15 min with < 1 GB.
`gcc -O2 -o /tmp/beal57 scripts/z108_family_beal57.c && /tmp/beal57` (19 s, ~25 MB).

## 8. Response to early review (`D/REVIEW_FAMILY_ASTRA.md.live`, on 3c766e62a)
* "powerfulness of n kills (★)" was false (125=5³ is a (★) hit). Corrected in §4.1: T1 covers odd squares only.
* P1 approximation: Mb/e=1+N/e approaches **1** at r, not 0. Corrected in §7.3.
* "forced cost" for an auxiliary neighbour was wrong: the cost is (R/2)·log P(aux), which may be small. Recast in §7.3 as a needed
  near-powerfulness of aux. The ×4.2 ratio applies only when P(aux) is of full size. The step placement (×7.0) is a genuine size cost.
* "only from abc" is not established. Restricted in §0/§7.4 to drop-in replacements inside ENDPOINT's present chain.
* Self-attack: §7.2 is downgraded to Assessment, Q3 is scoped to the t-dominant regime, the unproved "at least U^{2κ}" clause is removed,
  the Q1 claim is corrected ("gives only c ≤ (ma)^{κ′−1}", not "void"), the Thm E row is limited to what was checked, the §3 replay scope is
  narrowed to the declared search, and the Wieferich novelty sentence is softened. §5 is put on HOLD.
* Rate sources, for coordination (paper B `build/main.tex` line numbers at the pinned blob): eq:rates G₀,G₁,G at 1826–1832;
  T₀=.29349, T₁=.107545 at 1944; T_X=.1162675 at 1976; cover-D repunit increment T₀/2 and the exceptional cost .235 at 3201–3260;
  master inequality coefficients H/(3m), m=2 (D) and m=4 (X), at 1302–1309. EMW `build/main.tex`: W_* exponents at 12990–12995;
  Y, R, A, A₀ definitions at 13001–13012; A:progression statement at 13015–13034.
