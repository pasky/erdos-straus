# REVIEW_RISE2 — narrow other-lab check of three Astra-originated remarks in `notes/z110/RISE.md`

Pin: `d4ac4691b8ae3317a2511b175201b69fac93c1aa` (ancestry from `8167c131b` verified). Addenda at the end cover the same three asides and one further reviewer-attributed sentence at `7256ae9ce5727263752688b216aef5eceb119510` and at `6dc9d422cd4e9c059b80499f4f72ef995d23e772`, `a20e7a7cf1cd2bd5f50707e573e319aeb1cb4778` and the pre-final `2dcbb2f014e1e5d08a5ff01d7f861ef2de967e07`, where the variants of the director's induction (Prop. 2.5, §5) are also covered.
Scope: **only** these three remarks, which originate with the Astra director or the Astra reviewer and sit in a
Claude-authored note, so they needed a check from the other lab:
1. `RISE.md:56`, director's remark: no model of IE₁ has a Euclidean residue field at a prime (shape (E₂)).
2. `RISE.md:57`, reviewer's remark: in the twist of Prop. 2.2 the residue field has no ordinary root of unity of order >2.
3. `RISE.md:79`, reviewer's computation: graph gluing of the trace-polar norm lattice of O to `diag(±P,±P)`.

Dependencies were read in that pin's §§2–3 only as far as these remarks use them. The rest of the note, its scripts and
data are **not** reviewed here, and this file is not a verdict on RISE. No other review was read.
Reviewer: Claude (Opus-family). Window 21:20–21:24 UTC, 15 Dec 2026.

## Verdict
**All three remarks are correct as stated.** No objection. Three wording clarifications are suggested (W1–W3); none
changes a conclusion.

## 1. Director's remark (line 56) — correct
Claim: an IE₁ model cannot have (E₂) at a prime P; the argument does not carry over to U; a U-model with (E₂) would
still refute `IE₁⊢ES`.
* The formula "x is a square modulo P" is bounded existential with parameter P (`∃y<P ∃q≤x+P`, two sign cases), so
  parameterised IE₁ applies. It holds at 0. If `x≡y²` then `x+1≡y²+1²`, and in a Euclidean field a sum of two squares is
  a square. Induction up to `P−1` makes `−1` a square, against formal reality. Correct.
* The argument uses only "sums of two squares are squares modulo P" and "−1 is a nonsquare modulo P". So what IE₁
  proves is slightly more: at any prime where `−1` is a nonsquare there is a square x with `x+1` a nonsquare.
* "Does not transfer to U": correct in the sense that neither route is available. The sentence has the hypothesis
  "squares mod P are closed under +1" at a particular P, which is a bounded universal over an E₁ formula, so it is not
  `∀E₁` and z83 §10 conservation does not apply; and the rule IR needs the step as a theorem, not as a hypothesis at
  one P. **W1:** say "this argument does not transfer"; nothing here shows that U-models *can* have (E₂).
* "A U-model with (E₂) would still refute `IE₁⊢ES`": correct given Theorem 2.1(c), i.e. for `P≡1 (4)` (the context of
  the bullet). The chain is (E) at P ⇒ `(G)_b` fails ⇒ `U⊬Γ′` ⇒ `U⊬ES` ⇒ `IE₁⊬ES`, the last step because ES is `∀E₁`.
  There is no conflict with the first sentence: the IE₁ countermodel would be a different structure. I checked the
  logic of this chain, not the proofs of Theorem 2.1's inputs (MODEL §§3,5,6).

## 2. Reviewer's twist remark (line 57) — correct
Setting (Prop. 2.2): `R⊨U`, σ a ring automorphism, `Q>0` prime, `Q≡3 (4)`, `P=−σ(Q)>0`.
* Q is infinite: σ fixes ℤ, so an ordinary Q would give `P=−Q<0`. Hence Q and P are prime to every ordinary m and the
  residue fields have characteristic 0.
* `R/PR≅R/QR` through σ. An element of exact ordinary order `m>2` in this field is a root of `Φ_m` (separability in
  characteristic 0), so `Q∣Φ_m(z)` and `P∣Φ_m(z′)` for suitable z, z′.
* QUAD §3 applies to both, since Q and P are positive in the *same* order of R: `Q≡1 (m)` and `P≡1 (m)`.
* σ preserves congruences modulo ordinary m, so `σ(Q)≡1` and `P≡−1 (m)`. Then `2≡0 (m)`, impossible for `m>2`.
* Checks: `m=4` recovers "−1 is a nonsquare modulo Q". The remark needs neither (E₁) nor the two-squareclass
  hypothesis; it holds in every twist. **W2:** the lead-in "Under (E₁) it says …" is true without (E₁); the only point of
  the case split is that under (E₂) the exclusion is vacuous (a formally real field has no roots of unity except ±1,
  which I also checked).
* Dependency: QUAD §3. I audited it independently and accepted it (`REVIEW_QUAD2.md`, pins `b7ef80100…6b4eaf5c7`);
  it rests on the internal inputs z84 §4 (LLL in U) and z79 §4 (Bézout), checked there at statement level only.

## 3. Reviewer's gluing computation (line 79) — correct
I recomputed everything from the multiplication table, by hand and then with exact rational arithmetic.
* Form: `b(x,y)=trd(x ȳ)`, the polar form of nrd. On the basis `1, β, i, iβ` its Gram matrix is two orthogonal blocks
  `[[2,1],[1,(1−P)/2]]`, each of determinant `−P`, total `P²`. **W3:** this is *not* the `trd(xy)` Gram of Lemma 3.1
  (blocks of determinants `P` and `−P`, total `−P²`). Under `trd(xy)` the pairing below would be `+2I/P` and the two
  signs ε would swap roles. "Trace-polar norm lattice" does name the right form, but one explicit formula would prevent
  the misreading.
* `j/P` and `ij/P` lie in the dual: `b(j/P,β)=−1`, `b(ij/P,iβ)=−1`, all other pairings with the basis are 0. Each has
  order exactly P modulo O (`j=2β−1`, P odd), and each block has Smith form `diag(1,P)`, so the two classes generate the
  discriminant module `(R/P)²`. Their pairing is `−2I/P`. Correct.
* Graph of `φ=M` to the discriminant module of `diag(εP,εP)` (pairing `εI/P`) is isotropic iff `εMᵀM≡2I`, i.e.
  `MᵀM≡2εI (P)`. Such M is automatically invertible modulo P (`det² ≡4`), so the graph is its own orthogonal and the
  overlattice is unimodular; it is free because R is Bézout. P odd, so the bilinear condition suffices.
* `ε=+`: columns `(1,1),(−1,1)` give `MᵀM=2I` exactly. Exists for every P, no information. Correct.
* `ε=−`: solvable iff `−1` is a sum of two squares modulo P. (⇒) a column gives `a²+c²≡−2`; multiply by `1²+1²` and
  divide by 4. (⇐) from `x²+y²≡−1` take columns `(x−y,x+y)`, `(−(x+y),x−y)`. This is `L₃(P)`. Correct.
* "Separates (E₁) from (E₂)": correct, using the note's own dichotomy (under (E) with `−1` a nonsquare, (E₁) is exactly
  "−1 is a sum of two squares"). "Does not contradict (SR)": correct; existence or absence of one gluing is not a
  contradiction.
* Numerics (own script, scratch `RQUAD2-scratch/rise_glue.py`, exact fractions): for `P=5,13,17,29,37,41,101` the
  multiplication table reproduces `nrd=a²+b²−P(c²+d²)`, the dual membership and the pairing `−2I/P` hold (and `+2I/P`
  for `trd(xy)`), and both glue lattices are integral. Over ℕ the `ε=−` gluing always exists, so the separation itself
  cannot be seen numerically; only the formulas are tested.

## Coverage
Independent: all three remarks by hand; item 3 also by my own exact computation. Used but not re-proved here:
Theorem 2.1 and Prop. 2.2 of the pin (logic of the cited steps only), QUAD §3 (audited separately), z83 §10.
Not covered: everything else in RISE.md, its scripts and data, Lean, literature.

## Addendum — delta to `7256ae9ce5727263752688b216aef5eceb119510` (21:53–21:55 UTC, 15 Dec 2026)

Scope: only (a) changes to the three asides reviewed above between `d4ac4691b8ae3317a2511b175201b69fac93c1aa` and
`7256ae9ce5727263752688b216aef5eceb119510` (latest pin in `RISE.ready`; ancestry verified, `git diff --check` clean),
and (b) one new sentence attributed to the Astra reviewer in §3.2, checked at the director's request. To locate (b) I
read the reviewer's short notice `ISSUE-RRISE-2152.archive`, as directed; I read no review report. Proposition 3.2
itself and everything else new in the note are the author's and are **not** audited here.

**(a) The three asides.**
* Director's remark (now line 57): reworded to "this argument does not automatically transfer to U". This adopts W1.
  Still correct.
* Reviewer's twist remark (now line 58): text identical. Its dependencies, Prop. 2.2 and its proof, are unchanged.
  The author's new sentence after Prop. 2.2 (two squareclasses ⇒ the twist is a case of (E₂)) is not part of the aside
  and not reviewed.
* Reviewer's gluing computation (now line 82): one sentence added, "The lattices have rank 4+2=6". True (O has rank 4,
  `diag(εP,εP)` rank 2). Lemma 3.1 gained a parenthetical about Azumaya-ness at 2, marked "not used below"; the Gram
  matrices are unchanged. W3 (state the form `trd(x ȳ)` explicitly) was not adopted and still stands as a suggestion.
Verdict on (a): all three remain correct.

**(b) New sentence, §3.2 last bullet (line 94): "Under (E) with −1 a nonsquare, `D_{4m}` is finite abelian with cyclic
2-Sylow subgroup and P is a square in `D_{4m}` (reviewer's formulation)." Correct, given Prop. 3.2 and `P≡1 (4)`.**
* P is infinite here (an ordinary prime `≡1 (4)` has a root of −1), so `F_P` has characteristic 0 and `D_{4m}` is the
  Galois group of `F_P(ζ_{4m})/F_P`, a subgroup of `(ℤ/4m)^×`.
* Cyclic 2-Sylow: quadratic subextensions of `F_P(ζ_{4m})/F_P` correspond to subgroups of `F_P^×/F_P^{×2}`, which has
  order 2 under (E) with −1 a nonsquare. So `D_{4m}` has exactly one character of order 2, namely the one cutting out
  `F_P(i)`, and its 2-Sylow subgroup is cyclic and nontrivial.
* In a finite abelian group with cyclic nontrivial 2-Sylow subgroup the unique subgroup of index 2 is the subgroup of
  squares. Hence the elements of `D_{4m}` fixing i, which are those `≡1 (4)`, are exactly the squares.
* Prop. 3.2 (first statement, modulus 4m) puts `P mod 4m` in `D_{4m}`, and `P≡1 (4)` puts it in the subgroup fixing i.
  So P is a square in `D_{4m}`.
* **W4 (wording).** The sentence needs `P≡1 (4)`. It is implied by the context (the shapes of §2 are for primes
  `≡1 (4)`), but for `P≡3 (4)` with two squareclasses the statement is false (P would not fix i), so the hypothesis
  should be written into the sentence.
* Dependency: the first statement of Prop. 3.2, an author claim under the main reviewer's audit. I only checked that
  its proof outline is consistent with QUAD §§2 and 4 as I audited them (the map from the fixed order into `F_P` is
  well defined; with a real fixed field the sign ambiguity is absorbed because `−1∈D_m`). That is not an audit of
  Prop. 3.2.
Verdict on (b): correct; W4 recommended.

## Addendum 2 — pin `6dc9d422cd4e9c059b80499f4f72ef995d23e772` (22:26–22:28 UTC, 15 Dec 2026)

Scope: (a) changes since `7256ae9ce5727263752688b216aef5eceb119510` to the attributed asides audited above;
(b) at the director's request, the places where the director's induction against (E₂) is reused or generalised:
Prop. 2.5, the "What may be used" bullet of §5 and the §5 Remark. Latest pin in `RISE.ready`; ancestry verified,
`git diff --check` clean. Everything else in the note (Props 2.3, 2.6, Cors 2.4, 2.7, Prop. 3.2, Lemma 5.1, scripts)
is the author's and is **not** audited here. No review report was read.

**(a) Attributed asides.**
* Director's remark (line 57), twist remark (line 58), gluing computation: text identical to `7256ae9ce`.
* §3.2 sentence (line 110) now reads "… cyclic 2-Sylow subgroup, the subgroup fixing i has index 2 and so equals the
  subgroup of squares, and P is a square in `D_{4m}` (reviewer's formulation and justification)". The added
  justification is the argument I verified in the first addendum. Correct. W4 (write `P≡1 (4)` into the sentence) is
  still open; the hypothesis is supplied by the context.
* §0 Review line now describes this file's three asides. Accurate.

**(b) The director's induction and its variants.**
* **Prop. 2.5 (`U⊢M ⇒ U⊢L₃′`). Correct.** Logic: M and `L₃′` are `∀E₁`; if `U⊢M` then `IE₁⊢M`; the argument shows
  `IE₁+M⊢L₃′`, so `IE₁⊢L₃′`, and conservation returns `L₃′` to U. Only `L₃′` is transferred, as the note says; neither
  `U+M⊢L₃′` nor the implication is claimed. Inside IE₁: at an odd prime P with −1 a nonsquare, "−a is a square mod P"
  is bounded existential with parameter P and holds at `a=P−1`, so `LE₁` gives a least `a₀`, and `a₀≥2`. M at
  `(a₀−1, −1)` returns a root of `a₀−1`, of −1 (excluded) or of `−(a₀−1)` (excluded by minimality, since
  `1≤a₀−1<a₀`). So `a₀−1≡x²`, `−a₀≡y²`, `x²+y²+1≡0`. `LE₁` is available in IE₁ (IE₁ proves induction for bounded
  universal formulas by the usual reversal, and that gives least witnesses for `E₁`). Composite n take the divisor
  exit. The closing consequences (no formally real residue field, no sign-changing twist, four squares) lean on other
  author results and are not covered.
* **§5 "What may be used", variant argument. Correct.** Under (E) with −1 a nonsquare, for `0<a<P` "a is a nonsquare"
  is equivalent to "−a is a square"; the least nonsquare a has `a−1` a square and −a a square, so
  `−1=(a−1)+(−a)` is a sum of two squares, i.e. the field is of shape (E₁). This is a second IE₁ proof that (E₂) cannot
  occur, consistent with the director's. The statement that such shape exclusions do not transfer to U by
  conservation is right for the reason given in W1.
* **§5 Remark (general form). Correct.** An existential field-language formula over `F_P` lifts to a bounded
  existential formula on `[0,P)`: witnesses and parameters by reduced representatives, `f=0` as `f=Pq` (after moving
  negative terms across) with q bounded by a polynomial in P, `g≠0` by a modular inverse. Induction on
  "`x≥P` or φ(x)" is `E₁` induction with parameters, and gives φ on `[0,P)`. Hence no existentially definable proper
  unital subring, proper valuation ring or positive cone, and no formally real residue field of finite Pythagoras
  number (sums of at most s squares are then closed under +1). The limits are stated correctly: IE₁ only; and the
  property cannot force a nonsquare, because in an algebraically closed field of characteristic 0 a definable set is
  finite or cofinite, and one containing 0 and closed under +1 has a complement closed under −1, hence empty.
Verdict on (b): all three correct. No objection.

## Addendum 3 — pin `a20e7a7cf1cd2bd5f50707e573e319aeb1cb4778` (22:35–22:36 UTC, 15 Dec 2026)

Scope: changes since `6dc9d422cd4e9c059b80499f4f72ef995d23e772` to the attributed asides and to the director-induction
passages covered in Addendum 2. Latest pin in `RISE.ready`; ancestry verified, `git diff --check` clean; the delta is
+5/−2 lines of `notes/z110/RISE.md`. No review report was read.

* **Attributed asides:** the director's remark, the twist remark, the gluing computation and the `D_{4m}` sentence are
  textually identical to `6dc9d422c`. Prop. 2.5 with its proof and the "What may be used" bullet are identical too.
  Earlier verdicts stand (W3, W4 remain open as wording suggestions).
* **§5 Remark, one sentence added (ultraproduct). Correct.** "Nor can it exclude (E₁): by Łoś every ultraproduct of
  prime fields `𝔽_q` has the property …, and for `q≡3 (4)` such an ultraproduct is nonreal with exactly two squareclasses
  and −1 a nonsquare." For each formula the statement "a definable set containing 0 and closed under +1 is everything"
  is one first-order sentence (universally quantified over parameters), true in every prime field, so true in the
  ultraproduct; this gives the property even for all definable sets, not only existential ones. "Exactly two
  squareclasses", "−1 a nonsquare" and "−1 a sum of two squares" are first-order and hold in every `𝔽_q`, `q≡3 (4)`.
  So a field of shape (E₁) has the property, and the general-form induction cannot rule (E₁) out. The claim is about
  fields with the property, not about residue fields of IE₁-models being such ultraproducts; the sentence does not say
  otherwise.
* **Not covered:** the new Prop. 2.8 (`S₄ ⇔` two squares) and the label edit are the author's; Prop. 2.8 uses `LE₁` as
  Prop. 2.6 does and is not a variant of the director's induction.
Verdict: no change to any earlier verdict; the added sentence is correct. No objection.

## Addendum 4 — pre-final pin `2dcbb2f014e1e5d08a5ff01d7f861ef2de967e07` (22:41–22:42 UTC, 15 Dec 2026)

Scope: changes since `a20e7a7cf1cd2bd5f50707e573e319aeb1cb4778` to the attributed asides only. Latest pin in
`RISE.ready`; ancestry verified, `git diff --check` clean; two commits, 6 lines changed. No review report was read.

* **Director's remark (line 57):** identical. Correct as before.
* **Twist remark (line 58), reworded with a new guard.** Now: "In general, for ordinary `m≥3` coprime to P, it says
  that `Φ_m` has a root modulo P only if `P≡1 (m)`; in every twist below (with or without two squareclasses) …". The
  guard "coprime to P" is exactly the hypothesis `(n,m)=1` of QUAD §3 and is needed for the general sentence. In the
  twist it is automatic (Q and P are infinite). "In general" and "with or without two squareclasses" adopt W2.
  **Correct.** Prop. 2.2 and its proof are unchanged.
* **Gluing computation (line 101).** Now names the form: "`trd(x ȳ)` (Gram blocks `[[2,1],[1,(1−P)/2]]` twice,
  determinant `P²`; not the form `trd(xy)` of Lemma 3.1)". This is the form and Gram matrix I computed; adopts W3.
  **Correct.** Lemma 3.1 is unchanged.
* **`D_{4m}` sentence.** Now carries "and `P≡1 (4)`"; adopts W4. **Correct.**
* **One further attributed sentence (Reading bullet, line 114): "a compatible system of such square roots over all m
  exists by compactness (director's remark, 22:20)". Correct.** The groups `D_{4m}` form an inverse system with
  surjective restriction maps; the sets of square roots of `P mod 4m` in `D_{4m}` are finite, nonempty by the previous
  sentence, and mapped to one another by restriction; an inverse limit of nonempty finite sets is nonempty. The bullet
  is labelled Assessment and rightly does not claim a root `≡3 (4)`.
* Unchanged and still correct: Prop. 2.5 with its proof, the "What may be used" bullet, the §5 Remark including the
  ultraproduct sentence. Not covered: the author's other edits in this delta ("positive" divisors in `T₂`, `N>0`).

**Final state of this file's verdicts at `2dcbb2f014e1e5d08a5ff01d7f861ef2de967e07`:** every attributed aside is correct
as stated; W1–W4 are all adopted; no objection and no open item.
