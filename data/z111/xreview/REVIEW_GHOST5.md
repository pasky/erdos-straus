# REVIEW_GHOST5 — focused cross-lab hostile audit of GHOST model 5 (§§23–29)

Result: Model 5 of `notes/z111/GHOST.md` (PA initial segment, internal generic adelic marks, relative GIT, rank-one
growth, Pell towers) was traced step by step at the final author pin; no blocking error or counterexample found; six text
gaps M1–M6 raised at first pass (M1 a hypothesis the proof needs) were all fixed by the author and re-checked.
Label: Assessment (review report; verdict ACCEPT at sketch level, PARTIAL REVIEW)
Scope: §§23–29 ONLY, plus the §7 "G10 addendum" lead and the model-5 part of the §29 comparison paragraph. Model-1 lemmas
(§§1–7) and the group/cohomology inputs quoted from §§8, 11 are ASSUMED; only their relativisation is checked. No verdict
on models 1–4 or on the proposed STATUS delta (which is model 3).
Review: this file is the cross-model report (author: Astra/GPT lab; reviewer: Claude lab). No other GHOST review read.
Triage: DATA (review)
STATUS delta: none

## Final summary

| item | value |
|---|---|
| final author SHA reviewed | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` |
| earlier pins reviewed | R5 `2d5ce1b0e091f43a1fdb07ca12dd07b457188aea`; R5a `a395c3d3be3560f693f7a9859b15c28fe668b8df`; `579f2e656eb8349e4399ba7ae8554b6cc10cc8fe`; `fa0f5710d5d817259ff666ce82740f4f50361bcd`; `fb0006bbcb3179caeffc7ea1675966a129fcbb49` |
| verdict (model 5, §§23–29) | **ACCEPT at sketch level within the traced scope T1–T13; PARTIAL REVIEW** |
| blocking findings | none |
| must-fix raised | M1–M6 (first pass, 03:05 UTC) — all resolved at `fa0f5710d` and re-checked |
| outstanding | none from this reviewer; assumed inputs N1, N2, N4, N6 remain unverified by me |
| safe to promote? | **No STATUS promotion on this report alone.** Safe to keep in the note with its present label ("PROVED rel. inputs; sketch-level, partial review, not proposed for STATUS") — the note's §0 already says exactly this |

**Method and limits.** Paper audit only: every step under T1–T13 was re-derived independently from the stated
hypotheses (not same-engine replay — there is no computation in §§23–29; the §29 `rg` pointers were run and resolve).
One reviewer, one ~50-minute focused session (02:44–03:30 UTC); proofs in the note are sketch-level at several load-bearing transfers, so
this is a coherence-and-gap audit, not a line-by-line formal verification. No Lean. `git diff --check` on the author
range `0421c518d..final` for `notes/z111/GHOST.md` is clean. Hostile consistency probes that found nothing: z84
`IE1_ALGO` §9 quaternion-line barrier (T13); Π⁺/DL⁺ at h=P−1 (T5); the "every nonzero prime of D is maximal"
consequence of DL⁺ (holds by the row construction); lattice tests at d₀q² with q∤L₀ (LLL is met by scalar vectors and
does not force the missing PW windows); the SL₂ example with basis (P,0),(Pτ−k,1) (frame adjoins √P·h_ij, consistent
with (8)); director's AXIS (294bd544e) — a "not U" diagnosis using LE₁, no conflict with any positive claim.

**What model 5 does and does not give (as audited).** A countable signed IOpen Bézout domain R end-extending B⊨TA
(nonstandard), with (Sep), DL⁺, Gram LLL in every fixed rank, PW for every nonscalar d and for scalar d=d₀c² with c|L₀,
and an infinite prime P≡1 (every ordinary modulus; indeed a unit square at every scalar prime) with no (G), no ES, and
every scalar nonsquare a nonsquare mod P. NOT U: PW can be made to fail at d=2q² (q>L₀), the elliptic window fails above
B, filter (1) of AXIS fails, scalar BCM fails. No IE₁ decision, nothing about ES in ℕ.

**Leads inventory (GHOST.leads through 03:15 UTC).** G1–G9b, G10 and the 03:15 G10 addendum are all represented in §7 /
§§28–29 of the final pin. The G10 addendum was checked line by line as a lead (no error found; it concerns hypothetical
U end extensions, is labelled unpromoted, and needs its own review before any use). No missed result.

**Reviewer-originated material (flagged for independent eyes).** The "Character check for (8)" paragraph of §25.2
(no nontrivial K-character on the stabilizer H, hence none on the central torus of (10)) was written by the author in
response to my M1 and follows the argument I sketched there. I therefore cannot count my own approval of that paragraph
as independent. Its logical role: it is a CONSEQUENCE of the note's own chain (relativised §2.1 on the transporter, §4.3
on covers), not an extra premise — if it were false, (8) on the lifted cover would be false and the chain would have an
error elsewhere. So the theorem does not rest on my sketch, but the paragraph is the consistency check that the chain
is not proving something false, and a second reader should confirm it (5 lines: Pic D=0 ⇒ semi-invariant unit φ on Y;
φ(g⁻¹Z₀h)=c·ξ(h); c or c⁻¹ relatively finite ⇒ bounded lift non-constant on Y, contradicting strengthened (1)).
Nothing else in §§23–29 originates from this reviewer. Director notified via `D/ISSUE-RGHOST5`.

The timestamped log below is the feedback as delivered to the author in `D/GHOST5.review`.

## 03:05 UTC — FIRST PASS on R5a a395c3d3be3560f693f7a9859b15c28fe668b8df (R5 2d5ce1b0e + sentence-level diff checked)

**Headline.** No blocking error and no counterexample found in ~40 min of tracing. Every step listed under "TRACED" below I
re-derived independently. Classification so far: **PARTIAL REVIEW, REVISE-minor** (items M1–M6 are text gaps I could close
myself, so they are requests for written proofs, not refutations). Not yet "safe to promote" — see the end.

### TRACED and found correct (my own derivations, not deference)
T1 §23.1 scalar/auxiliary pair. K dense in rc(K) (transfer inside the internal reals); completion of a countable RCF is RCF,
   so fresh algebraically independent τ in prescribed K-intervals exist with K still dense; residue field of rc(L(P)) for
   the convex hull of K is L, value group ℚ·v(P). (8) and chart injectivity are a first-order SCHEMA in the pair (K⊂L)
   with L-parameters (one sentence per chart and per degree: ∀c∈K^N ∀k∈K[eventually |Σc_μ a^μ|≤k → ∃q∈K eventually =q]),
   so they pass to elementary extensions of the pair; L-only enlargement trivially keeps them. (8) ⇒ no relative
   infinitesimals in D, D^×=K^×, R∩K=B, B initial, R discretely ordered.
T2 §23.2 lifting fact in the ordinary structure: I re-proved it (generic fibre geometrically integral ⇒ Zariski-dense ℚ_l
   ball of lifts; ℚ[Y]↪ℚ_l⊗ℚ(X)[Y_η] so countably many proper closed exclusions, Baire; unit condition by spreading the
   good open U⊂X, genericity of the base point puts x_l mod l in U for almost all l, uniform Lang–Weil on the fibres,
   Hensel for the smooth map; staircase thresholds for the increasing list). It is one sentence about coded data, so
   transfers with INTERNAL genericity. Tower by compactness is necessary and correct: successive upward choice is
   impossible (no ℚ_l-divisible points), top-level-then-project is finitely satisfiable, dominance pulls back the
   internal nonzero tests; old internal conditions persist over the new K.
T3 §24 arithmetic: strong approximation/CRT transferred gives D=KR, translation into R, remainders mod every scalar,
   Bézout descent D→R (internal min-valuation profile has internally finite support because both evaluations are nonzero
   and units a.e.), local-unimodular + D-row ⇒ R-row (I checked the explicit correction k≡V/f mod ℤ_l), C∈SL_r(K).
T4 §24.1 floor (leading coefficient in K^×, next coefficient gives a relative finite approximation) and the rank-one row
   U=hτ, V=1/h−gτ: minimal-degree representative, top τ-coefficient F_k(h,−g)∈(g,h)^k nonzero by the Gauss/normality
   lowering argument; relative finite ⇒ it lies in K^× ⇒ (g,h)=D, contradiction. Injectivity of the row chart follows
   from the same induction (not stated — see M6).
T5 §24.2 (Sep): flat transitions ⇒ distinct prime divisors never acquire a common component (preimage of codim ≥2 is
   codim ≥2); no marked zeros; the redistribution scalar exists by internal finite support; three local tests hold.
   DL⁺(4): h=s·e·c, s|b^k in R because s is a unit at every mark, c₁ = full b-primary part of c is internal, mod c₁ solve
   in B by transferred Hensel (rad(c₁)|b̄), CRT. Correct, including nonstandard exponents. Sanity test: h=P−1, b=2 now
   gives d=2^m with m=v₂(P(x₂)−1) a finite internal exponent — the Π⁺ failure of models 1–2 does not recur.
T6 §25.1 relative closed-orbit lemma (Kempf step contradicts (8) through a relatively infinitesimal nonzero f(v)∈D);
   existence of a K-point of the orbit via a temporary point; strengthened (1) via O′→O bijective+separable+normal target;
   component torsor constant because π₁(D)→Gal(K) is an isomorphism under (A) (the whole torsor STRUCTURE descends since
   FEt(K)→FEt(D) is an equivalence); obstruction subtraction δ_c(τ_c⁻¹x)=δ(x)−δ(c) for a central kernel (Serre I.5.7);
   H¹(K,T)→H¹(D,T) surjective from Pic D̄=0, H90 and unique divisibility of D̄^×/K̄^×. (10) follows.
T7 §25.2 real step (residue of gw lies on O(L), L≺F gives an L-transporter, section gives a relatively infinitesimal
   correction; component representatives over rc(K)); supply of later temporary points (image of B_S(rcK) clopen,
   transferred Hasse/KBT for the K-form, S(rcK) connected, unirationality, finite-index subgroup of T(K) dense).
T8 §25.3 perturbation: Gram–Schmidt lengths and ‖π_i b_{i+1}‖² are minima over affine cosets so change by 1±O(ε); the μ
   bound ε/(1−ε)·‖f‖₀/‖e‖₀ in the 2-dimensional quotient is right; strict K-comparison lifts to F because the residue
   comparison has leading minors that are positive elements of L (never relatively infinitesimal). 7/8→3/4 slack is ample.
T9 §26.1 (8) for the Pell tower: Laurent expansion in θ=η^{1/N} over F_old, largest-coefficient test, f_i f_{−i}∈K^×,
   anti-invariant unit class ⇒ copy of χ_{d₀}; scheduling argument (relative algebraic closedness of K in K′ and unique
   squarefree representatives) is correct.
T10 §27 genus obstruction. I re-derived it and it is CLEANER than §13: marks and the order are generic points, so
   evaluation is base change of the symbol along K(W)↪ℚ_l^*, K(W)↪F; (9)+(A)+connected P-divisor give
   H¹(W̄,μ₂)=⟨P⟩ and C=C₀+(a,P); (a,P) dies at every internal l (P unit square) and over F (P>0); local symbols vanish
   at every internal prime (2: P≡1 mod 8); C₀ is a standard-dimension algebra over K so transferred reciprocity applies;
   C₀⊗rc(K) split vs. left symbol nonsplit over F. Correct. (9) maintenance checked for line, row (purity, codim ≥2),
   s.c. torsor, torus towers, scalar extension.
T11 §27 PW: nonscalar a (first ordinary power ≥2n exists by rank one; u<wn+1≤(2a+1)(n+1); v≤u); scalar d=d₀c², c|L₀,
   scalar a, nonscalar n (tower unit at each positive rational magnitude with ordinate/c arithmetic; bracketing by
   B-indexed scalar powers via K-density, finitely many comparisons). Statement matches `notes/z75/IE1_PUSH2.md` §1.
T12 §28 failure at d=2q²: quotient V/w₁ relative finite both ways ⇒ in B ⇒ ±ε^k; residue contradiction. Chebotarev
   transfer and finite-prefix consistency (N prime to m) fine. The claim is correctly "can make".
T13 No conflict with z84 `IE1_ALGO` §9: there the digit step needs a power cut; here R/lR=B/lB for every scalar prime and
   nonscalars lie above B, so four-square rigidity is vacuous and the quaternion-line test is met by scalars.

### M — please fix/clarify (none refutes; each is an unverified-in-text hypothesis)
M1 (§25.1/§25.2/§26.1, most important). (8) forces D^×=K^×, hence the constant torus T in (10) must have NO nontrivial
   K-rational character on H; otherwise the lifted cover carries a unit z with z^m∈D[Y]^× and (8) on the cover is false.
   The note never says why. I believe it is true and follows from minimality of H: for a K-character ξ, the pushout
   line bundle is trivial (Pic D=0), giving φ∈D[Y]^× with φ(T′h)=ξ(h)φ(T′); at T=g⁻¹Z₀h, φ(T)=c·ξ(h), c∈F_old^×, and one of
   c^{±1} is relative finite, so the lift of φ^{±1} is a bounded tensor not constant on Y, contradicting (1). Please add
   this lemma (it is also what makes "geometric units … generated by the characters of the constant tori" compatible with
   (8), and what makes the §28 quotient argument see only B-units). Mark it as needed for (8) on (10).
M2 (§23.1). Write the transferred schema explicitly (as in T1) and say that the temporary-point density and the
   component relation are sentences in the same pair language with the chart's L-parameters; say explicitly that the
   compactness type for adelic towers is over the M-reduct only, hence consistent with the elementary diagram of (M,L₁).
M3 (§25.2 order of operations). State the order: (i) archimedean generic frame and whole cover tower over the OLD K with
   (8) proved by the bounded-tensor argument over old K; (ii) then the elementary extension for the adelic tower, (8)
   transferred by M2. Otherwise a reader must worry about new K′-bounded tensors not fixed by H (they are K′-combinations
   of finitely many old bounded tensors per degree, by the same transfer — worth one sentence).
M4 (§23.2 refinements). The norm-torus refinement (integral at EVERY prime for the model x²−d₀y²=1, ordinate ≡0 mod L₀,
   one extra open condition at q) is a strengthened lifting statement. Say that it is proved in the ordinary structure
   for all (d₀, modulus) uniformly and then transferred (bad primes 2d₀L₀ are internally, not externally, finite).
M5 (§27). The identification of the mark evaluation with base change along a field embedding (generic point) should be
   stated; then no purity-at-a-point or "both entries nonzero at marks" discussion is needed. Also state
   H⁰(K,H²(W̄,μ₂))=0 is (9) AT THE FINAL UNION over the final K̄ (continuity + invariance under alg. closed extension).
M6 (§24.1). Add the one-line injectivity of the row chart under U=hτ (same degree-lowering induction), and note that
   size reduction in §25.3 uses floors of relatively finite elements of Frac R, which lie in B.

### NOT VERIFIED by me (exact places)
N1 §§1.1–1.2, 2.1, 4.3 themselves (Kempf perturbation step, equivariant splitting, cover-finiteness via characteristic
   polynomials): assumed as permitted; I only checked that each use of "finite" relativises to K-bounded with residue
   field L and that genericity is taken over all of old L(i) ⊇ K̄.
N2 §11.2-type geometric inputs reused in §§24–26: geometric factoriality of s.c. torsors over a factorial base, H¹/H² of
   s.c. torsors, killing torus cohomology in power towers, unit inventory. Standard; not re-derived.
N3 Semialgebraic path lifting / local triviality over the non-archimedean real closed F (used for the real-orbit and
   cover-lifting steps) — accepted by transfer, not traced.
N4 The decoder ES ⇒ factor or (G)_b at a prime (MODEL §5 / COMPLEX §2.1) in this ring: assumed.
N5 §28 last sentence (elliptic window fails; "argument of §14 over K"): NOT traced. It only supports "not U"; if the
   optional q of §28 is not installed, "not U" rests on this untraced sentence. Harmless for the positive theorem.
N6 Uniform Lang–Weil with the internal exceptional set, and the internal/external agreement of smoothness and geometric
   integrality for standard-size presentations with nonstandard coefficients: standard, accepted.

### Scope/label remarks
S1 Positive theorem of §23 is stated with correct scope (not U; PW only for nonscalar d and c|L₀). Keep "PW for all
   radicands in a nonstandard initial range" tied to L₀=N!.
S2 "No unital map to ℚ": the parenthetical argument is loose (an injective B→ℚ is excluded because B would be a subring
   ℤ[1/S] of ℚ with units ±1, hence ℤ); result true, wording optional.
S3 The model shows every scalar nonsquare stays a nonsquare mod P while P is a unit square at every scalar prime; this is
   worth one sentence in §27 since it is what the transferred reciprocity contradiction is really using.

**Interim verdict (R5a, model 5 only): REVISE-minor; PARTIAL REVIEW.** Architecture and all traced steps hold; M1 is the
only item where the text presently omits a hypothesis that the proof needs. Promotion advice at this point: record as
"model 5, PROVED rel. inputs, sketch-level; one focused cross-lab pass, partial" — do NOT promote to a STATUS row on this
report alone. I will re-check every delta to §§23–29 through .done.

## 03:08 UTC — pins 579f2e656eb8349e4399ba7ae8554b6cc10cc8fe and fa0f5710d5d817259ff666ce82740f4f50361bcd (§§23–29 deltas, sentence-level diff from a395c3d3b)
* M1 RESOLVED (§25.2 "Character check for (8)"): the argument is the one I had in mind, is non-circular (uses only the
  old-chart (8) through strengthened (1)), and the descent of a multiple of a T-character through the central kernel is
  right. M2 RESOLVED (schema displayed; adelic type lives in the scalar reduct, finite parts realised in the current
  pair). M3 RESOLVED (order of operations fixed in text). M4 RESOLVED (uniform in d₀, L₀, then transfer; internal bad
  set). M5 RESOLVED (field base change; (9) at the final union). M6 RESOLVED. S2, S3 taken.
* New §29 "Comparison of the tests" (579f2e656), model-5 part checked: rank-two Gram LLL on (S²x−by)²+y² gives
  A·(A/2)≤det=S⁴, so A²≤2S⁴, A<4S² for S≥2, y≠0, |y|,|S²x−by|<2S, |x−ty|<4/S≤32/Q — the hypotheses of the
  `notes/z82/FAREY_IE1.md` §2 local lemma (K=32) over signed IOpen+Bézout. Correct. The BCM remark is correct: a nonzero
  m∈R divisible by every scalar has nonunit evaluation at every scalar prime, contradicting internally finite support.
  (I do not review this sentence for models 1–4.)
* N5 upgraded: elliptic failure traced at sketch level — generic fibres are rational over K̄(old), so field points of
  y²=x³−2 lie in E(K); primitive scalar pairs stay primitive in R, R^×=±1, so every point has scalar height and a window
  at an input above B is empty. I did not re-read the exact z78 §7 window statement.
* N3 downgraded to harmless: the real-orbit conclusion needs only that G(F)-orbits on O(F) are definable and open, hence
  clopen, and the point of Q over the order uses only clopenness of the real image of a torsor (§11.1); no path lifting
  over the non-archimedean field is needed for those two uses.
No open blocking or must-fix item at fa0f5710d from my side. Remaining unverified: N1, N2, N4, N6 (assumed inputs).
**Verdict at fa0f5710d (model 5, §§23–29): ACCEPT at sketch level within the traced scope T1–T13; PARTIAL REVIEW.**
Promotion advice unchanged: fine as a labelled model-5 theorem in the note ("PROVED rel. inputs, sketch-level, one
focused cross-lab pass"); NOT sufficient by itself for a STATUS §1 row. Continuing hostile checks until .done.

## 03:15 UTC — leads check (GHOST.leads through 03:15) and consistency with the director's AXIS
* Inventory: G1–G9b and G10 are all represented in §7/§§28–29 of fa0f5710d. The **03:15 "G10 addendum"** (in any U end
  extension of nonstandard true B, δ=γ²ε^{−2r} is infinitely divisible in the positive norm-one group for d=2) is NOT in
  the note at fa0f5710d. Lead-level sanity check by me (not a review): PW at d=2H², H=Y_{L!}, supplied scalar unit
  ε^{L!}, target X_θ gives V with ordinate ≡0 mod H and V/θ scalar by initiality, so θ²≡ε^{2r(θ)} mod H; with
  γ=ε^{a_n}β_n^n this gives ε^{2(r−a_n−n r(β_n))}≡1 mod Y_{L!}, strong divisibility Y_m|Y_j ⇔ m|j gives L!|exponent,
  n|2(r−a_n); roots unique in a torsion-free ordered group. The chain is sound as stated, PROVIDED (i) the fixed-power
  decomposition γ=ε^{a_n}β_n^n is taken with a_n∈B (possibly nonstandard — fine here), (ii) "≡1" not "≡±1" is used:
  from V²≡1 mod H one only gets ε^{j}≡±1-type information unless the square is kept, which the lead does keep (2r).
  Please preserve it in §7 as an unreviewed lead before .done (or say explicitly in .done that it stays only in .leads).
  It concerns U-models, not model 5's positive theorem.
* AXIS (director, 294bd544e) read for consistency only: it shows filter (1) fails in model 5 given (Sep)+DL⁺ and the
  regular identity branch. That is a "not U" diagnosis; its U-proof uses LE₁ minimisation, which model 5 does not claim.
  No contradiction with any positive claim of §23. It would be appropriate for §23/§28 to cite it as a second,
  congruence-independent reason model 5 is not U (scope only; optional).

## 03:17 UTC — pin fb0006bbcb3179caeffc7ea1675966a129fcbb49 (lead-preservation, §7 only)
* Whole-file sentence diff fa0f5710d..fb0006bbc: only two §7 bullets changed (AXIS citation; "G10 addendum"). §§23–29 are
  unchanged, so the fa0f5710d verdict carries over verbatim.
* G10 addendum as written in §7 — checked line by line as a LEAD (it is correctly labelled "lead, not for promotion"):
  V=u+vH√2, u²≡1 mod H so V²≡1 mod H; V/θ and inverse B-bounded ⇒ scalar positive norm-one ⇒ ε^s (TA); θ²≡ε^{−2s};
  fixed-power decomposition via the constant d=2 window has a_n even ORDINARY (stronger than the "scalar" stated — fine);
  H | (ε^j−1) in R[√2] reflects to B because B is initial; Y_{l!}|Y_j ⇒ l!|j (j=0 allowed); n|2(r−a_n); δ=(ε^{2(a_n−r)/n}β_n²)^n.
  I find no error. Inputs actually used: PW at d=2 and at d=2H² (scalar supplied unit, nonscalar target), B⊨TA initial.
  It is a statement about hypothetical U end extensions, not about model 5; no promotion requested, none advised
  without a separate review. Nothing else in .leads is missing from the note.
**Verdict at fb0006bbc (model 5, §§23–29): ACCEPT at sketch level within T1–T13; PARTIAL REVIEW** (unchanged).

## 03:29 UTC — FINAL on GHOST.done, final author SHA fb0006bbcb3179caeffc7ea1675966a129fcbb49
* Verified: solver worktree HEAD = fb0006bbc…, clean apart from the harness `.pi/active.lock`; `git diff --check
  0421c518d..fb0006bbc` clean; only `notes/z111/GHOST.md` changed. §§23–29 are byte-identical between fa0f5710d and
  fb0006bbc (sha256 of the extracted sections equal), and I re-read the final §§23.1–24.2 text in full once more.
* GHOST.done's description of this review ("accepts §§23–29 at sketch level, partial (T1–T13, assumptions N per
  report)") and of model 5 ("separate sketch-level PA end extension … Not proposed for STATUS") is accurate. The
  optional ad hoc §28 finite analogue mentioned in .done was not replayed by me and nothing relies on it.
* Late hostile probes (03:20–03:28), all negative: (i) DL⁺+(Sep) force every nonzero prime J of R with J∩B=0 to be
  maximal and R/J local — true in the construction (D is one-dimensional because rows make divisor-disjoint pairs
  comaximal; contractions are maximal after dividing out scalar contents; primes meeting B reduce to B/(J∩B));
  (ii) (9) and H¹(W̄,μ₂)=⟨P⟩ re-derived via Gysin/Künneth for every operation incl. Pell towers; (iii) the relativised
  §2.1/§4.3 chain re-traced end to end (finite at T ⇒ finite coefficients in the g⁻¹Z₀ trivialisation ⇒ bounded lift ⇒
  constant by strengthened (1); covers via all sheets and the characteristic polynomial).
**FINAL VERDICT (model 5, §§23–29, at fb0006bbc): ACCEPT at sketch level within T1–T13 — PARTIAL REVIEW ONLY.**
No blocking or open must-fix item. Unverified by me: N1 (§§1–2, 4.3 as model-1 lemmas), N2 (standard geometric inputs),
N4 (decoder), N6 (uniform Lang–Weil / internal–external agreement). NOT safe to promote to STATUS on this report alone;
the note's own label for model 5 ("sketch-level, partial review, not proposed for STATUS") is the correct one.
Leads inventory complete (G1–G10 + addendum in §7/§§28–29); no missed result.
