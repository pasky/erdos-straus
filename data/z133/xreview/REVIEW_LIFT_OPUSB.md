# REVIEW_LIFT_OPUSB — independent hostile review of z133 LIFT (Opus, cross-lab)

Object: `notes/z133/LIFT.md` at `ef3137207` (only file in `git diff 64dabdfcc..ef3137207`; two commits
`6aabfc5c9`, `ef3137207`; **no scripts or data** in the lane). Comparator: `notes/z133/TWODIC.md` at `5465c335e`
(sibling lane, **not** an ancestor of `ef3137207`). Reviewer: Claude Opus (author lab: Astra/GPT).

**Verdict: ACCEPT-WITH-FIXES.** Mathematics of §§1–5 checks out line by line (no gap found). The fixes are about form,
scope wording and novelty: LIFT §§1–4 independently re-derive TWODIC §§1–4, and LIFT §5 repeats TWODIC §10's
"smaller data variant". There is no CLAIMED proof and no major flaw. ES stays open.

**Triage: NULL**, an independent replication of TWODIC §§1–4 by a different seed and a different lift route. LIFT's
self-label "METHOD-CX / NULL" is acceptable; drop METHOD-CX unless TWODIC is withdrawn. STATUS delta: none (agree).
FRONTIER: no new §6 line. At most, append "(also z133 LIFT, independent route)" to the TWODIC/§10 line.

## 1. Outer action, scope and truncation (what is actually constructed)

* L = ℙ¹∖{0,1,∞,w,r,s,R} with moving S. Its geometric group F is free pro-2 on 6 finite meridians. The fibre Δ is free of
  rank 7 with 8 marks. The quotients are F_d = F/([I,I]Γ_{d+1}), I = ⟨⟨a_w⟩⟩.
* **Genuine outer actions** are obtained only through Δ/Γ₄Δ (d=2, where F₂=F/Γ₃ because [I,I]⊂Γ₃) and Δ/Γ₅Δ
  (§4, a section of F/Γ₄). For d≥4 the note gets sections of F_d⋊G_ℚ only. F_d is metabelian along I, and the
  note correctly says (end of §2) that no outer action on any Δ-quotient beyond class four follows. Each depth
  covers one fixed p, one fixed d, and N=N(d) with E=2^N (E=32 for d=2; N≥13, E≥8192 for class four). The seed (2),
  hence b, x and T, depends on N. U depends on (M_d,T). The ramification set T∪U therefore depends on (p,d,N). There
  is **no uniformity in d**, and §5 says so.
* "All 2-power precisions with one finite bad set" (§0, §2, §4) means only that the cocycle is a continuous
  ℤ₂-lattice cocycle on G_{T∪U}. That is automatic for any such construction (TWODIC has the same). It is **not** the
  GLN-type uniformity (one Σ for the full pro-2 kernel, all depths). The wording invites that misreading (fix F1 below).
* Rigidity against TWODIC §10. The rigidity statements are consistent. LIFT §5 bullet 2 is TWODIC §10's smaller data
  variant: fourth-power classes of z and 1−z, then AX⁴+BY⁴=Z⁴ of genus 3, then Faltings. Its "subsequence is constant,
  hence an ES witness" equals TWODIC §10's Consequence. Both scope it to rational approximants, and neither excludes
  nongeometric diagrams. LIFT §5 bullet 3 (fixed Σ gives compactness for true finite-stage actions via
  Hermite–Minkowski and König) agrees with TWODIC §6's "does not give the compactness input of TRANSFER §5": LIFT
  states the converse and identifies no source. I found no contradiction with TWODIC §10's Proposition (the genus-2
  version mod 2).

## 2. Line-by-line checks (hand)

**§1 seed.** t₁+t₂+t₃ = (pC+x+b^E)/(pCx) = (g+1)x/(pCx) = mC/(pC) = m/p. ✓ Solvability:
(−1/g)=−1 (g≡3 mod 4), and (C/g)=(m/g)=1 (for m=8, g≡7 mod 8). So the requirement is (p/g)=−1. This is fixed by g
mod p and p mod 4 through reciprocity, which is compatible with g mod 8m by CRT and Dirichlet. ✓ gcd(E,g−1)=2, so the
E-th powers are the squares; b exists by CRT mod 8g. ✓ v₂(b^E−1)=N+2≥4 and pC≡3 mod 8 give gx≡4 mod 8, so v₂(x)=2. ✓
1±t₂ have v₂ ∈ {2,1}. ✓ Distinctness. ✓ The only failure of (1) is v_b(t₃)=E with v_b(1−t₃)=v_b(S−w)=0, since
b∤x (b∤pC). ✓ The pairing 1−t₁=1−r, 1−t₂=R−s, 1−t₃=S−w is correct, and only S−w involves S among the tested
quantities. ✓ Equivalence of (1) with v_q(t)≤0 for rational t. ✓
*Replayed numerically* (pure Python, `uv run --offline --no-project`, ulimit -v 1 GB, <45 s, mktemp scratch):
* N=5: p=5 (m=4) gives C=71, g=283, b=1427. p=131 (m=8) gives 33, 263, 5347. p=241 (m=8) gives 75, 599, 40819.
  p=409 (m=4) gives 131, 523, 283.
* N=13: p=5 gives b=1051, and p=241 gives b=35419.
* In all of these cases: the exact identity, v₂(x)=2, v₂(y)=0, v₂(1−t₂)=1, v₂(1+t₂)=2, v₂(t_i)=(−2,0,−2), all 21
  dyadic differences in [−2,3] (max |v₂| = v₂(w) = 2 or 3), the sole odd defect (t₃,b,E,0), t₃>0.

**§2 structure of M_d.** I^{ab} is a cyclic ℤ₂[[H]]-module. 𝔞^d·a ⊂ Γ_{d+1}. The map F→B⋊H′, with B the truncated
noncommutative polynomials (degree <d) and H′ unipotent and pro-2, kills [I,I]Γ_{d+1}: a j-fold commutator has additive
degree ≥ j−1 and multiplicative part 1+(degree ≥ j). The map sends ℤ₂[[H]]a onto B with kernel 𝔞^d. So
M_d ≅ ℤ₂⟨X₁..X₅⟩_{<d}, free of rank ∑_{k<d}5^k. ✓ The filtration by degree ≥ j−1 equals the image of I∩Γ_j, and it
injects into Γ_jF_d/Γ_{j+1}F_d (an element of Γ_{j+1} has additive degree ≥ j). So the weights are χ^j. ✓ Weight one
is ℤ₂(1)a, which changes only κ(S−w). ✓ [I,I]⊂Γ₃ (images in degree one are cyclic). ✓ Point-pushing is IA (labelled
peripheral generators span H₁). With [A_i,A_j]⊂A_{i+j}, Γ_kF acts trivially on Δ/Γ_{k+1}Δ. ✓ (This is the same
argument as TWODIC §3.)

**§3 lemma.**
* The Poitou–Tate annihilator criterion with free data at U is valid. Characters extend because ℚ/ℤ is divisible. ✓
* Dual classes that are locally zero at U vanish on inertia and its normal closure, because V is unramified there. I
  rechecked the conjugation identity f(xτx⁻¹)=(1−xτx⁻¹)f(x)=0. ✓
* H¹(G_T,V) is Artinian (finite socle via H¹(G_T,V[2]), Hermite–Minkowski), so one finite U attains the intersection
  over all q≡3 mod 8. ✓
* The set {g : f(g)∈(g−1)V} is conjugation-stable: f(xgx⁻¹)=(xgx⁻¹−1)(xv−f(x)). ✓ Chebotarev applies inside the
  clopen set χ₂⁻¹(3 mod 8), which contains σ because χ₂(σ)=b≡3 mod 8. ✓
* The closure argument is correct. The graded scalars χ^{1−j}−1 (j≥2) have locally constant valuation h_{j−1} near σ.
  So v̄ lies in a finite torsion subgroup of V/V₀, V₀ is trivial and is absorbed, and (g−1)v is locally constant. ✓
* At b: the image is pro-2 (ℤ₂^× is pro-2, and the triangular part is unipotent), and στσ⁻¹=τ^b. So
  (σ−N_τ)f(τ)=0, and on the grade D(1−j) this operator is b^{1−j}−b, of valuation h_j. Hence 2^{B_d}f(τ)=0. ✓
* Application: the local lift through the layers costs 2^{h_{j−1}} per layer, because H²(ℚ_b,ℤ₂(j)) is dual to
  ℤ/2^{v₂(b^{j−1}−1)}. So A_d=∑_{j<d}h_j. ✓ Replayed: h=(1,3,1,4); A₂+B₂=1+4=5, so E=32. A₃+B₃=4+5=9, and with the
  ×16 below N≥13. ✓ h₂ is independent of b≡3 mod 8 (checked b=3,11,19,43). ✓
* New primes q∈U lie outside T⊇supp(t₃), so v_q(t₃)=0 and (1) holds there. Classes at 2 and ∞ are zero, so the dyadic
  geometry and the signs are unchanged. ✓
* This lemma is TWODIC §2's lemma with the constants arranged differently (TWODIC: C_m together with the separate
  calibration factor 2). Both give E=32 at d=2.

**§4 odd weight / class four.**
* G_{{2,∞}}(2) is generated by c and γ (χ₂(γ)=5). Their actions on √−1 and √2 span the Frattini quotient. ✓
* A class locally zero away from 2 (including ∞) gives f(c)=(c−1)v=0, since c acts trivially on D(1−j) for j odd.
  On γ, 5^{1−j}−1≠0 is surjective on D. So Ш¹ of D(1−j), even relaxed at 2, is zero. This gives Ш²(ℤ₂(j))=0 (through
  the direct-limit form of Poitou–Tate; I checked that the finite-level kernel from H⁰ does not obstruct) and gives
  surjectivity of H¹ onto H¹(ℚ₂,·). ✓
* C′=[J,J] in F/Γ₄ is spanned by [a,[h,a]], rank 5, central, ≅ ℤ₂(3)⁵. J/C′=M₃. ✓
* The class-two power formula gives O(nα)=nO(α)+binom(n,2)·(O(2α)−2O(α)). ✓ The local H²(ℚ_q,ℤ₂(3)) is ℤ/8 for
  q≡3 mod 8 (v₂(q²−1)=3), and 8 divides both 16 and 120. ✓ At T∖{b} the local coboundary lifts. ✓ The correction at 2
  by a global C′-cocycle is available because C′ is central, so twisting does not change the action on it. ✓
* This is TWODIC §4 by a different route (kernel C′ over M₃ instead of L₃ over the class-two preimage of T). The
  agreement is a genuine independent confirmation of TWODIC §4.

**§5.**
* Kummer rigidity at weight one: H¹(G_S,ℤ₂(1)) is the ℤ₂-span of −1 and S. ✓
* The quartic Faltings argument: clearing denominators X=UW₂, Y=VW₁, Z=W₁W₂ gives AX⁴+BY⁴=Z⁴, which is smooth of
  genus 3. ✓ "x→∞ forces Σ to grow." ✓ The witness extraction from bounded valuations is ✓ (as in TWODIC §10).
* The compactness converse is a correct sketch (Hermite–Minkowski finiteness of Hom(G_Σ,finite) plus König). It is a
  remark, not a theorem with stated hypotheses.

## 3. Required fixes (by location)

* **F1 (§0 Result; §2 "simultaneous result at every 2-power precision"; §4 Claim).** Say "ℤ₂-integral (continuous)
  for each fixed (p,d), unramified outside a finite T∪U depending on (p,d,N)". Delete or qualify "even to **all**
  2-power precisions with one finite bad set", which reads as GLN-type uniformity.
* **F2 (§0 Result vs Scope).** State both normalisations at once: "section through F/Γ₄ (class three of L), hence outer
  action on Δ/Γ₅Δ (class four of the fibre)". For d≥4 say "sections of F_d⋊G_ℚ only; no outer action on Δ beyond class
  four".
* **F3 (header/§0 and the "new step" sentence of §5 Screens).** Cite [TWODIC](TWODIC.md) and state the overlap:
  * §1 is a variant of TWODIC §1: v₂(x)=2 and C general, where TWODIC has x odd and h even;
  * §3 is TWODIC §2's lemma;
  * §4 is TWODIC §4 by a different extension;
  * §5's quartic obstruction is TWODIC §10's smaller data variant.

  "The new step relative to the power ladder…" is not new relative to TWODIC. Recast it as an independent replication.
  The F_d-at-all-d statement is a direct corollary of TWODIC §2 and is strictly weaker than TWODIC §6's claim (if that
  holds).
* **F4 (§0 Triage).** Make it NULL (independent replication). Keep METHOD-CX only if TWODIC §§2–4 fail review.
* **F5 (§1).** Spell out (−pC/g)=−(p/g) (using (−1/g)=−1 and (C/g)=(m/g)=1), so that the F1 screen follows visibly.
* **F6 (Screens F1).** "when m=4" understates the screen: for m=8, g=8C−1≡7 mod 8 again gives (C/g)=1, so the launch
  also fails at odd squares for m=8.
* **F7 (§3, minor).** "determinant of g−1 in a lattice presentation … adjugate formula" is loose for the discrete V.
  Replace it with the graded kernel bound (kernel of g−1 on V/V₀ killed by 2^{∑_{j<d}h_j}), as used later.
* **F8 (§5 bullet 3).** Label it as a remark (Assessment or sketch) and list its hypotheses: the closed conditions and
  the peripheral-preserving outer group.
* **F9 (§0 Review).** Point to this file. Keep "cross-review owed" until the second-lab replay if the orchestrator
  wants two.

## 4. Coverage, and what was not checked

* **Hand-checked:** every deduction in §§1–5 as listed above, and the consistency of §5 with TWODIC `5465c335e` §10
  (and §§2–4, §6 scope).
* **Replayed:** the §1 seed identities and all dyadic/odd valuations for (p,m) ∈ {(5,4),(131,8),(241,8),(409,4)} at
  N=5, and {(5,4),(241,8)} at N=13. Also the h_j, A_d and B_d constants.
* **Not checked:**
  * the GLN Lean line pins (offline);
  * the étale comparison, specialization and good-reduction inputs beyond standard statements;
  * TWODIC §§5–9 (the even-weight and all-class claims, which would subsume LIFT's F_d result);
  * the screens' premise that 8/131 and 8/241 are the numerator-eight failures (taken from campaign files);
  * any explicit computation of U (ineffective, as the note says).
