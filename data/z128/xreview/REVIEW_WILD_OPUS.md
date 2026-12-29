# Hostile cross-lab review of z128 WILD (Opus, Claude lab) — reviewed at 7c91ca0e9

Object: `notes/z128/WILD.md` at 7c91ca0e9 (commits 627563e34, 7c91ca0e9; `git diff 752b47eba..7c91ca0e9` touches **only** this
note: no lane scripts or data exist). Author: Astra (GPT lab). Reviewer: Claude Opus, independent; no contact with author.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in the main deduction (§§3–5) or in the parts of the concentration
lemma (§2) checked line by line. The required fixes are about the label, the scope and the STATUS wording. The §2.1
forward-end argument is correct in outline but too compressed to check fully (W1 below). **No CLAIMED proof of ES, no
major flaw.** Triage: **RECORD** (repository comparison, explicit q-uniform coefficient 165/4 = 41.25 → 6·6.659 = 39.954
in units of `W(q)/π²`, a 3.1% gain in a constant, not in order). This review is the one cross-lab review the §3 gate
requires.

## 1. What the note proves and how (reconstructed)

Contradiction along `p≡1 (4)` and odd prime nonresidues q→∞, assuming `λ(p) > (6.659C+margin)W(q)` (`C=6/π²`,
`W=log·log log`). ABH at p reduces to `p ≥ q^{6.659+δ}`. The two glued wings are `X=qu` (u≈q^2.77, negative sign) and
`Y=rv` (v≈q^2.8285, r≈q^.06 prime, positive sign).
* **First wing (X side):** this uses the GLUE §9.1 sharp first moment on the v-list (length `V ≥ X^{.75+}` needs
  `2.8285 > .75·3.77`). It supplies a positive fraction `c₀` of cheap pairs. Separation (9) `q^.95 > X/V = q^.9415` comes from
  the GLUE §10 construction `u=zDw` with an auxiliary prime D.
* **Second wing (Y side):** this needs **concentration** (all but εU of the u-list cheap), because the cheap pairs on the
  X side are only a positive fraction. The new §2 lemma gives it on lists of length `U ≥ m^.955` at squarefree m with small
  prime-reciprocal sum and separated multiplier. The separation (7) at `Y=rv` is bought by choosing *one* prime r
  (screening lemma §3), not by shrinking the list.
* **Join:** this is the z86 WILD §2 join.

The design point is genuine. The common multiplier of a violating pair is `≤√S`, so the screening prime r can cost less
(`q^.06`) than the separation `Y/U ≈ q^.119` it buys. I re-derived the optimisation: write a=log_q U, ρ=log_q r, take
`c=.75(1+a)` and `S<2ρ`. The binding constraints are `Y/U<q^S` and the lemma's `U≥Y^.955`. The total is `≈7−6ρ` with
`ρ≲.0646`, so the parameters (5) are essentially optimal for this scheme.

## 2. Line-by-line checks (all passed unless marked)

**§1 variants.**
* (2) is the GLUE §9.1 *small-k* lattice count only, here used for every `K≤m^.9`. I checked that this is legitimate. The
  per-k error `τ(m)(1+J_k)` is summed absolutely, which is why arbitrary k-subsets are allowed. `K·m^{o(1)} ≤ m^.9 ≤ U
  m^{−.055}`. The long-line bound `J≪√(U m/((m/U)m^ξ)) = U m^{−ξ/2}` is independent of K. The short-line threshold
  `m^.01` costs `O(m^.91)`.
* The main term `(φ(m)/m)U/(Tk)` holds also when `(k,m)>1`: the lattice `ku≡gl` still has determinant m, since g is a
  unit.
* The F-restriction via `g/d`, cutoff `U/d`, loses a factor `d²` in (1), which is fixed. Numerator and list carry the same
  local factors. The Markov fraction `≈ε/(C+ε)` does not depend on the fixed F. ✓

**§2.2 (4)** (all exponents recomputed):
* `K≤m^.61`. The Kloosterman/Estermann bound gives `(K+L)√(K|h|)`. The maximum is at `K=m^.119`:
  `L√K=m^.9405`, plus `√h ≤ m^.00015`, so `≤m^.942`. Also `K^{1.5}≤m^.915`. Inclusion-exclusion `l=dw` over `d|m` costs
  `τ(m)`. The linear twist is absorbed by completion with ℓ¹ norm `O(log)`. ✓
* `K>m^.61`. The reciprocity `l̄/k + k̄/l ≡ 1/(kl)` is right. The smooth factor varies by `≤|h|m/(Kl) ≤ m^{.0013}` because
  `l ≥ Lm^{−.001}`. ✓
* `j=0`. The Ramanujan sum `|c_l(hm d̄)| = |c_l(h)| ≤ |h|` uses `(m,l)=1`. The total is `≪ m^{.8813}`. ✓
* `j≠0`. Shifts `lb ≤ m^{.496} < K`. Pulling out the l-periodic factor and applying Cauchy gives `|S|² ≤
  K[K/J + m^{1/2+o(1)}τ(m)(j,m)^{1/2}]`.
  * At `r∤jβ` the poles `0` and `−lβ` are distinct, since `(l,m)=1` and g is a unit. CRT needs squarefreeness.
  * `(m^.5/K)^{1/2} ≤ m^{−.055}` and `J^{−1/2}=m^{−.053}`.
  * The divisor sum of the j-weights `∑_d d^{1/4}·d^{−1}` is `m^{o(1)}`.
  * Total `m^{.9483+o(1)} ≤ m^.952`. ✓
* Erdős–Turán with `m^.0003` modes, zero mass `O(U)` and `m^.952 ≤ Um^{−.003}` gives discrepancy `≪Um^{−.0003}`. The note's
  `Um^{−.0002}` is conservative. ✓

**§2.3:**
* Determinant identity: `q_{n−1}≡±p_n^{−1}≡±m l̄ (mod k)`. `(k,l)=(k,n)=1` when `(k,m)=1`. u is recovered as the least
  residue of `±gl/k` because `U≤m`. ✓
* `J₀` miss probability: the dyadic main terms of (2) with `T≈H/(2K)` sum to `O(1/J₀)`. The tail below `H/(log m)²` goes
  by the single large-digit test, both signs. ✓
* `(k,m)>1` costs `≪∑_{r|m}1/r+τ(m)/K`. This is the **only** use of the small-reciprocal hypothesis. ✓
* Bad-set budget: `O(m^{2b})≤m^{.00004}` endpoints times `Um^{−.0002}` is `o(U)`. ✓
* Block disjointness: `q_{n−s−1} ≥ k/(2m^{b−η/2}) > m^{t−b}` once `m^{η/2}>2J₀`. The continuant product bound, and both
  parities tested, make the unknown reversal parity harmless. Endpoint denominators `≤m^b` cannot equal an angle of
  denominator `k≥m^{.119}`. ✓
* Totals: the losses are `.76(C+1)η/b → 0` for fixed b. Then
  `.12+.76+.12=1`. ✓
* Closing step: a nonnegative variable with mean `≤C+o(1)` and lower bound `C−o(1)` in probability converges to C in
  probability (first the negative part, then Markov). Truncation at `T₀` is removed because no digit, of either parity,
  exceeds `T₀` w.h.p. ✓

**§2.1** (checked in outline; see W1):
* Metrical parity sums `(Ct+o(1))W`: N ≈ `(12log2/π²)t log m` digits with truncated mean `log T₀/log2 ~ log₂m/log2`. The
  variance ratio is `≍1/log₂m → 0`. ✓
* Rational case `t<b/2`: endpoint discrepancy `m^{2t+2η}τ(d)/φ(d)→0`.
* Rational case `t>b/2`: complement from ABH parity concentration (`(S±S_alt)/2` with Barkan–Hickerson, as in
  ZAREMBA_TRANSFER §2). ✓
* Max digit `o(W)`: the existence of a separated g at `U=d` is a valid counting argument. ✓
* Reverse end: Weil–Estermann normalized error `m^{.5}/U ≤ m^{−.455}` against `m^{.24}` cylinders. ✓
* Forward end:
  * `c≥m^.26` blocks: in-block drift `≤1/U`; error `m^{.24}/c → 0`. ✓
  * `c<m^.26`: `β=(b+l/m)/c`, the drift has spread `w=|l|/(cR)`, and `c|l|≥Rm^ξ` from (1) with the pair `(c,−l)`. This
    gives `m^ξ/c² ≤ w ≤ 2/c`, so `√(c/2)≤D≤cm^{−ξ/2}` and `s≤b₀−ξ/2`. Conditional uniformity at spacing `|l|/m≤2/U`, with
    error `m^{.26}c/U = o(1)`. ✓
  * The retention, crossing-jump and appended-block steps are plausible and consistent, but were **not** verified to the
    level of every probability transfer.

**§3 GRH lemma and screening lemma** (fully checked):
* Uniqueness of the slope modulo v: the cross determinant is `≤2S²=2q^{.239}<v`.
* Multiplier `|k|≤√S=q^{.05975}<r`, which gives (8).
* `r∤AB` since `|AB|≤S<r`.
* Sign consistency: an odd subproduct of `(qA_iB_i/·)` has odd q-valuation (`q∤A_iB_i`), so it is not a square. Even
  subproducts that are principal carry the prescribed sign `+`. The condition `χ(r)=+1` is taken from (6), not from GRH,
  which is correct because χ has conductor p.
* Reciprocity: `(p/r)=(r/p)=+1` contradicts `(qAB/r)=−1`.
* Light slopes: `∑_{i≠j}w_iw_j ≥ W(W−τ) > 2τ²`, and each pair meets `≤3` primes `>q^{.06}` dividing a determinant of size
  `≤2q^{.239}`. ✓
* The explicit-formula error `x^{−1/2}log²` on the band is `o(1)`. ✓

**§4** (fully checked):
* Slope modulo qz from `qz>2q^{1.9}`; `(rAB/q)=(p/q)=(q/p)=−1`; the character `(rAB/·)` has conductor `≤4q^{1.02}`.
* `D>q^{.475}` cancels the multiplier. `D∤AB` is automatic, because `(rAB/D)=−1≠0`.
* Signs: χ(z) is not prescribed and does not need to be, because "almost all of `[1,U]` positive" covers the positive-density
  set `{zDw}`.
* Multiplicity is bounded.
* Order of constants: c₀ (indep. of B, r) → τ, lemma accuracy, κ → B → r. The row loss is
  `O(V/B)+O(V/(κB))` against `|V₀|≍V/log B`.
* Pair loss `≤c₀U|V₀|(1/4+1/8)`. ✓
* Exponents: `Y ≤ q^{2.889}`, `U/Y^{.955}` ok, `Y/U ≤ q^{.119} < S=q^{.1195}`, `ξ=.0001` admissible.
* Join: `p ≥ q^{6.659+δ} > 2XY`; the sign is `χ(q)χ(u)χ(r)χ(v)=−1`. ✓

**§5:**
* `1/17=.0588<.06`. There are `≤log p/(.06 log q)` prime factors in the band, so the mass is `≪q^{1/17−.06}=o(1)`.
* `pB−qA≠0`, since p is large.
* The D-step needs only `D∤pB−rA`. ✓

## 3. Independent replays (scratch `mktemp -d`, uv, `ulimit -v 2e6`, <90 s each)

1. **Join identity**, 181 random coprime `(X,Y)`, `p≡1 (4)`, `p>2XY`: continuant `=p`, `XA≡Y (mod p)`,
   `χ(A)=χ(X)χ(Y)`, length `L₁+1+L₂`, `b≥2` integral. All passed.
2. **`|L(m/a) − even-index digit sum| ≤ 1`** on 3000 random units with `m<10^7`. No failure.
3. **Exponent bookkeeping** of (5)/(7)/(9)/(4)/§5, as in §2 above. All passed. `6·6.659=39.954<40`.
4. **EVIDENCE only, non-discriminating.** I sampled 20000 L values each at `m=r₁r₂≈3.1·10^{12}` and `r₁r₂r₃≈2.2·10^{16}`:
   * Short lists `u∈[U/2,U]`, `U=m^.955`: random g, `g=2/3`, `g=1`. The deciles (10/25/50/75/90%) agree with uniform
     units within ±3%; the means are heavy-tailed and noisy.
   * At this scale a resonance costs one digit of size about `m^{.045}`, so this does not test hypothesis (1). It only
     rules out a gross error.

## 4. Required fixes

* **R1 (§0 Label).** The Label line now starts "PROVED relative to Dirichlet GRH". That mislabels the §5 range. Split it:
  * **(a)** `q≥(log p)^17`: PROVED relative to the non-GRH inputs (ABH Thms 1,6 with Barkan–Hickerson, Mertens,
    Weil–Estermann, rational-function Weil, Erdős–Turán, Lévy and ψ-mixing as in §2.1, GLUE §§9.1/9.3/10, z86 WILD §2
    including the `Z68_SIGN` Lemma 1 sign).
  * **(b)** Arbitrary q: additionally rel. Dirichlet GRH for real characters of conductor `q^{O(1)}`, with "the
    campaign's deduction not formalised", as in GLUE §0.
* **R2 (§0 Result and STATUS delta).** State the result as
  `λ(p) ≤ (6·6.659/π²+o(1)) log q log₂q`, hence `≤ (40/π²) log q log₂q` for all large q, uniformly in p. The STATUS clause
  should carry "+o(1)" or "for large q", a "cross-review owed" marker until promoted, and "coefficient only, not order".
* **R3 (§5 last sentence; Scope).** Replace "may already be better numerically" with the computed crossovers:
  * Under GRH, GLUE (12) `21/π² log₂p log₃p` beats this bound whenever `q ≥ (log p)^{0.526+ε}`, since
    `39.954θ<21` iff `θ<.5256`. So the GRH half is new only for `q ≤ (log p)^{.525}`.
  * Unconditionally, GLUE (11) beats it for `q ≥ p^{.0399}`. So the unconditional half is the best repository bound
    exactly for `(log p)^17 ≤ q ≤ p^{.0398}`. Outside that range it improves only the q-uniform constant.
* **R4 (§0 Review/Triage).** After this review, set `Review:` to point to this file and keep `RECORD`. Note that the
  file has no scripts or data, so it is a pure proof note.

## 5. Recommended (non-blocking)

* **W1 (§2.1 forward end, case `c<m^.26`).** The retention test, the crossing-jump transfer ("union of `O(m^{2s+2η})`
  intervals … §1 for both signs") and the appended block are packed into two paragraphs. Display them as a three-step
  sub-lemma with explicit events and probabilities. It is the least checkable part of the new lemma. A second reader
  should take it if §2 is ever cited on its own.
* **W2 (§1).** Say explicitly that (2) is the small-k lattice count alone, hence valid on arbitrary k-subsets, and that it
  is used with `T=1/4` in §2.2.
* **W3 (§4).** Add one clause: `D∤AB` follows from `(rAB/D)=−1`.
* **W4 (§5, observation, not verified in depth).** Reciprocity, and with it `p≡1 (4)`, seems to enter only through the GRH
  arguments in §§3–4. The §5 range might therefore hold at `p≡3 (4)` too. Check it before claiming it.
* **W5 (Screen paragraph).** "We prove a version of the local-block proposal in GLUE §12". Say that this discharges each
  of the five open items GLUE §12 lists: convergence inequalities, endpoints, composite moduli, separation on the second
  side, and intersection.

## 6. Coverage

* **Checked line by line:** §0; §1 variants; §2.2 and §2.3 in full; §3 and §4 in full; §5; all exponent arithmetic.
* **Checked in outline:** §2.1 metrical, rational and reverse-end facts. In the forward-end small-c case, the main
  inequalities were checked, but not every probability transfer.
* **Not re-checked:**
  * internals of GLUE §§9.1, 9.3 and 10 beyond the reuse made here (two prior cross-lab reviews each);
  * z86 WILD §2, beyond the numeric join replay;
  * the ABH and Iosifescu–Kraaikamp statements, beyond the ZAREMBA_TRANSFER §2 citation;
  * constants in the rational-function Weil bound, where only the `O(√r)` form is used;
  * priority and literature.
* No Lean.
