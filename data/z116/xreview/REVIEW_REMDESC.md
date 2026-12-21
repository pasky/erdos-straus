# REVIEW_REMDESC — cross-lab live hostile review of z116 REMDESC (Claude Opus RREMDESC)

Investigator: REMDESC (GPT Astra), branch `side-agent/z116-remdesc`, note `notes/z116/REMDESC.md`.
Reviewer: RREMDESC (Claude Opus), branch `side-agent/z116-rremdesc`. Reviews R1–R20, 2026-12-21.
Reviewer scratch (independent engines, not committed): `.pi/side-agents/campaign-z116/RREMDESC-scratch/`
(`chamber.py`, `sink.py`, `explore.py`, `bfs.py`, `comp.py`, `scan.py`), written from CRTWIND §4 definitions and the
REMDESC §1 move set only, without reading REMDESC scripts. Critiques as sent: `D/REMDESC.review` (R1, R2, …).

## 0. Overall verdict (kept current)

* **Final author SHA `19e97f97ddac23dcbcf9d79d7e4a29f05f819c86`; overall verdict ACCEPT-WITH-SCOPE** (every pin
  accepted at the level stated in its row; no unresolved fix requests).
* **No ES claim; no CLAIMED item.** Nothing in REMDESC forces a mark at a prescribed prime; every escape found is a
  searched divisor (B2), as the note says.
* **RECORD (internal quantities):** §19 `K_gen(p) ≪ p^{θ+(53/36)θ²+ε}=p^{0.18548…}` — ACCEPT after line-by-line
  cross-lab review plus numerical check of the §19.2 algebra; §20 `K_sub(p) ≪ p^{θ+1.5θ²+ε}=p^{0.18612…}` — ACCEPT at
  careful-sketch level. Both effective, repository comparison only (z81 GAP_ES §10), external priority unchecked; not
  bounds on g, the cap or ES. These satisfy the one-cross-lab-review gate for the §1D row.
* **RECORD (simultaneous capped trade):** §21 window `4x−p ≪ ℓ^{1+3θ+ε}` with cap `≪ ℓ^{1+2θ+ε}` simultaneously,
  improving z83 CAP_POINTWISE T's 1+4θ for both — ACCEPT at careful-sketch level; not a cap-alone improvement.
* **METHOD-CX (compress into one FRONTIER §6 line):** monotone unpaid-remainder descent on the CRTWIND §4 chamber
  (§§1–2: 8413/179468 closed launches ≤10⁸, independently replayed to 2·10⁶ and the engine re-run to 10⁸; 193's full
  component barren); infinitely many exact two-state sinks (§§11–12, PROVED rel. z79 clean scales) and growing
  allowance (§13); factor cuts (§10, sinks 14634481, 16690129); lift cuts and pooled products under Schinzel H
  (§§14–16, CONDITIONAL) with two certified finite singletons 2669916649, 3450375769 (§14.4, independently
  reproduced); §18 (H) and §17 (a search-free partial-payment nonlocal move — the only non-search mechanism, but it
  forces only d|gcd(u,e)).
* **BARRIER-SCOPED:** §22 (unconditional) at every large ℓ, infinitely many p with all forced levels ℓs≤ℓ^{1+γ_E}
  unpayable at cap ≤E — ACCEPT at careful-sketch level. Also (one line): marks' modular slopes avoid low-height linear/quadratic algebraic targets (§§3,5–9;
  §7 rel. Lean-checked abc + weak BSD + elliptic RH, unrefereed, sketch-level check); the barred transfer classes
  contain no actual §1 or CRTWIND move.

## Pins reviewed

| pin | sections | verdict |
|---|---|---|
| `191c5aa2ef83203db4160abf1c76024bb2ee93c9` | §§0–2 gate, census | ACCEPT-WITH-FIXES (wording) |
| `ccc98f9367a6d3011934dba7fe597cb0d5465775` | §§3–4 slope transfer | §3 ACCEPT; §4 ACCEPT-WITH-FIXES (triage/scope) |
| `9cfc502a37243dce38e9156ef44bfb27e1d76ab8` | §§5–6 signed slopes; R2 fixes | R2 fixes verified; §5 ACCEPT; §6 ACCEPT-WITH-FIXES (§0 label inputs, count wording) |
| `4220e40de693f353d74c785a3f078fa46f0c1669` + `c6d26d5074d746426ab283c5e5a93446a5334d82` | §§7–9 quadratic slopes; R3 fixes | R3 fixes verified; §7 ACCEPT-WITH-FIXES (sketch level); §8 ACCEPT-WITH-FIXES (citations); §9 ACCEPT |
| `aee785487dbfae96d6dc9ec98119feeb78c17b5f` + `4d77b60e93acdafed81b4a86171ea0640c818fa2` | §10 budget-factor cuts; R4 fixes | R4 fixes verified (§7 ACCEPT at sketch level after fixes); §10 ACCEPT (METHOD-CX) |
| `86b37f6f44d1825889b7493be0a2c7896ae42978` | §§11–12 two-state sinks infinitely often | §12 ACCEPT; §11 ACCEPT-WITH-FIXES (sieve at sketch level; explicit deletion convention; §0 label split) |
| `2d19611bb9fd1c57f263b8dc9da93be0716715ee` + `2e7380246b226798ffd71b39de9130838b7ce5df` | §13 allowance (log p)^{1/100}; R6 fixes | R6 fixes verified; §13 ACCEPT at proof-sketch level |
| `167b079dd70457d81626b0cd6704edd84dcd18bd` | §14 singleton sinks with lift cuts, CONDITIONAL on Schinzel H | ACCEPT at sketch level; CONDITIONAL label correct |
| `86df7df3ee7d57fb554c409acd9fc9d1cec814a9` | §14.4 two certified finite singletons | ACCEPT (independently reproduced) |
| `d94dd7868c126502dba7b60b9842a21c2f47eece` | §15 pooled-product singletons, CONDITIONAL on H | ACCEPT-WITH-SCOPE (logic sketch-checked; candidate classification single-implementation) |
| `2fab8fc7ecca596864408fbea2143dc87c5a8ad6` | §16 pooled + any fixed cost E, growing q, CONDITIONAL on H | ACCEPT at proof-sketch level (main branches checked; some secondary-I branches read only) |
| `dae00d485d50e861441e752c0d95b2ffb9868828` | §17 search-free Type I launch with forced partial payment; §18 (H) | §17 ACCEPT (numerically replayed; minor Bézout wording fix); §18 ACCEPT at sketch level |
| `309a1c9f6d828b91c30135aae5a298c2c87f76fe` | §19 K_gen(p) ≪ p^{θ+(53/36)θ²+ε} = p^{0.18548…} (RECORD candidate) | ACCEPT (line-by-line cross-lab review + numerical check of the §19.2 algebra) |
| `8a1f9889213177e8dbfc0dce4ca3f5e55bde2969` | §20 K_sub(p) ≪ p^{θ+1.5θ²+ε} = p^{0.18612…} (RECORD candidate) | ACCEPT at careful-sketch level (no numerics possible) |
| `43b7f322696a86668cbba11b0c195566c3e387d3` + `210aed7a3d67e51d6acc1ef0c58a264109428363` | §21 simultaneous window ℓ^{1+3θ+ε} and cap ℓ^{1+2θ+ε} | ACCEPT at careful-sketch level (RECORD for the simultaneous trade only) |
| `36f68cc9232dafe7e0fafa713eec1967e3c16b56` | §22 unconditional cap-E exclusion at all forced levels ℓs ≤ ℓ^{1+γ_E} | ACCEPT at careful-sketch level (BARRIER-SCOPED) |
| `c7609bebf356447c9f9a76d9b64f0595cfaab334` | §22.4 programmed exact minimum caps C_m on the forced prefix | ACCEPT at careful-sketch level |
| `31d0a71bb`, `16223c2ce`, `c1cef3d620c04cfd8af1e210edc2a2214626d1e1` | §21.5 odd-index corollary; §22.4 chamber corollary; §0 restructure | ACCEPT (sketch) |
| `baa0f4a8e2ff51ec0d18088f2ca2e68405516f60` | §22.4 slot dictionary (no mark with a forced level in any slot) | ACCEPT (checked by substitution) |
| `59cdd2012` | §22.5 g(p)=7 simultaneously with the programmed forced list | ACCEPT at sketch level (semilinear sieve constants from z108 not re-derived) |
| `19e97f97ddac23dcbcf9d79d7e4a29f05f819c86` (FINAL) | review-credit text only (§0 coverage) | ACCEPT — coverage statement matches R1–R20 |

## 1. Independent replays (CERTIFIED-level coverage for §2)

* **Chamber enumerator.** `chamber.py` reproduces CRTWIND row/mark counts exactly at 73, 193, 241, 409, 577, 2521,
  3361, 2017, 28921 (e.g. 28921: II 61, I 688, marked 44 = CRTWIND `flow.txt` 749/44).
* **§2 plateaus.** 193 `{(11,2,20),(19,2,17)}`, 9769 `{(19,2,1214),(515,2,1028)}`, 19441 singleton `(43,17,284)`, all
  II, G=1, e=1: reproduced.
* **193 unrestricted-slack component** (all lifts, any e, any role, both types, all squarefree G): exactly 3 states,
  rows `(2,9,3),(2,17,1)`, labels 11,19,47,71,163, no mark. Reproduced by REMDESC independently.
* **§2 census.** Reviewer engine `bfs.py` over all 4519 primes p∈𝔐, p≤2·10⁶: every (E,depth) count identical to the
  REMDESC C++ engine at limit 2·10⁶; 245 closed, closed-list hash 542981537 identical. 16 first-of-class spot checks
  between 2·10⁶ and 10⁸ (including depth 5 at 74833441, E=17 closed at 91599841, last closed 99978841) agree.
  `panel` replay diff-clean. The REMDESC C++ engine recompiled from the pin and rerun to 10⁸ reproduces `gate.txt`
  byte-for-byte (hash 856037573).
* **Reviewer-originated data (unverified by author):** the full E=∞ label-sharing component of the Lemma-4 source is
  barren at 193 only among all primes p≡1 (8) below 60000; elsewhere it contains marks. The closed primes of §2 are
  artefacts of monotonicity in e, not of connectivity.

## 2. §3 theorem (negative-slope height of marks) — ACCEPT

Checked line by line: (2) `L_u v = pj − hu`; identity `L_uL_v=(4Ge−c)²+4GPj²` (sympy, both types); II chain
`v≥p/(2H)`, `Gu≤H`, `BL_u+A≥p`, `t≪H`, `p≤4GBu²+At≪H³`; I integrality of m,n,N, `4Gj|m+A+B`,
`(pn−A)(pN−Bk²)=AB(p+k)²`, `pR=Bk²n+AN+2ABk`, (3), the case `Bk²≤p/2 ⇒ nN≤16H² ⇒ k≤17H² ⇒ p≤4674H⁷+O(H⁴)`,
`D=m²−4AB>0`, `(2Ap−mk)²−Dk²=−16A²Gj²` and the X^{o(1)} count. Minor fixes: state `p>2H²` in II; uniformity of
X^{o(1)}.

## 3. §4 infinitely many isolated slopes — math ACCEPT at sketch level; triage objection

Checked: congruence system ⇒ p≡1 (8), p∈𝔐, q least 3 mod 4 NR, M,V odd and prime to F, unique e=1 minimizer
(2,V), slope −16/(3q), Q-mark `(Q,1,1,(p+Q)/4,0)` of slope 4/Q. Sieve exponent `2z−1−1.4log z≈0.899<1` with
`q=L^{1−o(1)}`; large deviation `P(W≥1.4J)≤L^{−0.07+o(1)}`; rest relies on z79 WILD_ES §8 and z109 WILD §4 (reviewed
earlier, not re-audited here).
**Objection (Assessment).** The barred class (4) is not the slope action of any proposed move (label moves, transposition
multiply the slope by t/L_u of height ~p), and one sign-reversing map of height O(log p) escapes at every constructed
prime. Proposed: Triage METHOD-CX, and the escape stated in the §0 Result sentence.

## 3a. §§5–6 signed short slopes (pin 9cfc502a3)

§5 algebra checked line by line, and the ET dictionary (u=ga, v=gb, j=gc, d=Gg², e_ET=t, f=L_u) and all seven period
bounds against z78 WILD_ES §6. Reviewer numerical replay (`slope5.py`, `chain5.py`): all 116067 marks at primes
p≡1 (8) in [10⁴,6·10⁴], every reduced short slope of u/v (u<v) with A,B≤p^0.3, both signs — zero unmatched Type II
slopes (all positive and exactly II1/II2/II3), all Type I identities of §§3,5 assert-checked on 9314 short slopes with no
chain violation. §6 is z79 WILD_ES §8's no-Gallagher seven-period gap (κ<1/4, clean scales) pushed through §5; needs
the §0 label to list those internal unrefereed inputs and an explicit count (not existence) of fibre primes. Same
significance objection as §4: the barred class (bounded-height Möbius maps on the slope) is not the action of any
proposed move. METHOD-CX, not BARRIER-BROAD.

## 3b. §§7–9 quadratic slope targets (pins 4220e40de, c6d26d507)

Checked with sympy: the pullback of `pm−F(k,l)` is `Q²(pn−F(u,v))`, and the matrix of the nine target monomials
(excluding pm) in the source basis (excluding pn) modulo `pn=F(u,v)` has determinant exactly `Q¹⁸`; the boundary
parametrization `[s³r:s²r²:sr³:F(s²,r²)]`; the single-root plane identity `a(k+2ρp+ρ²l)²+(b−2aρ²)B₀` and
`kZ=(k+ρp)²+ρ²D`. Numerically: `σ(y)−18y−8min(y,1−y)` has minimum 0.5 (at y=1/2) on [1/3,1]; the y>.99 plane margin is
≈0.98. Reductions (5), the no-rational-line argument and octic extreme coefficients checked by hand. Not certified line
by line: the Bertini/discriminant step for the singular-quartic pencil (fix requested: state the discriminant is a
nonzero bounded-degree polynomial) and the uniform genus-one count of §8 (rel. Mestre under elliptic RH, weak BSD for
rank, Hindry–Silverman with abc-bounded Szpiro ratio, Mazur; Lean-checked abc/BSD/RH unrefereed). Reviewer EVIDENCE:
the fraction of primes p≡1 (8) with a mark whose slope is a root of an irreducible quadratic of height ≤3 decays as the
random model predicts (69%, 22%, 9% near 3·10³, 2.5·10⁴, 10⁵). Verdict: §7 ACCEPT-WITH-FIXES at sketch level;
§9 ACCEPT. Triage: one merged FRONTIER §6 line for §§3–9 ("slope tracking mod p cannot shortcut B2"); the barred
classes contain no §1 or CRTWIND move.

## 3c. §10 budget-factor cuts (pin aee785487)

Author script replay: panel diff-clean, full 3·10⁷ run identical to `cuts.txt`. Independent reviewer engine
(`cutsink.py`, own state enumeration and factoring): 193, 9769, 19441 escape at depth 1; the two sinks 14634481 and
16690129 closed with identical launch states, used labels and cut counts (17, 15); 1442641 depth 2; all Mordell primes
1009..2·10⁶ give totals {0:2833, 1:1685, 2:1}, identical to the author engine at that limit. The two exhibited outside
marks verified by substitution. METHOD-CX: enlarging the move set by more searched factors is connectivity, not descent.

## 3d. §§11–12 infinitely many exact two-state sinks (pin 86b37f6f4)

All §12 algebraic identities verified with sympy (Z, W, uv=(p−3t)/4; three II-secondary, five I-secondary and three
I-primary identities, modulo the level equations); every case split checked by hand, including G≥q for all Type I
states (from (G/p)=−1 and the residue digits), 3∤J₀ and 3∤(q+1)(q+9)/16 for q≡19 (24), and the W-level coefficient
comparisons. §11.2 secondary-II argument checked. Sieve parts (R-rough presieve, upper sieve (8), extra-root
distinctness, moment discard, final L^{−0.10+o(1)}) checked at sketch level; fix requested to state that deletions
are applied only at band primes not dividing Gr. Reviewer numerics (`fam11.py`, own state enumeration): in the q=19
family below 3·10⁶ (195 primes, 125 unique launches) 12 exact two-state closures, and extra cost≤1 contacts at the
large levels z, W, Z occur only at 2017 (which lacks the all-ℓ<q residue digit; the contact has G=5<q); q=43 below
6·10⁶: no large-level extras. Verdict ACCEPT-WITH-FIXES; triage METHOD-CX (infinite) for monotone-Δ descent.

## 3e. §13 growing allowance (pin 2d19611bb)

Hand-checked: ladder validity (e odd), the secondary-II-at-q square argument ((4j+d)²|q+1 excluded by digits), the
h²|q+a_h criterion, the Z_{h₀} and z-level parity/square arguments, the W_{h₀} secondary-I contradiction
h₀²=9+o(1), and the G=1 r≡±2 Hölder bound (final ≈L^{−0.078+o(1)} after summing over e≤E; thin but positive).
Reviewer numerics (`fam13.py`): among the 12 exact two-state primes of the q=19 family below 3·10⁶, the E=2,3
closures are the predicted ladder at 6; all 7 non-ladder states at E=2 are primary level-q contacts with e=2 and
r≡±2 (mod q), r>2 — the event the §13 bound sieves out asymptotically; none at large levels. Since
(log p)^{1/100}<2 for all practical p, §13 is of theoretical interest only.

## 3f. §14 conditional singleton sinks (pin 167b079dd)

Author replay diff-clean. Independent reviewer recomputation (`priv_mine.py`: own valuation code for the fixed parts
from the stated digits, own label generation): constant cuts {3,19,227}; 14 affine, 12 quadratic, 2 cubic labels,
lists identical to the author's; quadratic coefficient test leaves only W at t=227, h=3 (the launch); level-q contact
enumeration leaves only primary II g=1, e=1, u=34; re-derived affine tests give no hits (even without the t≡3 (4)
filter). Verified symbolically S(ab−mn)=2abh+bn+ah²m. Hand-checked: v₀ 2-adic exclusion, QR of constant G, H
applicability (no fixed prime divisor), the explicit outside mark. Not re-derived: every "subsequence ⇒ polynomial
identity" reduction at growing labels (followed for the main cases). CONDITIONAL on H (degree ≤3); no finite
instance claimed.

## 3g. §14.4 finite singletons (pin 86df7df3e)

Reviewer engine `cutsink2.py` (own contacts, rho factoring; cut sources = the four budgets of every visible label and
divisors of u, v, j of every reached state; launch = all Δ-minimizers): 2669916649 (≡169 mod 840) closed singleton
(II,43,1,362,1843865,e=1) with 40 cut labels; 3450375769 (≡169 mod 840) closed singleton (II,19,1,7,123227704,e=1)
with 47 cut labels — identical to the author's counts. 129185809 escapes at depth 1 (to a mark). Controls 14634481,
16690129, 193 escape through lift cuts 3, 7, 3. Author's verifier replay diff-clean. The two pooled-label marks
I(35,349,3,22313057) and I(15,9806,1,1319489) verified by substitution. CERTIFIED with two implementations.

## 3h. §15 pooled divisors (pin d94dd7868)

Author replay diff-clean. Hand checks: N is the product of the fifteen §14 fixed parts; 8192 constant candidates =
half of the odd divisors; with the old digit 1 at 181 the pooled neutral state II t'=227·101, G=1, u=3439 at cost one
really exists (so the digit change is necessary); the construction order (ℓ-adically transcendental digits at
5, 37, 181, q; p−1 handled last with frozen exact valuations; one application of H to a degree ≤3 list) avoids
circularity. The 57344 affine, 19761 quadratic and 8192 constant tests were not re-implemented independently. Label
CONDITIONAL on H, computations single-implementation.

## 3i. §16 (pin 2fab8fc7e)

Hand checks: fixed parts (10) at the stated centres and the odd product 3⁶·5⁴·17·r·q·A; the seven affine triples and
four quadratic rows; primary-I ratios 24q/(q−4r⁴), 17q/(3q−r²), 60q/(4q−r²) nonintegral for large q; h(h−16) a square
⇒ h=25; the nested quantifier order. Not re-derived line by line: the growing-G secondary-I locus argument and the
fourth affine triple. CONDITIONAL on H; no computation.

## 3j. §§17–18 (pin dae00d485)

§17 mechanics checked by hand and by a reviewer implementation of the literal construction (`sec17*.py`): 18301 states
for p≡1 (8) in [10³,3·10⁵], least NR ℓ, all compatible classes, d≤7, under the stated condition p>k+4ℓu — all satisfy
the Type I state equation, d|u, d|e, 0≤e<u<dk, v>u. The Bézout step needs a wording fix when gcd(B,4d)>1 (numerically
harmless in 15582 B≡0 (4) tests). Assessment: a genuine search-free nonlocal move, but it forces only a partial factor
d|gcd(u,e); the remaining payment is B2. §18 (H-conditional trapped inputs where this move gives a strict drop) read
at sketch level.

## 3k. §19 genus threshold record (pin 309a1c9f6)

Checked line by line: existence of the roots, the split-prime count off B^{1−17/72+o(1)} auxiliary primes, the
radical-norm energy bound (nonzero 256-fold sign product, uniform in γ hence in the target w), the two-Hölder +
Cauchy bilinear bound with exponent (1−8·17/72)/32=−1/36, the support lift s=(r²+bv²)/D (parity, s≡3 (4), split
support including shared primes inside D, size B^{53/36+ε}), and §19.2 (symbol of w, −bp square at ℓ and at primes of
s<ℓ, auxiliary mass and exceptional-b mass, bounded b). Exponent recomputed: θ+(53/36)θ²=0.18548268… versus
z81's θ+1.5θ²=0.18612136…. Reviewer numerics (`sec19.py`, z81 §1 genus test): for all p≡1 (8)<2·10⁷ with least NR
ℓ≡1 (8), first three NR b<ℓ, least admissible s<ℓ: k=ℓs breaks the genus in 11632/11632 cases. Verdict ACCEPT;
PROVED rel. effective Burgess and fixed-AP PNT; RECORD for an internal quantity, external priority unchecked.

## 3l. §20 subgroup threshold record (pin 8a1f98892)

Checked: the split-norm supply (13) (D-prime variance via Pólya–Vinogradov, local solvability, parity, primitivity,
triple count, per-s multiplicity 2^{ω(s)}·O(D₀/√B), Cauchy with the 4^{ω} moment), the choice of F (14) (PV,
second moment, random selection) and of the sign pattern and correction prime h (15), the avoidance count in §20.3
including boundary terms and the Weil rectangle estimate, and the group-theoretic reduction in §20.4 (2-power
character, a≥2 from the genus step, conductor supported on primes ≡1 (4) of s, contradiction with §20.3).
Exponent θ+1.5θ²=0.18612136… versus z81's θ+2θ²=0.19761…. No numerics possible at these scales. Verdict ACCEPT
at careful-sketch level; RECORD for an internal quantity.

## 3m. §21 capped packet at a shorter window (pins 43b7f3226, 210aed7a3)

Checked the twisted correction sieve (17) (the one-exception argument via uv≥u+v−1 and PV at fg≤Y<ℓ), the two full
sign bases on a composite cofactor (reciprocity (l/s)=(l/ℓ), nonsquare d via b_i, composite-modulus Weil
rectangle), the exact-parity packet (odd-index H₀, H₀∩G²=H₀², omitted letters, square denominator, cap ≤λ(k)/2),
and §21.4 (large prime factor of s, collision loss, Cayley diameter on ⟨t²⟩, translated covering box) giving
cap ≪ ℓ^{1+2θ+ε} with window ≪ ℓ^{1+3θ+ε} versus z83 T's 1+4θ for both. Verdict ACCEPT at careful-sketch level;
RECORD for the simultaneous trade only, not cap alone, not ES.

## 3n. §22 forced-level exclusion (pin 36f68cc92)

Checked the small-prime profile (forced levels exactly ℓs below ℓ², integral unit tails, Jacobi +1 of A's primes,
digit choice killing constant-digit words), the dimension-uniform sieve (Bonferroni blocks, BV with d^{ω(r)}
weights, upper bound J⁸N/u), and the tail losses (nonsquarefree, T-smooth via six factors, nonconstant words via a
marked prime confined to ≤2E+2 classes mod ℓ; total ≪ℓ^{−1/2+o(1)} with γ=1/(20(E+6))). Verdict ACCEPT at
careful-sketch level; BARRIER-SCOPED; not a bound on g. §22.4 (pin c7609bebf): planted letters with exact valuation
one in their own direct side only, the pair X^{2C+1}Y≡−1 giving cap exactly C, and the diameter argument showing any
cap ≤C−1 completion cancels the pair — ACCEPT at careful-sketch level.

## 4. Watch items status

* Hidden B2: REMDESC agrees every move test is a divisor search (§1 "Both are searches").
* Connectivity-as-descent: not committed; full components are giant except 193.
* F1–F4: screens table present; no ES implication claimed. No CLAIMED item.

## 5. Final replay

At author SHA `2abe27a6fd025b9d9871c59f2b3c1dd4eed30e5c` (scripts and data identical at the FINAL SHA
`19e97f97ddac23dcbcf9d79d7e4a29f05f819c86`; later commits change note text only): `z116_remdesc_gate.py panel`, `z116_remdesc_cuts.py panel`,
`z116_remdesc_private.py`, `z116_remdesc_singletons.py`, `z116_remdesc_pool.py` all diff-clean against their committed
outputs (reviewer scratch copy, ulimit 900 MB). `gate.cpp`/`gate.txt` and `cuts.py`/`cuts.txt` unchanged since the
pins where the full 10⁸ and 3·10⁷ runs were replayed identically (R2, R5).
