# SQUARE — what has to be released in a static projection

## §0

Result: Retaining a large complementary divisor in **any** in-range p-free slot forces a simple static class except on (1); at static payments the entire polylog-smooth divisor alphabet of the first shift has at most (7) choices, and even with no planted alphabet RECUR's three-prime template fails on most inputs.

Label: PROVED §1 relative only to the elementary divisor bound (the finite guard is elementary); §§2–4 additionally relative to PNT in fixed progressions, Mertens, Brun–Titchmarsh (BT) and Shiu's theorem on nonnegative multiplicative functions in progressions (only `τ(n²)` on a full dyad, modulus at most its length to exponent .02).

Scope: At prescribed primes for the finite test; the exceptional-set upper bound tests a method, **not** a prescribed-prime ES supply. No priority claim.

Review: none.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** At prime `p≡1 (8)`, fix `s≡3 (4)`, `0<s<p`, `C=(s+1)/4`. Put `a` equal to the least positive representative of `−p/4 mod s`; a positive `a′≡a mod s` with `a′|C²` pays the slot `pC` (face S). Indeed `w=pC/a′` satisfies `w≡−1 mod s`, and its reduced numerator times denominator divides `pC`. The other denominators are `pC(1+w)/s,pC(1+1/w)/s`. At a prime `q` with `q⁴|C` this pays a repeated q as in [RECUR](../z135/RECUR.md) §0: orient w or its reciprocal with `l=ν_q(w)≥0`; reserve `q²/w` and two copies of q cost `2+|2−l|≤ν_q(C)` there, unchanged valuations elsewhere. No requirement of a restricted type of the other denominators. Conversely a payment at `pC` gives such an `a′`: the reduced ratio `u/v` of the other denominators satisfies `uv|pC`, `s|u+v` by clearing. Without p, `u+v≤C+1<s`, so orient with p upstairs and write it as `pC/a′`; then `a′|C²`.

Screens: F1, a static hit requires `(p/s)=−1` by Jacobi reciprocity (`(r/s)=1` for every prime `r|C`, also at 2); impossible at unit squares. No assertion for scaled solutions. F2, the budget `4C=s+1` is used exactly; no divisibility by 8 inferred, including at 241 and 131. F3, the indivisible p-letter and coprimalities use primality, with no inference at 4545. F4, no universal single line, type or field at 409, 2521 or 3361. Bounds over primes below are upper bounds for the reach of a construction, never a proof of supply at one p.

## 1. Keeping the large cofactor at X

Use `X<p≤2X`, `1≤T,W≤2X`, `TW<X`, `K≥1` fixed. Take **any**

    p+V=S m,       0<V≤W even,       1≤S≤T.

A payment is an ordinary positive solution containing a slot `p/4<x≤Kp`, `p∤x`, `m|x`. Then off a set of

    ≪_K X^o(1) (T²W + T^(7/2) W² / √X + T⁴W³ / X)                  (1)

primes, **all** such payments are Type II and the set of possible x is exactly

    x=(S′+1)(p+V)/(4S′),         S′|S,       S′≡−1 mod 4V.           (2)

In particular (1) saves a power at `T=W=X^(3/11−ε)`, or `T=X^(3/7−ε), W=X^o(1)`, with fixed sufficiently small `ε>0`. Compare [OPPOSITE](../z134/OPPOSITE.md) §§1–2: its pointwise subpower-V cofactor theorem has `T≤p^(1/5−ε)` and an inverse also for unpaying lifts; the wider statement here concerns **payments only and allows exceptions**. At a prescribed prime the same necessity below holds for each x under the guard `m>20 V² H⁴` in normalized notation, or one must check the explicit residual alternatives. This is not a conclusion for other slots merely sharing factors with m.

**Proof.** Sufficiency of (2) is elementary. Write `S′=4G V−1`, `m′=(p+V)/S′`. Then `x=G V m′`, `4x−p=V+m′`, so the other slots `pG V,pG m′` pay. Here `S′≥7`, `V<p`, `m′<p`, `V G<p` and `x<p` (or check directly in (2)).

For necessity put `H=x/m≤KS`, `n=4H−S`, `k=4x−p=n m+V`. Both m and S are odd and `m>V`, so `n≥1`. Divide n,S,H by `gcd(n,S)=gcd(H,S)` and multiply m by that gcd; from now on use the normalized letters. Thus `S=4H−n`, `(n,S)=1`, `H≤KT`, `m>X/T`. The new S is the prospective S′. As in §0 a reduced ratio at the remaining two slots has product dividing `px` and sum divisible by k. There are exactly the following two tests according as p is unused or used, since `(k,px)=1`:

* II: `x=A U B`, `U≤B`, `U+B=j k`;
* I: `x=G d v`, `(d,v)=1`, `p d+v=i k`.

The factors, quotients i,j are positive integers. In II, `B≥j k/2` gives `A U j n≤2H` and

    m(H−A U j n)=A U(j V−U).                                    (3)

A nonzero left side determines m given H,V and the factorization of `A U j n≤2H`, costing `≪_K T² W X^o(1)` primes. It requires `m≤2HV+4H²`. Otherwise `U=j V`, `B=j n m`, with `(U,B)=1` by reduction. Hence `j=1`; also `n|H` and `n|S` so `n=1`, `V|H`, as in (2).

In I define the **signed** integer `j=S d−n i`. We have

    j k=4VH d−n v.                                               (4)

If `j=0`, then `n|d` since `(S,n)=1`, and `d|n` since `(d,v)=1`. Thus `d=n`, `v=4VH`, `m=4nG V`, impossible by parity. If `j=−u<0`, multiplying (4) by `Gd` gives

    n m(H−G d u)=G d V(4H d+u).

Thus `G d u<H`. Fix H,V and a factorization of an integer `<H` as `G d u`, then take n among the divisors of the right side, recovering m,S,p. This costs `≪_K T² W X^o(1)` primes, and requires `m≤V(4H³+H)`.

Finally let `j>0`. Multiplying (4) by `Gv` gives

    r=4VH²−nGvj>0,     m r=Gv(nv+Vj),     r d=H(nv+Vj).

In particular

    r | VH(4H²+G j²),         1≤r≤(16 V² H⁴/(G j²) + 4 V² H²)/(n m).    (5)

The divisibility follows on multiplying `rd` by `G j` and using `nGvj=4VH²−r`; the inequality uses this last product bound twice. This finishes the finite guard. For fixed H,V split at `Z=W T^(5/2)/√X`. If `G j²≤Z`, choose this integer and its factorization, then r by (5); the factorization of `4VH²−r` gives n,v and hence m,S,p. The count is `≪_K Z X^o(1)` (zero if `Z<1`). If `G j²>Z`, the upper bound in (5) gives

    r ≪_K W² T⁵/(XZ) + W² T³/X = Z + W² T³/X.

Choose r, then factor `4VH²−r=nGvj`, again recovering p. All integers being factored are polynomially bounded in X. Summing over `≪_K TW` choices of H,V proves (1). ∎

For [RECUR](../z135/RECUR.md) (2)–(3) take `V=4q²E`, `S=s`, `H=(s+E)/4`. Here `n=E`, `(s,E)=1`, so nothing normalizes away. At that projected X even **unrestricted** payment therefore requires `E=1` and `4q²|H` off (1); the latter is automatic at `E=1` with RECUR's `16q^b|s+1`. At other multiples of m, (2) implies payment on S at `S′` with first representative `V/4`: `4V|S′+1` is even stronger than funding its square-root kernel. These deductions only use the displayed arithmetic and sizes, not RECUR's analytic supply.

## 2. A static sparsity bound including every wrap

Let `L=log X, w=log L`. Keep the static notation of §0. At **any** paid s write

    N=p+4a=s m,      1≤a<s,       s<p.                              (6)

Thus `m≤6X/s+O(1)`. It is **not** necessary that a itself pays. In particular at a [RECUR](../z135/RECUR.md) projection `s=t/d`, `tM=p+4a`, the *entire* t divides N, whether or not d is small. One can even redistribute the two sides arbitrarily, choosing a new divisor of N as the candidate static label, provided a stays the first representative there. Replacing the first representative changes the charged integer.

For fixed `ε>0`, `K₀>0`, write `y=L^K₀` and `b_y` for the part of b supported on primes `≤y` (with multiplicity). At almost every prime `p∈(X,2X]`, **simultaneously** for all (6),

    τ(N)≤ L^((3/5)(1+2^(8/3))+ε),       log₂ τ(N_y)≤(3+ε) w/log w.    (7)

Here **log₂ denotes base two**. These upper cutoffs, not claimed sharp, apply also to any list of *distinct* divisors of any factor of N, charging the second bound if the divisors are y-smooth. Even for a freely chosen new N, a previously prepared y-smooth alphabet P can retain at most `τ(gcd(P,N))≤2^((3+ε)w/log w)` usable divisors; for squarefree P at most `(3+ε)w/log w` of its primes, hence product at most `exp((3+ε)K₀w²/log w)`. In particular one cannot keep the many primes in RECUR §§1,4, even by moving them from s to m. If `ω(N)≥c L/w`, `0<c<1` fixed, the exceptional prime count is even `≤X^(1−c+o(1))`: among integers `N≤10X` the count with this many prime factors is `≤X^(1−c+o(1))` by summing over unordered subsets (Mertens, Stirling); per N one can choose `s|N`, then one of `≤τ(C²)` target residues, each with a unique a, all at cost `X^o(1)`. Compare [SCARCITY](../z128/SCARCITY.md) §§1–2 and [CUBE](../z128/CUBE.md) §6; N need not be a denominator or a single label. The upper bounds apply inside each hard class too; for instance a fixed positive proportion of primes `1 mod 840` are already soluble by the `p≡−3 mod 44` example of SCARCITY §2.

**Proof.** Group s,m on dyads `s≍S,m≍M`, `SM≍X`. Each s gives `≤τ(C²)` possible a via `a′|C²`, and then `p=s m−4a`. If the count is nonempty, `gcd(s m,4a)=1` since `a<s<p`. With any fixed `λ>1`, we claim

    ∑ τ(N)^λ ≪ X L^(2·2^λ+o(1)),                                  (8)

summing over paid pairs (p,s). Indeed on a dyad

    ∑_s τ(s)^λ τ(C²)        ≪ S log(2S)^(2^λ+1+o(1)),
    ∑_{m: sm−4a prime >X} τ(m)^λ ≪ M log(2M)^(2^λ−2+o(1)) L^o(1).

For the second bound the fixed s,a are admissible as above. Sum their product over `O(L)` boxes and use submultiplicativity. Taking `λ=5/3` in (8) and Markov gives the first assertion.

Here and in §4 is an elementary truncation justification. In a dyad of large scale D set `v=log log D`, `z=D^(log v/(A v))`. For any fixed `θ>0,B>0`, with A sufficiently large, all but `O(D/log^B D)` integers `b≪D` have `b_z≤D^θ`: sum multiples of z-smooth numbers above that cutoff, using Rankin exponent `(log v)/(2 log z)`. Its Euler product is `exp(O(v))`, since for that exponent σ,

    ∑_{r≤z prime} (r^σ−1)/r ≤ σ√v ∑_{r≤z prime} (log r)/r = o(v).

The large-prime part has `O(v/log v)` factors with multiplicity and costs `log(D)^o(1)` in any fixed divisor moment. Exceptional terms are negligible by Cauchy and elementary fixed divisor moments (`∑_{b≪D} τ(b)^j≪D log(2D)^O_j(1)` by summing the divisors in `τ^j=1∗g`, `g≥0`, and Euler products). For each remaining weight f among `τ(b)^λ, τ(b²), τ(b)`, use `f(b_z)=∑_{d|b_z}g_f(d)` with `g_f` multiplicative and `g_f(r^i)=f(r^i)−f(r^(i−1))` at prime powers; its harmonic sum to D is `≪log(2D)^(f(r)−1)` with `f(r)` constant at primes, by Mertens. Use `θ=.1` above. In the first sum take divisors of s and C: they are coprime, giving `O(S/(d₁ d₂))` candidates. In the second, imposing `d|m`, apply BT to `p≡−4a mod sd`, `p≪sM`; the cost is `≪M w/(d log(2M))` since `d≤M^.1` and `sd/φ(sd)≪w`. Bounded scales use trivial constants. This proves (8).

## 3. Cost of the small primes alone

Here the growing moment is `λ=(1−ρ) log w/log 2`, `0<ρ<1` fixed. For every fixed `a₀>1` sufficiently close to 1 (so `(1−ρ)a₀<1`),

    ∑_{P⁺(d)≤y} τ(d)^(a₀ λ)/d ≤ L^o(1).                            (9)

Indeed put `Z=2^(a₀ λ)`. At primes `r>2Z` the local factor is `1+O(Z/r)` by `i+1≤2^i` for the ith power. At smaller primes its logarithm is `O(λ log(2λ))` by bounding the series with `r=2` (split at `⌈λ²⌉`, beyond which `(i+1)^(a₀ λ)≤2^(i/2)`). Mertens and `Z≤w^(1−c)` for some fixed c give (9).

First omit terms with `s_y` or `m_y` above `D₀=exp(w⁴)`. They affect `O(X/L^B)` primes for every fixed B: on each dyad the proportion of multiples of such smooth numbers is `≪exp(−w⁴/log y+O(log w))` by Rankin at `1/log y` and Mertens; Cauchy absorbs `τ(C²)`, with O(L) dyads. On the remaining set,

    ∑ τ(N_y)^λ ≪ X L^(2+o(1)).                                     (10)

In fact if `S≥D₀^100` upper-bound the s weight by summing over the actual `d=s_y≤D₀`. For odd d, `4C≡1 mod d`; Shiu on `τ(C²)` gives `≪ S L²/φ(d)` per d, before multiplying by `τ(d)^λ`. Thus `≪S L^(2+o(1))` by (9). For smaller S Hölder with exponents `a₀,a₀/(a₀−1)` gives `≪ S L^o(1)`: use (9) summing multiples of d for the first factor, and `log(2S)^O_ρ(1)=L^o(1)` for the `τ(C²)` moments. Likewise for `M≥D₀^100` sum over `d=m_y≤D₀`, using BT as in §2 and (9) for `≪ M L^o(1)/log(2M)`; smaller M cost `≪M L^o(1)` without BT. There are only `O(w⁴)` small M dyads and the reciprocal logs on the others sum to `O(w)`. This proves (10). Choose ρ with `(1−ρ)(3+ε)>3` to get (7) by Markov and PNT.

## 4. Why just shrinking P in the three-prime family is insufficient

Fix `η>0`. For `T=X^δ` with `0<δ<1` fixed, allow all

    t=P r₁ r₂ r₃ ≍ T,    r_i prime ≍ U=(T/P)^(1/3) ≥ X^η,
    P⁺(P)≤y,   d|P,    s=t/d,     N=p+4a=t M,     0<a<s.             (11)

The scales may use fixed multiplicative constants. Permit `P=d=1`, all signs, **no** restrictions on the factorization of a, and any static payment at s, even by another representative. At most `X L^(−2+o(1))` primes admit any such payment. This includes the actual three-prime choice in the proof of RECUR at a fixed δ (when using its first representative, including for the definition of N in a wrap). It is not a claim about all t satisfying only the conclusions of RECUR.

Even when T can vary through **all dyads** `X^η≤T≤X^(1−η)`, the same exclusion holds if `a≤s X^(−η)` and `a=u² e` with all primes of e above `X^η`. One can decrease η throughout to accommodate different fixed positive exponents, take any u, and include `e=1`.

**Proof.** At fixed T, for each P,d and prime triple there are `≤τ(C²)` possibilities for a as before. Each uses `M≍X/T`, hence costs `≪(X/T)L^(−1+o(1))` primes by BT modulo t (if the class is not a unit then no p can occur). We show the sum of weights over the triples is

    ≪ U³ L^(−3+2+o(1))                                             (12)

apart from a global negligible set. Apply the §2 truncation to C with `θ<η/2` on each dyad `s≍S`, using D=S. The exceptional C affect `O(X/L^B)` primes for any prescribed B after increasing A: `log S≍L`, the number of exceptions is `≪S/L^(2B+20)`, and Cauchy with the second moment of `τ(C²)` (`≪S L^8` by the Euler product) and `O(X/S)` integers per class suffices. For the remaining weights use the divisor expansion with `b|C`, `b≤X^θ` up to a constant. For fixed `r₁,r₂`, `b|C` fixes a unit class of `r₃ mod b` if possible, since `4C=(P/d) r₁ r₂ r₃+1`; BT gives `≪ U/(φ(b)L)`. The other primes each cost `O(U/L)`. Summing the expansion as in §2 gives (12). Now `U³=T/P` and `∑_{P⁺(P)≤y} τ(P)/P≪(log y)²=L^o(1)`, so the first bound follows.

For varying T, nonfirst payments with **no** first payment and `a≤s X^(−η)` cost `≪X^(1−η)L^O(1)` primes altogether. Here is the count in [RECUR](../z135/RECUR.md) §3: write `a′=a+js=G l²`, G squarefree, `C=G l v`, `j>0`. Then `a−j=G l(l−4jv)` and `j<s`. A negative right side would imply `a′≤(a−j)²<j²<js`, and zero gives `a′=4aC` so already `a|C²`. Otherwise `h=l−4jv>0`, and `a=G h²+j(4Ghv+1)` fixes s via `l=h+4jv` and `C=G l v`. On `s≍S` there are `≪S X^(−η) L³` choices by `G h j v≪S X^(−η)` and the elementary divisor sum (zero choices when the product cannot fit). Each costs `O(X/S)` primes. For a first payment `a|C²`, `u|C` and `e|C²`, so the number of possible a is only `O_η(τ(C))`: there are boundedly many large-prime occurrences in `C²`. Using `τ(C)` in (12) replaces the 2 by 1, paying for the O(L) dyads and proving the second claim. ∎
