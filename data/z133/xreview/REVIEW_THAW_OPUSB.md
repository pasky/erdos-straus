# Hostile review B of THAW (`notes/z133/THAW.md` at `14346c6dc`)

**Reviewer:** Claude Opus (cross-lab reviewer of Astra work), 2026-12-30. Read `git show 14346c6dc:notes/z133/THAW.md` (144
lines). The diff `64dabdfcc..14346c6dc` touches only the note for THAW; there are no THAW scripts or data. Interfaces I read:
TWODIC §§7–8 (at `c88f26611`, and the `3fbfd4026→5465c335e` diff), TRANSFER §9 (at `02c771f4e`), and the TWODIC review
pins in its §0.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main line: the §4 Lemma, the §5 choice of points, the
§6 congruence recursion and the §7 mismatch. **No CLAIMED proof.** The note makes no claim about ES, and it says correctly
that the exclusion of full lifts is conditional on TRANSFER §9 and GLN. The fixes concern the label (an internal
dependency is presented as classical), and the wording of §0 and §1, which hides that the §7 non-convergence is imposed
by a free choice. There are also some unexplained hypotheses. **Triage:** BARRIER-SCOPED (agrees with the note), which
means one line in FRONTIER §6. **STATUS delta:** none (agrees).

## 1. Coverage

| item | how | result |
|---|---|---|
| §1 interface ↔ TRANSFER §9 disjunctions | by hand | ✓ For x=1/(1−T): K(x)=−B and K(1−x)−K(x)=A+κ(−1). For x=1/T: K(x)=−A and K(1−x)−K(x)=K(T−1). So (1) is exactly TRANSFER §9's "v_qA_i=0 or v_q(B_i−A_i)=0", and the sign condition matches |
| (1) is nearly automatic | by hand | A=κ(ε)+ακ(3) has valuation only at 3, and there B is locally 0 (completed tangent at 0). Correct, but say so: (1) is the content of A being fixed, not a separate fact |
| §2 interior/cusp/good-reduction comparison | read; standard | accepted (tame specialization, SGA 1 XIII 2.12). Not re-derived in tangential form |
| §2 close sections at q≡3 mod 8 | by hand | ✓ H¹(G_q,ℤ₂(j))=ℤ₂/(q^j−1) for j≥2, because inertia gives H⁰(Frob,ℤ₂(j−1))=0. Losses v₂(q^j−1) depend only on j in this class. Degree one loses one bit (q−1) |
| sensor (4) ⇒ parity of ord_a(3) | hand + replay | ✓ The Frattini fibre at the unit tangent is trivial, so T₀ and 1−T₀ are squares mod a. If a≡3 mod 8 then 3 is a square (ε=+) or −1 and 3 are both nonsquares (ε=−). Replay: 0 failures over a<6000 |
| (5) ⇒ n_a has no prime factor ≤L except a single 3 | hand + replay | ✓ (L=13, 86 admissible a, 0 failures). For ε=+ one gets a≡11 mod 24, so 3∤n_a. For ε=−, a≡1 mod 3 and a≢1 mod 9 |
| §3 Chebotarev density with (5) | by hand | ✓ Odd inertia maps into C, complex conjugation acts by −1 on C^ab, so the intersection with ℚ(μ_N) is multiquadratic. Every square class mod b≥5 and mod 9 contains a non-1 residue |
| §3 Frattini surjectivity of the displacement on H | by hand | ✓ The tangent action is unramified outside 2,∞. Inertia images at 3 and l are (r,0) and (0,1) |
| §3 Poitou–Tate reduction | by hand | ✓ The sequence ⊕_J H¹ → H²_c → H²_{c,D} → ⊕_J H² gives ker(loc_J) ≅ {c∈H¹(G_{D∪J},Dlat): c\|_J=0}^∨ ⊂ H¹(G_D,Dlat). The weight≥2 part of H²(G_a,Tlat) has bound 2^{v₂(a^{j−1}−1)}, and weight one is excluded (ℤ₂). Artinian choice of J ✓ |
| §3.2 P_λ(f)(f−1)=0 on Dlat | by hand | ✓ (f−λ^{1−j}) lowers the filtration. The factors commute |
| §3.2 step-N interpolation replacing TWODIC's even-index one | by hand | ✓ Degree ≤(m−1)²+m ≤ m². With nodes iN, det[binom(iN,j)]_{0..M} = N^{M(M+1)/2}, so the loss is v₂(N)·M(M+1)/2, bounded by m (and by L under (5)) |
| §3.1, §3.3 orbit and descent | structural comparison with TWODIC §§7.3, 8.1–8.2 | plausible. The inner derivations r·ad e₀ and ad e₁ iterate on e₁ to give the e₁-ideal integrally, with r odd. **The extraction was not re-derived** |
| §4 local targets | by hand | ✓ At q\|1−T₀: ord(3)\|2r with r odd, so 2κ_q(3)=0, and 2κ(3)\|_{G_q}=dy gives primitive (δ/2)y with no v₂(q−1) loss. At 2 it is the compact locus. At 3 the seed's B is a 1 mod 3^r unit, so it has trivial 2-completion |
| §4 sensors: zero first class | by hand | ✓ but not spelled out in the note (fix 5) |
| §4 global recursion | logic checked | ✓ The abelian discrepancy is zero at each order (additivity), so the J-weight-one image is 0 and §3 applies. The bit budget K>2M is plausible. Constants not recomputed |
| §5 shells, bijection, density, Baire | hand + replay | ✓ 3^{odd} = 3+8ℤ₂ was checked exactly mod 2^20. 1+3^α ∈ 4ℤ₂^×. x₂=(w−x₃)−x₁ stays in the shell |
| §6 (6) and the step-3 residue formula | replay | ✓ 0 failures over random r=n_q s q^j for both signs, q<700. The residue constant depends only on (q,ε) |
| §6 recursion end-to-end (toy) | replay | ✓ ε=+, r₀=3, L=13, m=3, sensors J={107,179}, random β_a mod 8 and unit classes, d=191, q*=383, M=383. CRT r (821 bits): all v_q(1−3^r) at 13<q≤383 hit targets mod 8, with size ≥m at J. Primes ≤L have the r₀ valuations, unit classes at J match, q* passes and gets a nonsquare |
| §7 mismatch | by hand | ✓ (details in §3 below) |
| §7 decoder paragraph | by hand | ✓ (1) gives v_q(x_i)≤0, and with the shells the x_i are positive unit fractions |

**Replay environment:** one process, `uv run --offline --no-project python`, `ulimit -v 1000000`, `timeout 45`, scratch
`mktemp -d` (/tmp/tmp.aI4CfUVTPW, not committed). Each run took a few seconds. My first parity check had an inverted
predicate (a bug in my test), which I fixed and reran.

**Not checked:** the internals of TWODIC §§7–8 beyond the structural comparison (spectral-projector and Vandermonde
descent, and the Hall/BCH lattice constants); the tangential form of tame specialization; the polynomial-degree and
2-adic bookkeeping of §4's local interpolation in detail; the proof of TRANSFER §9; and GLN.

## 2. Quantifier audit (no hidden swap found)

* **Lemma thresholds.** For every m there is N(m) (with W′ fixed) such that for every admissible seed and every α with
  v₂(α−r)≥N, there exist J and the section. Every seed-dependent loss is avoided explicitly: δ/2 at the moving q, the
  fact at 3 for every r, and the compact 2-adic locus. J is chosen **after** the seed. This order is exactly what §6
  needs, because the dyadic congruence is fixed before the factorization of 1−ε3^r is known. ✓
* **The points depend on (h,W).** This is stated. The Baire remark gives common x_i, but s* still depends on h. Say so
  (fix 7).
* **The s_m are not compatible across m, and no global section is claimed.** This is stated ("We do not give a single
  pair…"). ✓
* **Inertia triviality outside S** is eventual for each fixed q, not uniform, and new sensors escape to ∞ through M_m.
  This is stated. ✓
* **§7 concerns this sequence, not all sequences.** It is stated in §7 but not in §0 (fix 2).

## 3. The Frobenius mismatch (§7): verified

ord_{q*}(3)=d is odd, so q* passes (6) once d|r. The unit part at q* can be set freely through the step-3 residue. s* is
unramified at q* because q*>d>S. s_m restricts to its seed at q*, which lies in D_m. Its local B-class is exactly
κ_{q*}(1−3^r), with even valuation c+j≡0 mod 2^m. So mod squares, B_m−B(s*) at q* is the nontrivial unramified quadratic
character at every m.

A continuous limit would have valuations β_q and the real sign. Since H¹(ℚ,ℤ₂(1)) = lim ℚ^×/ℚ^{×2^n} with finite
support at each level, the limit is the class of B(s*). The mod-2 values on finitely many local generators then give a
contradiction. Coboundaries and base-path changes vanish mod 2 because ℤ/2(1) has trivial action, so the robustness
claim holds. ✓

**Critique of substance.** The obstruction is **manufactured** by a free choice of the unit residue at q*. The unmodified
ε=+ sequence is not shown to fail (or to pass) the test. Moving primes above M_m with arbitrary valuations probably
already prevent pointwise convergence, which the note does not address. So the barrier content is exactly the following:
pointwise valuation limits, local approximation at all of S, and eventual inertia triviality at each fixed q outside S
**do not imply** global convergence. That is a correct, modest METHOD-CX-type statement, and the §0 headline wording
("This still fails a global compactness test") overstates it.

## 4. Required fixes (by location)

1. **§0 Label / Inputs.** "PROVED rel. the classical inputs below" is wrong as written, because §3 rests on **internal**
   TWODIC §§2,7–8. Write "PROVED rel. classical inputs and TWODIC §§7–8 (internal cross-lab review E,F,G at
   `3fbfd4026`; pinned `5465c335e`; later §8 loss accounting `c88f26611` not separately audited)". Also note that
   `5465c335e` and `02c771f4e` are not ancestors of `14346c6dc`: the relative links to TWODIC, TRANSFER and LIFT resolve
   only in the integration tree.
2. **§0 Result and §1 last bullet.** State that the noncompactness concerns the ε=+ sequence **modified by §7's free
   choice at q***. It is not a property of the construction per se. Recast the barrier as "these approximation properties
   do not imply convergence".
3. **§0 Result wording.** "a finite-support limit of all valuations" should read "of all valuations of B (A is fixed)".
   Note that (1) is automatic once A is fixed on 2,3,∞ and B is locally 0 at 3.
4. **§4 Lemma.** "r sufficiently large in ordinary size in terms of m" has no visible use. Say where it is needed, or
   drop it.
5. **§4, last paragraph (sensors).** Give the one-line reason that the first class is zero at a. A\|_a = κ_a(ε3^r) +
   δκ_a(3), where ε3^r is a square by (4) and δ is even. Write this instead of "first valuation zero", because §2's
   criterion needs equality of the **class**, not only of the valuation.
6. **§3 item 2.** State that the nodes include n=0 (f₀ itself) and give the loss v₂(N)·M(M+1)/2. Add the pointer for
   the real place (ordinary versus Tate cochains in degree two, TWODIC §8).
7. **§5 Baire remark.** Add that common x_i over all (h,W) still come with h-dependent s*.
8. **§6 step 2.** Say explicitly that the order test also uses the fixed valuations v_b(r)=v_b(r₀) for b≤L from step 1,
   and that r is odd.
9. **F1 screen.** §1 fixes p prime and k=4,8. The remark about odd squares and composites such as 4545 should state the
   property actually used (v₂(w)≥0, so w−x₃ is integral), or be scoped as a remark.

None of these changes the result. With fixes 1–2 the label and triage stand.
