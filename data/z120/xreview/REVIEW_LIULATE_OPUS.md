> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of z120 LIULIFT §§10–13 (Theorems G, H, I; §§12.2, 13)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/LIULIFT.md` lines 586–813, with §0 (lines 3–14), the §5 face table (169–179) and the script `scripts/z120_liulift.py`.

**Who and how:** I am the cross-lab reviewer (Opus) of this Astra work. I only read and ran checks; I made no edits.

**Coverage:**
- I re-derived the main estimates of G, H, §12.2 and I by hand.
- I replayed the author's script and wrote independent small controls in `/tmp/rv120`.
- I compared H with the Liu I §9.3 source it adapts (`25677126.md`), using the read-only cache.
- I spot-checked the REMDESC §17 comparison.

## Verdicts

| Item | Verdict | Severity of the issues found |
|---|---|---|
| **G** (§10.1–10.2), pointwise supply of (20) and (21) | **ACCEPT-WITH-FIXES** | local and cosmetic only |
| §10.3 twist and the "self-attack" bound | **ACCEPT** | — |
| **H** (§12.1), general and special forms | **ACCEPT** | cosmetic |
| §12.2, equivalence (26) and "only V survives" | **ACCEPT** | — |
| **I** (§12.3) | **ACCEPT-WITH-FIXES** | **local scope issue** (q must be the least nonresidue) plus cosmetic |
| §13 dependency map | **ACCEPT** | accurate as a map |
| Finite instances (§11, §12.2) | **CERTIFIED replayed**, with an independent second check | — |

I found nothing fatal. Nothing here is, or is claimed to be, a proof of ES. §13's statement "ES remains open" is correct.

## 1. Theorem G: pointwise supply at every large prime p ≡ 1 (mod 8)

**Checked, and correct:**

- **Burgess.** 1/(4√e) = 0.15163, so q ≤ p^{.152} eventually.
- **The translated form.** F(w + 4adj(M)u) = F(w) + 8q·u·w + 16q·uᵀadj(M)u, which is ≡ F(w) mod 4q. With w = 4adj(M)θ this gives F_* = 16q(u+θ)ᵀadj(M)(u+θ).
  - The upper bound is about 0.128Y, below Y.
  - The lower bound is 0.032·Y·λ_min/λ_max.
- **Genus bookkeeping.** I checked it independently.
  - For q ≡ 3 (mod 4) there is one genus. Every primitive form of discriminant −4q takes values in both odd classes mod 4. Direct case check: if a is odd, then c ≡ −a when b is even, and F(1,1) ≡ a + 2 ≡ −a when b is odd. Combining with mod q by CRT, every class represents v₀ = −p/d mod 4q.
  - For q ≡ 1 (mod 4): v₀ ≡ 3 (mod 4) and (v₀/q) = −(d/q) = −1. This matches the non-principal genus, as the note says.
  - χ_{−q}(v₀) = χ(−1)χ(p)χ(d) = (−1)(−1)(1) = 1. ✓
- **Exponents** (recomputed):
  - L = A^{.755}q^{.005} < A, since .245·.42 = .1029 > .005·.152.
  - The main term M equals A^{.51}q^{.01} and is at least A^{1/2}p^{.0042}, which beats the summed error p^{.002}.
  - Number of distinct r: q^{.51}A^{.51} = Y/Q. ✓
  - Square cutoffs: Y^{1/3} = Q^{.5033} < Q^{.51}, and Y^{2/3}/Q = Q^{.0067}. ✓
  - (21): .12 + 1.51·.572 = .98372 and .12 + .51·.152 − .49·.42 = −.00828. ✓
  - d-supply: d ≤ p^{.03}·d₀ ≤ p^{.106+o(1)}. ✓
  - a-sieves: progression lengths p^{.02} and p^{.14} against level error p^{.009}. In the squarefree variant, squares cost p^{.26−c₁}/d + p^{.13}. ✓
- **(22).** The local densities σ(l) are right: (2l−1)/l² at split primes, 1/l² at inert primes. The count k²∏σ ≤ k·2^{ω(k)} is right. The Fourier sum gives O(log²A/e) per gcd e, and Σ_{e|A}√e·A^{1/2}/e ≤ A^{1/2+o(1)}. The Weil–Estermann bound l^{(j+i)/2} matches A^{1/2}(A,h)^{1/2}. I checked the prime-power Kloosterman reduction only as a standard bound, not line by line.
- **Multiplicity of a value r across all classes.** Primitive representations correspond to b mod r with b² ≡ −q, at most 2^{ω(r)} of them, times at most 6 automorphisms; imprimitive ones sum over square divisors. So it is p^{o(1)}. ✓
- **No inert prime in a squarefree r:** an inert prime dividing F(v) divides v, so its square divides F(v). ✓
- **(A,C) = 1** costs one extra class mod 4Ql for each prime l of A. ✓
- **No averaging over p** anywhere. The thresholds depend only on sizes, so G is uniform in ℓ, d and z. ✓

**Fixes needed for G:**

- **G1 (local, §10.1, "q^{1/2+o(1)}" and "Yp^{−o(1)} ≤ r").** For a fixed ε, discarding reduced minima below q^{1/2−ε} only gives eigenvalues in q^{1/2±ε}. That gives r ≥ Y·q^{−2ε}, and the count of r loses a factor q^{−ε}. To reach Y·p^{−o(1)} you need ε = ε(p) → 0, which is allowed because Siegel holds for every fixed η. The margin .0042 vs .002 survives for ε < .014. Say this in one sentence.
- **G2 (cosmetic, §10 opening line).** "In §§10–13 it suffices for a *hard prime* that p ≡ 1 (mod 8)" never defines "hard prime". G and I use only p ≡ 1 (mod 8), and I's "relative density one" depends on what the reference set is. State the definition, e.g. "hard := p ≡ 1 (mod 8) here; this includes the Mordell-hard classes mod 840".
- **G3 (scope, used in §2 below).** G's proof never uses that q is the *least* nonresidue. Any odd prime nonresidue q′ ≤ p^{.152} works verbatim (Burgess is only used for the size bound). Worth saying, because I does depend on leastness.

**§10.3:** checked, ACCEPT.
- With λ ≡ 1 mod 4qA²d, the residue symbol (t_i/λ) equals the Jacobi symbol of λ mod r_i. Since r_i ≡ 3 (mod 4), the two roots ±λ_i have opposite symbols, so one t_i satisfies (−pt/λ) = 1.
- The integrality, coprimality and "λ divides exactly once" conditions for (1) at ps² all check out.

**Self-attack:** ACCEPT.
- h ≤ p^{−.03}A^{.49}q^{−.51} ≤ p^{.1758}.
- t ≡ −p and th ≡ 1 mod 4qA give 4qA | ph + 1.
- Each ph + 1 has at most 4 prime factors near p^{.28}, so fewer than p^{.177} choices of ℓ can return.

## 2. Theorem H, §12.2 and Theorem I

**(23), the completion test at x.** I re-derived it from (ty − px)(tz − px) = (px)², using p ≡ 4x mod t and p ∤ x (true because x ≤ 3p/4).

*Independent control:* brute-force search of 1/y + 1/z = t/(px) against the (23) test, for all primes 5 ≤ p < 400 and all t ≤ 2p with 4 | p + t: **0 mismatches in 6942 cases.**

**H, general bound:** ACCEPT.
- The nine-coordinate encoding matches Liu I §9.3 (9.8).
- The genuine new step is d = (t, N(V)), which may be a proper divisor of t. It is handled correctly: d divides Δ, and Δ does not depend on n.
- Δ = 0 forces i₀ and j₀ both odd, hence of absolute value 1, hence U = V or U = V⁻¹ as rationals. I also checked the near-degenerate case where U = V² as rationals: then Δ = ±2, which forces d = 1.
- Y ≫ D^{1/9}, because the positive labels sum to 9 (to 3 per side for a Type II row).
- The surviving fraction is (1/D + 1/Y)·(average of τ(Δ)²), which is ≪ D^{−1/9}·polylog. Hölder against the tenth moment of τ(N(U)) then gives D^{−1/10}. ✓
- The divisor-moment lemma is the standard Landreau-type grouping plus binomial root densities. The argument is adequate, though I did not check every constant.

**H, special case** (V = 4qA², A ≥ X^{.42}, D = X^{.03}): ACCEPT.
- Choosing the largest of the three j = 2 coordinates gives Y ≥ X^{.14} ≥ D.
- All four exponent pairs (2,2), (1,2), (0,2), (−1,2) give Δ ≠ 0 unless U = V.
- The total is X^{1+o(1)}·(X^{−.03} + X^{−.14}) = X^{.97+o(1)}. ✓

**§12.2:** ACCEPT.
- (26) is correct: multiply by the unit 4qS² and use 4qARS = p + t.
- Neither V nor V⁻¹ can be a Type II ratio, because that needs 4qA² | x, contradicting (A,C) = 1. ✓
- The hypotheses of H are met on G rows: (t, N(V)) ≥ d ≥ p^{.03} ≥ X^{.03} and A > X^{.42}.

**Theorem I:** the estimates are right.
- **Large-q discard.** p must be a square modulo every odd prime up to .002L, costing about exp(−.0014L/log L) ≪ L^{−3}, with modulus X^{.002}. ✓
- **(29).** The BT modulus is below X^{.45}. The halving per prime of P_q not dividing A gives exactly W_q(A)·2^{−π(q)}. ✓
- **m-range.** 4qA²/Y = 4q^{−.51}A^{.49} with .49·.42 = .2058, so X^{.20} < m < X^{.211} and there are O(1+B) dyads. ✓
- **(31).** Sieve lengths X^{.069} and X^{.034} against level error X^{.01+o(1)}. ✓
  - Starting the sieve at w = 5 correctly avoids the degenerate case 1 + ρ(3) = 3. ✓
  - Sieving only at primes not dividing m is correct; roughness of r says nothing at primes of m. ✓
  - The expansion of W_q, with weights c(w) ≈ 1 below q and O(1/w) above, and the pointwise cutoff b > X^{.015} (where b/(b,P_q) > X^{.01}), are correct. ✓
- **(32)** is the standard Hall–Tenenbaum-type mean of a multiplicative function. ✓
- **(30).** At σ = 1 + 1/L, the truncation error is O(1) and |L(σ,χ)| ≪ log 2q. Only an upper bound is needed. ✓
- **Bookkeeping of e^{S_q}.** The factors are e^{−S_q}·e^{2S_q} = e^{S_q} ≪ L log 2q. The final sum Σ_q 2^{−π(q)}(log 2q)^{C₁+1}/q converges, giving X(1+B)/L². ✓
- **No averaging leak.** H and I are explicitly density statements over p. G is pointwise. Neither is used outside its own scope.

**Fixes needed for I:**

- **I1 (local scope; §12.3 heading "Closing the unchanged-label loophole for G", and §0 "Third pass").** The convergence over q comes from the factor 2^{−π(q)} in (29). That factor is the *least*-nonresidue condition: p must be a square modulo every prime below q. By G3, the same construction works with any odd prime nonresidue q′ ≤ p^{.152}.
  - H already excludes *changed* labels for every q′, since its union is over all positive q.
  - But I's bound for *unchanged* labels at non-least q′ loses 2^{−π(q′)}, and the sum over q′ becomes roughly X(1+B)(log Q₀)^{C₁+2}/L². That is useless for q′ up to a power of p.
  - So I closes the loophole for G **as stated, with q least**, not for the obvious variant of the G family.
  - Required fix: one scope sentence. Optionally add the strengthening that the union over q′ ≤ exp(L^{c}) is still o(X/L), but only if C₁ is made explicit.
- **I2 (cosmetic, density wording).** Several places say "density-one": the §12 intro, the WAVES line 23 export ("fails on a density-one set"), and §0.
  - It should read "relative density one among primes ≡ 1 (mod 8)".
  - It should give the exceptional count: ≪ X(1+B)/L², i.e. O(X log L/L²) in G's actual boxes, plus X^{.97+o(1)} from H, plus X/L³ from large q.
  - Infinitely many exceptions are not excluded, and §12.2 exhibits one.
- **I3 (cosmetic, notation).** L is used for log Z (§2), for the box side (§10.1) and for log X (§12.3). C is used both for the cofactor and for a constant in the m-range. B is used both for H's B(K) and I's width parameter. Rename locally.
- **I4 (cosmetic, statement of I).** I does not require (a, 2qℓ) = 1, d ≤ p^{.12}, or that r is squarefree or split. That is fine for an upper bound, and the note says so. It is worth adding that the bound depends on c₀ only through δ < c₀.

## 3. Replays

1. **Author's script** (`ulimit -v 1800000`, timeout 300): passes all eight §7 rows, the §11 two-prime instance, the two §11 r-rows ("divisor residues 64 / 384", direct miss), and the §12.2 exceptional repair.
2. **Independent re-encoding of the §11 rows** through (23): I enumerated the whole set U(x) (486 and 7290 rationals) and found **no** U with t | N(U), agreeing with the script's divisor-pair test. I also checked:
   - Q^{1.51}/r = 1.0047 and 1.0051;
   - p^{.14} < 199 ≤ 2p^{.14}, p^{.28} ≤ 33013 ≤ 2p^{.28}, p^{.03} ≤ 9 ≤ p^{.12}, by exact integer powers.
3. **§12.2 instance through (23):** (t, N(V)) = 9 and t ∤ N(V). U = 4q(AR)² lies in U(x) and t | N(U). So this is a genuine changed-label exception of exactly the kind H allows (X^{.97} exceptions), with no conflict.
4. **Least nonresidue in the examples:** `certify_11` checks p ≡ 1 (mod 840), which makes 2, 3, 5, 7 residues; that 11 is a nonresidue; and primality by a Lucas certificate, with trial division of the small factors. So q = 11 is indeed least. ✓

## 4. Dependency on earlier sections

- G uses only (1) from §1, which I re-derived for f = t, g = q.
- §10.3 uses §2's lift.
- H re-derives the §5 direct face inside §12.1, so it is self-contained; this is confirmed by control 1 above.
- I uses only H and §12.2. G is used only for the non-vacuity remark.
- No result from A–F is used, matching the §13 table.
- The REMDESC §17 comparison, k ≪ (dℓ)^{2+ε}/B with B about ℓ^{1/2}, matches the paraphrase "A²q^{3/2}". It is an Assessment, not a dependency.

## 5. Residual uncertainty and what I skipped

- **Checked as standard interfaces, not re-proved:** the Weil–Estermann bound at prime powers inside the Fourier step of (22); the lower fundamental lemma and the fixed-dimension upper sieve; the Landreau-type divisor lemma; Siegel; Burgess; class number upper bounds.
- **Skipped:** §§1–9 apart from (1), §2's lift and the §5 face table. That includes Theorems A–F and the proposed §6 STATUS delta.
- **Also skipped:** an empirical test of H's D^{−1/10} rate, which is not meaningful at feasible sizes; Lean builds and bulk searches.

**Net:** §§10–13 are correct as stated for q equal to the least nonresidue. The required changes are G1, I1 and the definition of "hard prime" (G2); the rest is wording. The proposed triage (BARRIER-SCOPED, no STATUS delta) is appropriate.
