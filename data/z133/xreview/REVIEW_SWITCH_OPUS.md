# Hostile cross-lab review of z133 SWITCH (Opus)

Target: `notes/z133/SWITCH.md` at `1a72abb59` (the only file changed in `64dabdfcc..1a72abb59`. There are no scripts or data to replay).
Reviewer: Claude Opus (cross-lab for Astra-authored work). Independent: I did not consult other reviews.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical flaw in §§1–5. The fixes below concern wording, labels and missing
explicit constants. No CLAIMED proof of ES; the note does not claim one. **Triage agreed: NULL** (WAVES line only, no STATUS or
FRONTIER change). The "missing payment is c=1" observation is already covered by ISLAND/FRONTIER and needs no new §6 line.

## 1. What I checked, and how

### 1.1 Hand checks, line by line
* **§1 interface.**
  * `k_j=4bV_j−p ∈ (4bj,4b(j+1))`, since `4b∤p`. So `4b<k<4b(J+1)≪p` (direct), `k≡3 (4)` and `x=bV_j`. Also `gcd(x,k)=gcd(p,k)=1`.
  * With `u=(x/G)c`: `d=(u,x/G)=x/G`, `v=1`, credit `Gd=x` and debt c, as claimed.
  * `4Gu²=(4x)²c²/(4G)≡p²c²/(4G) (mod k)` gives (2).
  * `(b,j)↦(k,b)` is injective.
* **Type II exclusion.**
  * If `(−G/q)=1` for all `q|k` and `r|k` has `(p/r)=−1`, then `(−pG/r)=−1`. So `4Gu²≡−p` is impossible mod r, because `r∤u`.
  * This is correct, but **only together with** the root condition (see fix F1).
* **Reciprocity (§4).** For an odd prime `r|x` we have `k≡−p (mod r)` and `k≡3 (4)`, so `(r/k)=(−1)^{(r−1)/2}(−p/r)=(p/r)=χ_p(r)` (using `p≡1 (4)`). Correct.
  * Case 1: f is squarefree and >1, so `(·/f)` is a nonprincipal character mod f.
  * Case 2: `(·/f)χ_p` has p in its conductor, because `p∤f`. So it is nonprincipal even at f=1 or f a square.
* **Rank failure (§4).** A non-spanning column set gives a nonempty subset S of the primes of k with `∏_{q∈S}(r/q)=1` on the surviving columns. This is exactly `f₀`. Non-M primes of k (below `L^100` or above `X^{1/w²}`) enter only through `Σ1/f`, with outside Euler product `O(w³)=L^{o(1)}`. This handles all of them correctly; no dimension count is needed.
* **Exponent of (6).**
  * The k side gives `L^{−1}(2w)^m/m!=L^{−D₀(ρ)+ρℓ+o(1)}`.
  * The x side gives `L^{−1}∏(hw/2)^{m_i}/m_i!=L^{−I−zℓ+o(1)}`, using `z_i(1−log z_i)−1=−D₀(z_i)` and the Stirling lower bound `m!≥(m/e)^m`, which is safe for an upper bound.
  * Multiplying by (5) cancels I: the exponent is `−d₀−(z−ρ)ℓ+.019 ≤ −.29610`.
  * The GRH block-mass errors `(1+O(log w/w^{.9}))^{m_i}` are `L^{o(1)}`.
* **(5) and the MESH §4 adaptation.** I compared it with MESH §4 at `1a72abb59`.
  * The matrix count `2^{(d_i+1)m_i}`, the pivot intervals of length `≤2n!` (cofactor bound), the pivot saving `h∑_{i≥2}d_i` and the summation by parts all match.
  * `ℓy−1≤D₀(y)` holds with equality at y=2, so `Δ≤I` because `D₀≥0`.
  * The Markov saving is actually `exp(100w−nw(.002−h))=L^{−Ω(w^{.1})}`, which is better than the stated `L^{−200}`.
* **Divisor moments (§3).**
  * The SCALE-style short-interval bound uses only `d≤p^{.02}<Y`. That is legitimate in the short window `x∈(p/4,p/4+Y/4)`.
  * See fix F3 on how C, the second moment and A interact. The proof as written closes, but only along the route that F3 spells out.
* **§2 digit estimate.**
  * Phase `hp/(4m(b₀+mn))`. Its 20th derivative is `≍20!·H N^{−20}`, with constant sign, `∈[N^{−1−o(1)},N^{−.98+o(1)}]` for `h≤p^{.001}`.
  * After 18 differences, `λ₂∈[N^{−1.01},N^{−.79}]`. The second-derivative test then gives `≪N^{−.39}`, and Weyl–vdC back-substitution gives a saving of `N^{−.01/2^{18}}`.
  * Erdős–Turán then gives the claimed power saving. The ceiling digit is read correctly off `{p/(4bm)}`.
* **Joint law (4).**
  * Hits of the same kind at `r>J` are impossible.
  * A mixed pair `r|V_j, r|k_{j'}` fixes `b≡p/(4(j'−j))` and costs `1/r²`.
  * Triples are impossible.
  * Single-label probabilities are `1/r` and `(1−1/r)/r`, and they are disjoint.
  * `μ=L^{−d₀−e₀+o(1)}`.
  * Bonferroni at order `≈10⁷w` gives a remainder `L^{−8·10⁷}`. The moduli stay `p^{o(1)}` (`≤X^{O(1/w)}`).
* **Moment step.** `Pr(N<E/2)≪E^{−200}+L^{−80}+L^{−443}≈L^{−3.72}`, consistent with the stated `L^{−3}`. The union over `D≤L^{.84}` leaves `L^{−2.16}`.
* **§5 and COVER §1.**
  * COVER §1 needs `m=⌊ρw⌋` variables, `γ<ρℓ` (1.02<1.02586) and `r>L^C`, `C>5.07`. M starts at `L^100`.
  * The `k/r mod r` are uniform nonzero and independent given `r‖k`, from the digit modulo `r²` with b a unit.
  * The flip translates are `[2D^{−1}c_r(k/r)^{−1}]_r/r`, up to a global sign, which does not matter for arc covering.
  * Union cost: `L^{3−30+.16+.84}`.
  * The c-arithmetic: `kL^{−γ}≤16XL^{−.86}<XL^{−.84}` once `L^{.02}>16`. The c→i translation works because `(D,k)=1`.
* **Application and limits.**
  * HUB §1 at `B=1,Z=L^.47` (`BZ≤L^.472`) tolerates any deletion of μ-mass `O(L^{−.13})`. SWITCH's `O(XL^{−.14})` qualifies.
  * ISLAND (1) with `F=G, a=x/G, v=1, z=c, α=p` gives `4/p=1/x+1/(pxh)+c²/(Gh)`. Since `(h,c)=1` and G is squarefree, the last term is a unit fraction only if c=1. Correct.

### 1.2 Independent numerical replay
I used a scratch directory from `mktemp -d` with `uv --offline`, `ulimit -v 2e6` and under 90 s.
* **Constants.**
  * `D₀(1.48)=.100222`, `D₀(1.3)=.041074`, `D₀(.5)=.15343`.
  * `.16−d₀−e₀=.018704`. It is ≥.0186, but by only `1.0e−4`.
  * `ρℓ=1.025858`.
  * Final rank exponent `.296098`, b-loss exponent `−.147`.
  * Binomial factor exponent `.01251`, or `.01321` with `2^{.001w}`.
  * `E^{−200}=L^{−3.72}`.
* **Toy replay of §§1,4,5 identities.** Six hard primes `p∈(10⁶,1.0022·10⁶)`, `20≤b<60`, `1≤j≤5`: 1200 direct levels. All of the following hold:
  * **Level checks.** `k≡3 (4)`, `4b<k<4b(j+1)`, `4x=p+k` and `gcd(x,k)=1` hold at every level.
  * **Reciprocity.** `(r/k)=(r/p)` holds in 3,651 cases (r an odd prime of x).
  * **Lifts with `−G` square.** For 791 coefficients G with `(−G/q)=1` at every `q|k`:
    * roots of (2) exist, and the root set equals `{c: k|1+4G((x/G)c)²}`;
    * 2,015 Type I lifts have credit `x` and debt `c`, `h` is integral, `(h,c)=1`, and `c²∤Gh` for `c>1`.
  * **Type II exclusion.** Checked exhaustively over all u mod k in all 547 cases with an inert `r|k`.
  * **CRT flips.** 724 orientation flips match the §5 translate formula up to sign.

  The toy uses small primes, not M-primes. It tests algebra, not asymptotics.

### 1.3 Not checked
* I did not re-prove COVER §1, MESH §4, SCALE §3 or HUB §§1–4; I only matched their interfaces.
* The GRH, prime-character and van der Corput inputs were checked at exponent level only, not to full rigor.
* I did not write out the Bonferroni transfer bookkeeping in §2 and §4 term by term.
* No asymptotic-scale test was done: the statements need `w` astronomically large.
* No priority check was done.

## 2. Challenges considered and resolved
* **Non-M primes of k in the binary space.** k has `O(log w)` typical primes outside M, and arbitrarily many atypically, so the rank target has dimension `ω(k)`, not `⌊ρw⌋`. Resolved: §4 never counts dimensions; it takes a union over the witness `f`, with the outside Euler product `L^{o(1)}`.
* **C in `∑τ(x)²≪YL^C`.** The 102-block argument gives C of order `2^{204}`, far above 200. This would break a Markov saving of only `L^{−200}`. Resolved: that C meets only the `x_out` Markov step, where the moment A is arbitrary. The M-side exceptions use `τ(x_out)≤L^{.002}` and the `L^{3+o(1)}` second moment of `2^{ω_M}`, and the real §3 Markov saving is superpolynomial anyway. The text is ambiguous here (F3).
* **Does HUB's arrival actually feed this level?** Yes. b divides x, and HUB allows the deletion. SWITCH correctly disclaims a third unrestricted minimum.
* **Is the D-uniformity sound?** Primes of `D≤L^{.84}` lie below M, so conditioning on digits mod D is independent of the M-events by CRT. §5 takes a union over D at cost `L^{.84}`. Sound.
* **Falsifiers.** The F1 screen is genuine. At an odd square p there is no inert prime, and in case 2 at f=1 the test `χ_p` becomes principal, so the rank estimate fails, as it should. The argument uses primality only through `χ_p` being nonprincipal and through gcds. Consistent with F3.

## 3. Required fixes (by location)
* **F1. §1, after (2): "If a prime r|k has (p/r)=−1, the same G cannot give … in any lift."** False as written for a general G: if `(−G/r)=−1`, Type II at r is not excluded. Say "a G with `−G` a square modulo r".
* **F2. §5, "the product F of m distinct M-primes".** m is defined only in §4. State `m=⌊ρw⌋`, and that on retained j the set F is the full M-part of k. This is what matches COVER §1's m variables.
* **F3. §3, divisor moments.**
  * State that `C` (all primes) is huge (of order `2^{204}` by the 102-block bound) and is used only against the arbitrary moment A in the `x_out` step.
  * State that the pair count for the profile and Markov exceptions uses `τ(x_out)≤L^{.002}` times the `L^{3+o(1)}` second moment of `2^{ω_M}`.
  * Record that the Markov saving is `L^{−Ω(w^{.1})}`. As written, "second moment" is ambiguous, and with the all-prime C the stated `L^{−200}` would not suffice.
* **F4. §4, sign exceptions.** The factor should be `∑_i binom(⌊100w⌋,i)·2^i≤L^{.0133}`, because freed columns lose their ½. The total stays ≤`L^{.014}`.
* **F5. §1 Theorem, "support condition".** Define it as G squarefree on the M-primes of x. Note that `ω_M(x)≤100w` on retained pairs because the z>100 tail is in §4's deletion; §5's union needs this to keep G at `p^{o(1)}`.
* **F6. §1 Theorem, "Earlier denominators and credit are released".** Undefined. Either define it (no retention of H, earlier denominators or slots) or delete it.
* **F7. §0 Label.**
  * Add the GRH pointer `[z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2`, as in HUB and SWAP.
  * Add the inputs the proof uses: quadratic reciprocity, Hensel, CRT, Erdős–Turán, Bonferroni, Stirling, Markov, Cauchy–Schwarz, the Chebyshev upper bound, MESH §4, SCALE §3, and COVER §1 for §5.
* **F8. §0 Result and Scope.**
  * Result should be one sentence (AGENTS §2).
  * Add "numerically vacuous", as in HUB. The `E` margin is `1.0·10^{−4}` in the L-exponent, and Markov needs `w^{.1}≳3·10⁵`.
* **F9 (optional). §2.** Note that `Pr(N<E/2)≪L^{−3.7}`, and that the dominant b-deletions are `L^{−.147}` (rank) and `L^{−.153}` (`ω_M(b)<.5w`). These explain the `.14`.

None of these changes the theorem. F1, F3 and F5 are needed for the proof to read correctly; the rest are form.
