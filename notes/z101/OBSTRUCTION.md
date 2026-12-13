## §0
Result: The reciprocal Pell and common-valuation approaches fail; at a second prime above 10^17 an exact row-dependent test excludes both types in 758,472,020 late windows but explicit hits of both types survive elsewhere. Label: PROVED (scoped statements, rel. Weil, PNT, Mertens and for the interval step Dirichlet GRH as specified); EVIDENCE (full author-engine replay, partial independent checks; the count measures inexpensive exclusions, not unusual sparsity of solutions)
Scope: Standard integers, prime p in the six hard classes, no assumption of a visible witness. No counterexample, no global lower bound, no claim of exhaustively solving a large input.
Review: cross-model, `data/z101/xreview/REVIEW_OBSTRUCTION_OPUS.md` (266b7e3d5 on 92df49370; accept with scope fixes, applied; §6 spells out the integer equivalence questioned in F3).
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

Here is a stress test allowing the identities and valuation primes to be chosen **after seeing p**. It targets the following compression: project a collection of identities onto divisor characters as in §2, replace the exact product test by congruences, known valuations and interval bounds, then try to certify *both* misses. The key distinction is between keeping the identities themselves and keeping only their implications for two whole factors. I can defeat the latter, not the former. This entire section is asymptotic in p, with no explicit onset; it is not applied at either of the concrete primes in §§2,5.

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

Replay from root: `ulimit -v 1000000; timeout 90 uv run --offline --no-project python -B scripts/z101_obstruction.py` (Opus reran this and independently checked the small controls and Type I sign law). Full triple sets agree with direct least-denominator splitting at `193,409,577,2521,3361`; at 200041 and `K=2⌊√p⌋` the hidden z89 triple is produced by the **ed** fallback. The script's large Pell test is positive-witness only.

| Screen (`data/z58/screens/`) | Result |
|---|---|
| F1 odd squares | At squares `F(X)=X` is available and the odd-axis case of §3 fails: `−uv` can enforce T1. Mixed scaled triples at composites are outside §1's converse. |
| F2 numerator 8 | Targets and periods here use 4, not the even-e restriction. Explicit numerator-four Type II hits at all 12 `r8_zeros_1e10` controls; no conclusion for 8. |
| F3 composites | No prime conversion or negative conclusion for the 285 composites or 4545. The proof uses `p∤uv` and the nontrivial squareclass of p, and §1 uses the prime type split. |
| F4 known zeros | Script checks actual Type II fractions at all 14 star and all 38 gstar zeros, not restricted to either line. |

**Screen and decision.** B1: the proposed nonlocal input was an exact Pell square, not merely a square class. B2 remains `r|vp+u` with modulus `4uv`. B3–6: no heuristic count of winners, pigeonhole or square transfer; q varying in §3 is used only to falsify *branch-level* exclusions, never to infer ES(p). This is not BM, signed transport or a relaxation argument. The starting caveat from `Z58_DISPROOF.md` §§2,4–5 is real: fixed square mimics leave a growing tail; exact reciprocal splitting does not fix that here.

**Checkpoint.** Retire the §3 projected-tree test on `[U,2U]²`, `U=p^.03`, under its polynomial bounds (`J≤log₂ p/200`) and, for the prime-interval comparison, its common list B, `M≤p^.03`, `L≤p^.13`. This does not exclude row-adaptive valuation lists. Bridge: simultaneous misses in §1 (or full §4 exhaustion) at one prime. Gap: the residual exact factorization, even after both projections, with no practical large zero verifier yet. Falsifier: §2's actual long hits; in §3 even a prime hitting either target is compatible separately with the listed retained data. Next action if continuing: attack a genuinely row-dependent source of valuation data, e.g. extract complete factors of `vp+u` at primes of `a(u²+v²)−Buv` *after changing the pencil with the row*. For one fixed pencil these common primes already divide Z, so this is not new unless the union of the extracted supports escapes the common polylogarithmic list. Require a deterministic reduction of the entire §4 residual workload; abandon if it only increases the least gap.

## 5. R2: a row-dependent exact test, not a common list

I dropped choosing a new Pell pencil to *discover* the large factors of a given row: making its Z divisible by a desired factor already presupposes it. Instead try adapting the **inequality** to each denominator by its rational approximants, leaving a thin collection of exact norm checks. In this round use

    p = 19·lcm(1,…,37) + 1 = 101515697684200801,    q = least nonresidue = 47.

This is the first multiplier putting this square-mimic progression above `10^17` (a prime by the Lucas replay below). The aim is to price all the late losses at *this same p*, not infer their behavior from §3's other prime. The result is a negative decision: there are late splits of both types. The test can nevertheless certify simultaneous absences, not just small-denominator successes.

### 5.1. Exact price of the two deep ends (PROVED rel. z84 Thms 1,3)

Use a positive integer D, and write `D=e₀ h²` with e₀ squarefree; put `T=4e₀h`. The two **different** norm rows are

| type | D in §1 | N | target for `r` dividing `N`, `r≤√N` |
|---|---|---|---|
| I | `ed²` | `p²+4D` | `r=k≡−p mod T` |
| II | `ef²` | `1+4pD` | `r=A≡−1 mod T` |

This is the squarefree consolidation of `GEOM_LATTICE` Thm 1(d), not a new parametrization. To see it exactly, use `m=p,1` respectively. The factors are `4ebd−p,4etd−p` in I and `4ebf−1,4etf−1` in II. If `e=e₀ g²` then multiply b,t and d or f by g, replacing e by e₀; all denominators stay unchanged. For `D<p` the target is a unit, so the complementary factor also meets it. Recover the possibly unnormalized b,t as `(r+m)/T,(N/r+m)/T` and d or f as h. The norm equations give actual triples by §1. Distinct r give distinct sorted triples: in I the first denominator gives k; in II the smaller p-multiple gives A. D itself equals `k y−p x` for sorted `(x,y,z)` in I, `yz/(p²x)` in II. Thus large k, small H, and hidden Type I are **not** to be conflated.

For I, `D=(p+k)²/[4(kH−1)]` and `(e/p)=−1`. For II, `jA=p+4eb²≤2p+j`, so `D≤((A+1)/4)²≤((p+j)/(2j))²`. Consequently:

* Checking `D≤B` covers every II split with `j≥p/(2√B−1)`.
* It covers every I split with `k≥K, H≥J` if `KJ>1` and

      max{ (p+K)²/[4(KJ−1)], 9p²/[4(2pJ−1)] } ≤ B.

  Indeed `k≤2p` and the upper bound function with H replaced by J has no interior maximum (derivative sign `J(k−p)−2`). No assertion for k alone here.

### 5.2. Factor-blind screen, then actual factors at the same p

Before using any factor oracle on N, take characters with period dividing T, given by Kronecker symbols `(a/·)` for `a=−1`, also 2 if `8|T`, and `a=ℓ*=(−1)^((ℓ−1)/2)ℓ` for odd prime factors ℓ of T. On the whole N, then on its cofactor R after removing primes through 97 with **exact** multiplicities, try modular exponentiation/squaring to get `w²≡a mod R` (Tonelli–Shanks-style probes without assuming R prime). Require actual verification; failure conveys nothing. For any verified a, every divisor of R has symbol +1 by coprimality. Thus a divisor of N on target needs one divisor of `N/R` matching the target on **all** the verified characters. If `R=1` just test the class exactly. In I also discard `(e₀/p)=+1` before these tests. This uses actual roots mod the row, no prior hidden factor, no assumed symbol law about an unknown cofactor. The probe is weak: the majority of nonsign rows still require factorization. The separate inequality §6 does not require either a root or a factor at the k it excludes.

**EVIDENCE (one lane, exact checks, replay §7)** at `B=1024`:

| rows | sign | whole | after peeling | factored miss | hit rows | distinct triples |
|---|---:|---:|---:|---:|---:|---:|
| I | 726 | 7 | 7 | 267 | 17 | 22 |
| II | 0 | 42 | 99 | 839 | 44 | 58 |

These are **not** full ES counts. But the endpoint inequalities make the following two extrema *global* at this p:

* I: largest `min(k,H)=2909854723889519`, at `D=201, k=4834471622790479` and H equal to that minimum. Three I triples have both `32k>p` and `100H>p`. The first hit row already has `D=q=47, k=5523` with huge H. The large-k risk is real even on a square mimic: `D=179` has `k=80421508219765859, H=574854328243439`.
* II: largest `j=2159908461365975` at `D=24, A=47`. In particular none has `32j>p`.

The replay checks the bounds of §5.1 with K,J equal to the displayed minimum and separately `⌊p/32⌋,⌊p/100⌋`, and with j equal to the displayed maximum. Thus unseen rows cannot change the maxima. To reconstruct any example use §5.1; `D=201` uses `h=1`, `D=24` uses `h=2`. No seed visibility assumed.

## 6. Individual late k without a lower bound on H

**Rational-approximant exclusion (PROVED, elementary given §5.1).** Use positive integers u,v; put `r=up−vk>0` (here r is a remainder, **not** a divisor). For a hypothetical I triple with `D>B` and `H≥J`, define `E=ed`. Then

    E²=eD>qB,     d²=D/e≤(p+k)²/[4q(kJ−1)],
    0 < ut−vb = (r b+u d)/k
              < r(p+k)/(4k√(qB)) + u(p+k)/(2k√(q(kJ−1))).     (1)

Use `kt=pb+d` and `b=(p+k)/(4E)`; the integral left side forces the last expression to exceed 1. This is an exact, row-dependent obstruction: choose u,v from the *input* and the gap only, not from a purported factor. In particular use `J=3` for free. For negative r, replacing r by its absolute value on the right works only if `ut≠vb`; in the equality case take both pairs primitive (and recompute r after reducing u,v) to get `(b,t)=(u,v)` and `d=−r` in the normalized convention, which needs a separate exact check. We use only positive r.

**At the test p**, take `p/4<k<p`, `k≡3 mod 4`, `1≤r≤128`, `u≤v≤2^27`. With `J=3` the right side is at most

    160/219 + (5/2)·2^27/(15·10^8) < 1

since `√(qB)>219` and `√(47(3k−1))>15·10^8`. Therefore no I split on these k outside §5. The script checks for **all** I hits of §5 with `4k>p` that `−r/k mod p` has least positive representative `>2^27` for every such r; this is necessary for our exclusion because `v≡−r/k mod p` would be forced by the cone. II was already globally excluded here. Unlike the cheap common-valuation projection in §3, these are simultaneous exact misses at p regardless of the actual factors of X or Y.

**EVIDENCE (exact C count with two directions, replayed by Opus).** Restrict r to 1 or a prime ≤128, and require `(r,v)=1`. For each such r,v the unique possible u is `r p⁻¹ + 3v mod 4v` in `[0,4v)` since `p≡1 (4)`. Accept exactly `v<4u≤4v`. Indeed `4k>p` iff `(4u−v)p>4r`, equivalent to `4u>v` because `4u−v` is integral and `0<4r<p`. Likewise `k<p` iff `(u−v)p<r`, equivalent to `u≤v`. The C code also checks equality of the two counts after each v. Then k is integral and 3 mod 4. There are no duplicates: the same k would imply `p(u₁v₂−u₂v₁)=r₁v₂−r₂v₁` with right side of magnitude <p, hence identical reduced fractions (any common factor of u,v divides r) and identical r. Counts at `v≤2^20,2^24,2^27` are `5,891,117; 94,750,602; 758,472,020` respectively. This is a count of **different gaps**, not a count of inputs. A gap here means a candidate *least* denominator, not an arbitrary denominator of a triple. In the independent review neither 8,000 sampled certified labels **nor** 3,000 random band labels hosted a triple (the positive control did). The point is proving emptiness without factoring each label, not evidence of unusually sparse solutions or a density claim.

**Height cost (PROVED, scoped to (1)).** Even allowing any positive r,u,v making the right side of (1) at most 1 on `p/4<k<p`, necessarily

    r<2√(qB),    u<√(qpJ),    v<4u.

If `qB<p²/4`, each `(v,r)` determines at most one k in the interval when `v<p` (solve `vk≡−r mod p`); if `4√(qpJ)≥p`, the trivial p bound suffices. So this exclusion covers at most `8q√(pBJ)` labels. Even allowing either sign and separate checks for equality costs only an absolute factor in this bound (for negative r, `v<4u+4|r|/p`); this is not a bound for arbitrary valuation tests. With J=3, B=1024 and our p the positive-r upper bound is below `6.7·10^12`, versus about `1.90·10^16` labels `3 mod 4` in the band. Even to *address* a positive proportion by (1) needs `BJ≫p/q²`; the screen has no mechanism to fill every gap at that price. Testing every D through B or H through J is not itself covered by the label-count upper bound. In particular a separate argument might route all putative solutions to far fewer than a positive proportion of labels.

## 7. Replay and decision

```
ulimit -v 1000000
timeout 90 uv run --offline --no-project python -B scripts/z101_obstruction_rows.py
gcc -O3 -Wall -Wextra -Werror -o /tmp/z101-obstruction-cones-0019 scripts/z101_obstruction_cones.c
timeout 180 /tmp/z101-obstruction-cones-0019
```

The first command after the limit reads `data/z101/obstruction/rows.json` (per-row cofactor lists and prime-minus-one lists only), verifies products, recursively proves primes by Lucas with trial-division leaves below 10000 (a base per distinct prime divisor of n−1 suffices), redoes root tests and divisor lists, and checks all resulting triples by rational arithmetic. Optional regeneration: `timeout 240 uv run --offline --no-project python -B scripts/z101_obstruction_rows.py --build` uses local SymPy as a factor finder only. Small independent controls within this lane: `D≤64` at 3361 agrees exactly with §4 (seven triples); the hidden 200041 triple is recovered at D=71. The C check counts by u modulo 4v, cross-checks via k modulo p (`k=−r/v mod p` in `[1,p)`; the integer `(vk+r)/p` is then ≤v since `r<p`), and directly tests the defining relation for accepted pairs at `v<5000`. No allocation proportional to p or V. The Opus audit independently counted through `2^20`; `2^24,2^27` were author-code replays only. The sign/whole/peeled exclusions were checked logically, not by independent factorization.

| R2 screen | result |
|---|---|
| F1 odd squares | The least nonresidue q and the type-I sign bound `E²≥qD` use the prime setting; no mixed-solution claim. |
| F2 numerator 8 | The two factorizations use numerator 4 and do not require even normalized e. No 8-success claim; §4 checks the 12 prime controls at numerator 4. |
| F3 composites | The converse from arbitrary triples uses the prime type split; the 285 composites and 4545 are not covered by it. |
| F4 known zeros | §4 checks both lists and R2 recovers both chart shapes at 3361 without assuming a star hit. |

B1–6: the input is fixed. Exact classes of divisors of `p²+4D,1+4pD` remain, but only through a height selected by (1) and §5.1. No independence, omitted large factor, reflection, or multiplicity estimate stands in for a negative decision. All true hits on this input are fatal to disproof; no restricted miss is an ES failure.

**Decision: pivot to a different lane.** A genuine counterexample still requires *every* gap ruled out, or the equivalent full dual-chart certificate. The row test can now remove large families of actual late splits at modest cost. But the same input has the exact deep hits above, and even with perfect suppression on `D≤B`, the rational inequality cannot cover the remaining band at this price. Making B and J large enough for the crude height test still gives no guarantee of covering gaps with a large one-sided approximation error. A retry would need a new way to force *every potential witness*, not most k, into the testable windows; neither more square-mimic primes nor a deeper fixed D run addresses that.
