# ORBIT — moving the two tapes of a fold at once

## §0

Result: Within (3), with rational tilt A/B fixed by the cut, a common rescaling gives integral tapes iff two **squared** gcds absorb A and B. When an earlier cut on a shortest approach to a negative cell passes (2) with odd `c<r_M`, the output costs strictly less than `r_M`; examples at 3361 and 21841. A whole row has identical mixed-ending spectra. **R2:** on prescribed shortest approaches of cost three at hard primes `p≡1 mod 840`, the exact least redistribution scalar for a one-turn fold can be arbitrarily large, and is `≥p^δ` for an absolute `δ>0` along a sequence (rel. Linnik).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§6,8,10, [MINWIND](../z115/MINWIND.md) §5, [SPLICE](../z120/SPLICE.md) §1 and [THREE](../z122/THREE.md) §8 for the directed graph, positive return test, winding and fixed-cell interpretation; [SWITCH](../z121/SWITCH.md) §1 for the §2 no-wrap remark. Examples by elementary arithmetic (the 3361 minimum additionally relative to the `II₁` miss in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12). R2 §5 additionally rel. Dirichlet; the power clause rel. Linnik.

Scope: A transformation with an explicit input test, **not** a supply of successful cuts at a prescribed prime. No lower bound on ES, Type II or `II₁`. No claim that a tilted midpoint lies in the cutting cell, or that rescaling preserves that cell. Distinct from a backwards loan.

Review: cross-model [Opus 5.5 §§0–4](../../data/z123/xreview/REVIEW_ORBIT_OPUS.md) at `25fbbaa4d`, ACCEPT-WITH-FIXES on `740339b2a`; report §6 items 1–12 addressed at `c95397857`. Hand audit of §§1–4, author replay and independent arithmetic checks including 6376 ordered Type II tuples at primes `p≡1 (4)` below 3000 and exhaustive literal prefix-cut scans of both §3 pairs. Upstream geometry and GEOM_LATTICE not re-audited; independent Type II enumeration at 3361 instead. No exhaustive enumeration of all approaches or external priority check. §5 not covered by this review.

Review (R2): cross-model [Opus §5 and §0 edits](../../data/z123/xreview/REVIEW_ORBIT_OPUSC.md) at `ff553353e`, ACCEPT-WITH-FIXES on `740339b2a..383f59803`; F1–7 addressed. Hand audit, independent stage and bullet checks (including at `p=106694820435588841`), and exhaustive one-turn cuts for `t≤9/8` at 11811786841 and 21841 (both below §5's size hypothesis). Earlier sections checked only at their interfaces; geometry and negative-cell parity taken as inputs. No check of a numerical Linnik constant. The author replay in §5.4 was added after the audit.

Triage: NULL (§§1–4); METHOD-CX (§5)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The odd return requires the nontrivial Jacobi sheet character (EISEN (5)); a degree-one output pays actual Type II, impossible in that model at odd squares. |
| F2 numerator 8 | Two width-two shears give 4, not the extra even multiplier. No transport at 241; 131 outside the prime class. |
| F3 composites | The negative cell interpretation uses the prime-level connected dual (two common-slit trees, prime transitivity and primitive cusp normalization). The algebraic test need not pass at 4545, even given odd degree three. |
| F4 restricted | The 3361 output is neither `II₁` nor ★. No assumption on a cofactor or one elementary line. |

Screening: a single prime throughout; no density, character-to-class, trace-bounded or fixed-menu inference. The new moving target is stated in (2). Its price-one version still has the tied divisor condition, not just class-group information. In particular a passage through a whole component of the negative genus as in [CRTWIND](../z115/CRTWIND.md) §§7–8,12–13 is not a payment. No argument about weak arithmetic. The raw tilt was also found by the parallel TWIST lane (`727e902cf`). The 3361 pair in §3 came from a provisional VERIFY list; it is checked directly here, with no reliance on a shortest-path engine.

## 1. Cutting and folding

Use a prime `p≡1 (4)` and the full directed graph in [THREE](../z122/THREE.md) §8. All words below are in the free lifts with diagonals 1 modulo 4. In the notation of [SPLICE](../z120/SPLICE.md) §1 put

    A₀=[[1,0],[2,1]],  B₀=[[1,−2],[0,1]],  D=diag(p,1),
    E=[[0,1],[1,0]],   H=E D.

Run lists start with A₀ and alternate, so e.g. `(u,v)` means `A₀^u B₀^v`. At an initial path from the ordinary portal O read F and G, both normalized positive; the original second word is `Y=E G E`. The relative matrix in original coordinates is

    M=Y⁻¹ D F.                                                     (1)

An open overlap means the standard ideal quadrangle Q on `0,1,∞,−1` meets `M Q` in the interior. Positive prefix lists with overlap are actual directed paths: join generic interior points of the lifted initial and final cells. The geodesic reads the reduced itineraries in both trees, hence all steps are directed; no common side is crossed. Further coordinatewise ordered such cuts on the lists can be realized together by joining consecutively. At the end, paired nonempty positive integral words `P,R` with `H P=R H` are ordinary directed O-returns by the same argument. Their winding ν is one quarter the total switches; their exterior letters are all A₀. Winding one is exactly Type II.

Take `M₂₁/M₁₂=λ=A/B>0` in lowest terms, both off-diagonals nonzero. Let `h_t` be conjugation by `diag(1,t)` for positive rational t: this multiplies A₀ exponents by t and divides B₀ exponents by t. Let `rev` reverse a word without changing the exponents. Set

    g_A=gcd(all A₀ powers in F and all B₀ powers in G),
    g_B=gcd(all B₀ powers in F and all A₀ powers in G).

Here the powers in a gcd mean their integer exponents. Both lists are nonempty: otherwise F,G starting in A₀ are just a pure power and an empty word, impossible for the stated off-diagonals.

**Fold theorem.** For the family (3) only, with λ fixed by the cut and one common scale t, there exists a positive rational t giving ordinary integral runs on *both* tapes iff

    A | g_A²,   B | g_B².                                          (2)

The tapes are

    P=h_t(F · h_λ(rev G)),   R=h_{1/t}(G · h_{1/λ}(rev F)).       (3)

They give a directed O-return. For `t=1` (literal fold) the criterion instead is `A|g_A, B|g_B`. If F,G are nonempty the output winding is

    c = (sw(F)+sw(G)+[last letters differ])/2.                      (4)

With an empty tape omit the bracket and count zero switches there. Thus for an odd input of cost r, a cut with (2) and odd `c<r` drops the ordinary odd cost of **that return**, and `c=1` pays directly. The new path need not be symmetric, so descent cannot in general be iterated in just the symmetric sector.

*Proof.* Write `N=G⁻¹ H F=E M`. For `t=1` the matrix equation in (3) after rearranging is

    N = h_{1/λ}(rev F) H h_λ(rev G)⁻¹
      = diag(1,1/λ) E Nᵀ E diag(λ,1),

since `rev L=E Lᵀ E`. This requires precisely `N₁₁=λ N₂₂`. The further t-scaling preserves the equation since `H h_t(L) H⁻¹=h_{1/t}(H L H⁻¹)`. A sufficient condition for all exponents to be integral, even before merging runs at the join, is

    t g_A,   g_A/(tλ),   g_B/t,   g_B t λ    all integral.          (5)

At each prime write `x=ord(t), l=ord(λ), α=ord(g_A), β=ord(g_B)`. Choose x between `max(−α,−β−l)` and `min(β,α−l)` inclusive. An integer exists iff `−2β≤l≤2α`, exactly (2); take x zero off the finite support. Necessity follows also **after** merging. For each unaffected exponent u in the first gcd, its two copies have product `u²/λ`, and in the second gcd `u²λ`. If terminal lengths i in F and j in G are both A₀, the two merged central runs have product `(Bi+Aj)²/(AB)`, integral only if `A|i², B|j²`; for both B₀ exchange A,B. At `t=1` the original runs are integral already so merging never helps. Counting switches proves (4). ∎

The algebra also works for a formal prefix pair with no overlap, since only the output requires realization in that argument. In the examples and orbit rule here we use actual open cells. A literal fold keeps the original path to the cut; it does not assert that the tilted fixed point lies there. In a redistributed fold even the **first** projected exits can change.

## 2. At one turn

For the early cut `F=(u,v), G=(s)` let

    e=4us−p,   w=ev−s,   q=4uv−1.
    M=[−e,2w;2u,−q].                                              (6)

For `w>0`, (2) reduces exactly to

    w | u gcd(s,v)².                                              (7)

Indeed `λ=u/w`, so only its denominator tests anything. Literal payment requires `w|u gcd(s,v)`. An arithmetic check on (7): `w≡−s mod e`, and `g=gcd(w,s)` is divisible by `gcd(s,v)`. Thus `w|u g²`, so `w/g` and `s/g` have product dividing `us` and are opposite modulo e (`e=4us−p` is coprime to s since `p∤s` by the no-wrap rule of [SWITCH](../z121/SWITCH.md) §1 on an actual first run). Equivalently use (3) directly, without any coprimality hypotheses. The required residue relation is `w/g≡−s/g mod e`, not merely a quadratic-character condition. Existence of (7) at one of the eligible cuts is not shown.

**Ordinary-cell coverage, not a way of forcing the cut.** Every Type II solution has a literal fold at an open ordinary cell. Write `p=4D₀ab−e`, `a+b=d e` in positive integers, so `e≡3 mod 4` and `e<p` (as `e≤a+b≤2ab` and equality `e=p` would give `p=2D₀ab`). Here e is the same offset `4us−p` as in (6), with initial powers `u=D₀ b, s=a`. Use the nearest integer `h` to `a/e`, `0≤h≤d`, and denote the rounding remainder by `ρ=h e−a` (the scale t is 1). Then `0<|ρ|<e/2` by coprimality with e. For

    F=(D₀ b,h),  G=(a,D₀(d−h)),

omitting zero final powers, the relative matrix is

    [−e,2ρ;2D₀ρ,−K],      K=(p+4D₀ρ²)/e.

The literal fold at `λ=D₀` works. Since the residues of `a,b` modulo e are `|ρ|,e−|ρ|` in some order, `K≥4D₀|ρ|−1>2D₀|ρ|`. Thus the real images of `−1,1` have opposite signs, giving overlap by crossing the imaginary axis. This shows why testing only one whole middle run as in (6) may lose: h can be strictly between the endpoints.

## 3. Shortest approaches at a specified negative cell

A negative fixed cell has `M=[−U,z;z,−K]` with `UK=p+z²`, `U,K≡3 mod 4`, `|z|<min(U,K)`. Use [THREE](../z122/THREE.md) §8: at every such cell the fixed point is interior, any directed approach J from O gives the symmetric odd `J J*` by Fricke reversal, and a symmetric one-turn return would pay `II₁`. Let `r_M` be the minimum cost of these symmetric returns **at that cell**. For an approach ending in F,G that cost is (4), now with literal `λ=1`. The minimum r of all odd returns satisfies `r≤r_sym≤r_M`, where `r_sym` minimizes over symmetric odd returns. No assumption on the least even cost is used.

**3361.** At `(U,z,K)=(67,18,55)` the approach

    F=(29,478),        G=(29,10,2,2,2)

has matrix `M=[−67,18;18,−55]` and cost three. Hence `r_M=3` by the known `II₁` miss. At the earlier cut `(29),(29,10)` the matrix is `[−3,−58;−2,−1159]`; its images of `0,∞` are `58/1159,3/2`, straddling 1, hence the image of the imaginary axis enters Q across the vertical at 1. So this is an actual retiming, and `λ=1/29` gives the literal fold

    (29,290,1),        (29,10,841),

of winding one. Up to tape exchange this is the §2 return for `D₀=29, {a,b}={1,29}, d=10`. It is not a donor with the same central cell; indeed **any** return `C=JV` through that fixed cell costs at least `r_M`. The reversed, exchanged words of V approach the same cell since `Mᵀ=M`. Thus J and `V*` have compatible junction indicators by the §4 ending rules, and by THREE §8 additivity `ν(C)=(ν(JJ*)+ν(V*V))/2≥r_M`. The fold moves the meeting.

**21841: genuine redistribution needed.** At `(79,68,335)` take

    F=(8,18,1,3),      G=(684,1,5).

Multiplication gives exactly the negative matrix and (4) gives three. For the check `r_M=3` rather than one see §4. The earlier cut `(8,18),(684)` has `e=47, w=162, q=575` in (6). The images of `0,∞` are `−324/575,−47/16`. Their geodesic has one endpoint in `(−1,0)` and the other below −1, so it crosses `Re z=−1` at positive height and just to the right of that point lies in Q. Now `λ=4/81, g_A=8, g_B=18`. The literal test fails, but (2) holds. Choose `t=9`; (3) gives

    (72,2,304),        (76,8,18),

which pays `D₀=4, {a,b}={18,76}, d=2`. The redistribution `t=9/2` gives the **symmetric** output `(36,4,152),(152,4,36)` at a different center. Thus 21841 has `II₁` and `r_sym=1`; the drop from `r_M=3` is not a drop from the global symmetric minimum. Neither displayed scale is minimal: the [R2 review](../../data/z123/xreview/REVIEW_ORBIT_OPUSC.md) §2 item 4 reports a finite exhaustive minimum `t=9/8` on this pair, with output `(9,16,38),(608,1,144)`. This is the `R=9, a=1` example of §5, outside that theorem's size hypothesis.

In fact **no literal fold to winding one anywhere on this pair**, even allowing formal cuts, works. An output containing a complete initial two-run block `(u,v)` of either tape must have integer opposite middle length `t′|uv` and `4uv−1 | p t′+u` by [EISEN](../z114/EISEN.md) (7). No such divisor exists for `(8,18)` or `(684,1)`. Otherwise both cut words have at most two runs (one must include a B₀) and the two initial lengths of the output are `u≤8, s≤684` unless a projection is empty. With one empty projection the nonempty one must already be a whole three-run tape, previously excluded. Positivity of `e=4us−21841` forces `u=8, s∈{683,684}`. By EISEN (7) we would need `k|8, m|s, e | 8/k+s/m`; neither works. For 683 this uses primality, for 684 use `684=2²·3²·19`; the two e are 15 and 47. Replay of these short integer tests and both examples is below.

## 4. Row comparison of directed costs

We treat `z>0` only. Write the number of runs of F,G as `n,l`. Both positive prefixes are nonempty at the negative fixed cell ([THREE](../z122/THREE.md) §8). Let `x=F₁₂/F₁₁, y=Y₁₂/Y₁₁`. Top rows of `D F=Y M` give

    x=(K y−z)/(U−z y).

F ending A₀ means `0≤x<1`, ending B₀ means `x<−1`; G ending A₀ means `y>1`, ending B₀ means `−1<y<0`. Indeed appending B₀ to F subtracts `2v` from x, appending A₀ takes `x/(1+2v x)`; for Y the two updates are `y+2v` and `y/(1−2v y)`, respectively, in normalized order A₀,B₀.

* A₀,A₀ requires `U>K`, since `1<y=(z+Ux)/(K+zx)<(z+U)/(K+z)`.
* B₀,B₀ requires `K>U`, since `1<−x<(z+K)/(U+z)`.
* The only mixed pair is B₀,A₀. There `y>U/z, −x>K/z`. For terminal lengths i,j we get `2i>K/z, 2j>U/z`.

For **every** fixed `z>0` and every fixed pair of residues `U,K mod 2z`, the mixed-ending approaches (word pairs, not retiming counts) are in cost-preserving bijection across all negative fixed cells in the row. For `U′K′=p+z²` in this row just replace the terminal lengths by

    i′=i+(K′−K)/(2z),   j′=j+(U′−U)/(2z).                           (8)

They are strictly positive. In (1) this multiplies M by `B₀^(j′−j)` on the left and `B₀^(i′−i)` on the right, giving exactly the new fixed matrix. Indeed the bottom-left entry stays z, the diagonal entries are as required, hence the determinant fixes the last entry. Overlap and positivity give actual approaches in both directions. Formula (4) proves preservation. This is a restricted row result, also obtained independently by HALF (`2a56a0ba0`): the minimum and the number of pairs at each cost in the **mixed** sector are row invariants. A strict difference of `r_M` within a row must come from an unmixed approach at the cheaper point. In particular no strict descent follows just by moving a mixed central block around the row.

**Minimum check at 21841.** At `U=79,z=68,K=335` an A₀,A₀ ending is excluded. In the mixed case cost one would require `n+l=3`, i.e. `F=(u,i), G=(j)`, so `z=2u` and `K=2iz−1`, impossible. In B₀,B₀ one would need `n+l=4`, so `F=(u,i),G=(s,j)`. Then `us=(p+U)/4=5480`, `u=jU+34, s=iU−34`, with `i,j≥1`. The smallest product is 5085 and the next at least 8640. Thus the approach of §3 is indeed minimizing at its chosen cell, not a gratuitous excursion.

**Replay** (one local exact engine; matrix and integer checks only):

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
def mat(p,F,G):
    a,b,c,d=p,0,0,1
    for j,x in enumerate(F):
        if j%2: b,d=b-2*x*a,d-2*x*c
        else:   a,c=a+2*x*b,c+2*x*d
    for j,x in enumerate(G):
        if j%2: c,d=c+2*x*a,d+2*x*b
        else:   a,b=a-2*x*c,b-2*x*d
    return a,b,c,d
for p in (3361,21841,683): assert all(p%d for d in range(2,isqrt(p)+1))
assert mat(3361,[29,478],[29,10,2,2,2])==(-67,18,18,-55)
assert mat(3361,[29],[29,10])==(-3,-58,-2,-1159)
assert mat(3361,[29,290,1],[29,10,841])==(3361,0,0,1)
p=21841
assert mat(p,[8,18,1,3],[684,1,5])==(-79,68,68,-335)
assert mat(p,[8,18],[684])==(-47,324,16,-575)
assert mat(p,[72,2,304],[76,8,18])==(p,0,0,1)
for u,v in [(8,18),(684,1)]:
    assert all((p*t+u)%(4*u*v-1) for t in range(1,u*v+1) if u*v%t==0)
for s in (683,684):
    assert all((8//k+s//m)%(32*s-p) for k in (1,2,4,8)
               for m in range(1,s+1) if s%m==0)
print('ok')
PY
)
```

**Gap at the pin.** A cheapest approach to any chosen fixed cell is available without II. Applying (2) to strict earlier cuts, even to a whole family related by (8), still needs actual divisibility of the two opposite gcds squared. I cannot force this. When `r_M>3` a successful small truncation need not pay or even beat the unrestricted odd minimum. A cut at the negative fixed cell itself gives back λ=1; moving the cuts, not an arithmetic restatement of its cost, is essential.

## 5. R2: the least redistribution at *any* cut of one shortest approach

Can one hope to pay at a different cut on the same pair while retaining its initial scales, or changing them within a constant factor? This section extends the 21841 example. The comparison includes every choice of (1) on the pair, whether physical or not; one actual open cut attains the optimum.

**Theorem.** For every positive integer `R≡9 mod (840·3071)` there is a reduced progression inside `1 mod 840` such that for every sufficiently large prime p in it there is an explicit negative cell M and a directed approach J of cost `r_M=3` such that:

1. A fold (3) at a cut on J pays winding one at `t=R/8`.
2. No such fold works at any `0<t<R/8`. In particular no literal one works. Here the prescribed order of the two projections is fixed; exchanging them reciprocates t, so the two-sided distortion `max(t,1/t)` has the same minimum even allowing exchange.

One can take `R/8≥p^δ` for some absolute `δ>0` along a sequence. The theorem concerns **one** shortest approach to a specified center at each prime, not the best approach, the best center, or the absence of other solutions. It does not say the minimum over symmetric odd returns is three; in fact these primes have `II₁` elsewhere by taking `t=R/2` at the exhibited cut. The descent is not a general forcing mechanism for ES.

### 5.1. Construction

Letters A₀,B₀ and the scaling parameter t are as before; the following P is an integer, not a tape. Put

    v=2R,   w=2R²,   q=64R−1,   P=4w−q,
    z=P−5,       K=6z−P=5(P−6).

In particular `P≥73`, `K>z>4`, `z` even and `K≡3 mod 4`. Take a large integer a and set

    e=aP+8−z/2,       s=ve−w,          p=32s−e=qe−64R²,
    V=4aw−e=qa−8+z/2,      j=(3V−w+z/2)/K,     U=2jz−V.             (9)

Require `a≡1 mod 840` and j integral. These define a single residue class modulo `T=840(P−6)`: the second condition is

    3(q/5)a ≡ (24+2R²−2z)/5   mod P−6.

The divisions are exact by the progression on R. At `R=9` the relevant numbers are `q=575, P=73, z=68, P−6=67`, so `(840,P−6)=1` throughout. Also `(q,P−6)=1` since `512(P−6)≡−3071 mod q` and `q≡575 mod 3071`, with `gcd(575,3071)=1`. We have `p≡1 mod 840` by (9) at `R≡9, a≡1 mod 840`. Two useful identities are

    p=VP−2wz,     UK=p+z².                                        (10)

They follow by substitution. The progression for p has step `qPT` and is reduced. Primes of q cannot divide `64R²`; primes of P cannot divide `2wz` by `P=8R²−64R+1`, `z=P−5` and `5∤P`. At primes of `P−6` use `p≡−z²`, `z≡1`. Thus Dirichlet applies. Take a sufficiently large that `e>R¹²` and `U>K`, as is possible by (10). For the power claim choose `a₀∈[R¹³,R¹³+T)` in the original a-class. Further restrict `a≡a₀ mod 2^h T` with h least making `2^h T>4R¹³`. Since `T=840(P−6)<R¹³` for `R≥9`, we have `a₀<R¹³+T<2^h T`, so `a₀` is the least positive representative in this new class. The progression stays reduced since `2|T`. Positive p requires positive a, hence `a≥R¹³`, enough for both size conditions. Linnik's least prime theorem gives `p≤R^{O(1)}`, proving the claim after reducing δ.

### 5.2. The approach and payment

Take

    F=(8,v,a,3),        G=(s,1,j).

At the cut `(8,v),(s)` the matrix (6) is `[−e,2w;16,−q]`. Its real images of `±1` straddle zero since `e>2w, q>16`; the first inequality uses the size condition and fails for `R=9, a=1`, where §3 used different endpoints. Appending the lengths `a,1` on the respective tapes changes it to `[V,2w;z,P]` by (10). Appending `3,j` gives `[−U,z;z,−K]` by (9)–(10). No claim of overlap is needed for the intermediate algebraic pair immediately after `a,1`; only the indicated cut and final cell are prescribed in the directed realization. The final matrix is negative fixed with `U≡3 mod 4` by the determinant. Its overlap follows from the interior fixed point of [THREE](../z122/THREE.md) §8. The approach has cost `(3+2+1)/2=3` by (4).

As in §4, winding one at this cell is impossible. In the mixed case we would need `2z|K+1`, hence `2z|P−1=z+4`. B₀,B₀ is excluded by `U>K`. In A₀,A₀ the only possibilities are `(u,i,h),(b)` and `(u),(b,i,h)` with all lengths positive. In the first case `K=4ui−1, z=2u−2hK`; in the second `K=4bi−1, z=−2b+2hK`. Both contradict `0<z<K`. Since every symmetric return through this negative midpoint has odd cost by THREE §8, this proves `r_M=3` independently of the fold.

At the earlier open cut `λ=4/R²` in lowest terms, the two gcds are 8 and `v=2R`. The second literal test fails, but both squared tests pass. Formula (3) at `t=R/8` gives

    (R,16,e−R),     (16(e−R),1,16R).

These are the Type II data `D₀=16`, outer parameters `R, e−R`, `d=1`. For the assertion about `II₁`, `t=R/2` makes the two tapes reverse. These explicit solutions alone would just be progressions; the content is the optimum over cut positions.

### 5.3. No smaller scalar

Suppose a fold to winding one exists for `t<R/8`. Its two three-run tapes must satisfy [EISEN](../z114/EISEN.md) (7). In particular, if the full first two powers of one output are `L,N`, the opposite middle power `m` satisfies

    m|L N,     4LN−1 | p m + L.                                   (11)

Use the following exhaustive cases; an input second power that merges at the fold need **not** give a complete second power of the output.

* If the first two powers of the first output are `L=8t, N=v/t`, then `m|16R` and `L<R`. By `p≡−R mod q`, (11) gives `m≡64L mod q`. Since `0<m≤16R<q` and `0<64L<q`, equality holds. But `64∤16R`.
* If the second output starts with `s/t,t`, then t is a positive integer and `m|s`. Put `Q₁=4s−1`. Since `vp=qs−w`, `4v p≡−P mod Q₁`; multiplying (11) by `4v t` yields `P t m−v=k Q₁`. Here `1≤k<P t` by `P>v` and `m≤s`, while `m≥Q₁/(P t)>P t+v` by `P≤8R², t<R/8, e>R¹²`. Modulo m we have `k≡v` since `m|s`. Thus `k=v`, giving `P t=4v(s/m)`. But `gcd(P,4v)=1`, impossible for this t.
* Otherwise both cut prefixes have at most two runs (a third forces the preceding complete block), and both are nonempty: with an empty projection the other must already have three. At least one contains a B₀. If only G does, the second output starts with the complete scaled block already excluded. If only F does, its second power i satisfies `1≤i<v` (`i=v` is the first bullet) and G reads just `s′≤s`. In (6) the new w is `i(32s′−p)−s′ ≤ i e−s ≤ w−e<0`, impossible for the positive tilt.
* Finally both contain B₀. Their output initial powers are `n=8t<R` an integer and `s/t=16R(e−R)/n`. In [EISEN](../z114/EISEN.md) (7) there must be positive integers `k|n, m|(s/t)` with `e | n/k+s/(tm)`. In particular `m≤16R(e−R)/(n(e−n))<16R/n`. Multiplying by `nm` gives `e | n m(n/k)−16R²`, impossible: `0<n m(n/k)<16R n<16R²<e`.

This proves the optimum even before imposing that the old prefixes can be retimed to the cut. ∎

### 5.4. Replay at one prime

One local exact engine. The order of 2 modulo each prime divisor of p is divisible by the prime L below, larger than `√p`, proving primality. The checks of §5.3 use divisibility and the endpoint bound in bullet 3, not an enumeration of long words. In bullet 4 the code tests all `m≤16R/n`, even without requiring `m|s/t`.

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import gcd,isqrt,prod
from itertools import product
def prime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
R,a=9,2541865882921
v,w,q=2*R,2*R*R,64*R-1
P=4*w-q; z=P-5; K=6*z-P
e=a*P+8-z//2; s=v*e-w; p=32*s-e
V=4*a*w-e; j,h=divmod(3*V-w+z//2,K); U=2*j*z-V
L=480575867
assert p==106694820435588841 and prime(L) and (p-1)%L==0 and L*L>p
assert pow(2,p-1,p)==1 and gcd(pow(2,(p-1)//L,p)-1,p)==1
assert not h and p%840==1 and e>R**12 and U>K>z>4
assert p==V*P-2*w*z==U*K-z*z==q*e-64*R*R
def mat(F,G):
    x,y,c,d=p,0,0,1
    for i,f in enumerate(F):
        if i%2: y,d=y-2*f*x,d-2*f*c
        else: x,c=x+2*f*y,c+2*f*d
    for i,g in enumerate(G):
        if i%2: c,d=c+2*g*x,d+2*g*y
        else: x,y=x-2*g*c,y-2*g*d
    return x,y,c,d
assert mat([8,v],[s])==(-e,2*w,16,-q)
assert mat([8,v,a],[s,1])==(V,2*w,z,P)
assert mat([8,v,a,3],[s,1,j])==(-U,z,z,-K)
assert mat([R,16,e-R],[16*(e-R),1,16*R])==(p,0,0,1)
factors=[(2,2),(3,2),(269,1),(2683,1),(128550137,1)]
assert all(prime(l) for l,b in factors) and prod(l**b for l,b in factors)==s
divs=[prod(row) for row in product(*[[l**i for i in range(b+1)] for l,b in factors])]
for n in range(1,R):
    assert all((p*m+n)%q for m in range(1,16*R+1) if 16*R%m==0)
    assert all((n*m*(n//k)-16*R*R)%e for k in range(1,n+1) if n%k==0
               for m in range(1,16*R//n+1))
for t in range(1,(R-1)//8+1):
    if s%t==0: assert all((p*m+s//t)%(4*s-1) for m in divs)
assert (v-1)*e-s==w-e<0
print('ok R2')
PY
)
```

**Next question.** A cheapest half to a specified cell may support a fold only after redistributing on a large scale. Rather than choose a scale in advance, keep the prefix gcds and try the full primewise interval in (5) at successive sign changes of the off-diagonals. Their signs can change while the gcds collapse; neither (8) nor this family forces a cut where the reduced ratio fits those intervals at a general p.
