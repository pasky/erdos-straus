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
