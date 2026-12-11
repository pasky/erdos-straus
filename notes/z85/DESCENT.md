Result: At 322030801 even pooling every denominator reachable from the greedy and canonical seeds and recompleting arbitrary pairs never reaches ES; a rigidity theorem traps unbounded pooled searches of any fixed width on infinitely many soluble primes under H.            Label: CERTIFIED (finite example; coverage §2); PROVED (polynomial rigidity); CONDITIONAL on Schinzel H (prime realization)
Scope: Full positive 4/p, no restriction on the two-term solver. The general obstruction bounds the width and the proposals between successful representations, not the number of successful moves. No ES proof or disproof, no assertion about every nonlocal rerooting.
Review: cross-model (Claude Opus, `data/z85/xreview/REVIEW_DESCENT_OPUS.md`, accept with minor fixes; #1–5 incorporated)
Triage: METHOD-CX (§2), BARRIER-SCOPED (§§3–5; unbounded iterations via bounded-width representations, not the finite formal tree hypothesis alone)
STATUS delta: none

# Nonlocal rerooting with all two-term completions

## 1. Attack at one prime

An all-miss prime must defeat **every** way of rerooting at a denominator, even one obtained by joining two completely different failed searches. Try to exploit the one term of slack in a four-term representation. In contrast with `notes/z84/EGYPT_DESCENT.md` §§6–8, throw away the requirement that the retained terms ever occurred together. Start with the denominators of both `(p,p,p,p)` and the successive greedy expansion (when it has length four). Iterate to saturation:

* For **any** two pool entries `x,y`, repetitions allowed, solve `4/p−1/x−1/y = 1/z+1/w` in all positive integers. Add every `z,w` to the pool. There is no adjacency or component requirement, no bound on denominators besides positivity and the equation, and no search-depth cutoff.
* Exit on **any** pool entry `x` with `4/p−1/x` a sum of two unit fractions. A merge of any four-term node would suffice, but no merge along the path is required.

This works with both p-divisibility types. At the second step the modulus of B2 is the *reduced* numerator of `4/p−1/x`, not necessarily `4x−p`. In particular a visit to `x=pY` is useful, not a sink. The hoped-for contradiction was that a closed set of misses containing both seeds cannot exist. It **does** exist, even allowing different branches to share their entire histories. Below, the finite trap led to a general obstruction: bound the width of the representations stored at a successful step, not the duration of a descent. The one-way saturation of `notes/z83/ES_JUGULAR.md` A is not contradicted: its arbitrary one-way intermediate vertices need not complete a representation. The argument here neither seeks nor tests a negative length-three word.

## 2. Simultaneous counterexample (CERTIFIED, exact finite computation)

Take `p=322030801 ≡ 1 (840)`, least nonresidue **17**. The first two greedy denominators are `(p+3)/4=80507701` and `(p·80507701+2)/3=8641986479899501`. The two ordinary flip components are disjoint:

|seed|size|successive nonempty shells|
|---|---:|---|
|canonical|20|1,1,1,5,4,8|
|greedy|52|1,13,4,14,7,13|

**Pool closure:** 133 distinct denominators, all 8,911 unordered pairs with repetition tested, 78 four-term representations total, no three-term exit from **any** of the 133. Thus the obstruction to ordinary flips from the greedy seed is not the absence of an escape to another component. The pool really adds six nodes, e.g. `(214687201,214687201,322030801,69135891302478001)`. Yet there is an ES solution entirely outside the pool:

    (80507708, 836321344964976, 146502940225437123207213596496).

This uses the ordinary window 31. The counterexample was found by looking for simultaneous primes among `it+1`, `i=2,4,6,8,12,16,24`, and `48t²+10t+1`, with `p=24t+1`; these arise as factors of the denominators in constant-numerator two-term residuals along formal flips. This search heuristic is not a necessary condition or used as a certificate.

**Completeness check.** For positive reduced residual `a/b`, write `z=h u, w=h v`, `(u,v)=1`. Then `a h u v=b(u+v)` gives `uv|b`, `a|u+v` and `h=(b/(uv))((u+v)/a)`; conversely these suffice. The program splits the prime powers `l^e || b` into two lists and joins the ratios `u/v mod a` by inverse negation, storing *all* collisions. Each prime contributes one signed exponent in `[-e,e]`. All prime factors are among those of the retained terms and `p`. A nonpositive residual has no completion; a positive residual with `a=1` triggers an assertion (does not occur). The growing list visits every newly appended element against itself and its entire preceding prefix. The pure flip BFS instead restricts the two retained slots to one node.

```
ulimit -v 3000000
timeout 180 uv run --offline --no-project --with sympy python -B scripts/z85_descent.py > /tmp/descent.txt
diff -u data/z85/descent.txt /tmp/descent.txt
```

Python integers; SymPy 1.14 factor proposals checked by multiplication and recursive full Lucas certificates. Same-lane cross-check: the existing `scripts/z84_egypt_descent_bfs.py dist 322030801 greedy 10 400000` and the same with `canon` give the same shells and `BARREN EXACT` using divisors of `b²`. A separate exploratory divisor-of-`b²` join starting with their union also returned 133 and the same six additions; only the signed-ratio pool verifier is archived. Opus audited the code and replayed the author's script with byte-identical output; no independent-engine replay by the reviewer.

## 3. Why an unbounded search can close: polynomial rigidity

**Lemma (PROVED).** Fix `K`. There are only finitely many lists of length `s≤K` of rational polynomials `P_i(X)` which are eventually positive, have `P_i(1)` integral, and satisfy identically

    Σ 1/P_i(X) = 4/X.                                              (1)

Every entry is strictly positive on the whole positive real axis; `s≥4`, and when `s=4` all `P_i(1)=1`. In any list sorted by degree, `deg P_j ≤ 2^(j−1)`. For `s≤K`, `K≥4`, no irreducible factor has degree above `2^(K−2)`.

*Proof.* If any polynomial has a positive root, approach the largest such root from above. Every summand is positive there and at least one diverges, impossible. Evaluation at 1 thus gives positive integers `n_i` with `Σ 1/n_i=4`. There are finitely many: order the integers, and divide the remaining number of terms by the positive residual for an upper bound on the next integer. At infinity, after `j−1` terms are removed, the residual has a nonzero polynomial numerator over `X ∏_{i<j} P_i`, and is of order `X^(−deg P_j)` by positivity. This gives `deg P_j ≤ 1+Σ_{i<j} deg P_i`, as required. For `i<s`, every irreducible factor of `P_i` has degree at most `deg P_i ≤ 2^(s−2)`. Clearing (1) gives `P_s | X ∏_{i<s} P_i`, so the same bound holds for each irreducible factor of `P_s`.

The nontrivial point is **finiteness of coefficients**, not just the degree bound. Fix the values `n_i`, and allow *complex* coefficients with the degree bound, imposing the cleared polynomial identity coefficientwise. This affine algebraic set is bounded. Otherwise take an unbounded sequence and pass to a subsequence so each coefficient vector either converges or has norm tending to infinity with normalized vector converging to a nonzero limit, at least one of the latter. At generic fixed complex `X` every divergent slot then contributes zero to the limiting reciprocal sum; the finite slots have limiting polynomials nonzero at 1. Thus (1) holds as a rational identity using only the finite slots. Evaluating at 1 drops at least one strictly positive `1/n_i` from 4, a contradiction. A bounded complex affine algebraic set is finite (e.g. by the constructible image theorem, each coordinate projection is finite or cofinite in the complex line). ∎

For a related coefficient-finiteness argument for normalized Proth triples, see `notes/z78/PROTH_RIGIDITY.md` §1, Proposition 1. This is an internal precedent; external priority has not been checked.

Denote the finite collection by `C_K`. The coefficient argument matters even for four terms: each rerooting can introduce fresh rational coefficients. Merely bounding degrees or killing all polynomials up to an arbitrarily chosen height would not allow iteration to an unknown stopping time.

## 4. A simultaneous nonlocal trap

**Theorem (CONDITIONAL on Schinzel's hypothesis H for finite univariate families).** Fix any `K≥4`. At infinitely many primes `p≡1 (840)` one may pool the entries of **all** lists in `C_K` evaluated at `p` (all positive integral there). For any `3≤s≤K` choose **any** `s−2` entries with repetition from that pool, solve for the last two completely, and adjoin every completed list. No new list outside `C_K(p)` occurs; in particular **no denominator anywhere in this pool occurs in any ES triple**, even as the largest denominator. One can insist on arbitrarily many actual distinct ES triples outside it. One can also prescribe the least quadratic nonresidue to be any sufficiently large prime `q` (threshold depending on the fixed search, not on the number of external triples).

This includes arbitrary successive changes of arity, splitting one unit into two, merging any pair when possible, and mixing terms from any histories. For the pure pool just stated, H need only cover irreducibles of degrees through `2^(K−2)`; in particular **degree at most four** at width four. The canonical and greedy starts in §1 are included at `p≡1 (24)`: writing `x=(p+3)/4`, `b=(px+2)/3`, `N=pxb`, the next two denominators are `(N+1)/2,N(N+1)/2`, since `px≡1 (3)` and `N` is odd. All four polynomial entries specialize to 1.

**Stronger proposal rule.** Allow each of the `s−2` guesses instead to be computed by any fixed finite expression menu on arbitrary entries of the pool, `p` and integer constants. Allow addition, subtraction, multiplication, floor division (nonzero divisor), and an arbitrary positive divisor of the absolute value of a nonzero integer expression, with the following guard: at a **divisor-enumeration** gate the input polynomial must be nonzero at 1 on every formal branch used. The formal rules are given below. One may discard branches, test all choices, and choose next menus adaptively from the fixed supply. For example all divisors of `p+x`, `px+1`, or `4x−p` for four-term pool entries `x` are allowed. The guard excludes directly factoring `p−1` and differences such as `y−x` or `x−p` whenever the two terms agree at 1. In particular every four-term pool entry specializes to 1. Floor division need not be regular at 1. In this stronger version H has no stated degree cutoff. The prohibition concerns the **completed** lists; arbitrary intermediate guesses need not belong to `C_K`. Only completed lists enlarge the pool, not unsuccessful proposals. The number of rounds is unrestricted.

*Proof.* Work initially on progressions `p≡1 mod L` allowing any fixed enlargement of `L`. Represent registers by rational polynomials with integral value at 1. A floor of a ratio of two such polynomials, denominator not identically zero, is eventually another such polynomial: divide over the rationals, fix the fractional part of the polynomial quotient to its value at 1 modulo 1 by enlarging `L`, and use the eventual sign of the proper fraction if at an integer. This also handles negative inputs. Identically zero denominators are invalid calls. For a nonzero polynomial `F` at a guarded divisor gate, write

    F(X)=F(1) ∏ h(X)^e,     h irreducible over Q, h(1)=1.

Branch over all divisors of `|F(1)|` times all subproducts with those multiplicities, taking each `h` with the sign giving positive leading coefficient in the product. On inputs where each `|h(p)|` is prime this lists every positive divisor, even without assuming pairwise coprimality. Require this primality in absolute value simultaneously for every such `h` encountered. There are finitely many gates and branches because **all pool arguments may be taken from `C_K`** by the lemma and the closure argument below. This is a one-step enumeration, not an assumed finite tree for the whole algorithm.

For each choice of guesses `G_i`, discard polynomials not eventually positive, and write the residual over the **unreduced** denominator `B=X ∏ G_i` as `A/B`. Discard nonpositive residuals. Every integral pair `u,v` is given by

    (Au−B)(Av−B)=B²,     u=(B+d)/A,     v=(B+B²/d)/A,     d|B², d>0.   (2)

If `B(1)≠0`, branch on divisors as above. The resulting rational functions integral at arbitrarily large integers must be polynomials: a nonzero proper part tends to zero while the quotient has bounded coefficient denominator. For polynomial outputs enlarge `L` so that integrality at `p` implies integrality at 1. Since (2) gives the identity, every positive completed list is in `C_K`.

There is a subtlety when some guess has value **zero** at 1. Factor `B=(X−1)^j B_0` with `B_0(1)≠0`, and include the normalized irreducibles of `B_0` in the prime requirements. After fixing `L` large enough for all **other** steps, also require `T=(p−1)/L` prime. The divisors of `B²` are again drawn from finitely many polynomials in `p`: if `B_0(1)` is rational, use the constant `L^j B_0(1)` (integral after enlarging `L`), powers of `T`, and the normalized irreducibles. For fixed `L` the rational-function argument still forces any unbounded successful branch to be polynomial. But the positivity part of the lemma forbids even **one** zero at 1, without using integrality there. Thus no circular enlargement of `L` is needed. In the pure pool case this paragraph is unnecessary.

To realize all these requirements, include `X` among normalized prime polynomials. Take `L` a multiple of 840, clearing all needed denominators and making every normalized `h(1+LT)` integral with constant 1 and every nonconstant coefficient divisible by all primes up to the total degree sum plus one. The family of these polynomials and `T` is admissible: at small primes take `T=1`, at larger primes use the root bound. They are irreducible by linear substitution; change signs for positive leading coefficients and remove duplicates. H supplies arbitrarily large inputs. Hence every one-step operation from `C_K(p)` closes there, proving the unbounded iteration claim. In the pure case the only normalized factors needed come from `X` and entries of `C_K`, giving the advertised degree bound.

For the optional controls choose `q` sufficiently large after the finite polynomial family is known. Put every smaller prime into `L` and keep `q∤L`. Modulo `q` choose `p` a nonsquare avoiding all normalized polynomial roots; also `p≠1`. Reciprocity now gives the least nonresidue. To plant any fixed number of external triples, choose distinct positive integers `d` avoiding all rational roots `−1/(4d)` of the family. For each choose a distinct large prime `r≡−1 mod 4d` by Dirichlet with `r∤q`, `r∤L`, `r∤4d+1`, avoiding all bad reductions of those nonzero values. Prescribe `p≡−1/(4d) mod r`; then `T=(p−1)/L` is a unit modulo `r`. These restrictions on `T` by CRT preserve admissibility: at each new modulus the whole family including `T` is a unit, elsewhere the change of parameter is invertible. With `u=(r+1)/(4d)` and `v=(p+u)/r` we have `p=4duv−u−v`, giving denominators `duv,pdu,pdv`. Choose the `r` successively so the fixed `u` are distinct; `v` tends to infinity, giving distinct solutions. No such solution shares a pool denominator by the `s=3` case. ∎

## 5. Checks and limits

|Screen|Disposition|
|---|---|
|F1 odd squares|The special value is **1**, where three positive integral terms cannot sum to 4, not a claim of failure on other squares. The positivity lemma uses the real interval to get there. Prime realization and prescribed nonresidue do not transfer to squares.|
|F2 numerator 8; `11,17,131,241` and large `R₈` zeros|No positive universal extraction. The specialization has minimum width **four** for 4, eight for 8. The external triples use `4d`, not `8d`; no forced lift.|
|F3 `4545`, `Z₇`|No composite conclusion about strict types or `U₇`. Factorization at the selected primes is supplied, not inferred from a squareclass.|
|F4 fourteen star zeros, `17401609`, hard controls|No all-prime or restricted-line assertion. The optional planting deliberately avoids star zeros. The new finite control is soluble by direct arithmetic (§2), not a census of those lists or a conjecture tested only on them.|

**Assessment.** This does not promote finite failures to ES failures. `Z53_NONCRTLOGIC.md` A handles a **finite formal tree**; it is the coefficient rigidity at fixed arity that allows one to avoid assuming such a tree for the iterative part here. `notes/z84/CAP_TO_ZERO.md` §4 concerns long prefixes and even positive cap, not closure among representations. There is no averaging-to-pointwise inference, no use of group generation instead of the exponent box, and no transport of a rational point without checking (2). The residual modulus in §1 remains tied to the chosen denominator. The scope gap is concrete: a descent could store genuinely new failed guesses and reuse them without completing a bounded-width representation, invoke a non-polynomial seed, or require unbounded width. The theorem does not trap these operations, nor does it provide the missing pointwise B2 hit.
