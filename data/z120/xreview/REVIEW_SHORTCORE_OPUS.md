> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of SHORTCORE (z120): the 5/14 positive decoder, the classification below 1/2, and the moving transfer

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, worktree at the pin, file `notes/z120/SHORTCORE.md` (730 lines) and `scripts/z120_shortcore.py`.
**Reviewer:** independent cross-lab reviewer (Opus) of Astra work. I read and inspected only. My own replays ran under `ulimit -v 1800000`, one process, scratch kept in `/tmp/rv_sc/`. I committed nothing.
**Scope:** I read the whole note. I checked §§9 (decoder), 11–13 line by line, did spot checks on §3, and checked §8.6 through a replay. §§4–8 and the analysis in §§9.2–9.3 I checked only at the level of structure (details under Skipped).

## Verdicts by main claim

| Claim | Verdict |
|---|---|
| §9 positive exit: R≥2/5 is enough on a supplied positive three-syllable core, p≡1 (24) | **ACCEPT** |
| §11 list of every family with R_y≥2/5, no H or J gate | **ACCEPT-WITH-FIXES** (the label must name its dependencies) |
| §11.2 finite cover for the C family | **ACCEPT**; the A sub-branch citing HEIGHT §10 is **UNCHECKED** |
| §11.3 two-score exit: (2/5, 3/11) or (>97/225, 1/5), and sharpness of the forward-B exclusion | **ACCEPT-WITH-FIXES** (same dependency fix) |
| §12 positive decoder: R≥5/14 is enough | **ACCEPT** (elementary; derived and replayed) |
| §12 Theorem part 1: 5/14 is sharp against the three full tests plus any fixed rational menu, on a growing list of leaders | **ACCEPT-WITH-FIXES**. The algebra in §12.1–12.2 is verified. The prime transfer is taken over from §9 and `WILD_ES` §9.2, and I checked it only structurally |
| §12 Theorem part 2: A, B, N families defeat any fixed menu | **ACCEPT-WITH-FIXES** (the unit-degree lemma for N is stated loosely) |
| §13.1 rigidity, §13.2 transfer (22), §13.3 construction | **ACCEPT**. The content is the classical ET divisor test; the framing should say so |
| §§8.6 and 13.3 finite certificates | **ACCEPT** (replayed independently, see below) |
| §§2–8 local minimum, stretched search, dual layers | **UNCHECKED** beyond the spot checks listed |

**I found no fatal error.** Nothing in the note claims ES, eventual ES or a statement about all p. Every assertion is either about a supplied word or about a constructed infinite family. I found no averaging leak: each construction defeats its competitors at a constructed prime, and the "Gap" paragraphs say this correctly.

## Derivations I checked by hand

**§9 decoder (2/5).**
- With y+1 = A−c, where A = 4uvw and c = u+w−1, one gets R = 1 − A²(1−c/uw)/(A−c)². So R < c/(uw) is equivalent to (A−c)² < A², which holds.
- (u+w−1)/(uw) decreases in each letter, so on u,w≥4 its maximum is 2/5, at (4,5), apart from (4,4).
- The extractions check out:
  - (p−1)/4 = 4tuvw−tu−tw−vw.
  - u|w(t+v) gives u | g²x, using y≡−w and x≡−t−v mod u.
  - e = 4uv−1 is coprime to g, so e | (a+b).
- p≡1 (24) supplies the cases u or w ∈ {2,3}. The case u=w=4 is trivial.

**§12 decoder (5/14).** The pairs left over are exactly {4,5}, {4,6} and {5,5}; (4,7) gives the value 5/14 itself, which R never reaches.
- (5,5): w|tu holds trivially.
- (4,6): p ≡ 1−t (mod 3), so 3|t.
- (6,4): p ≡ 1−t−v (mod 3), so 3 | t+v.
- {4,5}:
  - p≡2 or 3 (mod 5) pays by the classes 15|2p+1 or 15|p+2, with d=2.
  - p≡1 (mod 5), or p≡1 (mod 16), gives the §9 divisibility.
  - Otherwise p≡9 (mod 80) and y = 80v−9, so 80 | p+y, which is exactly (19a).
- (19b) also checks: S = up+w = y(4tu−1), and the reciprocal sum is (4/(p+E))·(pD+S)/(pD) = 4/p.

**§11.1, general n.** I re-derived the following:
- the two pass conditions y < (5−10l)(−j) and y < (10l+15)j;
- after dropping the excesses with the wrong sign (both factors stay positive, so the bound is legitimate), the constants 5Δ(−j₀) ≤ 0 and (25−10j₀)j₀ ≤ 15;
- the linear coefficients 5Δ, −5(1+Δ), 20−5Δ and 5+5Δ, each against the alternating-sum bound;
- the endpoint argument at n=13 (sign sum −11 is not 3 mod 8);
- the deficits for all-positive cores at n = 19 and 27, and the direct check at n=19: y=29, trace −74, R = 260/900 < 2/5.

I also checked that the certificate's interpolation on {0,1,2} is exact. Matrix entries are multiaffine in the z's and j, l have disjoint supports, so the slack has degree at most 2 in each variable. The Newton-to-monomial conversion in `power_coefficients` is correct. The same holds for `dual_bound`, and the sign of [d₀>0] is constant in each family, so its interpolation is legitimate.

**§11.3.** I verified:
- the forward-B identity, giving R_x < (t+1)/(5t+1) when 16Vm > 41t+9;
- the reduction p ≡ t−1 (mod 3), which forces t≡2 (mod 3);
- that t=2 forces p≡6 (mod 11);
- that m = (p+71)/132 is an integer exactly when p≡1 (24) and p≡6 (11), with (y/p) = −1 automatic from H = −1;
- the split for reverse N at t=0: 4/p = 1/n + 1/(p·ab) + 1/(p·ab(3b−1)), with n = (p+3)/4 = a(3b−1).

**§12.1, every case.** All cases hold except for one typo.
- Type II, κ∉{0, B/A}: f+1 = U(λ+4κV/B) + (1−κA/B) is irreducible.
- Type II, κ=0, s∈{0,±1}: I recomputed 4X, 4Z and D in each case, and the conclusions A | D or B | D.
- Type II, κ=B/A: both values of r, H = λAU = A·4Y−S, and the 2-adic exclusion v₂(H)>2.
- Type I, both κ cases: in particular fe = H+1 forces deg f ≤ 1 when a is constant, and f = A/B or e = B/A.
- Row (7,4): the only possibility left is D1. Its two candidates are E = U ≡ 1 (mod 4), which makes p+E ≡ 2 (mod 4), and E = 4V ≡ −p ≡ 5 (mod 7) with p+4V ≡ 8 (mod 16). Both fail.

**§12.2, rows 1–4.**
- 11 rows: residues 6, 7, 2, 6 for W, 3W, V, 3V, none equal to −1. The discrete log base 2 mod 11 is −2k−i+j ∈ [−6, 2], never 3 mod 10.
- 15 rows: U ≡ 7 and V/2 ≡ 13 (mod 15).

**§12.4, part 1 pins.**
- p ≡ 9 (16), 2 (7), 4 (11) and 1 elsewhere are all square units.
- At 3, 7 and 11 (with v≡1), p+k and hp+1 are units.
- t is odd and x ≡ 2 (mod 4).
- 7∤t follows from t ≡ 3 (mod 7).
- The class is p ≡ 121 (mod 840), a Mordell-hard class, as it has to be.

**§3.** I checked P = (1+2JZ)² + (2J)², L ≡ 3 (mod 4), the CRT compatibility of (2), (−4m/q) = −1, the integrality of f, and 16J ∥ D₀.

**§13.**
- M = (h+va)/F, using Fc = a+iq.
- The bound δ ≤ i < c.
- K ≡ 79 and δ ≡ 81 (mod 160), so Kδ ≡ −1.
- 7 | δ, and the condition at 7 is consistent.
- The two same-K candidates are 24d+1 and 25d.
- The divisors of K have residues 1, 13, 43, 79 (mod 160).
- The order-count lemma: the kernel {1, τ} has order 2, and the product-set argument is valid.

## Independent replays (separate engine)

1. **Author script:** `scripts/z120_shortcore.py` passes; all output matches the note.
2. **§11 list and §11.3 by literal floor sums.** I used a different engine that computes `WINDSEMI` §18's x, F, E, j and R directly from J sums, with no core or matrix code. It ran on all 133 primes p≡1 (24) below 9000 plus 8929, over every negative y < p.
   - Every y with R_y ≥ 2/5 is short, C, A (m≥5), B (m≥9) or N, recognised by first column.
   - Counts: 2452 short, 19 C, 89 A, 77 B, 55 N.
   - The A, B and short scores match the closed forms exactly.
   - Every case with R_x ≥ 1/5 is short, C, N at t=0, or forward B with t≡2 (3), R_x < (t+1)/V and R_y < 97/225.
   - None violates a claim; 8929 reproduces (0.4271, 0.3581).
3. **5/14 decoder on actual words.** All 2567 positive three-syllable cores with R≥5/14 at those primes decode to a verified ES triple: 2559 by the §9 divisibilities, 6 by the 15-classes and 2 by (19b). The case analysis never hits an assertion.
4. **Forward B at t=2.** Four primes near 2·10⁵ with p≡6 (11) give R_y ≈ 0.43095 < 97/225 and R_x ≈ 0.27260 < 3/11, as claimed.
5. **Maximality for §8.6 and the §13.3 extended example by enumerating letters.** This is independent of records and of §8.4. A word whose first letter is at least t₀ forces y ≲ p/(4t₀); one whose second letter is at least t₀ forces t(4vw−1) ≲ p/(4t₀); add reversals. In both cases the only words are the claimed winner and its reversal.
6. **The three full tests at those words.** I used my own factorisation and the exact condition ab | N (the script tests the stronger "no two divisors"). All miss.
   - §13.3 extended example: (19a) and the II test at both shifts give no hits, as claimed.
   - §8.6 word: (19a) hits at E=631=y, and there is also an extra II hit at E=5679 for the (w,u) shift. Neither contradicts the note.
7. **§13.3 at three new parameters,** n = 1092, 2184, 3549 with M prime. I built p by CRT. Each time the K4 is valid and (22) pays, verified with fractions. A brute-force search over all (a′, c′) with a′c′ | K+1 and 4 | d′, without assuming coprimality, finds no II payment at the same K, and no divisor of K passes either test.

## Required fixes (all local or cosmetic)

**L1 (local, labels).** The theorem labels need to name what they rely on.
- **§11 (and hence §11.3):** the proof uses the core formula (1) of `notes/z120/RECIPROCITY.md` §2 at `cd9a542e4`. That section is unchanged at the pin, but the note has `Review: none`. The §11 label says only "rel. `WINDSEMI` §§5,7,18". Add RECIPROCITY §2 (unreviewed) as a dependency, or inline its three-line derivation. My literal replay supports the formula empirically, but it does not prove it.
- **§12 Theorem:** the label "relative to the inputs of §§9, 9.5, 11" should list explicitly:
  - `WILD_ES` §§8, 9.2–9.3, including the clean-scale explicit formula and Landau–Page;
  - fixed-AP PNT;
  - Dirichlet and Schur;
  - the valuation step of `MINWIND` §3;
  - `NEAR_SQUARE` Lemmas 1.1 and 1.3, the ET and Jacobi input that §12.1 calls "exactly the prime ET and Jacobi inputs of `MINWIND`".

**L2 (local, §12.1, Type I, κ≠0).** "r=A/B" should read **r=B/A**. At U=0, aP + c = 0 gives c = aA/B, and the displayed 4X = D(P+E)/A and 4Z = D(P+E)/B imply X/Z = B/A. The conclusions are unaffected.

**L3 (local, §12.2, 15 rows).** "2∥V by p≡1 mod 8" needs p≡1 (mod 16): with p = 1+8s, 5p+3 = 8(1+5s). The fix is supplied by §12.4's "sufficiently high fixed powers"; say so where the claim is made.

**L4 (local, §12.3).** "The least degree of the representative of y^j is 2|j|" is justified only by "the leading term misses one variable". Write the argument out for the case that matters, |j| = 2 at degree ≤ 3: the top form of y² is 64a²b² and that of g² is 16a²t², while every multiple of P has top form divisible by tab. Also note that degree-≤1 units are constant, which is the step used for "α constant".

**L5 (cosmetic, §9.5 step 1 and §12.4).** "Lift … so t and x are not divisible by ℓ²" for all d words at once requires v to be prescribed mod ℓ² as well, not just mod ℓ. Otherwise d > ℓ lifts may be excluded. The phrase "from the chosen t,u,v,w lifts" suggests this is intended. In any case only a fixed bound on gcd(T(0), W_T) is needed, so ℓ² in that gcd would be harmless. Make this explicit.

**L6 (cosmetic or interpretive, §0, §13).**
- (22) is the classical ET divisor test E | pc+a with E ≡ −1 (mod 4ac), taken at E = Kδ. §13.1 already lists it as classical. The gcd(h,b) "discrepancy" only supplies a candidate δ, and the order-count lemma is a sufficient condition for supply. Reword the §0 phrase "buys a genuine transfer" accordingly, for example: "the discrepancy dividend can supply the classical divisor; the example shows supply where same-K fails".
- §0's Result and Label lines are very long; split the label into a per-section table.

**L7 (cosmetic).** Equation tags are reused: (9) in §7.2 and (9a) in §8, (18) in §9.4 and (18a) in §11.3. The phrase "the latter also holds for u=w=4" in §9 depends on w | tu being trivial; say so.

## Residual uncertainty and parts skipped

- **§§9.2–9.3 (taken over into §12 part 1), checked structurally only.** I checked:
  - the bookkeeping for the local lemma and the pin loads;
  - that p pinned to square residues kills every fully pinned atom of sign −1. This is also why the fresh primes need P₀ to be a square;
  - the error count O(δ′D³) against a progression of length about X^{1/3}/Q;
  - the Cauchy and harmonic estimate giving Y^{−1/12+o(1)} in §9.4, the a≥f/2 argument at N = 5x, and their w=7 variants.

  I did **not** verify the assertion that `WILD_ES` §9.2's energy minorant and the squared majorant in (17) "apply verbatim" to integer digits. That remains an imported adaptation.
- **Unchecked:** the HEIGHT §10 sub-branch in §11.2, and §§4–8 (rigidity, the larger HJ grammar, the stretched search in §7, the counting of q in §8.2, and §8.4, which my enumeration made unnecessary for the two certificates).
- **Certificates:** they remain single-engine on the author's side. My replays are a second engine for items 2–7 above, not for `long_cores` itself. My literal check covers y < 9000 only, and the coverage for n ≥ 13 is proved by reading, not by computation.

**Bottom line.** §§11–13 are mathematically sound as scoped:
- The 5/14 positive decoder and the two-score exit (2/5 with 3/11) are correct and elementary relative to `WINDSEMI` §18 and RECIPROCITY §2.
- The sharpness statements hold modulo the analytic prime transfer imported from `WILD_ES`, which I checked only structurally, and need only label and wording fixes L1–L7.
