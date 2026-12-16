# REVIEW_JETS — independent hostile cross-lab audit of z111 `notes/z111/JETS.md`

Reviewer: Claude (Fable), lane RJETS, branch `side-agent/z111-rjets`. Author: director Astra, branch `campaign/z111-jets`.
Audit 03:25–03:43 UTC, Dec 16 2026. No other review was read; no CHAB/FREY re-audit (use and scope only).

## 0. Pins and verdict

| object | full SHA | verdict |
|---|---|---|
| JETS content pin | `eada4cc901e17d79ecf44db89f000864f2f032cd` | superseded |
| JETS review-pointer pin (audited in full) | `a2fd6c3d920c3c0688024e760f65ba1867ce69a9` | **ACCEPT** (remarks M1–M5 open at this pin) |
| JETS final (8-line clarifying diff, audited word by word) | `47dead0d35baa577568cc9a76b15b8f91693bc8a` | **ACCEPT**; M1, M2, M4 closed, M3, M5 optional |
| input CHAB §§1–3 | `50522587f610dd5beac4501ca584c3b22010e6e7`, scope diff `a13ad8822fb5305e77537680db23fb71020cde0b` | used within scope (§5) |
| input FREY §§1–3 | `b4520216e5f79cd004305206146b650d58518a49` | used within scope (§5) |

Scoped diff since `0421c518db074e47580d6bcfcd2d5f2c0c8d274a` on the JETS path is the single file `notes/z111/JETS.md`.

**Verdict: ACCEPT** as *PROVED rel. CHAB §§1–3, FREY §§1–3, z83 §§4,10 and the listed classical inputs; internal; paper proof*. I found
no mathematical error. The theorem is: in every U-model, for a fixed curve of genus ≥2 with rational base point, Jacobian of rank
exactly one, finite `Sha[p^∞]` and p as in CHAB §1, each fibre of p-adic specialization over a point of `X(ℚ_p)∩Ω` contains at
most 3 points of `X(K)` (at most 2 where the canonical map is unramified). This is **not** ES, not IE₁-provability of ES, not
Faltings in U, and not `X(K)=X(ℚ)`. Triage METHOD-CX / BARRIER-SCOPED and "STATUS delta: none" are appropriate. No promotion
beyond that is endorsed here; the result inherits the review status of CHAB, FREY and z83 §10.

## 1. What I checked in §1 (jet rank bound (1)), line by line

*Standard-model sanity.* In ℤ, with W a line, `F=N·log₄` and true logs parallel, `Δ(X,Y)∈ab⁵V+a⁵bV ⊆ abh⁴V`. So (1) with `h³` is
weaker than the truth by one factor; the loss is exactly the p spent in the first search (`(b′)⁴∈p a³V`). Consistent.

*Valuation ring vs certificates.* `V=R_(p)` has principal maximal ideal `pV` (`R/pR=𝔽_p`), so `b∈aV∖paV ⇒ aV=bV`; this is the only
"valuation" fact the case split uses, and it needs no valuation function. `x/y∈V` iff the gcd-reduced denominator is prime to p
(Bézout: `y′|w`); both it and its negation are bounded existential. Correct.

*Jet additivity.* `F∘t∘m−F∘t∘pr₁−F∘t∘pr₂` is a regular function near `(0,0)` on the `ℤ_(p)`-model lying in the 5th power of the
ideal of the origin pair (noetherian regular local ring of the *model*; faithful flatness of completion), then evaluated at a
V-point through that local ring. No noetherian property of V is used. Same for `[p]`. Correct. The 47dead0 sentence that the linear
scalar N need not be a p-unit is right and I confirmed no step over V inverts it (closes M1).

*First search.* For a violator with `b∈paV`: `Y=[p]D` (CHAB (2)), `bV=pb′V` by CHAB (3) with `j≥2`, error
`Δ(X,Y)−pΔ(X,D)∈a(b′)⁵V⊆p·ab′a³V`, hence D violates with `b′∈aV`. I checked the three things the text leaves implicit: D is nonzero;
D is again of depth ≥s because `b′∈aV⊆p^sV` (so it stays in the search domain); `H(D)<H(Y)` from FREY (2) above the threshold. The
least-height violator therefore has `aV=bV`. Valid at arbitrarily disparate depths.

*Second search.* Box, choice of `c` (`|c|≤p/2`, zero-reduction case, p=2 sign), `t(Z)+ct(U)∈phV^g` from the mod-p line and
`h²∈phV`, root `D` with parameters in `hV^g`, and (2) `pΔ(U,D)≡Δ(U,Z)` (in fact mod `h⁶`) all check. Heights: the
quasi-parallelogram bound has bidegree `(2,2c²)` by the square identity, `[c]^*L≅L^{c²}`, Künneth and normal generation;
`2+2c²<p²` for odd p; p=2 uses the smaller sign (`H≤C^{1/2}B²`), then `H(D)^{p²}≤C·H([p]D)` gives `H(D)≤B` for nonstandard B. Correct.

*p-part filter.* `m` = least cofactor of `|h₁|⁵` with prime-to-p complement (an `LE₁` instance); `mV=h⁵V`; every prime-to-p divisor
of m is 1. I verified: `gcd(m,N)` is independent of the presentation `N/T`; `gcd(m,N)V=NV+mV`; a proper divisor d of m has
`dV≠mV`; (2) forces `pΔ(U,D)V=dV` by the ultrametric inequality since `dV⊋mV`; `p|d` in R (`pV∩R=pR`, now stated in 47dead0, closes
M2); two divisors of m with equal V-ideal are equal. So the new gcd is `d/p<d`. Works at nonstandard p-powers; no valuation
predicate. Correct.

*Transfer.* Both searches run inside an arbitrary IE₁ model, which is a U-model (`U⊆IE₁⁻⊆IE₁`, z83 §10), so CHAB (2) and the CHAB §3
finite direction exclusion (proved there for all nonzero Q with `Q_p∈A_j`, not only `Q_p=0`) are available. (1) with open guard
certificates as inputs and an E₁ conclusion (disjunction over which pivot generates h) is ∀E₁; conservation gives it in U.

## 2. What I checked in §2 (curve application)

*Chart uniformity.* `O=V_I⊇ℚ`; all points over a candidate a reduce to one closed point ā of `X_O`; every function used (étale
coordinate x, `t∘δ`, F) is defined over ℚ on a Zariski neighbourhood of ā resp. `(ā,ā)`, so evaluation at every pair is legitimate.

*Diagonal ideals.* `x⊗1−1⊗x` generates `I_Δ` near `(ā,ā)` (diagonal open in `X×_{𝔸¹}X` for étale x); `δ^*(t)` generates `I_Δ` there
because Abel–Jacobi is an immersion; hence `L(P_i−P_j)`, `u_i−u_j`, `t_i−t_j` generate the same O-ideal, nonzero for distinct points.
(1) passes from V to O by extension of scalars; the O-pivot generates `aO`.

*Higher-order secants / jets over the nonnoetherian O.* The key claim: if `f∈J⁴∩I_Δ` (J the ideal of the section `(P,P)`) then
`f/w∈J³`. Proof checked: `gr_J=O[U₁,U₂]` (étale coordinates; infinitesimal neighbourhoods of a section are étale-invariant over
any base), `in(w)=U₁−U₂` is a nonzerodivisor, so a quotient outside `J³` has a nonzero initial form of degree ≤2 and f a nonzero
form of degree ≤3. No Krull intersection or completion is needed — 47dead0 now says exactly this (closes M4). Applied to the cubic
Taylor remainder (`J⁴`) and to the additivity error (`J⁵`, vanishing on the diagonal), this gives (3) mod `(t_i,t_j)³O` for pairs
arbitrarily closer to each other than to the centre.

*Triangle step.* I redid all three isosceles cases (longest side `(x,y)`, `(0,x)`, `(0,y)`): in each the two sides through the
opposite vertex have ideal sum `dO`, (1)+(3) give agreement mod `d³`, and cancelling the longest difference gives (4)
`B₁+C₁(x+y)∈d²O`.

*Branch step.* Residue-field identification `d(other)/d(pivot)=κ_oth/κ_piv=A₁+2B₁t+3C₁t²+…` with κ the canonical map is right
(truncation at degree 4 does not affect derivatives through order 3). Unramified ⇒ some `B₁` unit ⇒ ≤2 points. Ramified ⇒
hyperelliptic Weierstrass point, local degree exactly 2 ⇒ some `C₁` unit (while `B₁` is merely a nonunit, possibly nonzero — handled).
Four points: both instances of (4) share centre, pivot and `B₁,C₁`, lie in `(y−z)²O`, and subtract to `C₁(y−z)∈(y−z)²O`. Correct.

*External consistency.* The bounds 2 and 3 equal `1+ord_ā` of the linear system of differentials annihilating W, the expected
Coleman-type count in residue characteristic zero.

## 3. Independent replay (not same-engine)

`RJETS-scratch/jet3b.py`, `jet3c.py` (sympy, exact rationals, toy formal group `𝔾_m²`, two concrete quartic curve jets with
`(A₁,B₁,C₁)=(2,0,−1/144)` and `(2,−1/6,13/144)`): additivity error has total order 5; `(L₂−pred·L₁)/(u_i−u_j)` has no term of total
degree <3, i.e. (3) holds to the claimed order with the divided-difference form. This tests the algebra of (3) on two examples
only; everything else is paper audit. A first fully symbolic version (`jet3.py`) timed out twice (300 s, 240 s) and was replaced by
the concrete-coefficient version, not masked.

## 4. Remarks (none blocking)

* M1 (N not a p-unit for p≤3) — closed in 47dead0.
* M2 (`p|d` justification) — closed in 47dead0.
* M3 (optional): in §1.1 say that the bihomogeneous forms have no common zero on `A×A` (pullback of a base-point-free system);
  this is what makes the scalar nonzero, hence `≥1` in absolute value.
* M4 (graded argument without separatedness) — closed in 47dead0.
* M5 (optional): §1 ¶1 credits the mod-p direction at deep points with nonzero specialization to the ordinary logarithm; inside the
  IE₁ searches the operative statement is CHAB §3's finite precision-1 exclusion, valid for every nonzero Q with `Q_p∈A_j`. Same
  content, cleaner citation. Also the IE₁ least-search domain is closed under the first-search division only because `b′∈aV⊆p^sV`;
  one clause would make that explicit.
* The last sentence now cites CHAB §4 "separately"; it is outside the declared §§1–3 inputs and outside the headline. Harmless:
  it also follows from (3) at order zero plus CHAB §3.

## 5. Use and scope of the added inputs

* CHAB §1: hypotheses (good p, `ℤ_(p)` embedding with `[p]` of degree p², symmetric normally generated bundle, L injective) — met
  by "rank exactly one + finite `Sha[p^∞]`" since a non-torsion generator has nonzero logarithm; `dim W=1`. JETS additionally needs
  normal generation over ℚ for bidegree `(2,2c²)`, which it states. CHAB §2 (2): used only as single p-division from depth s to
  depth j≥2, inside U-models. CHAB §3: (3) and the finite direction exclusion at precision 1; not used when `W=Lie A`.
  The a13ad88 scope diff (Leopoldt-type caveat, prime-to-p torsion in Ω, "no common zero on `A_ℚ`", triage) changes nothing JETS uses;
  the Ω remark is consistent with JETS bounding fibres over *all* candidates, rational or not.
* FREY §3 (2) with T=0, q=p: the height inequality only (no rank-zero hypothesis is needed for it). FREY §§1–2 enter only via CHAB.
* Not re-audited: CHAB, FREY, z83 §10 conservation. JETS is exactly as strong as these.

## 6. Coverage and limits

Independent: full paper re-derivation of §§1–2 at a2fd6c3d, word-level check of the 47dead0 diff, toy sympy replay of (3). Not
covered: correctness of the inputs; any Lean; literature priority (none claimed). Why not ES: p is a fixed standard prime of a fixed
curve; nothing concerns the ES variable. What remains: identifying fibres with rational points, rank ≥2, and any bridge to ES.
