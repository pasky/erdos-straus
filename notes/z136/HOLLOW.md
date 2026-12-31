# HOLLOW — canonical replies below a putative first failure

## §0

Result: The obstruction to fixed finite induction trees survives **canonical** smaller-input answers, not only adversarial ones: full triples ranked by decreasing largest denominator or product, and the least first slots, unconditionally as specified in §1. With the true least nonresidue one still has the least-slot result; **affine Dickson alone** suffices for the first K full triples in increasing lexicographic order, even with that nonresidue.

Label: PROVED relative to the elementary ET polynomial obstruction, [z126 WILD3](../z126/WILD3.md) §§1–5 and their stated inputs for the least-nonresidue variant, Dirichlet and quadratic reciprocity; terminal algebraic predictions also use Hilbert irreducibility, Jordan's derangement lemma and Chebotarev. Ascending lex triples CONDITIONAL on qualitative Dickson for fixed lists of affine forms. No priority claim.

Scope: Soluble primes defeating fixed finite trees. Not an exclusion of reductio from target failure, unbounded searches or all uses of induction. Not a proof or disproof of ordinary ES.

Review: none

Triage: BARRIER-SCOPED (extend B1's smaller-input test)

STATUS delta: none

## 1. Exit and statements

For a least ordinary failure p, scaling makes p prime; every `2≤Q<p` has a sorted triple `x≤y≤z` for `4/Q`. The intended exit was a **total induction step**: given p and exact extremal answers on adaptively chosen such Q, return one integral triple at p. The usual direct transfers use a period of the solution (e.g. `4ab|p−Q` or `4ab|pQ−1` in ET letters; [AMPLIFY_EXCEPTION](../../AMPLIFY_EXCEPTION.md) §2); I tried taking canonical answers instead, in particular denominators closest to the thresholds `Q/4` and `Qx/(4x−Q)`, without requiring any common period or slot. The negative result below does not assume the transfer uses those periods. It matters that in [WILD3](../z126/WILD3.md) Thm C the choice of witnesses is adversarial: they can have first denominator bounded **away** from `Q/4` on the scale Q.

Use the finite tree model of WILD3 §5. Fix the tree before p: p and rational constants, field operations, floors, gcd, least nonnegative modular inverses when defined, arbitrary finite-outcome tests (only to choose branches), and even predictions of roots of nonzero polynomials over the final registers separately for the three output slots. Fixed finite numbers of gates, replies and predictions; defined error symbols for invalid requests. The following oracles are for `m/Q` with `2≤Q<p` and m from any fixed finite list of positive integers, indexed by `(m,Q)`. They give the requested initial segments (any fixed lengths), or the entire shorter list. Ties in a ranking are broken by ascending lexicographic order of sorted triples. For least slots, return **only x**, distinct values in increasing order; repetitions counted once per distinct sorted triple are also allowed as a separate oracle.

**A.** Allow least slots and the full sorted triples in order of **decreasing z** or **decreasing xyz**. There is a reduced progression inside `1 mod 840` on which at every sufficiently large prime the tree fails, yet `★` holds (`p=4uvd−u−v`, denominators `uvd,pud,pvd`).

**B.** For least slots alone allow also the actual least quadratic nonresidue as a numerical register, and the adversarial oracles of WILD3 §5. For each sufficiently large fixed prime L the same conclusion holds on a progression with least nonresidue L (the adversarial replies are chosen to defeat the tree; the least slots are honest and canonical).

**C. CONDITIONAL on Dickson.** In B allow also the first sorted triples in **ascending lex** order. The conclusion now concerns infinitely many primes of the progression, not necessarily every sufficiently large prime there. No full factorization oracle is needed or assumed. In particular with just the ordinary `4/Q` oracle the failure of these trees is not an objection that some other numerator might be insoluble at a constant query.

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

These follow by multiplying out the two-term split; conversely use these formulas and check the ordering. Since `N≤3Q²/b`, a lower bound `z≥c Q⁴` forces `b² h D≤18/c` (use `D≤N`). In particular k and D are bounded. Also `xyz≥c Q⁷` forces `z≥c' Q⁴` since `xy≤18 Q³`. Thus on a refinement through π containing enough planted answers, **every** answer in either requested initial segment has bounded k,D. The least requested x's also have bounded k. With fixed k,D all entries in (1) are rational functions of P after finite residue tests: b is determined modulo k using x, the divisibility by D and the congruence modulo h require only fixed moduli. Eventual comparisons of the functions decide order and repetitions. For a least-x request alone one may simply branch on all the finitely many possible x values, without deciding whether there are other splits at those x's. This proves the freezing input for A.

## 3. Least slots with a supplied nonresidue

For B–C use [WILD3](../z126/WILD3.md) Thm A's **sterile** profile (no ET class in any of the seven families), with its extra nonvanishing/finite-valuation property for each nonzero integral polynomial and sign − at L only. The following is one additional task in that construction. At every integral growing Q as in §2 plant infinitely many distinct **bounded-gap** answers; here bounded means k fixed per answer, not any bound uniform in the list. We do not request `z ≍ Q⁴`.

In the notation of WILD3 §§3–4 take its first digit family, writing t for its parameter u. Use

    r≡−1 mod m t,      Q≡−t mod r,      t≡−Q mod m.

The last condition is added to that task, and the old strictness requirements on its auxiliary letters are **not** imposed in this new task. Thus in WILD3 (8) choose the initial multiplier `h≡−Q mod m` (need not be a unit), `ρ∥Ch+B` at a fresh prime `ρ∤mABC`; the auxiliary primes `l_i≡1 mod mρ²` avoid h. Fix the old digits for `Q mod m` first. The primes r in the proof are now in `−1 mod m h M`, a reduced class, with M the odd varying product there. None of the estimates needs `(h,m)=1`: WILD3 §2 Lemma B uses only `r≡−1 mod M`; §3's prime input has a fixed multiplier `m h` and the digit `−(Ct+B)/A` still has the fresh ρ. In particular the `≫R/(M log R)` good primes, each with `≫⌊(log R)^{1/4}⌋^J` square digit choices, are unchanged in order. With J as in WILD3 §4 the very same old-atom and future-potential bounds apply, since only the digit family and progression enter them. The finite old conditions, including `Q mod m`, are chosen on a positive-probability part of the current law as in that section. Interleave this task with all the old tasks, requiring t larger than previous ones for the pair; the compactness argument there applies verbatim.

Now put `x=(Q+t)/m`, so `r|x`, and use

    y=Qx(r+1)/(r t),        z=Qx(r+1)/t.

These are integral and `1/y+1/z=t/(Qx)`; for sufficiently large P they are ordered after x. Thus `k=t`. In contrast to §2 this only forces `z ≍ Q²`. It suffices to bound k for each requested least-slot list, hence to give finitely many affine candidates at each such request, including with repetitions. This proves the extra input for B.

## 4. Freezing the whole tree

Use the elementary univariate freezing argument of [WILD3](../z126/WILD3.md) §5 and refine **through the chosen profile**. On all branches field operations, floors, gcd and modular inverses preserve finite lists of rational functions in P on a refinement: polynomial division gives floors by a fixed fractional-grid test and eventual sign; after common polynomial factors are removed, polynomial Bézout bounds gcd by a fixed integer; the same Bézout identity with residue corrections gives inverses. A nonpolynomial rational function is eventually nonintegral on each such refinement. Hence every growing valid query `2≤Q<P` on a prime tail is affine as in §2: a positive rational dilation without intercept cannot be integral strictly below a large prime. Constant queries have finite actual lists by successive residual bounds. Apply §§2–3 to every possible query and keep all branches, without requiring the chosen branch or the truth of auxiliary tests to stabilize. In B use the WILD3 replies for its other oracles.

**For C** the only extra forms to factor are affine. For an ascending lex request take enough §3 answers to bound k. At every possible k the divisors in (1) are divisors of `(Qx)²`, with Q and x affine. For each nonconstant primitive integral affine factor F (positive slope) used anywhere in these computations, the value along π has finite positive integer content `c_F=∏_l l^{v_l(F(π_l))}` by WILD3 Thm A. Treat `F(P)/c_F` as a formal prime. After clearing constant denominators the remaining rational prefactor in Q or x is an integer by valuations at π. Equal formal primes are used only once; distinct ones eventually have distinct values and exceed all fixed factors. On simultaneous prime specialization every possible D is thus in a **fixed finite list** of rational polynomials in P. For these lists one can test (1) by rational arithmetic and integrality on refinements, including `N²/D` (or use the actual divisors and the tests on b). Sort, deduplicate and keep the requested answers. This can be done formally before the specialization, collecting further affine factors as later requests are formed on the finitely many branches. No simultaneous primality of nonlinear factors enters.

**Blocking all outputs.** As in WILD3 §5, factor the finitely many terminal predictions after clearing denominators. For a degree ≥2 irreducible factor in the predicted variable, specialize P to an integer retaining degree and irreducibility, then preselect a fresh prime with no root there (Hilbert irreducibility, derangement and Chebotarev). Avoid also zero values and prime divisors of P and all the collected affine factors at that specialization. Reserve these residue restrictions without imposing them yet. The remaining rational roots can only give polynomial triples eventually. A positive polynomial triple integral through π satisfying the equation identically would give a solvable progression, impossible by ET Prop. 1.9 and sterility as in WILD3 §5 (in A already the unit-square obstruction). On a finite refinement through π all such outputs are therefore blocked. Include all requisite signs through L in B–C, and in C also exact valuations of collected factors at their content primes, P itself among the factors, and all primes up to the number of factors, making the progression step a multiple of all contents.

Impose the reserved derangements away from this final finite modulus (choose the fresh primes after the through-π refinement). Finally choose `u>0` with no collected factor vanishing at `−u` and impose `P≡−u mod f` at a fresh prime `f≡−1 mod 4u` avoiding u and those values. This pays ★ with `v=(P+u)/f`, `d=(f+1)/(4u)`. In A–B use Dirichlet. In C the affine formal primes in the progression parameter form an admissible list: they are units at primes of the modulus, and elsewhere each forbids at most one class, fewer altogether than the prime. Take P itself as a formal prime of content one. Dickson now gives the claimed simultaneous specializations.
