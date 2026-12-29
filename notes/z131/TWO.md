# TWO — a forced second transfer at an unrestricted minimum

## §0

Result: Relative to Dirichlet GRH and CORREL's adaptation of Hughes v1, at every sufficiently large prime in the six Mordell classes at least `X L^(−.2222)` distinct b admit **two successive whole-debt transfers between three selected levels**, strictly decreasing the unrestricted minimum at each step. A further step is conditional on Jacobi tests.

Label: PROVED relative to the six z131 inputs below including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), Hughes arXiv:2612.15815v1 (unrefereed) **as adapted in CORREL §2**, and their stated dependencies. Inheritance uses [HEIR](../z130/HEIR.md) §§2–3 as rescaled in [TWIST](../z130/TWIST.md) §4 at `a0563abc2`. No effective onset. Deductions not formalized.

Scope: At fixed p, jointly constructed direct levels. At each level minimize over both types, all lifts and all credits, **not** over levels. A displayed minimizer pays the preceding debt; this is not required of every minimizer. No compactness, no cumulative credit, no fixed-state transition. All three debts remain `p^(.05+o(1))`. No third sign or ES solution is asserted. Numerically vacuous: filling the blocks in §2 already needs `w>1.66·10⁶`, and `exp(L^(1−η))<X^(1/w²)` requires `exp(ηw)>20w²`, so here `w>3·10⁷` is necessary in that regime.

Review: Independent Opus [A](../../data/z131/xreview/REVIEW_TWO_OPUS.md) `172fcc2c1` and [B](../../data/z131/xreview/REVIEW_TWO_OPUSB.md) `04e0a17d9`, ACCEPT-WITH-FIXES at `1f084f40f`, checked the assembly and arithmetic against its inputs, not a reproof of the analytic inputs. The input steps used have separate Opus ACCEPT-WITH-FIXES reviews: DENSE `a3aeb2754`, COUNT `71c12f81c`, FLIP `169a9ec56` plus its F-only variant `a5860798a`, DUAL `332c183b7`, CORREL `0d09c415b` and `0d4bcec86` among others, COVER `2708dcfcf`. See each §0 for exact pins and coverage. Post-review edits not independently re-audited here.

Triage: NULL for STATUS (pointwise partial descent); update FRONTIER §7's question about the second move.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in class 3 mod 4 at launch; the p-twist in CORREL would lose the nonprincipal character and the required negative bit fails.|
|F2 numerator eight|4 is a square and `4bs−1` gives the precise product parity for the lifting step. No extra even-factor requirement or prediction at 131,241.|
|F3 composites|Prime p used for the sign projections, gcds and locks; no prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, even near squares, is auxiliary with p fixed. Large counts are of **unpaid** states; no control at the last tied divisor is inferred. This is not a two-shift bound on z129 BIT's sparse Ω. We change both the launch population and the statistic used for the signs.

## 1. Statement

Let `p` be prime in `{1,121,169,289,361,529} mod 840`. At a direct level `0<k<p`, `k≡3 mod 4`, put `x=(p+k)/4`. Minimize the debt for

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

All coordinates are positive integers. Debt one would suffice for ES. Put `L=log p, w=log L, X=p^.05, S=⌊L^.36⌋, Y=X L^(−.01)`.

**Theorem.** For sufficiently large p at least `X L^(−.2222)` distinct b in `(X,2X)` have three direct levels with Type II lifts attaining the unrestricted minima, with the following (credit, debt):

    (1,H) → (H,b) → (bs,c),        H>4b,       Y<c<2Y.                 (1)

For each b we may first fix the first two levels and H, then choose s in a set of `≥L^.238` distinct integers in `[1,S]`. At **each** such s, the bit `(4bs−1|p)` is negative. In `(Y,2Y)` we may prescribe c modulo any `D≤L^.005` coprime to `4bs−1`, and even choose c inside any open subinterval of length `Y L^(−.004)` there with that prescription. The levels and minimizing lifts have

    k₀=(p+4H²)/t,          G₀=1,   u₀=H,
    k₁=(p+4H²b²)/m,       G₁=1,   u₁=Hb,
    k₂=(p+4g u₂²)/n,      G₂=g,   u₂=(bs/g)c,
    m=4H−1,     n=4bs−1,    t a split prime in (L⁸,L¹⁶],

where g is a squarefree divisor of b. Different choices are not claimed to give disjoint levels across b. The second strict drop has factor `>L^.01/2`; neither k nor the price is the quantity claimed to decrease. No extension of the earlier claim to **all** arrivals is intended. Compare [DUAL](DUAL.md) §5: a different parameter choice gives larger drops, with fewer guaranteed b and smaller prescribed moduli.

## 2. Combining the estimates without an independence assumption

Fix `η=10^(−6)`, `N=10⁶`, equal block widths `(1−η)/N`. Put `M=[L²⁰,exp(L^{1−η})]`; `ω_M` counts distinct primes in this interval. Write `I(z)=1−z+z log z`, `I(.55)=.121189…`. For `F=b²+4p`, W(b) is the maximum over dyads `(y,2y]` of the number of squarefree divisors P of F there, supported in M with exactly `⌊.60(1−η)w/N⌋` primes in each of the N blocks of `(log log r)/w ∈[0,1−η]`. Use normalized mass `ν(E)=X⁻¹∑_{b∈E} W(b)`. All the inputs below use `B=1`. The pins name the versions used to assemble the proof.

1. [DENSE](DENSE.md) §§1–3 `76f61b8d4` gives a population A of first drops as in (1), with `32X<m=Pq≤64X` and q prime. It has `ν(A)≥L^−.09351` by its **unrounded** exponent. [COUNT](COUNT.md) §1 `e3bf33684` uses [FLIP](FLIP.md) §3.1 `56f6ae5e3` (F-only local divisor moment) to give two conversion rules. An arbitrary set of size at most `X L^−.233` costs `O(L^−.0980)` in ν. After deleting `O(L^−.09355)` in ν one still has at least `X L^−.2222` distinct arrivals by COUNT (3) with B=1.
2. [CORREL](CORREL.md) §5 (4a) `032665d07` gives, for each b outside `O(X L^−.233)` exceptions, at least `S L^(−I(.55))` choices of s with

       (n/p)=−1,    ω_M(n)=⌊.5505w⌋,     ω(n)=(.5505+o(1))w,
       all M-primes of n occurring to exponent one.

   The exact constant in the big-O is harmless: partition into boundedly many sets for COUNT (1). Thus the deleted b cost `O(L^−.0980)`, regardless of first-drop bias. The proof of (4a) uses the profile theorem, not just sign cancellation without the prime-factor restrictions. In particular no passage to a distribution conditional on A is required.
3. By [DUAL](DUAL.md) (1) `43e4c4382`, the total **pair** weight divided by X of bad `(b,s)` with `ω_M(n)≤.551w` and `1≤s≤S` is `≪ S L^(−I(.55)−.11)`. Delete b where at least half the lower bound in step 2 is lost to these pairs. This costs `O(L^−.11)` in ν, a saving of only about `.0165` in the exponent against the guaranteed supply. Each of the remaining s from step 2 that is not bad permits a squarefree product g of the M-primes of b with `−pg` a unit square modulo n: the lone product test is precisely the negative bit. We may select one g now. There are `≥S L^(−I(.55))/2 ≥ L^.238` such s for every remaining b.
4. [COVER](COVER.md) §§2–3 `d0f247406` (inverse multipliers explicit in `34d59edc1`) applies simultaneously with `ρ=.55, γ=.38, K=2` since `.55 log 2>.381` and eventually `⌊.5505w⌋≥⌊.55w⌋`. Delete its exceptional b, of cost `O(L^−.0980)` by COUNT (1). For each remaining choice, `c²≡−4pg mod n` can be met in the desired class and interval:

       D n L^−.38 ≤ 8X L^(.005+.36−.38) = 8X L^−.015 < Y L^−.004.

   The full-circle bound is uniform even though g and s were selected on the basis of b and the signs. The exact exit of COVER §3 gives the last row of (1). In particular `x₂=bs V` with `nV=p+(bs/g)c²`, so `(c,V)=1`. Minimality uses [CHARGE](../z129/CHARGE.md) §3 at `k₂`, **not** at n.

Total deletion is `O(L^−.0980)`, within the second conversion rule of step 1. This proves the theorem. ∎

## 3. The next step is again a sign question

**Conditional reduction (sketch, relative also to TWIST §4).** After choosing b,s,n and g, choose the bank afresh. Replace TWIST's initial divisibility `M′₁|B` by §2 step 4 above. Take the first stage of TWIST §4 with `L′=w`, `w′=log w` and `X′₁=Y`. We may avoid all primes of n in the bank. Indeed only `O(w)` primes are forbidden by step 2, costing `o(1)` in each of the sampling means on primes of size `w⁴⁰`, and still leaving sufficient primes of size `w³⁰`. The bank construction and its union bounds therefore work without change. Its first modulus has log `O(w^.8(log w)⁴)=o(w)` and is coprime to n, hence is allowed as D. The proof of TWIST §4 uses no condition on the absolute scale Y other than the displayed lock estimates and that all subsequent scales stay `p^(.05+o(1))`, which still holds.

Thus for `⌊.04 log w/log log w⌋` additional adaptive stages one can arrange that, given the current debt h, a multiplier `1≤j≤⌊(log w)²⌋` will pay h and strictly decrease the minimum **if** at `N′=4h j−1` one has

    (−p/f)=1    for every squarefree f|N′ on which (r/f)=1 for all primes r|h j.

By HEIR §3 this condition is equivalent to existence of any Type II lift at the complementary label N′. It need not reduce to the product bit. No such favorable multiplier has been forced for the third drop. Even passage of every test only decreases the log debt by `O(w^.8)` beyond (1). No payment at debt one follows. In particular rerunning §2 steps 2–4 at c would need a sufficiently dense supply of second arrivals or a new estimate controlling selection bias. There is no bound here on how many of the b can lead to the same c.
