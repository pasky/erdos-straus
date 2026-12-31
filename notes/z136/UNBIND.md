# UNBIND — the bottom of the Y cone is the wrong end for payment

## §0

Result: At almost all primes `p≡1 (8)` every **global** minimizer of the Y discriminant parameter D is closer to balance by arbitrary log powers than any payment or even **one arm** of any disjoint paying pair, allowing a complete change of labels, reserve and face.

Label: PROVED rel. Pell's theorem, quadratic reciprocity, Burgess for cube-free moduli, Siegel–Walfisz, Vaughan's prime exponential-sum bound, divisor bounds, Mertens, fixed-progression PNT, [PORCH](PORCH.md) §§1,4 (`a02d66486`) and the proofs of [ALLOY](../z135/ALLOY.md) §§1–4 (`ee4ccfe63`) and [OFFSET](../z135/OFFSET.md) §§1–4 (`9900ebd3d`). Each of the latter two had one internal hostile Opus review (their §0; no check of ALLOY §4's explicit constants/log powers, no numerical replay of OFFSET). Power version additionally rel. the classical AP prime number theorem under Dirichlet GRH: [LIT_SCOUT](../z84/LIT_SCOUT.md) §2 reports Sutherland's 2026-11-27 statement and kernel checks of the Alpöge–Claude Lean proof of GRH for Dirichlet L-functions, unrefereed, **not** a formalization of the AP estimate or this deduction. No effective onset or priority claim.

§6 CERTIFIED (integer Python, trial division and the continued-fraction theorem for Pell). All three reviewers ran the inline script at `4d71b5b98`; B and C independently checked the Pell cutoff, all X/S rows by direct scans, Y by the proved map with direct scans only for `R<60000` (B) and `R<40000` (C), and all doubled-word counts. The author replayed the updated exact minimum check below.

Scope: A counterexample family to descent in this parameter, **not** to descent in the label R, the overspend, or an arbitrary height. A pointwise sufficient condition for launches, not for ES. The estimates over inputs only disprove a method; they do not supply a solution at a prescribed prime.

Review: Internal hostile cross-lab Opus on `4d71b5b98`, all ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_UNBIND_OPUS.md) `24e9f11d7`: §§1–4 line by line, §5 counts and zero families, §6 logic and replay. [B](../../data/z136/xreview/REVIEW_UNBIND_OPUSB.md) `f744ce458`: §§1–2,5–6, §§3–4 exponents, uniformity and local factors. [C](../../data/z136/xreview/REVIEW_UNBIND_OPUSC.md) `4d5f38cf2`: §§1–6 including §§3–5 line by line. All three replayed §2 on the F4 examples; B,C checked the tuple-level exclusion uses in the imported proofs. No full re-audit of the imported box counts, PORCH, external inputs or priority; post-review edits not separately audited.

Triage: BARRIER-SCOPED.

STATUS delta: none.

## 1. Exit and statement

Fix a prime `p≡1 (8)`. At a positive `R≡3 mod 4` use budget Z as follows:

|face|Z|range|
|---|---|---|
|Y|`N=(pR+1)/4`|all R|
|X|`p(p+R)/4`|`R<p`|
|S|`p(R+1)/4`|`R<p`|

For `w=U/V` a positive rational in lowest terms let `B(w)=UV`, `j(w)=|U−V|/(U+V)`. A **payment** is `w≡−1 mod R, B(w)|Z`. The last two denominators `Z(1+w)/R,Z(1+1/w)/R` are integral; use first denominator `pN,Z/p,Z` respectively on Y,X,S for `4/p`. A **disjoint pair** costs

    B(r) B(s) B(M) | Z,       r² ≡ s² ≡ −M,       r ≡ ±s  (mod R) globally,

all entries positive rational. Use `r/s` at minus, `rs/M` at plus to pay. Call `r²/M,s²/M` the two arms. Each alone is a **doubled word**: `w≡−1 mod R, B(w)|Z²`. Conversely split each signed valuation of a doubled word into twice its half rounded toward zero and a remainder, negating that remainder in M; this funds one root.

For a doubled word on Y put `d=(U+V)/R, E=N²/(UV)`. Vary **everything**, including d, E, the field and the reserve, and minimize

    D = 4Ed²−p² = (p+1/R)²/(1−j(w)²) − p² > p² j(w)².                 (1)

A **launch at D** means any Y doubled word with this value of (1), over **all** R. This is exactly D of [CONE](CONE.md) §1 (`21d84f90d`), measuring distance above the lower boundary of the indefinite cone. It is an integer; the minimum exists by PORCH §1. It is not necessarily a proper height, since the label can grow at fixed D. We test escape even by just the resulting **real** balance j, defined on all three faces.

Notation is local: H below is an interval scale, not CONE's reserve; T is an operator in §3 and a cutoff in §5. C in §2 is a Pell factor, `C(p)` a correlation, and C in log exponents a variable absolute constant. Factor letters, especially a, are reset within calculations; P,Q in §6's code are continued-fraction variables.

**Theorem.** Write `P<p≤2P`, `L=log P`. For any `A>0` and any sufficiently large fixed `b≥b₀(A)`, put `K=L^b`, `H=P²/K⁴`. Off `O_{A,b}(P/L^A)` inputs the following hold together:

1. On Y at `d=1` there are `≫H/L²` distinct **prime** E with launches at primes `H≤D≤2H`. They give distinct quadratic fields `ℚ(√(ED))`. This supply is **after** §2's deletion of `O(P^(3/2+o(1)))` coefficients per p from §4's prime pairs. For each surviving E **every** launch at the same D has `R>p⁵` (`Ed²` is then prime so d is forced to be one). Not even an individually funded pair `B(r)B(M)|N, B(s)B(M)|N` of the stated global sign with `r≠s, rs≠M` exists at those R, for *any* reserve, by PORCH §4.
2. **Every** payment on **any** of X,Y,S has `j(w)>1/K`. Even for **each** arm of every disjoint pair, `j>1/K`, allowing repetitions, the rational 1 and the dual case `rs=M`.

Relative to Dirichlet GRH both conclusions hold at `K=P^(1/40000)` off `O(P^(1−η))` inputs for some absolute `η>0`. Taking `A>1`, the exceptional bounds also leave infinitely many soluble primes in each hard class: for example impose additionally `p≡−1 mod 11` in a fixed class, use the fixed-progression PNT and take `V=(p+1)/11, R=V+1, N=V(p+11)/4` on Y, `w=V`. This even gives the disjoint pair `r=V/2,s=1/2,M=N/V`.

In particular **every** global minimizer in (1) has `j≤√2/K²`, but a payment after arbitrary changes needs `j>1/K`. Within Y the increase required in D is a factor `>K²/2`. Even for overlapping pairs *whose indicated output actually pays*, both arms cannot have `j≤1/K`: the log of the output is half the sum or difference of the two log arms, and j is increasing in absolute log. In general we do not exclude an overlapping paying pair with one arm as balanced as a minimizer and the other unbalanced, both at the pair's own label.

**Screens.** F1: the requirement `(D/p)=−1` below is impossible at an odd unit square. At a square all primes of N have positive Jacobi sign at R by reciprocity and the supplement at two; not even a doubled word results. F2: the orientation uses four in (1) and §2; no payment is inferred, including at the eight-controls 131,241. F3: no composite transfer at 4545. F4: examples `(p,D,E)=(409,331,41903),(2521,1867,1589327),(3361,331,2824163)` satisfy the prime clause below (trial division and Euler's criterion), with no ★, López or fixed-field requirement. No distance from squares restriction is needed.

## 2. A launch condition at one prescribed prime

Take D prime, `D≡11 mod 16`, `(D/p)=−1` and `E=(p²+D)/4` prime. In fact E need only be squarefree with **no proper nonempty square cut**: for any partition `E=ef` with `e,f>1`, some prime of one side sees the other side as a nonsquare. Both E and D are `3 mod 4`, coprime to one another and to p.

We force the **correct split and orientation** in CONE §2, without assuming the incoming launch there. Take the least unit `x+y√(ED)>1` of norm one with positive integer x,y. Since `ED≡1 mod 4`, x is odd, y even. Write

    (x+1)/2=C u²,       (x−1)/2=F v²,       CF=ED

using their coprimality. If `C=1`, `u+v√(ED)` is a smaller norm-one unit. If `C=D e, F=f`, `ef=E`, then at each prime q of f we have `(De/q)=1`, and at each prime q of e, `(−f/q)=1`. As `D≡−p² mod E`, multiplying yields `(e/f)(f/e)=(−1/E)=−1`, impossible by reciprocity since `ef≡3 mod 4`. Hence `C=e,F=D f`. Now at each prime of e, `−D f` is a square, so f is a square; at each prime of f, e is a square. Thus the cut condition gives `C=E,F=D`.

We have `E u²−D v²=1`, so u is even and v odd by reduction modulo four. Write `u=2a`. Then `(pa)²≡1 mod D`. Every odd prime of a has `−D` square hence has symbol + at D. If a were even, `D≡7 mod 8` would be necessary. Thus `(a/D)=1`; since `(p/D)=(D/p)=−1`, the sign is **minus** at the entire prime D. Put

    R=(4Ea+p)/D,       U=(R+v)/2,       V=(R−v)/2.

The sign gives integrality and `R≡3 mod 4`. Expansion gives `4E v²=D R²−2pR−1`, hence `0<v<R`, `EUV=N²`; also `(U,V)=1` by `(N,R)=1`. This gives the doubled word and d=1. The cut test by itself does not force the auxiliary D or give an affordable split.

**Removing small labels when E is prime.** For `H≤D≤2H` we have `E≍P²`. At any `d=1` launch, `U,V` are `a²,E c²` in some order by `EUV=N²` and coprimality, reusing a locally. By (1), `a≍P c`, `R≍P² c²`. Thus `R≤p⁵` requires `c≪P^(3/2)` and

    E c (4a−p c)=p a²+1,         4a−p c | p³ c²+16.

The latter follows by multiplying by 16. At each c the divisor fixes a and then E. This deletes `O(P^(3/2+o(1)))` coefficients **per p**, negligible in part 1. The surviving fields are distinct since `D=o(E)` and both are primes. Large labels are a feature of this obstruction, not the height being minimized.

## 3. The quadratic twist over the input primes

We need prime pairs `D, E=(p²+D)/4`, `E≡3 mod 4`, with the **negative** sign of §2. The sign is not automatic. Here is a bound uniform in arbitrary complex weights `|c_p|≤1`, summing over primes `P<p≤2P`. On the integers in `[1,8P²]` (extend functions by zero), set

    T f(n) = ∑ c_p (n/p) f(n+p²).

Then

    ‖T‖₂→₂ ≤ P^(1−1/192+o(1)).                                       (2)

**Proof.** Bound the sixth power by `tr((T*T)³)`, with `T*` the adjoint. Expand along the six shifts. For a closed path, three prime squares sum to the other three. There are `O(P^(4+o(1)))` such ordered tuples: fix three on one side and one on the other, then use the two-square divisor bound on the positive remainder. Those with a repetition cost `O(P^(3+o(1)))`: cancel an opposite pair or fix a repeated side and one entry of the other side. Their contribution is `O(P^(5+o(1)))` using the trivial length bound.

For six distinct primes the constraints on the starting n intersect in an interval. Each factor is the Legendre symbol of `n+t_i` at its prime `p_i`, for a fixed integer shift. Since the primes are distinct, `m=∏p_i≍P⁶` is squarefree and the product character primitive (each local component is nontrivial); CRT makes the product one translate of that character. We use the **cube-free** version of Burgess at parameter 4 (Burgess, *On character sums and L-series II*, Proc. LMS 13 (1963), 524–536; Iwaniec–Kowalski Thm 12.6; the general-modulus range through parameter 3 would not suffice). It bounds the interval sum by

    ≪_ε (8P²)^(3/4) m^(5/64+ε) ≪_ε P^(2−1/32+6ε).

Summing and taking the sixth root gives (2). In particular no prime equidistribution in a single large modulus is being used. ∎

Use the von Mangoldt function Λ, and put

    C(p) = ∑_{H≤D≤2H, p²+D=4E, E≡3 mod 4} Λ(D)Λ(E).

Let `Cχ(p)` insert `(D/p)` in this sum. Use `f(4E)=Λ(E)` on the indicated class (zero elsewhere), and test against `Λ(n)` restricted to `[H,2H]`. By (2), choosing the phases `c_p` for absolute values,

    ∑_p |Cχ(p)| ≤ P^(2−1/192+o(1)) √H ≤ P H P^(−.004)                 (3)

for large P in both regimes. Indeed the two norms are `≪P√L, ≪√(HL)` and the relative bound is `P^(−1/192+o(1)) K²`. For the stated `.004` saving it suffices that `H≥P^1.9976` (`K²≤P^.0012`); the power choice gives `H=P^1.9999`. Thus the twisting step has a power saving unconditionally. We still need the untwisted lower bound at these same inputs.

## 4. The untwisted correlation

Here are details to specify exactly how much uniformity in p and in the length H is used. Put `e(t)=exp(2πit)`, and on `ℝ/ℤ` set

    F(α)=∑_{E≤2P², E≡3 (4)} Λ(E) e(4Eα),
    G(α)=∑_{H≤D≤2H} Λ(D) e(−Dα).

The `p²` coefficient of FG is `C(p)` for all p of interest. Take `Q=L^J` choosing J after A,b and then the Siegel–Walfisz saving B after J,b; in the power version take `Q=P^.01`. Use major arcs about reduced `a/q, 1≤q≤Q`, of radius `Q/H`; they are disjoint since `2Q/H<Q^(−2)`. On the complement,

    sup |G| ≪ H Q^(−1/2) L^C

with an absolute log exponent C, by Dirichlet approximation with denominator bound `⌈H/Q⌉` and Vaughan's classical bound `(H/√q + H^(4/5) + √(Hq)) log⁴(2H)` at both endpoints with the **same** approximant. Indeed its denominator satisfies `Q<q≤⌈H/Q⌉`, its error is at most the inverse square of q, and `Q≤H^(2/5)`. For `W=∑ c_p e(−p²α)` we have `‖W‖₄≪P^(1/2)L^C`: bound the energy by the second moment of the two-square count, using `∑_{n≤8P²} τ(n)²≪ P² L³`. Applying Hölder to W,F,G with exponents 4,2,4, and using Parseval for F,G, yields

    ∑_p |minor coefficient at p²| ≪ P^(3/2) H^(3/4) Q^(−1/4) L^C
                                  = P H (K⁴/Q)^(1/4) L^C.             (4)

C may increase. We again choose phases, so these are absolute errors; (4) is `≪PH/L^A` for `J>4b+4(A+C)` and `≪P H P^(−.002)` in the power version (`K Q^(−1/4)=P^(−.002475)`).

**Major arcs.** For `α=a/q+β` the main approximations are

    F:  [∑_{h mod m, (h,m)=1, h≡3 (4)} e(4ha/q)] / φ(m) · ∫₀^{2P²} e(4tβ) dt,
    G:  μ(q)/φ(q) · ∫_H^{2H} e(−tβ) dt,       m=lcm(4,q).

In the log case the errors are `≪_{B,J,b} P²/L^B` for any fixed B by Siegel–Walfisz and partial summation, since `q` and `1+|β|P²` are bounded by log powers (small initial ranges can use trivial bounds). Terms at nonunits use only powers of primes of m and cost `O(L²)`. In the power version the prime number theorem in progressions under Dirichlet GRH, with error `O(√x log²(2mx))` in each reduced class through x, gives errors

    ≪ Q P L² (1+Q P²/H) ≪ P^1.022.

Thus substituting both approximations in the coefficient integral costs `o(H)` uniformly: the measure is `O(Q³/H)` and the individual sums are `O(P² L)`. This gives relative error `≪Q³K⁸L^(1−B)` in the log case (take `B>3J+8b+1`) and `≪P^(−.947)` in the power case.

In the sum over numerators, only squarefree q contribute. For `q=q₀` or `2q₀` with q₀ odd squarefree, the multiplier of the F integral is `μ(q₀)/(2φ(q₀))` by CRT. The sum of `e(−p²a/q)` is `μ(q)` since `p>Q`. Thus either denominator contributes `μ(q₀)/(2φ(q₀)²)` times the same integral. The coefficient sum tends by absolute convergence to

    c = ∏_{l odd prime} (1−1/(l−1)²) > 0.

The common integral, including `e(−p²β)`, extended to the full real line costs `O(H/Q)` more by the inverse-square tail; its value is `H/4` by Fourier inversion since `(p²+t)/4` is interior to `(0,2P²)` for `H≤t≤2H`. This proves a uniform major contribution `(c/4+o(1))H`.

By (3)–(4) and Markov, off the stated exceptional set `(C(p)−Cχ(p))/2≫H`. Terms with `p|D` cost `O((1+H/P)L²)` and those using proper prime powers `O(P L³)`, by counting the possible D or E. Dividing by the maximum log weights leaves `≫H/L²` pairs of primes as required: `p≡1 (8)` implies `D≡11 mod 16`. Section 2 now proves part 1.

## 5. No balanced payment or arm, even elsewhere

We prove that all the failures of part 2 together cost `≪ P L^C K^(−c₀)` for an absolute C and `c₀=2·10⁻⁶`, from OFFSET's `T^(−.0002)` with `T=K^(1/100)`. The quantitative result is very weak: `b₀(A)=500000(A+C+1)` suffices with C unspecified; in the power version the saving before log losses is `5·10⁻¹¹`, so one may take `η=4·10⁻¹¹`. None of the following counts assumes that a particular E or D was used.

**Payments.** Order the reduced terms as `U<V` (equality cannot pay). Balance `j≤1/K` implies `1≤Δ=V−U≪U/K`. On X and S a payment using p has larger term at least p and smaller term at most `Z/p≤p/2`, impossible. On S without p even `U+V≤(R+1)/4+1<R`. On X without p write `Z/p=GUV≤P`. At fixed `U,V,G` there are at most `τ(U+V)` possible R, each fixing p. For `W≤U<2W` sum over `Δ≪W/K` and `G≤P/W²`; at fixed Δ the sum of `τ(2U+Δ)` costs `O(W L)`. This gives `O(P L²/K)` after summing dyads.

On Y write `N=GUV`, `U+V=dR`. Now `GUd<2GUV/R≤p`, so `GdΔ≪P/K`, and

    R | GΔ²+1.

Thus `G,d,Δ` give at most `τ(GΔ²+1)` choices for R, each fixing `U,V,p`. The sum costs `≪P L^C/K`: dyadically box all three variables. To see the log-power mean of the divisor function here, fix d and the smaller-scale variable of G,Δ and vary the other y at scale W. For `W≥2` the dividend has size `O(W³)`; by grouping its prime factors as in ALLOY §4 its divisor count is at most

    O(1) ∑_{m≤W, m|GΔ²+1} τ(m)^J

for an absolute J. Indeed remove the bounded number of primes above W with multiplicity; group the rest greedily into products at most W, so two consecutive groups have product above W. Bound the total count by a bounded power of the largest group count times a constant. For each m the y condition is linear or quadratic on units, hence has at most `2·2^ω(m)` classes by CRT. The mean is at most a constant times `∑_{m≤W} τ(m)^J 2^ω(m)/m`, of log-power size by the Euler product and Mertens. Bounded W is immediate.

**Small labels, including arbitrary doubled words.** For X,Y let `R≤T=K^(1/100)` and assume only `B(w)|Z²`, `w≡−1`. Group the prime copies in `N=Z/p` on X or `N=Z` on Y into five products `y_i`, `−2≤i≤2`, so

    N=∏ y_i,         w=p^l ∏ y_i^i,      |l|≤2,

with `l=0` on Y. Such an assignment is possible prime by prime. On X replace the p-letter by `4N`; the resulting word v on either face satisfies

    v=4^l ∏ y_i^(i+l),      v≡−1 (R),       v≠1.

Balance gives `|v−1|≪1/K` since `4N/p=1+R/p` on X. Clearing the denominator yields a nonzero integer, so some active variable (nonzero exponent) is `≫K^(1/20)`: each side of the monomial fraction has degree at most 10 by summing the positive or negative parts of `i+l`, with constant factor at most `4^|l|≤16`. Box dyadically. At fixed R, l and other variables, this variable at scale W has `O(1+W/K)` choices by the length of the interval for its nonzero power. The volume is `O(PT)` and the tuple fixes p. Summing costs `≪P T² L^C K^(−1/20)`.

**Large labels.** For a disjoint pair, an equal root already gives an arm that pays, as does `rs=M` by the minus output. On S only equal roots are possible: ALLOY §1's argument does not use its ban on the root 1. Indeed M must spend p by the Jacobi sign, so `B(r/s)≤(R+1)/4`, too small for a nonzero sum or difference of the terms divisible by R.

**Packet lemma (proof-level import).** For `R>T` on X,Y write `N=abcdefh`, `r=a/b,s=c/d,M=e/f` apart from the one p on X, now reusing letters locally. Count primes admitting **some** disjoint distinct-root tuple outside the following exceptional packets, even if its row admits an escape by a different tuple. Allow swapping roots and inverting both together with M; this preserves the two j-values up to swap. Put `r≡σs (R)`. The bounds and packets are:

* X: `≪P L^C T^(−1/3)`, except `σ=−1`, p in the numerator of M or r, `h=v²,d=1,c=2aev`.
* Y: `≪P L^C T^(−.0002)`, except `σ=−1`, `h=v²,c=1,d=2vfb`.

**Proof.** Use the proofs, not just the row-wise statements, at the pins in §0. In ALLOY §4 bullets 2–3, the only potentially vanishing elimination in either p-placement is `4a²d⁴e²h+σc²`. Its zero gives exactly the X packet by `(c,d)=1`. In bullet 1 distinctness suffices for the cross difference, and the other-root square sum is positive. As in §1 of ALLOY, §4 does not need its exclusion of the rational root 1: the nonzero multiples still force a large active variable, possibly on the other root. In OFFSET §2 the only possible table zero up to the symmetries is the `a,e` entry `4hf²b²c⁴+σd²`, giving the Y packet by `(c,d)=1`. The other exclusion, `J=0` in OFFSET §4, forces `σ=−1,u=0` there and reduces to `d²=4hf²b²c⁴`, the same packet. No other step of the box counts drops a tuple on account of an escape anywhere on its row. Thus the nonzero elimination estimates apply tuple by tuple to bound the number of inputs, without asserting a bound on the number of tuples per input. On Y sum OFFSET (2) geometrically over dyads `T≤Q≪P²` since the output pays and `R≤p²+1` by OFFSET §2. ∎

**The remaining packets.**

* On X the vanishing binomial is `4a²d⁴e²h−c²`, giving `h=v²,d=1,c=2aev` with positive integer v. Set `A₀=a²efv²`, `V=2bev`, so `N=A₀V`. If M carries p in its numerator, then `R|V+1` and the arms are `4A₀/(p V²), 4A₀/p`. Here `V≥4`: V=2 would give `R=3` and `p≡5 mod 8`. Thus `4A₀/p<2/V≤1/2`. If r carries p in its numerator the arms are `4A₀p²/V²,4A₀`, both at least four. These are all the X zeros.
* On Y the zero of the `a,e` deletion in OFFSET §2 gives `h=v²,c=1,d=2vfb` with v positive integral; the zero of J in §4 there implies this same deletion up to the symmetries. Put `V=2vfa, A₀=v²b²ef`, so `N=A₀V` and `R|V+1`. The arms are `V²/(4A₀), 1/(4A₀)`. The second cannot be balanced. Write `V=j₀R−1, 4A₀=k₀R−1` with positive integers `j₀,k₀`, possible by `4N≡1`. Then

      p=j₀ k₀ R−j₀−k₀ ≍ j₀ k₀ R.

  Balance of the first arm requires `4A₀=V²(1+O(1/K))`, so `k₀≫R>T`. At fixed `j₀,R` this confines `k₀` to an interval of length `O(P/(K j₀ R))`; the rounding cost 1 is `O(P/(T j₀ R))` whenever a solution occurs. Summing over `j₀ R≪P` costs `O(P L²/T)`.

This completes part 2. ∎

## 6. An exact global minimum, including the overlap test

At `p=200929≡169 mod 840` the least D over **all** Y doubled words is **43**. Indeed for any such word every prime l of N has `(l/R)=(l/p)` by `pR≡−1 mod l`, reciprocity and, if `2|N`, `R≡7 mod 8`. Hence `(UV/p)=(UV/R)=−1`. This excludes `p|d` since `p|U+V` would make `UV≡−V²` square. Thus `D≡3 mod 4`, `(D/p)=−1` by (1). The first possible D by these signs is 43, and `E=(p²+43)/4=10093115771` is prime, so §2 attains it.

Every minimizer has `R>p⁵`. Since `Ed²` in (1) is forced to be this prime E, `d=1`. Put `v=|U−V|` and `z=(DR−p)/(2E)=2R−2pN/E`, integral since `E|N²`. Then `Ez²−Dv²=1` by expansion, so `x=2Ez²−1, y=2|z|v` give `x²−EDy²=1`. If `R≤p⁵`, then `|z|≤86p³`, `x<p⁹`. But the first 84 simple continued-fraction convergents of `√(ED)` have no norm +1 and already exceed that bound on x. This rules out even a nondual pair individually funded there by PORCH §4.

More strongly, on **any row with a payment** on the three faces, **every** doubled word has `j>1/160`, compared with `√43/p` or less at every minimizer. The attained minimum on those rows is `7949/1197625≈0.006637` (X, `R=143`, `U=594838,V=602787`), only about 6% above `1/160`. This includes every arm of a pair paying there, even when funded separately. An actual distinct disjoint pair exists: `R=2831` on Y, `V=(p+1)/71=2830`, `r=V/2,s=1/2,M=N/V` as in §1.

For completeness of the replay, enumerate all X rows with a payment `a/t` or `pa/t` up to inversion, `Gat=(p+k)/4`. The first gives Type II, hence its two S labels by ALLOY §2; the second gives Type I. Conversely every paid S row is obtained from Type II, since the p-free part of its budget `(R+1)/4` alone cannot pay. A paid Y row gives `N=GUV`, `U<V`, `U+V=tR`; then

    k=4GUt−p=(4GU²+1)/R,       0<k<p,       kV=pU+t.

The upper bound follows from `4GU(V−U)>2`. Thus the second X test at `a=U` includes it, with no cutoff on R. These inclusions suffice; extra rows from unreduced splits would be harmless. `words` lists all signed exponent choices in the doubled budget, using exact trial division.

```python
from math import isqrt
p,D=200929,43
E=(p*p+D)//4
for n in (p,D,E): assert all(n%d for d in range(2,isqrt(n)+1))
assert [pow(i,(p-1)//2,p) for i in range(3,44,4)]==[1]*10+[p-1]
n=E*D; a0=isqrt(n); P,Q,a=0,1,a0; x,z,y,w=1,0,0,1
for i in range(84):
    x,z,y,w=a*x+z,x,a*y+w,y
    assert x*x-n*y*y!=1
    P=a*Q-P; Q=(n-P*P)//Q; a=(a0+P)//Q
assert x>p**9
X,Y,S=set(),set(),set()
for a in range(1,p//2+1):
    for G in range(1,p//(2*a)+1):
        for t in range(p//(4*G*a)+1,p//(2*G*a)+1):
            k=4*G*a*t-p
            if (p*a+t)%k==0:
                X.add(k); Y.add((4*G*a*a+1)//k)
            if (a+t)%k==0:
                X.add(k); S.update(4*G*u*((a+t)//k)-1 for u in (a,t))
S={s for s in S if s<p}
def words(n,d=2):
    if n==1:
        yield 1,1
        return
    while d*d<=n and n%d: d+=1
    if d*d>n: d=n
    t=0
    while n%d==0: t+=1; n//=d
    for a,b in words(n,d+1):
        yield a,b
        for i in range(1,2*t+1):
            yield a*d**i,b
            yield a,b*d**i
attained=False
for F in (X,Y,S):
    count=0
    for R in F:
        Z=p*(p+R)//4 if F is X else ((p*R+1)//4 if F is Y else p*(R+1)//4)
        for a,b in words(Z):
            if a>=b or (a+b)%R: continue
            count+=1
            assert 1197625*(b-a)>=7949*(b+a)
            if F is X and (R,a,b)==(143,594838,602787): attained=True
    print(len(F),count)  # (48,471), (37,336), (23,43)
assert attained and 160*7949>1197625
```

**Remaining gap.** The single-prime clause of §2 asks for one simultaneous prime and cut condition (even requiring two primes is a shifted-prime problem). Sections 3–4 deliberately leave exceptions. But curing that analytic gap alone would not give the requested exit: at the primes in the theorem the entire low-D region misses even after changing the reserve and field. A drop in **label** R that permits a large increase in D, or a method that does not require either arm to stay balanced, remains open. There is no proof or disproof of ordinary ES here.
