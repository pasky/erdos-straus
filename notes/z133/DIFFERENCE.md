# DIFFERENCE — eliminating the common unpaid term

## §0

Result: For two HUB-shaped arrivals at the **same debt** c, the signed combination killing the two rational slots gives a new rational two-term split. Completion by keeping either summand and splitting the other into two integral unit fractions forces a subpower **normalized** credit difference. At each fixed p the total number of candidate pairs meeting this necessary condition saves a power against the trivial `X^{1+o(1)}` bound, `X=p^.05`, even though their actual differences can have unrestricted size.

Label: §§1–2 PROVED elementary (adapt the large-level lock of [FREE](../z131/FREE.md) §2); §3 PROVED relative to the classical van der Corput differencing inequality and second derivative bound, Erdős–Turán and PNT. The square sieve adapts [TAIL](../z132/TAIL.md) §7; no analytic hypothesis from its §§1–6. Population comparison in §4 CONDITIONAL on [HUB](../z132/HUB.md) §5, including Dirichlet GRH, the CORREL adaptation of Hughes (unrefereed) and HUB's other §0 inputs.

Scope: Prescribed sufficiently large p, not an absolute exclusion on all pairs or an ES result. Different corrections `e₁,e₂` of size `p^o(1)`; no assertion here about equal corrections or denominator-sized corrections. No payment count from a count of unpaid pairs. No numerical onset, no priority claim.

Review: Independent cross-lab [Opus](../../data/z133/xreview/REVIEW_DIFFERENCE_OPUS.md) `93a14878a`, ACCEPT-WITH-FIXES at `44a4ed011`. Hand checks of §§1–3, symbolic replay of the identities, 2,157 split tests and §4's HUB interface and pair count. No reproof of HUB, its inputs, FREE, TAIL or PAIR, no asymptotic-scale test or priority check. Subsequent fixes not separately reviewed.

Triage: BARRIER-SCOPED (sparsity for one joint exit).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|HUB uses a split `3 mod 4` prime for `−p`, impossible at an odd unit square. The difference identity is not a positivity argument.|
|F2 numerator eight|The coefficient 4 enters `n_i=4B_i−1`, the residuals and the split test. No extra factor of two, no prediction at 131,241.|
|F3 composites|Primality enters the coprimalities at p and the two split types. Nothing follows at 4545.|
|F4 restricted|Not a prediction of ★, López or `II₁` at 409,2521,3361.|

The counting variable is not p, also for p close to a square. The saving is on a **necessary** condition for a particular construction, not a lower bound at the tied divisor (FRONTIER §§3–4, B2–B3).

## 1. Pair input and two exact tests

Let `p≡1 mod 4` be prime, `X=p^.05`, `L=log p`, and fix any bound `E=X^o(1)`. Take positive integers

    X/L≤n_i=4B_i−1≤8XL,     B_i=e_i D_i,      e_i≤E,      e₁≠e₂,
    1<c≤2X,       n_i V_i=p+D_i c²       (i=1,2).                   (1)

Thus `n_i | c²+4pe_i`. In particular `(n_i,c)=1` and `(V_i,c)=1` since `n_i` is a unit at p and prime to `4e_i`. Put `x_i=B_i V_i`, `k_i=4x_i−p=V_i+D_i c²`, so `0<k_i<p` for large p. These are Type II lifts with `G_i=e_i, u_i=D_i c, gcd(u_i,x_i/G_i)=D_i`, credit `B_i`, debt c, quotient one:

    n_i k_i=p+4e_i D_i² c²,
    4/p=1/x_i+1/(pB_i)+c²/(p e_i V_i).                              (2)

HUB supplies squarefree `e_i`; then the last summand is not an integral unit fraction, as `(pV_i,c)=1`. We do not need minimality or squarefreeness in the exclusion.

To cancel these last terms use weights proportional to `e₁V₁,−e₂V₂`. This choice is unique up to scaling. When `D₁=D₂` the first terms cancel too, so no positive two-term output. Otherwise write

    j=(D₁,D₂),     d_i=D_i/j,     d=d₂−d₁,
    H=e₂d₂−e₁d₁,    W=e₁n₂−e₂n₁,    b=d₂n₂−d₁n₁,
    Q=d n₁n₂,       A=4j²d₁d₂ c² H,        S=j d₁d₂ W.

The candidate is

    x*=D₁D₂(e₁V₁−e₂V₂)/(D₂−D₁),
    k*=4x*−p=(d₂V₁−d₁V₂)/d,                                        (3)
    4/p=1/x*+k*/(p x*).

Indeed multiply (2) by the weights and add. Direct substitution yields

    Q k*=b p+A,        Q+b=4S,        b x*=S k*−A/4.                 (4)

We have `(n₁,n₂)|e₁−e₂` by the common-c congruences, since both n's are odd and below p. Thus `H≠0`. Also `b≠0`: otherwise `n₁=g d₂, n₂=g d₁` with `g=(n₁,n₂)≤E`, implying `d₁≥X/(LE)`, `j≤X^o(1)` and

    (16j² e₁e₂−g²)d₁=4j e₂+g,

impossible. In (4), `0<|A|≤X^{5+o(1)}`, `|b|≤X^{2+o(1)}`, `|Q|≤X^{3+o(1)}`. In particular neither `k*` nor `x*` vanishes (their numerators mod p are units), and (3) is defined. Require **`k*>0`** for two positive summands.

* Keeping the second summand would require the integer `p x*/k* = p/4+p²Q/(4(bp+A))`. This is impossible: `bp+A` is a unit at p and has magnitude `≥p/2>|Q|`.
* Keeping the first requires `x*` integral. Then `k*` is an integer prime to p, and `(p x*,k*)=1` by `k*=4x*−p`. To split the remaining summand take either

      II: k*|a+v,      I: k*|pa+v,        a v|x*,     a,v>0 integral.

  These are necessary and sufficient. Indeed a split of a reduced `k/N` into two unit fractions, on writing the two denominators as `t u,t w` with `(u,w)=1`, requires `uw|N` and `k|u+w`. Conversely these conditions suffice even without coprimality via denominators `N(u+w)/(k w), N(u+w)/(k u)`. Apply this at `N=p x*` with `(u,w)=(a,v)` or `(pa,v)`. No assumption that `x*` is least or that a slot of (2) survives.

## 2. A lock on the normalized difference

Suppose a split exists at `x=x*`, `k=k*`. Then `b` and Q have the same sign, and

    k≥X^{17−o(1)},       |b| x/k ≪ |b|+|Q|≤X^{3+o(1)}.

Write `x=F a v`. In II take `a≥k/2` by symmetry. Then `k|p+4Fv²`, so `k|A−4bFv²`. Since `Fv²≤(x/a)²≤4(x/k)²`, this forces

    II:    A=4bR,      R=Fv²>0,     R|x².                             (5)

In I, `k|b v−A a`. Unless this is equality to zero, either `v≥k/(2|b|)` or `a≥k/(2|A|)`. The former gives `k|1+4F a²≤1+16(b x/k)²<k` by `p≡4x mod k`. In the latter, multiplying `k|p a+v` by `4Fv` gives `k|p²+4Fv²`, so

    k|A²+4b²Fv²≤A²(1+16(b x/k)²)≤X^{16+o(1)}<k,

also impossible. Therefore

    I:    b v=A a,      (|A|/g)(|b|/g)|x,      g=(A,b).              (6)

For sufficiency, given integral x and `k>0`, keep the following divisibility tests. In II use (5) and require `k|p+4R`. For every prime with exponents `ρ,ξ` in R,x respectively, set the exponents in v,F to `ν=max(0,ρ−ξ)` and `ρ−2ν`. Since `ρ≤2ξ`, this gives positive integers with `R=Fv²`, `Fv|x`. Set `a=x/(Fv)`. Then `p+4R≡4Fv(a+v) mod k`, with `4Fv` a unit, giving the split. In I use (6), take `a=|b|/g, v=|A|/g` with `A/b>0`, and require `k|pa+v`. When `(b,k)=1` both extra tests follow from (4): in II `k|b(p+4R)`, and in I `b p+A` is a signed multiple by g of `pa+v`. Without that coprimality keep the tests explicitly. Necessity below uses no cancellation of b modulo k.

In II, `b(x+R)=S k` gives `R|S²`, since `R|x²` and `(R,k)=1`. Hence

    c² H | b d₁d₂ W².                                                (7)

In I, `|A|/g|x` gives `A|4g S` by (4) and `(x,k)=1`, i.e.

    j c² H | g W.                                                    (8)

Set `Δ=|e₁−e₂|`. As `n₂−n₁=4jH` one has `(H,n₁)|Δ`. Also `(H,d)|Δ`, since `(d₁,d₂)=1`; `(H,d₁ d₂)|e₁ e₂`. Reducing b and W modulo H gives `b≡d n₁, W≡(e₁−e₂)n₁`, so `(H,b),(H,W)` each divide `Δ²`. Thus either (7) or (8) implies

    0< |B₂−B₁|/(D₁,D₂) = |H| ≤ e₁ e₂ Δ⁶ ≤ E⁸.                       (9)

This is not just proximity in a dyadic interval or a small congruence cost. Even a difference of order X is included if the two D's have a large enough gcd.

## 3. Sparse normalized shifts at the same prime

**Lemma.** For each p as in §1, the number of ordered `(n₁,e₁,n₂,e₂,c)` satisfying (1) and (9) is `O(X^{1−10^−21})`. The same bound holds replacing `E⁸` by any fixed `X^o(1)` allowance. The exponent is intentionally small.

**Proof.** Write `t=4e₁d₁`, `h=4H`, so `n₁=jt−1`, `n₂=j(t+h)−1`. Fix `e₁,e₂,h` with `h≠0`; the cost is `X^o(1)`. Enlarge to all positive j,t in this size range with `t+h>0`, dropping gcd and factor conditions. Write

    M_i=(c²+4pe_i)/n_i=4e_i V_i−c²,
    T=(M₁−M₂+4p(e₁−e₂))/j,
    W₀=4p (e₁ t/n₁−e₂(t+h)/n₂).

The key is `n₁≡n₂≡−1 mod j`. Thus T is **integral**, and exactly

    T = W₀ + h c²/(n₁n₂) = ⌊W₀⌋ + u,       |u|≤1+4|h|L².             (10)

There is no variable modular inverse and no factor j in the number of offsets. Fix u, another `X^o(1)` cost. Each j,t now specifies at most one positive c. Sieve for the square

    (h c)²=h n₁n₂ (⌊W₀⌋+u−W₀).                                       (11)

On dyads of j,t run over the longer variable y in `(M,2M]`, fixing the other variable; the restrictions on the two n's and `t+h>0` cut out an interval. We have `X^.49≤M≤X^{1+o(1)}`. Take `β=10^−20`, `ν=10^−18`, two distinct primes `r,s∈(X^β,2 X^β]` not dividing h, and `D=rs`. For each progression `y=l mod D`, the discrepancy of `W₀/D mod 1` on this interval (count minus expected length times count) is `O(M X^−ν)`.

Here are details. In the t variable the derivative of order `m≥1` is

    4p (−1)^m m! j^−2 [ e₁/(t−1/j)^{m+1} − e₂/(t+h−1/j)^{m+1} ].

In the j variable it is

    4p (−1)^m m! [ e₁/(j−1/t)^{m+1} − e₂/(j−1/(t+h))^{m+1} ].

For fixed m both brackets have magnitude asymptotic to `|e₁−e₂|/y^{m+1}` with fixed sign, uniformly since the shifts are `X^o(1)`, `e_i≤E`, `|e₁−e₂|≥1`. With `a=log M/log X`, take m nearest to `2+18/a` for t, to `20/a` for j (`19≤m≤41` for large X). The derivative magnitudes in y are `X^{18+o(1)} M^{1−m}` or `X^{20+o(1)} M^{−1−m}` respectively, using `jt=X^{1+o(1)}`. Thus the mth derivative in progression index of `i W₀/D` for `1≤i≤X^ν`, including the factor `i D^{m−1}`, has magnitude between `M^−1.55` and `M^−.45`, with bounded ratio of extreme magnitudes.

Difference `m−2≤40` times with positive shifts at most `⌊M^.002⌋`. On the common interval the resulting second derivative, by integration, has magnitude between `M^−1.55` and `M^−.37` with bounded ratio for each choice of shifts. The second derivative estimate `O(M√λ+1/√λ)` at magnitude comparable to λ saves at least `M^.18` relative to M. Van der Corput's inequality iterated with common upper length `2M` (padding short intervals by zeros) now gives the original sum `≪ M^{1−.002/2^40}`: at each stage the squared normalized sum is bounded by a constant times `M^−.002` plus the maximum normalized differenced sum. A full dyad progression has length `M/D+O(1)`; even against this length the bound saves a factor `D M^{−.002/2^40}≪X^{−8.8·10^−16}`. Only an absolute discrepancy is needed on truncated progressions. Since `.49·.002/2^40>ν`, Erdős–Turán through `⌊X^ν⌋` gives the discrepancy asserted above.

At each prime r from the band subtract `(r+1)/(2r)` from the indicator that (11)'s right hand side is square mod r, zero included. These tests are integral on **all** y since `n₁ n₂ W₀` is integral. For distinct r,s the sum over y of the product of centered tests is `O(M X^−β)`: discard `O(M X^−β+1)` y for which `n₁ n₂` is not a unit at D (each linear factor is nonconstant or `−1` at each prime). In every remaining progression the coefficient of `⌊W₀⌋` is a unit and the non-floor part is fixed mod D. The mean product with uniform floor residues is zero by CRT. Replacing the D floor-residue arcs in each of D progressions by uniform costs `O(D² M X^−ν)`, as required. By PNT the reciprocal number of usable primes is `X^{−β+o(1)}`; deleting factors of h costs only `O(1)` primes. The sum over y of the squared average of the centered tests is thus `O(M X^{−β+o(1)})` including the diagonal. Each actual square contributes at least `1/9`. Sum over the shorter variable, dyads, offsets and parameters: the product of dyad scales is `≤X^{1+o(1)}` and the other losses subpower. This proves the lemma. ∎

## 4. What this removes

Use HUB §5's second row and choose one realization per distinct `(c,e)` **before** pairing. These are unrestricted minimizing Type II lifts per selected level, `B=b_H s` in its notation, `e|b_H`, `n=4B−1`, `c∈(X L^−.0002,2X L^−.0002)`, `E=exp(O((log L)L^τ))=X^o(1)` there. Indeed HUB's classes mod 840 give `p≡1 mod 4`; `X<b_H<2X`, `s≤L^.362` give `X/L≤n≤8XL`, `D=b_H s/e` and `1<c<2X L^−.0002`. Its `n|c²+4pe` implies `n|p+D c²` since `4eD≡1 mod n`, as required in (1). The count of realized `(c,e)` is at least `X L^.09`. Summing the falling factorials of the counts at c gives at least `(1−o(1))X L^.1802` ordered pairs by Cauchy–Schwarz. This same-measure observation is from the parallel PAIR lane. The projection of each chosen pair to the tuples of §3 is injective since it includes both e's and c. One may discard even **every representative incident to (9)** for a loss `O(X^{1−10^−21})`. Thus no argument stable under that deletion can use this two-term cancellation to pay. It remains possible that a discarded pair pays, or that a different joint reading does. Neither a power count of starts nor the small real or congruence difference alone gives that pair.
