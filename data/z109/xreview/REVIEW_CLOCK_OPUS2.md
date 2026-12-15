# REVIEW_CLOCK_OPUS2 — independent hostile Opus review of z109 `CLOCK`

Reviewed: `notes/z109/CLOCK.md` at `b2ab70414069ebcbb8130d751c887a996de8df3b`, the full range `main(022a2180d)..b2ab70414`
(R1 `8763514ce`, R2 `b2ab70414`; one file only, no scripts or data). Read via `git show`; no checkout. Priority as
assigned: new R2 §§4–5 in full; §§2–3 checked for the quantifiers §5 depends on; §1 replay only (separately under review).

## Verdict by claim

| claim | verdict |
|---|---|
| §4 Thm (moving prime windows: ℤ-ring → countable IOpen, `p` prime, `q^j∣p+k` ∀j, `C_k` of relative density ≥c uniform in k) | **PROVED as stated** rel. Hironaka (char 0), smoothness via `m/m²↪Ω⊗k(x)` (Matsumura Thm 25.2 / EGA IV 17.11.1), ZMT, étale Hensel, Chebotarev, Shepherdson. No gap found. |
| §4.1 local parameter (`B=R_{pR}`, `J=⋂p^jB`, `B/J` DVR, resolution, `p∉m_x²`) | correct; `p` is transcendental over ℚ in `B/J`, so `dim V₀≥1` (implicit, fine) |
| §4.2 Hensel specialization `p↦−k`, fibre bound `d`, inertia ⊆ `H`, `χ(H)` full, density ≥ `1/[L_k:ℚ] ≥ 1/(d[L:ℚ])` | correct; only the proportion is uniform in k, not the Chebotarev error term — and only the proportion is used |
| §4.3 q-adic reassignment (`T`, `D`, `A`; `pA` prime; `A/qA=𝔽_q`; ℤ-ring; `(p+k)/q^j∈A`) | correct; marked-tuple residue constraints (e.g. marked `y,r` with `p+k=qy+r`) are absorbed by the per-k finite denominator exclusion |
| §4.4 free floors / prime persistence | correct (Taylor-coefficient boundedness via fresh residue; contraction `pC_ℚ[b]∩C'=pC'`; union keeps `pU` prime) |
| §5 dichotomy and `limsup g_k=1` ⇔ success over ℤ-rings ⇔ over IOpen | **PROVED** rel. §4 (and §3 for the IE₁ link) |
| §5 exact IE₁ transfer (limsup-code exists ⇔ fixed-cutoff prime-tail proof in IE₁) | **PROVED rel.** §3 `2⇒3`, `3⇒1`, whose non-covered dependencies are listed below |
| §5 "why change the window" example (`p=4z²+9` in a ℤ-ring, k=3 blocked) | correct (ring is discrete, a ℤ-ring, `pR'` prime by unit evaluations, `(p−1)/24∈R'`) |
| §2 lemma, §3 finite-or-all and corollary (quantifiers only) | quantifiers correct; §2 valuation construction checked and sound |
| §1 | **not reviewed** beyond rerunning its CRT replay (`ok`) |

The payment `(X_k, upX_k/q, upX_k)`, `u=(q+1)/k`, is a genuine ES identity (`u(p+k)=up+q+1`); `k≡3 (4)` gives
`4∣p+k`. Nothing in §§4–5 asserts ES, IE₁ ⊢ ES, or a working code; no CLAIMED-level content. F1–F4: not applicable
(no standard-integer implication), the §0 table is accurate.

## Checks done (hostile points that held)
* `J` prime and `B/J` a DVR: uses only domain + locality; `p∉J` since `p` non-unit.
* Center of `W` on `V`: `v(m_x)≥1 ⇒ p∉m_x²` ⇒ `dp(x)≠0` (char 0, residue extension separable) ⇒ `p:V→𝔸¹` smooth at `x`; closed point of `{p=0}` in the open smooth locus exists (Jacobson).
* Integral étale chart for large k, lift over `O_v` because `v(−k)=1>0`; lifted point's field `L_k⊆L_v` unramified at the induced place; `[L_k:L]≤d` from the finite-module bound.
* `I_w⊆Gal(M/L_k)` because `L_k↪M_w` lands in the max. unramified subfield; `χ(I_w)=(ℤ/k)^×` (k prime, total ramification). `|H∩χ⁻¹(−1)|=|H|/(k−1)`; relative density ≥ `1/[L_k:ℚ]`. `q≡−1 (k)` ⇒ `q∤k`, `φ_q(p)=−k` a unit.
* `T=S_ℚ[1/p]∩R` saturated (ℤ-ring), `T∩pR=pT`; bounded elements of `A` are integers (P-denominators killed by `φ_q`-integrality); for `ℓ∉P`, `A/ℓA=𝔽_ℓ` since ℓ is a unit at the tests. Different windows: `φ_{q'}((p+k)/q^j)=(k−k')/q^j∈ℤ_{q'}` (distinct q).
* `p` stays infinite and `≡1 (24)` (order induced from `Frac R`, `h∈S`); local-minimum + failed-readings is a quantifier-free test on `(p,s)` with polynomial box bounds, so transfers verbatim.
* §5: `G_k∩C_k=∅` ⇒ `ḡ_k≤1−c`; with `P=∅` §4.3–4.4 alone give ℤ-ring ⇒ IOpen transfer, so "over ℤ-rings" ≡ "over IOpen" on this branch.
* §3 `2⇒3` at a ℤ-ring: IE₁ models are ℤ-rings; non-`1 (24)` primes pay by `(p+1)/4`, `q=2`, `q=X` identities (checked by hand).

Replay (sanity only, not a proof check): `data/z109/xreview/rev_clock2_replay.py`
(`ulimit -v 2000000; timeout 600 uv run --offline --no-project --with sympy python -B data/z109/xreview/rev_clock2_replay.py`):
420 exact payment identities; `−12` a nonresidue at all `q≡2 (3)`, `q<2·10⁵` (k=3 block); in the §5 example, the
fraction of `q≡−1 (k)`, `q<2·10⁶`, with `−(k+9)` a square is 0.49–0.51 for k∈{7,…,59}, consistent with the ≥1/4 bound.
§1's own CRT replay reruns `ok`.

## Non-covered dependencies (trusted, not re-reviewed here)
* z80 `IE1_SPLIT` §7 / z79 §4 (signed Bézout in IE₁⁻), used in §3 `2⇒3` (prime = irreducible in IE₁ models).
* z105 `CLOSURE` §§19–25 (box-code semantics, minimum existence §24, compilation of a `∀E₁` proof into a code valid in all DORs) and z83 `IE1_DECIDER` §10 (`U`/IE₁⁻/IE₁ ∀E₁-conservation).
* `LOGIC_BEZOUT.md` stage F credit (Berarducci–Otero/Wilkie) — §4.4 is self-contained and verified directly.
* §1 and z108 `ENERGY` §§2–9 (separate review).

## MUST fixes
None for §§2–5.

## SHOULD fixes (scope precision)
1. **§0 Result over-compresses §5.** "all-minima success … on the moving-window tests in IOpen (§5)" could be read as success
   on *some* infinite set of pairs `(k,q)`, which is **not** sufficient (one q per window need not lie in `C_k`). Proposed:
   "… or, in IOpen, on moving-window tests `q∣p+k` of relative upper density tending to 1 (`limsup_k g_k=1`) along the
   prime windows `k≡3 (4)` (§5), …". Same precision for any WAVES/FRONTIER line derived from it.
2. **§5, "over ℤ-rings, or over IOpen":** say explicitly that IOpen ⇒ ℤ-ring validity on this branch uses §4.3–4.4 with
   `P=∅` (no geometry needed); currently only implicit.

## Minor
* §4 Thm: "by ordinary countable dovetailing" is unnecessary — §4.3 handles an arbitrary assignment set `P` at once.
  `k≡3 (4)` is only needed for §5 payments, not for §4.
* §4.2: state that `L_k` is the residue field of the lifted point (so `L⊆L_k`); cite the smoothness criterion for
  `p:V→𝔸¹` (EGA IV 17.11.1) next to the conormal remark in §4.1.

## Triage opinion
BARRIER-BROAD is reasonable for §§3+5 (small-factor and moving-window promises on one-input codes are exactly as hard as
fixed-cutoff IE₁ prime-tail provability); it complements, and does not conflict with, z108 `ENERGY` §7 (density there is
in the inputs p, here in the test moduli q — the note says so). No STATUS change needed; FRONTIER §3/§4 entry after the
§1 review and the §0 wording fix above.
