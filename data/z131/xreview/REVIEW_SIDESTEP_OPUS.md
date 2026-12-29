# Hostile cross-lab review: z131 SIDESTEP at `4a6e06976` (Opus)

Reviewer: Claude Opus (side agent z131-rsidestep). Author: Astra. Object: `git show 4a6e06976:notes/z131/SIDESTEP.md`
(99 lines; the commit touches only this file, with no scripts or data). Pinned context read: REACH `454061169` (in full),
INTERSECT diff `23d29bcd8→92b2e8b0c`, MANY `889501821` §§1–3 (skimmed, for the band and transfer conventions it adapts).

**Verdict: ACCEPT-WITH-FIXES as a NULL (conditional partial descent).** Under (H), the reduction (H) ⇒ REACH (B) is
correct as far as I checked. That includes the diagonal over simultaneous corrections, the exponent bookkeeping and the
sign implication. No CLAIMED proof, and no major flaw. The main fix concerns substance and scope: the note does not tell
the reader that (H) contains a *binary prime-pair correlation* that sieve methods cannot reach (parity). In
particular (H) is not a modest technical gap. Triage NULL and STATUS delta "none" are both appropriate.

## 1. What was checked, line by line

**§1 implication (A_s+E_s>0 ⇒ (B)'s local condition).** Correct. A_s+E_s = I_s∑_e M_{se}∑_q P₁(k)(1−χ(n_s))/c_Z ≥ 0,
so failure at every s forces ∑_s(A_s+E_s)=0, and positivity forces k prime with χ(n_s)≠1. Since n_s<p, χ(n_s)=−1.
Hand check: n_s≡3 (4) gives (−1/n_s)=−1. p≡1 (8) on the six classes, so (p/n_s)=(n_s/p)=−1. For r|e|c we have
n_s≡−1 (r), so (r/n_s)=(−1/r)·(−1)^{(r−1)/2}=1. Hence (−pe/n_s)=1, and splitting at P (and q) forces (−pe/k)=1.
Coprimality holds: k>Z, k∤pe, n_s<p. Exponent one at P, and q² is allowed, since Hensel applies at odd q∤pe. Also
m=⌊w⌋≥⌊.995w⌋ and j=s≤L^.68, so this is exactly REACH (B) at `454061169`. REACH's (B) and (3) are unchanged in the
later REACH `8db1013c0`, which only adds a §4 Schur lemma aimed at (H).

**Exponents (replayed numerically, §4 below).** The worst case of −𝒟(v)−min(.9,v)ℓ+(ℓ−.68)+.07 over v∈[.2,100] is
−.416853 at v=.5. REACH needs ≤−.405, so the margin is **.01185 after the (H) loss and .08185 before it**. §0's "more
than .07 to spare" is true but should give these numbers. 𝒟(.2)=.478, .9ℓ=.6238, 𝒟(2)+.004=.39029: all ✓. The
O(XL^{−7}) and O(L^{−10})/(Sa)² terms fit, because Sa≥L^{.68−ℓ}, which costs only L^{.026}.

**(2) single and paired label means.** ✓. The no-hit product over (S,Z] has log −w+O(log w). The single-sign mass of M is
(½+o(1))w after the O(w^.98+w^.3) losses, which gives (e/2)^w and hence L^{−ℓ}. For two signs (¼)w gives L^{−2ℓ}. The
three characters are nonprincipal: (−pe/·) and (−pf/·), and (ef/·) because e≠f are squarefree. GRH partial summation
from L^C at conductor exp(O(wL^{1−η}))·p is fine. The anchor mean log(3/2)/2 ✓. The bound on π, and the cost
O((100/h+N)(K+log w))=o(w) of replacing the block masses, ✓.

**(3) diagonal over simultaneous corrections, the point the parent asked about.** Correct. At a fixed s all e test the
**same** hit list of n_s with different signs. So 𝔼1_Φ(∑_e M_{se})² ≤ π(R·L^{−ℓ}+R²·L^{−2ℓ})L^{o(1)} = π(a+a²)L^{o(1)},
and the cap d≤.9w makes a≤L^{−.069}<1, hence a²≤a. This cap is exactly what is needed: at d=w the R² term would equal
the main term. The pointwise bound |E_s|+A_s≪w⁴I_s∑_eM_{se} holds because P₁(k)/c_Z≈e^{−γ}w² and J≪w². There is no
diagonal R² loss. The same holds for E_s².

**(3) unsigned off-diagonal.** Correct in the model. For s≠u, the n_s and n_u hit classes are disjoint above S, since
r∤4c(u−s). The no-hit ratio is ∏(1−1/(r−1)²)=1+O(1/S). The register conditioning only perturbs the means relatively, by
O(wL^{−C}) at M-hits of c or F and by O(w²/S) at c-hits off M. This centering error contributes ≤πa²w⁴ ≤ πSa, so it
fits even though the note does not mention it explicitly. The I-factors live on primes ≤S, which are independent in the
CRT model, so 𝔼[I_sI_u(X_s−a)(X_u−a)] factors.

**Transfer.** Moduli Z^{2T}=X^{O(1/√w)}, coefficients and index count X^{o(1)}, and all c-hits in M lie below Z ✓.
The truncation majorant "(1+3^T)binom(H,T)" is, as far as I can see, really (1+9^T)binom(H,T) for general bounded
functions. That needs |g(S)|≤2^{|S|} and the split H≥2T versus T≤H<2T. Any C^T works against (6w)^T/T!, so this is
immaterial. Inherited machinery (MANY §3, WIDE §8.3): only the shape was checked.

**§3.** The fundamental-lemma and McDiarmid argument for ∑I_s≫S/log S is deterministic in c through S^δ, with squared
differences ≪S^{2−δ} and period e^{O(S)}=X^{o(1)} ✓. The Chebyshev conversion is one-sided, which is legitimate
because the diagonal is ≥0 ✓. a(c)≥aL^{−o(1)} needs the *lower* GRH mass bound, which is uniform ✓.

**§4 identities.** Checked: m=uP, s n_u = u n_s+u−s = mk+u−s; the hit classes of mk are 0 and −(u−s); and the
determination of a′ (a′h′≡−s mod r for r|c with r>4Y). These are Assessment-level claims and are labelled as such.

**Uniformity.** Every o(1) is uniform in g|D (per g, since (B) is per g), in the cell (t,v) and in e. v is
integer-valued at scale 1/w, and d is deterministic on Φ. Summing over the O(w) values of v inside REACH costs L^{o(1)} ✓.

## 2. Challenges and required fixes (by location)

1. **§0 Result/Label and §4: say what (H) is (substance).** Expanding E_sE_u gives the term
   ∑_c P₁(k_s)P₁(k_u)(1−χ(n_s))(1−χ(n_u)). For fixed hit lists this counts prime pairs on
   uP_s·k_s − sP_u·k_u = s−u, with coefficients X^{o(1)} and Legendre twists.
   * **Saving required.** (H) needs this term to match the rough-model term to a relative saving of
     L^{.07−log_L(Sa)}: **L^{−.0555} at v=.2, L^{−.263} at v=.5 and L^{−.541} for v≥.9** (replayed). The trivial size of
     the off-diagonal is πS²a². The region where (H) would be automatic, Sa≤L^{.07}, is v<.12, outside the cell range.
   * **Why sieves cannot do it.** An upper-bound sieve gives only O(1)·main term, and the one-sided form does not help,
     because the prime·prime term enters with a + sign. This is the parity barrier.
   * **Why averaging does not obviously rescue it.** The averaging available is over s,u≤L^.68 and over a hit-list
     family of size X^{o(1)}. Known averaged Hardy–Littlewood results need shift or coefficient families of size x^{c}
     (e.g. Matomäki–Radziwiłł–Tao, x^{8/33+ε} for Λ·Λ). Assessment, from memory, not re-verified.
   * **Required.** State in §0 and §4 that (H) is a parity-sensitive binary prime correlation, conjecturally true (the
     Hardy–Littlewood local factors above Z are 1+O(1/Z)), and not reachable by the sieve inputs used here.
2. **§0 Label.** "§§1–3 PROVED relative to …" should read: the §1 implication, (2), (3) and the ∑I_s bound are PROVED
   rel. …; **(1) and hence (B) are CONDITIONAL on (H)**. At present only "the third decrease" is marked conditional.
3. **§0 F1 cell: strengthen it.** At an odd square p=m², χ(n)=1 for all coprime n, so A_s+E_s≡0 and E_s=−A_s. Then
   ∑_{s≠u}𝔼1_ΦE_sE_u ≈ π(Sa/log S)², which exceeds the right side of (H) by L^{.0555−o(1)}. **(H) is false at odd
   squares.** This is good: any proof of (H) must use that χ is nonprincipal. Record it as the F1 falsifier for (H).
4. **§0 F3 cell: misattribution.** Primality of p is not used in the §1 implication, which works with Jacobi symbols for
   any p≡1 (4); I replayed this at the composite 10921 = 67·163. Nor is it used in the GRH sign projections, where any
   nonsquare −pe gives a nonprincipal character. Primality of *k* is what matters. State where primality of p actually
   enters (REACH/CHARGE locks), or say that §§1–3 do not use it.
5. **§0 Result.** Replace "more than .07 to spare" with "margin .0819 before the (H) loss and .0119 after".
6. **Pins.** SIDESTEP §§1–3 do not use INTERSECT. §4 cites §1 at `23d29bcd8`. `92b2e8b0c` corrects only INTERSECT §3
   (exceptional determinant classes, the local count `(r−1)(2r−1)`), not the §1 statement. That correction reaches
   SIDESTEP only through REACH (A), via MANY and INTERSECT §1. It is REACH's pin to update, not SIDESTEP's. For
   SIDESTEP it is enough that the Label say "REACH's inputs at their current pins".
7. **Minor (§2).** Make the register-centering error explicit (≤πa²w⁴ ≤ πSa). Change 3^T to an unspecified C^T.

## 3. Not checked

* The MANY §3 and WIDE §8.3 subset-inversion transfer, beyond its shape.
* MESH §3 profile counts, GRH constants and the conductor bookkeeping beyond orders of magnitude.
* REACH (A) and (5), COVER and CHARGE.
* The Hughes arXiv:2612.15815 internals, and INTERSECT §§1–3 proofs.
* The later SIDESTEP revision `c8f7eced4` and the REACH §4 Schur lemma `8db1013c0`, which postdate the pinned commit.
* The truth of (H). No Lean.

## 4. Replay

Script (pure Python, run with `uv run --offline --no-project`, `ulimit -v 1000000`, `timeout 90`, in a `mktemp -d`
scratch directory, 1 process, runtime under 5 s):
* the exponent grid over v∈[.2,100] (2·10⁵ points);
* the identity (−pe/n_s) = −(n_s/p) on 14 937 random (p,c,s,e) with p∈{1009, 1201, 2689, 9241, 10921}, the last
  composite: 0 failures;
* the full implication "χ(n_s)=−1 and every other factor splits ⇒ the exponent-one prime k splits" on 5 944 instances:
  all hold;
* at p=1009²: no coprime n has (n/p)=−1.

Hand checks: everything in §1 above.
