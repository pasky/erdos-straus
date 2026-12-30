# Hostile cross-lab review E — BACKBANK §§9–12 (and their §0 block) at `642ebe5f0`

Reviewer: Claude Opus (side agent z133-rbackbanke). Author lab: Astra (GPT). Object: `git show 642ebe5f0:notes/z133/BACKBANK.md`,
diff `aff767eaa..642ebe5f0` (it touches only the lane note: the new §0 Result/Label block, the Triage line and §§9–12; no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form, scope and clarity. I found no mathematical gap in §§9–12. I agree with
triage NULL ("exhibited bridge") and STATUS delta none. No CLAIMED proof of ES; nothing in these sections bears on ES as stated.

## 1. Coverage

Read line by line: the §0 block for §§9–12 and §§9, 10, 11, 12 in full.

Interfaces cross-read at the pinned texts:
* HOP §§1–2 at `8b49e6278`: the lift form (1), the Type II small-gcd transfer with v=1, the roughness of a,b (`>U^γ>L³`), the
  size of k, and the opening guard.
* DIRECT §§1–2 at `fd1fde549`: the odd-subset transform, the lift algebra and the prime-fibre lemma.
* KIT §1 at `642ebe5f0`: the bank parameters `n=⌈exp(w_KIT^1.2)⌉`, `q∈(32X/P,64X/P]`, `4g|b_i` and `P=X^o(1)`.
* CHARGE §3: the hypotheses of the lock.

**Not checked:**
* §§1–8 (not in the diff).
* The proof of KIT §1's bank existence, the CUT machinery behind it, and HOP §2's supply/rank proof.
* The CHARGE §3 proof itself.
* The KIT §7.2 uniform Hecke explicit-formula input. I took it as stated; I checked only that the parameters plugged in here
  are admissible.
* Linear-sieve constants beyond the qualitative facts f(10)>0 and F(10)<∞.
* Any effective onset.

## 2. Line-by-line findings

### §9 setup and Theorem
* Bank hypotheses vs KIT §1. With BACKBANK's `w=log t` and KIT's `w_KIT=log(1000t)≥w`, KIT's n satisfies `n≥exp(w^1.15)` and
  `n=exp(o(t))`. Also `X^.9<q<64X` follows from `P=X^o(1)`. ✓
* The §9 list omits `4g|b` (KIT has it). This is harmless, because `g|H` already makes `4H²b²/g=4H(H/g)b²` integral and `≡0 mod 4`.
  The note should say "as in KIT §1, including 4g|b" or record that `g|H` suffices (fix F2).
* Sizes in §11. Here `m₁=⌈4(C+3000)t/w⌉`, `U=t^10000` and `d=⌈t³⌉`.
  * `c∈(U^{m₁},(2U)^{m₁}]`, i.e. `(L^{40000(C+3000)}, L^{(40000+o(1))(C+3000)}]`. This is inside the stated
    `(L^3000, L^{50000(C+3000)}]`, though the stated lower bound is very loose.
  * The count per class is `d^{m₁}/(2φ(k)) ≥ L^{11C+36000}/2 ≫ L^3000/t`.
  * The number of draws is `m₁d ≤ 2t^7`.

  I replayed this arithmetic for C ∈ {1, 10, 1000} and t ∈ {1e6, 1e12, 1e30}. ✓
* "Polylogarithmic" c has an exponent of about 1.2·10⁸ already at C=1. That is legitimate, but worth stating (fix F4).

### §9 Application (HOP → c → KIT b)
* The HOP lift is Type II with `G=x/d₀` and `u=d₀c`. Using `4x≡p mod k` we get `k|p+4Gu²` ⟺ `k|1+d₀c²`. The gcd is
  `(d₀c,d₀)=d₀` for **every** c, so the credit is x and the debt is c.
  * Any c in the reduced root class mod k works.
  * HOP's "class mod M coprime to kv" clause is not needed.
  * `x=P_HOP·H_old` (HOP (2)). ✓
* KIT link. m is an odd-subset product, so `m≡−1 mod 4g` (since `P^{|S|}≡P mod 4g`), `m|b²+4pg`, `c|H` and `g|H`.
  * `k′=(p+4H²b²/g)/m` is an integer, `≡3 mod 4` and direct.
  * `mx′=H(p+Hb²/g)` and `(m,H)=1`, so `x′=HI`. Any prime of `(b,I)` would divide p, so `(b,I)=1`.
  * The exact credit is H and the debt is b.
  * CHARGE §3 applies with `R=H²b²/g`, `U=(H/g)b`, `D=H/g`, `W=b>1`, g squarefree, `g|x′`. Its inequalities (2) are subpower
    because `log m=O(n·t)=o(L)`. ✓
* The chain `(1,H_old)→(x,c)→(H,b)` holds with `H_old>c>b` and `c>L^3000>2X=2L^1000`. ✓

  The note's disclaimers are accurate and necessary:
  * the k-level minimum may be far below c;
  * the opening minimum is only `>p^{1/4−ε}`;
  * b is still a debt.
* The claim "only Dirichlet GRH at HOP's receiver" holds. HOP's a,b have all prime factors `>U_HOP^γ>L³≫t^100`, and
  `k=ab≤4U_HOP²` is polylogarithmic. For v≠1, the primes of `v|P_HOP` lie in `(L⁸,2L⁸]`, so kv stays rough. ✓

### §10 Pools without near characters
* (12) from (11). By Markov, `|χ(q)−ε|²=2(1−εReχ(q))` gives a per-prime failure probability `≤2t^−400`. The union over
  `h=t^12` costs `o(1)`, and sampling without replacement keeps the marginals uniform. The reduction "fixed sample ⇒ o(1) over
  D" is the standard averaging argument (P(near) ≤ (1+o(1))·max over samples). ✓
* High order (fibre argument).
  * `F≥2^{h−1}/d` with `log d=O(t^8)`. The even-subset product is within `h t^−300=t^−288=o(1/J₀)` of 1, so the y-component is
    confined to an arc. That gives `O(U/J₀)` residues, hence `≫F²J₀/U` off-diagonal collisions.
  * Each difference has log size `O(t^13)`, which bounds its number of prime divisors in the dyad.
  * The bad-y probability is `O(t^13 logU·logt/J₀)` per coordinate. Over N coordinates that is `O(t^{20+o(1)}/t^100)`.
  * Independence of the frozen coordinates is used correctly, with distinctness on the 1−o(1) event. ✓
* Low order, unsifted.
  * Enlarging to local-character tuples is valid because F_ε≥0 on every character, including on repeated coordinates.
  * The factorisation `∏(1+O(t^−4000))−1=O(Nt^−4000)` holds, and the constant term `2^−h(1+J₀²)^N=o(1)` because
    `h=t^12≫t^7 logt`.
  * The Kummer step: the radicand has a prime `q>a` with exponent ±1, unramified in ℚ(ζ_a), so the character has exact order a.
    The degree-one primes over y≡1 (a) enumerate exactly the φ(a) characters of exact order a, by the σ_j-conjugation identity.
  * Error per order `√U a⁶t^{30}`. Summed over a≤J₀ and normalised this gives `U^{−1/2}t^{740}≤t^{−4260}`. ✓ (Conditional on the
    KIT §7.2 input.)
* Low order, sifted.
  * On distinct y∈(S), `y−1=2·(J₀-rough odd)`, so the only local orders ≤J₀ are 1 and 2. ✓
  * Restricting a nonnegative weight from all primes to (S) costs `(π/|S|)^j≍(C₀logt)^j`. ✓
  * `(B_e/y)` is a nonprincipal Kronecker character in y with conductor of log size `O(t^13)` (the kernel of B_e is squarefree
    and >1). Dirichlet GRH and reciprocity suffice. ✓
* The displayed final bound merges the two laws: J₀² is the unsifted per-coordinate count, and the `(C₀ log t)^j` factor applies
  only to the sifted law. It is correct but reads as one law (fix F5).
* The pool claim (sifted size ≍ U/(logU·logt), and the weighted pool ≍ pool for nonprincipal θ with rough k).
  * Twists of θ by characters mod 4d stay nonprincipal because (k,4d)=1.
  * Level `t^1000` and sifting range `t^100` give s=10.
  * The error is `t^1000·√U·(Ct)³ ≪ U^{1−}`. ✓

### §11 Paying for the progression
* Block second moment: `E|avg|²≤1/d+|μ|²`. Then:
  * `(2/t)^{m₁}=L^{−4(C+3000)(1−o(1))}` beats `φ(k)≤L^C`;
  * unsifted `|μ_χ|≪t^{−5000+O(1)}` by GRH, valid for modulus k≫U. ✓
* Sifted.
  * `|μ_χ|≤1−δ` follows from the §10 lower bound with the phase chosen.
  * Count of large means (Gram/Bessel). The vectors are characters restricted to dyad primes, with norm ≤1 and pairwise inner
    products O(t^−4000) (GRH for χ·χ̄′). So `Σ|⟨1_S,χ_i⟩|²≤ρ(1+O(mt^{−4000}))`, while each term is `>ρ²/t²`. Rearranged,
    `m(ρ/t²−O(ρt^{−4000}))≤1`, so `m≪t²/ρ≪t²logt`. This is **not circular**. ✓
  * The contribution `t²logt·(1−δ/2)^{m₁}=o(1)`. ✓
* Principal term: `≥1−O_C(t/d)` is right because R is squarefree. The primes of k in the dyad, at most O_C(t/w) in total, are
  shared across all blocks, so the loss is **not** m₁ times that. It would help to say so in one clause (fix F6).
* Bank coverage mod R.
  * The odd-subset transform identity and `|(1±z)/2|≤exp(−(1∓Rez)/4)` hold; I toy-checked both.
  * `log R=O_C(t^4)` (the note's `O(t^5)` is conservative) against `n t^{−1000}/4`.
  * **Asymptotically fine, numerically absurd.** This needs `(log t)^{.15}>1004` with the lower bound `n≥exp(w^1.15)`, i.e.
    log log log p ≳ 10^20. With KIT's actual `n≥exp((log 1000t)^1.2)` it is still about 10^15. §§9–12 never say
    "numerically vacuous", although §1 does (fix F4).
* Every unit mod R is hit, and therefore every unit mod every divisor c of R. ✓ The distinctness of the c's follows from unique
  factorisation. ✓

### §12 Scope
This section is accurate. Deleting DIRECT's exceptional set `exp(−w^1.035)` per class cannot survive a modulus `k=L^{Θ(1)}`.

I also checked why the many-block design is needed. A single prime receiver in a class mod k≫J₀ would lose φ(k) in the fibre
count, because (12) cannot be made finer than n^{−O(1)}. The construction therefore genuinely needs the pool, and the novelty
claim relative to DIRECT stands (internal priority only).

### Label and scope
The §0 label is accurate on the analytic inputs:
* the general k needs Dedekind ERH and the KIT §7.2 Hecke input, through §10 unsifted;
* rough k needs only Dirichlet GRH and the linear sieves;
* the reliance on the bank is flagged.

However, "CONDITIONAL on … the actual KIT §1 bank" reads like a citation of an established object. KIT §1 is a **dichotomy**:
banks *or* diffuse. §9's sentence "This is the banks hypothesis" is the correct scoping, and it should be in §0 (fix F1).

## 3. Required fixes (all minor; none changes a statement's truth)

| # | Location | Fix |
|---|---|---|
| F1 | §0, §§9–12 block | Add an explicit **Scope** line:<br>• it assumes KIT §1's *banks* alternative at p (not established; the diffuse alternative may hold instead), so this is the banks branch only;<br>• neither HOP lift is minimal; c is not paid to one; b remains a KIT debt;<br>• no ES conclusion;<br>• numerically vacuous.<br>Also state that bank existence within that branch rests on KIT's own CUT-proof inputs (Dirichlet GRH), not on Hughes. |
| F2 | §9 hypothesis list | Add `4g|b` "as in KIT §1", or note that `g|H` suffices for integrality and the residue mod 4. |
| F3 | §9 Application | Notation collides with the imported HOP symbols: a (class, vs HOP a=t−P, vs §5.2 order a), t (log L, vs HOP's integer t), U and C (BACKBANK vs HOP), N (§10 draws, vs §1 N). Rename locally, e.g. HOP's `U_HOP, C_HOP`, and the class `a₀ mod k`. |
| F4 | §9 Theorem, or §0 | Say "numerically vacuous": the covering step needs `(log t)^{.15}>1004` (log log log p ≳ 10^20 at the stated n-bound; about 10^15 with KIT's n). Note that the c-exponent is about 4·10⁴(C+3000), and that the lower bound L^3000 is far from the true `L^{40000(C+3000)}`. |
| F5 | §10 final display | State which term belongs to which law: J₀² is unsifted with no sieve factor; the sifted law has one character per coordinate and the `(C₀log t)^j` factor. |
| F6 | §11 principal product | Add "since R is squarefree, at most O_C(t) primes of k occur among **all** blocks", which justifies `1−O_C(t/d)` without an m₁ factor. Optionally change `log R=O_C(t^5)` to `O_C(t^4)`. |
| F7 | §0 Review line | Cite this review once integrated. The sibling links HOP.md and DIRECT.md do not resolve in the tree at `642ebe5f0` (they are on side branches `8b49e6278` and `fd1fde549`, not ancestors). The pins are adequate, but the links must resolve on integration. |

## 4. Replays (scratch via `mktemp -d`, `ulimit -v 2000000`, single process, under 60 s each, sympy via uv)
* **KIT-link lift algebra.** 60 primes p≈10⁹ in the 840-classes, g∈{1,2}, random b with 4g|b, and every divisor m>1 of
  b²+4pg with m≡−1 mod 4g. Checked: m|p+4H²b²/g, k′≡3 mod 4, x′=HI, mI=p+(H/g)b², (b,I)=1, and the Type II lift (G=g,
  u=(H/g)b) has exact credit H and debt b. **2449 cases, no failures.** Minimality (CHARGE) was not tested.
* **HOP-type lift.** Random k≡3 mod 4, d₀|x with d₀<50 coprime to k, c a lifted root of c²≡−1/d₀ mod k. Checked: G=x/d₀,
  u=d₀c is a valid Type II lift with credit x and debt c. **2496 cases, no failures.**
* **Odd-subset transform identity** checked for all 29 nonprincipal characters of (ℤ/31)^× with 8 primes, and the inequality
  `|(1+z)/2|≤exp(−(1−Re z)/4)` at 10⁴ random points. ✓
* **Parameter arithmetic of §11** (exponent bounds, draw count, count per class) and the vacuity thresholds of F4.

Not replayed: anything analytic (the GRH/Hecke estimates, sieve bounds, the fibre counts at scale). No meaningful toy exists
at these parameter sizes.

## 5. Challenges considered and dismissed
* **Is the Gram argument circular in m?** No; see §11 above.
* **Do repeated coordinates break the tuple enlargement?** No; F_ε≥0 on every character.
* **Can a quadratic obstruction block −1 mod c?** Under the sifted law the only low-order local characters are quadratic. Their
  bank averages are Legendre symbols `(q/y)` with y free, and they are controlled by (13) via Kronecker characters of conductor
  `≍∏q`. The KIT condition `(−pg/q)=1` constrains q, not `(q/y)`.
* **Is a single prime receiver enough?** No; see §12 above.
* **Is the HOP debt class compatible with HOP's gcd requirement for every c?** Yes: the gcd is `(d₀c,d₀)=d₀` identically.

**Triage:** NULL (exhibited bridge), as proposed. **STATUS delta:** none.
