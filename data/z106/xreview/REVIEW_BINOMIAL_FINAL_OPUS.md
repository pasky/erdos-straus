# Hostile review, final supplement: z106 BINOMIAL §7 (Opus, cross-lab)

Assigned range: **ef7af23f3..0725f8eac** (`notes/z106/BINOMIAL.md` §0, §6 bridge, new §7; `scripts/z106_binomial.py` `joint()`).
Earlier reviews of this note: `4951facf7` (REVIEW_BINOMIAL_OPUS) and `24c4e52cf` (REVIEW_BINOMIAL_R1B_OPUS). Reviewer: Claude Opus,
≈8 min, every replay under 1 s. No ES claim made or found.

## Verdict
* **Masks F, M and their exactness: CORRECT.** F is exactly the set of scaled-fall phases (10). M=D/D is exactly the set of
  (8) phases for these d₁,d₂.
* **Joint-phase bound (12): CORRECT.**
* **Asymptotic sharpness under joint failure: CORRECT** for the two specified masks and for chosen tower sets T.
* **12-tower example: CORRECT.** I checked it independently end to end at actual primes (below).
* **§5 last-exponent remark: TRUE, and holds for every z≥1.** The qualifier "for z large" is unnecessary.
* **Triage NULL, STATUS delta none: AGREE.** The note needs **no required change**; see the optional §0 edits below.

## Checks by hand
1. **Masks.** Every ℓ∈Q dividing A has χ_p(ℓ)=(ℓ/k)=+1, so there is no (+) strip on its powers. Also χ_p(A)=(p/k)=−1,
   so every d=2^gℓ^r (g≤z) has χ_p(A/d)=−1.
   The canonical scaling is w=gcd(d,P)=2^g, which divides a. The two fall cases (h=1 at w=2^g with g≤z, and h=2 at
   w=2^z) give F=4[0,z+1]T. h=3 is excluded since (3/k)=−1.
   (8) needs k | pd₁+d₂, i.e. v=−p≡d₂/d₁, and uv | A after cancelling the gcd. So M=D/D=[−z,z](T/T). Mixed failure is
   exactly vD∩D=∅. ✓
2. **(12).** Put U_j=[0,j]T, so 2U_{j−1}⊆U_j. Hence the new part of U_{j+1}, which is 2^{j+1}T∖U_j, lies inside
   2·(2^jT∖U_{j−1}). So the increments are non-increasing, the last increment is at most their average, and
   |U_{z+1}|≤(z+2)|U_z|/(z+1). Disjointness of vD and D gives |D|≤m/2. ✓
   The side remark F⊂8xM also holds: for g≥1, 4·2^g t/(8x)=2^{g−1}t/x; for g=0 it is t/(2x), and 2x∈D since z≥1.
   So |F|≤|M| always.
3. **Sharpness construction.** With R=2z+2 the F-intervals in each coset are Rj+[z+2,2z+3]. They are disjoint
   (z+2≤R), and the largest is Rs−2R+1<n.
   * v=2^{3z+3}∉F, because 3z+3<2R+z+2=5z+6.
   * v∉M. Different cosets give ratios outside ⟨2⟩. Same-coset differences are Ri+δ with |i|≤s−5 and |δ|≤z. Their size
     is at most n−5R+z<n−(3z+3), so the only possible match is Ri+δ=3z+3. That needs δ≡z+1 mod R, which is impossible
     for |δ|≤z.
   * The density (s−4)(z+2)/n→(z+2)/(2(z+1)). ✓
4. **Realization.** Take p≡1 mod lcm(840,2^{z+3}). Since v₂(k+1)=z+2, this gives v₂(A)=z and 2^z|P.
   p≡−k+4ℓ mod ℓ² gives v_ℓ(A)=1 exactly. The moduli are pairwise coprime. ✓ The scope caveat ("residual cofactor not
   controlled") is essential. A realized p may have further QR primes ℓ'>k dividing A, which enlarge the true T and may
   pay. So the sharpness concerns the **selected** T, as the text says.
5. **§5 last-exponent remark.** Let s→s′ be consecutive starts at maximal gap G, and take E=G and phase v=s′. Any start
   s″ with v−s″∈[1,G] would lie in (s,s′], so s″=s and r=G is forced. This works for every z≥1, and also when starts
   coincide or there is only one start (gap m). §6's k=103, z=1, phase 32 (13→32, r=19) is exactly such a case.
   **Optional fix:** drop "For z large".
6. **Union count.** m≤(z+2)|T|+(2z+1)|T|² is a valid necessary size condition for F∪M=Q. ✓

> **Erratum (z106, director):** In check 5 the backward interval is `[s,s′)` along the circle (including s), as needed for the conclusion. In the 12-tower replay below, the mixed test fails exactly at ±2 in exponent notation; the equality `|F|=3|D|/2` holds independently of the phase. Neither slip affects the verdict.

## Independent replays (`/tmp/rb/final.py`, `/tmp/rb/asym.py`; sympy; not committed)
* **The 12 towers, realized at actual primes.** I chose twelve primes ℓ>103 with log₂(ℓ mod 103) equal to the labels
  −16,…,28. For **each of the 51 phases** I built a prime p by CRT: p≡1 mod 1680, p≡2 mod 13, p≡−k+4ℓ mod ℓ² for all
  twelve, and −p≡2^v mod 103. At each prime I asserted v₂(A)=1, v_ℓ(A)=1, gcd(P,a)=2 and (p/103)=−1.
  * A paying exit was found at **all 51/51** phases using only these towers, each with an exact 4/p identity: 36 by
    (6) and 15 by (8).
  * The actual fall phases equal the abstract F mask exactly. |F|=36, |M|=49, and M misses exactly {2,49}.
  * Phase 49 (=−2) is paid by a fall. Phase 33 is paid by a mixed exit, and **no single-tower test** (d∈{1,2,ℓ,2ℓ} in
    (8), H|4ℓ² in (6)) succeeds there.
  * Note: here |F|=36 equals the (12) bound (z+2)|D|/(z+1) with |D|=24, although the mixed test does not fail.
* **Asymptotic construction, abstract.** I tested z=1,2,3 with two primes k each (k≡2^{z+2}−1 mod 2^{z+3}, k≡1 mod 105).
  This includes multi-coset cases such as k=7351 (m/n=7) and k=11551. In every case v∉F, v∉M, and |F|/m equals the
  predicted (s−4)(z+2)/n, e.g. 0.7377→0.75, 0.663→0.667, 0.6149→0.625.
* The lane script at 0725f8eac: `joint()` and `tower()` run and all their assertions pass (36, 49, 51, witness 33). My
  own set computation is independent of it.

## Required fixes
None.

## Optional
* O1 (§0). Update the Review line. It still says "subsequent work unreviewed"; cite `24c4e52cf` (R1B) and this file.
* O2 (§0 Final). Add "for selected towers T at Dirichlet-realized primes (residual cofactor uncontrolled)" to "attained
  even under joint failure".
* O3 (§5). Drop "For z large" in the last-exponent remark; it holds for all z≥1.
* O4 (§6, carried over). "F(k) log k ≫ k" should read "≍ k"; the conclusion is unchanged.
* O5 (labels, carried over). The 302445361 identity and the 12-tower set facts are exact certificates, not mere EVIDENCE.

## Triage / FRONTIER §6
NULL is defensible. The final missing step is the familiar one: forcing the actual −p mod k into a paid set at some k,
which is B2-type, and the note says so. If the orchestrator prefers BARRIER-SCOPED, **merge** it into the existing z59
ratio-criterion line (`Z59_CONVO.md` §7, "for some j ≥ 0, (p+3)/4+j has positive divisors a, b with ab dividing it and
a+b ≡ 0 …"). (8) is exactly that ratio criterion restricted to dyadic ℓ-towers. Something like: "(z106) dyadic-tower fall/ratio
masks at one window: sharp size bound (12), attained under joint failure; covering not forced → `notes/z106/BINOMIAL.md`
§§5,7". A new §6 line is not needed, and nothing reaches STATUS.

## Not checked
* Priority or literature for the discrete-log covering bounds.
* The z83/z84 comparison claims (`ES_JUGULAR.md`, `BUDGET_MULTI.md`, `SUMPROD_EXPAND.md` §§3–4) were not reread.
* Whether unrelated factors of the realized primes pay at the 15 mixed-paid phases; irrelevant, since everything was
  paid by the selected towers alone.
