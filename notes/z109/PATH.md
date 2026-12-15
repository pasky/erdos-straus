## §0
Result: An actual incoming step and outgoing label on a nonpaying cycle give a Type I exit at 51769; in contrast, arbitrarily many consecutive fresh maxima can feed one long simple cycle with opposite signs at every step, uniformly small nonzero two-step errors and no payments anywhere in the budget. Label: PROVED (finite example elementary; family relative to §3 inputs).
Scope: Every charge and lift through a growing initial budget; Type II exclusions bound both reduced endpoints. Also excludes §2's specified complementary exits without a budget bound. Not a full-path obstruction, not ES at arbitrary primes.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

# Near-returns from consecutive fresh maxima

## 1. Integer return map and screen

Fix a prime p in a Mordell hard class, character χ. Use `notes/z99/RECORDS.md` §§1–3 and `notes/z102/RECORD.md` §§1,10–15. A fresh maximum is a strict increase by budget y of the running maximum of `x/n`, maximizing at y, over

    0<x<y,  p∤dxy,  χ(xy)=−1,  n=4dxy−p(x+y)>0.

It is primitive: dividing x,y,n by a common factor and multiplying d by it would preserve the slope at an earlier budget. For a primitive pair payment means `n|d`; its triple is `(dx,dy,pdxy/n)`. Any payment, fresh or not, reduces to a primitive one with no larger endpoints. At a primitive payment

    e=(x+y)/n,    4xy | pe+1,    e≡3 mod 4.

Conversely these conditions with n positive integral give payment with `d=n(pe+1)/(4xy)` if the entries are p-units; see z99 §1 for the forced opposite signs. We only need necessity for the budget exclusions.

For **either** endpoint x define `Z_x` to be the positive inverse of `−p mod 4x` below `4x`. Allow all steps

    x → y = m e − x > 0,    m≥1,    e=Z_x+4x l,    l≥0.          (1)

These supply the required divisibility at x. Exact return `Z_y≡e mod 4y` supplies it also at y. Require primitivity `(x,y)=(x,m)=1` separately (automatic for `m=1` since `(x,e)=1`); otherwise the two endpoint tests only imply divisibility by `4 lcm(x,y)`. The least continuation uses `l=0`, `y=−x mod Z_x` in `(0,Z_x)`.

On two consecutive steps `x→y→z` with `m=1,l=0` the return error is integral:

    h=(z−x)/4=(Z_y−Z_x)/4,    gcd(h,y)=gcd((p Z_x+1)/(4x), y).

Indeed `x A+ph=(p Z_y+1)/4` for `A=(p Z_x+1)/(4x)`, and `gcd(px,y)=1` (steps here use p-unit endpoints). Thus a small two-step error detects a near-return but only `y|h` pays this edge. The question is whether recurrence, even from many actual fresh maxima, can force an exact return or a different payment.

`FRONTIER.md` §§2–4: all comparisons are at fixed p. There is no lower-tail estimate, averaging transfer, signed reflection, relaxation or coset-cover argument. Moduli and the entire graph move with the input; the construction of bad prefixes deliberately uses B1. B2 remains even after one divisor comes free (§2). The family does not program any target payment.

|Screen, `data/z58/screens`|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol; alternating signs use prime reciprocity.|
|F2 numerator 8|Uses the step `4x`, the congruence modulo 8 at even vertices and a charge-4 obstruction; no inference for 8/131, 8/241 or C-even (★).|
|F3 composite zeros|No transfer to 4545; primitivity and the sign tests here are in the prime setting.|
|F4 line zeros|The exit is Type I, not (★), and the traps are budget exclusions, not a prediction of zeros of any of the listed lines.|

## 2. A complementary exit at 51769

On `v→x→y` with `m=1,l=0`, **v divides `px+1`** by the incoming step. Put `e=Z_x=x+y`. Try multiplying v by the outgoing label e, or more generally by a positive t:

    t | (px+1)/v,       k=vt≡−p mod 4x.                       (2)

Then `u=(px+1)/k, d=(p+k)/(4x)` give `4dxu−p(x+u)=1`, hence a genuine triple `(dx,du,pdxu)`. This can jump outside the visited vertices and the original budget. For `t=e` the second check is just `v e²≡1 mod 4x`. No assertion that the first check follows from the second.

At `p=51769` the least continuation from 1 runs `1,2,5,6,17,38,73,6,…`. The simple cycle has outgoing labels `23,55,111,79`, errors `8,14,−8,−14`; two edges have opposite signs, none pays by return. But at **`73→6→17`**, `t=e=23` divides `(6p+1)/73=4255`, and `k=1679≡−p mod 24` gives `u=185,d=2227`. This is a different solution from the only paid fresh maximum through budget 185, `(89,169,222,6)` in `(x,y,d,n)` order, which uses label 43 with `m=6` and is missed by least continuation at either end. Neither the cycle nor its exit needs a repeated unpaid fresh label. The complete fresh path on this input was checked in `notes/z108/RECORD.md` §§5,8; not needed here.

Replay (one elementary Python engine, no packages):

```
(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z109_path.py)
```

This also scans every `x<y≤185` with opposite signs at the least lift, which maximizes the slope there, and checks both reciprocals exactly.

## 3. Long traps — statement

**Theorem.** Fix `0<ε<1/3`. Infinitely many primes `p≡1 mod 840` of least nonresidue 73 have a budget `Y≍log p` with all the following properties:

* No Type I payment anywhere at reduced endpoint budgets ≤Y, and no Type II with **both** coprime endpoints ≤Y in the convention of z102 §12.
* There are `≫Y^ε` consecutive unpaid fresh maxima `(a_i,b_i,d_i,4)`. From each `b_i` there is no step (1) through Y. From the `a_i` there is a **single common simple cycle**, alternating between these vertices and an equally large set of other vertices. Its cyclic order need not be the fresh order. Every cycle vertex has exactly one continuation through Y even allowing **all** `m,l` of (1). Each uses `m=1,l=0`, all cycle labels are distinct and every edge joins opposite signs.
* At every position, `0<|h|≪Y^{1/2+ε}` although all vertices are `≍Y`. No position permits (2) with **any** `t≤√Y` or `t=e^j, 1≤j≤Y^{1/5}`, even if the new endpoint is allowed to be arbitrarily large.

Inputs: z99 §3's sterile point π (z86 `WILD` §4 construction relative to ET Prop. 1.9 and z80 `R17_WALK` with its dependencies), Green–Tao–Ziegler finite-complexity linear equations in primes (as in `notes/z100/MULTIPLE.md` §7, using the theorem itself), Heath-Brown's quadratic large sieve for odd squarefree variables, quadratic reciprocity, Linnik and PNT. The proof adapts z102 §§11–13's CRT and Type II exclusions; the issue is to impose a cycle on the same vertices as the fresh maxima. Selection is before the prime is chosen.

## 4. The rows and the budget proof

Take Y a large integer. Select triples of distinct primes across the whole list,

    .649Y<a<.650Y,   .680Y<b<.681Y,    b=8r−5a,
    a≡5 mod 8,       r≡1 mod 4.                                  (3)

Thus `.490Y<r<.492Y`, `b≡7 mod 8`. Require a,b strictly increasing together. Also choose a cyclic permutation i↦j of the triples with no fixed point. Put `S=a+b`. At each a,b prescribe `p S≡−4` modulo that prime. At each `r_i` prescribe `p a_j≡−1 mod r_i`. These are unit classes. Elsewhere take `p≡π mod 4M²` with `M=lcm(1,…,Y)` divided by all selected primes (all exceed √Y). The remaining modulus includes the lcm through `.48Y`. In particular `p≡1 mod 840`, the least nonresidue is 73 for large p, and `log p≍Y` by PNT and Linnik: p is 1 modulo all the unedited small primes other than 73 and the full modulus has log `O(Y)`.

The prescribed **least** labels are

    Z_a=2a+S/4=a+2r,    Z_b=2b+S/4,    Z_{2r_i}=Z_{r_i}=2r_i+a_j.

Indeed the first two are 3 mod 4 (`S/4=2r−a≡1 mod 4`), the last is 7 mod 8 and smaller than `4r_i`; all have the required residues. Each label exceeds Y, and adding four times its endpoint exceeds `2Y`. Thus (1) through Y forces `m=1,l=0` here. At b, `b+S/4>Y`, and at r, `r+a_j>Y`. At a and 2r the only steps are `a_i→2r_i→a_j`. No two-step return occurs in a cycle of length greater than two. In particular any primitive payment using a selected prime is impossible: its endpoint must be one of a,b,r,2r, and both directions with the same label would have to be available. If neither endpoint uses a selected prime, the polynomial-triple contradiction through π in z99 §3 applies (`4xy|4M²`). This proves the Type I exclusion.

The actual rows `(a,b,d,4)` have `d=(p S/4+1)/(ab)≡2 mod 4`, a positive p-unit below p. Their signs are opposite since `χ(ab)=(−4/a)(−4/b)(b/a)(a/b)=−1`. For the fresh assertion, up to the largest selected b consider any maximizing fresh row with `x/n≥min_i a_i/4`. It must have `n≤4`; by z102 §1 and nonpayment it has `n=4`. Its coprime endpoints are odd with sum divisible by 4, both in `[.649Y,.681Y]`. A selected prime in an endpoint must be a or b itself, and forces its exact partner by `p(x+y)≡−4` there and the interval length. Otherwise at least one endpoint avoids 73, and p acts as 1 modulo it. At x this forces `x|y+4`, impossible; at y it forces `y=x+4`, contradicting the sum modulo 4. Thus only the selected rows can cross this threshold or increase above it. Their strict order in a,b proves that they really are consecutive fresh maxima.

To alternate signs on the cycle, note

    χ(a_i)=−(r_i/a_i),    χ(2r_i)=(r_i/a_j).

It suffices to keep the diagonal and successor symbols all equal to one common sign σ. For (2), a vertex x=a has even predecessor so cannot pass the congruence. At `x=2r_i` it requires

    a_i t a_j ≡ 1 mod r_i.                                      (4)

These are the constraints to enforce in building the cycle.

## 5. Selecting many ordered rows without Type II conflicts

A Type II test with reduced endpoints A,B through Y needs `k|A+B, 4AB|p+k, (A,B)=1, k>0` (z102 §12). If neither endpoint uses a selected prime it is excluded by π, via the polynomial triple in that section. Otherwise orient a relevant endpoint as A. We first prevent **all** tests using a or b, so only A equal to r or 2r needs separate attention later.

There are `≫Y²/log³ Y` triples (3) by the finite-complexity prime theorem on the fixed open region in the two free variables `a=8u+5,r=4v+1`. The forms are pairwise nonparallel; oddness is built in, and at odd primes one may take `a=r=1` locally except at 3 where `a=1,r=−1` works. Set `δ=ε/8`.

For A=a or b, `k S≡4 mod A`, `1≤k≤2Y`. For fixed A and k this fixes the partner modulo A and hence uniquely in its interval. Delete all triples allowing such a k up to `Y^{1−δ}`; the cost is `O(Y^{2−δ})`.

If B uses no selected prime then `B=73^v B₀` with `B₀|k+1`. For fixed A and `k>√Y` we have `f=(A+B)/k≤2√Y` and `B₀|A+f`. Thus by the divisor bound there are `Y^{1/2+o(1)}` possibilities for B and k per A, including the `≤√Y` small k when counting k only. Delete these partners whether or not B will eventually be unedited. The very same bound applies at A=r or 2r later, with k fixing the successor a uniquely by `k a≡1 mod r`.

Within one triple, the test using A,B=a,b would require `ab|(a−b)²−4f`, strictly between zero and ab for large Y. For A=a or b and `B=m r, m=1,2`, we have `f≤2Y^δ`. At A=a, reducing `f k=A+m r` and `k S≡4` gives `8m r²≡4f mod a`; at A=b it gives `8m r²≡20f mod b`. These delete `O(Y^{1+δ})` triples in total, by at most two roots per fixed A,m,f and the short r interval.

On the surviving triples fix the more frequent σ for `(r/a)`. Partition the (a,b) region into squares of side `Y^{1/2+ε}`. Some square has `≫Y^{1+2ε}/log³Y` such triples. Some diagonal `b−a=constant` in it contains `≫Y^{1/2+ε}/log³Y`. Along it a,b,r all strictly increase, so no selected prime is repeated. For each of its triples and A=a or b there are `O(1)` k in the residue class through `2Y`, hence `O(Y^δ)` possible B via f. Draw an edge to any other triple whose selected prime could occur in such a B (a,b,r or 2r). This uses no information about the eventual successor of that other triple. The graph has average degree `O(Y^δ)`, so by the independent-set bound we can retain exactly

    N=⌊Y^{1/2+3ε/4}⌋

triples with no such conflicts. All deletions remain valid after further thinning, because the case of B avoiding the final selected primes was handled independently.

## 6. Closing the cycle without creating an exit

Use directed edges `i→j, i≠j`, whenever `(r_i/a_j)=σ`. Every two subsets of indices each of size `≫N` have edge density `1/2+o(1)` between them, even if they overlap. Indeed Heath-Brown's inequality bounds the bilinear symbol sum by `≪ Y^{1/2+o(1)} N` after Cauchy–Schwarz, since both prime lists have distinct entries `≤Y`. Loops cost `O(N)`.

Make the following deletions costing `o(N²)` edges in total:

* For (4), per source i remove the possible j for `t≤√Y` (at most one per t), and for `t=(2r_i+a_j)^l` with `1≤l≤Y^{1/5}` (at most `l+1` roots per l).
* For Type II at `A=m r_i, m=1,2`, put `β=1/2+ε/2`. Remove j allowing `k a_j≡1 mod r_i` with `k≤Y^β`, or allowing B with no selected prime as counted in §5. This costs `O(Y^β+Y^{1/2+o(1)})` per source.
* Now `f≤2Y^{1−β}`. For `B=m′ r_j, m′=1,2`, a necessary condition is `r_i | m′ a_j r_j−f`. For fixed j,m′,f this positive integer is `O(Y²)` and has only boundedly many prime factors in the r interval. Delete these `O(N Y^{1−β})` edges as well. A second occurrence of `r_i` itself is excluded by coprimality.

It remains to prevent a test with `B=m′ r_l` at a third retained index l. Each edge has `O(1)` possible k and hence `O(Y^{1−β})` possibilities for B, each identifying at most one l. Mark the resulting forbidden triples `(i,j,l)`. Also mark coincidences among the labels `a_i+2r_i` and `2r_i+a_j`. The former are strictly increasing. An edge label cannot equal a former label at one of its own two indices, and at most one other index can supply that value. Two edge labels sharing a source or a target cannot agree unless identical edges. Reverse edges will not be used together. For two remaining edges with equal label, any three free indices determine the fourth; with one shared index, two free indices determine the third by strict monotonicity of the lists (in the chain `2r_i+a_j=2r_j+a_l` fix i,j). Thus there are `O(N²)` label conflicts on triples and `O(N³)` on quadruples.

Take a uniform subset of `M₁=⌊Y^ε⌋` indices. The expected number of surviving conflicts is

    ≪ M₁³ Y^{1−β}/N + M₁⁴/N = o(M₁²).

Before sampling, all but `o(N)` indices have outdegree at least `N/3` by the subset density and the edge deletion bound. In the sample all but `o(M₁)` have outdegree at least `M₁/4` with probability tending to one (conditional on membership the neighbor count has hypergeometric variance `O(M₁)`; use Chebyshev and Markov). Choose both properties simultaneously, and delete an implicated directed edge for each surviving conflict. Only `o(M₁)` vertices now have outdegree below `M₁/5`; discard those vertices. The remainder has minimum outdegree at least `M₁/6`, hence a simple directed cycle of at least that length by looking at the last vertex of a longest simple directed path. Keep only the indices on this cycle.

This proves all selection claims. By `8r=5a+b`, each two-step error is one quarter of a nonzero difference between a's or between doubled r's varying in intervals of length `O(Y^{1/2+ε})`, giving the asserted bound. ∎

**Decision.** Exact recurrence of the orbit, even with uniformly small relative two-step errors and actual fresh sources, need not activate any return in the entire initial budget. The complementary jump in §2 can use more budget and solves the test input, but its stated multiplier ranges also fail simultaneously on the constructed cycle. Outside these ranges the remaining test in (2) is a divisor class of `(px+1)/v`. Nothing here prevents a payment later on the full path or a Type II exit using larger reduced endpoints.
