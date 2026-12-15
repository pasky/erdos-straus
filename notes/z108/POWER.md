## §0
Result: Under the two Confined3 conditions alone, both PairedNorm prime sources can be entirely positive simultaneously; even arbitrarily many simple primes with all subproducts distinct can coexist with joint fixed-length failures at the least nonresidue on primes one above a square. Label: PROVED (point example, elementary with Lucas checks); CONDITIONAL on Schinzel H (§§3–5; also uses Hilbert reciprocity and Chebotarev); family 385 implications in §2 CONDITIONAL on the cited manuscript statements only.
Scope: A method counterexample for two sources under confinement and a simultaneous obstruction for fixed menus, not failure of ScaledFrame.At or all Type II, not a disproof of an eventual bound with a growing menu and not a solution of ES.
Result (R2): At every large hard p one can align the entire squarefree product X of simple negative letters from disjoint 324-blocks, with polynomially many repetitions of both packets, yet miss −1 even with >k^(1−ε) distinct signed products and −1 in the generated subgroup. Label: PROVED rel. Dirichlet GRH (STATUS §1B), the linear sieve and Elsholtz–Tao Prop. 1.7 (§7).
Scope (R2): Selected late slots and all slots retaining their large prime, not all choices of alignment, not an obstruction to ES.
Review: cross-model Claude Opus, `data/z108/xreview/REVIEW_POWER_OPUS.md`: R1 `97a70fb0f` on `679b7b398` (§§1–6, source statements and point replay including independent checks; not the QuickII index identification or the z102/z106 conventions beyond the T identity). R2 addendum `8e7d79b0a` on the full diff through `027b53d74` (MUST-1 correction verified, script rerun, §7 accepted; unchanged §§2–6 not rechecked). Precision edits after review.
Triage: METHOD-CX / BARRIER-SCOPED
STATUS delta: none

# Simple prime factors on both sides of the paid test

## 1. The square and two candidate sources under confinement

Use [cktang88, PairedNorm](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc890ec86a4715803902c34d2aaa28abdb/research/PairedNorm.md) (Dec 14 snapshot; [work queue](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc890ec86a4715803902c34d2aaa28abdb/WORKQUEUE.md), **retired** Dec 13 assignment 3, not the implication under full QuickII failure). Write `p=4M+1` prime, `p≡1 (24)`, `χ=(·/p)`. A positive prime in the sign terminology below means `χ=+1`. Assume **Confined3(X) and Confined3(K)**: all primes of `X=M+1` and `K=3M+1` are 1 mod 3 (see also `notes/z91/HEIGHT.md` §§8–9). These are the hypotheses on X,K in [`PairedNorm.frame` and `.split`](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc890ec86a4715803902c34d2aaa28abdb/ESC/PairedNorm.lean#L129-L151). They follow from the two misses in the external note, **not conversely**. In particular `ScaledFrame.first` is used at line 210 to deduce `Confined3(K)` from `¬ScaledFrame.At p 3 2`; the latter is a separate premise of `PairedNorm.conjecture_iff` at lines 191–194 along with ThirdResidual and failure of QuickII. None of our examples purports to satisfy that full premise. The shared norm gives

    X=x²+3y²,     K=u²+3v²,      XK=c²+3D²=3M²+p,
    i=(M−D)/2,    j=(M+D)/2,    c²=p+12ij.

For the last equality use nonnegative c,D; `D<M` since `XK<3(M+1)²` and p is nonsquare, and D is even by reduction mod 4. Every prime of `12ij(i+j)` is positive by reciprocity. The proposals to get a *negative* prime for Type I were to factor (a) `c(c−1)(c+1)` and (b) the nonzero matrix entries `3y±u,v±x`, allowing **all** choices. A negative prime is needed e.g. in any `d` with `4d|p+s`, `s|4a²d+1`, `s>0`: for odd `s≡3 (4)` one has `(d/s)=−1` and `(r/s)=(r/p)` on each prime `r|d` by reciprocity and the supplement at 2. Thus not even arbitrary products of positive primes can give d.

**A trap with polynomial coordinates.** Take

    p=P(t)=144t⁴+1,  M=36t⁴,  X=36t⁴+1,  K=108t⁴+1,
    (x,y,u,v)=(1−6t²,2t,1,6t²).

Whenever `p,X,K` are prime, `t>0`, both confinement conditions hold. Hence the denominators X and pK at level 3 in §3 admit no completion (all divisors of pX and of K are 1 mod 3). This says nothing against the full scaled test. Also `⌊√p⌋=12t²`. There are just two possible c's:

    |1−6t² ± 36t³|.

Indeed the displayed representations give both by multiplication. In the Eisenstein UFD each of the distinct primes X,K has one conjugate pair of factors, so the two choices up to joint conjugation exhaust their product. Only multiplication by ±1 among units preserves integral coordinates in `ℤ[√−3]` for an element of odd norm (the coordinates have opposite parity). This also proves uniqueness up to signs for X and K individually and covers *every* split, by reversing `D=j−i`.

**Point counterexample to supply from confinement.** `t=66598700`, `p=2832862526702898209576078400000001≡1 (840)` has `p,X,K` prime. The c's are `10634075888919431857860001`, `10634075942144073958139999`; the absolute entries are `1,399592199,399592201,53224642100279999`. All **26** distinct primes in (a) and (b) combined have positive sign. This is stronger than absence from a solution gcd for these sources. The prime has least nonresidue 13 and an actual QuickII hit: `W=(p+7)/4`, `R=250174916|W²`, `7|W+R`. **Correction to 679b7b398 (REVIEW_POWER_OPUS).** The point actually satisfies `ScaledFrame.At p 3 2`. The reviewer's witness `(s,a,b,d,A)=(159,3767104423807045491457551063830,17,47,4)` has `p+s=4Aad`, `b²+4d=3s`, `gcd(s,2)=1`, `(2ab)²≡4 mod s`. With `v=(A+pa)/s` integral it gives the triple `Aad,Avd,pavd`. This refutes the previous wording “two misses” for the original scaled hypothesis. Reproduce the factorizations, recursive Lucas primality checks (SymPy supplies candidates only), signs and both cleared triples by one Python engine:

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project --with sympy python -B scripts/z108_power.py)
```

## 2. What the powerful progression input actually gives

I use the statements in [Gaps](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex) and [Beal](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex) by TeX label, not as verified inputs. Let `S(n)=∏_{r∥n}r` (r prime), `γ=5/3−√(5/2)`.

* Gaps `I:main`, `I:gap`: for integers `N>D>0` with `N−D,N,N+D` powerful (`S=1`), `D≥3` and `D>N^(1−3/√10)/52`; for every integer `N≥2`, `S(N−1)S(N)S(N+1)>N^γ/1173` and `S(N)S(N²−1)>N^γ/2345`. In particular every split above gives `S(c³−c)>c^γ/2345`. And **every** three consecutive actual slots `X_k=(p+k)/4`, step four in k, have at least one simple prime and the stated product bound. No averaging in p.
* Gaps `A:simple` (weakened): if `gcd(N,D)=1`, `N>D>0` and `U=S(N−D)S(N)S(N+D)` odd then `N^γ<708 D^(5/3) U`. Thus for **each** odd prime `q≠p`, `b=1,2`, and any three successive positive d's centered at e in `p^b+4qd`, their product of simple parts exceeds `(p^b+4qe)^γ/(708(4q)^(5/3))`. These are the Type II and Type I side integers of §3. They are odd and the indicated step is coprime to the center. For the least nonresidue `q=p^o(1)` (e.g. rel. Dirichlet GRH as in STATUS §1B) this is `≥p^(bγ−o(1))`. It does **not** give this power for `1+4pqd` at small e: the step there already costs `(4pq)^(5/3)`.
* Beal `thm:beal`: positive integer bases with `x^i+y^j=z^k`, all integer exponents ≥3, have a common prime divisor. `thm:catalan`: for signed powers of nonzero rationals with integer exponents ≥2 not both two, sum 1 requires the terms `9,−8` of exponents `2,3` up to exchange. The square `p²` prevents a Beal argument on `p²+4qd`, even given higher powers for both other terms. Dividing by the sum need not leave two rational powers either. A direct Catalan test is on `4pqd+1`: if `4pqd` and `4pqd+1` are both perfect powers, of exponents ≥2 not both two, then `4pqd=8`. Likewise on the split, `1−1/c²=(p+12ij−1)/c²` cannot be a rational power of exponent ≥3 for `c>1`. For the near-square pencil `p−1=(12t²)²` neither summand in `1+(12t²)²=p` gives the missing high power of p. `thm:repunit`, for every integer base ≥2 and length ≥12, supplies at least one prime of order one or two in the repunit, not a divisor class.

**Pointwise removal of all the known primes in one frame (CONDITIONAL on Gaps `I:gap` only).** Take any nonzero integer R and any `3m` consecutive X slots above `p/4`. Multiply together the **distinct** primes occurring simply in a slot and not dividing R, calling the result V. With `L_m=∏_{r≤3m, r prime}r`, one gets

    V > (p/4)^(mγ) / (1173^m L_m^(3m) rad(|R|)).

Indeed multiply the bounds on m disjoint triples, erase all the small primes at the displayed cost, and now no prime can occur twice, since it would divide the index difference. In particular with one chosen frame and split take for R the product of `12ij(i+j)`, `c³−c` and all nonzero matrix entries. Then `R≤36p^8` by the sizes in §1 (`12ij(i+j)<p³`, `c<p`, the four entries bounded by `3√p,3√p,2√p,2√p`). Every block of 324 actual slots gives `V≫p^(108γ−8)`, an exponent above 1 (already so for `m=106`, 318 slots). This is not a practical threshold: at `m=108` the log of the denominator constant `36·4^(108γ)·1173^108·L_108^324` is about 97,979. The resulting lower bound crosses 1 at `log p≈7.92·10⁴` but crosses p only at `log p≈4.13·10⁵` (divide by `108γ−9`, not `108γ−8`). This is external *simple* supply at a prescribed prime, not negative supply. Even taking R to include additional known primes costs only their radical. Compare the asymptotic abc block estimates in `notes/z91/HEIGHT.md` §§2,5; this version has an explicit length and denominator. On the primes in §3 with `4J−1` large enough to contain that block in the initial levels, all these new slot primes can still be positive. The pointwise implication and the examples use different hypotheses.

The direction I tried is to force *a lack* of simple primes from simultaneous misses, or force a nontrivial power by bounding the distinct primes allowed. The following construction tests this with **whole** true factor lists at both the ordinary slots and a genuinely negative label. Merely forcing a pattern of negative signs on small primes would not test multiplicity. For an earlier radical test on different families (rays and the unpaid matrix) see `notes/z91/HEIGHT.md` §§1–7.

## 3. Simultaneous test theorem (CONDITIONAL only on Schinzel H, relative to standard reciprocity and Chebotarev)

Define a level to be `k≡3 (4)`, positive and prime to p. At k test the three first denominators

    X_k=(p+k)/4,    pY_k=p(pk+1)/4,    pH_k=p(k+1)/4.

In each case allow **all** completions by two positive integral denominators. These are the full X, inverse and static tests; in particular this includes both QuickII tests at index `(k+1)/4` (see [State](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc890ec86a4715803902c34d2aaa28abdb/STATE.md)). With reduced remainder `k/L`, completion is equivalent to opposite divisors of L modulo k: use `(ky−L)(kz−L)=L²` and divide the first factor by L. Here L is respectively `pX_k, Y_k, pH_k`.

**Theorem.** Fix any positive integers J and B, and any finite list of polynomials in t over the rationals. For arbitrarily large primes q there are infinitely many primes `p=P(t)≡1 (840)` as in §1 with X,K prime, q the **least** quadratic nonresidue at p, satisfying all of the following.

1. Every prime other than p occurring in a nonzero listed value, numerator or denominator, is positive. The two confinement conditions hold, both sources of §1 are entirely positive and **both c's are primes**, with `S(c³−c) ≍ c^(7/3)`. All three level tests miss through `k=4J−1`, and at every listed polynomial giving a level. The list may use any fixed polynomial expressions in p, `⌊√p⌋`, and the coordinates of **all** paired representations and splits: expand the finitely many signed choices first. For `k≤4J−1`, `S(X_k) ≍ X_k`, `S(Y_k) ≍ Y_k`.
2. All three tests miss also at the first J levels with `q|X_k` and the first J with `q|Y_k`. The first X level of this kind is prime, with `q∥X_k` and `(q/k)=−1`, so the subgroup contains `−1`: Euler's criterion gives `q^((k−1)/2)≡−1 mod k`. This is a **budget** failure even after including p.
3. For each `1≤d≤J` the following integers have **no** divisor in the indicated class, even reducing only modulo q:

       1+4qd          −p          p²+4qd      −p
       p+4qd          −1          1+4pqd      −1.

   In particular in the two short-residue arms of `notes/z102/ROTATE.md` §11 at q there is not even a trial with `d≤J`: the required `s≡−p mod 4q` would divide one of the first two integers. It also excludes **every paid determinant** `T=4UV−p(U+V)=qd` with positive third denominator `pUV/T` (actual coordinates of `notes/z102/RECORD.md` §2, including both orientations of the z106 determinant-one rows at scale factor `qd`). Indeed `q|UV` implies `q|U,V` by reduction of T, and `(4U−p)(4V−p)=p²+4qd` would give a forbidden divisor. The bottom line excludes the Type II tests with `ef²=qd` and `q|e`, by `notes/z84/GEOM_LATTICE.md` Thm 1 (and the corresponding `eb²` test). The modulus q really does divide the required modulus. No payment is inferred merely from having a divisor of the right size.
4. **Each** `X_k,Y_k` in item 2 and **each** nonconstant-in-p integer in item 3 has simple part comparable with its whole size as `p→∞` at fixed q. Each contains B primes of valuation exactly one with **all `2^B` subproducts distinct** modulo the relevant k or q. The multiplicative orders of the individual B letters may all be required to exceed B, and **all B at `X_{4q−a}` in the first X lift may be required negative**, where a is the fixed integer of §4. Constants in comparability may depend on the constructed progression. A genuine Type II solution exists at a later level.

Quantifiers matter: the first J tests do not mean the entire QuickII range. There is **no claim of `¬ScaledFrame.At p 3 2`** in this theorem, only confinement plus the stated exact tests. The X-test does exclude scaled witnesses with s **at a tested level**, because their first denominator `Aad=(p+s)/4` would complete. A different s is not excluded. No suppression of a growing function of p is asserted except by diagonalization with no rate. In particular the other root labels of the rotation test and the other charges of `notes/z106/PACKET.md` remain available. Compare the seeded construction `notes/z81/GAP_ES.md` §2, the trap lemma `Z53_NONCRTLOGIC.md` T1–4, and the prescribed deficit tests `notes/z102/ROTATE.md` §§8–10. Here the exact square, **all** the paired norms, a signed seed with its inverse lifts, and the simultaneous simple-factor statements are imposed together.

## 4. Proof: prepare the two prime searches

Use Schinzel H only for finite systems of irreducibles with integer coefficients, positive leading coefficients, and no fixed prime divisor of the product. In both applications discard duplicates. A useful convention for a fixed finite set of primitive irreducibles `G(T)` is to take positive leading coefficient and separate `T` itself. For all others `G(0)≠0`. On `T` divisible by a sufficiently deep product L of fixed primes including all factors of the `G(0)`, the polynomials `G(Lz)/|G(0)|` are integral, units at those primes. Use also z itself if T is requested. This works even if L includes additional primes; all primes of L will be positive at `P(T)` when `8|L`, by reciprocity. At outside primes larger than the total degree the root bound suffices when the polynomials stay nonzero as polynomials mod that prime. This convention handles the zero at `T=0` without pretending `T` itself is prime.

**Fixed readings.** Prepare the list of irreducible factors over `ℚ` of the nonzero polynomials in item 1, adding `P,X,K`, the two c's with both neighbors, the matrix entries, every requested level k and its `X_k,Y_k`, and all the initial levels and their X,Y. Clear denominators; include the fixed scalars among the constants requiring positive sign. `P,X,K` are irreducible: `T⁴+a` for `a>0` rational can factor only if `4a` is a rational fourth power (compare two monic quadratics), which fails for `a=1/144,1/36,1/108`. The two cubics giving c are irreducible by reduction mod 7 (no root). Thus the normalization with constant of absolute value 1 leaves each of these prime requests intact.

For any fixed factor G other than P, `χ(G(t))=+1` when `P(t)` is a sufficiently large prime and t is sufficiently divisible at a finite set of primes. Here is the T1–4 argument for this particular P. Put `β⁴=−144`, `F=ℚ(β)`, `π=1−tβ`. Then `Nπ=P(t)`; `(π)` is a degree-one prime, `β≡1/t` there. The algebraic integer `z=β^(2h)G(1/β)`, `h=deg G`, is nonzero. At every place above `2N(z)` require π locally square by taking t sufficiently divisible. Other finite places except `(π)` have both arguments units at odd residue characteristic; F has no real places. The Hilbert product formula for `(z,π)` gives local symbol 1 at `(π)`, i.e. `χ(G(t))=1`. Apply this also to `G=T`. Thus after normalization, prime values of the requested factors force **every** prime in item 1 to be positive except p itself. This needs only finitely many fixed congruences, chosen *before q*.

**Choose q.** Fix a positive integer b divisible by `J!` avoiding all roots of the nonzero fixed readings. Write `a=P(b)`, a nonsquare 1 mod 24. Choose a unit r mod a with Jacobi symbol `(r/a)=−1`. Require q prime with

    q≡r (mod a),     q≡2 (3),     q odd,     4q−a prime.

Then `(a/q)=−1`. Let `0<E<4a` satisfy `E≡0 mod 4`, `Er≡1 mod a`. For `1≤i≤J` define the two lists of levels

    k_i=4iq−a,       l_i=((E+4a(i−1))q−1)/a.

For large q these are the first positive lifts of `−a,−1/a` respectively modulo `4q` (`Eq≡1−a mod 4a`), all 3 mod 4. In the q search also request that each of

    H_k=(1+k)/4  for k in the two lists,        W_d=1+4qd  (1≤d≤J)

be a fixed positive integer times one growing prime to the first power. This is H on affine forms. Indeed prescribe q in the indicated classes, keeping `q,4q−a` units at primes dividing 6a and all other primes up to a bound larger than the number of forms and the coefficient primes. At each additional prime avoid the two roots. Take a positive integer in the progression where none of the affine values vanish. Refine at those same primes to fix all valuations and absorb the denominators of the forms; divide off exactly the fixed parts. All resulting forms are units there and outside, by the root count, the product has no fixed prime divisor. H gives arbitrarily large q. In particular **the stripped parts are bounded independently of q**. Requiring all `1+4qd` themselves prime instead would not be admissible for any `J≥1` here: `q≡2 mod 3` forces `3|1+4q`.

**Prepare the moving readings.** Now take `t≡b mod q²` so `p≡a mod 4q` (automatic mod 4). At the two lists form

    X_k=36t⁴+H_k,       Y_k=36kt⁴+H_k.

At each d form

    A_d=P(t)+4qd,     B_d=1+4qd P(t),     N_d=P(t)²+4qd.

Every one of these polynomials is irreducible. For the quartics use Eisenstein at the growing prime of `H_k` or `W_d`, coprime to k or qd respectively. For `N_d`, over `ℚ(√(−qd))` the fourth power required is `(-1+2√(−qd))/144`, of nonsquare norm `W_d/144²`. It is neither a square nor −4 times a fourth power, so the binomial is irreducible (the same quadratic comparison); its root generates the quadratic subfield and hence has degree eight. These irreducibles are distinct up to associates for large q: after scaling, the quartic constants are proportional to `1+k, 1+1/k, 1+4qd, 1+1/(4qd)` respectively, and the two k lists are disjoint (`a²≠1 mod q`). None coincides with a fixed reading for sufficiently large q.

At `t≡b mod q²` exactly the intended `X_{k_i},Y_{l_i}` are multiples of q among the moving readings, with valuation one: their values at b are `iq,(E/4+a(i−1))q`. The other X,Y are units by `a²≠1 mod q`, and `A,B,N` obviously are. All constants `H_k,W_d` are q-units. All fixed factors are units at q for q sufficiently large by the choice of b.

## 5. Proof: force distinct classes and finish the construction

**Deliberately put many simple primes in the actual budgets.** For every moving polynomial F of §4 take m to be its k or q modulus from item 4. For `0≤j<B` put `R_j=2^(840·2^j)`. There are arbitrarily large primes `r_j≡R_j mod m` with F having a simple root mod `r_j`. Indeed the splitting field has Galois group a subgroup of `S_8`, of exponent dividing `lcm(1,…,8)=840`. In the compositum with `ℚ(ζ_m)`, lift the cyclotomic automorphism `2^(2^j)` (m is odd) and raise it to 840. The result is trivial on the splitting field with the required cyclotomic action. Apply Chebotarev to its conjugacy class, omitting bad primes. Choose these primes all distinct, above every preassigned bound, avoiding coefficients, discriminants and nonzero resultants with all other readings. At each, prescribe t near that root modulo `r_j²` so the valuation is **exactly one** (avoid its unique Hensel lift). No other reading vanishes there. For q sufficiently large, m exceeds every product of the fixed R's and every `R_j^B`. The products are distinct integers by binary expansion, so the orders and distinctness assertions hold at the actual moduli. At the first X lift `k=4q−a` replace all these representatives for `X_k` by `aR_j`. Its splitting field is unramified at k: the leading coefficient 36 is a unit and the reduction `36t⁴+1/4` is separable. As k is prime, total ramification in `ℚ(ζ_k)` gives trivial intersection; thus any unit class works in Chebotarev. Subproducts remain distinct by their 2-adic orders, and again take q large relative to all the fixed products and powers. Now `(a/k)=(q/k)=(−k/q)=(a/q)=−1`. Since these new primes divide `X_k`, this makes each of them negative at p by reciprocity. This is a supply of negative **characters**, not representatives equal to `−1`.

**A later solution.** Choose a prime f, 3 mod 4, above all levels in the two lists and above `4J`, with `P(T)+f` relatively prime over `ℚ` to all the readings (only finitely many forbidden f, since each root of each reading forbids at most one). Take f away from the discriminant and leading coefficient of P. The splitting field of `P(T)+f` is then unramified at f, hence disjoint from `ℚ(ζ_f)` by total ramification. Choose a fresh large prime `r_*≡−1 mod f` splitting in that field by Chebotarev and away from the resultants. Prescribe t at a root of `P+f` there. Thus `r_*|X_f` with `r_*,1` opposite, giving an actual Type II hit after `1/X_f`. This is a fixed late level chosen **after** the demanded misses, not a way to solve ES for a prescribed prime.

**Second H application.** Let L in the normalization of §4 contain sufficiently deep powers at all primes below q, all those required for the fixed readings (including 840), all `k_i,l_i,H_k,W_d` prime factors, leading coefficient primes of the moving and fixed factors **except q**, and all primes through the total degree. Include neither q nor any of the fresh primes, which can be chosen last. No `k_i,l_i` is a multiple of q. Set `t=Lz`; the variable z itself will be prime. By CRT put z on a progression satisfying the prescriptions at q and the fresh primes. For each moving F request the prime value

    F(t) / ( F(0) · q^δ · ∏ r_j ),

where δ is one for the two intended kinds of q-multiples and zero otherwise, and the product uses just the primes assigned to F. Include all the normalized fixed factors as in §4 and z. The polynomials in the progression variable are integral (the coefficients after substitution have the required divisibilities, using the fixed values for constant coefficients), irreducible, with positive leading coefficients. At L-primes all divided polynomials except z are units by the choice of depth, and z can be chosen a unit since the step is coprime to L. At q and fresh primes all are units by construction, including z (none of the assigned roots is 0 there). At every other prime the total-degree test applies. Thus H applies. The least nonresidue really is q, since smaller primes are positive, and `p≡a mod q`. All claims now concern this same p.

**Why every price is missed.** For any fixed reading giving a level k, p and every factor of `X_k,Y_k` have Jacobi sign +1 modulo k. For p this follows by reciprocity from the sign of k at p (add the level polynomial itself). For odd primes r of either budget use `(r/k)=(−k/r)=(p/r)` since `p≡−k` or `p≡−1/k` there, and use reciprocity at p. For 2 to divide a budget we need `k≡7 mod 8`. Every prime factor of `H_k` has sign +1 mod k directly by `k≡−1 mod 4H_k`. Thus no opposite pair is possible, since `−1` has sign −1. These arguments apply also to all the initial levels, including the static tests.

At **moving** k from either list, reduce modulo k. Here p is 1. Every divisor of `H_k` is represented by one of a bounded list of positive rationals independent of q, because `H_k≡1/4` and `H_k` is fixed content times one prime. The factor q has representative `a/(4i)` or `1/(E+4a(i−1))`, respectively: `gcd(i,a)=1` by the choice of b, and `(E+4a(i−1))q=al_i+1`. The assigned primes have the fixed representatives `R_j` or `aR_j`. Since both X and Y at k are `1/4` modulo k, the remaining prime of each normalized value is represented by `1/4` divided by its known factors. Thus **every** divisor in all three tests has a representative in a fixed finite set of strictly positive rationals. All fixed denominators are invertible here by the displayed congruences, since actual factors and whole products are units. For sufficiently large q no k divides the numerator of the sum of any two such representatives. This gives item 2, including the subgroup statement by reciprocity at `k_1` prime. The same argument modulo q works for item 3: `W_d≡1`, and the A,B,N totals are `a,1,a²`, respectively. The two targets have strictly **negative** representatives `−a,−1`.

Finally all the moving values have only fixed factors (for fixed q and assignments) times one prime tending to infinity. In the fixed list every squarefree polynomial has simple part comparable with its absolute value: distinct irreducibles give distinct growing primes after normalization since distinct primitive factors are not proportional, and these primes eventually avoid all the fixed parts. This covers the initial X,Y polynomials (quartics with nonzero constant) and the two c's. For `C(t)=36t³−6t²+1` the two c's are `|C(±t)|` and

    C(t)³−C(t)=12t²(3t+1)(6t−1)(6t²−3t+1)C(t).

Only t is repeated among the nonconstant irreducibles. Hence the simple part has order `t^7` as asserted. This proves the theorem. ∎

## 6. Scope and falsifiers

|`data/z58/screens`|Check|
|---|---|
|F1 odd squares|The input is one above a square, not a square. The actual least negative prime and the late negative divisor of a slot would be impossible for a square unit by Jacobi.|
|F2 C-even and numerator 8|All decoders use 4, including `4H_k=k+1`. No assertion about a C-even solution, or about `8/131,8/241` or the 12 R₈ zeros.|
|F3 composite zeros|Uses p prime, hence neither the 285 composites nor 4545 are inputs.|
|F4 restricted zeros|No assertion of a star or G-star hit at any of the 14 or 38 zeros. The explicit control uses a full Type II split, not a restricted-line test.|

**Assessment (FRONTIER §§2–4,6–7).** The proposed contradiction is not just short of an effective height cutoff. Even a supply of simple factors of the correct sign at a prime level, together with many distinct actual subproducts on that row, is compatible with a true miss. B1: the arbitrary fixed readings are a designed trap, not a general obstruction to adapting to newly factored values. B2: the tied price survives in the class, even before requiring the full payment `d|W²`. B3–6: no count-to-existence transfer, averaging in p to prove a pointwise hit, sign-to-class inference or transfer between shifts. The Chebotarev step assigns *different* primes; it does not pool private factors. The transfer to try next would have to use **all** Type II failures to force a growing range of classes outside the bounded positive-rational sets, not just non-power values, two early norm representations or any fixed number of initial signed charges. No such extraction here.

## 7. R2: align the **entire** product in one actual slot, at every p

I tried changing the alignment rather than using the product lower bound as a count. The desired transfer is: harvest external simple primes from disjoint blocks, find a slot X divisible by their product, then multiply them with either sign to reach `−1 mod k`, `k=4X−p`. A repeated label cannot be spent twice without paying for its valuation at X. Two issues are logically separate: can the whole harvest occur together, and would such a harvest force a hit? The following puts very strong versions of the first and failure of the second at the **same prescribed p**, without Schinzel H or any family 385 claim. Compare `notes/z84/BUDGET_MULTI.md` §§1–3 (prescribing windows while varying p; quotient coverage), `notes/z84/CAP_TO_ZERO.md` §4 and `notes/z86/PAYMENT.md` §§1–3 (the elimination of a common digit). Here there is no opaque remainder at X, no averaging in p and no assumption on a factorization oracle.

**Theorem.** Fix `0<ε<1`, `A>0` and an integer `h≥1`. Write `σ=1/(2h+1)` and choose any fixed `0<α<min(ε/3,σ/5,1/12)`, `ρ=σ−2α`. For every sufficiently large hard prime p (`p mod 840 ∈ {1,121,169,289,361,529}`), after excluding the primes of **any** integer `1≤R≤p^A`, there is an integer `p/3<X<3p/8`, `k=4X−p`, with the following properties. Use the slot interval `I=(p/4,3p/4]`.

* `X=Dm` is squarefree, prime to R, and **every** prime of X has character −1 at p. Here `m=p^(1−α+o(1))` is prime and `D=p^(α+o(1))` is a product of `⌊(α/6) log p/log log p⌋` primes in `[(log p)^6,2(log p)^6]`.
* There are `≫D` disjoint ordinary **324-slot blocks** in I for each of D and m, all before X. In each D-block the first slot contains the entire D simply (every prime to valuation one), no other slot contains any of D, and m is absent throughout. The m-blocks have the reverse property. Thus one may take **any one** of each kind and at X use every marked letter simultaneously. Alternatively one can choose disjoint blocks separately for each individual prime, with at least `⌊log p⌋` copies per prime, no other prime of X anywhere on its block. These statements designate actual simple primes, not all primes counted in the lower bound of §2. For instance the two designated packet sizes are powers of p, but we are not claiming a single block transfers its entire product `V>p`, which would be impossible.
* The subgroup generated by the primes of D alone contains `−1 mod k`. Nevertheless the signed box on **all primes of pX** with every exponent in `[-E,E]`,

      E=⌊(log p)^(6(1−2α)/α)⌋,

  is injective modulo k and misses −1. Its size is `p^(1−2α+o(1))>k^(1−ε)`. In particular `S(X)=X`, all its letters are individually Jacobi-negative at k, and we may use the prime p as well. This is a lower bound for the maximum absolute exponent needed at this slot, not for a minimum over p's slots.
* **Changing the alignment.** For every `Z∈I` divisible by m, every `U∈I` with `|U−Z|≤p^ρ` misses −1 modulo `4U−p` even with the whole signed box `|j_r|≤h v_r(pU)` on primes of `pU`. Also **all three actual tests** of §3 miss there. This includes all the donor blocks, not just the two selected letters or the first slot in each block. It allows dropping all of D, changing every other factor and moving within the specified distance. It does not suppress all other large primes in place of m.

**Sparse exceptional locations, including repeated primes.** At fixed p at most `p^(1−σ+o(1))` values U in I admit that h-box hit. To see it, distribute the exponent of each prime of U among its occurrences, one digit in `[-h,h]` per occurrence (every integer in the indicated range is possible), and put occurrences of digit j into a product `u_j`, so `U=∏u_j`. Separate the prime p with digit b. Omit a largest `u_i`; `W=U/u_i≪p^(1−σ)`. Modulo `s=4U−p`, replace `u_i` by `p/(4W)`; all denominators are units. If `i=0`, the omitted group already has exponent zero and this substitution is vacuous. Then s divides the numerator of

    1 + p^b (p/(4W))^i ∏_{j≠i} u_j^j .

This is strictly positive and of polynomial height for fixed h. For each W there are `p^o(1)` ordered factorizations by the fixed-fold divisor bound, and then `p^o(1)` choices of s, which determines U. This is the common-digit argument without a squarefree restriction. The three actual tests together add at most `p^(3/5+o(1))` more exceptional U by Elsholtz–Tao Prop. 1.7: for each denominator of a triple, each of the three formulas fixes at most one U. Call the union bad. Thus at most

    p^(1−σ+ρ+o(1)) = p^(1−2α+o(1))                              (7)

primes m can occur within the forbidden pattern: for each bad U enumerate the `O(p^ρ)` integers Z at this distance and all prime divisors of Z. This deletes **all** re-alignments at those m at once.

**Produce the cohort.** Use the Dirichlet GRH prime number theorem for characters as in `notes/z106/PACKET.md` §2 (vetted input scope in `STATUS.md` §1B). At `Y=(log p)^6` the log-weighted count of negative primes in `[Y,2Y]` is `Y/2+O(√Y log²(pY))`; removing primes of R costs at most `A log p`. Take any D as stated from this supply; its log is `(α+o(1)) log p`. Write `M'=p/D`. Vary a prime `M'/3<m<3M'/8` of negative character, imposing that `k=4Dm−p` has no prime divisor below `p^.08`. There are `≫ M'/log²p` such m. Indeed for squarefree `d≤p^.30` coprime to `2Dp`, requiring `d|k` picks one unit progression modulo d, and the same GRH estimate gives log weight

    M'/(48 φ(d)) + O(√M' log² p).

The character twist is nonprincipal by the p-component. Primes of `2Dp` cannot divide k. The total error to this level is power-saving since `.30 < (1−α)/2`. The dimension-one lower linear sieve applies: local weights `1/(r−1)` off `2Dp`, zero on it, product condition by Mertens, sifting parameter `.30/.08>2`. Divide by `log p` for the asserted count. Remove primes of R and the exceptions (7), at negligible cost. All m are distinct from the primes of D.

**Make the subgroup contain −1.** If the primes of D fail to generate the full quotient of `(ℤ/k)^×` by squares, there is a nontrivial quadratic character trivial on them. Since k is odd, this is `(·/s)` for some squarefree `s>1` dividing k, by CRT and the odd-prime-power unit groups. It cannot be `s=k`, since `(r/k)=(p/r)=−1` at every `r|D` prime. Thus for `d=min(s,k/s)` we have

    p^.08 ≤ d ≤ √p,     either all (r/d)=+1 or all (r/d)=−1 for primes r|D.

This includes nonsquarefree k, by multiplicativity in the denominator. Use just `n=⌈10 log log p⌉` primes from D with product `D₀=p^o(1)`. Among residues modulo `4D₀` the two alternatives occupy at most a `2·2^(−n)` fraction by reciprocity and CRT, treating the two odd classes mod 4 separately. The reciprocal mass of eligible d in this range is therefore `≪2^(−n) log p+D₀/p^.08` by partial summation. Each d coprime to `4D` picks at most `O(M'/d)` integers m since `√p<M'`. The excluded count is `o(M'/log²p)`. For the survivors the quotient by the generated subgroup has odd order (squaring surjective), so −1 lies in the subgroup itself. No inference to bounded powers is made.

**Miss with more than `k^(1−ε)` distinct residues.** For primes r of D let `e_r` be digits, and let b,c be the p,m digits, all of absolute value at most `2E`. Modulo k the corresponding product becomes

    F=p^(b+c) 4^(−c) ∏_{r|D prime} r^(e_r−c).

As a positive rational independent of m it is never −1, and is 1 only for all digits zero by unique factorization (D odd). A nontrivial equality to ±1 in residues therefore forces k to divide a nonzero integer of absolute value `≤p^{O(E)}`. Such an integer has `O(E)` prime occurrences above `p^.08`, while k has at most 12 prime occurrences, all in this range. Thus each trial rules out only `(1+E)^{O(1)}` values of k, hence m. The number of trials is

    (4E+1)^(ω(D)+2) = p^(1−2α+o(1)),

small compared with the surviving count. This is why the roughness condition matters for growing digit ranges. Avoid all such equalities, giving injectivity by differences and the miss directly. In fact at least `≫M'/log²p` choices of m remain for **each** allowed D.

**Repeated donors and collisions.** For `1≤j≤D/10` start D-blocks at `X−jD` and m-blocks at `X−jm`. Both sets of blocks lie in I, strictly before X. They are pairwise disjoint since `D²≪p^ρ`, `p^ρ=o(m)` and `D≫324`. The first kind is within `p^ρ` of X, and the second starts on a multiple of m. The prime m misses each D-block since `324<jD<m`. Discard a D-block if `m−j` shares a prime with D. At a prime `r|D`, this costs at most `D/(10r)+1` indices. Discard an m-block if `jm≡i mod r` for some `0≤i<324` and `r|D`, at most 324 times that cost. Since `∑_{r|D}1/r=o(1)` and `ω(D)=o(D)`, almost all indices survive. The m-blocks have exactly one m at their first position since `0<D−j<m`; the D-blocks have exactly the desired simple occurrences since all primes of D exceed 324.

For the separate version keep `⌊log p⌋` m-blocks and for each prime `r|D` use starts `X−jr` with `1≤j≤Y/2`. The labels are simple after avoiding `j≡X/r mod r`. Each other small selected prime forbids at most 324 choices by the same calculation with `jr` in place of `jm`; m is absent by distance. Each previously chosen block removes at most one further choice since consecutive potential starts are r apart and `r>648`. Only `O(ω(D) log p+log p)=o(Y)` choices are lost, so greedy selection works. All these blocks are within `p^ρ` of X or a multiple of m. ∎

**Decision and screens.** This does not claim that a particular Gaps extraction algorithm must select these factors. It rules out a payment implication from the listed properties of the harvest, even when **all** factors of X are covered and the class −1 is generated. The large prime can recur on the long scale but is private in every short block; small primes can recur often without contributing any extra digit to X. The usual first payment problem survives for different alignments not retaining m. Same F1–4 as §6: the prescribed construction requires negative primes at a prime input, not a square or a composite, and asserts only misses at selected numerator-4 slots, not hits on either restricted zero line or for 8. B1–6: no mixing of prime inputs, every letter paid from X itself, a genuine subgroup statement and a separate bounded-product exclusion. No claimed disproof of ES.
