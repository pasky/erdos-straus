# Hostile cross-lab review: z131 CORREL (commit 7cd06b59e)

Reviewer: Claude Opus (side agent z131-rcorrelb), independent of the Astra author.
Object: `notes/z131/CORREL.md` at 7cd06b59e. `git diff a0563abc2..7cd06b59e -- notes/z131 scripts data/z131` touches only this note. There are no scripts or data.
Source: Hughes arXiv:2612.15815v1. The PDF SHA-256 matches the note (`a30be129…5bda`). I read `h.txt` lines 1425–1530 (§4 model, Thm 24), 1780–1920 (Thm 28 statement, (U1)–(U5), Lemmas 29–30, start of §8), 1920–2374 (§8 in full through the end of the major arcs), 2449–2460 (Lemma 35) and 2728–2745 (Remark 44).

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and precision only. I found no substantive gap in §2.1 steps 1–4, in §2.2, or in §§3–5. Triage NULL for STATUS (pointwise sign input), as proposed. No CLAIMED proof of ES; the scope disclaimers are correct.

## 1. What §2 really is, and whether "not Thm 28" is right

Two points make the note's statement that Thm 28 does not apply correct:

* Thm 28 fixes ν: "implied constant and the threshold for x depending only on ν" (l. 1797), and Remark 44 says "We have not attempted an extension to |ν| ≤ L^C".
* Thm 28 requires admissible (Möbius-type) α. The saving in its major arcs comes from M_α through Lemma 30, together with the large-values Lemma 34 for the band sum (pp. 37–38).

§2 makes two changes:

* **(a)** It checks that every ν-dependence in pp. 30–37 is polynomial in |ν| or e^{o(L)}.
* **(b)** It replaces the major-arc saving with a pointwise GRH bound for B_λ on band primes, which uses ξ=χ=(·/p).

Both changes are needed, and I agree that both work.

The point that the minor arcs do not use the structure of α is confirmed by the source. α enters only through f_σ (8.3), (8.4) and sup|f_σ|. Primitivity uses "only roughness of k and s" (l. 2040). The randomisation of ξ∈𝔻 to unimodular σ is unnecessary for ξ=χ, whose values on band primes are ±1 because p is far above the bands.

## 2. ν ledger: every occurrence of ν in pp. 30–37, checked against the note

| place in Hughes | ν-dependence | note | check |
|---|---|---|---|
| shared-prime pairs, p. 30 | needs (d,ℓ)\|ν ⇒ 1 | step 1 | ✓ band primes > f=exp(l^κ/4) ≫ \|ν\| |
| comparison count, p. 31 | O(\|ν\|) values of ℓ′ per k′ | step 1, l^C | ✓ |
| primitivity, p. 32 | \|t\|≪\|ν\|Y=o(Z) | step 2 | ✓ Y≤exp(O(l^.2)), Z=exp(l^.95) |
| Lemma 31(i),(iv),(v) | list primes ∤ ν; C={(z₁,ν)=1} | step 3 | ✓ the lemma is stated for general ν |
| (8.2) kernel invariance | ν-free, including the comparison term | step 3 | ✓ (proof of (v), ll. 1995–2000) |
| real root, C_pos | depends on ν, \|z₁\|≪\|ν\|Rd₀Y | step 3 | ✓ Thm 24 is "uniformly in … ϱ and Z" (l. 1513); larger box ⇒ only exp(O(R log l)) in (U3) |
| (8.5) bad set | r↦−νr preserves Haar measure | step 3 | ✓ |
| Lemma 32 boundaries | derivatives ≪\|ν\|\|z\|=e^{o(L)}; ρ′=−ν/τ² | step 3 | ✓ |
| moments→pairings | an edge meets O(\|ν\|) intervals | step 4 | ✓ gives \|ν\|^{1/2} in (8.11); the note's l^C is generous |
| arcs 𝔐_ν | O(\|ν\|l^{2A₀}) arcs, q≪\|ν\|l^{A₀}, separation ≫ν^{-2}l^{-2A₀} | §2.2 | ✓ Y≥f is superpolylog |
| q<f, q<Z (units) | needs q≤\|ν\|l^{A₀}<f | §2.2 "already units" | ✓, but implicit (fix F3) |
| Fourier kernel, p. 36 | ψ_ν has support ≍\|ν\|, so the support is not compact uniformly | §2.2 | ✓ ∂^j ≪(l^{A₀}\|ν\|)^j, \|F\|≪l^C; the note's H₀=A₀+2C+3 is safe |
| q⁶ characters, τ(q)² | polylog in \|ν\| | §2.2 | ✓ |

Coverage: I found no ν-occurrence in pp. 30–37 that the note misses. The claim "These choices do not depend on ν" (Hughes l. 2267) concerns E\*, A₀ and K₀. The note's E>2D+2C+20 absorbs the extra |ν|≤l^C factors.

## 3. Steps 3–4 and the moment theorem, line by line

* **Thm 24 hypotheses at C=1:**
  * R=⌈l^{.3}⌉≤l.
  * R(J+1)^{-K}≤1 for K≥7.
  * f≥l^{4K+1}, because f is superpolylog.
  * κ=.05<κ₀=min(ϑ,(1−2ϑ)/3)=.2 (l. 356).
  * 2ϑ+3κ=.55<1.
  * (U5): 16=8c.
* **The three (4.5) terms at E, A₀>E+2, K≥(2E+4)/κ:**
  * l^{.2−A₀}.
  * √(l^{.3}·l^{−(2E+4)})=l^{−E−1.85}.
  * l^{K+3A₀+1}e^{−l^κ/80}.

  All three are o(l^{−E}) ✓. Hence M_R≤l^{−2RE}. The (8.6) error x^{−1/4000} is far smaller, because R log l=o(l) ✓.
* **Lemma 35 / cube count:**
  * There are 3·(1/3600)=1/1200 cubes, so the arithmetic error is x^{−1/600+1/1200}=x^{−1/1200}.
  * The boundary error x^{−1/3600} dominates and is still ≤x^{−1/4000} after e^{o(L)} path mass ✓.

  I replayed these numerically (uv, <1 s).
* **Hölder in (8.11):** (max #_j)^{1/(2R)}≪1, because J l^ϑ/R=l^{−.05} ✓. With sup|f_σ|=1, the bound is d₀Yx·|ν|^{1/2}l^{−E}.
* **(8.12) and the 1−w(a,b) errors:** each is ≪xY·polylog·f^{−1/3}, which is superpolylog small ✓.
* **Conclusion:** Q_Y−Q_maj ≪ xY l^{1+C−E} ✓, and Q_Y≪xYl^{−2D−6} gives (2) after Cauchy and O(l) dyadic Y ✓.

## 4. §2.2 major arcs (the genuinely new step)

* B_λ(t) has a pointwise saving, uniform in |t|≤x². This saving is correct under GRH:
  * χψ (modulus pq, q<p) is nonprincipal by ramification at p.
  * Imprimitivity only adds Euler factors at p|q<f, which are irrelevant to primes r>f.
  * With Perron at height y, shifted to σ=3/4, and L′/L≪log(Q′(2+|τ|)) from Borel–Carathéodory (the disk of radius 1.49 reaches σ=.51), the sum is ≪y^{3/4}l^{O(1)}, against y≥f/4=e^{l^κ/4}/4.
  * Total variation (1+|νλ|)≤l^{C+A₀} under partial summation is harmless.
* With sup|B_λ|≪l^{−H}, (8.15) is no longer needed: (8.14) times sup² suffices. Tails come from the decay of F and (8.14) on dyadic blocks ✓.
* Only one side (b) needs the saving; the a-side bound can be trivial ✓.
* Sanity check against my falsifier, α=χ̄, β=χ̄·1_rough, γ=χ: this turns (2) into a marked two-point correlation Σχ(n)χ(n+ν)·#{a|n+ν} at length p^{.05}. That is far beyond Burgess, and I know of no unconditional or classical-GRH result of this shape. So (2) is strong. It is nonetheless consistent within Hughes's framework: the minor arcs are uniform in ξ, and the only χ-input is the band-prime GRH saving. Its truth therefore rests on Hughes's §§4–8 machinery (unrefereed). The label already says so, and the dependence should be stressed (fix F5).

## 5. §§3–5 checks

* **§3:**
  * The identity u·n_s+(u−s)=s·n_u ✓.
  * B|b ⇔ mk≡−u mod 4suB ✓.
  * k∈Q is a unit mod 4suB, which forces u|m ✓.
  * The tested primes avoid u and k, so the tests sit on m ✓.
  * On the right side, s|h is automatic, and Σ_{a,h}χ(a)γ(h)=χ(n_u)W(n_u) with at most one a ✓.
  * Roughness: Q⊂(X^{.18},X^{.19}], and X^{.18}≥x^{1/6} ✓.
  * Perron: errors are O(x^{−2}) per box, and the a,h sum is ≤1 here ✓.
  * D=D₁+10A+20 covers L^{3A} pieces, log³ and |U|≥XL^{−A} versus x≤XL^{2A} ✓.
* **§4:**
  * Disjointness of the classes mod q, since q>|s−u| ✓.
  * TV O(1/q²) ✓.
  * The subset-inversion truncation (1+3^r)C(T,r) uses C(T,j)≤C(T,r)C(r,j) ✓.
  * (9e/C_A)^{C_A w} saves any power of L ✓.
  * The CRT term count X^{.38+o(1)} ✓.
  * Variance: E(T₀−Mm₀)²=6Mm₀−Mm₀²+O(M²L^{−D₁}) ✓.
  * Chebyshev gives 1/(Mμ) ✓.
  * Each sign has mass ≥Mm₀/4 ✓.
* **§5:**
  * μ formula via ∏(1−1/q)·e_j(1/(q−1)) ✓.
  * Tail: (O(log w))^r/r! with r=w/√log w is L^{−(1+o(1))√log w} ✓.
  * The 4r→r-smallest product ≤n^{1/4} ✓.
* **Interface (4a), replayed:**
  * D(.55)=.121190, D(.5505)=.120891, and the cost at η=5·10⁻⁶ is .120894<.121.
  * The margin over D(.55) is 2.96·10⁻⁴>0, so the count ≥|S|L^{−D(.55)} survives L^{o(1)}.
  * .36−.1209=.239>.233 ✓.
  * δ=.23, ρ=.5 gives .3834<.39 ✓.
  * 𝓜⊂(L^{19},X^{1/w²}]; the bands lie in 𝓜; ω_𝓜 is exact ✓.

## 6. Required fixes (all form or precision)

* **F1 (§2, §3, notation).** Several symbols are overloaded:
  * M is the multiplier count (§1, §§3–5) and the α-length (x=MN′, also used in §3).
  * C is the shift exponent here but Hughes's coefficient-size exponent in the cited (8.4), (8.11), (8.14).
  * D is used for the decay, D(a,b), Hughes's list D (renamed D₀ only partly) and D(t) in §5.
  * Q is both the prime range and Q_Y.

  Rename locally, e.g. M_α, C_ν, and say once that Hughes's C=0 here because the weights are 1-bounded.
* **F2 (§5, ¶1).** "q>L^{10A+20}" contradicts P₀=(L^{10A+9},…] in §1. Use L^{10A+9}; the argument is unaffected.
* **F3 (§2.2, ¶1).** State explicitly that q≤|ν|l^{A₀}<f<Z, so that a, b, k, s are units mod q. Add the same justification (f>|ν|) for "list primes coprime to ν" in step 3.
* **F4 (§2 Lemma).** State uniformity in p (and χ) as well as in ν and the weights. Name the GRH input exactly: GRH for the characters χψ of modulus pq, with q≤l^{C+A₀}, used only in B_λ.
* **F5 (§0 Label).** Cite precisely what is used:
  * the proof of Thm 28 on pp. 30–37, not just the "determinant argument";
  * Lemma 25 and (5.4), which step 4 uses;
  * Lemma 32's proof.

  Add one sentence that (2) is a marked two-point correlation of (·/p) at length p^{.05}, far beyond classical tools, so its correctness is exactly as strong as Hughes's unrefereed §§4–8. Set Review to this file.
* **F6 (optional, §2.1).** Add the ν-ledger table (§2 above) or an equivalent to the note. The present diff format forces the reader to re-derive which occurrences were checked.

## 7. Not checked

* The proofs of Hughes's Thm 24, Lemmas 25–27, (5.4) and Lemma 35 (taken as given).
* Hughes's §2 band set-up beyond (U1)–(U5).
* Pages 37–38 past l. 2374 (Lemma 34 is not used by the note).
* The Fourier-transform derivative bounds were checked heuristically, not written out.
* The SIGN, BIT, DENSE and COVER interfaces beyond the numerics of (4a).
* Lean: nothing is formalised.
