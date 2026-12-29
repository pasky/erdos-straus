# FAN — forcing a ready drop from a prescribed incoming credit

## §0

Result: At each sufficiently large hard p, for any prescribed A up to a small power we construct a level whose unrestricted minimum has exhibited credit A and a forced whole-debt exit into HEIR. Up to subpower size even the previous credit is retained at the exit.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions here not formalized), its prime-character estimate as in [SIGN](../z129/SIGN.md) §2, CRT, reciprocity, [HEIR](HEIR.md) §§2–3 and §1 notation at `d876f4ba8` (two Opus ACCEPT-WITH-FIXES reviews, see HEIR §0; no use of the launch) and [CHARGE](../z129/CHARGE.md) §3 including their inputs. No effective onset.

Scope: **Only one strict drop.** The incoming credit is arbitrary but smaller than the first debt. This does not force any sign on a BIT arrival after a strict drop. Later HEIR tests remain open. The two levels are constructed jointly: only b is carried from debt to a divisor of the next credit by the whole-debt requirement. This is not a transition from an arbitrary state of credit A or a move in a fixed state graph. No compactness, no descent over levels, no ES conclusion.

Review: Opus [specialist report](../../data/z130/xreview/REVIEW_FAN_OPUS.md) `a8f9cb21b` ACCEPT-WITH-FIXES for §§1–3 at `10c22c875`: congruences, locks, exponents, use of HEIR, no rederivation of analytic inputs. The toy search there had incompatible cutoffs and supplied no data (timing correction: director stopped its first run before timeout; the reduced run timed out). Subsequent clarifications including the full s range suggested there, and the separate worked example §4, were not in that pin.

Triage: NULL for STATUS (pointwise partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in class 3 mod 4 at an odd unit square.|
|F2 numerator eight|The square 4 and label 4F−1 enter both congruences, no extra even factor or prediction at 131,241.|
|F3 composites|Prime p used in the sign projection and both gcd calculations, no prediction at 4545.|
|F4 restricted|Not even an integral solution, no restricted prediction at 409,2521,3361.|

All sampling holds p fixed, including near squares. Large counts are of unpaid minima: payment at the tied modulus would still be needed.

## 1. Statement

Use HEIR §1 with `L=log p, w=log L, X=X₁=p^.05, J=J₁=⌊L^.8⌋` and p prime in the six Mordell classes. At a direct level `k≡3 mod 4, 0<k<p, x=(p+k)/4` minimize `u/d` over all `G|x, u>0, k|T+4Gu²` for either `T=1` or `p`, `d=(u,x/G)`; the exhibited credit is `Gd`.

**Theorem.** For every integer `1≤A≤X^.1` and **any** integer `1≤s≤exp(.001 J)` there are two Type II lifts (`T=p`) attaining unrestricted minima, with (credit, debt)

    (A,b) → (bs,c),    X<b<2X,    X exp(−.001J)<c<2X exp(−.001J).

There are at least `X^(.5−o(1))` choices of b and for each at least `exp(.5J)` distinct c in **stage 2 of HEIR**, so further transfers are ready subject to its tests (1), with banks chosen in this proof. In particular when `A≤exp(.001J)` take `s=A`: the exit pays the full previous price `Ab`. Compare the incoming credit A to the debt drop factor `b/c`: their ratio `Ac/b` is of constant order for `A=⌊exp(.001J)⌋`, but `o(1)` for `A≤exp(.0005J)`.

If A was itself an earlier debt we have a rise followed by a drop, not two drops. This distinction is substantial: both b and c exceed A by a power. Compare the partial payments with prescribed D in CHARGE §5; we get no compactness here. Our starting b need not be reached by any decreasing step.

## 2. Choose the two complementary labels in the other order

Take a prime `t∈(X^.22,2X^.22]` split for `−p`, `t≡4A−1 mod 8A`. Indeed the class is a unit, the nonprincipal twist by the quadratic sign is ramified at p, and the main log weight `≫X^.22/A` dominates the GRH error `O(X^.11 L²)`. Thus `ℓ=(t+1)/(4A)` is odd (convenient, though only coprimality with b is needed in the gcd). Choose a root class `p+4A²b²≡0 mod t` avoiding `4bs≡1 mod t` (at least one of the opposite unit roots works). At each prime of ℓ prescribe a unit b also avoiding `4bs≡1`; possible even at 3. These classes ensure

    k₀=(p+4A²b²)/t,   t x₀=A(pℓ+A b²),   (b,x₀/A)=1,

where `x₀=(p+k₀)/4` and `t` is coprime to A. This gives `(G,u)=(1,Ab)` and `(credit,debt)=(A,b)`.

Use HEIR's banks, avoiding all primes of `A s t ℓ` in the choices of P and D at every stage. Only `O(L)` primes are excluded; their deletion costs `o(1)` in the uniform character means in HEIR §2, and leaves plenty for disjoint choices. At stage 1 use just one bank product `P=P_{1,1}` for the chosen s, prescribing

    D₁³ M₂ | b,       4bs−1 ≡ P mod P²

instead of the simultaneous first-stage tests. Later stages are unchanged. Write `N=D₁³ M₂ P² t rad(ℓ)`, so `N≤X^(.44+o(1))` by HEIR §2. These prescriptions and the old classes are a single class `b≡v mod N`.

Now **insist on a prime** `q=(4bs−1)/P` with `(−p/q)=(−p/P)` (Jacobi symbol on the right). As b runs over its class in `(X,2X)`, the candidates form a progression of step `4sN/P` in an interval of length `4sX/P`. The class is a unit: q is `1 mod P`, the conditions at t and ℓ avoid zero, and no prime dividing `4s D₁ M₂` can divide `4bs−1`. Thus the GRH estimate again gives log weight `≫X/N` against `O(X^(.5+o(1)))`; here the modulus is coprime to p and the interval endpoints are `X^(1+o(1))`. In particular we get `≥X^(.56−o(1))` choices, stronger than stated. This long-progression argument would break down for `t≥4A−1>4b` in a decreasing arrival.

## 3. Force the exit, not just its sign

At `n=4bs−1=Pq`, use the binary criterion HEIR (1). For `f|P`, `f>1`, we have `log f≤log P≤J(30w+log 2)<.01 Jw³` for `w>55` (just this inequality, not overall onset); HEIR §2 property 1 finds a prime r of `D₁|b` with `(r/f)=−1`. Since `(r/n)=1` by reciprocity for every prime `r|bs`, including 2 if present, taking complementary divisors excludes every proper nontrivial annihilator (n squarefree). At n itself `(−p/n)=1` by the prime choice. Thus the test passes.

Apply HEIR §3 with this one s and `F=bs`. The only change for a growing s is the target interval length: for `M=M₂` it is `X exp(−.001J)/(Mn)≥exp(−.003J)` eventually, still much larger than the discrepancy and the summed errors there. Its coprimality hypotheses hold by construction. We obtain `G=g a²|F`, `c²≡−4pG mod n`, `(a,c)=1` with the claimed number and stage of c, and `u=(F/G)c`, `k₁=(p+4Gu²)/n`. In particular the displayed credit is F (not necessarily so after extracting squares).

Both k are direct since the positive numerators are `p+o(p)` and the labels exceed 1 and are 3 mod 4. For both lifts `Gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95+o(1))`, and the debts are `≤p^(.05+o(1))`. After square extraction at the exit as in HEIR §3 the debts are unchanged. Both left sides of CHARGE §3 (2) are `≤p^(.7+o(1))`, proving the locks. ∎

## 4. A hand-checkable example of the credit and debt identities

This illustrates the two locks, **not** the asymptotic sampling, a stage-2 prescription or a third move. Take

    p = 61160948997075243844593554620623245978519108195450881,
    A=s=2,  t=103,  b=14958,  n=119663=17·7039,  g=3,  a=1,  c=11.

Here `840·2^140 | p−1`; modular powering gives `11^((p−1)/2) ≡ −1 mod p`. Thus every prime divisor has predecessor divisible by `2^140` by the order of 11, and `p<2^280` proves primality. The two (label, G, d, h) rows are `(103,1,2,14958)` and `(119663,3,9972,11)`. To replay, for each row form `u=d h`, `R=G u²`, `k=(p+4R)/label`, `x=(p+k)/4`. Direct substitution gives integral direct k, `G|x`, `(u,x/G)=d` and both strict inequalities of CHARGE §3 (2) with `W=h`. Thus the **minimum debt** falls from 14958 to 11 and the displayed credit rises from 2 to 29916. The exit pays the full previous price, but 11 is still larger than 2.
