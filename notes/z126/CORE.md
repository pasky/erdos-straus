# CORE — leave the middle, even when neither prefix shrinks

## §0

Result: At 2521 a primitive `5+5` refit preserves the whole **state (4) at one cut** and exposes a paying outer label; no middle label on **any** sum-minimizing winding-three pair pays, and all three-pivot tests at all cuts of depths 2, 6 and 10 fail with the least common inward label.

R2 result: A depth-five transfer divides an inner label by a neighbor and can pay Type I from an arm off the K4 locus (`y>1`, i.e. `K(u,v,w,b)≠p`). On selected progressions (§9) there can be arbitrarily many such asymmetric refits with the *same* rigid opposite arm, all giving distinct triples at one inverse label. These primes already have unrestricted winding one (`2399|p+32`); the construction is about combining refits, not descent from a global minimum three. At 3835969 none of the three payment labels of the example occurs among the three conventional labels of any K4.

Label: PROVED rel. [TILT](../z124/TILT.md) §§1–5, [EISEN](../z114/EISEN.md) §§5,6,8,10 for the word dictionary, [MINWIND](../z115/MINWIND.md) §7 and [OFFAXIS](../z124/OFFAXIS.md) §1 for trace conventions. CERTIFIED finite arithmetic in §4 (author and independent Opus engines, set-level agreement). §5 CONDITIONAL on Schinzel H, alternatively on a lower bound for linear prime tuples (also Dirichlet, and standard quadratic ideal and unit facts in the alternative).

R2 label: §§7–9 PROVED rel. the same word dictionary, [SWITCH](../z121/SWITCH.md) §1 and Dirichlet for infinitude; only the additional simultaneous minimum claim in §9 is CONDITIONAL on Dickson. §10 examples CERTIFIED (author engine plus two independent Opus arithmetic replays).

R2 review: Opus 5.5 [C](../../data/z126/xreview/REVIEW_CORE_OPUSC.md) `ac8aa551a`, [D](../../data/z126/xreview/REVIEW_CORE_OPUSD.md) `35e0f5cb4`, both ACCEPT-WITH-FIXES on `0e1f20b1d`. Both checked §§7–10 by hand and independently replayed the four transfers, primality checks and exhaustive K4-label exclusion at 3835969. C tested (16) at M=2,3 (probable primes, including one Dickson example) and bounded F1 screens; D tested M=3 (probable prime) and compared independent lifts (14) with the author's arm sets at 2521, 3361, 4129. Family join checks used the author's construction. No re-audit of upstream results, priority or the subsequent fixes; C R1–6 and D F1–6 addressed.

Scope: One prescribed prime `p≡1 (4)` in §§1–4 and §§7–8; §9 gives sufficient families, not a prescribed-prime supply theorem. A payment and a restriction on local descent, **not** ES in general. Minima at **exact** winding three, not a prime with unrestricted minimum odd winding three. No symmetry or prescribed midpoint condition.

Review: Opus 5.5 [A](../../data/z126/xreview/REVIEW_CORE_OPUS.md) `b211282d9`, [B](../../data/z126/xreview/REVIEW_CORE_OPUSB.md) `b41f13563`, both ACCEPT-WITH-FIXES on `c643580e5`. A checked §§1–4 by hand, replayed §4 independently including arm and output sets, ES list and traces, and read §5. B checked §§5–6, §1–4 dependencies and independently checked triples, pivots, refits and the §3 exit. No fresh review of the upstream geometry, priority or the edits below; A F1–4 and B F1–5 addressed.

Triage: METHOD-CX / BARRIER-SCOPED (R1); NULL for master-file purposes (R2 positive transfer, not universal supply)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The initial odd pair needs the nonsquare sheet (EISEN (5)); a bare continuant identity does not supply that input. R2 uses the Type I divisibility, impossible for an odd square with unit factors by ET Prop. 1.6. |
| F2 numerator eight | The two width-two alphabets give 4. No extra even Type II multiplier is imposed; R2's Type I example even has odd D. No inference at 241; 131 outside the prime class. |
| F3 composite | Prime-level realization only. Even requiring all formal labels to be units does not by itself force descent to one: at 4545 use the MIN lane's undoubled `(1,3,7,1,1,10,1241)` and its reverse (unit winding three; no formal one by EISEN §§6,9). No such implication is used. §10 gives a nonunit arm paying a Type I-shaped identity there, not a formal one. |
| F4 restricted | Both types; no ★ or `II₁` restriction. At 3361 the winding-one minimum half-sum is 30 by TILT §5; at 2521 the López Type A line fails, but §§3,10 pay Type I. §9 does not assert global sufficiency of this Type I subfamily. |

No local-to-global, signed-to-positive, or group-to-divisor passage. The exact moving factors in §2 are of `pv+b` or `p+4ub`; the final test uses actual divisors. Varying p in §5 is **only to obstruct a method**, not for the exit.

## 1. What the smallest primitive middle would imply

Use normalized alternating tapes from A. All run lists below give **undoubled** powers, including in `K`, where the recurrence is `K(W,t)=2t K(W)−K(W without its last entry)`, `K(∅)=1`, `K(t)=2t`. Let `E_{ij}` be TILT (1) with these doubled diagonal entries. The label at a cut after `i,j` runs is `d=E_{ij}`, its neighbors `x=E_{i−1,j}, y=E_{i,j−1}`, and `z=E_{i−1,j−1}`, with `xy−dz=p`. Depth is `i+j`. On a return of winding r the switch rectangle ends at depth `4r` (omit the last run of each tape). A cut is formal; we only require the output tape identity, which realizes a positive path by EISEN §10.

Fix **odd** r. At each end take `s=2r−1` steps, normalizing each arm separately by tape exchange to i odd, j even. Write `a=2A,c=2C` for the two labels, and `x,y` and `X,Y` for the neighbors. Join by two additional switches. In TILT (7) the middle label q must divide `A+C` (straight) or `p+4AC` (crossed), and

    (q mod 4A, q mod 4C) = (−x,−X) or (−y,−Y).                     (1)

These tests suffice as well. In either case `q≡3 (4)`: `s≡1 (4)` gives `x≡y≡1 (4)` by the recurrence. Minimize `A+C` over this exact winding, when nonempty.

**Peel rule.** If `x≡1 (4A)` then the left arm may be replaced by just `(A),∅`, keeping q and the right arm, since `xy≡p (4A)` gives `y≡p (4A)`. The cost becomes `(r+1)/2`. If both arms qualify this pays Type II. This need not use any scale content. At a hypothetical **global** odd minimum `r>1` the one-sided peel is thus excluded if `r≡1 (4)`, but can give a strict **even** descent when `r≡3 (4)`.

For `p≡1 (8)` and `A+C≤3`, either there is such a payment or, orienting from the smaller end,

    (A,C)=(1,2),   x≡y≡1 (4),   X≡Y≡5 (8).                       (2)

Indeed at label 2 peeling is automatic and at 4 the only other possibility is 5, its own inverse mod 8. In (2) straight `q=3` always works. If `p≡1 (24)` it works crossed as well, the mate being `(p+8)/3`. Thus at a global odd minimum with no Type II and half-sum ≤3, `r≡3 (4)` and we have a cheaper even return with the **full other arm** retained.

**Primitive** means just that the two shrink gcds g of TILT (6) are one. This holds in (2). On the left this follows from `g|A`. On the right `g|2`, but `X≡1 (4g)` by the continuant recurrence: in the two even-length factors all nonconstant terms contain at least one of each alternating type, and in the product of the two deleted-first factors of odd lengths at least one carries `2g` and the other 2. More explicitly, on the f list every A power is divisible by g, on the g list every B power; an even-length continuant is `±1 mod 4g`, and the odd g tail starting in B is `0 mod 2g`. The same congruence holds for the other gcd h when present, by using the f tail (and any empty-prefix deleted-first term is zero). So the right arm has **h odd**, not necessarily one. For example at `p=769`, `F=(1,18,2), G=(195,11)` has state `(4;61,13,6)`, `g=1, h=3` (Opus A F1).

**A restriction on moving the middle.** For any two labels q and Q at distance `j≥1` on a common antidiagonal of the rectangle,

    q Q > p j².                                                    (3)

Indeed at coordinates `(i,k+j),(i+j,k)` their product minus `E_{i,k} E_{i+j,k+j}` is `p K(F_{i+2},…,F_{i+j}) K(G_{k+2},…,G_{k+j})`. Expand the rank-two formula TILT (1); each two-by-two minor of the one-tape continuants is the intervening continuant by the recurrence starting with adjacent determinant one. Both factors are ≥j by comparison to all powers one. The subtracted product is positive. Thus at `p≡1 (24)` on a pair with middle 3, *every other* depth-`2r` label is at least `(p+8)/3` by its class `3 mod 4`. None can be a Type II additive offset `e=4Dab−p=(a+b)/d`, since `e≤ab+1≤(p+e)/4+1`. This does **not** exclude static or inverse payments or a Type I additive payment.

## 2. A refit outside the scale orbit

At r=3 write the whole left arm as `(F,G)` of lengths `(3,2)`, `(1,4)` or `(5,0)`. Keep the entire state

    (2A; x,y,2b),         xy=p+4Ab,      p∤b.                       (4)

Here `2b` is the inward label at depth three obtained by backing off one step on **each** tape. The last shape is excluded since the boundary `z` there is a multiple of p (also `K(F)≥6` at length five). There is at most one `(1,4)` refit: `x,2b` are the full g continuant and its penultimate, so successive ceiling divisions recover its digits from the end. Then `2A=2u x−p K(G without first)` determines the f power u. Check the positive lists and (4).

**Two-box refit.** For all `(3,2)` replacements put

    F=(u,v,w),    G=(s,t),    R=4uv−1,    e=4us−p.

One need only try positive u or v up to

    H=(b+√(b²+3(p+3)))/6.                                         (5)

At u try the positive factorizations `R e=p+4ub`, recovering `v=(R+1)/(4u), s=v e−b`. At v try the positive factorizations `R s=pv+b`, recovering `u=(R+1)/(4v), e=4us−p`. In both cases require positive integers and

    t=(x+R)/(4b),     w=(y+e)/(4b)       positive integers.          (6)

These are **all** conditions. A new `(3,2)` factorization can change both initial powers, the inner letters and **all three** depth-two labels, without changing either actual neighbor in (4), any subsequent run, or the half-sum. Within this shape, (4) preserves the rectangle for `i≥2,j≥1`, **not** the entire grid. At the smaller state `(2b; e,R,2u)` one is not preserving the full chart.

*Proof.* The first three steps give `E₂₀=R, E₁₁=e, E₂₁=2(v e−s)=2b`. This implies both factorizations and conversely either test gives `v e−s=b`. The neighboring entries `E₂₂,E₃₁` are x,y by (6); the determinant gives (4), so the remaining rectangle follows with no re-rounding. Since `e≥3`, `p+4ub≥3(4uv−1)`, implying `h(3h−b)≤(p+3)/4` at `h=min(u,v)`. This proves (5). ∎

Here and below **paying a label j** (`j≡3 (4), p∤j`) means any of [ESCAPE](../z121/ESCAPE.md) §2's three pivots. Namely, set

    S_j=(j+1)/4,    X_j=(p+j)/4,    Y_j=(pj+1)/4.

Two opposite divisors mod j of one of `p S_j, p X_j, Y_j` give a completion at denominator `p S_j, X_j, p Y_j`, respectively. Conversely these tests exhaust the completions at these denominators. For `j/N` in lowest terms, `a+b=h j`, `a,b|N` give denominators `hN/a,hN/b`; necessity follows by factoring `(j y−N)(j z−N)=N²`. It is enough to take `ab|N` by cancelling a gcd. Thus after (6) one may leave the middle by using **either** R or e for either type; in particular this is not restricted to the fold `b|u gcd(s,v)²` of [ORBIT](../z123/ORBIT.md) §2.

**Search-free peel in the other shape.** A `(1,4)` arm of label **2** with `F=(u), G=(s,1,j,1)` already pays. Put `h=4j−2`, `Q=4s h−(h+1)`. Then `u Q=p h+1`. Thus `u+1=K h` and `p=(4s−1)u−K`. Reducing mod 4 gives `K(h+1)≡0 (4)`, so `K=4l`. Hence `u=4hl−1` divides `p+4l` and is `−1 (4l)`: this is the crossed `(1,l)` one-turn test (1). Equivalently the **old outer** depth-two label `R=4s−1` on the g axis now pays: `X_R=lQ` and `Q=Rh−1`. This can require leaving the small half-sum completely. The payment itself is López Type A; at `j=1` compare [Z73_PROBE_FORCING](../../Z73_PROBE_FORCING.md) §2's `2p+1` criterion. It is the recognition inside a five-step arm that is useful here.

## 3. A primitive exit at 2521; two tempting shortcuts

Take `p=2521`. The two left and one right possibilities below all have **both** power gcds one, and share `b=5`:

| arm | F | G | label | x | y |
|---|---|---|---:|---:|---:|
| L | 1,1,44 | 842,4 | 2 | 77 | 33 |
| L′ | 13,2,3 | 49,9 | 2 | 77 | 33 |
| R | 1,1,43 | 842,10 | 4 | 197 | 13 |

They satisfy (2). The half-sum three minimizes at winding three since a sum of two would need a divisor `3 mod 4` of `p+4=5²·101`. Take the straight f splice at 3. The starting tapes are

    (1,1,44,20,1,25,43,1,1),     (842,4,325,10,842).

Not **one** label at depths 2,6,10 pays by the three pivots (§4). In the v box take `v=2` (even just the other half-label C): `pv+b=5047=103·49`. Formula (6) gives L′. Thus we replace only the first three and two runs respectively. The new outer cut `(1,1)` has `e=27`; now `Y₂₇=17017=11·17·91` and `17+91=4·27`. We get the actual Type I denominators

    748, 4004, 42899857.

The selection of the new arm needs no successful denominator test on the old data. It need not preserve an old projected slit. Here `g=h=1` on all three displayed arms; in the two displayed joins 16 of 45 grid entries change, including the depth-six label at `(6,0)` (Opus A F2).

**Whole-matrix scaling cannot change a higher winding to one.** Even if we take an arbitrary positive rational diagonal conjugation of the **entire** first word F and ask only that the new pair have integral positive words (allowing all possible recodings), a one-turn result requires that the original already have one turn. In fact any other based positive pair at the same p with the same two absolute diagonal entries, even interchanged, satisfies this rigidity.

Write the absolute f entries as `[X,2u;2pv,Y]`, so the normalized g entries are `[Y,2v;2pu,X]`. For the internal list W of F, dropping both outer powers, `K(W)=2u`. The two continuants B,C obtained by omitting one end of W are in `[1,2u)` and `X+Y≡−B−C (4u)` by continuant expansion. Thus `4u|X+Y+2` forces `B=C=1`, exactly three f runs. A one-turn pair with these diagonals has `X=4Dda−1,Y=4Ddb−1` and `uv=(XY−1)/(4p)=Dd²` by EISEN (7), with `d|a+b`. Therefore `4uv|X+Y+2`. Apply the preceding argument on **both** original tapes. This does not forbid a drop between two larger windings or changes of just one diagonal.

## 4. How much freedom still misses? Exact finite test

**At 2521, for every half-sum optimizer at exact winding three:**

1. Both shrink gcds are one. **Every** label of the middle antidiagonal misses all three pivots, not just 3 on one chosen shuffle. In particular no replacement can reach one keeping any of these as **any** middle label: for one-turn words `(u,v,w),(s,t,z)` the three labels are the additive offset `4us−p` and the two static labels `4uv−1,4st−1` by EISEN (7); `us,p uv,p st` are exactly the three denominators.
2. Neither direct nor inverse payment occurs even after changing both diagonals while retaining just the absolute whole-word trace (conventions of MINWIND §7, OFFAXIS §1).
3. Restrict the minimizing splits further by requiring the **same b** on both arms of (4), as in §3, and minimizing that b. The least common b is **3**. Even with **arbitrary** re-realizations of both arms there, varying both x,y on each, both splice types and all cuts, **none** of the labels at depths 2,6,10 passes any of the three tests. For example take `(4,23,2;158,43)` and `(4,23,1;158,73)` as left and right arms. Thus insisting on smaller b in the successful refit of §3 can be counterproductive. This is a minimum *with the common-b constraint*, not a claim that the least b on each side separately is three.

This is not a prime where global odd winding three is known or even possible: `(2,14,159),(318,7,4)` is a one-turn pair. The minima in 1–3 are taken over **all** pairs at the specified winding before the extra restriction in 3. No global exclusion of an escape through a turn or an arbitrary exterior position is claimed.

**Exhaustion.** The divisors `3 mod 4` of `p+8` are 3 and 843, both 3 mod 8, so (1) forces exactly (2) at half-sum three. A `(2,2)` label pair cannot join by §3. Every combination in (2) admits both straight choices at 3 and both ordered crossed factorizations. A crossed g-first splice just interchanges the factor order and the switches commute; for straight g-first interchange both tapes. Reversing the full return or exchanging both tapes makes the normalizations harmless for the tests.

To enumerate *all* arms one need only traverse one bounded shuffle per arm. Choose a minimum-sum shuffle from `(1,0,0,−p)` to the prescribed endpoint. As in TILT §4 a step increasing by `δ≥√p` would continue increasing by at least δ at each subsequent step (at a mixed corner interchange the steps to get `d_i²≤p+d_{i−1}d_{i+1}`). The endpoint is ≤4, impossible. So after j steps one can bound the label by `1+j⌊√p⌋` on that shuffle. The script tries all next positive labels in class `−x mod 2d` or `−y mod 2d` in this range, retaining the actual prefixes. This covers all word pairs even when **some other** shuffle runs far outside the box.

[Author script](../../scripts/z126_core.py), independent Opus replay as in §0. Separately inside the script the ES list uses sorted denominators `p/4<x≤3p/4` and positive divisors of `(px)²` up to px for the two-term remainder. The nine triples give 21 distinct unit pivot labels. For Type II with denominators `X,pY,pZ` use trace parameter `Y+Z`; for Type I `x,y,pZ` use `Z(x+y)²/(xy)`. Compare with `|2−4N|` on the word. The script also checks every joined matrix by direct shear multiplication and recomputes labels from the two continuants. Membership of `(abs(trace)+2)/4` would be necessary for a same-absolute-trace payment; the extra test with `−2` in the script is not needed.

    (ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_core.py)

There are 71 left and 27 right arms, 7,668 join records (distinct output word pairs in these orientations, checked by Opus A), 12,853 distinct depth-six labels, the first three `3, 843, 1263`. There are 2,520 records missing also at both outer depths; the common-3 restriction gives 64 records, all missing. For the slightly different test of allowing any `A+C≤5`, all divisors `3 mod 4` of **either** central inventory together give just `3,43,59,843`, none paying even when ignoring (1). At six the labels 23 and 111 pay; the displayed one-turn pair attains six by selecting its starts and finishes of lengths 2 and 4.

## 5. Conditional separation by an arbitrarily large factor

The distinction between retaining a small middle and leaving it is not just the gap from three to six in §4. Here we do **not** control all the other positions of each antidiagonal as in §4. We control instead all pivots in a prescribed enlargement of both middle inventories, with labels allowed to change freely.

**Theorem (conditional).** Fix integers `B≥3, m≥1`. Assuming Schinzel H, there are arbitrarily large primes `p≡1 mod 840` satisfying all of the following.

* The minimum half-sum at exact winding three is three. Every optimizer is primitive as in (2). There are at least m distinct choices of each arm, independently. Type II holds by a search-free peel in §2.
* For **every** `A,C>0, A+C≤B` and every `q≡3 (4)` dividing **either** `A+C` or `p+4AC`, all three pivots at q miss, without imposing (1) or limiting the divisors used in any pivot.
* In particular every winding-one output needs `A+C>B`, even using arbitrary new labels on both sides. Indeed every middle position of a one-turn word pays by its corresponding pivot.

Thus no bounded-factor control of this secondary objective suffices to leave exact cost three, even at some inputs with many primitive realizations and a direct way out. This is a **method counterexample conditional on a prime-values hypothesis**, not a lower bound for all descent procedures or for any hypothetical counterexample to ES.

**Patterns.** Write `H₀=B²`, `J₀=1+4H₀`, and let `h=1,…,H₀`. Use p near 1 in the congruence sense. Require the following to be prime:

    p,   T_h=(p+4h)/(1+4h),
    (p+j)/(1+j),   (p j+1)/(1+j)     (3≤j≤J₀, j≡3 mod 4).           (7)

Arrange that every displayed form is `1 mod L` for an arbitrarily large fixed factorial L depending on B. In particular for the fixed j the three pivot divisor sets modulo j are just the divisor residues of `S_j`. There is no opposite pair since `2S_j<j`. The same reasoning applies to any *fixed* `3 mod 4` divisors of `1+4h`.

The remaining possible labels from `p+4h` have the form

    q=F T_h,    F|1+4h,   F≡3 (4),   J₁=(1+4h)/F,   p=J₁ q−4h.       (8)

Here `J₁≥3`, q grows, and q specializes to F at `p=1`. For the inverse pivot also require

    Y_q/S_F = (p q+1)/(F+1) prime.                                (9)

This quadratic is irreducible: in q its discriminant up to rational squares is `16h²−4J₁`, and `(2h−1)² < 4h²−J₁ < (2h)²` since `J₁≤(1+4h)/3`. Write `Y_q=S_F W`. Modulo q, after multiplication by `4S_F`, its divisors are represented by positive constants bounded by `4S_F²`: use `4S_F W≡1`. So they cannot be opposite for q large.

**The two linear moving pivots.** Put `N=S_q` or `X_q`. Then `N≤(J₁+1)q`, `N(1)=S_F`; impose `N≡S_F mod L` too. Any payment in `pN` requires `a b|N` and one of

    a+b≡0,     b−4h a≡0   (mod q),                                (10)

since `N<p` for large p. If `b=4ha`, then `4h|N` would force `4h|S_F`, impossible. Otherwise `max(a,b)≥q/(4h+1)`. Hence the larger is `N/l`, with `l≤(J₁+1)(4h+1)` and the smaller ≤l. Choose L divisible by all these l and all `4h` in advance, so `l|S_F`. Now on any unbounded family of hits pass to fixed l, smaller variable and congruence choice. The quotient by q in (10) is bounded as well, so can also be fixed. Both sides are affine in q. Equality must therefore persist at `q=F`, giving opposite positive divisors of `S_F` modulo F (`−4h≡1 mod F`), impossible. This proves both exclusions.

**Simultaneous arms and admissibility.** Take m distinct primes `r≡5 mod 8` dividing `2p+1` and m further such primes dividing `p+1`, by imposing these classes on p, not by assuming anything about typical prime factors. For each in the first list take

    F_arm=((2p+1)/r),    G_arm=((r+3)/8,1,1,1),

and in the second replace `2p+1` by `2p+2`. Indeed the g continuant is r and the deleted-first continuant 4. Thus the labels are 2 and 4 respectively, the x neighbors are `r≡5 (8)`, and `xy≡p mod 4A` gives the required y classes. These are positive formal arms. Every combination joins at 3 and the first arm pays independently by §2, here with denominators `X_R,2pX_R/r,2pX_R`, `R=(r+1)/2`. There is no half-sum two join since `p+4=5 T₁` has no divisor `3 mod 4`. All possible sum-three joins are primitive by §1 since `p+8=9 T₂` with `T₂≡1 (8)`.

To justify the simultaneous primality, first take `p=1+M t` with M sufficiently divisible to impose all fixed congruences, make all polynomials integral and make them identically 1 modulo each prime up to their total degree. This works since every expression in (7),(9) takes value 1 at `p=1`. Choose the auxiliary primes r outside M, larger than the total degree, by Dirichlet, avoiding also the finitely many prime divisors of the numerators and denominators of those expressions at `p=−1/2,−1`. None vanishes there: in (9) vanishing would require `F=4(1+4h)/(8h−1)` or `(1+4h)/(4h−1)` respectively, both less than 3. Restrict t to the required progression by CRT. At the new primes there is no zero by construction; at primes dividing M use the original point `t=0` modulo that prime (still reachable since the r's do not divide M), and elsewhere use the total degree bound (in the original t variable the constant terms are 1). The integer polynomials have positive leading coefficients, are irreducible over the rationals, and are jointly admissible. Schinzel H gives the claim. This uses a growing family of progressions as B or m grows, not uniform bounds in either parameter.

**Alternative with linear forms only.** It suffices that the admissible list (7) alone, in the same fixed progression, have `X^{1−o(1)}` simultaneous prime values for `X<p≤2X` along arbitrarily large X. For (8) we can discard all inverse hits at a cost `O_{B,ε}(X^{2/3+ε})` **integers**. Here are details so the alternative does not assume quantitative information for a quadratic. A hit gives

    4d a b=J₁ q²−4h q+1,  a+b=k q,   a≤b.

Hence `d a k≪X` and `q|4d a²+1`, giving `k≪a`. At `a≤X^{1/3}` fix a,k and use `b | J₁ a²−4h k a+k²`, nonzero by the same nonsquare discriminant. At larger a fix d,k with `d k≪X^{2/3}`. Then

    d(k q−2a)²=R q²+4h q−1,      R=d k²−J₁.

For `R=0` there are boundedly many d,k and `O(√X)` possibilities. Otherwise

    (2R q+4h)²−4dR (k q−2a)²=16h²+4R>0.

This gives `X^{o(1)}` choices per d,k. For a square coefficient use ordinary factorization. Otherwise in the full quadratic integer ring the principal ideal of the corresponding element divides the right-hand-side ideal, giving at most the squared divisor count of that integer, by prime ideal factorization. All heights, including the radicand and the nonzero norm, are polynomially bounded in X. Unit multiplicity is bounded in an imaginary quadratic field and `O(log X)` uniformly in the real case: two generators of the same norm differ by a norm-one unit, and a positive such unit greater than one has integer trace at least three. This proves the alternative (using standard quadratic ideal and unit facts). No average in this estimate is used to infer a point at a prescribed prime.

## 6. Gap

The central exclusion in §4 survives even reselecting **every** optimizer; the outer exclusion does not. A more discriminating question at a hypothetical global minimum three is whether varying the inward labels b (including unequal choices on the two arms) always exposes a paying outer pivot on *some* half-sum optimizer, or permits lowering that sum first on a non-minimal input. The first potential case is (2), where the smaller arm can be peeled at cost two and, on each side, all three-step representations at a prescribed (4) are accessible via (5)–(6). At fixed b the new neighbors must be the two factors of `p+4Ab`, not just elements of a generated subgroup. One test is to start on a `(1,4)` arm with `G=(s,t,j,k)` and try to arrange `t=k=1` by a change of b. That shortcut is absent at 2521 by the Type A miss, so cannot suffice on the exact-cost family in general. At 2521 the common minimum `b=3` fails and the successful `b=5` uses a new factor of `2p+b`. I have no way to force an analogous transition or a contradiction with all the outer misses at one prime. Neither the primitive peels nor the conditional obstruction settle the global problem.

## 7. Round two — dividing an inner continuant on the A side

Use the exact winding-three problem of §1 at `p≡1 (24)`. Following `f4a824c28:notes/z126/MIN.md` §§2–3, an A approach here is an arm of total depth five (`i+j=5`, normalized as in §1) ending at label 2; a D approach ends at label 4 with `X≡Y≡5 (8)`. This D is a *state*, not the arithmetic multiplier below. The two contents are the gcds g,h of TILT §2 (6), respectively on f A and g B powers, and on f B and g A powers. At a hypothetical global odd minimum three with middle half-sum three, §1 forces these two states. Here is the part of MIN's rigid exchange needed below, checked directly. For any

    p+16=q Q,    q≡5 (8),    Q≡5 (8),

the arm

    F=((Q+3p)/8),     G=(1,1,1,(q+3)/8)

has state `(4;q,Q,4)` by (2) of TILT. Indeed read the four g switches first, giving `2,3,4,q`, and then the f switch. Thus the odd-depth labels are `2,4,4` (MIN's A—D—D), with inward half-label 2. Straight joining at 3 with **any** A approach works by (1). One may change all five runs on the A side and keep the rigid end. We need neither a common optimizer theorem nor a bound for completion of arbitrary prefixes; these substitutions already give actual returns, so satisfy any necessary cut-price tests.

**Transfer.** On an A approach `(u,v,w;s,t)` of §2 set

    K=4vw−1,    e=4us−p,    X=us,    y=4wb−e.

The following two simple divisions suffice:

    y | s,      w | u² (s/y).                                      (11)

They give a Type I solution with first denominator X and inverse label **`n=K/y`**. There is no assumption that the interior reaches label 1. In particular a nontrivial change of inverse label from K to `K/y` is allowed. Compare the three tests on K4 in [MINWIND](../z115/MINWIND.md) §2 and the additive Type I condition in [DUAL](../z122/DUAL.md) §6 (the elementary divisor test itself is not new).

**Proof.** From (6) or TILT (2),

    y=K e−4w s,              t y=u K−w+1.                           (12)

For the second identity use `x=4bt−R, xy=p+4b` and `p=eR−4ub`, or expand the full `(3,2)` label. For arms inside actual prime returns we have `p∤us` by TILT §1 and the no-wrap rule of SWITCH §1 applied to the axis labels `2u,2s`; on formal arms impose `gcd(p,us)=1` separately. Thus `(s,e)=1`. Then `y|s` implies `y|K`, hence `y|w−1`. Conversely `y|K` implies `y|s`, since `(K,4w)=1`. Put

    H=s/y,      m=w H,      n=K/y.

Then `en=4m+1`, and the second test is precisely `m|X²` since `X=uyH` and `(w,y)=1` by `y|w−1`. With `g=gcd(X,m)`, put

    a=X/g,    r=m/g,    D=g/r,    z=a n−r.

Indeed `r|g` by coprimality with a, `X=D a r, m=D r²`, and

    e z=a+p r,     4D r z=p n+1,     r+z=a n.                       (13)

In particular `z>0`. Thus `r,z` are opposite divisors at `Y_n`, or `a,p r` at `p X`. The denominators are

    X,    D a z,    p D r z.

The first two are units at p by `p∤X` and (13). This proves the transfer independently of a successful search among any other divisors. ∎

**Which payments does this cover?** For an additive Type I datum `X=(p+e)/4`, `m|X²`, `n=(4m+1)/e` integral, `p∤X`, define `a,r,D,z` as above. The complete inverse of (11) at this datum is

    w|m,   y | gcd(X w/m, w−1),   4w | n y+1,                      (14)

requiring `X w/m` integral. Here y is positive and `gcd(c,0)=c`. Recover

    H=m/w,   s=y H,   u=X/s,   v=(n y+1)/(4w),
    t=u n−(w−1)/y,   b=(e+y)/(4w).

Keep `t>0`. Indeed `en=4m+1` makes b integral and `n y+1≡0 (4)` makes `y≡1 (4)`. Since `y|(X w/m)` we have `u∈ℕ`; (12) then holds and `v e−s=b`, giving label 2 and `x=(p+4b)/y>0` by the recurrence. Also `yur=aw` and `(y,w)=1` give `y|a`, so `u²H=wDa²/y²` is a multiple of w as required by (11). This proves both directions. The choice `y=1` is available iff `4r | n+1`: necessarily `r|w`, and conversely take `w=r` (`t=a n−r+1>0`). In that case `p=K(u,v,w,b)` in our undoubled-list convention: `4wb−1=e`, `s=v e−b`, `p=4us−e`. Thus all additive data with `m|X` lift by `w=y=1`, but the extra choices in (14) are real. In this paragraph the inverse classifies projections **by (11)**, not all other tests on a K4 or on its completion.

## 8. Making the test before the arm, with b free

Here is a version that need not start with a payment or even a five-step word. Take any y congruent to 1 modulo 4 and any `w≡1 mod y`, both positive. Choose a positive v with `4v≡1 mod y`, set `n=(4vw−1)/y`, and vary b. The full supply needed for this particular transfer at the given p is

    H=n b−v>0,     e=4wb−y>0,
    u=(p+e)/(4yH) a positive integer,    w | u² H,    u n>(w−1)/y.    (15)

Indeed `n e=4w H+1`, so `s=y H, t=u n−(w−1)/y` give (12) and (11). Conversely all passing arms arise this way. In the presence of the D arm the straight join at 3 by (1) gives a positive pair, hence an actual prime return by EISEN §10; SWITCH §1 via TILT §1 then supplies `p∤us`. Without such a join check `p∤us` separately. This test need not preserve either the starting powers or b of a given optimizer. It does not require solving all factorizations in both boxes of §2: `H` must divide `n p+1`, from `n(p+e)=4n u y H`, and `H≡−v (n)` fixes the inverse image b once H is selected. This is a divisibility test on actual divisors, not a way of forcing their existence.

A useful distinction: `y|s` and `y>1` do not force a shrink. They require a factor *on the other alternating class* from w and u. In the family below the two TILT contents are both one, even though (11) holds.

## 9. Many asymmetric refits with a fixed rigid end

For each positive integer M there is a reduced progression in `529 mod 840` such that **every sufficiently large prime in it** has M different A approaches with different b, each passing (11), with the *same* rigid D approach from §7. Both contents on each arm are one. These M exact threes exhibit M **different Type I triples at a single inverse label** `n=123`. None of these triples is obtained from a `y=1` arm by (11), even with the two nonmultiples of p exchanged. Infinitude follows from Dirichlet. Under Dickson one may further take infinitely many such primes with all these returns minimizing the middle half-sum at exact winding three, and every such optimizer forced to pair A and D. The last statement does not assert that every optimizer pays by (11).

Take `y=5,w=11,v=14` so `K=615`. For each of M distinct nonnegative j specified below let

    b=29+55j,     d=323+615j,     H=11d,     e=1271+2420j,
    u=(p+e)/(220d),               t=123u−2.

These are (15), since `123 e=4·11²d+1`. Impose

    T=3·840·2420·2399,    j≡0 mod T·491·983,
    p≡3835969 mod T,        123p≡−1 mod lcm(all d).                 (16)

Each d is prime to `123 T·491·983` (use `323=17·19` and `615=5·123`); the progression is compatible and reduced. We have `220d|p+e` since `d|p+e`, `d` is prime to 220 and `220|3835969+1271`. Also `11∤u`, since `(p+e)/220≡7 mod 11`. Thus `gcd(u,w,t)=1` and `gcd(v,s)=gcd(14,55d)=1`. The D arm exists using `q=5`, and each of its contents is one from its entries 1. All the inequalities of (15) hold for large p. By (13) the arithmetic parameters are `D=d, a=5u, r=11, z=615u−11`. The denominators X differ between j's and are linear in p; the other nonmultiples `D a z` grow quadratically for each fixed j. Thus the triples are different. The small nonmultiple would require `4·11 | 124` to come from (11) with `y=1`. For the other, (13) exchanges r and z, now with `4z>124`. There is no alternative choice of the reduced ratio: at X the other two denominators have ratio `p r/a`, with `(r,a)=1`; at `D a z` it is `p z/a`, with `(z,a)=1`.

The factor 2399 in T is included solely to keep the global minimum explicit. Every prime so obtained has **unrestricted minimum one**: `2399≡−1 (16)` divides `p+32`, so take the crossed splice of §1 at depth one on each side with half-labels 2 and 4.

For the conditional clause ask that `p, p+4, (p+8)/3` be prime. These linear forms are admissible on (16): at primes dividing T the residues are units by checking `3835969,3835973,1278659` (the modulus includes `3·rad(T)`); at primes dividing d use `123·4−1=491` and `123·8−1=983`. All other primes exceed three and the slopes are units. Now `p+4` prime prevents half-sum two. Both 3 and `(p+8)/3` are 3 modulo 8, so (1) leaves only A and D at half-sum three. ∎

## 10. Tests and the remaining gap

**3835969.** Take `j=0` above. The three primes just requested really are prime here. On the left and right use

    (54,14,11;17765,6640),     (1534388;1,1,1,1).

The states are `(2;767217,5,58)` and `(4;5,767197,4)`. Thus `b=29` versus 2. Equations (11)–(13) give

    4/3835969 = 1/959310 + 1/2895284790 + 1/452475739654543.

**No conventional K4 label at this prime exposes this triple.** This is stronger at the example than the `y=1` clause of §9. The three eligible labels for this particular triple are `1271,11577303191,123` by §2; the middle number exceeds p. On any K4 `p=K(U,V,W,B)` the conventional labels `4UV−1,4VW−1,4WB−1` are all below p by strict continuant increase at either end. If a candidate j occurs as an outer one, reverse as necessary to put it last: `X_j=U(Vj−B)`, `B|S_j`. If it is the inner one, `Y_j=(jB−V)(jU−W)`, `V|S_j`, by MINWIND (1) or multiplication. For `j=1271,123` neither `X_j` nor `Y_j` has any divisor congruent modulo j to the negative of a divisor of `S_j` (script below). This tests a necessary condition in every K4 position (outer and inner), using all divisors. It does not test the pivots themselves: for example 1271 pays the additive pivot by construction. K4 itself is present, for example `(909,96,3,1)`. This is a distinction between ways of reaching **one given triple**, not a miss for all solutions at K4 nor a statement about every label after extending those words.

**2521.** Keep the D side `(4,23,1;158,73)` of §4 with `b=3`. Change the A side to `(4,7,3;159,330)` or `(2,4,1;326,30)`. Now b is 2 or 22; (11) gives respectively `(e,n)=(23,83),(87,15)` and denominators `(636,69748,131876031),(652,18908,23833534)`. Both have `y=1`, hence lie on the K4 locus. These are additional exits, not a derivation of the `b=5` exit by (11). The specific D—D supply via `p+16` is absent here (`2537=43·59`, both 3 modulo 8).

**4545.** The arithmetic transfer even works on `(28,1,2;41,195)` with `y=1,b=6`: `(e,n)=(47,7)`, denominators `(1148,111356,36150930)`. Here `gcd(4545,28·41)=1` is checked separately. This is a Type I-shaped identity, not a formal winding one. The label `E₂₀=111` is nonunit, and `4545+16=4561` is prime, so this is not a unit A—D—D argument.

Author's finite checks, trial division and direct integer identities (independent replays listed in §0):

    (ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_core_r2.py)

**Gap.** At a putative global three with middle half-sum three we can use **all** the A approaches, independently of the D end. By (14), a hit of (15) is equivalent to having a Type I triple with a datum liftable by (14) (including `t>0`). This is a proper subfamily of Type I: e.g. Opus D §2.4 found just four of twelve oriented Type I data liftable at 2521. It is a sufficient target, not a weakening of ES: it would be absent at an ES counterexample, so one would need to **force** such a hit or another genuine payment from the winding-three hypothesis. The A state alone does not give `y|s` on a chosen `(3,2)` arm, let alone the second division, and (16) is a supply only on selected progressions. A completion at unspecified higher winding would not fix this. I have no prescribed-prime forcing argument, nor a reduction of larger odd minima or larger middle sums to this case.
