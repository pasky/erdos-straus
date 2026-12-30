# Hostile cross-lab review B — z133 DIRECT §6 at `68806a906` (Opus)

Target: `notes/z133/DIRECT.md` at `68806a906`. `git diff fd1fde549..68806a906` touches only this note (+53/−1): §0 (new
"Result §6", extended Label) and the new §6 (§§6, 6.1, 6.2). There are no scripts or data. §§1–5 were reviewed at `fd1fde549`
in [REVIEW_DIRECT_OPUS](REVIEW_DIRECT_OPUS.md). They are re-audited here only where §6 imports them: the §1 transfer for the
new labels and the §2 parity transform.
Compared against: TENSOR at `4fa180a40` (§§7–9; §10 at `f0cc18dc8` for context), KIT §1 and CUT §2 (definition of P,
J, the tag dyad and the g pigeonhole), and REVIEW_TENSOR_OPUSB (which covers TENSOR §§7–8 at `2d8dfd6de` only).
Reviewer: Claude Opus. Read-only on the work.

## Verdict: **ACCEPT-WITH-FIXES** — triage **NULL**, STATUS delta none (agreed)

I found no mathematical error in §6, relative to the stated inputs. The new idea is sound and it is the right fix for the
TENSOR §9 residual. The tags are drawn **before** the bank and before B. Biased characters are removed by a
Bessel/Gram bound. The few that remain are excluded by conditioning B away from ≤16 fixed primes. Even tag subsets then
fill every unit class modulo any small `d_*|B`. This removes TENSOR §9's unproved "the reserve covers `d_*`" condition. The
open hypothesis is weakened from TENSOR §8's "μ{I≤Z^.1}≫1" to "μ{I≤n^{1−δ}} ≥ n^{−δ/2}". That is genuine conditional
progress. The one structural caveat is that **§6 rests entirely on TENSOR §9 at `4fa180a40`, which has had no hostile
review.** The note does not say so. Nothing here is a proof of ES or a CLAIMED result, so no alert was sent.

## 1. What was checked

### 1.1 Variable P tags (§6 preamble, §6.1)
* **Admissibility at the KIT destination.** CUT §2 takes "a product P of J distinct primes `r∈(Z³⁰,2Z³⁰]` split for
  `−pg`", with `J=⌈10⁹Z log Z⌉` and `Z=Z_KIT=w^1.2`. The pigeonhole there is on `(2/r)=−1`. DIRECT's `a=w^1.2`,
  `j₀=J` and `R=a^30` match ✓. P is chosen freely **before** the dichotomy in CUT/KIT. The proof uses only the split
  condition, the count and the dyad: equidistribution mod P, the automatic exclusions at P and `R_CUT=4gD²E` coprime to P
  (the D and E dyads `w^24`, `w^48` are disjoint from `w^36`). So a P chosen at random within these constraints is
  admissible ✓. The restriction to `r≡3 mod 8` is a sub-case of `(2/r)=−1`.
* **The g pigeonhole.** At `r≡3 (8)` we have `(−1/r)=(2/r)=−1`. So `(−2p/r)=(p/r)=−(−p/r)`, and exactly one of `−p,−2p`
  is a QR ✓. This was checked numerically for 5 hard p and all `r≡3 (8)` below 3000 (0 failures, §2).
* **Labels (8).** Every q in A lies in one class mod 4g, and units mod 4 and mod 8 square to 1. So `∏_S q≡q₁` for odd |S|.
  With |E| even and every `r≡3 (8)`, `∏_E r≡1 (8)` and `P_var≡1`, hence `m≡P_fix q₁≡P q₁≡−1 (4g)` ✓. Because
  `P∏_A q | b²+4pg` (distinct primes, `q>X^.9>r`), every such m divides `b²+4pg` ✓.
* **§1 transfer with sub-product labels.** The algebra in §1 uses only that m is odd, `m|b²+4pg`, `m≡−1 (4g)`, `4g|b`
  and `k=p^{1−o(1)}`. All of these hold for (8): `m≥q>X^.9`, and `log m=O(nl)` as before. Replayed by script (§2) on
  2895 instances `(p,g,b,m)` with m ranging over **all** odd divisors `≡−1 (4g)` of `b²+4pg`, not only full-P products.
  Each instance checks integrality of k, `k≡3 (4)`, `x=HI`, `mI=p+(H/g)b²`, `(I,b)=1`, `k|p+4gu²` and credit/debt
  `=(H,b)` ✓.
* **Tag and other ranges.** The tags `≤2w^36` lie below `Z=exp(w^1.1)`, so they are units modulo every Z-rough B. They are
  disjoint from P₀'s `(w^40,2w^40]` ✓.

### 1.2 Bias, Gram/Bessel and ℰ (§6.1)
* **Near-orthogonality.** For distinct primitive `ψ,ψ′∈𝒟`, `ψψ̄′` is nonprincipal modulo the odd lcm, and stays so after
  twisting by any character mod 8. GRH at length R with `log(dd′R)=O(a)` gives relative error `≈a^{17}log a/a^{30}→0`,
  uniformly ✓. Every tag is coprime to every conductor (`r<Z<` the conductor primes), so the vectors are exact unit
  vectors ✓. The note rightly avoids any estimate at conductor ≍p on this short interval: C is defined by `χ_{−pg}`, and
  that is exactly where the bias can come from.
* **Count of exceptional characters.** With K vectors, the Gram bound is `1+(K−1)o(1)`, and `Σ|⟨1_C,ψ_i⟩|²>Kc²/4` needs
  `K<4(1+o(1))/c≤8+o(1)`. So the "at most 16" is true but loose (it could say 8) ✓. Powers and other characters of one
  biased family are each listed, and each gets its own ℰ prime. A character inducing modulo `d|B` has conductor dividing B,
  so `B∤ℰ` excludes all of them ✓.
* **Hoeffding and the union bound.** A deviation `>1/4` in modulus forces a deviation `≥1/(4√2)` in the real or the
  imaginary part, which gives `≤4exp(−j₀/64)` ✓. There are at most `Σ_{f≤n^55}φ(f)≤n^110` characters, and
  `j₀/log n≍10⁹ log a→∞` ✓. Collisions among the draws cost `j₀²/|C|`, with `|C|≫R/log R=a^{30}/log a` ✓.
* **Even-subset coverage.** The even-subset transform is `∏(1+χ)/2+∏(1−χ)/2` (identity replayed, §2). It is `1` at the
  principal character, and at a nonprincipal one it is `≤2exp(−k(1−3/4)/4)=2exp(−k/16)` by `|(1±z)/2|≤exp(−(1∓Re z)/4)`
  (replayed). Summed over `φ(d)<n^55` characters this is `<1` because `j₀/16≫55 log n` ✓. Non-squarefree `d_*` (the
  squarefull part is `≤n^5` in TENSOR §9) needs nothing extra ✓.

### 1.3 Subgroup interface with TENSOR §9 (§6.2)
* **What TENSOR §9 supplies.** I checked the structure of TENSOR §9 at `4fa180a40` as far as DIRECT uses it:
  * Kneser forces `|H|>4v/J`.
  * At most `J/4` blocks have `|C_jH|≥2|H|`.
  * The monotonicity `∏s_i/lcm(s_i)≤∏(z_i−1)/lcm(z_i−1)` (I verified it: `Σv_ℓ−max v_ℓ` is monotone).
  * The annihilator half-measure argument gives an inactive coordinate.
  * In the recursion order (deepest reservoir first, each later reservoir fixed modulo `d_{k+1}`), the final residue mod
    `d_*` is `c·r(S₀)`, so the "entire inverse image of a translate" form is correct ✓.
  * Budget: the reserve `n/3` plus `4V·J·h≈0.4n` primes is less than n ✓.
* **The step DIRECT adds.** `{q_*}` is an odd reserve subset, so `c q_*` lies in the translate. E is chosen modulo
  `d_*` by §6.1, then S modulo B. Tags and bank primes are disjoint, so this is a single subset and not a product of two
  subsets on shared primes ✓. TENSOR §10 (`f0cc18dc8`) explicitly does not apply to this variable-tag form ✓.
* **Not audited.** I did not re-derive TENSOR §9's analytic exception counts: the block-collision divisor count, the
  small-index Kummer test with the extension of (4) to `s_i>2U_i^.25`, the composite-conductor Rankin count, or the
  `∏(z−1)/lcm` deletion. These are where any error in §6 would sit.

### 1.4 Quantitative claims
* **(9).** The cost is `n^{1−δ}·Y n^{−1+o(1)}·P₀l²/(YD₀)`. Here
  `log(P₀/D₀)≤10⁵w^{1.1}·40 log w=o(w^{1.2})=o(log n)`, but only once roughly `w^{.1}>4·10⁶ log w`. So the bound is
  `n^{−δ+o(1)}` ✓, with an absurd onset (no effective onset is claimed).
* **Conditioning μ.** The conditioned total is `(1−o(1))` times the supply ✓. With `n^{δ/3}` banks the union is
  `n^{−2δ/3+o(1)}<n^{−δ/2}` ✓. `B/b>X²/(2X)` ✓.
* **(10).** At the single `d=z∈(Z,n^55]` (beyond the `Z^100` sieve range), the Erdős–Turán/CRT argument of TENSOR §8 goes
  through unchanged:
  * frequencies up to `Z^1000` meet only `o(J′)` primes of P₀;
  * `z^{−1}` permutes the root classes mod each `r_j`;
  * `z<q′`.

  The proper bound is `l(1/z+Z^{−500})`, using TENSOR §8's `Z^{−500}` discrepancy at the new scale. The note's `Z^{−900}`
  is carried over from TENSOR §1's old law. This is harmless, since only `o(1)` is used, but it should be corrected.
  The Markov-excluded q′ cost a relative `Z^{−499}` ✓.
* **Materiality.** `l/Z≫n^{−δ}`, so the conditioning really is needed, as the note says ✓.

## 2. Replays (one process, `ulimit -v 2000000`, `timeout 45`, `mktemp -d`; under 10 s)
One script, `uv run --with sympy`. Results:
* (a) exactly one of `−p,−2p` is a QR at `r≡3 (8)`: 0 failures, 5 hard p, all r below 3000;
* (b) the even-subset transform identity and `|(1±z)/2|≤exp(−(1∓Re z)/4)`: 200 random cases;
* (d) the §1 lift for arbitrary sub-product labels: 2895 cases, all assertions pass.

Not run: anything asymptotic. The §6 estimates have no meaningful toy scale: `w^{.1}>4·10⁶ log w` is never reached
numerically.

## 3. Critique and debate
1. **Unreviewed foundation (main caveat).** DIRECT §6's Label names TENSOR §§7–9 at `4fa180a40`. But TENSOR §9 has
   `Review: none`, and REVIEW_TENSOR_OPUSB stops at §8. §6 is therefore only as good as an unreviewed §9 whose analytic
   counts are new: (4) beyond `2U^.25`, the composite Rankin count, the `n^{o(1)}` divisor count for composite v. This
   must be stated in the note, and any export of §6 must be gated on a hostile review of TENSOR §9.
2. **The remaining hypothesis.** By Markov, (9) already gives a bridge if the incidence-weighted mean multiplicity
   satisfies `E_μ[I]=Σ_B I(B)²/Σ_B I(B) ≤ ½n^{1−δ}`. Heuristically `E_μ[I]=O(1)`: the pairs `q₁≠q₂` have expected
   coincidence count of the same order as the first moment. Proving it means counting `B≤Y` with `P₀q₁q₂|B²+4pg′`, which
   is root equidistribution for `x²≡−4pg′` modulo `m≍Y²/P₀`. The discriminant is `≍p`, astronomically larger than the
   modulus range. That is again the p-dependence/B2 wall, not a new gap (Assessment). It would sharpen the open item to
   state this second-moment form next to the threshold form.
3. **Is §6 a strict improvement?** Yes, relative to TENSOR §§8–9. The cap rises from `Z^.1=exp(.1w^{1.1})` to `n^{1−δ}`,
   the required mass drops from `≫1` to `n^{−δ/2}`, and the reserve-coverage proviso is gone. The cost is a specially
   chosen P and the ℰ-conditioning. Both are legitimate and made before A and B.
4. **Why the tags are needed.** Bank primes are KIT-adversarial and can sit in a coset modulo small `d_*` (cf. TENSOR §10
   for the fixed-P form). Random tags fixed before the dichotomy, together with Bessel over a p-independent character
   family, are the essential trick. I see no way for the bank to correlate with the tags beyond what ℰ already removes.

## 4. Required fixes (by location)
1. **§0 Label and Review:** state that §6 is relative to TENSOR §9 at `4fa180a40`, which is **unreviewed**. Cite this
   review and REVIEW_DIRECT_OPUS.
2. **§0 Scope:** "Not simultaneous in the banks" holds for §§1–5. §6 *is* simultaneous for at most `n^{δ/3}` banks under
   its hypothesis. Say so.
3. **§0 Result §6:** "covers any one prescribed class" should read "covers every unit class mod B (each with its own E,S)".
   That is what (9) states.
4. **§6 preamble:** "KIT §1's concentrated case" should be "KIT §1's **banks** outcome" ("concentrated" is CUT's word).
   "These are KIT's destination parameters" should name them as `a=Z_KIT`, `j₀=J_CUT`, and `R=a^30` = the CUT tag-dyad
   endpoint, **not** CUT's `R=4gD²E`. Flag the clash with §3's `R=J₁^100`.
5. **§6 Claim, after (9):** write the mass hypothesis as a formula, `μ{I(B)≤n^{1−δ}}≥n^{−δ/2}` with μ conditioned on
   `B∤ℰ`. Optionally add the Markov sufficient condition `E_μ[I]≤½n^{1−δ}` (§3.2).
6. **(10):** `Z^{−900}` should be `Z^{−500}` (TENSOR §8's discrepancy at these scales), or just `o(1)`.
7. **§6.1 (optional):** "at most 16" can be "at most 8" with `c≥1/2`.

## 5. Triage
NULL (a conditional full-group bridge at multiplicity `n^{1−δ}`; open low-multiplicity mass). STATUS delta: none. At
export, the FRONTIER §7 open item on the low-multiplicity hypothesis may be **rewritten in place** to quote DIRECT §6's
weaker sufficient hypothesis, but only after TENSOR §9 is reviewed. No falsifier exposure: §6 makes no finite
predictions, and the §1 screens F1–F4 carry over. No priority claim.
