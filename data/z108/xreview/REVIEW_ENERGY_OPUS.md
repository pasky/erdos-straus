# Hostile cross-lab review: `notes/z108/ENERGY.md` + `scripts/z108_energy.py` at 6869f0d8b

Reviewer: Claude Opus 5.5 (author lane: GPT/Astra). Base: z107 worktree, files read with `git archive 6869f0d8b`.
Independent replay: `data/z108/xreview/REVIEW_ENERGY_OPUS_replay.py` → `…_replay.txt` (4 s, <100 MB).

**Overall verdict: ACCEPT WITH FIXES.** I found no mathematical error in either the positive theorem (relative to the
z105 compiler) or the §5 DOR falsifier. The fixes concern scope and attribution: the "prime family" has **no new ES
content** and has an astronomically large effective onset, and the Pell clock is the classical Davis–Matiyasevich
exponentiation lemma. Neither the note nor this review makes or contains any ES/large-prime claim. METHOD-CX triage is right; STATUS delta none is right.

## 1. Verdicts by claim

| claim | verdict |
|---|---|
| §3 elliptic register (1) `log A ≍ √log n` for every ordinary window answer | **ACCEPT** (rel. Mordell–Weil and Néron–Tate). Max over `i,±` of `±4⟨Q,G_i⟩` is a norm on `E(ℚ)⊗ℝ`. Replay on `y²=x³−2`, `G={(3,5)}`: `log A/√log H(Q) → 2.34≈2√κ`, `κ=log H(kP)/k²≈1.35` (k≤70). |
| §3 Pell window, `j=r`, `t≍(log n)^{1/8}` | **ACCEPT**. Every bounded solution is a power (descent proof correct; replay brute-forces all solutions `x≤10¹²` for `3≤c<40`). `y≡r (a−1)`, `x≡1`. `r=O(√log n)<A−1`. |
| §3 small powers (3)–(4), robustness against fabricated incoming states | **ACCEPT**. `(b−c)²≡c²−1 (M)` gives `x+(b−c)y≡b^k`. The exponent is forced by `x≤n`, `c≥A`. No overflow, since `(t+5)log(2c)≍(log n)^{5/8}`. `b^k<A` because `log b^k=O(t²log t)`. |
| §4 factorial floor, binomial digits | **ACCEPT**. `0≤t^i/C(t,i)−i!≤i!i²/t<1` on `t≥i^{i+3}`; replay checks it. |
| §4 moving-root dichotomy (`e|d²`, or `e=sd` with `s` a prime dividing `X`) | **ACCEPT**. The valuation proof is correct: `min(a,b)≤2min(a,c)` when `b≤2c`. Replay covers 780 000 `(X,s)` cells. The Hensel lift is valid since `gcd(2z,d)=1`. |
| §4 split step (Jacobi/Gauss trace) | **ACCEPT**. Replay checks all 1610 primes `p≡1 (3)` below 30000: `4p=T²+3V²` is enumerated by brute force, and some solution has `T≡−C(2h,h)`, `T∈{−b mod p, −b mod p − p}`, `0<V<p`. The code's two-representative test therefore never faults at an ordinary prime. |
| §4 endpoint ⇒ no prime `l≡2 (3)`, `l≤m`, divides `X` | **ACCEPT**. This is the key certificate idea: a root of `−3` modulo `gcd(X,m!)` is a history-free certificate. |
| §1 positive theorem: every minimum succeeds at large standard `n` under the two tests | **ACCEPT rel. z105 §§19–24** and U-totality of each subsearch. At standard `n` the box is ordinary, so "any DOR" adds nothing. Fault exclusion holds for **all** valid incoming states, not only reachable ones (checked step by step). `m` is unique by (6), and `m∼(1/8)loglog n/logloglog n` exceeds the `1/16` bound eventually. |
| §6 relative density one on each fixed reduced progression | **ACCEPT** as stated, but see MUST 1. |
| §2 every checked `W` witness gives an energy **zero**, so the energy is nonnegative on the box | **ACCEPT**. In z105 (6), if `E(s,w)≥1` then `H` dominates the possibly negative `Kd(w)`. Otherwise `d=c(s)∈[0,L]`. |
| §5 height-insertion lemma (`R` is a DOR) | **ACCEPT**. I re-derived it. (i) After clearing by `(2DL)^e∈C`, nonzero `a_i'σ(a_i')∈B` forces a term of size `>C` in each pair `±i`. In the large-coefficient case `cZ^i<Z^{i+1}<b`. (ii) Distinct degrees are in distinct archimedean classes, via integer parts of `F` from `B`. (iii) Constants specialize at `Z_*=x_*+y_*√D` into `B`, because `u,v↦B` by the residue choice. The cut type is finitely satisfiable over `RC(K)`. |
| §5 false `2^5` graph | **ACCEPT**. Replay for `v=2..12`: `32·⟨4^{c−1}⟩` is exactly the class `2 mod 3` mod `3^v`, and the `B`-power mod `L=M(c−1)` has `y≡5`, `x≡1 (c−1)` and residue `M−1>t`. All quotient witnesses lie in `R`. With `m=1`, `F(1)=D_1=1`, `z=0` the endpoint is genuine and all other graphs are honest in `B`. |
| §5 `n` stays prime | **ACCEPT**. `L` is a unit mod `nR`, `R[1/L]=B[1/L][x,y]/(x²−Dy²−1)` (injective by monicity and freeness), and the reduction is a smooth conic over the field `B/nB`, which is geometrically integral. |
| F1–F4 table | **ACCEPT**. F1 is checked: `m²≡−3 (l)` is impossible for `l≡2 (3)`. Nit: odd squares coprime to 6 are *all* `≡1 (24)`, so "scaling handles some other squares" means only the even squares and those divisible by 3. |

## 2. MUST fixes

1. **The prime family has zero new ES content and an astronomical onset; say so in §0 and §6.**
   * Every covered input is covered by a classical identity. Off `1 (24)` the residue-class identities apply. On `1 (24)` the input is covered by (5) at a *standard* prime `l≡2 (3)` with `p≡−3 (l)`, a fixed residue-class family (Mordell type; compare z105 §28, "easy hit direction").
   * Rate: the relative density of misses on `p≡1 (24)` is `≍∏_{l≤m,l≡2(3)}(1−1/l)≍(log m)^{-1/2}≍(logloglog p)^{-1/2}`.
   * Effective onset, independent of the choice of curve or generators: the first useful test is `l=5`. It needs `m≥5`, hence `t≥5^8`, hence `r≥5^32≈2.3·10²²`. Since `x_r≥(2+√3)^r/2` and `x≤2An`, this forces `log n≳10²¹`.
   * For the concrete `G={(3,5)}` the replay gives `log n≈3·10⁴⁵`. Even `m≥2` needs `log n≈6·10¹²`, and for `n≡1 (24)` with `t<2` (roughly `log n<1.4·10³`) the code takes the **fault** branch.
   * Consequence: for every `n≡1 (24)` below `exp(10²¹)` all minima are bad. In any computable range the code succeeds exactly off `1 (24)`.
   * Proposed §0 Scope addition: "No new ES coverage: each covered `n≡1 (24)` is a classical `p≡−3 (l)` identity for a standard `l≡2 (3)`. Below `exp(10²¹)` no `n≡1 (24)` is covered, and misses decay like `(logloglog n)^{-1/2}`. The content is uniformity of minima only."
2. **Attribution of the clock.** `y_r≡r mod (a−1)` and `x−(c−b)y≡b^r mod (2bc−b²−1)` are the Davis–Matiyasevich–Robinson Pell exponentiation lemmas (M. Davis, *Hilbert's tenth problem is unsolvable*, AMM 80 (1973), §2; lemma numbers not re-verified here). (4) is exactly this lemma with `M | 2bc−b²−1`.
   * In-repo precedent: the open Pell guard `X+Y√D=e^n`, `Y≡n mod s` in z83 `BCM_TS_LDIV` (G). Its scalar-descent robustness in those towers is the opposite situation to §5 and is worth one sentence of contrast.
   * Gauss's congruence `C(2h,h)≡−L` for `4p=L²+27M²` should be named. The inline proof is fine.
   * Weak-arithmetic Pell literature that should be cited as related (not checked by me): D'Aquino, JSL 63 (1998), already cited in z83 `IE1_DECIDER`.
   * Without these citations the phrase "a clock immune to false starts" reads as new mechanism. The genuinely new part is the composition: sub-power elliptic register, history-free moving root, all-minima energy.

## 3. SHOULD / nits

* "Neither a fixed menu … nor a mere repeated search with a countdown gives this result" (§1). The first half is proved via z83 §5 density zero versus density one here. The countdown half is a heuristic and should be labelled Assessment.
* §6 sparse control `n=4·7^k−3`: the restriction "even `k`" is unnecessary, since every `k≥1` gives `n≡1 (24)` and `X=7^k`. Odd `k=1,3` give the squares `25` and `1369`; if avoiding squares was the intent, say so.
* §5 uses the freedom `M=3^v` and the factor 2 in `r=5+2(c−1)w` for a clean group-theoretic proof. The falsifier does not depend on that freedom. With canonical `M=2bA+1`, any `w` with `32·2^{(c−1)w} mod M∉[0,t]` works whenever `2^{c−1}≢1 (M)`. Stating this robustness would strengthen the METHOD-CX.
* Proposed FRONTIER §6 line (merge with the z105 §26–28 entry): "Genus-0 (Pell/torus) clocks in an all-minima code: correct over ℤ, falsified by a transcendental torus point inserted in the cut between `A^ℕ` and `n` above a true-arithmetic prime (z108 `ENERGY` §5)."

## 4. Follow-up I request (optional, for the lane)

* **Genus test.** The falsifier works because the Pell conic is a torus: its coordinate ring is a Laurent ring, which makes discreteness of the inserted point provable. The open question is whether a register using a curve with no such parametrization can be faked in the same way, for example the elliptic window itself (a fake `Q` with correct window height but wrong `A`), or a clock read from a genus-≥1 group. If insertion also succeeds for genus 1, record a single general "inserted generic point" METHOD-CX instead of one per clock.
* The proposed "multi-clock certificate" next step should first be screened against the observation that linked Pell units over one torus are still a torus (Laurent in one `Z`), so the §5 lemma likely transfers verbatim.

## 5. Coverage and non-covered dependencies

Covered:
* the full `ENERGY.md` text and script, with the script replay reproducing the author's counts exactly (4320/5/330/59/529/683);
* z105 `CLOSURE` §§19–28, z83 `U_TRAP` §§3–6 and `data/z105/xreview/PRIORITY.md`;
* an independent arithmetic replay (above).

Not re-audited:
* the z105 compiler (relied upon; prior R1–R7 reviews);
* the z78 `IE1_UNITS` §7 and z79 `IE1_BASE` §3 proofs that the elliptic window is a `U` search;
* the explicit U-derivations of each loop. They are accepted at sketch level, and faults make totality robust anyway.

Also not checked: canonical-height theory (standard), any original literature PDFs, and a full priority search.
