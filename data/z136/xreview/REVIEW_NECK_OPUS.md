# Hostile cross-lab review: z136 NECK (Opus 5.5 on Astra work)

Target: `166fb9aea:notes/z136/NECK.md` (diff `fe0055107..166fb9aea` touches only this file; there are no scripts or data).
Reviewer: Opus 5.5 side agent z136-rneck. Internal review only.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–7. All the fixes below are about form, clarity or label wording, and none is a blocker. No proof of ES is CLAIMED: the note is a scoped method barrier on soluble primes (★ is forced by π in §6).
**Triage:** BARRIER-SCOPED, as proposed. It merits one FRONTIER §6 line ("half supply leaves a sharp 1/8 overdraw, even against arbitrary signed words; the linked labels through K·b miss simultaneously"). STATUS delta none, agreed.

## 1. What was checked line by line (by hand)

**§1 (payment and (1)).**
* Split identity: `(Ry−Z)(Rt−Z)=Z²`. The converse `B(w)|Z` (via `d'|g`) checked. The congruence `w≡−1` uses `gcd(Z,R)=1` on all three faces, which holds.
* (1): `w=4μP/L≡64P≡−1` via `16L≡μ`. `B(w)|Z ⇔ P|L²`, valuation by valuation, including at 2 (lower side automatic) and at p (`p∤C`).
* The `2m+1` generalisation with `μ^{j−m}≡1`, and the `R=gh, h|g` correction rule `Σa_i≡0 (h)` (`g²≡0 mod gh`), checked. The height formula `h/(a_i,h)` checked.
* Overdraw at l is `(v_l P−2v_l L)₊`, including at 2. The bound `(x+y+z−2)₊≤xyz` holds because the difference equals `ab+bc+ca−abc≥0` with `a=1−x` etc. Under independence, multilinearity gives (2) and the `Ω(L)/8` and `L^{1/8}` corollaries.
* Same-law `Ω(L)≥14`: the slot randomisation gives marginal exactly 1/2, and the support is 3-wise intersecting by pigeonhole. This gives `|A∩B|≥2`, with `=2` killed by `C=A`, then `|A|≥6`, with `=6` killed by `B=A`, so `|A|≥7` and `Ω≥14`. Correct, and consistent with AXLE §3 rigidity (≤6 forces a fixed slot). Sharpness of 14 is not claimed and not checked.

**§2 (statement).**
* The labels with `(p/R)=−1` are exactly `R=bd`, `d≡1 (4)`, `d≤K`. This uses that b is the only nonresidue through `Kb` (arranged in §5/§6) and that `b²>Kb`.
* `R=bd≡−1 (16)` ⇔ both rows have `16|C`; it is the same class for X and Y.
* `(−1±3b)³≡−1 (9b)` for any b, and `≢−1`. So the cubic fibre plus §1 gives `≤Ω/8`, against `≥(1/8−ε)Ω`: the sharpness holds.
* Variant: `−h^{−2} mod 16 ∈ {7,15}`, consistent with §5's `b₀`.

**§3 (array).**
* Order six with `b≡7 (24)` ⇒ `p^{(b−1)/2}=p³=−1`, so b is the least nonresidue by reciprocity.
* Consistency `z^n=μ^k=1` (`6φ(d)|k`). Swap moves adjust two rows inversely, so axis-product consistency is the only constraint.
* Lattice: the span is `{Σ_i y_{zi}=kc ∀z}`, and the coordinate projection is an isomorphism, so integral functionals have the integral form (4).
* Generic choice: the relation-twist invariance gives `Pr≤|v|/(b−1)`. There are boundedly many monomials, all fixed before b; the small parts are b-independent because `b≡1` mod high odd powers and `b≡b₀` mod `2^e`.
* Median normalisation gives spread `=Σ|t|`. (5) re-derived.
* The sixth power plus the finite positive set forces `A₀=2^{4u+2T}`.
* `p^{j+u}=±1 ⇔ j+u=0` (order six), so T is odd, there is one coefficient `±1`, and `w≡z^{±1}≢−1`.
* Fibre: rows (X, `u=0`) and complements (Y, `u=1`), with `A₀=4`. Half use, including self-inverse z.

**§4 (1/8).**
* `Pr(split)=k/(2k−1)>1/2`. The Markov-type bound `(s/2−15)/(s−15)` is increasing in s.
* The fair-orientation symmetry and the Sperner/LYM antichain bound hold.
* The constant `(35/85)(1−3·C(16,8)/2¹⁶)=0.16918>1/8` was replayed exactly.
* The `s<100` branch is fine. It needs "equal sorted pair ⇒ both 0", which follows from median normalisation (see fix F6).
* The max/min pattern differs by `≥3`.
* The exponent cutoff `Σ|exp|≤Ω(Z)+E(w)` holds. Overdraw is `≥1` per planted column with `|e|≥2`.

**§5.**
* Order six ⇒ `−p, −1/p` are the primitive cube roots, and exactly one row is activated.
* Static S: the Jacobi argument holds (`(l/R)=(−R/l)=1`, and 2 needs `R≡7 (8)`). At `R=bd` the p-letter is forced by size. `b|a³−c³` holds, with both counting branches at `Q^{3/4+o(1)}`.
* Exclusions: `r>Q^.99`, the smooth part (Rankin, `Y^{1−σ}=√log Q`) and `P⁺(r)` checked.
* (7) j=1: `α²+αs+s²<b` checked.
* (7) j=2: divisibility by `br`, `Δ>0` by AM–GM, and the completed-square identity. The identity was replayed symbolically on random integers (`lhs−rhs=−4βΔ·E`, where E is the defining equation). Pell counting `Q^{o(1)}` per `(α,β,m)` checked.
* (8): the elimination via `C≡μ`. On Y, `i=0` is automatic. The `i=0` branch is killed by size or (7); the `i≠0` branch is killed mod `P⁺(r)` with `≤2` roots per equation.
* Remaining rows: the F primes are positive, the total is positive, so V is positive. Unused forced rows: sixth power, with `|i|≤2` versus order six.

**§6.**
* Pins: the determinants `R−R'` and `1−RR'` are `<P`, `<l` off W.
* ★ from `p≡−1 (π)`: `4BC−1−B=Bπ−1=p` checked. Square units are plentiful for `q>A≥8K`. Lifting at `b²` keeps the activated valuation at one.
* Lower sieve: dimension `m+1`, BV at `X^{1/4}`, prime-square removal `O(X^{1−δ}+√X)`.
* Nonconstant exclusion: one class of t mod u, upper sieve on `m+1` forms. `O(1)^{ω(R)}` classes for `x^a=c`. Brun–Titchmarsh from `X^δ` with R fixed. The number of tests is b-independent apart from the `(log Q)^A` small parts.
* The quantifier order `K,ε,N → δ → n → Q(b) → W → X` is consistent.

**§7.**
* Admissibility: off W, `l>10(Kb+1)²>#forms`, and all forms are units at W.
* For the additional labels, every removed prime is a W-prime with `(p/q)=1`. So all letters are positive and every face misses.
* "Not above Kb" is correctly scoped.

## 2. Independent replays

These ran in scratch `/tmp/tmp.ZCERZnltyQ`, under `uv`, `ulimit -v 1e6` and timeout 45 s. Each was one process, under 10 s.
* The grid check of `(x+y+z−2)₊≤xyz` passed.
* The exact constant: 0.169177 > 1/8.
* (7) identity: 1000 random integer tuples.
* Order-six ⇒ nonresidue, and `−p` a primitive cube root, for `b=103, 199, 631, 1063`. `(−1±3b)³≡−1 mod 9b` checked.
* §4 adversarial: exact `P(e∉[−1,1])` over uniform k-subsets on 1–3 axes, with sparse random coefficients and all u. The worst case at n=12 was 1/11, and at n=16 it was 1/10. In both cases the worst is exactly the same-axis three-ones pattern `k(k−1)(k−2)/(n(n−1)(n−2))→1/8`, i.e. the (1) word. No pattern fell below it, so `1/8−O(1/n)` is consistent and sharp.

## 3. Not checked
* The full analytic rigour of the sieve steps in §6. I only checked the structure, the dimensions, the quantifier order, and the W-uniformity as stated.
* The Pell/ideal counting constants beyond the outline.
* No toy instance of the §3 array was built (it is astronomically large: `binom(n,n/2)^{φ(d)−1}` columns, and b must be generic).
* The ★ definition and the F1–F4 screen references, beyond a grep of FRONTIER; the VEER §6 and AXLE §§2–3 dependencies, beyond reading the cited passages.
* Priority, and whether `Ω≥14` is sharp.

## 4. Required fixes (form/clarity; non-blocking)
* **F1 §0 Result.** Define "first-layer" and "linked" (`b|(R+1)(p+R)(pR+1)`) and "cubic fibre" (`z³≡−1`). Say that the sharpness is asymptotic, `(1/8−ε)`.
* **F2 §0 Label.** Write "PROVED (internal; §§5–6 analytic steps at outline level)". Update the Review line to point to this file.
* **F3 §2 dyadic.** The theorem hard-codes `b≡7 (16)` and `d≡9 (16)`, then says "We use that formulation below" for the variant, and §5 allows `b₀=15`. State the theorem once with `d≡−b^{−1} (16)` (resp. 9 when `b≡7`), or move the variant into a remark.
* **F4 §2.** The sentence "negative Jacobi sign, hence the corresponding labels have negative sign at p by reciprocity" is garbled. Replace it with: `(−1±3b)³≡−1 mod 9b`, so the uniform law on that fibre is i.i.d. half-supply for (1), and §1 gives `≤Ω/8`.
* **F5 notation.** Several symbols are overloaded:
  * A: tuples vs. the bound `40K+100`;
  * u: ★, (4), static S, tail;
  * m: `2m+1`, number of rows, (7);
  * η: §5 tail exponent vs. §6 sieve exponent;
  * X: face vs. size;
  * N: fibre size vs. norm;
  * B, C: ★ vs. `B(w)`, face C.

  Rename them.
* **F6 §4.** Say explicitly that the pairing is sorted after median normalisation, so an equal pair is `(0,0)`. This is what gives "≤198 nonzero".
* **F7 §3.** "If e takes only values in [−1,1]" should say "on every tuple". Add that hits satisfy this because every tuple has a free copy that is a valuation-one prime.
* **F8 §1.** "Even `4B(4/w)|Z` … funding repeated root 2" should get one line of explanation or a pointer to AXLE §2's reserve `M`.
* **F9 §6.** State that both the lower-sieve and the upper-sieve constants are uniform in W (as asserted, depending only on K and δ). This uniformity is what makes `o_Q(U)` beat `≫_K U`.
* **F10.** Define ★, or link to it, where it is first used (§2).

## 5. Challenges / debate
* The barrier is strong but narrow. It shows that marginal half-supply cannot be rounded below a 1/8 overdraw. It says nothing about non-marginal (correlated) supply at an arbitrary prescribed p. The note's own "gap" paragraph states this correctly; keep it in the FRONTIER line.
* The construction relies essentially on p having order six mod b and on a b-generic residue choice. So it does not refute the half-supply heuristics for p ranging over 𝔐-type classes with other orders. The scope wording ("selected soluble primes") covers this.
