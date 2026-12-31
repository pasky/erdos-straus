# REVIEW_SHELTER_OPUSJ — hostile Opus review of SHELTER §8 (z136) at `24108dc03`

Reviewer: Opus (Claude), author: Astra. Scope: **§8 only**. I checked quantifiers, the degree lists, uniformity of the
cubic, supported and square-split counts, the proposed STATUS §1B addition and a strengthening the parent proposed after
the main review. Earlier sections are assumed checked, as instructed. Read via `git show 24108dc03:notes/z136/SHELTER.md`.

**Verdict: ACCEPT-WITH-FIXES.** No major flaw and no CLAIMED ES proof. Triage: the supported and (S) extension is a
RECORD candidate as an extension of the existing conditional §1B row (no new row). The uniform cubic count is
BARRIER-SCOPED. Label: CONDITIONAL on BP Thm 1.3 under (V). The rigidity lemma is PROVED (elementary).

## 1. BP input (checked against the paper)
I fetched `hexagonmath.org/pdf/2612.02325v1` into a mktemp dir and read it with pdftotext.
* **Thm 1.3** gives `C=C(s,D,ε)` with `m≤C`, `deg Yᵢ≤C`, `deg(Yᵢ∖Uᵢ)≤C` and `V(ℚ)=∪Uᵢ(ℚ)`. BP state: *"The covering
  does not depend on P, and the bounds do not involve the heights of the equations of V."* So "uniform by that
  theorem" for the dilates by `n⁷` (or the common denominators) is correct. Dilation is linear and preserves the degree
  `D=deg V_d=2d` (d≥2) and the threshold.
* **Lemma 2.3**: a positive-threshold affine curve is a polynomial curve over K, with `f∈K[t]` birational onto Y and
  `max deg fᵢ = deg Y`. So the step "parametrization of degree ≤ the BP degree bound" is exactly BP's statement. The
  normalization `A¹→Y` is an isomorphism over `Y_sm`, so the points of `Uᵢ(ℚ)` lift to ℚ-parameters.
* Fix F1 (form): in §8, quote the BP uniformity sentence and the `max deg fᵢ=deg Y` clause explicitly. Right now the
  text says only "uniform by that theorem" and "by Lemma 2.3".

## 2. Rigidity lemma: line-by-line, sound
* The parameter variety of tuples `(x,G,L)` of degree ≤D is of finite type. Fine.
* "Otherwise the image closure is a finite union of points and curves" requires `V_d` to be **irreducible**. This is
  true: F is linear in L with coefficients `(x−1)G−1` and `x^{2d}`, which are coprime because `(x−1)G−1 ≡ −G−1` mod x.
  I replayed it with sympy `factor_list` at d=2,3,4: irreducible, total degree 2d. Fix F2: state it.
* ω pulls back to a nonzero form because the map is dominant in characteristic 0 and x,J are independent. The form
  `ι_{∂t}ω = ∂ₜlog(x−1)·dlog J − ∂ₜlog J·dlog(x−1)` is nonzero because the generic x is nonconstant in t. (Constant x
  forces constant J via `JL=x^{2d}`. This is worth one clause.) Its dt-part cancels, so some δ∈Der_ℂ(K) has
  `ω(δ,∂ₜ)≠0`. Correct.
* Poles:
  * Where J is a unit, `dx∧dG/J` is regular; this follows from `dJ=G dx+(x−1)dG`. I checked it.
  * At `π|J`, π also divides x by `JL=x^{2d}`. Writing `x=π^a u` and `J=π^b v` gives at most `dπ/π`, which the factor
    `x/(x−1)` cancels.
  * At ∞ (`s=1/t`, `δs=0`) there is at most a simple pole.
  * δ and ∂ₜ preserve `K[t]_(π)` and `K[s]_(s)`, so contraction keeps these bounds.
  * A nonzero differential on `ℙ¹_K` has degree −2, which gives the contradiction. **Correct.**

## 3. Uniform cubic count: sound
* The curve list is fixed: it depends on d=3 and on the slack.
* The rational root theorem on `n·c₀x(t)−c₀mX∈ℤ[t]` gives `B | n·lc(c₀x)`, hence τ(cn)=H^{o(1)} choices of B.
* The bounded gcd of `P̃(A,B)` and `Q̃(A,B)` follows from the homogeneous resultant, since there is no common
  projective root (both leading coefficients are nonzero). `gcd(P̃(A,B),B^{U−V})` is bounded via `lc(P̃)`: I checked
  both cases, `v_l(B)≶v_l(lc)`.
* `|P̃||Q̃|≫max(|A|,B)^{U+V}` holds because there are no real projective zeros.
* The degree lemma uses n only through "n odd" (the 2-adic exclusions), so `U+V≥12` (resp. ≥10 without `4|m`) holds
  uniformly.
* Fix F3: §0 says "The cubic upper exponent … is uniform", while the body says "both upper exponents". Make §0 say both
  (1/12 with `4|m`, 1/10 without), for odd `n≤H`. Optionally note that together with §6's uniform lower constant the
  exponent is 1/12 uniformly for `3|n≤H^{1/3}`.

## 4. Supported words and (S) at large primes: sound, quantifiers right
* The good-prime pole argument is correct: x has even degree K≥2 by real positivity, and at a good q, `v_q(x(t))∈{≥0}∪−Kℕ`.
  So exponent one is impossible.
* The quantifier order is correct and the note flags it: d>3/ε, so the list and the threshold `C(ε)` depend on ε, and
  the constant is uniform in p>C(ε). The A-dependence in `C(ε,A)` is superfluous but harmless.
* Falsifier consistency (my check): §6 at n=3 is a genuine counterexample to the §3 count for ε<1/12, since
  `B(w)|Z³` implies `rad B(w)|Z`. So some threshold above 3 is necessary. On that curve 3 is a bad prime: the
  coefficients of `x=ah/192` are `[85683/64, 6591/16, 3211/32, 169/16, 325/192]` (sympy replay; I also confirmed
  `JL=x⁶` and `x−1 | J+1`). So the argument correctly does not apply there. Fix F4: cite §6 as showing that the
  threshold is nontrivial.
* (S) via height H⁴ with `C(ε/4)` is correct, as stated.

## 5. Parent's strengthening (all primes 3 mod 4 of b large, arbitrary powers): **valid**, recommend adopting
* §2's Jacobi step uses only `b₀≡1 (4)` for the **curve's own** v, where `u/v=deg J/K` in lowest terms; `b≡1` follows
  from `b=b₀^v`.
* On a polynomial curve, x>1 and J>0 on ℝ, so `K` and `deg J` are both even. Then `v=K/gcd(K,deg J)`, so `K/v=gcd` is
  even.
* At a good prime `q|b`, `v_q(b)=Kk`, so `v_q(b₀)=(K/v)k` is even. b is odd (it is coprime to `4|a`).
* Hence if every prime ≡3 (4) of b exceeds C(ε), `b₀≡1 (4)`. The primes ≡1 (4) may be small, bad and of any power.
* So the bound (2) and (S) hold for odd n whose prime factors ≡3 (4) all exceed `C(ε)`, with arbitrary exponents and
  arbitrary primes 1 mod 4.
* This is **not** a superset of §8's exponent-one clause: `b=3q` is covered only by §8, and `b=q²` only by the
  strengthening. State the union. The ineffectiveness and the order of quantifiers are as in §8.
* Consequence: §3's sentence "for b=q² the reciprocity sign at b₀=q would actually reverse" is true only as a statement
  about the root hypothesis. For large q, no curve has v=2 there: `v_q(b)=2=Kk` forces K=2 and v=1. Reword it.
* "n=q², q prime 3 mod 4" is then covered ineffectively for q>C(ε). Also adjust "This does not cover … general prime
  powers" in §8.

## 6. Proposed STATUS §1B addition
The text is acceptable in substance. Fix F5 (wording):
* "both bounds also hold at all sufficiently large primes p≡3 (4) depending on ε" lets "depending on ε" attach to the
  bounds. Prefer: "for each ε>0 both bounds also hold, with constants uniform in p, at all primes p≡3 (4) above an
  ineffective threshold p₀(ε) (CONDITIONAL on BP Thm 1.3 under the same (V); SHELTER §8)".
* If the §5 strengthening is adopted, it can say "at odd n whose prime factors ≡3 (4) all exceed p₀(ε)".
* Note that "Thm 1.3 under the same Vojta input" is right: BP Thm 1.3 assumes (V) over ℚ, and Cor 1.4 is derived from
  it.
* Fix F6: SHELTER §0's STATUS delta does not mention §8 or this addition. Add it there.
* Also add a forward pointer from §3's "For general odd n we say nothing…" to §8.

## Required fixes
F1 BP quotes (§8); F2 irreducibility of V_d and the clause on nonconstant x (§8 rigidity); F3 "both exponents" (§0);
F4 §6 as the threshold falsifier (§8); F5 STATUS wording; F6 §0 STATUS delta and §3 forward pointer, plus the q²
rewording if §5 here is adopted. None of these changes a claimed result.

## Coverage
* Checked by hand: §8 in full, BP Thm 1.3 and Lemma 2.3 statements (not their proofs), §2's use of `b₀≡1 (4)` (for
  the strengthening), and §6's curve as a falsifier.
* Replayed (sympy, one process, ulimit 2 GB, under 45 s): irreducibility of V_d at d=2,3,4, the coefficients of the §6
  curve, `JL=x⁶` and `x−1|J+1`.
* Not checked: BP's proofs and (V), THROAT's surface threshold, §§1–7 beyond the points cited, and any scripts or data.
