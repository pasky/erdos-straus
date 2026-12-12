## §0
Result: A two-sided integral norm transport works for infinitely many pairs of distinct primes 1 mod 840 with neither norm factor fixed and no old Type I chart of the supplied witness firing at the target. Label: PROVED (rel. Dirichlet); EVIDENCE (one-engine test)
Scope: An individual donor relation, not propagation of ordinary ES failure and not an ES proof. No uniformity over donor witnesses or prescribed targets.
Review: none
Triage: NULL
STATUS delta: none

## 1. Try to make both complementary factors move

Suppose p is the least failing input, hence a prime in the Mordell classes. One can use **all** the smaller inputs, but not prescribe the witness at a particular one. In particular a prime donor q might have no Type I witness. I work first on what can actually be done given one. Retaining a pair of denominator ratios just seeks divisors at the target. Scaling all ET coordinates is excluded by `Z59_CONV2.md` §4 (Type II); keeping one slot after scaling is not the goal either (`Z74_ONE_SLOT.md`). A level fixed by the donor slice, a norm-coordinate block of already soluble inputs, and a shared level with reselected split do not force anything here (`AMPLIFY_EXCEPTION.md` §3, `NONCONG_LIFTS.md` §§1,3, `PROPAGATION_CLOSURE.md`).

Use the Type I data of `Z62_INVERSEF.md` Thm 3.2 at prime q≡1 (4):

    a+b=ce, 4dab=qe+1,  x=acd, y=bcd, z=qabd,
    t=4x−q, u=4y−q, D=c²d,  tu=q²+4D.

All parameters are positive; t,u are positive and prime to 4cd. The norm equation follows by expansion. Keeping t and D and requiring p²≡q² mod t just gives an old chart with an extra linear divisibility (`notes/z78/WILD_ES.md` §6). Instead try to carry **both** t,u as proper factors and allow the imaginary coordinate c to change.

**Forward step.** For integers r,s≥0 with c|r+s set

    A=a+tr, B=b+us, H=(A+B)/c, J=(r+s)/c+4drs,
    N=4dAB−1, G=gcd(H,tu J), h=H/G, j=J/G.

Here H is integral since t≡u≡−q mod c. Expansion gives exactly

    N = qH + tu J.

Thus G|N and the following is an actual new input and solution, with **no** target factorization test:

    n=N/G=qh+tu j,  C=ch,  A+B=CG,  4dAB=nG+1,
    4/n=1/(ACd)+1/(BCd)+1/(nABd).

Moreover `4ACd−n=t(h(1+4cdr)−uj)` and `4BCd−n=u(h(1+4cds)−tj)`. The parenthetical quantities are positive but need not be integral when G shares factors with tu; the genuine simultaneous divisibility holds e.g. if `G|J`. In that case with `j=J/G` the norm cofactors multiply to `h²+2qhj+tu j²`, exactly the norm of `h+(q+2√(−D))j`. If `r+s>0`, n>q. No target primality is needed for the identity.

**Gap.** At a prescribed prime p the equation to force, for some smaller donor and some r,s, is `p=qh+tu j`. No prime-output assertion for an unconstrained sequence of r,s would be enough. In particular the apparent two free parameters are not itself amplification: G is a gcd with a moving integer, and `N=pG` still has to hold. The converse obstruction `tu|p−qh` in the integral-j branch can be strong. Test this before depending on divisibility of either norm factor.

## 2. Screens (assessment, first pass)

|Screen|Where it enters|
|---|---|
|F1 odd squares|The target identity is Type I; odd squares cannot be outputs by `Z62_INVERSEF.md` Lemma 3.3. At p prime the type also forces `(d/p)=−1` (`notes/z84/GEOM_LATTICE.md` §2), hence a donor of wrong character cannot work.|
|F2 numerator 8|The 4 in t,u,N is used literally. The algebra alone has a uniform version, hence cannot alone force the output (8/11, 8/17, 8/131, 8/241). No C-even claim at the 12 R₈ zeros in `data/z58/screens`.|
|F3 composites|No assertion that the 285 composite (★) zeros have such inputs; not using composite ES to give normalized solutions at 4545 or Z₇.|
|F4 restricted primes|No implication from failure of (★), 𝔊* or another line to ES failure. Even 3361 fails the proposed reverse rule (§4); no coverage claimed at 322030801 or near-squares.|

B1–B6: growing r,s, no assumed two-sided error or average, no pigeonhole by counts of donors, no signed reflection, no assumed class hit by reciprocity. The unresolved tie is `G|A+B, 4dAB=pG+1`, not just a local or genus condition. `Z62_INVERSE.md` §§2–3 and `Z62_INVERSEF.md` §§2,6 concern a different, single-line inverse question. No change to the status of ES.

## 3. Both factors change even between hard-class primes (PROVED rel. Dirichlet)

Take `r=ce K`, `s=ce L`, K,L positive. Instead of the greatest common divisor in §1 use the common divisor e (indeed e divides H and J). The formulas give

    A=a+tce K,  B=b+uce L,  h=1+tK+uL,  j=K+L+4c²de KL,
    p=qh+tu j = q+4dc(btK+uA L),   C=ch,
    (4ACd−p)/t = (1+(t+q)K)²+4D K²,
    (4BCd−p)/u = (1+(u+q)L)²+4D L².

Indeed `4c²de=t+u+2q` and `tu=q²+4D`, giving the last two independent norms by expansion. Both quotients exceed one. For prime output p the canonical G must equal e: `N=pe, H=he, 0<h<p`. The change of c and both of a,b is not equation scaling. In particular at the new input neither of the old actual denominators x,y is retained.

**Prime pairs.** There are infinitely many distinct primes q, and for each infinitely many primes p>q, both 1 mod 840, with such a transfer for which **all** the Type I tests with the original fixed chart data of the supplied witness fail at p (both orders, `notes/z78/WILD_ES.md` §6 Lemma E). This does not exclude other chart data at either prime. It does not assert that p has no solution of smaller period, or that a transfer works on every solution of q.

Start with

    q₀=2521, (a,b₀,c₀,d,e,t,u₀)=(17,91,4,11,27,471,13495),
    K₀=5, L₀=84, p₀=50746823138761,
    (A,B,C)=(254357,122426731,4543744).

Here `te=4a²d+1`. Let `M=840·17·13·471·13495·2356`. Both q₀ and p₀ are units mod M, `gcd(13495,2356)=1`. First vary `c=4 mod M` upwards, keeping a,d,e,t fixed, `q=4acd−t`, `b=ce−a`, `u=4bcd−q`. This preserves `4dab=qe+1`, and gives infinitely many prime q by Dirichlet (`gcd(q₀,4ad M)=1`). Fix one. Choose arbitrarily large `K=5 mod M u`. Put `P=q+4dc bt K`. Then `gcd(P,4dc u A)=1`:

* P≡q mod 4dc and q is prime larger than each of 4,d,c;
* `Pe+1=4d A b`;
* `P=q(1+tK)+tu K`, where `(q,u)=1` by `tu=q²+4c²d`; `1+tK≡2356 mod u`, and u≡13495 mod 2356.

Vary `L=84 mod M` upwards. The progression `p=P+4dc u A L` is reduced also at M since p≡p₀ there. Dirichlet now supplies infinitely many p. Both K and L can therefore be large at each fixed q.

For every such pair `(p−q) mod 17,13` gives `4,10` respectively, and `(p²−q²) mod 471,13495` gives `432,2720`. The first two inequalities obstruct I1 for a and b respectively (13|b), and I4. For I2 one would need `t|p−q` or `u|p−q` by the linear root (a is a unit mod t and b mod u since q∤ab); I3 needs one of these divisibilities for `p²−q²`. Both are impossible since t=471 and 13495|u. This last test includes **all** switched roots of the old level. In particular this is not just inverting a pair of residues at unchanged levels. On the other hand, **after** q and K have been chosen we do use a progression at a new level; the argument does not solve rule Λ of `PROPAGATION_CLOSURE.md` §4.

## 4. Pinned-input test (EVIDENCE)

Test the broader §1 rule with **both r,s positive**, arbitrary prime donor `q≡1 (4)` below p, not requiring j integral. A reverse search avoids guessing which donors have useful solutions. List all `(A,B,C,d,G)` at p, including nonprimitive ones, ordering A≤B. Indeed `x=ACd` is the smaller p-free denominator, and `p/4<x≤3p/4` since the other denominator `pABd≥p`. Enumerate `Cd|x`, `C|Cd` and `B=(pA+C)/(4x−p)`. For each such output, `t<A`, `u<B`, hence `q²<AB`, and `c|C`. Try all such q,c and all ordered `tu=q²+4c²d`, recovering a,b and r,s by division. Reapply the forward step and compare. Interchanging the output order just interchanges the arms. The rows below count output data, **not** distinct triples.

    p     193 409 577 2521 3361 5569 9601 23929 83449 102001
    rows    4  11  11    6   13   20   20    98    35     53
    links   0   0   0    0    0    0    0     0     0      0

Replay (single lane, Python integers, `Fraction` for the output and trial division for primality, includes the successful prime pair of §3):

    ulimit -v 900000
    timeout 60 uv run --offline --no-project python -B scripts/z91_amplify.py

Thus the positive prime-pair theorem does not give a viable total induction as it stands. Both arms spend at least one full donor level and keep d; `q²<AB` is a cost even after *removing* the integral-j condition. The general missing step is to force something at the prescribed p, not to find more primes in the image. No implication for the existence of solutions at untested p.
