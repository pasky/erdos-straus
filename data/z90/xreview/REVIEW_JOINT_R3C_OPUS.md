# z90 JOINT R3c — Opus hostile cross-lab review (final R3 supplement)

**Exact range `ac621e81c..4da4eaa77`** (single commit `4da4eaa77`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0 R3b/R3c lines and Review line; §21 S1/S2 edits; new §§23–24) and
  `scripts/z90_joint_release.py`.
* Earlier JOINT reviews through `REVIEW_JOINT_R3B_OPUS.md` (853cf9856).
* No master file is touched. Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.** The following are correct:
* the exact AP test and its normalisation;
* the switch identity;
* the forbidden-support erasure;
* the lattice construction of source pairs with v | z;
* the simultaneous embedding and its almost-all corollary;
* the rough-price sieve;
* the digit-keeping variant;
* the unconditional prime-B **lossless representation** of all normalised Type II solutions.

I verified the §24 replays exactly with my own brute-force code, and checked the lattice count and the representation
independently at scaled sizes. Triage NULL and STATUS delta "none" are right. **Nothing is CLAIMED.** The note's own
decision to stop the support-lift route is well founded: the switch merely re-poses the same tied test
`4bc | (pc+b)/v + 1`.

## Earlier requirements
* **S1 applied.** The R3b Result now separates "C = 1 guaranteed for e ≤ p^{.01}" from "nontrivial absorption needs
  4e < exp(.001m) = p^{o(1)}; e ≤ exp(.0001m) suffices".
* **S2 applied.** §21 now says "good set of conditional mass 1−o(1)" and carries the onset caveat.
* **S3 applied.** The label names GRH for the C prime count.
* Q1–Q4 (R3a) are still in place.
* The older optional items (R2b P2/P3, R2c O2–O4) remain unapplied.
* The Review line is current.

## Required (§0 label precision)
* **T1.** The R3c label reads "PROVED (rel. §21 only for the smooth support, ET Prop. 1.7, linear sieve, Mertens, PNT in
  fixed progressions)". Two of the §23 results rest on Dirichlet GRH: the smooth-support universal release (via §21 at
  e = 1) and the digit-keeping variant (via §21 and the GRH prime count for r). The prime-B support, the simultaneous
  release and the lossless representation are unconditional. State the split explicitly, e.g. "PROVED unconditionally
  (ET Prop. 1.7 f_II ≪ p^{2/5+o(1)}, PNT in APs, elementary lattice counting, linear sieve, Mertens) for prime B; rel.
  Dirichlet GRH via §21 for the smooth-support and digit-keeping variants". "Rel. §21" hides the GRH dependence in the
  quoted line. This is the same kind of fix as L1/Q1/S3.

## Optional
* **T2.** In "Universal release", the phrase "carrying §21 at e = 1" with m ≤ .024V is not used by the switch argument,
  which needs only a non-forbidden B with first minimum ≥ p^{.22}. If it is kept, list what was rechecked for the
  extension beyond §21's m ≤ .01V. I checked:
  * the count p^{.456−o(1)} (point mass p^{−.456}, target probability 1 at e = 1);
  * the mixing budget (4eP)L^{−9(m−a−1)}, which is independent of the m ceiling;
  * moduli ≤ p^{.12} < p².

  All three hold.
* **T3.** Add a cross-reference: §21 only guarantees C | S, not C | z. So the digit-keeping variant's extra lift
  t ≡ −pf (mod v²) is indeed what certifies v | z, as §23 says. A reader of §21 alone might assume C² | pf+t.
* **T4.** Cite ET Prop. 1.7 precisely as its Type II part, f_II(p) ≪ p^{2/5+O(1/log log p)}. The Type I bound is 3/5,
  which would not beat the p^{.456} supply.

## Verification detail

**Exact AP test.**
* e′ = e + BCj turns w into w + 4tfj with z fixed, so a hit ⇔ d | z, d ≡ w (mod 4tf), and e′ = (Ad+1)/(4tf) is integral
  because Aw + 1 = 4etf.
* A hit satisfies 4e′tfv = pf + t + v, so t + v ≡ 0 (mod f) and g | v.
* Normalising gives 4(e′g²)TFV = pF + T + V with the same coefficient Ad | pF + T. So "primitive hits" is a strictly
  stronger control.

**Switch.**
* v | z ⇒ v | pf + t ⇒ v | pc + b.
* a + 1 ≡ 0 (mod 4bc) gives 4Ebcv = pc + b + v and the triple (Ebv, pEbc, pEvc).
* a = A(z/v) − p⌊f/v⌋ − ⌊t/v⌋.
* (v, tf) = 1 gives b, c ≥ 1.

**Erasure.**
* For (T,F) = 1 and p ∤ T, the equation gives (T,V) = 1.
* The triple determines (T, V) from the ratio of the two p-multiples, and then E and F. So the normalised tuples number
  ≤ 2f_II(p) ≪ p^{.4+o(1)}, and with the divisor bound the forbidden B number ≤ p^{.4+o(1)}.
* A source pair with (B, tf) = 1 and t < B < p that passed any AP or primitive test would give B | g(pF+T), hence
  B | pF+T. So B would be forbidden.
* Short-vector erasure: a vector with |i|, |j| < p^{.22} has i + pj ≠ 0, giving ≤ p^{.44+o(1)} B. This is below the
  supply p^{.456}.

**Lattice construction.**
* pf + t = v·((pc+b)/v + i + pj), so B·v | pf+t ⇔ B | (pc+b)/v + i + pj. This is exact even if (v,B) > 1.
* Λ has determinant B and λ ≥ p^{.22}. The count is s²/B + O(1 + s/λ) with s = B/(12v).
* Main/error ≍ p^{.22}/v ≥ p^{.01}, since v ≤ p^{.21}, and s²/B ≥ p^{.06}/144.
* For r | B, the condition r | f is impossible if r | v. Otherwise it is an index-r sublattice translate (the projection
  of Λ to j is surjective), and r | f ⇔ r | t. The loss is Σ 1/r + O(m p^{−.01}) = o(1).
* Height margin: z/(4tf) ≥ 3p/(4B²) = p^{.04}.

**Simultaneous use and the almost-all corollary.**
* CRT over pairwise coprime v's gives one composite v ≤ p^{.21} in the assertion.
* The (b,c) = (2,3) example: 3p+2 ≡ 5 (mod 24) and 19⁻¹ ≡ 19 (mod 24), so a ≡ 95 ≡ −1 (mod 24).
* Block argument: Pr[no prime of a fixed block divides 3p+2] → ∏(1 − 1/(v−1)), by prime equidistribution in fixed APs;
  Σ1/v diverges on 19 (mod 24).
* Distinct v give distinct triples via the ratio 2 : v.
* As the note says, this is a familiar sufficient congruence and not a new almost-all ES claim.

**Rough price.**
* w = w₀ + 4tfj ≤ p^{.99+o(1)} < p/4 ≤ z.
* (w, 4tf) = 1, from Bw₀ = 4e₀tf − 1.
* One excluded class per ℓ ≤ p^{.005}. Linear sieve at level p^{.02} with s = 4: main ≫ p^{.03}/log p, error ≪ p^{.02}.

**Digit-keeping variant.**
* e is chosen by 4ebc ≡ 1 (mod v), which gives 4eb² ≡ −p and so (−ep/v) = 1.
* C = Dr with r ≡ D⁻¹ (mod 4e) and (−ep/r) = 1 gives C ≡ 1 (mod 4e) and C ≤ exp(.00085m).
* Lifting mod v²: f varies over v lifts with t ≡ −pf, and the derivative −8epf ≠ 0 (mod v), so exactly one lift has
  4etf ≡ 1 (mod v²); that one is discarded.
* D² | pf + t and (D, Br) = 1 give D | z.
* Margin p^{.04+o(1)}.
* B ≡ −1 (mod 4e) still leaves p^{.456−o(1)} B before the p^{.4} erasure.

**Unconditional prime-B lossless representation.**
* b < v: b = v = 1 forces 4E = p+2 or p+1, which is impossible mod 4.
* c < v, since (b+v)/c = 4Ebv − p ≡ 3 (mod 4), so it is ≥ 3.
* (c,v) = 1, and b² < Ebv ≤ 3p/4.
* With t = b and f = c + jv: B | pf + t, v | z, and B ∤ tf by the extra letter erasure (needed because b can exceed B).
* The least residues return (b, c, E) exactly.
* z/(4tf) ≥ p/(4Bb) ≫ p^{.02}.

**Replays.**
* The author's `z90_joint_release.py` (1.9 s) reproduces every §24 figure:
  * the double example at 11119687681: z = 2053057591 = 13·37·4268311, w = 5696225; no divisor of Az is −1 mod 4tf;
    the pair is primitive and z > 19·4tf; switches v = 13 → (2,1,106920074) and v = 37 → (1,2,75133025);
  * shift counts 14→15 and 13→14, normalised 51 and 40;
  * the 66529 switch (615,11,178,83), z = 8979, v = 41 → (14,1,29), giving (16646, 27010774, 79102981);
  * no successful switch at 2521, 3361, 8813281 and 3153419441929.
* Independent replay (`/tmp/rj/r3c/indep_release.py`, roots by scanning, not `sqrt_mod`):
  * panel counts at 3361, 66529 and 2521 match the script column for column: 388/2/2/4/2/0/0, 406/6/6/16/9/1/1 and
    399/2/2/7/3/0/0;
  * every triple is an exact-fraction ES identity;
  * the double example verifies.
* Representation: I enumerated all normalised Type II tuples by bounded loops (v is decreasing in c, E ≤ (p+b)/(4b²−b)),
  then picked the least prime B ≡ 3 (4) at or above p^{.48} avoiding all forbidden divisors (scaled). This gives B = 59,
  211, 43 at 3361, 66529, 2521. **All 2, 10 and 3 solutions are represented** by a source pair at that single B, with
  (B, tf) = 1 and the switch returning (b,c,E) exactly.
* Lattice count (scaled, `lattice.py`): p ≈ 10¹², B = 575479, λ ≈ 609. All 45 cases (v ≤ 12, compatible (b,c)) have
  source pairs, with count/prediction ≥ 0.85.

## Per-item verdicts

| item | verdict |
|---|---|
| AP test, normalisation, switch identity | PROVED, elementary |
| forbidden-B erasure | PROVED rel. ET Prop. 1.7 (f_II) + divisor bound |
| universal release (lattice) and simultaneous use | PROVED; unconditional for prime B; GRH only via §21 for smooth B (T1) |
| almost-all (2,3)/19 mod 24 corollary | PROVED rel. PNT in fixed APs; a familiar congruence, correctly scoped |
| rough initial price | PROVED (linear sieve, Mertens) |
| digit-keeping variant | PROVED rel. §21 (GRH) |
| prime-B lossless representation | PROVED unconditionally; a representation, not a lower bound (as stated) |
| §24 panel and double example | EVIDENCE, reproduced and independently replayed |

Triage NULL is confirmed. FRONTIER may record, as a single §6 line, that "support-lift/switch representations are
lossless, so they cannot force an exit". Nothing for STATUS.

## Not checked
* The constants in the planar lattice-point lemma (standard).
* ET Prop. 1.7 itself (cited).
* The block-limit argument for the almost-all corollary beyond its outline.
* Lean/GRH artifacts.
* The digit-keeping variant numerically (its exponents are asymptotic).
