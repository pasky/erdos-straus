## §0

Result: Movable-anchor forcing (§5) and a complete extraction from the two AP sources p±2 when retaining their product as the Type II label (§§6–7); the extraction can succeed after all single-source shifts miss, but even retaining one prime factor of p²−4 on D fails at 29761 (§8). Label: PROVED (rel. EGZ for §§2,5; §§6–7,9–10 elementary lemmas); finite §§4–5,7–9 checks CERTIFIED
Scope: Sufficient at one prescribed hard prime, not proof of the supply, not ES generally. The coupled 3-power case uses elementary triple grouping only.
Review: cross-model §§1–5 at ef13e84f2 (`data/z95/xreview/REVIEW_INTERIOR_OPUS.md`), fixes and §§6–7 at f1ea68a6e (`data/z95/xreview/REVIEW_INTERIOR_R1B_OPUS.md`), §§8–9 at 6ef10006f (`data/z95/xreview/REVIEW_INTERIOR_R1C_OPUS.md`), §10 and R1c fixes at 5aa7ea335 (`data/z95/xreview/REVIEW_INTERIOR_R2_OPUS.md`, scope clarified).
Triage: NULL
STATUS delta: none

# INTERIOR — cancelling across depths in the unmatched charge

## 1. Shrink the modulus before trying to pay

Fix a prime p≡1 (4), h positive odd coprime to p. Write N=p+4h and b=∏ℓ^⌈vℓ(h)/2⌉, the least positive integer with h|b². I use the following elementary Type II rule, not claiming novelty of the parametrization. If D|N, D≡−1 mod 4b, put Q=N/D and X=(p+Q)/4. Then Q≡3 mod4, X is integral, b|X since 4X=(D+1)Q−4h, and h|X². Since X≡−h mod Q, the two positive integers

    Y=p(X+h)/Q,       Z=p(X+X²/h)/Q

pay with X: 1/Y+1/Z=Q/(pX). For Z use (Q,h)=1. This differs from requiring D≡−1 mod 4h (a word with outer 4h), and need not give the requested interior word. It still pays integrally. Indeed p∤Q and p∤X. This is precisely full Type II at odd parameter h, not a new solution family (compare Elsholtz–Tao §2, Props. 2.6–2.7 and (2.18)–(2.19), `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, with h=a²d). Conversely a Type II triple X,pY′,pZ′ with p∤X gives Q=4X−p>0, (QY′−X)(QZ′−X)=X² with both factors positive. For h=QY′−X odd we have h|X² so b|X, (Q,b)=1. Thus Q|p+4h and D+1=4(X+h)/Q is a multiple of 4b. Necessity at fixed odd h is not a claim that odd h exhausts Type II. The same proof of the payment and converse works at even h with the literal modulus 4b (but the CRT sign switch in §2 would not).

## 2. Simultaneous depths (pointwise forcing lemma)

Suppose N=FV, F≡1 mod4 and F≡−1 mod b. This includes the unmatched charge two in `notes/z93/CRITICAL.md` §§7–10, where F=2dh−1 and h,d odd. It also includes **every** h with b|p+1 by taking F=N. Work in A=(ℤ/b)×/{±1}. Choose any subgroup chain 1=A₀<…<A_s of odd orders, successive indices odd primes r_i. In *one* of F or V, take disjoint factors (their product divides that integer), each ≡3 mod4, each mapping into A_s. Give a factor weight 1/|A_i| at the earliest group containing it. If the total exceeds

    2(1−1/|A_s|),

then ES(p) holds. The two sides can be used separately; in particular a combined weight above twice this threshold suffices. Each letter can be an actual prime occurrence; no supply of repeated powers beyond those present is intended.

Proof: At the highest layer i, whenever there are at least 2r_i−1 letters there, the Erdős–Ginzburg–Ziv theorem in A_i/A_{i−1} supplies r_i of product in A_{i−1}. Combine them as one actual letter, still 3 mod4, of at least their total weight. Continue downward. If nothing lands at the identity, the remaining weight is at most Σ_i (2r_i−2)/|A_i|=2(1−1/|A_s|). Thus obtain T≡3 mod4, T≡±1 mod b in a single side. If the latter sign is minus, D=T. Otherwise take D=F/T on the F side or FT on the V side. All are actual divisors with the required class, so §1 applies. No generator closure or uncharged ratio. ∎

For h=3^(2a−1), b=3^a, the quotient is cyclic of order 3^(a−1), so one may charge a prime ℓ≡3 mod4 by 3^min(0,v₃(ℓ²−1)−a): the order of its square modulo b is the order of its image in A, and each cubing lifts the valuation of the difference from 1 by exactly one. For a=1 any such prime pays, consistent with z93 §9. Large a allows simultaneous contributions at many levels. The threshold is sharp for the single-side odd-product-in-the-identity step on an abstract cyclic group of odd order m: m−1 copies each of a generator and its inverse avoid every odd zero sum. Not a sharpness claim for ES.

## 3. Screen and gap (checkpoint)

B1–B6: growing h and unbounded actual factors, no average or counting asymptotic. The tie D≡−1 mod 4b is paid by a literal subproduct, not by a large-fibre count. No assertion that transparent small factors alone cover all inputs. Compare `notes/z84/WORD_SIGN.md` §1 (packing small primes) and `BUDGET_MULTI.md` §§2,6 (signed budgets). Here orientation uses a known split and the carries preserve odd cardinality, rather than assuming independent inverse copies. The principal-cycle, bounded-root and retained-label traps (`Z52D_PELLCYCLE.md`, `LOWER_TAIL_ASTRA.md`, z86 `WILD` §4, z87 `SIBLINGS`, z89 `PROOF`, z93 `CRITICAL` §11) do not supply the needed factors. In particular at p=6180049 and h=d=3 both F=17 and V=363533 are 1 mod4 primes (z93 §10); this cannot be a forcing statement for every charge-two witness. A first alternative, using simultaneous Gaussian representations of p and p+4 at a putative failure, supplies an integral determinant-one frame: orient the same-parity coordinates of the two vectors together, take their half sum and half difference and rotate the latter a quarter turn. Their scalar product before rotation is 1. I got no control on the residue of an actual divisor from this frame.

|Screen|Scope|
|---|---|
|F1 odd squares|For D as above, (−h/D)=−1 by reciprocity: the squarefree part of h divides b and D≡−1 modulo it, D≡3 mod4. This excludes p=m².|
|F2 numerator eight|4X=p+Q and the class 3 mod4 suffice; not 8X=p+Q, no claim at 11,17,131,241 or R₈ zeros.|
|F3 composite zeros|Only a sufficient implication, no necessity or assertion of a star hit on composites.|
|F4 prime zeros|Type II payment need not be star, and no supply is asserted at the 14 zeros or the genus-subset zeros.|

## 4. Using both sides without duplicating any factors

**Theorem.** For b=3^a, a≥2, put m=3^(a−1). In the same hypotheses as §2, ES follows as soon as the combined weight across F and V exceeds

    10/3 − 4/m.

This saves 2/3 over applying §2 to both sides. More specifically it suffices to get seven letters at the bottom nontrivial layer after the higher compressions, no matter how they split. The seven-letter cutoff is exact for the two operations in the proof on abstract letters.

At each layer i≥2 (order 3^i in A), combine triples on each side as in §2. Explicitly, three letters projecting to the same nonzero class modulo the preceding subgroup suffice. This leaves at most four letters per side at each such layer. If any letter reaches the identity we are done. Otherwise the discarded weight is at most Σ_{i=2}^{a−1} 8/3^i=4/3−4/m, so more than six letters of weight 1/3 survive in the layer of order three.

These letters lie in the subgroup of order six of (ℤ/b)×, isomorphic to (ℤ/9)× (not generally by reduction). Write their coordinates as (ε,c) in C₂×C₃, where −1 is (1,0) and each c is ±1. Two operations on odd subsets are available:

* Take the direct product. A subset with Σc=0 must have Σε=0 to avoid paying §1.
* Start at F, divide out the selected F letters and multiply in the selected V letters. A subset with Σ_F c=Σ_V c must have Σε=1 to avoid paying. Indeed the starting sign is 1 and inversion preserves ε. Both operations give actual 3 mod4 divisors of N.

On one side alone, three equal c are impossible under avoidance by the two operations. With seven letters the sides must therefore be 4 and 3. On the four-letter side there are two of each c, and on the other side both signs occur with one duplicated. Take the duplicated pair and any letter on the four-letter side. According as its c agrees with theirs or not, the first or the second operation forces its ε to equal the sum of the pair's ε or the opposite. Thus on the four-letter side the two ε within each c agree. Taking each such pair and a matching c on the other side, the direct test now forces every ε on the three-letter side to be zero. Taking the same pairs and an opposite c on that side violates the second test. This proves the theorem. With six letters, classes (2,4) and (2,4,4,7) in the order-six model modulo 9 avoid both tests (direct check in the script). This sharpness ignores other factors in the sides.

**Actual distinction (CERTIFIED, author and Opus engines).** This distinguishes z93 §9's 4h subtest from full Type II at the same h, not from a new family. At the hard prime p=19,154,594,449 use h=27, d=647. Then

    F=2dh−1=34937=7²·23·31,   V=548261=7²·67·167,
    M=dV−2=354724865=5·11·373·17291,
    p+108=FV,    pd+2=FM.

Both tests of z93 `CRITICAL` §9 miss even allowing all divisors: no −1 mod108 in FV and no −1 mod5176 in FM. Neither side alone has an odd product equal to ±1 mod9 among the listed occurrences (all are 3 mod4 on F,V). But the combined weight 8/3 beats 2; D=47771, Q=400967 give the ES triple

    (4788748854, 228763321504407, 40573707173757873229614).

Replay: `(ulimit -v 1200000; timeout 12 uv run --offline --no-project python scripts/z95_interior.py)` checks primality by trial division, divisor sets by products, all four payments by exact fractions, and the 1716 and 3432 abstract six- and seven-letter multisets with sides distinguished. Opus independently replayed the example and abstract cutoff (review §6). No claim that less structured tests or other words fail at this p.

**Remaining supply.** Two adaptive sources of the required split exist even without a charge-two witness. For *each* odd F|p+1, in the nontrivial case F≡1 mod4 (a 3 mod4 divisor already pays the usual boundary), take h=((F+1)/2)²; then V=(p+1)/F+F+2 and b=(F+1)/2. Or take F|p+2, F≡1 mod4, h=(F+1)/2 and V=(p+2)/F+2, so b|h. These are exact factorizations by expansion. But neither source forces the weight. In the first, no prime 3 mod4 can be in F under failure; in the second p+2 can have just a single prime 3 mod4 (take p=1201, p+2=3·401). No positive statement about all the required V's follows. The next argument does allow changing the allocation.

## 5. Minimize the anchor first

**Theorem.** In §2 let m=|A_s|. Take all the designated letters on the two sides together, disjoint by occurrences, with weight W as in §2. Then

    W > 3(1−1/m)  ⇒  ES(p).

There is no need to specify which letters will be multiplied and which divided. This improves §4 unless m=3 in its range, where it matches. It also works without b being a prime power. Only existence of the given split, not a way to factor N uniformly, is asserted as input. It is enough even to have a divisor ≡−1 mod b, of arbitrary class mod4: class 3 pays directly. In this last version take the designated letters to be individual prime occurrences, so they cannot be broken up by the split.

**Proof.** View the original F as an anchor: its product modulo b is −1, modulo 4 it is 1. Among anchors dividing this F obtained by retaining some of its designated letters and retaining either all or none of its undesignated part, choose one F₀ with the fewest designated letters (counted by occurrences, even if some products coincide). Move everything else to V₀=N/F₀. We argue assuming no payment of §1 is possible.

No nonempty **proper** sublist of F₀'s designated letters has product 1 in A. In fact such a product is ±1 modulo b. If the sublist has odd length it pays directly or by dividing it out of F₀ as in §2. If even, the + sign permits deleting the sublist from the anchor, and the − sign permits replacing the whole anchor by the sublist. Either contradicts minimality. By the same argument a nonempty full sublist with product 1 in A must have even length.

For clarity the associated weighted bound is elementary. A zero-sum-free list in A_s has weight <1. A list with total sum zero but no nonempty proper zero sum has weight ≤1. Indeed, while layer i has at least r_i letters, among r_i of them some nonempty sublist of length ≤r_i has zero sum in A_i/A_{i−1}, by repeated partial sums including the starting zero. Replace it by its product, moving to a lower layer and not decreasing weight. The new letter need not be 3 mod4: here we only bound the list, not construct a payment from a compressed letter. Every zero sum lifts to an original zero sum, proper if proper. Thus if the identity layer is reached, it is the entire compressed list of weight 1. Otherwise the final weight is at most Σ_i (r_i−1)/|A_i|=1−1/m. This includes the empty list.

In the possible whole-list zero case, m times the initial weight is a sum of an even number of odd integers, hence cannot equal m. Thus **F₀ contributes at most 1−1/m** in either case. But **V₀ contributes at most 2(1−1/m)** by the actual odd compression of §2 using the new anchor. This proves the assertion. ∎

At m=3 equality really can miss in the abstract model: the six classes of §4 have weight 2, the first two already multiply to −1 mod9 and give a 1 mod4 anchor, and the direct test, which covers all divisor sublists, misses. No realizability at an ES failure is claimed.

The list estimate is a chain version of the cross-number argument: the weight is at most 1/order, equal along a full cyclic prime-power chain (not necessarily on a mixed-order cyclic group). The argument is algorithmic: a proper zero sum found while compressing F gives an immediate payment or a strictly smaller anchor; after restarting as necessary the remaining high weight must be on V. It does not derive the anchor or the weight from p alone. In particular for the Gaussian corner with no 3 mod4 factors neither side has any weight. The next direct target is to vary h and exploit the forced negative primes of the *new* rows, or replace the anchor by a simultaneous pair of different shifts; an improvement only to an abstract letter cutoff would not address the missing supply.

## 6. R1b — an unconditional source of a full-weight letter

At each prescribed hard prime, use **every** divisor q≡3 mod4 of p−2. There is always one, even a prime, since p−2≡3 mod4. Write K=(p−2)/q and H=(q−1)/2. Now

    p+4H=q(K+2).

Thus q gives an actual letter of weight 1 at b=b(H) in §1: q≡1 modulo b. It repairs the mod-4 sign for free. Any divisor of K+2 equal to −1 mod b pays, by multiplying by q if necessary. This does not assert such a divisor. At p=3361 the only such q is 3359, K+2=3, and no such divisor exists. At p=5569 the choice q=19 gives H=9, b=3, K+2=295 with divisor 5; D=95 pays. Conversely every F≡1 mod4 dividing p+2 gives the earlier opposite supply at h=(F+1)/2. When q−F=2 the two shifts align: Fq is a paid product at h=H.

Rather than discard mismatched pairs, one can move h **arbitrarily** while retaining both actual factors. This has a complete positive extraction rule: for a≥1 let U₀=0,U₁=1,U_{j+2}=2aU_{j+1}+U_j. For any odd n≥1, the simultaneous divisibilities

    U_{n+1}−U_n | p+2,      U_{n+1}+U_n | p−2

pay with D=U_{n+1}²−U_n², h=aU_n² (including even h via the direct Type II rule). Together with D≡7 mod8 dividing p+2 (a degenerate case) these capture every Type II payment with D dividing p²−4. This uses all paired factors, not only primes, and gives a new shift at which they jointly suffice without inspecting the remaining cofactor. It does not force such a pair at every p.

## 7. Exact two-source extraction (elementary)

Write U=U_n, W=U_{n+1}. The two factors W±U are odd and coprime by the recursion. The identity W²−2aUW−U²=(−1)^n follows by substitution starting at n=0. At odd n we obtain D=2aUW−1≡3 mod4 and ((D+1)/4)²=h·a(W/2)². Modulo W−U the identity gives 2aU²≡1; modulo W+U it gives 2aU²≡−1. Thus D|p+4h by exactly the displayed pair of divisibilities. Here a,U<p since W+U≤p−2. This proves positive extraction by §1. The exceptional D≡7 mod8 dividing p+2 pays by taking h=(D+1)/2, with ((D+1)/4)²/h=(D+1)/8. This too is prime to p for the hard inputs considered. The degenerate exit is already known (`Z68_U7O.md` §4 and `notes/z86/CARRY.md` §1).

**Completeness by elementary Vieta jumping.** Suppose a payment of §1 at any positive h has D|p²−4. Put r=2h and s=8((D+1)/4)²/h. Then rs=(D+1)² and r≡s mod D, since 4h²≡1 mod D. Both are even. If equal, r=s=D+1 and 8|D+1; this is exactly the degenerate case. Otherwise let u be the smaller. Their difference is 2aD for a positive integer a, so

    u(u+2aD)=(D+ε)²,    ε=1.

Keep a fixed, allowing ε=±1 in the descent. From an odd D>0, positive even u (hence D≥3, u≤D−1), set

    E=(u²−1)/D = D+2ε−2au,      v=u−2aE.

Then E is positive odd and E<u. Substitution gives uv=(E−ε)². Thus v≥0 and v(v+2aE)=(E−ε)². This decreases D and reverses the sign. At v=0 necessarily ε=1, E=1, u=2a and D=4a²−1. Reversing is unique: the next u is u+2aD, the next D is ((u+2aD)²−1)/D. Starting at the terminal pair, these are exactly

    u_n=2aU_n²,   D_n=U_{n+1}²−U_n²,    n=1,2,… .

Indeed u_{n+1}−u_n=2aD_n, and D_n D_{n+1}=u_{n+1}²−1 by Cassini: for x,y,z=U_n,U_{n+1},U_{n+2} we have (y²−x²)(z²−y²)=y²(z−x)²−(y²−xz)² and y²−xz=(−1)^n. The original sign requires odd n. Since p≡−2u mod D independently of which of r,s was smaller, the two AP conditions follow. This classification concerns **labels D**, not uniqueness of h, and does not assume that any other divisor of the remaining cofactor has an accessible class.

**Pruning.** At n=1 this is the neighbouring pair 2a−1,2a+1, including even a. For n≡3 mod4 one has U_{n+1}−U_n≡7 mod8: modulo 8, expansion of the recursion gives U_{2j+1}≡1+4a²·binom(j+1,2), U_{2j+2}≡2a(j+1), by induction; take j odd. Such a divisor of p+2 already pays (★): if t=8C−1 divides p+2 then p=4C·2·((p+2)/t)−2−(p+2)/t. Hence n=5 is the first non-neighbouring index of interest here.

**A genuine jump (CERTIFIED, author and Opus engines).** At p=18,025,319,467,848,452,281≡361 mod840 the 24 shifts from F|p+2, F≡1 mod4, and 16 shifts from q|p−2, q≡3 mod4, all miss the full §1 test at their respective (F+1)/2 and (q−1)/2. There is no neighbouring pair even allowing a even. Every prime of p+2 is 1 or 3 mod8 (the prior `CARRY` §1 / `Z68_U7O` §4 screen). But n=5, a=17 give

    U=1339805, W=45592742, h=30516316446425,
    D=2076903045640539, Q=8679, X=4506329866962115240.

The actual two factors W−U and W+U suffice. Replay `(ulimit -v 1200000; timeout 30 uv run --offline --no-project --with sympy python scripts/z95_interior_ap.py)`: SymPy proposes factors, recursive full-order Lucas tests verify them, exhaustive divisor products check the misses, exact fractions verify the resulting triple. Independent Opus replay by Miller–Rabin and rho (`data/z95/xreview/REVIEW_INTERIOR_R1B_OPUS.md` §4). No claim about unrelated tests. Note W−U≡1 mod4 and W+U≡3 mod4 here: these really were individual source factors. The product mechanism pays directly, not by implying a large weight in §5.

**Gap and screens.** The forced q supplies weight 1 on the wrong side of the sign choice. Even the entire two-source test can miss (CERTIFIED, same two engines plus the Opus all-h test, review §4): at p=3361, p−2=3359 is prime and p+2=3·19·59 has no divisor 7 mod8. The pair needs W+U=3359. Looping 1≤a≤1679 and recurring while W+U≤3359 in the replay above finds only a=1679, n=1, which requires 3357|3363, false. This does not exclude other labels, and is not an ES failure. §3 applies: the paid label is a negative Jacobi witness, the 4b price uses four and not eight, no (★) or composite assertion follows. These are simultaneous divisibilities at the same p, not counts averaged over p or a coset-coverage argument. The principal-cycle menus at √p are unrelated to this Vieta recursion in the auxiliary a. This does not circumvent B4 by a transparent coset cover: it uses the full paid class at an actual product of possibly large factors, and the signal given by q alone does not meet the hypotheses of §2 or §5. Moving beyond these APs would require changing the retained product (e.g. letting another factor come from a third shift) or a different forcing step.

## 8. R1c — release even the third factor completely

**Prior comparison.** `notes/z86/CARRY.md` §1 gives the Type II product kb=p+d in the notation k=Q, b=D, d=4h of §1 here. Its neutral reference is an arbitrary AB=p+2; it ranks changes to the factors by slope, not by whether the label divides p²−4. Our nondegenerate W+U|p−2 makes D itself different from every divisor of p+2 (W+U>1 and gcd(p−2,p+2)=1); no small slope or k≠A is asserted. `notes/z85/FACTORS.md` §1 pairs equal-sum factors at n+2 and n+r below a square, with a change of window parity giving a Type I solution in the prime case of its construction. That parity carry is not our use of the product of factors from opposite shifts. No external priority claim.

**Early kill (CERTIFIED, trial division and independent Opus Y′ sweep, R1C review §3).** Even if one only requires gcd(D,p²−4)>1 and allows *arbitrary* further factors at arbitrary moving shifts, p=29761≡361 mod840 has no such Type II witness. Indeed p/4<X≤p/2 is exhaustive since the other denominators are at least p. Testing every h|X² with 4X−p dividing X+h gives 22 ordered hits, all labels coprime to p²−4. Replay `(ulimit -v 1200000; timeout 12 uv run --offline --no-project python scripts/z95_interior_support.py)` (trial division, square-divisor products). Thus retaining even one prime base on D, not just both §6 factors, cannot be a general forcing principle. This says nothing against the p±2 factors on a *different* coordinate, or eventual success.

## 9. R1c pivot — signed crossings of rational points

I dropped support on the two shifts. For positive a,b prime to p mark rational points x/a and y/b by

    p x = k a + 1,      p y = (k+4C)b − 1,       C≥1.

Their positive determinant δ=ay−bx satisfies pδ=4Cab−a−b. Conversely that equation supplies such marked points (take k≡−1/a mod p, then (k+4C)b≡1 mod p). Keep only crossings with F=4Ca−1 negative in the Legendre symbol mod p. This uses p nonsquare and the price 4C specifically, no sign-blind step claims a positive crossing. It is not the distance between residual fractions after a greedy choice of ES denominators.

**A genuine supply, but not at the required determinant.** Every hard prime gives a crossing. With least nonresidue q take F=q or 3q to make F≡3 mod4; since 3 is positive, F is negative. Take C=1, a=(F+1)/4, δ the least positive residue of −a/p mod F and b=(pδ+a)/F. Both a,b are p-units by reduction (a<p). Thus δ<3q, not a length-three or ES conclusion. This is the easy inverse-residue supply, not a shortening theorem.

**Payment attempted.** Every negative crossing of determinant 1, 2 or 3 pays. On **every** negative crossing p∤C: otherwise F≡−1 mod p, a square at hard p. More generally put n=(F+1)/4 and consider h|n² and e>0 with F|pe+4h, retaining p∤C and hence p∤n (thus p∤h). Since every prime dividing n is a square in Jacobi symbol mod F (reciprocity using F≡−1 modulo that prime and F≡7 mod8 if 2|n), we get (e/F)=1 from (p/F)=−1. If e|h, use §1 with parameter h/e and label F. Also if e|4nh and 4h|en, use parameter 4nh/e: it divides n² and 4n≡1 mod F. In the actual crossing take h=Ca², e=δ, since 4Ca²≡a mod F. At δ=2 the symbol forces F≡7 mod8, so 2|n; at δ=3 it forces F≡−1 mod3, so 3|n. In each case δ|h because n=Ca. In general δ|Ca² is precisely the familiar Type II divisibility here, not a new identity. Compare `CARRY` §5 for its related small-prime rule on the Type I side.

More precisely the δ≤3 test is equivalent to asking for a Type II pair A,B with c≤3 in p=4wAB−(A+B)/c. Indeed divide a,b,δ by g=gcd(a,b), which divides δ since p∤g. Write A=a/g, B=b/g, c=δ/g. Then (c,AB)=1 and δ|Ca² implies c|Cg; take w=Cg/c. Conversely take δ=c, a=A, b=B, C=wc; the resulting F=4wcA−1 divides p+4wA² and is negative by the §1 reciprocity test (wA² divides ((F+1)/4)²). Here take positive A,B,w, c|A+B, p∤ABw as usual. Thus this is a route to a known parameter restriction, not a new supply theorem. The 14 (★) prime zeros of F4 admit such crossings (CERTIFIED: explicit certificates at the end of `scripts/z95_interior_support.py`, independent Opus replay to exact triples, R1C review §5; no minimality claim). No consequence at numerator eight or composite inputs.

The tempting shortcut was to vary **all** h|n² before minimizing the price, instead of only h=na arising from actual crossings. At 29761 it fails on both small prices: at F=111 the minimum positive e is 2 with h=49; at F=11 it is 3 with h=1 (CERTIFIED, author and Opus engines, R1C review §5). Both F are negative but neither admits e=1. The same script prints every least positive residue with its h. In the first the missing divisibility is a square excess (49∤28); in the second the lift by 4n fails because 4∤3n. This does not refute small determinant supply for marked crossings. I found no argument forcing it; bounding δ by this particular menu would also restrict the possible multipliers c in the Type II equation. In particular the elementary inverse construction by itself only ever controls a residue modulo its own F. No positive advance at every p resulted from this pivot.

## 10. R2a — simultaneous root test (failed attempt)

I tried forcing a **strict** trace inequality, allowing all interior letters together. On the chain 1,…,p take all the nondecreasing maps T_a(x)=⌊(p+x)/a⌋ for 2≤a<p (not just negative a); they preserve the chain. For weights w_a let K(w) act on functions by Σ_a w_a f(T_a(x)). For a prime p≡1 mod 8 the proposed sufficient test for ordinary ES was

    tr(K(1)²) − (p−2)²  >  tr(K(χ) K(1)) − (p−2) Σ_a χ(a),

with χ the Legendre symbol mod p. This compares all the roots in the stated range before testing the sign. No necessity for ordinary ES is claimed.

Indeed every pair supplies **one** fixed point of the composition: the floors of the real solution X=(b+1)p/(ab−1), Y=(a+1)p/(ab−1) solve x=T_a(y), y=T_b(x), since a⌊X⌋≤p+⌊Y⌋≤p+Y=aX, and likewise for b. Here 1<X,Y≤p, with equality at the upper end only at a=b=2.

On 1,…,p two ordered fixed pairs differing by i in x and j in y must satisfy j≥a(i−1)+1, i≥b(j−1)+1 when i,j>0. Thus i=j=1 and at the larger point both divisions are exact. Conversely if X,Y are integers then X,Y≥2, and (X−1,Y−1) works too. Except at a=b=2, exactness implies ab≡1 mod p (reduce (ab−1)X=(b+1)p modulo p), and t=(ab−1)/p gives X=(b+1)/t, Y=(a+1)/t and p=tXY−X−Y. The a=b=2 contribution cancels in the comparison for hard p (χ(2)=1). Conversely every word with X,Y≥2 and both labels a=tY−1 and b=tX−1 in [2,p) occurs. The boundary examples (t,X,Y)=(1,2,p+2) and (1,p+2,2) are excluded and have positive sign. Since bY=p+X, χ(a)=χ(b)=χ(XY) for the included words. Thus strictness is equivalent to the existence of a negative word in this range, not a weaker count. Negative labels pay by `LOWERTAIL_ROUND2_FABLE.md` Thm 1 and the five slots.

The global inequality did not materialize. The immediately tempting two-sided twist tr(K(χ)²) instead of the mixed trace gives *identically the same excess as the unsigned trace*, since χ(a)χ(b)=1 on every extra fixed pair. For the mixed trace, passing to consecutive differences removes the constant eigenfunction, but the resulting matrix has entries w_a at i=aj−p in row i, column j. The trace of its square still requires a genuine reciprocal pair. In particular monotone contraction gives the baseline, not a strict inequality. I have no mechanism forcing strictness, and no new claim from this test.
