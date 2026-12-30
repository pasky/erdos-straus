# REVIEW — z133 BEND at `ef7026559` (independent hostile cross-lab review, Opus B)

Reviewer: Claude Opus (cross-lab, for Astra-authored work). The text reviewed is `git show ef7026559:notes/z133/BEND.md`. The diff `64dabdfcc..ef7026559` for this lane is the note only: no script and no data.
Inputs read at the same pin: z131 PRIMITIVE (all), z129 CHARGE §§3–4, z130 HEIR §§1–3, z132 HUB §0, z131 DUAL §0, and WIDE §0–§1 plus its §3 signed-cross-bound paragraph.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical flaw in §§1–4 at the level I could check (identities, CRT/GRH bookkeeping, Fourier/ET, budgets, counting). The fixes are about labels, pins and replayability, plus one missing justification. There is no CLAIMED proof of ES and the note makes none. Triage NULL (partial descent) is correct. A FRONTIER §7 comparison line is justified once the fixes are in.

## 1. What is claimed (restated)

At hard p, with `X ≤ p^.04` and `Z = 10⁻²⁴(w/log w)²` where `w = log log X`, put `T = e^Z` and `V = e^{Z log Z}`. Take three Type II direct levels with exhibited (credit, unrestricted minimum debt):

    (A,H) → (AH,b) → (bs,c),    H > 4Vb,    b/c > T/2.

The new credit at the first arrow is the old price AH. This holds at `≥X e^{−O(w²)}` distinct b. At `X = p^.04` there are also `≥X e^{−O(w²)}` distinct c. Both ratios then exceed `exp(10⁻²⁵(W/log W)²)` with `W = log₂p`, which is superpolylogarithmic. §5 adds further HEIR-type moves conditional on the Jacobi tests (7).

Compared with the prior records at the pin:
* PRIMITIVE has ratios 4 and log p.
* HUB has `4L^.47` and `L^.09/2`.
* DUAL §5 has `4L^.58` and `L^.35/2`.
* CHARGE §4 has one drop of size `exp(cL/log L)`, but only one.

So the new point is a **second** whole-debt ratio beyond polylog. It comes with a superpolylog first ratio, unconditionally relative to GRH plus the Hughes adaptations. I found no earlier note at the pin with two such ratios at every large hard prime. HINGE is almost-all p, and SEAM does not prove that its new minimum pays H. I did not do a priority check.

## 2. Line-by-line checks

### §1 Arithmetic: all verified by hand, and by replay (§4 below)
* **Row 1.** `x = (p+k)/4 = A(ph+AH²)/t`, using `t = 4Ah−1`. Then `d = (AH, AI) = A(H,I)`. Any prime dividing both H and I divides ph, hence h, which is excluded by `(H,h) = 1`. So the credit is A and the debt is H. ✓
* **Row 2.** `16A²H² ≡ 1 (mod m)` gives `4(AH)²b²/g₀ ≡ b²/(4g₀)`, so `m | g₀p + …` follows from `m | b²+4pg₀` and `(g₀,m) = 1`. We get `x = AH·I` with `mI = p+(AH/g₀)b²`, so `(b,I) = 1`, the credit is AH and the debt is b. ✓
* **Row 3.** The same computation applies. In the squarefree reduction `(g, a·(bs/G)c)` the gcd with `x/g` is `a(bs/G)(c,aI) = a(bs/G)`, so the debt stays c. The displayed credit bs comes from the unreduced lift. The lock says minimizers have credit divisible by bs/a. That is consistent: only the *exhibited* minimizer has credit bs. ✓
* **Levels.** All labels are `≡3 (mod 4)` and p ≡ 1 (mod 4), so k ≡ 3 (mod 4) and 0 < k < p. ✓
* **Lock sizes.** `R ≤ p^{.16+o(1)}`, `x/k ≤ p^{.04+o(1)}` and `W ≤ p^{.04+o(1)}`. The two left sides of CHARGE §3 (2) are at most `p^{.16+o(1)}` and `p^{.56+o(1)}`, both below `k ≥ p^{.96−o(1)}`. ✓

### §2 Opening move: verified
* **Choice of t.** From `t ≡ 4A−1 (mod 8A²)` we get `h ≡ 1 (mod 2A)`, so h is odd and `(h,A) = 1`. The class is reduced. The twist is nonprincipal by ramification at p. The GRH main term `T^.1/A² ≥ T^.08` beats the error `T^.05 L²` because `L ≤ T^{10⁻¹⁵}`. ✓
* **The modulus N.** `N = 4g₀A²·t·rad(h)` has pairwise coprime factors. The class for q is reduced because `4AH−1` is a unit at t and at the primes of h. At each prime at most one root sign fails, since `4AH ≡ 1` together with `(2AH)² ≡ −p` forces `r | 4p+1` and picks out one sign. A prime 3 dividing h still leaves one admissible unit. A composite t in (2) is harmless, because `(H,t) = 1` is automatic from `t | p+4A²H²`. ✓
* **Choice of g₀.** For primes r ≡ 3 (mod 8), `(−2p/r) = (p/r) = −(−p/r)`, so exactly one g₀ works. The interval `(Z³⁰, 2Z³⁰]` holds far more than J + O(Z) primes. ✓
* **Fourier bound.**
  * The CRT identity `|ŝ(i)| = ∏_{r|m}|cos(2π i z_r (m/r)⁻¹/r)|` holds for the ± root set. I replayed it exactly (§4).
  * Over uniform units, `E cos² = 1/2 − 1/(2(r−1)) ≤ 1/2`.
  * At most o(J) primes of P divide `i ≤ e^{.03J}`. With Cauchy–Schwarz this gives a mean below `e^{−.3466(J−o(J))} ≤ e^{−.33J}`.
  * Markov at `e^{−.1J}` and a union over `e^{.03J}` frequencies leave an exceptional fraction `e^{−.2J}`.
  * Erdős–Turán then gives discrepancy `O(e^{−.02J})`.
  * Relative equidistribution of q modulo `NP` under the split condition: the per-class GRH error `x^{1/2}L²` is negligible because `NP·L² = X^{o(1)}`. ✓
* **Arc and counts.**
  * The arc length is `1/(64RAV) ≥ e^{−.000405J}` (replayed: ratio 0.404 against `.001J`).
  * The incidences number `|Ω|/(Nl)`.
  * Each b has multiplicity `O(L/l)` because `q > X^.9`.
  * `NL ≤ T^.24` because `L ≤ T^{.01}`. This was checked at both ends of the range. ✓

### §3 The second move, at the PRIMITIVE §3 interface
* The decoupling of T (multiplier scale) from L (conductor) is the only genuinely new analytic adaptation.
* Supporting evidence: WIDE's own theorem (§1) is stated for `𝒮 ⊆ [1,U]`, and WIDE §3's signed cross-bound costs are expressed through `4suB ≤ 4U³`, `x/|ℬ| ≍ suB` and "`≪U^{10}` in total". So taking `S = T² ≤ U` stays inside WIDE's designed range.
* The only conductor term, `log(pq(2+|t|)) = O(L+l)`, is dominated by `log f ≫ l^{.05} ≫ log L + log U`, since `l ≥ e^{10²⁰√W log W}`. ✓
* Chebyshev gives an exceptional proportion `O(1/(S m₀) + U^{−20}/m₀²) = O(T^{−1.998})`. The multiplier count `T²·T^{−.002}/48 ≥ T^{1.9}`. ✓
* **Gap (fix F4).** The bound `m₀ ≫ e^{−2K} ≥ T^{−.002}` needs `w ≤ Z` for the *new* Z, that is `w ≥ 10²⁴(log w)²`. In PRIMITIVE this was `w ≤ log₂p`, a different inequality. It holds eventually throughout the range (replayed: `w/Z ≤ 10⁻¹⁷`), but the note states neither the inequality nor that it holds.
* **Lemma hypotheses.** `K = ⌊.001w⌋ ≥ 10⁵ log Z` and `w₁ = l^{.05}/2 ≥ Z(log Z)³` both hold, with huge margins in the replay. ✓
* **E-columns (item 1).** For `r | E | b` and `n ≡ −1 (mod 4r)`, reciprocity gives `(r/n) = 1`. The f-mass `2/f` is valid since `f ≤ X/B`. The union over s gives `2T^{−8}`. The target sign vector is orthogonal to parity iff `(−p/n) = −(n/p) = 1`. ✓
* **Primitive-arc deletion (item 2).**
  * The union is over `T²` values of s, `T^{70}` values of g, and `T²` pairs (M,e), against `T^{−300}`. That fits within `T^{−100}`.
  * Rounding is `X^{−1+o(1)}`.
  * `MnT^{−8} ≤ 8XT^{−5} < Y/T`.
  * Interval `(Y,2Y) ⊂ (1,b)`. ✓
* **A | c option.** It works with M = A. Here `(A,n) = 1` since `A | b`. The lemma discards primes of D that divide M, so `(a,c) = 1` is compatible. ✓
* Taking A > 1 may put primes into the D/E ranges. This is harmless: R is just an lcm, and P avoids A.

### §4 Distinct c at X = p^.04: verified
* Mean of `B₀^{1/log H₀}` bounded, giving `#{B₀ > X^.1} ≪ XT⁴e^{−V₀/10}`. That is o of the population (replay: `V₀/10 − log B − 4.24Z > 0` by about 10⁸⁰ or more).
* Above `H₀`, `F_G(c)` has at most 26V₀ prime factors (using L/l = 25), so there are `2^{O(V₀)} = e^{O(w²)}` choices of Q.
* The pair-divisor second moment is `X·l^{O(1)}`, with odd divisors coprime to pG and `ρ(r^j) ≤ 2`.
* The Cauchy step gives `|𝒞| ≥ N_b²/(X e^{O(w²)})`. ✓

### §5 HEIR interface (CONDITIONAL part): plausible, under-specified
* With bank scale Z: `N_i = J_i v³ = o(Z)`, `J_{R′} ≥ Z^{.56} > Z^{.55}`, `log M₁ = O(Z^{.8}v⁴) = o(Z)`, so `M₁ ≤ T` fits the class freedom. `M₁ | b` gives `(n,M₁) = 1`. GRH sampling at `Y = Z⁴⁰` with moduli up to `e^{.02N_i}` has negligible error. ✓
* Not stated: whether HEIR's banks in `(Z³⁰,2Z³⁰]` and `(Z⁴⁰,2Z⁴⁰]` are disjoint from P, E and the primes of A, h, t. These are the same ranges as BEND's own P and E (fix F5).
* The later gains are `e^{.001J_i}` with `J_i ≈ Z^{.8}`. These are *much smaller* than native HEIR's `e^{.001L^{.8}}`. "Improves the entrance scale" holds only against a modulus `≤ L^ε`; the sentence should say so.

## 3. Required fixes, by location
* **F1 (§0 Label/Review; intro paragraph citing HOP).** `[HOP](HOP.md) §7 (05aa09888)`: commit `05aa09888` is **not an ancestor** of `ef7026559`, and `notes/z133/HOP.md` does not exist in that tree. The link is broken at the pin. Either mark it as a sibling-lane pin ("resolves on integration") or drop the comparison until HOP is integrated.
* **F2 (§0 Label).** Say explicitly that §3's re-parametrization is a **new adaptation**. It sets the multiplier range to `S = T²` with `T = e^Z`, decoupled from log p, so S exceeds every fixed power of log p. No PRIMITIVE review (C–E) checked this re-parametrization of WIDE §§1–3, CORREL or Hughes internals. Note that WIDE §1 allows `𝒮 ⊆ [1,U]`, which supports it. The label should be "PROVED rel. … and the correctness of the §3 range change", not only rel. PRIMITIVE's adaptation.
* **F3 (§1 "Arithmetic check (EVIDENCE)").** The "inline integer replay" has no committed script or data, so it cannot be replayed. Commit it under `scripts/` and `data/z133/`, or downgrade the wording. Also say that the 266/266/138 rows are independent rows, not chains (the note already says so).
* **F4 (§3, "Its model mean m₀ ≫ exp(−2K) ≥ T^−.002").** Add the clause "since `w ≤ Z` eventually in this range (`w ≥ 10²⁴(log w)²`)". The inequality runs the other way from PRIMITIVE's `w ≤ log₂p`.
* **F5 (§5 "Coprime choice").**
  * State that HEIR's banks are taken disjoint from D, E, P and the primes of A·h·t, or argue that overlap is harmless.
  * State `M₁ ≤ T` explicitly, as the condition for using the §1 class freedom.
  * Rephrase "improves the entrance scale": the later per-round gains are `e^{Θ(Z^{.8})}`, far below HEIR's native `e^{Θ(L^{.8})}`, and the improvement is only against a modulus `≤ L^ε`.
* **F6 (§0 Triage).**
  * Change "the two whole-debt ratios **may** both exceed" to "both exceed (rel. the Label inputs)".
  * Specify that `≥X e^{−O((log₂p)²)}` counts distinct middle debts b for the chain, and that the distinct-c count is only at `X = p^.04`.

Recommended, not required:
* (a) §0 "Even the whole opening price is absorbed" has content only for A > 1. At A = 1 the price equals the debt H, as already in PRIMITIVE.
* (b) Note in Scope that no distinct-c count is claimed for `X < p^.04`; §4 uses L/l = 25.
* (c) Note that t in (2) need not be prime.
* (d) Cite CHARGE §4 (one drop of size `e^{cL/log L}`) and DUAL §5 or HUB in the comparison. This makes clear that the novelty is the second superpolylog ratio.

## 4. Independent replays
All runs in `mktemp -d` scratch `/tmp/bendrev.PL3Ckw`, using `uv run --offline --no-project`, `ulimit -v 2000000`, `timeout ≤ 60`, one process each, each under 45 s.

**1. Margins (mpmath, logs only).** Run at `W = 10⁴⁶, 10⁶⁰, 10¹⁰⁰`, at both `X = p^.04` and the lower endpoint `l = e^{10²⁰√W log W}`. Results:

| quantity | value |
|---|---|
| `Z/W` | ≥ 1.04·10¹⁶ |
| `L/T^.01` (log ratio) | ≤ 10⁻¹⁴ |
| `log R/(Z log Z)` | 404,035–404,098 (< 450,000) |
| `log B/log U` | ≤ 8.8·10⁻⁴ |
| `log(64RAV)/(.001J)` | 0.404 |
| `w/Z` | ≤ 10⁻¹⁷ |
| `K/(10⁵ log Z)` | ≥ 10³⁴ |
| E-bank tail exponent `−100Z log 2 + log(l+Z) + 10Z` | < 0 |
| §4 deletion margin | > 0 |

**2. Full consecutive chains at the FAN prime `p = 61160948997075243844593554620623245978519108195450881` (p ≡ 1 mod 840; sympy).**
* Search space:
  * A ∈ {1,2,3,5,6}, h odd < 400, t = 4Ah−1 prime and split.
  * H ≡ 0 (mod A), `(2AH)² ≡ −p (mod t)`, `(H,h) = 1`, m = 4AH−1 prime.
  * g₀ | AH, b a square root of `−4pg₀` mod m with A | b and b < H.
  * n = 4bs−1 prime, s < 300, `G = g a²` dividing bs, `(−pG/n) = 1`, a root c with 1 < c < b and (a,c) = 1.
* Checked on each chain:
  * integrality of the three rows;
  * k direct with k ≡ 3 (mod 4);
  * exact credit and debt from the definitions: (A,H), (AH,b), (bs,c);
  * debt c after squarefree reduction;
  * strict H > b > c, and the credit links (new credit = old price; b | bs).
* Results:
  * **40 full chains** (A = 1: 25, A = 2: 1, A = 3: 13, A = 5: 1) passed every identity.
  * **28** of them also satisfy both CHARGE §3 (2) lock inequalities on all three rows. The other 12 fail the lock only because toy sizes such as bs up to 10⁶ are far above `p^{.04}`. That says nothing against the asymptotic claim.
  * An earlier run without the A-cap gave 60 chains, 43 of them lock-passing.
* Unlike the note's own check, these are *linked* chains.

**3. Fourier product identity.** Over 30 random squarefree moduli m (2–4 primes, roots of `z² ≡ −5`) and all frequencies `1 ≤ i < m`, I tested `|(1/#roots)·Σ e(iz/m)| = ∏|cos(2π i z_r (m/r)⁻¹/r)|`. It holds exactly, within 10⁻⁹.

## 5. Coverage and what was not checked
* **Checked:**
  * §1 completely, by hand and by replay;
  * §2 line by line;
  * §3 at the interface with PRIMITIVE §§1,3,5 and against WIDE §1's statement and §3's cost line;
  * §4 line by line;
  * §5 against HEIR §§1–3 at parameter level;
  * all numerical budgets in (5) and §§2–4;
  * labels, scope, screens F1–F4 (consistent: no split t ≡ 3 (mod 4) for `−a²`; 4 is square; primality is used; not a triple);
  * the comparison with the PRIMITIVE, HUB, DUAL, CHARGE §4 and HEIR records.
* **Not checked:**
  * the internals of Hughes, CORREL and WIDE §2 (taken as input; only the range claims were checked);
  * the proofs of the PRIMITIVE §1 lemma and the CHARGE §3 lock (both previously reviewed; their hypotheses were checked);
  * the proof of HEIR §3 at the new scale (interface only);
  * brute-force minimality at any level, which would need factoring x;
  * HOP §7, which is not in the tree;
  * priority, onset and effectivity.
* No GRH-scale numerics are possible: the note is numerically vacuous, as it says itself.

**Triage:** NULL (partial descent). It merits a FRONTIER §7 comparison line for the two-drop ratio record once F1–F6 are done. No STATUS delta. There is no CLAIMED proof or disproof of ES.
