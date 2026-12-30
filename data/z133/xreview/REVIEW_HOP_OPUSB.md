# Hostile cross-lab review of z133 HOP (Opus, reviewer B)

Target: `notes/z133/HOP.md` at `8b49e6278`. The diff `64dabdfcc..8b49e6278` touches only that note: no scripts or data, and
the note claims no computation. Reviewer: Claude Opus, as a side agent. Author lab: Astra. Date 2026-12-30.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics holds up after one small proof gap is repaired (F1 below). That gap does
not threaten the theorem. The §0 framing overstates what the "transfer" does (F2). Triage NULL agreed; STATUS delta none
agreed. No CLAIMED proof of ES. Nothing here bears on ES or B2.

## 1. What the note proves (restated)

Fix a hard prime p ≡ □ mod 840 and assume GRH. Choose m polylog-size primes r ≡ 7 mod 12 that split for −p. Their
product is P, split into J banks. Take t ≡ 2 mod 4 with t² ≡ −p mod P and put a=t−P, b=t+P, k=ab, x=(p+k)/4=PH and
k₀=2H+b. The note proves three things.

* **(i) Guard.** At k₀ the Type II lift u=H gives debt H. Every lift at k₀, of either type and with any credit, has debt
  greater than p^{1/4−ε}.
* **(ii) Supply.** For ≫U/(P log³U) values of t, each bank's Legendre columns span F₂^{ω(k)}.
* **(iii) Transfer.** Some lift at k, of either type, has a small d or a small G chosen from the free bank. Its credit is
  x/v, which is divisible by H. Its debt c is any prescribed class mod M with c ≤ 2kvM.

## 2. Line-by-line check of the main deductions (by hand)

| item | check | result |
|---|---|---|
| ES identity after (1) | 4/p−1/x = k/(pGdv) = (v+αdc²)/(phGdv) | ✔ |
| Parities in the opening proof | p≡1 (8), t≡2 (4), P≡3 (4) ⇒ p+t²−P² ≡ 4 (8), so H is odd and k ≡ 3 (8); a≡3 (4) and b≡1 (4); 4P divides p+k | ✔ |
| (3a) p+4H² = (2H−a)(2H+b) | 4H²+4PH−ab = 4H²+p | ✔ |
| (3b) 4x₀ = (2P+1)k₀−b² | expands to p+2H+b using 4PH = p+ab and b−a = 2P | ✔ |
| Opening lift | k₀ divides p+4H², and (H,x₀)=1 gives d=1, so the debt is H; H < k₀/2 | ✔ (needs (H,x₀)=1, see F1) |
| p ≡ −b² mod k₀ | from (3b) and 4x₀ = p+k₀ | ✔ |
| Guard, both cases | Type I has \|V−b²Dz²\| ≥ k₀, and its zero case forces b \| x₀. Case V ≥ k₀/2: FD² ≤ (2x₀/k₀)² ≈ P², and 1+4FD²z² and 4FD²z²−b² are nonzero (b is odd) and smaller than k₀. Case D large: FV² ≤ p^{1−4ε+o(1)}; multiply by 4FV, use 4FVD = 4x₀ ≡ −b²; the dividends are smaller than k₀; the zero case of II forces primes of b into FV \| x₀ | ✔ |
| Transfer, small d | c² ≡ −v/(αd) mod k; the free bank sets every Legendre sign; Hensel lift (k is odd); CRT with c≡1 mod v; d=(dc,dv) exactly | ✔ |
| Transfer, small G | 4Gdv ≡ p mod k ⇒ −v/(αd) ≡ −4Gv²/(αp) | ✔ |
| (4) reciprocity | r≡3 (4): (r/a) = −(a/r) = −(t/r) and (r/b) = (t/r); opposite roots have opposite signs because (−1/r) = −1 | ✔ |
| Split-prime supply | GRH: ψ error √x log²(qx) = L⁴·O(L²), small against L⁸; twists stay nonprincipal because they are ramified at p | ✔ |
| §2.1 local densities | forbidden classes P, −P, P+1; ν=2 exactly when l \| 2P+1 (3 \| 2P+1 since P≡1 (3)); level U^{.1} against length U^{1−γ/10} | ✔ |
| (b,x₀)=1 | 4x₀ ≡ (4P+2)H mod b; H is prime to b because p is prime and b < p; 2P+1 < Z | ✔ |
| Divisor gap | smaller cofactor ≤ √a < 3U^{1/2}; Σ1/w over Z-rough w in the window is O_γ(η+1/log U); progression length ≥ U^{.4} | ✔ |
| (6) | (r/(j/f_j)) = (r/j)(r/f_j), valid for non-squarefree j | ✔ |
| (7) | modulus 4P·s_a·s_b ≤ 4P·U^{1−2η}, so length ≥ U^{2η}/4P ≫ U^η; level U^{η/2}; W(Z′)/W(Z) ≍ (γ/γ′)³ | ✔ |
| Harmonic weight per class | dyads D ≥ Z/2, length ≥ U^{.9γ}/8 > level U^{γ/2}; (r/s) = (−1)^{(s−1)/2}(s/r) leaves 2φ(B)/2ⁿ classes mod 4B; total O_γ(2⁻ⁿ) | ✔ |
| Order of constants | γ → η → m (odd) → C; ω(k) ≤ ~2/γ ≤ n | ✔ |

## 3. Independent replays (scratch `mktemp -d` under `/tmp/hopx/`; uv, `ulimit -v` ≤ 2 GB, one process, each run ≤ 90 s)

These are pure-Python reimplementations written from the note's text, with no author code (none exists). They use a
Miller–Rabin prime test, Pollard rho, Tonelli–Shanks with Hensel lifting, and exact `Fraction` checks.

1. **Construction identities.** For p = 10¹⁶+16881, 10²⁴+3801 and 10³⁰+1281 (all ≡ 1 mod 840), P is a product of 3 or 5
   split primes ≡ 7 (12), t ≡ 2 (4) and t² ≡ −p (P). Several thousand values of t were checked, with these assertions,
   all passing:
   * 4P divides p+k, H is odd, and k ≡ 3 (8);
   * a ≡ 3 (4) and b ≡ 1 (4);
   * both identities in (3), and k₀ divides p+4H² with H < k₀/2.
2. **(4) reciprocity.** 10,000 (t,r) pairs, 0 failures.
3. **Exact unrestricted guard at k₀.** For p ≈ 10²⁴ and P = 84151, five levels were tested. Each run enumerated every
   ordered factorization x₀ = F·D·V and both types, and found **all** square roots of −V/(αD) mod k₀ by CRT over the
   factorization of k₀. Coprimality (V,z)=1 was not imposed, so the computed values are lower bounds for the true minima.
   The minimum debt was p^{0.661}…p^{0.692} (7.1·10¹⁵ … 4.0·10¹⁶), against p^{1/4} = 10⁶ and H ≈ 3·10¹⁸ = p^{0.77}. This
   confirms the guard, and also that H is not the minimum, which matches the note's scope.
4. **Rank and transfer.** Levels passing rank were 88 at J=1, m=3 (p ≈ 10²⁴) and 4 at J=2, m=5 (p ≈ 10³⁰). At each such
   level, every combination below produced a root:
   * free bank;
   * v=1, or v = all non-free banks;
   * T = 1 or p;
   * small d or small G.

   Each root satisfies k | T+4Gu², d = (u, x/G) exactly, (v,c)=1, c ≤ 2kv, H | x/v and k | v+αdc², plus the exact
   rational identity 4/p = 1/x + 1/(phGd) + αc²/(pGvh). A further guard brute force on 7 levels at z ≤ 2000 (or ≤ 500)
   found no hits.
5. **Negative test for F1.** At the bank prime r | p+1 with t ≡ 1 mod r, the gcd (H,x₀) was divisible by r in 158/3000,
   97/3000 and 70/3000 values of t, for r = 19, 31 and 43. These are about 1/r, as predicted.

**Not checked:**
* the sieve constants, other than plausibility of the orders;
* the GRH count numerically;
* any instance of the full regime (C large, primes in (L⁸, 2L⁸]), which is infeasible;
* priority.

The numerics use tiny P and are consistency checks only.

## 4. Findings and required fixes

**F1 (proof gap, minor; §2.1, the "(H,x₀)" paragraph).**
* **The claim.** The note says that a prime dividing (H,x₀) divides (a−1)/2, and is therefore larger than Z by roughness.
* **The gap.** §2.1 sets ν=0 at the primes of P, so roughness of (a−1)/2 is **not** imposed at r | P, and those r lie
  below Z (L⁸ < Z = L^{Cγ}).
* **When it bites.** If r | p+1 then −p ≡ 1 mod r, so the roots are t ≡ ±1. The sign rule of §2 may select t ≡ +1. Then
  r divides a−1 for **every** t in the class. Because 4x₀ ≡ 2H mod r, r divides (H,x₀) exactly when r | H, which holds
  for a positive proportion of about 1/r of the t values (replay 5).
* **Effect.** For those t the opening debt is not H, which falsifies the bullet "credit 1, debt H" there.
* **Fix.** Either choose bank primes r ∤ p+1 (O(L) exclusions out of ≫ L⁸/log L available; then t ≢ 1 mod r and
  (a−1)/2 is a unit at r), or delete the t classes mod r² with r | H, at cost ≪ mU/(P·L⁸). The count in (5) is
  unaffected.

**F2 (framing, required; §0 Result and the first bullet of the Theorem).**
* **Why the debts are small.** The new debts are polylogarithmic **automatically**: k = ab < 4U² = L^{O(1)}, and any root
  modulo k lifted by CRT satisfies c ≤ 2kvM.
* **The real content.** It is (a) the guard at k₀ and (b) *solvability* of the congruence at k for both types. Solvability
  comes from sign rank, with the credit x/v divisible by H, which holds by construction since x = PH.
* **The link.** "Transfer" is joint engineering: both levels come from the same t. No old minimum, and no given datum, is
  moved.
* **Fix.** Add one sentence to §0 saying so, e.g. "the size drop is inherited from the size of k; the content is the
  guard plus bank-supplied solvability". Also consider replacing "transfer" with "pair of jointly constructed levels" in
  the Result line.

**F3 (form, recommended; §0 and §1).** Several undefined or private terms block a reader who sees only this note:
* "short-root debt";
* "orientation";
* "uncredited factor";
* "slot retention";
* "power-factor debt drop";
* "beats a scale constraint for the link, not B2".

Define each in one clause or point to the defining note (FORCE §1 for credit, debt and price). In particular, the
sentence "For M ≤ L^A even the displayed old price H is paid with a power-factor debt drop" should say plainly that the
new debt c is polylogarithmic while the new lift price xc/v exceeds H.

**F4 (scope, recommended; §0 Label).**
* **GRH is essential to the polylog claim.** It is used only to find polylog-size split primes ≡ 7 (12). Without GRH the
  same argument runs with larger split primes, and the debts become a power of the bank size rather than polylogarithmic.
  Say this, so that the GRH dependence is seen to be essential to "polylog" and to nothing else.
* **The hard classes are used only through p ≡ 1 (8).** This gives H odd and k₀ ≡ 3 (4). Saying so sharpens the scope.

**F5 (bookkeeping).** After the fixes, update `Review: none` to cite the reviews.

## 5. Claims and labels

* **Label "PROVED rel. Dirichlet GRH + classical sieve inputs": accepted after F1.**
  * Every listed input is actually used.
  * Nothing unlisted is needed, apart from Hensel/Jacobi basics (listed as "prime-power lifting" and "reciprocity").
* **Scope lines are accurate:**
  * neither lift is asserted to minimize, which replay 3 confirms;
  * there is no ES conclusion;
  * there is no iteration from given data.
* **Screens F1–F4 are appropriate.**
  * F1: no split r ≡ 3 (4) for −n² exists, so the construction fails at odd squares, as required.
  * F3: primality of p is used where the note says (gcd reversals, and b's primes not dividing H).
* **Triage NULL agreed.** Nothing here bears on ES or B2 (see the verdict), and STATUS would not be wrong without it.
  This is a WAVES line only.
