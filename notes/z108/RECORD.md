## §0
Result: At a fixed large hard prime, a small-charge unpaid fresh maximum has its reciprocal dual strictly beaten before the dual budget, with a power margin; this uses a two-window lower bound on the actual fresh path and an exact quadratic law for the two defects. Label: PROVED (path bound relative to Burgess; terminal corollary also relative to Dirichlet GRH); EVIDENCE (finite tests).
Scope: Unwrapped reciprocal dual defined in §1. Neither a proof that a dual is supported nor a universal exit. Not ES or a bound on first payment.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# Reciprocal charge transport across the fresh path

## 1. Which two rows?

Fix p prime in the six Mordell classes and χ its Legendre symbol. Use `notes/z99/RECORDS.md` §§1–2 and `notes/z102/RECORD.md` §§1,10,14. A row is positive integral

    x<y,  p∤dxy,  χ(xy)=−1,  n=4dxy−p(x+y)>0,  w=x/n.

Let W(Y) be the maximum w at budgets y≤Y (0 for an empty prefix). Keep rows attaining it with w>W(y−1), the **fresh maxima**. Each has d the least possible lift (the first integer above the real threshold is <p), n≤4xy, and gcd(x,y)=1, else divide both by their gcd and multiply d by it, retaining w. Then gcd(n,xy)=1. Payment is `n|d`; the actual triple is `(dx,dy,pdxy/n)`. Any such payment suffices, not necessarily at the beginning or end of the path.

Try to make the inverse pair competitive **on this same path**. Put

    B=(4y)⁻¹ mod p in [1,p),    A the least positive inverse of 4x mod p with nA≥dy,
    r=(4xA−1)/p,  s=(4yB−1)/p,  h=ceil(x/r+y/s),  t=4hAB−p(A+B).

Unlike using both least residues this unwraps one coordinate: a real payment with `dy/n>p` need not lose its integer counterpart. Both r,s are 3 mod 4. We have `x/r>p/(4A)` and similarly for y, so t>0. Also χ(AB)=−1. When h<p this is a row on sorting A,B, not assumed primitive or least-lift. Set `Y′=max(A,B)`, `w′=min(A,B)/t`. Call it supported when `w′=W(Y′)`; allow ties. We need ties: at payment the dual is just a later copy, not another strict increase.

Write

    a=(nB−dx)/p,   b=(nA−dy)/p,   m=1+4a,   l=1+4b,
    n s=x+m y,    n r=y+l x.

These are integers by the row equation. Both a,b lie in `[0,n)`: for a use `n s>0, x<y`; for b use the lift convention. These are z102's digits with l unwrapped. Since gcd(n,xy)=1, either digit equal to 1 implies payment. Conversely if `n|d`, then `n|x+y`, `4(d/n)xy=p(x+y)/n+1`, so `dx/n=(p(x+y)/n+1)/(4y)<p` gives B; `dy/n` gives A. Thus `a=b=0`, `r=s=(x+y)/n`, `h=n`, `t=d` and `w′=w`, `Y′=(d/n)y` (the factor d/n has negative character, by the equation modulo p).

## 2. Two integral defects and a square test

Define

    K=d r s−A s−B r,   H=h r s−x s−y r,   T=4hK−m−l.

**Reciprocal law (elementary).** On an unpaid fresh row,

    n K=a+b+4ab,      4 K H=r²+T r s+s²,     T≡2 mod 4,
    K,H≥1,            h≤ceil(n/3),
    D=(nt−dh)/p ∈ ℤ,  4xy D≥np H,             w′<n min(1,Y′/p).          (1)

At payment K=H=D=0. In particular with `n²≤K p^(1/4−ε)` an unpaid dual cannot even tie on the path for large p (§4). The K in (1) is computable at the primal row before any dual path search.

**Proof.** Multiply the K identity defining K by `4xy` to get `n r s−y s−x r`; multiply once more by n and substitute the digits to get `(ml−1)xy`. Thus `4nK=ml−1`, and `4Kx=m r−s, 4Ky=l s−r` by the same substitutions. These give the quadratic identity. At a miss both digits are ≥5, so K≥1 and

    x/r+y/s ≤ n[x/(y+5x)+y/(x+5y)] ≤ n/3

by `(x−y)²≥0`. H≥0 by rounding. If H=0 then `r|x s` and `s|y r`, hence `r=s` since r,x and s,y are coprime. Now `h r=x+y`, and `xy|(pr+1)/4` by primitivity. So lift `h(pr+1)/(4xy)` has positive charge h<n (use n≥4 from z102 §1), contradicting minimality. It is an integer above the threshold, so this contradiction does not need a p-unit assumption on that lift.

The definition of D gives an integer by `16xyAB≡1 mod p`. Expansion gives

    4xy D=np H + n[h(r+s)−x−y]−h(x+y).

Here `(x+y)/h ≤ max(r,s)` and `n min(r,s)≥x+y`. In particular `D≥1`, `nt>p`. Since `min(A,B)≤B<p`, the last inequality in (1) follows. ∎

Thus K and H do not behave like independent small rounding losses. In the two parabolic cases `T=±2`, their product is exactly `((r±s)/2)²`; for `T≤−6` the labels must instead be separated by a factor `>3+√8`. And T=−2 is **not** a payment test: at a miss it requires `hK=a+b`, `K(n−h)=4ab`, so every odd prime of K divides *both* a and b. For T=2 one has `hK=a+b+1`, `K(n+h)=(2a+1)(2b+1)` and hence every prime of K divides both odd factors. These two types of square collision can occur even one after the other (§5).

## 3. Force inverse slope at a prescribed scale, with no payment hypothesis

**Two-window lemma (relative to Burgess for a prime character on translated intervals).** For fixed `0<δ<1/12`, all sufficiently large hard p, and **every** power of two `1≤d≤p^(1/6)`,

    W(floor(p/d)) ≫ p^(1/4−δ) / d³.                                    (2)

This controls the actual fresh envelope; the constructed pairs need not themselves be fresh. It is a pointwise extension to smaller budgets of the sign-change trick at d=1 in z102 §16. At general d just reflecting in a single center would compare two different progressions, not consecutive entries of one progression.

Choose odd `1≤R≤2d` with `7R²≡−p mod d`, possible since `−p/7≡1 mod 8` as a 2-adic unit (a root of an odd 1 mod 8 unit lifts from modulus `2^k` to `2^(k+1)` by keeping it or adding `2^(k−1)` for k≥3). Use both `u=R,R+2d`. The integers

    S_u=(p+7u²)/d

have the same parity. For m of that parity in the open interval

    √(7p)/d − p^(1/4+δ) < m < √(7p)/d

put `x=(S_u−u m)/2`, `y=(S_u+u m)/2`. Uniformly `x,y∼p/(2d)`, `x<y≤floor(p/d)` and both are p-units. The charge is

    4dxy−p(x+y) = (u²/d)(7p+49u²−d²m²) >0,

of size `O(d² p^(3/4+δ))`, since u≤4d. It suffices to get opposite signs once.

If both windows never do, reducing `2dx,2dy` modulo p and cancelling u gives

    χ(7u+dm)=χ(7u−dm)

for both u and every allowed m. Compare R at m with `R+2d` at `m+14`: the minus arguments coincide. Hence `χ(7R+dm)=χ(7R+d(m+28))` whenever the indices fit. This forces a constant sign on a progression of length `≫p^(1/4+δ)` of step `28d`, impossible by dividing by the step mod p and applying Burgess. The resulting row has the slope in (2). ∎

## 4. Consequence on the entire path

**Theorem.** Fix `0<ε<1/4`. At every sufficiently large hard p, **each** unpaid fresh row satisfying

    n² ≤ K p^(1/4−ε)                                                      (3)

has a valid dual and `W(Y′−1) ≫ p^(ε/2) w′`. In particular this holds on the whole path wherever `n≤p^(1/8−ε)` (for ε<1/8). No bound on prefix delay and no hypothesis about other payments.

Indeed `K<4n` by (1), so `n<4p^(1/4−ε)` and h<p. Put `θ=min(1,Y′/p)`. For `M=max(a,b)` one has `θ≥M/n` by the definitions, and `nK≤6M²`; thus `θ²≥K/(6n)`. Take the least power of two `d≥2/θ`, so `d≤4/θ≤4√(6n/K)<p^(1/6)` eventually and `p/d<Y′`. Using (2) with δ smaller than ε/2 gives

    W(Y′−1)/w′ ≫ p^(1/4−δ) θ²/n ≫ p^(1/4−δ) K/n².

This proves the claim. In particular, relative also to the GRH least-nonresidue bound `q≪(log p)²` (Dirichlet GRH status in `STATUS.md` §1B), this beats **every** unpaid dual on the whole terminal portion of z102 §10: there `dn<4q`. The loss is not just that testing the last label fails somewhere. Even using both inverse factors and the dual lifted charge throughout that portion cannot give a competing extremum from a miss.

The converse is deliberately absent. A proof that a supported dual occurs somewhere with `n≤p^(1/8−ε)` would force payment for those large p, not by an average over p. (Use this absolute cutoff, not (3), which is false at payment.) However an unqualified matching principle already fails (§5). At payment, support requires an actual plateau `W((d/n)y)=W(y)`; in particular trying to force **strict** freshness on both sides would exclude the desired exit itself.

## 5. Adverse inputs and decision

**EVIDENCE, single engine.** I tested whether an unwrapped dual reaches the envelope somewhere, allowing ties and **all** charges. In the table `split` means every prime factor of both `(p+3)/4,(3p+1)/4` is 1 mod 3. These are the paired-norm hypotheses from cktang88 [`PairedNorm.md`](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc/research/PairedNorm.md), not absence of all Type II. This filters for actual inputs where the two norm representations and their determinant-two matrix are available; it does not assert using every matrix entry, mixed sign or scaled construction.

|p|split|fresh count|paid indices|supported dual indices|
|---:|:---:|---:|:---|:---|
|1129|no|7|1,2,4,7|7|
|1801|no|8|4,8|8|
|2521|yes|9|6|none|
|3361|no|9|2,3,4,5,7|none|
|9601|yes|10|3,4,5,6|none|
|29761|no|9|4,6,7,8|none|
|51769|no|13|4|none|
|67369|yes|13|1,4,5|none|
|695689|yes|11|6,7,8|none|
|28743961|yes|26|17,18|none|

In particular the paired-norm assumption does not rescue the matching proposal at 67369 or 695689: actual fresh payments exist but their reciprocal copies are all strictly beaten. At 28743961 the 16 fresh charges before the first payment are `29,72,30,4,16,25,4,8,11,9,13,14,10,4,14,4`; the corresponding traces are `58,278,62,−2,38,−2,2,2,22,−2,−2,−2,−2,−2,−2,−2`. So even seven consecutive negative parabolic traces, at changing charges, need not yet give an exit. Conversely the long n=4 run of z102 §§11,14 has `m=l=9`, `K=5`, `h=1`, **T=2** throughout, so that sign alone can persist arbitrarily long even with the reduced-endpoint exclusions there (relative to the inputs in that note).

Replay: existing C++ all-height enumeration of z102 §9 with its bounds, then exact Python rational comparisons, trial division for the split and direct checks of (1). No completeness claim beyond these individual inputs or second-engine check here.

```
(ulimit -v 900000; set -e
 timeout 14 g++ -O3 -std=c++17 -Wall -fsanitize=undefined -fno-sanitize-recover=all scripts/z102_record_all.cpp -o /tmp/z108_record_all_check
 timeout 60 uv run --offline --no-project python -B scripts/z108_record.py /tmp/z108_record_all_check)
```

**Decision.** Neither a full-path payment nor its negation follows. The dual correspondence preserves the exact payment as a dilation, but support for that copy is not necessary and can fail everywhere. A next test should change the primal pair, for instance by factoring the parabolic defects rather than retaining both inverses. At `T=−2` an odd prime of K that does not divide n makes `nB≡dx, nA≡dy` at that prime; simultaneous transport needs to make these equalities exact, not just match the square classes. No claim that the resulting factors supply the final divisor.

B1–6 / `FRONTIER.md` §§2–4: p stays fixed, no two-sided counting estimate, signed reflection, large-prime pooling, or arrival from a relaxation. The search grows, but B2 remains: at payment `r=s`, `xy|(pr+1)/4` and `r|x+y`. The matrix and product-square information does not force the divisor class.

|Screen (`data/z58/screens`)|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol. In §3 the nonconstant prime character is essential.|
|F2 numerator|The inverse is for 4, the digit step is 4, and the dyadic roots use p≡1 mod 8. No payment inference at 8/131 or 8/241 or for the C-even line.|
|F3 composite zeros|Prime modulus in the progression sign change; no inference at 4545.|
|F4 line zeros|This is Type I, not (★). The (★) zero 9601 has actual fresh payments, but no matching dual in the table.|
