# Hostile cross-lab audit: `notes/z99/RECORDS.md` and `scripts/z99_records.py` at `ce4536ca6`

Reviewer: Claude Opus 5.5 (Anthropic), cross-lab for this Astra-authored note. Audit only: no research origination and no master-file edits.
Scope read: RECORDS §§0–3, the script, `notes/z96/SIGNS.md` §§7–8, `notes/z86/WILD.md` §0 and §4 (including the z86 correction), FRONTIER §2.1 (★), and the OPERATIONS/AGENTS review rules.

**Verdict: ACCEPT-WITH-FIXES (minor, wording and labels only).** I found no mathematical error. Every finite count in the §2 table matches an independent engine (below), so §2 can be upgraded from EVIDENCE to CERTIFIED. The §3 theorem is correct relative to its stated inputs.

## 1. §1 (elementary) — checked by hand and numerically
* G=n/(xy). Payment `n | pdxy` gives the triple (dx,dy,pdxy/n), and p∤n since n≡4dxy (mod p). The converse at d=1 is correct.
* The reduction `b=4Dah−p(a+h)` with D=dg holds, and b is prime to p, a and h because gcd(a,h)=1 and p∤Dah. Payment ⇔ b|D ⇒ b|a+h, and `4Eah=pe+1`. Sign check: e≡3 (4) because p≡1 (4). For `(ah/p)=(ah/e)`, write ah=2^s·m. Then (ah/p)=(p/m)=(−e/m) and (ah/e)=(2/e)^s(e/m)(−1/m). When s≥1, 8|pe+1 with p≡1 (8) gives e≡7 (8), so (2/e)=1. Since e|a+h is prime to a, `(−a²/e)=−1`. Therefore χ(xy)=−1. **Correct.**
* The remainder formula `b=ah−(p mod a)h−(p mod h)a` holds **at payment** (it uses b≤(a+h)/3, i.e. e≥3). The note's wording "for fixed coprime a,h … is recovered" should say "at payment".
* Example p=193, (x,y,d)=(5,138,10): n=1, χ(50)=+1, χ(1380)=−1, χ(5)=−1, χ(2)=+1. **Confirmed.**
* Numerical check (my script, Python Fraction): I took every paid gap at 25 primes ≡1 (24) below 1500, with x≤y≤60, all d<p and **no sign restriction**. That is 197 configurations. Each one satisfies D≡0 (b), b|a+h, 4Eah=pe+1, e≡3 (4), χ(xy)=−1, the remainder formula and the identity for E(ab,bh,pah). **0 failures.**
* The SIGNS marking and (1) are correct. With j=4Eab−p, we have jh=pa+b. The donor `u(ab,−bt,−pat)` satisfies 4/p exactly whenever k|pa+b, 0<k<p and k≡p (4ab). Since b/(pa) is reduced, the last ratio fixes (a,b), so (1) is exact for this marking, and a↔h gives the other marking. **Fix (wording):** SIGNS §8 proves that II→I is impossible. So (1) in both orders is the *complete* test for any two-negative signed donor (Type I or II) that preserves a ratio containing the p-slot. The sentence "The I→II route of SIGNS §8 is not tested by (1)" is true but irrelevant, because I→II produces Type II outputs, not these Type I records. I suggest replacing it with the completeness remark, or deleting it.

## 2. §2 enumeration proof and table
* The proof is correct. At fixed (d,x), the gap increases in y, so only the first eligible y matters. For x>x₀=⌊p/(2d)⌋+1, the pair (x₀, first opposite sign ≥x₀) has y′≤y and a strictly smaller positive gap. For d>⌊p/2⌋+1, x=1 is forced and y is the least nonresidue, and the gap increases in d. All the excluded configurations are *strictly* beaten, so none of them is a tie, and the tie counting is complete. The script implements exactly this. p|y is skipped because sign 0 never gives a product of −1.
* The actual-budget remark (G/d is the d=1 problem) is correct, because χ(dx)χ(dy)=χ(xy).
* **Independent replay (Opus C engine, different algorithm).** The engine scans *all* pairs x≤y with x≤p/2+1 (the elementary dominance above), opposite Legendre signs and p∤xy. It takes the minimal d per pair, or d=1, and compares with exact `__int128` cross-multiplication. Pass 1 computes G\* = the minimum over y≤Y₀. Then each x is scanned up to `max(Y₀, ⌊pxQ/(mQ−xN)⌋)`, where G\*=N/Q and m=4x⌈p/4x⌉−p (or 4x−p at d=1). This bound is my own: any admissible 4d is ≥p/x+m/x, so a gap ≤G\* forces p/y ≥ m/x−G\*. Every tail bound came out ≤Y₀, so the scan is complete. Y₀=2·10⁴ for 193 and 409, and Y₀=10⁶ for 2521 and 3361. Records are then swept with ties and paid sets are tested with n|pdxy. Results:

|p|d=1 paid/records|all-d paid/records|final gap|all-d paid with (1), either order|
|---|---:|---:|---|---:|
|193|1/8|5/18|5/154546|3|
|409|2/14|8/16|11/1446738|1|
|2521|0/29|2/23|11/334590274|0|
|3361|2/28|14/31|11/792393564|1|

  The paid (x,y,d,n) lists are identical to the script's output, including 2521's (27,43,38,2) and (54,86,19,4), which are the same triple (1026,1634,·) with (a,b,h)=(27,2,43). The donor column was recomputed separately by brute force over all 0<k<p rather than by divisor enumeration, with an exact Fraction check of each donor. A smaller first engine (a full O(Y²) scan with no x restriction, Y≤2·10⁴) agreed exactly at 193 and 409. At 2521 it gave smaller counts, which is expected: records occur up to y=530254, beyond that engine's range.
  Author replay: `scripts/z99_records.py` reproduces the table in about 0.2 s.
* **Label fix:** the §2 counts are exact finite computations with two engines that use different algorithms and different completeness arguments, so they qualify as **CERTIFIED**. Suggested wording: "(author Python first-eligible-y engine + Opus C full-pair scan with independent tail bound, `data/z99/xreview/REVIEW_RECORDS_OPUS.md`)". The interpretive sentence "both the actual-budget assertion and the attempt … fail at this prime" is correctly scoped to the (1) donor test.

## 3. §3 theorem — checked step by step; correct relative to inputs
* **Sterile point.** The note uses only the *Construction* paragraph of WILD §4: no positive rational-coefficient polynomial triple holds integrally on a progression through π (rel. ET Prop. 1.9 and the z80 sterile-line input, with q=73 allowed). It does not use the withdrawn Part B "single coordinate" claim. This deserves an explicit sentence, because the p-slot here is `EPah=P(eP+1)/4`, i.e. exactly of the excepted shape `P·D(P), D(0)=1/4`. That is harmless, since all three coordinates `b(eP+1)/(4h)`, `b(eP+1)/(4a)` and `P(eP+1)/4` are polynomials with positive coefficients, and the identity holds in P because a+h=be. **Suggested fix:** add "(WILD §4 Construction; not Part B)".
* **CRT and Linnik.** The modulus is 4M²ℓ, and ℓ>H²>H is prime to 4M². ℓ≡2 (3) gives ℓ≠3, so −1/3 is a unit mod ℓ, and π is a unit, so the class is reduced. Linnik gives log p ≪ log(4M²ℓ) ≪ H by Chebyshev. 3p≡−1 (ℓ) forces p≥(ℓ−1)/3>H. Implicitly H≥73 is needed (so that r|M and every prime below 73 divides M), and "large H" covers this. π=1 at 2, 3, 5 and 7 gives p≡1 (840) and p≡1 (8), so (2/p)=1. The least nonresidue is 73 by reciprocity: p≡1 (q) for q<73 and p is a nonresidue mod 73.
* **Type I existence.** e=3, b=(ℓ+1)/3, E=(3p+1)/(4ℓ), and 4|3p+1 since p≡1 (4). The argument for p∤b (ℓ+1=jp, j≤3 ⇒ ℓ|3+j) and E<p is correct.
* **No payment for y≤H.** Here a,h≤H, so 4ah|4M² and the divisibility holds on the progression P≡π (mod 4ah). That progression is primitive and passes through π. The polynomial-triple contradiction is valid and independent of d. **Correct.**
* **Strict drops.** r∤s because p≢1 (mod 73) (π is a nonsquare there). s≤r^k≤√H, so s|M and p≡1 (4s). Then χ(s)=+1, using (2/p)=1 for even s, and χ(y)=−χ(s)=−1 because k is odd. The CRT step `p≡3y−(3s−1) (mod 4y)` holds: modulo 4s it needs 4|3(r^k−1), which is true since 73≡1 (4). d is integral, 0<d<p, and the gap is (3s−1)/y<3r²/√Y. Every gap at y≤Y is ≥1/Y², so the minimum at Y′=⌈16r⁴Y⁴⌉ is ≤3/(4Y²)<1/Y², a strict new record in (Y,Y′]. Iterating within Y≤c log p≤H gives ≫log log log p strict records. The record and drop logic is **correct**.
* **Not machine-checked:** I wrote a toy numerical run of the §3 drop congruences (r=5, H=30), but it was **aborted before completing**, because its prime search trial-divided a ≈10²⁸ integer. The toy check therefore did not run, and §3 rests on the hand verification above.
* **Scope and label.** "PROVED (rel. §3 inputs: WILD §4 Construction [ET Prop. 1.9, z80 sterile line], Linnik, PNT in progressions, Chebyshev)" is accurate, and no Dickson or abc input is used. The scope sentence (not an exclusion of eventual payment, not an ES counterexample) and Triage METHOD-CX / STATUS delta none are appropriate. Nothing here claims ES.

## 4. Remaining minor items
* §0 Review line: change to "cross-model (Opus, this file)".
* F1 ("empty on units with square Jacobi input") is cryptic; spell it out. F4 is **correct as written**: 409 *is* a (★)-failing prime (the first of the 14 zeros ≤10¹⁰, FRONTIER §2.1, `data/z58/screens/star_prime_zeros.txt`), yet its records pay (8/16 all-d). 193 and 2521 are instead b=1-line (López Type A) failures, FRONTIER §2.1. Optional: cite those two sources in F4. *(Corrected in a follow-up commit: the first version of this review wrongly said 409 is not a (★) zero.)*
* No master files quote RECORDS at `ce4536ca6`, so there is no consistency duty.

## Appendix: replay
* C engine: `data/z99/xreview/records_opus.c` (standalone, libc only; usage `records_opus <p> <mode: 0=d=1, 1=all-d> <Y0>`; prints the paid records on stdout, G\*/Ymax on stderr, and a final summary line `p=… records=… paid=… final=… Ymax=…`). `Ymax=Y0` in the summary means every per-x tail bound was ≤Y0, so the scan is complete. Replay from the repository root:

```
d=$(mktemp -d); gcc -O2 -o $d/records_opus data/z99/xreview/records_opus.c
(ulimit -v 3000000
 for p in 193 409;   do for m in 0 1; do timeout 600  $d/records_opus $p $m 20000;   done; done
 for p in 2521 3361; do for m in 0 1; do timeout 1500 $d/records_opus $p $m 1000000; done; done)
```

  This is single-threaded (one compute process), uses <100 MB, and takes about 1 min in total. The expected summary lines are the §2 table. The 193, 409 and 2521 lines were re-run from the committed file after the copy. The file is byte-identical (sha256 `b1674a0c…3a5a`) to the source used for 3361 in the audit.
* The first O(Y²) engine (no x restriction) is not committed. It served only as a cross-check at 193 and 409.
* Python checks: the §1 lemma sweep and the brute-force donor recount, both standard library with Fraction, run under `uv run --offline --no-project`.
