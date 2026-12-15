## §0

Result: Linked degree-five energies force ES on the growing small-factor test even over DOR extensions of true arithmetic with bounded curve supply, but simultaneous Pell and elliptic frame insertion defeats each finite linkage **with the §7 modulus convention at `b=2`**. For canonical `M=2bA+1` the §9 residue step is not proved.            Label: PROVED (rel. z105 `CLOSURE` §§19–25, elliptic window as below, Mordell–Weil and canonical heights, PNT in fixed progressions and Dirichlet; §6 also uses z83 `U_TRAP` §5; §§7–10 add standard line-bundle, Jacobian and good reduction facts)
Scope: Single-input, fixed-dimensional, fixed numerical-polynomial bounds, unit neighbors, affine selected readings. Standard success on a relative density one set in every fixed reduced prime progression, not all inputs. §§7–10 give the precise extension-field hypotheses and hostile examples, not a DOR-uniform solution even for the restricted test. No independence or truth claim about ES.
Review: cross-model R1, Claude Opus 5.5 ACCEPT WITH FIXES on `6869f0d8b`, `a885fd913220da7c354f723d7558602ffa4b5f2a:data/z108/xreview/REVIEW_ENERGY_OPUS.md` and `REVIEW_ENERGY_OPUS_replay.py` (original §§1–6 only, fixes below; no independent audit of z105 compiler or z78–79 window). R2: Claude Opus 5.5 ACCEPT WITH FIXES on `ec8ea221e`, `a30191a7325fb52d62d2ab46ffb13ed424bc0180:data/z108/xreview/REVIEW_ENERGY_R2_OPUS.md` and `REVIEW_ENERGY_R2_OPUS_replay.py` (full R1→R2 diff including §§7–10 and added estimates; ordinary arithmetic replay; fixes applied here). The compiler and general duplication resultant were not re-audited; group-law test and bracket totality accepted at proof-sketch level.
Triage: METHOD-CX (and positive restricted construction)
STATUS delta: none

**No new ES coverage.** Off `1 mod 24` the identities are classical; in that class each exit uses the classical congruence `n≡−3 mod l` at a standard prime `l≡2 (3)`. The content is the uniformity of the **local minima**, not the family. The R1 guarantee fails throughout that class below `exp(10²¹)` and its prime miss proportion there decays only as `(log log log n)^(−1/2)` (§6).

# A subpower register, an Eisenstein invariant and a false clock

## 1. Target and screens

There exists **one** family (5) of `notes/z105/CLOSURE.md` §24, with coefficients and box bounds integer polynomials in the single nonnegative input `n`, such that the following holds for all sufficiently large **standard** `n≥2`. At **every** coordinate-unit minimum the selected readings solve `4/n` in positive integers if either

* `n` is not `1 mod 24`, or
* `n≡1 (24)` and `X=(n+3)/4` has a divisor `d≡2 (3)` with `d≤(log log n)/(16 log log log n)`.

Natural logs. At a standard input this holds even for minima in any discretely ordered ring (DOR): every coordinate is bounded by an ordinary integer, hence ordinary. The second test uses no external divisor advice. The code need not recover the same divisor in all minima. A fixed menu of one-layer algebraic floors cannot give this result (§6). Assessment: a mere repeated search with a countdown does not address the issue; a false countdown could start one step before expiry. The actual progress register is a **single square root modulo a moving gcd**, not a list of exhausted trials.

The very same energy has a **zero**, hence a local minimum, with failing readings in a DOR containing a model of true arithmetic, at an infinite prime of the latter `n≡1 (840)` with `11|X`. It remains a prime element in the extension. The obstruction is not the absence of an ES solution, even in the smaller ring. It is the failure of standard synchronization at a fake state. The proof gives an explicit ordered-field construction, not a numerically near-stationary point.

|Screen (`data/z58/screens`)|Application|
|---|---|
|F1 odd squares|No strict Type II at a square. If `n=m²≡1 (24)` and a prime `l≡2 (3)` divides `X`, then `l` is odd and `−3` a square modulo `l`, impossible. Every `d≡2 (3)` has such a factor. Scaling handles even squares and those divisible by 3.|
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

**Pell window and attribution.** The index congruence and the evaluation (4) modulo a divisor of `2bc−b²−1` are classical Davis–Matiyasevich–Robinson Pell exponentiation devices; compare M. Davis, *Hilbert's tenth problem is unsolvable*, Amer. Math. Monthly 80 (1973), §2 (attribution per R1 review, original not rechecked). Compare also D’Aquino, *Solving Pell equations locally in models of IΔ₀*, JSL 63 (1998), 402–410 (cited via `notes/z83/IE1_DECIDER.md`, not independently checked), and the open Pell guard (G) in `notes/z83/BCM_TS_LDIV.md`: scalar unit descent there keeps witnesses old, in contrast with §5. What we use here is the composition with the elliptic height register, moving root and unit-neighbor compiler, not a new exponentiation identity.

For `a≥2` write `D=a²−1`. Use nonnegative `x,y` with `x²−D y²=1`, `x≥1`. A step replaces them by `(ax+Dy,x+ay)`, strictly increasing x, with new x at most `2ax` since `Dy≤ax`. From `(1,0)` stop at `n≤x≤2an`. The validity predicate needs just these bounds (or `x<n`), signs and equation, so this is a `U` search by the same rule. In the ordinary integers every such point is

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

**Split step.** For `s=3h+1` compute `b=binom(2h,h)` by the digit rule. Try the two representatives `T` of `−b mod s` in `(-s,s]`. Test whether `4s=T²+3V²` for some `0<V<s` by a square floor and whether V is a unit. Use `T/V mod s`, which then squares to `−3`. If both attempts fail, allow a fault. For an ordinary prime `s≡1 (3)` one succeeds by the classical cubic Jacobi sum calculation behind Gauss's binomial congruence (`4s=L²+27M²` version); we only need the weaker trace form proved here to fix the sign and range. Choose a complex cubic character `χ` of `𝔽_s`, zero at zero, reducing to `x^h` at one prime over s in `ℤ[ω]`, `ω³=1,ω≠1` (choose a primitive cubic root modulo s and identify it with ω). Then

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

**The prime survives.** In `R/nR` the image of L is already invertible by the Bézout row in B (`0<L<n`), so one may first invert L. Then `R[1/L]` is exactly the affine conic algebra `B[1/L][x,y]/(x²−D y²−1)` with x,y here denoting indeterminates. Indeed that algebra injects after coefficient extension to F by monicity in x, and over F it is the Laurent ring via `Z=x+y√D`. Reducing modulo n gives the same conic over the field `B/nB` of characteristic zero (n is infinite), with 2 invertible and D nonzero (`0<D<n`). It is geometrically integral by the same Laurent description after adjoining a square root. Thus `nR` is prime, without asserting a field quotient or a Bézout extension.

The new pair satisfies (3) with `k=5` and the x-congruence. Its (4) has exactly the desired excessive value. All quotient witnesses are in R by construction; use residues of the original B-point for the modular calculations, not division as a presumed operation of R. The left power `1^4` of (6) can be taken honestly in B. For `m=1` the remaining endpoint certificate has `F(1)=D_1=1`, `z=0`, also in B. Thus §2 gives an actual failed zero in R. The inserted pair is not required to be reachable by five steps. This falsifies using the standard Pell height comparison on arbitrary DOR points even above a true-arithmetic input, with the elliptic heights and initial index **already correct**. It is not a disproof of any other energy or of provability in `U`.

## 6. Scope and replay

For each fixed reduced prime progression, (5) with the growing cutoff gives success at relative density one. Indeed outside the already covered branches avoid any fixed finite list of primes `l≡2 (3)`, `l>3` off the progression modulus, in `X`; by CRT and PNT in fixed progressions the upper relative density of the remaining misses is at most `∏_l (1−1/(l−1))`. These products tend to zero by divergence of reciprocal primes in that class. This density argument is the easy hit direction in z105 §28. The additional content here is the **one uniform all-minima code**, not a density improvement in number theory. By z83 `U_TRAP` §5 this cannot be accomplished by any finite rational menu in one layer of unary semialgebraic floors. In particular the code is a positive control on extending the flat trap to prime-density statements about arbitrary local searches. It does not show success on the complementary inputs. A sparse control is `n=4·7^k−3` with `k≥1`: then `X=7^k` has a root of `−3` modulo every divisor (lift from 7), so for sufficiently large k honest clocks permit an unsuccessful endpoint.

**Review fixes: no new ES identity and extremely late onset.** Every prime hit with `n≡1 (24)` just uses (5) at an ordinary `l≡2 (3)`, `n≡−3 mod l`. Even to test `l=5` honestly requires `m≥5`, hence `t≥5^8`, `r≥j≥5^32`, and `A^r≤x≤2An` implies `log n≥(r−2)log 2>10²¹`. In fact at every `2≤n<exp(10²¹)` in this class the R1 code has a **bad** minimum. Run the stated calculations with ordinary Pell steps and `M=2bA+1`, taking any prescribed fault if it arises. Here `t<5^8`; if `2≤t<5` an endpoint has `m<5` or the cutoff search faults. If `5≤t<729`, `A≥t⁴+2` suffices to make the tests through `3^6=729` exact unless they fault, so `m≤2`. If `729≤t<5^8`, the same bound makes all tests through `5^8` exact unless they fault. Thus absent a fault only `s≤4` can be tried in the root loop; none can give the exit `s≡2 (3), s|X` since X is odd. This proves failure of **all-minima success**, not that every minimum is bad: §2 explicitly allows any checked ES witness as a successful zero as well.

**Rate (rel. Siegel–Walfisz and Mertens in fixed progressions).** Among primes `1 mod 24` in `(N,2N]`, the proportion having at least one bad minimum is `≍(log log log N)^(−1/2)`. Indeed writing `T=log log N/(8 log log log N)`, every honest m is between `T/2` and `2T` on a tail. Any inert prime factor ≤`T/2` forces success, and if none is ≤`2T` the honest root loop reaches its unsuccessful endpoint. For either cutoff Y, avoiding `n≡−3 mod l` for primes `3<l≤Y`, `l≡2 (3)`, has proportion asymptotic to `∏_l(1−1/(l−1))≍(log Y)^(−1/2)`: use CRT and Siegel–Walfisz since the combined modulus with 24 is `exp(O(T))≤(log N)^O(1)`. This is a rate for the **code** only.

This is a proof, not a census. Dependencies: z105 `CLOSURE` §§19–25, z78 `IE1_UNITS` §7, z79 `IE1_BASE` §3, z83 `U_TRAP` §§3–5; classical Mordell–Weil, Néron–Tate positivity and height comparison (e.g. Silverman, *The Arithmetic of Elliptic Curves*, Ch. VIII), Nagell–Lutz, ordinary finite-field/character orthogonality, PNT/Dirichlet in fixed progressions and first-order compactness. The code is specified by the finite construction, not expanded into monomials. The auxiliary replay checks only the ordinary arithmetic identities for small arguments, not the compiler, elliptic hypotheses or the nonstandard construction (one Python run: 4320 modular Pell checks, five wrong-power moduli, 330 split-prime checks, 59 nontrivial lifts, 529 CRT joins, 683 exits; R1 reviewer reproduced the run and separately checked the ordinary arithmetic as scoped in §0, including 1610 split primes below 30000 and 780000 moving-gcd cells):

```
ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z108_energy.py
```

## 7. Linking heights, not just residues (R2)

**Result.** Fix any positive ordinary integer `s`. There exists one modified code with the following guarantee. Let B be a signed model of true arithmetic, `K=Frac B`, and R **any DOR extending B**, not assumed to be a model of division or to be initial over B. At an input `n∈B` satisfying the arithmetized §1 test specified next (above a fixed standard threshold), **every** minimum in R gives an ES solution provided

```
     E_j(Frac R) = E_j(K)     for at least one j in 1,…,s,            (7)
```

for the fixed curves below. For the B test keep the branch off `1 mod 24`, and on that class require an inert prime divisor `l` at most **every** honestly computed m in B for these finitely many curves; the §1 bound implies this on ordinary inputs. One sufficient arithmetically defined cutoff on a tail is `floor(floor(log₂ log₂ n)/(32 ceil(log₂ log₂ log₂ n)))`, with base-two logarithms (one can round down to integers after each inner logarithm). Thus the guarantee includes any subfield of a purely transcendental extension of the function field over K of a product of smooth projective geometrically integral curves **of total genus less than s**. In the converse direction we give an extension at total genus s (with extra independent rational variables) and a bad minimum. This last assertion is only for the codes using the special `b=2` modulus below, not all possible reductions.

Use curves `E_j:y²=x³−2d_j³` for fixed positive ordinary integers `d_j`, including `d_1=1`. They can be taken pairwise nonisogenous over ℚ and of positive rank. For each further member choose a large `u` and `d=u³−2`, with valuation one at a fresh prime `p>3` not dividing any earlier d. Indeed `u³−2` has prime divisors outside every finite list (take u twice the product of the list and divide out 2). Its root at such p is simple; prescribe a lift modulo `p²` and increase u. The point `(du,d²)` maps over `ℚ(√d)` to `(u,√d)` on the fixed first curve, and is nontorsion by the canonical height comparison there for large u. At p the discriminant valuation is 6, so the model is minimal and has bad reduction; the earlier curves have good reduction. Use isogeny invariance of good reduction (Néron–Ogg–Shafarevich). Nonisogeny over K follows by transfer for each fixed ordinary degree of rational maps (existence of a particular isogeny uses finitely many coefficients and identities). No geometric nonisogeny is claimed.

For the stated genus consequence, a rational map from a purely transcendental variety to an elliptic curve is constant, by restriction to lines. A nonconstant map from a product of curves yields a nonconstant map on some factor over the function field of the others. On Jacobians this gives a nonzero homomorphism to the elliptic curve, already defined over K by rigidity: a family of homomorphisms between fixed abelian varieties over a geometrically integral base is constant after extending to an algebraic closure, and descends by invariance (equivalently, invariance of Hom under regular function-field extension). This avoids assuming a K-point on each curve. By Poincaré complete reducibility the product of Jacobians cannot have s nonisogenous elliptic quotients over K when its dimension is below s. This proves (7) for this class. Also, without any genus assertion, **all** the one-unit extensions of §5 satisfy (7) for `s=1`: their fraction fields are rational over K.

**Construction.** Run §2 independently for each curve with the following modifications. A final failing witness requires a certified non-answer from **each** run, while one genuine answer suffices for success (fixed finite conjunction/disjunction). This is still one `U`-provable search, compiled once by §2. The elementary exits remain as in §4. Use the corresponding elliptic curve for §3; the homogeneous duplication polynomials for a nonsingular short integral equation have the same resultant argument (`notes/z78/IE1_UNITS.md` §9). All comparisons from §3 hold with curve-dependent constants. Take `M=2bA+1` in every small power except `b=2`, `A≥9`, where take

```
                  M=9(2 floor(A/18)+3).
```

This odd multiple of 9 is between A and `4A+1`. It is chosen for the order-three argument in §9. The positive guarantee under (7) holds equally with canonical `M=2bA+1` throughout. Either convention makes the choice of c in §3 unique. We specify three extra checks:

1. Fix a sufficiently large ordinary nontorsion multiple G on the chosen curve. At **each** small-power Pell certificate (3), including any incoming state used to report overflow, require a bracket for its x-height h. At `h=1` use the trivial tag; otherwise give points `P,P'` with

```
            H(P) < h ≤ H(P'),            P'=P+G or P−G.             (8)
```

   Heights use primitive coordinates as in §3. Specifically allow O with height 1; for finite points use `x(P)=a/b`, `b>0`, `u a+v b=1`, `|u|,|v|≤2(H+1)`, and `y(P)b²` integral of magnitude at most `2H²`. These are open tests with denominators cleared, including the group law in (8) by cases, **no auxiliary slope denominator normalizations required**. The ordinate bound follows from `x³−2d³≤x³`, `x>0`. Require `H(P')` bounded by a fixed polynomial in `n` dominating the single group-law step from `H(P)≤n`, e.g. use absolute majorants before reducing fractions.
2. Brackets are totalized separately at **any** `1≤h≤n`: start at O, replace P by a strictly larger neighbor while below h, or freeze at a bracket. Failure allowed only with a point below h and **both** neighbors certified no larger. Use normalized group-law arithmetic in `U` as in §3 to get these certificates. This costs at most n strict increases, by bounded-state induction. For ordinary points the larger neighbor is strictly higher by choosing `2ĥ(G)` greater than twice the uniform error in `log H−2ĥ`, since one pairing has nonnegative sign. Hence no such failure over B, by transfer. Inside the power loop, brackets are requested at initialization and after each step; the congruence and bound checks on the old state remain mandatory. A failed bracket search needs only its own stated point/neighbor certificate.
3. For each trial argument `r` of `r^(r+3)` in the adjacent cutoff search, first request the new small-power graph at `b=1,k=r`, retaining its certificate (or its fault), with the range `1≤r≤t`. Include this check also on the two witnesses of (6) and wherever the cutoff is used. In the root invariant request `t^i` **first**, including its complete graph in the incoming state, before using i elsewhere. This controls possible alien loop indices even below a scalar bound. The initial clock determining j in §3 is unchanged.

**Why it works under (7).** For a curve satisfying (7) all elliptic points in the checked graphs of this run are old, including at a possible stall. Their primitive coordinates are old too: two primitive representatives of one ratio with positive denominators agree by the two rows and the fact positive units in a DOR equal 1. Bézout coefficients need not themselves be old. Divisions with old inputs have unique results; old-input gcds with rows agree with B by mutual divisibility. Thus Q and A are honest and no stall in (8) is possible.

A Pell unit at an old base `a≥2` lying within a **fixed standard power of a** in multiplicative factor of an old height is itself old. To see this for `x+y√(a²−1)` with `x≥1,y≥0`, first take a B-Pell point with x between that height and `2a` times the height. Divide the two units. In the ordered real closure, after inversion if needed, the quotient is ≥1 and bounded by a fixed standard power of a times an ordinary constant, since each unit is between its x and twice its x. The quotient has coordinates in R by conjugation; its y is nonnegative, and if positive then ≥1, forcing the unit ≥`a+√(a²−1)`. Remove a **standard bounded** number of copies of this last unit until the ratio is 1. No integer part in R is used. This proves the assertion, including the case `y=0`. In particular the initial clock around n is honest and j and t lie in B.

For a certificate (8) both heights are old. Because `H(P)<h≤n`, standard height pairing gives `H(P')/H(P)≤exp(O(√log n))≤A^J` for a fixed ordinary J by (1). The last polynomial comparison transfers to B. Therefore if the base `c≥A` is old, every such x, y is old by the preceding quotient argument. The index congruence then forces any incoming `i≤t+5` to be old, and correct by the ordinary estimates of §3 in B. In particular there is **no** overflow at any `i<k≤t+5` for the stated small bases, even if k has not yet been proved old. A completed call forces k old. This last distinction matters: an alien input k cannot itself license an arbitrary fault. The check at `b=1` forces the cutoff arguments old before using their values as bases. A `t^i` certificate similarly fixes every incoming root-loop index. Thus the rest of the ordinary proofs transfer, including the exclusion of every failed step for arbitrary input roots z: the roots z themselves need not be old, but in step 1 Hensel lifting uses only the unit row for `2z,d`, obtained by the `U` subcall; step 2 uses old-input split data with CRT. There is no failure branch merely from not having a row or a division. At the final invariant, however, **an alien square root could exist modulo a B-prime**. For this reason use the following additional link.

**Root lock (essential).** Require at every incoming root `0≤z<D_i≤t` also a completed small-power certificate at `b=1,k=z`. The same totalization applies as for cutoff indices, since `z≤t` before that call. This excludes every alien endpoint root by the preceding proof, and the final contradiction now transfers from B. A newly proposed z in a transition need not be old to exclude a fault of this small-power call: an incoming overflow would already have an old index within the stated bound. Include the `F(i)≤t` check of §4. Standard success on exactly the §1 sufficient test is retained. The sparse unsuccessful control of §6 still passes the honest linked tests for large k. In particular **these links alone cannot give all-input standard success**.

## 8. Hostile test: the two primitive frames

We now construct a simultaneous escape from all s linkages. We need some geometry to ensure discreteness for the Bézout rows of *both* translates. Freely assigning denominators and hoping that a pair of fractions is primitive does not work.

**Frame lemma (characteristic zero).** On a fixed curve E as above consider the two rational functions `x_i=x(P+iG)`, `i=0,1`, as degree-two maps to the projective line, with G nontorsion. Write `y_i=y(P+iG)`. Attach over E the two frames

```
           r_i=(a_i,b_i) in the nonzero line [x_i:1],
           s_i=(−v_i,u_i),                 det(r_i,s_i)=1.
```

The line bundles are `L_i=O_E(−2[−iG])` (pullbacks of the tautological line). These frame spaces are locally trivial with fiber `G_m × A¹` for each i. The functions `a_i,b_i,u_i,v_i` and `b_i² y_i` are regular on the total space, the latter by pole orders 2 and 3. At the generic point write

```
         b_i=λ_i,  a_i=λ_i x_i,  u_i=w_i/λ_i,   v_i=(1−w_i x_i)/λ_i.
```

Give `λ_i` weight 1, `w_i` weight 2. In the Laurent-polynomial expansion in λ and polynomial expansion in w, with coefficients in the function field of E, **every nonconstant regular function has strictly positive top weight**. Here constants are the ground field. This holds after characteristic-zero field extension.

*Proof.* Use local frames `e_i` of `L_i` and `h_i` with `det(e_i,h_i)=1` to write `r_i=λ_i e_i`, `s_i=λ_i⁻¹(h_i+w_i e_i)`. Under `e_i'=g_i e_i`, `h_i'=g_i⁻¹ h_i+α_i e_i` we have `λ_i'=λ_i/g_i`, `w_i=g_i α_i+g_i² w_i'`. Fix a λ-exponent vector p occurring, and among its terms one w-exponent vector q of maximal total w-degree. Its coefficient therefore transforms by `∏g_i^(p_i+2q_i)` and defines a nonzero section of `⊗L_i^(−p_i−2q_i)` on E. The degree is twice the weight. It cannot be negative. At weight zero the bundle must be trivial, so `p_i+2q_i=0` **individually** since the ratio of these two equal-degree line bundles has infinite order in `Pic⁰(E)` (G nontorsion). Hence q is the only possible top-degree vector for this p and its coefficient `c_q` is constant.

If `q_i>0`, the coefficient one step down transforms by

```
       c'_{q−e(i)}=g_i⁻² ( c_{q−e(i)} + q_i c_q g_i α_i ),
```

where `e(i)` is the coordinate index vector. Thus `w_i^0=−c_{q−e(i)}/(q_i c_q)` supplies regular local choices with exactly the transition of w. The vectors `h_i+w_i^0 e_i` transform by `g_i⁻¹`, giving a nonzero global section of `L_i⊗O_E²`, impossible by negative degree. So q is zero, p is zero and only a constant remains if all weights are ≤0. This proves the lemma. It is the nontriviality of the **simultaneous primitive frames** that has to be checked, not just absence of poles in the x-coordinate of P.

## 9. Simultaneous insertion

Use the input extension B of §5 with `11|X`. Take honest scalar Q and initial clock data for every linkage. This time let C be the convex subring generated by all the A's; still `n>C` by (1). We give each link its own false `2^5` and its own bracket. Every other small-power call at the chosen `m=i=1`, `z=0` can be made honestly in B, brackets and index checks included.

**Residue choice at deterministic M.** This attack uses §7's special `M=9(2 floor(A/18)+3)` for `b=2`, `A≥9`. It is **not proved** for the canonical `M=2bA+1=4A+1`: the R2 replay found `2^(c−1)≡1 mod M` in 15 cases for `9≤A<20000` with that choice, so twisting the exponent there leaves the residue of 32 unchanged. With the special convention M is divisible by 9, so `4c≡5 mod M` gives `3∤c−1`. The order of `2^(c−1)` modulo M is divisible by 3 (reduce modulo 9). Choose `w≥0` in B so `2^((c−1)w)` has exact order 3 modulo M. Thus the residue `r=2^(5+(c−1)w) rem M` differs from 32, but `r³≡32³ mod M`. Since `M>t³+32³` it exceeds t. These facts are transferred in true arithmetic. Use `D=c²−1`, `L=M(c−1)` and the two residues `r_x,r_y` of the B-Pell point of that long index as in §5. In particular the three congruences for the false endpoint are compatible even though the required upper height is not.

**Ordered field and ring.** Work in the ordered multiquadratic field F over K adjoining all the positive `√D_j`. It has B-integer parts by transfer. Take independent positive transcendentals `Z_j` such that

```
     Z_1>C,    Z_{j+1}>Z_j^k,    Z_s^k<b for every b in B with b>C
```

for every standard positive k. As before this uses finite satisfiability by powers of the largest A. For link j use its §5 Pell coordinates at `Z=Z_j`. Additionally choose a generic point P of its curve on a bounded ordinary real arc where `x_i,y_i` are finite, `x_i>0`, and the translates are in the ordinary addition chart. Use the two frames of §8 with

```
                    λ_i=ρ_i Z_j,          w_i=σ_i Z_j².
```

Choose bounded positive `ρ_i,σ_i` generically in ordinary open intervals so the heights and row bounds in (8) hold with `h=(Z_j+Z_j⁻¹)/2`. Indeed `H_i=ρ_i Z_j x_i` since `x_i>1` for the chosen curves; take `ρ_0 x_0<1/2<ρ_1 x_1` with slack, then choose each `σ_i` small compared with `ρ_i²`. These inequalities hold on a smaller open arc. The P's (one affine parameter each), ρ's and σ's have jointly algebraically independent bounded residues over the natural residue field of F, subject only to the equations of the curves. Precisely one can take the x-parameters and the ρ's and σ's with independent residues, and lift the ordinates by the chosen sign in an ordered real closure. This is possible in a further ordered extension by compactness, imposing ordinary positive lower bounds on the magnitudes of each nonvanishing specialized rational function after coefficient normalization, or by adjoining independent ordered residue indeterminates in the prescribed intervals. The curves are geometrically integral, and the finite projection by the x-parameters ensures genericity of the lifted residues. The `Z_j` have introduced no new bounded residues: two distinct Laurent monomials with nonzero F coefficients have infinitesimal ratio or inverse, by the scale inequalities and integer parts in B.

Take R generated over B by the two §5 shifted Pell coordinates `(x−r_x)/L,(y−r_y)/L` per link, and all its frame coordinates and `b_i² y_i`. No inverses of large heights are adjoined. This is a DOR, as follows.

**Gap proof.** Expand a polynomial in the generators first in independent Laurent Pell variables `Z_j`, retaining frame functions as coefficients. Then expand the latter in the generic λ,w charts. For each chart monomial the remaining coefficient is a rational function on the product of curves with coefficients in F. Express the finitely many rational functions over ℚ thereby used in a fixed ℚ-basis of their span. Its basis elements remain independent over every coefficient field here (geometric integrality, or base change of the coordinate ring and localization). The resulting scalar coefficients have a common positive multiplier in C putting them in `B[√D_1,…,√D_s]`, by the formulas and clearing ordinary denominators. Conjugation of the radicals acts on the Pell Laurent indices by the corresponding sign changes, with the **same** chart monomial and rational basis. This uses invariance of the original shifted coordinates under each simultaneous sign change and variable inversion. Thus if some nonzero scalar exceeds C in magnitude, its term is still above C in magnitude after all the scales are applied. Otherwise every nonzero scalar is at least the reciprocal of a positive element of C: use the field norm of the cleared scalar, a nonzero element of B (integrality and normality), and the bounds on all conjugates.

After substituting `λ_i,w_i`, the exponents on the scales are the original Pell indices plus the corresponding frame weights. At each resulting exponent vector the magnitude of the nonzero coefficient is comparable within ordinary factors to the largest scalar magnitude there. Indeed divide by that scalar and reduce; the independent generic residues of P,ρ,σ preclude cancellation. For a fixed ρ,σ monomial and resulting vector there was only one original Pell index vector. Distinct resulting vectors have strictly separated magnitudes by the same argument as for `Z_j` over F, since each coefficient is comparable to an F scalar.

In the case with all scalars bounded by C it remains to see that a nonconstant expression has a **lexicographically positive** resulting exponent vector (last scale most important). Take the top lexicographic original Pell index. If any index is nonzero this top one is positive: the highest active coordinate can be sign-flipped by an automorphism since its D is nonsquare over K. Independent flips are *not* needed. For its nonzero frame coefficient take the highest lexicographic frame weight. It is nonnegative by §8 applied in decreasing order of the links, and positive if that coefficient is nonconstant. To justify iteration, the frame coefficient is a finite sum of products of regular functions on the separate frames. Taking top coefficients in one chart leaves regular functions on the remaining frames over the enlarged coefficient field. If the top weight is zero the lemma makes the function independent of that frame. This also handles the all-zero Pell index case. Consequently some term is above C, and the largest dominates. A scalar expression is in B: specialize all Pell variables at the original tall B-points and use ordinary rational points with primitive integral frames and integer rows for both translates (away from the chart poles); `b_i²y_i` is then integral. This is a specialization in the **independent** frame and Pell variables, valid since the change to ρ,σ is invertible over the rational function field in the scales. Thus the gap proof holds for every polynomial, not just a finite collection of row checks.

**The input still generates a prime ideal.** The ring of the shifted Pell coordinates alone becomes the product-of-conics coordinate algebra over B after inverting the product of the L's; use separate monic equations and independence as in §5. The frame part is the tensor product over ℤ of the ordinary ℤ-subalgebras generated by the indicated frame functions. Tensoring these with the Pell ring over ℤ gives precisely R: there is no torsion (flatness over ℤ), and after extending constants to ℚ the injectivity follows from independence of the variables and geometric integrality, also by localization into the separate function fields. Modulo n the L's are units and `B/nB` is a field of characteristic zero. All these generic fibers over that field are geometrically integral, the frame subalgebras embedding after base change in the corresponding rational function charts over the elliptic curves. Hence the quotient is a domain. In particular `Frac R` is a purely transcendental extension of the function field of the product of the s curves over K: each conic has its rational point, each generic frame has its two free parameters.

The inserted Pell points now have actual certified brackets by construction, with quotient witnesses for (3)–(4) as in §5. Each run admits the bad endpoint `m=i=1`, `z=0`. Combining them gives a genuine failed zero at an input with an ordinary-arithmetic ES solution from `11|X`. This shows why ruling out pure Pell insertion does not settle the larger class of rings.

## 10. Decision after linking

The R1 review's optional genus test is addressed by §§7–9 (developed in parallel with that review and checked in R2; see §0). The F1–F4 table and preflight of §1 still apply: the same exits and same standard guard, and a new test of extension-field geometry, not an `IE₁` countermodel. In particular neither an arbitrarily large **fixed** genus budget nor the proof for all fixed small-factor progressions on ordinary inputs gives all standard success. The separate construction for each s does not let the formula ask for unboundedly many independent elliptic points. Conversely no uniform adversary for **arbitrary** codes is claimed. A further link would have to survive the simultaneous primitive-frame attack, not just the absence of new points in a purely transcendental extension; the latter is automatic. A separate arithmetic ingredient would have to cover the inputs with no small inert factor.

Dependencies beyond §6: standard Picard theory on elliptic curves, rigidity of homomorphisms of abelian varieties, Jacobian functoriality and Poincaré reducibility for the genus corollary, Néron–Ogg–Shafarevich for selecting many nonisogenous curves, and elementary field/ordered-ring arguments above. No computational assumption or extra replay for §§7–10.
