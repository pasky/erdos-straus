# REMAINDER — changing the entire row while keeping a paid divisor

## §0

Result: At primes `p≡1 (4)` effectively `K_gen(p) ≪_ε ℓ^{1+(47/32)θ+ε}`, `ℓ` the least quadratic nonresidue and `θ=1/(4√exp(1))`. A nonlocal compact Type II drop at this ℓ-scale can keep a prescribed small paid divisor and leave only boundedly many large prime factors to test, at polynomially many different levels when ℓ grows.

Label (§§1–3): PROVED rel. effective Burgess at prime moduli ℓ and p, Mertens, PNT in fixed progressions, effective Linnik, Dirichlet, quadratic reciprocity and linear independence over ℚ of the square roots of distinct primes (elementary multiquadratic theory); for roughness also the fundamental lemma of the sieve (bounded dimension). The energy proof adapts [z116 REMDESC §§19–19.2](../z116/REMDESC.md); the new part is **using the short frequency as a radical coefficient**. The state dictionary and finite fallback use [z115 CRTWIND §§4–5](../z115/CRTWIND.md).

Scope: Prescribed p, varying the level. Strict drop only above the stated scale; not a mark, not a bound for the first successful window, not a bound on the linked cap, not ES. No preservation of a label or of the numerical input to any divisibility test. Repository comparison only, no priority claim.

Extension (§5, ineffective): At prime `p≡1 (8)`, for any odd prime nonresidue q and any `A≥1` with `Q=qA≤p^{2/5−η₅}` sufficiently large in terms of `0<η₅<.01`, there are compact Type I states with `Q|x′=(p+K)/4`, `A|u′,e′` and cost `e′<AQ^{3/2+η₅}/2`. Applied to a §1 or [z127 BANK §8](../z127/BANK.md) donor, `T=kGu` divides the **new** x′. The donor enters the construction only through the choice of Q and its eligible prime q. This bound always exceeds the donor's cost: **no drop from these donors**, no advance on `u|x/G` at the old x, and no guarantee of `U|C` at the new x′. The construction cannot be iterated as-is. The separate §5.3 variant (`Q≥p^τ`, `R≤p^β`, fixed τ,β positive) makes all three labels coprime to R **without guaranteeing compactness**: `e′<(h+1)u′`, `h≤p^{o(1)}`.

Label (§5): PROVED rel. the indicated internal arguments of [z116 REMDESC §17](../z116/REMDESC.md) and [z120 LIULIFT §§10.1–2](../z120/LIULIFT.md) ([LIULATE review](../../data/z120/xreview/REVIEW_LIULATE_OPUS.md), G, at `4e3cc6b04`), Gauss reduction and genus theory, quadratic class-number formula, Siegel (ineffective), reciprocity, Weil–Estermann, quadratic Gauss sums, elementary Hensel lifting and q-adic stationary phase, Mertens and the fundamental lemma. No Burgess or Linnik in the §5 theorem itself. Its applications additionally use §§1–3 with their inputs (including Burgess at p) and BANK §8 with its inputs (z127 LEAST §§1–3, effective Linnik, PNT and REMDESC §19.2).

Review: Cross-lab hostile, Claude Opus, all **ACCEPT-WITH-FIXES**. The corrections below are to scope, presentation and dependencies, not the exponents. The revised text has not been independently re-audited.

* At `d4f97ec32`, §§1–4 line by line, including energies, signs and compact lift: [A](../../data/z128/xreview/REVIEW_REMAINDER_OPUS.md) `06924312b` (192 return cases, 852 compact lifts, F1 and 2521); [B](../../data/z128/xreview/REVIEW_REMAINDER_OPUSB.md) `f4548c9ec` (300 split constructions, 245 return cases, 1,740 lift identities including 52 with `v>u`); [C](../../data/z128/xreview/REVIEW_REMAINDER_OPUSC.md) `58e608ddd` (171 split constructions, 1,331 `ℓ≡1 (8)` cases and 203 lifts, other branches and 2,882 kernel tests).
* At `0dc963882`, only §0 extension and §5, not a second review of §§1–4: [D](../../data/z128/xreview/REVIEW_REMAINDER_OPUSD.md) `d68a13a84` (careful sketch; local FFTs, 28 K and donor/disjointness checks), [E](../../data/z128/xreview/REVIEW_REMAINDER_OPUSE.md) `98d69676d` (careful sketch; local Fourier, end-to-end checks and six donors), [F](../../data/z128/xreview/REVIEW_REMAINDER_OPUSF.md) `3eb107848` (analytic count at careful-sketch level, rest line by line; 540 dyadic, 357 ramified and 180 other local cases, 730 receivers and nine donor checks). Numerical replays are algebraic spot checks, not tests of the asymptotics. No independent verification of onsets, all upstream inputs or external priority.

Triage: RECORD (ℓ-form of `K_gen`); other assertions partial moves only.

STATUS delta: In `STATUS.md` §1D and `FRONTIER.md:1159` replace only the ℓ-form genus exponent `1+(53/36)θ+ε` by `1+(47/32)θ+ε` (z128 `notes/z128/REMAINDER.md` §§1–3, PROVED rel. effective Burgess, Mertens, fixed-AP PNT, effective Linnik, reciprocity, square-root independence and CRTWIND L4/Dirichlet; Opus A–C line by line). Keep `K_sub ≪_ε ℓ^{1+(3/2)θ+ε}` under z116 REMDESC §§20,21.5 with its own inputs including PV and Weil (Opus sketch), z127 p-forms, GRH and the separate packet results unchanged. No promotion for §5. Suggested WAVES clarification: contrary to the shorthand headline of `0dc963882`, compactness and all-label avoidance are **separate** conclusions.

| Screen | Here |
|---|---|
| F1 odd squares | The first nonresidue is essential. At a coprime odd-square window every prime dividing `(p+k)/4` would have Jacobi sign + at k by reciprocity (if even then `k≡7 mod 8`); `−1` has sign −. No mixed/scaled exclusion. |
| F2 numerator eight | `4x=p+k` identifies the sign of x with that of p at each odd component, and `4Gu²` uses a square. No even multiplier, no conclusion for 8/131, 8/241 or the even-★ controls. |
| F3 composites | The supply uses primality, including the reciprocity for primes below ℓ. No Type II conclusion at 4545 or composite-line assertion. |
| F4 restricted | No hit inferred even on all of Type II; no prediction for ★, López or II₁ at 409, 2521 or 3361. |
| §5, F1–F4 | An odd prime q with `(q/p)=−1` excludes odd squares. The split count uses this sign by reciprocity and `p` a unit at `4Q`; the state identity uses 4. No mark, numerator-eight, composite or restricted-family conclusion. |

## 1. Statement; which descent?

Write `a=1+(47/32)θ`. For `3≤k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. The genus test asks for `−1` in the subgroup generated modulo k by the primes of x and **all squares**; `K_gen` is the least passing k. The p-letter is unnecessary in this test since `p≡4x mod k`. Take `0<ε<.01`.

Throughout, **cost** means the remainder e in [REMDESC §1](../z116/REMDESC.md), with `u<v` and `j=(u+v)/t` integral at primary t. Call a lift **compact here** when `0≤e<u`; nonminimal lifts with `e≥u` are allowed states in REMDESC. A mark is `e=0`.

**Theorem.** For every prime `p≡1 (4)`, `K_gen≪_ε ℓ^{a+ε}`. For sufficiently large ℓ there are constants `c,δ>0` depending only on ε with the following simultaneous assertions. For **any** odd `1≤d≤ℓ^δ`, there are at least `ℓ^c` different passing levels `k≤ℓ^{a+ε}` divisible by ℓ, with no prime factor below `ℓ^c`. At each such k there is a squarefree `G₀≤ℓ^{θ+ε}` with `G₀d | x`. At least `2^{ω(d)−O_ε(1)}` distinct coefficients `G=G₀D` with `D|rad(d)` and `(D,G₀)=1` work, including `G=G₀`.

For **each** working G put `A=d/D`. There are `≥ℓ^c` compact Type II states, with distinct u,

    k | u+v,     4G(uv+ke)=p+k,     0≤e<u<v,     u≤ℓ^{a+ε},
    A | u,       A | e,             every prime of u/A is ≥ℓ^c.           (1)

In particular the test for an actual mark on this lift needs only `O_ε(1)` more prime occurrences, **counted with multiplicity**. There is no claim of payment at those primes. The constants c and δ may be shrunk simultaneously. For bounded ℓ and sufficiently large p a single compact start with bounded cost follows from the same elementary fallback as in §3.

These are independent restarts. At large ℓ both `e<u≤ℓ^{a+ε}` and `k≤ℓ^{a+ε}`; each of e, u, k decreases if its old value exceeded this threshold, even with d chosen from the old paid part when in range. For example `d=1` already gives many different x, with no large bank planted. The bound `47/32<53/36` improves the ℓ-form from REMDESC §19. By Burgess it implies `K_gen ≪_ε p^{θ+(47/32)θ²+ε}` (limiting exponent `0.1854028…`), weaker than `p^{θ+ε}` in [z127 LEAST §§1–3](../z127/LEAST.md); ignoring ε-losses the ℓ-form beats that scale only below `ℓ=p^{θ/a}≈p^{.124}`. It does not improve the p-scale of [BANK §8](../z127/BANK.md). The latter gives many G at **one** x. REMDESC §17 allows larger prescribed d in a Type I basis, not this Type II bound. [z120 LIULIFT §§10–12](../z120/LIULIFT.md) controls a different unfinished test in Type I. In particular compactness and the size of the unpaid part are separate requirements.

## 2. A shorter split representative, uniformly in the target

Use `0<η<.001`. Except for `O_η(B^{1−c₁})` primes `b∈(B,2B]`, `c₁=c₁(η)>0`, the following holds for all large B. For **every** odd `d≤B^{η/100}` and unit class w modulo `4bd` with

    w≡3 mod 4,         (w/b)=−(−1/b),

there are `≥B^{.4}` distinct s such that

    s≡w mod 4bd,    s≤B^{47/32+4η},    −b a unit square mod s,
    every prime of s exceeds B^{c₁}.                                      (2)

Take `c₁≤min(c₂,η/10)` and small enough for the sieve below, shrinking it for both the exceptional count and roughness. The last roughness clause can be omitted without using the fundamental lemma, as explained below.

### 2.1. The energy including frequencies

Put `M=B^{7/32}`, `N=B^{1/4}`, `H=⌊B^{1/32−η/2}⌋`. Use split primes `m∈(M,2M]`, `n∈(N,2N]`, with `m≡1`, `n≡−b mod 4`, `(-b/m)=(-b/n)=1`. Each list has cardinality `≫M/log B, ≫N/log B` respectively off `O(B^{1−c₂})` exceptional b. Indeed on each of the three fixed progression lists of J primes at scale Z use the second moment of `Σ_l (−t/l)` over all integers `B<t≤2B`: the diagonal costs `O(BJ)` and off-diagonal `O(J² Z²)` by periods. Apply Chebyshev and fixed-AP PNT. We can retain one class modulo d on each list, losing a factor at most d in each size.

Take both signs of `X={x₀:x₀²=m}`, `Y={y₀:y₀²=wn/4}` in the field modulo b, over the retained primes. Reciprocity gives `(m/b)=1` and `(n/b)=−(−1/b)`, so these sets have the indicated two roots per prime. Use `U=(h x₀:1≤h≤H, x₀∈X)` as an indexed list. Write `T_j` for additive energy with j summands on each side, counting indices. The relevant constraints are `HM≤B^{1/2}`, `H≤M` and `N=B^{1/4}`. At this N, ignoring small losses, (4) saves `(HM)^{1/8}`, so the limiting balance against H frequencies is `H⁷=M`; `MN=B^{15/32}` then gives `bMN` of order `B^{47/32}`. Uniformly for all lists and w, except at `O_η(B^{1−η/10})` primes b,

    T₂(U) ≤ B^{η/10}(HM)²,        T₄(Y) ≤ B^{η/10} N⁴.                    (3)

To see this, enlarge to the unrestricted dyadic prime lists before taking exceptions, taking energies in the algebraic closure of the field modulo b to accommodate nonsplit primes. The energies cannot increase upon restriction. A signed relation of four terms `h_i√m_i` which holds in characteristic zero requires each prime radical's total signed coefficient zero, by independence in a multiquadratic field. Two pairs cost `O(M²H²)` tuples, since paired coefficients agree; a single radical costs `O(MH³)` by solving for the fourth coefficient. This is `O(M²H²)` since `H≤M`. For eight unweighted radicals the corresponding cost is `O(N⁴)`. For any other tuple, the product of the linear forms over **all** choices of signs is a nonzero integer of polynomial size in B unless some sign choice is balanced; those tuples were already included in the bounds just given. Every b allowing a relation divides the integer, by reducing the sign product polynomial (divide out the common scale `√(w/4)` in the algebraic closure for Y). Thus even allowing arbitrary targets, such a tuple costs `O(1)` primes. There are boundedly many choices of signs of roots per tuple. The sums over b are `≪B(HM)²+(HM)⁴` and `≪BN⁴+N⁸`, respectively. This proves (3) by Markov, without a union bound over w or d.

### 2.2. The short interval with a prescribed digit

For every nonzero scalar λ mod b write `e_b(t)=exp(2πit/b)`, `S_h=Σ_{X,Y}e_b(λh x₀ y₀)`. The following bound, with the **sum inside the saving**, is the point of (3):

    Σ_{1≤h≤H} |S_h| / (H |X| |Y|)
       ≤ ( b T₂(U) T₄(Y) / (|U|⁴ |Y|⁸) )^{1/16}
       ≪ B^{−1/32+η/5}.                                                  (4)

Indeed absorb unit phases into U to align the sums. Apply Hölder of order four to the outer U-sum, expanding the resulting fourth power over Y with signs `++−−`. Cauchy over those four Y indices gives the eighth power bounded by `|U|⁶ |Y|⁴` times a bilinear additive phase sum on U-differences and signed four-term Y-sums. By Cauchy and orthogonality the latter is at most `√(b T₂(U) T₄(Y))`. This gives the first inequality. With `|U|=H|X|`, `|X|≫M/(d log B)`, `|Y|≫N/(d log B)`, `HM≈B^{1/4−η/2}` and `N=B^{1/4}`, the exponent after (3), including the `d¹² log¹² B` loss inside the root, is at most `−1/32+.0825η+o(1)`. This gives the second.

For the common class of `D=mn mod d`, choose digits `r_d,v_d` with `r_d²+bv_d²≡wD mod d`. Modulo each odd prime of d the two translates of scaled square sets intersect by cardinality, and at least one partial derivative is nonzero since the target is a unit. Lift and apply CRT. Seek an **even** positive integer `r≤R=B^{31/32+η}` with `r≡r_d mod d` and `r≡2x₀y₀ mod b`. In the field this asks that `x₀y₀/d` belong to a translated interval of length `R/(2d)+O(1)`. Smoothing gives `≫ |X||Y| R/(bd)` pairs. Here it is important to use the **short interval** gain for the Fourier coefficients, not just `1/h`.

Explicitly use a nonnegative smooth bump at most 1, supported in the middle half of the interval and a fixed rescaling of a function of positive integral. On the unit circle its mean is `≍ρ=R/(bd)` and the Fourier coefficients are `≪_j ρ(1+ρ|h|)^{-j}`. The sum through H apart from zero, averaged over X,Y, is `≪ρ H B^{−1/32+η/5}=o(ρ)` by (4), and the tail `≪_j (ρH)^{1−j}=o(ρ)` for fixed j large in terms of η since `ρH≫B^{.48η}`. This proves the claimed supply.

### 2.3. Completing and counting the integers

For each selected pair fix its r. Then `r²≡wD mod b`. Choose odd positive v in one progression modulo `2Dd`, satisfying the digit at d and `r²+bv²≡0 mod D` (use splitting at m,n). Write `s=(r²+bv²)/D`. This is in the required class, including `s≡b/D≡3 mod 4` by parity. Take the first `⌊B^η⌋` positive values of v in this progression. At each prime `3≤l≤B^{c₁}` not dividing d, divisibility of s removes at most two classes of the progression index since `l∤bD` for small `c₁`; at primes of d it removes none. The lower fundamental lemma of the sieve in dimension two leaves `≫_η B^η/(log B)²` indices for sufficiently small `c₁=c₁(η)>0`: the local product ratios are bounded by `C(log z/log y)²` for `3≤y<z` by Mertens, and at level `B^{η/2}` the total squarefree progression errors are `≪Σ_{j≤B^{η/2}}2^{ω(j)}≪B^{η/2} log B`. Remove also indices with a common prime factor of v and r above `B^{c₁}` outside `2Dd`; there are `O_η(1)` such primes to consider, each costing `O(B^{η−c₁}+1)`. Now every prime dividing s splits for `−b`: at m,n by construction, elsewhere by dividing by `v²`. These are unit squares and lift. Without roughness simply avoid all common factors outside `2Dd` by inclusion–exclusion with error at most `2^{ω(r)}=B^{o(1)}` and Mertens lower bound for the surviving density.

Both `R²/D` and `b v²/D` are `≪ B^{47/32+3η}` since `D≈B^{15/32}`. Finally each s accounts for `B^{o(1)}` pairs. Divide r and v by `g=(r,v)`. Since `g²|Ds` and D is squarefree, `g|s`; hence `g` and `g₀=(g,D)` have `B^{o(1)}` choices for fixed s, by the divisor bound. Put `s′=s g₀/g²`, an integer dividing s (again by squarefreeness). The resulting primitive pairs satisfy `r′²+bv′²=(D/g₀)s′`. Their slopes modulo s′ are defined since v′ is a unit there; they are roots of `−b` and hence number `≤2^{ω(s′)}`. For each slope the absolute determinant of two distinct points `(r′,√b v′)` is at least `√b s′` by primitivity and positivity, while the product of their lengths is `O(B^{15/32}s′/g₀)`. This is impossible for large B. Thus at most one pair per slope, and D recovers the unordered prime pair uniquely. The number of selected pairs is `≫ |X||Y| R/(bd) ≫ B^{7/16}/log² B`; at most four choices over each m,n from the signs. This proves (2).

## 3. Returning to p

Choose `η` sufficiently small in terms of ε, `τ=1/(100H₀)` for Linnik exponent `H₀≥1` and `0<δ<τη/200`. Assume ℓ large. For `ℓ≡1 mod 8`, **if** a prime nonresidue b modulo ℓ exists below `ℓ^τ`, take it for the small-b branch. **Otherwise** all nonresidue primes through `ℓ^{θ+η}` are on dyads `B≥ℓ^τ/2`; take one outside the exceptions of §2 as follows. As in REMDESC §19.2 count negative-character integers through `ℓ^{1/4+ξ}` by Burgess, with `1<(1/4+ξ)/(θ+η)<√exp(1)`. By Mertens, integers with a prime factor exceeding `ℓ^{θ+η}` cost strictly less than half the length; the remaining negatives supply negative primes b of reciprocal mass `≫_η 1`. In this second case the exceptional reciprocal mass on the relevant dyads is `O_η(ℓ^{−τc₁})`. In both cases b is odd since `(2/ℓ)=1`.

Put `G₀=b`. If `b≥ℓ^τ`, apply (2) with `w=−p/ℓ mod 4bd` and take `k=ℓs`, choosing `δ<τη/200` so `d≤B^{η/100}`. Here `(p/b)=1` by minimality and reciprocity, hence `(w/b)=−(−1/b)`. We have `s<ℓ`, `b d|x` and `−bp` a square at all prime powers of k: at ℓ by the two negative signs, and on s by (2) and minimality of ℓ. The level bound is `k≤ℓ^{1+(θ+η)(47/32+4η)}≤ℓ^{a+ε/4}` on taking η small enough. There are polynomially many such levels and they have no prime factors below a fixed power of ℓ.

If `b<ℓ^τ`, take instead `k=ℓs` for a prime `s≡−p/ℓ mod 4G₀d`; then `s≡3 mod 4`, and `(-b/s)=1` by reciprocity since `(s/b)=−(−1/b)`. For `ℓ≡3 mod 4` use the same construction with `G₀=1`, giving `s≡1 mod 4`. For `ℓ≡5 mod 8` use `G₀=2`, giving `s≡3 mod 8` since `p≡1 mod 8`, hence `(-2/s)=1`. In all cases `−pG₀` is square at ℓ. Impose in addition each nonzero digit modulo one prime in `(2ℓ^τ,4ℓ^τ]` outside `4G₀d`. Effective Linnik gives distinct s of size at most `ℓ^{.04}` eventually, so `(p/s)=1`. Omit those `s≤ℓ^{τ/2}`. This supplies polynomially many rough levels as required. The congruence uses `4G₀d`, not an lcm, even when b divides d.

At each k, take all squarefree `D|d` prime to `G₀` that are squares modulo k. The parity map on the prime factors has at most `ω(k)=O_ε(1)` sign bits, giving the count stated in §1. Then `G=G₀D` satisfies `GA|x` and `−pG` is square modulo k. In particular `−1` is generated modulo squares by G and x. This uses their combined squareclass, not an assertion that the Type II coefficient G is a nonresidue at p (it can be 1). For bounded odd ℓ and large p one can use a bounded prime `k≡−p mod 4ℓ` by Linnik. Since `(ℓ/k)=−1` by reciprocity, choose `G=1` or ℓ to make `−pG` a square there. For `ℓ=2` use `k=3`, with x even, choosing `G=1` or 2 in the same way. The remaining bounded prime inputs for `K_gen` are covered by CRTWIND Lemma 4 when `p≡1 mod 8`.

For the compact assertion take a root `4GA²r²≡−p mod k` in `1≤r<k`. Put `u=A(r+ik)` for `1≤i≤ℓ^{ε/4}`. The same lower sieve as in §2.3, now dimension one with at most one removed class at each prime (none at primes of k), gives `≫_ε ℓ^{ε/4}/log ℓ` choices with `r+ik` free of primes below `ℓ^c` for small c. Shrink c for the other assertions too. Finally set

    j=⌊(x/G+u²)/(ku)⌋,      v=jk−u,      e=(x/G−uv)/k.

Then `0≤e<u` by the root and floor, and `A|e` since `(A,k)=1`. Here `u≤ℓ^{a+ε}` and `G≤ℓ^{θ+ε}` by construction; `G u²=o(p)` with room by Burgess's least-nonresidue bound `ℓ≤p^{θ+o(1)}` (same smooth argument as above at p). Since `k≤u` on these lifts, `v≥x/(Gu)−k>u`; the bounded-ℓ fallback needs just the first root and the same floor, with k bounded. This proves the theorem.

## 4. The remaining minimum

At each constructed lift put `U=u/A`, `Y=x/(G₀d)`. Exactly

    e/A = (Y k^{-1} mod U) in [0,U),    e=0 iff U | Y.                   (5)

Thus the last question is boundedly many **large** prime-power tests, but on a prescribed Y. The global positive minimum E, if there is no mark, forces `Y k^{-1} mod U ≥ ⌈E/A⌉` simultaneously on all these different levels. The construction provides no contradiction at `E=1`. For example at `p=2521,k=11,x=633`, `G=1,u=4` is a root (`4u²+p≡0 mod 11`) but `4∤633`; in fact there is no Type II `e=0` state at `k=11` for any squarefree `G|633` by [z81 CAP_ZERO §3](../z81/CAP_ZERO.md). This illustrates the difference between a generated class and a funded divisor, not a test of the asymptotic construction.

A sharper next test is to take `d=1` and allow all initial lifts `U≤ℓ^{a+ε}` including the least positive representative, retaining the menus of different k and the roughness condition on k but **not** requiring U itself to be rough. Can one choose a level and squarefree `G|x` with `−p/G` square there so the least residual `Y k^{-1} mod U` on this enlarged family vanishes? The proof here controls a lift's prime support, not its occurrence in Y. Neither an average over p nor a pooled payment across different x would supply that occurrence.

## 5. Prescribing a divisor of a different first denominator

**Theorem (inputs in §0, ineffective).** Fix `0<η₅<.01`, take any prime `p≡1 (8)` and odd prime q with `(q/p)=−1`. For an **arbitrary** positive integer A let `Q=qA≤p^{2/5−η₅}` be sufficiently large in terms of η₅ alone, uniformly in p (ineffective by Siegel). There are `≥Q^{1/2+η₅−o(1)}` distinct integers C, all in the short interval

    p/(4Q) < C ≤ p/(4Q) + Q^{1/2+η₅}/4,          K=4QC−p,             (6)

with compact Type I states at coefficient q and secondary `K=L_u` such that

    u=A U,   0≤e=A(C mod U)<u,   1≤U<K/2,   K | 1+4q A² U².        (7)

K is squarefree with no prime below `Q^{c₅}`, for some `c₅=c₅(η₅)>0`, and `K=Q^{3/2+η₅−o(1)}`. Both K and the new primary t are prime to Q. The cost e is `< A Q^{3/2+η₅}/2`; this guarantees a strict drop only from costs above that threshold, **not from the donors below**.

Compare REMDESC §17 on a balanced form, cost `A³ q^{3/2}(Aq)^{o(1)}` for A odd and `(A,q)=1`, with `A³ q^{5/2}(Aq)^{o(1)}≪p`. The ratio of old to new power bounds is `A^{1/2−η₅}q^{−η₅}`. This gives a power gain only for sufficiently large A relative to q; the earlier result for small A is not superseded, and there one may prescribe the form. Here the 2- and q-parts of A are unrestricted. We adapt LIULIFT's varying-form proof of (20), **outside the scope reviewed there**: its theorem G used the least nonresidue q, specially chosen large rough A coprime to `2q` and a box of side `<A`, and did not give compactness at that height. REMDESC §17 already allowed an arbitrary odd prime nonresidue, but with the stated restriction on A. Below we explain the class-count and odd-prime Fourier interfaces and treat the dyadic and ramified cases afresh.

**Application (ineffective).** For a Type II donor write `T=kGu` using the old u. We choose Q divisible by T, so `T|x′=(p+K)/4`. In (1), large ℓ is odd and forces `p≡1 (8)` since `p≡1 (4)` and 2 is a residue. Take `Q=T`, `q=ℓ|k`; `Q≤ℓ^{2a+θ+3ε}` and `θ(2a+θ+.03)<.399`, so by Burgess we can take `η₅=.0005` eventually. With old `j₀=(u+v)/k`, the identity `C=(p+K)/(4Q)` merely restates as

    C = j₀ − u/k + e_old/u − 1/(4Gu) + K/(4Q).                     (8)

This follows from `p=4Guv+(4Ge_old−1)k` and uses the old u. No level is required to remain in a slot; K is necessarily different from k.

For **every constructed start** of BANK §8 (`0<ε<.01` there), `T≤p^{2θ+3ε}`. In its large-ℓ branch a prime nonresidue q divides k; take `Q=T`. In its small-ℓ branch take `q=ℓ≤p^{ε/(10H₀)}`, `Q=lcm(T,q)` instead. Thus `Q≤p^{2θ+.031}`. If Q is below `p^{.1}`, take a multiple in `[p^{.1},2p^{.1}]` to ensure growth. In both branches `T|x′`, without assuming T odd. More generally Q can be a common multiple of many such T if it still fits the bound and has an eligible prime.

**Cost comparison.** The donor provides only a choice of Q and q. Always `e_old<u_old≤T≤Q`, whereas the new upper threshold is `Q^{5/2+η₅}/(2q)>Q` for Q large. For (1) the respective upper exponents in ℓ are `a+ε` and `(2a+θ+3ε)(5/2+η₅)−1` (limits `1.22271…` and about `5.49` as the slacks vanish). For BANK with `η₅=.0005` the threshold is at most `p^{.836}/q` eventually, against donor cost `<p^{θ+ε}`. These comparisons concern bounds, not a lower bound on the actual new e. Divisibility in x′ neither advances `u_old|x/G` in the old x nor settles `U|C` in the new row.

### 5.1. Split values in the short interval

Set `Y=Q^{3/2+η₅}`. We show that `≥(Y/Q)Q^{−o(1)}` squarefree values `K∈[Y Q^{−o(1)},Y]` in the class `−p mod 4Q` have the stated roughness and support only primes split for `−q`.

Use the balanced class count of REMDESC §17 and LIULIFT §10.1. It applies to **any** such q: for determinant q there are `q^{1/2} Q^{−o(1)}` or more primitive proper classes of discriminant `−4q` compatible with `−p mod 4q`, with reduced integral symmetric matrix M of eigenvalues `q^{1/2}Q^{o(1)}`. Indeed for `q≡3 mod 4` all classes work; for `q≡1 mod 4` take the genus representing odd units `3 mod 4`. An odd unit diagonal m has `(-q/m)=1`, so its sign modulo q is `(-p/q)` in the indicated cases. The count uses Siegel and discards minima `<q^{1/2−ξ}` by the root bound there; for bounded q one class with bounded constants suffices. Fix η₅, then `c₅` sufficiently small for the sieve below. **After** `c₅`, take ξ arbitrarily small and the Siegel loss exponent smaller still, say `ξ/2`. This leaves `≫q^{1/2−ξ/2}` classes for large q, with eigenvalues between constant multiples of `q^{1/2±ξ}`. Let ξ tend to zero through fixed choices, increasing the ineffective Q threshold at each step. The subpower losses can thus be taken uniformly in Q, with combined exponent smaller than `c₅/2` in the square removal.

Write `F(z)=zᵀ M z`, `B=adj M`. Choose `F(w)≡−p mod q`, `w=Bθ₀` integral with `θ₀∈[0,1)²` by translation. On the box `z∈(L,2L]²` of integer vectors put

    L=⌊√(Y/(1000 q ‖M‖))⌋=A^{3/4} Q^{η₅/2+o(1)},
    K=F(w+Bz),   H(z)=(K+p)/q=zᵀ B z +2wᵀ z +(F(w)+p)/q.

The threshold includes `L≥1` even for `A=1` (then `q^{η₅−2ξ}≫1` with room). Here `K=q(z+θ₀)ᵀ B(z+θ₀)` is in the asserted size range. Put `N=4A` and impose `H≡0 mod N`. The set V of allowed z modulo N has size `N Q^{o(1)}` (both bounds) and unnormalized Fourier transform

    |V̂(h)| ≤ N^{1/2} Q^{o(1)} (N,h₁,h₂)^{1/2}.                       (9)

At odd primes away from q this is precisely the nonsingular unit-target binary estimate of LIULIFT §10.2: invert the affine substitution, insert additive orthogonality and complete two squares, leaving Kloosterman sums with one unit argument. We check the two extra local cases.

* At `2^j`, `B` is invertible. Primitivity guarantees an odd diagonal entry, since the middle coefficient is even. Diagonalize F with odd entries m,n; at least one is `3 mod 4` by compatibility. For `j≥3`, choose the other coordinate even in a class modulo 4 making the remaining odd square target `1 mod 8` after division by the coefficient. It has four square roots at every such j. Conversely one coordinate must be odd, giving `O(2^j)` pairs; small j follow directly. For the Fourier bound decompose the additive orthogonality variable by valuation i. The zero variable contributes only at zero local frequency. For `i<j` both frequencies must be divisible by `2^i`; on lowering to `2^{j−i}` there is an overall factor `2^i` times the corresponding normalized sum over odd additive variables. For `j−i≥4` the two quadratic sums vanish unless the lowered frequencies are even, by half-period translation. Completing squares leaves the product of two zero-frequency Gauss sums divided by `2^{j−i}`, a bounded factor depending on the odd variable only modulo 8, times the Kloosterman phase. Expanding that factor on the eight classes shifts the unit argument by multiples of `2^{j−i−3}`, keeping it odd. Weil–Estermann gives `O((j+1)2^{(j−i)/2})` before restoring `2^i`; smaller moduli cost a constant. Summing proves (9) locally.
* At `q^j` the reduction of B has rank one and w is outside its image since `F(w)` is a unit. In coordinates diagonalizing B, the equation is `H(x,y)=m x²+q n y²+2a x+2b y+c=0` with m,n,b units. Thus y is a unique function of x by lifting, and modulo q this function is quadratic with unit leading term. For a primitive frequency `(r,s)` the phase `f(x)=r x+s y(x)` has either no stationary class (`q|s`) or exactly one modulo every power of q: implicit differentiation gives `y″` a unit, since `q` is odd and `H_y` a unit. At `j=1` use the quadratic Gauss bound. At `j=2h` sum on classes modulo `q^h`; only the stationary class can contribute, costing `q^h`. At `j=2h+1≥3` the same grouping forces stationarity modulo `q^h` by translation by `q^{h+1}`. On that class the expansion at steps `q^h` leaves a quadratic Gauss sum modulo q repeated `q^h` times, since `3h≥2h+1`. The Taylor expansion to order two is valid by substitution into H and inversion of `H_y`, with remainder divisible by the cube of the step. This gives `q^{j/2}`; lowering a common frequency divisor `q^i` costs `q^i` copies, as required.

By CRT this proves (9). For squarefree `m≤Q^{η₅/10}` prime to `2Q`, impose also `m|K`. Exactly as in LIULIFT (22), the count per class is

    L² |V|/N² · ∏_{l|m} σ(l) + O(m^{1+o(1)} N^{1/2} (1+L/N) Q^{o(1)}),

with `σ(l)=(2l−1)/l²` or `1/l²` according as `−q` splits or not. Indeed there are `≤m 2^{ω(m)}` allowed residue pairs modulo m; apply (9) on each pair of progressions. For divisor `f|N` the normalized absolute Fourier mass of nonzero frequency pairs divisible by f is `≪log²(2N)(1+L/N)/f` by geometric summation (use progression **indices**, of lengths `L/m+O(1)`). The factor `1+L/N` allows `L≥N`. Zero-frequency floor errors `≪(1+L/N)Q^{o(1)}` per pair also fit. At level `D₅=Q^{η₅/10}` the summed errors are `≪D₅^{2+o(1)} N^{1/2}(1+L/N) Q^{o(1)}` by summing `m^{1+o(1)}`. Relative to `L²/N` this is `≪Q^{−3η₅/10+o(1)}` even in the worse regime, since `N^{3/2}/L²=Q^{−η₅+o(1)}` and `N^{1/2}/L≤Q^{−η₅/2+o(1)}`. Apply the dimension-two lower fundamental lemma as in §2.3 through `Q^{c₅}` with sufficiently small `c₅`.

The remaining steps of LIULIFT §10.2 are unchanged: multiplicity of a K across **all** classes is `Q^{o(1)}` by completing primitive vectors to bases (inner product a root of `−q mod K`, bounded automorphisms) and summing over square divisors for imprimitive vectors. Hence at least `q^{1/2} L²/N · Q^{−o(1)}=(Y/Q)Q^{−o(1)}` distinct K survive. Squares of primes above `Q^{c₅}` through `Y^{1/3}` cost `O(Y/(Q Q^{c₅})+Y^{1/3})` by progression counting. For larger squares write `K=n l²` with `n≤Y^{1/3}`; at most `Q^{o(1)}` classes for l modulo `4Q` per n cost `Q^{o(1)}(Y^{1/3}+Y^{2/3}/Q)`. Both losses save a power since `Y>Q^{3/2}` by a power. A squarefree represented K cannot have an inert prime factor, as required.

### 5.2. The new cost and the obstruction to iteration

Take `0<U<K/2` solving `4q A² U²≡−1 mod K`. Put `u=A U`, `t=(1+4q u²)/K`, `j=⌊C/U⌋`, `v=jt−u`, `e=A(C−jU)`. Then `t≡3 mod 4`, `4q(uv+te)=pt+1` and `L_u=K=4q(ju+e)−p`. Since `QK≤Q^{5/2+η₅}=o(p)` under the hypothesis, `p>K+4q u` and `jt>2u`. This proves (7); `Kt≡1 mod Q` gives both coprimalities. In particular only a new test `U|C` is unpaid on this lift.

No cost drop from the stated donors is guaranteed, and there is no iteration as-is: even the analogous product `K q u=K Q U≥Q^{5/2+η₅−o(1)}` can exceed the allowed range. Nor does (6) make the new trials independent. The useful reduction is that one can now test short **consecutive** quotient candidates in (8), with a `Q^{−o(1)}` fraction admitting compact partial payment, rather than trying to preserve one of the donor's three labels. What is missing is a choice of the new root dividing that same quotient, or a further move reducing cost below (7). No proof or disproof of ordinary ES follows.

### 5.3. Erasing all label contacts with noncompact lifts

For `Q≥p^τ` with any fixed `τ>0` and any prescribed `1≤R≤p^β` (β fixed), one can even make **all three slots** of the new state coprime to R. Keep (6), the squarefree rough K, `A|u,e` and the same count up to `Q^{o(1)}`, replacing the least lift and least remainder requirements in (7) by `u,e≤A Q^{3/2+η₅+o(1)}`. In the applications take R the product of the three old labels (`<4p⁵` in II by REMDESC §2) and, when needed, replace Q by a multiple in `[p^{.1},2p^{.1}]` for this variant. The exact quotient centering (8) was for `Q=kGu` only.

Indeed first discard K sharing a prime with R. Only `O_{β,τ,η₅}(1)` such primes exceed `Q^{c₅}` and each costs `O(Y/(Q Q^{c₅})+1)` by progression counting; primes of `2Q` never intervene. Write `U=r+iK` with r the small root in §5.2. To make `t=(1+4q A² U²)/K` coprime to R, forbid at most two classes of i at each odd prime of R; none at 2. At a prime dividing `qA` the numerator is a unit, elsewhere it is quadratic with unit leading term. Thus a nonnegative `i≤p^{o(1)}` works: inclusion–exclusion costs `≤3^{ω(R)}` against surviving density `≥3^{−ω(R)}`. Put `u=A U`. With `j=⌊C/U⌋−h`, `v=jt−u` and `e=A(C−jU)` the last slot is

    L_v=K−8qju+4qj²t.

Its constant term in j is a unit at every prime of R, and it is odd. Avoiding at most two classes per odd prime again takes nonnegative `h≤p^{o(1)}`. These are allowed nonminimal lifts in REMDESC §1, **not** a compactness or reoptimization claim: `i≥1` gives `U>K`, and `h≥1` gives `e≥u`. We have `e<(h+1)u` and `p>K+4q(h+1)u` by the fixed power margin in §5.2, hence `jt>2u` as before. This proves the simultaneous disjointness with the asserted cost. It deliberately gives up the old label graph; no assertion that a plateau in that graph is escapable is intended.
