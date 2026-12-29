# REVIEW_WILD_OPUSB — independent hostile cross-lab review of `notes/z128/WILD.md` (at 7c91ca0e9)

Reviewer: Claude Opus (Pi side-agent z128-rwildb), reviewing Astra (GPT) work. I did not read any other review of this note.
Object: `git show 7c91ca0e9:notes/z128/WILD.md` (161 lines). `git diff 752b47eba..7c91ca0e9` contains only this note. There are no scripts or data.
Dependencies I read: `notes/z93/GLUE.md` §§9–12, `notes/z86/WILD.md` §2, STATUS §1B (row "Negative continued-fraction length"), and `notes/z84/LIT_SCOUT.md` §0 for the GRH label convention.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **RECORD**. This is a repository-internal improvement of a constant, 165/(4π²)=41.25/π² → 6·6.659/π²=39.954/π², so it is not a published record and needs one other-lab review for the STATUS gate.

I found no mathematical gap in §§1–5 at the level of detail I checked (listed below). The required fixes concern form and labels:
* the §0 Result sentence states the arbitrary-q bound without its GRH condition;
* the Label line merges the unconditional and the conditional parts;
* the STATUS delta is imprecise;
* a few steps are justified only by assertion where one line would do.

No CLAIMED proof of ES, and none is suggested. The "Gap to ordinary ES" paragraph is honest. ES remains open.

The note's most reusable new content is not the constant. It is **Lemma §2**, an unconditional concentration result for nearly full short lists at squarefree moduli with small prime-reciprocal sum. It settles the open item at the end of GLUE §12 ("No such concentration is asserted here"), in the regime U≥m^.955. A FRONTIER §7 or §3 cross-reference to it is worth considering at export.

## 1. What is claimed (restated precisely)

For primes p≡1 (4) and any odd prime q with (q/p)=−1, as q→∞ uniformly in p:
λ(p) ≤ (6·6.659/π² + o(1)) log q log₂ q ≤ (40/π²+o(1)) log q log₂ q.
* **Without GRH:** holds when q≥(log p)^17 (§5).
* **For all such q:** holds relative to Dirichlet GRH, applied only to real characters of conductor q^{O(1)}.

Lemma §2 is unconditional. The scope statements in §0 are correct: there is no unconditional improvement for q<(log p)^17, no priority claim, and no claim of length three or ES.

## 2. Line-by-line checks (by hand)

### 2.1 Exponent bookkeeping (hand-checked, then replayed in a script)

| Constraint | Values | Holds? |
|---|---|---|
| Total cost: log_q X + log_q Y = (1+2.77)+(0.0605+2.8285) | 6.659 exactly; 6·6.659 = 39.954 < 40 < 41.25 | ✓ |
| Gluing needs p>2XY | p≥q^{6.659+δ}, otherwise ABH at p | ✓ |
| Mixed prefix at q³ | 6C < 6.659C, and p > 2q⁶ | ✓ |
| V ≥ X^{.75+η} | 2.8285 > 0.75·3.77 = 2.8275, so log_X V ≥ .75026 | ✓ |
| (9) beats X/V by a power | X/V = q^.9415 < q^.95 | ✓ |
| U ≥ Y^.955 | .955·2.889 = 2.759 < 2.77 | ✓ |
| (7)⇒(1) at m=Y, ξ=.0001 | (Y/U)Y^ξ ≤ q^{.119+.000289} < S = q^.1195 | ✓ (margin only 2·10⁻⁴; fine since fixed) |
| √S = q^.05975 vs r | r > q^.06 | ✓ |
| 2S² vs v | 2q^.239 < v | ✓ |
| One slope mod qz | qz ≥ q^1.97 > 2q^1.9 | ✓ |
| Multiplier bound q^.475 | below both q and D > q^.51 | ✓ |
| (6) band q^1.5 | covers r, z, D | ✓ |
| §5 | 1/17 = .0588 < .06 | ✓ |

### 2.2 §2.2, the angular estimate (4)

Every exponent was rechecked.

**Fourier expansion of f.** Expanding f in j mod m gives coefficients ≪ 1/(1+|j|), so the ℓ¹ norm is O(log m).

**K ≤ m^.61.** Fix k and complete l mod k.
* The linear twist e(±jg k̄ l/m) has a real frequency. Its Fourier coefficients on intervals of length ≤k have ℓ¹ norm O(log k) (geometric series).
* Inclusion–exclusion l=dw with d|m, (d,k)=1 keeps the Kloosterman form S(hm d̄, r; k). Since (m,k)=1, Weil–Estermann gives ≤τ(k)(h,k)^{1/2}k^{1/2}.
* The total is m^{o(1)}(K+L)√(K|h|) ≤ m^{max(1.5·.61, 1−.119/2)+.00015} = m^{.94065}. This is ≤ m^.942 as stated. The bound is uniform in j, which is legitimate.

**K > m^.61, the reciprocity factor.** The identity l̄_k/k + k̄_l/l ≡ 1/(kl) (mod 1), multiplied by the integer hm, gives exactly the stated factorisation. Since kl ≥ m^.999, the smooth factor hm/(kl) has size and variation ≤ m^.0013. Partial summation is allowed because the k-bound holds on arbitrary subintervals.

**K > m^.61, j=0.** The Ramanujan sums satisfy c_l(hm d̄)=c_l(h), since (m,l)=1 and d|m. Per l this gives m^{o(1)}((K/l)|h|+l), and the total is ≪ m^.8826. ✓

**K > m^.61, j≠0, the Cauchy step.**
* The shifts are lb ≤ 2m^.39·m^.106 = m^.496 = o(K).
* The diagonal costs 1/J.
* The off-diagonal correlation: complete mod m and split by CRT over the squarefree m. At p∤jb the rational function c/x − c/(x+lb) + rx has two distinct simple poles (p∤l since (l,m)=1). It is nonconstant because c=±jgl≢0, so Weil applies. At p|jb use the trivial bound. The result is m^{1/2+o(1)}(j,m)^{1/2}(b,m)^{1/2}. Note that (jgl·lb, m) ≤ (j,m)(b,m) uses (gl,m)=1, which the note leaves implicit.
* (1/J)∑_{b≤J}(b,m)^{1/2} ≤ τ(m) ✓.
* The final bound is K·m^{−min(.053, .055)+o(1)}(j,m)^{1/4}. Summing over j costs ∑_{d|m} d^{−3/4}·log m = m^{o(1)}. Summing over l ≤ 2L and adding the m^.0013 loss gives m^{.9483} ≪ m^.952 ✓.

**Zero mode and Erdős–Turán.**
* The zero-mode mass on the enlarged rectangle is O(U) by (2) with T=1/4. Only constants change, but the note should state that this T<1 variant is part of (2).
* With H=⌊m^.0003⌋ modes the discrepancy is ≤ O(U)m^{−.0003} + m^{.952+o(1)} ≪ U m^{−.0003}, because U ≥ m^.955.
* The note's U m^{−.0002} is conservative. Unions of ≤ m^.0001 intervals then carry o(U) excess, and the cylinder count m^{2b} < m^.00004 fits inside that.

### 2.3 §2.3, local blocks to global sum

**Occurrence map.** For an interior convergent n/k of a/m with (k,m)=1, put l=|mn−ak|. Then:
* k_prev/k = {±m l̄/k};
* (k,l)=(l,m)=1 and kl ≤ m;
* u ≡ ±g l k̄ (mod m), so u is determined by (k,l,sign), since U ≤ m;
* k/k_prev reverses the prefix.

All of this was **replayed exactly**: 1667 interior convergents over 300 random squarefree m∈[10⁶,10⁷], 0 failures (§3).

**Misses (k<H/J₀).** These are bounded by (2) with T ≍ H/K. The main terms form a geometric series, giving O(1/J₀). Below H/(2(log m)²) the next digit is ≥(log m)², an event of probability o(1) by §1. (2) is used only for K ≤ m^.88 < m^.9 ✓.

**Nonunit k and short l.**
* The nonunit-k cost is ∑_{r|m}1/r + ω(m)/K per dyad. This is the only place the hypothesis κ→0 is used (besides φ(m)/m→1), and it is used correctly.
* l < m^{.999}/K is excluded by (2) with T=(log m)². The cost is O(U/(log m)²·log) = o(U) ✓.

**Using only upper bounds.** The bad-angle count uses only upper bounds. Enlarging from the hyperbolic region kl ≤ m to the rectangle is therefore legitimate, and so is dropping the condition that the convergent is the chosen one.

**Disjointness of blocks.** For the block ending at t, the reversed block stops with the remaining original denominator > k/(2m^{b−η/2}) ≥ m^{t−b} (using k ≥ H/J₀ and 2J₀ < m^{η/2}). So its digits have indices above the last convergent ≤ m^{t−b}, and are disjoint from the previous block. The same check holds at the joins with the forward end (.12) and the reverse end (.88+η).

**Parity.** Lower bounds are taken for both parity sums in every block, so the unknown global parity is harmless.

**Limits.** The limit order is: fixed b, then J₀→∞, then η→0. This gives .76C. Adding the ends gives C(1−η).

**Conclusion of the lemma.** A truncated sum S ≥ 0 with E S ≤ (C+o(1))W and S ≥ (C−o(1))W in probability satisfies S/W → C in probability (the negative part is bounded). Truncation at T₀ is inactive with probability 1−o(1) by §1. Hence (3) ✓.

### 2.4 §2.1, the endpoints (as used)

**Metrical facts.**
* Variance: each truncated digit has second moment O(T₀) and covariances decay ψ-mixing-fast, giving O(log m·T₀) + O(log m·log²T₀) = o(W²).
* Truncation: P(some digit > T₀) ≈ log m/T₀ → 0.
* Random stopping index: Lévy's theorem plus sandwiching between deterministic lengths handles it.

All ✓. The citation "e.g. … Iosifescu–Kraaikamp" should become a precise theorem citation (fix F4).

**Rational transfer.**
* t < b/2: endpoint counting with O(m^{2t+2η}) intervals, each with error τ(d)/φ(d) ✓.
* t > b/2: subtract the reversal from the ABH full sums. The reversal numerator is ±a⁻¹, and the union of the two sign cases costs a factor 2 ✓.
* Maximum digit o(W) for uniform units mod d: the existence count for a separated g (O(d^.2 log d) < φ(d)) is correct, and T=δW lies inside T ≤ (log m)² ✓.

**Reverse end.** Equidistribution of −g/u on intervals with error m^{.5+o(1)}/U ✓. Up to m^.12 there are m^.24 intervals, giving total error m^{−.215}.

**Forward end, c ≥ m^.26.** Within blocks of c consecutive u, the drift is ≤1/U ≤ 1/c. The interval error per block is m^{.24+2η}/c = o(1) ✓.

**Forward end, c < m^.26.**
* Basic sizes: l = ca₁ − mb is a nonzero integer, |l| ≤ 2R. Since c ≡ −g l and (1) is sign-symmetric, c|l| ≥ R m^ξ. Hence c ≥ m^ξ/2, √(c/2) ≤ D ≤ c m^{−ξ/2}, and s < b₀ ✓.
* Distance test: grid point to cylinder endpoint ≫ m^{−2t}M^{−2} with M = m^{(s−t)/3}, while the perturbation is w = m^{−2s+o(1)}. The ratio is m^{(4/3)(s−t)} → ∞ ✓. The digit events have o(1) probability on the grid by the maximum-digit bound (M ≫ W), also when t > b₀/2. This is the "or determinant reversal and the maximum digit bound" branch, and it is the one that is needed. The note should say that only this branch covers t > b₀/2.
* Continuous replacement: error O(m^.26·c/U) = o(1) ✓.
* Boundary cylinders: relative loss m^{−2η} ✓.
* Jumps: the jump event is a digit ≥ m^η/2 ≥ (log m)², which has o(1) probability on the list by §1 ✓.
* Second block below m^.12 ✓.

These steps are dense but correct as far as I can verify them by hand. The text says "transfer the event … to the actual list". The logic actually runs the other way: small on the list ⇒ small in the continuous model, by interval comparison. This should be reworded (F4).

### 2.5 §1, the variant of GLUE §9.1 (as used)

**g/d substitution.** Separation transfers exactly: c ≡ (g/d)l ⇒ |cl| ≥ (m/(U/d))m^ξ. There is no loss, so the note's "fixed factor" is even pessimistic ✓.

**Bound (2) for K ≤ m^.9.** It follows from the **per-k lattice count alone**:
* the error is Σ_k τ(m)(1+J_k) ≤ m^{.9+o(1)} + ΣJ_k;
* the long lines with J ≥ m^.01 contribute U/J + J per dyad, with J ≪ U m^{−ξ/2} by separation;
* the Y-axis term is ≪ U m^{−.1+o(1)}.

Hence (2) holds for **arbitrary** subsets of a dyad. This matters, because §2.3 applies (2) to {k: (k,m)>1}. The sentence "The remaining large-k argument for (16) splits at m^.75 as there" is relevant only to the full first moment and invites the misreading that (2) needs interval completion in k. Clarify (F3).

**Nonunit k in the lattice count.** For (k,m)>1 the lattice uk ≡ ±gl still has determinant m (g is a unit), so the main term is unchanged ✓.

### 2.6 §3, sign supply and screening lemma

**(6) and the mixed-prefix argument.** These are reused from GLUE §9.3/§10 with J = q³, p > 2J². The coefficient is 6C < 6.659C ✓.

**GRH lemma.** Expand the product of the (1±χ_i)/2. The kernel terms carry sign + by consistency. Nonprincipal terms on a band [q^a, q^b] are ≪ q^{−a/2}log² by partial summation from the GRH ψ-bound ✓.
* The constant is ≍ 2^{−#chars}·log(b/a). That is ≫_τ 1, since #chars ≤ 1/τ.
* χ(r) = +1 has conductor p, which is not polynomial in q. It is handled instead by (6) on bands below q^1.5. The note says this ✓.

**One slope mod v.** Both |c|,|l| ≤ S, so the cross determinant is ≤ 2S² < v ✓.

**Equation (8).** The common multiplier satisfies μ² ≤ |cl| ≤ S, so |μ| ≤ √S < r and r∤μ ✓.

**Heavy slopes.**
* (qAB/r) = −1 forces r∤AB, so (8) gives (p/r) = (qAB/r) = −1. But (p/r) = (r/p) = +1 by reciprocity (p ≡ 1 mod 4) ✓.
* Consistency requires v_q(qAB) = 1, i.e. q∤AB. This holds because 0 < |AB| ≤ S < q, but **the note asserts it without this reason** (F6).
* My replay hit exactly this point. With q | A allowed, qAB can be a square and no such r exists (§3).

**Light slopes.**
* Two distinct slopes share (8) only at primes r dividing A₁B₂ − A₂B₁ ≠ 0, where |A₁B₂ − A₂B₁| ≤ 2S² = 2q^.239. Since r > q^.06, there are ≤ 3 such r.
* If W_r > 2τ then ∑_{i≠j} w_i w_j ≥ W_r(W_r − τ) > 2τ². Summing over r gives ≤ 3. So at most 3/(2τ²) primes are bad ✓.

**Replay.** 400 constructed resonant instances (p ≡ 1 (4) prime, q nonresidue, a violation mod v planted on slope A/B). After choosing r with (qAB/r) = −1 and (r/p) = +1, no violation mod rv remained (§3).

### 2.7 §4, joining

**Construction of the u's.**
* The slope mod qz gives (rAB/q) = (p/q) = (q/p) = −1, so the character is nonprincipal, with conductor ≤ 4q^{1.95}.
* D with (rAB/D) = −1 and χ(D) = +1 kills violations mod D: |μ| < D, and (p/D) = (D/p) = +1 ✓.
* The multiplicity of u = zDw is bounded (u has ≤ 5 prime factors above q^.5) ✓.
* χ(u) = +1: χ(z) is not prescribed. Negative z have mass o(1) by (6), and positivity of w on the intervals (U/(2zD), U/(zD)] (scale ≥ q^1.26) is uniform by the sequential prefix assertion. So the "o(U)" claim holds, but the note should say so explicitly (F7).

**Application of §1 at X.** Here g = p/r, the list is v ∈ V₀, and a ≡ −Y/p (mod X) ✓.

**Order of constants.** Fix ε. Then c₀(ε) is independent of B and r (the Markov fraction ≈ ε/(C+ε), the unit fraction is ≥ φ(X)/X, and u-supply ≫ U). Then τ, then ε′ < min(ε, c₀/8) and κ(ε′, ξ), then B, then r. All of these are fixed before q→∞ ✓.

**Loss accounting.** Rows lost ≤ c₀|V₀|/4 + c₀|V₀|/4, and per-row u-loss ≤ c₀U/8. This leaves ≥ 3c₀U|V₀|/8 > 0 pairs ✓.

**Hypotheses of Lemma (3) at m = Y = rv.**
* Squarefree: v is squarefree and r∤v.
* q∤Y.
* Reciprocal sum ≤ 1/r + κ/2.
* p is coprime to Y.

All ✓. The lemma's exception bound is absolute (≤ ε′U over all u ≤ U), so it applies to the sparse selected u-set ✓.

**Join.** X′ = −p/Y (mod X) and Y′ = −p/X (mod Y) are the inverses of the bounded residues. HJ length is inversion-invariant. The middle digit is ≥ 2 since p > 2XY. XA ≡ Y (mod p), χ(X) = −1 and χ(Y) = +1 give χ(A) = −1 ✓.

**Replay of the join.** For 626 random pairs X, Y < 60 at primes p ≡ 1 (4) near 10⁶:
* continuant = p;
* XA ≡ Y (mod p);
* length additivity;
* inversion invariance.

0 failures. Also, |HJ length − even-index sum| ≤ 1 on 2000 random fractions.

### 2.8 §5, removing GRH when q ≥ (log p)^17

* pB − qA ≠ 0 because p > q|A|. Its prime factors in the r band have reciprocal mass ≤ (log 2pq/(.06 log q))·q^{−.06} ≪ q^{1/17−.06} → 0 ✓.
* The same holds for D (q^{1/17−.51}).
* The light-slope argument, the χ = +1 supply and Mertens are unchanged.
* No other GRH use remains (Lemma §2 and §1 are unconditional) ✓.

## 3. Replays (all with `ulimit -v ≤ 4 GB`, `timeout ≤ 120 s`, one process, scratch in `mktemp -d` `/tmp/wildrev.sSOT1X`)

| check | result |
|---|---|
| exponent table §2.1 above (`expo.py`) | all constraints hold; 6·6.659 = 39.954 |
| angle identity, injectivity and reversal (`chk.py`): 300 random squarefree m∈[10⁶,10⁷], random unit g, u | 1667 interior convergents, 0 failures |
| join identity (`chk.py`): continuant, XA≡Y, length additivity, inversion invariance | 626 cases, 0 failures; \|L−evensum\| ≤ 1 on 2000 fractions |
| screening (`scr2.py`): planted resonances, r with (qAB/r)=−1, (r/p)=+1 | 400 cases, 0 surviving violations mod rv. An infinite loop with q\|A confirmed that q∤AB is needed (F6) |
| short-list statistics (`conc.py`, numpy): m=2999·3001, U=m^.955, truncated even sums / (6/π²)W | separated g (min\|cl\| ≈ 4–6·10⁵) matches random units (mean 1.313, sd .740, q10 .519, q90 2.334); unseparated g = 2, 7 deviate (mean 1.44/1.37). Pre-asymptotic only (U ≈ m/2, the log log scale is not reached). This is a sanity check, not evidence for the limit |

## 4. Required fixes (by location)

**F1 (§0 Result and Label; required).**
* Result: write "**Relative to Dirichlet GRH** (real auxiliary characters of conductor q^{O(1)}), for any odd prime nonresidue q …; unconditionally for q ≥ (log p)^17".
* Label: split it.
  * The q ≥ (log p)^17 part: PROVED rel. ABH Thms 1, 6 + Barkan–Hickerson, Weil–Estermann, rational-function Weil, Erdős–Turán, Mertens, reciprocity, classical metrical CF (Lévy, ψ-mixing) and z93 GLUE §§9–10/z86 WILD §2.
  * The arbitrary-q part: additionally rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized), using the STATUS wording.
  * Lemma §2: unconditional.

**F2 (STATUS delta; required).**
* Use: "uniformly as q→∞, λ(p) ≤ (40/π²+o(1)) log q log₂ q for q ≥ (log p)^17; for all q rel. Lean-checked Dirichlet GRH (unrefereed); `notes/z128/WILD.md` §§1–5".
* **Replace** the 165/(4π²) clause rather than appending. The 165/(4π²) bound remains the unconditional bound only for q < (log p)^17, so keep it as "unconditionally for small q".
* Keep the row ≤ 6 lines.

**F3 (§1 "Justification of the variants"; required, clarity).** State that (2) for K ≤ m^.9 uses only the per-k lattice count, and hence holds for arbitrary k-subsets. The m^.75 split belongs to the full moment only. State the T = 1/4 variant used in §2.2 as part of (2).

**F4 (§2.1; required, citation and exposition).**
* Give a precise theorem citation for ψ-mixing and Lévy.
* In the forward case c < m^.26, say that for t > b₀/2 only the maximum-digit branch applies.
* Reword "transfer the event … to the actual list": the bound is proved on the list by §1 and transferred to the continuous model.

**F5 (§2.2; minor).**
* Note that (jgl·lb, m) ≤ (j,m)(b,m) uses (gl,m) = 1.
* State the Fourier coefficient bound c_j ≪ 1/(1+|j|).
* Say that the K ≤ m^.61 bound is uniform in j, including j = 0.

**F6 (§3 screening proof; required).** Add "0 < |AB| ≤ S < q, so q∤AB". This is what makes "odd valuation at q" true, and so the consistency of the sign tuple. A, B ≠ 0 because cl ≠ 0.

**F7 (§4; minor).** Say that χ(z) is unconstrained because negative z have mass o(1) by (6). Say that positivity of w on (U/(2zD), U/(zD)] uses the uniform form of the prefix assertion (GLUE §9.3).

**F8 (§0 Review line).** Point to this file when the note is updated.

## 5. Coverage: what I did and did not check

**Checked by hand:**
* §2.2 completely;
* §2.3 completely;
* §2.1 at the level above, every displayed inequality and the logical flow, not every o(1) uniformity constant written out;
* §1 variant claims against GLUE §9.1's proof;
* §§3–5 completely, including the order of constants and the uniformity in r.

**Replayed numerically:** the exponent constraints, the angle/occurrence identities, the join identity and the screening lemma on planted resonances (§3).

**Not checked:**
* ABH Thms 1, 6 and Barkan–Hickerson themselves (used as in `ZAREMBA_TRANSFER.md`);
* the GLUE §9.1 lattice and triangulation proof beyond the parameter substitution;
* the z86 WILD §2 transfer beyond its statement;
* the classical ψ-mixing and Lévy statements;
* the `DEDEKIND_ES.md` §4 reference in "Gap to ordinary ES";
* the F1–F4 screen table rows beyond plausibility;
* whether better exponents are possible;
* priority (the note claims none).

No numerical test reaches the asymptotic regime of Lemma §2.

## 6. Debate points (not fixes)

* **The gain is small.** The improvement is a 3.1% constant (41.25 → 39.954). The unconditional gain is confined to q ≥ (log p)^17, where p ≥ q^{6.659} is needed anyway. This justifies a STATUS row replacement, not a new headline.
* **Lemma §2 is the more valuable part.** It reaches nearly full lists, U ≥ m^.955, not U near m^{.75}. This is the limitation of the method that GLUE §12 already noted, so the lemma does not touch the 3/4 barrier for the second wing. The note does not claim that it does.
* **The margins are tight.** The separation margin ((Y/U)Y^ξ vs S: 0.00021 in base-q exponent at ξ = .0001) and the V/X margin (0.00026) are both small. They are fixed positive numbers, so the asymptotic argument is unaffected. Any future re-optimisation of exponents should recheck them all together. The table in §2.1 above is a ready checklist.
