# Review C (Opus, hostile, targeted) — z136 FOLD at `4c04296bf`

Reviewed: `git show 4c04296bf:notes/z136/FOLD.md`. The diff `fe0055107..4c04296bf` touches only `notes/z136/FOLD.md`, with no lane
scripts or data. I focused on `94ea0c03e..4c04296bf`, the response to reviews A (`ea43462d8`) and B (`b1d44c436`).
Author: Astra (GPT). Reviewer: Opus (Claude), cross-lab.

## Verdict: ACCEPT-WITH-FIXES (editorial only)

The §5 repair of planting rows 3–4 (`n≡23 or 47 (72)`) is correct and complete, and I found no residual error in it.
Every consequence stated in the §5 theorem survives. I checked this by hand and with an independent replay. The other
post-review edits (the displayed Theorem, the §1 `p|G` sentence, the `h|4` wording, the "relative to `p≡1 (840)`" scope,
the renaming in §4, the "unreviewed aside" label, the repeated-3 remark, and the prime-power line in the §5 deletion) all
match what A and B asked for. None of them changes any logic.

Nothing here is a proof of ES. There is no CLAIMED item and no major flaw. Triage BARRIER-SCOPED and STATUS delta none
both stand.

## Required fixes

1. **§0 Review line.** Cite this review (C) as the follow-up audit of the §5 repair. Change "await follow-up audit" to
   "§5 repair audited in C". The QUOTIENT aside remains unaudited.

Optional:
* **§5 last-rows paragraph.** In "`en≡1 (3)` gives `e≡−1 (3)`", say why: `p≡1 (3)` (from 840) and `9l≡0`, so
  `en≡p≡1`, and `n≡2 (3)`.
* **Erratum.** Mention that at `n≡71 (72)` the failure is in fact a full three-row ★ with prices `1,2,4` (see the replay
  below), not just one leaf. This is harmless: the theorem allows ★ stars. It also explains why the bad plants do not
  touch the deletion count.

## Hand check of the corrected rows 3–4

Setup: `n` prime, `t=(n+1)/12`, `u=3`, `G=1`, `l=4/h`, `w=l`, `c=ht`, `A=3t`, `d=ht²`, `p≡−9l (n)`.

* **Progressions.** The residues mod 72 that are `≡−1 (24)` are exactly 23, 47, 71. Excluding 71 is the same as
  `n≢−1 (9)`. For 23 and 47, `n+1≡24,48 (72)`, so `t≡2,4 (6)`: t is even and `3∤t`. Both are units mod 72, so the
  PNT/BT supply is unchanged up to the constant 2/24 instead of 3/24.
* **Equations (2).** `n=wuc−1=3lht−1=12t−1` ✓. With `e=(p+9l)/n`, `v=eht−3`:
  `n v=(p+9l)ht−3n=pht+36t−36t+3=pht+3` ✓, which is `nB=A+pd` with `B=tv`. Also `p=3lv−e`: `3l(eht−3)−e=e(12t−1)−9l=p` ✓.
  `d/(d,A²)=ht²/(t²·(h,9))=h` ✓, and `d|4A²` ✓.
* **Primitivity.** `en≡p≡1 (3)` and `n≡2 (3)` give `e≡2 (3)`. Then `v≡eht≢0 (3)` since `3∤e,h,t`. So `(u,v)=1`, and
  `gcd(A,B)=t·gcd(3,v)=t`. Hence `C=t`, `G=t²/(d/h)=1`, and `u=3` is the true primitive coordinate. Also `(u,c)=1` and
  `(v,c)|3` with `3∤c`, so `u,v,c` are pairwise coprime ✓.
* **Parities against §1.**
  * `h=2`: `p+18≡3 (8)` and `n≡7 (8)` give `e≡5 (8)`, so e is odd. t is even, as §1 requires at `h=2`. `e+w=7≡3 (4)` ✓.
  * `h=4`: `p+9≡2 (8)` gives `e≡6 (8)`, so e is even, as §1 requires. `e+w=7≡3 (4)` ✓.
* **Sign.** p≡1 (4), so `(n/p)=(p/n)`.
  * `h=4`: `(−9/n)=(−1/n)=−1` since n≡3 (4).
  * `h=2`: `(−18/n)=−(2/n)=−1` since 23 and 47 are both ≡7 (8).
* **Isolation.**
  * At slot `pA`, (6) forces `u≡1 (4G)=1 (4)`, and `u=3`. Directly from (4): `t(ht−12b)=8b` (`h=2`, `b=⌊t/6⌋`) or
    `t(4t−12b)=8b` (`h=4`, `b=⌊t/3⌋`). Writing `t=(6 or 3)b+r`, `r=0` forces `b=0` and `r≥1` makes the left side too big.
    So there are no solutions ✓.
  * At slot `pB`, §2's test forces the kept coordinate to be the smaller one, but `v≈eht≫3`.
  * A second near row at either slot is excluded by §3 (at most one per slot).
  * By the §§1–4 Theorem, a multi-pair class must contain an ordinary center sharing a slot with every other row. The
    planted row cannot be a leaf, so the class is a singleton. This holds unconditionally, and the deletion is not needed
    for these rows ✓.
* **The erratum's failure mode.** If `n≡71 (72)`, then `t=6t′` and `3|v`. So `A=9t′`, `B=9t′(v/3)`, `C=9t′`, `G′=9`,
  `u′=1`. Then (4) at depth 0 reads `ht′=4b`, which holds with `b=t′/l` since t′ is even ✓.
  * At `p=453601` and `p=229321`: `453601=840·540+1`, `229321=840·273+1`.
  * `71·459990=32659290=18+72·453601` ✓ and `71·465102=33022242=18+144·229321` ✓.
  * The ordinary partners `71·6389=18+453601` (f=1) and `71·6460=18+2·229321` (f=2) ✓.
* **Compatibility.** The new restriction is on n, not p. The pins `p≡−18,−9 (n)` sit at new primes `n>Y` and are coprime
  to the prefix modulus. They are compatible with `p≡1 (840)`, with the symbols through Y, and with `p+5` squarefree
  (`p+5≡−13,−4 (n)`, nonzero for n>13). "Eligible prime" in the no-second-prime clause now means the corrected
  progressions. Primes `≡71 (72)` that happen to meet the pin create only ★ stars, which the theorem allows. They do not
  touch the J-counts or the disjointness of the planting events. Neither the planting bound `≫_J(log Y)^{−4J}` nor the
  deletion `O(Y^{−2/3+o(1)})` changes.
* **Rows 1–2 recheck, consequences only.**
  * Row 1: `5∤V` since `p+5≡1 (5)`. `V≡6·3≡2 (8)`, which gives pattern `1,2,4`. b is odd.
  * Row 2: V is odd, which gives pattern `1,1,4`.
  * Distinct plants are below 2Y, so they cannot be inverse mod p.

## Independent replay (scratch `/tmp/tmp.9zuugSJ0b3`, one process, `ulimit -v 800000`, <1 s each)

* The author's embedded script ran as is and printed `30`. I counted the primes ≤1000 in 23 and 47 mod 72 by hand: there
  are 15 (23, 47, 167, 191, 239, 263, 311, 383, 479, 599, 743, 839, 887, 911, 983), giving 30 checks ✓.
* My own script enumerates the full class from both small ends, with all `d|4A²`. For p<10⁶ it also enumerates lifts
  `A+kp`, k<3, at both residues, as a partial check of the §1 small-end lemma. I ran it on the first 3 primes `p≡1 (840)`
  with the pin, for each price:
  * corrected `n=23, 47, 167, 191, 239, 263, 1103, 2063`: **48/48 classes are singletons** with the planted price;
  * excluded `n=71, 359, 431, 503`: **24/24 are three-row ★ stars**, with prices `[1,2,4]`.

## Not checked

* §§1–4: I relied on the line-by-line audits and exhaustive replays of A and B. I only re-read the edited sentences for
  logic preservation.
* The §5 deletion analysis and the analytic constants, beyond the unchanged structure.
* ALLOY §6 and the row-1 "no disjoint list output" claim (taken as inputs).
* The finite control at 5569, the QUOTIENT aside, and priority.
