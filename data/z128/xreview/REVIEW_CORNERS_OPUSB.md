# REVIEW_CORNERS_OPUSB — independent hostile review of `notes/z128/CORNERS.md` at `5ddf090d1`

Reviewer: Opus 5.5 (Claude, other lab from the Astra author), side-agent `z128-rcornersb`.
Object: `git show 5ddf090d1:notes/z128/CORNERS.md`. The diff `752b47eba..5ddf090d1` touches only that note: no scripts or data were committed.
Read for context: MIDDLE §§0–5 (`notes/z127/MIDDLE.md`), TILT §1, and DIAMOND §§3–4 at the same commit.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is correct. I agree with STATUS delta none.
No CLAIMED proof of ES. I found no flaw that invalidates the stated theorem. Every deduction I checked holds by hand, and every finite claim holds in an independent replay. The main fix is about scope: the note **under-states** what it proves (F1).

## 1. What was checked, and how

All scratch work was in `mktemp -d` (`/tmp/corners_rev.ERgDuT`), using `uv run --offline --no-project python`. Each process ran under `ulimit -v 4000000` with a timeout of 95 s or less, one process at a time. The engine is my own and shares no code with the author, who committed none.

* **Verifier.** Given full doubled-digit lists, the verifier builds the TILT (1) rectangle `E(i,j)`. It checks:
  * every entry is positive;
  * `E(n,m)=1`;
  * the actual matrix identity `D·F = J·G·J·D` with `A^k=[1,0;2k,1]`, `B^k=[1,−2k;0,1]`;
  * the parities;
  * that some interior power is above one (a break);
  * that no label is divisible by p.

  For calibration, the verifier accepts MIDDLE's flat pair at 257604601 (`(6,6)`, no break) and MIDDLE's `3D` refit (`(4,8)`, with a break).
* **§1, (1)⇔(2) and the four-step donor.**
  * I checked the algebra of both directions by hand: `c=(bp+n)/(4ab−1)`, `4ac−p=k`, `mn=ac+k`, and `n` a unit mod k because `gcd(n,k) | 4mn−5k=p`.
  * I recomputed `E₂₁=2[(4ab−1)c−pb]=2(bk−c)`, and `E₂₂=(E₁₂E₂₁−p)/E₁₁=(4mn−p)/k=5`.
  * I checked that `mn≡4 (5)` together with `n≡3 (5)` gives `m≡3 (5)`.
  * The D₄ digit `(4+2n)/5` is even, and its f-neighbour is `5p≡5 mod 8`.
  * Numerically, every (1) solution found maps to a (2) solution. My first (2) enumerator missed some solutions because of a bound on b, which was my bug.
  * Every D₅/D₄ prefix built from actual donors had label 5 or 4 respectively.
* **§2, lemma (4).**
  * I re-derived by hand the free digit `φ=(σ+ux+Ud)/(ud)`, from `σ=K(φ,F)d−K(F)x`.
  * I also checked (4) against an independent construction. The construction solves the two free digits from the targets `σ,τ`. It then runs the TILT recurrences and checks that the corner equals e. It derives the seam digits from TILT (3) and verifies the assembled return.
  * Over rows 1–6, the first 2500 primes `p≡1 mod 12`, and every factor pair `36p+1=qQ` with `q≡7 (12)` (17,832 instances, using actual neighbours and not the p=1 substitution), "(4) holds" coincided **exactly** with "the construction yields a verified positive return". There were 257 positive cases and no mismatch.
* **§2, the eight rows on actual primes.**
  * I used the first 1500 primes `p≡1 mod 120` above 120000, every factor pair with factors ≡7 mod 12, and both orientations.
  * Rows 1–6 were exercised 89/4/31/30/22/5 times. The donor rows 7 and 8 were built from actual (1) solutions found by search, 302 and 568 times.
  * **All 1,051 builds verified**, with switch counts `(6,6),(4,8),(4,8),(4,8),(6,6),(2,10),(8,4),(8,4)` as the note says. Each had a break, no non-positive digit, and no label divisible by p.
  * I also hand-checked row 1 from scratch: `u,U,U′=90,53,17`, `v,V,V′=2,1,1`. Row 1 gives `Q≡127 (180)` and `5q≡455 (900)`, so `q≡91 (180)`. I hand-checked the note's D₅ example line as well.
  * I recomputed `u,v` for every row and confirmed `uv=36de`, `ij=de`.
* **§2, coverage.**
  * I recomputed S from MIDDLE §5's 22 exclusions: it matches exactly, and it is closed under `t↦37/t mod 432`.
  * The pair set has 56 elements, as claimed.
  * With the donor rows applied first, the deletion counts are `20,8,20,4,1,1,1,1`, total 56, exactly as stated.
  * All the row moduli divide 4320, so each deletion is decided by the residues mod 4320.
* **§3.**
  * Hand checks:
    * `3|(p+35)/4`;
    * `X≡4` when `p≡2 (7)`, and `X/2≡4` when `p≡4 (7)`;
    * `4|X` when `p≡9 (16)`;
    * `(k,c,n)=(3,1,8)` when `p≡17 (32)`;
    * the 840-classes reduce mod 7 to `{1,2,4}`, so `p≡1 mod 3360` follows;
    * `(p+7)/8≡1 (7)`;
    * the Type II identity `4/p=1/X+A/(ptX)+B/(ptX)` for any divisors `A,B` of X with `A+B=7t`.
  * By machine, I took all 3309 primes `p<3·10⁶` in the six Mordell classes with `p≢4 (5)`:
    * every prime not ≡1 mod 3360 has a hit at k=7 (n=3) or k=3 (c=1, n=8);
    * every prime ≡1 mod 3360 that has a prime factor of `(p+7)/8` not ≡1 mod 7 has a hit at k=7 or a Type II (161 such primes, each Type II exactly verified).
* **Sanity check on the hypothesis (not claimed by the note).** 117 primes `p≡1 mod 3360` below `3·10⁶` survive §3's restrictions. All of them nevertheless satisfy (1) at some `k≤43`: k=3 for 46 of them, k=7 with other n for 14, and so on up to k=43. So "no (1)" is a severe condition. This is EVIDENCE only.

**Not checked:**
* the upstream MIDDLE §§3–5 comparison, which I took as reviewed (A, B, C);
* TILT §1 closure and the EISEN §10 realization;
* that a high-price optimizer or narrow cut exists;
* priority beyond the remark in §3 below;
* (4) for prefix types other than g-only, beyond the two donor rows;
* any prime above about 5·10⁷.

## 2. Substance

The logic chain holds: (6) at r=3 makes every exact three symmetric and flat (MIDDLE §3). Any 12-switch positive return with a break or unequal counts is therefore a contradiction. Each row builds one such return from residue data alone. The coverage then covers every corner pair allowed by MIDDLE §5.

**The main issue is that §0 understates the result (F1).** Rows 1–6 use only g-only prefixes from both ends. They never use (1). Their congruences depend only on `p≡1 mod 120` and `(q,Q) mod 4320`. So under (6) at a Mordell prime they already exclude **34 of the 56 pairs unconditionally**. The remaining 22 pairs are:

    (7,3091) (19,2503) (199,2323) (211,2887) (343,2179) (379,2143) (559,1963) (739,1783) (883,1639) (1063,1459)
    (1099,1423) (1159,2803) (1243,1279) (1363,2599) (2539,4303) (2719,4123) (2899,3943) (3079,3763) (3223,3619)
    (3259,3583) (3403,3439) (3667,3751)

The donor rows only have to cover these 22. So the honest statement is twofold: (a) a new corner restriction that needs no (1); and (b) no (1) is possible on these 22 pairs, hence anywhere. The current phrase "(1) always gives a competitor under the corner restrictions" is true, but it hides (a).

**The method is not saturated (an alternative to the method).** I ran a bounded residue search under `p≡1 mod 120` only. It covered:
* g-only left and right prefixes with powers 1–4 and lengths at most 4 (about the first 132 of 341 left prefixes);
* bridge lists with continuant at most 3000 and length at most 9;
* `uv=36de`, all `ij=de`.

It found **13 more unconditional rows**. Each was verified by the actual construction on real primes (267 builds, all verified). Together they delete 11 of the 22 remaining pairs. Rows are written (left; right; F; I; i, j), with powers comma-separated:

    (–;1,3,1;1,1,1,2,2;1,4;4,5)  (1;3,1,3;1;7,1,2,1,7;2,60)  (1;3,1,3;5;17,1,1,1,2;10,12)  (2;1,1,2;15;1,1,1,2,2;20,2)
    (2;1,1,2;15;2,2,1,1,1;20,2)  (3;1,1,1,1;7,1,1;1,7;15,2)  (1,1;1,1,1;1,1,3;1,7;12,1)  (1,1;1,1,1;3,1,1;1,7;12,1)
    (1,1;1,1,1;13,1,2,1,1;–;4,3)   plus the four tape/orientation mirrors among the listed hits.

Unconditional survivors: `(7,3091) (19,2503) (199,2323) (883,1639) (1063,1459) (1159,2803) (1363,2599) (2539,4303) (2899,3943) (3403,3439) (3667,3751)`.
* A partial second pass using `p≡1 mod 3360`, which is legitimate once §3 is accepted, found nothing more in its explored region.
* Only part of the space was searched. If more rows deleted the last 11 pairs, then (6) at winding three would be impossible at every Mordell prime, with no use of (1). Even that would only be a stronger NULL at a putative obstruction, not ES.
* This is reviewer EVIDENCE plus verified constructions. It has had no second review, so the author should replay it before quoting it.

**Further cheap extension (optional).** In (1), the residue class `n≡3 mod 5` is what makes D₅'s neighbours `≡6 mod 10`, and what makes the D₄ digit integral. The classes `n≡1,4 (5)` give D₅ states with neighbours `(2m,2n)≡(8,2),(2,8) mod 10`. These are new right-end states that could carry further donor rows. Only `n≡2` reproduces the 1111 state. §3 also uses only `n=3` at k=7: any `n≡3 (5)` dividing `(p+35)/4` with `c≡−n (7)` is allowed.

**Priority.** §3's Type II step is the classical k=7 Mordell/Vaughan opposite-divisor test. Without (1) it already forces the prime factors of `(p+7)/8` into `{1,2,4} mod 7`. The new content is the removal of 2 and 4 via (1). The note's wording is accurate, but it could say that this part is classical. I did no external check.

## 3. Required fixes, by location

* **F1 (§0 Result and Scope, §2 "For coverage"; substantive).** State the unconditional corner restriction: under (6) at r=3 and a Mordell prime, `(q,Q) mod 4320` lies in the 22 listed pairs (rows 1–6 alone). Then state that the donor rows exclude (1) on those pairs. Optionally, after an author replay, add the 13 extra rows of §2 above, which cut the survivors to 11 pairs.
* **F2 (§0 Result, §3).** The restriction "every prime factor of `(p+7)/8` is 1 mod 7" uses MIDDLE §3's Type II exclusion as well as the absence of (1). Say so in §0, instead of the current "in particular" that follows "no (1)".
* **F3 (§2 table).** The notation is ambiguous. Strings such as `131`, `71`, `17`, `14` and `112` are lists of single-digit powers, but they read like multi-digit powers. I misparsed `17` at first, and the `u,v` check caught it. Use commas, and give `(n,m)` for each row. Also say that "12 steps" means `n+m=12` switches, which is 14 digits counting the terminals.
* **F4 (Label, §2).** The coverage and the eight-row residue check are a finite computation, but nothing was committed (AGENTS §2, §6). Commit a replay script in `scripts/`, or cite this review's replay. Label the coverage CERTIFIED, naming the engine and the independent replay. "Elementary" may stay for the hand algebra.
* **F5 (§2 proof gloss, minor).** TILT §1 asks for unit hypotheses separately for formal prefixes. Say explicitly whether the TILT closure and EISEN §10 realization of the bridged return need `p∤` labels. If they do, say why it holds: none of my 1,318 builds had such a label. Also add one sentence on positivity: the left prefixes are g-only, so `x,y≥0` and the free digits are positive.

None of these changes the theorem. F1 widens what the note should claim. F2–F5 are about form and replayability.
