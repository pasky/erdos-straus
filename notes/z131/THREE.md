# THREE — assembly of the proposed third strict transfer

## §0

Result: At each sufficiently large hard prime, three successive strict whole-debt decreases through four selected unrestricted minima follow from INTERSECT (1), (9), SIDESTEP (4) and the input stack below. In contrast [WIDE](WIDE.md) §§10–12 allows two rebounds after one decrease.

Label: CONDITIONAL on the analytic and arithmetic inputs below, in particular [INTERSECT](INTERSECT.md) (1) and (9), [SIDESTEP](SIDESTEP.md) (4), Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed) and the internals of Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) as adapted in the notes. There are proposed proofs of these estimates, not invocations of a stated theorem at these parameters. No formal check of the adaptations.

Scope: Minimize over both types, all lifts and all credits separately at each chosen level. At each arrow the displayed minimizer has credit a multiple of the preceding minimum debt (multipliers 1, s, j); not asserted for every minimizer. No decrease of the minimum over levels, cumulative credit, compactness or iteration from an arbitrary state. No payment at debt one or ES conclusion. Numerically vacuous (even MANY's spacing budget needs `w>exp(600)`); no effective onset.

Review: Internal cross-lab Opus ACCEPT-WITH-FIXES at `4691c6d4f`: [A](../../data/z131/xreview/REVIEW_THREE_OPUS.md) `afb756ff6` (first two moves, deletion costs, scope), [B](../../data/z131/xreview/REVIEW_THREE_OPUSB.md) `c9a847657` (third-step analytic interfaces, lengths and laws), [C](../../data/z131/xreview/REVIEW_THREE_OPUSC.md) `1d74bcf99` (entire conditional composition, changes in WIDE). None re-proved the three determinant estimates. They reported no mismatch, requested explicit dependencies, margins, parity warning and the distinction between the two correction families. The absence of upstream reviews/links reported at that pin is historical; see §2 for integrated versions and each note's §0 for separate reviews at the indicated earlier pins. No external review or claim of priority.

Triage: NULL for STATUS (conditional pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|At odd squares no split prime of class 3 mod 4 at launch, and neither negative product bit. SIDESTEP (SM), formerly (H), cannot extend to odd unit squares with its unsigned supply; (4)'s twisted prime estimate needs a nonprincipal character. (9) alone does not distinguish squares.|
|F2 numerator eight|4 is a square; `4bs−1` gives product parity for all divisors of bs. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p used in twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, no restricted prediction at 409,2521,3361.|

The input prime stays fixed, also near squares. The large counts are of unpaid minima: no inference at a last tied divisor. This is a dependency and scope check for [REACH](REACH.md) (4), not a second proof of its component estimates.

## 1. Target and common parameters

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `w=log L`, `X=p^.05`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, use positive integers `G|x, u`, with `k|T+4Gu²` for `T=1` or p, `d′=(u,x/G)`, credit `Gd′` and debt `u/d′`.

**Conditional conclusion.** There are four Type II (`T=p`) lifts with (exhibited credit, minimum debt)

    (1,H) → (H,b) → (bs,c) → (cj,z),
    H>4b,    X<b<2X,    X/4<c<X/2,    X L^−.005<z<2X L^−.005.

Here `1≤s≤2^{w−d/3}`, `L^.68/2<j≤L^.68`, with bank size d below. One gets at least `X L^−.391` distinct b and `X L^−1.80` distinct c, not a product count. Even the final minimum is `p^(.05+o(1))`.

Use the growing partition in REACH §1: `η=w^−.02`, `⌈w^.1⌉` blocks, lower prime cutoff `L^(10⁹)`, upper `exp(L/exp(w^.98))`. Omit the `K=⌈w^.3⌉` bands with first log-scale `exp(w^.7)` and successive ratio 16, and also the divisors of `1+64p g s²`, `s≤L`, when testing the polynomial `c²+4pg` (take g=1 at launch). For a single fixed g this last deletion costs `o(1)` reciprocal mass. The choices are fixed before each test. Take `d=⌊.002 w/log w⌋`, D the product of d primes from `(w²,2w²]` by PNT, so `D=L^(.004+o(1))`.

## 2. Interfaces

Use the indicated provisions and their §0 inputs. The six sibling notes were on separate branches without review lines at initial assembly (recover an earlier text with `git show PIN:notes/z131/NAME.md`). In the bullets below the pins identify the texts read by the synthesis reviewers. For the deductions use the following versions:

* MESH §§1–5 `03718f530`, MANY §§1–6 `a39a06ba3`, REACH §§1–3 `e19625138` (the addition at `8db1013c0` to `454061169` was §4 only). In particular MANY now fixes the small-prime cutoff exponent at 1/50. For REACH (5) use also [COSINE](COSINE.md) §4 (7) `590036b7c` and [COUNT](COUNT.md) §2 `1aff9c7d1` for the low-count tail. COVER §§1–2 `34d59edc1` and CHARGE §3 in `a0563abc2` give the last spacing and locks.
* INTERSECT §§1–10 `1b266c1ea` and SIDESTEP §§1–3,5–7 `9ee3ff8e8`; the former includes the §6 corollary at `22980de09` and the latter renames its own (H) as (SM). The four star-lemma audits in INTERSECT §0 address the estimate (FR) left open in the separate SIDESTEP audits. SIDESTEP C and E reviewed the unmasked (4) and its use, not (9). Use all their underlying hypotheses; in particular this assembly does not treat the combined adaptation of Hughes as an established external result. For SIDESTEP use [REGISTER](REGISTER.md) §2 `01dc06d31` (arbitrary band product weight, formerly `bb6b9af85`), [SIEVE](SIEVE.md) §2.1 `ba2361845`, [CORREL](CORREL.md) §§2–3,6 `5b03c1cca` and WIDE §§2,7 `eab23f878`. INTERSECT `92b2e8b0c` repaired §3's exceptional classes at `23d29bcd8` without changing (1); use only the corrected argument. WIDE's revisions since `643c46606` and `a772426e7` include §2.3's width `O(T/(|ν|Y))`, harmless for `1≤|ν|≤L`; §2.1's additional dirty terms are negligible since `K log(J+1)∼w^1.1≫log U` and `log f=exp(w^.7)` dominates every fixed power of w. These changes concern the unmasked input; (9) uses the raw operator only.

**Assembly.**

* **First two moves.** [MESH](MESH.md) `dd56f954c`, with `B=D, b≡0 mod D, g₀=1`, supplies the incoming weight and its deletion rule. [MANY](MANY.md) `889501821` §2 (H) is [INTERSECT](INTERSECT.md) `22980de09` (1): the extra polynomial tests in the rational argument mark at most three classes avoiding 0 and the negative shift at each retained prime, and the large-prime twists and `4suB` are in range. The letter u here indexes the second multiplier, not the lift root. MANY §§1–6 then give REACH (A), with at least `2^{2d/3−o(d)}` successful s before selecting a tuple. In particular `n=4bs−1 | c²+4pg` for some `g|D`. The same D works throughout; no uniformity across a bank chosen retrospectively is needed.
* **Final sign test.** Use the **Single** convention of [SIDESTEP](SIDESTEP.md) `c8f7eced4` with the upper-subinterval requirement, not the alternative with an extra anchor. Its (FR) follows from INTERSECT §§6–10 (9) by the corollary there. Both copies share the list W of hits at the negative shift. Drawing ordinary lists independently instead of conditionally off W changes the product law by at most `O(∑_{r≥L^(10⁹)} r^−2)`, absorbed by the absolute raw estimate. Only m, m′, the two band products and these lists enter the centered multiplier; W is only the shared residue record. Take `𝓛=M_g` with the deletions of §1. On the other label the exponent-one, no-other-small-primes and band-free tests on `h′/s` and its giant-cofactor weight sit in γ, removed by Cauchy. The estimate (9) must hold uniformly in the shift, marks, mask, β and band dyad for this summation. SIDESTEP's d counts the selected primes of c, not those of D; its R counts subsets, not the trace order of INTERSECT. The two rough β choices and short m-range are exactly those in SIDESTEP §5. Its unmasked estimate (4) and Jensen give the remaining mean, and §7 gives its (SM), distinct from MANY's (H). This is a parity-sensitive prime-pair correlation with a varying short factor. Our argument uses substantially more than an unsigned sieve and GRH character estimates.
* **Transfer back to c.** SIDESTEP §§1–3 now give [REACH](REACH.md) `8db1013c0` (B) for the growing partition at each `g|D`: the saving beyond `I` is at least `.5−(log 2−.68)−.07+o(1)>.405` (for the capped column count use `.9 log 2>.5`). The additive `O(X L^−7)` is harmless at `I≤1.80`. The resulting complementary label has at least `⌊.995w⌋` medium primes occurring to exponent one, with a squarefree correction dividing c. Only the required giant cofactor is prime by the Single test.
* **No independent selection assumption.** Apply REACH §§2–3: choose one incoming tuple per b. Retention is per (c,g) with the same g as the chosen tuple. Summing its inverse estimate (5) over the `2^d=L^{o(1)}` divisors `g|D` loses at most `O(X L^−.399)` tuples. Subtract this **after** MESH (4), not as an unweighted input deletion. The cost exponent for available b is `2 log 2−1+.004+o(1)=.390294…+o(1)`, below `.399` and the high-I tail exponent `.40`. At `I≤1.80` multiplicity costs at most `1.40+o(1)` more in the exponent, giving `1.790294…+o(1)<1.80`. The (B) saving above is `.416852…>.405`. The final compatible label and [COVER](COVER.md) §§1–2 at `.995 log 2>.686` yield the z interval. REACH (4) and the [CHARGE](../z129/CHARGE.md) §3 locks give the stated assertion. ∎

The last step uses a correction made out of the **actual** factors of c, not the fixed divisors of D. There is no comparable control here on the multiplicity at z, let alone a stopping rule at one.
