# Hostile cross-lab review: z131 INTERSECT (`23d29bcd8`, `notes/z131/INTERSECT.md`)

Reviewer: Claude Opus (side agent z131-rintersectc). Author: Astra (GPT). Scope as requested: form and substance, with focus on
§4.2 (union truncation over high degree), §5 (arithmetic transfer: errors and counts), the Boolean approximation, and the
§3 local laws that feed both. Primary source: Hughes arXiv:2612.15815v1, local `h.txt` (pp. 23–39 read: §4 kernel (4.1)–(4.5),
§5 (5.1)–(5.6), Lemmas 25–27, §8 Lemma 31, (8.2)–(8.12), Lemma 32, Lemma 35). WIDE read at `643c46606` §§2, 7.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED ES proof is involved. I found one genuine error, in the §3 one-point law, which
makes the case analysis behind (4) incomplete. It is local, and the bound (4) survives with a larger list of exceptional
classes; I replayed this exactly. There is no error in §4.2 or §5 as arithmetic. Several "O(1)" claims should read
`exp(O(K))`, but that does not matter. Triage NULL (pointwise partial-transfer input) is right; STATUS delta none.

## 1. Main error: §3 one-point probabilities, and the case list in (4)

**Claim (§3):** "at any specified nonzero value the probability for t is `r/(r²−1)` (choose `P₁≠0`, then one Q)… Both are
`1/r+O(1/r²)`." **This is false at one value.** If `P₁≠0` the second coordinate `Q₂=tDb/P₁` is fixed. Then `det(P,Q)=δ` fixes
`Q₁` only when `P₂≠0`. When `P₂=0` it instead forces `P₁Q₂=δ`, i.e. `t=δ/(Db)=νa/b−ν`, and then all r values of `Q₁` are
allowed. The exact law (with `δ=νD(a−b)≢0`) is:

* `P(t=c)=(r−1)/(r(r+1))` for c ≠ 0 and c ≠ c\*:=`νa/b−ν`;
* `P(t=c*)=(2r−1)/(r(r+1)) ≈ 2/r`. This is the event `P₂≡0`, i.e. `k′≡0` and `t′≡0`, which is consistent with
  `b(t+ν)=a(t′+ν)`.

The same holds for t′ at `νb/a−ν`, via `Q₁≡0`.

**Consequence for (4).** The note says "the total variation error is `O(1/r²)` unless a simultaneous hit is possible". That
is false when a mark C equals c\*, i.e. `b(C+ν)≡aν (mod r)`. In that case the TV is about `1/r`, yet t′ is blank (0 is never
a mark). **Fix:** take the exceptional classes to be `b≡a(C′+ν)/(C+ν)` with `C,C′ ∈ marks∪{0}`. That gives at most 16
classes including `b≡a`, against the note's "nine". Then (4) holds as stated with a changed constant, because the argument
only needs boundedly many b-classes mod r. The hit bound `≤12/r` also survives, since each mark has probability `<2/r`.

**Replay** (exact enumeration; `uv run --offline --no-project`, in a fresh `mktemp -d`, under 60 s, about 10 MB):

* Over all of `SL₂(F₁₃)` (2184 elements), with ν=3, D=5, a=7, b=2: the identity `b(t+ν)=a(t′+ν)` holds on every element.
  `P(t=c)=12/182` for generic c and `25/182` at c\*=1 (=νa/b−ν mod 13), against the note's `r/(r²−1)=0.0774`.
* At r=101, enumerating all pairs `(P,Q)` with `det=δ` (1 030 200 pairs):
  * three generic marks: TV against the independent uniform law = 8.8e−4 ≈ 9/r², so `O(1/r²)`;
  * marks with c\* = 58 included: TV = 1.04e−2 ≈ 1/r.

## 2. §4.2: union truncation above degree B (checked line by line, holds)

* **Subset inversion.** The path product Φ is a function of the abstract observation vector. It is bounded by 1 because
  `|FF′−μ²|≤1`. Each Möbius summand φ_J depends only on J, vanishes unless every prime in J is observed, and has
  `|φ_J|≤2^{|J|}`. The truncation through `|J|<B` has degree <B, so `(1−Π)Φ=(1−Π)(Φ−trunc)`. The error bound
  `(1+3^B)binom(N,B)` follows from `binom(N,j)≤binom(N,B)binom(B,j)` (j≤B≤N), which I checked. It holds pointwise, so it is
  also valid on the arithmetic side.
* **Independence.** It is used only across primes: the g_r are independent and the path fixes the positions. No independence
  between edges is assumed, which is correct: closed paths repeat edges.
* **(8).** The per-edge hit probability is ≤12/r (§1 above). Over 2R edges, `𝔼4000^N ≤ exp(3999·24R·Σ1/r)` and
  `Σ_{r∈𝓛}1/r ≤ w−w^.98+O(1) ≤ 2w`, giving `exp(4000·48Rw)`. Also `binom(N,B)² ≤ 4^N 1_{N≥B} ≤ 1000^{−B}4000^N`. Then
  `4(9/1000)^B ≤ exp(−4.71·10⁸Rw)`, so the total is `≤L^{−10⁷R}` (≈4.7·10⁸ against 1.9·10⁵ plus 10⁷). ✓ The L² error is
  `≤L^{−5·10⁶R}`. ✓
* **Triangle inequality in the line-variable model.** The paths carry nonnegative coherence indicators, so the high-degree
  part of `A^j u` is at most `L^{−5·10⁶R}‖|A|^j u‖`. Here |A| is the absolute **raw** kernel (no comparison term), and
  Lemma 25's isometry works for any kernel values. ✓
* **Telescoping.** `D_k=(1−Π)A^k u+ΠA D_{k−1}` needs exactly the high-degree bound for the unprojected words, which is what
  the note proves. ✓
* **Norm bounds ("O(1)").** The norms ‖|A|‖ and ‖A‖ (masked, old-compressed at KR) are in fact `≤ C·4^K` per step. In
  (7.1)–(7.2) the raw I=∅ bound is absolute (≤16). The I≠∅ terms have `ε=KR(J+1)^{−K}+(KR)^K f^{−1/4}`. The sum runs over
  4^K sectors, with `Ym(a)≤2^K`. Since `K=w^.3`, this is `exp(O(w^.3))^R`, not `O(1)^R`. It is harmless against
  `L^{−5·10⁶R}=exp(−5·10⁶Rw)`, but the note should say so (fix F2).
* The useless intermediate bound `4(9/2)^B exp(336Rw)` ("if one only uses a factor 2") is confusing; delete it (fix F3).

## 3. §5: arithmetic transfer (holds; counts checked)

* **Exactness at extra primes.** By Lemma 31 / (8.9) the arithmetic positions are `P_j=gEz_j` with the integer root g. So
  `mk = P₁Q₂/(Db) mod r` exactly, because r∤Db: the marked primes lie outside the bands and r>L≥|ν|. Therefore the arithmetic
  path factor is the model function evaluated at `g mod r`. ✓
* **Coefficient-free trace.** The transfer is on the operator trace, which has no endpoint coefficients. So it is irrelevant
  that on the support of f the coordinate `k` is prime, hence ≢0, while in the model `Q₂≡0` has probability ~1/r. The note's
  phrase "whether or not intermediate positions have nonzero endpoint coefficients" covers this. ✓
* **Counts.**
  * Subsets: ≤`(max𝓛)^B`.
  * Classes: `∏|SL₂(F_r)| ≤ (max𝓛)^{3B}`.
  * Coefficients: `2^B` for the polynomial and `1+3^B` for the majorant.
  * Lemma 35 error: `AB·S_tot²·min(A,B)^{−1/100}` per class. With `S_tot=S_old·∏J`, the min is at least `x^{1/(2w²)}`.
  * In total, log ≪ `B log max𝓛 = 10⁸Rw·L·e^{−w^.98} = L·exp(w^.86−w^.98+O(log w))`, which is `o(L/w²)`. ✓ The overall
    `x^{−c/w²}` error is negligible against `L^{−8000R}=exp(−8000w·e^{w^.86})`. ✓
* **Majorant.** It is positive and equals a sum of B-set indicators, so it transfers class by class. The model mean per path is
  `≤L^{−5·10⁶R}`. The absolute model trace `Σ|w(p)|1_V∏(p+1)^{−1} = ⟨u,(|A||A|*)^R u⟩` is `≤(C4^K)^{2R}`. ✓
* **(8.10)–(8.11).** `(L^{−7000R})^{1/(2R)}=L^{−3500}`, and `#_j^{1/(2R)}≪1` needs `log(d₀Y)+KJw=o(R)`:
  `exp(w^.8+w^.75)≪exp(w^.86)`. ✓ This gives `≪d₀Yx L^{−3400}`, then a difference of `≪xYL^{−1000}`, then (1). ✓
* **The upper end of 𝓛 is essential, and correctly placed.** Falsifier I ran by hand (heuristic, not a proof): if 𝓛 reached `x^c`, a typical t would
  have hit-product ≥x on a positive proportion of t. F could then encode `(k/p)` and destroy (1). That happens for
  `F(mk)=1[(−pg/k)=1]`, α=ξ=γ=1, whose sum is about `x(log 2)^K/L ≫ xL^{−200}`. In the stated range the typical hit-product is
  `x^{o(1)}`. A large hit-product needs about `e^{w^.98}` hits, against a Poisson mean of 3w, which has superpolynomially small
  probability. This is the same scale separation the proof uses (B ≪ e^{w^.98}). **Recommend** stating this falsifier in the
  note (fix F5).

## 4. Other parts (spot checks)

* **§1 example.** The marks `−u` and `u(4sb_±−1)` are distinct, nonzero, and satisfy `C+ν≠0` exactly off the factors of
  `1+64pg₀s²` and `1+64pg₀u²`, as claimed. The roots are distinct since r∤16pg₀ (r<p, r>g₀). ✓
* **(5) fixed fields.** I checked every case: Q₂=0 or Q₁=0, and t, t′. The coefficient claims hold. Note that W₁≠0 when
  Q₁=0 because `det(Q,W)=−ν`. The count `(1+A′/d)(1+B′/e)/Y ≪ 1/∏r+Y^{−.1}` holds via (6.1). ✓
* **(6) and (7).** The arithmetic `(1+3^{T₁})binom(Ht,T₁)`, `L^96=exp(48·Σ1/r)`, `24B L^{−10⁹}≪L^{−10⁹+o(1)}` and
  `T₁ log B=10⁶w^{1.86}=o(e^{w^.7})` all check. ✓
* **The Cauchy step for the truncation error.** `∫Z|ψ|² = ⟨ψ,M_Zψ⟩` keeps ψ in ran Π, so the compressed loop bound is
  legitimate. ✓
* **§2 parameter bullets.** `K log(J+1)=w^{1.1}≫log U=300w`, `K log(KR)=w^{1.16}=o(e^{w^.7})`, and `log d₀≪J e^{w^.75}`
  (since `w^.7+2.8w^.3<w^.75` eventually). WIDE (7) holds with `j≈2Le^{−w^.7}`, where `Kj log j=o(L/w²)`. `k>Z` and
  `|t|≪LY=o(Z)` both hold. ✓ All of this is asymptotic only, with no effective onset, as the label says.

## 5. What I did not check

* The §4.1 frame-lift Schur argument. I checked its structure: the multiplication operator is lifted with entries taken
  before Q, the frame restores Q, the `|SL₂|^{∓1/2}` weights cancel, and the mean, I≠∅ and truncation pieces are separated
  correctly. I did not write out every block. This is the novel core of the note, and the least detailed part.
* WIDE §§2, 7 and CORREL themselves. They are unreviewed inputs here, and they were run at different parameters
  (WIDE: J=l^.05, R=l^.3, K=√w, U=e^{w^{5/4}}). INTERSECT §2 re-derives the uniformity at the new parameters
  (J=e^{w^.8}, R=e^{w^.86}, K=w^.3, w₁=e^{w^.7}, U=L^300). I spot-checked those bullets, not WIDE's major-arc and GRH steps.
* Hughes's Lemma 35 proof, the GRH input, and Hughes §§1–3 and 9.
* No large computation was run. The only computation is the replay in §1 above.

## 6. Required fixes by location

* **F1 (§3, (4); required).** Correct the one-point law: `(r−1)/(r(r+1))` at generic c and `(2r−1)/(r(r+1))` at
  `c*=νa/b−ν`, with the mirror value for t′. Enlarge the exceptional b-classes to `C,C′∈marks∪{0}` (≤16 classes). Restate
  "simultaneous hit" accordingly. The bound (4) is unchanged.
* **F2 (§4 opening, §4.2, §5).** Replace "O(1)" for ‖A‖ and the absolute words or traces by `exp(O(K))` per step, and note
  that this is absorbed by `L^{−5·10⁶R}`.
* **F3 (§4.2).** Delete the `(9/2)^B` display.
* **F4 (§0).** Under Label/Review, say explicitly that the §2 uniformity bullets re-run WIDE and CORREL at new parameters
  and need their own review. Keep "Review: none" → point to this file.
* **F5 (§1 or Limit; recommended).** Add the scale falsifier: allowing 𝓛 up to `x^c` would let F encode `(k/p)`. So the
  `B log max𝓛=o(log x/w²)` constraint is sharp in kind.
