# REVIEW_SIDESTEP_OPUSE — hostile review of z131 SIDESTEP at `c8f7eced4` (amended §1 mark, new §§5–7)

Reviewer: Claude Opus, side agent `z131-rsidestepe`. Author lab: GPT Astra, so this is a cross-lab review.
Object: `git show c8f7eced4:notes/z131/SIDESTEP.md` (174 lines). The range `4a6e06976..c8f7eced4` touches **only** this note. No
scripts or data were added, so there was nothing to replay. Earlier reviews of `4a6e06976` (`REVIEW_SIDESTEP_OPUS.md`,
`…OPUSB.md`) covered §§1–4. Here I audit the diff: the §0 label and result, the §1 upper-subinterval mark, the a_e
consequence in §2, and §§5–7.

**Verdict: ACCEPT-WITH-FIXES.** Scope: §5 is accepted as PROVED relative to its stated inputs. §§6–7 are accepted as a
correct *conditional* deduction (FR) ⇒ (H) ⇒ (B). Triage: **NULL** (conditional partial descent). STATUS delta: none.
There is no CLAIMED item and no fatal flaw in the new deductions. The main finding is about substance:
* (FR) is **not** a centred or fluctuation-only assumption. Given (4), it is equivalent to an absolute bound on a
  masked square.
* Its natural INTERSECT/REGISTER proof route is structurally blocked at these lengths (F2).
* So (H) has been re-expressed, not weakened. The note should say so.

## 1. Line-by-line checks of the new argument (hand checks)

**§1 mark ("some one of the m primes exceeds exp(L/e^{2w^.98})").**
* REACH §1 puts M_g ⊂ [L^C, exp(L^{1−η})] with η = w^{−.02}, and L^{1−η} = L/e^{w^.98}.
* The upper subinterval therefore has reciprocal mass w^.98 + O(1), less at most w^.4 of deletions. One sign gives
  (½+o(1))w^.98 ✓.
* The total single-sign mass is ½(w − w^.98 − O(log w)). Each weighted draw misses the subinterval with probability
  1 − (1+o(1))w^{−.02}.
* All m = ⌊w⌋ draws miss with probability exp(−(1+o(1))w^.98) = o(1) ✓. So a_e = L^{−ℓ+o(1)} is unchanged. Dropping the
  condition for a_{ef} and the upper bounds is legitimate ✓.
* Purpose of the mark: it gives m = uP ≥ exp(L/e^{2w^.98}) ≥ A. Also uP ≤ L·exp(O(wL/e^{w^.98})) ≤ exp(L/e^{.5w^.98}).
  So every dyad meeting the range satisfies §5's window ✓.

**§5 (4), minor arcs.**
* Text check of h.txt: Hughes uses M, N′ ≥ x^{1/6} only in Theorem 28 (l.1790), in the Lemma 35 application (l.2156)
  and in Lemma 34 (N′ only, l.2410/2442).
* So lowering the M-floor needs only Lemma 35's error O(AB S² min^{−1/100}) to beat the path costs ✓.
* With min ≥ M ≥ A, log A = L e^{−3w^.98} = exp(w − 3w^.98). Against this:
  * log S ≪ R_*K(J+1)e^{w^.75} = exp(O(w^.86));
  * the boundary counts, derivative bounds and path mass are exp(O(w^.86)) in log;
  * all of these are A^{o(1)} ✓.
* Cubes of side A^{−1/2000} give the interior error A^{−1/100+3/2000+o(1)} and the boundary error A^{−1/2000+o(1)} ✓.
* A^{−1/3000} ≪ U^{−1900R_*} = exp(−O(w e^{w^.86})) ✓. This matches the note.
* The rough β: Z = X^{1/w²} = exp(l^{1−o(1)}) exceeds Hughes's exp(L^{1−κ}) sifting level, so β is Z-sifted ✓.
* m < 2M < Z, so gcd(Dbm, k′) = 1 is automatic for rough k′ ✓.
* The arbitrary-ξ device comes from REGISTER §2 (inherited, not re-derived).

**§5 (5), major arcs.**
* WIDE (7) high moment with ξ arbitrary:
  * j ≈ 2l/log Y;
  * the losses K j log j, jKw, jH′w and log Y are all o(l), since log Y ∈ [e^{w^.7}, e^{w^.75}];
  * so the measure is x^{o(1)} ✓;
  * (4Y)^j ≥ T₀ because Y ≤ x/L^{O(1)} ✓.
* The twisted prime: qd₀′ ≤ L^{O(1)} < p keeps χψ ramified, and GRH gives the N_β sup bound ≤ x^{−.1} ✓.
* Prime-minus-rough, which is the new part:
  * Rankin with η = 1/log Z gives E^{−η} = exp(−.01 l w²/(.05L)) ≈ exp(−.0098w²). The Euler factor is ≪ L^{e}, so
    the tail is ≪ exp(−c w²) ✓.
  * Tail product mean square: the coefficient is ≤ τ(j)²/x. Cauchy with ∑τ^8 ≪ H₀L^{255} gives exp(−c′w²)/(s₀x).
  * The MVT over |t| ≤ 2xTU³ then gives TU³ e^{−c′w²}/s₀, which is negligible ✓.
  * Truncated Perron errors: ∑_{e≤x^.01}(N′/e)^{.75}x^{o(1)}/(LN′) ≪ x^{−.24} ✓, since N′ = x^{1−o(1)}.
  * Principal coefficient: c_Z(φ(d)/d)∏_{r≤Z, r∤d}(1−1/r) = 1 because d ≤ L^{O(1)} < Z ✓. The class/arc projection is
    identical for both terms, so the main terms cancel ✓.
  * The mismatch exp(−c″w²)/(1+|t+τ|) is integrated globally against |M|² ≤ s₀^{−2}, not through the x^{o(1)} measure.
    This is correct and necessary, because x^{o(1)}·e^{−cw²} need not be small ✓.

**§6.**
* C-classes in t = 4suc − u avoid 0 and −ν:
  * c ≡ 0 gives t ≡ −u, and −u ≡ −ν would force s ≡ 0;
  * the F-roots at t = 0 or t = −ν would need 1+64pg s² ≡ 0 or 1+64pg u² ≡ 0, and those primes are excluded ✓.
* W = medium support of n_u, since r ∤ sa ✓.
* Jensen gives Q^mean ≤ E_{C,W} Q(α(C), ξ(C,W)) ≪ xY L^{−5000} ✓.
* The frozen-row local law (W shared exactly, disjoint C-hits off coincidences, O(1/r²) variation) agrees with
  REGISTER §3 ✓. It is correctly labelled as not a proof.

**§7 deduction.**
* The identities: mk = u n_s = 4suc − u, mk + ν = s n_u, and mk ≡ −u mod 4su with k a unit ⇒ u | m and c ∈ ℤ ✓.
* Uniqueness of the factorisation: k Z-rough ⇒ P is the Z-smooth part of n_s. This also makes I_s automatic, and
  likewise I_u. s | h′ is automatic because (a, s) = 1 ✓.
* Allocation: the split tests at m/u go into α_m(C), with e read from C. The tests at a and W go into ξ_a(C,W). The
  u-side count, the giant cofactor and χ(h′/s) go into γ(h′) ✓.
* The twisted split χ(n_s) = χ(m/u)χ(k) and χ(n_u) = χ(a)χ(h′/s) ✓.
* Perron (half-integer endpoints, σ = 1/log x, |τ| ≤ x⁴ ≤ x⁵) keeps α 1-bounded, with error x^{−3} per pair ✓.
* Arithmetic: (x/Y)^{1/2}(xY L^{−1000})^{1/2} = xL^{−500}. The losses are L^{o(1)}, R² ≤ L^{1.25} and x/|V| ≍ S² = L^{1.36}.
  This gives ≪ L^{−100} per pair, and summing over s ≠ u is ≪ L^{−98}, inside the O(L^{−10}) of (H) ✓.

**Size sanity (is the L^{−100} meaningful?).**
* The α-support is products of ~w medium primes. It is dominated by its one or two largest factors (u ≈ 1.6 in
  Dickman terms), so its density in an m-dyad is L^{−o(1)}, not L^{−log w}.
* The trivial size of 𝔼1_Φ E_sE_u is ≈ πa² ≥ L^{−O(1)}.
* So the saving is genuine and (4) is not trivially satisfied ✓.

## 2. Required fixes (by location)

**F1 (§6 (FR), substance/form).** (4) already proves Q^mean ≪ xY L^{−5000}. Hence (FR) ⇔ Q^obs ≪ xY L^{−1000}. The
"centred estimate"/"only an upper bound is needed" wording reads as if (FR) were a fluctuation-only hypothesis. It is
not: it is an absolute bound on a square whose coefficients read the observed register.
* State this equivalence.
* Keep the centring as a *proof strategy* (the raw-edge factor), not as the content of the hypothesis.
* State the quantifiers explicitly: uniform in s ≠ u ∈ 𝒮, in the dyads M ∈ [A, exp(L/e^{.5w^.98})], N′, Y, in the unit
  class mod 4su, in σ ∈ [0,1] and |τ| ≤ x⁵, and over all 1-bounded α_m(C), ξ_a(C,W) and both β. Perron needs
  uniformity in τ.

**F2 (§6/§0, substance: the known obstruction to (FR)).** Record in the note *why* (FR) is not a routine INTERSECT/REGISTER
extension. There are two reasons.
* **(a) Length versus modulus.** α_m(C) must read the full cell profile Φ, i.e. hits at all of M up to
  r_max = exp(L/e^{w^.98}). Lemma 35 pays S² against min-length^{1/100}.
  * For the INTERSECT §5 masked transfer, S includes up to B ≈ 10⁸R_*w mask primes. Then log S ≈ 10⁸ w e^{w^.86}·L e^{−w^.98}.
    This exceeds even the upper bound log M ≤ O(wL e^{−w^.98}) of every admissible dyad, and vastly exceeds
    (1/200)log A = L e^{−3w^.98}/200.
  * Even a single top-range mask prime has log r_max = L e^{−w^.98} > (1/200)log M for all M ≤ exp(200 L e^{−w^.98}).
  * The masked trace transfer therefore fails at **every** dyad used, not just at the INTERSECT floor.
* **(b) Coefficient dependence.** The m-coefficient depends on the observations. INTERSECT §5 "Limit" and REGISTER §1
  explicitly exclude this (only an edge function F(a; observations) is allowed).

Thus (FR) is a new hypothesis of the same nature as the gap §4 identified. §0 should read "§§5–7 reduce (H) to (FR),
which is open; its INTERSECT/REGISTER route is blocked by (a) and (b)". Do not write "supply (H) subject to (FR)".
Later INTERSECT commits (`d08044a7f`, `22980de09`, "star lemma … SIDESTEP (FR)") apparently target this. They are **not**
reviewed here and must not be cited as closing (FR) until reviewed.

**F3 (§0 Scope/Label).**
* Scope: "No claim of a third decrease without (H)" should become "without (FR) (equivalently, here, (H))".
* Label: split §6 into the PROVED part (Q^mean bound, local law as heuristic) and the hypothesis (FR).
* "§§1–3 PROVED": (1) and (B) remain CONDITIONAL on (H). This was already required by `REVIEW_SIDESTEP_OPUS.md` fix 2 and
  is still not done at `c8f7eced4`.

**F4 (§4 last paragraph).** It still says the centred second moment (H) is "the missing assertion". Update it to point
to (FR), and add a sentence that §4's bullets 1–3 are exactly obstructions (a) and (b) of F2.

**F5 (§5, strength statement and falsifier).** Add one paragraph that makes the strength of (4) explicit.
* The minor arcs hold for **arbitrary** bounded rough β, so all cancellation in (4) comes from the GRH major arcs.
* With γ = 1_{h′ prime} and α = ξ = 1, Cauchy and (4) give an asymptotic (error xL^{−2500}) for the prime pairs (h′, (ah′−ν)/m).
  This is averaged over a ∈ 𝒜_Y and m ∼ M with M as small as A = x^{o(1)}. In particular P⁺(ah′−ν) ≥ (ah′)^{1−o(1)} holds
  for a ≫ L^{−O(1)} proportion of such pairs.
* This is the type of Hughes Theorem 12 (p.258 of h.txt: an HL prime-pair count on average over a ∈ A_T, which Hughes
  himself calls "a strong statement"), now with an extra very short Type II factor. It is therefore no new parity
  violation beyond Hughes, but it is load-bearing on his unrefereed minor-arc analysis at much shorter M than he uses.
* Hughes's Prop. 4 (a uniform parity obstruction when f is free on primes) is avoided only because the u-side band
  structure is imposed in M_{uf}. Say so.
* Sanity falsifier, satisfied: (4) fails for β = Λ_Z alone (major-arc main term) and for χP₁ at odd-square p (principal χ).
  Record both.

**F6 (§5, minor).** For the multiples k = ej, the endpoints of I/e are not half-integers. Each costs O(1) per e, which
is ≪ x^{.01}c_Z/(LN′) after summing, i.e. negligible. Say so, or move the endpoints as in SIEVE §2.1. Also state the
height used (≤ x⁹ covers |t+τ| ≤ x⁵ + 2xTU³) and that the tail MVT uses length 2xTU³ + 4x.

**F7 (pins).**
* SIDESTEP cites WIDE `643c46606`, REGISTER `bb6b9af85` cites WIDE `a772426e7`, and WIDE was amended later at `eab23f878`
  ("correct tangent margin").
* Pin one WIDE commit, and state that §§2, 7 used here are unchanged at it. I did not check that.

**F8 (§1, cosmetic).** Give the miss probability exp(−(1+o(1))w^.98) and the M-mass w − w^.98 − O(log w) explicitly.
Also mark the note's ".4168" as "margin .0119 after the .07 loss", as the earlier review asked.

## 3. Debate points considered and rejected as flaws

* **Can α_m(C)·ξ_a(C,W) read β and so falsify (FR) outright?**
  * C reveals k mod r only for medium r | c. Their product is ≤ p^{o(1)} ≪ N′, so k is never determined.
  * W fixes only the medium support of h′. W-classes contain ≫ |𝒜_Y| values of h′, so adaptive per-class ξ gains only a
    factor 1 + O(|𝒜_Y|/class size) in a random model.
  * Both β are orthogonal to residue information at r < Z: prime and rough have the same local law, and χ has conductor p.
  * I found no counterexample. (FR) is plausible as a conjecture.
* **Is the diagonal a = b in Q^obs (C = C′, unlike the synthetic draw) a problem?** No. It is smaller than xYδ² by
  |𝒜_Y| ≫ L^{1000}.
* **Do mask primes dividing m (t ≡ 0 there) bias the comparison?** Only through variation ∑_{r|m} 3/r ≤ 3wL^{−C}, which is
  negligible.

## 4. Coverage and what was not checked

* **Checked by hand:** everything in §1 above, plus the text locations of the x^{1/6} hypotheses and of Theorem 12/Prop. 4
  in h.txt.
* **Not checked:**
  * Hughes pp. 30–36 minor-arc internals, WIDE §2.2 counts, REGISTER §2 arbitrary ξ and CORREL §2.2 (all inherited);
  * §§2–3 beyond the a_e change (covered by earlier reviews);
  * the later INTERSECT star-lemma commits;
  * the truth of (FR).
* No computation was needed or run: the commit has no scripts or data, and per instruction no simulations. No Lean.
