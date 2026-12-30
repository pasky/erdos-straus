# Hostile cross-lab review: TRANSFER §7 at `8d8acef0d` (Opus, reviewer E)

Object: `git show 8d8acef0d:notes/z133/TRANSFER.md`. Delta `4acf2e0af..8d8acef0d` touches only this note: §0 plus a
new §7 (84 lines). No scripts or data in the delta. Glued against `git show be5d0ade6:notes/z133/TWODIC.md` §§1–5.
Author: Astra (GPT). Reviewer: Opus. No changes were made to the work.

**Verdict: ACCEPT-WITH-FIXES.** I find no mathematical error in §7. The theorem is a correct *separation example*.
There is a rational seed at the same p (k=4 with p≡1 mod 8, or 8/131, 8/241) whose class-four point-pushing outer action
passes every local Kummer test (2), the sign tests and exact matching at 2. But no point-pushing section through
geometric class 8,912,967 has the same difference classes and a dyadically conjugate restriction at 2. The fixes are
about form, citation and scope. **No CLAIMED proof of ES. No major flaw.** Triage BARRIER-SCOPED is right. STATUS delta
none is right.

## 1. Line-by-line check of the main deductions

**§7.1 (arithmetic data).** All of the following hold.
* Coprimality and nonsquareness of `p±k`: at k=4, `p≡1 mod 8` gives `5 mod 8`. For k=8: 139, 123=3·41, 249=3·83, 233.
* The private primes of `y±1` are obtained via h mod ℓ². The classes of g are reduced because
  `g≡−(p±k)/p≢0 mod ℓ` and ℓ>p+k.
* g does not divide `y±1`, since `y≡p/k mod g` and g>p+k.
* Solvability of `Q^E≡−p/k mod g`: `(E,g−1)=2`, and `(−p/k | g)=(−1)(−1)(+1)=+1`. Exactly one of the two opposite
  roots has `(Q/g)=+1`, hence `(g/Q)=−1`.

The h_z formulas, zeros and poles, I checked symbolically:

    h₀=(xy+x+y)/(wxy),  h₁=(x+y)/(xy(w−1)),  h_r=x(y+1)/(y(wx−1)),  h_R=x/(y((w−1)x−1)),  h_s=xy/Q^E

The x-values are −y/(y+1), −y, p/k, p/(k−p) and 0. The constant terms of the five Q-polynomials are `y(y+1+g)`,
`y(1+g)`, `p`, `p(1−ph)` and `y`. All are nonzero. "None equals y/g" is exactly this nonvanishing.

The roots are simple (`aQ^E+b`, ab≠0). The valuation matrix on (h₀,h₁,h_r,h_R,h_s) is diag(1,1,−1,−1) plus the row
(−1,−1,1,1,1), so it has full rank. Together with w and 1−w (via p and the odd nonsquare p−k), all seven radicands are
independent mod ⟨−1,2⟩·squares.

**This silently repairs the TWODIC §5.1(ii) gap at `be5d0ade6`.** That gap was flagged in
`REVIEW_TWODIC_OPUSD.md` (ec96f3afc): h₀ and h₁ were treated as the rational constants (p+k)/k and k/(k−p), which are
only their reductions mod Q. The repair is correct. It should be stated, not just implied (fix F1).

**§7.2 (L and ε).**
* `σ_α: U↦U·(γ/(α−1))²` and `σ_β: U↦U·((β−1)/δ)²` are verified by direct algebra, so L/ℚ is normal.
* The non-commutation argument (σ_α against σ_γ on √U) is correct, so U is not a square in M and `Gal(L/ℚ)` is
  nonabelian.
* `Gal(L/M)` has order 2, hence is central and equals the commutator subgroup. The exponent divides 4. The maximal
  abelian subextension is M.
* M meets ℚ(μ_{2^∞}) trivially because no product of the radicands lies in {−1,2,−2}·squares.
* Hence Chebotarev gives a≡3 mod 8 with Frob_a=ε. (13) holds for all four sign choices because the conjugates of U
  differ by squares of a-units, after the collisions are excluded.

**§7.3 (interpolation with ε-sensors).**
* `f_{4j}|_L=f₀|_L=ε`, because d₀ has order dividing 4 on L and χ(d₀)=1.
* `(d₀−1)²=0` on D. `c(f_j)` has degree ≤2 and `P_j` has degree ≤3 in binomial j.
* `(f−λ⁻¹)(f−1)=0` on D, so `P_{0,4,8,12}=0`.
* The Lagrange weights at 1 are 77/128, 77/128, −33/128 and 7/128. All have v₂=−7, so **128** is exactly the needed
  multiplier (replayed).
* `8c` reduces to a D₀-valued homomorphism at Q (`v₂(Q²−1)=3`), and `v₂(1−Q⁻¹)=1`. This gives 8·128·2=2048. Then
  2κ(Q)·2048·16=2¹⁶κ(Q), so E=65536 (replayed). The TWODIC §4 lift still needs only `v₂(a²−1)=3`.
* At Q: `xy≡y²/g` and `(−g/Q)=(−1)(−1)=+1`, so `K(S−w)=κ_Q(Q^E)=κ_Q(s−w)`.
* The (2)-tests: at Q, `v_Q K(w−s)=v_Q K(S−w)=E`, so the second disjunct holds. At sensors, `K(w−s)` is a unit, so the
  first disjunct holds.

**§7.4 (rigidity).** I checked this independently, and it is the load-bearing step.
* After a global geometric conjugation the agreement at 2 is literal. The level-1 displacement is then `(g−1)h` with
  `h∈H^{G_{ℚ₂}}=0`, so it is **zero as a cocycle**, not merely a coboundary.
* At level j≥2, `c|_{I_q}` is a homomorphism with `(q^j−q)c(τ)=0` in a torsion-free lattice, so it vanishes on every odd
  inertia group, *whatever the section's ramification*.
* The pair (c, χ) then factors through G_{{2,∞}}(2). Restriction from G_{ℚ₂} is onto by Frattini (−1 and 2 are
  independent in ℚ₂×/□), so c=0.

The induction therefore closes at every finite depth. It needs no unramifiedness hypothesis and no coboundary
bookkeeping.

**§7.5 (finite contradiction).**
* (14): z₀ is supported on Q∪A because localization zero at an odd q forces v_q=0. Since 2|_{ℚ₂}=0,
  `Σ v_q log₂ q=0`. Also `v₂(log₂ u)=2` for u≡3 mod 8, and v₂(E)=16. So some a has `v₂(v_a z₀)≤16`.
* The cover Y²=T₀ is étale over V. Lifting at α is fine: the displacement lies in ker(Π→Π₀), which is contained in H
  because the w-loop has zero T₀-coordinate. Y−1 is a unit on V′₀, so its character equals κ_a(α−1) mod N.
* The maps `t=(Y−β′)/(1−β′)` give V′→ℙ¹∖{0,1,∞}, with t=0,1,∞ at Y=β′, 1, ∞. The second class is κ(U), which is an
  odd unit class by (13).
* §6, finite version, with n=18: the orbits of i↦ai+b mod 2^n (a≡3 mod 8, b odd) all have length divisible by 2^{n−1}.
  I replayed this for a∈{3,11,19,43}, n≤13 and several odd b. So `v_a(A_±)≡0 mod 2¹⁷`, and their sum `v_a z₀` too.
  This contradicts (14). n=18 is the minimal choice, since n=17 would not contradict v₂=16.
* Depth: b=18+17·(2¹⁸+1)=4,456,483 and d=1+2b=8,912,967 (replayed). A group of order 2^m has class ≤m−1, so in fact
  Γ_{1+2b}Π already lies in the kernel. The stated d is conservative by one.
* The filled-in Y−1 test needs 1+2n=37≤d. The test quotients are Galois-stable: H_N is the kernel of a coordinate
  preserved by χ, and H_N′H_N^m is characteristic.

**Sanity on the design (falsifier for over-proof).** Could the same argument wrongly obstruct an honest rational point?
No. For an honest point with nonzero `v_a(t)` one has 1−t≡1, so B would be a square. The ε-sensors make B a nonsquare
by design. The obstruction is the §6 local mechanism, made global by §7.4 rigidity.

**Gluing with later TWODIC.** At 3fbfd4026–5465c335e, TWODIC §6 reaches every fixed class m with `E=2^N`, where N
grows with m. That is consistent with §7, which needs `v₂(E)<n−1` with n≈log₂ of the depth. §7 in effect explains why N
must grow. No contradiction was found, but I read only the later §0 and section headings.

## 2. Independent replay

Scratch directory `/tmp/xrev_transfer.O5cYId` (mktemp). I used one process, `ulimit -v` 2–3 GB, `timeout 45`, and
`uv --with sympy`.

* `chk.py`: the Lagrange weights and the 128 bound, the TWODIC 16P₁ identity, the orbit-length divisibility, and b, d
  and E.
* `inst.py`: a concrete instance with p=17 and k=4.
  * The seed: g=71, h=18, y=306 (307 is prime, 305=5·61), and Q=307357303163153809182140477595873083 (≡3 mod 8,
    (g/Q)=−1, the (11) tests are squares).
  * x is handled modularly. It gives v₂(x+1)=1, v₂(x−1)=2 and (−xy/Q)=+1.
  * The five private primes 1019, 1021, 1031, 1039, 1061 give exactly the valuation rows
    (1,0,0,0,0), (0,1,0,0,0), (0,0,−1,0,0), (0,0,0,−1,0), (−1,−1,1,1,1).
  * Among 60 primes ≡3 mod 8 that split in M, **29** have U nonsquare for all four sign choices (Frob=ε, as expected
    for a central order-2 kernel). In **0** of them do the sign choices disagree, which corroborates that L is normal.
  * The first ε-sensors are 12763, 35923, 39659, …

**Not checked:**
* §§1–6 beyond their use in §7 (reviewed in 7f84f1ae7 and 486399519).
* The GLN dictionary (§2).
* The Poitou–Tate and Artinian details of TWODIC §2 and the nonabelian lift of TWODIC §4 (taken as previously reviewed).
* The étale convention behind the §6 permutation `i↦qi+b`. I checked it by hand at the level of the Kummer torsor
  only, including that the translation is the section's *total* B class.
* Independence in the instance beyond the five ℓ-rows.
* Later TRANSFER commits (32a1ba83c, 02c771f4e).

## 3. Required fixes, by location

* **F1. §7 theorem and §7.1.** The dependency list says TWODIC §§1–4, but §7.3 uses TWODIC §5.2 (interpolation
  framework) and §5.3 (local matching at Q, at the sensors and at unramified places). Cite §§1–5 at `be5d0ade6`. Add
  one sentence: "§7.1 replaces the TWODIC §5.1(ii) independence proof at this pin, which treated reductions of h₀ and
  h₁ as rational identities (REVIEW_TWODIC_OPUSD; repaired in TWODIC 3fbfd4026)."
* **F2. §7.3.** Define the clopen set `C={f∈G_B: χ₂(f)≡3 mod 8, f|_L=ε}` explicitly. Replace "f₀ satisfying (12)" and
  "f_{4j} satisfies (12)" by "∈C". (12) is a condition on primes, not on group elements.
* **F3. §0 "Additional results".** Scope the §7 claim as "no point-pushing section through class 8,912,967 with the
  same six moving difference classes and dyadically conjugate restriction". The current wording ("finite obstruction
  despite … class-four outer action") could be read as an obstruction to outer actions with those data. The §7 body
  disclaims this, but §0 should too. Also say that the ε-sensor condition (12) is chosen deliberately: §7 is a
  separation example, not evidence that the route fails for other sensor or E choices.
* **F4. §7.4.** Promote the rigidity statement to a displayed Lemma with explicit hypotheses: rational labelled
  punctures, a section at depth d with any ramification, equal abelian classes, and geometric conjugacy at 2.
  Conclusion: global conjugacy at depth d, with the displacement literally zero after one conjugation. It is the
  load-bearing reusable fact and is now buried in prose.
* **F5. §7.5, the sentence "This means the displacement is in the index-two subgroup H…".** The stated reason (an
  unchanged T₀ class) gives only a coboundary, which vanishes mod 2 because χ≡1 mod 2. The cleaner reason is that after
  §7.4 the displacement lies in ker(Π→Π₀)⊂H. State one of these exactly.
* **F6. Review line.** Change "none" to point to this file once the fixes are in.
* *Optional:* note that d can be 2b (Γ_{1+2b} already suffices), and that n=18 is forced by v₂(E)=16.

**Triage.** BARRIER-SCOPED, as one FRONTIER §6 line merged with the TWODIC point-pushing line: "local Kummer + signs +
dyadic match + class four ⇏ a point-pushing section at depth ~9·10⁶ (ε-sensors; §7.4 rigidity + §6 cover test)". STATUS
delta none. Label: PROVED relative to the classical inputs and to TWODIC §§1–5 at `be5d0ade6`, with §7.1's repair, once
F1–F2 are applied.
