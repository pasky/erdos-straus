# RECUR — many funded projections with one common unpaid factor

## §0

Result: At each sufficiently large prescribed prime, one can fund two copies of a prescribed q on X and pay modulo a divisor larger than `p^(1−δ)` up to a constant, simultaneously on exponentially many (in `log p/log log p`) labels with **the same missing factor**. A high-power static test for the whole family reduces, on its first representative, to one divisor of an explicit smooth integer P in one residue modulo the square-root cost of that factor. If `e>1`, at most one d per t can pass (4); for `e=1` it is automatic. Even corrections using the other representatives admit a short description.

Extension (§4): The alignment can impose a prescribed square `h²` in the missing factor and `h|C` simultaneously at exponentially many labels for `q^b h≤exp(c_δ log p/log log p)`, or at one label per t through a small fixed power of p.

Label: PROVED §3 elementary; §§1–2,4 relative to Dirichlet GRH (external Lean checks reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; using its classical prime-character estimate, an unformalized explicit-formula consequence), reciprocity, van der Corput differencing and second-derivative test, Erdős–Turán and the dimension-one linear sieve. Exit algebra elementary, using [VEER](../z134/VEER.md) §6. Internal, no priority claim.

Scope: Only a projected hit on X, not a hit modulo the whole label. Actual payment under the extra test in §1. No supply of that test, no ES conclusion at all primes or all large primes.

Review: Independent hostile cross-lab [Opus ACCEPT-WITH-FIXES](../../data/z135/xreview/REVIEW_RECUR_OPUS.md) `a6b7f92ab` on `8a02db753`. Hand audit and sample replays as specified there; wording fixes not separately audited.

Triage: NULL (prescribed-p partial, not a record).

STATUS delta: none.

**Actual exit first.** For prime `p≡1 (8)`, take `s≡3 (4)`, `0<s<p`, `C=(s+1)/4`. If

    q⁴ | C,      T' | C²,       4T' ≡ −p mod s                         (1)

for a prime q and a positive integer `T'`, there is a paid repeated q on S. Indeed `w=pC/T'≡−1 mod s`, and `B(w)|pC`, with B the product of reduced numerator and denominator. Invert w if needed so `l=v_q(w)≥0` (q is not p). For `J=q²/w` one has `J≡−q²`, `q²B(J)|pC`: at q the cost exponent is `2+|2−l|≤v_q(C)`, and elsewhere it is unchanged. This really pays `4/p`: the static denominator `pC` leaves `s/(pC)` and the two other denominators are `pC(1+w)/s,pC(1+1/w)/s`. In fact any completion of that static slot supplies (1) when `q⁴|C`. Reduce the ratio of the two remaining denominators as `u/v`; then `uv|pC`, `s|u+v` by clearing. One term must use p since `C+1<s` (here C≥16); orient with p upstairs and write it as `pC/T'` with `T'|C²`.

|Screen|Check|
|---|---|
|F1 odd squares|The supply uses three negative prime signs at p, impossible at an odd unit square. No exclusion of scaled solutions.|
|F2 numerator eight|The shift and the marked square `4q²` use four. No assertion of an even gcd, including at 241; no implication at 131.|
|F3 composite|The static converse and prime signs use primality. No prediction for 4545.|
|F4 restricted|The static exit uses full Type II, not a universal ★, López or single-field claim at 409,2521,3361.|

## 1. The family at fixed p

Fix `0<δ<1/4`, `K≥1`, put `T=p^δ`, `L=log p`. There exists a small `α=α(δ)>0` with the following property, for all sufficiently large primes `p≡1 (8)`. Prescribe a prime q, `b≥4`, `q^b≤L^K`, and an optional odd `h≤L^K`, `(h,q)=1` (default 1). Let `W=16 q^b`. We can choose one squarefree integer P with

    T^(α/16) ≤ P ≤ T^(α/8),      τ(P) ≥ exp(c_{δ,K} L/log L),

all its primes polylogarithmic in p. There are at least `T^(1−3α/2)` distinct integers `6T≤t≤24T`, all multiples of P, with positive integers M,E satisfying

    p+4q² E=t M,     a=q² E ≤ 6 T^(1−α),    E≡1 mod W,
    E=h² e,          e has no prime divisor below T^(α/4).               (2)

All divisors d of P give the following simultaneously, at the same M,E (but M,E may change with t):

    s=t/d,    m=dM,       C=(s+1)/4,      s≡−1 mod W h²,
    D=m+4q²,  R=E D,      x=(p+R)/4=m(s+E)/4.                            (3)

* `s` has negative symbol at p and `−p` is a unit square modulo s; in particular **E is a square modulo s**. `a<s` is the least positive representative of `−p/4`.
* `D≡R≡3 (4)`, `D≥p/(24T)`, `R<p`. At X with budget `p x` one has `q^b|x` and **two actual copies of q** with reserve `J=m/4`: `q² B(J)|x`, `J≡−q² mod D`. The ratio `4q²/m` hits −1 modulo D, but modulo R **only if E=1**, since `m+4q²=D`. Except for at most `ω(e)≤4/α` divisors d, `(D,e)=1`. In particular for `h=1` these omitted prime powers are separate CRT components, not just unaccounted lifts. This is not a payment at X with D as label: the budget belongs to R.
* At the true static label s, **one** d suffices if

      d ≡ −t mod B₀,         B₀=∏_{r|e prime} r^ceil(v_r(e)/2).           (4)

  Indeed `T'=a` in (1) requires precisely `a|C²`, or `e|C²` since `qh|C`, `(e,qh)=1`. This is `B₀|C`, equivalent to (4) by `4d C=t+d`, `(4d,B₀)=1`. For an alternative one may take any positive `T'≡a mod s` dividing `C²`, including §3's other representatives. No restriction on the other two denominators.

Thus under failure of ES, **for every t supplied**, `e>1` and a prime power of e is underfunded at each d. Each prime of e divides C for at most one d because it exceeds P. In fact (4) has at most one candidate d when `e>1`. Also each prime of e divides D at most once across d, by the same size argument applied to `dM+4q²` (M is a unit at e by (2)). The exponentially many choices therefore do **not** amount to a covering of this modulus. The choice of p is never made after the marks. There is no unproved assertion about which factors of `p+R` have which residues: m itself is the funded letter.

## 2. Supply

Here are details to specify the uniformity of the auxiliary estimates. Use

    U=4q² W h³,        c≡1 mod W,   c≡h² mod h³.

Thus `U` is polylogarithmic. Form P by multiplying distinct primes `≡1 mod U` with symbol + at p from `[L^B,2L^B]` until the lower size threshold in §1 is reached. Choose B large in terms of K. These primes exist in abundance: on any of the dyads here at scale X, an allowed class modulo U and either sign have log-weighted prime count

    X/(2φ(U)) + O(√X log²(p U X))

by GRH, since twisting by the quadratic character modulo p cannot give a principal character. Fixed comparable subintervals use their length instead of X. The last prime cannot cross the upper size bound, and the number of primes used is `≫_{δ,K}L/log L`.

Put `X=(T/P)^(1/3)` and take primes `y,z,w` from `(X,2X],(2X,3X],(3X,4X]` respectively, each `≡−1 mod U`, each negative at p. Put `t=P y z w`. These t are distinct and their count N is `≫ T/(P U³ log³ T)` by the same prime estimate. All three new primes are 3 modulo 4 and the old ones 1 modulo 4, so reciprocity gives the stated splitting and sign on every s. Each `d≡1 mod U`.

Seek an integer M in the interval

    p/t < M ≤ p/t + Δ,      Δ=T^(−α),        M≡−p−4q² c mod U.           (5)

This produces (2) except roughness, since `t≡−1 mod U` and `E=(tM−p)/(4q²)≡c mod W h³`. In particular `(e,U)=1`. For `n≤T^α`, `(n,U)=1`, the condition `n|e` adds `M≡p/t mod n` (modular division), since all primes of t exceed `T^α` apart from those of P. If `(n,P)>1` it is impossible; in the sieve omit the primes of P, which already cannot divide E.

**Discrepancy.** For `(n,UP)=1`, the count in (5) with `n|e` is

    N Δ/(U n) + O(T^(1−3α)).                                          (6)

To see this first allow `n,l≤T^.01`, `1≤l`, and assume `α<.01`. Fix w and any weights of absolute value at most one on y,z (also allowing residue restrictions and prime indicators). For some `γ=γ(δ)>0` uniformly,

    |Σ_{y,z} a_y b_z exp(2πi l p/(U n P w y z))| ≪ X² T^(−γ).           (7)

After Cauchy in y and completing its interval, equal z cost `O(X³)` in the square. For unequal `z,z'`, the remaining sum in y has phase `A/y` in turns with

    F=|A|/X ≍ l p |z−z'|/(U n T X),      X ≤ F ≤ X^{O_δ(1)}.

Indeed `p=T^{1/δ}`, `T^.32≤X≤T^(1/3)`. There is a power saving over X uniformly for every such sum. For completeness, if `X^.5≤F≤X^1.5` use the second derivative estimate `≪√F+X/√F`. For larger F difference with shifts up to `⌊√X⌋` by van der Corput's inequality, bounding shifts below `X^.25` trivially (a power-small fraction). Each remaining shift j replaces F by `F j/X` in the derivative estimates. More precisely, after i differences the second derivative has size comparable to `F X^(−2) ∏_{r≤i}(j_r/X)` on the intersected interval by integrating the `(i+2)`nd derivative of `A/y`, of constant sign. For each shift tuple separately stop when the updated size first drops to `≤X^1.5`, hence still `≥X^.5`. The number of differences is bounded in terms of δ, each step retaining a fixed power saving after the square root. This proves (7).

Choose α sufficiently small, say `0<α<min(.001,γ/20)`. Split y,z into classes modulo n for each w. On each pair the required residue of M modulo `U n` is fixed. Apply Erdős–Turán to the fractional parts of `p/(t U n)` with cutoff `⌊T^(4α)⌋`; the target has length `Δ/(U n)`. Summing the Erdős–Turán cutoff error costs `O(N T^(−4α))`. By (7) the other errors together are `≪X³ n² T^(−γ) log T`. This gives (6) without any assumption of independence between p and its own character values.

Apply the ordinary lower linear sieve at level `T^α` with prime limit `T^(α/4)` (ratio four) to e from (5), omitting primes of UP. Local densities `1/r` elsewhere satisfy the dimension-one upper product bound by Mertens, uniformly on deleting primes. The surviving main lower bound is `≫ N Δ/(U log T)`; the remainders in (6) cost `O(T^(1−2α))`. Since `P≤T^(α/8)` and U is polylogarithmic this proves the claimed count. Each M is unique in its interval. Finally `s≥6T/P`, `D=(p+4a)/s+4q²`, `R=E D≪p T^(−α)P+T^(1−α)<p`. Since `s+E≡0 mod W`, the divisibilities of x in §1 follow, with `m≡3 mod 4` and `(m,q)=1` from (2).

## 3. Other representatives at the same static label

The following shortening is elementary. For any `s=4C−1`, `0<a<s`, all `T'|C²` with `T'≡a mod s` are either

* `a`, or `a(s+1)` (the latter requires `4a|C` and hence already `a|C²`); or
* `T'=G u²`, `C=Guv`, G squarefree, with positive integers `j,h₁,v` such that

      u=h₁+4jv,      a=G h₁²+j(4G h₁v+1),      j G h₁² < a²/s.         (8)

Indeed write `T'=a+js` and factor as `G u²`; then `Gu|C`. For `j>0` we have `j<s` by `T'≤C²`. Thus `a−j=G u(u−4jv)`. If negative, `T'≤(a−j)²<j²<js`, impossible. Equality gives `j=a`. Otherwise take `h₁=u−4jv`; the identity `(a−j)²=T' G h₁²` proves the last bound. Conversely the data in (8) give exactly such a divisor. In particular at `a≤√s` the test reduces entirely to (4) for our family. **We do not force that smaller scale.**

As a size check, among **all** s and `a≤A` the number of pairs with (8) is `≪ A log³(2A)` by counting `G h₁ j v≤A/4`. This does not discard the wraps at the selected t: the supplied population can be smaller than this bound. Under a simultaneous miss every d must fail (8) as well as (4).

**Gap.** The forced high powers buy an exact repetition at any static payment and a large projection at X, not the last divisibility. A prescribed polylogarithmic square can be inserted and absorbed via h, but no argument here makes the *whole* E unusually squareful. Forcing a dyadic E in this construction would force `E=1` because E is odd, already asking for `t|p+4q²`. For general e the common budget in (4) is the actual divisor set of P, not its generated subgroup. Even when varying q, t, P and the aligned square, I do not know how to contradict simultaneous failure of (4) and (8) at a prescribed prime.

## 4. A larger prescribed square by grouping the divisors

In §§1–2 one may replace the polylogarithmic bounds by `q^b h≤T^(α/1000)` (still `b≥4`, h odd and prime to q) if the simultaneous assertions over d are required only on **one nonempty class of divisors of P modulo U**. The number of t is unchanged. For `q^b h≤exp(c_δ L/log L)` with a sufficiently small positive constant, this class can still have `≥exp(c_δ L/log L)` members. The constants for P here depend only on δ. No claim of an actual exit with marks of that size.

Indeed `U≤64(q^b h)³≤T^(.004α)` for large p. Use only `1 mod 4` and positive symbol at p for the small primes in P, avoiding divisors of U. On `[L^10,2L^10]` the GRH count as in §2 allows deletion of `O(L)` primes; this suffices. Take a most numerous residue class `d₀ mod U` among the divisors of P. It has at least `τ(P)/U` members; this gives the exponential assertion on decreasing `c_δ`. Require the primes y,z to be `−1 mod U` and w to be `−d₀/P mod U`, still with the three negative signs. The last class is a unit `3 mod 4`. The GRH errors remain smaller than the main terms since `U≤T^(.004α)`, `X≥T^.32`. Now `t≡−d₀ mod U`, so `s≡−1 mod U` on the selected class. Use `M≡−(p+4q² c)/d₀ mod U` in (5), which gives the same congruences for E. The lower bound for F in (7) still exceeds X even with the new U, and `N Δ/(U log T) ≫ T^(1−α−α/8−.016α)/log⁴ T`, sufficient with the very same discrepancy errors. All size and cost calculations of §1 persist. This can align a large **part** of E at the static slots; it does not prescribe the residual e.
