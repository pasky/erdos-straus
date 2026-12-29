# Hostile cross-lab review: z131 INTERSECT at `23d29bcd8` (Opus)

Reviewer: Claude Opus (side agent `z131-rintersect`), for Astra-authored `notes/z131/INTERSECT.md`.
Object: `git show 23d29bcd8:notes/z131/INTERSECT.md`. I also read the follow-up `92b2e8b0c` (§3 fix) and compared it
against my own count.
Sources: Hughes v1 `h.txt` §§4–9, pp. 23–36, line by line where INTERSECT cites it (Lemmas 25–27, (4.1)–(4.4),
(5.1)–(5.6), (6.1), (7.1)–(7.3), Lemma 31, (8.1)–(8.12), Lemma 32, Lemma 35). WIDE `643c46606` §§1–3 and 7, with the
verdict lines of its §7 reviews G/H/I. CORREL §0.

**Verdict: ACCEPT-WITH-FIXES**, triage **NULL**, STATUS delta none.
* I found one real local error, in §3's one-point law. It was found independently by REGISTER and by me, and it is
  repaired correctly at `92b2e8b0c` (§1 below). It does not propagate.
* I found no gap in the architecture of §§2, 4 and 5 at the sketch level of rigour the note uses. That architecture is:
  raw-only operator with a centred mask, new `SL₂(𝔽_r)` registers, congruence saving at fixed fields, degree truncation
  with telescoping, and CRT transfer of a truncated polynomial plus a positive majorant.
* The remaining fixes concern exposition and labels.
* No CLAIMED proof and no major flaw, so no alert was sent beyond the §3 confirmation the parent asked for.

## 1. §3 local count (the point the parent asked about): confirmed error, fix verified

Setting: det `δ=Dν(a−b)≢0 mod r`, and `(P,Q)=(g_rEz,g_rEz′)` is uniform over the `r(r²−1)` pairs of determinant δ,
because SL₂ acts simply transitively on them. For a mark `C≠0`, `P₁≠0` gives `r−1` choices, and `Q₂=DbC/P₁` is then
forced. This leaves `P₂Q₁ = DbC−δ = D[b(C+ν)−aν]`:
* If the right side is nonzero, there are `(r−1)²` pairs, so `P(t=C)=(r−1)/(r(r+1))`.
* If it vanishes, there are `(r−1)(2r−1)` pairs, so `P(t=C)=(2r−1)/(r(r+1))≈2/r`. This is the class where `t′≡0`,
  i.e. `P₂=0`, which forces `t=δ/(Db)`.

The original text has two problems:
* It gives `r/(r²−1)`, which is wrong in the lower-order term.
* It says "both are `1/r+O(1/r²)`", which is false on the special class.

The det-zero value `1/(r+1)` (Q=λP, `t∝P₁P₂`) is **correct**. (I first suspected it too, but `t=λP₁P₂/(Db)`, not
`P₁²`.)

**Replay.** I enumerated all pairs for `r=5,7,11`, `Db∈{1,2}` and all `δ≠0`, using exact fractions, in a `mktemp -d`
scratch directory with `uv`, `ulimit -v 1e6` and under 1 s.
* Generic values: `{2/15, 3/28, 5/66}`, which equals `(r−1)/(r(r+1))`. The note's `r/(r²−1)` would give
  `5/24, 7/48, 11/120`.
* Special values: `{3/10, 13/56, 7/44}`, which equals `(2r−1)/(r(r+1))`.

**Consequences.** I checked every use of the one-point law.
* **(4), the mean.** The deviation is `O(1/r)`, but only on b-classes `b(C+ν)≡aν` (t side) and `bν≡a(C′+ν)` (t′ side).
  `92b2e8b0c` adds these classes by letting C, C′ range over marks ∪ {0}, with at least one a mark. That gives
  `4·4−1=15` classes, each a genuine single class of b, because `C+ν≢0` and `ν≢0`. The `r|a−b` class is the case
  C=C′. The bound form `2^K∑(1/r²+1/(Yr))` is unchanged. ✓
* **The hit bound `≤12/r`.** Each mark has probability `<2/r` (or `1/(r+1)` at det zero), and there are six (mark, side)
  pairs. ✓ (In fact at most one t-mark can be special, so it is about `8/r`.)
* **(5), fixed fields; §4.1's `48/r`; §4.2's `12j/r`.** These use only the hit bound or congruences, not the one-point
  law, so they are unaffected. ✓

`92b2e8b0c` states all of this correctly.

## 2. Line-by-line checks of the main deductions

**§2 reduction, raw versus comparison.**
* After Cauchy in h, the mask becomes `F(ah−ν)F(bh−ν)=F(mk)F(rs)`, which is exactly (2) on the raw equation. ✓
* `Q_Y^F−μ²Q_Y` is a pure raw sum, so no comparison kernel and no weighted major arcs appear. This is correct and is
  the point of the construction.
* The unmasked `Q_Y≪xYU^{−210}` is taken from WIDE §§2,7 at the *new* parameters, and needs the parameter checks.
* (3) checked: with `P=(Dbm,s)`, `Q=(Dar,k)` one gets `P₁Q₂/(Db)=mk`, `Q₁P₂/(Da)=rs`, and `det(P,Q)=D·ν(a−b)` gives
  `b(t+ν)=a(t′+ν)`. Both quotients are integers on every state, since G | P₁. ✓
* The mask is independent of the auxiliary D-list, so (8.12)'s harmonic removal is untouched. ✓
* Shared-prime pairs, a=b and bad states are removed absolutely using `|H|≤1`. ✓

**Parameter replay of §2 (asymptotic).**
* Dirty: `K log J=w^{1.1}≫ log U=300w, log R=w^{.86}`; `K log(KR)≈w^{1.16}=o(e^{w^.7})`.
* Bands: `log Y≤e^{w^.75}`; spacing 16 = 8c with c=2 ✓.
* (8.11): `log d₀≪KJ·2w_K` gives `log log d₀≈w^.8+w^.7`, which is `<w^{.86}` ✓.
* Lemma 35: the error is `ABS²min^{−1/100}`, so the saving is `x^{−1/(200w²)}`, provided `log S=o(L/w²)`.
* New primes: `B·L/e^{w^.98}=10⁸w e^{w^.86−w^.98}L=o(L/w²)` ✓.
* (7)-type measure in WIDE §7 at `log Y≈e^{w^.7}`: `j(log U+Kw)≈Lw^{1.3}e^{−w^.7}=o(L/w²)` ✓.
* All of these hold for large w only. Rough onset: `w^.86>w^.8+w^.75+…` needs w of order 10³–10⁴, and a nonempty 𝓛
  needs `w−w^.98>log(10⁹w)`, i.e. w ≳ 500. So the statement is meaningful only for `log log p` of order 10⁴. That is
  harmless because the note disclaims any effective onset, but it should be said (F5).

**§4 registers and Schur estimates.**
* *Frame lift on `Q⊂L²(SL₂(𝔽_r))`.* I checked all four entry types against `ι M ι* = (P/Q)M_h(P/Q)`:
  * active→active: `h(g)δ`;
  * active↔constant: `h(g)N^{−1/2}`;
  * constant→constant: the partial average.

  Together with the weight `N^{−1/2}` per active coordinate, the forward costs are `4` on I and `48/r` off I. These match
  "retain/release, net weight 1" and "sum over labels = uniform probability". ✓
* *(5), the key algebraic estimate.* With z′ fixed, `z=hz′+ℓDw_{z′}` and `ℓ=a−b`. Each test becomes affine in (h,ℓ):
  * For t, the h-coefficient is `Q₁Q₂`; if `Q₁=0`, the constant `−CDa≠0`.
  * For t′, the ℓ-coefficient is `Q₁DW₂=−νD` when `Q₂=0`.

  I re-derived all four sub-cases ✓. The box from (6.1) needs only goodness of the fixed end, as in Lemma 27's comparison
  part. The count `(1+A′/d)(1+B′/e)≪Y/∏r+Y^{.9}`, against weight `2^K/Y`, gives (5) ✓. The reverse direction is
  symmetric, with constant `−C′Db` ✓.
* *(7).* The sum is `binom(B,i)24^iL^{−10⁹i}`, where `log B≈w^{.86}≪10⁹w`, plus `(24B)^{T₁}Y^{−.1}` with
  `T₁log B≈10⁶w^{1.86}≪e^{w^.7}` ✓.
* *Partition into input-active / output-active / neither.* Each piece is a submatrix, so the Schur bounds apply
  piecewise ✓. The "neither" part is block-diagonal in (E, λ), with scalar `Σ_{J₁∩E=∅}𝔼h_{J₁}`. Adding back the J₁ that
  meet E costs `B·L^{96−10⁹}` ✓.
* *(6).* I re-derived the truncation error independently: the coefficient of f(S) is the partial alternating sum
  `(−1)^{T₁−1−|S|}binom(Ht−|S|−1,T₁−1−|S|)`, which gives an error `≤1+2^{T₁}binom(Ht,T₁)`. That is sharper than (6) ✓.
  The loop-operator Cauchy step is valid: `∫Z|y|²=⟨y,M_Zy⟩` with y kept in range Π, so no |y| leaves the degree space.
  The bound `(1+3^{T₁})(96w)^{T₁}/T₁!≈L^{−7·10⁶}` ✓.
* *Dirty sectors and the norm `‖A^H‖=O(1)`.* The new multiplications are diagonal in g, so the masked operator is
  fibred over g. The block Schur test with `‖M_H‖≤1` therefore gives the absolute raw bounds (Lemma 27 raw, plus
  `4^K=e^{O(w^.3)}` sectors) ✓.

  The masked operator does **not** have bounded norm on the full old space. Hughes never bounds `‖𝒜‖` either:
  adversarial ω makes `sup_ω‖A_ω‖` huge. The `O(1)` holds only after the old `KR` compression, which is exact on words
  from the vacuum. The note says "on the old compression" but should state this explicitly (F2).
* *§4.2.* The step `P(obs≠0)≤12j/r` is independent across r ✓. The arithmetic of (8) checks:
  `4(9/1000)^B e^{192000Rw}=L^{−4.69·10⁸R}≤L^{−10⁷R}` ✓.

  Telescoping holds: `v_k−w_k=ΠA(v_{k−1}−w_{k−1})−(1−Π)w_k`, where `w_k` is the *unprojected* word. The path bound is
  applied only to unprojected words, which is what makes it valid ✓. The positive-start / absolute-word comparison holds
  because the start, `Π_ω` and the raw kernel are all nonnegative ✓.

**§5 transfer.**
* Arithmetic positions are `gEz_j` (Lemma 31), so the mask modulo r is the model function of g mod r. Lemma 35 makes
  g mod S uniform on SL₂(ℤ/S), which gives the line laws and the extra laws by CRT ✓.
* The subsets S⊆𝓛 with |S|≤B number at most `|𝓛|^B=e^{o(L/w²)}`, and the classes and coefficients are covered by the
  same log bound ✓.
* The majorant is positive and its per-path model mean is uniform; with the absolute model trace `O(1)^{2R}` this gives
  `L^{−5·10⁶R}` ✓.
* Final chain: `L^{−7000R}` gives `L^{−3500}` per (8.11), then `L^{−3400}` after the `O(L)` overlap, then
  `≪xYL^{−1000}` after the dyads, then (1) at `xL^{−499}` ✓.

**Prime coincidences.**
* 𝓛 avoids the bands, so D, a and b are units mod r ✓.
* Every r is larger than |ν|, s, u, g₀, d ≤ L^{10} ✓.
* `r<x^{1/(2w²)}≤k`, so r never equals the large prime ✓.
* `r<p`.
* r dividing m only produces a blank ✓.
* In the example, the marks `C=4sub−u` (b≡0 and b²≡−4pg₀) are distinct and nonzero, given the stated exclusions of
  `1+64pg₀s²` and `1+64pg₀u²` and `r∤4pg₀su` (automatic by size) ✓.

## 3. Required fixes (by location)

1. **§3 one-point law.** Done at `92b2e8b0c` and verified above. Keep the 15-class count.
2. **§4 opening and §4.2, "‖A‖=O(1)".** State that this is the masked operator on (old `KR`-compressed) ⊗ (full new
   space), proved fibrewise in g by the block Schur test. State also that it fails without the old compression. Write the
   telescoping recursion explicitly. Say that the ω-picture path bound and the register-picture norms are identified by
   Lemma 25.
3. **§4.1, "the other costs at most O(L^96)".** This holds only because the other direction's I≠∅ part is itself bounded
   by (7). Say so; otherwise a reader sums `4^{|I|}` over I and gets `(4B)^{T₁}`.
4. **§4.1, loop-operator paragraph.** Display the Cauchy inequality with `Φ_t=Σ_s c_{st}Z_{st}g(s)/g(t)` and
   `‖ΠM_{Φ_t}Π‖` bounded via ι*. State explicitly that the `|J|=T₁` subsets of `binom(Ht,T₁)` meeting the active set use
   (5).
5. **§0 Label.** Add, as CORREL does: "in conventional terms conditional on Dirichlet GRH (Lean-checked, unrefereed),
   on correctness of Hughes v1 proof internals, and on WIDE §§2,7 (reviews G/H/I, ACCEPT-WITH-FIXES)". Add an onset
   remark: only asymptotic, roughly `log log p ≳ 10⁴`.
6. **§1.** Clarify or delete "This variant does not need the marked primes below the band primes." In the example, note
   `r∤4pg₀su` for distinctness of the marks.
7. **§4.2.** Delete the abandoned "factor 2 for the tail" bound (`4(9/2)^B…`), which is not used. This is the same kind of
   fix as WIDE review H's fix 3.
8. **§0 Review line.** Update it after reviews.

## 4. Coverage and what was not checked

**Checked:**
* all of §§1–5 at the stated sketch level, against Hughes's text;
* the exact local count, by brute force at r=5, 7, 11;
* all exponent arithmetic in (4)–(8) and the §2 parameter list.

**Not checked:**
* WIDE §§2,7 internals: the Q_Y bound at the new parameters, including major arcs and (8.13)–(8.14). I relied on its
  reviews and on the parameter list.
* Proofs of Hughes Thm 24 and Lemmas 26, 27, 32 and 35 beyond reading them.
* The GRH inputs.
* Effective constants.
* Any numerical test of operator norms, which would be infeasible at meaningful scales.
* Downstream uses: whether the absolute `xL^{−200}` error suffices when μ is small. That is scoped out in the note.
