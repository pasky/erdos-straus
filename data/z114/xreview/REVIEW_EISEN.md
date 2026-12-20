# REVIEW_EISEN — cross-lab live hostile review of EISEN (z114)

Reviewer: REISEN (Claude Opus 5.5), cross-lab to EISEN (GPT Astra). Branch `side-agent/z114-reisen`.
Investigator: EISEN, branch `side-agent/z114-eisen`, worktree `…-agent-worktree-0018`. Base `e45deb18`/`063c7bff`.
Scope of review: EISEN's PUBLIC work only (D/EISEN.live, .leads, .ready, .done, committed `notes/z114/EISEN.md`).
Replays: `D/REISEN-scratch/` (D = `.pi/side-agents/campaign-z114`), pure Python + sympy, single engine (mine),
independent of EISEN's code. Reviewer-originated mathematics is marked **[REISEN, unverified by author]**.

**Status: FINAL** — author .done 21:46 UTC, final author SHA `0f5723c385938cbabd0b9bfc804d6c8468d9b334` audited 21:47 UTC (pin 1 `c78efb3b7` reviewed 19:28 UTC; pin 2 `a6279bd32` reviewed 19:55 UTC; pin 3 `ca3cb6c87` reviewed 20:23 UTC; pin 4 `6369f44b9` reviewed 20:43 UTC; pin 5 `f97798667` reviewed 20:55 UTC; pin 6 `85896bfac` reviewed 21:14 UTC; stable candidate `a7dbd3e88` reviewed 21:17 UTC; final math pin `7a7ead662` reviewed 21:22 UTC).

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 19:24 | `c78efb3b7a8298b018b798e6e34fdcb0736671ea` | §§1–4: q-Burau/positive-word selector, H-cost dictionary, Raney transducer + Farey split, global tests (degree, first-return pressure, descents) | **ACCEPT-WITH-FIXES** (§6.1); fixes 1–3 applied in pin 2 |
| 19:49 | `a6279bd327030a1247eb03acbffea8b15a553c95` | §§5–7: theta-quotient winding ν on Θ=Γ(2)∩Γ₀(p) (primitive, (−1)^ν=χ), Type II ⟺ ν=1 on paired positive cone, signed three-run sign forcing, nilpotent-quotient positivity at ν=1 (true even at 4545) | **ACCEPT-WITH-FIXES** (§6.2); fixes 1, 3 applied in pin 3, fix 2 partly (narrowed scope accepted) |
| 20:06 | `ca3cb6c871ae405c2890870ee06118e87ec43423` | §§8–9: acyclic Farey overlay ⇒ paired-positive based loops with ν-semigroup of gcd 1 at every prime p≡1 (4), odd ν ≪ p log²p; depth/contact dictionary; 4545 min odd ν = 3 | **ACCEPT-WITH-FIXES** (§6.3); fixes 1–3 applied in pin 4 |
| 20:41 | `6369f44b96bd01ef3f6e506fc9d43a480e7a5d3c` | §§10–11: flow dual (min ν(C) = max k with Ω−kα nonnegatively carried); odd ν ≪ p^{2/5}log³p via directed switch distance, circulation (9), bad-slit count, Cantor anchors, congruence expansion | **ACCEPT-WITH-FIXES** (§6.4); fixes 1, 3 applied in pin 5 (floor sentence added; citation pending) |
| 20:52 | `f9779866754d41d31e7795658d2949c46fdd62b5` | §12: cap improved to odd ν ≪_ε p^{3/10+ε} by longest-path heights on marked segments, transition table, band argument, divisor-bound exceptions | **ACCEPT-WITH-FIXES** (§6.5); label fix applied in pin 6 |
| 21:12 | `85896bfacbb3efca67eb1a0f980909beb403ff3b` | §13: holomorphic-period LP M = m/r − 1; second portal β and W₄; X₀(p)-pullbacks (W₄-even) give ≤ m/2−1, so cannot certify Type II | **ACCEPT-WITH-FIXES** (§6.6); fixes 1–2 applied in a7dbd3e88 |
| 21:15 | `a7dbd3e88e3926d88229821c9b8dd6d1ddd762a8` | stable candidate: §0 rescoped (Triage BARRIER-SCOPED for §13), normalised real relative cap, mixed-sign perturbation criterion (13) | **ACCEPT** (§6.7) |
| 21:20 | `7a7ead6626bc03955822ea6cd09943a7e6ebc355` | final math pin: §13 single sign period (S₃ deck sign projection; α−β primitive nonseparating hexagon cycle) | **ACCEPT** (§6.8) |
| 21:24 | `0f5723c385938cbabd0b9bfc804d6c8468d9b334` | FINAL: text-only (Review line, F2–F4 rows incl. 8-Type-II empty at 11,17,131,241 and 4545 min odd 3, "superseded" at Thm 11.1) | **ACCEPT** (§6.9) |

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
* #12 20:03 — odd-ν existence is not ν=1; 4545 control requested → author's witness ν=3 at 4545 replayed independently.
* #13 20:25 — flow dual is LP duality (controls 4545, squares); **correction**: J ≡ H_m(λ) mod p (Hasse polynomial, not its
  inverse), replayed at 5, 13, 17; Mazur transfer must be sourced.
* #14 20:35 — sublinear odd ν is a cap (B3 regime); citations; consolidate.
* #15 20:58 — tail-swap of ν=2 returns correct but 4545 has ≥118 ν=2 contacts and no ν=1 (replayed): primality must enter at
  the meeting step; #16 21:03/21:08 — intersection-rank needs 4545 control; holomorphic LP is re-encoding unless an explicit
  extremal differential is exhibited (author then proved the W₄/S₃ cap, §13).

## 3. Independent replays
| claim | script | result |
|---|---|---|
| #R(γ_A) = r(p/A)−1 = deg_∞ c_A(q), monic, positive, c_A(1)=p | `lr.py 409 8` | confirmed for A≤8 and all r≤3 words at 409 |
| U_p, G_p have no telescoping closed form | `usum2.py 5 13 17` | denominators = product of all distinct c_A |
| split identity h_A = 1+h_b(t)+h_d(s), inequalities, χ(A)=χ(bs) | `split.py 409 577 1201 2521` | 4700/4700, 0 failures |
| at h_A=2 exactly one of s=1, t=1 | `split3.py 409 577 2521 15121` | confirmed (8+8, 14+14, 7+7, 21+21) |
| negative-loop counts by HJ length (scale table) | `rdist.py` | 409, 5569, 26881, 102001 (see #5) |
| H≤3 dictionary (brute enumeration) | `hcost.py 409 160` | labels = negative L₃(409) |
| (2,2) balanced loops: sign vs 4∣mn | `bal22*.py` | 4∣mn ⇒ χ=−1 always; converse fails |
| 8∣M family empty at E₈ primes; Type II counts | `f2bal.py` | 0 at 11,17,131,241; 105:3, 409:14, 3361:4, 4545:0, 625:0 |
| all-odd ⟺ Type II (labels, matrices) | `allodd.py`, `allodd2.py` | 17, 241, 409, 2521: exact |
| winding formula (5), ν=1 on Type II, ν=−1 proof element | `wind.py`, `wind2.py` | p=17, 41: all agree (numerical path integration) |
| three-run Φ law | `phichk.py` | 400/400 |
| 4545 ν=3 witness; 15 contact lines | `w4545.py`, `chkcontacts.py` | all verified |
| potential (8) monotone; no common slit crossed | `potential.py` | p=13, 17: 2115 crossings, 0 failures |
| cusp peripheral ν | `cusps.py` | 0,0,±(p−1)/2,0,0,∓ at 13,17,29,41 |
| J ≡ H_m(λ) mod p | `hasse.py` | 5, 13, 17 |
| ν=2 contacts at 4545 | `nu2.py` | 118 (q≤1500), no ν=1 |
| §12 transition table | `table.py` | p=17: 1149 f + 2452 g transitions, 0 mismatches |
| IFS pressure, U/W₄, elliptic coset rep | inline mpmath / python | 1.0106563 > 1; checked at 13…5569 |

## 4. Reviewer lemmas [REISEN, unverified by author]
* **Abelianisation principle.** χ_p is an F₂-character of Γ₀(p)/±1; any group relation among loops informs χ only
  via its F₂-abelianisation. Hence non-abelian *relations* add nothing to the F₂ route of `Z63_EUCLID.md` for the
  sign predicate; only non-relational structure (gradings, valuations, positivity) can.
* **χ-blind generation needs near-full span.** An argument that works for every nonzero ψ ∈ H¹(Γ₀(p)/±1;F₂)
  vanishing on a known set K needs span(L₃-loops ∪ K) = H₁, i.e. codim span K ≤ |L₃(p)| ≍ log²p inside dimension ≈ p/6.
  (Author's correction accepted: χ-specific arguments escape this, but fall under Z63 Prop E3.)

## 5. Overall verdict (final text `0f5723c38`; math unchanged since `7a7ead662`)
**ACCEPT as scoped.** No ES, Type II, eventual-ES or forcing claim is made, and none is supported. No CLAIMED item.
What the lane established (labels as in the note; my audit status in brackets):
1. *Dictionaries (PROVED, elementary)* — q-Burau/MGO degree = HJ length − 1; Raney two-sided cost H≤3 ⟺ negative h≤2 (five-slice);
   Farey-parent split h_A = 1+h_b(t)+h_d(s); all-odd/Γ(2) three-run form of Type II. [all replayed independently]
2. *θ-winding (PROVED rel. classical θ/η/λ identities)* — ν onto ℤ, (−1)^ν=χ, formula (5); Type II ⟺ ν=1 on the paired-positive
   cone; signed three-run words with ν=1 are forced positive. [(5) replayed by direct numerical winding at p=17, 41]
3. *Positivity realised (PROVED)* — ν-semigroup of actual paired-positive based loops has gcd 1 at every prime p≡1 (4) (Thm 8.1);
   cap odd ν ≪_ε p^{3/10+ε} (Thms 11.1/12.1, rel. congruence expansion). [proof read; potential monotonicity, transition table,
   cusp periods, IFS pressure replayed; Step-2/band geometric counting accepted on reading only]
4. *Scoped barriers (PROVED)* — (i) bounded-class unipotent positivity at ν=1 and actual odd positive ν=3 both occur at 4545, which
   has no Type II (so neither forces); (ii) exact LP duality M = m/r − 1 and **every real relative-period functional factoring
   through (X₀(p), cusps)** (more sharply: with zero S₃-sign projection) is capped at m/2−1 < m−1, so level-p real periods /
   modular symbols cannot certify Type II in that duality. [read and checked; W₄ / elliptic representatives verified numerically]
5. *Kills (EVIDENCE, exact single-engine + my replays where noted)* — reduced numerator degrees 64/162 at 17/41; critical first-return
   mean >4 at 409, 5569; descents sinks 938@5569, 84@409; P=1 front (min ν 2/3/8 at 17/241/257); |J|-contour reflection kill;
   (2,2)-balanced sign selection fails (409: [[14,3],[1227,263]]) [replayed].
**On the board gap** ("nonlinear / non-abelian Eisenstein cocycles at level p"): narrowed, not closed. Closed in scoped form:
relation-based routes (abelianisation), fixed-class unipotent positivity (4545), real level-p period functionals in the flow
duality (W₄/S₃ sign). Open: ℓ-adic/mod-ℓ Eisenstein-ideal functionals, genuinely nonlinear functionals, third-kind differentials,
and any argument outside the LP. Merel's completion, Massey products and analytic iterated Shimura integrals were not computed
(the note says so). The remaining gap is the minimum ν=1 — B2 in a new costume.
**Triage agreement:** NULL for ES; BARRIER-SCOPED for §13 (+ the 4545 controls) → one FRONTIER §6 line (draft in §7). STATUS: none.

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

### 6.3 Pin 3 — `ca3cb6c87` (notes §§8–9; theta script/data extended)
**Claim.** Thm 8.1 (PROVED, internal): at every prime p≡1 (4) the based paired-positive returns (actual free-group
positivity of f and of (g)⁻¹, not a quotient) have ν-values generating a numerical semigroup of gcd 1, with an odd value
≪ p log²p. Type II ⟺ 1 ∈ ν(C) (Thm 6.1), i.e. ⟺ the numerical semigroup ν(C) is all of ℕ≥1. §9: even-digit contact
dictionary; at 4545 the minimal odd positive period is exactly 3.

**Proof audit (read step by step; my own re-derivations marked).**
* *Potential (8) monotonicity.* Re-derived [REISEN]: with v = γx+δy (γδ<0), w = αx+βy (α,β>0), replacing x by x+y gives
  |det(v,x+y)| = |det(v,x)|+|det(v,y)| and |det(w,x+y)| = ||det(w,x)|−|det(w,y)||. The colour bookkeeping is the crux and
  it checks: between consecutive slits, if exactly one endpoint changes, the changed one is the colour-0/∞ endpoint
  (replacing the colour-1 endpoint produces a non-slit 0–∞ edge). For f-slits that endpoint is the SOURCE (numerator of P
  increases); for the REVERSED g-slits it is the TARGET (denominator decreases). So both travels increase P — this is
  exactly why the g orientation must be reversed. The both-change case is as stated. Primitive-column scaling
  det(s,(r,ps₀)) = det(Ds,(r,s₀)) ✓.
  *Independent numerical check* (`potential.py`, exact Fractions, Farey edges to denominator 30, geodesic crossings ordered
  by real part): p=13: 200 private f-slits (836 crossings) + 200 private g-slits (54 crossings); p=17: 250 + 250 (1156 + 69
  crossings): P strictly increasing in every case; no common slit is ever crossed by a private one.
* *Acyclic ⇒ dual strongly connected.* The sink-union argument is correct: ∂∂U=0 forces zero net frontier endpoints on
  each boundary circle; all private arrows at circle 1 are outgoing and at circle 2 incoming, so the frontier avoids both
  circles, is a consistently oriented interior cycle balanced at crossings, hence contains a directed primal cycle. ✓
* *Generation and ν(π₁Z)=ℤ.* Directed returns of a strongly connected digraph generate π₁ of its underlying graph ✓;
  dual graph surjects on π₁(Z) (regions are convex disks) ✓. ν(Θ) = ν(π₁Z) + Σ ℤ·ν(peripherals in the two trees); this
  needs the peripheral values, which **now carry weight** (they were unused in pin 2). Replayed [REISEN] by formula (5)
  (validated numerically in §6.2) on the Θ-stabilisers of the six cusps F0, F∞, F1, G0, G∞, G1 at p=13, 17, 29, 41:
  ν = 0, 0, +(p−1)/2, 0, 0, −(p−1)/2 (widths 2p,2p,2p,2,2,2) (`cusps.py`). So each boundary circle carries ∓(p−1)/2 ∈ ν(π₁Z)
  and ν(π₁Z)=ℤ ✓.
* *Returns lie in C.* First/last letters forced because both base B-slits ([1,∞],[∞,−1]) are common (D-images [p,∞],
  [−p,∞] are Farey slits) ✓; pure powers impossible: f=A^k needs p|k and then g=A^{k/p}, not an inverse-letter word ✓.
* *Size bound.* Σ_{j<p} τ(j)τ(p−j) ≪ p log²p (Ingham) ✓; reduction of crossing orbits to ad+bc=p accepted on reading.
* *Contacts.* All 15 `contact` lines (the 14 (★)-zero primes with ν=1 and 4545 with ν=3) re-verified with my own fast
  Dedekind-sum Φ and Euclid exponent sum (`chkcontacts.py`): det 1, Θ-membership, ν as claimed, Jacobi −1. Author replay
  byte-identical.

**Hostile findings / fixes.**
1. State in Thm 8.1's proof that it uses Thm 5.1's cusp orders (0 over 0,∞; ±(p−1)/2 over 1) — now load-bearing.
2. Make the reformulation explicit: Type II ⟺ the numerical semigroup ν(C) equals ℕ≥1; Thm 8.1 gives only "gcd 1 and
   finite Frobenius number". 4545 (min odd 3) shows the semigroup statement is level-agnostic in kind; what is missing is
   the **minimum**, a shortest-path/B2 statement. Theorem 8.1 is a genuine structural lemma (positivity is realised, not
   just in quotients) but does not move B2.
3. F-screens for Thm 8.1: F1 — at odd squares χ≡1 so ν(Θ)⊂2ℤ and the gcd-1 conclusion FAILS (good: T1-sensitive through
   primitivity). F3 — at 4545 ν(C) ∋ 3; whether its gcd is 1 is not stated; harmless. F2 — the 8/p family has no ν-
   characterisation here; not applicable since nothing is forced. Add one line saying so.
4. Proposed triage: keep NULL for ES; the exportable item is one FRONTIER §6 BARRIER-SCOPED line (see §7 below).
**Verdict pin 3: ACCEPT-WITH-FIXES** (proof checked; no error found; fixes are statements of dependence and scope).

### 6.9 Final SHA audit — `0f5723c38`
* `git diff --stat 063c7bff1 0f5723c38`: exactly the five assigned files (note, two scripts, two data files; 891 insertions);
  `git diff --check` clean; tracked tree clean (only untracked `.pi/`).
* §4 replays on the final SHA (ulimit −v 900000; uv offline): raney.txt and theta.txt byte-identical.
* Text diff vs 7a7ead662 applied my nits (a)–(c); no mathematical change.
* Post-pin lead lines 21:28–21:46 in D/EISEN.leads (odd θ-product differential saturating the odd cap; K₄(2u,2v,2w,2t)=p legs;
  "even attainment in (13) is Type II or K₄"; strict-interlacing retirement) are **NOT reviewed** and are not in the note —
  treat as unaudited leads only.
**Final verdict: ACCEPT** (scope as in §5).

## 7. Reviewer's proposed export (for the director; the author's note §0 is authoritative for its own delta)
* **STATUS:** no change (no forcing, no ES progress). Agree with author's Triage NULL.
* **FRONTIER §6, one line (BARRIER-SCOPED / METHOD-CX), draft [REISEN]:** "(z114 `notes/z114/EISEN.md`, cross-lab reviewed
  `data/z114/xreview/REVIEW_EISEN.md`) Non-abelian/theta-winding route at level p. PROVED (rel. classical θ/η/λ identities):
  on Θ=Γ(2)∩Γ₀(p) the winding ν of (θ₃(z)/θ₃(pz))² is onto ℤ with (−1)^ν=χ_p; full Type II ⟺ ν=1 on the cone of loops whose
  f- and inverse-D-conjugate words are letter-positive (signed three-run words already force positivity); at every prime
  p≡1 (4) such paired-positive based loops exist with ν-semigroup of gcd 1 (acyclic Farey overlay) and odd ν ≪ p^{3/10+ε}
  (cap). Exact LP: Type II ⟺ some holomorphic relative period functional exceeds m/2−1; every real functional pulled back from
  (X₀(p), cusps) is W₄-even and capped at m/2−1, so level-p real periods/modular symbols cannot certify Type II there. Not
  forcing: bounded-class unipotent positivity at ν=1 and actual odd positive ν (=3) both hold at 4545, which has no Type II;
  the missing step is the minimum ν=1 (B2). Not covered: ℓ-adic Eisenstein-ideal or nonlinear functionals. Positive-word gradings (q-Burau/MGO, Raney transducer) select five-slice words exactly but
  degree (64, 162 ≫ 3), critical first-return means (>4 at 409, 5569) and three descents (sinks 938@5569, 84@409) fail."
* **FRONTIER §4 checklist addition (optional, one clause) [REISEN]:** "for non-abelian/iterated-integral routes, test the
  composite control 4545 (χ≠1, no Type II) and the abelianisation principle: group relations inform an F₂-character only
  through their mod-2 abelianisation."

### 6.4 Pin 4 — `6369f44b9` (notes §§10–11; theta script adds the IFS floor)
**Claims.** Prop 10.1 (PROVED): min ν(C) = max{k : Ω−kα carried by a nonnegative integral flow on the primal digraph};
Type II ⟺ Ω−2α not carried. Thm 11.1 (PROVED rel. Selberg 3/16 / property τ, or Bourgain–Gamburd): an odd ν on C with
ν ≪ p^{2/5}(log p)³ at every prime p≡1 (4). Both explicitly scoped: no ν=1, no Type II count.

**Audit.**
* *Prop 10.1* is shortest-path/LP duality on a finite digraph with the extra input that directed circuits have ν ≥ 0
  (homogenised Φ of a cyclic positive word = 6n−2e; consistent with (6)). Correct; content-free until the flow side gets a
  structural obstruction (author agrees, §10 Scope). Required controls for any such obstruction: 4545 and odd squares (#13).
* *Thm 11.1, Step 1:* L = d(O₋) = 4·min odd ν ✓ (switches 2n+2n′=4ν, forced first/last letters). Heights h=1/2+log P/(4 log p)
  ∈[1/4,3/4] from ad₀+bc=p ✓. μ is a circulation (telescoping around regions, constant heights on boundary circles) ⇒
  Σμ Δd = 0 ⇒ Σμ|Δd| = 2Σμ(Δd)₊ ≤ 2Σμ = 2·#private slits = O(p), using Δd ≤ 1 on directed edges ✓ — the key trick is sound.
* *Step 2:* small log-P jump ⇒ bd₀ ≤ 2p/T or ac ≤ p/T via the mediant rules of §8 ✓ (re-derived); count of bad slits
  O(p log p/T) via "row line mod p determines the slit up to Θ" — accepted on reading, not replayed. Discarded adjacencies
  O(1+p log²p/T) via O(log p) chart compacts per g slit (length 2 log p+O(1) between horoballs) ✓. (11) ✓ — note it does not
  need a per-compact bound on the number of crossing g slits (some compacts near G-type cusps are crossed ~p times); only
  goodness of every crossed segment and O(1) reuse are used. Correct as written.
* *Step 3:* IFS pressure replayed independently with mpmath: Σ_{1≤j,k≤400,k≥2}[j(2k−1)+1]^{−1.6} = 1.0106563 > 1 (author's floored
  bound 1.010576549 consistent); min-derivative formula checked against the matrix product for j,k<30 (0 mismatches).
  Blocks avoid the parabolic point of φ₁ (k≥2 first), so uniform contraction/bounded distortion hold ✓. Upward/horizontal
  travel at height >2p in w crosses only f-letters A and no non-vertical g slit (g slits in the w/p chart have radius ≤1/2) ✓;
  descent reads A^{−k₁}B^{−k₂}… on the g tape with O(log p) switches by exponential growth of convergent denominators ✓.
  High-d anchors: reflection reverses all crossing directions, so reversed paths are directed paths anchor→base, lifted to
  end at O₋; then d(anchor) ≥ L−C log p by the directed triangle inequality ✓ (orientation question in the .ready: OK).
* *Step 4:* Γ(2) surjects onto SL₂(𝔽_p) (level 2 coprime to p); uniform expansion of the Schreier graphs from Selberg 3/16
  for Γ(2p) (property τ w.r.t. congruence subgroups) ✓. Cut integration gives L ≪ pT log p / p^{4/5} with T ≍ p^{1/5}log²p ✓.
* Author replays (theta incl. IFS floor, raney) byte-identical on 6369f44b9.

**Hostile findings / fixes.**
1. *Intrinsic floor:* the anchor depth C log p is built into the method (both anchor families need O(log p) switches), so the
   argument can never give L < 12 (= ν=1 via the parity gap) — not even in principle with optimal expansion. State this as
   the method's floor (the note says only "nothing here gives L<12").
2. *Scope/label:* Thm 11.1 is a CAP on min odd ν (B3 regime: expansion = equidistribution at scale), much weaker in kind
   than ν=1 and not comparable with λ(p) caps (different object: both projections positive) — the note says so; keep it out
   of STATUS; at most half a clause in the FRONTIER §6 line.
3. *Citations:* for Step 4 cite Selberg (1965) + Lubotzky, *Discrete Groups, Expanding Graphs and Invariant Measures*
   (Thm 4.3.2) for Schreier-graph expansion from the 3/16 bound; Bourgain–Gamburd is not needed for a congruence group.
**Verdict pin 4: ACCEPT-WITH-FIXES** (proof read; Step 3 numerics replayed; no error found; Step 2 counting lemma accepted
on reading only).

### 6.5 Pin 5 — `f97798667` (notes §12; no new data)
**Claim.** Thm 12.1: L ≪_ε p^{3/10+ε}, i.e. an odd ν on C with ν ≪ p^{3/10+ε}. Same scope as §11 (cap; no Type II).
**Audit.**
* *Transition table* (the six rows for f/g travel with shared s′, t′, none / s, t, none): **replayed independently** with my
  exact crossing enumerator (`table.py`, built on `potential.py`) at p=17: f travel 954 + 195 transitions, g travel 2452
  transitions — every transition matches its table row; ad+bc=p at every crossing. ✓
* *Height redesign:* longest-path count of marked segments, sources 0, all sinks set to the common maximum M ≪ T log p, then
  normalised — nondecreasing, total weight 1 per slit, constant on each boundary circle, so μ is again a nonnegative
  circulation and (9) holds; marked segments get μ ≥ 1/M ≫ 1/(T log p) ✓.
* *Exceptional count* Σ_{r≤Cp/T²} τ(r)τ(p±r) ≪ p^{1+ε}/T² ✓; with T = p^{1/10+ε} discards are o(p^{4/5}) and Step 4 gives
  L ≪ p^{1/5}·T·log p ✓ arithmetic.
* *Band argument* ("O(T log p) marked segments on any directed path"; no marked g segment and ≤2 marked f segments per band of
  log P of width <1/T): read; the case analysis is consistent with the replayed table rows, but the geometric inputs
  (geodesic equation y² = (x+a/c)(b/d−x) for the compact-visit bound, the reversed-band case) are **accepted on reading only**.
**Findings / fixes.** (1) Pure cap improvement (B3 regime); it does not change the lane's ES verdict and should not be exported
beyond a parenthesis in the FRONTIER §6 line. (2) Still owed from pin 4: congruence-expansion citation (Selberg + Lubotzky). (3)
Label the band lemma as "PROVED (author), cross-lab read, table replayed; geometric case analysis not independently replayed".
**Verdict pin 5: ACCEPT-WITH-FIXES.**

### 6.6 Pin 6 — `85896bfac` (notes §13; anchor-chart wording clarified in §11)
**Claim.** Thm 13.1 (PROVED): with r = min ν(C), m=(p−1)/2, the LP sup M of Re∫_α ω over holomorphic ω on X with
Re∫_P ω ≥ −1 on all directed source→sink paths equals m/r − 1; Type II ⟺ M > m/2 − 1. A second common edge class β and the
involution U=[[2,3],[p,(3p+1)/2]] (W₄ on X₀(4p) ≅ X_Θ via z/2) give Ω−α−β nonnegatively carried, hence I(α)+I(β) ≤ m−2:
W₄-even functionals give ≤ m/2−1, W₄-odd ≤ 1. Differentials pulled back from X₀(p) are W₄-even.

**Audit.**
* LP/duality: real functionals on H₁(X,{C_G,C_F};ℝ) = c·flux + Re∫ω (holomorphic real parts span H¹(X;ℝ), flux supplies the
  relative direction) ✓; Ω pairs to zero with every ω (dlog J ∧ ω = 0 by type, cusp regularisation by cutoff) ✓; §10 works for
  real k (no integrality gap, finitely generated cone) ✓; normalisation c=1 gives exactly the constraints I(P) ≥ −1 ✓; testing
  Ω−kα gives m ≥ k(1+I(α)) ✓.
* Portal β: every leg O→E has odd switches on each tape; total 2 would need 1−4uv = ±p, impossible for p≡1 (4) (4uv=p+1≡2 mod 4
  or 4uv=1−p<0) ✓, so each leg costs ≥4 switches = one unit of ν, hence ν ≥ #visits and Ω−α−β is carried ✓.
* U: det 1, U ≡ S mod 2 (since (3p+1)/2 is even for p≡1 (4)), DUD⁻¹ integral, the z/2 representative [[4,3],[4p,3p+1]] has det 4
  and the W₄ shape — checked numerically at p=13,17,29,41,409,5569 ✓.
* Even bound from I(α)=I(β); odd bound from I(β)=−I(α) and I(β) ≥ −1 ✓. X₀(p)-pullbacks are U-invariant since U∈Γ₀(p) ✓;
  α, β both project to −{0,∞} ✓ (read).

**Assessment — this is the sharpest scoped answer to the board gap and should be in §0.** Every real relative-period functional
that factors through X₀(p) (weight-2 cusp-form periods, the winding/modular-symbol pairing, any ℝ-linear combination — i.e. the
real shadow of the Mazur/Merel level-p package) is W₄-even and gives at most m/2 − 1 < m − 1 in this exact duality, so it can
never certify Type II here. Not covered: ℓ-adic/mod-ℓ (Eisenstein-ideal) functionals, nonlinear functionals, non-holomorphic or
third-kind differentials, and arguments outside this LP. The author's §13 says "No claim about arbitrary nonlinear uses of
level-p symbols follows" — correct.
**Fixes.** (1) Promote the X₀(p)-pullback statement to the §0 Result/Scope as the BARRIER-SCOPED outcome (it answers the lane's
charter question in exact form). (2) State explicitly that the real functional space includes c·flux, so "pullback from X₀(p)"
means pullback of relative real cohomology of (X₀(p), cusps). (3) Keep M ≫ p^{7/10−ε} as a corollary only.
**Verdict pin 6: ACCEPT-WITH-FIXES.**

### 6.7 Stable candidate — `a7dbd3e88`
* §0 now: Result includes "level-p pullbacks miss the strict period test"; Scope names exactly what §13 does not cover (ℓ-adic,
  nonlinear, third-kind, non-LP); Triage BARRIER-SCOPED (§13 only). Matches my §6.6 fixes 1–2.
* Normalised statement: any real linear functional on the relative classes factoring through (X₀(p), cusps), nonnegative on all
  P and equal to m on Ω, has value ≤ m/2 at α (cap m/2−1 after subtracting the flux) — correct restatement of the even bound.
* Criterion (13) [checked]: (⇒) average an optimiser over W₄ (U permutes directed paths and fixes C_G, C_F since U∈Γ₀(p)), even part
  attains m/2−1, odd part vanishes on every tight P (both P, W₄P tight) and has value m on α−β. (⇐) P−W₄P and α−β are absolute
  cycles; the odd projection of a separating functional is realised by an odd holomorphic differential whose relative periods on
  tight P vanish (odd ⇒ I(P)=½I(P−W₄P)=0) and are positive on α; finite path set ⇒ small perturbation stays admissible. ✓
* Expansion citation: Bourgain–Gamburd (Ann. Math. 2008) applies (Zariski-dense free ⟨A,B⟩; Θ⁺ ⊇ ker(F→PSL₂(𝔽_p)) since
  (−1/p)=1) — acceptable; my Lubotzky suggestion withdrawn.
* Replays on a7dbd3e88: theta and raney outputs byte-identical; tree clean apart from untracked `.pi/`.
**Verdict: ACCEPT** (as scoped: PROVED internal results with cross-lab proof-read and the independent replays listed in §§3, 6.1–6.6;
no ES/Type II claim; Triage BARRIER-SCOPED for §13, NULL otherwise).

### 6.8 Final math pin — `7a7ead662` (§13 addition, 8 lines)
* Deck group Γ₀(p)/Θ ≅ SL₂(𝔽₂) ≅ S₃ ✓; α−β = signed hexagon of the six common edges e_{ij} (F-type i → G-type j, i≠j) is an
  absolute cycle in the sign isotypic part, so only the sign projection of ω affects I(α)−I(β) — strengthens "W₄-even" to "zero
  sign projection" ✓ (read).
* Nonseparating: the coset of U contains the elliptic [[a,−(a²+1)/p],[p,−a]] (a even, a²≡−1 mod p) — checked at p=13,17,29,41,409:
  det 1, trace 0, ≡ S mod 2 ✓; so the induced transposition has a fixed point in the open surface, off the hexagon; an
  orientation-preserving map reversing a separating cycle would swap the two sides — contradiction ✓. Primitive ✓.
* theta replay byte-identical on 7a7ead662.
**Verdict: ACCEPT.**

## 8. Leads inventory (from D/EISEN.leads, reviewer's keep/retire opinion)
| lead | author | reviewer |
|---|---|---|
| q-deformation / Raney cost as exact selectors | keep as selector | agree (selector only; jets/degree/pressure killed) |
| Farey-parent split + sign recursion | keep for global attempt | retire as forcing (h=2 ⟹ tied divisor; signs = (J)32 dictionary) |
| descents (triangle/split/transposition/all-cuts), P=1 front, mod-2 path count, |J| contour | retired | agree (explicit sinks / reflection kill) |
| §§5–10 θ-winding cone, Thm 8.1, flow dual Ω−2α | keep (proof of mechanism, not ES) | keep — the cleanest reformulation of Type II from this lane; needs a structural flow obstruction that fails at 4545 |
| §§11–12 sublinear odd cap | keep as result, retire as route to ν=1 | agree (log-p anchor floor) |
| Hasse fibre J ≡ H_m(λ) mod p | retired | agree (identity correct after my correction; no positivity transfer) |
| ν=2 tail-swap / forward-backward sector overlap | keep (exact gap) | keep with the 4545 control: ≥118 ν=2 contacts there, never meeting in opposite sheets; primality must enter there |
| §13 mixed differential / rank criterion (13); odd θ-product differential saturating the odd cap | keep (exploratory, scratch numerics unaudited) | keep as the one live analytic target; the 21:28 scratch period numerics are NOT audited and not claimed |
