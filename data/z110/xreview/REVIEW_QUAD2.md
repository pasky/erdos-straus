# REVIEW_QUAD2 — second independent hostile audit of `notes/z110/QUAD.md`

**Current pin: `ca46fa01205107b74d88d5b1df00de20ea951024` (§§0–21, final pin given to me). Verdict: ACCEPT
throughout; no mathematical error found; no required fixes outstanding.** §§0–9 as before. §§10–13 relative to internal BRAUER
§§1,2,6,7 and HOLZER §3. §§14–17 and §§19–20 relative to §§10–11, BRAUER §7 and, where used, FIBRES Theorem parts 1
and 2. §18 is a U-theorem relative to z109 MODEL §2 and does not use the all-squares hypothesis. §21 is correctly
labelled CONDITIONAL (all-squares U-model with a prime-preserving true-arithmetic host; rel. §§10–11, BRAUER §7, FIBRES
part 2). The inputs BRAUER, HOLZER, FIBRES and MODEL were checked for applicability of their statements, not audited by
me. Coverage of this report is cumulative: round 1 covered `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` §§0–8 in full;
round 2 the delta to `20d55a6db10bf2255ae765f1823499429367b81b`; round 3 to
`6b4eaf5c74fc97118429c9f15b13c6cf11269acd`; round 4 to `fb32767b72baea24abf4a215f347cb67c0488694` (§§10–13); round 5
to `7d2e2585bfeb7131b71b27b440a01ef2e35292eb` (§§14–15); round 6 to `1a6d2096ccce46cefd5075b795373befc98944b9`
(§§16–20); round 7 to `8a6eb648dccb8010e6d57c781c7022ee1c5d9a76` (§21); round 8 to
`0b7ae4e55a84ca0f959cde1d6db32f261bf43b76` (pointers and clarifications); round 9 the delta
`0b7ae4e55a84ca0f959cde1d6db32f261bf43b76..ca46fa01205107b74d88d5b1df00de20ea951024` (two lines in §18).
Each delta touches only `notes/z110/QUAD.md`; ancestry verified and `git diff --check` clean at every pin.
Reviewer: Claude (Opus-family), cross-lab to the Astra investigator. No review of QUAD, BRAUER, HOLZER or FIBRES by
anyone else was read in any round.

## Round 9 — last pin `ca46fa012` (22:59–22:59 UTC, 15 Dec 2026)

**Coverage line.** Independent check of the whole delta from `0b7ae4e55` (one commit, +2 lines: the "Shorter bound"
paragraph of §18). Nothing else changed. **Verdict at `ca46fa01205107b74d88d5b1df00de20ea951024`: ACCEPT.**

* **Claim.** In item 3 of §18's theorem one may require `d²<P`.
* **The transferred sentence** is `∀E₁`: under the open guard `n=8a+1`, `d=4b+3`, `0≤z<d`, `n+z²=hd`, there are
  `1≤e≤d`, `e≡3 (4)`, `e²≤n`, `0≤w<e`, k with `n+w²=ke`; all witnesses are bounded (`k≤n+d²` because `w<e≤d`).
* **IE₁ proof, re-derived.** The set of moduli `m≡3 (4)`, `1≤m≤d`, carrying a root of −n is bounded existential and
  contains d, so it has a least element m (`LE₁`). If `m²>n`: of the reduced root and its complement exactly one is odd
  (m is odd; at root 0 take `r=m`), so there is an odd r with `0<r≤m`, `m|n+r²`. Then `n+r²≡2 (8)`, so
  `t=(n+r²)/(2m)` is a positive integer with `mt≡1 (4)`, hence `t≡3 (4)`; and `t<(m²+m²)/(2m)=m` strictly because
  `n<m²`. Since `t|n+r²`, r reduced modulo t is a root of −n modulo t, contradicting minimality. So `m²≤n`. Correct.
* **Transfer and use.** z83 §10 moves the sentence to U; only the guarded search is transferred, not the minimisation.
  At `n=P` prime `≡1 (8)` the guard is met by item 2, `e²≤P` is strict because P is not a square, and `e<P` gives
  coprimality. Correct.
* The equivalence 1 ⇔ 2 ⇔ 3 and the "Meaning" paragraph are untouched and unaffected. The paragraph adds a use of
  z83 §10 and `LE₁` inside §18; both are already among the note's inputs, but §18's own label line ("rel. z109 MODEL §2
  and ordinary Minkowski") could mention z83 §10 for this paragraph. Editorial only.

## Round 8 — pre-final pin `0b7ae4e55` (22:40–22:41 UTC, 15 Dec 2026)

**Coverage line.** Independent check of the whole delta from `8a6eb648d` (one commit, +10/−6 lines), word by word.
**Verdict at `0b7ae4e55a84ca0f959cde1d6db32f261bf43b76`: ACCEPT. No mathematical change to any audited argument.**

* **FIBRES pointers (§0 label, §14).** Now `8ff5c523b`, full hash `8ff5c523bab9af8f3c5df5033d1fd472fb37ecbe` in §14; I
  confirmed that the short and full forms are the same commit and (round 6) that Theorem parts 1 and 2 read the same
  there. Resolves G1/H4. The review pin quoted next to it (`9cf73afe7`) belongs to another report, which I have not
  read and cannot confirm.
* **§21 label.** Adds "prime-preserving", "rel. §§10–11, BRAUER §7 and FIBRES part 2", and "no claim about the prior
  status of the resulting conditions over ℚ". Accurate. Resolves H1 and H3.
* **§0 Review line.** For this report it is accurate: §§14–15 at `7d2e2585b`, §§16–20 at `1a6d2096c`, §21 at `8a6eb648d`
  with ACCEPT at report commit `424bf1aa1` (that is my round-7 commit `424bf1aa187327cfa55c456cade632b59f5d45c9`). The
  statement about the first report is not mine to confirm.
* **Optional GRH paragraph (end of §8, "not used").** Correct. `[N^{9/4},2N^{9/4}]` lies inside the §7 window
  `ℓ≤N^{49/20}` once `N≥32`; the GRH count has main term of order `N^{5/4}` against `O(N^{9/8}log²N)`, as I verified in
  round 1. It is marked as an alternative and the label's "No GRH" remains true of the proof actually used.
* **§21 host hypothesis.** Now states both requirements (R satisfies the universal theory of the ordered integers; P
  stays prime in the host). Accurate. Resolves H2.
* **§21 step 1.** "an open test" is now "a quantifier-free test". Correct (Tarski).
* **§21 class-number paragraph.** The step at odd `q≤B` now reads "the sign is injective on this subgroup, so Frobenius
  is trivial at split primes, and at inert primes its square is trivial". This is the argument I gave in round 7 and it
  no longer leans on the unneeded "p square modulo q" clause. Correct.
* **New closing Assessment in §21.** Labelled Assessment; it makes no new claim. Its two factual sentences are
  consistent with the note (§18 is the unconditional certificate; §21 tests only the host-prime route).

**Open items after round 8:** none required. Standing caveats: inputs BRAUER, HOLZER, FIBRES, MODEL checked at statement
level only; priority and the Smith attribution unchecked; no Lean.

## Round 7 — §21 at `8a6eb648d` (22:32–22:35 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of the whole delta (one commit, +30/−5 lines): §21 line by line, with the
local comparisons and the class-number consequence as the main targets; §0 label/scope/triage; the label added to
§18's theorem; Replay. **Verdict at `8a6eb648dccb8010e6d57c781c7022ee1c5d9a76`: ACCEPT; §21 correctly CONDITIONAL.**

### What I checked
**Transfer skeleton.** Correct. The Q-torsor over A attached to `G→Q` is a free A-algebra with finitely many tables;
torsor identities are finitely many polynomial identities in R-numerators and P. Every added requirement is either
quantifier-free in the ordered-ring language or existential with witnesses in R, so it survives the ordered embedding
into the host. Primality of P is universal and does **not** survive by itself; it is exactly the extra hypothesis. The
resulting sentence ("there are a prime and numerators, larger than any given bound, with …") is first-order, true in
the host, hence true in ℤ. An ordinary solution gives a Q-torsor over `ℤ[1/(2p)]`. No conflict with the host having
nonsquares modulo P: `R/PR` need not be all of the host's residue field.

**Local comparisons.**
* *Odd `q≤B`.* Fixing the residues of the numerators and of P modulo q fixes the `𝔽_q`-torsor, hence the Frobenius
  class; in R it lies in a conjugate of the dyadic image by (F), so its image lies in a conjugate of `⟨c′,x′⟩`.
  "p a square modulo q" comes from §4. Correct.
* *Infinity.* Existence of an equivariant isomorphism with the `c′`-model over the real closure is, by Tarski, a
  quantifier-free condition with integer coefficients on the tables; it holds in R, passes to the host and to ℤ, and
  there it describes the real torsor. Correct.
* *Isomorphism criterion (step 2).* `Isom_Q(U,V)=Spec (U⊗V)^Q` is finite étale of rank `|Q|`; the characteristic
  polynomial of an invariant element has the values at geometric points as roots; a simple root in the base field
  singles out a Galois-fixed point, i.e. an isomorphism; composing with the averaging projector only adds zero roots,
  so "nonzero" is the right extra condition. Both directions correct. The criterion is applied in `ℚ₂` and `ℚ_p` to
  genuine torsors on both sides, which is what it needs.
* *At 2 (step 3).* The reference is the actual `ℚ₂`-torsor of the R-data; a simple nonzero root persists under 2-adically
  small changes of the tables, and the required closeness is an ordinary power of 2 because all denominators are powers
  of `2P` with `P₂=1`. So the whole local torsor is preserved: decomposition = inertia = image of the dyadic group
  `=⟨c′,x′⟩` (§11). Correct.
* *At P (step 4).* Over `H_P` the torsor is induced from the Kummer torsor `Z^m=P`, `m=ord(t′)`: the local pro-2 group is
  procyclic and the totally ramified extension of degree m is unique because units are m-th powers (§10). The
  certificate `ord b=h`, `ord F′(b)=j`, `ord F(b)>2j+h+1` does imply a root β with `ord β=h` and `ord F′(β)=j`
  (I re-derived the Hensel margins), in `H_P` and equally in `ℚ_p`. The order of choices is sound: approximate the
  auxiliary coordinates and ζ first, then the root of the perturbed polynomial. The conditions are valuation statements
  in `R_(P)`, expressible by divisibility witnesses and Bézout rows, hence existential with witnesses in R. In the
  ordinary specialisation `p≡1 (m)` is forced by the approximate root of unity of exact order m, ζ lifts, and the same
  formal polynomial has a simple nonzero root, so the `ℚ_p`-torsor is the induced Kummer torsor: decomposition =
  inertia `=⟨t′⟩`. This is consistent with the tame relation `στσ⁻¹=τ^p`, which only asks `m|p−1`. Correct.
* *Connectedness.* The monodromy group contains conjugates of `⟨c′,x′⟩` and of `⟨t′⟩`; these generate Q modulo the
  Frattini subgroup, hence Q. Correct.

**Class-number consequence.** Correct as a conditional statement.
* With the dihedral images `c′=(0,−1)`, `x′=(0,+1)` (trivial), `t′=(1,−1)`: both local groups at 2 and p are reflection
  subgroups of order 2, meeting the translation subgroup trivially. Identifying the sign cover with `ℚ(√−p)` is one
  more finite table isomorphism, as stated. So the cyclic `2^j`-extension of `ℚ(√−p)` is unramified everywhere and
  split completely above 2 and p; above odd `q≤B` the Frobenius over ℚ is trivial or a reflection, so the primes above
  q split completely in either case (the "p square modulo q" clause is not needed for this step).
* Class field theory then gives a surjection `Cl(−4p)→ℤ/2^j` killing the classes of all primes of norm `≤B` and of the
  primes above 2 and p. Sanity against genus theory: for `p≡1 (8)` the 2-part of `Cl(−4p)` is cyclic and the class of
  the prime above 2 is its element of order 2, so the consequence forces `2^{j+1}|h(−4p)` and puts all small prime
  classes in the subgroup of `2^j`-th powers. Nothing known to me contradicts infinitely many such p, and the note
  claims neither existence nor failure. Correct and correctly hedged.

**§0, §18 label, Replay.** Round-6 items G3 (§18 labelled at its theorem; scope line now says it is a separate
U-theorem) and G4 (Replay covers §§14–21) are addressed. G1 is **not**: §0 and §14 still cite FIBRES at `58eb75d79`.

### Concerns (none blocking)
* **H1 (dependencies of §21 in the label).** The §0 label says "CONDITIONAL on an all-squares U-model with the indicated
  true-arithmetic embedding". Add "and rel. §§10–11, BRAUER §7 and FIBRES part 2 (F)", as the section text does.
* **H2 (strength of the host hypothesis).** Two separate requirements are bundled: R must satisfy the universal theory
  of ℕ to embed in any model of true arithmetic, and P must remain prime in the host. The note flags the second; the
  first deserves a sentence too.
* **H3 (reading of the test).** Only the third bullet (Frobenius at small q) and the class-number consequence use more
  than the shape of the local groups at 2 and p. The note rightly makes no claim about the status of these conditions
  over ℚ; any summary should keep that sentence.
* H4. G1 from round 6 still open (FIBRES pin). H5. The §0 Review line can cite this report for §§16–21.

**Not covered in round 7:** proofs in FIBRES, BRAUER, HOLZER, MODEL; `notes/z83/U_TRAP.md` (cited as motivation only);
whether the class-group consequence is true or false over ℚ; Lean; priority literature.

## Round 6 — §§16–20 at `1a6d2096c` (22:22–22:27 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of the whole delta (three commits, +124/−8 lines): §§16–20 line by line, the
§14 edits and §0. `FIBRES.md` §1 was read at `8ff5c523b` and diffed against `58eb75d79`; `notes/z109/MODEL.md` §2 was
read for its lemma. **Verdict at `1a6d2096ccce46cefd5075b795373befc98944b9`: ACCEPT** relative to the stated inputs.

### Applicability of the inputs
* **FIBRES Theorem, part 1** (`Pic(B)/2=0` on every 2-cover of `Spec A`) and **part 2** (every ordinary odd Frobenius
  lies in a conjugate of the dyadic image). The text of both parts in §1 is the same at `58eb75d79` and at
  `8ff5c523b` (only "positive odd prime element" was added in the preamble, irrelevant for ordinary q). QUAD cites
  `58eb75d79`; the director reports acceptance through `8ff5c523b`. **G1: update the pin in §0 and §14.** The change of
  label from CONDITIONAL to "PROVED rel. internal FIBRES" is justified only by that acceptance, which I take from the
  director and have not verified.
* Where each part is used: §16 and §20 use part 1 only, at `N=2`, for `S₊[Z]/(Z²+P)` resp. the components of
  `B[Z]/(Z²+1)`; §17 uses part 2 only; §19 uses part 2 for the primes of f and part 1 for the components of
  `B[Z]/(Z^N+1)` or `B[Z]/(Z^N+P)`, which are 2-covers in FIBRES's sense, so the generality asked is exactly the
  generality stated. §18 uses neither.
* **MODEL §2** (fixed rank, symmetric integral, determinant ±1 over R ⇒ congruent to an ordinary integral matrix): this
  is exactly what §18 needs for the rank-4 positive unimodular lattice.
* BRAUER §7 is used as in §14 (descent after inverting 2 and finitely many ordinary q).

### What I checked
**§16.** Correct. With `α=x+yv`: a root of −1 modulo d gives a root of −P modulo `(α)`; §15 at `N=2` with `(α)` as the
moving ideal gives `odd(b₊)≡e₊ (4)`, but `b₊≡3 (4)` and `e₊=+1`. `d≡5 (8)` because `P≡1 (8)`, so `d≠1` and the
supplements give 2, −2 nonsquare (these also follow from QUAD §2 applied to `ℤ[√2]`, `ℤ[√−2]`). Four classes follow.
The two-squares part: `g²|d`, −1 a square modulo `d₀`, comaximality of the conjugate ideals for `(x,y)=1`, and
`(α)=(α,d₀)(α,g)²` checked locally; §15 with `J=(α,g)`. Three-square corollary: `y=1`, `x=|a|`. Cross-check with §15
consequence 1 at `d=5`: both exclude `y≡1 (4)`.

**§17.** Correct. The stabiliser of the root `t` contains D, D is the identity Kurosh factor, the character is zero on
every other factor; only the identity coset contributes at 2, at the matched real place (positive root, by the Kummer
character of t) and at each ordinary odd q. The marked prime over q is well defined because a nontrivial element of D
cannot be conjugated back into D by an element outside D (free factors are malnormal; equivalently the note's
orbit argument). Result `odd(x₂−1)=e∏q^{j_q}`, hence `x₂=b` ordinary, `b^k=1−c`, `sign(b−1)=e`; the case analysis
(`c<0 ⇒ b>1`; `c>0 ⇒ c=1,b=0`) is right and agrees with §15 at `k=2`.

**§18.** Correct, and independent of the all-squares hypothesis.
* 2 ⇒ 1: `(v/r)²≡1 (d)`, idempotent of trace 2, so L has determinant `±d²`; `d|N(Q)` on L; `(L,⟨,⟩/d)` is positive
  unimodular of rank 4; MODEL §2 and ordinary Minkowski give `N(Q)=d`; `Q̄vQ/d` is integral, pure, of norm P. Parity:
  `d≡3 (4)` forces three odd coordinates in Q, the rotation matrix is odd on the diagonal and `2 mod 4` off it, so the
  type toggles. I recomputed the toggle.
* 1 ⇒ 3: `h=P+v·w≡3 (4)`, `0<h<P`, `U·U=2d`, `v·U=gd`; `U×(v×U)≡0`, a Bézout row gives `v×U≡rU`, and `v×` again gives
  `r²≡−P (d)`. All identities verified.
* "Meaning": at an all-squares prime a type-0 triple exists and (3) would give a genus certificate `t=(P+d)/4`, `u=1`,
  root `r/2`, excluded by K. So only type 0 occurs. **This agrees with §16's three-square statement, obtained by an
  entirely different route**; it is the strongest internal cross-check of the §§14–16 machinery so far.

**§19, including the signed landing.** Correct.
* (19) for `d=1`: same corestriction as §17 with a general ideal. The delicate point, α vanishing on other dyadic
  branches, is handled correctly: `α/j^N` is a unit over the semilocal algebra above W, j is a unit in the local ring of
  the marked branch because `δα≠0` and the ring is normal, and the character is zero on the other branches.
* General d: adjoin a root of `Z^N+1` or `Z^N+P`; the norm γ of β is positive at σ (no real roots in either case) and
  its δ-value is a norm from `ℚ₂(ζ_{2N})` in either case because `P₂=1`; `α/γ` falls under the `d=1` case.
* **Signed landing, confirmed.** For a unit u of `B⊗ℚ`, clearing ordinary denominators on u and `u⁻¹` shows the ideal
  of `mu` divides an ordinary integer, hence is a product of primes over ordinary odd q with ordinary exponents; (19)
  for all N gives `δ(u)∈ℚ^×` with the sign of `σ(u)`. So the ring generated over ℚ by these units maps to ℚ under δ.
  If u is integral over R then `u∈B` (normality), exponents are nonnegative and `δ(u)∈ℤ`; units of B give `±2^e`. The
  caveat that δ is not order-preserving (`P↦1`) is stated and right.

**§20.** Correct. `x≡21 (32)` gives `x²≡57 (64)`, `x⁴≡49 (128)`, and by squaring `x^k≡1+3·2^{s+2} (2^{s+5})` for
`s≥2`; so `d≡5 (8)`. `σα<0`, `odd(δα)≡5 (8)`, α is a unit above W at 2 (its norm is `−2^{s+2}d`), and (19) at `N=2`
gives the contradiction `1≡−1 (4)`. The factorisation `(α)=(α,d₀)(α,g)²` uses that `(x^k−t^k)/(x−t)≡kt^{k−1}` is a unit.
IE₁ paragraph: `P>C`; the `x_i` are `≡21 (32)`; each `d_i` is odd and coprime to a; a common prime of `d_i,d_{i′}` would
divide a nonzero integer of size `≤(64H)^k`; the greatest divisor of d on which −1 is a square is proper, and a prime
of the cofactor has −1 a nonsquare and is nonstandard. Correct (the sentence "both contradict maximality if q has a
root" is loose: the case `q|b` contradicts maximality outright).

**§14 edits and §0.** Round-5 E1 (FIBRES pin and extra inputs named), E2 ("needs only §§10–11 and BRAUER §7"), E3
(D fixed as the dyadic image, H reserved), E4 (primes under the inverted ones; product-formula check) are addressed.
Scope and triage lines are accurate. The Review line describes this report's coverage correctly up to round 5.

### Concerns (none blocking)
* **G1** FIBRES pin, as above.
* **G2** The Result line and the STATUS delta do not mention §§14–20; that is appropriate. If they are ever promoted,
  the wording must keep "under an all-squares hypothesis not known consistent", and for §18 "U-theorem, no hypothesis".
* **G3** §18 deserves its own label line: it is the only new unconditional statement about arbitrary primes `≡1 (8)`
  of U-models, and it rests on MODEL §2, an internal z109 input I checked at statement level only.
* **G4** The Replay paragraph lists nothing for §§16–20.
* G5 The Review line can now cite this report for §§16–20 at `1a6d2096c`.

**Not covered in round 6:** proofs in FIBRES, BRAUER, HOLZER, MODEL; their reviews; Lean; priority literature.

## Round 5 — §§14–15 and label fixes at `7d2e2585b` (21:49–21:55 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of the whole delta (one commit, +70/−12 lines): §§14–15 line by line, the
§0/label/scope/triage edits, and the clarifying insertions in §§10–13. `FIBRES.md` was read at
`58eb75d797083d50430307665a821af18655bf6d` (§§0,1,4,5) for the match with (F) and (I) only; its proofs are under
separate audit and are not covered here. The HOLZER pin moved to `5a54c535f`; I diffed it against `467966872` and §3's
statement is unchanged (clarifications only). **Verdict at `7d2e2585bfeb7131b71b27b440a01ef2e35292eb`: ACCEPT; §§14–15
correctly labelled CONDITIONAL.**

### What I checked

**§14, principal divisor test.** Correct, given (F) where used.
* `ker χ_P` is the maximal pro-2 group over `S₊` (index 2, so normal; the two-conjugate intersection argument is right).
  Its decomposition `D * τDτ⁻¹ * ⟨τ²⟩` is the correct Kurosh form (two double cosets for D, one for ⟨τ⟩, free rank 0).
* Matching of branches: the Kummer character of the unit v is trivial on the dyadic branch `v↦+1`, hence on its
  involution c, so c is conjugation at the real place `v>0`. Correct, and the check is needed.
* ρ (a∘cyclotomic on D, zero on the other two factors) is a well-defined character killed by N. It vanishes on the
  negative dyadic and real branches and on the decomposition group `⟨τ²⟩` over P.
* Marking of the two primes over an ordinary odd q: under (F) a Frobenius lies in D up to G-conjugacy; the retraction
  onto D shows that no nontrivial element of D is H-conjugate into `τDτ⁻¹`, and `q≠1` in `ℤ₂×`, so the marking is well
  defined and independent of α, r and of the chosen conjugate. Values of ρ: `a(q)` and 0.
* Reciprocity. `cores(ρ,α)` extends at every maximal of R outside 2 and the q's (local generator of J removes N-th
  powers; ρ is étale), and fills at P by §10. BRAUER §7 with `h=2∏q` applies, including the primes lying only under
  (2) or (q), where 2 resp. q is a unit and the adjusted element is a unit (not said in §14, true as in §13).
* Local terms: at q, `a(q)·ord_{q,+}f` after replacing α by `αγ^{−N}` (this also disposes of a local generator γ of
  nonstandard q-valuation); at 2, α is a unit over the punctured valuation ring because `b₊b₋≠0`, and the term is
  `−a(odd(b₊))`; at ∞, `a(e₊)`. I checked the sign conventions against the product formula for an ordinary integer n of
  either sign: `Σ_q e_q a(q) − a(odd n) + a(sign n) = 0`. Consistent. Summing over all a gives (14) at +; conjugation
  gives −.
* `f=1` needs no (F): correct. So units of `S₊` with coordinates in R specialise to `e_±·2^k` at the two dyadic places.
  This is "unconditional" relative to §§10–11 **and BRAUER §7**, not §10 alone (E2).

**§15, extension and consequences.** Correct, given (I) and (F) where stated.
* `I=(d,Z−t)` is invertible of norm d; from (I), `I=(β)C^N`; β can be made a unit over W at 2; `γ=Norm β` is totally
  positive (all places of T over the real places are complex) and its dyadic images are norms from `ℚ₂(ζ_{2N})`, whose
  norm group is `⟨2⟩×(1+2Nℤ₂)`. `(α/γ)=f(J·Norm C)^N`, and dividing by γ changes neither side of (14). Correct.
* Consequence 1 (ordinary norm m, under (F)): `S₊/(m)` is a finite product of `(ℤ/q^k)²`, so `(α)` is a product of the
  primes over ordinary odd q with ordinary exponents summing to `ord_q m`; (14) for all r gives `b_±` ordinary with
  `b₊b₋=m`. `P=x²+c` then needs `1−c` an ordinary square. Note the 2-adic identity `x₂²=1−c` is automatic from `P₂=1`;
  the content is that `x₂` is an ordinary integer (e.g. `c=8`, where `−7` is a 2-adic square, is excluded).
* `m=±2^j` needs neither (F) nor (I). The enumeration of signed powers of 2 differing by 2 is complete:
  `(1,−1)`, `(4,2)`, `(−2,−4)`, giving `c∈{1,−8}`. Correct.
* Consequence 2 (norm dividing a power of `P+1`, under (I) alone): `d=(α)` meets the three requirements (integral,
  unit over W at 2 since `P₂+1=2`, and `−P≡1` has an N-th root modulo any power of `P+1` because N is a unit). The
  parity step (`x²−y²≢2 mod 4`) and the resulting `(x₂,y₂)∈{(1,0),(0,1)}` are right. Cross-check: this gives
  `|norm|₂=1`, which agrees with FIBRES §5 (odd divisors of `P+1` are `≡1` at all dyadic precisions).

**Match of (F) and (I) with FIBRES at `58eb75d79`.**
* (F) is FIBRES Theorem 2 restricted to ordinary odd q ("every ordinary odd Frobenius lies in a conjugate of H"). Exact
  match, with FIBRES's H = QUAD §14's D.
* (I) is FIBRES Theorem 1 (`Pic(B)/2=0` on every 2-cover of `Spec A`) for `B=S₊[Z]/(Z^N+P)`. This B is a 2-cover in
  FIBRES's sense: finite étale over A, Galois closure of 2-power degree, and connected, because `i∉K((−P)^{1/N})` (that
  field is totally ramified at P while `K(i)` splits there), hence `√P∉K((−P)^{1/N})`. QUAD does not need
  connectedness (it says "product of Prüfer domains"), so the match holds either way.
* No circularity: FIBRES consumes QUAD §§3–4,10–11 at `fb32767b7` only.

**§0, label, scope, triage; §§10–13 insertions.** My round-4 items D1 (inputs named with pins as internal; HOLZER pin
updated), D2 (external theorems named), D3 (primes under (2); norm of the radical; inverse-limit step; `I∩R`
principal; base change of corestriction) and D4 (scope sentence; separate BARRIER-SCOPED triage) are addressed. The
§13 claim now says "ordinary odd prime", with 2 handled on the complete field; accurate.

### Concerns (none blocking the CONDITIONAL label)
* **E1 (dependency if (F), (I) are discharged through FIBRES).** QUAD refers to "the director's programme FIBRES"
  without a pin; name `58eb75d79`. FIBRES is itself labelled "independent audit pending", and it brings in inputs that
  QUAD's own list does not have: BRAUER §§3–5 (coherent sign, "detected negative sign" at ordinary q), Gabber's
  `Br=Br′` and Merkurjev's theorem. Any unconditional restatement of §§14–15 must carry these.
* **E2.** "For `f=1` this is unconditional relative to §10" should read "relative to §§10–11 and BRAUER §7".
* **E3 (notation clash inside QUAD).** §11 calls the dyadic image H; §14 calls it D and uses H for `ker χ_P`; FIBRES
  uses H for the dyadic image and D for the decomposition image at q. Harmless mathematically, but a real source of
  misreading when the notes are combined.
* **E4 (steps supplied, no error).** Primes under (2), (q) in §14's use of BRAUER §7(1); connectedness of T; the norm
  group of `ℚ₂(ζ_{2N})`; the product-formula check of the sign conventions.
* E5. §0 Review line says "both"; I confirm it for this report only, which now covers §§14–15 at `7d2e2585b`.

**Not covered in round 5:** the proofs in FIBRES, BRAUER and HOLZER; their reviews; Lean; priority literature.

## Round 4 — moving-prime sections §§10–13 at `fb32767b7` (21:38–21:44 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of every step of §§10–13 and of the §0/§8 edits (one commit, +74/−4 lines).
Inputs read at their cited pins, statement and proof text of the sections used, for applicability only:
`BRAUER.md` §§1,2,6,7 at `03abc1e43df295e0784077a54b35f2c8a7876013`, `HOLZER.md` §3 at
`46796687222ae0fb2a22b7617baceadf140a883f`. No computation is possible or claimed here.
**Verdict at `fb32767b72baea24abf4a215f347cb67c0488694`: ACCEPT rel. those inputs.** Before the director uses §§10–13
as input, D1 must be settled; D2–D4 are editorial.

### What I checked

**§10, local convention and pole filling.** Correct.
* V=R_(p) is a valuation ring with principal maximal ideal; J is prime, D=V/J a DVR, W=V[1/p] is V localised at J, V is
  the preimage of D. For ordinary p the completion is ℤ_p.
* At P: the residue field k is quadratically closed of characteristic 0, so it has no 2-extensions and contains all
  2-power roots of unity; hence the maximal pro-2 quotient of the Galois group of H_P is the tame inertia ℤ₂.
* Pole filling: the approximated matrix units span M_n over the completed DVR (Nakayama), so their structure constants
  lie in `Frac D ∩ D^ = D`; lifting the basis to W gives constants in V and a unit Azumaya determinant. So the *same*
  algebra has a V-order; this is extension of the class, as claimed.
* At P the criterion always holds for algebras split by a 2-group torsor: the local splitting field is
  `H_P(π^{1/m})`, `−π` is a norm and every unit is an m-th power (Hensel plus the residue hypothesis), so the relative
  Brauer group vanishes.

**§11, generators, relation, presentation, dyadic image.** Correct.
* `A^×={±2^iP^j}` (2 and P are prime in the Bézout ring R), `Pic A=0`, so the Frattini quotient has rank 3 with dual
  basis `−1,2,P`; the value matrix on `c₀,x,τ` is the identity (uses `P≡1 (8)` from §4 and "units are squares in H_P").
* Central obstruction. The crossed product for a sign cocycle on a finite quotient Q splits over the real closure when
  the cocycle dies on `⟨c₀⟩`; it extends at (P) by §10 and at every other local ring of `R[1/2]` because that ring
  contains A. This includes the non-closed primes lying only under (2), whose local rings are localisations of
  `R_(2)[1/2]⊇A` (needed for BRAUER §7(1) with `h=2`, unsaid in the note but true). BRAUER §7(2) with `L=ℚ` gives a
  rational algebra; it is split at every odd ℓ (the `R[1/2]`-order specialises to ℤ_ℓ; comparison through injectivity
  over `R[1/(2N)]` is valid) and at ∞, hence at 2 by reciprocity. Injectivity `Br(A)→Br(K)` (BRAUER §1, valid for
  localisations) returns the splitting to A.
* From Azumaya splitting to vanishing of the class in `H²(G,𝔽₂)`: the explicit double-cover torsor argument is right;
  it is also the standard fact that `H²(π₁,μ₂)→Br` has kernel `Pic/2=0` together with injectivity of inflation from the
  maximal pro-2 quotient.
* Presentation: the lifting property for all finite 2-groups (induction over a central `C₂`, obstruction killed by
  the previous step, correction by a quadratic character) does give `G≅C₂*ℤ₂*ℤ₂`, by the universal property of the free
  pro-2 product. I wrote out that last implication; the note leaves it implicit.
* Dyadic factor: detection of `H²(U′,𝔽₂)` on conjugate involutions for open U′ (open-subgroup Kurosh, `H²` additive on
  free products), hence `χ₂∪ψ=0` on H; rank 3 would force `(2,5)₂=1`; `(−1,−1)₂=−1` forces a conjugate of `c₀` in every
  open `HN`, hence in H by compactness; Frattini gives `H=⟨c,x⟩`; inertia surjects because `ℚ₂(i),ℚ₂(√2),ℚ₂(√−2)` are
  ramified. No circularity: detection uses the presentation with `c₀`, proved before.
* Sanity against the ordinary case: for an ordinary `p≡1 (8)` the group for `{2,p,∞}` has three generators and two
  relations, `c²=1` and the local relation `τ^{p−1}[τ,σ]=1` at p. Under all-squares the Frobenius σ is trivial in the
  pro-2 world (k has no 2-extensions) and `P−1` is divisible by every `2^r` (§4), so the second relation disappears.
  One relation and `H²(G,𝔽₂)=𝔽₂` is what one should expect; the theorem is consistent with the classical count.

**§12, squaring is onto `Pic S` (and `Pic B`).** Correct rel. HOLZER §3.
* Normality of `B=R[√−P]` at P and at 2 (uses `P≡1 (4)` and `R/4R=ℤ/4`), étale elsewhere; so B, S are Prüfer.
* Representative I prime to 2P (one maximal of B over each of 2 and P), content removed, basis `(n,0),(z,1)`,
  `B/I≅R/n`, `z²≡−P (n)`, `(n,2P)=1`.
* **HOLZER §3 applicability, exact:** `(a,b,c)=(1,P,n)`, pairwise coprime and positive; required roots
  `r_b²≡ac=n (P)` (all-squares at P) and `r_c²≡−ab=−P (n)` (from z); `r_a` is vacuous. Output `X²+PY²=nZ²`, `Z≠0`.
* Hilbert-90 step: `L=α⁻¹I`, `LL̄=B`, `J=B+L`, `LJ̄=J`, `JJ̄` principal, so `[I]=[J]²`. Correct.
* Sanity against ordinary genus theory: for an ordinary `p≡1 (4)` the class group of `ℤ[√−p]` is *not* 2-divisible,
  and the obstruction is exactly the genus character `n↦(n/p)`, which the all-squares hypothesis kills. The result is
  consistent with the classical picture, and the class of `(2,1+w)` then has to be infinitely 2-divisible; that is the
  source of the tower in §13.

**§13, dihedral quotient and ordinary invisibility.** Correct rel. BRAUER §7.
* The map to `ℤ₂⋊{±1}` is well defined and onto; its sign is `χ_{−P}`; first layer over S is `S(i)`; images of H and of
  `⟨τ⟩` are reflection subgroups of order 2, so the tower splits completely over E at 2 and at P.
* Split q: `λ=(β)J^m` from §12 (2-divisible ⇒ `2^j`-divisible); `C=cores(χ,β)` extends at every maximal other than
  (2),(P),(q) (β·γ^m a unit, étale character); the poles at P and 2 are filled by §10 because χ is trivial on the
  completed fibres; C splits at ∞; at q the residue is `χ_λ` (valuations 1 and 0 on the two factors, χ unramified).
* Ordinary q: **BRAUER §7 applicability, exact:** `L=ℚ`, `h=q`; the hypothesis "extends at every maximal of `R[1/q]`"
  is verified including the primes lying only under (q), which the note handles explicitly. The rational algebra is
  split at all `ℓ≠q` (now including 2) and at ∞, so at q; hence `χ_λ=0` for every m. Inert ordinary q: Frobenius is a
  reflection over K, so its square is trivial over E.
* The claim is exactly: complete splitting over S at 2, at P, and at every ordinary prime. Nothing is claimed at inert
  or split nonstandard q beyond the single-place residue statement, and the Limitation paragraph says so.

**§0 and §8 edits.** The Result and Label additions match what §§10–13 prove; the label correctly separates §§10–13
from §§5–9 (they use neither the tower lemma nor Chang, which I confirm). The STATUS delta does not mention §§10–13,
which is appropriate before review. The §8 scope sentence "fields used in §§2–8 … are ordinary" is now accurate, since
E in §12 is not an ordinary field.

### Concerns
* **D1 (dependency status; settle before use as input).** §§10–13 are only as good as BRAUER §§1,2,6,7 and HOLZER §3.
  These are same-wave internal notes. QUAD calls both pins "reviewed"; I have deliberately not read those reviews, and
  HOLZER's own §0 at the cited pin still reads "pending independent audit". The director should confirm the review
  verdicts at exactly `03abc1e43` and `467966872`, and the §0 label should name the two notes with pins and say
  "internal, z110" (at present it says "the z110 … inputs specified in §10"). What I can certify is that every use
  matches the stated hypotheses: BRAUER §1 injectivity for localisations (used for A, `R[1/(2N)]`, `R[1/(qN)]`,
  `R_(q)[1/q]`); BRAUER §7(1),(2) with `L=ℚ`, `h∈{2,q}` ordinary; HOLZER §3 as above. BRAUER §§2 and 6 enter only
  through §7.
* **D2 (external theorems to cite by name).** The open-subgroup Kurosh theorem for free pro-p products
  (Binz–Neukirch–Wenzel) and additivity of `H²` on free pro-p products; the residue formula for cyclic algebras over a
  complete DVR with unramified character; integral closure of a Prüfer domain is Prüfer; corestriction preserves
  Azumaya along finite étale maps and commutes with base change. All standard and correctly applied; the note lists
  them generically in §10.
* **D3 (steps I had to supply; no error).** (a) `G_k(2)=1` and roots of unity in k, behind "local group ℤ₂";
  (b) `−π` is the norm of `π^{1/m}`; (c) the primes under (2) in §11's use of §7(1); (d) lifting property ⇒ free
  product; (e) `I∩R` is principal and only one maximal of B lies over each of 2, P; (f) corestriction commutes with the
  specialisations used in §13.
* **D4 (reading of the result).** §§10–13 are consequences of a hypothesis not known to be consistent with U. They
  neither construct nor refute an all-squares prime, and the tower being split at all ordinary primes is not a
  contradiction over R (Pic B is not a finite group). The note says this; any STATUS wording should keep it.
* D5. §0 Review line: this report now covers §§10–13 at `fb32767b7`.

**Not covered in round 4:** the proofs of BRAUER §§1,2,6,7 and HOLZER §3; their reviews; Lean; literature for priority.

## Round 3 — clarification pin `6b4eaf5c7` (21:16–21:17 UTC, 15 Dec 2026)

**Coverage line.** Independent hand check of the whole delta from `20d55a6db` (one commit, 3 lines changed: §0 Review
line, one sentence of the tower-lemma statement, the Chang paragraph of §8). Nothing else in the note changed, so
rounds 1–2 stand for the rest. **Verdict at `6b4eaf5c74fc97118429c9f15b13c6cf11269acd`: ACCEPT.**

* **R1 resolved.** §8 now takes `q=2N∏_{3≤p≤√log N}p` as the modulus throughout. Checked again on the new text:
  `2N|q`, so `ℓ≡−1 (q)` gives `ℓ≡−1 (2N)`; `(−1,q)=1`; `log q=log N+O(√log N)`, so `q=N^{1+o(1)}` and
  `q^{12/5+o(1)}≤N^{49/20}` for large N; `max_{p|q}log p≤max(log 2,½ log log N)=o(log q)`, which is Chang's stated
  hypothesis; `log rad(q)=θ(√log N)≍√log N` (Chebyshev suffices), so the printed `log log rad(q)` of Theorem 10 is
  positive and growing; `ℓ≥q−1≥2N−1>M`. The stated reason for padding is accurate. The §0 "exact prime input"
  sentence and the §9 power-class corollary are unaffected.
* **R2 resolved** ("author's preprint" stated). **R3 resolved** ("Recall that `Ê(ℚ)={±1}`"). **R4 resolved**, with one
  caveat: the Review line now says "both through §9 at `20d55a6db`". I can vouch only for this report; I have not read
  the other one. After this round this report covers `6b4eaf5c7`, and the line may say so.
* **Residual, all non-blocking and unchanged:** priority and the Smith attribution unchecked; the tower lemma may follow
  from known weak-Leopoldt results (no priority claimed); STATUS §2 versus §1 placement; §1's ES link unaudited; internal
  inputs z79 §4, z84 §4, z83 §10 checked at statement level only; the proofs inside Chang's paper, its journal version,
  Wilmers' original and Lean are not covered.

## Round 2 — recheck at `20d55a6db` (21:05–21:11 UTC, 15 Dec 2026)

**What changed and what I checked**
* **§7 widened window** (`ℓ≡−1 (2N)`, `ℓ≤N^{49/20}`, no lower bound). Correct.
  * `M<N/3`: f is a genuine degree-2 rational function when `v²≠1` (numerator and denominator coprime since `1−v²≠0`),
    so fibres have size ≤2 and N inputs cannot land in ≤M values. Correct.
  * `M≥N/3`: with the unchanged `D=A=⌊√N⌋`, `B=⌊D/5⌋`, `C=⌊DN/(10M)⌋` and `M≤2N^{29/20}` I re-derived `C≫N^{1/20}`,
    `ABC>2D²` once `C≥11`, `AB≤N/5<M`, `A+BN<ℓ` (as `ℓ≥N²/3−1`), `A+BN+2CM≤A+2DN/5<DN`. The rest of the Stepanov
    argument does not depend on the window. The onset is now very large (`N^{1/20}≳220`); nothing effective is claimed.
  * Numerics (own script, `RQUAD2-scratch/s7b.py`): for `N=2,…,128`, **all** 188 primes `ℓ≡−1 (2N)`, `ℓ≤N^{49/20}`,
    all `w`: no exception. Below the lemma's range, so suggestive only.
* **§8 prime input: Chang Corollary 11 replaces GRH.** I read the archived source directly (lines 118–164, 3140–3340).
  * Statement as printed: "Assume q satisfies that log p = o(log q) for any p|q. If (a,q)=1, then there is a prime
    P≡a (mod q) such that P<q^{12/5+o(1)}." For `q=2N=2^{r+1}`, `a=−1` the hypothesis holds literally, and
    `(2N)^{12/5+o(1)}≤N^{49/20}` for large N. No squarefreeness is assumed; a possible Siegel zero is handled inside the
    proof (Heath-Brown case split), so there is no exceptional-zero caveat. `ℓ≥2N−1>M`. The deduction in §8 is correct.
  * **R1 (recommended fix, not blocking).** The corollary is derived from Theorem 10, whose printed region contains the
    factor `log log q′` with `q′=rad(q)`. At `q′=2` this is negative, so Theorem 10 *as printed* is vacuous for pure
    powers of 2. This looks like a misprint for `log log q` (Theorem 5 (0.3), Corollary 9 (8.2) and (8.5) all have
    `log log q`), and with (8.5) the proof does go through at `P=2`, but only with the borderline saving
    `x^{−cη}=(log q)^{−c}`. The note's fallback modulus `q̃=2N·∏_{3≤p≤√log N}p` avoids both points: `rad(q̃)→∞`,
    `log P≍log log q̃`, and Theorem 10 then gives `θ log q̃≥(log q̃)^{c}`. I checked the fallback: `(−1,q̃)=1`,
    `q̃=N^{1+o(1)}`, `ℓ≡−1 (q̃)` implies `ℓ≡−1 (2N)`, `ℓ<N^{12/5+o(1)}≤N^{49/20}`, `ℓ≥q̃−1>M`. **Make the padded modulus
    the primary route and say why** (one sentence); keep the direct `q=2N` reading as the remark.
  * R2 (minor). The archived file is the author's preprint PDF. Cite the journal version as well (J. Anal. Math., 2014,
    from my memory; not verifiable offline) or say "preprint". The internal audit cited in §8 was written for a different
    application (moduli with `log P≍log log q`); it supports the padded route, not the pure power of 2.
* **§9 nonstandard prime in IE₁.** Correct. `D=gcd(P−1,H!)≤H!` lies in the PA cut C; every ordinary prime divides `H!`
  in C; the largest prime divisor of D in C is prime in the model and divides `P−1`, so is ordinary; hence all prime
  divisors of `P−1` are bounded by it; §8 with M their product gives a divisor whose least divisor >1 (by `LE₁`) is a
  prime outside the set. The prime divides a because it is odd and prime in a Bézout domain. Wilmers' theorem is used as
  reported by D'Aquino 1997 (local OCR line 286: "any nonstandard model of IE₁ has a nonstandard initial segment which
  is a model of PA"); the original was not seen, and the note says "as reported". Fine.
* **§9 power-class version.** Correct. With exponents reduced below N the valuation argument still gives
  `v_q(s_r/s_{r+1}²)∈{0,1}`, so the tower relations, irreducibility, balance, dyadic triviality and §§6–7 apply to any
  window prime not dividing `P−1`.
* **§0 and scope edits.** Round-1 C1 is resolved (GRH removed; "b infinite" and "a infinite" now carry separate
  dependencies). Round-1 C2 is resolved (z79 §4, z84 §4, z83 §10 named in the label; "in IE₁ the transfer is
  unnecessary" added). The new §8 scope sentence (a U-consequence for each fixed M by completeness, not claimed `∀E₁`)
  is accurate. The tower-lemma hypothesis is now stated precisely; "In particular `Ê(ℚ)={±1}`" is a remark, not a
  consequence (R3, wording).
* R4. §0 "second review through §8" can now read "through §9 at `20d55a6db`".

**Still open from round 1 (unchanged, non-blocking):** priority and the Smith attribution unchecked (C3); the tower
lemma may follow from known weak-Leopoldt results, no priority claimed (C4); STATUS §2 versus §1 placement (C5); §1's
ES link unaudited (C6). My round-1 side remark on a wider Stepanov range is superseded by the author's own widening.

**Coverage, round 2.** Independent: the whole delta by hand; Chang's statement and its derivation chain read in the
archived source; Wilmers as reported in the local D'Aquino OCR; §7 numerics by my own script. Not covered: the proofs
inside Chang's paper, the published version of Chang, Wilmers' original, Lean, literature for priority.

---

# Round 1 — audit at `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` (§§0–8)

Reviewed pin: `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` (`notes/z110/QUAD.md`, 235 lines, §§0–8; the only path changed
since base `8167c131b`; ancestry verified; `git diff --check` clean; no scripts or data in the diff).
Audit window 20:51–21:02 UTC, 15 Dec 2026. Inputs opened: the pinned note; statements of
`notes/z83/IE1_DECIDER.md` §10, `notes/z84/IE1_ALGO.md` §4, `notes/z79/IE1_BASE.md` §4; the Smith OCR lines 260–268, 560;
`STATUS.md` grep for the GRH label convention.

## Verdict (round 1)
**ACCEPT, with two required scoping fixes (C1, C2) and no mathematical error found.** Every step of §§2–8 was
re-derived by hand from the statement, not just read; where the note is terse I reconstructed the missing lines and they
close (list in "Filled-in steps"). This is not a proof of ES and the note does not say it is. It is one reviewer's
paper check in about ten minutes of wall time: no Lean, no literature search, and the three internal inputs were checked for
*applicability of their statements*, not re-proved.

| § | claim | result of audit | confidence |
|---|---|---|---|
| 2 | transfer lemma (ordinary ideal `J`, `|A/J|≡n (h)`) | correct rel. z84 §4 LLL-in-U and Bézout | high |
| 3 | `U ⊢ n|Φ_m(z), (n,m)=1 ⇒ n≡1 (m)`, fixed m | correct | high |
| 4 | all-squares P: `P mod m` has odd order for all ordinary m; b infinite | correct, GRH-free | high |
| 5 | ray lemma (odd order of α modulo ordinary units) | correct | fairly high |
| 6 | tower lemma and its Consequence (no Leopoldt) | correct; no hidden Leopoldt or Galois assumption | fairly high |
| 7 | Stepanov lemma in `𝔽_{ℓ²}` | correct; small-N numerical falsification attempt found nothing | high |
| 8 | divisor of `P−1` coprime to M; a infinite | correct rel. §§2–7, z83 §10, and the GRH prime | high rel. inputs |

## What was attacked, and how
**§6 (main target).** Checked: (i) Kummer map `Ê(F_r) → H¹(G, ℤ₂(1)[X_r])` is injective (units that are `2^j`-th powers in
`F_r` are powers of units; left-exactness of lim), and the displayed cochain is a cocycle with G acting by `χ` times
permutation; (ii) dyadic triviality in `lim_k (O/2^k)^×{2}` is the same as triviality in `∏_{v|2} U_v^{(1)}`, hence
`ε_j` is a local `2^j`-th power and `d_r|D₂` is a coboundary at each level; lim¹ vanishes (finite groups);
(iii) `M_r^{D₂}=0`, so the normalisation is unique and the push-forwards are *equal*, not just cohomologous;
(iv) index set: conjugates of `A_r` are `ζ^i A_r`, restriction is reduction of i (uses `A_{r+1}²=t_rA_r` and compatible
ζ), action is `i ↦ κ(g)+χ(g)i` with κ compatible across levels; (v) cocycle identity for the measure gives
`c_m(gh)=c_m(g)+χ(g)Σ_k C(m,k)κ(g)^{m−k}χ(g)^k c_k(h)`, which reduces to the displayed formula exactly because *all*
lower moments vanish on *all* of G; (vi) `c₀=d₀=0` so `m≥1`; (vii) at odd ℓ: `c_m(φτφ⁻¹)=ℓ^{m+1}c_m(τ)` (computed from
the cocycle rule including `c_m(φ⁻¹)=−χ(φ)^{−(m+1)}c_m(φ)`) against `φτφ⁻¹=τ^ℓ` in tame inertia, so `c_m|I_ℓ=0` since
`m≥1`; (viii) the affine group `ℤ₂⋊ℤ₂×` is pro-2, a proper closed subgroup of a pro-2 group lies in an open index-2
subgroup, and none of `ℚ(i), ℚ(√2), ℚ(√−2)` splits at 2 (∞ allowed to ramify, correctly); so `ρ(G)=ρ(D₂)⊂{0}×ℤ₂×`;
(ix) moments determine a bounded `ℤ₂`-valued measure (Mahler; the note's Lucas argument is also fine).
Stress test tried: the argument never uses that `η_r` are units except through `c₀=0` and dyadic triviality, so it
"proves" the same for arbitrary norm-coherent classes in `F_r^×`-hat with trivial norm to ℚ. I tested this against
norm-coherent families of prime ideals over odd ℓ: Frobenius acts on `lim X_r=ℤ₂` by an affine map with one fixed
point, the only coherent integral divisor measures above ℓ are multiples of its Dirac mass, and these have `c₀≠0`.
No contradiction; the generalisation is consistent, and the role of `m≥1` (`ℓ^{m+1}≠ℓ`) is exactly right.
Consequence paragraph: the sets `C_r` of matching `η` are nonempty (§5, needs `r≥1`), closed, norm-stable (norm commutes
with reduction mod h of `O⊗R`), each element is dyadically trivial; `η₀:=N(η₁)` is dyadically trivial; compactness gives
a coherent sequence; tower lemma gives `1∈C_r`. Correct.

**§5.** Checked rank `d−1` argument for `S/αS=k`; injectivity of `A→k`; extension to L through quadratic steps;
(5.1) by localisation (T is f.g. projective over the possibly non-Noetherian S, so locally free; unit-entry argument is
valid in a local ring); size bound `|σ(d_I)|=O(P^{1/d})` and the *lower* bound on `|σ(α)|` from balance; ordinariness of
`c_I`; generation of D; `B'=λB` and `d'_I=N(λ)d_I`; `β∈F`, `(β)D=` determinant ideal of J', so `N_{L/F}J'=(β)`;
`β≡α mod hS` using invertibility of D; J' prime to h because `|det B'|≡±P` and P is a unit mod h; Artin map kills
relative norms; `Gal(L/F)≅Cl_h{2}`. Correct. The all-squares hypothesis is used only to embed L in k.

**§8.** Checked the `IE₁` proof of the alternative search (needs `LE₁`, i.e. `IE₁≡IU₁`; fine with parameters), that the
transferred sentence is `∀E₁` for fixed (M,N) with witnesses `≤b`, the valuation argument (`v_q(ρ)∈{0,1}` from the
exponent ranges), irreducibility of `X^N+a_r` from primality of P, `N(α_r)=P`, balance, the relative norm identity,
`α_r≡1 mod 2^k`, the passage to residue fields above ℓ, `ℓ∤P−1`, and the GRH estimate (main term `N^{5/4}` against error
`N^{9/8}log²N`). Also the final deduction for Smith's `a` (a divisor of `ab` coprime to the ordinary `a` divides b by
Bézout). Correct.

**§7.** Re-derived `f(u)=(u−v)/(u(1−vu))`, `f^M=1`, degree-`≤2t` multipliers of `Δ^t`, the count `D(A+D)` of conditions,
the Vandermonde bound `AB−1` at `v` and the need for `AB≤M`, the degree bound and all listed inequalities for
`M≍N^{5/4}`. The threshold "sufficiently large" is real (`ABC>2D²` needs roughly `N^{1/4}>200`) and is not quantified;
harmless. *Numerical falsification attempt* (independent code, scratch only, `RQUAD2-scratch/s7.py`): for
`N=4,…,64` and up to three primes `ℓ≡−1 (2N)` in `[N^{9/4},2N^{9/4}]` each (13 primes), every `w∈𝔽_ℓ×` has a root with
`1−x` zero or of even order (0 exceptions among all w). This is evidence at sizes below the lemma's range, not coverage.

**§§2–4.** Checked positivity of the norm via the real closure, `N(a)≥n`, the Gram–Schmidt sandwich, ordinariness of
`S_j`, the Smith-normal-form lift, sign via the commutant, the free action of `ζ_m`, and the Frobenius argument in §4.
Cross-check with Smith p. 429: he records `3|a` and `a≡0,3 (5)`; §4 gives `P≡1 (5)`, i.e. `5|a`, which is stronger and
consistent. The §2 "sign variant" is unused; I only checked it for plausibility.

## Required fixes (round 1; both resolved at `20d55a6db`)
* **C1 (label and STATUS-delta scoping).** Only §8 (the coprime divisor; `a` infinite) depends on GRH. §§2–7, the
  fixed-order theorem, and "b infinite" do not. The §0 label and the STATUS delta currently attach GRH to "both are
  infinite". Split them, and use the campaign's wording from `STATUS.md` ("rel. Lean-checked Dirichlet GRH, unrefereed;
  deduction not formalised", `notes/z84/LIT_SCOUT.md` §2) rather than bare "Dirichlet GRH". The exact hypothesis used is
  weaker and should be stated: for infinitely many r there is a prime `ℓ≡−1 (2^{r+1})` in `[2^{9r/4},2^{1+9r/4}]`.
* **C2 (internal inputs must be named in the label).** In U the result rests on three results with internal review only:
  z84 §4 (existence of an LLL basis in fixed rank, used in §§2–8), z79 §4 (Bézout by a rule application), z83 §10
  (`∀E₁` conservation, used for the §8 search). Their statements fit the uses made of them; I did not re-audit their
  proofs. "PROVED rel. the inputs below" should say that these are internal. For models of `IE₁` (Smith's own setting)
  conservation is not needed; only z84 §4 remains internal. Worth one sentence.

## Non-blocking concerns
* **C3 (priority and the Smith attribution).** The OCR matches the note's description of Smith's setting (`q=ab+1`,
  `Pow(2,b)`, "at least one of a, b must be infinite … both?"), and the note's reading of Q5.3 as a statement about
  `m−1=2^r s` is an interpretation, flagged as such. The original PDF and all later literature are unchecked, so
  "answers Smith's question" stays *priority unchecked* until a literature pass; AGENTS §3 asks for that before RECORD.
* **C4 (novelty of the tower lemma).** It is a weak-Leopoldt-type statement, and the Galois closure of the tower
  contains the cyclotomic `ℤ₂`-extension, where such vanishing is classical. It may be a corollary of known Iwasawa
  theory. The note claims no priority and invokes no Leopoldt theorem; both statements are accurate. Keep it so.
* **C5 (placement).** The delta proposes STATUS §2 (targets). A theorem belongs in §1 if promoted. Orchestrator's call.
* **C6 (§1 is not audited here).** The sentence that an all-squares prime in a U-model would refute `IE₁ ⊢ ES` leans on
  z108/z109; it is context, not used in §§2–8, and I did not check it.

## Filled-in steps (no error, but the note should say them)
1. §5: `T/J≅S/αS` *as S-modules* because the extension of `F→k` to L restricts to the canonical `S→S/αS`.
2. §5: J' is prime to h (needed for the Artin map), and `Gal(L/F)≅Cl_h{2}` is what turns "trivial Artin symbol" into
   "odd order".
3. §6: the displayed moment recursion holds only because the lower moments vanish identically on G; say so.
4. §6 Consequence: `η₀=N(η₁)` inherits dyadic triviality because norms commute with completion.
5. §8: the `IE₁` step is `LE₁` with the parameter b; the transferred sentence is `∀E₁` for each fixed (M,N).

## Reviewer's side remark (original, unverified, needs its own review if used)
The §7 count seems to need only `AB≤M`, `ABC>D(A+D)`, `A+BN+2CM<DN`, `A≤N`. With `A=D`, `B≈D/4`, `C≈9` these look
satisfiable whenever `M<cN²`, i.e. for any prime `ℓ≡−1 (2N)` up to about `cN³`, not just in the `N^{9/4}` window. If
that is right, §8 needs a Linnik exponent below 3 for moduli `2^k`, which is in the range of the unconditional
prime-power-modulus theorems (Gallagher 1972, already used in STATUS under "rel. Gallagher"), and GRH could be dropped.
I did not verify the literature statement or redo the inequalities with care. This is a lead, not a finding.

## Coverage statement
Independent: all of §§2–8 by hand; §7 numerics by my own script. Statement-level only: z83 §10, z84 §4, z79 §4.
Not covered: §1's ES link, the unused sign variant in depth, Smith's original PDF, any literature after 1993, Lean.
