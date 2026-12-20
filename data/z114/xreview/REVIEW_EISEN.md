# REVIEW_EISEN — cross-lab live hostile review of EISEN (z114)

Reviewer: REISEN (Claude Opus 5.5), cross-lab to EISEN (GPT Astra). Branch `side-agent/z114-reisen`.
Investigator: EISEN, branch `side-agent/z114-eisen`, worktree `…-agent-worktree-0018`. Base `e45deb18`/`063c7bff`.
Scope of review: EISEN's PUBLIC work only (D/EISEN.live, .leads, .ready, .done, committed `notes/z114/EISEN.md`).
Replays: `D/REISEN-scratch/` (D = `.pi/side-agents/campaign-z114`), pure Python + sympy, single engine (mine),
independent of EISEN's code. Reviewer-originated mathematics is marked **[REISEN, unverified by author]**.

**Status: IN PROGRESS** (pin 1 `c78efb3b7` reviewed 19:28 UTC; pin 2 `a6279bd32` reviewed 19:55 UTC).

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 19:24 | `c78efb3b7a8298b018b798e6e34fdcb0736671ea` | §§1–4: q-Burau/positive-word selector, H-cost dictionary, Raney transducer + Farey split, global tests (degree, first-return pressure, descents) | **ACCEPT-WITH-FIXES** (§6.1); fixes 1–3 applied in pin 2 |
| 19:49 | `a6279bd327030a1247eb03acbffea8b15a553c95` | §§5–7: theta-quotient winding ν on Θ=Γ(2)∩Γ₀(p) (primitive, (−1)^ν=χ), Type II ⟺ ν=1 on paired positive cone, signed three-run sign forcing, nilpotent-quotient positivity at ν=1 (true even at 4545) | **ACCEPT-WITH-FIXES** (§6.2) |

## 2. Live critiques (summary; full text in D/EISEN.review)
* #1 19:02 — q-Burau degree claim REPLAYED; ∞-jet of Σ_{χ=−1}1/c_A is the graded signed count (tautology);
  no telescope of plain reciprocal sums at p=5,13,17; abelianisation principle; F-screens incl. n=105.
* #2 19:05 — Farey-parent split REPLAYED (4700/4700); at h=2 the split is the B2 event verbatim; (R2.3 "signs do not
  recurse" was WRONG in letter — conceded in #3.)
* #3 19:08 — sign recursion via QR is Jacobi-by-Euclid = the (J)32 digit dictionary; "global forcing" must state its object;
  105 falsifier.
* #4 19:11 — transducer generating functions: low coefficients = enumeration, poles = asymptotics (B3); only a numerator-
  degree bound bridges them → author killed it (reduced degrees 64, 162). Base-point vs trace leak.
* #5 19:14 — scale barrier for "spectral inequality at z≈1/log p" with negative-loop counts by length at 409, 5569, 26881,
  102001 (author: mean first-return cost >4 at criticality, retired).
* #6 19:20 — H≤3 dictionary replayed (involution cases c=2p, 15p); Fricke symmetry of χ; descent variants need controls.
* #7 19:24 — (2,2) balanced loops: χ=−1 does NOT select Type II (explicit 409: [[14,3],[1227,263]]); R7.3 sub-claim
  corrected by me the same minute.
* #8 19:32 — F2 falsifier: balanced family with 8|M empty exactly at 11, 17, 131, 241 (exhaustive).
* #9 19:51 — all-odd/Γ(2) dictionary replayed (labels and matrix level); bounded-depth iterated integrals syllable-blind on
  unrestricted words (author: but class-3 exact on positive words — accepted).
* #10 19:55 — pin-2 review summary; reflection kill of the |J| contour confirmed.
* #11 19:57 — Cantor/Newhouse route: real-parameter test (works for real p, 625, 4545 ⇒ cannot give Type II); depth is the
  whole problem; Hall/Astels literature.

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

### 6.2 Pin 2 — `a6279bd32` (notes §§5–7, scripts/z114_eisen_theta.py, data/z114/eisen/theta.txt)
**Claims and labels.** Thm 5.1 (PROVED rel. classical theta/η/λ identities): J=(θ₃(z)/θ₃(pz))² is a modular unit on
Θ=Γ(2)∩Γ₀(p); its period ν:Θ→ℤ is onto, (−1)^ν=χ, 12ν=Φ∘f−Φ∘g+2(e∘f−e∘g). Thm 6.1 (PROVED): Type II tuple ⟺ γ in the
paired positive cone C with ν=1 ⟺ ν=1 with signed three-run words on both sides (signs then forced positive).
Thm 7.1 (PROVED): for each fixed class c some ν=1 element has positive-form images in N_c×N_c; true also at n=4545 where
Type II is empty. Triage NULL, STATUS delta none.

**Replays.**
* Author replays (§4, both scripts) byte-identical on a6279bd32.
* **Independent numerical winding** (mine, `wind.py`, `wind2.py`: direct θ₃ q-series, path z₀ → γz₀ via a vertical–
  horizontal–vertical path at height max Im+0.5, 12 000–18 000 steps, phase-increment tracking, endpoint invariance
  checked): p=17: 12 random words in Θ (all ν=0 numerically and by (5)); both Type II elements ν=1.000000; their product
  ν=2, ratio ν=0; the proof's χ-nontrivial element [[5,6],[34,41]] ν=−1. p=41: five Type II elements ν=1, product 2,
  ratio 0, proof element [[13,16],[82,101]] ν=−1. Formula (5) (my own Dedekind-sum Φ and Euclid exponent sum e) and the
  parity (−1)^ν=(d/p) agree in every case.
* Three-run law Φ(A^uB^vA^w)+2(u+v+w)=3(sgn u+sgn v+sgn w): 400 random signed (u,v,w), |·|≤9, 0 failures (`phichk.py`).
* Type II tuple counts by my exhaustive balanced-family enumerator (`f2bal.py`, 4|M): 105:3, 409:14, 3361:4, 4545:0,
  625:0 — equal to theta.txt. 8|M: 0 at 11, 17, 131, 241 (equals theta.txt "8-II" column where listed).
* Primitivity proof read line by line: G=J^{1/r} single-valued iff ν(Θ)⊂rℤ; G∈ℚ(λ,j(pz)) by rational linear algebra on
  q-expansions; λ, j(pz) ∈ ℤ((q)) so G∈Frac ℤ_ℓ[[q]]; integral over the integrally closed ℤ_ℓ[[q]] (root of X^r−J) ⇒
  ℤ-coefficients ⇒ r|4; χ≠1 ⇒ ν takes odd values ⇒ r odd ⇒ r=1. **Correct.** (Not replayed: the cusp-order/divisor claim
  "(p−1)/2 at the two cusps over 1"; it is not used by the primitivity argument. The 4545 extension of Thm 5.1/7.1 is
  asserted with a sketch only.)

**Hostile findings / fixes required.**
1. *Wording of Result line.* "the primitive period is forced" invites misreading as forcing progress. ν onto ℤ only says
   ν=1 elements exist — they form an entire coset of ker ν, almost none in C. Suggested: "ν is onto ℤ (PROVED); Type II ⟺
   ν=1 inside the paired positive cone (PROVED); bounded-class unipotent positivity at ν=1 holds at every level incl.
   4545, so it forces nothing."
2. *Where the gap now sits [REISEN, unverified by author].* C∩{ν=1} is finite (= Type II tuples, a polylog count) inside
   an infinite coset. Positivity is invisible to every finite quotient (any coset of a finite-index normal subgroup has
   positive representatives) and, by Thm 7.1, to every fixed nilpotent quotient of the pair (f,g). Hence any argument
   whose inputs factor through finite or bounded-class unipotent quotients of Θ under (f,g) — Massey products, bounded-
   depth iterated (Shimura) integrals, LCS quotients, ℓ-adic Eisenstein completions — proves the same conclusion at
   4545, where it is false. This is the sharpest scoped closure of the board gap available in this lane and should be
   stated in §0 as BARRIER-SCOPED (proposed FRONTIER §6 line), not left implicit in "Remaining gap".
   *Correction accepted (author 19:52):* my R9.2 "bounded-depth iterated integrals are syllable-blind" holds on
   unrestricted words of Θ; on **positive** words the class-3 Magnus variance is an exact single-block test (§7). The
   non-nilpotent ingredient is positivity itself.
3. *(5)'s two analytic inputs* (θ multiplier on Γ₀(4), η transformation) are classical; cite a source (e.g. Shimura 1973 /
   Knopp, *Modular Functions in Analytic Number Theory*, ch. 4) at the theorem.
4. *F-screens.* F1 (χ trivial at m², and 625 has 0 tuples) and F3 (4545: 0 Type II, χ≠1) are used correctly — Thm 7.1 is
   explicitly self-falsified as a forcing step at 4545. F2: 8|M family empty at 11,17,131,241 (both engines). Good.
**Verdict pin 2: ACCEPT-WITH-FIXES** (no mathematical error found; fix 1 wording, fix 2 promote the scoped barrier, fix 3 cite).
