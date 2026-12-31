# REVIEW_SHELTER_OPUSB — hostile cross-lab review (Opus) of z136 SHELTER at `ad9fd087b`

Reviewer: Claude Opus (side agent z136-rshelterb). Author lane: Astra. Object: `notes/z136/SHELTER.md` at `ad9fd087b`
(the only file in that commit; there are no SHELTER scripts or data in `fe0055107..ad9fd087b`). Context read: THROAT at
`25c551dd9` (§§0,1,6–8 in full, §§2–5 skimmed), PRIORITY at `20447af27` §1, BP text `bar.txt` lines 42–67, 94–146, 316–335
(Cor. 1.4, Lemma 2.3, definition (1.2)). BP Cor. 1.4 is assumed as stated (per the brief); it is not audited here.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics checks out line by line, given BP Cor. 1.4 and THROAT §7's surface
threshold. The fixes are about form and precision; none is a gap in the proof. Nothing here is a CLAIMED proof of ES. No major flaw.
Triage: **RECORD (conditional upper side)**, as a parenthetical extension of the THROAT row, as the note proposes. It is not a
separate STATUS row. Label CONDITIONAL on BP Cor. 1.4 (and its unrefereed (V)) and relative to THROAT §7/§8: correct.

## 1. What I checked, and how

### 1.1 §1 statement, quantifiers, variable-exception set
* The count is of pairs `(x,w)`, `x=a/b>1`, `4|a`, `a≤H` (so `b<a≤H`), `B(w)≤H`, and the dyadic condition. The dyadic condition is never
  waived. **OK.**
* Reduction to `Y=1`: each point has its own violating squarefree product `q≤Y`. It is counted in the `Y=1` count for
  `S∪primes(q)`, of product `≤H^{A+1}`, so the count is `≤ Y·max_{S'} N_{Y=1}(S')`. This needs the `Y=1` bound uniform in
  S at exponent `A+1`, which the proof gives. "Entire power at a violating prime may be wrong": yes, because the prime goes into S'. **OK.**
* "Uniform even if S contains all primes ≤ c log H": `∏_{p≤c log H}p=H^{c+o(1)}`, so take `A>c`. **OK.**
* Mod-four root condition: this is a global hypothesis on each point. It is not a local condition and is never waived. **OK.**

### 1.2 §2 curve exclusion (hand-checked in full)
* **BP interface.** By BP Lemma 2.3 (affine case, over K=ℚ), a curve of positive threshold is a polynomial curve with `f∈ℚ[t]` birational onto Y.
  A nonconstant polynomial map is finite onto its closed image, so it is the normalization. That map is an isomorphism over `Y_sm`, so a
  rational smooth point has a unique preimage, and that preimage is rational. This is exactly why BP's `A∩Y_sm≠∅` qualification is needed. The
  other strata are points (threshold 0) and `V_d` (THROAT §7 two-form). I re-derived that two-form check: `dlog(x−1)∧dlog J`
  has log poles at most. At affine divisors it is `dx∧dB/J` when J is a unit there, and `x/(x−1)·dlog x∧dlog J` otherwise, which is regular. `V_d` is
  geometrically integral since `(x−1)B−1` and x are coprime. Dilation preserves degree `≤max(3,2d)`, thresholds and smoothness.
  BP's uniformity in the coefficients covers the varying dilates. **OK.**
* **Nonconstancy and roots.** x nonconstant, J nonconstant (`J=−1` at a root of `x−1`), and `x=0, A₁=B=−1` at the roots of J: all **OK**.
  "B is therefore nonconstant too" is a non sequitur as written (see fix F3). The correct reason: constant B forces `B≡−1`, so
  `J=−x<0` at t. Nothing later needs B nonconstant anyway.
* **Real-sign step.** Leaving `{x>1,J>0}` along ℝ requires `x=1` (where `J=−1`) or `J=0` (where `x=0`), so both leading
  coefficients are positive. **OK.**
* **Disk lemma (THROAT §7), re-proved independently.** Initial disks are where the Gauss norm of J equals 1. There `‖A‖,‖B‖≥1` and
  `‖A‖‖B‖=‖1+J‖≤1`, and these disks contain all the roots of A. Take the tree function
  `log‖A‖/deg A − log‖J‖/deg J`. It is 0 on the leaves, and its outgoing slope is the sum of the incoming slopes. The max/min
  argument shows it is ≡0, so each disk carries equal root *fractions* and the leading-coefficient norms satisfy `log|lc A|/deg A=log|lc J|/deg J`
  at every prime. A point t outside the union gives the normalized-log equality. Contrapositive: `|A₁(t)|≤1 ⇒ |J(t)|≤1 ⇒` A, B integral. **OK.**
* **(3) with `deg J/deg A₁=u/v`.** The root counts match, `n_J v = n_A u` per disk. Each matched quotient `(t−β)/(t−α)` is a 1-unit because
  `|α−β|≤ρ<|t−α|`. The leading ratio `lc(J)^v/lc(A₁)^u` is an l-unit for all l, either from the norm law or from the resultant
  (`lc(A)^j=±lc(J)^a` ⇒ the k-th power is ±1), and it is positive, so it equals 1. **OK.**
* **Structure `b=b₀^v`, `J=c/b₀^u`.** At `l|b`, `v_l(A₁)=−v_l(b)<0`, so `v|v_l(b)` by coprimality of u and v. Elsewhere J is integral. **OK.**
  The primes of c divide a: both routes are valid. One is the J↔L swap, with `1+L=1−x^{2d}+L(x−1)B` divisible by `x−1`; the other is
  the strict-disk reduction `A₁≡−1 ⇒ x≡0`. `J≡−1 mod (a−b)`, from B integral at the primes of `a−b`, holds at every prime, including those in S. **OK.**
  `c^v≡a^u mod l` for `l|b₀` follows from `J^v/A₁^u=c^v/(a−b)^u` and `a−b≡a`. **OK.**
* **Jacobi chain.** `s=a−b≡3 (4)` holds because `4|a` and `b≡1 (4)`, and `b≡1` follows from `b₀≡1`. Odd `l|c`:
  `(l/s)=(−s/l)=(b/l)=(l/b)`. **OK.**
  At 2 with `8|a`: `s≡−b (8)`, so `(2/s)=(2/b)`. **OK.**
  At 2 with `4∥a`: by hand, `(2/s)=−(2/b)` *always* (b≡1 (8)→s≡3; b≡5→s≡7). So the evenness of `v₂(c)=2d+v₂(w)` is genuinely needed, and (1) supplies it. **OK.**
  `(b₀/s)=(s/b₀)=(a/b₀)` uses `b₀≡1 (4)`. **OK.**
  Final step: `(c/b)(a/b₀)^u=(c^v a^u/b₀)` and `c^v a^u≡a^{2u}`, a nonzero square at each `l|b₀`. **OK.**
* **Observation (simplification, not a fix).** The real-sign step is **redundant** for the contradiction. With only
  `c^v≡±a^u` (the same global sign at every l), one gets `(c^v a^u/b₀)=(±1/b₀)=1`, since `b₀≡1 (4)`. So the argument does not
  depend on the real-line step or on the exact value 1 of the leading ratio. My replay confirms this: the minus sign also yields
  no solutions. The note's "Credit" paragraph presents the sign argument as a load-bearing ingredient. It is harmless, but
  it is not load-bearing.

### 1.3 §2 counting
* Primes outside S with `|v_l(w)|>d v_l(a)` satisfy `l|a` (local condition), so `|v_l(w)|≥d+1`. Their product is therefore `<H^{1/d}`, with
  `≤H^{1/d}` choices. **OK.**
* Integrality off S': x is integral since `l∤b`. J and L are integral by the exponent cut. B is integral at `l|a−b` because `l∤a` forces `v_l(w)=0`,
  and then the congruence holds through `l^{v_l(a−b)}`. **OK.**
* The common denominator is S'-supported and `≤H^{O_d(1)}`. `#S'≪_A log H`. Rankin gives `H^{o(1)}` choices, the bound depending on A and σ only
  (`Σ_{p≤y}p^{−σ}` with `y≈log H·log log H` is `(log H)^{1−σ+o(1)}`). BP at `P=H^{C_d}` costs `≪_{d,ε}H^{ε/3}`. The map `(x,w)↦(x,B,L)` is
  injective. The total `H^{1/d+o(1)+ε/3}≪H^ε` holds for `d>3/ε`. **OK.**

### 1.4 §3 application
* With `g=(mX,n)`: `a=mX/g`, `b=n/g | n` (so `l∤b` off S=primes(n)), `4|a`, `a≤mX≤H`, `x>1`. **OK.**
* A prime of Z outside n divides X and hence a. **OK.**
* For `l|a−b`, `l∤n`: then `l∤X` (else `l|n`), so `v_l(R)=v_l(mX−n)=v_l(a−b)`. **OK.**
* `4∥a ⇒ v₂(m)=2, X odd ⇒ Z odd ⇒ v₂(w)=0`. **OK.**
* The multiplicity per x is at most `d(mX)`. **OK.**
* At `n=p≡1 (4)`: b is p or 1, so the root condition holds. This recovers THROAT §6 Theorem B. On the S/Y faces `b=1`, and the Jacobi chain
  collapses to `(c/s)=1` versus `−1`, which is a nice sanity check. **OK.**
* Linked packets: `w=(RY−Z)/Z=Y/W`, and `w+1=RY/Z` with `(R,Z)=1` gives the congruence. The support argument is THROAT's verbatim. **OK.**
* The root condition is equivalent to a cleaner statement, which I recommend substituting (F4): **`b=1` or the non-power root of b is `≡1 (4)`**.
  Write `b=ρ^k` with ρ not a perfect power. The representations are `b₀=ρ^{k/v}`, and all of them are `≡1 (4)` iff `ρ≡1 (4)`. So b=9 and b=81 are excluded, b=25 is allowed.

### 1.5 Replay (independent, bounded)
Scratch directory from `mktemp -d`; `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 45`, one process, <1 s.
* **Elementary Jacobi obstruction.** I took all `a≤60`, `4|a`, `b<a`, `(a,b)=1`, `b≡1 (4)`, every `v≤6` with `b=b₀^v`, every `u≤6` coprime to v
  (876 cases). For each I enumerated the a-smooth `c≤10^5` and tested the necessary conditions: `c≡−b₀^u (s)`, `c^v≡a^u mod l` for all `l|b₀`,
  and `v₂(c)` even if `4∥a`.
  * Main class (`b₀≡1 (4)`, dyadic condition kept): **0 solutions.**
  * Controls: `b₀≡3 (4)` gives 81 solutions; dropping the dyadic condition gives 1059. Both hypotheses are therefore load-bearing for this
    local obstruction.
  * Sign variant `c^v≡−a^u` in the main class: 0 solutions, confirming the redundancy remark in §1.2.
* **§3 valuation identities.** 20000 random `(n odd<3000, 4|m<160, X<3000)`. I checked that `b|n`, that the primes of Z outside n divide a,
  that `v_l(R)=v_l(a−b)` off n, and that `4∥a ⇒ X,Z odd`. **0 failures.**

## 2. Required fixes (by location)
* **F1 (links, §0/§1/§2/§3).** `THROAT.md` and `PRIORITY.md` do not exist in the tree at `ad9fd087b`: neither `25c551dd9` nor `20447af27` is an
  ancestor of it. So the relative links `[THROAT](THROAT.md)` and `[PRIORITY](PRIORITY.md)` are dangling on this branch. Either
  land SHELTER together with or after THROAT and PRIORITY, or pin every citation to its commit, as the Label already does once for THROAT.
  The STATUS delta also presupposes a THROAT row that does not yet exist in this tree.
* **F2 (§0 Result / STATUS delta).** "rational labels with a composite denominator satisfying a mod-four root condition" and
  "certain composite inputs" are too vague for STATUS. State the scope:
  * either "at odd n all of whose prime factors are `≡1 (4)`",
  * or "over tuples with `n/(n,mX)=1` or with non-power root `≡1 (4)`".

  Add that for other n the theorem silently omits the tuples that fail the condition. It does not bound them.
* **F3 (§2, "B is therefore nonconstant too").** Replace it with the actual reason (constant `B=−1` gives `J=−x<0` at t), or delete it, since it is unused.
* **F4 (§1, root condition).** Optionally replace "every representation `b=b₀^v`" with the equivalent "b=1 or the non-power root
  `ρ` of b satisfies `ρ≡1 (4)`".
* **F5 (Credit paragraph, §2).** Note that the real-sign and leading-coefficient-equals-1 step is not needed for the contradiction (`±1` suffices since
  `(−1/b₀)=1`). The mod-four hypothesis enters only through `s≡3 (4)`, `(b/l)=(l/b)` and `(b₀/s)=(s/b₀)`. Also drop or justify "Both the
  THROAT author and I found the real-sign argument": THROAT at `25c551dd9` contains no real-sign argument and uses `±1` with
  `χ(−1)=1`.
* **F6 (notation, §3).** Y means the exception product in §1/(2) and the second integral denominator in §3. Rename one of them, e.g. to `Y₂`.
  (The A vs `A₁` and `B(w)` vs B clashes are already flagged in the note.)
* **F7 (Review line).** It should say "none" until this and the companion reviews land; that is fine as it stands. Keep "cross-review owed" in any WAVES line.

## 3. Coverage: what I checked, and what I did not
* **Checked by hand:** every deduction in §§1–3. This includes THROAT §7's disk/tree lemma and the resultant identity, re-proved independently, and the
  two-form threshold argument at sketch level. It also includes the BP Lemma 2.3 to rational-parameter step and the BP Cor. 1.4 transfer: the dilation uniformity, the smooth-locus
  quantifier, the strata list and the degree bound. Also checked: the Rankin count, the variable-exception reduction, and the dyadic case analysis.
* **Replayed:** the elementary Jacobi obstruction on small cases with controls, and the §3 valuation identities (§1.5).
* **Not checked:** BP's proof and its hypothesis (V). I did not check THROAT §7's surface-threshold claim at the level of an explicit log resolution (only the two-form
  regularity argument). I did not check THROAT §§2–5 or SWITCH §2. There was no search for explicit polynomial curves on `V_d` (no falsifier attempt
  beyond the local replay). There was no priority or literature check. The THROAT §6 linked-packet application is checked only as transferred, with n in place of p.

## 4. Falsifier screens
This is an upper bound only, with no lower or positivity inference, so the odd-square, `8/131`, `8/241`, composite-zero and 409/2521/3361 screens pass
trivially, as the note says. With a prime `≡3 (4)` in n, tuples with that prime in b are excluded rather than bounded (F2). The
replay controls show that weakening either hypothesis (root mod 4, or the dyadic condition) breaks the local obstruction. The theorem is therefore not
obviously stronger than its proof supports.
