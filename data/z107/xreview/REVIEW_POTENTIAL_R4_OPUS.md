# Cross-lab hostile review R4 (Claude Opus): z107 `notes/z107/POTENTIAL.md` §§8–11 and fixes, 9a380d0d5..cf4dcefd0

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Range:**
- `f542af0ca` and `7b72bfc96`: the fixes requested in R3;
- `cf4dcefd0`: §§8–11 (note only; no scripts or data).

**Limits:** STOP was absent at the start and the end. This was a time-boxed audit of the logic and the analytic bookkeeping. It
included no computation, since there is none in the range to replay.

## 0. Verdict

**ACCEPT, as PROVED relative to the stated analytic inputs. I found no error in the obstruction's logic; there are two minor scope
and precision items (optional).** §§9–11 are dense sieve bookkeeping. I checked the structure, the ranges and the dominant terms, not
every constant.

**R3 fixes.**
- `f542af0ca` corrects a slip that I missed in R3. The old text said the output's lcm "still misses the factor 137". Since
  `137 | Y`, the output in fact *contains* 137; it is the **joint donor bank** that misses it. The new wording is right.
- `7b72bfc96` describes accurately what R3 did (a same-engine replay plus the two-row identity).
- `a=137` is now stated in §6.

## 1. The obstruction (§8): logic re-derived from the three prime properties

Assume `h∤p−1`, so `h≠3` because `3|p−1`.

* **Charges with p-valuation ±1 are all negative.** By property 2 these are `p·2^{±i}`, with `i≤t`. If one were positive, property 3
  would give `h|2^i−1`, hence `p≡1 (h)`, a contradiction.
* **Pure powers do not interfere.** The pure powers `1,2,4` are never `−1 mod h` for `h≡3 (4)`, `h>3`.
* **Contradiction.** (M) needs net p-valuation 0 because `p∤Y`. So the p-valued factors come in even number, the sign is `+`, and this
  contradicts the required `−`. ✔
* **(2) when `h|p−1`.** Then `Q≡a≡−1 (h)`. The word `k=h`, `X₁=(Q+1)/h`, `Y₁=(a+1)/h` gives `p=(Qa−1)/h`, carries the mark `4|Q`,
  and its p-slot is `pQa/4=Z`. ✔
* **(1), total `Q/2^γ`.**
  - `γ≤0` is impossible (a is odd), and (7) gives `2≤γ≤2d−2`.
  - The sign condition gives `h|2^γ−1`.
  - For `γ≤d`, the factors `4Y/A` and `A` of `ph+1` give a marked word (`4|4Y/A`).
  - For `γ>d`: `d≥3`, hence `D≥3`, and `h≡−1 mod 2^D` since `p≡1 mod 2^{t+1}`.
  - The two divisibility observations for `i<2D` hold (complementary factor ≡1 mod `2^D` and `<2^D+1`).
  - Case `γ≤t`: `h=2^γ−1` forces `d=γ`, a contradiction.
  - Case `γ>t`: a 2-valued p-charge forces `h=2^i−1` with `i≤t`, so `d=i`, `2D=2i>γ`, and then `h=2^γ−1` gives `γ=i≤t`, a
    contradiction.
  - The small case h=3 cannot have `γ>d`, since that needs `d≥3`. ✔

**Quantifiers.**
- "For arbitrarily large hard primes, simultaneously for every chain level h": a single prime works for all h, because the three
  properties do not depend on h.
- The binary restriction applies to the *assisting* charges.
- (2) allows arbitrary products of chains at the same h but concludes only that h is word-soluble, without saying every mixed output
  is marked. The note says exactly this.

## 2. Analytic dependencies and uniformity (§§9–11)

**§9 inputs.**
- Classical PNT in progressions, uniform up to `exp(c√log X)` with one possible Page term (`CEILINGS_UNIFIED.md` Thm 2.1 Case B(i),
  which resolves at this hash).
- Siegel, which makes the result **ineffective**, as stated.
- Mertens.
- The divisor bound.

Moduli are `exp(O(t⁹))` with `t≍log log X`, well inside the uniform range.

**Bonferroni.**
- Depth about `t³` against `μ=O(t log t)` gives error `o(V)`, with `V≥exp(−O(t log t))`.
- The exceptional term is handled correctly. If the conductor has all its primes `≤10t`, Siegel gives `X^β=o(X)`.
- Otherwise a conductor prime `q>10t` either lies in the sieve range, where the mean character over allowed classes is `<1/2`, or
  lies outside it, where the mean is 0.
- Either way the main term survives. ✔

**Survivor count.** `≫X·exp(−O(t²))/log X`, i.e. relative density `≥exp(−O((log log X)²))`.
- This is far above Vaughan's ES exceptional bound, so most survivors are ES-soluble. The positive control is correct, and is not
  used in the exclusion.

**§10 (third property).**
- Small levels `h≤z` are handled by the sieve classes, with exact q-parts for `q≤10t` because `p≡1 mod M`.
- Large levels contribute `O(XS log X/z)+X^{.85+o(1)}` (`h≤X^.7`) and `X^{.6+o(1)}` (`h>X^.7`).
- Both are negligible against the survivor count (`z=exp(t⁶)`, `M=exp(O(t²))≪X^{.01}`). ✔

**§11 (second property).**
- The shape analysis (pairs `(u,pSu)`, `(pu,Su)`, pure powers `(u,Su)`, and `2z₀/p`) and the `O(log X)` exponent range are right.
- In the middle range the factor `F` is in residue −1, −p or −1/p mod S. With estimate (10), each dyadic S costs
  `≪log X/S+exp(O(√t))/√S`, which sums to `o(1/log X)` once `S≥L=2^{t+1}`.
- The tail uses crude counts (`S≥2^T` beats `M/V`).
- I checked the structure and the dominant terms. Not every constant was re-derived. ✔ (relative)

## 3. Scope and sample limits

**Correctly stated in the note:**
- a thin set, not a density model for ES failure;
- the binary second-charge pivot only, with "no restriction … for general odd-prime neutral factors";
- the restriction must not be imposed on §7's whole menu;
- no word or ES exclusion.

**Optional O1.** §0 "Fourth attack … PROVED (rel. classical PNT in AP with Page term and Siegel)". The analytic list could add Mertens,
the divisor bound and Bonferroni truncation, matching §9's "Inputs". It could also note "Vaughan only for the solubility control".

> **Erratum (z107, integration):** In O2 below, the simultaneous congruence is modulo `lcm(L,840)`, not necessarily their product, and 21841 **is** 1 mod 4. It has `ν₂(21841−1)=4`, so fails the growing L condition. See the corrected §8 at 009f39910.

**Optional O2.** In §8 (1), "including every binary width repair of §6" should be read as at levels h of the surviving primes. State
once that the thin set is in `p≡1 mod L·840`, so §6's 21841 example (with `p≢1 mod 4`·…) lies outside it. This avoids any apparent
tension with §6.

**Triage.** METHOD-CX, STATUS delta none: agree.
