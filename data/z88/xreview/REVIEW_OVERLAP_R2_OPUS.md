# Hostile cross-lab review R2a: z88 OVERLAP §§8–9 (Claude Opus)

**Assigned range:** `0afa7af1f..9db8749e3`, a single commit 9db8749e3. It changes `notes/z88/OVERLAP.md` (§0, the N1 row-order sentence, new §§8–9) and adds `scripts/z88_overlap_shift.py`.
**Exact replay:** `git archive 9db8749e3` of the four needed scripts into `/tmp/rov2`, run with `ulimit -v 2000000` (0.2 s). The output is identical to the note: ranks `[26,0,2,2]` (11) and `[26,4,4,2]` (13); `both 180`, with the eight remaining classes and assigned u as in the table; the additional ternary digits per class sum to 33; `private rows OK`; and the survivor sets `[1,6]`, `[1,3,9,13]`, `[1,5,11,25]` and 94 elements at 239.
**Independent engine** (sympy only, no lane code imported): every recipe is proved on its whole class by checking one full period `k mod r` of `p=P+kK`. Since `R(k+r)≡R(k) (mod r)` always, the payment test is periodic of period r in k, and `M|X` (or `M|Y`) is constant because `4M|K`. Every rank-1 recipe is also spot-checked on actual primes with an exact `Fraction` Type I triple and `χ(d)=−1`.

## Verdict summary

| item | verdict |
|---|---|
| N1 (row order) | **Fixed.** §4 declares `(a,b,u,d)` throughout. §5 now reads `(19,75,4,89)`. The other tuples (`(u,d₀,e)`, `(b,M,d₀,e,u)`, a,b,u triples) are explicitly labelled. |
| §8 framework (`d=d₀R^e`, left/right tests, sign rule) | **Correct.** |
| §8 first reduction at 3361 mod 9240 (a=27, M=77 table, the 599/119 special row, 2521/2041/5161 rows) | **Correct, independently proved.** |
| §8 joint change at the §5 trap (b=431, M=153944190) | **Correct.** The exact Type I triple was rebuilt. |
| §9 Proposition (signed rank ≤4 if 11 or 13 is negative; 172/180 and ≥1581/1620 hits) | **Correct as stated** (lower bounds). The listed recipes are not exhaustive within the note's own family, so the "remaining" classes are artefacts of the recipe list (R2-1). |
| Saturation rule and the 33 ternary refinements | **Correct.** |
| Factor restrictions on R (b=11, b=19, a=27, b=239) | **Correct**, including the converse. The multiset lemma was brute-force confirmed, and there were no violations on actual primes. |
| Scope / Type I overreach | **None found.** Every Type I claim is on explicit congruence classes and verified. Rank ≤4 is stated as *signed rank*, not as ES. |

**Overall: ACCEPT.** One required wording fix (R2-1); the rest is optional. Not an ES result; no novelty is claimed, and none is warranted (§4).

## 1. Framework checks (§8, §9 "Proof")

* Left: `X=MR`, `4X≡p (mod a)` ⇒ `R≡p/(4M) (mod a)`, which is known from p mod 4Ma ✓. Right: `4MR=pb+1≡1 (mod b)` ⇒ `R≡1/(4M) (mod b)`, so it needs only p mod 4M ✓ (gcd(M,b)=1 since `(Y,b)=1`).
  The three right tests `b|4ud₀+1`, `b|ud₀+M`, `b|ud₀+4M²` follow from multiplying by M or 4M² ✓.
* `d=d₀R^e|M²R²` for `d₀|M², e≤2` ✓. The other end `(4ud+1)/r` is positive and ≡3 (4) ✓. At u=1 the §4 triple applies ✓.
* Sign: for `d|Y²` each prime of d has `p≡−1/b`, so `(ℓ/p)=(−b/ℓ)`. Jacobi reciprocity gives `(d/p)=(d/b)`, with the 2-factor OK via `b≡7 (8)` when Y is even, as claimed. Then `4ud≡−1 (mod b)` with b≡3 (4) gives `χ(d)=−(u/b)`. This holds for **composite** b too: the script's Jacobi `(3/119)=(3/7)(3/17)=+1` is legitimate ✓. The left side is the same with a (as in R1b §1).
* `verify()` logic: `K%(4M)==0` (M divides X or Y on the whole class); `step%r==0` for e>0 (R mod r constant); one congruence at `R0`. That is a valid proof for all `p=P+kK, k≥0`. My period-r check is a different proof of the same facts.

## 2. Independent replay of every stated recipe

All of the following were proved on their full classes by the period check:
* the nine a=27, M=77 rows at `3361 mod 9240` refined mod 27 (K=83160), and the `(599,119)` row at `p≡13 (27)` (`599·119=4·17820+1`, `17820|990²`);
* `2041: a=115` and `5161: a=75` with `d=539, u=4` (the note's text; the script uses the equivalent right-side form `b=115` at 5161 and the rank-3 `b=119` row at 2041, both also proved);
* `2521: b=27, M=77, d₀=11, e=2, u=4`;
* the twelve 13-extras (`47/78/52/2/2`, `239/390/6084/1/3`, `19/65/13/0/4`, `11/39/9/1/3`, `31/130/25/1/1`);
* the four both-negative rank-1 rows `(31,286,52)` at 49561 and 66721, and `(203,429,117)` at 60601 and 94921.

Trap joint change: `M=2·3²·5·89·19219`, `d₀=2²·3⁴·89`, `431|d₀+M`, `R=59·8858387413`, `a=139869949949279≡3 (4)`, `D=d₀R|X²`, and an exact `Fraction` triple ✓.
Saturation: `2v₂(78)−v₂(52)=0` (b=47 row always saturated) ✓. The three rank-3 recipes have `2v₃(M)−v₃(d₀)=0`, so they pay iff `3|R`, i.e. `12M|bp+1` ✓. 33 additional subclasses ✓.

## 3. Surviving classes and factor restrictions

* Survivor sets recomputed: `{1,6}` (r=11, R≡6), `{1,3,9,13}` (r=19, R≡3), `{1,5,11,25}` (r=27 at p≡1 (27), R≡5), and 94 elements (r=239, R≡184) ✓.
* Multiset lemma: brute force over all multisets of up to 6 non-1 residues with every sub-product in S and total ≡R gives exactly `(6)`; `(3),(13,3,3),(13,9)`; and `(5),(11,5,5),(11,25)`. These are the note's lists ✓. The note's exponent argument (z of order 18, subset sums in {−1,0,1,2}, positive partial sums cannot pass 2 in steps of 1 or 2, at most one −1) is correct for all sizes.
* Forward direction: the test family `d₀F^i(R/F)^j` is a subset of all `d|M²R²`, so the restrictions are valid necessary conditions ✓.
  Converse: every divisor of `M²R²` splits as `d₁d₂` with `d₁|M², d₂|R²`, and residue-1 primes are inert. So the listed multisets exclude **every** rank-one row at that endpoint, and for r=11, 19, 27 the characterization is an equivalence ✓.
* Empirical check on actual primes: for 150 primes in each of the classes 3361, 20521, 57961 (b=11), 58801, 79081, 113401 (b=19), and 20 primes in 40321 with p≡1 (27) (a=27), I tested **all** divisors of `Y²` (or `X²`). Whenever no rank-one row exists at the endpoint (43–58 of 150 per class), R's prime residues satisfy the restriction: **0 violations**. The restrictions are not vacuous; e.g. `p=473761` has residues `(9,13)` at b=19.

**R2-1 (required, wording/scope of "remaining").** The recipe list is far from exhaustive *within the note's own §8 family* (`d=d₀R^e`, `d₀|M²`, `M|K/4`, either side, u≤4). An exhaustive search of that family (independent engine, every hit proved on its class and spot-checked on primes) gives:

| modulus | note | exhaustive same-family search |
|---|---|---|
| 13 negative, mod 10920 | ranks (26,4,4,2) | **(31,3,2,0)**; e.g. 1201 and 5881 rank 1 via `a=39, M=5, d₀=25, e=1`; 2641 and 4201 rank 2 via `a=39, M=10, d₀=4, e=1` |
| 11 negative, mod 9240 | (26,0,2,2) | (26,0,2,2), the same |
| both negative, mod 120120 | 172 rank-1, 8 remaining | **175** rank-1. Remaining: 3361, 20521 (3), 57961 (3), 79081, 113401 (2) |
| both, mod 9·120120 | ≥1581 | **1609**. Unsolved subclasses: 3361: p≡1 (27); 20521: 1, 10; 57961: 1, 10, 19; 113401: 1, 4, 10, 13, 19 |

In particular the table rows **40321, 58801, 104161** are fully rank-one (e.g. `a=39,M=5,d₀=1,e=1`; `a=11,M=13,d₀=13,e=2`; `a=39,M=5,d₀=25,e=1`), so their factor-restriction windows describe no surviving input of the family. The rows 79081 and 113401 have signed rank 2, not the "assigned 4". The note hedges ("this construction gives", "not asserting minimality", "at least"), so nothing stated is false. But "The remaining eight", the "surviving classes" framing and the "assigned u" column will be read as the family's survivors. Either qualify them explicitly ("remaining for the listed recipes"), or (preferred) replace them with the exhaustive numbers above.

## 4. Scope and novelty

* No Type I overreach. Every Type I statement is "on these congruence classes, an explicit identity gives a triple", verified. "Signed rank ≤4" is not ES and is not presented as such. §0 Result and Scope match the body.
* Minor (optional): §8 says "every hard prime p with q=11", but the proof uses only `χ(11)=−1`, as §9 states. Harmonize to the weaker hypothesis.
* Novelty: these are Mordell-type polynomial congruence covers. On the classes where 11 or 13 is a nonresidue, p is a non-square modulo 9240 or 10920, so the Yamamoto/Mordell square-class obstruction to identities does not apply. That several classes need refinement by digits mod 27 is a property of the recipe family, not evidence about ES. The note's "no novelty claimed for finite congruence families" is appropriate; I did not search the literature for priority.
* Triage unchanged (METHOD-CX §5, NULL for ES). No STATUS/FRONTIER consequence.

## 5. Required and optional

* **Required:** R2-1 (qualify or replace "remaining eight", "surviving classes" and "assigned u", using the exhaustive-family numbers above).
* **Optional:** state χ(11)=−1 instead of q=11 in §8; note that my replay makes the "One exact lane check, no independent replay yet" line obsolete. R1b's O1–O3 are still unapplied (optional).

## 6. Not checked

* Literature priority for the identities.
* Optimality beyond the §8 family. Other payment shapes, e.g. Type II or d not of the form `d₀R^e`, may close more classes.
* The 239 survivor set beyond its size and the lane/independent agreement.
* Earlier sections, which R1/R1b already reviewed (only the N1 diff was rechecked).
