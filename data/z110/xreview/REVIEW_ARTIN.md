# z110 cross-model hostile review: ARTIN

Reviewer: Claude (Opus), independent of the Astra author; single audit requested by the director, 15 Dec 2026 UTC.
Reviewed author pin: `a08e25f50d255958fbdebdac3bf8185ee3357f20` (`notes/z110/ARTIN.md`, the only path in the diff
from base `8167c131b`; ancestry verified; `git diff --check` clean).
Dependencies read at their pins: `notes/z110/UNITS.md` §1 @ `d52e8c9c3`, `notes/z110/BRAUER.md` §§1–5 @ `03abc1e43`,
`notes/z110/QUAD.md` §10 @ `fb32767b7` (local convention and pole filling only), `notes/z83/IE1_DECIDER.md` §10,
Smith 1993 archived text `data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md` (Question 5.4). I did not re-audit the
dependency notes themselves beyond checking that the cited statements say what ARTIN uses. No other reviewers' files or
suspended work were consulted.

Coverage: proof-only note, no scripts or data. Verification is an independent line-by-line reconstruction of every step
(no computational replay; none is needed or offered by the note).

## Verdict

**ACCEPT (PROVED rel. the stated inputs), with minor non-blocking fixes F1–F5 below.** No ES consequence, no overclaim of
ES/IE₁ decision. Scope and label in §0 are correct. Triage BARRIER-BROAD (logic) is acceptable by analogy with
UNITS/BRAUER; the most exportable concrete item is the fixed-n U-provable implication of §4 (see C6).

## Checks performed

**C1. §1 (ideal `I_F`, norms, ray class `C_F(h)`).** Verified: `B/PB = O⊗k` is étale since `disc O` is a nonzero
ordinary integer and char k = 0, so `I_F = PB + (idempotent lift)` is finitely generated, invertible (Prüfer), prime to
ordinary integers, and its determinant ideal is PR. `N_{F'/F} I_{F'} = I_F` holds because `B → B' → B'/I_{F'} = k` is
the map `B → k` of the restricted embedding (residue degree one). Existence of `a` uses `Cl(O) ≅ Pic(B)` (UNITS (2)).
Independence: `a'/a = tO` by injectivity; `t` is a unit at all `v | h` since `a, a'` prime to h; `u = β'/(βt) ∈ B^×`
decomposes as `ε w^k` with ε ordinary and `k` an even multiple of `exp (O/h)^×` (UNITS (2)), so `w^k ≡ 1 mod h` and is
totally positive; hence `b'/(btε)` lies in the ray `≡1 mod^× h`, totally positive. Norm compatibility: determinant
base change mod h and the sign product over real/complex places checked. Correct.

**C2. §2 (simultaneous δ).** `D = Gal(Ω/Ω∩k)` (restriction surjects since Ω/ℚ is Galois); `F_L = L∩k`. Any `T/F`
abelian with `F ⊂ k`, `T ⊂ L` forces `F ⊂ F_L`, and `Art_{TF_L/F_L}(C_{F_L})|_T = Art_{T/F}(N C_{F_L}) = Art_{T/F}(C_F)`
by Artin functoriality and §1. The sets of admissible δ are closed, nonempty and directed; compactness gives δ. The
cyclotomic statement (`F=ℚ`, `I_ℚ = PR`, `β = P`, `b ≡ P mod h`, `b>0`) is correct with arithmetic Frobenius. The
uniqueness claim is correctly limited to `D^ab`. Note the content of §2 is exactly the norm-compatibility of §1; the
lifting step itself is tautological — the note does not claim otherwise.

**C3. §3 support of `[C]`, `C = Cor_{E/K}(s,β)`.** Every maximal M of R is `PR`, some `ℓR` (`R/ℓR = 𝔽_ℓ`), or meets ℤ in 0.
`N_{E/K}(β) = ±P·N(a)` (determinants; units of R are ±1). Off `{PR} ∪ {ℓR : ℓ | h N(a)}`, `B_M` is finite étale
(`disc F | h`), 2, s, β are units (`N(s) | h`), so the class is Azumaya over `R_M` via finite étale corestriction.
At each exceptional ℓ and at P the same holds over `W = R_(p)[1/p]` (all other ordinary integers are already units in
`R_(p)`). Correct.

**C4. §3 at P (complete DVR comparison) — attacked in detail.** With QUAD §10's convention, `D̂` has residue field
`D/PD = k`, uniformizer P. `B⊗D̂ = ∏ Ô_w` unramified; `I_F D̂` is the maximal ideal of the distinguished degree-one
factor `w0` (quotient `k⊗_R D̂ = k`) and the unit ideal elsewhere (other degree-one factors included), `a` is a unit at
P; so `v_{w0}(β)=1`, `v_w(β)=0` otherwise. Residue of the specialization of C is `s̄` (unit-unit terms at `w≠w0` are
unramified and their corestrictions are unramified); `s̄` is a nonsquare in k because `√s ∈ L∖(L∩k)`. With two
squareclasses and J multiplicative and residue-only (BRAUER §4), `t̄` is the nonsquare class, so
`spec C − spec (t,P)` is unramified 2-torsion, i.e. lies in `Br(Ô)[2] ≅ Br(k)[2]`. Merkurjev writes its residue class
as a sum of quaternion symbols, whose entries lift to units of `R_(P)`; the lift Y is Azumaya over `R_(P)`; then
`C − (t,P) − Y` is Azumaya over W and splits over `H_P`, so pole filling puts it in `E_{PR}`. Hence
`L([C]_P) = L([(t,P)]_{V(P)}) = 1` with the **same** functional L that defines J. Correct.

**C5. §3 ordinary coordinates, real place, reciprocity.** Reference classes `(−1,−1)` (ℓ=2, L-value 1 since `[H]` is
supported at 2R only and has real bit 1) and `(u,ℓ)` (L-value 1 since BRAUER's J recovers the Legendre symbol at
ordinary moduli) are Azumaya over W and have invariant 1/2; `Br(ℚ_ℓ)[2] = ℤ/2` so the difference splits and fills.
Specialization `W → ℚ_ℓ` agrees with the remainder map `R → ℤ_ℓ`; corestriction commutes with this base change and with
local invariants. `v(β_v) = v(a)` for `v | ℓ`, `ℓ ∤ h`, follows from `βB + ℓ^N B = aB + ℓ^N B` (as `I_F + ℓ^N B = B`).
Linearity of L over the finite support plus `L([C]) =` real bit gives (finite ℓ-bits) + (real bit) = 1. At `v | h`,
`β_v/b ∈ 1 + hO_v` is a local norm once the conductor of `F(√s)/F` divides h; real signs of b match β; product formula
over F and unramified Frobenius at `v ∤ h` give the bit `χ(Art((b)a^{-1}))`. With (1), `χ(δ) = −1`; the 2-group
generation follows by Frattini. Correct. Consistency check: for `F = ℚ`, `s` ordinary, the theorem reduces to
`J(s,P) = Kronecker(s, P mod 4|s|)`, which BRAUER's modulus law already gives; for `P ≡ 3 (4)` it reduces to
`δ(i) = −i`. Also noted: under the two-squareclass hypothesis D has at most one quadratic character (if `s1,s2` are
nonsquares in k0 then `s1s2` is a square in k, hence in `k0 = Ω∩k`), so "generates every 2-group quotient" means the
2-quotients are cyclic with δ a generator — consistent with the statement.

**C6. §4 ring class criterion — attacked in detail.** `ℤ[√−n]⊗R = R + fB` (R torsion-free, hence flat). Representation
⇒ `F ⊂ k` (y ≠ 0 since P is not a square; `|y| < P`). Element of norm P lies in one of the two kernels and has the same
determinant, hence generates it; conjugation swaps. Ring class field kernel `P_{F,ℤ}(f)`: if `(b)a^{-1} = (c)`, c ≡
integer unit m mod^× f, then `α = βc/b ∈ B` generates `I_F`, and `α − m ∈ fB` follows from the congruence after
inverting ordinary integers prime to f (`N(b)` is prime to f since b is a unit at all `v | h`), since such integers are
units mod f. Converse with `a=(1)`, `β=α`: the scalar part r of α is a unit mod f because `N(α)=P`. Units of O_F
(F may be `ℚ(i)` or `ℚ(√−3)` for `n = 4m², 3m²`) cause no problem since only existence of some generator c is used.
Parts 2–3: H is Galois over ℚ, so an embedding gives `H ⊂ Ω∩k`; with 2-power `h(O')`, `D_H ⊂ Gal(H/F)` is a 2-group
generated by `δ|_H`; with all residues squares, D has no quadratic character (Kummer argument as in C5), so the image in
`Gal(H/F)` has odd order. **U-provable consequence:** for fixed n, "P prime, `P ∤ 2n`, unital `O_H → R/PR` ⇒
`P = x²+ny²`" is a first-order sentence true at standard P (Cox, Thm 9.4; such P are unramified in H, and a degree-one
point of a Galois field means complete splitting) and at infinite P by part 2; completeness gives `U ⊢`, hence `IE₁ ⊢`
by the inclusion `U ⊆ IE₁` (no conservation needed). Correct.

**C7. Finite shadow.** Chebotarev at the class of `δ|_L` in a common Galois L: congruences from §2, positive roots fixed
by D (roots of ordinary polynomials in k lie in `Ω∩k`), positive representations from `δ|_H = 1`. Negative root tests
with 2-group splitting field M: if `δ|_M` fixed a root then all of `D_M = ⟨δ|_M⟩` would, putting the root in k.
Negative representations: either `F ⊄ k` (then `δ|_F ≠ 1` since `D_H` is a 2-group generated by δ) or `δ|_H ≠ 1`.
Correct; the stated non-uniformity caveats are accurate.

**C8. §0, scope, F1–F4, citation of Smith.** Smith 1993 Question 5.4 is quoted correctly ("What can be said about primes
of the form x²+ny² for n > 4 in IE₁?"). The note's answer is partial and for fixed n; no literature search for later
work is claimed (no priority claim — acceptable). F1–F4 table present and accurate. No ES or general-nonresidue claim.

## Fixes (non-blocking)

* **F1 (citation).** Merkurjev's theorem (`Br(k)[2]` generated by quaternion algebras, char ≠ 2) is used in the P
  bullet of §3 but missing from the Inputs list. Add it, or make the alternative route primary.
* **F2 (alternative route too compressed).** "the other terms are unramified corestrictions" does not by itself give a
  lift over `R_(P)`: `B⊗R_(P)` does not split off the `w0` factor. A working version: by CRT in `B/PB = ∏ k_w`
  choose a unit `β''` of `B⊗R_(P)` congruent mod P to β at the factors `w≠w0` and to 1 at `w0`; then `Cor(s,β'')` is
  Azumaya over `R_(P)` and matches the non-distinguished terms after completion (Hensel), and at `w0`
  `(s,Pu) − (t,P) = (s,u) + (s/t,P)` with `s/t` a square in `Ô` by Hensel. Either expand or delete the sentence.
* **F3 (make h explicit in §3).** State that h is chosen so that the conductor of `F(√s)/F` divides `h·∞`; this is
  exactly what justifies `(s,β_v)_v = (s,b)_v` at `v | h` and the factorization of χ through the ray class group.
  Also say explicitly that L is the same functional whose J gave `J(t,P) = −1`.
* **F4 (§4 wording).** Say "U proves, hence IE₁ proves (U ⊆ IE₁)". The restriction `n > 4` is only Smith's framing;
  note that `n = 4m², 3m²` give `F = ℚ(i), ℚ(√−3)` and are covered. "Answer to Question 5.4" → "partial answer
  (fixed n)".
* **F5 (format).** LANE asks §0 to include limitations and a viable next step or retirement; add one line each (e.g.
  limitation: no uniformity in n or degree; δ need not generate D; next step: whether two squareclasses alone, without
  a detected sign, can be excluded or forced).

## Re-check needed

Only if the author changes mathematical content. Wording fixes F1–F5 do not require a new full review.

## Addendum (final pin `8d5b3730b827cd986230aed9b6bfa4dc877e6d1f`, 15 Dec 2026 22:30 UTC)

I verified the 5-line editorial diff `a08e25f50d255958fbdebdac3bf8185ee3357f20..8d5b3730b827cd986230aed9b6bfa4dc877e6d1f`. It has the
correct ancestry, touches only `notes/z110/ARTIN.md`, and `git diff --check` is clean. F1 is done: Merkurjev's theorem is now in Inputs. F2 is resolved
by deleting the compressed alternative route, so the P-coordinate argument now rests on the Merkurjev lift that I checked in C4.
F3 is done: §3 now requires the ray modulus to be divisible by the conductor of `F(√s)/F` and uses the same functional L as `J(t,P)`. F4 is done:
the §4 heading now says "partial answer … (fixed n)", and "(hence IE₁ proves)" is added. The note does not state that `n=4m²,3m²` are covered,
which is harmless since the proof covers them. F5 (§0 limitations/next-step lines) was not adopted; this is a format point
only. No mathematical content changed, so the checks C1–C8 carry over unchanged. **Final verdict: ACCEPT. The note is PROVED
rel. the stated inputs** (UNITS §1 @`d52e8c9c3`, BRAUER §§1–4 @`03abc1e43`, QUAD §10 @`fb32767b7`, classical CFT, Merkurjev),
with no ES or IE₁ decision and no priority claim.
