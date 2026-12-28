# ORBIT — moving the two tapes of a fold at once

## §0

Result: At a cut of a directed path one may fold with rational tilt A/B after redistributing both tapes iff two **squared** gcds absorb A and B. This gives a strict descent on actual shortest approaches to negative cells, including a non-unit tilt at 3361 and a 21841 example not permitting any literal one-turn fold. A whole row of negative fixed cells has identical mixed-ending spectra.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§6,8,10, [MINWIND](../z115/MINWIND.md) §5 and [THREE](../z122/THREE.md) §8 for the directed graph and fixed-cell interpretation. Examples by elementary arithmetic (the 3361 minimum additionally relative to the `II₁` miss in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12).

Scope: A transformation with an explicit input test, **not** a supply of successful cuts at a prescribed prime. No lower bound on ES, Type II or `II₁`. No claim that a tilted midpoint lies in the cutting cell, or that rescaling preserves that cell. Distinct from a backwards loan.

Review: none

Triage: NULL on forcing; method and examples

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The odd return requires the nontrivial Jacobi sheet character (EISEN (5)); a degree-one output pays actual Type II, impossible in that model at odd squares. |
| F2 numerator 8 | Two width-two shears give 4, not the extra even multiplier. No transport at 241; 131 outside the prime class. |
| F3 composites | The negative cell interpretation uses the prime-level connected dual (two common-slit trees, prime transitivity and primitive cusp normalization). The algebraic test need not pass at 4545, even given odd degree three. |
| F4 restricted | The 3361 output is neither `II₁` nor ★. No assumption on a cofactor or one elementary line. |

Screening: a single prime throughout; no density, character-to-class, trace-bounded or fixed-menu inference. The new moving target is stated in (2). Its price-one version still has the tied divisor condition, not just class-group information. In particular a passage through a whole component of the negative genus as in [CRTWIND](../z115/CRTWIND.md) §§7–8,12–13 is not a payment. No argument about weak arithmetic. The raw tilt was also found by the parallel TWIST lane. The 3361 pair in §3 came from a provisional VERIFY list; it is checked directly here, with no reliance on a shortest-path engine.

## 1. Cutting and folding

Use a prime `p≡1 (4)` and the full directed graph in [THREE](../z122/THREE.md) §8. All words below are in the free lifts with diagonals 1 modulo 4. In the notation of [SPLICE](../z120/SPLICE.md) §1 put

    A₀=[[1,0],[2,1]],  B₀=[[1,−2],[0,1]],  D=diag(p,1),
    E=[[0,1],[1,0]],   H=E D.

Run lists start with A₀ and alternate, so e.g. `(u,v)` means `A₀^u B₀^v`. At an initial path from the ordinary portal O read F and G, both normalized positive; the original second word is `Y=E G E`. The relative matrix in original coordinates is

    M=Y⁻¹ D F.                                                     (1)

An open overlap means the standard ideal quadrangle Q on `0,1,∞,−1` meets `M Q` in the interior. Positive prefix lists with overlap are actual directed paths: join generic interior points of the lifted initial and final cells. The geodesic reads the reduced itineraries in both trees, hence all steps are directed; no common side is crossed. Further coordinatewise ordered such cuts on the lists can be realized together by joining consecutively. At the end, paired nonempty positive integral words `P,R` with `H P=R H` are ordinary directed O-returns by the same argument. Their winding ν is one quarter the total switches; their exterior letters are all A₀. Winding one is exactly Type II.

Take `M₂₁/M₁₂=λ=A/B>0` in lowest terms, both off-diagonals nonzero. Let `h_t` be conjugation by `diag(1,t)` for positive rational t: this multiplies A₀ exponents by t and divides B₀ exponents by t. Let `rev` reverse a word without changing the exponents. Set

    a=gcd(all A₀ powers in F and all B₀ powers in G),
    b=gcd(all B₀ powers in F and all A₀ powers in G).

Here the powers in a gcd mean their integer exponents. Both lists are nonempty: otherwise F,G starting in A₀ are just a pure power and an empty word, impossible for the stated off-diagonals.

**Fold theorem.** There exists a positive rational t giving ordinary integral runs on *both* of the following tapes iff

    A | a²,   B | b².                                              (2)

The tapes are

    P=h_t(F · h_λ(rev G)),   R=h_{1/t}(G · h_{1/λ}(rev F)).       (3)

They give a directed O-return. For `t=1` (literal fold) the criterion instead is `A|a, B|b`. If F,G are nonempty the output winding is

    c = (sw(F)+sw(G)+[last letters differ])/2.                      (4)

With an empty tape omit the bracket and count zero switches there. Thus for an odd input of cost r, a cut with (2) and odd `c<r` drops the ordinary odd cost of **that return**, and `c=1` pays directly. The new path need not be symmetric, so descent cannot in general be iterated in just the symmetric sector.

*Proof.* Write `N=G⁻¹ H F=E M`. For `t=1` the matrix equation in (3) after rearranging is

    N = h_{1/λ}(rev F) H h_λ(rev G)⁻¹
      = diag(1,1/λ) E Nᵀ E diag(λ,1),

since `rev L=E Lᵀ E`. This requires precisely `N₁₁=λ N₂₂`. The further t-scaling preserves the equation since `H h_t(L) H⁻¹=h_{1/t}(H L H⁻¹)`. A sufficient condition for all exponents to be integral, even before merging runs at the join, is

    t a,   a/(tλ),   b/t,   b t λ    all integral.                  (5)

At each prime write `x=ord(t), l=ord(λ), α=ord(a), β=ord(b)`. Choose x between `max(−α,−β−l)` and `min(β,α−l)` inclusive. An integer exists iff `−2β≤l≤2α`, exactly (2); take x zero off the finite support. Necessity follows also **after** merging. For each unaffected exponent u in the first gcd, its two copies have product `u²/λ`, and in the second gcd `u²λ`. If terminal lengths i in F and j in G are both A₀, the two merged central runs have product `(Bi+Aj)²/(AB)`, integral only if `A|i², B|j²`; for both B₀ exchange A,B. At `t=1` the original runs are integral already so merging never helps. Counting switches proves (4). ∎

The algebra also works for a formal prefix pair with no overlap, since only the output requires realization in that argument. In the examples and orbit rule here we use actual open cells. A literal fold keeps the original path to the cut; it does not assert that the tilted fixed point lies there. In a redistributed fold even the **first** projected exits can change.

## 2. At one turn

For the early cut `F=(u,v), G=(s)` let

    e=4us−p,   w=ev−s,   q=4uv−1.
    M=[−e,2w;2u,−q].                                              (6)

For `w>0`, (2) reduces exactly to

    w | u gcd(s,v)².                                              (7)

Indeed `λ=u/w`, so only its denominator tests anything. Literal payment requires `w|u gcd(s,v)`. An arithmetic check on (7): `w≡−s mod e`, and `g=gcd(w,s)` is divisible by `gcd(s,v)`. Thus `w|u g²`, so `w/g` and `s/g` have product dividing `us` and are opposite modulo e (`e=4us−p` is coprime to s since `p∤s` by the no-wrap rule of [SWITCH](../z121/SWITCH.md) §1 on an actual first run). Equivalently use (3) directly, without any coprimality hypotheses. This requires the **class**, not only the sign. Existence of (7) at one of the eligible cuts is not shown.

**Ordinary-cell coverage, not a way of forcing the cut.** Every Type II solution has a literal fold at an open ordinary cell. Write `p=4D₀ab−e`, `a+b=d e` in positive integers, so `e≡3 mod 4` and `e<p` (as `e≤a+b≤2ab` and equality `e=p` would give `p=2D₀ab`). Use the nearest integer `h` to `a/e`, `0≤h≤d`, and `t₀=h e−a`. Then `0<|t₀|<e/2` by coprimality with e. For

    F=(D₀ b,h),  G=(a,D₀(d−h)),

omitting zero final powers, the relative matrix is

    [−e,2t₀;2D₀t₀,−K],      K=(p+4D₀t₀²)/e.

The literal fold at `λ=D₀` works. Since the residues of `a,b` modulo e are `|t₀|,e−|t₀|` in some order, `K≥4D₀|t₀|−1>2D₀|t₀|`. Thus the real images of `−1,1` have opposite signs, giving overlap by crossing the imaginary axis. This shows why testing only one whole middle run as in (6) may lose: h can be strictly between the endpoints.

## 3. Shortest approaches at a specified negative cell

A negative fixed cell has `M=[−U,z;z,−K]` with `UK=p+z²`, `U,K≡3 mod 4`, `|z|<min(U,K)`. Use [THREE](../z122/THREE.md) §8: at every such cell the fixed point is interior, any directed approach J from O gives the symmetric odd `J J*` by Fricke reversal, and a symmetric one-turn return would pay `II₁`. Let `r_M` be the minimum cost of these symmetric returns **at that cell**. For an approach ending in F,G that cost is (4), now with literal `λ=1`. The minimum r of all odd returns satisfies `r≤r_sym≤r_M`, where `r_sym` minimizes over symmetric odd returns. No assumption on the least even cost is used.

**3361.** At `(U,z,K)=(67,18,55)` the approach

    F=(29,478),        G=(29,10,2,2,2)

has matrix `M=[−67,18;18,−55]` and cost three. Hence `r_M=3` by the known `II₁` miss. At the earlier cut `(29),(29,10)` the matrix is `[−3,−58;−2,−1159]`; its images of `0,∞` are `58/1159,3/2`, straddling 1, hence the image of the imaginary axis enters Q across the vertical at 1. So this is an actual retiming, and `λ=1/29` gives the literal fold

    (29,290,1),        (29,10,841),

of winding one. This is the Type II tuple `D₀=29, {a,b}={1,29}, d=10` of §2. It is not a donor with the same central cell; indeed **any** return through the original fixed cell has cost ≥`r_M`, by applying Fricke to its two halves separately and adding the costs. The fold moves the meeting.

**21841: genuine redistribution needed.** At `(79,68,335)` take

    F=(8,18,1,3),      G=(684,1,5).

Multiplication gives exactly the negative matrix and (4) gives three. For the check `r_M=3` rather than one see §4. The earlier cut `(8,18),(684)` has `e=47, w=162, q=575` in (6). The images of `0,∞` are `−324/575,−47/16`, straddling `−1`, hence their geodesic meets the interior of Q (it crosses the vertical at −1 and enters the strip, at positive height above the zero-height endpoint of the base semicircle). Now `λ=4/81, a=8, b=18`. The literal test fails, but (2) holds. Choose `t=9`; (3) gives

    (72,2,304),        (76,8,18),

which pays `D₀=4, {a,b}={18,76}, d=2`. A different redistribution `t=9/2` pays `D₀=1`, at a different center.

In fact **no literal fold to winding one anywhere on this pair**, even allowing formal cuts, works. An output containing a complete initial two-run block `(u,v)` of either tape must have integer opposite middle length `t′|uv` and `4uv−1 | p t′+u` by [EISEN](../z114/EISEN.md) (7). No such divisor exists for `(8,18)` or `(684,1)`. Otherwise both cut words have at most two runs (one must include a B₀) and the two initial lengths of the output are `u≤8, s≤684` unless a projection is empty. With one empty projection the nonempty one must already be a whole three-run tape, previously excluded. Positivity of `e=4us−21841` forces `u=8, s∈{683,684}`. By EISEN (7) we would need `k|8, m|s, e | 8/k+s/m`; neither works. For 683 this uses primality, for 684 use `684=2²·3²·19`; the two e are 15 and 47. Replay of these short integer tests and both examples is below.

## 4. Row comparison of directed costs

Use `z>0`. Write the number of runs of F,G as `n,l`. Both positive prefixes are nonempty at the negative fixed cell ([THREE](../z122/THREE.md) §8). Let `x=F₁₂/F₁₁, y=Y₁₂/Y₁₁`. Top rows of `D F=Y M` give

    x=(K y−z)/(U−z y).

F ending A₀ means `0≤x<1`, ending B₀ means `x<−1`; G ending A₀ means `y>1`, ending B₀ means `−1<y<0`. Indeed appending B₀ to F subtracts `2v` from x, appending A₀ takes `x/(1+2v x)`; for Y the two updates are `y+2v` and `y/(1−2v y)`, respectively, in normalized order A₀,B₀.

* A₀,A₀ requires `U>K`, since `1<y=(z+Ux)/(K+zx)<(z+U)/(K+z)`.
* B₀,B₀ requires `K>U`, since `1<−x<(z+K)/(U+z)`.
* The only mixed pair is B₀,A₀. There `y>U/z, −x>K/z`. For terminal lengths i,j we get `2i>K/z, 2j>U/z`.

For **every** fixed `z>0` and every fixed pair of residues `U,K mod 2z`, the mixed-ending approaches (word pairs, not retiming counts) are in cost-preserving bijection across all negative fixed cells in the row. For `U′K′=p+z²` in this row just replace the terminal lengths by

    i′=i+(K′−K)/(2z),   j′=j+(U′−U)/(2z).                           (8)

They are strictly positive. In (1) this multiplies M by `B₀^(j′−j)` on the left and `B₀^(i′−i)` on the right, giving exactly the new fixed matrix. Indeed the bottom-left entry stays z, the diagonal entries are as required, hence the determinant fixes the last entry. Overlap and positivity give actual approaches in both directions. Formula (4) proves preservation. This is a restricted row result, also obtained independently by HALF: the minimum and the number of pairs at each cost in the **mixed** sector are row invariants. A strict difference of `r_M` within a row must come from an unmixed approach at the cheaper point. In particular no strict descent follows just by moving a mixed central block around the row.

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
