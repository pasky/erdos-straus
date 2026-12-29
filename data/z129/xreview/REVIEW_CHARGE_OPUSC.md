# REVIEW_CHARGE_OPUSC — hostile cross-lab review of z129 CHARGE at `eed908813`

Reviewer: Claude Opus (cross-lab for Astra-authored work), independent reviewer C.
Object: `git show eed908813:notes/z129/CHARGE.md`. The range diff `8c30c331b..eed908813` touches only this note: §0 Result, Label and Scope, the F1 screen line, and the new §5. No scripts or data changed in the range.

**Verdict: ACCEPT-WITH-FIXES** for §5 (Theorem, §5.1, §5.2, Consequence), checked at careful-sketch level for the analytic sampling and line by line for the arithmetic. **ACCEPT** for §3, the dependency, checked line by line. **Triage NULL (partial descent only): agreed.** STATUS delta none: agreed. No CLAIMED proof, no major flaw, no service issue.

## 1. Coverage

| item | depth |
|---|---|
| §0 Result, Label, Scope, screens F1–F4 (as changed) | read critically against §5 |
| §1 lock | quick hand check (congruence and size, `bd∣D`) |
| §3 unrestricted lock and proof | line by line, including both cases, both types and the nonvanishing of the I dividend |
| §5 Theorem (5), (6), uniqueness | line by line |
| §5 Consequence and both bullets | line by line, including the chain-length bookkeeping |
| §5.1 sampling, Fourier errors, sieve | exponent level. The GRH ψ(x,χ) bound is taken in its standard form, the fundamental lemma is used as a black box, and constants are not re-derived |
| §5.2 discrepancy adaptation, interval, subcube gcd argument, final gcd | line by line for the arithmetic, exponent level for the Fourier and Markov steps |
| REMDESC §1 state definition; DEFECT §3 root sampling; RETUNE §0; SWAP §1 | read as dependencies only, not re-reviewed |

**Not checked:** §2 and §4, apart from the §4 sampling exponents that §5.2 reuses. SWAP §§2–4 and DEFECT §3 themselves (their reviews are recorded there). No independent proof of the GRH estimates, Erdős–Turán or the fundamental lemma. No numerical check of any asymptotic range: the regime `J≥J₀/2` needs `log p` astronomically large. No priority audit beyond reading RETUNE §0, REMDESC §0 and DEFECT §0.

## 2. §3 (dependency): correct

* (3), II case. `x≡−R mod k`, since `(t+1)/4∈ℕ`. Also `(x,k)` divides `(p+k,k)=(p,k)=1`, so Gd is a unit mod k and `k∣v+dh²` follows from `Gd(dh²+v)≡0`. I case: multiplying `1+4Gd²h²` by v gives `v−4Rdh²` mod k. ✓
* The I dividend is nonzero: `v=4Rdh²` would give `R∣x`, so `U∣x/g`, so `W=1`. ✓
* The dichotomy. II gives `v+dh²≥k`. I gives `|v−4Rdh²|≥k`. If `v<k/2`, then `d>k/(2W²)` resp. `d>k/(8RW²)`, and the weaker of the two is the one stated. ✓
* First case. `d=x/(Gv)≤2x/k`, so `4Gu²=4xdh²/v≤16x²W²/k²`. Then (2) kills I and forces `Gu²=R` in II. Next `G=gb²`, `bu=U`, and `bd∣(U,x/g)=D` (since `d∣x/(gb²)`), so `h≥W`. ✓
* Second case. `Gv²≤x²/d²`. Multiplying (3) by Gv and using `Gvd=x≡−R` gives the stated congruences. (2) leaves only `Gv²=Rh²`, so `x/g=bdUh`, which contradicts `W>1`. ✓
* The final remark (no ES completion at this x via SCARCITY §1) is scoped to one x. ✓

## 3. §5: the main deductions

**Arithmetic of (5).** I verified the following by hand:
* `x=kDs−U²` with `s=(t+1)/(4D)`.
* `(U,k)∣(U,p)=1`, so `(U,x)=(DBz,Ds)=D·(Bz,s)`. The condition is therefore exactly `(Bz,s)=1`.
* `(B,s)=1` because s is `p^δ`-rough and `B≤Z<p^δ`.
* `k≡3 mod 4`, since `p+4U²≡1` and `t≡3 mod 4`. Also `0<k<p`.
* `W=Bz>1`.
* Sizes: `x/k<(t+1)/4≤p^{.05}`, `R=U²≤p^{.1}` and `k≥p^{.95−o(1)}`. Hence both sides of (2) are at most `p^{.5+o(1)}` (the larger one) and `p^{.3+o(1)}`. ✓

**(6).** With `U∈(t/6,t/5)` we get `e∈(t/20+1/4, t/12+1/4)`. That is inside the stated `(t/20,t/10)` and gives `e<U<v`. ✓

**Uniqueness.** I read "sorted compact Type II state" as a REMDESC §1 Type II state at primary k: G squarefree, `u<v`, `k∣u+v`, `4G(uv+ke)=p+k`, `e≥0`.
* `Guv≤x` and `v≥k−u>k/2` give `Gu≤2x/k≪t`.
* The congruence `k∣Gu²−U²` (from `4Guv≡p` and `v≡−u`) together with `Gu²,U²<k` forces `Gu²=U²`.
* Then G is a square, hence 1 if squarefree. `G(ju+e)=(t+1)/4` with `U>t/6` forces `jb=1`. ✓
* The remark "G=b²" covers all nonsquarefree G, because `Gu²=U²` forces G to be a square. ✓

**Consequence.**
* The ratios are `W_old/W_new ≥ (5/6)(t_old/t_new)(D_new/D_old) ≥ (5/12)L^{20}` and `e_old/e_new ≥ L^{20}/4`. ✓
* `WD/t=U/t∈(1/6,1/5)`, and `W≥p^{.025−o(1)}/Z`. ✓
* "Our k increases as t decreases" holds, since `k≈p/t`. ✓

**§5.1.**
* The atom mass is `O(log L/L^{19})`.
* The mean of a twisted or untwisted nonprincipal character is `O(L^{12}/L^{19})`. The twist `χ·(−p/·)` is nonprincipal because `p∤A` and `(−p/·)` is ramified at p. ✓
* Exponents: `(L^{−7})^{J₀/2−2}=p^{−7/800+o(1)}=p^{−.00875+o(1)}`. Against `φ(A)≤p^{.002}` the relative error is `p^{−.0067}`, within the stated `O(p^{−.005})`. ✓
* Densities: `β(l)=φ(M)/φ(Ml)` is `1/l` for `l∣M` and `1/(l−1)` otherwise. `β(2)=1/2`, since 2 always divides M, so `β<1` throughout. The dimension is 1. ✓
* Error total: `Σβ(a)≪L`, and with `ω(a)≤L` the total is `≪L·p^{−.005}+L²J log L/L^{19}=o(L^{−2})`. ✓
* The fundamental lemma with `s=.001/δ>10` gives `≫V(p^δ)≫_δ 1/L` (Mertens and the twin-type product). Repeats cost `O(J²log L/L^{19})=o(1/L)`. ✓

**§5.2.**
* For J at least `J₀/2`: `P≤L^{2.5J}` and `(L^{−7})^{7J/8}=L^{−6.125J}`, so the `(1+o(1))/φ(PM)` bound holds uniformly in J. The note's worst-case pair `p^{.00625}` vs `p^{−.0076}` is conservative but still has a positive margin. ✓
* The multipliers `(4DB)^{−1}` only permute units in each cosine, and the shift `−2^{−1}` is a phase. I replayed this numerically (§5 below). ✓
* The second moment over a uniform unit is `≤(1/2)(1−1/(ρ−1))`, which gives `(1/√2)^{n−o(J)}≈exp(−.043J)≤exp(−.04J)`.
* Markov at `e^{−.02J}`, the union over `j≤e^{.005J}` and Erdős–Turán give a bad mass of `O(e^{−.015J})=o(1/L)`.
* The interval has length `1/(60DB)≥e^{−ηJ₀}/60`, which beats `e^{−.0025J₀}` for `η≤10^{−4}`. ✓
* The subcube argument: residues agree mod `t/Q`, so `0<|m|<Q<l`, and with `(t,l)=1` at most one z per subcube is divisible by l. There are at most `.05/δ` primes `l∣s`, so the excluded fraction is `O_δ(2^{−⌊δJ⌋})`. Against `e^{−ηJ₀}` this needs `η<.34δ`, and the note's `η<δ/100` is sufficient. ✓
* The roughness and good-discrepancy events intersect with positive mass. Roughness depends only on t, not on the signs. ✓

I found no mathematical error in §5 or §3.

## 4. Required fixes

1. **§5 Consequence, first bullet, and §0 Result ("≫log p/log log p successive doublings").** The chain length is limited by Z, not by the `J₀/2` available values of J. Doubling with `B=2` needs `2^{i+1}≤Z` at step i, so the chain has at most `log₂Z−1≈1.44ηJ₀` steps. That is a tiny fraction of `J₀/2`, since `η<δ/100<10^{−6}`. "Taking r=2 until the last step" is only consistent if the chain stops at that length. State the length explicitly. Also say that the implied constant is `≍η/(400 log 2)`, which is ineffective in the sense that η is fixed only after δ from the fundamental lemma.
2. **§0 Result and Scope.** Say plainly that each level in the "repetition" is an **independent** application of the single-level Theorem with a prescribed `(D,B)`. Consecutive levels are linked only by the numerical choice `D_new=D_old·r` with `r∣W_old`; the roots, ks and states are not linked. Also say that throughout, credit is at most `Z=p^{o(1)}` while debt is at least `p^{.025−o(1)}`, so "doublings of credit" must not be read as a transfer of the debt. This is already in the §5 body and needs to be in §0.
3. **Notation collisions inside §5.** ρ is the exponent `10^{−10}` in §2 but the prime variable in §5.1 ("`(−p/ρ)=1`"). In §5.2, `a` is both the squarefree sieve modulus (§5.1) and the number `⌊δJ⌋` of unfrozen signs. The symbols P, M, B and D carry different meanings in §§2, 4 and 5. Rename at least the §5.2 `a` and the §5.1 ρ.
4. **§5 Theorem, "sorted compact Type II state".** This is undefined in CHARGE. Point to the REMDESC §1 state definition (G squarefree, `u<v`, `k∣u+v`, `4G(uv+ke)=p+k`, `e≥0`). State that the uniqueness uses only `e≥0` and the sorting, and that "primary k" is REMDESC's t.
5. **§0 Review line.** Record this review. Also record that §5 is checked at careful-sketch level for the analytic inputs.

## 5. Recommended, not required

* **Unique minimizer (a free strengthening that supports "paid").** In general a §3 lock can have several minimizers with **different credits** `bD`, via `G=b²`, `u=U/b`. My toy replay found 10 of 33 locked §5-shaped instances with non-squarefree D and non-rough s. One is `p=423054643489`, `t=5183`, `D=9`, `z=109`, with minimizers `(G,u,d)=(1,981,9),(9,327,3),(81,109,1)` and credits 9, 27, 81. Under (5), however, s is `p^δ`-rough. Then for each prime `q∣D` we have `v_q(x)=v_q(D)`, because `q∤ks` and `v_q(U²)≥2v_q(D)`. `G=b²` therefore forces `v_q(bd)≤v_q(D)−v_q(b)`, so `b=1`. **The minimizer is unique (G=1, u=U), with credit exactly D.** Adding this one line makes "r and the whole old D are paid" a statement about every minimizer, not just the exhibited one. Toy confirmation: with `(s,D)=1`, 23 locked instances had 0 alternative minimizers. In §4 the wording "credit of exhibited minimizer" is correctly hedged.
* **(6).** The true upper bound is `e<t/12+1/4`, so `t/10` is loose but correct.
* **Priority and comparison.** The §5 gain over RETUNE §§1–3 is (i) the **unrestricted** lock: the exact minimum over all credits, versus RETUNE's comparison only up to credit Z; (ii) `≫L/log L` versus `≫√(L/log L)` stages; (iii) compact uniqueness. The cost is the GRH input. Saying this in one sentence would make the comparison fair. REMDESC §17 (a larger odd prescribed paid part, under its Type I hypotheses) is not compared and could be cited.

## 6. Falsifier and label check

* **F1.** At `p=n²` we have `(−p/ρ)=(−1/ρ)`, so every split prime is `1 mod 4` and t cannot be `3 mod 4`. ✓
* **F2, F3, F4.** These are unaffected by §5: it uses the square 4 and the primality of p (for `(U,k)=1` and the ramified twist), and it makes no restricted-hit claim. ✓
* **Label.** "§5 PROVED rel. the same inputs, GRH prime-character estimate, Mertens and fixed-dimensional lower fundamental lemma" is accurate. PNT is also used in the marker-prime bullet; it is covered by "same inputs".
* **Scope.** "In §5 both endpoints are compact but the whole price is not transferred" is accurate.
* **ES.** Nothing in §5 approaches debt 1. W is at least `p^{.025−o(1)}` at every level, and each level is a deliberately rigid level chosen by sampling. NULL is the right triage. Not a STATUS item.

## 7. Independent replays (toy arithmetic only, not asymptotic)

Scratch directory `/tmp/charge_rev.HKHXMJ` (mktemp). All runs used `uv run --offline --no-project --with sympy --with numpy`, `ulimit -v 3000000`, one process, each under 90 s, RNG seeds fixed (12929, 5).

* **§3 lock, brute force.** Exhaustive over both types, all `G∣x`, all `d∣x/G` and debts `h≤W`, with `u=dh` and `(u,x/G)=d`. The cases cover random Mordell-class primes `10^5…10^{14}`, `t≡3 mod 4` up to 400, and `g∈{1,2,3,5,6,7,10}` with `g∣x`.
  * Positive check: **2361** instances satisfying (2), with **0** failures of "min debt = W". Every minimizer was Type II with `Gu²=R`.
  * Negative control: of 19402 instances violating (2), **222** have min debt `<W`. So the brute force does detect failures, and the size condition is not vacuous. I hand-checked one: `p=583969`, `t=223`, `U=54`, `k=2671`, `W=27`, `G=5`, `u=7` gives `p+980=219k`.
* **§5-shaped instances.** `t` is a product of 1–3 split primes with `t≡−1 mod 4D`, `D≤6`, `B≤3`, and z odd in `(t/(6DB),t/(5DB))`.
  * The identity `(U,x)=D ⟺ (Bz,s)=1` held in **52/52** instances; 15 had `(Bz,s)>1` and `(U,x)≠D`.
  * Among the 37 with `(U,x)=D`, the brute-force enumeration of REMDESC II states (all squarefree `G∣x`, all `u≤√(x/G)`, all `j`) gave exactly the single state `(1,U,k−U,(t+1)/4−U)` together with (6) in **37/37**.
  * The 5 of these that satisfy (2) were all locked.
* **§5.2 Fourier formula.** Six-prime t, `DB=6`, 30 tuples × 24 frequencies. The direct average of `e(j·[(z−1)/2]_t/t)` over the `2^6` roots of `4(DB)²z²≡−p` matched `|∏cos(2πj·(4DB)^{−1}s_i(t/ρ_i)^{−1}/ρ_i)|` in **720/720** cases.
* **Subcube gcd claim.** 18912 (subcube, prime `l>Q`, `l∤t`) checks, with no subcube containing two roots divisible by l.
* **Minimizer multiplicity.** See §5 above: 10/33 instances had multiple minimizers when s was not rough, and 0/23 when `(s,D)=1`.

None of these touch the asymptotic GRH sampling. They check only the algebra, the lock and uniqueness mechanisms, the CRT Fourier identity and the subcube counting.
