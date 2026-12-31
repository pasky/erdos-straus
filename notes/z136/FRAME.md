# FRAME — determinant two survives a global change of order

## §0

Result: Infinitely often the global minimum of `(D+1)(1+log height)³` over **all** negative labels is an unpaid determinant two, paired with a distant determinant two. The entire sublevel through `(log p)^(1−δ)` has just eight labels. Even signed rational rescalings mod p of all eight, followed by arbitrary positive lifts, miss all three full denominator tests (§1).

Label: PROVED relative to the inputs in §1. Ordinary primes. No prime tuple conjecture or GRH used.

Scope: A counterexample to **changing the objective** and to constrained exits from its minimizers. The height allows either sign and modular division. This is **not** a minimum of the unweighted D: in these examples the latter is zero. No proof or disproof of ordinary ES, even eventually. No priority claim.

Review: none.

Triage: BARRIER-SCOPED (compare z126 WILD, z127 WILD, z133 CONTRARY, z135 LOGJAM).

STATUS delta: none.

## 1. Exit and result

At a prime `p≡1 (840)` write `χ=(·/p)` and call `1<q<p` negative if `χ(q)=−1`. Use [MIRROR §18](../z111/MIRROR.md) and [AXLE §1](../z135/AXLE.md):

    r=[−p]_q,       s=[−1/p]_q,       D=(rs−1)/q,
    v=(p+r)/q,      u=(ps+1)/q,       u=sv−D,       ru=pD+v.              (1)

Brackets use least positive residues. A negative q at D zero or one pays by the five-slot test; **even** q give AXLE's one-leg target. For a different exit, replace q by k and try **every** divisor split at each of

    X=(p+k)/4,          pS=p(k+1)/4,          pY=p(pk+1)/4.                (2)

Here `k>0`, `k≡3 (4)`, `p∤k`, with **no** upper bound. An exit means a positive solution for `4/p` containing that denominator. Equivalently two positive integers of product dividing `pX,pS,Y`, respectively, add to zero mod k: subtract the displayed reciprocal and reduce the ratio of the two remaining denominators. Conversely if `ab|N, k|a+b`, then `k/N` splits with denominators `N(a+b)/(ka), N(a+b)/(kb)`. This is the ordinary test, not a subgroup or repetition test. For S the p-letter is necessary by size.

A large label need not be expensive to specify. Put

    h(q)=min {max(|a|,b): q≡a/b (p), a∈ℤ, b>0, p∤b},
    E(q)=(1+D(q))(1+log h(q))³.

**Theorem.** Fix `0<β<λ<1/3` and `0<δ<1−3λ`. For arbitrarily large primes `p≡1 (840)` with a boundary ★ solution, there is a prime `f≡11 (20)`, `log f ∼ (log p)^λ`, with

    p+5=6 f W,            W≡11 (20).

The **complete** negative sublevel `E(q)≤(log p)^(1−δ)` is

    q         f    2f    3f    6f     W    2W    3W    6W
    D         4     2     3     4     4     2     3     4
    h         f    2f    3f    6f    6f    3f    2f     f.               (3)

In particular `2f` is the unique global optimizer, also if only even labels are allowed. For **every** q in (3), take any k as in (2) satisfying

    k ≡ ±(a/b) q^σ mod p,      σ=±1,      1≤a,b≤exp((log p)^β).          (4)

Then all three tests (2) miss. This includes W itself, of order `p^(1−o(1))`; the modular division and arbitrary lifts in (4) are important.

The pair and the eight shapes at price five come from [z127 WILD §2](../z127/WILD.md). That note uses actual divisors of one shift; (3) compares **all** labels, including ones unrelated to the shift. [z126 WILD §§1,6](../z126/WILD.md) isolates a two on ordinary prefixes; [CONTRARY §§5–7](../z133/CONTRARY.md) gives exclusions on prescribed finite lists of shifts (all remote divisors under Dickson). [FREE §1](../z110/FREE.md) and [BYPASS §§6–9](../z133/BYPASS.md) separate short words by **positive** height. Here the price is the determinant itself, not length, and the obstruction allows growing determinants. The targeted slot veto uses a relative **upper** sieve on the avoided fibre; an absolute exceptional count for a small planted label need not be smaller than the population. Unlike [LOGJAM](../z135/LOGJAM.md) we do not close a pool under unbounded feedback.

**Inputs.** Quadratic reciprocity, divisor bounds, Mertens, fixed-progression PNT. For the sparse fibre and prime transfer we use [BYPASS §§4,6,8–9](../z133/BYPASS.md), specifically the higher moment potential, ordered-square energy (7), local deletion estimate, projection and clean-subsequence arguments, not the general alphabet moment sketch of §3 there. Thus also the cited [BLIND §§2–3](../z111/BLIND.md), [STEER §§2–4](../z111/STEER.md), [WILD_ES §§8,9.3](../z79/WILD_ES.md), OMEGA10–11 and H4 Lemma 5 inputs (digit matching, Montgomery density, zero-free region, Landau–Page, smoothed explicit formula). The use of these internal inputs is at their proved interfaces. §5 adapts [CROSS §4](../z121/CROSS.md). The five-slot implication above uses [DEDEKIND_ES §4](../../DEDEKIND_ES.md); no pointwise existence follows from any sieve in this note.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit at an odd square. Negative signs on the tested periods are essential. No claim about scaled solutions.|
|F2 numerator eight|The boundary uses a divisor 3 mod 4 of `p+1`, and (2) spends divisibility by four. No conclusion at 8/131, 8/241 or on the even-C line.|
|F3 composite zeros|The p-letter, character and split into one or two p-slots use primality, not an assertion at 105 or 4545.|
|F4 restricted primes|Both types and all three slots remain available in the test. No claimed success of ★, López A or a fixed field at 409, 2521 or 3361.|

## 2. A small determinant at a small *signed* height

Here p is prescribed. Write `d=D(q)`. If `h=h(q)` and `100(d+1)h⁴<p`, every reduced representative of that height is **positive**, and one of the following necessary congruences holds. A row is indexed by the indicated data; n is its period. In the last two rows the variables refer to (1).

    A: n=q≤h,   r | dn+1,             p≡−r mod n;
    B: n=u≤h,   s | n+d,              p≡−1/s mod n;
    C: n=rv,    r,v≤h,   (r,v)=1,     p≡−r mod v,   p d≡−v mod r.       (5)

Keep only unit residues with Jacobi sign −1 at the odd part of n. In C require `(d,r)=1`. In each case `χ(n)=−1`: indeed `q u≡1` and `q v≡r mod p`. This ensures the lists contain no unit-square atom. A and B have `n>1`, as does C.

To see completeness, write `q b=i p+ε a`, `u a=j p+ε b` for the representative `ε a/b`, `a,b>0`, `ε=±1`. If either coefficient of p vanishes we have A or B with positive sign. Otherwise both are positive, `q,u≥(p−h)/h`, `s=(qu−1)/p≥p/(5h²)`, `r=(dq+1)/s≤5(d+1)h²`. Now `1≤i≤b` and `i r≡ε a mod q`. Since `ir+a<q`, we must have `i r=a`, `ε=1`; then `iv=b` and reduction forces `i=1`. This gives C including its congruences. Thus a change to a small fraction does not give a new free divisor: it tests a small label, an inverse label or the literal pair `(r,v)`.

### 2.1. The exceptional digit

Use a growing dyadic scale `N<p≤2N`, `L=log N`, and choose

    H=L^(1−δ/2),      T=exp(4H^(1/3)),      log f ∼ L^λ,   f≡11 (20) prime.

Forbid (5) for `0≤d≤H`, using the individual variable cutoff `T_d=exp(2(H/(d+1))^(1/3))` in place of h. Thus `n≤T`. This covers the desired sublevel for large N. We shall pin `p≡−5 mod f` and require that `W=(p+5)/(6f)` have **no prime ≤T**. The second requirement will be imposed by individual residue exclusions, not primality.

For `f|n`, discard atoms incompatible with the pin. The following exceptional contacts may be **left out** of the exclusion list, since every actual trial in them is either impossible or in (3):

* A with `r=5`. Then `q|p+5`, so `q=f m, m|6`.
* B with `v=(u+d)/s=5d`. Here `d>0` and `ru=d(p+5)`. Write `5s−1=i f`, so `u=d i f`, `i|6W` and `i≡4 (5)`; impossible since `i≤T`.
* C with `f|v, r=5`. Now `v=f m, m|6`, so `q=6W/m`.
* C with `f|r, v=5d`. Again `d>0`, so `r|p+5` by coprimality with d. Then `r=f m, m|6`, but `5|v|p+r` forces `m≡4 (5)`.

For the remaining compatible f-multiples the total unconditioned harmonic mass **per d** is `≪ L^C/f²` with some fixed C. In A use `rs=dn+1` with `s=(dn+1)/r`. The classes at f are `r≡5, s≡1/5`, both representatives `≫f` after the omission; `d=0` is impossible. Sum `1/n≤2d/(rs)` over the two progressions. In B `s≡1/5, v≡5d`, again both `≫f`, and `1/n≤2/(sv)` since `n≥f`. In C the two variables are either `v≡0, r≡5` or `r≡0, v≡5d`, both `≫f`. All sums use progressions modulo f with polynomially bounded log ranges. The exceptional rows are omitted only at f-multiples.

Finally `(f/p)=(−5/f)=−1` and `χ(W)=−1` by the product, since 2,3,5 have positive signs. All eight labels have `r=5`, so `d=[−1/q]_5` (the charge is below 5), giving the table since `W≡11 (20)` by `p≡1 (120)`. Their signed heights follow from the literal small fractions `m f` and `5/(m f)` (`m|6`); two different reduced fractions of these sizes cannot be equal modulo p by cross multiplication. They fit the sublevel by `3λ<1−δ`. Comparison within the table for large f gives the stated unique minimum.
