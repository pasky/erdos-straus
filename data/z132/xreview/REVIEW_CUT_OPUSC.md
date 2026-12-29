# REVIEW_CUT_OPUSC — hostile cross-lab review of z132 CUT at `1d6fdf7ac`

Reviewer: Claude Opus (side agent z132-rcutc), reviewing work by Astra. Object: `git show 1d6fdf7ac:notes/z132/CUT.md`.
The new text is `f28d2ba4b..1d6fdf7ac`: §0 (Result/Label/Scope for §§2–4, F1 row) and the new §§2–4. §1 is unchanged
from `f28d2ba4b` and had `Review: none`. Because the concentrated branch uses §1, I also checked §1 line by line.
Inputs were read at `471e59584`: WIDE §§0–3,7 (identical to its pin `eab23f878`), CORREL §§0,2,6 (identical to `5b03c1cca`),
PRIMITIVE §§0–5, DENSE §2, CHARGE §3. I spot-checked Hughes v1 `h.txt` pp. 30–31 (the ξ→σ randomization and (8.3)).

**Verdict: ACCEPT-WITH-FIXES (all fixes minor; no gap in the deductions found).** This is **not** a claimed ES proof.
The dichotomy is correctly labelled and scoped. **Triage: NULL** (WAVES line only). STATUS delta: none.

## 1. What is claimed and whether the logic closes

Parameters: `L=log p`, `X=L^1000`, `l=log X=1000 log L`, `w=log l`, `T=l^10`, `Z=10w`, `S=T²`, `U=exp(w^{5/4})`, `K=⌊√w⌋`.

The dichotomy (§4, last paragraph) is a correct pigeonhole on the incidence count (5).
* `∑I_b ≫|Ω|/l`. Either half of the incidences have `I_b<⌈l^7⌉`, giving `≥c|Ω|/(2l⌈l^7⌉)≫|Ω|l^{-8}` distinct b, or half have
  `I_b≥⌈l^7⌉`, giving `≥(c|Ω|/2l)/(CL/l)≫|Ω|/L=X^{.999−o(1)}` distinct b.
* The §§3–4 deletions have relative mass `O(T^{-1.98})+O(T^{-8})+O(T^{-100})=O(l^{-19.8})=o(l^{-8})`. They are charged on Ω
  independently of q, so they cannot swallow the diffuse set wherever it sits. ✔
* The closing remark is correct and is the real content. `T^{-1.98}=l^{-19.8}≫1/L`, so the concentrated b's may all lie in the
  §3 exceptional set. The gap is **structural**, not a bookkeeping artefact. WIDE needs multipliers and moduli `≤U`, because
  the band savings there are only U-powers, and `U=exp((log log X)^{5/4})=L^{o(1)}`. So no admissible S makes `T^{-2}≪1/L` at
  `X=L^1000`. This is exactly why PRIMITIVE stops at `exp(exp(10²⁰√Z log Z))`.

Value: unconditional (rel. inputs) two strict drops at polylog scale are reduced to excluding a launch concentration
`I_b≥l^7` at most b. Heuristically that concentration is absurdly rare: the expected `I_b` is `≍1/l`. The note claims neither
alternative and says so. The concentrated "win" is of a different nature. It is one drop from an artificially huge opening debt
`exp(l^8/4)`, and the price rises `H→Hb`. The note states both points (Theorem bullet, §1 lemma). Scope is adequate.

## 2. Line checks

### §1 (concentrated engine; unchanged but unreviewed)
* Prime budget: `2+⌈l^5⌉⌈2l⌉+l^7/2≤l^7`. ✔
* Odd-product residue: `(ℤ/4g)^×` has exponent ≤2, so odd products of q's are `≡q`, hence `m≡Pq≡−1 (4g)`. ✔
* t-count (3): densities `1/8·1/φ(a)`. Independence holds since q₁,q₂ (`>X^.9`) and p exceed the primes of `a≤L`. GRH error
  `√T₀L²` per a, summed over `a≤L`, gives `L^{43}≪T₀/l=L^{80}/l`. Sieve dimension one with `log L/log l^5→∞`. ✔
* Collisions: `N=2^{⌈2l⌉−1}>L^{160}=e^{.16l}`. `log|A−B|=O(l²)` and `log t≥.08l` give `O(l)` divisors t. The expected number
  of collisions is `N+O(N²l²log l/T₀)`, while the bad-block threshold is `N²l^4/T₀`. Markov then gives bad fraction
  `O(log l/l²)=o(1)`. ✔
* Kneser: index>2 implies index>l^5. This holds because `t≡3 (4)` makes `(t−1)/2` odd, and its primes are `>l^5`. Then
  `|J|<2T₀/l^5` and `(l^5/2)(T₀/l^4−2T₀/l^5)>2T₀>t−1`, a contradiction. With index ≤2, the extra factor `q₁q₂` (a nonsquare
  mod t) covers all units. ✔
* `t|p+4H²` from `m≡−1±2√−p`, avoiding `t|4p+1` by orientation. `g|H` since `m≡−1 (8)` when g=2. `log H∈[.45l^8,2l^8]`. ✔
* Levels and debts: `tx₀=p(t+1)/4+H²` gives `(H,x₀)|(H,(t+1)/4)`, so `d₀≤(t+1)/4` and `H/d₀≥exp(l^8/4)`. Next
  `mx₁=H(p+Hb²/g)`, so `x₁=HV` with `(V,b)|p`. Credit H, debt b. ✔ (toy replay §4)
* CHARGE (2): at level 1, `x/k≈t/4` and `R=H²`. At level 2, `x/k≈m/4` and `R=g(Hb/g)²`. All are `exp(O(l^8))=p^{o(1)}`, and
  both k are `p^{1−o(1)}`. Both conditions hold for large p. ✔

### §2 (launch dyad; PRIMITIVE §4 rerun at X=L^1000)
* `log R≈404000 Z log Z+O(Z)≤450000 Z log Z`, `log P≈3·10^{10}Z(log Z)²` and `log B<log U` are asymptotic only (see F1). ✔
* `I_b≪L/l` from `F≤4X²+8p<9p` and `q>X^.9`. ✔
* GRH per class `√N L²`. Projection over moduli `≤8L^{32}` gives relative error `X^{-1/2+.034+o(1)}`. ✔ This is the only
  launch-side `log p` vs `log X` cost. It would bind only near `X≈L^{68}`; at `L^{1000}` there is ample margin.
* Pair moduli: `tt′≤L^{32}`, and the marginals with exclusions use `8t·rad((t+1)/4)≤2L^{32}`. ✔
* Exclusions `m≢−1 (r)` are automatic at `r|P`, since then `m≡0 (r)`. This differs from DENSE, whose P-primes exceed t; here
  they are tiny, and the note handles that correctly. ✔
* Erdős–Turán: at frequencies `≤exp(2·10^7Z log Z)`, at most `≈6.7·10^5Z=o(J)` P-primes divide h. Mean `2^{-(J−o(J))/2}` is
  far below `exp(−10^7 Z log Z)`, and Markov gives an `o(1)` failure rate. The window length is `X/(Rm)≥1/(64R)`, which is
  `≫` the discrepancy. ✔
* Incidence total `≫(X/(Pl))·2^J/R=|Ω|/l`. ✔

### §3 (the only Hughes-dependent step)
I checked every place where `log p` could enter WIDE §§2–3 once `log x≍log p` is dropped.
* **Minor arcs** (WIDE §§2.1–2.2): all parameters (J, R, f, Z, Y′, d₀, K, U) are functions of `l′=log x` only. χ enters only as
  unimodular band values. I confirmed in Hughes p. 31 that (8.1)–(8.3) are treated for an *arbitrary* unimodular σ ("the
  operator thus does not see σ"). No conductor is used. ✔
* **Major arcs:** WIDE §2.3's band-prime GRH saving would cost `log(pq)=L≫f=exp(l^.05/2)` and fails here. The note
  correctly replaces it as follows.
  * WIDE §7 (7) gives a p-free exceptional measure `exp(o(l′/w²))` for `|B_λ|>U^{-A}`. I rechecked the exponent:
    `j≪l^.95`, `2Hj w^{5/4}+Kj log j=o(l/w²)`.
  * CORREL §6 saves on the k-prime: `(N′)^{-1/4}(L+l′)²≤x^{-1/24+.0022+o(1)}`, using `L≤x^{.001}`.
  * The x-power saving times `exp(o(l))` beats every fixed U-power, including the arc count `U^{2001}`, characters `q^6` and
    projection modulo `4suB≤U^4`. ✔
* Side conditions:
  * `4suB<p`; `x^{10}≤p`; `s,u≤l^{20}<` band primes, so u carries no band prime and the band test is a test of m.
  * `|ν|≤S≤U` (needs `w>1.6·10^5`).
  * `.18l≥l′/6`; `k>exp(l′^{.95})`. ✔
* Unsigned moments:
  * `m₀=exp(−O(√w))=T^{-o(1)}`, so WIDE (1)'s unspecified `exp(O(K))` is harmless here, unlike in PRIMITIVE.
  * Truncation `r=w^{3/2}` gives `(3w)^r/r!=exp(−Θ(w^{3/2}log w))≪U^{-20}`.
  * `SU^{-20}≪m₀`; Chebyshev gives exceptions `T^{-2+o(1)}≤T^{-1.98}` and `≥Sm₀/24≥T^{1.9}` negative s. ✔
  * Loss among s: `O(J/Z^{30}+J/S)=o(1)`. ✔

### §4 (PRIMITIVE §5 rerun)
* Reciprocity: `(r/n_s)=1` for `r|E|b`, since `n_s≡3 (4)` and `n_s≡−1 (r)`. ✔
* Extra annihilator: gives `h≠1` and `h≠` the squarefree part. Both h and `n/h` are nonsquares with all E-symbols 1, so
  `f=min≤√(8XT²)`. Mass `≤2/f` per s, summed over `S=T²`, is `O(T^{-8})`. ✔
* `(−p/n_s)=−(n_s|p)=1` puts the target vector in the span, which gives e with `(−pe/q′)=1` at every `q′|n_s`; Hensel then
  applies since `(n_s,4pE)=1`. ✔
* E-selection (PRIMITIVE (6)): GRH is used only at conductors `f≤exp(5000Z log Z)`. The dyad count is `O(l)≤O(T)`, and
  `.51^{100Z}=T^{-67}`. ✔
* PRIMITIVE §1 hypotheses:
  * `K≥10^5 log Z` (onset `w≈10^{14}`).
  * `r_i≥exp(Z(log Z)³)`, and `D²/r_i≪T^{-200}` holds from `w≈500`.
  * `(4sB,A)=1`. ✔
* Union bound: `M T^{-300}·T²·T^{70}·T` with `∑1/A≤1`, plus rounding `X^{-1+o(1)}`, is `≪T^{-100}`. ✔
  (`τ(E)=2^{⌈1000w⌉}≤2T^{69.4}`.)
* Interval: `Mn_sT^{-8}≤8XT^{-5}<Y/T`. Lift and lock: `x₂=bsV`, `n_sV=p+dc²`, `(au,x₂/e)=ad`. ✔ (toy replay)
* Levels are automatically distinct: two different minimum debts cannot occur at the same level.

## 3. Required fixes (all minor)

* **F1 (§0 Scope, onset).** "needs `w=log log X>10^46`" ignores the `(log 10w)²` factor. The stated inequality
  `w^{1/4}>4·10^{11}(log 10w)²` first holds at **`w≈6.3·10^{63}`** (replayed by bisection). `w>10^46` is a true necessary
  condition but reads as the threshold. Replace it with `w≳6·10^63`. The other onsets are smaller: `K≥10^5 log Z` needs
  `w≈10^{14}`, WIDE's dirty exponent `≈10^{18–19}`, `S≤U` `1.6·10^5`.
* **F2 (§4 last paragraph).** "the auxiliary hash" is undefined. Say "the auxiliary modulus t of §1" (or whatever is meant), or
  delete the phrase.
* **F3 (§0 Label (dichotomy) pins).** WIDE and CORREL are pinned, but PRIMITIVE and DENSE are given only as "versions in
  `471e59584`". Give commit pins (e.g. PRIMITIVE `1828817b4`, DENSE `265005188` as PRIMITIVE cites). The §1 label could also
  cite RANK §2, which §1's GRH step points to.
* **F4 (§0 Result lines, wording).** "whole-price drop" needs a gloss on first use: the new credit contains the old price,
  the debt falls, and the price rises `H→Hb`. A reader of §0 alone may read "price drop" literally. The Theorem bullet already
  says it; one clause in §0 suffices.
* **F5 (§0 Review)** must be updated after integration, citing this file and pin `1d6fdf7ac`.

Optional: add one sentence that the concentrated branch's proof (§1 + (5)) is Hughes-free, while the dichotomy as a whole needs
§3. The label already says "§1 and the launch count §2 do not use Hughes", so this is cosmetic.

## 4. Triage and master-file proposal
NULL. A WAVES line is enough, for example: *CUT §§2–4: at `X=(log p)^1000`, either two strict whole-debt drops at ≥`X^{1−o(1)}`
b, or ≥`X^{.999−o(1)}` b each with ≥`l^7` large prime divisors in one dyad, giving the §1 superpower drop. The obstruction
is `T^{-1.98}≫1/L` (multipliers capped by U); PROVED rel. WIDE/CORREL/PRIMITIVE incl. Hughes internals as adapted; one Opus
review.* If FRONTIER §7 quotes PRIMITIVE's "(M) remains open at `(log p)^1000`", it may add the sub-target "exclude launch
concentration `I_b≥l^7` at most b" in place of that pointer. No new barrier.

## 5. Replays (scratch `mktemp -d` → `/tmp/cutrev.A2ktZ5`, `ulimit -v 2000000`, `timeout 90`, one process, <5 s)
`uv run --offline --no-project --with sympy python toy.py` at `p=1000000003801≡1 (840)`:
* 200 random §1/§2-type configurations (`g∈{1,2}`, `4g|b`, `m|b²+4pg`, `m≡−1 (4g)`, `t|p+4H²`, `t≡3 (4)`, direct levels).
  All passed: integrality, `k₀,k₁≡3 (4)`, exhibited `(credit,debt)=((H,x₀),H/(H,x₀))` with `(H,x₀)≤(t+1)/4`, and `(H,b)` at
  the second level. Example: `b=744,m=50039,H=12510,t=47`, arrows `(6,2085)` and `(12510,744)`.
* 1737 random third-lift configurations (`G=ea²`, `d=bs/G`, `u=dc`, `c²≡−4pea² (n)`, n squarefree). All gave credit bs and
  debt c, with `x₂=bsV`, `n V=p+dc²`, `(c,V)=1`.
* A first run at a wrong residue class (401 mod 840) also passed. One configuration with `k₁≥p` was a toy-size artefact
  (directness is asymptotic) and was skipped.
* Onset bisection: `6.29·10^{63}`.

These check identities only. They do **not** check minimality: the CHARGE lock is asymptotic.

## 6. Coverage: what was not checked
* No reproof of Hughes Thm 24, Lemmas 25–35 or (8.5)–(8.12). WIDE §§2.1–2.2 and §7, CORREL §§2.1,6, and their GRH
  log-derivative/Perron arguments were taken as reviewed inputs and checked only for p-dependence and parameter fit.
* PRIMITIVE §1's lemma proof, DENSE §2's t-mass GRH estimate, the E-selection's period count, and the fundamental-lemma
  constants in §1 were checked at ledger level only.
* CHARGE §3 proof read, not re-derived. No effective onset, no asymptotic simulation, no priority check, no Lean.
