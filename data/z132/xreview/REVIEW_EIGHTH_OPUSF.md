# Hostile cross-lab review: z132 EIGHTH at `e94b6bc05` (all-debt sparsity)

Reviewer: Claude Opus (pi side agent z132-reighthf), reviewing Astra work. Scope: the diff `fe02eeb19..e94b6bc05`, i.e. the
rewritten §0 Result sentence and the new **All debts** paragraph of §1, together with the reduction it relies on (EIGHTH
§1 opening + FIVE §1 criterion at `df7bb0aa9`). §§2+ of EIGHTH were not reviewed (as instructed).

**Verdict: ACCEPT-WITH-FIXES (minor; expository only).** I found no mathematical error. The theorem "in `P<p≤2P` at most
`P^{5/6+o(1)}` integers p (a fortiori primes) admit any retention of `5px` from (1), over all m,d,y" is correct as stated.
Label `PROVED (elementary)` for §1 is justified. Triage: NULL for STATUS is right; it could also be BARRIER-SCOPED (one
FRONTIER §6 line merged with the FIVE/PUSH inverse-five exit line). No CLAIMED proof of ES, no major flaw.

## 1. Reduction to the FIVE criterion (checked line by line)

EIGHTH uses only the **forward** direction: a retaining ES triple ⇒ positive M≡14 (20), B with (2). I re-derived the FIVE §1
proof:
* `n=4C−1=20Gd−1=md+dY−1=5p+dY`; `gcd(n,C)=1` trivially, and `p∤dY` because `d|5p+1`, `y<√m`, `m≤(5p+1)/6<p`. Also
  `G<m<p` gives `p∤C`. So `n/(pC)` is reduced. ✓
* Splitting lemma (`n/Q=1/u+1/v` ⇔ coprime `a,b`, `ab|Q`, `n|a+b`) ✓. If `p∤ab` then `a+b≤C+1<n`, so p sits in one part;
  hence `rt|C, n|pt+r`, i.e. `R′|C², n|p+4R′` (the conversion uses `4C≡1 mod n` and `gcd(t,n)=1`) ✓.
* `nk=p+4R` with `R=Gd²Y` ⇔ `R=x(5k−1)` ✓. `n | dYt−5r` (since `gcd(n,xt)=1`) ✓. The strict case forces `r=C,t=1`
  (no divisor of C lies in `((4C−1)/5, C)`), then `dY=C+1`, which is impossible mod d (d≥6) ✓. The equality case gives
  `Y|25G`, so `Y|G`, so `Y|m`; this is impossible because every divisor of m is 1 mod 5 and `Y≡4 mod 5` ✓. **This is the only place
  where the residual hypothesis is used. My relaxed replay below confirms it empirically.**
* `A=(R−R′)/n=(k−k′)/4>0`, `M=5k′−1=dY−20A`, `R′=GdM+A`, `k′≡3 mod 4` (p≡1 mod 8) ⇒ `M≡14 mod 20` ✓. B is integral via
  `20R′≡−M mod d` ✓. `(25G−B)A=GdMB` ⇒ `5GJ=B(dY−M)` with `J=5dY−4dMB−5M=dL−5M` ✓. `d(25G−B)=M·C²/R′` ⇒ `M|d(25G−B)` ✓.
* Positivity: `J>0 ⇒ L>0 ⇒ 4MB<5Y`; `dY−M=20A>0`; `Y<m` ✓. Factorization `J(5GL−YB)=4M²B²` ✓ (expanded by hand).

Conclusion: the reduction is valid on exactly the §1 setting (p prime, residual factor condition, `m≡11 (20)`,
`Y≡9 (20)`, `Y<m`). It uses no `(G,y)=1`, no squarefreeness and no minimality of y.

## 2. The new All-debts argument (line by line)

* **(2a), first part.** `(25G−B)J=25GJ−BJ=B(5dY−5M−J)=Bd(5Y−L)=4dMB²` ✓. With `d(25G−B)=Mt`, `tJ=4d²B²`, so `J|4d²B²` ✓.
  Here `25G≠B` holds automatically, since the right-hand side is nonzero.
* **(2a), second part.** `J+4dMB=5dY−5M` ✓. `J|4M²B² ⇒ J|(4dMB)² ⇒ J|(J+4dMB)²` ✓. The text is terse ("and `J₀|(2MB)²`"),
  but the argument is correct.
* **Blocks.** `dY<dm=5p+1` ⇒ `DR²≪P`; `4MB<5Y` ⇒ `HK≪R²` ✓. There are `O(log⁴P)` blocks ✓.
* **Bound 1 (`DHR`).** Given `(d,M,y)`, J is a divisor of `25(dY−M)²` (`τ=P^{o(1)}`). Then
  `B=(5dY−5M−J)/(4dM)`, `G=B(dY−M)/(5J)`, `m=20G−Y` and `p=(md−1)/5` are each unique ✓.
* **Bound 2 (`DK+R`) without coprimality hypotheses — valid.** `J=5dY−(4n+5)M` gives the congruence `5dY≡J mod 4n+5` ✓.
  The claim "q coprime to `5dJ₀`" is stated without proof, but it holds unconditionally: `gcd(4n+5,n)|5`, `gcd(4n+5,4)=1`.
  Since `d|n` and `J|4n²`, every common prime factor of q with `dJ` would be 5, which is excluded from q ✓. Hence `y²≡a` with a a unit
  mod odd q has `≤2^{ω(q)}` roots ✓. The `5^v` part is simply discarded (an upper bound) ✓. The n with a given v lie in one
  class mod `5^v`, and `5^v≤4n+5≪DK`, so the count `O(DK/5^v)` is fine ✓. Each n contributes `≪2^{ω(q)}(1+R/q)`, `q≍DK/5^v` ✓.
  Summing gives `DK+R log P` ✓. M is then fixed by the congruence quotient, and G,p follow as in Bound 1 ✓.
  The bound holds for every n, including `q=1`.
* **Bound 3 (`R(K+H/D)`).** `J=B(dY−M)/(5G)<BdY/(5G)<4Bd`, using `Y<20G` ✓. Then `L=(J+5M)/d<4B+5M/d` ✓.
  Reconstruction from `(y,L)`: `4MB=5Y−L` and `JV=(2MB)²` each up to divisor choices; then `d=(J+5M)/L` and
  `G=(V+YB)/(5L)` ✓.
* **Combination.** `min(a,b+c)≤√(ab)+c` ✓. Case `D≤R`: `√(DHR·DK)=D√(RHK)≤DR^{3/2}`, which equals `(DR²)^{5/6}(D/R)^{1/6}` ✓;
  `R≤√P` ✓. Case `D≥R`: `√(DHR·RK)≤√D R²=(DR²)^{5/6}(R/D)^{1/3}` ✓. The term `RH/D≤R³/D≤R²`, and `R³≤DR²≪P`, so
  `R²≪P^{2/3}` ✓. Total `P^{5/6+o(1)}` ✓.
* Primality is never used in the counting. The bound covers all integers p in the dyad. This is stronger than stated, which is harmless.

## 3. Independent replay (uv, `ulimit -v 1000000`, `timeout 90`, a single process, scratch `mktemp -d` = `/tmp/tmp.ZTlKAynwuD`)

1. **Three reconstruction routes vs one another (X=20000, no primality or residual condition, residues `d≡6`, `Y≡9`, `M≡14 mod 20`
   kept).** I enumerated every solution of (2) with `p≤X` three ways: Route 1 `(d,y,M,J|25(dY−M)²)`, Route 2
   `(n,d|n,J|4n²,y` by **brute** congruence test, not by root counting), and Route 3 `(y,L,` divisors). All three found the
   **same 14 tuples**. This confirms that each bound's parametrization is complete on that box. All 14 satisfy both parts of (2a),
   `J<4Bd`, `4MB<5Y`, `dY<5p+1` and `gcd(q,5dJ)=1`. The **converse** (explicit triple) also holds on all 14:
   `k′=(M+1)/5`, `x′=(p+k′)/4` integral, and `4/p−1/x′−1/(pC)` is a unit fraction.
2. **FIVE criterion vs brute-force ES retention (coprime split enumeration over divisors of pC).**
   * The 5 prime p among the 14 (3109, 3469, 3637, 4813, 17989; not residual) give an exact match between the brute-force R′
     set and the criterion R′ set. This is a positive test of the forward direction.
   * For residual primes `p≤3·10^6` in the §1 classes: 6555 `(p,m,y)` triples, 0 retentions by either method, 0 mismatches.
     This is negative agreement only, which is consistent with the rarity implied by `p≪Y⁴`.
   * Relaxed run (p prime, `p≡1 mod 40`, `p≤7·10^5`, residual factor condition dropped): 30567 triples. Every disagreement
     (275) has `Y|m`, i.e. it is the FIVE equality case, and there are 0 others. This confirms that the residual hypothesis is
     needed exactly there and is correctly imposed in EIGHTH §1.

**Not checked:** the root-count inequality only by hand, not numerically; no numerical test of the `P^{5/6}` exponent (the
solution counts are too small to be informative); no positive brute-force instance on a genuine residual prime. Also not
checked: the "Power sparsity even above the threshold" and "Rigidity" paragraphs (pre-existing, only skimmed; `pL²≪Y⁴`
re-derived) and §§2–4.

## 4. Required fixes (minor, by location)

1. **§1 All debts, Bound 2:** add the one-line justification "`gcd(4n+5,n)|5` and `gcd(4n+5,2)=1`, with `d|n` and `J₀|4n²`"
   for "q is coprime to `5dJ₀`". This is the only nontrivial unproved assertion, and it answers the coprimality question.
2. **§1 All debts, (2a) second part:** spell out `J₀|(2MB)² ⇒ J₀|(4dMB)² ⇒ J₀|(J₀+4dMB)²`.
3. **§1 All debts:** "D reset" reuses the letter D, which the preceding paragraph uses as a y-cutoff. Rename it (e.g. `Δ`) or
   say so explicitly.
4. **§0 / end of §1 (scope, recommended):** add one sentence saying that the theorem counts integers p and does not use
   primality. Also say that "this exit misses almost all residual primes" would additionally need an unproven lower bound
   `#branch∩(P,2P] ≫ P^{5/6+δ}`. The current disclaimer "nor for the size of that branch" is correct but implicit.
5. Optional: mention that the `P^{5/6}` bound supersedes the `D⁵P^{−1/2}` bound once `y≥P^{4/15}`, so readers can see how the two
   paragraphs relate.

No falsifier screen is affected: the new paragraph is a pure upper bound with no positive claim at 131, 241, 409, 2521,
3361 or 4545.
