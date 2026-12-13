# Cross-lab hostile review (Opus) — `notes/z96/CONV.md` R1c, exact range cda8a82ce..b21416a2e

Commits: `413498191` (R1b follow-ups: §0, §5 wording) and `b21416a2e` (new §§6–8, `donor_failure()` in
`scripts/z96_conv_shift.py`). Read via `git diff cda8a82ce b21416a2e`. Prior reviews: `REVIEW_CONV_OPUS.md`,
`REVIEW_CONV_R1B_OPUS.md` (same directory).

**Verdict: ACCEPT** (no required fixes; optional polish below). §6 CERTIFIED and its equivalence PROVED; §7 PROVED as an
asymptotic statement (finite-p constants are genuinely load-bearing, see §3); §8 PROVED, uniform in r. Triage METHOD-CX /
one FRONTIER §6 line, STATUS delta none: agreed. No ES claim.

## 1. R1b follow-ups (413498191)

* §0 now records §§4–5 with correct labels (PROVED criterion / CERTIFIED misses / EVIDENCE examples) — required fix done. ✓
* §0 label: two-donor check correctly attributed to Python. ✓
* §5: "donor enters (5.1) only via t" and the justification that the third denominator is a multiple of p when p ∤ xy —
  both added and correct. Closing remarks labelled Assessment. ✓

## 2. §6 — full smaller-donor miss at 1801: CERTIFIED; unrestricted equivalence PROVED

* Donor ⇔ square: 2ab = q(a+b) with V = a+b, t = b−a gives (V−q)² = q²+t² ✓; conversely V = q+w (w² = q²+t²) has
  V ≡ t (2) automatically (w ≡ q+t) and V > t ✓. Brute check q < 120, t < 400 (a ≤ q is exhaustive since a = (V−t)/2 ≤ q):
  **0 mismatches**.
* Every t ≥ 3 is a gap of some (unrestricted) donor: (V,L) = (t²,1), t odd → q = (t²−1)/2; (t²/2, 2), t even → q = t²/4−1;
  parity and q ≥ 1 ✓. Type I at prime p ≥ 7, p ≡ 1 (4): t² = S(S−p−1/E) ≥ 2S/3 > 4 (S−p ≥ 1, E ≥ 3) ✓, so every Type I
  solution is reachable — the unrestricted list is equivalent to Type I itself, adding nothing. ✓
* 1801: prime, ≡ 121 (840) ✓. Author replay (run from `scripts/`, as the documented command does; 0.2 s) prints the 12
  gaps. **Independent replay**: my C y-loop engine (from the first review) gives 23 ordinary triples at 1801, of which 12 are
  Type I with the same 12 gaps; for each t I listed **all** q with t²+q² square via factor pairs (w−q)(w+q) = t² (not the
  script's q-loop): the least donor q per gap is 7964, 9672, 11049, **1860**, 4305, 3477, 13272, 5652, 54940, 86184,
  229020, 360404 — all ≥ 1801. ✓ (Nearest miss: t = 17248 needs q = 1860.)

## 3. §7 — first roundings with negative content: PROVED (asymptotic), checked line by line

* K: one class mod 4r; of two successive representatives one is prime to 3 (4r ≢ 0 mod 3), so 0 < K ≤ 8r ✓. M integral
  (9p+K ≡ 0 mod 4 as p ≡ 1 (4)), r | M, 3 ∤ M ✓.
* Identities (sympy): 4D = Ke − h² ✓; dΔ/dA = 4r(B−4A)+3p ✓; Ke−h² − (Ke₀−h₀²) = (h₀−h)(h₀+h+K/2) ✓. Δ ≡ A + const
  (mod 2) and f(A+2^j) ≡ f(A)+2^j f′(A) mod 2^{j+1}, so Δ is a permutation mod every 2^j: Δ ≡ 1 (T) is one class ✓; then
  −(A+B) ≡ 1 (4) ⇒ A+B ≡ 3 (4) ✓. 3 | t is one nonzero class mod 3 ✓.
* gcd: gcd(r²AB, r(A+B)) = r·gcd(rAB, A+B); excluding A ≡ 0 at primes of M/r gives gcd(A,B) = gcd(A, M/r) = 1; the prime 2
  is automatic (M even ⇒ B even ⇒ A odd) ✓; r ∤ A+B by the second excluded class ✓. S odd ⇒ gcd(D,S) = gcd(4xy,S) =
  gcd(xy,S) ✓. Then D | S ⇔ Δ = 1, and E = A+B ≡ 3 (4) would follow — the remaining gap is exactly Δ = 1 ✓.
* Sieve: progression mod 3T of length H/(3T) = p^ε/3, ≤ 2 classes removed at each prime ≥ 5 dividing M; main term
  p^{ε−o(1)}, error ≤ 3^{1+ω(M)} = p^{o(1)} ✓.
* Sizes: 8rH ≤ 8√(p/r)p^{−ε} = o(√p) = o(h₀) ✓; 4D ≪ rH√(Kp) ⇒ D ≪ p^{1−ε} = o(p) ✓; D < e ⇔ y = ⌊px/e⌋+1 ✓; D < S
  and S > p+1 give D(S−1) = D−(2S−1−p) < 0, so S is §5's first sum ✓; q = 4t/3 ∼ p/2 < p ✓.
* r nonresidue: not used in the proof; it is what keeps Δ = 1 sign-admissible (z94 §8: (g/p) = −(Δ/e)). Burgess
  (n(p) ≪ p^{1/(4√e)+o(1)}, 0.1516 < 0.16) only makes the T-range nonempty; in 𝔐 the least nonresidue is ≥ 11 (2,3,5,7
  are residues by the 840-class) ✓.
* **Illustration** (p = 3153419441929) independently checked: prime, in 𝔐, least nonresidue 41; 4(4x+y) = 9p+79;
  y = ⌊px/e⌋+1; S is the first §5 sum; 3 | t; gcd(xy,S) = gcd(D,S) = 41; S/r ≡ 3 (4); Δ = 1+64·58558070 ≡ 1 (64);
  0 < D < e < S; D ∤ S ✓.
* **Independent implementation** of the construction (Python, from the text only): 40 random 𝔐-primes in [10¹², 10¹⁴]
  with r the least nonresidue and T ≈ Tmax/2¹¹: **40/40** satisfy every bullet (none with Δ = 1). With T at the top of the
  stated range and ε = 0.04 at p ≈ 4.5·10¹², one instance had D > e (first rounding lost), and one p had no admissible A
  in the H-window. This is not a counterexample — the statement is for "sufficiently large p" and p^ε ≈ 3 there — but the
  implied constants are real: D ≤ √8·p^{1−ε}·(1+o(1)) must beat e ≈ p/2. Optional: state that the threshold is
  ineffective-in-text, or give one (e.g. require p^ε ≥ 10).

## 4. §8 — almost-all miss: PROVED; Burgess/variable-r caveat is handled

* e(4y−p) = p²+4D ✓, bp ≡ h (e) ⇒ e | h² + 4b²r(1+mT) ✓ (20 000 random sanity checks, 0 failures); RHS > 0 and
  ≤ X^{O(C)}, so X^{o(1)} choices of e, each fixing p = (ae+h)/b ✓. Tuple count O(Y log⁴ Y) for five factors, ×2 signs,
  ×O(C log X) values of T ✓. Conclusion O(X^{1−δ+o(1)}) exceptional p ✓. (Pointwise use for p ∈ (X/2, X] with p^{1−δ} is a
  routine dyadic union; optional to say.)
* Application: a = 2, b = 1, h = p−2e, 0 < h ≤ h₀ ≤ √(Kp/2) ≤ 2√(rp); paid pair ⇒ Δ = 1 ⇒ (r, m) = (D, 0), product
  2r(1+h) ≪ r^{3/2}p^{1/2} ≤ p^{1−2ε} using r³ ≤ p^{1−4ε}/16, which follows from T ≥ 4 — **not** from Burgess ✓.
* **Variable r**: r is one of the counted coordinates, so the bound is uniform over all r (least nonresidue or any other,
  depending on p) ✓. Burgess enters only the nonemptiness of §7, never §8 ✓. PNT in APs gives relative density 0 in 𝔐 ✓.
* "Matching exponent": 1+m ≫ p^{1/2−δ}/r^{3/2} vs §7's 1+m ≪ p^{1/2+ε}√r ✓ (fixed r); labelled as about the attempt ✓.
* Scope stated correctly: near-root window only, not the full λ = 3 ray, not other triples at those p, no hit inferred. ✓

## 5. Optional

1. §0 has three "Result:" lines and a Scope line that covers only §2; merge or extend Scope to §§4–8.
2. §7: note the "sufficiently large p" constant (see §3) and that r's nonresidue property is used only for admissibility.
3. §8: one line on the dyadic pointwise reading of "except at O(X^{1−δ+o(1)}) p ≤ X".

## 6. Not checked

* Whether 1801 is the least prime (or least 𝔐-prime) with the §6 miss, or how frequent such misses are (not claimed).
* External priority of the (8.1) divisor-switching count (likely standard in spirit).
* The z94 §§8–9 comparison beyond the Jacobi sign relation used above; the numerator-8 and "squares" Assessment remarks.

Replays (all `ulimit -v 1000000`, each < 10 s): author script at b21416a2e from a copy of `scripts/`; mine in `/tmp/xr`
(`tripP.c`+`d1801.py`, `s7.py`, `s7b.py`, `s8.py`; not committed).
