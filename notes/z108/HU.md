# HU — hostile audit of Hu, "Counting Egyptian fractions over all numerators via a truncated Vojta inequality" (hexagon:2612.02171v1)

## 0. Checkpoint

```
Result: No gap found in Hu's §§2–7 as a deduction from the rational-point truncated Vojta inequality (OAI26 Theorem A with
        K=Q, r=1, = Hu Thm 2.1). The ES consequence is a count upper bound: f_3(4,n) ≪_ε n^ε and R(n) ≤ 6 f_3(4,n) ≪_ε n^ε.
        Our extension (§4 S, conditional) also covers signed representations with no height cap, via an elementary
        sorted size lemma. Linked task (§7): two scoped obstructions to height repulsion toward pointwise ES. Fixed
        positive-definite norm data (PairedNorm included) give only p^{o(1)} points. The unrestricted index-marked
        Mordell witness surface Σ_M has power-many integral points, so no Hu-type bound holds on it.
Label: CONDITIONAL on OAI26 Thm A (K=Q, r=1), whose Lean statement is kernel-replayed (Sutherland, 2026-12-12) but
       unrefereed. The deduction is Hu's (external) and informal; we saw no formalization of it. This note is one
       internal Claude audit of it. §4 Step 1 and §7.1–7.3 are PROVED (elementary, or rel. the classical
       representation count), unconditionally and only as scoped there.
Scope: Upper bounds on counts only. Nothing about existence, so nothing about ES or ES for large primes. The constant is
       ineffective (the proof argues by contradiction along a sequence of scales).
Review: cross-model Astra, `88593a89a:data/z108/xreview/REVIEW_HU_ASTRA.md`, on `00a666a86`.
        Final amendments at 74845224b checked in `261dee506:data/z108/xreview/REVIEW_FIBRE_ASTRA.md`.
        PASS: Theorem HU and Extension S, both conditional on Hu Thm 2.1.
        * Hu Thm 2.1 is a special case (K=Q, r=1, rational points) of OAI26 Thm A, not all of effective Thm A.
        * Theorem HU is external (Hu's).
        * Extension S is our elementary extension of Hu's Thm 2.2. Its priority is not cleared.
        * No existence inference, and no change to the unconditional record.
        §7: the original generalization is REJECTED. The revised scoped §7.1–7.3 pass after the review's fixes (§7.2
        representation bound, wording), all applied here.
Decisions: STATUS change only as the conditional clause below, via export.
           §7 at most as the scoped FRONTIER §6 line in §7.
           Hu Thm 2.1 / OAI26 is not locally replayed and its proof is not audited (see §3).
Triage: RECORD (conditional; external Theorem HU, no campaign credit; Extension S ours, priority not cleared); §7 BARRIER-SCOPED
STATUS delta: proposed, for the §1B "Upper side" item, one added clause: "CONDITIONAL on OAI26 truncated Vojta Thm A
  (K=Q, r=1; Lean statement kernel-replayed, unrefereed): f_3(4,n) ≪_ε n^ε, hence R(n) ≪_ε n^ε (Hu hexagon:2612.02171v1,
  external; audit notes/z108/HU.md, Astra-reviewed). The unconditional exponent 6801/21497 is unchanged." This is
  a separate conditional statement, not an improvement of the unconditional bound. §7 proposes a FRONTIER §6 line.
```

Sources (read-only): `D/news/h2171.{pdf,txt}` (D = main `.pi/side-agents/campaign-z108`); Sutherland's verification page
`D/news/mitvojta` (TruncatedVojta: 8 of 9 checks pass. `lake comparator` fails, and its first reported mismatch is an
auxiliary instance-proof constant; the comparator stops at the first discrepancy); challenge statement `/tmp/eslit99/TruncatedVojta.lean` (lines 281–291); OAI26 text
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
  in any characteristic (Hu's citation [Sch20, Thm 8.14]; the standard bound of Kollár, *Rational Curves*, Ch. II §1). Fixing f'*D = J costs at most deg J equations on the rank-deg J bundle
  p_{2*}L. Constancy of degree on a connected H turns J ⊆ f'*D into equality. The local dimension is then at least
  −Q^a deg f*(K+D) − gw > 0.
* *Contradiction.* Each coordinate Φ_i∘f' lies in H⁰(O(MJ)), has fixed value at z ∉ MJ and satisfies the row equations.
  Lemma 3.1 then leaves finitely many values for Φ∘f', and Ψ recovers f' from Φ∘f'. This contradicts dim Z > 0.
* *Minor expository gap (m1).* The spreading-out must also keep the U_k-nondegeneracy, so that c = Φ(f(z_s)) ∈ U_k(F̄_Q).
  This holds because the subsum functions are units on W₀ and stay units after inverting one element of R. Hu leaves it
  implicit.
* *One sanity example (ours, checked in `check_40.txt`).* Take t(u) = (2, 2+4u, 2+1/u).
  * Then Σ1/t_i = 1 identically. In reciprocal coordinates this curve is the line u₁ = 1/t₁ = 1/2.
  * It meets U_3 for u ∉ {0, −1/2, −1, −1/4}. At u = −1/2 we have t₂ = t₃ = 0, and at u = −1, −1/4 a two-term
    subsum vanishes.
  * Its only poles are at u = 0 (t₃) and u = ∞ (t₂). On the normalisation P¹, the pole-only boundary therefore
    has deg(K+D) = −2+2 = 0.
  * This is consistent with the proposition (q = 1, applied to the closure of this curve). It is not a G_m inside U_3.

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
  once, so N^{(1)} ≤ wt(S_H)+O(1). The coefficient 1 of wt(S_H) is independent of r. The O(1) depends on the fixed
  models, hence on r, which is harmless in Hu's order of choices. This is the only place where the truncated (abc-strength) form is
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

Hu's Thm 2.1 is the special case K=Q, r=1 (rational points) of this statement and of OAI26 §1.1 Theorem A. It is not
all of effective Theorem A. The first reported comparator mismatch (`IsOrder._proof_3`) is a proof term of
`∀ F field, IsLocalRing F`, which is irrelevant by proof irrelevance (statements agree under con-leche/con-ron). The
comparator stops at its first discrepancy. All of this is Sutherland's report; there was no local Lean replay and no
formal equivalence check.

Not checked by us or by Sutherland: the mathematics of OAI26 itself. That is the entire analytic depth, since it implies
abc. Also not checked: any formalization of Hu's deduction (no formalization seen).

## 4. The theorem we can state, and ES relevance

**Theorem HU (CONDITIONAL on Thm 2.1 = OAI26 Thm A, K=Q, r=1; the deduction is Hu's §§2–6, audited here).** For fixed
k ≥ 1 and ε > 0, `Σ_{m≤kN} f_k(m,N) ≪_{k,ε} N^ε`. In particular, ES witness counts satisfy f_3(4,n) ≪_ε n^ε, and by
FRONTIER §2.1 (the (★) ↦ solution map is injective into ordered solutions) R(n) ≤ 6 f_3(4,n) ≪_ε n^ε for odd n ≥ 3. The constants are ineffective.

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
  CONDITIONAL statements. Nothing unconditional improves, and the unconditional target in STATUS §2 item 6 /
  FRONTIER §7 ("R(n) past 6/19") stands as before.
* Screening: every lower-tail and zero falsifier is vacuous for an upper bound. The conditional bound is consistent with
  the almost-all lower bound f(n) ≥ (log n)^{log 6+o(1)} (FRONTIER §1, Elsholtz–Planitzer). It is also weaker than
  the divisor-scale upper bound exp(O(log n/log log n)) conjectured in Elsholtz–Planitzer [EP21, Conj. 1], as cited by
  Hu.

## 5. F1–F4 screens (`data/z58/screens`)

| screen | relevance | result |
|---|---|---|
| F1 odd squares | Thm 1.1 and Extension S hold for every n, including odd squares (where R(m²) = 0). No existence is claimed. | consistent |
| F2 C-even / numerator-8 sub-line | the Σ_m in Thm 1.1 includes m = 8, so f_3(8,n) ≪ n^ε (conditional). It is an upper bound only. | consistent |
| F3 composites | every N is covered. The 285 listed nonsquare composites n ≡ 1 mod 4 through 7,999,801 with R(n) = 0 (`data/z58/screens/README.md`) are consistent with an upper bound. | consistent |
| F4 known zeros | the (★), 𝔊* and R₈ zero lists cannot falsify an upper bound | consistent (vacuous) |

## 6. What would change this verdict

* A counterexample to Prop 3.2, i.e. a subvariety of U_k^q whose pole-only K+D is not psef.
* A failure of model compatibility in (5.3) or §6(3).
* A defect in OAI26 Thm A itself.

Our attempts found none of these.

## 7. Linked task: can height repulsion give a path to pointwise ES?

The question is whether Hu-type repulsion can rule out too many relations induced by a hypothetical Type II failure at
one prime. The user-side upper bound for locally clearable packets is not duplicated here. Only the two scoped
statements below are claimed. Constructions they do not cover are untouched.

**Template (definition only).**
* Call a fixed variety V *(Ψ)* if every subvariety of every V^q has pole-only K+D psef. This is the property Hu's
  Prop 3.2 proves for U_k.
* A repulsion route would combine a Hu-type bound on V with a construction that turns failure at p into ≥ p^η points of
  V of height ≤ p^{O(1)}, with poles in some S of weight O(log p).
* Whether Hu's counting argument extends to other (Ψ)-varieties is **not** checked here.

**7.1 (logic; PROVED, trivial).** Suppose a route uses only some consequence 𝒮(p) of failure, together with an
ineffective bound valid for all p. Then it proves that 𝒮 holds for only finitely many p. So it cannot succeed for any 𝒮
that holds for infinitely many primes. Finite controls alone cannot decide this.

**7.2 (fixed positive-definite norm data give p^{o(1)} points; PROVED, elementary algebraic number theory).**
Fix the following:
* J;
* positive-definite integral binary quadratic forms Q_1,…,Q_J;
* A, and a bound B.

Suppose a construction:
* takes one prescribed tuple of positive integer targets (N_j) ≤ p^A per p (not a union over all such tuples);
* chooses one representation of each N_j by Q_j;
* emits at most B outputs per tuple of choices.

Then it has at most B·Π_j r_{Q_j}(N_j) ≪_{Q,A,B,J,ε} p^ε outputs.

The input fact is r_Q(N) ≤ 6τ(4aN) ≪_{Q,ε} N^ε for Q = ax²+βxy+γy² positive definite, with Δ = β²−4aγ < 0:
* Since 4a·Q(x,y) = (2ax+βy)² − Δy², the map (x,y) ↦ (2ax+βy) + y√Δ sends representations of N injectively to elements
  of norm 4aN in the maximal order of ℚ(√Δ).
* At most Σ_{d|4aN} χ(d) ≤ τ(4aN) ideals have that norm.
* Each principal ideal has at most six generators.
* The PairedNorm data of `D/news/ct1` is an instance, with one prescribed target tuple per p. X = x²+3y² and K = u²+3v² give at most r(X)·r(K) choices.
* Its splits satisfy c² + 3(2i−M)² = p + 3M², because c² = p + 12ij with i+j = M. So there are at most r_{x²+3y²}(p+3M²)
  of them.

So no construction of this type can supply p^η points for fixed η > 0.

**7.3 (the unrestricted index-marked Mordell witness surface; PROVED, elementary).**

*The h = 1 witness.* Let p = 4M+1 and suppose the first denominator (p+3)/4 = M+1 fails. Then every divisor of M+1 is
≡ 1 mod 3, as in `ct1`. So −3 is a square modulo the odd number M+1, and by CRT there is an odd b with
4(M+1) | b²+3. That is, (h,b,c) = (1, b, (b²+3)/(4(M+1))) is an integral point of

`Σ_M : b² + 4h − 1 = 4c(M+h)`   (equivalently 4(c−1)(M+h) = b² − p).

*Marking h as a coordinate gives power-many points without any failure.*
* On Σ_M with c = 2, h = (b²−1)/4 − 2M, which is an integer for every odd b.
* This gives the polynomial curve C : b ↦ ((b²−1)/4 − 2M, b, 2). Its integral points (S = ∅, h ≥ 1 once b is large)
  exist with no failure assumed.
* All coordinates on C are polynomials in b. So C ≅ A¹, its smooth projective completion is P¹, and the only pole is at
  b = ∞. The pole-only boundary therefore has deg(K+D) = −2+1 = −1.
* For fixed M, as H → ∞, the odd b give ≫ √H integral points of height ≤ H. So Σ_M is not (Ψ), and no Hu-type ≪ H^ε bound holds on Σ_M.
* Scope: Σ_M is taken unrestricted. We impose no primality of 4h−1 and no ES conditions at h ≥ 2, and we make no claim
  about witnesses for h ≥ 2 or about other markings.

**Verdict (BARRIER-SCOPED).** Height repulsion cannot be fed by either of the following:
* (a) fixed positive-definite norm constructions as in 7.2, which include the PairedNorm data;
* (b) index marking through the displayed unrestricted Σ_M.

Nothing is claimed about other constructions.

Hu's Theorem 1.1 is for fixed k, and its constants are uncontrolled as k grows (Hu §7). So it gives no bound at growing
dimension.

Proposed FRONTIER §6 line: "Vojta/Hu height repulsion toward pointwise ES (z108 `HU.md` §7): fixed positive-definite
norm data (PairedNorm included) give only p^{o(1)} points (7.2). The unrestricted index-marked Mordell witness surface
Σ_M : b²+4h−1 = 4c(M+h) has the polynomial curve c = 2, with ≫ H^{1/2} integral points and pole-only K+D of degree −1,
so there is no Hu-type bound there (7.3). Other constructions are not covered."
