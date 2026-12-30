# Hostile cross-lab review of z133 RECIP (Opus, B) at `36690c90e`

Reviewed: `git show 36690c90e:notes/z133/RECIP.md`. The only file in `git diff 911640503..36690c90e` is that note. The diff
rewrites the §0 Result and Label and adds §4 (dual test (SD), its sufficiency, §4.1 Salié form, the necessity model) and
§5 (handoff to the SMOOTH/QUADRATIC chain). There are no lane scripts or data.
Interfaces read at the same pin: SMOOTH §§0–1, §2 (partition), (3)–(5), §4 (forward supply, (9), (10) and its
determinant paragraph) and §§5, 8 (ranges, scale barrier); QUADRATIC §§0–1, 4 ((4)), 5–6; SIDESTEP §1 (tests,
upper-subinterval, conventions), §2 (masses), §4 (Anchor discussion) and §7 (factorizations, γ, Cauchy step).
Also the prior review [REVIEW_RECIP_OPUS.md](REVIEW_RECIP_OPUS.md) (`032d423a0`, of `911640503`). That review is not an
ancestor of `36690c90e`: the two commits were made 39 s apart.
Reviewer: Claude Opus (Anthropic). The author is GPT Astra, so this is a cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and none is implied. I found no major flaw.
* The new exact identity (moment = diagonal + repeated + (SD)) is correct. I replayed it exactly at toy size (§3 below).
* The sufficiency (SD) ⇒ (RL) checks line by line, as do the parameter claims (8)–(10).
* The necessity model is correct.
* §5 is a careful interface-level deduction. It has one unstated deletion, which is required fix R1.
* The remaining fixes concern labels and form, and six fixes from the prior review are still unapplied.

**Triage:** I agree with NULL. **STATUS delta:** none.
* (SD) is at most a FRONTIER §7 alternative to SMOOTH (Q) and (MT).
* The ±1 model is a candidate METHOD-CX clause. Merge it into the existing SMOOTH/QUADRATIC root-position line.

## 1. What the new text claims (restated)

1. **Variant parameters.** Set η=2w^−.02 and T=exp(L e^{−1.9w^.98}), and keep Y. The anchor dyads satisfy
   {log X/log M}∈[.80,.84], and Q satisfies X/T≤MQ≤XT. Then M^k/Q∈[M^.14,M^.22], and k log T, k log k are o(log M).
2. **(SD).** This is a signed sum over ordered 2k-tuples of distinct primes in a prefix I. For each tuple, t runs over
   the divisors of H=Σεⱼ N/mⱼ with q=H/t in the dyad and Z₀-rough (or prime) and the K-mask holds. The weight is
   q·Σ_ξ e_{AN}(htξ), with ξ≡y (A) and ξ²≡−4pg (N). The requirement is ≪QM^{2k−δ}. No root mod q appears.
3. **Sufficiency.** (SD) ⇒ the 2k-th moment over all z and all rough q is ≪QM^{2k−δ′}. Markov and the mesh then give a
   total list size ≪QT^{−120}, which is (RL) for these dyads even if every listed z is a true root.
4. **§4.1.** The ξ-sum is a normalized Salié sum (11). The Bessel scale is √(pg)h|t|/N≤2k√(pg)h/(MQ)=Q^{9+o(1)}.
5. **Necessity.** If the actual split primes are kept but carry roots ±1, (SD) fails: at z=1 the inner sum is
   Σe(1/(qm))(1+e_m(−2q̄)), of size ≥B/2 for most q.
6. **§5.** SMOOTH's theorem holds with (Q) replaced by (SD) (or by (RL) on the (8) dyads), under the other SMOOTH and
   QUADRATIC inputs.

## 2. Line checks (hand)

**(8) harmonic mass.** Put u=log X/log M, which runs over [U/2,U] with U=log X/log Y≍e^{.8w^.98}. Then
d log log M=−du/u. The band {u}∈[.80,.84] has ∫du/u = .04·log 2+o(1). There are O(U) boundary dyads of log-log mass
≍1/log M each, costing O(log X/(log Y)²)=o(1). ✓.
* Split primes per dyad: M≥Y=p^{o(1)} but M≫L^{C}, so the GRH error √M·L² is negligible. Unconditionally this is out
  of reach, since the conductor is ~p≫M. The GRH dependence is therefore genuine. ✓

**(9).** log Q/log M = u−1+θ with |θ|≤log T/log M ≤ e^{−1.1w^.98}. Hence k=⌊u⌋ and log(M^k/Q)/log M = 1−{u}−θ, which
lies in [.16,.20]±o(1). This is inside the stated [.14,.22]. ✓
* k log T/log M ≍ log X·log T/(log M)² ≤ .05·e^{−.3w^.98} → 0. This is exactly why T was shrunk to the e^{−1.9w^.98}
  scale; the old T would fail here. ✓
* A,K≤T still holds in the variant. Medium primes now have log ≤ L e^{−2w^.98} (SMOOTH §2 with η doubled). The products
  of O(w^{1.1}) of them (SMOOTH §8 Ranges, QUADRATIC §1) have log ≪ w^{1.1}L e^{−2w^.98} ≤ log T. The bank and
  multiplier factors are L^{O(1)} or S^n=L^{O(w^.1)}. ✓
* Z₀=X^{1/w²}≫Y², T^{O(1)}. So rough q are coprime to all mⱼ, to A, to K and to h≤T^{260}. ✓

**Moment identity (core of §4).** S_q(z)=Σ_m b_{qm}e_q(hzĀm̄), with
b_{qm}=1_mask·e_A(hy\overline{qm})Σ_r e_m(hr\overline{qA}). By orthogonality over z mod q (valid for composite q),
Σ_z|S_q|^{2k} = q·Σ over tuples with Σεⱼm̄ⱼ≡0 (q) of Πb (conjugated on the minus half).
* On distinct tuples, H≠0 because H≡εⱼN/mⱼ≢0 mod mⱼ, and the condition is q|H, so H=tq.
* At A: Σεⱼm̄ⱼ≡HN̄, so q̄·HN̄≡tN̄. ✓
* At mⱼ: εⱼq̄≡t·\overline{N/mⱼ}, using tq≡εⱼN/mⱼ. ✓
* The CRT reassembly into e_{AN}(htξ) holds with ξ≡rⱼ, and conjugation is harmless because the root sets are symmetric.
  Non-split mⱼ give an empty ξ-set automatically. ✓
* (t,N)=1 holds. The bound |t|≤2k(2M)^{2k−1}/Q≈Q(M^k/Q)²/M≤QM^{−.56+o(1)} matches (10). ✓

**Diagonal and repeats.** A rational diagonal forces equal multisets (the reduction mod pᵢ works since k<M). Its cost
is Q²4^k k!(2M)^k ≤ QM^{2k}·(Q/M^k)·M^{o(1)} ≤ QM^{2k−.16+o(1)}. ✓
* Repeated non-diagonal tuples: there are (2k)²M^{2k−1} of them. Each nonzero numerator ≤Q^{O(1)} has O(w²) prime
  factors above Z₀, hence ≤exp(O(w²))=M^{o(1)} rough divisors in the dyad. ✓
* The trivial bound QM^{2k+o(1)} on (SD) follows the same way. ✓

**Markov and union.** The list threshold is MT^{−260}, and the mesh M/T^{262} loses at most a factor 2.
* The parameter union is ≤T^{530} per dyad, and the threshold power is (2T^{260})^{2k}=M^{o(1)} by (9).
* The dyad count is ≍log Y. It is beaten by Y^{δ′/2}, and Y^{δ′/2}≫T^{120} because e^{−.8w^.98}≫e^{−1.9w^.98}. ✓

**Necessity model.** By additive reciprocity, m̄/q+q̄/m≡1/(qm), so the r=+1 term at z=1 is e(1/(qm)). ✓
* Off-diagonal: c_m(−2)c_{m′}(2)=1 per full period mm′. So the square sum over all integers q is
  ≪QB+B²(Q/M²+M²), and M²≪Q. The exceptional q number ≪Q log M/M, which is ≪Q/log Q. ✓
* The conclusion (SD fails in the model, also for rough q) follows because diagonal plus repeats ≤QM^{2k−.14}. ✓
* *Label nit:* "B≫M/log M split primes (true relative to the sign input above)" uses GRH at M=p^{o(1)}, so "PROVED rel.
  PNT" is not accurate as written. The simple remedy is to put ±1 on **all** primes of the dyad, which needs only PNT;
  the model is artificial anyway. See R3.
* The height remark on rational roots a/b is correct: a²+4pgb²≤p^{O(1)} has O(L/log M) prime factors in the dyad.

**§4.1 (11).** The Gauss-sum completion is correct for odd squarefree N: non-unit d vanish because β is a unit mod each
mⱼ, and Σ_x e_N(dx²)=(d/N)τ_N by CRT. I replayed this numerically (§3).
* The scale √p/(MQ)=p^{.45}=Q^{9+o(1)} is correct. The GLN Challenge.lean line pins were **not** checked; they are
  external.

**§5 at interface level.**
1. **Launch and quotas.** Doubling η changes the MESH loss to 2w^.98+O(w^.4), absorbed since α₁=.98. QUADRATIC (4) needs
   2w^{−.02}=o(δ_i), the same condition as before. The constants in SMOOTH (4) and the tilt are unaffected. ✓
2. **SMOOTH (5) lower bound.** In the variant the bottom of the last block is ≈exp(L e^{−2w^.98−O(w^.9)}). This is below
   exp(L e^{−2w^.98}), so (5)'s lower bound **fails**. The note says the anchor takes over: umP≥Y lies inside the
   INTERSECT (9) window [exp(L e^{−3w^.98}),exp(L e^{−.5w^.98})]. ✓ See R1 for what is left unsaid.
3. **SIDESTEP §7.** The u-side cofactor coefficient γ(h′) is killed by Cauchy in h′ and may be any 1-bounded function of
   h′. So putting the anchor sign (−pg′/m(h′)) into γ is legitimate. Two conditions hold:
   * the anchor is the unique prime of h′/s in the (8) dyads below Z₀;
   * g′ is fixed.

   This sidesteps SIDESTEP §4's two-primes-left objection, which concerned an anchor above the sieve cutoff. ✓
4. **Crowd conversion.** At fixed (c,q) there are ≤e^{.8w^.98} anchors. The loss in going from (c,q,m)-support to
   c-support is paid **once**, after Hölder on the (c,q,m)-support, not n=⌈w^.1⌉ times. So it fits exp(O(w^{α_i})). ✓
5. **Step 3.** The pooled main term is bounded by Brun–Titchmarsh in q and Σ_{Y<m≤Y²}2/m=O(1). It gives the M(W)
   normalization, and P_a≡P_1 mod D follows from a common unit mq. ✓
   * QUADRATIC's (A) and (B) are now *pooled over m* (tags m-free). The note says so. This is a change of hypothesis
     shape for QUADRATIC §4's centered moment, which is linear in H and so tolerates the pooling.
   * Not re-verified: the spacing handoff (QUADRATIC §2) and the exceptional Brun–Titchmarsh sum.

## 3. Replays (exact, toy scale)

All replays were run in scratch `mktemp -d` (/tmp/recipxr.*), with `uv run --offline --no-project`, `ulimit -v ≤4 GB` and
one process, each under 45 s.
* **Identity.** Direct Σ_q Σ_{z mod q}|S_q(z)|⁴ (k=2, phases from the full CRT representative as in (4)) equals
  [tuple expansion over non-distinct tuples] + [(SD)-form dual over distinct tuples via q|H]. Settings:
  * p=10009, g=1;
  * split m∈{11,…,59}∖{7};
  * q∈(3400,4200] that are 60-rough (including composites 3721, 4087);
  * (A,y,h,K,v)=(7,5,1,4,3).

  Direct = 65022747.1072688, and non-distinct + dual = 64976068.8711 + 46678.2361 = 65022747.1072672: agreement to
  1e−12 relative, with 16 nonzero dual hits.
  * Also checked with K=1, m≤41, q∈(1700,2300] (dual −8309.75, exact agreement).
  * Two other parameter sets had no dual hits; for them direct equals the expansion.
  * Composite rough q gave no dual hits in these ranges, so that branch is covered only by the (identical) algebra.
* **(11).** For N=11·13·17 and t=5, h=2, A=7, both sides equal 2.56100150325.
* **Model contrast (illustration only).** p=1000081, 20 split m∈(300,600), 43 primes q≈20000. The median of |S_q(1)|/2B
  is .52 for the ±1 model and .14 for the actual roots. Toy scale, not evidence for (SD).

## 4. Critique and challenges

* **C1. What (SD) really asks.** Per (q,z) the list needs only |S_q(z)|≤MT^{−260}, a saving of M^{o(1)} on an m-sum of
  length ≍M/log M. (SD) asks for M^{δ} in a 2k-th moment, i.e. M^{δ/2k}=exp(Θ((log M)²/log X)) per value. In a random
  model the off-diagonal is ≈QM^{k}, so (SD) is weak relative to heuristics. The note's "Limit" paragraph is
  accurate.
* **The obstruction is unchanged.** The phases hν/(qm) are real parts of Heegner points of discriminant −16pg at height
  ≈2√(pg)/(qm)=p^{.45+o(1)} (reviewer's Assessment). This is the SMOOTH §8 root-position barrier: (SD) re-encodes it
  with p entering only through roots mod m, and does not reduce it to a known estimate. §4.1 points this way but should
  say it plainly (prior F2).
* **C2. Falsifier screen.**
  * The ±1 model is the right falsifier for root-agnostic methods.
  * For actual roots, the near-resonance at z needs integers z+jq, |j|≤Δ, that are roots mod ≫M^{1−o(1)} primes. That
    forces Δ≥M^{1−o(1)}/k, which destroys phase alignment.
  * So I see no structural falsifier of (SD) at actual roots. It remains possible that a reciprocity coupling, as in
    prior review C3, defeats (RL) at a special p; (SD) does not see q-roots, so this falsifier is now moot for (SD)
    itself.
* **C3. Mixed variants.** §§1–3 are written with the old T and η, and §§4–5 with the variant. §1's justification of A,K≤T
  ("factors of log size ≤L e^{−w^.98}") is false under the variant T unless η is also doubled. §4 says so ("This still
  absorbs…"), but a reader of §1 alone would not know it.
* **C4. The anchor appears in every step i≥2,** but §5 item 1 says "at the steps with anchors". If some step lacks an
  anchor, the SMOOTH (5) lower bound is needed and fails in the variant (§2 above). Clarify that all i≥2 carry anchors.

## 5. Required fixes

* **R1 (§5 items 1–2; required, substance).** The variant medium range ends at exp(L e^{−2w^.98}), which is exactly
  SIDESTEP's upper-subinterval cutoff. Say explicitly:
  * SIDESTEP §1's "at least one of the m primes exceed exp(L/exp(2w^.98))" is deleted on both the s and u sides of §7,
    and is replaced by the anchor. That test is now unsatisfiable.
  * SMOOTH §4's "last block contains a prime above SIDESTEP's upper-subinterval cutoff" no longer holds. The anchor
    supplies the short-length floor, and the SIDESTEP §2 mass term for the upper subinterval is dropped.
  * "No other hits on (S,Z]" now excepts the anchor.
* **R2 (§0 Result; required).** Add that the fixed-length chain also needs the other SMOOTH/QUADRATIC inputs (Dirichlet
  GRH, the INTERSECT/SIDESTEP Hughes internals), and that it is SMOOTH's (1), ending at debt p^{.05+o(1)}. As written,
  the Result reads as if (SD) alone sufficed.
* **R3 (§0 Label; required).** Give per-part labels:
  * §2 PROVED;
  * §3 (7) and §4 sufficiency are PROVED *implications* ((RL)⇒(7), (SD)⇒(RL));
  * the §4 band masses are CONDITIONAL on GRH;
  * the necessity model is PROVED rel. PNT only if ±1 is put on all primes of the dyad, otherwise rel. GRH;
  * §5 CONDITIONAL.

  This subsumes prior F1.
* **R4 (§4 / §4.1; required).** Add one sentence (prior F2): (SD) is a re-encoding of the SMOOTH §8 root-position
  barrier (equidistribution of the real parts of Heegner points of discriminant −16pg at height p^{.45}), not a reduction
  to a known or standard conjecture.
* **R5 (§1, §5; minor).** Fix the notation collisions:
  * k (lift versus moment order);
  * h (frequency versus block width in §5.1);
  * T (two values; "lower cutoff X/T of SMOOTH (Q)" should read X/Z, prior F4);
  * H (dual versus QUADRATIC H(W));
  * m (anchor versus SIDESTEP's short variable).

  Also state "all i≥2 carry anchors" (C4).
* **R6 (§4; minor).** "One can use the proof below also for an individual dyad of the earlier labels when…" is vague.
  Make it precise or drop it.
* **R7 (§0 Review; required).** Replace "none" with this review and REVIEW_RECIP_OPUS.md, and apply prior fixes F3–F5.

## 6. Coverage

**Checked:**
* §4 and §4.1 line by line, including (8)–(10), the sufficiency proof and the necessity model;
* the exact replays in §3;
* §5 at the interface level against the cited SMOOTH, QUADRATIC and SIDESTEP passages;
* §0.

**Spot-checked only:** §§1–3. The prior review covered them.

**Not checked:**
* MESH §§2–5 internals;
* QUADRATIC §§2–4 (spacing handoff, centered moment);
* the INTERSECT (9) statement and its proof;
* the Hughes internals;
* the GLN line pins;
* any literature or priority question.

No asymptotic verification of (SD) is possible or claimed.
