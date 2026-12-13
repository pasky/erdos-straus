# Cross-lab follow-up audit (Claude Opus): `notes/z99/RECORDS.md` §4 and `scripts/z99_first.cpp` at 1ce322565

Reviewer: Claude Opus 5.5. This is an audit only, of §4, the part added at 1ce322565. §§1–3 are covered by
`REVIEW_RECORDS_OPUS.md`. Files were read via `git archive 1ce322565`. No master edits.

**Verdict: ACCEPT.** Every §4 claim I checked is correct, including all of the 12289 paragraph. I verified the 12289
claims with an independent record engine that has its own completeness bound. The author's 3·10⁸ scan reproduces
exactly. The algorithms in both bullets are complete as described. The label EVIDENCE (§4 computations: one author
engine, full range) is appropriate and should stay. My replay below covers the full range only as a *rerun* of the
author's engine. Independent re-engineering covers 12289 and a few spot checks only (listed precisely).

## 1. Mathematics of §4 (checked by hand)
* **Negativity of the forms.** `(5ℓ±U)²=20ℓ²±10ℓU=10ℓ(2ℓ±U)` and `(3ℓ±U)²=4ℓ²±6ℓU=2ℓ(2ℓ±3U)` mod p when `U²≡−5ℓ²`. The squares
  are nonzero: `5ℓ≡∓U` would force `30ℓ²≡0`, and `3ℓ≡∓U` would force `14ℓ²≡0`. In the six Mordell classes 2, 5, 7 and −1 are squares,
  so χ(|form|)=−χ(1)·… =−1, and each form has a prime factor q with χ(q)=−1. ✔
* **The one-copy test is a Type I triple.** Put `t=(Ar+1)/s`. Then
  `4/p = 1/(qW) + r/(qW(tW−r)) + 1/(pq(tW−r))`. This follows from `pr+W=s(tW−r)`, which is equivalent to `p=4qW−s`. The middle
  denominator is integral because r|W², and `tW>r` because `rs<4qrW`. The note does not display this triple. Optional:
  add it for self-containedness. ✔
* **Paid record ⇒ every prime q|E works** (x<y). Here `p+s=4Eab=4qW` and `r|W²`. The identity `sh=pa+b` follows from
  `4Eah=pe+1` and `a+h=be`. Then `b(4Ea²+1)=s(a+h)` and `gcd(s,b)|gcd(pa,b)=1` give `s|Ar+1`. Finally `se=4Ea²+1<pe` (h>a),
  so 0<s<p. χ(E)=χ(ah)=−1 holds because `4Eah≡1 (p)`, so a negative q|E exists. ✔ I also checked this numerically at all
  four 12289 paid records, for **every** prime q|E (including the residue q=2|134, which also works). Each gives a valid
  row and an exact Fraction check of the triple.

## 2. 12289 (independently re-engineered)
* ℓ=11 and p≡529 (840). The roots of `U²≡−5·121` are {5588, 6701}, and 11|5588, so U=6701 is the only primitive root. The forms
  are 6723=3⁴·83, 6679 (prime), 20125=5³·7·23 and 20081=43·467. The negative primes among them give **Q={11,23,43,83,6679}**. ✔
* By brute force over all W with 0<s<p and all divisors r of W², only q=11 has rows. There are 4 of them, all at W=280, s=31, and they include
  r=1600. The q=23, 43, 83 and 6679 rows are **empty**. The stated row gives `4/12289=1/3080+1/1220989+1/85741336120`. ✔
* **Records.** I used my own C++ engine (`rec12289.cpp`, reviewer-side, not committed). It keeps only x≤⌊p/2⌋+1, using the §2 dominance
  argument, which I re-checked: the replacement is strictly better, so no ties are lost. It sweeps y with sorted per-sign point
  arrays. For y≤20,000 it is cross-checked against a full brute force over all x. Completeness comes from a per-x tail bound:
  any pair with gap ≤ g\* needs `y≤px/(m_x−g\*x)`, with `m_x=(−p) mod 4x`. With Y₀=2·10⁷, **all tails ≤12,588,036≤Y₀** and none
  is infinite. The result is **37 records, 4 paid**. The record list is identical to the author's Python list, ending at
  (3073, 12588036, 1, 11), and the final gap is 11/38683034628. The paid records are (7,31,538,2), (14,62,269,4), (5,66,661,1) and (13,97,268,2), with
  **E=269, 269, 661, 134=2·67**. All are coprime to every member of Q. ✔ The author's
  `audit(12289,True)` replay prints the same four paid rows.
* **Extra pair.** For U=6701 the values are `|22ℓ±3U|`=20345=5·13·313 and 19861 (prime), and neither shares a factor with any E. ✔ Precision
  remark: the excluded root U=5588 would give 17006=2·11·773 and 16522=2·11·751. Both share the factor **2** with E=134, but 2
  is a residue and U=5588 is not primitive, so the statement stands. Optionally write "for U=6701".
* Minor: (7,31,538,2) and (14,62,269,4) are the *same* payment, (a,b,h)=(7,2,31), so there are three distinct paid triples. This is
  consistent with the §2 counting convention (ties included).

## 3. `z99_first.cpp` audit
* **Prime set.** p≡1 (24) with (5/p)=(7/p)=1 gives exactly the six classes {1,121,169,289,361,529} mod 840. Starting at 73
  loses nothing. The least-nonresidue search starts at 11, which is valid because 2, 3, 5 and 7 are residues in these classes.
* **`first`.** The cyclic predecessor of `−p/y mod 4` in the opposite-sign set minimizes `(τ−p/x) mod 4`, i.e. the
  minimal positive gap at y with minimal d. Points within a set are distinct (`xx'|x'−x` is impossible), and a zero gap is impossible
  (`xy|x+y` is impossible for x<y). Both facts are also asserted at runtime. The code comment "x+y=p with matching characters" is
  garbled, but the note's argument is right. Ties use `<=`, so the first paid record in y order is exact. On overflow:
  `4dxy=p(x+y)+n<p(x+y)+4xy≈6·10¹³` and `pdxy` are int128. A failure is loud (exit 1).
* **`short_row`.** W ranges over exactly `p/A<W≤⌊2p/A⌋` (A∤2p, so 0<s<p). The class `(ks−1)/A` lies in [1,s) since
  s≡3 (4). The complementary class is `−pW mod s`, and the cancellation is valid because `gcd(W²/r,s)|gcd(W,p)=1` (W<p). One
  of r, W²/r is ≤W. `k·s<A·p≤16p²<1.5·10¹⁸`, and `p·w` is small. Tonelli and `labels` are correct (`labels` only inserts prime
  factors with χ=−1. ℓ is tested first and separately).

## 4. Replays (≤2 processes, `ulimit -v ≤1.5·10⁶`, `timeout ≤1700`)
| run | result |
|---|---|
| author's `audit(12289,True)` | `12289 all 37 paid 4 …`, as quoted ✔ |
| author's `first99` (g++ with UBSan, exact §4 command) | 35 s, 43 MB, exit 0. Output: `count=506923 maxY=49916 at=28743961 least_misses=10`, and the ten (p, replacement) pairs are **identical** to the note's list ✔ |
| independent prime count (plain sieve, residue classes mod 840) | **506,923** ✔ |
| independent record sweep at p=28743961 (my engine, Y₀=6·10⁴, brute check y≤3000) | first PAID record at **y=49,916**, (x,d,n)=(26611,414,9) ✔ |
| independent brute force (Python: Q from scratch, exhaustive rows) at 120121, 196081, 3072001 | ℓ=19, 11, 29 have no row. The first working q in Q is 23, 13, 109, matching the note ✔ |

**Not independently re-engineered:** the full 3·10⁸ range of either test. The other seven replacement primes and the
remaining maxY values were checked only by rerunning the author's engine. EVIDENCE remains the right label.
No provider/auth/quota error occurred.
