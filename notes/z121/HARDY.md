# HARDY — leaving a long core by a signed product, and isolated positive tails

## §0

Result: A partial congruence on the whole primitive ray permits a strict drop to a new Hardy pair and can reach a peak even with all five original cuts barren; infinitely often an unpaid long core at reciprocal cost 4 and score tending to 1/4 admits **no** nontrivial first step retaining a level or ray at polylogarithmic cost or inverse-polylogarithmic score.
Label: §2 PROVED (elementary pointwise drop and payment, rel. `notes/z120/RARETAIL.md` §6.2). §§3–7 PROVED rel. RARETAIL (6), (19), (26) (not S3), `notes/z120/RECIPROCITY.md` §2, `notes/z120/SHORTCORE.md` §11, `notes/z116/WINDSEMI.md` §§5,7,18 for Hardy identities, quadratic reciprocity, classical Dedekind reciprocity and cotangent formula, Dirichlet, Linnik, Siegel–Walfisz, Mertens, fundamental lemma in dimension 3, divisor bound and quadratic ideal factorization.
Scope: The obstruction concerns a **supplied** pair and the specific first-step and payment rules in §1, at soluble primes `p≡1 (840), p≡7 (11)`. Asymptotic and ineffective (Siegel–Walfisz), with astronomically large scales and no explicit isolation instance; not a failure at global optima or all starts. No proof of ES or eventual ES.
Review: cross-model ([Claude Opus audit](../../data/z121/xreview/REVIEW_HARDY_OPUS.md), ACCEPT-WITH-FIXES on `96335b317`, R1–R5 addressed here). Accepted §2 and §§3–7 as scoped above. Independent Python replay of the §2 inline check and example, §3 algebra on sample instances and §4 identities on sampled labels, not asymptotic isolation. Audit §5 exclusions: no independent check of the sieve lower bound, cotangent boundary terms, Pell count constant, soundness of unused (2) payments, priority or Lean verification.
Triage: METHOD-CX
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The input unit has negative character; the odd-square Jacobi analogue has none. The new label's sign uses reciprocity, not persistence under arbitrary resplitting.|
|F2 numerator eight|131 is outside the domain. At 241 the divisions are by 4, not 8: neither the transition `4az=p+B` nor the cheap-cost exits give extra multiplier parity.|
|F3 composite zeros|The launch uses a prime and its inverse graph. No deduction of II even from a paid I pair at 4545.|
|F4 restricted primes|Both types, no claim of ★ at its 14 misses, of the López II line at 193,2521,66529, or of a prime-level II exit at 3361.|

## 1. The search and the result

Fix a prime `p≡1 (24)`. Write `z*=(4z)⁻¹ mod p`, labels in `[1,p)`, and use unordered inverse pairs with `χ(z)=(z/p)=−1`. For an orientation z set

    v=⌈p/(4z)⌉,   m=4vz−p,   e=(4zz*−1)/p,   h=ve−z*,
    me=4hz+1,     m z*=hp+v.                                         (1)

Thus `m,e≡3 (4)`, both `<4z`, `1≤h<min(m,e)`. Write `d=m(z*)` and `h*=h(z*)`; e is shared. Put `g=gcd(v,h)` and call `a:c=(v/g):(h/g)` the ordered **ray**. In particular `m | pc+a` since `(m,g)=1`. We use the score from RARETAIL, with the orientations explicit:

    j=J_z(p)=−∑_{1≤i<z} (−1)^floor(pi/(2z)),     k=J_{z*}(p),
    R_z=j((4k+2)z+e−p−j)/(z+1)².

A step may change **everything** except a single shared value in the two pairs' level lists `{m,e,d}` (any roles) or a single shared ordered ray (either orientation of each pair). Also grant the **forward** half-ray move of §2 on either orientation, even if it breaks every incidence. For direct payments grant:

* At either ray, **all** `B | pc+a` with `B≡−1` or `−p mod 4ac`. This includes arbitrary signed subproduct changes to the given divisor m within the factorization of `pc+a`: take any occurrences out of m and any in from the complementary factor. See `notes/z113/TRYHARD.md` NF1 and SHORTCORE §13.
* At **each** level L, test all three:

      K:  r+s≡0 or pr+s≡0 (L),   rs | (p+L)/4;
      A:  r+s≡0 (L),             rs | (pL+1)/4;
      F:  p≡−4rs (L),            r,s | (L+1)/4.                    (2)

  Positive integers; F uses separate divisions. K is the full signed divisor-ratio test at the additive window including the extra p slot, A the I opposite-divisor test, F the II outer-modulus test (`notes/z119/SWEEP.md` §1, `notes/z115/MINWIND.md` §5). For K with `N=(p+L)/4`, use opposite divisors of `pN` to split `L/(pN)`; for A use the ET I identity as in §2. For F take `a=gcd(r,s), D=rs/a², c=(L+1)/(4aD)` in the II ray test at B=L. In the applications L is a p-unit. No primeness of the level or bound on the number of its factors is assumed.

**Isolation theorem.** Given any fixed `b>0`, there are infinitely many soluble primes `p≡1 (840)` with a negative pair `{Y,X}` such that:

1. `H_p(Y)=−1`, both J positive, `h(Y)=4`, `R_X→1/4`, `R_Y<0`; the core at Y has five syllables. This is the RARETAIL §6 reciprocal regime `m=o(v), m²=o(Y)` (not the specified t-arc): `j∼Y/M` is polylogarithmic and `k∼p/(4Y)`. It is not the §3 polynomial simultaneous tail.
2. **None** of the direct payments above works. On each ray even the half test `B≡−p mod 4a` gives only the old outer level, and the only negative pair on that ray is the original one.
3. For **every different neighbor** `{z,z*}`,

       min(h,h*) > (log p)^b,       max(|R_z|,|R_{z*}|) < (log p)^(−b).    (3)

Thus there is **no first step** to a different pair retaining a level or ray and staying within the stated slack in **either** statistic. The additional forward half-ray move stays put. The result is ineffective and the prime scales are astronomically large (§3); the finite checks do not verify isolation. It is not a veto on larger excursions, changing all incidences together, or a more selective launch. We prove it in §§3–7. The key to bounding scores on an entire variable-size neighborhood is that a large reading at a small shared level needs an exceptional residue (§4), whereas at the large central level it forces a short line under a quadratic divisibility constraint (§6).

## 2. A signed move which really changes the pair

**Pointwise lemma.** On the ray `a:c`, allow `B | pc+a` satisfying just `B≡−p mod 4a`. Write

    Z=(p+B)/(4a),     t=c mod B in [1,B).

Use `Z<p`. If `(t/B)=1` and `t<h`, this gives a negative label Z with strictly smaller cost, `h(Z)≤t`. In particular **any** divisor B of `gcd(pc+a,c−t₀)` larger than `t₀∈{1,2,3}`, satisfying the half test, `Z<p` and `(t₀/B)=1`, pays ES. There is no need to have `c | Z`. This move uses the given ray **before** reducing the new cost; it can change even that ray after reduction. At the §3 launch the only B on either half ray is the original outer level and both rays are already primitive before reduction; this extra move therefore goes nowhere there.

Indeed B is 3 mod 4, coprime to ac (here `a≤v<p`), and `4Zt≡−1 mod B`. Hence `(Z/p)=(Z/B)=−(t/B)`, by reciprocity using `p≡−B mod 4Z` (even Z forces `B≡7 mod 8`). Now `E=(4Zt+1)/B` is between 1 and `4Z−1` and `pE≡−1 mod 4Z`, so is exactly `e(Z)`. Replacing B by its least positive residue mod `4Z` gives `m(Z)` and subtracts `E floor(B/(4Z))` from t. This proves the drop. The `c−t₀` test does not require `t₀<h` for payment.

For clarity the RARETAIL §6 payment works on the whole graph. At `h | v²z`, `g=gcd(v,h)=gcd(z*,h)` since `(e,h)=1`; take

    α=z*/g,   β=h/g,   γ=(α+β)/e=v/g,   D=g²z/h.

Then `4Dαβγ=p(α+β)+γ`, giving denominators `Dαγ,Dβγ,pDαβ`. At negative sign we have `(h/m)=1` by the same reciprocity. For `h=2` this forces `m≡7 mod 8`, hence `2|vz`; for `h=3` it forces `m≡2 mod 3`, hence `3|vz`; 1 is automatic. This proves the cheap exit. In general the payment is among the A tests at e.

**Example.** At `p=2689`, start with `z=202,z*=1035`, levels `543,311,1451`, rays `4:209,1:109`. Both J are positive (`5,4`), `H=−1`, scores `6265/41209,81552/1073296`. All five direct cuts miss. Yet in `209p+4=3³·5·23·181` change `543=3·181` to `B=207=3²·23` by removing 181 and inserting 3 and 23. This hits the half test at `t=2`, not the original full payment. The new pair is `181,26`, `m=207,e=7,h=2`, `R_181=1`; the I triple above is `(9412,724,12654434)`. Exact small miss check (Python):

```python
from math import isqrt
p=2689
def div(n): return {j for i in range(1,isqrt(n)+1) if n%i==0 for j in (i,n//i)}
assert div(p)=={1,p}
for L in (543,311,1451):
    Q=div((L+1)//4); assert all((4*r*s+p)%L for r in Q for s in Q)
    for n,terms in [((p+L)//4,[1,p]),((p*L+1)//4,[1])]:
        S={r%L for r in div(n)}; assert all(-k*r%L not in S for k in terms for r in S)
for a,c in [(4,209),(1,109)]:
    assert all((B+k)%(4*a*c) for B in div(c*p+a) for k in [1,p])
```

## 3. Planting a cost-four pair

Choose arbitrarily large prime W with `W≡2 mod 3, W≡1 mod 5·7·11`. Put `M=16W−5`. Choose E by

    E≡19 mod 32,   E≡1 mod M³ W,   E≡2 mod 5,   E≡1 mod 7,
    Y=(M E−1)/16 prime.

This works by Linnik on the progression for Y: its step is `2 M⁴ W·5·7`, Y is odd, at W use `16Y≡−6`, and the other unit conditions follow by substitution. In particular `M³<E≤M^{O(1)}`. Put `P=exp(M^{1/B₀})` for a fixed sufficiently large `B₀>1000+100b`. All fixed powers of Y are polylogarithmic in P. Vary p over primes of `(P,2P]` satisfying

    p≡1 mod 840,   p≡7 mod 11,   p≡−M mod 4Y.

These are compatible reduced classes, and `11|3p+1` pays II on `1:3`. Put

    U=(p+M)/(4Y),   X=E U−4,   C=(5E+1)/16,   D=4C U−5.

The relations

    4X Y=pE+1,   M X=4p+U,   D=4W X−p=(5X+U)/4,   D Y=Cp+W

show that Y has outer level M, partner X with outer level D, shared E and costs `4,C`. Indeed `M<4Y`, `D<4X`, both labels in range. U and X odd, `(W,C)=1` by `C≡6/16 mod W`, so rays are `U:4,W:C`. The sign is negative by `(4/M)=1` and (1). For `V=(E−3)/16`, the core at Y is `(V,−1,1,1,W)` in the z notation of SHORTCORE §11: the core matrix is `[−M,8;2Y,−E]` by multiplying shears (the middle three in position are the upper, lower, upper product `[1,−2;0,1] [1,0;−2,1] [1,2;0,1]=[5,8;−2,−3]`); prepend the upper shear to get first column `(p,2Y)`. By RECIPROCITY (1) and SHORTCORE §11.3, `H=−1, j=V+W, k=U−1`. Thus `R_Y<0` since its second factor is `M+E−2Y−j`, and `R_X→1/4` by substitution.

We can and do require **U,X,D all have no prime factor ≤Y¹⁰**. Write `T=P/Y`, so `U≍T`. There are still

    ≫ T / (log P · log³ Y)                                           (4)

choices. At 2 all three are odd, and at `3,5,7,11` the triples `(U,X,D)` reduce to `(2,1,1),(3,2,2),(2,5,5),(5,1,8)`. At every other prime ℓ exclude at most three U residues, by the primitive linear polynomials (`5∤C`). Relative to the p progression the removed density is at most `3/(ℓ−1)`; at `ℓ=Y` the new digit is uniform among ℓ choices. The squarefree intersections have product densities by CRT, at most `3^ω(n)` classes modulo `9240 Y n`. Apply the fundamental lemma lower sieve in dimension 3 at level `(Y¹⁰)^s` for a sufficiently large fixed s: Mertens gives dimension 3 and product `≫1/log³Y`, and Siegel–Walfisz covers the fixed polylogarithmic level with arbitrarily large log saving after summing these errors. This proves (4). In exclusions below we may upper bound by counting all integers U, retaining only indicated restrictions. We will lose `o(T/(log P · log³ Y))` in total.

## 4. Small shared levels: a sparse-residue estimate on both orientations

Set `H₀=M^{1/20}`. For `L=M,E`, if `m(z)=L` or `e(z)=L`, all pairs violating

    min(h,h*)>H₀,      max(|R_z|,|R_{z*}|)<1/H₀                      (5)

have z modulo L among `O(L^.91)` unit classes depending only on L and M.

**Proof.** Write `s(a,n)` for the classical Dedekind sum. For either L one has the exact identities

    j=z/L−4s(4z,L)+2s(2z,L),
    e+4zk−p=L+1/L+4z(−4s(z,L)+2s(2z,L)).                            (6)

Indeed use RARETAIL (6) and reciprocity to get `j=1/2−4s(p,4z)+2s(p,2z)`; use its (26) for the second. Replace p by `−L` (or its inverse, with identical sums) and apply reciprocity again. Exclude classes where any sum at modulus L on the right exceeds `L^.1` in absolute value. They number `O(L^.9 log² L)` by the cotangent formula: for each `i=1,…,L−1`, over units a, `∑ |cot(πia/L)| ≪ L log L` by grouping with `gcd(i,L)`, then sum `|cot(πi/L)|`.

By (1), `h≡−1/(4z) mod L` with `0<h<L`. Exclude `h≤L^.8`. When L=e do this and the sum exclusions also for `z*≡1/(4z) mod L`. When L=m exclude additionally `h | L+i` for any `1≤i≤4H₀`: these cost `H₀ L^{o(1)}` classes. Indeed `4hh*−1=(4h⌈p/(4z*)⌉−m)e` by (1), so `h*≤H₀` implies that condition.

Every label at level L has `z>L/4`. On the remaining classes (6) gives `|R_z|≪(1/L+L^.1/z)(1+L^.1)`. For L=e this works also on reversal. For L=m, `e>h>L^.8`, `z*≍ve` since `p≫L`, `k=v+O(1+L^.1)` by (6), and `|j|≪e/h+L^.1`. Also `p/z* <4z/e < L/h`. To bound the p term more sharply use `p/(z*)²≪ L/(hve)`. Direct substitution gives

    |R_{z*}| ≪ (1+L^.1)(1/h + L^.1/e + L/(he) + (1+L^.1)/e²).

Since `e>h>L^.8` this is `o(1/H₀)`. This proves (5) outside the exceptional classes.

**Avoiding those classes.** With L as outer level, z divides `(p+L)/4`; with L central, z and its partner multiply to `(pL+1)/4`. The four numbers are

| L | outer budget | central budget |
|---|---|---|
| M | `Y U` | `M Y U+(1−M²)/4` |
| E | `Y U+(E−M)/4` | `Y X` |

Write each as `Y^i Z`, `i=0,1`, where Z is primitive linear in U, `Z=P^{1+o(1)}` and coprime to L. Primitivity in the two unforced entries uses `Y>M²,E`. For a central budget choose the smaller label, as exceptions are symmetric there. Write the divisor tested as `Y^j n` with `j≤i, n|Z`. In the forced entries (`i=1`), `n=1` gives only the original label Y or 1, the latter impossible. Otherwise for `n≤√Z`, n is at least `L/4` by roughness or by `z>L/4` in the unforced case. The harmonic sum over these n in `O(L^.91)` classes is `O(L^{−.09} log P)` by summing progressions. Each costs `O(T/n+1)` choices of U by primitivity. For `n>√Z`, only an outer budget needs consideration (in the forced central entry one can instead allow `n≤√(Y Z)` in the preceding count). Fix `r=Z/n≤√Z`. Now `r|Z` and Z is restricted to `O(L^.91)` classes mod L; the outer slopes are units there. Thus the loss over all r is `O(T L^{−.09} log P+P^{1/2+o(1)})`, negligible as required. This handles both possible roles of each small level.

## 5. No direct payment at the small levels or rays

First F in (2) costs `L^{o(1)}` classes of p mod L, hence negligible since `(Y,L)=1`. For the other tests write `rst=Y^i Z` in the relevant budget in §4. For K the p-slot test is equivalently `4r²t≡−1 mod L` by `p≡4rst` and cancellation. Thus try this congruence in K and `r+s≡0` in K and A.

Allocate the known Y, if present, to one slot and fix the **two smaller remaining factors** of Z, product `n≤Z^{2/3}`. In K, if the unknown largest factor occurs in a tested slot, substitution of the product into the test restricts Z to `L^{o(1)}` classes: a linear or unit square equation. Combined with `n|Z` this costs `O(L^{o(1)}(T/(nL)+1))` by primitivity and the unit slope at L. Summation over the two factors gives a negligible loss.

In A, `4rst≡1 mod L`, so if the unknown factor occurs in `r+s≡0`, exchange r,s to make s unknown and use `4r²t≡−1`. Thus in every remaining case a test `r+s≡0` or `4r²t≡−1` is imposed on the two known factors after restoring their possible Y. If either factor before restoration exceeds `L^{1/5}`, its harmonic sum given the other factor is `≪L^{−1/5+o(1)}+L^{−1+o(1)} log P` by linear or unit square congruences. Again sum with `O(T/n+1)` choices per pair. If both factors are smaller, in a forced entry both equal 1 by roughness, and the tests fail directly since `Y≡−1/16 mod L` with L large. In an unforced entry they fail by size. This proves the claimed loss in (2) at M,E.

**Ray U:4.** For `B|4p+U=M X`, `B≡−p mod 4U` means `B≡M mod 4U`. If `B>M` the complement `J=M X/B` is `O(Y)` but `J≡−4 mod U`, impossible. For `B≡−1 mod 4U`, similarly `J≡4M mod U`, forcing equality, impossible by oddness. Thus only M survives the half test, and `16U∤p+M` since Y odd.

**Ray W:C.** Here `B|Cp+W=D Y`; even modulo W, exclude `B≡−1` or `B≡−p≡D`, except `B=D` in the latter. Indeed `Y≡−C≡−6/16 mod W`, and we can exclude any bounded number of p classes mod W. This deals with `1,Y,D,DY`. Otherwise `B=Y^j n`, `j=0,1`, `1<n<D`, `n|D`. One of n or `D/n` is restricted to a single residue mod W, since `D` is a unit. Both are rough. For the restricted factor up to `√D` use the harmonic estimate of §4 with one residue; above it fix its complement, using `4C` a unit mod W exactly as for large n in §4. This costs `O(T log P/W+P^{1/2+o(1)})`. Finally `4WC∤p+D` since `C>1` and `(X,C)=1` by `4CX+1=DE`.

A pair sharing a ray must thus have the same outer level in that orientation, by (1). Its label must be Y or X, respectively, divided by some positive integer. For Y use primality and exclusion of label 1; for X use `D<4z`, `D>5X/4` and roughness of X. This proves the ray assertions.

## 6. The large level D cannot lead to another high pair

**D outer.** If `m(z)=D`, then `v z=W X`, `z>D/4>5X/16`, hence `v<4W`. By roughness of X and primality of W the only new label is `z=W X`. Here

    z*=(Y+n p)/W,     1≤n<W.

We can insist `n≥√W`, losing `O(T/√W+W)` choices by reduction mod W. In particular `z≍p`, `z*≥p/√W`.

For coprime small positive A,B of polylogarithmic size one has

    s(A/B mod p,p)=p/(12AB)+O((A+B) log p).                         (7)

In the centered cotangent formula the line `B l=A i` gives the main term up to `O(1)` by replacing cotangents by their reciprocal arguments and summing inverse squares as in RARETAIL §3.2. Else `|l|≥p/(2B)` or `|i|≥p/(2A)` and the bound follows by the permutation property. Apply RARETAIL (6) to `z*≡Y/W` and `z≡W/(4Y)`: the leading terms in `4s(4z*,p)−2s(2z*,p)` cancel since W is odd. Hence `|k|≪Y log p, |j|≪p/(W Y)`. Substitution gives both scores `O(log p/√W)` in absolute value (the separate p terms are `O(1/(WY)+WY log p/p)`).

Here `v=1`, so (1) gives `h=(D z*−1)/p≥D/√W` since `n≥√W` and `DY>W`. If `h*≤H₀` then `D+i=l h` with `1≤i≤4H₀`, as in §4, and `l≤2√W`. This gives `D(p−l z*)=−(i p+l)`, so `|p−l z*|≪M H₀`. But `p−l z*=((W−l n)p−lY)/W` and `W≠l n` by primality, a contradiction.

**D central.** If `e(z)=D`, both labels exceed `D/4≫p/M`. If `h≤H₀`, then `v≪M`, `m=(4zh+1)/D≪MH₀`. From `D v=z*+h` and `m z*=hp+v`,

    D | hp+v+m h,     D | C(v+m h)−W h.

The latter dividend is strictly positive (`C≫E≫M H₀`) and polylogarithmic, impossible. Likewise on reversal.

A score of absolute value `≥1/H₀` would require at least one of the two J's of magnitude `≥p^{1/2−o(1)}` by the score formula and `|J_z|≤z`. By RARETAIL (6) and the cotangent formula this gives a relation

    a z≡b mod p,      1≤|ab|≤P^.51,                                  (8)

interchanging the labels if necessary. Indeed group centered terms of the relevant Dedekind sum by **primitive direction**, which still lies in the lattice since the common divisor is prime to p. Each dyadic box of primitive points of product scale R, including the contributions of all their multiples, costs `O(1+p/R)`: the number of directions is `O(1+R/p)` by determinant-p area (or the triangulation in RARETAIL §3.2), and the cotangent bound on each direction is `O(p/R)` by summing inverse squares. If all centered products exceed `p^.505` this costs `O(p^.495 log² p)` in total, too small. Absorb the bounded multiplier 2 or 4 in (8).

Now `(4Y)zz*=C p²+W p+Y=:Q(p)` has negative discriminant. For each a,b use the shorter of `a z=l p+b` and `4b z*=l p+a`, meaning use the one with smaller coefficient on the label. There are `O(min(|a|,|b|))` possible integers l. For `l≠0` the linear expression divides Q(p), hence divides a fixed nonzero integer of polynomial size by substituting the rational zero in Q and clearing denominators. This leaves `P^{o(1)}` choices of p. Zero l is impossible by size. Summing over (8) costs `≪P^{.765+o(1)}`, negligible. This eliminates the last possible high neighbor, without assuming its core is short.

## 7. The three direct tests at D

**F.** A hit supplies positive `a,c,q` with `D+1=4acq` and `D|pc+a` as in §1. Thus `D|C a−W c`. Equality `Ca=Wc` would require `C | D+1`, impossible since `D=4CU−5`. If `Ca≥D`, then `cq≪C`, and multiplying the divisibility by `4cq` gives `D|C−4W c²q`, impossible by size and `(C,W)=1`. If `Wc≥D`, likewise `D|4C a²q−W`, impossible. These alternatives exhaust nonzero differences.

**K.** Here `N=W X`, `4C N≡−W mod D`, `Cp≡−W`. Thus `D|r+s` or `D|W r−C s`, with `rs|N`. Equality `Wr=Cs` is impossible since `(C,N)=1`. Otherwise one factor, say r, is at least `D/(2 max(W,C))`, so `l=N/r` and `s≤l` are polylogarithmic. Multiplication by `4C l` gives respectively `D|−W+4C l s` or `D|−W²−4C² l s`, impossible by size and coprimality. With s large the second numerator instead has the form `4CW l r+CW` with `l=N/s`, again impossible.

**A.** Write `a+b=Dc`, `a≤b`, `4qab=pD+1`, with local positive integers a,b,c,q. Then `qac≪P` and `D |4qa²+1`, whence `qc²≪P²/D≪PM`. If `q>P^{1/4}`, fix a,c in `ac≪P^{3/4}`. Since `p=(D Y−W)/C`, `b=Dc−a` divides `Y D²−W D+C` and thus divides `Y a²−W a c+C c²`, a positive integer of polynomial size. This costs `P^{3/4+o(1)}` choices total.

Otherwise fix q,c, at most `P^{5/8+o(1)}` choices, and use

    C q (a−b)²=(C q c²−Y)D²+W D−C.

The leading coefficient is nonzero since Y prime and `1<C<Y`; the discriminant is nonzero since W odd. There are `P^{o(1)}` choices per q,c: completing the square gives `s²−n t²=N₀≠0` with `n≠0` and all quantities polynomially bounded. For square n factor directly; otherwise the element `s+t√n` in the full quadratic ring generates an ideal dividing `(N₀)`, with divisor-bound many possibilities. Each ideal has `O(log P)` possible generators here by bounded roots of unity and the absolute gap above one for absolute values of real quadratic units, using both embeddings. This completes the A exclusion.

All losses are negligible against (4). Since `H₀>(log p)^b`, (5) and §6 imply (3), proving the theorem.

**Gap (Assessment).** The signed move in §2 pays by **discarding** multiples of B from the cost, not by requiring the full class at the original shift. At the constructed primes even this partial class singles out only the old divisor. More generally the cost is not a potential without a supply theorem for new factors or a move bypassing all three levels and both rays. The argument does not force any particular starting pair at a prescribed prime; it does not prevent other starts from paying immediately.
