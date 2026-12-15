# HU — hostile audit of Hu, "Counting Egyptian fractions over all numerators via a truncated Vojta inequality" (hexagon:2612.02171v1)

## 0. Checkpoint

```
Result: No gap found in Hu's §§2–7 as a deduction from the rational-point truncated Vojta inequality (OAI26 Theorem A with
        K=Q, r=1, = Hu Thm 2.1). The ES consequence is a count upper bound: f_3(4,n) ≪_ε n^ε and R(n) ≤ 6 f_3(4,n) ≪_ε n^ε.
Label: CONDITIONAL on OAI26 Thm A (K=Q, r=1), whose Lean statement is kernel-replayed (Sutherland, 2026-12-12) but
       unrefereed. The deduction is Hu's (external), informal, unformalized; this note is one internal Claude audit of it.
Scope: Upper bounds on counts only. Nothing about existence, so nothing about ES or ES for large primes. The constant is
       ineffective (the proof argues by contradiction along a sequence of scales).
Review: none yet. This note is the author-side audit (Claude). An independent audit by another author is arranged by the
        orchestrator; a cross-lab (GPT) review is owed before any STATUS change.
Triage: RECORD (conditional; external result, no campaign credit), "cross-review owed"
STATUS delta: proposed, for the §1B "Upper side" item, one added clause: "CONDITIONAL on OAI26 truncated Vojta Thm A
  (K=Q, r=1; Lean statement kernel-replayed, unrefereed): f_3(4,n) ≪_ε n^ε, hence R(n) ≪_ε n^ε (Hu hexagon:2612.02171v1,
  external; audit notes/z108/HU.md, cross-review owed). The unconditional exponent 6801/21497 is unchanged."
```

Sources (read-only): `D/news/h2171.{pdf,txt}` (D = main `.pi/side-agents/campaign-z108`); Sutherland's verification page
`D/news/mitvojta` (TruncatedVojta: 8 of 9 checks pass; `lake comparator` mismatch only on an auxiliary instance-proof
constant); challenge statement `/tmp/eslit99/TruncatedVojta.lean` (lines 281–291); OAI26 text
`/tmp/eslit99/Vojtas-conjecture-and-strong-Bombieri-Lang.txt` §1.1 Theorem A.
Replay: `uv run --offline --no-project python scripts/z108_hu_check.py 40` gives `data/z108/hu/check_40.txt`.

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
abc. Also not checked: any formalization of Hu's deduction (none exists).

## 4. The theorem we can state, and ES relevance

**Theorem HU (CONDITIONAL on Thm 2.1 = OAI26 Thm A, K=Q, r=1; the deduction is Hu's §§2–6, audited here).** For fixed
k ≥ 1 and ε > 0, `Σ_{m≤kN} f_k(m,N) ≪_{k,ε} N^ε`. In particular, ES witness counts satisfy f_3(4,n) ≪_ε n^ε, and by
FRONTIER §2.1 (injective (★) ↦ solution map, ordered) R(n) ≤ 6 f_3(4,n) ≪_ε n^ε. The constants are ineffective.

A direct consequence of Thm 2.2 under the same hypothesis: *signed* ES representations 4/n = Σ1/x_i with |x_i| ≤ n^A and
no vanishing subsum also number ≪_{A,ε} n^ε. Take rows t_i = 4x_i/n, so S = {p | n}.

**ES relevance (Assessment).**
* This is an upper bound. It cannot produce existence, and it says nothing about B2 or about ES.
* The mechanism is p-adic repulsion: Vojta on a fibre power blown up along the diagonal, with the pole-only boundary
  counted once.
* It conditionally supersedes the unconditional pointwise exponent 6801/21497 for R(n), but only conditionally. The
  unconditional target in STATUS §2/FRONTIER §7 ("R(n) past 6/19") is unchanged.
* Screening: every lower-tail and zero falsifier is vacuous for an upper bound. The figures are consistent with
  f(n) ≥ (log n)^{log 6+o(1)} and with Elsholtz–Planitzer's expected exp(O(log n/log log n)).

## 5. F1–F4 screens (`data/z58/screens`)

| screen | relevance | result |
|---|---|---|
| F1 R(p)=0 primes ≤ 10¹⁰ | upper bound only | consistent (vacuous) |
| F2 R_𝔊*=0 primes | upper bound only | consistent (vacuous) |
| F3 R₈=0 in [10¹⁰,1.1·10¹⁰] | upper bound only | consistent (vacuous) |
| F4 composite zeros / odd squares | upper bound only | consistent (vacuous) |

## 6. What would change this verdict

* A counterexample to Prop 3.2. This needs a subvariety of U_k^q whose pole-only K+D is not psef. Such a subvariety would
  be covered by curves with deg f*(K+D) < 0 through general points. The likeliest place to look is a surface that is
  covered by G_m-curves (two pole points each) and has negative K_W·C.
* A failure of model compatibility in (5.3) or §6(3).
* A defect in OAI26 Thm A itself.

Our attempts found none of these.
