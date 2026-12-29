# Hostile cross-lab review — z132 SMOOTH at `54da75e07` (Opus)

Reviewer: Claude Opus (side agent z132-rsmooth). Author: Astra. Object: `git show 54da75e07:notes/z132/SMOOTH.md`.
`git diff 471e59584..54da75e07` touches only that note (no scripts or data). The z131 references were read at `471e59584`
(MESH in full; INTERSECT, SIDESTEP, MANY, THREE §0 and SIDESTEP §§5–7 statements).

**Verdict: ACCEPT-WITH-FIXES for §3 (lemma (6)) and the §§1–2 parameter design. HOLD for the §0/§1 conditional theorem,
whose proof (§§5–8) does not exist at this pin.** No CLAIMED proof of ES, and no major flaw found in what is written.
Triage NULL is correct. Nothing should be promoted.

Note on the brief: the brief asks about the "role of Q+", but no `Q+`/`Q⁺` occurs in this commit or in the later
`e93a0524a`. I reviewed the role of the hypothesis **(Q)** of §1.

## 1. Coverage

* **By hand, line by line:** §0 (Result, Label, Scope, Triage, screens), §1 (hypothesis (Q), the level/lift definitions,
  the Conditional theorem (1), Idea), §2 (scales, invariant (2), quota (3), comparisons (4), bound (5), Launch), §3 (the
  definition of `W_D`, (6), the identity, and the whole proof), and §4. For §4 I checked the statement (7)–(8), the sign
  algebra, (9), the count `Sm`, the spacing exponents and the interval fit. I did not re-derive (10) through SIDESTEP §§6–7
  or INTERSECT (9).
* **Replayed** (one process, `ulimit -v 1000000`, `timeout 90`, `uv`, scratch `mktemp -d` = `/tmp/smoothrev.y45rBC`;
  every script ran in under 30 s):
  1. The identity `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`, checked at 20,000 random points: maximum error 1.4e−14.
  2. The composite image lemma of §3. I took 360 random binary n-row matrices (n≤4, ≤5 columns), formed the
     row-differenced A, and enumerated the homomorphism `((ℤ/D)^×)^cols→((ℤ/D)^×)^{n−1}` by brute force for
     D∈{15,21,33,35,39,105}. In every case `|image| ≥ φ(D)^k`, where k is the minimum over primes l|φ(D) of rank_l A: 0
     violations, and only 1 case was strictly larger, so the bound is essentially tight. I also tested 1,290 pivot sets
     chosen independent mod the minimizing l₀; the smallest-prime tie-break never produced a non-injective pivot map.
     Non-injectivity does occur, though, as §3 warns. A hand example: D=7, pivot columns (1,1),(1,−1) are independent
     mod 3 with determinant −2. The kernel {g₁=g₂=±1} has order 2, so the pivot image is 18<36. With a third column (1,0)
     the all-column map is onto, as §3 asserts.
  3. The partial summation `∑d_v(e_v−h)≤d₁·max_prefix` for nonincreasing d, at 20,000 random instances: 0 violations.
  4. A toy test of (Q) with a genuinely large discriminant: p=1000000000018321 (≡1 mod 840), g∈{1,5,6}, all classes a
     mod M and v mod K. In the long regime (X=10⁵, Q=2000, M=30) the rms z-score was 0.22–0.24, and in the **short regime
     2X/M<q** (X=2·10⁴, Q=3000, M=97 or 64) it was 0.85–0.94, with max |z| ≤ 3.1 over 97–256 classes. This is consistent
     with Poisson fluctuation around the stated main term, with no local bias. It is EVIDENCE at toy scale only. At the
     true scale X=p^.05 the hypothesis is not testable.
  5. The comparisons in (4), evaluated in log space for i=2..5. All five hold with margin at log w=10⁵. The third one,
     `w^{α_i}+log E=o(d_{i−1})`, **fails** at log w=3000 for i≥3 and at log w=600 for every i. The reason is that
     `α_i→.99` against `.991` leaves a gap of only `.001 log w` against `2(i−1)log log w`.
* **Not checked:** the absent §§5–8; any use of (Q); the off-diagonal "charge twice" mechanism; the claim that I(t)
  stays ≤I₀+O(δ_i); the CHARGE minimality at the new levels; the inherited z131 estimates (INTERSECT (9), SIDESTEP (4),
  Hughes internals, GRH inputs); the extension of the (FR)/(9) class modulus from 4su to 4suD in (10); MANY §5's spacing
  proof itself; priority.

## 2. §3 — the AP refinement (6)

**Statement as I read it.** Fix a squarefree g≤L, a quota j per block (from (3)) and a modulus D. W_D(c) is the maximum,
over dyads (y,2y] and unit classes κ mod D, of the number of squarefree products P of 𝓜-primes dividing F_g(c), with
exactly j primes in each block, y<P≤2y and P≡κ mod D. The claim is that for retained profiles u,
`W_D≤exp(O(w^.9))max(1,e^{wΔ(u)}/φ(D))`, outside probability O(L^{−100}) in the digit model, and likewise for actual
c∈V_i with E|c.

**Substance: correct.** I checked each step.
* The moment expansion is the same as in MESH §4. All n rows come from one dyad and one class. Dropping no-other-hits is
  an upper bound. Since W_D is a maximum, its n-th power is at most the count of compatible n-tuples, so no union over
  dyads or classes is needed.
* The F_{l₀} tail spaces give the right count. The preimage of each tail space under row-subtraction has dimension
  d_v+1, because the kernel is spanned by the all-ones vector. A binary column is determined by its reduction mod l₀
  (since 0≠1), so `binom(m_v,j)^{d_v+1}` per block holds over any field. There are at most `(1+2^n)^{nN}` space
  sequences per field and O(log φ(D)) fields.
* Pivots independent mod l₀ are independent over ℚ. So a nonzero k-minor over ℤ confines the pivot logs to a box of
  side ≤2ℓk!, and the centre depends only on the nonpivots. The pivot saving `wh∑_{v≥2}d_v` and the partial summation
  to `kw(Δ+h)` are correct (replay 3).
* The residue saving is correct. Let k be the minimum over l|φ(D) of rank_l A. By Smith normal form, on each cyclic
  factor ℤ/l^e of the unit group the image of A has order ≥ l^{e·rank_l A} ≥ l^{ek}. Hence |image| ≥ φ(D)^k, and the
  kernel fraction is ≤ φ(D)^{−k} (replay 2).
* The two savings are not double counted. Brun–Titchmarsh bounds the class-restricted harmonic mass by C/φ(D) times
  the unrestricted mass, both on the pivots' boxes and on whole blocks. Summing the pivots first, with the nonpivots and
  the class assignment fixed, is legitimate. The constant C^{#cols}=exp(O(w)) is within the moment slack, because the
  retained profiles have ≤100w columns.
* The final bound `exp(O(w))max_k(e^{w(Δ+h)}/φ(D))^k` follows. Markov at `exp(Cw^.9)` with n=⌈w^.1⌉ gives
  exp(−100w), and the profile sum costs exp(O(w^.1 log w)).
* §3 does not use (Q): only Brun–Titchmarsh, the 2/l upper weights, CRT and group theory. The §0 label "PROVED relative
  to MESH §§3–4 …" is fair.
* Since log φ(D_{i−1}) ≍ w^.991/(log w)^{2i−3} ≫ w^.9, the gain is real, not swallowed by the error term.

**Required fixes (form, §3).**
* **F3.1** State the hypotheses on D in the lemma. As written, "D" is not quantified; the reader must infer
  D=D_{i−1}. The proof works for any positive integer D ≤ L^{C}, C<10⁹/2, needing neither squarefree nor odd. Brun–Titchmarsh
  needs D²≪L^{10⁹}≤l, and the 𝓜-primes are units mod D. Say so, and say that "medium product" means exponent one, with
  exactly j distinct 𝓜-primes per block for the j of (3) at the step in question. That j has a>1, unlike MESH's a≤1;
  nothing in §4 of MESH needs a≤1, but the change should be noted.
* **F3.2** Either define W_D as the maximum over dyads and classes and delete "uniformly in the choice of dyad and class",
  or define a per-(dyad, class) count and note that the bound is for the maximum. At present it reads as both.
* **F3.3** Replace "on each primary cyclic factor of the unit group some k-minor is a unit at that prime" with the
  Smith-normal-form statement: on ℤ/l^e the image has order ≥ l^{e·rank_l A} ≥ l^{ek}. Also call the map "the
  homomorphism `g↦(∏_col g_col^{A_{r,col}})_r`", not "the power map A". Note that 2|φ(D) always, so l₀=2 is always a
  candidate; this is harmless.
* **F3.4** "max over prefixes": say whether the empty prefix is included (it is in MESH (1), giving Δ≥0). Either choice
  works with max(1,·), but write it down.

## 3. The exact theorem and its scope (§0, §1) — HOLD

* **F1 (required, major form).** The §0 Result and Label assert "any fixed number of strict whole-debt decreases follows
  from (Q)…" and label it CONDITIONAL. At this pin only §§1–4 exist. Nothing proves the invariant (2) at i≥2, the step
  b_{i−1}→b_i, the use of (Q), or minimality at the new levels. §1 cites "§8" for the difficulty of (Q), and the label
  cites "§§1–7 below"; both are dangling. Until §§5–8 exist and are reviewed, the theorem must carry the label
  **Assessment / proof pending**, with only §3 (PROVED rel.) and §4 (PROVED rel. the z131 inputs, unreviewed) labelled
  as proved. The commit message's word "checkpoint" is not visible to a reader of §0.
* **F2 (required, scope).** The phrases "fixed small menu", "predetermined set" and "all the banks may be fixed in
  advance" must say what is fixed and what grows. The menu is the set of divisors of D_{i−1}. It is fixed for each p
  before the chain is built, but it has size 2^{d_{i−1}}=exp(Θ(w^.991/(log w)^{2i−2}))=L^{o(1)}, which grows with p, and
  the multipliers s_i range freely over (S/2,S] with S=L^{λ+o(1)}. This is not a fixed finite menu in the FRONTIER §3/§6
  sense, so the fixed-menu barriers (fixed slices, covers and witness menus failing infinitely often) are neither
  contradicted nor evaded. Add one sentence saying so.
* **F3 (required, scope).** Add "numerically vacuous", as MESH, MANY and THREE do. Replay 5 shows that (4) alone needs
  log w of order 10⁴–10⁵ for r≤5. That is a necessary condition, not an onset.
* **Theorem algebra.** The algebra is consistent. There are r+1 pairs (credit, debt) and r strict drops: H>4b₁ and
  b_i<2X_i=X_{i−1}/2<b_{i−1}/2. The credit for g|D_{i−1}|b_{i−1} is Gd=g·(b_{i−1}s/g)=b_{i−1}s. The last-debt count
  `X L^{−I₀−o(1)}` follows from (2) at i=r, since D_r=1 and wδ_r=o(w). All of this is subject to §§5+.
* **Launch (§2).** I verified it: MESH (1)–(3) give a profile with ν-mass ≥exp(−O(w^.98)), and then I−Δ≪w^{−.02}.
  MESH §5's Cauchy argument at a≤1 gives I≤I₀+O(w^{−.01})=I₀+O(δ₁), and the count follows from W≤e^{wΔ+O(w^.9)} with
  Δ≤I. For i≥2 the corresponding inequality has a=1+δ_i>1. That is §§5+, and MESH §5's displayed inequality was stated
  only for ½≤a≤1, so it needs restating there.
* **Growth rates (§2).** I checked (3), (4) and (5) exactly as stated: α_i, δ_i and σ_i interleave correctly; B_i=O(w^{α_i})
  since 𝒟(1+δ)∼δ²/2; S=L^{λ+O(δ_i)}<L; log D_{i−1}=o(wδ_i), which needs α₂=.985 against .991 at i=2; and P lies in the
  INTERSECT (9) M-range. (4) is asymptotically correct, but its third comparison is the binding one (replay 5).

## 4. The role of (Q) — sharpest observation

* **(Q) is trivial for small M and is only ever used where it is not.** Since Q≤XL^{−20000}, the rounding error O(1) per
  q, summed over ≤2Q/φ(K) primes, is ≤8XL^{−20000}/φ(K). That already meets the bound when M≤L^{18999}. So all of (Q)'s
  content sits at large M.
* In the intended use (Idea, §1), M contains the classes of c mod P for P|F_g(c), and q≈n/P≈4b_{i−1}s/P. Then
  2X/(Mq) ≤ X/(X_{i−1}S) ≪ L^{−λ+o(1)}. So **every application of (Q) is in the regime where each class mod Mq holds at
  most one c**. In that regime (Q) is an equidistribution statement for the roots of x²≡−4pg (mod q), averaged over
  primes q≡v (K), inside an interval of normalized length ≍1/S. The discriminant is ≫q^{20}.
* That regime is outside Duke–Friedlander–Iwaniec/Tóth-type results, whose error terms grow polynomially in the
  discriminant. It amounts to equidistribution of Heegner-point abscissae in a cusp region of measure about p^{−.45}.
  So the note's statement "open, with no proposed proof" is right and should be stressed.
* **Required (F4):** §8, when written, must (i) state this short-regime reading explicitly; (ii) give the
  random-model/Poisson heuristic; (iii) say whether (Q) is implied by any standard hypothesis (GRH alone? I see no route);
  and (iv) state the precise subrange of M, K and Q actually used, so that the hypothesis can be weakened to it. Replay 4
  found no falsifier in either regime.
* Minor points on the statement of (Q): say "for this p, with an absolute implied constant". Note that q>Q≥X/Z>Z≥M,K,
  so q∤MK and the CRT main term is exact. The condition "no coprimality of M, K" is fine.
* (Q) is genuinely absent from §§3–4. In §4, though, the class modulus in (10) grows from 4su to 4suD, with D=L^{o(1)}.
  This is an adaptation of the uniformity of SIDESTEP §§6–7 and INTERSECT (9), not a citation, and it needs its own
  review check (**F5**, required: list it in §0 among the "adaptations" alongside the Hughes internals).

## 5. §4 spot checks (no defects found)

* **Sign algebra.** (g/n)=1 because n≡−1 mod each l|g and n≡3 mod 4. Also (−1/n)=−1 and (p/n)=(n/p), since
  p≡1 mod 8, so (−pg/n)=−(n/p). (E,n)=1 holds because the primes of E lie below 2w²<S.
* **Counts and exponents.** (9) is correct, including m_{gg′}, where both splittings give 2^{−2J}. The identity
  Sm=2^{d}E^{−1}e^{−B−σ} holds. The spacing exponent is right: d/20 failures at w^{−.04} each against an entropy of
  .018 log w per failure gives a net of about −.0011·d·log w. The interval fit holds: nE2^{−J}e^{σ/2}≍Xe^{−σ/2}.
* **Inputs.** (10)'s M- and x-ranges match INTERSECT (9) (p^.049–p^.051, exp(L/e^{3w^.98})…exp(L/e^{.5w^.98})).

## 6. Required fixes, by location

| id | location | fix |
|---|---|---|
| F1 | §0 Result/Label, §1 theorem | mark the theorem *proof pending (§§5–8 absent at this pin)*; label only §3/§4 as proved; remove the dangling §8 and "§§1–7" references or write those sections |
| F2 | §0 Result, §1 "fixed small menu" | the menu is fixed per p but has size L^{o(1)} growing; the s_i are free in (S/2,S]; not a FRONTIER fixed-menu object |
| F3 | §0 Scope | add "numerically vacuous": (4) alone needs log w ≳ 10⁴–10⁵ at r≤5 |
| F4 | §8 (to write) | the short-interval reading of (Q) in its use, the heuristic, the known-results gap, the exact subrange used |
| F5 | §0 Label, §4 (10) | list the 4su→4suD modulus extension as an unreviewed adaptation |
| F3.1–3.4 | §3 | quantify D (any D≤L^{C}); define W_D as a maximum; state the Smith-normal-form image bound; settle the empty prefix |

Triage: NULL (agree). STATUS delta: none. Promoting (Q) to a STATUS §2 TARGET is premature until §§5–8 exist and pass
cross-review.
