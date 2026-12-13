# Opus hostile review — z98 INDEX R1c (supplement)

**Assigned range:** `5389a50ee..229abe7ee`, a single commit `229abe7ee`.
- `notes/z98/INDEX.md`: §0, the P1/P2 edits in §§6–7, and new §§9–11.
- `scripts/z98_index_defect.py`: new.
- `scripts/z98_index_rays.py`: adds `last_test`.

**Reviewer:** Claude Opus (cross-lab), 2026-12-13. This supplements `REVIEW_INDEX_OPUS.md` (R1a) and `REVIEW_INDEX_R1B_OPUS.md` (R1b).
**Dependencies relied on:**
- `notes/z84/GEOM_LATTICE.md` Thm 1: the Type I/II parametrisation and the shell form "m=4ebd−p>0, m | b+d or m | 4eb²+1".
- The R1b-verified §§6–8 of this note.
- Dirichlet's theorem on primes in progressions (the §10 supply).
- `data/z84/geom_lattice/m1_2_1e8.txt`: 7681, 225289 and 285121 are all listed II₁ zeros there.

**Verdict:**
- P1 and P2 are correctly incorporated.
- The §9 offset counterexample at 2521 replays exactly.
- The §10 algebra is correct: the three factorizations, the converse construction, the existence of a charge, E≡1 (mod 4), E≤2Y−5, the minimum-charge divisor property, and the correction equation with its divisor reformulation.
- The §11 exact misses at 285121 replay independently for both shells and both endpoints of both minimum witnesses. The 7681 and 225289 positive examples are exact.
- No errors and no required fixes.
- Triage METHOD-CX for §§9–11, otherwise NULL, with no STATUS delta: agreed.
- No candidate ES proof or disproof is involved.

## 1. P1/P2 updates
- **P2 (§6).** "For p≥2q³+3q … J≥1 implies G>KS≥D, so G/D>1". This is correct. The caveat "need not rule out either full type" is correct too.
- **P1 (§7).** 3/(4√e)=0.45490<0.455<1/2. "The threshold is unstated and may be very large" is the right scope.
- **§0.** Accurate.
  - The Result sentence now leads with the failures.
  - The labels separate EVIDENCE (exact single-engine misses) from PROVED.
  - The Review line cites both prior reviews.

## 2. §9 — offset counterexample at 2521 (EVIDENCE; independently replayed)

My engine reuses the R1b one: the Legendre symbol via Jacobi, inverses via extended Euclid, all H−1 second marks enumerated, and my own bridge over k∈{m,m⁻¹} with both M's plus the h=1 boundary.

| item | note | replay |
|---|---|---|
| q, y, d, h | 11, 1146, 1, 5 | 11, 1146, 1, 5 ✓ |
| last mark | a=8, b=916, w=944, D=7, G/D=49 | same; R=4, S=3, so the offsets are −2…3 ✓ |
| offset counts −2…3 | 4, 8, 12, 12, 8, 4 | 4, 8, 12, 12, 8, 4; **0 paying** ✓ |
| start / child pays | neither | neither ✓ |
| a=4 central ray | pays Type II at 55 | n=5, m=55, Type II (M=644) ✓ |
| label 29 | reached at a=6, j=51 (e=29, c=245), not at a=8 | (e,c)=(29,245), χ(29)=−1; 29 is not reached at a=8. It is also reached at a=4. ✓ |

Scope is correct:
- 2521<8q³=10648, so the §7 theorem is not contradicted.
- What is refuted is the §8 "falsifiable next test" taken as an all-hard-prime forcing scheme on the last mark; 2521≡1 (840) is a hard prime.
- For completeness: all four first marks at 2521 fail at every offset except a=4 (ℓ=−1: 2 paying; ℓ=0: 1) and a=6 (ℓ=1: 1).

## 3. §10 — the minimum charge: hand verification
- **E≡1 (mod 4).** p≡−EY (mod 4) with Y≡3 gives 1≡−3E.
- **Factorizations.** UY=4A(A+B)−EY=4A²+p; VY likewise. UV=16u²AB−4uE(A+B)+E²=4u²(4AB−EY)+E². U,V≡−E≡3 (mod 4). **Correct.**
- **Converse.** U is the cofactor, so U≡3 (mod 4). E=[−U]₄A lies in [1,4A−1], since U is odd. u=(U+E)/(4A) and B=uY−A satisfy 4AB−EY=UY−4A²=p, so B=(p+EY)/(4A)>0. **Correct.**
- **Existence.**
  - Dirichlet + CRT give a prime Y≡3 (mod 4) with (Y/p)=(p/Y)=−1, hence (−p/Y)=1.
  - 2A≡±√(−p) (mod Y) has a solution A∈[1,(Y−1)/2], so E≤4A−1≤2Y−3.
  - Since 2Y−3≡3 and E≡1 (mod 4), E≤2Y−5. **Correct.**
- **Minimum property.** A divisor Z≡3 (mod 4) of p+4i² has cofactor ≡3 (mod 4). Putting the cofactor in the Y slot gives a witness of charge [−Z]₄ᵢ. The form is symmetric in A,B, so this works for i=B too. **Correct.**
- **E=1.** Then (p+Y)/4=AB and A+B≡0 (mod Y): the §8 Type II test at level Y. **Correct.**
- **Correction equation.**
  - Use k=EY−4Av and A+c=tk with B−v=dc.
  - Multiply by d and substitute B=uY−A. This gives (4Adt−1)v=(dtE−u)Y−(d−1)A.
  - The triple (Adc, pdAt, pdct) sums to (p+k)/(pAdc)=4/p.
  - Divisor form: f=4Adt−1 gives fk=4Ad(A+c)−k=4dA²+p.
  - Conversely, f≡−1 (mod 4Ad) with f | p+4dA² forces p+k≡0 (mod 4Ad), so c is a positive integer and tk=A+c. **Correct.**
- **The free Type II test is exactly Thm 1 (II)** with b=i (or d=i; the form is symmetric), e=d′, f=t.
  - The bound c≤(p+i)/(4i−1) follows from 4ic−p≤k≤i+c.
  - So the test is complete for "i in a Type II slot".
- **Type I identity.** b(4di²+1)=i(k+p)+b. So k | 4di²+1 ⇒ k | pi+b, which gives b≤p(i+1)/(4i−1) and p<4dib≤p(i+1)+b. **Correct.**
- **Scope of the Type I test.** This is the Thm 1 shell m | 4eb²+1 with i in the *squared* slot only. The note says so ("keeps i in the indicated slot only").

## 4. §11 — independent replay at 7681, 225289, 285121

My witness enumeration is independent of the author's: a loop over A≤⌊√p⌋+E, with trial-division divisors Y of p+4A². The bound A≤√p+E is valid: if A>√p+E then (4A−2E)A>2A²>p. Ordered A≤B suffices by symmetry.

My level test uses `factorint`-based divisors plus residue pairing, with exact triples. The shell searches are my own loops:
- Type II: over c and d directly.
- Type I: the **original** condition k | 4di²+1 over the full (b,d) box, rather than the derived k | pi+b.

| prime (mod 840) | E=1 witnesses | E=5 witnesses (A,B,u,Y) | 4 labels U, Y, V, 5Y | minimum-property violations | fixed-end shells |
|---|---|---|---|---|---|
| 7681 (121) | none | (2,987,23,43), (2,1072,6,179) | all fail | 0 | d=5 at i=2: f∈{39,199}. The repair d=5, t=1, v=2, c=197, k=199 gives (1970, 76810, 7565785) = 4/p exactly ✓ |
| 225289 (169) | none | (8,7102,18,395), (14,4084,6,683), (54,1069,1,1123), (116,486,14,43) | all fail | 0 | d=5 fails at all 8 ends. Free Type II: the only hit is i=8, (c,d,k)=(587,12,119), t=5; triple (56352, 108138720, 7934678580) exact ✓ |
| **285121** (361) | none | (16,4514,6,755), (171,419,2,295) | all fail | 0 | Free Type II: **0 hits** at i=16, 4514, 171, 419. Type I (squared slot), direct test: **0 hits** among 826405 / 807706 / 810246 / 808797 candidates. The counts match the author's exactly. |

**Positive controls.**
- The same Type I routine at 285121 finds hits for i=1, 2, 4, 5, 6, 7, 8 (15, 3, 4, 7, 2, 4, 1).
- The Type II routine finds the 225289 i=8 hit.
- So the zeros are not an artefact of the loops.

I also re-ran the author's scripts (`z98_index_defect.py` 0.9 s, `z98_index_rays.py` `last_test`). Their output matches the note and my replay.

## 5. Findings

**No errors.** Optional items:

- **Q1 (scope phrase in §0/§11).** "Both shells" means: Type II with i in either (symmetric) slot, and Type I with i in the squared slot. Type I with i in the linear slot (m=4ebi−p, m | 4eb²+1) is untested.
  - The §11 text says "not arbitrary appearances of i elsewhere", which is accurate.
  - The §0 phrase "two-type fixed-end shell test" could add "(Type I: squared slot)".
  - I did not test that slot either. It needs a factorization of p²+4ei² for each e up to about 3p/4, which is beyond a sub-90 s replay.
- **Q2 (minor).** The script's tuple order (a,b,u,x,y,z), with x=U, differs from the note's (A,B,u,Y). This is harmless but confusing when reading the replay output.
- **Q3 (FRONTIER).** As METHOD-CX, a single FRONTIER §6 line would suffice. Suggested content: "last-mark offset forcing fails at 2521 (all offsets), and fixed-end minimum-charge repairs fail at 285121 (Type II both slots, Type I squared slot) — `notes/z98/INDEX.md` §§9–11". The orchestrator decides.

## 6. Per-result verdicts

| result | verdict |
|---|---|
| P1/P2 incorporation | correct |
| §9 2521 all-offset miss | EVIDENCE, exactly replayed by an independent engine; correctly scoped (not against §7's eventual theorem) |
| §10 factorizations, converse, existence (rel. Dirichlet), E≤2Y−5, minimum property, correction equation and its divisor form | PROVED, correct |
| §11 7681 / 225289 payments | exact triples verified |
| §11 285121 misses (labels, d=5, free Type II, Type I squared slot) | EVIDENCE, independently replayed with a different enumeration, and the Type I check uses the original divisibility; correct |
| Triage METHOD-CX (§§9–11) / NULL, no STATUS delta | agree |

## 7. Not checked
- I did not test Type I with the retained endpoint in the linear slot (Q1).
- I did not check minimum charges at other primes from `m1_2_1e8.txt` beyond the three named.
- I did not re-derive GEOM_LATTICE Thm 1 itself; I only checked that the shell conditions used here match its statement.
- I did not audit priority beyond the z84 citations.
- I did not use Lean.
