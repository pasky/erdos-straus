# REVIEW_LAST_OPUSC — hostile cross-lab review of z132 LAST at `dd02ffa60`

Reviewer: Claude Opus (side agent z132-rlastc), independent of the Astra author. Object: `notes/z132/LAST.md` at
`dd02ffa60` (diff `b8edad98c..dd02ffa60` touches only this note: §0 and the new §§5–7; no scripts or data in the lane).
Context read: `notes/z131/UNLOCK.md` §§1–4 at `dd02ffa60`, and the cited definitions in SCARCITY §1, CHARGE §1, SMALL §1, JOIN §1.

**Verdict: ACCEPT-WITH-FIXES (minor; all fixes concern form and scope, not substance).**
**Triage:** METHOD-CX / BARRIER-SCOPED (it strengthens UNLOCK §§2–4). Merge it into UNLOCK's FRONTIER §6 line, since the root
cause is the same. **STATUS delta:** none (I agree). **No CLAIMED proof of ES, and no major flaw.**

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| §5 Theorem, its quantifier order and the reduction of "all `m≡3 mod 4`, all `z≤H`" to (B-prime case) ∪ (`m=q,17q`) | by hand | correct (§2.1 below) |
| §5 Preparation: `D_j`, exact valuations, distinct roots above Y, room at small primes, least nonresidue, `B≡3 mod 8` | by hand, plus a replay of the valuations | correct |
| §5 plant conditions at the primes of n (`16U²≠16,qj,1/(qj)`), the rational-root argument, `n(0)=−1` | by hand, plus a sympy replay of `n(a)` at depths 2–10 | correct |
| §6 main sieve normalization of 𝒱, tail `O(δ^{3/2}𝒱)`, strip deletion `O(θ𝒱)`, the boundary arithmetic | by hand (exponent bookkeeping) | correct at the stated sketch level |
| §6 → (2), (9): the application to every r sharing a prime of B | by hand | correct |
| §7 static face at `r=qj` | by hand | correct |
| §7 direct/inverse faces: one-slot case, two-slot class count, P-sieve progression, uniformity in q | by hand | correct |
| §§2–4 identities used by §6 (the inputs (2) and (9)) | randomized integer replay | all identities hold (§3 below) |
| §3 bounds (5), (7), (8) and the 0.70 threshold; §4's (9) | by hand | correct (one bound is stated weaker than proved; harmless) |

**Not checked:** CHARGE, SMALL, SCARCITY and UNLOCK themselves (taken as given; UNLOCK has two prior Opus reviews). I did not
reprove the analytic inputs: the fundamental lemma in dimension `d≈8.5H`, the semilinear lower coefficient, BV with divisor
weights, or the "lower × upper" combination; I only checked that they are used within their stated regimes. No numerical
instance of the asymptotic regime was examined: it is unreachable, because the onset is astronomical, as in UNLOCK. I did not
check priority or novelty. Nor did I check the F-screens beyond their wording.

## 2. Substance: line by line on §§5–7

### 2.1 The reduction in the Theorem
* `p+16=17qB`. Every prime of B is `1,3 mod 8`, `17≡1`, `q≡3`. So every divisor is `1,3 mod 8`, and (1) holds. ✓
* A divisor `m≡3 mod 4` contains q or a prime of B ≡3 mod 4. The divisors without a prime of B are exactly `q, 17q`. ✓
  `r=mz≡3 mod 4` forces `z≡1 mod 4`. For `m=q`, `j=z`; for `m=17q`, `j=17z≤17H`, `≡1 mod 4`. So 𝒥 covers both. ✓
* **The direct face is not vacuous.** The note does not say this, but it holds: the complement `(p+16)/m` is `≡3 mod 4`, hence
  it is `≥q` or `>X^β`, and so `mz≤H(p+16)/q<p` once `q>2H`. Every `mz` is direct-eligible. `p∤mz` holds trivially (static
  face convention). See fix F5.
* B-prime case: `g=(r,p+16)≥` a prime of B `>X^β>X^θ`. By (2) with `ε=θ`, direct and static fail for any r. For inverse with
  `l=r/g≤X^θ` (in particular `l≤z≤H`), (9) forces `r∈[X^{.5−4θ},X^{.5+4θ}]`, so `g∈[X^{.5−5θ},X^{.5+4θ}]`. Then
  `u=g/(g,17q)∈[X^{.5−5θ}/(17q),X^{.5+4θ}]⊂[X^{.5−6θ},X^{.5+6θ}]` for large X, which was deleted. The boundary has a margin of
  `θ` on each side, so there is no edge case. The exceptional sets of (2) and (9) are `O(X^{1−δ′})`, which is negligible
  against `X/(log X)^d`. ✓
* Exact minimum two: §1's launch gives debt `2/(2,x)=2` (`p≡1 mod 8`, `m≡3 mod 8` ⇒ x odd). Debt one would give a
  direct payment at `r=m` (`z=1`), and that is excluded. ✓

### 2.2 Preparation (§5)
* `D_j=oddpart(j+1)·2^{v₂(3j+1)}`: from `q≡1` at odd primes of M and `p≡1 mod M`, together with `q≡3, p≡1 mod 2^N`, we get
  `p+qj≡1+j` (odd primes) or `1+3j` (2-adic), and `pqj+1≡1+j` or `1+3j`. The same `D_j` works for both forms. `4|D_j` since
  `j≡1 mod 4`. Replayed: `D_1=4, D_5=48, D_9=20, D_17=36, D_21=704`. Also replayed: 200 random `(p,q)` in the prescribed
  classes, `H=3`, all `j∈𝒥`. In every case `D_j` divides both forms exactly, and the cofactor is free of all primes
  `<1000(H+1)`. ✓
* Distinct roots `0,−16,−qj,−1/(qj)` above Y: every pairwise difference is a nonzero integer of absolute value
  `<(17Hq+16)²<Y` after clearing denominators (`qj−16`, `16qj−1`, `q(j−j′)`, `q²jj′−1`). ✓
* Room: at a prime `ℓ∈(1000(H+1),q)`, the nonzero squares number `(ℓ−1)/2≥500(H+1)>d`. ✓ The primes of n exceed
  `1000q(H+1)>q`, so no square condition clashes with the n-digits. ✓
* Least nonresidue: `(q/p)=(p/q)=(−16/q)=−1`. For `ℓ<q`, `p` is a square (`p≡1` at primes of M and at 8, prescribed
  elsewhere). ✓
* `B≡3 mod 8`: `B≡17·(17·3)^{-1}≡3 mod 8`. The Jacobi symbol `(−2/B)=+1`, so an even number of inert primes. ✓
* Plant at the primes of n: `4U²≡aL²` and `4UL≡1` give `a≡(16U²)²/4`. This is correct. `n(a)` is an integer polynomial with
  `n(0)=−1` and nonnegative non-constant coefficients. Its leading coefficient is a power of two, by induction since leading
  terms never cancel. Replay (sympy, depths 2,4,6,8,10): leading coefficients `2^10, 2^18, 2^26, 2^34, 2^42`, `n(0)=−1`, and
  all non-constant coefficients `≥0`. Also `n(1/(4q²j²))≠0` for sample `q∈{11,19,43}, j∈{1,5,17}`. So the rational root
  theorem argument and the positivity for `w≥16` hold. If an odd `ℓ|n` divides `numer(n(w²/4))`, then `ℓ|a` forces
  `n≡−1 mod ℓ`, a contradiction. ✓
* Consistency check, not stated in the note: the planted direct label `K−4a=(p+4aL²)/n` is also coprime to `p+16`. A common
  prime would divide `4aL²−16`, which is fixed. That excludes primes of B for large X, and `17q|a` excludes 17 and q. So bullet
  4 does not collide with bullet 2. ✓ (fix F6, optional)

### 2.3 Sieve (§6)
* 𝒱: `X/(φ(W)L₀)≍(X/W)(log Y/L₀)`. The product of `d−1` classes over `(Y,X^β]` gives `(log Y/(βL₀))^{d−1}`. The inert stage
  `(X^β,X^{.5−δ}]` gives `√β`. Together these give `(X/W)(log Y/L₀)^dβ^{−(d−1)+1/2}`. ✓
* Tail: the count is `≪(X/(Wmr₁))(log Y/L₀)^dη^{−2}β^{−(d−2)}`. `Σ1/r₁=O(δ)` and `Σ_m 1/m≍(2δ/β)^{1/2}` (split, `X^β`-rough).
  Against 𝒱 this gives a ratio of `η^{−2}δ^{3/2}`. **This needs η=η(H) fixed before δ.** The text says "depending only on H,
  above β", which is right but phrased confusingly (fix F7). ✓
* Strip: for each `X^β`-rough u, the upper bound is `(X/(Wu))(log Y/L₀)^d·O_{H,β}(1)`. Sieving the form B at `ℓ∤u` remains
  legitimate. The progression has length `≥X^{.5−6θ}/W` against level `X^{.2}`. `Σ_u1/u≪_β(#dyads)/log X=O_β(θ)`. The cost
  `O_{H,β}(θ𝒱)` is against a main term `≫_H√δ𝒱`, which is fine since θ is chosen after β and independently of q. ✓
* Constant order, as reconstructed: `H→η→δ→β=δ²→θ→q→a,n→Y,W→X`. Every implied constant in §§6–7 is uniform in `q,a,n,Y,W`:
  Euler products are normalized by `(log Y/L₀)^d`, and the fundamental lemma depends only on dimension and s. ✓

### 2.4 Small markers (§7)
* Static, `r=qj`: `q|g|a−16c`. `a=16c` makes `r=64Gc²−1≡7 mod 8` divide `p+16` (`(r,c)=1`), so it is excluded. Otherwise
  `max(a,c)≥q/16`, `G·min(a,c)≤4j+1≤68H+1`, and q divides `Ga²−4` (nonzero: `Ga²=4` gives `rk=p+16` with `r≡7 mod 8`) or
  `64Gc²−1`. Both are bounded by `O(H²)`, which is impossible for `q≫H²`. ✓
* Direct/inverse, one-slot case: the six bounded dividends (`a+b`, `b−16a≠0`, `Ga²−4≠0`, `Gb²−4≠0`, `4Ga²+1`, `Gb²+64`;
  inverse `a+b`, `4Ga²+1`, `4Gb²+1`) are all nonzero and `O(H^6)`. Each degenerate case (`b=16a`, `Ga²=4`, `Gb²=4`) yields a
  `7 mod 8` divisor of `p+16`, re-derived by hand and replayed. ✓
* Two-slot case: P mod q is determined by J (via `p≡−16 mod q`). The ratio condition then reads
  `P′^{e′−e}≡const(O) mod q` with `e′−e∈{±1,±2}`. That gives at most 2 classes per target and at most 4 in total. Primes
  outside these classes admit **no** p, so restricting `Σ_J1/J` is legitimate. `Σ_{P′∈classes}1/P′=O_β(1/q)` (fixed-AP PNT,
  X large given q). The other `≤2/β` primes cost `O_β(1)` each. ✓
* P-sieve: `Cp+E=D_jJP`. Both cases (`C=1` and `C=qj`) give a single class mod `CW/D_j`, because `(J,qjW)=1`, and the length
  is `≍X/(WJ)`, checked directly. The affine change `p↦P` has unit slope at sieve primes `ℓ∤J`. ✓

## 3. Replay of the §§2–4 inputs (randomized, exact integers)

Scratch `mktemp -d` → `/tmp/lastrev.GWaK0A`; `uv run --offline --no-project --with sympy`, `ulimit -v 4000000`, one process,
each script <60 s.
* **Inverse (§3, §4):** 9,101 tuples built with `r|4Ga²+1`, `p=4Gat−k`, `b=tr−a≥a`. In 3,877 of them t was forced so that
  `g>16`. All hold: `4Gab=pr+1`; `k≡3 mod 4`; (3) `e=((k−16)a+t)/g=klt−sa`; `e=0 ⇒ (16−k)k≡7 mod 8` divides `p+16` (53
  cases); (6) `G(a−b)²=Jlg²+16lg−1`; the Pell identity `[l(Jg+8)]²−lGJ(a−b)²=l(64l+J)`; `J≥0` when `g>16`; `a|e²−16lte+slt²`;
  the closed form for f; `e|f²−16sltf+s³lt²`; nonvanishing of f, of the e-dividend and of §4's `b`-dividend whenever `p+16`
  has no `7 mod 8` divisor; §4's `b|sa²−16lta+lt²`.
* **Static (§2):** 39,777 tuples (5,966 with `g>1`). All hold: `rb=pc+a`; `g` divides `a−16c`, `Ga²−4`, `64Gc²−1`,
  `(k−16)c−b`, `(k−16)²−64Gb²`; and `Ga²=4 ⇒ rk=p+16`.
* **Direct (§2):** 36,531 tuples (5,101 with `g>1`). All §2 divisibilities hold. The 64 degenerate cases (`Ga²=4`, `Gb²=4`,
  `b=16a`) all have a `7 mod 8` divisor of `p+16`.
* §3 bounds by hand:
  * (5) is correct. The second bound actually gives `X/D+X²/(RT)`, which is stronger than the stated `X²/R`; harmless.
  * (7), (8): the exponent bookkeeping is reproduced, including the `2uv≤u²+v²` step.
  * Conclusion: the first term `X^{8+11η}/D^{10}` sets the `.70` threshold. The second term is `≤X^{.70+9η−4ε}` after the
    extra `A≥√R X^{−η}` bound.
  * (9): below the strip, `R²T²≤X^{1−6θ}`. Above it, `(X/D)√R≤X^{.75−θ}` and `X^{2+6θ}/R²≤X^{1−2θ}`.

## 4. Required fixes (by location)

* **F1 (§0 Scope).** The Scope line is still the §§1–4 text. Add a scope for §§5–7:
  * it is an existence result with prescriptions: for each **fixed** `(M,H)`, `≫X/(log X)^d` primes per dyad;
  * the family, q, β and θ depend on H, so there is no single family for all H;
  * the onset is ineffective and astronomical (as in UNLOCK: `Y>n≥4a`, with a divisible by all odd primes through
    `1000q(H+1)`);
  * it is not a density or typicality statement;
  * it is not an obstruction to ES at these primes, since a payment is planted.
* **F2 (§0 Result §§5–7).** "through any fixed multiplier allowance" should read "for each fixed H (the family depends on
  H)". "Multiplier" means `r/(r,p+16)`; say so where "the multiplier allowance is a power" (that is the inverse face only;
  direct and static are unrestricted).
* **F3 (§0 Label).** Make the split explicit:
  * §§1–4: PROVED rel. the divisor bound and quadratic-order norm counts;
  * §§5–7: PROVED at the **sketch level** for the §6 tail, the strip deletion and the §7 deletion. These rel. UNLOCK §§1–4
    and the listed analytic inputs, and also rel. (2) and (9) of this note.

  The present sentence says this, but it is easy to misread as a fully proved §§5–7.
* **F4 (§0 Triage, Review).** Triage: METHOD-CX / BARRIER-SCOPED, merged with UNLOCK's FRONTIER §6 line (same root cause).
  Review: record this review and its scope.
* **F5 (§5 Theorem, bullet 2).** Add one sentence: every `mz` (`z≤H`) is `<p`, because the complementary divisor is `≥q>2H`.
  So the direct face is genuinely tested, not vacuous.
* **F6 (§5 bullet 4, optional).** Note that the planted direct label `K−4a` is coprime to `p+16` (`n(K−4a)=p+4aL²`,
  `17q|a`, primes of B large). The planted exit then visibly does not contradict bullet 2.
* **F7 (§6).** State the order of constants (`H→η→δ→β=δ²→θ→q→plant→Y,W→X`). Replace "depending only on H, above β" with
  "a fixed `η=η(H)`, then `δ` with `δ²<η`". The tail bound `O_H(δ^{3/2}𝒱)` depends on η being independent of δ.
* **F8 (notation, §§5–7).** Several symbols are reused:
  * `m` is both the launch divisor (§5) and the tail cofactor (§6);
  * `δ` is both the exceptional-set exponent (§§1–4) and the §6 sieve parameter;
  * `a` is both the plant parameter (§5) and the §§2–3 variable;
  * `D` is both the dyadic g-scale and `D_j`;
  * `J` is used in both §3 (6) and §7;
  * H is the multiplier bound here, but UNLOCK's `H=log T`.

  Rename the §6 ones at least (for example `m₀`, `δ₀`).

## 5. Debate and challenge: where the argument could have failed, and why it did not

* *Could the strip deletion eat the whole main term?* No. It costs `O_{H,β}(θ)` relative to 𝒱, against `√δ`, with θ chosen
  last among the H-constants. A prime B (no divisor near `X^{1/2}`) shows the surviving set is not structurally empty. ✓
* *Does the q-dependence leak into the constants?* §7's `O_{H,β}(𝒱/q)` needs the main constant `c_H√δ` and the deletion
  constants to be q-free. They are, because the Euler products are normalized by `(log Y/L₀)^d` and Y is chosen after q. ✓
* *Are the inverse-face multiples with `l>X^θ` at a prime of B excluded?* No, and the note does not claim it (bullet 3 states
  `r/g≤X^θ`). Unrestricted multiples of q are explicitly left open (Limitation). ✓
* *Significance.* This is a scoped method counterexample. It shows that bounded reuse of any `3 mod 4` divisor of `p+16`, on
  any of the three faces, cannot be a universal strategy, even with power-size reuse at large factors on the first two faces.
  It says nothing about ES at these primes, which are paid by construction. The §0 wording ("A different payment is
  separately planted") is honest. With F1–F3, no reader would be misled.

## Appendix: replay scripts (verbatim core, in `/tmp/lastrev.GWaK0A`, not committed)
`ids.py` (inverse and static identities), `direct.py` (direct face), `npoly.py` (n(a) leading coefficient and `D_j`
valuations). Each builds random tuples satisfying the defining equations and `assert`s every identity or divisibility quoted
in §§2–4 and §5, as listed in §3 above.
