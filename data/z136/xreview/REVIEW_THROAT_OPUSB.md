# REVIEW_THROAT_OPUSB — independent hostile Opus review of `notes/z136/THROAT.md` at a3a0aa944

Reviewer: Claude Opus (side agent z136-rthroatb). Author lab: Astra (GPT). Read: `git show a3a0aa944:notes/z136/THROAT.md`,
`git diff fe0055107..a3a0aa944` (the only lane change is the note; **no scripts or data were committed**, so the
lane has no replay to replay). Cross-read: `notes/z108/FIBRE.md` §§2–5, `notes/z108/HU.md` §§2–4, HSUPPLY §1,
CAP_TO_ZERO §1, the §0 lines of RAW, REFINE, OVERFLOW, ALLOY. I did not open Hu's PDF. Hu's §§3–6 are compared
through the internal audits FIBRE and HU.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap that breaks the theorem. The §1 theorem and its §1/§5
applications hold CONDITIONAL on (V), as far as one hostile read can tell. The fixes concern labels, exposition at
two delicate points of §3, one multiplicity remark in §5, and the STATUS cap. Nothing is CLAIMED, and there is no
ES or existence consequence. Triage: **RECORD (conditional, upper side for relaxations)**, but as one compressed
clause at most (see F7).

## 1. What is genuinely new, and why it is not just Hu

Hu's Thm 2.2 counts rows in which **every** `t_i` is S-integral, for one S per count. Items 1–3 of §1 (doubled words
with `B(w)|Z²`) and cap one (`W=Z₁/r²`) have denominators that **depend on the point** (Z or r). Making S
point-dependent and summing over the choices of S costs a power. The §4 "sharpness" family shows exactly this
(`H^δ/log H` examples when the extra support is `≤H^δ`). So the content lies in M and L, where the coordinates
`yz,xz,xy`, or `x,y,P`, are S-integral for a **common** S. This is a real extension. The price is that the new targets,
a Markoff-type cubic and the L-surface, contain `𝔸¹`s (e.g. `a=4`: `b−c=s`, `b+c=−(s²+16)/8`), and the S-integral
points on those are power-many. Hu's rigidity (Lemma 3.1, valid at every point of U_k) therefore fails at "special"
points. The note handles this correctly: it restricts to components through positive rows, and in the reduction it
uses a generic marked point.

## 2. Line-by-line checks

### §1 (theorem statement, applications)
* The scaling `(x,y,z)=(m/n)(X,Y,W)`, `m≤3n^{A+1}`, the n-coprime part of m dividing the numerator of `n²xy`
  (item 1) or `nx` (item 2), and the Rankin bound for n-supported m are all correct.
* Item 3 is correct:
  * `G=(u+v)/R` is integral because `w≡−1 (R)` forces `(v,R)=1`.
  * From `v|Z²` the denominator exponent of `ZG/v` is `≤max(0,e−f)≤f`, so `den(Y), den(W) | Z`, and `Z|nX`. Hence
    `XY, XW` are integral away from n, and `YW = Z²G²/(uv)` is integral.
  * `m | mX = nx` (X integral).
  * `w = Y/W`.
* Cap one is correct:
  * `r|X` follows from valuations at `l|r`, using `4/n` an l-unit.
  * `(RY−Z)(RZ₁−r²Z)=r²Z²` holds (sympy check).
  * Y has polynomial height once `r≤X`.
* Minor (F8): the statement should say "ordered **positive**", and that z is the distinguished slot in L.

### §2 (surfaces, flips, special loci, polynomial-curve lemma)
* Checked symbolically:
  * `(a+b+c)²=abc` and `(x+y)²=P(xy−x−y)` from `Σ1/x=1`, with `P=xyz−xy−x−y`.
  * The Vieta sums and products (`ab−2(a+b)`, `(a+b)²`; `(P−2)y−P`, `y(y+P)`).
  * The centres `2a/(a−4)` and `P/(P−4)`, with values `a³/(a−4)` and `P²/(P−4)`.
  * The parametrizations: `a=4` parabola, `x=1` (`P=−(1+y)²`), `P=4` parabola.
* Hand-checked:
  * Positive rows have `a,b,c>4`, and `x,y>1`, `F>0`, `P>4`.
  * Flips preserve this.
  * Random replay: 2000 random rational positive rows, 6 alternating flips each on M and L, with 0 violations.
* Descent, M: if `k>j` then `k=i+j` and the mate has degree `≤2j−k<k`. If `k=j`, RHS degree `i+2k ≤ 2k` forces
  `i=0`. A constant `a∉{0,4}` gives a nondegenerate conic (disc `a(a−4)`) equal to a nonzero constant after
  translation. Two polynomial linear factors with constant product must both be constant. ✓
* Descent, L:
  * `y` constant `∉{0,1}`: at a root of F, `x=−y` forces `−y²=0`. ✓
  * Both constant: forces `x=y=0`. ✓
  * P constant: the conic argument as for M. ✓
  * General case: `k+i+j≤2j` gives `j≥i+k`, and the mate degree is `≤ max(i,k)−k` or `≤ i−k`, both `<j`. ✓
* All of this is degree bookkeeping plus completing the square, so it is valid in every odd characteristic. ✓
* Word bound `≤3D`: the special component is `≅𝔸¹`. The max coordinate degree of its `𝔸¹`-isomorphism equals the
  projective degree (no base point at infinity, degree one onto the image). Each flip lowers the degree sum by at
  least 1. ✓
* Expository: `a=0` is set-theoretically a line (the scheme is a double line), and `x=0` is two lines. "Union of
  `𝔸¹`s" is right set-theoretically.

### §3 (rigidity test, geometric lemma): the crux

**Rigidity test.** Correct; I checked it as a valuative argument.
* The tuple space is affine and closed.
* At a point at infinity of a curve of tuples, the leading polar coefficient is a nonzero function tuple vanishing
  at z, because the constant term is fixed. So some `b_i`, `i>0`, has negative u-order.
* Orders are bounded below by `−N`, so only `i≤N/λ` survive.
* `T↦u^λ t` maps into the series with nonnegative-order coefficients, a ring on which reduction mod `u^{1/e}` is a
  ring map. This gives a nonconstant polynomial tuple through b.
* It is valid in any characteristic, even when `char | e`, since `k((u^{1/e}))` is still a valued field.
* This replaces Hu's projective-closure Lemma 3.1 by an affine statement whose hypothesis is "no polynomial curve
  through b". Combined with §2, it holds exactly at non-special b.

**Geometric lemma.** I found no gap. The points checked:
1. *BDPP → general CI curve C through the inverse open.* As in Hu.
   * The degrees of the coordinates on C are intersection numbers, so `D₀` is fixed **before** C is chosen. ✓
   * The projective degree of a row image is at most `Σ deg φ_i`: a general hyperplane avoids the points at infinity. ✓
2. *Noncontainment for words of length `≤3D₀`.* This is a finite list. The note's "by positivity" compresses a
   two-case argument:
   * (a) the row projection of W is dominant onto V_j. Then the preimage of each of the finitely many curves is a
     proper closed set, and a general C is not contained in it.
   * (b) the row projection of W is a curve Γ. Then Γ contains a positive row, which lies off every special locus,
     so Γ is not special.
   * (c) a constant row is fixed.

   The argument is valid but should be written out (F3).
3. *Spreading out.* Odd characteristic, constant degrees and intersection numbers, a certifying point for each
   noncontainment. ✓ In the reduction the row image of `C_s` has degree `≤D₀`. If it lay on any special locus it
   would be the `𝔸¹`-component of one, and the word bound would give a short word, which is excluded. So the
   generic value is non-special. ✓
4. *Generic marked point.* This is the key new device, and it is sound. Work over `K = \overline{𝔽_q(C)}`, with z the
   generic point, `f_a = Fr_W^a∘f = f∘Fr_C^a`, and `f_a(z)≠f(z)` in general.
   * The Frobenius-invariance of the special loci is set-theoretic, because they are defined over 𝔽_p. ✓
   * The inverse open is invariant. ✓
   * `Fr^*L≅L^q`, so all degrees scale by `q^a`. ✓
   * The Hom bound `dim_{[f_a]} Hom(C_K,W_K; z↦f_a(z)) ≥ χ(f_a^*T_W(−z)) = −q^a deg f^*K_W − g·dim W` holds over
     any algebraically closed field (Kollár, *Rational Curves* II.1.2/1.7). The note says "standard" without a
     citation (F4).
   * The `J_a` condition costs `≤ q^a deg f^*D`. Degree constancy upgrades `⊇` to `=`. `f'(C)⊄D` because
     `f_a(z)∉D`. ✓
   * Positive dimension means infinitely many K-points. For each nonconstant row there are finitely many tuples in
     `H⁰(O(MJ_a))³` through a non-special value, and `Φ∘f'` determines `f'` on the inverse open. Contradiction. ✓
   * Why not a closed point: over `𝔽̄_q` nothing excludes that every point is special (the special set is a
     countable union of curves defined over 𝔽_p). The note's warning in the §3 preamble covers this.
5. *Hypotheses vs Hu.* Hu's Prop 3.2 needs only "W birational onto a subvariety of U_k^q", because rigidity holds
   everywhere on U_k. THROAT's lemma needs in addition "the image contains a positive tuple". §4 supplies this by
   restricting to the components having a rational positive-row point on the small diagonal, and the contradicting
   tuple lies on such a component. The adaptation is consistent.

### §4 (counting)
The structure is Hu §§4–6 verbatim, with an affine surface V and its own G in place of U_k. I checked the
following items against FIBRE §3/HU §2:
* The minimal `(d,e)`; d ≥ 1; the stratification; Lemma 4.1's prefix induction.
* `c=(r−1)d` and `(c−1)θ>B₀+2`.
* The component selection and geometric integrality.
* `K_{W′}+D′ ≥ π^*(K_W+D)+(c−1)E`, and that `N^{(1)}(D′)` counts S once with **no factor r**. The coordinates
  `a,b,c` or `x,y,P` are S-integral; this is exactly where M and L are used.
* The prime choice with `G` a unit, and the congruence class, now in 3 coordinates: `≫H^{β−3θ}` with `θ<β/6`. ✓
* The same reduction for the tuple and for the first-row repeat, which gives the same component, then
  `h_E ≥ log q − O(1)`. ✓

Order of quantifiers: U, W, r, α and the exceptional sets are fixed before q and C_H. ✓

The sharpness family checks out symbolically. At `p≡1 (24)`, `X=(p+3)/4≡1 (3)`, so `3|pX+l` for `l≡2 (3)` and `l∤Y`.
Both M and L really need l.

### §5
* (4) is sound. Z divides nX on all three faces (`Z=pX`, `Z=X`, `Z|X`), so M holds with `S=T∪{p}`.
* The `p^{η−ε}` corollary is arithmetic from the `D p^ε` bound. ✓
* Unweighted orbits: HSUPPLY §1 (1) gives a vertex with `p/4<x≤2p/3` and `u,v≤2xF`. Polynomial heights, then item 3. ✓
* The `c=1` chart uses CAP_TO_ZERO §1:
  * Window `p/4<x≤9p/16`, with `x=ktra`, `y=ktrb` and `1/z=r²/(pkab)` at `c=1`. So `Z₁=pkab` is integral,
    `r|X,Y`, and `XYZ₁/r²` is integral. ✓
  * Two defects (F6):
    * The note's `k=4X−p` clashes with that note's k.
    * The map from components to counted points needs a multiplicity remark. A window vertex is
      `(X,Y,W)` together with the root r. Since `r | gcd(X,Y)`, this is divisor-many, plus orientation.
  * Harmless.
* "Why these bounds do not pay" is consistent with HSUPPLY §8's unbounded heights and with OVERFLOW. It is labelled as
  Assessment-level prose, and correctly does not claim payment.

## 3. Independent computations (all in a fresh `mktemp -d`, `ulimit -v 2000000`, single process, each `<10 s`)
1. **Symbolic (sympy):** all identities listed above, plus the three face reductions `4/p−1/X=R/Z` (X, S and Y
   faces), formula (1), the cap-one product identity and the sharpness family. All True. My first test of the
   L-centre value used the wrong sign; the note's `P²/(P−4)` is correct.
2. **Flip positivity:** random replay as above, 0 violations.
3. **Census DATA (no proof value, only a falsifier screen).** Total X-face doubled words `(R,u,v)` at
   `R≡3 (4), R<p`, `(u,v)=1`, `uv|Z²`, `R|u+v`, ordered (w and 1/w both counted):

   | p | X-face total | S | Y |
   |---|---|---|---|
   | 113 | 184 | 28 | 110 |
   | 1009 | 396 | 76 | 346 |
   | 10009 | 1554 | 234 | 1262 |
   | 100049 | 4676 | — | — |

   * The naive local exponent from 10009 to 100049 is about 0.48. That alone would look like a power.
   * But `total/(log p)^5 ≈ 0.078, 0.025, 0.023, 0.023`. This matches the heuristic
     `Σ_R 5^{ω(X)}/R ≍ (log p)^5`, and the mass is spread over all R-quintiles.
   * So it is polylog growth, consistent with `p^{o(1)}`. **Recommendation:** the note or lane should cite such a
     census with this normalisation, so that a reader does not misread the raw growth.

**Not checked:**
* Hu's PDF itself. I relied on FIBRE and HU for its §§4–6.
* OAI26/(V), and the Lean faithfulness.
* Any formalisation.
* RAW §14, HSUPPLY §1 and CAP_TO_ZERO §1 beyond their stated results.
* The asymptotic sharpness by computation.
* Priority: there was no literature search. Markoff-type S-integral counts may be known; the note claims no priority.

## 4. Required fixes (by location)
* **F1 §0 Review:** replace "none" with this review and the parent's other cross-review(s).
* **F2 §0 Label:** split the labels:
  * §§2–3 (polynomial-curve lemma, rigidity test, geometric lemma): PROVED, relative to BDPP, the Hom-scheme bound
    with a marked point, resolution and spreading out.
  * §1 theorem and §4: CONDITIONAL on (V), adapting Hu §§4–6 (unrefereed).
  * §5 bullets: also relative to the PROVED results HSUPPLY §1 (1) / RAW §14 and CAP_TO_ZERO §1.
* **F3 §3, BDPP paragraph:** write out the dominant / curve / constant case split behind "by positivity" (§2 item 2
  above). This is the place where positivity enters, and it is currently one clause.
* **F4 §3, Hom bound:** cite Kollár II.1.2/1.7 (characteristic-free, with a marked point). State that the bound is
  applied over `K=\overline{𝔽_q(C)}` at the K-point z with value `f_a(z)`, and that Fr commutes with Φ and the flips.
* **F5 §1 theorem:** say "ordered positive", and "the implied constant is ineffective".
* **F6 §5 `c=1` bullet:** rename `k=4X−p`, and add that the vertex determines `(X,Y,W)` up to divisor-many r and
  orientation.
* **F7 STATUS delta:**
  * The §1B "All numerators" item (STATUS l.83) is already at the 6-line cap. Merge the clause by compression rather
    than appending.
  * Use the existing wording "CONDITIONAL on rational-point truncated Vojta and Hu's unrefereed deduction (adapted)".
  * Say "ordered positive triples".
  * Optional: since this is a relaxation-only, conditional upper bound, a FRONTIER-only placement would also pass
    the STATUS test.
* **F8 (optional):** commit the census or symbolic check as a script, or say explicitly that §§1–5 rest on hand
  algebra only.

## 5. Falsifier screens
* These are upper bounds only, so F1–F4 are vacuous, as the note's table says. ✓
* The scope is right in four respects:
  * no existence;
  * no bound at unrestricted height (HSUPPLY §8 shows that unrestricted height genuinely fails);
  * no single-launch exclusion;
  * ineffective.
* No overclaim found in the Result or Scope lines. The Result sentence should carry "CONDITIONAL"; it currently
  appears only in the Label.
