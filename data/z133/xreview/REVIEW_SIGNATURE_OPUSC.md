# Hostile cross-lab review: z133 SIGNATURE §§5–7 (commit 5db77630f)

Reviewer: Claude Opus (side agent z133-rsignaturec), reviewing Astra-authored `notes/z133/SIGNATURE.md` at 5db77630f.
Read with `git show 5db77630f:notes/z133/SIGNATURE.md`. The diff 4df970878..5db77630f touches only this note: §0 is rewritten,
§§5–7 are new, and there are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** §5 (the Eisenstein expansion (8)), §5.2–5.3, the h≥2 half of §6, the tail estimate (14) and §7
check out. One substantive sign error in §6 (h=1) invalidates the proof as written. It does **not** change the
theorem: a one-line fix (F1) repairs it. No CLAIMED proof of ES. Triage BARRIER-SCOPED agreed; STATUS delta none agreed.

## 1. Required fixes

**F1 (substantive, §6 eqs. (12) h=1 line, (13), and the h=1 target vector).** The sign is reversed. From (11) with A=0,
h=1 and m a large prime in class c, (8) gives

    Σ_ξ e_ξ V_ξ(m²) = A − R(c)/m + R(c²)/m ≤ 0   ⇒   R(c²) ≤ R(c),

not `R(c²) ≥ R(c)`. Since ξ is odd, R is odd. Applying the inequality at −c gives **R(c²) ≤ −|R(c)|**. Hence (13) reads
**Σ_{ξ²=1} e_ξ = avg_c R(c²) ≤ −avg|R| < 0** for e≠0, not >0. With the stated target (v_ξ=1−δ on ξ²=1) one gets
`Σ e_ξ v_ξ = A − δΣ_{ξ²=1}e_ξ`. That is **positive** in the A=0 case, so the h=1 negativity proof fails as written.
The as-written (13) can hold only vacuously, if no admissible A=0, e≠0 vector exists.

Fix: replace (12)'s h=1 line with `R(c²) ≤ R(c), so R(c²) ≤ −|R(c)|`, replace (13) with `< 0`, and set the target to
**v_ξ = 1+δ for ξ²=1** (1 otherwise). Then `Σ e_ξ v_ξ = A + δΣ_{ξ²=1}e_ξ < 0`: strictly so when A=0, and for small δ when
A<0.

Keep the common real-character direction. The alternative per-member first-order target `v_ξ = 1 − εΣ_c R(c)ξ(c)` (which
gives `A − εΣR(c)²`) does **not** work for a finite menu, because two members can have opposite R. The corrected (13)
gives a uniform sign across members, which is exactly what the common target needs. Everything downstream in §6
(the sign assignment, (14), Markov) is unaffected, because any positive real target on the real odd characters is
reachable.

The sign of V is independently confirmed: `r₃(ℓ²)/(6ℓ) = 1 − χ_{−4}(ℓ)/ℓ + 1/ℓ` (§3 below), and with ξ=χ_{−4} this is
exactly (8)'s `1−ξ(ℓ)ℓ^{−h}+ξ(ℓ)²ℓ^{1−2h}`. The h≥2 line of (12), `R(c) ≥ 0`, is correct.

**F2 (§0 Result).** "every nonzero Eisenstein vector is strictly negative on …" is a category slip. It should say that every
menu member with nonzero Eisenstein vector has `a_p(F) < 0` (Eisenstein main term plus cusp) on a common set of primes of
positive lower relative density inside `1 mod M`.

**F3 (§5 Theorem, second bullet).** "apart from finitely many fixed indices" is never produced in §7. On `n≡1 mod M`,
after the scale-one unary part is removed, no exceptional indices arise. Delete the phrase or say where they come from.

**F4 (labels and inputs).**
* §§5–7 use the following, which are not named in the Label or the §5 Inputs:
  * nonvanishing and holomorphy of `L(s,φ)` and `L(s,φ×φ̄′)` (φ≠φ′) on Re s=1, needed for the boundedness of the
    log-weighted sums in §7;
  * Shimura's half-integral `T(ℓ²)` formula, used in §6 (11) and §7;
  * cuspidality of the Shimura lift off the unary space at weight 3/2 (Niwa/Cipra, via TERNARY §3), needed for the
    `O(√l)` in §6.
* Add "§7 depends on §2, hence on Waldspurger and Flicker".
* §5.1 silently uses ψ even. The constraint ξ(−1)=(−1)^h depends on it; state it, as §2 does.

**F5 (optional).** For odd h≥3, ξ is odd, so R is odd. Then A=0 with R≥0 forces e=0: the A=0 branch of (12) is vacuous at
odd h≥3. Noting this would clarify the case split.

After F1, the Review line should read "cross-model (this file); F1 recheck owed". F1 is a one-line algebraic fix and can be
rechecked by anyone.

## 2. What was checked, line by line

**§5.1/(8).**
* The prime formula: from the local factors, `(1−z²)` at ℓ=p over the unit factor `(1+z)` leaves `1−z`, so the ratio is
  `L^S(h,ξχ_p)/L^S(h,ξ)`.
* The square formula: `(1+(ℓ−1)z²+ℓz³)/(1+z) = 1−z+ℓz²`. I verified the polynomial identity by hand and replayed it
  numerically (§3).
* `ξ=ψνχ_{−4}^h`, with `ε_t^{−2κ}·ε_t` (the ε_t from H's normalisation) giving `χ_{−4}(t)^h`. Correct.
* Continuation at h=1: ξχ_n is odd, hence nonprincipal with no pole. `L(2,ξ²)≠0` and `L^S(1,ξ)≠0`. OK.

**§5.2.**
* The identity `Δ−λ(0)=L*L` with `L=−iy∂ₓ+y∂ᵧ−r`: verified by explicit adjoint computation in dxdy/y².
  `(y∂ᵧ)* = −y∂ᵧ+1` and `(−iy∂ₓ)* = −iy∂ₓ`, giving `−y²Δ_eucl + 2iry∂ₓ − r(1−r)`.
* The kernel of L is y^r times holomorphic functions. Non-cusp holomorphic forms are not L² for r≥1/2.
* Absolute convergence holds iff `r+Re w>1`. `E_w−P(w)` is L² iff `r+w>1/2`.
* R(w) is orthogonal to the kernel, because cusp forms have zero constant term. OK.
* `λ(w)` decreases in w (`λ′=1−2r−2w<0`).
* The key weight-3/2 subtlety is handled correctly. At w=0 the continued series could carry a `y^{1−r}` term, as in
  Zagier's non-holomorphic weight-3/2 series, and `y^{1−r}` *is* L² at the cusp. The argument shows that `y^rF−E_0` lies in
  the kernel, which forces holomorphy precisely because the constants come from a holomorphic F. The note explicitly
  disclaims arbitrary constants. Sound.

**§5.3.**
* (9): the matrix has determinant 1 and maps `A t²/b ↦ A/b+B/t` (verified symbolically with sympy).
* `d≡t mod 8N`, `(J/d)=(J/t)` (8|J, and the odd primes of J divide d−t), `(J/t)=(−B/t)`.
* The leading-coefficient scaling `t^{−κ}` comes from `cx′+d=t`; the image path is vertical to first order.
* The bad-sum vanishing for `v_ℓ(b)>v_ℓ(M)`:
  * determinant `(1+JA′)(1−JA)−bJ·v = 1` checked by hand;
  * the CRT compatibility of `J≡(b/ℓ)(AA′)^{−1} mod b` with `J≡0 mod 8N` uses the valuation hypothesis;
  * d≡1 mod 8 and mod every prime of bJ, so the multiplier is 1.
* Expansion in even ν: correct.

**§6.**
* (11): the averaging over ml≡±1 kills the odd scale-one unary part. The cusp part is o((ml)^{2κ−2}) by the Fourier bound
  for κ>2, and by Hecke plus Deligne (`O_m(√l)`) at κ=3/2. OK.
* h≥2: the inert ratio expansion is `1−2ξ(q)q^{−h}`. The error `Y^{3−3h}=o(Y^{−h})` needs h>3/2. The main term is
  `A−2ΣR(c)q_c^{−h}<0`. Correct.
* h=1: see F1.
  * The sign-assignment approximation is valid: odd real x on U has bijective Fourier transform onto conjugate-symmetric
    vectors on the odd characters.
  * (14): the PV truncation, the square-pair bound `≪X/T`, the non-square pairs `O(X^{3/4+ε})`, the SW moduli
    `≤Q·T²=(log X)^{O(1)}`, and the random-model `E|Π−1|²=O(1/Y)` all check out.
  * The cusp exceptions number `O(X^{2−κ})` by Rankin–Selberg. OK.
* The common-set claim for mixed menus is compatible. h≥2 needs only signs up to Y³, and later signs only enter the
  `O(Y^{3−3h})` tail.

**§7.**
* (7) transfers to the projection J.
* The scale-one unary part vanishes: g is odd and ≤0 on every unit u with u²≡1 (M), and only those indices lie on the
  progression.
* The Hecke factorisation is `a_{(ml)²}=A(m)A(l)c_{φψ}`.
* The positive-part, signed and second-moment argument copies CAT4 §7 and Z60_SIGNED §2, with contragredient RS.
* `C_φ(m)=0` together with character independence gives `c_{φψ}=0`.
* §2 then gives `K·B(1)=0`, so a contributing line has `L(1/2,G)=0` with sign +1, hence even order ≥2. Correct.

**Relation to CAT4 §7.** The new content is h=1 (weight 3/2) and nonquadratic ξ. The h≥2 statement is weaker than CAT4
§7.2, which gives eventual negativity on a progression, and the note says so honestly. The new h=1 case is exactly where F1
sits.

**Falsifier sanity.** F = −θ³ (level 4, e=−1 at ξ=χ_{−4}) satisfies (7) and has `a_p<0` everywhere, consistent with the
theorem. No counterexample to the corrected statement was found.

## 3. Replays

Run in a mktemp scratch directory under `ulimit -v 2000000` with uv, one process taking about 1 min.
* sympy: det(γ)=1, and γ(At²/b)=A/b+B/t for the matrix of (9).
* Gauss and Ramanujan local series at ℓ=3,5,7:
  * coefficients `[1,0,ℓ−1,ℓ,0]` at valuation two, i.e. `1+(ℓ−1)z²+ℓz³`;
  * `[1,0,−1,0,0]` at valuation one, i.e. `1−z²`;
  * `[1,1,0,0,0]` at a unit, i.e. `1+z`.
* `r₃(ℓ²)/(6ℓ) = 1−χ_{−4}(ℓ)/ℓ+1/ℓ` for ℓ=3,5,7,11,13 (exact). This confirms (8) at squares, including the sign used in F1.
* `r₃(p)/(6√p) = L(1,χ_{−4}χ_p)/L(1,χ_{−4})` for p=17,41,73,89, to about 1e−5 (L truncated at 4·10⁵). This confirms (8) at
  primes.

A toy check on U=(ℤ/28)^× found an odd R with R(1)=0 satisfying the corrected prime constraint `R(c²)≤−|R(c)|`, with
`avg R(c²)=−2/3`. This illustrates that the note's ">0" in (13) is the wrong direction. That R fails a two-prime instance
of (11), so it is **not** an admissible e. The F1 argument does not depend on it.

## 4. Not checked
* §§1–4: unchanged apart from §0, and not re-reviewed.
* §2's Waldspurger and Flicker inputs: taken as cited (WALDS).
* The cited source PDFs: not opened.
* §5.2's discreteness-below-1/4 sketch (Rellich and the cusp Hardy bound): read only for plausibility. It is standard;
  citing Roelcke or Selberg would be cleaner.
* No numerical test of (8) at nonquadratic ξ or at level >4.
* Priority: the half-integral Eisenstein coefficients are classical (Cohen 1975; Shimura 1985; Wang–Pei), and the note
  disclaims priority.

## 5. Triage
BARRIER-SCOPED. It belongs in a FRONTIER §6 line merged with CAT4 §7, WALDS and SIGNED (the extension to weight 3/2 and
nonquadratic nebentypus). STATUS delta: none. One cross-lab review (this one) is done, with the F1 fix owed before export.
