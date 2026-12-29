# Hostile cross-lab review of z128 WILD (Opus, reviewer C)

Object: `notes/z128/WILD.md` at 7c91ca0e9. The lane diff 752b47eba..7c91ca0e9 touches only that note (161 lines, two commits:
627563e34 and 7c91ca0e9). There are no scripts or data to replay. Context read: `notes/z93/GLUE.md` §§9–12,
`notes/z86/WILD.md` §2, `ZAREMBA_TRANSFER.md` (ABH Thms 1, 6), `DEDEKIND_ES.md` §4, `notes/z84/LIT_SCOUT.md` §2, and the
`STATUS.md` §1B row.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. The §§3–5 deductions (screening, the choice of
signs and of r, resonance avoidance, the join and the GRH-free variant) check line by line. §2 (the concentration lemma)
holds at the level of detail I could check. Its endpoint lower bounds in §2.1 are very compressed (coverage below). The
fixes are about labels and form. No CLAIMED proof of ES. Nothing here is a major flaw.

**Triage: RECORD (repository comparison only).** At p≡1 (4), λ(p) ≤ (6·6.659/π²+o(1)) log q log₂ q ≤ (40/π²) log q log₂ q.
* For q ≥ (log p)^17 this holds unconditionally, relative to ABH, Weil, Mertens and the metrical CF facts.
* For all q it holds relative to Dirichlet GRH.
* It improves GLUE §11's 165/(4π²) = 41.25/π² by about 3.1%. The improvement is in the constant, not the order of growth.
* It is not a step towards length three or towards ES.

## 1. Architecture (as I reconstruct it)

| piece | GLUE §11 | z128 WILD |
|---|---|---|
| X-wing | X=qu, u≈q^{2.9375}, list Y≤q^{2.9375} must cross 3/4 (Katz–Deligne) | X=qu, u≈q^{2.77}, list v≈q^{2.8285}=X^{.75027}: plain 3/4, GLUE §9.1 suffices |
| Y-wing | Y≤U, so the u-list covers all units: ABH directly | Y=rv≈q^{2.889}>U. The u-list is a short list of length Y^{.9588}, so it needs the new **concentration** lemma §2 and separation (7) at modulus Y |
| separation at Y | — | one prime r≈q^{.06} chosen to kill the resonant slope: needs r>√S, S≈Y/U |
| total | 3.9375+2.9375=6.875 | 3.77+2.889=6.659 |

The conceptual step is real. The second wing must work on an already-selected positive fraction of the first wing's
pairs. A Markov positive fraction (all GLUE §9.1 gives) would not intersect. Concentration (almost all u) does. Using
√S instead of S in the r price is what makes the bookkeeping profitable. The note says both of these honestly.

## 2. §§3–5 line by line (priority)

**(5), the exponents.** I replayed them (script in §6).
* V/X = 2.8285/3.77 = .75027 > .75, so η≈2.7·10⁻⁴.
* U/Y = 2.77/2.889 = .9588 ≥ .955.
* Y/U ≤ q^{.119}, against S = q^{.1195}, leaves ξ room 1.7·10⁻⁴. The note's ξ=.0001 fits.
* √S = q^{.05975} < q^{.060} < r.
* 2S² = q^{.239} ≪ v.
* (9): q^{.95} against X/V = q^{.9415} leaves ξ room 2.25·10⁻³.
* qz > q^{1.97} > 2q^{1.90}.
* D > q^{.51} > q^{.475}.
* The w-room for u = zDw is q^{1.26}.
* p > 2XY needs p > 2q^{6.659}, which the ABH reduction at p ≥ q^{6.659+δ} provides.

All are correct, with thin but positive margins.

**(6), prefix positivity.** A mixed prefix J ≤ q³ gives 2C·W(J) ≤ 6C·W(q) < 6.659C·W(q). The gluing condition p > 2J² holds
(p > q^{6.659}). The Cauchy w(n) argument with U/s ≥ q^{1.5} is as in GLUE §9.3. ✓.

**The GRH elementary form.**
* The characters (qAB/·) have conductor dividing 4q|AB| ≤ 4q^{1.239}, which is polynomial.
* Primes in a band q^{.06}–q^{.0605} sit far below the conductor. Under GRH the twisted ψ(x,ψ) ≪ √x log²(q^A x) still
  gives relative error q^{−.03}log²q, so the band count is valid. ✓.
* The main term is 2^{−k} times the band mass, with k ≤ 1/τ. This is fixed and positive. ✓.
* The constraint χ(r)=+1 is **not** imposed by a character of conductor p. It comes from (6) as an o(1) deletion. This is
  correct, and it is necessary, because p is not polynomial in q. ✓.

**Screening lemma.**
* *Unique slope mod v.* The cross determinant is ≤ 2S² < v. ✓ (I checked this by brute force, §6.)
* *A violation mod rv gives (8).* Write c = mA, l = mB. From m²|AB| ≤ S we get |m| ≤ √S < r, so m cancels. ✓.
* *Heavy slopes and the sign.* Suppose (qAB/r) = −1 and (p/r) = (r/p) = +1, using p≡1 (4). Then pB ≡ qA mod r would give
  pB² ≡ qAB, so (qAB/r) = +1, a contradiction. ✓ (random check, 6192 cases, 0 violations). Here AB is a unit mod r because
  (A,B) = 1 and r ∤ p.
* *Consistency.* For q ∤ AB we have |A|,|B| ≤ S < q. A subproduct ∏(qA_iB_i)·p^e is a square only for an even number of
  factors, because of the odd q-valuation. So the sign tuple, together with χ=+1, is consistent. ✓.
* *Light slopes.* The bound ∑w(∑w−τ) > 2τ² is checked. ✓ (random check, 0 violations).
* *The pair-to-r multiplicity.* It is at most log(2S²)/log(q^{.06}) < 4. So the number of bad r is ≤ 4/(2τ²) = O_τ(1). ✓.
* *The r|v loss* is o(1). ✓.

**§4, the construction (9).**
* Mod q we get rA ≡ pB. Then (rAB/q) = (p/q) = (q/p) = −1 ✓ (20000 random cases, 0 violations). So rAB is not a square,
  and (rAB/·) is nonprincipal with conductor ≤ 4q^{1.011}. ✓.
* The D-contradiction mirrors §3. ✓.
* The sign χ(u)=+1 is obtained by deletion, since the negative u ≤ U number o(U) in total. The note does not need χ(z)=+1.
* The bounded-multiplicity and φ(X)/X steps are as in GLUE §10. ✓.

**§4, the ordering of constants.** This is the main place where the proof could fail. I checked it.
* The order is ε → c₀ (the Markov fraction ε/(C+ε), times the φ(X)/X floor, times the density of the u-set; independent of
  B and r) → τ (2τ < c₀/8) → the lemma accuracy < min(ε, c₀/8) → κ → B (the nonsquarefree and reciprocal-tail losses are
  O(1/(κB))) → V₀ → r (from the screening lemma on V₀) → the u-set(r) → the pairs.
* Losses: at most c₀/2 of the rows, so at least c₀U|V₀|/2 pairs survive. Lemma (3) then removes at most c₀U|V₀|/8. A pair
  survives. ✓.
* The sign: χ(A) = χ(q)χ(u)χ(r)χ(v) = −1. The join uses `XA≡Y`, with no χ(−1) factor. ✓.
* Inversion L(X/a) = L(X/a⁻¹). ✓.

**§5, without GRH.**
* |pB−qA| > 0 for large p, and it has at most log p/(.06 log q) prime factors in the r-band.
* Their reciprocal mass is at most q^{1/17−.06+o(1)} = q^{−.0012+o(1)} → 0. ✓. The exponent 17 is just above 1/.06 = 16.67,
  and the binding constraint is r (the D-band needs only (log p)^{1/.51}).
* The light-slope argument uses no characters. ✓.
* So the range q ≥ (log p)^17 is genuinely GRH-free (relative to the other inputs).

**An optional simplification (not required).** The D-supply in §4 does not need GRH. GLUE §10's lower-linear-sieve
supply (20) gives D ∈ [q^{1.2}, q^{1.3}] above the conductor 4|rAB| ≤ 4q^{1.011}. Then zD ≤ q^{2.29} < U, and D ∤ m still
holds because D > q^{.51} > |m|. So GRH is used only for the heavy-slope r-signs.

## 3. §§1–2 (secondary priority)

**§1 variants.**
* The J bound √(Um/((m/U)m^ξ)) = U m^{−ξ/2}. ✓.
* The F-restriction via g/d loses a factor d² in (1). That is fixed and is absorbed by shrinking ξ. ✓.
* For (2), the small-k lattice count alone is valid for all K ≤ m^{.9}, since Kτ(m) = o(U m^{−γ}) when U ≥ m^{.955}. That
  is why arbitrary k-subsets are allowed. The "large-k split at m^{.75}" sentence refers only to the first-moment claim. It
  reads as if it applied to (2); see fix F5.

**§2.2, the angular estimate (4).** I recomputed every exponent.
* K ≤ m^{.61}: m^{1−.0595+.00015} = m^{.9407} ≤ m^{.942}. ✓.
* K > m^{.61}:
  * the shift range m^{.496} = o(K) ✓;
  * the j=0 term K|h| + L² ≤ m^{.8813} ✓;
  * the Cauchy term J^{−1/2} = m^{−.053} and (m^{.5}/K)^{1/2} ≤ m^{−.055} ✓;
  * the total m^{.9483} < m^{.952} ✓.
* The inverse-reciprocity identity checks (20000 random cases, 0 failures).
* The two-pole correlation sums: at primes P = 101, 211, 307, the maximum of |∑|/√P is 2.31–2.48 over 300 random
  (α, β, shift). This is consistent with the O(√P) Weil bound for two simple poles plus a linear phase.
* (j,m)^{1/4} is absorbed by divisor summation. ✓.

**§2.3.**
* The angle identity k_prev ≡ ±m l⁻¹ mod k, and also kl ≤ m, (k,l) = (l,m) = 1 when (k,m) = 1: checked on 17458
  convergents with 0 failures.
* The miss count O(1/J₀) comes from (2) with T ≍ H/K. ✓.
* The shared-factor cost ∑_{r|m}1/r → 0 is where κ enters. ✓.
* Erdős–Turán: U m^{−.0003} + m^{.952} against cylinder counts m^{2b} ≤ m^{.00004}. ✓.
* The blocks are disjoint, via the continuant product identity. ✓.
* The fixed b and variance o(W²) argument works (slow but valid).
* The "lower bound in probability + mean ≤ C ⇒ concentration" step is correct. ✓.
* ABH Thms 1 and 6, with Barkan–Hickerson, give **two-sided** concentration of the total and alternating sums, hence of
  both parity sums. This is what the t > b/2 subtraction in §2.1 needs. ✓.

**§2.1, the endpoints: sketch-level check only.**
* *Forward end, c ≥ m^{.26}.* The grid argument holds: within a block the drift is ≤ 1/U ≤ the spacing 1/c, and the error is
  m^{.24}/c.
* *Forward end, c < m^{.26}.* I checked the mechanism:
  * (−c, l) satisfies (1), so c|l| ≥ R m^ξ;
  * hence w ≥ m^ξ/c², so the interval of x is wider than the grid rational's own big-digit cylinder;
  * non-reduced grid points with gcd e < m^{ξ/2} are harmless, and larger gcds are rare.
* *Not checked to referee standard.* These pieces: the "add the next segment" construction when s < .12, the
  jump-at-crossing transfer, and the bracketing for t > b/2 with the terminal adjustment. I found no error. They are
  written as a single dense paragraph, and an external referee would ask for them as a lemma with a proof.

## 4. Form, labels and scope

The fixes are tagged F1–F6. Required: F1–F4. Recommended: F5–F6.

* **F1 (§0 Label, required).** Split the label:
  * "PROVED rel. [ABH Thms 1, 6, Barkan–Hickerson, Weil–Estermann, rational-function Weil, Erdős–Turán, Lévy and ψ-mixing
    (Iosifescu–Kraaikamp), Mertens, reciprocity, GLUE §9.1/§9.3, z86 WILD §2] for q ≥ (log p)^17;"
  * "for arbitrary q, additionally rel. Dirichlet GRH."

  As written, the Label line names only the GRH-relative version, while the Result line claims a GRH-free range.
* **F2 (§0 Label, required).** Add "deduction not formalized" after "Lean-checked", matching `STATUS.md` §1B and GLUE. As
  written, "Lean-checked" could be read as applying to this result.
* **F3 (§0 STATUS delta, required).** Proposed wording:

  > uniformly as q→∞, `λ(p)≤(40/π²) log q log₂ q` for `q≥(log p)^17` (rel. ABH, Weil, Mertens, metrical CF; z128
  > `notes/z128/WILD.md` §§1–5), and for all q rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized).

  Cite the full path, because `notes/z86/WILD.md` has the same basename.
* **F4 (§0 Review/Triage, required).** Record this review. Change "RECORD (review owed)" according to the gate.
* **F5 (§1, recommended).** Say explicitly that (2) is proved by the small-k lattice count alone for all K ≤ m^{.9}. The
  m^{.75} split belongs only to the mean statement.
* **F6 (§4 "Gap to ordinary ES", recommended).** Make the length-three remark precise.
  * The ES criterion of `DEDEKIND_ES.md` §4.2 needs `r(p/A)=3` **with 4|A**, or the boundary case.
  * "With the opposite signs" is ambiguous.
  * The construction controls χ(A) but not A mod 4.
* **Optional.** Note the GRH-free D-supply of §2 above. Note too that the exponents are not optimized: the stated
  constraints alone allow a total of about 6.615. This is not a claim of mine, since other hidden constraints may bind.

The falsifier screens F1–F4 in the note are adequate, since nothing is claimed at length three or for composites.
I checked priority only against the repository. The scope sentence "No improvement of its p-only bounds" is correct.

## 5. Coverage

**Checked:**
* §§3–5 entirely, by hand, with the algebra replayed numerically;
* the §2.2 exponents and identities;
* the §2.3 bookkeeping;
* the §1 variants;
* the §2.1 c ≥ m^{.26} case, and the mechanism of the c < m^{.26} case.

**Not checked:**
* the precise statements of ABH and Iosifescu–Kraaikamp beyond the `ZAREMBA_TRANSFER.md` summary;
* the variance claim for ψ-mixing truncated digits (accepted as standard);
* the §2.1 s < .12 continuation and the t > b/2 bracketing, in full detail;
* the GLUE §9.1 large-k proof, which was taken from prior reviews.

No Lean. No large computations.

## 6. Replay

The script ran in a fresh `mktemp -d` scratch directory (`/tmp/wildrev.QB7W/chk.py`) under `uv run --offline --no-project`,
with `ulimit -v 2000000` and a timeout of 85 s. It ran in under 60 s in one process.

What it checked:
* the exponent table of §2 above;
* the random algebra checks of §3 and §4: (qAB/r)=−1 together with (p/r)=1 forbids pB≡qA mod r; rA≡pB mod q forces
  (rAB/q)=−1 at q a nonresidue, p≡1 (4);
* the light-weight inequality;
* the convergent angle identity;
* inverse reciprocity;
* the two-pole correlation sum ratios;
* uniqueness of the short slope mod v > 2S².

Every check passed. The outputs are quoted inline above.
