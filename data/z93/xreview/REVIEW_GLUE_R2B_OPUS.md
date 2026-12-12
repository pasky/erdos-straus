# Hostile cross-lab review of `notes/z93/GLUE.md` R2b (§11 theorem (21) with (22)–(23); §12 lemma (24))

**Reviewer:** Claude Opus. **Date:** 2026-12-12 UTC.

**Assigned range:** exactly `50c1e8a90..341ff503f`. It contains four commits:

| commit | content |
|---|---|
| `c03fb4e38` | dependency and sign wording; records the second reviews |
| `91cfa2e80` | §11 |
| `9e3b301f0` | §12 |
| `341ff503f` | limits paragraph |

I read the note with `git show 341ff503f:notes/z93/GLUE.md` and reviewed no uncommitted state.

## Verdict

* **ACCEPT §11 as PROVED.**
  * Statement: (21) λ(p) ≤ (165/(4π²) + o(1)) log q log₂ q, uniformly at p ≡ 1 (4) as odd prime nonresidues q → ∞.
  * Inputs: §10's inputs, Pólya–Vinogradov, and the complete-sum estimate (22).
  * (22) is the Katz–Deligne bound for products of distinct translates of the Kloosterman sheaf. Its stated hypotheses
    are exactly right, and the note's self-contained monodromy sketch is correct.
* **ACCEPT §12 lemma (24) as PROVED** relative to Weil–Estermann and rational-function Weil. It is correctly scoped as
  not entering (21).
* There are no required fixes. Four optional items are listed in §5.
* The gain is real but small: 165/168 = 55/56 of (18). It is an improvement in the explicit constant of the same order,
  repository comparison only.
* No ES claim, no CLAIMED event, no ALERT.

## 1. Previous fixes

* **Q1 (§10 heading lists ABH and Weil–Estermann):** done. ✓
* **Q2 (q > 2^12.5 for the cross-multiplication):** done. ✓
* **Q3 (STATUS: keep the z86 all-q `≪ log(2q)log₂(3q)` sentence and add (18)/(21) as its explicit q → ∞ constant):**
  still not explicit. The §0 STATUS delta no longer says "Keep z86 arbitrary-q result". Restore that clause
  (optional/O1).
* **The `c03fb4e38` wording is correct.**
  * The inclusion–exclusion step is exact even when (d,X) > 1. My R2 report noted that no division by d is used.
  * "Fixed implied constant along the sequence" is fine.
  * The constraint 1 < β/((1−κ)θ) < √e is needed so that the Mertens range is nonempty and the logarithm is positive.
    It is correct, and −o(1) is the right sign.

## 2. §11: crossing 3/4 for a chosen composite family

### 2.1 Constants

**The coefficient.** With N = q^(1+b) and U = q^b, the coefficient is 6(1+b)/π² + 6b/π² = 6(1+2b)/π².
* At b = 3+δ this is §10's 6(7+2δ)/π².
* At b ↓ 47/16: 6(1 + 47/8)/π² = 6·55/8/π² = 165/(4π²). ✓

**α.** α = b/(1+b) → 47/63. ✓

**Other bounds.**
* The ABH fallback for p ≤ 2NU has the same coefficient.
* A mixed prefix gives 12b/π² < 6(1+2b)/π². ✓
* (19) still holds, since U/ℓ ≥ q^(b−1.3) ≫ U^(1/2).

### 2.2 The product estimate (22): precise hypotheses

**Statement.** For fixed r, **pairwise distinct** t_i mod q, A ≢ 0, and arbitrary h:

    Σ_z e(hz/q) Π_i K(A(z+t_i)) ≪_r √q,   where K(z) = q^(−1/2) S(1,z;q)   (real).

**The monodromy argument checks out.**
1. Let N be the normal closure, in π₁^geom of the open set, of the inertia at −t₁.
2. N acts trivially on the other factors. They are lisse at −t₁ because A(−t₁ + t_i) ≠ 0, and the Artin–Schreier
   twist is lisse there too.
3. V₁^N is π₁^geom-stable.
4. The first pullback stays geometrically irreducible on the smaller open set.
5. Its inertia at −t₁ is the tame unipotent monodromy of Kl₂ at 0, which is nontrivial. Hence V₁^N = 0.
6. So (V₁⊗W)^N = 0, and the same holds for the dual tensor. This gives H_c² = 0, and H_c⁰ = 0 on the affine curve.

Note: a single unipotent Jordan block *does* have a 1-dimensional inertia invariant. It is the normal-closure
argument, not "inertia acts nontrivially", that kills invariants. The note's text does use the normal closure. ✓

**Conductors and the omitted terms.**
* Breaks at ∞ are ≤ max(1/2, 1) = 1, and the rank is 2^r. So Swan conductors and dim H_c¹ are O_r(1) by
  Grothendieck–Ogg–Shafarevich.
* Deligne's weight bound then gives O_r(√q).
* The O(r) omitted points are bounded by Weil (|K| ≤ 2).

**Distinctness is essential.** With t₁ = t₂, K² has a geometric invariant (Kl₂ is self-dual), so Σ K² ≈ q. The note says
this. Reference: Fouvry–Kowalski–Michel, "A study in sums of products" (Phil. Trans. R. Soc. A, 2015). The derivation
above does not depend on theorem numbering.

**Interval completion.** Completion to an interval of length ≤ q, with a linear twist, adds log q. ✓

**Replay (numpy, q ∈ {1009, 2003}; 6 random trials for each r ∈ {1, 2, 4, 8, 16}).**
* For distinct random shifts, random A and random h: max |Σ|/√q ≤ 2.93.
* For a paired shift: Σ K²/q = 0.999 and 1.000, i.e. no cancellation.
* max|K| = 1.98–1.99 (Weil bound 2).

### 2.3 Differencing (23)

**Setup.** u = R₁R₂R₃R₄, pairwise coprime and coprime to q, with R_i ≤ q^γ_i, γ = (.93, .87, .74, .49). The F_i are
arbitrary R_i-periodic functions with |F_i| ≤ 1, and I is an interval of length ≤ q.

**One step.**
* Shifts are R_i·d with 1 ≤ d ≤ H_i = q^(1−γ_i), so R_iH_i ≤ q and the support stays O(q).
* Pulling F_i out by periodicity and applying Cauchy gives
  |S|²/q² ≲ 1/H_i + (average |correlation|)/q.
  No unimodularity is needed.
* The remaining factors are products of a periodic bounded function and its translate, hence again bounded and
  periodic.
* K is real, so no conjugates appear.

**Distinct shifts.**
* The shift set doubles at each step. New shifts R_iδ, with |δ| < H_i < q and q ∤ R_i, collide with an old difference
  for at most O(1) values of δ, i.e. a fraction O(1/H_i) of pairs. These go into the 1/H_i term.
* After four steps there are 16 distinct shifts, and (22) applies with h = 0 after interval completion: q^(−1/2+o(1))
  normalised.

**Backwards recursion.**
* S₀ ≲ q^(−(1−γ₁)/2) + q^(−(1−γ₂)/4) + q^(−(1−γ₃)/8) + q^(−(1−γ₄)/16) + q^(−1/32).
* The exponents are .035, .0325, .0325, .031875 and .03125.
* So the minimum is 1/32. ✓

### 2.4 The sharp moment (16) in the range 47/16 < b < 2.95

**Split point.** k₀ = U·q^(−τ), with 0 < τ < 1/32 − (3−b)/2.

**Small k ≤ k₀.**
* τ(X)·k₀ = U q^(−τ+o(1)).
* J_k ≤ q^(τ/3) costs U q^(−2τ/3).
* The Y-axis term is U·k₀·τ(X)/X.
* Long non-axis lines: J² ≤ 2UX/(T q^1.01) gives J ≪ U q^(−.005). The lines count Σ(U/J′ + J′)q^(o(1)) is then a power
  saving.
* All of these are o(U) with power room. ✓

**Large k > k₀: the l range.** l ≤ L = X/(Td²k₀) ≪ q^(1+τ).

**Completion.** It gives Σ_{h,j} C_l(h)B(j)S(hpl, j; X), with transforms normalised by X⁻¹.
* *Zero mode:* as in §9.1.
* *h = 0:* |S(0,j;X)| ≤ (j,X), costing X^(o(1)) per l. Summing over l ≤ L gives q^(1+τ+o(1)) = o(U).
* *h ≠ 0, q ∤ hl:* by twisted multiplicativity, the q-factor is S(α, β j; q) = √q·K(Aj) with A ≢ 0. The u-factor
  splits by CRT into R_i-periodic pieces, normalised by τ(R_i)√(R_i(hl, R_i)) (Weil–Estermann; (hpl, j, R_i) ≤ (hl, R_i)).
  * |B(j)| ≪ min(U/X, 1/|j|), with U/X ≍ 1/q.
  * Over the u intervals of length q that partition the centred j range, Σ(sup + TV) of B is O(log X/q). I checked
    both the near and far ranges.
  * Partial summation plus (23) gives |Σ_j B·S| ≪ X^(1/2+o(1))(hl,u)^(1/2)q^(−1/32). ✓
* *q | hl:* the trivial Weil–Estermann bound loses √q, but restricting to q | h or q | l gains 1/q. So this case is
  dominated. ✓
* *Total.* Σ_h √(h,u)/|h| = X^(o(1)) and Σ_{l≤L}√(l,u) ≤ L·τ(u). So the total is
  X^(1/2)·L·q^(−1/32+o(1)) = q^((1+b)/2 + 1 + τ − 1/32 + o(1)).
  This is < q^b ⟺ b > 47/16 + 2τ, which is consistent with the choice of τ. ✓
* Cancellation is taken over j for fixed (h, l) only, with no claim for arbitrary coefficients. ✓

### 2.5 The supply (§11.3): sieve and factor sizes

**Uniqueness of the slope.** 1 + .40 + .67 = 2.07 > 2.02, so the short slope modulo qz₁z₂ is unique. ✓

**The detecting-prime sieve.**
* Dyadic blocks in [q^.62, q^.66], level q^.06, roughness q^.012, so s = 5.
* Since V < |t| ≈ q^1.01, complete periods are unavailable. The note uses Pólya–Vinogradov at modulus 4|t|:
  q^(.505+ε) per d. If the character is imprimitive it is induced, at the cost of a divisor function. The principal
  (coprime-to-2t) count has error τ(2t).
* The total remainder q^(.565+ε) is ≪ q^.62/log q. ✓
* Removing one (t/ℓ) = −1 prime costs the Euler product over (q^.012, q^.66], a bounded factor.
* (19) removes the χ-negative primes; q, z₁ and z₂ are removed too. ✓
* The stopped product with distinct primes has collision probability O(q^(−.012)) = o(1). ✓

**Block sizes.** (log_q values; each block must be ≤ γ_i.)

| block | content | log_q range | γ_i |
|---|---|---|---|
| 1 | z₂·P₁ | [.90, .903], with P₁ ∈ [.22, .233] | .93 |
| 2 | D₁·P₂ | [.84, .843], with P₂ ∈ [.18, .83] | .87 |
| 3 | D₂·P₃ | [.73, .733], with P₃ ∈ [.22, .733] | .74 |
| 4 | z₁·w | b − [2.47, 2.479] ∈ [.458, .48] | .49 |

* In block 4, w ≥ q^.048 → ∞.
* The intervals for the added primes have fixed length inside [.05, 1], so each choice has Mertens mass ≫ 1. ✓
* The blocks are pairwise coprime: the added primes are new, and w avoids q and the primes of blocks 1–3.
* Multiplicity is bounded, because every prescribed prime is ≥ q^.012.
* This gives ≫ U distinct u. Removing the o(U) negative u and imposing ρ ≫ 1 leaves ≫ U. ✓
* The finish via ABH on Y (bounded multiplicity, since q ∤ Y) is as in §10. ✓

### 2.6 The limits paragraph

I verified the arithmetic.
* The large-k budget needs a saving J^s with s > (3 − 4α)/(2(1−α)). At α = 1/2 this means s > 1. A square-root saving
  would only reach α > 2/3.
* With r differencing steps, the budget is b ≤ r − (2^(r+1) − 2)c, and the completion step caps c ≤ 2^(−r−1). With
  b > 3 − 2c:
  * r = 3 gives nothing;
  * r = 4 gives c = 1/32;
  * r ≥ 5 is worse.
* The γ choice matches H_i ≥ q^(2^i/32). ✓
* The caveat for prime-heavy X is correctly stated, and is consistent with the GRH supply of §9.3.

## 3. §12, lemma (24): VERIFIED

**K ≤ P^.6.**
* Complete mod k. The ℓ¹ norm of normalised geometric sums is O(k log k + L).
* The Kloosterman coefficients satisfy (1/k)|S(hP, −β; k)| ≤ k^(−1/2+o(1))√|h|, since P ∤ k.
* Per k this gives (√k + L/√k)√h. Summing over k gives K^1.5 + P/√K ≤ P^.95, so the total is P^(.9525+o(1)). ✓

**K > P^.6.**
* Reciprocity gives e(hP·l̄/k) = e(−hP·k̄/l)·e(hP/(kl)). The smooth factor costs O(1+|h|).
* *r = 0:* Ramanujan gives the bound (h,l)K/l + l. Summed over l: K|h| + L² ≤ P^.905. ✓
* *r ≠ 0:* shifts l·j with j ≤ P^.05 have range O(P^.45) = o(K).
  * The rational phase r·u·l((k+lj)⁻¹ − k⁻¹) has distinct simple poles mod P (0 < lj < P).
  * Completion and Weil give O(√P log P).
  * So the k-sum is ≪ K·P^(−.025). Summed over l, with h ≤ P^.005, this is ≪ P^(.98+o(1)). ✓

**The convergent dictionary.**
* n ≡ l/P (mod k).
* For an odd (upper) convergent, n·k_prev − n_prev·k = +1, so k_prev ≡ n⁻¹ (mod k).
* (n,k) = 1 ⟺ (l,k) = 1, because (P,k) = 1.
* Replay: 10173 upper convergents of random a/X (X ≤ 10⁶). Every case had l > 0 and k_prev ≡ n⁻¹ (mod k); 0 failures.

**Scope.** The note says that (24) saves only P^(−.01) against the zero mode, does not solve 3/4 at prime P, and that
the concentration program is not asserted. All of that is accurate.

## 4. Replays (bounded, under 1 s each; scratch under /tmp, not committed)

* (22) numerics, as in §2.2.
* The §12 convergent identities: 10173 cases, 0 failures.
* Not replayable: the asymptotic exponents in (21) and (23)–(24).

## 5. Optional changes

* **O1.** In the STATUS delta, keep the z86 all-q `λ ≪ log(2q) log₂(3q)` and present (18)/(21) as explicit q → ∞
  constants (this is Q3 again).
* **O2.** In §11.1, add one clause: "single unipotent Jordan block, so inertia invariants exist; the normal closure is
  what has none". This pre-empts a misreading.
* **O3.** In §11.2, state that b > 47/16 + 2τ is the operative constraint. It is equivalent to the stated range of τ.
* **O4.** Give the FKM reference with its journal (Phil. Trans. R. Soc. A 373 (2015)) for an external reader.

## 6. Not checked

* Theorem numbering inside FKM. I verified the mathematical content directly instead.
* Exact sieve constants f(5) and f(8).
* Effectivity.
* External priority.
* Lean.

## 7. Promotion

* **(21):** PROVED. It may replace 42 by 165/4 in the §10 STATUS half-line after the announced second review, keeping
  the z86 all-q statement (O1).
* **§12:** no STATUS item.
* **Triage:** RECORD (explicit constant, same order), repository comparison only.
