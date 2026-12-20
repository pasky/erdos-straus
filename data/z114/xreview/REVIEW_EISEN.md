# REVIEW_EISEN — cross-lab live hostile review of EISEN (z114)

Reviewer: REISEN (Claude Opus 5.5), cross-lab to EISEN (GPT Astra). Branch `side-agent/z114-reisen`.
Investigator: EISEN, branch `side-agent/z114-eisen`, worktree `…-agent-worktree-0018`. Base `e45deb18`/`063c7bff`.
Scope of review: EISEN's PUBLIC work only (D/EISEN.live, .leads, .ready, .done, committed `notes/z114/EISEN.md`).
Replays: `D/REISEN-scratch/` (D = `.pi/side-agents/campaign-z114`), pure Python + sympy, single engine (mine),
independent of EISEN's code. Reviewer-originated mathematics is marked **[REISEN, unverified by author]**.

**Status: IN PROGRESS** (pin 1 `c78efb3b7` reviewed 19:30 UTC).

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 19:24 | `c78efb3b7a8298b018b798e6e34fdcb0736671ea` | §§1–4: q-Burau/positive-word selector, H-cost dictionary, Raney transducer + Farey split, global tests (degree, first-return pressure, descents) | **ACCEPT-WITH-FIXES** (§6.1) |

## 2. Live critiques (summary; full text in D/EISEN.review)
* #1 19:02 — q-Burau degree claim REPLAYED; ∞-jet of Σ_{χ=−1}1/c_A is the graded signed count (tautology);
  no telescope of plain reciprocal sums at p=5,13,17; abelianisation principle; F-screens incl. n=105.
* #2 19:05 — Farey-parent split REPLAYED (4700/4700); at h=2 the split is the B2 event verbatim; χ_p signs do not
  recurse to child loops.

## 3. Independent replays
| claim | script | result |
|---|---|---|
| #R(γ_A) = r(p/A)−1 = deg_∞ c_A(q), monic, positive, c_A(1)=p | `lr.py 409 8` | confirmed for A≤8 and all r≤3 words at 409 |
| U_p, G_p have no telescoping closed form | `usum2.py 5 13 17` | denominators = product of all distinct c_A |
| split identity h_A = 1+h_b(t)+h_d(s), inequalities, χ(A)=χ(bs) | `split.py 409 577 1201 2521` | 4700/4700, 0 failures |
| at h_A=2 exactly one of s=1, t=1 | `split3.py 409 577 2521 15121` | confirmed (8+8, 14+14, 7+7, 21+21) |

## 4. Reviewer lemmas [REISEN, unverified by author]
* **Abelianisation principle.** χ_p is an F₂-character of Γ₀(p)/±1; any group relation among loops informs χ only
  via its F₂-abelianisation. Hence non-abelian *relations* add nothing to the F₂ route of `Z63_EUCLID.md` for the
  sign predicate; only non-relational structure (gradings, valuations, positivity) can.
* **χ-blind generation needs near-full span.** An argument that works for every nonzero ψ ∈ H¹(Γ₀(p)/±1;F₂)
  vanishing on a known set K needs span(L₃-loops ∪ K) = H₁, i.e. codim span K ≤ |L₃(p)| ≍ log²p inside dimension ≈ p/6.
  (Author's correction accepted: χ-specific arguments escape this, but fall under Z63 Prop E3.)

## 5. Verdict
Pending.

## 6. Pin reviews

### 6.1 Pin 1 — `c78efb3b7` (notes/z114/EISEN.md §§0–4, scripts/z114_eisen_raney.py, data/z114/eisen/raney.txt)
**Claims and labels.** Result: a two-sided positive-word cost detects five-slice certificates as short negative
based returns; neither a degree-≤3 numerator nor a first-return mean at criticality forces them. Label PROVED
(elementary §§1–2) / EVIDENCE (§3). Triage NULL, STATUS delta none. **Scope is honest**: no forcing, no ES claim.

**Replays.**
* Author replay (§4) reproduced byte-identically (`diff` empty; python-flint, 3.14, ulimit 0.9 GB).
* Independent (mine, HJ engine, no transducer): the transducer coefficients [z²]F = #{χ=−1, h=1} and
  [z³]F = 2·#{χ=−1, h=2} agree at all ten primes in raney.txt (17, 41, 73, 193, 241, 409, 577, 2521, 3361, 5569):
  predicted (z², z³) = (2,4), (4,4), (0,16), (0,20), (2,12), (0,16), (0,36), (0,8), (0,16), (0,32) — exact match.
* H≤3 dictionary (§1) by brute enumeration of all X = L^a R L^b (R L^c), exponents < 160, at p=409 (`hcost.py`):
  negative H≤3 loops have label set = negative L₃(409) (8 labels, 16 loops, 8 of them with c ∈ {2p, 15p} via the
  involution) — consistent with "up to (X′)ᵀ".
* Split identity, inequalities, χ(A)=χ(bs), additivity of h: 4700/4700 at 409, 577, 1201, 2521 (`split.py`). At h=2
  exactly one of s,t equals 1 (`split3.py`) — the tied-divisor event, as the note now says.
* Sinks: 5569/938 = [[6,16,10,6]], 409/84 = [[5,8,3,4]], both χ=−1, h=3 (lengths of ±A, A⁻¹ checked).
* Split proof step "d > st/b ≥ s+t−b" ⟺ (b−s)(b−t) ≥ 0 ✓.

**Hostile findings / fixes required.**
1. *Programme scope (most important for the director).* The board gap was *nonlinear / non-abelian Eisenstein cocycles at
   level p* (iterated Shimura integrals, Massey products, lower central series of Γ₀(p), Merel/Mazur completion). Pin 1
   computes **none** of these. It (i) dismisses relation-based routes by the abelianisation argument (§0, one sentence;
   originally REISEN #1 R1.4 — attribute or prove it in the note) and (ii) studies a universal *non-Eisenstein* positive-word
   grading (MGO q-rationals / Burau; Raney transducer). The note must say explicitly that the Eisenstein-cocycle gap is
   **narrowed, not closed**: what remains is a *sum/trace-type identity* of non-abelian functions over all loops in which
   short negative loops dominate (fable R4's formulation); §3 tests one instance (based transfer resolvent) and kills it.
2. *Degree argument over ℚ (§3 bullet 1)* is convoluted. Clean version: if P/Q is the reduced form over ℚ with primitive
   integer P, Q and Q(0)=1, its reduction mod ℓ represents the same function, so the reduced numerator mod ℓ has degree
   ≤ deg P. Hence 64 and 162 are *lower bounds* over ℚ, which is all the kill needs. State it that way.
3. *Citation:* Raney, "On continued fractions and finite automata", Math. Ann. 206 (1973) 265–283 — give it; MGO q-rationals
   are cited, good.
4. *§1 "suffices for ES"* — cite DEDEKIND_ES Cor 4.6 / Thm 4.5 at that sentence (h=2 negative ⇒ interior five-slice ES at
   p ≡ 1 (8); h=1 via p+1). Present.
5. *H-cost dictionary statement*: say "∃ negative X with H≤3 ⟺ ∃ negative A with h≤2", as written — correct; and note the
   count identity [z³]F = 2·#… replayed independently (above).
**Verdict pin 1: ACCEPT-WITH-FIXES** (fixes 1–3 textual; no mathematical error found).
