# HU — hostile audit of Hu, "Counting Egyptian fractions over all numerators via a truncated Vojta inequality" (hexagon:2612.02171v1)

## 0. Checkpoint

```
Result: No gap found in Hu's §§2–7 as a deduction from the rational-point truncated Vojta inequality (OAI26 Theorem A with
        K=Q, r=1, = Hu Thm 2.1). The ES consequence is a count upper bound: f_3(4,n) ≪_ε n^ε and R(n) ≤ 6 f_3(4,n) ≪_ε n^ε.
        Our extension (§4 S, conditional) also covers signed representations with no height cap, via an elementary
        sorted size lemma. Linked task (§7): height repulsion gives no path to pointwise ES from the failure data the
        campaign has (scoped barrier).
Label: CONDITIONAL on OAI26 Thm A (K=Q, r=1), whose Lean statement is kernel-replayed (Sutherland, 2026-12-12) but
       unrefereed. The deduction is Hu's (external) and informal; we saw no formalization of it. This note is one
       internal Claude audit of it. §4 Step 1 and §7.1–7.3 are PROVED (elementary or rel. the divisor bound); the §7
       verdict is an Assessment.
Scope: Upper bounds on counts only. Nothing about existence, so nothing about ES or ES for large primes. The constant is
       ineffective (the proof argues by contradiction along a sequence of scales).
Review: none yet. This note is the author-side audit (Claude). An independent audit by another author is arranged by the
        orchestrator; a cross-lab (GPT) review is owed before any STATUS change.
Triage: RECORD (conditional; external result, no campaign credit), "cross-review owed"; §7 BARRIER-SCOPED
STATUS delta: proposed, for the §1B "Upper side" item, one added clause: "CONDITIONAL on OAI26 truncated Vojta Thm A
  (K=Q, r=1; Lean statement kernel-replayed, unrefereed): f_3(4,n) ≪_ε n^ε, hence R(n) ≪_ε n^ε (Hu hexagon:2612.02171v1,
  external; audit notes/z108/HU.md, cross-review owed). The unconditional exponent 6801/21497 is unchanged." This is
  a separate conditional statement, not an improvement of the unconditional bound. §7 proposes a FRONTIER §6 line.
```

Sources (read-only): `D/news/h2171.{pdf,txt}` (D = main `.pi/side-agents/campaign-z108`); Sutherland's verification page
`D/news/mitvojta` (TruncatedVojta: 8 of 9 checks pass; `lake comparator` mismatch only on an auxiliary instance-proof
constant); challenge statement `/tmp/eslit99/TruncatedVojta.lean` (lines 281–291); OAI26 text
`/tmp/eslit99/Vojtas-conjecture-and-strong-Bombieri-Lang.txt` §1.1 Theorem A.
Replay:
* `uv run --offline --no-project python scripts/z108_hu_check.py 40` gives `data/z108/hu/check_40.txt`.
* `uv run --offline --no-project python scripts/z108_hu_signed.py 10` gives `data/z108/hu/signed_10.txt`.

## 1. What is claimed, precisely

* **Thm 2.1 (input).** X/Q is smooth, projective and geometrically integral, D is a reduced SNC divisor, L is big and
  α>0 is rational. Then there is a proper closed Z ⊇ Supp D with
  `h_{K_X+D}(P) ≤ N^{(1)}(D,P) + α h_L(P) + O(1)` for all P ∈ X(Q)∖Z, where N^{(1)} counts each contact prime once.
* **Thm 2.2.** Fix k, A, B. Consider the rows t ∈ U_k(Q), where Σ1/t_i = 1 and no proper subsum of the 1/t_i equals 1
  (equivalently, no nonempty subsum equals 0). Require h(t_i) ≤ A log H and p-integrality outside S, where wt(S) ≤ B log H.
  The number of such rows is ≪_{k,A,B,ε} H^ε, uniformly in S. Signs are free and numerator primes are unconstrained.
* **Thm 1.1.** For fixed k, `F_k(N) := Σ_{m≤kN} f_k(m,N) ≪_{k,ε} N^ε`, through the exact identity
  `F_k(N) = Σ_{a∈R_k(N)} τ(gcd a)` (1.3).
* **Cor 1.2.** `log f_k(1,1) = o(2^k)`.

## 2. Audit, step by step

**(1.3) and the reduction Thm 2.2 ⇒ Thm 1.1.** Correct. Each solution x of m/N scales to a = m·x ∈ R_k(N), and the
preimages of a are exactly the divisors of gcd(a). Also a_1 ≤ kN, and the bound a_k ≤ k^{2^{k−1}}N^{2^{k−1}} follows by
the stated induction. Rows a/N have their poles in S = {p | N}. Positivity excludes vanishing subsums.
Replayed by direct enumeration for k=2,3 and N≤40, together with f_2(1,N) = (τ(N²)+1)/2 (`check_40.txt`).

**Lemma 3.1 (rigidity on curves, any algebraically closed F).** Correct.
* S ⊂ Π(P(V_i⊕F)) is closed and multihomogeneous of degree (1,…,1).
* Suppose F_i = 0. Then s_i c_i = F_i(z) = 0, so s_i = 0, which is impossible.
* Dividing by ΠF_j and evaluating at z gives Σ_{i∈I} 1/c_i = 1. Nondegeneracy of c then forces I = [k].
* So S lies in the affine chart. A scheme that is proper and affine is finite.

**Prop 3.2 (K_W+D is psef with a pole-only boundary).** Checked. No gap found.
* *Reduction.* BDPP reduces the claim to deg f*(K+D) ≥ 0 for curves through W₀. Strongly movable classes are represented
  by general complete-intersection curves on smooth modifications, and these meet the preimage of W₀.
* *Spreading out.* Degrees stay constant over the connected Spec R.
* *Deformation.* Absolute Q-Frobenius over F_Q fixes the F_Q-point z. The dimension of Hom(C,W; z↦f(z)) is at least χ,
  in any characteristic (Kollár II.1.7). Fixing f'*D = J costs at most deg J equations on the rank-deg J bundle
  p_{2*}L. Constancy of degree on a connected H turns J ⊆ f'*D into equality. The local dimension is then at least
  −Q^a deg f*(K+D) − gw > 0.
* *Contradiction.* Each coordinate Φ_i∘f' lies in H⁰(O(MJ)), has fixed value at z ∉ MJ and satisfies the row equations.
  Lemma 3.1 then leaves finitely many values for Φ∘f', and Ψ recovers f' from Φ∘f'. This contradicts dim Z > 0.
* *Minor expository gap (m1).* The spreading-out must also keep the U_k-nondegeneracy, so that c = Φ(f(z_s)) ∈ U_k(F̄_Q).
  This holds because the subsum functions are units on W₀ and stay units after inverting one element of R. Hu leaves it
  implicit.
* *Sanity examples (ours).*
  * The conic u₂² = λu₁u₃ in U_3 meets the pole lines only at two vertices. It is a G_m with K+D = 0, explicitly
    (2, 2+4u, 2+1/u) up to reparametrisation (`check_40.txt`).
  * Every linear section of P^{k−1} meets at least m+1 independent pole hyperplanes.
  * For U_k itself, all lc places of (P^{k−1}, Σ{u_i=0}) are poles, so K_W+D_W ≥ π*(K+D) = 0.

  None of these contradicts the proposition. The proposition fails, as it should, for the G_m ⊂ P¹ with pole only at ∞.

**§4 (minimal self-marked family; Lemma 4.1).** Correct.
* The lexicographic minimum exists. d ≥ 1 because 0-dimensional fibres have uniformly bounded size (Bézout).
* The refinement keeps (d,e).
* The j=0 case uses e-minimality, and (4.3) uses d-minimality, applied to the new family (ℓ+j−1, U^{ℓ+j−1}∖P, R).
* dim P ≤ dim R − d.
* The o(1) is uniform over all C_H ⊂ A_H with #C_H ≥ H^γ, because the bound only involves max_u #(A_H ∩ R_u). So C_H may
  be chosen after Z, as Hu says.

**§5.**
* W° is smooth of pure dimension e+rd, and the codimension of the diagonal is c = (r−1)d. Components that contain a
  rational point are geometrically integral.
* Prop 3.2 applies to W. Here D is the reduced preimage of the coordinate poles, so V ∩ D = ∅.
* (5.2): over V, the blow-up of a smooth centre of codimension c away from D gives coefficient c−1. Off V, the log-smooth
  computation (π*ω has at most a simple pole, and only along divisors over D) is correct.
* (5.3): D′ = ∪(Φ_i∘π)^{-1}(∞) as sets over Z[1/M₀], so contact means a pole of some row. Truncation counts each p ∈ S
  once, so N^{(1)} ≤ wt(S_H)+O(1), independently of r. This is the only place where the truncated (abc-strength) form is
  needed. A change of model costs only primes dividing a fixed M, hence O(1).
* The bound h_{K+D} ≥ −αh_L − O(1) off a proper closed set holds because psef + αL is big over C and has a section over Q.
* The chain to (5.4) is correct, with α fixed so that 2αAk(ℓ+r) < 1.

**§6.**
* *Choice of p.* At most N₁ large primes divide G(b_H,t) and at most N₂ lie in S_H. With M ≥ 2N₁+N₂+1 Bertrand primes,
  averaging gives one p ∉ S_H, p ≍ H^θ, that is good for at least half of the rows.
* *Pigeonhole.* This gives #C_H ≫ H^{η/2}.
* *Escaping Z.* Lemma 4.1 with R = Z gives P ∉ Z.
* *Lifting.* P and P_∆ are both Z_p-points of W°. Their equal reductions force the same open-and-closed component V.
* *The prime p.* P′ reduces into E over the blow-up chart, so the local height of E at p is at least log p. Then
  (c−1)θ ≤ B+1, which contradicts (5.1).

**§7.** The proof of Lemma 7.1 (Curtiss–Soundararajan), the fixed-tail count, f_k(1,1) ≤ C_s M_{k,s}², and the limit
s→∞ are correct relative to Thm 1.1. The Thm 1.1 bound is used only at ε=1.

**Decisive objections: none found.** Remaining remarks:
* m1, above.
* (m2) The conclusions are ineffective. Hu says so implicitly ("no effectivity assertion").
* (m3) The paper's AI statement says that the author "has not independently verified the proof in full". Our audit
  partly supplies that check, internally only.

## 3. Formal bridge: Thm 2.1 against the Lean challenge statement

`OAI.NumberTheory.Vojta.truncated_height_inequality` (`TruncatedVojta.lean` 281–291) quantifies over a number field K,
smooth proper X with `IsIntegral X`, `HasNormalCrossings D` (étale-local, reduced), `Big π A`, a proper counting model
over the S₀-integers, r ≥ 1 and ε > 0. It produces a closed Z ≠ univ with D.support ⊆ Z, such that for all Weil heights
`h_KD ≤ normalizedLogDiscriminant + count + ε h_A + C` off Z in degree ≤ r.

We inspected the definitions for vacuity:
* `Weil` heights exist for projective X. Take a model Y ⊂ P×P with ext = O(1,0)⊗O(0,−1), stalk bases, and the continuous
  metric scale = ‖s‖/|value|.
* `count` is the truncated contact sum divided by [F:Q].
* `Big` is the frequently-n^d growth of h⁰.
* `logCanonicalBundle` is det Ω ⊗ O(D), chosen by ε among isomorphic choices, so heights change only by O(1).
* `FieldOfDefinition` gives F = Q and discriminant term 0 for rational points.

The specialization K=Q, r=1 is exactly Hu's Thm 2.1, and it matches OAI26 §1.1 Theorem A. The comparator mismatch
concerns a proof term of `∀ F field, IsLocalRing F`, which is irrelevant by proof irrelevance (statements agree under
con-leche/con-ron).

Not checked by us or by Sutherland: the mathematics of OAI26 itself. That is the entire analytic depth, since it implies
abc. Also not checked: any formalization of Hu's deduction (no formalization seen).

## 4. The theorem we can state, and ES relevance

**Theorem HU (CONDITIONAL on Thm 2.1 = OAI26 Thm A, K=Q, r=1; the deduction is Hu's §§2–6, audited here).** For fixed
k ≥ 1 and ε > 0, `Σ_{m≤kN} f_k(m,N) ≪_{k,ε} N^ε`. In particular, ES witness counts satisfy f_3(4,n) ≪_ε n^ε, and by
FRONTIER §2.1 (injective (★) ↦ solution map, ordered) R(n) ≤ 6 f_3(4,n) ≪_ε n^ε. The constants are ineffective.

**Extension S: signed representations, with no height cap.** This is our deduction from Hu's Thm 2.2; it is not in Hu.
It is CONDITIONAL on the same Thm 2.1.

Fix k ≥ 1 and let F^±_k(n) count the pairs (m, x) where:
* m ∈ ℤ∖{0};
* x ∈ (ℤ∖{0})^k is an ordered tuple with Σ1/x_i = m/n;
* Σ_{i∈J} 1/x_i ≠ 0 for every nonempty J ⊆ [k].

Then F^±_k(n) ≪_{k,ε} n^ε. In particular, signed 3-term representations of 4/n with no vanishing subsum number
≪_ε n^ε, with no height cap.

*Step 1 (size lemma; PROVED, elementary, unconditional).*
* Relabel so that |x_1| ≤ … ≤ |x_k|, and put r_j = Σ_{i>j} 1/x_i, so r_0 = m/n.
* For 0 ≤ j < k we have r_j ≠ 0, since J = {j+1,…,k} is nonempty.
* r_j = m/n − Σ_{i≤j} 1/x_i has denominator dividing L_j := n·Π_{i≤j}|x_i|, so |r_j| ≥ 1/L_j.
* Also |r_j| ≤ Σ_{i>j} 1/|x_i| ≤ (k−j)/|x_{j+1}|. Hence |x_{j+1}| ≤ (k−j)L_j.
* Positivity is never used.
* By induction (L_0 = n, L_{j+1} ≤ kL_j²), every |x_i| ≤ k^{2^{k−1}} n^{2^{k−1}}, and |m| ≤ kn.
* Replay: `scripts/z108_hu_signed.py 10` searches a box twice the lemma's size for k = 3, n ≤ 10 and m ∈ {4,−4,1,8}. It
  finds 1363 sorted representations and 0 violations (`data/z108/hu/signed_10.txt`).

*Step 2 (scaling).*
* a_i := m·x_i gives Σ1/a_i = 1/n, still with no vanishing subsum.
* The preimages of a are the nonzero divisors m of g = gcd(a), of both signs. So
  F^±_k(n) = Σ_a 2τ(gcd a), and gcd(a) ≤ min|a_i| ≤ kn by Step 1 with m = 1.

*Step 3.*
* t_i = a_i/n lies in U_k(ℚ), with poles only at primes p | n.
* By Step 1, h(t_i) ≤ A(k) log(2n).
* The map a ↦ t is injective. Hu's Thm 2.2 counts ordered tuples with free signs, so with S = {p | n} the number of
  tuples a is ≪ n^{ε/2}.
* Multiply by max_{g≤kn} τ(g) ≪ n^{ε/2}. ∎

**ES relevance (Assessment).**
* This is an upper bound. It cannot produce existence, and it says nothing about B2 or about ES.
* The mechanism is p-adic repulsion: Vojta on a fibre power blown up along the diagonal, with the pole-only boundary
  counted once.
* The unconditional bound R(n) ≪ n^{6801/21497+ε} (STATUS §1B) is unchanged. Theorem HU and Extension S are separate
  CONDITIONAL statements. Nothing unconditional improves, and the unconditional target in STATUS §2 / FRONTIER §7
  ("R(n) past 6/19") stands as before.
* Screening: every lower-tail and zero falsifier is vacuous for an upper bound. The figures are consistent with
  f(n) ≥ (log n)^{log 6+o(1)} and with Elsholtz–Planitzer's expected exp(O(log n/log log n)).

## 5. F1–F4 screens (`data/z58/screens`)

| screen | relevance | result |
|---|---|---|
| F1 odd squares | Thm 1.1 and Extension S hold for every n, including odd squares (where R(m²) = 0). No existence is claimed. | consistent |
| F2 C-even / numerator-8 sub-line | the Σ_m in Thm 1.1 includes m = 8, so f_3(8,n) ≪ n^ε (conditional). It is an upper bound only. | consistent |
| F3 composites | every N is covered. The 285 composite R-zeros ≤ 8·10⁶ are consistent with an upper bound. | consistent |
| F4 known zeros | the (★), 𝔊* and R₈ zero lists cannot falsify an upper bound | consistent (vacuous) |

## 6. What would change this verdict

* A counterexample to Prop 3.2. This needs a subvariety of U_k^q whose pole-only K+D is not psef. Such a subvariety would
  be covered by curves with deg f*(K+D) < 0 through general points. The likeliest place to look is a surface that is
  covered by G_m-curves (two pole points each) and has negative K_W·C.
* A failure of model compatibility in (5.3) or §6(3).
* A defect in OAI26 Thm A itself.

Our attempts found none of these.

## 7. Linked task: can height repulsion give a path to pointwise ES?

The question is whether Hu-type repulsion can rule out too many relations induced by a hypothetical Type II failure at
one prime. The user-side upper bound for locally clearable packets is not duplicated here.

**Template.** A repulsion route needs two things:
* A fixed variety V with property (Ψ): every subvariety of every V^q has pole-only K+D psef. Hu's §§4–6 use only this
  property and the shape of A(H,S). Assessment: the argument transfers verbatim, but we did not re-audit it for general V.
  Under Thm 2.1, V then has ≪ p^ε points of height ≤ p^A with poles in S, wt(S) = O(log p).
* A construction that turns failure at p into ≥ p^η such points, for a fixed η > 0.

Below are three obstructions. They are scoped to the failure consequences the campaign actually has: Mordell/subgroup
structure, norm representations, PairedNorm, and index sweeps.

**7.1 (logic; PROVED, trivial).** Suppose the construction uses only a consequence 𝒮(p) of failure. Then, under
Thm 2.1, it proves that 𝒮 holds for only finitely many p (ineffectively). So 𝒮 must itself be a statement with finitely
many exceptions.
* Finite controls cannot refute such a route, because of ineffectivity.
* Infinitude of 𝒮 does refute it. Example: PairedNorm hypotheses (`D/news/ct1`) hold at 67369 and 695689, where Type II
  succeeds. Infinitely many such primes are expected (a Dickson-type prime triple family, per the NORM lane; not
  re-verified here). Any 𝒮 of that strength is dead for this purpose.

**7.2 (fixed-index size gap; PROVED rel. the divisor bound).** Suppose a construction reads off representations of J
integers N_j ≤ p^{O(1)} by fixed binary forms (fixed J), and computes its outputs polynomially from them. Then it has at
most Π_j r_{Q_j}(N_j) ≪_J p^{o(1)} outputs.
* PairedNorm is an instance. The choices of (x,y,u,v) are at most r(X)r(K). The splits (i,j,c) lie on the ellipse
  c² + 12(i−M/2)² = p + 3M², so there are ≪ p^{o(1)} of them.
* Hence no fixed-index norm deformation reaches p^η points. Hu's escape lemma (Lemma 4.1) never engages, since it needs
  power-many points to start.
* Power size requires sweeping ≥ p^η indices.

**7.3 (index marking destroys (Ψ); PROVED, elementary).** At index h the witness has the shape N_h | b² + q_h with
N_h = M+h and q_h = 4h−1. For h = 1 this is the exact Mordell consequence that every divisor of M+1 is ≡ 1 mod 3.
Putting the index h in as a coordinate gives
`Σ : b² + 4h − 1 = 4c(M+h)`, equivalently `4(c−1)(M+h) = b² − p` (p = 4M+1).
* Σ is linear in h. For fixed c ≠ 1 and M, h = (b² − 1 − 4cM)/(4(c−1)) is a polynomial in b.
* At c = 2 and odd b, h = (b²−1)/4 − 2M is an integer. This gives ≫ H^{1/2} integral points of height ≤ H on the fibre
  Σ_M, with S = ∅ and no failure assumed.
* So no Hu-type ≪ H^ε bound holds on Σ_M, and (Ψ) fails. These are A¹-curves with a single pole point.
* The same happens for any witness F(h,w) = c·(M+h) that is linear in h with a nonconstant h-coefficient: solve for h.
* The paired and scaled variants behave the same way. Take N_a = aM + b_a with q fixed, which are norms from ℚ(√−3) as
  in the scaled frames, and mark the coefficients a, a′. The result is conic bundles over the (a, a′)-plane, which are
  rational. The PairedNorm quadric 3(x²+3y²) − (u²+3v²) = 2 itself has K+D = −2H with the pole boundary at infinity.
* Failure-forced points therefore sit inside sets that are already large without failure. Under failure, all h ≤ H
  qualify. Typically about H(log p)^{−1/2} do (Assessment, heuristic). That ratio is only polylogarithmic.

**Verdict (BARRIER-SCOPED, Assessment beyond 7.1–7.3).** Height repulsion at fixed dimension can only contradict
configurations that are rare by a power of p. The failure consequences the campaign has are of two kinds:
* fixed-index ones, which are rare only up to polylog factors and have p^{o(1)} multiplicity (7.1, 7.2);
* index sweeps, which become linear, hence rational, when the index is marked (7.3).

A viable route would need a failure-forced relation, jointly over ≥ p^η indices, that is nonlinear in the index and has
no polynomial witness families. That is a genuine joint supply relation; the nearest attempt (z107 `POTENTIAL` §§6–13)
is obstructed.

Letting the dimension grow with log p (J ≍ log p/log log p, where joint failure becomes power-rare) is outside Hu's
fixed-k theorem: the constants C_k are uncontrolled (Hu §7).

Proposed FRONTIER §6 line: "Vojta/Hu height repulsion for pointwise ES (z108 `HU.md` §7): fixed-index failure data give
p^{o(1)} points; index-marked witness varieties are linear in the index, so (Ψ) fails; this needs a nonlinear joint
relation over p^η indices."
