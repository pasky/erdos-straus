## §0

Result: One degree-five energy forces ES at **every standard local minimum** on a growing small-factor test (relative density one on every fixed reduced prime progression), yet has a bad minimum over a DOR extension of a true-arithmetic input passing that test.            Label: PROVED (rel. z105 `CLOSURE` §§19–25, elliptic window as below, Mordell–Weil and canonical heights, PNT in fixed progressions and Dirichlet; §6 also uses z83 `U_TRAP` §5)
Scope: Single-input, fixed-dimensional, fixed numerical-polynomial bounds, unit neighbors, affine selected readings. Not all standard inputs; not a DOR-uniform solution even for the restricted test. No independence or truth claim about ES.
Review: none
Triage: METHOD-CX (and positive restricted construction)
STATUS delta: none

# A subpower register, an Eisenstein invariant and a false clock

## 1. Target and screens

There exists **one** family (5) of `notes/z105/CLOSURE.md` §24, with coefficients and box bounds integer polynomials in the single nonnegative input `n`, such that the following holds for all sufficiently large **standard** `n≥2`. At **every** coordinate-unit minimum the selected readings solve `4/n` in positive integers if either

* `n` is not `1 mod 24`, or
* `n≡1 (24)` and `X=(n+3)/4` has a divisor `d≡2 (3)` with `d≤(log log n)/(16 log log log n)`.

Natural logs. At a standard input this holds even for minima in any discretely ordered ring (DOR): every coordinate is bounded by an ordinary integer, hence ordinary. The second test uses no external divisor advice. The code need not recover the same divisor in all minima. Neither a fixed menu of one-layer algebraic floors nor a mere repeated search with a countdown gives this result. A false countdown could start one step before expiry. The actual progress register is a **single square root modulo a moving gcd**, not a list of exhausted trials.

The very same energy has a **zero**, hence a local minimum, with failing readings in a DOR containing a model of true arithmetic, at an infinite prime of the latter `n≡1 (840)` with `11|X`. It remains a prime element in the extension. The obstruction is not the absence of an ES solution, even in the smaller ring. It is the failure of standard synchronization at a fake state. The proof gives an explicit ordered-field construction, not a numerically near-stationary point.

|Screen (`data/z58/screens`)|Application|
|---|---|
|F1 odd squares|No strict Type II at a square. If `n=m²≡1 (24)` and a prime `l≡2 (3)` divides `X`, then `l` is odd and `−3` a square modulo `l`, impossible. Every `d≡2 (3)` has such a factor. Scaling handles some other squares.|
|F2 C-even, numerator 8|Uses exactly `4X=n+3` and the order-three obstruction. No conclusion for the twelve C-even zeros, `8/131` or `8/241`.|
|F3 composites|Does not detect primality; full ES is allowed, including scaling. No `(★)` or `U₇` claim at the 285 composites or at 4545.|
|F4 restricted primes|No assertion that `(★)` or the restricted `𝔊*` is nonempty at the 14 or 38 listed primes. The theorem is asymptotic with no numerical onset. The fake minimum uses a progression with an actual small-divisor ES solution.|

**Preflight.** `FRONTIER.md` §4: 1–3,14–15 as in table; 4,8–10,17 the prescribed input must actually supply a divisor; we attack the **uniform local search** obstruction to extracting it, not the general tied-modulus problem. 5–7,16 the density statement is only a corollary; no averaging in the forcing argument, no extrapolation to all inputs. 11–13,18–19 no signed or local-global transfer, no purported model of induction. Rational Euclid alone is trapped even with the z84 `IE1_ALGO` §4 lattice gates. Elevating the input-dependent loops to bounded arithmetic in the *bit* model would change the question (priority and comparison: `data/z105/xreview/PRIORITY.md`). No priority claim.

## 2. Semantics of the construction

We give a finite specification by generators, with no advice depending on `n`. Use the z105 §§19–24 compiler. Here is our convention for making a partially justified register program into one actual total search over `U`.

* Ordinary ordered-ring calculations, floor division, fixed positive integer roots with floors, normalized gcd with Bézout coefficients and CRT on a fixed pair have bounded open graphs and are available in `U` (z83 `U_TRAP` §§3–4, z105 §20). For a purported unit, test the gcd and branch. All division and congruence statements below carry the quotient/remainder or row. For fixed expressions use polynomial absolute majorants. Unless explicitly a loop, calls are a fixed finite straight-line list with branches.
* A graph may have a checked **fault** branch. This means just the failed local test **and all its indicated inputs and witnesses**, including the valid incoming state if in a loop. A failed operation is never certified by absence of a witness. E.g. if `z` should be ≤`n`, first compute it within its wider polynomial bound and one fault is the graph with `z>n`. In a composed graph propagate a fault with the valid prefix of the **current** straight-line calculation. At a loop step the prefix starts at any certified state, not the beginning of the loop. Thus the proof of no standard faults must apply to *all* such states.
* A loop uses bounded existential induction on existence of a fault, an answer, or a valid state at the next index. Equivalently freeze terminals and advance an index with fixed numerical-polynomial bound, checking the state anew. There is no transcript. The final open relation `W` allows **any** of the resulting certified fault or endpoint branches, or an actual bounded ES answer. For ES use the bound in z105 §22 (sort if needed). On non-ES branches put zero in the three output slots. By construction `U` proves totality of `W`. In particular nowhere in this derivation need `U` prove the standard theorems about generators, indices or Jacobi sums used to **exclude** faults below.
* To specify the energy including its behavior on **all** `W`-witnesses, take the z105 descent for `W`, also admitting a fresh terminal tag with any checked `W` witness and the corresponding three slots. Cost zero and freeze on this tag. It has polynomial bounds, and no new initialization obligation. Apply the frame construction and (5),(6) there, shifting signed registers as stated there. Every minimum yields a `W` witness. Conversely each checked witness gives a zero: use this tag in the complete frozen frame on both blocks, same state and correct wires. The value is nonnegative on the whole box: when the active evaluator is wrong its cost dominates all lower weights including possible negative readings; otherwise the active cost reading is nonnegative. Thus such zeros are minima over **any** DOR. We will use the converse only on a genuine endpoint branch, not an arbitrary extra fault.

These instructions specify one family up to inessential choices (e.g. larger polynomial bounds, a basis in §3, circuit order). No oracle is added to the energy: the compiled degree is in state variables, the active selector is binary, and the output slots are affine within the selected block. The comparison with a correct register run alone would not prove the assertion about all minima.

## 3. A clock immune to false starts over the ordinary integers

**Elliptic input compression.** Fix `E:y²=x³−2` and a finite generating set `G_i` of `E(ℚ)` modulo torsion, using Mordell–Weil. We need existence, not an explicit basis or a generator search. This rank is positive: `(3,5)` has nonintegral doubled x-coordinate and is nontorsion by Nagell–Lutz. For a finite point let `H` be the max of the absolute reduced numerator and positive denominator of x, and put `H(O)=1`.

First request a rational point `Q` with

```
                n ≤ H(Q) ≤ K(n+1)^4.
```

This is the primitive window of `notes/z78/IE1_UNITS.md` §7, `notes/z79/IE1_BASE.md` §3. It is a `U` search: from a fixed sufficiently high rational point, double on shortage, reducing the homogeneous duplication polynomials by their gcd. Their fixed resultant and the primitive row bound this gcd by a constant, and a homogeneous Bézout identity bounds the unreduced maximum below by a constant times `H^4`. Thus at high height the height increases by ≥1, and is ≤`K H^4`; one application of the bounded-state rule suffices. Use the high lower threshold also in active states, as in the cited proof. The normality needed for the ordinate there holds since `U` supplies Bézout (a fraction in lowest terms satisfying a monic equation has unit denominator). For `Q±G_i` use the rational group law including exceptional cases, with reductions and fixed-degree polynomial bounds. Compute

```
         A = max(2, floor(max_{i,±} H(Q±G_i)/H(Q))).
```

For **every ordinary** answer,

```
                     log A ≍ √log n.                                (1)
```

Indeed `log H(R)=2 ĥ(R)+O_E(1)` by the canonical height theorem. The difference at `Q±G_i` is `±4⟨Q,G_i⟩+O(1)` for the positive definite height pairing. The maximum absolute pairing is comparable to `√ĥ(Q)` by spanning and equivalence of norms on the finite-dimensional real vector space. Taking the maximum over both signs is essential. **No** analogous rational-point spanning assumption in an arbitrary ring is justified.

**Pell window.** For `a≥2` write `D=a²−1`. Use nonnegative `x,y` with `x²−D y²=1`, `x≥1`. A step replaces them by `(ax+Dy,x+ay)`, strictly increasing x, with new x at most `2ax` since `Dy≤ax`. From `(1,0)` stop at `n≤x≤2an`. The validity predicate needs just these bounds (or `x<n`), signs and equation, so this is a `U` search by the same rule. In the ordinary integers every such point is

```
            x+y√D = (a+√D)^r,           y ≡ r mod (a−1).
```

For the first assertion multiply backwards: for `y>0`, `x≤ay` by the equation and `y≥1`, and the positive unit decreases until 1 (the inverse gives nonnegative `ay−x` and smaller x). The recurrence gives `x≡1` and the second assertion. Use `a=A` and set `j=y rem (A−1)`, `t=floor(j^(1/4))`. By (1), every ordinary reply has `r≍√log n < A−1` eventually, so

```
                   j=r,               t ≍ (log n)^(1/8).            (2)
```

Accept a fault at `t<2`. There is no assumption of first entry to the window.

**Small powers.** For `1≤b≤n`, `0≤k≤t+5` the following graph can return `b^k` in the range we will use. Allow *any* odd `M` with `A≤M≤2bA+1`, coprime to b, and `M≤c<2M` with `2bc≡b²+1 mod M`. These are obtainable by taking `M=2bA+1` and using a unit row. Request the same Pell equation at `a=c` with

```
       1≤x≤n,     0≤y,        y rem (c−1)=k.                        (3)
```

Fault if `k≥c−1`. For totality advance the Pell step with a counter `i≤k`, using (3) with i in place of k **and** `x≡1 mod(c−1)`. Start at `(1,0)`; both congruences propagate. Overflow `cx+(c²−1)y>n` at a valid `i<k` is a fault with this state. At the endpoint include the x-congruence too, and return the residue

```
                     (x+(b−c)y) rem M.                              (4)
```

The width `y≤n` follows from the equation. For all calls below `log(2b)=O(t log(2t))` on standard inputs, so `log c ≍ √log n` and `b^k<A` for large n. At **any** incoming ordinary state `x≤n`, the actual exponent is `O(√log n)<c−1`; hence it equals i. No overflow occurs since `(2c)^(t+5)<n`. At the endpoint `(b−c)²≡c²−1 mod M`, so evaluation gives exactly `b^k` in (4). This proof addresses, in particular, a fabricated state entering the last power step. Allow a fault if a requested base exceeds n, checked by the preceding calculation. The clock uses a fixed number of registers and not a numeral-size list of powers.

## 4. A single moving root

For even n use scaling from `2`, for `n≡3 (4)` take `(n+1)/4` and split the residual unit fraction equally. For `3|n` scale from `3`. Otherwise `n≡1 (4)`. Put `X=(n+3)/4`. At any `d|X`, `d≡2 (3)` use `u=(d+1)/3` and

```
                      (X, u n X/d, u n X).                         (5)
```

This exactly pays `3/(nX)`. Take `d=X` if `X≡2 (3)` and `d=2` if X even. The remaining branch has `n≡1 (24)`, `gcd(X,6)=1`. We apply §3 only here.

**Cutoff and factorial.** Request `1≤m<t` and the adjacent tests by §3 powers

```
                  m^(m+3) ≤ t < (m+1)^(m+4).                      (6)
```

This has a `U` search with the fault convention: advance from 1 while the previous witness to the left inequality holds and the next calculation still passes, freezing at the first transition or fault. Allow an invalid endpoint test (`1^4>t` or `t^(t+3)≤t` with the actual graph) as a fault. Any passing pair suffices. By (2) every ordinary answer eventually has

```
                  m ∼ log t / log log t ∼ log log n / (8 log log log n).
```

For `1≤i≤m`, compute `F(i)` by

```
             F(i) = floor(t^i / binom(t,i)).
```

Compute `binom(a,h)` for `0≤h≤a≤t` as digit h of `(1+B)^a` in base `B=2^(a+1)` using the three power graphs for B, the raised number, and `B^h`, with ordinary division and remainder. Check positive divisors and required ranges before continuing, else a fault. For standard inputs the digits are exact without carry; bases satisfy §3's bound. Here `F(i)=i!`: for `i≥2` use `t≥i^(i+3)` and

```
     1 ≥ ∏_{0≤s<i}(1−s/t) ≥ 1−i(i−1)/(2t),
     0 ≤ t^i/binom(t,i) − i! ≤ i! i²/t < 1 .
```

The case `i=1` is immediate. One may require `1≤F(i)≤t` in this calculation. No factorial is stored on faith from a predecessor.

**Invariant.** Set `D_i=gcd(X,F(i))`. At index i keep the recalculable graph for `D_i` and one `0≤z<D_i` with `z²≡−3 mod D_i`. At 1 use `z=0`, checking `D_1=1`. For the next index `s=i+1≤m`, compute `D_s` afresh. Put `d=D_i`, `e=D_s`.

1. If `e|d²`, lift z to a root mod `d²` and reduce mod e. Indeed `gcd(2z,d)=1` since `d|X` and X is prime to 6. Solve `2zv≡−(z²+3)/d mod d`, and take `z+dv`. Modulus 1 needs only zero.
2. Otherwise test `e=s d`, `gcd(s,d)=1`, `s|X`. If `s≡2 (3)` exit by (5); if `s≡1 (3)` construct a root of `−3 mod s` by the next paragraph and combine with z by CRT. Test all conditions and the actual new invariant; allow a fault upon a failed test.

**Why step 2 is safe over the ordinary integers.** Every composite `s≠4` divides `(s−1)!`: use two distinct proper factors, or `a,2a` for `s=a²`, `a≥3`. Thus `s!|((s−1)!)²` and `e|d²` for such s by prime valuations. At `s=4`, X odd, `e=d`. For prime s, a change is possible only when `s|X`, and is precisely `e=sd` with `s` coprime to d. In particular no primality oracle is requested.

**Split step.** For `s=3h+1` compute `b=binom(2h,h)` by the digit rule. Try the two representatives `T` of `−b mod s` in `(-s,s]`. Test whether `4s=T²+3V²` for some `0<V<s` by a square floor and whether V is a unit. Use `T/V mod s`, which then squares to `−3`. If both attempts fail, allow a fault. For an ordinary prime `s≡1 (3)` one succeeds by the classical cubic Jacobi sum calculation, given here to fix the sign and range. Choose a complex cubic character `χ` of `𝔽_s`, zero at zero, reducing to `x^h` at one prime over s in `ℤ[ω]`, `ω³=1,ω≠1` (choose a primitive cubic root modulo s and identify it with ω). Then

```
      J=Σ_x χ(x)χ(1−x) ∈ ℤ[ω],          J conjugate(J) = s.
```

For example the nontrivial Gauss sums for `χ,χ²` have modulus `√s` by orthogonality; grouping the square of the first by the sum of its two arguments gives J times the second (the zero-sum part vanishes). Reducing at the chosen prime, J vanishes by summing powers of degrees `h,…,2h`; its conjugate reduces to `−binom(2h,h)` by degrees `2h,…,4h`, only `3h` contributing and h even. Thus the trace T is as specified, and the norm gives `4s=T²+3V²` with V the absolute coefficient of ω. Here `s≥7`, `|T|≤2√s<s` and `0<V<s`, as required. Only the binomial and square/row checks, not the character sum, are used by the register program.

At `i=m` allow the checked invariant as the **unsuccessful endpoint**. The rule proves the disjunction with answers and faults over `U`: m, t themselves have polynomial bounds; all states include their input graphs including (6); a failed test in any step needs the specified valid prefix. All the inner exponents are only parameters to the bounded graph (3), not expressions in a variable-exponent language. The bound `B=2^(a+1)` above denotes a computed register. All divisions, unit equations and residuals have polynomial bounds, e.g. CRT outputs can be reduced before storing. The elementary ES outputs satisfy the stated box after sorting, or impose the actual test as well, allowing a fault on failure. Cases `n<2` use dummy outputs.

For large ordinary inputs **every** fault branch is excluded by §§3–4, in order, even when the incoming square root is arbitrarily chosen. At an unsuccessful endpoint no prime `l≡2 (3)` up to m can divide X: it would divide `D_m` and `−3` is not square modulo such an odd prime (else a nontrivial cube root of unity). This proves §1.

## 5. Real algebraic attack: a false endpoint, not a fake trace

Use an elementary extension `B` of the ordinary integers in true arithmetic with an infinite prime `n≡1 (840)`, `n≡8 (11)` by Dirichlet and compactness. Thus `11|X`, `X` odd, and the small exit really exists. Choose the ordinary graphs of §§3–4 up through t in B. For each fixed standard k, `A^k<n` by (1), while `t` exceeds every standard constant and is smaller than A. Let `C` be the convex subring of B bounded in absolute value by some standard power of A. Write `b>C` to mean larger than every member.

We will certify a **false** right side of (6) at `m=1`: the graph for `2^5` returns a number greater than t. For this call choose `M=3^v` between A and `3A` in B and `M≤c<2M` with `4c≡5 mod M`. Thus `3∤c−1`. In B take an ordinary-arithmetic exponent `r=5+2(c−1)w`, `w≥0`, such that `2^r rem M>t`. This is possible since 4 generates the subgroup `1 mod 3` modulo `3^v` (`v₃(4^{3^j}−1)=j+1` by cubing), and the power `c−1` is a unit on that subgroup. The residues `2 mod 3` include `M−1`. Use the actual B-Pell solution `x_*+y_*√D=(c+√D)^r`, `D=c²−1`; it has the desired congruences but may be much too tall. Put `L=M(c−1)` and take `r_x,r_y` to be its two residues modulo L.

**Height insertion lemma.** There is a DOR extending B with `1<x<n`, `0<y<n`, `x²−D y²=1`, `x≡r_x`, `y≡r_y mod L`. Here are details because an arbitrary real Pell point at a chosen height need **not** generate a discrete ring.

Let `K=Frac(B)`, `F=K(√D)` with positive square root. D is not a square in K by transfer, and B supplies integer parts of F by transfer. Adjoin a positive transcendental Z in an ordered extension with

```
           Z>C,                 Z^k < b   for every b in B with b>C
                                         and every standard k≥1.
```

This cut is finitely satisfiable by sufficiently large standard powers of A (avoid finitely many polynomial roots), so exists by compactness. Put `x=(Z+Z⁻¹)/2`, `y=(Z−Z⁻¹)/(2√D)`. In `F(Z)` take the ordered ring

```
               R = B[(x−r_x)/L, (y−r_y)/L].
```

For any element its Laurent coefficients `a_i` in Z lie in F with `a_{−i}` the conjugate of `a_i`; one positive multiplier in C (powers of `2DL` suffice) takes them all into `B[√D]`. For a nonzero pair `i,−i`, `i>0`, the product of those cleared coefficients is a nonzero integer of B. If either absolute coefficient exceeds C, its term still exceeds C in magnitude even after division by `Z^i`, using integer parts in B and the cut. Otherwise both are bounded by C and both bounded below in magnitude by the reciprocal of a positive element of C; then the positive-degree term exceeds C. Moreover two nonzero terms of distinct degrees have ratio infinitesimal or infinitely large in absolute value: the coefficient ratio or its inverse is ≥1 and either bounded by C or larger than C, again by integer parts. Hence a nonconstant Laurent polynomial in R has one dominant term of magnitude above C and cannot threaten discreteness. A constant Laurent expression specializes at `Z=x_*+y_*√D` to an element of B by the two residue choices, so was in B. This proves discreteness, including for all polynomial gap tests at once. The indicated bounds on x,y follow since `n>C`.

**The prime survives.** In `R/nR` the image of L is already invertible by the Bézout row in B (`0<L<n`), so one may first invert L. Then `R[1/L]` is exactly the affine conic algebra `B[1/L][x,y]/(x²−D y²−1)` with x,y here denoting indeterminates. Indeed that algebra injects after coefficient extension to F by monicity in x, and over F it is the Laurent ring via `Z=x+y√D`. Reducing modulo n gives the same conic over the field `B/nB` of odd characteristic with D nonzero (`0<D<n`). It is geometrically integral by the same Laurent description after adjoining a square root. Thus `nR` is prime, without asserting a field quotient or a Bézout extension.

The new pair satisfies (3) with `k=5` and the x-congruence. Its (4) has exactly the desired excessive value. All quotient witnesses are in R by construction; use residues of the original B-point for the modular calculations, not division as a presumed operation of R. The left power `1^4` of (6) can be taken honestly in B. For `m=1` the remaining endpoint certificate has `F(1)=D_1=1`, `z=0`, also in B. Thus §2 gives an actual failed zero in R. The inserted pair is not required to be reachable by five steps. This falsifies using the standard Pell height comparison on arbitrary DOR points even above a true-arithmetic input, with the elliptic heights and initial index **already correct**. It is not a disproof of any other energy or of provability in `U`.

## 6. Scope and replay

For each fixed reduced prime progression, (5) with the growing cutoff gives success at relative density one. Indeed outside the already covered branches avoid any fixed finite list of primes `l≡2 (3)`, `l>3` off the progression modulus, in `X`; by CRT and PNT in fixed progressions the upper relative density of the remaining misses is at most `∏_l (1−1/(l−1))`. These products tend to zero by divergence of reciprocal primes in that class. This density argument is the easy hit direction in z105 §28. The additional content here is the **one uniform all-minima code**, not a density improvement in number theory. By z83 `U_TRAP` §5 this cannot be accomplished by any finite rational menu in one layer of unary semialgebraic floors. In particular the code is a positive control on extending the flat trap to prime-density statements about arbitrary local searches. It does not show success on the complementary inputs. A sparse control is `n=4·7^k−3` with **even** `k≥2`: then `X=7^k` has a root of `−3` modulo every divisor (lift from 7), so honest clocks permit an unsuccessful endpoint.

This is a proof, not a census. Dependencies: z105 `CLOSURE` §§19–25, z78 `IE1_UNITS` §7, z79 `IE1_BASE` §3, z83 `U_TRAP` §§3–5; classical Mordell–Weil, Néron–Tate positivity and height comparison (e.g. Silverman, *The Arithmetic of Elliptic Curves*, Ch. VIII), Nagell–Lutz, ordinary finite-field/character orthogonality, PNT/Dirichlet in fixed progressions and first-order compactness. The code is specified by the finite construction, not expanded into monomials. The auxiliary replay checks only the ordinary arithmetic identities for small arguments, not the compiler, elliptic hypotheses or the nonstandard construction (one Python run: 4320 modular Pell checks, five wrong-power moduli, 330 split-prime checks, 59 nontrivial lifts, 529 CRT joins, 683 exits; no independent replay):

```
ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z108_energy.py
```
