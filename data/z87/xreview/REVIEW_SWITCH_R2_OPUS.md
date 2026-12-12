# Opus hostile review — z87 SWITCH, R2a supplement

Audited range: `6c18e6eec..9a1fdf89b`, one commit `9a1fdf89b` touching `notes/z87/SWITCH.md` (§0 and §§2, 4–6 edits, new §§7–9) and the new `scripts/z87_switch_even.py`. I read it with `git diff` / `git show`. The replay used exact files at `9a1fdf89b`, extracted by `git archive` into `/tmp/rsw2`; no switch or merge.

Earlier review: `REVIEW_SWITCH_OPUS.md` (R1, `35d3f2e00`).

## Verdict summary

| item | verdict |
|---|---|
| R1 required fixes (odd-output restriction in §4, even-return disclosure, §6 wording, label split) | **incorporated correctly**. Optional items are also done: the Bézout step for `4x−p` and the "every positive exponent" rewording. |
| §7 local theorem (inverse/positive p-letter, deg s = 4, two conjugate poles) | **correct**. I checked every case and found no gap; see §2 below. |
| §7 "Thus … degree of s at least six" | correct under Siegel, the §3 hypotheses and equal pole orders |
| §7 mixed polynomial identity | identity and 2-adic failure are **correct**. **Mislabelled branch** (required wording fix R2-1). |
| §8 Proposition (even detour, odd root `w²`) | **correct**. Replayed symbolically and on 4 explicit and 135 progression-generated instances. |
| §8 Corollary (cap ≥ 2n → cap 2 on a positive proportion of hard primes) | **correct rel. fixed-AP PNT + Brun–Titchmarsh**. Congruence bookkeeping checked by hand and empirically. |
| §8 odd-prime erasure (`d`) | **correct**, replayed for d = 13, 11, 19 |
| §9 same-window test `m ∣ U−VH²` and the `s^{3/4}≪r≪s` gap | **correct**. Criterion checked as an exact iff on 53376 cases (0 mismatches); every intermediate inequality holds on 2829 hits. |
| script `z87_switch_even.py` | runs clean at `9a1fdf89b` (0.3 s); all asserts pass |

No ES proof or disproof is claimed or implied. §8 is a fixed-p transfer statement about packet caps, not a bound on e\* and not bounded cap at every p, and the note says so. `STATUS delta: none` remains appropriate.

## 1. R1 fixes

* **§4 statement.** It now requires an *odd output carrier with exact root its square*, citing PAYMENT §1 `(r,2p)=1`. The proof is unchanged and is valid under this restriction.
* **Even-return example.** The 2689 example is disclosed, with denominator `1740⁴ = 2⁸3⁴5⁴29⁴`, and `corridor(2689,17,11,[])` replays it.
* **§6 wording.** It now says "positive odd integral candidates … (even ones skipped)", which is accurate.
* **§0 label.** The §5 unbounded-L clause is now CONDITIONAL on H via z86 C, and the per-seed supply is PROVED rel. Pell. Correct.
* *Optional, consistency.* §4 still says "No conclusion for words that change the conic at a non-packet". §8's chain changes orientation at the even `t`-packet, which is a genuine rational packet but not an *allowed* one. Suggest "at a non-allowed packet (e.g. an even root; see §8)".
* *Optional, consistency.* The §0 Review line says "none on §§7–8"; it should be §§7–9.

## 2. §7 local theorem: checked step by step

Setup checks:
* **Negative-letter identities.** `D=Hk−s³=(H+pk)/s` and `pk²+s³+D=Dks`: sympy, exact.
* **Norms.** `N(A)N(B)=(1+Cs^h)^4`, the norm degrees are `2a, 2b` and `a+b=2h`. `1+Cs^h` is irreducible since `v_p(C)=∓1`. A degree that is an even multiple of `h<4h` forces `a=b=h`. ✓
* **Orbit sizes.** At a root, `s^h=−1/C` gives valuation `e/h`. Since `h∤e(E/ℚ_p)≤2`, every root orbit over E has size divisible by h, so there are at most two root radii. ✓
* **The identity `a+b=max(0,e+hH)`.** A constant segment `H=−e/h` would need the log norm of a single coefficient to lie in `½ℤ`; this is impossible. For `h=5` a vertex height lies in `ℤ/(2(i−j))` with `|i−j|≤4`, so it cannot equal `∓1/5`. ✓

The three cases:
* **Strict case `min H>−e/h`.** The initial disks avoid the line, `‖A‖=‖B‖=1` there, and `a−b` is harmonic with zero slope on both rays. Hence `log|A|=log|B|=½log|U|` off `{|U|≤1}`. At the sample `log|U|=e=±1`, which contradicts `log|A|=1`. ✓
* **Equality case (`h=3` only).** The minimum vertex is a vertex (not a segment) carrying a root of s. There `‖AB‖≤1` together with `‖A‖,‖B‖≥1` gives `0`, which can serve as a boundary value. ✓
* **Case `min H<−e/h`.** On `I`, `a+b=0`, and both a and b are convex, hence linear.
  * Constant subcase: `a=b=0`, then two exterior balanced trees. ✓
  * Nonconstant subcase: the slope is `±h` by orbit sizes, so all jumps of a are at `≤r₋` and all of b at `≥r₊`. Every root of s lies at `r₀`, because `|A|>1` to the right and `|B|>1` to the left of `r₀`; the endpoints are covered. Hence `H=H(r₀)+2|r−r₀|`. ✓
* **Non-split poles.** The Galois reflection `r↦2r₀−r` would have to preserve the root-radius sets of A (left of `r₀`) and B (right of `r₀`), which is impossible. So the poles split. ✓
* **Split case.**
  * `4r₀∈ℤ` from the slope-±2 lines and `hr₀∈ℤ` from the slope-h line give `r₀∈ℤ`.
  * Sample right of `r₋`: `log|A|=−hr₀ ≠ 1`.
  * Sample left: `H(r)=−2r` forces `e=1` and `r₋=1/(2h)`. Then all jumps of a are at `r₋`, so `a(0)=1−hr₀≠1` since `r₀>r₋>0`. ✓

The theorem is pointwise: no rational point with `v_p(s)=0`, `v_p(A)=−1`. It uses no linkage or valuation bounds.

**Consequence.** For the ±p letters on two-pole curves, deg 2 is excluded by Capelli (§3) and deg 4 by this theorem. Pole orders are equal at conjugate poles, so the degree is even and the minimum is 6, as stated. The degree-≥6 case is open.

I did not test the theorem numerically; it is hard to build nontrivial hypothesis-satisfying families. This is a logic review only.

## 3. §7 mixed identity: required wording fix R2-1

`ab=P⁴+48` and `1/x+1/y+1/z=4/p` hold identically (sympy). The 2-adic analysis is right:
* `v₂(u)≠0` gives `v₂(z)=−2`;
* `v₂(u)=0` gives `P≡4 (8)` and `v₂(z)=−6`.

However, the note places it "on the equal-degree escape of §2", and that branch was defined under `p∤x`. Here `x=p·P(P+6)a/96`. When `v_p(u)≥0` this has `v_p(x)≥1`. When `v_p(u)<0` it has `v_p(x)=1+8v_p(u)<0` (p ≠ 3), so x is not integral. **So p divides x and y at every p-integral specialization.** The identity lives in the `p|x,y` branch, the other branch §2 leaves open; it is not in the `p∤x` equal-degree branch.

**Fix:** relabel the example. It also does not show that the `p∤x` equal-degree branch carries a polynomial identity. Nothing else depends on this label.

## 4. §8 even detour: correct

Symbolic checks (sympy): `tk−1=(t+1)(st−1)`, `g(p+m_s)=s(t−1+s−s²+s³)` and `g(p+m_k)=k(k⁴+t)/(t+1)`. That gives `x/k=(k⁴+t)/(4(t+1)g)`.

Divisibility:
* `(t+1)g | k⁴+t` follows from `tk≡1` and `k⁵≡−1 mod f`.
* `g | Φ₁₀(t),Φ₁₀(k)` follows from `t≡s⁻¹` and `k≡s mod g`. `g≡−1 (8)`.
* `(k,t)=(s−1,t)=4` removes the odd primes of `k` from `x/k`.
* `k=4·odd` gives `k⁴≡256 (4096)`, so `v₂(k⁴+t)≥10` and `v₂(x)≥10=5v₂(k)`.
* Thus the denominators are exactly `s⁴`, `t⁴` (not allowed) and `w⁴` (odd).

p-coprimality: `(s/p)=−1` by Jacobi reciprocity (no `p∤m` presupposed). With `st≡1` and `k≡s mod p` this gives `p∤t⁵+1, k⁵+1`. ✓

**Scope.** The row-3 output has *even base* `k` and ratio `y/z=2¹⁰w⁵`. It is not a §1-type quintic packet with carrier k, since `(k,x/k)≠1`. Its allowed carrier is `w`, with `w|x` and `(w,x/w)=1` (asserted in the script). So §8 does not contradict the restricted §4, as the note says.

**d-extension.** If `ℓ^a∥d` then `v_ℓ(s−1)=v_ℓ(k)=a` (because `v_ℓ(t)≥4a`). The intermediate denominator is `t⁴/d`, and `v_ℓ(k⁴+t)≥4a` erases ℓ completely, giving final denominator `w⁴` with `ℓ∤w`. ✓

**Replay.** The script asserts all of this on `(110881,29,31)`, `(12103561,117,71)` and `(2359316048161,77,31,d=19)`. These are hard classes 1, 1 and 121 mod 840, and I checked the trial-division factorizations.

## 5. §8 Corollary: correct

* **Congruences.** `71|Φ₁₀(117)` ✓. `p=(st−1)/71` lands in `1 mod 840`: I checked this prime by prime at 8, 3, 5 and 7. Lifting at `71²` keeps p a unit. ✓
* **Primitivity.** p is in a single class modulo `sM/71`, and p is a unit at every prime of the step. ✓
* **w is a unit at the step primes:** at 71 via s; at 5 and 7 via `71+s≡3, 6`; at primes of `s(s−1)` including 3 via `k≡−1` or `k≡2`. ✓
* **Sieve.** It uses `1/φ(q²)` per small q, Brun–Titchmarsh for `Y<q≤X^{0.2}` and trivial counting above. This is standard and gives a positive lower proportion of primes for fixed n (and d).
* **Independent replay.** I wrote my own CRT construction of the progression, my own packet checker and used sympy `isprime`/`factorint`. For `(n,d)=(2,1),(3,1),(2,13),(4,11)`, the first 300 progression terms contained 51, 39, 19 and 26 primes p respectively. All had p ≡ 1 mod 840 and the exact denominators `s⁴`, `t⁴/d`, `w⁴` with w odd. `w` was squarefree in 50/51, 39/39, 19/19 and 25/26 cases. Starting caps were `2·v₃(s)` = 4, 6, 6 and 10.

## 6. §9 same-window test: correct

* **Criterion.** `y=pK(sr²U+V)/(mV)` is integral iff `m|sr²U+V`, which is iff `m|U−VH²` (using `sr²≡−H⁻² mod m`). z then has exact denominator `r²` and `rad r|y`. **Brute force:** 536 hard-prime C-packets (odd `s<80`, `p<3·10⁵`), all `r|s²` with `H>1` and all coprime `U,V` with `UV|u`. That is 53376 tests with 0 mismatches between the criterion and the direct integrality-plus-denominator test.
* **Size gap.** `VH²≥m`. If `p²H²<m` then `m|4swU²−p²H²`, which is odd and nonzero. If `p²r²<m/2` then `m|4wV²+p²r²`. With `u≍s²`, `m≍s³` these give `s^{3/4}≪r≪s`. Each displayed exact inequality held on all 2829 brute-force hits; the small cases are not asymptotic, so this checks the algebra only.
* **Certificates.** Both are replayed by the script. `359125552801≡1 (840)` and `=4·117·2863313·2·134−2616911`. `10773657233≡353 (840)` is not a hard class, and is not claimed to be.

## 7. Not checked

* A numeric test of the §7 local theorem (logic review only).
* Siegel's theorem itself.
* z86 C.
* Sieve constants beyond the logic and the finite progression replay.
* §9 discovery searches (the note does not claim they are replayed).
* Degree ≥6 carrier curves (left open by the note).
* Literature priority (none claimed).

## Required vs optional

**Required:**
* **R2-1.** Relabel the §7 mixed polynomial identity as lying in the `p|x,y` branch. The `p∤x` equal-degree branch is still unexemplified.

**Optional:**
* In §4 change "non-packet" to "non-allowed (e.g. even-root) packet, cf. §8".
* Update the §0 Review line to §§7–9.

**Promotion.** After R2-1, §§1–9 support scoped FRONTIER §6 lines:
* the p-adic degree law;
* deg-2 trace-conic rigidity for C, and the deg-≤4 exclusion for the ±p letters;
* the §4 odd-return singleton;
* the §8 even detour, which gives cap 2 from arbitrarily high starting cap on prime progressions; this is packet-level, not e\*;
* the §9 same-window size gap.

None belongs in STATUS §1 per the AGENTS.md gate. R2b is still outstanding for whatever it adds.
