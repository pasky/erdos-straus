# z125 CORNERS — Opus 5.5 supplement on §§3–4 and the export changes

**Delta verdict: ACCEPT.** All the new arithmetic replays exactly in my own code (not the author's functions), and nothing in the new text misleads.

**§4 control (p = 753001, N = 15603291)**
- p is prime and ≡ 361 (mod 840); N = 11·1191².
- I listed all reduced packets over every h dividing 1191 (h = 1, 3, 397, 1191), using the bound p > Knxr from OFFAXIS (4). Only (x,r) = (10,1717) and (13,1319) appear, both at h = 1191. So the "all reduced packets" claim holds by direct search, not only by OFFAXIS §3's orbit count; the label could say it rests on §1/(4) alone.
- The F values are 2479, 154490147475, 1467 and 91168927975, and F = (4Kx²+r²)/h holds for both packets.
- Using full divisor lists of K·a² and K·r², all four (7) tests are disjoint. Divisor-list sizes (with the second side doubled by the {1, p⁻¹} factor) are (18,36), (6,36), (6,12), (90,12); the residue sets have the same sizes.
- e = 7 window: M = 188252 = 76·2477, and 19 divides M. Both 1+76 and 1+19p vanish mod 7.

**Caveat:** the two y-side tests have F ≈ 10¹¹ against only 6–90 residues, so their miss is expected. The informative tests are the x-side ones (F = 2479, 1467). "All four" in WAVES and FRONTIER sounds stronger than it is; a short parenthesis would fix that.

**Identity:** checked with exact fractions on 200 random (K,b); `K=11, b=10` reproduces the table. The 733 remark also checks: F = 3 and 23² ≡ 1 (mod 3).

**§3 additions**
- Coverage totals match `data/z125/coverage.tsv`: 111/154 pairs (14 windows complete) and 142/191 (28/47).
- The near-equal rates in paying and failing windows confirm the test is not selective. WAVES could say this outright.
- 225289: the four words cover all divisors; residues {1,3,4,10,11,12,17} have no opposite pair; the Type I triple is exact.
- 231961: the word checks; 59 has order 18 mod 27; residues {1,5,11}; neither the Type II nor the Type I test passes.
- PATCH comparison checks: (6)×4u gives the Type A form, and the 193/2521/66529 substitutions hold with h not dividing t.

**Minor**
- `trace_control`'s use of {1, K} for the divisors of K is correct only because K = 11 is prime; the comment should say so.
- The WAVES `R` line ("not independently rechecked") is now out of date.
