# Hostile cross-lab review (Opus), supplement: z104 SPLICE R1b

**Assigned range:** `7543f4f77..62c03b1a5`, inspected via `git show` and `git diff`. The single commit is `62c03b1a5`. It changes `notes/z104/SPLICE.md`, adding §§5–8 and the R1 scope edits, and adds `scripts/z104_splice_signed.py`.
**Earlier review:** `REVIEW_SPLICE_OPUS.md` (`138573edb`). This commit adds an erratum to that report (see §1).
**Imported inputs I did not re-derive:**
* Weil–Estermann and Salié (twisted Kloosterman) bounds;
* Burgess bounds on progressions (any r, prime modulus);
* Elsholtz–Tao's count of solutions, f(p) ≪ p^{3/5+o(1)} (the note cites Prop. 1.7; I did not check the numbering);
* PNT;
* `DEDEKIND_ES.md` Thm 4.5 / Cor 4.6.

## Verdict summary

| item | verdict |
|---|---|
| R1 scope fix (§0, §4) | **Resolved.** The 1201 statements now name the χ(xy)=−1 filter on each donor. The added break-rule justification, the classical Type II acknowledgement and the five-slice pointer are correct. |
| 1201 alignment in my R1 | **The author is right. My report had a transcription error:** (u,v)=(8,39), not (10,39). An erratum has been added to the original report. Conclusions unchanged. |
| §5: signed (negative-T) rows, sums, examples, 1201 and 3361 tables | **Correct**, and the tables were **reproduced exactly** by an independent engine. |
| §6: residual region (6), selection, cone proof | **Correct** (PROVED relative to the imported bounds). Every inequality was re-derived. Numerical illustration at p=4999681 and p=20005441 found no sign failures. |
| §7: full lattice Λ with prescribed signs | **Correct.** Δ odd, rank ≥2 at every prime, avoidance of the column-4 hyperplanes at small, medium and large ℓ, and sign forcing via the relation were all checked. Illustrated numerically: the span equals Λ at both test primes. |
| §8: forced character with near price | **Correct** algebra; the counting exponents check out. Not testable numerically: the intervals are nonempty only for p ≳ 10²² (harmless for a no-go). Algebra checked with scaled exponents. |
| Labels, triage, STATUS delta | PROVED (identities; §§6–8 relative to the cited bounds), EVIDENCE (sample), triage NULL, STATUS delta none: **endorsed. No STATUS promotion.** Optional: a single FRONTIER §6 line (see the end). |

No error requiring a fix was found in §§5–8. Nothing amounts to a proof of ES or a CLAIMED item.

## 1. R1 alignment at 1201 (erratum to my earlier report)

* My own replay at the time printed `u,v = 8 39`. The donors were (22,80) with (a,b)=(11,40) and (256,768) with (a,b)=(1,3).
* The paying alignment is (a−j, b−h) = (8,39), with r=1, W=312, Z=312, and triple (312, 9608, 46839). I re-checked this triple in exact arithmetic.
* The "u=10" in my report mixed the two alignments, exactly as the author says. An erratum blockquote has been added at the top of `REVIEW_SPLICE_OPUS.md`.
* The same erratum clarifies a second point: the 3361 count 32/32 in my R1 is for the any-length pool. With both words long it is 31/31, which matches the author's 13+11+7=31 plus the one extra short-word difference (60,98),(80,116)→841, which I also replayed.

## 2. §5: sign of the defect versus sign of the pair

* For T<0, (2) still holds. ec−a−b is negative and a multiple of p, so n≤−1 and s<0.
* Sums of a positive row and a negative row obey 4W=pr+u+v. With r,u,v>0, (5) gives a valid triple by the same proof.
* An output (A,B,C,Z) passing (5) satisfies 4Z−p=e with e|A+B and AB|Z, so §1 forces χ(AB)=−1. ✓ Donor signs indeed play no role.
* **1201 rows.** All eight quoted rows were checked for membership in my independent row set (long words, failed windows, T≠0 even):
  * (189,11,40,…), (188,1,3,…);
  * (18,1,13,…), (−17,7,26,…);
  * (254,1,9,…), (−253,5,8,…);
  * (489,1,38,…), (−473,1,8,…).
* The −,− sum gives 312 and the +,+ sum gives (306, 21618, 61251) ✓.
* The +,+ price miss (1,23,8,301) is genuine: χ(23)=−1 and 23∤301 ✓.
* **Tables.** My engine enumerates every even pair directly, computes K from the inverses, and finds Type II windows by a separate Y-loop. It does no pruning at 1201.
  * 1201 sum: (6/305, 12/1424, 7/1292). 1201 difference: (0/37, 1/225, 0/198). **Exact match.**
  * 3361 difference (both long; pruned by r<(a+b)/3, which is necessary): (13/454, 11/1736, 7/1046). **Exact match.**
  * 3361 difference, any length: 32 passes; the extra one is (60,98),(80,116)→841 ✓.
* The author's script prunes with `3r>u+v`. That is lossless even for the price-miss counts: any integral Z has (4Z−p)C=A+B with 4Z−p≡3 (mod 4) positive, hence at least 3.
* The script as committed runs in 3.0 s and its output matches the table.

## 3. §6: residual cone

* **(6).** Under the stated assumption (no negative word of length ≤3, five-slice theorem imported):
  * A=1 with C≥2 is the length-3 word [[e,C,4d]], with continuant 4dCe−4d−e=p ✓.
  * C=1 with A≥2 is [[A,4d,B]], with continuant 4dAB−A−B=p ✓.
  * The A=C=1 boundary is the length-2 word [[4d−1,B]].
  * Then pA/B=4dA²−A(1+A/B)/C ≥ 4A²−A ≥ 14, and C≤(A+B)/3 since e≥3 ✓.
* **Selection.**
  * x=4,6,8 give HJ lengths 4,6,8 when p≡1 (mod 24). All six hard classes mod 840 are ≡1 (mod 24) ✓.
  * u=(1+(x−1)p)/x and S=xv/p−1−1/(bp) ✓.
  * The pair sign is χ(b), because χ(4)=χ(6)=χ(8)=1 for these p ✓.
  * The sign of T and of s follows the interval for v as claimed: S₂<0 means T<0.
* **Box counts.** Main term ≍p, error O(√p log²p) from Kloosterman/Salié with completed progressions ✓.
* **Deletions.**
  * Length ≤3: Σ_{i≤√p} d(p+i)=p^{1/2+o(1)} ✓.
  * Any b dividing an ES denominator: p^{.6+o(1)} ✓. This makes X fail both Type I and Type II, so n≠0 ✓.
* **Cone.** I re-derived each step:
  * the elimination of γ;
  * ρ∈(−.07,.68);
  * slopes (.94,1.06), (−.96,−.84) and (2.89,3.11);
  * α′/B′ = 1+(σ₁−ρ)/(σ₂−σ₁) ≤ 1+1.13/1.83 < 1.7;
  * γ ≥ A−αw₁ > 0, using w₁<5/p, w₂<8/p and A ≥ 14B/p.

  Cramer with |L| gives integral nonzero coefficients of the stated signs, and L≍p³ ✓.
* **Price audit (8).** Correct, and tautological by construction: for (A,B)=1, (5) on L·(A,B,C) reduces to 4ABC | pC+A+B.
* **Illustration (my code, not a proof).**
  * Setup: p=4999681 and 20005441 (≡1 mod 840). I picked the first rows meeting (7) with b₁ even, b₂ and c₂ odd, and signs (+,−,+), using exact window tests.
  * Results:
    * V parities (0,1,0);
    * Δ odd, with L=4Δ;
    * **0 sign failures** over 3000 random targets in (6);
    * **0 sign failures** over 46 edge targets: A at the bound 14B/p, A=B, C=1, C=⌊(A+B)/3⌋, and B up to 10¹⁵.

    Both variants hold at both primes.

## 4. §7: the whole lattice Λ

* **Lattice coordinates.** Every column lies in Λ by (4). The coordinates V=(s+a+b)/4 are well defined, and pV=cX+((p−1)/4)(a+b) ✓.
* **Δ is odd.** Since p≡1 (mod 8), V≡cX (mod 2), which gives V parities 0,1,0. The mod-2 determinant is 1 ✓.
* **Rank ≥2 at every prime.** Columns 1 and 2 are independent mod ℓ unless ℓ | b₁−b₂. That difference is odd and nonzero, since the b intervals are disjoint. For those ℓ the condition b₁b₃≢1 is imposed:
  * small ℓ: b₃≡0, with M₃≤p^{.002};
  * larger ℓ: each costs O(1+p/(ℓM₃)), and there are O(log p/log log p) of them, so the total is o(p/M₃) ✓.
* **Column 4.**
  * Construction: x=16, with p mod 16 ∈ {1,9}, both giving length ≥4 ✓. S=xv/p+k−x−1/(bp)∈(.09,.21) and T≍p>0 ✓. ps=2xbc−1−b ✓.
  * Hyperplanes mod odd ℓ turn into conditions on (1,b,s) ✓.
  * Small ℓ (ℓ∤2xp): a unit b and a free c reach every s ✓.
  * Medium ℓ: at most 2ℓ excluded (b,c) classes. With (10) at m=Mℓ≤p^{.102}, the loss is O(p/(ℓM²)+ℓ√p log²p) = o(p/M²) ✓.
  * Large ℓ, including ℓ=p with P=p²:
    * Lift to b(2xc−H)≡J (mod P) and apply Dirichlet with t≤p^{.05}.
    * The integer b(2xtc−H′) takes O(p^{.95}) values, none of them 0 since tJ≢0 (mod p).
    * The divisor bound then gives p^{.95+o(1)} deleted rows in total ✓.
* **Rank 3 mod every ℓ|Δ, hence span = Λ.**
  * The rank is 3 mod every ℓ|Δ.
  * The quotient by the first three columns has order |Δ|. Rank ≥2 at each ℓ makes it cyclic, and column 4 generates it.
  * So the span is Λ, and the quantitative step "choose λ₄ in its class mod Δ" is legitimate.
  * Optional: state the cyclicity explicitly.
* **Sign forcing.** Column 4=(1,b₄,s₄) lies strictly inside (6): p/b₄>18.8 and s₄/b₄<1/3. With A=1, αw₁<1.7·5/18.8<1. So the relation has signs (+,−,+,−), and adding multiples of it forces the prescribed multiplicity signs ✓.
* The Type I variant (C,0,A+B) is in Λ for any actual Type I direction, since then A+B+C≡0 (mod 4). The identity giving (pdAB, dAC, dBC) is correct ✓.
* **Illustration.** At both test primes a column 4 with x=16 made the gcd of all 3×3 minors (in lattice coordinates) equal 1. The coefficients of column 4 in the first three had signs (+,−,+) ✓. Some earlier col-4 candidates gave gcd 3, 7, 9 or 21; this is consistent with the theorem's need to avoid ℓ|Δ hyperplanes.

## 5. §8: character forced together with the near price

* A|Z because 4A | p+e. e≡3 (mod 4). χ(Z)=χ(e)=−1 because 4Z≡e (mod p).
* B≡−A (mod e) makes C integral, and B odd gives gcd(A,B)=1. χ(AB)=χ(B)=−1 because χ(2)=1.
* W=CZ satisfies 4W=pC+A+B, so (A,B,C)∈Λ ✓. The vector lies in (6) ✓.
* 1<Z/(AB)≤1+O(p^{−.04}) ✓.
* The d=1 remark is correct: e | Z/A+A ⇔ e | p+4A², using gcd(e,4A)=1. The d-release criterion (d | Z/A and e | p+4A²d) is correct as well, since gcd(e,Ad)=1 follows from gcd(e,Z)=gcd(e,p)=1.
* **Counting.**
  * The e-progression has about p^{.61} terms; Burgess applies. After removing p^{.6+o(1)} excluded Z, at least p^{.61} choices remain (margin p^{.01−o(1)}).
  * The B-progression has length about p^{.27}. That is above p^{1/4}, so Burgess applies with r≳13 for prime modulus.
* **Sizes.** The interval [Z/A−p^{.92}, …] is positive only once p^{.04} exceeds about 8, i.e. p ≳ 10²². So this "sufficiently large" cannot be illustrated, which is irrelevant for a no-go statement.
* **Algebra test with scaled exponents** (p=20005441, A=8, e∈[3001,6000], B within Z/A·(1−1/100, 1−1/200)): 6 instances. All asserted identities, signs, membership in (6) and Λ, the non-integrality of the price, and e∤p+4A² held.

## 6. Assessment and optional changes

* The R1b content is correct. Its substance is a precise method no-go: signed HJ-donor splicing at a putative failure faces no linear or lattice obstruction at all. The whole obstruction is the nonlinear price (8) (or the Type I analogue), and pair signs buy nothing.
  * §8 shows that even forcing the output character together with a relative price error of p^{−.04} does not pay.
* The note scopes this correctly ("Not a proof that a paid direction exists"). The heavy analytic §§6–7 prove a negative about a method, not anything about ES.
* **Triage:** NULL is acceptable. If the director wants it recorded, one FRONTIER §6 line (METHOD-CX/BARRIER-SCOPED) would fit: "HJ-donor splicing (z104 SPLICE): at every large hard p, four failed-window long pairs with arbitrary prescribed signs span the full lattice Λ with fixed coefficient signs; the only obstruction is the nonlinear price 4ABC|pC+A+B; the 1201 miss is specific to −,− positive-defect differences." No STATUS change.
* **Optional:**
  * §7: state explicitly that rank ≥2 at every ℓ makes the quotient cyclic.
  * §8: note that "sufficiently large" means p ≳ 10²² for the B interval.
  * §6: give the exact ET statement used, i.e. the bound on the number of solutions.

## 7. Not checked

* The analytic imports themselves (the Kloosterman/Salié completion constants, the Burgess ranges on progressions) and the ET citation numbering.
* The five-slice theorem.
* The 241 and 3361 sum tables of the author's script; I replayed only the 3361 difference table and both 1201 tables.
* Any effective threshold for §§6–7.
* Panel primes other than 1201 and 3361 for §5.

## Replay coverage

All replays ran under ulimit -v 2 GB, each under 3 s, single process. The reviewer scripts are kept in /tmp only; their logic is described above. The R1 engine is in the appendix of `REVIEW_SPLICE_OPUS.md`, extended to T<0 rows.

* Author script as committed: matches its own printed table.
* Independent signed-row engine: the 1201 tables, the 3361 difference table, and membership of all eight example rows.
* Cone and lattice illustration at p=4999681 and 20005441.
* §8 algebra with scaled exponents.
