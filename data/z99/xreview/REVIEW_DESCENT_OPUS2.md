## §0
Result: Independent hostile computational verification of `notes/z99/DESCENT.md` at 5168d6c0c (Astra), covering short walks i=0..5 and long walks for every depth L=1..39 (not only 17..39). **CONFIRMED:** I found no P hit at 17 for x=5 or 1/5 in either orientation, and all published counts reproduce exactly.
Label: CERTIFIED (independent engines, exact arithmetic), plus a check of the proof on paper.
Scope: The ENDPOINT §1 P test at r=17, weights {1,5}, depths L≤39. This is not all-depth sterility, says nothing about Q, and is not ES. The descent proof was checked by hand and symbolically. The ENDPOINT abc theorem was not re-reviewed.
Review: Claude Opus (other lab from the author). I designed and ran my own engines before reading `scripts/z99_pwalk_*`. Another reviewer replays the author's engines.
Triage: supports RECORD (DESCENT §0 STATUS delta), with no wording change required.

# 1. Proof check (DESCENT §§1–3)

I re-derived every step by hand. `pwalk_opus_identities.py` (sympy) checks the following algebraic identities:
- the conic (1) from the P data in both orientations, and C₀=5(a+b)/e;
- X preserves Q, and Y multiplies Q by 25;
- X preserves C, and the Y update of C is α(K/e)x−α²C;
- 16eC+DxK=17H(DmHx+16βR);
- e(17αAR−Du+80T²)=16·Q;
- eu−5βeT²−(mαx²+85βR²)=−βQ.

Result: 16/16 identities True.

Checked by hand:
- **Congruences.** e≡3 mod 4 (N≡1 mod 4), e|K, and gcd(e,17H)=1.
- **Moves.** The two tests are exclusive (20>17mH² is impossible). The walk alternates and starts with Y.
- **Integrality.** C and A stay integral, A is nonzero at a stop, and the sign of A is fixed by β.
- **Stop bounds.** The bound s₁+s₂≤11/17, the bounds 5eT²≥6mHxR, eC≤85HR, e≤|eA|≤12mHx, u≤425T²/6 and R≤10T², and positivity u>5βT².
- **Enumeration bound.** mH≤4000T⁴ (I get ≤3838T⁴).
- **Long walk.** R_{j−1}>(17mH²/5−3)R_j≥(5mH²/2)R_j, x_k≥5^−k, and hence (4).
- **Square window.** (UH)²−20(N+K)/m ≤ t² < (UH)²−20N/m. This includes the floor/−1 bookkeeping of w when m∈{4,20} makes 20N/m an integer, and the bound 20K/m≤340H²+80.
- **Coverage split.** Every hit has either ≤5 Y moves and terminates, or ≥6 Y moves (finite or infinite). Alternation rules out an infinite walk with finitely many Y moves.
- **Integer coordinates.** Scaled coordinates stay integral, with T=5^i.
- **Mod 17⁵ reversal.** It is valid for L≥6 (here L≥17) because all scale factors are powers of 5.

I found **no gap** in the proof. Two extra necessary conditions that I derived and used, neither stated in the note:
- **R is odd at every stop:** e≡3, g=u−5βT²≡3 mod 4 and 4|m force R²≡1 mod 4, and R parity is invariant under Y.
- **16 | A at every stop:** this follows from 4|u, since D=±4 and 80T²≡0 mod 16.

These two conditions were not assumed blindly. The box brute force in §3, which does not impose them, reproduces the same stop sets.

The 5|C claim (after any Y) is used by the author's engine as a filter. My engine does **not** use it. Empirically, every forward-walked generated instance satisfies it (`stops_i>0_with_5∤C=0`).

On complexity: §3's exp(O(√L)) algorithm statement and the bound "m,H,e ≤ exp(O(√L)) for every hit" follow from (4) and mH≤4000T⁴ with k≍√L. As the note says, this is an algorithm, not an exclusion.

# 2. Independent engines (designed before reading the author's scripts)

**Short walks: `pwalk_opus_short.cpp`.** Exact; GMP checks every surviving case.
- The enumeration order differs from the author's. I loop over odd R and A=±16A′ with |A|R≤10T². The pair (R,A) determines u through 17αAR=Du−80T². I then enumerate all factorizations u=x·m·C with 4|m and 17∤mx (no 5-filter), and test whether g | mαx²+85βR².
- Each candidate goes through a full GMP check: (1), (2) and the definition of C; the stop inequalities; e≡3 mod 4, 17∤e, gcd(e,H)=1 and e|K.
- Each stop is then **reversed exactly over ℚ** along both possible last moves. The check is whether R₀/T₀ is **exactly a power of 17 for any L**, with a full hit test if so (a, b integral, mab=N+e, e|a+b). I also record residues mod 17 and 17⁵ for comparison with the author.
- A forward walk from each reversed start re-derives the same stop ("genuine_paths" equals all paths).

**Long walks: `pwalk_opus_long.c`.** GMP.
- For each L=1..39, I take all (m,H) with 4|m, 17∤m and m⁶H¹¹<320·17^(L−1). An mpz_root bound is sanity-checked on both sides.
- Test, with Y=m(UH)²−20N: th=isqrt(⌊(Y−20)/m⌋), and the pair survives iff m·th²≥Y−20K. This is exactly the e∈[1,K] window, slightly tighter than the author's remainder test.
- Survivors are expanded over every t in the window: integral e, e|K, both orientations and signs, a,b>0, mab=N+e, e|a+b.

# 3. Results (logs `pwalk_opus_short.log`, `pwalk_opus_long.log`, `pwalk_opus_controls.log`)

**Short walks, i=0..5, both stop weights.** Stops are all integer stop tuples. "5|C-filtered" keeps only C%5==0, the author's filter.

| i | T | stops (all) | of which 5\|C | paths R₀≡0 mod 17 (5\|C subset) | ≡0 mod 17⁵ | R₀/T₀=17^k |
|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 1 | 5 | 11 | 1 | 0 | 0 | 1 (L=1, not a hit) |
| 2 | 25 | 65 | 23 | 7 (2) | 0 | 0 |
| 3 | 125 | 380 | 136 | 49 (19) | 0 | 0 |
| 4 | 625 | 842 | 604 | 97 (64) | 0 | 0 |
| 5 | 3125 | 1945 | 1210 | 267 (165) | 0 | 0 |

- **Agreement with the author.** The 5|C subset reproduces the author's `short.txt` exactly: stops 1/23/136/604/1210 and mod-17 paths 0/2/19/64/165. The enumeration order and filters are different, so this is a genuinely independent agreement.
- **Exact reversal.** Over all 3243 stops and 6486 paths, no reversed start has R₀/T₀=17^k with k≥1. The single k=0 case, L=1 (a=3, b=2, p=5, m=4, e=7), fails e|a+b.
- **Scope of the short-walk exclusion.** It therefore holds for **every L≥2**, not just mod 17⁵ for L≥17.
- **Cost.** i=5 ran 1.45·10¹⁰ factorization tuples in 44 s + 72 s, with 340 MB of sieve.

**Long walks.**
- Pair counts are identical to `long.txt` at every L=17..39. The total is 186,059,853.
- **There are zero square-window survivors for every L≥3.** L=2 has one window survivor whose e is not an integer, so it is not a hit. No full hit at any L=1..39.
- Run time: 17.5 s + 10.6 s.

**Completeness controls** (these test that the enumeration misses nothing):
1. **Box brute force (`pwalk_opus_box.cpp`).** It uses only the *defining* stop system, with none of the derived bounds, R parity or 16|A. Boxes: i=0..5 with (m,H,x) ≤ (400,300,3000), (400,300,3000), (200,300,2·10⁴), (100,200,5·10⁴), (40,100,10⁵), (12,40,4·10⁵). Within each box, the brute-force stop set is **identical** to the enumerated set: 0/11/31/62/56/33 stops. [Export clarification: only for i≤2 does the box x limit exceed 71T²/4, the uniform x bound from mx≤71T². The other boxes are partial checks, not the full enumeration.]
2. **Off-power instances (`pwalk_opus_gen.cpp`).** These are genuine P-type starts with B replaced by an arbitrary odd R, found by the discriminant square test rather than the descent, then walked forward. Results:
   - In the replayed run, all 13 distinct stops (i=1..5) are present in the enumeration. An earlier, wider exploratory scan gave 16/16, including two at i=5 and the author's control (m=4, H=7, e=31, R=123 → stop x=9, R=1).
   - Two long walks satisfy (4).
   - The two tests never hold together.

# 4. Author engines and data (read after my runs)

- **`z99_pwalk_short.cpp`.**
  - Its j|u/(4·scale) loop imposes 5|C. That is legitimate by §1, and it is why its stop counts equal my 5|C subset.
  - The reverse loop handles both last moves correctly: i Y-undos and i−1 or i X-undos.
  - Negative C `%` residues are harmless for the ==0 tests.
  - __int128 headroom is as claimed.
- **`z99_pwalk_long.c`.** The cap 320B−1 gives the strict (4). The remainder test is conservative (≤ counts as a survivor).
- **Resource claims hold.** The sieve is 18·3125²+2 cells (351.6 MB < 352 MB). The least prime factor is < 13,260. The numerator is < 4.08·10¹⁸, using mx≤71T²/5, which relies on 5|C. The bound is 17mH²+16 < 6.2·10³⁵.
- **Possible improvements, not errors.** The author's engines start at L=17 (they assert it), and the note inherits L≤16 from z80. My run re-excludes L=1..16 by this method too, so "through depth 39" now also has an independent descent-based certificate at low depth. The note could mention the R-odd/16|A refinement, but it is not needed.

# 5. Verdict

**CONFIRMED** for DESCENT §0: "at 17, 5 and 1/5 avoid P through depth 39". Grounds:
- my independent engines give zero hits for every L=1..39, in both orientations;
- the short-walk exclusion holds for all L≥2;
- the long walks were checked for L≤39 only;
- all published counts reproduce exactly.

No proof gap, data error or wording error found. Q is unchanged and not checked here. The gap from 40 up to the abc ceiling remains open, as stated in the note.

# 6. Replay and recorded coverage

The full run has already finished; it used the earlier script without PID checks. Its artifacts were then re-checked with the hardened checks: 12/12 short lines with HITS=0 and no mod-17⁵ survivor, 39/39 long lines with fullhits=0, no CAND/HIT, and window survivors only at L=2. Finished ranges:
- short i=0..5 for both β;
- long L=1..38 together with L=39;
- the three generator runs;
- boxes i=0..5.

`pwalk_opus_stops.txt.gz` holds all 3243 stops (sha256 of the uncompressed, unsorted concatenation: 5a2e847e…).

`bash data/z99/xreview/pwalk_opus_run.sh [full|quick] [nobox]` runs everything with `set -euo pipefail`, waits on each job by PID, and makes explicit zero/`cmp` checks. The hardened script itself has been validated end-to-end only in `quick` mode (i≤4, L≤30, boxes i≤4): ALL CHECKS PASSED in 280 s, most of it box brute force. Use `nobox` to skip the optional boxes. A `full` replay takes about 7 minutes and was not repeated.
