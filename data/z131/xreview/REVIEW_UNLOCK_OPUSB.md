# Hostile cross-lab review: notes/z131/UNLOCK.md at 1957ca0c9 (Opus, B)

**Verdict: ACCEPT-WITH-FIXES** (minor form fixes only; no substantive gap found). No CLAIMED proof. No major flaw.
**Triage:** METHOD-CX is acceptable. BARRIER-SCOPED would also fit. One FRONTIER §6 line at most. STATUS delta: none (agreed).

## Coverage
* **Read in full:** UNLOCK.md; SMALL.md (§§1,4,5 in detail); CHARGE.md §§1,3; SEEDS.md §4; Z58_CONVF Lemma 1.5 statement (pointer only).
* **Checked by hand, line by line:**
  * §1: nK, X=KC−R, the payment identity, the (M,N,h) reparametrisation, the debt formula h′/(h′,C), the swap parity at p≡1 (8), the parity of U and j, a|U, the match with SMALL (10)/(9) at G=J=1, the X−a identity (2) and the integrality of W, and (3) with its CRT congruences (9+20s, −7−12s).
  * §2: (5) via a≡r²/4, the least-nonresidue reciprocity, the local units at 2,3,5,7,17,q,n, 17∥p+16, 9∥(p+A)/4, B≡3 (8), the K-lock (CHARGE §3 with g=1, U_c=2U, D=U, W=2).
  * §3: the dimensions, V's exponents (β^{−3}·β^{1/2}), the BV level, the tail bound δ·(δ/β)^{1/2}β^{−2} = δ^{3/2}·β^{−5/2}.
  * §4: the derivation of (6) from CHARGE §3 (3) at R=4, both large-r cases and their nonzero dividends, the small-r single-slot exclusions, the two-classes argument (exponents in {0,±1}), and the P-count roots and progression.
* **Replays** (uv python, ulimit −v 2 GB, scratch in a `mktemp -d` directory):
  * §1 identities on 800 random (λ,μ) with all s, plus about 3000 reparametrisations.
  * (1)/(2) for odd a<40, j∈{2,4,6,8} on planted integers p.
  * The CRT realisation (3) for M∈{120, 840, 9240, 207480, 840·17²·27}, two values of a each, checked modularly. Every case gives p≡1 mod M, L≡1, U≡a mod 2Ms, b≡0 mod 2M, s even.
  * Exhaustive divisor-pair ES test at all 3458 Mordell-class primes <1.5·10⁶:
    * SMALL §5 complementary claim: 0 mismatches over 5690 faces.
    * Criterion (6) vs actual completion of x: 0 mismatches over 3050 faces.
  * The K-exit identity (2) at 12 actual primes (a=1, j=2, n=4059), and at 5+5 primes with p≡1 (840) (a=105, j=2,4).
* **Not checked:**
  * The toy replay of the (5) mechanism produced no output before the stop, so (5) is hand-checked only. A negative control (random odd a) shows the gcd condition fails in 5534/12000 cases, so the special choice of a is genuinely needed.
  * Analytic inputs (semilinear f(s), BV with weights) were not re-derived; I checked their parameters against SEEDS §4 only.
  * No priority search. No check of CHARGE §3 / SMALL §4 proofs afresh (both have been reviewed before).
  * No test in the CHARGE lock range, which is astronomically far out.
  * Small file edits used system python3 (text only, no computation).

## Substance
* **§1 is correct.** (2) is a pure identity. Its noninitial depth (j≥2) is genuine: for example a=1, j=2 gives U=35, L=29, the example of SMALL review B.
* **§§2–4 are correct as a sketch, at the same level as SEEDS §4.** Points that hold up under stress:
  * **The tail.** Here V lacks SEEDS's (log Y/H)^{1/2} factor, so the m-sum must start at T^β. The note does start there, which gives (δ/β)^{1/2}. The cruder SEEDS bound (δH/log Y)^{1/2} would **fail** here. The note should say this is *necessary*, not just "sharper".
  * **The small-r deletion.** It needs q fixed before W, Y and T, and the order of choices respects this. The constants in O_β(V/q) are independent of W, Y and n: the fundamental-lemma constants depend only on the dimension, and the factor T/(WJ) is exact.
  * **The large-r deletion,** O(T^{1−β+o(1)}), is valid, including the oddness exclusions G d²=4 and Gv²=4.
* **Numerical context (DATA, my replay).** 204 hard primes <1.5·10⁶ already have a nonempty p+16 list with *every* direct and complementary face failing. These include 2521 and 3361.
  * So the theorem's content is the infinitude with prescribed least nonresidue, p≡1 mod M and a planted paying K-exit, not the rarity of the configuration.
  * Suggest one sentence saying so, so the result is not read as a strong obstruction.

## Required fixes, by location
1. **§0 Label:** cite SMALL §5. §1 uses it for "pλ sterile", and §§2,4 use it for the complementary faces.
2. **§1, reparametrisation:** "any integer sum of two squares N′²+h′²" should read "any other representation N′²+h′² = N²+h²".
3. **§1, realisation:** state that j must be a multiple of the order of (1) mod 2Ms. That order is huge: 270,816 at M=840 and about 5.5·10¹² at M=840·17²·27 (replay). So the family members are astronomically large and depth and modulus are coupled. Also note that the "no congruence menu" sentence is an immediate corollary.
4. **§2, Preparation:** add the reason for 17² and 27. If 17|M or 3|M, p≡1 forces 17|p+16 and 9|p+A. Also say "least nonresidue **of p**".
5. **§4, small r:** the ratio has two types (−1, 16), giving ≤4 classes in total (≤2 per type). Say that for r=A the congruence is used modulo q.
6. **Notation clashes:** J (=F_r/P versus SMALL's J), V (sieve versus SMALL's V), W (modulus versus CHARGE's debt W=2 at the K-lock). Rename.
7. **§4, the K-lock:** note the onset is ineffective and astronomical, since n ≥ 4a with a divisible by all odd primes ≤100A.
8. **Review line:** update after the reviews.
