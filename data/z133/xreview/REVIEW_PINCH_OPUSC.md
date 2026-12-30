# Hostile review C of z133 PINCH §§3.1, 5.1–5.2 at `edb1d2c5c` (Opus)

Reviewer: Claude Opus (other lab than the Astra author). Object: `git show edb1d2c5c:notes/z133/PINCH.md`, diff
`68462dc2b..edb1d2c5c` (commits `783ffbc6c`, `edb1d2c5c`; only the note changed, no scripts or data). Focus as requested:
the new §3.1 (115-prime elementary fallback, cumulative test (10), square screen), §5.1 (rough Ω′), §5.2 (even GRAFT
shift), the edited §0 and F1 row. ES remains open. Nothing here is a proof or disproof of ES; no CLAIMED item.

**Verdict: ACCEPT-WITH-FIXES.** Triage: **NULL** (agree with the note). STATUS delta: none (agree). No major flaw found;
all fixes are scope/form. The main deductions of the new sections check line by line.

## 1. What was checked, and how

### 1.1 Hand checks (line by line)

* **§2 row identities, both variants.** With `G=(m+z²)/A`, `D=F/m`, `k=4GDv₁−p`:
  `kh=v₁+Dz²` and `mk=pz²+4Gv₁²` hold for (odd) `h=4g, v₁=B², A=16gB², F=B²+4pg` and for (§5.2) `h=1, v₁=B²/(4g),
  A=4v₁=B²/g, F/(4g)=p+v₁`. Replayed symbolically (sympy, zero residuals). `k≡−p≡3 mod 4` automatically in both; in
  §5.2 also `D_i≡7 mod 8` (p≡1 mod 8 for all six classes mod 840, `8|v₁`, `m≡7`), so `D_i z_i²` is odd. ✓
* **§5.2 parity bookkeeping.** `8|B` ⇒ `v₁=16(B/8)²/g` even, so `p+v₁` is odd and prime to `v₁` (common prime would
  divide p). `A=B²/g ≡0 mod 32`. Type I zero `D_i z²=4v₁Ec²(u′)²` still impossible (odd = even). Valuation step of the
  lock (`ord_l J′≤1` for `l|z`) only needs `(z,A)=1` and squarefree m — unchanged. Exact gcd `(D_iz_i, D_iv₁)=D_i`. ✓
* **Ordinary launch at even B.** `m=Pq≡7 mod 8` ⇒ H even ⇒ `g|H`; `m|p+4H²B²/g` from `B²≡−4pg`, `(4H)²≡1`;
  `x₁=HV′`, `mV′=p+(H/g)B²`, `(V′,B)|p` ⇒ 1; credit `g·(H/g)=H`, debt B; `k₁≡7 mod 8`. No oddness of B used. ✓
  Opening `k₀=(p+4G₁²)/r≡3 mod 4` for either parity of `G₁` (r≡3 mod 4). ✓
* **2-adic criterion / equivalence.** `−m≡1 mod 8` is a square mod every `2^a`, so (7) at 2 reduces to `m≡7 mod 8` in
  both A's (2-part 16/32 resp. `2^{2a}/g`, `a≥3`). Functional ↔ odd squarefree `f|B` with `(t/f)` constant on tags ↔
  `(f/t)` constant (Jacobi reciprocity, `t≡3 mod 4` gives the uniform factor `(−1)^{(f−1)/2}`). The f_* functional on a
  correction: `(−m/f_*)=(f_*/m)` for `m≡3 mod 4` (replayed exhaustively for odd `f<300`, `m<600`: 0 violations), and
  `(f_*/q)=1` is imposed in (1). ✓
* **§3.1 growth inequalities (115-variant).** `m_i∈(Y^{.997b_i},Y^{b_i+.01})` from `q∈(YU/P,YU²/P]`, `P≤Y^{.003}`,
  `U=Y^{o(1)}` (`.001J=o(λ)`). Products of 115,59,31,17 q's are odd counts ⇒ `≡7 mod 8`. Checks:
  `.997·115=114.66>2(57−1.98)`, `.997·59=58.82>58.04`, `.997·31=30.91>30.04`, `.997·17=16.95>16.2`. Using `G<2m/A`
  with `A≥Y²/2` (worst case, §5.2) gives `G_{i+1}<Y^{b_{i+1}−1.99+o(1)}`, still inside the stated `−1.98`. Ratios:
  smallest is `G₄/G₅≥Y^{6.85}/8>Y⁴`. Class mod `A⁴≤(128Y²)⁴` fits in `(Y^{8.1},2Y^{8.1}]`. ✓
* **§3.1 Hensel tower.** `G_{i+1}²≡AG_i−m_i mod A^i`; at odd l the RHS ≡ `−m_i` (unit square by (7)); at 2 RHS ≡
  `−m_i mod 16` ≡1 mod 8. Replayed numerically for three levels (mod A³) at `g∈{1,2}`, `B∈{120,56,48,264}` (even
  case, A=B²/g): all downward `G_i=(m_i+G_{i+1}²)/A` integral and units at A. ✓
* **(10) cumulative variant.** Remove q and tags (exponents ≤1.01 and ≤.003); ≤8 classes (4 odd residues mod 8 × 2
  f_*-signs), unpaired loss ≤`Y^{16}`; pair products ≤`Y⁴`, ≡1 mod 8, f_*-neutral by reciprocity (same class mod 4 and
  same `(f_*/·)`). Nested stopping at 17,39,83,171 gives `Y^{b}≤m<Y^{b+4.01}`; `171>170.04`, `83>82.04`,
  `39>38.04`, `17>16.2`; smallest ratio `G₄/y≈Y^{6.9}`. Available mass `200−1.01−.003−16≈182.98>171`. All sizes
  `Y^{O(1)}=p^{o(1)}` so the lock and CHARGE size conditions hold. ✓
* **§3.1 square screen.** For `p=s²`, `l|m`, `l∤2B` ⇒ `l∤s` ⇒ `(−g/l)=1`; `m≡7 mod 8` ⇒ `(−1/m)=−1`, `(2/m)=1`, so
  `(−g/m)=−1` for g=1,2. Contradiction correct. Replayed: no prime `≡7 mod 8` coprime to B divides `B²+4gs²` (odd
  `s<200`, `B<300`). ✓ The screen genuinely bites (it is the same Jacobi obstruction that empties the q-pool).
* **§5.1 sieve and incidence.** `(v,2D)=1` and `l|P ⇒ l∤B` justify ρ over `l∤2DP`; linear sieve at level `Z^{10}`
  (s=10, f(10)>0), remainders O(1) per d with `Z^{10}≪Y^{.99}`; P_* primes `>Z≥λ⁴`: `O(λ)·(1/Z)=O(λ^{-3})=o(ρ)` since
  `ρ≫1/log Z≫log λ/λ`; optional U primes `>Y^{.25}`: `UY^{-.25}=o(ρ)`. Per-q: modulus `2Dd` with `(d,Pq)=1` (q≫Z)
  only rescales the tag inverses by units, so §5's model bound `E|coef|≤(2+o(1))2^{−(1−o(1))J/2}≤e^{−.33J}` is uniform in
  d; union over `≤Z^{10}+O(λ)+U` moduli and `a≤e^{.03J}` at Markov level `e^{−.1J}` fails on `≤e^{−.199J}` of the pool.
  Total remainder `Z^{10}2^{J+1}e^{−.03J}≤2^J e^{−.0299J}` vs main `≥2^Jρ e^{−.003J}/2`. Large-l arcs: ≤1 integer per
  orientation since the interval is shorter than a turn — the upper bound is valid for any l. (4) transfers to Ω′ with
  room: `∑_V I≤|Ω|e^{−.038J}` and `|Ω′|≥|Ω|e^{−.0001J}`. ✓
* **§5.2 §4-count.** f odd, e=B/f possibly even; `(e,P)=1` (P odd, coprime to B); `(B/l)=ε(e/l)` and `l≡3 mod 4` still
  give ≤2 classes mod P per e. D=4D₀²E₀ with `log(D₀E₀)=o(t²/log t)` is ≤U at λ=t² (`.001J≈5·10^{−8}t²/log t`) and
  `λ=t²` satisfies `10¹²t log t≤λ≤L^{.01}` eventually; `v=0 mod 2D` ⇒ `4gD₀²E₀|B`. ✓
* **GRH scope of the 115 fallback.** §3.1 drops r and the degree-16 field; what remains (§4 quadratic characters, §5
  split/twisted Dirichlet prime counts, r-launch (2) via `(−p/·)`) is Dirichlet GRH only. The Label's "Only §3 uses
  Dedekind ERH" is accurate. ✓

### 1.2 Machine replays (sandbox `mktemp -d`, `ulimit -v 2000000`, `timeout 45`, one process, sympy via `uv --offline`)
Symbolic row identities (both variants); one toy even-B row (p=10001209, g=1, B=16, m=140863, z=31: `0<k<p`, `k≡3 mod 4`,
Type II divisibility, `G|x`, gcd=D, D odd — all True); three-level Hensel tower in the even case (8 cases, all
integral); square-screen census; reciprocity identity census. Total runtime ≪45 s. Scripts were scratch only and are not
committed (toy-sized; they test identities, not asymptotics).

### 1.3 Not checked
The base PINCH material from `68462dc2b` beyond what §§3.1/5.1/5.2 lean on: §3's degree-16 field argument and prime
ideal count (only re-read for parity in §5.2), §4's Gram/exceptional-f argument and (9) (re-read, not re-derived), §5's
(2)-fraction second moment, the CHARGE §3 minimality input and SEED §8 lock beyond the Type I/II derivation re-done above.
No asymptotic minimality can be tested numerically. GRAFT (`2bbeb2119`) read only §§1–2 for the h=1 switch. DIRECT/TENSOR
read only for the parameters quoted in §5.1.

## 2. Challenges and required fixes (by location)

1. **§5.1, DIRECT sentence — scope (required).** PINCH requires `λ≥10¹²t log t`, so "adjusted `log X=λ/2`" forces
   `log X≥5·10¹¹ t log t`; DIRECT's actual `X=L^{1000}` (λ=2000t) is **out of range**. Say so explicitly; otherwise a reader
   will plug PINCH into DIRECT's banks. The bank size `⌈exp(w⁴)⌉` has no source (DIRECT §1 has `n=⌈exp(w^{1.2})⌉`); either
   cite it or replace by "any ≤U primes `>Y^{.25}`" (which is what the proof supports).
2. **§0 Label — dependency (required).** §5.2 cites GRAFT §§1–2 at `2bbeb2119`, which is on the sibling branch
   `side-agent/z133-graft` and is **not** an ancestor of `edb1d2c5c` (the link is dangling in this tree). Add GRAFT §§1–2
   (`2bbeb2119`, "resolves on integration") to the "Uses" list, and note that §5.2 re-verifies the needed identities itself.
3. **§3.1, after (10) — honest scope (required).** The mean of `∑_{l|F(B),l≤Y²} log l` over Ω is ≈`2λ` (densities
   `(1+(−pg/l))/l`; P contributes `.003λ`), i.e. exponent ≈2 in base Y, so (10) at exponent 200 is a large-deviation event
   on a negligible set. The conclusion "the distinct-prime product through Y² is bounded by `Y^{200}` on all surviving
   arrivals" is true but constrains only atypical B. State this, and soften the §0 phrase "enough total small-prime log
   mass" accordingly. (Same remark, already implicit, for I≥43/115 vs mean `I≍J/λ→0`.)
4. **§5.2 bullet 1 arithmetic (minor).** "`200−16−.003>171`" omits q's exponent; write `200−16−1.01−.003>171`. Also in
   §3.1 (10) proof "no zero sign since `(F(B),B)=1`" is false at even B; under §5.2 say "since the odd part of F is prime to
   B".
5. **F1 row (minor).** "it would give a Type II shift with a negative symbol" is opaque; replace by the actual §3.1
   argument: `m|B²+4gs²` coprime to 2B forces `(−g/m)=1`, while `m≡7 mod 8` gives `(−g/m)=−1`.
6. **§1 (optional).** The sentence "replaces the opening by an earlier lift and uses three large divisors" describes only
   §§2–3; add "(§3.1: no opening, four divisors)".

## 3. Debate points considered and dismissed
* *Do the tag corrections for different levels collide with pair primes in (10)?* No: tags are removed from the pool
  first; levels need not be nested in the tag part (note says so).
* *Does §5.1's large-l test need small modulus?* No: only an upper bound, ≤1 integer per orientation per arc.
* *Does even B break §4's two-class count?* No: it uses `(e/l)` for any e coprime to P.
* *Does §5.2 interfere with §5.1?* They are explicitly exclusive (`(v,2D)=1` vs `v≡0 mod 8`).
* *Uniformity.* All new constants (f(10), 8 classes, exponents) are absolute; costs are uniform in `P_*≤Y^{10}`,
  `λ⁴≤Z≤e^{.00001J}`, `D≤U`; choice order D,v,P_*,Z → g,P → q → E is respected.

Labels: PROVED-relative label is appropriate for §§3.1, 5.1–5.2 given the fixes; NULL triage and "STATUS delta: none"
are correct (no ES consequence, no payment, density only on a sparse prepared union).
