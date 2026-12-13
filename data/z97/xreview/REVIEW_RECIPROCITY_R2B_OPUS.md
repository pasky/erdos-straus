# Cross-lab hostile supplement (Opus) of z97 RECIPROCITY R2b

* **Range reviewed:** `26aca4d97..39ba608c2`. This consists of:
  * `c8ca5f5bd`, the M1 and O1 fixes from the R2 review;
  * `39ba608c2`, the new §§14–16 and `scripts/z97_reciprocity_translate.py`.

  Read with `git show` and `git diff`.
* **Earlier reviews:** `REVIEW_RECIPROCITY_{OPUS,R1B_OPUS,R1C_OPUS,R2_OPUS}.md`.
* **Reviewer:** Claude Opus (other lab than the author).
* **Replays:**
  * The committed translate script runs in 6.1 s, asserts pass, and the output matches §§14–16.
  * My own checks (exact `Fraction`/sympy) ran with `ulimit -v 3e6` and a timeout of 80–85 s each.
  * One first attempt timed out and was **not repeated**: a brute-force V ≤ 300 sweep computing `J_W` by naive lcm, which
    blows up for large W. It was replaced by the bounded checks below.

There is no ES claim, and nothing here is CLAIMED.

## 0. Verdict

| item | verdict |
|---|---|
| M1 (the `p ∤ g` step is now explicit in §13) | **Fixed.** The text now reads "Since `g=O(log p)<p` … `p∤g=V−U`, so `p\|V` precludes `p\|U` and hence `p∤x`". |
| R2a §0 (now "Type I with p in the middle slot"; examples CERTIFIED) | **Fixed.** |
| §14 variable-endpoint formulas (least grid `h=lcm(f,d)`, `g=(fb−cd)/(f,d)`, `h/(FD)=bc/(f,d)`, payment ⇒ `(f,d)=1`, refinement useless, g=1 circular, free translation vacuous) | **Correct.** |
| §14 inverse search (`c=by/gcd(b²,yd+b)`, `g=b²/gcd(…)`, `e\|b²` ⟺ `e\|bz`, cutoff `g<4·bitlen(y)+4`, completeness of the triple enumeration) | **Correct.** |
| §15 spacing (`c>√(p/8)`, `z≤b²+b`, `H=O(log p)`, at most one numerator at fixed b) | **Correct.** |
| §16 sufficient rule (`J_W \| c²` ⇒ ES triple with first term 1/x) | **Correct.** Proof checked; it fired 149 times with 0 failures. |
| §16 necessary hurdle (`J_W \| N²`; `W=TV²/Q`, `Q \| V²`; `J_W > 2^{W/2}` for W ≥ 256; W bound) | **Correct.** |
| §16 examples (47737; the 𝔐 Dirichlet family) | **Correct.** Both are trivially covered families, as the note says. |
| Exhaustive negative panels (see §4) | **Independently replayed, exact.** |
| Labels and scope | **Accurate,** with partial-coverage notes (§5). |
| Triage NULL, STATUS delta none | **Agreed.** I endorse the note's own decision to retire the route. |

**Required:** none. **Cosmetic:** the §0 Review line repeats "R2b none; R2b none".

## 1. §14: freeing the endpoints

**Formulas.**
* Write `F = 4/p + 1/V − 1/x = f/c` and `D = 1/V + 1/z = d/b`. Then `F − D = 4/p − 1/x − 1/z = R` is independent of V.
  The translation changes only the *representation* `(fb−cd)/(bc)`, never the payment itself. The note acknowledges this
  ("not a general supply of x, z or d").
* `h = lcm(f,d)`, `g = (fb−cd)/(f,d)` and `hAB = bc/(f,d)` ✓.
* `(f,d)` is coprime to bc, and `(f,d) | fb−cd`, so integrality of y forces `(f,d) = 1` ✓.
* **Refinement:** `m·lcm(1..g) = lcm(m, 2m, …, gm)` divides `lcm(1..mg)`. So the refined condition implies the unrefined
  one ✓.
* **g = 1 construction** (V = x, Type I with p | y only): `F = 4/p` and `D = (4Y−1)/(pY)`, which reduces to denominator Y,
  and `fb − cd = 1` ✓.

**Inverse search.**
* `F = (dy+b)/(by)`. A prime-by-prime check (with `(b,d) = 1`) gives `gcd(dy+b, by) = gcd(dy+b, b²)`. Hence the c and g
  formulas ✓.
* `V = bz/e` with `e = dz − b`. Then `e | bz ⇒ e | b(e+b) ⇒ e | b²`. Conversely, `gcd(d,e) = gcd(d,b) = 1` gives the
  reverse implication ✓.
* **Cutoff:** `n·C(n−1,k) | lcm(1..n)`, so `lcm(1..g) ≥ 2^{g−1}`. Together with `lcm(1..g) | gy`, this rules out
  `g ≥ 4·bitlen(y)+4` ✓.
* **Triple enumeration:** smallest denominator `a ∈ (p/4, 3p/4]` and `(tb−N)(tc−N) = N²`. This is complete ✓.

## 2. §15: spacing

* At fixed (x, V, b), the values `fb − cd` move in steps of c.
* If `c < p/8`, then `1/V ≥ 1/c − 4/p > 1/(2c)`, so `V < 2c`. Also `|F − 1/V| ≥ 1/(cV)`, so `c² > p/8` ✓.
* `z = (e+b)/d ≤ b² + b` ✓.
* A successful H satisfies `2^{H−1} ≤ lcm(1..H) ≤ gy ≤ Hy`, and `y ≤ p^{O(1)}`, so `H = O(log p)` ✓.
* Hence at most one d at fixed b, for large p ✓.
* **Replay:** over all 9180 pairs (ordered triple, V ≤ 102) at p=3361, the inequalities `c² > p/8` and `z ≤ b²+b` hold
  with 0 violations.

## 3. §16: sufficient rule and necessary hurdle

**Sufficient rule.** With `W = Vf − c` and `d = ⌊f/W⌋ + 1`, `b = Vd − 1`, `z = Vb`:
* `D = d/b` exactly, and `gcd(d,b) = 1`.
* `Vd > 1`, so b ≥ 1.
* `G = Wd − f ∈ [1, W)`, because `(W,f) = (c,f) = 1` and `W ≥ T ≥ 2`.
* `(G,W) = 1` and `Wb − VG = c` ✓. Hence `G | bc ⟺ G | c²` ✓, so `J_W | c²` pays every coprime error.

Replay: all p ≡ 1 (4) below 3000, all x with T ≥ 2, V ≤ 12, W < 5000. The rule fired 149 times. Every case produced an
exact 4/p triple and satisfied `W = TV²/gcd(N+TV, NV)`. 0 failures.

**Necessary hurdle.**
* `Q | TV²`, `(Q,T) = 1`, hence `Q | V²` ✓.
* For ℓ ∤ W we get `v_ℓ(Q) = 2v_ℓ(V)`, so `v_ℓ(c) ≤ v_ℓ(N)`. Every prime of `J_W` is prime to W. Hence `J_W | N²` is
  necessary ✓.
* `J_W = lcm(1..W)/∏_{ℓ|W} ℓ^{⌊log_ℓ W⌋}` (for ℓ ∤ W the maximal power ≤ W is < W). This gives
  `J_W ≥ 2^{W−1}/W^{ω(W)} > 2^{W/2}` for W ≥ 256 ✓.
* Hence `W < max(256, 4·bitlen N)`, and W ranges over multiples of T ✓.

**Scope.** Firing of the rule produces a solution with first term 1/x. So testing every x that occurs in some actual
solution, against every admissible W (a superset of all V), is an **exhaustive** negative test *of this sufficient rule*.
* It says nothing about individual landings: §14 finds automatic intervals at those same p from paid triples.
* It says nothing about ES.

The note states this scope correctly ("The full coprime-error hypothesis is not necessary for an individual landing").

**Examples.**
* **47737:** prime, ≡ 1 (24), `385 | p+3`, and the triple `(11935, 9836512775725790, 189913702)` is exact.
  * V=1 fails: `W = 3` and N is odd.
  * V=2: `f = N+6`, `c = 2N`, `Q = 1`, `W = 12`, `J_12 = 385 | N²` ✓.
  * p ≡ 2 (5), so p ∉ 𝔐 ✓.
* **𝔐 family:**
  * `T ≡ 311 (840)` prime and `p ≡ −T (4M)` give `840 | M`, `p ≡ 529 (840)`, `W = T`, `J_T = M | x` ✓.
  * It is infinite by Dirichlet's theorem, which is a theorem (the "rel. Dirichlet" label is fine).
  * As stated, it is covered trivially (M | x).

## 4. The three negative panels (independent engine)

My engine enumerates all unordered solutions by smallest denominator and the factorization `(Ty−N)(Tz−N) = N²`, then
asserts every triple exactly. Solution counts: 241: 8, 409: 15, 2521: 9, 3361: 15. Each panel ran in ≤ 0.1 s.

1. **§16 hurdle.** Test every denominator x of every solution, every W multiple of T below `max(256, 4·bitlen N)`, and
   `J_W | N²` by maximal prime powers.

   | p | outcome |
   |---|---|
   | 241, 409, 2521, 3361 | **0 qualifying (x, W)**. Exact and exhaustive for the rule. |
   | 73, 97, 193, 337, 577 (controls) | exactly one each, (x, 3, 6), matching the script: x = 4015, 25, 27985, 85, 145 |

2. **§15 consecutive z** (pairs (x,z), (x,z+1) with z < y, over all ordered triples).

   | p | outcome |
   |---|---|
   | 97, 193, 241, 577, 2521, 3361 | **none** |
   | 73 | (20,219), (30660,20) |
   | 337 | (92,1011), (2696,87) |
   | 409 | (104,6135) |

   This matches the note and the script.

3. **§14, least V at 3361.**
   * Forward computation for all 90 ordered triples and all V ≤ 102. For each pair, compute F and D exactly and test
     `g ≥ 2` with `lcm(1..g) | bc/(f,d)`, restricted to `g ≤ bitlen(bc)+1` by the lcm bound.
   * Result: **no certificate for V ≤ 101**, and the least is `V = 102`, `g = 2`, `(x,y,z) = (969, 403844316, 6324)`.
   * This matches the note.

## 5. Labels and partial coverage

**Independently replayed** (CERTIFIED-eligible as exact enumerations):
* the three panels in §4;
* the 3361 least-V certificate;
* the 47737 example;
* the §16 rule (149 instances).

**Only from the author's single engine** (keep as EVIDENCE):
* the `first()` g ≥ 2 certificates at 20521 (V=112), 48409 (V=34), 21529 (g=8, V=60), 66529, 76441 and 944329;
* the least-V values at the other small controls (73 … 2521), which I did not recompute.

**§0 R2b label.** "PROVED (formulas, spacing and a simultaneous-step construction; §16 family rel. Dirichlet); EVIDENCE
(finite tests)" is accurate. Optionally, upgrade the three §4 panels to CERTIFIED with a pointer to this review.

**Scope sentence.** "Permits automatic intervals of width greater than one on all selected controls, but at fixed
reduced denominator even those intervals have at most one candidate numerator for large p." This is consistent with
§§14–15. "All selected controls" means the 15 p in the script. Independently confirmed: 3361 (V=102) and the §16 family.

## 6. Not checked

* A V-sweep beyond 102 at 3361 (not needed for the claim).
* The `first()` outputs at p ≥ 20521.
* Literature priority.
* Lean.
