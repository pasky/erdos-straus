## §0
Result: At a fixed large hard prime, a small-charge unpaid fresh maximum has its reciprocal dual strictly beaten before the dual budget, with a power margin; this uses a two-window lower bound on the actual fresh path and an exact quadratic law for the two defects. Label: PROVED (path bound relative to Burgess; full terminal corollary also relative to Dirichlet GRH); CERTIFIED (§5, ten inputs, two independent engines).
Result (R2): Jointly multiplying reciprocal charges at a common unit level forces exact inverse-label balance in the §7 budgets; three actual fresh misses can balance, fail at the common level, but force a paid fresh row by refactoring at a repeated label. Label: PROVED (balance rel. the explicit integer abc inequality of `notes/z99/ENDPOINT.md` §1, external Lean checks reported, unrefereed; dense bound also PNT; family rel. Dirichlet); CERTIFIED (§8 triangle at 1790209 through y=26 and distinct unpaid labels at 51769, two independent engines).
Scope: Unwrapped reciprocal dual defined in §1; §§6–8 concern whole ratios unless explicitly split, not all donor moves. Neither a proof that a dual is supported nor a universal exit. Not ES or a bound on first payment.
Review: cross-model §§1–5 at `a3be1fc8a` by Opus, `data/z108/xreview/REVIEW_RECORD_OPUS.md` (`c0bb0a3a0`): accepts, independent all ten paths, charges, split and support; z102 inputs as scoped there. R2 at `ceb141d88` by Opus, `data/z108/xreview/REVIEW_RECORD_R2_OPUS.md` (`da1dd7a4b`): accepts with §7 Type II sign correction (applied); independent §8 replay and six progression spot checks. External abc and the conditional Hu/REFINE comparison not audited there.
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

by `(x−y)²≥0`. H≥0 by rounding. If H=0 then `r|x s` and `s|y r`, hence `r=s` since r,x and s,y are coprime. Now `h r=x+y`, and `xy|(pr+1)/4` by primitivity. So lift `h(pr+1)/(4xy)` has positive charge h<n (an unpaid row has n≥2), contradicting minimality. It is an integer above the threshold, so this contradiction does not need a p-unit assumption on that lift.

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

This proves the claim. In particular, when the least quadratic nonresidue satisfies `4q≤p^(1/8−ε)` for fixed `0<ε<1/8`, this beats **every** unpaid dual on the whole terminal portion of z102 §10: there `dn<4q`. This condition holds eventually relative to the GRH least-nonresidue bound `q≪(log p)²` (Dirichlet GRH status in `STATUS.md` §1B). The loss is not just that testing the last label fails somewhere. Even using both inverse factors and the dual lifted charge throughout that portion cannot give a competing extremum from a miss.

The converse is deliberately absent. A proof that a supported dual occurs somewhere with `n≤p^(1/8−ε)` would force payment for those large p, not by an average over p. (Use this absolute cutoff, not (3), which is false at payment.) However an unqualified matching principle already fails (§5). At payment, support requires an actual plateau `W((d/n)y)=W(y)`; in particular trying to force **strict** freshness on both sides would exclude the desired exit itself.

## 5. Adverse inputs and decision

**CERTIFIED, these ten inputs.** I tested whether an unwrapped dual reaches the envelope somewhere, allowing ties and **all** charges. In the table `split` means every prime factor of both `(p+3)/4,(3p+1)/4` is 1 mod 3. These are the paired-norm hypotheses from cktang88 [`PairedNorm.md`](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc/research/PairedNorm.md), not absence of all Type II. This filters for actual inputs where the two norm representations and their determinant-two matrix are available; it does not assert using every matrix entry, mixed sign or scaled construction.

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

Replay: existing C++ all-height enumeration of z102 §9 with its bounds, then exact Python rational comparisons, trial division for the split and direct checks of (1). Opus independently reimplemented the full paths and dual calculations on all ten inputs (`REVIEW_RECORD_OPUS.md` §2). No completeness claim beyond these individual inputs.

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

## 6. R2: pool the shared places, including overspending

For odd `k≡3 mod 4` try the two inventories `C=(pk+1)/4` (I) or `C=(p+k)/4` (II). A positive reduced ratio U/V pays if `UV|C` and `k|U+V`, as in z102 §15: put `e=(U+V)/k`, then I uses `x=U,y=V,d=eC/(UV),n=e` in the identity of §1, and II uses `C, pCe/U, pCe/V`. These identities do not require freshness.

From an unpaid row take the **whole** dual charge

    Q=A s/(B r),    k | gcd(d,K),    gcd(k,ABrs)=1.                    (4)

It is −1 modulo k by the definition of K. No price bound on individual Q's. As in `notes/z108/DONOR.md` §1, seek a product with arbitrary signed integral exponents whose sum is odd, paying only after joint cancellation. Here the available sources and destination are different. On parabolic rows this really pools the common factors of the two digits. Write `k₀=∏ ℓ^ceil(v_ℓ(k)/2)` over its prime divisors. By §2, `k₀|r−s` at T=−2 and `k₀|r+s` at T=2. At T=−2, `K|4a²,4b²` by `K|a+b,4ab`; hence `k₀|a,b`. Since `k|d` and B is a unit we have `k₀|n` as well. At T=2, `K|(2a+1)²,(2b+1)²`, so `2a,2b≡−1 mod k₀`, and `gcd(n,k)=1` by `nB=dx+ap` (p coprime to k here since d<p). These are different kinds of overspend.

## 7. A price obstruction for an arbitrary number of whole charges

**Theorem (relative to integer abc).** Use §1 of `notes/z99/ENDPOINT.md`, constant `C₀≥1` in its (1), `δ=1/100000` (reported Lean checks; no new external proof audit). Set `R_j=pj+1`. For any pool (4),

    Q_i = (y_i s_i)/(x_i r_i) · R_{r_i}/R_{s_i}.

Multiply the charges with exponents `e_i∈ℤ`, optionally times any positive rational F. Put `B₀` equal to the radical of the product of all `x_i y_i r_i s_i` and the numerator and denominator of F. Let `b_j=Σ_{r_i=j} e_i−Σ_{s_i=j} e_i`, and Z the product of the **distinct** labels with nonzero b. If the reduced price divides either C and some b is nonzero, necessarily

    p ≤ C₀ (4 B₀ k² Z³)^(1+δ).                                  (5)

For dense pools, suppose all coordinates `x_i,y_i,r_i,s_i` and all primes of F are ≤L, `k≤L²`. For all sufficiently large p, `L≤0.999 log p` and the same reduced price divisibility force **all** `b_j=0`, regardless of multiplicities or pool size. In particular this covers the whole fresh prefix `y≤0.199 log p`: `r<y/n+4x≤5y, s<4y`, and `k≤K<4n≤16y²`. These are obstructions to net transfer of inverse labels, not to payment.

**Proof.** Since `Σ b_j=0`, there are two smallest active labels `r<s` if any are active. Every prime of `R_r R_s` either divides B₀, meets the target inventory, or occurs in two distinct active labels: otherwise its nonzero valuation cannot disappear from the final price. Common primes with the target divide `Δ_j=|j−k|` in I and `Δ_j=jk−1` in II, for j equal to r or s: in II, `p≡−k` gives `R_j≡1−jk` at such a prime. The former difference is nonzero by (4), the latter since `jk≥9`. A prime common to `R_i,R_j` divides `i−j`. Apply abc after dividing

    r R_s+(s−r)=s R_r

by the common gcd g. Primes from the mutual overlap `R_r,R_s` divide `s−r`; to account for them **even if g removes them from the difference**, use that the two large terms differ by `s−r`: after dividing, a residual such prime can still divide a large term. We give the bound keeping the full difference:

    p r s/g ≤ C₀ [ r s (s−r) B₀ Δ_r Δ_s ∏_{active j>s}(j−r)(j−s) ]^(1+δ).

Here `g|s−r` so the left side exceeds p, `Δ_r Δ_s≤4r s k²`, `s−r≤rs`, and each later pair of differences is at most j². This gives (5).

For dense pools one need not multiply the differences at all. The whole primitive radical divides `Δ_r Δ_s ∏_{ℓ≤L} ℓ` (prime ℓ), so PNT gives `p≤C₀ [4L⁶ exp((1+o(1))L)]^(1+δ)`, impossible. ∎

**What survives.** At balance `∏ Q_i^e_i=∏ (y_i/x_i)^e_i` since every label cancels. With F=1 this is **exactly** the menu of integral circulations on the graph `r_i→s_i`, not arbitrary primal products: decompose nonzero multiplicities into directed cycles (reverse edges of negative sign). Each cycle contributes the product of the arriving y's divided by the departing x's at its vertices, swapping x,y on reversed edges. Thus an odd exponent sum needs an odd cycle, and at least one vertex must use two different endpoints for the total value not to be 1. In a parabolic pool, every closed walk uses an even number of T=2 edges since they alone negate the unit residue of a vertex modulo `k₀`. So an odd cycle needs a T=−2 edge with `k₀|gcd(n,d)`. In particular if all such gcd's are powers of two, this parabolic menu cannot pay in the dense range. This uses both the local carries and the price obstruction, not just a parity rule.

**Arbitrary factor splitting is different.** Permit independent use of any prime factor of any A or B, keeping the levels (4), no longer requiring a product of the Q's. At a fixed inventory C this adds exactly the primes of `gcd(C,R_j)` over the labels j to the available primes of the small coordinates and 2, ignoring multiplicity (arbitrary powers). Indeed `R_j=4xA` or `4yB`, and every surviving prime must divide C. Thus outside the old bank only primes of `Δ_j` can survive. This elementary compression is not the circulation theorem: individual factors can avoid paying for a private large prime, and the final residues of the selected factors still matter.

**Hu comparison.** The positive packet from a fresh row has last reciprocal `n/(pdxy)` in addition to the two integral slots `dx,dy`. Its reduced numerator is `N=n/gcd(n,d)` by primitivity. In `notes/z108/REFINE.md` §1 notation the overflow is `N/gcd(N,4d)`. Thus conditional on Hu Thm 1.1 at length four, at most `p^o(1)` fresh rows have overflow dividing any one integer `≤p^O(1)` (REFINE §2; the first two slots recover d by gcd). This does **not** preclude a long path with many different overflows and does not imply the local balance used above. No Hu input to (5).

## 8. A real circulation and a different exit

**Pointwise implication.** Suppose a hard prime p has the following three unpaid fresh rows, listed by their data in §§1–2:

|x|y|n|r|s|K|T|
|---:|---:|---:|---:|---:|---:|---:|
|11|13|192|7|31|72|−2|
|11|19|42|7|55|18|−2|
|19|20|9|55|31|9|−2|

They force a paid fresh maximum by budget 26 **whether or not** payment has already occurred. Indeed at the repeated vertex 31 both 13 and 20 divide `R₃₁/4`; they are coprime. The factor 2 can be redistributed and one copy discarded, giving `5·26|R₃₁/4` and `5+26=31`. This is a charge-one payment with `d=(31p+1)/(4·5·26)`, a p-unit, and χ(5·26)=−1 by z99 §1. It attains slope 5. Take the first crossing of 5; a fresh row there has `x′≥5n′`, `x′<y′≤26`. If unpaid, z102 §1 gives `4≤n′≤5`. At 5 the only possible x′ is 25, not coprime to n′. At 4 both coordinates must be odd with sum divisible by 4, leaving `(21,23)` or `(23,25)`. The first forces `p≡5 mod 7` and the second `p≡2 mod 5`, impossible at a hard prime. The forced fresh payment need not be the exhibited factorization.

This implication only needs the two incidences at 31 for its first step. The point of the third row is that all three can really participate in a cancellation which **does not** pay at the proposed common level `k=3`. In the table order take the second and third Q divided by the first. The cycle `7→55→31→7` gives exactly `20/13`. Its price is even, whereas both inventories at 3 are odd. There are no other odd circulations of these three edges except odd powers or their inverses, with the same obstruction.

**Occurrence (relative to Dirichlet).** At `p=1790209` all three are present and satisfy (4) at 3. Direct least-lift enumeration through y=26 (CERTIFIED, `triangle()` in the §5 replay and independent Opus `data/z108/xreview/rev_r2.py`) gives exactly the three listed fresh rows, one intervening unpaid row `(x,y,d,n)=(13,15,64264,68)` between the first two (also carrying label 31 as r), then `(5,26,106724,1)`. Infinitely many primes give this pattern: take the progression of 1790209 modulo `4 lcm(1,…,26)²`. It is reduced and preserves the hard classes, the characters by reciprocity and every least charge for these budgets by reduction modulo `4xy`. The unwrapped labels are also unchanged: `s` is the least positive inverse of `−p mod 4y` and r the first positive inverse of `−p mod 4x` with `n r≥x+y`. At the three rows `3|d` persists since `12xy` divides the modulus; A and B modulo 3 persist since the modulus is divisible by `12x,12y`. Thus all data required above persist, not the numerical values of the lifts d. In particular for all sufficiently large primes of this progression, §7 with F=1 rules out **every** paying monomial of these three dual charges at 3, not just the single attempted walk. This last assertion uses integer abc, not a prime-count heuristic. It is not a failure of the full inventories at 3.

**Decision and screens.** The fixed-p obstruction concerns joint multiplication, including unlimited exponents, but not late labels outside its budgets. A genuine way past the price obstruction is to refactor at a repeated vertex instead of insisting on the common target. Whether any such vertex or other payment is forced over a whole path remains open; even the path at 51769 has no repeated labels among its unpaid rows (CERTIFIED, §5 engine and independent Opus replay, 24 distinct labels). The F1–4 distinctions in §5 apply: T and the analytic obstruction alone do not claim positivity; the fresh exit uses the prime signs at 5 and 7, `4xy` and the charge-through-3 fact specific to 4, not a (★) inference or a transfer at composites. B2 remains at the individual inventory. No master change proposed.
