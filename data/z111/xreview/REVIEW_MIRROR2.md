# REVIEW_MIRROR2 — independent focused second audit of MIRROR Theorem F (z111)

Reviewer: MIRROR2 (Claude), cross-lab to author z111-mirror (Astra). Independent: did not read REVIEW_MIRROR.md or other reviews.
Scope requested: MIRROR §19 Theorem F, including the §11 small-quotient lemma and Laurent consequence, the
moving-coefficient torus gcd argument of §19.2, the precise application to z110 CONTACT, and the §0 wording of F.
**Not reviewed:** Results A–E, §§1–9, §§12–18 (except the single §18 sentence citing §19), the §6 script.

Author pins covered: `3aac1f276099faad44d965419d4145e8487a92cd` (stable pin 7) and `17d090cbc5a937eafaf7ffedbe016fe9939ed092`
(final pin 8, full diff vs pin 7 read). Final coverage: see §5.

## 1. Verdict (at 3aac1f27)

**ACCEPT (Theorem F mathematics), with REVISE-level scope/precision edits R2-a…R2-d (non-blocking).**
No mathematical error found. Label "PROVED rel. number-field Subspace Theorem" is appropriate once the classical
real-quadratic unit theorem and the exact CONTACT hypotheses are named (R2-a). Triage BARRIER-SCOPED is correct: F
restricts one kind of source on one branch; it supplies nothing and says nothing about ordinary ES.

**Update at pin 8 `17d090cb…`: ACCEPT.** R2-a…R2-d all addressed: §0 F now lists `μ=p, L→∞`, equal ratios, `k/l→1`,
both (18), `hAB∤1+pk`, "divisor of `ABkl`", and the classical quadratic unit theorem; §19 states unbounded-index `Φ_m(p^a)`
is not covered in general; the replaced coordinate in (14) has nonzero Q-coefficient; Review line cites this report.
New sentence "sparse exceptions such as powers of two for m still work" checked: `Φ_{2^s}(p^a)=p^{a2^{s−1}}+1` is a
two-term sum, so a bounded product of such is of form (13). New §18 "Unpromoted lead for §19" (sparse multiple
`p^{am}−1` for `m/φ(m)` bounded) is correctly labelled as a lead with no claim; it is **not** covered by F or this
review. No theorem change; `git diff --check 0421c518..17d090cb` clean.

## 2. What was checked (independent re-derivation, not deference)

**§11 Lemma (almost-unit Subspace induction).** With vector `(x₁,…,x_{r−1})` and forms `X₁,…,X_{r−1},−ΣX_i` (values
`x₁,…,x_r`), any `r−1` of the forms are independent. Product over S of all `|x_j|_v` is `exp(o(Z))` (product formula
plus almost-unit hypothesis). Outside S, `Σ_{v∉S} log max_j|x_j|_v ≤ Σ_j e_S(x_j)=o(Z)`, so the omitted maxima over S
give `exp(h−o(Z))`; and `Σ_{v∉S} log‖x‖_v ≥ −e_S(x₁)`, so the sup norms over S give `h+o(Z)`. The normalized product is
`exp(−r h+o(Z)) ≤ H^{−(r−1)−1/2}` since `h≫Z`. Induction step: a minimal vanishing subsum of the fixed relation has
`2…r−1` terms; merging two terms with small ratio gives an almost unit `x_i(1+x_j/x_i)`, nonzero since `r>2`
nondegenerate; vanishing proper subsums of the merged sum pull back to vanishing proper subsums of the original. Base
`r=2` trivial. Correct (Evertse-type; no novelty claimed, rightly).

**§11 Laurent consequence.** Limits of `ht/Z` on a diagonal subsequence; small exponents form a saturated subgroup Σ;
complement C free; `x_k = (small)·g^{n_k}`. Every nonzero exponent in C has positive (finite, as heights are `O(Z)`)
limit, so it stays non-small on every further subsequence — which is what the minimal-zero-subsum contradiction needs.
Coefficients collected by exponent remain small. Correct.

**§19.1.** `p²ρ` is an algebraic integer (root of `Y²−CY+p⁴`), so `p²(B−ρA)∈O_J` with fixed norm `p²T`; finitely many
ideals, hence `γ ε^n` with fixed γ and norm-one ε (square the fundamental unit if needed), conjugate `z^{−1}`.
`ABkl = AB(A+B)²/(FG)` is a fixed Laurent polynomial in z; `Q` nonconstant. Minimal subfamily plus `−D` is
nondegenerate (both kinds of vanishing subsum checked: one containing `−D` contradicts minimality; one not containing it
can be removed, contradicting minimality, the whole family summing to `D≠0`). Terms of height `≫X` are excluded at
scale `Z` = their max height, where `D` (height `O(X)`, as `kl≤K AB/p² ` with K bounded) is small hence an almost
unit. Adjoining z: `ht(g^α z^j) ≥ ½ ht(z^{2j}) ≍ |j|X` by Galois invariance (g rational), so no new small monomial.
`P` may be a monomial; the argument below still works (and then directly `log D=o(X)`). Correct.

**§19.2 (14).** At a fixed finite v∈S: coordinates = distinct powers of z, one replaced at v by Q. Product over S of
forms is `|Q(z)|_v` (z a unit), heights `O(X)`, so `|Q(z)|_v ≤ e^{−cX}` infinitely often would give a fixed linear
relation among distinct powers of `ε^n`, impossible (dominant term). Hence `v_ℓ(ABkl)=o(X)` for fixed ℓ, and (14).
Minor: the replaced coordinate must carry a nonzero Q-coefficient (R2-c).

**§19.2 moving-coefficient gcd.** I re-derived:
* uncovered monomials `O(N^{d−2})` (LM(P) in g-variables, LM(Q)=z^{deg Q}, disjoint supports; graded order keeps all
  multiples in degree ≤ N);
* coefficient algebra a domain after countable selection (J and coefficient monomials countable);
  `d_j` polynomial, so j with `d_{j+1}≤(1+N^{−2})d_j` exists;
* formal independence of the R coordinates: triangular by leading monomial, injective multiplication by `LC(P)`
  (domain) or fixed `LC(Q)∈J*`;
* no fixed J-relation infinitely often: reduces to a Laurent relation in w with small coefficients in `Λ_{j+1}`,
  formal by the Laurent consequence, then zero in the domain by selection;
* outside S each coordinate is `D·(almost unit)` (or `D·(integer)·(almost unit)` for Q-multiples), so
  `Σ_{v∈S}log‖V‖_v ≥ ht[V]+δX−o(X)`;
* pivots: echelon form w.r.t. the decreasing order of ambient entries at each v gives R independent forms bounded by
  pivot entries; nonpivots `≤ m_N(d_{j+1}−d_j)+O(N^{d−2})d_j = O(R/N²)` with constant depending only on d and the fixed
  leading monomials; each costs `O(NX)+o_j(X)`; total `O(RX/N)+o(X)`;
* normalized product `≤ exp(−R ht[V] − RδX + O(RX/N) + o(X))`; with N large in δ and `ht[V]=O_{N,j}(X)` this beats
  `H^{−R−ε}`; distinctness of points follows from "no fixed relation infinitely often". Correct.

**CONTACT application.** For `μ=p,ν=1,σ=−1` the congruences of CONTACT §11.1 are exactly MIRROR (1); MIRROR's
`H=KT` is 4× CONTACT (19) H. (18) ⇒ `H=o(L)` ⇒ (20) eventually; §11.1 gives `k=l`. CONTACT §12 freezing
`(hvjR−p)S=pR+j` ⇒ `j(hvR−1)≤2p` ⇒ `j,v,R` bounded ⇒ H bounded (re-derived). Order argument (MIRROR §10): bounded
labels with `L→∞` force `p^M≡1 mod hAB`, hence `hAB|1+pk`; so on non-paying pairs `X→∞`. Admissibility of CONTACT
pairs (`h|K`, primitivity, p-units, integral F,G) follows from the marks as in MIRROR §7. Correct.

## 3. Requested edits (scope/precision; none blocks the math)

* **R2-a** §0 F label: add the classical quadratic unit theorem (used in §19.1, as in D's label) and spell out the branch
  hypotheses: `μ=p`, `L→∞`, equal ratios, `k/l→1`, both (18), restricted to pairs with `hAB∤1+pk`.
* **R2-b** §19: state explicitly that `Φ_m(p^a)` with m **unbounded** — the natural cyclotomic divisors of `p^M±1` — are
  not covered (unbounded number of terms); only bounded m (bounded degree) at arbitrary powers `p^a`. Likewise a
  `gcd(ABkl, p^m±1)` is not itself of form (13).
* **R2-c** §19.2 (14): replace a coordinate on which Q has nonzero coefficient.
* **R2-d** §0 Review line: cite this report alongside REVIEW_MIRROR.md.

## 4. Replay / independent evidence

`D/RMIRROR2-scratch/orbit.py` (`ulimit -v 600000; timeout 120 uv run --offline --no-project python -B orbit.py`):
bounded-H orbit `p=17,h=4,K=2360,F=G=1` from MIRROR §13's seed via the automorph of `289A²−1782AB+289B²=1`;
asserts admissibility at each step; the {2,…,13}-part of `ABk²` falls from 0.77X to 0.09X over six steps, as (14)
predicts. EVIDENCE only (illustrates (14); F itself is a theorem, not testable numerically). Independent engine; no
author script used.

## 5. Coverage log

* 03:16 UTC first feedback in `D/MIRROR2.review` on pin 7 `3aac1f27…`.
* 03:18 UTC report `3f4df255…` (pin 7: ACCEPT math, R2-a…d requested).
* 03:28 UTC pin 8 `17d090cb…` covered (diff vs pin 7): R2-a…d resolved, ACCEPT.
