# REVIEW_BYPASS_OPUSB — hostile cross-lab review of `notes/z126/BYPASS.md` §§4–7

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `git show 6c2e0db8c:notes/z126/BYPASS.md`
(the diff `c284767f2..6c2e0db8c` adds only that note; **no scripts or data were committed**). Focus: §§4–7, especially
the §4 lock theorem, the §5 diagonal/divisor tests and the §6 Assing–Blomer–Li application. §§1–3 (the complement) are
reviewed elsewhere; I used only §1 (2)–(3) and §2 (4)–(5) as inputs, and I spot-checked them numerically (below).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. No flaw found that changes a theorem. Every §§4–7 deduction I
checked line by line holds under the stated hypotheses, and the §5.2 table replays exactly. The fixes are about
replayability, citing the exact ABL statement, and glosses in §4 (where an inherited fact is used silently, or a lemma
proved for global minima is applied to arbitrary returns). **Triage METHOD-CX / BARRIER-SCOPED, STATUS delta none:
agreed.** The scope (method counterexample at primes whose global and symmetric odd minima are 1) is stated honestly
in §0 and §6.

## 1. What I replayed (scratch `mktemp -d`, `uv run --offline --no-project`, each run <90 s, one process, <100 MB)

| item | check | result |
|---|---|---|
| P of (9) / EXIT §3 shape | `D F = J G J D` for `(u,1,…,1,w)` and its reverse, several `(R,λ,a)`; diagonals `|F₂₂|=q=1+2RU`, `|F₁₁|=Q=1+2RV`, `qQ=1+4R²p` | all true |
| (11) | `E_ij=1+iU+jV−ijλ` against TILT (1) on the full `(2R+1)²` grid, R=3,5,7 | all true |
| outside identity behind (3) | `A₁A₂=p` for both extra-digit choices (P, P·P, §5.2 pairs) | true |
| (5) both directions | exhaustive break-free pairs with `h,k∈{2,4,6,8}`, powers ≤40 (forward: 3671 tape solutions, all satisfy (5)); converse: 4373 solutions of (5) with odd `U,V≤79`, all tape solutions | 0 failures |
| (3), slope bounds, (2) | 3900 actual returns: P, §5.2 cost-3 pairs, their exchanges and reversals, and all pairwise concatenations, at random branch-(6) parameters with R=5,7: `(λξ−V)(λη−U)=p` exactly (Fractions), `UV<p<(U+1)(V+1)`, and `h+k>B_L+B_R−2` whenever both tapes break | 0 failures |
| §4 equality | P·P has central label `d=E_{2R,2R}=1` | true |
| §5.2 table, all 8 rows | `K(L)=K(M)=q`, `X=2t`, `XY=4(R²+q)`, the 16 `(q,Y)` values (exact match), integrality of both appended powers, `D F=JGJD`, `|F₂₂|=q`, `|F₁₁|=Q+4p`, 12 switches; `j<40`, all `λ<400` with `V=2Rλ−U` odd positive (either orientation of U), primality **not** imposed | 99,240 pairs, 0 failures |
| §6 wrap classes | each row: `d_row` even, `c_row` odd, `gcd(1+2Rc_row,2Rd_row)=1`, `1+2Rc_row≡2R+1 (4R)` | all true |
| F3 control | 4545, `(1,3,7,1,1,10,1241)` and its reverse is a positive pair of winding 3 (6+6 switches) | true |

Since every row has one j-dependent digit per list and continuants are multilinear, the three continuants are affine
in j, as the note says. Integrality follows from `4R²p≡−1 (q)`. My finite replay plus that argument confirms §5.2 for
the whole branch (6), as claimed.

## 2. Line-by-line audit of §4 (the lock theorem)

* **Forcing the partner start (10).** With `C=Rλ+b`, the two strict slope bounds give `F=Rλ−b` exactly. The bounds:
  `p/C=Rλ−b+(λ+Δ)/C` with `0<(λ+Δ)/C<1`, and the lower bound is analogous with `(b+1)²−a²+λ`. Then `λ_b=λ+Δ`,
  `|b|≤a+2H<2a`, and `|Δ|≤2H·2.5a=5Ha<λ/(2·10⁴H⁵)`. All correct.
* **`B_L>4R−1/10`.** It uses `√p≥Rλ−a`, which holds since `λ+2Rλa≥2a²`, and `4R|Δ|/λ≪H^{−4}`. Correct.
* **Part 1.** One breaking tape gives `ξ+η<h+k−1/2` (in fact `<h+k−3/2`); two breaking tapes give `<h+k−1`. The
  no-break case gives `Δhk=λj²+2bj`, which I re-derived from (5). The bounds `|Δ|hk<λ/10` and `|λj²+2bj|≥λ−4a>λ/2`
  hold, so `j=Δ=0` and (5) recovers P or its exchange. Correct. Note: here evenness of h,k already gives `h+k=4R`.
  Divisibility by four is not needed.
* **Part 2.** In the no-break branch, the §2 argument is reused with `r:=2R` as a **cost bound**, not as a global
  minimum. That is legitimate: it uses only `h≤4r`, the radius `√p/(100r)` and the slope bounds, which I checked (the
  quotient deviates by ≈0.08, and `V=U′` is forced). The note should say so (fix B2). The both-break branch gives
  `h+k≥8R−2`, and reaching `≥8R` **requires `4|h+k`**, i.e. that the winding is an integer (TILT §1/EISEN). This is
  used silently (fix B2). The claimed sharpness is real: P·P is a return with central `d=1` (replayed).
* **Equality at unperturbed marks.** The half-integer exclusion is correct: `λl²+2la+1>0` for `|l|≥1/2`. So are
  `i+i′≤h` (hence exactly one break per tape), the formulas `d=1+λl²+2al`, `x=E_{i−1,j}`, `y=E_{i,j−1}` (re-derived
  from (11)), the factorisations giving `l′=±l`, the `d|p ⇒ d=1` step, and the `t₀` contradiction
  (`|t₀(1+2al)|≤2R(1+4Ra)<λ`). **Not independently derived:** which right-end neighbour pairs with x under TILT §1
  reversal. That is the claim "`X=x` when `a′=a`, `X=y` when `a′=−a`", which the step "`2d|2x`" and the step "sum
  `2d+2Rλ`" both need. It is consistent with the replayed concatenation but stated without derivation (fix B3).
* **Part 3.** Read against TILT §2. Three complete runs of P on one tape contain `B¹` and `A¹`, so `g_A=g_B=1`, and
  (4) and (6) admit only `t=1`. "Depth ≥5" gives such a tape by pigeonhole, and `s+s′=4R−10≥10` gives depth ≥5 on
  one side. Correct. (`s` counts runs while `h,k` count switches. The §1 sentence "a candidate has `s+s′+h+k`
  switches" conflates the two; see fix C2.)

## 3. §5 audit

* **§5.1.** `4p|Q′−Q`: q is odd, prime to p, and `XY≡0 (4)`. With `Q<4p` the cap gives `Q′=Q`, so `XY=4R²`,
  `X=2x`, `Y=2y`, `xy=R²`, and therefore `2Z|(q−1)²=4R²U²`. Then `c≡q−2 (2Z)`, and the first-digit shift forces
  `c=Z−1`, an all-twos tail and length Z. Finally `X+Y≥4R` by AM–GM. All correct, and a nice rigidity argument.
* **§5.2.** Replayed (§1 above). There is no tension with §4: the new exteriors, e.g. `6+25j` against `u=4+15j`, lie
  at distance `≍Rλ≫H`.
* **§5.3, additive windows.**
  * I re-derived the algebra: `e=U+V+1−λ−4ta−4t²`, the identity `Re=Ay+Bz+C₀`, and `A,B,C₀≠0`.
  * The (14) reduction is right: `gcd(yz,e)=1`, `p≡4yz (e)`, and `L=f·yz/g` divides `(yz)²`.
  * The exponent splitting covers every divisor of `y²`.
  * The resultant step is right: e divides the nonzero integer `(AY)^{deg}P(θ₀)`.
  * The vanishing cases are right: `4c|Bz+C₀|≫T>H²T^{2/3}`, and `Bz+C₀|AY²C₀` via `g|Yz`.
  * Count: `O(H X^{5/6+o(1)})`. Correct at sketch level.
* **§5.3, static windows.**
  * `i+j−ij/R=(R²−(R−i)(R−j))/R`. Its least positive value on `[0,2R]²` is 1 (attained at `R(R−1)`), and it vanishes
    only at `k=1`. So `T≪k≪HT` is right.
  * Two divisors of S cannot be opposite by size, so one of them carries p. Using the necessary coprime form `fg|pS`
    is fine.
  * The quadratic count `H³k^{1/2+o(1)}` summed gives `H^{6.5}X^{3/4+o(1)}`.
  * For the `j=2R` (`k=Q`) case I checked `(R,S)=1`, `l≥1`, `4f(R²−lgD₁)=g−l`, and that `g=l, R²=g²D₁` is
    impossible.
  * Correct.
* **§7 consistency.** A 3→1 drop at a fixed diagonal q needs `x,y|(q+1)/4` with `xy≡R² (q)`. Then `px+(q+1)/(4y)≡0
  (q)`, which is a static payment with denominator `p(q+1)/4` by the *sufficient* direction of the two-divisor
  criterion (any divisors, not only coprime ones). Since `q≡3 (4)`, the label `k=q` (or Q) is covered by §5.3. So §7's
  "exactly the static payment excluded" is right.

## 4. §6 audit (ABL)

I read ABL Theorem 2.1 from arXiv:2005.13915v1 (PDF text extraction, which loses overlines).
* **Hypotheses.** `d|c^∞`, `(d₀,d)=(c₀,c)=1`, `Q≤x^{1/2+δ}`, `|a₁|≤x^{1+δ}`, `a₂≤x^δ`, `c,d≤(log x)^C`. The sum runs
  over `q≤Q`, `(q,a₁a₂)=1`, `q≡c₀ (c)`, without absolute values, and the main term is `φ(qd)^{−1}Σ_{(n,qd)=1}Λ`.
  Error: `≪_{C,A}x/log^A x`. Under GRH: `x^{1−δ′}` for `c,d≤x^{δ′}`.
* **The congruence.** It extracts as "`n≡a₁a₂ (q)`". The conditions `(q,a₁a₂)=1` and `(n₀,a₂)=1` in the proof, and
  the specialisation `a₂=1` in their Theorem 1.1, make the intended reading `a₁ā₂`. That reading is what the note
  needs for `q|4R²n+1`.
* **Fit to the note's choices** (`a₁=−1`, `a₂=4R²`, `d=840·11·19`, `c=4Rd`):
  * `q` is a unit mod c, hence coprime to `d` and to `4R²`.
  * `c,d` are polylogarithmic with `C=B₀+O(1)`, and `R≤H`.
  * Sharp q-cutoffs are differenced: two q-cutoffs at each of the two x-values give the four estimates.
  * The main term is `≍ρ²X/(Rd²)`.
  * The GRH variant needs `η<δ′/16`; the note's `η<min(δ₀,δ₁)/100` is stronger.
* **Derived quantities.**
  * Using `q²≡1 (4R)` one gets `Q≡q (4R)`. Since p and UV are integers, `λ=(U+V)/(2R)` is an integer.
  * λ is even because `p≡1 (4)` and UV is odd. Hence a is odd.
  * `ρT≪a<2.5ρT` and `λ≈T/R` give `4H<a<λ/(10⁵H⁶)` for large X.
* **Counting.**
  * Each p carries `X^{o(1)}` weight (`τ(4R²p+1)`), and each exceptional §5.3 pair removes one p.
  * Counts: `X^{1−o(1)}` unconditionally, and `X^{1−15η−o(1)}≥X^{1−17η}` under GRH.
* **The two payments are genuine ES solutions** (re-derived):
  * `4/p=1/(3m)+1/(3mp)+1/(3p)` with `m=(p+1)/11`;
  * `4/p=1/b+1/(5bp)+1/(5p)` with `b=(5p+1)/19`.
* **The wrap.** It is compatible with the class mod `c=4Rd` (for R=5, `gcd(20d,300)=300` and `71≡11 (20)`) and
  changes only constants.

## 5. Required fixes

* **A1 (form, replayability; §5.2 and §0 Label).** The commit has no script or data. Add a replay script for the §5.2
  table, for example along the lines of my check: continuants, `(q,Y)` values, integrality, tape identity, diagonals
  `q` and `Q+4p`, over a j and λ grid. Alternatively cite this review as the independent replay and keep the affine-in-j
  argument as the proof.
* **A2 (§6 citation precision).**
  * Quote ABL Thm 2.1's congruence as `n≡a₁ā₂ (mod q)` and list the hypotheses used: `d|c^∞`, the unit classes
    `c₀,d₀`, `(q,a₁a₂)=1`, `a₂≤x^δ`, `c,d≤(log x)^C` with `C=B₀+O(1)`, sharp q-cutoff differenced.
  * State that one fixed absolute δ (the theorem's) plays both roles of `δ₀`.
  * Clarify that "(unrefereed)" in the Label refers to LIT_SCOUT, not ABL.
* **B2 (§4 Part 2).**
  * Say that §2's balanced lemma is applied with `r:=2R` as a cost bound. It was stated for global odd minima; the
    proof uses only `h≤4r` and the radius.
  * Name the input `4|h+k` (integral winding) for the step from `8R−2` to `8R`.
  * Optional: in Part 1, evenness suffices.
* **B3 (§4 equality).** Derive or cite precisely the right-end neighbour orientation under TILT §1 reversal: which of
  `x,y` is matched by the far-side neighbour for `a′=±a`. Both the `d|x` branch and the `d|Rλ` branch depend on it.
* **C1 (notation).**
  * Define ★, or point to EISEN §0/F4, where the (★) zeros are introduced.
  * Unify "degree / cost / winding". §0 says "degree-R pair", §4 says "cost R", §1 says "winding".
* **C2 (§1 wording, also used in §4.3).** "A candidate has `s+s′+h+k` switches" mixes runs (s) and switch intervals
  (h,k). State the count consistently.

## 6. Coverage and what was not checked

* **Checked:** everything in §1 of this review, plus a hand audit of every §§4–7 deduction listed in §§2–4 above.
* **Not checked:**
  * §3 (strict drops; FREEFORM and GRADE fan inputs) and the §1 one-tape exception (WINDSEMI §9 no-wrap).
  * The EISEN realization of positive pairs as actual returns, which is inherited.
  * TILT §1 reversal orientation (B3) and the TILT §2 scale-orbit rules, which I took as stated.
  * The equivalence of the ESCAPE §2 criterion beyond the two directions re-derived above.
  * ABL's proof, which is taken as a published theorem; the statement was read from an extraction that loses
    overlines.
* **No prime satisfying (9) was constructed:** `λ>10⁵H⁶a` forces `p>10¹⁸`. The §5.3 exclusions are therefore checked
  only analytically, not on an instance. No priority search.
