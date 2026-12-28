> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

I found no fatal or gap-level problems in Theorems P and Q. Both thresholds come out where the note says, from my own re-derivation. The fixes needed are local wording and documentation fixes.

# Review: z120 `notes/z120/ARTIN.md` §7, Theorems P and Q (cross-lab Opus review of Astra work)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, file `notes/z120/ARTIN.md`, lines 227–329.

**Scope:**
- **Reviewed:** §7 intro, §7.1 (both statements and the "top value" paragraph), §7.2 (the upper bounds (16)–(18) and the size-limit removal), §7.3 (the pinned second moment (19) and the BV transfer) and §7.4 (the Q construction, variance and transfer).
- **Prerequisites read as interfaces:**
  - `notes/z80/EXTREME.md` §1: the sparse-set transfer and its moment of w(x).
  - `notes/z79/LOWER_TAIL.md` §§2 and 4.3: the pin-deletion template and the BV multiplicity argument.
  - Elsholtz–Tao Prop. 1.4 (`sources/elsholtz-tao-1107.1010.pdf`, statement only).
  - §1's two-slot criterion, which is classical.
- **Not reviewed:** §§1–6 and §§8–14, except where §7 quotes them.

## Verdicts

| Item | Verdict |
|---|---|
| Theorem P: upper bounds (§7.2, general case) | ACCEPT |
| Theorem P: lower bounds (§7.3) | ACCEPT (cosmetic fixes) |
| Theorem Q: upper bound (§7.2, prime-k band) | ACCEPT-WITH-FIXES (local wording) |
| Theorem Q: lower bound (§7.4) | ACCEPT-WITH-FIXES (local wording) |
| "Why the top value fails" (l.250) | ACCEPT |
| Proposed STATUS delta (l.17) | ACCEPT-WITH-FIXES (needs the exact band) |
| Priority / novelty | UNCHECKED (outside this assignment) |

## Re-derivation of the thresholds

**Heuristic exponents.**
- The total number of solutions over p in (X,2X] is about X·L² (Elsholtz–Tao average). Demanding R | x divides this by R; dividing by the prime population X/L gives a proportion of L³/R.
- Fixing k to be a prime in (T,2T] gives about X·L/k per k, and Σ 1/k over the band is ≍ 1/log T. That leaves X·L^{1+o(1)}/R primes, so a proportion of L^{2+o(1)}/R.
- These match (16) and the means μ in (19) and §7.4: μ = L^{3+o(1)}·w for P and μ = |𝒬|β₀w = L^{2+o(1)}·w for Q.

**Reserve sums.**
- d distinct primes, b-th powers: Σ1/R ≤ e_d(l^{−b}) ≤ d^{−bd}∏(1+d^b/l^b) = exp(−bd log d + O_b(d)). I checked the O_b(d) claim (factors below d give exp(O(d)), the tail beyond d gives exp(O(d))).
- With d = ⌈tH₀⌉ one has d log d = tλ(1+o(1)), so Σ1/R = L^{−bt+o(1)}. Hence the D_b thresholds are 3/b (P) and 2/b (Q).
- Single prime powers: Σ_{s≥L^t} s^{−b} ≪ L^{−(b−1)t}. Hence the P_b/B_b thresholds are 3/(b−1) and 2/(b−1).
- On the lower-bound side the reserve lists give the same values:
  - P, D_b: the singleton R has 1/R = L^{−bt+o(1)}.
  - P, P_b: Σ_{l∈[L^t,2L^t]} l^{−b} = L^{−(b−1)t+o(1)}.
  - Q, D_b: J = ⌈log d⌉ groups, so w = J/F = L^{−bt+o(1)}.
  - Q, P_b: w = L^{t−bt+o(1)}.
- The thresholds match in all four cases.

**Numerical replay** (independent scratch script, `ulimit -v 1800000`, sympy):
- The §7.3 hit identity: b′=(cp+a)/f, k=(p+4a²d)/f=(a+b′)/c, x=ab′d=(p+k)/4, 4/p=1/x+1/(cpb′d)+1/(cpad), x<p. Exact on 1227 random small (a,c,d) with prime p in the class.
- The Möbius expansion φ(g)[g|y] = Σ_{h|g}Σ_{j|h}μ(h/j)φ(j)[j|y]. Exact for g<200, 0≤y<60.
- The complete-model claim that E[[h|f]G_h(a+vc)] = 0 for h>1. Exact enumeration for h ∈ {5,7,11,13,25,35,49,65}, R=9, several v.
- The bound (18) against exact e_d (b=2,3; d up to 20). The bound holds; the slack is O(d), as claimed.

## Detailed checks

### Upper bounds (§7.2)

1. **The parametrization (17) is right.**
   - Sorted solutions force x ≤ 3p/4 < p, so p ∤ x.
   - k=4x−p satisfies (k,px)=1, since gcd(4x−p,x)=gcd(p,x)=1.
   - The p-oriented slot gives k | pu+v; with p≡4x (mod k) and x=uvw, cancelling v leaves k | 4u²w+1.
   - These are exactly the ET Type I/II charts behind EXTREME's w(x) (`EXTREME.md` §1, eq. (1)). So the sparse transfer applies to the same objects.
2. **Splitting R** among u, v, w always exists prime by prime, with at most τ₃(R)=L^{o(1)} choices for R ≤ L^C. The coefficients are ≤ 4R².
3. **The quadratic case.** ET Prop. 1.4 is stated for Σ_{a≤A,b≤B} τ(kab²+1) ≪ AB log(A+B) log(1+k) with k ≤ (AB)^{O(1)}. The note's K a² b′+1 is the same form with the roles swapped. K ≤ 4L^{2C} ≤ Y once Y ≥ L^{4C+4}. Below that, τ(n) = L^{o(1)} for n = L^{O(1)}.
4. **The linear case.**
   - The unit-coefficient claim holds for both k and its complement, because (u,v)=1 makes every divisor of u+v coprime to u and v.
   - The cutoff √(2RV) ≤ V needs V ≥ 2R, which holds since V ≥ c₀L^{2C+2}.
   - The count is S(V log V + √(RV)) ≪ YL per box, so Y·L^{2+o(1)} over O(L) boxes.
5. **The passive-variable BT bookkeeping** is correct: Σ_Z (X/RZ)·Y-count·Z/log 2Z = (X/R)L^{2+o(1)}Σ_Z 1/log 2Z, and Σ_Z 1/log 2Z = O(log L). Small Z gives no BT saving, but none is needed.
6. **The second bound of (16) (Q).** The three-way case split is complete. If the longest side is active, it is ≥ (X/R)^{1/3} ≫ k: restrict it to ≤2 classes and run BT in its progression index. If the longest side is passive and some active side is ≥ k: restrict that side and run BT on the passive side. If both active sides are < k ≤ 2T: there are O_C(1) prime divisors >T of a polylog-size value, the passive length is X^{1−o(1)}, and the total is (X/R)L^{−1+o(1)}log²T. Summing Σ_k 1/k ≍ 1/log T gives (X/R)L^{1+o(1)}.
7. **Size-limit removal.**
   - A d-set with R > L^C gives s=∏l with s^b=R>L^C, so no sub-product argument is needed. The integer count is ≪ X·L^{−C(1−1/b)}.
   - EXTREME's transfer gives (X|S|)^{1/2}L^{O(1)}, which is O_A(L^{−A}) relative to the prime population once C is large in terms of b and A. I accept this as an interface: it has three Opus reviews on file, and I read its moment proof but did not re-verify it.

### Lower bound for P (§7.3)

8. **Mean.** The atom weight φ(f)/f times the Haar probability 1/φ(f) is exactly 1/f. With the harmonic masses and primitivity this gives μ ∼ (.005L)³w/(4ζ(2)). The list-union inclusion–exclusion error is O(w²) = o(w).
9. **Pinned row.**
   - The conditional mean of another atom is φ(g)[a+vc≡0 (g)]/f with g=(f,f_i). I checked this: φ(lcm)φ(gcd)=φ(f)φ(m).
   - After the expansion, conditioning on h | f makes (a,c) uniform units mod h. Each j-term then averages to 1, so the complete model keeps only h=1.
   - Small h ≤ X^{.001}: there are only τ(m)² terms, and the error X^{.006−.04} beats the factor j ≤ X^{.001}.
   - Large h: the bound 1/h + 1/E + j/(ABh) + j/(ABE) is correct. The dangerous last term is handled by j | ac_i−a_ic. If that determinant is nonzero, j ≤ 2X^{.09} < ABE = X^{.12−o(1)}. If it is zero, primitivity forces (a,c)=(a_i,c_i), and then h | d−d_i ≠ 0 gives h ≤ X^{.045}.
   - Unlike LOWER_TAIL, the pin modulus here is f_i alone (no Q), so j | f_i directly. This is a correct adaptation.
   - The R-reserve enters only through the parameter d, not through a congruence on p. That is why a singleton R causes no extra correlation, and it is what separates P from Q.
10. **Transfer.**
    - Joint moduli are ≤ 16X^{.27}.
    - The multiplicity bound ρ(l)² and the Hölder chain ρ⁴ ≤ τ(l)³Σ_{f|l}τ(f+1)⁸ are as in LOWER_TAIL §4.3.
    - Because w ≥ L^{−C}, μ is at least a fixed log power, so the additive O_A(L^{−A}) error is harmless even in the tail regime μ→0.
    - Paley–Zygmund needs weights ≤1, which holds.

### Lower bound for Q (§7.4)

11. **Atom validity.**
    - q≡3 (8) and p≡1 (8) give x=(p+q)/4 odd. R_i·a·b′ is odd and coprime to q (label primes >Z>2T; reserve primes are below Z and disjoint from (T,2T] for every fixed t). So R_i·a·b′ | x.
    - a+b′ = cq gives Type II with y,z ≥ p.
    - The mean is 1/(2φ(R_i)φ(ab′)), and β_q ≫ L²/(q log²Z).
    - The square-removal and common-factor losses are dominated because Z = L^{256+t} ≫ qL·log Z.
12. **Variance.** I checked each case.
    - **Distinct q, distinct i:** CRT-independent, or incompatible when a shared label prime l>Z>|q−q′| would be needed.
    - **Distinct q, same i:** the joint probability is the product times φ(R_i) when q≡q′ (R_i). With the dimension-2 upper sieve this is O((μ/J)²) per i, so O(μ²/J) in total. This is why J→∞ is needed: one reserve alone would give an O(1) excess, not 1+o(1).
    - **The R_i > √T branch:** (μ/J)²·log²T = o(μ/J), because μ/J ≤ L^{−30+o(1)}.
    - **Identical labels, different i:** μw = o(μ²), since |𝒬|β₀ = L^{2+o(1)}.
    - **Eight cells:**
      - The rank-2 claim holds. A rank-1 matrix with occupied columns in {−1,0,1}²∖0 has rows equal or opposite, or one row zero. Equal is excluded by distinctness. Opposite is excluded by the disjoint a and b′ ranges. A zero row is impossible since a′b″>1.
      - A 2×2 determinant of ±1 or ±2 gives ≤2 class pairs mod q.
      - Each cell is a product of primes >Z>q, so its harmonic sum in one class mod q is O(L/q).
      - Total L^{8+o(1)}/T·(w+w²) = o(μ+μ²).
    - Result: E N² ≤ μ² + O(μ) + o(μ²). So P(N>0) ≫ min(1,μ), and P(N>0)→1 as μ→∞.
13. **Transfer.** Moduli are ≤ X^{.13}. The multiplicity is polylog: i, q, the sign classes mod q ≤ L^{64}, then τ(l)^{O(1)}.

### Other checks
14. **Uniformity in b.** All constants depend on the fixed b (and t, A, and C chosen from them). Nothing is claimed uniformly as b→∞, and nothing needs to be. The case b=1 is correctly excluded.
15. **Two types.** The lower bounds produce Type II solutions with the selected power entirely spare (R coprime to the opposite pair in Q; ab′ | x/R in P). The upper bounds cover all solutions, both types, including p≡3 (4) and k=1. So the "Type II only" variants follow.
16. **Averaging leak.** None found. Everything is stated in prime probability with the maximum over solutions taken per p. §7 and §8 correctly disclaim any per-p conclusion.
17. **The l.250 corollary.**
    - 0.20·64 = 12.8. The product of the first d primes 3 mod 4 is L^{12.8+o(1)}, so R = L^{25.6+o(1)}.
    - (15) at b=2, t=12.8 gives L^{−22.6+o(1)}.
    - The fibre has relative population L^{−12.8+o(1)} (Siegel–Walfisz), so the in-fibre fraction is ≤ L^{−9.8+o(1)} → 0. This is correct.

## Required fixes (all local or cosmetic; none fatal)

1. **(Local) l.248 and l.17, the scope of Q and the STATUS wording.**
   - "This prime population" should read "primes p ≡ 1 (8) in (X,2X], maximizing over solutions whose 4x−p is a prime q ∈ (T,2T], T=L^64, with q≡3 (8), (p/q)=−1, P⁻((q−1)/2)>T^.02".
   - The STATUS delta's phrase "forced prime-offset band at log-power 64" should name these conditions explicitly, or cite (6). It should also note that Q's upper bound holds for all prime k in the band (as l.248 says).
2. **(Local) l.7 and l.233, the label.** Also cite the internal reviewed inputs the proof uses:
   - `notes/z80/EXTREME.md` §1 (sparse-set transfer and the w(x) moment);
   - `notes/z79/LOWER_TAIL.md` §§2 and 4.3 (pin-deletion template and BV multiplicity);
   - the two-slot criterion (`notes/z84/SUMPROD_EXPAND.md` §§1–2).

   Also note that ET Prop. 1.4 is applied to kab²+1 with the roles of a and b swapped.
3. **(Cosmetic) l.256.** Say "admitting a solution whose least denominator x satisfies R | x".
4. **(Cosmetic) l.270.** "If both active lengths are smaller" should be "smaller than k".
5. **(Cosmetic) l.326.** "Zero for R_i>2T" is true but weak; the count is already ≤1 for R_i ≥ T. This changes no estimate.
6. **(Cosmetic) §7.3, l.292.** "Each term after averaging … ≤1/h" should be "each j-term"; the full G(h) averages exactly to 0 for h>1.
7. **(Cosmetic) notation.**
   - B is used as the dyad for c (l.300) and also as the exponent b and b′.
   - d is both the reserve count and the atom variable.
   - C is the cutoff here and the moment exponent in EXTREME.
   - c is a variable and also the constant in β₀.

   Rename to avoid misreading.
8. **(Cosmetic) l.248.** The tail statements (15) for Q should explicitly say "relative to π(X;8,1)".

## Residual uncertainty and what was skipped

- **Inherited interfaces, accepted but not re-proved:**
  - ET Prop. 1.4 (statement checked against the PDF).
  - EXTREME §1's second moment and its transfer (proof read once).
  - LOWER_TAIL §4.3's multiplicity bound.
  - Standard BV, BT, PNT, Siegel–Walfisz and the linear/upper-bound fundamental lemmas.
- **The 1+o(1) in the pinned row** rests on the completion and determinant cut as written. I re-derived them at the level of exponents (X^{.001}, X^{.005}, X^{.04}, X^{.09} against X^{.12}), not with fully explicit constants.
- **Not done:**
  - No asymptotic numerical control: at feasible p (around 10⁶), (log p)³ already exceeds √x, so any test would be uninformative.
  - No priority or literature search.
  - No Lean.
  - §§1–6 and §§8–14 of ARTIN.md, and the other z120 notes, were assigned elsewhere.
  - `scripts/z120_artin.py` was not replayed, since it does not test §7.
- **Overall:** I found nothing that should block a HEADLINE promotion of P and Q at the precision stated, once fixes 1–2 are applied. The usual second-review and priority requirements in `AGENTS.md` §3 still apply.
