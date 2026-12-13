# Cross-lab hostile review R2c (Claude Opus): z103 `notes/z103/FOURIER.md` §§11–13 and the wording fixes, at b3c89aaf8

Reviewer: Claude Opus 5.5. Audit only; no new results were originated.

**Assigned material.**
- `git diff 0a16be139 b3c89aaf8`: a single commit that changes the note only, with no scripts or data.
- Reviews read against: R1 (`70ac7b4b0`), R2 (`dd184a045`) and R2b (`65b0d3a8d`).

**Limits.** STOP was absent at the start and at the end. I ran only bounded throwaway checks, kept in `/tmp/z103c`, under `timeout` and
`ulimit -v`.

## 0. Verdict

**ACCEPT, with two small required fixes (a label and one hypothesis restated). I found no mathematical error.**

* **Required wording fixes from R2/R2b.** All are applied:
  - the §0 Result now carries the "relaxations at programmed examples with `L/a≡−a`" scope;
  - the §0 Review line cites all three reviews;
  - §7 states that the actual lower hit is `a+bd≡0 mod 43`;
  - §8 records `C=a` and `a+L/a≡0`;
  - §9 adds the vacuous upper bound in (1) and states that E=3 is derived, not computed;
  - §10's case split now reads `b₀=3, l≥1`.
* **§11, fibre parity (7).** Correct. So are its completeness relative to the proper tests and the reduction of any strict joint gain
  to (7). The whole-window limit at 3361 is correct: I replayed it directly.
* **§12.**
  - The common-cross-spectrum construction is correct within the stated masks.
  - The completion lemma is correct.
  - The claim that it applies to the §§9–10 families is correct, for k=1 and k=3, 4, 5, all checked.
  - The falsifier identity `D·Re E_{μ₀}χ(q)=H_q−2|X|` is correct (1059 random instances).
* **§13.** The carry identity, the bound (8), `E₀=Σn_g²−4s` and the win criterion `4s>Σ(n_g−n/D)²` are all correct.
* **Triage.** METHOD-CX, STATUS delta none (agree).

| item | verdict | check |
|---|---|---|
| (7): involution `g↦ℓ/g`, one candidate fixed point per fibre, parity, negative label needed | correct | 3000 random boxes, t≡3 (4) prime and composite: formula = direct count of complementary-hit classes |
| ≤`2^{ω(t)−1}` candidate fibres | correct | `G=⟨−1⟩×ker χ_J` |
| completeness: under proper feasibility every hit is a complementary unitary pair; exactly two representatives per hit class | correct | re-derived: a strict-block 2×2 with `χ(u′/v′)=−1` violates the PSD test |
| "any sound joint condition failing ⇒ (7) pays on some box" | correct (decision statement only, as stated) | |
| §§9–10 caught by (7) though D even | correct | §9: fixed classes `x^{−2}`, `yx^{−2}` (pairs `(av,cb)`, `(a,L/a)`) |
| I box positive label; whole-A complementary hit ⇔ `pf+b+d=4fbd` (S₁ = II₁) | correct | algebra |
| 3361 has no II₁ solution | correct | note's range `b≤29` **and** a wider brute force: none |
| "other 26 Mordell II₁ zeros to 10¹¹" | consistent with `notes/z84/GEOM_LATTICE.md` §7.2 (27 in 𝔐) | citation only |
| `L=K/e` identities; I needs `(e/p)=−1` | correct | §4 label lemma |
| §12 aligned classes `vd`, `L/(vd)`; fixed only if d fixed (v²=1) | correct | |
| §12 signed-lift feasible system and reflection average | correct (lower proper PSD not imposed, as stated) | |
| completion lemma (μ ≥ μ₀ atomwise ⇒ all proper and cross constraints) | correct | |
| §§9–10 completion μ (μ₀ of mass 6/7 plus 1/(7k) on coordinate characters at z=1) passes every proper block | correct | model k=1,3,4,5: min eigenvalue ≥ −1.3e−11 (float) |
| falsifier identity | correct | 1059 (box, q) instances satisfying the hypotheses |
| carry: `e′=e+st`, `j=er+sL+srt`, `C\|j`, `C\|r`, `t\|p+4ed²`, `d\|j`; j=1 is B1 window form; I uses `pj`; mixed `C\|tt′−1` | correct | algebra; B1 window form "A\|K_m, A≡−1 (mod m)" |
| §13: `K′=K(1+rt)` / `K(1+rpt)`, upper miss since `2L<t′`, \|R\|=W=n, (8) by Cauchy | correct | |
| `E₀=Σ(a_g−b_g)²=Σn_g²−4s` and the win criterion | correct | `E₀` equals `Σ(a−b)²` numerically at three boxes mod 355 |

## 1. §11 in detail (the main new claim)

**The fixed-point argument.**
* `G=⟨−1⟩×ker χ_J`, because χ_J(−1)=−1 when t≡3 (4). So `H≅ker χ_J`, and `H[2]` has order `2^{ω(t)−1}`.
* The map `g↦ℓ/g` preserves `A_L` (complementation) and maps the fibre over y to the fibre over `ℓ_P/y`. A fibre is preserved iff
  `y²=ℓ_P`.
* Squaring is bijective on O, so each preserved fibre has exactly one candidate fixed point.
* An involution on a finite set has a fixed point iff the set size is odd.
* At a fixed class, d and L/d are projectively equal with label product χ_J(L)=−1, hence opposite. Conversely, any complementary hit
  is a fixed class.

**Completeness (hidden-assumption check).** The argument needs only the 2×2 lower PSD block test, and holds for any `D_B≥1`.
* Opposite non-complementary columns `u′,v′` (after cancelling the gcd) lie in the strict block `u′v′`.
* The test vector `(1,1)` gives `0≥4D_B`, a contradiction.
* Hence `u′v′=L`, and then `g=gcd(u,v)` divides both `u′` and `v′`, so g=1.

So "passes proper tests" here means *feasibility of the relaxation*, not knowledge of the actual f. That is the right reading, and it
makes the "sound joint condition" corollary valid.

**Cost.** (7) needs the projective divisor images of the box, i.e. its factorization. The note says it does not bound the cost of
obtaining `D(y)`.
* **R1 (recommended):** the §0 phrase "fibre parity (§11) detects any strict gain" should read "detects any strict gain on boxes with
  feasible proper systems, once their divisor images are known".

**Whole windows.**
* I rows have `4K≡1 (mod t)`, so a positive label.
* A rows: a complementary pair gives `b+d=ft` and `p=4bd−t`, hence `pf+b+d=4fbd`. This is exactly S₁/II₁ with `(a,b,c)=(b,d,f)` as
  in GEOM_LATTICE. Also t=4bd−p is automatically ≡3 (4) and prime to p.
* **3361 replay.**
  - The bound `b≤29` follows from `p≥(4b−2)d≥(4b−2)b`.
  - No `(b,d,f)` exists in the note's range.
  - A wider brute force (b<200, d<3000, f<60) also finds nothing.
* Conclusion: at 3361 every whole row with a feasible proper system actually misses, so no sound joint condition can fail on whole
  rows. **Correct**, and correctly scoped: it does not cover strict subboxes, and it does not rule out a proper test paying (§6).

**F1 (required, label).** §11 relies on two inputs that the §0 Label ("finite Fourier analysis, Dirichlet, Sion") does not cover:
- a finite computation at 3361 that has no replay script;
- for "the other 26 zeros", the CERTIFIED census of `notes/z84/GEOM_LATTICE.md` §7.2.

Add to §0: "3361 / II₁-zero statements CERTIFIED (inline finite check; rel. GEOM_LATTICE §7 census)". Either add the five-line check
to a replay script, or say that it is inline.

## 2. §12 in detail (counting and PSD hidden assumptions)

**Signed-lift system.**
* Under proper feasibility every nonfixed occupied class has a unique sign: any opposite pair would be complementary, i.e. fixed.
* The forced residues `vd`, `L/(vd)` are divisors, and are fixed iff d is fixed (v²=1).
* The ±1 lower function on occupied classes:
  - matches the occupancy used to define `W_s`;
  - gives +1 on all aligned classes;
  - gives ≥ −1 elsewhere and 0 off the lower support.

  So every forced bound `2r_s−W_s` holds.
* Rank-one cross spectra give the cross PSD, also jointly across several upper rows on the lcm modulus. Its spectral measure is a
  probability with the cap (triangle inequality).
* Averaging with the reflected function keeps everything convex and restores `Z(s)=Z(1/s)`.

Two hidden assumptions are made explicit by the note and confirmed:
- the lower proper PSD tests are **not** imposed in this first construction;
- the forced bounds are only the §9 mask family (`s=v`, `v|L/C`, `v²≡1`). Other forcing patterns are outside the claim ("with these
  masks").

**Completion lemma.**
* `f₀`, the signed lifts with 0 on X, has odd spectral subprobability of mass `1−|X|/D` by Parseval.
* With `μ≥μ₀` atom by atom: `|η|²≤μ₀ν≤μν`, the zeros on X contribute `0≥−1`, and adding `μ−μ₀` to the lower diagonal keeps the joint
  Gram matrix PSD.

**Correct.**

**Even-D families.**
* `X=x^{−2}Y` with `|X|=2^k`.
* `f₀` equals the signed divisor histogram, whose transform is `2P_L`.
* `|P_L|²=4^k·7` exactly on (trivial ρ, z≠1), giving mass 6/7, and the per-character mass `2^k/h` respects the cap `D/h`.
* Adding `1/(7k)` at `(ρ_i,1)` completes the measure to 1.
* The case checks hold:
  - l≥1, b₀=3: `2^l(k−l)/k≥1`;
  - l=0, b₀=3: J/7;
  - b₀=1,2: `I−ss*/7`, plus J/7 when l=0;
  - b₀=0: 6/7 ≥ 4/7.
* Leakage is zero because the support is the whole projective group, and `H_q=D` makes the upper bound of (1) vacuous.
* My numerical check of all proper blocks with this μ, for k=1,3,4,5, confirms the case analysis.

**F2 (required, restate the hypothesis).** "The lemma applies throughout the even-D families §§9–10 …, whatever genuine private upper
rows one adds" should say **"… whose forced lower points avoid X"**.
* The domination half holds for those families.
* The X-avoidance half fails for the very comparisons of §§9–10, since `a∈C` is fixed (`a∈x^{−2}Y`). The section's last sentence
  hints at this, but the headline sentence reads as unconditional. This is exactly the hidden-assumption risk in the §12 counting.

**Falsifier.**
* With `H_q=D_q` every overlap edge is supplied by `A_{L/q}`, and genuine lifts agree on it.
* Each fixed class has one outgoing edge (from the representative without q) and one incoming edge (from the representative with the
  full q-power).
* `qX∩X=∅` makes these 2|X| edges distinct.
* So `D·Re E_{μ₀}χ(q)=H_q−2|X|`, while the unused mass restores at most |X| and (1) demands `H_q`.
* I verified the identity on 1059 random instances satisfying the hypotheses, including q of exponent 2.
* The note correctly labels this a conditional obstruction to the completion argument, not a win. In §§9–10 it does not apply, since
  `H_q=D≠D_q` there.

## 3. §13 (free carry)

* The identities `K′=K(1+rt)` (A) and `K′=K(1+rpt)` (I) hold.
* `2L<t′` gives an injective upper image and a genuine miss.
* With `C=L`, `|R|=W=n`, and (3) with the exact upper ν gives (8) by Cauchy.
* By orthogonality on odd characters, `E₀=Σ_g(a_g−b_g)²`, where `a,b` count same-sign and opposite-sign representatives. Under proper
  feasibility this is `Σn_g²−4s`.
* Hence the win criterion `4s>Σ(n_g−n/D)²` holds, independent of r.

All correct.
- `m` need not be coprime to t, since reduction `(ℤ/t′)^×→(ℤ/t)^×` is onto anyway. Optional to mention.
- "No variation of r changes it" is correct.

## 4. Fixes

**Required:**
- **F1 (§0 label / §11).** Label the 3361 and II₁-zero statements CERTIFIED (inline finite check; rel. GEOM_LATTICE §7.2 census), and
  add or describe the replay.
- **F2 (§12).** Add the X-avoidance hypothesis to "the lemma applies throughout the even-D families … whatever genuine private upper
  rows one adds".

**Recommended:**
- **R1.** Qualify the §0 phrase "fibre parity … detects any strict gain" with "on boxes with feasible proper systems, once their divisor
  images are known".

Nothing here supplies a hit at an unprogrammed p. §13's Decision correctly records that there is no universal pressure, and the scope
statements about 3361 (a limit on strict joint novelty, not an ES counterexample) are right.
