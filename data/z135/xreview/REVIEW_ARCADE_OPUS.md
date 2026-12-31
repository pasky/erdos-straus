# Hostile cross-lab review: z135 ARCADE (Opus 5.5 on Astra work)

Target: `notes/z135/ARCADE.md` at 23963203e (diff f5a0ead89..23963203e touches only that note; no scripts or data).
Reviewer: Claude Opus (side agent z135-rarcade). Internal review only.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED agreed; STATUS delta none agreed. No CLAIMED proof, no major flaw found.
The fixes are about form, notation and citation hygiene. None of them changes the theorem.

## 1. What the note claims (restated)
There is a law on actual primes p∈(X,2X), all with H_ES(p)=f (p≡−1 mod f, avoiding all seven-chart atoms of period <f), log p≍L^{4+η}.
Under this law, low-resolution tests (cell masses ≥ q^{−1}e^{C l(q)}) at b<q≤R≍log p have exactly independent joint moments (with the
product restriction (2)). So do tests on any ≤k primes of the band √f<q<f, conditionally on the small digit vector. One can also force
a sign-corrected opening-payment mean ≫L² on the band. Consequently, positive-average tests in this span cannot certify a hit
below f. The C·l(q) scale is sharp in order (Linnik example). It is a one-sided test obstruction and does not bear on ES itself.
This is scoped correctly in §0, §1 "Test consequence" and §9.

## 2. Checked line by line (by hand unless marked [replay])
* **Exit identity** (§0): B=(pc+a)/q integral iff p≡−a/c≡−4a²d; 4aBcd=pc+a+B; 4/p=1/(aBd)+1/(pacd)+1/(pBcd). [replay, 2000 random cases, exact.]
* **§1 K_q facts**: basis independence; two-cell span gives K=1/m [replay]. Additive modes: |c_{q^h}(n)|/φ(q^h)≤1/(q−1) [replay q=7,h=2, attained],
  hence K≤2d for d≤(q−1)e^{−Cl}/2. Characters on a sign coset have modulus 1, so K=d. Correct.
* **Sharpness** (§1): q≡−1 mod 4P; the residues −a for a|P are opening payments (c=1, d=(q+1)/4a). By reciprocity all lie in the nonresidue coset
  and are distinct; mass 2^{j+1}/(q−1); K=(q−1)/2^{j+1}; log q≪j log j gives 2^j≥e^{c l(q)}. Correct; [replay P=3·5·7·11, 21 primes q].
  It refutes the theorem for C below an absolute c, so "sharp in order, not constant" is the right wording.
* **§2 potential**: the injection behind the τ^j Euler factor is checked. AM-GM symmetrisation is checked. The bounds "current part (Dw)^a ⇒ w≤1/D" and
  "later q-terms have expected factor 1/D" are checked. Markov on the increment (P_q′>P_q+q^{−2} has mass ≤1/D) is checked. So is λ_q(E)≤1/4 with a sign.
  (10): 𝔼w^a≤V^{1−a+o(1)} with a=c₀ log log V gives q^{1−c₀H+o(1)}, as claimed.
  *Minor*: the display "exp(O(D2^a log log 3V))" for the other old parts understates primes s≲4^a. There Σ_j(j+1)^{a−1}s^{−j} is a^{O(a)}.
  The product over them is still exp(4^a log a)=V^{o(1)} for small c₀, so (8) survives.
* **§3 online correction**: density formula; ‖I−T‖≤λ(E)K; the bounds on G, M, y (|y|≪q^{3A+1/2−J}); 𝔼[Bf_qᵀ]=0 exactly; the (11) step
  (1−q^{−6})|F₀|²+(.9−q^{−6})|F₁|². All checked. The rest of the (11) induction (the bad-history replacement cost q^{3(A+1)−J}) was checked only at the level of exponents.
* **§4 (12)–(14), projected moments.** The lcm/totient cancellation ∏u_i/[u_1..u_a] is checked. The AM-GM reduction to Σ_u τ^{O(1)}T(u)^a/u and the (log Y)^{O_a(1)}
  Euler factor are checked. The u>U tail, the uv≤U⁴ crude part and the Hölder reinsertion of V(v) (exponent 3a+O_a(t)) are checked.
  For (14), the chart-by-chart sketch is checked for II2: two smallest factors ≤(uV′)^{2/3}≤V′ needs u²≤V′, which holds since V′≫U³; this gives O(V′L²) per dyad.
  For I2/II3 (three harmonic sums) the check is structural. **Not checked**: the exact statements and uniformity of ET Prop 1.4 and Cor 7.4 as used for
  I1/I3/I4/II1 (polynomially bounded coefficients in the larger scale). The I3 root-count reduction ρ_d(f₁)≤τ(f₀)ρ_d(f′) is plausible but was not verified.
* **§5**: (15) via (12) with aσ>J′+2, and the late loads via STEER (5) with distortion D, are plausible; the D-substitution was not re-derived. log Q≪R+S_*/ρ≪R is checked.
  (15a) exponent bookkeeping is checked: (K_q)^a ≤ q^a e^{−aCl(q)}, and with a=c₃log L, l(q)≥l(f)/2 this gives f^{−Cc₃/2}. The projection factor expectation is 2D^ω τ(d)/φ(d).
  Markov needs Cc₃/2>2B+1, which holds for C=C(A,B). The low-moment tilt 1+BᵀG^{−1}w is exact and 1+O(R^{3(A+1)}L^{−J′}), and J′>10(4+η)(A+2) suffices.
  Mixing one fibre per small vector preserves (2), because the tests read only the preloaded h_q digits.
* **§6 quadrature** (a new device that replaces the z79 §9.3 character expansion). For χ̄ψ in a fixed column the primitive inducers are distinct (p∤N since p>X>√U). The column ℓ¹ error is <1/5, the Neumann
  bound is ‖c−e₀‖₁≤1/4 and the multiplier lies in [3/4,5/4]. The real part follows from conjugation symmetry. Exact uniformity holds mod every n≤√U, and on fibres
  for lcm(Q′,n)≤√U. Correct, given (16) (cited from STEER §4; analytic input not re-verified).
  Bracketing: B₋≤G≤B₊ holds pointwise for arbitrary u_j, and both sides equal G at u_j=G_j. The errors are sums of squares of the
  partial/full errors, so the cost is f⁹2^{−t/(2L)}. t=C₂L(S+L²) beats δe^{−2L²} because δ≥e^{−4S/3}. The z79 §9.2 energy bound (6) is confirmed to use only absolute moduli
  and prefix structure, valid "on every required conditional fibre". (18) follows from exactness on B₋W and B₊−B₋.
* **§7 Taylor transfer (main new step).** Conditional independence of the high digits given the old digits and F holds: every period <f has at most one band prime, to exponent 1,
  and the fibre fixes no prime >Y except f. (19) follows from Pr(F|old)≤∏(1−d_q). Verified algebra [replay, numpy toy q=101, 7-dim V_q,|E|=3, several real/complex z]:
  𝔼_allowed[w_q(1)φ]=e₀ exactly; the closed form of 𝔼_allowed w_q(z) matches; |w−1|≤|z|Kd pointwise; 𝔼|w−1|²≤|z|²Kd²; 𝔼w(z)−1=O((|z|+|z|²)Kd²).
  The variable radius gives r·D_*≤ε and r²D_*≤ε², hence 𝔼|w_q|≤1+O(εd) and 𝔼|P(z)|²≤e^{O(ε)D₁}. Jensen with log(1/δ)≤L^{3+σ} gives ≤2.
  Cauchy gives ‖c_j‖≤r^{−j}e^{O(ε)D₁/2}. On regular digits r≥1/(2ε²)≥1/ε and the remainder is ≪ε^{2T}=f^{−2M−4}. On irregular digits the bound is f^{2M+5}(1+D_*^{2T}),
  and 𝔼[1_irr(1+D_*^{4T})]≤2f^{−B/2}+f^{−B} uses 4T≤a. Pr(irregular)≤f^{−B}ε^{−6a}, with 6J₀c₃<B/2 by B=100(M+2+J₀). This gives L¹ error 3f^{−M}.
  Coefficients come from the formal rule at 0 (independent of r), have degree ≤j in J and use ≤j band primes. Expansion into ≤(2T+1)f² atom avoidances is correct.
  The sup-norm sum f^{O(T²)}=e^{O(L log²L)}≪e^{L²} is correct. Block-diagonal Gram ≥.9^k and the final tilt are exact. All of this is sound.
* **Uniform set**: the per-prime mass bound, the count of vectors X^{O(c₁)}, the extreme point with ≤#constraints fractional entries, rounding with N preserved, error ≤X^{−1+3ζ/4+o(1)}, and
  TV via indicator tests in the span. All checked.
* **§8**: the residues −a/c are distinct and all nonresidues [replay, q∈[10⁴,1.4·10⁴], q≡3 mod 4]. The conditional Haar mean Σw(1−χ_q) is checked, and so is μ≍L²
  (dyad ≍log V × ≍L dyads). For the 2j-moment, χ²=1 reduces to ≤2j distinct primes with an exact independent mean, and the count ≤(2j)!(Σw²)^j gives probability ≤f^{−.4j+o(1)}.
  Delete-then-tilt keeps the pointwise bound M_f≥μ/2. Correct.

## 3. Challenges considered and dismissed
* *Do the period-q atoms make D_* large deterministically?* No: N_q≤e^{O(l(q))} by divisor bounds, so K_qN_q/q≤e^{−(C−O(1))l(q)}. This pointwise fact is implicit in (15a).
* *Narrow prescriptions vs trial sets*: a demanded high subset of mass ≥e^{Cl}/q cannot lie inside the trial set (mass e^{O(l)}/q), so there is no contradiction.
* *Is "exact" honest?* Yes for the laws. Only the uniform-set version is approximate, and it is labelled so.
* *Does C depend only on A?* Yes, through k=⌈2(A+1)⌉, M, J₀, B and j=100(k+1). This is stated only implicitly (fix 4).

## 4. Required fixes (by location)
1. **§4 first line and (3)/§7 "ET atoms/ET list"** → "seven-chart (H_ES) atoms of period <f", to match §1. As written, the reader may think a different list is avoided.
2. **Notation collisions.** Add a notation line or rename:
   * B: payment variable, column vector B_R, the exponent in (15a)/§7;
   * D: 16 vs D_q vs D′ vs D₁/D_*;
   * U: clean scale vs e^{(log L)³};
   * a: moment order vs payment letter vs residue in J_{q,a};
   * T: Taylor degree vs (4) vs §6 brackets;
   * d: letter, lcm, d_q.
3. **§2 display after (8)**: replace exp(O(D2^a log log 3V)) by V^{o(1)}, with the small-prime (s≲4^a, a^{O(a)} per factor) remark.
4. **§1 Theorem**: state that C, b depend on A also through k, j (used in §8) and B of (15a), and that c₁ depends on ζ in the last bullet.
5. **§0 Label**:
   * name explicitly the β-local lemma (POINTWISE_OMEGA13 Lemma 1.1 via STEER §4) and the z79 §9.2 cylinder and energy bounds;
   * say where ET Props 1.6 and 1.9 are used, or drop them;
   * flag §6's exact-quadrature transfer as new relative to STEER/z79 §9.3.
6. **§1 "High band" bullet**: after "works for the trial primes q themselves", add that the trial residue sets at q are not admissible cells (cf. Sharpness, §9).
7. **§0 Review**: point to this file and record the limited coverage below.

## 5. Not checked (explicit)
* ET Prop 1.4 and Cor 7.4: hypotheses and uniformity as used in (14).
* The I3 root-count reduction.
* WILD_ES §6.2 (4) and the full proof of (5).
* STEER §3 (5) with the distortion D in place of a constant.
* The full (11) induction constants.
* The analytic input (16) (clean scales, log-free density).
* The BV error weighting in §8.
* The existence of Linnik primes with the stated size, which is standard.

No sweeps were run. Replays (Python, ≤45 s, ≤2 GB) used scratch dir /tmp/tmp.tAGcoS05WI (chk.py, w.py).

## 6. Proposed master-file placement
Add one FRONTIER §6 line, merged with STEER/BLIND/BYPASS under the root cause "low-resolution or average positivity on the sign fibre cannot force a hit below
exp((log p)^{1/4−})". Add a WAVES line. No STATUS change.
