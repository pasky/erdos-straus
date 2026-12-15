# REVIEW_SECTION — independent hostile audit of `notes/z110/SECTION.md`

Reviewer: Claude (cross-lab; the note is Astra-authored). Time-boxed audit on 15 Dec 2026, actual times UTC:
first pin 22:29–22:36, §6 pin 22:36–22:39, editorial pin 22:40–22:42.
Reviewed author pins, both for `notes/z110/SECTION.md` only (no scripts or data), ancestry from `8167c131b` verified:

| pin | content | verdict |
|---|---|---|
| `4ccec0d4d69c7825c02da064a635862191b98353` | §§0–5, +110 lines | ACCEPT with minor fixes 1–7 |
| `8f28f674eaf1b995bcd446775ceb9c78a2be0fcf` | diff from the above: new §6 (+18/−1, §0 Review line) | ACCEPT with minor fixes 8–10 |
| `6cefd39a1cdeac3009188e543d274cfbb3ec2dec` | editorial diff from the above (14 lines changed) | ACCEPT; fixes 1–10 resolved, two non-blocking remarks |

`6cefd39a1` is the final pin covered (see "Recheck of the editorial pin" at the end). ES remains OPEN; nothing here bears on that.

## Verdict

**ACCEPT with minor fixes — no error found.** Label "PROVED rel. the listed inputs" is supportable for the Theorem of §1
*as a statement about a hypothetical all-squares prime P* (vacuous if no such P exists in any U-model; the note says so).
I re-derived every step of §§2–5 independently from the stated inputs and could not break any of them.

**Coverage limits (read before promoting).** Proof-reading audit only, about 12 minutes in total, no computation (the note has
none). The z110 inputs were *not* re-audited: I read the statements of `UNITS` §1 (`d52e8c9c3`), `BRAUER` §§6–7
(`03abc1e43`) and the `QUAD` §10 local convention and pole filling (`fb32767b7`) and took them as given. Classical
citations were checked from memory only (list in "Residual risk"). Given the note's own "high risk" status, I recommend
a second independent pass on R1–R3 below before any master-file promotion.

## What was verified, section by section

**§1 set-up.** P prime in a Bézout domain ⇒ `PR` maximal; P infinite ⇒ char k = 0; all units squares ⇒ k has no
quadratic extension ⇒ no 2-group Galois extension. Local maps: P is a unit of `ℤ_v` for every ordinary v, so
`Spec ℚ_v → X` (v∈S) and `Spec ℤ_v → X` (v∉S) exist. P-inertia maps into N because `F⊗H_P` splits (k ⊇ F). OK.

**§2 kernel.**
* `B/PB = F⊗_ℚ k = k^{[F:ℚ]}` also for non-Galois F in the tower (the 2-power closure embeds in k). λ=(P,e) is
  2-generated, hence invertible in the Prüfer ring; `e∈PB_λ`. OK.
* `H²(Π_F,𝔽₂) → H²_et(B₁,𝔽₂)` injective: I checked the pro-2 step separately (for K = ker(π₁ → π₁(2)), a
  π₁-invariant character of K would give a larger pro-2 quotient, so `H¹(K,𝔽₂)^{π₁}=0` and inflation is injective in
  degree 2). "Π_F is the maximal pro-2 quotient of π₁(Spec B₁)" holds by the normal-core argument. OK.
* Picard term: `Pic(B₁)` is a quotient of `Pic(B)=Pic(O)` (UNITS §1 + f.g. ideals invertible); capitulation in the
  Hilbert 2-class field, which lies in `ℚ_S(2)`. OK.
* Brauer term: `Br(H)[2]=0` for the complete field at λ (Witt decomposition, `H¹(k,ℤ/2)=0`, `Br(k)[2]=0` by
  Merkurjev). The maximals of `B₀` containing P are exactly the λ, elsewhere `B₀` and `B₁` have the same local ring, so
  BRAUER §7.1 applies verbatim and §7.2 gives an L-class β. `2β=0` by Hasse since all `inv_v(β)` are specializations of
  a 2-torsion class; `F(ζ_{2^n}) ⊂ ℚ_S(2)` has unbounded local degree at every prime over h; no real places. OK rel.
  generic injectivity (BRAUER §1).
* Generators: I redid the local computation. At `q_λ` one has `β = γ²P^e u` with u a `B_λ`-unit, and u becomes a square
  in `H_P`; so the parity is the value on inertia and agrees with the ideal exponent. Zero parity ⇒ extends to `B₀` ⇒
  ordinary (I re-derived this from `Pic(B)=Pic(O)`, injectivity on class groups, `B^×/2=O^×/2`) ⇒ dies in the tower.
  Every parity vector occurs after capitulation, and repeats upstairs because λ splits completely with exponent 1.
  The limit of embedding sets is a G-torsor, so `H¹(N,𝔽₂)=C(G,𝔽₂)` and `[τ]` is evaluation at a point. OK.
* Sanity checks passed: `dim Π^ab/2 = #S+2` from Kummer on `R[1/hP]` (Pic = 0, units ±1) versus `#S+1` for G;
  S={2} reproduces `C₂*ℤ₂*ℤ₂` of QUAD §10.
* Attempted contradiction that failed: the Theorem forces a `ℤ₂`-quotient of Π killing the normal closure of `s(G)`,
  i.e. a `ℤ₂`-tower over `Frac R` totally ramified at P in which **every** ordinary place splits completely. This is
  consistent with the hypothesis (every ordinary prime is a `2^n`-th power residue mod P for all ordinary n; first
  layer `√P` with P ≡ 1 mod 8, P > 0), so it gives no refutation.

**§3 vanishing (3).**
* Torsion-freeness of `G₀` (cd₂ ≤ 2, totally imaginary, S∋2) and inflation isomorphisms `G₀→Γ` in degrees 1, 2 are
  standard (NSW 8.3.18, 10.4.8). OK.
* `M_j = lim_V L^j(𝔽₂[G/V])`: the canonical map from the free restricted Lie algebra on `gr₁` is functorial in
  continuous automorphisms of N, hence Π-equivariant; basis projections are only needed to show it is bijective, and
  coordinate projections are cofinal among finite quotients of the product. `L^j` preserves surjections, so these are
  cofinal finite quotients of `M_j`. OK (see fix 1).
* `(M_j)^T=0`: the T-stabilizer of any point of `(G/V)^j` is `T∩V` **because V is normal in G**, so orbit sizes are
  uniform and an orbit sum at level V′ projects to an even multiple at level V once `T∩V ⊄ V′`. Left exactness of lim
  gives `M_j ⊂ 𝔽₂[[G^j]]`. OK.
* Multiset decomposition: the restricted Lie subalgebra of the tensor algebra is spanned by multihomogeneous elements
  (`(x+y)²=x²+y²+[x,y]`). Stabilizers: I tried to break "all stabilizers ⊂ W" — every stabilizer contains V′, so it
  needs V′ ⊂ W, which is what "sufficiently deep" provides; an element stabilizing a size-j multiset of `G/V′` has
  `g^k∈V′` for some k ≤ j, and compactness with finitely many k gives torsion in `G₀`. Only `G₀` (not G, which has the
  real involution) is used, acting freely on G. OK.
* Shapiro step: the component of the image class is `res` to the stabilizer followed by an equivariant coefficient
  map, and `res_W` already kills the class. Valid in every positive degree. OK.

**§4 existence and uniqueness over `G₀`.**
* The action on `M_j` factors through `G₀` since `[N,N_j] ⊂ N_{j+1}`. The relative class in `H²_c(Γ,A)` and
  compact-support Poitou–Tate `H²_c(Γ,A) ≅ H¹(Γ,A^∨)^*` are correctly used (Γ full `G_S`, S ⊇ dyadic, A 2-torsion,
  complex places contribute nothing). The transition `H²_c(A′)→H²_c(A)` is dual to `H¹(A^∨)→H¹(A′^∨)`, which is zero
  for a suitable refinement by (3) and finiteness. Compactness over finite nonempty sets of (lift, conjugators). OK.
* Hostile check that local conditions are really needed: without them the obstruction group is
  `lim H²(G₀,A)`, which for j=1 is `lim_cores H²(V,𝔽₂)` and is not zero in general. The note does not claim it is;
  the actual class is locally trivial, lies in Ш², and Ш²(A) ≅ Ш¹(A^∨)^* dies in the limit — consistent.
* Uniqueness: with `s∘π∘φ_w = nφ_wn⁻¹`, `s′∘π∘φ_w = n′φ_wn′⁻¹` one gets `s′|D_w = m s|D_w m⁻¹`, `m=n′n⁻¹`; modulo
  `N_j` the element m centralizes `s_j(D_w)`, so lies in `N_j` by (3) layer by layer; `D_w` is infinite (every finite
  prime has open decomposition group in the cyclotomic ℤ₂-extension, which lies in `ℚ_S(2)`). Then Ш¹(A) ≅ Ш²(A^∨)^*
  and the refinement kill the class. OK.

**§5 descent, free product, all places.**
* `s^g(x)=g s(ḡ⁻¹xḡ)g⁻¹` matches the same local data (I checked that matching is invariant under `Π₀`-conjugation of
  `φ_w`, and that `g⁻¹φ_wg` is a local map at `ḡ⁻¹w`). `Norm(J)∩N` centralizes J, trivial by (3). OK.
* Matching at rational v∈S on the nontrivial coset: `φ(x)⁻¹ψ(x) ∈ N` centralizes `s(D)` with D infinite in `G₀`. OK.
* Free product: kernel of `G*ℤ₂→G` is free pro-2 on the space G; Frattini quotients match via `[τ]=ev`; a map of free
  pro-2 groups that is bijective on Frattini quotients is an isomorphism. OK.
* Infinity: an involution in a free pro-2 product is conjugate into a factor (Herfort–Ribes); the conjugator can be
  moved into N by `g ↦ g s(ḡ)⁻¹`. OK.
* Enlarging S: the induced map kills the images of inertia at `S′∖S`, is a section, matches at S, so is N-conjugate
  to s; hence s matches at v∉S (no circularity: uses existence for `S∪{v}` only). Inverse limit of compact orbits over
  countably many S. OK.

**§6 (pin `8f28f674e`): the Pell branch at every ordinary place.** Verdict: **ACCEPT with minor fixes**, PROVED rel. the
Theorem of §1 (matching at all places, including the real one) and QUAD §4 at `fb32767b7`. Checked:
* QUAD §4 at the pinned SHA does state that `P mod m` has odd order for every ordinary m, so `P₂=1`, and it also
  gives existence and uniqueness of `ρ_ℓ` a priori (if `P mod ℓ` has odd order o, then `P^{(o+1)/2}` is the root of
  odd order; `−1` has order 2).
* `χ_P∘s` is a rational squareclass unramified at every finite prime (unit at odd ℓ, trivial at 2), hence trivial; so
  `s(G) ⊂ Π_Y` for `Y: t²=P`, and `Π_Y` is the maximal pro-2 quotient of `π₁(Y)`.
* `t` and `x+yt` are units on Y once S contains the primes of m. Their `μ_{2^r}`-Kummer classes live on `Π_Y`: a
  `π₁(Y)`-equivariant map from the kernel of `π₁(Y)→Π_Y` to `μ_{2^r}` is zero. Pullback by s and inflation give
  classes in `ℚ^×/ℚ^{×2^r}`.
* Hostile point: `N ⊄ Π_Y` (τ is ramified in Y), so a matching conjugator `n∈N` may act on Kummer classes by the
  deck involution `t↦−t`. It still acts trivially on `μ_{2^r}`. Consequently the localization of the pulled-back
  class is the Kummer class of u at **one of the two** local points, the same point for both `u=t` and `u=x+yt`. The
  note's "singles out a root, using the same matching for all the elements" is exactly this, and the root is then
  identified afterwards. Correct.
* `ℚ^×/ℚ^{×2^r}` is determined by sign and valuations mod `2^r`; the true valuations are 0 for t and lie in
  `[0,v_ℓ(m)]` for `x+yt`, independent of r, so one signed integer (1, resp. `b | m`) represents the class for all r.
  `⋂_r ℚ₂^{×2^r}={1}` and, at odd ℓ, `⋂_r` is the set of units with odd-order reduction. Hence the local root is
  `ρ_ℓ`, `t₂=1`, `x₂+y₂=b`, and the display follows. The real class is the sign of `x+y√P` in the chosen real closure.
* Consistency checks passed: the other branch gives `b′=x₂−y₂` with `bb′=m` (uses `P₂=1`); `y=0`, x ordinary gives
  `b=x`; scaling `(x,y)` by an ordinary c scales b by c; multiplicativity in `x+y√P`. For `m=±1` the statement forces
  `y₂=0` resp. `x₂=0`, the limit of the classical 2-divisibility of the fundamental unit for `p≡1 mod 8`; no
  contradiction found. I did not derive, and the note does not claim, that this refutes an all-squares prime; it is
  not a weak-arithmetic decision.

## Minor fixes requested (none blocks the verdict)

1. §3: say explicitly that `gr_j N ≅ L̂^j(N/Φ)` is the **canonical basis-free map**, hence equivariant for conjugation
   by Π (conjugation does not preserve a basis, so "natural for maps on generators" is not quite the needed statement).
2. §2 Brauer term: QUAD §10's filling is stated for `V=R_(P)`. State the hypotheses actually used for `B_λ` (valuation
   ring, maximal ideal `PB_λ`, residue field k) and that the maximals of `B₀` over P are exactly the λ, so BRAUER §7.1
   applies as stated.
3. §4: state that the ordinary local map `G_w→Γ` is chosen as an exact lift of `π∘φ_w` (same path), which the relative
   cocycle needs; and that N acts trivially on `M_j`.
4. §4 uniqueness: write out `m=n′n⁻¹` and the reason `D_w` is infinite at *every* finite w over S, including odd ones.
5. §3: the phrase "all the stabilizers are contained in W" should carry "for stages `V′⊂W`"; stabilizers always
   contain `V′`.
6. Give precise references for: cd₂ and inflation (NSW 8.3.18, 10.4.8), compact-support Poitou–Tate, the Zassenhaus
   graded algebra of a free pro-p group (Lazard), bases converging to 1 (Ribes–Zalesskii), torsion in free pro-p
   products (Herfort–Ribes).
7. §0: the STATUS delta sentence is not a usable replacement row. Suggested: "(hypothetical) at an all-squares prime P
   of a U-model, `π₁(Spec R[1/hP])(2) ≅ G_S(2) * ℤ₂` for every finite ordinary S∋2, with all ordinary local maps in the
   first factor; so the pro-2 fundamental-group test cannot refute such a P." Triage: the root cause is the same as
   QUAD §10 / FIBRES (S={2}); BARRIER-SCOPED merged into that line looks more accurate than BARRIER-BROAD. Director's
   call.

8. §6 is not reflected in §0: the Result line and the Inputs paragraph should name the §6 statement and its extra
   input QUAD §§3–4. The pinned QUAD `fb32767b7` ends at §13, so "QUAD §15" and "§§14–15" point at nothing pinned: add
   the pin for that comparison or drop it (it is not used as an input).
9. §6: say that existence and uniqueness of `ρ_ℓ` follow from QUAD §4 directly, and that the proof then shows the
   root selected by matching is this one.
10. §6: state explicitly that a matching conjugator outside `Π_Y` acts on Kummer classes by `t↦−t` and trivially on
    roots of unity; this is the reason the local root must be "the one singled out by matching".

## Residual risk (not independently re-verified)

* R1. Inputs UNITS §1, BRAUER §§1, 6–7, QUAD §10 at their pins: taken as stated.
* R2. Infinite-rank version of the Magnus/Lazard description of the mod-2 Zassenhaus layers (completed free restricted
  Lie algebra): the note's reduction to finite rank reads correctly, but I checked it by argument, not against a
  reference.
* R3. Classical theorems recalled from memory: Gabber `Br=Br′` (affine), Merkurjev for `Br(k)[2]`, compact-support
  Poitou–Tate functoriality, Herfort–Ribes.

## Recheck of the editorial pin `6cefd39a1cdeac3009188e543d274cfbb3ec2dec`

Diff from `8f28f674e` read in full: 14 lines changed in `notes/z110/SECTION.md`, nothing else. No mathematical statement
was changed; every edit is a clarification, a reference or §0 metadata. **Verdict: ACCEPT.** No new issue.

| fix | status at `6cefd39a1` |
|---|---|
| 1 canonical basis-free Lie map | done (§3), correct |
| 2 `B_λ` hypotheses, maximals over P | done (§2), correct |
| 3 exact local lift, N trivial on `M_j` | done (§4). The justification is right: any ordinary local map projects to a `G₀`-conjugate of `π∘φ_w`, and the conjugator lifts to Γ |
| 4 `D_w` infinite | done for odd places (an integer q>1 has infinite order in `ℤ₂^×`); `m=n′n⁻¹` not written out, cosmetic |
| 5 stages `V⊂W` | done |
| 6 references | Gabber (statement quoted correctly, affine case), Merkurjev, Herfort–Ribes, NSW, Ribes–Zalesskii now named; no theorem numbers, acceptable |
| 7 triage and STATUS delta | now BARRIER-SCOPED, "STATUS delta: none"; see remark (a) |
| 8 §0 covers §6, QUAD §§3–4 pinned | done; QUAD §15 now pinned at `1a6d2096c`; see remark (b) |
| 9 `ρ_ℓ` a priori from QUAD §4 | done, correct (one odd-order square root in a cyclic group of even order, Hensel) |
| 10 sheet swap acts by `t↦−t` | done in both §6 paragraphs, correct |

The new Scope sentence ("the quotient killing the ordinary factor retains a copy of `ℤ₂` but kills every ordinary local
image") is correct: the quotient of `s(G)*⟨τ⟩` by the normal closure of `s(G)` is `ℤ₂`, and every ordinary local image
lies in an N-conjugate of `s(G)`.

Non-blocking remarks for the director:
* (a) §0 says "merge with the all-squares test in FRONTIER §3". `FRONTIER.md` at base `8167c131b` has no all-squares
  entry in §3, and `AGENTS.md` §3 sends BARRIER-SCOPED items to one line in FRONTIER §6. The destination depends on
  where the z110 export puts QUAD/FIBRES; decide it there.
* (b) I confirmed only that `1a6d2096c:notes/z110/QUAD.md` exists, descends from the base and has §§14–15. I did not
  review that content; SECTION uses it as a comparison, not as an input.

## Scope and claims

No ES claim, no claim about existence of an all-squares prime or of a countermodel, no priority claim; pro-2 only; S
finite, ordinary, containing 2. F1–F4 table is accurate (the result uses no numerator, composite or zero-count input).
No provider, quota or classifier error occurred during this review.
