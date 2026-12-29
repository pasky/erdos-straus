# Hostile cross-lab review B of z131 SCALE (Opus)

Target: `notes/z131/SCALE.md` at `c525ff388`, plus the §2-only clarification `2ea69e000`, which I read in both versions
(`git show`, `git diff c525ff388 2ea69e000`). That commit touched only the lane note; it added no scripts or data.
Primary sources: BBK = arXiv 2212.06280v2 (`bb.txt`, §§9.1–9.5, 10.1–10.2 read in full); MV = arXiv 0903.3591 (`mv.txt`,
§1, Thm 1.1/1.2 statement). Independent of the other SCALE reviews; I did not read them.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical gap was found. The fixes are about labels and making implicit steps
explicit. **Triage: NULL** (agree). **STATUS delta: none** (agree). There is no proof claim about ES, and none is made.

## 1. What the note claims (restated)

At large hard p (Dirichlet GRH), there are X^{1−o(1)} values b, each with a chain of three direct Type II lifts:
* k₀=(p+4H²)/t has debt W=H/d₀, and W is locked over credits ≤L²⁰;
* k₁=b²+q has G=A=HD, which pays all of H, and debt b, which is minimal over all lifts with A|G;
* k₂≡−p mod 4b, k₂<4b, has credit in bℤ and debt c/(c,V)<b.

The engine is a lower count (1) of forms [H,2B,C] of determinant N=(p+q)/4 with prescribed residues modulo M=N^{o(1)}
and z deep in the cusp (Im z≍L³⁰). It is derived from Heegner-period bounds at level J=2M², at the fundamental
discriminant, followed by a Hecke recursion through the conductor F.

## 2. §2 analytic input: the dedicated check

### 2.1 Level and packet geometry (PASS)
* **Single orbit and stabilizer.** At an odd l^e‖M, with −N a unit square, every residue (H,B,C) with HC−B²≡N is
  SL₂-equivalent to 2B₀xy. The swap that would identify c·xy with −c·xy has det −1, but (x,y)→(y,−x) has det 1, so the
  orbit is unique. The stabilizer is the split torus. Orbit size is l^{2e}(1+1/l), which equals [Γ:Γ₀(l^{2e})].
  * Replayed (§4 C): 12 residue triples mod 3 and 108 mod 9, exactly as predicted.
* **2-adic step.** Q mod 2 is the functional Hx+Cy. H,C odd picks one of the three lines; this is a Γ₀(2)-type
  condition. In the basis where the zero line is e₁, a′≡2 mod 4 holds automatically: 4|a′ would force B′²≡−N≡3 mod 4.
  B′ is odd. This is the ramified Heegner condition at 2 with 2‖J. The 2ea69e000 sentence on this is correct.
* **One point per class.** The forms in a class with residue r form exactly one Γ_r-coset orbit, namely
  {Q∘g₀γ : γ∈Γ_r}. Automorphs are trivial because N>1. Conjugating by diag(M,1) turns Γ_r into Γ₀(2M²).
  * The transformed form has J|a and B fixed mod J. Its ideal (J,−B+√−N) is the Heegner ideal of Gross–Kohnen–Zagier.
    Cyclic quotient and invertibility hold since (J,F)=1.
  * So each prescribed triple yields a Pic(O_F)-orbit Heegner packet on X₀(J), up to an isometry that depends on the
    triple. The isometry preserves the Sobolev norms, so the error in (1) is uniform over triples. This uniformity is
    used but not stated (Fix 4).
* **Main-term normalization.** Replayed (§4 C) at N=10⁹+1, h(−4N)=40,960, using reduced forms (Φ=1_F):
  * the fraction of classes with H,C odd is 0.3337 (1/3 predicted);
  * the per-triple counts mod 3 lie in 1115–1157 against a prediction of h/36=1137.8 (max deviation 0.68σ);
  * mod 9 they lie in 100–153 against h/324=126.4 (max 2.36σ over 108 cells).

  This confirms that the main term in (1) is ∫Φ/[Γ:Γ₀(2M²)]. It is a normalization check, not an asymptotic one.
* **Disjoint translates.** The support |Re z|≤1/4, Im z≥2 lies in the open level-one fundamental domain, so the
  translates are disjoint. Invariant derivatives are of size y∂ₓ ≈ L⁶⁰, i.e. polylogarithmic. The plateau mass is ≍L⁻⁶⁰.
  All of this is correct.

### 2.2 Fundamental-discriminant period bound (2) against BBK and MV (PASS, with a source caveat)
* **Cusp forms.** BBK Lemma 10.3 (with (10.1)) has every ingredient the note says it has:
  * the exceptional set S covers N·D·∞;
  * the bound |I_p|≤D_p^{−1/2} at ramified p comes from Cauchy–Schwarz and the §3.4 measure. It does not depend on the
    level, so the ramified 2‖J is covered;
  * at split p, the torus is moved to the diagonal by k_p∈K_p and the decay (1+|t|_p)^{−δ}·dim σ_p^{K₀(p^k)} holds with
    any δ<1/2−7/64, giving I_p≪k;
  * I_∞=O(1) holds uniformly in ν, because u_∞ is spherical and g∞⁻¹T(ℝ)g∞=K∞;
  * the constant is c≪e^{O(|S|)}. BBK suppress the spectral dependence, and the note restores it polynomially through
    Hoffstein–Lockhart. That is legitimate.
* **Basis.** BBK Remark 9.1 says any orthonormal basis of σ^{K₀(N)} will do. This covers the oldforms in B_cusp(J).
* **Subconvexity.** MV Thm 1.1, checked in the source text: "absolute δ>0 … for π on GL₁(𝔸) or GL₂(𝔸) … L(π,1/2)≪_F
  C(π)^{1/4−δ}". It is uniform in π. Applied to π=σ⊗χ_E with C≪D₀²[J(2+|ν|)]^{O(1)}, and with convexity for L(1/2,σ),
  it gives |W|²≪D₀^{−2δ_MV+ε}[J(2+|ν|)]^{O(1)}. So δ₀=δ_MV−ε for W itself. The note's (2) is correct.
* **Eisenstein series: BBK 10.5 as displayed is not usable, and the 2ea69e000 caution is necessary.** The classical
  identity Σ_Q E(z_Q,s)=(√|D|/2)^s ζ_E(s)/ζ(2s) holds at level 1 for the maximal order. It shows no exp(−π|t|/2) decay.
  * Replayed to 30 digits (§4 D) for D=−23 and D=−47 at t∈{0.7,5,10,15}. At D=−23, t=10 the left side is 7.21 while
    e^{−πt/2}=1.5·10⁻⁷.
  * So BBK Lemma 10.5's displayed factor cannot hold for the spherical unit vector at fixed D and t→∞. It is presumably
    a completed/finite L-function slip, and is harmless in BBK's own application.
  * The note correctly uses only the squared formula with finite L-functions, polynomial in t: L(1/2+it,χ∘Nr) is
    bounded by MV in degree one, and 1/L(1+2it,χ²) contributes a log (or a zero at the pole).
  * Fix 2 asks for the identity to be recorded as the anchor.
* **Residual spectrum.** Only constants contribute, per BBK §9.5 ("only the trivial character 1 contributes").
* **Not verified.** I could not consult Wu Prop. 2.23 or the Waldspurger/FMP local normalizations, so I have not checked
  the claim that the Eisenstein local factors at a split prime with ramified χ_p obey the same bound "without changes".
  I find it plausible: the principal series is tempered and the vector's compact orbit has polynomial size.

### 2.3 Conductor transition (PASS)
* **Hecke identities.** Both identities hold as multiset identities of CM points (with ±1 units):
  * (l+1)μ_f(T_l u)=(1+χ)μ_f+(l−χ)μ_{fl} for l∤f;
  * (l+1)μ_{fl^a}(T_l u)=μ_{fl^{a−1}}+lμ_{fl^{a+1}}.

  Replayed (§4 B) by building the l+1 index-l sublattices of every reduced form and comparing multisets. All **735/735**
  (D₀,f,l) cases matched. They used 21 values of D₀, f∈{1,3,5,7,9,15,25} and l∈{3,5,7,11,13}, and included ramified l
  (χ=0) and l|f.
* **Level structure.** It is transported unchanged because (F,J)=1: F²|N, N is odd, and M is prime to N with 3∤N.
* **Recursion.** After rescaling, the recursion is m′_{a+1}=λm′_a−m′_{a−1}, with m′₁=(lλ−√l(1+χ))/(l−χ)≪l^{7/64}. So
  |μ_{fl^a}|≪(a+1)l^{−a(1/2−7/64)}|μ_f|. I checked this by hand. Kim–Sarnak applies at unramified l at any level.
* **Combined bound.** C^{ω(F)} gives F^{o(1)}, so with (2) one gets N^{−δ}, δ=min(δ₀,0.195)−ε. This holds even when D₀ is
  bounded.
* **Extra units.** The "maximal Gaussian case" is vacuous here: 4|D₀ excludes −3, and D₀=−4 would make N a square, but
  N≡2 mod 3.
* **Eisenstein eigenvalues.** χ(l)l^{it}+χ̄(l)l^{−it}, unitary (|α|=1).

### 2.4 Spectral summation (PASS)
* **Bound.** Cauchy–Schwarz gives
  |avg−mean| ≤ ‖(1+Δ)^KΦ̃‖_{L²(prob)}·(Σ(1+λ)^{−2K}|W|² + ∫Σ_Eis)^{1/2} ≪ L^{O(K)}J^{O(1)}N^{−δ}.
  Since J=exp(O(w⁴))=p^{o(1)}, this is N^{−δ+o(1)}.
* **Pointwise expansion.** BBK (9.9) gives the pointwise expansion for C_c^∞, and Φ̃ qualifies.
* **Elementary Weyl upper bound (2ea69e000).** Sound at sketch level:
  * cuspidality kills the constant term above T=100J(2+R);
  * horizontal Poincaré with width ≤J gives a factor ≤10⁻⁴;
  * cell means of size c/(2+R) on the bounded bi-Lipschitz pieces give O(c²);
  * the number of cells is poly(J,R).
* **Eisenstein count.** BBK §9.4 gives Σ_{M′²|J}φ(M′)τ(J/M′²) Eisenstein vectors, which is polynomial.

**Conclusion on §2.** (1) is credible at careful-sketch level. It is a level-aspect Duke theorem with polynomial level
loss; compare the known precedent of Harcos–Michel (Invent. 2006) for Heegner points on X₀(q). No downgrade is needed.
The existing "needs specialist scrutiny" flag should stay, because:
* the external local factors (Wu, Waldspurger) are used through proofs, not statements;
* one cited display (BBK 10.5) is literally false.

## 3. §§1, 3–5: line-by-line elementary check (PASS)

* **Residue supplies (§3).**
  * p≡1 mod 8 gives q≡3 mod 8 and N≡1 mod 4.
  * −N is a unit square at 3 (N≡2 mod 3) and at q ((−p/q)=(−1)(−1)=1).
  * The characters for t and f are independent once N is not a square.
* **Prescription.** All of the following check:
  * the orientation at t gives t|p+4H²;
  * q|C, with q∤B (B²≡−N is a unit mod q);
  * f|k₁ via 4B²≡−q;
  * HC≡p/4 mod f;
  * #triples ≈ φ(9P)·t·2q·2f against an index ≍M², giving density ≫1/(PL^{O(1)}).
* **Middle identity.** A=(p+q+b²)/(4q)=HD, x₁=qA and p+4Ab²=(4A−1)k₁. x₀=k₀(t+1)/4−H², and (H,k₀)=1 gives
  d₀=(H,(t+1)/4).
* **Guards (§4).**
  * Type I fails at f because (−A/f)=(−1)(p)(q)=−1, and likewise for qA.
  * G=qA forces u²≡−1 mod k₁≡3 (4), which is impossible.
  * For G=A, u²≡b² gives k₁|b²−u²<k₁, so u≥b.
  * The d=q branch leads to (qh)²−qjb²=q(jq−1) with 1≤j<q. The ideal count is τ(…)²=L^{o(1)}, units contribute O(L)
    (fundamental unit ≥ golden ratio), and summing over j<q≈L¹⁴ deletes L^{O(1)} values of b. Correct.
* **Bank and spanning (§§3, 5).** The arithmetic holds:
  * (r/k)=(−k/r)=(p/r)=χ(r), using k≡3 (4) and k≡−p mod 4P;
  * k/h is a nonsquare thanks to the χ(r)=−1 prime;
  * s≤√(8X);
  * the bank union bound is exp(.01n)·2·(.51)ⁿ→0;
  * E=exp(O(w^{2.5}))≪exp(.01w³), so the residue blocks are complete;
  * 2^{−w^{1.5}} beats any L^{−C}.
* **Exit at k₂.**
  * Dirichlet with Q=3 gives c≤k/4. Then G₂=ga²|36P|b, and 3∤k because k≡−p mod 9.
  * The credit is G₂·(b/G₂)(c,V)=b(c,V) and the debt c/(c,V)<b.
* **Counting.**
  * Multiplicities τ(B²+N) and τ(x/P), with Landreau-type block moments and ρ(l^a)≤4l^{⌊a/2⌋}, cost only a log power.
  * X/P≫p^{.1} is needed for the moment, and it holds.

## 4. Independent replays

Scratch: `mktemp -d` (/tmp/scaleB.DQG0). All runs used `uv`, `ulimit -v` ≤3 GB, timeout ≤170 s, one process. No script
exceeded about 2 minutes. They are not committed (single-file deliverable); their logic is described below.

* **A. End-to-end construction (§§3–5).** 400 Mordell-class primes p≈10¹⁵, taken from p≥10¹⁵.
  * Setup: q, t, f chosen by the §3 sign rules, and P = one χ=−1 prime plus one χ=+1 prime split for −N.
  * Forms are enumerated by CRT on B (9P|B, B even, q|B²+N, f|4B²+q) and H|B²+N, with all §3 residue conditions.
  * Result: **67 levels**. Every assertion passed:
    * k₀,k₁≡3 (4) in (0,p), d₀=(H,(t+1)/4) and x₁=qA;
    * the identity p+4Ab²=(4A−1)k₁, with f|k₁ and q∤b;
    * Type I is excluded at f, and G=qA has no Type II root;
    * an exact minimum over all square roots u of the G=A congruence mod k₁ (complete, since qb<k₁) gave
      **debt = b in 67/67, with no cheaper d=q lift**.
  * At k₂, 46/67 levels got a constructed lift with credit in bℤ and debt <b, all assertions passing. The other 21
    failed the toy spanning test, as expected with |P|=2. They do not test the asymptotic claim.
* **B. Hecke/CM-isogeny multiset identities** (§2 Conductor): 735/735, as in §2.3.
* **C. Orbit counts and main-term normalization of (1):** as in §2.1.
* **D. Eisenstein Heegner period:** Hecke's identity matched to 30 digits, as in §2.2.

## 5. Required fixes (by location)
1. **§0 Label.** Add that (1) is an unpublished careful-sketch adaptation. BBK Lemmas 10.3/10.5 enter only through
   their squared period formulas ((10.1), Wu Prop. 2.23) and the local estimates in their proofs, not through the
   displayed statements. Name Waldspurger/FMP, Wu, Hoffstein–Lockhart and Siegel (or GRH) explicitly as inputs.
2. **§2 Eisenstein.** Record the level-1 anchor Σ_Q E(z_Q,s)=(√|D|/2)^s ζ_E(s)/ζ(2s). State that BBK 10.5's displayed
   e^{−π|t|/2} is inconsistent with it (§4 D) and is not used. As written, the caution reads as optional.
3. **§2 Conductor.**
   * Write μ_f(T_l u), not μ_f T_l.
   * Say why (F,J)=1: F²|N, N is odd, M is prime to N.
   * Say that extra units cannot occur here (4|D₀ and N is not a square), instead of the Gaussian remark.
   * Give δ explicitly as δ=min(δ_MV,(1/2−7/64)/2)−ε.
4. **§2 Level.** Add one sentence: each prescribed triple gives its own isometric identification with a Heegner packet
   on X₀(J), and the error in (1) is uniform over triples because Sobolev norms are invariant.
5. **§3 after (3).** State the error budget for summing (1) over ≍P·L^{O(1)} triples: P·N^{−δ}·h is negligible
   because P=p^{o(1)}.
6. **§0 Review line.** To be updated at export; this is not the author's job.

## 6. Coverage and what was not checked

**Checked:**
* every line of §§1, 3–5 by hand;
* §2's Level, Conductor and spectral-summation steps by hand;
* BBK §§9.1–9.5, Lemmas 10.2–10.5 and their proofs, against the note;
* MV Thm 1.1, statement only.

**Not checked:**
* the proofs in MV and BBK;
* Wu Prop. 2.23 and the Waldspurger/FMP local normalizations, which were unavailable;
* Kim–Sarnak, and the uniform Hoffstein–Lockhart bound for all σ on Γ₀(J), including dihedral forms;
* the GRH prime-character estimates (taken as in SIGN §2 and prior reviews);
* the CHARGE lock (previously reviewed; spot-consistent here);
* asymptotic ranges numerically (toys are far below the onset);
* priority and literature novelty.

No CLAIMED proof, no major flaw and no service issue.
