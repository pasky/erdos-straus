## §0
Result: A sign-variation bound on relative cyclotomic traces forces an actual opposite pair from a signed divisor budget and a power reserve, even where total positivity fails. Label: PROVED (elementary tests; §4 rel. Lean-checked Dirichlet GRH, unrefereed, deduction not formalized); CERTIFIED (§5 panels, §2–3 exact examples, scope below)
Scope: One prescribed p; no lower bound for successful levels; no ES claim outside certified-by-hand budgets.
Review: §§1–5 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_OPUS.md`, `9d89beb1d`; R1–3 and O1–3 clarifications applied)
Triage: NULL
STATUS delta: none

## 1. Screen and attack

Take p prime 1 mod 4, t prime 3 mod 4 below p with `(p/t)=−1`. Set `X=(p+t)/4`, `m=(t−1)/2`. Seek actual divisors u,v with `uv|X`, `t|u+v`. The divisor condition is the Type II criterion at that level (`Z62_INVERSEF.md` §3, `notes/z84/GEOM_LATTICE.md` §2), not a generating-group question. The **signed level restriction `(p/t)=−1` is self-imposed** to give a known negative D, namely X. Neither this restriction nor primality of t is needed for decoding; §2 works at unsigned prime levels too if a negative D is available. I allow t, hence the orders used below, to grow. I use the whole projection of each actual prime occurrence in X to the units modulo t up to sign. This is not inferred from product reciprocity: `TWO_POWER_LADDER.md` §3 and `Z53_GENUSREDEI.md` §§3–5 explain the problem with this inference, `notes/z81/S_U7_FORCE.md` §§4,6 the limitations of joint ring-class detection. No class translation (`Z70_CLASS.md` §1.7), extension of one twist's carrier (`notes/z90/BRIDGE.md` §§20–29) or conclusion from a small-index field with possibly many exceptions (`notes/z91/HEIGHT.md` §11). The extra step attempted here is to force the actual signed *central coefficient*, not to force one more character.

## 2. A positive test and a parity test

**Lemma.** Let D be any divisor of X with `(D/t)=−1`. For each prime power `q^e || D` put `a_q=log_g q mod m` for a primitive root g mod t. Let `ζ=exp(2πi/m)` and define

    P(z) = ∏_{q^e || D} ∑_{i=0}^e z^{(2i−e)a_q}.

If `P(ζ^j)≥0` for every `1≤j≤(m−1)/2`, there is an ES solution at p. The same holds if

    τ(D)/2 + ∑_{1≤j≤(m−1)/2} P(ζ^j)

is odd. The sum is integral; equivalently take the real field trace at each order `r|m, r>1`, then sum those traces. This includes imprimitive orders. In the parity test the traces can be taken in the corresponding integer rings modulo 2. No replacement of an exponent e by e distinct labels, which would introduce binomial weights.

**Proof.** The product is invariant under inversion. Its sum over all m roots is m times the number of ordered factorizations `uv=D` with `u/v=±1 mod t`, by orthogonality. Only the minus sign is possible since `(uv/t)=−1`; there is no diagonal and `(−1/t)=−1`. Thus the displayed integer is m times the number of unordered pairs. Its identity term is positive and m is odd. Given a pair take `h=X/D`, `c=(u+v)/t`; the denominators are `X, p h c u, p h c v` since the last two reciprocals sum to `t/(pX)`. ∎

When `m` is prime and all `a_q` and `(e+1)a_q` are nonzero mod m the product is a circular unit, a product of ratios `(ζ^{(e+1)a}−ζ^{−(e+1)a})/(ζ^a−ζ^{−a})`. Total positivity yields at least `(τ(D)+m−1)/(2m)` pairs by AM–GM on its real conjugates. For general m the sine quotient is evaluated by continuity at a zero denominator. Thus a possible forcing method is to combine actual subbudgets to obtain total positivity simultaneously at every order, using the multiplicities in X.

**First falsifier.** Even allowing arbitrary D, the implication “a hit at a signed prime t implies a total-positivity certificate at some signed prime level” fails in the one-engine test at `p=1201`. The hit is `t=23, X=306, D=102, u=6,v=17`. This is not a refutation at large p. The first avenue for widening this test is to use positivity only after averaging conjugates with some of the actual budget kept in reserve. The reserve must pay the resulting shifts too.

## 3. Paying for sign variation at arbitrary orders

**Theorem (elementary discrete Sturm–Hurwitz argument).** Allow **any** `t≡3 mod 4`, `1<t<p`, not necessarily prime. Write `G=(ℤ/t)^×/{±1}` and use brackets for its classes. Let

    D r^b | X,   (D/t)=−1,   (r/t)=+1,    h=ord_G [r].

Here the symbols are Jacobi, b≥0. Evaluate the following relative traces, with `η=exp(2πi/h)` and ψ ranging over the characters of G:

    H_j = mean_{ψ([r])=η^j} ∏_{q^e || D} ∑_{i=0}^e ψ([q])^{2i−e}.

These are real. In `H_0,H_1,…,H_{⌊h/2⌋}` delete zeros and count changes of sign, say c. **If `H_0>0` and `c≤b` then p has an actual Type II solution**, using `D r^i` for some `0≤i≤c` as the product of the opposite factors. No generator condition, lower bound on c, or assumption of full support elsewhere. It is enough more generally to have divisors of `X/D` paying each ratio `[r]^i, 1≤i≤c`, i.e. `a_i d_i | X/D` with `[a_i/d_i]=[r]^i` and `(a_i d_i/t)=+1`.

*Proof.* Every character of the cyclic subgroup extends (finite abelian character duality). Averaging the extensions kills every term outside the subgroup: characters of its quotient separate points. Write `N_k` for the number of ordered `uv=D` with `[u/v]=[r]^k`. Thus

    H_j = Σ_{k mod h} N_k η^{jk},       N_k=N_{−k}.

In particular `H_0>0` asks only for a pair projecting into the cyclic subgroup, automatic for a generator. For each sign change choose a real number strictly between the two corresponding abscissae `cos(2πj/h)` of successive nonzero entries. A real polynomial L with these c simple roots and `L(1)>0` (constant 1 if c=0) satisfies

    Σ_{j mod h} L(cos(2πj/h)) H_j > 0.

Indeed every summand is nonnegative by symmetry, the j=0 one positive. The sampled polynomial is a linear combination of `η^{ij}`, `|i|≤c`; orthogonality makes the last strict inequality impossible if all `N_i` there are zero. By reversal take `0≤i≤c`. The actual ratio `u/v` is **minus** `r^i mod t`: its Jacobi sign is negative. Thus `u,v r^i` are opposite divisors whose product divides X, and §2 decodes them. In the generalized statement use `u d_i,v a_i`. ∎

**What matters.** Positivity is only needed after taking the relative trace, with a price in sign changes, not for individual characters. The auxiliary polynomial can have either sign in its coefficients: those are *not* weights of a supposed signed solution. Nor is the whole issue the availability of high-order characters. An important circularity hazard if arbitrary r is allowed: in any actual opposite pair one factor u has negative Jacobi sign, one v has positive, and `D=u,r=v,b=1` already puts a term in the first harmonic but need not guarantee low variation of the other terms. In particular with u prime it works automatically. In fact `c≥min_{N_i>0} min(i,h−i)` always when `H_0>0`; testing support directly cannot be weaker. The aim would be to bound variation without first finding such a pair.

**An actual recovery.** At `1201, t=23`, use `D=34, r=3, b=1`. The quotient has order 11 generated by 3. Logs of 2 and 17 mod sign are 7 and 8. `H_j=4 cos(2π·7j/11) cos(2π·8j/11)` has half-list signs `+ + + + − −`. One copy of 3 therefore suffices (pair `17,6`); the a priori exponent distances 4 and 3 of the separate factors sum to 7, so this is not the bound obtained by just adding their radii.

**Falsify the stronger attempt.** Use prime t, signed at p as in §1. Allow `b=0` (total positivity here means all entries nonnegative), or spend powers of a single prime in the reserve with `[r]` a generator, taking the square of that prime if its sign is negative. Even testing all such D and primes, this misses `p=2377` **among signed prime levels** while the odd trace works. Without signing, t=3 already succeeds (`X=595, D=5`). But at `t=31, X=602`, **dropping generation recovers the pair**. Use `D=301, r=2, b=1`. Here h=5 (index 3). The four ordered ratios are `24,29,15,22` mod 31. Only 29 and 15 survive the projection; the relative traces are `2 cos(2πj/5)`, so `c=1`. Output `7,86`.

At `p=3361` take the **composite** `t=39, X=850, D=34, r=5, b=1`. The four ratios `31,7,28,34` mod 39 leave `31,34` in `±⟨5⟩`, with `h=4`. The half-list `2,0,−2` gives `c=1` and `34,5`, hence denominators `850,3361·170,3361·25`. This last choice is exactly the circular `D=u, r=v` situation above. Again t=3, unsigned, already works (`X=841, D=29`). Neither relative-trace example asserts a new ES family.

## 4. Supplying actual high orders and reserves

**Proposition (relative to Dirichlet GRH, as in `STATUS.md` §1B; unrefereed).** At every sufficiently large prime `p≡1 (8)` put `b=⌊(log₂ p)/8⌋` (base 2). For `≫p^{3/8}/log p` primes t between `√p` and `2√p`, one may take `r=2, D=X/2^b` in §3 with `h>p^{.18}`. This supplies all its arithmetic hypotheses **except** `H_0>0` and the bound on c.

Indeed impose `t≡−p mod 2^{b+2}` and `(t/p)=−1`. Expand the first congruence by Dirichlet characters, the second on primes in the interval by `(1−χ_p)/2`. No twist by χ_p is principal since the moduli are coprime. The ordinary GRH prime number theorem for characters (von Mangoldt error `O(√x log²(2qx))` for conductor q at x, also allowing the omitted Euler factors here) gives a log-weighted main term `√p/(2φ(2^{b+2}))` with `O(p^{1/4} log² p)` error after summing the normalized coefficients and removing prime powers. Now `t≡7 mod 8`, so `(2/t)=+1` and `(D/t)=(p/t)=−1`. Because `−1` is nonsquare, h is the ordinary order of 2. Primes of order at most `p^{.18}` divide the product of `2^j−1` over `1≤j≤p^{.18}`; its log is `O(p^{.36})`. Discarding all these primes is affordable. ∎

**Gap and next attack.** Large h does not imply H₀ positive, and b is only logarithmic. In particular with D prime and 2 generating the quotient, the sign changes just measure the wrapped distance of the one digit; there is no general gain from reordering. A next test is to force *several* actual power reserves at the same prime levels by CRT, get full joint projection with an order sieve, then use a separating polynomial supported on their actual box of products rather than a single interval. Full projection alone would still leave the latter step. No growth assumption on the number of factors of the unallocated cofactor is justified here.

## 5. Checks (CERTIFIED: exact integer examples and panel counts, independently replayed by Opus, review §§1,2,4; not certifying floating-point diagnostics)

`(ulimit -v 1100000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z97_reciprocity.py)` uses exact integer sine signs and actual divisors, checks each pair's denominators by integer products. The check for even/odd counts uses the proved equality above, not a second trace engine.

|Screen|Outcome|
|---|---|
|F1|At any odd square n, any `t≡3 (4)`, no D dividing `X=(n+t)/4` has negative Jacobi symbol mod t. Indeed each odd prime ℓ dividing X and coprime to t has `(ℓ/t)=(−t/ℓ)=+1` by reciprocity and the square congruence, and `2∣X` forces `t≡7 (8)`. Nonunits have symbol zero.|
|F2|The decoder uses `(p+t)/4`; t=3 mod 8 already precludes the numerator-8 quotient at p=1 mod 8. At 17 the t=3 output has X=5 odd; 241 admits t=7 at numerator 4 but the test does not supply a budget in X/2. 11 and 131 are outside `p≡1 (4)`. All twelve R₈ zeros in `data/z58/screens` pass positivity for 4 through t=127. **§4 alone is numerator-blind:** there t is 7 mod 8 and replacing X by X/2 leaves b−1 copies of 2; supply is not payment.|
|F3|No strict Type II inference at composite inputs including 4545. Of 285 composite star zeros, 247 have an odd count, 192 pass positivity and 218 the widened generator test through t=127.|
|F4|At t≤127 (and t<p), the 14 star zeros all have some odd count (12 pass positivity); of 38 G-star zeros, 37 and 31 do. The widened generator test gets 13,34 respectively. Neither is a star test. 3361 has no signed-prime hit through 999.|

B1–6: no fixed cutoff for proof; B2 tie is t and the unforced input is the supply of signed subbudgets with the required conjugate sum. No power-sized main term, coverage by small primes, signed-denominator reflection, shared large factors, local-global principle, prime average or transfer of a thin-family result. Restricted successes cannot be extrapolated to near-squares or all primes. No logic-model or Brauer obstruction argument.
