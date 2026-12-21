# REVIEW_CAT4 — live cross-lab hostile review of lane CAT4 (z117)

Reviewer: RCAT4 (Claude Opus, cross-lab; author lane CAT4 = GPT Astra). Branch `side-agent/z117-rcat4`.
Author branch `side-agent/z117-cat4`, worktree `erdos-straus-claude-agent-worktree-0025`. Base `69ca37b9c`.
Scope of this report: CAT4's PUBLIC outputs only (`D/CAT4.{live,leads,ready,done}`, commits on the author branch).

## 0. Verdict summary (per pin; table times are approximate, ±10 min — exact UTC stamps are in `D/CAT4.review`)
| time (UTC) | author SHA | object | verdict |
|---|---|---|---|
| 2026-12-21 19:32 | 69ca37b9c (base) | no author output yet | — |
| 2026-12-21 19:53 | (no commit; `.live` 19:48) | Stage-1 slate W1–W7 | protocol OK; W6-H REFUTED; W4b/W7b out of remit; others B2/B3/B6 on their face |
| 2026-12-21 20:10 | `80dc6fb4047fd6b7a7141af5d4032090dd1e97a9` (pin 1) | `notes/z117/CAT4.md` §§0–6: AAC moment (1)–(3), inverse-carry concentration Thm (4), §4 termwise-localization no-go | **ACCEPT-WITH-FIXES** (BARRIER-SCOPED / METHOD-CX; fixes F1–F5 in §4 below) |
| 2026-12-21 20:20 | `7a65e8eadc912c5cda7447ce9384ca1198d0b6da` (pin 2) | §7 mixed higher-weight genus cone (answers Z60_SIGNED §4.1 open question) + pin-1 fixes | **ACCEPT** (BARRIER-SCOPED; see §5) |
| 2026-12-21 20:35 | `4f7d9d2eb7fa7aeea215d1429a2807303f34675f` (pin 3) | §8 finite-order Darmon approximation of primitive square-twist packets (incl. 8/131, 8/241; II₁ obstruction at 3361) | **ACCEPT-WITH-SCOPE** (§6) |
| 2026-12-21 20:35 | `1724acba5a77739d007a3c33fd27d8b6b19c96a7` (pin 4) | §9 clustered divisors hit every proper quotient but miss −1 in the first J forced windows | **ACCEPT-WITH-SCOPE** (rel. internal z111/z84 inputs; §6) |
| 2026-12-21 20:45 | `2f33de859ff148009313b565a37fbdaa2f37524c` (pin 5) | §10 Vandiver/Stark full-target attempt, §11 Cat-4 screening table (NULL) | **ACCEPT-WITH-FIXES** (F6–F9, §7) |
| 2026-12-21 20:50 | `1290db01a3a9e29eb9c587c9947b9466aab0d91d` (pin 6) | R8 fixes; abc/Goldbach/Zaremba/Lonely Runner rows; §11.1 | **ACCEPT** |
| 2026-12-21 21:05 | `8092a70c33ee61945ec0f5b528335466aaf63fe8` (pin 7) | §12 rational continuant decoders on prime-only inverse labels: ≤p^{1/3+ε} per fibre (rel. Bombieri–Pila), p^{ε} conditional on class-group 2-torsion | **ACCEPT-WITH-FIXES** (F10–F12, §9) |
| 2026-12-21 21:15 | `9875de2ffc8c790d19807fb026965edda9832a76` (pin 8) | §13 genuine holomorphic integral-weight signed proxies cannot be >0 at all large p≡1 (840); final §11 rows; R10 fixes | **ACCEPT** (§10) |
| 2026-12-21 21:12 | `4139c8f1db61c884202e2176ca032beeed2d3444` (**FINAL**) | §0 rewrite (Cat-4 NULL first, per-section labels and export triage); review log | **ACCEPT-WITH-SCOPE** (final; §11) |

## 1. Reviewer baseline replays (RCAT4, independent; `D/RCAT4-scratch/egy.py`)
Exhaustive positive search for k/n = 1/x+1/y+1/z (x ≤ y ≤ z), exact rational arithmetic:
* 8/131, 8/241, 8/11, 8/17: **no** positive solution (CERTIFIED by exhaustion of x ∈ (n/k, 3n/k]).
* 4/9, 4/25, 4/49, 4/4545, 4/409, 4/3361: solutions exist (e.g. 4/4545 = 1/1137 + 1/1722556 + 1/2967197450580).
  Hence odd squares, 4545, the (★)-zero 409 and 3361 are zeros of *sub-families* only; ES itself holds there. A screen
  "F1/F3/F4" therefore binds only premises/mechanisms that produce solutions inside the named sub-family (Type I/II, (★), N_II, II₁∪I_q), whereas F2 (8/131, 8/241) binds any numerator-uniform mechanism for the full equation.

## 2. Live critiques (mirror of `D/CAT4.review`; full text there)
* **#1 (19:45, W1 étale-BM on X∖0):** obstruction-side only; no standard conjecture asserts integral (étale-)BM sufficiency
  for log-K3/affine cubic surfaces; heavy overlap with z75 DISPROOF_OBSTRUCT §3, z76 DISPROOF_DEEP §3, z77 DISPROOF_KUMMER,
  Z58_STRUCT(2), Bright–Loughran. Technical demands: π₁ proof, transcendental Br(V), integral model of twists, positive component.
* **#2 (19:52, W2 lattice-shell decoders):** Lehmer premise has no stated implication; the no-go reduces to Mordell–Schinzel +
  B3; proof gap: F1 kills only Type I/II at m² (ES holds at m²), so the decoder output at m² must be shown Type I/II.
* **#3 (19:53, Stage-1 slate W1–W7):** see §3.

## 3. Reviewer replays on the Stage-1 slate (RCAT4 code: `D/RCAT4-scratch/aac.py`, `hzero.c`)
* (T), (H) identities: checked by hand (correct).
* W6 bridge `S_p = Σ_r χ_p(r)λ(r) ≡ −4B_{(p−1)/2} (mod p)`: EVIDENCE, confirmed for all primes p ≡ 1 (4), 5 ≤ p ≤ 137.
* **REFUTATION of "AAC ⟹ H(p)"** (CERTIFIED, exhaustive): H has prime zeros 13, 17, 29, 37, 53, 97, …, 409, 577, 5569, 9601,
  23929 (33 zeros among the 1611 primes p ≡ 1 (4) ≤ 3·10⁴), while S_p ≢ 0 (mod p) there (AAC holds). So no exact
  localization of S_p onto H-hits exists.
* **F2 screen for W6:** AAC holds at 241 (S_241 ≡ 48) but 8/241 has no positive solution; any k-uniform localization is refuted.
* W4b (Artin) is a GRH theorem (Hooley) → inside excluded coordinate; W7b premise proved for large p (Chen 2024, reviewer
  memory); W4a = B2 verbatim; W4c fixed-shift/average sleight; W3/W7a unbounded size vs O(p²) box; W5 B3.

## 4. Pin 1 audit — `80dc6fb4047fd6b7a7141af5d4032090dd1e97a9` (verdict ACCEPT-WITH-FIXES)
Independent replays (RCAT4 code in `D/RCAT4-scratch/`):
* Author replay §5 (`scripts/z117_cat4_carry.c`, `-Werror`, diff vs `data/z117/cat4/carry.txt`): PASS. RCAT4 Python values
  of S_χ agree at 241, 409, 5569, 9601.
* Eq. (1), S₀ ≡ −2W_p and the QNR-half formula (2): 2110 exact checks (all primes 5 ≤ p < 200, all even j), 0 failures (`eq1.py`).
* Lift identity (3): 360 checks (p ∈ {5,7,11,13}, e ∈ {1,2}), 0 failures.
* F2 remark "S_χ = 0 at 131 by parity": confirmed (S_χ = Σχ(r)r = −655 = −131·h(−131)).
* AAC ⟺ p ∤ B_h consistent with fundamental units for p ≤ 137 (`aac.py`).
Theorem (4): every step re-derived (cell formula (5) exact incl. the uvp/(ab) term; degree ≤ 2D; ≤ D² exceptional
cells per ratio since distinct (u,v) give distinct shifts; cell sizes ≤ p/M+1; Weil completion; Cauchy averaging with
≤ 2A pairs per reduced max; balancing A = (p/D)^{1/3}). No error found. Sanity: max_{c,d}#{λ ≡ cr+d} = 30, 52, 90 at
p = 1009, 4001, 10007 (`lin.c`).
Fixes required: F1 attribute AAC ⟺ p∤B_h (Ankeny–Artin–Chowla 1952) and Σr^k q_p(r) ≡ −B_k/k (classical Fermat-quotient
congruence) as classical; F2 novelty of (4) unverified against the Fermat-quotient literature (λ ≡ −q_p(r) − q_p(r̄));
F3 move the degree/termwise restriction into §0; F4 triage at most a FRONTIER §6 one-liner, no STATUS delta; F5 the
4545 row should say "no Type II (hence no T); ES(4545) holds".

## 5. Pin 2 audit — `7a65e8eadc912c5cda7447ce9384ca1198d0b6da` (verdict ACCEPT)
* Pin-1 fixes F1–F5 applied. Reviewer R5.2 (a "factor 2") RETRACTED: the author's exact square factor
  `V_ψ(ℓ²) = 1 − εℓ^{−h} + ℓ^{1−2h} = (1+ℓ^{1−2h})(1 − ρ_ℓ ε)` is correct.
* Local densities replayed exactly (counts mod ℓ⁴) for x₁²+…+x₅² and x₁²+…+x₄²+2x₅², ℓ = 3, 5: δ(1), δ(ℓ), δ(ℓ²)/δ(1)
  all match the §7 formulas with ε = 1 resp. (2/ℓ).
* §7 parts 1–2 re-derived step by step (split primes below Y, ψ-uniform own factor at p ≡ 1 (M), tanh/atanh product
  identity, z_c < ρ_c/2 uniformly in h ≥ 2 for Y > 12 q_max², exact mixture v_p = E v_T with independent inclusion
  probabilities z_c/ρ_c, e·v_T ≤ 0 via m_T·l, strictness by independence of distinct characters, uniform negativity with
  prescribed inert ℓ_c beating the trivial cusp bound for κ > 2). No error found. Part 3 is relative to Z60_SIGNED inputs.
* Scope: answers the open question "can a mixed-ψ signed proxy in weight ≥ 5/2 be positive at all large 𝔐-primes?"
  negatively for nonzero genus; the cusp-only case stays open. Not a Category-4 step. Triage: BARRIER-SCOPED; FRONTIER
  §4 item 1 (z60 sentence) and the §7 open-item list should be updated at export. No STATUS delta.

## 6. Pins 3–4 audit — `4f7d9d2eb…` (§8) and `1724acba5…` (§9)
**§8 (ACCEPT-WITH-SCOPE).** Re-derived (6), (9), the Kummer/abelian-intersection lemma, the reciprocity sign (8) for
k = 4 and k = 8 in all four classes of p mod 8, exact pole orders, primitivity and the A1-node contact order. Independent
replay (`D/RCAT4-scratch/darmon.py`, V = D = 1, B = 17): exact positive rational solutions with denominators exactly
(B^m, u^m, t^m) for 8/131 (m = 2, 3) and 8/241 (m = 2, 4), e.g. 8/131 = 289/4736 + 6241/1045400960 + 9/220735.
Scope fixes: no standard conjecture asserts "Darmon/Campana approximation at all orders ⟹ integral point"; Campana
heuristics *predict* such points on this boundary (−(K+(1−1/m)D) effective), so §8 confirms expected density rather than
screening a premise; cite z77 DISPROOF_KUMMER q^{mM} repairs alongside POWER_LADDER_ES; triage METHOD-CX.
The primitive-integral ⟹ II₁ lemma (x = abC/gcd(C,a+b), gcd(x,y,z) = C/gcd(C,a+b)) re-derived; consistent with the
known non-primitive 3361 solutions (gcd 25 and gcd 29 for the two Type II solutions in FRONTIER §4 item 14).
**§9 (ACCEPT-WITH-SCOPE, relative to z111 STEER §4 and z84 BUDGET_MULTI §1.2).** The algebraic/combinatorial core
(forced-window identification, S_q ∌ −1, proper-quotient markers, (10), last-factor switch with |e_j − e_t| ≤ 2,
Brun–Titchmarsh O(1/q) harmonic cost) re-derived; the clean-scale prime transfer is taken from the cited reviewed notes.
Scope: an extension of FRONTIER §4 item 9 (class, not parity) from quadratic layers to all proper quotients plus maximal
Δ; propose merging there, not a new barrier.
**Lane-level critique (posted as R7):** no Category-4 candidate with a pointwise single-integer conclusion has yet been
produced; §§7–9 are scoped barriers remote from the brief.

## 7. Pin 5 audit — `2f33de859ff148009313b565a37fbdaa2f37524c` (verdict ACCEPT-WITH-FIXES)
* `scripts/z117_cat4_units.py` replay PASS. Independent Voronoi-congruence check (c = 2, 3) confirms 5569 | B_938 and
  B_4630 ≢ 0 (mod 5569), consistent with S_938 ≠ 0.
* §10 criterion direction verified (Vandiver ⟺ circular units independent mod p-th powers); eigenvector argument verified;
  Stark-trace symmetry computation verified. Classical content; controls are EVIDENCE only.
* §11: honest NULL. Fixes: F6 put the Cat-4 null first in §0 Result; F7 classical attribution in §10; F8 add rows for abc,
  Zaremba (pointwise ∀q∃, Bourgain–Kontorovich almost-all), binary Goldbach/HL, and an "excluded by remit" summary row;
  F9 note Artin = GRH theorem (Hooley) and Brumer–Stark proved (Dasgupta–Kakde, reviewer memory).

## 8. Pin 6 audit — `1290db01a3a9e29eb9c587c9947b9466aab0d91d` (verdict ACCEPT)
F6–F9 applied. §11.1 Lonely Runner equality case and both one-deletion witnesses re-derived; correctly scoped.

## 9. Pin 7 audit — `8092a70c33ee61945ec0f5b528335466aaf63fe8` (verdict ACCEPT-WITH-FIXES)
Genus-0 (resultant/S-unit and p-adic ball arguments), Bombieri–Pila d ≥ 3, genus-1 (squareclass + S-unit equation,
w² determined), genus ≥ 2 (2-descent rank bound + Dimitrov–Gao–Habegger) all re-derived; spreading-out sketch acceptable.
Fixes: F10 priority — modular hyperbola points on algebraic curves (Chan–Shparlinski; Cilleruelo–Garaev GAFA 2011; reviewer
memory) not checked, the unconditional bound may be known; F11 (withdrawn: refuting an every-prime menu needs only failure at almost all primes, which the ET mean gives); F12 name Zaremba/Bourgain–Kontorovich status in the §11 row.

## 10. Pin 8 audit — `9875de2ffc8c790d19807fb026965edda9832a76` (verdict ACCEPT)
§13 re-derived (twist-averaged Rankin–Selberg sign test ⇒ (11); Eisenstein prime-power coefficients on p ≡ 1 (M);
Cesàro over g(p₀^{2j}) at one prime with non-repeated Satake parameters (individual Sato–Tate); slope descent; weight-1
step via Deligne–Serre and Chebotarev giving g(p²) = (3/2)g(p)). Consistent with Z58_AUTOMORPH Props B1–B2, whose
signed examples use quasimodular D-derivatives / weight-0 Eisenstein s-derivatives outside the theorem's class.
Final §11 rows correctly formulated. R10 fixes applied.
**Proposed export triage (reviewer):** WAVES NULL line for the Category-4 hunt; FRONTIER §4 item 1 updated by §7 and §13;
FRONTIER §7 open-item list updated (mixed-ψ genus cone closed for e ≠ 0; half-integral pure cusp stays open); FRONTIER §6
one-liners for §§3–4, §8, §9 (merge into item 9), §12 (merge with B3). No STATUS §1 delta.

## 11. Final audit — author FINAL SHA `4139c8f1db61c884202e2176ca032beeed2d3444` (verdict ACCEPT-WITH-SCOPE)
* Diff 9875de2ff..4139c8f1d: only §0 (Result/Label/Scope/Review/Triage and the per-section export list). The §0 now leads
  with the Category-4 NULL (Assessment), gives per-section labels and inputs consistent with my pin audits, and proposes
  FRONTIER merges by mechanism; `STATUS delta: none`. Agreed.
* Final replays at the final SHA (scripts/data unchanged since pins 1 and 5): `z117_cat4_carry.c` (-Werror) diff vs
  `data/z117/cat4/carry.txt` PASS; `z117_cat4_units.py` PASS (119/1679/2783 tests; 5569 | B_938). `git diff --check
  69ca37b9c..4139c8f1d` PASS. Branch adds only `notes/z117/CAT4.md`, `scripts/z117_cat4_{carry.c,units.py}`,
  `data/z117/cat4/carry.txt`; no master files touched.
* `D/ISSUE-CAT4` (old-note typo, GEOMETRY_ES.md §4.2: `v_p(u_i) ≤ −1 ∀i` should read `≥ −1`): CONFIRMED by the example
  4/5 = 1/2+1/4+1/20 ↦ u = (2/5, 4/5, 4) with valuations (−1, −1, 0); a dated `> **Erratum (z117):**` line at export.

**Overall verdict on lane CAT4: ACCEPT-WITH-SCOPE.**
* **Category-4 outcome: NULL (Assessment).** No implication "standard open conjecture ⟹ ES (or ES for large primes)" was
  found or claimed. No CLAIMED file was warranted. The screening covered (with explicit formulations and kill reasons)
  AAC, Vandiver, Stark/Brumer–Stark, Greenberg, class-group torsion, Cohen–Lenstra/Malle, Hooley/Ford Δ, Chowla least
  prime, Artin, Erdős–Szemerédi, Cramér, Hardy–Littlewood/Bateman–Horn/Schinzel, Liouville-Chowla, GEH, pair correlation,
  Lehmer, GGP/Waldspurger, Sato–Tate/QUE/subconvexity, Littlewood, McMullen, Furstenberg, Markoff, Hall/Szpiro/abc,
  Schanuel/log-forms/Lehmer measure, BM/fibration/strong approximation/Campana–Darmon, binary Goldbach, Zaremba/
  Bourgain–Kontorovich, Lonely Runner, zero-sum (Davenport/Gao/Reiher), PFR/Graham, Erdős–Turán, CHM/Coleman–Oort,
  Poonen–Rains/Bloch–Kato, Grothendieck periods/DML/Morton–Silverman, plus the excluded-by-remit row.
* **Scoped results accepted** (labels as in the author's §0): §§2–4 (inverse-carry moments and Theorem (4); METHOD-CX),
  §7 (mixed-ψ higher-weight genus cone; BARRIER-SCOPED, closes the Z60_SIGNED §4.1 question for e ≠ 0), §8 (finite-order
  Darmon approximation; METHOD-CX), §9 (marginal-quotient windows; rel. z111/z84 inputs not re-audited), §12 (thin-
  semigroup decoder fibres; PROVED rel. Bombieri–Pila / CONDITIONAL on 2-torsion), §13 (genuine holomorphic
  integral-weight signed proxies; BARRIER-SCOPED). Novelty of (4) and §12's unconditional bound unverified against the
  Fermat-quotient / modular-hyperbola literature (flagged in the note).
* **Refutation recorded by the reviewer** (CERTIFIED, `hzero.c`): the thin family H has prime zeros (13, 17, 29, 37, 53,
  97, …, 409, 577, 5569, 9601, 23929, …) at which AAC holds, so no localization of the AAC moment onto H exists; the
  author adopted this (note §1 F4 row, §6 W6).
* **Leads inventory (all retired by the author, concurred):** W1 étale-BM (dup. BRAUER_TWISTS), W2 Lehmer/decoders
  (dup. NORMFORM_CUBIC, ADD §7), W3 Littlewood, W4a–c Chowla/Artin/Liouville, W5 Furstenberg, W6 AAC, W6b Vandiver, Stark,
  W7 McMullen/Markoff, Lonely Runner, Hensley/Bourgain–Kontorovich, zero-sum/additive, motivic/dynamics. Open residue:
  half-integral pure-cusp signed proxies; non-termwise (global) cancellation; prime-only validity.
* **Export triage (reviewer proposal):** WAVES z117 CAT4 NULL line; FRONTIER §4 item 1 (z60 sentence) updated by §7 and
  §13; FRONTIER §7 open-item list updated; FRONTIER §6 one-liners merged by mechanism for §§3–4, §8, §9 (→ item 9),
  §12 (→ B3 line); GEOMETRY_ES §4.2 erratum. No STATUS §1 change.
