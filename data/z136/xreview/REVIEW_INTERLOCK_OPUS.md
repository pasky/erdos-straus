# Hostile cross-lab review — z136 `notes/z136/INTERLOCK.md` at `a572d5c3a` (Opus)

Reviewer: Claude Opus (author: Astra). Object: `git show a572d5c3a:notes/z136/INTERLOCK.md`. The diff
`fe0055107..a572d5c3a` contains only that note (206 lines), with no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The main theorem (§2, proved in §§2–5) and the crossing theorem (§1) check out by
hand. One side claim is overstated: the pointwise height check in §1 proves `R≪p⁴`, not `R≪p²`. There are also wording
and label fixes. I found no CLAIMED proof of ES and no major flaw. Triage BARRIER-SCOPED, with STATUS delta "none",
is appropriate.

## 1. Coverage

**Checked by hand, line by line:**
* §1: the table, the payment split and the crossing theorem (Vieta descent, termination at `(k,1)`, `t=1`, `k|ab`,
  and the residual `H/(N_X N_Y)`).
* §1: the same-face contrast (all four cases of the `(2)` descent) and the pointwise height check.
* §2: the reduction, including `d|mn`, `S|A`, `R₊∤A ⇔ R₊∤m+n`, and the static-target bound `T≪H⁶`.
* §3: both recoveries ("fixed k" and "fixed th") and the `l`-branch with its vanishing case. Exponent bookkeeping
  gives `U^{.91}`.
* §4: `k<0` (where the alternative `R₊|n` originates), the identities in (5), the case `c=db`, moderate `c` with (6),
  the vanishing bracket and its Y-height, and large `c` with (8). This includes the `I≠0` size `H^30` and both
  vanishing signs. Exponent bookkeeping gives `U^{.61}`, and the Y-heights are `T≪P^{3/2}H^7` and `T≪PH^{10}`,
  `PH^{31}`.
* §5:
  * the small-U Jacobi veto (reciprocity on X and Y, the 2-adic `S≡7 (8)` remark, static face all-positive);
  * the BT joint-modulus proportion `2^{ω(T)}/φ(4T)`;
  * the dyadic and integer sums, with exponents `P^{.964}`, `P^{.922}` and so on;
  * the ★ planting, which checks against FRONTIER §2.1: `u=1, B=(p+1)/f, C=(f+1)/4` gives `4uBC−u−B=p`;
  * the crossing exclusion (`b≥k`, `a≥k²+1`, chain count `U^{1/3+o(1)}`, and the forced negative prime of T);
  * the near crossing (`E|d²−k²b⁴` or `a|d(b²+t′)`, giving `U^{.502}`);
  * the static input (`(p/R)=−1`, the `ε=−1` descent with `D=R`, and `O(√V log V)` labels).
* §6: the logic of the reduction to the integer count for `T≥P^.001`. I checked the restricted label count
  `∑_{Q^α<d<Q^β} Qφ(d)/(4d²) ≍ Q log Q` and that `e≥Q^{1−β}>Q^α`. I checked that `α>γ/3` makes both plus blocks
  exceed `(log p)^γ+1`, so both alternatives of (3) fail by size. I also checked the inversion remark.

**Replayed** (scratch `mktemp -d`, uv, `ulimit -v ≤3 GB`, each run under 60 s, one process):
* The crossing example. `p=52441489` is prime and `≡289 (840)`, and `a²−b²=RS=16781313`. `RS−1=64·ab` with
  `64|ab`, `ab|N_X,N_Y`, and `4/p−1/N_X−1/(pN_Y)` has numerator 1. The signs are mixed on both labels: at R=111 the
  pattern is −1 mod 3 and +1 mod 37; at S, +1 at 109 and −1 at 19 and 73.
* A brute-force search for the crossing descent over `a<400`: there is no solution of `a²−b²=t(kab+1)`, `4|k`, with
  `t>1` or `k∤ab`.
* A search for same-face (2) with `ε=+1` over `a<300`: no solutions.
* A sympy check of §4's large-c minus branch: `t`, `mda`, R and S, hence `Rh=n(a+b)`, all agree.
* A sympy check of §4's `I=0` formulas for `a/b` and R.
* A sympy check of the §3 identity `E|(d²−k²b⁴)(−md+knb²)`.
* An exhaustive search on Y for oppositely-signed involution pairs (identity allowed) at `p=17` (`R≤p⁴`), `p=41`
  (`R≤2·10⁵`), `p=73` (`R≤1.2·10⁵`) and `p=89` (`R≤10⁵`). The largest `R/p²` found is 0.040.

**Not checked:**
* The RADIAL internals (9)–(12) under the §6 label restriction. RADIAL itself has two cross-lab reviews, but the
  modification here is checked only at the level of the label count and monotonicity.
* Uniformity of all `U^{o(1)}` divisor losses beyond the size of the dividends.
* Any numerical test of the density statements. They cannot be tested at feasible `Y₀`.
* Priority.

## 2. Findings and required fixes

**F1 (required; §1 "Pointwise height check on Y").** The displayed bound
`4hx−p² ≪ p²/R+p⁴/R²` omits two terms. With `x≤D²/R²≍p²`, `R/2≤y≤D≍pR` and `D²/y≤2D²/R`:
* the term `x·D²/(yR²)` is `≍xp²/R`, up to `p⁴/R`;
* the term `xy/R²` is up to `p³/R`.

So the argument yields a contradiction only for `R≫p⁴`, i.e. `R≪p⁴`. For example, `x≍p²`, `y≍R/2` and `R≍p³` make
the right side `≍p`, with no contradiction. Either restate the claim as `R≪p⁴` with the corrected display, or supply
an argument for `p²`. My numerics, with max `R/p²≈0.04` for `p≤89`, are consistent with `R≪p²` (even `R≪p`) but do not
prove it. The claim is not used elsewhere in the note, so nothing downstream breaks.

**F2 (required; §0 Result).** The phrase "ratio … coprime to the original label … unless the correction already flips
the entire plus block" describes a weaker statement than §2. §2 assumes no coprimality and has two alternatives,
`R₊|m+n` or `R₊|n`; the second comes from §4 `k<0` and the large-c minus branch. State §2's version, or say explicitly
that coprimality removes the alternative `R₊|n`.

**F3 (required; Label/Review).**
* §6 should read "PROVED rel. RADIAL §§4–6 (cross-reviewed) **with a label-restriction modification audited here only
  at the label-count level**". It is also ineffective, via Siegel–Walfisz.
* Set Review to this file once it is merged.

**F4 (minor).**
* ★ is used without definition. Point to FRONTIER §2.1 and the triple `(u,B,C)=(1,(p+1)/f,(f+1)/4)`.
* In §2, "R∤A … similarly R₊∤A": the R₊ statement is the one used throughout and is equivalent to `R₊∤m+n`. Say this
  once.
* §5 "loss at each shared sign prime is at most two": spell out that the factor is `2/(q−1)·(q−1)/… ≤ 2`, relative to
  the population density.

## 3. Substance and debate

* **Crossing theorem (§1).** It is correct and sharp in form: a common mixed `a/b` at coprime X/Y labels forces
  `a²−b²=RS` and `k|ab`, so `H=jab | (ab)²` and the third term is a unit fraction. It is a sufficient exit only.
  §5 shows that on the population it never fires, because a crossing forces a prime `q|T` with `(q/p)=−1`, hence
  `T>Y₀`, and only `U^{1/3+o(1)}` pairs exist per dyad.
* **Main veto (§§2–5).** It is a genuine density obstruction to "fix a mixed involution by a small multiplicative
  correction". The key structural points hold:
  * a p-free payment on a moving face needs a prime `q|B(w′)` with `(p/q)=−1`, so bounded T is vetoed by the
    small-prime conditions;
  * the static face never pays p-free;
  * per dyad, the tuples number `U^{.91}` (opposite faces) or `U^{.61}` (same face), with `T` polynomially bounded in P
    even on unbounded Y;
  * each tuple fixes p to one class mod 4T.

  The scope is correctly narrow: there is no prescribed-prime statement, rigid corrections with `R₊|m+n` survive, and
  large corrections and unrelated solutions survive.
* **Stress points I probed.** All of them hold:
  * whether the p-letter could rescue a factor of T (it cannot: `mn<p` automatically);
  * whether the counts silently assume coprime labels (they do not);
  * whether the static target escapes (`T≪H⁶`);
  * whether the Y-heights cover every branch (`k<0`: `R≪H⁴`; moderate c with nonzero bracket; vanishing bracket;
    `I≠0`; `I=0`).
* **§6.** It is plausible, and the logic is sound, given that RADIAL's lower test yields mixed labels `(R,σ)` whose
  sign blocks are the factors d and e.
* **Falsifier screens.** F1–F4 are reasonable. The odd-square screen is consistent with the Jacobi mechanism.

## 4. Triage

BARRIER-SCOPED, which also fits as METHOD-CX: one FRONTIER §6 line, to be merged with the ALLOY/BRACE/VEER root-supply
line. STATUS delta: none. ES remains open.
