# Hostile review (Opus, B) — z133 `notes/z133/BYPASS.md` §§6–8 at `aab78687d`

Reviewer: Claude (Opus), independent of the Astra author. Object: `git show aab78687d:notes/z133/BYPASS.md`; diff
`6b0d72e65..aab78687d` touches only that note (+134/−2: new §0 Result/Label/Triage/STATUS delta for §§6–8, new §§6–8).
No scripts or data were added by the commit. Focus as requested: §6 (multiscale minorant), §§7–8 and the interface with
z111 STEER / z79 WILD_ES §§8–9, z110 FREE §1.

**Verdict: ACCEPT-WITH-FIXES** for §§6–8 as PROVED relative to the stated inputs. All required fixes are about form, labels or one
constant. None changes a theorem. **Triage: RECORD (minor, repository-only joint prescription)**, cross-review owed from a
second reviewer before promotion (AGENTS §3). The STATUS change should be one clause merged into the existing §1D seven-chart/HJ
row, not a new item. This is not a CLAIMED proof of anything about ES. ES itself is untouched.

## 1. What is actually new, quantitatively

Old route: z79 §9.2 / STEER §4 energy, with level `log D ≪ L_max(L_max+S)`. For the union of ET atoms (periods `<f`, mass
`L³`) and HJ atoms D,P (periods `<g²`, mass `M²`) this gives `L_max=2M` and `log p ≍ M L³ + M³`. With `M=L^θ`, that is
`κ<1/max(3+θ,3θ)` and `λ<θ/max(3+θ,3θ)`. So **jointly** the old route reaches only the curve through `(κ,λ)=(1/4,1/4)` (θ=1)
and `(2/9,1/3)` (θ=3/2). At θ=4/3 the budget is `L^{13/3}`, as the note says. §6 replaces the cross term `L_max·S` by
`W=Σ x_E l_E ≤ L·S_ET + 2M·S_HJ`. Each family then pays only its own log period, and the joint corner `(1/4,1/3)` is reached.
Neither power improves separately; the note says so correctly.

The obvious shortcut does not work. A product `B₁B₂` of two separate minorants is not a minorant, because both factors can be
negative. So §6 is genuinely needed, and the gain is real but modest.

Consistency with the method ceiling (OMEGA14 Thm 4.5 / Cor 4.6, `log D ≫ L⁴/log L` for ET): that ceiling comes from ET's own
big coordinates at scale `f^{0.6}`, charged at `L` per level unit. §6 restricted to ET gives `W≈L·S≈L⁴`, so there is no
conflict. §6 matches the ceiling's structure, "information times its own log conductor".

## 2. §6 Lemma: line-by-line

* **Local lemma and deletion.** With `x_E=β^{s_E}Pr(E)`, incident weight `≤ρ=(3/4)logβ` and `x≤1/4`, we have
  `∏(1−x)^{−1}≤exp(4ρs_E/3)=β^{s_E}`. So `Pr(E | any subfamily avoided)≤x_E`. Deleting weight S multiplies avoidance by
  at most `e^{4S/3}`, using `−log(1−x)≤x/(1−x)≤4x/3`. ✓.
* **Energy ≤ matching expectation.** OMEGA11 Lemma 1.1 (filtration, general `i₀`) gives `G′ ≤ E_x Q_μ(Ĥ(x))`. OMEGA10
  Thm 3.4 gives `Q_μ(𝓗) ≤ ∏_{E∈𝓜}(w_E−1)` for every matching, pointwise in x, so the matching may depend on z. ✓.
  The hypothesis `w_E≤2` for all earlier edges requires `l_E≤l_A`, and the **nondecreasing order** supplies exactly that.
  The edge bound `λ^{i₀+1}λ^{2(v−i₀−1)}≤λ^{2v}`, with `λ_q^{v_q}≤√2`, gives `w_E≤2^{l_E/l}`. ✓.
  Convexity gives `2^x−1≤x` on [0,1], hence `w_E−1≤l_E/l`. ✓.
* **The new probabilistic step (key to (7)).** Fix a deterministic greedy rule for a maximal matching 𝒟(z) of true
  earlier events that avoid A's primes. Then `{𝒟(z)=𝒟} ⊆ {all of 𝒟 hold} ∩ {all earlier events prime-disjoint from 𝒟∪A
  fail}`. Both events are independent of the A-conditioning and of each other. The exterior avoidance is a sub-family
  avoidance, and the deleted weight is at most:
  * `x_A + Σ_later x ≤ W/l` (ordering);
  * plus `ρ(s_A+Σ_𝒟 s_E)`.

  The probability is therefore `≤ δ e^{4W/(3l)} β^{s_A+Σs_E}`. Summing `∏_𝒟 Pr(E)β^{s_E}(w_E−1)` over **all** subsets is at
  most `∏(1+x_E l_E/l) ≤ e^{W/l}`. So (7) holds with explicit `C=7/3`. ✓. The δ factor survives on the right-hand side, and
  this is the whole point: in z79 §9.2 the truncation error is absolute and must be `≤δ/(100n²)`, which costs `L·log(1/δ)≈L·S`.
* **Truncation.** The tail is at most `2^{−τ/(2l)}·δβ^{s_A}e^{CW/l}`. Multiplying by `Pr(A)` and using `Pr(A)β^{s_A}=x_A≤1/4`
  shows that `τ ≥ (2/ln2)(CW + l(3ln(N+1)+ln25))` suffices. With `l≤L` this is `τ=C′(W+L log(2N+2))`. ✓ The constants are
  absolute.
* **BRW / ordered squares (re-derived).**
  * `B≤F`: with no true event, `B=1`; otherwise the first true term is 1.
  * Mean: on `F=0`, for `i>i₀` we have `1−Σ_{j<i}I_ju_j = −Σ_{j<i}I_j(u_j−F^{(j)})`. Cauchy then gives
    `E(F−B)≤N²Σ_j Pr(E_j)E[(u_j−F^{(j)})²|E_j] ≤ N³·.01δ/(N+1)³`. ✓
  * `E|B|≤EB+2E(F−B)≤1.03EB`. ✓
  * Level `3L+2τ`. ✓
* **Replay (EVIDENCE).** I ran an exact digit-level Efron–Stein check of the intermediate inequality "(7) LHS ≤
  `E_{z|A}∏_{𝒟(z)}(w_E−1)`". Setup: greedy matching excluding A's primes, events sorted by log period, absolute-index weights
  with first-free-digit increment, primes {2,3,5} with 2 digits each, 2–6 random prefix events. Result: 300 systems, 0
  violations, max ratio 1.0 (equality is attained). The full (7) with the LLL hypotheses was not machine-tested; tiny systems
  violate the load hypothesis. It was hand-checked as above.

**§6 verdict: valid.** It is PROVED relative to OMEGA10 Lemma 3.1 and Thm 3.4, OMEGA11 Lemma 1.1, the BRW/H4 Lemma 5
expression, and the β-weighted local lemma. The §0 label must name these inputs (fix R2).

## 3. §7 encodings and pins: checked

* **ET pin.** For II2 with `a=2, c=3, d=(f+1)/24`, `f=24d−1` and `p≡−16d≡−2/3 (f)`. The identity is
  `4aBcd=(f+1)B=3p+2+B` ⇒ `4/p=1/(aBd)+1/(pacd)+1/(pBcd)`. ✓
* **HJ pin.** With `u=2, t=(g+1)/2, v=(p+2)/g`: `tuv−u−v=p` and `v−1/(t−1/2)=p/g`. The sign is `(g/p)=(−2/g)=−1` at
  `g≡7 (8)`. ✓ Then `J≤A_min≤g`, and `J≥g` gives both equalities. ✓
* **D/P lists with separate cutoffs** (`n<g`; `x,y<g`). These are exactly FREE §1's case analysis:
  * V=1, length 2 gives D with `u=1`; length 3 gives D with `u|U+1`.
  * U=1 follows by inversion.
  * Both coordinates >1 with `UV<g²<p` means a sole interior record, which is P.
  * The sign is `χ(UV)=(p/UV)` at `p≡1 (8)`.

  No tested period is divisible by g. ✓ **Replay:** I compared brute force (all coprime `U,V<g`, actual Legendre symbol, actual
  ceiling-HJ length) with the D/P encoding. Sample: 400 random primes `p≡1 (8)` with `2g²<p<10⁶`, `g∈{11,…,31}`. Result: 0
  mismatches. Only 25 cases were brute-false, so the negative side is thinly sampled.
* **f-multiples of D and P.**
  * D: `u≡(f+2)/3`, `w=(n+1)/u≡(f+3)/2 (f)`. Both are `≫f`, so the harmonic mass is `≪(M/f)²`.
  * P: `x≡0`, `y≡2/3 (f)`.

  So the forced candidates sit at height `~f²/6` with a free cofactor, and their total probability is `~M²/f`. ✓ After the
  (f−1) envelope and Hölder with `a=1/4` this is `M^{O(1)}f^{−1/2}=o(ρ²)`. ✓
* **Finite illustration (independent replay).** At `p=5806081`:
  * p is prime, `≡1 (840)`, `3p+2≡0 (23)`, `p+2≡0 (31)`.
  * Direct seven-row enumeration (all parameters, period ≤23) finds only the II2 witness `(2,3,1)` at period 23. So
    `H_ES=23`.
  * Brute force over coprime `U,V<40`: least height 31 (`a=31`, word `[187293,16,2]`). Next is 39. So `J=A_min=31`. ✓

## 4. §8 transfer: checked against STEER §§2–4

* **Path law (11).** This is STEER (3) with `R_q=8`. BLIND applies to the union because every retained D/P atom has Jacobi −1
  at its odd part, so it contains no unit square, and because (10) holds. ✓
* **Scales.** `Y=M^K>R` and `Y≤L^{2K}<f` because `M≤L²`. ✓ With `β=1+1/log M`, the coefficients of the primes above Y are
  `1+O(1/log M)`, and these cost O(1) on the ET range since `log L<log M`. ✓
* **Budgets.**
  * `W ≤ L·S_ET+2M·S_HJ ≪ L^{4+σ}+M^{3+σ}`. This uses the per-family maximum log period; the `(1+log n_Y)` weight in (12)
    is used only for the digit-fixing charge.
  * `L_max log N ≪ M·M`, with N polynomial in f and g.
  * `log Q ≪ R+ρ^{−1}(L^{3+σ}+M^{2+σ})`. ✓
* **Endpoints.** f and g exceed R, so they do not conflict with the sign prescriptions. ✓ `r₀>e^R>g²` gives `p>2g²` and
  `log p≍R`. ✓
* **Clean-scale subsequence.** `L∼(c₀log U)^{1/(4+η)}` and `M∼(c₀log U)^{1/(3+η)}`. Then `L<M≤L²` and `Z≤U`, with
  `X=U^A` and `log p≍log U≍R`. This gives `κ<1/(4+η)` and `λ<1/(3+η)` with no (G). ✓ This is inherited from STEER §4's
  log-free-density route, which I did not re-derive.
* **(G) route.** The conductors of real characters dividing `Q′` (including the pins at f and g) have relative coefficient ±1.
  Otherwise there is a free odd first digit and the bound is `(.01+ρ/(1−ρ))/.99<1/4`. This is identical to STEER. ✓

## 5. Required fixes (by location)

* **R1 (§7 Theorem display).** The every-pair statement is (G)-conditional, but the display reads unconditionally and the
  qualification only follows two sentences later. Put "Relative to (G) and Page–Landau:" in front of "For any sufficiently
  large primes…". Keep the unconditional subsequence clause separate.
* **R2 (§0 Label, §§6–8).** Replace "internal finite energy and local lemma inputs specified there" with the actual list:
  * OMEGA10 Lemma 3.1 and Thm 3.4;
  * OMEGA11 Lemma 1.1;
  * H4_NOT_POLYLOG Lemma 5 (ordered squares);
  * the β-weighted LLL (OMEGA13 Lemma 1.1 / z79 §9.2).
* **R3 (§0 Review).** "Review: none" must cite the cross-model reviews. The STATUS delta should say "cross-review owed"
  until a second review lands.
* **R4 (§8 "Choosing", load threshold).** As written, "f-part at most ρ/2, and all loads above Y bounded by ρ" lets the
  total load at a prime `q>Y` reach `3ρ/2`, because f-multiple atoms also load q. Ask Markov and (13) for **f-free loads
  `≤ρ/2`** above Y. Use "total load `>ρ`" as the digit-fixing trigger, counting f-multiples. This is only a constant.
* **R5 (§0 STATUS delta).** Merge the delta as one clause into the existing §1D row (it is at 5 lines; the cap is 6). Phrase
  the clause as "jointly, at the same primes", and state the old joint frontier (`(1/4,1/4)` or `(2/9,1/3)`) so that a reader
  sees the gain is the corner, not either exponent.

## 6. Recommended (non-blocking)

* **Note split.** §§6–8 have nothing to do with BYPASS's two-square theme (§§1–5). Split them into their own note (e.g.
  `notes/z133/MULTISCALE.md`), or at least title §6 as a standalone lemma. This matters for pointer hygiene (one note per
  task).
* **Notation collisions.**
  * D: §6 uses it for the level, §7 for the list name.
  * L: §6 uses it for the maximal log period, §7–8 for `log f`.
  * J: §§1–5 use it as an alphabet parameter, §7 as the height.
  * β is the LLL base, while β₁ is the exceptional zero.
  * f is the prime in §7 but also a chart variable in z78.
* **Explicit constants.** Write `C=7/3` in (7). Justify `log(2N+2)≪M` by the trivial count `N≤f^{O(1)}+g³` rather than
  "by (10)".
* **Scope of the z79 question.** "Answers the two-size question" covers only the ordering `f<g` with `L<M≤L²`. Say so in §7's
  Significance; the opposite ordering (HJ smaller) is not addressed. (§0 already says "in this range".)
* **FRONTIER.** A one-line §6 (or §3 method) note may be worth adding: "ordered-square minorant level = Σ mass × own log
  period + L_max log N (z133 BYPASS §6)". This is reusable for any multi-family avoidance.

## 7. Coverage: what was not checked

* §§1–5 (BARRIER-SCOPED): skimmed only, not audited. This includes §3's harmonic moments and §4's distortion.
* (10)'s ET inputs (z78 §6.2, ET Prop 1.4, twisted root mean), BLIND §§2–3, and STEER §4's log-free-density transfer are
  taken as previously reviewed. I read STEER in full but did not re-derive it.
* (13): not re-derived term by term. I accepted it as the STEER (5) analogue, with `ω(n)≪M` and the moments of (10).
* No external literature or priority search.
* Scratch scripts were run under ulimit 1 GB with timeout 45 s, one process each, in a mktemp directory: the seven-row and
  J brute force, the D/P-vs-brute comparison, and the Efron–Stein matching check. They are not committed.
