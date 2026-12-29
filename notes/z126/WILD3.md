# WILD3 — the first failure can be faked even with strict witnesses at every affine neighbour

## §0

Result: For each finite adaptive induction tree of Theorem C fixed before L and p, a sterile ET profile with polynomial witnesses at every integral non-dilational increasing affine neighbour gives adversarial honest smaller-input replies defeating the tree at soluble primes p of prescribed sufficiently large **fixed** least nonresidue L.

Label: PROVED relative to Elsholtz–Tao (ET) Props. 1.6, 1.9, `EXPONENT_COVERING.md` Thm 1.2 (square avoidance), `notes/z78/WILD_ES.md` §6 Lemma E (row table), [BLIND](../z111/BLIND.md) §§2–3 (method and row moment; the intervention law (5) and Lemma B are new here; [review](../../data/z111/xreview/REVIEW_BLIND.md), [second review](../../data/z111/xreview/REVIEW_BLIND2.md)), ordinary divisor moments, Mertens/Rankin and the elementary Landreau divisor bound for polynomials with ≤2 roots per prime power (§2), quadratic reciprocity, the classical Dirichlet zero-free region, Landau–Page, prime number theorem/explicit formula, Dirichlet, and, for terminal algebraic predictions only, Hilbert irreducibility, Jordan's derangement lemma and Chebotarev. Adding full factorization in §6 is CONDITIONAL on Schinzel H.

Scope: The infinite assertion is **about profiles**; §5 is about ordinary primes. The donor replies of shape (1) are strict Type II except for m odd and Q even; this parity restriction is on (1) only. L is fixed above an unspecified absolute threshold (no effective onset claimed); the constructed primes are squares mod every prime below L. This gives no obstruction specific to small-least-nonresidue subfamilies or growing nonresidue data. A strengthened induction hypothesis is covered only if the replies constructed from (1)/(2) satisfy its extra requirements at growing queries and its constant cases admit the requisite replies.

Not covered: canonical or least-witness selection, complete lists at growing inputs, unbounded loops over smaller inputs or answers, unconditional factorization, or valuations, radicals, nonresidue data for other registers, modular square roots, binary-form representations, orders, discrete logarithms and primitive roots supplied as numerical registers. Finite-outcome branch tests are different. Nor does this exclude a reductio using failure at the target without requiring a total transfer at soluble primes. Ordinary ES remains open.

Review: cross-model, four hostile Opus reviews, all ACCEPT-WITH-FIXES. On `1f51cacba`: [A](../../data/z126/xreview/REVIEW_WILD3_OPUS.md) (`255a1e107`: §§0–4 at proof-sketch level, §5 main deductions, §6 structure), [B](../../data/z126/xreview/REVIEW_WILD3_OPUSB.md) (`7e170f8ee`: §§1–5 including §5 freezing and output checks, §6 as a conditional sketch), [C](../../data/z126/xreview/REVIEW_WILD3_OPUSC.md) (`3d82fa487`: §§0,3,5 and ET 1.9 statement line by line; §§1,2,4,6 argument level). A/B fixes at `f6fa2bb19`, C fixes at `afd05443d`. Specialist [D](../../data/z126/xreview/REVIEW_WILD3_OPUSD.md) (`2bf1e9f7d`, on `afd05443d`) rechecked §§1–2 and §4 line by line, including (3) and Lemma B in both u-ranges including the `u>R⁴` tail (proof-sketch density, no gap found), plus §3's donor identities and side conditions, not §3's prime input or §§5–6. D's presentation fixes applied here.

Triage: BARRIER-BROAD (Theorem C, note §5; narrow extension of B1; proposed export below)

STATUS delta: none

### Proposed FRONTIER wording (orchestrator only)

* **§3, merge into B1:** Smaller-input oracles (z126, `notes/z126/WILD3.md` Thm C, PROVED rel. ET 1.6/1.9, BLIND, PNT/Landau–Page and §0 inputs incl. Hilbert and Chebotarev). For each fixed finite adaptive tree and each sufficiently large fixed prime L, all large primes on some reduced progression inside `1 mod 840` have least nonresidue L and ★, yet **adversarial honest** replies defeat the tree at each p. It may use L, rational operations, floors, gcd, modular inverses, arbitrary finite-outcome tests, terminal polynomial-root predictions and bounded witness requests for `m/q` at any `2≤q<p` it forms (composites included; fixed finite numerator list). Cor. D: with full factorization and finite formal tree, infinitely many such primes CONDITIONAL on Schinzel H.
* **§4 item 8:** What escapes the fixed tree with adversarial smaller-input witnesses in `notes/z126/WILD3.md` §5 (z126) — e.g. canonical selection, a stronger donor property, an unbounded search, another numerical primitive or a reductio using failure at p? Finite branch tests alone do not supply new integers.

### Attack and screens

A least ordinary failure is prime by scaling. It gets an ordinary witness at *every* smaller input; even a witness at a composite need not come from a prime known in advance. The single-slice transports of `AMPLIFY_EXCEPTION.md` §2 are reversible, and a shared slot or shift is a strong extra assumption (`notes/z91/AMPLIFY.md` §§5–10). `notes/z96/CONV.md` §2 tests pooling factors at 3529, but allows no new factors even from a subtraction. I tried allowing the coefficients of the next smaller input to be computed from the actual earlier witnesses, with fresh factors and even changes of numerator. A nontrivial test is whether some smaller input **must** lose its witnesses at any trap for the target. Here even the *strong* replies below coexist. They need no scaling from a proper divisor of the query.

| Mandatory test | Disposition |
|---|---|
| F1 odd squares | The profile can have a prescribed negative place, so it need not be a square. Square units locally protect particular periods; no denial of scaled ES on ordinary squares. |
| F2 C-even and 8 | The neighbour may have numerator 8; it is **not the target**. No assertion about 8/11, 8/17, 8/131, 8/241, or the even-C zeros at numerator 4. In particular the nonzero intercept in §3 is essential. |
| F3 composites | The stronger replies apply to growing affine inputs on a refinement, not to all composites or to a constant input such as 4545. The ordinary oracle need only give an ordinary answer. |
| F4 restricted zeros | No positive one-line inference. The prime realizations are deliberately soluble by a fresh ★ class after the tests are frozen. No assertion that this happens at the 14 ★ zeros or that the controls 2521 and 3361 have any missing ordinary witness. |

`FRONTIER.md` §4: the construction keeps the **full** class at each moving modulus, not just its sign. It neither takes an average as a lower bound at a prescribed prime, nor transports a square relaxation, nor asserts a height lower bound for all algorithms. The average over auxiliary primes r below is for building a trap. The oracle-free polynomial obstruction is known in substance (Mordell–Schinzel via ET p. 8; `POINTWISE_SIZE.md` §3). `Z53_NONCRTLOGIC.md` treats finite-valued oracles and `notes/z108/NUMERATOR.md` §4 treats guaranteed prime queries. Our template for the adaptive tree and polynomial defeating replies is `notes/z108/ADD.md` §8 Theorem D: there the target is Goldbach, ES queries can have arbitrary size, and one can plant a single root and scale a small prime's triple. Here **ES is the target**, so the profile must stay sterile while planting numerical replies for arbitrary formed `q<p`, **including composites**. The multi-digit choice of Theorem A dilutes the cost of each plant, even though its relative density is only polylog(r)/r, below the dense conditions of `notes/z111/BLIND.md` §§1–3. Lemma B controls competing mixed periods; §5 allows floors, gcd and modular inverses and obtains unconditional failure of the transfer on a progression of soluble primes. No external priority search or claim.

## 1. Statement; the distortion account

Use the seven families and actual periods of `notes/z78/WILD_ES.md` §6, with unit residue classes split into atoms. A profile is a point of `∏_l ℤ_l^×`. Call it sterile if no atom holds. In particular no positive polynomial triple for 4/P on a progression through it exists, by ET Prop. 1.9 (the polynomial-solution classification; see also §5 below). Each atom avoids unit squares by ET, as in `EXPONENT_COVERING.md` Theorem 1.2.

**Theorem A.** For any sufficiently large prime L there is a sterile profile α with `α≡1 (840)`, nonsquare at L and square at every other prime, with the following simultaneous properties.

* For each nonzero `F∈ℤ[P]`, all `F(α_l)` are nonzero and are units at all but finitely many l.
* Put `Q=(AP+B)/C`, `A,C>0`, `B≠0` integers. If Q takes integral values at α (i.e. `C|Aα+B`), then for every integer `m≥1` there are infinitely many distinct polynomial triples for `m/Q` through α of the form

      m u v d = Q+u+v,     (u v d, Q u d, Q v d),                    (1)

  with `u,d` constant and v affine. We have `(Q,u v d)=1` unless m is odd and `Q(α)` even; then (1) cannot be strict. Other strict Type II shapes are not excluded: e.g. `1/Q=1/(Q+1)+2·1/(2Q(Q+1))` works for every even Q. If `Q(α)` is a unit at every prime dividing `2m`, there are also infinitely many of the form

      m r d = Q e+1,  r+1 = c e,    (Q r d, r c d, c d),            (2)

  with `r,c,e` constant, d affine and `(Q,r c d)=1`. The r here is prime. These are strict Types II and I in the sense of divisibility by **the whole Q** with the remaining slots coprime to Q, not a condition that the three denominators have gcd one.

“Through α” means each individual formula has a finite modulus on whose class through α it works at **all sufficiently large positive integers P**. Any finite list works together after refinement. There is no simultaneous finite modulus asserted for the infinite family. In particular this is not a claim at any particular prime. We can replace the one negative place by any prescribed nonempty finite set beyond the absolute starting threshold, leaving the others positive.

Here are the estimates on a growing history of *whole* local coordinates. They are the constant-D version of `notes/z111/BLIND.md` §§2–3. Write `D=32`, `W(u)=D^{ω(u)}/φ(u)` and `N_n` for the number of atoms at n counted with parameters. For fixed j and k,

    Σ_{P⁺(n)≤Y} N_n^j τ(n)^k/n ≪ (log(3Y))^{O_{j,k}(1)}.           (3)

Use the polylog harmonic moment up to `exp(log³(3Y))` from BLIND §2; beyond it sum dyadically in `log n` by Cauchy with the doubled moment and the Rankin tail `≪log^{O(1)}(3Y) exp(−log n_min/log(3Y))` for the harmonic mass of Y-smooth integers, from Mertens. Extra fixed powers of τ enter by Hölder and the same Euler products. The ordinary moment follows also by the elementary divisor argument in §2 below.

In (3)–(7) the summation indices u,v are co-periods, unrelated to the donor parameters in (1). For an atom E with period `q^i u`, `P⁺(u)<q`, write `E⁻` for its condition on u. At each prime q still ahead, sum over all ordered pairs E,F ending at q, of respective periods `q^i u,q^{i′} v`. Drop pairs with inconsistent old conditions, or contradicted by the history. For the others with `h=[u,v]` (lcm), give weight

    D²/(φ(q^i)φ(q^{i′})) · ∏_{l^ν∥h, l still ahead} D/φ(l^ν).      (4)

The potential V is the sum over all such q. At empty history the tail with `q>Y` costs `≪log^K(3Y)/Y` for an absolute K. Indeed use `2N_{q^i u}N_{q^{i′} v}≤N_{q^i u}²+N_{q^{i′} v}²`, `Σ_{i′≥1}1/φ(q^{i′})≪1/q`, and

    Σ_{P⁺(v)<q} W([u,v]) ≪ W(u) τ(u)² log^{O(1)}(3q)

by Euler factors (at `l^ν∥u` the extra factor is `ν+1+1/(l−1)`). Now (3) on dyadic blocks gives the bound.

If `V≤1`, at the next prime q the fraction forbidden by current atoms is at most

    w_q = Σ_{E ending at q, E⁻ true} 1/φ(q^{i(E)}) ≤ 1/D,

since the q part of V is `D² w_q²`. The strictly later terms mentioning q have Haar-mean after drawing q equal to their old cost divided by D. Outside a further fraction `≤1/D` these terms do not increase in sum, so `V≤1` persists. At odd q we may prescribe a square or nonsquare and exclude up to `1/8` of all units for auxiliary constraints: the remaining good set has measure at least `1/2−2/32−1/8=5/16`, so uniform sampling there has density at most `16/5<D` relative to Haar. Start by independent square units through a sufficiently large absolute b, conditioning on `1 (840)` and `V≤1`; the latter costs at most a factor two by the tail estimate and Markov (conditioning on `1 (840)` costs a fixed factor). Everything so far avoids all finished atoms. We may avoid all algebraic local values, a countable null set at each place.

At any **finite** stage with past rare interventions, we will have a law on histories with

    Pr(any one residue mod u) ≤ C₀ W(u)                               (5)

for u supported in the history. Ordinary sampling as above extends (5) with unchanged `C₀` by conditioning. It is important to keep the law, **not** to fix all digits of the history to deterministic values. `C₀` can be arbitrarily large, fixed before choosing the next exceptional prime.

## 2. Interference at a prime with unusually many available shifts

Let `R→∞`, `M=R^{o(1)}` an odd positive integer. For primes `R<r≤2R`, define

    H(r)= Σ_{i≥1, P⁺(u)<r, u∉{1,4}} N_{r^i u} W(u) r^{1−i}.

In the two rows with `e|a+b` and period `4ab` we count only coprime a,b. This loses no union: e is a unit modulo ab, hence divides `(a+b)/gcd(a,b)`, giving the same hit at the reduced pair. Use these reduced lists throughout. We omit `u=1,4` only in H: they cannot hit when the coordinates at 2 and r are squares. In fact in the single-L construction only periods divisible by L can hit, but we need not use that smaller list.

**Lemma B.** With an absolute exponent K, uniformly for the above M, summing over **primes** r,

    Σ_{R<r≤2R, r≡−1 (M)} H(r) ≪ (R/M) log^K R.                      (6)

We enlarge the r-sum to all integers in the progression only for the divisor majorants below. In §4 this bounds the sum on a subprogression modulo `M₀ M` (possibly even), using only the odd M of (8).

This is not inferred by dividing an unrestricted moment by M. For example `τ(r+1)` can be huge throughout this progression; this is exactly the kind of factor that has to be removed or paid.

**Proof.** Terms with exponent ≥2 cost `≪√R log^{O(1)}R` even without the progression, by Cauchy: bound the sum by `O(R)` times the smooth harmonic sum of `N_n τ(n)^{O(1)}` on n divisible by some `r²` in the range, then use (3) and the harmonic mass `Σ1/n ≪ (log R) Σ_{R<r≤2R, r prime} 1/r² ≪ 1/R` for this subfamily of `2R`-smooth n (Mertens and the prime counting upper bound). For exponent one use the row counts of `notes/z111/BLIND.md` §2 (bullet list) and the table of `notes/z78/WILD_ES.md` §6. The I2 and II3 rows cost at most `τ₃(ru)` each, I3 at most `τ₃(ru)2^{ω(ru)}`, hence only polylogarithms per r after harmonic summation by Euler products. The remaining divisors to average, besides factors `τ(u)^{O(1)}`, are bounded by fixed powers of τ of

    r u+1                      (II2, u>1),
    r A+b                      (I4, II1, 4Ab=u, (A,b)=1, A≠b),
    4 r A² d+1, 4 r² A² d+1    (I1, 4Ad=u).                         (7)

The two I1 entries correspond to r in d or in a of `4a²d+1`, respectively. In II2 use `τ₃((ru+1)/4)≤τ(ru+1)²`. In the second line `A=b` would mean `A=b=1`, thus `u=4`.

Use the following elementary estimate. On an interval of length T, if `0<|F(t)|≪T^c` and F has at most two roots mod each prime power, the sum of `τ(|F(t)|)^j` is `≪T log^{O_{c,j}(1)}(3T)`. As in BLIND §2, group the prime factors ≤T into successive maximal blocks of product ≤T; the number of blocks and the number of larger factors are bounded. Majorize by a constant times `Σ_{d|F(t), d≤T} τ(d)^{O_{c,j}(1)}` and sum by roots. Zeros may be omitted.

For `u≤R⁴` fix the other variables, enlarge r to all integers `r=Mt−1` in the interval, and divide each polynomial F in (7) by `g=(M,F(−1))` (F here viewed as a polynomial of r). The resulting polynomial in t has at most two roots per prime power. Off M this is the usual linear or unit quadratic calculation (at 2 the quadratic is odd). At a prime dividing M, either the constant is a unit and the variable coefficients vanish mod that prime, or the linear coefficient is a unit and the quadratic coefficient, if present, vanishes there. Indeed for the linear forms the slope and `F(−1)` are coprime, and for `4r² A² d+1` the derivative at −1 is a unit at every odd divisor of `4A²d+1`. The assertion then follows by lifting. Values are bounded by a fixed power of `R/M`. The extra divisor cost is at most `τ(|F(−1)|)^{O(1)}`. None of these constants vanishes; their absolute values are

    u−1,  |b−A|,  |1−4A²d|,  1+4A²d.

The weighted harmonic sums over `u≤R⁴` and the displayed splits cost only `log^{O(1)} R`: remove fixed τ-weights by Cauchy, then on dyadic rectangles sum over the larger variable by the same root bound (for the difference omit zero), with boundedly many powers of the larger scale in the value bound. This proves the claimed total for this range.

For `u>R⁴` fix r. On dyadic blocks in u, or dyadic rectangles of the indicated splits, average over the larger variable. Its scale is `≫R²` in a split, so the polynomials in (7) still have size bounded by a fixed power of that scale. The quadratic root bound is as before. In `rA+b` the slope r when varying A causes no problem since `r∤b`; when varying b the slope is 1. Remove smoothness for these upper bounds, retaining `r∤b` where needed. Thus the harmonic sum up to U in this range with any fixed powers of the divisor weights is `≪log^{O(1)}(3U)`, uniformly in r. To restore the infinite smooth sum, take blocks `t<log u≤2t` with t doubling from `4 log R`, **entirely inside** `u>R⁴`. Cauchy on the *sum over splits* per u costs at most τ(u) times the sum of squares, so the first harmonic Cauchy factor on each block is `≪t^{O(1)}` by that uniform moment. The second, from Rankin as in (3) with `Y=2R`, is `≪(log R)^{O(1)} exp(−t/(2 log(2R)))`. The product sums to `log^{O(1)} R` per r. There are `O(R/M)` integers in the progression. All log exponents are absolute. ∎

## 3. Planting a strict donor

Return to the donor notation (1)–(2): fix `Q=(AP+B)/C` and m as in Theorem A. We perform one task, either (1) or (2), and can repeat it with larger r. All finite data below may depend on the task and the previous interventions. Take the current history through T beyond 2, L, all primes dividing `mABC`, and any auxiliary sign prescriptions. For (2) assume Q is a unit at `2m`. The status of integrality and these unit tests is a finite congruence choice; we specify how to handle the choices of histories in §4. Write S for the primes ≤T at which Q is zero mod the prime. From now on require Q nonzero mod every later prime.

Choose a fixed large integer J and distinct primes `l₁,…,l_J>T`. We will use

    k=⌊(log R)^{1/4}⌋,    M=(l₁⋯l_J)^k,    u=h ∏ l_i^{j_i},    1≤j_i≤k.    (8)

Here h is fixed before R. In (1) use `r≡−1 mod m h M`, `Q≡−u mod r`, giving `v=(Q+u)/r`, `d=(r+1)/(mu)`. Require h prime to every prime ≤T and require `v_s(r+1)=v_s(m)` for `s∈S`, omitting `s=2` if m is odd. These are consistent extra fixed progressions: at odd `s∤m` avoid −1 and 0, and at `s|m` prescribe `r≡−1+s^{v_s(m)} mod s^{v_s(m)+1}`. At a successful placement `(Q,u)=(Q,d)=1` imply `(Q,v)=1` by `rv=Q+u`. This last assertion, as well as (1), holds on a finite progression, since u,d are fixed and `r∤Q`.

For (2) call the variable in (8) e rather than u. Require `e≡−Q^{-1} mod m` by choosing h in this class and all `l_i≡1 mod m`. The class uses the finitely many digits of Q through T. Take h coprime to all primes ≤T. Use `r≡−1 mod hM`, `Q≡−1/e mod r` and `r≠−1 mod s` for `s∈S` (all odd and prime to m). Then `d=(Qe+1)/(mr)` and `c=(r+1)/e`; r and d are coprime to Q by the identity and the class at r, and c is coprime by construction. Again this requires only a finite progression once r is fixed.

The respective target digits for P at r are

    −(Cu+B)/A,       −(C+Be)/(Ae).                                 (9)

We want many **square** choices at each of many r. Pick a fresh odd prime ρ avoiding `mABC` and >T. Use CRT to choose h in (8) such that `ρ∥Ch+B` or `ρ∥C+Bh`, respectively; h is a unit at ρ because `B≠0`. Take the primes `l_i≡1 (ρ²m)` distinct, avoiding h. Then ρ divides to odd order the numerator of each digit, is prime to its denominator and is absent from the modulus of the fixed progression for r. That progression has modulus `M₀ M` with `M₀` fixed, and is reduced. In each case all `k^J` digits are distinct reduced residues for large r, since their rational heights are `R^{o(1)}` and the maps in (9) are injective.

For clarity we record the unconditional prime input. Along unbounded R, the prime number theorem in every reduced class mod `d≤exp(C₁(log R)^{1/4})` holds on `(R,2R]` with relative error `o(1)` for any fixed `C₁`. Indeed use the clean scales U of `notes/z79/WILD_ES.md` §8: for `U_i=2^{2^i}` infinitely many i have the box `β>1−c/log U`, `|γ|≤U⁴`, free of nontrivial Dirichlet zeros for all primitive conductors ≤U. The classical zero-free region leaves only a possible real exception; if every late i had one, Landau–Page uniqueness at the next scale would force the same character forever (choose c small enough), impossible. Set `R=exp((log U)²)`. The truncated explicit formula up to height between U and `U²` gives error `≪R exp(−c'√log R)` per character, absorbing logarithms by the standard zero count, the truncation error and imprimitive corrections. This suffices by orthogonality.

For each digit separately the extra quadratic character in r is nonconstant on the progression by its prime ρ. Its conductor and the lcm with `M₀ M` are in this PNT range, by (8). Thus asymptotically half the primes in the progression make that digit square. By summing over the digits, a positive fraction of the progression primes admit at least `k^J/4` square digits. There are `≫R/(M log R)` such primes. We can insist that every digit parameter u or e used exceed any earlier constant bound by deleting boundedly many. This proves the required supply for the two prescriptions, subject to the parity qualification in (1).

**Why the intercept matters.** At `m=4` in (1), `r≡−1 mod 4u` gives `(−u/r)=−1` by quadratic reciprocity and the supplement at 2. Thus Q has a nonsquare digit at r while P has a square digit there. The prime ρ making the character variable uses `B≠0`. Dilations cannot be admitted in general: at `Q=2P`, `8/Q` would solve `4/P` through the sterile profile.

**Even Q and odd m.** In this case `muvd=Q+u+v` with `uvd` odd is impossible. An ordinary (not strict) formula of the very same shape works without change by dropping the coprimality requirement at 2 as indicated.

## 4. Making all placements and preserving sterility

Here are the quantifiers for keeping the same history law. Schedule countably many tasks, each affine pair and m, and both types with their indicated qualifications, infinitely often. Also schedule every nonzero integral polynomial F, requiring `F(α_l)≠0 mod l` at every **future** place once activated. Before activating constraints, extend by ordinary sampling to a large enough T that the sum of degrees of all currently active polynomials, including the new ones, excludes at most `1/8` of the units beyond T (go beyond all content primes). In a donor task include `AP+B` in the list. The condition `Q≠0` at future places will thus be enforced. On the finite history through T one may condition on any positive probability choice of the needed finite digits, including the set S and `Q mod m` when integral; this merely increases `C₀` in (5) by a finite factor. Skip an inapplicable task.

Now choose a large clean R and the good progression primes r of §3. Extend the law by ordinary sampling up to the prime before r. At r instead sample uniformly on the square digits of (9) just obtained, Haar within a digit. Use the same rule for all histories under this law, without conditioning on goodness at r yet. We have `≫k^J` digits and the density inflation relative to Haar is `O(R/k^J)`. The active polynomial exclusions remove only boundedly many digits. By (5) the probability of hitting any atom ending at r is at most

    O(C₀ H(r)/k^J),

because a single atom of period `r^i u` (co-period u) needs its old part and then has probability at most `O(r^{1−i}/k^J)` at r; the omitted co-periods cannot hit. By (6), averaged over the good r this costs `O(C₀ log^{K+1}R/k^J)`. Moreover the expected potential of the strictly later terms after this sampling is at most `O(C₀ log^K R/k^J)` by the empty-history tail estimate of §1 and the same density inflation. In detail the probability of meeting any specified revealed part of h in (4) is at most (5) times `O(R/k^J)`, and the unrevealed part retains its factors W. Use the larger absolute K in the two bounds. Take `J>4(K+3)` once and for all; the constants depending on h, T, J and the chosen primes are harmless as R goes to infinity. Hence there exists a good r at which with probability `>1/2` all current conditions hold and the new potential is at most 1. Condition on this event. (5) still holds with a new finite constant. The argument does **not** assume an individual prescribed sparse digit can be inserted for free.

After each stage the set of whole histories through the current prime meeting all the requirements so far is nonempty. To pass to the limit keep the chosen r and digit lists and all the finite old congruence conditions used at that stage. Every condition needed in the conclusion is closed: failures of individual ET atoms, old digit restrictions, nonvanishing mod future primes, and the donor prescriptions. Each finite subset is realized by a later law, so compactness gives α. To ensure nonvanishing at the finitely many places of F before activation (the null-set exclusions alone would not pass to the limit), at activation also condition on a positive-probability choice of their **finite valuations**, a countable partition of full measure by (5), and record the clopen requirements. Repeating (1) with different u gives distinct unordered triples eventually: the two Q-slots have ratio `v/u=(Q+u)/(ru)`, distinct as functions. Even in the parity exception, `uvd/Q→(r+1)/(mr)` is not an integer. For (2) the ratio of the two Q-free slots is r. This proves Theorem A with the stated parity qualification.

## 5. Ordinary primes: no bounded induction tree in this model

Here ★ denotes `4uvd−u−v=p`, the `c=1` Type II line of `FRONTIER.md` §2.1, i.e. (1) at `m=4, Q=p`.

**Theorem C (unconditional relative to §0, without H).** Fix a finite tree as follows, **before** choosing L and p. The target is any positive integral triple for `4/p`. The tree may use:

1. p, rational constants, and the actual least quadratic nonresidue of p (even the first fixed number of nonresidue primes); field operations, floors, gcd, and least nonnegative modular inverses when defined. Each branch has a fixed finite number of arithmetic and oracle gates. Any tests with finitely many outcomes are allowed, even noncomputable, provided they only **select branches**, not supply unbounded numerical data. We can test all branches in parallel. Undefined operations can be discarded or given a fixed error symbol.
2. At any integer `2≤q<p` it can ask for representations of `m/q` as a sum of three positive unit fractions, with m from a fixed finite list of positive integers, or a failure symbol if there are none. It can ask for any fixed number of distinct unordered answers (all of them if fewer), consistently on repetitions; the order and choice are adversarial. In particular it may ask for ES at **any smaller input it can form**, including composites, and use a reply to construct later inputs. Constant queries get honest constant answers, not an assumed positive theorem. At every *growing valid* query the adversary will actually give the requested number, even of shape (1), and it may separately be asked for the same number of shape (2) when `(q,2m)=1`. Invalid queries get an error symbol. This is not a promise to test special shapes on unqualified inputs.
3. For each of the three output slots one may even predict any integer root of any of finitely many polynomial equations over the final registers. The specialized equation must be nonzero in its output variable. This includes rational readings. Roots are not fed back into computations.

For **each** fixed prime L above an unspecified absolute threshold (or each fixed increasing list of primes with first prime L above that threshold), there is a reduced progression inside `1 mod 840` such that **every sufficiently large prime there** has that least nonresidue (or initial list), is soluble even on ★, yet a consistent selection of replies defeats the tree. L is constant on the progression; p is a square modulo every prime below L. This says nothing for a restriction such as `(11/p)=−1`, nor for a least nonresidue required to grow with p. The adversary may choose the consistent lists separately for each p.

If a guarded step “all `2≤n<p` satisfy ES ⇒ p satisfies ES” were implemented by such a tree, correct for all primes above a checked base and for every legitimate reply, ES would hold by induction. All ordinary ES requests would then have honest positive answers, so Theorem C would contradict that correctness. This reasoning does not grant solubility on the whole lower segment for other oracle numerators unless the induction also proves it for them; e.g. `8/11` already fails. See §0 for the exclusions, in particular reductio from target failure.

**Freezing the data.** Work in successively refined progressions `p≡α mod N`, initially including the finite signs in question through the last named prime and 840. Reciprocity fixes the signs. On all branches keep finitely many rational expressions in p. A floor of a rational function reduces by polynomial division to the polynomial part with a constant fractional correction after refinement (its proper part tends to zero with fixed eventual sign, including at a tie). A nonpolynomial rational function is eventually nonintegral by the same rational-grid argument. Integrality of polynomial inputs and their strict size conditions stabilize after refinement. Distinct rational functions not identically equal agree only finitely often. To take integer gcd, clear constant denominators and remove the polynomial gcd; the gcd of evaluations of the coprime residual integer polynomials divides a fixed nonzero integer by polynomial Bézout, hence is fixed by congruences. Zero arguments are direct.

For the inverse of X modulo Y, take `Y>0`, `(X,Y)=1`; constant Y is immediate. Otherwise X,Y are coprime over ℚ[P] since a common nonconstant integer factor after clearing denominators would force an unbounded gcd. Write `U X+V Y=E` with U,V integer polynomials, E a positive integer. Some `0≤j<E` has `E|U+jY` and `E|V−jX`: indeed subtract E times an integral solution of the Bézout equation at this input, leaving an integer multiple of `(Y,−X)`. Choose j by congruences and reduce `(U+jY)/E` by a floor. This uses exactly the univariate hypothesis.

Each growing valid q must now be affine `(Ap+B)/C`, `A,C>0`, `B≠0`. Higher degree cannot stay strictly below p, and a positive rational multiple of a large prime p that is integral has integral multiplier. Its integrality holds at α by refinement. The upper bound on q is essential: a query at `(m,q)=(12,3p)` would directly return a `4/p` witness. Apply Theorem A and further refine *through α*. The witness polynomials are valid on the entire new tail. Use a fixed ordered list per identical query and take initial segments, enlarging it if necessary. Constant arguments have actual finite lists (sort and bound the next denominator by the remaining length divided by the positive residual); the same is true if special shapes are asked for. Thus every path has consistent rational register descriptions. Nothing requires the path selected by arbitrary tests to stabilize. One may use the same lists on all paths; there are only finitely many descriptions and accidental coincidences disappear. For a finite tree with list requests of different lengths one can also supply the maximal requested length on the first instance. Ordinary and separately requested type lists are different oracles, indexed by the **pair** (m,q), not its reduced fraction; the ordinary list can always use (1) at growing queries. The answers are locally honest; a branch test cannot request an arbitrary numerical q supplied by the test itself, nor read out an entire table of independent witnesses indexed by all q below p.

**Blocking the output.** Clear denominators in each prediction and factor over ℚ[P,T]. Discard identically zero readings and factors of degree zero in T (eventually nonzero). Each factor of T-degree ≥2 is excluded by a fresh prime: specialize P to a nonzero integer t retaining irreducibility in T and the same degree by Hilbert irreducibility. The transitive action on roots contains a derangement by the fixed point average (Jordan's lemma). By Chebotarev choose an arbitrarily large prime avoiding t, the leading coefficient and discriminant where the specialization has no root; impose `p≡t` there. **Do not impose these choices yet.** The linear factors give only rational outputs. Nonpolynomial outputs eventually fail integrality. Refine first **through α** so integrality of all polynomial readings is decided. A triple of them would have to satisfy the reciprocal identity identically (else only finitely many successes), be eventually positive and be integral through α. This would give a primitive class solvable by polynomials in the precise sense of ET p. 7–8 (`sources/elsholtz-tao-1107.1010.pdf`, definition preceding Prop. 1.9). By that proposition its large primes would lie in a finite union of the seven families. Refining through α to all the corresponding periods and using Dirichlet contradicts sterility. Thus **every** rational output is blocked already on one fixed progression. Now impose the fresh derangement conditions by CRT away from this progression modulus, without trying to match α there.

Finally for a fresh prime `f≡3 mod 4` impose `p≡−1 mod f`. This plants (1) at the target, `u=1, d=(f+1)/4, v=(p+1)/f`. All conditions belong to one reduced progression, proving Theorem C by Dirichlet. In particular no appeal is made to realizability of the entire infinite profile by one ordinary integer.

## 6. Adding factorizations (conditional only)

**Corollary D (CONDITIONAL on Schinzel H).** In Theorem C one can add full factorization of nonzero integer registers, with the conclusion now for infinitely many such primes, not for every large prime on a progression. One can select any divisor or prime factor, and iterate over the actual factors or divisors at a gate with a fixed finite subtree per entry, as long as the resulting *formal* tree is finite. No unrestricted iteration assertion.

Use the univariate formal-prime mechanism of `POINTWISE_SIZE.md`, `Z53_NONCRTLOGIC.md`, now at the profile α of Theorem A (nonsquare at L). Factor each growing, integer-valued polynomial over ℚ as a rational scalar times powers of distinct primitive irreducible integer h, with positive leading coefficients. For each h the content `C_h=∏_l l^{v_l(h(α_l))}` is finite by Theorem A. The formal prime `h(P)/C_h` is integral on a refinement through α, and the remaining scalar is integral by taking valuations there. Signs of the original values are treated separately. These give fixed finite lists of formal factors, so the same reasoning as in Theorem C applies, including the intercept test and the blocking of rational outputs. Collect all h, including P with content 1; take associates only once. Distinct formal primes eventually have distinct values.

In the derangement step require also `h(t)≠0` for every collected h (Hilbert), and avoid their prime divisors. To plant ★ choose a positive integer u with `h(−u)≠0` for every h, then a fresh prime `f≡−1 mod 4u` avoiding those values and impose `p≡−u mod f`. Thus all formal primes are units at all extra places. At the places of the final through-α modulus refine to include the supports and exact valuations for all h, and all primes up through the sum of their degrees. In the progression parameter each `h(P)/C_h` is then an integer polynomial (make the step divisible by each content), irreducible by the linear substitution, with positive leading coefficient. There is no fixed prime divisor of the family: at modulus primes all are units, elsewhere the root bound suffices by primitivity. Schinzel H realizes them simultaneously. This is the only use of H. In particular Theorems A and C do not require even a pair of simultaneous prime values.
