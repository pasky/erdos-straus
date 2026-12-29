# Hostile cross-lab review of z128 SWAP (Opus)

Target: `notes/z128/SWAP.md` at `6fef52d9a` (87 lines). The diff `c3be36390..6fef52d9a`, restricted to the lane note,
scripts and data, touches only this note. The lane has no scripts or data. Author: Astra. Reviewer: Claude Opus, the other
lab. I made no changes to the work. Inputs read: SWAP; REVERSE §§1–4 and RETUNE §§1–4 at the same commit; REMDESC §1 (the
state equation only).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–4 or in the thin variant. The old guard is correct for
both types at the stated credit cap. The new state pays the whole old price `ℓW` literally, and its debt is below the old
restricted minimum by `p^{ρ/2}`. The fixes are one local inaccuracy (§4, nonsquarefree k), one misleading sentence about
lifts (§1), and some framing: what the "power drop" actually consists of, and the size of the power. **Triage NULL and
STATUS delta none are confirmed.** No ES claim is made, and none is warranted.

## 1. What the theorem really says

* **The old state.** W is chosen first, and it fixes `k₀=(1+4ℓW²)/t` with t a fixed polylog prime. The old state is the
  Type I state `(G,u)=(ℓ,W)` at k₀, with `x₀=ℓZ`. It is a short root at k₀ (`W≈√(tk₀/4ℓ)≪k₀`). By its REMDESC
  equation `4ℓ(Wv₀+te)=1+pt` its primary is t. So it is expensive relative to its own primary and cheap at its secondary
  label k₀. The note says this ("minimizing at [t] … would change the comparison").
* **The new state.** The new level k is the least positive residue of `−p mod 4PW`, `P=ℓB`. It is forced into
  `(K,2K]`, below the old debt scale, by a reciprocal-arc choice of W (§3). The new root is `u=(PW/G)r`.
* **Where the drop comes from.** *Every* state at a level `k<K` with a root has debt at most `r<k/2<K=Yp^{−ρ}`. So
  the inequality "new debt < old minimum" is entirely the scale gap `Y/K=p^ρ`. The real content lies elsewhere: such a
  small k exists with `ℓW | x` and full sign rank, and then `W|d` and `ℓW|Gd` follow by construction. The note never
  claims otherwise. But §0 ("beats by a fixed power of p") and the Theorem read as if the payment *caused* the drop.
* **The size of the power.** It is `p^{ρ/2}` with `ρ=10^{−10}`. ρ cannot be much larger, because the Koksma error
  `Yp^{−10ρ}` must stay below the main term `Yp^{−ρ}/P` and van der Corput saves only about `p^{−1.7·10^{−7}}` (§2.3
  below). The power is genuine but numerically negligible. §0 should state it.
* **Credit mismatch.** The guard is against credits `≤p^c`. The new state has credit `Gd=PW(r,V)≥ℓBW≈p^{.07}`, far above
  that cap. The Scope discloses this ("No guard against larger initial credits"). The method cannot close the gap. A
  guard to credit `p^{.07}` would need Z free of primes up to `p^{.07}`, which the lower sieve at level `p^ρ` cannot
  deliver.

## 2. Line-by-line checks

### 2.1 §1

* **Full payment.** From `4x≡p (mod k)` we get `p+4Gu²≡4Gu(u+v)` and `p(1+4Gu²)≡4Gu(pu+v)`. Since `(k,Gu)=1`, this
  gives the two stated congruences. ✓
* **Compact states, Type II.** We have `4G(x/G+u²)≡p+4Gu²≡0 (mod k)`, so e is an integer and `0≤e<u` by the floor.
  Also `4G(uv₀+ke)=4x=p+k`, and `v₀>u` follows from `Gu²=o(x)`. ✓
* **Compact states, Type I.** `4G(uv₀+te)=4(tx−Gu²)=tp+1`. ✓
* Both were replayed on toy data (§3).

### 2.2 §2: the old guard (priority item; both types)

* **Inputs.** `ℓ≥11`: for the hard classes, `(2/p)=(3/p)=(5/p)=(7/p)=1`. `ℓ≪L²` is Ankeny/Bach rel. GRH.
* **The prime t.** `t≡−1/p (24ℓ)` gives `24ℓ | pt+1`, so `6|M`. It also gives `t≡3 (4)`.
* **The sign `(−ℓ/t)=1`.** By reciprocity, `(ℓ/t)=(−1)^{(ℓ−1)/2}(t/ℓ)`. Also `(t/ℓ)=(−1/ℓ)(p/ℓ)=−(−1)^{(ℓ−1)/2}`.
  So `(ℓ/t)=−1` and `(−ℓ/t)=1`. ✓
* **The prime f.** The characters are Kronecker symbols `(D/·)` with D in `{−1,ℓ,p}` and their products. All are
  nonsquare, hence nonprincipal. Under GRH the error is `≪L⁴log²(pℓL)=O(L⁶)` against a main term of `L⁸/8`. Also
  `(p/f)=−1` excludes 3, 5 and 7, and `f≢t` (mod 4). ✓
* **The class of W.** `M≡1/(4ℓ)` and `W²≡−1/(4ℓ)` mod t, so `t | M+W²`. Writing `W=w+tj`, the residue of
  `M+W²` mod `t²` is linear in j with unit slope `2wt/t`. So exactly one lift is deleted. ✓
* **The identities.** `4ℓZt=pt+1+4ℓW²` gives `x₀=ℓZ`. `k₀≡1·3⁻¹≡3 (4)`. Z is a unit at 2, because `M` is even and W is
  odd. ✓
* **What the roughness does.** Z can be divisible by 3 unless `3∤W`, and that is supplied by W's roughness, not by
  the class mod J. The note's "unit at 2,t,f" is correct as stated.
* **Credit exactly ℓ.** `(W,Z) | (W,M)·(W,t)=1`. ✓
* **The guard itself.** Credit `Gd≤p^c` forces `Gd|ℓ` by the roughness of Z (and `ℓ∤Z`).
  * Type II: `(−pG/f)=(p/f)(G/f)=−1` for G in `{1,ℓ}`. ✓
  * Type I with `G=1`: impossible, since k₀ has a prime factor `≡3 (4)`. ✓
  * Type I with `G=ℓ`: here `d=1`, and `1+4ℓu²≥k₀` gives `u≥W/√t·(1−o(1))` for **every** lift. ✓
* **Both types and all lifts are covered at credit `≤p^c`.** Above that cap, G may pick up primes of Z with
  `(G/f)=−1`, and Type II is then not excluded. This is consistent with the Scope.

### 2.3 §3: the reciprocal arc and the sieve

* **Exponents.** `log H/log N = (0.93+O(ρ)+o(1))/(0.07−O(ρ)) = 13.2857…`, inside `(13.28,13.30)`. ✓
* **The differenced derivative.** The 14th derivative is about `N^{−0.714}`. After 12 differencings with
  `∏a_i≤N^{.12}`, the second derivative lies in `[N^{−.72},N^{−.58}]`, inside the stated `(N^{−.8},N^{−.5})`. ✓
* **The exponential-sum bound.** The second-derivative test gives `≪N^{−1/4}`, so the stated `N^{−.2}` holds. Twelve
  A-process steps with loss `N^{−.01}` give `N^{−.01/2^{12}}`, about `p^{−1.7·10^{−7}}`. That beats `p^{−10ρ}`
  comfortably once the `L` from Erdős–Turán is included. ✓
* **Koksma.** The shift `v_W/b` is constant on each W-progression mod `Ja` because `b|a`. ✓
* **Local densities.** `β_l` has the right form, with `h_l≤3` and `h₃=1` (since `3|M`). At `l|P`, k is a unit
  (`k≡−p`). At the primes of J nothing is lost except the inclusion–exclusion factor `(1−1/t)(1−1/f)`. ✓
* **The remainder.** It is `p^{2ρ}(Yp^{−10ρ}+K/(PY))`, against a main term of `Yp^{−ρ−o(1)}`. ✓
* **The deletion step.** `M≤p^{1+o(1)}` has `O(1/c)` primes above `p^c`. The losses
  `Yp^{−3ρ/2}` and `K/(PJp^c)` are negligible. ✓
* **Not checked.** I did not re-derive the constants of the lower fundamental lemma in dimension ≤4. I accept them at
  careful-sketch level, as standard.

### 2.4 §4: sign span

* **Reciprocity.** `(b/k)=(p/b)` for `b|B`, and `(ℓ/k)=−1`, when `k≡−p (4P)`. I checked both by hand and on toy data
  (378 and 362 cases, no exception).
* **Fix needed.** "Since `(ℓ/k)=−1`, `h≠k`" is valid only for squarefree k: the Jacobi symbol counts multiplicities.
  For nonsquarefree k, `h≤rad k<k` holds automatically, which is the REVERSE §3 wording. The conclusion stands. The
  case is live: 7 of 362 toy levels were nonsquarefree.
* **The two cases.** If `s=h`, all `(b/s)=1`. If `s=k/h`, then `(b/s)=(b/k)=(p/b)`. ✓
* **The count.** Fixed s gives `O(K/(sP))` levels, since `√K/P→∞`. Each admissible class mod 4B contributes a harmonic
  mass of about `2^{1−n}` per dyad. The `+O(φ(B))` per-dyad error is negligible because `B=p^{o(1)}<p^c`. ✓
* **Choice of C₁.** It needs `2^n≥JL^{5+}` with `J≤2t²f≤L^{4H+8+o(1)}` (H the Linnik exponent). That is an absolute
  constant. ✓
* **The new state.** G is squarefree (`ℓ<L³`, so `ℓ∤B`). `d=(PW/G)(r,V)` exactly, and `Gd=PW(r,V)`. ✓
* **Size bounds.** `Gu²+Guk≪(PWk)²=p^{.28+o(1)}`. Then `u<k₀/2`, because `PWk/k₀≈BKt/(4W)≤p^{−ρ+o(1)}`. ✓
* **Distinctness.** W determines k, since `4W>2K`. Fibres of k have size `O_c(1)`, so selecting one W per k gives the
  claimed pairs with both coordinates distinct. ✓

### 2.5 Thin variant

* **Harmonic mass.** The harmonic mass of B is `L^{C₁log(.9e/C₁)+o(1)}=L^{−O(1)}`. ✓
* **The moment bound.** The adapted block bound gives `⌊1/.04⌋=25` large primes and `2·25+1=51` blocks, hence exponent
  102. The `+1` terms are `p^{.04+o(1)}≪K`. ✓
* **Multiplicity.** The multiplicity is `O_c(τ(x))`, and the discard is by the second moment. ✓

## 3. Independent toy replay (algebra only, not asymptotics)

Scripts are in scratch `/tmp/swaprev.NdGACq/`, not committed. Engine: Python with sympy 1.14 via `uv`, `ulimit -v 2 GB`.
The total run time was under 30 s.

* **(A) Exhaustive guard.**
  * Setup: 25 hard primes near `10^{15}` with `ℓ≤60`, and 70 old states with `W∈(10^5,2·10^5]`. W, Z were 60-rough
    and `(W,M)=1`.
  * Search: every G | x₀ (nonsquarefree allowed) and every d with `Gd≤cap=(least prime of Z)−1`, both types and all
    root classes, each with its least coprime lift. That is 1428 root classes.
  * Result: every one is Type I with `G=ℓ` and `d=1`. Type II never occurs. The minimum debt at k₀ was **exactly W**
    in all 70 states, so the guard's `L^{O(1)}` slack is unused there (EVIDENCE only).
  * Negative control: dropping the f-congruence gives 27 Type II root classes over 100 W.
* **(B) New level.**
  * Setup: 10 hard primes near `10^{70}`. W was sampled in the classes mod `2tf` (the `t²` lift was checked
    separately), with `W∈(10^{14},2·10^{14}]` and `K=Y/3`.
  * Toy B: products of 1–2 primes in `[11,41]`, with toy roughness 7.
  * Result: 362 pairs, 7 with nonsquarefree k. The 121 spanning pairs gave 242 states (both T). All 242 satisfy
    `k|T+4Gu²`, `r<k/2`, `W|d`, `ℓW|Gd`, `Gd=PW(r,V)`, debt `<k/2`, and the REMDESC compact state with `0≤e<u<v`.
  * Not reproducible at this scale: `u<k₀/2` held in only 57 of 242 states. This is expected, since the asymptotic
    requires `BKt/W→0` and the toy has `K/W≈1/3`. I checked the claim by hand above.
  * Span failures (241 of 362) reflect the toy's 2–3 primes in P. They do not test the §4 count.

## 4. Required fixes (by location)

1. **§4, first paragraph.** Replace "Since `(ℓ/k)=(p/ℓ)=−1`, we have `h≠k`" with: for squarefree k the ℓ sign forces
   `h≠k`; otherwise `h≤rad k<k`.
2. **§1, the paragraph after the Theorem.** "does not require the old debt to be inserted by a long lift modulo the
   direct level" should name the **old** level k₀. It should add that the new root `u=(PW/G)r≥W>2K≥k` is always a long
   lift at the **new** level, with `u/k` up to `PW/2`. Also state `u<k₀/2` with its one-line reason. Lift caveat.
3. **§0 Result, the Theorem's second bullet and the "In particular" paragraph.**
   * Give the power explicitly: `p^{ρ/2}` with `ρ=10^{−10}`.
   * Say the drop is the scale gap `Y/K`: every state at the new level has debt `<k/2`. The content is that a level
     below the old minimum exists with `ℓW|x`, `W|d` and `ℓW|Gd`.
   * State in §0 that the new credit is `≥ℓBW≈p^{.07}`, far above the guard's cap `p^c` (now only in Scope and Limit).
4. **§0 Label.**
   * Name Ankeny/Bach for `ℓ≪L²` rel. GRH.
   * Say where PNT is used, or drop it. I found no use; the f count needs only the GRH character sum.
   * Mention that the thin variant uses the REVERSE §4 block moment, adapted as stated.
5. **§0 Review.** Update after cross-review, with this file and the coverage pinned in §5.

Optional:
* Under the guard, record the toy observation that the least root at k₀ was W itself (EVIDENCE).
* F3: name where primality is actually used. Jacobi reciprocity and the characters would survive at composites, so the
  real reason for "no application at 4545" is that no solution is predicted.

## 5. Coverage and triage

* **Checked by hand:**
  * §1 algebra, both types.
  * §2 in full: signs, M, the units of Z, and the guard for both types and all lifts.
  * §3: exponents, A-process bookkeeping, Koksma, local densities, remainder and deletion.
  * §4: span, counting, the new-state identities, size bounds and distinctness.
  * The thin variant at careful-sketch level.
* **Not checked:**
  * The constants of the lower fundamental lemma in dimension ≤4.
  * Explicit van der Corput constants.
  * The GRH, Ankeny and Linnik inputs themselves.
  * The REMDESC dictionary beyond the §1 state equation.
  * Lean formalisation (none exists).
  * External priority.
  * Numerical asymptotics.
* **Internal priority.** This combines REVERSE's fixed-ℓ paid factor (`Q=ℓ`, `z=W`) with a new quadratic sieve on W
  that builds a guarded old state. Relative to RETUNE, the guard reaches credit `p^c` rather than `B^{2C₀}=p^{o(1)}`,
  and the carried debt is a whole power-sized W rather than `D≤B`. No conflict with RETUNE §§3–4 or REVERSE §5.
* **Triage.** NULL (positive partial step), STATUS delta none. One move, not an iteration, no graph edge. Reapplying
  it needs a small Type I primary at the new level, as the note's "Limit" states.
