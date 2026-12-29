# REVIEW_KIT_OPUSB — independent hostile cross-lab review of z132 KIT at `99b57a0c9`

Reviewer: Claude Opus (side agent z132-rkitb). Object: `notes/z132/KIT.md` at `99b57a0c9` (the only file changed in
`471e59584..99b57a0c9`; no scripts or data were added). Inputs I compared against: CUT at `31da71e96` (§§0–5),
PRIMITIVE §1 at `471e59584`, and the CHARGE §3 lock statement at `471e59584`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. The fixes are about quantifiers, scope and
labels, mainly in §0. Triage NULL is appropriate; STATUS delta none is appropriate. I found **no CLAIMED proof of ES and
no major flaw**.

## 1. What was checked, line by line

### §1 (banks versus diffuse; CUT re-run at `Z=w^1.2`)
* **Parameter inequalities.** I checked each stated inequality with `Z=w^1.2`, `T=e^Z`, `U=e^{w^{5/4}}`, `K=⌊√w⌋`:
  * `log(RP)≤4·10¹⁰Z(log Z)²=o(w^{1.25})`;
  * `l+Z=O(T)`;
  * `K≥10⁵ log Z`;
  * `w₁=l^.05/2≥Z(log Z)³`;
  * `4suRP≤U⁴`, since `su≤T⁴=e^{4w^{1.2}}`;
  * `l′=log(Xsu)=(1+o(1))l`;
  * `m₀=e^{−O(√w)}=T^{−o(1)}`, so the Chebyshev exception rate is `1/(Sm₀)=T^{−2+o(1)}≤T^{−1.98}`;
  * off-diagonal second-moment errors: `S²U^{−A}=e^{4w^{1.2}−Aw^{1.25}}` is still negligible;
  * the E-test dyad count is `O(l+Z)≤T`;
  * PRIMITIVE §1 needs only `K≥10⁵log Z` and `r_i≥e^{Z(log Z)³}` and is uniform in Z, which I confirmed in its text. Its
    original use had `T=log p`, which is larger, so the intermediate `T=e^{w^{1.2}}` is not outside its design.
  * The deletion costs satisfy `T^{−1.98}=o(1/(l n))` because `T^{.98}≫l`. The costs `T^{−8}` and `T^{−100}` are likewise
    fine.
  * Distinct b in the diffuse case: `≫|Ω|/(ln)=X^{1−o(1)}`. ✓
* **Incidence bookkeeping.**
  * Retaining only the q that pass the discrepancy test and the t test still gives `≫|Ω|/l`, as in CUT's own proof of (5).
  * Per-q upper bound: there are `2^{J+1}` roots, the normalized interval length `X/(Rm)` lies in `[1/(64R),1/(32R))`, and
    the discrepancy is `e^{−10⁷Z log Z}=o(1/R)`. So `O(2^J/R)` b per q.
  * `|Ω|/l≍N2^J/R`, using `N≍X/(Pl)`.
  * Chunking at b with `I_b≥n` keeps at least `I_b/2`. So (1) holds with `D=C2^J/R`, and `W≤ND` gives `ρ≍1`.
  * Banks at a common b are disjoint.
  * The count `X^{.999−o(1)}` follows from `I_b=O(L/l)`.
  * No mean-multiplicity deletion is used, as the note says.
* **Not re-verified:** the WIDE §§1–3, §7 / CORREL §6 / Hughes-internal machinery at the new T (§3 of CUT), beyond the
  displayed exponent bookkeeping above. KIT asserts "unchanged margins" in compressed form. I agree at the level of every
  inequality CUT exposes, but nobody has re-derived the inherited proof at this T. This affects **only** the diffuse
  alternative.

### §2 (rough earlier arrivals)
* **Scales.**
  * `log P′=J′(2w+O(1))=(.02+o(1))V`.
  * Supply: there are ≫`l²/w` primes in `(l²,2l²]` with `(2/r)=−1`, against `J′≤10⁶l`. For each such r exactly one
    `g′∈{1,2}` splits `−pg′`, since `(−2p/r)=−(−p/r)`. ✓
* **GRH error.** `(P′+8L³²)L²/√Q′`: `P′L²≤e^{.021V}`, `L^{34}≤e^{.017V}` (from `V≥2l`), `√Q′≈e^{.49V}`. So the bound
  `≤e^{−.4V}` holds. ✓
* **The t test.** It depends only on `m′=P′q′`, not on B′, so intersecting with the root sieve is legitimate. Since
  `t>2l²`, we have `t∤P′`. A factor `r|P′` of `(t+1)/4` gives `m′≡0≢−1 mod r`, so it needs no exclusion. ✓
* **Lock interface.**
  * `4B′<8Y<H′≤16Y+1/4`. Since `V=o(L)`, everything is `p^{o(1)}` and `k=p^{1−o(1)}`.
  * The second-level algebra of CUT §1 does not need `4g′|B′`. I checked this independently: integrality and `k≡3 mod 4`
    use only `m′≡−1 mod 4g′` and `p≡1 mod 8`, and `(V,B′)=1` follows from `B′<p`.
* **Discrepancy.**
  * The CRT factor at `r|P′` averages `cos(2π h e_r s_r d^{−1}/r)`, with `e_r=((P′/r)q′)^{−1}`, which is uniform on units
    when `r∤h`. Its second moment is `(1−1/(r−1))/2<1/2`.
  * At most `5·10^{−4}V/w²=o(J′)` primes of `P′` divide `h≤Z₀^{1000}`.
  * The exponent is tight but correct: `2^{−J′/2}=e^{−.003466V/w}<Z₀^{−3000}=e^{−.003V/w}`. The true `E|cos|=2/π` gives
    `e^{−.00452V/w}`, a wider margin than the note uses.
  * Erdős–Turán gives mean `O(Z₀^{−999})`.
  * Markov plus a union over `d≤Z₀^{100}` leaves a failure fraction of `Z₀^{−399}`. ✓
* **Sieve.** Level `Z₀^{100}` with sifting limit `Z₀`, so `s=100`. Densities are `1/r`; the remainder is
  `O(D′Z₀^{−400})`; `V(Z₀)≫1/log Z₀≫1/l`, since `log Z₀≤100l`. ✓
* **Bound (2).** It uses the single-d mean before any restriction, and the denominator is the retained pair count
  `≫N′D′/l`. Primes q′ dividing d, and d sharing a prime with P′, are correctly excluded. ✓
* **Distinct count.** `YD′/(P′Ll)`, with q′-multiplicity `O(L/V)`. ✓ The note correctly warns that μ is not uniform on
  distinct B′.

### §3 (inequality (3))
* I rederived the identity `LHS=(N/W)tr(AC)`, using `|A_i|=n`, `avg=√(N/n)⟨u_χ,a_i⟩`, and `W/n` banks.
* `‖A‖op≤D` by Cauchy and overlap.
* `trA²≤‖A‖tr A=DW/n≤ND²/n`.
* Distinct primitive characters have a nonprincipal ratio modulo the lcm.
* Under GRH, primes in `(Q,2Q]` give `≪√Q l⁶`, hence `≪l^{6.5}/√N≤l⁹/√N`. The imprimitive-character correction is
  `O(l³)` primes, which is negligible; the note's "allow zeros" covers it implicitly.
* `trC²≤δ+l^{18}/N`.
* Hilbert–Schmidt then gives (3), with room to spare (`l^9` against the stated `l^{10}`). ✓

### §4 (small quotients, coverage, (6))
* **Scale.** `V=10⁸lw` gives `Z₀=X^{100}`. So `Ω(B′)≤10⁶w` (the note's `2·10⁶w` is slack). Bank primes `q≤64X<Z₀` are
  coprime to B′.
* **Character count.** `#{χ: ord≤K₀}≤∑_{e≤K₀}e^k≤K₀^{1+k}`. Then `K₀^{1+2·10⁶w}≤n^{.1}`, which needs `w^{.1}≳2·10⁷`
  (`ln w≥169`).
* **Atoms.** A nonprincipal χ mod B′ has conductor `d|B′`, `d>Z₀`, `d≤2Y≤e^{l³}`. Atoms are at most
  `μ{d|B′}≪l/Z₀` by (2). ✓
* **Union bound.** `(3)`+Markov gives `n^{.1}·l^{10}/√n=o(1)`, since `n=e^{w^{1.2}}≫l^{25}`. ✓
* **Coverage.**
  * The odd-subset Fourier coefficient is `∏(1+z)/2−∏(1−z)/2`, and `|(1±z)/2|²=(1±Re z)/2`.
  * The bound is `≤2e^{−n/(4w⁴)}`.
  * Characters of a quotient of order `≤K₀` have order `≤K₀`.
  * `m≡−1 mod 4g`: every bank q is in the class `−P^{−1}` and `(ℤ/4g)^×` has exponent 2.
  * `P∏q|F_i`, since the primes are distinct and `q∤P`.
  * `log m=O(nl)=o(L)`. ✓
* **Full-group hit.** `m≡−1 mod B′` and `mod 4` give `4B′|m+1`. `g|H` holds. At the appended level, CHARGE §3's `D=(U,x/g)`
  equals `H/g` because `(V,b)=1`, so the debt is `b_i`. And `H≥B′≥Y>2X>b_i`. ✓
* **(6).** Failure means `∑_{χ≠1}|coef|≥1`, so `max|coef|≥1/(2Y)`, so `min_ε∑(1−εReχ)≤4log(4Y)`. Any such χ has order
  `>K₀`, because `nw^{−4}/4>log 4Y`.
* **Power bound.** `1−Re z^j=|1−z^j|²/2≤j²|1−z|²/2`. ✓

## 2. Independent replays (scratch `mktemp -d`, `uv run --offline --no-project`, `ulimit -v 2000000`, each <90 s)
* **Constants.** `ln2/200=0.0034657>0.003`. The §1 margin `4·10¹⁰(1.2 ln w)²<w^{.05}` first holds at `ln w=761`. The §4
  character-count condition holds from `ln w=169`.
* **Telescoping.** `1−Re((εz)^j)≤j²(1−Re εz)`: 0 violations in 20,000 random trials (`j≤50`).
* **Odd-subset Fourier identity and bound**, in 300 toy groups `(ℤ/B)^×` (B a prime `<200`; banks of 3–9 primes; random
  P), over all nonprincipal characters:
  * 0 failures of the identity, which I checked against direct enumeration of the odd subsets;
  * 0 failures of the `2exp(−¼min_ε∑(1−εRe))` bound;
  * 0 failures of the coverage criterion (`∑|coef|<1` implies every unit is hit).
* **Cosine products.** The mean of `∏|cos(2πa_r/r)|` over J=4, 8, 12 uniform units matched `(2/π)^J` and stayed below
  `2^{−J/2}`.
* **(3) Hilbert–Schmidt step.** Toy: 978 primes in `(4000,8000]`, 6 bank families with `n∈{8,16}` and `D∈{1,2,4}`, 60
  Legendre characters modulo distinct primes. In every case LHS was at most `(N/W)√(DW/n)√(trC²)`.
  `trC²` was computed exactly from the Gram matrix.
* **Appended-level algebra (§4).** 28,234 toy instances: hard p in `[10⁵,4·10⁵)`, `g∈{1,2}`, `b<60`, `m|F` with
  `m≡−1 mod 4g`, odd `B′>b` with `B′|H`. In every one, `k₁` is integral and `≡3 mod 4`, `x₁=HV`, `mV=p+Hb²/g`, `(V,b)=1`,
  `D=H/g`, the debt is b, and `m≡−1 mod 4gB′`. These are identities only. I did not check minimality or the
  CHARGE (2) inequalities, which need asymptotic sizes.
* **§2-shaped toy supply.** p≡1 mod 840, P′ a product of 4 small split primes. No B′ was divisible by a prime of P′ or by
  q′. `d·μ{d|B′}` was ≈1 for small d coprime to P′ and 0 otherwise (small sample: 72 and 21 pairs).

**Not checked:**
* the WIDE/CORREL/Hughes internals at the new T (diffuse branch only);
* the CHARGE §3 lock proof, of which I used only the stated interface;
* DENSE §2's reciprocal t-mass;
* GRH inputs and external formalizations;
* priority;
* any asymptotic-range numerics.

## 3. Critique and challenges

1. **§0's Result omits the almost-all quantifier (required).** "the large-prime banks simultaneously cover every quotient
   … on actual earlier arrivals" reads as if it holds for all banks and arrivals. §4 proves it only for a `1−o(1)` share
   of pairs `(B′,i)` under the product law `μ⊗(|A_i|/W)`, and μ is not uniform on distinct debts.
   * State both facts in §0.
   * Change "one subset per quotient" to "one subset S for each quotient and each target class".
2. **"Earlier arrival" is suggestive (required clarification in §0 or §4).** B′ is the debt of a *separate* locked
   first arrow `H′→B′` at other levels. Nothing links B′ to `b_i` unless the full-group hit occurs, and that is exactly what
   is open. Say "independently supplied larger locked debts" or similar once, so that a STATUS reader does not read it as
   a chain.
3. **Label precision (required).** §1 is not an application of CUT's statements. It is a re-run of CUT §§2–4's *proofs* at
   `Z=w^{1.2}`. Say "relative to the proofs of CUT §§2–4 at modified parameters". Note that the Hughes-dependent CUT §3
   margins at the new T were asserted, not re-derived or separately reviewed. The diffuse alternative inherits that.
4. **(6) needs its hypothesis restated (minor).** Write "at a pair satisfying (4), if no product (5) is `≡−1 mod B′`, then
   some χ … and some ε=ε(χ) satisfy (6)".
5. **Onset (minor).** "Numerically vacuous" is correct. Give the number: the §1 margin needs `ln w≳761`, i.e.
   `w≳e^{761}`.
6. **Weak threshold in (4) (remark only).** (3)+Markov actually give `|avg|≤1/2`, or even `≤n^{−1/8}`, with the same
   union bound. The `1−w^{−4}` is cosmetic and the conclusions are unchanged. Likewise any single prescribed quotient of
   order `≤n^{.1}` per B′ is covered via the "list" clause. The note almost says this, but stating the sharper form makes
   the real bottleneck clearer: there are about `Y` characters against `√n` saving, and `log Y=10⁸lw≫w^{1.2}=log n`.
7. **Notation overloads (minor).**
   * D is both the §1 overlap bound and CUT's square bank D, which lives inside R.
   * V is both `log Y` here and CUT §1's cofactor `x₁/H`, which §4 reuses implicitly.
   * `ln` means `l·n`.

   Rename the overlap bound (e.g. `D_ov`) and avoid the bare `ln`.
8. **Substance (no fix).** The actual gain is modest. KIT replaces CUT §5's collision/Kneser budget, which failed against
   sparse arrival sets, with a character large sieve that charges atoms via rough conductors. That works for any
   `≤n^{.1}` characters per B′. The full-group step needs to control the maximum over about `Y` characters of order
   `>K₀`, and these may be chosen adversarially per `(i,B′)`. Neither (3) nor orthogonality (the mean of `|avg|²` over all
   χ mod B′ is exactly `1/n`) excludes one biased χ. The note says this honestly. I agree that this is a new obstruction
   form, "bank primes concentrated near a coset of a large-order kernel", and not progress on MICRO §5's tied payment
   test. NULL is right.

## 4. Required fixes by location
* **§0 Result:** add the `1−o(1)` product-law quantifier and the non-uniformity of μ; change to "one S per (quotient,
  class)". (Fix 1)
* **§0 Result or Scope, or §4 heading:** clarify that B′ is not chained to `b_i`. (Fix 2)
* **§0 Label:** "relative to the proofs of CUT §§2–4 re-run at `Z=w^{1.2}`"; flag that the Hughes-dependent margins at the
  new T are unreviewed. (Fix 3)
* **§4 (6):** restate the hypothesis "at a pair satisfying (4)" and `ε=ε(χ)`. (Fix 4)
* **Optional:** onset number in §0 (Fix 5); sharper (4) remark (Fix 6); rename the overlap D (Fix 7).
* **§0 Review line:** record this review.

Triage: **NULL**, agreed. STATUS delta: none, agreed. No master-file errors were found.
