# JUNCTION — a lower bound on the global smaller overspend

## §0

Result: For `p≡1 (4)` prime, `4|m`, `p=a m+b` with `a,b>0`, the minimum s across **all** doubled Y words exists and satisfies `p ≪ (a b s)^40`. At every such large prescribed p, one can take `m ≍ p^(159/160)` and the global minimum is `≫ p^(1/80)`.

Label: PROVED elementary, Dirichlet for nonemptiness via the [PORCH](PORCH.md) recurrence. No priority claim.

Scope: No restrictions on positive R and reduced U,V beyond the divisibilities below. A barrier to a numerator-uniform implication from actual doubled words to even one-sided funding, **not** to a four-specific proof. Not a lower bound above 1 at numerator four, and not a solution of ES.

Review: Independent cross-lab [Opus 5.5](../../data/z136/xreview/REVIEW_JUNCTION_OPUS.md), `a5eab4190` on `5be3f9a26`, ACCEPT-WITH-FIXES. Hand review of §§0–3 including the asymptotic argument and corollary; symbolic replay of 19 identities; independent checks of 5,014 words in both orientations for the report’s 13 primes, `4|m<4p`, `p∤m`, `N<4000`, plus 72 recurrence chains, both eight-controls and the finite odd-square screen (report §2). No numerical test of the asymptotic estimate, audit of CONE/PORCH/CUBE beyond the rederived parts, F3–4 replay or priority check. Domain, wording and pointer fixes not separately reviewed.

Triage: BARRIER-SCOPED. STATUS delta: none.

**Actual exit.** Fix p as above and a positive multiple m of four coprime to p. On Y use `R>0`, `mN=pR+1`. A positive reduced ratio `w=U/V` must satisfy `R|U+V`, `UV|N²`. Its two overspends are `U/(U,N)` and `V/(V,N)`. Minimize the **smaller** of these over all words, with no upper bound on R. Minimum 1 gives a one-sided word, not necessarily a payment. For payment both must be 1: the three integral arguments are then `pN, N(1+w)/R, N(1+1/w)/R`, giving `m/p`. The point of the bound is that even the one-sided target cannot follow from a recurrence or divisor-ordering argument that works unchanged for this whole class, even with `m/p→0`.

## 1. Two projections at one prime

The algebra of §1 works for **any odd prime `p∤m`**, still with `4|m`; §§2–3 require `p≡1 (4)`. Here are the exact price and the two cubic branches (the `mF+1` branch communicated by the director). For an orientation put `G=N²w`. Then

    G|N⁴,    Rq=1+m²G,    X=(p+q)/m,    N=RX−mG.

Thus `G|X⁴` and the oriented overspend is `G/(G,N³)=G/(G,X³)`. Indeed the valuation of G is `2v_l(N)+v_l(w)`, and `(R,G)=1` gives `(X,G)=(N,G)`; also `q≡−p mod m`. Conversely every `q>0`, `X=(p+q)/m` integral, `G|X⁴` with `q|1+m²G` gives precisely such a word at `R=(1+m²G)/q`: the same identity recovers N and the gcd. There is **no** `q<p` restriction. In particular with `s|X, g|(X/s)³` one can try `G=s⁴g`; this gives price dividing s, and every G has this representation at its exact price, prime by prime. At price 1, payment further requires `N|G`.

Equivalently, at price 1 take `F=N/w`. Now `F|N³` and `RB=1+m F`, `x=(p+B)/m`, `N=Rx−F`. This is again reversible: take `F|x³` with `B|1+m F`, then `F|N³` and `w=N/F` works. Payment here is exactly `F|x²` since `(N,F)=(x,F)`. The two projections need not use the same direct label. For the closure of the single-hit exchanges at four with `p≡1 (4)` see [z136 CUBE](CUBE.md) §§1–2, `1746c2ec6`.

**A limit on switching.** Suppose one q gives both cubic hits `F,G|X³` and `p∤q` (equivalently `p∤X`). If `F∤X²`, the reduced numerator times denominator does not divide `pX` for any Laurent monomial with integer exponents of the form

    p^j X^(−j) F^i G^k,        j=i+2k ∈ {0,±1},     i+k odd.

These are the combinations using `p≡mX`, `m F≡m²G≡−1 mod q` with formal cancellation of the m powers and one p-letter at most. At a prime `l|X`, necessarily different from p, with exponents `A=v_l(F)>2v_l(X)=2d`, `B=v_l(G)≤3d`, the exponent is `j(A−d)+k(B−2A)`. For `j=0`, k is odd and `2A−B>d`. Up to inversion the other case is `j=1`, k even. For `k≤0` the exponent exceeds d, and for `k≥2` it is at most `2B−3A−d<−d`. Thus the reduced numerator times denominator does not divide `pX`. Other residue relations are not excluded. Even simultaneous hits occur at both eight-controls: `(p,q,X,F,G)=(131,5,17,17³,1),(241,7,31,31³,31³)` with `m=8`. The first, `131≡3 (4)`, is outside the domain of §§2–3.

## 2. Nonemptiness and the common equations

For completeness the part of PORCH needed here works for every such m. Choose a prime `q≡−p² mod m` negative at p by CRT and Dirichlet. Then `q≡3 (4)`, and `q|p^i+1` for arbitrarily large odd i by reciprocity and Euler. Put `K=(p^i+1)/q`, `J=(p²+q)/m`. Starting at `(A,B,x,y,k)=(1,K,1,1,i)` maintain

    A x²+p² B y²+p^k=m K J x y,    {A,B}={1,K},   p∤xy.

For `k≥3` put `z=(mBJy−x)/p²=(B y²+p^(k−2))/(Ax)` and replace the tuple by `(B,A,y,z,k−2)`. The equality proves integrality since `p∤Ax`, positivity and `p∤z`; substitution gives the next equation. At `k=1` put `z=(mBJy−x)/p=(pB y²+1)/(Ax)` instead. Then `m K J z y=1+p(Az²+By²)`. Thus `R=Az²+By²`, `N=KJzy`, `w=Az²/(By²)` give a doubled word: the two terms divide `N²` and are coprime since `(N,R)=1`. No finite search assumption is needed to take a minimum.

For any word orient with smaller overspend s and write

    U=e s²,   V=f r²,   N=D e f r s,   R t=f r²+e s²,   s≤r,
    (es,fr)=(rs,D)=(t,efrs)=1.                                      (1)

Indeed `r=V/(V,N)` and comparison of exponents gives (1). In particular `R≡3 (4)` and `p∤Rt`: each odd prime l of N satisfies `(l/R)=(−R/l)=(p/l)=(l/p)` by reciprocity; if `2|N`, `R≡−1/p mod 8` gives the same equality for 2. Thus `(ef/p)=(ef/R)=−1`, whereas `p|Rt` would imply the opposite sign.

The elimination of [CONE](CONE.md) §6, with m in place of four, is

    u=m D e s t−p r=(p e s²+t)/(f r),      T=D f t u,
    C=m T−p²s,          C e s=p t+f u²,          C r=p s u+m D t².     (2)

These follow by multiplying (1) by p and substituting. In particular u and C are positive integers prime to p. Two different eliminations in `C e s` give

    C | p³s+m D f²u³,             C | p³s²+m²D² f t³.                (3)

Multiply first by `m D f u`, or by `m² D² f t²` and cancel p in the congruence, using `mT≡p²s`.

## 3. Short remainder obstruction

**Theorem.** For positive integers a,b with `p=a m+b`, put `H=a b s`. Every (1) satisfies `p ≪ H^40` with an absolute constant. The ordering `s≤r` is not needed in the proof, so the estimate applies to either overspend.

**Proof.** We may assume `p` larger than a sufficiently large absolute constant times `H^40`; all bounds below are absolute. Thus `m≍p/a`. First remove two edges as in CONE, now using the short remainder to obtain contradictions.

* If `m I≤2p s`, `I=D f r t`, then `I≪H` and `e s(m I−p s)=p f r²+t`. The positive bracket has `I>a s`, hence is `≫p/a` by `a(mI−ps)=p(I−as)−bI`. Thus `e s≪H³`. But `p[e s(I−a s)−a f r²]=b e s I+a t` is positive and `≪H⁵`.
* If `m J≤2p`, `J=D e f s u`, then `J≪H` and `r(m J−p)=m D p e² s³+u` by (2). The positive bracket `q=m J−p` has `J>a` and `q≫p/a`. Multiplying by `f u` gives `q|p² e s²+f u²`. Since `p(J−a)≡bJ mod q`, q divides the positive `b²J² e s²+f u²(J−a)²≪H⁷`.

Otherwise the same two identities imply `m D e s t<3p r`, `f r u<3p e s²`: use the lower bounds half of `m I,m J` for the brackets, and absorb `t/(fr)` and `u/(mD e s)` respectively using `m D e f r s>6`. Multiplying gives

    p² s<m T<9p²s,       T≪p H.                                      (4)

Now set

    L=T−a(p+b)s,      W=L+a b s,      a C=p L−b W.

Here L is a positive integer because `C=m L−b²s>0`. Thus `W≤2H L`, `C≍p L/a`. By (2),(4),

    e s L ≪ a(t+f u²/p) ≪ a(t+H u/(D t)).                            (5)

The decisive two integer gaps are

    j=D e s t−a r,        p j=b D e s t+a u,
    h=e s L−a t,          p h=a f u²+b e s W.                         (6)

Both are strictly positive. Substituting (2) and `T=a p s+W` gives

    j f u=h+a b e s²,                  D h t=a² s u+j W.              (7)

For example `j f u=e s T−a(p e s²+t)`; multiply `p h` by `D t` for the second. In particular

    e s(D f h j L−a⁴ b s²)=D f h² j+a³ s h+a f j² W                 (8)

by substituting `a t=e s L−h` into (7) and eliminating u. These gaps use `p=a m+b` with **positive** b; neither a zero gap nor an approximate recurrence would suffice.

By (5),(6),

    p j ≪ H D t²/L + H² u,         p h ≪ H f u² + H² t.              (9)

Fix a sufficiently small absolute `c>0`. If `u,t<c p/H²`, absorb the last terms using `j,h≥1`. Multiplying and applying (4) gives `D f j h L≪H⁴`. Now (8) has positive integral bracket, so `e s≪H^10` (use `W≤2HL`). Then `t≤e s L`, and (9) gives `p≪H D L(e s)²≪H^25`.

**Large u.** Suppose `u≥c p/H²`, so `D f t≪H³`. By (5) or its first inequality and `f u≤T`, `e s L≪p H³`, so `W≪p H⁴/e`. Also `p|b N+a` by (1), and `a r<D e s t` by (6). Hence `p≤b N+a≪H^9 e²`, forcing `a W<p/2`. The definition of T and the first line of (6) give

    p(D f t j−a² s)=b D² e f s t²+a W.

The bracket is a positive integer, so `p≪H⁷ e`. Thus `L≪H^10`, `W≪H^11`. But `p L≡b W`, `m L≡s b² mod C`. The second test of (3) after multiplication by `L³` now gives

    C | b³ W³ s² + s² b⁴ D² f t³ L.

The right side is positive and `≪H^36`; `C≫p/H` gives the contradiction.

**Large t.** Suppose `t≥c p/H²`, so `D f u≪H³`, `h≪H³` by (9) and `e s L≪p H²` by (5). Two ways of using (7) give

    (D f h u−a² b s)t = a²s f u²+a²b²e s³+h(L+2a b s),
    (D h e s−a j)L    = D h²+a³ s u+a² j s b.

Indeed multiply the second of (7) by `f u` and use the first, or multiply by a and substitute for `a t`. The first display implies `t≪H⁸+H³ e+H⁴ L`. Thus either `L≫p/H⁶` or `e≫p/H⁵`. In the former case `e≪H⁸`, hence `j≪H^10` by (7), but the second display forces `L≪H^12`. In the latter case `L≪H⁷, W≪H⁸`; the first test of (3) now gives

    C | b³ W³ s + s b² D f² u³ L².

The right side is positive and `≪H^27`, again impossible. This exhausts (9). ∎

For the stated pointwise example choose `a=⌈p^(1/160)⌉` and `m=4⌊(p−1)/(4a)⌋`. Then `1≤b≤4a`, so every word has `s≫p^(1/40)/a²≫p^(1/80)`. The argument does not appeal to a prior absence of three-unit representations. This choice approaches `1/a` from below; the obstruction concerns a relaxation, not the difficulty of ruling out ordinary triples near such a rational.

**Screens and gap.** F1: the negative sign in §2 is impossible at odd squares, by the same reciprocity at the primes of N (retain the square as one input). F2: the supply and obstruction allow other multiples of four, not an assertion that eight pays at 131 or 241. F3–4: prime input only; no composite conclusion at 4545, and no ★ or restricted-family prediction at 409, 2521 or 3361. No distance-from-squares restriction. For `m=4` the estimate is vacuous: at least one of a,b must be large. One would still need a mechanism at small m producing a cubic hit (§1), and then the extra divisibility for payment or another exit. No such input is forced here.
