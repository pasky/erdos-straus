# Hostile cross-lab review: z133 THAW (Opus) — `notes/z133/THAW.md` at `14346c6dc`

Reviewer: Claude Opus (side agent z133-rthaw). Author lab: Astra/GPT. Read via `git show 14346c6dc:notes/z133/THAW.md`.
The range `64dabdfcc..14346c6dc` adds **only the note** for THAW: there are no THAW scripts or data. I read TRANSFER §9 at
`02c771f4e` and TWODIC §§6–9 at `5465c335e`, as the note pins them.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions. All required fixes concern form,
scope or exposition. **No proof of ES is claimed or implied.** The note itself states that a conclusion via TRANSFER §9 is
conditional on GLN and in any case not reached. The triage BARRIER-SCOPED is correct. STATUS delta: none (agree).

## 1. Coverage

**Checked by hand, line by line**
- §1/§5: the dyadic geometry and the sum. If α is odd, then `3^α∈3+8ℤ₂`, which gives `v₂(1/(1+3^α))=−2` and `v₂(3^{−α})=0`.
  `α↦3^α` is a homeomorphism from the odd elements of ℤ₂ onto `3+8ℤ₂`, and `x₂=w−x₃−x₁` maps the shell bijectively onto
  itself. Dense-openness of the union of balls (the centres r are dense by CRT with `3|r` and `l∤r`), avoidance of
  countably many rational points, and Baire over the countably many pairs `(h,W)` in `ℤ₂` and the shell all hold.
  Shrinking the balls so that `α≡r₀ mod 2^{v₂(q−1)}` is a finite condition.
- (1) against TRANSFER §9: the permutations are correct. For `x=1/T`, `K(x)=−A` and `K(1−x)−K(x)=B+κ(−1)`. For
  `x=1/(1−T)`, `K(x)=−B` and `K(1−x)−K(x)=A+κ(−1)`. So TRANSFER's condition "`v_qA_x=0` or `v_q(B_x−A_x)=0`" becomes
  exactly "`v_qA=0` or `v_qB=0`". The real signs agree. The screen in §7 then follows: (1) forbids `v_q(T)<0` for
  `x=1/T`, and it forbids `v_q(1−T)<0` for `x=1/(1−T)`. So `v_q(x)≤0` at every odd q, and positivity gives reciprocals of
  positive integers. The k=4 decoder identities `p/4<X≤3p/4` and `(gY−pX)(gZ−pX)=(pX)²` are correct.
- Hypotheses of TRANSFER §9: finite ramification implies a finite valuation support. So the conditional exclusion of a
  "full finitely ramified lift" at a nonrational point is a correct, and in fact weaker, use of §9. TRANSFER needs
  `v₂(t_i)≤0`, which holds here (−2, −2, 0).
- §2 local facts. I checked:
  - `H¹(G_q,ℤ₂(j))≅ℤ₂/(q^j−1)` for `j≥2` (inflation–restriction; inertia invariants `ker(q^{j−1}−1)=0`);
  - `v₂(q^j−1)` equals 1 for odd j and `2+v₂(j)` for even j, if `q≡3 mod 8`;
  - the degree-one primitive costs one bit;
  - the corollary "close to the unit tangent at 1 ⇒ twisted tangent at 1", given zero first valuation (the unit part of A
    at a sensor is the ℤ/2 square class, and it is zero by (4) because δ is even);
  - the twist of a tangential section by a completed cusp-inertia cocycle is a section.

  I did **not** check the SGA 1 XIII Cor. 2.12 citation or the details of the tame-specialization argument. I accept it
  as standard.
- §3 sensors.
  - For `a≡3 mod 8`, `−1` is a nonsquare and `(a−1)/2` is odd. So "`ε3^r` square, r odd" gives `ord_a(3)` odd (ε=+1) or
    twice an odd number (ε=−1). Replayed for all primes `a≡3 mod 8` with `a<5000`.
  - The displacement against the unit tangent at 1, restricted to the kernel N of `G_ℚ→G_{2,∞}`, is a homomorphism.
    Ihara-type unramifiedness of the tangential action outside 2 holds, and `χ|_N=1`.
  - The inertia images `(r,0)` and `(0,1)` with r odd give surjectivity onto P by Frattini. So every `λ≡3 mod 8` occurs
    with a path-fixing element.
  - The compatibility argument for (5): odd inertia lies in the translations C, and complex conjugation acts by −1 on
    `C^ab`. So inertia has exponent ≤2 in any abelian quotient, and the intersection with `ℚ(ζ_{9∏b})` is
    multiquadratic. Every square class mod `b≥5` and mod 9 has a non-1 element. This is correct.
  - The consequence of (5): `n_a` has no prime factor `≤L` except a single 3.
- §3 relative annihilator (as an adaptation of TWODIC §8).
  - `P_λ(f)(f−1)=0` on the filtered `Dlat`.
  - Passing from Frobenii to the open allowed set uses finite image and continuity.
  - The replacement interpolation: `d^n f₀` is allowed when `N | n`, where N is the exponent of the path-permutation
    image (bounded by `|C|`, hence by m) times the cyclotomic order. The degree is ≤`(m−1)²+m≤m²`. A Vandermonde at nodes
    `jN` has 2-adic determinant bounded by `v₂(N)` and m. The argument for torsion coefficients via `(m²)!·binom` is valid.
  - Step 3 matches TWODIC §8.1–8.2 exactly, including the weight-zero normalisation `c(h₀)∈D₀` and then `P₃(h₀)`. This
    was my first suspected gap, and it is handled there.
  - Orbit input: inertia at 3 and at l acts through inner automorphisms, with leading terms `r·ad e₀` and `ad e₁`. The
    iterates of `ad e₀` and `ad e₁` applied to `e₁` span the ideal `(e₁)`. r is odd, so it is a unit. The index is bounded.
  - The independence of the bound from the seed holds for higher stages.
- §4. I checked:
  - the local targets: at q dividing `1−T₀`, `3^r≡ε` gives `2κ_q(3)=0`, so `δκ_q(3)` is an exact coboundary with a
    primitive in `(δ/2)ℤ₂(1)`. There is no loss in `v₂(q−1)`, which is the key uniformity;
  - the 2- and 3-adic targets;
  - the order-1 global defect: the prescribed term `tδκ(3)e₀` is a cocycle only modulo Tlat. Its defect
    `δκ(3)(h)(g(e₀)−χ(g)e₀)` lies in `Tlat_{≥2}`, with zero weight-one part. The note's phrase "at n=1 the prescribed term
    is a cocycle" is correct only in the abelianization, which is what it uses;
  - the handling of weight one: the weight-one local mismatch at 2 is a class `(0,ζ)` in the kernel of localization at J.
    So the *kernel* annihilator of TWODIC §8 applies. Dually: characters of `G_D` split at all allowed sensors are
    bounded (`2N`) by the same interpolation;
  - the B-change. It is a completed S-unit, locally trivial on `D∖{2}`, and so supported on `J∪{−1}`. Hence (1) holds at
    sensors (`v_aA=0`), at 3 (`v_3B=0`: principal units at 3 are 2-divisible) and on D (where it is the seed);
  - the real place;
  - the convergence bookkeeping (`K>2M` margin);
  - the extension to a full local section at unramified places (procyclic lift).
- §6.
  - Order test and (6): for ε=+1, `q|3^r−1 ⇔ ord|r`. For ε=−1, `3^r≡−1 ⇔ ord=2n` with `n|r` for odd r. The LTE formula
    `v_q=c_q+v_q(r)` holds, and so does the "smaller primes only" ordering (`n_q|q−1`). The test was replayed exhaustively
    for `q<400` at r=165, 1155 (ε=+1) and 165, 27885 (ε=−1): **0 mismatches**.
  - The unit-residue claim: `(1−ε3^r)/q^{c+j}≡const·(r/q^j) mod q`. Proved by binomial expansion, and replayed at q=1871,
    n=17, `j∈{0,1}`, six odd cofactors: one constant (1773).
  - Step 1: local convergence of `ε3^r` at `q≤L` needs `r≡r₀` modulo `(q−1)q^N`. The odd part is implied, and the 2-part
    comes from the shrinking of the balls in §5. This is correct.
  - Convergence at sensors (via the cusp comparison), at D (interior points), at 2 and 3 (exact), at ∞ (same real
    component: `(−∞,0)` for ε=−1 and `(1,∞)` for ε=+1).
  - The bookkeeping of valuation limits: s* has `v_aB=β_a=v_a(y*)` at J and the seed valuations on D. The valuations of
    `s_m` at J are `c_a+v_a(r)→β_a`, because the new `y_m` is supported beyond `M_m`.
- §7. I checked:
  - the choice of `q*`: `v₂(3^d−1)=1`, `ord_{q*}(3)=d`, `q*>d`. Replayed with `d=17`: `3^17−1=2·1871·34511`, both of order 17;
  - that `q*` passes (6) given `d|r`;
  - the prescription of the nonsquare at `q*`, and the local triviality of `y_m` at `q*∈D_m`;
  - the noncompactness argument itself. Inertia values determine the limiting ℤ₂ valuations, since coboundaries vanish on
    odd inertia. `H¹(G_ℚ,ℤ₂(1))=lim ℚ^×/2^n` is determined by sign and valuations, so `B_∞~B(s*)`. Mod 2, coboundaries
    `(χ(g)−1)z` vanish, so the values at Frobenius and at tame inertia at `q*` give a contradiction.

  This is correct and unconditional, and it is robust to changes of base path.
- The F2 control was replayed by direct search: `8/131` and `8/241` have **no** representation `1/a+1/b+1/c`, while
  8/137 has six.
- The seed arithmetic was replayed: `28=4·7` and `26=2·13`, and `v_7(1+3^r)=1` and `v_13(3^r−1)=1` for r=3, 9, 15, 33.

Scratch: `mktemp -d`, `uv --no-project --with sympy`, `ulimit -v ≤2 GB`, each run under 45 s, one process.

**Not checked independently**
- The full nonabelian relative-cone machinery of TWODIC §§2, 8–9: the Poitou–Tate dual description, the local exponents of
  §2, the BCH lattice constants. I relied on it as pinned. It carries 8 Opus A-W-F reviews in the tree.
- The Artinian choice of J beyond plausibility.
- The §2 cusp comparison at 2. The note never uses it in the main line: at 2 only the interior comparison is used.

## 2. Substantive observations (debate)

1. **The construction sees w only as a 2-adic integer (sharper falsifier).** §5 uses only `w−x₃∈ℤ₂`. p never enters D, J
   or the sensors. The construction therefore runs verbatim for **any** `w∈ℤ₂`, including `w=0` or `w=−1`. Positive unit
   fractions cannot sum to those, so any decoder at such w is false. This control is stronger and more transparent than
   8/131 and 8/241. Under TRANSFER §9 all such points are excluded anyway, because they are nonrational. This is
   consistent and confirms the BARRIER-SCOPED reading.
2. **The content of §7 is modest, and the note's wording should say so.** The obstruction is a single prime outside S
   where the stage sections' unit class is deliberately wrong. Valuation convergence at each fixed prime cannot control a
   Frobenius at a prime beyond S. The real content is that **all** of S can be glued simultaneously while this happens.
   The note's comparison with TRANSFER §5 ("fixed prime" against "all extra primes at once") is accurate.
3. **Stage support is not finite modulo 2^m.** Primes above `M_m` dividing `1−ε3^r` keep uncontrolled (typically odd)
   valuations at every stage. "A finite-support limit" is only a pointwise statement. The note says "pointwise" in the
   Triage line and in §7, but §0's "a finite-support limit of *all* valuations" invites a stronger reading. Say "the
   pointwise limit has finite support".
4. Reconciliation with TWODIC §9.3 and §10: THAW does not contradict "cannot hold the seed fixed and increase the depth".
   It varies the seed and fixes the dyadic point and A. With TRANSFER §5/§9: under GLN, no full limit exists at these
   points. §7 exhibits the failure unconditionally for the constructed sequence. This is consistent.

## 3. Required fixes (by location)

1. **§0 Label.** "PROVED rel. the classical inputs below" hides an internal dependency. Change it to "PROVED rel. the
   classical inputs below **and the internal TWODIC §§2, 7–8 at `5465c335e`**". TRANSFER §9 remains CONDITIONAL on GLN.
2. **§0 Result.** Replace "a finite-support limit of *all* valuations" with "valuations converging prime by prime to a
   finite-support limit; at each stage valuations at primes beyond `M_m` remain uncontrolled" (obs. 3).
3. **§1, last bullet.** "the first characters of the third sequence" is ambiguous. In §§2–4, "first" means the A
   coordinate, which is *constant*. Say "the degree-one (abelian) B-characters of the ε=+1 sequence".
4. **§4 Lemma.** The hypothesis "r sufficiently large in ordinary size in terms of m" is never used in the proof. The good
   reduction at 3 works for every positive r. Either state where it is used or drop it, together with the reference to
   "the ordinary lower bound on r of §4" in §6.
5. **§4 Global recursion.** Clarify that at n=1 the prescribed `e₀`-term is a cocycle **only modulo Tlat**. Its defect
   `δκ(3)(h)(g(e₀)−χ(g)e₀)` lies in `Tlat_{≥2}`. Also state that the weight-one local mismatch at 2 is absorbed by the
   *kernel-of-localization* clause of TWODIC §8.
6. **Pointers.** THAW pins `02c771f4e` (TRANSFER) and `5465c335e` (TWODIC). **Neither is an ancestor of `14346c6dc`.**
   `TRANSFER.md`, `TWODIC.md` and `LIFT.md` are absent from that tree, so the relative links dangle until it is merged with
   a line that contains them. Rebase onto or merge with that line before export, and re-pin.
7. **F-screens (§7).** Add the `w∈ℤ₂` arbitrary, `w=0` or `−1`, control (obs. 1). Restrict the §1 scope "Fix
   `w=k/p`…" accordingly, or note that p is irrelevant.
8. **Review line.** Update it to cite this file.

## 4. Triage

BARRIER-SCOPED. Merge it into TWODIC's FRONTIER §6 line, since the root cause is the same: there is no compactness or
moving-prime control across nilpotence classes. Add one clause: "even with a fixed nonrational dyadic point, a fixed
A-axis, prime-by-prime valuation convergence and local gluing on all of S (THAW)". STATUS: none. WAVES: one line.
