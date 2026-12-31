# Hostile cross-lab review of z136 LENS (Opus, reviewer C)

Object: `notes/z136/LENS.md` at `9718ff758`. The diff `fe0055107..9718ff758` adds only this note: no scripts, no data.
Reviewer: Claude Opus. The author is Astra (GPT). I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive flaw in Theorem A, in the lower half of B(1), in the upper half
of B(1), or in B(2). Every deduction I traced line by line holds. The fixes concern quantifier placement in §0, wording
of the exception size, one "soluble population" phrase, heavy notation overloading, and two one-line justifications
that are missing. Triage BARRIER-SCOPED and STATUS delta "none" are appropriate. I recommend one FRONTIER §6 pointer
(item 9 below). No CLAIMED proof of ES or of any listed relaxation is involved.

## 1. What I checked and how

### 1.1 §1: exit, link and payment (hand)
* Face identities. X: `4/p−4/(p+R)=R/(pN)`. Y: `4/p−1/(pN)=R/N`. In both, `R/Z=1/a+1/b` with
  `a=(u+v)Z/(uR)`, `b=(u+v)Z/(vR)`; this is integral when `uv|Z`, `gcd(u,v)=1`, `R|u+v` and `gcd(R,Z)=1`. Here
  `gcd(R,N)|p` on X with `R<p`, and `gcd(R,N)=1` on Y. **Replayed numerically:** exact `Fraction` check of the triple
  for p = 409, 2521, 3361 and 10081 (found at R = 7, 15, 3 and 3).
* Link. `(ℓ/R)=(−R/ℓ)` holds by Jacobi reciprocity, since `(R−1)/2` is odd. X has `R≡−p (ℓ)` and Y has
  `−R≡1/p (ℓ)`, so the symbol is `(p/ℓ)=−1` on both faces. Hence `(−ℓ/R)=+1`, and Hensel lifts this to the odd prime
  power. ✓
* Pair to ratio. In a cyclic group `r≡±s`. `B(r/s)` and `B(rs/M)` divide `B(M)B(r)B(s)`. The value `u/v=1` is
  impossible, since it would need `M≡−M` or `1≡−1`. ✓
* Privacy of the marked primes `q>exp(w²)`. A shared mark would force `q|R−R′` or `q|RR′−1`. ✓

### 1.2 §2: five colours give full two-coordinate coverage (hand + computation)
* Mean square of the one-step multiplier. **Enumerated exhaustively** for the cyclic character groups of order g=1008
  and g=1010. The multiplicity square sums are: 5 (generic, i.e. 1/5); 7, 9 and 11 on `3g−12` and `3g−14` pairs
  respectively; 13 on 2 pairs; 17 on 1 pair. This matches the note's "1/5 except O(g) pairs ≤ 11/25, O(1) pairs ≤
  17/25" exactly.
* Exponents. `g²5^(−n₀)`: the threshold is `x₀=2a/log5`. ✓ `g(11/25)^n₀`: `x₀ log(25/11)=1.0202a>a`, so the margin
  is only 2%, but it is positive. ✓ (Using `11/25<1/√5` is equivalent.)
* The L²-to-coverage step uses Cauchy plus "missed mass ≤ deleted mass + TV". The J independent translates then give
  `g²L^(−Jd″)`. Both are sound.
* Deletion union bound: the count of deletion patterns is `L^(c log(e(x+1)/c))`. Here `d₀` is fixed before c, and
  `n−n₀≈(x−x₀)w/2` leaves room for `cw+2J`. ✓
* **Simulation (plausibility only, no deletion or colour constraint):** I ran a DP over exponent pairs in `(ℤ/g)²`.
  At R=103 coverage is 45% / 90% / 100% at n = 8 / 9 / 12, against the need `log₅g² = 5.75`. At R=1009 it is
  17% / 100% at n = 11 / 12, against 8.59. This is consistent with a threshold near `x₀w`.

### 1.3 §3: digit model, negative dependence and transfer (hand, proof-sketch level)
* Marks:
  * `P(q∥N)=1/q` on units mod q².
  * Marks at one q are exclusive across labels.
  * The conditional list consists of i.i.d. draws with weight `1/(q−1)`, conditioned on being distinct.
  * Poisson exponent: `log P = −w(x log(x/τ)−x+τ)`. ✓
* The GRH per-class error in `∑1/q` is `w^C exp(−w²/2)=L^(−w/2+o(1))`, which is ≪ the per-class main term `wL^(−a)`.
  The removed primes of W cost `ω(W)e^(−w²)≤L^(1−w)`, also negligible per class. ✓
* Exclusive → independent comparison. For increasing factors the pointwise identity is `1+∑u_i≤∏(1+u_i)`, and the
  decreasing case is analogous. Marginals are preserved, so `𝔼∏≤∏𝔼` holds and `𝔼binom(T,j)≤μ^j/j!`. ✓
* Bonferroni with real `v∈(0,1)`. This is valid (it follows by binomial thinning, `T′~Bin(T,v)`, plus integer
  Bonferroni), and the excess is `≤v^(h+1)binom(T,h+1)`. The note asserts this **without justification**; see fix 6.
* Möbius truncation majorant `(1+3^m)binom(|S|,m)`. Verified: `binom(s,i)≤binom(s,m)binom(m,i)` for `i≤m≤s`, and
  `|f̂(A)|≤2^|A|`. The model expectation is `(eτ/C·3)^m`-type, and C large absorbs `J^h=exp(O(wh))`. ✓
* Transfer:
  * The terms are classes mod `W∏q²`.
  * `log(#terms·#classes)=O(m L^τ)=O(wL^(τ+β′))=o(L)`.
  * The GRH error relative to the progression is `P^(−η+o(1))≪exp(−L^β′)`.
  * Markov: `P(T<μ/4)≤2exp(−L^β′)/(1−v)^(μ/4)≈2exp(−3L^β′/4)`. ✓
* Pins. The primes of W lie outside the band, and a pin cannot fix marks: the marks depend only on p mod q² for
  band q∤W. ✓

### 1.4 §4: constants and the label supply (computed)
* `h=4/log5=2.48534`, `1−h/e=0.085695` (>.085 ✓) and `1−D₁(h)=0.222663` (>.222 ✓).
* The equivalence `1−D_(1−β)(h)>β ⟺ h<e(1−β)` was checked algebraically and numerically at
  β = .05, .08, .0857, .086 and .09. ✓
* `α=√5 log5/2=1.799406` and `α−1−D₁(√5)=0.2360680=√5−2` exactly. This is the maximiser of `a−1−D₁(2a/log5)`.
* **Independent consistency with STEEP:** the zero crossings of `a−1−D₁(2a/log5)` are `a=1.03867` and `2.68740`.
  The STEEP review records the true positive window of its k=2 Hölder bound as `[1.039,2.687]`. Algebraically,
  `min_u[5^u−2+a(1−2u)] = x−2+a−x log x` with `x=2a/log5`, which is identical to LENS's lower exponent. So the LENS
  lower bound shows that **STEEP's pair envelope is sharp at every polylog scale a**, not just at α. This is a good
  cross-check of both notes and is worth stating (fix 8).
* For A, `Q=L²w⁸` is the minimal scale at which the pointwise GRH count mod 4ℓ holds. For B, the mean-square over
  classes mod 4ℓ gives `O(ℓ²log⁶Q/Q)=O(L^.2+o(1))=o(ℓ)` exceptional classes. ✓

### 1.5 §§5–7: upper counts (hand)
* Columns:
  * Pure: 5 for pairs, 7 for tests.
  * Mixed: 8. This is correct, because r and s are disjoint, so no column has the form `±e₁±e₂(±e₃)`.
  * Free-first placement of t makes "mixed prime >Y" exactly the overdrafts of (5). M and V copies count as free,
    which agrees with (5)'s definition.
* X translation by z (from `p≡4N (R)`) and the appended 1 on Y. In X, k is the affine dimension of the long columns
  together with `−z`. ✓
* (9): monomial elimination with bounded exponents in a cyclic group, with ≤4 root choices and ≤2j t-choices. ✓
* Short relation: R divides a nonzero integer of height `L^(O_b(j))`, giving `O_b(j)` prime powers per dyad. ✓
* (11): sieve on H.
  * The two classes are distinct, the dimension is ≤2, the level is `P^.01`, and the progression length is `≥P^.05`
    (largest of ≤15 slots).
  * Mertens: `L^(−2+θc_H)` with `c_H=.1+.9λ`, since `log log P^.0001 − log log Y≈.9w`.
  * Shiu dyadic integral for mixed slots: `L^(.1θ(1−λ))·L^(θλ)/(θλ)`. ✓
  * Overlap handling: weight 1 at primes already present in other slots, so `θ^ω(N)` is not undercounted. ✓
* (13): ≥`3^ω` ordered three-slot factorisations, with θ=v/3≤1. ✓
* Hölder: `A_R≤(W_R L^loss)^u(1_{ℓ|N}v^ω(N))^(1−u)` with `θ^u v^(1−u)=1`, giving (14). ✓
* Geometry: every line through 3 pure points is an axis. In 3D, two pure points lie in a coordinate plane. Four pure
  points include 0 or an opposite pair, so they span a coordinate plane. In X, `−z` lies in the span in every case.
  Rank 0 means a single column, which omits a coordinate. All ✓.
* Table (computed):
  * Constants: `C₀≤7+8(.109)=7.872≤7.88`; `7.88^(1/3)=1.989950`; `3.88^(1/2)=1.969772`; `C=1.88`.
  * Loss: `8δlog100+.003=0.006684<.0067`.
  * Exponents: k=3 gives `−0.00337`, k=2 (m≤3) and k=1 (m≥2) give `−0.0235`, and the u=1 rows give `−0.113`.
  * Pairs: `√5−2`, `√3−2`, 0 and −1.
  * `v=C^u≤3` and `θ≤1` throughout. ✓
  * The k=3 margin is thin, and I computed the slack: δ must stay below ≈1.9·10⁻⁴ at λ=.01. The note's
    δ=10⁻⁴ is inside it.
* B(2) corollaries:
  * Third root: (4) with j=2, V=M and the minus sign, since `t²≠−M`.
  * Separate −1 ratio: j=1, V=1.
  * Injectivity of divisors up to sign: `B(d₁/d₂)=lcm/gcd` divides `Z/(B(r)B(s))`, which contradicts (5).
  * "r, s each use ≫w large primes": t=r, j=2.
  * All ✓.
* Dependence on STEEP §1 item 2. STEEP's window `L^1.03<R<L^2.7` holds for **all** `B(M)≤L^b`, including r=s (which
  it excludes) and rational roots at all heights (§§3–6 incl. tail). It holds on every linked prime power, for a
  proportion 1−o(1) of the same population. LENS uses exactly this. ✓

### 1.6 Falsifier sanity
* The number of solutions implied is `≫L^.236` distinct solutions per face (distinct N). This is far below the
  Elsholtz–Tao average `≍log³p`, so there is no tension.
* The odd-square obstruction (F1) is respected via `(p/ℓ)=−1`.
* Nothing is claimed for composites.

## 2. What I did not check
* STEEP §§1–6 itself. I rely on its accepted Opus review (`7773a5805`) and its own scope.
* Shiu, Selberg and GRH-error bookkeeping: hypothesis and order-of-magnitude level only.
* The X-face p-letter treatment inside (11) is checked by analogy with STEEP §3, not line by line.
* The §3 transfer is checked at proof-sketch level. All inequalities used were verified, but uniformity constants
  were not tracked.
* No Lean. No literature or priority check. There is no census, and none is meaningful.
* The lane commits no scripts or data, so nothing was replayable beyond my own scratch checks listed above. Those used
  mktemp dirs and ran in under 45 s each.

## 3. Required fixes, by location
1. **§0 Result, sentence 2 ("At every paired label…").** Carry the quantifier "for a proportion 1−o(1) of STEEP's
   population" explicitly. Define the terms there:
   * "short" means `B(V)≤L^b` and `j≤L^.001`;
   * "large" means `q>exp(L^.1)`, `q≠p`;
   * "≫log L" means `≥10⁻⁴ log L`.

   As written, the sentence reads as unconditional at every paired label.
2. **§0 Result, sentence 3, and Theorem A.** Replace "stretched-exponentially small relative exceptions" with
   "relative exceptions `≤exp(−(log P)^β)`, β<1−h/e≈0.0857". This is super-polylogarithmically small but larger than
   any `P^(−ε)`, so a reader must not read it as a power saving.
3. **Theorem B(1), last sentence.** Change "in particular this is a population of soluble primes" to "by the lower
   half, a proportion 1−o(1) of it is soluble". The population itself is not proved soluble.
4. **Scope.** Define "hard primes" (presumably STEEP's population), and state that B(2) needs `B(M),B(V)≤L^b` while
   only r, s and t are of unbounded height.
5. **Notation.** The overloading is severe enough to slow a referee:
   * `h`: 4/log5 in §1, the Bonferroni order in §3, and the number of long mixed slots in §5;
   * `λ`: Poisson mean in §3 and the weight .01 in §6;
   * `Y`: the face and `exp(L^.1)`;
   * `D`: `D_τ` and the lcm;
   * `u,v`: ratio terms in §1, the Hölder exponent in §7, and the Bonferroni v and (13)'s v;
   * `C`: three roles;
   * `U`: interval length and slot integers.

   Rename at least h, λ, Y and D.
6. **§3, Bonferroni.** Add one line explaining why the even truncation at real v∈(0,1) is an upper bound with excess
   `≤v^(h+1)binom(T,h+1)` (thinning to `Bin(T,v)`). The terms `binom(T,j)v^j` are not monotone, so the standard
   alternating-series argument does not apply directly.
7. **Label line.** Say what the "external Lean verification" covers (this phrase is copied from STEEP). List the two
   internal lemmas proved inline: negative dependence of exclusive marks, and the Möbius-truncation majorant. Change
   Review to "none, cross-review owed" until the reviews are recorded.
8. **§4 or §8 (optional but valuable).** State the per-scale identity: the lower exponent `a−1−D₁(2a/log5)` equals
   STEEP's Hölder envelope `min_u[5^u−2+a(1−2u)]`, with zeros at `a=1.0387` and `2.6874`. LENS therefore shows that
   STEEP's window is both sharp and populated.
9. **Export (orchestrator).** Merge a pointer into the existing STEEP FRONTIER §6 line saying that STEEP's window is
   populated at `L^(√5−2+o(1))` labels and that a third relation forces overdraft (LENS). This is the same root cause,
   so it needs no new line and no STATUS change.

## 4. Triage
BARRIER-SCOPED, as proposed. The PROVED (rel. GRH + STEEP) label is acceptable once fixes 1–4 and 7 are applied; they
are wording and scope fixes only. No refutation or downgrade of any master-file item is implied.
