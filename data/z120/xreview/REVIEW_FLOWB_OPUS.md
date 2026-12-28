> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of FLOW.md §§9–12 and §§14–18 (z120)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`. **File:** `notes/z120/FLOW.md`, plus `scripts/z120_flow_{masks,switch,centers}.py` and `scripts/z120_flow_orbit.c`.
**Scope:** §§9–12 and 14–18, with their claims, quantifiers and scripts. I took §§2–8 and 13 only as interfaces; another reviewer covers them.
**Reviewer:** independent cross-lab reviewer (Claude), checking Astra-authored work.

## Overall verdict

I found **no fatal error**. There is one local algebraic error (§15.3), whose conclusion survives once the formula is corrected. There is one exposition gap in a new lemma (§17.3, cuts with the two anchor sets in different charts); the lemma is plausible and I could close it at the interface level. The rest is cosmetic. I checked the claims against what the notes actually say, and found no "ES proved"-style overreach. The scopes are stated precisely throughout: restricted subgraphs, supplied labels, density statements.

| Section | Verdict |
|---|---|
| §9.1 whole-slit mask (15) | **ACCEPT** |
| §9.2 mask (16), bound (17), its cost | **ACCEPT** |
| §10 supply surviving both masks (10.1–10.4) | **ACCEPT** (relies on interfaces) |
| §11 only the gap 1, for infinitely many p | **ACCEPT** |
| §12 | Assessment only; no claims beyond scope |
| §14 exact price of restoration | **ACCEPT** |
| §15 Type I one-orbit switch | **ACCEPT-WITH-FIXES** (§15.3 second bullet) |
| §16 density < .95, and the C check | **ACCEPT** |
| §17.1–17.2, 17.4–17.5 | **ACCEPT** |
| §17.3 short returns through prescribed marks | **ACCEPT-WITH-FIXES** (exposition of the mixed-chart cut step) |
| §18 second mask | **ACCEPT** (cosmetic note on (32)) |

## Replays performed (one process, ulimit, short timeouts)

- **`z120_flow_orbit.c`** builds cleanly with `-Wall -Wextra -Werror`. Output: straight `311155725829`, mixed `266814809195`. Both match the note.
- **`z120_flow_switch.py`:** at 3361 there are 13 primitive Type I tuples, with 0 straight, 0 mixed and 0 `II₁`. At 7681: straight 1, mixed 2. At 31081: mixed 2. All as claimed.
- **`z120_flow_centers.py`:** all 12 primes agree. At 3361: 28 marks, 4 crossed and 4 same-tape pairs, minimum max(h,l) = 25. At 241: no same-tape hits.
- **`z120_flow_masks.py`** (run from the repository root): zero misses at every p≡1 (12) in the panel, including all 14 (★) zeros; 2 misses at 17. The avoiding winding-3 words at 241, 409 and 3361 and the 420001 progression all reproduce.
- **`z116_windsemi_pressure.py`:** its output diffs clean against the stored file. I also ran the §13 integer loop (7.6 s): `10026051601 10030854518`. That reproduces the numbers only; whether the loop is the right inequality is for the §13 reviewer.

Independent small controls (my own scratch code):
- **§11 matrices:** checked for r = 2…39 and on four Q values. Identity X₂₁ = pX₁₂ holds on the degree-3 word; also holds for the degree-2 word at all p≡10 (13) below 5000.
- **§15 straight theorem:** I enumerated all Type I tuples for primes p≡1 (4) below 6000. Among 248 primes with a straight match, only 37, 2917, 4357 and 4909 fall outside (21). The first three are the n=1 family p = m²(b−a)²+m−1. This fits an O(X^{1/2+ε}) exceptional set.
- **3361, by a direct enumeration:** no (22) solution, no (21) k, no n=1 case. 7681 has k=6 in (21) and (2,13,74) in (22). 31081 has (2,13,299).
- **§15.3 identities:** tested with exact rationals (2000 random cases each); details under §15 below.
- **§16 constants:**
  - B^{15/16} = 62757 and log B = 11.78.
  - Straight tail = 0.00118, under the claimed .002.
  - Mixed tail = 0.327 at the true log B (0.336 with log B rounded up to 11.9), under .337.
  - The constant in R(u) ≤ 2u^{1/32} is 1.930 < 2, and 13³¹ < 12³² holds.
  - The summatory bound for 2^ω on q≡7 (8): the worst ratio to x(log x+5)/16 over B ≤ x ≤ 2·10⁶ is 0.695.
- **§18.1 partners:** at five primes near 10⁷ (P=20, R between 27 and 51), every option has at most one partner. Every self-match satisfies q | p+4h².

## Section-by-section

### §9.1 — ACCEPT
- **Exponent bound:** u² ≤ mkab ≤ (p+1)/3 follows from p ≥ 4mkab−(ab+1) ≥ 3mkab−1. So u ≤ ⌊√p⌋.
- **Case analysis:** if u≥2, the first B uses (15); if u=1 and v≥2, the second B (row (2,−3)) does; u=v=1 forces p = 3b−1. This is correct. Reversal and τ do let you choose k≤m and a≤b independently.
- **Rows:** the script's row encoding (−c, d−2c) for the reflected reverse matches the conjugation P̄B⁻¹.
- **Closure:** splicing, products, reversal and Fricke all preserve one-tape avoidance, as claimed. The scope disclaimer (Type I, new edges) is correct.

### §9.2 — ACCEPT
- **Tile intersection:** the real-part bound gives (2i−1)(2j−1) < p.
- **Unit digits:** the iterate identity 1/(1−φ₁(x)) = 1+1/(1−x), together with φ_h ≤ 1/3 for h≥2, forces J₀−O(1) unit g digits.
- **Overlap case:** a unit-run tape has |entry| = 2n+2. I checked this for n=0 and n=1; divisibility by p then forces huge winding.
- **Implicit step:** it is never said explicitly that φ-iterates stay below 1, so u < p/2; this is harmless.
- **Cost:** the O(√p log p) deletion cost (per-tile crossing mass, ≤ √p labels per tape) is fine.

### §10 — ACCEPT, relying on interfaces
Checked:
- (18) via the x₀-coefficient b + J₀(a−b) = b/D + O(1).
- The margins M < i < p/2, since i − M ≍ p/J₀².
- δ′ = (1−2ξ)δ from the cylinder count.
- §10.2: every prefix row has ratio 0, in (−1,0), or above 1, while the reflected forbidden rows have ratios in (0,1). The (2h,1) and (2,−3) cases are excluded through |d| and the A B A start. The H-uniformity of ≪ comes from (18).
- §10.3 arithmetic: δ′ > 36/55 at ξ = 1/10; 36/55 − 19/220 = 25/44; the ratio p^{−3/220}.
- §10.4: the exponent δ′ − 3/22 − ξ, network disjointness via opposite f ranges, and the claim that a path uses exactly one middle.

**Reliance:** the compactness, no-horizontal-row and clearance arguments are *transported* from `MINWIND` §8.2 and `EISEN` §11 Step 3 to x near 1. I read MINWIND §8.1–8.3, and the transport is plausible. I did not re-derive the EISEN §11 Step-3 convergent and height argument with J₀ growing.

### §11 — ACCEPT
- **Congruences:** 24·numerator ≡ 16p+9 (mod Q) holds; an odd product of primes ≡7 (24) is ≡7 (24).
- **p > N³** follows from p ≡ 1 mod 2^t with 2^t > N³.
- **Linnik:** log p = O(k log k).
- **Fricke symmetry:** gγ = γᵀ checks out, and "g restriction identical by reversal symmetry" is right, because ρτ maps the path to one with the same f word.
- **Count:** prefix-incomparability via A B A^r B, and the 2^{k−1} subsets, are correct.

### §14 — ACCEPT
- **(14.2):** the bottom-right entry of A^jB^JΔA^IB^i is 1 − 4Ii − 4Jj − 4pij + 16IJij, which gives exactly Ii + Jj = (4IJ−p)ij. The strict-inequality contradiction is correct. Distinct slits follow from v < p.
- **(14.3) coincidences:**
  - a = b forces a|d, hence e ≤ 2, against e ≡ 3 (4).
  - On the r = u and 4ur ≡ u+r branches I verified that b = 1, e = k+m and 2u, 2r > e.
  - The shadow nesting [p/(2u), p/(2u−1)] ⊂ [2s−1, 2s] holds iff e < 2u and 2s < e. The ρτ symmetry step gives k<m and m<k, a contradiction.
- **Fricke converse:** WγW⁻¹ = γ⁻¹ ⇔ z = py ⇔ ΔγΔ⁻¹ = γᵀ. (γW)² = −pI. Since γWγ = W, γW exchanges O and γO.
- **Part 1** (boundary circles; terminal segments survive since p/(2i) and p/(2i−1) are not g vertices): checked at the reasoning level only.

### §15 — ACCEPT-WITH-FIXES
- **15.1:** checked the Jacobi argument ((D/e) = −1 and (D/(4D−1)) = 1), the mixed reduction to (22), and the converse. Also mN = S − cL, L/e < 1, the n=1 family, H ≥ 0, and the H=0 case giving (21) with (★) triple (1,b,k).
- **15.2:** checked (24) by expansion, the descent invariant, the resultant argument, the exponent bookkeeping for j≥3, and both j=2 subcases.
- **15.3 — local error (FLOW.md:586–590).** The displayed identity for fixed k,z,V is wrong. The correct one is

      [4kH² + z − 4kVzH]·m = 4kV(V−1)H + 4kVz − 4kH − V − 1.

  The note omits the −4kH term. In exact-rational tests the displayed formula fails the defining constraint mN = S − cL in all 2000 cases; the corrected one satisfies it in all 2000.

  **Impact: local.** The right side is now 4k(V²−V−1)H + 4kVz − V − 1. This is still a nonzero polynomial, since V²−V−1 has no integer root, so the resultant argument stands.

  The exceptional case k=V=z=1 must also be redone. As written, (2H−1)²m = 2 is wrong. The correct equation is (2H−1)²m = −2(2H−1), i.e. (2H−1)m = −2. That is impossible for positive m, so the case is excluded more directly.

  The first bullet's identity is correct. So is the value of its right side at the bracket root, m/(4kV²) + 2 − 1/V + 4kV(V−1)/m > 0.

  **Fix:** correct line 588 and the exception sentence on line 590.

### §16 — ACCEPT
- **Weights:** the relative-density weights φ(gcd)/φ(d), and (25) including the 2^{ω(q)−ω(J)} class count, are right. The compatibility conditions G | q+1 and J | 4k²−1 are right. So is φ(4km) = 4φ(k)φ(m), since exactly one of k,m is even.
- **Limit argument:** taking the cutoff to infinity correctly yields "upper density ≤ the full series"; the Brun–Titchmarsh constant only multiplies tails that vanish.
- **Tails** (k > X^{0.1}, q > X^{0.1}) are fine.
- **C integer safety:**
  - z ≤ 192 whenever the mask passes, since g and t are coprime.
  - w·z ≤ 1.2·10¹⁶ and d ≤ 9·10¹⁵.
  - The straight terms are each ≤ unit+1.
  - The per-q increment is ≲ 8·10¹⁵.
  - All of these fit in uint64. Asserts stay active (no NDEBUG). The mask indices r = q mod 105 and s = k mod 105 compute J and gcd(km,105) correctly.
- **Arithmetic:** the total .312 + .267 + .002 + .337 = .918 < .95.

### §17 — ACCEPT, with one exposition fix
- **17.1:** j_u ≤ s ⇔ e > 0, and 2s < p/(2u−1) ⇔ e < 2s. In the simultaneous case, k ≤ m and v = 1 lead to a = b, which is excluded. Checked.
- **17.2:** checked qe = p + 4hl, the converse b = (pd+a)/q, and that L·L·(ad)·e ≪ pP² yields one factor ≤ p^{11/32}.
- **17.4:** t | h+l with uniqueness mod 4hl; the edge count ≤ P·p^{o(1)}; Caro–Wei; the two neighbor-selection bullets; and the averaged bullet 3, which is correctly labelled "not for a specified prime".
- **17.5:** the v = 1 exclusion (j_u = s, so the mark does not exist) is correct, and the script asserts it.
- **17.3 — exposition gap (FLOW.md:693–697).** The case split is correct as I reconstruct it:
  - (i) if, in one chart, both sides of that chart's retained set have ≫p^{δ₁} labels, then MINWIND §8.1 expansion gives B ≫ p^{δ₁};
  - (ii) otherwise both S and Sᶜ contain ≫p doubly compact cells, so (13) at constant R gives B ≫ p/A.

  Two things are only sketched:
  - the claim that MINWIND's retained set S has ≫p labels, which is a new counting claim covering all three conditions, with their thresholds fixed in MINWIND's order;
  - the claim that chart-local expansion gives cut weight in FLOW's measure w (each walk crossing gives a strong segment of weight ≫1).

  **Fix:** state this as a lemma, with the order of constants (η, ρ, ε, R) and the strip count for condition 3. Also flag that the margin δ₁ > 1/2 (0.516) is what makes the O(√p log p) forbidden mass negligible.

  **Dependency:** the exponents 89/736 and 291/736 require §13. With WINDSEMI's 9/11 one still gets δ₁ = 45/88 > 1/2, so the qualitative §17–18 conclusions do not depend on §13.

### §18 — ACCEPT
- **18.1:** partner uniqueness (also checked numerically), the self-match ⇔ q | p+4h², R = p^{o(1)}, and the orientation argument on a multigraph of maximum degree two (including double edges) are all correct.
- **18.2:**
  - The same-tape case is excluded, since s = vw/t ≤ RP < p/(4P).
  - The (31) events cover every interleaving, using s − j_h ≫ p/(P²R).
  - The second family identifies as the reversed, exchanged f-A slit after A^lB^t. I checked (30) ⇒ (7).
- **18.3:**
  - The two-digit approximation bound works out (coefficient 2ha − b = b/D + O(1/n)).
  - I checked the y-formula behind (32).
  - The reflected-reverse rows have ratio 2a/(4a(b+1)−1) ∈ (0,1) and (8ab−2a−2)/(1−4ab) < −1.
  - I traced all four arm families against both lines of (31) and against the whole-B mask.
- **Cosmetic (FLOW.md:759–762):** (32) is displayed with margin 2, but it is used against bounded shifts of unspecified size. The text says the true margin is ≫p/(PR)². Display it that way, or as "> c + 2" with c the shift bound.

## Other cosmetic or form points
- In the §9.2 survival argument, say explicitly that "u > M" refers to the actual upstairs exponent and that u < p/2 follows from k/a < 1.
- §14.1 "finite tests": say which inequalities are checked at 3361 (1120.7 < 1400 < 1680).
- Headline header: the label and scope are accurate. The triage BARRIER-SCOPED for §§9–11 and 14–18 is appropriate. FLOW §0 still says "Review: none"; it is correctly owed and should cite this review once filed.

## Explicitly skipped or not independently verified
- §§2–8 and §13 geometry and pressure, used only as interfaces. I replayed only the §13 integer loop.
- The transport of `EISEN` §11 Step 3 and `MINWIND` §8.2 to the J₀-, h- and (h,n_h)-shifted anchors in §§10.1, 17.3 and 18.3: plausibility only.
- No dual-graph or cell simulation, so the topological assertions (generic geodesics, boundary circuits, lifts) were checked by reasoning only.
- No Lean, and no bulk censuses. The Type I enumeration at 3361 remains single-engine apart from my partial independent check.
