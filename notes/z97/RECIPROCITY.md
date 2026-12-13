## §0
Result: A sign-variation bound on relative cyclotomic traces forces an actual opposite pair from a signed divisor budget and a power reserve, even where total positivity fails. Label: PROVED (elementary tests; §4 rel. Lean-checked Dirichlet GRH, unrefereed, deduction not formalized); CERTIFIED (§5 panels, §2–3 exact examples, scope below)
Result (R1b): Four actual power reserves give a full-order paid direction at each large hard p not covered by the elementary exit; only in the `√p` and `p^{3/4}` bands, all but `o(T/(R log² T))` of the supplied levels miss every signed subbudget even at correction radii `48b` and `⌊p^.014⌋` respectively. Label: PROVED (supply relative to Lean-checked Dirichlet GRH, unrefereed, deduction not formalized, and the lower linear sieve; exception bounds and §8 turn bound elementary; comparison to supply inherits the supply inputs); CERTIFIED (§8 example)
Result (R1c): In the log-power band a growing cluster with three disjoint negative prime marks per row still requires a genuine large split of the unmarked cofactor for **any** completion after 1/X. Label: PROVED (cluster rel. §6 GRH and linear sieve; split exception bound elementary); Assessment (§11 pivot); CERTIFIED (§11 check at 409)
Result (R2a): An automatic interval between two exact positive end steps would require Type I with p in the middle slot and grid index h ≫ p/log p. Label: PROVED (elementary, §13); CERTIFIED (§13 examples, independent Opus replay)
Result (R2b): A variable reciprocal translation permits automatic intervals of width greater than one on all selected controls, but at fixed reduced denominator even those intervals have at most one candidate numerator for large p. Label: PROVED (formulas, spacing and a simultaneous-step construction; §16 family rel. Dirichlet); EVIDENCE (finite tests)
Scope: One prescribed p; no lower bound for successful levels; no general ES claim.
Review: §§1–5 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_OPUS.md`, `9d89beb1d`; R1–3 and O1–3 clarifications applied); §§6–8 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_R1B_OPUS.md`, `7188c366b`; S1 and O1–3 clarifications applied); §§9–11 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_R1C_OPUS.md`, `e5c8e3fe3`; O1–3 clarifications applied); §§12–13 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_R2_OPUS.md`, `26aca4d97`; M1 and O1 clarifications applied); §§14–16 cross-model (Opus `data/z97/xreview/REVIEW_RECIPROCITY_R2B_OPUS.md`, `39ba608c2`; M1 verified, independent finite coverage detailed in review §5).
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

## 6. R1b. Force the full projection with actual power reserves

**Theorem.** Take any sufficiently large hard prime p (in 𝔐). If `s|p+1` for `s=11` or 19, set `X=(p+s)/4`, `c=(p+1)/s`; `X,cX,pcX` solve ES. Otherwise put

    T = (log p)^64, p^{1/2} or p^{3/4},      (r₁,…,r₄)=(3,7,11²,19²),     A=∏r_i,
    b=⌊log T/(100 log A)⌋,       R=A^b ≍ T^.01.

Relative to the §0 inputs, there are `≫ T/(R log² T)` primes `T<t≤2T` with

    t=3 mod 8,    (p/t)=−1,    R | X=(p+t)/4,
    each (r_i/t)=+1,    [r₁],…,[r₄] generate G=(ℤ/t)^×/{±1}.

Moreover a **single** `r=∏ r_i^{w_i}`, `0≤w_i≤4`, generates G at each such level. Thus `D=X/R` has negative symbol; `H_0=τ(D)` and `D r^{⌊b/4⌋}|X`. This resolves the nonzero projection problem of §4 with an unbounded actual power budget. It does not bound c from above. Here X is odd, so this supply genuinely cannot be reused at numerator 8 by halving X. These bands are asymptotic only: even `b≥1` needs `T≥917301^100`, or `log p≥917301^{100/64}` in the smallest band, not an onset for the theorem itself.

*Proof.* Sieve the primes t in the one reduced class `t≡−p (4R), t≡3 (8)` by odd prime divisors of `m=(t−1)/2`. No prime of R divides m: at 3 and 7 use the Mordell classes and at 11 and 19 use the elementary exit. Impose `(t/p)=−1`. For squarefree odd `d≤T^.45` prime to R, the log-weighted count with `d|m` is

    T/(2φ(8R)φ(d)) + O(√T log² p).

Indeed `t≡1 (d)` is one further CRT condition; as in §4 expand both characters, with moduli dividing `8Rdp`. Primes dividing the moduli contribute at most their log product in the prime sum, and prime powers are within the displayed error. Since `p∤8Rd`, the χ_p twists cannot be principal. The normalized GRH error summed up to this level is `O(T^.95 log² p)=O(T^.98125)` even at the smallest T. Apply the dimension-one lower linear sieve to these nonnegative weights up to `z=T^.22` at level `T^.45`. Here `s=.45/.22>2`; local densities `1/(ℓ−1)` off the fixed excluded primes 2,3,7,11,19 give the dimension-one product and remaining factor `≍1/log T` by Mertens. This gives the stated order lower bound after removing the log weight. Reciprocity gives `(p/t)=−1` and `(q/t)=(−t/q)=(p/q)=+1` for q=3,7. The two other reserves are squares.

If the joint subgroup is proper its size is at most `T^.78` (the index divides the sifted m). For such a t there is a nonzero vector `|e_i|≤L=⌈T^{.78/4}⌉` with `∏ r_i^{e_i}≡±1 (t)` by collision in `[0,L]^4`. The four bases are multiplicatively independent. Clearing denominators, the two nonzero sum/difference integers per vector have log `O(L)`, so at most `O(L⁵/log T)=O(T^.975/log T)` primes in this interval are lost. For the last assertion m has at most four distinct prime factors. Modulo each such ℓ the exponent of the proposed generator in G must avoid one zero linear form, nontrivial by joint generation. At most a fifth of `[0,4]^4` is lost per ℓ (each ℓ>5). ∎

## 7. Control the variation with the available powers

This time retain all the supplied primes on one input. For `w∈ℤ⁴` write `a/b′=∏r_i^{w_i}`, using the positive and negative parts respectively. Look for an actual complementary factorization `uv=D`, **any** `D|X`, with

    a u + b′ v = c′ t,      c′>0.                                  (7.1)

In the original payment only corrections with `a b′ D | X` are allowed. The following counts even those artificially allowed to exceed the budget. It uses the two linked integer equations, not a random model of coefficients.

**Theorem.** In §6 at `T=√p`, except at `o(T/(R log² T))` levels, there is no (7.1) with `‖w‖∞≤48b`. At `T=p^{3/4}` the same holds with `‖w‖∞≤⌊p^.014⌋`. In particular for every generator produced in §6 and every negative D dividing X, the sign-change count c of §3 is respectively `>12b` or `>⌊p^.014/4⌋` there. More generally, for such negative D, if a direction with exponent vector w has `H_0>0` (use the corresponding residue if exponents are negative), then `c ‖w‖∞` exceeds the corresponding box radius. This compares to the actual allocated cube `[-b,b]^4` at `D=X/R`, not to an arbitrary choice of a new axis after seeing a hit.

*Proof for the square-root band.* Fix w, write `X=h u v`, and suppose `u≤v` (interchange a and b′ if necessary). Put `M=max(a,b′)≤R^{48}≤T^.48`. By (7.1),

    h u c′ ≤ 2M X/t ≪ M p/T.

Two of the three variables on the left have product `≪(Mp/T)^{2/3}`. Each pair fixes t up to `p^{o(1)}` possibilities:

* h,u: `t | b′p+4a h u²`.
* u,c′: `v | c′p+a u`, then use (7.1).
* h,c′: `(4hc′u−b′)(4hc′v−a)=4h(c′)²p+a b′`. Both factors are positive by `4hc′uv=c′p+a u+b′v`.

All factored integers have polynomial size. The divisor bound and hyperbola count cost `T^{o(1)}` factors, as do the `O((b+1)^4)` w. Thus at most `T^{(1+.48)·2/3+o(1)}` levels can work; the exponent is below .99.

*Proof for the higher band.* Set `E=⌊p^.014⌋`, so `log(2M)≪E`. Now two of h,u,v have product `≪p^{2/3}`. According to the pair, t must divide one of

    b′p+4a h u²,       a p+4b′ h v²,       a u+b′ v.

All are positive, with at most `O(1+E/log p)` prime divisors above T. Summing over the pairs and w costs `p^{2/3+5·.014+o(1)}`, below `p^{.75·.99}`. Finally §3's polynomial argument ensures a projected ratio at wrapped distance at most c whenever `H_0>0`, independently of the valuation budget. Its sign forces (7.1) with vector some multiple of w of sup norm at most `c ‖w‖∞`. ∎

**Scope.** Since w=0 is included there is **no Type II pair at all** on a nonexceptional supplied power-band level. These bounds do not show every supplied level fails; an expected polylog number of winners (heuristic only) fits in the exceptions. No p-average. They show why just supplying a higher-order direction even with an honest, growing reserve cannot give a uniform small-variation proof on this progression. A multivariable polynomial in the same box cannot give positive correlation there either: expanding any monomial against the divisor polynomial and averaging over all characters picks exactly the projection in (7.1) for negative D. F1–4 remain as in §5, except the new parity choice in §6; the large-p supply and exception bounds make no finite claim about the panels.

## 8. Upper control and an actual simultaneous payment

**Folding lemma.** Let t be prime `3 mod 4`, r positive in symbol generating G, D negative as in §3. For each `q^e || D` write the log of `[q]` to base `[r]` up to sign as `0≤a≤(m−1)/2`. Choose either `d=a` or `d=m/2−a` (a fold). Require the sum of the e on folded factors to be even. Then

    c ≤ Σ floor(e d).

More precisely one may count only roots of odd *combined* multiplicity on the open interval `0<x<1/2` of the factors `sin(2π(e+1)d x)/sin(2π d x)`, removing common zeros **within** each ratio first and treating `d=0` as the constant `e+1`.

*Proof.* At `x=j/m` a fold changes the symmetric character sum by `(-1)^{ej}`; these changes cancel. Between successive nonzero samples with opposite signs the continuous product must have an odd-multiplicity zero. In each factor with `d>0` the interior roots are simple after removal and number `⌈(e+1)d⌉−⌈d⌉ = floor(e d)` since d is integral or half-integral. Endpoint zeros do not enter. This bounds c without enumerating the support `N_i` (though a small sum of distances can also make a direct signed combination easy). ∎

**Selected test (CERTIFIED, same command as §5; independent Opus replay, R1b review §4).** To test actual necessity of simultaneous axes at one fixed negative D, I searched `p=4AD−t` with the §6 bases, starting with small primes t having joint product A of full order and varying odd D, looking for a turn but no payment omitting any one axis. This is postselection, not a frequency assertion; the replay checks only the example. Take

    p=1776294679009 ≡ 529 mod 840,   t=227,    X=A D,
    A=917301,    D=484109=17·28477.

Here `[A]` has order 113. Logs for 17 and 28477 are respectively 55 and 56 modulo sign; both fold, to `3/2,1/2`. Thus **one turn suffices**, paid by the four reserves together, each used once. Indeed `17 A + 28477 = 68822 t`. The 81 vectors in `[-1,1]^4` give only `(1,1,1,1)` and its reversal for (7.1) at this D. This is the box on `3,7,11²,19²`; it is not the unrestricted divisor box on the prime factors, nor is the pair asserted unique on this t. This checks the mechanism at b=1, **not** in the asymptotic band of §6.

**Decision.** The problem is now selecting a rare level before knowing the signed pair. A further generator or a better sign interpolant cannot work on the bulk of either **power-scale** §6 band. But §6 actually supplies generators at `T=(log p)^64` with `R≍(log p)^.64` and `b≍log log p`; neither argument of §7 controls this band. There the unallocated part `X/R` can have far more divisors than t. The sharper next test would be to use its actual private factors to control the turn count at those levels, not assume a generic sign bound, or merely invert (7.1) to another divisor problem. No lower bound on the number of these factors is implied by the order sieve. §§9–10 below partially control the log-power band by a different sieve and a necessary large split.

## 9. R1c. Three negative private primes in each row

**Attempt.** Force actual prime factors, including negative ones not accounted for by the reserve, and use only the two residues in a *single* opposite pair. In particular with two negative primes put in by hand at a negative level, a third negative prime must occur. Can the three negative marks cooperate with the original four axes and one entire remaining cofactor? This test dispenses with the generator requirement altogether. I keep `T=(log p)^64`, the same b,R and `t≡3 mod 8` as §6. I do **not** simultaneously require `m=(t−1)/2` rough or claim the projection theorem on the subfamily here.

**Theorem (relative to the §6 GRH and linear-sieve inputs).** For every sufficiently large hard p there are `≫T/(R log⁴ T)` primes `T<t≤2T`, `(t/p)=−1`, with

    X=(p+t)/4 = R q₁ q₂ W,    S=R q₁ q₂,
    T^.065 < q₁ ≤ T^.067,   T^.068 < q₂ ≤ T^.070,
    q₁,q₂ prime, (q₁/p)=(q₂/p)=−1,    every prime dividing W exceeds T^.14.

Here both marked primes occur just once; `W` has negative symbol mod t, so at least one further prime q₃ to odd multiplicity has `(q₃/t)=(q₃/p)=−1`. We can require the §10 conclusion on **every one** of these rows, and then extract `≫T^.055/log⁴ T` rows in one interval of length `T^.065` with all `X/R` pairwise coprime. This is privacy within the selected cluster, **not** a claim that the marked factors exceed T or occur in no other row of the dyadic interval.

*Proof.* First sum over candidate q₁,q₂. In each band the negative primes have reciprocal sum bounded below by a positive constant. Indeed the GRH log-weighted prime sum with χ_p twist has error `O(√y log² p)` up to y, uniformly `o(y)` for `y≥T^.065` since `2/64<.065/2` (margin `T^{−.00125}` in the relative error, asymptotic only). Apply partial summation (or use dyadic intervals) and PNT. For each pair choose the one class

    p+t ≡ 4 R q₁ q₂ mod 8 R rad(R) q₁ q₂.

It is reduced, imposes `t≡3 (8)` and makes W coprime to `2R`. As in §6 count primes t with `(t/p)=−1`, sieving W by primes up to `T^.14` except those of `2R q₁ q₂`. For squarefree d composed of these sieving primes the condition `d|W` is one additional reduced class `t≡−p (d)`. Log-weighted main term and error are

    T / (2 φ(8 R rad(R) q₁ q₂) φ(d)) + O(√T log² p).

Use the lower linear sieve at level `T^.30`, `s=.30/.14>2`. The local densities `1/(ℓ−1)` have dimension one uniformly, since deleting the two moving primes changes the product only by bounded factors tending to 1 (and only reduces dimension upper products). The error `O(T^{.80+2/64})` per pair is negligible even against `T/(R q₁ q₂ log T) ≫ T^.85/log T`. Removing the log weight and summing yields `≫T/(R log² T)` incidences.

For the multiplicity M(t) of pairs, `Σ_t M(t)²≪ T/R`. Indeed after dropping the signs, sieving and primality of t, a pair of pairs with lcm L of the four marks costs `O(T/(RL)+1)` rows by CRT. The reciprocal lcm sum is bounded by Mertens on the two bands (separate repetitions), and the unit errors sum to `O(T^.28)`. Cauchy gives the asserted row count. Exclude every t with `R q²|X` for any q in either band: by CRT there are `O(T^{1−.065}/R+T^.070)` such rows. This finishes the roughness condition including the two marks. Reciprocity gives `(q/t)=(−t/q)=(p/q)=(q/p)` on each odd prime factor of X, and `R` is positive in symbol by §6. Consequently W has the asserted negative factor. Finally use partition into intervals and `gcd(X_t,X_{t′}) | t−t′` for the privacy assertion. ∎

## 10. Trying to pay with that same cofactor

**Split theorem (elementary exception count).** At all but `o(T/(R log⁴ T))` rows of §9, simultaneously for every permitted choice of the marks, the following is necessary for any completion of `4/p` after `1/X`. There must exist positive integers `a,b′,u,v,h`, `δ∈{0,1}`, with

    a b′ | S,    h u v=W,     a u + b′ p^δ v ≡ 0 mod t,
    min(hu,hv,uv) > T^.82.

In particular no use of **one opaque W** plus any selection of the reserves and q₁,q₂, even with p itself, can suffice. The second largest of h,u,v must exceed `T^.41`. If W is prime this is impossible. The sizes are necessary for the prime band in §9, not for arbitrary t.

*Proof.* The remainder is `t/(pX)`. For coprime t and pX the two-unit-fraction criterion gives opposite divisors of pX mod t with product dividing pX (`notes/z84/SUMPROD_EXPAND.md` §1). Indeed `(ty−pX)(tz−pX)=(pX)²`; dividing the first factor by pX gives a reduced ratio with numerator and denominator of product dividing pX. Assign p, if used, to the second side and separate the full S-part using coprimality with W. This gives the first line. It is also sufficient: for `A=a u, B=b′p^δ v`, use `y=(pX)/(AB)·((A+B)/t)·A` and likewise z with B.

For the second line fix the two marks, a,b′,δ. Use the actual equation `4S h u v=p+t`. According to which two variables have small product, t must divide, respectively,

    hu:   4 S a h u² + b′ p^{δ+1},
    hv:   a p + 4 S b′ p^δ h v²,
    uv:   a u + b′ p^δ v.

All are positive, with log `O(log p)` for pair product at most `T^.82`. Therefore the number of t is at most

    T^{.14} · T^{o(1)} · O(T^.82 log T) · O(log p/log T)
      ≤ T^{.96+1/64+o(1)},

using the two bands, the divisor bound on S, the hyperbola count and the distinct large prime divisors of each integer. This is negligible as claimed. ∎

**Where the argument stops.** On this cluster q₃ exists but might itself be all of W. Treating q₃ as a separate slot makes the problem finding another sufficiently large part and an **exact** congruence with these factors. Even if W has two such parts, size alone does not give the second line's target residue. Neither a uniform upper nor a uniform lower bound for the number of successful levels follows from the estimate on unsplit hits. F1–4: the prime marks use actual negative input signs absent at odd squares, the levels preclude halving X, no extension to composite n is used and no finite exception panel is covered by the asymptotic. The prime sums are over auxiliary marks and levels at the one p, not an exceptional-set estimate over p.

## 11. Proposed pivot, not another projection

A hypothetical failure has primitive Gaussian representations `Nβ₁=p+1, Nβ₂=4p+1`: a prime `q≡3 mod 4` dividing either number already gives a star hit (endpoint u=1 or middle C=1, respectively). In the hard class also write `Nα=p`. The pure supports are sterile; compare `Z73_PROBE_FORCING.md` §1, `Z69_MINE.md` §4.3. Try **mixed** norm frames with prescribed linear combination `n=u+2v`. If `β₂ conjugate(β₁)=U+iV` and `a=2p+1−U`, direct norm expansion gives

    N(uβ₁+vβ₂) = p n² + (u+v)² − 2a u v,
    V² = (4a+1)p − a(a−2).

An odd q coprime to p dividing V gives a prescribed rational residue of p when `gcd(q,4a+1)=1`. Test whether positive f,b can be found with `q|pf+b` and `4fb|q+1` (Type II, `notes/z84/GEOM_LATTICE.md` §2). This requires the **entire** second divisibility, not a short vector. V itself is too small a menu: already at the star zero p=409, the nonnegative coordinates of all β₁ up to permutation are (7,19),(11,17); for β₂ they are (26,31). Thus `|V|∈{101,241,277,407,711,771,783,813}`. The eligible q are `3,11,27,79,87,271,407,711,771,783`; for each, every `f|(q+1)/4` gives `f·(−409f mod q)>(q+1)/4` (least positive residue; reproducible by the elementary loop below).

```
for q in (3,11,27,79,87,271,407,711,771,783):
    m = (q+1)//4
    assert all(f*((-409*f)%q)>m for f in range(1,m+1) if m%f==0)
```
 More generally the challenge is to make the mixed coordinates vary freely without losing their arithmetic link to p. One way to attempt this is to let the two columns undergo different denominator-cleared rational rotations with integrality in the *combination*, not separately. Fixed finite representations, fixed Pell menus and unbounded unit multiplication without an in-height output would not solve this. This pivot is preliminary, with no transfer from the sign-turn results.

## 12. R2a: try an automatic middle payment instead

I retired the Gaussian route: neither a mixed content nor changing the frame picks a residue with a paid lift (compare `notes/z84/GEOM_LATTICE.md` §8, `notes/z88/EXTRACT.md` §§2,14, `notes/z90/JOINT.md` §§8,15, `notes/z94/STANDARD.md` §7, `notes/z95/INTERIOR.md` §3). I tried to use the **positive** difference of two reciprocal endpoints

    u=(p−1)/4,  v=pu,   4/p=1/u−1/v.

No sign change of an Egyptian denominator. Insert two rational points `u<A<B<v` to give three positive reciprocal differences. Unlike `BRAINSTORM/farey_chain_frieze.md` §1 this does not ask for adjacent Farey fractions. The idea is to force an **interval** where *any* landing works, not another determinant-one condition.

Write `A=U/h`, `B=V/h` on any common grid, with U,V,h positive integers. The first and last differences are unit fractions exactly when

    U=hu+d,   d|hu²;      V=hv−e,   e|hv².

Indeed the first and last denominators are `x=u+hu²/d` and `z=hv²/e−v`. The middle width in grid units is `g=V−U=4hu²−d−e`; one needs `hg|UV`, giving `y=UV/(hg)`. Preallocate `h|de`, so `h|UV`. With L the least positive nondivisor, it suffices to have `0<g<L(UV/h)`. For instance one can divide h between d,e, prearrange divisors of U and V after that division and insist their product is a multiple of `lcm(1,…,H)`. Then **any** gap through H pays. The idea is to force an overlap between these two sets by making h large. This is far stronger than payment. One cannot use just the common content `C=gcd(U,V)` for this: `g<L(C²/h)` with `h|C²` implies `g≤2`, since `C|g` and for g>1 one would need `g−1|C²`.

## 13. Width theorem

**PROVED.** For prime p=4u+1, u≥4, every positive gap satisfies:

* If `p|z`, then `g≥√(hu/8)` at **every** h.
* Otherwise, if `h≤u/4`, then `g≥u/(4h)`.

*Proof, first case.* Suppose `g<√(hu/8)≤hu/2`. Since `z+v=hp²u²/e` is divisible by p, `e|hpu²`. Also `e>3hu²−hu/2`, so `e=pm` with `m|hu²`, `hu/2<m<hu`. Put `k=hu−m`. Then `m|k²` and `m|ku` by reduction of `h²u²` and `hu²` modulo m. Therefore `k≥√m>√(hu/2)` and `k>h/2`. Now `d=pk−hu−g>ku`. Both d and m divide `hu²`; their gcd divides g. Therefore `g≥dm/(hu²)>k/2`, impossible.

*Second case.* Now `p∤z+v`, so `e=p²m`. Suppose `g<u/(4h)`. Positivity forces `m<h/4`; put `H=h−4m≥1`. Then `4Hu²−d=(8u+1)m+g<u²`, since `m<u/16`. In particular `d>3u²`, so `j=hu²/d` is an integer less than `h/3`. Thus

    (4Hj−h)u² = j((8u+1)m+g).

In particular `i=j(m+g)/u` is an integer, `0<i<j`, and `(8i−4Hj+h)u=8jg−i`. But the right side is strictly between 0 and u, since `8jg<2u/3`. ∎

**Corollary.** For large p, the automatic interval requires `p∤z` and `h≫p/log p`. Indeed `L(N)=O(log(2N))` by the growth of the lcm (e.g. PNT), and `UV/h<hv²`. The first lower bound beats `O(log(ph))` uniformly for h≥1. For `h≤u/4` apply the second; larger h already suffice for the necessary lower bound.

**What is left at large grids.** Any paid pair has `h≤p^{O(1)}` on the *least* grid: put `k=x−u, l=z+v`, then

    A=u+u²/k,   B=v−v²/l,   h₀=lcm(k/(k,u²), l/(l,v²)).

All denominators are polynomially bounded: in increasing order the first is at most `3p/4`, the second at most twice p times the first by the positive remainder, the last at most p times their product. A redundant refinement `h=m h₀` multiplies g by m too, so the automatic interval forces `m≪log(ph)`, hence `log h=O(log p)`, `g=O(log p)`. Now `p∤z` implies `p|V`, and `p|x` would imply `p|U` since `U=h u x/k` with k prime to p. Since `g=O(log p)<p` for large p, `p∤g=V−U`, so `p|V` precludes `p|U` and hence `p∤x`. Now p divides only y: **Type I with the p-slot in the middle**.

For this orientation there is a further necessary condition. Since `p∤l`, the least index is `h₀=N/(N,u²)` with `N=lcm(k,l)`. The unscaled gap is

    B−A = u²(4xz−p(x+z))/(kl),

and `4xz−p(x+z)=(4k−1)l−p²k` is divisible by `(k,l)`. Thus **`u²/(N,u²)` divides g**. Any proposed dense-grid crossing must cover all but `O(log p)` in multiplicative loss of the square u² using just these two shifted denominators. A positive argument on this route would have to get that coverage *and* an interval, not just make A and B close in real distance.

**Test (CERTIFIED below, independent Fraction replay in R2 review §5).** `(ulimit -v 900000; timeout 14 uv run --offline --no-project --with sympy python -B scripts/z97_reciprocity_width.py)` exhausts all admissible d,e on the indicated grids and checks paid triples by cross multiplication. Even the weaker hope that integer intermediates suffice fails at p=20521: no hit on h=1, but h=2 has `(5133,9585022,10001401854)`. At p=48409 grids 1,2,4 miss while 5 pays. These are exact payments, not small-gap certificates.

**Screen.** This uses all possible endpoint splittings on each grid, no fixed polynomial menu, p-average, signed repair or new frame equality. The tie is `hg|UV`; the least-nondivisor proposal was intended to pay it on a whole interval. B3–4: no main-term or full-coset argument. Prime p forces the resulting triple to be strict Type I or II; that step cannot be assumed at composite n, and strict hits are impossible at odd squares by T1. The interval identity by itself is **not** square-sensitive: it uses the positive difference on a specific n and has no proof of supply. For numerator 8 the same endpoint construction would require `u=(p−1)/8`, not integral at 11,131, and no supply is asserted at 17,241. No strict-type claim at 4545 or other Z₇ inputs, nor a star claim at 409. This is a pressure test of a construction, not a proof of ES.

## 14. R2b: freeing the endpoints

Allow the last endpoint to be any `1/V`, V a positive integer; the first is now `4/p+1/V`. Work with the rational heights themselves, *before* inversion. Given positive integers x,z such that `R=4/p−1/x−1/z>0`, put in lowest terms

    F=4/p+1/V−1/x=f/c,   D=1/V+1/z=d/b.

Then `1/F,1/D` are the intermediate points in the notation of §12. On the **least** grid `h=lcm(f,d)` the gap g and the number through which to check divisibility are

    g=(fb−cd)/(f,d),       h/(FD)=bc/(f,d).

Since `(f,d)` is coprime to bc, the interval requirement includes `(f,d)=1`. Thus if `H≥fb−cd>0` and `lcm(1,…,H)|bc`, we get the exact solution with `y=bc/(fb−cd)`. This is a genuine range of permitted integers in the last expression, not a general supply of x,z or d. Refining the grid by m cannot help: `m·lcm(1,…,g)` divides `lcm(1,…,mg)`. I test g≥2 on the least grid to avoid a vacuous g=1. In fact g=1 with no lower bound on the width admits the following circular construction from **every** Type I triple: take p-divisible y, V=x. Then F=4/p and `D=4/p−1/y` has reduced denominator `y/p` (write `y=p Y`, `p|4Y−1`); the difference is `1/y`. Allowing a completely free positive rational translation is even worse: translate by `1−1/z`, so D=1 and the gap simply becomes the reduced numerator of R.

**Early test, inverse search (elementary proof of completeness).** For an already paid ordered triple, `(f,d)=1`: any common prime would divide the numerator of `1/y`. Thus `g=bc/y`. Since `F=d/b+1/y`,

    c=by/gcd(b²,yd+b),   g=b²/gcd(b²,yd+b).

For each g with `lcm(1,…,g)|g y` try `b|g y` and `e|b²` with `d=(e+b)/z` integral and `(d,b)=1`. Indeed `e=dz−b` must divide `bz` because `V=bz/e`; multiplying by d shows `e|b²`. Conversely `e|b²` and `gcd(d,e)=1` imply `e|bz`. Check the formula for g and reconstruct V. Only `g<4·bit_length(y)+4` need be tried: `lcm(1,…,g)≥2^{g−1}` (standard lcm bound; e.g. `lcm(1,…,g)` is a multiple of each `g binom(g−1,j)` by the prime-power floor formula), already too large past that cutoff. The underlying triples are enumerated by choosing the smallest a between `p/4` and `3p/4`, factoring `( (4a−p)b₁−pa ) ( (4a−p)b₂−pa )=(pa)²`, and permuting.

**EVIDENCE (one engine; postselection).** `(ulimit -v 900000; timeout 14 uv run --offline --no-project --with sympy python -B scripts/z97_reciprocity_translate.py)`. All selected inputs admit a gap ≥2. In particular at 3361 the least V among these certificates is **102**, with `x=969,y=403844316,z=6324,g=2`. At 20521 and 48409 the script finds g=2 at V=112,34 respectively; 21529 admits g=8 at V=60. Only the small-panel second loop computes minima. No example implies a way of obtaining V or the two ends before the triple.

## 15. Is there room to force the landing?

**Spacing (elementary).** Given x,V and a candidate denominator b, the integer `fb−cd` as d varies has step c. In fact `c>√(p/8)` for large p. If `c≥p/8` this follows immediately. Otherwise `1/V=F−(4/p−1/x)≥1/c−4/p>1/(2c)`, so `V<2c`; distinct fractions give `4/p>F−1/V≥1/(cV)>1/(2c²)`. Similarly `b²+b≥z>p/4` by the e formula. On the other hand any successful interval has `H=O(log p)` since `bc=g y≤H y`, y is polynomially bounded as in §13, and the lcm grows exponentially. Thus at fixed b at most one numerator is in range. Even for a width H>1 the required residue `(fb mod c)` has to be in the first H positions (and `d/b−1/V` has to be a unit fraction). This does **not** preclude varying b jointly with d; it explains why paying a width is not enough to round in the dual numerator.

For a second, denominator-side test I tried to obtain two consecutive candidate z below the equal split at the same x. The assertion that such a pair must exist even among *all* completions is already false at 97, 193, 241, 577, 2521 and 3361 (same enumeration, `z<y`); it holds at 73,337,409. Not an eventual refutation.

## 16. Make b and d move together: an automatic last step

**Positive construction (elementary).** This avoids the large step c, and both endpoints can be chosen *before* rounding. Take `T/N=4/p−1/x>0` in lowest terms with `T≥2`. For any V≥1, retain `F=f/c=T/N+1/V`. Put

    W=V f−c,     J_W=lcm{1≤i<W : gcd(i,W)=1}.

If `J_W|c²`, there is an ES triple with first term `1/x`. Indeed take `d=⌊f/W⌋+1`, `b=Vd−1`, `z=Vb`. These are positive (`f/W>1/V`); `D=d/b=1/V+1/z`. The raw determinant is now

    G=fb−cd=W d−f,     1≤G<W,     (G,W)=1,      W b−V G=c.

Here `(W,f)=1` and `W≥T` as seen below. Thus **every possible coprime rounding error** in the step pays, since `G|bc` iff `G|c²`. Use `y=bc/G`, without another condition. This is a sufficient interval in the raw determinant; unlike the inverse search, it does not postselect a solution. In fact once paid the raw and least-grid gaps agree.

**The translation can actually unlock this step.** For `p≡1 (24), 385|p+3`, take `x=(p+3)/4`, so `T=3`, `N=px` odd and divisible by `385=5·7·11`. At V=1 the criterion fails (`2∤N²`). At V=2, `Q=1` in the formula below, `W=12`, `c=2N`, `J_W=385`; thus the larger step is paid, with no restriction on the particular error. At `p=47737`, G=11 gives `(11935,9836512775725790,189913702)`, directly checkable by cross multiplication. This progression is outside 𝔐 (`p≡2 mod 5`).

Example of supply in 𝔐 (not new coverage): for any prime `T>7` congruent to `311 mod 840`, let `M=lcm(1,…,T−1)`. For primes `p≡−T mod 4M` take `x=(p+T)/4, V=1`; `gcd(px,T)=1`, `N=px`, `W=T`, `c=N`. These p are hard-class primes (`−311≡529 mod 840`); both progression choices are infinite by Dirichlet. This example already contains e.g. the available opposite residue `T−1` in x. It illustrates the cost of the sufficient hypothesis, not a way around B1.

**Test on all V, even allowing x to move.** Write `Q=gcd(N+TV,NV)`. Then `W=TV²/Q` with `Q|V²` because `(N+TV,T)=1` and `Q|TV²`; also `c=NV/Q`. At each prime ℓ not dividing W the ℓ-valuation of c is at most that of N (Q has the full ℓ-valuation of V²). Therefore `J_W|N²` is necessary. Moreover for `W≥256`,

    J_W ≥ 2^{W−1}/W^{log₂ W} > 2^{W/2},

since at most `log₂ W` maximal prime powers are removed from `lcm(1,…,W)` and `1+(log₂ W)²<W/2`. It suffices to check multiples W of T below `max(256,4 bit_length(N))`. The script's `hurdle` loop tests this weaker condition over every x in an actual triple, which by the implication is enough for a **negative** test of the construction. None qualifies at `241,409,2521,3361` (EVIDENCE). In contrast §14 found automatic intervals at each by starting at paid triples. The full coprime-error hypothesis is not necessary for an individual landing.

**Screen and decision.** B1–6: single-input elementary test; no scale or averaging transfer. Forcing a full set of possible errors by small factors is exactly where the coverage obstruction matters. Neither the spacing calculation nor the rounding step itself distinguishes a square or numerator 8; they cannot be extrapolated to a universal argument. At odd squares the strict prime-type inference is unavailable; the 8-analog has no paid triple at 11,17,131,241 and the log-power supply in §6 cannot simply be halved. No assertion on composite zeros. The 409 test concerns ES, not a star hit. Variable endpoints really can give room to round, but I have no way to ensure the actual small residue without covering many errors or starting at a paid pair. I would retire this route, not iterate further grid bounds.
