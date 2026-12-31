# AXLE — three overlapping divisors can fund a repeated two

## §0

Result: The exceptional one-leg tests together detect even negative labels at determinant at most one. At height three on the balanced part of either surface, three labels in one residue can pay with **repeated VEER root 2** even when they overlap pairwise. A miss on Y forces a high and a low valuation for every triple, and a fixed full or empty prime power on each fibre through six prime occurrences (§3; rigidity at seven).

Label: PROVED elementary (§§1–3), relative to [DEDEKIND_ES](../../DEDEKIND_ES.md) §4 for the HJ dictionary and [VEER](../z134/VEER.md) §6 for its output rule. CERTIFIED (§4 example, Python trial division and literal products, independent Opus replay below). Internal only; no priority claim.

Scope: Positive tests at a prescribed prime `p≡1 (8)`. No supply of a successful test at every p. In §§2–3 a *miss* unless otherwise indicated means failure of the repeated-two test (1) at **that** shift, not failure of ES.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_AXLE_OPUS.md) `4773e28f5` on `b210ea7ef`, ACCEPT-WITH-FIXES. Checked §§1–3 algebra and the VEER output rule on the faces used; Harris as a standard theorem. Independently compared §1 on all 86 primes `1 mod 8` below 2600 (341 interior words and all boundary booleans); enumerated the no-fixed-slot systems through six, and at seven with a fixed 3-set and member sizes 3,4; sampled 3000 `(p,R)` pairs on both faces (260 negative height-three labels, 270 triples, exact fraction checks on all 15 payments); replayed §4 including its denominators. No reproof of DEDEKIND_ES Thm 4.5, review of OFFSET or other VEER results, verification of the background charge identifications or MIRROR/CONTRARY references, mixed-ε existence test, `n≥8` enumeration or priority search. Fixes not separately audited.

Triage: NULL (positive partial; no forcing of the last test).

STATUS delta: none.

**Exit first.** On X put `C=p+R, μ=p, R<p`; on Y put `C=pR+1, μ=1`, always `R≡3 (4)` positive. The ordinary budget is `Z=μ C/4`. Besides the one-leg exits of [OFFSET](OFFSET.md) §1 and [ALLOY](ALLOY.md) §3 (`9e56ad7c0:notes/z135/ALLOY.md`), try `C=16L` and **any three** positive divisors `D_i|L`, with repetitions allowed. It suffices that

    (4D₁)(4D₂)(4D₃) ≡ −1 mod R,       D₁D₂D₃ | L².                (1)

In particular the first condition is automatic in one of the height-three fibres below. This is not a request for three disjoint VEER roots with a common reserve. The individual reserves can differ. The product `P=D₁D₂D₃` may use twice each valuation of L: after cancellation, the reduced numerator times denominator of `L/P` divides L. No independence across shifts or estimates over p enter.

|Screen|Check|
|---|---|
|F1 odd squares|The negative unit symbol is impossible at a square. For (1), every prime of C has symbol + at R on replacing p by a coprime odd square, as in VEER §4. No assertion against scaled solutions.|
|F2 numerator eight|The five-slot decoder uses four; (1) spends a factor four on two copies of 2. There is no guarantee of another dyadic slot and no prediction at 8/131 or 8/241.|
|F3 composite zeros|The sign and inverse-label tests are at a prime. No assertion at 105 or 4545.|
|F4 restricted primes|No universal ★, López A or fixed-field assertion at 409, 2521 or 3361. Both types remain available.|

## 1. Which negative labels?

Write `N=C/4`. The three exceptional conditions are `V|N`, V even, with

    Y:   R|V+1,       X-II: R|V+1,       X-I: R|p+V.                 (2)

Write `N=AV`. On X-I the last condition is equivalent to `R|4A+1`, since `(V,R)=1`. In fact Y and X-I together give **exactly** the classical Type I `a=1` test (including the boundary), without any evenness loss: in

    p=tuv−u−v,      t,u,v positive,       4|tu−1,

we have `t,u≡3 mod 4` by reduction modulo four. If v is odd use Y at `R=t`, `V=tv−1, 4A=tu−1`; if v is even use X-I at `R=u`, `V=v, 4A=tu−1` (then `p>u`). The reverse formula uses `t=R, u=(4A+1)/R, v=(V+1)/R` on Y, and `t=(4A+1)/R, u=R, v=V` on X-I. For the Type I test see [CONDITIONAL_ES](../../CONDITIONAL_ES.md) Lemma 1.1. X-II instead has `t=(V+1)/R` odd, `u=R, v=4A`, and conversely any word with odd t and `4|v` has this form (`u≡3 mod 4, p>u`).

Thus (2) over all R is equivalent to the following test from [MIRROR](../z111/MIRROR.md) §18 **restricted to even labels**:

    some even 1<q<p, χ(q)=(q/p)=−1,
    r=[−p]_q, s=[−1/p]_q, D(q)=(rs−1)/q ≤ 1.                      (3)

Brackets denote least positive residues. Indeed `D=1` gives `t=s,u=r,v=(p+r)/q`, with t odd and all three letters at least two. Theorem 4.5 of DEDEKIND_ES gives a slot divisible by four; only `tu−1,tv−1,u,v` are possible. Conversely the interior words above have negative labels by that same theorem and even `q=tu−1` in the displayed orientations, with `r=u,s=t`. The only boundaries are `v=1` in Type I or `t=1` in X-II, giving a factor `3 mod 4` of `p+1`. This is equivalent to `D=0` in (3): an odd prime `k≡3 (4)` dividing `p+1` gives `q=2k<p` by `p≡1 (8)` and reciprocity, and a negative divisor needs such a prime. It also gives Y with `R=1+(p+1)/k, V=R−1`. This identifies the subproblem; it does not supply (3).

## 2. The first odd height after one

For **either** C assume `C=16L`, and write

    q=4D,     D|L,     h=R/gcd(q+1,R).

This balanced cut ensures `4|q` and `4|C/q`. The height h is the third charge of [DRIFT](../z112/DRIFT.md) §7; on Y when both labels are below p it is [INDEX](../z98/INDEX.md) §1's inverse-pair height. We impose no such bound. Height one gives (2) at `V=q` (and on X also X-I at `V=C/q`). For a negative label q (meaning `(q/p)=−1`), height three implies

    R=3g,       3|g,       q≡−1+g or −1−g (R),        q³≡−1 (R).     (4)

Indeed `R≡7 mod 8`. For each odd prime l of C, `(l/p)=(−R/l)=(l/R)` on either row by reciprocity; both symbols at 2 are +. So `1=(−q/R)=(−q/3)` since `q≡−1 mod g`. This forces `3|q+1`, hence `3|g`; expanding proves (4). A (4) label has the correct sign even without assuming it, by taking the Jacobi symbol of the cube. Do not infer the cube in general just from a negative sign at larger h.

Here is the VEER interface. Write `A=L/D`, so `N=Aq`. In the first two rows take `V=q`; in the last take `V=C/q=4A`.

|face|single root r|reserve M|
|---|---|---|
|Y|`q/2`|`A`|
|X-II|`2/q`|`p/A`|
|X-I|`2p/V`|`1/D`|

In **each** row `r²≡−M mod R` iff `q³≡−1 mod R`, by `C≡μ`. Also `B(r)B(M)=Z/2` where `B` multiplies numerator and denominator in lowest terms; X has `p∤C`. So (4) gives an actual single root, leaving exactly a 2. The missing second root is not automatically 2 or `1/2`.

**Change the reserve.** Given (1) put `P=D₁D₂D₃` and

    M=L/(μ P),          r₁=r₂=2.

Now `64P≡−1`, `16L≡μ`, whence `M≡−4`. The bound `P|L²` gives `B(L/P)|L` prime by prime, hence `4B(M)|4μL=Z`. Thus the repeat is fully funded and `w=4μP/L` has residue −1 and `B(w)|Z`. This pays by VEER §6: writing w in lowest terms gives the ordinary opposite divisors `U,V` with `UV|Z` and `R|U+V` (on Y, `Z=N`). Thus (1) constructs candidates for that test, not a stronger payment rule. This also covers any one residue `4D_i≡z` with `z³≡−1`, not just (4). Notably the common reserve for the final **pair** was not required at the three inputs.

## 3. What overlap is necessary for a miss?

Fix such a z, and let `F={D|L:4D≡z mod R}` be nonempty. The following assertions require only that the repeat in §2 cannot be made at that R.

* On X or Y, for **every** triple of members (repetitions allowed), there exists a prime l of L with `Σ_i ν_l(D_i)>2ν_l(L)`.
* On Y, also for every such triple, there is a **different** prime m of L with `Σ_i ν_m(D_i)<ν_m(L)`. Indeed complementing every D to `L/D` replaces z by `1/z` on Y; apply the first assertion. This symmetry is not assumed on X.
* In particular on Y `|F|≤τ(L)/4`. In fact upward and downward closures in the divisor poset each have size at most `τ(L)/2`: the first inequality prevents even two members from having product dividing L (repeat one), and dually the second prevents two from having product a multiple of L. Thus each closure avoids its own image by complementation. Under uniform divisors, increasing and decreasing events are negatively correlated (Harris inequality on independent coordinates; also the product-chain case of Fortuin–Kasteleyn–Ginibre, *Correlation inequalities on some partially ordered sets*, 1971). This follows by conditioning one prime exponent at a time: on a chain the covariance has the sign of the products of pairwise differences, and conditional means retain monotonicity on the other coordinates. Intersect the two closures to get the upper bound.

**Small-inventory consequence on Y.** Count prime occurrences `n=Ω(L)` with multiplicity. For `n≤6`, some prime l of L must occur to its full valuation in every member of F, or be absent in every member. For `n=7`, if neither happens, the following is the **only** possible shape for the **full residue fibre** F, up to complementing the family (and replacing z by its inverse): the seven occurrences are a distinguished slot i and two triples X₀, Z₀, with the family of slot subsets exactly

    {i} ∪ (X₀ ∖ {x})    (x∈X₀),          X₀ ∪ {y}    (y∈Z₀).        (5)

All three X₀ slots are equal modulo R, say a; all Z₀ slots equal b; i has residue `ab`. If `ε=4a²b²≡1 mod R`, the two-term opposite-divisor test on Y pays, not necessarily a one-leg exit. Consequently, with no always-in or always-out slot, failure of every Y payment requires `ε≠1` and a prime `1 mod 4` in R.

*Proof.* Label the occurrences separately, allowing every choice of slots for a divisor. By the strict valuation inequalities any three sets have nonempty intersection and miss some slot in their union. Suppose there is no always-in or always-out slot. This is exactly absence of both prime restrictions by permutation of equal occurrences. Every pair now has at least two slots in common and omits at least two (otherwise a third set spoils the triple). Each set has size between 3 and `n−3`, since size two would give always-in slots, and dually. Thus `n≥6` and at six or seven we may fix a member A of size three, after complementation if needed.

Every member contains A or replaces one slot j of A by a nonempty set B outside A of size at most `n−5`. Every j has a replacement. Across **different** j, replacements must intersect and have union size at most `n−5`: apply the two pair conditions to the resulting members. At six all replacements are therefore the same singleton, and the union cannot be full. At seven we now use **fullness**: every slot of residue one could be toggled freely without leaving F. Deleting it would give the impossible six-slot system, with triple intersection and omission witnessed by taking the lifts all excluding it and all including it respectively. So no slot has residue one, and no proper superset of A occurs. For abstract families the triple constraints alone do not imply (5): one can adjoin X₀, `X₀∪{i}`, or both to (5). In a residue fibre each such addition would force a neutral slot (respectively in Z₀, X₀, or both).

Some replacement has size two since otherwise all are the same singleton. If two different j admit size-two replacements these coincide, and all replacements lie in that pair, impossible. Write i for the unique slot admitting size two. The other two slots have the same singleton replacement x. Each replacement at i contains x, so to cover the four outside slots all three pairs `{x,y}` must occur. The singleton x at i is now impossible as it would make y neutral. This proves (5) with `X₀=(A∖{i})∪{x}`. Equal residues of all member products give the asserted slot residues.

Finally `L≡(ab)⁴`, so `ε²=1` and `z=ε a/b`. If `ε=1`, the ratio of the two triple products represents `z³=−1` and fits in L. The case `ε=−1` is impossible: ε is a square and R has a prime `3 mod 4`. Hence if `ε≠1`, it must take a negative sign at some prime power over a prime `1 mod 4`. ∎

## 4. Overlap in a certificate

Take `p=3196705201≡361 (840), R=63, g=21`. Then

    (p+R)/4=2²·29·6889451,       L=(pR+1)/16=17·19·103·397·953.

At this R all (2) fail: already unrestricted divisor residues miss `−1,−p` on X and `−1` on Y. On Y, the fibre at `z=41=−1−g mod R` consists of

    19·953,      17·19·397,      397·953.

Every pair overlaps, so repeating one cannot work in (1). But these three together spend each prime at most twice. The resulting `w=28753916/103` pays on Y by the ordinary opposite pair `(103,28753916)`. The overlap is a feature of this representation of the certificate, not an arithmetic necessity. This is not a claim that other methods or shifts miss, or that three inputs are always needed.

Replay (one small check; trial division and literal products):

```sh
ulimit -v 850000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt, prod
p,R=3196705201,63
A=[17,19,103,397,953]; L=prod(A)
assert all(all(n%j for j in range(2,isqrt(n)+1)) for n in [p,29,6889451,*A])
assert p%840==361 and p+R==16*29*6889451 and p*R+1==16*L
def ds(n): return {v for i in range(1,isqrt(n)+1) if n%i==0 for v in (i,n//i)}
assert not {(-1)%R,(-p)%R} & {v%R for v in ds((p+R)//4)}
assert not any((v+1)%R==0 for v in ds(4*L))
F={d for d in ds(L) if 4*d%R==41}
assert F=={19*953,17*19*397,397*953}
assert L*L%prod(F)==0 and 4*prod(F)*103==28753916*L and (28753916+103)%R==0
PY
```

**Gap.** Even with the original negative label and `h=3`, one cannot count its available 2 as a second matching root. The triple test needs actual divisors on the same C with enough valuation variation. The two orientations on Y can simply have opposite phases; they are not three representatives in a single fibre. Neither the negative character at p nor the known low-determinant input forces a balanced height-three row with such variation. In particular [CONTRARY](../z133/CONTRARY.md) §§5–7 warn against inferring a low charge from a bounded active-shift search. I have no contradiction to simultaneous failure at all moving R, including near squares. No average or genus test is substituted for that step.
