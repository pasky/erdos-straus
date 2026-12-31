# Hostile cross-lab review: z136 AGGREGATE (Opus 5.5, reviewer B)

Target: `notes/z136/AGGREGATE.md` and `scripts/z136_aggregate.py` at `1e2342888` (diff `fe0055107..1e2342888`, lane files
only). Author: Astra. Reviewer: Claude Opus 5.5, independent of the other z136 reviews.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording, labelling and attribution only. I found no mathematical error in §§1–4,
no CLAIMED proof of ES, and no ES failure. Triage METHOD-CX / BARRIER-SCOPED agreed, STATUS delta none agreed. The work
fits one FRONTIER §6 line, merged with the z135 BRACE line (same root cause: shared or doubled words do not supply an
affordable word).

## 1. Coverage

**Checked by hand, line by line**

* Actual exit (1): `H=4xy−x−py=(RT−p)/4`, `p∤H⇔p∤T`, `gcd(H,x)=gcd(H,y)=h`, and `H|xy⇔H|h²` (checked prime by prime).
* §1 (2):
  * equivalence with common doubled words on X and S;
  * the S Jacobi sign, which forces the p-letter to appear exactly once;
  * the `4d` class description;
  * the `V=1, U=4H` equivalence with (1), and the 16/p remark;
  * all three cases of the a/V sign split, including the `u≥p` case.
* §2:
  * static exclusion: the digit grouping, erasing the largest group, oddness forcing `k=0`, q-valuation forcing `f=2e`, the
    sign forcing `e=±1` and `δ=1`, and the `D^{4/5+o(1)}` count;
  * the BV/PNT/SW bookkeeping and the cross-avoidance counts, to orders of magnitude;
  * `(W,M)=1` on X and Y for every label class (mod 8, 3, 5, 7, 11, q and other labels, and the q label against the large
    labels);
  * the rational-equality heights `Q^.8` and `Q^12.8` against `Z=Q^40`;
  * the large-group harmonic loss `O((I+1)(log P)^4(Q^{-1/20}+(log P)/Q))=o(1)` with `log P=Q^{1/200}`;
  * `M≤P^{0.8η}`, and avoiding the exceptional modulus;
  * the shape of the (G0)/(G1) relative errors at `U=P^η`, using `(1−β)log P≪1/η` for the zero;
  * that pq² is funded as root q with reserve 1/p, and that q is the unique one-prime repair;
  * both HSUPPLY §10 pivot formulas (`d<0` on X; `t=q`, `d=(T+1+pq²)/(qT)>1` on S, with p | t checked).
* §3, every inequality:
  * `uv|2h`, `R≥uvm` (using `2x≥uv≥p`), `g|m−pn`, (7) and all six congruences (8);
  * the case `U≥pV`, including the `gV≠b` exclusion and the hidden step `V≤v²≤2p`, which gives `u≤4p²` and `F≤32p⁴`;
  * the case `U<pV`, giving `v≤4√2p³` and `F<64p⁷`.

  The bound is correct (not sharp).
* The HSUPPLY §8 seed corollary: the primitive sum is a multiple of `4CJ>64p⁸` by HSUPPLY §7 (8).
* §4, separation:
  * reciprocity for all target primes (2, p and the odd primes) at markers `≡−1 mod 8p` and `≡−1` at each target prime;
  * shares stay units and ratios stay squares under pivots, since −1 is a nonsquare;
  * valuations are invariant for negative-valuation sources;
  * step 1 gives `z|W`, so exactly one leg is divisible by z, and the odd-valuation leg is invariant because `a_i` is fixed
    in HSUPPLY (8);
  * the other two legs have ratio −1, so no ray is a z-adic square;
  * the ray→slot, ray→ray→target and three-ray chains are all valid as stated.
* §4, construction:
  * compatibility of the q conditions;
  * `gcd(q−1, D(D−1))=2`, using `D>p²+1` and `v₂(D−1)=1`;
  * `(A/q)=1`, so `−A/B` is a nonsquare;
  * `p^i≡p mod D²`, `D∥C`, the pairwise coprimality and `p∤ABCJ`;
  * the three markings;
  * the graded lowering identities, gcds, the p-unit property (including `(−BC/p)=−1` at `j=1`), the final X, S and Y
    equations, and the nontrivial roots.
* §4, prime input:
  * the class mod M is not 1 at any odd prime of M;
  * the Kummer fields `K_ℓ` (Eisenstein; maximal abelian subfield `ℚ(ζ_ℓ)`, disjoint from `ℚ(ζ_M)`);
  * `∑1/(j(j−1))=1/2`;
  * the three tail ranges: the Hooley sum `≪X/(y log X)+X/log³X`, Brun–Titchmarsh `X log log X/log²X`, and the order bound
    `q|p^j−1, j≤√X/log X`, which gives `O_p(X/log²X)`.

**Replayed** (`mktemp -d` scratch, `ulimit -v ≤900000`, one process, each run under 45 s)

1. **Author script:** `scripts/z136_aggregate.py` took 40.4 s. The output matches the note exactly: sizes `(16,6,12),(4,4,4)`
   and `(16,6,12),(8,8,8)`, and the three 3361 tuples.
2. **Independent reimplementation of all 12 slot misses** (193: R=127, T=19; 2521: R=611, T=347; faces X, Y, S). This uses a
   different algorithm: factorise the residual denominator Nden and search for `d|Nden²` with `d≡−Nden mod L`, against the
   author's residue-set disjointness. All 12 miss. Overlap data rechecked:
   * `h=5, 87`; `UV=h²`;
   * `a=2, 10`;
   * `H=555, 52374` with `H∤h²`.
3. **Product test against a box brute force.** Enumerate x and y directly, all coprime `U,V` with `UV|h²`, test `RT|F`, and
   compare with the author's `product_words` restricted to the box:

   | p | box (x,y ≤) | brute force vs `product_words` |
   |---|---|---|
   | 13, 37 | 400 / 300 | agree (0 tuples) |
   | 17 | 1500 | agree (2 tuples) |
   | 29 | 1500 | agree (4 tuples) |
   | 193 | 120 | agree (1 tuple) |
   | 3361 | 2400 | exactly the three listed tuples, no others |

   This independently tests the low/high-h split inside the box. Completeness beyond the box rests on the hand-checked
   split argument: `RT≥6h²`, `aU≤p/5`, `V|(ap−U)²`, `4h|F−ap>0`, and the a-range for small h.
4. **§4 graded lowering, toy replay.** At p=13, 17, 29 with e=1, 2, A=3, B=7, a small prime q with `4AB|p^e+q` and `(q/p)=−1`,
   and the least odd `i≥15` with `p^i≡−A/B mod q`. The marker and primitive-root conditions are dropped: the run tests the
   algebra only.
   * Instances found: (17, e=1, q=487, i=281); (13/17/29, e=2, q=83/131/251).
   * Asserted at every grade: the invariant, `αβ=AC`, both gcd conditions, `p∤st`, and integrality of r.
   * Final equations: `U+pV=B(4N−p)` at j=1 and `B(4N−1)` at j=0; `4N=pL+1` with L integral on Y; `UV|N²`; roots `≠1`.

   No failure. No instance was found at (13, e=1) or (29, e=1) with q<3000 under the `(−BC/p)=−1` filter. That is a
   search-range artefact: the real construction forces this sign through `(A/p)=(B/p)=1`.
5. **HSUPPLY §10 numbers at 193, recomputed by hand:**
   * X: `A=s=B=1, n=5, J=16, t=63, H=608, d=2432−12159<0`;
   * S: `n=5, J=1, H=254, t=5, d=51`.

   Both reject, as stated.

**Not checked**
* The Gallagher (G0)/(G1) source and its constants, which are inherited from H4 Lemma 7b. I checked only the exponent and
  η bookkeeping.
* The BV/SW hypotheses, beyond orders of magnitude.
* The Dedekind ERH literature status, inherited from z99 LIT_UPDATE §1.
* The proofs of HSUPPLY §§7–10 themselves (used as black boxes).
* That ★ is the intended relation, beyond the identity `4·1·((p+1)/11)·3−1−(p+1)/11=p`.
* Any end-to-end §2 instance (infeasible: `Z=Q^40`).
* Any §4 instance satisfying all marker and primitive-root conditions.
* Priority and literature (Lenstra/Moree Artin-in-progressions not searched).
* Screens F2 and F3, beyond the arithmetic of the two quoted controls (131: x=17, y=1, F=525; 241: x=31, y=3, F=483), which
  hold.

## 2. Challenges raised, and how they resolved

* **"Armed = common doubled word on X and S"; could the p-letter have exponent 2 or appear in V?** No. On S the Jacobi sign
  of a p-free or p²-word is +1 at T, because every prime of y is + at T by reciprocity (and `T≡7 (8)` when y is even). The
  S budget allows p-exponent ≤2, so the exponent is exactly 1. Hence `p∤UV` and `UV|gcd(x,y)²`. Correct.
* **Does the a>V branch really force `RT<p`?** Yes. When `u≥p` the contradiction uses `aRT≥(V+1)RT>Vp+h²≥U+pV`, where
  `RT>h²` follows from `R≥4h−p≥3h`. Correct.
* **§2: can a doubled word on X at 𝒯 or on Y sneak in?** Only through `δ=1`, which occurs solely on X at 𝓡 and on S at 𝒯,
  so the rational equality forces exactly `p^{±1}q^{±2}`. Non-rational cases are either excluded statically (S) or cost
  `o(1)` of the primes (X, Y). The q label is covered by positivity in the rational case, and by the `(log P)/q` term
  otherwise. The cross-avoidance `L≢q^{±2} mod L′`, in both directions, is exactly what `(W,M)=1` needs on X and Y. I found
  no hole.
* **§2 optimality.** Each pair (R,T) sharing an armed ratio is an ordinary overlap: `UV|x_R²` and `UV|y_T²` give
  `UV|gcd²`. So the product of distinct prime labels divides `F≤64p⁷` and `k≪log p/log log p`. The construction reaches
  about `(η/2·10⁴)·log p/log log p`. "Optimal order" is accurate; the constants are far apart (the note claims none).
* **§4: is the marker invariant really pivot-stable for targets?** It is, for the target orbits: `s_j+s_k` is a unit
  because a ratio of squares cannot be ≡−1 when `z≡3 (4)`. For the source the valuations are strictly negative, so
  `v(1−s)=v(s)`. Both are correct. Note that unit shares need not themselves stay squares; only units and square ratios are
  used, which suffices.
* **Longer §4 chain: could the marker move to another leg inside an intermediate orbit?** Not when its valuation is odd. It
  sits in the invariant label `a_i` of HSUPPLY (8), and `(a_iR_i, a_jR_j)=1` keeps it out of the other `R_j`. Correct. An
  even-valuation marker could migrate, but the argument only ever uses odd ones.
* **Is ERH avoidable?** The construction needs `−A/B∈⟨p mod q⟩` at odd exponent, with q confined to a class mod `4A²B²D`
  that depends on A and B. I see no unconditional route without a two-variable prime problem, so the dependence looks
  genuine.
  * The dependence is only for the universal "any finite target set" statement. For any explicit finite target set at an
    explicit p, a witness q can be found and certified by computation.
  * The house convention (z113 errata; FRONTIER l.485, l.597) writes this as "PROVED rel. Lean-checked Dedekind ERH
    (unrefereed)", so the §0 label is acceptable. BRACE, by contrast, writes Dirichlet GRH as CONDITIONAL. That
    inconsistency is campaign-wide, not this note's fault.

## 3. Required fixes (by location)

1. **§0 Review / CERTIFIED.** Replace "Review: none" and "no independent replay yet" with a pointer to this review. Pin its
   coverage:
   * an independent replay of the 12 §1 slot misses (different algorithm);
   * a box brute force of the 3361 product test (x,y≤2400), plus small primes;
   * "beyond the box" relying on the hand-checked split;
   * no replay of §§2 and 4 beyond the toy lowering algebra.
2. **§0 Label, §4.** Name the hypothesis precisely: "Lean-checked Dedekind ERH (z99 §1, unrefereed) for the Kummer fields
   `ℚ(ζ_ℓ,p^{1/ℓ})`, used only for the Hooley tail in the existence of q". Also state that every explicit finite target set
   can be made unconditional by exhibiting q. "Prime ideal theorem with GRH error" is the same input; merge the two.
3. **§4, "Separation by three primes".** Credit the auxiliary-prime squareclass obstruction of
   [z82 CAP_TO_ES](../../notes/z82/CAP_TO_ES.md) §1 (the prime away from numerator and denominator, with invariant
   squareclasses; quoted in HSUPPLY §7). Then say what is new here: negative-valuation sources, three-position markings, and
   the step-1 odd-leg argument for chains.
4. **§1 heading "Six misses despite positive remainder".** It reads as six examples. Use, for example, "Two overlaps, all six
   slots missing at each".
5. **§2, "Moving budgets".** The induced-character correction is `O(φ(M) log M log P)`, not `O(φ(M) log M)`. This is
   harmless. Also define the constant c in "take `6cη<1`" (the (G) range condition from H4 Lemma 7b) and say where (G) is
   stated.
6. **§4, first line.** "Fix p as above" should say "Fix a prime `p≡1 (4)`". The separation uses `(p/z)=(z/p)`, and §2's
   `p≡1 (840)` is not needed.
7. **§4, "Constructing the sources".** State that the e=1 (X,S) and e=2 (Y) sources use separate q (and may share D, A, B).
   Also state that the requirement `C>A` behind "roots nontrivial" is what "sufficiently large i" buys.
8. **Recommended (optional).** Add the toy lowering assertion (§1 item 4 of this review) to `scripts/z136_aggregate.py`.
   Then the only computational claim in §4, the integrality and positivity bookkeeping, has a replay.

## 4. Triage and master-file advice

* **Triage:** METHOD-CX / BARRIER-SCOPED, STATUS delta none (agree). These are method counterexamples and a scoped orbit
  obstruction, not statements about ES itself. The §3 bound `F≤64p⁷` is a finiteness lemma, not a record.
* **Master files:** a single FRONTIER §6 line suffices, merged with the BRACE line. The point to carry: X/S sharing a whole
  armed word with `≍log p/log log p` labels, all slots missing; polynomial height of overlaps; and, rel. ERH, separated
  graded launch orbits at every `p≡1 (4)`, which extends the scope of HSUPPLY §11.
* **Nothing to escalate:** no CLAIMED proof, no major flaw, no service issue.
