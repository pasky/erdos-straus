# Hostile cross-lab review C — z133 FREESLOT at `4c553b01c`

Reviewer: Claude Opus (cross-lab, author Astra). Object: `notes/z133/FREESLOT.md` at `4c553b01c`, diff
`b1e4c34df..4c553b01c` (new §5 and the §0 Result/Label (§5) and Triage lines, the F2 row, the strict-move sentence in §1).
The diff touches the note only; it adds no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §5. The fixes are about scope, wording and rate. Triage
NULL (no fixed-p consequence) plus BARRIER-SCOPED, as proposed. STATUS delta: none (agree). No CLAIMED proof, no major
flaw.

## 1. What §5 proves, restated

For primes `P<p≤2P` in the six square classes mod 840, `X=L^1000`, and any CUT-shape preparation (D, A, E, g) and
b-class (9), the result holds outside `O(P·L^{−1−ε/2+o(1)})` primes. For each `i∈{0,1}` separately there are `≥L^{1−ε}`
distinct `b∈(1.2X,1.8X)` with an explicit chain `(1,H)→(H,b)→(b,1)` of direct Type II lifts. Its last label is
`n=m^i d r`, so `m|n` (i=1) or `m|k` (i=0). The last move pays ES via §1 (3). Unconditional (BV, SW, BT,
fixed-AP PNT) but ineffective (SW). Almost-all only.

## 2. Line-by-line check of §5

* **Chain validity (hand and numeric).** Level 1: `k₁=(p+4H²)/t` with `t≡3 mod 8` gives `k₁≡3 mod 4`, and
  `t x₁=p(t+1)/4+H²`. With `(H,(t+1)/4)=1` this gives `(x₁,H)=1`, so in CHARGE §3 notation `D=1, W=H`. CHARGE (2) holds
  at these sizes: `x/k≈t/4`, and the left sides are `≪L^20 X^8≪p`. Level 2: `R=H²b²/g`, `U=Hb/g`, `D=(U,x₀/g)=H/g`
  (using `(b,V)=1`), `W=b`. CHARGE (2) holds with left sides `≪X^14`. Level 3: `k≡−p mod 4b` gives `b|x`.
  Then `c=(v+a)/k=(n+1)/(4b)` (I rederived it: `v+a=(4g(p+k)+b²)/(16gb)=k(n+1)/(4b)`), and the three denominators
  `x, pbc, 16gpvc` sum to 4/p. Both old slots change: `x≠x₀` by the level-2 minimum `b>1`; `pbc=p(n+1)/4≠pH` since
  `n≠m`. Debt 1 is trivially minimal.
* **Disjointness of `m,d,r`.** `q<60X<X³<` the primes of d `≤P^.03<P^.07<r`. A is a unit mod b by (9), and `q∤b`.
  Hence `n|N`, `n≡−1 mod 4b`, `n>P^.07`, `k≥P^{.89−o(1)}`. Both placements are proper. Correct.
* **Mean.** The q mass `≫1/log X` (one unit class mod 4g, PNT-AP, `X/A→∞`). The t mass `≫1/log B` comes from a sieve
  modulo the *fixed* modulus `8∏_{l≤B}l`, which is legitimate because B is fixed. The `(H,(t+1)/4)=1` loss uses BT for
  `l≤L³` and `≤3` large factors otherwise; I checked it. The `q|b` and `t|H` deletions: there are at most ~112 primes
  `t>L⁹` dividing `H≤15L^1000`, which is bounded, so this is fine. The d mass is `≍L/log X`. The truncation by the
  `E log d≤.002L` Markov step keeps `≥14/15`. The r mass is `≍1/φ(4b)` by SW, since `4b≤8L^1000` is polylog in `P^.07`.
  `D²EA` and the preparation and class counts are `exp(O(Z log²Z))=L^{o(1)}`. So `μ=L^{1±o(1)}`. Correct.
* **Pairs and variance.** Cross-range coincidences are impossible (the ranges of t, q, d-primes and r are disjoint). A
  shared r or a shared d-prime forces `b=b′` (it divides `b²−b′²<X³`). For a shared q, `b′≡±b mod q` leaves
  `O(A)=X^{o(1)}` choices of b′. With only t shared, there are 2 classes of q′ mod t, weight `O(1/t)`, and
  `∑1/t²≪L^−9`. The same-b bound: the common-r case reduces to `m^iu≡m′^iv mod 4b`, giving `O(L)` (when `u=v=1`)
  plus `O(L³log L/X)`. The `lcm=fuv` and `φ(fuv)≥φ(f)φ(u)φ(v)` steps hold also for non-squarefree d. So
  `Var S≤L^{1+o(1)}` and the expected number of same-b pairs is `≤L^{1+o(1)}`. Correct.
* **Transfer.** Each pair modulus satisfies `z≤P^{.22+o(1)}·W≤P^.23+`, inside the BV range. The multiplicity bound
  `X²τ(z)^8` is correct (8 parameters divide z). The Cauchy step against `∑τ^16 P/z≪P L^{2^16}` works with an arbitrary
  BV log-saving, which absorbs `X²=L^2000` and `φ(W)=L^{o(1)}`. W is `L^{o(1)}`, so SW applies to the class sizes
  modulo W. Correct.
* **Conclusion and rate.** Chebyshev gives `P(S<μ/2)≤L^{−1+o(1)}`. Markov at `L^{1+ε/2}` gives `L^{−ε/2+o(1)}`.
  Cauchy gives `#b≥(μ/2)²/L^{1+ε/2}=L^{1−ε/2−o(1)}≥L^{1−ε}`. The union over `L^{o(1)}` tests is fine for fixed ε. So
  the exceptional count is `O_ε(P·L^{−1−ε/2+o(1)})`. "o_ε(P/L)" is true but hides this rate (Fix 2). Markov
  dominates; Chebyshev alone would give `L^{−1}`.
* **Unconditionality vs CUT.** §5 needs no PRIMITIVE (6) E-test (E is arbitrary), and A is chosen by fixed-AP PNT.
  So the "no GRH/Hughes" claim is correct. Concentration here is a plain BV second moment on a jointly CRT-selected
  family. It **does not** upgrade CUT §§1–4 (GRH; Hughes adaptations for the diffuse branch), which hold at **every**
  large hard p. Nor does it touch CUT (5). The quantifier difference (almost all vs every) is the entire gap, and the
  note's "Unpaid gap" paragraph correctly says so. HINGE §5 (BV, almost all) already gives almost-all chains ending in
  payment. The novelty here is narrow: both slots change, the old label is reused as a factor of n or k, and the first
  drop has constant ratio. This is consistent with triage NULL.
* **Matching CUT's shape.** With `p∈(P,2P]`, `X(p)=(log p)^1000=X(1+O(1/L))`. The margins `b∈(1.2X,1.8X)` and
  `m∈(40X,60X]` therefore sit inside CUT's `(X(p),2X(p))` and `(32X(p),64X(p)]`. `t∈(L⁹,L¹⁰]` lies within CUT's
  `(L⁸,L¹⁶]`, and `d₀=1`. Correct.
* **F2 row.** I rederived `64g/p=1/(av)+1/(pac)+1/(pvc)`, which implies 8/p. 8/131 and 8/241 have **no** 3-term
  unit-fraction representation (exhaustive search), so the row is correct. Note that 241 (`≡3 mod 7`) is also outside
  §5's classes. It is relevant to §1 at fixed p only.

## 3. Required fixes (by location)

1. **§0 Result/Label (§5):** change "at almost all primes" to "at almost all primes in the six classes
   `1,121,169,289,361,529 mod 840`" (or prove the statement for all `p≡1 mod 4`, which the proof seems to allow, and
   then say so). Also change "On the actual polylog-scale two-level arrival law of CUT" to "on a CRT-selected subfamily of
   CUT-shape first-arrow incidences (`16gD²E|b`, `t∈(L⁹,L¹⁰]`, `40X<m≤60X`), not CUT's retained arrivals". As written,
   the reader takes "actual" to mean the arrival set CUT proves exists.
2. **§5 Theorem statement:** state the rate explicitly as exceptions `O(P L^{−1−ε/2+o(1)})`, ineffective via SW. Also
   state in §0 that this is almost-all and does not replace CUT's GRH/Hughes every-p dichotomy.
3. **§5 notation and claims:**
   * "Here A is CUT's P" clashes with the prime scale P. Add a one-line warning or rename.
   * Change "extra dyadic divisibility" to "extra factor 4 (`16g` instead of CUT's `4g`)".
   * "Thus we use a subset of CUT's Ω" holds only when E also passes CUT's PRIMITIVE (6) test. That test's existence
     uses GRH, and CUT's Z depends on p, not on the dyad. Say "contains CUT's admissible choices as special cases".
4. **§0 Label (§5):** add the trivial inputs (CRT, Chebyshev, Markov, Cauchy–Schwarz).
5. **§0 Review:** record this review.

None of these changes the mathematics.

## 4. Replays (scratch `mktemp -d`, uv+sympy, `ulimit -v 2e6`, one process, <45 s)

* **§3 planted family.** Smallest b is 5216. For the first 3 primes in the class (`313033338040081`,
  `506111270792401`, `892267136297041`) I checked `m|N`, `n|N`, `c=3`, `m|k`, the ES identity at level 3, and
  `11x=3p+H²` with `(x,H)=1`.
* **400 toy §5 chains**, 200 per i, random `g∈{1,2}`, A a product of 2 primes, small q, t, d, r, and p prime by CRT in
  the class 1 mod 840. For each I checked:
  * all of the divisibility, integrality and mod-4 conditions at levels 1–3;
  * `k₀`, `x₀=HV`, `(b,V)=1`, and `c` integral at every level;
  * the ES identity and the `64g/p` identity;
  * that the slots change, and `m|n` (i=1) or `m|k` (i=0).

  All passed.
* **F2.** Exhaustive search finds no 3-term representation of 8/131 or 8/241.

**Not checked:** unrestricted minima numerically (only CHARGE §3's hypotheses by hand at asymptotic sizes); the
CHARGE §3 proof; §§2 and 4 (unchanged in this diff); asymptotic scales and constants (the note itself calls them
numerically vacuous); BV/SW constants; CUT internals beyond (1), (5) and the preparation shape.
