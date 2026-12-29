# REMAINDER — changing the entire row while keeping a paid divisor

## §0

Result: At primes `p≡1 (4)` effectively `K_gen(p) ≪_ε ℓ^{1+(47/32)θ+ε}`, `ℓ` the least quadratic nonresidue and `θ=1/(4√exp(1))`. A nonlocal compact Type II drop at this ℓ-scale can keep a prescribed small paid divisor and leave only boundedly many large prime factors to test, at polynomially many different levels when ℓ grows.

Label: PROVED rel. effective Burgess at prime modulus, Mertens, PNT in fixed progressions, effective Linnik, Dirichlet, quadratic reciprocity and the fundamental lemma of the sieve (bounded dimension). The energy proof adapts [z116 REMDESC §§19–19.2](../z116/REMDESC.md); the new part is **using the short frequency as a radical coefficient**. The state dictionary and finite fallback use [z115 CRTWIND §§4–5](../z115/CRTWIND.md).

Scope: Prescribed p, varying the level. Strict drop only above the stated scale; not a mark, not a bound for the first successful window, not a bound on the linked cap, not ES. No preservation of a label or of the numerical input to any divisibility test. Repository comparison only, no priority claim.

Review: none

Triage: RECORD (ℓ-form of `K_gen`); other assertions partial moves only.

STATUS delta: §1D pointwise subgroup paragraph: replace only the ℓ-form genus exponent `1+(53/36)θ+ε` by `1+(47/32)θ+ε` (`notes/z128/REMAINDER.md` §§1–3, effective, rel. Burgess, Mertens, fixed-AP PNT, Linnik, reciprocity and CRTWIND L4/Dirichlet; compact strengthening also fundamental lemma). Keep the ℓ-form `K_sub` bound of z116 §20, the p-form bounds of z127, and the GRH clause unchanged.

| Screen | Here |
|---|---|
| F1 odd squares | The first nonresidue is essential. At a coprime odd-square window every prime dividing `(p+k)/4` would have Jacobi sign + at k by reciprocity (if even then `k≡7 mod 8`); `−1` has sign −. No mixed/scaled exclusion. |
| F2 numerator eight | `4x=p+k` identifies the sign of x with that of p at each odd component, and `4Gu²` uses a square. No even multiplier, no conclusion for 8/131, 8/241 or the even-★ controls. |
| F3 composites | The supply uses primality, including the reciprocity for primes below ℓ. No Type II conclusion at 4545 or composite-line assertion. |
| F4 restricted | No hit inferred even on all of Type II; no prediction for ★, López or II₁ at 409, 2521 or 3361. |

## 1. Statement; which descent?

Write `a=1+(47/32)θ`. For `3≤k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. The genus test asks for `−1` in the subgroup generated modulo k by the primes of x and **all squares**; `K_gen` is the least passing k. The p-letter is unnecessary in this test since `p≡4x mod k`. Take `0<ε<.01`.

**Theorem.** For every prime `p≡1 (4)`, `K_gen≪_ε ℓ^{a+ε}`. For sufficiently large ℓ there are constants `c,δ>0` depending only on ε with the following simultaneous assertions. For **any** odd `1≤d≤ℓ^δ`, there are at least `ℓ^c` different passing levels `k≤ℓ^{a+ε}` divisible by ℓ, with no prime factor below `ℓ^c`. At each such k there is a squarefree `G₀≤ℓ^{θ+ε}` with `G₀d | x`. At least `2^{ω(d)−O_ε(1)}` distinct coefficients `G=G₀D` with `D|rad(d)` and `(D,G₀)=1` work, including `G=G₀`.

For **each** working G put `A=d/D`. There are `≥ℓ^c` compact Type II states, with distinct u,

    k | u+v,     4G(uv+ke)=p+k,     0≤e<u<v,     u≤ℓ^{a+ε},
    A | u,       A | e,             every prime of u/A is ≥ℓ^c.           (1)

In particular the test for an actual mark on this lift needs only `O_ε(1)` more prime occurrences, **counted with multiplicity**. There is no claim of payment at those primes. The constants c and δ may be shrunk simultaneously. For bounded ℓ and sufficiently large p a single compact start with bounded cost follows from the same elementary fallback as in §3.

These are independent restarts. From any state costing more than `ℓ^{a+ε}` this gives a strict decrease, even with d chosen from the old paid part when in range. For example `d=1` already gives many different x, with no large bank planted. The bound `47/32<53/36` improves the ℓ-form from REMDESC §19, not the p-exponent of [z127 LEAST §§1–3](../z127/LEAST.md) or [BANK §8](../z127/BANK.md). The latter gives many G at **one** x. REMDESC §17 allows larger prescribed d in a Type I basis, not this Type II bound. [z120 LIULIFT §§10–12](../z120/LIULIFT.md) controls a different unfinished test in Type I. In particular compactness and the size of the unpaid part are separate requirements.

## 2. A shorter split representative, uniformly in the target

Use `0<η<.001`. Except for `O_η(B^{1−c₁})` primes `b∈(B,2B]`, `c₁=c₁(η)>0`, the following holds for all large B. For **every** odd `d≤B^{η/100}` and unit class w modulo `4bd` with

    w≡3 mod 4,         (w/b)=−(−1/b),

there are `≥B^{.4}` distinct s such that

    s≡w mod 4bd,    s≤B^{47/32+4η},    −b a unit square mod s,
    every prime of s exceeds B^{c₁}.                                      (2)

The last roughness clause can be omitted without using the fundamental lemma, as explained below.

### 2.1. The energy including frequencies

Put `M=B^{7/32}`, `N=B^{1/4}`, `H=⌊B^{1/32−η/2}⌋`. Use split primes `m∈(M,2M]`, `n∈(N,2N]`, with `m≡1`, `n≡−b mod 4`, `(-b/m)=(-b/n)=1`. Each list has cardinality `≫M/log B, ≫N/log B` respectively off `O(B^{1−c₂})` exceptional b. Indeed on each of the three fixed progression lists of J primes at scale Z use the second moment of `Σ_l (−t/l)` over all integers `B<t≤2B`: the diagonal costs `O(BJ)` and off-diagonal `O(J² Z²)` by periods. Apply Chebyshev and fixed-AP PNT. We can retain one class modulo d on each list, losing a factor at most d in each size.

Take both signs of `X={x₀:x₀²=m}`, `Y={y₀:y₀²=wn/4}` in the field modulo b, over the retained primes. Reciprocity gives `(m/b)=1` and `(n/b)=−(−1/b)`, so these sets have the indicated two roots per prime. Use `U=(h x₀:1≤h≤H, x₀∈X)` as an indexed list. Write `T_j` for additive energy with j summands on each side, counting indices. Uniformly for all lists and w, except at `O_η(B^{1−η/10})` primes b,

    T₂(U) ≤ B^{η/10}(HM)²,        T₄(Y) ≤ B^{η/10} N⁴.                    (3)

To see this, enlarge to the unrestricted dyadic prime lists before taking exceptions. A signed relation of four terms `h_i√m_i` which holds in characteristic zero requires each prime radical's total signed coefficient zero, by independence in a multiquadratic field. Two pairs cost `O(M²H²)` tuples, since paired coefficients agree; a single radical costs `O(MH³)` by solving for the fourth coefficient. This is `O(M²H²)` since `H≤M`. For eight unweighted radicals the corresponding cost is `O(N⁴)`. For any other tuple, the product of the linear forms over **all** choices of signs is a nonzero integer of polynomial size in B unless some sign choice is balanced; those tuples were already included in the bounds just given. Every b allowing a relation divides the integer, by reducing the sign product polynomial (divide out the common scale `√(w/4)` in the algebraic closure for Y). Thus even allowing arbitrary targets, such a tuple costs `O(1)` primes. There are boundedly many choices of signs of roots per tuple. The sums over b are `≪B(HM)²+(HM)⁴` and `≪BN⁴+N⁸`, respectively. This proves (3) by Markov, without a union bound over w or d.

### 2.2. The short interval with a prescribed digit

For every nonzero scalar λ mod b write `e_b(t)=exp(2πit/b)`, `S_h=Σ_{X,Y}e_b(λh x₀ y₀)`. The following bound, with the **sum inside the saving**, is the point of (3):

    Σ_{1≤h≤H} |S_h| / (H |X| |Y|)
       ≤ ( b T₂(U) T₄(Y) / (|U|⁴ |Y|⁸) )^{1/16}
       ≪ B^{−1/32+η/5}.                                                  (4)

Indeed absorb unit phases into U to align the sums. Apply Hölder of order four to the outer U-sum, expanding the resulting fourth power over Y with signs `++−−`. Cauchy over those four Y indices gives the eighth power bounded by `|U|⁶ |Y|⁴` times a bilinear additive phase sum on U-differences and signed four-term Y-sums. By Cauchy and orthogonality the latter is at most `√(b T₂(U) T₄(Y))`. This gives the first inequality; `HM≈B^{1/4−η/2}`, `N=B^{1/4}`, and the losses in (3) and from `d≤B^{η/100}` give the second.

For the common class of `D=mn mod d`, choose digits `r_d,v_d` with `r_d²+bv_d²≡wD mod d`. Modulo each odd prime of d the two translates of scaled square sets intersect by cardinality, and at least one partial derivative is nonzero since the target is a unit. Lift and apply CRT. Seek an **even** positive integer `r≤R=B^{31/32+η}` with `r≡r_d mod d` and `r≡2x₀y₀ mod b`. In the field this asks that `x₀y₀/d` belong to a translated interval of length `R/(2d)+O(1)`. Smoothing gives `≫ |X||Y| R/(bd)` pairs. Here it is important to use the **short interval** gain for the Fourier coefficients, not just `1/h`.

Explicitly use a nonnegative smooth bump at most 1, supported in the middle half of the interval and a fixed rescaling of a function of positive integral. On the unit circle its mean is `≍ρ=R/(bd)` and the Fourier coefficients are `≪_j ρ(1+ρ|h|)^{-j}`. The sum through H apart from zero, averaged over X,Y, is `≪ρ H B^{−1/32+η/5}=o(ρ)` by (4), and the tail `≪_j (ρH)^{1−j}=o(ρ)` for fixed j large in terms of η since `ρH≫B^{.48η}`. This proves the claimed supply.

### 2.3. Completing and counting the integers

For each selected pair fix its r. Then `r²≡wD mod b`. Choose odd positive v in one progression modulo `2Dd`, satisfying the digit at d and `r²+bv²≡0 mod D` (use splitting at m,n). Write `s=(r²+bv²)/D`. This is in the required class, including `s≡b/D≡3 mod 4` by parity. Take the first `⌊B^η⌋` positive values of v in this progression. At each prime `3≤l≤B^{c₁}` not dividing d, divisibility of s removes at most two classes of the progression index since `l∤bD` for small `c₁`; at primes of d it removes none. The lower fundamental lemma of the sieve in dimension two leaves `≫_η B^η/(log B)²` indices for sufficiently small `c₁=c₁(η)>0`: the local product ratios are bounded by `C(log z/log y)²` for `3≤y<z` by Mertens, and at level `B^{η/2}` the total squarefree progression errors are `≪Σ_{j≤B^{η/2}}2^{ω(j)}≪B^{η/2} log B`. Remove also indices with a common prime factor of v and r above `B^{c₁}` outside `2Dd`; there are `O_η(1)` such primes to consider, each costing `O(B^{η−c₁}+1)`. Now every prime dividing s splits for `−b`: at m,n by construction, elsewhere by dividing by `v²`. These are unit squares and lift. Without roughness simply avoid all common factors outside `2Dd` by inclusion–exclusion with error at most `2^{ω(r)}=B^{o(1)}` and Mertens lower bound for the surviving density.

Both `R²/D` and `b v²/D` are `≪ B^{47/32+3η}` since `D≈B^{15/32}`. Finally each s accounts for `B^{o(1)}` pairs. Divide r and v by `g=(r,v)`. Since `g²|Ds` and D is squarefree, `g|s`; hence `g` and `g₀=(g,D)` have `B^{o(1)}` choices for fixed s, by the divisor bound. Put `s′=s g₀/g²`, an integer dividing s (again by squarefreeness). The resulting primitive pairs satisfy `r′²+bv′²=(D/g₀)s′`. Their slopes modulo s′ are defined since v′ is a unit there; they are roots of `−b` and hence number `≤2^{ω(s′)}`. For each slope the absolute determinant of two distinct points `(r′,√b v′)` is at least `√b s′` by primitivity and positivity, while the product of their lengths is `O(B^{15/32}s′/g₀)`. This is impossible for large B. Thus at most one pair per slope, and D recovers the unordered prime pair uniquely. The number of selected pairs is `≫ |X||Y| R/(bd) ≫ B^{7/16}/log² B`; at most four choices over each m,n from the signs. This proves (2).

## 3. Returning to p

Choose `η` sufficiently small in terms of ε. Assume ℓ large. For `ℓ≡1 mod 8`, take an odd prime `b≤ℓ^{θ+η}` with `(b/ℓ)=−1`. We may avoid all exceptional b of §2 on dyads `B≥ℓ^τ/2`, with any fixed small `τ>0`. Indeed as in REMDESC §19.2 count negative integers through `ℓ^{1/4+ξ}` by Burgess, with `1<(1/4+ξ)/(θ+η)<√exp(1)`. By Mertens, integers with a prime factor exceeding `ℓ^{θ+η}` cost strictly less than half the length; the remaining negatives supply negative primes b of reciprocal mass `≫_η 1`. The exceptional reciprocal mass on these dyads tends to zero.

Put `G₀=b`. If `b≥ℓ^τ`, apply (2) with `w=−p/ℓ mod 4bd` and take `k=ℓs`, choosing `δ<τη/200` so `d≤B^{η/100}`. Here `(p/b)=1` by minimality and reciprocity, hence `(w/b)=−(−1/b)`. We have `s<ℓ`, `b d|x` and `−bp` a square at all prime powers of k: at ℓ by the two negative signs, and on s by (2) and minimality of ℓ. The level bound is `k≤ℓ^{1+(θ+η)(47/32+4η)}≤ℓ^{a+ε/4}` on taking η small enough. There are polynomially many such levels and they have no prime factors below a fixed power of ℓ.

If `b<ℓ^τ`, take instead `k=ℓs` for a prime `s≡−p/ℓ mod 4G₀d`; then `s≡3 mod 4`, and `(-b/s)=1` by reciprocity since `(s/b)=−(−1/b)`. For `ℓ≡3 mod 4` use the same construction with `G₀=1`, giving `s≡1 mod 4`. For `ℓ≡5 mod 8` use `G₀=2`, giving `s≡3 mod 8` since `p≡1 mod 8`, hence `(-2/s)=1`. In all cases `−pG₀` is square at ℓ. With Linnik exponent `H₀≥1` take `τ=1/(100H₀)`; impose in addition each nonzero digit modulo one prime in `(2ℓ^τ,4ℓ^τ]` outside `4G₀d`. Effective Linnik gives distinct s of size at most `ℓ^{.04}` eventually, so `(p/s)=1`. Omit those `s≤ℓ^{τ/2}`. This supplies polynomially many rough levels as required. The congruence uses `4G₀d`, not an lcm, even when b divides d.

At each k, take all squarefree `D|d` prime to `G₀` that are squares modulo k. The parity map on the prime factors has at most `ω(k)=O_ε(1)` sign bits, giving the count stated in §1. Then `G=G₀D` satisfies `GA|x` and `−pG` is square modulo k. In particular `−1` is generated modulo squares by G and x. For bounded odd ℓ and large p one can use a bounded prime `k≡−p mod 4ℓ` by Linnik. Since `(ℓ/k)=−1` by reciprocity, choose `G=1` or ℓ to make `−pG` a square there. For `ℓ=2` use `k=3`, with x even, choosing `G=1` or 2 in the same way. The remaining bounded prime inputs for `K_gen` are covered by CRTWIND Lemma 4 when `p≡1 mod 8`.

For the compact assertion take a root `4GA²r²≡−p mod k` in `1≤r<k`. Put `u=A(r+ik)` for `1≤i≤ℓ^{ε/4}`. The same lower sieve as in §2.3, now dimension one with at most one removed class at each prime (none at primes of k), gives `≫_ε ℓ^{ε/4}/log ℓ` choices with `r+ik` free of primes below `ℓ^c` for small c. Shrink c for the other assertions too. Finally set

    j=⌊(x/G+u²)/(ku)⌋,      v=jk−u,      e=(x/G−uv)/k.

Then `0≤e<u` by the root and floor, and `A|e` since `(A,k)=1`. Here `u≤ℓ^{a+ε}` and `G≤ℓ^{θ+ε}` by construction; `G u²=o(p)` with room by Burgess's least-nonresidue bound `ℓ≤p^{θ+o(1)}` (same smooth argument as above at p). Since `k≤u` on these lifts, `v≥x/(Gu)−k>u`; the bounded-ℓ fallback needs just the first root and the same floor, with k bounded. This proves the theorem.

## 4. The remaining minimum

At each constructed lift put `U=u/A`, `Y=x/(G₀d)`. Exactly

    e/A = (Y k^{-1} mod U) in [0,U),    e=0 iff U | Y.                   (5)

Thus the last question is boundedly many **large** prime-power tests, but on a prescribed Y. The global positive minimum E, if there is no mark, forces `Y k^{-1} mod U ≥ ⌈E/A⌉` simultaneously on all these different levels. The construction provides no contradiction at `E=1`. For example at `p=2521,k=11,x=633`, `G=1,u=4` is a root (`4u²+p≡0 mod 11`) but `4∤633`; in fact no root is paid by any G at this x by [z81 CAP_ZERO §3](../z81/CAP_ZERO.md). This illustrates the difference between a generated class and a funded divisor, not a test of the asymptotic construction.

A sharper next test is to take `d=1` and allow all initial lifts `U≤ℓ^{a+ε}` including the least positive representative, retaining the menus of different k and the roughness condition on k but **not** requiring U itself to be rough. Can one choose a level and squarefree `G|x` with `−p/G` square there so the least residual `Y k^{-1} mod U` on this enlarged family vanishes? The proof here controls a lift's prime support, not its occurrence in Y. Neither an average over p nor a pooled payment across different x would supply that occurrence.
