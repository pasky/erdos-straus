# Hostile cross-lab review: COLLIDE §3 (z131), commit `2daf8c8ce`

Reviewer: Claude Opus (Pi side agent z131-rcollidec). Author: Astra. Object: `notes/z131/COLLIDE.md` at `2daf8c8ce`.
The diff `3bea408ac..2daf8c8ce` touches only this note: the §0 Result/Label/Triage edits and the new §3. No scripts or data changed.

**Verdict: ACCEPT-WITH-FIXES.** The §3 construction is correct; I checked every step by hand and replayed the coupling exactly on a toy example. No CLAIMED proof, and no major flaw.
The fixes concern scope and wording. As written, a reader can take "local marginals through `X L^200`" to be facts about integers `c∈V`. They are not facts about those integers, so the barrier's reach must be stated more narrowly.
Triage: **METHOD-CX / BARRIER-SCOPED**. Merge it into the eventual z131 FRONTIER §6 line on HARMONIC (6); do not give it a new line. STATUS delta: none (agree).

## 1. Coverage

**Checked line by line:**
* COLLIDE §3, including the statement, bullets, caveat paragraph and full proof.
* The §0 edits.

**Cross-checked against HARMONIC at `e42962d7c`:**
* §1, line 38: `g|b` squarefree, `g≤G_*`, `n|F_g(c)`, `n≡−1 mod 4g`, one representative per (c,g).
* §4: the definition of R(c), the rule `gcd(n₁,n₂)|g₁−g₂`, and (6) `∑_{c∈V}R(c)(R(c)−1)≪X L^{2κ+.16}`.
* §6: the statement of the Γ bound only.

**Not checked:**
* COLLIDE §§1–2: the sign lemma, the private prime `q>√X L^100`, the gap deletion and the supply count `X L^{κ−.0003}`.
* COSINE, WIDE, CORREL, and the HARMONIC §6 proof.
* Whether §2's population is literally the one counted in HARMONIC §6.

§3 uses only the following properties from §2, which I took as given:
* each `n_i=P_i q_i`, with q_i the unique prime above Q and exponent one, and `P_i≤8√X L^−99<Q`;
* `n_i∈[2XL^σ−1,8XL^σ]`, `n_i|c_i²+4pg_i`, `n_i≡−1 mod 4g_i`, n_i odd, `(n_i,pg_i)=1`;
* g_i squarefree with `exp(L^.515)<g_i≤G_*`;
* the representatives are distinct pairs (c,g), and their number is at least `X L^{κ−.0003}`.

**Replay.** I ran an exact toy replay of the coupling (scratch `mktemp -d`, uv + scipy linprog, one process, under 1 s, `ulimit -v 2 GB`):
* Setup: a 3×4 bipartite graph with q∈{11,13,17}, nine edges, and distinct residues at each q. I set δ to the maximum load, solved for a distribution on matchings with marginals `1/(δq)` using an LP over all matchings, and applied the "uniform outside incident residues" rule both on E and off E.
* Result: every coordinate is uniform mod q to within 3·10⁻¹⁷. `E Z = T = 0.67997`. `E[Z(Z−1)] = 1.0835 ≥ (EZ)²/δ−EZ = 1.0153`.
* The script is not committed, per the task constraint. It is reproducible from the description above.

## 2. Line-by-line audit of the proof (all OK unless marked)

1. **τ₀ discard.**
   * There are `≪XL²/L^10` values of n with `τ₀(n)>L^10`, using `∑_{n≤8XL}τ₀≪XL·log(XL)`.
   * A representative is a retained pair (b,s), so there are at most J≤L of them per n.
   * The cost is therefore `O(XL^−7)`, against a supply of `XL^{κ−.0003}`. OK.
2. **Conditional bound on D_g.**
   * For ℓ|P_i with `ℓ^a∥P_i` and `ℓ^e∥d`, e>a: `−4pg` is an ℓ-unit. The root is simple, so the lift of c_i is unique and the probability is `ℓ^{−(e−a)}`. When e≤a the probability is 1.
   * For odd ℓ∤P_i: ℓ∤pg gives at most two roots. ℓ∥pg (using g squarefree and p∤g since g<p) gives one root at e=1 and none at e≥2.
   * At ℓ=2, P_i is odd (n_i odd), and `x²≡−4pg mod 2^e` has at most 8 roots whether g is odd or `2∥g`.
   * So the bound `8·2^{ω(d′)}/d′` is right. Summing over `j|P_i` gives `≪τ₀(P_i)(log Q)²`, which is stronger than the stated `L^8`.
   * Markov at `L^30` then gives a failure probability of `O(L^−12)`. OK.
3. **Residues at q.** Two edges at q with the same residue would give `q|4p(g−g′)`. That is impossible, since `q∤4p` (q<n<p) and `0<|g−g′|<G_*<Q<q`. The q-load is at most `G_*/Q<δ` for large p. OK.
4. **g-load.**
   * Edges at g come from retained active i. For these, `P_i|C²+4pg` and `P_i<Q`, so there are at most `D_g≤L^30` values of P.
   * For each P, q lies in one class mod g, since `Pq≡−1 mod g`, and in a range of ratio about 4 with q>Q. That gives `∑1/q≤3/g+1/Q`.
   * So the load is `≪L^30 exp(−L^.515)<exp(−L^.51)`. OK.
   * The onset is astronomically large, roughly `L^.51·.005·log L>30 log L`, i.e. `L≳10^7`. The note's "no effective onset" is honest.
5. **"At most `L^31` active labels per edge".** The count is right, but the stated reason is wrong.
   * The real count: fixing (q,g) leaves at most `L^30` values of P_i. With n_i fixed, c_i is fixed mod P_i by activity and is one of at most 2 roots mod q.
   * c_i is then unique in V because `n_i>|V|=Y`. Since representatives are distinct pairs (c,g), there are at most `2L^30` labels per edge.
   * "Including the multiplier choices" is not the reason: there is one representative per (c,g), whatever s is (fix F4).
6. **E T.** `P(active)=1/P_i` and retention is `1−O(L^−10)`, so `E T≥(1−o(1))L^−31∑1/n_i≥L^−31·L^{κ−σ−.0003}/8≥L^−34`, using σ<.534 and κ>.005. OK.
7. **Coupling.**
   * The scaled loads `x_e=1/(δq)` lie in the bipartite matching polytope, so a matching law with these marginals exists. The graph is finite.
   * On E (probability δ), each incident residue gets probability `δ·1/(δq)=1/q`.
   * Each non-incident residue gets `[δ(1−deg/(δq))+(1−δ)]/(q−deg)=1/q`.
   * So, conditional on the small coordinates, each single q-coordinate (with fresh higher digits) is Haar.
   * Any modulus `≤XL^200=Q²` has at most one prime factor above Q, so the uniformity claim follows. OK, and it matches the toy replay.
8. **Moments.**
   * `E[Z|E, small]=T/δ` and Z=0 off E, so `E Z=E T` and `E Z²≥(ET)²/δ`.
   * The step from `(EZ)²/δ−EZ` to the claim needs either `EZ≥L^−34≫δ` together with monotonicity of `x²/δ−x` on `x≥δ/2`, or `EZ≤1`. The second holds: `#reps≤XJ`, so `EZ≤∑1/n_i≤1`. This step is unstated but trivial (F5).
   * Matched representatives satisfy (3) because P_i and q_i are coprime, and R≥Z. So `E[R(R−1)]≥L^−68 exp(L^.51)−1≥exp(.5L^.51)`. OK.

## 3. Challenges to the marginal and coupling claims (substance)

**C1 (main, scope). The hypothesis class excludes the actual object.**
* The law of `c` uniform on V is not uniform mod m for any m>|V|=Y. In particular it is not uniform at any individual test (3).
* Every `n_i≥2XL^σ−1>Y`, so the integer probability of (3) is `1[c_i∈V]/Y`, not `1/n_i`. The ratio is about `L^{σ+.0002}`.
* So "exact marginals through `XL^200`" are not facts about integers, nor a relaxation of them. The model shows that no argument from Ẑ-local premises can give a Haar analogue of HARMONIC (6). It does not show that an integer argument using the true information fails.
* The true information includes: c∈V, the archimedean coincidence `c_i=c_{i′}`, and uniformity only below about `Y·L^{−A}`.
* Collisions in the model come from CRT-gluing representatives with **different** integers c_i. Such collisions cannot happen at any integer c, because R(c) counts only representatives with `c_i=c`.
* For integers, (6) is a deterministic statement about the finite set {(c_i,g_i)}. Its whole content is archimedean. The note concedes this ("not an integer c in V…", "says nothing against short-interval compatibility"), but §0 and the §3 heading should say it as a premise, not only as a caveat (F1).

**C2. The "multiplicity restrictions" add no strength.**
* At a common formal C, distinct g already forces distinct q (C1's residue argument, audit step 3).
* `gcd(n_i,n_{i′})|g_i−g_{i′}` holds for every law on Ẑ, since it is a statement prime by prime.
* So "even with distinct q as well as distinct g" and "the gcd and disjointness rules … hold automatically" are automatic, not extra constraints the construction meets (F3).

**C3. Novelty and priority.**
* The phenomenon itself is already recorded: one-large-prime marginals do not control pair events at modulus `>Q²`. See FRONTIER's "marginal-only transfers → scoped blindness" (`BREADTH_Z45.md` §15, z50). See also the exact-marginal laws of `notes/z80/BEYOND_34.md` §16 and `notes/z83/BEYOND34_MOMENTS.md` V/D.
* HARMONIC §4 already says the disjointness "is not a CRT saving on c".
* The genuinely new, problem-specific content is quantitative: the possible inflation is governed by the **g-side load** `≈L^30/g`. So the `g>exp(L^.515)` restriction of HARMONIC §6 is exactly what lets a marginal-respecting law concentrate.
* This is worth one clause in the FRONTIER line. It is not a broad barrier.

**C4. Normalization.**
* "(6) there, normalized by |V|" compares `|V|^{−1}∑_c R(R−1)≪L^{2κ+.16+o(1)}` with a model moment whose per-representative probability is `1/n_i`, not `1/|V|`.
* The mismatch is a fixed power of L, which `exp(.5L^.51)` absorbs, so the conclusion "not even a fixed power of L is forced" stands.
* The mismatch should be stated (F2).

**C5. Label.** §3 depends on the heavy inputs only through the §2 properties listed in §1 of this review. Its own proof is elementary plus the bipartite matching polytope theorem. A scoped label is clearer, e.g. "§3: PROVED (elementary + matching polytope) rel. the §2 representative properties". This is optional.

## 4. Required fixes, by location

* **F1 (§0 Result, sentence 2; §3 first paragraph).**
  * State that the law is on Ẑ (formal C).
  * State that the uniform law on V fails the stated marginals at every modulus `>|V|`, including every test (3).
  * Conclude that §3 rules out only purely local (non-archimedean) inference of a Haar analogue of HARMONIC (6). It is not an obstruction to integer proofs of (6), and it formalizes the HARMONIC §4 remark.
* **F2 (§3 caveat paragraph).**
  * Replace "(6) there" with "HARMONIC §4 (6)". The antecedent is ambiguous: §2's last "there" refers to HARMONIC §3.
  * Note the `1/|V|` versus `1/n_i` normalization factor `≍L^{σ+.0002}`.
* **F3 (§3 second bullet).** Say that distinct q and the gcd rule are automatic in every Ẑ-law for distinct g, so they are not additional restrictions.
* **F4 (proof, "including the multiplier choices").** Replace with the correct count: at most 2 lifts of c_i mod q, with c_i unique in V since `n_i>|V|`, and representatives distinct (c,g).
* **F5 (last line).** Add "since `E T≥L^−34≫δ`" or "`E Z≤1`".
* **F6 (§0 Triage).** Use METHOD-CX / BARRIER-SCOPED, and cite BREADTH_Z45 §15, z80 BEYOND_34 §16 and z83 BEYOND34_MOMENTS as precedents for exact-marginal laws. At export, merge into the z131 HARMONIC-(6) FRONTIER §6 line.
* **F7 (§0 Review).** Point to this file.

## 5. Falsifiers and labels

* The §0 screens F1–F4 concern §§1–2 and are unchanged by §3. §3 makes no claim at specific small primes, so it has no numeric falsifier.
* The only way it could fail is an algebra error in the coupling, and the exact toy replay rules that out.
* "No effective onset" is correct and necessary, given the estimated onset `L≳10^7`.
* Nothing in §3 bears on ES itself or on the third drop.
