> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of `notes/z120/MIXGCD.md` (square multiples and honest resplits)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, fresh worktree.
**Scope:** the whole of `MIXGCD.md` (§§0–12) and `scripts/z120_mixgcd.py`.
**Context read:** AGENTS.md, the z120 WAVES entry (the only master-file mention; STATUS delta none), and the FRONTIER entry quoting z111 STEER §4. I read STEER §4 itself as an interface.
**Reviewer:** Opus, cross-lab, of Astra-authored work. Read-only; scratch files were written only under `/tmp/mixrev`.

## Verdict summary

| Item | Verdict | Severity of findings |
|---|---|---|
| §1: one semiprime root reaches every candidate least slot in 3 moves | ACCEPT-WITH-FIXES | local: one false gcd statement |
| §2: closed first neighbourhood at 2521 and 3361 for phased prime roots | ACCEPT (rel. the finite check, which I replayed and reimplemented) | cosmetic: the result is ineffective and should say so |
| §3: many multipliers; the escape at s=13 | ACCEPT | — |
| §4: clean II gcd lists | ACCEPT | — |
| §5: simultaneous exact gcds at one least slot | ACCEPT-WITH-FIXES | local: quantifier order; §0 leaves out the GRH caveat |
| §6.1–6.3: joining prescribed offsets | ACCEPT (sieve checked at sketch level) | — |
| §6.4: optimal order kept inside one component (GRH) | ACCEPT at sketch level | residual uncertainty only |
| §6.5: many slots from one U₃ | ACCEPT; EVIDENCE replayed | — |
| §7: numerator-8 controls and the replacement test | ACCEPT-WITH-FIXES | cosmetic: a scope statement |
| §8: binary-cut criterion | ACCEPT | cosmetic: missing citation; one ambiguous sentence |
| §9: three-move classification | ACCEPT (checked line by line) | — |
| §§10–11: sharp realization at actual primes | ACCEPT-WITH-FIXES: algebra checked; analytic transfer UNCHECKED beyond the interface | cosmetic: threshold wording |
| §12: finite arithmetic, distance four at 97, hostile tests | ACCEPT-WITH-FIXES | cosmetic: one label |

**I found no fatal errors.** Nothing in the note claims ES or B2, and the scoping in §0 and §§7/12 is honest. The triage (BARRIER-SCOPED / METHOD-CX, plus a pointwise sufficient criterion) and "STATUS delta: none" are appropriate.

## Replays and independent controls

1. **Author script.** I ran `scripts/z120_mixgcd.py` under `ulimit -v 1800000` and `timeout 600`. It finished in 8 s with every assert passing. Its output matches the note:
   - zero extra contacts at 2521 and 3361; 4 each at 73 and 409;
   - Type II gcds {1, 2, 11} and {5, 29};
   - the s=13 escape gcds [11, 4631, 212, 338, 8957];
   - replacement hits at all 14 (★) primes and at 2521, 3361 and 66529, with the 3361 tuple (936, 3, 8, 3, 2, 36); failure at 97;
   - 2370 windows, with largest first k = 839 at 546001;
   - the four-move route at 97;
   - the other-branch levels [59, 1271, 76199];
   - 495/150 in the cut test;
   - 1210 multi-prime misses, 408291 windows, and exactly the five Type I hits listed;
   - the joint escape: 4 completions, base gcd 110247.
2. **Independent reimplementation of the §2.2 contact test** (`/tmp/mixrev/indep.py`). This used my own enumeration of the ordinary solutions, my own derivation of the root and the specialized ratio (3), and a different exclusion rule: an option counts as an extra contact only if its specialized pair is ordinary and differs from the original pair, rather than excluding it by its (j,h) label. The two criteria agree:
   - 2521: 9 solutions, 0 extra contacts; 3361: 15 solutions, 0 extra contacts;
   - 73 and 409: 4 extra contacts each;
   - 193, 241, 577, 5569 and 9601: 0 extra contacts.
   - I also recomputed the Type II gcd lists independently.
3. **The §12 example.** I checked it with my own code:
   - Miller–Rabin on p, s and the b_i;
   - p ≡ 289 (mod 840);
   - all six labels divide U, are ≡ 11 (mod 12) and have χ = −1;
   - b_i divides X, and KS ≡ 3 (mod b_i);
   - each b_i has residues ±1 mod the q_j, with −1 exactly at q_i;
   - X_K = 3·36749·b₁b₂b₃;
   - full divisor enumeration of (pX_K)² gives exactly 4 completions, all Type II.
4. **The §8 cut theorem**, by random brute force. I tried odd columns in F₂³ with A = C₃², and in F₂¹ and F₂⁵ with A = C₅ and C₃ respectively: 1241 instances satisfied (7), with 0 failures.
5. **The §6.5 count.** An independent sieve gives 2370 primes ≤ 10⁶ in the six Mordell classes.

## Findings by section

### §1
- I checked the identities for A_a, for (U_r, HkL, pHL) and for (SX, XL, pHL), the reciprocity steps ((−r/d) = (d/r) = −1, and so on), CRT compatibility with s = ru, and (S, L) = r.
- **Local error (§1, "Each has full gcd b since (B_a, C_a) = 1").** This is false for a = r. Since r | s, r divides U_r = r(pru²+1)/4, so r divides C_r and also n·d·B_r. The gcd of A_r is therefore **dr**, not d, and A_r is not clean. Only A_f's gcd and cleanliness are used later, so nothing downstream breaks. Fix: state it only for a = f, or say "gcd(A_r) = dr".

### §2: the resplitting obstruction
- **Lemma 2.1.** I checked every case:
  - the r=2, i=1 exclusion, including the reduction αQ ≡ αd − bβ (mod A) and the HT² = o(s²) step;
  - the affine-factor contradiction with bs² + d;
  - the cases s^i = m^j;
  - the remainder-vanishing argument.
  - Both forms in (2) satisfy αd ≠ bβ, since the difference is ±bd(p − 4X).
  - Formula (3) follows correctly from c = −1/(m₀^j Q(m₀)^h).
  - The two "forced" options, (0,1) in role D and (1,−1) in role E, are exactly the original triple.
  - The integrality-at-1 principle is correct: R(1) divides R(s), which divides P(s) ≡ P(1) (mod R(1)).
- **Closure.** This is correctly argued: the scaled entries are ordinary, D_s/S is never integral, E_s/S grows, and a triple containing SX is never clean I because it has two S-multiples.
- **Quantifiers.** The statement is "∃ M(p), ∀ sufficiently large prime s ≡ 1 (mod M)". Both M and the onset are **ineffective as written**: they come from the subsequence and profinite contradiction argument.
- **Sanity check I did.** The §6.3 escape progression s ≡ ±13 (mod 23) forces 23 | M. This is consistent with the proof, because the relevant first-neighbour form E = pX(p+3)/69 with X = 636 is not integral at s = 1.
- **Cosmetic fix.** Say explicitly that M and the onset are not computed, so §2 has no finite falsifier as stated. Optionally make M explicit: it is the lcm of the specialization denominators of the finitely many forms (1) and their resplit functions. The threshold can be made effective via the root bounds, as §9 does.
- **Optional.** The only input that depends on p is the finite check, so the same theorem holds verbatim at 193, 241, 577, 5569, 9601 and 66529, which all have zero contacts in my replay. The note lists these only as "tested".

### §3 and §4
- §3: the normalized-transfer descent is correct. A shared normalized denominator Y at s′ ≡ 1 (mod A) reduces to a divisor of B² that is ≡ −B (mod A). Both directions of the growth argument are fine. The escape at s = 13 is verified, including (ps)² ≡ 4 (mod 23), so 23 | 3p + 4.
- §4: clean II lies in the first neighbourhood only when r = 2, p | X and p | E_s. The gcd specialization is correct on the phase, and so is the converse.

### §5
- I verified the following:
  - the reciprocity (g/f) = χ(g) for both h = 4 and h = 8 (including p ≡ 3 (mod 8) with f ≡ 5 (mod 8)) and the 2-adic class;
  - the I and II formulas and their exact gcds;
  - unique leastness;
  - the large-sieve exponent: (100j/N)^j gives V^{2/B+o(1)};
  - the random-subset Fourier bound: (5/8)^{J/2} with J = 20 log f gives f^{−4.7};
  - the Linnik size bookkeeping;
  - the GRH count.
- **Local fix (§5 statement).** "Let G be sufficiently large in terms of M, h = 4 and p" is ambiguous about whether G may depend on p. The p > e^G branches matter only if it may not. My reading is that the argument is uniform in p for h = 4, and that h = 8 uses fixed p. State the quantifier order explicitly.
- **Local fix (§0 Result).** "through c·log(ps²)" holds only relative to Dirichlet GRH; the unconditional range is ≍ log n / log log n. The Label line says this, but the Result sentence must too.

### §6
- §6.1 checks out:
  - the 2-adic set-up for D_i;
  - the joint sign count p − χ(f₁f₂) ≥ 4·(good t) + (at most 4 from the roots), with p ≥ 17;
  - (−pf_i/R_i) = χ(c_i)(c_i/f_i) = 1;
  - coprimality via f₂D₁ − f₁D₂ = (f₁ − f₂)/4.
- §6.2: the semilinear lower bound behaves as √δ·Y/(log Y)^{3/2}, the two-inert tail as δ^{3/2}·Y/(log Y)^{3/2}, and the parity reasoning (0 or 2 large inert factors) is correct.
- §6.3: the prescribed-t step gives (−pf/D) = (+1) and p ∤ f. I also checked the 2521 contrast.
- §6.4: the scales balance. The lower bound is ≍ √δ·Y(log G)^{3/2}/(fW B^{3/2}), using W/φ(W) ≍ log G; the tail is O(δ) times that. The fixed-hub remark is correct.
- All of this is sketch-level sieve theory with standard inputs. I accept it, with the residual uncertainty noted below.

### §6.5 and §7
- §6.5: verified that (−3p/k) = 1, that 3 | X, and that the two divisor tests suffice. The i=0 case reduces to the i=2 test by taking the complementary divisor.
- **Cosmetic fix (§7, "For any odd F ≡ −p (mod 8) we have (−8/F) = −1").** This is true only for p ≡ 1 or 3 (mod 8). It holds at the four failures 11, 17, 131 and 241, but the sentence should be scoped to them.
- The §7 replacement results replay correctly. The Assessment paragraphs are appropriately labelled.

### §8: binary-cut criterion
- The proof is correct:
  - Fourier transform on E = F₂^r with values in F_l[A];
  - nilpotency of the augmentation ideal, I^D = 0 with D = 1 + Σ(h_i − 1) for an l-group;
  - N(v,a) = N(v+τ,a) in F_l, then cancellation of the intersection;
  - the exit (8), including its gcd F;
  - (6) ⇔ b | X.
- Sharpness is correct: an assignment on basis vectors forces an even number of letters on the cut.
- **Cosmetic fixes:**
  1. Cite Olson (1969) for the Davenport constant of l-groups, D(A) = 1 + Σ(h_i − 1), and the ±1-weighted zero-sum literature. The technique is Olson's.
  2. The last sentence, "For known a_j … each cut separately", needs a **common** prime l, with the subgroup generated on each cut an l-group. Otherwise the F_l counting does not go through.

### §9: three-move classification
I checked every step:
- the shares u, y, w and w_D, w_E;
- the exclusion of distance two;
- the retain-u branch: the non-constancy argument, impossible mod 4; h = f; the equivalence b = pB, f | B; and a | n+f;
- the generic coprime-denominator degree argument (deg ≥ 3);
- the overlap cases, including the w_D branch giving X(tn+1)/(pt);
- the large-t perturbation |R − R₀| ≪ 1/(tc²), the backward solving for t, and the s = 0 contradictions: double zero / constant; the constant term pλ/(4c³z²) at i = 1; R > R₀ > P at i = 2.

Both directions of the "iff" hold. ACCEPT.

### §§10–11: realization, separation, actual-prime quantifiers
- **Checked in detail:**
  - Private coordinates force digits (δ, δ, −δ). No unsigned subproduct is −1, so K ∤ B_L.
  - The static pB_L test, b′(K − 4jaz) = a − j, has a nonzero left side.
  - (11) and p ≡ −K + b (mod b²), so b exactly divides X_K, and (p/b) = (b/K) = −1.
  - v₃(1 + 11^h) = 1 + v₃(h).
  - The (12) analysis down to (10).
  - The §11.2 second-branch exclusion: g = (3t − 1)/4 divides T², h is odd, a = cg with c | 3^{v₃(h)}, and t_g | 4 − c is impossible.
  - The §11.3 modifications: H odd, (7t − 1)/4 = 2H, (7/w) = 1, 7 | X_w, w | n + 7, the a = q₁c step, and w < p once ε is small.
  - The random-column separation: Chernoff e^{−4.5r}, union bound (3200e)^{r/100}·2^{1−r} → 0, and deletion down to min-cut 4r.
- **Interface only (UNCHECKED beyond it):** STEER §4, z79 WILD_ES §8 clean scales, the log-free density estimate (7), and the §11.1 parameter-sieve averaging. I did check the new non-clean-scale modification: Landau–Page with height V⁴ gives at most one zero with 1 − β < c/(5 log V), and the exceptional term is handled by the bound ≤ 0.26ρ. Both look sound.
- **Cosmetic fix.** The theorem states p^{C₀} < s, but §§9 and 11.3 need (3p)^{C₀} and (7p)^{C₀}. Absorb this into C₀ explicitly.
- **Quantifiers are correct throughout:** infinitely many *selected* p ≡ 1 (mod 840), and one s for each p. The averaging in §11.1 selects p only; (7) is pointwise. No averaging leaks into a per-p claim.

### §12
- The finite arithmetic and the hostile tests are replayed (see above). The size bounds K ≤ (p+12)/71 for Type II and K ≤ (p+12)/143 in §8 are derived correctly: compatible l satisfy (l/K) = (l/3), so 6 | a + b′ (respectively 12 | a + b′).
- **Cosmetic fix.** The label "Distance exactly four at 97 (PROVED rel. Dirichlet and §7 enumeration)" should cite **§9**, since the lower bound rests on §9's absolute but unspecified C₀. "Sufficiently large prime root" is ineffective there as well.
- The F4 claim — no multi-prime §6.5 window has any completion at any of the 18 panel primes — is correct as a finite refutation of forcing.

## Required fixes (all local or cosmetic)
1. §1: correct the gcd of A_r to dr, or restrict the statement to a = f.
2. §0 Result: add "rel. Dirichlet GRH" to the c·log(ps²) range, or give the unconditional range.
3. §2: state that M(p) and the onset are ineffective (optionally make them explicit, or note the extension to 193 … 66529).
4. §5: make the quantifier order of G, p and M explicit.
5. §7: restrict "(−8/F) = −1" to p ≡ 1 or 3 (mod 8).
6. §8: cite Olson's l-group Davenport bound; specify a common l in the last sentence.
7. §10: correct the threshold to (7p)^{C₀}, or absorb it into C₀.
8. §12: the 97 lower bound is "rel. §9", not "§7 enumeration".
9. Readability: r, d, t, h, H and c are each overloaded across sections (for example, t is used both as an offset label and as 4X/p in §2.2). Rename at least within §§2, 9 and 10–11.

## Residual uncertainty and skipped parts
- I verified the analytic sieve and large-sieve arguments (§§5.3, 6.2, 6.4, 11.1–11.2) only at the level of exponents and scale consistency, not as complete proofs. The internal inputs (STEER §4, WILD_ES §8, z108 SEEDS §4, z84 BUDGET_MULTI, z81 CAP_ZERO) are relied on as interfaces and were not re-audited.
- I reproduced the §2 finite check independently in exact arithmetic, but in the same language, with Fractions and with no second engine.
- Skipped:
  - comparisons with Liu II and the external manuscripts (the note makes no priority claim);
  - Lean, which is not applicable;
  - numerical testing of §2 at specific large s, which is impossible without an explicit M;
  - bulk searches beyond the author's own panel.
