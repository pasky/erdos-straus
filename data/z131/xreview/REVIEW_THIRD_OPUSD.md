# REVIEW_THIRD_OPUSD — hostile cross-lab review of z131 THIRD §§6–8 (at `d98bdb82f`)

Reviewer: Claude Opus (Pi side agent z131-rthirdd). Author lab: Astra (GPT). Object: `git show d98bdb82f:notes/z131/THIRD.md`,
diff `a6b426195..d98bdb82f` (only `notes/z131/THIRD.md`: new §0 Result/Label/Triage text and new §§6–8; §§1–5 unchanged).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof and no major mathematical flaw. The deductions in §§6–8 hold up under hand
checks. The main problem is **scope**: the "no lift" population depends on the cutoff U for "small corrections". The note's
own machinery (DUAL §1, used in THIRD §4) uses corrections built from M-primes of the debt, which go far above U. Those
corrections are not excluded, and heuristically (supported by a toy replay) they restore the lift on much of the negative
population. §0 and §6 must say this plainly (F1). Triage METHOD-CX is acceptable only with that scope, and the FRONTIER
§6 entry should be merged into the existing line, not added as a new one (F3).

## 1. Coverage

Checked by hand against the original definitions (SIGN §1 direct data: `T=1|p, G|x, k|T+4Gu², d=(u,x/G)`, credit `Gd`,
debt `u/d`, complementary label `≡−1 mod 4Gd`; SIGN §4; DUAL §1; CORREL §1):
* (7) is a necessary condition for a Type II lift: `n_s|p+4Gu²` gives `−pG≡(2Gu)²`, which is a unit since `n_s<p`; `G|bs`
  by SIGN §1; squares in G drop out, so `(−pg/l)=1` at every `l|n_s`. ✔
* (8): the Markov replacement `1[2^ω≥sL^θ]≤2^ω/(sL^θ)`; `ω−ω_{M*}≤5t₁` gives a factor `2^{5t₁}=L^{o(1)}`; the exceptional
  sets have proportion `(O(log w))^{t₁}/t₁!=L^{−ω(1)}` (✔ `t₁=w/√log w`) and `(2e/C)^{Cw}`; the split `g_i=d_ih_i`; the
  bound `∑1/[h₁..h_k]≤∏_{l≤U}(1+(2^k−1)/l)=w^{O(1)}`; classes in M* are disjoint (`l>U>L^A`). The heuristic core is
  `E∏_i 2^{ω_{M*}}1[signs]≈exp(∑_i∑_{l∈M*}χ_i(l)/l)`, `χ_i=(−pg_i/·)` nonprincipal (`p∤g_i`). Under GRH the tail
  `∑_{l>U}χ(l)/l≪U^{−1/2}L^{O(1)}` with `U=exp(w²)=L^w`, so it is o(1). This is the real reason for the choice of U (the
  note only needs o(w)). Bonferroni orders `10⁴kw`, moduli `X^{O(1/w)}`, and the `p^{o(1)}` term counts ✔. The deduction
  `T₀<L^ξ` off `XL^{−B}` (take `k>B/ξ`) ✔.
* (9) exponent: marked pairs `≈XS·L^{−τ(δ+aℓ)}=XL^{−τδ−γ}`, times `L^{−γ/2}` for s′ ✔. Constructed marked pairs
  `XS L^{−1}∑1/P=XL^{σ−1+τ(1−δ−aℓ)}=XL^{−τδ−γ−η}` ✔ (prime s costs `L^{o(1)}`). Margin `L^{γ/2−η}=L^{δ/250}→∞` ✔. Two
  constructed s at one b each serve as the other's s′ (g=1, size ✔), so after removing (9) each b occurs once ✔.
* §8 arithmetic: `(−p/n)=e²=1`, `n≡3 (4)`, `p≡1 (4)` ⇒ `(n/p)=−1` (the favourable bit in SIGN §4's sense) on **both** sets ✔.
  The exclusion: `l|b ⇔ q≡−(PR)^{−1} mod l` (`l∤4smPR`) costs `1/(l−1)`; l=s is not excluded since `(s/R)=1`; for 2 it is
  b odd (a class mod 8s) ✔. Obstruction: every prime of g divides bs and is either ≤U with `(l/R)=1` or s, so
  `(−pg/R)=(−p/R)=−1` ✔. The GRH range has q ≍ `X^{.81}`, total modulus `≤X^{β+o(1)}`, and needs `β<.405` ✔ (`β<.40`).
  Conductor p enters only through logs ✔. R-supply `≈¼log(19/18)` ✔. K-band surgery costs O(1) per band (ratio
  `n/mass≈2a`) ✔. The new profile is a subset of the old one, so the FLIP W-bound and (6) still apply. R and q are
  prime divisors `>X^{.18}` of `F(c)≤5p=X^{20+o(1)}`, so there are `≤111` choices ✔.
* Bookkeeping: `τδ+γ+η=1.011δ<1.02δ<1.10δ` ✔. The §4 side costs `L^{−.001}, L^{−.029}` are `≪L^{−1.10δ}` since `δ<10⁻⁵` ✔
  (e.g. a=.996: δ=8.0·10⁻⁶).

Replays (`mktemp -d`, uv+sympy, `ulimit -v 2e6`, <60 s each; script `/tmp/tmp.yTqZc4jKBz/toy.py`, not committed). p=100000000801
(≡1 mod 840), random `b∈[10³,2·10³)`, `s<20`, toy cutoff U=13.
(i) Over 4000 labels, no lift existed with a positive bit (0 violations of necessity). Among favourable labels, 1726 of
2053 had a lift with a small correction and 1797 with any squarefree `g|bs`.
(ii) e=−1 analogue: favourable bit, exactly two inert primes, and every prime ≤13 of bs a residue mod the larger inert
prime R. Small corrections succeeded **0/880** (as §8 predicts), but some `g|bs` succeeded **96/880**: the corrections
using larger primes of b rescue the label. The toy scale says nothing about the asymptotics.

**Not checked:** §§1–5 (unchanged here), the internals of DENSE §4 random translation, FLIP/COUNT/COVER/DUAL/CORREL/Hughes,
the exact Bonferroni constants, the DENSE launch-prime argument, and the Lean GRH scope.

## 2. Main critique

**C1 (scope, required): the small-correction cutoff carries the whole negative result.** "Small" means primes `≤U=exp(w²)`.
THIRD §4 itself takes the last drop through DUAL §1 corrections, i.e. squarefree products of **M-primes of the debt** up to
`exp(L^τ)`. DUAL §1 "Use" says that on nonbad pairs such a g exists **iff** `(n/p)=−1`. The negative population is not
shown to be DUAL-bad. Typical b there has `ω(b)≈w−3` prime columns against `J+2≈τaw+2` rows, an excess of `≈(1−τa)w→∞`
(≈.004w). The small primes of b all have `(l/R)=+1`, but its M-primes in `(U,exp(L^τ)]` and its larger primes are
uncontrolled. So heuristically a Type II lift at the selected label n_s (with some root, not necessarily a drop) exists
on most of the negative set. Toy (ii) shows the effect. Neither direction is proved: DUAL (2) is W-weighted and loses
`L^{−τaℓ}` against this sparse split population. Consequences:
* The §0 sentence "Even with all medium primes split, the CORREL marks and a favorable product bit, there can be **no**
  Type II lift at the selected label…" reads like a counterexample to bit⇒lift. It is only a counterexample to bit⇒lift
  **through letters**. The point is that a split medium profile cannot replace the column span of SIGN §3 / DUAL §1. Root
  cause: the span is missing, which is already recorded (SIGN §4 needs `B=(A!)³|b`; HEIR §3; DUAL §1).
* Robustness to the cutoff. Any smaller cutoff (SIGN's letters `≤L^{.35}`, CORREL's `L^{10A+9}`) holds a fortiori. The
  exclusion trick extends to a cutoff U′ at density cost `≈(log U′/w²)^{−1/2}`, so up to `exp(L^{o(1)})` at the stated
  `XL^{−ε}`, and to `exp(L^{2ε′})` at an extra `L^{−ε′}`. It does **not** reach DUAL's M-range: that costs `L^{−τ/2}` and
  breaks `≥XL^{−ε}`. Large primes of b cannot be excluded at all at this density. Type I is not addressed (stated).

**C2 (form):** §0 has no Scope line for §§6–8. The current Scope ("both types, all credits and lifts") describes §§1–5
and contradicts the Type-II-only, small-correction, threshold-label negative statement if read across.

**C3 (value):** (8) is the most substantive new content: at all but `XL^{−B}` b only `L^{o(1)}` labels pass the entropy and
small-sign test. It is a heuristic-threshold count, scoped correctly as "not necessary for a particular short root". The
two-population construction is correct but close to a tautology once letters are absent. Two inert primes outside M*
always cancel in the product bit.

**C4 (minor correctness of wording):** In §8 "(G/R)=1 for every small correction", G is correct, since R∤bs and squares
drop out. Writing g instead would be cleaner. The phrase "all medium primes split" is accurate only for `M*=(U,X^{1/w²}]`;
R and q are "outside" (`>X^{.18}`). Say "all primes of n_s below `X^{1/w²}` and above U".

## 3. Required fixes (by location)

* **F1 (§0 Result §§6–8; §6 third bullet and closing paragraph; §8 Interpretation).** Rephrase with explicit quantifiers:
  "At ≥XL^{−ε} starts b… no Type II lift at n_s (or any threshold label s′≤L^A) whose coefficient has squarefree part
  supported on primes ≤U=exp((log log p)²)." Add: "Corrections from M-primes or larger primes of b, the class of DUAL §1
  used in §4, are **not** excluded. DUAL §1 gives bit⇒lift on nonbad pairs, and this population is not shown to be bad;
  heuristically such lifts exist on most of it." Name the root cause as missing letters/span, not the bit.
* **F2 (§0).** Add `Scope (§§6–8):` Type II only; small corrections only; labels `s′≤L^A` above the entropy threshold;
  positive set uses CORREL/Hughes via §4 while the negative set does not; not a barrier to drops via DUAL corrections,
  Type I, or arrivals after strict drops.
* **F3 (Triage).** Keep "METHOD-CX (letter-type corrections at letter-free dense starts)". Do not add a separate FRONTIER §6
  line. Merge one clause into the z130/z131 "force a second whole-debt move" entry, next to HEIR's "if some allowed label
  passes the Jacobi tests". (8) may be quoted as a NULL/DATA-level count. STATUS delta none ✔.
* **F4 (notation).** R is the label `4F−1` in §5 and the prime in Q in §8. h is the final debt and also `h_i|b` in §7. k is a
  level and also a moment order. A and B clash with CORREL/SIGN. "split P as in §6" should read §2.
* **F5 (§7, optional).** State that GRH plus `U=exp(w²)` makes `∑_{l∈M*}χ(l)/l=o(1)` uniformly for `g≤p^{o(1)}`.
* **F6 (§8, minor).** Say explicitly that the small-prime exclusion and `(s/R)=1` are imposed on **both** populations, which
  is why their profile counts match, and that "at 2" means "require b odd when `(2/R)=−1`".

## 4. Labels and falsifiers

The labels are consistent: PROVED relative to the pins, and the negative set needs no Hughes estimate ✔. F1–F4 screens:
nothing new is predicted at 131, 241, 4545, 409, 2521 or 3361. The construction is asymptotic only. No ES claim, no
three-drop claim ✔. Review line: still "none" until this review and its counterpart are integrated.
