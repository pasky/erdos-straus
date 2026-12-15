# z108 cross-lab hostile review (Opus): `notes/z108/STANDARD.md` + `scripts/z108_standard.py` at ba24cfb8d

**Verdict: ACCEPT as NULL, no MUST fixes.** The finite pair is now confirmed by a second, independent engine. The §3
infinite analogue (an unconditional N^{o(1)} exception count, plus the paired statement conditional on Bateman–Horn) holds
as scoped. The quantifiers are correct, and the result is not ES and not a restricted-family claim of ES. No CLAIMED item.

## Coverage
Files read at ba24cfb8d: STANDARD.md (all of §§0–5), the whole of z108_standard.py, `z101_obstruction.py`
(`check/direct/controls/divisors`), z84 GEOM_LATTICE Thms 1 and 3 with their proofs, z89 OBSTRUCT §11, and Hu
`news/h2171.txt` §2 (Thms 2.1 and 2.2). I re-derived by hand every algebraic step of §§1–3.

**Replays, all passed:**
* The author script `z108_standard.py` (44 s), including the 3361, 200041 and z58-screen controls.
* `REVIEW_STANDARD_OPUS_engine.{c,py}` (this directory, 11 s). For every alphabet-smooth x in (p/4, 3p/4], it tests
  **all** divisors a ≤ N of N², with N = px, for k | N + a. That is the direct (ky−N)(kz−N) = N² criterion. It does
  **not** use the author's u+v criterion (1) and has **no negative-letter filter**. It replays exact fractions and requires
  y ≥ x. Results:
  * 9894 eligible x for each input.
  * P*: exactly one triple, (2EB, 2ET, P·EBT), with one p-multiple.
  * Q*: none.
  * 4.39·10⁸ divisor tests in total.
* `REVIEW_STANDARD_OPUS_checks.py`:
  * Primality of all five primes by deterministic Miller–Rabin. Bases ≤ 41 are a proof for n < 3.3·10²⁴
    (Sorenson–Webster), so this is independent of the author's Lucas certificates.
  * Both inputs ≡ 1 mod 840; signs (+,+,+,+,−,−,+) at both inputs.
  * The identities 81e, 81t, 81P, P = 8eb − k, 4ebt − 1 = PH, kH = 4eb² + 1 and b + t = 2H.
  * The three invisibility inequalities.
  * P + 9 = b(8e − 74), 92 | Q + 3, Pb ≡ −2 (mod t), and Jacobi (J/t) = +1 = (P/t)(Q/t).
  * 9 + D = 3·38083, 37² + 4D = 677², and 32 + 229m + 18m² = 64·97·9462239.
  * The discriminants 50137, 284394052 and 87932977732 are nonsquares.
  * The e-variable inequality lin² = 248.9 < lead·const (619.8 at δ = 0, larger at δ = D).
* The sign lemma ("x has a negative prime") holds on all 11730 solutions for p ≡ 1 (mod 4), p < 4000, by direct
  enumeration. It is also immediate from z84 Thm 1/3:
  * Type I: (e/p) = −1 by Thm 3(b).
  * Type II: (4efb − 1)d = pf + b gives A ≡ b/d (mod p), so χ(bd) = χ(A) = −1 by Thm 3(a).

## Claim-by-claim
1. **§1 (1)/(2) tests: CORRECT.** gcd(j, px) = 1 and j is odd, so self-pairs only matter at j = 1, which is impossible
   for p ≡ 1 (4). The hash in `splits` is therefore exact. Both converse constructions check out.
2. **§2 finite pair: CORRECT, and two engines now agree.** The author's B/E filter rests on the sign lemma. My unfiltered
   run makes the filter irrelevant to the result.
   * Invisibility against z89 §11 bullet 1 is correct: the negative divisors of 2eb are all < k/4, and et, bt > P.
   * Both outside exits are actual Type II solutions. They are necessarily off-alphabet, because the exhaustive run finds
     nothing else on the alphabet.
3. **§3 progression and signs: CORRECT.**
   * (P/b) = (−9/b) = −1.
   * (P/e) = (−(37/2)²/e) = −1.
   * (P/t) = +1. A one-line route: 4ebt ≡ 1 (mod P), so χ(ebt) = 1.
   * (Q/e) = −1 unconditionally, since 4Q ≡ −677² (mod e).
   * The reduction of (Q/t)/(P/t) to (J/t), and then via reciprocity to (J/97)(J/9462239), is valid. Coprimality of J
     to 3m holds because 3 | m.
   * Admissibility:
     * L/81 contains every prime of L, so all five forms are constant mod r for each r | L.
     * Every r ≤ 8 divides L.
     * For r ∤ L with r > 8, the product has degree 8 and is nonzero mod r. This includes r = 37, where the leading terms
       vanish but the constant terms are nonzero.
4. **§3 "removing varying smooth cofactors": CORRECT.**
   * Size bookkeeping:
     * t·(b or e) ≍ b³ > P, so any x containing t is S∪{t}-supported with no negative letter.
     * x = s·eb forces 2 ≤ s ≤ 5.
     * x = s·e² forces s = 1.
   * Single moving letter:
     * The sign forces R ∈ F (I) or R ∈ U∪V exactly once (II), so the test is linear while j is quadratic.
     * The resultant/divisor-bound argument and the Res = 0 case (j = Λq, q(b) | M) are both right.
   * Two moving letters: I re-checked every identity exclusion.
     * The C R³ + 1 factor R² − rR + r² is impossible, by the signs in b and by lin² ≠ lead·const in e.
     * For s > 2, reducing mod j gives a quadratic with the opposite leading sign but the same sign at b = 0.
     * For x = 2eb with linear j:
       * At δ = 0 the 37-adic valuation leaves only u/v = b/2. Using 4e₀b₀² = −1, this is the §1 triple (w ∈ {1, e} give
         the same triple).
       * At δ = D the primes 38083 and 677 make 2, b₀, e₀ multiplicatively independent. That kills both targets.
   * The quantifiers are right: S is fixed before b, the bound is N^{o(1)} per dyadic interval, and "infinitely many"
     needs only ≥ N^η simultaneous prime values on an unbounded sequence.
5. **§5 Hu compression: CORRECT as a conditional observation.**
   * Compression keeps the row in U_{k−2}: subsums of the compressed row are subsums of the original.
   * The coordinate p/(4a) has height O(log H), is S∪{2, primes of a}-integral, and is injective in p for fixed a.
   * Hu Thm 2.2 is an AI-generated preprint. It rests on the "[OAI26, Theorem A]" Vojta case and is self-declared not
     fully verified by its author. The note's "under audit" and "separately conditional" labels are the minimum. Keep §5
     out of any master-file promotion.

## Non-covered dependencies
* z84 Thms 1 and 3: PROVED earlier, re-read here. The sign lemma follows from them in one line, and I validated it
  empirically.
* z89 §11, the visibility definition. Only its descriptive "invisible" label depends on it, not the support verdict.
* Bateman–Horn, which is the stated hypothesis.
* Hu Thm 2.2 (unverified, §5 only).
* `z101_obstruction.controls()` (F4) was replayed but not reviewed beyond a read-through.

## Optional fixes (no MUST)
1. §0 Label: the finite pair can be relabelled **CERTIFIED** (author's engine plus the independent Opus engine
   `data/z108/xreview/REVIEW_STANDARD_OPUS_engine.*`, unfiltered direct-divisor criterion) instead of "EVIDENCE, one
   engine". In §4, "No independence claim" can then point here.
2. §3: replace "(P/t)=+1 by the z89 Type I sign law" with the direct reason 4ebt = PH + 1. In (b) II, "at most once"
   is really "exactly once" (the sign forces it).
3. §1 says "In II, χ(UV) = −1 by reciprocity on divisors of x". The cleanest proof is A·d ≡ b (mod p) plus Thm 3(a);
   cite that.
4. Triage NULL is appropriate. At most add a merged FRONTIER §6 line: "erasing both types on a hostile triple's own
   prime support (plus any fixed positive letters) is achievable at actual primes, and infinitely often under BH. So a
   support-restricted exhaustion gives no route to a disproof; outside exits remain (`notes/z108/STANDARD.md`)." No STATUS
   change.

---

## Addendum R2 (Dec 15, Opus): final ac7cf598f, §0 R2 lines and §§6–11

**Verdict: ACCEPT §§6–11 as PROVED.**
* Scope: relative to Mertens, Brun–Titchmarsh, Siegel–Walfisz and Selberg's 3/16 theorem, plus the reviewed repository
  inputs: the z80 `EXTREME` §1 sparse-set transfer (from the ET moment) and the z104 `COMPLEMENT` §14.1–14.2 orbit and
  imbalance machinery.
* No MUST fixes. Nothing CLAIMED: this is an almost-all, upper-count statement and gives no ES at any p.
* This addendum is one cross-lab hostile review, which the STATUS gate requires for a non-published-record RECORD item.
* §§1–5 are unchanged since my first pass apart from §0. None of my optional first-pass edits were applied; they were
  optional, so nothing remains to verify there.

### What I checked
1. **Completeness of the reduction (§7).**
   * By z84 Thm 1, every solution with least denominator x = sR (R prime, R > s, so R ∤ s) is x = FUV with the shell
     test of (2). This holds for every prime p ≥ 5; the sign clause is not needed and is correctly dropped.
   * Each of the five placements of R is covered:
     * I with R in F, and II with R in U or V: the linear case (3).
     * I with R in U: the quadratic case (4).
     * I with R in V, and II with R in F: the fixed-j branch.
   * Algebra re-derived:
     * aR = jh − c and N(p) = ap + 4sc = j(4sh − a).
     * p ≡ 4sR (mod j), so 4Fu²R² ≡ −1 gives j | p² + 4FV².
     * τ₃(s) = L^{o(1)} assignments.
2. **Exponents.**
   * The high side gives L^{−I(β)}, with I = 1 − β + β log β, by the usual binomial expansion with Brun–Titchmarsh.
   * The low side has weight t = β/2. It gives (X/s)L^{−3+2t}, and dividing by t^{βλ} gives L^{−1−J(β)}.
   * Numerically: I = J = .0860713… at β = 1/log 2, equal to 1 − (1+log log 2)/log 2. At β = 3/2, I − .05 = .0582 and
     J = .0685, so δ > .05 as §10 needs.
   * The bound γ < 2 log 2 − 1 = I(2) is right. This is the Erdős–Ford multiplication-table constant.
   * Plausibility check against the naive count: for fixed small (e,b) the number of (p, R) pairs is about
     (X/L)·λ²/s per prime. These pairs are carried by p with ω(N(p)) ≈ λ/log 2. That is exactly the β = 1/log 2
     imbalance, so the theorem does not contradict the mean.
3. **Linear sieve (§8).**
   * The three long-variable roots for w = j are c/j, c/j + a/(4s) and a/(4s). For w = h they are c/h,
     4sc/(4sh − a) and 0. These are correct.
   * The roots are distinct away from the excluded primes. The excluded set is primes dividing 2sac, j(4sc − aj) resp.
     h(4sh − a); 4sc − aj ≠ 0 because c ≤ s and j > 4s².
   * For t < 1, t^{ω(short)}·t^{ω(long∖short)} = t^Z. Dropping tests or using Y_W < Y only enlarges the weight, which is
     the correct direction.
   * Small W gives (X/s)L^{−2}, which is below (5) because t > 1/2. For W < 2^{λ²} the short sieve is empty and the
     (log W)^{−(1−t)} factor is absorbed in L^{o(1)}.
   * The dyadic sum Σ(log W)^{t−1} ≍ L^t is right.
4. **Quadratic branch (§9).**
   * Small j: gcd(j, 4s) = 1 is forced. Every prime of D divides 2s, so ρ(ℓ^r) = 1 + χ(ℓ). The coincidences in the p
     coordinate are only at ℓ | D(j² + D). Σρ(j)t^{ω₀(j)}/j ≤ L^{t+o(1)} (Rankin, plus λ² above Y).
   * Large j:
     * H = [j p; p (p²+D)/j] has det D.
     * The count of reduced forms is ≪ √D·L^{o(1)}, via Σ_{a≪√D} 2^{ω(a)}√gcd(a,D).
     * After T = diag(√(X/K), √(K/X)) the trace is ≪ X.
     * The overlaps at Ti: γ = T M T⁻¹ forces c = 0 and |b| ≪ X/K ≤ X^η. So the stated O(X^{4η}) overlaps and
       O(X^{2η}) L² norm are generous.
     * The 1/(4s) level-4s proportion via g ↦ g[1 n; 0 1] is exact when A' is a unit.
   * Local counts:
     * The single SL₂ orbit has ℓ(ℓ+χ) elements.
     * B' = 0 and A' + B' = 0 give disjoint sets of ℓ − 1 elements each.
     * The norm set has (1+χ)(2ℓ−1) elements and meets A' + B' = 0 in ≤ 2 points (C' = 0). Meets B' = 0 in none.
     * Hence the mean 1 − [2 + 2(1−t)(1+χ)]/ℓ, giving L^{−2−2(1−t)} per band. O(L) bands give (5).
   * Bonferroni with weights in [0,1] is valid: realize the weights as independent Bernoulli deletions and take
     expectations. The truncation order and the X^{o(1)} modulus counts are right.
5. **§10.**
   * Failure of part 2 forces x = sR with s ∈ 𝒟 and R prime or 1.
   * Σ_{s∈𝒟} s^{θ−1} = L^{o(1)} for θ < 1/max(B,2): the squarefull tail needs θ < 1/2, and the S-product is
     exp(O(λ^{Bθ})).
   * Three ranges:
     * s ≤ L^{.05}: part 1.
     * L^{.05} < s ≤ L^A: the crude bound times L^{−.05θ}.
     * s > L^A: the z80 §1 transfer (X·|E|)^{1/2} log^{C/2}. I re-read its proof statement: it holds for any fixed set
       of x over the whole dyadic range, which is how it is used here.
   * Part 3: the R-weight α at the zero residue costs L^{α} in the local means. Dividing by α^{αλ} gives L^{h(α)}.
     The high side is untouched. I re-checked the quantifier "every allocation satisfying the divisibility": the
     negated event is the existence of one allocation, which is what is counted.
6. **Exceptional characters.** Σχ(ℓ)/ℓ = o(λ) needs Siegel–Walfisz/Siegel (q ≤ L^{O(1)}), so the constants are
   ineffective. The note's "PROVED rel." covers this; it may be worth one word ("ineffective").

### Coverage limits
I checked the T-conjugated spectral majorant (§9.2) and the Bonferroni/CRT error bookkeeping at the level of the z104
§14.1 argument they extend (that argument already has an Opus review). I did not write out a full proof. There is no
numerical check, since the statement is asymptotic. I did not search the external literature for priority. The
conceptual source of the exponent is Erdős–Ford: Ford, *Annals* 2008, H(x,y,2y). I recommend citing it.

### Recommended edits (SHOULD, not MUST)
1. §0 Review line: replace "none (cross-review owed)" with this report:
   * §§1–5: Opus `e16867c08`;
   * §§6–11: this addendum.
2. STATUS delta: add the rate and the dependencies, for example: "outside ≪X/(log X)^{1+c_B} primes,
   c_B = .05/max(B,2) − o(1); PROVED rel. Selberg 3/16, Siegel–Walfisz (ineffective), Brun–Titchmarsh, z80 §1 transfer,
   z104 §14.1". Keep the x/P⁺(x) > (log p)^γ clause with "almost all, γ < 2 log 2 − 1".
3. Optionally relabel the §§1–5 finite pair as CERTIFIED (two engines), as in my first pass.
