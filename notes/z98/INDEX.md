## §0
Result: A wrong-sign mixed arc split has a smaller numerator and forces p≤k²+k³/12; §7 forces a nonzero offset progression but every last-mark offset can miss at 2521, and the fixed-end shell test (Type II either slot, Type I squared slot only) misses at 285121. Label: CERTIFIED (§§9–11 misses at 2521 and 285121, Python and independent Opus replay); EVIDENCE (other single-engine checks), PROVED (elementary algebra; §4 also Chebotarev, §7 sign supply relative to Burgess–Vinogradov and Pólya–Vinogradov, §10 supply relative to Dirichlet)
Scope: At fixed primes 1 mod 8. This tests a proposed sufficient mechanism for ES, not ES itself.
Review: cross-model (Opus `data/z98/xreview/REVIEW_INDEX_OPUS.md` on f8459c6d1, §§1–5; `data/z98/xreview/REVIEW_INDEX_R1B_OPUS.md` on 5389a50ee, revisions and §§6–8; `data/z98/xreview/REVIEW_INDEX_R1C_OPUS.md` on 229abe7ee, §§9–11; O1–3, S1, P1–2 and Q1 addressed; `data/z98/xreview/REVIEW_INDEX_R2_OPUS.md` on 0778bd397, §§12–13). This note ends at the reviewed R2a checkpoint.
Triage: METHOD-CX (§§9–11); otherwise NULL
STATUS delta: none

## 1. Boundary index on the open rectangles

Keep p prime, 1 mod 8. Use the negative inverse pairs of `notes/z91/AMPLIFY.md` §13, not the trace over already-formed words. Let N be the set of numbers in (0,p) with Legendre symbol χ negative. Write

    x,y in N, xy=pg+1,  x<y,  d=gcd(g,x+1)=gcd(g,y+1), h=g/d.

There are (p−1)/4 rows since neither fixed point of inversion is negative. The boundary h=1 pays: for g>1 put j=(x+1)/g, k=(y+1)/g. Both are ≥2 since g<x,y, and p=gjk−j−k, χ(x)=−1. Use the numerator-four five-slice theorem `DEDEKIND_ES.md` Thm 4.5; for g=1 the boundary criterion there (Cor. 4.6). Conversely a negative length-three word has inverse pair gj−1,gk−1 with g dividing both increments; length two gives g=1. Thus boundary nonempty iff λ(p)≤3 iff the five X/e-slices hold (`DEDEKIND_ES.md` Cor. 4.6). This is sufficient support only, not a necessity statement for ES.

On an unpaid row (h>1) put **all** marks

    i=1,…,h−1,   s=iy mod h,   a=⌊xs/h⌋,   b=⌊yi/h⌋.

Then 0<a<x, 0<b<y, a+xb=pdi. Indeed h|xy−1, so xs has remainder i, and yi remainder s. Since χ(−1)=1, exactly one digit m among a,b is negative in character. Point to the row containing m. Orientation reversal just permutes the marks via i→s. In the cyclic group of labels a+xb modulo pg these are precisely the nonzero multiples of the CRT mark of z91 §13: the latter has i=−((x+1)/d)/p mod h, a unit. The endpoint version uses only i=±1 or s=±1 mod h.

For a proposed family of marks, erase the boundary, then repeatedly erase any row pointing to an erased row. Empty remainder implies ES by following decreasing erasure times from *any* row. Conversely any nonempty remainder is closed under the chosen digit steps; the sought assertion is that **no** nonempty closed interior is possible. This asks for at least as much as λ(p)≤3 and does not follow from the one-way graph saturation of `notes/z83/ES_JUGULAR.md` §1 (different arrows). In particular nothing so far forces a diagonal. The tie is g|x+1 for the actual inverse pair, not just χ(x)=−1.

## 2. First test

Single-mark descent already cycles at 73: x=17, y=43, g=10, d=2, i=2 gives (a,b)=(3,17), returning to the same row. The four endpoint rule clears all rows at 73,193,409,577,2521,3361,5569,21841 (EVIDENCE; replay `ulimit -v 1000000; timeout 30 uv run --offline --no-project python -B scripts/z98_index.py`). For unprefixed lines the columns are prime, number in single-mark remainder, number in endpoint remainder. The `all` lines check all marks on nine small primes (empty remainder); `control` runs a separate complete sorted-denominator test at 11,17,131,241 and returns one triple at 4 and None at 8 for each: x lies in (p/k,3p/k] and y in (1/R,2/R] for residual R=k/p−1/x, then z is determined. Independent Opus replay in the review, §2. More marks only enlarge the erased set; empty endpoint remainder already implies empty all-mark remainder. A closed remainder would refute that rule as an all-starts descent, not disprove ES. The endpoint rule and all-mark rule should be distinguished: the latter gives a size-to-height implication which the former lacks.

## 3. What a closed interior costs

There is a literal integer index: form the directed matrix L on the interior with diagonal contribution h−1 per row and subtract one in column j for each mark going to an interior row j (including self-arrows). Its determinant counts choices of one arrow per interior row with no interior cycle. Indeed expand multilinearly in the rows; each choice gives a matrix of row differences (just a unit row if aiming out), singular on cycles and unit triangular after ordering by distance to the boundary otherwise. Thus det L>0 suffices and is equivalent to empty remainder: decreasing erasure times give one such choice, while a nonempty closed interior traps any choice. This is not a trace excess of a count of existing witnesses. But positivity still needs independent arithmetic; the determinant alone gives none.

**Size and contraction.** Suppose a nonempty interior W of r rows is closed under all marks. Then h≤4r−1 at every row. Indeed the selected negative digits lie among the 2r coordinates, and never equal their largest. Each occurs at most twice from a single row since the lists a and b are separately injective. At the row with smallest first coordinate x, all selected digits must come from the b list: a<x cannot occur among these coordinates. Here h≤2r since b<y. In fact no singleton can be closed even for the endpoints. At such a singleton every selected b must be x, hence i=1 and h−1 must coincide. But h=2 gives y=2x+1, so p divides (2x−1)(x+1), impossible for y<p.

**Height two pays or moves to odd height.** Any arrow from a row of h=2 to another row of even h yields a Type II solution at the source. Write x=du−1, y=dv−1. Since g=2d, d is even and u,v odd by the gcd definition. In fact d≡0 or 6 mod 8 (Opus O1). We have 2p=duv−u−v, so 2p≡−u mod x. If d≡2 mod 8 then x≡1 mod 4, (u/x)=(−1/u) by reciprocity and (−2/x)=(−1/u) by x≡2u−1 mod 8, contradicting (p/x)=−1. For d≡6 mod 8 both digits (x−1)/2,(y−1)/2 are even, giving odd g at the target. For 4|d the source always pays: each odd prime l|u has (l/x)=1 by reciprocity since x≡−1 mod l and x≡3 mod 4. Therefore −1=χ(x)=(p/x)=(−2/x) (Jacobi), giving x≡7 mod 8, hence 8|d. Put e=d/8, X=euv. Then 4X−p=(u+v)/2 and the denominators are X, 2peu, 2pev. This argument does not assume that reaching the boundary is necessary. For example p=577 has h=2 with d≡6 mod 8 (x=89,y=389); one may not infer the extra factor of four from h alone.

## 4. A short-loop obstruction without weights on solutions

**Lemma.** Such W forces a quadratic A z²+B z+C with integer coefficients of absolute value ≤(8r)^r, A>0>C, having a negative-character root modulo p. Moreover all simple directed cycles in W based at a row share the *same* negative root there (using consistent orientation). In particular for fixed r and sufficiently large p (depending only on r), any two simple loops based there have a common root over the algebraic numbers.

*Proof.* Take a simple directed cycle of length l≤r. For its row choose as source coordinate c whichever of x,y gives the selected negative digit. The digit is (t c−w)/h with 1≤t,w<h by the exact remainders in §1. The source coordinate of the next row is this digit or its inverse mod p. Thus in z=−c the transfer matrices are

    [t w; 0 h]   or   [0 h; t w].

Choose the start coordinate consistently; for loops based in a prescribed orientation use a swap at the start if needed (or conjugate the product by inversion). At least one inversion occurs since the digits strictly decrease the chosen coordinate otherwise. The product [a b; c′ d′] has positive off-diagonals: after the first inversion applied to a triangular prefix, both off-diagonals and the bottom-right entry are positive and remain so under further left multiplications. Its entries are bounded by the product of maximum row sums, ≤(8r)^r. Hence c′ z²+(d′−a)z−b vanishes at the starting z, which has negative character since χ(−1)=1. Changing the starting coordinate to its reciprocal interchanges the diagonal and off-diagonal entries within their respective pairs. Two such polynomials sharing a root mod p have resultant divisible by p; the absolute value of the four-by-four determinant is at most 24(8r)^(4r). This proves the last assertion. ∎

**Consequence (relative to Chebotarev).** For each fixed R there are positive-density primes 1 mod 8 on which *every* nonempty interior closed under **all marks** has size >R. Take primes splitting completely in the finite Galois closure obtained by adjoining the eighth roots of unity and the square roots of both roots of every polynomial in the lemma's box with r≤R. Exclude the finitely many primes dividing the leading or constant coefficients. All their roots mod p are then nonzero squares, excluding W. This cuts off small closed components without testing any actual payments. It does **not** give ES on that family: a large closed component is still possible. In particular the entire negative permutation would be closed in the absence of a boundary, and the height bound becomes vacuous then. The simple-loop argument is not a bound for unrestricted loops.

## 5. Screens and remaining issue

| test | scope |
|---|---|
| F1 odd squares | The nonempty negative inverse set has no analogue for the Jacobi symbol of an odd square. |
| F2 C-even zeros | No restriction to even C or to (★). The word exit specifically uses numerator 4; §3 gives 8∣d, not 16∣d. |
| F3 composite zeros | No implication for the 285 composites in `data/z58/screens/`; primality enters the row count and inversion arguments. |
| F4 prime zeros | Tested e.g. 409,577,5569. No predicted positivity for either (★) or the restricted 𝔊* count; other cases not inferred from the sample. |

B1–6: the full index grows with p; §4's bounded loop exclusion is **only** a finite field restriction for fixed R. No p-average, scale estimate, divisor pigeonhole or signed reflection is used. It is the moving divisibility in §1 that makes a boundary pay. The signs in §1 alone are numerator blind: at 241 the same empty-remainder calculation can only yield 4/241, not 8/241 (and 131 is outside the prime class). This is not a parity fit on a feature dictionary (`Z62_PARITY.md` §§3–4.5), an involution on swap-closed solutions (`Z62_PARITYF.md` §3), or a relation on Euclidean loops (`Z63_EUCLID.md` §6). Unlike `notes/z95/INTERIOR.md` §10 the missing inequality is a nonsingularity assertion on the interior, not a second fixed point of a rounding map.

The open issue is an arithmetic contradiction to a *large* closed interior. One possible next test is to force two inexpensive return paths with incompatible projective fixed points using the many marks at a high row. The price is multiplicative in the heights along the paths, not just their lengths; once the resultant can be ≥p the complex-root obstruction no longer follows.

## 6. R1b: the cone changes sign, and an exact return price

Instead start at the least positive nonresidue q and aim for **one** exit. Assume its row is not on the boundary. In §1 take x=q (the other coordinate y is larger by minimality and since N has no fixed points). Every mark produces

    a+qb=pR,  R=di<q,  1≤a<q,  χ(a)=+1,  χ(b)=−1.

Thus the first transfer into b has z=−b represented modulo p by the **positive** rational a/q. This is different from the starting values −q and −1/q. After this first step, for each subsequent arrow take the primitive §4 matrix (divide out gcd(t,w,h)), charging the maximum row sum of that matrix. If the product of those costs is H then either orientation of the last row has z represented by A/B with 0<A,B≤qH. Indeed all subsequent matrices have nonnegative entries and no zero rows, including the free orientation switches, and the reductions have nonzero denominators mod p. Thus to reach a row containing an integer m, one must have

    p ≤ A+m B ≤ (1+m)qH.

Even an isolated short return to q costs at least p/(q(q+1)). Two loops through this base need not give an incompatible resultant: their common root −q mod p is known from the outset. The first step and this cost lower bound do not require simultaneous failure at *other* rows.

**A constructive family of returns (elementary).** Write w for the inverse of b, D=gcd(b+1,w+1), G=(bw−1)/p, so D=gcd(G,b+1). The latter equality follows in both directions from bw−1=pG and p∤b+1. Define

    S=(q+aw)/p,   K=D/gcd(D,S),   J=min(⌊(b−1)/(Ka)⌋,⌊(w−1)/(Kq)⌋,⌊(G−1)/(KS)⌋).

Then S is integral by inversion and 1≤S≤a (q<p). Moreover D|R+S, by adding the two equations modulo D. Thus K<2q. At the second row in orientation (w,b), use the digits (Lq,La). They are legal §1 marks **exactly** at

    L=Kn,    1≤n≤J.

Indeed their base-w value is LpS, which must be a positive multiple of pD strictly below pG. The two box conditions and LS<G give precisely the upper bound. The last condition matters: at p=2521, q=11, a=2, L=114 gives the forbidden top corner (1254,228). Conversely these tests identify an actual mark by division with remainder, also if the second row is oriented in reverse order. Thus for every such n one can reach the negative coordinate

    m=Lq if χ(L)=+1,  m=La if χ(L)=−1.

This explains the degeneracy of the short return: L=1 can just invert the first operation, by the congruence −a/b=q. It need not be allowed. The arithmetic costs are not counting arbitrary multiples as free. In fact J≥⌊(p−3q)/(2q³)⌋: for 1≤n≤(p−3q)/(2q³), both Lq and La are ≤p/q−3, whereas b,w≥p/q−1, excluding the top corner too. This gives many actual arrows for large p, not many solutions. In fact for p≥2q³+3q every such first-step child fails the *boundary* test: J≥1 implies G>KS≥D, so its height G/D exceeds 1 (Opus P2). This need not rule out either full type.

## 7. A forced offset, not just rescaling

**Theorem.** Take the **last** first mark i=h−1 at q, so R=g−d. Let F=gcd(D,S)=gcd(D,R). Then F<R. For p≥8q³ there is an arithmetic progression of at least ⌊p/(8q³)⌋ legal second marks with digits (e,c) satisfying

    q c − a e = p F,       e ≡ c mod D,        q ∤ e.

The e coordinates start in [1,Kq] with step Kq, K=D/F, and c advances by Ka. For all sufficiently large p, each of the two signs appears on the e coordinates of this prefix with proportion 1/2+o(1). In particular there are negative arrivals e **not divisible by q**, in a prescribed progression derived from q itself. No positivity assertion for an ES count is made.

*Proof.* First classify the whole rectangle at (w,b). An interior mark (e,c) satisfies 0<e<w, 0<c<b, excluding (w−1,b−1), and pD|e+wc. Conversely those conditions suffice. Modulo p the last divisibility is exactly q c−a e=pℓ for an integer ℓ since aw≡−q; modulo D it is e≡c since w≡−1. Necessarily −S<ℓ<R. Since q−a≡pS mod D, gcd(q−a,D)=F and F|ℓ. For any such ℓ the integral solutions of the two displayed tests (with ℓ in place of F) before applying box bounds are one progression with step (Kq,Ka). Indeed gcd(a,q)=1, so the equation has solutions differing by (q,a); the congruence requires solving a linear congruence of coefficient q−a modulo D, possible since F divides e−c by the equation modulo F and gcd(q,F)=1 (F≤S≤a<q). This gives §6 at ℓ=0. In particular there are no hidden real-lift assumptions.

If F=R then R|q−a, so (q−a)/R is a positive representative of −p mod q by a+qb=pR. Write U for the least such representative. Then gU≡1 mod q by qy=pg+1. Neither gU=1 nor gU=q+1 is possible: either gives g|q+1, the initial boundary. Hence gU≥2q+1 and R U≥gU/2>q since h≥2. Contradiction. Thus ℓ=F is allowed, and its e satisfies R e≡−F mod q since a≡pR. In particular e is not a multiple of q.

At this positive offset take the first positive e and the stated prefix. Throughout it e≤p/(4q), whereas w=(pS−q)/a≥p/q−1, and

    q(b−c)=p(R−F)−a(1+e) ≥ p−q−p/4 > q.

Thus the points are legal and stay off the forbidden corner. Finally Kq<2q²<p, so the Legendre sum in this progression is an interval sum multiplied by a sign. Pólya–Vinogradov gives O(√p log p), smaller than the prefix length by q≪_ε p^{1/(4√exp(1))+ε} (Burgess–Vinogradov least nonresidue bound; cf. `notes/z86/ESCAPE.md` §7). Here 3/(4√exp(1))<0.455<1/2, so take ε small enough; the threshold is unstated and may be very large. This concerns the one prescribed prime and signs, not divisors. ∎

## 8. Bridge and pivot

For an arriving negative m accept h(m)=1, or for either k=m or its inverse with k≡3 mod 4 accept opposite divisor residues in M=(p+k)/4 or M=(pk+1)/4. Indeed divide the divisors by their gcd (a unit mod k) to get u,v with uv|M and u+v=kt. With r=M/(uv), the triples are respectively (M,prut,prvt) and (rut,rvt,pM) by direct substitution. This is the two-type test from `Z62_PARITYF.md` Prop. 1.5, not a claim that every successful ES label has negative character. A payment anywhere suffices; no erasure of other components is needed.

**Failed sharpenings (EVIDENCE, exact single-engine).** At p=529489 and 1714729 (both 289 mod 840), q=17, h=2,d=6 and a=8,R=6,S=1,D=K=7,F=1. Neither the start nor the intermediate row pays by this bridge. All ℓ=0 marks fail even allowing both types (J=556 and 1801 respectively). At 529489 even all 556 points of the guaranteed offset ℓ=F=1 fail. The first point on ℓ=3 gives e=59 and Type II with M=132387, (u,v)=(44129,3). At 1714729 even the first legal point of **every** offset fails. But on the forced offset ℓ=1 the fifth point e=99+4·119=575, c=101137, gives Type I with M=246492294, (u,v)=(3866,159). The initial q support has genuinely changed. Replay from the root:

    (ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z98_index_rays.py)

**Decisive missing step.** For primes in the six Mordell classes, proving a payment somewhere along these paths, including a direct exit on a starting or intermediate row, would prove ordinary ES together with the classical complementary classes and scaling. A large-p-only proof would still need a threshold and finite check. Nothing forces either opposite-divisor test or the HJ boundary so far: the signs supplied in §7 merely select which coordinate to try. A falsifiable next test is to allow **all** second marks with ℓ≥0 of the last first mark, together with the starting and intermediate rows (not just ℓ=0,F, which already fails above). This restricts both the row labels and the corresponding levels independently of any solutions, and is only a sufficient proposal, not an equivalent reformulation of ES. The intended pressure is that for every negative e on these progressions simultaneous failure forbids opposite divisors at *both* levels whenever e≡3 mod 4, and similarly for c when negative. It remains to couple these restrictions across offsets. A further sign or coverage count is not such a force.

**Screens.** §§6–8 use q and the prime inverse permutation (F1, F3), both full tests with 4 not 8 (F2, §2 controls), no restricted-line prediction (F4). The offset and all costs vary with p (B1). The residue test modulo k is the unresolved tie (B2). Many marks are not many hits, and no small-factor cover or inference from a p-average is made (B3–6).

## 9. R1c: simultaneous failure occurs, even with both offset signs

**Counterexample to the §8 pivot test** (CERTIFIED, Python and independent Opus R1c §2 replay). At p=2521≡1 mod 840 the initial data are q=11, y=1146, d=1, h=5. The last first mark has a=8, b=916, w=944, D=7, G/D=49. Neither the start nor this child pays. For j=1,…,48 divide 17647j by 944 to obtain quotient c and remainder e. At offsets −2,…,3 the counts are respectively 4,8,12,12,8,4. **No** resulting negative digit pays, including the inverse-coordinate options at every row. The same §8 replay command now includes `last_test(2521)`. This is not a failure of ES or of the all-starts graph. Indeed the earlier first mark a=4 has a central ray paying Type II at 55, as in the replay. Nor does 2521 meet p≥8q³ of §7; an eventual assertion isn't refuted. Simultaneous failures here preclude forcing an exit for *every* hard prime solely by contradicting that offset pattern. I dropped this prescribed path rather than add more marks. The failure also illustrates a real asymmetry: a negative label 29 can be hit at the earlier a=6 (j=51 gives e=29,c=245) and be absent at the last a=8; the slopes are not interchangeable.

## 10. Separate pivot: spend a charge on either end of a positive form

Use the II₁ form of `notes/z84/GEOM_LATTICE.md` §§2,14 but leave an integral positive error E, minimized globally at the given prime. Require

    Y≡3 mod 4,   p=4AB−EY,   A+B=uY,   A,B,u,E positive.

Then E≡1 mod 4. Set U=4uA−E, V=4uB−E. We get **three** simultaneous factorizations

    UY=p+4A²,   VY=p+4B²,   UV=4pu²+E².

In particular U,V are positive and 3 mod 4. Conversely any Y≡3 mod 4 dividing p+4A² supplies an actual charge, by taking U its cofactor, E the least positive residue of −U mod 4A, u=(U+E)/(4A), B=uY−A=(p+EY)/(4A)>0. Such data exist: choose a prime Y≡3 mod 4 with (Y/p)=−1 by Dirichlet and CRT; (−p/Y)=1. Choose 1≤A≤(Y−1)/2 solving (2A)²≡−p mod Y. Thus a least E exists and is ≤2Y−5. At its minimum, for both i=A and i=B **every** divisor Z≡3 mod 4 of p+4i² satisfies [−Z] mod 4i ≥ E (positive representatives), by putting the complementary divisor in the Y slot. This retains whole factors, not just signs. E=1 pays directly by §8 at level Y; conversely the E=1 restriction is precisely the II₁ form. Minimum E>1 is quite possible, compare the zeros in `data/z84/geom_lattice/m1_2_1e8.txt` used to choose controls.

**Attempted correction.** Test the full opposite-divisor conditions of §8 directly at U,Y,V and EY (irrespective of character or size). Independently try to change the gap, keeping just A or just B of any minimum-charge witness. For example keep A and change B to B−v=d c, where v is signed and d,c>0. To get a Type II triple at the new level k=4Adc−p ask for A+c=t k with t positive. The exact correction equation is

    (4Adt−1) v = (dtE−u)Y − (d−1)A.

This follows by substituting k=EY−4Av. An integral v with B−v a positive multiple of d suffices: k is positive by A+c=tk and §8 gives (Adc,pdAt,pdct). Start with d=E to move the error into the denominator, then allow d completely free. At fixed d this is equivalent to looking for a divisor f≡−1 mod 4Ad of p+4dA²: f=4Adt−1 and fk=p+4dA², conversely such f gives k and c=(p+k)/(4Ad) positive integral since f≡−1 mod 4Ad. Thus the price at fixed d cannot be dropped. With d free the test has to defeat **every** solution retaining that end, not just this formula at one t.

## 11. Direct tests and bridge

CERTIFIED (Python and independent Opus R1c replay). `scripts/z98_index_defect.py` enumerates **all** witnesses at charges 1 and 5 for the indicated primes: take A≤B, so p≥(4A−2E)B by Y≤A+B, whence A≤⌊√p⌋+E. Enumerate divisors Y of p+4A² and test B and u exactly. At each prime the minimum is 5, and neither type's opposite-divisor test succeeds at any of the four synchronized labels of any minimum witness.

* At 7681, (A,B,u,Y)=(2,987,23,43) repairs with d=5,t=1,v=2. This changes the level from 215 to 199, giving (1970,76810,7565785).
* At 225289 all d=5 repairs at either end fail. But A=8 admits c=587,k=119,d=12 (t=5), paying.
* At **285121**, even d free fails at both ends of both minimum witnesses, (A,B,u,Y)=(16,4514,6,755) and (171,419,2,295). The exhaustive free test for retained i runs through c≤(p+i)/(4i−1) by 4idc−p≤i+c, all k|i+c, and asks for 4ic|p+k. No narrowing to coprime or ordered endpoints is used.

**Allow Type I at the retained end too.** For i one of those four endpoints test all positive d,b with k=4dib−p>0 and k|4di²+1, the other shell test of `notes/z84/GEOM_LATTICE.md` Thm 1. This keeps i in the squared slot only; the linear slot k=4dbi−p, k|4db²+1 is untested. In the replay the witness tuple order is (A,B,u,U,Y,V). Use the identity

    b(4di²+1)=i k + (pi+b).

Thus k|pi+b is necessary, with no division by b and no coprimality assumption. Therefore b≤p(i+1)/(4i−1) and p<4dib≤p(i+1)+b. At **285121** every candidate throughout these bounds fails k|pi+b for each of i=16,4514,171,419. This rules out the other shell too, not arbitrary appearances of i elsewhere in a parametrization.

Replay: `(ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z98_index_defect.py)`.

**Scope and pivot.** The §8 prime-class bridge still applies: an exit per hard prime is enough for ordinary ES. The proposed correction at a global minimum is refuted, not just unproved. It fixes a coordinate even after allowing both types at the associated levels. It is not a counterexample to ES, an eventual disproof, or a test of all Type I solutions. F1 uses nontrivial χ at the constructed prime Y; F2 the formulas pay 4 only; F3–4 no composite or (★) inference. B1–6: unbounded search at one p, no average or density transfer; the exact divisor f and the k|i+c condition locate the unpaid tie. A genuinely different step would need to break both end constraints, not just vary the subfactor d. A concrete falsifier for any suggested simultaneous-minimum law is to require a constructed payment at **285121** while respecting the two displayed triples of factors; using 7681 as the only test misses this issue.

## 12. R2a: first release the ends, then change the mechanism

If we replace 4AB in §10 by 4DAB and minimize E with **all** D, the minimum at a hard prime is trivially either 1 or 5. Take Y=3, A=1, B=2, D=(p+15)/8 and u=1. The Type I version 4DAB=pEY+1 has the same seed with D=(15p+1)/8. A strict decrease in either gives ES by §8 (and if every level fails the minimum is 5). This alone would just assume a solution. But consider how the minimum can be broken at the *same* inventory by a different pair: put M=(p+15)/4 or (15p+1)/4. When p≡1 mod 16 both are divisible by 4 (for p≡9 the argument below need not apply). In either inventory on that subprogression, a prime factor outside {1,2,4,8} mod 15 forces a payment at 15. Indeed those four residues are ⟨2⟩; multiply the factor by 2 to an exponent in [−2,2] to reach −1 modulo 15, using opposite divisors as in §8. Conversely if all factors lie in that subgroup there is no payment there. This is just a small-window instance of the budget principle (compare `notes/z84/BUDGET_MULTI.md` §§2,6).

At 285121, M=71284 has factor 71≡11, so 71·4≡−1 mod 15. Taking u=284,v=1,r=251 in §8 gives a full Type II exit changing both ends. This does not link the six factors of §11 globally: at 1201 the two M are 2⁴·19 and 2³·563, with all factors in the subgroup, even though there are ordinary solutions elsewhere. A fixed inventory is not a descent principle (B1). I switch to a different global constraint below.

## 13. R2a: a minimum mixed arc, no fixed ends

Work on the circle modulo 4 as in `notes/z92/ADVERSE.md` §1 but forget orientation in one summand. Require p prime, 1 mod 8. For any 3≤k<p, k≡3 mod 4 put d=(p+k)/4. Seek the **least** such k with

    k/d = 1/n + |p/e − 4I|,     n,e positive integers, I≥0 an integer, p∤e.      (13)

The left side is 4−p/d, strictly below 2. Thus there is at most one possible nearest integer I to p/(4e) in an actual split. A positive sign p/e−4I>0 immediately gives ES: divide by p and scale all three denominators d,pn,e by I+1. The condition p∤e deliberately seeks Type I. **Unconditional start.** At every hard prime (indeed p≡1 mod 24, p>4) there is a wrong-sign split at k=p−2. Take d=(p−1)/2, e=(p−1)/6, n=(p−1)/4, I=2. Then k/d=2−2/(p−1), 8−p/e=2−6/(p−1), and the difference is exactly 1/n. Thus the minimum exists without using any solution or any signed-reflection assertion.

**Global restriction (elementary).** Under failure of ordinary ES, *every* split (13) has I≥2 and supplies a smaller positive numerator z=4Ie−p≡3 mod 4 with Iz<k. Moreover

    p ≤ k²+k³/12.

Indeed write g=gcd(d,e), d=gD,e=gE, (D,E)=1. In a wrong-sign split

    C=kE−zD = p(D−E)−4(I−1)gDE = gDE/n > 0.

Since p∤DE, C is coprime to DE and hence C|g. For I=1 this would require p|g, impossible. Substituting d=(p+k)/4 and e=(p+z)/(4I) gives

    (k−Iz)p = (I−1)kz + 4I g C > 0.

Thus Iz<k. Since d−Ie=(k−z)/4>0 is a multiple of g, g≤(k−z)/4. Now (I−1)kz<k², 4I g C≤I k²/4<k³/12. In particular any unsigned split with p>k²+k³/12 forces an integral positive solution, without retaining either endpoint in §11. The numerator descent by itself is **not iterative**: even though z/(Ie)=4−p/(Ie), the split at k only writes this new gap as a *difference* after dividing by I.

**Is the orientation really free?** For a positive wrap I≥1 put z=p−4Ie. Now C=kE−zD=gDE/n is again a divisor of g by reduction modulo D,E. Here (k−Iz)p=(I+1)kz+4IgC, so Iz<k, and 4g divides k+z. Thus p<2k²+k³. Far inside the small-k range neither wrap can help: supply there is exactly the ordinary Type I question at the same windows, not a way around B2. When I=0 we have Cg=ke−pd dividing d², giving the direct test used in the replay.

**Controls (single-engine EVIDENCE).** At 285121, k=3 gives (d,e,n)=(71281,6774570006,28405772035158), hence (d,pn,e) is a positive triple. But the same prime has a wrong-sign split at k=2159, z=31, I=67, e=1064, n=1080. At 1201 there is **no** unsigned split on the whole sufficient cut k≤19; the first real split is k=23. The start k=1199 can give z=399. At k=399 the only split is wrong, with z=79, I=4, e=80, n=100; k=79 has **no split at all**. Thus even allowing every orientation, insisting on taking the next k exactly equal to z fails. Replay enumerates the unwrapped branch via divisors of d² and both wraps by z<k and I|(p±z)/4 with Iz<k:

    (ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z98_index_unsigned.py)

**Bridge, gap, pivot.** For the six hard prime classes an unsigned minimum known to exist and to admit at least one positive orientation would suffice by scaling, then the standard complementary classes and divisibility reduction. The start supplies existence, not orientation. Requiring some positive orientation somewhere from the outset would merely assume a Type I solution in the tested region. The narrow unconditional orientation range is insufficient as a universal supply target (1201). A falsifiable sufficient descent step outside it would be that every k admitting a wrong-sign split but no positive split has an unsigned split at some smaller k′ via a *different* pair of denominators, not necessarily at z. This condition is a restatement of the **least** split admitting a positive orientation, not merely some later split; it is not asserted equivalent to ES. Even with the start, there is no proof of the step. No general implication is claimed. F1, F3: no supply at squares or composites, p prime used for the stated gcd guards. F2: the costs 4I and the gap 4−p/d are literal; no 8-supply follows. F4: neither (★) nor a restricted word exit required. No averages, fixed-factor coverage or positivity by reflection; the tied divisor remains in the I=0 supply.
