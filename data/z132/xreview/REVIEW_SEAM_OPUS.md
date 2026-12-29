# Hostile cross-lab review — z132 SEAM (`notes/z132/SEAM.md` at `0155ee4c2`)

Reviewer: Claude Opus (side agent z132-rseam), independent of the Astra author. Diff `471e59584..0155ee4c2` = the note only
(121 lines); no scripts or data to replay, so all replays below are mine.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found. The fixes are about presentation and scope (§3). I agree
with triage **NULL**, STATUS delta **none**, label **PROVED rel. the listed inputs**, which is careful-sketch level and
unrefereed. No CLAIMED proof of ES. No major flaw. No priority audit.

## 1. Line-by-line check of the main deductions

**Lift test and involution (§3.2).** G | x with x<p, so (G,k) divides (x,k), which divides p, so G is a unit mod k. A lift
exists iff −TG is a QR at every prime of k (k is odd, so Hensel applies). From `p≡4x (mod k)` we get
`−p(x/G) ≡ −G(2x/G)²`. So G supports I iff x/G supports II, and vice versa. ✔ Replayed (below).

**Marker signs.** At q|k with q≡3 (4) and (p/q)=+1, type I needs (−G/q)=1 and type II needs (−pG/q)=1. Both give
(G/q)=−1. ✔ G=1 and G=x are therefore impossible. Since (b/q)=+1, `U=G/(G,B)` keeps the sign. U divides WV because B is
squarefree and coprime to WV (the primes of W and V exceed p^c, and the primes of B are about L³⁰⁰). U>1, so U>p^c. ✔

**(1).** P∥x holds once P|V is deleted (P²>2K, so at most one k per P) and since W<P. The involution then toggles P
between G and x/G. If P∤G, the exclusion gives G>A>P, and P|x/G gives x/G≥P. The mirror case is the same. ✔ "Credit ≤A or
coprime to V ⇒ P|G": if (G,V)=1 then G|PBW, and a P-free G would have G/(G,B)|W, so G/(G,B)≤2Y<A. ✔ "Contains a prime of
V": U|WV with U>W. ✔

**(4), the reciprocal arc.** The phase is `hX/(an+r)` with `X≈p/(4PBb)`. Its p-exponent is `.88+[−10ρ,208ρ]` against N
in `[.06−13ρ, .06+5ρ]`, so the ratio is `14.6667±10⁻⁸` (recomputed). After 13 differencings with shifts in
`[1,N^.001]`, g'' ≍ `h₁…h₁₃ F N⁻¹⁵`, which lies in `[N^−.34, N^−.307]`. The constant sign and dyadic comparability are
right, since `f^(j)=(−1)^j j! a^j X/(an+r)^{j+1}`. The second-derivative test normalizes to `≤N^−.15`. Thirteen square
roots then give a saving of `N^{−.001/8192}≈p^{−7.3·10⁻⁹}`, against the target `p^{−100ρ}=p^{−10⁻¹⁰}`. ✔ The Erdős–Turán
cutoff is M=p^{100ρ} (the note allows up to p^{200ρ}), and the L·saving term is absorbed. The main term
Σ1/U = log2/a+O(1/D) and the error terms of (4) are right. ✔

**(5), the sieve.** I rederived the local bad densities:
* `3/l−2/l²` for generic l. The events W≡0 and V≡0 overlap in 1/l². The event l|k lies inside {W,V units} and has
  probability (1−1/l)/l.
* 3/4 at 2.
* `2/l−1/l²` at l|B (here l∤k because k≡−p).
* 2/t at t (W is a fixed unit).
* 1/q at q|Q (q²|k is fixed by one lift of the V digit).

All match the note. Main mass: K·log2·φ(Q)/(4PB·tQ·Q). ✔ Error budget: p^{3ρ+o(1)}(Y p^{−100ρ} + K/(PBY)) =
p^{.06−97ρ} + p^{2ρ}, against the main term p^{.06−2ρ−o(1)}. ✔ The dimension-3 lower fundamental lemma needs ρ/c large,
which the note states. Every g(l)<1. ✔ One W per V-interval: K/(4PBW)<1 here, so the arc in (4) is really needed. ✔

**(6), the exclusion.**
* Range `(p^c, p^{.06−10ρ}]`: the sign classes give D/2^J per dyad, since D≫Q. Q|k fixes Z mod Q (PBU is a unit at q),
  and K/(PBUQ) ≥ p^{8ρ−o(1)} ≥ 1.
* Range up to A: (4) with a=b=Q on φ(Q)/2^J classes. Both error comparisons are right.
* Ratio (6)/(5) = tL⁴/2^J ≤ L^{12−69.3}. ✔
* O_c(1) pairs per k: the prime factors of W exceed p^c, and x<p. ✔

**Part 1, the CHARGE §3 interface.** g=1, U=D, R=D², and p=k_D t−4D². (D,x_D)=1 follows from
t·x_D = p(t+1)/4 + D² and the prime sizes. k_D≡3 (4) because t≡3 (4). With W≡B⁻¹ (t), H≡P (t), so t | p+4H². The left
sides of CHARGE (2) are ≪ t²D² and ≪ t²D⁸ ≤ p^{.96+8ρ+o(1)} = o(p/t). ✔ The type II minimizer is G=1, u=D, d=1, credit 1. ✔

**§4, rank and roots.** (b/k) = (k/b)(−1)^{(b−1)/2} = (p/b) because k≡3 (4) and k≡−p (b). Then (b/n)=(p/b) because
(b/Q)=1. ✔ Rank failure yields a squarefree f|n. **n need not be squarefree** (only rough). The argument still works:
f ≤ rad n < n in that case, and (b/(n/f)) = (b/n)(b/f) as Jacobi symbols. ✔ The s-classes number 2φ(B)/2^m. The loss
O(KL/(BQ2^m)) against (7) is L^{−117}. ✔
In (8), d|H is a unit mod k, and Q|k is automatic. The 2^J representatives are distinct mod k. A prime ℓ|x/C satisfies
ℓ>p^c>Q and ℓ∤n, so it kills at most one representative. ✔ gcd(dh, d·x/C)=d, so the credit is exactly C. The debt is
<k≤2K=2p^{.12}, while H>RY=p^{.12+ρ}, which gives the factor p^ρ/2. ✔

**§2, the choices.** I checked the GRH counts at exponent level:
* B: √Z L² ≪ Z/2^{J+1}, since L^{150} ≫ L^{71.3}.
* P: 4^J tL³ ≪ √R.
* Nonprincipality holds by ramification at distinct q, at p, and at t.
* The ranges (t, q, b, P) are disjoint.
* BQ = exp(O(w²)).
* p^ρ>10 ⇔ log p > 2.30·10¹².

All ✔.

**Falsifier screens.** At an odd square p, (−p/t) = (−1/t) = −1 for every t≡3 (4), and (p/b)=+1 always. So both the launch
and the negative bank member fail, as F1 says. ✔ F2–F4 claim nothing. ✔

## 2. Independent replays

All scratch work was in `mktemp -d` (`/tmp/seamrev.02ULvV`): pure Python under uv, ulimit 1 GB, each script <90 s,
not committed.

1. **Lift criterion vs brute-force u search.** 15 hard primes in [5000, 40000], every k≡3 (4) below 1500, all G|x, both T:
   99,136 cases, 0 mismatches.
2. **Involution, marker sign, reciprocity.** 400 random hard primes in [10⁶, 10⁷], 20 random k each:
   * 249,372 (G,T) tests that G and x/G support opposite types;
   * 23,888 checks that (G/q)=−1 for every lifting G at a marker q|k;
   * 19,802 checks of (b/k)=(p/b) for b|x.

   0 failures.
3. **§3.2 core lemma at toy scale.** 120 hard p in [10⁷, 10⁸], with two marker primes, two bank primes with (b/q)=1, and
   P∈[60, 400] with (P/q)=−1. Over the k with Q|k, PB|x and the cofactor coprime to PB:
   * 267 instances: every lifting G with P∤G has G/(G,B) dividing x/(PB) with all signs −1. 0 failures.
   * 64 instances meeting the exclusion hypothesis (no all-negative divisor ≤A=P): every lift has G≥P and x/G≥P, and
     P∤G ⇒ G/(G,B)>A. 0 failures.
4. **CHARGE §3 lock with g=1, as used in part 1.** 25 cases with p∈[10⁹, 10¹⁰] hard, t∈{3, …, 31}, D≤7 and CHARGE (2)
   holding: exhaustive over G|x, d|x/G, h<D and both T. No lift had debt <D, and k | p+4D². 0 failures.
5. **Exponent arithmetic.** Recomputed: 14.6667, the g'' window, the 8192 saving, 2^J=L^{69.3}, 2^m=L^{207.9}, the
   (6)/(5) and §4 losses, the (5) error budget, the 2.3·10¹² onset, and the U=A arc length p^{−6ρ}<1. All consistent.

**Not checked:**
* the vdC/Erdős–Turán implied constants and uniformity beyond exponent level;
* the full hypotheses of the lower fundamental lemma (κ-condition constants);
* GRH error terms beyond the main-vs-error exponent comparisons;
* the cited CHARGE §3 proof itself, beyond the replay above (it is reviewed elsewhere);
* toy tests of the asymptotic ranges, which are impossible at this scale;
* priority.

## 3. Required fixes (presentation and scope; none changes a claim)

1. **§0 Result and Theorem 2: quantify the "larger cutoff".** A=p^{.06+4ρ}, while P ≥ p^{.06+2ρ} and every credit is
   ≥P. "Credits ≤A pay P" therefore concerns a window of ratio about p^{2ρ}=p^{2·10⁻¹²}. That is numerically vacuous
   until log p ≫ 10¹². Say so next to the existing onset remark, so that "every credit below a larger cutoff contains P"
   does not read as a broad forcing.
2. **Theorem 3 / §0: say "by a power p^ρ, ρ=10⁻¹²".** Also state the inequality used, H>p^{.12+ρ}>p^ρ k/2. As written,
   "drops by a power" hides the size.
3. **Notation collisions.** Rename the following:
   * b: a bank prime in §2, and the Z-modulus in (4) and §3.1 (where it is set to Q²e);
   * D: the launch root D∈{P,H} in §2, and the dyad in §3–3.2;
   * Z: the GRH scale in §2, and the cofactor variable in (3)–(4).
   * In §1, U as the "putative sign supplier" should also be distinguished from CHARGE's root U.
4. **§3, "between N^14.66 and N^14.68" and the g'' window.** Add "for p sufficiently large" (the B, Q and constant factors
   are p^{o(1)}). Write g'' ≍ h₁⋯h₁₃·F·N⁻¹⁵ explicitly.
5. **§4.** Add one sentence saying that n=k/Q is rough but **not necessarily squarefree**: f ranges over squarefree
   divisors, f≤rad n<n is then automatic, the Jacobi identity is used for n/f, and the roots are Hensel-lifted.
6. **§3.2.** State explicitly that U>p^c because the primes of WV exceed p^c and B is coprime to WV (squarefree B).
7. **Review line.** Replace "none" with a pointer to this review and to any other cross-lab review.

## 4. Debate and challenges (no fix required)

* **Is (1) stronger than it looks?** It is a pointwise class statement at k: no coefficient G with min(G, x/G)<P supports
  a lift. That is genuine, and it is new relative to CHARGE §2 and RANK §§1–3 as the note describes. But it says nothing
  about debt. The §0 Scope sentence ("compatible with a debt-one solution there") is accurate and must stay prominent.
  A debt-one lift with G≥P and x/G≥P is not excluded by anything here.
* **Possible over-reading: "every unrestricted minimizer."** This is true because it holds for every lift. It is not a
  property of minimizers specifically.
* **Seam assessment.** The "Remaining seam" paragraph says a second sign marker on W costs a class restriction in (5),
  and that the gain in (6) cannot be reused. This is an Assessment, not a proof; label it so if it is ever quoted.
* **Triage.** NULL is right: a partial, pointwise credit transfer with a vacuous-size drop and no descent. It should not
  reach STATUS. One WAVES line suffices. At most it merges into the existing FRONTIER line on credit-transfer/lock methods
  if the orchestrator wants it.
