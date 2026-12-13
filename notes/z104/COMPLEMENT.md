## §0
Result: A difference of two products paying an auxiliary determinant can be converted to an integral triple by splitting both coefficients across the summands; the exact last test on the leftover factors is two independent square divisibilities. Fully crossed solutions with independently prescribed payments on the two sides can coexist in any reduced hard progression; §6 normalizes the arbitrary common-divisor extension and gives a hard-prime miss at 5569. Label: PROVED (elementary; §4 also relative to Dirichlet, Type II dictionary as in `notes/z84/GEOM_LATTICE.md` §2); EVIDENCE (finite tests)
Scope: Sufficient construction at fixed input, not a proof of supply at every prime, not an implication from Chen or Goldbach.
Review: none
Triage: METHOD-CX
STATUS delta: none

## 1. Why move both coefficient factors?

Fix p in a Mordell class, prime. Asking for an even N near p to be a prime plus a P₂ does not say where the factors of one summand lie relative to those of the other (`notes/z99/LIT_UPDATE.md` §3, context only). Even the switching in `Z56_K4CHEN.md` §2 or `POINTWISE_WINDOW2.md` §1 and `POINTWISE_WINDOW3.md` §§0–1 concerns varying inputs and configurations, not the relation here. I tried replacing the shape restriction altogether by a cross relation on the actual summands. In contrast to `notes/z100/UNFOLD.md` §7, these are **not** the two same-index ET numbers, and no implication from such a cross is used.

Take positive a,b,c,d, with t=ab−cd>0 and require

    m=(a+c)/t, n=(b+d)/t integral.

Then an−md=bm−nc=1, so (m,n)=1. The first target p=3ab+cd gives

    (4md+3)(4nc+3)=4mn p−3.

This gets the wrong constant for the Type II product 4ef²p+1. In general p=A cd−B ab with A−B=4 gives

    (4md−B)(4nc−B)=4mn p+AB,
    t(4md−B)=p+4ad,  t(4nc−B)=p+4bc.                     (1)

Thus try **positive** B, and absorb AB out of the product. This leaves an additive representation of a prescribed target, with positive coefficients on opposite sides. The split in (1) is related to but not that in `notes/z94/SIMULTANEOUS.md` §§1,5: the split here is on *both coefficients*, not a shared shell modulus. No solution donor at a different input (`notes/z91/AMPLIFY.md` §1, `notes/z96/CONV.md` §§2,5) is assumed.

## 2. A crossed construction

Take positive odd F,C,G,D, FC−GD=4, and set A=FC, B=GD. Suppose

    m=CG u, n=FD v,      F=D+4r, G=C+4s.                (2)

Then rC−sD=1. Write

    X=(4md−B)/(FG), Y=(4nc−B)/(CD).

These are positive integers: 4md−B=4an−A is divisible by G and F separately, which are coprime; similarly for Y. Use (1) for positivity. We have

    XY=4uv p+1,  X=4x−1, Y=4y−1,
    F x=C u d+r,   G x=D v a+s.                       (3)

Indeed F X=4Cud−D, G X=4Dva−C and F,G are odd. Thus X is −1 mod 4, hence so is Y. There is a **necessary and sufficient** condition for this exact pair X,Y to give the two factors 4ef i−1,4ef j−1 in Type II, ef²=uv:

    u | r²   and   v | s².                              (4)

Proof. F is prime to u, G prime to v by (m,n)=1. Hence (4) iff uv divides x² by (3). For q=gcd(x,uv), this is equivalent to uv dividing q². Then q|y by (3) and

    f=uv/q,  e=q²/(uv),  i=x/q,  j=y/q

are positive integers with 4efij=pf+i+j, by expansion of XY. The actual denominators are eij, pqi, pqj. Conversely any admitted factorization has ef|x and ef²=uv, so uv|x². No need for large-prime distribution or an inference from parities to a class once (2),(4) are in hand. If uv is squarefree then q=uv and the output is confined to (★); the square allowance in (4) matters.

**Forcing direction.** Generate (2),(4) *before* looking at the summands: choose positive r,s,C,D with rC−sD=1, C,D odd; take u|r², v|s² and require (m,n)=1. This is the nondegenerate orientation. Both negative r,s give the same search after swapping a,b and c,d, m,n, F,C and G,D. Let a₀ be the least positive inverse of n mod m, d₀=(a₀n−1)/m, b₀=n−d₀, c₀=m−a₀. Here m,n≥5. All admissible differences at this choice are obtained by taking h,l≥0,

    a=a₀+m h, d=d₀+n h, b=b₀+n l, c=c₀+m l,
    p=4(c₀+m l)(d₀+n h)−B(1+h+l).                     (5)

Indeed these are the two general positive solutions of the Bezout equations, and expansion gives ab−cd=1+h+l. So no congruence or factorization of the last line automatically follows from Chen supply. The tied test remaining is *exactly* landing on p, not just achieving the correct sign of (1). With h fixed, the slope in l is 4md−B=FG X.

**Initial falsifier.** `scripts/z104_complement.py` with r,s≤12, C,D≤61 and h,l≤6 hits no (★)-zero prime from the screen, but does hit 801 (a composite (★)-zero) with (F,C,G,D)=(9,1,5,1), (a,b,c,d)=(9,23,51,4), u=4,v=1, giving (229,1602,366858). This is only a box test.

## 3. Remove the cutoffs

Let T=max(m,n). At h=l=0, nc₀+md₀=mn−1. Hence

    c₀d₀=m d₀(1−d₀/n)−d₀/n > 4m/5−1,

using 1≤d₀≤n−1 and n≥5; likewise >4n/5−1. As B<√(ABuv)≤T, the base value p₀=4c₀d₀−B exceeds 2T−4. The two linear coefficients in (5) are positive: for example nc₀=mb₀−1≥m−1 and nc₀≥n. So the same bound holds for every h,l. This makes (5) falsifiable with no external height cutoff. In particular at fixed p it is **not** legitimate to invoke Dirichlet to supply auxiliary primes of unbounded height.

Replay: `ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z104_complement.py`. The second test `sweep` checks 27151 coefficient/leftover choices with T≤11966. It runs C,D odd through √11966, s in the class −1/D mod C with C(C+4s) in range, r=(1+sD)/C, then u,v bounded by m,n. For each target it suffices to run the smaller of h,l up to √((p−p₀)/(4mn)) and solve the remaining linear equation exactly. **No hit** at 409,577,3361,5569,9601,23929 in this nondegenerate construction. In particular 3361 is a hard prime, so the positive r,s proposal with (2),(4) cannot by itself work at every hard p. No test of arbitrary decompositions of 4/p. One Python engine, no independent check.

## 4. Can both sides actually be spent independently?

**Simultaneous construction, varying the output only in this section.** Take any finite list of quadruples of positive integers e₁,f₁,e₂,f₂ with gcd(e₁f₁,e₂f₂)=1 within each row. In any reduced progression of hard primes there are infinitely many primes p with **all** the following solutions, one per row:

* A and B both split nontrivially in (2), r,s positive, and each of F,C,G,D arbitrarily large (beyond any preassigned bound), pairwise coprime within and across rows;
* the prescribed u=e₁f₁², v=e₂f₂² are spent in (4), with actual e=e₁e₂ and f=f₁f₂, and i,j coprime, both beyond any preassigned bound. In particular the payments need not come from just one side.

This is about the extra crossing constraints. Prescribing e,f alone in Type II has a much easier direct progression construction by varying j in 4efij=pf+i+j. No improvement to an ES record is intended.

**Proof.** Maintain a reduced progression modulo M (start by including 840 and fixing a compatible hard class). For one row let W be the product of M and the old coefficient factors. Choose r a large multiple of e₁f₁ with gcd(r,u)=e₁f₁ and (r,v)=1, e.g. multiply e₁f₁ by a large prime outside uv. By CRT take large odd D such that D and F=D+4r are units at all primes of Wuvr. For each odd prime this forbids at most two classes.

Choose large odd C, s=(rC−1)/D, G=C+4s=(FC−4)/D as follows:

* At D impose rC≡1 mod D, then lift modulo D² to make G a unit at D. This is possible since F is a unit at D and replacing C by C+D increments G by F.
* At v impose rC≡1+D e₂f₂ modulo e₂f₂ rad(e₂f₂). Thus gcd(s,v)=e₂f₂; C,G are units at v, and if 2|v the required C is odd.
* At primes of F require C a unit. At remaining odd primes of W require C and G units, forbidding at most two residues. These requirements are compatible by the choice of D,F.

Now FC−GD=4, so every odd factor on the FC side is coprime to every factor on the GD side. The two within-side coprimalities were imposed explicitly. Also CG is prime to v and FD prime to u, proving (m,n)=1. This gives q=gcd(x,uv)=gcd(r,u)gcd(s,v)=e₁f₁e₂f₂ as claimed.

Choose h large, before l. Modulo each prime dividing F avoid a=0, and at each prime of G avoid d=0. Each forbids one residue since m is a unit at F and n at G. These conditions make p coprime to FG: modulo primes of F use p≡−Bab and bm−nc=1; modulo primes of G use p≡Acd and an−md=1. Finally require X coprime to M. Indeed X=X₀+4CDuv h with X₀ at h=0. It is already a unit at 2uv by (3), and at CD by F X=4Cud−D, G X=4Dva−C. Else avoid one class per prime of M, independently since (M,FG)=1. Choose h so large that i exceeds the bound and any previous i.

With h fixed, (5) as l varies is a reduced progression of slope FG X: coprimality at X follows from (3). Its modulus is prime to M. Intersect by CRT, keep the resulting reduced progression, and repeat. Dirichlet gives arbitrarily large primes in the final progression, so all l and j can be made large. A common prime of i,j would divide pf and be below p for p large since i is fixed. But a prime of f cannot divide i=x/q by q=gcd(x,uv), f=uv/q. This proves the assertion. Distinct fixed i can if necessary be chosen with distinct qi, so the smaller p-multiple denominators are distinct.

**Why not a fixed-input proof?** The last intersection *selects* p. For prescribed p the construction could still choose h to satisfy (5) modulo FG (indeed 4nc₀−B=CD Y₀ is a unit there: C Y₀≡−G mod F, D Y₀≡−F mod G). But then it needs X dividing 4uvp+1 with h in this class and l a nonnegative integer. The coefficient split pays the full residue requirement in (3) once (5) holds; it does not force the last equality at the given p. No standard Goldbach, Dickson or Chen implication claimed.

## 5. Screens and decision

| Test | Result |
|---|---|
| F1 odd squares | Impossible: X≡−1 mod 4ef and XY=1+4ef²p imply (−ep/X)=1 but (−e/X)=−1 by reciprocity (`GEOM_LATTICE` Thm 3); this contradicts square p. At a prime 1 mod 4 this identifies an actual negative symbol (X/p). |
| F2 numerator 8 | The use of FC−GD=4 and (4) enforces only 4q dividing X+1 and Y+1. For 1009 in the box X=11, q=1; no automatic extra 2. Thus not a numerator-uniform forcing law; in particular no implication for 8/131 or 8/241. The box misses all 12 R₈ screen inputs. |
| F3 composites | Of the 285 (★)-zero composites the box pays 801,70665,171865,788865. Only sufficiency is used. |
| F4 primes | The box misses the 14 (★) and 38 restricted zeros and 193,2521,3361,66529,5101441. §3 strengthens selected misses to full nondegenerate misses. |

Box = `pressure(12,61,6)` in the replay above; inputs from `data/z58/screens/`. B1–6: unbounded coefficients in §4 can coexist even at primes mimicking squares modulo a prescribed M, but this uses no transparent coset cover, no pooling or reflection, no asymptotic main term, and gives no B2 recovery at prescribed p. This includes no special rescue for near-squares. The exact bridge would require an actual (5) or alternative positive triple for **each** hard prime not otherwise settled; scaling and the standard reduction would then give ordinary ES. §6 tests the immediate pivot of releasing the common divisor.

## 6. Can one choose *any* common divisor and then reallocate?

**Normalization (elementary).** Keep A=B+4, B positive odd, p=Acd−Bab prime ≥5. Instead of t|a+c,b+d allow any common g with

    a+c=mg, b+d=ng, ab−cd=Hg, H>0.

Then an−md=bm−nc=H and

    (4md−BH)(4nc−BH)=4mnp+ABH².

Allow arbitrary positive divisors of the two factors, with product ABH², by which to divide them, asking that the two quotients be 4ef i−1 and 4ef j−1 with ef²=mn/(ABH²). This is a fixed product normalization, **not** arbitrary refactorization of the quotient product. Then H divides both m and n.

Indeed remove gcd(m,n) from m,n,H and multiply g accordingly; the new m,n are coprime, and integrality ABH²|mn persists. If ℓ^w exactly divides H with w≥1, say ℓ^{2w}|m, then ℓ^w divides both a and c by the two determinant equations, so ℓ^w|p. Thus either H=1 or H=p. In the latter case exchange a,b and c,d if needed, so a=p a′, c=p c′. Then

    4c′d=Bg+1, 4a′b=Ag+1.

Consequently m=p(a′+c′)/g≤p(B+3)/2 and n=(b+d)/g≤(B+3)/2. This contradicts mn≥ABp² since (B+3)²<4pB(B+4). This proves the assertion. Returning to the original factors, each is H times its reduced version. If H has common factors with the desired quotients one must still check allocation, not silently cancel H in a prescribed split.

For **H=1** the allocation is forced. By AB|mn, (A,B)=(m,n)=1, split A=FC and B=GD with CG|m and FD|n (each prime power of AB goes to its unique side). Then FG must be taken from 4md−B and CD from 4nc−B: e.g. every prime of G divides m and B so is absent from 4nc−B=4bm−A, and similarly for the other three. To give −1 mod 4 the quotients require F≡D and G≡C mod 4 by (3)'s undivided identities. Therefore (2)–(4) are necessary here. If s=0 then r=C=G=1, F=D+4 and u=m=1. Hence d=an−1, t=a+c and p=4v(Da)(Fc)−Da−Fc is on (★). The case r=0 is equivalent by exchange. For nonzero r,s their signs must agree and swapping sends (r,s) to (−s,−r). Thus at the hard prime 5569 (529 mod 840), an (★)-zero in the supplied screen, the §3 result excludes every such H=1 allocation.

**Unrestricted H check at 5569 (EVIDENCE, exact single engine).** Common scaling could allow a *different* allocation: inflating m,n,H requires H|t, and can transfer divisors between the two reduced factors. So the preceding H=1 miss by itself is not enough. Instead `any_transfer` even drops the allocation test initially and asks if the reduced m,n admit the correct product **at all**.

1. Enumerate the possible E=ef² from actual Type II pairs. In 4efij=pf+i+j put x=eij, k=4x−p. Then k≤i+j≤x+1, so k≤(p+4)/3, k≡3 mod 4. In particular x<p. A common factor γ=gcd(i,j) divides f, so replacing (i,j,e,f) by (i/γ,j/γ,eγ²,f/γ) preserves E and both factors. Run coprime ij|x with k|i+j. At 5569 there are 20 ordered pairs with E in {4,24,25,40,50,64,150,648,1025,1224}.
2. Normalize m,n as above, so mn=E B(B+4), and exchange to m≤n since all ordered pairs are allowed. If m=1, then d=an−1, t=a+c, p=4E(Ba)(Ac)−Ac−Ba, impossible by (★). Otherwise m,n≥2. The same inverse parameterization (5) holds independent of any coefficient splitting. With 2 instead of 5 as the minimum, c₀d₀>T/2−1 for T=max(m,n), by the argument of §3. Since B<T and both slopes are positive, T<p+4.
3. For each E the engine loops all odd B with E B(B+4)≤(p+4)², then all coprime factor pairs in that range, h through (p−p₀)/(4nc₀−B), and solves linearly for l. **Zero** choices even before testing the allocation (`raw=0`). Thus this specific target fails also with arbitrary common scaling, even if the remaining product after division were freely refactored. This is not a failure of ordinary ES.

**Decision.** Retire the unit determinant with gap four as a universal route. A different next test would allow A−B=4K and K>1 coprime to p; the payment becomes ABH²|Kmn. Check whether K can support prime powers of H not dividing both m,n while still paying 5569, rather than doing more searches on (5).
