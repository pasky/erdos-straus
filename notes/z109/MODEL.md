# MODEL — both signs by unimodular gluing, without a character

## 0. Checkpoint

Result: U proves K by rank-four gluing: the genus certificate at `d` forces both `t` and `−t` nonsquare at `n≡1 (4)`, hence ES at an odd prime supplies a quadratic nonresidue.            Label: PROVED rel. z83–84, z108 and van der Blij as specified below.
Scope: Signed discretely ordered rings satisfying U; no decision of ES in ℕ, its provability in IE₁ or unconditional nonresidue existence in U. No priority claim.
Review: cross-model, `data/z109/xreview/REVIEW_MODEL_OPUS.md` (R1 `26b31ec59`, §§1–5) and `REVIEW_MODEL_OPUS2.md` (R2 `4b5acd88e`, §6, §§2–3 and dependencies). Both accept the mathematics; priority, scope and triage edits at integration.
Triage: BARRIER-BROAD (logic screen)
STATUS delta: §2 item 4 — a U-model with every unit square at one odd prime would refute IE₁ provability of ES; none constructed.

Inputs at `022a2180d8`: `notes/z83/IE1_DECIDER.md` §10 (theory U and comparison with IE₁ and IE₁⁻); `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §§4–4.1 (Bézout, division, fixed-rank positive Gram LLL in U); `notes/z108/COMPLEX.md` §§2–2.1 (the ES-to-genus decoder). One ordinary lattice theorem: van der Blij's lemma, i.e. characteristic square equals signature modulo eight for a unimodular symmetric **integer** lattice. It is not being assumed for nonstandard rings. The proof of K (§6) needs only division and Bézout, positive Gram LLL in U, and van der Blij's lemma; z108 enters the ES application. No exponentiation or induction with an additional hypothesis is used.

**Prior work.** The characteristic-square method is classical (van der Blij/Milgram); compare the rank-three plumbing calculation for the ordinary ES sign in `BRAINSTORM/bsA_wu_rokhlin_sign.md`. Smith (NDJFL 1993, Thm 3.11) treats one direction of reciprocity in IE₁ with one standard prime; Jeřábek (MLQ 2010, Thm 5.7) proves reciprocity with counting principles. See `Z66_IE1.md` (especially the direction correction), `Z65_LOGIC2.md` and `data/z66/ie1/lit_idelta.md` §5 for these and related work of Cornaros, Berarducci–Intrigila and D'Aquino–Macintyre. The point here is a **universal exclusion** for variable, possibly nonstandard moduli in U without an extra counting principle. It is not full quadratic reciprocity or a solution of Smith's nonresidue question.

| Preflight (`FRONTIER.md` §4; `data/z58/screens/`) | Result |
|---|---|
| F1 odd squares | No unrestricted ES exclusion; the decoder allows a proper factor. The negative-square conclusion concerns a residue, not the input itself. |
| F2 numerator 8, including 131 and 241 | No solution asserted. The `4` in the relation below comes from the actual window, not a transfer law. |
| F3 composites | The decoder allows a proper factor rather than a prime conclusion. |
| F4 zeros of restricted counts | Neither `(★)` nor any restricted positive count is required; no C-parity restriction or hit inferred. |

This targets the logic screen §4.18, not a way around B2 in ℕ. In particular it works without a PID, PA scalars, any character or any condition on residue fields. The PID with prescribed genus in `COMPLEX` §9 is not a U-model construction.

## 1. Statement

Work in an arbitrary signed model R of U. Take positive `n,d,t,u`, n and d odd, with

```
                n+d=4tu,      (d,t)=1,      r² ≡ −t (d).        (G)
```

Then `(n,t)=1` too. Write `g=(n,d)`, `N=n/g`, `D=d/g`. The following tests have universal bounded-witness syntax (in fact they forbid finite open diagrams):

* **Rank three:** `−t` is not square modulo `n`.
* **Rank four (§6, superseding §4):** For `n≡1 (4)`, `t` is not square modulo `n`. No binary norm hypothesis. This is full K of `COMPLEX` §2.1 (the harmless extension to `n=1` says that even (G) is impossible there). Residue equalities here include modulus 1 in the usual vacuous sense. For syntax one can supply the gcd with a Bézout row and divisibility witnesses, all the roots or norm coordinates, and all quotient and parity witnesses as universally quantified purported data. A universal open exclusion needs no existential output.

## 2. Passing an ordinary signature test through U

**Lemma.** For each fixed ordinary rank, every symmetric integral matrix `A` over R of determinant `±1` is integrally congruent by a unimodular change to a matrix of **ordinary** integers. In particular for every characteristic vector w (meaning `wᵀAx ≡ xᵀAx (2)` on all x, equivalently on basis vectors),

```
                        wᵀAw ≡ signature(A) (8).
```

Signature uses the given order, computed over the ordered fraction field. The assertion is external, derived for every model, with the congruence usable as a first-order consequence by completeness.

**Proof.** Diagonalize by rational congruence over that field and take absolute values on the diagonal, pulling back to a positive metric `S` of determinant 1. Then `|xᵀAy|² ≤ S[x] S[y]` by Cauchy (the weighted sum-of-squares identity in diagonal coordinates works over the ordered field). Apply the z84 §4.1 Gram-LLL theorem at `δ=3/4` on the identity basis, which is independent, after clearing denominators of S by one positive factor. Removing that factor preserves the reduction conditions. For the resulting basis let `b_i` be its positive squared Gram–Schmidt lengths for S. Their product is 1, `b_{i+1}≥b_i/2`, and all size coefficients have absolute value at most `1/2`.

If `b_1≥1`, every `b_i` is bounded below by an ordinary positive rational, hence bounded above by another by the product. All basis vectors have bounded S-length, so the integral A-pairings are ordinary by discreteness. Otherwise the first basis vector v has `vᵀAv=0`, since its absolute value is at most `b_1<1`. It is primitive, and the pairing row with v in this basis is unimodular by the determinant. Its first entry is zero. On the remaining basis vectors change this row to `(1,0,…,0)` by successive two-entry Bézout changes: for `ax+by=h=(a,b)>0` the columns `(x,y), (−b/h,a/h)` suffice, skipping zero pairs. For the vector w now pairing to 1 subtract a multiple of v to make its square 0 or 1, by division by 2. Subtract from each remaining vector its pairing with w times v. This splits a standard plane of determinant `−1`; continue on the unimodular complement. All rank inductions here are ordinary finite arguments (rank zero trivial).

In the resulting basis reduce the characteristic vector modulo 8 coordinatewise. These are ordinary residues and give a characteristic vector for the ordinary matrix. Apply the classical lemma **only now**. Ordinary residues have their ordinary parity by discreteness. Signature agrees by Sylvester's law of inertia over the ordered field and rational diagonalization. This proves the claim. For rank three in §3 only the positive case is needed, with no rational change of metric or isotropic branch.

## 3. The negative letter

Since g is odd and coprime to t, `g|u`. Replace `n,d,u` by `N,D,u/g`, retaining the two purported square congruences by restriction. Thus assume `(n,d)=1` and reuse lower-case names. All arguments below use only oddness, not a prescribed ordering of the two classes modulo 4.

Suppose `−t` is square also modulo n. CRT gives `z²≡−t (nd)`. Take the positive binary Gram and the vector

```
                  B = [ 4t   n ],       v=(−n,4t),
                      [  n  nu ]
                  det B=nd,   Bv=(0,nd)ᵀ,   B[v]=4t nd.
```

Complete v to a basis `v,f` by `(n,4t)=1`. In `B ⊕ [nd]` use the new lattice basis

```
                   (v+2z e₃)/(nd),    f,    e₃.
```

Its pairings are integral: the first square is `4(t+z²)/(nd)` and the old pairings with its numerator are multiples of `nd`. The determinant of the basis change is `±1/(nd)`, giving Gram determinant 1. The old lattice is contained with odd multiplier `nd` sending the new lattice into the old.

Now `(u,0,1)` in the **old** coordinates is characteristic there: the residues of the pairing row are the diagonal residues. It remains characteristic on the new lattice by applying the test to `nd` times each vector and using oddness. Its square is

```
                  4tu²+nd ≡ 4tu + 4tu−n² ≡ 7 (8),
```

contradicting signature 3 by §2. This proves the first assertion.

## 4. First approach to the positive letter (superseded by §6)

Here impose the extra hypothesis that **any** of `D,−D` is a sum of two squares modulo `N`, or **any** of `N,−N` is a sum of two squares modulo `D`. Only the gcd normalization will be needed for §6.

Assume `n≡1 (4)` and suppose `t` is square modulo n instead. Then `−1` is square modulo g, by dividing the roots of `−t` and `t` there (t is a unit). This forces `g≡1 (4)`: for a root z take the positive unimodular binary Gram `[[g,z],[z,(1+z²)/g]]`. In the ordinary basis of §2 a positive unimodular binary lattice represents 1, by ordinary two-dimensional reduction (for a reduced basis with first square a and second ≥a, determinant ≥3a²/4). A norm-one vector and its perpendicular give an integral orthonormal basis by Bézout and unimodularity. Thus g is a sum of two squares and odd. Normalize by g exactly as in §3, retaining `n≡1 (4)` and `d≡3 (4)`. Choose `ε=+1` for the supplied norm modulo `m=n` and `ε=−1` for one modulo `m=d`; let `l` be the other modulus. Thus `ml=nd`. Choose `δ∈{1,−1}` and a,b such that

```
                 a²+b² ≡ −εδ l (m).
```

By the two supplied roots there are `r_m²≡εt (m)` and `r_l²≡−εt (l)`. Start with

```
                     B ⊕ [ε nd, δ m, δ m]     (diagonal last block).
```

Use CRT to choose `(α,β,γ)` congruent to `(2r_l,0,0)` modulo l and `(0,2r_m a,2r_m b)` modulo m. With v,f as before use the basis

```
       G=(v+αe₃+βe₄+γe₅)/(nd),    f,    H=(e₃−b e₄+a e₅)/m,    e₄, e₅.
```

The square of H is `(εl+δ(a²+b²))/m`. The square of G is

```
             [l(4t+εα²)+δ(β²+γ²)]/(m l²).
```

The numerator vanishes modulo m by `4tl+4δεt(−εδ l)=0` and modulo `l²` by `l|4t+εα²` and `l|β,γ`. The mutual pairing is `[εlα+δ(−bβ+aγ)]/(ml)`, integral by both residues. The other pairings are integral directly. The basis change has determinant `±1/(nd m)`, making the new Gram unimodular. The old lattice lies in this new one by the triangular formulas, and an odd multiplier `nd m` takes the new into the old.

The old characteristic vector `(u,0,1,1,1)` therefore stays characteristic. Its square `4tu²+εnd+2δm` differs by 4 modulo 8 from signature `2+ε+2δ`: for ε positive use §3 and `n≡1 (4)`; for ε negative use `4tu²−nd≡1 (8)` and `d≡3 (4)`. This contradicts §2, proving rank five. The class restriction is essential: `n=3,d=t=u=1` has both the genus root and the positive root, with the supplied norm modulo n.

## 5. What ES would force in U

By `COMPLEX` §§2–2.1, at an odd `n>1`, `n≡1 (4)`, an ES solution supplies either a proper factor of n or (G) with `t|x`, `d=4x−n`, where x is the smallest denominator. In brief, exit on proper gcds of denominators with n. With two multiples, divide their n-quotients by their gcd to obtain coprime a,b; take `t=ab`, `r=a` since `d|a+b`. With one multiple `nZ` write the other two as `ga,gb` with a,b coprime, `Z=abc`, `g=ck`; take `t=c`, `r≡n/(2k) (d)` using `(4ga−n)(4gb−n)=n²+4ck²`. These are the cited ring computations, before any use of signs. Thus **in U**, at such a prime an ES answer gives the explicit nonsquare unit `−t mod n` (`(n,t)=1`), without K. At `n≡3 (4)` the binary argument in §4 already makes `−1` a nonsquare. The assertion with the nonsquare output defined by a universal no-root condition is not called a `∀E₁` search; it is the exclusion for supplied data in §1 that has the required syntax.

A countermodel strategy is therefore to build a U-model with one odd prime having every unit a square. The `COMPLEX` §3 all-squares construction over its weaker base has not been shown to model U. Conversely a U proof of ES would in particular settle existence of a nonsquare at every odd prime in U. One cannot apply that implication to an arbitrary IE₁ consequence by conservation of the no-root search; one uses conservation of **ES itself**.

## 6. R2: full K, with no supplied norm

**Theorem (PROVED, same inputs).** Assume (G), `n≡1 (4)` and a purported square root of t modulo n. Here `d≡3 (4)` and `n+d=4tu`. No gcd normalization is needed: the two new basis vectors below are orthogonal, so the two divisibilities can be used separately even at shared factors. By inverting the two roots choose h,k with

```
                  th² ≡ 1 (n),          tk² ≡ −1 (d).
```

This works because t is a unit at both moduli. Take the symmetric Gram matrix

```
                     [ n   0     0    0 ]
                A =  [ 0  −d     0    0 ]
                     [ 0   0   −nt   −n ]
                     [ 0   0    −n  −4u ].
```

The last block has determinant `n(4tu−n)=nd` and is negative definite. Thus `det A=−(nd)²`, with signature `−2`. The point of this block is that it already absorbs **all** of t, even when t is even. Indeed `e₃` and `v=t e₄−e₃` are perpendicular with respective squares `−nt,−dt`, and `e₄=(e₃+v)/t`. No root or local hypothesis at a prime of t is needed.

Pass to the basis

```
               X=(e₁+h e₃)/n,   Y=(e₂+k v)/d,   e₃, e₄.
```

Its change determinant is `1/(nd)`. The first two vectors are orthogonal with integral squares `(1−th²)/n` and `−(1+tk²)/d`. Their pairings with `e₃,e₄` are `(-ht,−h)` and `(0,−k)`, respectively, since `Av=−d e₄`. Thus the new Gram is integral and unimodular. The old lattice is contained in the new one and `nd` times the new is contained in the old.

The vector `w=(1,1,0,t)` in the old coordinates is characteristic: its pairing row `(n,−d,−nt,−4ut)` agrees modulo 2 with the diagonal of A. As in §3 this persists by oddness of `nd`. But

```
              A[w] = n−d−4ut² ≡ n−d−4ut = −2d ≡ 2 (8)
```

contradicts signature `−2` by §2. This proves K. The supplied norms in §4 were artifacts of the first gluing, not additional information required for this exclusion.

**Scope.** By §3 and §6 the *same* letter in the cited decoder now has both signs nonsquare when `n≡1 (4)` and there is no factor exit. This is not a claim that the two signs represent distinct squareclasses. The universal exclusion (hence a consequence of U, IE₁⁻ and IE₁) requires neither a sign function nor a two-squareclass axiom. Supplying the bounded genus witnesses already suffices for the nonsquare conclusion, not for ES. We have not proved existence of those witnesses in U. Nor does K by itself eliminate an all-squares prime in a model of U: it says that such a prime would miss even (G).

No computational input. To replay the proof check the pairings and characteristic squares in §§3,6, with the binary normalization in §4; §2 is the only passage from the ordinary signature theorem.
