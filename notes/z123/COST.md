# COST — arithmetic donors and their specialization

## §0

Result: An explicit donor without internal portal gives `m≤2` throughout `p≡9 (16)`; more generally one can force particular windings from divisors at the prescribed p. Every fixed finite rational-function menu of positive paired returns, **even allowing even windings**, fails on a progression of primes, via a continuity test on the full word matrices.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§6,8–10 (word geometry and endpoint identity), [SWITCH](../z121/SWITCH.md) §2 (portal lemma), [LOAN](../z122/LOAN.md) §§1–2 (for §2's loan consequence only); Dirichlet for infinitely many primes in the obstruction.

Scope: Full undeleted directed graph, prime `p≡1 (4)`. `m` is the minimum over nonempty directed O-returns, **not** the odd minimum `r`; symmetric odd and specified-center minima may be larger still. No pointwise bound by three for r, no claim of ES or eventual ES. In particular supplying even donors is not the same as shortening an odd return. The §3 menu has finitely many templates with fixed run counts and exponents in ℚ(t) evaluated at `t=p` only. It does not exclude divisor-dependent choices, multi-parameter or growing menus, or nonpolynomial loops. Priority unchecked.

Review: §§1–3 cross-model [Opus 5.5](../../data/z123/xreview/REVIEW_COST_OPUS.md) at `34d4884b9`, ACCEPT-WITH-FIXES (F1–6 addressed). Line-by-line proof and scope checks, 1732 exact donor identities plus prefix, rational-sign and specialization checks. Upstream results taken as stated; no graph search, computation of minima or external priority search.

Triage: BARRIER-SCOPED (plus a partial donor supply)

STATUS delta: none proposed

| Screen | Where used |
|---|---|
| F1 odd squares | The even-cost constructions need not break at odd squares. In all three alternatives of (2) odd cost means `L≡2 (4), h≡3 (4)`, and p is minus a unit square mod h, so Jacobi-negative there. By contrast §3 obstructs both winding parities on a square class `1 mod M`. |
| F2 numerator eight | The two width-two shears do not require the even Type II multiplier needed for 8. At 241 even cost says nothing about 8; 131 outside the prime class. |
| F3 composite 4545 | The endpoint algebra alone is not prime-specific. Realization, private portal geometry and strong connectivity use the prime setting of EISEN §§8,10 and SWITCH §2. Even cost and cost three would not force II there. |
| F4 restricted | No universal ★, López or `II₁` claim. The even donors are not obtained by doubling such a hit. They do not overcome the `II₁` miss at 3361 or the other restricted misses. |

## 1. Divisor supply in the undeleted cone

Write normalized tapes as lists of powers alternating from A, where

    A=[[1,0],[2,1]],   B=[[1,−2],[0,1]],   H_t=[[0,1],[t,0]].

Thus `H_p F = G H_p` with F,G both positive, starting and ending A and each containing B, is an actual based return. This uses the geodesic realization in EISEN §10: the tile-tree words are already reduced, and a common edge cannot have the two required directions. The winding is the sum of the two switch counts divided by four. Winding one gives **full** Type II, not just `II₁` (EISEN §6).

Let `L≥2` be even, and let an integer `h>1` have

    h = 1+L(2d−1),   d≥1 integral.                                      (1)

Write `s=1+(L−1)(2d−1)`; then `Ls=1+(L−1)h`, and `L,s` are even and in `(0,h)`. The following three alternatives each give a return of winding **exactly `L/2`**:

    h | p+1,               h | p+L²,               h | L²p+1.          (2)

In particular

    m ≤ min{2^(v₂(h−1)−1) : 1<h | (p+1)/2} ≤ 2^(v₂(p−1)−2).          (3)

Indeed one may set `L=2^v₂(h−1)` in (1). The bound depends on the specified prime; it does not improve the uniform large-p order of [FLOW](../z120/FLOW.md). When `h≡3 (4)` divides `p+1`, the first test is just the elementary ★ branch `p=(4d−1)((p+1)/h)−1`. Absent this branch, (3) always uses even windings.

**Proof.** Use the negative continuant K (tridiagonal determinant with off-diagonal entries −1). The list U of L half-digits `d,1,…,1` has doubled-digit continuant h: for a string of j twos the value is `j+1`. The list with its first digit deleted gives L, that without the last gives s. Consequently the two available even HJ denominators a of h from U and its reversal are `L,s`, inverses of each other mod h. Write `U_L=U=(d,1,…,1)`, `U_s=rev U` and `a′` for the other denominator (they may coincide). Use EISEN §9 on the exact pair

    (a,b)=(L,L),       (s,L),       (L,s)

in the respective alternatives of (2). In each case `p a + b ≡0 mod h`, hence also mod `2h` by parity. Likewise `p b′ + a′ ≡0 mod 2h`. Explicitly the normalized tapes are

    F=(U_a, (p b′+a′)/(2h)),    G=((p a+b)/(2h), U_b).                (4)

For instance with sign `ε=(−1)^(L/2)` the matrix of the even prefix on F has second column `ε(a,h)ᵀ`, lower left `−εa′`; after its last A power the lower left becomes `εp b′`. The even suffix on G starts B and has first row `ε(h,b′)`, lower left `−εb`; after prepending the indicated A its lower left becomes `εp a`. The determinants fix the remaining entries. Both words have L switches. The last two tests of (2) give Fricke-symmetric pairs (`G=rev F`). The first need not.

## 2. At degree two the supply is independent and can finance an actual loan

When `L=4`, (1) means `h≡5 (8)`. Thus **any** divisor in `5 mod 8` of `p+1`, `p+16` or `16p+1` supplies a degree-two donor. If `p≡9 (16)` one always has `h=(p+1)/2`, giving the especially simple

    p=16d−7,    F=(d,1,1,1,6d−2),    G=(4,d,1,1,1).                 (5)

There is no winding-one subreturn concealed by retiming in **any** of these degree-two donors. In (4) the middle A-run of F has length one; an internal projected O visit would be an actual visit by SWITCH §2, requiring a split inside that run since each of the two nonempty O-returns must use a B and have exterior A's. This also applies when `U_a` is reversed. For the first alternative of (2), there is no internal E visit either: the two B-runs of F have length one, whereas a visit to E would require consecutive B letters at the seam (a portal leg from O ends B on F and the next begins B). These assertions concern the supplied word pair, not its distinct products or other paths at p.

Suppose for one such p that the global odd minimum satisfies `r>1`. Then `m=2`. A complementary pair as in LOAN §2 can be built **at any such r**, without any further even-cost hypothesis: take this donor C and `D=C^((r−1)/2)` by actual concatenation, so `ν(D)=r−1`, `ν(C)+ν(D)=r+1`. For any specified minimum odd return P, that lemma gives an actual target `D P⁻¹ C` reversing a single stretch of a retiming of P. At least one negative letter survives reduction: otherwise the resulting directed pair would already give winding one, contrary to `r>1`. This is a direct corollary of LOAN §2, which at `r=3,m=2` already allows two copies of a single return. The inputs here are the donor and the power choice for general r. This is a loan supply but **not** a shortening: both unmatched intervals may cover almost all of P, and there is no claim of a second disjoint loan, one-run reversal, or half loan. At a specified symmetric minimum the global-minimum hypothesis of this argument may be unavailable.

## 3. An obstruction even for degree-two supply

**Continuity lemma.** Fix any odd tape lengths `2k+1, 2l+1`, `k,l≥1`, and let each run exponent be a continuous real function of t on a connected interval `I⊂(0,∞)`. At every t require `H_t F(t)=G(t)H_t`, with the same alternating words as above evaluated by real shears. If all exponents are ≥1 at some point then **every exponent on both lists is strictly positive throughout I**. In particular if `1∈I` the exponents at 1 cannot all be integral, even if originally allowed to be zero or negative there.

For the proof put the doubled exponents of each word on the diagonal of its continuant matrix, with off-diagonal entries −1. Both matrices are positive definite at the starting point by the all-2 comparison. For a list of odd length `2k+1` the `(2,1)` entry of its shear matrix equals `(−1)^k` times the full determinant and its `(1,2)` entry equals `(−1)^k` times the determinant with first and last rows and columns omitted. This is the two-term continuant recurrence, also valid at zero digits. By the paired identity

    F₂₁=t G₁₂,        G₂₁=t F₁₂.                                    (6)

The subset of I where both matrices are positive definite is open. At any limit point in I both are positive semidefinite. But for either positive semidefinite matrix the interior principal submatrix is positive definite: a null vector extended by zeros would have zero quadratic form, hence be killed by the full matrix, impossible by the first row and then the consecutive rows. So the right sides of (6) are nonzero and both matrices nonsingular, hence positive definite. The subset is therefore closed as well and fills I. Their positive diagonals prove the assertion. At `t=1` integrality would now give nonempty positive words in the free level-two generators with one obtained from the other by `A↦B⁻¹, B↦A⁻¹`, impossible. Equivalently a positive A-ended word has lower left strictly dominating its upper right in absolute value by the continuant recurrence, contradicting (6) in both directions.

**Consequence.** For any finite menu of pairs of such tapes, with arbitrary lengths fixed per template, all exponents rational functions of t over ℚ, there is a positive integer M such that at **every sufficiently large prime `p≡1 mod M`** none of them is a positive paired return. M can be required divisible by 840 or any prescribed integer. At winding one this is the word analogue of the Mordell–Schinzel square-class obstruction (FRONTIER B1; compare `Z56_FAMTRY.md` Prop. 2.2, z74 fixed polynomial menus, `notes/z117/CAT4.md` §12). The additional step here is positivity transport to `t=1`: the same obstruction reaches even windings without any ES decoder.

Indeed each template paying at unbounded primes has only polynomial exponents. A nonzero proper fraction after polynomial division tends to zero, while the polynomial part takes values of bounded denominator on integers. Thus a nonpolynomial rational function cannot keep taking integral values. The paired identity must also be a polynomial identity by unboundedly many evaluations. Take M divisible by all denominators of coefficients of the surviving templates. One successful prime `1 mod M` would force all exponent values at 1 to be integers. Apply the lemma to `[1,p]`. Discard finitely many remaining primes from the other templates; Dirichlet gives infinitude of the progression. In particular the valuation in (3) is not eliminated by a fixed list of rational constructions.
