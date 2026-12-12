## §0

Result: A minimal-anchor argument lowers the two-sided weight threshold from 4(1−1/m) to 3(1−1/m) along any odd subgroup chain, paying an integral ES triple even in an example where both old charge-two tests fail. Label: PROVED (rel. EGZ); finite §4–5 checks CERTIFIED
Scope: Sufficient at one prescribed hard prime, not proof of the supply, not ES generally. The coupled 3-power case uses elementary triple grouping only.
Review: cross-model §§1–5 at ef13e84f2 (`data/z95/xreview/REVIEW_INTERIOR_OPUS.md`, wording fixes applied); later work unreviewed
Triage: NULL
STATUS delta: none

# INTERIOR — cancelling across depths in the unmatched charge

## 1. Shrink the modulus before trying to pay

Fix a prime p≡1 (4), h positive odd coprime to p. Write N=p+4h and b=∏ℓ^⌈vℓ(h)/2⌉, the least positive integer with h|b². I use the following elementary Type II rule, not claiming novelty of the parametrization. If D|N, D≡−1 mod 4b, put Q=N/D and X=(p+Q)/4. Then Q≡3 mod4, X is integral, b|X since 4X=(D+1)Q−4h, and h|X². Since X≡−h mod Q, the two positive integers

    Y=p(X+h)/Q,       Z=p(X+X²/h)/Q

pay with X: 1/Y+1/Z=Q/(pX). For Z use (Q,h)=1. This differs from requiring D≡−1 mod 4h (a word with outer 4h), and need not give the requested interior word. It still pays integrally. Indeed p∤Q and p∤X. This is precisely full Type II at odd parameter h, not a new solution family (compare Elsholtz–Tao §2 (2.18)–(2.19), `sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, with h=a²d). Conversely a Type II triple X,pY′,pZ′ with p∤X gives Q=4X−p>0, (QY′−X)(QZ′−X)=X² with both factors positive. For h=QY′−X odd we have h|X² so b|X, (Q,b)=1. Thus Q|p+4h and D+1=4(X+h)/Q is a multiple of 4b.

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

Replay: `(ulimit -v 1200000; timeout 12 uv run --offline --no-project python scripts/z95_interior.py)` checks primality by trial division, divisor sets by products, all four payments by exact fractions, and the 1716 and 3432 abstract six- and seven-letter multisets with sides distinguished. Opus independently replayed the example and abstract cutoff (review §§5–6). No claim that less structured tests or other words fail at this p.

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
