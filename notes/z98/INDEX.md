## §0
Result: If the least nonresidue row is not a boundary, its last mark forces an offset progression of second marks changing the q support (§7); a small closed interior forces a controlled quadratic. Label: PROVED (elementary algebra; §4 also Chebotarev, §7 sign supply relative to Burgess–Vinogradov and Pólya–Vinogradov)
Scope: At fixed primes 1 mod 8. This tests a proposed sufficient mechanism for ES, not ES itself.
Review: cross-model (Opus `data/z98/xreview/REVIEW_INDEX_OPUS.md` on f8459c6d1, §§1–5; O1–3 and S1 addressed; no review of later work)
Triage: NULL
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

This explains the degeneracy of the short return: L=1 can just invert the first operation, by the congruence −a/b=q. It need not be allowed. The arithmetic costs are not counting arbitrary multiples as free. In fact J≥⌊(p−3q)/(2q³)⌋: for 1≤n≤(p−3q)/(2q³), both Lq and La are ≤p/q−3, whereas b,w≥p/q−1, excluding the top corner too. This gives many actual arrows for large p, not many solutions.

## 7. A forced offset, not just rescaling

**Theorem.** Take the **last** first mark i=h−1 at q, so R=g−d. Let F=gcd(D,S)=gcd(D,R). Then F<R. For p≥8q³ there is an arithmetic progression of at least ⌊p/(8q³)⌋ legal second marks with digits (e,c) satisfying

    q c − a e = p F,       e ≡ c mod D,        q ∤ e.

The e coordinates start in [1,Kq] with step Kq, K=D/F, and c advances by Ka. For all sufficiently large p, each of the two signs appears on the e coordinates of this prefix with proportion 1/2+o(1). In particular there are negative arrivals e **not divisible by q**, in a prescribed progression derived from q itself. No positivity assertion for an ES count is made.

*Proof.* First classify the whole rectangle at (w,b). An interior mark (e,c) satisfies 0<e<w, 0<c<b, excluding (w−1,b−1), and pD|e+wc. Conversely those conditions suffice. Modulo p the last divisibility is exactly q c−a e=pℓ for an integer ℓ since aw≡−q; modulo D it is e≡c since w≡−1. Necessarily −S<ℓ<R. Since q−a≡pS mod D, gcd(q−a,D)=F and F|ℓ. For any such ℓ the integral solutions of the two displayed tests (with ℓ in place of F) before applying box bounds are one progression with step (Kq,Ka). Indeed gcd(a,q)=1, so the equation has solutions differing by (q,a); the congruence requires solving a linear congruence of coefficient q−a modulo D, possible since F divides e−c by the equation modulo F and gcd(q,F)=1 (F≤S≤a<q). This gives §6 at ℓ=0. In particular there are no hidden real-lift assumptions.

If F=R then R|q−a, so (q−a)/R is a positive representative of −p mod q by a+qb=pR. Write U for the least such representative. Then gU≡1 mod q by qy=pg+1. Neither gU=1 nor gU=q+1 is possible: either gives g|q+1, the initial boundary. Hence gU≥2q+1 and R U≥gU/2>q since h≥2. Contradiction. Thus ℓ=F is allowed, and its e satisfies R e≡−F mod q since a≡pR. In particular e is not a multiple of q.

At this positive offset take the first positive e and the stated prefix. Throughout it e≤p/(4q), whereas w=(pS−q)/a≥p/q−1, and

    q(b−c)=p(R−F)−a(1+e) ≥ p−q−p/4 > q.

Thus the points are legal and stay off the forbidden corner. Finally Kq<2q²<p, so the Legendre sum in this progression is an interval sum multiplied by a sign. Pólya–Vinogradov gives O(√p log p), smaller than the prefix length by q≪_ε p^{1/(4√exp(1))+ε} (Burgess–Vinogradov least nonresidue bound; cf. `notes/z86/ESCAPE.md` §7). This concerns the one prescribed prime and signs, not divisors. ∎

## 8. Bridge and pivot

For an arriving negative m accept h(m)=1, or for either k=m or its inverse with k≡3 mod 4 accept opposite divisor residues in M=(p+k)/4 or M=(pk+1)/4. Indeed divide the divisors by their gcd (a unit mod k) to get u,v with uv|M and u+v=kt. With r=M/(uv), the triples are respectively (M,prut,prvt) and (rut,rvt,pM) by direct substitution. This is the two-type test from `Z62_PARITYF.md` Prop. 1.5, not a claim that every successful ES label has negative character. A payment anywhere suffices; no erasure of other components is needed.

**Failed sharpenings (EVIDENCE, exact single-engine).** At p=529489 and 1714729 (both 289 mod 840), q=17, h=2,d=6 and a=8,R=6,S=1,D=K=7,F=1. Neither the start nor the intermediate row pays by this bridge. All ℓ=0 marks fail even allowing both types (J=556 and 1801 respectively). At 529489 even all 556 points of the guaranteed offset ℓ=F=1 fail. The first point on ℓ=3 gives e=59 and Type II with M=132387, (u,v)=(44129,3). At 1714729 even the first legal point of **every** offset fails. But on the forced offset ℓ=1 the fifth point e=99+4·119=575, c=101137, gives Type I with M=246492294, (u,v)=(3866,159). The initial q support has genuinely changed. Replay from the root:

    (ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z98_index_rays.py)

**Decisive missing step.** For primes in the six Mordell classes, proving a payment somewhere along these paths, including a direct exit on a starting or intermediate row, would prove ordinary ES together with the classical complementary classes and scaling. A large-p-only proof would still need a threshold and finite check. Nothing forces either opposite-divisor test or the HJ boundary so far: the signs supplied in §7 merely select which coordinate to try. A falsifiable next test is to allow **all** second marks with ℓ≥0 of the last first mark, together with the starting and intermediate rows (not just ℓ=0,F, which already fails above). This restricts both the row labels and the corresponding levels independently of any solutions, and is only a sufficient proposal, not an equivalent reformulation of ES. The intended pressure is that for every negative e on these progressions simultaneous failure forbids opposite divisors at *both* levels whenever e≡3 mod 4, and similarly for c when negative. It remains to couple these restrictions across offsets. A further sign or coverage count is not such a force.

**Screens.** §§6–8 use q and the prime inverse permutation (F1, F3), both full tests with 4 not 8 (F2, §2 controls), no restricted-line prediction (F4). The offset and all costs vary with p (B1). The residue test modulo k is the unresolved tie (B2). Many marks are not many hits, and no small-factor cover or inference from a p-average is made (B3–6).
