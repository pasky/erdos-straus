## §0
Result: In the all-mark transfer a small closed interior forces a negative root of a controlled quadratic; a height-two self-sustaining subsystem would itself pay. Label: PROVED (elementary; §4 also Chebotarev for a selected family)
Scope: At fixed primes 1 mod 8. This tests a proposed sufficient mechanism for ES, not ES itself.
Review: none
Triage: NULL
STATUS delta: none

## 1. Boundary index on the open rectangles

Keep p prime, 1 mod 8. Use the negative inverse pairs of `notes/z91/AMPLIFY.md` §13, not the trace over already-formed words. Let N be the set of numbers in (0,p) with Legendre symbol χ negative. Write

    x,y in N, xy=pg+1,  x<y,  d=gcd(g,x+1)=gcd(g,y+1), h=g/d.

There are (p−1)/4 rows since neither fixed point of inversion is negative. The boundary h=1 pays: for g>1 put j=(x+1)/g, k=(y+1)/g. Both are ≥2 since g<x,y, and p=gjk−j−k, χ(x)=−1. Use the numerator-four five-slice theorem `DEDEKIND_ES.md` Thm 4.5; for g=1 the boundary criterion there (Cor. 4.6). This is sufficient support only, not a necessity statement for ES.

On an unpaid row (h>1) put **all** marks

    i=1,…,h−1,   s=iy mod h,   a=⌊xs/h⌋,   b=⌊yi/h⌋.

Then 0<a<x, 0<b<y, a+xb=pdi. Indeed h|xy−1, so xs has remainder i, and yi remainder s. Since χ(−1)=1, exactly one digit m among a,b is negative in character. Point to the row containing m. Orientation reversal just permutes the marks via i→s. In the cyclic group of labels a+xb modulo pg these are precisely the nonzero multiples of the CRT mark of z91 §13: the latter has i=−((x+1)/d)/p mod h, a unit. The endpoint version uses only i=±1 or s=±1 mod h.

For a proposed family of marks, erase the boundary, then repeatedly erase any row pointing to an erased row. Empty remainder implies ES by following decreasing erasure times from *any* row. Conversely any nonempty remainder is closed under the chosen digit steps; the sought assertion is that **no** nonempty closed interior is possible. This is stronger than positivity and does not follow from the one-way graph saturation of `notes/z83/ES_JUGULAR.md` §1 (different arrows). In particular nothing so far forces a diagonal. The tie is g|x+1 for the actual inverse pair, not just χ(x)=−1.

## 2. First test

Single-mark descent already cycles at 73: x=17, y=43, g=10, d=2, i=2 gives (a,b)=(3,17), returning to the same row. The four endpoint rule clears all rows at 73,193,409,577,2521,3361,5569,21841 (EVIDENCE; replay `ulimit -v 1000000; timeout 30 uv run --offline --no-project python -B scripts/z98_index.py`). For unprefixed lines the columns are prime, number in single-mark remainder, number in endpoint remainder. The `all` lines check all marks on nine small primes (empty remainder); `control` runs a separate complete sorted-denominator test at 11,17,131,241 and returns one triple at 4 and None at 8 for each: x lies in (p/k,3p/k] and y in (1/R,2/R] for residual R=k/p−1/x, then z is determined. One engine, no independent replay. A closed remainder would refute that rule as an all-starts descent, not disprove ES. The endpoint rule and all-mark rule should be distinguished: the latter gives a size-to-height implication which the former lacks.

## 3. What a closed interior costs

There is a literal integer index: form the directed matrix L on the interior with diagonal contribution h−1 per row and subtract one in column j for each mark going to an interior row j (including self-arrows). Its determinant counts choices of one arrow per interior row with no interior cycle. Indeed expand multilinearly in the rows; each choice gives a matrix of row differences (just a unit row if aiming out), singular on cycles and unit triangular after ordering by distance to the boundary otherwise. Thus det L>0 suffices and is equivalent to empty remainder: decreasing erasure times give one such choice, while a nonempty closed interior traps any choice. This is not a trace excess of a count of existing witnesses. But positivity still needs independent arithmetic; the determinant alone gives none.

**Size and contraction.** Suppose a nonempty interior W of r rows is closed under all marks. Then h≤4r at every row. Indeed the selected negative digits lie among the 2r coordinates, and never equal their largest. Each occurs at most twice from a single row since the lists a and b are separately injective. At the row with smallest first coordinate x, all selected digits must come from the b list: a<x cannot occur among these coordinates. Here h≤2r since b<y. In fact no singleton can be closed even for the endpoints. At such a singleton every selected b must be x, hence i=1 and h−1 must coincide. But h=2 gives y=2x+1, so p divides (2x−1)(x+1), impossible for y<p.

**Height two pays or moves to odd height.** Any arrow from a row of h=2 to another row of even h yields a Type II solution at the source. Write x=du−1, y=dv−1. Since g=2d, d is even and u,v odd by the gcd definition. The selected negative digit is one of (x−1)/2,(y−1)/2, odd because even h at the target implies even g and hence odd coordinates. Thus 4|d. Now 2p=duv−u−v, so 2p≡−u mod x. Each odd prime l|u has (l/x)=1 by reciprocity since x≡−1 mod l and x≡3 mod 4. Therefore −1=χ(x)=(p/x)=(−2/x) (Jacobi), giving x≡7 mod 8, hence 8|d. Put e=d/8, X=euv. Then 4X−p=(u+v)/2 and the denominators are X, 2peu, 2pev. This argument does not assume that reaching the boundary is necessary. For example p=577 has h=2 with d≡6 mod 8 (x=89,y=389); one may not infer the extra factor of four from h alone.

## 4. A short-loop obstruction without weights on solutions

**Lemma.** Such W forces a quadratic A z²+B z+C with integer coefficients of absolute value ≤(8r)^r, A>0>C, having a negative-character root modulo p. Moreover all simple directed cycles in W based at a row share the *same* negative root there (using consistent orientation). In particular for fixed r and sufficiently large p (depending only on r), any two simple loops based there have a common root over the algebraic numbers.

*Proof.* Take a simple directed cycle of length l≤r. For its row choose as source coordinate c whichever of x,y gives the selected negative digit. The digit is (t c−w)/h with 1≤t,w<h by the exact remainders in §1. The source coordinate of the next row is this digit or its inverse mod p. Thus in z=−c the transfer matrices are

    [t w; 0 h]   or   [0 h; t w].

Choose the start coordinate consistently; for loops based in a prescribed orientation use a swap at the start if needed (or conjugate the product by inversion). At least one inversion occurs since the digits strictly decrease the chosen coordinate otherwise. The product [a b; c′ d′] has positive off-diagonals: after the first inversion applied to a triangular prefix, both off-diagonals and the bottom-right entry are positive and remain so under further left multiplications. Its entries are bounded by the product of maximum row sums, ≤(8r)^r. Hence c′ z²+(d′−a)z−b vanishes at the starting z, which has negative character since χ(−1)=1. Changing the starting coordinate to its reciprocal interchanges the diagonal and off-diagonal entries within their respective pairs. Two such polynomials sharing a root mod p have resultant divisible by p; the absolute value of the four-by-four determinant is at most 24(8r)^(4r). This proves the last assertion. ∎

**Consequence (relative to Chebotarev).** For each fixed R there are positive-density primes 1 mod 8 on which *every* nonempty closed interior has size >R. Take primes splitting completely in the finite Galois closure obtained by adjoining the eighth roots of unity and the square roots of both roots of every polynomial in the lemma's box with r≤R. Exclude the finitely many primes dividing the leading or constant coefficients. All their roots mod p are then nonzero squares, excluding W. This cuts off small closed components without testing any actual payments. It does **not** give ES on that family: a large closed component is still possible. In particular the entire negative permutation would be closed in the absence of a boundary, and the height bound becomes vacuous then. The simple-loop argument is not a bound for unrestricted loops.

## 5. Screens and remaining issue

| test | scope |
|---|---|
| F1 odd squares | The nonempty negative inverse set has no analogue for the Jacobi symbol of an odd square. |
| F2 C-even zeros | No restriction to even C or to (★). The word exit specifically uses numerator 4; §3 gives 8∣d, not 16∣d. |
| F3 composite zeros | No implication for the 285 composites in `data/z58/screens/`; primality enters the row count and inversion arguments. |
| F4 prime zeros | Tested e.g. 409,577,5569. No predicted positivity for either (★) or the restricted 𝔊* count; other cases not inferred from the sample. |

B1–6: the full index grows with p; §4's bounded loop exclusion is **only** a finite field restriction for fixed R. No p-average, scale estimate, divisor pigeonhole or signed reflection is used. It is the moving divisibility in §1 that makes a boundary pay. The signs in §1 alone are numerator blind: at 241 the same empty-remainder calculation can only yield 4/241, not 8/241 (and 131 is outside the prime class). This is not a parity fit on a feature dictionary (`Z62_PARITY.md` §§3–4.5), an involution on swap-closed solutions (`Z62_PARITYF.md` §3), or a relation on Euclidean loops (`Z63_EUCLID.md` §6). Unlike `notes/z95/INTERIOR.md` §10 the missing inequality is a nonsingularity assertion on the interior, not a second fixed point of a rounding map.

The open issue is an arithmetic contradiction to a *large* closed interior. One possible next test is to force two inexpensive return paths with incompatible projective fixed points using the many marks at a high row. The price is multiplicative in the heights along the paths, not just their lengths; once the resultant can be ≥p the complex-root obstruction no longer follows.
