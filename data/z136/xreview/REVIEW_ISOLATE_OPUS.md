# Cross-lab hostile review — z136 ISOLATE (`515fdaa16:notes/z136/ISOLATE.md`)

Reviewer: Claude Opus (side agent z136-risolate), reviewing GPT/Astra work. Scope: the whole note (§0–§5), which is the
only lane file in `fe0055107..515fdaa16` (no scripts or data were added). Ordinary ES only.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §1 (isolation) or in §§3–4 (doubled-word
classification, the two-prime toll, the maximum `a+b`, full signed saturation). §5 (realisation) also holds by hand,
relative to the inherited analytic inputs. The required fixes are about wording and notation, plus one false phrase in §4
("m distinct … prices"). **Not a proof of ES**, and the note claims none. Triage **BARRIER-SCOPED / METHOD-CX** is
right: one FRONTIER §6 line, and STATUS delta none.

## 1. What I checked by hand, line by line

**Setup / faces.** The slot identities hold: X `4/p−1/N=R/(pN)`, Y `4/p−1/(pN)=R/N`, S `4/p−1/(pN)=R/(pN)`. The split
`Z(1+w)/R, Z(1+1/w)/R` is integral for `w≡−1, B(w)|Z`, using `(R,Z)=1`, which holds when `R<p` on X and S. A "miss" here
means only that this rule misses on that face. It is never claimed as an ES failure, and the primes are ★-soluble anyway.

**§1 isolation.**
* "Miss ⇒ the overdrawn prime lies in r": `|ν_q(r²/M)| ≤ 2|ν_q r|+|ν_q M| ≤ |ν_q r|+ν_q Z`, which also gives `ne≤ν_q(Z)`.
  Correct.
* Distinct singleton prime heads have distinct words up to inversion: the failing primes lie in `supp r₁ ∩ supp r₂ = ∅`.
  Correct.
* On S every reserve uses p. Every prime q of `(R+1)/4` has `(q/R)=+1`, and so does 2 when `R≡7 (8)`. Together with
  `(−1/R)=−1` this forces `(M/R)=−1`. Correct.
* Proof of (2), n=7. The pair bound `log R < Σ_col (z_i−z_j)_+ log l` is right, because a reduced `α/β>1` with
  `α≡β (R)` has `α>R`. The digit model is right: heads are disjoint, so each column holds at most one ±2. The weights are
  2 on the 6 adjacent pairs and 1 on the 5 distance-two pairs, total 17.
  * The clipped bound `2(2a+b)≤14` holds. At a=3 there are at most 7 runs, so at most one equal adjacent pair. I checked
    by hand that one equal pair serves at most one distance-two descent.
  * Unclipping adds at most the weighted out- or in-degree, which is 3. So `R<N`, and n≤6 on S because `N=(R+1)/4<R`.
* Second inequality: window length `d=⌊√n⌋`. The absolute half costs at most `d²/4` per window. The interior linear terms
  cancel, since `Σ_pos (d−1−2pos)=0`. The boundary costs `O(d³)` and unclipping `O(d²)`. Dividing by the pair count gives
  `1/2+O(1/d)+O(d/n)`. Correct.
* The X (twelve at `R≥p/3`) and Y (`O_δ(1)`) corollaries follow, with the stated two classes on X. Correct.

**§3 classification.**
* The arithmetic checks out: `N_X=T(d+1)`, `N_Y=T(Rd+1)`, `p≡d+1 (R)`, `G≡1/F (R)`, and `P≡U≡−t`.
* `(t/R)=+1`, because `R≡7 (8)` and `R≡2 (3)` give `(3/R)=+1`. Hence `(p/R)=−1`.
* The parity of `e+f`, the choice of k, and the bound `2^{7a+7}3^{b/2}H^7<R` (with `b=40a`, `H≤2^a`) are all right.
* The exponent elimination works: k=2 is excluded by j, while h=3 and k<0 are excluded by i. What remains is `(h,k)=(1,0)`
  giving `1/t′`, and `(1,1)` giving `1/t`.
* S uniqueness: `A=2^{a+2}3^bV³` is a non-square in the rich case. In the H=1 case A is a square, and the note correctly
  claims nothing there.
* Switching `(3,1),(1,3),(2,4)` gives the stated hits on the switched faces only. Correct.

**§4 saturation.**
* The block costs multiply to `3^bW·2^aW²=T`.
* The reserves `m_i, n_j` have the right residue exactly when `P≡−t`.
* Both product recipes are right, and so is the absorption bookkeeping:
  * r rows keep `P m_i`;
  * s rows get `U n_j` (valid because `U≡−t′`);
  * first r: `m₁/U`;
  * first s: `n₁/P`, using `P²≡U²≡−tU≡−t′P`.
* The blanks suffice: `a≥3m+4`, `b≥2m+4`.
* Diversity bounds: `#{B≤D}=O(D log D)` caps the number of disjoint distinct heads at `O(log p/log log p)`. The number of
  individual heads is at most `Σ_{k|Z}2^{ω(k)}=τ(Z²)`, and `Z<p²` on all faces. Correct.

**§5 realisation.**
* Pairwise coprimality of `72,V,R,F²,π` holds. So do all the unit claims at the primes of `B₀`. I recomputed
  `(R−1)/R` and `−1/R` at F, and `±(R−1)/(R+1)` at π.
* The F lift via Linnik on a class mod 5R with least representative in `(2R,5R)` is right.
* ★: `p=4·1·(2π)·J−1−2π`, with `8π | p+1+2π` because `p≡1 (8)` and `2π≡6 (8)`. This matches the FRONTIER §2.1 form
  `4uBC−u−B`.
* Least nonresidue > y, by `p≡1 (8q)` for all q≤y and reciprocity. Correct.
* Sieve:
  * The exclusions are exactly `p≡−R` (for D) and `p≡−1/R` (for G).
  * `𝔼|J₋|≤2𝔼J−μ` holds pointwise, because `J≥0` and `J₋≤J`.
  * The coefficient supremum relative to the principal coefficient, together with "each primitive character induces at
    most one character", gives at least `.6IXμ/φ(B₀)`. Primes p in `(X,2X)` do not divide the huge modulus, so χ(p)
    equals χ*(p) with no imprimitive correction.
  * The prime-square tail is `O(X^{1−δ}/B₀+√(RX))`, which is negligible.
* Constant-digit lemma:
  * The counts `≪X/(B₀w)+1` are right, and the `+1` is absorbed because `r≥X^δ>` the step.
  * At odd prime powers the group is cyclic, so `x^g=c` (1≤|g|≤4) has at most `4^{ω(R)}` solution classes.
  * The final count `(X/B₀)R^{−1+o(1)}(log X)^{b₀}` is `o` of (5), since `log R≍log X`. Correct.
  * (The `O(log X)` harmonic sum over the other primes is loose; `O(log(2/δ))` is true. This is harmless.)
* Analytic input: the displayed many-character estimate is exactly what `notes/z111/STEER.md` §4 proves on the clean
  scales of `notes/z79/WILD_ES.md` §8. That proof uses (7) from the archived MV III **draft**, and STEER has a cross-model
  review. I re-read the z79 clean-scale Landau–Page argument (doubly exponential scales, the same exceptional character
  forced at all late scales) and it is sound. I did **not** re-derive (7) or the explicit-formula bookkeeping of STEER.
  * Parameter consistency: `X^η=Λ^{1/4}`. `B₀≤R^{K′}V` with `log R≍c log Λ`, so for small c both `B₀X^η<Λ` and
    `B₀R<X^{δ/10}` hold. In the H=1 case `y!=(log Λ)^{o(1)}`. Correct.

## 2. Independent replays (scratch `mktemp -d`, uv, ulimit ≤1.5 GB, each run <45 s, single process)

The scripts were not committed, per my instructions. Their sha256 prefixes are chk `d28cce97`, real `49af4ea3` and blocks
`e17d887f`.

1. **(2) column bound, n=7.** I enumerated all digit columns in `{−2..2}^7` with at most one ±2. The maximum weighted sum
   is **17**, and **14** when clipped. This matches the note exactly, and both constants are attained.
2. **§3 classification, exhaustive in the residue model** with P and U as abstract letters of residue −t. The search ran
   over all `|e|,|f|≤2`, `|i|≤2a`, `|j|≤2b`, `B(c)|H²`, with j found by a discrete-log table. Runs:
   * `(a,y)=(1,0)` and `(2,0)`, where H=1;
   * `(70,7)`, which is exactly the rich parameters `a=10y`, `b=40a`, `H=35³`.

   Each run gives exactly **16** doubled words: `(e,f)∈{(−1,2),(0,1),(1,0),(2,−1)}` × `z∈{1/t,1/t′}` and their inverses.
   This matches (4).
3. **An actual instance**, with `H=1, a=1, b=40, R=8·3^40−1=97261323672455430407`.
   * `F=11501151524267854645627`, the first prime `≡−t (R)` above 2R.
   * d was taken in the §5 class mod `72·R·F²`. The π/★ condition and the V condition were omitted (V=1 here).
   * I searched for p, D and G all prime, which makes the constant-digit condition trivial. The first hit was at index
     k=161683: a 303-bit `p=1456656891452964147854787311881092346991724888982465686964553242756774300602455835567366912`
     `1`.
   * Checks: `(p/R)=−1`, `p≡F≡−t`.
   * Full enumeration of every w with `B(w)|Z²` on each face: X has 0 hits and 16 doubled words, Y has 0 hits and 16
     doubled words, S has 0 hits and 4 doubled words. All three faces miss.
   * Overdraw patterns: on X and Y, `{2},{3},{2,P},{3,P},{2,U},{3,U}`; on S, `{2},{3}`.
   * Switched instances (fresh d): `(3,1)` gives X 4 hits while Y and S miss; `(1,3)` gives Y 2 hits while X and S miss;
     `(2,4)` gives hits on X and Y while S misses. This confirms the switching claim.
4. **§4 block systems** in the residue/cost model, run both with external P and with P and U absorbed. Parameters:
   `(a,y)=(4,0)`, and `(10,7),(14,11),(20,13)` with m=2,3,4. These are structural only: a<10y to bound memory, and §4's
   algebra does not use `H≤2^a`.
   * Every head satisfies `r²≡−M`.
   * `B(r)B(M)|Z`, with exponent accounting including P and U.
   * The blocks partition `T` (plus P and U).
   * No block is reused within a reserve.
   * The digraph is strongly connected and has a+b heads.

   All of these passed.

**Not checked:**
* re-derivation of STEER (7) or of the explicit-formula bookkeeping;
* the fundamental-lemma constants;
* any instance with composite D or G, where the constant-digit lemma does real work;
* any rich-case actual prime;
* instances with the π/★ condition imposed;
* the optimality of "seven" in (2) (not claimed).

## 3. Challenges considered and dismissed

* *Is (1) with `B(r)B(M)|Z` even a hit?* No. It is a doubled word (`B(r²/M)|Z²`), and the note uses it only that way.
  Consistent.
* *Does the §1 bound (at most six distinct prime heads on S) contradict §2's a+b available prime heads?* No. In §2 there
  are only two distinct primes (2 and 3), and all heads share one price t, so n=1 in (2).
* *Could the p-card be a singleton head on X?* No. The only `e=2` words need `3^{b+1}` or `2^{a+1}` in M, which is over
  budget. So "p is not a head" is consistent, and in the absorbed system it is carried by `3/P`.
* *Hidden prime-tuples?* No. D and G are only X^δ-rough and squarefree, and the constant-digit property is obtained by
  counting. The independence of the two shifts is never used.
* *Exceptional zero?* It is handled by clean scales, so the result holds only on a subsequence, and the note says so
  (**not every scale**).

## 4. Required fixes (by location)

1. **§0 Result and §3 ("A marker digit ±2 overdraws its marker").** The words `(e,f)=(−1,2)` overdraw the residual
   **U** (D on X, G on Y), not a marker; replay 3 confirms the patterns `{2,U}` and `{3,U}`. Write "it may also overdraw
   the marker P or the residual U".
2. **§4 last paragraph, "m distinct noninverse prices and heads".** This is false as written: every r-head has the same
   price, `r_i²/m_i=t`. Write "m distinct heads with distinct reserves (one common price t)".
3. **§5 analytic display, quantifiers.** "There are arbitrarily large Λ and a sufficiently large absolute constant L"
   should read "There is L=L(g) such that, for the infinitely many clean scales Λ of z79 §8 (defined independently of L),
   …".
4. **Notation collisions.** Rename at least:
   * `t`: the §1 ratio r²/m versus the §3 price;
   * `m`: the reserve part versus `ω(W)`;
   * `J`: the avoidance indicator, the residual, and `(p+1+2π)/(8π)`;
   * `r`: the head versus the largest prime of J;
   * `a,b`: the descent counts in the §1 proof versus the exponents in §3;
   * `d`: the window length versus the parameter;
   * `D`: "B≤D" versus the residual.
5. **Scope.** State explicitly everything in which the construction departs from DEVIATE §3's "always pays" setting:
   signed exponents, reserves of unbounded arity (not one or two blocks), R not prime or a prime power, and the absorbed
   p-card. Also state that the note does not isolate *which* departure breaks the positive argument. Otherwise a reader
   may read it as refuting DEVIATE §3.
6. **§0 form.** AGENTS asks for a one-sentence Result. Move the remaining sentences to the body.
7. **§2 bullet "exceptional slots outside T are O(1)".** Say "at most 2+b₀ prime occurrences (p, the marker, and the
   ≤b₀ primes of D or G)".

Optional: add a replayable small certificate, such as replay 3 above, and tighten the `O(log X)` harmonic sum in §5 to
`O_δ(1)`.

## 5. Triage and labels

* The labels are accurate: PROVED elementary for §1 and the §§3–4 algebra; PROVED rel. the listed inputs for §5,
  including the STEER/MV-III-draft density (7).
* "No GRH or prime-tuples" is correct.
* Triage: **BARRIER-SCOPED / METHOD-CX**, as one FRONTIER §6 line. Suggested wording: "signed strongly connected full
  saturation on one face/label, even at the maximum a+b, need not hit; every doubled word pays a one-copy 2-or-3 toll
  (ISOLATE §§2–5, rel. STEER §4)".
* The §1 lemma (at most six distinct prime heads on S under a miss) is a reusable elementary tool. It belongs in the note
  and need not go to STATUS.
* STATUS delta: none. Agreed.
