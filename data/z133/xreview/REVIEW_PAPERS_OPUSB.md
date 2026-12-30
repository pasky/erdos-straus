# REVIEW_PAPERS_OPUSB — independent hostile review (Opus, cross-lab) of the Astra paper-consistency edits

Pin: `e48a75d76` ("z133: align density and Heegner papers with the (EFF) transfer"), diff `64dabdfcc..e48a75d76` restricted to
`paper/` (`README.md`, `es-mn-short-note.tex`, `es-typei-heegner-note.tex`), `EXCEPTIONAL_MN2.md`, `EXCEPTIONAL_MN4.md`,
`EXCEPTIONAL_TYPEI_LOGLOG.md`, `notes/z132/GLN.md`. Compared against `notes/z133/UNIFORM.md` and `notes/z133/SEL.md` at the
same pin (and their §0 review lists). The pin is on `side-agent/z133-papers` and is not an ancestor of this worktree's HEAD; it
was read by hash.

**Verdict: ACCEPT-WITH-FIXES.** No serious error. There are no mathematical defects in the edited interfaces. The fixes concern
scope wording, plus one master-file sequencing item for the director. ES remains open; nothing here is claimed beyond dyadic prime densities.

## 1. Required fixes (by location)

* **R1. `paper/README.md:5` (z133 entry), scope list.** The entry lists "`es-mn-short-note.tex` §§8–9 and
  `es-typei-heegner-note.tex` §§5,9,11", but the commit also changes the HN §1 *Literature and scope* paragraph (Math Notes
  comparison) and the density paper's abstract, §1 (Results, Status and novelty, Organisation), §11 (Literature: Trybushnyi, Akaka,
  Math Notes, Liu) and §12 (Problem `prob:gap`). List them.
* **R2. `paper/README.md:7`.** "Neither GLN nor (SEL_m) is needed for (EFF)" is a category slip: (EFF) is HN Thm A.1 and never
  depended on either. Write "Neither is needed on the (EFF) route of UNIFORM".
* **R3. `EXCEPTIONAL_MN2.md:11` (erratum).** "would imply its density conclusion": "its" is ambiguous after "Theorem U remains
  ineffective". Write "would imply Theorem U's (upper-side) density conclusion". The implication itself checks: with `X=N/2` the
  claim gives `ρ_exc ≪ m/L³ = A^(−3)` once `c(log X)³/m ≥ 1` and `m ≤ (log X)³`, which hold for `A ≥ A_ε`.
* **R4 (director, export sequencing — not a paper edit).** `STATUS.md:65` and `FRONTIER.md:1175` at the pin still say "Matching
  lower side CONDITIONAL on (SEL_m)". STATUS:65 also cites `paper/es-mn-short-note` §§8–9 for that label. After `z133-papers`
  merges, the revised papers (Thm `thm:selI` "proved relative to (EFF)…") contradict those rows. Apply UNIFORM's STATUS delta, or
  an equivalently scoped one, in the same export as the merge, not later. Also update the WAVES z132 addendum's pointer if it is quoted.

## 2. Optional

* **O1. `es-mn-short-note.tex` ≈ l. 241–251 (intro display of Thm L″).** It has no status tag. The abstract and *Status and
  novelty* cover it, but a reader of §1 alone sees an unlabeled bound that was CONDITIONAL in the previous draft. Add "(proved
  relative to the internal (EFF) of [HN] via [Unif]; unrefereed)".
* **O2. HN l. 227–232.** `F_I(m,p)` is undefined in HN: say "their ordered Type I count". The old "limited literature search, not
  exhaustive" disclaimer was dropped. "No proof audit or priority claim" mostly covers it, but restoring the non-exhaustiveness
  would be harmless. "Later" is correct: z125 NEWS dates Math Notes to Dec 16, after HN v3 (October).
* **O3. Bibliographies.** `[Liu]` has no title. The new entries break the bibliography order (`M1729/Sel/Unif` sit between ET and
  MN3 in HN; `TTL3/Sel/Unif/Try` sit before KRK in the density paper). These are cosmetic.

## 3. What was checked (and holds)

* **Same-character reflection.** HN l. 1064–1067, TTL §5 erratum, SEL §0/§4. Conjugating `z↦−z̄` sends `[a,b;c,d]` to
  `[a,−b;−c,d]`. This preserves `Γ₀(M)`, the lower-right entry and hence `χ(d)`, and it swaps Fourier signs. Complex
  conjugation is what changes `χ→χ̄`. The edited HN wording ("Drappeau covers both signs; reflection … preserving χ") is correct
  and agrees with UNIFORM §3's erratum and with HN l. 1872. TTL's erratum facts check: the count of even characters is
  `h_q=φ(q)/2` with `h₁=1`, `ρ_DI=2√n ρ_Dr` at weight 0, and the unitary scattering column has norm 1.
* **TTL §6 erratum.** `q^(−1/2)λ^(−ε)≪F^ε` holds for `ε≤1/2`, `A≥1`. The local factor at `ℓ|(q,c)` is
  `|SL₂(𝔽_ℓ)|·ℓ(1+χ)/(ℓ²+χℓ)=2ℓ(ℓ−1)` when `χ=1`, which exceeds `ℓ²`. So the stated `2^{ω((q,c))}` repair is right, and moot
  under the sieve's `(q,2mc)=1`.
* **HN errata and historical status.** The HN remark `E:mn4` matches UNIFORM §§1–5. Cor. `E:DI7` (l. 1792–1800) indeed allows
  any level subset with `q₀|M`. The substitution `M=mdq²`, `M₀=2mDq²`, `q₀=q` is as stated. The m-loss sits only in remainders.
  The `L^4.62` gain comes from MN4 §3.4's retained `Nm^.014/(Lφ(m))`. The old Problem "general numerators" became a
  paragraph scoped to the density application with "nothing beyond `m≤𝓛⁵`", which is accurate. The §9 `𝓛` convention change
  matches the proof of `E:perd` ("`𝓛≍log N` large enough"). The residual-spectrum sentence now cites SEL §3 and correctly
  disclaims SEL's conditional cuspidal step.
* **Cross-paper numbering.** In the compiled HN the counters give Cor 9.1 = `E:DI7`, Prop 9.4 = `E:var`, Thm A.1 = `A:eff`,
  introthm 1 = `thm:main` (EFF), introthm 2 = `thm:uncond` (o(log log)) and Thm 8.2 = `L:8.1`. Every density-paper locator into
  HN matches. MN4 locators §§2.1, 2.4, 2.5, 3.3(a2), 3.4, 6 and MN2 Lemma 3.5/Prop 3.2/Thm U exist with the cited content.
  The `README` referee-file pointers (R104, R114, R118, R120, R122) exist and match their rounds.
* **Density paper §§8.3, 9.** The Type I/II dichotomy now requires `p∤m`. If `p∤m`, at least one denominator but not all three
  are divisible by `p` (`m>3`). The Type I parametrization `(pdab,dac,dbc)` gives `mabcd=c+p(a+b)`, `ef=ma²d+1`, `bf=pa+c`
  and `0<f≤p+2`. The Type II parametrization `(dab,pdac,pdbc)` gives `mabd=p+e≤2p`, using `e≤2ab≤mabd/2`. In `lem:hugem`,
  `p|m` forces `m/p∈{1,2,3}`, so there are at most two such primes, costing `O(N/m)`. The moduli are `≤3N` and the trivial
  counts give `e^{CL/log L}(N/m)L²`. In Thm L″, `m≤L⁵` gives `L³/m` from `NL²/m` plus Type II, using `m^.02≤L^.1`, and
  `m>L⁵` is unchanged. In Cor. `cor:sharp`, (a) `C max(c_ε³,m^(−.35))` holds, and (b) `A_ε=max(C₁s^{4/3},log N₀(s))` matches
  paper l. 1309 and MN2 l. 130. `A≥m^(−2/15)⇔m≤L⁵` holds. The sketch's arithmetic agrees with UNIFORM: `C_ε≤exp(√L)` at
  `ε=2A₀/log L`, the exponent `−11δ/64`, `Q=N^{δ/64}≤N^{1/50}`, the strip cost `128A₀NL²/m`, the three remainder terms with
  `N^{1/200}`, and the SEL alternative `L^B q√m N^(−δ/4)`, `Q=N^{δ/16}`. Labels: `thm:selI` is "proved relative to (EFF) and
  [Unif §0]". The (SEL_m) route is labelled conditional, and GLN is "neither adopted nor relied on".
* **External status.** Akaka, Trybushnyi (v1 Thm 1.1(b) ranges, v2 range, deposit dates Oct 6 vs Oct 8) and Math Notes (no
  `1/m`; Thm 1.2 covers integers at fixed m) match `Z58_LIT.md` §2.2, `notes/z81/LIT.md` §§0.3–0.4,
  `notes/z99/LIT_UPDATE.md` §2 and `notes/z125/NEWS.md` §1. They are phrased as claims, with no priority claimed. The PW `p∤m`
  caveat and the "our reading" scope agree with UNIFORM §6.
* **GLN / MN4 / MN2 errata.** The GLN erratum's Sutherland details (15:40 UTC, six passes, two no-verdict), "all cusps
  χ-singular at `q²|M`" and "UNIFORM not relative to GLN" match SEL §§1–2. The MN4 errata (SEL_m retained for MN4's own proof,
  (4)/(6) scopes, the `N≥16`/`N≥N₀` split, Thm 5.1(i)/5.2) and the MN2 errata (`e≤2Y`, `p>N/2>m`, the Lemma 3.5 `p|m` count,
  PW p. 3 vs p. 6) are consistent with UNIFORM §5 and with the paper. They are written as errata blocks, without rewriting the
  frozen-style historical text.
* **paper/README.** The new z133 entry's scopes (the ineffective Thm U, "not a threshold constant, profile or pointwise
  result", "TeX only, PDFs predate") are accurate apart from R1 and R2. The historical entries are relabelled correctly.

## 4. Non-checks

* No re-proof of upstream estimates: HN Appendix A/(B1)–(B5)/TTL3, Drappeau Prop. 4.7/Lemma 4.10, the MN4 mass lemmas, MN3
  Prop. 2.3, Thm U and the Prop. 9.4 exceptional variance beyond the parameter substitution.
* No LaTeX build (already checked per brief), PDF inspection, computation, web access, external source reading (PW, Math Notes,
  Akaka, Trybushnyi, Liu were checked only against the repo's literature notes) or Lean.
* The density paper's unchanged §§2–7 window results and the unchanged parts of HN outside the edited hunks were not checked,
  beyond grepping for stale "conditional/open" status. None was found outside the historical-remark context.
