# Hostile cross-lab review D of `notes/z132/HINGE.md` at `4a3e5c3b1` (Opus, independent)

Reviewer: Claude Opus (side agent z132-rhinged). Author: Astra. Read `git show 4a3e5c3b1:notes/z132/HINGE.md`. The diff
`aaa59e166..4a3e5c3b1` touches only the note: no scripts or data. Context read: EIGHTH §5 and ISLAND (1) at `aaa59e166`.
I did not read the other HINGE reviews and did no web or literature search.

**Verdict: ACCEPT-WITH-FIXES (minor; no mathematical error found).** Triage NULL agreed. STATUS delta: none. Nothing is CLAIMED,
and I found no major flaw.

## 1. Line-by-line checks (by hand)

* **(1) and (2).** Verified: `4/p−1/x−1/(pC)=Y/(pGvh)`, `4x′=p+k′`, and `n x′−pC=R′`. So the third denominator is `pCx′/R′`,
  and `Cx′/R′=C²k′/R′−C` is integral when `R′|C²`.
* **(3).** With `hp=nv−dY` we get `4hR′=nhk′−hp=−nN+dY=d(Y−4hGN)+N`. Checked. For `N>0`, the vanishing coefficient gives
  `h|y²` with `(y,h)=1`, so `h=1`. Checked.
* **§1 sparse count.**
  * Case `y>P^{1/6}`: `dY+N≡4CN (mod R′)`, so `R′|(dY+N)²`. Then G follows from (3), since its coefficient `4hNd≠0`, and p
    follows from (1). The cost is `P^{5/6+o(1)}∑_{hv≤Z}hv≪P^{5/6+o(1)}Z²`.
  * Case `y≤P^{1/6}`: positivity gives `G<(Y+N)/(4hN)≪Y+1`. Multiplying `R′|C²` by `(Y−4hGN)²` gives `R′|h²G²N²≠0`. Then
    d follows from (3), since the coefficient is nonzero off the strict row. The cost is `P^{1/2+o(1)}Z²`.
  * Both counts are dominated by EIGHTH (9). Correct.
* **§2 lock.** All congruences checked: `pY≡−4Gv²`, `xY≡−Gv² (mod k)`, `k≥dY≥p/(4Gv)`, `x/k≤Gv/Y`, and
  `p+4G(dy)²=(4Gd−1)k`.
  * The Type I equality case leads to `v|d` and then `v|p`, which is excluded by `v>1`.
  * The size bounds hold:
    * large V: `1+4Fa²z²=O(p^.60)`;
    * large V, Type II: `O(p^.72)`;
    * large a, Type I: `O(p^.84)`;
    * large a, Type II: `O(p^.72)`.
  * All are below `k≥p^.88/4` for large p. Every relation divides p only through the cancellation `(p,k)=1`.
  * The conclusion `Y|Gz²` with G squarefree gives `y|z`. Correct. The proof does not need y odd, which matters for §4.
* **§3 algebra.**
  * `p=4ytm−v`, `(y,v)=1` (m is prime and larger than y), `4x−p=k`.
  * The new lift `x′=ytm`, `F=t`, `a=y`, `V=m`, `c=4` is Type II: `p+4ty²=v(16yt−1)`.
  * (5) clears to `4p+m+y=16ytm`. Equality row `R′=ty²=dY/4`. The old third denominator `pv/y` is nonintegral, so the start
    is unpaid. All checked.
* **(7).** Equivalent to (4) with `t≥1`: use `(m,16y)=1`, and note that `p≡1 (4)` forces `m+y≡12 (16)`, so `v≡3 (4)`. The
  class `−4p−y` is a unit modulo 16y. Each test is a single reduced class modulo `4ym`. Checked.
* **Moments.**
  * Conditioning on `p mod 4∏y`, the events at distinct primes m are independent by CRT. At a fixed m, distinct y give
    disjoint events because `|y−y′|<m`. So the conditional variance is at most S. Correct.
  * (8): BV applies, since the moduli `16y≤16P^.004` lie well inside `√(P^.03)`. The estimate is uniform in p through the
    maximum over classes.
  * The transfer by τ⁴-weighted Cauchy–Schwarz plus BV is standard and correct for moduli up to `4P^.088`. The model
    probabilities equal the normalised main terms exactly, since `φ(4q₀)=2φ(q₀)`.
  * Chebyshev then gives `O(P/(log P)²)` exceptional primes. Correct.
* **§4.**
  * `4Gdv−p=k`, `x′=G(dk′−1)`, `p+4G=k′(4Gd−1)` (Type II, quotient d), and the payment clears.
  * The gcd conditions hold: `(v,4Gk′)=1` and `(N₀,4Gk′)=4`. Dirichlet then supplies the primes.
  * `R′=G|C²`, `Y=16G²=4GN`. Correct.

## 2. Replays

All replays used `mktemp -d`, uv, `ulimit -v 1e6`, one process, and runs of at most 90 s. The scripts are not committed;
their logic is described below.

1. **Exhaustive §1 test.** Covered all unpaid Type II starts with `hv≤40` at primes `p<1200`, and with `hv≤30` on windows of
   width 400 starting at 1000, 4000, 16000, 64000 and 256000.
   * For each start I took every split of `n/(pC)`, enumerated through `(nA−N)(nB−N)=N²` with both sides integral.
   * In every case one denominator was prime to p, `R′|C²` held, the third denominator equalled `pCx′/R′`, and identity
     (3) held. Whenever `N=0`, `R′=dY/(4h)`.
   * Off-row (`N>0`, non-strict) exits and `N<0` exits occur at these small sizes. Per prime, the off-row exits fall from
     about 2.1 at p≈1000 to about 0.2 at p≈256000.
   * This is consistent with asymptotic sparsity, and does not falsify it.
2. **§3 instances.** Checked 410 instances (`y≤15`, `m<400`, `t<40`): (4), (5) and the bound `k<p` held. In 165 of them a
   smaller-debt lift exists, because §2's size hypotheses fail at these sizes.
   * Above an explicit sufficient bound
     `k>max(1+16G²v²Y³, 64G⁴v⁶Y²+4G²v⁴Y)`, I tested 8 primes around 10¹³–10¹⁴ (`y=3`, `m=41,73`). None had a lift of debt
     below y, so the lock was confirmed.
   * Within each p, distinct pairs gave distinct k.
3. **Scaled moment check.** Used y odd squarefree up to 31, primes m in [100,1200], and 12370 primes p≡1 (4) near 10⁷.
   * Empirical mean 0.0807 against model μ=0.0782.
   * Variance 0.080, which is Poisson-like, as the argument predicts.
4. **§4 instance.** At `p=42841` the payment holds, but a debt-2 lift exists at k, because d is too small for §2.

## 3. Required fixes (all minor, by location)

1. **§4, "y is its unrestricted minimum by §2".** Add "for d sufficiently large in terms of G and k′, since §2 needs
   `G,v,y≤p^.06`." As written, the sentence is false at moderate d (counterexample `p=42841`).
2. **§3, `E(q)≪P/q`.** Replace with `P/φ(q)`, or `P log log P/q`. The conclusion is unaffected.
3. **F1 row.** Replace the vague text with the exact obstruction. `Q=16yt−1≡−1 (mod 16y)` gives `(−y/Q)=−1`. But for
   `n=s²`, every prime q dividing Q has `−y≡(2s)²`, so `(−y/Q)=+1`. Hence (4) and (5) never apply at squares.
4. **§0 and §3, quantitative honesty.** State that `μ≈(log(4/3)/16)·0.002·log P≈3.6·10⁻⁵ log P`. The "≫log P" is real only
   for astronomically large P.
5. **§0 Scope, "not of distinct starting minima"** (optional upgrade). By §2, the debt at k determines y. Together with p,
   y fixes `tv=(p+k)/(16y)`, and the other root `4ty²` is too large. So distinct pairs give distinct starting levels k,
   and the count can be stated for distinct starts.
6. **Label.** §1 rests on EIGHTH §5, which was "Review: none" at `aaa59e166`. Pin the reviewed EIGHTH commit, or say
   "relative to unreviewed EIGHTH §5". Brun–Titchmarsh is redundant given BV (cosmetic).

## 4. Scope and triage

* §3 is an almost-all statement on a self-paying family: (5) is already an elementary ES solution. It adds no descent, no
  exceptional-set improvement and no statement at any prescribed p, and the note says so.
* §1 is a classification modulo power-sparse exceptions, conditional on EIGHTH §5.
* Triage NULL for STATUS. A FRONTIER §6 merge line is optional.

## 5. Not checked

* EIGHTH §5's own proof, i.e. the bound `k′≤v/h` off (9).
* The BV constants, beyond the standard form.
* §4's lock at sizes where §2 actually applies (computationally infeasible).
* The literature, for priority.
