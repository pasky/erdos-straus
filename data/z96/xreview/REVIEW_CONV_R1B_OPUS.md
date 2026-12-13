# Cross-lab hostile review (Opus) — `notes/z96/CONV.md` R1b, exact range 21f53e9de..cda8a82ce

Commits: `b7e05d365` (apply Opus review: §0, §1, §2, F4) and `cda8a82ce` (new §§4–5 + `scripts/z96_conv_shift.py`).
Read via `git diff 21f53e9de cda8a82ce` and `git show cda8a82ce:…`. Prior review: `data/z96/xreview/REVIEW_CONV_OPUS.md`.
Dependency spot-checked: `notes/z94/STANDARD.md` §§8–9 (the cited comparison).

**Verdict: ACCEPT-WITH-FIXES** (one required §0 fix; the mathematics of §§4–5 checks out in full).

## 1. Previous fixes (b7e05d365)

* F4 row: 3361 → **577**. 577 is in both `star_prime_zeros.txt` and `gstar_zeros.txt`, and < 3529. ✓ Fixed.
* §2: "(no new primes from constants)" added to the pooling hypothesis; recovery paragraph retitled "Recovery at this p (not
  a minimality assertion)"; `8 = A³` (A = 2 from the forced 3105 answer) — this neatly removes the constant from the
  recovery map. ✓
* §1: "Recovering an integral d requires ab | x" ✓ (clarified).
* §0 label/review line: accurate except one detail — my two-donor (543/3105) check was an independent **Python**
  (a,d,c)↦b enumerator, not C. Optional: "Opus independent C (y-loop, two donor enumerators) and Python two-donor check".

## 2. §4 shared-gap miss — CERTIFIED, correct

Logic: shifting x by (p−q)/4 (q ≡ p mod 4) preserves k = 4x−q = 4X−p. Any N_II answer at p produced this way has gap k,
so k must lie in gaps(p); refactoring X or combining same-k donors cannot change that. An adversary picking at each q an
answer with k ∉ gaps(p) defeats the route. ✓
* `gaps()` completeness: a ≤ b, ab ≤ abd = x ≤ (q+1)/3 ≤ (p+1)/3; every k | a+b with k ≡ 3 (4) (forced since q ≡ 1 (4));
  q = 4abd−k ranges over all d. Every (a,b,d,k) with k | a+b, k ≤ a+b is an answer (ck = a+b). ✓
* Author replay `timeout 90` (0.2 s): asserts pass.
* **Independent replay** (C, (a,d,c)↦b enumeration, k = 4abd−q checked against (a+b)/c): gaps(2521) = {23, 31, 55};
  all **605** odd non-squares q ≡ 1 (4), 5 ≤ q < 2521, have answers, and every one has an answer with a gap outside
  {23,31,55}. ✓ Scope ("does not address choosing favorable answers", q ≡ p (4) only) is stated correctly.

## 3. §5 one-step translation criterion (5.1) — PROVED (elementary), correct incl. dyadic and p-coprimality

Checked line by line:
* With s = x+y, y−x = t: 4xy = s²−t², so 4/p − 1/x − 1/y = D(s)/(pxy), D(s) = s(s−p)−t² = 4xy−ps. Restricting the third
  term to 1/(pZ) loses nothing when p ∤ xy (a p-free third denominator cannot produce the p in 4/p).
* Z = xy/D integral ⇒ D | ps; p ∤ xy and 4xy = D+ps ⇒ p ∤ D ⇒ D | s ⇒ 0 < D(s) ≤ s.
* D(s) > 0 ⇒ s > p (t ≥ 1). D(s+1)−D(s) = 2s+1−p > s+1 for s > p, so once D > 0 every later D(s') > s'. Hence only
  s = S (least s with D > 0) can work; `S = ⌊(p+√(p²+4t²))/2⌋+1` equals `(p+isqrt(p²+4t²))//2+1` exactly. ✓
* At s = S: xy = (D+pS)/4, Z = (1+pE)/4 with E = S/D, integral iff pE ≡ 3 (4) iff **E ≡ 3 (4) for p ≡ 1 (4)** (dyadic
  condition; for p ≡ 3 (4) it would be E ≡ 1 (4) — the note restricts to p ≡ 1 (4)). Parity S ≡ t (2) for integral x. S > t
  since √(p²+4t²) > 2t. ✓
* Converse p-coprimality: if (5.1) holds and p | xy, then p | 4xy − pS = D | S = x+y, so p divides both x and y and
  4 = 1/x' + 1/y' + 1/Z ≤ 3, contradiction. ✓ So (5.1) needs no separate p ∤ xy check, and uniqueness holds.
* "Skipping the first sum for parity cannot recover a p-free pair later" follows. ✓
* **Independent brute force** (C; for each prime p ≡ 1 (4) and gap t, all x < 2p/3 — exhaustive because 1/x+1/y ≥ 3/p and
  x < y — test whether pxy/D is an integer divisible by p with p ∤ xy; identity re-verified in 128-bit):
  * all primes p ≡ 1 (4) ≤ 4000, all t ≤ 3p: 1 492 647 pairs, 2238 hits, **0 mismatches** with (5.1) (incl. equal x and Z),
    **0** cases with two solutions;
  * all primes p ≡ 1 (4) ≤ 400, all t ≤ p²+2p (covers general donor gaps, which can reach ~p²): 1 837 903 pairs, 439 hits,
    0 mismatches, 0 multiple.

## 4. Donor rays, examples, ray failure, coverage

* Identity: 1/a+1/b = λ²g / (λ²(λ²−1)g²/4) = 2/q, t = λg. λ = 2 (g even): t ≡ 0 (4), q = 3g/2 < p ⇔ t < 4p/3; λ = 3:
  t ≡ 0 (3), q = 4g < p ⇔ t < 3p/4. Script ranges match. ✓ Donors may be even q; they are explicit identities, so
  "unconditional" is right.
* All 14 printed examples + the 1009 donor re-verified with exact fractions (2/q = 1/a+1/b, x−a = y−b, 4/p = 1/x+1/y+1/z,
  p ∤ xy, p | z): all ✓. Shifts of both signs occur (e.g. 577: −101, 2521: +722). ✓ 2521: S = 2660, t = 608, D = 76,
  E = 35, z = 55 610 739 ✓; 577: S = 707, D = 101, E = 7 ✓.
* **Ray failure at 1009, independent**: brute force over all t ≤ 3p at 1009 finds exactly two paying gaps, **t = 602 and
  t = 1178**; neither is ≡ 0 (4) or ≡ 0 (3), so both rays fail. ✓ t = 1178 = 2·31·19 is the q = 600 donor (V = 1922 =
  2·31², L = 722 = 2·19², V−L = 1200) ✓, and D = 38, E = 47 ✓. t = 602 is **not** a binary-donor gap below p (every
  factorisation V = du², L = dv² either has V−L ≥ 2p or V odd vs t even), consistent with the note naming only q = 600.
* "Remaining payment": VL = t² (L = (a−b)²/V), converse with parity/size tests, (d,u,v) parametrisation, and
  gcd(D,S) = gcd(S, t²) = gcd(S, VL) all ✓. "Must force D/gcd(S,VL) = 1" ✓.
* The 14-input list is labelled EVIDENCE and "not the entire F4 list" ✓; the rays are explicitly "not universal" ✓.

## 5. Required vs optional

Required:
1. **§0 does not record §§4–5.** Result/Label/Triage describe only §2. Add, e.g.: "§4 shared-gap collision misses at 2521
   (CERTIFIED, METHOD-CX/NULL); §5 exact one-step common-translation criterion (5.1) for Type I at prime p ≡ 1 (4)
   (PROVED, elementary; cross-checked by brute force), λ = 2, 3 donor rays succeed at 14 listed primes (EVIDENCE) but both
   fail at 1009 (CERTIFIED)". Triage of §5 plausibly METHOD-CX (rays) with the criterion as a lemma; STATUS delta none.

Optional:
2. §0 label: two-donor check was Python (see §1).
3. §5: say explicitly that (5.1) depends on the donor only through t (so the donor question is purely "which t are
   reachable"), and that the third denominator must contain p when p ∤ xy (one line justifying the 1/(pZ) normalisation).
4. §5 "Remaining payment" closing sentences (squares, 8 vs 4) are Assessment; label them so.

## 6. Not checked

* The z94 comparison beyond confirming §§8–9 rank by harmonic error / fix a first denominator (as stated).
* (5.1) for p ≡ 3 (4) (not claimed) and for t > p²+2p at small p, or t > 3p at p > 400 (beyond what the proof needs).
* The "Type I obstruction at squares" remark and the numerator-8 remark (Assessment).
* Priority outside the repository; the criterion is elementary and likely classical in spirit (Type I with fixed y−x).

Replays (all `ulimit -v 1000000`, ≤ 7 s): author `scripts/z96_conv_shift.py` at cda8a82ce; my `/tmp/xr/{gap.c, tr.c,
tr2.c, r1009.c, ex.py}` (not committed).
