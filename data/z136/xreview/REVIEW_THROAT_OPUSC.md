# Hostile cross-lab review: z136 THROAT (`notes/z136/THROAT.md` at a3a0aa944)

Reviewer: Opus (Claude), independent of the Astra author. Read via `git show a3a0aa944:notes/z136/THROAT.md`.
`git diff --stat fe0055107..a3a0aa944`: the only lane file is the note (166 lines). **There are no z136 scripts or data**, so
there is nothing to replay. The other two files in the range (`data/z135/xreview/*`) are out of scope.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope; I found no mathematical gap. The label is CONDITIONAL on
rational truncated Vojta (V) in the FIBRE §2 form, and also on the correctness of Hu's unrefereed §§4–6 machinery as
adapted here. Triage: RECORD (conditional, repository comparison), worth at most one clause in the existing STATUS §1B
"All numerators" row. **No claim of ES**, and no claim bearing on existence or B2. The note says so itself (§0 "Actual
exit", §5 "Why these bounds do not pay").

## 1. What is new compared with Hu, and how strong it is
* **What Hu gives** (Thm 2.2, audited in `notes/z108/FIBRE.md`): rows `t∈U_k(ℚ)` with every slot S-integral, at bounded
  log-height, with no sign restriction. **What THROAT gives** (k=3, positive rows only): the same bound `≪H^ε` under two
  weaker conditions:
  * M: the pair products `xy,xz,yz` are S-integral;
  * L: `x`, `y` and `xyz` are S-integral.

  M contains Hu's positive k=3 case, since S-integral slots have S-integral pair products. I found no reduction of M or L
  to Hu's statement: a+b+c=xyz, (xyz)²=abc, and `1/x=a/(a+b+c)` is not S-integral. The geometric input really is new:
  * Hu's Lemma 3.1 holds at every point of `U_k`.
  * On the Markoff-type surface M, `(a+b+c)²=abc`, and on L, `(x+y)²=P(xy−x−y)`, rigidity fails along the special loci.
    The note gets around this with two devices: the polynomial-curve lemma of §2, and a marked **generic** point in §3.
* **Positivity is essential, not cosmetic.** M with `a=4` is the parabola `(b−c)²+8(b+c)+16=0`. It carries `≫H^{1/2}`
  non-positive integral points, which is the same phenomenon as `HU.md` §7.3 (Σ_M). This is why Hu's "signs free" cannot
  carry over. The note should say so explicitly (fix F2).
* **Strength.** The new content is an upper bound for relaxations at *polynomial height*.
  * It improves on `REFINE.md` §2 in the allowed denominator: `r|gcd(X,Y)` instead of `r²|gcd(X,Y)`.
  * It is weaker than REFINE §2 in height, because REFINE needs no height bound. The note states this correctly (§1, last
    paragraph).
  * It does not touch existence, lower tails or B2. The sharpness example (§4) shows that the unit coefficient of the
    per-row support charge δ is optimal.
* **Applicability.** At each prime, the count covers all doubled words `B(w)|Z²` with polynomial R on the X, S and Y
  faces, all cap-one packets with `X≤p^A`, and (via §5) the unweighted-X reflection orbits and the components of the c=1
  root-linkage chart. All of these are upper bounds.

## 2. Line-by-line checks (all by hand unless marked [sympy])
**§0 table and (1).** All three faces give `4/p−1/X=R/Z` [sympy].
* Lowest terms: for X and S this uses `R<p`, R odd and `p∤R`.
* (1) satisfies `1/Y+1/W=R/Z` [sympy].
* `w=u/v` with `u≡−v (R)` gives `(v,R)=1`, so `G=(u+v)/R∈ℤ`.
* If `B(w)|Z`, then Y and W are integral, which is a genuine payment.
* The single root `w=r²/M` satisfies `B(w)|B(r)²B(M)|Z²`.

**§1 Theorem.** The statement matches (TV_ℚ) of FIBRE §2: K=ℚ, r=1, Z⊇Supp D, ε rational, model-dependent truncated count.
The uniformity in S at weight `≤B₀ log H` is as in Hu.

**§1 Applications.**
* Scaling `(x,y,z)=(m/n)(X,Y,W)` preserves the equation, and `m≤3n^{A+1}`.
* Item 1: the part of m coprime to n divides the numerator of `m²XY`.
* Item 2: L holds immediately.
* Item 3 (the critical step), checked:
  * `Z|nX`, because `R/Z=(mX−n)/(nX)` in lowest terms;
  * `v|Z²` gives `den(Y)|Z`;
  * `Z²|nXZ`, so `v|nXZ` and `XY=XZG/v∈n⁻¹ℤ`; XW likewise;
  * `YW=Z²G²/(uv)∈ℤ`.

  So M applies, and `w=Y/W` [sympy] is recovered.
* The Rankin/Euler-product count of n-supported `m≤3n^{A+1}` is correct: `Σ_{l|n} l^{−σ} ≤ Σ_{k≪log n}k^{−σ}`.
* Cap one:
  * `ℓ|r` forces `v_ℓ(X)=v_ℓ(Y)<0`-matching, so `r|X`;
  * `r²|XY` gives L, without needing squarefreeness;
  * the identity `(RY−Z)(RZ₁−r²Z)=r²Z²` holds given `1/Y+r²/Z₁=R/Z` [sympy], and both factors are positive.

  Hence `X≤n^A` alone gives polynomial heights. ✓

**§2.**
* Both surface equations, both Vieta flips, the root products `(a+b)²` and `y(y+P)`, both conic centres and both centre
  values (`a³/(a−4)`, `P²/(P−4)`) are correct [sympy].
* Both quadratic discriminants are nonzero: `a(a−4)` and `P(P−4)`.
* The basic special loci are lines or parabolas: `d²+8s+16=0` and `d²+4s=0` [sympy].
* Positivity gives `a>4` and `x,y>1`, `F>0`, `P>4`, and the flips preserve it. The check: `x'=y(y+P)/x>0`, and `F'>0`
  gives `x'>y/(y−1)>1`.
* Polynomial-curve lemma:
  * M: `k>j ⇒ k=i+j`, so the mate has degree `≤j−i<k`; `k=j>0 ⇒ i=0`, which is the conic case.
  * L: the `y` constant case is correct, because `x+y=y²/(y−1)≠0` at a root. The generic case is `i+k≤j`, so the mate
    has degree `≤i<j`.
* Word bound: a special polynomial curve equals `w⁻¹(L_basic)≅𝔸¹`. Reparametrising makes the maximal coordinate degree
  equal to the projective degree, and each step of the descent lowers the sum of degrees.
* The lemma holds in odd characteristic, including 3, since 4≠0.

All of this is correct.

**§3 rigidity test.** The tuple space is closed. If it were infinite, one could take a curve Γ of tuples and a polar point:
* the orders of the coefficients are bounded below uniformly;
* the leading polar vector is a nonzero function, so some `b_i`, `i>0`, has negative order;
* λ is attained and rational, because `−ord(b_i)/i≤|m|/i`;
* the reduction after `T=u^λt` is a nonconstant polynomial tuple through b, since each `t^i` coefficient of `P(f)` is
  a finite polynomial expression of the coefficients.

Correct. This is a rescaling (Brody-type) replacement for Hu's Lemma 3.1.

**§3 geometric lemma.**
* BDPP produces a strongly movable curve with negative intersection. The general member avoids the finitely many
  special loci of length ≤3D₀, because each nonconstant row projection of W contains a positive row, and positive rows
  avoid every special locus.
* In the reduction, the generic point of a row curve avoids *all* special loci (by the closure ≅𝔸¹ argument plus the
  word bound with degree ≤D₀), and the Frobenius twist keeps it off them, because the loci are defined over 𝔽_p.
* Mori's χ bound for `f_a=Fr_W^a∘f_K` is `−q^a deg f*K_W−g·dim W`.
* The cost of imposing the poles is `≤q^a deg f*D`, and constant degree upgrades ⊇ to =.
* Finitely many rows by the test, and Φ is injective at z, which gives the contradiction.

I found no gap. The decisive new idea, marking the **generic** point over `\overline{𝔽_q(C)}` instead of a closed point
so that infinitely many conditions hold at once, is sound.

**§4.** This is a faithful transfer of Hu §§4–6 as audited in FIBRE §3, with V in place of U_k. Points checked:
* The considered components are an intrinsic finite list, fixed before H.
* The tuple and its diagonal companion `(b_H,t₁,…,t₁)` are q-integral with equal reduction. The companion is a positive
  ℚ-point on the small diagonal, so the tuple's component is a considered one, to which §3 applies.
* The truncated count is `≤B₀ log H+O(1)`, with no factor r.
* `θ<β/6` absorbs the `q³` congruence classes.
* `(c−1)θ>B₀+2` contradicts (3).
* Rows of the minimal marked family are positive, because `A_H` consists of positive images.

**§4 sharpness** [sympy]:
* `4/p=1/X+1/Y+1/W` holds;
* `Y∈ℤ` for `p≡1 (24)` and `l≡5 (6)`;
* `l∤XY`, so both M (`xz=16X²Y/(lp)`) and L (`xyz=64X²Y²/(lp²)`) need l. ✓

**§5.**
* The (4)-based deduction is checked: off `T∪{p}`, `v_l(uv)≤2v_l(Z)` and `v_l(Z)≤v_l(X)`, so `YW` and `XY` are
  l-integral.
* The "`D p^ε`" and "`>p^{η−ε}` on all but `o(p^η)`" corollaries are correct.
* The congruence `w'≡w mod R` follows from `4X≡p`.
* (b): the window `p/4<X≤9p/16` is confirmed at `CAP_TO_ZERO.md` §1. `r|X` gives `r|Y` by valuations, so L applies.
* (a): the HSUPPLY §1 (1) bound `x≤2p/3` is confirmed. THROAT's `u,v≤X²` follows from `uv|X²` itself. The dictionary
  between the RAW/HSUPPLY letters and THROAT's `(X,u,v)` is not spelled out (fix F5).

## 3. Independent computations (scratch `/tmp/tmp.LxO2VMGhHK`, one process each, `ulimit -v 2000000`, ≤45 s)
* [sympy] All the identities marked above.
* **L census at p=73** (integral X,Y with `XYW∈ℤ[1/73]`, `Y≥X`, `X≤N`; `D=4XY−p(X+Y) | 73³X⁴`, which is necessary by
  valuations):

  | N | 250 | 500 | 1000 | 2000 | 4000 | 8000 |
  |---|---|---|---|---|---|---|
  | count | 183 | 225 | 277 | 332 | 420 | 515 |

  Roughly polylog growth, with no visible one-per-X family.
* **X-face doubled words** (all `R<p`, `R≡3 (4)`; coprime `uv|Z²`, `R|u+v`):

  | p | count | `R>p/2` only |
  |---|---|---|
  | 1009 | 396 | 28 |
  | 10009 | 1554 | 102 |
  | 100049 | 4676 | 274 |

  The local exponents decrease: 0.59 then 0.48. This matches the heuristic `Σ_R 5^{ω(X)}/R ≍ (log p)^5`, which predicts
  local exponents `5/log p ≈ 0.62` and `0.48`.

  These are EVIDENCE that nothing contradicts `p^{o(1)}`, not a test of the theorem: at fixed A the theorem has no
  explicit constant, and growth in A at fixed p is not controlled.

## 4. Required fixes (by location)
* **F1 (§0 Result).**
  * Define "label" (`R≤p^A`) and "doubled word" (`w≡−1 mod R`, `B(w)|Z²`) inline.
  * Say that the count is over distinct `(face,R,w)`.
  * Replace "at one prescribed prime … p^{o(1)}" with "at each prime p, `≪_{A,ε}p^ε` with constant independent of p".
* **F2 (§0 Label, §3 opening).**
  * State that §§2–4 are an internal, unrefereed adaptation, and that the §3 geometric lemma (special loci plus a marked
    generic point) is **new**, not Hu's.
  * Add the positivity-sharpness remark: on M at `a=4` there are `≫H^{1/2}` non-positive integral points, the analogue of
    HU §7.3.
* **F3 (§2, case L).** Add "by symmetry" for the case of constant x and nonconstant y, and note that `i=0` with `y∈{0,1}`
  is special.
* **F4 (§3).**
  * Write the Frobenius as the 𝔽_q-linear `q^a` Frobenius of the 𝔽_q-model of W, base-changed to
    `K=\overline{𝔽_q(C)}`, with `f_a*D=q^a f*D`.
  * State that the Hom scheme and the rigidity test are taken over K.
* **F5 (§5 (a)).** Give the one-line dictionary from the RAW §14 / HSUPPLY §1 orbit data to `(X,R,u,v)`, so that "one
  vertex `X≤2p/3`, `p∤X`" visibly means one THROAT item-3 input per orbit.
* **F6 (§0 STATUS delta).**
  * Keep within §1B's 6-line cap by compressing the delta to one clause: "(z136) Same inputs, internal adaptation of Hu's
    method (new geometric lemma): at height `≤n^A`, positive packets with pair products, or two slots and the triple
    product, integral away from n number `≪n^ε` over all numerators; covers polynomial-height cap-one packets and doubled
    words (`notes/z136/THROAT.md` §§1–4; Opus review `data/z136/xreview/REVIEW_THROAT_OPUSC.md`). Upper side only."
  * Keep "Hu's unrefereed deduction" in the condition.
* **F7 (§0 Review).** Replace "none" with this file.

Optional:
* §1 item 3: "m divides nx" is trivial (`nx=mX`); say so.
* The ≤3D word bound is ≤2D on L, since P never changes.

## 5. Coverage pin
**Checked:** everything in §2 of this report.

**Not checked:**
* (V) itself and the faithfulness of its Lean statement;
* Hu's paper text (relied on FIBRE §3);
* RAW §14, ALLOY §1, OVERFLOW §1 (2) and HSUPPLY §8 beyond the quoted lines;
* the F1–F4 screen table, beyond confirming that it makes no positive claim;
* external priority (none searched; the note claims none).

Hand checks are not a proof certificate. A second reviewer of §3 would be prudent but is not required by the gate for a
non-published-record item.
