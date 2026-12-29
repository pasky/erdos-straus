# Review C of z132 SMOOTH (§§5–8): hostile, cross-lab (Opus)

Target: `notes/z132/SMOOTH.md` at `e93a0524a`. The diff `54da75e07..e93a0524a` touches only that note (+100 lines, i.e. §§5–8). No scripts or data changed.
Reviewer: Claude Opus, side agent `z132-rsmoothc`. Author lane: Astra.
Scope of this review: the new §§5–8 (the conditional inverse counting rule (13), good profiles (14)–(18), the off-diagonal (19)–(20), the induction and final lock), plus how they use (Q), §3 (6), §4 (7)–(10), §2 (2)–(5) and CHARGE §3. §§0–4 are audited separately. I read them only to check the interfaces.

**Verdict: ACCEPT-WITH-FIXES** as a CONDITIONAL result (on (Q) and the listed inputs), at careful-sketch level. I found no mathematical error in §§5–7. Every exponent comparison I checked closes, with margin. The fixes below concern quantifiers, explicit slack and wording. **Triage NULL agreed.** STATUS delta none agreed. This is not a CLAIMED proof of anything about ES: the chain ends at debt `p^{.05}/4^{r}`.

## 1. Line-by-line checks of the main deductions

**(13) (one-label and two-label transfer under (Q)).**
* *Moduli and ranges.* `M ≤ E·[P,P′]·(marked primes)`. With `O(10⁴w)` marked primes, each `≤exp(L/e^{w^.98})`, and `P ≤ exp(2wL/e^{w^.98})` from (5), we get `log M = O(wL e^{−w^.98}) = o(L e^{−.9w^.98})`, so `M ≤ Z`. The same holds for K. `Q ≍ XS/P` lies in `[X/Z, X L^{−20000}]` by (5). ✓
* *Main term.* `ρ_g(q) − 1 = (−pg/q)` is a character of conductor divisible by p. Twisted by characters of modulus `K < p` it remains nonprincipal. GRH gives the error `φ(K) Q^{−1/2} L^{O(1)} ≤ L^{−1100}` inside the bracket, as written. It is needed: `(q/p)` over primes `q ≤ p^{.05}` is a least-nonresidue-type sum that Burgess does not reach. ✓
* *Error accounting.* Per specification, (Q) gives an error of `X L^{−1000}/(Mφ(K))` per class pair. Multiplying by the number of class pairs gives `X L^{−1000}` times the term's model probability, including `Λ(R)/(Eφ(k₀))`. The absolute term sum is `≤ e^{30w} = L^{30}` times that factor. The total is `X L^{−970} Λ(R)/(Eφ(k₀))`, which fits `L^{−500}/L`. The Bonferroni gap at order `≈10⁴w` with union mass `≤10w` (`≤6w` actually: c-hit plus at most two incoming tests at ρ≤2) is `(e/1000)^{10⁴w}`, negligible. The signed terms need two-sided (Q), as the note itself says. ✓
* *Incoming lists.* At `v∤PP′`, `Pq+1` covers all residues except 1. The excluded point `b≡1/(4s)` is never a root, because `1+64pfs²` is omitted (§2). So the single-test difference is `ρ/(v(v−1)) = O(1/v²)`. At `v|P` the test is a nonzero constant, giving a crude `O(1/v)` on `O(w)` primes. ✓ **Resultant (replayed symbolically):** `Res_q = [(P−P′)² + 64pf(Ps′−P′s)²]·[(P−P′)² + 64pf(Ps′+P′s)²]`. This is a sum of squares with positive weight, so it is nonzero unless `(P,s)=(P′,s′)`. Its log size is `O(L)`. This confirms the "real/imaginary parts" argument and the TV bound `O(L^{1−10⁹})`. ✓
* *Compatibility.* (12) mod `gcd(4Ds,4Ds′)` forces `P≡P′ mod 4D(s,s′)`, hence mod D. The window `b,b′∈V_{i−1}`, `s,s′∈(S/2,S]` gives `P′/P∈(1/4,4)`. ✓
* *One point the note leaves implicit.* The class-independence of the main term `2Xρ_g(q)/(qM)` requires `q∤MK`. Here this is automatic, since `q > Q ≥ X/Z > Z ≥ M,K`. My small-scale screen below shows that it is essential: when q divides M, a class is inflated at z≈10σ. See Fix 4.

**(14)–(18).**
* `H_a(z)−1 = 𝒟(z)−𝒟(a)−𝒟(z−a)`: verified symbolically.
* `𝒟(1−x) ≥ x²/2` on [0,1]: the minimum ratio on a grid is 1.00003.
* Jensen gives `x ≤ √(.0022)δ ≈ .047δ ≤ .05δ`.
* Tangent at 2: `.95·log 2 = .658 > .55`, after `1/(hw)=O(w^{−.9})` and `η=w^{−.02}` are absorbed by `δ_i ≥ w^{−.005}`.
* The upper inequality `𝒟(a+y) ≤ I₀ + C(|a−1|+√𝒟(y)+𝒟(y))` holds numerically with `C≈1` on `a∈[1,1.1]`, `y∈[0,1.8·10⁵]`.
* Full-prefix Δ is `≥ I₀ − δ²/2 − .001δ² ≥ .3`.

✓ (16): under `𝔓_P` the j forced hits make `u_j≥a` automatic. The extra-hit LDP gives `exp(−.001w^{α_i}+O(w^{.6})+O(w^{.1}log w))`. ✓ (17): `j log(hw) − log j! = hw(a − a log a) − O(log j)`, and `a − a log a = 1−𝒟(a)`, which sums to `(1−η)w − B_i`. ✓ (18): the step from .0009 to .0008 needs `w^{.98} = o(w^{α_i})`, i.e. `α_i > .98`. This holds for `i≥2` (`α₂=.985`) but **not** at `i=1`. It is not used at i=1, but should be said (Fix 2).

**(19)–(20).**
* O(1) giant primes per c: every `q ≥ X p^{−o(1)}` and `F_g(c) ≪ pL`, so there are at most about 20. ✓
* Two labels: `Σ_{s,s′∈(S/2,S]} 1/[s,s′]` (replayed: 2.05, 2.47, 2.88 at S=200, 800, 3200) grows like log S, well within `w^{O(1)}`. With `φ(4D[s,s′]) ≥ 2φ(D)φ([s,s′])` and `φ(D)/D → 1` this gives `w^{O(1)}/D`. ✓
* The P-sum equals the model expectation of ordered allowed pairs. That expectation is `≤ A·H·H·O(W_D)` (first product A·H, band′ H, medium′ in one unit class mod D and O(1) dyads). Bands are disjoint from 𝓜, so the expectation factors as `𝔼H²·𝔼[1_u A W_D]`. ✓
* For good u, `Δ ≥ .3 > log φ(D)/w`, so (6)'s max is its second term. The bound `Δ ≤ I′` then gives `e^{wI′}/φ(D)`.
* The exceptional part is `√(L^{−100}·L^{30})`, negligible. ✓
* Assembled: `X/(EL)·e^{−2wI}·(w^{O(1)}/D)·e^{O(K₀)}·L e^{wI′}/D` equals (19). ✓
* Diagonal: `X/(DE) e^{−wI−B_i+O(w^.98)}`. It is dominated by (19) iff `w(I′−I) ≥ log D + O(w^{.98})`. This holds because `w(I′−I) ≥ (.55−O(δ_{i−1}/δ_i))w^{(1+α_i)/2} ≥ .5w^{.9925}`, while `log D ≍ w^{.991}/(log w)^{2i−3}`. ✓ The text omits the `O(w^{.98})` (Fix 2).

**Induction.**
* (7) vs (2) at i−1: `w^{α_{i−1}} = o(σ_i)` ✓. Pigeonholing g costs `2^{d_{i−1}}` ✓.
* (18) is negligible against the tuple lower bound since `σ_i = o(w^{α_i})` ✓. The profile pigeonhole costs `e^{O(w^{.1}log w)}` ✓.
* Cauchy gives `T²/(19) = (X/E)e^{−wI′−2B_i−O(σ_i+w^{.98})}`. Both D's cancel and the incoming `e^{−2wI}` cancels exactly against `T²` ✓.
* `2B_i ≈ w^{α_i}`, so this is (2) at i ✓. The next step needs `C·δ_i < .55δ_{i+1}`, true since `δ_i = o(δ_{i+1})` ✓.
* Exponent ladder replayed for i=2..7: `α_{i−1} < (α_{i−1}+α_i)/2 < α_i` and `(1+α_i)/2 > .98` hold throughout ✓.
* Last debt: `X L^{−I₀−o(1)}` since `wδ_r, w^{α_r} = o(w)` ✓.
* All implicit constants may depend on i ≤ r with r fixed first. This is stated ✓.
* Design point, a strength: actual c enter **only** through (13). The second moment and W_D live entirely in the independent model. No distribution among arrivals is assumed.

**Final lock (§7, last paragraph).**
* By hand: `4gU² = 4A(A/g)c² ≡ (A/g)c² (mod 4A−1)`. Multiplying `p+(A/g)c²` by the unit 4g gives `F_g(c)`.
* `x(4A−1) = Ap + gU²`, so `x = AV`.
* Common primes of V and c divide p, and `c<p`. Hence `d = (A/g)(c,V) = A/g`, credit A and debt c.
* `k≡3 mod 4` from `p≡1 mod 4`.
* CHARGE §3 (2): `R = A²c²/g ≤ p^{.2+o(1)}`, `x/k ≤ p^{.05+o(1)}`, so the larger left side is `≤ p^{.7+o(1)} < k`. g is squarefree, and `W=c>1`. ✓ Every minimizer then has credit a multiple of `gD = A`, which is stronger than "one exhibited".
* Distinct debts force distinct levels, so the r+1 levels are automatically distinct.
* Replayed 60 random toys (p up to 10¹⁷ in the six classes, `b|35·3`-type banks, g | b squarefree, s ≤ 4, c ≤ 12): integrality, `k≡3 mod 4`, `x=AV`, `(V,c)=1` and `d=A/g`, all asserted. A brute-force unrestricted minimum over both types, all `G|x`, `d|x/G` and debts ≤ c matched c on **29/29** toys satisfying CHARGE (2), with all minimizer credits ≡0 mod A and a Type II minimizer present. It also matched on 31/31 out-of-lock controls (negative controls are not informative here).

## 2. Stress tests and challenges

1. **Is (Q) plausibly false?** I ran a small-scale screen with `p ≈ 10^{60}`, `X = p^{.05} ≈ 10³` and `Q ∈ {60,120}`, so `p ≈ Q^{20}` as in the note. I used `M ∈ {97,150,211}`, `K ∈ {1,3,4}` and six random p and g, in the regime `MQ > X` where §8 says trivial counting fails. After excluding `q | MK`, the χ²/class across `(a mod M, v mod K)` averages 0.85 and the max |z| is 4.6, at expected counts 0.35–3.6 per class. No bias is visible. *With* `q | M`, a class is inflated to z≈11: the main term really does need `q∤M` (Fix 4). This screen is far too small to say anything about the `L^{−1000}` relative error. It only rules out gross structural obstructions.
2. **Strength of (Q).** The random model supports it: about `p^{.05−o(1)}` pairs per class, against `L^{−999}` relative error and `≤Z⁴` classes. But (Q) is lifted-root equidistribution of `z_q·q̄ (mod M)` at discriminant `p = Q^{20}` with `M > X/Q`. That lies beyond Duke–Friedlander–Iwaniec and Tóth (fixed polynomial, q→∞). It also needs GRH-strength cancellation in `(q/p)` for `q ≤ p^{.05}`. The note's labels ("open hypothesis, no proposed proof") and the §8 scale-barrier computation (`MQ/X ≫ S` for one label) are correct and not overclaimed. I agree with the reciprocity reformulation of the phase.
3. **Hidden use of actual-c structure?** None found. (16)–(18) and (20) are model statements. The only transfer is (13), which is two-sided via Bonferroni. §8's remark is correct: a one-sided upper bound with an arbitrary constant would not transfer exclusions. Its "upper bound in all classes ⇒ lower bound" trick costs a factor M, which is why `ε = XL^{−1000}/(ZMφ(K))` is needed. The arithmetic checks.
4. **Averaged variant (§8).** `Σ Err ≪ X L^{−10}` suffices. The smallest of the three comparison scales, (18) at `X L^{−I−o(1)}` and (19) at `≥ X L^{−I₀−o(1)}`, still exceeds `XL^{−10}`. ✓
5. **Significance.** Each step drops the debt by a factor of about 4 (`V_i`). Constants depend on r, and the numerics are vacuous (`w` astronomically large). No route to debt one is offered or claimed, and §8's last sentence says so. The triage NULL ("conditional partial descent") is right. If anything, the new *method* content is the separation "(Q) for multiplicity plus §3 for the bank's class saving". Keep it out of STATUS.

## 3. Required fixes (by location)

1. **§1, statement of (Q) and the Conditional theorem: quantifiers.** State that the implied constant in (Q) is a fixed C (absolute), and that "sufficiently large" means `p ≥ p₀(r, C)`, with (Q) needed *only at that p*. Currently "assume uniformly … for sufficiently large p" leaves the order of quantifiers implicit. §0's "one-prime" phrasing depends on it.
2. **§7 diagonal and §6 (18): slack.** Replace "`w(I′−I) ≥ log D`" by "`w(I′−I) ≥ log D + Cw^{.98}`". Justify it with `≥ .5w^{(1+α_i)/2}` and `(1+α_i)/2 ≥ .9925`. At (18), note that `.0009 → .0008` uses `α_i > .98`, i.e. `i ≥ 2`.
3. **§0 Result / §1 last sentence: "correction".** Say explicitly that "correction" means the coefficient `G=g | D_{i−1}` (menu `2^{d_{i−1}} = L^{o(1)}`). The multipliers `s_i ∈ (S/2,S]` come from a fixed range of size `L^{λ+o(1)}`, not a `(log p)^{o(1)}` menu.
4. **§5 proof of (13).** Add one line: `q > Q ≥ X/Z > Z ≥ M,K`, so `q ∤ MK` and the main term is independent of `(a,v)`. Also spell out the error bookkeeping: per-class error × class count = `XL^{−1000}`·(term model probability), summed with `≤e^{30w}`.
5. **§7 (20).** Spell out the pair count `≤ A·H·H·O(W_D)` (first product, band′, then medium′ in one unit class mod D and O(1) dyads), and say that P is a unit mod D because `4bs−1 ≡ −1`. Both are currently implicit.
6. **§0 Label.** Mention that the §8 sufficiency claims (one-sided and averaged variants of (Q)) are deductions relative to the same inputs, and that only the rest of §8 is Assessment. The §8 heading says this, but the Label line does not.

None of these changes a conclusion.

## 4. Coverage: what was and was not checked

**Checked by hand:**
* §5 (12)–(13), including moduli, Q-range, GRH main term, Bonferroni and (Q) error bookkeeping, and the incoming-list TV.
* §6 (14)–(18) inequalities.
* §7 (19)–(20), the diagonal, the induction exponent chain (4), the final lock algebra and the CHARGE §3 (2) size check.

**Replayed** in a single `uv` process, `ulimit -v 4·10⁶`, under 90 s each, scratch `/tmp/opusc_smooth.*`, scripts not committed:
* sympy resultant and `H_a` identity;
* numeric `𝒟` inequalities;
* `Σ1/[s,s′]`;
* α/σ/δ exponent ladder;
* 60 lock toys with brute-force unrestricted minima;
* the (Q) small-scale screen (36 configurations).

**Not checked:**
* §3's proof of (6) (only its statement is used);
* §4 (7)–(10) and their INTERSECT (9) / SIDESTEP (4) adaptations;
* the §2 launch via MESH and (9)'s derivation;
* the CHARGE §3 proof itself (I used its statement and toys only);
* Hughes internals;
* the truth of (Q) beyond the toy screen;
* any effective onset or asymptotic-scale numerics;
* priority/literature for (Q)-type root-equidistribution results at `p = Q^{20}`.
