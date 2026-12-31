# REVIEW — SHELTER (`notes/z136/SHELTER.md` at `ad9fd087b`), hostile cross-lab audit (Opus)

Reviewer: Claude Opus (side agent z136-rshelter). Author: Astra. Inputs: SHELTER at `ad9fd087b` (the only SHELTER file in
`fe0055107..ad9fd087b`; no SHELTER scripts or data exist), THROAT at `25c551dd9` §§6–8, PRIORITY at `20447af27` §1, BP
`bar.txt` lines 42–67, 94–146, 316–335. BP Cor. 1.4 and Lemma 2.3 are assumed **as stated**. Only their transfer is checked.

## Verdict

**ACCEPT-WITH-FIXES**, as **CONDITIONAL on (V) over ℚ with empty boundary, via BP Cor. 1.4 (unrefereed)**, relative to
THROAT §7 (threshold two-form, Gauss-disk lemma) and §8 (Rankin count). THROAT §§6–8 already have Opus reviews with verdict
ACCEPT-WITH-FIXES (`data/z136/xreview/REVIEW_THROAT_OPUSD.md`, `…_OPUSF.md`).

I found **no mathematical gap** in §§1–3. The composite Jacobi argument is correct line by line. The positivity step is
correct, and it is not even needed (see §2.4). All the required fixes concern scope, form or notation.

* Nothing here is a CLAIMED proof of ES.
* There is no lower bound or existence statement, and none is claimed.

**Triage: RECORD (conditional upper side), as a clause in the THROAT row only.** It needs a precise STATUS wording (F1) and
must wait until THROAT §§6–8 are promoted. It does not get a separate row.

## 1. What was checked and how

* **§§1–3:** hand-checked line by line (§2 below).
* **THROAT §7 inputs used by SHELTER:** re-derived by hand. These are the two-form `ω`, geometric integrality, the
  disk-cover, the norm-one, strict-interior and tree-harmonicity steps, and the resultant identity.
* **BP transfer:** checked against BP lines 94–146 and 316–335.
* **Replays:** one script, `uv … --with sympy`, `ulimit -v 3e6`, about 60 s in total, in a unique scratch directory
  (`mktemp -d`). The script is in the appendix. Its results:
  1. **Jacobi chain.** 16176 random instances satisfied the SHELTER hypotheses: `4|a`, `b=b₀^v`, `b₀≡1 (4)`, `v∈{1,2,3}`,
     `(a,b)=1`, and c built from primes of a, with an even 2-exponent when `4∥a`. **0 failures** of `(c/s)=(c/b)` or
     `(b₀/s)=(a/b₀)`, where `s=a−b`.
     * Control: with `b₀≡3 (4)` and `v=2`, `(b₀/s)=(a/b₀)` **failed in 4080/4080** cases. So the mod-four root hypothesis
       is genuinely needed; it is not an artefact of the proof.
  2. **Actual polynomial curves on V_d.** There are 468 curves of the form `x=fg`, `J=κf^{k+j}g^j`, with `j≤2`. They come
     from `(fg−1)(fh−1)=κf^k+1`, for f, g, h of degree at most 2 with integer coefficients in [−2,2]. Each curve satisfies
     `J | x^{2d}` and `(x−1) | (J+1)`. I checked 52068 rational parameters `t=p/q` with `|p|≤12`, `q≤5`. Results:
     * `|lc(J)^v/lc(A₁)^u| = 1` held on every curve.
     * `b=b₀^v` and `den J(t)=b₀^u` held at every point.
     * B was integral at every prime of `a−b`, i.e. `J≡−1 mod (a−b)`: 52068/52068.
     * At 36912 primes of b₀, `J^v/A₁^u ≡ lc-ratio (mod l)` held.
     * No point had both `x(t)>1` and `J(t)>0`. This is consistent with the real-region argument, and none of these curves is
       positive on ℝ.
     * This is a **consistency check of lemma (3) and of the derived structure only**. No curve in this family reaches the
       Jacobi step.
* **Not checked:**
  * BP's own proof and (V);
  * THROAT §§1–5;
  * whether the family above is representative of all polynomial curves;
  * other notes in the diff;
  * priority.

## 2. Line-by-line audit

### 2.1 §1: statement and the reduction to Y=1
* b is odd because `4|a` and `(a,b)=1`. `s=a−b≡3 (4)` exactly because `b≡1 (4)` (the case v=1 of the root condition), so
  `s≥3` and `(−1/s)=−1`. ✓
* **Reduction to Y=1.** Let T be the set of violating primes, with product ≤ Y. The pair is then counted at Y=1 for the set
  `S∪T`, whose product is at most `H^{A+1}`. There are at most Y choices of T, and the Y=1 bound is uniform in S of
  product `≤H^{A+1}`. ✓
* **S containing all primes up to `c log H`.** Its product is at most `H^{c+o(1)}`, so take A=2c. ✓
* **At 2.** If `2∉S`, the three local conditions hold automatically there: 2 never divides b, 2 always divides a, and 2
  never divides `a−b`. The parity condition on `v₂(w)` and the root condition are global and are never waived, as stated. ✓

### 2.2 §2: the polynomial-curve exclusion
* **Transfer from BP.** By Lemma 2.3 a positive-threshold curve has a birational parametrisation `f∈ℚ[t]` with
  `max deg = deg Y`. Such a map is finite, hence it is the normalisation. It is therefore an isomorphism over `Y_sm`, so a
  rational smooth point has a rational t. ✓
* **Other strata of BP.** Points have threshold 0. The only 2-dimensional stratum is `V_d` (geometrically integral, since
  it is linear in L with coprime coefficients `(x−1)B−1` and `x^{2d}`). Its threshold is 0 by the THROAT two-form, which I
  re-derived:
  * `dlog∧dlog` has at most simple poles;
  * on affine divisors where J is a unit, `dx∧dB/J` is regular as a pullback of a regular form;
  * where J vanishes, x vanishes too, and `x/(x−1)·dlog x∧dlog J` is regular.
* **Dilation.** It is linear, preserves the hyperplane at infinity and preserves the degree. Uniformity in the coefficients
  is BP's. ✓
* **Nonconstancy.**
  * x is nonconstant: otherwise `J,L` are constant, since `JL` is a nonzero constant.
  * J is nonconstant: at a root of `x−1` it equals −1, but `J(t₀)>0`.
  * At roots of J: `x=0`, `A₁=−1`, `B=−1/A₁·…=−1` ✓.
  * "B nonconstant" is asserted without its one-line reason: a constant B would be −1, so `J=−x<0`. It is also unused (F3).
* **Real region.** At a first exit point either `x=1`, where `J=−1`, or `J=0`, where `x=0`. So `x>1` and `J>0` hold on
  all of ℝ, and the leading coefficients are positive. ✓ This uses that t is real (smoothness gives t ∈ ℚ).
* **Lemma (3).**
  * The disks cover `{|J|≤1}`: the closest-root computation gives `‖J‖_{D(α,|t−α|)}=|J(t)|`. ✓
  * `‖A₁‖=‖B‖=1` on the initial disks. ✓
  * **Strict interior:** for `|t−α|<ρ₀` each coefficient term `|a_i|r^i<1` with `i≥1`, so the value reduces to −1. ✓
  * Hence, by contraposition, `|A₁(t)|≤1 ⇒ |J(t)|≤1 ⇒ A₁, B integral`. The text says "by the normalized-log equality"; F4
    asks for the contrapositive to be made explicit.
  * **Tree argument.** φ is harmonic at every merger and at the top, where the outgoing slope is 0, and it vanishes at the
    leaves. Hence φ≡0 by the maximum principle. ✓
  * **Matching.** `v·#J(D)=u·#A₁(D)` on every disk. All roots of A₁ lie in initial disks, because `J=−1` there. This is
    implicit in SHELTER (from THROAT); F5 asks for it to be stated. A point t with `|J(t)|>1` lies outside every disk, so
    each matched ratio is ≡1. ✓
  * **Leading coefficients.** The resultant gives `(lc(J)^v/lc(A₁)^u)^k=±1` with `k=gcd`, so the rational ratio is ±1, and
    positivity makes it 1. ✓
* **Arithmetic consequences.**
  * At `l|b`, `v_l(J)=−(u/v)v_l(b)∈ℤ` with `(u,v)=1`, which gives `b=b₀^v` and `J=c/b₀^u`.
  * c is coprime to b₀: `|J|_l<1 ⇒ |A₁|_l≤1 ⇒ l∤b`. c is positive because `J(t)>0`. ✓
  * **Primes of c divide a.** By the J↔L swap, `1+L=1−x^{2d}+L(J+1)` is divisible by `x−1`. L is nonconstant, since a
    constant L would be −1 at a root of `x−1`. So L is integral off b, and `v_l(x^{2d})>0`. The alternative strict-disk
    route also works. ✓
  * Hence `(c,s)=1`, because `(a,a−b)=1`. ✓
  * `J≡−1 mod s` holds l-adically at every `l|s`, including l in S, since `J+1=A₁B` with B integral. ✓
  * At `l|b₀`: `c^v/(a−b)^u≡1` and `a−b≡a`, so `c^v≡a^u (mod l)`, as an ordinary congruence mod l (enough for Jacobi). ✓
* **The Jacobi chain.**
  * For odd `l|c`: `(l/s)=(−s/l)` (reciprocity, `s≡3 (4)`), which is `(b/l)` (as `l|a`), which is `(l/b)` (as `b≡1 (4)`). ✓
  * At 2, if `8|a`: `s≡−b (8)`, so `(2/s)=(2/b)`. If `4∥a`: `v₂(c)=2d+v₂(w)` is even. ✓
  * `(b₀/s)=(s/b₀)=(a/b₀)` uses `b₀≡1 (4)`. This is exactly where the root condition enters, and the control replay shows
    it is necessary. ✓
  * `(c/b)=(c/b₀)^v`, and `c^v a^u≡a^{2u}` is a nonzero square mod every `l|b₀`, so the symbol is +1. Against
    `(J/s)=(−1/s)=−1` this is a contradiction. ✓
  * The argument never uses a property of S. ✓
* **Counting.**
  * Off S, `v_l(w)≠0⇒l|a`. Primes with `|v_l(w)|>d v_l(a)≥d` have product at most `B(w)^{1/d}≤H^{1/d}`. ✓
  * Integrality of x, J, L and B off the enlarged set S′, with B handled by the full congruence at `l|a−b`, `l∤a`, where
    `v_l(w)=0` and `x≡1 (mod l^{v_l(a−b)})`. ✓
  * `#S′≪log H` (product `≤H^{A+2}`), so the Rankin count of the common denominators Q is `H^{o(1)}`. ✓
  * The box is `H^{O_d(1)}`. In total `H^{1/d}·H^{o(1)}·H^{ε/3}≤H^ε` for `d>3/ε`. The map `(x,w)↦(x,B,L)` is
    injective. ✓
  * The constants are ineffective (BP); §0 should say so.

### 2.3 §3: the application
* `a=mX/(mX,n)`, so 4|a. `b | n`, `x>1`, `a≤H`. ✓
* S is the set of primes of n.
* Off S:
  * a prime of Z divides X, hence a. ✓
  * For `l|a−b`, l does not divide nX (it would otherwise divide n), so `v_l(R)=v_l(mX−n)=v_l(a−b)`. ✓
* If `4∥a`, then `4∥m` and X is odd. `Z|nX` is odd, so `v₂(w)=0`. ✓
* The root condition is automatic when every prime of n is ≡1 (4). ✓
* The multiplicity is `τ(mX)`. ✓
* **Recovers THROAT Theorem B.**
  * X face: `b=p`.
  * S and Y faces and the case `p|m`: `b=1`, where the contradiction is directly `(J/s)=+1` against −1.
  * SHELTER needs neither THROAT's (6) nor `p∤m`. ✓
* **Payment identity.** `1/X+R/(Z(1+w))+R/(Z(1+1/w))=m/n` ✓, and integrality holds when `B(w)|Z`. ✓
* **Linkage step.** ✓ (as in THROAT §6). `B(w)≤RY·Z` is polynomial when m, X, Y are polynomial in n.

### 2.4 Debate: positivity and smoothness are dispensable
Suppose the leading-coefficient ratio were −1. Then `c^v≡−a^u` at every `l|b₀`, and the final symbol becomes
`(−a^{2u}/b₀)=(−1/b₀)=+1`, again because `b₀≡1 (4)`.

So the real-sign argument is not needed. Without it, the parameter t can be any algebraic preimage: it can be embedded in
`ℂ_l` and all values are the rational point's values. The exclusion then holds at **every** point of a polynomial curve,
not only at smooth points. THROAT's reviewer (OPUSD F2) made the parallel remark.

The proof as written is correct. This only removes a hypothesis the proof does not need. Optional (O1).

### 2.5 Implications for actual packet heights (screen)
* Every conclusion requires `mX`, `B(w)` (equivalently m, X, Y for linked packets) to be at most a **fixed power of n**.
  Packets of unbounded height and single paid words are untouched. The note says so correctly.
* The loss is linear in Y, so waiving exceptions of radical up to `n^η` already gives a trivial power bound. No density
  of "good" words follows.
* **Falsifier screens.**
  * The phrase "poses no difficulty at 8/131 … odd squares" is too loose.
    * 131≡3 (4), so 8/131 is outside the theorem unless 131 divides mX (`b=1`).
    * At `n=q²` with `q≡3 (4)`, the denominators `b=q²` (root q, v=2) and `b=q` are excluded. There the Jacobi step
      **does fail** (control: 4080/4080), not merely remain unproved.
    * 4545 = 3²·5·101 is partly outside the theorem for the same reason.
    * The theorem does cover odd squares of primes ≡1 (4), and composite zeros whose prime factors are all ≡1 (4), but only
      as an upper bound.
    * No conflict with any falsifier, since no lower bound is claimed.

## 3. Required fixes (by location)
* **F1 (§0 STATUS delta).** Replace "prescribed exceptional primes and certain composite inputs" with exact quantifiers, for
  example: "also, CONDITIONAL on BP Cor. 1.4, at every odd n whose prime factors are all ≡1 (4) (more generally whenever
  every root b₀ of `b=n/(mX,n)` is ≡1 (4)), over all `4|m`, `n<mX≤H`, `w≡−1 mod R`, `rad B(w)|Z`, `B(w)≤H`: `≪_ε H^ε`.
  In §1's general form, local conditions are waived on any prescribed set of primes with product `≤H^A`, at cost ×Y for
  further violating primes of radical ≤Y. Upper bound at polynomial height only; ineffective (SHELTER §§1–3)." Make it
  contingent on THROAT §§6–8 being promoted with their fixes.
* **F2 (§0 Label/Review).** Cite the THROAT §§6–8 reviews (`REVIEW_THROAT_OPUSD.md`, `REVIEW_THROAT_OPUSF.md`) and point
  Review to this file. Add "ineffective" to Scope.
* **F3 (§2, "B is therefore nonconstant too").** Give the one-line reason (a constant B is −1, so `J=−x<0`) or delete it,
  since it is unused.
* **F4 (§2, "If |A₁(t)|_l≤1, then |J(t)|_l≤1 by the normalized-log equality").** Say "by contraposition: `|J(t)|_l>1`
  forces the equality, hence `|A₁(t)|_l>1`".
* **F5 (§2, the matching sentence).** State that every root of A₁ lies in an initial disk (`J=−1` there), so the matching
  exhausts both root multisets, and that t lies outside every initial disk because `|J(t)|_l>1`.
* **F6 (§3, last paragraph).** Replace "poses no difficulty at 8/131 …, at odd squares, at composite zeros" with the
  precise coverage of §2.5: 131 and `q²` with `q≡3 (4)` are outside unless `b=1`, and there the argument fails, not just
  the hypothesis.
* **F7 (notation).** Y is used both as the radical budget (§1) and as the packet denominator (§3). A is used both as the
  exponent of S and in `A₁`. The coordinate B clashes with the cost `B(w)`, which is THROAT review F5 again. Rename them,
  e.g. budget E and coordinate G.
* **F8 (credit line).** "Both the THROAT author and I found the real-sign argument": THROAT at `25c551dd9` §7 has only the
  ±1 resultant and no real-sign argument. Either cite the commit that has it or rephrase.

**Optional.**
* **O1.** Note §2.4: given `b₀≡1 (4)`, the leading sign and the smooth-point qualification are unnecessary.
* **O2.** Note that the mod-four root hypothesis is sharp for this argument (the control replay).

## Appendix: replay script (run with `uv run --offline --no-project --with sympy python`)
Part 1 is the Jacobi chain and its control. Part 2 enumerates the curves via `(fg−1)(fh−1)=κf^k+1`. Part 3 evaluates the
structure checks. The source was kept in the scratch directory only. Its logic, in brief:
* For each curve, `A=x−1` with `x=fg`, and `J=κ f^{k+j} g^j` for `j=0,1,2`.
* Check that `(J+1)/A` is exact, and that `|lc(J)^v/lc(A)^u|=1` with `u/v=deg J/deg A` in lowest terms.
* At every `t=p/q` with `|p|≤12`, `1≤q≤5`, `x(t)>0`, `x(t)≠1`, `J(t)≠0`, check:
  * `b` is a perfect v-th power;
  * `den J(t)=b₀^u`;
  * `v_l(J(t)+1)≥v_l(a−b)` for every `l|a−b`;
  * `J^v/A^u ≡ lc-ratio (mod l)` for every `l|b₀`;
  * no point has `x>1` together with `J>0`.
