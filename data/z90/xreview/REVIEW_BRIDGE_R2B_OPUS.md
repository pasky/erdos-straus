# z90 BRIDGE R2b: hostile cross-lab review by Opus

**Assigned range: `018ee817f..4b12d84bb`** (one commit, `4b12d84bb`). I reviewed the exact blobs via `git show 4b12d84bb:…`:
* `notes/z90/BRIDGE.md`: §0, the §§10/11/13 edits, and new §§14–16;
* `scripts/z90_bridge_joint.py`.

No master file is touched. Reviewer: Claude Opus (author lane: Astra). Single pass, no descendants.

Dependencies as labelled:
* elementary combinatorics: the integer reconstruction, Boolean-cube interpolation, and the quadratic-form identity;
* quadratic reciprocity (`Z52D_FOURIER.md` Lemma T);
* Shiu's Brun–Titchmarsh theorem for multiplicative functions;
* Mertens;
* PNT in fixed progressions (only for the size of the primorial row family).

## Verdict

**ACCEPT §§14–16 as labelled. There is no required fix.**

I found no error in:
* the reconstruction lemma, including the sharpness example;
* the signed (tagged) variant;
* the Shiu application;
* the quadratic-form identity behind the pooled semidefinite constraint;
* the converse via interpolation;
* the quantitative packet version;
* the high-anchor rigidity;
* the §15.1 comparator.

All of these are elementary information statements: the exact low-order pair counts at moduli p^{β+o(1)} determine whether a row hits. None is an implication from a named conjecture. Triage NULL is right. **There is no ES advance and no STATUS promotion.**

**Earlier fixes, all verified.**
* **RS1:** both `z90_bridge_spectrum.py` commands now carry `--with numpy`.
* **R2a optional items:**
  * the unconditional (10.2) now leads the GRH paragraph;
  * "since la<d" is added for j ≥ 0 in §11;
  * ".28811" is renamed "largest signed odd eigenvalue".
* **Not adopted (optional, acceptable):** the explicit ℓ¹ constant for §12.
* **§0:** the Review line records R2 as reviewed with RS1 incorporated. The Scope line adds the R2b items with the correct labels.

## Relevance to named inputs (the main assessment)

* **Shiu, Mertens and PNT appear only in counting the family.** They show that 1−o(1) of the primorial rows have
  τ(X) ≤ (log p)^{5/2}. They do not supply any moment n_J.
* **No standard equidistribution input can supply the n_J.** These are exact small integers: counts of divisor pairs
  with d_J | a+b. Here N ≤ (log p)⁵, while the moduli are p^{o(1)} ≥ exp(c(log log p)²) ≫ N even without h, and p^β
  with h. So the expected value of every non-empty moment is ≪ 1, and any main term plus error from GRH, EH or BV
  carries an error far larger than the quantity.
* **By the lemma, these few moments are informationally equivalent to the full row histogram, hence to the hit/miss
  bit.** Asking a standard input to provide them would be a restatement of the target, which is the "trivial restatement"
  screen. The note does not claim otherwise ("No claim follows that … the projections are available from a standard
  equidistribution bound"; "not more efficient recovery from known exact counts").
* **§15.1 makes the same point positively.** The smooth unit-ratio law has positive full mass, yet it is positive
  semidefinite at the logarithmic order used. So any argument that sees only main terms is consistent with the
  constraint. A contradiction would need the *sparse* actual support, as §16's Decision says.

I recommend the WAVES line carry this sentence (see Promotion).

## Line-by-line checks

### §14

* **Setup.** n_J counts pairs {a,b} with d_J | a+b. a ≠ b is automatic. n_[m] counts Type II hits.
* **Identity.** 2n_J = Σ_x v(x)v(−x), and ‖z‖² = 2‖v‖² − 2⟨v, v(−·)⟩. The centring expansion and the Fourier form
  (χ(−1)|Σχ(a)|²/φ(d_J)) are correct.
* **Reconstruction lemma.**
  * The slice masses come from degree-one data. Slice moments through order t−1 follow by subtraction.
  * The lighter slice has mass < 2^{t−1}, so induction applies. Removing its *complete* histogram leaves exact
    order-t data on the heavier slice, and induction on dimension finishes.
  * Nonnegativity and integrality are used exactly where stated.
  * **Sharpness** is correct: the even and odd classes of the (t+1)-cube each have mass 2^t, and both have
    2^{t−|J|} points above every J with |J| ≤ t.
* **Tags.**
  * For an odd prime ℓ | X, (ℓ/p) = (−k/ℓ) = (ℓ/k), using k ≡ 3 (4). At ℓ = 2, p ≡ −k (8) and (2/·) is even.
  * a ≡ b (mod k) forces equal tags, and a ≡ −b forces opposite tags because (−1/k) = −1. So the full-mask value is
    −n_[m].
  * Moment ⟨v₊, v₋ − v₋(−·)⟩ = ½⟨z₊, z₋⟩. The empty moment is 0.
* **Uniqueness with 2N* < 2^t.** If two signed integer histograms with total variation ≤ 2N* agree through order t,
  their difference has positive and negative parts of equal mass ≤ 2N* < 2^t with equal moments. The lemma then makes
  them equal, so the difference is zero.
* **Primorial family.**
  * P = p^{α+o(1)}. Deleting 3 gives P ≡ 3 (4). k = Ph ≡ 3 (4) and k < p.
  * X = (p+Ph)/4 runs through one unit class mod P with step P, over an interval of length ≍ P·p^β = x^{α+β+o(1)}.
  * Shiu's conditions hold: y ≥ x^{ε}, and q = P ≤ y^{1−ε} for ε < β/(α+β).
  * The resulting Σ τ ≪ p^β·log p·P/φ(P) is even weaker than what Shiu gives.
  * Markov over ≍ p^β/log p prime h leaves an o(1) fraction with τ(X) > (log p)^{5/2}.
  * N ≤ (log p)⁵/2 < 2^t, and similarly 2N* < 2^t.
  * Moduli: d_J ≤ 2p^β(α log p)^t = p^{β+o(1)}, since (log p)^t = exp(O((log log p)²)). ✓

### §15

* **Form identity.**
  * Writing n_B = Σ_z w(z)z^B gives Δ_B = Σ_z w(z)(D(z)−1)z^B, where D = m − Σz_i, because on z ⊇ B the bracket equals
    D − 1.
  * Hence Σ c_I c_J Δ_{I∪J} = Σ_z w(z)(D(z)−1)F(z)², using z^I z^J = z^{I∪J}.
  * When every row in the packet misses, D ≥ 1 everywhere, so the matrix is PSD. Moments through order 2t+1 are used.
  * An absent coordinate set permanently to 1 is harmless.
* **Interpolation.**
  * A nonzero relation on cube points that annihilates all monomials of degree ≤ t must have support ≥ 2^{t+1}. Split on
    a varying coordinate: both slices are nonzero relations of degree t−1 (multiply by z_i or 1−z_i).
  * So restriction to fewer than 2^{t+1} points is surjective, over any field.
  * The indicator of the all-ones point then gives the quadratic form value −w(1) < 0.
* **Quantitative packets.**
  * s ≤ (per-row pairs)·(packet size) ≤ L⁵·exp(ηL/log L), with t = ⌊log₂ s_bound⌋.
  * Moduli at order 2t+1 are p^{β+2η/log 2+o(1)}, and η < α(log 2)/2 keeps this below p^{α+β}.
  * The number of available blocks, ≈ αL/log L, exceeds 2t+1 under the same condition. The note leaves this implicit;
    it holds.
* **Diagonal.** Δ_B = Σ_{i∉B}(n_B − n_{B∪i}) − n_B, and −Δ_B ≤ w(full).
* **High-anchor rigidity.**
  * gcd g | X is a unit mod d_B, so d_B | u+v and v ≥ d_B/2.
  * au = X/v ≤ 2X/d_B, and 0 < au² ≤ (2X/d_B)² < d_B. So au² is the least positive residue of −X, and u/v = au²/X is
    unique.
  * Each further block keeps all of these pairs or none.
  * 4au(u+v) = 4au² + p + k = d_B(T+h), so 4au | T+h. Full survival ⇔ h | T. ✓
* **§15.1 comparator.**
  * On the (t+2)-subcube, (D−1)F has degree ≤ t+1, so its alternating sum vanishes. The D=1 layer drops out.
  * By Cauchy–Schwarz, w(z)/w(1) = ∏(φ_i−1) ≥ (2(t+2))^j, and Σ_{j≥2}(j−1)·binom(t+2,j)/(2(t+2))^j ≤
    Σ_{j≥2}(j−1)/(2^j j!) ≈ 0.18 < 1.
  * Hence w(1)F(1)² ≤ the D ≥ 2 mass, and the form is PSD.
  * In the primorial family there are plenty of primes with φ ≥ 2(t+2)+1 below α log p.

## Replay and independent coverage

**Author script.** `scripts/z90_bridge_joint.py` at `4b12d84bb`, run under `ulimit -v 1200000`, takes 0.9 s and
reproduces every §16 statement:
* **Primorial panels:**
  * 30 rows at 3153419441929 with 9 forced, and at the square with 0 forced;
  * "cheap" recovery (order < 8) at 28 and 25 rows;
  * an empty marginal at order 1 at 29 and 27 rows, and at order 2 otherwise.
* **Positive control 280636280569** (= 355k − 356, k = 4849845·163):
  * 8 divisors, 28 pairs, 2 hits;
  * order 5;
  * anchor (1, 19, −2), largest modulus 19·163 = 3097;
  * (p/k) = +1.
* **Interior panel:**
  * hits at 1155, 8855, 24871 with counts 2/16/8;
  * diagonal anchors 15/253/187 with Δ = −2/−16/−2;
  * k = 6783 with z = 3, sep = 2 and 11 masks;
  * no hits at 8813281, 11119687681 or the square.

**Independent engine** (`/tmp/xrb/r2b/indep.py`, SymPy + NumPy, outside the repository). It checks:
* **My own implementation of the §14 recursion**, written from the proof text, with a different coordinate order and
  dictionary moments. Given only moments of order ≤ bit_length(N), it reconstructs the exact histogram on all 90 primorial
  rows: 30 at each of the three inputs.
* **The real PSD calculation**, which the author's script tests only on the diagonal and over 𝔽₂. I built the full
  matrix (Δ_{I∪J}) with |I|, |J| ≤ 2 over all 8 blocks.
  * Every missing row is PSD, with minimum eigenvalue at round-off, about −1e−13.
  * The pooled 30-row packets at 3153419441929 and at the square are PSD at orders 2 and 3.
  * The hit row has minimum eigenvalue −65.9.
  * The pooled packet at 280636280569 (29 misses plus 1 hit, 43 distinct masks) has minimum eigenvalue −128.6 at order 3,
    beyond the theorem's guarantee (s = 43 ≥ 2^{t+1} = 16). This is evidence that a single hit is not swamped in practice.
* **Tags.** Legendre (a/p) = Jacobi (a/k) for every divisor at the control, and the full-mask value of the signed
  histogram is −2, matching the 2 hits.
* **Sharpness.** The even and odd classes of the 3-cube have equal moments through order 2.
* **§15.1 comparator** at t = 2.
  * With four blocks of φ = 10, 12, 16, 18 (condition met), the minimum eigenvalue is +0.0026. With six blocks it is
    +0.0041.
  * With φ = (2, 4, 4, 6) (condition violated) the minimum eigenvalue is −0.0079.
  * So the hypothesis is not vacuous, and the positive-full-mass PSD phenomenon is real.

## Optional

* **§14–15, priority wording.** The interpolation fact is the dual distance 2^{t+1} of the Reed–Muller code RM(t,m),
  valid over any field. The PSD matrix is a localizing moment matrix for the polynomial D−1 (Lasserre/Delsarte type). The
  reconstruction lemma is a short integral strengthening. Say "standard", to forestall a novelty reading. The note already
  says "not a heuristic"; it claims no priority.
* **§16:** the script's PSD evidence is only the diagonal Δ_B and an 𝔽₂ separation test. Either add a real eigenvalue
  check, or cite this review's numbers for missing rows, pooled packets and the hit control.
* **§16 Decision:** "without taking one large conductor" should add "though the queried moduli containing h are still
  p^{β}". These are not small conductors in the §10 GRH sense (which needs d < M^δ with Y ≍ log²M).
* **§15 Proposition:** the hypothesis needed is "every row of the packet misses", not "global ES failure". Stating the
  weaker hypothesis makes the result usable on finite packets.
* **§15 quantitative paragraph:** state that 2t+1 ≤ m (≈ αL/log L) follows from η < α(log 2)/2.

## What I did NOT check

* The exact statement and hypotheses of Shiu's theorem against its source. I used the standard form (x^ε ≤ y,
  q ≤ y^{1−ε}).
* `Z52D_FOURIER.md` Lemma T beyond re-deriving it.
* Real PSD at orders above 3, or at the asymptotic orders t ≍ log log p.
* Literature priority.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** a NULL line along these lines: "BRIDGE R2b: per-row divisor-pair masks are exactly recoverable from order
  ≤ log₂N pair counts at moduli p^{β+o(1)}. Pooled misses satisfy a localizing PSD constraint, which detects any hit when
  the support is sparse. These moments are informationally equivalent to the hit bit, and their expectations are ≪ 1, so
  no standard distribution input supplies them. Smooth laws satisfy the constraint (§15.1)."
* **FRONTIER §6:** at most a merged line noting that low-order exact pair statistics are a lossless restatement, not a
  bridge.
