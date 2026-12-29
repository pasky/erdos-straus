# Hostile cross-lab review: z128 WILD (`notes/z128/WILD.md` at 7c91ca0e9)

Reviewer: Claude Opus (Pi side agent z128-rwildd), independent of the Astra author. Read via
`git show 7c91ca0e9:notes/z128/WILD.md`; `git diff 752b47eba..7c91ca0e9` touches only that note (161 lines, no scripts or data).
Context read: `notes/z93/GLUE.md` §0, §§9–12; `notes/z86/WILD.md` §2; `Z68_SIGN.md` Lemma 1; `notes/z84/LIT_SCOUT.md` §2 (GRH
status); STATUS §1B row l. 88 and FRONTIER l. 614.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **RECORD** (repository comparison only), with the two ranges kept apart:
* **PROVED without GRH** for nonresidues `q≥(log p)^17` (§5), relative to the named classical inputs;
* **PROVED rel. Lean-checked Dirichlet GRH** (unrefereed; deduction not formalized) for every odd prime nonresidue q.

Coefficient: `λ(p)≤(6·6.659/π²+o(1)) log q log₂ q = (39.954/π²+o(1))…`, so `≤(40/π²) log q log₂ q` for large q, against
`165/(4π²)=41.25/π²` (GLUE §11). That is a gain of a factor 6.659/6.875 ≈ 0.969 in the constant. There is **no order improvement**,
**no ES or length-3 consequence**, and no claimed proof of ES. No major flaw was found. I found no step that fails. The fixes
below concern scope, labelling, one overstated auxiliary claim ((2) "any subset") and the compression of §2.1.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| all exponent constraints of (5), §3, §4, glue size | hand + script | all hold; margins listed in §2 below |
| coefficient arithmetic, comparison with GLUE (21) | hand + script | 3.77+2.889=6.659; 6·6.659=39.954<40; GLUE 1+2·47/16=6.875, 6·6.875=41.25=165/4 ✓ |
| §1 variants of GLUE §9.1 (separation `(m/U)m^ξ`, F-restriction, `[U/2,U]`) | line by line against GLUE §9.1 | correct; see F2 for the one overstatement |
| §2 Lemma: (4) both K-ranges, Erdős–Turán bookkeeping, §2.3 block assembly, concentration step | line by line, exponents recomputed | correct; see F4 for the forward-endpoint compression |
| screening lemma §3 (unique slope, common multiplier, reciprocity, GRH consistency, light-slope count) | line by line | correct |
| §4 supply of u, order of quantifiers, pair counting | line by line | correct; quantifier order should be stated in one place (F5) |
| §5 GRH removal | line by line | correct |
| HJ length vs even-index digit sum of `a/m` | replay: 20 000 random `m<10⁹` | difference always in {0,1} ✓ |
| HJ length invariant under `a↦a⁻¹ mod m` | replay: 5 000 cases | 0 failures ✓ |
| angle identity `k_prev/k ≡ ±m l⁻¹/k (mod 1)`, `(k,l)=(l,m)=1`, `kl≤m` | replay: 19 338 convergents | 0 failures ✓ |
| reciprocity `l̄/k + k̄/l ≡ 1/(kl)` used in (4) | replay: 5 000 pairs | 0 failures ✓ |
| `J⁻¹∑_{b≤J}(b,m)^{1/2}≤τ(m)` | replay at squarefree m, J≤10⁴ | holds ✓ |
| screening contradiction `(r/p)=1, (qAB/r)=−1 ⇒ r∤pB−qA` | replay: 4 934 random instances | 0 violations ✓ |
| finite-scale sanity of (3) | sampled `m=rv≈2–3·10¹⁰`, `U=m^.955` | short-list and full-unit quantiles of `L/(CW)` agree (5%, 50%, 95% within noise). At this scale this is **not evidence** for an asymptotic in log log m. |

Scratch directory: `mktemp -d` (`/tmp/wildrev.*`), plain Python under `ulimit -v 2000000`, `timeout 90`, a single process with
total runtime under 10 s. No data were committed.

**Not checked (inputs taken as given):**
* ABH Thms 1, 6 and Barkan–Hickerson for *each parity* of the digit sum (as cited in ZAREMBA_TRANSFER §2);
* the z86 WILD §2 glue and Z68_SIGN Lemma 1 (both reviewed earlier);
* the internals of GLUE §9.1 beyond the modified separation threshold;
* the ψ-mixing covariance and variance bound `O(log m (T₀+log²T₀))` (classical, but only asserted here);
* the explicit-formula form of GRH;
* priority or the literature.

## 2. Substance audit

### 2.1 Coefficient change and costs
The template is the same as GLUE §11: X=qu, χ(X)=−1 and Y positive, glued by z86 WILD §2 with `p>2XY`. What changed:
* the second wing now uses the u-list of length `U=q^2.77` for the modulus `Y=rv≤q^2.889`. This is shorter than its
  modulus, `U=Y^{0.959}`, whereas GLUE had a full list (Y≤U);
* the first wing uses the v-list `V=q^2.8285` at `X≤q^3.77`, i.e. just above `X^{3/4}`.

Checked constraints, with their margins as exponents of q:

| constraint | values | margin |
|---|---|---|
| `V≥X^{.75+η}` | 2.8285 vs 2.8275 | .001, i.e. **η≈2.65·10⁻⁴** in X-exponent |
| `U≥Y^{.955}` | 2.77 vs 2.759 | .011 |
| `Y/U·Y^ξ<S` | .119+2.889ξ < .1195 | ξ≤1.7·10⁻⁴; ξ=.0001 works |
| `√S<r` | .05975 < .060 | .00025 |
| `2S²<v` | .239 < 2.83 | large |
| `(9)>X/V·X^ξ` | .95 > .9415 | .0085 |
| `qz>2q^{1.90}` | 1.97 | ✓ |
| `D>√(q^{.95})` | .51 > .475 | ✓ |
| `zD≤U` | 1.51 < 2.77 | ✓ |
| `p>2XY` | `p≥q^{6.659+δ}`, else ABH at p | ✓ |

The margins are thin but fixed and positive, so the asymptotic argument is unaffected. Robustness check: in this template
(`V=.75(1+u)`, `r>V/U`, `u≥.955(r+V)`) the constraint optimum is about 6.612, so there is slack to re-tune the numbers if any
single constant has to move.

### 2.2 §1 (short-list first moment)
* The J bound `√(U m/((m/U)m^ξ)) = U m^{−ξ/2}` is the correct adaptation of GLUE's `√(UX/N^{1/3})`.
* The large-k completion error is `m^{3/4+o(1)}`, which is `o(U)` because `U≥m^{.75+η}`.
* In the F-restriction, `g/d` loses a fixed factor `d²` of separation, which is absorbed by `m^ξ`.
* Markov gives the positive fraction `ε/(C+ε)−o(1)`, depending only on ε, as claimed.
* For the X-wing, the long-line threshold must be below `m^η` with `η≈2.65·10⁻⁴`. The note says "m^.01 or a smaller fixed
  power". That is correct, but the needed size should be stated (F3).

### 2.3 §2 Lemma
* **(4), K≤m^.61.** Kloosterman over complete periods gives `(K+L)√(K|h|)`. At `K=m^.119` this is
  `L√K=m^{.9405}`; at `K=m^.61` it is `K^{1.5}≤m^{.915}`. The maximum is `m^{.9407}` ≤ `m^{.942}` ✓.
* **(4), K>m^.61.**
  * The reciprocity step was replayed; the smooth factor `hm/(kl)≤m^{.0013}` ✓.
  * j=0: Ramanujan `(h,l)` gives `m^{o(1)}(K|h|+L²)≤m^{.8813}` ✓.
  * j≠0: shifts `lb≤m^{.496}=o(K)` ✓. The poles `0,−lb` are distinct at `ρ∤jb`, since `(l,m)=1`; here squarefreeness is
    really used ✓.
  * Normalized saving `max(J^{−1/2}, (m^{.5}/K)^{1/2}) = m^{−.053}` gives a total of `m^{.9483+o(1)}` ≤ `m^{.952}` ✓.
  * The zero mode is `O(U)≥m^{.955}`, so the saving is `m^{.003}`. Erdős–Turán with `m^{.0003}` modes gives
    `O(U m^{−.0002})` ✓.
* **§2.3 assembly.**
  * The injection from bad u to `(k,l,sign)` is valid because u is determined by the congruence.
  * The blocks are disjoint: the digits read lie at denominators `>m^{t−b}`.
  * The cylinder counts `O(m^{2b})≤m^{.00004}` are below the `m^{.0001}` intervals allowed by the discrepancy.
  * The order of limits (b fixed, then J₀→∞, then η→0) is correct.
  * The final step, from a mean upper bound plus an in-probability lower bound to convergence in probability, is correct
    because the truncated sum is used.
* **§2.1 endpoints.**
  * The reverse end (Weil–Estermann, error `m^{.74}/U`) ✓.
  * The c≥m^.26 grid case ✓.
  * The c<m^.26 resonance case: `l≠0`, `c≡−gl`, `c≥m^ξ/2`, `D≤c m^{−ξ/2}` were checked by hand.
  * The continuous-replacement error `m^{.26}c/U` ✓.
  * The argument is correct in outline but very compressed (F4).

### 2.4 §3 screening lemma (the genuinely new device)
* **Unique slope.** The cross determinant is at most `|cl′|+|c′l| ≤ 2S²` (each term `≤S²`), which is `<v`, so the slope is
  unique ✓.
* **Common multiplier.** `|λ|≤√S<r` ✓.
* **`r∤AB`.** If r divides one coordinate, (8) forces r to divide the other, and the slope is reduced. The note's
  parenthetical "(AB necessarily a unit in (8))" is right ✓.
* **Heavy slopes.** We have `q∤AB` because `|AB|<q`. Hence every odd subproduct of the characters `(qA_iB_i/·)` has q to an
  odd power, so it is nonprincipal; the even subproducts get the prescribed sign +1 automatically. Consistency holds ✓.
* **Reciprocity.** Since p≡1 (4), `χ(r)=+1 ⇒ (p/r)=+1`, which contradicts `(qAB/r)=−1` under (8) ✓.
* **χ(r)=+1.** This is obtained from (6), not from a character of modulus p. That is a neat and valid way to keep the
  conductor polynomial in q.
* **Light slopes.** Fewer than 4 primes `>q^{.06}` divide a determinant `≤2q^{.239}`. Hence the number of r with light
  weight `>2τ` is `<4/(2τ²)`, which is O_τ(1) ✓.
* **The note's emphasis.** "the price of r can be below the log-size difference between Y and U" is accurate: the price is
  .0605, against .119.

### 2.5 §4 joining
* Violations modulo qz again have a unique slope. `(rAB/q)=(p/q)=(q/p)=−1` ✓.
* The D-step needs `D∤AB`, by the same both-coordinates argument as for r, and `|λ|≤q^{.475}<D` ✓.
* c₀ depends only on ε, through the §1 Markov fraction and `φ(X)/X≫1`. It is uniform in r and B ✓.
* Pair accounting: after discarding rows (`<c₀|V₀|/4` each for the two groups, each row holding ≤U/2 pairs), at least
  `3c₀U|V₀|/8` pairs remain. Lemma exceptions remove `≤c₀U|V₀|/8`, so a good pair survives ✓.
* The lemma is applied to the full initial segment `1≤u≤U` and then intersected with the selected u-set. This is the right
  way to avoid needing concentration on a thin set; it is why only an **absolute** exception count `εU` is required.
* Signs: `χ(X)=χ(q)χ(u)=−1`, `χ(Y)=χ(r)χ(v)=+1`. By Z68_SIGN Lemma 1 this gives `χ(A)=−1` ✓.

### 2.6 §5 (no GRH)
* `pB−qA≠0` and `pB−rA≠0` because p is large.
* The reciprocal mass of the excluded primes is `O(q^{1/17−.06}/log q)` and `O(q^{1/17−.51})`. Since 1/17=.0588<.060, both
  are o(1) ✓.
* Mertens and (6) supply the primes.
* This range needs neither reciprocity nor any auxiliary character ✓.

### 2.7 Stress points considered and found non-fatal
1. **(2) claimed "in any subset of K≤k<2K".** For `k>m^{.75}`, GLUE's argument fixes l and *completes the k-interval*, so
   arbitrary subsets are not covered. The only subsets used are:
   * subintervals;
   * `{k:(k,m)>1}` in §2.3. For u a unit the congruence makes `r|k ⇔ r|l`, so this restricts l, which the large-k argument
     fixes anyway, and the count goes through.

   **The overstatement is harmless but must be corrected (F2).**
2. **Middle-block gaps.** A loss of about `η+log J₀/log m` of log-scale per block is absorbed in `(C(b−η)−η)`, since
   η→0 is taken after the number of blocks is fixed ✓.
3. **Does the resonant g (violating (1)) break the lemma?** Yes, as it must. With `g=1/2` a second digit of size about
   `m/(2u)≥m^{.045}/2` appears. So the separation hypothesis is genuinely needed, and §3 supplies it.
4. **Is the GRH clause actually useful?**
   * Against the unconditional q-record (GLUE (21)) it is always an improvement.
   * Against the *GRH* p-record (GLUE (12), `21/π²·log₂p log₃p`) it is better only for `q≲(log p)^{21/40}`.
   * For the least nonresidue under GRH (`q≤2log²p`) it is generally worse than GLUE (12).

   The note's last paragraph says this qualitatively. STATUS must not suggest more (F1).

## 3. Required fixes (by location)

* **F1 (§0 Label / Result; STATUS delta).** Split the label:
  * "PROVED for `q≥(log p)^17` rel. ABH (+Barkan–Hickerson), Weil–Estermann, rational-function Weil, Erdős–Turán, metrical
    CF facts, Mertens, divisor bound, GLUE §§9–10, z86 WILD §2" (no GRH, no reciprocity needed in §5);
  * "for all q, rel. additionally Lean-checked Dirichlet GRH (unrefereed; **deduction not formalized**), quadratic
    reciprocity".

  In the STATUS delta, write `λ(p)≤(40/π²) log q log₂ q for all sufficiently large q` (limsup `39.954/π²`), as a
  coefficient gain only (factor ≈0.969, same order). Add: under GRH this improves on the GRH p-bound (12) only when
  `q≲(log p)^{.525}`.
* **F2 (§1, statement of (2)).** Replace "in any subset of K≤k<2K" with "on any subinterval of K≤k<2K, and on
  `{k: r|k}` for r|m". Add the one-line reason: for unit u, `r|k ⇔ r|l`, so the large-k completion with l fixed applies.
* **F3 (§1, "long-line threshold").** State that for the X-wing the threshold must be `<X^{η}` with
  `η=(2.8285−.75·3.77)/3.77≈2.65·10⁻⁴`; `m^{.01}` is used only where `U≥m^{.955}`.
* **F4 (§2.1).** Expand the forward-endpoint and metrical paragraph into numbered claims (M1 real-x parity sums, M2 rational
  t<b/2 by cylinder discrepancy, M3 rational t>b/2 by reversal from ABH, M4 maximal digit o(W), E1 reverse end, E2 grid
  case c≥m^.26, E3 resonance case with the extra segment), each with its event's cylinder count and its transfer error.
  Also state the variance and covariance input precisely, with its reference (Iosifescu–Kraaikamp theorem number). The
  argument is right in outline, but as written it is a sketch, not a checkable proof. That is acceptable for an internal
  RECORD with this review, but not for external use.
* **F5 (§4).** State the order of quantifiers in one display: excess margin → ε → c₀(ε) → τ<c₀/16, lemma accuracy
  ε′<min(ε,c₀/8), ξ=.0001 → κ(ε′,ξ) → B → V₀ → r (screening, depending only on V₀,p,q) → u-set(r) → pairs.
* **F6 (whole note).** Add a displayed Theorem with exact quantifiers (p≡1 (4) prime, q odd prime with (q/p)=−1,
  uniform in p as q→∞; parts (a) without GRH for q≥(log p)^17, (b) rel. GRH), instead of only the §0 sentence. Also
  de-overload the notation, which harms checkability:
  * b: block width, Dirichlet numerator, rational exponent;
  * D: `w^{−1/2}` and a prime;
  * L: HJ length and `m/K`;
  * J: shift count and lattice multiples;
  * r: auxiliary prime and generic prime of m;
  * U: generic and `q^2.77`.

None of F1–F6 changes the result. F1 is required before the STATUS edit, and F2 before any further citation of (2).

## 4. Triage and STATUS

* **Triage:** RECORD (coefficient, same order). The unconditional range is new relative to the repository only for
  `q≥(log p)^17`, where it beats 165/(4π²); elsewhere it is CONDITIONAL in the repository sense of rel. Lean-checked GRH.
* **Review:** this file is one cross-lab hostile review, which is sufficient for a repository (non-published) record under
  AGENTS §3.
* **Screens F1–F4:** pass. The note correctly disclaims any length-3, numerator-8, composite or restricted-prime
  consequence, and its "Gap to ordinary ES" paragraph is accurate: no divisor-class hit is produced.
