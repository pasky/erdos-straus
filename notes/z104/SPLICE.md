## §0
Result: Four failed-window HJ pairs span the full mod-4 lattice with prescribed signs; a nonlinear carry pays at 1724209, but on ≫X/log^{5/2} X hard primes every Type II level 4r−1 requires r>1 and gcd(r,(p+11)/12)=1. Label: PROVED (identities; §§6–8 rel. Weil–Estermann, twisted Weil, ET, PNT and Burgess; §10 rel. the sieve inputs there), EVIDENCE (sample)
Scope: Each sufficiently large hard prime for §§6–8; signed multiplicities in §7. §10 excludes Type II only at the specified family of levels, not arbitrary levels or ES.
Review: cross-model §§1–4 at 7543f4f77 (`data/z104/xreview/REVIEW_SPLICE_OPUS.md`, scope fix applied below); §§5–8 at 62c03b1a5 (`9edc7de46:data/z104/xreview/REVIEW_SPLICE_R1B_OPUS.md`, includes the R1 alignment erratum in the earlier review); R2a unreviewed
Triage: BARRIER-SCOPED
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

This is the classical Type II parametrization, read on inverse labels; e≡3 mod 4. This normalization loses no Type II solution. In fact in a solution with X,pY,pZ and p∤X, one has p/4<X≤p/2 (by Y,Z≥1). Reduce Y:Z=a:b with gcd one, say Y=La, Z=Lb. Then (4X−p)Lab=X(a+b), so ab|X; write X=Dab, c=L/D=(a+b)/(4X−p) integral since gcd(4X−p,X)=1. Equality a=b=1 is impossible. Take x=2Da,y=2Db, both below p, and 2c<p by a+b≤ab+1. The inverses add to 2c mod p by clearing xy. They cannot sum to 2c: (u+v)/p>1/x+1/y=(a+b)/(2Dab), and p e>p+e for e≥3. Thus T=2c exactly. The free scaling is deliberate: raw coprime a,b may include 1 (the inverse at 1 cannot give a positive T), while using 4D instead of 2D may exceed the canonical range. This is a normalization of the integer price, not a lower bound obtained by counting aliases.

## 2. First pressure test

At 3361 both words x=50, y=340 have length at least four. Their inverse and inner pairs are (605,9), (2758,279); K=10, T=2, g=10, e=39. The output is (850,84025,571370). At 2521 use (8,636) giving K=28, T=14, e=23, both words long; output (636,70588,5611746). These are examples of (1) that do not require either input to be shortened first; not exclusions of other words or other solutions. Replay (single Python engine, exact fractions, brute cross-check of the two enumerations for the inputs through 577):

    (ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z104_splice.py)

## 3. Screen and gap

Compare `DEDEKIND_ES.md` Thm 4.5, z86 `WILD` §§6–8 (one H and unpriced label pools), z88 `OVERLAP` §12, z89 `PROOF` §11, z90 `JOINT` §§1,23 (aliases), z93 `GLUE` §§1–2, `CRITICAL` §§8–11, z95 `INTERIOR` §9 (rational crossings) and `BRAINSTORM/farey_chain_frieze.md`. Here K is computed on two actual canonical words, not an arbitrary lifted crossing. This uses all lengths at fixed p (B1,B6). The tie is e|a+b at ab|(p+e)/4 (B2); no asymptotic, transparent coset or pigeonhole argument (B3–4). One payment per prime in the six Mordell classes would suffice by the standard prime reduction. At any failure not only is (3) absent but every word with negative sign has length ≥4 by the five-slice theorem (`DEDEKIND_ES.md` Thm 4.5 and Cor 4.6, including the boundary). The gap is to exploit both restrictions together. A sharp next test is the *first excluded row* eT=2(p+a+b): can an opposite-sign contact there force a different actual payment via another factor allocation, without assuming the row itself lies inside (3)?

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

**Adverse test.** Same replay as §2. Rows of the table are counts, single engine; no extrapolation. Iterate p/4<X<p/2 and all coprime a<b with ab|X; this is exhaustive by x=2X/b,y=2X/a. Retain all opposite-sign pairs of length ≥4 on *both* words with positive even T, n≥1. For (5) require four distinct input labels, X≠Y, test both relative alignments and count successful ordered-by-s choices with multiplicity. For unequal n,m additionally delete *all* source windows where any Type II pair pays; this is only an adverse diagnostic. For fixed first row, the second rows are taken in decreasing t, so r increases. At a hit u+v=(4Z−p)r≥3r since 4Z−p is positive and 3 mod 4; but u+v=a+b−h−j<a+b. Thus 3r≥a+b permits stopping.

|p|retained (n=1 only)|retained (all n)|equal defects paid|unequal paid after deletion|
|---:|---:|---:|---:|---:|
|1201|4|399|0|0|
|2521|7|1106|0|7|
|3361|6|1659|0|13|
|3529|8|1358|0|60|
|5569|10|2118|0|48|
|7681|13|3704|1|175|
|102001|15|74151|1|not run|

Thus an unconditional demand for the strict mixed test **with χ(xy)=−1 on each donor** at every hard prime is false (1201); so is relying on equal overshoots alone in that pool (3361). These are not refutations conditional on a simultaneous absence of short negative words and direct Type II hits. Under those absences every pair in the sign-filtered strip test has n≥1 and a long negative member (its positive mate can be short), and the entire resulting point set avoids (5). The decisive missing statement is that these joint exclusions are impossible. Still filtering both donors to χ(xy)=−1, even allowing *both* mates to have any length and either equal or unequal positive defects, without deletion but requiring four distinct labels and Z different from both donors, the subtraction still misses at 1201 (also the non-hard controls 193,241, same replay). A further falsifier would allow signed T and hence a negative defect in one row, preserving (4), and again require a genuinely new window at 1201. The price on the difference, not existence of many points, is essential (B2–4); (4) alone does not force any such difference. The §3 screens still apply, in particular no numerator-eight or generic chord law is inferred.

## 5. R1b — sign of the defect versus sign of the word

For T negative even use (4) unchanged: c<0, n=(ec−a−b)/p<0, s=c+n<0. We can now **add** a negative-defect row to a positive one, requiring a positive resulting r and using the sums for u,v,r,W. Equation (5) with these new letters suffices by exactly the same proof, in particular W>0 even though one summand is negative. None of these linear operations assumes χ(xy)=−1 for a donor. Call χ(xy) the pair sign; it is unrelated to the sign of T. An output that passes (5) *must* have χ(AB)=−1 by §1, even if neither donor has negative pair sign.

At **1201** use the following (s,a,b,c,x,y,X) data; all words have length ≥4 and each source X fails every Type II test.

* Opus R1's positive-defect subtraction uses (189,11,40,129,22,80,440), (188,1,3,147,256,768,384), with pair signs −,+. The successful alignment is **(u,v)=(11−3,40−1)=(8,39)** (not the review's original (10,39), which mixes alignments; now corrected at 9edc7de46). Here r=1, W=312, giving (312,9608,46839).
* With the original −,− filter the signed **sum** (18,1,13,16,52,676,338) plus (−17,7,26,−14,28,104,364) gives the same triple. In contrast with (5), using c+k instead of s+t would get the wrong r.
* Even +,+ works: (254,1,9,223,76,684,342) plus (−253,5,8,−211,90,144,360) gives (u,v,r)=(6,17,1), W=306, d=3, triple (306,21618,61251).

**Actual price test** (EVIDENCE, single engine, exact fractions). Replay `(ulimit -v 500000; timeout 30 uv run --offline --no-project python -B scripts/z104_splice_signed.py)`. Keep all four distinct long labels, distinct Type-II-failed X,Y, nonzero even T; take either positive minus positive or positive plus negative, allow either relative alignment. Require u,v,r positive, l|r, Z=W/r integral in (p/4,p/2), different from X,Y, and χ(AB)=−1. For 1201 the counts passing/failing the **remaining** AB|Z test are

|operation|−,−|mixed|+,+|
|---|---:|---:|---:|
|difference|0/37|1/225|0/198|
|sum|6/305|12/1424|7/1292|

The 3361 positive differences after this deletion give 13+11+7=31 hits. For comparison with the Opus 32 after deletion, allowing short words too adds the mixed alignment from (x,y)=(60,98),(80,116) at Z=841. No claim on other panel counts of the review. The early r bound is again 3r≤u+v. The output negative sign is not enough even with all other cuts: at 1201 the +,+ sum giving (A,B,C,Z)=(1,23,8,301) fails 23|301.

## 6. R1b — independent selection for the entire residual cone

There is a stronger structural test of what the pair signs buy. **Before specifying any target**, one may select just three long pairs at each sufficiently large hard prime, of *any three prescribed pair signs*, from windows that fail even unrestricted ordinary completion. Positive integer multiplicities of these three fixed pairs with a signed defect allowed reach every residual Type II direction up to a common scale. This is a geometric supply statement, **not** a proof of a paid direction. One can instead require all defects positive and subtract the second pair. Both variants have exactly the same price on the output.

**Residual direction.** Suppose no negative word has length ≤3. For Type II in §1 write A≤B, C, d for the letters a,b,c,D. We must have A,C≥2: C=1 gives the star word, A=1 gives B=Ce−1, p=4dCe−4d−e, an outer-letter word. These are precisely five-slice cases including the boundary (`DEDEKIND_ES.md` Thm 4.5, §4.2 and Cor 4.6). Consequently

    A≤B,       p A/B≥14,       0<C≤(A+B)/3.                     (6)

Indeed pA/B=4dA²−A(1+A/B)/C≥4A²−A. The theorem covers **every** integral vector in (6), without checking solvability, coprimality or signs.

**Selection** (PROVED rel. Weil–Estermann and its quadratic twist, Elsholtz–Tao Prop. 1.7 and the elementary divisor bound). Take x=4,6,8 respectively, y=xb with y/p in (.82,.85), exchanging the two letters a=1,b in the third row so its vector reads (b,1,s). Thus X=y/2. All p/x have length x since p≡1 mod 24. Write S=s/b. Prescribe

    .95<S₁<1.05,    −.95<S₂<−.85,    .03<S₃<.06,                (7)

or use 2.9<S₂<3.1 for subtraction. In fact u=(1+(x−1)p)/x and v=y⁻¹ mod p, so by (4)

    S=xv/p−1−1/(bp).

Each open interval is available by taking v/p in a slightly smaller fixed interval and v≡p−u mod 2. Impose χ(y)=±1 as desired (χ(x)=1). There are ≫p choices independently: the standard inverse box count with sign and arithmetic progressions of bounded steps has main term half the product of the two progression counts divided by p, error O(√p log²p) by completion and the Kloosterman and twisted Kloosterman bounds (as in `notes/z90/JOINT.md` §1 (2), here just one rectangle). We use no input averaged over p. Remove y with p/y of length ≤3: O(p^{1/2+o(1)}) since at length three p=tij−i−j with i≤j up to reversal, i≪√p and j|p+i; length two uses divisors of p+1. Also remove every b dividing any denominator of any ordinary ES solution. This costs p^{.6+o(1)} by ET Prop. 1.7 (at prime p the total number f(p) of triples is ≪p^{3/5+O(1/log log p)}, from f_I(n)≪n^{3/5+O(1/log log n)} and f_II(n)≪n^{2/5+O(1/log log n)}) and the divisor bound (denominators are polynomial by bounding the successive sorted residuals). This deletion ensures in particular that X cannot pay at either type. Make all labels and all X distinct. There is still linear choice in each box. The fixed choices can use an exhaustive exclusion test, not a purported efficient ES algorithm. Here s,c have the required signs by the displayed formula and (4); n cannot vanish since X fails. This gives independent actual HJ data, not a formal point allowed to move after a target is selected.

**Cone proof.** Divide each vector by bᵢ and put wᵢ=1/bᵢ. The columns are P=(w₁,1,S₁), Q=(w₂,1,S₂), R=(1,w₃,S₃). Solve

    (A,B,C)=αP+βQ+γR.

Eliminating γ, the ratio (C−S₃A)/(B−w₃A) is in (−.07,.68) for large p. The two column slopes (Sᵢ−S₃wᵢ)/(1−w₃wᵢ) for i=1,2 are respectively in (.94,1.06) and (−.96,−.84) (or (2.89,3.11)). Thus α>0 and β>0 (or β<0). In addition α≤1.7B: in the subtraction case the fraction of the second-coordinate sum contributed by P is at most 1+1.13/(2.89−1.06), with the rescaling 1/(1−w₃w₁)=1+o(1); in the sum case both terms are positive. As w₁<5/p,w₂<8/p, γ=A−αw₁−βw₂>0 by (6) (in the sum case α+β≤(1+o(1))B). Clearing by the absolute determinant L of the three **original integer** columns gives integral multiplicities by Cramer's rule, all nonzero of the indicated signs. L≍p³ is fixed for the whole cone. No assertion about unit multiplicities or no repetitions.

**Price audit.** For (A,B)=1 the combined vector is (LA,LB,LC), so l=L and the combined W satisfies 4W=L(pC+A+B). Condition (5) is precisely

    4ABC | pC+A+B.                                               (8)

In particular no choice of the three signs changes the price, even when the three pairs are all made of positive words. F1–4 and B1–6 remain as in §3: the character on an actual payment, not just on a donor, is essential. The cone contains unpaid directions at squares if one ignores the character; the selection theorem is for primes. Nothing about the linear input mass is a lower bound for paid directions (B3). This does **not** solve ES by lifting an assumed solution: (6) is supplied unconditionally but there is no proof that (8) occurs there.

## 7. R1b — remove the entire common scale, not just its sign

**Theorem.** For every sufficiently large hard p, choose the three pairs in §6 suitably and add one further pair. All eight HJ labels can be distinct, all long, all four windows distinct and excluded as in §6. The four pair signs are arbitrary in advance, and all four defects can be required positive. With **positive integer multiplicities** on the first and third and **negative integer multiplicities** on the second and fourth in this all-positive-defect version, the set of attainable (a,b,s) is exactly

    Λ = {(A,B,C)∈ℤ³ : A+B+pC≡0 mod 4}.

In the variant with negative defect on the second donor, use a positive multiplicity on it instead. The coefficients need not be ±1. The selection is simultaneous for the whole lattice, not just the cone or some set of known solution directions. In particular with all four pair signs +1 the words can **all** have positive character. This is stronger than real linear span: a residual congruence index growing with p could have obstructed *unscaled* combinations. The proof removes even the large prime factors of that possible index.

**Proof.** Each column belongs to Λ by (4). In lattice coordinates (a,b,V) where V=(s+a+b)/4, one has

    pV = cX + ((p−1)/4)(a+b).

Use §6 with b₁ even, b₂,c₂ odd. These are allowed single residue choices on y and v in the box count (for c₂ we impose v≡p−u+2 mod 4). The V parities are then 0,1,0 since X=(x/2)bᵢ. The two columns with V even have independent first two coordinates mod 2. Hence the absolute determinant Δ of the first three in lattice coordinates is odd, nonzero and O(p³).

Arrange additionally that these three have rank at least two at **every** prime. After choosing columns 1,2 we need only consider odd primes ℓ dividing b₁−b₂, which is nonzero by the disjoint b intervals. At each require b₁ b₃≠1 mod ℓ, ensuring independence in the first two coordinates. For ℓ≤.001 log p impose b₃≡0 mod ℓ: their product M₃ is ≤p^.002 by PNT. This leaves ≫p/M₃ choices by the inverse box count, whose error is uniform for progression steps prime to p. Each remaining excluded class costs at most O(1+p/(ℓ M₃)) choices among those multiples, with an empty exclusion if ℓ|b₁. Their combined cost is o(p/M₃) since there are O(log p/log log p) such primes. The §6 deletions are negligible. Now fix the third column and thus Δ. Rank at least two at every prime means the first two Smith invariant factors are 1, so the quotient of Λ by these three columns is cyclic of order Δ.

For column 4 take x=16, y=xb, .82p<y<.85p. With u=(k p+1)/x for 1≤k<x take .1<xv/p+k−x<.2 and v≡p−u mod 2. This is a fixed-width subinterval of 0<v/p<1. Then T is positive of order p, and n>0 after the exclusions. The length of p/x is at least four: using the recurrence (p,x)→(x,−p mod x) the residues p mod 16 to check are 1,9. The column before passing to lattice coordinates is (1,b,s), with

    p s = 2x b c − 1 − b.                                      (9)

Prescribe **one arbitrary proper linear hyperplane modulo each prime ℓ|Δ** to be avoided in lattice coordinates. We prove that a single column avoids them all at once. Since ℓ is odd this is the same problem in (1,b,s). The restricted equation is either impossible, b fixed mod ℓ, or s≡λb+μ mod ℓ.

* For ℓ≤.001 log p choose one unit b and one c mod ℓ avoiding it. This is possible by (9) as ℓ∤2xp, and even a prescribed b class can be avoided by a unit. CRT these choices at modulus M, the product of those primes (empty product 1), with M≤p^.002 by PNT. For any odd m≤p^.102 and prescribed b,c mod m the box count here is

      κₓ p/m² + O(√p log² p),                                  (10)

  where κₓ>0 is fixed. This is exactly the same inverse progression count as in §6: y is prescribed mod xm, v mod 2m. The unit steps mod p give uniform errors, including the sign cut, and endpoints cost O(1) in the main term. Start with ≫p/M² columns.
* At any remaining ℓ≤p^.1 the excluded equation allows at most 2ℓ pairs of classes b,c mod ℓ (allow all c when b vanishes). Apply (10) with m=Mℓ. The loss is O(p/(ℓ M²)+ℓ√p log²p). This sums to o(p/M²), since Δ has O(log p/log log p) prime factors above .001 log p.
* At ℓ>p^.1 a fixed b class costs O(p/ℓ+1). For a specified line s≡λb+μ the actual identity (9) gives

      b(2x c−H)≡J mod P,     H=1+pλ,   J=1+pμ,   P=pℓ.

  This includes ℓ=p with P=p². Use integral lifts. Dirichlet approximation supplies 1≤t≤p^.05 and an integer H′≡tH mod P with |H′|≪P/p^.05. Therefore b(2xtc−H′) has only O(1+p^{2.05}/P+p^.95)=O(p^.95) possible values: it is congruent to tJ mod P, with b,c≪p. None is zero since tJ≠0 mod p. All are polynomially bounded as ℓ≤Δ. Factoring each determines b up to p^{o(1)} choices by the divisor bound; b determines y. Thus all these large primes together delete at most p^{.95+o(1)} rows, **before** the small-prime restrictions, negligible even afterwards.

Removing the §6 exclusions and coincidences still leaves choices. Take the hyperplane spanned by the first three columns at each ℓ|Δ. Rank is then three everywhere, as primes not dividing Δ were already settled. Smith normal form yields the whole lattice with arbitrary integer coefficients.

**Fixed signs.** The fourth column lies strictly in (6), since p/b>16 and s/b=xv/p+k−x−1/(bp) lies in (.09,.21). Thus §6 expresses a positive multiple of column 4 by a strict combination of the first three with the required signs. Moving that multiple to the left of the resulting zero relation with negative coefficient on column 4, sufficiently many repetitions force the prescribed coefficient signs in any representation. More quantitatively, a target of sup norm O(p) always admits multiplicities O(p³): choose the fourth coefficient in (−2Δ,−Δ] in its permitted class modulo Δ, then solve for the first three. This works integrally since Δ kills the quotient by the first three. The first three original columns form a matrix with inverse entries O(1/p) by cofactors and §6. In their basis, column 4 has coefficients of the prescribed signs, all ≫1/p in absolute value: in §6 take A=1,B=b,C=s, so α,|β|≫b by the separated slopes and γ≫1 by w₁<5/p,w₂<8/p, b<p/16. Divide respectively by b₁,b₂,b₃. Thus the correction by at least Δ≍p³ copies dominates the O(1) coordinates of the target while all coefficients remain O(p³). This finishes the proof.

**Joint failure constraint and exact remaining loss.** By (4) the fourth coordinate W of any such combination is forced, so the reachable quadruples are *exactly* `4W=pC+A+B`. This includes positive A,B,C without scaling, even when every donor window fails and every donor has two positive words. For coprime A,B the signed output of §4 pays exactly at ABC|W; positivity of W alone does not divide it. There is also a Type I test on the very same lattice: generate (C,0,A+B). If A,B,C>0 and ABC|W, then 4dABC=p(A+B)+C with d=W/(ABC)>0 gives the triple (pdAB,dAC,dBC). This allows a zero coordinate on the *intermediate* combination only. In both tests the final identity, not a sign reflection, gives positive denominators.

Thus under joint absence of short negative words and ordinary payments, even this full lattice contains no paid directions of either specified kind, yet none of its integral rows are missing. In the Type II cone the unpaid condition (8) is the original price, with no penalty left for donor signs, height, multiplicity index, or the choice of a particular p. This rules out using **proper additive subgroup loss** in the unrestricted integer span as a consequence of joint failure. It does not rule out a restriction on sparse coefficients, a nonlinear constraint or a direct proof of divisibility. This distinction matters: unrestricted signed splicing has completely flexible linear coordinates and still has no proved positivity at the nonlinear price.

## 8. Force the correct character and approach the price from above

Here is a stress test at **every sufficiently large hard prime**, not an invocation of an existing solution to select the coefficients. Use the same four pairs as §7, for example the all-positive-character words. One can impose simultaneously on an exact unscaled signed combination

    A|Z,    Z=W/C integer,    gcd(A,B)=1,    A+B=C e,    e=4Z−p,
    χ(AB)=χ(Z)=−1,           1<Z/(AB)≤1+O(p^{−.04}),

with A,B,C all growing and the vector in (6), and even exclude every Z appearing anywhere in an ordinary ES triple. So positivity and the output sign can genuinely be forced together, but even a power-small *relative* error in the price is insufficient.

Take A a power of two in [p^.04,2p^.04]. Choose e in [p^.65,2p^.65] with e≡−p mod 4A and χ(e)=−1. There are ≫p^.61 choices by Burgess on a progression (extract the step's character, leaving an interval); remove the ≤p^{.6+o(1)} choices making Z=(p+e)/4 a denominator, by ET. Thus A|Z. Take B odd in

    [Z/A−p^.92, Z/A−p^.92/2],    B≡−A mod e,   χ(B)=−1.

Again this is possible by Burgess since the progression length is ≫p^.27 and its step 2e is a p-unit. With C=(A+B)/e we have B≍p^.96, C≍p^.31 and (6), as well as (A,B,C)∈Λ with W=CZ. This proves the assertion by §7, including the output price and signs since χ(2)=1. No p-average or statement about primes in the auxiliary intervals is involved. Nor does this pay a fabricated signed solution by reflection: the *positive* price is strictly between 1 and 2. At the nearest integer d=1 the missing condition is already visible as e∤p+4A²: otherwise B′=Z/A would satisfy B′≡−A mod e, giving an actual solution at the excluded Z.

**Checkpoint.** Exact payment in (8) at one direction per hard p, or the Type I test of §7, suffices; no universal or eventual solution is claimed. The joint-failure implication from §§6–8 is that each selected signed system spans the whole linear lattice and passes even the displayed approximate-price tests while still missing every exact payment. A next falsifiable pivot would have to impose a *nonlinear* price constraint before generation. For example, releasing d but keeping A,e, simultaneous d|Z/A and e|p+4A²d are already sufficient (put B=Z/(Ad), using (e,Ad)=1); no selection law using only the two signs and the near-integer bound can force those two divisibilities at the same A,e. The exact failures in §5 and the Z exclusion here are controls for such a law. I would not pursue unrestricted donor sign selection further.

## 9. R2a — lock the nonlinear price first

Write P=(p−1)/4. Before generating any donor, take a factor pair

    p+4H=(4m−1)(4n−1),          H=4mn−m−n−P>0.

At level e=4r−1 put Z=P+r. The simultaneous test for §8 is: choose w>0, h=ew−Z>0 and require **h|w²**. This is the classical reciprocal-budget decoder (`notes/z95/INTERIOR.md` §1 with the two factors in the appropriate orientation), not a new equivalence. Indeed with g=(h,w), set

    A=h/g,   C=w/g,   d=g²/h,   B=Ce−A.

Then d is integral, dA²=h, dAC=w, and dAB=ew−h=Z>0. Thus d|Z/A and e|p+4dA² simultaneously; (Z,pdAC,pdBC) pays. Conversely these equations on a Type II solution give such h,w. Under absence of short negative words we need h∤w and w∤h at a hit: otherwise A=1 or C=1, excluded in §6. In particular **squarefree h cannot rescue that branch**. No cancellation of a common scale in a signed lattice has been used.

**Carry with a changed cost.** For k≥2 dividing n, first refactor mn as r=km, s=n/k. Set q=4m−1. Use w=s−t with integral t<s and e=4r−1; then

    h = H−(k−1)m+(k−1)s−et = (k−1)w + K,
    K = H−(k−1)m−kqt.

Thus h|K² is necessary and, when (h,k−1)=1, sufficient. At k=2 the test is exact without that caveat. In the particularly cheap double take t the quotient on dividing H−m+n/2 by 8m−1 and require a nonzero remainder h. Then w>0 by ew=Z+h. This constrains a divisor of a square whose base at fixed t depends on the old small parameters H,m, not on n. It does *not* guarantee the divisor. Large t is allowed; taking all t and all factorizations r s=mn just tests the full Type II condition on the levels 4r−1, r|mn.

**A genuine changed A,e.** Take the mixed incidence of `notes/z89/OBSTRUCT.md` §§1–3, in notation m=ac, n=bd, H=ab (here a,b,c,d are seed letters only). At p=1724209 take (a,b,c,d)=(9,123,7,14), so m=63, n=1722, H=1107. All four original tests at each of the levels 251,6887,391 miss. Doubling m and halving n gives e=503, t=3, K=−462 and h=396|K². In fact w=858, g=66. This gives (A,B,C,d)=(6,6533,13,11) and the triple (431178,1479371322,1610788807771). This is not the price of the original mixed incidence nor the known 179 or 2999 exits of that note. A star-zero prime, not asserted to lack short words.

**Universal input and adverse tests.** Every hard p gives m=1, n=(p+11)/12 odd, H=2. The unshifted refactor never pays: for r≤s, rs=n, h=(r−1)(s−1)+2. At r=1, h=2 and both factors odd. For r≥3, h>r²/2, but to check both orientations use h≡3−r mod s and h≡3−s mod r. If h|s² then h|(3−r)², impossible by size except r=3 where h=2s is even. For h|r², oddness gives h≥(r−1)²+2>r²/2, hence h=r², which would require r−1|1 by reducing modulo r−1. With a carry, however, for s=4t+3 we get h=2r−3t, w=3(t+1); it suffices that 0<h|(2r+3)² since h+w=2r+3. This works at 5569 with r=15,s=31, h=9 and (A,B,C,d)=(3,469,8,1).

Even with **arbitrary shifts** this universal product misses at 1201 (n=101). A harder failure: p=132409, mixed (a,b,c,d)=(5,7,17,14), m=85,n=98,H=35. All four original tests miss at 339,391,951; the entire Type II payment test misses for each of the 24 divisors r of mn=8330. This is a falsifier for product preservation on an arbitrary mixed seed, not for other seeds or conditional on joint failure. Compare the obstruction for the fixed (p+11)/12 progression in `LOWER_TAIL_ASTRA.md`; a fixed anchor alone was never a plausible forced source.

**Releasing the product at the adverse seed.** A separate trial at m odd, n even: move m down by one, take r the full power of 2 in (m−1)n, and take w=(m−1)n/r+n/2. Test h=(2r−3)n−w+H+m−r, obtained by substituting P=4mn−m−n−H into ew−Z. At the 132409 seed this gives r=8 (not a divisor of 8330), e=31, w=1078, h=308|w² and (A,B,C,d)=(2,215,7,77). This is an example of a changed-cost rescue chosen on the source letters, not a forcing law; in particular this dyadic trial still retains a prime of mn.

Replay (EVIDENCE, exact Python, single lane): `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z104_splice_carry.py)`. Trial division, exact fractions, and opposite divisor residues on Z,pZ,pr,(pe+1)/4 for each mixed level as in z89 §1. At all product divisors the first of those tests is exhaustive for Type II by §1 here.

## 10. R2a — the loss persists even with all nonlinear corrections at the universal product

**Theorem (rel. BV, the classical linear and semilinear sieves and the vector-presieve and switched summation of `notes/z82/GAP11_JLL.md` §4.1 Thm 3a, including its z81 inputs).** For all large X there are ≫X/(log X)^{5/2} primes p≡1 mod 2520 in (X,2X] for which **every** Type II payment at 4r−1 requires r>1 and gcd(r,N)=1, where N=(p+11)/12. Thus not even one prime of the old product can survive on r, regardless of the other factors added or the height of the allowed carry. This is not a Dickson hypothesis, or a claim that the primes have no Type I or other Type II exit. We give the changes to the cited proof in detail because replacing a half-dimensional direction by a full-dimensional one matters here.

**Large-divisor restriction, even after changing the product.** For |j|≤J, 1≤J≤X, consider gcd(r,N+j)≥R≥1. Except for O((2J+1) X^{1+o(1)}/R) inputs p in the interval, *every* Type II payment at such a level, in §6 notation A≤B, must satisfy

    d A(A+C)=3(j+1).                                            (11)

Indeed P=3N−3; reducing Z=P+r=dAB and B=C(4r−1)−A modulo G=gcd(r,N+j) gives G|dA(A+C)−3(j+1). We have B≥(4r−1)C/2≥rC, so dAC≤X/R by §1. Except at (11) each triple d,A,C gives only X^{o(1)} possible G per j by the divisor bound. For each G the **entire** set of multiples r≤X/(dAC) has size at most X/(G dAC), with no rounding loss. Each determines B and then p. Sum 1/(dAC) over the positive triples up to product X/R to get O(log³(2X)). This uses all orientations and does not assume h is least or any particular carry. For j=0 the identity requires A=d=1 and C=2; then B=8r−3 and p=28r−11, impossible at p≡1 mod 7. In particular with R=X^.001 even polynomially many small changes J=X^.0002 have negligible exceptional set, but the resonances and *smaller* r must not be discarded. At any hit with (11), N+j=r(4dAC−1)/3 by substitution.

**Small-divisor suppression for j=0.** We force N rough alongside a full failure at r=1. Put L=log X, a=.445, b=.001, x₃=(p+3)/4. On the fixed progression x₃≡1 mod 630, N≡1 mod 210. Sift the primes p in the progression against inert primes of x₃ (ℓ≡2 mod 3) below X^a and **all** primes of N below X^b. For ℓ>7 put i=[ℓ≡2 mod 3], f=[ℓ≠11]. The two roots on p are distinct where both occur; the N root at 11 is impossible. Normalize by

    U=V X/(576 √a b L^{5/2}),
    V=lim_{z→∞} (log z)^{3/2} ∏_{7<ℓ<z} (1−(i+f)/(ℓ−1)).

Use the lower vector bound of Thm 3a with levels s=(.499−4b)/a and 4; the latter direction now uses the **linear** functions. Exactly as there, presieve jointly to exp(O(L^{1/3})) with level exp(O(L^{2/3})); independence in the outer main sums costs only a log power times the tail sum of ℓ^{-2}. BV handles root assignments up to X^{.499+o(1)} with the fixed modulus 2520, as in that proof. Fixed-class Mertens gives U for the product density including the prime base. Writing D=2√(exp(γ)/π), the lower factor in units U is at least

    f_half(s) − (D/√s)(F_lin(4)−f_lin(4)) − o(1) > .30,
    f_half(s)=D asinh(√(s−1))/√s.

Indeed 1<s<2, F_half(s)=D/√s, f_lin(4)=exp(γ)log(3)/2>.97 and F_lin(4)=exp(γ)(1+∫₂³ log(t−1)dt/t)/2<1.061 by bounding log(t−1)≤t−2. Here the two-component vector expression first keeps the same upper factor on both terms as in Thm 3a.

**Remove the remaining inert tail.** By parity on x₃ there are zero or two such primes, with repeated ones negligible (O(X^{1−a}+√X) by counting multiples). For x₃=m r₁r₂ with split m and inert r₁<r₂, put Y=X/(4mr₁). Then r₂ prime in a complete dyad with endpoints Y+O(1),2Y+O(1) suffices for the upper count, and r₂ is in a single reduced class mod 630. As in Thm 3a we only need m r₁²≤(2X+3)/4, hence Y≫X^a. Sift r₂ against the primality root of 4mr₁r₂−3 up to Y^{δ/2}, δ=.499−4b/a, and the roughness root of N=(mr₁r₂+2)/3 up to X^b. At ℓ∤210mr₁ these are two distinct units except for coincidence at 11, counted just once; at ℓ|mr₁ neither occurs. Levels 2 and 4 now give upper factors exp(γ), F_lin(4), with product of levels ≤Y^{.499+o(1)}. Thus the same BV argument on the switched prime (fixed modulus 630) applies. The progression factor Y/(144 log Y) replaces Y/(48 log Y), in step with 576 in place of 192 above.

For explicit normalization the switched product is bounded by

    (1+o(1)) V′ w(mr₁)/(log(Y^{δ/2}) bL),
    V′=lim (log z)² ∏_{7<ℓ<z} (1−(1+f)/(ℓ−1)),
    w(l)=∏_{ℓ|l, ℓ>7}(1−(1+f)/(ℓ−1))^{-1}.

The split-m harmonic measure at v=log m/L is C_m √L d√v/Γ(3/2), in the weak limit of the weighted sum w(m)/m with the same omissions as Thm 3a. Its Euler constant satisfies C_m V′/V=exp(−γ/2) as there: at inert primes the ratio of local factors is 1, at split primes the ratio times 1+w(ℓ)/(ℓ−1) equals 1, so changing the second direction does not affect the identity. Use w(r₁)=1+o(1), the inert measure dt/(2t), t=log r₁/L. Hence in units U the switched upper cost is

    (D √a F_lin(4)/δ) J₂(a)+o(1) < .24,
    J₂(a)=∫_a^{1/2} dt/t ∫₀^{1−2t} d√v /(1−t−v)² < .101405

with the last bound from Thm 3a at the identical a. This proves positive remaining mass. Now all factors of x₃ are 1 mod 3, so opposite divisors at r=1 are impossible. Any nontrivial gcd with N is ≥X^.001 and the large-divisor exception at j=0 is o(U). This proves the theorem without JLL or a distribution theorem for primes conditioned on the first failure.

**R2a assessment and screens.** The carry in §9 selects before generation: h|w² gives a new pair of actual divisibilities, not just the right sign or small height. I do not have a contradiction from absence of all short negative words and full Type II. §10 is a genuine restriction for **one** forced product on primes not assumed to be failures; it does not disprove conditional rescue from every mixed seed under those absences. A next pivot would have to release the prime support itself. One discriminating test beyond the dyadic example is to start at (85,98,35) and force a new split with **r coprime to 8330** and A,C≥2, without simply inspecting all windows. A universal-product pivot must survive analogous coprimality at arbitrarily large prime inputs. No density statement supplies such a split at a given prime.

|Screen|R2a|
|---|---|
|F1 odd squares|At an exact hit the §1 character argument (Jacobi for unit factors) excludes odd squares; §10 counts primes only.|
|F2 numerator eight|The price e=4r−1 uses four; e=503 at 1724209 has d=11 odd. No C-even or 8-criterion.|
|F3 composite zeros|No assertion of Type II on composites; §10 uses primality in the sieve.|
|F4 restricted zeros|Both 5569 and 1724209 are star zeros; the new payments have A,C≥2.|

B1–6: the input product moves with p and its actual factors enter. No cancellation/control of a signed mass or transparent coset is used. The required tie after a carry is h|w², not a local condition; §10 averages over p only for a scoped obstruction, not to infer pointwise supply.
