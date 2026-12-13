# Hostile review supplement: z106 BINOMIAL R1 + R1b (Opus, cross-lab)

Assigned range: **20507b466..ef7af23f3** (a16e96e18 R1, ef7af23f3 R1b), read via `git show`/`git diff`: `notes/z106/BINOMIAL.md`,
`scripts/z106_binomial.py`, `scripts/z106_binomial_adverse.cpp`. Prior review: `4951facf7:data/z106/xreview/REVIEW_BINOMIAL_OPUS.md`.
Reviewer: Claude Opus, ≈10 min, all replays <5 s. No ES claim made or found.

## Verdict
* **R1 wording (a16e96e18): FIXED and the added signed converse is CORRECT.** My R1 is resolved.
* **§4 phase lock and mixed exit (8): CORRECT.** (8) is the standard divisor-pair Type II test, as the note says.
* **§5 sharp threshold G, including small z: CORRECT** (exact cover of the QR circle; tight by construction).
* **§5 unbounded family (11) rel. Dirichlet: CORRECT.**
* **§6 positive-proportion miss rel. Brun–Titchmarsh + fixed-progression PNT: CORRECT** (an upper bound on an auxiliary
  sufficient hypothesis only; scoped as such).
* **§6 mixed example and C++ adverse scan: REPLAYED; EVIDENCE label is right.**
* **Scope/Triage NULL/STATUS none: AGREE.** No promotion. The R1b material is a sharp statement about one restricted test,
  and §6 shows that test is neither necessary for ES nor available for a positive proportion of primes.

## Checks by hand
1. **Signed converse (§2).** With K=4ab₊−a−b₊=cd: d/(ab₊)=(4−1/a−1/b₊)/c. c=1 ⇒ ≥2. c=2: (2/k)=1 ⇒ k≡7 mod 8 ⇒ a even;
   kj=8d+1 ⇒ j≡7 mod 8 ⇒ b₊ even ⇒ ≥3/2. c=3: k≡11 mod 12 ⇒ 3|a, and j≡11 mod 12 ⇒ 3|b₊ ⇒ (4−2/3)/3=10/9. So c≤3 with the
   negative sign forces d>ab₊ (a (+) strip hit at the first rise t₊≤L). For (−), h≤3 is exactly (5). ✓ The R1 condition
   "neither (3) nor (6) pays at the indicated cells (in particular if ES(p) fails)" is now stated correctly in both places.
2. **Phase lock §4.** 4dc≡−1 and 4dh≡−p mod k, as in R1. Raising r multiplies both by ℓ⁻¹. ✓
3. **(8).** c(d₁)+h(d₂)=k ⇔ k | pd₁+d₂. Cancel g=gcd (coprime to k since g|A). Then uv | A (coprime divisors),
   A(pu+v)/(ku) and pA(pu+v)/(kv) are integers (u,v | A, k | pu+v, (uv,k)=1), and 1/A+k/(pA)=(p+k)/(pA)=4/p. ✓
4. **§5 threshold.** k≡7 mod 24 ⇒ (2/k)=1, (3/k)=−1, a=(k+1)/4 even. ℓ | A and ℓ>k>a ⇒ ℓ∤P. Since ℓ|A, χ_p(ℓ)=(ℓ/k)=+1,
   so there is no (+) strip on this tower. χ_p(A)=(p/k)=−1 (4A≡p mod k) ⇒ every d=2^uℓ^r has χ_p(A/d)=−1. The only
   h≤3 are 1 and 2. h=1 at w=2^g, and h=2 at w=2^z (also =h=1 at w=2^{z+1} when u<z), give (10). Also d|A (2^z|P, 2^z|a),
   and k|A+hd ⇒ d|b. −p is a QR (k≡3 mod 4, (p/k)=−1), and log_ℓ(4·2^gℓ^r)=(g+2)D+r. The union of the intervals
   ((g+2)D, (g+2)D+E] covers ℤ/m iff E≥(max circular gap), including the singleton/coinciding-start cases. ✓ Sharp: every
   phase is realizable (below).
5. **Gap formula (11).** For β=D/m with (z+1)β<1 I checked all three wrap regimes ((z+3)β<1; (z+2)β<1<(z+3)β;
   (z+1)β<1<(z+2)β): in each, gaps are β and 1−(z+1)β, so G=max(D, m−(z+1)D). ✓ With β≈1/(z+2) this gives G≈m/(z+2).
   That equals the counting lower bound (z+2 starts × E ≥ m). ✓
6. **Family.** v₂(k+1)=z+2 ⇒ 2^z∥a. k≡1 mod 105 ⇒ k≡7 mod 24 and a≡2,3,4 mod 3,5,7 ⇒ (a,105)=1. D ranges over (m/n)·(ℤ/n)^×
   as the generator varies (units mod m surject onto units mod n). The count in an interval is φ(n)/n·len+O(2^{ω(n)}),
   which is positive since φ(n)≥n·2^{−ω(n)} and 4^{ω(n)}=n^{o(1)}, with n≥log₂(k+1)→∞. ✓
   CRT for p: the moduli k, ℓ^{E+1}, lcm(840,2^{z+2}) and the odd primes of a (all ∉{3,5,7}, ≠k,ℓ) are pairwise coprime
   units. p≡−k+4ℓ^E mod ℓ^{E+1} gives v_ℓ(A)=E exactly, and p≡2 mod q gives q∤P, so gcd(P,a)=2^z. ✓
7. **Positive-proportion miss.** On p≡1 mod M we have (p/k)=−1 ⇒ k>B. G≥m/(z+2)>(k−1)/(2(log₂k+2)) since z<log₂k, so
   G≥F(k). ℓ^F | p+k and ℓ^F<X give F(k)·ln k ≍ k (≈k·ln2/2; "≫" in the Vinogradov sense) ⇒ k=O(log X). Small moduli:
   Brun–Titchmarsh with q≤MX^{1/3} gives ≤(3+o(1))X/(φ(q)log X). Σ_{k>B}Σ_{ℓ>k}1/φ(ℓ^F) ≤ Σ2n^{−4}-tail →0. Large
   moduli: O(X^{1/4}log X) pairs × (X^{2/3}+1) = o(X/log X). ✓ This only bounds this sufficient hypothesis, not falls at E<G,
   which is how the note says it.

## Independent replays (`/tmp/rb/r1b.py`, sympy; not committed)
* Lane script at ef7af23f3: `tower()` asserts pass. The table c/h=(80,26),(47,23),(40,13),(75,63) is reproduced;
  80+23=103 and the (8) identity hold exactly at p=302445361. D=16, starts {13,32,48}, G=19; at E=18 phase 32 is missed,
  at E=19 nothing is missed.
* **Realised the §6 mixed example as an actual prime**, independently (CRT on k=103, 131^{19}, 6720, 13; first prime,
  49 digits): p≡1 mod 840, v₁₃₁(A)=18 exactly, gcd(P,a)=2, (p/103)=−1. There is **no** h≤3 fall at any d=2^uℓ^r, u≤1,
  r≤18, while (8) with u=2·131³, v=1 pays exactly. Same construction with E=19: the only fall is (u,r,h)=(1,19,2), which
  matches "r=19, g=2, w=2, h=2".
* **C++ adverse engine**: compiled and replayed at 5·10⁸ in 2.6 s → "no candidate", matching the note. The p filter
  (p≡1 mod 24, QR mod 5 and 7) is exactly the six Mordell classes mod 840. The sieve stores the least prime factor in
  uint16 (≤22361), and divisor generation is correct.
* **C++ row predicate vs lane `cells` (Python)**: re-implemented it with Jacobi on s and the prime-power test on
  d/gcd(d,a). Over all 64 836 (p,a) rows, p≡1 mod 24 prime <6000, the per-a scaled-edge set (orientation, d) agrees with
  `cells` with **0 mismatches**. This confirms the sign is automatic from the divisibility (−(s/k)) and that (d,P)=(d,a).
  The signed converse (d>ab, χ_p(d)=−1) was asserted on all 582 (+) hits.

## Required fixes
None.

## Optional
* O1. §0 calls the §4/§6 mixed example EVIDENCE. The 302445361 identity is an exact certificate; the E=18/19 phase
  statements are PROVED rel. Dirichlet. Only the C++ scan is single-engine EVIDENCE (now with an independent
  per-row predicate check at small range).
* O2. §6: write "F(k)·log k ≍ k" rather than "≫ k" to avoid misreading. The conclusion k=O(log X) is unaffected.
* O3. §0 Review line: add this supplement.

## Not checked
* The §5 remark "for z large one can choose a phase requiring the last exponent at a start followed by a maximal gap"
  (not needed for any stated conclusion).
* The comparison claims vs `notes/z83/ES_JUGULAR.md` §2 and `notes/z84/BUDGET_MULTI.md` §§2–3 (not reread). Priority:
  the threshold is a covering statement for discrete-log intervals, and I did not search the literature.
* No independent range replay of the C++ scan beyond p<6000 (predicate level). I did not test (11) numerically for z≥2.
