# Hostile review B of z131 REGISTER at `bb6b9af85` (Opus, cross-lab on Astra work)

Object: `git show bb6b9af85:notes/z131/REGISTER.md` (§0–§4, 74 lines). The diff `a0563abc2..bb6b9af85` contains no REGISTER scripts or data, so the review covers the note alone. Later commits on `side-agent/z131-register` (e.g. `9954448e2`, the separate §5 "anchor in h") are **not** reviewed.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (partial transfer input) is correct. STATUS delta none is correct. I found no CLAIMED proof and no major flaw. The two new ingredients survive a line-by-line attack:

1. the shared `C=−ν` digit, handled by subtracting a common-bit synthetic mean;
2. arbitrary band weights `ξ(a)` in the unmasked square (§2).

The fixes required below concern form, scope wording and pins.

## 1. Coverage

**Read against source.**
* REGISTER §§0–4 in full.
* INTERSECT at `23d29bcd8`, in full.
* WIDE at `a772426e7`, §§1–2 and §7. I diffed §§2–3 and §7 against INTERSECT's pin `643c46606`: they are **byte-identical**.
* Hughes `h.txt` / `h.pdf`. The SHA-256 `a30be129…5bda` matches the WIDE §0 pin. I read pp. 24–37: (4.4), Lemma 25, (5.2)–(5.6), Lemma 26 in full, (7.1)–(7.2), the Cauchy step and (8.1), the σ-randomisation on p. 31, Lemma 31, (8.3)–(8.5), (8.10)–(8.15).

**Replayed by me.** Scratch was `mktemp -d` → `/tmp/tmp.6ZnbVP0wwW`. I used `uv run --offline --no-project`, `ulimit -v 2000000`, a single process, and each run finished in under 90 s.
* **Exact one-point law (§3).** At r=19, ν=3, a=5, D=7, I enumerated all `r(r²−1)` pairs (P,Q) of determinant `Dν(a−b)`. This covered every b≢a and every nonzero C.
  * `Pr(t=C)` equals `(r−1)²/[r(r²−1)]`, or `(r−1)(2r−1)/[r(r²−1)]` exactly when `b(C+ν)=aν`. There were 0 mismatches.
  * At `C=−ν`, the first side hitting forces `t′=−ν`. The pair (k,k′)=(Q₂,P₂) is then exactly uniform on units².
* **Joint total variation against the shared-bit synthetic experiment (§3).** I computed the full observations (class, k, m, h) on both sides, with 4 marks including −ν, for r ∈ {13,17,23,29} and all b.
  * Outside the excluded classes, `r²·TV` stays bounded: 6.2, 11.45, 11.33, 11.26. At r=13 the class −ν coincided with a mark.
  * Inside them, `r·TV ≤ 5.6`.
  * The number of excluded classes is at most 13.
  * By component, the dominant terms are the shared cell (≈−1.9/r²), the single cells (≈+1.2/r²) and the simultaneous non-shared synthetic cells (≈−1/r²). So the TV really is O(1/r²) with a bounded constant, as claimed.
* **Hand checks:**
  * the example's mark algebra;
  * the fixed-field affine congruences at C=−ν;
  * the exponent arithmetic of §4;
  * the WIDE §7 (7) moment bound for non-multiplicative ξ.

**Not checked.**
* INTERSECT §§4–5 (frame lift, degree-B truncation, CRT/Lemma 35 transfer) beyond the substitutions REGISTER makes. Those sections carry earlier Opus reviews, all ACCEPT-WITH-FIXES: `2bbf5f77d`, `023796247`, `1ddaadda8`, `b4d006bef`.
* Hughes Lemma 27, the (8.6)–(8.9) transfer, and the GRH/Lemma 29–30 inputs, beyond the absolute-bound domination REGISTER invokes.
* WIDE §2.2 parameter checks.
* Any downstream application.

## 2. Substance, line by line

### 2.1 §3: the local law and the `C=−ν` digit (correct)
* **Why the shared digit matters.** The Cauchy square in h shares h. Since r∤ab, the event `t≡−ν` ⇔ `r|h` ⇔ `t′≡−ν`. INTERSECT's comparison with independent digits would therefore have TV of order 1/r at **every** b. Summed over r, that is ≍w, which is not small. The note says this explicitly (last sentence of §3), and it is the correct diagnosis.
* **The repair is sound.** The repair subtracts `𝔼_W ξ_W(a)conj ξ_W(b)`, where the common bits W are shared by both copies.
  * The identity `𝔼_syn[F(a;·)conj F(b;·)] = 𝔼_W ξ_W(a)conj ξ_W(b)` holds by conditional independence given W.
  * Hence `|𝔼H| ≤ 2·TV(real, synthetic)`.
  * The model law is a product over r, since the `g_r` are independent and the edge is fixed. The synthetic law is also a product. So the TV is at most the sum of the per-prime TVs. I confirmed all of this numerically (§1).
* **Correction of INTERSECT.** The local count rightly replaces INTERSECT §3's `r/(r²−1)`, which is wrong.
  * INTERSECT's simultaneous-hit classes also **omitted the forced-zero class** `b(C+ν)=aν`. At that class a single hit has probability ≈2/r, so the TV there is O(1/r), not O(1/r²).
  * REGISTER's list `C,C′∈{marks,0}` contains it, so REGISTER is correct where the INTERSECT pin was not. INTERSECT was later fixed in `92b2e8b0c`.
* **The mean-sum bound holds.** The bound `2^K∑_r(r^{−2}+1/(Yr))` holds, including for r>4Y, where at most one b lies per class.

### 2.2 §4: the fixed-field count and the constants (correct)
* **At C=−ν.** If Q₁=0, then t′=0, which forces `t+ν≠0`. If Q₂=0, then t=0. When both are units, the h-coefficient is Q₁Q₂≠0 and the constant is `−νDa≠0`. For t′ the test is the same event.
* **Tests per prime.** The count rises from 6 to 8 per prime.
* **Exponent arithmetic.** I re-derived each constant:

| quantity | value |
|---|---|
| hit probability | ≤16/r per prime (the stated 24/r is a safe overestimate) |
| per free prime in (7) | `4·24/r=96/r`, so `e^{192w}=L^{192}` |
| per active prime in (7) | `32^i = 8·4` |
| truncation tail | `(1+3^{T₁})(192w)^{T₁}/T₁! = exp(−6.4·10⁶w)` |
| squared tail in (8) | `4(9/1000)^B e^{384000Rw}` with `B=10⁸Rw` gives `≤L^{−4.7·10⁸R}`, below the required `L^{−10⁷R}` |
| active-set term | `Y^{−.1}(32B)^{T₁}`, negligible since `T₁log B≍w^{1.86}≪exp(w^.7)≤log Y` |

* **Richer observations.** At a fixed `g_r`, the richer observation is a deterministic function of (P,Q,a,b,D). The subset inversion and the frame lift therefore do not depend on how rich the observation is.

### 2.3 §2: arbitrary ξ(a) in the unmasked square (correct, and the most consequential new step)
I attacked whether multiplicativity of ξ is used anywhere besides moving σ to the endpoints. The Hughes text says remark (1) needs only that ξ is "a diagonal unitary on a joined pair". Point by point:

* **Kernel factor.** Put the factor `ξ(a)conj ξ(b)` on the joined edge. In Hughes (4.4), a is `∏(G′∖G)` and b is `∏(G∖G′)`, so the factor is a function of the unordered joined pair.
* **Lemma 26.**
  * T is block-diagonal in the first J (shared) entries.
  * Within a D-block, ξ(a) is a function of the column variable and conj ξ(b) of the row variable. These are exactly two more bounded diagonal multipliers, next to √(Ym(a)) and 1good, around E₀.
  * In `U*TU`, all (J!)^K ordering pairs of a joined pair give the same (a,b), so the pull-back produces exactly the ξ-weighted unordered matrix.
  * T^enl−T is bounded absolutely.
  * Interval and line partitions only produce boundedly overlapping blocks.
* **Dirty parts, bad states, shared primes, the (8.6)–(8.9) transfer.** Every place uses |kernel| or path coefficients that depend only on lists. The factor ξ has modulus ≤1 and is a function of lists, so all of these are unaffected.
* **(8.12).** The bijection pairs the kernel's (a,b) with the Cauchy-square pair exactly as before, and w(a,b) does not depend on ξ.
* **Major arcs.**
  * Hughes (8.15) does use multiplicativity: it extracts the band-1 prime.
  * REGISTER correctly switches to WIDE §7 (7), the Markov bound on the j-th moment. That bound needs only `|c_n|≤(j!)^K(e^{O(K)}/Y)^j` and `∑_b|coef|≪1`, together with the p-twisted β.
  * The (8.13) factorisation `Q₁(t)Q₂(s−t)` needs only that `ξ(a)conj ξ(b)` is a product in a and b, which it is.
  * I checked the moment bound by hand. INTERSECT §2 bullet 3 already did the parameter check.
* **Sanity check against the trilinear-form heuristic.** One could pick ξ(a) to align the phases of the inner sums S_a. This does not break the claim, because the bound is an operator-norm (Gram) statement for the vectors T_a(h). The minor-arc estimate is uniform in two-sided multipliers, and the major arcs are killed by the conductor at p, not by ξ.

### 2.4 §1: the application example (correct)
* **The marks.**
  * `r|c` ⇔ `t≡−u`;
  * `r|n_u` ⇔ `t≡s−u=−ν`, using `ah=s n_u` and r∤as;
  * the quadratic in t gives two classes;
  * `t=0` on the quadratic ⇔ `r|1+64pg₀s²`.
  * The four classes are nonzero and pairwise distinct, apart from harmless coincidences such as `r|1+64pg₀u²`, where a single class then carries both meanings.
* **The reciprocity readings.**
  * `(g/k)` is genuinely new, because k mod r at a c-hit is uniform.
  * At a c-hit, h mod r equals `−s/a`. So `(g/(h/s))` is in fact a function of a, g and `h/s mod 4`. That is consistent with the note, but it shows the reading is cheaper than advertised.
  * The two-unobserved-primes caveat is correct.

## 3. Required fixes, by location

1. **§0 Label, pins (form).**
   * `INTERSECT 23d29bcd8` and `WIDE a772426e7` are **not ancestors** of `bb6b9af85`. The `[INTERSECT](INTERSECT.md)` and `[WIDE](WIDE.md)` links are therefore dead in this tree. Give `git show <hash>:notes/z131/…` pointers.
   * Record that WIDE §§2,7 are identical at `643c46606` (INTERSECT's pin) and `a772426e7`.
   * Cite INTERSECT's own §3 fix `92b2e8b0c` and its ACCEPT-WITH-FIXES reviews.
2. **§0 Result / §1 (scope wording).**
   * "All four variables modulo that prime" oversells the result. At a hit, m, h and a mod r are functions of (C, k, a), so the only genuinely new residue is **k mod r**. Say so.
   * "Mark divisibility of h" means only `r|h` for r∈𝓛. It uses one of the four marks at r (C=−ν) and gives nothing about larger divisors of h.
3. **§0 Result (completeness).** State §2's uniform bound for the unmasked square with arbitrary `|ξ(a)|≤1` as a result of its own, with its scope: minor arcs as in Hughes, major arcs only via the p-twisted β and WIDE §7 (7). This step goes beyond INTERSECT and beyond Hughes's remark (1).
4. **§1 (statement hygiene).**
   * Require the marked classes to be **distinct**.
   * Fix the overloaded symbols:
     * g is used for β's twist `(−pg/k)`, the Jacobi numerator, `g_r ∈ SL₂` and `g₀`;
     * P is used for the "known factor" and for the position P;
     * k′ is used in `h/s=Pqk′` and for the second copy's k.
5. **§1 (k mod 4).** "Otherwise split into classes" changes the β modulus to lcm(d,4). State that it must stay within INTERSECT's `d≤L^10`, or allow `4d`.
6. **§3 (one-line justification).** Add `𝔼_syn[F conj F]=𝔼_W ξ_W(a)conj ξ_W(b)`, which holds by conditional independence, and `|𝔼H|≤2·TV`. Say explicitly that the excluded-class list with `0` repairs the forced-zero omission in INTERSECT (4) at the pin. The note currently says only "local count replaced".
7. **§0 Review.** Mark cross-review owed until the reviews are integrated.

**Optional.** Add a small exact replay script for the §3 local law and joint TV, as in my §1. It is the natural falsifier for this note. The generic F1–F4 screens do not test it.

## 4. Labels and triage
"PROVED relative to Hughes proof internals as adapted (CORREL/WIDE/INTERSECT), GRH, unrefereed" is honest and adequately scoped. "Not a consequence of Hughes's theorems as stated" is correct. Triage NULL / STATUS none is appropriate. This is an off-diagonal input with no third strict drop and no ES consequence, and the note claims none.
