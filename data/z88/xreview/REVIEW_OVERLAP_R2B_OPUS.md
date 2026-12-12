# Hostile cross-lab review R2b: z88 OVERLAP §§10–11 (Claude Opus)

**Assigned range:** `9db8749e3..e5a3d63c8`, a single commit e5a3d63c8. It changes `notes/z88/OVERLAP.md` (§0, the R2 scope fixes, new §§10–11) and adds `scripts/z88_overlap_chain.py`.
**Exact replay:** `git archive e5a3d63c8` of the chain, rank and wild scripts plus `data/z58/screens` into `/tmp/rov3`, run with `ulimit -v 2000000` (0.4 s). The output matches the note: one chain each at 11119687681 (B=39, 20→1), 3153419441929 and 927017569; four at 746711268909775849, the best being `(j=2, B=3143, 2358→1573→3, b₂=178184362609715)`; none at 1299601, 229849, 471241, 8089 or 322030801; panels 2/14, 5/30, 7/11.
**Independent replay:**
- My own chain code (sympy Legendre, no lane imports) reproduces every line above. It asserts at every step `(pb+1)/4=dV`, `V=Lb−u`, `χ(d)=χ(V)=−1`, and checks each exit by an exact `Fraction` Type I triple.
- The chain identities were verified symbolically.
- The twelve §11 table multiples were checked modulo random primes from the derived congruences (3000 trials, 0 failures).

## Verdict summary

| item | verdict |
|---|---|
| R2 scope fixes (R2-1, χ(11)=−1 in §8, replay line) | **Applied correctly**, and my R2 numbers are quoted accurately. R1b O1–O3 are still optional and unapplied. |
| §10 chain algebra (signs, positivity, decreasing ranks and endpoints, `V_j` formula, pairwise coprimality, distinct b) | **Correct.** |
| §10 supply (inverse arc, CRT split, Bourgain–Garaev Thm 8 application, sieve/Bonferroni, exponent bookkeeping) | **Correct.** BG hypotheses are met. One missing one-line justification (R2b-2). |
| §11 five-index lemma and both six-row tables | **Correct.** The derivations were redone by hand and machine-checked; the size bounds are verified. |
| Scope / §0 | **Required precision fix** on "almost all" (R2b-1). Otherwise accurate and honest (no ES claim, terminal rank `≍δB≫4q` acknowledged). |

**Overall: ACCEPT with one required wording fix (R2b-1).** No mathematical error found. Not an ES proof or disproof, and not claimed as one.

## 1. §10 algebra

With `X=(p+B)/4`, `u_j=B−2^j(B−α)`, `d_j=X/2^j`:
* `B|4u_jd_j+1`: `u_j≡2^jα`, `αp≡−1 (B)` ✓. `b_j=b_{j−1}−4d_j` ✓. `V_j=(pu_j+2^j)/B` is integral ✓.
* Symbolically: `(pb_j+1)/4=d_jV_j`, `V_j=p−2^j(p−V₀)`, `V_j=Lb_j−u_j`, `4u_jd_j=Bb_j−1` ✓.
* Arc `α/B∈1−1/D+[δ,2δ]/D` ⇒ `B−u_h=D(B−α)∈B(1−[δ,2δ])` ⇒ `u_h∈[δB,2δB]`; the `u_j` decrease while `u_{j−1}<B`; `V_h>0` ✓.
* Signs: `χ(X)=χ(B)=−1` (since `4X≡B (p)`), `χ(2)=+1` at p≡1 (8), and `χ(Y_j)=+1` from `4Y≡1` ⇒ `χ(V_j)=−1` ✓.
* Coprimality: `V_j−2^{j−i}V_i=p(1−2^{j−i})`, and the V are p-units (`V_j≡2^j/B (p)`), so common primes divide `2^{j−i}−1`, i.e. lie in S ✓.
* Distinct b: `b=pu/(LB)+u/L+1/B` with `u/(LB)` reduced (`(u,B)=1`; u odd for j≥1, and the j=0 denominator is odd). Unequal fractions give `p·|Δ|≥p/(DP)²=p^{.335−o(1)}`, against `|u/L+1/B−…|≤2P=2p^{.3325}` ✓. Equal fractions force L=L′, B=B′ ✓.
* F payment: `DF|X` ⇒ `f²|d_h` ⇒ `Fd_h|D²d_h²=X²` ✓. χ(F)=+1 ✓. `F|u_h` from `Dα≡(D−1)B (F)` with f>D prime ✓.

## 2. §10 supply (the analytic core)

* **Inverse arc.** Given `α≡α₀ (m)` and B mod m a unit, `k≡−α₀B^{−1} (m)` is unique in `[0,m)`. Then `z=(α+kB)/m∈(0,B)` is the least positive representative of `−1/(pm) mod B`, and `t:=(pmz+1)/B` is the least positive `B^{−1} mod pm`. Hence `z/B=t/(pm)−1/(pmB)` ✓. The converse is exact ✓. CRT: `t/(pm)≡\bar B\bar m/p+\bar B\bar p/m (mod 1)`. The second term is constant on fixed classes `x,y mod m`, and the first is `e_p(h\bar m\,\bar x\bar y)` with `h\bar m` a p-unit for `h≤p^{.01}` ✓.
* **Bourgain–Garaev Thm 8** (checked against `sources/lit2026/arxiv-1211.4184-…txt`, lines 279–300 and the proof at ll. 1955–1985). The hypotheses are `I₁=[1,N₁], I₂=[1,N₂]`, arbitrary weights with `|α_i|≤1`, and `gcd(a,p)=1`. Origin-based dyadic subranges, progression and sieve indicators, and the two sign-projector products are all admissible weights ✓.
  With `k₁=2, k₂=10`: `N₁^{1}/√p=p^{−.22}`, `√p/N₁²=p^{−.06}`; `N₂^{9}/√p=p^{−.0275}`, `√p/N₂^{10}=p^{−.025}`. The exponent is `1/(2k₁k₂)=1/40`, so the saving is `(.06+.025)/40=.002125` ✓, with constants and `(log p)^{O(1)}` fixed ✓.
* **Erdős–Turán** through `p^{.01}`: the `N/H₀` term is negligible against the main term, since `Dm/(δH₀)=p^{−.0089+o(1)}`. `m³` classes × BG gives (10) ✓. The `1/(pmB)` shift is absorbed by `±1/p` arcs ✓.
* **Pair supply.** `Q=4DW≤p^{.00008+o(1)}`, using `∏_{ℓ≤20h}ℓ=e^{O(h)}=p^{o(1)}`. Then `N≫P/Q²` ✓. Sieving (20h,h⁶] with a 21-term Bonferroni truncation: `∑1/ℓ→log 6`, and the truncation error is `≤2^{22}/22!` ✓. Burgess on progressions of length `≥p^{.2799}` gives both signs of x ✓. The union bound for S-primes above h⁶ is `O(h²/h⁶+h²Q/N_i)` ✓.
* **α prescriptions.** `α≡B−1/p` mod small odd ℓ ⇒ `V₀≡p` ⇒ `V_j≡p≢0` ✓. The forbidden residues `α≡B(1−2^{−j})−1/p` for `ℓ|V_j` are correct, and their number `ρ_ℓ=min(h+1,ord_ℓ2)` is independent of B ✓. The J-uniformity across B-classes needed for (10) holds ✓.
* **Bonferroni over S∩(20h,h⁶].** The next-term bound `(2eh/100h)^{100h}=o(e^{−5h})` ✓. Moduli: `m≤W(h⁶)^{100h}D≤p^{.000086+o(1)}≤p^{.00009}`, since `(h⁶)^{100h}≤p^{6·10^{−6}}` ✓. Number of terms `≤(h²)^{100h+1}≤p^{.00001}` ✓.
  Exponents: error `≤P·p^{.00001+.00027−.002125}=Pp^{−.001845}` ✓. Main `≥Pδe^{−5h}/(16D³W³)=Pp^{−.00124−o(1)}` ✓. Distinct B: `÷τ(B)=p^{o(1)}` gives `p^{.33126−o(1)}≥p^{.3312}` ✓.
* **R2b-2 (optional, rigor).** "`∑ρ_ℓ/ℓ≤2h`" is asserted without proof, and the naive bound (all primes of S just above 20h) gives only `≍h²/log h`. It is true. `S∩(20h,∞)` has at most `h(h+1)/(2log₂20h)` primes, because they divide `∏_{k≤h}(2^k−1)<2^{h(h+1)/2}`. The reciprocal sum of that many distinct primes above 20h is at most the sum over the first that-many primes above 20h. That sum is `log(log(h²)/log(20h))+o(1)=log 2+o(1)` by Mertens/PNT. With `ρ_ℓ≤h+1` this gives `∑ρ_ℓ/ℓ≤(log 2+o(1))(h+1)≤2h`. Add this line.

## 3. §11 checks

* `V=Lb−u`, `4ud=Bb−1`, `4dV=pb+1` ✓. `(u,V)=1`, since a common prime divides L and u is odd ✓.
* `(u_i,u_j)|2^{j−i}−1`, from `2^{j−i}u_i−u_j=B(2^{j−i}−1)` and `(u_i,B)=1` ✓.
* Six-index lemma: `u≥δB≥p^{.3315}/5`, so `(u,d)≥p^{.1715−o(1)}`. The lcm of six pairwise-almost-coprime divisors of X is `≥p^{1.029}/D^{15}>X` ✓.
* Payment keeping b: valuations show `AE|dV` for `d″/(dV)=A/E` reduced with `d″|(dV)²`, and `4dV≡1 (b)` ⇒ `nA+E≡0` ✓. The global minimizer is included only *if it uses this b*, and `4q<p^{.16}` by Burgess–Vinogradov ✓.
* V-table: all six congruences, bounds and multiples re-derived. For example, the A-row has `nur≡Ct`, `nur>Ct ⇒ r≥b/(nu) ⇒ et<nBC/4 ⇒ b|4et²+n`. The modular check passed for all twelve. Equality cases give `u|nd`, which nonexceptionality (`u/(u,d)>p^{.16}≥n`) rules out ✓. Signed multiples are nonzero since `u>nC` ✓.
  Sizes `≪n²B²C⁴≤p^{.997}` (n≤p^{.16}, C≤p^{.003}) and `≤p^{.985}` (n=1, C≤p^{.08}), against `b≥δp/D=p^{.999−o(1)}` ✓.
* d-table ✓. The vanishing claims are terse but right. Dividing `et²=nuC` by `ert=VC` gives `tV=nur`, so `u|t`; t is a divisor of VC with (u,V)=1, so `u|C`. Dividing `ner²=uC` gives `nrV=ut`, so `u|nC`. In both cases this contradicts `u/(u,d)>n` with `C|d`. (A size argument also works: `et²<4n²L²C²<u`.) Optional: spell out the division by `ert`.
* Common-part remark: the gcds `(V_j,X)` are pairwise coprime divisors of X, so at most 1000 exceed `p^{.001}`, and `p^{.003}/p^{.001}=p^{.002}` ✓.

## 4. Scope

* **R2b-1 (required, precision).** §0 says "on almost all of those right endpoints", and §11 "every nonexceptional index". The exceptional set is **up to six indices per chain** (≤5 with j≥1, plus possibly j=0), out of `h+1`, and `h=⌊10^{−8}log p/log log p⌋`. So h≥1 needs `log p≳2.2·10⁹`, and h≥7 needs `log p≳1.65·10¹⁰`. "Almost all" is only asymptotically meaningful, and the chain is empty or trivial for every computationally accessible p. State "all but at most six of the h+1 endpoints of each chain", and add one sentence that the regime is astronomically large. The same statement holds for any *fixed* h at `p≫_h 1`, so h(p) only buys slow growth.
* Other scope statements are accurate:
  * the rank drops are on selected rows, not a decrease in the global upper bound;
  * the terminal rank `≍δB≫4q`;
  * no continuation past F;
  * V-coprimality holds within a chain only;
  * the finite controls are not onset estimates.
* The label "rel. Burgess, Mertens, Bourgain–Garaev Thm 8" should also mention PNT, for the R2b-2 line and the S-count. ET and Bonferroni are elementary.
* Triage: unchanged at NULL for ES / METHOD-CX §5 seems right. §§10–11 are a fixed-p structural theorem about partial payments (B6 scope); no STATUS row.

## 5. Not checked

* The internal proof of BG Thm 8, beyond reading its statement and the final Hölder step.
* Literature priority of the chain construction.
* Whether §11's thresholds are close to optimal.
* EXTRACT §§9–10, beyond the definitions used here.
* No small-p test of §11 is meaningful: its inequalities are asymptotic, and only the congruence algebra was machine-checked.
