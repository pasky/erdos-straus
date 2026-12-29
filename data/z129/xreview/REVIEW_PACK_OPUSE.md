# Review of PACK §4 (Adversarial prime avoidance), commit a2adea26c — reviewer E (Opus, cross-lab, hostile)

**Verdict: ACCEPT-WITH-FIXES** (minor fixes only; no mathematical gap found). No CLAIMED proof of ES. No major flaw.

## Coverage
* **Read:** `notes/z129/PACK.md` at a2adea26c (the whole note; §4, the new §0 Result line and Limit line closely), and the commit diff (10 lines, PACK only). As instructed, §§1–3 are taken as **input**. They are not re-audited.
* **Hand-checked (paper and pencil):** the monotonicity sandwich; the packing ⇒ lower bound step; the ordering bounds `x≤3p/4`, `y≤2px`, `z≤pxy`; the slot-pattern count and the nonvanishing of the Laurent polynomial; the Markov exceptional set; that the packed triples lie in the restricted subcollection; and small-prime sanity examples.
* **Citation pinned:** Elsholtz–Tao, arXiv 1107.1010v5, Thm 1.1. It gives `Σ_{p≤N} f_I(p) ≪ N log²N loglogN` and `Σ_{p≤N} f_II(p) ≪ N log²N`. The remark in v5 says an earlier version claimed the f_II bound with an extra loglog. The corollary gives `Σ f(p) ≪ N log²N loglogN`.
* **Not checked:** §§1–3 (assumed); the uniformity of the dyadic-to-global "almost all"; the published-journal text of Elsholtz–Tao, as opposed to arXiv v5. No computation was run.

## Line-by-line
1. **Definition.** The blocking number is a minimum hitting set by odd primes ≠ p. It is ∞ if some triple has support ⊆ {2,p}, and 0 for the empty collection. It is well-defined, since the collection is finite. It is monotone under inclusion, so the claim for "any intermediate collection" follows from the two endpoint bounds. ✓
2. **Lower bound.** §3 gives ≫_K U³/V^B retained triples. Their sets of odd primes ≠ p, the primes of gdjC, are pairwise disjoint. Each set is nonempty, because x = gdC > 1 is odd and p ∤ x. So any odd prime ≠ p hits at most one packed triple, and blocking ≥ #packed = (log p)^{3−o(1)}. ✓ The packed triples are squarefree Type II: y = p·gdj and z = p·gCj, where gdjC is squarefree with v₂ = 1 and p ∤ gdCj. ✓
3. **Support ⊆ {2,p}.** Sort x≤y≤z.
   * 3/x ≥ 4/p gives x ≤ 3p/4.
   * 1/y+1/z = (4x−p)/(px) ≥ 1/(px) gives y ≤ 2px.
   * The positive remainder has denominator dividing pxy, so z ≤ pxy.

   Hence each slot is 2^a p^b with a ≪ log H and b ≤ 4 (z ≤ 9p⁴/8). The note's b ≤ 5 is safe. That gives O(log³H) patterns. In 4 = Σ 2^{−a_i} p^{1−b_i}, the p⁰ coefficient is Σ_{b_i=1} 2^{−a_i} ≤ 3 ≠ 4. So the Laurent polynomial is nonzero, and after multiplying by p⁴ it has degree ≤ 5, hence ≤ 5 roots per pattern. ✓

   This step is not vacuous: 4/3 = 1+1/4+1/12, 4/5 = 1/2+1/4+1/20 and 4/7 = 1/2+1/28+1/28 (all checked by hand). So the blocking number is ∞ at p = 3, 5, 7, and the "almost all / large p" scope is genuinely needed.
4. **Upper bound.** Every solution is Type I or II: p | xyz, and p cannot divide all three slots, since 4 = 1/a+1/b+1/c is impossible. So f(p) is controlled by f_I and f_II. On the dyad the mean of f over primes is ≪ U³V. Markov at level U³V² leaves ≪ H/(UV) = o(π(H)) exceptions. Choosing one odd prime ≠ p per solution gives blocking ≤ f(p) ≤ U³V². ✓
5. **"In particular".** With ⌊(log p)^{3−ε}⌋ < c_K U³/V^B for large p, no such set hits every restricted triple. The adversary may choose the set after seeing p, and no size limit is placed on its primes. ✓ This needs the fix in F2 below.
6. **Exceptional sets.** The union of the §§2–3 exceptions, the O(log³H) patterns and the Markov set is o(π(H)). ✓

## Required fixes (by location)
* **F1, §4 ¶1 ("no other odd prime through (log p)^K").** The construction excludes odd primes ≤ Y = (log H)^K. But (log p)^K > Y for p ∈ (H,2H], so primes in (Y, (log p)^K] are not excluded. Fix: run §§1–3 with K+1, which works because U^{K+1} ≥ (U+log 2)^K eventually. Also say that K < 100 follows by monotonicity.
* **F2, §4 ¶1 "In particular" sentence and §0 Result.** Say "a set of odd primes other than p". Forbidding p kills every solution, since p | xyz always. Forbidding 2 kills every restricted (Type II, even y,z) solution. As written, "an adversarial set of primes" is false.
* **F3, §4 ¶2 upper bound.** Pin the version: Elsholtz–Tao arXiv 1107.1010v5, Thm 1.1 and the corollary/(1.4). Add one clause that every solution is Type I or II, as in item 4. Spell out the Markov step: mean ≪ U³V, exceptions ≪ H/(UV).
* **F4, §0.** The §4 Result line should mention the restricted-subcollection strength or point to §4. STATUS delta: no separate row for §4; at most a half-clause in the PACK row ("blocking number (log p)^{3+o(1)}, sharp").

**Advisory, outside §4 scope.** The last sentence of §3 ("Type II … by U³V on almost all primes") is correct only with the v5 bound Σ f_II(p) ≪ N log²N. With an earlier-version loglog bound it would need U³V². Pin v5 there too.

## Substance and triage
§4 is a short **corollary**: the packing lower bound (disjointness turns the packing size into a hitting-set lower bound), a trivial one-prime-per-solution upper bound, and a 3-line lemma on {2,p} supports. It is correct and the exponent 3 is sharp. It adds a clean adversarial reformulation, but no new ES content beyond PACK §§1–3 and Elsholtz–Tao.

* **Triage:** fold into PACK's RECORD-class row. It is not a separate HEADLINE or RECORD, and needs no new STATUS line.
* **Labels:** "PROVED rel. §§1–3 and Elsholtz–Tao (arXiv v5 Thm 1.1)" is appropriate. Ineffective, almost-all-p scope: no claim at any given p (it fails at p = 3, 5, 7).
* **Falsifiers:** consistent with F1–F4. In particular it says nothing at specified or exceptional primes.
