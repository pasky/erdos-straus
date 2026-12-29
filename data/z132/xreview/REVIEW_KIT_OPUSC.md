# REVIEW_KIT_OPUSC — hostile cross-lab review of z132 KIT §§5–6 at `d08def5d9`

Reviewer: Claude Opus (side agent z132-rkitc), independent of the Astra author.
Object: `notes/z132/KIT.md` at `d08def5d9`, i.e. the diff `99b57a0c9..d08def5d9` (§0 Result §§5–6, the Triage line, new §§5–6).
This commit adds no scripts or data. I read §§1–4 and CUT (`31da71e96`) §§1–2, 4 for the interfaces that §§5–6 consume.

**Verdict: ACCEPT-WITH-FIXES (minor, form and wording).** I found no mathematical gap in §5 (the tensor or "product of
characters" lemma) or in §6 (both attempts), for any support size j. The fixes are about notation and precision.
No CLAIMED proof of ES. No major flaw.

**Triage: NULL is correct.** This is a quotient-only partial transfer with no full-group hit. STATUS delta: none (agree).

## 1. What §§5–6 claim, restated

* **§5:** Take banks of a common size n, with overlap D, `ρ≫1/l` and `log n≥w^1.2`. Take a law β on odd `B≤2X⁴` with
  `Ω(B)≤2·10⁶w` and prime-divisibility probabilities `≤exp(−cl/w)`. Give per-B lists of at most J characters. Suppose the
  law of the inducing primitive character in each list position has atoms `≤e^{−h}`, with `c′l/w≤h≤l`, and suppose
  `r=⌈10l/h⌉` satisfies `r log J≤(log n)/8`. Then (8) fails with probability `<w^{−3}` under β × (bank weights).
* **§6:** In the §1 banks outcome there are two cases.
  * **A=1:** If half the §2 pairs at `Y=X²` have `I(B′)<n_*`, the order-`≤exp(w^.1)` statement holds for the original
    §1 banks against these B′.
  * **A=2:** Otherwise those B′ become destinations with banks of size `n_*`. Fresh earlier arrivals at `X⁴` then give
    the statement up to order `exp(10^−26 l/w³)`.

## 2. §5 line by line

1. **Jensen.** `P(all r fail at common i)=E_i f(i)^r ≥ (E f)^r > w^{−3r}`. ✔
2. **Coprimality deletion.** `P(z | B_k, B_m) ≤ Σ_z β{z|B}² ≤ max_z β{z|B}·E ω(B) ≤ 2·10⁶w·e^{−cl/w}`. Over `r²` pairs
   this is `o(w^{−3r})`, because `r=O(w)` and `l/w ≫ w log w`. ✔ (In my onset table the A=1 case has `w≈40`.)
3. **Pigeonhole on position tuples.** The tuple is chosen **globally**, by maximizing the aggregate probability over
   `(B_1..B_r,i)`, not per bank. So ν depends only on the B's, which is exactly what (3) requires (ν fixed while the
   bank varies). ✔ This is the crucial point, and the note states it ("not any test based on i").
4. **Primitivity and conductor.** A product of primitive characters with pairwise coprime conductors is primitive with
   conductor equal to the product (CRT). The bound `(2X⁴)^r≤e^{l³}` holds because `r log(2X⁴)=O(wl)`. ✔
   Toy check (b2): 274 products over 6 conductor tuples, 0 non-primitive by brute force.
5. **Many-to-one assignment (conductor collisions).** For a given ψ of conductor d, a tuple `(χ*_1..χ*_r)` with ψ as
   product is fixed by assigning each prime-power factor of d to a slot. Then `χ*_k` is the restriction of ψ. This gives
   `≤ r^{ω(d)} ≤ r^{2·10⁶rw}` assignments. Since the r positions are fixed and the `B_k` are independent,
   `ν{ψ} ≤ Σ_assign ∏_k P(χ*_k=a_k) ≤ r^{2·10⁶rw}e^{−rh} ≤ e^{−10l+o(l)} ≤ X^{−9}`. ✔
   Toy check (b3): over 2,998 `(d,r)` cases the number of ordered coprime factorizations is `≤r^{ω(d)}`, with 0
   violations. Restricting ν to coprime tuples where the positions exist only lowers the atoms. ✔
6. **Character phases.** "Failure" means `|avg_{A_i∖{q|B_k}} χ_k| > 1−w^{−4}`. Choosing `c_k` as the mean phase gives
   `avg |χ_k−c_k|² = 2−2|avg| < 2w^{−4}`.
   * Unimodular telescoping gives `|∏z_k−∏c_k|≤Σ|z_k−c_k|`. By Cauchy, normalized by n, the deviation is
     `≤ r√2 w^{−2}=o(1)`.
   * On `q∤∏B_k` the primitive and imprimitive values agree.
   * Primes that divide some `B_k` cost `≤ r·2·10⁶w/n`. There ψ may be zero, or nonzero but bounded, as the note says.
   * Hence `|avg_{A_i}ψ|≥1/2`. ✔
   * Toy check (c′): 20,000 conditioned random trials, 0 violations of `|avg ∏| ≥ 1−r√(2ε)`.
7. **Markov and (3).**
   * `P(E) ≤ 4∫Σ_i(n/W)|avg_{A_i}ψ|²dν ≪ (l^{11}/√n)(1+√(N X^{−9}))`, and `N≤X⁴`. ✔
   * Inside (3), my own GRH count is stronger than the note's: `|⟨u_χ,u_ψ⟩|≪l^{5.5}/√N`, from `log²(MQ)≤5l⁶` and
     `N≍Q/l`. The note uses `l⁹`, which is safe. ✔
8. **Contradiction.** With `r log J≤(log n)/8`, we need `(3/8)log n > 11w + 3r log w + O(1)`. This holds because
   `r=O(w)` and `log n≥w^1.2`. ✔

**§5 is correct.**

## 3. §6, first attempt (A=1), all support sizes

* **Parameters.**
  * `V=2l`, `Z₀=e^{2·10^{−6}l/w}`, `J′=⌈l/(50w)⌉`, `log P′=.04l`. This is in §2's range `2l≤V≤10⁸lw`. ✔
  * The §2 GRH margin is `(P′+8L³²)L²/√Q′ ≈ X^{−.94} ≤ e^{−.8l}`. ✔
* **(10).**
  * B′ lies in `D′=2^{J′}` classes mod P′. For d coprime to P′ this gives `≤D′(Y/(P′d)+1)` values (CRT).
  * The multiplicity is `<n_*`. The conditioned pair mass is `≫N′D′/l`, with `N′≍Y/(P′l)`.
  * Hence `β{d|B′}≪n_*l²(1/d+P′/Y)`. ✔
  * Toy check (e): 768 cases of the CRT count, 0 violations.
  * Every `d|B′` is coprime to P′, since B′ is `Z₀`-rough and `P′`'s primes are `≤2l²<Z₀`.
* **Ranges `Z₀^j≤d<Z₀^{j+1}`.**
  * `j≥1`, since every nonprincipal conductor is `>Z₀`, by roughness.
  * `j≤log(2X²)/log Z₀≈10⁶w`, so the stated `2·10⁶w` is safe.
  * `ω(d)≤j`, since every prime is `>Z₀`.
* **Atoms in each range.**
  * The atom of `χ*` at a position is `≤β{cond|B′}`.
  * At `j=1` we need `.6j log Z₀ ≥ .005 log Z₀+2w+O(1)`; onset `w≈21`. ✔
  * The `P′/Y=e^{−1.96l}` floor is below `e^{−h}` for all j, because `.4j log Z₀≤.8l` on non-empty ranges. So
    `h=min(l,·)` never actually reaches l.
  * The note states the atom bound as `≤e^{−h}`, but (10) only gives `≪`. Absorb the constant, e.g. by using `.39`
    (fix 4).
* **List size.**
  * There are `≤(1+ω)^j` supports.
  * For each order `o≤K₁`, each local cyclic factor has `≤o` characters of order dividing o, so `≤K₁^j`; summing over
    orders gives one more factor `K₁`.
  * So `J=(1+2·10⁶w)^jK₁^{j+1}` is a valid bound.
  * Toy check (b4): 95 cases (5 odd moduli incl. `9·25·7`, `K≤12`, all j), 0 violations, worst ratio .21.
* **(7) for every j.**
  * `r=⌈1.25·10⁷w/j⌉=O(w/j)`, since `j≤2·10⁶w`.
  * `r log J ≤ (C w/j)(j log w + (j+1)w^{.1}) = O(w^{1.1}) = o(w^{1.2})`. ✔
  * I checked the extremes `j=1`, `j≈w` and `j=j_max`. The largest value is `≈2.5·10⁷w^{1.1}`, so the onset is
    `w≈2·10⁸³`.
  * This is still below §1's own onset. The §0 inequality `4·10¹⁰(log w^{1.2})²<w^{.05}` needs `w≈e^{770}≈10³³⁴`. So
    the existing "numerically vacuous" scope covers it.
* **Hypotheses of §5.**
  * `ρ≫1` from (1).
  * `X^{.9}<Q=32X/P<X⁴`.
  * The prime bound follows from (2), with a factor 2 from conditioning, or directly from (10).
  * `Ω(B′)≤10⁶w`.
  * `log n≥w^{1.2}`.
  * The lists are B-determined.

  ✔
* **Union.** Over `≤2·10⁶w` lists the failure is `O(w^{−2})`. ✔
* **Coverage.** A quotient of order `≤K` has only characters of order `≤K`.
  * The odd-subset coefficient is `∏((1+χ)/2)−∏((1−χ)/2)`, with absolute value `≤2e^{−n′/(4w⁴)}`, and `n′=n−O(w)`.
  * The P factor and the class `m≡−1 mod 4g` work because units mod 4g square to 1.
  * Toy check (a): over 200 random unit vectors with `n≤12`, the identity holds to `2·10^{−16}`, and the bound is never
    violated.
  * The Type II second level of CUT (2) at `b=b_i`: `k₁≡3 mod 4` follows from `p≡1 mod 8` and `m≡−1 mod 4g`, without
    `4g|b`. I re-derived `x₁=HV`, `(V,b)=1`, credit H, debt b. ✔

## 4. §6, second attempt (A=2)

* **Bank structure.**
  * The destinations are the B′ with `I≥n_*`.
  * Chunking into banks of size `n_*` keeps `≥½` of each B′'s mass.
  * The q′ overlap is `≤2D′` globally, so `ρ≫1/l`. ✔
  * `Q′=X^{1.96+o(1)}`. ✔
* **Fresh §2 at `Y=X⁴`.**
  * `Z₀=e^{4·10^{−6}l/w}` and `Ω≤10⁶w`.
  * Every nonprincipal conductor is `>Z₀`, so by (2) the atoms are `≤2Cl/Z₀≤e^{−10^{−6}l/w}`. ✔
  * `r=⌈10⁷w⌉`.
  * `r log J≈10^{−11}l/w ≤ (log n_*)/8=1.25·10^{−9}l/w`. ✔
  * `K₂^{1+2·10⁶w}=e^{≈2·10^{−20}l/w²}≤J`. ✔
  * The contradiction step has onset `w≈46`.
* **Bridge.**
  * `P′` is a unit mod B″, since `2l²<Z₀`.
  * `m=P′∏q′` divides `B′²+4pg′`, and `m≡−1 mod 4g′`.
  * `log m=O(n_*l)=L^{o(1)}·l=o(L)`, so the CHARGE §3 size conditions hold.
  * The g of the fresh application is irrelevant to the bridge. ✔
  * The note's claim "no `4g|b_i` needed" is correct (see the k₁ class check above).
* **Conclusion.** (6) only pushes the obstructing character's order above `K₂`. The note states no full-group hit. ✔

## 5. §0, labels and scope

* **Result (§§5–6).** Accurate: `X,X²` or `X²,X⁴`; `K₂=exp(10^{−26}l/w³)`; no full-group conclusion.
* **Label.** Correct. The inputs are GRH (characters of log-modulus `≤2l³`, uniform standard bound), CRT, Markov and
  Jensen (elementary), and §§1–4. No Hughes outside the §1 diffuse branch.
* **Scope.** Correct, and the onsets above are subsumed by §1's.
* **Falsifier screens F1–F4.** Unaffected. §§5–6 use primality of p only through §2 and CUT. The arrivals B′ are only
  rough, never prime, and nothing is predicted at 4545, 131, 241, 409, 2521 or 3361.

## 6. Required fixes (by location)

1. **§6 second attempt and (9).** The name B′ means the `X²` arrivals, which become destinations, and also the fresh `X⁴`
   arrivals (in "actual earlier arrivals `X₀²<B′<2X₀²`" and in the "Class and size checks"). Rename the fresh ones B″
   (and their first arrow `H″`), and say which population each "B′" refers to.
2. **§6 first paragraph.** "satisfying §1's first-arrow and divisibility conditions" contradicts the later "need not
   have `4g|b_i`". State it as: `Pq|b²+4pg`, `Pq≡−1 mod 4g`, and `4g|b_i` only for A=1.
3. **§5 (7).** "Put r=…, r log J≤(log n)/8": make explicit that the second clause is a hypothesis. Also state
   "for p large in terms of c, c′".
4. **§6 first attempt, atom bound.** (10) gives `≪`, not `≤e^{−h}`. Replace `.4` by `.39`, or allow an absolute
   constant in §5's atom hypothesis.
5. **§6 headline "(5) covers".** Say "with `S⊆A_i∖{q|B′}`".
6. **Triage parenthesis.** "§§5–6 supersede the scales of §§1–4" holds for the order-`≤K` quotient statement only.
   §4's "any list of `n^{.1}` characters without order restriction" is not reproduced in case A=1 (it is, with a
   larger J, in A=2). Reword accordingly.
7. **Form.**
   * Remove the process remark "The director suggested…" or move it to a footnote.
   * Avoid reusing Ω, which is both CUT's set of b and the prime-factor count in §6. Use `Ω(·)` or write `Ω_mult`.
   * Update "Review: none" with this file.

None of these changes a statement or a proof step.

## 7. Coverage, and what was not checked

* **Hand-checked:**
  * §5 completely.
  * §6 both attempts, including every support size j (the extremes and generic j), (10), the list sizes, and the bridge
    class, credit and debt algebra.
  * The interfaces to (2), (3) and §1 (1).
  * (3)'s proof, including the HS identity `LHS=N tr(AC)/W`, `‖A‖≤D` and the diagonal and off-diagonal split.
* **Replays.** Scratch scripts in `mktemp -d` (`/tmp/kitrevC.*`), not committed; uv; `ulimit -v 2 GB`; <90 s each; one
  process. Results:
  * (a) odd-subset Fourier identity and bound: 200 trials, 0 failures.
  * (b1) conductor formula against brute force: 722 characters, 0 mismatches.
  * (b2) primitivity of products: 274 products, 0 non-primitive.
  * (b3) assignment count: 2,998 cases, 0 violations.
  * (b4) list-size bound: 95 cases, 0 violations.
  * (c′) tensor deviation lemma: 20,000 conditioned trials, 0 violations.
  * (e) CRT count behind (10): 768 cases, 0 violations.
  * (d) log-space onsets, as quoted above.

  These toys test the elementary components, not the asymptotic statements.
* **Not checked:**
  * CUT §§2–4 under the new `Z=w^{1.2}`, `T=e^Z`, beyond §1's stated parameter list. The bank alternative (1) does not
    depend on this, but the diffuse alternative does.
  * The internals of §2's sieve, the t test and the cosine-product claim, beyond the scale checks. Note the margin
    `.00347` against `.003` in `2^{−J′/2}≤Z₀^{−3000}`: it is fine eventually, but tight.
  * The GRH estimate itself, the CHARGE §3 lock, the Hughes adaptations and PRIMITIVE/WIDE.
  * Priority and novelty.
  * §§1–4 as a whole. They have never been reviewed (the note's own Review line is "none"), and this review does not
    cover them beyond the interfaces listed.
