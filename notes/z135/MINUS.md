# MINUS — simultaneous odd-character obstructions on the three actual faces

## §0

Result: At **each** sufficiently large prescribed prime `p≡1 (8)`, even putting every odd prime through `c log p` on demand into X or Y, there are polynomially many squarefree `R≍p` sharing a large negative prime at which both moving faces span all quadratic signs but **all three actual inventories** miss `−1`, even with log-power extra copies or an arbitrary auxiliary square of small power height. The X and S obstructions use **one and the same** odd character; Y uses a separately chosen one. Across the levels the characters agree on shared components, even while realizing every small pair `d|X, e|Y` of §1 on designated levels.

Label: PROVED rel. Dirichlet GRH (external Lean verification reported, unrefereed, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; classical twisted prime estimate, only §2 below), PNT, Mertens, Brun–Titchmarsh, the upper linear sieve, the prime-modulus Weil bound for Kloosterman sums, quadratic reciprocity and elementary Fourier analysis. No effective onset or priority claim.

Scope: A large selected family, **not all R**. No implication of ES failure, or solution, at p. The compatibility is for one choice of row per R, not for combining Y with X at one R. The small-prime choices specify divisibility, not exact valuations or exclusion from the other face.

Review: none.

Triage: METHOD-CX.

STATUS delta: none.

**Exit first.** Put `X=p+R, S=R+1, Y=pR+1`. For `0<R<p`, `R≡3 (4)`, a single positive rational `w≡−1 mod R` whose numerator times denominator in lowest terms divides one of `pX/4, pS/4, Y/4` suffices by [VEER](../z134/VEER.md) §6 with `b=1`. In fact these are the residual denominators after subtracting one unit fraction, with residual numerator R; if `w=u/v`, `uv|Z`, `R|u+v`, then `R/Z` splits at denominators `(u+v)Z/(uR),(u+v)Z/(vR)`. No path or credit condition needed. I tried to use the simultaneous agreement of Jacobi with `χ_p=(·/p)` on the actual moving factors to contradict absolute phase compression as in [ANCHOR](../z134/ANCHOR.md) §§1–2. The obstruction below uses **all** the private factors too, and requires no high-multiplicity tier. It is not a statement about ANCHOR's diagonal law. Compare [PHASE](../z122/PHASE.md) §§1–6, where two different inventories at each W have separate characters. Here the residual sizes that permit the common X/S character and the concurrent Y test come from a logarithmic triangle and a modular hyperbola (§§3–5).

## 1. Statement

Fix `K≥1`, put `L=log p`. There is a constant `c=c(K)>0`. Prescribe each odd prime `q≤cL` to either X or Y, in any manner. Fix any prime `p^c<H≤2p^c` with `H≡3 (4)`, `χ_p(H)=−1` (such primes exist). For every sufficiently large p as above there are at least `p^(1−31c)` squarefree `p/2<R<p`, `R≡3 (4)`, divisible by H, with all the following properties.

* Every prescribed prime divides the prescribed face. There are also two disjoint lists of `⌊cL/log L⌋` primes in `[L^10,2L^10]`, all with `χ_p(q)=−1`, one list dividing X, the other Y, the **same lists throughout**. On **each list separately** the vectors `((q/r))_{r prime | R}` span the whole sign group (signs multiplied componentwise). Thus the sign vector of `−1` is realized by a squarefree product from either list, and the unrestricted generated group contains `−1`: the quotient by that group equals its own squares, hence has odd order.
* Use either inventory

      U = p X S      or      U = p Y.                                 (1)

  For **every** positive rational w supported on U with `|v_q(w)|≤L^K v_q(U)` at every prime and **all** positive `a,b` with `ab≤p^c`, `(ab,R)=1`,

      w (a/b)² ≢ −1 mod R.                                            (2)

  There is no common-digit convention on large factors. Even mixing the X and S letters is allowed, and p has been adjoined in Y too. In particular neither an ordinary payment nor a direct lift with debt `≤p^c` can occur here: for the latter, in the notation of [BYPASS](../z133/BYPASS.md) §1, `R|v+αd h²`, `α=1` or p, `dv|X/4`, `h` the debt. Take `w=αd/v` (h is a unit).
* For either U and **any** specified odd character at H there is an odd character `ψ` modulo R with that component and

      ∑_{q prime | U} v_q(U) ‖ψ(q)‖ ≤ L^(−K−1),                        (3)

  where the norm is distance in turns to 1. There is a subfamily of at least `p^c` levels with the following simultaneous version: prescribe the same H-component throughout, and independently choose **either** U at each level. The characters in (3) can be taken from **one character on the lcm** by using its prime components belonging to the respective levels. In particular all their components on overlaps agree. This still gives one common character for X and S at each level where the first choice is made.

**Simultaneous divisibility requests.** Keep p and H fixed. Take up to `⌊p^c⌋` requests, with repetitions allowed. A request consists of the assignment through `cL` and two coprime odd positive integers d,e with `de≤p^c`, asking also for `d|X, e|Y`. Require small primes of d,e to be assigned to X,Y respectively. Each request separately has `≥p^(1−31c)` eligible levels. One can give each request its own distinct R with the sign, exclusion and character conclusions above, including the lcm compatibility across the **chosen** levels. The two negative lists may vary between different requests (not between repeats). In particular one family can include **every** coprime odd pair `de≤p^(c/2)` with **every** compatible small-prime assignment: there are `O(p^(c/2)L)·2^π(cL)<p^c` such requests. Thus even a dense collection of true prime signs, and their co-occurrence in every such permitted combination, is compatible with simultaneous misses on these levels. No claim concerns the remaining levels.

For odd primes `q|XY` one has `(q/R)=(−R/q)=χ_p(q)`, using `p≡1 (4)` and `R≡3 (4)`. Thus on the tested moving letters the **even** character `ψ(·)(·/R)` tracks the actual `χ_p` to the precision of (3), notwithstanding full quadratic span. With (2) we also rule out any short square correction, not just squares already supported on U. This latter claim does not follow from (3) alone.

## 2. A progression with full quadratic span

All small constants below are absolute except for c. First use the estimates of §§3–5 to fix a sufficiently small `δ>0`, then set `τ=δ/40`, `σ=10^(−5)τ`. Take c so small that `100c<σ` and `(K+10)c<δ/10000`. The estimates first choosing δ will only require that the progression modulus A below satisfy `A≤p^(30c)` with c sufficiently small in terms of δ.

Work with any one request `(d₀,e₀)` (both 1 for the basic statement) and put `C=d₀e₀`. Use the classical Dirichlet-GRH estimate `O(√x log²(mx))` for the log-weighted prime sum of a nonprincipal character of modulus m. It gives the H supply on projecting to `3 mod 4` and to sign − at p. Draw the two lists independently with replacement from the negative primes of the stated dyad, excluding primes of C. Their pool has size `≫L^10/log L` by the same estimate (the exclusion costs `O(L)` primes), and repetitions have probability `o(1)`. Let B be the product of the list primes and the prescribed small primes not dividing C (use distinct draws), and fix one progression

    A=4 H² B C,   R≡3 mod 4,    R≡H mod H²,
    R≡−p mod d₀,   R≡−1/p mod e₀,
    R≡−p mod q   (X primes of B),    R≡−1/p mod q   (Y primes of B).  (4)

Indeed `A≤p^(30c)` by PNT (`log B≤(21c+o(1))L`). Call the number of R in our interval on this progression N, so `N∼p/(2A)`. Use uniform expectations over these R. All error estimates below are uniform in the allowed progression. Here `H∥R` and `(R,BC)=1`. We may omit non-squarefree R at cost `o(N)`: away from A sum `O(1/r²+1/N)` over primes `cL<r≤√p`.

Choose the lists as follows. For squarefree odd `d≤p^.25`, `(d,H)=1`, `e∈{0,1}`, `dH^e>1`, call d bad for e and the list if `(q/(dH^e))` is constant `+1` or constant `−1` throughout it. On our pool each sign has probability at most `.6` uniformly for large p: the Jacobi character and its twist by `χ_p` are nonprincipal of polynomial modulus, so apply the displayed GRH estimate and partial summation. The expected sum of `1/d` over all bad d, both e and both lists, is `O(L·.6^⌊cL/log L⌋)=o(1)`. Fix distinct lists giving `o(1)`. This selection precedes (4).

Write `R=HM`. If the sign vectors fail to span, some nontrivial product `H^e d` of prime factors of R has symbol + throughout a list, `d|M`. If `d≤p^.25` this costs `o(N)` since `d|M` has probability `O(1/d)` (impossible if `(d,A)>1`). Likewise if `M/d≤p^.25`, since the complementary product has symbol − throughout by the actual sign at R, so cannot be 1. Otherwise count pairs `d,m` with `dm=M` and both `>p^.25`. For fixed e the Jacobi tests on d allow a proportion at most `2^(−⌊cL/log L⌋)` modulo 4 times the list product: fix d mod 4 and apply reciprocity independently at every list prime. This bound up to a constant holds on each dyad for d since the period is `≤A`. For fixed eligible d, m lies in one class modulo `A/H` by (4), giving `O(N/d)` possibilities since `m>p^.25`. The total is `O(NL·2^(−⌊cL/log L⌋))=o(N)`. This proves the claimed span apart from `o(N)` levels.

## 3. Two large factors at once: the logarithmic triangle

Write `P_U=P⁺(U)` for largest prime factor. We show, for δ sufficiently small, that

    Pr[P_X P_S > p^(1+δ)] > .495.                                    (5)

This statement uses the raw X and S, not the products in (1). First count the opposite event with threshold `p^(1−δ)`. Put `f_U=∑_{q|U, q prime, q∤A} log q / L`. For U=X,S,

    E |1−f_U| ≤ 30c+o(1).                                             (6)

Indeed the log size is `L+O(1)`, and primes dividing A cost at most `log A` up to their prescribed valuations. Additional powers there have divisibility probabilities at most `q^(−j)+O(1/N)` for j extra digits by (4). Their expected extra log is `o(L)` by Mertens (or split at `L²`, using `log A=O(L)`). Repeated powers off A cost `O(1)+o(1)` in expected log, by summing `log q (q^(−j)+O(1/N))` for `j≥2, q^j≤2p`.

On `P_X P_S≤p^(1−δ)`, every pair in `f_X f_S` has `qr≤p^(1−δ)`. Distinct primes off A impose one class modulo qr. The normalized expected weight of those pairs is at most

    L^−2 ∑_{qr≤p^(1−δ)} (log q log r)/(qr) + o(1) ≤ 1/2+o(1),

by Mertens twice (triangle of side `1−δ` in logarithmic coordinates); the rounding costs `O(p^(1−δ)L/N)=o(1)`. Equal primes must divide `p−1` and cost `o(1)` since `∑_{q|p−1}(log q)²/q≪L`. By (6) and `0≤f_U≤1+O(1/L)`, the event has probability `≤.5+60c+o(1)`.

### The boundary of the triangle

We need `Pr[p^(1−δ)<P_XP_S≤p^(1+δ)]` arbitrarily small. Fix `0<a<.05`, then `δ<a/4` small in terms of a, and `30c≪δ`. A prime divisor on either side in `[p^(.5−a),p^(.5+a)]` costs `O(a)+o(1)` by Mertens and the progression count. A prime divisor `r≥p^(1−2a)` of `V=X` or S also costs `O(a)+o(1)` as follows. Write `V=t r`, `d=(V,A)` fixed. Necessarily `t=d w` with `(w,A/d)=1`. At fixed t, r lies in one reduced class modulo `A/d`. Brun–Titchmarsh through `2p/t` gives a bound

    ≪ p/(d φ(A/d) L) · ∑_{w≤2p^(2a), (w,A/d)=1} 1/w ≪ a p/A

for the count, since the reciprocal sum is bounded by the Euler product through `2p^(2a)` omitting primes of `A/d` (all below the cutoff).

In the remaining boundary choose the smaller prime q of the pair on U and the larger r on V, `{U,V}={X,S}`. We have `p^a<q<p^(.5−a)`, `p^(.5+a)<r<p^(1−2a)`; in particular a smaller `q≤p^a` would have required the previous large r case. We can discard `q|p−1` at `o(1)` probability by the size of q. On dyads `q≍Q, r≍J`, fix q and `t=V/r≪p/J`, so `tr≡V−U mod q`, a nonzero class. Thus r is specified modulo `q A/d`. The dyad gap gives `log(J/(qA/d))≫aL`. The number of t is `O((p/J) φ(A/d)/A)` by counting `w` coprime to `A/d` as above (`p/J≫A`). Brun–Titchmarsh in this progression for r, and the prime count for q, give a total per dyad pair

    ≪_a (Q/L) (p/J) φ(A/d)/A · J/(Q φ(A/d) L) ≪_a N/L².

There are `O(δ L²+L)` dyad pairs. First taking a small and then δ small makes the boundary cost `<.003` eventually. This proves (5).

## 4. A strict majority on the inverse face

For sufficiently small δ we have

    Pr[P_Y > p^(1+δ)] > .51.                                         (7)

We use the log-mass argument of [PHASE](../z122/PHASE.md) §2, here on `pR+1` in a progression of step `pA`; its middle band needs a different estimate. We may decrease δ in all sections before fixing c.

**Middle band.** Primes `p^(1−δ)≤q≤p^(1+δ)` dividing Y occur with expected count `O(δ+1/L)`, with absolute constant independent of A. Indeed for a dyad `Q<q≤2Q` count `qt=Y` in the larger box `1≤t≤2p²/Q` subject to

    qt≡1+pR₀ mod pA,         (q,A)=1,

where `R₀` denotes the residue in (4). In this box first count integer q with `d|q`, for squarefree `d≤p^.01`, `(d,pA)=1`. For each unit `q mod A`, t is in one class mod A, not necessarily a unit. The condition `qt≡1 mod p` on intervals of progressions of steps `Ad,A` gives for this class pair

    (p−1)/p² · Q/(Ad) · 2p²/(QA) + O(p^(.5+2δ) log²p).              (8)

For clarity, project the two intervals onto `𝔽_p` with multiplicity. For either, the sum of absolute normalized Fourier coefficients is `O(p^δ+log p)` by the geometric series and invertibility of the step. The double zero frequency gives the displayed main term, with negligible endpoint rounding. All other frequencies cost `≤2√p` in the inverse graph sum by Weil (or 1 when just one frequency is zero). This proves (8).

Summing over the `φ(A)` classes, the main terms have density `1/d` relative to the d=1 term. Apply the dimension-one upper linear sieve to q at level `p^.01` through `p^.003`, omitting primes of A. The Mertens product is `≪ A/(φ(A)L)`, with the usual dimension-one inverse product bound since omissions can only decrease that inverse. The summed remainders in (8) are `≪A p^(.51+2δ) log²p=o(N/L)` for our constants. Hence the prime count per dyad is `≪N/L`, proving the claim. The squared primes in this band cost negligibly: if `q²|Y` write `Y=j q²` with `j≤2p^(2δ)` and `q≤p`; each j gives at most two q by reduction modulo p. This also handles multiplicities in log weight.

**Log mass.** Let f be the log of the `p^(1+δ)`-smooth part of Y divided by L. For primes below the band sum the prime power probabilities `1/q^j+O(1/N)` off A, through `q^j≤2p²`. There are `O(p^(1−δ)L)` such powers, so the rounding is negligible. At primes of A allow the forced powers through `v_q(A)` as in (6); the extra expected log is `o(L)`. Consequently

    E f ≤ 1 + 30c + O(δ) + o(1) ≤ 1.001

for sufficiently small δ. Put `g=∑_{q≤p^.2, q prime, q∤A, q|Y} log q / L`. By Mertens and CRT,

    E g=.2+o(1),             E g²=.06+o(1).

Indeed the off-diagonal gives `.04`, the diagonal `.02` by partial summation; omitted prime divisors of A contribute `o(L)` to the unnormalized first moment sum, and rounding on products is `O(p^.4/N)`. On the event E of no prime above the threshold, `f=2+O(1/L)`, so `Pr(E)≤.501`. Cauchy gives `E[1_E g]≤√(.501·(.06+o(1)))<.174`. Since `f≥g` off E, the strengthened upper bound is `2 Pr(E)≤1.001−.026+o(1)`. This proves (7).

## 5. Simultaneous elimination on two inventories

From (5),(7) a proportion `>.005` satisfies both. Retain the successful sign tests and squarefreeness from §2. For the factorization `R=H D M_*`, let D contain the primes of `R/H` through `p^σ`. Then `E log D≤(σ+o(1))L` by the progression count off A and Mertens (on nonsquarefree R count each prime once). Discard `D>p^τ` at cost `≤10^(−5)+o(1)` in proportion. Thus `ω(M_*)≤1/σ` and `(M_*,A)=1`.

Also discard `ω(XSY)>100cL/log L+L^.5` at `o(1)` cost. Indeed A has `≤40cL/log L` distinct primes eventually since `A≤p^(30c)` and `A≥ω(A)!`. Off A the expected number of distinct factors through `p^.2` is `O(log L)` by the progression count, and larger ones contribute `O(1)` by size.

There are now two **separate** eliminations. Define

    T = (X/P_X)(S/P_S)    for p X S,       T = Y/P_Y   for p Y.

In either case `T≤p^(1−δ/2)` by (5),(7). Let `𝒜` consist of p and all the distinct prime factors of T. Treat as exceptional any retained R for which either alphabet has one of the following relations modulo `M_*`, where `B₀=⌈L^(K+5)⌉` and the integers `|j_q|≤3B₀`:

    F=∏_{q∈𝒜} q^j_q ≡ ±1,            not all j_q zero;                (9)
    F (a/b)² ≡ −1,                   a b≤p^c,   (ab,R)=1.           (10)

In (10) even zero exponents are allowed. The exceptional count is `o(N)`. To see this, enumerate T through the given bound subject to the support cutoff. The alphabet and its integer entries are fixed by T. The number of exponent choices per T is at most

    (6B₀+1)^(100cL/log L+L^.5+1) ≤ p^(δ/50),

and a,b cost `O(p^c L)`. For each choice, `M_*` divides a nonzero integer of log size `O(B₀ L)`: clear denominators and use unique factorization in (9), positivity in (10). This integer has `O(B₀ L)` possible prime factors; choosing at most `1/σ` gives `p^o(1)` possible squarefree `M_*`. Finally enumerate `D≤p^τ`, fixing R since H was fixed. The resulting bound `p^(1−δ/2+δ/50+c+τ+o(1))` is `o(N)`. The calculation does **not** multiply the two T counts.

This proves (2): each excluded giant prime has an expression on the residual alphabet modulo R,

    P_X ≡ p/(X/P_X),      P_S ≡ 1/(S/P_S),      P_Y ≡ 1/(Y/P_Y).      (11)

Use these only for primes not already in the respective 𝒜, choosing either X or S expression if the two largest primes coincide. The original sum of absolute exponents is `O(L^(K+1))` by size. After substitution the exponents on 𝒜 are `O(L^(K+2))`, within (10), and the congruence would persist modulo `M_*`. In particular the full product valuations in the actual budgets are covered, not just distinct or programmed factors.

## 6. Compatible characters

Use [PHASE](../z122/PHASE.md) §4's elementary character argument. For either alphabet at a retained level, a uniform even character modulo `M_*` agrees with independent circular Haar measures on the axes in 𝒜 for all monomials of coordinate frequencies through `3B₀`, by (9) and character orthogonality on units modulo global sign. Specify any odd H-component θ and aim at phases `θ(q)^(−1)` on 𝒜. To see the simultaneous approximation, weight each rotated coordinate `z=θ(q)χ(q)` by the probability density proportional to

    |1+z+⋯+z^(B₀−1)|⁴ .

Its degree is `2B₀−2`, and its mean squared chord error `|1−z|²` is `O(B₀^−2)`: the squared norm of the triangular coefficient sequence of the squared geometric sum is `≍B₀³`, that of its first difference is `2B₀`. The product density therefore has mean 1 on the even characters and gives expected sum of squared chord errors `O(L/B₀²)` there. Some χ gives error `O(√L/B₀)` in turns on every axis. Take `ψ=θχ`, trivial on D. By (11) a giant has error `O(L^(3/2)/B₀)` and `∑ v_q(U)=O(L)`, proving (3).

The retained count `≫N` exceeds `p^(1−31c)` eventually, uniformly per request. For the basic subfamily repeat a single request `⌈p^c⌉` times; in general use the indicated requests, fixing the lists once per distinct request. Greedily take one retained level per request with disjoint `M_*` supports. In the **current** progression each previous selection forbids `O_σ(N/p^σ+1)` levels by counting multiples of the selected private primes: each exceeds `p^σ>A`, and there are at most `1/σ` of them per selection. Even after `⌈p^c⌉` selections this costs `o(N)`. These private primes also divide no D or H. Thus for either choice per level the local components θ, the trivial components and the private choices coexist on the lcm by CRT. This completes the proof.

## 7. Remaining gap and screens

Just **one** favorable R would suffice, possibly well outside these late progressions. They are selected *after* fixing p; their existence shows why even highly correlated actual sign supplies, full sign span on both moving faces and odd-character compatibility on overlaps cannot on their own close the argument. A stronger possible test would require one and the same character for all three faces at a single R. The present elimination would need the product of **both** cofactor counts below the number of available levels, roughly `P_X P_S P_Y>p^(3+ε)` here, whereas (5),(7) force only `>p^(2+2δ)`. Nor is an arbitrary relation mixing Y with X or S a payment. I have no contradiction from simultaneous misses at **all** R.

* F1: the negative H and the two lists of actual negative primes use primality and the nontrivial character at p; impossible at a unit square. No exclusion of near-square primes.
* F2: the stated residual denominators use division by four; this is a family of failures of sufficient tests, not a threshold-free numerator-uniform representation claim at 131 or 241.
* F3: no extension to composite zeros such as 4545; the prime modulus in (8) and the sign twists matter.
* F4: neither ★, López nor a single-field positive witness is inferred at 409,2521,3361. All averages in the obstruction are over auxiliary choices for the given p.
