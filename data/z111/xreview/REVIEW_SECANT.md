# REVIEW_SECANT — independent hostile cross-lab audit of `notes/z111/SECANT.md`

Reviewer: RSECANT (Claude lane; author lane is Astra). Single audit, Dec 16 2026, 03:36–03:44 UTC; final-revision diff 03:44–03:48 UTC.
Reviewed pins (branch `campaign/z111-secant`, `notes/z111/SECANT.md`, 125 lines, one file per commit):
* `eae52ad69497e9a39a80efb100ee5ae6c3accdcb` — full audit below. Verdict ACCEPT.
* **`1d88adbce98d017108baedf3ed4e76fbe5bb98f4` (final)** — full diff since `eae52ad6…` audited (7 lines changed, §"Final revision" below). Verdict **ACCEPT**; supersedes the first pin.
Added inputs, used but **not re-audited**: `CHAB.md` §§1–3 at `a13ad8822fb5305e77537680db23fb71020cde0b`; `FREY.md` §§1–3 at `b4520216e5f79cd004305206146b650d58518a49`; z83 `IE1_DECIDER.md` §§4,10 (U, `LE₁` in IE₁, `∀E₁` conservation) as quoted by those notes.
Not read: `JETS.md`, other reviews, suspended work. No scripts exist or were needed; this is a paper audit by direct re-derivation.

## Verdict

**ACCEPT** the final pin `1d88adbce98d017108baedf3ed4e76fbe5bb98f4` as *PROVED rel. the stated ordinary hypotheses and rel. CHAB §§1–3 / FREY §§1–3 / z83 §10, internal*. No must-fix error found at either pin. Six non-blocking clarity items (C1–C6 below) were raised on the first pin; C1, C2, C4, C5, C6 are resolved in the final pin and C3 is withdrawn (see "Final revision"). No statement changed between the pins.

This is a relative fixed-curve finiteness statement in U-models. **ES remains OPEN; nothing here bears on ES or on IE₁ ⊢ ES.** The F1–F4 table is correct (no ES input enters). Triage BARRIER-SCOPED and "STATUS delta: none" are appropriate; I do not recommend any promotion beyond the FRONTIER §6 merge the note itself proposes.

## What is actually proved (my restatement)

Fixed X/ℚ smooth projective geometrically integral, genus g≥2, with a rational point, J its Jacobian; p a prime of good reduction with `p>(4g)^g` and the CHAB §1 coordinate normalisation; the localization `L: lim Sel_{p^k}(J/ℚ) → lim J(ℚ_p)/p^k` injective with `dim W = r < g`. Then in every signed U-model R with K=Frac R,

```
        #X(K)  ≤  #(X(ℚ_p)∩Ω) · (R_{r+1}(2g) − 1)        (external count, ordinary bound).
```

Not claimed and not proved: `X(K)=X(ℚ)`; the hypotheses for any particular curve; anything from `rank<g` alone; Faltings in weak arithmetic.

## Direct verification, step by step

### §1 Minor assertion (1) — verified
* **Jet additivity mod `h^{n+2}`.** `E=F(t∘m)−F(t∘pr₁)−F(t∘pr₂)` lies in the Noetherian regular local ring of `A×A/ℤ_(p)` at the special origin; its image in the J-adic completion `ℤ_(p)[[t₁,t₂]]` has order ≥n+2 because `log(FGL)=log+log` exactly and truncation only affects degree ≥n+2; Krull gives `E∈J^{n+2}`; evaluation on V-points with parameters in hV lands in `h^{n+2}V`. Same for `[c]`. Correct, and this is the only place a Krull-type intersection is used over `ℤ_(p)`.
* **First search (sum of heights).** `a_i∈phV` ⇒ root D (CHAB (2), j=2) with `T(Q_i)=pT(D)`: from `t(Q)=p t(D)+b²z`, `b∈p²V`, the direction is unchanged mod p, so the ideal identity is exact; j=2 is genuinely needed and is what the note uses. `F(Q_i)/a_i = unit·(F(D)/b + (b^{n+1}/p)z)` and `b^{n+1}/p∈h^nV`; the other columns are integral, so the violation persists; `H(D)<H(Q_i)` above threshold. Since `hV/phV≅V/pV=𝔽_p`, "not in phV" ⇒ "generates hV" (C4). Correct.
* **Second search and (2).** Pigeonhole: p multiples in `(4g)^m<p` boxes gives a nonzero relation with `|c_i|<p/(4g)`; correct. Height: balanced tree depth `⌈log₂m⌉`, leaf exponent `<2m≤2g`, `∑c_i²≤p²/(16g)`, so exponent ≤`p²/8`; with FREY (2) (`T=0`) `H(D)^{p²}≤C·C′B^{p²/8}` ⇒ `H(D)≤B` above a threshold that s guarantees. `t(S)∈phV+h²V=phV`. Determinant: `pF(D)≡∑c_kF(Q_k)` mod `h^{n+2}`, other m−1 columns in hV, error in `h^{m+n+1}V`; hence `pΔ_new=Δ·unit`, new tuple still outside `h^{m+n}V` with ideal `(Δ/p)V`. The case S=0 gives `Δ∈h^{m+n}V`, a contradiction, so it cannot occur. Correct.
* **gcd device.** M = cofactor of the largest prime-to-p divisor of `|h₁|^{m+n}` has no prime-to-p divisor >1 (p is prime in R), `MV=h^{m+n}V`; `gcd(M,N)` generates `max(MV,ΔV)`; two positive divisors of M with the same V-ideal coincide. The descent `b→b/p` is therefore a strict decrease of a positive integer defined by a bounded existential formula with parameter M. Correct; M is obtained by a prior least search and then used as a parameter, and is not transferred.
* **Transfer.** Each predicate used (point on A, ≠0, reduction zero, pivot, `⊆hV`, `det/h^n∉V`, independence mod p of an m×g residue matrix) has an open certificate with witnesses bounded polynomially in B and the supplied `h₁,h₀`. The implication "violation at height ≤B ⇒ independent m-tuple at depth exactly h, height ≤B" is one `∀E₁` sentence for each fixed (m, rows). It is shown in every IE₁ model using CHAB (2) externally, exactly the CHAB §3 pattern. I checked the certificate types one by one, not the explicit polynomial boxes (the note does not write them either; same standard as CHAB §3).
* Sanity observation (reviewer, not a new result): the case m=1 says that a nonzero point with `T(Q)⊆hV` forces a point with `T=hV` exactly. This is consistent (least height among points with `T⊆hV`), and shows `d(h)≥1` whenever h is an actual pivot, so the `d=0` branch of §2 is vacuous (C5).

### §2 One functional λ for the whole configuration — verified
* Finiteness of `X(ℚ_p)∩Ω`: annihilating differential, local primitive constant on Ω-cosets, identity theorem on a disk; correct.
* Pivots h of `P_i−P_j` lie in `I∖{0}⊂p^sV`; colouring by `d(h)∈{0,…,r}`, symmetric in the pair; Ramsey on an external colouring of a finite set is legitimate.
* b = smallest of the finitely many pivot ideals; `d(b)=d` gives d points with `T=bV` and independent `t/b` mod p. `F(Q)/b ≡ e·t(Q)/b` mod bV⊂I, so a d×d minor is a unit (in O always; already in V if e is chosen minimal, since `p>2g+1` then makes e a p-unit). λ by cofactor expansion on d+1 rows is nonzero mod I and kills the `v_k`.
* (3): for each pair, `d(h)=d<m=d+1≤g`, deep points have `T=bV⊆hV` and are normalised by their own pivot b, which is exactly the shape of (1); the chosen (d+1)-row minor equals `±λF(P_i−P_j)/h`. So `λF(P_i−P_j)∈h^{n+1}V`. The same λ serves every pair. Correct. This is the step where "every column normalised" in (1) is indispensable, and it is used correctly.

### §3 Divided differences over the non-Noetherian valuation ring O — verified
* `O=V_I` is a valuation ring (I prime in V), residue field `κ=Frac(V/I)⊂ℚ_p`, and **ℚ⊂O**. Hence `X_O, J_O, X_O×X_O` are base changes of ℚ-varieties and every finiteness-sensitive local statement can be made in a Noetherian local ring over ℚ at the image of the common reduction (possibly a non-closed point if the specialization is transcendental) and then extended O-linearly (C1).
* Diagonal: `I_Δ=(u⊗1−1⊗u)` near the image point since u is étale; `δ^*t_k` generate `I_Δ` there because the Abel–Jacobi map is an immersion (Nakayama on a principal ideal in a Noetherian local ring). Evaluating: `hO=(u_i−u_j)O`, in particular `u_i≠u_j`. Correct.
* Section ideal: `ker(P_i^*)=(u−u_i)` in `𝒪=𝒪_{X_O,x₀}` because `u^{-1}(u_i)` is étale over O and `P_i` is an open-closed section through x₀; `u−u_i` is a nonzerodivisor (𝒪 is a domain); `∂_u` is a derivation of 𝒪 and factorials are units. So Taylor with remainder holds in 𝒪 to every fixed order by repeated division. No completion and no Krull intersection in 𝒪 is needed. Correct.
* (4): `G_i=λF(t(·−P_i))∈𝒪`, and `dG_i−ω∈(u−u_i)^{n+1}𝒪·du` because `η−d(λF)` has coefficients in `(t)^{n+1}` (checked over ℚ in the Noetherian local ring of J at 0, then O-linear) and η is translation invariant. Hence the Taylor coefficients of `G_i` at `P_i` equal `c_{ik}` for k≤n+1, `G_i≡f_i(u)` mod `(u−u_i)^{n+1}`, and (3) for the ordered pair (j,i) gives (4) (C2).
* Change of centre: the degree-k coefficient of `f_i` about `u_j` is `(1/k!)·T_i^{n−k}[∂_u^{k−1}w](u_j)`, and `c_{jk}=(1/k!)∂_u^{k−1}w(P_j)`; Taylor remainder for `∂_u^{k−1}w∈𝒪` gives the difference in `(u_i−u_j)^{n+1−k}O`. Correct for 1≤k≤n.
* (5): I redid the induction. Base l=1 is (4) for either centre. Step: for centres i,c in the full list, `f_i−f_c=δ_0+∑_{k≥1}δ_k(U−u_c)^k` with `δ_k∈a^{n+1−k}O`; an order-(l−1) divided difference kills `δ_0` (l≥2), kills k<l−1, and for k≥l−1 gives a complete homogeneous polynomial of degree k−l+1 in offsets lying in aO; total `a^{n+2−l}O`, the same as the inductive bound on the sublists (whose own largest ideal is ⊆aO). Subtract the two sublist differences of the same `f_i` and divide by the endpoint difference generating aO: `a^{n+1−l}O`. Valid in any valuation domain; no comparability of scales by ordinary powers is used. Correct.
* Conclusion: with centre i, the order-l divided difference is `c_{il}+∑_{k>l}c_{ik}·(max ideal)`, and (5) puts it in the maximal ideal for l=1,…,2g−1 (exponent n+1−l≥2). So `∂_u^{m}\bar w(x₀)=0` for m=0,…,2g−2 over the characteristic-zero field κ, i.e. `ord_{x₀} \bar ω ≥ 2g−1 > 2g−2`, contradiction with `\bar ω≠0`. Needs exactly 2g points and n=2g; both match. Correct.

## Use and scope of CHAB / FREY (verified as used; not re-audited)
* CHAB §1: hypothesis "L injective", Ω, W; SECANT's "image of dimension r" is `dim W`. The "finite p-primary Sha + independent logs" sufficient condition is CHAB §1's, quoted with the same scope (Leopoldt-type, not the rank inequality).
* CHAB §2 (2): used only with fixed ordinary j=2, at points of depth ≥s (resp. ≥s+1); matches the statement. `Q_p∈Ω` used for the candidate set.
* CHAB §3 Claim: used at precision k=1 for exact-zero specializations, plus the ordinary logarithm for nonzero small specializations; gives `d(h)≤r`. Correctly scoped (says nothing if W is everything; here r<g).
* FREY §2: only via CHAB. FREY §3: only inequality (2) with `T=0`, `q=p`, which is proved there for any fixed abelian variety and embedding and does not use rank zero. FREY's modularity/FLT part and rank-zero theorem are **not** used. Upper height bounds for `[c]` and for `U+Z` (Segre (2,2) forms, primitive product row, R-units ±1) are proved in the note itself and are correct.
* Everything inherits CHAB/FREY/z83 §10 as inputs; a defect there would propagate. That dependence is declared in the Label.

## Non-blocking items raised on `eae52ad6…` (status at the final pin in "Final revision")
* **C1.** §3: say once that ℚ⊂O, so all geometric local statements are made over ℚ in Noetherian local rings at the image point and base-changed; and that Taylor in `𝒪_{X_O,x₀}` uses only `ker P_i^*=(u−u_i)`, a nonzerodivisor, and `∂_u`. As written ("Nakayama on the diagonal ideal") the reader must reconstruct this.
* **C2.** (4) uses (3) for `P_j−P_i`; state that (3) holds for both orders (same ideal, (1) applies to either).
* **C3.** §0 `Review:` cites `REVIEW_SECANT2.md`; only this single audit exists. Cite only `REVIEW_SECANT.md`.
* **C4.** §1.2 first search: add `hV/phV≅𝔽_p`, so the minimiser's pivots generate hV.
* **C5.** §2: the `d=0` branch is vacuous (the difference point itself has `T=hV`); harmless.
* **C6.** §0 "good prime … as below": list the standing conditions on p explicitly (good reduction, `p>(4g)^g`, CHAB §1 coordinates as a choice, L injective, `dim W=r<g`).

## Final revision `1d88adbce98d017108baedf3ed4e76fbe5bb98f4` (diff since `eae52ad69497e9a39a80efb100ee5ae6c3accdcb`)

One commit, `notes/z111/SECANT.md` only, 7 lines replaced, `git diff --check` clean. Every changed sentence was checked; nothing else in the note moved. No change of Result, Label, Scope, Triage, STATUS delta, hypotheses, or of (1)–(5).

| change | check | item |
|---|---|---|
| §0 Result: conditions on p spelled out (good reduction of the Jacobian, abelian model, symmetric normally generated embedding and parameters as in CHAB §1, `p>(4g)^g`) | Same hypotheses as audited; purely explicit. | C6 resolved |
| §1.2: "since `hV/phV≅𝔽_p` and `pV` is the maximal ideal" | Correct: `V/pV=𝔽_p`, so no ideal lies strictly between `phV` and `hV`. | C4 resolved |
| §2 finiteness: on a small ball `log(Ω)` is a closed additive subgroup, hence a `ℤ_p`-module, contained in its tangent space W | Correct: a closed subgroup of `p^kℤ_p^g` is a `ℤ_p`-submodule M, and its tangent space is `ℚ_pM⊇M`. Strengthens a step I had accepted. | new detail, verified |
| §2: "`d≥1` whenever there is such a pair, by the difference point itself" replaces the `d=0` branch | Correct: `t(Z)/h` is nonzero mod p for the pivot h of Z. | C5 resolved |
| §2: (3) for each **ordered** pair; b may replace each deep pivot (unit ratios in V); minor `=det[v₁,…,v_d,F(Z)/h]=λF(Z)/h`, `λ∈V^g` | Correct: rescaling columns by V-units preserves membership in `h^nV`; inversion preserves the parameter ideal, so (1) applies to Z in either order. This is what (4) needs. | C2 resolved |
| §3: diagonal statements checked by Nakayama at the image point on the product over ℚ and base-changed, as `ℚ⊂O`; no Noetherian hypothesis on O | Correct, and is the reduction I used. | C1 resolved |
| §3: section ideal via the open section of the étale fibre at `u_i`; `u−u_i` nonzerodivisor; Taylor by subtracting the value along the section and dividing successively, coefficients via the u-derivation (the "finite infinitesimal neighbourhood" alternative is dropped) | Correct, and matches my derivation in `𝒪_{X_O,x₀}`. | C1 resolved |

* **C3 withdrawn.** The `Review:` line cites `REVIEW_SECANT2.md`. The director states this is a genuine second, simultaneous independent review on its own branch, merged at export. I have not read it and do not vouch for its content or verdict; the citation is acceptable provided that file exists at export.
* **One residual advisory (non-blocking, unchanged text).** In §3, "the logarithmic differential is invariant through the required order" silently uses that `η−d(λF)` has coefficients in `(t)^{n+1}` of the local ring of J at 0. This is the same Krull step as §1's jet identity, made over ℚ (or `ℤ_(p)`) and then extended O-linearly; it is true and I verified it, but one clause would close it.

## Coverage and limitations
* Independent: every displayed claim (1)–(5), both least searches, the gcd device, the height arithmetic, λ, the diagonal/section ideals, change of centre and the final order count were re-derived by hand from the stated inputs. No must-fix found.
* Same-engine / not independent: none (no computation in the note).
* Not covered: CHAB, FREY and z83 internals; explicit polynomial witness boxes for the `∀E₁` sentence (certificate types checked only); the closing comparison with JETS (not read); any priority/novelty question (the note makes no priority claim, and none should be added).
* A single cross-lab audit by paper. Under AGENTS §3 that suffices for a BARRIER-SCOPED FRONTIER §6 line, not for a HEADLINE/RECORD.
