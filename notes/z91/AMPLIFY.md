## §0
Result: Nonwrapping on a region with no hits pins the Bernoulli constant; even optimal fractional coprime-scale rank packing gives o(p) against dimension (p−1)/4 (§§20–21). Canonical prices contract in geometric mean despite repeated deficits (§§11–12); the singular product (§13) is an exact test. Partial Fermat quotient tables have coset rigidity (§§15–16). The top moment is computable without hit data but its positivity test is an exact re-encoding (§§17–19); §14's common-rule obstruction requires odd g. The search-selected pair 953,1013 needs joint cancellation to handle arbitrary answers only under §10's unreduced-cost one-join convention; with fully reduced costs 1013 alone suffices. Mixed escapes cannot repeat with one factor allocation (§6), yielding superpolylogarithmic packets of nearly empty slots with a control showing how common they are (§7). The nonmixed exclusions are contrapositives of elementary transports (Type II switched, `AMPLIFY_EXCEPTION.md` Thm 2.2(a,b); Type I I1 e↔f, §5). Separately, a two-sided Type I transport works for infinitely many pairs of distinct primes 1 mod 840. Label: PROVED (rel. Dirichlet, Weil–Estermann, twisted Weil, Pólya–Vinogradov, PNT, van der Corput, fundamental lemma, ET Prop. 1.7, `DEDEKIND_ES.md` Thm 4.5/Cor. 4.6, and for §8 prime packet supply only Lean-checked Dirichlet GRH (Alpöge; unrefereed; deduction not formalized)); EVIDENCE (finite tests, replay coverage below)
Scope: Slot failure is not failure of ES at the smaller input. No proof of ES or propagation to even one full smaller exception.
Review: cross-model (Opus `data/z91/xreview/REVIEW_AMPLIFY_OPUS.md` through 1344695da, §§1–7; R1 addressed. Opus `data/z91/xreview/REVIEW_AMPLIFY_R1C_OPUS.md` §§8–10 through eea682f57, R2 addressed. Opus `data/z91/xreview/REVIEW_AMPLIFY_R2_OPUS.md` §§11–12 through 0144aa2c5; §11 replayed, no rough-regime computation in §12. Opus `data/z91/xreview/REVIEW_AMPLIFY_R2B_OPUS.md` §§13–14 through 7f27c0d17, independent replay. Opus `data/z91/xreview/REVIEW_AMPLIFY_R2C_OPUS.md` §§15–16 through 42090633b, independent 3361 replay. Opus `data/z91/xreview/REVIEW_AMPLIFY_R3_OPUS.md` §§17–19 through 65d990e62, S6 addressed. Opus `data/z91/xreview/REVIEW_AMPLIFY_R3B_OPUS.md` §§20–21 through 1fae8d7ea, S7/S8 clarified.)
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

## 5. R1b: the reciprocal permutation selects slots for elementary transports

Use `p≡1 (8)` prime. At each negative residue r in `[1,p)` let `s=[1/(4r)]` in that range, also negative. Put `u=p−s` and

    pq=4ru+1,  h=4r−q,  H=4u−q.

Then `4rs=ph+1` and `4u(p−r)=pH+1`. The same q labels the complementary pair `(u,p−r)`. Unlike the search at fixed p of `notes/z89/OBSTRUCT.md` §§9–11, look at the entire ordinary input **q**. At *any* positive integer q write `N=(pq−1)/4` when integral. For *every* `x|N` with `4x>q`, put `k=4x−q`, `v=p−N/x`. Then `v>0`, `4xv=pk+1`, `qv≡1 mod k`. No character condition is needed for this implication.

Suppose `4/q` has a triple with denominator x. Its residual `k/(qx)` is reduced. Thus for coprime U,V with `UV|qx` one has `k|U+V`, and conversely. This follows by reducing the ratio of the two remaining denominators. If the q parts of U,V are both 1, or one is q, then replacing q by `1/v` modulo k and clearing v gives two opposite divisors of `xv` modulo k. Indeed `(q,x)=1`, and in the second case the side not carrying q can absorb v. Their product divides xv. Hence `k/(xv)` splits and `4/p=1/(pxv)+k/(xv)` is solved. In particular failure at p rules out *every* such slot at every prime q, not just one type of triple. At composite q call the other cases mixed.

**Attribution and scope (Opus R1).** The nonmixed exclusion is just the contrapositive of elementary witness transports. For Type II at q we have `x=abd`, so `4x|pq−1` implies the switched transport `4ab|pq−1` of `AMPLIFY_EXCEPTION.md` Thm 2.2. For Type I put `x=acd, f=4acd−q`; `ef=4a²d+1≡1 mod 4ad`. Already `4ad|pq−1` gives `p≡−e mod 4ad`, so I1 fires with e and f exchanged (Type I to Type I; not literally the 4ab transport). Theorem 2.2(a,b) explains why isolation of exceptions under witness transports does not by itself amplify any failure. The contributions here are the mixed-split restriction (§6) and the supply and control (§7), not a new unconditional propagation to smaller exceptions.

## 6. Mixed splits cannot repeat on a common packet

Suppose `q<p`, `tD|N`, `1≤d≤D`, `d|D`, `x=td`, `4td−q≥c p` for a fixed `0<c<1`, and `t<p`. Assume the least prime of q exceeds `20D²/c`. For an actual split write

    U=A α f, V=B β g, AB|t, αβ|d, fg|q,
    L(4td−q)=Aαf+Bβg, Af≥Bg,

where f,g are the full q parts and the factors in t and d may be allocated in any one way. At a mixed split `f<q`, `L≤2D Af/(cp)`. If `f=1` then `g>1`, and `g|4(t/A)dL−α`. This is strictly positive by the split and is at most `8D²/c`, impossible. Thus `f>1`. If the **same** `(A,B,f,g)` works at d and d′, reduction modulo A gives `A|Lβ′−L′β` since `(q,A)=1`. Both products are smaller than A by roughness of q. Equality, followed by subtraction of the two splits multiplied by β′,β respectively, gives `f|4tLβ′(d−d′)`. For distinct d,d′ this implies `f|L` by roughness and `(q,t)=1`. But `f|U` and `L(4td−q)=U+V`, so `f|V` too, impossible by `(U,V)=1`. Therefore failure of p implies at most `τ₃(t)τ₃(q)` ordinary successful slots throughout the packet (τ₃ counts ordered factorizations into three factors). This bounds actual mixed successes, not how many would have some chosen factorization if they existed.

**Sharp distinction at composite q.** At p=193 the negative x=34 has s=44, q=105, h=31. The triple `(34,119,3570)` works for q; the residual ratio is 1:30, using the proper q part 15. But `xv=1496=2³·11·17` has no opposite divisors mod 31. One small replay (Python as in §4, from repo root):

    from scripts.z91_amplify import div, Fraction
    assert pow(34,96,193)==192 and 4*34*44==31*193+1
    assert sum(Fraction(1,n) for n in (34,119,3570))==Fraction(4,105)
    assert all((d+1496)%31 for d in div(1496**2))

## 7. A simultaneous amplification, with a built-in control (PROVED relative to standard inputs below)

For every sufficiently large prime `p≡1 (8)` there are `≥p^0.98` distinct smaller inputs `q∈(.47p,.50p)` with the following property. Each has a set of at least `exp(κ log p/log log p)` different slots x, for an absolute κ>0, with

    .4q < x < .45q,   (x/p)=−1,   4x|pq−1.

If p fails ES then **at most an absolute constant** of these slots per input occur in *any* ordinary triple for that q, even allowing mixed splits. These are simultaneous constraints on actual inputs and denominators, not on the form of a conjectural solution at p. The smaller inputs need not be prime. And the same conclusion for all but `p^{3/5+o(1)}` of the constructed inputs holds **without assuming p fails**. In particular this degree of amplification alone does not contradict any known almost-all result.

**Construction.** Fix a sufficiently small absolute ε in `(0,.01)` to be specified by the sieve. Take D the product of primes up to `(ε/4) log p`; then `D=p^{ε/4+o(1)}`. Group the divisors of D into multiplicative intervals `[B,1.01B)` starting at 1, and by character at p. Some bin of sign σ has at least the claimed number of divisors, by the PNT and pigeonhole (decrease κ if necessary). Keep them all. Choose integers t,w in

    .200 p/B ≤ t ≤ .201 p/B,     .600 p B/D ≤ w ≤ .601 p B/D,
    4Dtw≡−1 mod p,              (t/p)=−σ,

with `tq` free of primes below `p^ε`, where `q=(4Dtw+1)/p`. For each selected d take `x=td`, so the other factor of N is `u=wD/d`. The bounds follow by multiplication and `4x−q>.30p`. In particular s=p−u is the actual reciprocal of 4x in `[1,p)`; all the pairs have the same q. Now §6 with `c=.30` applies, and `τ₃(t)τ₃(q)≤3^{2/ε}` by roughness.

**Supply, at fixed p.** Write I,J for the two real intervals. For squarefree `m≤p^.1`, count the pairs before roughness with `m|tq`. Splitting `m=ab, a|t,b|q` is unique since `(t,q)=1`, and requires `(b,4D)=1`. With `t=aT` the congruence is a single unit hyperbola `4DaTw≡−1 mod pb` on `I/a × J`. The main term including the sign is

    |I| |J| φ(p)/(2p²) · φ(b)/(a b²).

The error is `O((pb)^{1/2+o(1)})` uniformly. Here are details of the inputs: complete both interval indicators modulo `m′=pb` using the ordinary and Legendre-twisted Kloosterman sums (twist only at p after CRT). The joint zero frequency vanishes for the twist and contributes φ(m′) for the ordinary sum before normalization. At other frequencies i,j use `≤2^{ω(m′)}√(m′ gcd(i,j,m′))` by prime Kloosterman bounds at factors of b, and Kloosterman or Salié bounds at p (trivial when both zero locally). For each `v|m′` the normalized absolute Fourier mass of nonzero frequencies divisible by v is `O(log(2m′)/v)` by geometric summation; the constant coefficient is at most 1. Summing with weights √v gives the asserted error, also absorbing endpoint rounding.

Thus the density is multiplicative with `g(l)=1/l+1[l∤4D](l−1)/l²` at primes, ≤`1−(1−1/l)²`. The dimension-two lower fundamental lemma of sieve theory applies uniformly by Mertens, since the partial product of inverse survival factors is bounded by the squared Mertens product on every interval. Choose ε small enough that `.1/ε` exceeds the fixed lower-sieve threshold. The total absolute remainder through this level is `≤p^{.65+o(1)}` by summing also over a,b. Hence `≫p/(D log²p)` pairs survive. Each q repeats at most `τ((pq−1)/4)=p^{o(1)}` times. Keep one packet per q.

**Control.** Any escape above the constant requires a nonmixed success and so via §5 a Type I solution at p with denominator `pY_k`, `Y_k=(pk+1)/4`. It is Type I because k and `xv` are prime to p here (`k<p`, `x,v<p`); the two completing denominators can be taken as `Y_k(U′+V′)/(k U′)` and its partner for the resulting opposite divisors U′,V′. Their sum of labels `U′+V′` could in principle contain p, but both denominators would then be multiples of p, impossible. Each triple fixes k; `x|Y_k` and q=4x−k leave at most `p^{o(1)}` possibilities. Apply Elsholtz–Tao Prop. 1.7, `f_I(p)≤p^{3/5+o(1)}`. Thus the packets witnessing the *difference* between failure and solubility can be a tiny fraction of the family. No estimate here forces even one extra success.

**Screens for §§5–7.** F1 uses nonempty negative residues and prime inversion; F2 the target specifically subtracts 1/(pY) at numerator 4 (an analogous conditional propagation need not imply positivity at 8); F3 mixed escapes are essential even at 105; F4 no claim of positivity on any of the restricted lines. B1–6: the unbounded sieve is on t,w at a fixed p and counts packets, not solutions; ET is used only for the control. There is no inference from a power count of inputs to a hit. The remaining tie is an actual opposite pair modulo `4td−q` among factors of `qtd`. The ample supply of partly excluded inputs does not constrain the rest of their denominators.

## 8. Pool all the smaller prime inputs, both signs

Take **all** odd primes q<p, and every slot x with either `4x|pq−1` or `4x|p−q` and `4x>q`, with no core restriction. An actual triple at *any* of these slots implies ES(p). Indeed §5 handles the product. For the difference write `p−q=4x(m−1)`, so `k=4x−q` and `p+k=4mx`, `p≡mq mod k`. Here `q∤x` since `x|p−q`. In a reduced split with the q factor in U, replace `(qa,b)` by `(pa,mb)`; otherwise retain both terms. The product divides `pmx`, the sum is a multiple of k, so the residual `k/(pmx)` splits after taking `1/(mx)`. This works even if x is not the least denominator. For Type II the difference test is a special case of the same-type transport of `AMPLIFY_EXCEPTION.md` Thm 2.2 (`4ab|p−q`); for Type I it is I1 with f fixed (`4ad|p−q`).

**Global budget (PROVED rel. ET Prop. 1.7).** Even after combining both tests on **all** these primes, the total number of successful pairs `(q,x)` is at most `p^{3/5+o(1)}`, unconditionally. To see the bounded loss, hold the output triple at p fixed and choose its distinguished slot, at most three choices. In the product case this is `pY_k`, in the difference case `X_k=mx`. In each case this fixes k, and x divides `Y_k` or `X_k` respectively; then q is forced. Since `x<p²`, `k<4p²`, the divisor bound gives `p^{o(1)}` possibilities. Use ET's bounds on both types. This does **not** preclude a proof of one hit, but prevents a positive-density argument even after taking every q.

**Nonvacuous size and signs (PROVED rel. Dirichlet GRH as in `STATUS.md` §1B, PNT).** At every sufficiently large hard p, there are `>p^.97` smaller primes q each with `exp(Ω(log p/log log p))` distinct difference slots `0.40q<x<0.45q` of **negative** character at q. All must fail at an exceptional p, with no mixed escapes. Indeed take D the product of primes through `.01 log p`, use the same divisor bin `[B,1.01B)` and common sign σ at p as in §7. Take primes q with

    q≡p mod 4D,   1.64 D/B < p/q−1 < 1.66 D/B,
    (q/p)=−σ(D/p).

The interval has length `≫pB/D`. Dirichlet GRH gives the stated supply by orthogonality at `4D` and the twisted prime sum with the additional character modulo p: the latter characters are all nonprincipal by CRT. The usual GRH prime number theorem for characters has error `O(√p log²(p·4Dp))` for Λ sums, also after normalizing the character expansion; prime powers cost `O(√p log² p)`. The principal contribution before removing log weights is `≫pB/D²`, and `D=p^{.01+o(1)}`. For every selected d put `x=d(p−q)/(4D)`. The interval bounds give the slot range. Since `q≡p≡1 mod 8` and `q≡p mod D`, reciprocity gives `(x/q)=(q/p)(D/p)(d/p)=−1`. Thus square mimicry at q does not explain the lack of a forced compatible solution. The prime packets are subject to the same control: **all but** `p^{3/5+o(1)}` of these q have no compatible success even when p is soluble.

**Open combination step.** At a common product level k, different inputs `q_i=4x_i−k` with `x_i|Y_k` have `q_i≡(Y_k/x_i)^{-1} mod k`. Write every divisor of `q_i x_i` modulo k as `a` or `a/(Y_k/x_i)` with `a|x_i`. These fractions have their prime exponent vectors inside boxes `[-v(Y_k/x_i),v(x_i)]` of **identical width** `v(Y_k)`. Opposite classes even from *different* inputs force ES(p) if their exponent differences are within that width at each prime: divide the fractions, reduce, and use the numerator and denominator as opposite divisors of `Y_k`. Thus at a failure every cross-input opposite pair must exceed the width at some prime, necessarily one where the slots have different valuations. This is stronger than testing the slots separately but does not force any opposite pair. The width issue is real: p=97, k=47, `Y=1140` gives `(q,x)=(29,19),(13,15)`. Both x are negative at p. The divisors 551 and 13 are opposite mod 47, but the ratio in the indicated coordinates is `(19/60)/(1/76)=19²/15`, overspending 19. This Y has **no** split (replay as in §6: `assert all((d+1140)%47 for d in div(1140**2))`). This is one row, not failure of ES(97). A possible next test is a common-level collision across inputs with enough simultaneous control of these valuation differences, not enlarging the packet counts.

## 9. R1c: use the successes *outside* both tests

At q<p prime one is guaranteed some witness by leastness. If p fails, the witness must avoid both §8 tests. Instead of assuming its ratios are favorable, take **any** witness, change the input to r≤p prime using a divisibility it supplies, and reuse **all three slots of the resulting witness**, including those not used in the move. A simultaneous forcing attempt is to combine ratios throughout this closure from one arbitrary witness at each smaller prime. These moves use no fresh two-term solver; every output is determined by the source, the move parameters and r. They are still witness transports in the sense cautioned against in `AMPLIFY_EXCEPTION.md` Thm 2.2: an edge to p is not known to exist just because intermediate inputs are soluble.

**Operations (PROVED by splitting).** At a triple `(x,y,z)` at q write `u:v=y:z` reduced, allowing interchange. For `h|U+V, UV|B`, the split of `h/B` has denominators `B(U+V)/(hU), B(U+V)/(hV)`. A common factor in U,V is harmless here. All target slots can be decoded in this way. At any choice of distinguished x:

* X,Y: for **any** odd `h|u+v`, send the pair unchanged to `X=(r+h)/4` or `Y=(rh+1)/4` if `uv` divides that integer. Use `1/X` and `h/(rX)` or `1/(rY)` and `h/Y` respectively. This allows changing the cost away from `4x−q`, not just lowering it.
* D,P: if `q∤x, u=qa`, then `av|x`. Take any `h|4x−q` and `X=mx` or `Y=mx`. In D send `(u,v)` to `(ra,mv)` for the X split, since `r≡mq mod h`. In P use `(a,mv)` for the Y split, since `mq≡1 mod h`. These are generalized slot transports of §§5,8.
* L,I: at `x=qL` and `k=4L−1` prime to q, the residual `k/(qL)` is reduced. Thus `uv|qL`, `k|u+v`; one entry must contain q since `L+1<4L−1`. Write `u=qa`. For `r≡q mod k` use `(ra,v)` and for `rq≡1 mod k` use `(a,rv)`, for the residual `k/(rL)` after `1/(rL)`. The label I here means inverse, not solution type.

**Outside-slot forcing really can occur (EVIDENCE: exact finite, Opus replay in R1C).** At p=2521 none of the eight unordered triples at q=241 has **any** compatible denominator as in §8. Nevertheless every possible choice yields a path of at most five moves reaching p with all intermediate primes `1 mod 24` below p. Shortest path lengths in the script's order are `5,3,3,5,5,3,4,3`. For example:

    241   (62,2169,134478)
    Y → 433   (110,6820,2953060)
    P → 2137  (550,18700,7992380)
    X → 1489  (374,81895,2784430)
    I → 433   (110,9526,23815)
    L → 2521  (638,55462,804199)

The two visits to 433 are different. This proves neither general forcing nor that a soluble source is indispensable: the numerical target has its own simple congruence certificates. It tests that the changed costs do unblock actual otherwise unusable donor triples.

**Simultaneous valuation test.** At each h, for every available triple, collect each ratio u/v with `h|u+v`, at all slots. An odd product (inverses allowed) is −1 mod h. Require the absolute valuation of the product at each prime to be at most that in `pX_h` or, separately, `Y_h`. Then reduction leaves numerator and denominator with product dividing the respective budget, so a hit occurs. This allows cancelling overspends between inputs. It does not follow from matching just a character of the product.

At p=2521 a *hard-primes-only* induction nevertheless has adversarial answers, even with arbitrary length products at common h after closing the single-witness moves. In fact there is a set of 9 triples closed under these moves to the smaller hard primes and with no move to p. It has respectively `1,2,3,3` triples at `1009,1129,1201,1801` (all smaller Mordell primes). None of the three reduced pair sums of any member is divisible by **any** productive h, so no odd product at such h is even available. Here productive h means that `pX_h` or `Y_h` has the split at h. These are included among the fully reduced slot costs `(4x−p)/gcd(4x−p,px)` of actual triples at p: in X if p divides x then `h=p(4x/p−1)` and coprimality upon reduction forces both split labels prime to p, whose sum is at most `x/p+1<h`; in Y a split gives slot `x=pY_h` directly. This particular test does not feed products back into the smaller inputs and does not exclude other donor transformations.

Replay: `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B -m scripts.z91_amplify_chain)`. Enumerate triples at each allowed prime q via the least denominator `q/4<x≤3q/4`, trying all divisors `D≤qx` of `(qx)²` with `D≡−qx mod 4x−q`; since x<q only q exponents 0,1 occur. Check every triple by exact fractions. Every move must locate its output in that enumeration. Backward BFS from p gives the distances (903 states on primes 1 mod 24); adding all states with a productive divisor to the initial forbidden set and propagating backwards on the 81-state hard set gives the complement of the 9. No full coverage requirement on every witness is assumed in the ES conjecture itself.

## 10. Simultaneous forcing, small model (EVIDENCE, exact finite, Opus replay in R1C)

**Question.** Can two forced successes outside the direct tests break isolation when neither input forces a payment by itself? Here is a positive finite example for one explicit calculus. Restrict all inputs to primes `1 mod 4` in `[840,2521]`. Start with **any one** triple at each of 953 and 1013. Allow arbitrarily many §9 moves. Allow **once** a join as follows:

* At common h, take one or three factors, with repetitions and inversions allowed, from the ratios `a=y/z` of available triples `(x,y,z)` at inputs q. Require `a≡−1 mod h` (use the reduced fraction). Also allow `a·(4x/q)^{±1}` if `4x≡q mod h` and `(q,h)=1`; this retains the sign but can change the valuation vector completely.
* Multiply these fractions, reduce exactly to U/V, take a new allowed input r and slot X with `h=(4X−r)/gcd(r,X)`. Require `UV | rX/gcd(r,X)`; split this residual with ratio U/V. This is a **one-cancellation rule**, not necessarily a reduced residual. In particular at `X=rL`, the cost is `4L−1` even if r divides it. The split still works since `h|U+V`, and conversely an indexed ratio produced by the join automatically meets this divisibility and hence the width by the split equation and `(U,V)=1`. Resume §9 moves from the new triple. These conditions suffice by the split formula. In the search one can equivalently index all triples at r by the reduced ratio of their other two denominators and by h, because the ratio and the positive residual determine those two denominators uniquely up to order. The index is used for testing, not as a supply theorem.

**Result.** Every choice of the two supplied triples gives a path to 2521. Neither input alone works for every possible answer, even with one join. Among the 41 triples at 953 all but one reach by individual moves; among the 35 at 1013 all but three do. Two of those three reach after one join within their own closure. Exhausting the one-join rule on each remaining closure separately leaves exactly these two survivors:

    953   (440,520,681395)
    1013  (360,855,769880).

The first gives by P the triple `(275,100600,242788040)` at 1097. The second gives by Y the triple `(880,2090,41415440)` at 2477. At h=3, take slots 275, 769880, 41415440 at 1097, 1013, 2477 respectively. The signed factors are

    (12067/5)(1100/1097) = 2420,
    (19/8)·3040          = 7220,
    (8/19)/66880         = 1/158840.

All are −1 mod 3. Their product is **110**: `158840=22·7220` and `2420=22·110`. This is an exact cancellation, not modular substitution for the overspent labels. Now `4·220−877=3` and `110|877·220`. It yields `(220,64898,7138780)` at 877; the rest of the path is

    X → 2089  (550,10445,1148950)
    L → 2393  (630,11965,1507590)
    X → 1889  (504,7556,952056)
    L → 1289  (344,5156,443416)
    Y → 1289  (326,28036,36138404)
    P → 2521  (652,18908,23833534).

Replay: `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B -m scripts.z91_amplify_joint)`. On the 4,972 states compute the reverse-reachable set by §9 alone. For each supplied triple outside it, collect the ratios in its entire forward closure, trying every normalized target cost on a reverse-reachable triple. Test intersection for one factor or three by exact rational division. Only the two survivors need the pooled computation. The script prints their paths. The two inputs and interval were selected **after** testing alternatives. The finite necessity assertion concerns these two individual closures with one cancellation, not all possible ways of solving 2521 or a lower bound with multiple joins. **Sensitivity check:** the script repeats the singleton test with `gcd(4X−r,rX)` in both places, i.e. allows joining at the fully reduced slot cost. Then 953 retains its survivor but 1013 alone reaches from every answer. The joint construction still works but is not necessary under that convention.

**Where the induction stops.** The join changes the input, the slot and the transferred factor support, even though its last hop to p is still an elementary transport. But its *useful* ratio is known to be 110 from the reverse search. No argument forces even a single such intersection for general p, let alone one for every simultaneous answer. A target avoiding circularity would have to select intermediate slots before knowing any productive levels at p. The abundance of intermediate successes is not evidence that they must cover those levels. F1–F4: the prime output tests are exact, no transfer at squares or composites, no claim at numerator 8; the 3361/241 cases and the restricted zeros impose no universal positive conclusion. No average is used here.

## 11. R2a: contraction of the actual inverse prices

Leave witness graphs. Write `χ=(·/p)` for a fixed prime `p≡1 (24)`, N its negative residues in `[1,p)`. At **every** d∈N take the two least positive digits

    e=−p mod 4d,  f=−1/p mod 4d,  t_d=(ef−1)/(4d),
    m=ceil(p/(4d)),  s=[1/(4d)]_p,  X_e=dm, Y_f=ds.

Thus `p t_d=e s−m`, `t_d=m f−s`. These are the canonical carries of `notes/z89/OBSTRUCT.md` §9 (there R,E,k,H,c are d,s,e,f,t_d). The relevant actual factor test from that §9 and `notes/z90/JOINT.md` §4 is `t_d|m²d`. Indeed `4dt_d≡−1 mod f`, `4ds≡1 mod f`, so `s≡−t_d mod f`; for the valuation test also use `(f,t_d)=1`. Directly `Y_f=ds`, and `s=m f−t_d` with `(f,t_d)=1`, so `t_d|d s²`. Thus `dt_d|Y_f²` and `dt_d≡−Y_f mod f`, giving the residual split by the two-term divisor test. No solution is assumed.

**Global product.** Multiplication over N cancels the factors s/d exactly by permutation. Therefore

    ∏_{d∈N} (t_d+m/p)/d = ∏_{d∈N} e/p.

The geometric mean on the right is bounded **strictly below one** at every sufficiently large such p. To see the scale, the limiting logarithm is

    ∫₀¹ log(4x ceil(1/(4x))−1) dx
    = (3 log 3−3)/4 − Σ_{j≥1}(1+log j)/(4j(j+1)).

Use the substitution u=4mx−1 on the interval with ceiling m (j=m−1 when m>1). Even dropping the log j terms gives a negative bound. For the upper bound alone, truncate the integrand below at −L and discard x<δ at a cost at most δ log 3 in the integral; for fixed L and δ, Pólya–Vinogradov gives the uniform-distribution limit on this finite collection of pieces. Then let δ decrease and L increase. This is a contraction of **actual integers** before any sign filter on t, not a claim that the t are distinct or negative. A proposed contradiction must account for both defects. For completeness the lower bound giving the stated limit also holds: `e_d≤yp` implies for each m an interval of length `yp/(4m)` and also length `O(p/m²)` for m≥2. The count over m≤√p is `O(p y log(2/y)+√p)` for `0<y<1` by splitting at 1/y, and larger m give only `O(√p)` choices of d. Integrate the normalized bound in `dy/y` down to `1/p` and then send the truncation endpoint to zero.

## 12. Can the same missing factor be charged at many unrelated levels?

**Attempt.** This is the fixed-cost setup `k|pB+m` of `notes/z90/JOINT.md` §5 with k=e and B=t. A miss implies for every d∈N that `t_d` has an actual prime-power factor absent from `m²d`. One might hope to use §11 as a multiplicative descent: send each d to this smaller factor and show using order or divisibility that too many different d cannot charge it. (The decrease in §11 is only in the product, not termwise.) Since the prime-power choice might vary, first require the *entire* price to repeat with very few prime factors. Even forbidding all common factors between the additive levels does not stop these repetitions. The following is about the multiplicative structure of actual rows, not their density in a random model.

**Repeated costs theorem (PROVED rel. Kloosterman and Salié bounds, Mertens, PNT, fundamental lemma, ET Prop. 1.7).** For every sufficiently large `p≡1 (24)` prime there are `≥p^.93` distinct integers t in `[p^.95/2,2p^.95]` each occurring as `t_d` at `≫log p` different negative d, with the following simultaneous properties for the selected occurrences of each t, for an absolute δ>0:

* The e digits are pairwise coprime, have all prime factors ≥`p^δ`, and the multipliers m are distinct and ≤`p^{δ/4}`.
* Every prime factor of t is ≥`p^δ`. There is a **single exact prime power** `l^a∥t` missing from `m²d` at all the selected occurrences, i.e. `v_l(m²d)<a`. Thus `ef≡1 mod l^a` simultaneously and all the corresponding levels divide different `pt+m` in an interval shorter than `l^{1/4}+1`.

This applies without assuming failure. It is not a family of necessarily empty ES levels; it concerns a particular factor allocation at each. In particular a low-capacity argument for missing factors based on the coprimality of e cannot be used without another constraint.

**Proof.** Put `T=p^.95`, `0<δ<.01` sufficiently small. For `1≤m≤p^{δ/4}` use disjoint dyadic choices of E between `p^.97` and `p^.98` and set `S=pT/E`. Use the integer d and s in the rectangle

    E ≤ e=4md−p < 1.1E,   S ≤ s < 1.1S,   es≡m mod p,   χ(s)=−1.

These are actual canonical rows since `e<4d`, `0<s<p`, `4ds≡1 mod p`; moreover `t=(es−m)/p` is in the asserted interval. No d is counted twice.

Sieve `et` free of primes below `p^δ`. For a squarefree index `j≤p^.1`, split `j=ab` according as the prime divides e or t. This is disjoint since `gcd(e,m)=1` and `pt=es−m`. Necessarily `(a,2m)=1`; set `b₀=(b,2m)`, `b₁=b/b₀`. At primes dividing m, the condition on t is `s≡0`; at 2, e is odd and the condition is `s≡m`. Thus modulo b₀ fix one class of s, and modulo a one class of d. Modulo `p b₁` we have the unit hyperbola `es≡m`. In the indices of both progressions the coordinates e,s are invertible affine changes modulo `p b₁`; the sign condition twists the second coordinate at p only.

As in §7, completion gives main term

    (.1E/(4m)) (.1S) · φ(p)/(2p²) · φ(b₁)/(a b₀ b₁²)

and error `O((p b₁)^{1/2+o(1)})` per split. In detail the affine changes add phases and scale frequencies by units, so the Fourier gcd bound and joint zero calculation of §7 apply unchanged. The local density at l is `1/l` for `l|2m` and `1/l+(l−1)/l²` otherwise. The same dimension-two fundamental lemma applies uniformly for a sufficiently small fixed δ. Remainders cost at most `p^{.65+o(1)}` per rectangle, against sifted count `≫ T/(m log²p)`. Summing the harmonic m and the logarithmic number of E gives `≫T` rows.

There are `O_δ(T/log p)` possible t by the upper sieve on the interval (or count the boundedly many prime factors, with a final prime by PNT and reciprocal sums bounded by Mertens). For fixed t,m there are `O_δ(1)` possible rough e, since `e|pt+m` and the latter has at most `2/δ` prime factors at that scale counting multiplicity. Distinct m at the same t force coprime e since their gcd divides the m difference.

Discard all rows with `t|m²d`. There are `≤p^{3/5+o(1)}`: §11 gives a triple with denominator `pY_f`, determining f and leaving `d|Y_f` with `Y_f<p²`, so use ET and the divisor bound. For each t retain at most one row per m, still `≫_δ T` rows in total. Discard costs with fewer than `c_δ log p` remaining rows for a sufficiently small positive constant. The remaining `≫_δ T` rows have at most `p^{δ/4}` occurrences per price, proving the asserted count of prices. Pigeonhole on the at most `1/δ` prime powers of each t now gives the shared deficit.

**Assessment and screens.** This uses actually factored `pt+m`, not merely a common character kernel, and the short length is *smaller* than the least permitted prime factor of e. The levels themselves have no large collisions (SS8 privacy). Even the logarithmic contraction of §11 survives restricting to the unpaid rows: deleting all paid d changes the sum by `O(p^{3/5+o(1)} log p)` by the same ET argument over the whole negative permutation, since `1≤t_d<4d` and `1≤m<p`. Thus these conclusions survive while p has solutions and are insufficient as an inverse theorem for ES. F1 uses the negative permutation at a prime; F2 the exact 4-branch of the split and no inference at 8; F3 no composite implication; F4 no claim that any restricted line succeeds. B1–6: averaging only internal d,s,j at a fixed p; the power count is of unpaid allocations, not witnesses. A contradiction would have to use simultaneous misses at the **other** allocations or the rare prices lost in the discard, not just total multiplicative loss or low capacity of one omitted factor.

## 13. R2b: two lattices, one carry and a singular product

Fix a prime `p≡1 (8)` and N as in §11. This time take the **ordinary** inverse `y=[1/x]_p` for `x∈N`, `xy=pg+1`; thus `1≤g<min(x,y)` and `x,y≤p−2`. Use the 4-specific fact that `g|x+1` implies ES(p): also `g|y+1`, and for `g>1` this is the length-three word `p=gjk−j−k, x=gj−1, y=gk−1`, with `j,k≥2`, negative denominator. For `g=1` it is the length-two boundary. See `DEDEKIND_ES.md` Thm 4.5, Cor. 4.6. It is not necessary to assume this subsumes all solutions.

Use the rectangle `0≤L<x, 0≤M<y`. The congruence `L+xM≡0 mod g` selects exactly `p+1` points, since the base-x numbers in the rectangle run from 0 to pg. A diagonal adjacency exists iff `g|x+1`. The lattice modulo **p** in the same rectangle has g+1 points. Select the unique number `a+xb` in `[0,pg)` such that

    a+xb≡0 mod p,    a+xb≡−(x+1) mod g.

Then `(a+1,b+1)` is in the first lattice and the rectangle, not at a corner. Here is a verification including the bounds. Write

    j=[(x+1)/g]_p,  k=[(y+1)/g]_p,  L=(xk−j)/p,  M=(yj−k)/p.

These are integers because `xk≡j mod p`. They satisfy `0≤L<x`, `0≤M<y`, and `gj=L+xM`, `gk=M+yL`. If `L=0` then `x(M−1)≡1 mod p`, impossible since `M−1<y≤p−2` and `M−1≥−1`; similarly M. Thus `a=L−1, b=M−1` give the CRT digits. The top corner would give `gj=pg`, impossible. In particular swapping x,y interchanges a,b. **Either both vanish or both are positive**, by the first congruence. Vanishing means exactly the diagonal adjacency.

**Exact necessary identity under nonpayment.** With `n=|N|`, in `F_p[Z]`,

    ∏_{x∈N}(a_x+Z b_x) = C(Z^n+1),    C=∏_{x∈N} b_x ≠ 0.

Indeed `a_x≡−x b_x` and N is the full root set. Removing any one factor from a nonzero product breaks the identity by degree. Keeping even one paying row instead makes the left side identically zero. This singular test does not use swap parity (`Z62_PARITY.md` P0, `Z62_PARITYF.md` §3), linear dependence of modular loops (`Z63_EUCLID.md` §6), or a geometric lifting hypothesis (`Z65_LIFT.md` G). The unproved part is to contradict **nonvanishing** from independent information on the CRT digits. The factorization holds identically with C allowed to vanish. Consequently the entire display including `C≠0` is **equivalent** to absence of the specified diagonal hits, not an independent restriction. In particular a determinant evaluating C from the inverse permutation alone must somehow retain the exact diagonal shift in the second lattice, as the following pressure test shows.

## 14. Single-cell sensitivity versus zero-forcing

**One-step perturbation (PROVED).** Suppose every g>1 (otherwise already solved). On every vanishing inverse pair x<y change the diagonal displacement `(1,1)` to `(1,2)` in the smaller-x orientation, hence `(2,1)` in the other. Do not change any other row. This is a diagnostic **not** authorized in §13. It preserves all of the following simultaneously:

* the original exact p permutation and every rectangle, both lattices and their cardinalities;
* positive CRT digits after repair, strictly below both coordinate bounds even *after* translation, swapped under inversion;
* `0<j,k<p`, `xk≡j mod p`, `yj≡k mod p`, with j,k defined anew by the same two lattice formulas;
* the entire nonzero product identity of §13 including its degree and every internal coefficient.

Indeed for a repaired pair take `t=[1/p]_g` (least positive residue) and `a+xb=pt`, with `0≤a<x`. This is the unique CRT choice for displacement `(1,2)` since `x≡−1 mod g`. It is nonzero and both digits are positive by the congruence mod p. If `a=x−1`, then `x(b+1)≡1 mod p`, forcing `b=y−1`, impossible since `pt<pg`. Also `x≥2g−1`, `y≥3g−1` by ordering and the two congruences, so `p/x=(y−1/x)/g>2`. Thus `b≤(pg−p)/x<y−2`, and in fact `b≤y−3`. Set `L=a+1, M=b+2`, then `L+xM≡0 mod g` and `M+yL≡0 mod g`. The top corner is impossible since it would give `p|1+2x`, but `(p−1)/2` has positive character. Hence `j=(L+xM)/g`, `k=(M+yL)/g` are strictly between 0 and p and `xk−j=pL, yj−k=pM`. Swapping digits is valid since `b+ya≡0 mod p`. The product proof used only this congruence and nonvanishing. On unchanged nonpaying pairs §13 gives the same conclusions.

This test is genuinely local in the error: at 2521 change only the two unordered cells `(x,y,g)=(29,1304,15),(87,1275,44)` and the identically zero product becomes `701(Z^1260+1)`. Direct expansions at 1201 and 3361 give leading coefficients 798 and 190 after five and four corrections respectively. EVIDENCE (one Python engine, trial division and direct coefficient multiplication): `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B -m scripts.z91_amplify_grid)`.

**What the perturbation loses.** A translation prescribed by a *single* residue rule `a+xb≡F_g(x mod g) mod g` with the same rule on the reversed pair cannot in general make this repair. At `x≡y≡−1 mod g`, swapping digits forces `F_g(−1)≡−F_g(−1)`. For odd g it must vanish, and hence the selected CRT number is 0. For even g the nonzero class `g/2` survives this argument. So an argument could still exploit the common arithmetic rule rather than the two lattice counts. This observation does not force any such residue cell to occur. In particular the valuation of the product is sensitive to hits but I cannot evaluate it independently of the hits.

**Screens.** F1 no negative grid at odd squares; F2 the five-slice theorem at 4 is essential, not a purported criterion at 8. F3 no transfer to composites, F4 no claim for either single coordinate line; in particular this is not parity of (★). No averaging, linear independence assumption or height-free reduction. Unlike a count over the field, §13 keeps exact integer bounds on both base-x digits. It has not broken B2.

## 15. R2c: use the common shift in characteristic p²

Return to the *unmodified* §13 displacement. An exact evaluation avoiding the CRT digits as inputs uses a single Fermat quotient table `Q(r)=(r^{p−1}−1)/p mod p` on the canonical representatives. It must not be extended to products by first reducing mod p. All lower-case letters in the formulas for j,k,g are as in §13. Write `a_x=L−1` and `z_x=a_x/j mod p`. Then

    g=−Q(x)−Q(y),      1/j=g/(x+1),      1/k=x/j,
    z_x = Q(j)−Q(k) + (Q(y)−xQ(x))/(1+x)           in F_p.      (15)

Indeed `Q(r+pc)=Q(r)−c/r` for p-units, and `Q(uv)=Q(u)+Q(v)` before reducing the arguments. Apply this to `xy=1+pg` and `xk=j+pL`. There is no assumption on diagonal hits in (15). In particular `z_y=−z_x`. Now `C=∏ j z_x` over N, since B is the permutation of A from inversion. This exhibits exactly which local equality a proof would need to force between entries of the *same* table. Arbitrary one-step repairs are no longer legal. Computing the entries separately is of course still just a test.

An immediate global cancellation does **not** solve it. From `∏ xk/j=∏ x` and the p² expansion one gets `Σ L/j=(∏ x−1)/p mod p`, as `∏ x=1 mod p`. But `Σ 1/j=(1/2)Σ g=−Σ Q(x)=(∏ x−1)/p mod p`, so only the automatic skew identity `Σ z_x=0` is recovered. Odd moments have the same defect. The even-moment target is strict: if all z are nonzero then `Σ z_x^{p−1}=|N| mod p`; there are fewer than p terms so any departure suffices.

**A rigidity input genuinely using the whole floor table.** For `1≤A<p` take unknowns `Q′(r)` on the positive representatives, and impose only these relations:

    Q′(1)=0,  Q′(p−r)=Q′(r)+1/r,
    Q′(a r)=Q′(a)+Q′(r)    (1≤a≤A, 1≤ar<p).

Let `H=<−1,1,…,A>` in `F_p^×`. Exactly the tables `Q′=Q+D` with D constant on H-cosets and zero on H solve the system. In particular with all multipliers the table in (15) is forced even **without** its inverse identities, any computed Fermat quotients or the values of any carries.

Proof: the displayed relations hold for Q. Homogeneous differences are even. Induct on a to show invariance under multiplication mod p by a, the case 1 immediate. For each r take `1≤b<a` with the centered representative of br of absolute value `c<p/a`. Indeed among the a points `0,r,…,(a−1)r` mod p a circular gap is at most p/a and equality is impossible. Apply the earlier invariance under b before multiplying by a: `D([ar])=D([abr])=D(ac)=D(a)+D(c)=D(a)+D(r)`. Iterating through the order of a gives `D(a)=0` since that order is prime to p. This gives invariance, and the converse is direct.

## 16. An independent constraint from the high rows

The inverse constraints can be applied before knowing anything about diagonal incidence. Take `A≥2` and prescribe

    Q′(x)+Q′(y)=−g    whenever xy=pg+1,  x,y in [p/8,p),

on **both** character classes, keeping the partial products and reflection of §15. This forces `D(1/x)=−D(x)` for *all* units x, even at low coordinates. Indeed the unordered inverse pair of each H-coset with its inverse coset has representatives in that high region. Allow simultaneous negation. The only possible difficulty is `x<p/8, y>7p/8` up to exchange. Double x and halve y modulo p. If y was even then `7p/16<y/2<p/2` and simultaneous negation puts both coordinates in the region. Otherwise the new y is again above `7p/8` and `2x<p/4`; repeat until the smaller coordinate exceeds `p/8` or the even case occurs. This proves the claim without any distribution theorem. Conversely every D odd under inversion on the coset group works. Thus one may obtain g and then j,k for **all** rows from any such table, even though its entries may still be underdetermined.

**Sharp linear test (PROVED).** Use (15) with Q′ in the right hand side to predict `z′_x`. A prediction is constant across the tables iff **at least one of x,j,k belongs to H**. In fact its error is

    D(j)−D(k)−D(x),     j≡xk mod p.

On the cyclic coset group the three arguments `j,1/k,1/x` multiply to the identity. For their sum under every odd function D to vanish, the non-self-inverse occurrences must pair with their inverses (p>3). With three entries, either the remaining entry is the identity or all are self-inverse, again requiring an identity since there is at most one element of order two. Conversely an identity suffices. If there is no *fixed* zero, there is a table with all predictions nonzero: the union of fewer than p proper affine hyperplanes cannot cover the space over `F_p`. This is a true iff for the linear conditions, **not** for actual floors.

**What the common shift adds.** Impose the following extra boxes, now *only* for high negative inverse pairs `p/8≤x<y`:

    [j z′_x]_0 ≤ x−2,       [−k z′_x]_0 ≤ y−2,                 (16)

where brackets denote representatives in `[0,p)`. These are necessary because (15) computes exactly the two shifted carries of §13. They are non-strict at zero, so the boxes themselves do not prescribe any row to pay. In contrast to §14 this is a simultaneous constraint on one arithmetic table rather than free perturbations of each pair. Another interpretation is that `L` and `M` must be legal first digits of the integer products `xk` and `yj`; no equality of those carries with a designated value is imposed on the low rows.

**Finite test (EVIDENCE, one engine).** At p=3361, A=2, the group H has order 168, giving 20 cosets and 9 parameters after imposing inversion. The four unordered zeros, listed as `(x,j,k)`, are `(29,3,116),(34,5,99),(99,5,34),(116,3,29)`. None is fixed by the linear constraints. Yet (16) **forces all nine parameters**, and so the zeros, without using a single box at those x or their reversals. In particular these high rows alone prevent the nonvanishing fake that the linear conditions permit. The direction of implication is important: every table that fits the high rows gives the same evaluation on the low rows, not “at 3361 the actual carries happen to be zero, so they had to be zero in the relaxed model.”

Replay: `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B -m scripts.z91_amplify_shift)`. The replay uses **no Fermat quotient evaluations as inputs**. To build an affine origin, write `λ=Q′(2)`. For `w=[2r]_p`, `Q′(w)−Q′(r)=λ+1[w odd]/w` by reflection and the ordinary product rule. The doubling cycle of 1 fixes λ (length prime to p). Propagate around every signed doubling orbit, leaving one constant per coset, and fix the sums of constants at inverse cosets from the high inverse constraints. Choose one coordinate arbitrarily where a free pair remains. Compute all g,j,k from that origin. For each nonconstant error linear form group its scalar multiples by first nonzero coefficient. For each group separately try all p values of the normalized form and remove values violating (16). At 3361, 24 directions have only one value left; their modular rank is 9. Gaussian elimination gives all predictions; the actual floor at a low row is used only to check the output. This suffices without testing combinations. At 1201 and 2521 the parameter dimensions are 1 and 0, and all actual zeros are fixed already by the linear constraints. These examples do not assert that a high-row box system always suffices for rigidity.

**Viability.** Even global uniqueness with *all* multipliers is not a proof: it recovers the true table, not a reason that `Q(j)−Q(k)` must meet the specified affine value at even one negative pair. The fixed-zero criterion above would be circular as a proposed general sufficient condition if it merely requested an existing hit with a small label in H. The direct independent cancellation of §15 stops at skew symmetry. The finite high-to-low inference is stronger than the polynomial identity alone but does not overcome this second gap. F1–F4 and B1–6 as in §14: actual 4-specific output needs a negative HJ hit, no averaging or parity of the ordered solution set, no conclusion at 8, composites or on (★).

## 17. R3a: evaluate the top moment without supplying any cells

Use the p, N, x, y, g, j, k, z of §§13,15. Put `n=(p−1)/2`, `d=n/2`. The following computation in a degree-d polynomial algebra uses **only Bernoulli numbers and the Lucas recurrence**. The resulting integer trace counts unordered hits of the diagonal test. It is not a proof of strict positivity.

**Actual arithmetic transform (PROVED).** Use `B₁=−1/2` and put

    b_i=B_i/i,    b(T)=Σ_{1≤i≤p−2} b_i T^i,    B(T)=b(T)−b(1).

Then `Q(r)=B(1/r)` in `F_p` on the canonical section. To see the coefficient, take `1≤i≤p−2`, set `S=Σ r^i Q(r)` over all units and choose `a^i≠1`. Write `m_r=⌊ar/p⌋`. Substituting the representatives `ar−pm_r` in S gives

    (1−a^i) S = a^{i−1} Σ r^{i−1} m_r.

Expanding the same substitution in `Σ r^i mod p²` shows the right side is `(a^i−1)B_i/i`: indeed `Σ r^i ≡ pB_i mod p²` by the power-sum formula, and Bernoulli numbers through index `p−2` are p-integral by their recurrence. Orthogonality now supplies all nonconstant coefficients; `Q(1)=0` fixes the constant. In particular it is essential not to replace the constant by an arbitrary parameter when computing g.

**Lucas algebra (PROVED).** Let `u=1/(1+x), v=1−u`, so `x=v/u` and `w=uv`. Set

    P_i(w)=u^i+v^i,  U_i(w)=(u^i−v^i)/(u−v),
    V_i(w)=(u/v)^i+(v/u)^i.

The first two have recursion `F_{i+1}=F_i−w F_{i−1}` starting `(2,1)` and `(0,1)`; the last starts `(2,1/w−2)` with recursion `V_{i+1}=(1/w−2)V_i−V_{i−1}`. For the monic normalization H of `P_n`, work in `R=F_p[w]/H`. This splits simply with one root per unordered inverse pair of N: `1+x^n=0`, w determines the unordered pair u,v, and the degree is d with leading coefficient `2(−1)^d` before normalization. Neither `u=v` nor `w=0` occurs. In R form

    G=2 b(1)−Σ b_i V_i,
    Z(S)=Σ b_i (S^i−1) U_i,   Z=Z(G),   E=1−Z^{p−1}.

Pointwise G=g by §15. Moreover `x(y+1)=x+1+pg` gives `Q(y+1)−Q(x+1)=−Q(x)−g/(x+1)`. Therefore

    z_x = B(gu)−B(gv)−B(u)+B(v) = (u−v) Z.

Consequently the order-(p−1) moment is `n−2 Tr(E) mod p`. Here `Tr(E)=[w^{d−1}] (H′E mod H)` by Lagrange interpolation, taken in `[0,p)`; it counts exactly the unordered diagonal hits since `0≤Tr(E)≤d` as an integer count. This gives an *independent computational route*: no inverse pairs, prices, hit searches, Fermat quotient values or oracle calls are needed in that trace. It does not imply that the trace must differ from zero.

**Finite check (EVIDENCE).** `(ulimit -v 900000; timeout 60 uv run --offline --no-project python -B -m scripts.z91_amplify_moment)` uses coefficient arrays and packed integer convolution through 3361. For `p=193,409,1201,2521,3361` the traces are `5,4,5,2,4`; the last three agree with the separate grid replay (§14). The normalized Z has respectively `48/48,101/102,299/300,630/630,840/840` nonzero coefficients. The cancellations in the odd moments (§15) do not recur as a visibly sparse polynomial here.

## 18. Vary the multiplier, not the table

Can the true top moment be obtained without even using the diagonal argument G of Z? For `1≤t<p` put `E_t=1−Z(G/t)^{p−1}` in R. Scaling the additive Fermat quotient homomorphism by `1/t` scales g to g/t, and changes the normalized test accordingly (an overall nonzero scalar does not matter). The normalization is distinguished; the reflection correction of §15 then becomes `1/(tr)` instead of `1/r`.

**Progression law (PROVED).** At a root w order the labels so `x<y`. Define

    D=gcd(x+1,y+1),   h=g/D,   M=⌊(p−1)D/(y+1)⌋.

Here D divides g since `D|xy−1` and `D<p`. The set of t with `E_t(w)=1`, as *ordinary representatives*, is exactly

    h, 2h, …, M h.

Proof. At any scalar `S≠0` the test `Z(S)=0` is equality of `Q(j′(y+1))` and `Q(k′(x+1))`, where `j′=[(x+1)/S]_p` and `k′=[(y+1)/S]_p`. The arguments are congruent units mod p. Thus equality of Q means congruence mod p² by §15's carry law, hence exact equality since both products are positive and <p². Consequently `(j′,k′)=m((x+1)/D,(y+1)/D)` for some `1≤m≤M`, or equivalently `S=D/m` in the field. For `S=g/t` this means `t=mh`, with **no wrap** since `M h≤(p−1)g/(y+1)<x<p`.

In particular `E_{p−1}=0` identically; the homomorphism law alone cannot force any hit. At primes `p≡1 (24)` one has the exact identity

    E_1 = E_2 E_3 = 1−(Z(G/2)²−w Z(G/3)²)^{p−1}.

Indeed `x≥5` since 2 and 3 are residues. If `h=1` then `M=⌊x−(x+g+1)/(y+1)⌋≥x−2≥3`. Conversely the presence of 2 and 3 forces h=1. The last equality uses that w is a nonresidue on every component. Thus the original moment can even be inferred from two other specializations by a norm and a trace, with neither hit list supplied. This is not a positivity argument: what is needed now is **nonorthogonality** of two idempotents, not separately positive traces. In the §17 replay, `Tr(E₂),Tr(E₃),Tr(E₂ E₃)` at 409 are `5,7,4`, at 577 `10,12,9`; both equalities of idempotents were checked as polynomial identities in R, not just at the level of ranks.

## 19. Lower moments and the role of the constant

There is another exact top-moment computation. Form `A=(1−4w)Z²` in R; `Tr(A^i)` is half the original `2i`-th moment. Compute

    c₀=1,   c_k=−(Σ_{i=1}^k Tr(A^i) c_{k−i})/k,   k=1,…,d.

These are Newton's identities for `det(1−T·multiplication by A)`. As all coordinates are in the base field and d<p, the degree is exactly the number of nonzero coordinates. Hence the order-(p−1) moment is **twice the largest k with c_k nonzero**, as an integer, and a zero is forced iff `c_d=0`. Only even moments through `2d=(p−1)/2` are used. The script checks this against the top-moment trace through p=577 on its panel. This avoids supplying *any* diagonal decisions but does not reduce the wanted sign to fixed order. In contrast to `notes/z90/BRIDGE.md` §14's small integer histogram reconstruction, here multiplicity is over all reciprocal orbits, with a different observable and linearly many moments.

**Normalization pressure.** Change B to `B−1/2`, retaining every nonconstant Bernoulli coefficient and the reflection differences. This fails the normalization at 1 and is not multiplicative-to-additive. The evaluation using `B(Su)−B(Sv)−B(u)+B(v)` keeps exactly the same Z polynomial, but the predicted G becomes `G+1`. At **193 and 1201** both `G+1` and `Z(G+1)` are units in R (script verifies their `(p−1)`-st powers are 1). Thus no proof from the nonconstant spectrum alone that tolerates such a constant error works even on these small primes (1201 is Mordell-hard, 193 is not). The Opus review §5 finds 44 such examples among 186 primes 1 mod 8 below 6000, including 1009, 1129, 1201, 2689, 3049 and 5209 in the hard classes. The unit test on `G+1` alone is automatic since `g<min(x,y)≤p−2`.

Even the relation between the two idempotents does not remove that control. At any shifted scalar S nonzero at w, simultaneous zeros for `Z(S/2), Z(S/3)` require `S=2D/m₂=3D/m₃` in the field by the same equal-products argument. Since `D|g<x`, `x+1≥2D` and `y+1≥3D`, so `m₂,m₃≤M≤(p−1)/3`. Thus `3m₂=2m₃` over the integers and `Z(S)=0`. A zero-free shifted specialization consequently satisfies the intersection identity with both sides zero. This argument does **not** make the shifted G consistent with the arithmetic definition `xy=pg+1` or with all of §18's nonwrapping progressions.

**Comparison and gap.** The trace, Newton degree deficit and 2–3 intersection are exact re-encodings of the same unordered hit count; nonorthogonality alone is just a restatement of positivity. The mod-p height loss in `Z53_WILDCARD.md` §2.5 (Chevalley–Warning paragraph) and `Z63_PRECEDENT.md` F1–F3 is addressed for this test by the first p-adic digit: the equal products lie below p². No low-degree point-existence theorem applies to these growing-degree observables. `Z64_EQUIV.md` E11 concerns quotients of Fermat **curves**, not the Fermat quotient homomorphism; `Z65_LIFT.md` G/O lifts cover data, not a carry equality. The parity requirement of `Z62_PARITY.md` P0 still applies in substance: independent coefficient evaluation is not independent **nonvanishing**. Here inversion is quotiented out before taking traces, not a free-swap parity count (`Z62_PARITYF.md` §3). F1–F4 are as in §13: the 4-specific step is `DEDEKIND_ES.md` 4.5–4.6 at a prime; no positivity asserted at 8, composites or on (★). This does not average over p or assume a genus hit. I do not have a reason the exact normalized Bernoulli convolution must have `c_d=0` or `Tr(E₂ E₃)>0`.

## 20. R3b: use all scales at once

**Rank gap (PROVED).** At a component w let x<y as in §18. Let M be the rank of the diagonal matrix of indicators `1[Z(S)=0]` over all `S∈F_p^×`. This is also the number of roots tested when *all* scales are used. M has **no dependence on the additive constant of B**: the tested polynomial is the divided difference of `B(Su)−B(Sv)−B(u)+B(v)`. In contrast to checking t=1, this asks for a full image-size constraint. There is a gap:

    If the row pays, M=x−1. Otherwise M≤(x−1)/2.

Here payment means the §13 negative diagonal only. Indeed `Mh<x` by §18. If `h=1`, `g=D` divides `y−x` and hence `y≥x+g`; so `M=⌊x−(x+g+1)/(y+1)⌋=x−1`. Thus positivity is **equivalent** to exceeding half somewhere. It is not enough to get many roots on a row with x much larger still. Another consequence with an elementary reason to pool primes: at a failure every two coprime scale projections are orthogonal; in particular `Σ_{l<p prime} Tr(E_l)≤(p−1)/4`. This does not give a contradiction just from nonzero projections.

**Can the common constant force a crossing?** Try to use the exact nonwrapping property from §18 to eliminate zero-free translates of B. If `B→B−c/2`, the proposed scalar G becomes `g+c`. The following rigidity uses the normalization across many different levels but **needs no eligible rows**:

For every sufficiently large prime `p≡1 (8)`, restrict the entire test to negative pairs

    p/3 < x < p/2,       2p/3 < y < 3p/4.                         (20)

Every row there misses. Yet if `g+c≠0` and the support of `Z((g+c)/t)=0` on every such row is a nonwrapping segment `h′,2h′,…,Mh′`, with h′ positive, then `c=0 mod p`. This requires neither the true height cut `Mh′<x` nor any specified first scale. PROVED rel. Kloosterman and Salié bounds and PNT.

*Proof.* First, every paying row has `g≤(p+5)/6`. Indeed `a=(x+1)/D,b=(y+1)/D` are integers with `2≤a<b`, and at payment `p=gab−a−b`, so `g=(p+a+b)/(ab)` is maximized at 2,3. On (20), `g>2p/9−1/p`.

By the equal-products argument in §18 the putative support is the set of residues `[(g+c)m/D]_p`, `1≤m≤M`. Summing the set mod p identifies `h′≡(g+c)/D`, since `1≤M≤(p−1)/3` by §19. Moreover `M≥D`, as `y+1≤p−1`. Thus `1≤D h′≤M h′<p`. Taking `0≤c<p`, the integer `D h′−g` is either c or `c−p`. In particular `D|c(p−c)` for every row in the test.

Every prime `l≤p^{1/5}` divides D on some row in (20): impose `x=l i−1, y=l j−1` in the indicated intervals. The count with `xy≡1 mod p, χ(x)=−1` is `p/(144 l²)+O(√p log² p)` uniformly. Complete the two intervals in i,j as in §7, inserting `(1−χ(x))/2`; the affine changes preserve the prime Kloosterman and Salié bounds and the interval lengths are `p/(6l)+O(1)` and `p/(12l)+O(1)`. This is positive for large p. By PNT the product of those primes exceeds p². Therefore c=0. ∎

Both this statement and §21 are asymptotic only; no effective thresholds are extracted and the estimates need very large p. The condition `g+c≠0` excludes, rather than refutes, shifts vanishing on any tested row. EVIDENCE: `data/z91/xreview/REVIEW_AMPLIFY_R3B_OPUS.md` §3 reports surviving nonzero shifts at 2017 and 6073; see also the finite rank surplus at 409 in §21.

Thus the full set of common-constant constraints has **already fired** on rows with uniformly low normalized rank. It cannot be counted a second time as evidence of high rank on the remaining rows. This does not exclude other uses of the arithmetic normalization.

## 21. Can dimensions force two scales to meet?

A positive argument would be this: choose scales after learning p, weight them, and force some row to carry weight above one. The following test allows **all** weights simultaneously, not just fixed small primes. For `2≤t<p` take real `w_t≥0` satisfying

    Σ_{t:l|t} w_t ≤ 1                    for every prime l<p.          (21)

At h>1 any prime factor of h certifies this upper bound on the row, by §18. Thus if `Σ w_t rank(E_t) > (p−1)/4`, an actual diagonal hit follows, hence ES(p). Ranks here are ordinary integers, not field traces added mod p. Pairwise coprime menus with unit weights qualify. The argument does not assume the dimensions are independent. There is real finite pressure: at p=409 the prime scales alone have total rank 105 against 102; at 2521 it is 365 against 630 (EVIDENCE, direct arithmetic check). Replay both by running the following as in §6:

    from math import gcd
    from scripts.z91_amplify import prime
    for p in (409,2521):
        r = 0
        for x in range(2,p):
            y = pow(x,-1,p)
            if x >= y or pow(x,(p-1)//2,p) != p-1: continue
            D = gcd(x+1,y+1)
            h = (x*y-1)//p//D
            r += sum(prime(m*h) for m in range(1,(p-1)*D//(y+1)+1))
        print(p,r,(p-1)//4)

**Uniform rank theorem (PROVED rel. PNT, elementary divisor bound, Kloosterman and Salié bounds and van der Corput).** For every sufficiently large prime 1 mod 8,

    sup_{(21)} Σ w_t rank(E_t) = o(p).

There is no ES assumption. This rules out the dimension surplus even with optimal fractional allocation. It does **not** preclude a positive intersection of small subspaces, or a method controlling a proper ambient space rather than the full dimension.

**1. Nonpaying rows.** For any fixed h the number of rows of this height is at most `p^{3/4+o(1)}` uniformly. If `h≥√p` there are at most `√p` possible g and at most `τ(1+gp)` pairs per g. If `h≤√p`, write `a=(x+1)/D, b=(y+1)/D` as above. Then

    ph=Dab−a−b,    2≤a<b,     (a,b)=1.

Hence `(a−1)(b−1)≤ph+1`, giving `a≤1+√(ph+1)`, and `b|ph+a` leaves `p^{o(1)}` choices per a, each fixing D. Each fixed t therefore occurs on at most `p^{3/4+o(1)}` rows because `h|t`. For any fixed bound L, all rows whose h has a prime factor ≤L contribute at most `π(L) p^{3/4+o(1)}` by (21), even if the weights are selected at p.

The rows with h free of those primes are few for large L. Indeed for each odd prime l≤L,

    xy≡1 mod l    implies    x≡y≡−1 mod l,

since `l|g=Dh` then requires `l|D`. This removes `l−2` out of `l²` classes. For fixed L the full inverse pairs in N are asymptotically uniform on the joint residue pairs by the same two-interval completion as in §20, now with the fixed product modulus and arbitrary residues (use both orientations). The surviving fraction is at most `∏_{3≤l≤L prime}(1−(l−2)/l²)+o_L(1)`, tending to zero in the iterated limit. At h>1 each such row has weight at most one. This proves the nonpaying part, but not the theorem: discarding rows with h=1 here would discard exactly the amplification sought.

**2. Paying rows, including their full multiplicities.** The weight at such a row is at most `π(x−1)` by assigning each scale to a prime factor and applying (21). For each b there is at most one a: `b|p+a`, `0<a<b`. Now `x=(p+a)/b` and b≤p−1. For `b>p^{3/4}` we have `x≤p^{1/4}+1`, and the small-h argument above with `h=1` gives at most `p^{1/2+o(1)}` rows. Their contribution is o(p). For `b≤p^ε`, fixed `0<ε<1/4`, the prime bound `π(x)≪x/log x` gives `O(εp+p/log p)` by harmonic summation, with absolute constant.

For the remaining dyads `B≤b<2B`, `p^ε/2≤B≤p^{3/4}`, I claim only `o_ε(B)` b are possible, uniformly. In fact set `K=⌊p/b⌋+1`, so `a=bK−p`. Since `a|p+b` and `(a,b)=1`, we have `a|K+1`. For every fixed prime l≠p this forbids the `l−2` pairs

    bK≡p mod l,     K≠−1 mod l.

For a fixed product W of small primes, `(b,K)` is asymptotically uniform mod W on every such dyad. This time one needs the **ordinary integer floor**, not the field inverse. In each class `b=Wj+r`, the fractional part of `p/(Wb)` is uniformly distributed, giving the assertion by dividing the unit interval into W equal pieces. For each fixed nonzero Fourier frequency, the k-th derivative of the phase in j has constant sign and magnitude comparable to `λ=p/B^{k+1}` with constants depending on W, frequency and k. Take fixed `k≥3` with `(k+1)ε>1`. Then `λ→0` and `λ B^k→∞`, uniformly. To spell out van der Corput, choose H strictly between

    max(1,(B²λ)^{−1/(k−2)})  and  min(B,λ^{−1/(k−2)})

with ratios tending to infinity on both sides (e.g. geometric mean). After k−2 differencings with positive steps ≤H, steps below ηH cost `O_k(η)` of the tuples for fixed η>0. Otherwise the second derivative has size comparable to `μ=λ H^{k−2}` by iterated integration, so the normalized second derivative bound is `O_η(√μ+1/(B√μ))=o(1)`. Let η decrease to zero; Weyl's criterion proves the claimed uniform distribution. Applying CRT and then increasing the fixed W gives the same vanishing product as in part 1. Thus the middle dyads each cost `o_ε(p/log p)` since `x≍p/B`. Summing the dyads and finally letting ε decrease proves the theorem.

**Assessment.** This is not a detection algorithm. It tests the specific global forcing inequality on the true arithmetic data, including the contribution from all hits which individually create a full interval of occupied scales. The normalization is already rigid on a sterile sector, and whole-space dimension packing has slack of order p. Neither supplies a strict rank excess on an individual row. F1–F4: as in §§17–19, the application to ES uses the five-slice theorem at a prime and 4, not a prime-square inference, a statement about 8, or a prediction on a single restricted line. All distribution here is internal to one fixed p. I see no remaining route from these exact identities to a proof without a different source of positivity.
