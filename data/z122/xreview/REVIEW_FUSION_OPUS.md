# Hostile cross-model review: z122 FUSION (Opus), at `58784ef77`

Object: `notes/z122/FUSION.md` at `58784ef77`, the only file in `b417d43b5..58784ef77`. The commit has no scripts or data.
Inputs read: PIVOT §§1–2 and §7 (at `9f1643ba5`, the version in the base), REM §1 (the first 80 lines only).
Reviewer: Opus, a different lab from the Astra author.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. The note never asserts ES. Its §1 lemma is
correct, apart from one misstated hypothesis (F1 below), which is harmless here because every letter diagonal is odd. I
re-derived the §2 and §3 size bookkeeping line by line against PIVOT §7 and found it consistent. Triage BARRIER-SCOPED and
STATUS delta none are both right (§4).

## 1. Line-by-line check

**§1 setup.**
* The terminal claim holds: from `ab=4pTV+1` and `b≡−1 (4V)` we get `a≡−1 (4V)`.
* For `E`: `a/(4V)=X−1/(4V)`. All four readings of a terminal send ∞ into `E`, namely `a'/(4V)`, `b'/(4T)`, `a'/(4T)`
  and `b'/(4V)`.
* The conjugation by `diag(1,p/2)` gives rows `(a,pt),(4v,b)`. The Möbius form (1) is exact.
* (3) is conjugation by `[[0,p],[4,0]]`. It sends `[a,t;v,b]↦[b,v;t,a]` and acts on centers as `L↔C`, `U↔S`, keeping
  signs.
* The bracket transpose `[a,t;v,b]↦[a,v;t,b]` equals `D Mᵀ D⁻¹` with `D=diag(1,p)`, so it is an anti-involution. Both
  maps preserve terminality.
* All of this was replayed (§3, R1).

**§1 ping-pong.**
* The induction is correct. If `|y_i+x_{i+1}|>1+r_i/v_i²`, a suffix value within `1/16` of `x_{i+1}` gives a step of size
  `<(r_i/v_i²)/(16(15/16+r_i/v_i²))<1/16`.
* The strong first gap gives a discrepancy that is nonzero and `<1/(16v₁²)`.
* The grid lemma is **true only for `4v∤a`**. The note states it "for an integral a", which is false. Take `v=1, a=4,
  V=3, n=1`: the distance is `1/12<1/8`. For odd `a` the bound holds and is tight: the minimum over `v≤40, V<4000` of
  `8v²·d` is exactly 1, at `v=1,V=2,a=3`. With `V≤2v` it follows from clearing denominators. With `V>2v` the nearest
  admissible grid point is `n−1/(4v)`, at distance `>1/(8v)`, because `n` itself is not on the odd grid.
* Every letter diagonal (`q_i,Q_i`, also after the odd `λ` scaling) is odd, so the conclusion survives. This is fix F1.
* In (1)–(2), `v` silently means *the letter's bottom slot as written*. That slot is `t_i` for the S/C variants and after
  (3). The §2 margins do cover this, because `r/t²≤r` is still `≪` every center by `H^{600}`, but the notation should say
  so (F2).

**Reduction and exact cancellation.** I enumerated the 8 variants per site. Their centers are `(x,y)=(±L,±U),(±U,±L),
(±S,±C),(±C,±S)`. The equation `y_i=−x_{i+1}` holds exactly for the projective inverse (adjugate) pairs 1↔6, 2↔5, 3↔8 and
4↔7, and for no other pair. This needs all absolute centers to be distinct, which §2 provides. The one-letter claim is
correct: the letters are primitive (`gcd(4st−1,2t)=1`), so `c·letter=W` forces `c=±1` and `r=1`.

**§2 separation.**
* The exact identities are `U_{i+1}=4L_i/(λ_{i+1}δ_i)−1/(4v_{i+1})` and `S_{i+1}=λ_{i+1}δ_i C_i/4`. They use that `q_i/v_i`
  and `Q_i` are invariant under PIVOT's `λ` scaling.
* The changed `δ` is `≡1 (4)`: powers of `b≡5 (8)` times `h≡1 (L)`. So `4/δ∈{4,4/5,4/9,…}` and the relative gap is at least
  `1/5`. "Oddness" suffices, but the explicit constant is better (F3).
* I rechecked the band exponents. `L_i/√p∈[H^{−1.25E_i−10}/16, H^{−.75E_i}]`. `U_{i+1}` is at least that times
  `H^{−E_i/5−10}`. `C_i/√p∈[H^{.75E_i−1}, 2H^{1.25E_i+10}]`. `S_{i+1}` is at most that times `H^{E_i/5+10}`.
* All of these lie inside the stated `H^{±.6E_i…±1.7E_i}` bands, which are disjoint because `12>1.7`.
* The unpaired `S_0,U_0` lie in `√p·[H^{−11},H^{11}]`, and `L_J,C_J` are `p^{±σ}`-far.
* The bound `r_j≪√pH^{−8E_j}` follows from `w_{j+1}≤√pH^{−10E_j}` and `λ≤2H^{10}`. It beats the smallest site-`j` center
  `√pH^{−1.7E_j}` by `H^{630}`.
* At `J`, `r_J<4w_J` and `L_J=w_J(1+O(p^{−σ+o(1)}))`. So the only weak strong-gap reading is `|y₁|=L_J`. Under (3) it becomes
  `C_J≍p^{.5+σ}≫r_J`. The weak gaps at `J` keep power margins in every reading: `r_J/v_J²≍p^{.5−3σ}` for `L,U`, and
  `r_J/t_J²≤4w_J` against `S_J,C_J≥p^{.5+o(1)}`.

**§3 joint alphabet.**
* Pins mod 3: `q_J` depends affinely on `q_0` and `u_J` on `u_0` (`J` even). The slopes are units at 3, since `b_i≢3 (8)`
  and `v_i,h_i>3`. So the pins give `3|w_J` and `r_J≡−λ_Jq_J≡−1 (3)` once `h_J≡1 (3)`. Hence `r_J≥2` and there is no
  one-letter payment. No conflict with REM's coprimality uses: `(w_J,q_J)` and `(w_J,r_J)` are prime to 3.
* Counting: `≍.005/θ=H^{110}/200` intervals, and at most `2^{J+1}≤H` sign patterns. So pigeonhole leaves `≥H^{100}`
  chains.
* Each pre-final center is `c·x^{±1}·(1+O(p^{−1/2+o(1)}))`, where the additive `−1`'s and `α,β,γ=p^{o(1)}` are negligible.
  `L_J=w_J(1+O(p^{−σ}))=(5/4+e)x p^{.5−σ}(1+o(θ))`, and `C_JL_J=(p/4)(1+O(p^{−σ+o(1)}))`.
* So same-type centers of different chains differ relatively by `≥θ/1.01−θ/100`. Cross-type pairs within a band keep gap
  `≥|.8·1.01−1|≈.19`.
* The margins needed are `θ·center≫r/slot²`: `H^{−110}` against `H^{−600}` for nonfinal sites, and powers of `p` at `J`.
  Both are satisfied.
* Refined window: on an `x`-interval of length `θ` the progression still has `p^{.5+o(1)}` terms. The normalized
  second-derivative terms are still `≤p^{−.185+o(1)}` through `p^{.13}`, against a window `p^{−σ}θ`. For the final-sign
  variant the per-block twisted bound is unchanged in its scale. I checked only the exponent arithmetic of this
  adaptation and accept it as a sketch at the level of PIVOT §7.

## 2. Challenges and debate

* **What the barrier really is.** The obstruction is *purely metric*: a Schottky/ping-pong configuration. PIVOT §7 makes
  every defect `r_i` tiny against every center, and the centers lie in widely separated bands. It never uses the
  arithmetic of `r` or of `E` beyond the odd grid. The determinant constraint is not even used: `∏r_i` must be a square
  for `c·W`, which by itself kills many words. So the result says nothing about alphabets where `r` is comparable to the
  centers or where centers nearly cancel. Those are exactly the letters that an *actual second factorization* (B2) would
  have to supply. The root cause is therefore the same as the REM/PIVOT reset line: the alphabet is closed under no
  arithmetic move. Merge it there and do not open a new barrier (§4).
* **Asymptotic vacuity.** The construction needs `H^{E_0}=H^{100}` inside `p^{o(1)}`. Like PIVOT §7, it is numerically
  vacuous at testable `p`. Say so in Scope (F5).
* **Small-instance falsifier.** At the PIVOT §7 CERTIFIED instance `p=7905269689` (3 sites, 24 letters) the asymptotic
  hypotheses fail: `r_0=21545>L_0`. Even so, (2) at some reading certifies 544 of the 552 reduced length-2 words and 12656
  of the 12696 length-3 words. An exhaustive exact search of all 7,021,440 reduced words of length 1–5 finds **no**
  terminal up to scalar. This is consistent with the note; it is not part of its claim.
* **Is "two-ended" / "fusion" more than closure?** Yes. `P=cQ` reduces to `Q⁻¹P=c'W` in the same alphabet. With inverses,
  transposes and reversal included, the claim is maximally closed within the alphabet. No overclaim.

## 3. Independent replay (R1–R4)

The scripts are in `/tmp/fusrev` and were not committed, per the instructions. Each run used `ulimit -v 2000000`, `timeout`
and `uv run --offline --no-project python`, one process at a time, with peak memory under 100 MB.
* **R1, algebra.** 2000 random exact-rational instances of the Möbius form (1), the `diag(1,p/2)` conjugation and (3).
  500 instances of the transpose anti-involution. All pass.
* **R2, grid lemma.** Exhaustive over `v≤40, V<4000, n≤3`. For odd `a` the minimum of `8v²d` is 1. For even `a` the
  counterexample `(v,V,n,a)=(1,3,1,4)` appears (F1).
* **R3, ping-pong.** 20000 random alphabets of positive row atoms near determinant, at `p∈{409,577,2521,3361,5569}`, with
  all 8 variants. Of the random words of length 2–4, 95268 satisfy (2). None violates `0<|word(∞)−x₁|<1/(16v₁²)`, and none
  is a terminal. 7 terminal products did occur, all among words that fail (2).
* **R4, PIVOT §7 instance.** The site identities `qu−pt=w`, `4vw−q=r` and `qQ−4ptv=r` hold. The inverse table is complete
  and there are no one-letter terminals. The exhaustive search through length 5 and the reading coverage are as in §2.

**Not checked:**
* PIVOT §7's own inputs: activation, the GRH prime count, the UNWIND §12.2 twist, and the existence of the `α,β,γ`
  sizes. These are taken as cited and were reviewed in z121.
* The F1-screen sentence citing REM §1 (the sign of the unit-determinant target).
* Priority and literature.
* The note defines no finite certificate, so there is nothing else to replay.

## 4. Required fixes, triage

* **F1 (§1, grid sentence).** Replace "for an integral a" with "for odd a (all letter diagonals are odd)". Also note that
  the statement fails for `4v|a`.
* **F2 (§1, after (1)).** State that `v` in (1)–(2) and in `1/(16v₁²)` denotes the bottom slot of the letter as written,
  which is `t_i` for the S/C variants and after (3).
* **F3 (§2, Check).** Say that the changed `δ` is `≡1 (4)`, so `|4/δ−1|≥1/5`, and give the separation constant (≈.19 in
  §3 after the factor 1.01).
* **F4 (§0, Label/Review).**
  * Split the label: §1 PROVED (elementary, unconditional); §2 PROVED rel. PIVOT §7; §3 the same, with the refined-window
    discrepancy as an exponent-level adaptation.
  * Set Review to this file.
* **F5 (§0, Scope).**
  * Add that the result is asymptotic and numerically vacuous at testable `p`.
  * Add that it is a metric (ping-pong) obstruction, using no arithmetic of `r`, so it says nothing about letters with `r`
    comparable to the centers.
  * Optionally cite R4: no terminal through length 5 at the CERTIFIED instance.

**Triage.** BARRIER-SCOPED, agreed. Make it one FRONTIER §6 clause merged into the existing REM/PIVOT reset line (same root
cause: no in-alphabet arithmetic second factorization, i.e. B2), plus a WAVES line. STATUS delta: none, agreed.
