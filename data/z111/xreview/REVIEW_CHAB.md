# z111 cross-model hostile audit: CHAB (transverse Chabauty in weak arithmetic)

Reviewer: RCHAB (Claude; other lab than the author, director Astra). Date: 2026-12-16 UTC.
Reviewed pins on `campaign/z111-chab`, file `notes/z111/CHAB.md` (scoped diff since
`0421c518db074e47580d6bcfcd2d5f2c0c8d274a` = that one file, 103 lines; `git diff --check` clean at both):
* `50522587f610dd5beac4501ca584c3b22010e6e7` — main pin, full audit (§§1–6 below). Verdict ACCEPT.
* `a13ad8822fb5305e77537680db23fb71020cde0b` — **final pin**, scope revision, direct child of the above; diff audited
  in §7. Verdict **ACCEPT**. This is the SHA the final verdict applies to.
Added input, **not re-audited**: `notes/z111/FREY.md` §§1–3 at `b4520216e5f79cd004305206146b650d58518a49`.

## 0. Verdict

**ACCEPT** at the final pin `a13ad8822fb5305e77537680db23fb71020cde0b` (mathematics of §§1–4, label and scope as
written there). Items R2–R5 of §4 are resolved by the final pin; R1, R6 and a residue of R7 stay open and are
non-blocking (§7).
No ES or IE₁ decision is claimed and none follows. Nothing here is a CLAIMED item.

What ACCEPT covers: a line-by-line paper audit of every step of the pin, reproduced independently below, plus a
scope check that each use of FREY and of z83 lies inside what those sources state. What it does not cover: the
correctness of FREY §§1–3 itself (explicit input, under its own reviews, which I did not read), the external classical
theorems, and any numerical instance (the note has none and no script; there was nothing to replay by machine).
Coverage is therefore **independent re-derivation on paper, no computation, single reviewer**.

Label check: "PROVED rel. the ordinary inputs and precise hypotheses" is accurate provided "inputs" is read to
include FREY §§1–3 at the cited pin and the injectivity hypothesis on `L`. It is a conditional criterion with no
instance exhibited (R5).

## 1. What is claimed (restated exactly)

`R` signed ring of a U-model, `K=Frac R`, `A/ℚ` abelian of dimension g, p a standard prime of good reduction.
Hypothesis **(H)**: `L: S=lim_r Sel_{p^r}(A/ℚ) → B=lim_r A(ℚ_p)/p^r` is injective. `Ω` = preimage of `L(S)` in
`A(ℚ_p)`, `W=Lie Ω`.

* (2) For each standard j there is a standard s, depending only on (A,p,j), with: `Q∈A(K)`, `Q_p∈A_s` ⇒ `Q=[p]D`, `D_p∈A_j`.
* Claim §3: `0≠Q∈A(K)`, `Q_p=0` ⇒ `dir(Q)∈ℙ(W)`.
* Test §1/§4: X smooth closed in A; if `T_aX∩W=0` at a point `a∈X(ℚ_p)∩Ω` then at most one point of `X(K)` specializes to a;
  if this holds at all such a, `X(K)→X(ℚ_p)∩Ω` is injective into a finite set.

## 2. Step-by-step audit

**2.1 Selmer localization at p and the sufficient condition (§1). Correct.**
With `Sha[p^∞]` finite, `0→A(ℚ)/p^r→Sel_{p^r}→Sha[p^r]→0` with transition "multiplication by p" on the right gives
`lim Sha[p^r]=T_p Sha=0`, so `S=A(ℚ)⊗ℤ_p` (limits of finite groups, left exactness suffices). `B` is the pro-p
completion `ℤ_p^g × A(ℚ_p)[p^∞]`. `ker L` is a `ℤ_p`-submodule that dies after `⊗ℚ_p` by independence of the logarithms,
hence is torsion, hence inside `A(ℚ)[p^∞]`, which injects into `A(ℚ_p)[p^∞]⊂B`. So `ker L=0`. The transition maps
are the right ones (they match the natural projections `A/p^{r+1}→A/p^r` under Kummer). `ker(A(ℚ_p)→B)=⋂p^rA(ℚ_p)` is
the finite prime-to-p torsion; `L(S)` is compact, so Ω is a closed subgroup, hence p-adic analytic; W is the span of
the logarithms in the finite-Sha case. Finiteness of `X(ℚ_p)∩Ω` under (1): `(x,ω)↦x−ω` on `X(ℚ_p)×Ω` has injective
differential at `(a,a)`, so `(a,a)` is isolated in the fibre over 0; compactness finishes. Correct.

**2.2 `V`, `I`, specialization, `Q_p∈Ω` (§2). Correct.**
`R/pR=ℤ/p` by standard division, so `pR` is prime and `V=R_(p)` is a valuation ring (Bézout). `V→ℤ_p` is a ring map
with kernel `I=⋂p^jV`, prime since `V/I↪ℤ_p`. `A(K)=A(V)` by the valuative criterion; `A(V)→A(ℤ_p)` is a
homomorphism. FREY §2 states the injection `A(K)/m↪Sel_m`, compatibility in m, and that the class at *every* standard
place is the Kummer class of the specialized point; this includes `v=p|m` via FREY §1's second detail
(`R_(v)[1/v]→ℚ_v`). The two definitions of the specialized point agree on generic fibres because `R[1/h]→ℚ_p`
factors through `V[1/p]`. Hence `κ(Q)=(κ_r(Q))_r∈S` and `L(κ(Q))` is the image of `Q_p`, i.e. `Q_p∈Ω`. Note that
`A(K)→S` need not be injective (only standard r occur); the note never uses that.

**2.3 Small point has a small p-th root, p-torsion (§2 (2)). Correct, and the `r>1` device is needed.**
Images of `A_s` in B are compact, decreasing, with intersection 0, and `ker(S→Sel_{p^r})` is open; since L is injective
and S compact, some `L^{-1}(im A_s)` lies in that kernel. So `Q_p∈A_s ⇒ κ_r(Q)=0 ⇒ Q∈p^rA(K)` by the finite-level
injection (no finite-level injectivity of L is used, only that `κ(Q)` is one element of S). With `Q=[p^r]E`,
`D=[p^{r−1}]E`: the class of `D_p` in the finite group `A(ℚ_p)/A_j` lies in the prime-to-p part (as `p^{r−1}` kills the
p-part) and is killed by p (as `pD_p=Q_p∈A_s⊂A_j`), so it is 0. This correctly sidesteps the ambiguity of D modulo
`A(K)[p]=A(ℚ)[p]`: with `r=1` a root D could differ from a small one by a p-torsion point and the argument would fail.
s depends only on (A,p,j), uniformly in the model. Works for p=2 as well.

**2.4 Direction, (3) (§3). Correct.**
The first g affine coordinates can be made a basis of the conormal module of the zero section over `ℤ_(p)` by a
`GL(ℤ_(p))` change; then they generate the ideal J of the zero section in the local ring at the special-fibre origin
(Nakayama), so a nonzero V-point reducing to the origin has `t≠0`. Normalizing by a V-minimal component is
well-defined up to `V^×`, which maps to `ℤ_p^×`; `dir(Q)` is well-defined and equals `[t(Q_p)]` when `Q_p≠0`.
`[p]^*t_i−pt_i∈J²` because `[p]` preserves the zero section and acts by p on its conormal module; evaluating
`J²=∑t_at_b𝒪` at D gives `b²V`. With `b∈p^jV`, `j≥k+1`: `t(Q)/(pb)=t(D)/b+(b/p)z≡t(D)/b mod p^k`, primitive. Correct.
For standard nonzero `a∈Ω∩A_j`, j large: `log a∈W∖0` and `log(t)=t+O(2)` with the usual denominator control, so
`dir(a) mod p^k` is the reduction of a point of `ℙ(W)`. Correct (also for W=0, where `Ω∩A_j=0` for large j).

**2.5 Definability, LE₁ leastness, transfer (§3). Correct.**
The predicate "some primitive point of height H is nonzero, lies in `A_j`, and has reduced direction δ mod `p^k`" is
bounded existential in H: coordinates `≤H`; Bézout row polynomially bounded (FREY §3); `A_j` = `x_i=p^jy_i (i≥1)`, `x_0`
in a nonzero residue class mod p; direction via `e=gcd(x_1..x_g)>0`, quotients `q_i`, a Bézout row for q, and
`q≡ρ mod p^k` for ρ in the finite set of unit multiples of δ. R-primitive q is V-primitive, so this is exactly the
§3 normalization. No reference to I, Ω or "for all j" enters. I checked the three things the descent needs:
(i) every counterexample has `Q_p=0` exactly (else `Q_p` is a standard nonzero point of `Ω∩A_j` with allowed direction),
hence is not in `A(ℚ)` and has nonstandard height; (ii) D from (2) is again a counterexample for the *same* (j,k,δ)
by (3), and again has `D_p=0`, so nonstandard height; (iii) `H(D)^{p²}≤C·H(Q)` then gives `H(D)<H(Q)`. A least H
exists in IE₁ by LE₁ (IE₁ with parameters ⊢ IU₁ by interval reversal ⊢ LE₁; z83 §4 quotes Wilmers for this). Every
IE₁ ring is a U-model (`U⊆IE₁⁻⊆IE₁`, z83 §10), so (2), (3) and FREY §§2–3 hold in it. The excluded statement, with
all witnesses universally quantified, is ∀₁ ⊂ ∀E₁, true in all IE₁ models, hence IE₁-provable, hence U-provable by
the z83 §10 conservation (which is stated for full parameterized IE₁). The final compactness step (a point outside the
closed set `ℙ(W)` is excluded at some finite precision k; `Q_p=0∈A_j` for every j) is correct. The note is right that
(2) itself is never transferred as a scheme: only the family of ∀₁ sentences indexed by (k,δ) is.

**2.6 `V` versus `V_I` versus `ℚ_p`, secant differential (§4). Correct.**
`I∩ℤ=0`, so `ℚ⊂V_I`; residue field `κ=Frac(V/I)⊂ℚ_p`. `A(V/I)→A(ℤ_p)` is injective (separatedness plus injectivity of
`V/I→ℤ_p`), so equal p-adic specializations give equal κ-points; a is in fact κ-rational, and its image in `X_ℚ` may be
a non-closed scheme point, which the argument handles (affine chart about that scheme point, no rationality used).
First-order Taylor expansion of the defining polynomials and of a rational-function representative of `t∘(P₁−P₂)`
(denominators units at `(a,a)`) at `(Q₂,Q₂)`, divided by the `V_I`-minimal difference c, gives `v̄∈T_aX(κ)∖0` and
`t(Q)/c ≡ dτ_{−a}(v̄)`, nonzero because `X→A` is a closed immersion. Then `b/c∈V_I^×`, and the V-normalized row
(which has an entry 1) reduces mod I to a unit multiple of that vector; `dir(Q)` was defined through `V→V/I↪ℤ_p`,
so `dir(Q)=[dτ_{−a}v̄]∈ℙ(T_aX)∩ℙ(W)`, contradicting (1). Working over `V_I` correctly avoids any smoothness
assumption on the integral closure of X.

**2.7 Application to Chabauty (§1). Correct as a criterion.**
For a curve in its Jacobian, (1) at a ⇔ some differential annihilating W does not vanish at a (simple zero of the
integral). Rank one with finite `Sha[p^∞]`: (H) holds automatically. Rational points specialize to themselves and
`K∩ℚ̄=ℚ`, so if the test set is `X(ℚ)` and (1) holds there, `X(K)=X(ℚ)`.

## 3. Scope of the FREY and z83 inputs (verified complete)

Used from FREY at `b4520216…`: §1 (regularity of K over ℚ; the map `R_(v)[1/v]→ℚ_v`), §2 (injection into `Sel_m`,
compatibility in m, local class = class of the specialized point at each standard place), §3 (primitive coordinates,
height well-defined, polynomially bounded Bézout rows, estimate (2) with `T=0`, `q=p`). Not used: FREY (1), the
rank-zero theorem, the UNITS §5 theorem rule, §§4 ff. (modularity). One point needs saying because FREY §3 sits
under the hypothesis "`D(ℚ)` finite": estimate (2) with `T=0` uses only a symmetric normally generated very ample
bundle and the Nullstellensatz, neither finiteness nor translation invariance, so its use for positive rank is
legitimate. CHAB's extra normalization of coordinates over `ℤ_(p)` is harmless for (2). Used from z83: §10
(`U⊆IE₁⁻⊆IE₁`, same ∀E₁ consequences) and §4 (Wilmers, quoted there as literature, `data/z66/ie1/lit_ie1.md` §1).
I found no undeclared input.

## 4. Items raised on the main pin `50522587…` (none blocking; status at the final pin in §7)

* **R1 (dependency).** `b4520216…` is not an ancestor of the pin and `notes/z111/FREY.md` is absent from its tree.
  Integrate after FREY; CHAB's label is inherited from the review status of FREY §§1–3.
* **R2 (hypothesis strength, say it in Scope).** For rank ≥2, ℚ_p-independence of the logarithms is a
  Leopoldt-type hypothesis not known in general, and it forces `rank ≤ g`; (1) further forces `rank+dim X ≤ g`.
  Classical Chabauty needs only `rank<g`. Here injectivity is essential to (2), so the U-version is genuinely
  narrower than the classical method at rank ≥2.
* **R3 (Ω is larger than the p-adic closure of `A(ℚ)`).** Ω contains *all* prime-to-p torsion of `A(ℚ_p)`, global or not. So
  the test set can contain ℚ_p-rational torsion points of X (e.g. Weierstrass points for a Weierstrass base point),
  which the criterion cannot remove. The note's "Limit" paragraph concedes spurious candidates; name this source.
* **R4 (wording).** "ordinary prime", "ordinary abelian variety" mean *standard* here; in a Chabauty note this
  collides with ordinary reduction, which is not used. "without a generic base point" should read "with no common
  zero on `A_ℚ`", which is what FREY §3 needs and what symmetry plus normal generation give.
* **R5 (no instance).** No curve is exhibited for which (H), (1) and "test set = `X(ℚ)`" are verified. Any master
  line must say "criterion, no instance exhibited".
* **R6 (minor).** "Use a bound from an initial example" is unnecessary: LE₁ applies to the predicate in H directly.
  The LE₁ pointer to z83 §4 is to a literature quotation labelled Assessment, not to a proof; the needed direction
  (IE₁ ⊢ LE₁ with parameters) is elementary and could be said in one line.
* **R7 (triage).** This is a positive conditional transfer theorem, not a no-go, so "METHOD-CX / BARRIER-SCOPED" is
  a poor fit; "STATUS delta: none; merge with constant abelian descent" is appropriate. For g=1 it adds nothing
  beyond FREY §3 (X=A forces W=0), as the note's "says nothing when W is the whole tangent space" implies.

**Reviewer-originated, unreviewed (keep separate, director to route if wanted).** Ω could be shrunk at no cost by
also using FREY §2 for `m=ℓ^r`, `ℓ≠p`: the image of `Q_p` in `A(ℚ_p)/ℓ^r` must lie in the localization of
`Sel_{ℓ^r}`, which constrains the prime-to-p torsion component in R3. Not checked in detail.

## 5. Why not ES; what remains

p is a fixed standard prime of a fixed variety, not an ES input; no divisor supply, no numerator law (F1–F4 table in
the note is accurate). The result adds finitely-many-point rigidity for fixed curves in U under (H) and (1). It does
not give Faltings in U, nor anything at rank ≥ g, nor at nontransverse or spurious candidates.

## 6. Limitations of this audit

Paper audit by one reviewer in about 20 minutes; no machine replay (none applicable); FREY and classical inputs
taken as given; no other review read; no literature or priority check (no network).

## 7. Addendum: final pin `a13ad8822fb5305e77537680db23fb71020cde0b` (03:27–03:28 UTC)

Diff against `50522587…`: one commit, `notes/z111/CHAB.md` only, 6 lines changed, `git diff --check` clean. I read
the full word-diff. §2 (root lifting), §3 (direction, leastness, transfer) and the §4 secant proof are byte-identical
apart from one added sentence in the closing "Limit" paragraph. No statement, hypothesis or proof step changed, so
the audit of §§2–3 above carries over unchanged. The six edits:

| edit | check |
|---|---|
| Scope: log independence at higher rank is Leopoldt-type, not implied by the Chabauty rank inequality; no positive-rank example with all candidates rational is asserted | accurate; resolves R2 and R5 |
| Triage: now `BARRIER-SCOPED (logic: excludes extra points in transverse fibres)` | see R7 below |
| Inputs: "ordinary" means standard, not ordinary reduction | resolves R4 |
| §1: forms "with no common zero on `A_ℚ`" | matches what FREY §3 needs; resolves R4 |
| §1: under finite `Sha[p^∞]` and injectivity, (1) at a forces `rank A(ℚ)+dim_a X ≤ g` | correct: `L(S)≅A(ℚ)⊗ℤ_p` has `ℤ_p`-rank = rank, so `dim W` = rank, and `T_aX∩W=0` inside a g-dimensional space gives the inequality. It is a necessary condition narrowing the scope, not a new result |
| Limit: Ω contains all local prime-to-p torsion, so the Ω-test alone cannot discard such nonrational candidates | accurate (`ker(A(ℚ_p)→B)` is that torsion); resolves R3 |

Status of the §4 items at the final pin:

* **R2, R3, R4, R5: resolved.**
* **R1: open, for the director.** `b4520216…` is still not an ancestor and `FREY.md` is still absent from the tree.
* **R6: open, cosmetic.** The "initial example" phrase and the z83 §4 pointer are unchanged.
* **R7: partly addressed.** `METHOD-CX` was dropped. `BARRIER-SCOPED` remains; by AGENTS §3 that class routes to a
  FRONTIER §6 dead-end line, while this is a positive conditional transfer result. `STATUS delta: none` is right
  either way. Routing is the director's call at export.

Provenance of the edits: the rank inequality and the two scope sentences restate feedback R2, R3 and R5 of this
report. They are scope restrictions and one line of linear algebra, checked above; they add no theorem. The
reviewer-originated idea at the end of §4 (shrinking Ω with ℓ-power Selmer conditions) was **not** incorporated and
remains unreviewed and outside the note.

Coverage of this addendum: diff read in full and each new sentence checked on paper; no computation; same single
reviewer as §§1–6, so the R2/R3/R5 sentences have no reviewer independent of their source.
