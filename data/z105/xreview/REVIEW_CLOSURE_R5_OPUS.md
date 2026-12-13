# Cross-lab hostile review R5 (Claude Opus): z105 `notes/z105/CLOSURE.md` §§19–23 at 5bcebe2ef

Reviewer: Claude Opus 5.5.

**Material.**
* `git diff 11c9e8b6e ad26757bf` (fixes after R3/R4).
* `git diff ad26757bf 5bcebe2ef`: new §0 "Rule normal form" line and §§19–23 through the end of the file.
* Final text read at **5bcebe2ef**.

**Sources compared.**
* The definition of `U` and `IR` in z83 `IE1_DECIDER` §10 (Kaye conservation, free-cut argument).
* z83 `U_TRAP` §1 (Herbrand menus, the DC distinction, relative conservation).

**Process.**
* STOP was absent at the start and at the end.
* Two tiny exact checks (§6). No origination.

## 0. Verdict

**§§19–23: ACCEPT. PROVED for exactly the scope in §5 below.** Stated sharply, the result is a witnessing and normal-form theorem for `U`:

> A `∀E₁` sentence is a theorem of `U` (equivalently of `IE₁⁻` or `IE₁`, by Kaye conservation) iff, over `DOR`, it follows from **one** instance of a piecewise-affine local-nondecrease principle (Sink) whose tests are affine in the registers plus register-product equalities. Equivalently, iff there is a polynomially bounded (in *values*) deterministic cost-decreasing descent valid in all discretely ordered rings.

**Hostile checks.** I checked the specific risks named in the brief:
* implicit induction;
* totality of graphs;
* direction of conservation;
* parameter terms and order tests;
* guards and bounds;
* hidden cuts.

I found no gap. Several presentation points are listed in §4. None changes a conclusion.

**Prior fixes at ad26757bf: all applied.**
* R3: the §12.2 freeze is named as a NEW proposed extension of z81 §§7,12 in §0.
* R4 (required): application of §16 to the proposed twists is CONDITIONAL on their geometry, both in §0 and at §16's start and end.
* R4 (optional):
  * the label now lists Arason, Chevalley and the hypotheses after scalar extension;
  * the s-coefficient blocks are displayed, with their divisibility "needed to make k integral";
  * §17 states that `d≡c²≢0 mod l`, so the degree-one primes split.

**Triage.** "Positive structural reduction (review and priority check owed)" is appropriate. **Do not promote before the priority check** (§4, item P1). STATUS delta: none.

## 1. The definitions against the original `U`

* **`U` as defined.** In z83 §10, `U` is the least deductively closed extension of `IOpen` closed under `IR` **on theorems**:
  * from `⊢∀p V(0,p)` and `⊢∀i,p (V(i,p)→V(i+1,p))`, infer `∀i,p V(i,p)`;
  * `V` is bounded-existential with an open matrix and term (polynomial) bounds, over the ordered semiring.

  The note works in the signed ring presentation with sign splitting. That translation is standard and harmless, since an E₁ signed formula becomes E₁ with sign flags. It should still be stated as a convention in the theorem itself (P3).
* **`U` is ∀E₁-axiomatized over `DOR`.**
  * `IOpen` equals `DOR` plus the counterstep scheme `¬A(0)∨A(h)∨∃i<h(A(i)∧¬A(i+1))`, which is ∀E₁ (the capping argument, as in z83 §10 item 1).
  * Every `IR` conclusion is ∀E₁.
  * So each level `U_k` is `DOR` plus ∀E₁ axioms, which is exactly what the composition lemma needs.
  * `DOR` (commutative ordered ring with `∀x¬(0<x<1)`) is universal, so Herbrand applies.
* **Descent requirements.** These are open universal implications required in **all** `DOR` models:
  * initial validity;
  * a cost bound;
  * a terminal certificate;
  * strict decrease together with preservation of validity.

  Polynomial domination of fixed term compositions on bounded registers is provable in `DOR`, because all bounds are polynomials with nonnegative coefficients in `2+Σ|x|`, which are monotone. **No induction is hidden there.**
* **Totality.** All steps are total terms. Guarded searches are totalized by dummy replies, and no division, floor, minimization or oracle is primitive. Division enters only as an explicit base assumption in §23's packed-state variant.

## 2. Direction by direction

**(2)⇒(1): one `IR`.**
* Take `φ(j,x)=∃s∈box [V ∧ (p=0 ∨ p+j≤B)]`.
* The base is `I(x)`. The step keeps `s` at `p=0`, and otherwise uses `T(s)` with `p(T)≤p−1`; this uses discreteness, which `DOR` has.
* Both premises are `DOR` theorems, hence theorems of `IOpen`. At `j=B(x)` this gives `p=0`, so `W`.
* This is valid. Consequently `IOpen` itself is obtainable from `DOR` plus one `IR` on `DOR` theorems, via the scan descent, which is consistent with the base case.

**Base (`IOpen`).**
* The scan descent keeps `0≤i≤h` and `A(i)` as open validity.
* It returns at `¬A(0)` or `A(h)`, and otherwise advances or certifies the counterstep, with cost `h−i+1`.
* It is correct on fake states, because validity is just the open test.

**Composition lemma.**
* *Herbrand step.* `DOR`, plus finitely many ground Skolem instances, plus the ground misses is inconsistent, by the ground-term substructure and compactness. Hence `DOR ⊢ (table tests ∧ tuple coherence) → ⋁ W(x,τ_k)`: otherwise extend the finite partial functions by defaults. This is correct.
* *Table and cache.* The table is finite and acyclic, with all subcalls (including antecedent ones). Equal-input caching gives coherence of whole tuples. Children are run as their own descents, and arguments and replies have uniform polynomial bounds.
* *Cost.* The block cost decreases on arbitrary valid prefixes.
* **No DC and no global existence of replies is used.**

**IR-node compression.**
* *The two searches.* Both are `U_k`-provable ∀E₁ statements, so they have descents:
  * the base search `W(0,x,y)`;
  * the step search `[¬W(i,x,y)∧z=0] ∨ [W(i,x,y)∧W(i+1,x,z)]`, with `y` an **input** and `z` bounded by `b(i+1,x)` independently of `y`.
* *State.* One stage index `j≤h`, one stored witness certified by `W(j−1,x,y)`, and one child.
* *Cost.* `(h−j)K+1+p_child`. `K` is polynomial in `(h,x)` because the child box is monotone in its inputs and the stored `y` satisfies `|y|≤b(j−1,x)≤b(h,x)`.
* Witness sizes do not compound, since each stage's bound is the fixed `b(j,x)`. **This is the crux, and it is correct.** It also explains why the theorem is about **value**-polynomial search ("clocks polynomial in magnitudes").
* *Induction.* External induction on the finite `IR` derivation gives (1)⇒(2).

**(2)⇒(3): affine/product normal form.** This is the most intricate step.
* *Frames.* The construction:
  * stores complete gate frames;
  * checks every gate by an affine comparison or by one register-product equality;
  * computes products by unary accumulation `v=jb`, `0≤j≤|a|`, where the invariant itself is a product equality;
  * uses the macro cost `K(x)p_old+r`.
* *Invalid states.* They get the maximal cost and are sent to the initial frame, which depends on the inputs only and is therefore an allowed affine (constant-in-registers) update.
* *Clipping.* A box larger than all genuine bounds makes clipping inert.
* **Every nondecrease point is a valid frozen frame, and its projection satisfies `W`.**
  * Valid positive-cost states strictly decrease, both on promotion and within a macro interval.
  * Invalid states strictly decrease.
  * Frozen states are fixed points.
* Tests have degree ≤2 in `z` after composing with `F`. I checked the logic.
* The proof is a careful sketch, not a formal write-up (P5).

**(3)⇒(1) and (Sink) in `U`.** One `IR` from the zero vector by the same potential argument; the target then follows by first-order reasoning. ✔

**Equality of theories.**
* `U` and `DOR+{(Sink)}` are both axiomatized over `DOR` by ∀E₁ sentences and have the same ∀E₁ consequences, so they are the same theory.
* **Conservation direction.** `U⊆IE₁⁻⊆IE₁`, with the same ∀E₁ consequences (Kaye via z83 §10). So the criterion is also exact for `IE₁ ⊢ ES` and `IE₁⁻ ⊢ ES`. That is used correctly. The normal-form proof itself does not use conservation, as the note says.

## 3. §§22–23

**§22.**
* *Criterion.* `U⊬ES` iff, for every single-input code, some `DOR` model has a nondecrease state whose three projected slots miss `W`. This follows from (1)⇔(3) and completeness. The quantifier order ("for every code ∃ model") is right. The note correctly says that a bad state for one code is not a countermodel.
* *Real form.* Requiring real `(n,z)` with the gap tests `f=0 ∨ |f|≥1` for each finite polynomial list is equivalent:
  * forward: real-closure transfer of the finite requirements;
  * converse: RCF compactness with constants, then the generated subring `ℤ[n,z]` is discretely ordered and the open conditions are absolute.
* *Standard-integer misses.* These give exactly `U+DC`. `DC` is universal, so the composition lemma relativizes. Consistent with z83 `U_TRAP` §1.

**§23.**
* *Pairing.* `⟨a,b⟩=(a+b)²+a` with decoder `r=⌊√N⌋`, `d=N−r²`, `d≤r`, `(d,r−d)`.
  * Verified exhaustively on `[0,300)²`: injective, decodes correctly, and noncodes are flagged.
  * `IOpen` supplies the square-root floor. `DOR` proves uniqueness of `r` on the nonnegative cone.
  * So unary (Sink) axiomatizes `U` over `DOR`. The input `n` is still a universally quantified parameter, and the note correctly says this is not parameter-free induction.
* *Packed state (division as base assumption).* `A=2L+1` and the digits `z_j` give a bijection between the box and `[0,A^k)`. Verified for `L=5`, `k=3`. Correct, and correctly flagged as a base assumption.

## 4. Weaknesses (logical or presentation; all fixable, none affects the conclusions)

* **P1 (priority, important before promotion).** The result is a value-polynomial local-search witnessing theorem for `IE₁`'s ∀E₁ (bounded ∀∃) consequences. It closely resembles known witnessing and normal-form results:
  * Buss–Krajíček PLS for `T¹₂`, and composition and closure of local-search classes;
  * Kaye's Diophantine-induction analysis;
  * work on provably total functions of `IE₁`/`IOpen`-type theories.

  The note disclaims priority. It should not be triaged RECORD/HEADLINE until a literature check confirms whether this exact statement — the one-rule collapse, the affine/product (Sink) axiomatization over `DOR`, the real form — is new or folklore.
* **P2 (label completeness).** The §0 line cites "first-order compactness and z83 §10". It should also cite:
  * Herbrand's theorem (via compactness) for universal theories;
  * the definition of `U`/`IR` (z83 `IE1_DECIDER` §10, `U_TRAP` §1);
  * the `IOpen` ⇔ counterstep-scheme equivalence;
  * the signed/semiring translation.
* **P3 (statement precision).** §19's theorem should fix two things explicitly:
  * the bound format (nonnegative-coefficient polynomials in `2+Σ|x|`, monotone);
  * that `W` contains its own bound.

  It should also say that "∀E₁" means a **single** bounded block over an open matrix, as in z83's `IR`. Several later steps (stage bounds, child boxes) silently use monotonicity.
* **P4 (the remark in §21).** "The one-variable host of z83 U_TRAP §4 satisfies all such standard-true [Presburger] tests but has no square floor" is stated as a fact. It is not proved here, and its precise hypotheses (`DC`, standard-truth of the tests) are elsewhere. Label it Assessment, or cite the exact U_TRAP statement.
* **P5 (rigor level of (2)⇒(3)).** The frame and microstep construction is correct as sketched, but it has many invariants. A formal statement of the microstate validity predicate would make the "valid in all `DOR`" claims auditable line by line. Specifically: completed gate list, sign handling of the accumulator, phase tags, and the bound `r<K`. So would a small executable toy, e.g. the scan descent for one polynomial open-induction instance, flattened and brute-force checked on a range of integer states. Not required for acceptance.
* **P6 (§20 wording).** "Collect all subcalls … in a finite acyclic table" should say that the order is a fixed topological order of the Herbrand terms, and that equality coherence compares **whole input tuples** of the same symbol (z83 convention). Otherwise a reader may worry about coordinatewise Skolem functions breaking coherence.
* **P7 (scope sentence in §19).** "In particular the entire theory `U` is axiomatized over `DOR` by …" should say "as a deductively closed theory in the signed language, `U = DOR + {(Sink)}`", to avoid any reading that `IOpen`'s semiring axioms are being dropped.
* **P8 (§22 pointed version).** The compactness sketch for the pointed criterion (cofinal irreducible `P≡1 (840)` with open escapes) is plausible but brief. Mark it as a sketch, or spell out that the escapes are included in the projected output.
* **P9 (§0 Result line).** The top "Result" still describes only §§1–5. A one-line pointer that §§19–23 are a separate, positive *logical* normal form, independent of all the geometry, would prevent conflation with the METHOD-CX material.

## 5. Strict scope

**What is PROVED** (relative to compactness/Herbrand, the z83 §10 definition of `U`, and Kaye conservation for the `IE₁`/`IE₁⁻` comparison):
* Exact characterization of the ∀E₁ consequences (single bounded-existential block, open matrix, polynomial bounds) of `U`, equivalently `IE₁⁻` or `IE₁`. They are those witnessed by a deterministic, value-polynomially bounded, cost-decreasing descent valid in all `DOR`.
* Equivalently, they are the consequences over `DOR` of one affine/product (Sink) instance.
* `U = DOR + {(Sink)}`, and this holds already with unary inputs.
* The exact ES criterion of §22, together with its real form.

**What is NOT shown:**
* any decision of `U ⊢ ES` or `IE₁ ⊢ ES`;
* efficiency in bit length;
* anything about theories with unbounded witnesses, stronger induction, or other languages;
* hereditary closure of `U` under arbitrary sentence extensions (z83 §10 distinction, unchanged);
* priority.

There is no CLAIMED status and no implication for ES in ℕ.

## 6. Checks run (throwaway)

* §23 pairing `(a+b)²+a`: correct decoding and injectivity on `[0,300)²`, and correct noncode flagging (`d>r`) on `[0,90000)`.
* §23 digit packing (`A=2L+1`, `L=5`, `k=3`): a bijection between `[0,A³)` and the box.
* No machine check of (2)⇒(3); see P5.

No provider, auth or quota error occurred.
