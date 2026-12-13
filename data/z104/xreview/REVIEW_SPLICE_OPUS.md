# Hostile cross-lab review (Opus): z104 SPLICE

> **Erratum (R1b supplement, `REVIEW_SPLICE_R1B_OPUS.md`):**
> * In R1, "u=10" is a transcription error. The successful alignment is (a−j, b−h) = (11−3, 40−1), so **(u,v)=(8,39)**. My own replay printed 8 39 at the time. Nothing else changes: r=1, W=312, Z=312, the triple (312, 9608, 46839) and the verdict all stand.
> * The R1 sensitivity counts quoted for 3361 (32 relaxed, 32 after deletion) are for the **any-length** pool. With both words required long, the counts are 31 and 31. For 2521 the counts are 17 and 13 in both pools.

**Assigned commit:** `7543f4f77`, inspected via `git show`. It adds `notes/z104/SPLICE.md` and `scripts/z104_splice.py`.
**Reviewer:** Claude Opus. The author lane is Claude-side; this is the Opus review the director requested.
**Dependencies quoted by the note:**
* The five-slice theorem (`DEDEKIND_ES.md` Thm 4.5 / Cor 4.6). I did not re-verify it. It is used only in the conditional "at a failure" remarks.
* The classical prime reduction to the six Mordell classes. This is standard.

## Verdict summary

| item | verdict |
|---|---|
| §1 identity (2), equivalence (1)⟺(3), χ(xy)=−1 necessity | **Correct, PROVED** (elementary). |
| §1 converse (every Type II solution appears with T=2c) | **Correct, PROVED**, and replayed exhaustively for the panel up to 7681. |
| §2 examples at 3361 and 2521 | **Verified** in exact arithmetic. |
| §4 subtraction (4), (5) and the reconstruction of (A,B,C,d) | **Correct, PROVED** (linear identity). |
| §4 non-native 3361 example and 7681 equal-defect example | **Verified**: all data, lengths, signs and costs, plus the fact that the donor windows are not Type II windows. |
| §4 adverse table (7 primes × 4 columns) | **Reproduced exactly**. The replay is fully independent for p ≤ 7681 and semi-independent for 102001. |
| "1201 failure" | **Verified for the stated opposite-sign donor pool only. Not robust:** with same-sign donors admitted there is a hit at 1201 (see R1). This needs a wording/scope fix. |
| Labels, triage, STATUS delta | The note's labels are PROVED (identities) and EVIDENCE (sample), with triage NULL and STATUS delta none. **I endorse these. No STATUS or FRONTIER promotion is warranted**; a WAVES line is enough. |

No claim about ES in general, and no CLAIMED item, arises.

## 1. §1: strip, equivalence and converse

* **Identity pK=Txy−x−y.** Substituting pj=yv−1 and ph=xu−1 gives pK=xy(u+v−p)−x−y. Here g|pK and g<p, so g|K. Dividing by g and writing e=2gab−p gives (2): p(K/g−c)=ec−a−b. ✓
* **(3)⟺(1)**, assuming T>0 and 0<e<p.
  * From gab<p we get ab<p/2, so a+b≤ab+1<p. Then −p<ec−a−b<p under (3), and the expression is a multiple of p, so it is 0.
  * Conversely, (1) gives ec=a+b, and 0<ec<p+a+b.
  * The output triple satisfies 1/(Dab)+(a+b)/(pDabc)=(p+e)/(pDab)=4/p. ✓
* **χ(xy)=−1.**
  * Write χ(xy)=χ(ab). From e=4Dab−p we get e≡3 (mod 4).
  * For an odd prime ℓ dividing ab: (ℓ/p)=(p/ℓ)=(−e/ℓ). Jacobi reciprocity with e≡3 (4) turns this into (ℓ/e).
  * For ℓ=2 dividing ab: Dab is even, so e≡7 (mod 8) and (2/e)=1=χ(2).
  * Then b≡−a (mod e) gives (ab/e)=(−1/e)=−1. ✓
  * Optional: say explicitly that e≡3 (mod 4) is the fact used at both steps, and that e≡7 (8) holds only when 2|ab; otherwise e≡3 (8), which is harmless.
* **Converse.**
  * The bounds p/4<X≤p/2 hold. Writing Y=La and Z=Lb, we get ab|X from gcd(ab,a+b)=1, and e|(a+b) from gcd(e,X)=gcd(p,X)=1.
  * a=b=1 would force X=(p+1)/4, which is impossible for p≡1 (4). e≥3 because e≡3 (mod 4).
  * u+v≡2c (mod p). Ruling out u+v=2c through pe>p+e is correct; it uses xu≥p+1, which holds because x≥2.
  * Hence T=2c. ✓
* **Prior work.** As an arithmetic statement, §1 is the classical Type II parametrisation (4ab | p+e, e | a+b). What is new is reading it in inverse/HJ coordinates (T=u+v−p, s=K/g).
  * The terminology checks out. I verified for every x<p at p=1201 and 3361 that u is the continuant of the reversed trimmed word and h is the doubly trimmed continuant (0 mismatches).
  * Optional: one sentence acknowledging that §1 is the classical Type II parametrisation.

## 2. §4: defect subtraction

* (4) 4cX=ps+a+b follows from (2), using e=4X−p.
* The difference gives 4W=pr+u+v. With l|r and rAB|W, dividing by l gives 4dABC=pC+A+B, and the three denominators sum to 4/p. ✓
* In the equal-defect case r=c−k. ✓
* p∤Z is automatic, and p<4Z<2p is necessary.
* **Structural remark** (the note already concedes this). (4) is affine-linear in (a,b,s,cX). The hit condition is exactly a Type II solution in the primitive direction of the difference. Donor-specific data (sign, length, n, the split of cX) do not enter (5) at all. So the splice is a re-parametrisation of Type II solutions by differences of donors. Any forcing has to come from donor supply, which is exactly the gap the note names. The NULL triage is right.
* **The break rule "3r≥a+b" in `unbalanced`.** It is valid but not justified in the note. The justification is that A+B=C(4Z−p), and 4Z−p≡3 (mod 4) is positive, so it is ≥3; also u+v<a+b. My replay without the break gives identical counts.
  * Optional: add that clause.

## 3. Replays (all with ulimit -v ≤ 3 GB, each under 75 s, single process)

1. **Author script as committed:** `uv run … python -B z104_splice.py`, 2.7 s. Every printed line matches the note's table, and the internal brute cross-check up to 577 passes.
2. **Independent engine** (my code, reproduced in the appendix). It enumerates **all even pairs x<y<p directly**, without the divisor loop or the sorted break. It computes K from the inverses, gets Type II windows **separately** by a direct Y-loop on e/X=1/Y+1/Z with exact Fraction checks, and searches **all** ordered donor pairs.
   * For p ∈ {193,241,409,577,1201,2521,3361,3529,5569,7681}:
     * the n=0 rows coincide with the Type II windows as sets of X;
     * the row counts equal the solution counts, and every n=0 row has χ(xy)=−1. This replays the converse and the "same-sign negative control" to 7681, not just to 577.
   * Table columns reproduced exactly:

     | p | n=1 | all n | equal | unequal after deletion |
     |---:|---:|---:|---:|---:|
     | 1201 | 4 | 399 | 0 | 0 |
     | 2521 | 7 | 1106 | 0 | 7 |
     | 3361 | 6 | 1659 | 0 | 13 |
     | 3529 | 8 | 1358 | 0 | 60 |
     | 5569 | 10 | 2118 | 0 | 48 |
     | 7681 | 13 | 3704 | 1 | 175 |

   * Relaxed test (all lengths, all n≥1, no deletion, Z new) at 193, 241 and 1201, opposite-sign pool: **0** hits. ✓
3. **102001** (X-loop with my own K/length/sign code and bucketed equal-defect search): baseline 16 windows, n=1 15, all 74151, equal-defect hits 1, namely (33456, 34440 → Z=25502). ✓ This is semi-independent: the row enumeration is structurally the same as the author's.
4. **Named examples:**
   * 3361 (50,340): lengths (6,8), signs (+,−), (u,h)=(605,9), (v,j)=(2758,279), K=10, T=2, e=39, triple (850,84025,571370) ✓.
   * 2521 (8,636): lengths (8,4), K=28, T=14, e=23, triple (636,70588,5611746) ✓.
   * 3361 (14,290)/(60,580): rows (128,7,145,106,1015,22) and (88,3,29,85,870,3), lengths (14,6) and (60,4), signs (+,−) each. The 3361 Type II windows are exactly {841,850}, so 1015 and 870 are not windows (costs 699 and 119). W=33640 gives Z=841 with (A,B,C,d)=(1,29,10,29) ✓.
   * 7681: rows as stated, n=m=120, lengths (8,57) and (64,7). Z=1922 is a Type II window; 3245 and 3488 are not. (1,62,9,31) ✓.

## 4. Required fixes

**R1 (scope of the 1201 falsifier; required wording fix).** §4 says "the subtraction still misses at 1201". That is true only for donors filtered to χ(xy)=−1, as the adverse test retains opposite-sign pairs only. Neither (4) nor (5) uses the sign of a donor. Same-sign pairs are actual word pairs at p, and at a putative failure they also all have n≥1. The note's own §1 sentence ("same-sign pairs are negative controls for the strip") concerns (1), not (5). Admitting them gives:

* **1201: one hit, which satisfies every other restriction in the note.**
  * Donors:
    * (x,y)=(22,80), opposite sign, lengths (4,80), X=440, n=60, s=189, c=129;
    * (256,768), same sign, lengths (8,9), X=384, n=41, s=188, c=147.
  * Four distinct labels, unequal defects, and neither 440 nor 384 is a Type II window.
  * u=10, v=39, r=1, W=312, Z=312 (a new window).
  * Triple (312, 9608, 46839); exact Fraction check ✓.
* The other panel primes with same-sign donors admitted, in the relaxed and the both-long variants:
  * 193: 4 hits;
  * 241: still 0;
  * 2521: 17 relaxed, 13 after deletion;
  * 3361: 32 relaxed, 32 after deletion.

So 1201 falsifies only the **sign-filtered** subtraction, not subtraction over all actual word pairs. The sentences in §4 and §0 ("forcing the subtraction remains open"; "an unconditional demand … is false (1201)") need to name the χ(xy)=−1 donor filter. They should also record this same-sign hit. The suggested next falsifier (signed T) is partly pre-empted: the simpler relaxation to same-sign donors already removes the 1201 miss. The 241 control still has no hit, and it is not a hard prime anyway. This changes nothing in the master files, since there is no STATUS delta and the triage is NULL.

## 5. Optional

* §1: the sentence acknowledging the classical Type II parametrisation; the e≡3 (4) remark.
* §4: the justification of the break rule (§2 above). Optionally, label the columns in the script output.
* §3 "every word with negative sign has length ≥4 at a failure" imports Cor 4.6 / the five-slice theorem. The pointer is there, but make the dependency explicit at that sentence.

## 6. Not checked

* The five-slice theorem itself.
* The §3 B1–B6 and F1–F4 cross-references to the other notes. I only spot-checked z93 `DIRECT` §§6–10 for priority. That note uses reciprocal-coordinate chords between 2/p donors and divisor-pair interpolation, which is related in spirit but not the same identity. **No priority conflict found.**
* The 23929 and 66529 lines, which the script prints but the table does not use.
* Primes beyond the panel.
* Any asymptotic or forcing claim, because the note makes none.

## Appendix: independent replay engine (as run; `uv run --offline --no-project python -B indep.py <p…>`)

```python
from fractions import Fraction as F
from math import gcd
def hjlen(p, x):
    n = 0
    while x: p, x = x, (-p) % x; n += 1
    return n
def typeII(p):
    S = set(); sols = []
    for X in range(p//4+1, (p+1)//2):
        e = 4*X - p
        for Y in range(X//e + 1, 2*X//e + 1):
            num = e*Y - X
            if num > 0 and (X*Y) % num == 0: S.add(X); sols.append((X, Y, X*Y//num))
    for X, Y, Z in sols: assert F(1, X) + F(1, p*Y) + F(1, p*Z) == F(4, p)
    return S, sols
def rows(p):
    R = []
    for x in range(2, p, 2):
        u = pow(x, -1, p); h = (x*u - 1)//p
        for y in range(x+2, p, 2):
            g = gcd(x, y); a, b = x//g, y//g; X = (g//2)*a*b; e = 4*X - p
            if not (0 < e < p): continue
            v = pow(y, -1, p); T = u + v - p
            if T <= 0 or T % 2: continue
            j = (y*v - 1)//p; K = x*j + y*h - x*y; s = K//g; c = T//2; n = s - c
            assert p*n == e*c - a - b and n >= 0
            R.append(dict(x=x, y=y, a=a, b=b, c=c, s=s, n=n, X=X, sgn=pow(x*y, (p-1)//2, p) == p-1))
    return R
def hits(p, pool, equal, base, mixed):   # all ordered pairs, both alignments, no break
    out = []
    for L in pool:
        for Rr in pool:
            r = L['s'] - Rr['s']
            if r <= 0 or L['X'] == Rr['X'] or len({L['x'], L['y'], Rr['x'], Rr['y']}) < 4: continue
            if equal is True and L['n'] != Rr['n']: continue
            if equal is False and L['n'] == Rr['n']: continue
            if mixed and (L['X'] in base or Rr['X'] in base): continue
            W = L['c']*L['X'] - Rr['c']*Rr['X']
            for u, v in ((L['a']-Rr['a'], L['b']-Rr['b']), (L['a']-Rr['b'], L['b']-Rr['a'])):
                if u <= 0 or v <= 0: continue
                l = gcd(u, v)
                if r % l: continue
                A, B, C = u//l, v//l, r//l
                if W % (r*A*B): continue
                d = W//(r*A*B); Z = d*A*B
                if mixed and Z in (L['X'], Rr['X']): continue
                assert F(1, Z) + F(1, p*d*A*C) + F(1, p*d*B*C) == F(4, p) and Z in base
                out.append((L['X'], Rr['X'], Z, A, B, C, d))
    return out
# main: base==set of n==0 X; strict = sgn & both hjlen>=4 & n>=1;
# equal = hits(strict,True,base,False); mixed = hits(strict,False,base,True);
# relaxed = [h for h in hits(sgn & n>=1 rows,None,base,False) if Z not in donors];
# R1 sensitivity: same with the sgn filter dropped.
```
