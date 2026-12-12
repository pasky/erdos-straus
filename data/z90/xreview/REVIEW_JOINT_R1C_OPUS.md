# z90 JOINT R1c — Opus hostile cross-lab supplement

**Exact range `44cb85c03..ad3687dae`** (a single commit `ad3687dae`), read via `git diff`/`git show`.
* Files: `notes/z90/JOINT.md` (§0, §1 R1/R2 rewrites, §§2–5 edits, new §6 and §7), `scripts/z90_joint.py` (reduced
  counts) and the new `scripts/z90_joint_products.py`.
* The BRIDGE cross-reference is checked against `799336ecb:notes/z90/BRIDGE.md` §§5–6 and
  `f1b05e8f0:notes/z90/BRIDGE.md` §§7–7.1.
* The base review is `data/z90/xreview/REVIEW_JOINT_OPUS.md` (`63ff744c4`). No master file is touched.
* Reviewer: Claude Opus (author lane: Astra), no descendants.

**Verdict: ACCEPT.**
* The R1/R2 scope fixes are applied correctly.
* §6 is correct as stated: the table, the dictionary, items 1–4 and the failure paragraph. Its finite counts reproduce
  exactly.
* I found no false statement. The required fix is one scoping clause on the BRIDGE cross-reference (C1).
* Triage NULL and STATUS delta "none" remain right. There is no ES claim.

## Required (wording)

**C1. Say which BRIDGE objects the dictionary describes.**
* JOINT §6 says "Write AS = p+4eb², A = 4ebF−1. This is exactly a paid static label". That is correct, and I verified it.
  But it presupposes an *actual* factorization A | p+4eb².
* At `799336ecb` §5, BRIDGE's H(q) consists of sign-compatible **replacement digits**: for the actual p, `q | p+4eb²` is
  "the unpaid digit". BRIDGE at `f1b05e8f0` says so in its retitled §5.
* So the dictionary is not a reading of the §5 supply. A paid static label is exactly an *actual* BRIDGE hit, i.e. an ES
  solution: I checked that the §5 triple `ebd, pebF, pedF` is an identity on every dictionary row.
* The objects that are actual divisors with only partial payment are the (7.1) slots of `f1b05e8f0` §7. There
  `4bW | A+1`, so in JOINT terms `k = A` is a static label with s = eb² and a remaining price `E_A`.
  `f1b05e8f0` §7.1 already uses exactly these JOINT §§4–5 labels: k = A, S, s = eb², `J_k`, `E_k`. It agrees with the
  JOINT dictionary: static payment at A ⇔ eb | C_A, and at S ⇔ S ≡ −1 mod 4eb, both for squarefree e.
* **Fix:** add a clause saying the dictionary applies to actual factorizations, i.e. to BRIDGE hits and to the
  partially paid (7.1) slots of `f1b05e8f0` §7.1, not to the §5 replacement digits. Cite `f1b05e8f0` §7.1 alongside
  `799336ecb`.
* The identification "qR is the left k, S is h, and the linear-product right factor f = (FS−b)/g is generally not S"
  is correct.

## Optional

* **O1.** "The p-independent product 1+4eb² is the partnered moving chart" does not refer to anything in BRIDGE; `1+4eb²`
  occurs in neither version. "Partnered" is undefined. The statement itself is true:
  * every factor k ≡ −p (mod 4eb) of 1+4eb² is a moving label with r = eb², L_k ⊇ eb and B_k | L_k, so it pays
    automatically;
  * I checked this on 11 instances, giving ES identities.
  * Two fixes: say "JOINT's own moving analogue" and drop "partnered", and note that primitivity of (B,m) may need the
    same gcd adjustment as the static g = (F,b).
* **O2.** The forbidden pair "−p or −1 mod 4ij in p i + j" is the standard Type II divisor criterion (classical
  Mordell/Elsholtz–Tao parametrization). The note claims no novelty; a pointer would help readers.
* **O3.** In §1 the square-strip text still says "For every such demand at a failure, (3)". After R2 that should read
  "label". This is cosmetic.
* **O4.** After this review, the §0 Review line should cite this file for §6. §7 (the R2 proposal) remains unreviewed
  apart from the parity facts checked below.

## What I verified

**Original scope fixes (R1, R2 and the optionals from the base review).**
* §0 Result now reads "labels need not be distinct demands".
* The §1 proof sentence is corrected.
* §1 "Demand count" is correct:
  * Uniqueness of the g = 1 representative: if (k,d) and (k,d′) share h with d′/d = α/β reduced, then β | (d,t). So
    exactly one class member has (d,t) = 1.
  * The Möbius main term H Σφ(d)/(8d²) ∼ (6/π²)H log D/8 needs α > δ+1/2.
  * The ≥ (1+o(1))H/8 fallback comes from d = 1.
* R2 strip text is correct: g = d, so the whole strip at d ≥ 2 is the d = 1 strip, with H²/(32p) distinct (k,h).
* §3 is corrected.
* O1–O7 of the base review are applied: base rates, Lenstra pointer, "same packet r", first equality r = 5, finite main
  term, and static alias-invariance in §4.
* The new `z90_joint.py` checks are sound:
  * The g = 1 entry is always met first, since aliases sit at smaller d.
  * The `reps[key] == value` assertion covers u, v, t/g and both (1) tests.
  * The strip lookup asserts `g == d` and `(d·debt, 1, s)`.
* Replayed output: classes 27 / 23 900 / 227 964; h ≤ H classes 3 / 1 146 / 6 872; paid 0 / 18 / 32; b = 1 via some
  alias 0 / 7 / 18; b = 1 at the representative 0 / 1 / 11; strip 66. At 409 there are two cheap classes and zero
  primitive-cheap ones. **All as in the note.**

**§6 table and dictionary (by hand).**
* Mode I: m(4fL−1) = p(f+B) from 4mfL = f(k+p) and kf = pB+m. With p∤m this gives h = (f+B)/m, kh = 4BL+1,
  X_k = mL and L_k = L, so the payment B | L ⇔ r | X_k².
* Mode II: m(4fL−p) = f+B. This gives kh = 4BL+p, s = BL, C_k = mL and J_k = L, so payment ⇔ s | C_k².
* f > 0. The converse from §§4–5 data holds: the static k | pm+B follows from s ≡ −pC_k (mod k) and (L,k) = 1.
* Payment ⇔ k ≡ −p or −1 mod 4ij.
* BRIDGE dictionary: with g = (F,b), (m,B,L,f) = (F/g, b/g, ebg, (FS−b)/g) satisfies A = 4mL−1, AS = 4BL+p, pm+B = Af,
  mS = B+f, and B | L; also L = (eb², C_A). The reverse (e,b,F) = (L/B, B, m) holds on paid labels.

**§6 items 1–4 (by hand).**
1. If h ≥ 2T then f ≥ h/2 ≥ T. Every same-mode h′ ≤ f+T ≤ 2f lies in the single class of h mod 4f: −p⁻¹ in mode I,
   where p ∤ f since 4fL = ph+1, and −p in mode II. So h′ = h. The window (f/h, (f+T)/h] has length ≤ 1/2, which fixes
   m. The count is Σ_{h<2T} τ(Y_h or X_h)(1+T/h) ≪ T^{1+o(1)}p^{o(1)}.
2. hH ≡ 1 mod 4f with h, H ≡ 3 (4) gives hH ≥ 4f+1. Then mn ≡ BC (mod f) and mn ≤ (f+T)²/(4f+1) < f, while BC ≤ T² < f.
   So mn = BC, coprimality gives (m,n) = (C,B), and the product and k are the same.
3. Heights h ≤ T^{3/2} are handled by the divisor sum. Above that, m ≤ 2√T and (B,m) has p^{o(1)} divisors. Larger f is
   covered by items 1–2.
4. k | i′j − ij′, which is nonzero for distinct primitive pairs, so k < T². At p ≥ T⁴, kf > p rules out double whole
   sharing. Two same-mode slots sharing k give k | Bv − B′u; this is nonzero, since otherwise B/m = B′/m′ and the slots
   coincide. With (k,d) = 1 (in mode I, (k,X_k) | p and p ∤ m) this gives k < T·max(u,v) and duv | X_k or C_k.

**Failure paragraph.** At twins, payment I ⇔ B | M and payment II ⇔ m | M, using M = X_k − C_k, m | X_k, B | C_k and
(B,m) = 1. Also X_k/m + C_k/B ≡ (pB+m)/(4mB) ≡ 0 (mod k), which is exactly the OBSTRUCT §1 incidence with
r = L_I, S = L_II. Correct; no failure-forced payment is claimed.

**Independent replay** (`/tmp/rj/c/indep_r1c.py`, my code, about 4 s). This box **extends the square**: B ≤ 30 and
m ≤ 90, so m goes beyond T, which items 1–3 allow. Primes: 1201, 3361, 83449, 1724209, 8813281, with 305–711 slots
each. Every slot asserts:
* the chart equations;
* X_k = mL or C_k = mL with gcd equal to L;
* payment ⇔ r | X_k² or s | C_k²;
* every paid slot, converted to an ES identity with exact fractions.

Every pair asserts:
* item 1: same-mode shared f ⇒ h < 2T, over 1 024–1 464 pairs;
* item 2: a cross-mode shared f on different products has f ≤ T²;
* twins: same k, with payment ⇔ B | M;
* item 4: for every same-mode shared k, det ≠ 0, k | det, k < T·max(u,v) and duv | X_k or C_k, over 299–1 184 pairs;
* square left sharing gives k < T².

BRIDGE dictionary rows: every A | p+4eb² with A ≡ −1 mod 4eb, e,b ≤ 30, at 409, 1201, 8813281 and 11119687681 (5–50
rows each). Both directions were checked, plus the BRIDGE §5 triple as an ES identity.

**Author script** `z90_joint_products.py` (0.6 s, archived from `ad3687dae`). Every figure quoted in §6 reproduces:
* 1724209: 261/842 right-shared, 14 paid; offM 286 (7 paid), right 74/0, same 70, cross 18.
* 8813281: offM right 10/0 of 87 (3 paid); uncut twins 30/40 paid against right-shared 2/171.
* 1201: offM 79/0, left 32, right 48, both 6; unfiltered 15 paid.
* 83449: offM right 2/64 paid.

The script's assertions match items 1, 2 and 4. The `not l & r` check runs only at p ≥ 40⁴, i.e. at 8813281 and
183783601. The "offM" filter is a diagnostic cut, as the note says.

**§7 (proposal, spot check only).**
* det(4·diag(x,y,z) − p11ᵀ) = 64xyz(1 − p Σ1/(4x)), and at equality the matrix is PSD of rank 2.
* The I₃ parity obstruction at p ≡ 1 (8) is correct: all coordinates are odd, so x, y, z are odd, against
  4xyz = p(xy+yz+zx).
* The I₄ same-parity-pattern claim is correct.
* None of this is labelled as a result.

## Per-item verdicts

| item | verdict |
|---|---|
| R1/R2 scope fixes, reduced replays | applied correctly; numbers reproduce |
| §6 table, converse, forbidden classes | PROVED, elementary, correct |
| BRIDGE dictionary | correct for actual factorizations; C1 scoping clause required |
| items 1–4 (B ≤ T, m unrestricted except p∤m in mode I; item 4 first part on the square) | PROVED, elementary plus divisor bound, correct |
| failure paragraph (twins ⇔ B|M, m|M; OBSTRUCT incidence) | correct, no overclaim |
| counterfactual replay | EVIDENCE, reproduces, scoped as a diagnostic |

No promotion beyond NULL; a WAVES line at most. **No CLAIMED ES statement.**

## Not checked

* The §7 proposal beyond the parity facts, including the `TWO_FIBRES.md`/`DIFF_DEEP.md` screens.
* The asymptotic sharpness of items 1 and 3, the T^{3/2} exponent and p^ε, beyond small boxes.
* The rest of BRIDGE: its GRH theorems in §§5, 7–8 are not part of this review.
* The F1–F4 screens for §6, beyond noting that they are stated as non-discriminating.
