## §0
Result: There are soluble hard inputs on which **every** successful deformation of **any** factor pair of p+2 into the paid products below has reduced slope height ≫√p (I) or ≫p^{1/3} (II), irrespective of separation.            Label: PROVED (elementary per input; rel. FHRSS for §2); CONDITIONAL on Dickson only for infinitely many in §3; CERTIFIED examples §4
Scope: Applies to the specified two-product comparison including rational payment and both orders of II. Not a lower bound on ES window sizes; not an obstruction to changing the anchor itself. No proof or disproof of ES.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# Moving away from the neutral factorizations

## 1. Both prices and both motions

Fix a Mordell-class prime p. A divisor k of p+2 that is 7 mod 8 works immediately: x=(p+k)/4 is even, so p and 2 are opposite divisors of px modulo k. Otherwise **all** divisors of p+2 are 1 or 3 mod 8: 3 divides p+2, and multiplying any prime 5 mod 8 by 3 would give 7 (`Z68_U7O.md` §4). Take any ordered AB=p+2, including 1.

Allow all windows p/4<x≤3p/4, k=4x−p. Use the complete opposite-divisor test (`notes/z84/SUMPROD_EXPAND.md` Lemmas 1–2): after cancelling a common divisor, either

* I: dv|x, (d,v)=1, k|pv+d; or
* II: uc|x, (u,c)=1, k|u+c. Use **either** order.

Indeed one may start at the least denominator and reduce the final two fractions, or conversely use any two divisors P,Q of px with P+Q=lk to take x, lpx/P, lpx/Q. Turn both tests into products kb=p+d/v with h=vb:

* I: set b=(p+d/v)/k. Then j=(h+v)/d is integral: jk=4v²(x/(dv))+1 and (k,d)=1. In particular j≡3 mod 4.
* II: set w=x/(uc), m=(u+c)/k, v=1, d=4wu², h=b=4wum−1. Then j=(h+1)/d=m/u and d|(h+1)². This is the usual Type II quadratic shift (cf. `notes/z84/GEOM_LATTICE.md` §2).

For k≠A and b≠B take the reduced signed slope r/s=(k−A)/(B−b) with s positive, height H=max(|r|,s). In particular even *arbitrarily separated* equal-sum neighbours as in `notes/z85/FACTORS.md` have H=1. Since (h,v)=1 write

    v | r,    k−A=gr/v,    h=vB−gs,    L=rB−s k=r b−sA,
    d=2v+gL,                 g(jL+s)=v(B+1−2j).                 (1)

These follow by subtraction. L≠0: payment 2 would require v=1,d=2 in I, hence k=7 mod 8, and is impossible in II. In I also B+1≠2j since B is 1 or 3 mod 8. This last use of **all factors** prevents a degeneracy below. No sign hypothesis on either change is needed.

## 2. Arbitrary hard p, Type I (PROVED)

The number of inputs p≤X with no 7 mod 8 divisor of p+2 admitting even one moving I pair of height ≤H≤X is ≪_ε X^{3/4+ε}H². If b≤X^{3/4}, enumerate r,v|r and h≤v X^{3/4}. The remaining choices are divisor bounded: d|h+v, g|d−2v, then L known and s|(r/v)h−L (nonzero by (1)). This determines A,B and p. Use Σ_{r≤H}Σ_{v|r}v≤H² for positive r. Otherwise k≪X^{1/4} since kb=p+(b+1)/j. Specify r,s,v|r,k and the smaller of A,B (≤√(X+2)). If A, then g known and

    d | 2v−g(r+sA),

by d=2v+g((r/v)h−sA) and h=jd−v. The constant cannot vanish as that would give 1=g(r/v)j. Thus d, then L and B, have only divisor-many choices. If B, L is known and

    d | (B+1)L+2s                                               (2)

since L(h+v)=v[(B+1)L+2s]−sd and (v,d)=1. The constant is nonzero as otherwise j=(B+1)/2. Thus d, then g and A, again have divisor-many choices. All integers factored have size X^{O(1)}.

**Actual soluble population (rel. FHRSS arXiv:2504.20289v1 Thm 1.1(2), preprint).** There are ≫X/log^{3/2} X such hard no-7 inputs up to X **with k=23 working at d=v=1**, without the low-height requirement. Repeat `notes/z84/NONCRT_POINTWISE.md`'s primitive norm argument with p=3(U²+8V²)−2 and progression 1 mod 35, −1 mod 23. The primitive form has discriminant −32 and leading coefficient 1; shift −2 coprime to multiplier 3, product even; modulus 35·23 coprime to 2·32·3 and both residue and residue plus 2 are units (`sources/sieve/2504.20289.txt` p.1). U is odd, p≡1 mod 24; every prime dividing the primitive norm splits for −2 and is 1 or 3 mod 8. The congruence at 23 gives the hit. Thus even with this very cheap successful **window**, after deleting o(X/log^{3/2} X) inputs no moving I pair has H≤p^{1/8−ε}, for fixed 0<ε<1/8. Every k≡7 mod 8 in I is moving here: k≠A, and b=B would imply v=1 and d=2+(k−A)B, impossible since 0<d≤(B+1)/3 and k−A is even nonzero.

## 3. Adversarial anchors, full boxes (PROVED per input)

Suppose p>100 and the following four numbers are prime:

    q=(p+2)/3,    (p+1)/2,    (2p+1)/3,    (p+3)/4.

Then all successes in §1 are moving and **p≤1000 H² in I, p≤1000 H³ in II**, at every ordered factorization AB=p+2. Infinitely many such p are available **conditionally on Dickson**: at p=840t+1 the five distinct affine forms including p are all 1 at t=0, so admissible. To ensure a known hit even in this conditional infinitude, impose additionally p≡1 mod 16 and p≡−4 mod 47. At 2 all five forms are odd, at 47 all are units, and at every other prime the old progression is unchanged locally. Now k=47 has 4|x and k|p+4, giving payment 4.

**Proof.** Here A or B is 1 or 3 and the other is ≥p/3. The q factor is 1 mod 8. At k=3 all divisors of px are 1 mod 3. Also k=A is impossible: q is 1 mod 4, and k=p+2 gives prime x=(p+1)/2, where the residues of 1,x,p,px are 1,−1/2,−2,1 modulo p+2, with no opposites. Thus k≥7. In I, b=B is excluded as at the end of §2. For II we check b=B in the two cases below.

*B≤3.* In II b=B would require b=3, w=u=m=1, p=3k−4, impossible mod 3. In II the right side of (2) cannot vanish either: that would give m/u=(B+1)/2 and hence u=1 since (m,u)=1. If B=1 then m=1, p+1=(4w−1)c, impossible by (p+1)/2 prime and 1 mod 4. If B=3 then m=2, 2p+1=(8w−1)c, impossible by 2p+1=3 times a prime 1 mod 8. Thus d divides the square of the nonzero right side of (2), since d|(h+1)². In I we have (2) itself. It follows that |g|,|L|≤8H in I or ≤36H² in II by (1). Now k≤3H+|L| and A≤k+|g|H, proving both bounds.

*A≤3, I.* Since b≤(p+1)/(k−1)≤(p+1)/6 we have |g|≥vp/(6H), so |L|≤v(b+7)/(3|g|)≤H. Thus b≤4H by (1), whence |g|≤v(b+7)/3≤4v H, proving the bound.

*A≤3, II.* Put W=4w and C=c−mA. If C=0, m=1 and c=A, so WA−1 divides p+A. For A=1 this contradicts the p+1 factorization, for A=3 the p+3 factorization (WA−1 is odd and 2 mod 3). Write t=k−A>0. We have

    mt=u+C,     A(B−h)+t=WuC+2.

Thus h=B is impossible: C<0 would give t<0, and C>0 would give t>u+C. With D=min(u,|C|), E=max(u,|C|), the integer |g| divides WD²−2 since it divides both t and Wu²−2. Also |g|≤t≤2E/m. Hence

    WDE ≤ 2|g(As+r)| ≤ 8|g| H,    E≤8DH,    WDm≤16H.

Finally p≤Wu c≤WDE(1+3m/D)≤8H(WD²+3WDm)≤896H³, using W≥4. This proof allows switching the two paid factors even when the new price greatly exceeds p. ∎

## 4. Checks

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z86_carry.py`

CERTIFIED by one same-lane Python enumeration (no independent engine): the four prime hypotheses by trial division also at 471241, 2031121 and the z85 `DESCENT` adversary 322030801. At 266401 (121 mod 840) all windows in §1 give 77 reduced I pairs and 62 **ordered** II pairs in total. Over all anchors the minimal H are 1941 (k=183,d=47,v=1,A=3) and 2959 (k=31,u=8,c=23,A=88801) respectively. The replay cross-multiplies every triple.

## 5. Changed anchors (R2 in progress)

For any M coprime to p take a,b positive representing −p,−1/p mod 4M. The products X=(p+a)/4=MR, Y=(bp+1)/4=MS are simultaneous; ab=4MC+1 and S=bR−C. If C|X then C|Y; splitting C into g=gcd(M,C) and l=C/g gives l|R,S, hence S/l≡−g mod b and g(S/l)|Y. More generally MC|X² suffices. Looking at larger multiples and both orientations, not just iterating C.

|Screen|R1|
|---|---|
|F1 odd squares|No positivity inference from counting. At a coprime square window all divisors of px have positive Jacobi sign mod k by reciprocity (`notes/z85/FACTORS.md` §2), hence no opposites.|
|F2 numerator 8|k=23 with p≡1 mod 8 still gives integral (p+23)/8; §2 is restricted to that progression. The 2-price branch needs x even, which may be lost by halving; no claim on 8 at 11,17,131,241 or R₈.|
|F3 composites|Prime hypotheses; not a claim at 4545, 105 or other composite zeros in `data/z58/screens`.|
|F4 restricted zeros|Neither type is restricted to (★); the four adversaries are examples, not a threshold extrapolation. R2 tests the panels.|

**Scope.** No pooling of private primes, signed transport, coset or average-to-pointwise inference. The size bound concerns the comparison with p+2 (B1, near-square item 16), not all possible constructions: a moving window, even one close to the anchor, need not have low reduced slope. B2 remains open at an arbitrary prime.
