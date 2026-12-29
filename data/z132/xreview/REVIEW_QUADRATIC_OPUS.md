# Hostile cross-lab review: z132 QUADRATIC §§1–2 (Opus 5.5, reviewing Astra work)

Reviewed object: `git show 040e3d049:notes/z132/QUADRATIC.md` (90 lines; the diff `471e59584..040e3d049` touches only
this note and adds no scripts or data). Context was read from `git show cc2067698:notes/z132/SMOOTH.md`.

**Scope of this review: §0, §1 and §2 of the note at `040e3d049` ONLY.** The parent reports that the reduction
"(A),(B) suffice" was later supplied in §§3–6 at `0943ee971` and `76a629a19`. **I have not read or checked those
commits or any later section.** Nothing below certifies them, and my §1 finding refers only to the text at `040e3d049`.

## Verdict

**ACCEPT-WITH-FIXES for §2 (the single-tag grid lemma and the estimate (2)).**
**At `040e3d049` the claim in §1 is unproved, as I found it.** It was supplied later, and that later work is outside
this review.

Triage NULL is appropriate. A scoped PROVED lemma (§2) sits inside a conditional, non-STATUS result.

## 1. The grid lemma in §2 (the main focus): checked line by line, correct

* **CRT shift structure.** The roots of `F_g(Ez)≡0 mod qPU` are `z/(qPU) = translate + Σ ε_l·[2z_l(EqU(P/l))^{-1}]_l/l`,
  with `ε∈{0,1}^J`. Correct. `z_l≠0` because `l>L^{10⁹}` and `l∤4pg`.
  * For a fixed U, q ↦ shift_l is a bijection on units mod l, so the shifts are independent and uniform on
    `{1,…,l−1}/l`.
  * The exceptional digit set depends on U, which is harmless because U is fixed in (2).
  * The translate depends on q, but the union over arc positions covers that.
* **Arc length.** `a=2X/(EqPU)`. Using `Pq≈4bs`, `b≍X_{i−1}`, `S=2^J e^{−σ_i}/E`, I recomputed
  `2^J a ≍ e^{σ_i}/U`. Since `U≤e^{σ_i/4}`, this gives `2^J a ≥ e^{.7σ_i}` eventually, and also `a<1`.
* **Coupling.** Partition the circle into `l−1` arcs of length `1/(l−1)` and map arc m to `m/l`. The displacement is at
  most `(l−m)/(l(l−1)) ≤ 1/l ≤ 2/l`.
  * Good Haar shifts on every enlarged/shrunk mesh arc imply good digits, so P(bad digits) ≤ P(bad Haar).
  * Mesh `L^{−3}` against `a e^{−c₀σ}≈L^{−.7−o(1)}`, and the perturbation `O(wL^{−10⁹})`, are both negligible.
* **Moment expansion.**
  * *Vanishing.* A row outside the real span of the others gives a vanishing term (translate along a null vector of the
    others; Haar is invariant). Correct.
  * *Independent uniforms.* Rank k gives k independent uniforms, because an integer full-row-rank map `T^J→T^k` is a
    surjective homomorphism and pushes Haar to Haar.
  * *Moment bound.* The bound `≤2^m a^k` follows: expand the centering, then for each subset T of factors use
    `rank(T) ≥ k−(m−|T|)`.
  * *Surviving terms have d≥1.* A full-rank tuple has every row outside the span of the others.
* **Counting.**
  * There are at most `(1+2^m)^m` column spaces (a basis of ≤m binary columns).
  * At most `2^k` binary vectors lie in a k-space (injective coordinate projection).
  * Normalizing gives `exp(O(m²))(2^J a)^{−d}`, as stated.
* **Large d.** For `d≥1000w/σ`: `e^{−.7σd} ≤ e^{−700w}`, with `m²=O(C²w^{.04})=o(w)`.
* **Small d.**
  * *Every basis row appears.* Each basis row has a nonzero coefficient in some dependent row; otherwise it would lie
    outside the span of the others.
  * *Pigeonhole.* Some dependent row has `t ≥ k/d ≥ (2C−1000)/1000 > C/1000` coordinates.
  * *Coefficients are fixed.* The coefficients λ depend only on the column space V, because all columns lie in V. So
    one fixed linear form constrains every column.
  * *Erdős–Littlewood–Offord.* Flip signs; each level set is then an antichain (Sperner). This gives
    `P(form∈{0,1}) ≤ 2·binom(t,⌊t/2⌋)/2^t ≤ 4/√t`.
  * *Constant.* With `t>e^{500}/1000`, `log(4/√t) ≈ −245 < −200`.
  * *Result.* The gain is `e^{−200J}` and `J∼w`.
* **Markov and union.** Using `m c₀σ ≤ 2w+2σ/C ≤ 3w`, the per-arc failure is `≤e^{−197w+o(w)}`. Over `O(L⁶)` arcs this
  is far below `L^{−20}`. The constants close.
* **Transfer to primes.**
  * `(K,P)=1` holds for one tag: an extra q-prime l|P would force `l | 1+64pfs²`, which the 𝓜 omissions exclude.
  * `KP_med=p^{o(1)}`, so Brun–Titchmarsh per class mod `KP_med` gives `O(L^{−20}Q/(φ(K)L))` exceptional q.
  * Since `a<1`, an exceptional q contributes at most `ρ_g(q)PUΛ(PU)`. Relative to `M(PU)` that is `O(L^{−20}/a)`, and
    `1/a ≤ 2^J ≤ L^{.7}`. This is negligible against `e^{−c₀σ}`.
  * On the remaining q, the total orientation count `ρ_g(q)PUΛ(PU)` times a gives exactly the leading term of (2).
* **Other §2 statements.**
  * "U cannot reach (A)" is right, and stated honestly: medium primes are `≥L^{10⁹}=e^{10⁹w} > e^{σ/4}`. So U in (2)
    contains **no** medium prime at all, and (2) gives no information about outgoing profiles on 𝓜.
  * The "easy ranges of (B)" are correct:
    * c-first: `ER≪X` and `O(1)` q per c give `H≪LφK·M ≤ e^{w+.5w^{1.05}}M`.
    * q-first: Brun–Titchmarsh gives `M(1+ERQ/X)`.
    * One tag always falls in the easy range, since `RQ/X≍S=e^{.69w} < e^{.5w^{1.05}}`.
  * "(Q) ⇒ (A),(B)" by summing the `WΛ(W)` classes mod EW is correct. It needs `EW≤Z`, which holds.
* **§1 bookkeeping.** These items check out:
  * deleting `ω(s)>w^.7` costs `≪S log S/2^{w^.7} = o(S/log S)`;
  * K and the moduli stay `≤Z`;
  * `P_a≡P_b mod D` follows;
  * the factors `Λ` and `M` are consistent: `M(PU)=Λ(U)M(P)`.

## 2. Required fixes (in §§0–2 at `040e3d049`)

1. **§0 Result/Label and §1 "The following suffice".** At this commit the sufficiency of (A),(B) is asserted, not
   derived. The only hint is the closing sentence of §1 ("Counting a higher moment, with a penalty…").
   * If §§3–6 (`0943ee971`/`76a629a19`) now supply it, §1 must point to them explicitly.
   * The label must remain contingent on those sections passing their own audits.
   * Points the reduction must address (stress points I identified; I have not checked how the later sections handle
     them):
     * (i) Exact incoming profiles from hit-only q-classes. A naive Bonferroni sum has absolute mass `e^{O(w)}`, which
       swamps both (A)'s relative error `e^{−w^.99}` and the one-sided (B). Positive Chernoff-tilt expansions
       `1_{N=k} ≤ θ^{−k}Σ_{|d|≤k}(θ−1)^{|d|}1_{d|·}` with `θ=t_j>1` look like the intended route, matching the
       `100w`/`100nw` caps.
     * (ii) The c-side good/not-good tail (16) from at most `2w^.99` primes at precision `e^{−w^.99}`, including the
       lower-tail (signed) deviations.
     * (iii) The off-diagonal (19)–(20), the D-bank recovery and the I′ gain, without testing c-primes in (B).
     * (iv) Moments with repeated tags. This is easy: `K^n ≤ (2n)^{n−1}K + 2^n(K)_n` costs only `O(w^.1)` per tag.
2. **§0 and §2, GRH attribution.** With `∑ρ_g(q)/q` kept explicit, (2) and its `O(e^{−c₀σ}M(PU))` error need **only**
   Brun–Titchmarsh. GRH enters only to evaluate the q-sum as (integral)/φ(K), for the relative asymptotic and the lower
   order. Say so; the present wording ("With GRH one has more … (2)") over-conditions a proved statement.
3. **§2 notation.** `c₀=e^{−500}` collides with SMOOTH's absolute `c₀` in (7)/(8). Rename it, or state that they are
   the same constant.
4. **§2 exposition (minor).**
   * State that the exceptional digit set is per fixed U.
   * State that λ is determined by the column space, so one fixed form constrains all J columns.
   * Make the coupling direction explicit: good Haar implies good digits.

## 3. Replay

Scratch directory from `mktemp -d`; `uv`, `ulimit -v 2000000`, `timeout 90`, one process, under 10 s.

* **Two-value Erdős/Littlewood–Offord bound.** Exhaustive over `x∈{0,1}^t` for `t≤12`, 150 random signed rational
  coefficient sets per t, every pair of values `{v,v+1}`. No violation; the bound is attained.
* **Subspace count and survival.** Over 300 random binary matrices (m≤7, J≤9): at most `2^k` binary vectors in the
  column space, and survival implies `k<m`. No violation.
* **Constants.** `log(4/√(e^{500}/1000)) = −245.2 < −200`, and `(2C−1000)/1000 > C/1000`.
* **Toy simulation (not diagnostic).** With J=16 primes near 5000 and `2^J a=256`, the maximum relative deviation over
  2560 arcs was 0.41. This regime is nowhere near the lemma's (`m` requires `C=e^{500}`), and the lemma is purely
  asymptotic. It neither supports nor refutes the lemma; it only shows there is no effective content at small sizes.

## 4. Not checked

* §§3–6 and anything after `040e3d049`, including `0943ee971` and `76a629a19`.
* SMOOTH's own proofs, z131 INTERSECT/SIDESTEP/MESH/MANY, and Hughes internals. These are taken as stated, as inputs.
* The F1–F4 screens: read; they are generic and make no predictions.
* No literature or priority check.

No CLAIMED proof of ES is involved. The scope ("fixed number of debt drops, conditional") is appropriately limited.
