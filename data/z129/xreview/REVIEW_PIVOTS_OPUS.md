# Hostile cross-lab review: z129 PIVOTS (`f1bceddb6:notes/z129/PIVOTS.md`)

Reviewer: Claude Opus 5.5 (side agent z129-rpivots), reviewing Astra-authored work. I read the whole note (§0, §§1–3) line
by line. The diff `99168bf2a..f1bceddb6` touches only `notes/z129/PIVOTS.md` (91 lines added; no scripts and no data, so
nothing was replayable from the lane). For comparison and priority I read the cited sources at the same commit: z128 DEFECT
§§1–4, z120 LIULIFT §1, z116 REMDESC §17, z128 SMALL §§7–8, z128 SWAP §0, z84 LIT_SCOUT §2, and the z128 WAVES entry and
FRONTIER lines.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every exact identity and every divisibility equivalence was
checked by hand and replayed on 269 toy chains. The analytic §§2–3 check out at the level of exponent bookkeeping. All
required fixes concern priority, scope and wording. **Triage: NULL (positive partial step)** (I agree). **STATUS delta: none**
(I agree). Nothing here is a CLAIMED proof, and there is no major flaw to alert on.

## 1. What is proved (restated)

Notation: `N(a)=4Ga²+1`. At level `k≡3 (4)`, `x=(p+k)/4=Gab`. The remainder is `D=k/gcd(k,N(a))`.

* **Row 0:** `k₀=dQ`, `a=a₀`, `d=Mc | N(a₀)`, `Q=N(A)`. The remainder is `D₀=Q/gcd(Q,F₀)`.
* **Row 1:** `k₁=QT`, `a=A`, `T=N(B)/R`. The remainder is `D₁=T`, because `gcd(QT,N(A))=Q` exactly.
* **Row 2:** `k₂=TU`, `a=B`. The remainder is `D₂=U`, because `gcd(TU,RT)=T·gcd(U,R)` and `U≡1 (R)`.

The rows need the following divisibilities:
* row 0 needs `4Ga₀ | p+dQ`, which is the class of A mod a₀;
* row 1 needs `4GA | p+QT`, which is `A | P+B²`;
* row 2 needs `4GB | p+TU`, which is `U≡−Rp (4GB)`.

The analytic inputs are:
* a short root B of `−P` modulo the random product A, with `B≍A e^{−.001J}` (DEFECT §3's lemma, adapted);
* a sign-clean `U=X²+4Gy²` of size `B^{1.6+o(1)}` in a residue class mod B (Kloosterman/Weil–Estermann plus Möbius).

The sizes are `D₀≍Q=p^{.2+o(1)}`, `T≤D₀e^{−.001J}` and `U=p^{.16+o(1)}`. All three k are below p.

## 2. Line-by-line checks (hand)

**§1 identities.**
* `p≡4x (mod k)` gives `pa+b≡b·N(a) (mod k)`.
* `gcd(x,k) | p` and `k<p`, so `gcd(x,k)=1`. Hence b is a unit and the remainder formula is right. The note does not state
  this; see F3.
* `D=1` gives `4/p=1/x+1/(jGb)+1/(jpGa)` with `j=(pa+b)/k`. ✔
* Sign: `4Ga²≡−1 (l)` is solvable iff `(−G/l)=1`. ✔
* The match with LIULIFT §1 (1) is `f↔k, g↔G, A↔a, C↔b`. ✔

**"The tie".**
* The equivalence `4GA | p+QT ⇔ A | P+B²` holds when `(A,4GR)=1`. The step mod 4G uses `Q≡1` and `T≡R⁻¹`.
* The equivalence `4GB | p+TU ⇔ U≡−Rp (4GB)` holds.
* `U=1 ⇔ B | P`. ✔
* For `k₀,k₁,k₂≡3 (4)`: `d≡−p≡3`, `Q≡1`, `R≡−1` so `T≡3`, and `U≡1`. ✔

**§2 sign supply.**
* `χ(n)=(−G/n)=(n/G)(−1)^{((n−1)/2)((G+1)/2)}` is a character mod 4G.
* It is odd: `χ(−1)=(−1/G)(−1)^{(G+1)/2}=−1`.
* For `p≡1 (4)`, `χ(p)=(p/G)=(G/p)=−1`. So `χ(−p)=1` and `χ(d)=χ(R)=1`.
* `G≡−1 (M)` makes `(−G/l)=1` at each `l|M`, hence `χ(c)=1`. ✔
* Only `p≡1 (4)` is used. The restriction to `p≡1 (8)` is harmless but unexplained; see F5.

**GRH counts.** For G, c and R the main terms are `E³/E⁸/E⁹` and the errors are about `E²/E⁶/E^{6.5}·log²p`. These need
`E≫log²p`, which holds eventually but only at an astronomical onset: roughly `log p≳10^{11}`.

**a₀.**
* The condition is `(−d(p+d)/(4G)/a₀)=1`. Its Kronecker character is odd, so on `±h (mod d)` the principal contribution
  `ψ(h)+ψ(−h)` vanishes even when ψ is induced mod d. ✔
* The count is main `E^{22}` against error `E^{17.5}log²p`. ✔
* `F₀ ≤ 33E^{62} ≤ E^{76}`. ✔

**(2), the short root (DEFECT §3 adapted).**
* The single-draw mean is `O(L^{−8})`: GRH gives `√Y log²p = L^{12}` against `Y=L^{20}`.
* The twist `ψχ_{−P}` is nonprincipal for odd L coprime to `2P`: the conductor of `χ_{−P}` is even or meets P.
* `L^{−8J}=p^{−.04}`. A is `p^{.1+o(1)}` and `Va₀` is `p^{.0125+o(1)}`.
* The remaining `7J/8` draws give an error of `p^{−.035}`, so the relative error is `p^{−.022}`.
* The CRT factorization of `e(j t)` is correct. Averaging over the `±z_ρ` gives exactly the product of `|cos|`.
* For `ρ|V`, the inverse `(H(V/ρ)(A/V))⁻¹ mod ρ` is uniform and independent across ρ given that `A/V` is uniform on units.
* The mean of `|cos|` is at most `1/√2`.
* At most `.005J/(20 log log p)=o(J)` primes ρ divide j.
* `(1/√2)^{J/8−o(J)}=e^{−.0433J}`.
* Markov and the union bound give a failure probability of `e^{−.015J}`. Erdős–Turán gives discrepancy `O(e^{−.005J})`.
* The window has length `e^{−.001J}/H`.
* `B=b₀+H[(z−b₀)/H]_A` is `≡z (A)` and `≡b₀ (H)`. ✔
* The upper-bound conditioning handles nonnegative f with repeats zeroed, and divides by `P(class, distinct)=(1+o(1))/φ(a₀)`.
  ✔

**(1) sizes.**
* `T/Q≤4e^{−.002J}(1+o(1))/R`.
* `T≤5e^{−.002J}·F₀D₀≤D₀e^{−.001J}` once `.002−76·10^{−6}>.001`. ✔
* `U≤(1+4GY)²+16GY²≈16G²B^{1.6}`, and `U<T ⇔ B^{.4}≫GR`, which holds. ✔
* `k₀=p^{.2+o(1)}`, `k₁=p^{.4+o(1)}`, `k₂=p^{.36+o(1)}`. ✔

**§3.**
* Local count: `l−(−G/l)` points mod l when `l∤2Gc`. Hensel lifting works because c is a unit and l is odd. This gives
  `C_B=B∏(1−(−G/l)/l)`. ✔
* Complete sum: decompose t by its exact denominator b. The two Gauss sums have Legendre twists `(t/b)(4Gt/b)` that cancel to
  a constant. This leaves a Kloosterman sum `K(−c,·;b)` with unit first entry. Weil–Estermann then gives
  `≪Σ_b B b^{−1/2+ε}≪B^{1/2+ε}(h,j,B)^{1/2}`. ✔
* Completion weights: a zero frequency costs `L/B≤1`. ✔
* Main term `B^{.6+o(1)}`; the Möbius error up to `B^{.04}` is `B^{.54+o(1)}`.
* The middle range `B^{.04}<n≤B^{.51}` costs `B^{.51}+B^{.56}`.
* For `n>B^{.51}`: `u≤B^{.58+o(1)}`, `n<B`, and there are `2^{ω(B)}` square roots. The ideal count is `≤6d(u)`. ✔
* The final sign hygiene is right: `(X,y)=1`, `X≡1 (2G)` and `R|x,y` give `U≡1 (4G)`, `U≡1 (R)`, and `(−G/l)=1` at every
  `l|U`. ✔

**Barrier paragraph.**
* U has the rational root `y/X (mod U)` of `N`, since `4Gy²≡−X²`. Its integer representative is generic, of size about U.
* Re-running §3 then gives `V≍U^{1.6}`.
* Designing U as `N(B₃)/R₃` would need short roots modulo the unconstructed B.
* So "no iteration to 1 follows" is correct.

## 3. Independent replays

All replays ran in scratch `mktemp -d` (`/tmp/pivots_rev.sxCmMN`) with `ulimit -v ≤4 GB`, one process, under 90 s per run,
using uv and sympy. The scripts were not committed, per the task.

1. **Toy chains, 269 in total** (seeds 1–6). Parameters: `p≡1 (8)` primes in `[10^15,10^16]`, G prime below 60 with
   `(G/p)=−1`, random odd `M|G+1`, primes c and R in the required classes, a root h, a prime a₀ meeting the Legendre
   condition, and `A=∏ρ` with `(−P/ρ)=1` in the required class mod a₀. B is the least CRT root with `A|B²+P`, `R|N(B)` and
   `B≡1 (2G)`. U is found by solving X mod B for random `y∈RZ` with `X≡1 (2GR)`. The following were asserted directly:
   * all three divisibilities `4Ga_i | p+k_i` and `k_i≡3 (4)`;
   * `D₀=k₀/gcd(k₀,N(a₀))=Q/gcd(Q,F₀)`, `D₀|Q`, and M divides the paid part;
   * `D₁=T` and `D₂=U`, computed from gcds;
   * `(−G/l)=1` at every prime of `k₀,k₁,k₂`, by full factorization;
   * `U≡1 (4G)` and `U≡1 (R)`.

   All assertions held. In addition, 30 random `(B′,U′)` per chain checked both "iff" equivalences of the tie. The toys are
   **not** at asymptotic sizes: every `k_i>p`, and B is not short. That is expected, and size claims were checked only by
   hand.
2. **D=1 ⇒ ES identity:** 1,806 Type I hits with `k|N(a)` at `p≤10^7`, `k<400`, checked exactly with Fractions.
3. **§3 local count:** `C_B` matched the formula exactly on 178 triples `(B,G,c)`, with composite odd B up to 135, including
   prime powers.
4. **Complete sum:** for all `(h,j)≠0` with `B≤77`, the maximum of `|S(h,j)|/(√(B(h,j,B))·2^{ω(B)})` is `0.998`.
5. **Mean of `|cos|` over units:** at most `0.6364<1/√2` for all primes below 2000.
6. **χ:** `χ(n)=(−G/n)` is 4G-periodic on odd n with `χ(−1)=−1`, for all primes `G<200`.

## 4. Critique, challenges and debate

**C1. Priority and closeness to DEFECT.** The note cites DEFECT §3 only for the short root. DEFECT §4 already proves two
whole-cofactor transfers with an exact decrease, `(1,H)→(H,H₂)→(H₂,b)`, at the same p, with the same lemma and the same
analytic scale. SWAP pays a whole old price at a jointly chosen level. PIVOTS is a re-encoding in Type I remainder language.
Its genuine deltas are:
* (i) all three levels are below p. DEFECT §4's middle level and `HI₂` exceed p, and its first lift is inflated;
* (ii) both payments and remainders decrease from row 1 to row 2 (`Q→T`, `T→U`);
* (iii) an arbitrary small odd M can be paid at the launch;
* (iv) a cheap third row comes from the binary-form count.

These are modest. They should be stated against DEFECT §4 and SWAP; this is fix F1.

**C2. "Positive" is by design, as in DEFECT.** The launch remainder `D₀≍Q` is chosen deliberately: Q is `N(A)` for an A
different from a₀. So `D₀ | Q = paid(row 1)` is built in. The real content is the short root `B≪A e^{−.001J}` with
`A|P+B²`, and the U count. Payments are **not cumulative**: M and d leave after row 0, Q after row 1. Nothing is compared
with a least remainder at any of the levels. The note's Scope ("not a descent from a minimum") covers this, but §0's Result
reads as if the original M were "carried". In fact M is paid once at a level whose new remainder dwarfs it, and then
dropped (F2).

**C3. Which step needs analysis.** One might think the decrease `T→U` is the hard part. It is not: given *any*
`T=N(B)/R` with `B≍√(RT/G)`, §3 gives `U≍B^{1.6}<T` automatically. The short-root lemma is needed only for `D₀→T`. A generic
root mod A lies in `[0,HA)` and gives no decrease. Saying this would sharpen the honest picture: the second transfer
works because T carries a supplied small root by construction, and that is exactly what U lacks. The barrier paragraph gets
this right. I recommend one sentence in §1 making it explicit (optional).

**C4. Composite screen (F3).** The screen line says "the sign supply and splitting use prime p". I could find no essential
use of primality.
* The steps use only `(G/n)=−1` (Jacobi), `n≡1 (4)` and `gcd(x,k)=1`.
* The last holds when the designed auxiliaries avoid the primes of n.
* The GRH counts with the Jacobi character mod n are equally valid for nonsquare n.

So the chain appears to exist at every large nonsquare `n≡1 (4)` with such a G. This is consistent, because no exit is
claimed. It is the honest form of the screen: any final exit must use something that composites without such Type I
solutions lack. The line should be reworded (F4).

**C5. The SMALL §8 remark** is rhetorical. Any odd M with `log M=o(J)` works, so naming the SMALL §8 level adds only its size
bound. That bound holds under GRH and only for p whose least nonresidue grows ("when ℓ grows"). Nothing of SMALL's ratio, x
or budget transfers, as the note concedes. Keep it as "e.g." and make it conditional on p (F6).

**C6. Label.** "PROVED rel. Dirichlet GRH …" is appropriate for this level of argument. §2 is DEFECT §3 adapted, and DEFECT
§3 had five Opus reviews. §3's count is standard (Weil–Estermann, Möbius, ideal counting). "No effectivity" is stated. The
onset is astronomical and should be noted (F5).

**C7. Falsifier screens F1 and F2** are fine. At odd squares the Jacobi `(G/n)=+1` kills the launch. The factor 4 is square,
with no even multiplier.

## 5. Required fixes (by location)

* **F1 (§0 Label/Scope, §1 first paragraph).** Cite z128 DEFECT §4 (two transfers) and z128 SWAP as the closest priors. State
  the delta: all three levels `<p`, both payment and remainder decrease from row 1 to row 2, an M launch, and a cheap
  form-count third row. State the non-delta: the decreases are measured against designed lifts, not minima, as in DEFECT.
* **F2 (§0 Result).** Replace "The launch increases the size from M" with an explicit statement along these lines:
  "`D₀=p^{.2+o(1)}≫M`; M (and d) are paid only at row 0 and are absent from `k₁,k₂`; Q is paid only at row 1; payments are
  not cumulative."
* **F3 (§1).** Add the one-line justification that `gcd(x,k)|p` and `k<p`, so `(b,k)=1` and the remainder formula and Type I
  test are exact. In the Theorem, state the hypotheses inline: prime `p≡1 (8)` sufficiently large, odd `M≤E`, the
  parameters `(G; a₀,A,B)`, and `x_i=(p+k_i)/4=Ga_ib_i`, rather than "Under §0".
* **F4 (F3 screen row).** Reword along these lines: "The construction appears to extend to large nonsquare `n≡1 (4)` with
  Jacobi `(G/n)=−1` and auxiliaries prime to n. No exit is claimed, so there is no conflict at 4545-type composites, and any
  exit step must use what such composites lack."
* **F5 (§2).**
  * Spell out `χ(−1)=−1` and `χ(p)=(p/G)=(G/p)` for `p≡1 (4)`.
  * Say that 1 mod 8 is used only to stay in the hard classes, or relax the hypothesis to 1 mod 4.
  * Note that the onset is astronomical (`E≫log²p` already needs roughly `log p≳10^{11}`).
* **F6 (§1 SMALL remark).** Phrase it as "e.g. M may be the SMALL §8 level k at p whose least nonresidue grows (rel. GRH for
  `log k≪(log₂p)^{51}`)".
* **F7 (§3, notation).**
  * The count is zero unless `(n,2GRB)=1`; B is missing from the stated condition.
  * Rename the clashing symbols: x (the Type I denominator against the §3 coordinate), Y (`L^{20}` against `B^{.8}`), and n
    (`⌊J/8⌋` against the common divisor).

Optional: add C3's sentence on which step needs analysis.

## 6. Coverage pin

**Checked by hand:**
* all of §1;
* the §2 character and sign derivations;
* the §2 GRH main and error exponents for G, c, R and a₀;
* the full exponent chain of the short-root argument, including the conditioning logic;
* every §3 estimate at exponent level, including the gcd-weighted completion and the three ranges of n;
* every size in (1);
* the barrier claim.

**Replayed:** the items of §3 above. Toy arithmetic only; asymptotic ranges were not tested numerically.

**Not checked:**
* explicit GRH error terms with the note's weights, prime powers and excluded primes (taken as standard);
* the Lean status of GRH (campaign convention, z84);
* an independent re-derivation of Estermann's composite-modulus Kloosterman bound (used as cited);
* priority outside the repository (repository grep of DEFECT/SWAP/REMDESC/LIULIFT only);
* the concurrent z129 lanes, for example SIGN.
