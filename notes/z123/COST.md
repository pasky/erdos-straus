# COST — arithmetic donors and their specialization

## §0

Result: An explicit donor without internal portal gives `m≤2` throughout `p≡9 (16)`; more generally one can force particular windings from divisors at the prescribed p. Every fixed finite rational-function menu of positive paired returns, **even allowing even windings**, fails on a progression of primes, via a continuity test on the full word matrices. R2: a regular continued fraction of an auxiliary divisor of `p−1` gives a return with no internal portal, including cost two throughout `p≡17 (32)` and cost `O(v₂(p−1))` along infinitely many valuations. Together, §1 (`p≡5 (8)`, cost one), §2 (`p≡9 (16)`) and §4 (`p≡17 (32)`) give **`m≤2` for every prime `p≡1 (4)` with `p≢1 (32)`**.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§6,8–10,13 and [MINWIND](../z115/MINWIND.md) §1 (word geometry, endpoint identity and nonempty portal legs), [SWITCH](../z121/SWITCH.md) §§1–2 (projected portal criterion and retiming lemma), [LOAN](../z122/LOAN.md) §§1–2 (for §2's loan consequence only); Dirichlet for infinitely many primes in the obstruction. §§4–5 use elementary continuants, the same realization and portal rules, EISEN §5's character identity and quadratic reciprocity. Finite replay EVIDENCE only.

Scope: Full undeleted directed graph, prime `p≡1 (4)`. `m` is the minimum over nonempty directed O-returns, **not** the odd minimum `r`; symmetric odd and specified-center minima may be larger still. No pointwise bound by three for r, no claim of ES or eventual ES. In particular supplying even donors is not the same as shortening an odd return. The §3 menu has finitely many templates with fixed run counts and exponents in ℚ(t) evaluated at `t=p` only. It does not exclude divisor-dependent choices, multi-parameter or growing menus, or nonpolynomial loops. Priority unchecked.

R2 scope: §4 needs a specified `4∣D∣p−1` with odd cofactor and the stated CF parity pattern. In the new range `8∣D` it gives upper bounds for m only, not for r or the symmetric or centered odd minima. Each such donor costs at least `log₂D/(2 log₂3)` (§5), not a lower bound for m. Fixed D confines (10) to `v₂(p−1)=v₂(D)`; at `t=1` its doubled digits `x=y=1` give half-integral exponents. Thus it is consistent with §3, whose excluded progression can have `2D∣M`.

Review: §§1–3 cross-model [Opus 5.5](../../data/z123/xreview/REVIEW_COST_OPUS.md) at `34d4884b9`, ACCEPT-WITH-FIXES (F1–6 addressed). Line-by-line proof and scope checks, 1732 exact donor identities plus prefix, rational-sign and specialization checks. Upstream results taken as stated; no graph search, computation of minima or external priority search.

R2 review: §0 edits, §§4–5 and `scripts/z123_cost.py`, cross-model [Opus 5.5](../../data/z123/xreview/REVIEW_COST_OPUSC.md) at `567667d7f` (diff from `f9b20bf5c`; report `d6c208af8`), ACCEPT-WITH-FIXES (C1–5 addressed). Proof checks and independent symbolic paired identity and `t=0` portal certificate for all 1844 admissible `(D,U)` with `4∣D≤1024`, plus lane script replay. §§1–3 and upstream inputs checked at interfaces only; no graph search, computation of minima or external priority search.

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

## 4. R2: much shorter donors from a regular continued fraction

The construction is for a **specified p**. There is no density or equidistribution input. In §§4–5 use **doubled exponents** as digits, so positive even digits are legal. Let

    p = Dv+1,    4 | D,     v odd positive,
    D/U = [a₀; a₁,…,a_j]    (ordinary positive CF in lowest terms),

with first and last digits odd and at least three, and all intervening digits even positive. Also allow the one-digit `[D]`, `U=1`. For the ordinary CF the signs are **plus**, not those of K.

**Theorem.** These data supply a directed O-return of cost

    ν=(Σ a_i)/4,                                                       (7)

with no internal visit to O or E on **any** retiming. In particular it is not a concatenation of lower-cost returns at O. For `8|D` the cost is even. For `D≡4 (8)` it is odd but cost one is already available by §1 (`h=(p+1)/2`). The point below is the even-cost donor, not a way to turn an even period into an odd one.

For instance with `D=16,U=3`, the list `[5;3]` gives cost two for **every** `p≡17 (32)`, improving (3)'s valuation-only bound four and extending §2's loan consequence throughout that class. Explicitly take doubled tapes

    F=(1+11v, 4,2,2, 2+8v),         G=(2,2,6, 1+5v,2).                (8)

No hypothesis on the factorization of `p+1` or the odd part v enters.

**Proof of the construction.** Write `J(u/w)` for the negative HJ digit list of `u/w>1` (successive ceilings), and put

    T=D−2U,   X=U⁻¹ mod D in (0,D),
    L=rev J(D/U),            M=rev J(T/(T−U)).

We have `3U<D` since `a₀≥3` with a positive tail or `D/U=D≥4`, and U is odd since `(D,U)=1` and `4∣D`. The lists L,M have all digits even; they have odd lengths and

    |L|+|M|=Σ a_i−2.                                                  (9)

Here are details. In converting a nonsingleton ordinary CF starting at index zero, take `a₀+1`, then for each odd index append `a_i−1` twos, and for each positive even index append `a_i+2` (or `a_i+1` at the last index). This is the identity `a+1/x=(a+1)−1/(x/(x−1))` iterated, since `x/(x−1)=2−1/((x−1)/(x−2))`. Apply it also to

    T/(T−U) = 1+1/(D/U−3) = [1; a₀−3, a₁,…,a_j].

When `a₀=3`, absorb `1;0,a₁` as `a₁+1` before applying the rule. In particular if `a₀=3,j=1` this is the singleton `[a₁+1]`. Thus all output digits are even. The two lengths are `Σ_{i odd} a_i + 1[j even]` and `a₀−3+Σ_{i>0 even} a_i + 1[j odd]`. For the one-digit input `[D]` the HJ lists are instead `[D]` and `D−3` twos. This proves (9). Both lengths are odd also by parity of the continuants D,T.

Use the doubled lists

    F=(x, M, z),                G=(L, y, 2),
    x=1+Xv,          y=1+(T/2)v,          z=2+(D/2)v.                  (10)

These digits are positive and even. For K of an odd list of even digits, deleting either end yields a value `≡(−1)^((length−1)/2) mod 4` by recurrence. On deleting the last digit of L and M one gets U and `T−U≡U mod 4`, respectively, so their two signs agree. Thus `|L|≡|M| mod 4`, giving `4∣Σ a_i` by (9) and oddness of the lengths. The signs in the full matrix continuant formulas agree; suppress the common sign. K of L is D; deleting its first digit gives X, by the identity `K(delete first)·K(delete last)−K(full)·K(delete both)=1`. Similarly on M the first-deleted value is

    B=((D−X)T−2)/D.

Indeed this is integral since `XT≡−2 mod D`. It lies in `(0,T)` since `D−X≥1` and `T>2` (in the remaining case `D=4,U=1,T=2`, the formula gives `B=1`). Writing `XU=1+cD` gives `B=T−X+2c`; multiplying by `−U` modulo T gives `B(T−U)≡1 mod T`.

The first-deleted and last-deleted values for a full odd tape are its top-left and bottom-right entries, up to the suppressed sign. Thus on G its lower left and two diagonals are

    2Dy−D−2U = pT,     (2y−1)X−2c = (pTX+2)/D,     Dy−U=(pT+D)/2.

On F the upper right is T and the diagonals are `zT−(T−U)=(pT+D)/2`, `xT−B=(pTX+2)/D`. This verifies the paired identity by determinant. The length formula (9) gives (7).

**No internal portal.** Replace p in (10) by t and v by `(t−1)/D`. The matrix identity holds identically. Let `K_i(t)` be the continuant of the first i doubled F digits, `K₀=1`. With `n=|M|+2`,

    K_n(0)=0,      K_{n−1}(0)=2/D,      K₁(0)=1−X/D.

Every `K_i(0)` for `i<n` is positive: the §3 proof works for `t>0`, and at zero gives a positive semidefinite full matrix, whose proper leading minors stay positive by propagation from the opposite end. Since all interior digits are ≥2, the sequence up through `K_{n−1}(0)` is convex, hence bounded by 1. At a partial run in positions `2≤i≤n−1`, the corresponding continuant at zero is between `−K_{i−2}(0)` and `K_i(0)` by linearity in that digit. It **cannot vanish**: the coefficient of x in this prefix is the continuant of a nonempty prefix of M, possibly with its last digit shortened to a positive even digit. Thus it is in `[1,T]` by monotonicity and growth; `T<D` while `x(0)` has reduced denominator D. Its value at p is an integer congruent modulo p to the value at zero (denominator D prime to p). The latter has nonzero numerator of magnitude at most D, so the former cannot be a multiple of p.

On F the just changed entry of the bottom row equals this prefix continuant up to sign. During the first A-run that entry advances by two from zero to `x<p` (indeed `X<D`); in the last A-run it lands on a multiple of p, with nonzero step mod p by unimodularity and run length `<p`. Thus both bottom entries are nonzero mod p at every proper nonempty letter prefix. By SWITCH §1 the prefix chart's bottom row `[c:d]` would require `c≡0 mod p` at projected O or `d≡0 mod p` at projected E. Neither can occur, independently of retiming. An actual internal visit could not have empty f prefix or suffix, by the forced nonempty tapes on O-returns and on portal legs (EISEN §§8,13; MINWIND §1).

**Parity.** The bottom-right entry of F is `±(pTX+2)/D`. Its character mod p is `(2D/p)` by `p≡1 (4)`. Since D divides `p−1`, every odd prime divisor of D has positive character by reciprocity. Now use the supplement at two and EISEN (5). ∎

## 5. Shortening a whole sequence of donor formulas

Take `D=2^k`, `k=v₂(p−1)`. For any ordinary list W from §4 of length ≥2, replace its last digit a by `a−1,a+1` and append the reversal of W with that last digit omitted. The resulting list has **numerator squared**, sum doubled and again has the required parity. Indeed if the positive continuant of W is D and that without its last digit is b, the new value is `(D−b)(D+b)+b²` by splitting the list at the new middle. This is the elementary positive folding identity. Thus from each seed the cost grows only **linearly in the valuation** along its entire doubling sequence:

| ordinary seed | k | cost | all `v₂(p−1)=2^j k`, `j≥0` |
|---|---:|---:|---:|
| `5,3` | 4 | 2 | `2·2^j` |
| `3,8,5` | 7 | 4 | `4·2^j` |
| `3,2,14,5` | 9 | 6 | `6·2^j` |

For all even `k≥4` one also has the list `2^(k/2)−1, 2^(k/2)+1`, cost `2^(k/2−1)`. The `O(k)` bound is only along the listed doubling sequences, not for every k: the elementary fold only doubles k, and the one-digit fallback costs `2^(k−2)`.

In fact the linear order along those sequences is optimal **within §4**. The ordinary continuant recurrence gives `D≤∏(a_i+1)`. For `a≥2`, `log₂(a+1)/a` decreases, so `log₂D≤(log₂3/2)Σ a_i`. By (7), every §4 donor therefore has `ν≥log₂D/(2 log₂3)≥k/(2 log₂3)`. A uniform bound on m along unbounded k, if true, requires other returns.

**Replay (EVIDENCE).** `scripts/z123_cost.py` tests the matrices of (4) for `L=2,4,6,8`, `1≤d≤6`, the derived tapes (10) with `4|D≤128` for all admissible U, and in the latter case the proper f prefix rows mod p, at primes `p≡1 (4)` below 4000. Single engine, 1732 and 1230 pairs respectively; also seven folds at each displayed seed. These are arithmetic tests, not a graph or minimum search.

```
ulimit -v 900000
timeout 25 uv run --offline --no-project python -B scripts/z123_cost.py
```
