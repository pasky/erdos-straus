# Reflected pairs: individual simple primes via spectral jets, moving fields and direct descent

## §0

Result: For directionally close rows with a large shared part, the Beal dihedral comparison forces identical labels from simultaneous near-fullness of the shared and private parts, linking **two** constructions from `HINGE2.md` §§5–6 (separate supplies, §6 conditional on Dickson, no joint one). Without (V), the EMW spectral inequality would give ordinary specialization in GEOM's moving rational net for every `δ≥0.48`; in the regime of §3 it would put over 20% simple log mass on **each** large label and (when `k=l, pk≡−1 mod 4`) on **each** of the four sign columns separately. An actual equal-multiplier pair can be shortened across an odd prime factor of the delay under a split-cofactor bound, giving an ordinary solution at delay `2r` in the range of §2. Separately, even for escaping shapes and unequal multipliers, a large common factor with a bounded polynomial in rational numbers of small radical is excluded under (V). Thus the logarithmic label height is sublinear in the delay at fixed p, with **no** shape or multiplier matching in that size bound. A separate direct descent combines the three charge tests on the same pair of ordinary shifts, forcing simultaneous intervals without negative primes unless a lower charge exists. Its first cutoff is jointly sharp even in arbitrarily long prescribed strips, conditionally on Dickson.

Label: PROVED (elementary shortening, §3 relative to z111 `MIRROR.md`, and §7 relative to quadratic reciprocity and the five-slice theorem); CONDITIONAL on rational truncated Vojta (V) for §§4–6, on Dickson (also Dirichlet) for the infinite family in §8, on the unverified EMW spectral comparison and local rules for §§9–11 (also the elementary lift calculation of GEOM §2), on the unverified Beal dihedral comparison and local rules in §12; CERTIFIED (Python trial division, replay below) for §8's two rows.

Scope: Ordinary primes. No supply at the sufficient cutoff, no decision on ES. The conditional part concerns actual integer factors, not equidistribution. No priority claim.

Review: internal hostile Astra, `data/z112/xreview/REVIEW_DRIFT.md`, same model, cross-lab review owed.

Triage: BARRIER-SCOPED / METHOD-CX (reflection and candidate sources)

STATUS delta: none

Inputs and motivation: z110 `CONTACT.md` §§10–12 and z111 `MIRROR.md` §§7–10,19. We want an ordinary hit, not a local prescription at selected primes. CONTACT §11 uses deep **dyadic** phase to remove the negative sign. Here the odd-prime mechanism shortens **both** signs, even when the dyadic depth is fixed. For constructing new pairs, a problem with the previous log-height restrictions is that the Pell field can vary. We address that issue separately. Paper proofs; no coefficient uniformity in conjectural height inequalities required. One separate finite control in §8.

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

## 7. Direct descent: taking both residues on both shifts

Here we return to p itself. This is separate from the height statements. It follows up the direct minimum proposed in MIRROR §18 by coupling that determinant to `notes/z93/CRITICAL.md` §§6–7 and the inverse-pair height of `notes/z98/INDEX.md` §1. It is important to lower all three thresholds together, rather than charge a result on one shift to a different integer.

Let `p≡1 (8)` be prime, χ the quadratic character modulo p and Q its least positive nonresidue. For `1≤t<p`, take **both** integers

```
                           N=p+t, pt+1.
```

Call N marked if it has a negative divisor, i.e. `q>0`, `q|N`, `χ(q)=−1`. This is equivalent to having a negative prime factor. Test the following three positive charges for every negative divisor (including composites), brackets meaning least **positive** residue:

```
                 [−q]_t,          [−1/q]_t,          t/(t,q+1).      (9)
```

All charges at t=1 are one. Write B for their global minimum. It exists and `B<Q`, since `Q|p+t` at `t=[−p]_Q<Q`. In particular it is defined by a supply independent of any ES witness. In the determinant construction of MIRROR §18, at `r=[−p]_q>1`, `s=[−1/p]_q`, we have `D=(rs−1)/q=[−1/q]_r` since `D<r`; also `D=[−1/q]_s` if `s>1`. For the last charge, if `q w=pt+1` and `q,w<p`, it is exactly the height of that inverse pair in INDEX. The present test does not require either size bound. The proof of CRITICAL §6 also gives its charge at most `[−q]_t` for marked `p+t` when the latter residue is below Q.

**Payment.** `B=1` implies ordinary ES at p. Indeed any charge one gives `q≡−1 mod t`. At `p+t=q w`, with `q=t a−1`, we have `p=t a w−t−w`, and `χ(aw−1)=χ(q)` since `(ta−1)(aw−1)=ap+1`. At `pt+1=q w` we have `w=t b−1` as well, hence `p=t a b−a−b`. These are negative length-three words in `DEDEKIND_ES.md` §4, with letter one allowed by its boundary argument. Explicitly for `p=T R G−R−G` and `χ(TR−1)=χ(TG−1)=−1`, if T=1 then `TR−1|p+1`; if R=1 then `TR−1|p+1` by `p+1=(T−1)G`, and similarly for G. A negative divisor of `p+1` gives the length-two boundary.

**Theorem.** Assume `B≥2` (or use any trial lower bound `2≤B<Q` valid in (9)). On either row, a mark below `2B` in the index t requires

* `t=B+j` odd, `0<j<B`;
* with S the entire part of N supported on primes strictly below `min(Q,t/j)`, for **every** negative divisor q of `N/S` there are positive integers c,b and odd `n≥1` with

```
       c=[q]_t,      b=[1/(S q)]_t,     c,b ≤ j/S,
       S c b = 1+n t,                 j² ≥ S(1+n t).              (10)
```

If `t≡3 mod 4`, n cannot be square. In particular S includes the entire 2-part, so a mark requires `j²≥2(1+t)` when `t≡1 mod 4` and `j²≥4(1+3t)` when `t≡3 mod 4`. The two strips are simultaneous at **each** p; the conclusion concerns absence of negative primes, not just absence of one orientation of an ES solution.

**Proof.** No mark with `t≤B` is possible by the first charge. If t is even then N odd and the third charge at most `t/2`, ruling this case out. Otherwise a mark supplies a negative prime outside S, and S is even. For each q as in (10), multiply by the primes of S one at a time, keeping a negative divisor of N. The first two charges require the ordinary residue and the inverse residue of every intermediate divisor to be at most j. The forward residue cannot wrap under any multiplication since every prime used is `<t/j`. In reverse order the same holds for the inverse residue. This proves `S c,S b≤j`. Now `S c b≡1 mod t` and S is even, giving all of (10).

For `t≡3 mod 4` the chosen q is odd. On **both** rows, `χ(q)=(p/q)=(−t/q)=(q/t)=(c/t)` by quadratic reciprocity, using Jacobi symbols. If n were square, every odd prime ℓ of c would have `(ℓ/t)=(−t/ℓ)=(n/ℓ)=1` by (10). At `t≡7 mod 8` the factor 2 also has positive symbol. At `t≡3 mod 8`, `1+n t≡4 mod 8` while `4|S`, leaving c odd. This contradicts `χ(q)=−1`. ∎

**Constructive use.** Given a trial B, any violation gives a strictly lower charge at that very integer: for a violation at a specific q use that negative **divisor** and its successive multiples through S, stopping on failure of the three tests. For a violation of the uniform numerical strip, any negative prime works to start this procedure (for even t use the third test immediately; for `t≤B` use the first). No divisibility by a fictitious cofactor is required. In contrast with the one-direction bound `S≤j` near a factorial threshold in CRITICAL, here even `S=2` requires a gap of order `√t`, and the third test rules out even indices all the way to `2B`. This compares *different minima*, not a strengthening at an unchanged value of CRITICAL's minimum.

**Gap and screens.** A strictly lower charge need not be the index of a new marked integer. In particular unmarked neighbouring rows are possible: see `notes/z92/COVER.md` §1 at 908041. It is not known here that an unpaid minimum can be taken from MIRROR's determinant, and this result has not resolved even its remaining `D=2` transfer in §18. F1 uses nontrivial χ, F2 uses the five-slice payment for four only, F3–4 as in §0 with no assertion of a restricted hit. These are deterministic implications at the given prime, not an estimate by averaging shifts.

## 8. Simultaneous equality and isolation

**Finite check.** At the hard prime `p=31398620306089≡169 mod 840`, the two integers at `t=49` are

```
              p+49=2·103·152420486923,
             49p+1=2·691·1113265119391.
```

The four odd factors are negative primes congruent to 103 modulo 196. Hence each negative divisor in either row is 5 or 10 modulo 49, two mutual inverses, with `gcd(q+1,49)=1`. For the **local** minimum over these two rows, `B=39<Q=41`, `j=10`, `S=2` and `j²=2(t+1)` exactly. The argument giving (10) is local at t when the three lower bounds there hold. This is not a value of the global minimum. Exact replay:

```
ulimit -v 410000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
p=31398620306089
U=[103,152420486923,691,1113265119391]
assert p+49==2*U[0]*U[1] and 49*p+1==2*U[2]*U[3]
for x in [p]+U:
    assert x>1 and all(x%k for k in range(2,isqrt(x)+1))
assert p%840==169 and next(q for q in range(2,104) if pow(q,(p-1)//2,p)==p-1)==41
assert all(pow(q,(p-1)//2,p)==p-1 and q%196==103 for q in U)
PY
```

**Sharpness theorem (conditional on Dickson for linear polynomials).** Fix any `d≥5`, `d≡5 mod 12`, take `t=2d²−1`, and let `L≥t` be **any** integer. There are arbitrarily large hard primes p with `Q>L` such that:

1. Both integers at t are marked, with the three charges there all at least `B=t−2d`, and the minimum over them is B. Thus `t<2B`, `S=2` and `j²=2(t+1)`.
2. At every other index `1≤x≤L` **both** integers are unmarked.

One may also require ordinary ES by a separate later hit. Thus a change of index to another marked row in the descent cannot be supplied just by a bound, however large, in terms of this first marked index. Compare the different pressure test in COVER §2.

**Proof.** Choose distinct fixed primes `u,v>max(2L+3,Lt+1)` by Dirichlet, both congruent to d modulo t and to `−d` modulo 4. We shall impose

```
 p≡1 mod t,       p≡1 mod 8,          u|p+t,            v|pt+1,
 W=(p+t)/(2u) prime,                   Z=(pt+1)/(2v) prime.
```

At each odd prime ℓ through `2L+3`, in addition to the stated restrictions, require p to be a nonzero square modulo ℓ with `p+t,pt+1` units there. This is possible: at primes of t both are units at p=1; at 3 we have `t≡1` and p=1 works; at `ℓ≥7` at most two of at least three squares are removed. At 5 the two excluded classes could remove both squares only if `t` and `1/t` were distinct squares modulo 5, impossible. These choices give `Q>2L+3` by reciprocity and the hard residue condition modulo 840. For the later hit, a fixed small shift would interfere with item 2. Instead choose an integer `H>L`, then by Dirichlet a prime `f≡−1 mod 4H` with `f>max(u,v,HL+1)` and require `p≡−H mod f`. This gives `p=4H m w−H−w` with `m=(f+1)/(4H), w=(p+H)/f`; it supplies an ordinary solution, and no integer on the strip vanishes mod f.

For each of the other rows `p+x, px+1`, `x≠t`, remove the entire part supported through `2L+3`, after pinning the valuations by taking sufficiently deep congruences at those primes. This is possible: choose any positive integer representative of the simultaneous small-prime conditions and preserve one extra digit beyond all its valuations in these rows. W and Z need no such removal: both odd since `t≡1 mod 8`, both units at the specified odd small primes. By CRT take p on the resulting progression including u,v,f, using exponent one there. Ask for simultaneous primality of p, W, Z and every remaining cofactor after removal. These are positive-slope integral affine polynomials; suppress the duplicate at x=1. They have distinct roots as functions of p. They are locally admissible:

* Through `2L+3` all values are units. At f all are units too. At u the other rows are units since `x−t` and `1−xt` do not vanish there, and `pt+1` is a unit. Only W has one forbidden class in the progression variable since u occurs once in the modulus. Likewise at v only Z excludes a class.
* At every other prime there are fewer linear forms than residue classes and each leading coefficient is a unit.

Dickson now gives arbitrarily large p; ensure the new primes exceed all fixed parameters. For `x≠t`, each removed prime is positive in χ and both entire rows have positive sign, since `x<Q`. Thus the single remaining prime in each is positive too. At t, `W,Z≡d mod t` by `2d²≡1` and both are `−d mod 4` by `t≡1 mod 8`. For each of the four primes q at this pair of rows, reciprocity gives

```
    χ(q)=(−t/q)=(−1/q)(d/t)=(−1/q)(t/d)=(−1/q)(−1/d)=−1.
```

Consequently the negative divisors have residues d and `2d` modulo t. These are inverses, and `d+1,2d+1` are both coprime to `2d²−1` by substitution (for the second use twice the latter polynomial). Since `B=t−2d` this proves both assertions.

**Scope.** The finite control needs no conjecture. The infinite construction isolates the equality in (10), not a globally minimal positive gap on a prime failing ES. It gives no upper bound for p in terms of L. F1–4 as in §7; an actual ordinary hit can be placed deliberately outside the two strips.

## 9. A moving quadratic target in the spectral comparison

We now use the actual first-order local gains underlying the family-385 results. This part is independent of (V), Dickson and the direct-minimum argument. Write E: for lines of the **unverified** public Erdős–Mollin–Walsh (EMW) manuscript at `openai/math` pin `d8a83e95f2784780115951f4e26343f0de305676`, TeX blob `0c61c5d1d951daec7e452352a0f42b4109a1d6a0`, as in `notes/z108/FAMILY.md` §1. We assume its `A:spectral` (E:1396), `A:wedge`, `A:frame`, `A:optimal` (E:13222–13464), and the underlying local lift rules `L:prism`, `A:transfer` (E:925–957,13465–13540). Also use standard local fields including the different bound. No assumption of the manuscript's progression theorem for nonrational centres: it is **not** stated that way.

### 9.1 Statement

For an integer n write `P(n)=∏_{ℓ∥n} ℓ` (simple primes only), `sf(n)` for the positive squarefree part of `|n|`. Take

```
 b=1+√(5/8),  I=[3/(8b),b],  R=8b/3−1/b,  s*=2/√3,
 J_m=2s*√(1−m^{−2})−2/b   (2≤m≤∞),   Y=J₂=2−2/b.
```

**Spectral bound (conditional as above).** Let U,V be coprime nonzero integers with `|U/V|→∞`, `Z=½ log |U|`. Put

```
    log rad(V) + log sf(U) + log sf(U−V) = o(Z).                     (11)
```

Here rad also ignores sign. For `m_ℓ=½ v_ℓ(U)` (possibly half-integral), one has

```
                 Σ_{m_ℓ≥2} m_ℓ J_{m_ℓ} log ℓ ≤ (R/6) Z + o(Z).     (12)
```

In particular consider moving integers n, W and nonzero integer coefficients a,b₀,c with

```
     a n²+b₀=c W²,     n→∞,    log |a b₀ c|=o(log n).
```

Then, with `j=v_ℓ(n)` in the summation,

```
      Σ_{j≥2} j J_j log ℓ ≤ (R/6+o(1)) log n,
      log P(n) ≥ (1−R/(6Y)−o(1)) log n,       1−R/(6Y) = (5−√10)/9 > 0.204.     (13)
```

Indeed reduce `U/V=−a n²/b₀`. Cancellation changes the logarithm of the numerator by at most `log |b₀|`; the squarefree parts in (11) are supported on `a b₀ c`. We have `Z∼log n` and the weighted sum changes by `o(log n)` since `Σ|m_ℓ−j| log ℓ=o(log n)` and `m J_m` has bounded derivative above 2 (crossings of 2 on the half-integer grid also cost a bounded multiple of the change in m). Use `J_j≥Y` for the second inequality. One can even allow `log |b₀ c|` to be large if `|a n²/b₀|→∞`, `log |a|+log gcd(n²,|b₀|)+log rad(b₀ c)=o(log n)`. The same verification works.

### 9.2 The point and its height

Choose `x²=U/V`, `η²=1−x²` and

```
           z⁶=ix+η,       z⁶−z^{−6}=2ix.
```

Use the EMW split lines `L(t)=(t,1)P₀` with rows of `P₀` equal to `(1,ζ)` and `(1,ζ^{-1})`, `ζ=exp(πi/6)`, over `F=ℚ(√3)` as base. Take the Galois closure E of `F(i,x,η,z)` over ℚ; it is totally imaginary and of bounded degree, since all generating degrees are bounded. The point is `[L(z)]`. In using E:13222ff, conjugate directions may be repeated. We require neither the special field degree in E:`A:descent` nor full rotation of the conjugate set.

At every archimedean embedding the split ratio has modulus `M` or `1/M` with `log M=(log |x|+O(1))/6→∞`. Indeed for x real of large absolute value the two sizes of `ix+η` are `|x|+√(x²−1)` and its reciprocal; for x purely imaginary use `|x|+√(1+|x|²)` and its reciprocal. A direction defined over F would have split ratio of modulus 1 at each embedding. Hence there are at least two directions conjugate over F and rank two for any representative.

The split height is

```
      h_sp = Z/12 + O(1).                                           (14)
```

Subtract half `log|z|_v` at each place by the product formula. At infinity this leaves `½ log M+O(1)` by the split Euclidean norm. At finite places the matrix has unit determinant up to sign and a root of unity, so the sup-norm calculation leaves `½ |log|z|_v|`. As `6|v_ℓ(z)|=max(0,−v_ℓ(2x))` for the normalized extension of prime exponents, the finite sum is `(log|V|)/24+O(1)`. This gives (14) even when V is large in height, and controls each flag concentration by `h_sp+½ log 2` in units of contact by the wedge lemma. The twelve target directions `[L(t)]`, `t¹²=1`, are over F by conjugation and have primitive flag bases as in E:13080–13109,13222–13238.

### 9.3 Local gains, including bad prime powers

Write `v` for a finite place over ℓ; use valuations normalized by `v(ℓ)=1`, multiplying by `log ℓ` for EMW's `c_v,d_v`. Local weights in global sums are `n_v=[E_v:ℚ_ℓ]/[E:ℚ]`. A prime is bad if it divides `6 V sf(U) sf(U−V)`; by (11) their logs sum to `o(Z)`. **Their powers may still carry a positive share of Z.**

At good primes E is unramified: `x,η` lie in unramified extensions by parity of the valuations, `ix+η` is a unit since `η−ix` is integral and their product is 1, and sixth roots of units are unramified. The same holds for all conjugates. At `m=m_ℓ≥2`, (E:13063ff)

```
                     ∏_{t¹²=1}(z−t)=2ixz⁶
```

gives a unique t with valuation m for `z−t`. Use that flag. In the local description `λ=r(α_v+s β_v)` the coordinate s has this same valuation: use the determinant with the primitive row `α_v`, the finite unimodularity of `P₀` and a unit coefficient along `α_v` after local normalization of the point. Thus take `(c_v,d_v)=(m,m−1)log ℓ` by `A:transfer`. At all inactive good places take both zero, using a standard basis in an order giving integral s, whose first-order coefficient is integral by defect zero.

At **any** place an integral s has first-order coefficient in `A:jet` with valuation at least `v(s)−C` for a single absolute constant C. In fact apply the map of `L:prism` from the completion `F₀` to `E_v` to the bracket expansion. Over `E_v` the canonical lift of s is scalar in its integral ring when s is integral. With local uniformizer `π′`, Gauss valuation of its difference from the bracket is at least `v(s)`; division by `ξ_{E_v}` loses `v(π′)` (as in `A:transfer`). On comparing the coefficients the factor multiplying the original one has valuation that of the relative different by `L:different`. Thus `C` may dominate `v(π′)+v(𝔇_{E_v/F₀})`, bounded in bounded degree by the usual local different bound `v(𝔇_{E_v/ℚ_ℓ})≤1+v_ℓ(e_v)` for absolute ramification index `e_v`. This works for every embedding over the place, using compatible brackets as in `L:prism`.

At a bad prime with high m, z is still a unit, and a nearest t in the twelve targets has `v(z−t)≥m−2`. For each other `t′` one has `v(z−t′)≤v(t−t′)`; the latter sum to `v(12)` by differentiation. Choose `C′≥max(C,2)`. For `m≥3C′` take contact `c_v=(m−2)log ℓ` and `d_v=(m−2−C′)log ℓ`, using the corresponding flag as before. On all remaining bad places take `c_v=0`, `d_v=−C′ log ℓ`, with an integral coordinate as at inactive good places.

### 9.4 Stability and summation

On the active places choose `w_v=s*√(q(2−q)) c_v`, `q=d_v/c_v∈[1/2,1]`, zero elsewhere. The score `Ψ_v−w_v log 2` of `A:optimal` is `m J_m log ℓ` on good active places. On bad active places it is

```
           (m−2) J_{(m−2)/C′} log ℓ = (m J_m + O(1)) log ℓ,
```

by the explicit formula for J. On bad inactive places the loss is `R C′ log ℓ` and any omitted `m J_m` is bounded. Thus the sum of scores with local weights equals the left side of (12) up to `o(Z)`.

If (12) failed by a positive share along a subsequence, the total weighted contact `Σ n_v c_v` would be at least `(R/(6J_∞)−o(1)) Z > 0.58 Z`. As `c_v≤w_v≤s* c_v`, `A:wedge` and (14) then give a stability margin of at least `0.29 Z−s*(Z/12+O(1))>R/2`. This verifies `A:data` for **every** integral representative; the coordinates and weights are independent of its scale. Apply `A:spectral` and `A:frame` with `ε=2/M` and any fixed permitted Θ. The base discriminant and interval are fixed, `log [E:F]=O(1)` and `Σ n_v w_v=O(Z)`. The upper score bound in E:`A:index` is therefore `2R h_sp+o(Z)=(R/6) Z+o(Z)`, a contradiction. This proves (12) under the specified inputs.

## 10. Individual prime mass in the two marks

**Corollary (conditional only as in §9, also using §3).** For the admissible tuples in §3, (13) applies **separately** to each of

```
                       A, B, A+B, |A−B|, k, l.                    (15)
```

Indeed with C₀=`H−2p²` one has

```
     Δ A²+4p²T = (2p²B−C₀ A)²,
     (H−4p²)(A+B)²+4T = H(A−B)².
```

Use the first also with A,B exchanged, and the second in both directions. The difference has log size `X+o(X)` by that identity and (5). For k,l substitute `A+B=F k=G l` in the same equation.

Now assume `k=l`. Form the four columns as in §2, here **without** its cutoff, taking `pk≡−1 mod 4` (true on actual pairs with M even). Then all of

```
                         a, b, a′, b′                              (16)
```

have log size `X/2+o(X)` and **each** satisfies (13). To see this use the sign algebra of CONTACT §11.2, MIRROR §18. There are integers d,s with

```
      F u a′=p b+d a,    F u b′=p a−s b,    d s=e u F²−p²>0,
      p=e d a²−u s a′²=u d b′²−e s b².                           (17)
```

For instance reduce `p(aa′+bb′)=F(eab+u a′b′)` modulo a,b and cancel to get the first two equations; multiply the differences to get the third. For the last line substitute the differences and use `u a′b′−e ab=1`. Swap the two labels so d,s are positive. As `H=4eu F²`, all coefficients in (17) are of log size `o(X)`. In each pair of squares the two logs are `X+o(X)`: their product is the label squared and their weighted difference is p. This proves the size assertion and (13) applies again.

For actual equal-multiplier pairs with even M, every odd prime in the first two columns of (16) has

```
 v₂(ord_ℓ(p)) = v₂(M)+1,
```

and in the last two it has `v₂(ord_ℓ(p))≤v₂(M)`, by (1) with the two signs of pk. All four columns are pairwise coprime. Thus the large simple-prime parts are **private** to their respective columns, not just simple factors somewhere in `k(kp−1)(kp+1)`. In each column their product exceeds `exp(0.102 X)` eventually, even after deleting the primes of any prescribed integer of log size `o(X)`. This includes the primes of 2 and of the conic parameters. In particular these are primes at which the full sign mark, not merely a local test, is necessary; no assertion of simple order in `p^{2M}−1` is intended.

**What this tests.** In a proposed construction one cannot supply any one column entirely from high powers, or even gather the required simple mass repeatedly from a common small pool. A progression theorem on the rational centre pk would give only a joint condition, and in the two square identities at the start of §10 the centre needed for the individual assertion would typically not be rational. This is the reason for the transfer through `A:spectral` rather than the printed progression corollary. The spectral hypothesis differs from (V), which in §5 gives a stronger radical statement for its f. Neither hypothesis supplies the missing prime factors in the required classes or proves ES. F1–4: the spectral assertion itself has no nonsquare-base test and so cannot certify a solution; it is necessary also on the indicated admissible tuples without either mark. In particular (15)–(17) do not turn favourable signatures at numerator eight into solutions at its failures.

## 11. An ordinary specialization test without (V) or an abc hypothesis

Apply the same twelve flags to the **nonzero lag** of `notes/z108/GEOM.md` §6. The centre of the comparison is now the term carrying the power of p, and we have to charge the other two terms. In particular we cannot assume (11) for this use.

**Theorem (conditional on the §9 manuscript inputs, relative to GEOM §2).** Fix `p≥5` prime and `h=4 or 8`. On the surface

```
              u_i ∈ ℤ[1/p] positive,    t_i=1/u_i,    Σ t_i=h,
```

take `P=p^j→∞` with both 0 and j among the valuations of the shares t, no other valuation, and the sum of those of valuation j of **exact** valuation j. Require `max u_i≤P^{1+o(1)}`. Let `L→∞` with `lcm(1,…,hL)|j−1`. Suppose up to permutation one has

```
       max_i |t_i−q_i| ≤ P^{−δ},  q=(ha/(a+b),hb/(a+b),0),
       1≤a,b≤L coprime,       δ≥0.48.                              (18)
```

Then eventually all these rows are elementary lifts from ordinary solutions at p. Existence of infinitely many such rows at `δ=0.48` is equivalent to `E(h,p)`. The reverse transfer also holds at any fixed positive rational target ratio `a:b` with just `j→1` profinitely. The corresponding converse gives **some** fixed ratio, not a prescribed one, and again uses `δ=0.48`. No claim about fixed irrational ratios.

The elementary spacing argument in GEOM needs `δ>1/2`; its abc argument reaches `δ>1/3` and its (V) argument goes below that. The point here is obtaining an implication below the spacing cutoff from the family-385 comparison alone **without any fullness assumption on the lag triple**. The supply direction remains entirely open without knowing an ordinary solution.

**Proof.** Reduce δ to 0.48. We have `L=P^{o(1)}` (already `hL≤j−1` suffices). Use GEOM §2, including its noncancellation proof for the forward lifts. A one-pole row specializes by integer spacing of the second reciprocal, and a two-pole row specializes once the reduced ratio of the first two shares equals `a:b`. Indeed in the latter case the chart at P has `hab|kP+1`, `k|a+b`, and `p∤ab`. The order of p modulo `hab=lcm(ha,hb)` divides `j−1` eventually by the stated phase, giving `hab|kp+1`. The elementary lifts of each ordinary solution have error `Θ(P^{-1})` and eventually meet (18), proving the converse (e.g. use `j=1+(hL)!`).

Suppose a two-pole row with unequal ratios persists along a sequence. Write `a′:b′` for the actual reduced ratio. As in GEOM §§2,6 we have `h e a′b′=1+kP`, with positive integers e,k, `k=P^{o(1)}` by the height ceiling. Put `H₀=h/4`, `I₊=ab′+ba′`, `I₋=ab′−ba′≠0`. Then

```
     S=H₀ e I₊²=R₀+C,    R₀=ab kP,      C=ab+H₀ e I₋².
```

The ratio `|I₋|/I₊` is at most `P^{−δ+o(1)}` using (18), since the two nonzero target coordinates are `≫1/L`. Thus `S=P^{1+o(1)}`, `C,e≤P^{γ+o(1)}`, `γ=1−2δ=0.04`. In particular e is small by **nonzero** lag. Take `G=gcd(R₀,C)`, `U=R₀/G`, `V=−C/G` in §9, and pass to `log G/log P→g∈[0,γ]`. We have

```
  2Z = (1−g+o(1))log P,      |U/V|→∞,    log rad(U G)=o(log P),
  log rad(V) ≤ (γ−g+o(1))log P,      log sf(U−V) ≤ (γ+o(1))log P.
```

The last inequality uses `U−V=S/G`, whose odd exponents are supported on `H₀ e G`.

Activate **only** the places above the fixed p. There `m_p=½ v_p(U)` satisfies `m_p log p=Z+o(log P)` since the other primes of U occur only in `ab k`. Use the high-m bad-place rule of §9.3 even if p was good. The score is `J_∞ Z+o(log P)`, the total contact `Z+o(log P)`. Thus stability holds and the frame gives total score at most `(R/6)Z+o(log P)` exactly as before. The inactive primes over `6U` cost `o(log P)` by the bounded different. For the other inactive primes we need the following more precise losses, in units of `log ℓ`:

* For an integral s the first coefficient is bounded below by **minus the different valuation**, with no extra uniformizer charge. Indeed over the completion `E_v` the scalar and bracket are integral lifts with the same θ, so their difference is divisible by `ξ_{E_v}` integrally by `L:prism`. Transfer back as in §9.3. We can therefore take inactive `d_v` equal to minus that valuation; the score loss is at most R times it.
* At `ℓ>3` dividing V the absolute ramification index is at most 12 and tame. In fact over the maximal unramified extension the two square roots x and η need at most a single quadratic extension (all units are squares there); adjoining a sixth root costs at most six more. This contains all conjugates, since conjugation changes `ix+η` to one of `±(ix+η)^{±1}` and the twelfth roots of unity are already unramified. Thus the loss is at most `11R/12`.
* Away from `6UV` the only possible ramification is in the square root η at primes dividing `sf(U−V)`, and its index is two there: the other square root and the sixth roots of units are unramified over the successive fields. Thus the loss is at most `R/2` there, zero elsewhere.

Summing gives

```
   (J_∞/2−R/12)(1−g) ≤ R(11(γ−g)/12 + γ/2).
```

This is impossible. The right minus left decreases with g and at zero requires `γ≥(6J_∞/R−1)/17>0.04` by §9.1. This eliminates the lag and proves the test.

**Limits.** The proof charges the full bad-prime support, not just primes of order three. The two-pole lag exclusion itself needs no order condition; the passage back to p does. Wrong phases and uncontrolled targets are real obstructions even at `8/131,8/241` (GEOM §5). F1: the sector and phase are essential, j eventually odd. F2: no asserted supply in (18), in particular not at the numerator-eight failures. F3–4: prime base and unrestricted output, no composite or slice conclusion.

## 12. Can the two reflected constructions be combined?

Here use B: for the Beal manuscript at the same pin as §9, TeX blob `45b9668f2eb9f6341586a3dc16d1b65d7ddaf8f5`. Assume its **dihedral** comparison `eq:master` (B:1274–1310), pivot and rate estimates in B:1815–2250,2555ff and the local lift rules cited in §9, not (V), Dickson or an abc conjecture. This is a different transfer from §11. Simple primes in the **unmeasured gap** can be arbitrary, but their cost has to come out of the determinant. The statements are conditional on the specified unverified inputs.

### 12.1 A common sum up to small factors

Consider two primitive labelled pairs

```
    A=U a, B=V b, C=U c, D=V d,   U=gcd(A,C), V=gcd(B,D),
    gcd(A,B)=gcd(C,D)=1,          F/G=(A+B)/(C+D) in lowest terms.
```

All entries are positive integers; the labels are **not** assumed equal, even in prime support. Say an integer is essentially r-full at scale X if the sum of `v_ℓ log ℓ` over its prime orders `1≤v_ℓ<r` is `o(X)`.

**Coincidence theorem.** Along a sequence with `X=log max(A,B,C,D)→∞`, assume

1. `A/B,C/D` stay in a compact subinterval of `(0,∞)` and their difference tends to zero, at **any** rate;
2. `log(FG)=o(X)` and `log(UV)≥(0.99−o(1))X`;
3. the two anchors U,V are essentially 3-full and a,b,c,d are essentially 4-full at scale X.

Then eventually `A=C, B=D`.

**Application.** For `p≡1 (8)` prime, `h=4 or 8`, take actual pairs as in `HINGE2.md` (6), i.e. `k|A+B,C+D`, both sums and all labels and k prime to p, and at one even M

```
                 hAB | 1+k p^{M+1},      hCD | p^{M−1}+k.          (19)
```

If `2^{v₂(M)}→∞` and condition 1 holds, requiring 2–3 only along subsequences with `X→∞` suffices for `E(h,p)`. Indeed bounded primitive labels become identical too by condition 1. Apply CONTACT §11 with identical multipliers and bounded shape, obtaining a solution at p. Conversely any ordinary solution supplies the analogous test **allowing the opposite orientation** as well, by CONTACT §11 with bounded labels (the orientation in (19) is the lift from a Type I solution). The coincidence theorem itself is independent of orientation.

In fact if we insist on (19), infinite escape of the labels under 1–3 is excluded under the joint inputs of §§9,12. After coincidence, (1) holds and `A,B` are the anchors. At fixed p and bounded shape, we are in §3. The lower bound (13) for each of A and B in §10 contradicts 3-fullness up to `o(X)`. Thus in this version the hypotheses force **ordinary size**, not just a successful extraction at some other point of a conic.

### 12.2 Proof

Write `L=gcd(A+B,C+D)`. Then `log L=X+o(X)` and all four labels have this same logarithmic size. There is an **integer** n such that

```
       G a−F c=V n,      F d−G b=U n,       ad−bc=L n.              (20)
```

Indeed `U(G a−F c)=V(F d−G b)` and `gcd(U,V)=1`. Multiply the first identity by d, the second by c and use `C+D=G L` to obtain the third. Suppose `n≠0` infinitely often. Since `ad,bc≤exp(2X)/(UV)`, we have `log |n|≤(0.01+o(1))X`. Exchanging left and right labels in **both** rows, we may suppose `V≥U`. Thus `log V≥(0.495−o(1))X`.

Set `w=gcd(G a,F c)`, which divides FG by `(a,c)=1`. Form the primitive sum

```
      T₀=T₁+T₂,         T₀=V n/w,   T₁=G a/w,   T₂=−F c/w.
```

Here `|T₁/T₂|→1` by condition 1, using the shares `A/(A+B), C/(C+D)`. Thus `|T₀|` is smallest and `Y₀=log max |T_i|≥(0.495−o(1))X`, with both measured terms of log size `Y₀+o(1)`. Orders 1–3 in either measured term have total log mass `o(X)`: outside primes of FG use condition 3, inside use at most `3 log rad(FG)`. Likewise primes with orders 1 or 2 in `T₀` outside n have log sum `o(X)` by 3-fullness up to small errors and `w|FG`.

For clarity the estimate needed on the dihedral cover is

```
     (.12199+.05112)Y₀ ≤ Y₀/6 + (10/39) log rad(n) + o(X).           (21)
```

Use the six marks at `r²=−T₁/T₂`, cube coordinate `Z³=(1+r)/(1−r)`, with B's D-profile of two layers on `[1,2)` and one on `[2,5)`. The real remainder in `eq:master` is bounded above by monotonicity (B:1056ff). Here is the full log-order accounting for this use; in particular this is **not** an application of the printed 3-full-triple theorem to a triple with exceptional primes.

* At `ℓ>3`, a measured term of order `m≥4` gives mean gain at least `.12199m` for `T₁`, `.05112m` for `T₂`, by B:`lem:F4good` and `T_j/2>G_j(4)` there. Orders 1–3 cost at most an absolute constant per log prime, by the zero-weight rule and the tame bound in B:1980–2090, or `GAIN2.md` §2 for the low orders. A prime of no term costs zero.
* For `T₀` at `ℓ>3`, order `m≥3` has nonnegative gain. At `m=1,2`, either Z or its reciprocal has valuation `m/3`. Its derivative bound is `m/3−1` (B:1516ff), preserved in an integral chart by the unit determinant at these primes. Thus zero weight gives gain at least `−(5/13)(1−m/3)≥−10/39`, counting the two-layer slots only (B:`lem:F4off`; also `GAIN2.md` §2). This is where the price of an unrestricted n comes from.
* At 2,3 positive orders at least three, and the all-unit case at 3, have the same required lower bounds up to `O(1)` **including** the finite height correction by B:`lem:Dtwo,lem:Dthree`. For order one or two the required rates are bounded. Even for a placement not tabulated there, take zero weight and an integral coordinate (choose a unit coordinate after local normalization). The first coefficient is bounded below by minus the different valuation by the integral argument of §11 over the local base `ℚ_ℓ`. This is `O(1)` in absolute cost: the fields of the marks have bounded degree. B:`lem:F4off` gives bounded loss, and the finite height saving is nonnegative. This handles low orders of the unmeasured term too.

This proves (21). But `(.17311−1/6)·.495 > (10/39)·.01`. Contradiction. Thus n vanishes eventually, and the determinant and primitivity give identical labelled pairs.

### 12.3 What the two supplies miss

In HINGE2 (commit `01c10424e8627ce4bb5a6fc5a08589fb4fde4218`) §5 the matching of high powers can include a common part of high minimum valuation at every prime, but the ratio F/G of the two sums is not controlled in height and the multiplier can be chosen after the anchors. In §6 **conditional on Dickson for eight affine forms**, the determinant attains the first nonzero value, with equal sums and on the log scale a large overlap. The private factors there are deliberately **not** powerful. Demanding the combined properties would cross (21). Neither construction supplies those properties together. F1: (20) alone has no negative character, (19) is still required. F2: at 241 the two separate constructions can coexist as different tests **subject to Dickson for the second**; no joint test for eight follows. F3–4 as in §11. No pointwise construction is asserted.
