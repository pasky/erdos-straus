# Hostile cross-lab review — z133 DIRECT at `fd1fde549` (Opus)

Target: `notes/z133/DIRECT.md` at `fd1fde549`. `git diff 64dabdfcc..fd1fde549` touches only this note (+120 lines, no scripts or data).
Compared with: TENSOR at `2d8dfd6de` (§§7–8), KIT at `64dabdfcc` (§§1–2, 7.2), CUT §2 (definition of P).
Reviewer: Claude Opus (other lab than the Astra author). Read-only on the work, with independent hand checks plus two small toy scripts (§5).

## Verdict: **ACCEPT-WITH-FIXES** — triage **NULL**, STATUS delta none (agreed)

I found no mathematical error in the main deductions. The ambient theorem (§§1–4: full-group coverage for each bank outside
`(YD₀/P₀)exp(−w^1.035)` receivers) checks out line by line, relative to the stated GRH/ERH and Hecke explicit-formula inputs.
So do the bridge algebra (§1) and the multiplicity alternative (§5). The required fixes are about scope and form, plus one
missing comparison: DIRECT's §5 output is of the **same type as TENSOR §8 (9)** at `2d8dfd6de`, and asymptotically **weaker**
in both parameters. Its distinct value is a proof that avoids TENSOR §3's degree-linear explicit formula. Nothing here is a
claimed proof of ES. No alert was needed.

## 1. What was checked, line by line

**§1 interface.**
* `P`'s primes are CUT §2's `r∈(Z_KIT³⁰,2Z_KIT³⁰]` with `Z_KIT=w^1.2`. They lie below DIRECT's `Z=exp(w^1.06)`, so P is a
  unit modulo every Z-rough B ✓.
* `m=P∏_S q | b²+4pg` holds because the bank primes are distinct and coprime to P ✓.
* `m≡−1 mod 4g` holds for odd |S|: `m≡(−1)^{|S|}P^{1−|S|}` and units mod 4 or 8 square to 1 ✓.
* B is odd, so `B|m+1` gives `4B|m+1` and hence `B|H` ✓.
* Integrality: `16H²≡1` and `b²≡−4pg (m)` give `4H²b²/g≡−p` ✓.
* `k≡3 mod 4` ✓, `x=HI`, `mI=p+(H/g)b²` ✓, and `d=(u,x/G)=(H/g)(b,I)=H/g` with `(b,I)=1` because `b<p` ✓.
* Note that `4g|b` is **not** needed for any of this. It works with `p≡1 mod 8` and `g|H` (H is even when g=2). This is
  confirmed in toy runs with arbitrary b (§5). It matters because §5 reuses the formula at **odd** Z-rough B.
* Minimality is inherited from CHARGE §3 and was not re-proved.

**§2 Fourier reduction.**
* The transform identity `∏(1+χ)/2−∏(1−χ)/2` checks (toy-verified).
* The inequality `|(1±z)/2|≤exp(−(1∓Re z)/4)` checks, as does the threshold `4log(4Y)` against `φ(B)≤2Y` ✓.
* Discarding B that share a bank prime (at most 2, since `q>X^.9`, `B≤2X²`) and nonsquarefree B fits (2) ✓.
* Sampling: Markov gives at most `8√n log(4Y)` bad q, so the failure probability is `≤8h log(4Y)/√n=o(1)` ✓.
* The "double, fixed sample" averaging is sound, because the count for a fixed sample is over **any** character ✓.

**§2 Lemma (the key new step).**
* The fibre W depends only on (d, sample), not on z or χ ✓.
* `|W|≥2^{h−1}/φ(d)`, with `2^{20l}/(2Y)≫Y²` ✓.
* Parity puts χ(W) within `h n^{−1/4}` of 1, and the d-component is constant on W, so χ_z(W) lies in a ball of that radius ✓.
* For `s_z>J`, W meets `O((1+s_z/J)(z−1)/s_z)=O(z/J)` classes mod z ✓. Cauchy plus `NJ≫z` gives `≫N²J/z` off-diagonal collisions ✓.
* Double counting gives the result: each difference has `O(l²)` prime factors ✓.
* The harmonic form `∑1/z≪l²/J` is exactly what §3 needs.
* Restricting to the primitive χ* mod D is legitimate because B is coprime to the bank, so χ(q)=χ*(q). The note leaves this
  implicit (fix 5).

**§3 cutoffs.**
* `D≤Y/P₀`: the per-class count `3D₀Y/(P₀D)` and `∑_d 1/d=O(l)` give `O((YD₀/P₀)l³/J₀)=o((2))` ✓.
* `D>Y/P₀`: `O(Yl³/J₁)`, and `P₀l³/J₁=o(exp(−w^1.035))` ✓.
* Rankin with `α=1/log R` for an R-smooth part above `Y^.1`: the exponent `l/(50w^1.12)` beats `w^1.09+w^1.035` ✓.
* `Y^{1−o(1)}/Y^.1` then gives an R-rough part of D above `Y^.89` ✓.

**§4 Kummer tests.**
* F has nonnegative coefficients with `∑|c_a|=1`, `c₀=2^{−h}`, and `F≥1−h/(4√n)` ✓.
* (7): the bank primes exceed `J₁≥s`, so a sampled q with `a_t≠0` has valuation ±1, is unramified in `ℚ(ζ_s)` and is totally
  ramified in the Kummer layer. The Kummer character has order s ✓.
* The radicand has log `O(sl²)` and the binomial discriminant norm has log `O(s³l²)`. Squared, this gives `s⁶l⁴` ✓.
* Sample primes inside the dyad are deleted explicitly ✓. This is new relative to KIT, where `U≥X^100`.
* The square-log input is weaker than Iwaniec–Kowalski Thm 5.15's `√x log x·log(x^d q)` form, so the assumption is
  conservative.
* Range sums: `∑_{s≤J₀}√U s⁶l^C≤U^.6` at `U≥Z` (needs `.1w^1.06>7w^1.04`), and at `U≥R=J₁^100` ✓.
* Summing over supports:
  * The nonnegative enlargement (repeats, size) before expansion is valid, because F≥0 for any product character ✓.
  * The nonconstant terms come to `(C′lZ^{−.4})^k` ✓. The constant term is `2^{−h}Y^{1+o(1)}` because `(Cl)^k=Y^{o(1)}` for
    `k≤2l/w^1.06` ✓.
  * Large-conductor case: trivial bounds on the primes in `(Z,R]` give `H_s≤Y^.1`; (7) on the primes above R gives
    `H_b^{−.4}≤Y^{−.352}`. The net `Y^{−.25}` beats `P₀` ✓.
  * Primes `z|s` can occur in `(Z,R]`, since `J₁>Z`, but only where the trivial bound is used. This is harmless and could
    be said explicitly (fix 6).

**§5 supply and the alternative.**
* `P₀≤(2w^10)^{w^1.08}≤exp(w^1.09)` ✓.
* At most `1000w^1.06/(10 log w)=o(j)` primes of P₀ can divide a frequency up to `Z^1000` ✓.
* The cosine second moment `(1/2+O(1/r))` over `j` primes `>w^10` gives `2^{−(j−o(j))/2}` ✓.
* The GRH relative error `L^{34}/L^{1000−o(1)}` ✓.
* The sieve dimension is 1 and `s=100`; the remainder is `D₀Z^{−400}` ✓.
* `B mod P₀` takes `2^j=D₀` unit classes ✓, and `4B<H′≤17Y` ✓.
* The second lift at odd B works (see §1 above) ✓.
* Quantifier: failure for one bank forces the low-multiplicity incidence mass to be
  `≤l²exp(w^1.03−w^1.035)·total=o(exp(−w^1.03))·total` ✓. "Each bank, possibly different B" is correct ✓.

## 2. Challenges and debate

**C1 — Duplication with TENSOR §§7–8 (`2d8dfd6de`); this is the main form issue.** Both notes:
* fix a fibre of even sample products modulo the cofactor before choosing the last prime;
* build a fresh KIT §2-type supply at `Y=X²` with a small `P₀=n^{o(1)}`;
* conclude that a bridge exists unless almost all the incidence mass has high multiplicity.

The parameters compare as follows:

| | DIRECT | TENSOR (9) |
|---|---|---|
| multiplicity cap | `exp(w^1.03)` | `Z^.1=exp(.1w^1.1)` |
| failure leaves low-multiplicity mass at most | `o(exp(−w^1.03))` | `Z^{−.02+o(1)}=exp(−(.02−o(1))w^1.1)` |

TENSOR's numbers come from its proof. Eventually (`w^.07>50`) TENSOR is better on both counts. DIRECT's §4 cites only
TENSOR §§3–4 at `cfc8d4267`, not the matching §§7–8.

The **genuine difference** is in the inputs. TENSOR §7 sums Kummer tests up to `s≤U^{1/6}` with `U` as small as `Z`. That
needs its own §3 *degree-linear* explicit-formula derivation; with an `s⁶` loss, the sum over `s≤U^{1/6}` would be
`U^{1/2+7/6}`, which is useless. DIRECT instead caps the orders handled by GRH at `J₀=exp(w^1.04)<Z`, or at `J₁` above
`R=J₁^100`. It sends all larger orders to the GRH-free collision Lemma. So it uses only KIT §7.2's square-log input, which
was audited by KIT review H. DIRECT is therefore a **more robustly sourced proof of a weaker variant of the same
statement**. It should say so (fix 2), and the export should give the two notes one WAVES line and one FRONTIER §6 line
(same root cause).

**C2 — Is the open alternative plausibly refutable? Not by known means.** Ruling it out means bounding `∑I(B)²`, which
counts B in `(Y,2Y]` lying in a root class modulo `P₀q′q″≍Y²/P₀`.
* That is root equidistribution at relative scale `≈P₀/Y`, for a quadratic of fixed discriminant `−16pg′`, with
  `p=exp(L)≫` the modulus².
* DFI/Hooley-type results need the discriminant to be small relative to the modulus, so they do not apply.
* The P₀-cosine mechanism saves only `2^{−j/2}=exp(−O(w^1.08))`, far short of `Y^{−1}`.

A naive random model, with `Pr[q′|B²+4pg′]≈2/q′` on split q′, predicts an excess multiplicity of `O(1/l)`. Heuristically,
then, most of the mass has `I(B)=1`, and the alternative "nearly all mass above `exp(w^1.03)`" is very unlikely. Proving
this is a level-beyond-the-modulus problem at fixed p. It is the same barrier that TENSOR §8 leaves open. The note's "true
unresolved alternative" is therefore accurate, and the NULL triage is right.

**C3 — Adversarial banks.** I stress-tested the theorem's uniformity over banks.
* Take all `q≡1 mod M`, `M≤X^.1`, or q's in index-s subgroups at many z. Then every killed z divides `q₁−1`, or the
  constraint costs density `∏1/s_z`, so `∑log s_z≤l`.
* Either way the failing B have proportion `≤∑_{z>Z}1/z·(…)≪l/Z`, below `exp(−w^1.035)`. This is consistent with the
  Lemma: `s_z=z−1>J`.
* Quadratic obstructions (all q residues mod z) are exactly what the GRH Kummer test at `s=2` controls. Without GRH this
  part would fail (least-nonresidue type), so GRH is genuinely load-bearing in §4, not decorative.

**C4 — Onset.** All margins are asymptotic and astronomically late. Smallest `log₁₀ w` at which each margin holds
(script, §5):

| inequality | holds from `log₁₀ w ≈` |
|---|---|
| Lemma ball | 8.3 |
| §3 `J₀` | 26.5 |
| §3 `J₁` | 8.8 |
| §4 (7) range at `U=Z` | 92.5 |
| §4 `lZ^{−.4}` | 19.5 |
| §5 cosine product `≤Z^{−3000}` | 197 |
| §5 cap `w^1.035>2w^1.03+2w` | 61.5 |

The note says "No effective onset" but, unlike KIT, does not say "numerically vacuous".

## 3. Required fixes (by location)

1. **§0 Result/Scope.**
   * State that the bridge (§5) is **in KIT §1's banks outcome, with no claim that it occurs**.
   * Separately, the ambient theorem (§§2–4) holds for **any** n distinct primes in `(X^.9,64X)` and any unit
     `P` supported below `Z` (the note says this only in §1).
   * Add "numerically vacuous (onset `w≳10^197` from §5's cosine margin)".
2. **§0 and §4: cross-reference TENSOR §§7–8 at `2d8dfd6de`.**
   * Same fibre idea and same multiplicity-conditional bridge.
   * TENSOR's cap and residual are asymptotically stronger.
   * DIRECT's contribution is avoiding TENSOR §3's degree-linear explicit formula through the `J₀/J₁` cutoffs and the
     GRH-free Lemma.
   * Triage: merge with TENSOR §8 in WAVES and FRONTIER §6 (one root cause: low-multiplicity mass).
3. **§4 (7)** reads as a sum over `2≤s≤J` with an `s`-dependent bound. State it **per exact order s**, then sum.
4. **§1:** say that `4g|b` is not used, only `p≡1 mod 8` and `g|H`. §5's reuse at odd Z-rough B relies on this.
5. **§3:** make explicit that the primitive χ* mod `D=dz` satisfies (4) because `(B,∏A)=1`; only then does the Lemma apply.
6. **§4, large-D case:** note that primes `z|s` (`s≤J₁`) may lie in `(Z,R]`, which is why only trivial bounds are used
   there.
7. **§5:** "enough primes" needs the pigeonhole over `g′∈{1,2}` on primes with `(2/r)=−1`, as in KIT §2. Spell this out in
   one clause.

None of these changes a conclusion.

## 4. Labels, scope and falsifiers

* The CONDITIONAL label is right. GRH (§5 equidistribution), ERH plus the uniform Hecke explicit formula (§4) and CHARGE §3
  minimality are all load-bearing. The Lemma itself is unconditional and elementary.
* "No Hughes input given the bank" is correct.
* Screens F1–F4: no prediction is made at 4545, 8/131, 8/241, 409, 2521 or 3361, and p is fixed throughout ✓.
* B2 is not broken: a hit is `−1 mod B`, not the tied test at b ✓.
* No ES, priority or effective claim. Correctly scoped as a single prescribed prime and each bank separately, not
  simultaneously.

## 5. Coverage and replay

* **Hand-checked:** every inequality and parameter chain in §§1–5 listed in §1 above, against KIT §§1–2, §7.2–7.3, CUT §2
  (P's prime range) and TENSOR §§7–8.
* **Toy computations** (`uv`, `ulimit -v 2e6`, `timeout 45`, scratch `mktemp -d`; scripts not committed):
  1. *Odd-subset transform identity and the `|(1±z)/2|` bound.* Checked on all characters mod primes
     101/103/107/127/131, with 6 random primes in (150,400).
  2. *§1 lift identities.* 1562 cases over 300 primes `p≤3·10⁶` in the hard classes mod 840, `g∈{1,2}` and random
     `b<3000` (**not** requiring `4g|b`). Checked: integrality, `k≡3 mod 4`, `G|x`, `k|p+4Gu²`, credit `Gd=H`, debt
     `u/d=b`. Minimality was not tested.
  3. *Onset scan* for the eight asymptotic margins (table in C4).
* **Not checked:**
  * CHARGE §3 minimality;
  * KIT §1 bank existence and the CUT/Hughes machinery;
  * KIT §2's launch-t positive proportion as adapted;
  * the GRH, ERH and explicit-formula sources;
  * the Lean GRH reports;
  * TENSOR §§3–8's own correctness (compared only for scope and parameters);
  * any numerical test of the ambient theorem.
