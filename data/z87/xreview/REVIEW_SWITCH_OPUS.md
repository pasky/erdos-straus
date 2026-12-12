# Opus independent hostile review — z87 SWITCH, R1

Assigned commit: `6c18e6eec` (`notes/z87/SWITCH.md`, `scripts/z87_switch.py`; both unchanged at the review base `7f27b1973`).
Rules: `campaign-z86/REVIEW.md`. Reviewer: Claude Opus (cross-lab relative to the GPT author).
Dependencies read: z86 `PAYMENT.md` §§1, 7–9 (Theorem C, trace conic, convention `(r,2p)=1`), z84 `CAP_TO_ZERO.md` §3 (priority).

## Verdict summary

| item | verdict | promotion |
|---|---|---|
| §2 Lemma (p-adic degree law) | **correct**, proof complete | scoped FRONTIER §6 line OK |
| §2 Corollary (one-sided polynomial obstruction) and C / negative-p-letter application | **correct** (integer-parameter, polynomial families only, as stated) | yes, scoped |
| §2 Mixed payments (`p∤y`, `deg x=deg y`) | **correct**; one Bézout step left implicit (optional) | yes |
| §3 two-pole classification | **correct rel. Siegel**, under the stated `deg s≤2`, exact `U=Cs⁵` and integral `K/s` | yes, scoped |
| §3 local signs at p and 2 | **correct** | — |
| §4 finite-return (Vieta) obstruction | **correct only for odd output carriers**; as written the statement is ambiguous and the script skips even candidates by fiat. **Even-root returns exist** (certified example below). **Required fix.** | after fix |
| §5 dual supply | **correct**; infinite supply on a seed's dual conic is unconditional; the unbounded-L clause is CONDITIONAL on H (label fix) | yes, label fix |
| §6 controls | replayed; all assertions pass; one overstatement (see §4) | — |

No ES proof/disproof is claimed or implied. The Triage `BARRIER-SCOPED` and `STATUS delta: none` are appropriate.

## 1. §2 Lemma — checked in full

The disk/tree argument is complete:
* `{|U|≤1}` is a union of the grown root disks. For a nearest root α one has `|t−β|=max(|t−α|,|α−β|)` for every root β, so `|U(t)|` equals the Gauss norm of `D(α,|t−α|)`.
* On each initial disk `‖A‖‖B‖=‖1+U‖≤1`, while `‖A‖,‖B‖≥1` because `A=B=−1` at the roots of U. All roots of A and B lie in the union, since `U=−1` there.
* Slopes change only at mergers: an initial disk meeting a grown disk is contained in it. The function `log‖A‖/a−log‖U‖/u` is harmonic on the tree, zero on the leaves and has slope 0 on the top ray, so it vanishes identically.
* For a point outside the union, every root inside the first family disk containing it is at distance equal to the radius. I checked the "smaller disk would already contain it" step: if `|t−β|<ρ` for a root β in the initial disk of γ, then `|t−γ|≤max(|t−β|,ρ_γ)` forces t into the union.

Independent sanity replay: `A=W(t)`, `B=(s+1)W(−t)` from the parabolic example satisfy `AB−1=s⁵` (sympy). The three normalized `log⁺` quantities agree at 20000 random rationals × primes {2,3,5,7,11,13}, with 0 violations.

## 2. §2 Corollary and mixed payments — correct

* **Grid step.** A rational function that is integral at infinitely many integers is a polynomial. ✓.
* **Factors of U divide x.** Suppose an irreducible factor of U does not divide x. Outside a fixed set of primes, Bézout makes x an ℓ-unit. Then `AB≡1` makes B, and hence y, an ℓ-unit, which breaks the linkage. ✓.
* **Valuations at the fixed primes.** Large `v_ℓ(π(t))` keeps `v(x)` and `v(A)` bounded. `gcd(π,A)=1` because U would equal −1 at a common root. This bounds `v(y)` and contradicts the bounded denominator. ✓.
* **Endgame.** `v_p(A)=−1` together with `v_p(B)≥0` contradicts the lemma. If U is constant, both coordinates are constant. ✓.
* **C application.** Here `U=s⁵` and `K/s` is a polynomial, so no valuation bound is needed. The same holds for the negative letter, `U=s⁵/p`, `y/x=(s⁵+p)/m`. I checked the ES identity for that variant. ✓.
* **Mixed payments.** At the remaining primes one also needs `v(16x−4p)` to be bounded. This follows by Bézout, since `4x−p` and π share no root (`A=0` would force `U=−1`). The note leaves this step implicit. *Optional:* add one clause.

**Priority.** z84 `CAP_TO_ZERO` §3 assumes `r|X,Y`. Here only `s∥K` holds, so the corollary genuinely extends it, and the note states the difference correctly. I did not do a literature check (no priority claim is made).

**Parabolic remark.** I verified both `W(t)W(−t)=Φ₁₀(s)` and that this is the `L=4` conic, with `k'=k(−t)`. The sentence "The obstruction is not limited to degree five" is unclear: the example is still `s⁵+1`, and what changes is the parametrization. *Optional:* reword.

## 3. §3 Two-pole classification — correct under its hypotheses

Steps checked:
1. Siegel gives genus 0 and at most two geometric points at infinity.
2. **One pole.** The pole is rational, the coordinates are polynomials, and `A=B=−1` at the zeros of s (via `K/s`), so the lemma applies at rational parameters. This case needs no `deg s≤2`.
3. **Two rational poles.** Integral points have t an S-unit, with valuations bounded at every prime because some integral coordinate has a pole at each end. So there are only finitely many.
4. **Conjugate poles.** These are real, since the samples accumulate at them. s has simple poles and `a+b=5`.
5. **Norms.** `N(A)` and `N(B)` are polynomials in s because the affine ring is the integral closure of `ℚ[s]`. They have degrees `2a,2b` and constant term 1.
6. **Capelli.** If C is not a fifth power the binomial is irreducible, which rules this out. This covers `C=1/p` and `C=p`.
7. **The `a=1` case.** `(A+1)/s=4(K/s)/p` is regular and therefore constant, giving `A=−1−s<0`. The same argument works for B, using that A is a unit near the zeros of s.
8. **The conic.** `N(W)=Φ₁₀`. `(T²−T−1)/W` is regular: I checked that `s²(T²−T−1)−Φ₁₀(s)` lies in the ideal `(sk−1−W)` with sympy, and W does not vanish at the zeros of s. So it is a constant L. Since `Φ₁₀` is not a square, `k∉ℚ(s)`.
9. **Slopes.** `L=2+ρ+1/ρ`. `L=4` is excluded by pole orders, and for `L>4` the slopes are irrational.

**Scope (precise).** The result needs a geometrically irreducible curve, integrality of all four of `s,K,K/s,y/K`, `U` exactly `Cs⁵` with C constant, and `deg s≤2`. It does not cover `deg s≥3`, including the inverse p-letter opening noted in §5 (degree-4 s with norm degrees 10+10, which I checked is consistent). The phrase "switching to the negative p-letter cannot produce such a family" must keep the `deg s≤2` qualifier wherever it is quoted.

## 4. §3 Local signs — correct

* `(s/p)=−1` follows from Jacobi reciprocity using only `m≡3 (4)`, `p≡1 (4)` and `m≡−p (s)`. Hence `p∤Φ₁₀(s)`.
* `v_p(L)=−1` in both orientations.
* At 2: `v₂(f)=v₂(s+1)`, T is even and `1−4/L≡1 (8)` for `W=pf`. For `W=m/p`, `4|k` and L is odd, so `L(L−4)≡5 (8)` (2 inert).
* `Φ₁₀(s)≡1 (4)` for odd s.

The script asserts all of these at every listed prime.

## 5. §4 Finite-return obstruction — REQUIRED FIX

**What is right.**
* The Vieta orbit and the identity `(tb−1)(tb'−1)=Φ₁₀(t)` (sympy) are correct.
* Once two p-units are consecutive, the valuations decrease by exactly one along both rays.
* The parity eliminations work. `v₂(k+1)≥v₂(s+1)+2` makes `(k⁵+1)/f` even. On the outer neighbours either `Φ₁₀/f` is non-integral or `p²|m'`. With `W=m/p`, the pair `(s,u₋₁)` needs `f'=Φ₁₀(s)/m`, which is odd.

**The gap.** The note does not exclude the even central p-unit `u₋₁` in the `W=m/p` orientation as a *new carrier*. It only says "even at 2, cannot itself be a first coordinate". The §1 admissibility conditions (`4K=p+m`, `p∤K`, `s|K`, `(s,K/s)=1`, `m|s⁵+1`) do not require s to be odd. The script also skips `t%2==0` silently, so §6's "checking all interpretations at the two possible first coordinates" overstates what is checked.

**Analysis.** `u₋₁` is integral iff `m|Φ₁₀(s)`, and then `4|u₋₁`. Take its outer neighbour `u₋₂`, which has `v_p=−1`, with the interpretation `m''=p(u₋₁u₋₂−1)`. Then:
* `m''=Φ₁₀(u₋₁)/g` with `g=Φ₁₀(s)/m`. It is automatically an integer dividing `u₋₁⁵+1`, is prime to p, and is `≡3 (4)`.
* `p+m''=u₋₁(s−1+u₋₁−u₋₁²+u₋₁³)/g`, so `4u₋₁ | p+m''` **iff `s≡1 (4)`**.

So even-root admissible returns occur.

**Certified example.** Hard prime `p=2689` (`≡169 mod 840`), `s=17`, `m=7171`, with `7171·11=Φ₁₀(17)`. In the `W=m/p` orientation the orbit element `u₋₁=1740=2²·3·5·29` with `m''=832826978351` satisfies every §1 condition, including `(t,K''/t)=1`. The packet `x=K''`, `y=pK''f''`, `z=y/t⁵` satisfies `4/p=1/x+1/y+1/z` exactly, with reduced denominator `2⁸3⁴5⁴29⁴`.

My independent orbit search covered 2093 admissible packets: hard-class primes `<2·10⁵`, odd `s≤61`, all `m|s⁵+1` with `m≡3 (4)`, both orientations, 25 orbit positions, both interpretations, and no oddness filter. It found **0 odd** non-original admissible outputs, which corroborates the proposition for odd carriers. It found **167 even** ones, all at position −1 in the `m/p` orientation, as the analysis predicts.

**Required fix.** State in the §4 Proposition that the output carrier must be odd. Equivalently, the reduced root must be prime to 2, as in the PAYMENT §1 convention `(r,2p)=1`; cite that convention. Add a sentence that even-root returns do occur, giving the example or the criterion `m|Φ₁₀(s)`, `s≡1 (4)`, so the restriction is visibly essential. Then either fix the §6 wording ("odd first coordinates") or let the script report even candidates.

Under the odd convention the proposition and its proof are correct, including the "change orientation after each return" clause. Without that convention the "finite-return obstruction" headline is **false** as stated.

## 6. §5 Dual supply — correct; label fix

* **Centre and form.** The centre `−1/(L−4)` and the centred form `S²−(L−2)SJ+J²=−(L−1)−1/(L−4)` check out (sympy).
* **Packet coordinates.** `m=p(sk−1)` and `f=(s+1)(sk'−1)/p` with `mf=s⁵+1`.
* **Admissibility.** Positivity of f follows from `(sk−1)(sk'−1)=Φ₁₀>0`. Common odd primes of `s` and `pk` divide the numerator of `L−1`. `m≡−p≡3 (4)`. The exact root is `s²`.
* **Independent constructive replay.** I used my own Pell automorphs from the fundamental solution of `x²−Dy²=1`, not the author's matrix. For seeds `(17,39,41011)` (`L=71/17`), `(577,29,2051115)` (`L=11119/1731`) and the **hard-class** seed `(2689,17,7171)` (`L=280481/2689`), every second power produced admissible odd packets. This confirms the congruence-preservation argument, and the last seed gives an unconditional instance at a hard prime. *Optional:* cite it, since the note's two examples (17, 577) are both outside the hard classes.
* **The p=17 example.** `s=6711133775079=3·103·12071·1799261` (sympy factorint) and `pk=173128861277612` give an admissible packet with exact root `s²`, so cap 2. ✓.
* **Required label fix.** "Unboundedly many distinct L at every hard p" depends on z86 C, i.e. on Schinzel H. The §0 label "PROVED (…; §5 supply rel. z86 PAYMENT C under ordinary Schinzel H)" should read "§5 unbounded-L clause CONDITIONAL on Schinzel H (via z86 C); per-seed infinite supply PROVED". H is a conjecture, not a published theorem.

## 7. Replay of §6

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z87_switch.py` passes in about 5 s. It prints square 0/29, composite 281/285, star 14/14, gstar 38/38, eight 12/12 and extra 7/7, and gives `(13,2411)` at 3361.

I replayed F2 independently with a bounded brute force over `x≤3n/8`, `y≤2/r`. It finds no triples for `8/n`, `n=11,17,131,241`.

## 8. Not checked

* The validity of z86 Theorem C itself, which was reviewed earlier (`REVIEW_PAYMENT_OPUS.md`).
* The internal details of Siegel's theorem, which is used as a black box. I checked only the normalization/S-integrality reduction.
* The contents and provenance of the `data/z58/screens` lists.
* Orbit searches beyond `s≤61`, `p<2·10⁵`, and beyond 25 orbit positions. The p-adic argument makes longer words irrelevant.
* Any literature priority (none is claimed).

## Required vs optional

**Required:**
* (R1) §4 must restrict outputs to odd carriers / roots prime to 2 and state that even-root returns exist (example above). Fix the §6 / script wording that suggests all candidates are checked.
* (R2) Split the §0 label: the §5 unbounded-L clause is CONDITIONAL on H.

**Optional:**
* State the mixed-payment Bézout step for `4x−p`.
* Reword the "not limited to degree five" sentence.
* Add the hard-class dual-supply instance at 2689.
* Keep the `deg s≤2` qualifier wherever §3 is quoted.

**Promotion.** After R1 and R2, the note supports one scoped FRONTIER §6 (BARRIER-SCOPED) line. That line should say: polynomial one-sided returns are blocked by the p-adic degree law; degree-≤2 carrier curves are trace conics; Vieta words on such a conic return no new **odd** carrier.
