# REVIEW_MIN_OPUSB — hostile cross-lab review of `notes/z126/MIN.md` §4 (+ interfaces)

Reviewer: Opus 5.5 (Claude). Author: Astra (GPT). Reviewed object: `6e991fc9f:notes/z126/MIN.md`, `6e991fc9f:scripts/z126_min.py`
(diff `c284767f2..6e991fc9f`: only those two files).
Scope of this review: **§4 in full** (finite enumeration, 4545 exactness, hand arguments), the **§0** label/scope/triage
lines insofar as they concern §4, and the **interfaces** §4 → §§1–2 and → TILT §§1,3,4 / EISEN §§6,9. §§1–3 were assumed as
stated except where §4 leans on them at a composite; §§5–7 not audited here (separately audited).

**Verdict (§4 + interfaces): ACCEPT-WITH-FIXES.** No mathematical error found. Every numerical claim of §4 replays
exactly with an independent engine using a different enumeration strategy. Fixes are about labels, provenance
and scope wording. Nothing here is or claims a proof of ES; no CLAIMED item, no major flaw.

## 1. What was independently replayed

All scripts were run in a `mktemp -d` scratch directory (`ulimit -v` ≤ 2.5 GB, one process, standard library only, `uv run --offline --no-project`).
They are not committed. The authors' script was also run from `git show` (0.15 s), and its output matches the note verbatim.

The independent engine (written from TILT §1 (1),(2) and the note's (1)) has these parts:
* **Matrices:** explicit products of `A=[1,0;2,1]`, `B=[1,−2;0,1]` powers, and the test `H·M(F) = M(G)·H` with
  `H=[0,1;N,0]`. This is not the authors' compact update.
* **Rectangle:** each `E_ij` computed from scratch by formula (1) with doubled digits. The recurrence is not used.
* **Enumeration:** a **full 12-step DFS** of one monotone path from `(1,0,0,−N)` by TILT (2), with
  `|Δ| ≤ ⌊√(N−1)⌋ = 67`, `d>0`, and pruning `d−1 ≤ 67·(steps left)`. It stops at `d=1` with i,j even and >0, and appends
  `x,y` as the last digits (TILT §1 closure). There is **no meet-in-the-middle join**, so the authors' depth-6 join,
  their residue keys and the reversal step are not reused.

Results:

| claim (MIN §4) | replay |
|---|---|
| 70 ordered unit pairs of winding 3 | **70**. The set is identical to the authors'. It is closed under reversal and also under `(F,G)→(G,F)`; 14 pairs have `G = rev F` |
| `(2,1,3,5,27,24,658)`, rev: a pair, all entries positive and coprime to N, profile `1,4,7,38,13,8,11,8,13,38,7,4,1` | exact |
| `(1,3,7,1,1,10,1241)`+rev and `(1,2,11,2,3,9,1147),(1301,1,4,10,1,27,1)` are unit pairs | exact. Doubled prices `(34,58,52,58,34)` and `(36,60,48,50,30)` respectively |
| unit minima of the five doubled prices `(30,46,16,46,30)` | exact |
| table none 46 / {1} 4 / {3,5,7} 16 / {9} 4 | exact |
| 32 depth-5 exteriors at the middle optimizers, all with contents `(1,1)` | exact: 16 pairs × 2 orientations × 1 optimizer (no ties). Contents are the gcds of (fA, gB) and (gA, fB) undoubled powers after orienting i odd |
| no formal one | **0** positive formal pairs of winding 1. This comes from the DFS directly, with no unit filter and without going through EISEN §6. Separately, a brute force of `4Dab − (a+b)/c = N` also gives no solution |
| without the unit filter all five doubled minima are 6 | **(6,6,6,6,6)** over all **272,696** positive formal winding-3 pairs from the unfiltered DFS (81 s). On 10,000 random pairs I re-checked the matrix equation and on 60,000 I re-checked positivity: no failures |
| witness `(1,1,1,4,40,1,1,1,1,163,1),(1724,819,1138)` | a pair, positive, non-unit. Profile `1,2,3,4,29,2,3,4,5,6,7,2,1`, doubled prices `6,6,6,10,8` |
| `4·148·14·17 = 31N+1` and `4/N = 1/2072+1/2516+1/160093080` | exact (`Fraction`) |
| 4549 prime, ≡1 mod 4; `4545 ≡ 9 mod 24` (F3 row) | yes |
| §1 Lemma on these data | it holds on all 70 unit pairs and on a 60,000-pair random sample of the unfiltered set. That sample has 392 ties, all adjacent, never at consecutive depths. Every choice of minima is monotone, and the steps satisfy `|h_s−h_{s−1}| ≤ 67` |

**Completeness argument checked by hand.** Each pair is found through its minimum-sum shuffle. That shuffle obeys
`|Δ|<√N`, and I re-derived this at composite N using only what MIN §1 / TILT §4 use:
* positivity, the cell identity `E_{i−1,j+1}E_{ij} − E_{i,j+1}E_{i−1,j} = N`, doubled digits ≥2 and the terminal 1's;
* at a mixed step, `d_s ≤` the alternative corner, by min-sum;
* a rise `δ ≥ √N` then persists, because `(dδ−N)/(d−δ) − √N ≥ 0 ⇔ (δ−√N)(d+√N) ≥ 0`.

So the bound is valid at 4545. The authors' script searches the range `t ∈ [d−67, d+67]` completely: every digit
`i ≥ x//(2d)+1` up to the ceiling is tried, and `t>0` is automatic. The authors' join is also complete, because TILT §1
reversal maps the f tape to the f tape with `E_{n−i,m−j}`. Their script asserts the matrix equation and every rectangle
entry for every output. The two engines agree exactly.

## 2. Hand arguments in §4 checked line by line

* **"No formal one" reduction.** `(a+b)/c ≤ a+b ≤ ab+1` gives `(4D−1)ab ≤ N+1`, hence `3ab ≤ N+1`. The D range
  `N < 4Dab ≤ N+a+b` is correct. "Cheaper odd" means winding 1, the only odd winding below 3, and EISEN 6.1 identifies it
  with a Type II tuple. EISEN §6/§9 state that this equivalence is algebraic at 4545. My DFS confirms it without EISEN.
* **"Units on one shuffle force a unit rectangle."** Correct. `E_ij ≡ K(F[:i])K(G[:j]) mod N`. Each i and each j occurs at
  some cut on the path, so every axis continuant is a unit there.
* **Unfiltered minima are 6.**
  * Each odd-depth label is even and ≥2, and `h_1 = 2` is attainable, so a price of 4 needs two consecutive odd labels
    equal to 2.
  * `h_3=2` or `h_9=2` closes in one f step to a winding-1 return. The forced residue is `z ≡ 1 mod 4` with `ε=−1` at
    depth 3, so `x ≡ −1 mod 4`, and the step lands at even/even. This would be a formal one; there is none.
  * `h_5=h_7=2` needs a red `T₁—T₁` edge: `q ≡ 3 mod 4` dividing 2 or 4549, which is prime and ≡ 1 mod 4. Impossible.
  * These two cases cover all five layers: layers 1 and 3 use h₃, layers 7 and 9 use h₉, layer 5 uses h₅,h₇.
  * "No common optimizer": with all prices 6, the prices at layers 1, 3, 7, 9 force `h_3=h_9=4` and `h_5=h_7=2`, which is
    excluded. Correct, given the §1 Lemma (a word's prices are those of its pointwise profile).

  **Interface caveat (F2).** These arguments invoke §2's state machine (the T states, red-edge test (2), the closing rule)
  at the *composite* N=4545. §2 is stated only "at a prime p≡1 (4)", and uses no-wrap `p∤u` from SWITCH, which is prime-only.
  The note's justification is one clause, "need only the unit labels of the indicated cuts". I accept it: the labels 2 and
  4 are units mod 4545, the derivation is TILT §3 with `N∤ac` plus continuant signs mod 4, and nothing else is prime-specific.
  But it should be said explicitly. The claim is in any case now CERTIFIED by the unfiltered census.
* **Table caveat.** The note correctly warns that the table is for the unit family only: at composite N, replacing a
  prefix by a non-unit return need not preserve a minimum. The phrase "Neither outer optimizer exchanges with a
  neighboring optimizer" borrows §2 "exchange" language, but §2's joint-optimizer rule is not proved at 4545. As a census
  statement it is true ("no unit pair attains layers 1 and 3 jointly, nor 7 and 9"); see F3.

## 3. Interfaces with §§1–3, labels and scope

* §1's Lemma and (1) are used at a composite. The note says so ("At composites we use only the formal equations"), and
  the proof indeed needs no primality. I checked this (above) and it is consistent with the data.
* `z126_min.py` asserts the §1 claim "every choice of successive minimizers is monotone" for every unit pair. It does not
  assert "at most two minimizers, adjacent" or "no consecutive ties". I checked those (above); no issue.
* §0 lists the composite caveats correctly (F3 row: §3's congruence fails at 4545, the prime graph is prime-only). There is
  no overclaim about ES or Type II at primes. The METHOD-CX scope "a unit odd input at three does not imply a cheaper odd
  formal output" is exactly what is certified.
* **Even windings are not excluded, and need not be.** At 4545 there are **2,897** positive formal winding-2 pairs, **8**
  of them all-unit (my DFS). The note always says "cheaper *odd*", so this is correct. It is worth one clause, because a
  reader of "no formal one / no cheaper output" could assume nothing below 3 exists.

## 4. Required fixes (by location)

* **F1, §0 Label/Review.** "no independent replay in this note" is now outdated. Record this replay: second engine, full
  12-step DFS without a join, 70/70 identical set, unfiltered census of 272,696 pairs with minima (6,6,6,6,6), and
  winding 1 empty. Also split the §4 label. The census and table are CERTIFIED (two engines). "No formal one",
  "unfiltered minima 6" and "no common optimizer" are PROVED (elementary, rel. TILT §§1,3 with unit labels at composite N,
  plus primality of 4549) and also CERTIFIED. Set `Review:` to point to this file.
* **F2, §4 paragraph "In fact without the unit filter…".** State explicitly which parts of §2 are used at the composite
  N: the T-state residues, the red test (2) and the closing step, valid for unit labels via TILT §3 `N∤ac`. Say that §2's
  no-wrap and joint-optimizer rule are **not** used. Alternatively, cite the unfiltered census as the certificate.
* **F3, §4 "Neither outer optimizer exchanges…".** Replace with the census statement: "no unit pair attains the minima of
  layers 1 and 3 together, nor of 7 and 9". The §2 exchange rule is not available at 4545.
* **F4, §4, the "340 … 202" sentence.** These are internal counts of the depth-6 join with the `|Δ|≤67` filter, not an
  invariant of 4545. Mark them as engine-internal or drop them.
* **F5 (optional), §4.** Add that winding-2 formal pairs exist at 4545 (2,897, of which 8 are all-unit), so the obstruction
  is to odd outputs only.

None of F1–F5 changes a theorem or a number.

## 5. Triage

I agree with **METHOD-CX (§4)** and **STATUS delta: none**. At export, **merge** it into the existing FRONTIER entries
on 4545 (the EISEN §9 / TILT F3 "4545 has odd winding 3 and no Type II" point; root cause N_II(4545)=0) as a strengthening
("even with an all-unit rectangle and content-one middle optimizers"). Do not add a new §6 line.

## 6. Not checked

* §§1–3 proofs beyond the §4 interfaces: the general §1 Lemma proof, the §2 walk ↔ return bijection at primes, and §3's
  price-pressure and (4)/(4a) arguments.
* §§5–7 (Dickson/Schinzel constructions).
* EISEN §6's algebraic Type II ↔ ν=1 equivalence at composite N. I bypassed it by direct enumeration.
* TILT/ORBIT content definitions beyond matching the script's gcd convention to TILT §2's scaling rule.
* Priority.
* Matrix-equation re-verification was done on all 70 unit pairs plus the listed witnesses, but only on a 10,000-pair
  sample of the 272,696 unfiltered pairs. The minima-6 claim is additionally backed by the explicit witness and the
  hand lower bound.
