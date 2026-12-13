## §0
Result: Four long HJ words from two failed Type II windows can pay at a third window by subtracting their interior-minor defects, even when neither pair has zero defect (3361); forcing the subtraction remains open. Label: PROVED (elementary identities), EVIDENCE (sample)
Scope: One prescribed hard prime, not a proof of supply or of ES generally.
Review: none
Triage: NULL
STATUS delta: none

# SPLICE — crossing two canonical p-words

## 1. Preserve all interior minors, take a variable gcd

For prime p≡1 (8), attach to every 1≤x<p its inverse u in [1,p) and h=(xu−1)/p. These are the reverse denominator and doubly trimmed continuant of the negative Hirzebruch–Jung word p/x (length ≥2 when x>1), by the determinant-one continuant matrix. At y write v,j instead. We want *two different* words, not necessarily related by a local rewrite. Define

    x=g a < y=g b,     g=gcd(x,y) even,   D=g/2,
    T=u+v−p,           K=x j+y h−xy,       e=2gab−p.

Only consider 0<e<p. Keep T positive and even. The exact test is

    K/g = T/2.                                                   (1)

Indeed pK=Txy−x−y, so with c=T/2

    p (K/g−c) = e c−a−b.                                       (2)

The left side is a multiple of p even before imposing any height relation. Since a+b≤ab+1<p for these sizes, the following **strict one-sided strip** suffices:

    0 < e T < 2(p+a+b).                                        (3)

In fact (3) and (1) are equivalent here. Then a+b=ce and 4Dab=p+e give the actual integral denominators

    Dab,   pDac,   pDbc.

In particular the lower bound eT≥2(p+a+b) would hold for every such pair at a putative failure. The exact split has χ(xy)=−1 for χ Legendre mod p: each prime ℓ|ab has χ(ℓ)=(ℓ/e) (for odd ℓ use p≡−e mod ℓ and reciprocity; for ℓ=2 use e≡7 mod8). Now ab≡−a² mod e, (a,e)=1. This also shows that same-sign pairs are negative controls for the strip.

This normalization loses no Type II solution. In fact in a solution with X,pY,pZ and p∤X, one has p/4<X≤p/2 (by Y,Z≥1). Reduce Y:Z=a:b with gcd one, say Y=La, Z=Lb. Then (4X−p)Lab=X(a+b), so ab|X; write X=Dab, c=L/D=(a+b)/(4X−p) integral since gcd(4X−p,X)=1. Equality a=b=1 is impossible. Take x=2Da,y=2Db, both below p, and 2c<p by a+b≤ab+1. The inverses add to 2c mod p by clearing xy. They cannot sum to 2c: (u+v)/p>1/x+1/y=(a+b)/(2Dab), and p e>p+e for e≥3. Thus T=2c exactly. The free scaling is deliberate: raw coprime a,b may include 1 (the inverse at 1 cannot give a positive T), while using 4D instead of 2D may exceed the canonical range. This is a normalization of the integer price, not a lower bound obtained by counting aliases.

## 2. First pressure test

At 3361 both words x=50, y=340 have length at least four. Their inverse and inner pairs are (605,9), (2758,279); K=10, T=2, g=10, e=39. The output is (850,84025,571370). At 2521 use (8,636) giving K=28, T=14, e=23, both words long; output (636,70588,5611746). These are examples of (1) that do not require either input to be shortened first; not exclusions of other words or other solutions. Replay (single Python engine, exact fractions, brute cross-check of the two enumerations for the inputs through 577):

    (ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z104_splice.py)

## 3. Screen and gap

Compare `DEDEKIND_ES.md` Thm 4.5, z86 `WILD` §§6–8 (one H and unpriced label pools), z88 `OVERLAP` §12, z89 `PROOF` §11, z90 `JOINT` §§1,23 (aliases), z93 `GLUE` §§1–2, `CRITICAL` §§8–11, z95 `INTERIOR` §9 (rational crossings) and `BRAINSTORM/farey_chain_frieze.md`. Here K is computed on two actual canonical words, not an arbitrary lifted crossing. This uses all lengths at fixed p (B1,B6). The tie is e|a+b at ab|(p+e)/4 (B2); no asymptotic, transparent coset or pigeonhole argument (B3–4). One payment per prime in the six Mordell classes would suffice by the standard prime reduction. At any failure not only is (3) absent but every word with negative sign has length ≥4 by the five-slice theorem. The gap is to exploit both restrictions together. A sharp next test is the *first excluded row* eT=2(p+a+b): can an opposite-sign contact there force a different actual payment via another factor allocation, without assuming the row itself lies inside (3)?

|Screen|Status|
|---|---|
|F1 odd squares (B5)|Negative product of unit Jacobi symbols impossible.|
|F2 numerator eight|The choice g=2D pays 4Dab; D odd allowed (3361); no 8 or C-even assertion.|
|F3 composite zeros|Prime-only converse, no claim of Type II at 4545 or of star hits at composites.|
|F4 restricted prime zeros|Full Type II not star or genus subset; e.g. 409, 577, 102001 in the script.|

## 4. Subtract the overshoots instead (R1)

Keep the signs χ(xy)=−1, 0<e<p and c=T/2 positive integral but suppose (3) fails. Put

    X=Dab,    n=K/g−c≥1,    s=c+n=K/g.

Each ordered input pair contributes a point (a,b,s), with its actual decoration (c,X). By (2)

    4cX=ps+a+b.                                                 (4)

A second pair at another window Y supplies (h,j,t), (k,Y), defect m=t−k (here h,j are new letters, not the inner minors in §1). Swap its letters if desired. Take positive differences

    u=a−h,    v=b−j,    r=s−t,    W=cX−kY,    l=gcd(u,v).

**Splice.** It suffices that

    l | r,           r (u/l)(v/l) | W.                          (5)

Indeed 4W=pr+u+v so W is positive. Write A=u/l, B=v/l, C=r/l, d=W/(rAB). Then 4dABC=pC+A+B, giving denominators

    Z=W/r=dAB,      pdAC,      pdBC.

No new divisor search on Z is required. In particular with n=m one takes r=c−k and the output uses the extrapolated point Z=(cX−kY)/(c−k). With n≠m the same formula would generally give the wrong price; both K/g values are needed. The condition l|r cannot simply be dropped when cancelling repeated factors. A second derivation of the exact loss: on the primitive direction (A,B,C) the test becomes 4ABC|pC+A+B, a full Type II condition on the **difference**, not on the inputs. Compare z93 `DIRECT` §6: each point by itself need not have the 4abc price nor even come from a one-odd 2/p triple; we use a specific difference, not arbitrary interpolation on a line. As in that note, an unrestricted supply of directions derived *from* a solution would be circular.

**Non-native example.** At 3361 the words from (x,y)=(14,290) and (60,580) are all long (length ≥4), with one negative sign in each pair. The rows (s,a,b,c,X,n) are

    (128,7,145,106,1015,22),     (88,3,29,85,870,3).

Neither X nor Y is a first denominator of **any** Type II solution: their costs are 699 and 119, respectively; the exact divisor checks are in the replay. Yet (u,v,r)=(4,116,40), W=33640, l=4, giving (A,B,C,d)=(1,29,10,29) and (841,3361·290,3361·8410). This differs even from the canonical example in §2. At 7681 the equal-defect option also works with n=m=120, rows (294,11,295,174,3245,120), (267,8,109,147,3488,120), giving W/r=1922 and (A,B,C,d)=(1,62,9,31). No claim that these primes lack some other small-word payment.

**Adverse test.** Same replay as §2. Rows of the table are counts, single engine; no extrapolation. Iterate p/4<X<p/2 and all coprime a<b with ab|X; this is exhaustive by x=2X/b,y=2X/a. Retain all opposite-sign pairs of length ≥4 on *both* words with positive even T, n≥1. For (5) require four distinct input labels, X≠Y, test both relative alignments and count successful ordered-by-s choices with multiplicity. For unequal n,m additionally delete *all* source windows where any Type II pair pays; this is only an adverse diagnostic. The sorted search breaks when 3r≥a+b, since any hit requires u+v≥3r.

|p|retained (n=1 only)|retained (all n)|equal defects paid|unequal paid after deletion|
|---:|---:|---:|---:|---:|
|1201|4|399|0|0|
|2521|7|1106|0|7|
|3361|6|1659|0|13|
|3529|8|1358|0|60|
|5569|10|2118|0|48|
|7681|13|3704|1|175|
|102001|15|74151|1|not run|

Thus an unconditional demand for the strict mixed test at every hard prime is false (1201); so is relying on equal overshoots alone (3361). These are not refutations conditional on a simultaneous absence of short negative words and direct Type II hits. Under those absences every pair in the sign-filtered strip test has n≥1 and a long negative member (its positive mate can be short), and the entire resulting point set avoids (5). The decisive missing statement is that these joint exclusions are impossible. Even allowing *both* mates to have any length and either equal or unequal positive defects, without deletion but requiring four distinct labels and Z different from both donors, the subtraction still misses at 1201 (also the non-hard controls 193,241, same replay). A further falsifier would allow signed T and hence a negative defect in one row, preserving (4), and again require a genuinely new window at 1201. The price on the difference, not existence of many points, is essential (B2–4); (4) alone does not force any such difference. The §3 screens still apply, in particular no numerator-eight or generic chord law is inferred.
