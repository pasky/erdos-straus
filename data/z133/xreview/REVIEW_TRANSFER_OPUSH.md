# Hostile cross-lab review: z133 TRANSFER at `32a1ba83c` (§9 focus, §8 patch)

Reviewer: Claude Opus (side agent z133-rtransferh), 2026-12-30. Author: Astra. Object:
`git show 32a1ba83c:notes/z133/TRANSFER.md`; diff `8d8acef0d..32a1ba83c` (only the note changed: §0 edits, new §8, §8.1, §9;
no scripts or data).

**Verdict: ACCEPT-WITH-FIXES** (§9 and §8). No proof of ES is claimed, and none is implied. No major flaw found. The
conditional §9 theorem and its ES input/output follow from the pinned GLN clause and classical inputs. The fixes concern
form, scope and labels, plus two sketched steps that should be written out.
**Triage:** I agree with the note. §9 is an interface/NULL item (an exact conditional re-encoding, equivalent to finding three
rational points), with STATUS delta none. §§7–8 are BARRIER-SCOPED (one FRONTIER §6 line).

## 1. Coverage

* **Read line by line:** §0, §1, §2 (GLN bridge), §3 (formulas (3)–(5)), §4, §8, §8.1 and §9. §§5–7 were read only as far
  as §§8–9 use them (§7.4 rigidity and the §7.5 depth count).
* **Checked against the pinned GLN source.** A local copy of `Challenge.lean` with SHA-256 `7192667d…4e1d` matches the
  pin. The checked lines are: `ProPLawWithCuspsAtEveryPrime` (37205–07); `IsProSurfacePresentation`, `HasProType`,
  `IsProHyperbolic`, `IsGroupOfCurve`, `IsPuncturedCurve` and `IsGeometricWithCusps` (36412–48); `Extension` (29580–606);
  `IsUnramifiedAt` (36100–03); `cuspidalInertia`/`IsCusp` (29681–700); the conjunct at 37713. The note's paraphrase is
  accurate. The clause needs IsProHyperbolic plus outer unramifiedness at cofinitely many finite places plus an
  `IsGroupOfCurve` realization at each place above ℓ. Nothing else is required (no Langlands data). Note that the same
  conjunct block also asserts unramified *non*-geometric pro-p surface extensions exist. That is consistent with the clause
  needing local geometricity.
* **Replayed** (one uv/sympy script, ulimit 2 GB, <45 s, mktemp scratch):
  * §7.3: the minimal M with `M·P(1)=0`, for a cubic in the binomial basis vanishing at 0,4,8,12, is exactly **128** ✓.
  * §6 finite version: for q∈{3,11,19,27,43,59} and odd b, every orbit of `i↦qi+b mod 128` has length divisible by 64 ✓.
  * §7.5: mod 2^18, orbit lengths are divisible by 2^17 (q=3,11) ✓.
  * Depth constants: b=4,456,483, d=8,912,967, c=8,912,968 ✓, and (15) is consistent with `d+1=2+2b` at n=N+2 ✓.
* **Hand-checked:** the 2-adic-log valuations in (14) (args ≡3 mod 8 give v₂(log)=2, so v₂(v_a z₀)≤16) ✓, and
  v₂(Q²−1)=3 ✓.
* **Not checked:** §5's moving-prime lemma in detail; §6's main proof beyond the orbit count; the §7.1–7.3 arithmetic
  construction (only the constants were checked); TWODIC (§§1–4 or §§6–9); Lean. No literature priority search beyond
  Hoshi (below).

## 2. §9: is the GLN one-place pro-2 implication justified?

I went through the proof step by step, trying to break it. Each step holds.

1. **Finite ramification ⇒ outer unramified a.e.** Use the base point −1, whose four marks are distinct mod every odd q,
   so the pointed action is unramified at odd q. Fix q outside the finite set. The displacement u is trivial on I_q at
   abelian level by hypothesis 2. Take a first nonzero graded term in degree j≥2. Since I_q acts trivially on gr_j, `u|I_q`
   is a homomorphism there, and `u(στσ⁻¹)=σu(τ)` gives `(q^j−q)u(τ)=0`, so the term vanishes by torsion-freeness. Wild
   inertia has trivial image. Hence the point-push outer action is trivial on all of I_q (all conjugates), which is
   GLN's `IsUnramifiedAt` ✓.
2. **The family action is a legitimate GLN `Extension`.** Set Δ=Φ (free pro-2, rank 3, four peripheral classes, centreless)
   and E=Aut(Φ)×_{Out}G_ℚ.
   * (0,4) satisfies `2<2g+n` ✓.
   * `conj_mem` holds: pure point-pushes and the diagonal cusp keep each class, with χ-powers ✓.
   * The step "the geometric base acts through its pro-2 quotient" is correct but stated too tersely. Point-pushes act
     trivially on H₁(Φ;𝔽₂), and the preimage in Out(Φ) of the trivial element of GL(H₁(Φ;𝔽₂)) is pro-2. So the profinite
     π₁(Ȳ) acts through a pro-2 quotient, and the kernel of Π→Π^(2) acts trivially. Fix F3.
3. **Local realization at 2.** Geometric conjugacy to s_t changes the outer action by an inner automorphism or a change of
   marking only. Because Φ is centreless, the extension over G_{ℚ₂} is then isomorphic to π₁^(2) of
   `ℙ¹_{ℚ₂}−{0,1,∞,t}`. Composing with profinite → pro-2 gives GLN's f, with `f''D=Δ`, the kernel equal to the pro-2
   kernel, and matching cusp groups ✓.
4. **Output curve.** The free pro-2 rank is 3 with four distinct peripheral classes. This forces (g,n)=(0,4): (1,2) has only
   two classes. All cusps are rational, since each class is Galois-fixed, so the curve is ℙ¹ minus four rational points.
   Normalising three of them to 0,1,∞ gives t′∈ℚ∖{0,1} ✓. No uniqueness clause is needed ✓.
5. **Scalar recovery.** This is the crux, and it is correct.
   * There is a single unit e: by the homology sum relation, every peripheral generator goes to the same unit power ✓.
   * e is rational: one of v₂(t′), v₂(1−t′) is nonzero. Then `e=v₂(t)/v₂(t′)∈ℚ∩ℤ₂^×`, so a and b are odd ✓.
   * Kummer completion is injective on ℚ₂^× ✓. Hence `t^b=t′^a` and `(1−t)^b=(1−t′)^a` hold in ℚ₂.
   * Degree: all conjugates of t lie on the circles |τ|=|t′|^{a/b} and |1−τ|=|1−t′|^{a/b}, so the degree is ≤2 ✓. Taking
     norms gives b | d·v_q(t′) with d≤2 and b odd, so b | v_q(t′) ✓. Hence t′=u^b with u∈ℚ, and odd b-th powers are
     injective on ℚ₂^× (the only torsion is ±1), so t=u^a∈ℚ ✓.
   * The S₃ relabelling preserves both equations, because transformed coordinates are signed monomials and a is odd ✓.
   * On (0,1), `e↦x^e+(1−x)^e` is strictly decreasing for all real e, negative e included. So e=1 and t=t′ ✓.
6. **Identifying the family classes with the section classes.** The note writes `J_{0∞;T₀,1}=κ_s(T₀)` and the analogue
   for 1−T₀. This is right: the Kummer covers of Z and 1−Z live on the total space, and the fibre over the moving mark is
   the T₀ tower. But the note says only "transport along the base section". A two-line version with an explicit fibre base
   (for example the tangential point at the constant cusp ∞, a ℚ-section of the family) would close the sketch. Fix F3.
7. **Rigidity after e=1.** After one geometric conjugation the two sections agree literally at 2.
   * j=1: the difference is a coboundary `(χ−1)m` that vanishes on G_{ℚ₂}, so m=0 ✓.
   * j≥2: the graded cocycle is unramified at every odd q, whatever the splitting, since gr_j has weight j on both sides.
     Hence it factors through G_{{2,∞}}(2): the kernel argument is pro-2 by pro-2 and therefore trivial. G_{ℚ₂} surjects
     onto that group, since −1, 2, −2 are independent modulo squares in ℚ₂. So the cocycle is 0 ✓.
   * Lower-central quotients separate points, so the sections agree.

**Coupling in the ES application.** It is correct that no coupling is needed. The theorem returns each t_i rational and
equal to its dyadic point, so `∑t_i=4/p` in ℚ₂ is a rational identity. Positivity at ∞ gives t_i>0. The odd-q disjunction
gives v_q(t_i)≤0, as in (6), and v₂(t_i)≤0 is imposed. So t_i=1/m_i ✓. The converse is unconditional ✓. The criterion is a
conditional *equivalence*: conditionally on GLN, "three such sections" is exactly "three rational unit fractions". The
note's own sentence "reduces the rank…, not the strength" is the right scoping.

**Is the input credible? Sanity attack.** The §9 consequence is a strong pro-2 section statement for the tripod over ℚ. The
pro-p section conjecture is known to fail in general, globally and over p-adic fields (Hoshi, *Publ. RIMS* 46 (2010)
829–848). So everything rests on local geometricity at 2 together with finite ramification.

I tried the natural route to a counterexample. Find a finite S for which G_S(2)/ℚ has the decomposition group D₂ as a free
factor, then glue s_t for an irrational t. This fails over ℚ:
* torsion: D₂ is torsion-free, while complex conjugation has order 2;
* rank count: d(G_S(2))=|S| and r=|S|−1, which no free product D₂∗ℤ/2∗(…) can match.

Groups unramified outside {2,∞} force t∈{2,−1,1/2}. So I found no contradiction. But §9 is a sharp falsifier of the GLN
clause, and the note should say so (F5).

## 3. §8 patch (arbitrary peripheral outer actions)

The logic holds.
* **Through degree two.** With (7), the normalised coordinates satisfy A_{0j}=A_{10}=0. The differences then give
  `K(i)=−A_{i0}` and `J_{a∞;i0}=−A_{ia}`, and λ_{ab}=λ_{a∞}−λ_{b∞}. So the K data on all finite differences determine
  every A_{ij} up to a coboundary. I checked this by hand. Literal agreement at 2 kills the coboundary, and the A's fix the
  action mod Γ₃ ✓.
* **Degrees j≥3.** The difference is a cocycle in Hom(Π^ab,gr_j), of weight j−1≥2. That is why no restriction on auxiliary
  primes is needed, and §7.4 applies ✓.
* **The unit e at 2.** K(w)=κ(k/p) has nonzero 2-valuation, so e=1. Injectivity then identifies the local marks, and the
  remarking automorphism is applied globally without changing K ✓.
* **Section extraction.** This step (h_S, the twist by u*) is compressed but standard. I did not re-derive the claimed
  identification of the twisted action with the S-based splitting beyond plausibility.
* **§8.1** rests explicitly on TWODIC §§6–9 at `3fbfd4026`, which is unaudited. §0 does not say so; see F2.

## 4. Required fixes

* **F1 (§0 Result).** The sentence currently reads as unconditional. State "CONDITIONAL on GLN's
  `ProPLawWithCuspsAtEveryPrime` (type (0,4))" inline. Replace "would be rational" with "would be the sections of rational
  points, up to geometric conjugacy". Specify "geometric at 2 at a ℚ₂-point, not a tangential one". Replace "three
  independent" with "three separate (uncoupled)".
* **F2 (§0 Additional results/Label).** §8.1 is CONDITIONAL on TWODIC §§6–9 at `3fbfd4026`. Do not include it in the
  "PROVED" sentence for §§5–8.
* **F3 (§9 proof, ¶2).**
  * Add the 𝔽₂-homology/pro-2 argument for why π₁(Ȳ) acts through its pro-2 quotient.
  * List the GLN predicates checked: (g,n)=(0,4), `conj_mem`, cofinite `IsUnramifiedAt`, `IsGroupOfCurve` at 2 with θ,
    and E as the pullback with Δ=Φ.
  * Give an explicit fibre base (for example the tangential point at ∞) for the identity J=section Kummer class.
* **F4 (§9 proof, ¶1).** Replace "Outside the finite set in 2" with "outside the finite set of hypothesis 2 (and 2)".
* **F5 (§9).** Add one sentence of context and falsifier. The pro-p section conjecture fails in general (Hoshi 2010), so
  §9 uses local geometricity at 2 essentially. A finitely ramified pro-2 tripod section that is locally geometric at an
  irrational ℚ₂-point would refute the GLN clause.
* **F6 (§9 input/output).** Add a screen line. The same three-section criterion for 8/p is (conditionally) exact, so it
  fails at p=131 and 241. Any supply argument must therefore be numerator-sensitive. State that §9 is NULL/interface
  (a re-encoding), not progress on the existence step.

**Note, no fix needed:** the second equation and the circle/degree step are essential. `t^b∈ℚ` alone does not force
t∈ℚ: cubing is bijective on ℤ₂^×, so for example ∛3∈ℚ₂∖ℚ. The note handles this correctly.

No CLAIMED proof, no service issue.
