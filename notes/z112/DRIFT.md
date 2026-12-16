# Reflection with a large odd prime in the delay, and moving quadratic fields

## §0

Result: An actual equal-multiplier pair can be shortened across an odd prime factor of the delay under a split-cofactor bound, giving an ordinary solution at delay `2r` in the range of §2. Separately, even for escaping shapes and unequal multipliers, a large common factor with a bounded polynomial in rational numbers of small radical is excluded under (V). Thus the logarithmic label height is sublinear in the delay at fixed p, with **no** shape or multiplier matching in that size bound.

Label: PROVED (elementary shortening and §3 relative to z111 `MIRROR.md`); CONDITIONAL on rational truncated Vojta (V) for §§4–6.

Scope: Ordinary primes. No supply at the sufficient cutoff, no decision on ES. The conditional part concerns actual integer factors, not equidistribution. No priority claim.

Review: internal hostile Astra, `data/z112/xreview/REVIEW_DRIFT.md`, same model, cross-lab review owed.

Triage: BARRIER-SCOPED / METHOD-CX (reflection and candidate sources)

STATUS delta: none

Inputs and motivation: z110 `CONTACT.md` §§10–12 and z111 `MIRROR.md` §§7–10,19. We want an ordinary hit, not a local prescription at selected primes. CONTACT §11 uses deep **dyadic** phase to remove the negative sign. Here the odd-prime mechanism shortens **both** signs, even when the dyadic depth is fixed. For constructing new pairs, a problem with the previous log-height restrictions is that the Pell field can vary. We address that issue separately. Paper proof; no code or coefficient uniformity in conjectural height inequalities required.

| Screen (`FRONTIER.md` §§2–4,7) | Application |
|---|---|
| F1 odd squares | The shortening assumes actual marks, not just their conic. At an odd square base with the required coprimalities even the chart-II mark at an odd order is impossible by the square test (see §2). Primality is used in §3. |
| F2 numerator eight | The shortening also works for eight (extension suggested by the reviewer). At `8/131,8/241` this rules out the qualifying `M=2r` inputs; a construction must distinguish four. |
| F3 composite zeros | No claim of supply for composites or of a Type II hit at 4545. |
| F4 restricted zeros | Full Type II output of the `2r` test, not a prescribed slice. An actual source must meet an additional order restriction; not promised even at soluble primes. |

## 1. Notation

Fix a prime `p≥5`, `h=4 or 8`. Use the reflected orientation with `μ=p`. At delay `M≥2` take positive integers `A,B,k,l`, satisfying

```
  (A,B)=1,      p∤ABkl(A+B),     k,l | N=A+B,
  hAB | 1 + pk p^M,              hAB | p^M + p l.                  (1)
```

Call these actual pairs. Both marks are required. The parameters of MIRROR §7 are

```
  F=N/k,    G=N/l,    T=FG,    K=(p²kl−1)/(AB),    H=KT.
```

Thus `h|K, p∤H`, and

```
                    p²(A+B)²−HAB=T.                               (2)
```

The conic parameter H here is **four times** that of CONTACT §11. An admissible tuple requires the conditions in the first line of (1) and `K∈hℕ`, not the actual marks. We write `X=log max(A,B)`.

## 2. Removing a large odd prime from the delay

Suppose `k=l, M=m r` where m is a positive even integer and r an odd prime not dividing `p(p^{2m}−1)`. Write `D=p^{2m}−1`. As in CONTACT §11.2, split

```
    A=a a′,    B=b b′,    (pk−1)/2=e ab,    (pk+1)/2=u a′b′.
```

Indeed `pk≡−1 mod h` by (1) (m even), and the two halves on the left are consecutive integers, the first odd. Assign each prime power of AB to its side, possible since `hAB|p²k²−1`. We have `h/4|u` since e is odd. For any label or component z let `z₀=gcd(z,D)`.

**Shortening.** Suppose

```
                  r > (2D+1) F max(e,u) + p(D+1).                 (3)
```

Then `k₀=(A₀+B₀)/F` is an integer and the two marks hold with the same h, `A₀,B₀,k₀,k₀` and delay m. The shortened tuple still satisfies the coprimalities of §1.

**Proof.** By (1), `hAB|p^{2M}−1`. At each prime of D its valuation in `p^{2M}−1` is unchanged from D, by the geometric sum modulo that prime and the hypothesis on r. Consequently the subscript-zero operation on the displayed factors of AB extracts the entire D-supported part and is multiplicative there. In particular `hA₀B₀|D`. At each other prime of AB the order of p divides `2mr` but not `2m`, so the prime is `1 mod r`. Therefore each component is congruent to its subscript-zero part modulo r, regardless of multiplicities or the number of large primes. Put `N₀=A₀+B₀`. The two identities

```
                pN₀ = F(2e a₀b₀+1) = F(2u a′₀b′₀−1)             (4)
```

hold first modulo r and hence exactly by (3), since `N₀≤A₀B₀+1≤D+1`. In particular `F|N₀` since `p∤F`.

Now `p^M≡p^m mod hA₀B₀` by `r` odd. At the odd primes of `A₀B₀`, (4) gives the same sign of `pk₀` as `pk` at the full powers. At 2 we have `pk−pk₀=2u a′₀b′₀(a′b′/(a′₀b′₀)−1)` with the parenthesis even. Since all the 2-part of AB lies in `a′₀b′₀` and `h/4|u`, this suffices modulo the 2-part of `hA₀B₀`. Thus the marks descend. Also `p²k₀²−1=4eu A₀B₀`, but this alone would not ensure a p-unit multiplier. If `p|N₀` then `A₀≡−B₀ mod p`; this is excluded by the sign calculation just below. ∎

**Sign detail.** The second mark at m says `hA₀B₀|p^{m−1}+k₀`, so `k₀≡−p mod 4`. For any odd prime `q|A₀B₀`, reciprocity gives `(q/k₀)=(q/p)`: indeed `(k₀/q)=(−1/q)(p/q)` since m is even, and k₀ and p have opposite classes modulo four. For 2 dividing the product, `k₀≡−p mod 8` gives the same conclusion. But `A₀≡−B₀ mod k₀` implies `(A₀B₀/k₀)=(−1/k₀)`. Thus `(A₀B₀/p)=−(−1/p)`, impossible if `p|N₀`. With a square in place of p and the input coprimality, the same computation on the original labels makes each divisor symbol positive, which is the square obstruction.

**Ordinary case.** For `m=2` we get `hA₀B₀|p+k₀` outright. With `v=(p+k₀)/(hA₀B₀)` the denominators are

```
                  v A₀ B₀,      p v F A₀,      p v F B₀.
```

The test is one-sided: the output has `hA₀B₀|p⁴−1`, not required of an ordinary solution. At a fixed p, `M=2r` has constant dyadic depth. The bound `F max(e,u)=o(r)` suffices along a sequence as `r→∞`; in particular `H=o(r)` suffices. Large F enters the former bound only to the first power. This argument does not force the original labels to pay or require either sign component to have only new primes. It uses no height bound on the labels themselves.

## 3. The moving conic

For the remaining assertions we may even vary the prime along a sequence with `X→∞` and `log p=o(X)`. For admissible tuples in this range

```
     log H=o(X),     log A, log B, log k, log l = X+o(X),
     H>4p²,       Δ=H(H−4p²) is not a square.                     (5)
```

Here and below discard finitely many indices. To check uniformity in the first assertion, use the descent in MIRROR §7.1, with `A>B` after swapping. Its argument giving `H>4p²` is pointwise. With `ρ>1, ρ+1/ρ=H/p²−2`, it produces an integer `i≥1` with `B≥(ρ/p²)^{i−1}`, `H≤p^{8i}/K`. If `log H≥ε X` along a subsequence then `i→∞` and `log(ρ/p²)≥ε X/2` eventually, impossible. The other sizes follow from (2) and `K,F,G≤H`. Nonsquareness is MIRROR §10.1: otherwise `H=z a²,H−4p²=z b²` with the same squarefree z, `z|4` since `p∤H`. Both a,b are even and `z((a/2)²−(b/2)²)=p²`, forcing `z=1, H=(p²+1)²`. Then `(p² A−B)(A−p² B)=T≤(p²+1)²/4` is impossible as `A≥p² B+1`.

## 4. A common-factor bound without freezing the field

Assume **(V)** as in `notes/z109/RETURN.md` §2: on every smooth projective geometrically integral variety over ℚ with reduced simple normal crossings divisor D and big bundle L, off a proper closed subset, for every rational ε>0,

```
                   h_{K+D} ≤ N^{(1)}(D) + ε h_L + O(1).
```

Use the ordinary height machine, smooth models, characteristic-zero resolution of maps and pairs, and Stein factorization as there. This is a geometric hypothesis, not a claim about a verified proof of it.

**Theorem.** Under (V), take any sequence as in (5), and put `f=AB(A+B)`. Then

```
                         log rad(f)=3X+o(X).                       (6)
```

Let `x₁,…,x_s` be any fixed number of nonzero rational quantities of logarithmic height `O(X)` for which the primes occurring in numerators or denominators have total log weight `o(X)` (without multiplicity). Take a nonzero value `R=P(x₁,…,x_s)` of a polynomial of bounded degree with varying rational coefficients of height `o(X)`. Then

```
                  log gcd(f, |numerator(R)|) = o(X),              (7)
```

using lowest terms. This includes large divisors of `ABkl` as to their prime support: `k,l|N` and the multiplicity in `ABkl` is at most twice that in f. No fixed field or fixed set of primes is imposed on the sequence. In particular if a positive integer D divides both `ABkl` and the numerator of R, its log is `o(X)`. The common-factor formulation allows R to be **a multiple**, not itself a divisor. The unconditional fixed-H result MIRROR §19 has different hypotheses and does not need (V).

### 4.1 Conventions for the proof

Argue along any alleged countersequence with a fixed positive proportional discrepancy. We use the small-base convention of RETURN §2, here with height scale X. Include p, H, T, the coefficients of P and any other fixed finite tuple of rational quantities of height `o(X)` in the base. Use the coordinates A,B and the x's on the total space. Pass to an irreducible locus over ℚ of least dimension supporting an infinite subsequence, so every proper closed subset contains only finitely many terms. Among all choices of further small parameters and subsequences minimize the **relative** transcendence degree of the total space over the base. This minimum exists and adjoining more small parameters cannot increase the relative transcendence degree on a further locus. Write L for the total function field and K for the relative algebraic closure of the parameter field in L, unrelated to the integer K of §1. Then any rational function on this locus whose values have height `o(X)` belongs to K: otherwise adjoining its values as a small coordinate would lower the minimum. The same holds on further infinite subsequences by density. Each element of K specializes to small rationals by the polynomial root height bound. In particular Δ remains nonsquare in K by (5); it is also nonsquare in L.

Use a smooth projective model W of the total space with a morphism to a smooth projective model of K. We may resolve further finitely many maps. The dense rational sequence ensures geometric integrality, and ample heights upstairs are `O(X)` by a rational inverse on an open; base ample heights are `o(X)`. In divisor inequalities we need only check horizontal prime divisors (over the generic point of the base): a vertical deficit can be dominated by a fixed effective divisor from the base by taking hypersurfaces containing its proper images with sufficient multiplicity. For a rational top form Ω on W and a reduced SNC boundary D with count `o(X)`, if `J=div Ω+D` is effective horizontally, (V) gives `h_J=o(X)`. In particular any effective divisor horizontally bounded by a fixed multiple of J has height `o(X)`. If the poles of a rational function are supported on J horizontally, this also makes its height `o(X)` by the two sections 1 and the function, clearing vertical poles. All these statements are on dense opens after omitting finitely many terms per fixed test.

### 4.2 Independence from small-radical axes

Choose y among the x's, maximal algebraically independent over K, say `y₁,…,y_b`. On the generic conic put

```
              Z=A−ρ B,             Z·(A−B/ρ)=T/p²,
```

now as functions after adjoining `√Δ` to the field. Thus the relative differential `ω=dlog Z/√Δ` descends over K: conjugation inverts Z up to a base factor. The conic is nonsingular and Z gives a multiplicative coordinate after this scalar extension. Its only zeros and poles are the two branches at infinity. We claim that the conic point is transcendental over `K(y)`.

Otherwise L is finite over `K(y)`. The case `b=0` is impossible by height. Take D to be the reduced inverse image of the axis boundaries (all the x's at zero and infinity) and the conic infinity (projective coordinate `[A:B:1]`), on a resolution making all the maps morphisms and D normal crossings. Do not include exceptional divisors not lying over the stated boundary. Its truncated count is `o(X)`: outside fixed bad primes by the given small radical, while the integral conic coordinates do not meet infinity. This remains true on the resolution by pullback. Wedge the independent `dlog y_i` with a nonzero rational top form from the base to give Ω. Then J as in §4.1 is horizontally effective since a logarithmic wedge has at worst a simple pole. Write

```
                           ω=Σ b_i dlog y_i
```

in relative differentials. At any horizontal prime with J-order zero, the `dlog y_i` form a basis of relative differentials there, logarithmic along D when on D: their determinant generates by the zero-order condition. The differential ω is likewise regular in this sheaf, since the divisor of Z is supported on the boundary on the generic fibre, as seen after the constant quadratic extension, finite étale on the smooth generic fibre where all these horizontal orders are tested. Hence each `b_i` has horizontal poles supported on J. By §4.1 all `b_i∈K`.

Over `K′=K(√Δ)` take the norm of Z from `L K′` to `K′(y)`. Its logarithmic derivative is

```
               dlog Norm Z = [L K′:K′(y)] √Δ Σ b_i dlog y_i.
```

At `y_i=0` the residue on the left is an integer. The coefficient on the right can be rational only for `b_i=0`. Thus `dlog Z=0` relatively, impossible: A and B would be algebraic over K by the norm equation and the two linear expressions, contrary to (5). This proves the claim without choosing a fixed Pell field for the integer sequence.

### 4.3 The common factor

Now Ω can be taken to be the wedge of `ω`, all the `dlog y_i` and the base top form. Use the same D as in §4.2, resolving also the map to the blowup of `ℙ¹×ℙ¹` at `(0,0)` given by `(f,R)`. Write E for the pullback of its exceptional divisor. When R is a nonzero base function the assertion is immediate by its small height, so assume otherwise. Again J is horizontally effective. We claim it contains E horizontally.

At a horizontal prime contributing to E, both f and R vanish. The conic point is finite there: as a function on its projective conic, f has a pole of order three at each infinity (none of `A,B,A+B` vanishes as a linear homogeneous coordinate there). At a zero of f, ω is regular and f is a local coordinate: each of the three lines cuts in two simple points, all distinct, by (2). Write `q=ord f≥1`. With local uniformizer π the pulled-back ω is, modulo base differentials, an integral multiple of `df` and hence a sum of a multiple of `π^{q−1} dπ` and a form divisible by `π^q`. A wedge of logarithmic forms contributes at worst one `dπ/π`. Thus on D the order of J is at least q.

Off D all the `dlog y_i` are regular. Their reduction in the differentials of the residue field over K is dependent, since R vanishes and is a nonzero element algebraic over `K(y)`. Indeed clearing denominators in a minimal polynomial gives a relation whose constant coefficient is a nonzero polynomial in y; the y are units here. Thus modulo π the wedge of the `dlog y_i` is a multiple of `dπ`, by the conormal sequence. Wedging with ω gives order at least q again. At either kind of prime this dominates `ord E=min(ord f,ord R)`. Therefore `h_E=o(X)`. The exceptional height is at least the log gcd in (7) up to `O(1)`: use the standard local distance to `(0,0)` with nonnegative terms `min(log⁺|1/f|_v,log⁺|1/R|_v)`. This proves (7).

## 5. The radical

Use just the small parameters and the conic in §4.1, omitting all x. On a smooth model over the base the generic fibre is the projective conic (A is not small). Include infinity and the zeros of f in the reduced boundary. The divisor of ω on the generic conic is minus the two points at infinity. Wedging with the base form shows that the horizontal log canonical divisor is the zero divisor of f. Its height is `3X+o(X)` by the three affine linear factors (or the cubic section in `[A:B:1]`, with no zeros at infinity). For precision resolve the map to `[A:B:1]` and take the pullback of the cubic section; it gives this same divisor up to vertical terms. The truncated count of the boundary is at most `log rad(f)+o(X)`, by the same pullback and integrality argument as above. The vertical terms contribute at most a base height up to a fixed factor. Apply (V) and let ε decrease to zero. This proves (6), the other inequality being immediate.

## 6. Consequences for actual pairs

Suppose (1) holds, `X→∞`, `log p=o(X)`. Then under (V)

```
                            X=o(M log p).                           (8)
```

Indeed if `M log p=O(X)` on a subsequence, take `x=p^M`. The marks give `k x²≡l mod hAB`, since `pkx≡−1` and `x≡−pl`. Multiply by G, use `lG=kF`, and cancel k (a unit modulo `hAB`). Hence `hAB|G x²−F`. This is a nonzero integer for large indices: `p∤F`. The common factor contradicts (7), since `log(AB)∼2X` and `log rad(x)=log p=o(X)`. This works without `k/l→1`, without (18) of CONTACT and without a fixed conic. It is not a bound for unmarked tuples.

In particular at fixed p even a proposed **partial** construction prescribing a factor of `ABkl` of positive log share via a divisor of a nonzero bounded sum of signed powers of p of log size `O(X)` per term cannot work under (V). This includes a cyclotomic factor `Φ_m(p^a)|ABkl` of positive log share when `am=O(X)`, by using `p^{am}−1`, even for unbounded index. This does not address factors obtained from arbitrarily high exponents. No use of (V), the square obstruction or the new height statements gives the missing supply at one prescribed prime.
