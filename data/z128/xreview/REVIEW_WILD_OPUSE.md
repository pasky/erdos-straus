# Hostile cross-lab review of z128 WILD (`notes/z128/WILD.md` at 7c91ca0e9)

Reviewer: Claude Opus (Pi side agent z128-rwilde), independent of the author (Astra). Read via
`git show 7c91ca0e9:notes/z128/WILD.md`. The 752b47eba..7c91ca0e9 diff touches only this note: there are no scripts or
data to replay. Cited inputs read: z93 `GLUE.md` §§9–12, z86 `WILD.md` §2, `Z68_SIGN.md` Lemma 1, `ZAREMBA_TRANSFER.md`
§2, z84 `LIT_SCOUT.md` §2, and the current `STATUS.md` §1B row.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deduction (§3 → §4 → join) or in the
unconditional §5 variant. All numerical margins check out, though several are thin (about 2·10⁻⁴ in base-q exponent).
The required fixes concern labels, scope and form. **No CLAIMED proof of ES. No major flaw.**
**Triage:** RECORD, scoped to the q-form of the repository constant (165/(4π²) → 6·6.659/π² ≈ 39.95/π²). It is not a
published record, so this one cross-lab review meets the AGENTS §3 gate for §§1 and 3–5, once the R-fixes are made.
§2, the new concentration lemma, is spot-checked only (coverage below).

## 1. What the note claims, restated

Take p≡1 (4) prime and q an odd prime with (q/p)=−1. Let λ(p) be the least HJ length of p/A over A with χ(A)=−1. Then
λ(p) ≤ (6·6.659/π²+o(1)) log q log₂ q as q→∞, uniformly in p:
- **(a)** relative to Dirichlet GRH, used only for real characters of conductor q^{O(1)}, for every such q;
- **(b)** without GRH, when q ≥ (log p)^17 (§5).

The construction is as follows:
- The modulus X=qu (u≈q^2.77) is a negative wing, separated at q^.95 by the primes z, D of §4.
- The modulus Y=rv (v≈q^2.8285, r≈q^.06) is a positive wing, separated at q^.1195 by the screening prime r of §3.
- The X-wing is cheap for a *positive fraction* of the pairs (§1 = GLUE §9.1 with list length V ≥ X^{.75+η}, by Markov).
- The Y-wing is cheap for *all but εU* of the u (§2 concentration lemma, which needs U ≥ Y^.955 and Y squarefree with a
  small prime reciprocal sum).
- Counting then yields one pair that is good on both sides, glued as in z86 WILD §2.

## 2. Line-by-line checks (what I verified, and how)

### 2.1 Scales and margins (§§3–4, eq. (5)): all hold, replayed numerically (appendix)

| constraint | requirement | value in the note | margin (log_q) |
|---|---|---|---|
| §1 at X: list V ≥ X^{.75+η} | 2.8285 > .75·3.77 = 2.8275 | ✓ | .0010 (η≈2.7·10⁻⁴) |
| §1 separation at X: q^.95 ≥ (X/V)X^ξ | .95 > 3.77−2.8285 = .9415 | ✓ | .0085 (ξ≤.00225) |
| §2 at Y: U ≥ Y^.955 | 2.77 ≥ .955·2.889 = 2.759 | ✓ | .011 |
| (7) ⇒ (1) at Y: S ≥ (Y/U)Y^ξ, ξ=.0001 | .1195 > .119+.000289 | ✓ | .00021 |
| common multiplier: √S < r | .05975 < .060 | ✓ | .00025 |
| slope uniqueness mod v: 2S² < v | .239 < 2.8285 | ✓ | large |
| slope uniqueness mod qz: 2q^1.9 < qz | 1.9 < 1.97 | ✓ | |
| D-cancellation: D > √(q^.95) | .51 > .475 | ✓ | |
| gluing: p > 2XY; mixed prefix: p > 2(q³)² | p ≥ q^{6.659+δ} (otherwise ABH at p) | ✓ | |
| mixed-prefix transfer coefficient | 2C·3 = 6C < 6.659C | ✓ | |
| total | 3.77 + 2.889 = 6.659; 6·6.659 = 39.954 < 40 < 41.25 = 165/4 | ✓ | |

The sign chain gives χ(X) = χ(q)χ(u) = −1 and χ(Y) = χ(r)χ(v) = +1. With XA ≡ Y (mod p) (Z68_SIGN Lemma 1(ii)–(iii)) this
gives χ(A) = −1 ✓. I checked the joining identity numerically on 3000 random instances: continuant = p, XA≡Y, sign
multiplicative, length additive. The coprimality (X,Y)=1 follows from (u,qr)=1, q∤v and (v,X)=1 ✓.

### 2.2 §3 screening lemma: correct

- **Slope uniqueness.** Two violating pairs have a cross determinant of absolute value ≤ |c||l′|+|c′||l| ≤ 2S² < v. All
  violations mod v are therefore proportional ✓.
- **Reduction to (8).** A common multiplier μ has μ² ≤ |cl| ≤ S, so |μ| ≤ √S < r and the violation descends to
  qA≡pB (mod r). Reducedness forces r∤AB ✓.
- **Heavy slopes.** Impose (qAB/r)=−1 and χ(r)=+1. Then (p/r) = (r/p) = +1, and (qA/r) = (pB/r) gives (qAB/r) = +1, a
  contradiction ✓. I replayed this chain on random instances; the test is weak, with only 46 qualifying draws, but the
  chain is a two-line hand check.
- **Consistency of the prescribed signs.** q∤A_iB_i (|A_iB_i| ≤ S < q), so every product of an odd number of the
  (qA_iB_i/·) has odd q-valuation and is not a square. The prescription −1 on each is consistent ✓.
- **GRH form.** The modulus is ≤ (4q^{1.12})^{1/τ} = q^{O_τ(1)}. The error √x log²(modulus·x) is negligible at
  x = q^{.06} ✓. The band (q^.060, q^.0605) has fixed positive Mertens mass ≈ .0083 ✓.
- **χ(r)=+1** comes from (6), not GRH, as the note says ✓.
- **Light slopes.** If the (8)-satisfying light weight W_r exceeds 2τ, then the off-diagonal sum exceeds W_r(W_r−τ) > 2τ².
  Two distinct slopes share only primes r dividing a nonzero |AB′−A′B| ≤ 2q^.239, so at most 3 primes r > q^.06. The
  total over r is therefore O(1), and only O_τ(1) primes are bad ✓.

### 2.3 §4 separation at X and the joining count: correct

- **Sign of the slope.** At z, a violation mod qz gives one slope, and rA ≡ pB (mod q) (q∤μ since |μ| ≤ q^.475). Hence
  (rAB/q) = (p/q) = (q/p) = −1 ✓ (replayed on 4000 instances). The character is nonprincipal with conductor
  ≤ 4q^{1.011} ✓.
- **Choice of D.** At D, (rAB/D)=−1 and χ(D)=+1 contradict rA≡pB (mod D) via (p/D) = (D/p) ✓.
- **Supply of u.** u = zDw gives ≫U values (zD ≤ q^1.51) with bounded multiplicity. Dropping negative u (o(U) by the prefix
  assertion, U < q³), multiples of q or r, and small φ(X)/X costs o(U) or a constant fraction ✓.
- **Order of constants.** ε → c₀ (Markov fraction × lower bound for φ(X)/X, independent of B and r) → τ, the accuracy ε′,
  ξ → κ → B → r → S_r. This order is consistent; there is no circularity. The construction of S_r depends on r, and r
  depends only on V₀ ✓.
- **Bookkeeping.** At most c₀|V₀|/2 rows are lost, each holding ≤ U/2 pairs, so < c₀U|V₀|/4 pairs. The lemma removes
  < c₀U/8 per row. A pair survives (> 5c₀U|V₀|/8) ✓.
- **Squarefree / reciprocal-sum discards.** The relative cost is O(log B / B) and O(log B/(κB)) against
  |V₀| ≍ V/log B ✓. Also 1/r = o(1) and r∤v ✓.
- **(10) at X.** The list variable is v, with g = p/r, so −v/g = −Y/p ✓.
- **(11) at Y.** g = p/q, so −u/g = −X/p ✓.
- **Inversion.** It preserves L (checked numerically) ✓.
- **Middle letter.** It is ≥ 2 because p > 2XY ✓.

### 2.4 §5, the unconditional version for q ≥ (log p)^17: correct

- **Nonvanishing.** pB−qA ≠ 0 and pB−rA ≠ 0, since |qA|, |rA| < p.
- **Excluded mass at r.** The number of prime divisors > q^.06 is ≤ log(2pS)/(.06 log q) ≪ q^{1/17}/log q. Their
  reciprocal mass is ≪_τ q^{1/17−.06}/log q → 0 ✓ (1/17 = .0588 < .06; any exponent > 16.67 works).
- **Excluded mass at D.** The same estimate with exponent .51 has an enormous margin ✓.
- **No other GRH use.** (6) and §2 are unconditional ✓.

### 2.5 §1 variant of GLUE §9.1: correct at the level checked

- **Long lines.** With threshold (m/U)m^ξ in place of N^{1/3}, the long-line bound becomes J ≪ √(Um/((m/U)m^ξ)) = U m^{−ξ/2}
  ✓. This is the same substitution GLUE §10 already made, with threshold q^1.01.
- **Large k.** The large-k Weil–Estermann total is m^{.75+o(1)} < U ✓.
- **(2) for arbitrary k-subsets** with K ≤ m^.9 < m^.955. This is legitimate *because* the per-k lattice count is used
  for all k there: the per-k error is τ(m)(1+J_k), summed to ≤ m^{.9+o(1)} + O(U m^{−.01}). The large-k interval
  completion is not needed, and indeed could not handle arbitrary subsets ✓.
- **Determinant.** For (k,m)>1 the lattice ku≡gl (mod m) still has determinant m (g is a unit). The "without primitivity"
  count is therefore uniform ✓.

### 2.6 §2 concentration lemma: skeleton and all exponents checked, not every detail

- **Lower bound plus mean.** Lower-in-probability bound for the even sum + upper mean ≤ C+o(1) ⇒ concentration. This
  argument is correct (bound E(Z−C)₊).
- **Exponent bookkeeping is right:**
  - (4) for K ≤ m^.61: max(K^{1.5}, L K^{.5})·√|h| peaks at K = m^.119 at m^.9407 < m^.942.
  - (4) for K > m^.61: J^{−1/2} = m^{−.053}, (m^.5/K)^{1/2} < m^{−.055} and partial summation m^.0013 give m^.9483 <
    m^.952. The j=0 term is ≤ m^{.8826}. Shift range lJ ≤ m^.496 ≪ K.
  - Erdős–Turán with m^.0003 modes gives discrepancy ≤ U m^{−.0003}.
  - Blocks b < 2·10⁻⁵ give ≤ m^{.00004} cylinders.
  - The two ends need m^{.24+.5}/U = o(1) (reverse end) and m^.24/c = o(1) (c ≥ m^.26).
- **Identities replayed numerically:**
  - the angle identity k_prev ≡ ±m l⁻¹ (mod k), with (k,l)=(l,m)=1 and kl ≤ m (16 892 convergents);
  - inverse reciprocity l̄/k + k̄/l ≡ 1/(kl) (mod 1);
  - |HJ length − even-index digit sum| ≤ 1;
  - invariance of HJ length under inversion (20 000 cases).
- **Disjointness.** Adjacent middle blocks read disjoint digits: the lower end of block t is ≥ m^{t−b+η/2}/(2J₀) >
  m^{t−b} ✓. Testing both parities covers the unknown reversal parity ✓.
- **Not checked line by line:** the §2.1 forward-end resonance case (c < m^.26: the continuous-perturbation transfer, the
  overshoot/jump transfer and the appended block); the ψ-mixing variance claim; the t > b/2 reversal bracketing. These
  are plausible and standard in shape, but this is the densest and least verifiable paragraph of the note. See
  recommendation S1.

## 3. Required fixes (by location)

- **R1 (§0 Label).** Split the label. (b) q ≥ (log p)^17, §5: PROVED rel. ABH Thms 1, 6 + Barkan–Hickerson (incl. ABH
  at p in §3), Mertens, Weil–Estermann, rational-function Weil, Erdős–Turán, reciprocity, the metrical CF facts of §2
  (Lévy, ψ-mixing), Dirichlet approximation, z86 WILD §2, **Z68_SIGN Lemma 1** (sign of the glued word; currently not
  listed) and GLUE §§9–10, **without GRH**. (a) arbitrary q: additionally rel. Dirichlet GRH in the repository's usual
  wording ("Lean-checked, unrefereed; deduction not formalized", LIT_SCOUT §2). As written, one "PROVED relative to
  Dirichlet GRH" heads a list that also covers the unconditional §5.
- **R2 (§0 Scope).** State where each version actually improves the repository:
  - (b) beats GLUE (21) for (log p)^17 ≤ q. For q > p^{0.0398} the p-only bound (11), 21/(8π²√e) ≈ 1.592/π², is already
    smaller.
  - (a) beats the GRH p-only bound (12) only for q ≤ (log p)^{0.5256+o(1)}.
  The note gestures at this in §5's last sentence. It belongs in Scope so that STATUS readers are not misled.
- **R3 (§0 Review / STATUS delta).** Update Review with this file. In the STATUS delta, mark "cross-review owed" until
  R1–R2 are made. Give the two regimes with their own labels, and say that 40/π² rounds 6·6.659/π² = 39.954/π².
- **R4 (§3 or §0).** Display the theorem with quantifiers: o(1) uniform in p as q→∞; the hypothesis q ≥ (log p)^17 for
  (b); p≡1 (4). Everything is currently only implicit in the contradiction setup of §3.

## 4. Recommendations (not required)

- **S1 (§2.1).** Turn the forward-end paragraph (from "For the forward end" to "This establishes the endpoint lower
  bounds") into a separately stated Endpoint Lemma with explicit hypotheses. Given its novelty, a second focused
  hostile pass on §2 alone is advisable before any external use.
- **S2 (§2.3).** State the quantifier order explicitly: ε → b, η → J₀ → κ. The number of blocks (> 38 000) times the
  (k,m)>1 cost O(κ log J₀) must be small, which is why κ is chosen last.
- **S3 (optimisation, unchecked beyond the four binding inequalities).** The binding inequalities are 1+x ≤ (4/3)y,
  x ≥ .955(ρ+y) and ρ > y−x. They allow x ≈ 2.7416, y ≈ 2.8062, ρ ≈ .0646, total ≈ 6.612 (coefficient ≈ 39.67/π²)
  instead of 6.659. This is not an error; mention it only if the parameters are revisited.
- **S4.** The F2 screen line ("five-slot decoder … uses 4") is unexplained in this note; point to its source.

## 5. Falsifier and scope screens

- F1–F4 are consistent: no claim at odd squares, at numerator 8, at composites or at restricted primes.
- The "Gap to ordinary ES" paragraph is accurate. Length three at this cut needs X′=Y′=1, i.e. X | p+Y and Y | p+X,
  which nothing here supplies.
- The result is an improvement of an O(log q log₂ q) constant only. There is no λ ≤ 3, no ES and no order improvement.

## 6. Coverage

- **Checked:** §0 text and label; §1 in full (against GLUE §9.1/§10); §3 in full; §4 in full; §5 in full; every
  numerical exponent in §§1–5; the cited inputs GLUE §§9–11, z86 WILD §2, Z68_SIGN Lemma 1 and the LIT_SCOUT §2 wording.
- **Spot-checked:** §2.2 (all estimates hand-checked; the Weil/CRT pole-distinctness argument is accepted) and §2.3.
- **Not checked:** the §2.1 details listed in 2.6; the ABH/Barkan–Hickerson statements themselves (taken as cited in
  ZAREMBA_TRANSFER); priority (none claimed).

## Appendix: replay

Script: `replay.py`. It ran in a `mktemp -d` scratch directory with `uv run --offline --no-project`, `ulimit -v 2e6` and
timeout 90 s, in under 10 s on one process. It checks:
- the exponent margins of §2.1 of this review;
- 3000 random gluings (continuant, XA≡Y, sign, length);
- 20 000 HJ-length vs even-index-sum and inversion cases;
- 16 892 angle-identity cases;
- 20 000 inverse-reciprocity cases;
- the screening sign chain (46 qualifying draws);
- the D-step sign (4002 cases).

All checks passed with 0 failures. The script is not committed, since only this file is in scope; it is reproducible
from the checks described above.
