# Cross-lab hostile review: z126 MIX (`notes/z126/MIX.md` at `3e886e40e`)

Reviewer: Claude Opus (side agent z126-rmix). Author: Astra. Scope: the whole note (§§0–10), read via
`git show 3e886e40e:notes/z126/MIX.md`. The diff `c284767f2..3e886e40e` contains only that note (no scripts or data).

**Verdict: ACCEPT-WITH-FIXES**, with the **Theorem on HOLD (assertions 3 and 5)** until one proof step is repaired.
The §2 Proposition (small-price law) is correct and sharp, and assertions 1–2 check out at hand level. But §8's
first static consequence `N | B(A+B)` in (18) is **false as a deduction**. §9.1 row one uses it, and a replay finds
425 explicit counterexamples to that step (below). The gap looks repairable but is not repaired in the note. No
CLAIMED proof of ES. The scope and triage (METHOD-CX / BARRIER-SCOPED, STATUS delta none) are appropriate.

## 1. What was checked and how

### 1.1 Hand checks (line by line)
* **§1.** Remainders `j/(pX_j)`, `j/(pS_j)`, `j/Y_j` after `X_j`, `pS_j`, `pY_j`; the XY ↔ (2) translation
  (`kc−1=4bx`, `H=bx`, `X_c=bt`); (3); `q=4at−1`, `qx=pt+y`. `y|(p²+q)/4` agrees with WILD (2) (`4dy=p²+q`). Derived
  `χ(q)=−1` from `t|(q+1)/4`, `y|p²+q` and reciprocity with `q≡3 (4)`. ✓
* **§2 Proposition.**
  * (6) and its reversal: `kY_c−X_k=pH` and `Y_c=cX_k−H`. The debts are `α,β` (reduction uses `(c,H)=1`). ✓
  * Local proof of (5): `kX_c=Y_k+H` (verified), `a+b≥h`, at most one debt exponent is nonzero, and
    `Y_k=pX_k−P₂` gives the exponent `(h−2m)₊`. ✓
  * `χ(H)=(H/k)=(−1/k)=−1`, including l=2. Hard classes are `≡1 (8)`, so `2|X_k` forces `k≡7 (8)`. ✓
  * Sign split. Primes of `p−1` are positive. A negative prime of `p+1` is `≡3 (4)`, i.e. ★. ✓
  * Price bound `H≥q₀·B(p)`. ✓
  * Absolute cutoffs. `2^5, 3^3, 5^3` (and `7^3` in class 1) are ≥7 (≥11), and `q₀≥11` in every hard class; I
    checked the residues of 2, 3, 5, 7 for all six classes. ✓
* **§3 assertion 1 / §4.**
  * `c≡7 (16)`; the small part of `S_k` is exactly 3 and that of `S_c` exactly 2. `3∤S_c` is automatic because
    `c≡−1 (3)` iff `3|rs`.
  * `χ(r)=+1` and `χ(s)=(−k/s)=(s/k)=−(r/k)=−(−k/r)=−1`. ✓
  * (8) gives `s|X_k`, `s|Y_c`, `r|X_c`, `r|Y_k`. `r∤X_k` because `X_k≡−15/16 (r)` and r≥7. `H=rs` and
    `(α,β)=(r,s)`, with the split unique. ✓
  * `B(p)=r`. `1/4≢±1 (r)` for r≥7. No prime ≡3 (4) below `T₀` divides `p+1`, because p is a square there. ✓
  * The r=7 class `121 (840)` (p≡2 (7)). ✓
  * The forcing `s_i|H` uses the negative debt; this still holds when α=1. Endpoints `≡k,c (4s)`. Any other lift
    raises H by `≥sk>Lr·2U`. The launches (4) from `s_i` are k and c. ✓
* **§5 (sample).** (10): `R≡pw/λ`, `T≡w/μ (mod j)`, so the T-residue is independent of p and the zero-exponent
  equations need the structural checks given. I checked the large-label lemma for (12).
* **§6.** The square-label endpoint identity forces `{a,b}={k,c}`. For the "q as an XY endpoint" case I checked
  `(fd−p)q=p²+pd+f+1`, `e=O_H(1)` and both branches (`f=p(k+c−d)`; `e/(4H)=1+1/f=f+1`). ✓
* **§8.**
  * The static bullet is correct up to `v=N, v′=B` (AM–GM in the identity), i.e. `D=NS_l/B`, `D′=BS_l/N`, hence
    `N|BS_l` and `B|NS_l`.
  * **The step to (18) is not.** See §2.
  * (19) is verified: `v=(4db²+1)/l`, `4deb=p+v`, `4db(Bve−Ab)=Bv²−Nv+A`.
* **§9.**
  * (20) is verified, including even m (`4m|p+j` directly).
  * Both table rows are verified: `Y_l=m(nl−u)` and `X_l=m(n+u)/j`, with the affine forms.
  * (21) is verified from assertion 2: the p-slot `p²um` on X and `um` on Y.
  * The row-one quadratic factors as `(v−j)(uv−n)`. The row-two root identity is `n(v−j)=uv(jv−1)`.
  * The first §9.3 identity `p=(4dae−1)l−4da²` and its congruence mod m. ✓
  * The §9.1 small-m count `P/M₁+M₁`. ✓
* **§10.** `f≡j (4d)` from (20) and (25). ✓

### 1.2 Replays
These are throw-away scripts in a `mktemp -d` scratch; `uv` with sympy, `ulimit -v 2 GB`, one process each, under 25 s.

1. **(2)–(5) and the price test at actual primes.** All 53 hard primes `p<20000` (classes `1,121,169,289,361,529 mod
   840`). All XY records `x|X_k, y|Y_k, x+y≡0 (k)` with `k<3p` and c unrestricted: 2847 distinct edges.
   * Zero failures of the identity `q(kc−1)=p²+p(k+c)+1` or of `χ(q)=−1`.
   * Zero failures of `gcd(α,β)=1`, `αβ=H/gcd(H,P₂²)` or `χ(H)=−1`.
   * Zero failures of "exactly one negative" at ★-free primes.
   * Zero unpaid edges with `H<B(p)q₀` (also none at ★ primes).
   * **Equality occurs naturally:** at p = 1801, 4561, 12889 and 15649 the cheapest unpaid edge is
     `(k,c)=(3,103)`, `H=77=7·11=B(p)q₀`, with `(α,β)=(7,11)` or `(11,7)`. So the Proposition is sharp even without
     the construction.
2. **The §8/(18) deduction on row one of §9.** Primes `p≡1 (8)`, `p<40000`, labels `j≤59`, cofactors `n|X_j` with
   `n≤20`, `m=X_j/n`, first lift u, `l=(4um+1)/j`, and `A=jn, B=u, N=n+ju`. Of 53,771 launches, 1216 have a static
   hit of exactly the `v=N, v′=B` form, and **425 of these have `N∤B(A+B)`**. They also fail `N|u²(j²−1)` and
   `N|n²(j²−1)`, the conditions (22) is designed to exclude. **None of the 425 has `p≡1 (mod N)`.**

## 2. Main finding: §8 first bullet, and its use in §9.1 row one (REQUIRED FIX)

From `N|B(l+1)` and (17), multiplying by A gives `N | B(Al+A) = B(Bp+N+A)`, i.e. **`N | B(Bp+A)`**, not
`N|B(A+B)`. The two agree only when `p≡1` modulo `N/(N,B)`. The companion `B|N(A+N)` is correct, because
`Bp≡0 (mod B)`.

**Explicit counterexample to the step.** p=409 (prime, ≡1 mod 8), j=7.
* `X_7=104`; take n=1 and m=104.
* (20): `u=2`, since `4·2·104+1=833=7·119`, so l=119. Then `A=7, B=2, N=15`.
* `S_l=30`, `D=NS_l/B=225`, `D′=4` and `DD′=900=S_l²`.
* `4D+p=1309=11·119`, so `pS_l` is hit with `v=N, v′=B`.
* But `15∤B(A+B)=18`, `15∤u²(j²−1)=192` and `15∤n²(j²−1)=48`.

The same holds at p=1249, 2089 (j=7), 1481 (j=11) and 3697 (j=15), all with n=1. The general mechanism: with n
bounded, the hit condition `N|uS_l` with `l=(u(p+j)/n+1)/j` is one congruence for p mod `N` (with
`gcd(N,nj)=1`). It reduces to (22) only when `p≡1 (mod N)`. Then `l≡−1/j² (mod N)`, and the chain
`N|u(j²−1) ⇒ N|n²(j²−1)` is right.

**Consequences.** §9.1 row one ("The first of (18) forces `N|u²(j²−1)` so n is bounded … contrary to (22)") is
unproved in two ways:
* **(a) Bounded n.** This covers n=1 (m the whole `X_k` or `X_c`) and n=s at k or n=r at c, i.e. the cofactors
  `X_k/s` and `X_c/r` of (7). Here (22) excludes the wrong set of classes. The note imposes no condition on p mod
  N = n+ju. Such N are fixed (`≤m₀S_j+Lj²<T₀`). At primes of N in `(B_*,T₀]`, p is only "a square avoiding zeros",
  so the bad class is not excluded. At r and the s's, p is pinned (`1/4`, `−k`), and at primes ≤B_* p is forced
  ≡1.
* **(b) Growing n.** The step was also used to *bound* n. For `z≤n≪P^.01` an extra count is needed. The valid
  relation `N|u(l+1)` is a congruence on m modulo `N≍n`. Counting as in row two, `O(P/n²+1)` per n, summed from z,
  should give the power saving.

So **assertion 5 for row-one (X-source) divisors, and assertion 3 for `X_k/s`, `X_c/r`,** rest on an unproved step.
Assertions 1, 2, 4 and 6 and the row-two (Y-source) parts do not use it. §9.3's "N|A+B … excluded exactly as in §9.1
by (22)" is derived independently (from an equality) and is fine.

**Required repair (F1).**
* Replace the first relation of (18) by `N|B(Bp+A)`.
* In §9.1 row one, handle n≥z by the congruence count in (b).
* For the finitely many bounded n|m₀S_j and u<Lj, add a §5 fixed exclusion: p avoids the class mod N that gives
  `N|uS_l, u|NS_l`. Then prove that this exclusion is compatible with the pins:
  * if N has a prime factor in `(B_*,T₀]` (other than the s's) where the condition is non-trivial, avoiding one
    class there suffices;
  * if all primes of N are ≤B_* (excluding r), then p≡1 (mod N), and (22) as written suffices;
  * the mixed cases with r or an s dividing N (possible at j=c, where `c²≫s`) need an explicit check against
    `p≡1/4 (r)` and `p≡−k (s)`.
* Until this is done, label the Theorem's assertions 3 and 5 as not yet PROVED (e.g. "PROVED for assertions 1, 2,
  4, 6; 3 and 5 proof gap §9.1, see review").

## 3. Further fixes and challenges

* **F2 (label, §0).** "PROVED" covers a ~250-line analytic construction whose sieve inputs (14)–(16) and the §§9–10
  counts are given at sketch density. Many "divisor-many", "saves a power" and "constants may depend on" steps are
  not checkable at the level written. Sharpen the label to "PROVED (§§1–2, elementary); Theorem: proof at sketch
  level, internal". At minimum, add the F1 gap note and "cross-review owed on §§7–10 sieve bookkeeping".
* **F3 (§2 wording).** "Every edge (2) with `H<B(p)q₀` pays ES" should say that this assumes there is no ★ from
  p+1. If there is one, ES holds by ★, but the edge itself is not shown to pay. My replay found no ★-prime
  counterexample below 20000, but the proof does not cover that case.
* **F4 (§3 assertion 1).** Add the one-line remark that the forcing `s_i|H` also covers edges with α=1 or β=1 (the
  unique negative debt), so "entire list" includes paid edges. This is true, but it is left implicit.
* **F5 (§4).** Make "`k_i<c_i<U`" quantitative: `c≈4rs/k` needs `K>4r` for `c<4s` and `U≫K²/r` for `k<c`. Both are
  implied by the ordering of choices but are not stated.
* **F6 (§9.1).** The sentence "the first of (18) forces … so n is bounded" should say which n-range is in play; the
  present text silently mixes bounded and `≪P^.01` n.
* **Challenge (not a required fix).** The construction pins p≡1 deep at every prime ≤B_* and at many more. The
  equality instances found above (p=1801, …, `H=77`) show that the global-minimum isolation is not exotic. A small
  numerical companion, checking assertion 2 at those primes (whether the (3,103) triple is an isolated component), would
  make the METHOD-CX far more convincing than the asymptotic existence alone. I did not run this.

## 4. Screens, scope, triage

* F1–F4 screen table: adequate. The F1 claim (a square p cannot give the incidence) follows from `χ(H)=−1`.
* Scope: correctly limited to the WILD XY minimum as a selection rule; no ES or eventual-ES claim.
* **Triage METHOD-CX / BARRIER-SCOPED: agreed.** One FRONTIER §6 line (merge with the MINIMUM/ESCAPE global-minimum
  dead ends). STATUS delta none: agreed. Not a HEADLINE, so no priority check is needed.

## 5. Not checked

* The sieve lemmas (14)–(16) beyond plausibility: the fundamental-lemma level, the B–V weights and the uniformity
  of the (15) constant in M.
* The §7 private-band count.
* §9.2 row one beyond the identities (24); §9.2 row two; the §9.3 range split (23).
* §9.4 beyond the root identity, including the quadratic-ideal/unit count.
* §10 beyond `f≡j (4d)`.
* The static-mix bound "<p" in §1; the §6 tests at S_q and Y_q ((13)); the §5 r-only and (9)-list case analysis
  beyond the k,c mixed-edge paragraph.
* Assertions 4 and 6 in full.
* No replay of the construction itself: it is asymptotic, with parameters far beyond computation. No priority
  search. No Lean.
