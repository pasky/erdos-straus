# z90 JOINT R1a/R1b — Opus hostile cross-lab review

**Exact tree `44cb85c03`** (R1a = `ba659c35e` §§0–3 and `scripts/z90_joint.py`; R1b = `44cb85c03` §§4–5, the new §0 Result and
`scripts/z90_joint_charges.py`). The files in the checkout (`9d20a24e6`, merge on `side-agent/es-director`) are identical to
`44cb85c03` for `notes/z90/JOINT.md` and `scripts/z90_joint*.py`. The commits touch no master file. Inputs:
`data/z58/screens/star_prime_zeros.txt`, plus the PC misses of `notes/z84/SUMPROD_EXPAND.md` (87481, 944329, 1915201,
5410441). Reviewer: Claude Opus (author lane: Astra), single pass, no descendants.

**Verdict: ACCEPT as labelled (PROVED elementary in §§4–5 and rel. Burgess/Weil in §1; EVIDENCE for the tests).** I found
no false mathematical statement. Every displayed identity, equivalence and inequality checks, by hand and by independent
replay. **Triage NULL and STATUS delta "none" are right. There is no ES advance and no promotion.**

There is one substantive interpretive problem (required fixes R1 and R2 below). **R1b's own alias collapse (§4) applies
inside the R1a packet.** Of the ≍H log D distinct inverses t in §1, only about (6/π²) of them are distinct *demands*. The
whole "square-paid simultaneous subfamily" at d ≥ 2 is a relabelling of the d = 1 entries. Each statement stays true as a
count of labels. The surrounding prose ("forces ≍H log D … to carry simultaneous deficits", "spend d² completely in the
digit a", "an exact square cancellation") overstates what is there and has to be scoped.

## Required fixes (wording/scope; no label change)

**R1. Alias classes inside the §1 packet (affects §0 Result, the §1 packing lemma's reading, and §3).**
Take an entry (k,d) of the least-inverse packet with g = (d,t) > 1, and any e | g. Then (k, d/e) is also in the packet, with
c′ = ce, t′ = t/e < p (the least inverse of 4c′), the same h and hence the same r = ca. The packet's constraints (same k,
χ(k) = −1, k > d/e, d/e | X_k) all hold. By §4, both halves of the demand (1) depend only on (k,r): the moving one is
r | X_k², and the static one is uv | C_k with u/v the reduced form of a/d = r/X_k. So **(1) is alias-invariant, and the
alias classes in the packet correspond bijectively to the entries with (d,t) = 1.**
* Counts in my replay of the note's packets (α = 0.7, δ = 0.2): labels → classes are 41 → 27 at 1201, 34 325 → 23 900 at
  8 813 281 and 333 165 → 227 964 at 183 783 601. The predictions H Σ_{d≤D} φ(d)/(8d²) are 29, 23 974 and 229 022.
* (2) plus Möbius over e | d proves that the class count is (6/π²+o(1))·H log D/8, but only when α > δ + 1/2: the error is
  O(D^{1+ε}√p log²p). The J parameters α − δ = 1/2 sit exactly on that boundary. Under the lemma's hypothesis
  α − δ > 1/4 alone, the only proved lower bound on distinct demands is (1/8+o(1))H, coming from the d = 1 entries.
* Required change: in §0 and §1, say that the ≍H log D count is of **inverses/labels**. Say that by §4 they collapse to
  the (d,t) = 1 representatives, whose number is ≍H log D only for α > δ + 1/2 (via (2)). In §1, "This avoids paying
  τ(pu+v) for repeated rational labels" is true of t, but it is not true of the demand.

**R2. The "square-paid simultaneous subfamily" for d ≥ 2 is the d = 1 strip relabelled (affects §1 and §3).**
For a square-paid entry, t = ds, so g = (d,t) = d. By R1 the entry is the alias of the d = 1 entry (k, t = s), which has the
same h = s + db and a″ = h − s = db = (ks−1)/p. Condition (3), "b ∤ c and db ∤ (k+1)/4", is literally the d = 1 demand
"db ∤ X_k and db ∤ C_k". The "square payment" a = d²b is the alias rescaling of a debt a″ = db that shares the factor d
with X_k, not a new mechanism.
* Replay: 31 305 square-paid labels (d ≤ 4; α = 0.9, δ = 0.09 at p = 20 000 033). All 31 305 are aliases of d = 1 entries
  (checked by lookup of (k,1) ↦ (s,h)), giving 22 021 distinct demands, which is exactly the d = 1 count. At 183 783 601,
  the §2 "strip supplies 100 entries" are 66 distinct demands.
* Total distinct demands over all d are therefore at most the d = 1 strip count, about H²/(32p). That is less than
  Σ_d H²/(32pd²), which is the figure suggested by "≍H²/(pd²) such demands … for each d".
* Required change: append to §1 that the d ≥ 2 square-paid entries are aliases of d = 1 (g = d). In §1 remove or qualify
  "This controls a real part of the tie: we can spend d² completely in the digit a". In §3 remove or qualify "the integer
  parameter d allows repeated turns t+a=dh and an exact square cancellation". What remains true is the d = 1 statement:
  the k,s strip with ks ≡ 1 (p), where the debt (ks−1)/p is divisible by every d ≤ D with d | X_k and
  s ≡ −1/p (mod d), and the test is (ks−1)/p ∤ X_k.

Neither point touches a master file (the note is NULL, with no STATUS or FRONTIER quote: `git grep -n 'z90/JOINT'` on the
masters is empty), so the fix is to the note only.

## Optional

* **O1 (§5 replay presentation).** At 409, 48 400 of 48 444 labels (99.9%) lie in packets whose moving tests all miss,
  because r ≫ p for most r ≤ 20 000. "All on entirely missing moving packets" is therefore just the base rate. The top
  labels are actually *under*-represented there: 5/9, 12/15, 17/20 and 14/18. Quote the base rate.
* **O2 (§4).** State that the static half of (1) is alias-invariant too (u/v is r/X_k reduced), not only the moving
  indicator. This is what makes the R1 collapse complete.
* **O3 (§1 lemma (2)).** Say explicitly that (2) is non-trivial only when H ≫ D√p·p^ε (α > δ + 1/2). For
  1/4 < α − δ ≤ 1/2 only the Burgess label count is informative. The square subfamily's α − δ > 3/4 is correctly
  imposed.
* **O4 (finite size).** H log D/8 is 288 k at 183 783 601 against 333 165 observed. The right finite-size main term is
  H(log D + γ)/8 = H Σ1/d/8 (332 k). This is harmless under (1+o(1)), but worth one clause where numbers are quoted.
* **O5 (priority/context).** The unconditional half of the shortage lemma is an elementary instance of "two divisors of N
  in one class mod s with N ≡ 1 (mod s) force N ≳ s^{3/2}". That is folklore around Lenstra's *Divisors in residue
  classes* (already in `B2_ACROSS_FIELDS.md` row 8). The failure sharpening (4), the D | wp²−x concentration and the
  moment/static bounds are specific to this setting. The note claims no novelty, so a one-line pointer suffices.
* **O6 (§4 example).** The smallest equality instance of (4) is r = 5, N = 21, labels 3 and 7 (D = 1, B = 5), which
  occurs at every p ≡ 1, 4 (mod 5) including 1201, 2521 and 8 813 281. This is what the script prints as `equality`.
  409/r = 195 is fine as the example; optionally mention both.
* **O7 (§5 wording).** In (5), "unordered pairs of different labels" should read "… in the same packet r".

## Line-by-line verification (what I checked, and how)

**§1 identities and the simultaneous demand (1).**
* By hand:
  * kh − 4ca = 1, a = (kt−d)/p, h ≡ 3 (4) and Y_h = ct.
  * g = (a,d) = (a,t) = (d,t), using (h,t) = 1.
  * k | pu+v, because pu+v = kt/g.
  * b | c ⇔ a | d²c ⇔ uv | X ⇔ a | t²c ⇔ (a/g)(t/g) | Y_h, checked valuation by valuation.
  * The splitting formula for k/(pL).
  * The full-family static equivalence uv | C_k ⇔ v | M ∧ u | (h+1)/4 (via h(gvc−M) ≡ (h+1)/4 mod u and (h,u) = 1).
  * χ(d) = (d/k) and χ(t) = χ(c) = χ(k)χ(d).
* Replay (`/tmp/rj/indep1.py`, my own code):
  * 60 random primes p ≡ 1 (4) below 4000, with random non-least c,t (4ct ≡ 1) and 30 values of d each. All
    equivalences were asserted.
  * Every moving and static hit was converted into a 3-term ES identity checked with exact `Fraction`s: 551 solutions.
  * χ(d) = (d/k) was checked by Jacobi for all p ≡ 1 (4) prime below 4000 (first 150), k < min(p, 400) and d | X.
* Verdict: correct.

**§1 pointwise packing lemma and (2).**
* Proof read in full:
  * Injectivity, via the spacing 4c > p/D > H.
  * Burgess on the interval of progression indices, with length ≥ p^{α−δ}/4 > p^{1/4+κ}.
  * The ℓ¹ bound O(log p) for AP indicators in [1,p) with modulus < p, by permuting frequencies.
  * The (0,0) term, equal to (p−1)/2·|P_d||G_d|/p².
  * The one-frequency terms (Ramanujan/Gauss sums) and the two-frequency terms (Kloosterman and Salié sums, ≤ 2√p).
* Numerics:
  * p = 20 000 033 (α = 0.9, δ = 0.09): 969 374 distinct t against H Σ1/d/8 = 969 608.
  * p = 300 000 089 (α = 0.75, δ = 0.2): 1 275 798 against 1 276 297.
  * Injectivity was asserted in both.
* Verdict: correct as a label count; see R1 for demands.

**§1 square-paid subfamily.**
* By hand: ks ≡ 1 (pd), a = d²b, b = (ks−1)/(pd), h = s + db, the level window [H/2, H + H²/p], (3), and the α − δ > 3/4
  requirement for main ≫ error.
* Numerics: per-d counts against H²/(32pd²) at p = 20 000 033: 22 021/21 661, 5 502/5 415, 2 443/2 407 and 1 339/1 354.
  At 3·10⁸ the agreement is within noise down to single digits.
* Verdict: correct as label counts; see R2.

**§2 J and its data.** I ran `scripts/z90_joint.py` (1.7 s). Every quoted figure reproduces:
* at 1201: 41 / 3 / 0;
* the three tuples, and the paying (31,4,16). I checked the last independently: h = 159 > H, and it gives the ES identity
  4/1201 = 1/308 + 1/57335740 + 1/11935;
* at 183 783 601: 11 153 / 43 / 124 and aligned 100 / 0;
* at 8 813 281: 1 988 / 12 / 84;
* Jcheap ≥ 1 at all 14 (★) zeros and at all four PC misses. All of these are ≡ 1 (24), so J's hypothesis applies.

The script verifies every b | c case as an ES identity by multiplication. Verdict: correct; J is refuted at 1201 as
stated.

**§3.** The scale estimate "order d entries per d before a | d²" is correct: count ≈ (H/8d)(pd²/H)/(2p) = d/16. The "repeated
turns / exact square cancellation" sentence falls under R2.

**§4 alias collapse.**
* By hand:
  * r = ca, and Y_h = hX_k − r, so c | L_k ⇔ alias; this gives exactly τ(L_k) aliases.
  * r | X_k² ⇔ B_k | L_k.
  * (r,Y_h) = L_k, using (r,h) = 1.
  * The partner r* = Y_h²/r with 4r* ≡ −1 (h), k* ≡ 3 (4), and r* ≠ r unless h | 2.
  * The static grid test s | C_k² ⇔ E_k | J_k, with the hit giving an ES split of k/(pC_k) (k | s/J + pC/J since
    (k,C_k) = 1).
* Independent *forward* replay: I enumerated the full family (all c ≤ R with p ∤ c, all t ≡ (4c)⁻¹ up to p(4R+2), all d
  with a > 0, k > 0 and ca ≤ R) for p ∈ {13, 101, 409, 1201, 2521} with R = 250. The multiplicity of every (k,h,r) equals
  τ(L_k), with no extras. This checks the bijection in the direction the author's script does not test.
* Verdict: correct.

**§4 shortage lemma (4), the unconditional bound and the one-label corollary.**
* Proof checked step by step:
  * (x,4D) = 1 from x | 4r+1 and D | r, so y = z + 4Dl.
  * xwz² = 4Dj+1 with j ≥ 1 (since k ≥ 3), and B = j + l√(xw(4Dj+1)).
  * When j = 1, xw ≡ 1 (4), so xwl² > 1 forces xwl² ≥ 4, and 1 + 2√(4D+1) ≥ 2 + √(8D+1) for D ≥ 1.
  * In the residual case B = z+1 | 4D = z²−1, X_{k′} = X_k + D, and the even multiple pays.
  * B³ > 8r.
* Both bounds are sharp: (4) is attained at 409/r = 195 and at r = 5, and the unconditional bound is attained at p = 13.
* Independent replay (`/tmp/rj/indep2.py`): all r ≤ 30 000 and all label pairs, for p, n ∈ {409, 577, 1201, 3361, 87481,
  8813281, 1000001, 4545, 9, 25, 13, 17}, i.e. 184 528 pairs each. I asserted:
  * the unconditional bound, for all pairs;
  * (4) and B³ > 8r whenever *both labels of the pair* miss. This is pairwise failure, which is what the lemma needs; the
    author's script only asserts on fully missing packets;
  * the pointwise "≤ 1 label with B_k⁶ < 4r", unconditionally;
  * B_k ≥ A(r) at every miss;
  * the m-relation 4mr = B(p+k), k | pB+m and mh = B + (pB+m)/k;
  * the static pair bound 16D′²−1 ≤ N and lcm(E,E′)² (N+1) ≥ 16s².
* The squares 9 and 25 serve as F1 controls: no moving hit at all, and every identity holds.
* Verdict: correct; the "hostile check" (p ≡ 5 (8) or a 3 mod 4 divisor (z−1)/2 of p+1, i.e. (★) at u = 1 with
  C = (z+1)/8) is also correct.

**§5 (5) and the moment and static bounds.**
* By hand:
  * B²/D > 4xwl²j.
  * 4D | wp² − x (from xwz² ≡ 1 and xz ≡ −p mod 4D), nonzero because xw < T³/(4R) < p².
  * z is fixed by D, which fixes the pair.
  * The divisor-bound counting, and the T = R^{2/3−2η} corollary.
  * The A(r) lower bound.
  * Both moment inequalities.
  * The "runner-up o(1)" and "> 1/2 forces B_k = 1" remarks.
  * The single-charge count ≪ (pR)^ε T²(1+p/R) via k | pB+m.
* Sanity numerics (`/tmp/rj/indep3.py`, dyad [R,2R) with R = 20 000 at p = 409 and 8 813 281): pair counts with
  lcm ≤ T are 0, 7, 24, 171, 1 164 against T³/R = 141, 2 760, 20 000, 2.4·10⁵, 4.6·10⁶. The singles are far below
  T²(1+p/R). The 4D | wp²−x identity was asserted on every pair.
* Verdict: correct.

**Author scripts.** Both run as stated: `z90_joint.py` in 1.7 s and `z90_joint_charges.py` in 1.2 s, and every printed
number matches the note (aliases 72 846 / 71 541 / 71 145 / 69 807; low pairs 3 / 1 / 3 / 1; top labels 9/5, 15/12,
20/17, 18/14).

**Screens F1–F4.** F1 is correct: no χ(k) = −1 exists at odd squares, so §1 is vacuous there, while §§4–5 are integer
identities that hold at n = 9 and 25 (replayed). F2–F4 are scope statements only, which is appropriate for a NULL note.

## Per-result verdicts and promotion

| item | verdict | promotion |
|---|---|---|
| §1 identities, (1), full-family static equivalence | PROVED, elementary, correct | none (NULL) |
| §1 packing lemma, (2) | PROVED rel. Burgess, Weil (Kloosterman/Salié); correct for labels; R1 for demands | none |
| §1 square-paid subfamily | correct as a label count; d ≥ 2 aliases of d = 1 (R2) | none |
| §2 J refuted at 1201; census figures | EVIDENCE, replayed exactly | WAVES line at most |
| §4 alias collapse, partner, static grid test | PROVED, elementary, correct | none |
| §4 (4), the unconditional bound, the one-label corollary | PROVED, elementary, correct, sharp | none; optional FRONTIER §6 merge |
| §5 (5), moment/static bounds, single-charge count | PROVED, elementary, correct | none |

Triage NULL is confirmed. The most an export should do is a WAVES line ("alias collapse: moving and static demands
depend only on (k,r); the square subfamily is d = 1 relabelled; repeated small charges ≪ T³/R via D | wp²−x; no
shortage"). The J failure at 1201 could optionally be merged into a METHOD-CX line of FRONTIER §6. **No CLAIMED ES
statement anywhere.**

## Not checked

* The explicit constants or uniformity in Burgess and Weil beyond the standard statements. I did not check effectivity of
  "sufficiently large p".
* The F2 numerator-8 assertions (8/11, 17, 131, 241; R₈ at the two large primes) and the F3 composite list. I read these
  as scope disclaimers and did not replay them.
* Cross-references other than `notes/z89/OBSTRUCT.md` §§1–2 (which is apt); `Z62_INVERSE*`, `notes/z88/EXTRACT.md` §9,
  `BUDGET_MULTI`, `PAYMENT` and `B2_DUALITY` were not reread.
* (5) beyond the small-R sanity counts. There was no large-R or R ≍ p² test.
* No literature search beyond `git grep` (Lenstra pointer, O5).

Replay scripts were run from `/tmp/rj/` (`indep1–4.py`, `alias_pack*.py`, `sq_alias.py`), under `ulimit -v` ≤ 3 GB, with
each run at most 1 min. They were not committed, per the assignment ("commit only this report"). The decisive R1/R2 check
is reproducible in about 15 lines: enumerate the §1 packet, then count the distinct (k,h) and the entries with
gcd(d,t) = 1, and look up (k,1) for each square-paid label.
