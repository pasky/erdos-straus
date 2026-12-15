# REVIEW_RISE2 — narrow other-lab check of three Astra-originated remarks in `notes/z110/RISE.md`

Pin: `d4ac4691b8ae3317a2511b175201b69fac93c1aa` (ancestry from `8167c131b` verified). Addendum at the end covers the delta of the same three asides, plus one further reviewer-attributed sentence, at `7256ae9ce5727263752688b216aef5eceb119510`.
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
