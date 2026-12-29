# REVIEW_HINGE_OPUSC — hostile cross-lab review of z132 HINGE at `4a3e5c3b1`

Reviewer: Claude Opus (cross-lab, independent of the other HINGE reviews; I did not read them). Object: `notes/z132/HINGE.md` at
`4a3e5c3b1` (the only file in `aaa59e166..4a3e5c3b1`), with EIGHTH §5 at `aaa59e166` and ISLAND (1) as dependencies.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (WAVES line only) is agreed. No claimed proof of ES, no major flaw, no service issue.

## 1. Hand checks, line by line

* **(1), (2), retention data.** Rederived: `4/p−1/x−1/(pC)=Y/(pGvh)` from `kh=v+dY`. `x′=(Cp+R′)/n=Ck′−R′`, and the
  third denominator `pC²k′/R′−pC` is integral when `R′|C²`. Correct. Minor point: since `x′=(p+k′)/4` and `p≡1 mod 4`, the
  condition `k′≡3 mod 4` holds automatically and is redundant.
* **(3).** `4hR′=d(Y−4hGN)+N` rederived from `nk′=p+4R′`, `p=4Gdv−(v+dY)/h`. Correct. The rows are correct: `N=0` gives
  `R′=dY/(4h)`, and `N>0` with a zero d-coefficient forces `h|Y`, so `h=1` by `(y,h)=1`.
* **§1 sparsity.** For `y>P^{1/6}`, `R′|(dY+N)²` holds because `dY+N≡4hGNd` mod R′ and `R′|C²`. G then follows from (3),
  and p from (1). The count `∑_{hv≤Z} hv·P^{5/6+o(1)}` is correct. For `y≤P^{1/6}`, positivity gives `G<(Y+N)/(4hN)≪Y+1`,
  and `R′|h²G²N²` follows from `R′|h²G²d²(Y−4hGN)²`. Both error terms, `P^{5/6+o(1)}Z²` and `P^{1/2+o(1)}Z²`, lie inside
  EIGHTH (9). Correct **relative to EIGHTH §5**, which supplies `N≥0` off its exceptions.
* **§2 lock.** I checked every step: `pY≡−4Gv²`, `k≥dY≥d>p/(4Gv)`, `x/k≤Gv/Y`. In the I-equality case, `v²|V` gives `v|d`
  and then `v|p`. The size bounds `4p^.48`, `64p^.60` and the dividends `O(p^.84)<p^.88/4` all hold. In the final step, `Y|Gz²`
  with G squarefree gives `y|z`. Correct. A slack: in I the large-V case could use `x/k≤Gv/Y`, but the weaker bound
  suffices. "Sufficiently large" means roughly `p>2^{200}`, since it needs `p^.04>256`.
* **§3 algebra.** `p=4ytm−v`, `(y,v)=1`, `k=v+4ty²<p`, `k≡k′≡3 mod 4`. The old third denominator `pv/y` is nonintegral.
  The Type II lift at `x′=ytm` has `a=y`, `z=1`, `V=m`, `c=4`, and (5) is exact. `R′=ty²=dY/4` is the equality row.
  Correct.
* **§3 supply.** I checked the equivalence (4)⇔(7) and that `t≥1` is automatic. Same-m exclusivity holds. Conditional
  independence across m holds by CRT. Using BV with moduli `16y` distinct gives an absolute error `o(1)` in S, uniformly in
  p, and the main term is `log(4/3)∑1/φ(16y)≍log P`. Each test is one reduced class mod `4ym`, and each pair is one class mod
  `≤4P^.088` or is incompatible. The `τ^4` multiplicity, the Cauchy–Schwarz/BV bound with `∑τ^8/q≪(log P)^{256}`, and
  Chebyshev giving `O(P/(log P)²)` are all correct. This is a standard second-moment argument. I found no gap.
* **§4.** I verified `4x−p=k`, `k′=(p+4G)/(4Gd−1)`, `N=4G`, `Y=4GN`, `R′=G`, the payment, and the Dirichlet compatibility
  (`gcd=4`, `v≡3 mod 4`). §2 applies with G prime, and `y=4G` even is allowed. Correct.

## 2. Replay (sympy, one process, under 2 GB, scratch `mktemp -d`)

* §3: 434 small prime instances (`y∈{3,…,21}`, `m<200`, `t<60`). All of them satisfy (5), the identities and `0<k<p`, and
  every retained-pC solution found by full enumeration of `R′|C²` is in the equality row. Brute-force minimal debt over all
  lifts at k: 123 of these small instances fail the lock. They are all far below the explicit thresholds the §2 proof needs,
  so this is expected and not a counterexample.
* Above the explicit §2 threshold `K0=max(…)≈64Y²G⁴v⁶` I ran 56 prime instances (`y=3,5,7,15`). The lock held in every
  case (min debt = y), and all retained solutions were in the equality row. In a below-threshold sample (829 instances) the
  11 failures all have `k/K0<3·10⁻⁸`.
* §4: 12 small instances with `p≡1 mod 840` satisfy all identities, and their retained solutions are in the strict or
  equality rows. One of them fails the lock below threshold (expected). **Not checked:** §4 above the threshold. My run
  timed out at `p≈10^22`.
* **Not checked by computation at all:** §1 sparsity counts, EIGHTH §5 itself, and the analytic supply of §3. The ranges
  `(P^.002,P^.004]` are empty below about `10^{119}`, so no meaningful numeric test is possible.

## 3. Substance and overlap

(5) is exactly the classical Mordell/Elsholtz–Tao Type II form `4/p=1/(abd)+1/(acdp)+1/(bcdp)` with `a=y`, `b=m`, `c=4`,
`d=t`. The "old minimum" at k is built backwards from this classical solution, so the transfer carries no descent
information. The note says so honestly in its Scope. The supply theorem is a restricted second-moment count of classical
Type II solutions, and it is much weaker than known almost-all ES results (Vaughan's exceptional set). So there is no
novelty beyond the specific bookkeeping that combines retention, credit and minimum. The one genuinely new content is the
two-row classification in §1 combined with the elementary lock in §2.

## 4. Required fixes

1. **§0 Label / Result:** §1 and the sentence "Below equality there is only one further algebraic form" depend on EIGHTH
   §5, which has **Review: none**. State this ("relative to unreviewed EIGHTH §5"). The §1 classification should not be
   quoted as reviewed until EIGHTH §5 is.
2. **§0 Scope:** name the overlap explicitly. (5) is the classical Type II parametrization with `c=4`, and the supply is a
   restricted second-moment count of such solutions, well short of the classical almost-all ES results. Also state that the
   family is vacuous below about `10^{119}` and that §2 needs about `p>2^{200}`.
3. **§0 Result:** "This occurs at equality … (outside its power exceptions)" is misleading. In §3 the equality is exact and
   no exceptions are discarded (§3 itself says so). Align the wording.
4. **§1:** note that `k′≡3 mod 4` is automatic. Cosmetic.
5. **§0 format:** the Result should be one sentence (AGENTS §2). Cosmetic.

No mathematical errors were found in §§1–4 as stated.
