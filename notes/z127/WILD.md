# WILD — deleting two digits, and a second determinant two beyond the prefix

## §0

An **active shift** `ap+b` has a positive divisor with Legendre symbol −1 at p. Its **price** is `ab` and the least such price is H. An **exit** is a sufficient test for an ordinary ES solution; a trial **pays** if it passes the indicated test.

Result: If a minimizing shift with `H>1` has a trial of length `a+b`, some other negative divisor of that shift gives a strictly shorter word unless the shift is saturated (§1.1), which forces `H≡2 mod 4` and a specified factorization. Below price five there is an ES exit. At five there is an exact alternative: pay or get the full paired table (4). On the z126 `R=5` prefix the small determinant-two trial always has a remote partner of the same determinant, even before testing for payment.

Label: §§1–2.1 PROVED (elementary, quadratic reciprocity, the split and decoder credited below and [TRYHARD §2 NF1](../z113/TRYHARD.md)). §3 PROVED relative to [z126 WILD §§1,6–7](../z126/WILD.md), including the full dependencies there: Elsholtz–Tao and `Z66_UCOVER` as in its §2, divisor bound, elementary quadratic ideal theory, reciprocity, fixed-AP PNT, Bombieri–Vinogradov, Mertens and the semilinear and upper-bound sieves for option (a), Linnik for (b). That source had two ACCEPT-WITH-FIXES reviews, fixes not re-reviewed. No new supply theorem. §4 numerical examples CERTIFIED (trial division and Euler's criterion, lane engine and independent Opus replays below); the final question is open.

Credit: (1) uses [Z68_SIGN Lemma 1(ii), (iv)](../../Z68_SIGN.md) for the cut and converse construction respectively. The `H≤4` payments are small-shift applications of [DEDEKIND_ES Cor. 4.6 and Thm 4.5](../../DEDEKIND_ES.md), not a claim of a new ES family.

Scope: Ordinary primes in the six Mordell classes. The deleted-digit minimum, global HJ length, and [MIRROR §18](../z111/MIRROR.md) determinant minimum are different objectives. Under failure of the five-slot test at price five the determinant-two labels in (4) attain the latter two global minima. No existence of such a failure is asserted. No implication to or from winding minimization; no proof or disproof of ordinary ES.

Review: cross-model, two hostile Opus audits of `7e7077977`, both ACCEPT-WITH-FIXES. Both checked §§1–3 line by line and F2/F4 by hand, taking the cited inputs as given, replayed the lane script and independently checked the §4 examples and directed ceilings. Required fixes incorporated here, not re-reviewed. No reproof of z126, numerical realization of its asymptotic construction or priority check.

* [Opus A](../../data/z127/xreview/REVIEW_WILD_OPUS.md), `b6ffba3df`: independent all-label/all-cut check below 60000 (165 Mordell-class primes); shift-side checks below 3·10⁶ plus 32044321 including the saturation test, active price-five alternatives, tables and NF1 searches. See report §1 for coverage and the unobserved two-nonempty-block saturation case.
* [Opus B](../../data/z127/xreview/REVIEW_WILD_OPUSB.md), `0377d701e`: independent all-label/all-cut check below 25000 (69 Mordell-class primes); shift-side checks below 1.5·10⁶ including 30145 label reconstructions, saturation and price-five tests; §3 arithmetic sanity check on 338 primes below 3·10⁶, not the prefix theorem. Independent §4 checks include both paths and their stated lengths and shifts.

Triage: NULL (partial descent; unpaid paired case)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The optimization starts with a negative unit. No such Jacobi sign at a square. No assertion on scaled triples. |
| F2 numerator eight | The length-three exit needs one of five slots divisible by **four**; there is no corresponding eight assertion. At 241 even the boundary exit via `11 | 242` gives `(66,723,15906)` with an odd denominator. 131 is outside the range. |
| F3 composites | The negative complements use a prime and its least nonresidue. No assertion at 105, 4545 or other composite zeros. |
| F4 restricted primes | All five slots are retained, neither ★ nor its even half nor a single field required. For instance `3361+3=4·29²`: `29` is negative since `(−3/29)=−1`; this pays by §2 despite the single-field miss. |

**Screen.** I tried to lower cost by replacing a negative divisor with its actual complementary divisor in a rational shift, not by walking to an arbitrary residue. All choices of the shift and both cofactor sizes are unrestricted in the definition. At price five the relevant moving divisor class reduces to a test on the full factorization, not its character alone. There is no estimate averaged over inputs, no fixed-modulus cover inferred, no sign reflection and no transfer from availability of long words. The unpaid case is a constraint on any counterexample, not positive evidence for one.

## 1. Two deletions

Write `χ=(·/p)` and let `l` be the least positive nonresidue. In the six Mordell classes 2, 3, 5 and 7 are residues, so `l≥11`. Use negative continued fractions (HJ), entries at least two, continuant K, `K(empty)=1`. Let `λ(p)` be the least HJ length of `p/q` at negative labels `1<q<p`. For every `1<q<p` with `χ(q)=−1`, take the HJ word of `p/q`. Delete its **first** letter and one other letter, paying the product of the continuants of the two remaining blocks, not the continuant of the concatenation. Let H be the minimum. The first deleted letter is a choice of orientation: reversal is another trial. This is a global minimum, not a local rescaling rule as in [Z68_SIGN §10](../../Z68_SIGN.md).

**Lemma.** One has exactly

    H = min { ab : a,b>0,  ap+b has a positive divisor q with χ(q)=−1 } < l.      (1)

At **every** minimizing pair `a,b` one has `(a,b)=1`. For every such q, `d=(ap+b)/q` also has `χ(d)=−1`, and both q and d are strictly between `ab` and p. Both `p/q,p/d` realize (1), with the same block continuants a and b. The two labels need not be distinct.

**Proof.** The right side is at most `b=[−p]_l<l` by taking `a=1`; brackets denote least positive residues. A common factor of a,b at its minimum is positive in χ and can be removed (use a negative prime factor of q). Since `χ(ap+b)=χ(b)=+1`, the complement is negative. Both labels are at least l and `ap+b<lp`, giving the range.

Put `r=[−p]_q`. Cutting the word `q/r` at the second deletion gives `ar≡b mod q`, by the continuant split [Z68_SIGN Lemma 1](../../Z68_SIGN.md), so any deletion is a candidate on the right. Conversely at a right-side minimum set

    a′=[−q/b]_a,   b′=[−q/a]_b,    t=(q+a′b+ab′)/(ab),                (2)

with the residue zero at modulus one. For `a>1`, a′ is a unit modulo a; for `b>1`, b′ is a unit modulo b. This follows from `(a,b)=1` and `(ab,ap+b)=1`. The integer t is at least two since `q>ab`. Form the reversal of `HJ(a/a′)`, then t, then `HJ(b/b′)`, taking `1/0` empty. The split identity gives numerator q and denominator `r` by the congruence above. Prefixing `(p+r)/q` proves the assertion. This works anew with d. ∎

Thus to seek a shorter negative word one may use **every** negative divisor of a minimizing shift. Before invoking any existence at a target length this gives an exact comparison. Write `L(n/x)` for HJ length. For `p/q` the length is `2+L(a/a′)+L(b/b′)≤a+b`. At `n>1`, `L(n/x)≤n−1` with equality only at `x=n−1`; otherwise `L(n/x)≤(n−1)/2`. Indeed the all-two word of length j has continuant `j+1`, and increasing one digit adds at least j by the two flanking continuants.

For `a=1,b=k>1` or `a=k,b=1`, the price in MIRROR coordinates is particularly transparent. Set

    s=[−1/p]_q,       D(q)=(rs−1)/q,       z=[−1/q]_k.

At the direct shift `p+k` one has `r=k`, at `kp+1` one has `s=k`. For a negative divisor q of either with `k<l` the same size argument applies. In both cases

    D(q)=z,                 L(p/q)=2+L(k/z).                             (3)

Indeed the displayed congruence gives D and `0<D<k`; the block in (2) uses `[−q]_k`, whose HJ word reverses that of `k/z` (determinant one). At `kp+1` the complementary word is a reversal of the **whole** word since `qd≡1 mod p`. At `p+k` with `p≡1 mod k`, the two lengths are again equal, but this time by reversal of the **block**, since `qd≡1 mod k`. The determinant need not be preserved by either operation.

### 1.1 A strict drop at fixed product

Fix a minimizing shift `n=ap+b` with `H=ab>1`. Say it is saturated if **all** its negative divisors q give `L(p/q)=a+b`, i.e. both blocks consist of twos, allowing empty blocks. If it is not saturated, some negative divisor q of n gives `L(p/q)≤a+b−(j−1)/2` for some `j∈{a,b}`, `j>1`, by (2) and the length bound for a block that is not all twos.

**Test.** Saturation is equivalent to the following prime-occurrence list:

1. Every positive-sign prime in n is `1 mod H`.
2. Every negative-sign prime in n is `x mod H`, where `x≡b mod a`, `x≡a mod b`.
3. Either there are just two negative occurrences, counting multiplicity, or `x²≡1 mod H`.

It requires

    H≡2 mod 4,     b≡1 mod a,     p≡a mod b.

In particular no prime ≤H can divide n. If both blocks are nonempty and there are more than two negative occurrences, one must even have `b=a+1` and `a≡1 mod 8`.

**Proof.** By (2) saturation says that every negative divisor is x mod H. Apply this to a negative prime alone, with any one positive prime, and to any three negative occurrences. Conversely the list suffices by multiplication. There are an even positive number of negative occurrences since `χ(n)=+1`. Multiplying any complementary pair gives `n≡x² mod H`, yielding the two congruences on b,p. Thus a negative prime Q agrees with 1 modulo a and with p modulo b. The prime 2 is positive, so cannot divide n under item 1; therefore a,b have opposite parity. If `4|H`, then `Q≡1 mod 4`, even `1 mod 8` if `8|H`. Reciprocity gives

    −1=χ(Q)=(−ab/Q)=(Q/a_odd)(Q/b_odd)=χ(b)=+1,

where subscripts remove powers of two, and the 2-part of `ab` contributes one by the preceding congruences. This proves the assertion modulo four. The small prime exclusion follows from `H<l` and item 1.

With both blocks nonempty and `x²≡1 mod H`, we have `b≥a+1` and `b|a²−1`. The quotient is at most `a−1` and is `−1 mod a`, hence equals `a−1`. Thus `b=a+1` divides `p+1`. Every odd prime of b is `1 mod 4`, since b is below l. If b were odd it would be `1 mod 4`, contradicting `4∤a`. So `b≡2 mod 8`, as asserted. ∎

The pricing condition here is on **one minimizing shift**, not on the worst lift of a slope or the largest digit among words of a stipulated length. The drop is constructive: compare all negative primes, their products with single positive primes and products of three negative occurrences. If none improves the length, the test proves no divisor of **that shift** does. It does not say how to keep dropping once one block has a digit greater than two.

## 2. First unpaid product

If `H=1`, a negative divisor of `p+1` pays by [DEDEKIND_ES Cor. 4.6](../../DEDEKIND_ES.md). At `2≤H≤4`, coprimality leaves just the two orientations in (3). At two one has `z=1`. At three or four take an odd negative prime divisor Q (2 is positive). Then `χ(Q)=(−H/Q)` by reciprocity on either shift. Hence `Q≡−1 mod H` and again `z=1`. This gives a negative word of length three and ordinary ES by [DEDEKIND_ES Thm 4.5](../../DEDEKIND_ES.md).

At `H=5` take **either active shift**, i.e. `6m=p+5` or `6m=5p+1` with a negative divisor. The following is an alternative at the prescribed input; it also applies regardless of H if that shift is active.

* A negative divisor `q≡4 mod 5` of `6m` pays at once by (3). This occurs **unless every prime factor of m is 1 mod 5**.
* Otherwise put `U={Q|m : Q≡11 mod 20}`. It is nonempty, `Q↦W=m/Q` is an involution on it, and **all** the negative labels from `6m` are exactly

      q              Q     2Q    3Q    6Q      (Q in U)
      D(q)           4      2     3     4                              (4)
      L(p/q)         6      4     4     6.

  In particular the determinant-two labels have an involution `2Q↔2W`, **not** ordinary complementation at `6m`. It pairs a label at most `2√m` with one at least `2√m`. The list has only one determinant two iff m is the square of a prime `11 mod 20`.

**Proof.** For any negative divisor Q of m not `1 mod 5`, multiply by one of `1,2,3` to get residue four. This is a divisor of `6m` and stays negative. Here 5 cannot divide `6m`. Thus in a miss every negative divisor of m is one modulo five. There is a negative prime factor of m since `χ(6)=1`. Any positive-sign prime factor can be multiplied onto it, proving the same condition on that prime. Conversely `1,2,3,6` avoid four modulo five. On primes of m now `χ(Q)=(−5/Q)=(−1/Q)`, so the negative divisors are exactly U. Also `χ(m)=+1`; the labels in (4) are distinct since `(m,6)=1`. Equations (3) give the table. If U is a singleton, each negative prime factor equals its own complement, giving the square claim and its converse. ∎

The full five-slot failure `λ(p)>3` at such an active shift would therefore imply **both** `min D=2` and `λ(p)=4`, unrestricted on the negative labels, with every `2Q` in (4) a simultaneous minimizer. Indeed `D=0` means `q|p+1` and length two; `D=1` gives `q=sr−1` and `p/q=[[v,s,r]]` with `v=(p+r)/q`, hence length three ([z126 WILD §0](../z126/WILD.md)). Both pay by [DEDEKIND_ES §4](../../DEDEKIND_ES.md). This implication is under failure, not a claim that unmatched trials in (4) demonstrate such failure. In particular there is no selection of a good three-letter word just from the two equal minima.

### 2.1 Returning at another price

The price-five labels may also be tried as the modulus in [TRYHARD §2 NF1](../z113/TRYHARD.md):

    q | Xp+Y,        4XY | q+1 (II)   or   4XY | q+p (I).             (5)

Here X,Y are arbitrary positive integers, not the a,b used to obtain q. A common factor may be divided away since it is prime to q. In (4) only Q can work, by reduction modulo four. On `6m=5p+1` with `p≡4 mod 5` there is an immediate **Type I** payment: take `q=Q`, `X=5,Y=1`, since `Q≡11, p≡9 mod 20`. On `6m=p+5` the all-one factorization already forces `p≡1 mod 5`. Thus without payment we are left with `p≡1 mod 5` on either branch.

At that point even (5) with unrestricted X,Y has the following size constraint: in the split `m=QW`, **a payment at Q must be I and requires `Q≤400W²`**. For the proof set `(A,B)=(X,Y)` on the direct branch and `(Y,X)` on the inverse branch. We have `B≡5A mod Q`. Equality is impossible, since `5∤(Q+1)(Q+p)`. In II, if `B>5A` it exceeds the budget `(Q+1)/4`. If `5A>B` then `A>Q/5` so `B=1`; `5A−1` is a positive multiple of Q below `2Q`, which contradicts `5∤Q+1`.

In I, write `e(p+Q)=F Q−c`, where `(e,F,c)=(1,6W+1,5)` or `(5,6W+5,1)`. Let `p+Q=4DAB`. For `B=5A+jQ`, `j≥1`,

    (F−4eDAj) Q = 20eDA²+c.

The left coefficient is positive, so `4eDA<F` and `Q≤5F²/(4e)+c`. For `5A=B+iQ`, `i≥1`, similarly

    (5F−4eDBi) Q = 4eDB²+5c,

so `Q≤25F²/(4e)+5c`. Both suffice since `W≥11` and `F≤7W`. This is not a bound for using a **factor** of Q in a new modulus or a restriction on all ES denominators.

## 3. Application to the isolated prefix

Take [z126 WILD §§1,6–7](../z126/WILD.md) at `R=5`. Its prime p has `p≡1 mod 840`, least nonresidue Z with `Z≡11 mod 20`, `p≡−5 mod Z`, and exactly one determinant two through `T≥2Z`, at `2Z`. **Even without assuming a miss**, put

    W=(p+5)/(6Z),      q′=2W=(p+5)/(3Z).

Then `W≡11 mod 20` since `(p+5)/6≡1 mod 20`, and `χ(W)=−1`. So `q′` has `D=2`, `L=4` by (3). Also `q′>T`: equality with `2Z` would give `p=6Z²−5`, impossible since the construction has `p≡1 mod Z−2` and `Z−2` cannot divide 18 for large Z. Thus the original search can end arbitrarily late as a function of Z yet the second label is explicit. It is not a correction to the prefix theorem.

If the first exit in §2 misses on `p+5`, every prime of W is `1 mod 5`. A negative prime factor Q of W then has `2Q>T` unless `Q=Z`. More generally every divisor in U except Z itself must exceed `T/2`. This uses the uniqueness of the **prefix** minimum, not of a global one. In this case even W (the odd part of `q′`) cannot pay by (5): `W>400Z²` for large Z. For example `p−1` is divisible by the lcm of `Z−1,…,Z−5`, which is `≫Z⁵` since pairwise gcds are at most four. This exclusion at W does not decide (5) at Z or other members of U.

There is a weaker partner for **every** fixed R in that construction. At `k=R<Z`, `p≡1 mod R`, the determinant-two label `2Z` on `p+R` gives length four by (3). Its ordinary complement `v=(p+R)/(2Z)` is negative and gives another length-four word by the block reversal after (3), but `v≡−2 mod R` gives `D(v)=(R+1)/2`, **not** two. Indeed v exceeds every fixed power of T eventually: take any fixed J, select J integers among `T−2J,…,T` coprime to Z (at most one multiple of Z per eleven), and use their lcm `≫_J T^J` dividing `p−1`. This growth also applies to the exceptional partner `q′=2v/3` (odd part `W=v/3`) at `R=5`.

## 4. Gap and direct checks

The issue is not just that one chosen minimizer may fail. At `p=1423321`, `H=5` and **all** minimizing labels come from `p+5=6·151·1571`, with `U={151,1571}`. At `32044321` they come from `p+5=6·2311²`, with a singleton U. No one of the price-five trials gives length three. At `2762761`, `H=6` and the only minimizing shift `6p+1=7·61·38821` is saturated; all its negative trials have length seven. The three primes have negative length-three words elsewhere: respectively `[[18728,11,7]]`, `[[516844,9,7]]`, `[[31756,8,11]]`.

At **both** price-five examples even (5) fails at every Q in U, including the smaller member. Here is a positive transfer that goes further. Allow reversal, or take **any** two-deletion cut as in §1 and replace q by **any** negative divisor `1<d<p` of `ap+b`. This is a directed step. It keeps neither the cost nor the block requirement on arrival: a new label ≤ab need not carry the old cut. Start with **all** the length-four labels of (4) and ask for the smallest HJ length ceiling allowing any exit of length at most three.

* At `1423321` the ceiling is **six**. Closure through lengths four and five gives respectively 8 and 14 labels, none paying by length. The path `302→906→111→5604` has lengths `4,6,5,3`, with shifts `p+5,725p+1,59p+1`. In particular the middle step takes a divisor smaller than the old cost.
* At `32044321` the ceiling is **five**. Closure through four gives only four labels; `6933→6410713→43→621014→62` has lengths `4,5,5,5,3`.

Replay: `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z127_wild.py`. This is not a classification of arbitrary ES exits on visited labels.

**Next test.** On active price-five shifts surviving §2, is there a terminal-free directed closure through length six from all of (4)? The first test should use the z126 `R=5` prefix with the small `2Z` and the distant `2W` both present. The paths above give no selection argument for a shortening, and in particular no way to force the new divisor smaller than the cost when the two blocks contain a non-two digit. Larger H requires further input regardless.
