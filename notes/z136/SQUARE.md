# SQUARE — what has to be released in a static projection

## §0

Result: (a) §§1–4: retaining a large complementary divisor in an in-range p-free slot forces (2) except on (1), the first shift at static payments obeys (7) off a sparse set of primes, and even without a planted alphabet RECUR's three-prime template fails on most inputs; (b) §§5–6: an alphabet smaller than RECUR §§1,4's (`τ(P)=2^J=L^o(1)`, just below the almost-all bound (7)) covers all odd moduli through Y even after any `≤c_ε J` deletions, and any prescribed `h≤T^γ` coprime to `P Q U₀` can be imposed as `h²∥E`, `h∥C` on `≥T^(1−2α)` fresh rows.

Label: PROVED §1 relative only to the elementary divisor bound (the finite guard is elementary); §§2–4 additionally relative to PNT in fixed progressions, Mertens, Brun–Titchmarsh (BT) and Shiu's theorem on nonnegative multiplicative functions in progressions (`τ(n²)` on a full dyad, modulus at most its length to exponent .02). **Only §1.1**, improving (1) to `TW X^o(1)`, is CONDITIONAL on [HU](../z108/HU.md) §4 Extension S for k=3,6 (there conditional on Hu Thm 2.1, rational-point truncated Vojta, and Hu's unrefereed deduction of Thm 2.2; no reliance on a formalization match). §5 combinatorics PROVED elementary; prime implementation and §6 PROVED relative to Lean-checked Dirichlet GRH and its classical character prime estimate (external checks reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction not formalized), also §6 relative to Mertens, reciprocity, the elementary divisor bound, van der Corput differencing, the second derivative test and Erdős–Turán. The repeated-root convention is from [ALLOY](../z135/ALLOY.md) §1; §6 proves its supply independently of [RECUR](../z135/RECUR.md) §2, whose review was still owed at the cited z135 version.

Scope: §§1–4: a pointwise finite test and exceptional-set upper bounds on a method. §§5–6: rows (14)–(15) only at each sufficiently large prescribed prime `p≡1 (8)`, asymptotic in `log log p`, relative to the stated GRH input. One may re-prescribe an eligible divisor of an observed D, but no state carries over and the remaining large-prime part of E and new D are uncontrolled. No iteration, ES supply or priority claim.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_SQUARE_OPUS.md) `29a38324c` on `8d0be388c`: older §§0–4 by hand, bounded replays including 280,175 slot tests. [B](../../data/z136/xreview/REVIEW_SQUARE_OPUSB.md) `2746217f7` on `7a1dec541`: A-fix ledger, §0 changes, strengthened §1 and §1.1 relative to Extension S as stated, §6 exit algebra by hand; §5 and §6 supply at sketch level, 225,563 slot tests and 1,994 §6 rows. [C](../../data/z136/xreview/REVIEW_SQUARE_OPUSC.md) `8345e8058` on `7a1dec541`: §§5–6 and corresponding §0 lines by hand, §1 identities through (5) with bound; 308 toy rows without the short window, 600 valuation lifts and a small-J sanity check. Not independent proofs of imported results, the repeated-root semantics or numerical tests of asymptotic supply. Subsequent fixes not separately audited.

Triage: BARRIER-SCOPED §§1–4; NULL §§5–6.

STATUS delta: none.

**Actual exit.** At prime `p≡1 (8)`, fix `s≡3 (4)`, `0<s<p`, `C=(s+1)/4`. Put `a` equal to the least positive representative of `−p/4 mod s`; a positive `a′≡a mod s` with `a′|C²` pays the slot `pC` (face S). Indeed `w=pC/a′` satisfies `w≡−1 mod s`, and its reduced numerator times denominator divides `pC`. The other denominators are `pC(1+w)/s,pC(1+1/w)/s`. At a prime `q` with `q⁴|C` this pays a repeated q as in [RECUR](../z135/RECUR.md) §0 and [ALLOY](../z135/ALLOY.md) §1: orient w or its reciprocal with `l=ν_q(w)≥0`; the two roots q both square to `−J mod s` for `J=q²/w`, and output `q·q/J=w`. The product of their costs and the reduced numerator and denominator of J divides `pC`, since the valuation at q is `2+|2−l|≤ν_q(C)` and all others are unchanged. No requirement of a restricted type of the other denominators. Conversely a payment at `pC` gives such an `a′`: the reduced ratio `u/v` of the other denominators satisfies `uv|pC`, `s|u+v` by clearing. Without p, `u+v≤C+1<s`, so orient with p upstairs and write it as `pC/a′`; then `a′|C²`.

Screens: F1, a static hit requires `(p/s)=−1` by Jacobi reciprocity (`(r/s)=1` for every prime `r|C`, also at 2); impossible at unit squares. No assertion for scaled solutions. F2, the budget `4C=s+1` is used exactly; no divisibility by 8 inferred, including at 241 and 131. F3, the indivisible p-letter and coprimalities use primality, with no inference at 4545. F4, no universal single line, type or field at 409, 2521 or 3361. Bounds over primes below are upper bounds for the reach of a construction, never a proof of supply at one p.

## 1. Keeping the large cofactor in a p-free slot

Use `X<p≤2X`, `1≤T,W≤2X`, `TW<X`, `K≥1` fixed. Take **any**

    p+V=S m,       0<V≤W even,       1≤S≤T.

A payment is an ordinary positive solution containing a slot `p/4<x≤Kp`, `p∤x`, `m|x`. Then off a set of

    ≪_K X^o(1) (TW + T^(7/2) W^(3/2) / √X + T⁴W³ / X)              (1)

primes, **all** such payments are Type II and the set of possible x is exactly

    x=(S′+1)(p+V)/(4S′),         S′|S,       S′≡−1 mod 4V.           (2)

In particular (1) saves a power at `T=W=X^(2/7−ε)`, or `T=X^(3/7−ε), W=X^o(1)`, with fixed sufficiently small `ε>0`. Compare [OPPOSITE](../z134/OPPOSITE.md) §§1–2: its pointwise subpower-V cofactor theorem has `T≤p^(1/5−ε)` and an inverse also for unpaying lifts; the wider statement here concerns **payments only and allows exceptions**. At a prescribed prime the same necessity below holds for each x under the guard `m>20 V² H⁴` in normalized notation, or one must check the explicit residual alternatives. This is not a conclusion for other slots merely sharing factors with m.

**Proof.** Sufficiency of (2) is elementary. Write `S′=4G V−1`, `m′=(p+V)/S′`. Then `x=G V m′`, `4x−p=V+m′`, so the other slots `pG V,pG m′` pay. Here `S′≥7`, `V<p`, `m′<p`, `V G<p` and `x<p` (or check directly in (2)).

For necessity put `H=x/m≤KS`, `n=4H−S`, `k=4x−p=n m+V`. Both m and S are odd and `m>V`, so `n≥1`. Divide n,S,H by `gcd(n,S)=gcd(H,S)` and multiply m by that gcd; from now on use the normalized letters. Thus `S=4H−n`, `(n,S)=1`, `H≤KT`, `m>X/T`. The new S is the prospective S′. As in §0 a reduced ratio at the remaining two slots has product dividing `px` and sum divisible by k. There are exactly the following two tests according as p is unused or used, since `(k,px)=1`:

* II: `x=A U B`, `U≤B`, `U+B=j k`;
* I: `x=G d v`, `(d,v)=1`, `p d+v=i k`.

The factors, quotients i,j are positive integers. In II, `B≥j k/2` gives `A U j n≤2H` and

    m(H−A U j n)=A U(j V−U).                                    (3)

A nonzero left side determines m given H,V and the factorization of `A U j n≤2H`, costing `≪_K T² W X^o(1)` primes. It requires `m≤2HV+4H²`, hence `X≪_K T²(W+T)≪T³W`, so this cost is absorbed in the middle term of (1). Otherwise `U=j V`, `B=j n m`, with `(U,B)=1` by reduction. Hence `j=1`; also `n|H` and `n|S` so `n=1`, `V|H`, as in (2).

In I put `R=(4Gd²+1)/k`, an integer since `i k=p d+v=v(4Gd²+1)−k d` and `(v,k)=1`. Thus `i=R v−d`. The integer `j=S d−n i=4H d−n R v` is **positive**, since `G d j=H(V R−1)` using `k=n m+V`, `G d v=H m`. We have

    j k=4VH d−n v.                                               (4)

Multiplying (4) by `Gv` gives

    r=4VH²−nGvj>0,     m r=Gv(nv+Vj),     r d=H(nv+Vj).

In particular

    r R=4H²+G j²,         1≤r≤(16 V² H⁴/(G j²) + 4 V² H²)/(n m).    (5)

The identity follows on multiplying `rd` by R and using `nRv=4Hd−j`, `H(VR−1)=Gdj`; the inequality uses `nGvj<4VH²` twice. This finishes the finite guard.

Split at `Z=W^(3/2) T^(5/2)/√X`. If `G j²≤Z`, choose H,G,j, then r by (5), **independently of V**. For `b=G j` there are `≤1+W gcd(4H²,b)/b` choices of V by `b|4VH²−r`; factoring this positive dividend gives n,v and hence m,S,p. This costs `≪_K T(Z+W)X^o(1)` inputs (zero if `Z<1`). Indeed the 1 costs `O_K(TZ)` before divisor factors. For the other term sum over `b≤Z`, allowing divisor-many splittings. With `B(l)=∏_{r|l prime}r^⌈ν_r(l)/2⌉`,

    ∑_{H≤KT} gcd(4H²,b)/b ≪_K T ∑_{l|b} l/(b B(l)),

by `l|4H² ⇒ B(l)|2H`. Sum over b using `∑_{l≤Z} 1/B(l)≪log²(2Z)` by writing `l=f u²` with f squarefree and `B(l)=f u`. This gives the stated cost.

If `G j²>Z`, the upper bound in (5) gives

    r ≪_K W² T⁵/(XZ) + W² T³/X = Z/W + W² T³/X.

Choose r, then factor `4VH²−r=nGvj`, again recovering p. All integers being factored are polynomially bounded in X. Summing over `≪_K TW` choices of H,V proves (1). ∎

For [RECUR](../z135/RECUR.md) (2)–(3) take `V=4q²E`, `S=s`, `H=(s+E)/4`. Here `n=E`, `(s,E)=1`, so nothing normalizes away. At the projected slot `x=mH` even **unrestricted** payment therefore requires `E=1` and `4q²|H` off (1); the latter is automatic at `E=1` with RECUR's `16q^b|s+1`. This necessity is **pointwise** for each sufficiently large p at RECUR's sizes with fixed `δ<1/7`, since `V,H≪p^δ`, `m≫p^(1−δ)` give the finite guard. At other multiples of m in this range, for `4|V` and `p≡1 (8)` as in RECUR, (2) implies static payment at `S′` with first representative `V/4`: `4V|S′+1` is even stronger than funding its square-root kernel. These deductions only use the displayed arithmetic and sizes, not RECUR's analytic supply.

### 1.1. Conditional full product range

Under Extension S in §0 replace (1) by `≪_K TW X^o(1)`. Thus **every** fixed power margin `TW≤X^(1−ε)` suffices for a power saving, including `T=W=X^(1/2−ε)`. As in [PRUNE](../z135/PRUNE.md) §2, S counts, at fixed denominator N (not necessarily reduced), **ordered** signed unit-fraction tuples, **repeated entries allowed**, summing to any nonzero integer numerator over N, with no vanishing nonempty subsum: `≪_{k,η}N^η` tuples for each fixed η>0. Fix the normalized H,V in the preceding proof.

In II,

    A n/(H V) = 1/(U j V) + 1/(B j V) − 1/(U B).

Cancellation requires U or B equal to `j V`, already (2) by the same argument as for (3), swapping U,B if necessary. Otherwise S at `N=H V` counts the triples; the pair products determine U,B,j, and factoring the numerator gives A,n, hence m,S,p (here S in the last list is the normalized integer).

In I put `u=n v`. Equation (4) and `x=mH=G d v` give

    G/(V H²) = 4/(u j) − 1/(V H d j) − 1/(H d u).

Count the 4 as **four identical terms**. The pair products recover the positive integers u,j,d, and factoring u gives n,v; G is the numerator. Any cancellation needs one or both of `u,Vj` to sum to `l V H d`, `1≤l≤3`. In the first singleton case `j(lG d²+1)=(4−l)H d`, in the second `u(lG d²+1)=(4−l)V H d`. Thus `lG d²+1` divides `(4−l)V H` in either case by coprimality with d, giving divisor-many choices for G,d and then both u,j. In the combined case `G u j=(4−l)V H²`, again divisor-many possibilities, d fixed by the sum. All nondegenerate cases are counted by S at `N=V H²`. Hence `X^o(1)` exceptional inputs per H,V, as claimed. ∎

## 2. A static sparsity bound including every wrap

Let `L=log X, w=log L`. Keep the static notation of §0. At **any** paid s write

    N=p+4a=s m,      1≤a<s,       s<p.                              (6)

Thus `m≤6X/s+O(1)`. It is **not** necessary that a itself pays. In particular at a [RECUR](../z135/RECUR.md) projection `s=t/d`, `tM=p+4a`, the *entire* t divides N, whether or not d is small. One can even redistribute the two sides arbitrarily, choosing a new divisor of N as the candidate static label, provided a stays the first representative there. Replacing the first representative changes the charged integer.

For fixed `ε>0`, `K₀>0`, write `y=L^K₀` and `b_y` for the part of b supported on primes `≤y` (with multiplicity). At almost every `p≡1 (8)` prime in `(X,2X]`, **simultaneously** for all (6),

    τ(N)≤ L^((3/5)(1+2^(8/3))+ε),       log₂ τ(N_y)≤(3+ε) w/log w.    (7)

Here **log₂ denotes base two**. These upper cutoffs, not claimed sharp, apply also to any list of *distinct* divisors of any factor of N, charging the second bound if the divisors are y-smooth. Even for a freely chosen new N **of form (6) at a paid s**, a previously prepared y-smooth alphabet P can retain at most `τ(gcd(P,N))≤2^((3+ε)w/log w)` usable divisors; for squarefree P at most `(3+ε)w/log w` of its primes, hence product at most `exp((3+ε)K₀w²/log w)`. In particular one cannot keep the many primes in RECUR §§1,4, even by moving them from s to m. If `ω(N)≥c L/w`, `0<c<1` fixed, the exceptional prime count is even `≤X^(1−c+o(1))`: among integers `N≤10X` the count with this many prime factors is `≤X^(1−c+o(1))` by summing over unordered subsets (Mertens, Stirling); per N one can choose `s|N`, then one of `≤τ(C²)` target residues, each with a unique a, all at cost `X^o(1)`. Compare [SCARCITY](../z128/SCARCITY.md) §§1–2 and [CUBE](../z128/CUBE.md) §6; N need not be a denominator or a single label. The upper bounds apply inside each hard class too; for instance a fixed positive proportion of primes `1 mod 840` are already soluble by the `p≡−3 mod 44` example of SCARCITY §2.

**Proof.** Group s,m on dyads `s≍S,m≍M`, `SM≍X`. Each s gives `≤τ(C²)` possible a via `a′|C²`, and then `p=s m−4a`. If the count is nonempty, `gcd(s m,4a)=1` since `a<s<p`. With any fixed `λ>1`, we claim

    ∑ τ(N)^λ ≪ X L^(2·2^λ+o(1)),                                  (8)

summing over paid pairs (p,s). Indeed on a dyad

    ∑_s τ(s)^λ τ(C²)        ≪ S log(2S)^(2^λ+1+o(1)),
    ∑_{m: sm−4a prime >X} τ(m)^λ ≪ M log(2M)^(2^λ−2+o(1)) L^o(1).

For the second bound the fixed s,a are admissible as above. Sum their product over `O(L)` boxes and use submultiplicativity. Taking `λ=5/3` in (8) and Markov gives the first assertion off `≪X L^(−1−5ε/3+o(1))` primes.

Here and in §4 is an elementary truncation justification. In a dyad of large scale D set `v=log log D`, `z=D^(log v/(A v))`. For any fixed `θ>0,B>0`, with A sufficiently large, all but `O(D/log^B D)` integers `b≪D` have `b_z≤D^θ`: sum multiples of z-smooth numbers above that cutoff, using Rankin exponent `(log v)/(2 log z)`. Its Euler product is `exp(O(v))`, since for that exponent σ,

    ∑_{r≤z prime} (r^σ−1)/r ≤ σ√v ∑_{r≤z prime} (log r)/r = o(v).

The large-prime part has `O(v/log v)` factors with multiplicity and costs `log(D)^o(1)` in any fixed divisor moment. Exceptional terms are negligible by Cauchy and elementary fixed divisor moments (`∑_{b≪D} τ(b)^j≪D log(2D)^O_j(1)` by summing the divisors in `τ^j=1∗g`, `g≥0`, and Euler products). For each remaining weight f among `τ(b)^λ, τ(b²), τ(b)`, use `f(b_z)=∑_{d|b_z}g_f(d)` with `g_f` multiplicative and `g_f(r^i)=f(r^i)−f(r^(i−1))` at prime powers; its harmonic sum to D is `≪log(2D)^(f(r)−1)` with `f(r)` constant at primes, by Mertens. Use `θ=.1` above. In the first sum take divisors of s and C: they are coprime, giving `O(S/(d₁ d₂))` candidates. In the second, imposing `d|m`, apply BT to `p≡−4a mod sd`, `p≪sM`; the cost is `≪M w/(d log(2M))` since `d≤M^.1` and `sd/φ(sd)≪w`. Bounded scales use trivial constants. This proves (8).

## 3. Cost of the small primes alone

Here the growing moment is `λ=(1−ρ) log w/log 2`, `0<ρ<1` fixed. For every fixed `a₀>1` sufficiently close to 1 (so `(1−ρ)a₀<1`),

    ∑_{P⁺(d)≤y} τ(d)^(a₀ λ)/d ≤ L^o(1).                            (9)

Indeed put `Z=2^(a₀ λ)`. At primes `r>2Z` the local factor is `1+O(Z/r)` by `i+1≤2^i` for the ith power. At smaller primes its logarithm is `O(λ log(2λ))` by bounding the series with `r=2` (split at `⌈λ²⌉`, beyond which `(i+1)^(a₀ λ)≤2^(i/2)`). Mertens and `Z≤w^(1−c)` for some fixed c give (9).

First omit terms with `s_y` or `m_y` above `D₀=exp(w⁴)`. They affect `O(X/L^B)` primes for every fixed B: on each dyad the proportion of multiples of such smooth numbers is `≪exp(−w⁴/log y+O(log w))` by Rankin at `1/log y` and Mertens; Cauchy absorbs `τ(C²)`, with O(L) dyads. On the remaining set,

    ∑ τ(N_y)^λ ≪ X L^(2+o(1)).                                     (10)

In fact if `S≥D₀^100` upper-bound the s weight by summing over the actual `d=s_y≤D₀`. For odd d, `4C≡1 mod d`; Shiu on `τ(C²)` gives `≪ S L²/φ(d)` per d, before multiplying by `τ(d)^λ`. Thus `≪S L^(2+o(1))` by (9). For smaller S Hölder with exponents `a₀,a₀/(a₀−1)` gives `≪ S L^o(1)`: use (9) summing multiples of d for the first factor, and `log(2S)^O_ρ(1)=L^o(1)` for the `τ(C²)` moments. Likewise for `M≥D₀^100` sum over `d=m_y≤D₀`, using BT as in §2 and (9) for `≪ M L^o(1)/log(2M)`; smaller M cost `≪M L^o(1)` without BT. There are only `O(w⁴)` small M dyads and the reciprocal logs on the others sum to `O(w)`. This proves (10). Choose ρ with `(1−ρ)(3+ε)>3` to get the second assertion of (7) by Markov off `≪X L^(2−(1−ρ)(3+ε)+o(1))` primes.

## 4. Why just shrinking P in the three-prime family is insufficient

Fix `η>0`. For `T=X^δ` with `0<δ<1` fixed, allow all

    t=P r₁ r₂ r₃ ≍ T,    r_i prime ≍ U=(T/P)^(1/3) ≥ X^η,
    P⁺(P)≤y,   d|P,    s=t/d,     N=p+4a=t M,     0<a<s.             (11)

The scales may use fixed multiplicative constants. Permit `P=d=1`, arbitrary quadratic symbols of P and the primes `r_i` at p, **no** restrictions on the factorization of a, and any static payment at s, even by another representative. At most `X L^(−2+o(1))` primes admit any such payment. This includes the actual three-prime choice in the proof of RECUR at a fixed δ (when using its first representative, including for the definition of N in a wrap). It is not a claim about all t satisfying only the conclusions of RECUR.

Even when T can vary through **all dyads** `X^η≤T≤X^(1−η)`, the same exclusion holds if `a≤s X^(−η)` and `a=u² e` with all primes of e above `X^η`. One can decrease η throughout to accommodate different fixed positive exponents, take any u, and include `e=1`.

**Proof.** At fixed T, for each P,d and prime triple there are `≤τ(C²)` possibilities for a as before. Each uses `M≍X/T`, hence costs `≪(X/T)L^(−1+o(1))` primes by BT modulo t (if the class is not a unit then no p can occur). We show the sum of weights over the triples is

    ≪ U³ L^(−3+2+o(1))                                             (12)

apart from a global negligible set. Apply the §2 truncation to C with `θ<η/2` on each dyad `s≍S`, using D=S. The exceptional C affect `O(X/L^B)` primes for any prescribed B after increasing A: `log S≍L`, the number of exceptions is `≪S/L^(2B+20)`, and Cauchy with the second moment of `τ(C²)` (`≪S L^8` by the Euler product) and `O(X/S)` integers per class suffices. For the remaining weights use the divisor expansion with `b|C`, `b≤X^θ` up to a constant. For fixed `r₁,r₂`, `b|C` fixes a unit class of `r₃ mod b` if possible, since `4C=(P/d) r₁ r₂ r₃+1`; BT gives `≪ U/(φ(b)L)`. The other primes each cost `O(U/L)`. Summing the expansion as in §2 gives (12). Now `U³=T/P` and `∑_{P⁺(P)≤y} τ(P)/P≪(log y)²=L^o(1)`, so the first bound follows.

For varying T, nonfirst payments with **no** first payment and `a≤s X^(−η)` cost `≪X^(1−η)L^O(1)` primes altogether. Here is the count in [RECUR](../z135/RECUR.md) §3: write `a′=a+js=G l²`, G squarefree, `C=G l v`, `j>0`. Then `a−j=G l(l−4jv)` and `j<s`. A negative right side would imply `a′≤(a−j)²<j²<js`, and zero gives `a′=4aC` so already `a|C²`. Otherwise `h=l−4jv>0`, and `a=G h²+j(4Ghv+1)` fixes s via `l=h+4jv` and `C=G l v`. On `s≍S` there are `≪S X^(−η) L³` choices by `G h j v≪S X^(−η)` and the elementary divisor sum (zero choices when the product cannot fit). Each costs `O(X/S)` primes. For a first payment `a|C²`, `u|C` and `e|C²`, so the number of possible a is only `O_η(τ(C))`: there are boundedly many large-prime occurrences in `C²`. Using `τ(C)` in (12) replaces the 2 by 1, paying for the O(L) dyads and proving the second claim. ∎

## 5. A simultaneous alphabet below the cutoff

Here p is prescribed. Use `L=log p`, `w=log L`, `0<ε<1/4` fixed, and set

    J=⌊(3−ε) w/log w⌋,         Y=2^((1−ε)J).

We take the repeated root `q=2`, `W₀=64`, `U₀=16W₀`. At every sufficiently large prime `p≡1 (8)` there are J distinct primes in `[L^12,L^24]`, all `1 mod U₀` and positive in quadratic character at p, with product P such that

    {d mod b : d|P} = (ℤ/b)^×           for every odd b≤Y.           (13)

Thus `2^J` actual divisors cover all units up to `2^((1−ε)J)` with the **same** alphabet. Even after deleting **any** `≤c_ε J` primes from the divisor choices, for a sufficiently small fixed `c_ε>0`, (13) still holds. The choices apply after seeing the residual b, not one d for all b. For this J, `P=exp(O(w²/log w))=T^o(1)` on the scales of §6, **not** `L^o(1)`; `τ(P)=2^J=L^o(1)`. Compare the **almost-all** upper cutoff (7) for sufficiently large `K₀`: the logarithms of the divisor counts are close, but this does not assert attainability **at a paid label** or give an upper cutoff at any prescribed p. The combinatorics works for any `J→∞` with `2^J=L^o(1)` here. The single-group prototype is Erdős–Rényi (1965), *Probabilistic methods in group theory*. The point here is uniformity across moduli and deletions, with no priority claim.

**Proof.** Sample the primes independently from the allowed set, with probabilities proportional to their reciprocals. For fixed odd b≤Y the probability of any unit class modulo b is `(1+o(1))/φ(b)` uniformly. Indeed the count up to R in this interval in the CRT class modulo `bU₀` with prescribed sign has main term `Li(R)/(2φ(bU₀))` and error `O(√R log²(p bU₀ R))` by Dirichlet GRH, twisting by a nonprincipal character at p. Partial summation gives harmonic mass `(log 2)/(2φ(bU₀))+O(L^(−4))` for that class. Repetition has probability `O(J²/L^12)`. We prove that the probability of any failure in (13) is `o(1)`. Orders of all groups below are at most Y. No independence across b is assumed.

For `G=(ℤ/b)^×`, `g=|G|`, expose generators successively; the set A of subset products grows by `A←A∪A x` at generator x, starting at `{1}`. Write `n=⌊(1−ε/2)J⌋`; take a sufficiently small constant `c=c(ε)>0` and `D=⌈1/c⌉`. With probability `1−o(1)`, simultaneously for every b, the first n generators satisfy both:

1. Even after deleting any `≤D` positions, their subset products have size `≥c g`.
2. For every subgroup H₀ of index `≤D`, a sublist of `≤D` positions already has subset products covering `G/H₀`.

For 1, while `|A|<c g` the probability that `|A∩Ax|>η|A|` is `≤2c/η` by averaging, for a small fixed `η=η(ε)>0`. Choose η with `(1−5ε/8) log₂(2−η)>1−ε`. Unless at least `ε J/8` of the retained steps have such large intersection, the growth before reaching density c would exceed g (for large J). For each deletion and b the failure probability is at most `2^J (2c/η)^(ε J/8)` by successive conditioning. This beats `Y J^D` by choosing c small enough **before** sending J to infinity.

For 2 it suffices that every proper subgroup of index `≤D` misses more than D generators. In a quotient of order `≤D`, while the products of the chosen positions are not the whole quotient, their translation stabilizer is proper. An unused generator outside its preimage enlarges the product set. This takes at most `D−1` positions. To check the sufficient property, each such subgroup lies in the kernel of a nontrivial character of order `≤D`. There are `≤D^(1+ω(b))` such characters (cyclicity for odd prime powers), `exp(o(J))` uniformly by the divisor bound. For one character the probability all but D generators are in its kernel is `≤exp(o(J)) 2^(−n)`. Even summing over `b≤Y` this tends to zero.

Now condition on the good first n. For any subsequent A of density between c and `1−c`, the set

    E₀={x∈G : |Ax∖A|≤γ₀ g},           γ₀=c³/8,

has size `<c g`. Otherwise let H₀ be generated by E₀, of index `≤D`. Every element of H₀ is a product of at most `3/c` elements of E₀: E₀ is symmetric, contains the identity, and translates of E₀ at every third vertex of a shortest word path are disjoint. Thus `|Ah∖A|≤3γ₀ g/c` for every `h∈H₀`. However reserve the positions of 2 for H₀, and apply 1 to the remaining early positions. Some H₀-coset has density at least c in their product set. Translating by the reserved products shows that **every** H₀-coset has density at least c in A. The average of `|Ah∖A|` on H₀ is therefore at least `c|G∖A|≥c² g`, by counting separately in each coset, a contradiction.

Hence in the next `m₀=⌊ε J/4⌋` steps the chance of not reaching density `>1−c` is at most `2^m₀ (2c)^(m₀−⌈1/γ₀⌉)` per b: all but boundedly many steps must be small. After reaching that density, the expected missing size contracts by a factor at most `2c` per step, by averaging the intersection of the old complement with a random translate. In the last at least m₀ steps the probability of any missing element is at most `Y(2c)^m₀` per b. Choose c small enough also for both estimates summed over b. In fact the coverage failure probability before the distinctness check is `≤exp(−c′_ε J)` for some `c′_ε>0`. To include arbitrary deletions, apply this result with `ε/2` on each sublist of size `J−⌊c_ε J⌋`, so its cutoff is at least Y. Their number is `≤exp(O(c_ε log(1/c_ε))J)`, covered by the exponential saving for small enough `c_ε`. Finally insist on distinct primes. ∎

## 6. Projection with a square charged only once

Fix `0<δ₁<δ₂<1/4`. There are `α>0`, `γ=α/100` depending only on these exponents, with the following property at **each** sufficiently large prescribed prime `p≡1 (8)`. Use any P from §5 and any `p^δ₁≤T≤p^δ₂`. Define

    Q=∏_{3≤r≤Y prime} r^(1+⌊2 log Y/log r⌋),       B(n)=∏_{r|n prime} r^⌈ν_r(n)/2⌉.

The cofactor letters outside P need not be primes. Use positive integers `t,M,E` with

    T<t≤4T,     P|t,     t≡−1 mod U₀,       (t/p)=−1,
    p+16 E=t M,     0<M−p/t≤T^(−α),      E≡1 mod W₀.              (14)

For **every** `t₀ mod Q` a unit and `e₀ mod Q` arbitrary, there are `≥T^(1−2α)` distinct t in (14) with `t≡t₀, E≡e₀ mod Q`. The following three uses of this supply keep different quantifiers:

* For **any** (14), **after** seeing E, every `b|B(E)`, `b≤Y`, can separately be paid for by a divisor `d|P`: choose `d≡−t mod b` by (13), since `(t,E)=1` (and E is odd). Then `s=t/d`, `C=(s+1)/4` satisfy `b|C`. In particular `B(E)≤Y` gives **payment**, with `a=4E` the first representative. The same applies if `B(E)` itself is large but the product modulo it happens to hit.
* For any **one** `d|P`, even one selected from the digits `t₀,e₀`, and coprime positive `h,j` with `h j≤T^γ`, `(h j,P Q U₀)=1`, one may impose in addition to those digits

      h∥(t+d),    h²∥E,        (j,t+d)=1,    j∥E.                  (15)

  Here `u∥v` means `u|v` and `(u,v/u)=1`, also for composite u. The count `≥T^(1−2α)` remains valid. This costs just **one** h in C, unlike alignment to `h²` there. The t population can change with h,j,d; this does not align h at every cut of one t. The optional j prescribes an actual unfunded divisor (default 1).
* For example take any odd `Y^(1−ε)≤b≤Y`, `e₀=b²h²j mod Q`, and the least eligible d from `t₀,b` after any allowed deletions in (13). The part of E supported on primes `≤Y` is then **exactly** `b²`, by the exponents in Q. With (15), **all** that part and also `h²` are afforded. The resulting integer slots are `pC`, `x₀=(p+m)/4=mC−a` with `m=d M`, and the last argument is rational:

      4/p = 1/(pC) + 1/x₀ + a/(p C x₀),
      den(p C x₀/a) = D = E/gcd(E,C²)  |  E/(b²h²).

  Indeed `4C−s=1` gives `x₀=mC−a` and hence `s x₀−pC=a`; the denominator formula uses `(m,E)=(p,E)=1`, `4|C` and `C x₀=m C²−a C`. Thus **either** this pays **or** every prime dividing D is `>Y` and

      1<D≤T^(1−α)/(4 h² Y^(2−2ε)).                               (16)

  Moreover `h∥C`, `h∥x₀`, `(h,D)=1`, whereas `(j,C x₀)=1` and `j∥D`, by (15) and `x₀=m C−a`.

**Re-prescription of an observed residual divisor.** For a row as in the example with `D>1`, any `h′|D` with `h′≤T^γ` satisfies `(h′,P Q U₀)=1` since `D|E`, `(E,t)=1` and D has no small primes. But (15) supplies `≥T^(1−2α)` fresh rows for **every** `h′≤T^γ` coprime to `P Q U₀`, independently of `h′|D`. Keep `T,P,b,t₀,d`, drop the old h, and prescribe `h′,j′=1,e₀′=b²(h′)² mod Q`. At each prime `r|h′`, this imposes `ν_r(C′)=ν_r(x₀′)=ν_r(h′)`, `ν_r(E′)=2ν_r(h′)` (not necessarily the old `ν_r(E)`), and `r∤D′`. For instance `r³∥E`, `r∥C` gives `r∥D`, but prescribing `h′=r` gives `r²∥E′`. The old h could also be included in the prescription if `h h′≤T^γ` since `(h,D)=1`. No numerical slot or state carries over, D′ need not decrease, and there is no iteration.

If `D≤T^γ` one can prescribe all of D. If D is larger but has no prime above `T^(γ/2)`, multiplying prime occurrences to the first crossing gives a divisor in `[T^(γ/2),T^γ]`. A prime `>T^γ` cannot itself be prescribed. **Assessment:** for a random integer of size near the upper scale in (16), such a large prime would be typical and full re-prescription atypical; no distribution result for the actual D at p is claimed.

In every case `a=4E≤T^(1−α)<s`, since `P=T^o(1)`. For **all** d, s has negative symbol at p; `R₀=E(m+16)<p`, `x=(p+R₀)/4=m(s+E)/4` and `16m|x`. Indeed `R₀≪p T^(−α)P+T^(1−α)`; `s+E≡0 mod 64`. In the terminology of [VEER](../z134/VEER.md) §6 and [ALLOY](../z135/ALLOY.md) §1, two copies of 2 and reserve `m/4` cost `2·2·4m=16m` since m is odd, with `4≡−m/4 mod m+16`. This gives the projected ratio `16/m≡−1 mod m+16`, **not** modulo R₀ when `E>1`. We do not require `−p` to be a square at every prime of s: that condition is unnecessary for the static exit with nonsquare E, and the prescribed digits above are not asserting it.

**Proof of supply.** This adapts the discrepancy calculation of [RECUR](../z135/RECUR.md) §2; details are given to avoid dependence on its provisional analytic claim. It suffices to impose (15), allowing `h=j=1`. Here `log Q=O(Y log Y)=L^o(1)`, and `A=U₀ Q (h j)³≤T^(4γ)` for large p. Fix lifts modulo `(h j)³` for `t,E` satisfying (15), with t a unit there: for instance `(t,E)≡(h−d,h²) mod h³` and `(t,E)≡(d,j) mod j³`. Then (14)'s t-congruence, this lift and `t₀` prescribe one unit class for t modulo A. With t in that class, (14)'s prescription on E, the E-lift and `e₀` are exactly one class for M modulo A: solve `tM≡p+16E mod A` with E specified modulo `A/16`.

Use `t=P y z` with `Z=(T/P)^(1/2)`, `Z<y,z≤2Z` integers. Take z in class 1 modulo A and positive in quadratic character at p; take y in the required unit class modulo A and negative (`P` is a unit at A). Each pool has size `≫ Z/A` when γ is sufficiently small. Indeed count integers `u r` in the interval with `u≤Z^(1/4)`, `(u,A)=1`, r prime in the required class and sign given u. Such r is unique as the large prime of `ur`. The same GRH estimate as in §5 gives `≫ Z/(u φ(A) log Z)` primes per u since `A≤Z^.02`, `Z≥T^.49`. Sum using `∑_{u≤Z^(1/4),(u,A)=1}1/u≫(φ(A)/A) log Z` by complete blocks modulo A. These are dense pools, **not** three prescribed prime dyads.

For clarity choose all exponents below with `4γ<.005`. For `1≤l≤T^.01` and arbitrary weights of absolute value at most one, uniformly

    |∑_{y,z} c_y d_z exp(2πi l p/(A P y z))| ≪ Z² T^(−β)             (17)

for some `β>0` depending only on `δ₁,δ₂`. Apply Cauchy in y, complete its interval and expand. The diagonal costs `O(Z³)` in the square. For unequal `z,z′` the remaining y sum has phase `Λ/y` in turns with

    F=|Λ|/Z ≍ l p |z−z′|/(A T Z),      Z≤F≤Z^O_{δ₁}(1).

This gives a uniform power saving over Z. Indeed at `Z^.5≤F≤Z^1.5` use the second derivative estimate `≪√F+Z/√F`. For larger F difference with shifts `λ≤⌊√Z⌋` by van der Corput's inequality, bounding shifts below `Z^.25` trivially. Each remaining difference replaces F by `F λ/Z` in the derivative estimates: the new second derivative after i steps is comparable in magnitude to `F Z^(−2)∏_{k≤i}(λ_k/Z)` by integrating the `(i+2)`nd derivative of the original phase, of constant sign. Until the first entry into `≤Z^1.5` this takes boundedly many differences and leaves scale `≥Z^.5`; each application loses at most a fixed fraction of the saving after the square root. This proves (17).

Now choose `0<α<min(.001,β/10)` and `γ=α/100`. Over the `N₀≫Z²/A²` pairs use Erdős–Turán on `p/(t A)` with cutoff `⌊T^(4α)⌋`. To have the prescribed M just above `p/t` requires one interval on the circle of length `T^(−α)/A`. The count is

    N₀ T^(−α)/A + O(N₀ T^(−4α) + Z² T^(−β) log T).

The error is smaller than the main term by a power. Since `P=T^o(1)` and `A≤T^(4γ)`, the main term is `≥T^(1−α−12γ−o(1))`. A given t costs at most `τ(t)=T^o(1)` pairs, proving the count. ∎

**Gap.** The alphabet now works at all small residual moduli, not just on a quotient or at prescribed primes individually. But (15) conditions only the *digits* of E, and (16) can still have a large unprescribed divisor. For example at `j=1`, prescribing `e₀=b²h² mod Q` does not force the integer equality `E=b²h²`, even if `bh≡1 mod W₀`. Neither the abundance of projections nor the large-cofactor inverse forces the full residual divisor to be absorbed on one of them. ES remains open.
