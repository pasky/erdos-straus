# Hostile cross-lab review: z133 EXIT at `a5d17cd09`, §§8–10 and the new §0 text (Opus, B)

**What I read.** I read `git show a5d17cd09:notes/z133/EXIT.md` in full. `git diff e87f2450f..a5d17cd09` touches only
`notes/z133/EXIT.md`, with 80 added lines: the §0 "Extension" and "Label (§§8–10)" paragraphs, and §§8–10. There are no
scripts or data for EXIT in this range. I read the dependencies at their interfaces only:
* FALL §§0, 5–6 and 8 at `a7d4abc1f`, with `git diff 8e5b3c8a8 a7d4abc1f` for §§5–8;
* BLIND §1, Theorem A, on the working tree;
* the earlier review of §§1–7, `REVIEW_EXIT_OPUS.md` (`18f4fbca1`).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§8–10. There is no CLAIMED proof, and no ES or
prescribed-p payment is asserted, so I raise no alert. The fixes concern framing (the two-level clause is idle, and the
one-level hypothesis is heuristically never met), pins and links, and the §0 Review and Triage lines.

**Triage.** I agree with NULL for STATUS. §§8–9 give a sufficient-condition transfer and §10 a planted nonvacuity example.
Neither is a BARRIER or a RECORD. STATUS delta: none. The FRONTIER §6 METHOD-CX line for §6 is unchanged by this commit.

## 1. Line-by-line checks of §8 (selection for any `B≤L^a`)

* **Case split.** If `e=ℓ≤L^.00002` and `T=L^.0002`, then `e≤T^.1`. If instead `e=1` and `T=L^.00001`, then
  `2T<L^.00002<ℓ`, so every candidate t is positive and `e′=1`. Both cases are correct.
* **The t-class.** Take t with `t≡1 (4)`, t a nonsquare mod e, and `t≢−p (e)`. Then `(e/t)=(t/e)=−1`, so `(e′/t)=(p/t)`,
  so `−p/(4e′)` is a square mod t. The class is nonempty because `(e−1)/2≥5` nonsquares are available. Here `ℓ≥11`,
  since hard primes are squares mod 8, 3, 5 and 7.
* **Supply of t.**
  * The main term is `T/(e log²T)`. The sieve errors are at most `T^.3·√T log²T=T^.8 log²T`, which is negligible because
    `e≤T^.1`.
  * The linear lower sieve has `s=.3/.1=3>2`, and its product over `l|B, l≤T^.1` is `≫1/log T`.
  * Large primes `l|B` cost `ω(B)(T/(4eT^.1)+1)` with `ω(B)≪log L`. Against the main term this is a factor
    `(log L)(log²T)/T^.1→0`, because `T^.1` is a power of L.
* **(12), large sieve.** The multiplicative large sieve over prime moduli `t≤2T` gives a total of at most `(R+4T²)N`.
  Averaging over `≫T/(e log²T)` eligible t, the ratio to `N²` is `≪e log²T log R/T→0`, using `T²=L^.0004=o(R=L^.005)`.
  Parseval gives `Σ_c(n_c−N/(t−1))²=o(N²/t)`, and `N/t→∞`, so only `o(t)` classes have at most one representative. Since
  `−p/(4e′)` is a square, the pairs `{c₁, c/c₁}` with `χ_t(c₁)=−σ` number about `t/4`. At most `o(t)` of them are blocked,
  so a pair of distinct r,s exists. This is correct.
* **Signs and (3), (11).**
  * `(r/q)=(q/r)=(−p/t | r)=σ·(t/r)=σ·(−σ)=−1`, and likewise for s, so `(rs/q)=1`, and v is a nonsquare mod r and s.
  * At e, both cases `e≡1` and `e≡3 (4)` give `(e/q)=+1`, because `(−p/t|e)` comes from `(p/e)=−1` and `(t/e)=−1`.
  * At `l|B`, `v≢1` iff `t≢−p (l)`, which is imposed.
  * `v≡3 (4)`.
  * `D|x` and `B|x` hold separately.
  * `Z≡(p/4)/(−p/4)=−1 (t)` and `(Z/q)=(p/q)·1=−1`.
  * `t∤x`, because `x≡p/4 (t)`.
* **Sizes.** `D≤4L^.01002` and `M≤16·L^{a+.01002}`, both as claimed.
* **q-supply.** All twists are nonprincipal, with conductor at most `pML^.026`, so each intersection has error `O(√Q L)`.
  The projection coefficients sum to at most 1. The exponent comparisons are `2.516<2.519` in row 1 (margin `L^.003`,
  which beats the log factors) and `25.276<27.489` in row 2. The sieve has `s=.026/.012≈2.17>2`. (3) covers `r|M`, and
  `(q−1)/2` is odd.
* **Controls (EVIDENCE), replayed.** I used `mktemp -d`, `ulimit -v 1e6`, `timeout 45`, uv and trial division. Both rows
  hold:
  * p is prime with `p≡1 (840)` and `p≡2 (11)`, so **ℓ=11 is the actual least nonresidue**;
  * `(p/13)=+1,−1` respectively, `(p/5)=(p/37)=+1` and `(p/q)=−1`;
  * `q≡v (8140)`, and `v` mod (5, 37, 11) is (3, 17, 10), none equal to 1;
  * q and `(q−1)/2=1451` are prime;
  * `B,D|x`, the values of Z match, `Z≡12 (13)`, `(Z/q)=−1` and `(D/q)=1`;
  * `j=236,104`, and the exact rational identity gives `4/p`.

## 2. Line-by-line checks of §9

* **Test 1.**
  * The primes of the sublist that are not in D divide Z, are distinct from q (`Y<Q`), and are distinct from t
    (`t∤x`).
  * If `H⊇U`, then `−Z∈U⊆S`, which gives `d|Z`, `a=Z/d≡−1 (k)`, credit x and debt 1. This uses `1∈S`.
  * Projection: if `π_q(H)` contains the squares, raising to the power `φ(t)` puts U inside H. This works because the
    prime factors of `φ(t)` are below `2L^.0002<L^.012` and so do not divide `(q−1)/2`. Otherwise the index has an odd
    prime factor of `(q−1)/2`, which exceeds `L^.012`. The GRH count is then `Y/L^.012+√Y log²(qY)=O(L^.998)`.
  * Outliers: `Y^j<q` holds (`2.02<2.98`, `48.48<48.5`), so the N multipliers are distinct mod k, and
    `Σ_h|hS∩S|≤|S|²` gives growth by a factor `3/2`. The multi-summand Kneser bound with the stabilizer of S gives
    `s≪(k log k)^{1/(j+1)}`, that is `L^{.9934}` in row 1 and `L^{.9898}` in row 2. Hence the outlier weight is
    `o(L^.998)`.
  * The contradiction with the threshold `L^.999` follows. The constants are uniform in B.
* **Test 2.** Two levels have `|x−x′|≪L^{48.501}`, and their gcd divides the difference. Abc then gives
  `rad(x)rad(x′)≥p^{1−o(1)}`. Unpaid levels have small-prime weight at most `L^.999=o(L)` each. This is correct, and
  uniform.
* **Cardinality `O(L^.011)`.** Bonferroni gives `3L^{1.01}−O(L^{.022}log L)>θ(Y)~L^{1.01}`. This is correct, and it
  applies to all direct `k≤L^{48.501}`.
* **Multiplicity.**
  * Each half has weight at least `L^.999/2−O(log L)`, which beats `O(L^.998)`, so the support of each half contains U.
  * `|G/U|=2φ(t)`.
  * The minimal-atom argument is right: the minimal atom does not decrease without growth of the support and at most
    halves with growth, and there are at most `2φ(t)−1` growth steps. So at least `2^{n−2φ(t)+1}` subsets have product
    in U.
  * Products are distinct by unique factorization, and the largest denominator `px(a+1)/k` separates distinct a.
  * Hence `exp(Ω(L^.999/log L))` triples. This is correct.
* **Use after FALL.**
  * Linked case: `H,b≤ℓ^{5+o(1)}` and Ankeny gives `ℓ≪L²`, so `B=Hb≤L^{20+o(1)}<L^{21}`.
  * Row 1: `.45/5=.09` and `.45/10=.045`.
  * Standalone case: `m=ℓ^{1+o(1)}` gives `b≤ℓ^{1+o(1)}`.
  * `Gj=(x+G)/k` holds.
  * Bounded ℓ is covered by FALL §8's combined statement.

## 3. Checks of §10 (planted realization)

* **Order of choices.**
  1. Follow a BLIND path: positive below ℓ, negative at ℓ, and `1 mod 840` on the square prefix. Each sign has measure
     1/2, which exceeds `2/D_q`.
  2. Freeze the digits mod `lcm(1..F₀)` with `F₀=L₀/20`. These cover `ℓ<L₀/50`, all primes of n and m except ℓ (which
     lie below ℓ), and t, r, s.
  3. Run FALL §5 at an auxiliary prime, and add its digits mod n, m, `ℓ²` and every 4B.
  4. Choose t, r, s per b. σ is +1 because `2R<ℓ`, and the tests on p are frozen.
  5. Choose a distinct q per b, in `(1.2Q₀,1.8Q₀)⊂(Q,2Q)` and rough to `2L₀^.012`.
  6. Choose p to be a nonsquare mod each q.
  7. Choose the z primes, with p prescribed mod each z.
  8. Apply GRH PNT at a modulus `≤e^{(.05+o(1))L₀}`. The error `e^{L₀/2}L₀²` is far below the main term
     `≥e^{.949L₀}`.
* **Consistency.** All moduli are disjoint or consistent:
  * the z lie in `(Y₀/2, 3Y₀/4)`, above F₀, avoid nm and every B, and differ from q;
  * each q exceeds B and m.
* **Positivity.** `(p/z)=(−tq/z)=1`. The weight is `2L₀^.999·log(Y₀/2)>L^.999`.
* **Count.** The number of b is `2^{ω(m)}=L₀^{o(1)}`.
* **Periods.** Every ET class of period at most F₀ is avoided by the frozen path. `c=1/25` works because
  `L/25<L₀/20`.
* **Assessment.** The deduction is correct relative to its inputs. It is, however, a nonvacuity check by construction: the
  payment could equally have been planted directly by CRT. It adds no prescribed-p information, as the note says.

## 4. Critique and required fixes

**R1 (framing, §0 Extension sentence 2, and §9 item 2).** The two-level clause is idle in the same way as F1 of the
earlier review. It is test 1 combined with the unconditional abc bound `rad(x)rad(x′)≥p^{1−o(1)}`, and it yields no
payment instance that test 1 does not already yield. §9 admits this ("forces the one-level condition somewhere"), but §0
presents it as a new consequence. Required fix: add to §0 that the payment criterion is test 1, and that the two-level
form is test 1 plus abc. Also delete or justify "For this test use all divisors, not just small-prime products" in
§9.2: the proof uses only test 1, which uses only small-prime products.

**R2 (scope; §7 "Remaining gap" is not updated for §§8–10).**
* *Heuristic.* A Chernoff estimate with `λ≈log V/log Y` shows that a level meets test 1 (distinct primes `≤L^{1.01}`
  with total log weight `>V=L^.999`, i.e. at least about `L^.999/log L` distinct small prime factors) with heuristic
  probability `exp(−L^{.999−o(1)})`. Over all `≤L^{49}` direct levels, the expected count at a prescribed p is therefore
  `o(1)`, superexponentially so. Similarly, test 2 needs a Y-smooth part of size `p^{δ/2}` at some level, which has
  heuristic probability `≈p^{−δ/2.02+o(1)}` per pair, so pairs at a prescribed p are again expected not to exist.
* *Consequence.* The `O(L^.011)` upper bound in "Significance" is therefore far from binding. §§8–9 are sufficient
  conditions that are heuristically never met at generic p, which is why §10 has to plant them.
* *Required fix.* Add one or two sentences to §7, or at the end of §9, stating this, so that a reader does not take
  "accept every request `B≤L^21`" as progress toward a prescribed-p payment.

**R3 (pins and links).**
* §0 Label (§§8–10) says "FALL §§5–6,8 as pinned above", but only §8 is pinned (`8e5b3c8a8`). Pin §§5–6 as well. I
  checked `a7d4abc1f`, where the §5 statement now includes `(−g/ℓ)=−1` and the scope sentences are revised; nothing that
  EXIT uses changed.
* `notes/z133/FALL.md` is absent from the tree at `a5d17cd09`, so all FALL links dangle. This is carried over from the
  earlier review. Merge onto a base that contains FALL.

**R4 (§0 Review and Triage lines).**
* The Review line should cite `REVIEW_EXIT_OPUS.md` (`18f4fbca1`), which covers §§1–7 at `e87f2450f`, and this review,
  which covers §§8–10 at `a5d17cd09`.
* Triage should name §§8–10 explicitly as NULL.
* F1 and F2 of the earlier review (§§1–5: the abc coupling is idle, and the label should be split) are not yet applied
  at `a5d17cd09`.

**R5 (§10 label, minor).**
* Add the ET Prop. 1.9 chart description (via BLIND's inputs) to the label.
* Add CHARGE §3 to the label as the source of the "strict lock inequalities hold uniformly at `p∈(e^{L₀},2e^{L₀}]`"
  step. That step is asserted from "all retained sizes are polynomial in ℓ", and I checked it only at that level (see §5).

**Minor.**
* §0 now has two Result-like paragraphs and two Label paragraphs. That is acceptable, but a single §0 Result line per
  AGENTS would be cleaner.
* No replay script is committed for the §8 controls; cite this review's replay or add a script.

## 5. Coverage and what I did not check

* **Checked by hand:** every displayed congruence, sign, exponent and size inequality in §§8–10, including both rows
  of the table. Also: the large-sieve averaging, the Kneser and growth steps at general j, the cardinality and
  multiplicity arguments, the FALL size bookkeeping (`ℓ^{5+o(1)}`, `2^{ω(m)}`), and the §10 modulus budget and its order
  of choices.
* **Replayed:** both §8 control rows (script in a scratch dir, under 1 s, under 1 GB).
* **Not checked:**
  * the internals of FALL §§5–6 and 8, beyond their statements and the digit-dependence used in §10;
  * the CHARGE §3 lock hypotheses at the final p in §10;
  * the BLIND proof (only Theorem A was used);
  * the explicit GRH, large sieve and linear sieve constants;
  * the external Lean status of GRH and abc;
  * §§1–7 (covered by the earlier review);
  * priority.
