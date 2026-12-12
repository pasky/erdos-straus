# REVIEW_DIRECT_R1C_OPUS — hostile cross-lab review of z93 DIRECT R1c

Reviewer: Claude Opus (cross-lab). The assigned range is **exactly `36dbb6ee1..d7337845a`**, a single commit `d7337845a`. It
touches `notes/z93/DIRECT.md` (§0, the §4/§5 attribution fixes, new §§6–7), `scripts/z93_direct_chords.py` and
`scripts/z93_direct_donors.cpp`, which I read with `git show` and `git diff`. For comparison I used `notes/z92/ADVERSE.md`
§9, `notes/z92/COVER.md` §9, STATUS notation for (★), and my reports `REVIEW_DIRECT_OPUS.md` and `REVIEW_DIRECT_R1B_OPUS.md`.
I did no outside literature search and reviewed no uncommitted work.

**Verdict: ACCEPT as scoped (METHOD-CX; STATUS delta none). I found no mathematical or computational error.** There is
one recommended label upgrade and one precision fix (§6). Nothing here is ES, eventual ES or a candidate proof or
disproof, so there is no CLAIMED item.

## 1. Previous fixes

* **R1b fixes, all applied.**
  * §4 now cites ADVERSE §§1,3 and `SIGNED_REFACTOR.md` §2, and names the exponent twist as the new ingredient.
  * §5 cites ADVERSE §§6–7 next to the large-prime lemma.
  * The §0 R1b line now says: PROVED (elementary base equivalence and large-prime lemma; rel. BV with an ineffective
    threshold, linear sieve, Mertens), and CERTIFIED for the fixed-H examples, with the Opus replay cited.
  * The Review line cites both earlier reports. ✔
* **Optional items not taken up.** Nothing required is missing. These were:
  * noting that the §5 certificate is the R1a Euler example;
  * making the R1a script assert its values instead of printing them.
* **R1a fixes** were already verified in R1b and are unchanged. ✔
* **New §0 text.** The Result sentence and the Scope line now cover R1b and R1c. ✔

## 2. Primitive chord identities (§6)

**Labels and normalisation.**
* For an ordered triple with L=lcm, the labels L/xᵢ have gcd 1. Every p-valuation is ≤1:
  * for 4/p by §4;
  * for 2/p, two p²-multiples would force the third denominator to be t=(p+1)/2, with residual
    2/(p(p+1))=(1/p²)·2p/(p+1). The value 2p/(p+1) lies strictly between 3/2 and 2, which are the two largest values of
    1/m+1/n. I re-derived this. ✔
* So v_p(L)=1. Stripping p gives R, with U=(p,p,1) when two denominators are p-free (ET Type I) and U=(1,1,p) for Type II.
  This matches the script docstring and the table's I/II column. ✔
* Pairwise coprimality holds. A prime ℓ≠p dividing two labels divides their sum minus the third, i.e. it divides
  4L/p or 2L/p, so it divides the third label too, contradicting gcd 1. Each R is prime to p. ✔
* abc|L/p. ✔
* c|a+b for both types. ✔
* For 2/p, d=L/(p·abc) is odd if and only if exactly one denominator is odd. If d is odd, at least one of a, b, c is
  even, because U·R is odd while 2abcd is even; by pairwise coprimality exactly one is. If d is even, all three
  denominators are even. So no other parity pattern occurs. My engine confirms this: the only odd-denominator counts seen
  are 0 or 1. ✔
* All-even 2/p triples correspond exactly to 4/p triples (halve them). My replay checked this set equality at all five
  primes. ✔

**Recovery identity.**
* Expanding the vector triple product gives R×C = U(R·n) − n(U·R) = −n(U·R) on the line. Component 2 reads
  cC₁−aC₃ = −(U·R)n₂. Since a|U·R, this gives a|cC₁, and a|C₁ follows by coprimality; likewise for b and c. ✔
* The "mod a" restatement also holds: adj(M)·M·(b,c)=det·(b,c)≡0 with b a unit, so det=−C₁≡0. ✔
* The payment 4abc|U·R gives integral denominators p·abc·e/(UᵢRᵢ), and this does not even need coprimality. ✔
* Degeneracies:
  * nᵢ=0 means the two other coordinates have a fixed ratio;
  * Cᵢ=0 means eᵢ∈span(U,n), i.e. Rᵢ/(U·R) is fixed.
  
  Both are correct. ✔
* `solve` is complete on each line. It takes a and b over all divisors of the two smallest |Cᵢ|, gets the third
  coordinate from n·R=0 with n_k≠0, and then checks divisibility, coprimality, payment, and the unit-fraction sum by
  Fraction. ✔

**Analytic family.**
* P=(1,1,2) gives d=(p+1)/2 and Q=(1,2,1) gives d=(3p+1)/4.
* P×Q=(−3,1,1), and C=(p−1,−p−3,4p). ✔
* With c=1, b=3a−1 and p=1+4am: p(4a−1)+1=4a(1+m(4a−1)), so the payment holds iff b|p−m.
* Since 3(4a−1)=4b+1 and gcd(3,b)=1, this is m≡−3 mod b. ✔ I brute-checked the iff for a<60, m<400 (694 payments).
* Subfamily: s=29 gives p=3361 and R=(10,29,1), with quotient 113. 29∤2824080, the ADVERSE §9 conductor. ✔

## 3. Exact examples and order claims (§7), including 120121

**Hand check at 120121** (prime, ≡1 mod 120120):
* The donor quotients are 2042652/120156=17 and 3728060/3728060=1, both odd.
* P×Q=(−54756,52,17524)=52·(−1053,1,337). Then C=(−119784,−126487750,1054).
* n·(4,3875,1)=−4212+3875+337=0.
* U·R=124000=2·62000.
* The denominators are (930937750, 960968, 31000), the second and first being Type II multiples of p.

All of this matches the note.

**The author's scripts, replayed.**
* `first` ran in 4.5 s. All five lines are reproduced, with exact denominators. The 3361 denominator is 110139970.
* The C++ helper plus `pressure` ran in 1.7 s, giving (targets, incidences, min height):
  * 3361: (15, 5, 2);
  * 876481: (130, 16, 2);
  * 1724209: (132, 23, 6);
  * 422041: (94, 8, 50);
  * 120121: (58, 1, 4295).

**C++ enumerator audit.**
* x runs over (p/2, 3p/2], which is the full range for the least denominator.
* d runs over all divisors of (px)²: the divisors of x², times p^0, p^1, p^2.
* The x=p overlap is removed by the Python set.
* The constraints y≥x and d≤N give a unique ordering.
* The 128-bit cofactor is right, and there is no overflow (all divisors are ≤ N ≤ 3.75·10¹³).

**Independent replay** (my own engine, a different method):
* *Engine.* sympy plus a sieve, enumerating 2/p and 4/p separately via (ky−N)(kz−N)=N². The (U,R) stripping is written
  independently, with assertions on coprimality, prime-to-p, c|a+b and odd/even quotients. Incidences come from **brute
  determinants over all donor pairs** (det(P,Q,R)=0, plus the same nondegeneracy) rather than grouping by normal.
* *Results* (4/p solutions; incidences; min height and line):
  * 3361: 15; 5; min 2 at ((1,1,2),(1,2,1),(10,29,1));
  * 120121: 58; **1**; min 4295 at ((6,589,17),(14,4295,31),(4,3875,1));
  * 422041: 94; 8; min 50 at ((1,34,1),(9,50,1),(69,170,1));
  * 876481: 130; 16; min 2 at (8,23,1);
  * 1724209: 132; 23; min 6 at ((1,2,1),(5,1,6),(2,13,1)).
* *Agreement.* All five rows agree exactly with the table: R, min height and incidences. The 15 at 3361 also matches
  ADVERSE's 15 ordinary triples. Donor pool sizes (both orientations, I/II) are 123/71, 319/125, 385/175, 531/197 and
  891/333.
* *Running time.* At most 77 s per prime.
* *Conventions.* Fixing the target orientation with a≤b while taking donors in both orientations is invariant under
  the swap, so the counts are canonical.
* *Order.* In `first`, the "first successful line" is ordered by maximum donor coordinate. Its heights coincide with the
  complete `pressure` minima in all five rows, so the bounded donor cut (min≤40) did not hide a lower line.

**Context labels.**
* 1724209 is one of the 14 R-zeros, i.e. the (★)-zeros (STATUS notation: R = (★)/c=1 Type II count). ✔
* 3361≡1 mod 840 is in 𝔐. ✔
* The COVER §9 and ADVERSE §9 pointers match their sections. ✔

## 4. Scope

The gap paragraph and the F1–F4 screens are accurate:
* there is no lower bound for successful donor pairs;
* the selected successes give no prevalence claim;
* 4abc rather than 8abc matters (113 is odd).

The §6 restrictions on n and C are stated as test design, not as necessary conditions for ES. ✔

## 5. Not checked

* I did not test primes beyond these five.
* I did not try to prove a lower bound on incidences, or to find a prime with zero incidences.
* I did not check the "next attack" question.
* I did not check the novelty of the family; the note disclaims it.
* I did not check external priority.

## 6. Required and optional changes

**Recommended (label):** the §7 table is an exact, complete finite enumeration at fixed p, now independently replayed
here with a different enumeration and incidence method. It should be **CERTIFIED**, not "EVIDENCE (finite tests, one
author)". The Review line should cite this file for §§6–7.

**Precision fix:** the "two universal donors" premise requires p≡1 mod 8, i.e. am even. For p≡5 mod 8, Q=(1,2,1) has
an even quotient and is itself a 4/p solution. The payment iff holds for all p=1+4am. The note fixes p≡1 (8) globally,
but the family sentence quantifies over all a and m, so it should add "with am even".

**Optional:** state the incidence counts' invariance under the a↔b convention. A sentence suffices.

**Triage:** METHOD-CX/NULL, STATUS delta none. At most a WAVES line.
