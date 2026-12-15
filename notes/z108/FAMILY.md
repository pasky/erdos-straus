# z108 FAMILY — evidence audit of openai/math family 385 (Beal, FLT, EMW, Nagell–Ljunggren, rational Catalan) and an ES transfer screen

## §0
Result: Source map with the exact quantifiers of the four family-385 manuscripts at openai/math `d8a83e95f278…`, two independent finite replays, and a static scan of the advertised Lean closure for Beal and FLT. The screen found no ES transfer and no improved z99 ENDPOINT cutoff.            Label: Assessment (audit and screen); CERTIFIED for the two finite replays (single own engines; the exact scope is in §3); PROVED only for the elementary divisibility-monotonicity remark in §4.1.
Scope: Reading, static inspection and two finite replays. We did not build Lean, did not run Comparator and did not execute any external code. No referee verdict is given on any height inequality. The final scope of the ES side is exactly what follows. (i) Within the stated placements, the family-385 inequalities do not yield any contradiction we could derive for z99 ENDPOINT. (ii) Inside ENDPOINT's present chain, any explicit abc pair (K,δ) with 5000δ<1 gives the cutoff exponent 500/(1−5000δ) (§5.1). (iii) Nothing is claimed about other methods, other covers, optimal local rates, or whether ES failures carry powerful structure. ES is open.
Review: cross-model hostile review by Astra, `data/z108/xreview/REVIEW_FAMILY_ASTRA.md` (commit 33c3bcd01). Its verdicts were REVISE on 3c766e62a, ACCEPT of the finite results on 169cfd73d, and MUST FIX on the source map and §7. This revision applies every MUST (§6). The earlier exponent and budget arguments (old §7) were removed. Final scoped PASS at 7a790e8b5 in 91aa78eb5; independent finite replays as specified in the report, not independent height proofs.
Triage: NULL
STATUS delta: none. No FRONTIER promotion. Suggested WAVES wording: "No ES transfer or improved endpoint cutoff found in this screen (family 385 audit; Beal 2^57 search and EMW low-end table replayed)."

Provenance. TeX sources are in `D/sources/*/build/main.tex`, with `D=.pi/side-agents/campaign-z108` in main. Their git blob hashes
match `D/sources/paths`, as also checked by the review. Raw GitHub files were fetched read-only by path at the pinned SHA:
`lean/docs/385.md`, `lean/ComparatorChallenges/{Beal,FermatLastTheorem}.{lean,json}`, the two verification READMEs,
the EMW step-1 table (copied to `data/z108/family/emw_step1_pairs_d8a83e95.tsv`), and the Lean closure of §2. The scratch
copy is in `/tmp/z108family`, outside the repo. Sources were treated as untrusted data, and no fetched code was executed. Line
references below (B:, E:, H:, A:) are to the four `build/main.tex` files.

## 1. Map of the four manuscripts (precise quantifiers)

**(B) "Beal's conjecture and primes of order three".**
* Thm 1.1 (Beal; B:115–122). If x,y,z ∈ ℤ_{>0}, i,j,k ∈ ℤ with i,j,k ≥ 3 and x^i+y^j=z^k, then some prime divides x, y and z.
  FLT: divide by the gcd. The paper handles n=3 by Lemma cubic (classical descent) and n ≥ 4 by Thm 1.2 together with Lemma
  "Finite computation" (B:705–710).
* Thm 1.2 (B:145–155). Let T₁+T₂+T₃=0 be a primitive sum (pairwise coprime nonzero integers) of **3-full** integers, M=max|T_i|,
  and P(T)=∏_{p≥5, v_p(T)=3} p (primes of order *exactly three*, not simple primes). Then M < 2^65·P(T_iT_j)^{37500/5027} for
  i≠j, and M < 2^42·P(T₁T₂T₃)^{17550000/4362877}. If in at least two terms every prime other than 3 has order ≥ 4, then M < 2^57.
* Thm (Eisenstein; B:245–250): every primitive sum of 4-full Eisenstein integers has H < 37.54 and M < 2^55.
* Proof routing of Beal (B:683–710):
  * Case "at most one exponent equals 3": Thm 1.2 and Lemma "Finite computation". The search is over powered values < 2^57,
    with |S|=23 299, |T|=546 773, 271 433 350 pairs, and 167+258 hits, none primitive.
  * Two cubes x³+y³=z^k: reduce k to an odd prime d or to 4. Lemma cubic handles d=3. Lemma large handles d ≥ 7
    (trace argument with Thm Eisenstein). **d=4,5 cite Bruin's computer-assisted theorems**, which the supplement says it does not verify.
* Height machinery: covers D (degree 6) and X (degree 12) of ℙ¹; paper H's Thm 3.3; EMW's Thm 6.6. The local gain tables
  give *available lower bounds* for gains (B:1235–1309, 1815–1837, 1938–2045), not optimal or mandatory rates.
* Paper B §7 (B:3055–3087) contains a separate full-number search, not used by the Beal proof. Its ranges are < 2^57 (case I) and
  < 2^65 (case II), totalling 36 322 495 092 pairs. This is **distinct** both from the §2 power search and from the supplementary
  `verification/finite/` power check below 2^74.
* Thm "Prime orders in repunits" (B:3178–3181): for integers x ≥ 2 and n ≥ 12, some prime has order 1 or 2 in N_n(x)=(x^n−1)/(x−1).
  Cor (positive Nagell–Ljunggren; B:3424–3430): the solutions of N_n(x)=y^q with x,y>1, n>2, q≥2 are exactly
  (3,11,5,2), (7,20,4,2) and (18,7,3,3). This rests also on published results and computations that the supplement does not re-verify.
* Thm (signed rational Catalan; B:3462–3506). Let x,y ∈ ℚ^×, ε,δ ∈ {±1}, i,j ≥ 2 integers, (i,j) ≠ (2,2), and εx^i+δy^j=1. Then, up to
  swapping the terms, (i,j)=(2,3) and (εx^i,δy^j)=(9,−8). Proof inputs:
  * clearing denominators (Tijdeman, Mihăilescu);
  * **Beal** for i,j ≥ 3;
  * for i=2 and j=2^e·d: **Darmon–Merel** when the odd part d ≥ 5; Lemma quartic-square when 4|j; Lemma cube-square (v²=u³±1)
    when j ∈ {3,6}.
  Cor "repeated exponent" (B:3663–3684: coprime nonzero A,B, positive m,n,Z, m≥4, n≥2, |A^m±B^m|≠Z^n) is **downstream** of
  the Catalan theorem, not an input to it.

**(E) "The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions".** Here P(m) is the product of the **simple**
primes, p‖m.
* Thm 1.1 (E:238–245): if n>d>0 and n−d, n, n+d are all powerful (1 counts as powerful), then d ≥ 3.
* Thm 1.2 (E:257–274), with β=1−3/√10 and χ=5/3−√(5/2). (i) For a powerful triple n−d, n, n+d with n>d>0, d > n^β/52.
  (ii) For every integer N ≥ 2, P(N−1)P(N)P(N+1) > N^χ/1173 and P(N)P(N²−1) > N^χ/2345.
* Thm A:progression (E:13015–13033). For coprime integers N>D>0 and either frequency interval:
  A log N + A₀ log(W_*(N)/N) < C₂(N,D) + Y log P(N) + (R/2) log P(N²−D²) + (5R/6) log D.
  At b=√3 the constants are A=A₀≈0.1717, Y≈0.8453 and R≈4.0415; C₂ ranges over 12.82–15.63 (b=√3) and 13.44–16.36 (b_*).
  W_*(j)=j·T(j)^{3.09}·E_+(j)^{1.801} (E:12983–12995).
* Thm A:cut and the searches (E:13042–13054, 14274–14288). Write a powerful n as n=r²s³ with s squarefree. For d ∈ {1,2}, a powerful
  triple n−d, n, n+d with n>d forces ns³ ≤ W_*(n) < 2^{112.15} (d=1, then 4|n) or < 2^{127.35} (d=2, n odd). Lattice searches over
  ns³ ≤ 2^114 and ns³ ≤ 3·2^126 list the powerful pairs n, n+d with n>d under those parity conditions: 46 distinct pairs (d=1)
  and 15 (d=2). For each pair a prime p‖n−d is recorded.
* Cor A:wieferich (E:14198ff; manuscript claim): for every integer a ≥ 2 and real X ≥ 2, the number of odd non-Wieferich primes to base a
  up to X exceeds 0.119·log X/log a − 11. We make no novelty or priority inference.
* The first-order lift (E:424ff, §1.2) is the arithmetic analogue of the derivative in Mason–Stothers. At unramified places with integral
  orders, an order-≥2 contact retains a positive first-order valuation and a simple one does not (cf. H:316–338). Ramified
  places can give negative contributions.

**(H) "Absolute spectral height inequalities on the projective line".**
* Thm E (2.1; H:665–708, 844–853). Data: E/ℚ finite Galois; L ∈ SL₂(ℝ); marks P(u) and positive integer orders a(u) on finitely many
  frequency intervals; at finite places, rational target lines α_v with **nonnegative, finitely supported** weights w_v.
  Stability: each mark's mass a(u)du/u² is split equally over its conjugates, and the flag masses are **n_v·w_v**; no line
  may carry more than half the total mass. Conclusion: Σ_v n_v(G_v − w_v h(α_v)) ≤ ∫a h(P) dR + ½(C_P+D_P).
* Thm 3.3 (H:1580–1595). If every mark is nonrational, the stability condition may be dropped. The weights must still be nonnegative and finitely
  supported, and h(α_v) is replaced by max{h(α_v), −B/2}.
* Thm 1.1 (opening; H:300–314), for x ∈ ℚ̄∖ℚ: Σ n_v b₂(c_v,d_v) < 2h₂(x) − 0.8588. Elementary remark (checked here, as the
  review suggested). b₂(c,d) ≤ (2√2−2)c: for d ≤ 2c/3, b₂ = d; otherwise use d(2c−d) ≤ c². Also Σ n_v c_v ≤ 2h₂. So the opening
  bound follows from the product formula once h₂(x) > 0.8588/(6−4√2) ≈ 2.503. This says nothing about the weighted Thm E.

**(A) "Simultaneous adelic comparison and arithmetic tensor geometry".**
* Thm 1.3 (A3; A:215–240): there is a geometric tensor functional H over ℚ̄ and, for each prime p, one Borel probability law on
  pairs (place v|p of ℚ̄, local functional of scale 1). For every nonzero placed tensor T with algebraic-integer entries and every
  λ>0, every pair in the support satisfies P_λ(T) ≤ H(T), and Σ_p 𝔼_{λ,p}[H(T)−P_λ(T)] ≤ λ h_∞(T). The proof (from A:704)
  builds on Adelic Thm A.1. ERH §4.3 is cited as precedent (A:247), not identified as an input to A3.

**Dependency chain (cited links checked: E:2099, 3704; H:560–563; B:1249).** A3 → E's window product formula (Thm 6.6) → H's
Thm E/3.3 → B's Thm 1.2 and Eisenstein → Beal/FLT. EMW's Thm 1.1 runs through A:spectral → A:progression → A:cut → the lattice searches.
The README says the Beal proof is independent of the enumeration of powerful pairs.

## 2. What is formally or independently verified

| claim | formal (as advertised) | finite searches | independent (non-OpenAI) |
|---|---|---|---|
| Beal (gcd form), FLT | `lean/docs/385.md` advertises Lean proofs of Beal (common prime, implying the gcd form) and FLT. Comparator targets: `Beal.lean` (Formal-Conjectures statement) and `FermatLastTheorem` with permitted axioms propext/Quot.sound/Classical.choice. **The Lean proof differs from the paper's**: `Main.lean` combines `Spectral.inequality` with Pair, TwoCubes, Edwards (3,4,5), Mordell (3,4) and Klein (3,4,7) modules | paper §2 power search < 2^57 (GCC+Clang logs), **replayed here (§3)**. Separate from it: paper §7's full-number search (< 2^57 and < 2^65, 36 322 495 092 pairs) and the supplementary `finite/` power check < 2^74 plus a bounded two-cube check; neither is used by the Beal proof | none found by this lane (news is covered by the parent) |
| Thm 1.2, Eisenstein, H, A, EMW product formula | only Beal/FLT are advertised as formalized in `385.md` ("does not cover the main results of the other three papers"). The single-band `Spectral.lean` inside the Beal library is not general H | — | none found |
| EMW Thm 1.1 | none advertised | two lattice searches, 2 198 step-2 job logs, Pratt/Lucas certificates, `check.sh`/`replay.sh` (not run) | cited prior Lean check (Mian–Siddique): no consecutive triple ≤ 10^14 |
| Nagell–Ljunggren, rational Catalan | none advertised | partial (the supplement excludes Bruin and the published NL computations) | rely on published literature (Darmon–Merel, Bruin, NL references) |

**Static scan of the advertised Lean closure.** We followed `import` lines from `Beal.Main`, `Beal.GCD` and
`Beal.FermatLastTheorem` through all `OAI.*` modules: 925 files, 8 662 599 bytes, path-sorted concatenation sha256
`5663fd06…fb15` (the review reproduced it). Search hits for `axiom`/`addDecl` occur only in comments. There are two `opaque`
definitions, custom `elab_rules` tactics, and no `sorry`, `native_decide`, `implemented_by`, `extern` or `skipKernelTC`. The files were
fetched by raw path at the pinned SHA. They were not cross-authenticated against a complete tree listing, because the root tree listing is truncated.
**No build and no Comparator run.** Status: *the publisher advertises a kernel-checked proof of Beal and FLT, and our static scan found no red flags*. A replay is
for the orchestrator to decide (it needs a Mathlib cache outside the worktrees).

## 3. Independent finite replays (CERTIFIED, own single engines; exact scope)
* **Beal Lemma "Finite computation" (< 2^57), full range.** `scripts/z108_family_beal57.c` is our own C, written from the paper's
  pseudocode without consulting `direct.cpp`. It runs in 19 s. It reproduces |S|=23 299, |T|=546 773, 271 433 350 pairs, 167 sum hits,
  258 difference hits and **0 primitive** (`data/z108/family/beal57.txt`). The review's own C++ (a different generation of S, hash
  membership) agrees. This replays the one machine search the supplement declares for the Beal proof. It does not replay Lemma large's
  congruence steps, the §7 or `finite/` searches, Thm 1.2, Eisenstein or Bruin.
* **EMW step-1 table, low end only.** `scripts/z108_family_emw_lowend.py` lists all a²b³ ≤ 10^12 with b squarefree (2 158 391
  powerful numbers). It finds exactly 14 pairs (n, n+1) with 4|n, equal to the published rows with n ≤ 10^12. For each of the 46 published rows the
  script checks only **divisibility**, p | n−1 and p² ∤ n−1. It does **not** test primality of p; the review did, with a recursive
  Lucas criterion. Its powerfulness/parity check (sympy factorisation) covers the 40 rows < 10^30 and skips the 6 rows ≥ 10^30.
  Output: `data/z108/family/emw_lowend.txt`. Not checked: lattice completeness, the step-two search, or any other supplement.

## 4. ES transfer screen, round 1 (scoped)
### 4.1 Remark (PROVED, elementary; fixed modulus only)
For a fixed modulus 4u, let W_u(m) mean "m has a divisor ≡ −1 (mod 4u)". If m | m′ then W_u(m) ⇒ W_u(m′). That is all
that is proved. It is a statement about one fixed line and one integer. It gives no joint statement over the shifts p+u or
over ES families. It has no C-even, numerator-8 or composite implication. It does not show that ES failures lack powerful structure.
**Erratum to earlier versions:**
* "powerfulness of n kills (★)" was false; e.g. 125=5³=4·1·42·1−1−42 is a (★) hit. T1 concerns odd squares only.
* "every family-385 inequality has RHS increasing in simple parts" was false as stated, because paper B's P counts primes of order exactly 3, not simple primes.
* Repunit-type statements ("some prime of order 1 or 2", or many simple primes) by themselves give no prescribed divisor class.

### 4.2 Descriptive data (EVIDENCE, descriptive only)
`scripts/z108_family_powerful.py 200 280`, over u ≤ 200:

| sample | squarefree fraction of p+u | mean of log(powerful part)/log(p+u) |
|---|---|---|
| the 14 (★) prime zeros | 0.6086 | 0.1148 |
| controls | 0.6066 | 0.1132 |

* The controls are 280 random draws with replacement. Per the review they comprise 268 distinct primes and **include the zero 409**.
* No zero has a witness on any line u ≤ 60. The review reproduced the means and found no witnesses through u=200.
* This is descriptive. It is not a test of indistinguishability and says nothing about forced structure.

### 4.3 F1–F4 (OPERATIONS numbering)
| screen | outcome |
|---|---|
| F1 odd squares | assuming the manuscript statements where their hypotheses hold, the bounds alone do not pick out nonsquare inputs |
| F2 C-even / numerator-8 sub-line | the 385 statements are numerator-blind; no step names where 4 enters |
| F3 composites | not tested; the §4.2 sample consists of primes only |
| F4 known zeros | §4.2 samples the 14 (★) prime zeros, descriptively |

## 5. ES transfer screen, round 2: z99 ENDPOINT (reduced, after review)
The earlier exponent bookkeeping, the per-cover "budgets", the cover-X residue and the proxy-loss conclusions were all removed. The review
showed they omitted factors, used impossible simultaneous regime assumptions, or treated available lower bounds as prices. What remains:

### 5.1 Cutoff arithmetic (accepted by the review as arithmetic only)
Suppose an explicit pair (K,δ) with K ≥ 1 satisfies ENDPOINT's input (1) and 5000δ<1. Solving ENDPOINT's V ≤ T^{500}, with
T=10000rpqK·V^{10δ}, gives V ≤ (10000·r·p·q·K)^{500/(1−5000δ)}: exponent 526.3 at δ=10⁻⁵ and 1000 at δ=10⁻⁴. This inequality gives
no ceiling when 5000δ ≥ 1. It is **not** a necessary threshold for any method, and no new abc input is verified here.

### 5.2 One EMW placement, with its size hypotheses
In A:progression, A₀ log(W_*(N)/N) ≤ 1.801·A₀ log N, so the left side is ≤ g·log N with g=A+1.801A₀ (0.4810 at b=√3, 0.4896
at b_*). The right-side terms are nonnegative and C₂>0, so a **hypothetical violation** requires (decimal exponents approximate) both of the following:
* D < N^{6g/(5R)}, with exponent 0.1428 (√3) or 0.1393 (b_*);
* P(N+D) ≤ 2P(N²−D²) < 2N^{2g/R}, with exponent 0.2380 or 0.2322. Since gcd(N,D)=1, the neighbours share at most a factor 2.

For this placement to contradict the claimed inequality with the deep r-power in the centre N, both conditions would have to be met. At finite levels, even the auxiliary neighbour's simple part varies. The review's Q1 example shows small values
occur: (r,k,p,q,a,b,c,d,e)=(7,3,160,1,3,206,1,29,209) gives centre pma²+q = 167041 = 7³·487, step D=q=1, N−D=167040, and auxiliary
N+D = 167042 = 2·17⁴, whose simple part is 2. All of this is checked in `scripts/z108_family_budget.py`. We draw **no** inference about large levels.

### 5.3 What was not done
We did not evaluate paper B's covers D/X on the box, and did not re-derive local losses for non-full terms. The review notes that
B:2116–2124, 1516–1535 and 1985–1999 extend, as an argument, to a gain ≥ −(4−j)/8 per log p at p>3 for unmeasured terms of order
j=1,2 on X. That is a bound, not a price, and it was not checked by this lane. We did not apply paper H to ENDPOINT points
(P1 is rational; Q3 would need the targets ±1 handled via (x−1)/(x+1) at both split places). **Result: NULL.** No ES transfer and no improved
ENDPOINT cutoff were found in this screen.

## 6. Response to the review (`data/z108/xreview/REVIEW_FAMILY_ASTRA.md`)
* Endpoint MUST 1–5: old §7, §8 and §5 removed. The budget script and log are reduced to arithmetic, without "forced", universal P1/Q3/X or
  "only" claims (§5). The H opening remark is replaced by the review's safe version (§1 H).
* Source MUSTs:
  * Catalan dependency corrected: Beal, Darmon–Merel and the two descents; the repeated-exponent corollary is downstream.
  * Paper B's §7 full-number search (< 2^57 and < 2^65) is separated from the `finite/` check below 2^74 and from the §2 search.
  * EMW quantifiers: n=r²s³, the parity conditions, n>d, witnesses p‖n−d; non-Wieferich quantifiers stated without a novelty inference.
  * The CAP_GROWING/CAP_TWO erratum suggestion is withdrawn: those notes concern free values.
  * H: n_v·w_v masses and nonnegative finitely supported weights. The lift slogan is scoped to unramified integral orders.
  * A: the law on (place, functional), and ERH as precedent only.
  * Lean: "only Beal/FLT advertised"; comment hits; no remote authentication.
* Replay attribution (divisibility only, the 6 skipped rows) and the §4 scope (fixed-modulus monotonicity, OPERATIONS F-numbering,
  control draws including 409) are corrected.
* No master-file error found. No FRONTIER promotion.

## 7. Replay
```
gcc -O2 -o /tmp/beal57 scripts/z108_family_beal57.c && /tmp/beal57                              # 19 s, ~25 MB
uv run --offline --no-project --with sympy python scripts/z108_family_emw_lowend.py data/z108/family/emw_step1_pairs_d8a83e95.tsv 1e12
uv run --offline --no-project --with sympy python scripts/z108_family_powerful.py 200 280
uv run --offline --no-project python scripts/z108_family_budget.py                                # arithmetic of §5 and §1 H
```
Dependencies: sympy only. Each run takes under 15 min and < 1 GB.
