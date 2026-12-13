## §0
Result: A reciprocal Pell identity obstructs linked Type I and II shifts at the same prime, but genuine late hits of both kinds survive; power-scale pairs usually defeat even the combined quadratic-character and common-valuation screen below. Label: PROVED (scoped statements, rel. Weil, PNT, Mertens and for the interval step Dirichlet GRH as specified); EVIDENCE (single-lane replay)
Scope: Standard integers, prime p in the six hard classes, no assumption of a visible witness. No counterexample, no global lower bound, no claim of exhaustively solving a large input.
Review: none
Triage: NULL
STATUS delta: none

## 1. Bridge and attack

The all-negative-seed projection (`notes/z89/OBSTRUCT.md` §11) can discard Type II **only after every test fails**. It still leaves Type I, in particular `k=4x−p>2√(pd)` at the least denominator x with the restrictions there. I keep both types, including that tail. In z84 `GEOM_LATTICE` Thm 1 notation (rename its last Type II factor t), write

* I: `(ebd,etd,pebt)`, `k=4ebd−p`, `kt=pb+d`, `kH=4eb²+1`, `dH=b+t`;
* II: `(ebt,pebf,petf)`, `A=4efb−1`, `At=pf+b`, `j=4ebt−p`, `jf=b+t`.

Thus try **one obstruction with two targets** on the same integer. For coprime `0<u,v<p` let `N=vp+u`, `T=4uv`. For `r|N`, `t=N/r`,

    r ≡ −p mod T    →   I  with (d,b,e)=(u,v,(p+r)/T)
    r ≡ −1 mod T    →   II with (b,f,e)=(u,v,(1+r)/T).

These are exact by multiplication. Conversely take normalized triples with `(b,t)=1` and `b≤t`; then `(b,d)=1` in I and `(b,f)=1` in II. The first denominator is least, so `ebd` or `ebt` is at most `3p/4`; also `f=(b+t)/j≤2t/3<p`. Thus a prime killing **both** targets for **all** these pairs disproves ordinary ES. This is bookkeeping, not the new step. In particular at 200041 the hidden triple is `(u,v,r)=(1,719,4155)` on I; there is no license to skip the first target.

## 2. Reciprocal generation and falsifier

A square offset's clean levels (`NEAR_SQUARE.md` §4; `notes/z81/GAP_ES.md` §4) treat `p+k` and `kp+1` asymmetrically. Instead require a square **reciprocal** pencil `F(p)=a(p²+1)+Bp=Z²`. Then for *both* `N=vp+u` and its swap every odd prime factor ℓ sees

    W(u,v)=a(u²+v²)−Buv ≡ (vZ)² mod ℓ    (swap v to u on the swap).

If `W=−c s²`, `c|uv`, `(s,N)=1`, `(c/p)=1`, both targets die: on units r, the quadratic character `(−c/r)` has period dividing `4uv`, takes −1 at −1 and −p by reciprocity, but +1 on every odd divisor. At `u=k≡3 mod 4, v=1, c=k`, this also kills the full opposite-divisor tests on `X_k=(p+k)/4` and `Y_k=(pk+1)/4`: all their prime factors have Jacobi +1 modulo k (including 2 if present since then k≡7 mod 8); p is positive in character too. So no splitting after `1/X_k`, or at the Y level. No factorization assumption on a shifted prime tail.

Reverse the equations `B−a(k+1/k)=s_k²` for `k=1,3,7` plus `B+2a=Z₀²` to start at `p₀=1`. One integral choice is `a=210, B=1789`, `s=(37,33,17), Z₀=−47`. Multiply `420p+1789+2Z√210` by `1681+116√210` (norm one) at each step. The tenth term is the prime

    185987475332369696139957232601897881 ≡ 1 mod 840.

The gcd exceptions are absent. But I hits at `e=79, b=2, k=23`; and forcing the early failures did **not** make the large gaps safe:

* II: `(u,v,r)=(1,45,179)` gives `j=(p+4)/179`;
* I: `(u,v)=(3,7)`, `H=55`, `t=158`, `e=(55p+1)/(4·7·158)` gives `k=8239951438775872613795573596286615`.

Both gaps are linear at this scale. The latter is not asserted hidden. `scripts/z101_obstruction.py` checks the Pell step, full Lucas primality certificate (trial-divided factors of p−1), exceptional gcds and exact fractions. This leaf is dead regardless of later tests.

## 3. Can the tree pay for new failures before the period grows?

Here is a stress test allowing the identities and valuation primes to be chosen **after seeing p**. It targets the following compression: project a collection of identities onto divisor characters as in §2, replace the exact product test by congruences, known valuations and interval bounds, then try to certify *both* misses. The key distinction is between keeping the identities themselves and keeping only their implications for two whole factors. I can defeat the latter, not the former.

**Row lemma (PROVED rel. PNT and the Weil complete multiplicative character sum bound).** Take `U=p^.03`, and all coprime pairs `u,v ∈ [U,2U]`. Let integer polynomials `F_i` be chosen with `F_i(p)=z_i²>0`,

    J = #polynomials ≤ (log₂ p)/200     (log₂ here is base 2),
    ∑ deg F_i ≤ C log p,    ∏ ||F_i||₁ ≤ p^C

for fixed C. Define `H_i=v^(2 ceil(deg F_i/2)) F_i(−u/v)`. For actual odd divisors of N coprime to `H_i` the Jacobi symbol `(H_i/r)` must be +1 by the same square calculation as §2. Let L be the lcm of T and the conductors of the quadratic characters of the nonzero `H_i` (Kronecker symbols of their signed squarefree kernels on odd units). For **all but o(U²)** pairs, no `H_i` vanishes and **each** target lifts to a unit class modulo L on which **all** the characters equal +1. Uniform over the choices. Thus *even with no size limit on L*, the simultaneous character tests usually cannot certify a miss. This is a count over tests at the fixed p, not an estimate of ES solution counts.

*Proof.* Vanishings cost `O(U log p)` by fixing v. The map of unit groups modulo L onto that modulo T is surjective. A target fibre misses the joint kernel only if a product character descends to T and takes value −1 on that target: separate the image of the fibre from the identity by a linear functional over `𝔽₂`. For the corresponding homogeneous product H, every odd prime in its signed squarefree kernel must then divide uv (otherwise vary just that prime by CRT). Write

    H(u,v) = u^a v^b G(u,v),    G(0,1) G(1,0) ≠ 0.

Hence the absolute squarefree kernel of `G(u,v)` is supported on `2 G(0,1) G(1,0)`, since u,v are coprime. There are `p^o(1)` possible signed squarefree kernels by the divisor bound. If G is a scalar times a square over the rationals, a,b have equal parity (total degree even). For both even the scalar is a positive rational square by evaluating at `(−p,1)`; the character cannot separate. For both odd, the scalar has squareclass `−p`, impossible since `p∤2uv`. This is where a genuine prime, not a square input, matters.

Otherwise fix v and a possible kernel c. For primes q in `[P,2P]`, `P=U^(1/3)`, discard those dividing `2cv` or spoiling the nonsquare shape of `G(X,1)` modulo q. Only `O_C((log p)^O(1))` disappear: by Gauss's lemma factor `G(X,1)` as an integer content times a square times a nonconstant squarefree polynomial; exclude primes of the content, leading coefficients and the latter discriminant. Factor coefficients have polylogarithmic bit length by the Cauchy root bound and degree `O_C(log p)`, and so does the discriminant by its determinant. Homogeneity and `q∤v` preserve the shape for `G(X,v)`. If `G(u,v)=c·square≠0`, the sum of `(c G(u,v)/q)` over these primes is `≫P/log P`, since only polylogarithmically many can divide the nonzero value. In its second moment over u the diagonal costs `O(UP)`; per pair of distinct primes the complete sum modulo their product factors by CRT, hence is `O_C(P log²p)` by Weil, and the final incomplete period costs `O(P²)` trivially. Dividing by the squared lower bound gives

    #u ≪ p^o(1) (U/P + P²) = U^(2/3) p^o(1).

Summing over v, kernels and at most `p^(1/200)` products costs `U^(5/3) p^(1/200+o(1))=o(U²)`. In particular this isn't just the fixed-offset or single-level estimate.

**Prime-interval stress test (PROVED rel. the row lemma and Dirichlet GRH, status per `STATUS.md` §1B; deduction here not formalized).** Select also a positive integer period `840|M≤p^.03` and a *common* set B of at most `(log p)^C` primes. Enlarge B by prime divisors of `2M∏ z_i`; still polylogarithmically many. For all but `o(U²)` pairs satisfying `L≤p^.13` (absolute exception count, not relative to that subset), for each type separately there exists a **prime**

    p < q ≤ p+p^.98,    q ≡ p mod M,
    vq+u = S r w,       S = full B-part of vp+u,

with the **same exact B-valuations**, a prime `p^.28 < r ≤ 2p^.28` hitting that type's target at q, and `r,w` coprime to all `H_i`, each with all character values +1. Thus even the inequalities putting r and its complement in very different size ranges, and genuine prime input and prime r, are compatible with the *projected* data. M keeps q hard. For the single fixed Pell pencil of §2 the period hypothesis on L holds throughout this box for large p: `L≤4T |H₁|≪U⁴=p^.12` away from zeros. **Not** asserted: `F_i(q)` are squares, that every prime factor of w splits, any assertion at q=p, or that many rows fire at the **same** q.

*Proof.* First `S≤p^.01` off `o(U²)` pairs. For each v, summing log S over u, powers of ℓ in B divide on at most `U/ℓ^a+O(1)` inputs (none for `ℓ|v` by coprimality). This costs

    O(U ∑_{ℓ∈B} log ℓ/(ℓ−1) + |B| log p) = o(U log p)

by splitting the sum above a sufficiently large polylog cutoff and using e.g. Mertens below it. Now `R=N/S` is coprime to L and all H_i: any odd common prime of N and H_i divides z_i, and `gcd(N,uv)=1`. Hence R has all character values +1. Use the row lemma and the Dirichlet GRH prime number theorem for progressions to pick prime r in the specified interval and lifted class, avoiding B and primes of the H_i. Indeed the main term is `≫p^.15/log p` versus error `O(p^.14 log²p)`, with only polylogarithmically many exclusions. Impose

    q ≡ p mod MSL,     q ≡ −u/v mod r.

This is a reduced class of modulus `Q=MSLr≤2p^.45`, since r exceeds u,v, avoids B and is prime to L. It gives `w=(vq+u)/(Sr) ≡ R/r mod ML`; in particular w has the right projected characters if coprime to H_i. Impose coprimality of w to B and the primes of the H_i. At primes dividing ML it already holds (all primes of M are in B), also at primes dividing v. Each remaining prime ℓ excludes at most one class of the progression index `n` for `q=q₀+Qn`, since w has slope `vML`. If `ℓ|Q` that class has prime-density fraction `1/ℓ` among lifts; otherwise it costs zero or `1/(ℓ−1)` among reduced lifts. Ignore primes over `p²` since `0<w<p²`.

For clarity, lower Bonferroni at an odd order `K≈(log log p)²` is enough. By CRT the main-term fractions multiply, their sum is `O_C(log log p)` even by the harmonic bound on the polylogarithmic list, each is ≤1/2, and the full surviving product is `≥(log p)^(−O_C(1))`. The truncation error as a fraction is at most `(O_C(log log p))^(K+1)/(K+1)!`, smaller than half that product for large p. For intersections giving non-reduced lifts the excluded q would equal that ℓ; discard q in the whole polylogarithmic list outright (or charge one error per intersection). The `p^o(1)` progression terms have log modulus `O(K log p)`; GRH errors together are `p^(.5+o(1))` against main term `≥p^(.53−o(1))` on this interval. This proves existence. Since `T|L`, the actual prime r remains on target and §1 gives an integral triple at q.

**Interpretation.** This does not rule out an adaptive construction that changes the valuation list with the row, retains the exact Pell equations, uses narrower intervals, pays larger periods, or tests the actual product at p. The theorem specifically rejects a simultaneous certificate on the indicated box by projecting to these cheap data **where the L bound holds**; the row lemma alone has no size qualification. A huge conductor is not a cheap certificate either, but might interact usefully with a floor inequality. No independence of input primes or assumption about the number of late hits is used.

## 4. Endpoint and screens

**Finite fallback (PROVED, rel. z84 Thm 1; essentially the Elsholtz–Tao size split as in `POINTWISE_MN3.md` Lemma 5.2, not a new exponent).** The `exact` reference function doesn't loop through `p²` pairs. In II, `jA=p+4eb²≤p+4ebt≤4p`. Through `2√p` test j by factoring `X_j=ebt` and requiring `j|b+t`, and A by factoring `(A+1)/4=efb` and requiring `A|pf+b`. In I, for any cutoff `2≤K<p`, test k through K by factoring `X_k=ebd` and requiring `k|4eb²+1`, and H through K by factoring `Y_H=ebt` and requiring `H|b+t`. These levels are all 3 mod 4. For **both k and H large**, no visibility assumption:

    (kH−1)ed² = 4(ebd)² ≤ 9p²/4,    ed² ≤ D := ⌊9p²/(4(K²−1))⌋.

For `d≤K²/p` at least one of b,e is ≤`√(3p/(4d))`. Loop over either small one. For `d>K²/p` up to `√D` just use `e≤D/d²`. With b given test positive divisors k of `pb+d` congruent to `−p mod 4bd` (§1); with e given (`ed≤3p/4`) use divisors k of `p²+4ed²` congruent to `−p mod 4ed`. Indeed `b=(p+k)/(4ed)` and `p²+4ed²≡4ed²(4eb²+1) mod k`, with `gcd(k,4ed)=1`; the congruence and divisibility suffice. Then `t=d(4eb²+1)/k−b=(pb+d)/k>0`. Repetitions don't matter.

With `K≈p^.6` this takes `O(p^.6)` integers to factor (sum `√(p/d)` to `K²/p` and `D/d²` beyond), each polynomially bounded; divisor-list processing costs `p^(.6+o(1))` apart from factoring. This is feasible on the controls. **Not a feasible proposed brute-force run at the Pell prime**: even around `10^17` the scale `p^.6` already exceeds `10^10`; the Python trial divisions do not scale. A viable counterexample design would also need to prune this endpoint before it ran, or shrink its factor lists. No large survivor awaits certification here.

Replay from root: `ulimit -v 1000000; timeout 90 uv run --offline --no-project python -B scripts/z101_obstruction.py` (single lane, no independent review). Full triple sets agree with direct least-denominator splitting at `193,409,577,2521,3361`; at 200041 and `K=2⌊√p⌋` the hidden z89 triple is produced by the **ed** fallback. The script's large Pell test is positive-witness only.

| Screen (`data/z58/screens/`) | Result |
|---|---|
| F1 odd squares | At squares `F(X)=X` is available and the odd-axis case of §3 fails: `−uv` can enforce T1. Mixed scaled triples at composites are outside §1's converse. |
| F2 numerator 8 | Targets and periods here use 4, not the even-e restriction. Explicit numerator-four Type II hits at all 12 `r8_zeros_1e10` controls; no conclusion for 8. |
| F3 composites | No prime conversion or negative conclusion for the 285 composites or 4545. The proof uses `p∤uv` and the nontrivial squareclass of p, and §1 uses the prime type split. |
| F4 known zeros | Script checks actual Type II fractions at all 14 star and all 38 gstar zeros, not restricted to either line. |

**Screen and decision.** B1: the proposed nonlocal input was an exact Pell square, not merely a square class. B2 remains `r|vp+u` with modulus `4uv`. B3–6: no heuristic count of winners, pigeonhole or square transfer; q varying in §3 is used only to falsify *branch-level* exclusions, never to infer ES(p). This is not BM, signed transport or a relaxation argument. The starting caveat from `Z58_DISPROOF.md` §§2,4–5 is real: fixed square mimics leave a growing tail; exact reciprocal splitting does not fix that here.

**Checkpoint.** Kill this projected-tree approach. Bridge: simultaneous misses in §1 (or full §4 exhaustion) at one prime. Gap: the residual exact factorization, even after both projections, with no practical large zero verifier yet. Falsifier: §2's actual long hits; in §3 even a prime hitting either target is compatible separately with the listed retained data. Next action if continuing: attack a genuinely row-dependent source of valuation data, e.g. extract complete factors of `vp+u` at primes of `a(u²+v²)−Buv` *after changing the pencil with the row*. For one fixed pencil these common primes already divide Z, so this is not new unless the union of the extracted supports escapes the common polylogarithmic list. Require a deterministic reduction of the entire §4 residual workload; abandon if it only increases the least gap.
