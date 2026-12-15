# Hostile cross-lab review: `notes/z108/ADD.md` (Opus)

Reviewer: Claude Opus (Anthropic). This is an independent internal hostile review, not a lane. Author lane: z108 ADD.
Round 1 covered commit **f648c888b**, i.e. ADD.md §§0–9, `scripts/z108_add.py` and the Goldbach literature in D/news.
Round 2 (the addendum below) covers **1f643312b**, i.e. the new §10, `scripts/z108_add_round.py`, the new §0 label and the §2 COMPLEX pointer.
No claim of ES or Goldbach, in either direction, is made or implied. No ALERT was needed.

## Verdict summary

| claim | verdict | coverage |
|---|---|---|
| Thm A (§§1–5, weak-base model, both separations, iff-biconditionals, Dickson scheme) | **CORRECT** (ACCEPT, minor precision) | full logical walk-through of the construction; z73 inputs taken as previously Opus-reviewed |
| Thm B(i) (two-prime summands never ES denominators, p≡1 mod 24) | **CORRECT** | proof checked line by line; independent replay |
| Thm B(ii) (marked cofactor, ≪X L^{−6/5+o(1)}) | **PLAUSIBLE; §§6.1–6.2 checked; (6.5) of §6.3 not fully verified** | **additional analytic review recommended** |
| Thm C (Lemma §7 and rational menu bound) | **CORRECT** | full |
| Thm D (ES oracle cannot output a Goldbach pair) | **CORRECT** | full |
| Literature descriptions (Aquila Prop 12 / Thm 16; Zenodo 25208409 Thm 2.1, §14 Lean defs) | **ACCURATE** | D/news/h1859.txt, D/news/zg.txt |
| R2: Thm E upper bound and pointwise √(57/92) gap (§10.1) | **CORRECT** | proof checked; independent brute force |
| R2: Thm E lower bounds (§§10.2–10.3, rel. Dirichlet GRH) | **CORRECT at the level checked** (standard GRH circle-method variance argument; constants not re-derived) | algebra checked; family replayed |

**No MUST fixes.** Two SHOULD items are listed at the end, under "Requested edits".

## Round 1 (f648c888b)

### Theorem A: the model
I checked the following.
* **The iff-biconditionals.** If GB is false in ℕ, a standard counterexample N₀ has only standard candidate summands, and primality of standard elements is absolute, so B+GB is inconsistent. If ES is false in ℕ, the bound x≤3n/4, y≤2nx, z≤nxy holds in any discretely ordered ring; I re-derived it from `4xyz=n(xy+yz+zx)` by cancellation. If the premise is true in ℕ, the (0,∅) model, respectively the (1,full) model, gives the nonimplication.
* **ES at every non-bit-zero infinite prime.** The (★) identity `4uBC−u−B=P` holds with `B=(P+u)/m` and `C=(m+1)/(4u)`. Divisibility by m is a congruence in one ordinary column, so B∈R. Infinite composites have an infinite prime factor, because factorization is external and finite.
* **Goldbach failure exactly on H.** I enumerated every possible pair of positive primes (ordinary or normalized horizontal) summing to a target. The cases are:
  * old + old: excluded by transcendence;
  * involving the mark P itself: e.g. 3P or Q=1 would be needed;
  * a horizontal prime frozen later + anything already frozen: §5 step 3;
  * tuple outputs: these have nonzero Y-slope, and constant sums are screened;
  * future targets: these are transcendental.

  The normalization `Q=f/(cℓ)` with special ℓ≠1/c is exactly what prevents horizontal primes such as `P−2` from being primes of R. This device is sound.
* **Tuple property.** Linear forms with primitive coefficient pairs over the factorial A∞ are prime in A[Y]. A fixed-divisor test is needed only at ordinary ℓ≤k, because residue fields at infinite primes have more than k elements. The shift-u device gives (★) to every tuple output. Choosing u to avoid `b_i a_j=b_j(a_i+u)` is possible because all slopes are nonzero.
* **R is a PID and satisfies IOpen.** Finite valuation support holds because every horizontal prime is eventually frozen. The invariant that a feasible ordinary choice exists at *every* unassigned ℓ is maintained by settling exceptions before each strengthening. At the special ℓ, Chebotarev applies in K(ζ_m), and K∩ℚ(ζ_m)=ℚ because m is unramified in K.
* **ES failure at bit-zero marks.** Every column, including the special ℓ and the m-columns, is a field embedding in which each bit-zero mark is a square unit. A mark born after a column was settled is a free variable there. All steps are line or row steps, so the reordering of `LOGIC_PID_INTERVAL_AUDIT.md` §3 (Opus-reviewed, `REVIEW_PIDEXT_OPUS.md`) applies.
* **The interval step.** Nonzero elements of the old algebra are noninfinitesimal (z73), so lc·b^{j/2} is infinite.

No gap found.

### Theorem B(i)
The ET dictionary I used is `notes/z78/WILD_ES.md` §6: Type I has denominators acd, bcd, pabd and Type II has abd, pacd, pbcd. I re-derived every case:
* x=c gives f|5;
* x=a gives f|p²+4;
* x=d gives f|p+1, with 3|f, or f>p+1 when z=3 or z=3A;
* in Type II, e|x+1, or e|2 when x=d.

Each case contradicts `f,e≡3 mod 4`.

**Independent replay.** `review_add_opus_pairs.py` uses a different criterion for two unit fractions: coprime u,v with uv|N and d|(N/uv)(u+v). It tests **all** prime pairs (x,p+1−x) with x>p/4, not only the first pair. Over 4172 primes p≡1 (24) below 4·10⁵ it found **0 hits among 7,010,666 pairs**. As a control, the same test does find prime denominators x<p that are not summands of such pairs (5 cases for p<3000).

### Theorem B(ii)
Checked:
* the six-way case split (q in a, c or d for Type I; a/b or d for Type II);
* the nonproportionality of the forms q, 4Aq−s, 3Aq−s+1, given s≡3 mod 4;
* (6.1) (Brun pure sieve, truncation, moduli X^{o(1)});
* (6.2): the nine-block, 4-subset concavity step, the inequality `n(n+1)(2n+1)/6≥n^{9/4}`, and the Euler factor 1+8/ℓ giving (log M)^8·L^{1/5}=L^{9/5};
* the linear cases (6.3);
* the f≤X^{.8} part of §6.3, including ρ(f)≤Σχ(j) and the identity `f|4(r−1)²+9c²d`;
* `det H=d`, the trace bound ≪X/c, and the main-term bookkeeping.

**Not verified:** the new anisotropic spectral count (6.5), which modifies z104 §14.1 (that section was previously Opus-reviewed). The modifications are the J-conjugated overlap bound O(1+λ+1/λ), uniformity over cosets and principal level, and the X^{.85} error. The exponent −6/5 is driven by the s-list. Because (6.5) is new and unreviewed, the label of (ii) should carry "analytic review owed for (6.5)". **I recommend that pasky arrange an additional specialist analytic review of §6.3.**

### Theorem C
* **Lemma.** Checked the resultant divisibility, the Lagrange-interpolation root bound `ρ(ℓ^k)≤dℓ^{k−⌈k/d⌉}` (denominator valuation `d(m−1)<k`), and the Rankin sum giving `O(L^{δ/2})`, which is T^{o(1)} for T≥exp(L^δ).
* **Proof.** Checked the Schwartz–Zippel step on dyadic boxes; the minimum side is ≥exp(L^{.1}/2), and δ=.09 is admissible. Also checked the identity case: a positive polynomial triple on ℝ forces constant slots. The evaluation at p=1 has p^k−1 divisible by M.

Correct.

### Theorem D
Checked:
* the case F(0)=0, where p | g(p) because p∤D;
* the fresh root prime ℓ with E(ℓ), using Chebotarev and density-one ES;
* that output pairs are affine;
* that every surviving nonconstant slot can be killed at a nonzero residue, consistently with a primitive progression.

Arbitrary predicates are harmless because all nodes are prepared. Correct.

### Literature and screens
**Aquila 2612.01859v1.** Prop 12 is quoted correctly: Z(N)≥c_θP/L with P≍X^θ/L, an O_A(XL^{−A}) exceptional set, and a power saving under GRH. Thm 16 is Chen-type (an almost-prime).

**Zenodo 25208409.** Thm 2.1 holds for K≥K₀ with 1/10<a₁<…<a_K<1/5 and marked primes not dividing N. The Lean `TheoremDConclusion` is a limit along 2n of repCount, which counts triples; membership is by marked product, and q is not required to be distinct. GRH covers all q including 1, in the open strip. The authors' axiom report is quoted correctly. There is no independent replay, as the note says.

**Screens and replay.** `scripts/z108_add.py` reproduces every printed line, including the marked hit (97, 13, 5, 17, (85, 34, 16490)), in 0.2 s. The interval inequalities for α=.15 and N=98 check out.

## Round 2 addendum (2026-12-15), commit 1f643312b

### §10.1: Thm E upper bound and pointwise gap. CORRECT.
* **x=p.** This would need a divisor of p² that is ≡−p≡2 mod 3, and there is none.
* **Type II.** It is excluded because e=4x−p>x+1.
* **Type I.** I re-derived `x−p=(1−adt)/e` with t=3b−a. The derivation is: ce−4b=a−3b, then `t≡4b`, then `4b²d≡−1 (mod e)`, so e|dt²+4. Also e≡3 (4) and t≠0. Then `x/p=(1+1/(pe))(a+b)/(4b)` and `b=(ce+t)/4`.
* **Count.** There are O(H log²H) triples (c,d,t) and X^{o(1)} values of e, so the count is H X^{o(1)}. This bound does not even need the hard class.
* **The constant √(57/92).** With n=dt², the proper-divisor case gives n/e≥6/7 for n≥3. n=2 is excluded by 8ab=3p+1 when p≡1 (8). In the case e=n+4 with n<19 one has n=d∈{3,7,11,15}, t=±1. I re-derived `4p=3c²de+2cdt−1`.
* **Replay.** `scripts/z108_add_round.py` gives 0 residues mod 3360 for d=3,7,11,15 (both signs) and 96 for d=19. It reproduces the edge triple at 2368801 and the decoder example at 236881.
* **Independent brute force.** `review_add_opus_near.c` uses the coprime-split two-unit-fraction criterion and enumerates **every** x with |x−p|≤√p at all 6628 hard primes p≤3·10⁶. It found **no x=p hit** and 15 hits. The minimum ratio |x−p|/√p is **0.78612**, at p=205081, x=204725, against √(57/92)=0.78712. This p lies on the edge family (d=19, e=23, t=+1, c=25), and the edge family approaches the constant **from below**, since (adt−1)²<(adt)². The −o(1) in the statement is therefore necessary, not cosmetic. See SHOULD-1.

### §10.2: decoder and family. CORRECT.
* **Algebra.** e=3 gives 3c=4b−2 and 4abd=3p+1, so `p+1−s₀=acd` with `s₀=(3p+1)/(6b)+2/3`. The rounding center (3p+1)/(6s₀−4)=b holds exactly.
* **Family.** The conditions b≡71 (210) give (ab,210)=1. 4ab and 840 are compatible mod 4. s₀ is integral because d≡2 (3), which is forced by 3p+1≡1 (3). The rounding is stable when XD/H²=o(1), i.e. γ<2θ−1. GRH counts in a modulus ≍b²≪X^{2−2θ}<X^{1/2}, and repetitions are at most τ(3p+1).
* **Replay.** I replayed 92 primes of the family for b=71 and 281. Each gives an actual triple with x=p+1−s₀, and rounding is correct for s=s₀±1.
* **Scope.** The note says correctly that the prime pair carries **no** arithmetic information beyond s≈s₀: any integer in the window works ("also works for suitable composite summands"). The "decoder" is a pointer to b, not an extraction from primality. The claimed exponent match with the upper bound is honest.

### §10.3: exact single row. CORRECT at the level checked.
This is the standard GRH variance argument for a short-block binary problem.
* **Inputs.** The GRH bound `S−S₀≪√(qXU)X^{o(1)}` comes from the explicit formula: the second-derivative test for |t|≤100U and two integrations by parts beyond, with Σ|Gauss coefficients|/φ(q)≤√φ(q) by Parseval. The block bound is `√(qH)(1+D|β|)`.
* **Arcs.** The arcs are disjoint since 4Q²≤X. Minor arcs follow by Dirichlet approximation with q≤X/Q, giving `‖S−S₀‖∞≪X^{1+o(1)}/√Q` for κ<1/2.
* **L² and exceptional set.** The L² bound is `X²D/Q + XHQ`. Dividing by (D/L²)² gives an exceptional set ≪D X^{−η} exactly when 2−2γ<κ<3γ−1−θ. This range is nonempty iff 5γ>3+θ, and γ>3/4 follows.
* **Main term.** The arc-completion gives the main term D∫v with the singular series. Prime powers cost O(X^{1/2+o(1)}).
* **Union over blocks.** The bad set has size H X^{−η}, which is power-smaller than the family size H X^{−o(1)}. Also (3+θ)/5<2θ−1 ⇔ θ>8/9.

I did not re-derive constants or the explicit-formula truncation details. These are textbook under GRH.

### R2 other amendments
* The new §0 label "including Dirichlet GRH for §10's lower bounds" is accurate. The "unrefereed Lean-check status as in STATUS §1B" phrasing matches the campaign convention (STATUS line 29).
* The §2 COMPLEX pointer is a priority acknowledgement only. I did not review COMPLEX.

## Requested edits (SHOULD; none blocking)
1. **SHOULD-1 (§10.1 precision).** State that the edge family approaches √(57/92) from below, so that no non-asymptotic inequality with that constant holds. Example: p=205081 has a denominator at distance 0.78612√p.
2. **SHOULD-2 (§0 hygiene).**
   * Add Theorem E to the §0 Result line.
   * Mark B(ii) "analytic cross-review owed for (6.5)" until a specialist pass is done.
   * Update `Review:` to point to this file.

Triage BARRIER-SCOPED is appropriate. There is no STATUS delta.

## Reviewer replay files
* `data/z108/xreview/review_add_opus_pairs.py`: Thm B(i), all pairs. Run as `uv run --offline --no-project python -B …pairs.py 400000` (≈70 s).
* `data/z108/xreview/review_add_opus_near.c`: Thm E pointwise. Run as `gcc -O2 -o near …near.c -lm; ./near 3000000 1.0` (≈4.5 min, about 50 MB).
