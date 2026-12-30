# GLN — the Selberg input for varying numerators, and a fixed-prime test

## §0

Result: The classical weight-zero clause of `constantterm/gln` would supply the cuspidal bound for (SEL_m) in MN4; the remaining spectral input is classical; stronger CM bounds are a separate lead, not a descent result.

Label: CONDITIONAL on the pinned Selberg statement and the inputs of MN4 for §2; Assessment for §3.

Scope: Literature addendum to z132 (2026-12-29 UTC, campaign tree `ab623df07`). Dyadic prime densities, not pointwise ES. No local Lean replay, priority claim, or certification of the library or our downstream arguments.

Review: cross-model Opus 5.5 [review digest](../../data/z132/xreview/REVIEW_GLN_OPUS.md), ACCEPT-WITH-FIXES (2026-12-30 UTC; draft projection and export, not post-review edits).

Triage: RECORD candidate only (potential label upgrade of the existing §1A row, no new bound claimed); §3 is an Assessment for FRONTIER §7.

STATUS delta: keep §1A conditional pending adoption; point to §2 for the exact input and §3 for the distinct research question.

> **Erratum (z133):** The snapshot and §2 work list below are historical. See [SEL](../z133/SEL.md) §§1–4 (Sutherland report, 2026-12-30 15:40 UTC: six passes, two no verdict; the mathematical projection remains CONDITIONAL on the pinned GLN clause, unrefereed and not adopted; no local Lean replay). At the actual levels `q²|M` every cusp is χ-singular. Independently, [UNIFORM](../z133/UNIFORM.md) §§0–5 proves the matching lower side relative to the internal (EFF) chain and listed inputs, **not** to GLN. This supersedes §0’s density-status recommendation, not §3’s separate fixed-prime question.

## 1. Which result, and how far checked?

Use [constantterm/gln at `2e2c0bfdd88e`](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). The full commit ID is the target of the repository link on [Sutherland's verification page](https://math.mit.edu/~drew/gln/). The **2026-12-29 15:31 UTC** snapshot (unchanged on retrieval Dec 30 00:01 UTC; HTML SHA-256 `6d20338f923813f890ab97b39b92b094269b445ec4fcc4084fbd39f9a2198392`) reports five passes (challenge export, con-leche comparison, Lean paranoid, nanoda, con-leche), comparator running and two con-ron runs without verdict (size limit). No rejection reported. The permitted axioms are `propext`, `Classical.choice`, `Quot.sound`. These checks concern formal objects, not whether they express the intended mathematics. Recheck the live page before promotion. Local SHA-256 of the two GitHub files at that pin matched his page:

```
7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d  Challenge.lean
ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e  comparator.json
```

`Challenge.lean` is the specification (placeholders intentional). The [solution theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L127-L130) ends with `MainClauses.ArithmeticGeometry.Congruence.result.1`. Checking this last conjunct is much narrower than auditing all the Langlands or RH claims.

## 2. First task on resumption: audit the varying-m transfer

[MN4 §2.2](../../EXCEPTIONAL_MN4.md#L133) and [the paper §9](../../paper/es-mn-short-note.tex#L1719) require no weight-zero eigenvalue in `(0,1/4)` at **every** `M=mdq²`, `m≥4, d≥1`, `q` squarefree and coprime to `2md`, for every even character modulo q. The following is a pencil-and-paper projection of the pinned statements, not a Lean proof.

1. Take the **last conjunct** of [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632), `SelbergBoundClassicalForms`. There is no local Langlands data hypothesis on this conjunct. [Lines 31107–32](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31107-L31132) give `Rational M` for every positive M and `Hyperbolic ℚ`.
2. Inflate χ to a Dirichlet character modulo M, including the trivial case `q=1`. On `Γ₀(M)` the lower right entry is a unit modulo M, so the transformation law agrees. A weight-zero cuspidal Laplace eigenfunction satisfies the displayed classical conditions: smoothness, `−y²(∂ₓ²+∂ᵧ²)f=μf`, polynomial growth and zero constant term after every integral cusp change. Integration through M is valid since `Γ(M)` acts trivially and the character on it is trivial. In particular at a cusp with a nontrivial translation multiplier, the translates over the full M-period cancel. `Rational.zero` also identifies the weight-zero predicate with [the ordinary smooth version](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L20454-L20459).
3. By `Rational.forms` a nonzero f gives a nonzero `family f` of weight zero and constant eigenvalue μ. Choose a nonzero component. [`IsForm.maass` and `Hyperbolic.real`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30999-L31024) at the real place of ℚ give either `AtLeast (1/4) μ` or `2≤l≤|0|`. The latter is impossible; [line 30937](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30937) says exactly `μ.im=0` and `μ.re≥1/4`.
4. Use the standard congruence spectral decomposition as in [TTL](../../EXCEPTIONAL_TYPEI_LOGLOG.md#L217): the continuous spectrum starts at 1/4; residual constants only, removed for the trivial character. For this last input one can pass to the congruence subgroup `Γ(M)` and take the character subspace. See [HN's discussion](../../paper/es-typei-heegner-note.tex#L1925) (Iwaniec §11; Huxley, *Scattering matrices for congruence subgroups*, 1984; locators not independently rechecked). Thus the cuspidal bound supplies (SEL_m). This is an exact exclusion, not an estimate with an implied constant depending on M. **Do not** replace it by a bound for trivial character at level one, or infer strict `>1/4`.

**Payoff, CONDITIONAL.** Accepting the input and the internal [MN4 §§4–5](../../EXCEPTIONAL_MN4.md#L558) with their dependencies, for `L=log N`, `m≥4`, `N≥16`, the fraction of primes `p∈(N/2,N]` for which `m/p` is a sum of three positive unit fractions satisfies

    ρ_rep(m,N) ≪ (L³ + L² log² m)/m + m^(−0.35).

Only `m≤L⁵` needs the new input. For each fixed `0<ε<1` and sufficiently large m, this gives `ρ_rep≤ε` at `L≤c_ε m^(1/3)`; [Theorem U](../../paper/es-mn-short-note.tex#L213) already gives `ρ_rep≥1−ε` at `L≥A_ε m^(1/3)` (ineffective). The gain is removal of the lower-side `log L` factor in Thm L′ (a `(log log N)^(1/3)` loss in scale), not a threshold constant, limiting profile, or all-primes theorem. At `m=4` the Type I mean bound already has a separate route (`STATUS.md` §1A).

**Before changing the label:** check the latest verification and the classical dictionary above, including the residual-spectrum input. A narrow Lean check would project `SelbergBoundClassicalForms → ∀ M>0 χ μ f, IsMaassForm 0 χ μ f → f≠0 → AtLeast (1/4) μ`. Inspect the Mathlib v4.34.1 conventions for the Laplacian, `Gamma0`, `atImInfty`, translations and casts separately. Audit the m-uniform application against [R117](../../reviews/exceptional-mn4-review.md) and [R120](../../reviews/es-mn-short-note-referee-r3.md); the paper sketches rather than replaces MN4. Apply the review/priority gate; distinguish the external Lean input from the unformalized deduction. If adopted, update `STATUS.md` §1A, `FRONTIER.md` §5 and the paper status together.

## 3. Separate fixed-p lead: what would a better exponent buy?

**Assessment.** In [z131 SCALE §§1–3](../z131/SCALE.md) N now denotes `(p+q)/4`, not the dyadic bound in §2. The normalized CM error (1) is conditional on a packet argument still needing specialist scrutiny. Write `4N=D₀F²` with fundamental discriminant `−D₀`. Here is the proposed exponent accounting, not an inference from the names in the README:

* On the fundamental packet, audit **uniform** Lindelöf for `L(1/2,σ)` and `L(1/2,σ⊗χ_{−D₀})` with the correct conductors and archimedean normalization. The squared period formula would leave `D₀^(−1/2+ε)` up to polynomial level/spectral losses, hence `D₀^(−1/4+ε)` after taking the square root. Check the continuous spectrum independently via SCALE §2.1 (Dirichlet factors). Start at [the standard and pair RH clauses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637); unlike the classical Selberg projection, the bridge to the relevant automorphic L-functions, analytic deduction and uniformity are not checked here. The finite Dirichlet factors in §2.1 should need no new RH input.
* For the cuspidal part, the same `SelbergBoundClassicalForms` conjunct also gives [`Hecke.representation`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31042-L31047). Check `Rational.forms` against [`Classical2.two` and `hecke`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L20478-L20492) for the normalized weight-zero operator. At primes away from `J=2M²`, tempered Satake roots in SCALE's Hecke recurrence would replace `F^(−1/2+7/64+ε)` by `F^(−1/2+ε)`. Together these suggest normalized error `N^(−1/4+o(1))` **only** for the stated subpower level and polylogarithmic test complexity, subject also to the packet, local and spectral-sum arguments there.
* **Go/no-go test:** SCALE §3 already absorbs any fixed power saving for its present bank. Before investing in a sharper estimate, specify an extra residue constraint which would help force an unrestricted minimum or a paid exit. Compute its density and track the actual powers of J and the test norms through the error after summing all prescribed triples. A power-sized bank is outside (1) as stated. Without a new arithmetic use, the exponent change alone buys no extra move. SCALE uses different restrictions at its three levels, unlike z132 HUB. No candidate constraint identified: (1) prescribes residues of `(H,B,C)`, not the later `c|V` of SCALE §6.

**Not a shortcut to [SMOOTH §8](SMOOTH.md#L265).** For `q≈Q=p^(.05+o(1))` the discriminant has size `Q^(20+o(1))`. Knowing how many roots of `c²+4pg` there are modulo q does not locate them in the required c-progression. When `Mq>2X` the progression and root pick at most one c in `(0,2X]` per root; if `Mq/X→∞`, the trivial per-root rounding bound swamps the expected count. This is a limitation of counting splitting primes, not of all spectral methods. Even the formal CM comparison would place `[q,2c,(c²+4pg)/q]` at height `2√(pg)/q=Q^(9+o(1))`, far outside SCALE's polylogarithmic support; (1) is not an estimate there. No deduction of (Q), (MT), [QUADRATIC](QUADRATIC.md) (A)/(B), or B2 here. Compare [the earlier shell-width audit](../../POINTWISE_TYPEII_SPECTRAL.md#L178) before reopening generic spectral approaches.

Screens: §2 concerns densities, §3 proposes an estimate, neither constructs a point. No implication for odd squares, numerator eight, composites or the restricted-family zeros; a proposed exit must pass `FRONTIER.md` §4 afresh.
