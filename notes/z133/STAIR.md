# STAIR — an almost consecutive paid path with no internal shortcut

## §0

Result: Infinitely many primes `p≡1 (840)` with least quadratic nonresidue `≫log p` admit, on selected direct levels, a path of `≫log p/log log p` strict whole transfers at unrestricted minima down to one. The list visits almost every integer between one and its top. Even changing the minimizers cannot skip a vertex using only these levels.

Label: PROVED relative to Bombieri–Vinogradov, the lower-bound linear sieve, Linnik’s least-prime theorem, classical prime estimates and the elementary [CHARGE](../z129/CHARGE.md) §3 lock. Internal only.

Scope: We choose p **last**. The terminal congruence alone pays. The no-shortcut statement concerns strictly decreasing transfers **within the selected levels**, not a lower bound for ES or a restriction on exits elsewhere. It is not a bound for unrestricted path lengths in general.

Review: Independent hostile cross-lab [Opus](../../data/z133/xreview/REVIEW_STAIR_OPUS.md) `a5a2eb3b1`, ACCEPT-WITH-FIXES at `2c16bb537`. All sections by hand, toy path through 12, no reproof of the external inputs. Wording fixes below not re-audited.

Triage: METHOD-CX (shortcuts within a given paid path).

STATUS delta: none.

## 1. Statement and comparison

Use [CHARGE](../z129/CHARGE.md) §§1,3: at `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. A direct lift has `G|x`, `k|T+4Gu²` for `T=1` or `p` (types I and II), `d=(u,x/G)`, credit `Gd` and debt `u/d`, all positive integers. A vertex is a level, labelled by the minimum debt over **all** lifts of both types; an edge from a larger to a smaller label exists exactly when the former divides the credit of some minimizer at the latter. We take the induced graph on our selected vertices. There is no requirement that previous credits or denominators survive.

For every sufficiently large integer N there exist a prime p, `log p ≍ N log N`, and one distinct level for each debt in a set

    {1,6} ⊆ S ⊆ {1} ∪ [6,N],     |S| = N−o(N),

such that this graph is **exactly** the path in decreasing order. Moreover `p≡1 mod lcm(1,…,⌊N log N⌋)` and each chosen lift is Type II with coefficient one. Every nonterminal minimizer is unique and the corresponding first denominator x has no ES completion. All the nonterminal complementary labels `n=(p+4u²)/k` are distinct primes `≤3N^100`. The terminal label can be taken `exp(O(N))`, still `p^o(1)`.

Compare [SIGN](../z129/SIGN.md) §5 for the prime-label formula and much broader, not necessarily paid, supply. The almost-all paid chains of [PUSH](../z132/PUSH.md) §§5–6 instead allow an immediate jump from every larger debt to one. Even a very dense interval of successive minima does not force such a jump here. We have not made finding the terminal vertex any easier when p is prescribed.

|Screen|Where|
|---|---|
|F1 odd squares|At each planted prime label `n≡3 (4)` we require `4p≡−y² (n)` with y a unit, ruling out squares.|
|F2 numerator eight|The construction uses 4 literally, not a numerator-uniform test. No implication at 8/131 or 8/241.|
|F3 composites|Primality and progression choices; no prediction for general composites.|
|F4 restricted|Not for fixed test primes or fixed finite menus. We solve the divisor condition at a selected payment by design, not by an average over p or by inferring it from a smaller quotient.|

## 2. A prime label with a specified small part

For all but `o(N)` integers `7≤a≤N` there is a prime

    n=4F−1 in (X/2,X],    F=aM,    X=N^100,    P⁻(M)>N.          (1)

In particular these n are distinct for distinct a: the part of F on primes through N, with multiplicities, is exactly a. The labels can be chosen **before** knowing which lower debt they will carry.

Indeed, for fixed a take the multiset of `(n+1)/(4a)` for primes n in the interval with `n≡−1 (4a)`. To count multiples of squarefree d its main term is `A_a g_a(d)` with

    A_a=(li(X)−li(X/2))/φ(4a),     g_a(d)=φ(4a)/φ(4ad).

The local densities are `1/r` at primes dividing `4a` and `1/(r−1)` otherwise. These obey the dimension-one sieve product bound uniformly by Mertens (the modification at odd r costs `1+O(1/r²)` relative to `1/r`); the product of `1−g_a(r)` through N is `≍1/log N`. Apply the lower-bound linear sieve with cut `N+1/2` and level `N^10`. Its main lower bound is `≫ A_a/log N`, with absolute constants since the sieve parameter tends to 10. Its error is bounded by the sum of absolute remainders for `d≤N^10`.

Let `E(q)` denote the maximal absolute progression error in that interval over reduced classes mod q with the li main term. Summing errors over a costs at most

    ∑_{q≤4N^11} τ(q) E(q) ≪_B X/(log X)^B

for arbitrary fixed B: Cauchy, Bombieri–Vinogradov with an arbitrarily large saving, and `E(q)≪X τ(q)/q` by counting integers and bounding `q/φ(q)≤τ(q)`, with `∑_{q≤X} τ(q)^3/q ≪ (log X)^8` by the Euler product. Since `A_a/log N ≫ X/(N log² N)`, at most `O_B(N log² N/(log X)^B)` values of a fail (1).

## 3. Planting the terminal level and then p

Write `T=⌊N log N⌋`. For the terminal debt 1 use a separate prime `n=4F−1`, `F=6M`. Require

    (M, ∏_{r≤N prime} r)=1,      (1+F, ∏_{r≤N prime} r)=1,      n>X.

To see this, specify M at each prime `r≤N`, avoiding zeros of `M,1+6M,24M−1`. At 2 and 3 only the first matters; at each other r at most three residues are forbidden. Also impose `M≡0 (R)` at a prime `X<R≤2X`. These prescriptions on M make one reduced class for n modulo `24R∏_{r≤N prime}r`. Linnik supplies a prime n in it of size `exp(O(N))`; necessarily `n≥24R−1`.

This explains skipping 2 through 5: at the terminal label we want both `1+F` and `4F−1` to be units at 2 and 3. This forces `6|F`, so we take 6 as the previous debt. Take S to consist of 1, 6 and all the successful a of §2. For each `y∈S` below its maximum, use the label of the **next larger** member a, with the terminal choice for `a=6`. For the maximum debt use an extra prime label `n∈(2X,3X]`, `n≡3 (4)` by fixed-progression PNT, and again `F=(n+1)/4`. In every case write `n_y,F_y` for the label and F used **at y**. The moduli below are pairwise coprime; prescribe

    p≡1 mod lcm(1,…,T),       4p≡−y² mod n_y   (y∈S).

All classes are reduced. The log of the product modulus is `O(N log N)`; Linnik gives a prime p with this upper bound for `log p`. Also `log p≥log lcm(1,…,T)∼T`. This implies the asserted least nonresidue bound by reciprocity and the supplement at 2; in particular this is not a construction with one fixed small nonsquare.

## 4. Checking all minimizers and all edges

At each y drop the subscript from `n,F` and put

    u=F y,     k=(p+4u²)/n,     x=(p+k)/4=F V,     V=(p+F y²)/n.

Both divisions by n are exact since `4F≡1 (n)` and `4p≡−y² (n)`. All `n,F,y,u=p^o(1)` uniformly, so `k≡3 (4)` is direct and `k=p^{1−o(1)}`. Also `(Fy,V)=1` by the displayed identity for `nV` and `p>Fy`. Thus `G=1` gives a Type II lift with gcd and credit F, debt y. The levels are distinct, since equal k would divide a difference of two `4u²` of size `p^o(1)` and then the labels n would coincide.

For `y>1` both inequalities in [CHARGE](../z129/CHARGE.md) §3 (2) hold since `x/k=p^o(1)` and `R=u²=p^o(1)`. It gives the unrestricted minimum y, no completion at x, and for every minimizer coefficient `b²`, root `u/b`, gcd `F/b` and credit `bF`. Thus `b|F` and `bF|x`, forcing `b|V`, hence `b=1`. At the terminal level the displayed lift already has debt one: explicitly `4/p=1/(F V)+1/(p F)+1/(p V)` since `4FV=p+F+V`.

For any larger debt `j∈S` and a nonterminal y below the top, `j|F_y` iff `j|a` by (1). For `y=1` even the full x has small-prime part exactly 6 through N: `V` is a unit at every such prime by `nV=p+F` and §3. Every credit divides x. In either case the only possible larger j is the immediate predecessor a in descending order, and the exhibited F is divisible by a. This proves both the path and the absence of other decreasing edges. ∎
