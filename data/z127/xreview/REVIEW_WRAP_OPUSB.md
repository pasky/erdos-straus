# Hostile cross-lab review of z127 WRAP (`notes/z127/WRAP.md` at `14e48be49`) — Opus B

Reviewer: Claude (Opus, Anthropic), independent of the Astra (OpenAI) author. Read `git show 14e48be49:notes/z127/WRAP.md`;
`git diff 446540a69..14e48be49` touches only that note (no scripts or data were added by the lane). Context read:
BYPASS §§1–5.2 (unbroken pair (5)/(6), §5.1 diagonals, §5.2 completion), EISEN §9 dictionary, LIT_SCOUT §2 / STATUS GRH
convention, BUDGET_MULTI §6 (DGMŠ usage), WILD_ES §0.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw found. §1 is correct, and I verified it exactly
on 6,300 constructions. The arguments of §2 (rel. Lean-checked Dirichlet GRH), §3 and §4 hold line by line at the
level checked below. The required fixes concern labels, scope and form. Ordinary ES remains open; nothing here bears on
ES at a prime or on an almost-all bound for ES.

## 1. What was checked, and how

### 1.1 Exact replays
These were run with `uv`, `ulimit -v 2000000`, `timeout ≤120 s`, one process and a `mktemp -d` scratch directory; they are
not committed.

1. **§1 identities (4), constructive direction.** I took R∈{3,5,7,9,11,13}, b≤7 and 150 random pairs (x,y) with
   1≤x,y<50 for each. I set `U=4gx−r`, `V=4Rgy−s` and `q=(RUV−1)/g`. In every one of the 6,300 cases q was an integer
   with `q≡C (4R)`, so the template is consistent on its whole parameter range. In all 6,300 cases:
   * re-deriving x,y from (2) returns the input;
   * `K(L)=K(M)=q`, `K(L[1:])=2RV` and `K(M[1:])=2R²U`;
   * U and V are odd.
2. **§1 completion, which is the real claim.** For each of the same 6,300 cases I took a prime `p≡1 (4)` with
   `q | 1+4R²p` and appended `(pY+X′)/(2q)` to L and `(pX+Y′)/(2q)` to M, then reversed the completed M. I then checked
   the tape equation `D F = J G J D` **exactly** with `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D=diag(p,1)`:
   * it held with sign +, so the lift signs agree, in 6,300 of 6,300 cases;
   * both words have 7 powers (6 switches), so the winding is 3;
   * the absolute diagonals are `{q, Q+4R²gp}`, i.e. wrap index R²g.

   I also derived the matching to EISEN §9 by hand: `a=X`, `b=Y′`, `k≡Y`; the condition `pa+b≡0 (2q)` is equivalent to
   `pXY≡−1 (q)` via `YY′≡1`.
3. **§1 converse** ("any factorization (1) gives the pair"). I checked R=3,5,7,9 at all primes `p<40000` with
   `p≡1 (4)`, over every divisor `q≡C (4R)` of N: 5,742 factorizations. For each I built `(u,1,…,1,w)` and its reverse
   and confirmed the tape equation, with 0 failures and diagonals `{q,Q}`. By hand, `λ=(q+Q−2)/(4R²)` is an integer,
   since `qQ≡1 (4R²)` forces `U+V≡0 (2R)`, and the class `2R+1 (4R)` is self-inverse.
4. **§5 control.** `47119·47563=1+36·62253361`, and all three numbers are prime. The note's script gives `12 0` at both
   diagonals. I also ran an exhaustive check over every divisor V of `(gq+1)/3` for b<200 (well past the bound b≤10):
   0 hits at both diagonals. By hand, `q≥6R²g` follows from `U≥4g−r>3g` and `V≥4Rg−s>2Rg`, which justifies the b≤10
   cutoff.
5. **New small-size evidence (EVIDENCE, not a check of the theorems).** R=3, sampling q≡7 (12) and testing every
   admissible b over all divisors:
   * in `(10⁵,2·10⁵]`, 297 of 300 q have **no** hit at any b;
   * in `(10⁶,2·10⁶]`, 115 of 120 have none.

   A heuristic count of the conditional mean gives about 0.05–0.15 at these sizes, against `μ≍t²` with
   `t≍(log H)^{1/3}`. So §§3–4 are purely asymptotic statements whose thresholds are far beyond computation, and the
   §5 miss is the typical behaviour at that size, not an anomaly (see fix F5).

### 1.2 Checked by hand, line by line
* **§1 algebra.** I checked:
  * `g≡−1 (R)` and `2g≡1 (C)`;
  * `Rr=g+C` and `Cs=4Rg+1`;
  * `RU≡−g−C (4Rg)`, hence 4g divides U+r and 4Rg divides V+s;
  * x,y≥1, because the positive U≡−r (4g) satisfies U+r≥4g;
  * positivity of the powers;
  * the prefix values `U,V`, `2g,2Rg`, `4Rb−1,C` and both recurrence lines for X and Y;
  * the parity of X′ and Y′ (an odd-length even continuant is even), so the appended powers are integers.
* **§2.** I checked:
  * pigeonhole into one side and class: N is prime to 2R, and `s₀≤n/(2φ(4R))`;
  * `H≤Y/2`, `n^{1−o(1)}≤H≤n²`, `log Y≤H^{1/4−2η}` in both branches (using `(1−δ)(2+ε)>2`), and `D≪(log H)^{5A}`.
* **The sieve (6).** I checked:
  * no odd prime of D divides V−1, because `g≡2 (R+1)` when `b=(R+1)j`; this is the reason for that choice of b, and
    it is correct;
  * the local densities `1/(ℓ−1)`;
  * sieve parameter `s=(1/2−η)/(1/4−η)>2`, so `f(s)>0`;
  * BV at moduli `Dd≤H^{1/2−η/2}`.

  This gives a supply of `≫H/(φ(D)log²H)`.
* **(7).**
  * Quadratic character test: the diagonal term is `O(s₀H)`, and `aa′` is a product of two distinct odd primes, so
    `V↦(aa′/V)` is a nonprincipal character mod `4aa′`. GRH gives `≪√H log²(HY)` per pair, so the failures number
    `≪H/s₀+H^{1−4η}`, which is negligible.
  * T₁ and T₂ tests: a difference of size at most `Y^i` has at most `i log Y/log H` prime factors above H, so the
    failures number `≪hH^{1−η/2}`, which is negligible.
* **The DGMŠ step.** `|G|=h(V−1)<2hH≤2s₀²/10⁶` gives `|E∖P|<0.012s₀`.
  * Fibre structure: the fibre of P above 1 is nonempty, and a full fibre would force P=G.
  * The fibre lies in a coset of a subgroup of prime index t.
  * t=2 contradicts the character test (0.9s₀ > s₀/2).
  * For t≥H^θ, i.e. any odd prime dividing V−1, about 0.45s₀² distinct products aa′ lie in one coset of at most 2H/t
    residues. Cauchy gives `T₂≥0.04s₀⁴t/H−O(s₀²)`, which exceeds the threshold `(s₀⁴/H)H^{1/4−3η/2}` by a factor
    `≍H^{η/2}`.
  * The theorem statement matches BUDGET_MULTI §6. Whether Σ includes the empty sum does not matter: apply the theorem
    to `E∪{0}`, noting that 0∈P.
* **Using the subproduct.**
  * Every good V lies in the class `−C (4R)`, which has order exactly 2 because C is self-inverse. One extra good prime
    therefore fixes the parity of the moved copies.
  * The target residues `−gq₀` and `−(gq₀)⁻¹` are units, since `(g,V)=1` and q₀ is prime to V.
  * `|T|≡0 (h)` keeps `q≡C (4R)`.
  * The new pair is again of shape (1) by the converse, and (V,R)=1.
* **Multiplicity.** The binomial lower bound `2^m/(n+1)^{1+φ(4R)}` holds. Distinct transfer sets give distinct q by
  unique factorization. The preimage count is `Σ_{i≤s₀+φ(4R)}2^i C(n,i)=2^{o(n)}`.
* **§2 example.** At most `(1/2)(log p)^{2/3+ε}` prime factors of N exceed Y, `(1/3−ε)(2+ε)<2/3+ε`, and
  `R≤(log log p)^A≤(log n)^{A+1}`. Correct.
* **§3.**
  * Atoms give hits in (2), since `q≡1 (R)`, `g≡−1 (R)` and `(kℓ,R)=1`.
  * At most one atom per ℓ is active, because `g<ℓ` and `k<4Rg` are determined, so W is a sum of independent
    Bernoulli variables given the small digits.
  * (9): the class bookkeeping, the Möbius identity for `g/φ(g)`, and `Σ_{k,k′}1/lcm≪t³`, hence `Σw²/φ≪t⁵`.
  * BV with partial summation: apply it at each y in `[√Z,Z]` inside the integral; the moduli are at most
    `Z^{.1}≤y^{.2}`. Brun–Titchmarsh gives `E(g)≪1/φ`, and Cauchy–Schwarz makes the discrepancy `o(1)`.
  * The harmonic-mass inequality for k free of excluded primes is proved correctly by the stated splitting.
  * `Σ_{ℓ|q,ℓ>log H}1/ℓ=o(1)`.
  * `M₀≍m` in both versions.
  * Centered moments: `(C₀jM₀)^j` via `E e^{z(W−μ)}≤exp(μ(e^z−1−z))`. Taking `j=c₁M₀` gives `exp(−cM₀)`.
  * Only the uniform **upper** bound on μ is used on the CRT fibres, and the lower bound is used pointwise on actual q;
    that ordering is right.
  * Rounding: the coefficient sum and the moduli are at most `exp(O(tM₀))`, with `tM₀≍α³log H` in both versions. This
    is ≤`H^{1/2}`.
  * Distinct indices: pairs sharing a g have expectation at most `(Σμ_g²)^{j′}≤(e^{−.03t}O(M₀))^{j′}`, which is even
    better than claimed.
* **§4.**
  * The larger diagonal lies in `[√N,N]`, and each q gives O_R(X/q) primes p. Summing over dyadic ranges gives the
    first exponent.
  * Rankin step: `Σh^{−3/4}` over `(log X)²`-smooth h is at most `exp(O(√log X))`, so the bound is `X^{15/16+o(1)}`.
  * Davenport/partial-product transfer: fewer than φ(4R) small occurrences remain, the new diagonal is at least
    `√N/X^{1/4}`, and `φ(q)/q≥(2/3)^{φ(4R)}(1−o(1))`. Version 2 of §3 then gives `exp(−c(log X)^{2/3})`.
* **§5.**
  * The Type I identity: `d₁d₂=(pS)²`, both are `≡−pS (k)` iff `4L≡−1 (k)`, and exactly one denominator is a
    multiple of p. The test is exact for Type I at denominator S: the alternative `d=pL` is the Type II case.
  * `k=8y−1≡3 (4)` and `k=O(H)<p`.
* **F1 screen.** It is actually stronger than stated. For R odd, `q≡2R+1≡3 (4)`, so `1+(2R√p)²≡0 (q)` is impossible at
  an odd square p. The input class (1) is **empty** at squares, so F1 is passed structurally.

### 1.3 Not checked
* Upstream geometry or the dictionary proofs (EISEN §§5,6,8–10, BYPASS §§2,8), beyond the exact tape-equation replays
  above.
* Whether the E(6,4) label of TILT §1 is `K(y,(R+1)/2)`.
* The "★ narrower" remark.
* BYPASS §11's payment at 62253361, and its winding one.
* The BYPASS §10 R=5 remark.
* F2 and F4 beyond reading.
* The DGMŠ statement was not re-opened in the source; it was compared with BUDGET_MULTI §6 and the known abstract.
* The Alpöge–Lean GRH status (taken from LIT_SCOUT §2).
* Effectivity, priority and literature novelty.

## 2. Critique and debate

* **GRH is load-bearing for §2, and the Result line hides it.** The index-two exclusion needs
  `Σ_V(aa′/V)=O(√H log²(HY))` uniformly for conductors up to `4Y²`, where Y can be `exp(n^{1/2−})`. Siegel–Walfisz,
  BV-type averages and the classical large sieve all fail there. Heath-Brown's quadratic large sieve gives
  `(HY)^ε(H+Y)s₀`, which suffices only when `Y≤H^{3/2−ε}`. That covers the branch `s₀=√Y` (very dense N) but not the
  advertised `ω(N)≥(log p)^{2/3+ε}` example. Under the repo convention §2 is "PROVED rel. Lean-checked Dirichlet GRH
  (unrefereed)", and this must be visible in the §0 Result and in the "impossible at the minimum" sentence of §2.
* **The exponent 2 in (5) is not an artefact.** Both the character error (`log²Y≤H^{1/2}`) and the T₂ test with θ<1/4
  (forced by the sieve condition s>2) give `log Y≤H^{1/4}`, and `H≍s₀²≤n²`. So the 2 comes from the method; it is not
  slack in the bookkeeping.
* **The pointwise result's hypothesis is extreme.** `ω(N)≥(log p)^{2/3+ε}` is close to the maximal order
  `log p/log log p` and is satisfied by a vanishing set of p. The note says so ("not typical or forced"). The honest
  summary is: GRH + extreme ω(N) ⇒ no R≥5 unbroken symmetric minimum. This is a conditional exclusion of a rare
  configuration and does not advance selection at a minimum.
* **§§3–4 are asymptotic with astronomically large thresholds.** See §1.1 item 5: at H≈10⁶ more than 95% of diagonals
  have no hit at any b. "All but `exp(−c(log X)^{2/3})`" has ineffective c_R and begins far beyond computation. This is
  not an error, but the note should say it so that nobody reads §4 as "the wrap generically fires".
* **The §4 second claim's quantifier is loose.** "If allowed first to redistribute …, one gets … off … primes" should
  read: for every factorization (1), the canonical small-part transfer of §4 yields a split on which §3 version 2
  gives at least `c_R(log X)^{2/3}` indices. The proof gives exactly that.
* **R=3 gives no drop**, as the scope says. §§3–4 at R=3 are equal-cost refits only, and should not be quoted as
  descents.
* **Novelty and value.** The §1 template is a clean variable-wrap generalization of BYPASS §5.2: the index R²g
  replaces the fixed 4p-wrap. It is correct and makes a good lemma. The triage below reflects that it neither proves
  selection nor changes the barrier map.

## 3. Required fixes, by location

* **F1 (§0 Result, §2 Theorem, "In particular" sentence, §5 "supplies").** State the conditionality. Write §2 as
  "PROVED rel. Lean-checked Dirichlet GRH (Alpöge; unrefereed; deduction not formalized), BV, linear sieve, DGMŠ
  Thm 1.5", and say in the Result sentence that §2 is rel. GRH. The current Label line contains the dependency, but
  the Result and §2 read unconditionally.
* **F2 (§0 Triage).** "NULL for uniform selection; positive scoped descent and lower tail" is not an AGENTS §3 class.
  Use one class. I recommend **NULL** (WAVES line only), since the STATUS delta is none and §§1–4 concern one refit
  template, not ES or a listed relaxation. Mention the positive content in the WAVES line.
* **F3 (§0 Result).** Make it one sentence, per the format, or split it into labelled (§1/§2/§§3–4) clauses on one line.
* **F4 (§4 ¶2).** Restate the second claim with explicit quantifiers: for every factorization (1), the §4 small-part
  transfer, and every p outside the exceptional set.
* **F5 (§§3–4 or Scope).** Add one sentence saying that the constants are ineffective and the regime is far beyond
  computation. Optionally cite the small-H EVIDENCE: R=3, 297 of 300 and 115 of 120 sampled q with no hit at
  H=10⁵ and 10⁶.
* **F6 (§2 DGMŠ line, optional).** Note that applying the theorem to `E∪{0}` covers the empty-sum convention.
* **F7 (Screen F1, optional).** Say that for R odd the input class (1) is empty at odd squares, since `q≡3 (4)`. That
  is the actual content of the line.
* **F8 (§2, optional).** Record the unconditional sub-range `Y≤H^{3/2−ε}` via Heath-Brown's quadratic large sieve. I
  did not audit this carefully and offer it only as a pointer.

## 4. Triage and STATUS
Triage **NULL**: a scoped positive refit template, with no barrier or record. STATUS delta: none, which is correct.
FRONTIER: no §3 or §4 change. At most an optional §6/§7 pointer that variable wraps force a three from factor-rich N
rel. GRH, with selection at a minimum still open. Cross-review status: this report is one cross-lab hostile review.
