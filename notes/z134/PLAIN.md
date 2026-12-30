# PLAIN — prescribing which carries actually pay

## §0

Result: On any `K≤T^(1/7)` different carries in `[T,2T]`, one can independently switch all positive Type II solutions on or off, while every carry has arbitrarily many inverse pairs of the required negative character. On switch-on we prescribe the exact number `2^b` (any `b≥1`) and the gcd of the two p-slots after removing p. No new solution is obtained by *any* positive lifts of any of the negative pairs.  
Label: PROVED (§§1–4, elementary, quadratic reciprocity, Dirichlet, Mertens, divisor bound and Bombieri–Vinogradov, using the bin sieve of [z132 FORCE §4.2](../z132/FORCE.md)); §5 prefix extension only CONDITIONAL on affine Dickson.  
Scope: Infinitely many soluble primes per sufficiently large T and fixed data, not a prime-uniform construction of a solution. In particular we do **not** fill or rule out an initial interval of arbitrary length unconditionally. No proof of ES. No priority claim.  
Review: none.  
Triage: BARRIER-SCOPED (positive lifts from signed inverse pairs).  
STATUS delta: none.

## 1. The target, and how far changing representatives can go

Fix a prime `p≡1 mod 8`. At a **carry** d take unordered pairs of positive integers

    F F′ = N_d := 1+4pd,       F=4A−1,   F′=4B−1,   (F/p)=−1.          (1)

The sign is the same at both ends; here and below it means the Legendre symbol, **not** a negative denominator. The test for payment is

    d | A²   ⇔   F ≡ −1 mod M_d,       M_d=4R_d,   R_d=∏_{ℓ^v∥d} ℓ^⌈v/2⌉.   (2)

The other end then passes too: `N_d≡1 mod M_d`. This is [z133 CRUX §1](../z133/CRUX.md) (its **F** is our **d**); see also [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md). Indeed `FB=A+pd` and `(F,d)=1`, so `d|A²` iff `d|AB`; the actual triple is

    AB/d,   pA,   pB.                                                (3)

Conversely every Type II triple gives such a pair and passes: write `x,pA,pB`; then `x(A+B)=(4x−p)AB` with `(4x−p,x)=1`, so `d=AB/x` is integral and (1) follows. Each prime dividing A has Jacobi symbol +1 modulo F, by reciprocity and the supplement at two. Thus `(d/F)=1` by (2), and `(F/p)=(p/F)=(−d/F)=−1`. This gives the sign requirement even for composite F. A Type I triple cannot contain `pA` since it would require `p|4A−1`.

A hit at any d suffices. My attempted shortcut was to use the abundance of actual inverse pairs (1) and choose positive representatives of the two modular classes *after* obtaining the sign. Here is a sharp limit on that step.

**Lemma.** Suppose `A,B<p`. A solution with p-slots `p(A+ip),p(B+jp)` for integers `i,j≥0` has `ij=0`: otherwise the third reciprocal exceeds `3/p`, but more precisely the smaller of the two reduced p-slots is at most `(p+3)/6`, since `x≥(p+3)/4` implies `1/(A+ip)+1/(B+jp)≥12/(p+3)`. With `i=0`, the necessary and sufficient test is `d+jF|A²`. If `j>0` and `j≠d` this requires

    A ≤ (d−1)(d−2)/4.                                               (4)

If `j=d`, it requires exactly `4d|A`, so the original pair already pays.

Indeed (1) just changes d to `d+jF`. From `d+jF | A²` we get `d+jF | (d−j)²` by reducing `4jA`. For `j>d`, the inequality `d+jF≤A²` gives `j<A`, but then `(j−d)²<jF`. For `0<j<d`, `4jA≤(d−j)(d−j−1)`, proving (4). The same proof applies with the ends reversed. In fact keeping even one of the slots `pA,pB` forces the other modulo p by (1).

**Sharpness on misses.** Take any `d≡2 mod 420`, `d>2`, `A=(d−1)(d−2)/4`, `F=d²−3d+1`. Then `(F,840d)=1`. Take arbitrarily large primes `p≡1 mod 840`, `4pd≡−1 mod F` by Dirichlet. Here `F>d`, so `B=(A+pd)/F<p` for large p. The sign follows from `d+F=(d−1)²` by reciprocity. We have `d∤A²` since `(d,A)|2` and `d>4`, but `d+F|A²`: the first positive lift pays at equality in (4).

## 2. Simultaneous separation

**Theorem.** For every sufficiently large integer T choose any `K≥1` distinct integers `d∈[T,2T]` forming a set S with `K≤T^(1/7)`. At each d fix independently

* a bit `ε_d` and an integer `b_d≥1`;
* if `ε_d=1`, any integer `G_d|d` with `d|G_d²`.

Fix any lower bound H on the least nonresidue and the labels. There are infinitely many primes `p≡1 mod 840` satisfying ★, with least nonresidue above H and all the following properties simultaneously:

1. At every selected d there are at least `2^{b_d}` pairs (1). **Every** pair (1) there has `max(H,d²)<A,B<p`, including pairs not supplied by the construction.
2. There are **exactly** `ε_d 2^{b_d}` unordered Type II triples of carry d. Each has `(A,B)=G_d` if the bit is one. All their p-slots are distinct even across d, and they have distinct p-free slots.
3. Starting from any of the pairs in item 1, allowing **all** positive lifts modulo p of both A and B gives no further hits.

All parameters precede p. In particular the block may be consecutive. For `G_d=d` these are ★ hits at `C=d` (in the notation `p=4Cuv−u−v`). For `G_d<d` they are not ★ triples: a ★ triple has reduced p-slots `Cu,Cv` with gcd C, since a common prime of u and v would divide p and `u,v<p`. This choice is available at every non-squarefree d. The same proof works for `K≤T^θ` with any fixed `θ<1/6`, or `θ<1/3` if all d are squarefree.

**Distinctions.** Carry d orders the *products* in (1), not either label, the seven periods or the determinant `(rs−1)/q` of [z111 MIRROR §18](../z111/MIRROR.md). Compare the prescribed initial determinant obstruction in [z126 WILD §§1,6–9](../z126/WILD.md), [z133 CONTRARY §§5–7](../z133/CONTRARY.md) (remote divisors of `ap+b` under Dickson; unconditional two-sided rough support in its sieve), and the least-period and HJ obstructions in [z79 WILD_ES §§8–9](../z79/WILD_ES.md). Neither the sign nor the slot test is new. The point here is exact programming of positive counts **after testing the entire divisor sets**, including splittings of the still-uncontrolled rough parts on *both* sides, with unbounded sign supply on the very same carries. The sieve step concerns selected counterexamples to a method, not a typical-input estimate used to infer a solution at a prescribed prime.
