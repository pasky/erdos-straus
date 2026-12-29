# Hostile review H (Opus): INTERSECT §§6–10 star lemma (9), at d08044a7f

Reviewer: Claude Opus 5.5. This is an independent cross-lab review of Astra work.

Object:
* `git show d08044a7f:notes/z131/INTERSECT.md`;
* the diff `92b2e8b0c..d08044a7f`. It touches only the note: it adds §§6–10 (89 lines) and no scripts or data.

Context read:
* Hughes v1 `h.txt`: §§4–8, pp. 23–36, and Lemma 35 on p. 39;
* REACH `8db1013c0` §4, the single-coordinate centered Schur test;
* SIDESTEP `c8f7eced4` §§1, 4–7, including (FR);
* WIDE `a772426e7` §§10–12.

I glanced at the later commit `22980de09` only to avoid duplicating fixes. My verdict concerns d08044a7f.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical gap in §§6–10. The fixes are about form, labels and interface. There is no CLAIMED proof of ES and
no major flaw.

**Triage.** I propose a RECORD-type *input*, not NULL (§4 below).
* With the (9) ⇒ (FR) corollary, (9) removes the only stated analytic condition of SIDESTEP §§6–7.
* The third strict decrease of REACH (4) would then rest only on the other inputs of SIDESTEP and REACH.
* That chain is a partial-descent statement about one relaxation. It is not an ES result.

**STATUS delta.** None until the following reviews exist:
* a second hostile review;
* a review of SIDESTEP §7 and the REACH chain.

## 1. Architecture checked

| step | claim | check |
|---|---|---|
| §7 star moments | At good sources the absolute degree is ≤ L, and the degree through each affine filter on `(h,j)` mod `r≥L^{10⁹}` (outside the bands) is ≤ `L^{−10⁸}`. Exceptions have mass `≪d₀Yx L^{−10⁵R}`. | OK, see §2 |
| §8 shear | Integral shears `(1 0; l 1)·g` preserve the whole raw graph. At fixed `l_r` every hit test is a filter. Upper zeros are deleted. The shear law differs from `F₀` with small Schur norm. | OK |
| §9 centered norm | `‖ΠAΠ‖≪L^{−10000}` on degree ≤ B, using only the fixed-coordinate bounds. The degree truncation costs `L^{−5·10⁶R}`. | OK, see §3 |
| §10 back to `l=0` | Integer-shear average, then CRT through ≤ B primes (modulus `x^{o(1)}`) against `l≤x^.2`, then the boundary, then (8.10)–(8.11). | OK |

**Circularity.** There is none.
* §§7–10 use only these parts of Hughes: the raw kernel, (4.2), (4.3), (6.1), Lemma 27 (raw, I≠∅), Lemma 31, Lemma 35,
  (8.4), (8.5), the p. 30 absolute bounds and (8.10)–(8.12).
* They use the elementary parts of §§2, 4.2 and 5 of the note.
* They use no major arcs, no comparison term, no GRH, and nothing from WIDE, CORREL or SIDESTEP.
* SIDESTEP depends on (9). (9) does not depend on SIDESTEP.
* WIDE `a772426e7` §§10–12 (the "three whole transfers") cite neither INTERSECT nor (FR). They are independent of this
  note.

## 2. Transferring the degree errors (§7)

**Model star moment.** I rederived it line by line.
* The source is at `e₁`. A neighbor is `z=(h,j)`, `j=D(a−b)`, with ≤ 16 values of h per j by (4.2).
* Fresh lines cost `∏1/(r+1)`. Together with the omission average this gives `Σ_b m(b)·16 ≤ 16`. The bound is absolute and
  needs no `≪_K`.
* With a filter: since `r∤D`, the filter is a nontrivial congruence in `(h,ℓ)`. After the reduction (6.1) at the good
  source, the count is `≪Y/r+Y^{.9}`. With `m(b)≪2^K/Y` this gives `2^K(L^{−10⁹}+Y^{−.1})`. Correct.
* Previously specified lines: this is Lemma 27, raw case `I≠∅`, with E′ the set of specified b-primes. These are never in
  G′, so `j≢0 mod p*` holds and (4.3) applies at the good **root**.
* This is exactly why stars, not paths, are used: goodness is only needed at the single root. The error
  `exp(O(K))(nK(J+1)^{−K}+(nK)^K f^{−1/4})` is correct.

**Transfer by Lemma 35.**
* The neighbor second coordinates are unrestricted. The position tests are only `s(h−νrj)∈[1,16]` and the source box. The
  goodness tests depend on `c/u` only.
* Lemma 35 summed over `≤S²` classes gives `AB S⁴ min(A,B)^{−1/100}`, with `A=d₀YM`, `B=N′`.
* I replayed the log bookkeeping numerically (below). The star costs are `o(log M)`, and the cube errors `M^{−1/1000}` beat
  the filtered moment `L^{−5·10⁸n}`.
* Markov with `n=exp(w^.9)≫R` beats the filter count `exp(o(R))`. Correct.

**Filter reduction.**
* Three box points on one congruence mod `r>C(Ld₀Y)²` are collinear, since the determinant is ≤ `6(Ld₀Y)²`.
* A two-point line reduces to its image mod one prime `r₀`, and singletons reduce to coordinate lines.
* The family of filters depends only on the box, not on the source. So the union bound is legitimate.
* Above the bands is automatic: `Y ≥ ∏ e^{w_i}` gives `Y²>e^{2w_K}`.

**Deletion is vertex-wise in the actual arithmetic graph.** Since `|K|` is symmetric, every retained vertex has its in-
and out-degree bounded. The bounds in §§8–9 are therefore actual fixed-coordinate estimates and not model means. This is
exactly the caveat in REACH §4 ("not their means over arithmetic graphs"), and §7 meets it.

## 3. The Doob/symmetrization step (§9) relative to REACH §4

§9 replaces the Doob differences of REACH by the swap `l_r↔y_r` on independent copies. The two are equivalent. I checked
each step:
* `E_yH(y)=0` holds edge by edge, because H is centered by the full shear law.
* `Δ_r=F(h_{r−1})−F(h_r)`: the constant `E_lF` cancels, so `|Δ_r|≤2`. Also `Δ_r=0` unless `l_r` or `y_r` hits.
* `Δ_r` is antisymmetric under the measure-preserving swap. This gives the half-difference of `ḡf`.
* The product rule and Cauchy follow, with the unweighted Schur test (degree ≤ L both ways).
* Both lines of (11) hold:
  * the `y_r` hit is independent of `v(l)`;
  * for the `l_r` hit, split `E_r v` (probability ≤ 7/r) from `v−E_r v` (pointwise fixed-`l_r` degree ≤ `7L^{−10⁸}`, then
    the sector inequality `Σ_r‖v−E_r v‖²≤B‖v‖²`).
* The result `≪(Lw·B·L^{−10⁸})^{1/2}` agrees with REACH (8) at `H=L`, `δ=7L^{−10⁸}`, `p_*≤7L^{−10⁹}`.

**Nontriviality of the sheared tests.** I checked this with `Q=(u,v′)`, `v′=v+lu`, `P=(uh−νcj, v′h−νd′j)`:
* `t=C` reads `(uh−νcj)v′≡C(∏G′−j)`. If `r|v′`, the j-coefficient is C≠0.
* `t′=C′` has coefficients `u(v′,−νd′)`, which are nonzero for `r∤u`, by `det=1` and `r>|ν|`.
* `W` behaves like `t=C` with `C=−ν`.

**Truncation.**
* The bound `4(9/1000)^B·E4000^N` with `P(nonzero at r)≤14R/r` and `Σ1/r≤2w` gives `exp(−4.7·10⁸Rw)≤L^{−10⁷R}`
  (replayed).
* Path triangle inequality: `‖hi(w_k)‖≤(2L)^k L^{−5·10⁶R}`.
* Telescoping `w_k−u_k=(1−Π)w_k+ΠA(w_{k−1}−u_{k−1})` gives a total `R(2L)^{2R}L^{−5·10⁶R}`. Correct.

**Shear invariance (§10).**
* The shear sends g to `(1 0;l 1)g`: `(u,v,c,d)→(u,v+lu,c,d+lc)`. So `c`, `r_P`, the lines `ker(u,−νc)` and all first
  coordinates are fixed, and det is preserved.
* Hence the goodness, list, degree and upper-zero tests are all invariant.
* The boundary fraction is `x^{.2}d₀YM/N′=x^{−.8+o(1)}`, and the note's `x^{−.6}` is safe.

## 4. Challenges attempted, none successful

1. **Coboundary masks.** A mask `F=χ_r(t)χ̄_r(t′)` with a multiplicative character is a vertex coboundary, because
   `t=mk` splits across P and Q. It would leave `‖A‖≍‖raw‖`. It is excluded by the restriction to ≤ 3 marks per prime,
   which is exactly the hit sparsity used in §8. The restriction is essential. Do not relax it to "any function of t mod
   r".
2. **Adversarial β aligned with m-dependent F.** Take `β(k)=∏_r(1−2·1[k≡κ_r])` and `F=∏_{r∈T_m}(…)`, which cancels β at
   the primes where `C_r/m≡κ_r`. The centered gain is only `L^{−2}·O(Σ_{T_m}1/r)≤L^{−10⁹}`, consistent with (9).
3. **Primes of 𝓛 above M.** Here `max𝓛=exp(L/e^{w^.98})>M_min`. Single-prime masks are trivially ≤ `L^{−10⁹}`, and the
   argument nowhere needs `r<M`.
4. **"Too good" check.** (9) is p-free, generic and centered. Its whole saving comes from events of probability `1/r` at
   `r≥L^{10⁹}`. It does not touch the F1–F4 screens, and the note says so.

## 5. Required fixes, by location (none blocking)

1. **§0.** Give (9) its own Result, Label, Scope and Triage. `22980de09` adds only a Result sentence.
   * Label: PROVED relative to the Hughes v1 raw-part internals listed in §1 above. It uses **no GRH**, no major arcs, and
     nothing from CORREL or WIDE.
   * Scope: centered only; `M` in the stated range; β rough; ≤ 3 marks per prime avoiding `0,−ν`; 𝓛 outside the bands;
     no dependence on h.
   * Triage: as above.
   * Review: cite this file; a second review is owed.
2. **§6 interface.** The pointer to `4a6e06976` §1 is stale. Give an explicit (9) ⇒ (FR) corollary at `c8f7eced4` §6,
   with the law comparison: conditional C given W versus independent C, which differ by `O(1/r²)`. `22980de09` appears
   to do this, and its TV argument is correct.
3. **§6 header.** Replace "same relative inputs" with the exact list. Note that the M-range and the costs in §7 are
   non-vacuous only for `w^{.02}>3`, i.e. `w≳10^{24}`. This is consistent with "no effective onset" (replayed).
4. **§7.** State three things explicitly:
   * filters live in the shear-independent local coordinates `(h,j)` of the unsheared source, so §8's sheared tests are
     filters;
   * deletion is vertex-wise, so in- and out-degree are both bounded;
   * `Y²>e^{2w_K}` makes the replacement prime above the bands automatic.
5. **§8.**
   * The deletion at `r|P₁` is a *total-mass* bound, taken from P's side, and not a row bound at Q. Say so.
   * State that after the deletions no retained edge carries an observation at a prime dividing `P₁Q₁`. §9 needs this.
6. **§9.** Cite REACH §4 (8) as the general inequality; the symmetrization is a variant of it. State that the Schur test
   is unweighted.
7. **§10.** Write the shear as left multiplication of g, so that the invariance of `c` and `r_P` is visible.

## 6. Coverage

**Checked by hand:**
* all of §§6–10;
* the Hughes steps they invoke, against `h.txt`: (4.1)–(4.4), (5.2)–(5.6), (6.1), (7.1)–(7.2), Lemma 27, Lemma 31, (8.3)–(8.12)
  and Lemma 35;
* REACH §4;
* the interface to SIDESTEP §6 (FR), including the shared W and the same mark set on both copies;
* the M-range of SIDESTEP §7 ⊂ the range of (9);
* `𝓜_g⊂[L^{10⁹},exp(L/e^{w^.98})]` via `L^{1−η}`.

**Replayed numerically** (`uv`, one process, under 1 s, in a mktemp scratch directory): the log-scale growth comparisons
(a)–(g) of §§7 and 10, and the truncation constant of §9.

**Not checked:**
* §§1–5 beyond the parts §§6–10 reuse;
* Hughes's own proofs of (4.3), (6.1) and Lemma 35;
* SIDESTEP §§1–3, 5 and 7, and the REACH (A)/(B) chain, COVER and CHARGE;
* WIDE §§10–12 on their merits.
