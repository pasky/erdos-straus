# ISLAND — full credit and no common-denominator move

## §0

Result: In the quotient-five constructions of PUSH, each of the indicated unpaid dual triples is **isolated** in the bounded-debt graph of LAST, even when `(log p)^{log 2−o(1)}` distinct such triples link by whole-credit transfers instead (on PUSH's prime populations, not at every p). Transfers are not graph edges.

Label: §§1–3 PROVED elementary (no exceptional primes within the size hypotheses), using the lift identity and two-divisor criterion proved below. Graph as in [LAST](LAST.md) §8 at `036f59453`, direct-level argument adapted from [PUSH](PUSH.md) §1 at `1a8d3708c`, static argument from [SMALL](../z131/SMALL.md) §1. §4 applications relative to the indicated supply results; the distribution of long lists uses Bombieri–Vinogradov, not a prime-values conjecture. The H-entry applications use Dirichlet GRH and MESH (PUSH §§2–3 or SHOULDER §§2–3); the full tail remains CONDITIONAL on the analytic stack in those notes, including THREE.

Scope: Equality of at least one rational denominator, not sharing a factor, transferring a credit, or retaining a shift. No trap under arbitrary changes, no universal supply of the indicated divisors, no counterexample to ES. Neither a death sentence for debt three nor a claim about unrestricted heights.

Review: Opus cross-lab ACCEPT-WITH-FIXES at `0cb4014ca`: [A](../../data/z132/xreview/REVIEW_ISLAND_OPUS.md) `db6efbb38` and [B](../../data/z132/xreview/REVIEW_ISLAND_OPUSB.md) `b877721ed`, both §§1–3 by hand, A replaying 10 and B 30 instances within (2), not independent supply audits. Clarifications since review. See final PUSH `3aa5beb8f`, LAST `6d704d80f`.

Triage: BARRIER-SCOPED (retaining one denominator).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No positivity argument here. A divisor `m≡11 mod 20` of `5p+1` has negative symbol at a prime `p≡1 mod 4` by reciprocity; this sign cannot occur with a square Jacobi denominator on units.|
|F2 numerator eight|The numerator enters the quotient and the denominator identity below. No numerator-eight prediction at 131,241.|
|F3 composites|Primality used in the two-unit decompositions and the static role. No assertion at 4545.|
|F4 restricted|Not an ES family construction, let alone a restricted one at 409,2521,3361.|

The local analysis is at a fixed p, including near squares. Counting is not used to supply a tied divisor for payment.

## 1. Statement

For prime `p≡1 mod 8` take all direct levels `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`. A lift has `F|x`, `u>0`, `k|T+4F u²` with `T=1` (I) or p (II), all integral and positive. Write `a=(u,x/F)`, `u=a z`, `x=F a v`. The credit is `Fa`, debt z. With `α=p/T`, multiplication by v gives

    k c=v+α a z²,       4/p=1/x+1/(p F a c)+ z²/((p/α) F v c).        (1)

At bound U use as vertices the unordered triples of **denominators** `x, pFac, (p/α) Fvc/z²` for `z≤U`, merging identical triples. An edge joins different vertices when they have any rational denominator in common. No restrictions on credit or on whether lifts minimize.

Take

    m | 5p+1,    m≡11 mod 20,      d=(5p+1)/m,
    1<y<√m,    y²≡9 mod 20,      (y,m)=1,      G=(m+y²)/20.

Then `d≡2 mod 4`, `(y,5G)=1`. Assume `y≤U` and

    m⁵ U⁴ ≤ p y² / 10000.                                           (2)

**Theorem.** For every U as above, the following triple is isolated in the graph at bound U:

    x=Gd,      5px,      5pG/y².                                    (3)

At its direct level `k=(1+d y²)/5=4x−p` the unrestricted minimum is y. Neither integral denominator in (3) can belong to **any** ES solution, even if the solution is not required to be presented as a lift.

Indeed `k=(p y²+4G)/m<p` by (2) and `m−y²≥1`. This exhibits (1) with `T=p, F=G, a=d, v=1, z=y, c=5`. We prove rigidity in the three roles separately. The following easy inequalities will be used with `A=y²`:

    m/20<G<m/10,      k≥p A/m,      C:=x/k≤m/(2A),
    d>5p/m≥50000 m⁴ U⁴/A.                                          (4)

## 2. Rigidity at the two integral slots

**Same direct x.** Use (1) with any `z≤U`. We have `p A≡−4G mod k`, so

    I: k | A v−4G a z²,         II: k | v+a z².

In I equality would give `d A=4F a² z²`, impossible modulo 4. In I a nonzero multiple requires `v≥k/(2A)` or `a≥k/(4G U²)`; in II take `v≥k/2` or `a≥k/(2U²)`. In the first alternatives `F a²≤(x/v)²`. Then I gives `k|1+4F a²z²` with `1+4F a²z²≤1+16C²A²U²<k`, impossible. In II, `k|F a² z² A−G`, and `4C² U² A+G<k` by (2),(4), so `A|G`, impossible.

In the other alternatives `Fv²≤16C²G²U⁴`. Multiply by `Fv` and clear A using `x A≡−G mod k`. This gives

    I: k | Fv² A²+4G² z²,        II: k | Fv² A−G z².

Both dividends are at most `16C²G²U⁴A²+4G²U²<k` in absolute value by (2),(4). Hence only II and `Fv² A=G z²` are possible. This forces `y|z` and `F a² z²=Gd² A`. The latter fixes `F a c=(x+F a²z²)/k=5x`, so the triple is unchanged. This proves minimality as well.

For completeness we explain x-sterility as in PUSH §5.1. By the classical split criterion, for coprime positive integers h,N, splitting `h/N` into two unit fractions is equivalent to `r t|N, h|r+t`: take the two denominators divided by their gcd (hence coprime), and conversely use denominators `N(r+t)/(th)` and `N(r+t)/(rh)`. For a split of `k/(px)` we have `(k,px)=1`. After allowing the p factor on either side or neither, this requires `r t|x` with `k|r+t` or `k|p r+t`, up to swapping. These give lifts of debt one at x by taking `F=x/(rt), u=r` in II or I respectively. Thus x cannot occur in an integral solution.

**Same second denominator `5px`.** Now the direct denominator may change. Write `n=20Gd−1=5p+dA`: this n is a unit at p. The new lift in (1) has `F a c=5Gd`. In I, `n v=p(c+a z²)` by (1), impossible as `v<p`. In II it has `n v=pc+a z²`. Thus, writing `r=c, t=a, w=F` for the *new* lift,

    r t w=5Gd,      n | A d r−5 t z².                                (5)

Let `i=(A d r−5t z²)/n`, `j=A r−20G i`. Then

    5t z²=d j+i,       (25G z²−wr j)d=wr i.                          (6)

If `i=0`, we have `w t² z²=G d² A` and the new direct level `(p+4w t² z²)/n` is the old k; again no change. If `j=0` we have `w t² z²=A d/20`, impossible as `4∤d` and A is odd.

For the remaining signs we show `d≤100 G A² U⁴`, contradicting (4).

* `i<0`: `j≥20G|i|`, so `5tz²≥(20Gd−1)|i|`. Multiply by wr to get `wr|i|≤2U²`, whereas `d≤wr|i|` by (6).
* `i,j>0`: `r>20G i/A` and `wr j<25G U²` imply `w i j<2 A U²`. Thus `d≤wr i≤25G U² i/j≤50 G A U⁴`.
* `j<0`: `i=d|j|+5tz²`, so `A r≥(20Gd−1)|j|`. Hence `w t |j|≤A`. Substitution in `A r=20G i+j` gives

      5G(A−4w t |j|)d=(100G t z²−|j|)w t.

  The parenthesis on the left is odd, giving `d≤21 A² U²` by the triangle inequality.

Even (5)'s zero-i alternative is impossible at `z=1`: `A d r=5t`, so `r=5r₀` since `5∤A d`, and then `t=A d r₀`, hence `G=A w r₀²`, contradicting `(G,y)=1`. Equivalently a split as in (5) at `z=1` gives `4/p=1/x′+1/(5px)+1/(p w v′ r)` with `v′=(p r+t)/n`, `x′=w t v′`, and `x′=x` at `i=0`. In applying (5) to an ES solution we have `n|p r+t` directly: the residual fraction `n/(5px)` is reduced since `n=4(5x)−1` and `p∤n`. Both factors in its two-unit split cannot come from `5x` alone, since then their sum is at most `5x+1<n`. Removing one p gives `rt|5x`, `n|p r+t`, and hence (5) by `5p≡−dA mod n`. This excludes every integral completion retaining the second denominator.

## 3. The rational slot

The third denominator is nonintegral. If retained it must again be the third one in (1). The other two denominators must split

    m/(5pG).

It is reduced, since `(m,5pG)=1` by the hypotheses. As `m>10G`, both factors cannot come from `5G`. Removing p in the two-unit test gives `r t|5G`, `m|p r+t`, or `m|r−5t` by `5p≡−1 mod m`. If `r>5t`, the difference is too small. If `r<5t`, write `5t−r=i m`; then `i≤2`, `t>2G` and `r≤2`. Thus `5|t` since `t|5G` and `t>2G`. But `−r≡i mod 5` is impossible. The remaining `r=5t` specifies a unique ratio, hence the original pair of denominators. This argument has no debt cutoff.

Finally x cannot be a new second slot since it is less than p, and `5px` cannot be a direct denominator. If either integer occurs in the third slot we get an integral solution, already excluded. This proves the theorem. ∎

## 4. Where the assertion applies

In the tower of [PUSH](PUSH.md) §5 take `m≤p^.124`, so `U=√m` satisfies (2) for large p. Every listed y (including 3) gives its own isolated vertex, despite **all** the debts being transferable in decreasing order. On the prime populations of PUSH §§5–6 we may also retain its *separate* exit using a reserved prime `19 mod 20`. Thus even an actual chain of full-credit transfers ending in a classical payment cannot use any common-denominator move between these unpaid terms at this bound. This is not a new supply of ES solutions.

In [SHOULDER](SHOULDER.md) §§2–3 take `y=H<17p^.05` and `m≤p^.156`; (2) again holds at `U=y` for sufficiently large p. Thus the H vertex in the conditional chain also has this rigidity at `U=H`; the preceding W vertex has larger debt than U and is outside this graph. These conclusions concern unit-slot retention, not obstructions to the different credit mechanism used to enter or leave these vertices. No density claim here is made after excluding the independent classical exits.
