# Hostile cross-lab review — z122 LIFT (`notes/z122/LIFT.md` at b457328c1)

Reviewer: Claude Opus (Pi side agent z122-rlift), reviewing Astra-authored work.
Object: `git show b457328c1:notes/z122/LIFT.md` (138 lines, the whole diff `b417d43b5..b457328c1`; no scripts or data were committed).
Scope of review: §0 and §§1–4 checked line by line, §5 screens checked, the §1 "flow" bullet read against `notes/z121/BUDGET.md` §§1,2B. I checked the internal comparisons (DEDEKIND_ES §§1,4, O146 §3, z79 LOWER_TAIL §§9–10, STATUS §1A lower tails). I did not run an external priority search, as instructed.

**Verdict: ACCEPT-WITH-FIXES.** Theorems A, B and C hold as stated. I found no gap in the mathematics. The fixes are about scope and labels: an informal remark sits inside the PROVED label, a comparison is missing, effectivity is not stated, and the triage is overstated. Nothing here is a CLAIMED proof of ES. I found no major flaw.

---

## 1. Line-by-line audit of the mathematics

### §1 Set-up, bijection, projection, overlap (2)–(3): correct
* `k=4x−p ≡ 3 (4)`, `3≤k≤2p`, `(k,px)=1`. Since x<p, `(k,x) | p` and `(k,p)=(4x,p)=1`. ✓
* Bijection: write `y=gb`, `z=ga` with `(a,b)=1`. Then `ab | px` and `k | (px/ab)(a+b)`. Because `(k,px)=1`, this gives `k | a+b`. The converse is immediate. ✓
  Type split: if `p|a` then `p∤a+b`, so p divides exactly one of y,z (Type I). If `p∤ab` then p divides both (Type II). This matches the ET convention. ✓
* Projection `p↦4x`: preserves residues since `p≡4x (k)`. The Type I image `4x a₀/b` is an integer `≥4`, because `a₀b|x`. Each type is injective on projected ratios. ✓
* (2) ⇔ the two types share a projected ratio. Type I images are integers divisible by 4. So a common value is a Type II integer ratio `d=a`, `b=1`, with `4|d`, `d|x`, `k|d+1`. The Type I preimage is `p/(x/m)`. The converse checks via `p+x/m ≡ (x/m)(4m+1) ≡ 0 (k)`. ✓
* (3) and the two explicit pairs: verified symbolically. They were also verified by exact `Fraction` arithmetic at every (2)-hit in the replays of §3 below. The example `p=4201, k=23, x=1056, m=132, j=23, Z=2` checks: 4201 is prime, `528|1056`, `529=23²`, and both triples sum to 4/p. ✓
* `Λ_H` membership: Type II images have `|v_r|≤v_r(x)`. Type I images have `v_r ∈ [v_r(4x)−v_r(x), v_r(4x)+v_r(x)]`. Both lie in `Λ₂`. ✓
* Rank-≤1 consequence: valuation vectors on a line are integer multiples of a primitive vector, so hits are `U^n`, n>0. `U≡U²≡−1` would force `k|2`. Hence two distinct hits include an exponent ≥3. With m-th powers (m≥3) excluded, there is at most one projected value, so at most one completion per type, and both types occur ⇔ (2). ✓
  **The power proviso is genuinely needed pointwise.** The replay found rank-one, non-overlapping both-type windows where the Type I image is a cube of the Type II image:
  * `p=1913, x=484=2²·11², k=23`: Type II ratio 22, Type I ratio `p·11/2`, projecting to `10648=22³`;
  * also `p=1889, x=486` (`54³` vs 54), `p=1949, x=500` (`50³` vs 50), `p=2677, x=676` (`26³` vs 26).

  Theorem B is therefore necessary, not cosmetic. Adding one of these as an example would help (optional).
* "If k<p, x is least": `y,z>px/k>x`. ✓

### §1 second bullet ("flow version", BUDGET lifts): informal, not covered by the proof
The linear-algebra core is right. The kernel of the projection is the single direction of the long column `4x/p`. So any column set that projects into `Λ_H` at rank ≤1 spans a lattice of rank ≤2. Its Legendre bit sum is even, because `(4x/k)=(p/k)` at a prime pivot. The sentences "An integer sign lift with this long column is exactly an integer sign lift on the projected axes" and "lift failure here already occurs on the long column and at most one further column" are plausible. However, they are not stated as a lemma and not proved. The bullet also needs a prime k (Legendre bits) and bounded p-entries in the columns (for bounded charge). It currently sits under the §0 PROVED label. **Fix R1.**

### §2 Theorem A (rank ≤1 of `Λ_H` at all late windows, almost all p): correct
I checked every step:
* Counting pairs `(x,k)` bounds the number of bad primes, since `p=4x−k`. ✓
* Bin decomposition into `m=(2H+1)²` labels: per prime, e occurrences with digits in `[−H,H]` can realise any pair of exponents with absolute value ≤He. ✓
* Large bin: the reduced numerator or denominator of `R≢1` with `R≡±1 (k)` is ≥k/2. It is bounded by the product of `n_i^{|a_i|}` over at most m bins (a shared prime only makes lowest terms smaller). Hence `n_j≥(k/2)^{1/(Hm)}`. ✓
* Elimination: `T≠1` by independence (`a_j≠0`) and `T≡±1`, so `k | A±D≠0`, which does not depend on `n_j`. Also k is coprime to every bin, so `k|N`. ✓
* The number of `n_j` classes is `≤2H^{ω(k)} ≪_H k^{δ/2}`. With `V≥n_j≥(k/2)^δ`, the count is `≪ V K^{−δ/2}`. ✓
  Summing over `k|N` gives `X K^{−δ/2} Σ τ(N)/∏n_i`. The bound does not depend on the k-range, which is right: k is forced to divide N. ✓
* (4): `N≤M≤2(2Y)^{Σ|c_i|}`, so L is bounded in terms of H. The greedy grouping gives ≤2L+1 groups, since consecutive groups multiply to more than 2Y. There are ≤L large prime occurrences, each costing a factor 2. Then `d|N` becomes a unit-power congruence in y modulo d, using the coprimality of N to all other bins *including y*. The root count is `O_H(1)^{ω(d)+1}`. The harmonic block sum uses `1/Y≤2/d`. ✓
  Restricting to "y is the largest bin with `c_i≠0`" is only an indicator. ✓

**Unstated but material: the size of C.** C is effective but astronomically large. For H=2: L≈2H²m+1≈201, and the block sum is `Σ τ(d)^{403}…/d ≈ (log Y)^{2^{403}}`, with δ=1/50. So `C ≈ 100·2^{403}`. A heuristic second-moment count suggests the truth is `log^{O(1)}` with a modest exponent (about `log^8`). That is still `>p` for all p below roughly 10¹². "Polylogarithmic gap" is formally correct but vacuous at every computable scale (see §3). **Fix R2.**

### §3 Theorem B (powers): correct
* `(u/v)^l∈Λ₂` forces `∏ r^{⌈l v_r(d)/2⌉} | 4x`, which is `≥d^{l/2}`.
* At most `2^{ω(d)}≤τ(d)` splits; `k | u^l+v^l ≤ 2d^l`, so there are `O(d^{l/24})` values of k.
* `d^l≥k/2>K/2`.
* The sum `Σ τ(d) d^{−11l/24} ≤ (K/2)^{−1/12} Σ τ(d) d^{−3l/8}` converges at l≥3.

✓ Combined with A at H=2, B follows, including at non-least x.

### §4 Theorem C (≫log²X common least denominators): correct
* Admissible triples give (2) at `m=sℓ`. ✓
* `(k,ℓ)=1` follows from `k|4sℓ+1`. ✓
* Conditional independence across primes `ℓ>X^{1/8}`, given P modulo `lcm(16s)`: the primes of `lcm(16s)` are `≤X^{.01}`. ✓
* At most one hit per ℓ: k is unique since `k<ℓ`, then s since `s<k` and `4ℓ` is invertible mod k. So `Var≤M`. ✓
* `E M ≪ Σ 1/(φ(16s)φ(k)) ≪ log²X`, by Brun–Titchmarsh with `k≤ℓ^{1/3}`. ✓
* Transfer:
  * moduli `≤16X^{.02+1/3}<X^{1/2−ε}`;
  * the three classes of terms (NN, NM, MM) give `b_q ≪ τ(q)^4 log⁴X max_{n|q}τ(4n+1)²`;
  * `Σ b_q²/q ≪ log^{O(1)}`, by Cauchy and `Σ_n τ(4n+1)^8/n ≪ log^{O(1)}`;
  * `E_q≪X log X/q`;
  * BV, then Cauchy. ✓
* Centre:
  * `M₀(P) ≫ Σ_s (log X)/s ≫ log²X`, uniformly over odd P;
  * `Σ_{k≤X^{.04}} e_k ≪_A log^{−A}X`, by BV at every `t∈[X^{1/8},X^{1/6}]` with level `X^{.04}<t^{1/2−ε}`;
  * BT at modulus 16s. ✓
* Chebyshev: `Σ_p(N−M)² ≪ X log X`, so the exceptional set is `O(X/log³X)`. ✓
* Distinctness: two hits at one x share k. If `d≠d'`, Theorem B (B=3, with `k>X^{.02}` far above `log^C`) is contradicted. Then `sℓ=s'ℓ'` with `ℓ>s'` prime gives `(s,ℓ)=(s',ℓ')`. ✓
* "Exactly one of each type" and "least" (`k<p`): ✓

One thing is unstated: **Theorem C is ineffective** (BV, via Siegel). It is also vacuous until X is astronomically large, since `(X^{.02},X^{.04}]` contains an integer ≥3 only once X exceeds about 10²⁴. **Fix R2.**

### §5 screens
* F1: `(d/k)=(−1/k)=−1`. For an odd square n coprime to x, `(r/k)=(−1/r)²=1` for odd r|x. At 2: `k≡−1 (8)` when 2|x. ✓
* F4: at 3361 the Type II windows are exactly x=841 (k=3, ratio 29) and x=850 (k=39, ratio 34/5). Neither is ≡0 (4). Replayed. ✓
* F2 and F3 are disclaimers. ✓

## 2. Comparisons and scope
* **Missing internal comparison (Fix R3).** STATUS §1A already records almost-all lower bounds `f_I(p), f_II(p) ≫ log³p` (z79–z80 lower tails, `R_BELOW_619`). The `≫log²p` count of Theorem C is therefore **weaker as a count**. What is new is that both types occur at one and the same x and are unique there, together with the classification (A, B). Without this sentence, a reader of the proposed STATUS line could take it for a counting record. The note should also cite Elsholtz–Tao (ET) for the Type I/II convention it uses.
* O146 §3 (twin slices): the disclaimer is accurate. Lemma 3.1 pairs a Type II row at `x=abd=(p+e)/4` with a Type I row at `d'=(pe+1)/4ab`, i.e. at a different least denominator. (2) instead keeps x fixed.
* DEDEKIND_ES §§1,4: (3) is indeed a three-letter HJ-type word `kj·(4Z)−k−4Z` with middle letter j. "No new soluble slice" is the right scope.
* z79 LOWER_TAIL §§9–10: the pinned-prime / conditional-Bernoulli moment method is the right precedent. Theorem C uses only the second moment.
* No external priority search was done (per instruction). I know of no published statement of "at most one completion per type at every x with `k>log^C p`, for almost all p". This is not a priority assertion.

## 3. Independent replays
Each was run with `uv run --offline --no-project python`, `ulimit -v ≤2000000`, `timeout`, one process. The scripts are in `/tmp/liftrev/`; they are not committed, since this lane may write only this file.
* **Bijection and types by brute force** (`brute.py`): for all primes p≡1 (4) with p<400 and every x in the window (3448 windows), I enumerated all `y≤z` with `1/y+1/z=k/(px)` directly. The counts by type equal the counts from the (a,b) parametrisation. No solutions occur with p∤yz. 0 mismatches.
* **Pointwise classification** (`replay.py`):
  * p≡1 (4) primes in [1000,3000] (131 primes, all windows), and every 45th such prime in [10⁵,2·10⁵] (94 primes, all ~50k windows each).
  * At every window, the set of common projected values equals the set of d in (2): 0 failures.
  * Every (2)-hit gives both triples of (3): exact `Fraction` check, 0 failures.

  | range | x with a completion | x with ≥2 completions of one type | both types | both 1+1 overlap (2) | both 1+1 non-overlap: rank 2 / rank 1 (cube) |
  |---|---|---|---|---|---|
  | [10³,3·10³] | 3224 | 525 | 673 | 36 | 226 / 4 |
  | [10⁵,2·10⁵] sample | 8727 | 1008 | 1190 | 122 | 364 / 0 |

  The largest k with ≥2 completions of one type has median 43 and maximum 343 on the first range. On the second it has median 471 and maximum 5611 (`≤0.031p`). For `k≥2^{13}` (second range) every window had ≤1 completion per type, and every both-type window was an overlap.

  This is consistent with A/B, but it **cannot test them**: the threshold grows roughly like `p^{1/2}` here, which is below any honest `log^C p`. These replays are EVIDENCE for §1 only.

Not checked: any numerical instance of Theorem C (empty range at computable X); the BUDGET-flow bullet beyond its linear-algebra core; external literature.

## 4. Required fixes (by location)
* **R1 (§1, second bullet; §0 Label).** Do one of the following:
  * state the flow/lift remark as a lemma with hypotheses (prime pivot k; columns with bounded p-entries, so that they project into `Λ_H`; long column imposed) and give the 3–4 line proof, using the rank-≤2 lattice and the even bit sum of the long column;
  * or label the bullet "Assessment" and exclude it from §0's PROVED.

  §0 "This comes from…" should cite Theorems A–B only.
* **R2 (§0 Result, Label, STATUS delta; Theorems A, C).** Write "for some effective but astronomically large absolute C" (or give the order, `C≍2^{O(H^4)}`). State that Theorem C is ineffective (BV) and vacuous below an astronomically large X. Reword "every first denominator outside a polylogarithmic gap" to "every x∈(p/4,3p/4] (least or not) with `k=4x−p>(log p)^C`".
* **R3 (§0 or §4 and the STATUS delta).** Add the comparison: `≫log²p` is below the existing almost-all `f_I,f_II≫log³p` (STATUS §1A). The new content is same-x coincidence and uniqueness. Cite ET for the Type I/II parametrisation.
* **R4 (§0 Triage).** Downgrade from "HEADLINE candidate". This is a structural almost-all RECORD, which goes as a ≤3-line sub-bullet beside the z108 least-denominator item in STATUS §1 (B or A, whichever the orchestrator prefers for almost-all items). The rank-one remark goes as BARRIER-SCOPED, one line in FRONTIER §6, once R1 is done. It does not change "where everything ends".
* **R5 (§0 Review).** Update it to point to this file.
* Optional: add the cube example `p=1913, x=484` to §1 to show the power proviso is needed. Commit a replay script (the note has no data or scripts; the 4201 example is "trial division" only).

## 5. Triage and STATUS delta (reviewer's proposal)
Triage: **RECORD (structural, almost-all)** for §§1–4, plus **BARRIER-SCOPED** for the §1 lift remark. Not HEADLINE; it says nothing about a prescribed p (B6 respected, as the note itself says).

Suggested STATUS text (≤3 lines, beside the least-denominator item):

> **Late-window rigidity (z122, `notes/z122/LIFT.md` §§1–4; A–B elementary/effective, C rel. BV, BT, PNT, ineffective; Opus-reviewed `data/z122/xreview/REVIEW_LIFT_OPUS.md`; priority unchecked).** For some effective (huge) absolute C, outside `O(X/log³X)` primes `p≡1 (4)` in `(X,2X]`, every `p/4<x≤3p/4` with `k=4x−p>(log p)^C` has at most one unordered completion of each type. Both types occur iff some `d|x` has `4|d` and `k|d+1`. There are `≫log²p` such least denominators with `k>p^{.019}`. This is a same-x coincidence, not a count record: `f_I, f_II≫log³p` almost always (§1A).

Cross-review status: this is one independent other-lab hostile review, enough for a RECORD-class entry under the AGENTS §3 gate.
