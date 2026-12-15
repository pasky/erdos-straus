Result: Independent hostile Opus review of `notes/z108/SEEDS.md` at 934aaa6c8 — **ACCEPT as PROVED in the stated scope** (rel. PNT/Mertens in fixed APs, BV, fundamental lemma, Iwaniec semilinear sieve, upper sieves); no MUST fix; editorial items only.
Label: Assessment (review)        Triage of reviewed note: BARRIER-SCOPED agreed        STATUS delta: none (agree)
Scope: Whole note §§1–5 + screen table. Not covered: an independent derivation of the semilinear f(s) formula (checked against z82 `GAP11_JLL` §4.1 and Iwaniec's κ=½ functions), Potter–Foxworth README wording.
Review: Claude Opus 5.5, cross-lab of the GPT-authored note. Replay: `data/z108/xreview/review_seeds_opus_toy.py`.

# Verdicts by claim (commit 934aaa6c8)

| claim | verdict |
|---|---|
| §1 Potter–Foxworth counterexample `p=2689,u=19,x=677` | **CERTIFIED** (replayed: p, x, 673 prime; (p/19)=−1; −px≡13; divisor residues exactly {1,3,5,6,10,11,12,15,17}). The quoted Step 2 Lemma/Consequence text matches the pinned `docs/DETERMINISTIC_PROOF.md` (fetched once read-only). Step 3 does use the full-period density `(1/2)^{π(U)}` with `U≍log n·log log n`, i.e. modulus ≫ n, with no discrepancy argument — critique correct. |
| §2 window criterion, `k=3`, `k=7` | Correct; agrees with z81 `GAP_ES` §3 (2 is a square mod 7, `x₇` even since p≡1 (8)). |
| §2 offsets, distinctness, "first M seeded offsets" | Correct: `q_s|x_k`, `k≡3 (4)` ⇔ `k≡−b mod 4q_s`. Distinctness: second kind `≡−b (q_s)`; `4q₁−b>3Q/2≥q_R`. |
| §2 "−1 in the generated group" at `k=q_s` | Correct: q_s≡3 (4), subgroup containing a nonresidue has even order. |
| §3 local data, integrality of every `F_k`, units at all primes ≤Y | **Checked prime by prime**: ℓ=2 (p≡b mod 2^{v₂(4i)+1}, gives F odd, x₃, x_q odd); odd ℓ≤B; `l_i` (`b+q_s≡b(4i+1)/(4i)`, `l_i>b+3`); `q_t` (same s: F≡1 or b/4; s≠t: `x_k≡iq_s mod q_t`, and `q_s+b` is even, `<2Q≤2q_t`); other ℓ ≤ Y (J+1 forbidden classes, `(ℓ−1)/2>J+1` since ℓ>B). All correct. |
| §3 first R nonresidues by reciprocity | Correct: `(q_s/p)=(b/q_s)=(q_s/b)=−1`; ℓ≤B via b≡1 (ℓ), 2 via p≡1 (8), `l_i` via `(b/l_i)=(l_i/b)=1`, b and the rest of the primes ≤Y via square classes; Y>q_R. |
| §3 "success ⇒ two distinct exponents on F_k" | Correct (pure algebra on the finite list, same list as z81 `GAP_ES` §2 but tested only mod one prime `l`; necessary condition mod `l | k` suffices). **Toy replay**: b=73, B=3, l=(293,877), q=1033798291, 400 primes p: 0 constant-exponent hits mod k and mod l; mod `l_i` there are 107/362 and 70/383 genuine successes, all with nonconstant F-exponents; every prime F_k failed in full mod k. |
| §4 lower sieve (FL × semilinear) | Correct. Disjoint prime sets, so no Nath–Xie presieve issue. With `L_i≤1≤U_i`, `LU+UL−UU` is monotone as in `GAP11_JLL` Thm 3a. The coefficient is `≥f(s)−O(e^{−c/δ})`, and `s−1=δ/(1−2δ)` gives `f(s)≍√δ`. Level product `X^{1/2−δ/4}` is inside BV with W fixed. |
| §4 two-inert tail switch cost `δ^{3/2}V` | **Recomputed**: r-sum `log((½+δ)/(½−δ))≍δ`, m-sum `≍(δL/logY)^{1/2}`, sieve on t with η=η(J)>β (essential: sifting t,p only to X^β would cost β^{−2}=δ^{−4}), and `W/φ(W)≍logY` give `≪_J δ^{3/2}V` versus `c_J√δV`. Correct. |
| §4 g>7 or no hit `o_W(V)`, square factor | Correct (extra half dimension; `Σ_{ℓ≥X^β}X/ℓ²`). |
| §5 success cost `≪_{J,β}V/(l−1)` | Correct: `rt≡F_k/m` and `r^e t^f≡c` give `r^{e−f}` fixed, ≤2 roots; dimension `2+½+(J−1)` matches V's `J+3/2` after `W/φ(W)≍log Y`; the t-progression mod `W/(4s_k)` is reduced, `s_k` cancels. Remainders are `≪X^{1−β/2+o(1)}`. |
| quantifier order | Consistent. δ, β, η depend only on J; then B, b, `l_i`, q's, Y and W; `l=l_i` or `q_s` is large compared with `C_{J,β}/(c_J√δ)`; then X→∞. No circularity, since §5 constants do not depend on b, q, l or Y. |
| consistency with earlier PROVED upper bounds | No contradiction: FRONTIER §5.1 joint failure `O(X/L^{1+(J+1)/2})` for J+1 fixed windows is ≥ the lower bound `X/L^{J+3/2}`; z81 `GAP_ES` §2 seeded upper bound `L^{−1−Σ(1−1/(2r_min))}` is also compatible. |
| priority/scope | This is a genuine unconditional analogue of z81 `GAP_ES` §2, which needed Dickson. It adds the `k=q_s` offsets but trades GAP_ES's `g>4J−1` for `g=7`. The note says so. It does not overlap z84 `BUDGET_MULTI` (forced boxes) or z83 `ES_JUGULAR` C (programs). BARRIER-SCOPED is appropriate, with no STATUS change. |

# Counterexample attempts (all failed)
1. Coincidence `q_s+b≡0 (q_t)` blocked by parity (`q_s+b` even, so it cannot equal q_t) and by `Q>2b`.
2. Hidden prime of `x_k` (2-part, `q_s²`, primes of i, a common factor with F_k): every one is excluded by the precision and roughness. The toy confirmed `v_q(x_k)=1` where it was imposed.
3. Constant exponent with `F_k` non-squarefree: excluded explicitly, and the cost is negligible.
4. Hidden dependence of the §5 constant on `s_k` or l (which would break the "choose l last" step): none found.

# Editorial items (optional, no MUST)
E1. §3 "larger than all absolute numerators and denominators of 1+c" — only `l∤num(1+c)·den(c)` is used. It is fine as written.
E2. §5 `ω(F_k)≤2/β` can be `≤1/β`. This is harmless.
E3. Put the order "δ,β(,η) depend only on J and are fixed before §3's test primes" at §3, not only in the last sentence of §5.
E4. In (3) the hidden `η^{−2}` in `≪_J` should be named. The note's argument depends on it being δ-free.
E5. §0 Review: point to this file.
