# PRUNE — two different costs of keeping a large cofactor

## §0

Result: At `p+V=mD`, `V=4g t²`, `g=1,2`, the drift `k=nD+c` can pay with **at most `m|V−c|` of D anywhere in its denominator lcm** when `c≠V` (§1). For actual retention of D with `log m≤L(t)`, the test `Σ=∑ L(t)/t²` is sharp only in this sense: finite Σ gives a positive lower proportion of primes `p≡1 (840)` with no retention (not necessarily most); infinite Σ gives retention at almost every such prime by finite truncation from CRT measure (§§4–5).

Result: Even **without** lcm retention, a positive lower proportion of primes `p≡1 (840)` jointly defeat all `0<|c|≤V^α`, `α<1/4` (Type I alone `<1/3`), and the convergent side of the series test. For normalized `m≤V^(.5+β)` or `m≥V^(1−β)` with `α+β<.5` the exclusion is unconditional up to this line; in particular this reaches **every `α<1/2` on subproducts of ANCHOR §1's tag primes and FUSE neighbours at `X=(log p)^1000`** (§2.4). CONDITIONAL as below it reaches every `α<1/2` for unrestricted m within the cutoff. At the square-root scale negative drift already works on a density-one set, even with a sign-capable m at `|c|≤3√V` (§§2–3).

Label: PROVED relative to [OPPOSITE](../z134/OPPOSITE.md) §1, [COMPANION](../z134/COMPANION.md) §§1–7 (especially (9) with its exceptional set and §7’s large-k count), CRT, quadratic reciprocity, fixed-AP PNT and Mertens, Brun–Titchmarsh, Shiu’s multiplicative mean bound in progressions (Thm 1), divisor bounds and quadratic ideal factorization and units. Only the unrestricted-m upgrade to `α<1/2` is CONDITIONAL on rational-point truncated Vojta (Hu Thm 2.1 = OAI26 Thm A at `K=ℚ, r=1`) and Hu’s unrefereed deduction of Thm 2.2, via the campaign’s own signed all-numerators [HU §4 Extension S](../z108/HU.md#4-the-theorem-we-can-state-and-es-relevance). S is not Hu’s statement. External Lean checks do not replace an audit of the statement match or of the deduction. Ineffective, internal only; no priority claim.

Scope: §1 fixes the prime; §§2–6 test **universality of these methods**, using dyadic primes `P<p≤2P`, `p≡1 (840)`. Drift uses `V≤P^.001, m≤P^.19`; retention uses `V,m≤P^δ` with `0<δ<.001` from COMPANION. The series test assumes L eventually nondecreasing. §6 contrasts arbitrary even V; the companion branch requires `4|V`, leaving only local tests at `V≡2 mod 4` outside COMPANION’s exceptional set. No supply at every prescribed p, no ES conclusion. No exclusion for `c=0`, arbitrarily large parameters, or payments unrelated to the two tests.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_PRUNE_OPUS.md) `6b9c8ae75` on `39fd9aa6b`, ACCEPT-WITH-FIXES. Hand-checked §§1–6, including OPPOSITE’s debt-one interface, the two signed reductions, ANCHOR sizes, COMPANION interface, CRT tails and second moment; §7 F1 only. Replayed 5 §3, 53 §5 and 22 §6 constructions, 29,851 I and 9,454 II small-row kills and §4.1’s small companion controls, including the `V≡2 mod 4` gap fixed below. Not an independent audit of general-debt OPPOSITE, COMPANION internals including its large-k count, HU S/Vojta, analytic input theorems, constants, onset, F2–4 or priority. Post-review fixes not independently re-audited.

Triage: BARRIER-SCOPED (affine drift and lcm retention of sparse shifts).

STATUS delta: none.

## 1. Exit at the prescribed prime

Take p a sufficiently large prime in the six Mordell classes, `P<p≤2P`, and

    p+V=mD,   2≤V≤P^.001 even,   m≤P^.19,
    k=nD+c=4x−p,   n>0,  |c|≤P^.001,   p/4<x≤3p/4.

All parameters integral. Divide m,n by their gcd and multiply D by it; keep the same names below. Write `A=nV+mc`, so `mk=np+A`. **Payment** means two more positive unit fractions complete `1/x` to `4/p`. The exact tests are

    I:   A>0,   b=(m+n)/A integral,   4mn | bp+1;
    II:  n=1,   A=4F d²,   m+1=4F d e   for positive F,d,e.           (1)

These are a specialization of OPPOSITE §1, not a way to force either dividend. Indeed `n≤3m`, `k≫np/m`, `|A|≪mP^.001`. Its guard (5′) at debt one holds since the left side is `≪m⁴ P^.002=o(p/m)`. The same specialization works in its original subpower V, `|c|` range with `m≤p^(1/5−ε)` for fixed `ε>0`.

For I the inverse requires `nA|x` and `A|m+n`. Since `4mx=A(bp+1)`, this is the first row. Take `G=x/(nA)`, giving the triple `x,pGnm,GAm`. In II even row (5b) forces `n=1`: `4nGv|(m+n)` there. Swap the two legs as necessary; both rows reduce to (1). Conversely `x=Fd(ek−d)` gives the triple `x,pFde,pF(ek−d)e`. To account for **each** triple, start with the coprime legs obtained by reducing the ratio of the two remaining denominators as in OPPOSITE §1. In I the legs after removing the p-factor are `nQ,AQ` for a positive integer Q, so `Q=1`. Thus the quotient h in OPPOSITE (1) is m in I, e in II (after the possible swap). Hence the denominator lcm divides `pxh`. As `h≤m`, `(p,D)=1`, D odd and `4x≡c−V mod D`, for `c≠V` we have

    gcd(D, denominator lcm) ≤ |c−V| gcd(D,h) ≤ m |c−V|.             (2)

This also bounds overlap for the original D by the original right side. Thus closeness to `nD` in the level does **not** amount to keeping most of D. At `c=V` use OPPOSITE §2 instead.

## 2. Drifts which actually release D

Henceforth `V=4g t²`, `g∈{1,2}`, `t≥1`. Write `s=−c`, and consider `1≤|s|≤V^α`, `0≤α<1/2`. In this section **do not require retention**, or any sign or squarefreeness restriction on m. The claim is that a positive lower proportion of the primes in §0 miss **all** payments (1) in this range, for both g, under any of these rules:

* Type I with `α<1/3`; Type II with `α<1/4` (the cutoffs can differ).
* CONDITIONAL as in §0: both types with any `α<1/2`.

These misses may be imposed together with all of §4's exclusions. All the upper bounds count possible arithmetic labels, not solutions with a previously chosen coefficient.

### 2.1 The probability test

Use compatible independent uniform prime-adic units for p, conditioned on `1 mod 840` (CRT measure). We also want bounds uniform under conditioning further on p being a square modulo every odd prime through an arbitrarily large fixed T. A given admissible I row costs at most `(mn)^{−1+o(1)}`: it fixes p mod `4mn`, and the conditioning costs at most `φ(840)·2^ω(4mn)`. II fixes p mod m via `p≡−A`, at cost `m^{−1+o(1)}`. For the actual primes **without** the extra conditioning the same upper bounds hold by Brun–Titchmarsh (`4mn≪P^.38`) and fixed-AP PNT. All conditions used for these costs are reduced or impossible. The `o(1)` losses here and below allow arbitrarily small fixed positive powers with corresponding constants.

Every fixed row is killed for T large. In I, `b≡3 mod 4`, and `bp≡−1 mod 4mn` would give `(r/b)=(−b/r)=1` for every odd prime `r|mn`; if `2|mn` then `b≡7 mod 8` as well. This contradicts `(mn/b)=−1` from `m≡−n mod b`, `(b,mn)=1`. In II, `m≡3 mod 4`, `p≡−4F d² mod m` gives `(−F/m)=1` under square conditioning, whereas `(F/m)=1` by `m≡−1 mod 4F` and reciprocity. Thus it suffices to show summability of the costs. Indeed conditional CRT tails then tend to zero uniformly in T. Fix T making the conditional union small, then take a **new**, sufficiently large finite truncation so the unconditioned prime tail is smaller than the surviving CRT mass. On the finite events use fixed-AP PNT. This argument also applies to the joint exclusion in §4.

### 2.2 Type I: use both sides of the determinant

Here `s>0` by OPPOSITE (or `A≤(m+n)/3`),

    nV=ms+A,    m=Ab−n,    n(V+s)=A(1+bs),   A|V+s.                (3)

Indeed `(A,n)=1`, hence also `(s,n)=1`. In dyads `V≍H`, `s≍S`, we have `m≍nH/S` by `A≤(m+n)/3`. Per n each label costs `≪S/(n²H)·(nH)^{o(1)}`.

For each n, at most `H^{1/2+o(1)} S` labels occur by fixing V,s and using `A|V+s`. Use this for `n>H`. For `n≤H` split at `B=√(nH/S)`.

* If `b≤B`, fix s,b. We need `a=(1+bs)/n` integral and `4g t²≡−s mod a`, yielding `H^o(1)` residue classes since `(a,s)=1` (if a has a common prime with `4g`, none). Each t determines A,m. Summing `1+√H/a` gives `≪H^o(1)(S B+n√H)`.
* Otherwise `A≪nH/(BS)`. Fix s,A. We need `4ng t²≡A−ns mod As`. Since `(n,As)=1` and `(A−ns,As)≤(A,s)²`, there are `≪H^o(1)(A,s)` roots modulo `As`, by the prime-power square-root count (the coefficient `4g≤8` costs only a constant). Each t determines m,b. Summing `(A,s)(1+√H/(As))` gives `≪H^o(1)(nH/B+√H)` by expanding the gcd over common divisors.

Multiplying by the costs and summing n gives `≪H^o(1) S^{3/2}/√H` including the tail. This is dyadically summable for `α<1/3`.

**Conditional improvement.** For fixed n,V the entire list in (3) injects into the signed all-numerators problem at denominator `nV`:

    b/(nV) = 1/(As) + 1/(AV) − 1/(nsV).                             (4)

Indeed A,s are recovered from the last two denominators. No cancellation: `A=nV` is impossible and `A=ns` forces `n=1`, `V=b s²`, impossible for `b≡3 mod 4` and `V=4g t²`. Thus, CONDITIONAL as in §0, the campaign’s HU §4 Extension S at the fixed, not necessarily reduced denominator `nV` counts all numerators b together and bounds the list by `(nV)^o(1)`, giving total dyadic cost `≪H^o(1) S/√H`.

### 2.3 Type II: a small m can mean near cancellation

Now `A=V−ms`,

    V+s=4F d(d+es),       0<d+es,      C=(m+1)²/(4A)=F e².         (5)

For fixed V,s there are `H^o(1)` choices: `4F d|V+s`, then e follows. In particular `m≪H²`. Use dyads `V≍H`, `|s|≍S`, `m≍M`; in total there are `≪H^{1/2+o(1)} S` labels. For `M≥H/(16S)` this suffices at `α<1/4` after weighting by `M^{−1+o(1)}` (take the dyads `[H,2H)`, etc.).

For smaller M we have `A≍H` but **not** `M≍H/S`. Here `C≪M²/H` and

    (m+1+2Cs)²−16g C t²=4Cs(Cs+1).                                 (6)

The right side cannot vanish: `C=1,s=−1` would imply `V=(2d−1)²` by (5). For fixed C,s the number of `(m,t)` is `H^o(1)`: factor a difference of squares for square `gC`; otherwise count principal ideals of the indicated nonzero norm in the real quadratic field, then units. There are at most divisor-many ideals up to a fixed divisor-function power by at most two primes above each prime, and only `O(log H)` generators in the two polynomial embedding bounds, by the absolute lower bound on a real quadratic unit greater than one (as in COMPANION §4). Given m,t the remaining choices are divisor-bounded by (5). The dyadic cost is therefore

    ≪ H^o(1) min(√H S/M, M S/H) ≤ H^o(1) S/H^(1/4).

**Conditional improvement.** At fixed V, (5) gives

    4F/V = 1/[d(d+es)] + 1/(deV) − 1/[eV(d+es)].                   (7)

The three pair products determine the positive `d,e,d+es` and hence s. Cancellation needs `es=0` or `d=eV`; the latter in (5) implies `1=4F e² V` since `V+s>0`. Thus, CONDITIONAL as in §0, the campaign’s HU §4 Extension S at fixed, not necessarily reduced denominator V counts all numerators `4F` together and allows just `H^o(1)` choices per V. For `M≥H/(16S)` the cost is now `≪H^o(1) S/√H`. For smaller M combine with (6) to get `≪H^o(1) min(√H/M,M S/H)≤H^o(1)√S/H^(1/4)`. Both are summable for `α<1/2`. This finishes §2.

### 2.4 Unconditional square-root boundary for subproducts

For fixed `α,β≥0` with `α+β<1/2`, the same joint exclusion holds **unconditionally** in both types at `1≤|s|≤V^α` for all normalized

    m≤V^(.5+β)     or     m≥V^(1−β).                              (B)

In the first range I is impossible at large V since `m≫nH/S`; in II we have `M≪H^(.5+β)=o(H/S)`, so the Pell bound in §2.3 gives `≪H^{α+β−.5+o(1)}`. In the second range, II costs at most this by the trivial `H^{1/2+o(1)} S` count. In I use the same trivial count per n, `m^{−1+o(1)}≤H^{−1+β+o(1)}` and sum `n^{−1+o(1)}` for `n≤H`, keeping the previous tail for `n>H`. This proves summability without (4) or (7). For **any** lower cutoff `V≥V₀(P)→∞`, the resulting exclusion holds at almost every prime in §0, by the unconditioned tails alone.

Apply this to subproducts of [ANCHOR](../z134/ANCHOR.md) §1’s tag primes and [FUSE](../z133/FUSE.md) neighbours at ANCHOR's scales `X=(log p)^1000`, `X<b<2X`, `t=b/(4g)`. Only the sizes enter: `P_tag=X^o(1)` by the definition of J and the tag interval, and `32X/P_tag<q≤64X/P_tag` for prime neighbours. We use no GRH, ERH or tag hypothesis from either note. For m **any subproduct of tags and neighbours** within §1's cutoff, normalization leaves such a subproduct. Since `V≍X²`, with at most one neighbour left its size is `≤V^(.5+o(1))`; with at least two, `≥V^(1−o(1))`. Thus (B) applies for every fixed `α<1/2`, taking a small positive β. This is a prime-population exclusion, not an incidence estimate conditional on a rare large bank. Extra factors in the middle size range would change the argument.

**At the prescribed p** there is also an absolute count: at most `X^{2α+o(1)}` distinct edges `(b,q)` can pay this way with **q the only neighbour in the normalized m**, even allowing any subproduct of the tags. Indeed I is impossible, `C≪M²/H=O(1)` in II since `m≤64X`, `H≍X²`, `|s|≪X^{2α}` and (6) leaves only `X^o(1)` pairs `(m,t)` per C,s. Each such pair determines b for fixed g and identifies q (the unique prime factor larger than the entire tag product). This does not count all edges incident to a b with one such payment, nor rule out even a single success.

## 3. The critical negative drift is different

For **each** fixed `η>0`, almost every prime in §0 admits (1) I with `0<s≤η√V`, even at `g=n=1`. For `η=3` one can additionally have prime m with `−m` a unit square modulo `4V` but `m≢−1 mod 4t`. These statements are only sharpness tests, not prescribed-prime lower bounds.

At the given p, try a factor `m=rq|p+64` with q an odd prime, `r=1` or an odd prime `>7` different from q, satisfying

    rq≡191 mod 256,   q≡−8 mod r.

Put `t=q+4`, `V=4t²`, `s=4(q+8)/r`. Then `V=64+ms`, `s/√V→2/r` as q grows for fixed r. With `b=(m+1)/64≡3 mod 4`, `4m|bp+1`, and `k=D−s=(p+64)/m` pays at sufficiently large p for these fixed parameters. For `r=1`, `−q≡4 mod t` and `−q≡1 mod 8`; Hensel at odd primes and the dyadic criterion give the stated sign capability. This need not be a veto on the **other** factors of `p+V`.

For the sign assertion take `r=1`. For smaller η use arbitrarily many distinct possible primes `r>2/η`, `r>7`. In CRT measure almost surely one divides `p+64`, since the sum of `1/(r−1)` diverges. For each fixed r there are almost surely arbitrarily large q of the required reduced class modulo `256r` dividing `p+64`, by the same independence and Mertens in a fixed progression. This joint event uses only countably many r. Approximate the union by finitely many pairs to any required accuracy and apply fixed-AP PNT; the size bounds of §1 then hold. No conclusion that such a pair must occur at an arbitrary p: in particular the construction asks for divisors of the **fixed** `p+64`.

## 4. What if most of the shift must really survive?

Fix `δ>0` as in COMPANION §6, and a finite-valued nonnegative eventually nondecreasing function L on the positive integers. Allow any ES solution, with any k. Test whether, for **some**

    g=1 or 2,   V=4g t²≤P^δ,   m|p+V,   m≤P^δ,   log m≤L(t),

the entire `D=(p+V)/m` divides its denominator lcm. Equivalently, one can throw away up to the stated budget **after** taking the gcd of the shift with the lcm. Define

    Σ = ∑_{t≥1} L(t)/t².

* For finite Σ there is a positive lower proportion of primes in §0 with **no** such retention, simultaneously with the misses of §2. This includes, e.g., `L(t)=t/log^{1+ε}(2t)`, ε fixed positive.
* For infinite Σ almost every prime in §0 passes, even with `g=1` and D in the sole p-free denominator of a Type II solution. In particular `L(t)=t/log(2t)` suffices in prime probability.

Neither is a statement about retaining a divisor of a previously specified D when the **total** loss from the full shift may exceed the bounds. Monotonicity is only used for the series comparison and dyadic sums. We first prove the exclusion.

### 4.1 The companion exception (`4|V` only) cannot fill the gaps

By COMPANION §6 (9), off `O(P^.51)` primes we need only test

* a divisor `d|p+V`, `d≤min(P^δ, exp L(t))`, in one of `−1,−p mod 4V`; or
* `4|V`, `V<k<p`, `k≡3 mod 4`, `k|p²−V²`, `4V(k−V)|(p+k)²`.

In the first row d replaces m since the original test uses a divisor of m. In the second we **drop** `k|m(p−V)`, so the exclusion of this bypass will in fact be uniform in the pruning budget. The large-k proof of COMPANION §7 uses only the remaining conditions (`k|p²+V(k−V)`), giving `≪P^(.96+o(1))` primes for `k>P^.19`.

For smaller k repeat §7's sum with any local square root of `V²` instead of V: there are at most `2^ω(k)` since `(k,V)=1`. With `j=k−V` and `C(a)=∏_{r^e∥a}r^⌈e/2⌉` over prime powers, the other congruence is `p≡−k mod 2C(V)C(j)`, relatively prime in modulus to k. The CRT mass for `K≤k<2K` is at most

    K^{−1+o(1)} (∑_{a≤2K} 1/C(a))² ≤ K^{−1+o(1)}

since `a=f u²` with f squarefree gives `C(a)=fu`. Extra square conditioning as in §2.1 costs at most `2^ω(2kVj)=K^o(1)`. For actual primes without extra conditioning use Brun–Titchmarsh at modulus `≪K³`. Each fixed event is killed for T large by the same sign as in COMPANION §7: write `Vj/4=F w²` with F squarefree. Then `F|x=(p+k)/4`, `k|p²+4F w²`, `(k,2Fw)=1`, so `(−F/k)=1`. But `(r/k)=(−k/r)=(p/r)=1` for every odd `r|F`, and `2|F` gives `k≡7 mod 8`. This is a contradiction.

### 4.2 The two local rows under square conditioning

Put `l=4V`, `D₀=exp L(t)`. Necessarily `(d,l)=1`. Both rows require `p≡−V mod d`. Its cost in §2.1's conditioned CRT law is at most a constant times `w(d)/φ(d)`, where the multiplicative weight w has values at odd prime powers `q^a`

    w(q^a)=1+ (−g/q)    if q≤T,       w(q^a)=1   otherwise,

and value 1 at powers of 2. Indeed the extra cost or exclusion at a first digit follows from `V=4g t²`. One may first impose the square digits at **all** odd primes through T and `p≡1 (8)`, then impose `p≡1 (840)` at bounded additional cost. At the second row there is also `p≡−d mod l`; prior to the 840 restriction its cost is some function `B(−d)` of that unit class with `∑_{u mod l} B(u)=1` and `B(u)≤l^{−1+o(1)}` uniformly in T. The two moduli are coprime.

Here and in §5 we use Shiu's theorem in the simple form of [JUGULAR_COVER](../z80/JUGULAR_COVER.md) proof of Theorem J: on a dyad of scale X above `l²`, in any reduced class mod l, a nonnegative multiplicative f with uniformly bounded prime-power values and uniform `f(n)≪_ε n^ε` has sum

    ≪ X/(φ(l) log X) exp(∑_{q≤2X prime} f(q)/q).

For `f(d)=w(d)d/φ(d)` the exponential is `≪log X` uniformly in T by Mertens for the two fixed nonprincipal characters at `−1,−2`. Thus in each class the sum of `w(d)/φ(d)` for `l²<d≤D₀` is `≪L(t)/φ(l)`. Sum against B in the second row. For `d≤l²`, the first row starts at `l−1`; direct harmonic summation in that class costs `l^{−1+o(1)}`. In the second use the bound for B and sum over **all** such d with the same result. Hence the total per t,g is

    ≪ l^{−1+o(1)} + L(t)/φ(l).                                      (8)

For actual primes without the extra conditioning use the same estimate with `w=1`, by Brun–Titchmarsh at moduli d or `dl≪P^{2δ}`. On dyads `[U,2U)` the sum of `t/φ(t)` is `O(U)` by the Euler product for the mean, so (8) is summable by dyadic condensation when Σ is finite. Each fixed event dies under the conditioning: every `q|d` must have `(−g/q)=1`, but `d≡−1` or `−p mod l` gives the character value `−1` since `p≡1 mod 8`. The finite-truncation argument of §2.1 proves the asserted **joint** positive lower proportion. In particular the companion bypass can be absent on that set even **without** any bound `log m≤L(t)`.

## 5. Divergence: retaining D already in the first slot

This direction needs no Vojta or retention inverse. Use only `g=1`, `l_t=16t²`, and

    d≡−1 mod l_t,      d|p+4t².                                    (9)

Taking `m=d` pays in II with `D|x` by COMPANION §6's first construction (`k=4t²+D`). It suffices to prove that (9) with `log d≤L(t)` holds almost surely in CRT measure: approximate the union by finitely many events and use fixed-AP PNT, as in §3. The lower bound comes from **composite** d too; summing only over primes would lose the scale.

For dyadic `U=2^i` put `R_U=min(L(U),U)`. Keep only dyads with `R_U≥√U`. Then `∑ R_U/U=∞` by condensation, truncating first at U (either infinitely many terms reach one, or eventually none do). Fix a prime cutoff `Q≥7` and put `κ=∏_{q≤Q prime}(1−1/q)`. In each retained dyad take `U≤t<2U` and

    exp(R_U/2)<d≤exp R_U,   d≡−1 mod l_t,   d without prime factors ≤Q.

The tests `p≡−4t² mod d` are independent of **all** data at primes through Q. Let Z count the tests passed over any finite set of such dyads starting sufficiently far out depending on Q, and `B=∑ R_U/U` over them. With absolute implied constants,

    E Z ≫ κ B,         E Z² ≪ B + κ² B².                             (10)

Indeed per t the first moment is at least the sum of `1/d` on the list, which is `≫κ R_U/l_t` by the ordinary harmonic sum in the progression with finitely many primes removed. More explicitly the density factor is `∏_{q≤Q, q∤l_t}(1−1/q)≥κ`; inclusion-exclusion has error `O_Q(exp(−R_U/2))` after reciprocal weighting. We prove the second bound next.

### Same t

For d and another modulus e write `h=(d,e)`, `d=ha`, `e=hb`. The joint probability is at most `1/(φ(h)φ(a)φ(b))` by `lcm(d,e)=hab` and coprimality with 840. Now drop roughness in this upper sum. Write `l=l_t`, `R=R_U`, and let `r_h` be the least positive class `−1/h mod l` for `(h,l)=1`. For any unit `1≤r<l`,

    ∑_{a≤exp R, a≡r mod l} 1/φ(a) ≪ 1/φ(r) + R/φ(l).

Indeed up through `l²` the noninitial terms cost `l^{−1+o(1)}` and beyond use §4.2 with `w=1`. Thus the same-t second moment is

    ≪ ∑_{h≤exp R,(h,l)=1} (1/φ(r_h)+R/φ(l))² / φ(h)
    ≪ R³/φ(l)² + R/φ(l) + l^{−1+o(1)}.

For the square of the constant term use `∑_{h≤exp R}1/φ(h)≪R`; for the other square group by `r_h=r`, then apply the same progression estimate to h with initial term `r_r`. Use `∑1/φ(r)²≪1` and `r r_r≥l−1` for the two contributions. Summing over t costs `O(R/U)` since `R≤U` and `t/φ(t)` has bounded second moment on dyads (expand the square as a divisor sum with prime coefficients `O(1/q)`).

### Distinct t,u

Let the dyads be `U≤W` respectively, allowing equality. Now h must divide `u²−t²`, be odd and coprime to tu. With h fixed, the a sum for t is over `a≡−1/h mod l_t`, with `ha` in the d band and no small prime in a. If `h≤exp(R_U/4)`, this sum is

    ≪ κ R_U/φ(l_t).

Use §4.2 with `f(a)=(a/φ(a))·1[a has no prime factor ≤Q]`; the exponential is `≪κ log X` once `X>Q` by Mertens. Every dyad for a has scale `≫exp(R_U/4)`. Without the h restriction the bound `O(1)` follows from the same-t progression estimate. On the u side the stronger bound **always** applies because `h≤4W²<exp(R_W/4)` for W large.

For uniform independent t,u in their dyads, the indicator of `t≠u`, `h|u²−t²`, `(h,2tu)=1` has mean `≪2^ω(h)(1/h+1/W)≪h^{−1/2+o(1)}` for `h≤4W²`: fix t and count the possible square roots modulo h. Even weighted by `(t/φ(t))(u/φ(u))` this is `≪h^{−1/4+o(1)}` by Cauchy and the second moments above. Thus with the two stronger a,b bounds, the sum over h with weight `1/φ(h)` converges absolutely and the two-dyad cost is `≪κ²(R_U/U)(R_W/W)`. For `h>exp(R_U/4)` the weighted h tail is `≪exp(−R_U/24)`, absorbing the change from `κ R_U/U²` to 1 in the t bound once U is large depending on Q. This proves (10).

By Cauchy, taking B arbitrarily large gives an absolute positive lower bound for success **independent of Q** and of any prefix information through Q. Hence the unrestricted event has probability one: conditional expectations on these increasing prime-coordinate sigma fields converge to its indicator. This proves the divergent side.

## 6. Why the sparsity of V matters

Drop `V=4g t²`, retaining the respective power cutoffs of §§1,4. The following contrasts are again in prime probability, **not** at every prescribed prime.

**Constant pruning.** For arbitrary even V the smallest constant bound on m giving lcm retention on a density-one set is **7**. If `4|V` is required it is **15**. For the upper side take `V=h q`, q a large prime. For `h=2` take `m=7`. For `h=4` take `m=7` or `15` according as `p≡9` or `1 mod 16`, so in all cases `4h|p+m`. Ask for

    q|p+m,      hq≡−p mod m.

This gives `m|p+V` and `4V|p+m`, the second local payment in §4.1. In CRT measure fix p modulo `16·3·5·7`; then q runs in a fixed unit class modulo m and the independent divisibility events have divergent probability sum. Pass to actual primes as in §3. In the converse direction both local tests require `d≡7 mod 8`, and for `4|V, p≡1 mod 16` both require `d≡15 mod 16`. For `V≡2 mod 4` there is **no companion branch** in COMPANION §6 (9), so only the local tests remain off its exceptional set. The §4.1 sign argument itself would fail without `4|V` (it needs `V(k−V)/4` integral). For all `4|V`, the CRT sum and sign argument of §4.1 apply verbatim, including with `p≡1 mod 16` imposed as well (only a constant extra factor). This proves sharpness.

**Unit negative drift.** Even with `4|V`, `s=1` works for almost every prime with a sign-capable **prime** m not `−1 mod 4V`. Let n be the exact dyadic part of `p−1`, multiplied by 3 if necessary to have `(p−1)/n≡1 mod 4`; here `3|p−1`. Thus `8|n`, `5∤n`. Ask for an arbitrarily large prime m with

    m≡24n−25 mod 100n,     m|np+25.

The class is reduced, and for each fixed possible n, after fixing p mod `lcm(840,4n)` to select that n, the same divergent-sum argument applies. The possible n are countable and have finite 2-valuation almost surely. Set `V=(m+25)/n≡24 mod 100`, so `m|p+V`, `−m≡25 mod 4V` a unit square. Now `A=25`, `b=(m+n)/25≡n−1 mod 4n`. Thus `bp+1≡0 mod 4n` by the chosen quotient, and also modulo m by `m|np+25`. This gives (1) at `k=(np+25)/m` for large p with the fixed labels, since `m>n`. No claim that every divisor of the shift misses a local class is needed.

## 7. Gap and controls

* F1: the fixed rows die under square conditioning (§§2.1,4). The density-one family in §3 needs a `3 mod 4` prime factor of `p+64`, impossible at an odd square.
* F2: the literal 4 in `k=4x−p`, (1), and the class `−1 mod 4V` supply no numerator-eight result at 131 or 241.
* F3–4: primality in the inverse, orientations and CRT sampling; no claim at composite zeros, or of any restricted family at 409, 2521 or 3361.

The exclusions concern strategies at **ordinary soluble primes** too, since §3 succeeds off a density-zero set. Neither the critical drift construction nor the divergent-side second moment gives the required class at a prescribed prime. At that p one still needs (1), a local divisor, a companion with `4|V`, or a way of paying outside these tests. The two small budgets in §§2 and 4 can fail together; even perfect control of signs on a supplied sublist would not force one of the tested payments there.
