## §0
Result: A difference of two products paying an auxiliary determinant can be converted to an integral triple by splitting both coefficients across the summands; the exact last test on the leftover factors is two independent square divisibilities. Fully crossed solutions with independently prescribed payments on the two sides can coexist in any reduced hard progression; §6 normalizes the arbitrary common-divisor extension and gives a hard-prime miss at 5569. Gap 8 finds the ordinary Type II (e,f)=(1,2) solution at 5569 by forward search, not a supply mechanism for all hard primes. §18 constructs central factors with an adaptive label and a growing part of the actual residue paid, not the whole residue. The separate complementary split pays 3361; §8's forced first roundings at large p can pay at most O(X^{3/4+o(1)}) primes ≤X. §10 forces a prime scale at every large hard p with a prescribed growing divisor of the Type I modulus paid. Separately §12 forces the remaining cofactor to be one split prime, not the required root there. §§14–15: even fully moving W gives a density-zero exact target for Q equal to the least nonresidue times a bounded multiplier; with Q polylogarithmic the prime-W release and simultaneous L,P primality are also density-zero. §15.1 gives a root-list entropy threshold even with specified input-dependent choices. §§19–21: two different late mixed-coefficient choices pay in one example; lines with power-many raw positions and a non-ratio central hit occur only on a thin set. Label: PROVED (elementary; §4 also relative to Dirichlet, §8 relative to Burgess and `notes/z96/CONV.md` (8.1), Type II dictionary as in `notes/z84/GEOM_LATTICE.md` §2); CERTIFIED (§6 gap-four miss at 5569, two independent engines); PROVED (rel. §§10,12 inputs including Dirichlet GRH, unrefereed, not formalized; §11 elementary given Q, exponent .008 unconditional by Burgess–Vinogradov; quarter exponent at every large hard p only rel. Dirichlet GRH here); PROVED (rel. Selberg 3/16, spherical spectral theory, reduction, Siegel–Walfisz and Brun–Titchmarsh for §§14–15); PROVED (§§17–21 algebra and wide-line bound elementary, §18 prime supply relative to Dirichlet GRH); EVIDENCE (other finite tests)
Scope: Sufficient construction at fixed input, not a proof of supply at every prime, not an implication from Chen or Goldbach.
Review: cross-model Opus §§1–6 at dd7b62d53 (`45c3bc9ae:data/z104/xreview/REVIEW_COMPLEMENT_OPUS.md`, optional clarity edits applied); Opus §§7–8 at f55a99f56 (`e9afaf547:data/z104/xreview/REVIEW_COMPLEMENT_R1B_OPUS.md`, three required scope fixes applied; §7 counts single engine); Opus §§9–12 at bfd511349 (`b761c0ce6:data/z104/xreview/REVIEW_COMPLEMENT_R1C_OPUS.md`, §12 typo corrected); Opus §§13–16 at 2f48e90ca (`f0a738223:data/z104/xreview/REVIEW_COMPLEMENT_R2_OPUS.md`, log-power and W range clarified); Opus §§17–18 at 5455c767f (`dcc687a28:data/z104/xreview/REVIEW_COMPLEMENT_R2B_OPUS.md`, including independent replay at 709024801); Opus §§19–21 at 1a9f47931 (`data/z104/xreview/REVIEW_COMPLEMENT_R2C_OPUS.md`, 32a0a1e44 with §21 log-power verification in addendum 9c00d52f1).
Triage: METHOD-CX (§§14–15,18,21 proposed BARRIER-SCOPED)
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

**Initial falsifier.** `scripts/z104_complement.py` with r,s≤12, C,D≤61 and h,l≤6 hits no (★)-zero prime from the screen, but does hit 801 (a composite (★)-zero) with (F,C,G,D)=(9,1,5,1), (a,b,c,d)=(9,23,51,4), u=4,v=1, (h,l)=(0,2), giving (229,1602,366858). This is only a box test.

## 3. Remove the cutoffs

Let T=max(m,n). At h=l=0, nc₀+md₀=mn−1. Hence

    c₀d₀=m d₀(1−d₀/n)−d₀/n > 4m/5−1,

using 1≤d₀≤n−1 and n≥5; likewise >4n/5−1. As B<√(ABuv)≤T, the base value p₀=4c₀d₀−B exceeds 2T−4. The two linear coefficients in (5) are positive: for example nc₀=mb₀−1≥m−1 and nc₀≥n. So the same bound holds for every h,l. This makes (5) falsifiable with no external height cutoff. In particular at fixed p it is **not** legitimate to invoke Dirichlet to supply auxiliary primes of unbounded height.

Replay: `ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z104_complement.py`. The second test `sweep` checks 27151 coefficient/leftover choices with T≤11966. It runs C,D odd through √11966, s in the class −1/D mod C with C(C+4s) in range, r=(1+sD)/C, then u,v bounded by m,n. For each target it suffices to run the smaller of h,l up to √((p−p₀)/(4mn)) and solve the remaining linear equation exactly. **No hit** at 409,577,3361,5569,9601,23929 in this nondegenerate construction. In particular 3361 is a hard prime, so the positive r,s proposal with (2),(4) cannot by itself work at every hard p. No test of arbitrary decompositions of 4/p. Python engine plus independent Opus divisor-engine confirmation of the six misses, not an independent replay of the base count.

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

Allow arbitrary positive divisors of the two factors, with product ABH², by which to divide them, asking that the two quotients be 4ef i−1 and 4ef j−1 with ef²=mn/(ABH²). This is a fixed product normalization, **not** arbitrary refactorization of the quotient product. Then H=gcd(m,n).

Indeed remove gcd(m,n) from m,n,H and multiply g accordingly; the new m,n are coprime, and integrality ABH²|mn persists. If ℓ^w exactly divides H with w≥1, say ℓ^{2w}|m, then ℓ^w divides both a and c by the two determinant equations, so ℓ^w|p. Thus either H=1 or H=p. In the latter case exchange a,b and c,d if needed, so a=p a′, c=p c′. Then

    4c′d=Bg+1, 4a′b=Ag+1.

Consequently m=p(a′+c′)/g≤p(B+3)/2 and n=(b+d)/g≤(B+3)/2. This contradicts mn≥ABp² since (B+3)²<4pB(B+4). This proves the assertion. Returning to the original factors, each is H times its reduced version. If H has common factors with the desired quotients one must still check allocation, not silently cancel H in a prescribed split.

For **H=1** the allocation is forced. By AB|mn, (A,B)=(m,n)=1, split A=FC and B=GD with CG|m and FD|n (each prime power of AB goes to its unique side). Then FG must be taken from 4md−B and CD from 4nc−B: e.g. every prime of G divides m and B so is absent from 4nc−B=4bm−A, and similarly for the other three. To give −1 mod 4 the quotients require F≡D and G≡C mod 4 by (3)'s undivided identities. Therefore (2)–(4) are necessary here. If s=0 then r=C=G=1, F=D+4 and u=m=1. Hence d=an−1, t=a+c and p=4v(Da)(Fc)−Da−Fc is on (★). The case r=0 is equivalent by exchange. For nonzero r,s their signs must agree and swapping sends (r,s) to (−s,−r). Thus at the hard prime 5569 (529 mod 840), an (★)-zero in the supplied screen, the §3 result excludes every such H=1 allocation.

**Unrestricted H check at 5569 (CERTIFIED, `any_transfer` plus independent Opus divisor engine, which includes m=1 without using the (★) screen; review §2).** Common scaling could allow a *different* allocation: inflating m,n,H requires H|t, and can transfer divisors between the two reduced factors. So the preceding H=1 miss by itself is not enough. Instead `any_transfer` even drops the allocation test initially and asks if the reduced m,n admit the correct product **at all**.

1. Enumerate the possible E=ef² from actual Type II pairs. In 4efij=pf+i+j put x=eij, k=4x−p. Then k≤i+j≤x+1, so k≤(p+4)/3, k≡3 mod 4. In particular x<p. A common factor γ=gcd(i,j) divides f, so replacing (i,j,e,f) by (i/γ,j/γ,eγ²,f/γ) preserves E and both factors. Run coprime ij|x with k|i+j. At 5569 there are 20 ordered pairs with E in {4,24,25,40,50,64,150,648,1025,1224}.
2. Normalize m,n as above, so mn=E B(B+4), and exchange to m≤n since all ordered pairs are allowed. If m=1, then d=an−1, t=a+c, p=4E(Ba)(Ac)−Ac−Ba, impossible by (★). Otherwise m,n≥2. The same inverse parameterization (5) holds independent of any coefficient splitting. With 2 instead of 5 as the minimum, c₀d₀>T/2−1 for T=max(m,n), by the argument of §3. Since B<T and both slopes are positive, T<p+4.
3. For each E the engine loops all odd B with E B(B+4)≤(p+4)², then all coprime factor pairs in that range, h through (p−p₀)/(4nc₀−B), and solves linearly for l. **Zero** choices even before testing the allocation (`raw=0`). Thus this specific target fails also with arbitrary common scaling, even if the remaining product after division were freely refactored. This is not a failure of ordinary ES.

**Decision.** Retire the gap-four unit determinant with B>0 and fixed divisor product ABH² as a universal route. With A>0>B one gets 4mnp−|AB|H², not the positive constant for this normalization. A different next test would allow A−B=4K and K>1 coprime to p; the payment becomes ABH²|Kmn. Check whether K can support prime powers of H not dividing both m,n while still paying 5569, rather than doing more searches on (5).

## 7. R1b: gap eight finds an ordinary Type II hit at 5569

**Forward test, no ES list.** Work with A=B+4K, K≥2, (K,p)=1 and B positive odd. Set B=1,K=2,m=2,n=9. Take a₀=1,d₀=4,c₀=1 as in (5), and l=0. The output progression is p=31+71h, so at **5569** set h=78. This gives

    p=9·1·706−157·5,    (a,b,c,d)=(157,5,1,706),   t=79.
    X=(8md−1)/9=1255, Y=8nc−1=71, E=4, q=2.
    4/5569=1/1413+1/1748666+1/100242.

This is not an acquisition of a new prime by a counting theorem: the progression is soluble by the ordinary Type II divisor criterion (71|p+324). The advance over §6 is a direct hit from varying the gap, at the same target. In general with m=K, n=A=B+4K for B=1, c=1, the divisibility m|A c+1 forces K|2, so the small success does not generalize this way.

**What K supplies.** In §6's common-divisor version, integrality now means ABH²|Kmn. Still remove gcd(m,n) from m,n,H first. A common prime of K,H divides p=4Kcd−BHg and hence is impossible. Thus H=1 or p as in §6; if H=p then (with a,c divisible by p) the bounds on m,n are now p(A+B+2)/(4K), (A+B+2)/(4K). They still contradict Kmn≥ABp²: (A+B+2)²<16KABp for K≥2, B≥1 and p≥5 (expand). So the common scaling does not explain the extra win. Rather K permits a **new leftover m** even in the degeneracy of §6.

After reduction AB|mn, since (AB,K)=1 by p=Acd−Bab. Factor m=CG u, n=FD v as in §6. The forced base pair (before any transfer) is

    X=(4Kmd−B)/(FG), Y=(4Knc−B)/(CD), XY=4Ep+1, E=Kuv.

Here F X=4K C u d−D, G X=4K D v a−C, so again require F=D+4r, G=C+4s. Equations (3) now have K on the leading terms and rC−sD=K. The exact test for this base pair becomes Ku|r² and Kv|s²: this is E|x² for x=(X+1)/4, since F,G are units at K and lcm(Ku,Kv)=E. In the example F=9, C=G=D=1, r=2,s=0, u=2,v=1. It is the allowance u|K instead of u=1 at s=0 that pays.

**Exhaustion of the challenge.** For reduced m,n≥2 let T=max(m,n). As in §6, now c₀d₀≥(T−1)/2, so p≥(2K−1)T−2K, T²≥4K+1. Both slopes in the two-shift expression are positive. Thus K<p, and one can stop at the first failing T bound. With m=1, the calculation in §6 gives (★) with E=Kn/(AB), so it cannot matter on an (★)-zero. In `scripts/z104_complement_gap.py` enumerate K,B as bounded, J=gcd(m,AB), L=AB/J, then coprime multiples m,n of J,L respectively, 2≤m<n. Solve linearly for l after h. This loop does **not** preselect E or any answer at p.

For arbitrary common scaling, the reduced X,Y can be replaced only by Xα/β, Yβ/α with coprime α|gcd(Y,t), β|gcd(X,t): the new factors divide t FG X, t CD Y respectively, and (Y,FG)=(X,CD)=1 by the same forced-allocation congruences as in §6. Conversely these moves are available by choosing g=1 before reduction. Test (Xα/β+1)² divisible by 16E, which encodes both Xα/β≡−1 mod 4 and the square budget. Reconstruct actual denominators as in §2.

At 5569 the loop sees 792084 bases, 13 raw representations, and **only** the hit above. At 577 and 9601 it sees one and seven raw representations respectively and no payment; both are (★)-zeros. At 3361 no hit in the m,n≥2 search (no exclusion for m=1). Single-engine EVIDENCE. Thus the exact-input step has not been solved for all hard primes. The F1–2 reasons are unchanged; in fact Y=71 gives 8|Y+1 but 16∤Y+1, and the first denominator 1413 is odd. F3–4: this is a prime construction, no assertion on composites, and the misses are scoped to this route.

## 8. R1b pivot: split both summands of the exact square defect

Discard the coefficient gap. Take **any** complementary pair of positive integers r+s=p. There is a square excess

    1/r+1/s = 4/p + (r−s)²/(prs).

Split each reciprocal *before* removing the excess: retain x=r+d and y=s+e for d|r², e|s² positive. Thus e.g. 1/r=1/x+1/(rx/d). Try to leave exactly 1/(pZ) by subtracting the excess from the two unused reciprocals. Unlike `notes/z94/STANDARD.md` §§5–6 the two donors use complementary parts of p, not a perturbation with a common auxiliary denominator. Unlike `notes/z96/CONV.md` §5 the two shifts are independent; I use its first-sum test. Write

    S=x+y=p+C, C=d+e, w=x−y, D=4xy−pS=CS−w².

With p∤xy the exact test is D>0, D|S **and S/D≡3 mod 4**, since Z=xy/D=(p S/D+1)/4. No inference from the signed defect alone. Exchange so x≥y. Then 2x>p; D≤S≤2x<4x−p, so y must equal ⌊px/(4x−p)⌋+1. This gives a direct one-sided search: enumerate r and d, recover y and check e|s² and the exact payment. There is no input list of triples or Type I solutions.

* At 3361, r=1975,s=1386,d=79,e=36 give (2054,1422,31065723); at 5569 there are two pairs, including r=3403,s=2166,d=41,e=171 giving (3444,2337,364413084).
* The full two-donor rule misses 409,577,9601, even though §7 covers 409. Thus some new freedom is essential. Replay both §§7–8: `ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z104_complement_gap.py`. EVIDENCE (the L=1 hits and misses here also independently replayed by Opus, R1b §2; §7 counts single engine). At 5569 the first donor pair retained an odd y, so there is no doubling law for 8. As this is Type I on primes, F1 is the Type I obstruction at squares, not the square-excess identity; F3 composite extension is not used.

**What can actually be forced at arbitrary large p.** At every sufficiently large hard prime choose an odd prime nonresidue R≤p^.16 (e.g. the least one by Burgess). We can force both donor factorizations with **d∈{1,3}, d|r and e|s**, the two first roundings, the correct quadratic sign and parity, and exact gcd(D,S)=gcd(xy,S)=R. This is a partial result only: the missing payment is D=R. The difference from `CONV` §7 is the simultaneous complementary splitting, not a better rounding estimate. Here x,y∼p/2, rather than one near 3p/8.

Fix ε=1/100 and d=1 unless R|p+1, in which case take d=3. Thus R∤p+d. Choose S=p+C≡3R mod 4R, d<C≪R p^ε, with L=S/R prime to R and e=C−d prime to p+d. When d=3, impose also C≡1 mod 3 so 3∤eS (p≡1 mod 3, R>7). Take the first ⌈p^ε⌉ candidates C>d in the indicated progression. The prime 2 is automatic; exclude one index class at each odd prime of p+d and one at R. When d=3 the step also contains 3, but then 3∤p+d. Inclusion-exclusion gives main term p^{ε−o(1)} and error p^{o(1)} by the divisor bound. Then e is prime to S, since S−e=p+d.

Choose w=R z strictly below √(CS), with z≡L mod 2e, z≡−L mod d and gcd(z,L)=1. The same inclusion-exclusion on the nearest ⌈p^ε⌉ consecutive candidates in this progression gives distance O(Re p^ε); here (2ed,L)=1. Then x=(S+w)/2, y=(S−w)/2, r=x−d, s=y−e are positive, r+s=p, d|r and e|s. We have gcd(w,S)=R and gcd(R,L)=1, so gcd(D,S)=gcd(xy,S)=R since S is odd. Also

    0<D≪√(Cp) R e p^ε≪√p R^(5/2) p^(7ε/2)=o(p),
    D/R=C L−R z²≡1 mod 4.

Thus D<4x−p and D<S, giving both first roundings (for fixed x, and for fixed w since (S−1)(S−1−p)−w²=D−2S+p+1<0). The sign R is admissible for Type I with content R. Unlike a count of sign-compatible parameters this directly constructs integral x,y and both auxiliary splits at the given p. However (8.1) of `CONV` §8 also applies here: at payment, R(1+|p−(4x−p)|)≪√p R^{3/2}p^{ε/2}, power-smaller than p. Indeed this product is ≪p^.745. Apply (8.1) with a=b=1, r=D=R, m=0, T=1, δ=1/4 there: the narrow construction can pay for **at most O(X^{3/4+o(1)}) primes ≤X**, a density-zero set. The exact menu above is not restricted to this strip.

**A different release of the constraint, keeping p exact.** Choose L≥1 before the split, r+s=Lp and again d|r², e|s². Retain x=(r+d)/L, y=(s+e)/L integral, hence the identical D test. **For L>1 this is only rational bookkeeping:** L/r=1/x+d/(rx), so the unused term is a unit fraction iff d|rx, not merely d|r². Similarly one needs e|sy. At 577 in the table neither holds; at 9601 the s-side fails. The actual triples use only x,y and the D test and require neither unused term to be a unit fraction. This divides neither an ES answer at Lp nor a presumed smaller-input answer. At the three misses above, the following L were selected by experimenting on exact Type I pairs, then replayed by the forward split loop (no claim of prediction or minimality):

    p     L   r      s      d      e     actual denominators
    409   2   525    293    147    1     336,147,961968
    577   5   1900   985    625    25    505,202,582770
    9601  7   43428  23779  13552  49    8140,3404,898749610

In fact *every* paid Type I pair x≥y, p hard, occurs if L is unrestricted. Here C=x+y−p>0 by 4xy≤S²; y<p (otherwise 1/x+1/y+1/(pZ)≤3/p), and y>1. For C≥2 put L=C−1, d=L², e=L, r=Lx−d, s=Ly−e. Then r=L(p−y+1)>0, s>0, d|r² and e|s². For C=1 take L=2,d=e=1. These automatic lifts and all their multiples do not help *find* a paid pair. In particular high multiplicity from scaling alone is not a way around B3.

**Decision / next sharp test.** Neither §7 nor the unscaled complementary split forces a solution at every hard p. A next test for a forced exit is L prime with **one** shift L², the pattern at 577 and 9601. For e=L² take L<r₀<p, r=Lr₀, s=L(p−r₀): choose u|Lr₀² and put d=Lu, x=r₀+u>p/2, y=p−r₀+L, requiring p∤xy. This meets the auxiliary divisibility d|r², e|s² only, not integrality of the two discarded reciprocals. Still require D|S and S/D≡3 mod 4 with D>0. Try to force this via a choice of L *after* r₀,u, not by an ES witness. The decisive gap is that y is already fixed by first rounding, so L cannot simply be supplied from a progression. No argument here enters the CLAIMED regime.

## 9. R1c: does choosing the prime scale force the last division?

Fix p, and write r for r₀ in the last paragraph. I test that orientation (the prescribed second shift on the **smaller** retained denominator y), with x≥y, 2x>p, p∤xy. Since u|Lr² and L is prime there are two branches:

* Free: u=v|r². Then x=r+v is fixed, and the only possible L is 1+⌊px/(4x−p)⌋−(p−r), by §8.
* Charged: u=Lv, v|r², u∤r². The determinant is

      D(L)=4vL²+[4r−p+v(3p−4r)]L−(2r−p)².

  Take only the first integer L above its positive root. Indeed at payment D(L)≤S≤2x<4x−p; the previous step subtracts (4x−p)+v(4y−p−4). If 4y−p<4 then y−1<p/4 and the previous positive denominators also give negative determinant. The positive root exists and is unique since the constant is negative.

Thus there is a forward payment test from one divisor choice **with no prime search**: one forced integer, then test primality, range and D|xy. This is not a proof that the divisibility holds. For example at 577, r=380,v=25, the charged next integer is 5, and (505,202,582770) pays. The same p and r with v=8 give a signed payment one below the positive candidate (L=11, x=468,y=208, third denominator −83088). These are not interchangeable.

**Replay.** `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z104_complement_prime.py`. EVIDENCE: all five challenge inputs pay. On 409,577,3361,5569,9601 the counts of positive donor records are respectively 10,2,6,17,10 (auxiliary records as in §8, not necessarily integral donor splits or distinct triples); at the preceding scale the signed records number 40,89,525,175,500 (control, not an exhaustive signed search). In particular success on a few small targets is not the reason to expect the desired sign. No use of postselected solution lists.

## 10. A moving prime between the two summands, outside the narrow-strip obstruction

Rather than try to make the single forced integer in §9 prime, take a **prime displacement** L and solve for r. Use v=1 in the charged formula x=r+L, y=p−r+L (allow overlap with the free branch). Equivalently take a rational split on each side of the exact target Lp with **both shifts L²**. The two unused terms are units iff L|r and L|p−r respectively; they cannot both be units here. This does not affect the determinant test, which subtracts the square excess from their **sum**. This changes the search range: L is macroscopic, not the small root shifts in §8.

Here is what I can force at a prescribed prime. This is a partial result about the actual last divisor test, **not ES**. The residual cofactor below must be **one**, not just rough. The signed control tracks the opposite real side throughout.

**Theorem (relative to Dirichlet GRH as in `notes/z84/LIT_SCOUT.md` §2, unrefereed; Vaughan identity, second derivative test, Erdős–Turán, Mertens and lower fundamental lemma).** Let p be any sufficiently large hard prime. Put σ=+1 for the ES side, σ=−1 for the signed control. On the positive side choose an odd squarefree Q≡1 mod 4 with (Q/p)=−1, Q≪log²p: take a prime nonresidue by `notes/z76/ALPO_TRANSFER.md` near line 79, multiplying by 3 if necessary. On the signed side take Q=3. Thus Q≡σ mod 4, (Q/p)=−σ. Take T=2^j W≤p^.004, j≥3, with W odd coprime to pQ. Supply any root z₀ of Qz₀²≡−σ mod W (W=1 allowed). For some absolute c>0 there exist a prime L and an odd integer z giving

    p/16<L<p/10,  S=p+2L=QK,  w=Qz,  r=(p+w)/2,
    x=(S+w)/2,  y=(S−w)/2,   D=4xy−pS=QΔ,  Δ=2LK−Qz²,
    0<σΔ≪p^.996/Q,  Δ≡σ mod QT,  gcd(xy,S)=gcd(D,S)=Q,
    W | K, z≡z₀ mod W,  gcd(W,K/W)=1,  K/W squarefree,
    every prime divisor of |(K/W)Δ| exceeds p^c.

This pays an **actual prescribed divisor of the moving modulus** K in the missing condition K|Qz²+σ, not just its Jacobi sign. One can always take W≥p^{.004−o(1)} with j=3: for σ=+ use powers of an odd prime dividing Q+1 (there is one since Q>1, Q≡1 mod 4), for σ=− powers of 11 (3 is a square mod 11), with the simple roots lifted by Hensel. Take the largest admissible power; the prime is at most polylogarithmic. The unspent part remains nearly full size.

In addition these can be chosen to satisfy, simultaneously for **all** positive integers a,b,

    ab Q(1+|bp−a(4x−p)|) ≥ c₁ p                                      (6)

for some absolute c₁>0. This last assertion is at **paid** content Q, without getting a spurious factor from |Δ| or the lifting modulus. Contrast `CONV` §8 and our §8: their narrow raw points could only pay on a power-sparse set by rational approximation. Here even a constant-proportion version of that necessary height test can be met. No lower bound for hits is deduced from it.

In fact the conditions give 0<w<p, L<r<p, x≥y>p/4 and x<p. The candidate is the very first positive rounding in L when σ=+1 and the preceding one for σ=−1 (the determinant gap there is ≫p). The analogous two roundings in §8 hold on the positive side. Since x,y are multiples of Q and the gcd is exact, **D|xy iff Δ=σ**, and in that case the denominators are x,y,p·xy/(Qσ). In the negative case this is a signed identity only. At a positive payment, reducing modulo Q in Δ=1 requires K≡−1/p mod Q; it is not enough just to arrange Q|S. This full condition is imposed below.

### 10.1 Local choices

Choose S/Q=K≡−σ/p mod Q by prescribing L mod Q²; this is a unit class for L and makes Δ≡σ mod Q. Prescribe z≡1 modulo the 2-part of T. We need

    2L(p+2L)−Q² z²≡σQ mod T.                                     (7)

Modulo 4 this holds for all odd L since σQ≡1. At each step j≥2, adding 2^{j−1} to L changes the left side by 2^j times an odd number modulo 2^{j+1}. This solves the 2-part, with L then fixed in a class modulo that part. At W set p+2L≡0, z≡z₀, which gives (7) directly. Hence we have fixed a class of L modulo Q²T and of z modulo T, with L,Δ units at all primes dividing QT and K a unit at 2Q. The actual choice of z and not merely existence of a root is prescribed on W.

### 10.2 Uniform curved prime estimate

Write X=p and f(t)=√(2t(X+2t)). For any interval I in (X/16,X/10), any real α, and X^{−.008}≤|β|≤X^.055,

    Σ_{L prime in I} e(β f(L)+α L) ≪ X^{.94+o(1)},                     (8)

where e denotes exp(2πi·). Here and below o(1) absorbs divisor bounds and logarithms. For clarity, use Vaughan's identity on Λ with both cutoffs X^.2: expand Λ=μ*log and split μ and the Λ in log=1*Λ at these cutoffs. The terms with small μ or with small μ and small Λ have a free inner 1 or log and a grouped outer index m≤X^.4; the standalone small Λ term vanishes. The remaining convolution μ_{large}*1*Λ_{large} has both grouped variables ≥X^.2. Coefficients in each group are X^{o(1)}. Since f''(t)=−X²/f(t)³, for the first sums the inner second derivative has size ≍|β|m²/X. Summing the second derivative estimate (and partial summation for log) gives

    ≪ X^{o(1)}(X^.4 √(X|β|)+√(X/|β|)).

In a dyadic bilinear box m∼M, n∼N, MN≍X, label M≥N. Cauchy in m followed by van der Corput in n with H=⌊X^.12⌋ bounds the squared sum divided by (MN)² by

    ≪ X^{o(1)} [1/H + max_{1≤h≤H,n} |Σ_m e(β[f(m(n+h))−f(mn)]+αmh)| / M].

The m-sums have interval supports from both product restrictions. The second m-derivative has magnitude ≍|β|h/M: indeed the logarithmic derivative of n²|f''(mn)| with respect to n, multiplied by n, is (X−4mn)/(2(X+2mn)), bounded away from zero throughout. Another second derivative test bounds the normalized sum by O(√(|β|h/M)+1/√(|β|hM))≪X^{−.16}, since M≫X^.5. This proves (8) after discarding prime powers and partial summation.

### 10.3 Prescribe the root and sieve simultaneously

Require 0<σ(f(L)−Qz)<δ=X^{−.004}. This implements the determinant size and sign in the theorem. To apply a lower sieve, take squarefree d≤X^.003 prime to QT. For each class pair (L,z) mod d with L a unit, combined with §10.1, the count for L∈I is

    li(I) δ / [φ(Q²Td) QT d] + O(X^.947).                              (9)

Here li(I)=∫_I dt/log t. Indeed this is an arc of length δ/(QTd) for f(L)/(QTd) relative to the residue z/(Td), with at most one z. Use Erdős–Turán to height ⌊X^.055⌋; expand the one AP indicator additively, with total absolute Fourier weight 1. Its nonzero angular frequencies meet (8), and the trivial truncation term is O(X^.945). The zero angular mode uses the Dirichlet GRH prime number theorem in progressions with error O(X^{1/2}log² X). The sign chooses the open side of the arc; endpoint conventions cost at most the same discrepancy. There is no average over p.

First impose gcd(W,K/W)=1 by inclusion-exclusion over h|rad W. Requiring h|K/W refines the L progression by a factor h, still a unit class because the added primes already divide W. Formula (9) holds with main term divided by h and the same error: only the AP indicator changes, not the angular frequencies. Thus the main term is multiplied by φ(W)/W and the error by at most X^{o(1)}.

Remove primes ℓ∤QT dividing KΔ. The fraction g(ℓ) of the ℓ(ℓ−1) local pairs prohibited is at most 1/(ℓ−1)+2/ℓ (one L-class for K and a quadratic in z). For ℓ=3 it is still strictly less than 1: take any unit L avoiding K=0, then choose z avoiding at most two roots. The fractions multiply, and Mertens bounds the inverse survival products over intervals by a constant times the fourth power of the logarithm ratio (the third suffices; using four for slack). In (9) summing all errors for all classes through the level costs O(X^{.956+o(1)}). By the lower fundamental lemma in dimension four at this level, choosing an absolute s sufficiently large and c=.003/s, the number surviving for the full I is

    ≫ N / log⁴ X,       N=(φ(W)/W) li(I) δ / [φ(Q²T) QT] ≥ X^{.988−o(1)}.

More precisely the surviving counts in any subinterval J are bounded above and below by absolute constant multiples of N·li(J)/li(I) times the same V=∏_{ℓ≤X^c,ℓ∤QT}(1−g(ℓ))≫1/log⁴ X, with additive error O(X^{.956+o(1)}) (upper and lower fundamental lemma). Here I denotes the full interval. In particular the sieve removes all prime factors ≤X^c of KΔ outside W, since those dividing 2Q are already avoided. This is a **sieve of the actual determinant and the actual quotient**, not a transfer based on the factorization shape of the summands.

### 10.4 Finish the gcd and height assertions

Since S is odd, gcd(xy,S)=gcd(D,S)=Q gcd(Δ,K). Any common prime ℓ of Δ,K divides z, and ℓ>X^c, ℓ∤QT. First take ℓ≤X^.7. Drop primality, retain the two prescribed classes of §10.1 and impose ℓ|S,z, one extra class each. For this single ℓ the number left is

    ≪ Xδ/(Q³ T² ℓ²) + (X/(Tℓ))^{2/3} X^{o(1)}.

Indeed in the L progression of step Q²Tℓ and length N₀≍X/(Q²Tℓ), the phase f(L)/(QTℓ) has second derivative of absolute size ≍Q/N₀ in the progression index. Apply Erdős–Turán to height ⌊N₀^{1/3}⌋ and the second derivative test; Q is at most polylogarithmic. The arc length is δ/(QTℓ). Summing gives o(NV), as the first sum saves X^c and the second is O(X^{.9+o(1)}). For ℓ>X^.7, z/K has both reduced coordinates ≪X^.3. For each such fraction, w/S=z/K is within O(δ/X) of f(L)/(X+2L)=√(2L/(X+2L)), whose derivative is ≍1/X. So there are O(X^.6) possibilities. This proves the content assertion after deletion.

To make K/W squarefree it remains to delete ℓ²|S for ℓ>X^c, ℓ∤QT. Above X^.02 the crude integer progression bound O(X/ℓ²+1), summed through √(2X), costs O(X^.98). Below X^.02 apply the same arc estimate as in the preceding paragraph but now the progression step is Q²Tℓ², the angular denominator QT and the arc length δ/(QT). The second derivative in the progression index is ≍Qℓ²/N₀ with N₀≍X/(Q²Tℓ²). Thus the first term of the bound is unchanged and the discrepancy at height ⌊N₀^{1/3}⌋ is ≪X^{o(1)} ℓ N₀^{2/3}. Again the total is o(NV).

Finally set E=4x−p. It is an integer within 2δ of X+4L+2f(L), an increasing function of derivative ≍1 on I. Failure of (6) requires b≍a since E≍X and c₁ is small. For a≤X^.014 each (a,b) excludes an interval of L of length O(c₁X/(Qa³)+δ). With O(a) values of b per a their total length is O(c₁X)+o(X). Applying the **upper** sieve bound in each, the total deleted is O(c₁NV)+o(NV) since .956+.028<.988. For larger a use the integer h=bp−aE. There are O(X/a²) possible h, including 0 (and a≪√X). Each fixes b mod a since p is prime, hence O(1) choices of b≍a, each fixing E and thus O(1) choices of L. Summing costs O(X^.986)=o(NV). Choose c₁ sufficiently small. This proves (6) and the theorem.

### 10.5 Exact missing step and controls

We really need K|Qz²+1 on the positive side, since Δ≡−Qz² mod K and 0<Δ<K. The selected prime displacement enforces it at W simultaneously with the high content/lift precision and roughness; the cofactor K/W is not disposed of. In particular there is no implication from the sieve count to an exact hit. Even imposing local conditions at W on a positive proportion of the *logarithmic size* of K does not guarantee that the other prime factors split, much less select the required root. The Jacobi sign on K/W is already +1. Indeed, for σ=+ we have K≡3 mod 4, (K/Q)=(−1/Q)(p/Q)=−1 by K≡−p⁻¹ mod Q and (Q/p)=−1, hence (−Q/K)=1. For σ=−, K≡1 mod 4, K≡p⁻¹≡1 mod 3 and (3/K)=1. Remove W using its supplied root. So the remaining squarefree cofactor has an even number of inert factors. A sharp next test would force splitting (−Q/ℓ)=+1 at **every** prime ℓ|K/W without deleting the archimedean and prime-displacement conditions. This is a fixed-p prime plus primitive quadratic norm problem with a short curved arc, not ordinary prime supply.

F1–4: the positive Q choice uses a negative symbol unavailable for odd squares, but the signed control has (Q/p)=+1. The determinant and 2-adic step use 4: at 8 the same x,y give an extra 4xy of order p², outside the strip. Nothing asserts coverage of composites or of any restricted zero list. §9 checks the two signs at individual hard points. B1–6: no fixed progression coverage or transparent covering argument; L moves, p is fixed in (8)–(9), and the large supply counts only **incomplete** matches, not a power-sized ES count. Thus no sign reflection, threshold claim or averaged recovery is being used.

## 11. How far can one prescribe the actual root without requiring primality?

**A quarter of the exponent at small Q (elementary second derivative test).** This is a trade, not an upgrade of all the simultaneous properties in §10. Use the same signed setup and fixed p, but now allow integer L. Keep odd squarefree Q≡σ mod 4, (Q/p)=−σ; it need not be polylogarithmic. Fix η,ε>0. For any odd W coprime to pQ with any prescribed root Qz₀²≡−σ mod W and

    Q⁶ W⁴ ≤ p^{1−3η−ε},                                           (10)

there is a displacement L∈(p/16,p/10) such that, with the notation of §10,

    K=(p+2L)/Q integral, W|K, z≡z₀ mod W, gcd(K/W,W)=1,
    0<σΔ≪p^{1−η}/Q, Δ≡σ mod 8QW,    Δ=2LK−Qz².

No primality, roughness, exact gcd(D,S)=Q or (6) assertion here. The given root **is** the root on this divisor of the actual K for the actual retained pair; it need not be the root at the rest of K. If Δ=+1 on the positive side the same x,y,p·xy/Q pay directly. This construction uses the additive target QK−2L=p, not a prime-density or Goldbach hypothesis.

**Proof.** Set T=8W, δ=X^{−η}, X=p, and impose the two classes of §10.1. As there, exclude h|K/W for primes h|W by inclusion-exclusion. For each squarefree h|W the corresponding progression in L has step Q²Th and length ≍N₀/h with N₀=X/(Q²T) (large even at h=W by (10)). The phase f(L)/(QT) in the progression index has second derivative in absolute value ≍Qh²/N₀. Count the arc of §10.3 at height H=⌊(N₀/Q)^{1/3}⌋. Erdős–Turán and the second derivative estimate at frequency j give, with n_h the actual progression population,

    n_h δ/(QT) + O(n_h/H + n_h h √(HQ/N₀) + √(N₀/Q)/h)
    = n_h δ/(QT) + O((N₀² Q)^{1/3}).

Thus the main term is ≍(φ(W)/W) Xδ/(Q³T²) after inclusion-exclusion, and error ≪X^{o(1)} X^{2/3}/(QT^{2/3}). The cube of the ratio of main term to error is at least X^{1−3η−o(1)}/(Q⁶T⁴), a power gain by (10). This forces a point at the given p. The same choice of real side as in §10 gives the displayed sign and size.

**Non-vacuity and the remaining barrier.** For σ=+, start with the least prime nonresidue q>7. Multiply by one of 1,5,7,35 to get Q≡5 mod 12: these are all four units mod 12, and are residues at hard p. Take W a power of 3; z₀=1 mod 3 lifts to all powers. For σ=− use Q=3 and powers of 11. Since q≤p^.16 for large p by Burgess–Vinogradov, η=.001 and W between p^.008 and 11p^.008 work even without GRH (6·.16+4·.008+3·.001=.995). With Q=p^{o(1)}, in particular relative to Dirichlet GRH, W≥p^{1/4−ρ} is possible for any fixed small ρ>0 by taking η,ε sufficiently small. This is a prescription, not an optimality claim. B2 remains: (Δ−1)/(QW) is integral on the positive side, but the bound is only O(p^{1−η}/(Q²W)). Even with W near the quarter power and Q polylogarithmic this leaves about three quarters of an exponent of uncontrolled error. Forcing it to be zero by precision alone would require Q²W≫p^{1−η}, incompatible with (10).

### 11.1 Reassess the exact target: vary W, do not fix its support

**Serious restriction at payment.** A prescription on a *single* large W is useful to measure precision, not a viable universal target, even with (6). In fact fix a dyadic range X<p≤2X and Q≤X^{o(1)}. For each such Q suppose one tests only X^{o(1)} different W≥X^θ, θ>0 fixed. Then at most X^{1−θ+o(1)} inputs in that range can pay Δ=1 in §§10–11 with these prescriptions. Indeed K≪X/Q is a multiple of W. For each K the relation Qz²≡−1 mod K gives at most K^{o(1)} classes by CRT (K is odd), and |z|≤K. Each z fixes 2L=(1+Qz²)/K and p=QK−2L. This excludes in particular the large fixed-support powers used just to show non-vacuity. It is not a bound for unrestricted W, and the precision theorem is **not** a claim of near-universal success at the final equation.

**Actual choice at each p.** In the small-Q regime the theorem need not concentrate the payment on any such list. For example take Q as in §10, B=p^.004/16 there or B=p^{1/4−ρ} in §11 with 0<ρ<1/4, η,ε sufficiently small. There are ≫B/log B primes W in [B,2B] with (−Q/W)=1, by the prime number theorem in progressions under the same Dirichlet GRH (sum over classes modulo 4Q, Q polylogarithmic). Both roots can be forced separately at **every one** of these W, using j=3 in §10. Since K≪p has O(log p/log B) factors of this size and the arc fixes z given L, this forces ≫_ρ B/log B distinct scales even just taking one per prime. Thus there is a moving row for each of a power-sized set of **actual paid primes**, not a deduction that any of those rows pays its cofactor.

**Checkpoint.** The exact task is to synchronize the remaining root with the curved choice of z at *some* row, not keep a fixed W or count rough values. A meaningful next pivot is to generate K/W from primes split by −Q at the outset and let the paid W itself range, testing whether one can achieve the required second root by multiplication rather than an independent sieve. A failure at one prime or one W is not an ES failure. No general implication for ordinary ES has been obtained.

## 12. Put primality on the unpaid side: all local roots, only one unselected

**Stronger exit (PROVED relative to the same Dirichlet GRH and §10.2 analytic inputs).** At every sufficiently large hard p take Q and σ as in §10. Let W≤p^.02 be any odd positive integer coprime to pQ with any prescribed root Qz₀²≡−σ mod W. There exist **a prime P** and a positive integer L (not asserted prime) with

    QWP−2L=p,  p/16<L<p/10,  K=WP,  (P,W)=1,
    z≡z₀ mod W,  w=Qz,  0<σ(f(L)−w)<p^{−.025},
    Δ=2LK−Qz²≡σ mod 8QW,  0<σΔ≪p^.975/Q=o(P),
    (−σQ/P)=1, gcd(K,Δ)=1.

Here f is as in §10.2. This does **not** assert (6) or roughness of Δ. It does mean Qz²+σ vanishes at the entire prescribed W and has a root locally everywhere on the rest of K, a single prime. In particular there is no inert-prime pair hiding in the cofactor. W can vary over ≫p^.02/log p split primes of size ≍p^.02 as in §11.1 on the positive side.

**Proof.** Write Y=p/(QW). Take P in (9Y/8,6Y/5). The §10.1 conditions at Q and 8 amount to one reduced class for P mod 16Q: require WP≡−σp⁻¹ mod Q, and QWP≡p+2L₀ mod 16 where L₀ is the selected odd residue mod 8 from (7). The W condition on L is automatic. Take z≡1 mod 8 and z≡z₀ mod W. The real condition is thus a one-sided arc of length p^{−.025}/(8QW) for

    f((QWP−p)/2)/(8QW) = √(P(P−Y))/8.

The large W cancels out of the angular **frequency**. The prime estimate (8) holds on this new interval with X replaced by Y and phase function g(t)=√(t(t−Y)). Indeed g''=−Y²/(4g³), so |g''|≍1/Y, and the logarithmic derivative used in the bilinear step is now 2−3(2t−Y)/(2(t−Y)), bounded away from zero. These are the only derivative inputs of that proof. Use Erdős–Turán to height Y^.055 with frequencies h/8, a single AP indicator and the GRH progression estimate exactly as in (9). The main term is

    [li((9Y/8,6Y/5))/φ(16Q)] p^{−.025}/(8QW),

and the error is O(Y^.947). Their ratio tends to infinity since Y≥p^{.98−o(1)} and .98·.053>.025+.02. Hence the prime exists; P>W and the arc gives the asserted bound on Δ. The Jacobi calculation in §10.5, which uses only the congruences, now gives the **Legendre** symbol at P. Since 0<|Δ|<P and Δ is a unit mod W, the gcd follows. This proves the statement for both signs.

**Exact residual task.** Set x,y as in §10. On the positive side this gives a forward construction with a single binary choice of *target* but still P possible residues of the rounded coordinate: for either root b of Qb²≡−1 mod P we need z≡b or −b mod P. This is equivalent to Δ=1 because |Δ|=o(P). One cannot just select the better CRT lift: z is already fixed by the short arc and changing it by a nonzero multiple of W leaves that arc. On the negative side the analogous test gives a signed identity only. The next sharp pivot is to control the **distance of the moving roots** to the real target, not to improve the splitting sieve or fix W. This does not resolve ES.

## 13. R2a: price of the two signs at the last prime

Let p be fixed. In §12 we have supplied W|K, K=WP, and Qz²+1≡0 mod W on the positive side. Since P is a split prime, either root b gives the same test P|z−b or P|z+b. **Exact cost:** the full test reduces to a central divisor, not a prime-density question. Indeed

    (2QK−p−2Qz)(2QK−p+2Qz)=p²+4QΔ.                              (11)

Thus to pay, take a factor pair d≤d′ of p²+4Q; then K=(d+d′+2p)/(4Q), z=(d′−d)/(4Q) are forced. Check integrality and the actual row conditions. Conversely these formulae recover Δ=1. This is the Type I norm identity in `notes/z84/GEOM_LATTICE.md` §2, here with both factors ≍p and the stated prime scale strictly on the unpaid side. In particular at one p, **all** §12 payments across Q≤log^A p for fixed A, all W and all root prescriptions number at most p^{o(1)}, even allowing both signs of z. There is only one possible large P|K for any such row. The same size bound holds for Δ=−1 using p²−4Q. Allowing signed identities is not sign correction.

Compare this to the actual angular survivors in the §12 construction, before the second root check. For a prescribed root at W the count from the proof is asymptotic to

    [li((9Y/8,6Y/5))/φ(16Q)] p^{−.025}/(8QW),  Y=p/(QW).

Even summing over **all** §12 W and all roots, and Q≤C log²p, gives at most p^{.975+o(1)} survivors, since Σ_W 2^{ω(W)}/W² converges. The exponents in this comparison are not evidence of even one payment. In the actual arc, write f(L)−Qz>0. Since Δ≡1 mod 8QW and f(L)+Qz≍p, replacing p^{−.025} by cQ²W/p for a sufficiently small absolute c would force Δ=1 (or emptiness). The corresponding formal main term per root is O(1/(φ(16Q) W log p)); the estimate's error swamps it. Shrinking the miss window alone does not provide a lower bound.

## 14. Even the fully moving W can hit only a thin set for the least-negative choice

**Theorem (PROVED relative to Selberg 3/16, the standard hyperbolic radial spectral theorem, Siegel–Walfisz, Brun–Titchmarsh and elementary reduction of positive binary forms).** Set λ=log log X. In X<p≤2X count primes satisfying

    QK²−pK−Qz²=1,   p≤QK≤2p,    Q odd squarefree.                 (12)

Drop **all** restrictions on W, P, L, primality of either scale, roughness, prescribed classes and slope. This includes every positive §12 hit, with room in the archimedean interval. For every fixed 1<b<2 and 0≤γ<b log b−b+1, the number with Q≤(log X)^γ is

    ≪ X (log X)^{−1−min{b log b−b+1−γ, 2−b+b log(b/2)}+o(1)}.   (13)

Thus every γ<2 log 2−1 works for some log-power saving. For **any** Q in 1≤Q≤(log X)^{o(1)}, allowing all choices simultaneously, the saving beyond primes is

    δ = 1−(1+log log 2)/log 2 = .08607…,

by b=1/log 2. In particular this bound applies to the least nonresidue choice (including multiplication by 3 or by 1,5,7,35 in the stated rules). Indeed, except for O_A(X/log^A X) primes the least nonresidue is ≤(log log X)² for every fixed A at large X: require positive symbols at the first ⌈2A log log X⌉ odd primes, use CRT and Brun–Titchmarsh (product X^{o(1)}), with p≡1 mod 4 for reciprocity. This is not a bound for unrestricted Q through the GRH range log²p.

**Reason.** This is the small-prime multiplication-table imbalance. At ordinary primes the norm p²+4Q sees one small-prime population; at these central rows it sees *two*. This argument is specific to actual payment, not to the raw rows of §12. See `paper/es-typei-heegner-note.tex` for the campaign's use of determinant forms and spectral inputs for a different sum; here Q is tiny and a much coarser uniform count suffices.

### 14.1 Uniform orbit bound used for the lower-factor-count side

The matrix

    H=[A B;B C]=[QK Qz;Qz QK−p]

has determinant Q, positive definite, trace ≤6X and p=A−C. By ordinary reduction, H=gᵀFg for g∈SL₂(ℤ) and one of O(√Q log(2Q)) positive integral symmetric reduced F of determinant Q. Indeed the first coefficient is O(√Q), the off-diagonal entry in absolute value at most half that coefficient, and modulo that coefficient its square is −Q, with ≤4·2^{ω} roots by squarefreeness. Multiple counting suffices.

For each F use a common **nonnegative smooth majorant** for this list of g. In each residue class mod M of SL₂, the weighted mass is

    V_F / |SL₂(ℤ/M)| + O(X^{3/4+o(1)}),       V_F ≪ X/√Q.           (14)

Here V_F does not depend on M. To see the required uniformity, put R=Q^{−1/4}F^{1/2}∈SL₂(ℝ). The squared Frobenius norm of Rg is tr(H)/√Q=2 cosh dist(R⁻¹i,gi). Take the disk defined by 2 cosh radius = 6X/√Q, increase its radius by 2 and smooth both centers with integral-one smooth positive radial bumps of radius one or less. This majorizes the indicator by the triangle inequality. Periodize at principal level M (for a coset translate one center by the integral representative). The constant projection gives (14) by the area-index formula and surjectivity of reduction. In SL₂ one counts the central multiplicity: when −I is in the principal group it doubles the PSL₂ kernel, otherwise the PSL₂ index is half the SL₂ index. In either case V_F is twice the enlarged disk area divided by the level-one modular area.

The periodized bumps have L² norms ≪Q^{O(1)} uniformly: the number of overlaps is bounded by the level-one count displacing the center by ≤4. At i this is bounded, and at R⁻¹i conjugation by R bounds the integral entries by Q^{O(1)} (reduced F has entries O(Q)). For the nonconstant projection Selberg 3/16 bounds the operator norm of the disk convolution by O((1+radius) exp(3 radius/4)). Indeed the radial multiplier integrates the spherical function; for spectral parameter s with 1/2≤Re s≤3/4 the angular integral of (cosh t+sinh t cos θ)^{−s} is ≪(1+t)exp(−t/4) by splitting at angular distance exp(−t) from π. This includes the continuous spectrum. Pair with the two bumps by Cauchy. These losses yield (14) uniformly for Q polylogarithmic. No approximation to a sharply truncated count with either sign is needed.

### 14.2 The two tails

Write y=X^{1/λ²} and count only distinct primes ℓ≤y, ℓ∤2Q. Let Z be their count in p²+4Q. Uniformly for Q≤log^A X,

    Σ_{ℓ} (1+χ(ℓ))/ℓ = λ+o(λ),    χ(ℓ)=(−Q/ℓ).

Indeed this is a nonprincipal quadratic character of conductor ≤4Q; above exp((log X)^ε) use Siegel–Walfisz and partial summation, below use Mertens and then let ε→0. Removing primes of Q costs o(λ).

For **Z≥bλ**, the truncated sum Σ_{j≤⌊bλ⌋} binom(Z,j)(b−1)^j is at least b^{⌊bλ⌋}. Each summand counts squarefree moduli ≤y^{bλ}=X^{o(1)} with local root counts 1+χ(ℓ). Brun–Titchmarsh therefore bounds the exceptional primes for one Q by

    ≪ (X/log X) b^{−⌊bλ⌋} ∏_ℓ(1+(b−1)(1+χ(ℓ))/(ℓ−1))
    ≤ (X/log X) exp(−(b log b−b+1)λ+o(λ)).

Sum over Q, costing (log X)^γ.

For **Z<bλ** use (14) and t=b/2<1. First require Q|A. For each odd ℓ|Q the reduction F has rank one, so its value on the first column vanishes on one line: the proportion is 1/(ℓ+1). The total proportion is ≤1/Q. At each remaining ℓ, H is uniform on symmetric matrices with determinant Q mod ℓ: a single orbit under SL₂ by finite-field binary-form classification (a determinant −1 isometry flips orientation). There are ℓ(ℓ+χ(ℓ)) such matrices, by summing AC=Q+B². For each fixed residue a=A−C there are ℓ−1 matrices unless a²+4Q=0, when there are 2ℓ−1, by

    (A+C−2B)(A+C+2B)=a²+4Q.

Use the factor 0 if ℓ|p, t if ℓ|p²+4Q, and 1 otherwise. The first two cases are disjoint. The mean is 1−g_ℓ with

    g_ℓ = [ℓ−1+(1−t)(1+χ(ℓ))(2ℓ−1)] / [ℓ(ℓ+χ(ℓ))].

These are local factors on matrices, with p now the polynomial A−C. By CRT and (14), their product times the Q condition has weighted sum over all F,g

    ≪ X log(2Q)/Q · exp(−(1+2(1−t))λ+o(λ)) + X^{3/4+o(1)}.

For detail, majorize the product by its inclusion-exclusion expansion through the least even order ≥100λ (Bonferroni for independent deletions with the indicated probabilities). The omitted tail of the main-term expansion is bounded by Σ_{j≥100λ}(5λ)^j/j!≪exp(−100λ). Every modulus including Q is X^{o(1)}, and summing the errors in (14) over all classes and all such squarefree products still costs X^{3/4+o(1)}. On an actual row with p prime and Z<bλ the weight is at least t^{bλ}. Dividing out and summing Q with the harmonic weight costs only exp(o(λ)), giving the second exponent in (13). This proves the theorem.

## 15. Can we pay by varying Q all the way through log²p?

**Further upper bounds (PROVED relative to §14 inputs).** Return to §12 with P prime. Allow **every** odd squarefree Q≤log^A X for any fixed A>0. Drop the angular arc test save the original L interval; keep Δ=1, W≤p^.02. The count of primes X<p≤2X with even one exact row is

* ≤X/(log X)^{2−o(1)} when W ranges over any **one dyadic band** per Q (all roots), or all primes W≤p^.02, or **when L is also required prime** even with all W;
* ≤X/(log X)^{3/2−o(1)} when W is arbitrary but one root per (Q,W) is specified independently of p.

These are upper bounds for the whole input set, not just for p in the six classes. In particular switching between the two P-roots and choosing W from all primes in §11.1 cannot provide universal coverage. This does **not** preclude a row for each hard prime if Q, W and the prescribed roots all vary unrestrictedly and L can be composite.

**Proof.** In §14.1 additionally require W|A (here A denotes the matrix entry) with W odd and coprime to Q. The determinant forces B²≡−Q mod W; prescribing z mod W prescribes B=Qz mod W. For ℓ^j exactly dividing W there are two choices of B mod ℓ^j if split, none otherwise. Each root costs a proportion 1/[ℓ^{j−1}(ℓ+1)]. Indeed modulo ℓ one root gives ℓ choices of C among ℓ(ℓ+1) matrices; as the modulus is lifted, a primitive first column e₁ in the null line lifts with one nonzero linear constraint per step since 2Fe₁ is nonzero mod ℓ. Its second-column completions to determinant one have constant multiplicity, and the original B root lifts uniquely. Thus the extra factor is bounded by ρ(W)/W, where ρ counts the admitted roots, ρ(1)=1.

Apply the same Bonferroni upper bound through order 100λ, now simply excluding ℓ|pA for ℓ≤y not dividing 2QW. This is necessary since A=QWP and P≫X^.97. The local deletion density is

    (2+χ(ℓ))/ℓ + O(1/ℓ²).

Indeed A=0 has ℓ(1+χ(ℓ)) choices of (B,C), and intersects A=C in at most two matrices. If L is also prime, recall C=2L; sieve out ℓ|C as well, increasing the numerator of the main term to 3+2χ(ℓ) with the same error. A vanishing survival factor only helps. Removing the primes of W from the sieve changes the reciprocal sums by o(λ) uniformly (split at log²X and use ω(W)≪log X for the tail). Therefore the weighted majorant per Q,W has main-term upper bound

    ≪ X log(2Q) ρ(W) / [Q W (log X)^{2+j−o(1)}],

with j=1 for the extra primality requirement, 0 otherwise. All moduli in (14) are ≤X^{.02+o(1)}, hence at most X^{.06+o(1)} residue classes each. The errors summed over W, Q, forms and truncated products cost ≤X^{.83+o(1)}.

For all roots, ρ(n)≤Σ_{d|n}χ(d) on odd n coprime to Q, taking ρ zero outside that support. This nonnegative majorant has sum ≪B log(2Q) for n≤B, by summing χ(d)⌊B/d⌋ and using periodic cancellation beyond the conductor. Thus the weighted sum of ρ(W)/W in a dyadic band costs (log X)^{o(1)}, as does the sum over primes by Mertens. For unrestricted W the cost is at most (log X)^{1+o(1)}. For a single prescribed root the Euler product for integers supported on split primes, by the same reciprocal sum as in §14, costs at most (log X)^{1/2+o(1)}. The harmonic cost in Q is (log X)^{o(1)}. This proves both bullets.

### 15.1 Which adaptive root choices can still pay?

**A simultaneous necessary profile, not a sufficient one (PROVED relative to §14).** Still allow Q through every fixed log power, all W and both last roots. For each fixed ε∈(0,1/2), outside O_ε(X/log^{1+c(ε)} X) input primes for some c(ε)>0 (constant may depend on the log power), **every** exact positive §12 row satisfies

    Z(p²+4Q) ≥ (2−ε)λ,         (1−ε)λ < ω(W) < (1+ε)λ.               (15)

Here Z uses the exclusions and cutoff of §14; ω counts distinct primes with no cutoff. The first is just the lower-factor-count side of §14 with b=2−ε: that half sums Q harmonically, and does not need γ<b log b−b+1. For the second, weight the sum of ρ(W)/W in §15 by t^{ω(W)}, t>0 fixed. Its upper bound from the Euler product over split primes is (log X)^{t+o(1)}, since the log has linear term Σ_{ℓ split}2t/ℓ. For either tail use t=1±ε respectively and divide by t^{tλ}, saving 1−t+t log t in the exponent relative to the all-W bound.

**Input-dependent prediction test.** Fix 0<η<log 2. A menu that inspects at most (log X)^{log 2−η} possible roots z mod W per Q,W still hits on at most O(X/log^{1+c} X) primes for some c>0, even with its list depending arbitrarily on

    p mod W²,  P mod W,  p mod M,  P mod M,

where M≤X^.01 is any modulus coprime to W fixed per Q,W and X. This allows knowledge of the actual remaining prime's residue; it does not allow selecting the list using the whole P or p, nor existentially choosing M after seeing the input. The partially paid root in §12 cannot cheaply be chosen first by such a rule, even if the second root can be obtained for free. This is a restriction on predicting the *first* root, not on checking the last congruence at a precomputed point.

Indeed, for each fixed reduced F in (14) work modulo Q M W². Impose Q|A and W|A as before, omitting primes of M in the small-prime sieve (a cost exp(o(λ))). The residues modulo QM give the outside information, including P=A/(QW) mod M. At W, conditional on W|A, all the possible B mod W (and hence z) are equiprobable by §15. This remains true jointly with **any** specification of A/W mod W and C mod W². To see it, lift any determinant-one pair of columns mod W to W². The first column v lifts uniformly, since completion multiplicities are constant including when the original second column is fixed mod W. The variation of A/W is the surjective linear form 2(Fv)ᵀ on the lift increments (up to translation), since 2 and det F are units and v primitive. Now shear the second column by j times the first: B mod W is unchanged; C runs through all classes mod W² as C+2jB+j²A, a permutation since 2B+(j+j′)A is a unit. Thus the list information, including p=A−C mod W², does not alter the conditional probabilities. This argument concerns uniform residue counting in the majorant (14), **not** a probabilistic independence assertion at p.

The cost in residue classes remains acceptable: levels ≤X^{.05+o(1)}, aggregate errors ≤X^{.75+.15+.02+o(1)} even after summing W. Hence on the typical W of (15) the §15 main-term upper bound is reduced by the fraction of the root set inspected, at most (log X)^{−η+ε log 2}. Take ε sufficiently small. This proves the test. In particular (15) points toward selecting the **whole** root vector jointly with P, not iterating a single supplied-W construction.

## 16. Exact second-root examples and decision

**Replay.** `ulimit -v 900000; timeout 8 uv run --offline --no-project python -B scripts/z104_complement_exact.py`. Single-engine EVIDENCE (trial division for small cases, explicit Lucas certificates in the large case; integer identities asserted). The small test checks (11) exactly, including both choices of sign on the remaining prime via a single square condition, for Q≤160 as specified in the script. Here W=1 is forced by size. On the positive side there is no hit at 3361,5569,9601,35809; at 169369 the hit uses Q=53, P=3671, z=1321, and at 1099249 it uses Q=17, P=76031, z=29401. Both have least nonresidue 11. At 35809, Q=3 gives the signed-only control with P=13729, z=4961 and third denominator −4401120900960. These successes were search-selected by reversing the norm identity, not predicted at typical targets. No new claim on finite verification of ES.

**Nontrivial prescribed W.** The following actual hard prime p≡121 mod 840 does take the exact second root:

    p = 40004405662231271131881481,    Q=197, W=3, z₀=2,
    P = 79766443076872510565357,     z = 93113484765311642117945.

For reproducibility the forward check takes p,Q,W, tries P≡5 mod 8 between 3^48 and 3^48+10^6 and forms the rounded z directly before checking both congruences. It gives the ordinary triple with denominators x=32742662178599023620680576, y=14399305679832630123445411, pxy/197. The example itself was generated by looking at split primes in that interval, taking actual roots and testing the resulting p; the interval is not a supply lemma. In particular this success is **inside** a thin method class by §15.

**Fixed-p pivot.** For any exact positive split with d the smaller factor in (11),

    (d+p)²+4Q = 4Q K d.

Thus K|((d+p)/2)²+Q; conversely a divisor d of p²+4Q already satisfying the residue and interval tests fixes K by this identity. In particular at every ℓ|W (ℓ odd) the root of −Q is read off from (d+p)/2. This suggests choosing the *factorization* of d first, rather than a menu of predicted roots at W. It is an alignment rule, not a way to force such a d.

**Decision / checkpoint.** Neither sign-selection nor better control on a fixed list of prime scales is the next lever. The survivor count is not a lower bound for (11). The arithmetic price is now visible even with all W for the least-negative choice. Remaining scope: adaptive Q beyond the small range of (13), many scales of composite W with all roots, and no primality on L. In that scope one would have to exploit the *actual* prime factors of p²+4Q, for instance by selecting Q after detecting a large structured divisor of this integer. A precise first screen: are there even enough prime factors to evade the high tail in §14 simultaneously with a central factor pair and the correct residue? Nothing here forces a hit at every p. F1–4: the positive and signed controls are separate (§10); the upper bounds concern only a Type I restriction at numerator 4 and use a prime sieve on inputs, not a transfer to squares, 8/p, composites or the restricted zero families. B6: only the **exclusion of a universal method** uses averages over p.

## 17. R2b: choose the label after the first factor, through a positive additive representation

Instead of trying prime scales, generate the two structured central factors together. Use **positive summands** at the fixed target

    p = m a d + n b c,   h=bd−ac>0,
    D = m d² + n c²,   E = m a² + n b².                           (17)

Then DE=p²+mn h². This is a diagonal quadratic form on two columns; no orbit action or rotation is used. D/p is a weighted mean of d/a and c/b. Take 1/3<D/p<1/2 for the challenge (a wider band than §12). Require 4|mn, Q=mn/4 and

    n h | a+d,   m h | b+c.                                      (18)

Writing v=(a+d)/(nh), u=(b+c)/(mh), x=av+bu and y=dv+cu gives

    p+D=4Q h y,  p+E=4Q h x,  4Qxy=p(x+y)/h+1.

The last identity follows by multiplying the first two, using DE−p²=4Qh². Hence the denominators Qhx,Qhy,pQxy are integral and pay 4/p. This is the Type I normalization; h=1 gives exactly the central/residue test of §13, with Q adaptive and not necessarily squarefree or odd. For h>1 the residue is modulo 4Qh, **not** 4Qh²; the square factor is accounted for in the final denominator. No claim that every central point admits this diagonal construction.

**Forward generation.** At p choose a,m first, then select n among the actual divisors of p+m a². Thus the product label Q is not prescribed before detecting this factor. For a given b one needs m|p+n b². The rest can be done without factoring p²+4Qh²: require

    b n v−a m u=1,   H=(p+m a²+n b²)/(mn),   x=av+bu | H.       (19)

Indeed the first equation follows from (18) and bd−ac=h. The divisibilities hold since p+m a²=m a(a+d)+n b c, and likewise on the other side. Then H=h x. Conversely, put h=H/x, d=nhv−a, c=mhu−b. If c,d are positive these give (17)–(18) exactly. Thus (19) is an actual last price, not just a label sign or root. The test for v runs one class modulo am, and only after the sum x is formed do we learn h.

**Pressure.** `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z104_complement_adapt.py`. This loop is exhaustive for (17)–(18) in this band at the displayed prime inputs. Indeed c/b<D/p<d/a gives b≥3, a²<3p/m. Since h≤a+d, (b−1)d≤a(c+1), giving d≤a and b<4+3c. Hence b≤4+√(3p/n), m≤b+c<3b/2, n≤2a, v≤2a/n. The determinant condition in (19) forces (ma,nb)=1. The loop guards use a superset of this range (in particular 3m≤5b, mu<3b); m≡2 mod 4 is impossible by 4|mn and coprimality. Single-engine EVIDENCE:

* At p=56809, (a,b,c,d)=(49,32,15,23), (m,n)=(47,8) gives h=1, Q=94, D=26663, E=121039. At p=13441, (38,47,21,17), (4,11) gives h=1 and Q=11. At 38329, (49,47,22,23), (23,12) gives h=3, Q=69 and denominators 30015,14076,26076751860. These examples were selected by producing candidate inputs first, then replayed by the forward loop; they show compatibility, not prevalence.
* No hit at 3361,5569,9601,35809 or 169369. At the last there is even an exact §16 hit, so the diagonal restriction is substantive. This is not a miss of the general central-factor test.

## 18. Force centrality at the fixed input, then select Q

**Different order of construction.** In (17) take m=4,h=1. Choose coprime odd b,c with b+c=4u and 3/7<c/b<12/25. First generate the large structured divisor pair, setting the *full* label only by the leftover:

    bd−ac=1,   n=(p−4ad)/(bc)>0 integral,
    D=4d²+n c²=(cp+4d)/b,    E=4a²+n b²=(bp−4a)/c,
    Q=(DE−p²)/4=n.                                               (20)

In particular the label can be recovered **after** the factors. One can first generate D,E directly by these two linear expressions on the Bezout line. The selected label divides p+4a² iff n|a+d since p+4a²=4a(a+d)+n bc and (n,4a)=1 when n<p (n is odd). The last price is not the primality of a complementary factor. Exactly,

    4n | p+D   iff   n | a+d.                                    (21)

Indeed p+D=4d(a+d)+n c(b+c), and (n,d)=1 by p prime. Similarly for E. Payment gives §17 with h=1. The mod-4 part already works, since n≡3 mod 4 by p≡1 mod 4, bc≡−1 mod 4. On the positive side there is no appeal to a signed factor pair, no summation over p, and no use of a pre-existing triple.

**Forced step (PROVED relative to Dirichlet GRH for choosing g, elementary once given).** At every sufficiently large hard prime p, let g∈[p^.01,2p^.01] be any prime ≡3 mod 4 with (g/p)=−1. Such a prime exists by the GRH prime number theorem with Dirichlet characters: the indicator on primes away from 2p is (1−χ₄)(1−χ_p)/4, all three nonprincipal sums have square-root times log² error, and the interval has length p^.01. The same unrefereed input as §10. Since (−p/g)=1 we can select g<u<2g with

    4p u²+1≡0 mod g.

Choose 6u/5<c< 5u/4 prime to 4u with neither c nor b=4u−c divisible by g. This gives the indicated ratio; there are ≫u^{1−o(1)} choices by inclusion-exclusion (error 2^{ω(4u)} and at most two further deletions). The relation bd−ac=1 has an integral line a=a₀+bt, d=d₀+ct, starting with 0<a₀<b, 0<d₀≤c. The following three conditions each select one class:

    p≡4ad mod b,  p≡4ad mod c,  a+d≡0 mod g.                     (22)

Modulo b, a is a unit and d moves with unit step, and conversely modulo c; b+c=4u is a unit modulo g. In the last class d≡1/(4u), a≡−1/(4u) mod g, so **also** p≡4ad mod g. Thus choose t in the unique class mod bcg immediately below the positive real root of 4ad=p. The real root is ≍√p/u and the step is O(u²g), so a,d are positive and comparable to √p. The derivative of 4ad at the root is O(u√p). Consequently

    g | n,   g | a+d,    g≤n≪u g √p,     4g | p+D, p+E,
    3/7 < D/p < 12/25 + o(1),    DE=p²+4n.

In particular the factors are central, n is genuinely outside the log-power restriction, and *all* residue tests on the selected negative-symbol g are paid. We do not know that the remaining n/g is a quadratic residue at p, let alone that it divides (a+d)/g. The use of g≡3 and the negative symbol fails on square inputs; (22) itself does not imply the mod-8 price. For F3 no composite extension is claimed; §17 gives F4 controls and §16 the signed comparison.

**Why only one lift matters.** Move back one full step J=bcg along that line. If a−bJ,d−cJ remain positive, n increases by

    4J[ac+bd−bcJ]/(bc) ≥ 4g max(ac,bd) > a+d.

Earlier positive representatives have even larger n and smaller a+d. Thus for each b,c the chosen t is the only one with a chance of payment. Even if one does *not* prepay g, use the same test with step bc instead. This is a genuine inexpensive forward sieve for (20), not a density lower bound. It also exposes a substantial height gap: the scale u g √p above exceeds even the necessary bound a+d by a growing factor.

**Exact complementary check.** Put T=bd+ac. Then

    pbc+1=T²+n (bc)²,      2bc(a+d)=(b+c)T+c−b.

The first follows from (bd−ac)²=1. In particular every prime factor of n already splits the displayed square test, but (21) needs the particular additive lift. For instance when (n,bc)=1 it requires (b+c)T≡b−c mod n, with the sign fixed. Squaring shows n|4p u²+1 is necessary in this coprime case (indeed (b+c)²(pbc+1)−(b−c)²=4bc(4p u²+1)). This explains the choice of g in (22); it is selected on the *correct* side of the sign. No implication back from the squared condition is used. Even without (n,bc)=1, expansion gives

    4p u²+1 = (a+d)(b²d+c²a)+4u² n bc

using (bd−ac)²=1. The factor (a+d), not the union of the two, must carry the residual n/g after removing the prepaid g.

**Actual payment and limits.** The same replay's `prepaid` loop imposes (22) first and uses the sole candidate t. In fact (bd+ac)²<pbc+1 determines the cutoff exactly. At 13441 the choice g=11 gives n=11. At the hard prime 709024801 the loop recovers g=19, u=33, b=91, c=41, a=19818, d=8929, then **n=323=19·17**, (a+d)/n=89. Both the prepaid and the unprescribed factor pay, giving (570678015,257118982,322095150597722907240510). EVIDENCE: selected by reversing (18) then checked forward without n or any answer supplied; g here is not restricted to the asymptotic interval.

**Effort assessment (elementary).** Despite this gain, (22) with a power-sized g cannot itself carry another universal forcing step. For any fixed δ>0, at X<p≤2X even the whole h=1 construction in §17 in its band 1/3<D/p<1/2 (in particular the §18 range 3/7<D/p<12/25 for large p, since c/b<5/11) can pay with max(m,n)≥X^δ at most O(X^{1−δ/2+o(1)}) inputs. Indeed a²<3p/m and c²<p/n by the cone inequalities. Thus ac≪X^{1−δ/2}. After choosing a,c the remaining b,d factor ac+1, and m,n are divisors of b+c,a+d. All choices together after a,c cost X^{o(1)} and p is determined. In particular the forced step with g≥p^.01 is confined to O(X^{.995+o(1)}) paid inputs. This is a restriction on the diagonal summands, **not** on arbitrary adaptive Q. Centrality and the actual class are compatible and demonstrably attainable, but no pressure toward ubiquitous payment follows.

**Decision / next pivot.** Retire this small-determinant basis as a universal candidate. Even allowing 1≤h≤X^κ in that last count just adds X^κ and replaces ac+1 by ac+h, so κ<δ/2 still fails. A real release would allow a mixed coefficient in the quadratic form, i.e. p=mad+j(ac+bd)+nbc with determinant mn−j², and force the required congruence by choosing j *after* obtaining the two summands. The immediate falsifier is whether the resulting label can move after fixing p and the large pair, without presupposing a solution. No claim for general p.

## 19. R2c: the independent mixed coordinate

Keep p fixed and let R have rows (d,c),(a,b), h=bd−ac. Write

    [D p; p E] = R [m j; j n] Rᵀ,
    p = m a d + n b c + (ac+bd) j,      DE−p²=h²(mn−j²).

Allow signed j. Use positive D,E≡−p mod 4, X=(p+D)/4, Y=(p+E)/4, p∤XY. In particular do **not** preselect a determinant label. Put F=4XY−p(X+Y)=(DE−p²)/4. Exactly F>0 and F|XY pay the triple X,Y,pXY/F. The determinant price is now tested in full, without assuming the sufficient but restrictive divisibilities of §17.

With all diagonal slots fixed and a,b,c,d positive, j is fixed by the displayed equation. Even cancelling ac+bd by dropping positivity forces a special line: for nonzero entries, up to positive scalings, exchanging and changing signs of columns (transforming the form accordingly), the rows must be (−A,B),(A,B) with coprime positive A,B, and the product of the scalings divides p. Indeed the ratios of the two first entries to the two second entries are negatives, so place the same-sign column second. A row scaled by p forces p|XY and is excluded here. In the primitive case p=nB²−mA², S=X+Y=nB², |X−Y|=AB|j|, F=A²B²(mn−j²). At payment F|S (since p∤XY), forcing A²|n and thus A²|p, i.e. A=1. This leaves just the fixed-S square-defect problem (the earlier §8 coordinates).

Grouping does not restore an axis either. With the frame fixed, hold both summands in p=a(md+jc)+b(jd+nc) fixed. Then D=d(md+jc)+c(jd+nc) is fixed. For the grouped split in the other direction E is fixed instead. For instance at fixed D in the central band of §21 the variable Y has F=DY−pX, and 0<F≤X+Y implies pX/D<Y≤(p+1)X/(D−1), an interval of bounded length. Thus a change of j with the action on one column fixed cannot supply a long final window.

**Actual release.** Undo *one entire diagonal summand*: keep the frame and m but let n compensate j. For h=1 the fixed datum is exactly

    b²D+c²E−2bc p=m,    b² X+c² Y=C=[m+p(b+c)²]/4.                 (23)

Indeed this is the (1,1) entry of the inverse change of basis, which is integral; conversely every integral X,Y on the line recovers a symmetric integral mixed form. Changes by (c²,−b²) in X,Y change j by 4bc (by j=(ac+bd)p−abD−cdE). So j is genuinely free before the final test. Other h≠0 with m fixed only give submenus of the corresponding line with h²m replacing m. This differs from fixing S or an endpoint. It also shows why the individual choices of a,d on the Bezout line supply no extra axis at h=1.

**Two shots per content (elementary).** On *any* integral affine line rX+sY=C, r,s positive coprime, there are at most two possible points **per g=gcd(X,Y)** even before testing the full divisibility, if one retains its necessary bound 0<F≤g². Indeed F|XY implies F|X+Y by p∤XY, hence F|X²,Y². Also g|C. Relax to g|X,Y, so the step is (sg,−rg). Then F as a function of the step number has quadratic coefficient −4rsg². At three ordered integers with positive F the middle value exceeds the smaller outer value by at least 4rsg² by quadratic interpolation. In fact only the first integer strictly inside each real endpoint of F>0 can survive. For the signed test −g²≤F<0 the same argument leaves at most one on each exterior side when the two endpoints are distinct (the outward drop per full step exceeds g²). Thus the apparently long interval of j has a **forward** selector with at most 2τ(C) positive shots: take each divisor g of C, determine a lattice origin by Bezout, and round at the two roots. In polynomial height this is p^{o(1)}, not an assertion of zero. It applies before imposing any congruence on the smaller determinant label. For the g² bound note explicitly that F|XY implies F|X² because F|S and X²=XS−XY, and likewise F|Y².

## 20. Does the same frame ever have two real exits?

**Yes, even with the same content.** Use a=2,b=23,c=11,d=1, fixed m=4782712 and hard prime p=9936826189441 (361 mod 840). Thus the first summand mad is fixed and only j and the compensating n change. We have C=2871742769944127=17·168926045290831, both factors prime. The selector at g=17 gives both

    j              n             X                Y              F
    −433837110     39353119739   3672253511038    7678683162025   17
     432986430     39198941639   3672357152983    7678230049720   17

Both satisfy 1/3<D/p<1/2. For each, the third denominator is pXY/17. `ulimit -v 900000; timeout 5 uv run --offline --no-project python -B scripts/z104_complement_mixed.py` (EVIDENCE, single Python engine with trial primality, exact endpoint square roots, multiplication checks, signed exterior controls). The script checks the entire line including the other three divisors g of C. It also checks a short auxiliary m-menu with g≤100. No X,Y,n or j supplied to the solver.

**Selection caveat.** This is a reverse-selected example, not a way to predict an answer at arbitrary p. In the equal-F case the second point comes from the same product DE=p²+4F by swapping the two remainders after taking c² out of D and b² out of E: D=c²r, E=b²s, D′=c²s, E′=b²r. Indeed (23) is unchanged. For reproduction here r=39277705971, s=39274279791. The construction used p=bc r−H with H=433421222 and H²+68=8bc·2363·r, so s=r−(2H−8·2363)/(bc), m=8bc·2363. This explains the two roots but does not reduce the price for even one of them.

## 21. Undo even the frame choice: can power-many late positions ever help?

**Theorem (elementary).** For N<p≤2N prime, allow *any* line b²X+c²Y=C with coprime b,c positive integers. Allow C,b,c to be selected after seeing p and even a solution. Write D=4X−p, E=4Y−p, F=4XY−p(X+Y). Call a line wide if it contains at least J≥6 integer points with 0<F≤10N, without any divisibility or sign test on the labels. For **all** such lines together, the number of input primes having an exact Type I point on some wide line with

    p/3<D<p/2,       bX≠cY

is ≪ N log^A(2N)/J for some absolute A (first N^{1+o(1)}/J below). In particular with J≥N^δ even finding **two** exact central points on such a line is restricted to a power-sparse set. The excluded case bX=cY is not a second-root conjecture: (23) already fixes X=C/[b(b+c)], Y=C/[c(b+c)], which still have to be integral and pay. The theorem does not show that ratio points are rare, nor that narrow lines fail. The two-shot result is per content g; the wide-line count uses only the much looser necessary size bound on the unnormalized F (for large p in the central band F≤X+Y<10N). It rules out gaining a power-sized late search interval on typical inputs while relying on any other point.

**Proof.** Set B=b+c, m₀=4C−pB²=b²D+c²E−2bc p, equal to m in (23) and to h²m before division for primitive b,c in §19. At payment D,E>0 and DE>p² give m₀>0. Along the line use the real parameter with step (c²,−b²). The derivative F′=c²E−b²D satisfies

    (F′)² = m₀²+4bc p m₀−16b²c² F.

Let R₀ be the magnitude of the derivative at either real root of F=0. At least J/2 of the wide-line points lie on one side of the vertex. At the one farthest from the corresponding root the distance t from that root is ≥J/2−1, and F=t(R₀−4b²c²t)≥t R₀/2 since we have not passed the vertex. Thus R₀≪N/J. It follows that

    m₀≪N/(bc J²),      |c²E−b²D|≪N/J.

At the exact point E=(p²+4F)/D≍p (indeed F|X+Y implies F≤X+Y, and solving 4XY≤(p+1)(X+Y) with X>p/3 gives Y≪p). Hence b≍c with absolute constants and bc≍B².

Now take g=gcd(X,Y), U=X/g, V=Y/g. We have g|F, F|g², F|X+Y. Put l=F/g, e=g/l, k=(X+Y)/F and T=bU−cV≠0. Directly

    U+V=lk,  4eUV=pk+1,  m₀ k=B²+4eT².

The last identity follows from C(X+Y)−(bX−cY)²=B²XY. Since e l² k=X+Y≪N we obtain

    e l |T| ≪ N/(BJ).                                              (24)

In particular B≪N/J. For each B,e,l,T, m₀ must be a divisor of B²+4eT², giving only N^{o(1)} choices and fixing k. Then BU=c l k+T fixes c modulo B/gcd(B,lk) if soluble, giving at most gcd(B,lk)≤gcd(B,T) choices in 0<c<B. This last inequality uses solubility. Now b,U,V and p=(4eUV−1)/k are determined. For fixed B and T the number of e,l is at most N^{1+o(1)}/(BJ|T|) by (24). The remaining cost is

    Σ_{1≤t≪N/(BJ)} gcd(B,t)/t ≤ τ(B)(1+log(O(N)+2))=N^{o(1)},

by summing over divisors of B. Sum the resulting harmonic bound over B. This proves the subpower-loss estimate, with no restriction on the size or factorization of the free datum C.

**Log-power loss suffices.** Here are details so even sufficiently long polylogarithmic intervals are covered. Write R=C₀N/J with C₀ an absolute constant large enough in (24). Allow both signs of T, put t=|T| and split off d=gcd(B,t), B=du, t=dv. Counting l trivially up to R/(d²uve), and retaining the actual divisor count for m₀, bounds the population by

    ≪ R Σ_{d≤√R} τ(d²)/d · Σ_{u,v,e≤R} τ(u²+4ev²)/(uve).

The first harmonic sum is log-power. In a dyadic box in u,v,e let M be the largest upper endpoint, fixing the other two arguments. For clarity write the resulting polynomial as content times a primitive linear or quadratic A₁t₁^i+A₂, i=1 or 2. Its value w is positive, ≤5M³, and the divisor counts of the content and of A₂ are bounded by fixed powers of divisor counts of the other two arguments times an absolute constant.

For M≥5 one has τ(w)≪Σ_{h|w,h≤M}τ(h)^9: discard prime factors >M (at most four with multiplicities), and pack the rest greedily into consecutive blocks of product ≤M. Adjacent blocks have combined product >M, so at most nine blocks occur since w≤M⁴. Use submultiplicativity and the largest block divisor count. For h≤M with a root of the primitive polynomial, A₁ is a unit mod h; the number of roots is ≤2τ(h)√gcd(h,A₂) by the prime-power square-root count (linear is easier). Thus summing over the long variable costs at most

    ≪ M Σ_{h≤M} τ(h)^10 √gcd(h,A₂)/h ≪ M log^{O(1)}(2M) τ(A₂)^{O(1)}.

For the second bound sum over divisors r|A₂, r|h with weight √r and use τ(rj)≤τ(r)τ(j), and the elementary fixed divisor moments from the Euler product and Mertens. Reinsert the content and sum over the other two variables by the same moment bounds (the unweighted sum up to H is bounded by H times the harmonic sum). Divide by the box volume for the harmonic weights. Summing the O(log³(2R)) boxes proves the log-power assertion. Bounded R or M costs only constants. ∎

**Scope and decision.** This does not exclude arbitrary affine slopes from §19's selector by the stronger §21 estimate: that estimate requires a ratio of squares. It includes the mixed-coefficient release even if one chooses the frame adaptively: common factors of b,c can be removed from (23), and the actual j steps give a subset of the primitive line. For central positive hits the numerator 4 and content are used exactly; the signed controls in §19 are not transported. The standard F1 obstruction is still Type I at odd squares, not the linear identity; nothing here proves a numerator-8 implication. F3–4: no composite reduction or claim on the restricted zero lists. The count over p only rules out a method relying on wide lines; no average-to-prescribed-input inference.

**Final bridge.** A fixed-input selection of C,b,c and a divisor g|C whose rounded endpoint actually has F>0, F|XY would solve ordinary ES at that input; supply for every remaining hard prime would suffice. The mixed entry with both summands fixed is either pinned or a fixed-sum problem. After releasing one summand its two possible exits per content really can both pay, but power-many raw alternatives on a line are unavailable at typical non-ratio payments, and the ratio point has no remaining j-choice. Neither a rule selecting the right content on narrow lines nor a mechanism forcing the ratio point was found. Retire this lane; the adaptive large-label full-root problem of §16 remains open.
