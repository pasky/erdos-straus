# Hostile cross-lab review: z133 SEED §§7–10 (nested tower) at `81b574fcf`

Reviewer: Claude Opus (side agent z133-rseedd). Author: Astra. Object: `git show 81b574fcf:notes/z133/SEED.md`, diff
`495db1976..81b574fcf` (only `notes/z133/SEED.md`: §0 "Separate result"/"Label (§§7–10)" paragraphs, and new §§7–10; no
scripts or data in the diff).

**Verdict: ACCEPT-WITH-FIXES.** Triage stays **NULL**, STATUS delta **none**. No CLAIMED proof of ES and no major flaw.
The arithmetic, the Hensel tower including the prime 2 and units, the sizes in (9), and the §8 lock all check out by hand.
The algebra was also replayed exactly. The fixes are about the label and the scope. In particular, the source hypothesis
is heuristically absent at every large p, and that should be stated.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §7 setup: F=ph+v odd, prime factors coprime to 2B, "vector of −1 ⇔ −m unit square mod 4a" | hand (Hensel at odd r with r^{2e}‖4a; at 2, v₂(4a)∈{4,5}≥3, so 1 mod 8 suffices) | correct |
| §7 quantities: I≪L/λ, s≫log I, I₀≥λ²⁰ eventually, Y-range contains X² and use-1 endpoint | hand | correct; use-1 inclusion needs (log t)^{0.1}≥10²⁴ ("eventually", harmless) |
| §8 zero-sum construction, room (N₁≤I₀^{.08}), prime counts ≤1.1N_i, all of (9) | hand, line by line | correct (16/15+(n+1)·3·10⁻⁹·16⁻ⁿ<1.1; third estimate needs only λ>s) |
| §8 Hensel tower mod A^{i+1}, 2-adic toggle (j≥3), backward integer reconstruction, unit/positivity, k_*≤Y^{7s} | hand, plus exact replay (§3) for g′=1,2 | correct |
| §8 size chain G_{i+1}²=o(m_i), m_i/A<G_i<2m_i/A, y=o(G_s) | hand | correct |
| §8 arithmetic: hk=v+Dz², mk=pz²+4Gv², k≡3 (4), direct, gcd=D, Type II congruence | hand, plus exact replay | correct (needs p≡1 mod 4, inherited from §1 classes and not restated in §7) |
| §8 lock (both types, both ranges, valuation step z²∣J u′² ⇒ z∣u′) | hand, line by line | correct; see N2 and N3 |
| §9 opening: r count (GRH error, ramification, linear sieve, t/log λ→∞), collision bound, Markov, Kneser index ≤2 with q_* coset, W sizes, D₀=1, CHARGE §3 (2) | hand (CHARGE §3 read at HEAD; with R=W², g=1, both sides of (2) are p^{o(1)}) | correct |
| §9 destination: substitution t→t_*=sλ in BACKBANK §§9–11 (read at `d3012fea6`) | parameter-level check of every constant: n_* vs t_*, h=t_*¹² ≤ n_*, log k_*≤7t_*, block count, (14) ≥ L_*^{36120}/(2φ(k_*)), range U^{m₁}=L_*^{1.204·10⁸} ⊂ (Y^{3000s},Y^{2·10⁸s}], odd-parity class Pq≡−1 (4g) and P²≡1 (8), c∣H | consistent; BACKBANK internals not re-proved |
| §10 non-reuse threshold and 78791 example | hand plus exact replay incl. brute-force minimality | correct (78791 is in fact **prime**) |
| §§1–6, Hughes adaptation, SPLICE §§1–3 interface, CUT §1 beyond the Kneser step, KIT banks | **not checked** (outside the diff, or interface only) | — |

## 2. Main deductions: verified line by line

* **Hensel (§8).** At step i, AG_i mod A^{i+1} is determined by G_i mod A^i. The RHS is ≡ −m_i (mod A), which is a unit
  square mod A, so it is a nonzero square at every odd prime of A. At 2 it is ≡1 mod 8, so a root exists modulo any 2^j:
  (x+2^{j−1})² = x²+2^j x+2^{2j−2}, and the last term is 0 mod 2^{j+1} iff j≥3. Backward: m_i+G_{i+1}²≡AG_i^{tgt} mod
  A^{i+1}, so G_i∈ℤ and G_i≡G_i^{tgt} mod A^i. Units are preserved. Every representative of the class works, because the
  sizes in (9) hold uniformly.
* **Arithmetic.** hk = 4hGDv−ph = D(m+z²)−ph = v+Dz² (using mD=F=ph+v). mk = (mv+Fz²)/h = 4Gv²+pz². 4GD(v+Dz²) = 4x+4G(Dz)²
  ≡ p+4Gu² (mod k). We have (Dz,Dv)=D because z is a unit at A⊇B. D is odd since F is odd.
* **Lock.** For a competitor x=EcV with debt u′≤z, I: k∣z²V−4Jcu′² and II: k∣V+cu′² (valid because (k,p)=1). If I is
  zero, Dz²=4vEc²u′² (parity contradiction). So either V≥k/(2z²) or c≥k/(8Jz²). For II the same split follows directly from
  V+cu′²≥k. Range 1: I is too small; II gives Ec²u′²z²=J, so z²∣J, which is impossible because v_r(J)=v_r(G)≤1 for r∣z
  (m=AG−z² is squarefree) and z>1. Range 2: the dividends EV²z⁴+4J²u′² and EV²z²−Ju′² are p^{o(1)}<k, so I is excluded and
  II forces EV²z²=Ju′², hence z∣u′, hence u′=z. ✓ This lock also does not need (z,m)=1, as claimed.
* **Opening.** The count over r of L⁸⁰/(80t)·Θ(1/log λ) is right, and the sieve level L with sifting range λ⁵ has ratio
  t/(5 log λ)→∞, since log λ≤w^{3.1}=o(t). The p- and q_*-twists are nonprincipal modulo 4j (p,q_*>L≥j, p≠q_*). There are
  ≤25λ collisions per pair, and N=2^{1000t}=L^{693}, so P(block bad)≤L⁸⁰/(Nλ⁴)+O(t log λ/λ³)→0. Kneser: with ≥λ⁵/2 good
  blocks, ∑(|A_i|−|H|) ≥ L⁸⁰(λ/2−1) > r, so the index is ≤2. The index-2 subgroup is the squares, and the nonsquare q_*
  covers the other coset. W > G₁ holds since .4⌊I₀/4⌋ ≫ 2.2N₁.
* **Destination.** All BACKBANK §§10–11 margins survive t→t_*: n_*=exp(w⁴)≥exp(C·2w^{3.1})≥t_*^C, n_*≥exp(w_*^{1.15})
  (3.1·1.15<4), n_*=exp(o(t_*)), bank primes ≥X^{.9}≫t_*^{10000}, h log X≤t_*¹³, and k_*(2/t_*)^{m₁}=exp(7t_*−(12040−o(1))t_*).
  BACKBANK §11 already covers pool primes sharing factors with k (the principal product is ≥1−O(t_*/d)). So pool primes
  dividing B or M are harmless, but the note leaves this implicit (N4).

## 3. Exact replay (sympy, `ulimit -v 2000000`, one process, <40 s, scratch `mktemp -d`)

1. **§10 example.** 78791 = prime, gcd(78791,840)=1, −78791 ≡ 9 = 3² (mod 400); G(197)=294, G(3)=197. I took the first prime
   p ≥ 10³⁰ with p≡1 (840) and 4p≡−25 (78791), namely p = 1000000000000000000000443646441. At both levels the identities,
   k≡3 (4), directness and gcd=D hold. For **minimality** I exhaustively tested every (E,c) with Ec∣x (18225 and 1215
   residues E c² mod k) against −T₀/(4u′²) for all u′<z and T₀∈{1,p}. There were **no hits**, so 197 and 3 are the
   unrestricted minimum debts at their levels.
2. **Nested tower (s=3) toys** with (g′,B)∈{(1,5),(2,15),(1,21),(2,7)}: random m₃∣m₂∣m₁, with −m₃ a unit square mod 4a and
   the factors of identity vector; sympy square roots mod A^{i+1} (including 2^{4(i+1)} and 2^{5(i+1)}); backward
   reconstruction from a random representative y; p≈2^{2500} prime with m₁∣F. At every level these all held: integrality,
   matching A-adic classes, gcd(G_i,A)=1, hk=v+Dz², mk=pz²+4Gv², k∣p+4G(Dz)², k≡3 (4), 0<k<p, gcd(Dz,x/G)=D, D odd. The lock
   is **not** exercised in the toys, because its subpower hypotheses need p astronomically large; it was checked by hand only.

## 4. Challenges and required fixes (by location)

**R1 (§0 "Label (§§7–10)", label form).** "PROVED given the source, relative to Dirichlet GRH, …" misuses the label
vocabulary: GRH is a hypothesis, not a named published theorem. The opening r-count needs GRH (modulus p, height L⁸⁰), so
this is not cosmetic. It should read: **CONDITIONAL on Dirichlet GRH and on the source hypothesis of §7** (relative to PNT,
the lower linear sieve, Mertens, CRT/Hensel, F₂ linear algebra, Kneser, CHARGE §3). The destination is additionally
conditional on the bank and on BACKBANK §§9–11, including its Dedekind ERH and Hecke inputs.

**R2 (§0 "Separate result" and §10, scope: heuristic vacuity).** The source needs F≈8p to have I≥λ²⁰ distinct prime
factors in (Y^{.4},Y²], where the expected number is ∑1/q≈log 5. Even s=1 needs ≳10⁹λ such factors. Under the
Poisson/Kubilius model the chance per shift is ≈exp(−(20−o(1))λ²⁰ log λ), against ≍Y=e^λ shifts (B,g′). So the expected
number of sources at a given p is exp(λ−λ^{20+o(1)})→0 for every λ in range. Therefore §§7–10 are, by heuristic, a
conditional transfer whose hypothesis fails at every large p. Its value is as a ledger statement ("if many factors
coexist, nesting turns them into ≍log I locked drops"). The note says "not evidence that they do", but §0 should state this
quantitative expectation (label it Assessment) so that "≫log I strict decreases" is not over-read.

**R3 (§7 first paragraph, interface with §1).** The phrase "not a claim that the excess multiplicity feared in §1 must
occur" invites the reading that §1 use 2's high-multiplicity fibres feed §7. They do not, as stated:
* §1 has R₀=4g₀D²E∣b, so b (and b/2) is even, while §7 needs B odd (the lock uses D odd).
* The fibre scale is Y=X, i.e. λ=1000t, below §7's λ≥2000t. (As far as I can see, λ>s and Y^{.4}>2L⁸⁰ are the only uses,
  and these would allow λ≥1000t.) The note should say what forces 2000t, or relax it.
* The span condition is not supplied.

Add one sentence saying that §§7–10 do not convert §1's second horn into a long chain.

**R4 (§7 unclear sentences).**
* "Full rank by the even tag products on odd components and one available prime 7 mod 8 would suffice": "tags" is
  undefined in SEED. One prime 7 mod 8 does not by itself span the (ℤ/8)^× factor. Define the terms or delete the sentence.
* "At Y=X² the no-veto input of SPLICE §§1–3 … suffices": give the parameter matching (B∈(Y,2Y] odd, Q⊂(Y^{.4},Y²] versus
  SPLICE's (L⁹⁰⁰,L²⁰⁰¹), and where I≥λ²⁰ would come from), or mark it as an unverified remark. I did not verify this
  interface. The "Equivalently … veto (12) absent" clause is fine: it is the separating functional of SPLICE §7.1 proof.

**Non-blocking (N1–N4).**
* N1 (§7/§8): restate p≡1 mod 4, which k≡3 (4) needs; it is inherited from §1's classes mod 840.
* N2 (§8 lock): give the Type II case of the V/c dichotomy explicitly (from V+cu′²≥k). Also note that "impossible by the
  valuations" uses z>1.
* N3 (§8): "squarefree even if F is not": the basis primes may be small primes of F and may divide F to higher powers.
  That is harmless, as they are used once, but it deserves a word.
* N4 (§9): say that pool primes may divide k_* (primes of B or M) and that BACKBANK §11's orthogonality with characters
  extended by zero handles this. The phrase "avoids 2gP" alone reads as if k_* were not considered.
* §10: 78791 is prime; "squarefree (trial division through 280)" is true but understated.

## 5. Labels, scope, falsifiers

* Scope statements are otherwise accurate and appropriately hedged: no supply at p, no payment, last debt b unpaid, no
  pooling of factors across shifts, no averaging over p in (7)/(8).
* The F1 screen is passed at the opening: −p is a square mod r≡3 (4), which is impossible for p a square. F2–F4 are not
  restated for §§7–10. They are low risk because the result is a chain of unpaid minima, not a solution, but one line each
  would match AGENTS §4 practice.
* Priority, novelty of the "nested divisor + one A-adic progression" device versus PUSH §5: not assessed beyond the note's
  own comparison.
* Recommendation: keep Triage **NULL**, STATUS delta none. Optionally add a FRONTIER §6 METHOD line after R2: "nested
  reuse of one shift gives ≍log I locked drops, but the source is heuristically absent".
