# Hostile cross-lab review: z133 TWODIC at `dd7d600b5` (Opus, lane C)

Reviewed: `git show dd7d600b5:notes/z133/TWODIC.md` (104 lines); diff `3417508f6..dd7d600b5` (note only: §0 class three → four, `E` = 512, new §4). The commit adds no scripts or data.
Author lab: GPT/Astra. Reviewer: Claude Opus (other lab). Date: 2026-12-30.

**Verdict: ACCEPT-WITH-FIXES.** The new weight-3 lift (§4) is mathematically correct as far as I checked it line by line. It makes no claim about ES itself and is no CLAIMED proof. The fixes concern form, scope and real/odd-place precision; none changes the result. Triage: **BARRIER-SCOPED / METHOD-CX**, i.e. one line in FRONTIER §6. STATUS delta: none (agree).

## 1. Coverage

| item | how checked | outcome |
|---|---|---|
| §4 (2) line 2: Ш²_U(ℤ₂(j)) = 0 for U ⊇ {2,∞} | by hand | correct (the argument holds for every j, not only odd j) |
| §4 (2) line 1: H¹(G_{2,∞},ℤ₂(j)) ↠ H¹(G_{ℚ₂},ℤ₂(j)), j ≥ 3 odd | by hand, with orders recomputed | correct |
| class-two power formula, 8 \| obstruction, local kill at Q and A | by hand | correct |
| local-to-global lift, exact matching at 2, descent to F/Γ₅F | by hand | correct; the real place and odd places are unclear (F2 below) |
| "Where the argument changes" (weight 4) | by hand (ranks) | heuristically right, but it is an Assessment, not a proof |
| §1 seed arithmetic, E = 32 and 512 | **replayed** (script in §5) for (p,k) = (131,8), (241,8), (409,4), (2521,4), (3361,4), (13,4), (11,8), (17,8), (4545,4), (4545,8) | every assertion passes |
| §2 Lemma (closedness of (1), the kill at Q, C₂ = 4), calibration | spot-checked by hand | correct |
| §3 Kummer-coordinate interpretation paragraph, fibration injectivity | read only; the Andreadakis step `[𝒜(i),𝒜(j)] ⊂ 𝒜(i+j)` checked | no issue found; not audited in depth |
| GLN Lean pins, z132 provenance | not checked | — |
| weight-4 dyadic class, real class of the lift | not computed | open (see F2, F5) |

## 2. Line-by-line check of §4

**(2), second line (injectivity of H²).**
* Continuous H² = lim H²(·, L/2ⁿ), because lim¹ of finite H¹ is zero. Hence Ш²(L) = lim Ш²(L/2ⁿ), which is dual to Ш¹_U((ℚ₂/ℤ₂)(1−j)) (NSW 8.6.8). Ĥ = H in degrees ≥ 1 at ℝ, so the real place causes no trouble.
* A locally trivial class vanishes as a cocycle on every inertia group at an odd v ∈ U, because inertia acts trivially there. It therefore vanishes on their normal closure and inflates from G_{2,∞}.
* That class factors through G_{2,∞}(2): the cocycle has finite image in a cyclic 2-group, with 2-group action, so it lands in a 2-group semidirect product.
* G_{ℚ₂} surjects onto G_{2,∞}(2), because the restriction of H¹(·,𝔽₂) = ⟨−1,2⟩ to ℚ₂ is injective. So local triviality at 2 forces global triviality. ✓
* Remark: the argument never uses that j is odd, so Ш² = 0 for every j. That is harmless, but the note could say so. It matters for weight 4: there the H² obstruction **also** vanishes, and what fails is the matching at 2.

**(2), first line (surjectivity onto the local H¹ at 2).**
* H²(G_{2,∞},𝔽₂) = 𝔽₂ embeds in H²(ℚ₂) ⊕ H²(ℝ) with image the sum-zero line, so it injects into the real factor. ✓
* H²(G_ℝ,ℤ₂(odd)) = M^{c}/N M = 0. Hence H²(G_{2,∞},L)/2 = 0, so H² = 0, and H¹(L)/2 ≅ H¹(𝔽₂) has dimension 2. ✓
* Locally, h¹(𝔽₂) = 3, and H²(ℚ₂,L)[2] has dimension 1. Its dual H⁰((ℚ₂/ℤ₂)(1−j)) has order 2^{min v₂(u^{1−j}−1)} ≥ 8 for 1−j even, e.g. order 8 for j = 3. So H¹(ℚ₂,L)/2 has dimension 2. ✓
* The global classes −1 and 2 stay independent in ℚ₂ˣ/□, so the map is an isomorphism mod 2. Nakayama then gives surjectivity. ✓
* No regulator is needed. This is consistent with the fact that the 2-part of K₄ₖ(ℤ) vanishes (Rognes–Weibel).
* Consequence the note does not state: for every finite U ⊇ {2,∞}, H¹(G_U,ℤ₂(3)) ≅ ℤ₂ ⊕ ℤ/2. The rank is 1 by the Euler characteristic, H² is finite by (2), and the torsion is H⁰ = ℤ/2. The map to H¹(ℚ₂,ℤ₂(3)) ≅ ℤ₂ ⊕ ℤ/2 is therefore an **isomorphism**. So once exact matching at 2 is imposed, there is **no** remaining weight-3 freedom: the class-4 action is rigid given y (see F2 and F5).

**Application.**
* L₃ = Γ₃Π/Γ₄Π is free of rank (6³−6)/3 = 70, and Galois acts on it by χ³. ✓
* T̃ has class ≤ 2, and both a(g) and g·a(h) lie in T̃, which is Galois-stable.
* For a set-lift b = a¹⁶, the defect is d₀¹⁶·[·,·]^{±120}, with d₀ and the commutator in L₃. So d = 8e, and e is a continuous 2-cocycle because L₃ is torsion-free. ✓ Central coefficients make the twisted action on L₃ equal to the original one, so the obstruction class does not depend on the set-lift.
* Locally: Q and a ≡ 3 mod 8 give `|H²(G_v,ℤ₂(3))| = 2^{v₂(v²−1)} = 8`. I checked v₂(v²−1) = 3 for v = 3, 11, 19, 43, 59, 67, 83. At B∖{Q} the class of y is zero, so the local obstruction vanishes. At ℝ, H² = 0. ✓
* Globally, Ш² = 0 gives a lift. On G₂ the lift is an L₃-cocycle. Removing it with a global L₃-cocycle (line 1, inflated) and an L₃-coboundary keeps the result a cocycle because L₃ is central. ✓
* Andreadakis: Π → 𝒜(1) (any lift to Aut is in 𝒜(1), since inner automorphisms act trivially on F^ab), so Γ₄Π ↦ 𝒜(4), which acts trivially on F/Γ₅F. ✓
* The weight-1 Kummer and sign data are unchanged. ✓

## 3. Seed (§1) replay
For each pair listed in §1 and each E ∈ {32, 512}, the script finds g and Q as prescribed and verifies the following:
* x is an integer and kxy = p(g+1)x;
* the ordering 0<r<s<w<1<R<S, and t₃ = Q^E/(xy);
* all 21 pairwise 2-adic valuations lie in [−1,3], and v₂(tᵢ) ≤ 0;
* x is odd, v₂(y) = 1, v₂(x+1) = 1 and v₂(x−1) = 2;
* v_Q(t₃) = E, v_Q(1−t₃) = 0 and Q ∤ xy;
* the gcd identities that make the ordinary denominator test pass at every q ≠ Q.

Example: for (131, 8) and E = 512, g = 239, h = 30, Q = 2003, and x has 5608 bits. Q changes from 691 at E = 32, so "unchanged congruence choices" in §4 means the conditions, not the values (F6).

## 4. Required fixes (by location)

* **F1 (§0 Result/Scope, form; required).** "The proposed pro-2 criterion" and "the proposed `4p^8` cutoff" are not defined in the note, and `git grep` at `dd7d600b5` finds no other occurrence in the repository. State the criterion (its tests, and at which places) and the cutoff, or point to the note that defines them. Without this, "every valuation-zero test … can all be met" is not checkable.
* **F2 (§0 Interface bullet 2 and §4 "The new section still passes…", real/non-arch scope; required).** At class four, local agreement is proved **only at 2**. H¹(G_ℝ,L₃) = (ℤ/2)^{70} ≠ 0. At ∞ and at the odd places of B∖{Q} the class-3 section matched locally, because y has zero class there. The weight-3 part of the lift is now forced (no freedom, see §2) and unknown at ∞ and at those odd places. Add one sentence: "at ∞ only the weight-1 signs are claimed; at class four the real and odd-place local sections are not claimed to be geometric."
* **F3 (§1 "Which correction?" / §0 Scope; required).** At Q the formal valuations v(w−s) = v(S−w) = E together with v(S−s) = 0 violate the ultrametric inequality. So the action is non-geometric at Q in any inertia or "cusp-law" sense, already in weight 1–2. Say explicitly that the construction stresses only valuation-zero tests, signs and dyadic geometricity, and **not** any local geometricity or cusp condition at odd primes such as `ProPLawWithCuspsAtEveryPrime`. The note half-says this ("impossible on actual Q-adic numbers"); the scope line should carry it.
* **F4 (§4, last sentence of "Application"; required, small).** "A metabelian truncation retaining only one such occurrence would not give the result" is wrong as worded. Π'' ⊂ Γ₄Π, so the metabelian quotient sees all of L₃. Rephrase as "the quotient linear in the displaced puncture", or delete.
* **F5 ("Where the argument changes"; required).** Label it Assessment. Give the precise reason: H¹(G_U,ℤ₂(4)) is finite for every U (rank 0; torsion ℤ/16), whereas H¹(ℚ₂,ℤ₂(4)) has rank 1. Ш² still vanishes, so the global lift exists and only the matching at 2 can fail. Add context: this is the integral dyadic shadow of the unipotent Chabauty–Kim dimension count for ℙ¹ minus points (Kim; Dan-Cohen–Wewers; Soulé for H¹(ℚ_p(n))). The note makes no priority claim, but a strong reader needs this context. State the natural falsifier and next test: compute the weight-4 dyadic local class of the (rigid) lift. Until it is computed, "class five fails" is not established.
* **F6 (§4 "Start §1 afresh … unchanged congruence choices"; optional).** Say "same congruence conditions; Q re-chosen for E = 512".
* **F7 (§0 Review; required at export).** Point to this file and to the paired Astra or other-lab review, if any.
* **Optional.** Note in §4 that (2) line 2 holds for all j, and record the isomorphism H¹(G_U,ℤ₂(3)) ≅ H¹(ℚ₂,ℤ₂(3)), which makes the class-4 lift canonical given y.

## 5. Replay script (verbatim; run in a `mktemp -d` scratch dir, < 2 s, < 100 MB)
```
uv run --offline --no-project python seed.py
```
`seed.py` uses Miller–Rabin for g and Q and a Legendre symbol by Euler's criterion. For each (p,k,E) it:
* searches for the smallest h′ with h′(p−k) ≡ 1 (mod 4), g = 2kh′−1 prime and (p/g) = −1;
* asserts g ≡ 3 (mod 4), (k/g) = 1 and gcd(E, g−1) = 2;
* searches for the smallest prime Q ≡ 3 (mod 8) with Q ∤ ph and kQ^E ≡ −p (mod g);
* checks with exact `Fraction` arithmetic every item listed in §3.

It was run at `/tmp/twodic_rev.F0GvnV/seed.py`.
