# Independent second hostile audit (Claude Opus, "OPUS2"): z105 `notes/z105/CLOSURE.md` §§19–23 at 5bcebe2ef

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated no new results.

**Assigned range:** `git diff ad26757bf 5bcebe2ef`, a single commit.

**What I re-derived against:**
- the definitions of `U` and `IR`: z83 `IE1_DECIDER` §§10–11 and z83 `U_TRAP` §§1–3;
- the bounded-potential loop: z84 `IE1_ALGO` §4.

**What I did not use:** any other audit of §§19–23, and any claimed equivalence that I had not re-derived. No literature search. No
computation was needed; every step is symbolic, and I checked the small identities (pairing, decoding) by hand. STOP was absent at
the start and the end.

## 0. Verdict

**ACCEPT as PROVED (relative to Herbrand's theorem for universal theories, i.e. compactness, plus `IE1_DECIDER` §10 only for the
transfer to `IE₁`/`IE₁⁻`).**

I found no fatal counterexample and no circularity. The quantifier structure is correct, and so is the treatment of non-reachable
("fake") states and nonstandard rings.

The theorem is a magnitude-bounded local-search witnessing theorem for `U`:
- (1) provable ⇔ (2) a deterministic bounded descent valid over `DOR` ⇔ (3) one (Sink) instance with affine updates and product tests;
- the rule hierarchy collapses to a single layer with `DOR`-provable premises;
- these give an exact, but merely reformulated, criterion for `U ⊬ ES`.

**Required fixes:** none to the mathematics. Two wording and label items (§6 below).

## 1. Definitions re-checked

* **`U`.** It is the deductive closure of `IOpen` under `IR` on **theorems**, iterated finitely often (`IE1_DECIDER` §10).
  - `IR` takes the premises `∀p V(0,p)` and `∀i,p(V(i,p)→V(i+1,p))`, with `V` bounded-existential with open matrix and parameters
    allowed, and gives `∀i,p V(i,p)`.
  - `IOpen` has the local-counterstep `∀E₁` presentation (also `IE1_DECIDER` §10).
  - So every level is axiomatized over `DOR` (in the signed presentation, via sign splitting of `PA⁻`) by `∀E₁` sentences with
    polynomial bounds. The composition lemma needs exactly this.
* **Premises in `∀E₁` form.**
  - The base `∀x∃y≤t W(0,x,y)` is `∀E₁`.
  - The step is `∀i,x,y∃z[¬(|y|≤t∧W(i,x,y)) ∨ (|z|≤t′∧W(i+1,x,z))]`, also `∀E₁`, with the old witness as an **input**.

  The note's second search is exactly this, with the invalid branch fixed to `z=0`. It is not a choice function extracted from a
  failure of `W`. ✔
* **Bounds.** Bound terms are polynomials with nonnegative coefficients, hence monotone. So every stored witness at stage `j≤h` is
  bounded by `t(h,x)`, and a single polynomial `K(x,h)` dominates every child cost. No `h`-fold iteration of growth occurs. ✔

## 2. (1)⇒(2): composition lemma and IR compression

**Herbrand step.**
- `DOR` is universal. Skolemizing the `∀E₁` axioms `W_j` keeps the theory universal.
- A proof of `∃y W(c,y)` therefore yields finitely many ground instances and a finite disjunction of term exits.
- The note's evaluation argument is correct: in any `DOR` model, a finite **coherent** table of replies satisfying the `W_j` tests at
  every subcall extends to total Skolem functions by defaults, so some exit passes.
- This needs coherence (equal inputs of the same symbol give the same reply), which the cache enforces. It does **not** need the `W_j`
  to be globally total in the model, and does not introduce `DC`. ✔

**Fake states.**
- Validity is "complete coherent prefix with certificates, plus child validity on the computed arguments". This is open.
- Any valid state, reachable or not, either has a child at positive cost (the child's own update decreases its cost), or moves to the
  next block.
- The block costs `bK+1+p_child`, with `K` above every child cost, strictly decrease. The final universal implication supplies an exit.

No reachability or history is used. ✔

**IR compression.**
- The state is one stage index, one stored witness, and one active child.
- The cost is `(h−j)K+1+p_child`.
- On child completion with `j<h`, the new cost is `≤(h−j−1)K+K<(h−j)K+1`.
- The stored witness is checked by the open `W(j−1,x,y)`, so the child's output satisfies `W(j,x,z)`.

The descent is valid on all states. Since caches are local to an invocation, no cross-stage coherence is required: coherence matters
only inside a Herbrand table, and there it is supplied by the parent's cache. ✔

**Induction.** The induction runs on the finite rule depth of the derivation. The base `IOpen` counterstep scan is a valid descent
(cost `h−i+1`; the early return handles `¬A(0)` or `A(h)`). The induction uses only earlier levels. **No cyclic dependence:** the
proof of the normal form for `U` uses neither conservation nor any `IE₁` fact. ✔

## 3. (2)⇒(1) and the (Sink) form

**(2)⇒(1).**
- Take `V(j,x)=∃s[box ∧ V(x,s) ∧ (p=0 ∨ p+j≤B)]`. The base is `I(x)`; for the step, apply `T` if `p>0`, else freeze.
- Both premises are `DOR`-universal consequences of the descent's open implications.
- At `j=B(x)`, `p=0`, so `W` holds.

This is one `IR` application with `DOR`-provable premises, and parameters are allowed in `U`. ✔

**(Sink) is provable in U.**
- Use the same rule on `∃z∈box[c(F(z))≥c(z) ∨ c(z)+j≤L]`.
- Discreteness gives `c(F(z))≤c(z)−1` off nondecrease points. The cost is clipped to `[0,L]`, so `j=L+1` forces a nondecrease point. ✔

**(2)⇒(3), degree reduction.**
- A complete stored frame is checked by affine relations and product equations: Booleans via `b·b=b`, selections via sign tests or
  products.
- Products of registers are computed by the affine microstep `j←j+1`, `v←v+b` under the checked invariant `v=jb`, `0≤j≤|a|`.
- Costs are `K·p_old+r`. Invalid states get the cost `K(B+1)`, above every valid cost, and jump to the initial frame. That frame
  depends on inputs only, so the update is affine with polynomial-in-input constant terms (allowed).
- Clipping never fires on valid states once `L` exceeds every genuine bound.

Hence every nondecrease point is a valid zero-cost frame, which contains the answer. The (Sink) predicate has degree ≤2 in `z` after
composing the piece tests with `F`. ✔

**Equality of theories.**
- Every (Sink) instance is a `U`-theorem.
- Every axiom of `U` (the counterstep presentation and every `IR` conclusion) is a `∀E₁` theorem, hence has a descent and a (Sink) code.

So `U ≡ DOR + {(Sink)}`, and `U` equals the first-order closure of `DOR` plus one layer of `IR` with `DOR`-provable premises. ✔

**Sanity on a nonstandard ring.** In the polynomial ring `ℤ[n]`, ordered with `n` infinite, the square-floor scan has no valid state
with `(j+1)²>n`. So it has no nondecrease point, and (D) holds vacuously although `ℤ[n]` has no square floor. This is consistent: (D)
is an implication, and `ℤ[n]` fails (Sink). It matches the note's §23 "Sanity" remark.

## 4. §22 ES criterion and real form

* Write `W(n,·)` for the bounded ES matrix (sorted, `≤2(n+1)^4`, dummy below 2). `PA⁻` proves its equivalence with ES
  (`IE1_DECIDER` §10).
* By (1)⇔(3): `U ⊢ ES` iff some single-input code satisfies (D) in **every** `DOR`. So `U ⊬ ES` iff every code admits **some** `DOR`
  with `n≥2` and a nondecrease point whose three projected slots fail `W`.
* The quantifier order (∀ codes ∃ ring) is right. The ring is any `DOR`; no other axiom is needed. ✔
* **Real form.**
  - From a `DOR`, pass to its real closure and transfer each finite list of requirements: box, nondecrease, miss, and the gap
    conditions `f=0∨|f|≥1`.
  - Conversely, use compactness over real closed fields with constants `n,z`. The generated ring `ℤ[n,z]` is discretely ordered by
    the gap conditions, and the open conditions persist.

  Correct. The box constraints must be among the requirements; they are, since "z in the box" is part of the criterion.
* **IE₁ transfer.** This uses only `∀E₁`-conservation of `IE₁`/`IE₁⁻` over `U` (`IE1_DECIDER` §10, Kaye). That suffices because the
  bounded ES statement is `∀E₁`. ✔ The pointed variant and the `U+DC` version (standard misses) are stated correctly and as distinct.

## 5. §23 unary input and packed state

* **Pairing** `⟨a,b⟩=(a+b)²+a`.
  - Decoding gives `r=a+b`, since `(a+b)²≤N<(a+b+1)²` iff `a<2(a+b)+1`.
  - Then `d=a≤r`, so the pair is `(a,r−a)`.
  - On noncodes, the failure flag is forced, because "`d>r` ⇒ fail" is open with no choice.
* The unary search is a `U`-theorem (`IOpen` floors), so it has a single-input (Sink) code. In any ring satisfying the unary scheme,
  feeding an actual code recovers the original witness, by uniqueness of the square floor in `DOR`. ✔
* **Packed state.** This is stated relative to division as a base assumption. The digit maps form a bijection on the box. ✔

## 6. Items to fix or clarify (wording and labels only)

* **W1 (label/scope of a side remark, §21).** "With only affine guards … the one-variable host of z83 `U_TRAP` §4 satisfies all such
  standard-true tests but has no square floor" is asserted, not proved here. It is the justification for keeping product tests, but
  not a step of the theorem. Label it Assessment, or cite the exact `U_TRAP` §4 closure property (parametric-Presburger selections)
  that makes every affine-only (Sink) instance hold in that host.
* **W2 (priority and novelty framing, §0 and §19).** Structurally, §§19–21 are the magnitude-bounded analogue of a witnessing theorem
  for polynomial local search, together with closure of local search under bounded composition. The note itself cites the PLS analogy
  and says "priority check owed". Keep "PROVED" but not "new", pending that check. This is not a literature claim by me.
* **Optional.** In §19, state explicitly that the collapse is "U = first-order closure of DOR plus all `IR` conclusions whose premises
  are DOR-provable". This is what (2)⇒(1) proves, and it makes clear that no finite axiomatization or decidability of the (Sink) family
  is implied.

## 7. Bottom line

Within its stated scope (signed `DOR` presentation, magnitude-polynomial clocks, `U` as defined in `IE1_DECIDER` §10), §§19–23 hold:
- a correct exact normal form for `U`;
- a single-layer collapse of the theorem rule;
- an exact single-state criterion for `U ⊬ ES` (and, via conservation, for `IE₁`).

It decides nothing about ES or `U ⊢ ES`, as the note says. STATUS delta: none at this stage. A STATUS §2 logic-target rewording
could be considered after the priority check.
