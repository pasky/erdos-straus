# HOLLOW — canonical replies below a putative first failure

## §0

Result (§§1–4): At soluble primes, fixed finite induction trees can be defeated even with **canonical** answers on arbitrary smaller inputs: (A) triples ranked by decreasing z or xyz and least-x replies, without a numerical least-nonresidue register; (B) least-x replies with that register; (C) B plus the first K ascending lex triples, conditionally.

Result (§§5–8, D, different primes): Unconditionally, fixed trees in the numerical inputs `(p,r)` fail on refinements of the r-adic endpoint `−25/3` in (2), where r is the actual least nonresidue. On §5's specific finite menu every ascending lex reply is an explicit rational function of `(p,r)`; the first at `Q=(3p+4)/7` recovers r. Thus D is a two-parameter non-coverage result, not a test of additional information from unknown factorizations.

Label: A PROVED rel. ET Prop. 1.9, [EXPONENT_COVERING](../../EXPONENT_COVERING.md) Thm 1.2, Dirichlet and quadratic reciprocity (no WILD3 profile input). B PROVED additionally rel. [z126 WILD3](../z126/WILD3.md) Thm A, §§1–5 with their §0 inputs incl. BLIND, Lemma B, PNT/Landau–Page. C additionally CONDITIONAL on qualitative Dickson for fixed lists of affine forms.

Label (D): PROVED rel. Dirichlet, quadratic reciprocity, Mason–Stothers (polynomial abc only), [Z66_UCOVER](../../Z66_UCOVER.md) §2 including the ET/Schinzel unit-square obstruction (ET Props. 1.6, 1.9), [z78 WILD_ES](../z78/WILD_ES.md) §6 row table, [z128 WILD2](../z128/WILD2.md) §4 parametrization, [z126 WILD3](../z126/WILD3.md) §5 elementary freezing and §4 here for output blocking. D requires neither Dickson nor WILD3 Thm A. In all parts terminal algebraic predictions also use Hilbert irreducibility, Jordan's derangement lemma and Chebotarev. No priority claim.

Scope: Soluble primes defeating fixed finite trees. **Not covered:** max-z or max-xyz together with the numerical nonresidue register; arbitrary growing donors' lex-least triples unconditionally, even without that register (D is a particular menu); least y or z; complete lists, unbounded search, factorization oracles, or reductio from `¬ES(p)`. Not a proof or disproof of ordinary ES.

Review: Cross-lab, both ACCEPT-WITH-FIXES. [Opus A](../../data/z136/xreview/REVIEW_HOLLOW_OPUS.md) `644fb6806` on `c3a25df3b`: §§1–4, A line by line, B–C at argument level, WILD3 interface only; independent replays of the two plants and (1). [Opus B](../../data/z136/xreview/REVIEW_HOLLOW_OPUSB.md) `1c2b8925f` on `f16e27374`: §§5–8, §5 by hand and three-prime replay at `r=101,K=1`, §6 line by line with symbolic identity replay, §7 at argument level (not a detailed inversion audit), §8 rows, generator translation and blocking by hand; §0 and §§1–4 edits checked against A's fixes, no fresh §§1–4 audit. Inherited results not re-proved; B's presentation fixes below not re-audited.

Triage: BARRIER-SCOPED (merge into B1's smaller-input test, not a separate §6 entry)

STATUS delta: none

Proposed FRONTIER §3 B1 / §4 item 8 (orchestrator only): The fixed-tree obstruction survives canonical least-x, max-z and max-xyz replies, least-x even with the true least nonresidue; with that register, ascending lex too CONDITIONAL on affine Dickson (z136 `notes/z136/HOLLOW.md` §§1–4, PROVED rel. §0 otherwise). D: unconditionally, fixed trees fail on a specific menu whose lex replies are explicit in `(p,r)` and recover r; equivalently, non-coverage at the r-adic endpoint `−25/3`, r varying in a progression inside `101 mod 300` (§§5–8, rel. §0 incl. Mason–Stothers and Z66 §2).

## 1. Exit and statements

For a least ordinary failure p, scaling makes p prime; every `2≤Q<p` has a sorted triple `x≤y≤z` for `4/Q`. The intended exit was a **total induction step**: given p and exact extremal answers on adaptively chosen such Q, return one integral triple at p. The usual direct transfers use a period of the solution (e.g. `4ab|p−Q` or `4ab|pQ−1` in ET letters; [AMPLIFY_EXCEPTION](../../AMPLIFY_EXCEPTION.md) §2); I tried taking canonical answers instead, in particular denominators closest to the thresholds `Q/4` and `Qx/(4x−Q)`, without requiring any common period or slot. The negative result below does not assume the transfer uses those periods. It matters that in [WILD3](../z126/WILD3.md) Thm C the choice of witnesses is adversarial: they can have first denominator bounded **away** from `Q/4` on the scale Q.

Use the finite tree model of WILD3 §5. Fix the tree before p: p and rational constants, field operations, floors, gcd, least nonnegative modular inverses when defined, arbitrary finite-outcome tests (only to choose branches), and even predictions of roots of nonzero polynomials over the final registers separately for the three output slots. Fixed finite numbers of gates, replies and predictions; defined error symbols for invalid requests. The following oracles are for `m/Q` with `2≤Q<p` and m from any fixed finite list of positive integers, indexed by `(m,Q)`. They give the requested initial segments (any fixed lengths), or the entire shorter list. Ties in a ranking are broken by ascending lexicographic order of sorted triples. For least slots, return **only x**, distinct values in increasing order; repetitions counted once per distinct sorted triple are also allowed as a separate oracle.

**A.** Allow least slots and the full sorted triples in order of **decreasing z** or **decreasing xyz**. There is a reduced progression inside `1 mod 840` on which at every sufficiently large prime the tree fails, yet `★` holds (`p=4uvd−u−v`, denominators `uvd,pud,pvd`).

**B.** For least slots alone allow also the actual least quadratic nonresidue as a numerical register, and the adversarial oracles of WILD3 §5. For each sufficiently large fixed prime L the same conclusion holds on a progression with least nonresidue L (the adversarial replies are chosen to defeat the tree; the least slots are honest and canonical).

**C. CONDITIONAL on Dickson.** In B allow also the first sorted triples in **ascending lex** order. The conclusion now concerns infinitely many primes of the progression, not necessarily every sufficiently large prime there. No full factorization oracle is needed or assumed. One may restrict to `4/Q` throughout: the defeat does not rely on empty replies at other numerators.

If a step of this kind worked whenever all smaller ordinary ES instances held, with a checked finite base, it would prove ES by induction. Then its promise would hold even at the soluble primes constructed here, contradicting the corresponding assertion. This does **not** give the same conclusion for a construction using the additional premise `¬ES(p)`.

|Screen|Disposition|
|---|---|
|F1 odd squares|In A the target profile consists of unit squares, excluding polynomial solution classes, not scaled solutions at actual squares. The terminal ★ uses a fresh negative place. In B–C the target profile already has a negative place.|
|F2 numerator eight|The donor may have numerator eight; constant cases return the actual lists, empty e.g. at 131 and 241. The obstruction is at target numerator four, not an implication to eight or the even half of ★.|
|F3 composites|Arbitrary composite donors, no deduction of a strict solution at 4545 or of a restricted solution at 105.|
|F4 restricted primes|No universal claim on any target line at 409,2521,3361. The constructed primes are soluble by a separately imposed ★.|

This is a fixed-tree obstruction, not a count at one prime inferred from averaging, a parity-to-class rule, or a near-square assumption. The new issue for an actual exit is to use more than the bounded number of canonical readings in §1.

## 2. A very large last denominator without choosing the answer

A profile π assigns a unit in `ℤ_l` at each prime l. An identity through it means validity at all sufficiently large integers P in a progression containing π. We first work with **all** coordinates square, `π≡1 mod 840`. For every affine

    Q=(AP+B)/C,       A,C>0, B≠0 integers,

integral at π, and every positive m, we can simultaneously arrange infinitely many individual answers through π with **distinct fixed** `k=mx−Q>0` and `z ≍ Q⁴`. Each uses only finitely many local prescriptions. The implicit constants need not be uniform in the answer.

Schedule the tasks countably often, each time fixing any as-yet-needed old unit-square coordinates at primes of `mC`. Skip nonintegral Q. Fix `g=gcd(m,Q)`, `m'=m/g`, `Q'=Q/g`. Choose a fresh odd prime ρ away from `mABC`, and an arbitrarily large fresh prime h satisfying

    h≡−Q' mod m',           ρ ∥ Cg h+B.

This is a reduced progression by CRT, so Dirichlet applies. At h choose a square unit where `Q'≠0 mod h`. Choose another fresh prime r such that

    r≡−Q'²/m' mod h,       −(Cg h+B)/A is a nonzero square mod r.

This is possible since the quadratic character in r has the extra odd prime ρ in its conductor, absent from h (quadratic reciprocity, CRT and Dirichlet). At r set the digit of π to this square, so `Q'≡−h mod r`. Keep all assigned coordinates and fill remaining places with square units. For this occurrence put

    x=(Q'+h)/m',  N=Q'x,  y=(N+r)/h,  z=(N+N²/r)/h.

Indeed `r|x`, `r≡−N mod h` and `h∤N`; these give integral y,z and `1/y+1/z=h/N`. For P sufficiently large `x<y<z`, `k=g h`, `y ≍ Q²`, `z ≍ Q⁴`. This is not a planting at `Q=P`: the nonzero intercept enabled the extra prime ρ.

**Extremal rigidity.** For any sorted answer let `k=mx−Q`, `b=gcd(k,Qx)`, `h=k/b`, `N=Qx/b`. Then `Q/m<x≤3Q/m`, `y≤2N/h`, and

    D=hy−N,     D|N²,   1≤D≤N,   D≡−N mod h,   z=(N+N²/D)/h.       (1)

These follow by multiplying out the two-term split; conversely use these formulas and check the ordering. In the plant `b=g` since `h∤Q'x`, so (1)'s h is the prime h above and `D=r`. Since `N≤3Q²/b`, a lower bound `z≥c Q⁴` forces `b² h D≤18/c` (use `D≤N`). In particular k and D are bounded. Also `xyz≥c Q⁷` forces `z≥c' Q⁴` since `xy≤18 Q³`. Thus on a refinement through π containing enough planted answers, **every** answer in either requested initial segment has bounded k,D. The least requested x's also have bounded k. With fixed k,D all entries in (1) are rational functions of P after finite residue tests: b is determined modulo k using x, the divisibility by D and the congruence modulo h require only fixed moduli. Eventual comparisons of the functions decide order and repetitions. For a least-x request alone one may simply branch on all the finitely many possible x values, without deciding whether there are other splits at those x's. This proves the freezing input for A.

## 3. Least slots with a supplied nonresidue

For B–C use [WILD3](../z126/WILD3.md) Thm A's **sterile** profile (no ET class in any of the seven families), with its extra nonvanishing/finite-valuation property for each nonzero integral polynomial and sign − at L only. The following is one additional task in that construction. At every integral growing Q as in §2 plant infinitely many distinct **bounded-gap** answers; here bounded means k fixed per answer, not any bound uniform in the list. We do not request `z ≍ Q⁴`.

In the notation of WILD3 §§3–4 take its first digit family, writing t for its parameter u. Use

    r≡−1 mod m t,      Q≡−t mod r,      t≡−Q mod m.

The last condition is added to that task, and the old strictness requirements on its auxiliary letters are **not** imposed in this new task. Thus in WILD3 (8) choose the initial multiplier `h₀≡−Q mod m` (need not be a unit), `ρ∥Ch₀+B` at a fresh prime `ρ∤mABC`; the auxiliary primes `l_i≡1 mod mρ²` avoid h₀. Fix the old digits for `Q mod m` first. The primes r in the proof are now in `−1 mod m h₀ M`, a reduced class, with M the odd varying product there. None of the estimates needs `(h₀,m)=1`: WILD3 §2 Lemma B uses only `r≡−1 mod M`; §3's prime input has a fixed multiplier `m h₀` and the digit `−(Ct+B)/A` still has the fresh ρ. In particular the `≫R/(M log R)` good primes, each with `≫⌊(log R)^{1/4}⌋^J` square digit choices, are unchanged in order. With J as in WILD3 §4 the very same old-atom and future-potential bounds apply, since only the digit family and progression enter them. The finite old conditions, including `Q mod m`, are chosen on a positive-probability part of the current law as in that section. Interleave this task with all the old tasks, requiring t larger than previous ones for the pair; the compactness argument there applies verbatim.

This is the **same placement** as WILD3 (1), where `v=(Q+t)/r`, `d=(r+1)/(mt)` give the other triple `(tvd,Qtd,Qvd)`. Our additional `m|Q+t` lets us take `x=rv/m=(Q+t)/m`, so `r|x`, and use

    y=Qx(r+1)/(r t),        z=Qx(r+1)/t.

These are integral and `1/y+1/z=t/(Qx)`; for sufficiently large P they are ordered after x. Thus `k=t`. In contrast to §2 this only forces `z ≍ Q²`. It suffices to bound k for each requested least-slot list, hence to give finitely many affine candidates at each such request, including with repetitions. This proves the extra input for B.

## 4. Freezing the whole tree

Use the elementary univariate freezing argument of [WILD3](../z126/WILD3.md) §5 and refine **through the chosen profile**. On all branches field operations, floors, gcd and modular inverses preserve finite lists of rational functions in P on a refinement: polynomial division gives floors by a fixed fractional-grid test and eventual sign; after common polynomial factors are removed, polynomial Bézout bounds gcd by a fixed integer; the same Bézout identity with residue corrections gives inverses. A nonpolynomial rational function is eventually nonintegral on each such refinement. Hence every growing valid query `2≤Q<P` on a prime tail is affine as in §2: a positive rational dilation without intercept cannot be integral strictly below a large prime. Constant queries have finite actual lists by successive residual bounds. Apply §§2–3 to every possible query and keep all branches, without requiring the chosen branch or the truth of auxiliary tests to stabilize. In B use the WILD3 replies for its other oracles.

**For C** the only extra forms to factor are affine. For an ascending lex request take enough §3 answers to bound k. At every possible k the divisors in (1) are divisors of `(Qx)²`, with Q and x affine. For each nonconstant primitive integral affine factor F (positive slope) used anywhere in these computations, the value along π has finite positive integer content `c_F=∏_l l^{v_l(F(π_l))}` by WILD3 Thm A. Treat `F(P)/c_F` as a formal prime. After clearing constant denominators the remaining rational prefactor in Q or x is an integer by valuations at π. Equal formal primes are used only once; distinct ones eventually have distinct values and exceed all fixed factors. On simultaneous prime specialization every possible D is thus in a **fixed finite list** of rational polynomials in P. For these lists one can test (1) by rational arithmetic and integrality on refinements, including `N²/D` (or use the actual divisors and the tests on b). Sort, deduplicate and keep the requested answers. This can be done formally before the specialization, collecting further affine factors as later requests are formed on the finitely many branches. No simultaneous primality of nonlinear factors enters.

**Blocking all outputs.** As in WILD3 §5, factor the finitely many terminal predictions after clearing denominators. For a degree ≥2 irreducible factor in the predicted variable, specialize P to an integer retaining degree and irreducibility, then preselect a fresh prime with no root there (Hilbert irreducibility, derangement and Chebotarev). Avoid also zero values and prime divisors of P and all the collected affine factors at that specialization. Reserve these residue restrictions without imposing them yet. The remaining rational roots can only give polynomial triples eventually. A positive polynomial triple integral through π satisfying the equation identically would give a solvable progression, impossible by ET Prop. 1.9 and sterility as in WILD3 §5 (in A already the unit-square obstruction). On a finite refinement through π all such outputs are therefore blocked. Include all requisite signs through L in B–C, and in C also exact valuations of collected factors at their content primes, P itself among the factors, and all primes up to the number of factors, making the progression step a multiple of all contents.

Impose the reserved derangements away from this final finite modulus (choose the fresh primes after the through-π refinement). Finally choose `u>0` with no collected factor vanishing at `−u` and impose `P≡−u mod f` at a fresh prime `f≡−1 mod 4u` avoiding u and those values. This pays ★ with `v=(P+u)/f`, `d=(f+1)/(4u)`. In A–B use Dirichlet. In C the affine formal primes in the progression parameter form an admissible list: they are units at primes of the modulus, and elsewhere each forbids at most one class, fewer altogether than the prime. Take P itself as a formal prime of content one. Dickson now gives the claimed simultaneous specializations.

## 5. A donor whose first answer can name the least nonresidue

For general ascending lex it would be unsafe in A to assume merely that one answer has bounded k and D. A smaller k might require an arbitrarily large D. Here I tried to use that effect to extract a target witness. On the refinements below, however, the entire requested list is computable by rational operations from p and the numerical least nonresidue r. Without the r register the first reply at `(3p+4)/7` supplies it. Thus the obstruction is equivalent to failure of fixed trees in `(p,r)` at (2); it is not an unconditional version of C for arbitrary queries, adaptive menus or answers depending on unknown factors.

**D (unconditional).** Use §1's tree with the true least nonresidue r and the first K ascending lex triples at each of a fixed finite menu of smaller inputs, not the arbitrary donor requests of A–C. Take `K≥1`, `m=4`. Include

    Q=(3p+4)/7,     x=(Q+3)/4=(3p+25)/28,

and allow also any `Q=1+w(r)(p−1)` with `w∈ℚ(R)` such that for every sufficiently large prime `r≡101 mod 300`,

    0<w(r)<1,        w(r)≡3/7 or 3/28 mod r^K.

Examples are `Q=x` of the preceding display as a new donor, and `w(r)=3/(7+r^t)` for any fixed `t≥K`. For each such tree, menu and K there is a reduced progression inside `101 mod 300` such that **for every sufficiently large prime r there** a reduced progression for p inside `1 mod 840` has the following properties at every sufficiently large prime p in it:

* The least nonresidue is r. Each Q is integral in `[2,p)`; its first K sorted triples have `x=(Q+3)/4` and (1) with `h=3, N=Qx, D=r,r³,…,r^(2K−1)`. In particular `3y−Qx` in the first answer is **r itself**, a negative prime dividing `3p+25`.
* The tree fails at p, even though ★ holds. For just rational output readings one may take **all** `r≡101 mod 300` beyond the tree-dependent cutoff. With the numerical r register removed, the first answer still supplies it.

Indeed, for each r start at the profile

    π_r = −25/3 in ℤ_r,     1 at all other primes.                       (2)

It is nonsquare at r by `(−3/r)=−1`. For every listed slope the r-component of Q at (2) is `1−28w(r)/3`, hence `r^K|Qx` on a refinement through (2). All other components of Q and x are 1: take enough precision at primes of the slope denominators to make Q integral and `Q,x≡1` at each prime other than r up to `r^(2K−1)`. Ensure also `Q≡1 mod 4` and `Q,x≡1 mod 3`. Thus x is the earliest possible first slot; the earliest D's are precisely the odd powers indicated, by (1), and `x≤y≤z` for p large at each fixed r. The same refinement can ensure all smaller primes are quadratic residues at p and r is not. The chosen shift is **forced active**, not just Jacobi-admissible, so a square-unit profile at every prime would not have given these data.

The proof uses **polynomials in r**. It does not show (2) avoids all ET classes at any fixed r. The distinction is that a finite tree can predict only certain functions of r on a through-profile refinement, even though it can use all the prescribed answers numerically.

## 6. Signed polynomial box lemma

Use R as indeterminate taking arbitrarily large prime values `r≡101 mod 300`. Take `(N,M)=(3,25)` or `(25,3)`, now weights, and `λ=N+M`. Suppose `a,b,c,d,e` are polynomials in R over ℚ giving positive integers prime to r at infinitely many such values, `a+b=ce`, `m=4d`. Neither of the following systems can hold there, for **any fixed** L or odd j, positive integers:

    P: m a b=R^(2L−1)+e,       N a−M b=R^L H;
    Q: m a b=F e+1,             N a−M b=F H,         F=R^j.            (3)

Here H need only take integer values there; it may be negative or zero. This uses the contacts of [z99 ENDPOINT](../z99/ENDPOINT.md) §§2–3 but the positive-remainder argument of that note is not valid at these weights. This is a lemma over `ℚ[R]` at a negative endpoint, not a numerical depth ceiling as in z99 at positive endpoints, nor the [z78 F₃[T] result](../z78/F3_CONJ.md). We give the degree argument, including the zero branches.

All identities extend polynomially, since a rational function over ℚ integral at infinitely many unbounded integers is a polynomial (divide and use the fixed rational grid). All five letters have nonzero constant term by r-coprimality. Swap a,b and the weights together and negate H if necessary to have `a≤b` eventually. Write `A,B,C,D,E` for the degrees of `a,b,c,m,e`, respectively. In either box `gcd(e,mab)=1` both numerically and over ℚ[R], by (3). If `H=0` then numerically `a=M t, b=N t` with t integral, so `e|28` since `e|28t` and `(e,t)=1`. Then `300|r^(2L−1)+e` or `300|r^j e+1`. Neither is possible: e must be 1 or 7, and all odd powers of r are 101 mod 300.

Here is the form of Mason–Stothers used below. For coprime nonzero polynomials U,V with `R^h|U−V≠0`, `h≥1`,

    h ≤ deg rad(U V).                                               (4)

Indeed `deg rad(U−V)≤1+deg(U−V)−h`, and polynomial abc applies since `U−V` is nonconstant.

### P

We have `A+B+D=2L−1` since `e≤a+b≤2ab` and `m≥4`; `H≠0` gives `B≥L`, hence `A+D≤L−1` and `deg H=B−L`. Define

    R^L J=N m a²−M e,             R^L S=N m a c−λ.

J is polynomial by multiplying the H relation by ma. Then `e S=N R^(L−1)+J`, so S is polynomial too. J is nonzero by parity (e odd), and S is nonzero since N does not divide M. Now

    E ≤ max(L−1, D+2A−L, E−L),

so `E≤L−1`, `deg J=D+2A−L≤A−1`, `A≥1`, `deg S=L−1−E`. Apply (4) to

    m(N a+M b)²−4NM e=R^(2L−1)(R m H²+4NM).

Coprimality uses `a+b=ce`, `N≠M` and `(e,mab)=1`. We get `2L−1≤D+B+E`, so `A≤E`.

Define Z by the equivalent identities

    m a Z=R S J+λ M,            R^(L−1) Z=N a S−M H.

Equivalence follows from `m a H=J−M R^(L−1)` and the formulas above. As `(ma,R)=1`, Z is polynomial, nonzero by the first numerator at zero. Its degree `A−E` is therefore zero. Set `I=m H Z+NM S`. Direct substitution gives

    a I=J Z+M² H,        R^L I=N m a Z−R M m H²−λ NM.              (5)

For the second use `b Z=N² a c+R H²`, obtained by multiplying the second Z identity by `R^L b`. Both J and H have degrees below A (`deg H=A−1−deg J`), so the first equality of (5) forces `I=0`.

This cancellation needs attention. Since J is eventually positive (`D+2A≥L>E`) and H negative, `J Z=−M² H` gives `Z>0`. The second identity in (5) gives `m|λ NM`, so m is constant, `a(0)=λ M/(m Z)>0` and `e(0)=N m a(0)²/M>0`. It also gives

    Δ:=R H J+NM a=λ N M²/(m Z),
    R^(L−1) Δ=N a J−M e H=−M H (N M a/Z+e).

For the middle equality use `b J=N a R^(L−1)+e H`. But the final parenthesis has positive degree A and nonzero constant term, impossible for a divisor of a monomial.

### Q

Use `f=m a c−F, g=m b c−F`; then `b f=F a+c`, `a g=F b+c`, `f g=F²+m c²`. Thus `0<f≤F+2` since `c≤2b`. The three contacts are

    F | N m a²−M,        F | N f²−M m c²,
    F² | (N f+M g)²−4NM m c².

They follow from `N a≡M b mod F`, `mab≡1 mod F` and `N f−M g≡0 mod F`. The first two differences are nonzero by parity; the last is positive by `f g=F²+m c²`. Each pair of terms is coprime over ℚ[R]: use `(F,mc)=1`, the definitions of f,g, and `N f+M g≡−λ F mod mc`.

By (4) `j≤D+A`. But `m a c=F+f` has degree j, so `C=0`, `D+A=j`. The second contact gives `j≤D+deg f`, whence `B≤j` by `bf=Fa+c`. Since `H≠0`, `B=j`, `deg f=A`, `deg g=2j−A`. The third gives `2j≤D+2j−A`, hence `D≥A`, strictly since j is odd. Now

    F(H f+M a)=N a f−M c

has right side of degree at most `2A<j` unless zero, so `N a f=M c`. Thus a,c,f are constant integers. Reduce `a/c=a₀/c₀`; numerically `(f,c)=1` by the defining equation and `(r,c)=1`. Hence `c₀=N`, `a₀ f=M`, `4a₀N | r^j+f`. Since `r≡1 mod 4`, we need `f≡3 mod 4`, impossible for a divisor of 25. For `M=3` this forces `f=3, N=25`, but `r^j+3≡4 mod 25`. This proves the lemma.

## 7. Two scales in the arithmetic of D

A finite tree starts with R and P, specializing **first R to r**, then P to arbitrarily large primes in refinements through (2). The lex answers of §5 are already rational functions of these two registers. The following freezing claim applies also to extra arithmetic after a terminal rational candidate has been formed.

**Claim.** Upon splitting r into finitely many fixed residue classes and omitting bounded r, each register on each branch is given by one of finitely many functions in `ℚ(R,P)` on a through-(2) refinement for P, which may depend on r. Only branch selection can depend on arbitrary tests.

For ordinary univariate operations in R alone this is WILD3 §5, using residue-class **splitting** instead of selecting a single profile. For operations in P, the extra issue is a modulus `T(r)>0` from polynomial division or a Bézout identity, with T an integer polynomial. Take `T(R)=R^v t(R)`, `t(0)≠0`. For any integer polynomial B in both variables, its residue modulo T after specialization through (2) is obtained from

    B(r,1)+t(r) w,       w≡(B(r,−25/3)−B(r,1))/t(r) mod r^v.

Use the Taylor polynomial through degree `v−1` at zero of the rational function on the right, valid modulo `r^v` for all large r. Make this rational polynomial integral at r by adding a bounded rational multiple of `r^v` with fixed denominator (clear denominators and split r into classes); for `v=0` use zero. Reduce the result modulo T by an ordinary floor in R. Thus residue readings at all these moduli are available as rational functions after finite splitting.

For a floor, divide in `ℚ(R)[P]`, apply this observation to the polynomial part with a common denominator T, and use the eventual sign of the proper part at a tie. For gcd, clear denominators of the two integer registers, divide out their common polynomial factor in P, and clear once more so the remaining pair of integer polynomials has a Bézout combination `T(R)≠0`. Their gcd is determined by the two residues modulo `|T(r)|`; restore the absolute common scalar. For inversion of integer X modulo positive Y with `(X,Y)=1`, X,Y are polynomials in P over `ℚ(R)` (integrality at unbounded P) and coprime there (a nonconstant polynomial common divisor after clearing denominators gives unbounded gcd for fixed r). Take `U X+V Y=T(R)>0` with U,V integer polynomials, clearing denominators. Solve

    U+jY≡V−jX≡0 mod T(r).

For consistency, subtract T times an integral Bézout solution for `(X,Y)` from `(U,V)`; the difference is an integer multiple of `(Y,−X)`. Read X,Y modulo T by clearing their denominators and taking residues modulo that denominator times T. Write `g=gcd(X,T)`, `s=T/g`. Since `g|V` and `X/g` is a unit modulo s, take `j₀≡(V/g)(X/g)⁻¹ mod s`. All solutions of the second congruence have `j=j₀+s h`. Consistency gives `s|U+j₀Y`; the first congruence now asks for `hY≡−(U+j₀Y)/s mod g`. This has a unique class since `(Y,g)=1`. Ignore unit moduli. These are univariate operations in r using the residues already obtained. Reduce `(U+jY)/T` modulo Y by a floor. Identically zero entries, undefined operations and constant moduli are direct. For each rational register, integrality at unbounded P requires its proper part in P to vanish, hence identically if it occurs at infinitely many r; otherwise it is eventually nonintegral. This justifies discarding invalid branches. The finitely many exceptional specializations of nonzero coefficient polynomials do not affect the claim.

## 8. Proof of D: why the box parameters would be polynomial

First consider rational outputs. If the reciprocal identity does not hold identically in P over `ℚ(R)`, it fails eventually in P for all but finitely many r. Otherwise test positivity and integrality on refinements through (2). Suppose such a triple persists on through-profile prime tails for infinitely many r. At each prime P extract the usual ET letters: if two slots are multiples of P, divide those by P and reduce their ratio to `a:b`; with one multiple, reduce the ratio of the two P-free slots. The common factor of the pair so reduced is `c d`, the third slot (after stripping P if present) is `a b d`, and `e=(a+b)/c`. This is the ordinary prime ET parametrization (e.g. [z128 WILD2](../z128/WILD2.md) §4). It uses only operations of §7, including tests for divisibility by P. On an infinite subfamily we obtain the same rational functions; all letters are polynomial in P over `ℚ(R)` by integrality. Their identities hold formally. Orient `a≤b`.

Here is the row selection, with labels from [z78 WILD_ES](../z78/WILD_ES.md) §6. The selected data are constant **in P**.

* In II, `4abd=P+e`, so `2abd≤P`. If a,b are constant use II1. Otherwise b is linear and a,d constant; either c is constant (II2) or e is constant (II3).
* In I, `4abd=P e+1` implies `acd≪P`. Put `f=4acd−P=(4a²d+1)/e`, also polynomial in P and taking integral values. If a,d are constant use I1; if a,b are constant use I4. If d grows, a,c are constant and b grows, hence e grows and f is constant (I2). If a grows, c,d are constant and `deg_P a=1`. Then e grows, but cannot be linear since a linear real polynomial cannot divide `4a²d+1` with positive constant d. Thus f is constant (I3).

Consequently a row with parameters rational in R holds at (2): for each r the congruence holds on the prime tail through (2), and we may refine to the row modulus when taking that tail. More explicitly, operations in §7 and the type tests are unchanged on further through-profile refinements. Arbitrary branch tests need not select this output on the refinement; we are considering the finite list of candidate expressions, not requiring a genuine run there.

Apply [Z66_UCOVER](../../Z66_UCOVER.md) §2 Lemma 1 and §2.2, or [STERILE_EXPLICIT](../../STERILE_EXPLICIT.md) §3.1, to the row. Its parameters, integral for unbounded r, are polynomials over ℚ. The reduction only uses arithmetic and extraction of r-powers from those parameters: for a nonzero polynomial that valuation is the order at zero for every sufficiently large prime r. In particular it uses **no free divisor choice**. To spell out the passage from the three generators in Z66:

* (F) there gives Q in (3), with its `a,c` as our `a,b`, its `f′` as e. The exponent j is odd there.
* Pure (E/D) gives P at `2L−1=k` with its `a′,c,b′,D` as our `a,b,c,d`; here the centre `−(4a′b′D−1)` is `−a/b mod r^L`, also allowing inversion. Mixed events first cancel the smaller r-power as in Z66 §2.1.
* (A) gives P at `2L−1=2k₁+k₂` with its `C,w,a′,d′` as our `a,b,c,d`. Its centre `−f` is `−a/b mod r^L` since `fw=C+r^(2L−1)a′` and `L≤k₁+k₂`.

The remaining letters are obtained by division. In these boxes r divides none of the letters: the displayed generator unit conditions give this directly for the factors of `4abd` and their complementary letters, using that a centre congruent to 1 mod r is excluded (in particular `r∤a+b` since `−a/b≠1`). The orientation in (3) allows the inverse by swapping the weights. Thus on an infinite subsequence the same box, depth and rational functions occur and they are polynomials by integrality, contradicting §6.

For terminal polynomial-root predictions factor over `ℚ(R,P)` and clear denominators. Linear factors have just been treated. To make sure a factor of output degree at least two acquires **no rational-function root in P after specializing R**, specialize both R and P to integers retaining degree and irreducibility in the output (Hilbert), then choose a fresh prime with leading coefficient nonzero and no root (derangement and Chebotarev), avoiding the chosen nonzero R. Impose just the resulting **R** class, not the P class. Indeed a rational-function root in P would specialize at the chosen P to a rational root since the leading coefficient is nonzero there (a pole is impossible); this contradicts the reduction at the fresh prime. This explains the further progression for r. For each such r block the remaining nonlinear factors in P and the output variable by §4. First include in the r-dependent through-(2) modulus all primes through `r^(2K−1)` with the precision of §5 and all moduli `T(r)` and denominator clearings used in §7. Both the new Chebotarev primes for P and the separate ★ prime f of §4 are chosen outside that final modulus and distinct from one another. Thus the pinned answers and numerical r survive. This proves D.

**Gap.** The signed box argument uses polynomial dependence on the exposed r, not a bound for all numerical solutions of (3) at that r. It does not even preclude a nonpolynomial transfer at the same donor, much less force an earlier ordinary failure when p fails. For a full induction the choice of a growing set of queries or the extra consequences of an actual miss at p remain unexploited.
