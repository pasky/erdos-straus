# Hostile cross-lab review: z132 TAIL §7 (commit `a45b7ba70`)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show a45b7ba70:notes/z132/TAIL.md`, delta
`65863a2cc..a45b7ba70` (the only change is to the note: the new §0 "Result (§7)" paragraph and §7, §§7.1–7.3; there are no new scripts or data).

**Verdict: ACCEPT-WITH-FIXES** (the fixes are minor and do not touch the mathematics). **Triage:** NULL for STATUS, as the note proposes. At most a
FRONTIER §6 tool line ("low-height affine parent collisions are removable at a power-saving cost; generic pairs are not"). STATUS delta: none.
No CLAIMED proof. No major flaw.

## 1. Coverage

Hand-checked line by line:
* the application identity;
* the per-parent reduction (`a₀=b₀=1, h₀=0`);
* the §7.1 `h=0` resultant and its degenerate case;
* the elimination (13) and the discriminant identity (14);
* the size bound on u;
* root counting mod n;
* the §7.2 derivative magnitudes (both cases), the differencing exponents, the second-derivative test, Erdős–Turán and the
  floor-residue TV step;
* the §7.3 square-sieve variance and the final exponent budget;
* the numerics `D₁(.25)`, `D₁(.18)` and `L^.173`.

Not checked: §§1–6 (unchanged since `65863a2cc`); the conditional inputs (THREE, SIDESTEP, MESH, COVER and the others) behind
§3's pair count, which §7 consumes as given; and the constants in the classical vdC and ET inequalities. I took these as standard.

Replays (in a `mktemp -d` scratch directory, `ulimit -v 2e6`, under 90 s each, with uv):
* **Exact Fraction check of (13), of `DW=4p(aB²en′−bA²fn)` and of (14):** 2000 random coefficient tuples with `h≠0`. All OK.
* **The `h=0` resultant `n | K²+16peB²c₀²`:** checked on 415,308 genuine toy pairs (`p=10007`, `e,f<40` squarefree,
  `n∈[50,400)`). `R=0` occurred only when `e=f, A=B, z=z′`.
* **Numerics:**
  * `D₁(.25)=.40343>.3904` and `D₁(.18)=.51134>.51`;
  * `.25ℓ−10⁻⁴=.17319>.173`;
  * `10κ<β/2`;
  * `.02/2¹⁸=7.6·10⁻⁸>10⁻⁸`;
  * `d·disc=X^{−8·10⁻⁹}≪X^{−β}`;
  * second-derivative range `[X^{−1.01},X^{−.63}]`, which gives `Mλ^{1/2}≤MX^{−.315}` and `λ^{−1/2}≤MX^{−.485}`.
* **Toy falsifier** (`X=3000`, `p` = next prime after `X²⁰`, 40 random coefficient sets with `h≠0`, `n∈[X,2X)`, `|u|≤60`):
  * `Δ_u(n)` was a perfect square 280 times in 14.5M tests. That is the order expected for random integers of size
    `~10⁹`, with no visible structure.
  * `⌊W(n)⌋ mod 7` was flat (397–452 per class). This is a sanity check only, not asymptotic evidence.

## 2. Substance: main deductions

1. **Application identity.** `a₀ j n′ − b₀ j′ n = 4jj′h₀ − a₀j + b₀j′` is correct. The heights are `≤X^{κ/10}L ≤ H`
   and `|h|≤4L²X^{κ/10}+2LX^{κ/10}≤H`, as claimed. The label range `X/L ≤ n ≤ 2XL` sits inside (11).
   * E_*: `exp(wL/exp(w^.98))=X^{o(1)}` covers `t<1` (where `e≤exp(.9wL^t)`) and `t=1` with the §1 replacement. Note that the plain
     `exp(wL)` bound at `t=1` would **not** be `X^{o(1)}`, so the replacement is essential. It is stated correctly.
   * Costs: removed c number at most `2L·X^{1−β/2}`, and removed b at most `L^{3+o(1)}` times that, by (4) with `I≤3`. Both are
     `O(X^{1−β/3})`. Correct.
2. **Per-parent reduction.** For `j≠j′` the relation is `h=j′−j≠0`. For `j=j′` we have `n=n′` and the exclusion is exactly
   the identical triple. Distinct `(j,e)` pairs from §3 therefore give distinct triples and, after removal, distinct z, none
   of them mutually related at height H. Correct.
3. **The `h=0` case.** This is my own hand derivation. Squaring `A z′=Bz+c₀` modulo `d=(n,n′)` gives the linear congruence, and squaring
   again gives `d | K²+16peB²c₀²`.
   * The two terms are nonnegative, so the expression vanishes only when `c₀=0` and `A²f=B²e`. That gives `e=f` and `A=B` by
     squarefreeness, hence `z=z′`.
   * Counting: `X^{o(1)}` choices of d by the divisor bound, `≤H²` label pairs per d (in fact ≤H, since n determines
     n′), and `X^{o(1)}` roots per n. On roots: there are ≤2 per odd prime power off pe. At `q|e` there is one root, because
     `v_q(4pe)=1`. `p∤n` since `n<p`. At 2 the number is bounded. This gives `X^{7κ+o(1)} ≤ X^{8κ}`. Correct.
4. **(13)/(14).** Verified exactly, both by hand and by machine.
   * `|u| ≪ H³L³ ≤ X^{4κ}`.
   * Given `(n,u)` there are ≤2 values of z, since `hB≠0`.
   * The left side of (14) is an integer when n′ is.

   The key idea is sound: elimination reduces the problem to whether one integer of the form
   `D·(abc₀²+hu−h{W(n)})` is a square, with z dropped. That integer is tested at many small primes.
5. **§7.2.**
   * In the unequal case, `|B²e−A²f|≥1` dominates the shift error `A²f·O(H/N)`. In the equal case, the 19th derivative of
     `1/x−1/(x+h/b)` gives `20!·|h|/(b x²¹)`. In both cases the sign is fixed and the ratio over a dyad is bounded.
   * With `p=X²⁰` and `N=X^{1+o(1)}`, the progression phase has kth derivative `X^{−1±O(5·10⁻⁸)}`.
   * The 18 (or 17) vdC A-steps with `J=X^{.02}`, followed by the second-derivative test, give
     `|S/M| ≪ X^{−.02/2¹⁸}`.
   * ET at `K=X^{10⁻⁸}` then gives discrepancy `X^{−10⁻⁸}` up to logs, and the TV bound for `⌊W⌋ mod d` follows by
     arcs of length 1/d. Correct.
6. **§7.3.**
   * Off `rs | n(bn+h)`, the coefficient hD is a unit mod r and mod s, because `r,s > X^β > H ≥ |h|, a, b`. A uniform
     floor residue then makes `Δ_u` uniform mod r. The square-including-zero test thus has exact mean `(r+1)/(2r)`, and
     the two tests are CRT-independent.
   * The variance of the band average is `≪ 1/π(band) + X^{−β}`. Successes have `U_r=(r−1)/(2r)≥1/3`.
   * Total: `X^{1−β+10κ+o(1)} = O(X^{1−β/2})`. Correct.

   This is Heath-Brown's square sieve in variance form, with the floor function as the randomising variable. Citing it
   would be good form.

**Label.** PROVED, unconditional (no GRH, no Hughes), relative to classical analytic tools. This is accurate. Add "Hensel/root
counting (elementary)" to the list for completeness. The application inherits THREE's conditionality, as stated.

## 3. Substance: critique and scope

* **Modest value.** Pairs `(c,c′)∈V²` with an affine relation of height `≤X^{κ/10}` number `X^{1+O(κ)}`, out of `X²`. The
  heuristic contribution of such pairs to (10) is therefore already negligible.
  * What §7 buys is the exclusion of *conspiratorial* concentration of collisions on structured parent pairs, plus distinct
    z per parent.
  * It changes none of the §1 counts, the bound (3), the `θ+B<.5` threshold or the status of (10). The closing paragraph says
    this honestly ("thin part … not generic pairs"; Dirichlet gives only `|h|≲XL/T`).
  * §0 should say just as plainly that §7 does not change the §1/§6 numbers. Fix F3 below.
* **Lemma strength.** At height H the lemma's bound is `X^{1−β/2}`. The heuristic count is `X^{O(κ)+o(1)}`. The lemma is very
  weak but sufficient here. The exponents (`β=10⁻⁹`) leave no room to extend it to polynomial-height relations; that would
  need `T≈X^{1−o(1)}`. This is worth recording as the scope boundary.
* **Distinct z per c.** This is a genuine upgrade of §3's "pairs" to "distinct z". It is per-parent only: across parents, the
  repeats of z are still governed by §§4–5 and (10).
* **Nothing over-claimed.** The scope and triage lines are consistent. The fourth move remains conditional on (10).

## 4. Required fixes (by location)

* **F1 (§7.2, "coefficient factors … between `H^−1` and `O(H³E_*)`").** In the equal case the factor is
  `a B²e|h|/b ≤ H⁴E_*`, so `H³` should be `H⁴`. The error is harmless, since `H=X^{10⁻¹¹}`.
* **F2 (§0 Review line).** Replace "none" with a pointer to this review, once the other-lab requirement is met.
* **F3 (§0 Result (§7)).** Say that "collisions" means a common z with `e≠f`. Add one clause: "does not change the §1 counts, (3), or
  the §6 threshold; (10) stays open."
* **Optional:**
  * label list: add elementary root counting;
  * §7.3: cite Heath-Brown's square sieve;
  * §7.1: "≤H² pairs" could read "≤H".
