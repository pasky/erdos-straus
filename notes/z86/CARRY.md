## §0
Result: The §3 prime pattern forces height ≫√p (I) or ≫p^{1/3} (II, extra prime condition for all anchors) from **every** p+2 pair; changing anchors admits a common square lift and simultaneous digit exclusions, not a proof of supply.            Label: PROVED (elementary per input; rel. FHRSS for §2); CONDITIONAL on Dickson only for infinitely many in §3; CERTIFIED examples §§4,6–7
Scope: The lower bounds are for the specified two-product comparison, including rational payment and both orders of II, not for ES window sizes. The changed-anchor results concern Type I. No proof or disproof of ES.
Review: cross-model (`data/z86/xreview/REVIEW_CARRY_OPUS.md`; §3 Type II correction rechecked in `data/z86/xreview/REVIEW_CARRY_FIX_OPUS.md`)
Triage: BARRIER-SCOPED
STATUS delta: none

# Moving away from the neutral factorizations

## 1. Both prices and both motions

Fix a Mordell-class prime p; χ_p denotes the Legendre symbol, and a negative integer **in the character sense** has χ_p=−1. A divisor k of p+2 that is 7 mod 8 works immediately: x=(p+k)/4 is even, so p and 2 are opposite divisors of px modulo k. Otherwise **all** divisors of p+2 are 1 or 3 mod 8: 3 divides p+2, and multiplying any prime 5 mod 8 by 3 would give 7 (`Z68_U7O.md` §4). Take any ordered AB=p+2, including 1.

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

Then all successes in §1 are moving and **p≤1000 H² in I, p≤1000 H³ in II** at every ordered factorization AB=p+2, **except** that the II bound excludes `(B,w,m)=(3,2,1)`. To remove the exception it suffices that `8p+1` not split into two factors 7 mod 8; in particular one can assume additionally that `(8p+1)/9` is prime. Infinitely many such p are available **conditionally on Dickson**: at p=2520t+1 the six distinct affine forms including p are all 1 at t=0, so admissible. To ensure a known hit even in this conditional infinitude, impose additionally p≡1 mod 16 and p≡−4 mod 47. At 2 all six forms are odd, at 47 all are units, and at every other prime the old progression is unchanged locally. Now k=47 has 4|x and k|p+4, giving payment 4.

> **Correction (z86 Opus review):** The four auxiliary primes alone do not suffice for the all-anchor II bound. At p=24685201, u=632954, c=5, w=2, m=1, the anchor `(q,3)` gives slope 3/2, H=3; see `data/z86/xreview/REVIEW_CARRY_OPUS.md` §2 for the certificate and the source of the repair. The inference from `d | ((B+1)L+2s)²` was invalid.

**Proof.** Here A or B is 1 or 3 and the other is ≥p/3. The q factor is 1 mod 8. At k=3 all divisors of px are 1 mod 3. Also k=A is impossible: q is 1 mod 4, and k=p+2 gives prime x=(p+1)/2, where the residues of 1,x,p,px are 1,−1/2,−2,1 modulo p+2, with no opposites. Thus k≥7. In I, b=B is excluded as at the end of §2. For II we check b=B in the two cases below.

*B≤3, I.* Since `0<2j−(B+1)<2j`, (1) gives `|L|<2v+s/j≤7H/3`. By (2), `d≤4|L|+2s<34H/3`, so `|g|≤|d−2v|≤34H/3`. Now `k≤3H+|L|` and `A≤k+|g|H`, proving the bound.

*B≤3, II.* Here b=B would require b=3, w=u=m=1, p=3k−4, impossible mod 3. Write `G=|g|, W=4w`. By (1), G divides both `Wu²−2` and `Wum−(B+1)`, hence also `u(B+1)−2m` and `Φ=2Wm²−(B+1)²` (multiply the preceding linear expression by Wm). The first cannot vanish: since `(m,u)=1`, vanishing would give `u|2` and u=2 would give `m=B+1` even, leaving only u=1. If B=1 then m=1, `p+1=(4w−1)c`, impossible by `(p+1)/2` prime and 1 mod 4. If B=3 then m=2, `2p+1=(8w−1)c`, impossible by `2p+1` being 3 times a prime 1 mod 8. Thus `G≤6 max(u,m)`. Also Φ vanishes precisely in the excluded case, which gives `8p+1=(8u−1)(8c−1)`. If `(8p+1)/9` is prime it is 1 mod 8 and all divisors of `8p+1` are 1 or 3 mod 8, ruling this out.

Suppose Φ nonzero. We have `Wum≤GH+4`. When `u≤m`, this gives `Wu≤10H`, hence `G,|L|≤Wu²≤25H²`. When `u>m`, it gives `Wm≤8H`, hence `G≤|Φ|≤max(2Wm²,16)≤32H²`. Also `u/m≤(|Φ|H+4)/(Wm²)≤5H` and `|L|≤Wu²/G≤(u/m)(H+4/G)≤25H²`. Again `k≤3H+|L|`, `A≤k+GH`, proving the bound.

*A≤3, I.* Since b≤(p+1)/(k−1)≤(p+1)/6 we have |g|≥v(p−1)/(6H), so |L|≤v(b+7)/(3|g|)≤H. Thus b≤4H by (1), whence |g|≤v(b+7)/3≤4v H, proving the bound.

*A≤3, II.* Put W=4w and C=c−mA. If C=0, m=1 and c=A, so WA−1 divides p+A. For A=1 this contradicts the p+1 factorization, for A=3 the p+3 factorization (WA−1 is odd and 2 mod 3). Write t=k−A>0. We have

    mt=u+C,     A(B−h)+t=WuC+2.

Thus h=B is impossible: C<0 would give t<0, and C>0 would give t>u+C. With D=min(u,|C|), E=max(u,|C|), the integer |g| divides WD²−2 since it divides both t and Wu²−2. Also |g|≤t≤2E/m. Hence

    WDE ≤ 2|g(As+r)| ≤ 8|g| H,    E≤8DH,    WDm≤16H.

Finally p≤Wu c≤WDE(1+3m/D)≤8H(WD²+3WDm)≤896H³, using W≥4. This proof allows switching the two paid factors even when the new price greatly exceeds p. ∎

## 4. Checks

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z86_carry.py`

CERTIFIED by one same-lane Python enumeration (no independent engine): the four prime hypotheses by trial division also at 471241, 2031121 and the z85 `DESCENT` adversary 322030801. At 266401 (121 mod 840) all windows in §1 give 77 reduced I pairs and 62 **ordered** II pairs in total. Over all anchors the minimal H are 1941 (k=183,d=47,v=1,A=3) and 2959 (k=31,u=8,c=23,A=88801) respectively. The replay cross-multiplies every triple.

## 5. Change the anchor: joint square lifting (PROVED)

Leave AB altogether. The starting congruences are related to the negative-word height in z86 WILD §1 and `Z68_U7F.md` Lemma 1. We do **not** shorten a word or assume the height divides a multiplier. Take any M coprime to p and **any positive lifts** a,b of −p,−1/p mod 4M. Write

    X=(p+a)/4=MR,    Y=(bp+1)/4=MS,   D=(ab−1)/4=MC.

These are exact simultaneous products with S=bR−C, aS=R+pC. A switch of a by 4Mi and b by 4Mj changes R,S by i,pj and changes C by bi+aj+4Mij. Both the separation and the paid factor vary. The following tests are equivalent:

1. D|X²;
2. C|MR²;
3. C|MS²;
4. with g=gcd(R,S), C/g divides Mg.

Indeed (b,C)=1 and g=gcd(R,C)=gcd(S,C). Cancel g and use (C/g,R/g)=1. Thus the anchor can be enlarged to **N=gcd(X,Y)=Mg**, at which the whole remaining defect divides N. Tests using just C|R or even C|X miss legitimate lifts. With E=X²/D the decoded triple is

    X,    y=bE−X,    z=p(bX−D).

Here 4(bX−D)=bp+1, Xy=E(bX−D), and 4Xy−p(X+y)=E. Thus positivity and the integer third payment are exact. Conversely on a Type I solution take the two p-free coordinates X,y. With a=4X−p and E=4Xy−p(X+y)>0 one has E|Xy since E|pXy and p∤E. Hence b=(X+y)/E is integral (E|p(X+y)), and D=(ab−1)/4=X²/E is integral: indeed E|X(X+y) and E|Xy. This gives a lift at N. No bounded digit-sum or denominator hypothesis enters. This is the Type I parametrization (`notes/z84/GEOM_LATTICE.md` Thm 1 (I.b)) in a symmetric normalization, not a new equivalence to ES via Type I alone.

**What survives a prescribed prime seed f?** Allow all M divisible by f, and arbitrary a,b. The test is exact for Type I with **f|Y**: necessity is immediate. For sufficiency write D=T v², X=T v w, (v,w)=1, by reducing X/D=w/v and using D|X². Then Y=bX−D=T v(bw−v), y=T w(bw−v). Reversing X,y keeps b and replaces v by bw−v. For a **prime** f|Y one orientation has f|T v, hence f|N. For composite f this argument would require a single orientation in which f|N, not merely f|Y. This shows exactly where the free multiples end: at q the least nonresidue (not the q of §3) one must still force an actual Type I modulus b with b≡−1/p mod q. The normalized level T need not equal q (compare `notes/z84/GEOM_LATTICE.md` §2). The converse formula also gives a way to test this without bounding the larger coordinate: the smaller of X,y is at most 2p/3 because the third denominator is a multiple of p, and for each candidate smaller X one need only try D|X².

**One-step carry.** Write C=d e, d|M, (e,M)=1. Suppose e=2 or 3 and χ_p(Md)=−1. Then this row pays. Indeed (Md/a)=χ_p(Md) by reciprocity applied to M|X (for 2 use 2|X ⇒ a≡7 mod 8). Since (D/a)=−1 we have (e/a)=1. For e=2 this forces a≡7 mod 8, hence R even. For e=3 it forces a≡−1 mod 3, hence 3|R. In either case C|MR². In particular at **any** negative M, C≤3 pays (if C=2 or 3 divides M there is nothing to check). This uniform threshold is sharp for that pair: at 9601, M=13, (a,b,C,R)=(19,11,4,185). On the other hand C=4 with R even already pays: at 2031121, M=17, (a,b,C,R)=(39,7,4,29870); even C|X is false.

## 6. Pressure tests of the lift

At 471241 the natural rule starting from the least nonresidue and replacing M by C for the least a,b misses forever, even testing **both** squares of §5:

    19 → 29 → 41 → 11 → 42 → 166 → 98 → 47 → 73 → 14 → 54 → 47.

The multiple M=19·13 instead gives (a,b,C)=(35,367,13). At 3361 the multiple 11·15 gives (599,119,108), R=6 and C∤X, but 108|165·6². At **26041, 1672609** even **every** multiple M of q=13,37 respectively below p misses if both residues must be least. Unrestricted lifts work:

|p|M|a|b|C|T=M/C|
|---|---:|---:|---:|---:|---:|
|26041|2171|11|10263|13|167|
|1672609|49153797|194942579|2351|2331|21087|

In the first row b is not reduced, in the second M>p. Neither row needs T=q. The finite negative checks do not exclude least residues at larger M. These are solutions at the original integers, not character-only tests.

## 7. Simultaneous unpaid digits (PROVED criterion)

A way to turn failures at **different** lifts into a contradiction without knowing all digits of p is to hide a squarefree odd L, (L,p)=1. Use anchors M prime to L. For d|M and 1<e|L² take **every** factor pair

    ab=4Mde+1,   a≡−p mod 4M.                                (3)

The b congruence follows. This can be done without p mod L. In a search also allowing e=1 discard that case after paying it immediately. Put l=rad(e). This pair pays **iff**

    p≡−a mod l.                                               (4)

Indeed C=de and C|MR² iff l|R. It is the square in the lift that allows two copies of each hidden prime. A hypothetical failure therefore deletes that entire set of tuples of digits. If the surviving set, intersected with the known signs of p at the hidden primes, is empty, the union forces ES, although the winning anchor depends on those digits. This is a joint exclusion, not multiplication of independent probabilities. For e a single prime ℓ, the deleted digit has Legendre symbol (−a/ℓ)=−χ_p(Md) by the same argument as the one-step carry. More generally every tuple deleted inside an assigned sign cell satisfies

    χ_p(Md) ∏_{ℓ|e} (z_ℓ/ℓ)^{v_ℓ(e)} = −1,

where z_ℓ is the hidden residue. Indeed (e/a) is that product by reciprocity and (4); (Md/a)=χ_p(Md). Thus with all hidden signs positive the new anchor has M≥q: **Md must be negative**, not necessarily M itself. This is a genuine obstruction to filling the cell from small positive primes. For comparison with the opposite-sign blocks U,V of WILD §2, if they are coprime one can set M=UV and d=1. The sign condition then holds, but (3) asks for 4UVe+1 to split in the prescribed classes, whereas CRT on the glued slopes only determines a modulo U and V. Even if a lies in range, the b congruence does not give the integer equality in (3).

**Completeness in this scope.** At the actual p the unbounded search (3)–(4) is exact for solutions in §5 for which D meets L and v_ℓ(D)≤2 for each ℓ|L, in at least one orientation. In fact remove all L-parts from N=gcd(X,Y) to form M. Then M|D and outside L one has D|N² by §5, giving D=Mde as required. Conversely the displayed factorization ensures the valuation condition. This also exposes the unresolved tie: the condition p≡−a mod 4M is on an actual divisor of 4Mde+1. A Type I failure at the true input would leave its digits in the intersection for every L. We have no proof of emptiness for some L at arbitrary p. In particular (3) with L fixed and M bounded is still a finite congruence menu, and the `notes/z86/WILD.md` §4B fixed-q obstruction (conditional on Dickson with its stated inputs) applies to retaining a p-free polynomial denominator from bounded lifts at fixed q in its range, not to arbitrary p-multiples. Neither HJ length control nor a claim of equidistribution of the remaining factors is used.

**Examples.** Hide both 5 and 7: at hard inputs the possible p mod 35 are {1,4,9,11,16,29}. At 471241, already off these primes the three rows (M,a,b,d,e)=(23,167,27,1,49), (41,423,19,1,49), (146,47,87,1,7) hit all six possibilities. At 266401, through M=228, the joint rows cover all six, but allowing only prime support of e covers five, and allowing only squarefree e (including 35) also covers five. A necessary mixed correction in this search is seen at digit 1 with (187,10359,139,11,175). Here only d=11 is spent from M, and 5·7² is charged using just 5·7 in R. The check is before revealing the actual digits, not a claim that the actual input needs this particular row. At 2031121, 322030801 and 3153419441929 the six digits are covered through M=148,319,3879 respectively. None of these bounds is extrapolated.

**Replay §§5–7 (CERTIFIED finite scope, one same-lane Python engine).**

    ulimit -v 1000000
    timeout 60 uv run --offline --no-project python -B scripts/z86_carry_lift.py

The factor-pair check scans through the integer square root of the product along **both** residue classes, retaining both orientations even if the classes agree. The two restricted counts at 266401 are through the first M where the unrestricted cover is complete, not through the whole cap. Each covered digit is replayed by integer cross-multiplication on a corresponding CRT representative. The <p multiple tests use least residues only. For the panels the cap is M=256, e>1 and L=35, testing only the six hidden digits even for inputs outside the hard classes.

> **Erratum (z88):** In F1, “all divisors of px” means only `d` and `pd` with `d|x`, treating the square input p as indivisible. The unrestricted statement is false: `p=83²`, `x=42²`, `k=167` give opposite divisors 1 and 166 of px by splitting p. See `notes/z88/OVERLAP.md` F1. No prime-input result is affected.

|Screen|Both rounds|
|---|---|
|F1 odd squares|No positivity inference from counting. At a coprime square window all divisors of px have positive Jacobi sign mod k by reciprocity (`notes/z85/FACTORS.md` §2), hence no opposites. Also D|X² would imply (D/a)=+1 by reciprocity, contradicting (D/a)=−1 since ab=4D+1. In the nine odd-square controls of the script no digit is deleted (each mask would permit an odd-square CRT representative).|
|F2 numerator 8|k=23 with p≡1 mod 8 still gives integral (p+23)/8; §2 is restricted to that progression. The 2-price branch needs x even, which may be lost by halving; no claim on 8 at 11,17,131,241 or R₈. E.g. the 3361 output starts at X=990 with y=5555 odd. The §7 panel covers all six digits at 10 of 12 R₈ zeros in `data/z58/screens`, not a C-even claim.|
|F3 composites|R1 uses prime hypotheses. §7 covers the six **unit square** digits at 132 of 285 composite controls, including artificial digits at 105 and 4545, neither of whose true digits is among the six. Never a strict Type II assertion.|
|F4 restricted zeros|Neither type is restricted to (★); the four adversaries are examples, not a threshold extrapolation. §7 covers all six at 6/14 (★) and 28/38 restricted 𝔊* prime zeros. No claim beyond the cap on those not covered.|

**Scope.** No pooling of private primes, signed transport, coset or average-to-pointwise inference. The size bound concerns the comparison with p+2 (B1, near-square item 16), not all possible constructions: a moving window, even one close to the anchor, need not have low reduced slope. B2 remains open at an arbitrary prime.
