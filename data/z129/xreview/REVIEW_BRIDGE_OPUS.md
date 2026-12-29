# Hostile cross-lab review: z129 BRIDGE (`notes/z129/BRIDGE.md` at `d4b891c39`)

Reviewer: Claude Opus (side agent z129-rbridge). Author lane: Astra. Context read: BRIDGE at `d4b891c39`;
RELAY at `397dfcfb6` (§§1, 4–7, for the table parameters only); `git diff 99168bf2a..d4b891c39`. That diff touches only
`notes/z129/BRIDGE.md` and `notes/z129/SIGN.md`. BRIDGE has **no scripts or data**, and SIGN is outside this brief.

**Verdict: ACCEPT-WITH-FIXES.** I found **no mathematical error** in §§1–3. The determinant lemma, the rational
branch with its divisor-sum estimate (2), the polynomial branch and the lifting in §3 from lines to boxes all check out,
line by line. The fixes are about scope and notation. The most important one is that a "reading" sees only `(G,d,j,k)`
(or `q,x,y,z` by substitution, with the degree multiplied by up to 8). It does not see RELAY's finer table data
`s,r,a,g,A,D`. **Triage BARRIER-SCOPED agreed** (one FRONTIER §6 line; STATUS delta none). There is no CLAIMED proof
and nothing here bears on ES at any specific p.

## 1. What I checked

### §1 (the tables)
* **Identity (1).** Checked symbolically with sympy:
  * `4/q = 1/x+1/y+1/z`;
  * `C = jk−d = (qj+d)/m`.

  The hand derivation is `qj+C+d = 4GdCj ⇔ qj+d = Cm`. **Exact.**
* **Total degrees in `(G,d,j,k)`.** q has degree 4, x degree 4, y degree 7 and z degree 8 (sympy). So "readings in q and its
  three slots by substitution" turn degree D into degree ≤8D. The note says "enlarge B" for heights but says nothing
  about degree. See fix F3.
* **Parameter ranges against RELAY.**
  * G = A g and d = D a with `g,a∈[Z^.01,Z^.02]` and `A,D≤U^α`.
  * `m=sr∈(Z, Z^{2.002}]` gives `j=(m+1)/(4Gd)∈[Z^{.96−o(1)}, Z^{1.97}]`.
  * In §§5–6 we have `s=n s₀` with `n≤U^{O(1)}`.

  So `Z^.009≤G,d,j≤Z³` holds for every terminal (h=1) table of RELAY §§1,4–7. This includes §7 at its α′, as stated.
  Dropping every extra condition gives a superset, which is legitimate for an upper bound. **OK.**
* **Tuple count.** The total number of tuples is `≍H·U^{3β}` plus at most `Z^9=H^{o(1)}` short-interval terms.
  Every k-line has length `≥H/(32Z^9) ≫ Z^.008`, so the length requirement of §2 holds on k-lines. Dyadic G, d and j
  lines have length `≥Z^.009/2 > Z^.008` once the end intervals are enlarged (see F6). **OK.**

### §2 (the line test)

**(a) Y-degree e ≥ 2: the determinant lemma, stressed as requested.**
* **Exponent bookkeeping.** Columns are `(x−x₀)^i Y^h` with `i<t` and `h<e`.
  * The N-exponent is `Σ_cols i = e·t(t−1)/2 = n(t−1)/2`. ✓
  * The height exponent is `c·Σ_cols h = c·t·e(e−1)/2 = c·n(e−1)/2`. ✓
  * Divided by n/2, the N-margin is `((e−2)t+1)/2 ≥ 1/2 > 0`.
* **The height term.** It is beaten *only* by the constant 4 in `ℓ≥4√N`. That constant gives `4^{n(n−1)/2}=H^{≈eK log4·n/2}`.
  This beats `H^{c(e−1)n/2}·n!` as soon as `K > c/log 4` (plus o(1)), where `|Y|≤H^c`.
* **Numerical replay.** For `c∈{1,5,20}`, `e∈{2,3,6}`, `log H` up to 10⁴ and all regimes of `log N`, the inequality
  holds at `K=1.05c/log4` and fails at `K=0.5c/log4`. So the factor 4 is load-bearing and it is present. ✓
* **ℓ-adic divisibility.** In a class with `F_Y` a unit, Hensel gives `Y=φ(x)` with φ an integral power series in
  `x−x₁` on the residue disc. That gives `ℓ^{n(n−1)/2} | det`, by the standard Bombieri–Pila argument.
* **Replay of the divisibility on actual curve points (sympy, exact determinants).** The minimum valuation came out
  exactly at, or above, the predicted `n(n−1)/2` in every class tested:

  | curve | e, t | n | ℓ | classes | minimum valuation | predicted `n(n−1)/2` |
  |---|---|---|---|---|---|---|
  | `Y²=3x+1` | 2, 3 | 6 | 7, 11 | 6 each | 15 | 15 |
  | `Y³−Y=3x` | 3, 3 | 9 | 7, 11, 13 | 5 each | 38, 36, 36 | 36 |
* **Choice of primes.** A list of O(log H) primes in `[4√N,8√N]` suffices. A nonzero `|F_Y|≤H^{O(1)}` has
  `O(log H/log N)` prime factors that large. Chebyshev already gives enough such primes, so PNT is not needed (F7).
* **Classes.** There are ≤eℓ classes. `F_Y(x̄,Ȳ)≢0` forces `F(x̄,·)≢0 mod ℓ`, so there are ≤e roots in Y.
* **Auxiliary polynomial P.** P is nonzero with `deg_Y P<e`. Since F is Q-irreducible with `deg_Y F=e`, we get
  `Res_Y(F,P)≢0`, with x-degree `O_D(t)`. This also covers `deg_Y P=0` (then the resultant is `P^e`) and points where
  the leading coefficients vanish (the formal resultant still vanishes there). The total is `O(√N log²H)`.
* **Points with `F_Y=0`.** These are excluded by the discriminant, `Res_Y(F,F_Y)≢0` (separability in characteristic 0).
  That costs O_D(1) values of x.
* **Stress test.** I tried to break uniformity with `Y²=Ax+1`, A = 223092870 (the primorial up to 23, so `ρ(A)=2⁹`),
  hoping for clustering of the `2^{ω(A)}` square roots. It did not happen:

  | x-interval start | N | count | √N |
  |---|---|---|---|
  | 0 | 10⁶ | 17 | 1000 |
  | 10⁹ | 10⁶ | 0 | 1000 |
  | 5·10⁷ | 4·10⁵ | 1 | 632 |

  This is only a sanity check; the proof is what carries the claim.
* **Verdict on (a): correct and uniform.** The bound does not depend on the number of solutions f(p).
* **Why the uniformity matters.** The trivial route would union over S(p), a hypersurface per ES triple. That fails:
  only `f(p)≪p^{3/5+o(1)}` is known (Browning–Elsholtz, Elsholtz–Tao), and that is far larger than `Z^c`. So the
  note's claim that no upper bound on the number of solutions is needed is substantive, not decoration.

**(b) Univariate exceptional branch: a rational, non-polynomial root `A/B`.**
* **Bézout step.** `uA+vB=R`, and `B(x)|A(x)` then gives `B₀(x)|R`, with R a nonzero integer of size `H^{O(1)}`.
  At `B(x)=0` the specialization is a nonzero constant in Y, so there is no root. The note leaves this implicit (F5).
* **The case split.** I checked the split `|B₀(x)|≤N^{1/2}`, then a large prime factor, then a divisor in
  `[N^{1/4},N^{1/2}]`, and the cost of each case.
  * The large-prime case uses primitivity: `B₀ mod l ≢ 0`, so there are ≤D roots.
  * The middle case uses Rankin: `Σρ(v)(N/v+1) ≤ 2N^{1−σ/4}Σ_{v|R}v^σρ(v)/v`.
* **The local bound `ρ(l^a)≤D l^{a−⌈a/D⌉}`.**
  * By hand: interpolation at D+1 roots that are distinct mod `l^{⌈a/D⌉}` loses at most `D(⌈a/D⌉−1)<a` powers of l in
    the denominators, so `l | content`. That contradicts primitivity. ✓
  * Brute-force replay over `D≤3`, `l∈{2,3,5}`, `a≤5`, on random primitive polynomials plus the extremal
    `∏(x−i·l^s)`: the maximum of `ρ/bound` is **1.0** (attained, never exceeded).
* **The sum (2).** The Euler product gives `log Σ ≪ Σ_{i≤ω(R)} i^{Dσ−1} ≪ U^{Dσ}`. The i-th prime divisor is
  ≥ i+1, and `Dσ<β/2`, so the sum is `N^{o(1)}` because `N≥exp(.008U^β)`. The displayed `log(2U)` factor is just
  slack. ✓
* **Verdict on (b): correct.** It saves `Z^{−.002σ}` with `σ<β/(2D)`.

**(c) Three polynomial roots.**
* **Degree argument.** If the identity `Σ1/A_i≡4/p` fails, it has O_D(1) solutions.
* **If the identity holds.** Letting x→∞ forces the constants to carry `4/p`, so the non-constant reciprocals sum to 0
  identically. One non-constant slot is impossible. Two force `A₂=−A₁`, so no positive pair exists. Three would force
  `0=4/p`. ✓
* **Slot sizes.** The bounds `X≤3p/4`, `Y≤2pX`, `W≤pXY` are correct, so `|Y|≤H^{O(B)}`. ✓

### §3 (from lines to the table)
* **Old roots.** Every old root can be assigned to its linear factor `Y−c`. A root of a factor that depends on a variable
  is never forced to be old. The note handles this correctly but tersely (F4).
* **Non-old factor Φ depending on x.** Irreducibility means its x-coefficients `c_i(w,Y)` have no common Y-factor over
  `Q(w)`. Gauss's lemma would otherwise give a factor free of x.
* **The exceptional hypersurface.** Take `E(w)=Res_Y(Σλ_ic_i, Σμ_ic_i)`, with integer λ and μ chosen so that `E≢0`.
  Then E has bounded degree. Off `E=0` there is no common root, even when both leading coefficients vanish, because the
  formal resultant is 0 there.
* **Applying §2.** Apply §2 to the *specialized selected factors*, not to the `F_i`: §2 is stated for arbitrary bivariate
  polynomials, so this is legitimate. Off E, at least one slot cannot be x-constant, so every success is one of the
  `O(N^{1−c₁})` exceptions. On E, Schwartz–Zippel gives `O_D(vol/min W)`. ✓
* **Translated intervals.**
  * Any choice in which *some* selected factor depends on k is disposed of on k-lines. That factor is then non-old, so
    the "all three slots x-constant" conclusion of §2 is violated.
  * In the remaining choices all three factors are k-free, so the output depends only on `(G,d,j)`. The count is then
    (3D exceptional count) × (`H/(W₁W₂W₃)+1` values of k per triple). ✓
  * This argument alone proves the theorem, so the near-origin pass is redundant (F6).
* **Theorem constants.** The final count is `O(H Z^{−c}·U^{3β})`, with `c=c(B,D,β)`. **OK.**

## 2. Challenges and debate (none of them invalidates the proof)
1. **What a reading can see.** The theorem quantifies over readings that are polynomial in `(G,d,j,k)`. Natural RELAY
   readings would use the private prime r, s, the splits `G=Ag` and `d=Da`, or the ownership factors. None of these is a
   polynomial in `(G,d,j,k)`.
   * The §0 Result line ("one favourably chosen table solution per donor q transfers by a bounded-degree algebraic
     reading") reads more broadly than what is proved.
   * I believe the extension holds:
     * fix A and D from the menu (`U^{O(1)}` choices ≪ `Z^c`);
     * treat `s∈[Z^.001,Z^.002]` as a variable;
     * reparametrize G along the progression `4Gdj≡1 mod s` (lines of length `≥Z^{.007}`; the threshold `Z^.008` is
       arbitrary);
     * write `r=m/s` and clear denominators.
   * This extension is **not in the note**. Either state the restriction in Scope or add that paragraph (F1).
2. **What "non-old" measures.** It is a property of the reading, not of the output. A menu of about `Z³` readings
   `Y₁=X₁+(G−G₀)k`, `Y₂=X₂`, `Y₃=X₃` covers every tuple, yet only ever outputs the fixed triple. This is consistent with
   "multiply by menu size", but it shows two things:
   * the bound is vacuous for menus of size `≥Z^c`;
   * the real content is "a successful bounded reading almost always returns one of the ≤D³ triples that can be read off
     without the donor".

   §0 should say that the menu must have size `Z^{o(1)}` (or `<Z^{c−ε}`) (F2).
3. **How far the barrier reaches.** It excludes polynomial transport of donor parameters only. Every operation actually
   used in ES transfer ideas is outside it: reduction mod p, gcds, choosing divisors of donor slots, floors, factorization.
   The note's Scope does say "not … arbitrary arithmetic on a donor". So BARRIER-SCOPED, not BROAD, is correct. It
   should not be promoted into the §3 barrier map.
4. **Falsifiers tried.** I tried readings that are non-old on a hyperplane, for example `Y₁=X₁+(G−d)k`. The count is then
   `H/W`, as the theorem predicts. Curves that are Q-irreducible but geometrically reducible have finitely many integer
   points. Neither found anything beyond the bound.
5. **Screens F1–F4.** No positivity or local-to-global assertion is made at any specific p, so the screen dispositions are
   accurate.

## 3. Required fixes, by location
* **F1 (§0 Result/Scope, §1 "One reading…").** State that the reading's inputs are `(G,d,j,k)` (equivalently `q,x,y,z`),
  not RELAY's `s,r,a,g,A,D` or splits. Alternatively, add the reparametrization sketched in §2.1 above.
* **F2 (§0 Scope, Theorem).** The bound is per reading, and the menu size must be `<Z^{c−ε}`. Say explicitly that for
  larger menus the statement is vacuous.
* **F3 (§1).** Substituting `q,x,y,z` raises the degree up to 8D. Say "degree ≤D in `(G,d,j,k)` after substitution".
* **F4 (§3, first paragraph).** State explicitly that each old root is assigned to its linear factor `Y−c`, so every factor
  that depends on a variable carries only non-old roots. The k-line step relies on this.
* **F5 (§2).**
  * Rational bullet: add one clause that x with `B(x)=0` give no root.
  * e≥2 bullet: write the explicit exponent `O(√N log²H)`, and state that the threshold `K>c/log 4` comes from `|Y|≤H^c`.
* **F6 (§1/§3).**
  * The near-origin 4D pass is subsumed by the translated argument; consider deleting it.
  * Enlarge the end dyadic intervals so that every line has length ≥`Z^.009/2`.
* **F7 (labels and notation).**
  * PNT can be replaced by Chebyshev.
  * Rename the colliding symbols:
    * x is the line variable but also the first slot in (1);
    * Y is the root variable, the second ES slot in §2, and RELAY's `U^α`;
    * B is the exponent, the constant in `q≤BH`, the denominator `B(x)` and RELAY's B;
    * D is the degree and also RELAY's debt.
* **F8 (§0 Review line).** Update it to cite this review.

## 4. Coverage
* **Checked by hand:** all of §§1–3 line by line, and the §0 statements against the proof.
* **Replayed exactly** (sympy/Python, scratch `mktemp -d`, under 1 GB, each run under 90 s):
  * identity (1) and the degrees;
  * the determinant inequality;
  * the ℓ-adic valuations of the determinant on two curves;
  * `ρ(l^a)` against its bound;
  * the square-count stress test.
* **Not checked:**
  * the multivariate height-of-factors bound (Gelfond/Mignotte through Kronecker); it is standard and I accept it;
  * a full proof that some integer `λ,μ` give `E≢0`; this is standard (a generic linear combination);
  * RELAY's supply theorems; BRIDGE uses only their parameter ranges, and these were verified above;
  * SIGN.md;
  * any Lean formalisation.
