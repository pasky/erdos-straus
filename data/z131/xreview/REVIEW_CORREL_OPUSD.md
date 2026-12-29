# Hostile cross-lab review: z131 CORREL (`notes/z131/CORREL.md` at `7cd06b59e`)

Reviewer: Opus D (Claude), reviewing Astra-authored work. Reviewed object: `git show 7cd06b59e:notes/z131/CORREL.md`.
`git diff a0563abc2..7cd06b59e` touches this one file only (+163 lines). There are no scripts or data.
Primary source: Hughes, arXiv:2612.15815v1, `h.pdf` (SHA-256 `a30be129…64c5bda`, matches the note) and `h.txt`.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor or about clarity. I found no gap in the deductions of §§1–5 and no
mismatch with Hughes in the ν-uniformity bookkeeping of §2. The label stays as the author proposes: PROVED relative to
Lean-checked Dirichlet GRH, the unrefereed Hughes §8/Thm 24 machinery (assumed correct here, as instructed), and
classical inputs. Triage stays NULL for STATUS (a pointwise input lemma). No ES claim is made or implied.

## 1. Coverage

**Read line by line:**
* the whole note;
* Hughes:
  * pp. 23–24: the §4 model, the kernel (4.1), (4.2), M₁, the statement of Thm 24 with its hypotheses, and the
    proof-of-Thm-24 constants paragraph;
  * pp. 28–37: the §8 admissibility definition, the Thm 28 statement, (U1)–(U5), Lemmas 29–30 (to see where
    admissibility enters), and then Cauchy, Lemma 31, Endpoints, Primitivity, Good states, Real root, Lemma 32 with
    its proof, Moment, Moments to pairings, Removing restrictions, and Major arcs (8.13)–(8.15);
  * the statement of Lemma 35, Remark 44, and the abstract with Thms 1–2;
* z84 `LIT_SCOUT.md` §2, for what "Lean-checked Dirichlet GRH" covers. It covers all moduli and all characters,
  imprimitive ones included, which is what §2.2 needs for χψ mod pq.

**Not checked:**
* Hughes's proofs of Thm 24 (§§5–7) and Lemma 35, and the correctness of Hughes overall (assumed);
* the downstream notes COVER, DENSE, BIT and SIGN, and whether (4a) meets COVER §2's actual hypotheses;
* the F1–F4 screens beyond plausibility.

**Replayed** (`uv`, one process, under 1 s, `mktemp -d`):

| quantity | value | agrees with the note |
|---|---|---|
| D(.55) | .1211896 | ✓ |
| D(.5505) | .1208910 | |
| D(.5505) − .5505·log(1−5·10⁻⁶) | .1208937 < .121 | ✓ |
| .36 − that cost | .23911 > .233 | ✓ |
| δ + D(.5) at δ = .23 | .38343 < .39 | ✓ |
| band probability (log 2)/2 | .3466 | |
| log(.19/.18) | .0541 | |
| κ₀ = min(ϑ, (1−2ϑ)/3) | .2 > κ = .05 | ✓ |
| 2ϑ + 3κ | .55 < 1 | ✓ |

## 2. §2, the bilinear lemma: where ν enters Hughes §8 and what the note does with it

I agree that Thm 28 does not apply as stated, for two reasons:
* its implied constants depend on ν (p. 28: "Implied constants may depend on ν"; Remark 44);
* its major arcs need α to be admissible, i.e. Möbius-type; Lemma 30 is used in (8.15).

I went through every occurrence of ν in pp. 30–37:

| place in Hughes | ν-dependence | the note | check |
|---|---|---|---|
| (a,b)>1 divisor moment, p. 30 | (d,ℓ)∣ν needs band primes >|ν| | step 1 | ✓ (f=exp(l^κ/4) ≫ l^C) |
| comparison absolute sum, p. 31 | O(|ν|) choices of ℓ′ per k′ | factor l^C | ✓ |
| Lemma 31(i)–(v), (8.2) | exact algebra; needs (D,ν)=1 | step 3 | ✓; the kernel after gE is ν-free, comparison term included |
| Thm 24 | "uniformly in … ϱ and Z"; p. 24 says only e₁∈𝒵 and 1/16≤τ′/τ≤16 are used | ϱ=νr, larger box | ✓ (4.2) gives ≤16 per determinant, whatever the box size |
| C_pos | chosen depending on ν | C_pos=O(1+|ν|) | ✓; extra absolute mass exp(O(R log l))=exp(o(l)) |
| (8.5) at the root | r↦−νr preserves Haar measure | step 3 | ✓ |
| Lemma 32 boundaries | derivatives ≪|ν||z| | step 3 | ✓ exp(o(l)); cube count x^{1/1200}, net x^{−1/1200} |
| (8.7) model mass | ψ₁ support is ν-free after (v) | step 3 | ✓ |
| Moments to pairings | O(|ν|) interacting intervals | ∑‖h_j‖² ≪ (1+|ν|)‖f‖² | ✓ (costs only |ν|^{1/2}) |
| major-arc count and denominators | O(|ν|L^{2A₀}) arcs, q≪|ν|L^{A₀}, q⁶ characters | §2.2 | ✓; arcs disjoint, q<f, units ok |
| kernel K(z,ζ) in (8.13) | support |ζ|≪1+|ν|, not a fixed compact set (Hughes's text assumes fixed ν) | H₀=A₀+2C+3 | ✓, and the derivative bound is generous |

**Admissibility of α in the minor arcs.** Hughes uses it only in (8.15), through Lemma 30. In the minor arcs he states
that only the roughness of k and s is used (p. 33), and ξ is an arbitrary multiplicative function on A_T. So taking
σ=χ on band primes without the convexity step is legitimate.

**Major-arc replacement, §2.2.** The note bounds B_λ(t) pointwise by ≪ f^{−1/4} l^{O(1)} for |t|≤x². Checked:
* b=dr with r∈P₁. Nonemptiness forces Y/d≥f/4. The weight ψ₀(dr/Y)e(νλdr/Y) has total variation ≪1+|νλ|≤l^{C+A₀}.
* χψ is nonprincipal because p∤q (q≤|ν|l^{A₀}<p).
* The GRH input is sound: |log L| is bounded by Borel–Carathéodory on radius 1.49 about 2+iτ, which stays in
  σ>.51; Cauchy then gives L′/L≪log(Q′(2+|τ|)) for σ≥3/4. Perron with n^{it} inside the Dirichlet series avoids the
  (1+|t|) loss, and shifting to 3/4 crosses no pole.
* With (8.14) on intervals of length ≍x l^{H₀+1}, Cauchy and the F-decay tails, the bound saves every log power.

This is genuinely simpler than (8.15) and replaces the Möbius saving on α by χ-cancellation over band primes.

**Constants, step 4.**
* E>2D+2C+20 gives 1+C−E < −2D−6.
* A₀>E+2 makes l^{ϑ−A₀}=o(l^{−E}).
* K≥(2E+4)/κ gives √(R(J+1)^{−K}) ≈ l^{(.3−κK)/2} = o(l^{−E}).
* The third term is killed by f=exp(l^κ/4).
* R=l^{.3}≤l, so Thm 24 with C=1 applies.
* f≥L^{4K+1} holds.
* The error x^{−c₁} in (8.6) is below l^{−2RE}=exp(−O(l^{.3}log l)), so (8.10) holds.
* The final shape Q_Y−Q_maj≪xY l^{1+C−E} is right, and Cauchy over O(l) scales Y then gives (2).

**Hypotheses.** All hold:
* κ<κ₀;
* c=2 and the spacing 16=8c (U5);
* the start w₁∈[l^κ/4,l^κ] lies inside Hughes's [C♭log L, L^κ];
* 2w_K≤l^ϑ for large l;
* β is Z-rough;
* M, N′ ≥ x^{1/6}.

**A plausibility hazard (not a flaw).** Together with §3, (2) gives a *GRH-conditional, positive-density-marked
two-point correlation estimate for the Legendre symbol at length p^{1/20}*, far below Burgess's range. For fixed ν that
is the χ-analogue of Hughes's Thm 2. The reasoning is coherent: the minor arcs are agnostic to ξ, and GRH makes χ
non-pretentious on primes ≥exp(l^κ). But the consequence is strong. It rests entirely on Hughes's unrefereed §8 and
Thm 24, and I did no priority check. This should be said in §0 (fix 5).

## 3. §3, pair weights, and §4, moments, CRT and variance

* **Translation.** u·n_s+(u−s)=s·n_u, so mk=u·n_s and ν=u−s, with 1≤|ν|≤L^A. B|b ⇔ mk≡−u (mod 4suB), which forces u|m
  since k is a large prime; the map from (b,k) to (m,k) is bijective for k∈Q, k|n_s. ✓
* **The profile tests at n_s depend on m alone.** k>X^{.18} lies above P₀ and the bands, and u<L^A lies below. ✓
* **h side.** γ(h)=1_{s|h}·χ(h/s)·Q-count(h/s)·F(h/s)·1[no band prime divides h/s]. Then ∑_{a∈𝒜}χ(a)γ(h)
  reproduces χ(n_u)W(n_u) exactly. If each band has exactly one prime, to exponent one, there is exactly one such a;
  otherwise there is none. The factor 1/6 normalises it. ✓
* **Sizes and Perron.** N′≍X^{.18}>x^{1/6}≈X^{.1667} and Z-roughness hold. Perron at half-integer endpoints costs
  O(log x) mass and O(x^{−2}) per box. The losses 4suB≤4L^{3A}, the boxes and Perron are covered by
  D=D₁+10A+20. ✓
* **(4), arbitrary F.** The subset-inversion truncation at r=C_A·w is correct:
  * |g(T)|≤2^{|T|};
  * the error is ≤(1+3^r)·binom(T,r);
  * E[binom(T,r)] ≤ (3w)^r/r!, because ∑_{P₀}1/q = w−3 log w+O(1) per label;
  * the net error is L^{−C_A log(C_A/9e)}.

  The term count is X^{.38+o(1)} with CRT error O(1)/|U| per term. The two labels' events at one prime are disjoint
  (q>|s−u|), the total-variation distance is O(1/q²), and ∑_{q>L^{10A+9}}q^{−2} ≪ L^{−6A−10} because 10A+9 > 6A+10
  for A≥1. Repeated band factors cost ≪1/f. ✓
* **Variance and Chebyshev.** The off-diagonal terms are O(M²L^{−D₁}), which is ≪Mμ because μ≥L^{−A} and M≤L^A.
  The exceptional mass is ≪1/(Mm₀) + L^{−D₁}/m₀² with m₀ ≍_K μ, and the constant c_K is absorbed. Then
  (T₀±T₁)/2 ≥ Mm₀/4 and W≤6 give the counts. ✓ (W≤5 in fact.)

## 4. §5: the tilt and the COVER interface

* μ = L^{−1+ρ−ρlogρ+o(1)}. The product over P₀ is L^{−1}·w^{O(1)}, and the mass w−O(log w) costs only L^{o(1)}. ✓
* For (4a), the bands lie in 𝓜, and P₀⊂(L^{19}, X^{1/w²}] contains 𝓜 minus the bands. The reciprocal mass of 𝓜 is
  (1−η)w − log w, giving μ = L^{−D(.5505)+.5505 log(1−η)+o(1)}; the replayed values are above.
* The exceptional sets add up to X·L^{−.239} + X·L^{−2} + X·L^{.36−20} ≤ X·L^{−.233}. ✓
* **The margin is thin.** The count ≫Mμ = L^{.2391} has to exceed |S|·L^{−D(.55)} = L^{.2388}, a margin of
  L^{.00029}. The implied constant contains ((log 2)/2)^K·log(19/18)/24, with K≥40(E+2) in the thousands. This is
  valid for sufficiently large p, as stated ("no effective onset"), but the onset is astronomically large.
* **The tail argument is correct but misworded** (fix 1).

## 5. Required fixes

1. **§5, tail paragraph.** "the reciprocal mass of the prime range through X^.3 is O_A(log w)" is false as written: the
   range up to X^{.3} has mass ≈w. The argument is right if it uses the two ranges separately: q≤L^{10A+9}, with
   mass log w+O_A(1), and (X^{1/w²}, X^{.3}], with mass 2 log w+O(1). Reword.
2. **§5, first paragraph.** The collision bound uses "q>L^{10A+20}", but P₀ starts at L^{10A+9}. Change it to
   L^{10A+9}; nothing changes.
3. **§1 and §4: say what is fixed before b.** S, ε=(ε_s), F and B must be fixed independently of b, and the
   exceptional set depends on them. There is no union over b-dependent sign patterns: there are 2^M of them, and the
   bound is 1/(Mμ). "The arrivals may depend arbitrarily on p and the s-list" is right; add "but not ε or F".
4. **§2 Lemma statement.** State the standing assumptions explicitly:
   * χ=(·/p) with p prime;
   * GRH is used only in §2.2;
   * p∤q for all arc denominators, i.e. |ν|l^{A₀}<p;
   * |ν|≤l^C means the shift bound C, which is not Hughes's coefficient bound C, nor Thm 24's C (=1).
5. **§0.**
   * Set the Review field to this file.
   * Add a sentence that (3) is a GRH-conditional marked two-point Legendre-symbol correlation at length p^{1/20}, a
     strong statement resting on unrefereed Hughes §8 and Thm 24, with no priority check.
   * Optionally list Lemma 25, (4.2) and (5.4) among the Hughes inputs.
6. **Optional clarity.**
   * Notation collisions between §1 and §2: M, C, D, Q, S, f. Rename locally.
   * In §5, record the L^{.00029} margin and the e^{−O(K)} constant.

## 6. Falsifiers, scope, triage

* **Scope.** The §0 scope and the closing paragraph of §5 are accurate. The note gives a necessary sign only. It does
  not give a two-shift estimate on BIT's Ω, a short lift, payment at a tied modulus, or ES.
* **F1.** Correct: the argument needs χ nonprincipal of large conductor.
* **F3.** Correct, and composites can fail more sharply than "primality" suggests. For a non-square composite n, the
  Jacobi symbol can have polylogarithmic conductor (e.g. 4545 = 3²·5·101 gives conductor 505). Then χψ can be
  principal for some arc character ψ and §2.2 fails.
* **F2 and F4.** Fine.
* **Triage.** NULL for STATUS is acceptable for an input lemma. When COVER is exported, its row must quote CORREL as
  "PROVED rel. Lean-checked Dirichlet GRH and unrefereed Hughes §8/Thm 24 (adapted, ν-uniform), Opus-reviewed".

No CLAIMED proof of ES; no major flaw found.
