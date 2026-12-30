# Hostile cross-lab review: z133 SIGNED (`7125fd5de:notes/z133/SIGNED.md`)

Reviewer: Claude Opus (side agent z133-rsigned). Author lane: Astra. Scope of the diff `64dabdfcc..7125fd5de`: the note
only (129 lines). No scripts or data were added. Compatibility was checked against `c94688a63:notes/z133/COLLISION.md`, with
§4.1 at `959d362a8`.

**Verdict: ACCEPT-WITH-FIXES.** The deduction is correct as a CONDITIONAL reduction. The §2 one-arm transfer, the §1
arithmetic, the §3 exponent bookkeeping, the §4 composition counts and the COLLISION compatibility exponents all check
out. The framing is what needs fixing. As a hypothesis, (A) has no prime comparison in it: it is equivalent, up to a
constant factor, to a **mark-free** Laplace lower-tail estimate for the all-split count (R1 below). The "single
primality comparison" in the Result and in the commit title describes a proof route, not a weaker input. The triage
NULL and the STATUS delta "none" are correct. No CLAIMED proof, and no ES or "almost all" overstatement.

## 1. What was checked, line by line

**§1 arithmetic (checked by hand and by replay).** For `n_s=4as−1 | v²+4pg`, `g|as` odd squarefree, `u=(as/g)v`,
`k=(p+4gu²)/n_s`:
* integrality: `4(as)²v²/g ≡ (as/g)v² ≡ −p mod n_s` ✓;
* `k≡3 mod 4` ✓;
* `x=as·J` with `n_sJ=p+(as/g)v²` ✓;
* `(v,J)=1` (a common prime would divide p, but `v<p`) ✓;
* credit `g·(as/g)(v,J)=as` and debt v ✓;
* `gu²≤p^{.2+o(1)}`, `x/k≈n_s/4=p^{.05+o(1)}` ✓.

CHARGE §3 (2) itself was not re-read.

**Reciprocity claim "P_s>0 ⇒ B_s=1" ✓.** For odd `l|g`, `n_s≡−1 mod 4l` gives `(l/n_s)=1`. Then
`(−pg/n_s)=−(n_s/p)`, and the sole prime cofactor splits.

**Bank and arc arithmetic ✓.**
* `E=D₂≤(2w²)^{m₂}=exp((2+o(1))w/(log w)³)<2^{m₁/7}`.
* `D₁<S^.02`.
* `−1/3+1/7+1/6=−1/42`, so `E n_s 2^{−w+m/6}≤8X2^{−m/42}<X/16`.
* The target needs relative arc `2^{−w+4m/21−O(1)}≥2^{−w+m/6}`.
* The grid surplus is `m/6−w^.98→∞` since `w^.98=o(w/(log w)⁴)`.

**§2 transfer (the "single-arm Laplace" proof) ✓.**
* `P_s≤2e^{−γ}w²(1+o(1))B_s`, using `c_Z∼e^γ·.05L/w²` and `log Q_s≤.05L+O(w)`.
* `e^{−τB}≤U_s≤e^τe^{−τB}`, which gives the displayed lower bound.
* For `B≤T/(8w⁵)`: `2w²e^τB≤(1/4+o(1))T/w³≤N/4`.
* For `B≤T/w⁷`: `τB≤1` and the sum is at least `T/(2ew³)`.
* For `B>T/(8w⁵)`: `B e^{−τB}` is decreasing past `1/τ=T/w⁷`, which gives `O(T e^{−w²/8}/w³)`.
* The global maximum is `2w²e^τ/(eτ)=O(T/w⁵)` (the note writes O(T), which is loose but harmless).
* With `A<.55`, this yields (1). The **clipping** `P_s≤2w²B_s` and the identity of the counted s (`P_s>0 ⇒ B_s=1`) are
  both genuinely needed, as §2 says.
* The **mask** reading is right: `U_s` is the no-success probability under independent sampling at rate `1−e^{−τ}`.

**§3 unsigned and spacing estimates (exponent bookkeeping only) ✓.**
* `(k/2)log T=4·(2/3)log 2·w=1.848w` in row 2 (replayed).
* Partition loss `exp(O(k log k))=L^{o(1)}`.
* Comparison loss `(Cw²)^k L^{−.6}=L^{−.6+o(1)}`.
* The overcount `k2^mL^{−log 2}≤L^{−.6}` sets the `L^{−.6}` in (3).
* CRT truncation: `(6ek/w^{1/2})^{w^{3/2}}≪L^{−20k}` since `k=O((log w)⁴)`. Moduli `Z₀^{O(w^{3/2})}=X^{O(w^{−1/2})}`.
* Defects: `km₂=8w`, so Markov at order k gives `L^{−8c log w+o(1)}`.

The cited structural inputs (HUB §6 (6), MANY §§3–5, the COLLISION §4.1 sieve) were **not** re-derived.

**§4 composition ✓.**
* Row 1 failure `L^{−.132}` is below HUB's `L^{−.13}` arrivals.
* The COLLISION (2) pool at `α=.355` and `M=XL^{−.13}` gives `max(.225,.22546)`, and Cauchy gives `XL^{−.48546}`
  (replayed).
* Row 2 loss `L^{−.49}` is below that.
* For the inversion with `Δ=max prefix ∑h(t log 2−1)`: `D(t)≥t log 2−1` (equality at t=2) gives `Δ≤I`. Also
  `max_t[2(t log 2−1)−D(t)]=1` at t=4 (replayed numerically) gives `2Δ≤I+1`. So `I>3` costs `≤XL^{(1−I)/2}≤XL^{−1}`.
* The other profiles cost `XL^{−.4999}`.

**COLLISION `c94688a63` compatibility ✓ (exponents).**
* SIGNED's `P_s−Y_s` is exactly COLLISION's `E_s` in (10). So (A) reads `𝔼∑E_sU_s≥−TL^{−A}`: a first-order tilted
  version of (11), and logically incomparable with it, as the note says.
* `γ₁=.4 log 2=.277>.131` and `min(.6,γ₂)=.6>.494`.
* COLLISION's defects `≤T/w⁸` are fewer than the `T/w⁷` threshold.
* Row 1 `XL^{−.135}` is below `XL^{−.134}` arrivals.
* (14): `.268+.22346=.49146` (replayed).
* The pool's prerequisites are met: d list `L^{o(1)}`, `d<L^.1`, coprime to r, `r|s`, `g` squarefree, and the rough
  cofactor via COLLISION §2.

**Replay.** Run in a `mktemp -d` scratch directory, one process, under 2 GB, finishing in under 45 s:
* 8000 random checks of `(g/n)=1` and `(−pg/n)=−(n/p)` for `p` in the six classes: 0 failures;
* 2524 small instances of the §1 transfer: all integral, `k≡3 (4)`, credit `as`, debt `v` (the size condition
  `k<p` is asymptotic only and fails at `p≈10⁶`, as expected);
* the exponent constants above.

## 2. Main critique

**R1 (substance; required). (A) is equivalent to a hypothesis with no primality in it.** Combine the §2 inequalities with
§3 (2). On `{N≥T/w³, B≤T/(8w⁵)}`, pointwise

    ∑_s P_sU_s ≤ 2w²e^τ B e^{−τB} ≤ (1/4+o(1)) N e^{−τB} ≤ (1/4+o(1)) ∑_s Y_sU_s.

On `{B>T/(8w⁵)}` both sides are `O(T e^{−w²/9})`. On `{N<T/w³}` the P side is `O(T/w⁵)` on mass `≪L^{−.55}`. Hence for
`A<.55`:

    (A)  ⟺  𝔼_a ∑_s Y_s U_s ≪ T L^{−A}                                   (A0)

with constant `4/3+o(1)`. The direction (A0) ⇒ (A) is trivial since `P_s≥0`. So the prime arm can never cancel the
Y-mass on the inputs that matter: there it is deterministically at most a quarter of it.

Moreover `τB≈w⁴` on typical inputs, so `U_s` is an exponential moment of order far beyond the `O((log w)²)` of
COLLISION (11). (A0) is just the smoothed lower tail `Pr(B≲T/w^{O(1)})≪L^{−A}` for the number of rough all-split
labels. The prime mark is only a route: show that the label-s prime/sign event is not suppressed under the mask. But
any such comparison has to hold for weights concentrated on exactly the rare event being excluded.

Required wording changes:
* the §0 Result ("Each test has just one distinguished primality comparison");
* §1 ("Use one signed estimate per row");
* the §2 heading;
* the Gap paragraph ("fixed-p comparison for one prime arm").

These should state the equivalence (A)⟺(A0) and drop any suggestion that (A) is a lower-order or one-arm input. The
commit title ("single prime comparisons") has the same problem; the wording in the WAVES export should follow the fix.

**R2 (substance; required, scope).** `B_s=1` forces `(n_s/p)=−1`, by the same reciprocity as §1. So (A) entails
`Pr_a(#{s: Y_s=1, (4as−1|p)=−1}≤T/w⁷)≪L^{−A}`: a lower tail for nonresidues mod p on `L^{o(1)}` selected labels of size
`p^{.05+o(1)}`. That is, it controls `χ_p` on the large cofactors `Q_s`. GRH gives the unweighted single-label statement
when `Q_s` is prime: primes of size `p^{.05}` in an AP are χ_p-equidistributed. It gives nothing under the mask, and
nothing for shifted short character sums at length `p^{.05}`. This is where the B2/`n_p` content sits (cf. the
FRONTIER §3 line on `(p/ℓ)=−1 ⇒ ℓ≥n_p`). The note's F1 row implicitly concedes the point (at square "p", `B≡0`). It
should say it outright in the Gap paragraph.

**R3 (form; required).**
* `[COLLISION](COLLISION.md)` does not exist at `7125fd5de` (it is only on `side-agent/z133-collision`). Pin both
  hashes in the text where cited: §4.1 at `959d362a8` and §§6–7 at `c94688a63`, as the §0 "links on integration"
  intends.
* The final interval in (4) is `(XL^{−.00005},2XL^{−.00005})`, but COLLISION (14) uses `(X/16)L^{−.00005},…`. Say
  which one the "exact compatibility" paragraph delivers. Note also that `y<z` holds only once `L^{.00005}>16`, i.e.
  `w≳5.5·10⁴`. This is within the "ineffective" scope, but should be stated.

**R4 (minor).**
* `N` denotes both `∑Y_s` and the block count `⌈w^.1⌉` (§3, spacing paragraph); rename one.
* §2's `O(w²/τ)=O(T)` is really `O(T/w⁵)`.
* The §0 label "§3 PROVED relative to …" should add "adaptations (moment order `2⌈4(log w)⁴⌉`, rough cofactor,
  `α=.355`) sketched, not independently reviewed". The order exceeds HUB/COLLISION's. I checked the truncation and
  comparison exponents, not the structural lemmas.

## 3. Falsifier screens

* **F1** is consistent: at square p, `B≡0` and `U_s≡1`, so the left side of (A) is `N≫T/w²` and (A) fails, as it should.
* **F2–F4:** no predictions are made at 131, 241, 4545, 409, 2521 or 3361; the fixed-p sampling is respected.
* The **labels** are accurate: CONDITIONAL, NULL, "OPEN", "numerically vacuous". The parenthetical "no comparison of
  difficulty" is honest, but R1 is in effect such a comparison: (A) is not easier than its mark-free version.

## 4. Not checked

* HUB §1 (the `.13` launch) and HUB §6 (6);
* MANY §§1,3–5 (the spacing constant c and the sieve survivors);
* the COLLISION §§1–2 pool-lemma proof (constant `.58046`) and the §4.1 sieve;
* CHARGE §3, TAIL §3/(9), REACH §2, INTERSECT, SIDESTEP, Hughes internals and the GRH inputs;
* any numerical instance at actual "large p" (the note is vacuous there).

Only exponent arithmetic and the elementary steps were replayed.

## 5. Triage

NULL (conditional reduction), as proposed. STATUS delta: none. FRONTIER §6 could carry at most one merged line:
"Laplace-tilted one-arm (A) ⟺ mark-free all-split lower tail (A0); an exponential moment, not lower-order than (11)
(logically incomparable with it); carries the `χ_p`-on-cofactor (B2/`n_p`) content."
