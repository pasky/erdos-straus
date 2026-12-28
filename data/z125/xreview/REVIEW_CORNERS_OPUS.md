# z125 CORNERS — Opus 5.5 review of working draft (pre-fixes)

Reviewer's report, not a revised statement. See the author's dispositions at the end of the corresponding note.

**Verdict: ACCEPT-WITH-FIXES.** I found no algebra errors and all certificates replay. The fixes are about labels and how much the finite result is worth.

**Substantive issues**

1. **The §3 finite result is near-vacuous evidence, and WAVES oversells it.** By §2, a match at cost r is just the Type II divisor test at window e, limited to divisors in S_r(M). So the 27 rows show something only if S₃(M) is a thin subset of the divisors of M. I ran a bounded search using only (3)'s positive branch, i,j,k ≤ 10 and a ≤ 900. It found cost-3 symmetric donors for all unordered divisor pairs of M in 12 of 26 rows, and for most pairs in most of the rest. Some pairs still missed at i,j,k ≤ 18, a ≤ 4000, e.g. (1,41884) at 167521. That is inconclusive, but it suggests S₃(M) is large here. Combined with choosing the paying window first, the rows mostly restate "Type II holds at e."
   - The WAVES `+` line should read as DATA, not a finding: "the paying divisor pair of the first Type II window is realized by symmetric cost-3 ends, selected after the fact."
   - Better still, report |S₃(M)| against the divisor count per row (bounded), so readers can judge selectivity.
   - The 37 contrast (S₃(12) = {3,4} out of 6 divisors) is the only datum showing S_r can be thin.
2. **Labels.**
   - WAVES says "§§1–3, PROVED rel. …", but §3 is a finite check. Label it CERTIFIED: one author engine, plus this reviewer's independent replay.
   - The note's §0 gives §3 no label at all; AGENTS §3 requires CERTIFIED with the engine and independent-check coverage. The phrase "it does not … independently exclude II₁" can now be updated (see coverage).
3. **FRONTIER placement.** The z125 sentence is appended to the line headed "Opus reviews `data/z123/xreview/`", so it inherits an implied review. Add its own review pointer (this review) and name its inputs, EXIT §6 slope bound and BRIDGE (1), rather than "PROVED rel. CORNERS §§1–2".
4. **The Lemma's novelty is small, so say so.** Under the slope bound, DELETE §5 test 3's m = ⌊ph/(4us)⌋+1 already equals h, so (h,m)=1 forces h=1. That is exactly the Lemma. "Covers the third test" would be clearer as "shows test 3 never goes beyond II₁ (on any based return's initial powers)". FRONTIER could mention this sharpening.

**Algebra (checked by hand, all correct)**
- (1) from A^uB^vA^w; the slope inequality matches EXIT §6.
- Lemma: b(4uwm−ph) = u+w; h | u,w; both branches; and h·2(u+w) ≤ 4uw needs h ≤ min(u,w), which holds.
- (2): both directions, including e | s+z (M is a unit mod e), and 1/M + (u+w)/(Mpt) = 4/p.
- (M,e)=1 and e>0.
- Padding: (rev Q, rev P) and (rev P, rev Q) are both pairs, and us = wz follows from (1). The match at r+2 and the "r or r+2" claim hold.
- (3): UV−4jB₀ = 1, and line 2 follows from line 1. Numerically, F₂₁−pF₁₂ = −(2/e)·(line-1 residual) on 300 random words.
- The 3361 example and triple (28266010, 974690) are right. The 37 Type II pair (1,4,5),(10,2,2) is right. DELETE's (10,29) claim matches DELETE §5.

**Independent replay (my own code, not the author's)**
- Row list equals the 27 primes in GEOM_LATTICE §7.2.
- For each row: primality, classes mod 840, e is the least window with opposite divisors, both words satisfy the equation with their reverses with ends multiplying to M, the slope bound holds, the crossed output is asymmetric, and the triple is exact.
- **II₁ fails at all 27, checked completely:** u ≤ √((p+1)/3), searching for D | 4u²+p with D ≡ −1 (4u). Trial division for 26 primes, Pollard ρ for 11119687681. Calibration: 37 and 1621 come out as zeros; 41, 409 and 577 as hits.
- So r = 3 at every row, independently of the census.
- At 37, a bounded search (i,j,k ≤ 15, v ≤ 60) finds only (3,1,1,1,1,1,4) and its reverse, consistent with VERIFY §4.
- The author's script passes, and `--regenerate` reproduces the table in 2.5 s.

**Minor**
- "Opposite divisors" is undefined jargon; say "divisors a,b of M with e | a+b".
- §0's Result sentence is hard to parse.
- The run command uses timeout 100 while AGENTS allows ≤90; 3 s is enough anyway.

**Coverage:** CORNERS §§0–4 read in full. Checked against SPLICE §1, HALF §§0–1, EXIT §6, DELETE §§0,5, VERIFY §4 and GEOM_LATTICE §7.2. Not re-audited: upstream geometry, the dictionary (EISEN/THREE §8), VERIFY's graph completeness at 37, or the NEWS.md half of the WAVES entry. No graph rebuild. Bounded donor searches only, so they are inconclusive about misses.
