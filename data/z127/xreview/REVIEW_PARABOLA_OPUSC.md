# REVIEW_PARABOLA_OPUSC — independent hostile review of `notes/z127/PARABOLA.md` at `b258956fb`

Reviewer: Claude Opus 5.5 (side agent z127-rparabolac), cross-lab review of Astra-authored work.
Object: `git show b258956fb:notes/z127/PARABOLA.md`. `git diff 446540a69..b258956fb` touches only this note: the lane has
**no scripts or data**, so every claim is by hand.
Emphasis as requested: §§4–6, i.e. simultaneous avoidance of all small anchors, slopes included, sparsity, and scope.

**Verdict: ACCEPT-WITH-FIXES.** Triage: **BARRIER-SCOPED**, one FRONTIER §6 line merged with the large-least-nonresidue
root cause (SEED §6, WILD3). The §1 two-division rule is a METHOD tool. STATUS delta: **none**, as the note proposes.
I found no CLAIMED proof or disproof of ES and no major flaw. The note makes no such claim and is correctly scoped there.

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| all identities (3), `4kH²+s²=ND`, `qH+As=VN`, `p=4kxj−Nt/s`, `4kx²+1=h(4kjx−p)`, `4kV(VQ+Uc)=DQ−Ut`, det of `(V,U)→(H,t)` = p | sympy, symbolic | all true |
| §5 identities `q²D=4kNV²−8kAsV+s²`, `A²t=(xj−Ac)s−qVj`, `(xj−Ac)(VQ+Uc)=Vj(xQ−c)+Acxt` | sympy | all true |
| §6 `disc R₀ ≠ 0` | sympy: `disc_v R₀ = −16 k q⁶ s⁶ N²` | nonzero, so R₀ is squarefree in v. This agrees with the note's two partial facts (quadratic disc `−16kq²s²`, value `s²q²/N` at the linear root) |
| §1 two-division rule (5), "necessary and sufficient", unique frame | brute force against direct enumeration of all positive frames: primes `p≡1 (4)` < 700, `q∈{1,3,5,7}`, `A≤3`, `(q,A)=1`, `k≤15`, `V≤9`, `U≤39`, reduced | 2,239,050 (p,q,A,k,U,V) tests, 139 with a payment, **0 mismatches** (rule output = brute frame set). No payment with `(k/p)=+1` was seen |
| §3 first branch (6)⇒(7) | construct, then check all of (1)–(3), `4kAV−qU=1`, `c>0`, `y`, the ES identity: `p<20000`, `(q,A)∈{(3,1),(1,1),(5,2),(3,2)}`, prime `q<k<60`, `h≤200` | 424 constructions, 0 failures |
| §5 per-payment facts: `j>0`, `s|qN`, `(U,s)=1`, `U j≡At (s)`, `N t/s∈ℤ`, single class `p≡4kxj₀−Nt/s mod M`, both divisibilities (9), `xj>Ac`, `xQ>c`, (8) lower bound on U, `(U−V)Q≤(4kV+U)c` | enumeration of all payments: `p<3000`, `q≤9` odd, `A≤4`, `k≤24`, `V≤11`, all U in (8) | 1,084 payments, 0 failures |
| §6 root bound `ρ(ℓ^e)≤3ℓ^(e−⌈e/3⌉)` for primitive cubics | random test, biased to repeated roots, `ℓ≤7`, `e≤6` | 2,933 tests, 0 violations. I also checked the Lagrange proof by hand |
| §§4.1–4.2 planting, §5 large-k count, §6 averaging, (10), (11), final exponent | by hand, line by line (§2 below) | correct, with the fixes listed in §4 |
| ★ from the w digit | by hand: `4·1·((p+1)/w)·((w+1)/4)−1−(p+1)/w = p` | a (★) triple, hence **Type II**. It does not conflict with the Type I exclusion |

Scratch lived in `mktemp -d` (`/tmp/parab_y8OB`). The scripts ran under `ulimit -v 2000000` with timeouts ≤ 600 s and one process
each. The longest ran about 2 minutes, which exceeds the 90 s preference, but its footprint was tiny.

**Not checked:**
* The framework claims of §2: depth-three prefix, TILT/MIN realization, the z₀ "exact three" join, and "unrestricted odd
  minimum is one" from ★, beyond the fact that ★ is Type II. I take these rel. CROSS/TILT/MIN/SEAM, as the note's label does.
* The upstream analytic inputs: clean scales (STEER §4), SEED Theorem D, SEED §5's no-reuse theorem and threshold. I only
  checked that their **hypotheses are met**.
* §3's limiting-distribution density paragraph, beyond the reciprocity signs.
* §1's quadratic-character derivation for even k, beyond brute-force consistency.

## 2. Line-by-line on §§4–6

**§4.1, the planting.**
* Signs. `h≡3 (4)` and `(−h/k₀)=−1` give `(−k₀/h)=−(−h/k₀)=1`, so the root `4k₀l₀²≡−1 (h)` exists. Also
  `(p/k₀)=(−h/k₀)=−1`, so k₀ is a nonresidue. With `p≡1 (8)` and square digits through b, the least nonresidue lies in
  `(b,2b]`.
* The device `h≡3 mod 2^r`, `2^r>N₀` together with `h≢3 (k₀)` forces `h>N₀` with Linnik size `b^O(1)`. It is a correct
  small trick.
* The two l-sets are disjoint: `3l≡−1` and `l≡1 mod N₀` would force `N₀|4`. Both are coprime classes, since `3∤N₀` for
  prime k₀ > 3.
* Siegel–Walfisz applies at modulus `N₀h ≤ b^(C+1) = (log E)^((C+1)/(2δ))`. That is a fixed power, but the power depends on
  δ, so the ineffective constants depend on δ (fix F7).
* `log L ≤ θ(b) + (m+1) log 2E + O(log b) = (2+o(1))b`, as stated.

**§4.2, the outputs.**
* (6) holds for `k=k₀`, `x=l₀∏_I l_i`. The l_i are distinct and coprime to 4k₀h, and each divides `ph+1` by its digit.
  Also `3x≡−1 (N₀)` and `4k₀x²≡−1 (h)`.
* `x≤L≤X^.001` gives `x<y`. Distinct x give distinct traces k(x+y)², so there are `2^m=exp(c(log p)^(1−2δ))` of them.
* **Consistency with the exclusion:** these payments have `V=(3x+1)/N₀ ≥ 3E/N₀ ≫ E/b > Y`. So they lie strictly outside
  the excluded slope range, with a gap from `exp(b^δ)` up to `exp(b^(2δ))/b`.
* Side claim: U is odd because `(U,4kA)=1`, and `t<2Q`, so U is the least odd integer above `4VB/Q`. Correct.
* SEED §5's hypotheses hold: `r=3`, `h₀=79>72`, `79≡3 (4)`, `R≡473=2·79·3−1 mod 948`, `4|79p+9`, and
  `K≍p/b ≫ ((R+1)3)⁴/79`.
* SEED Theorem D needs L to be 8 times an odd squarefree, a class `≡1 (4)`, all odd primes ≤ B present, and
  `L≤X^.001`. All hold. The kernel exceeds b by the sign. The relative cost is `b^(−1/2+ε)` per class, and
  `X^.998 ≪ X^.999/log X`.

**§5, the large slopes and the large k.**
* "k > b at any payment" follows from `(k/p)=−1` (§1) and the square prefix. So `A≤W` (since `B≥k>W`) and `q≤AW` in
  every ordering. When Q is small, `j=AQ−cq>0` gives `q<AW`. Swapping off-diagonals would put k into an entry `≤W<b`,
  which is impossible. So "every ordering" is genuinely covered.
* (8) is right. `s|qN` follows from `s|VN` and `s|sN`, hence `s|N·gcd(s,V)`, and `gcd(s,V)|q`.
* Single class mod M: x, U and H are fixed by (q,A,k,V,s), and `j` is fixed mod s by `Uj≡At` with `(U,s)=1`. Hence
  `p≡4kxj₀−Nt/s mod 4kxs=M`. Verified numerically, 0 failures.
* For `X^.2<k≤X^.8`, there are `X^o(1)` tuples per k and the cost is `1+X/M`. Since `1/M ≪ W/k²`, the total is
  `X^(.8+o(1))`. (The text says "For `k≤X^.8`"; this should read `X^.2<k≤X^.8`, fix F4.)
* For `k>X^.8`, tuples (q,A,c,Q,V, the smaller of s and x, t) determine k and hence p. `c≪X/K`. `Q≪Wc` needs `U−V≫U`,
  which holds because `k≫W` (unstated, F6). `min(s,x)≤√H ≪ X^o(1)√K`. Each of the two quantities in (9) is a nonzero
  integer `≤X^O(1)`. Total `X^(2+o(1))K^(−3/2) ≤ X^(.8+o(1))`, negligible against `X^.999/log X`.

**§6, the small k and the averaging. This is the critical step.**
* Inequality (10). Brun–Titchmarsh at `lcm(L,M)≤X^.411` gives `#compat/#acc · φ(g)/φ(M)` with `g=(L,M)` squarefree away
  from 8.
  * Small odd primes contribute `φ(ℓ)·2/(ℓ−1)=2`.
  * Planted primes contribute `≤ℓ`.
  * Primes of M outside L contribute their full `1/φ`.
  * Together this gives `≪2^ω(g) gcd(M,L_*)/φ(M) ≤ τ(M)² gcd(M,L_*)/M`. Correct.
* **The averaging is legitimate.** The class mod M depends only on the deterministic data (q,A,k,V,s,t), never on the
  schedule. So the expectation over schedules may be taken class by class. h is a deterministic function of k₀. The table
  primes are independent with disjoint ranges.
* Expected gcd factor per table prime: `≤1+ω(M)·max ℓ/#set ≪ 1+ω(M)log b`.
* **Sparsity of the l_i.** The sample is m+1 primes out of `≥E/b^(C′)`. So `P(T⊂sel)≤(b^(C″)/E)^|T|`, expanding over
  subsets of the band primes of M. There are at most `log M/log E ≤ (log 4k+b^δ+O(log b))/b^(2δ)` of them.
  `(1+2b^(C″))^(that) = exp(O(b^(−δ)log b))·k^(o(1))`. Correct, including at `k≈b`.
* With `ω(M)≪log k+b^δ`, the gcd factor is `≪b^(4δ+ε)k^ε`. Correct.
* Bound (11).
  * Fixing s before V is legitimate: s ranges over divisors of qN, which does not depend on V.
  * `τ(M)²τ(D) ≤ τ(4k)²τ(qH·q²D)³ ≤ k^ε τ(R(V))³`.
  * `|R(V)| ≤ 400k⁷(2Z)³ ≤ Z^16` for `Z≥k` large.
  * The block lemma is correct. There are at most 32 prime factors above `√Z`; they are primes but may exceed Z, and
    each has τ=2. Greedy grouping of the rest gives at most 33 blocks.
  * For the dyadic mean, the `+1` term is dominated because `ρ(d)≤d`.
  * Good primes give `ρ(ℓ^e)≤3`, including when ℓ divides the leading coefficient.
  * Bad primes give factors `1+O(ℓ^(−1/3))`. The product over primes dividing the polynomial discriminant is
    `exp(O((log k)^(2/3))) ≪ k^ε`.
  * For `V≤k`, the divisor bound gives `k^ε log k`, which is absorbed by `log k ≪ k^ε`, not by `(log Y)^C`. This is true
    but implicit (F5).
* The final sum is `W³ · b^(4δ+ε) · b^(Cδ) · b^(−1+ε) = b^(−1/4+(4+C)δ+2ε)` with `W³≍b^(3/4)`. Correct.
* A Markov step then picks one schedule, and the §4.2 and §5 exclusions hold deterministically per schedule. The theorem
  follows, with `Y=exp(b^δ) ≥ exp((log p)^(δ/2))` and `W ≥ (log p)^(1/4)`.

**Challenges I tried that did not break it:**
* **Planted digit coinciding with the multiplier** (`k=k₀` or `k=w`). In that case the compatibility at the planted prime
  may be automatic. But (10) already charges the full gcd, and the probability of the coincidence is `≍log b/b`. Safe.
* **Could another anchor see a planted payment at small V?** For any anchor (q,A), the slope of a Type I datum (k,x) is
  forced to be `U/V=(4kAx−q)/(qx+A)` reduced. Its gcd divides N (indeed `4kA(qx+A)−q(4kAx−q)=N`). So
  `V≥(qx+A)/N ≥ E/b^(O(1)) > Y` for all small anchors at `k=k₀`. There is no internal contradiction with the counting.
* **Is the exclusion trivial?** It is not simply "no Type I with small x", because membership in a given fan needs a
  frame congruence. But it does imply that no Type I solution has `x≤Y` and `4k+1 | x+1`: these always sit in the
  `(q,A)=(1,1)` fan at `s=1`. The exclusion is in the spirit of the known mechanism that a large least nonresidue
  suppresses small Type I parameters: SEED §6 growing prefix, WILD3. What is new is the superpolylog slope range, the
  simultaneous anchors and the coexisting many-trace payment on the same fan. No priority claim is made, appropriately.

## 3. Form, labels, scope

* **Size of δ and κ (substantive for reading).** As written, (11)'s C comes from an Euler product of `τ(d)^99ρ(d)/d`.
  It is `C ≥ 3·2^99`, so `δ < 1/(4(4+C)) ≈ 2^(−103)` and `κ=δ/2 ≈ 2^(−104)`. The statement "superpolylogarithmic floor"
  is true but purely asymptotic. The exponent `1−2δ` in the trace count is essentially 1. The note should say so, and
  that existence is ineffective (clean scales, Siegel–Walfisz with δ-dependent level).
* **Sparsity of the primes.** The primes exist only on the clean-scale subsequence. In `(X,2X]` they live in a set of
  relative density about `2^(−π(b))/L_*`, i.e. `X^(−Θ(c₀))`. The note says "arbitrarily large primes" and no density
  claim, which is correct. Saying "a sparse set on a subsequence of scales; no density or every-large-X claim" would
  prevent misreading.
* **§0 Result.** "All slopes … miss" lacks the anchor restriction. It must be scoped to fans (1) with
  `min(q,Q),min(A,B)≤(log p)^(1/4)`. "Exponentially many paying traces in a fractional power of log p" should be the
  explicit `≥exp(c(log p)^(1−2δ))`. "On a specific depth-three prefix this tests the same fan as at a lone root-three
  inverse mark" is opaque in a §0.
* **Notation collisions.**
  * `b` is both `(q,V)` in §1 and `c₀ log X` in §4.
  * `R` is both the auxiliary prime and the cubic of §6.
  * `c` is the frame variable, the absolute constant in the §4 bullet, and `c₀`.
  * `C` is the Linnik exponent in §4.1 and the exponent in (11).
  * `N` clashes with CROSS's trace parameter, and `B` with SEED's B.
  * `h` is both the generic `D/(st)` and the planted prime. This is consistent but should be noted.
* **Triage.** "BARRIER-SCOPED / NULL (positive transfer)" should be a single class. I recommend BARRIER-SCOPED. Its root
  cause is the same as SEED §6 and WILD3, so the FRONTIER §6 line should merge with those.
* **Review line:** "none". Update it to cite this file.
* Labels: PROVED, ineffective, with the input lists. These are accurate for §§4–6, and Brun–Titchmarsh, Linnik and
  Siegel–Walfisz are all listed. The §2 claims rest on TILT/MIN/SEAM/CROSS as declared.

## 4. Required fixes, by location

* **F1 (§0 Result).** Scope "all slopes … miss" to every (1) with `min(q,Q),min(A,B)≤(log p)^(1/4)`. Replace the
  "fractional power" phrase with `exp(c(log p)^(1−2δ))`. Add "on a sparse set of primes along clean scales".
* **F2 (§0 and §4 Theorem).** State that δ is absolute but tiny (`δ<1/(4(4+C))` with C from (11); as written
  `C≥3·2^99`), and that existence is ineffective.
* **F3 (notation).** Rename at least the auxiliary prime R (it clashes with the cubic R), `b=(q,V)` in §1, and the
  constant `c` in the §4 bullet.
* **F4 (§5, first count).** "For `k≤X^.8`" should read "For `X^.2<k≤X^.8`".
* **F5 (§6 after (11)).** Say explicitly that the `V≤k` range contributes `k^ε log k`, absorbed into `k^ε`.
* **F6 (§5, large-k paragraph).** State that `Q≪Wc` uses `U−V≥U/2`, from `k>b≫W` and (8).
* **F7 (§4.1).** Note that the Siegel–Walfisz level `(log E)^((C+1)/(2δ))` depends on δ, so the constants are
  ineffective and δ-dependent.
* **F8 (§4.2 or the Theorem).** Record the actual window of the paying denominators, `E/b^O(1) ≤ V ≤ X^.001`, so that the
  separation from `Y` is explicit. Record that the w-digit ★ is Type II, so it does not touch the Type I exclusion.
* **F9 (§0).** Use a single triage class, BARRIER-SCOPED, and update the Review line.

None of these changes a conclusion.
