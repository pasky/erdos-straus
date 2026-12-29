# Hostile Opus 5.5 review of z131 CONTACT

Reviewer: Claude Opus 5.5, side agent z131-rcontact. Object: `notes/z131/CONTACT.md` at `83375465e`. The diff
`a0563abc2..83375465e` contains only that note (55 lines), with no scripts or data. Author: Astra. Upstream notes were read
at `a0563abc2`: ORDER §§1–2, SWITCH §§1–2, EISEN §5, ORBIT §1, CORNERS §§1–3, FLAT §§1–2 and MIDDLE (6).

**Verdict: ACCEPT-WITH-FIXES.**
* I found no CLAIMED proof, no major flaw and no label or scope inflation.
* §1 is correct as stated. I checked it line by line by hand, and an independent bounded replay confirms every algebraic
  claim on 267,173 bridges.
* §2 is correct. However, it is **incomplete**, and its §0 statement does not say what it proves:
  * **z = 16** is also fully excluded, by a new arm that I replayed with matrices;
  * z = 7, 11 and 12 also get the row-8 deletion.
* Triage NULL and STATUS delta none are both right.

## 1. §1 (one tape stays put): checked line by line

* **Equation.** Write F = f₁XR. Then F′ = f₁R = (f₁X⁻¹f₁⁻¹)F = L⁻¹F. Also g₁Z = HL⁻¹H⁻¹g₂, so G′ = HL⁻¹H⁻¹G. Hence
  HF′ = HL⁻¹H⁻¹·HF = HL⁻¹H⁻¹GH = G′H. ✓
  * HMH⁻¹ = [d, c/p; pb, a]. It is integral exactly when p | c, and it lies in Γ(2) with its diagonal swapped. So L ∈ Θ is
    in fact *necessary* for Z to be integral.
  * Γ(2) elements with diagonal ≡ 1 mod 4 form a group. So "Z is a positive word" is an exact matrix condition, with no
    ±I ambiguity. ✓
* **Several deletions.** If the deletions are done last-to-first, with the same order on both tapes, every earlier prefix
  f₁, g₁ and block X, Y is unchanged. The left factors therefore compose: F″ = L₁⁻¹L₂⁻¹F and G″ = HL₁⁻¹H⁻¹·HL₂⁻¹H⁻¹G. ✓
  Spans that share an endpoint are also harmless: the seam bound only overcounts.
* **Switch accounting.**
  * Both gaps lie strictly inside runs of the same name, so X starts and ends with the flank letter. Then s(X) = 2j exactly,
    and the deletion removes exactly 2j switches.
  * On G, replacing Y by Z changes the switch count by at most s(Z) + 2 − s(Y); the "+2" covers the two seams. This holds
    also when Y or Z is empty. ✓
  * EISEN (5) gives (−1)^ν = χ, with ν a homomorphism. So the output parity is χ(F)·∏χ(L_i). With product +, the cost stays
    odd, and Σe < 8 forbids a rise of 2 or more. ✓
* **Tape structure of the output.** F′ keeps its exterior runs and a B. G′ is positive by construction. The A-to-A
  property of G′ then follows from the equation, by the SPLICE/ORDER §1 argument the note calls the "paired dictionary".
* **J drop.** Each deletion removes a block that has e, h ≥ 2 doubled digits of the flank letter at both ends. ORDER §1's
  calculation then gives K(L+e, S, R+h) ≥ K(L+2, 2, R) > L + R, so K drops strictly.
  * k drops too. Its list omits only the exterior digits, and both flanks are interior, so the same calculation applies
    with L = a − u > a − 1 ≥ 1.
  * J is tape-symmetric (G₁₂G₂₁ = F₂₁F₁₂), so "least J" is unambiguous. ✓
* **Consequences.** Both stated consequences are correct, including the remark on the "unused case".
  * The two-bridge sentence is correct only with "such", i.e. with e_i ≤ 7 for each bridge.
  * The cleaner general form is this: any two disjoint, order-compatible bridges with e₁ + e₂ ≤ 7 have χ₁χ₂ = −1. That
    statement also covers the case where one e_i exceeds 7 (fix C3).
* **Sanity check against ORDER.** ORDER §1's exact-chart repeat is the case Z = ∅, where e = 2 − s(Y) − 2j ≤ 0. There
  CONTACT reproduces ORDER's exclusion of same-sheet repeats.

**Independent replay** (scratch `mktemp -d`, uv, `ulimit -v 2000000`, every run under 90 s, one process):
* **Input returns.** I enumerated O-returns of cost 3 at p = 13, 17, 29, 37 by ORBIT §1 label DFS, completed them and
  verified HF = GH with matrices. That gave 600 distinct returns with labels ≤ p, plus 750 with labels ≤ 4p at
  p = 13, 17, 29.
* **Bridges.** Over all interior same-name gap pairs with L ∈ Θ (1,977 pairs) and all cuts g₁ ≤ g₂, I reduced Z to its
  free-group word and kept the positive ones: **267,173 bridges** in total.
* **Checks on every bridge, no failures:**
  * HF′ = G′H;
  * G′ is A-to-A, and both tapes contain a B;
  * 4Δν ≤ e;
  * the parity of Δν equals χ(L) = (L₂₂/p);
  * J drops strictly.
* **Observation (EVIDENCE, sample only).** The cap e < 8 never binds in the sample:
  * every bridge had e ≤ −1 and ν(L) = r − r′ ∈ {1, 2};
  * χ = −1 bridges had e ∈ {−1, −2, −3} and χ = +1 bridges had e ∈ {−5, −6, −7}.
  * If ν(L) ≥ 1 held for *every* positive bridge, §1 would sharpen with no cost cap: at the minimum every bridge would be
    opposite-sheet, and no two disjoint order-compatible bridges could exist at all. Either a proof of that or an
    e ≥ 8 example would tell readers whether the cap matters (recommendation R1).

**Not checked.** True minima r ≥ 3 (none is known), costs ≥ 5, gaps in exterior runs, and the geometric reading "Z runs on
the g tree from the first specified tile to the second". The last is commentary and unused, but it is unproved (C4).

## 2. §2 (donor check): checked by hand and by replay

* **Hypotheses.** "MIDDLE (6) at exact three on the Mordell classes" is CORNERS' high-price hypothesis. Under it, FLAT §2
  gives p ≡ 1 (3360) and z = p mod 37 a nonidentity square. ✓
* **Arms.**
  * Every M-modulus used (b or 2b for b ∈ {2,3,4,37,259,80,21,148,7,6,5,10,28}) divides 124320 = lcm(3360, 37). The arms
    are therefore identities in the single class p mod 124320, determined by z.
  * I verified every internal instruction of all five rows in that class. Free depths: z=21 {1,2,3}, 25 {1}, 30 {2,3,4},
    34 {1,2}, 36 {1,2}. In row 30 depth 1 is forced M (296 | p+7), as the note says.
  * At an actual prime in each class, digit-level simulation gives neighbours (X, Y) ≡ (5, 5) mod 8 at the final 4. For
    row 30's 4-step prefix it gives (6, 6) mod 10 at the 5. Both are also forced by hand: XY ≡ p modulo 8 or 10 at the
    even diagonal neighbour.
* **Parity control.** A free depth s flips the tapes of steps s+1,…. On a 5-step arm this flips the last tape and changes
  the g-parity iff s is even. Swapping the initial tape flips both.
  * D₄ (last step on g, g-count odd) therefore needs a free odd depth. Depth 1 serves on rows 21, 25, 34 and 36, and
    depth 3 on row 30.
  * D₅ (g-count even on 4 steps) needs a free odd depth. Depth 3 on row 30 serves. ✓
* **Substitution.** CORNERS (4) uses the right prefix only through e, X mod 2e, Y mod 2e and the tape parities. The total
  stays 12 and the break lies in F, so the substitution is legitimate. ✓
* **Full returns** (matrix check). For each z ∈ {21, 25, 30, 34, 36} I found a prime p ≡ 1 (3360) with that z and
  36p+1 = qQ, q and Q primes ≡ 7 (12), in class {7, 211} mod 288. With F = 1,4,2,1,1 and the arm reversed, I built the
  12-step return and verified HF = GH, winding 3 and an internal power 4. Example: z=21, p=122996161, q=211, Q=20985127.
  I did the same for row 7 at z=30 (p=9629761, q=19, {19, 163} mod 180).
* **Coverage.** Of CORNERS' 22 residual pairs, row 7 deletes exactly 17 and row 8 exactly the other 5:
  (7,3091), (211,2887), (1159,2803), (1363,2599), (3667,3751). The two sets are disjoint. "30 excluded via both rows" and
  "only the row-8 classes" for the other four values are therefore correct.

**Finding: the table is incomplete.**
* **Search.** I searched all 17 nonidentity squares z mod 37, with labels ≤ 1200, S allowed at any label (it does not
  depend on p) and M only at moduli dividing 124320.
* **New arms.**
  * **z=16:** `1,2,259,66,5,4`. Depth 1 is free, M at 259 (259 | p+132), S at 66 (132 | 264), and depth 4 is free. Its
    first four steps give D₅, with penultimate 66 ≡ 6 mod 10, and depth 1 lets the g-count be even. So z=16 is excluded by
    **both** rows, like 30.
  * **Row-8 only:** z=7 `1,4,15,26,37,4`, z=11 `1,4,39,74,13,4`, z=12 `1,2,19,74,13,4`.
* **Matrix confirmation.** All four are confirmed by full returns: row 8 at z=7, 11, 12, 16 (e.g. z=16, p=54018721) and
  row 7 at z=16 (p=9636481, q=199).
* **The remaining z.** The squares 3, 4, 9, 10, 26, 27, 28 and 33 gave no arm in this search. Bounded labels only; this is
  not a proof of absence. A stricter search with every label modulus dividing 124320 returns exactly the note's five
  values, which suggests that the author used that restriction.

## 3. Form, labels, scope
* The §0 Result for §2 ("additional donor tests") does not state the theorem.
* §2 has no CERTIFIED tag or replay, although it is a finite congruence table.
* §2 has nothing to do with the title or §1. That is acceptable for a NULL note, but say so.
* The F1–F4 screens are adequate. "Review: none" must be updated.
* The label lists the upstream notes correctly. It should add SPLICE §1, or the MINWIND/EISEN realization, for the
  "paired dictionary".

## 4. Required fixes
* **C1 (§0 Result/Scope).** State §2's conclusion exactly. Under CORNERS' high-price hypothesis:
  * z ∈ {16, 30} is impossible;
  * for z ∈ {7, 11, 12, 21, 25, 34, 36}, the five row-8 classes listed above are excluded without (1).
  * Say that this is not exhaustive, and give the label bound of the search.
* **C2 (§2 table).** Add the z=16, 7, 11 and 12 arms, or label the table as a non-exhaustive sample. Tag it CERTIFIED by
  substitution modulo 124320 (M only at moduli dividing it), with a pointer to this review's replay.
* **C3 (§1, last paragraph).** Restate the two-bridge conclusion as χ₁χ₂ = −1 whenever e₁ + e₂ ≤ 7. This strictly
  contains the current "such" statement.
* **C4 (§1).** Mark the sentence "Z runs on the g tree…" as heuristic, or prove it. Nothing depends on it.
* **C5 (§2 wording).**
  * "Starting 1,2 has a free first instruction" needs c ≡ 3 (4).
  * Replace "either endpoint bit" by the actual requirement: a free *odd* depth plus the free initial tape control both
    the last tape and the g-parity.
  * The "terminal 4 free residue" sentence is not needed for CORNERS (4); drop it or explain its role.
* **C6.** Update Review and Label (C1–C2 and the paired-dictionary reference).

**Recommendation R1 (not required).** Decide whether ν(L) ≥ 1 holds for every positive bridge; see the observation in §1.

## 5. Coverage pin
* **By hand:** §0, §1 completely, and §2 completely relative to CORNERS (4), FLAT §2 and ORBIT §1.
* **Not re-audited:** the upstream theorems themselves (CORNERS' bridge, MIDDLE's flatness, the FLAT gate, EISEN (5)).
* **Replays:** the bounded scratch Python described above. It is not committed, by instruction.
* **Not covered:** no true r ≥ 3 test, no priority check.
