# REVIEW_TOUCH_OPUS — cross-model hostile review of `notes/z123/TOUCH.md`

Reviewer: Claude Opus (side agent z123-rtouch). Author: Astra. Reviewed: `edeec0153` (§§0–5), and §6 plus the §0 change at
`01bd0f1de`. Read via `git show`; the reviewer's checkout does not contain the note.

**Verdict: ACCEPT-WITH-FIXES.** No claimed proof of ES. No major flaw found. The fixes below are about exposition and scope.
None of them changes a theorem. Triage METHOD-CX (3361 mixed touch) plus structural refinements of the loan test; the §6
switch is a sufficient arithmetic test (METHOD/NULL level). STATUS delta "none" is correct.

## 1. What was checked

**By hand, line by line**
* §1. I checked (2) as a purely algebraic identity. Both prefix matrices equal `o(S_g) Δ S_f⁻¹` for the shared suffix S, so
  the identity needs no geometry beyond the word sharing. I also checked the reduced word (3) (no cancellation, by the
  opposite end letters), the nonemptiness of X and Y (symmetry gives a positive diagonal product, while the outer signs
  `(−,+)` contradict that), and the run count (4).
* §2. I checked the end test: the full-run case gives `x≤λ` by decreasing monotonicity in the terminal parameter, and the
  partial-run case gives strict `x>λ`. I also checked the omitted-run convention `τ=−∞`.
* §3, Theorem M. I rederived (6) and its product identity. `z>0` is forced, since otherwise `x<0`. `K/z≥λ` follows from
  `U−z/λ>0`. On the V side, `U/z>μ` holds, but it needs one missing step (F1). The bound (7) uses continuant denominators of
  at least `s` and `s−1`. The single-power conclusion and `p>z²` follow.
* §4, Theorem E. I checked:
  * the chart conjugation by `[0,−1;1,0]` (A↔B, U↔K, z↦−z, Δ↦diag(1,p));
  * `U/K=xy+u(y−x)`, `N+L=2r+1`, (8) and its consequences `λ>x`, `axy<λ`, the full-run cut and `s≤N`;
  * `M₀≤s+2` (`≤3` at `s=2`);
  * the λ/x ratio bound (derivative and tail comparison) and the final chain (`(17/15)²>5/4` excludes `r≤7`);
  * all three `s=1` alternatives, including `−2S/(4hS−1)`, `−2h/(4hj−1)` and `a=2i−2v/Q≥3/2−1/(2Q)`;
  * `Q=U+2z`, which I rederived from the top row of (2) in the B chart;
  * `δ≤1/3−13u/6` (linear in λ and in 1/a) giving `u<.0258`, and `δ≤3/8−21u/16` giving `u<.0866`;
  * (9) and its derivation from the reflected end;
  * the `s≥3` bound `7/6` against `.91·(17/15)²≈1.1688`, which is tight but holds;
  * the `s=2` bound `5/4−u/12`, which needs `u≥.0287`;
  * `|X₁₁|=(1+4jh)(U−λz)`, which I rederived;
  * `e=1`, `λ<2`, `|X₁₁|>28.7`, `a>1.4808` and the final contradiction.
* §5. At 3361 I checked every number in (10), (11) and (12): E, w, p, q; R, u=1222; i=102, S=1121. I checked
  `A^βM=[−U,2h₀;2h₀−2βU,−R]` and the first column and lower-right entry of `B^αM_refl` against (10). `p+3=4·29²` holds. The
  EISEN §6 tuple `(a,b,D₀,d)=(1,29,29,10)` satisfies `4·29·29−30/10=3361`. Its denominators are 841, 10·29p and 10·841p,
  so p divides two of them.
* §6 (at `01bd0f1de`). I checked:
  * all three row identities, including the derivation `jE=Z+αK−h₀` from (10) and `p=UK−4h₀²`;
  * the general expansion `QH=p+4T²`, `Q=4nT−1`, `BQ=np+T` and `p=4TB−(T+B)/n`;
  * the second (10) version;
  * the `j=1` argument at the negative-z end, using `K=4nS−1+4h₀≥16h₀+15`;
  * every number at 261601: `UK−z²`, E, w, q, R, i, S, and `T=2, Q=607, H=431, n=76, B=32754`, which give
    `p=8·32754−431`;
  * the N matrix (`l=5, t=4, e=−105, f=−81`);
  * the degree-one exclusion (`34∤116`);
  * the failed square-root and charge tests;
  * non-coverage at 3361 (`65∤5`, `5∤1`, `409∤1`, `65∤177`).

**By exact replay (uv, Fractions, randomized, 0 failures)**
* Row-ratio ranges of `o(Y)`: in `(−1,0]` at a B ending and `>1` at an A ending (3000 words).
* Formula (5) for `o(YW⁻¹)`, with both starting letters of W (3000 cases).
* The x and y digit lists, with the omitted-run conventions, in both the A-starting and the B-starting chart (3000 + 3000).
* The diagonal-sign rule for signed alternating words that start and end in A (5000).
* The 3361 example:
  * M equals `[−307,4;4,−11]`;
  * P, C and D satisfy `ΔF_tot=o(G_tot)Δ`;
  * P is symmetric.

**Not checked**
* A second replay script hung, and I aborted it. It used an O(c) Dedekind sum on large entries; this was a reviewer-side
  bug, not a service issue. That script would have covered:
  * the Φ-based winding ν of P, C, D and the loan (only the run-count formula was checked, by hand: 3, 2, 2, 1);
  * the return check for the alternative (12) donor `(1,1,142,4,6,1,1),(1121,34,1137)`;
  * the numerical (10) relative matrix.
* The absence of `II₁` at 3361 and the list 13, 37, 97, 181, 193, 3361 in F4. I took these from STATUS §1F.
* The primality of 261601.
* All geometry:
  * physicality of the centres (quadrangle membership was hand-checked only at 3361);
  * the median and ordered-retiming lemmas, and that "both missing powers survive on an actual retiming";
  * the tile overlap of N and its realizability at 261601.
* Upstream THREE, EISEN, WINDSEMI and LOAN (taken as stated).
* No graph search or falsifier search for touch configurations.

## 2. Required fixes, by location

* **F1 (§3, V side).** "top ratio … <−1, so U/z>μ" skips a step. Add: if `U−zμ<0`, the inequality gives
  `μ<(U+z)/(K+z)`, which is incompatible with `μ>U/z` because `UK>z²`.
* **F2 (§3, after (6)).** State explicitly that `z>0` follows from `x>0`: for `z<0` the numerator `Ky−z` is positive and the
  denominator negative. The current "z>0" in display (6) reads as an assumption.
* **F3 (§2, end test).** "x>λ except possibly equality at the closed comparison endpoints" is misleading. The partial-run
  comparison is always strict (`a+2−t>a+1≥a−τ` with `t<1`). Equality can occur only in the full-run case. Reword.
* **F4 (§1).** Give the one-line proof of "U,K<p by the strict bound". For example, with `K≤U`,
  `p−U≥U(K−1)−(K−1)²>0`.
* **F5 (§5 example).** Label the scope of "actual … on an actual retiming", "physical" and "minimum through its center":
  * the algebra and the return equations are CERTIFIED by multiplication;
  * physicality and retiming are PROVED rel. the median lemma of THREE §9 and EISEN §10, not replayed;
  * minimality rests on the STATUS §1F `II₁` census.
* **F6 (§6, THREE-residual paragraph).** State which end's L is tested. (10) applies only at the end with negative
  off-diagonal, and the proved `j=1` is the one needed there. As written, the positive-z/negative-z sentence leaves the
  reader to work out that only the negative-z end enters `k=5`. Say "5 | Z at that end", and "5 | u" in the B case.
* **F7 (§0 Result, `01bd0f1de`).** "an independent pair of loans at 261601" should read "a pair of one-sided packets
  ((10) and (12)) at 261601". These are not loans, and the II₁ output there is purely arithmetic. Add that the
  realizability paragraph only shows the packets are not circular, and that the II₁ conclusion does not depend on it.
* **F8 (§5).** "the HALF lane" has no link. Point to the file.
* **F9 (Review line).** Update it with this review: scope §§0–6, coverage as in §1 above.

## 3. Assessment

Theorems M and E are correct as stated, under their exact one-tape touch hypotheses, and are scoped correctly. E is
honestly limited to `r≤7` and half-cost donors. M carries no cost bound, which the proof confirms: only (2), (6) and the end
test are used. The 3361 example is the genuine finding: mixed touch with single-power halves at an `II₁` zero. It shows that
the `r≤7` touch route cannot pay `II₁` in general.

The §6 switch is a correct sufficient test (`k|L ⇒ II₁`). It does not force divisibility, and the note says so. The Gap
paragraph is accurate.
