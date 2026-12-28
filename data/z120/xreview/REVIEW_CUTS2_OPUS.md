> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Supplement to the review of CUTS: §§7 and 17 (bounded computation trees), the §5 interface, and the §14.2 atom citation

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, read-only as before. I ran no new computations.

**What I did:**
- Re-derived every case of the §5 polynomial argument that §7 depends on.
- Re-derived the §17 polynomial classification in full.
- Checked the realization steps of §7.1–7.4 and the §17 "Realization" paragraph for logical gaps.
- Compared the §14.2 citation against `notes/z79/LOWER_TAIL.md` §§7, 9–10 and `paper/es-threequarter-note.tex`, "Blocks and atoms".

## Verdicts

| Item | Verdict |
|---|---|
| §5 polynomial obstruction (the interface for §§6–7) | **ACCEPT**: every branch re-derived |
| §7 bounded-tree theorem | **ACCEPT-WITH-FIXES**: no gap found; four steps need to be stated explicitly |
| §17 isolation theorem | **ACCEPT-WITH-FIXES**: classification correct; one hypothesis must be named |
| §14.2 atom-family citation | **ACCEPT-WITH-FIXES**: the content is right, but the citation should point to the proofs, not the theorem statements |

I found nothing fatal.

## 1. §5, re-derived branch by branch

The setup checks out:
- **P-stripping and shape:** the stripping and the abd/acd/bcd shape are correct.
- **Degree bounds:** deg(acd) ≤ 2 holds in Type I (ce = a+b, and deg e = deg(abd) − 2). In Type II it holds via c(4abd − P) = a+b, and the case deg(abd) ≥ 3 leads to a degree contradiction.
- **Unit identities:** 4abd = 1 + Pe in I, and f(4bcd − 1) = 1 + 4Pc²d in II.
- **Units modulo P:** R/(P) = ℚ[X, X⁻¹], so a unit is λX^j. A representative of degree ≤ 2 forces |j| ≤ 2. Even j is excluded because the value would be a quadratic residue. That leaves (4): d (or f) = λX + κP.

Type I cases:

| Case | What I verified |
|---|---|
| a, c constant | f must be FX, then c = 11a and b = 12aY/F. This needs F \| 12, F odd, and 11 \| 12Y + F, which fails for Y ≡ 2 or 6 (mod 11). |
| a constant, c linear | c = 3Y/(aλ) + C. C = 0 gives acd = 3XY = x, which is excluded. C ≠ 0 forces e = 1/11, which is impossible. |
| c constant, a linear | a = μX fails because f depends on Y. a = μY: f = βXY + 11 cannot divide 4μ²λ(XY)Y + 1 when β ≠ 0, and β = 0 gives acd = 3XY. |

Type II cases:

| Case | What I verified |
|---|---|
| κ ∉ {0, 1/11} | f + 1 is irreducible (it is linear in Y with coprime coefficients), which forces f \| P + z. That is impossible. |
| κ = 1/11 | a/c ∈ {QX, Q/g} with Q = 11λ. Q/g gives b = 12αY/Q, so abd = 3XY, which is excluded. QX gives b/c = 11, Q an integer dividing 12 and ≡ 0 (mod 4), and then 11 ∤ Q + 12Y. |
| κ = 0 | a/c = 11H^s. At s = 1: 11 \| 12Y is impossible. At s = 0: 4abd = 12YH/F. At s = −1: 4abd = P + 12Y/F. For s = 0, −1 we get F \| 12, and 11 \| H through FP + 12Y ≡ 12YH (mod 11). Then FX ≡ −1 (mod 11) fails for F ∈ {1, 3} and X ∈ {2, 6}. |

Both orientations of the residue pair are covered.

**Remaining reliance:**
- The nonresidue facts for d (in I) and f (in II) come from `NEAR_SQUARE.md` Lemmas 1.1 and 1.3. They are applied correctly to the intrinsic quantities, namely the square class of the product of the three stripped denominators, and 4·(stripped denominator) − 1.
- These are inherited from earlier work and have been reviewed before.

## 2. §7, the bounded-tree theorem

**The mechanism checks out:**
- **Floors.** The change of variables (5) works. Taking G_j divisible by the coefficient denominators makes every term involving w_j polynomial. The leftover coefficients are handled one variable at a time, and the order z first, then w, makes each error small. For example, ⌊Y/X⌋ becomes (G₂/X)·w₂ + ⌊z₂/X⌋.
- **gcd steps.** Coprime integer pairs over ℚ are made to have fixed gcd as follows:
  - At primes of S, the gcd valuations are pinned by local open sets.
  - At primes outside W, the gcd is forced to valuation zero using a Bézout element H ∈ (A, B) taken from the earlier variables, together with a recursive coprime pair of coefficient combinations. This means only boundedly many classes have to be avoided, and only at primes dividing the evaluated H.
- **Independence of the extra variables (§7.3).** The formal limit in one extra variable gives Σ_{deg>0} 1/y_i ≡ 0 identically, which contradicts positivity of the output denominators.
- **Precision.** Choosing v_ℓ(U) = 1 + v_ℓ(WC) is exactly what makes u_n = (p − D)/C keep the W-precision classes. That in turn keeps the gcd valuations and the residues needed by §5 the same for every copy, which makes the CRT across copies consistent.
- **Disjointness.** Making the outside primes of E = X·C·∏H disjoint across copies is what makes the joint progression reduced.
- **Pinning on XY = 1.** Doing this at every prime that might later be needed is what lets L be chosen after the tree is fixed. It ensures p ≡ 1 (mod L) without any circular dependence.

**Required fixes. These make implicit steps explicit; none is a gap.**
1. **§7.1, floors.** State that the floor equals the polynomial part plus ⌊frac + ε⌋. The branch is determined by:
   - the residue classes of the variables modulo the fixed numerical denominator, and
   - the eventual sign of ε, which matters when the fractional part is 0.

   All such branches are carried. They are not selected by a realization argument.
2. **§7 opening, tests.** State that every branch of the tree is carried through the analysis simultaneously. That is why the tests may be arbitrary, including tests that are not eventually constant, such as divisibility tests. Without this sentence, "tests" looks as if it needs a stabilization argument that is never given.
3. **§7.2, gcd output.** The cleared denominator is a *polynomial value*. So the output is ±Γ·g₀/D, a rational function whose sign is eventually constant. Say this, since the next floor step needs a rational description.
4. **§7.4, the prime X.** Record that C = 12X·C′ ≡ 0 (mod X), so P ≡ −11 (mod X) whatever u_n is. This is why u_n mod X stays free for the (X, N) exclusions at the prime X ∈ T₀.

## 3. §17, the isolation theorem

**The classification is correct:**
- **Units modulo P.** FG = 1 + YP, the quotient is ℚ[X, Y, 1/F], and its units are λF^j.
- **Degree.** The leading-form argument correctly gives |j| ≤ 1 for a representative of degree ≤ 3. Then f = λF + κP, up to X ↔ Z.
- **Properties of such f:**
  - No such f divides P + z.
  - f + 1 is irreducible unless f = F (linear in Z when κ ≠ 0, linear in Y when κ = 0).
- **Type I.** a is constant, d = λF, and c = Z/(4aλ) + C₀. C₀ ≠ 0 fails; C₀ = 0 forces 4a²λ = 1 and b = aG. Then P·abd = PFG/4, which is non-integral in both versions (FG is odd, or half an odd integer).
- **Type II.** f = F, 4acd = XY, and c ≡ aY (mod F). The exponent bookkeeping on the hyperbola XY = 1 leaves only two options, and they give exactly the two lists in (16).
- **Integrality of the two lists:**
  - At A = 2, only the (★) list is integral.
  - At A = 16, only the supplied II triple (2, vw − 2, v, u) is integral.
  - Also 8r − P = w divides V + 2.
- **Converse.** Degree three, f = X′Y′ − 1 is a unit modulo P, and (15) forces f = F, X′ = X, Y′ = Y, with Y = v/2 half an odd integer.
- **Realization.** The pinning P = 1 is irreducible, since F and 1 + Au are coprime. The u ≡ 0 chart is nonempty at every odd prime. In the Schur step only P has to be a unit, which is consistent with u and v not being required prime. The shared base residue 1 and the final prime q ≡ 7 (8) are compatible.

**Required fixes:**
1. **Converse.** Lemma 7(ii) of `Z60_LOPEZ.md` gives that f is a nonresidue only when f ≡ 7 (mod 8). That condition is part of the U₇ predicate in §16, but §17's converse should name it as a hypothesis. For a general word p = X′Y′Z′ − X′ − Z′ with f ≢ 7 (mod 8) the residue argument fails, so the converse applies only to U₇ words.
2. **Radius corollary.** The step "min(a, b) > H, so no fan payment of radius ≤ H" uses two things, and both should be cited:
   - the converse of the §14.1 radius theorem, and
   - uniqueness of the coprime-normalized II representation, which needs gcd(2u, w) = 1 (true because of the prime equation).

## 4. The §14.2 atom citation

**The content is right:**
- **Theorem J, s = 3** (LOWER_TAIL §7, "Proof and inputs"):
  - It uses K = ⌊Y^{1/480}⌋ and t = η·L^{1/4}.
  - The atoms are the paper's, with H = K^{10} < u ≤ z_j = x_j^{1/6} ≤ Y^{1/6}, the target −u/v mod kℓ, and II2 data (a, c, d) = (u, v, (kℓ+1)/(4uv)).
  - The lower tail is on Z, the number of hit primes ℓ, with E·F ≪ exp(−c₁t³). Each hit gives a distinct ordered solution.
  - In CUTS notation the tuple is (a, b, c, D) = (u, s, v, w), so j = a = u is a legal choice. CUTS correctly uses j = a without requiring a ≤ b.
- **Theorem L.** Its proof uses the Z_I atoms of Theorem K: a = u ≤ Y^{1/50}, b = kℓ, e ∈ (Y^{1/10}, Y^{1/8}], with a lower tail on Z_I ≤ a·t³. This gives j = c ∈ (Y^{3/8}, 2Y^{23/25}].
- **Scope.** Both results allow restricting to p ≡ 1 (4) on (N, 2N].

**Required fixes (citation only):**
1. Cite "the proof of Theorem J (s = 3): the lower tail of the hit-prime count Z over the paper's atoms", and "the proof of Theorem L: the lower tail of Z_I". The *statements* of J and L only bound f_II and f_I, so they do not justify the range of j.
2. Note that the paper's X is z79's Y.
3. Optionally, tighten the upper bound on j for the Type I atoms from 2Y^{26/25} to 2Y^{23/25}.

## Still not checked

- §6's Hilbert, Chebotarev and Schur exclusions as standalone steps. Their re-use in §7.3 I did read.
- Whether §7.1's ordered-largeness quantifiers stay consistent through arbitrarily many nested floor rounds. I checked two rounds in detail; deeper nesting I accept on the repetition argument.
