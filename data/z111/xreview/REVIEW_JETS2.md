# REVIEW_JETS2 — independent hostile audit of z111 `JETS.md` (rank-one Chabauty without transversality)

Reviewer: JETS2 (Claude, cross-lab to the Astra author). Date: 2026-12-16, 03:26–03:35 UTC first pass; 03:41–03:45 UTC final re-check.
Final reviewed pin: **`47dead0d35baa577568cc9a76b15b8f91693bc8a`**; first-pass pin: **`a2fd6c3d920c3c0688024e760f65ba1867ce69a9`** (`notes/z111/JETS.md`, campaign/z111-jets). The only change from
`eada4cc901e17d79ecf44db89f000864f2f032cd` is the Review pointer line, so the verdict covers both pins.
Explicit added inputs, used but not re-audited: `CHAB.md` §§1–3 at `50522587f610dd5beac4501ca584c3b22010e6e7` and `FREY.md` §§1–3
at `b4520216e5f79cd004305206146b650d58518a49`; z83 `IE1_DECIDER.md` §§4 and 10 (Wilmers' `LE₁` and the `∀E₁` conservation) as
quoted there. I did not read other reviews or suspended work.

## Final revision (03:41–03:45 UTC): `47dead0d35baa577568cc9a76b15b8f91693bc8a`

**Final verdict: ACCEPT** for the final author SHA **`47dead0d35baa577568cc9a76b15b8f91693bc8a`**. The scope is unchanged from the
first-pass verdict below: PROVED rel. CHAB §§1–3, FREY §§1–3 and z83 §§4,10, internal only, with no ES/IE₁ claim and no claim
that `X(K)=X(ℚ)`. This was a paper-only re-check: I read the full diff `a2fd6c3d9..47dead0d3`, a single commit touching only
`notes/z111/JETS.md` (8 lines changed). It contains no new mathematics and leaves no blocking issue.

How each recommended edit was handled:
* **R1, done.** The transverse remark now reads "Separately, at transverse candidates CHAB §4 gives at most one". It is
  explicitly outside the theorem, which still depends only on CHAB §§1–3.
* **R2, done.** The Label line now reads "`FREY.md` §§1–3, `CHAB.md` §§1–3 (pin below)".
* **R3, done.** §0 now states rank exactly one, a prime of good reduction for the Jacobian satisfying CHAB §1's embedding
  conditions, and finite p-primary Sha.
* **R4, done.** The note now gives `dV⊆pV ⇒ p|d` (via `pV∩R=pR`) and states that `d/p` is a positive divisor of m. Correct.
* **R5, done.** The graded argument now works with `gr_J=O[U₁,U₂]` for the section `(P,P)`. If the quotient were outside `J³`,
  its lowest nonzero homogeneous piece (degree ≤2), multiplied by `U₁−U₂`, would stay nonzero in degree ≤3. That contradicts the
  error lying in `J⁴`. This holds because `O[U₁,U₂]` is a domain, and it needs no completion. Correct.
* **R6, done.** The note now says the linear scalar need not be a p-unit and that §1 uses only additivity. The transfer now
  names "the signed coding there".

**CHAB scope update `50522587…` → `a13ad8822fb5305e77537680db23fb71020cde0b`.** The CHAB diff is scope and wording only (6 lines):
* It adds a Leopoldt-type caveat for higher rank. This does not affect rank one, where a single nonzero logarithm is
  automatic.
* The integral forms for `[p]` are now required to have "no common zero on `A_ℚ`". This is exactly what JETS's FREY §3 height
  use needs.
* It adds the remark that `rank+dim_a X≤g` under (1).
* It adds a Limit noting that Ω contains local prime-to-p torsion. This agrees with JETS's own disclaimer that the finite set is
  not identified with `X(ℚ)`.
* The Triage changed.

None of this alters CHAB (2), (3), the §3 direction claim, or §4 as used by JETS, so JETS's citation of both CHAB pins is
accurate. CHAB.md is not in the JETS tree at `47dead0d3`; it is referenced by pin only, which is fine for export provided both
reviewed pins travel together.

What remains outstanding is not a defect: CHAB §§1–3 and FREY §§1–3 were not re-audited here, as instructed, and there is no
Lean formalisation or priority check.

## Verdict (first pass, on `a2fd6c3d…`)

**ACCEPT** at the stated scope, PROVED rel. CHAB §§1–3, FREY §§1–3 (the height bound (2) with `T=0`, and Selmer through CHAB),
z83 §§4,10 and classical geometry. This is internal review only, not a referee. Recommended edits R1–R6 below are non-blocking:
none of them changes a statement or opens a gap in the main theorem (at most three points in each fibre, at most two away from
canonical ramification). R1 corrects a dependency citation for a side remark.

The result is **not** a statement about ES or IE₁ provability of ES. It is not Faltings in weak arithmetic. It does not identify
`X(K)` with `X(ℚ)` (a fibre over a rational candidate can a priori hold up to two nonstandard points besides the rational one). It
holds only under rank one, finite `Sha(J)[p^∞]` and CHAB's choice of p and embedding. The §0 scope statement says all of this
correctly. Triage METHOD-CX/BARRIER-SCOPED (logic) and STATUS delta "none" are appropriate.

## What I checked (paper replay, line by line)

**Jet additivity (§1).** `F = N·log_{≤4}` has ℤ coefficients. `t∘m` has integral jets in the ℤ_(p) local ring of `A×A` at
`(0,0)_{𝔽_p}`. The difference `F∘t∘m − F∘t∘pr₁ − F∘t∘pr₂` vanishes in `(𝒪/J⁵)⊗ℚ` by `log G(x,y)=log x+log y`, and `𝒪/J⁵` is free
(smooth section), so the difference lies in `J⁵` over ℤ_(p). The base ring is Noetherian and fixed. Evaluation at V-points
reducing to the origin then gives an error in `h⁵V`. The same holds for `[c]`. Correct. Note that p may divide N when p≤3. This is
harmless: §1 uses only additivity, never a unit linear term, and N is a unit in O.

**First least search (unequal depths).** Order the pair so that `b∈aV`, and suppose `b∈paV`. CHAB (2) gives `Y=[p]D` with
`D_p∈A_j`, `j≥2`. CHAB (3) gives `t(Y)=p t(D)+b′²z`, and since `b′²∈p²b′V` the ideals satisfy `bV=pb′V` exactly. Then
`b′∈aV⊂p^sV`, so D is again in the domain (depth ≥ s, nonzero). Also `F(tX)∈aV^g`, `F(tY)−pF(tD)∈b′⁵V^g` and
`b′⁴∈b′³·pV⊂pa³V`, so `Δ(X,Y)≡pΔ(X,D)` mod `ab·a³V`. Dividing by p in the domain V shows that D violates (1) with `h=a`. Height
strictly drops by FREY §3 (2) once `H(Y)` exceeds an ordinary threshold, and that is guaranteed by the choice of s (nonzero points
of bounded ordinary height are ordinary, hence of bounded depth). At the minimum, `b∈aV∖paV`. Since `pV` is the maximal ideal of
`V=R_(p)` (`R/pR=𝔽_p` by division with remainder), this gives `bV=aV`. Correct.

**Second least search and p-part filter.** In the box `H≤B`, parameters in `hV^g`:
* The leading direction of every point of depth ≥ s is on one 𝔽_p-line. CHAB §3 gives this for `Q_p=0`. For `Q_p≠0` use
  `Q_p∈Ω∩A_s` and `log Ω⊂W` (Cartan plus finite index). The pivot valuation is then ordinary, so the reduction is that of `Q_p`.
  Hence `t(U)/h` and `t(Z)/h` reduce onto that line or to 0, and some `|c|≤p/2` gives `t(Z)+ct(U)∈phV^g`. The group law agrees
  with this mod `h²⊂phV`.
* The p-th root D has parameters in `hV^g` (CHAB (2),(3)). Its height is at most B by the new square estimate. I verified that
  estimate: the theorem of the square for symmetric L, pulled back by `(1,[c])`, gives `m_c^*L⊗d_c^*L ≅ L²⊠L^{2c²}` over ℚ
  (rigidified descent). Künneth plus normal generation give bihomogeneous forms of bidegree `(2,2c²)` with no common zero. A
  product of primitive rows is primitive, so the scalar is a nonzero element of R. We have `2+2c²<p²` for `|c|≤(p−1)/2`, and for
  `p=2` the smaller sign has height `≤√C·B²` with an identical mod-2 congruence.
* (2) follows from additivity: `pF(D)≡F(Z)+cF(U)` mod `h⁵`. Wedging with `F(U)` kills the `c` term.
* The filter: `e` is the largest divisor of `|h₁|⁵` prime to p (LE₁ on `|h₁|⁵−e`, an E₁ set with parameter `h₁`), and
  `m=|h₁|⁵/e`. Then every divisor of m prime to p is 1, and `mV=h⁵V`. Also `NV+mV=gcd(N,m)V` (Bézout, T a unit). The minimum d is
  a proper divisor and `dV=ΔV`. From (2), `d′V=p^{-1}dV`. Here `p|d` because `dV⊂pV` and `pR` is prime, and `d/p|d|m`. So `d′`
  and `d/p` are divisors of m with the same V-ideal, hence equal, which contradicts minimality.
* The zero-root case (`Z=−[c]U`) gives `Δ(U,Z)∈h⁵V` directly, again a contradiction.

**First-order form and transfer.** Both searches minimise an ordinary number (height; the gcd) over an `E₁` predicate. The
parameters are X, the cap, `h₁,h₀,m`, and the certificate witnesses are polynomially bounded. These are V-membership and
non-membership by reduced fraction plus a residue mod p, pivots, depth tests `p^s|Y_i` with `Y₀` a p-unit, and gcd rows. So Wilmers'
`LE₁` in IE₁ applies.

The conclusion (1), stated with open input certificates, is `∀(¬open ∨ E₁)`. It is therefore `∀E₁` and transfers to U by z83 §10.
IE₁ models are U-models, so the CHAB and FREY facts used inside the search are available there. The auxiliary `m` is not
transferred, which is correct, since it exists only by LE₁.

**§2 Chabauty set, chart and diagonal.**
* Finitely many candidates: by the standard argument via `η|_X≠0` annihilating W, and compactness.
* Both `u_i−u_j` and `t(P_i−P_j)` generate the evaluated diagonal ideal. The first holds because y is étale at ā. The second holds
  because the Abel–Jacobi map is an immersion, so some `w_l` is a unit.
* Taylor coefficients lie in O, because `Λ_X/(u)⁴` is free on `1,u,u²,u³` (u is a section parameter of a smooth O-scheme).
* (3): the error `G∈J⁴` vanishes on the diagonal, so `G=(x−y)H`. Then `H∈J³` by graded induction: `gr_J` is polynomial over
  `Λ/J≅O`, which is a domain, since `(P,P)` is a section of the smooth `X_O×X_O`. I checked that this argument needs no
  Noetherian completion over the non-Noetherian O.

**Triangle and branch steps.**
* Sanity-check identities (sympy, `RJETS2-scratch/jets.py`): `ratio(s,v)−ratio(s,w)=(v−w)(B₁+C₁(s+v+w))` exactly. The
  divided-difference residual is `E(x+y)(x²+y²)∈(x,y)³`. The four-point subtraction is `C₁(y−z)`.
* (1) is used with `h=` the sum of the two secant ideals. That sum is `dO` because it contains `v−w`. This holds also when the two
  sides have very different depths.
* Immersive canonical map: some `B₁` is a unit, so `B₁+C₁(x+y)` is a unit while it lies in `d²O⊂𝔪`. Hence at most two points.
* Hyperelliptic Weierstrass point: local degree exactly 2 gives `B₁≡0` and `3C₁≢0` in characteristic 0 for some k. For four
  points, (4) is applied to `(0,x,y)` and `(0,x,z)` with `(y−z)` the largest difference. This gives `C₁∈(y−z)O⊂𝔪`, a
  contradiction. Hence at most three.
* Units are decided at ā, so they do not depend on the centre within the fibre.

**Ordinary consistency check (falsification attempt).**
* Applied to ordinary deep points, (1) follows from `log A(ℚ)⊂W`. A direct p-adic estimate even gives `ab·h⁴/p^{O(1)}`.
* (4) is the nonstandard analogue of the Newton-polygon count of zeros of `∫η` in a disc of radius `p^{-s}`: at most 2 if
  `B₁` is a unit, at most 3 if `C₁` is a unit.
* No ordinary curve contradicts this: an exact specialization fibre contains at most one ordinary point.

I found no counterexample.

## Recommended edits (non-blocking)

* **R1 (dependency).** "At transverse candidates CHAB gives one" uses **CHAB §4** (secants over one local point). §4 is outside the
  declared CHAB §§1–3 inputs. Cite §4 explicitly, or mark this as a remark outside the theorem. The main bounds (3 and 2) do not
  depend on it.
* **R2 (label precision).** In the Label line, write "FREY.md §§1–3" (only the Selmer injection via CHAB and the §3 height bound
  are used, not the modularity part). Name the CHAB pin `50522587…` there as well as in Inputs.
* **R3 (hypotheses in §0).** Spell out the hypotheses that "as below" refers to:
  * p is a prime of good reduction for J;
  * p is outside CHAB §1's finite set (an embedding over ℤ_(p) with `[p]` given by integral degree-`p²` forms without base point,
    and a normally generated symmetric bundle);
  * `Sha(J/ℚ)[p^∞]` is finite;
  * the rank is exactly one.
* **R4 (second search wording).** Add the two facts used in the final step: `p|d` (because `dV⊂pV` and `pR` is prime) and
  `d/p|m`. Without them, "the next gcd equals d/p" reads as a gap, although it is not one.
* **R5 (§2 jets).** Say explicitly that the division by `t_i−t_j` is justified by the graded induction over `Λ/J≅O`, a domain,
  for the section `(P,P)` of a smooth O-scheme. The phrase "order one in the two formal parameters" could be misread as invoking
  a Noetherian completion over O, which is unavailable.
* **R6 (constants).** Note that N may be divisible by p for p≤3 and that §1 never needs a unit linear term. Mention the signed
  coding used in the transfer, as in CHAB §3.

## Coverage and limitations

* **Independent:** a full paper replay of §§0–2 by a different lab than the author, including both least searches, the p-part
  filter, V-membership certificates, the new square height estimate, jet transfer from ℚ to ℤ_(p) to O, the unequal-depth
  direction bound, the chart and diagonal ideals, and the canonical, triangle and branch steps.
* **Same algebra, not independent evidence for the nonstandard claims:** the sympy identities in
  `/…/campaign-z111/RJETS2-scratch/jets.py`. These are the divided-difference residual, the triangle identity, and integral
  fifth-order jet additivity for the multiplicative formal group, including `[p]` for p = 2, 3, 5.
* **Not re-audited (trusted as instructed):** CHAB §§1–3 (in particular injectivity of L, (2), (3) and the §3 direction claim),
  FREY §§1–3, Wilmers' `LE₁` equivalence, and the Kaye/Jeřábek conservation in z83 §10.
* **Not done:** no Lean formalisation, no literature priority check.
