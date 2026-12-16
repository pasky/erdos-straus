# Which one-prime algebras give a genus certificate?

## 0. Result

Result: For a prime `P≡1 (4)`, **unbounded** (G) is equivalent to existence of a definite quaternion algebra extending as an Azumaya algebra off P, or of a positive integral ternary Gram matrix of determinant P isotropic at 2. One may require `d≪P^{4/3}`, and get the actual RISE cutoff `d≤2P` under a short-vector hypothesis.
Label: PROVED rel. the inputs below; no priority claim.
Scope: Signed U-models; in fact `IOpen` + Bézout + (Sep) + fixed-rank positive Gram LLL suffices. Not an existence theorem for these objects, not a proof of (G) ⇒ (G)ᵦ in general, not a decision on ES or IE₁. The quaternion is a division algebra at the **given** real closure.
Review: cross-model, `data/z111/xreview/REVIEW_ORDER.md` (coverage there).
Triage: METHOD-CX / BARRIER-SCOPED (logic interface)
STATUS delta: none; merge with genus screen.

Use z83 `IE1_DECIDER.md` §10 for U, z79 `IE1_BASE.md` §§4,8,12 for Bézout, separation and the unit-progression consequence, z84 `IE1_ALGO.md` §4.1 for rank-by-rank Gram LLL. Other inputs: z110 `HOLZER.md` §1 (box), `BRAUER.md` §§1–2 (division corner, triviality for quaternion classes and local patching), `QUAD.md` §10 (punctured local convention and pole filling). By inspection, the arguments used here require only the indicated smaller base (the z110 statements were for U): integer parts (Shepherdson), division and ordinary remainders for `IOpen`, Bézout, (Sep), Gram LLL and ordinary external algebra, not the all-squares hypothesis. Gram LLL with size coefficients at most `1/2` in absolute value and successive Gram–Schmidt squares at least half the preceding ones is enough, in ranks 2 (box), 3 (§5) and 4 (BRAUER for a quaternion division order; we do not need arbitrary degrees). Also use classical quaternion/Clifford algebra, finite étale splitting of Azumaya algebras, Hilbert symbols over ordinary local fields and Hensel lifting. The proofs are on paper; no author script. For independent numerical checks see the review report §C.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | The determinant is **prime**, and coprimality steps use this. No hit by local signs alone. |
| F2 numerator 8 | No positive solution law for 8 (including 131 and 241) or 4. |
| F3 composites | No equivalence asserted for 105, 4545 or other composites. |
| F4 restricted zeros | Genus data need not pay the tied divisor price; no assertion on a restricted menu. |

## 1. Statement

Let R be the signed ring as above, K its fraction field, and `P≡1 (4)` a positive prime. Use `a≪b` for `a≤C b` with an **absolute ordinary constant**, not a constant depending on the model. The following are equivalent:

1. **(G)**: there exist positive d,t,u in R with `P+d=4tu`, `(d,t)=1`, `−t` square modulo d (`d≡3 (4)` automatically). This is the first-side genus condition of z109 `MODEL.md` and z110 `RISE.md`, with quotient and Bézout witnesses implicit.
2. There is a positive definite integral symmetric ternary Gram matrix L of determinant P that has a primitive vector modulo 2 of norm `0 mod 4` (i.e. a vector mod 4 not all even). Here and below norm means **squared** length. Equivalently its ordinary dyadic specialization is isotropic over `ℚ₂`.
3. There is a quaternion algebra over K non-split over the given real closure that is the generic fibre of an Azumaya algebra over `R[1/P]`.
4. (G) with `d≪P^{4/3}`, `u≪P^{1/3}`.

Primality enters the reversals 3 ⇒ 2 and 2 ⇒ 1, not the forward construction of the lattice or the Clifford algebra (the one-place patch at 2 only uses that 2 remains prime). There is an absolute `δ>0`, possibly very small, such that if L in 2 has a nonzero vector of norm `≤δ P^{1/5}`, then (G) with `d≤2P` holds. This is the cutoff for `(G)ᵦ` in RISE, since we can reduce the root. No short-vector hypothesis is needed to make (G) into a polynomially bounded test. In particular for primes the **uncut** search has a `∃`-certificate using polynomial ranges even with the auxiliary equations written out: in 4, `t≤(P+d)/4`, and division bounds the representative of the root, its quotient, and both coefficients in a Bézout row. Likewise L in 2 can be taken with entries `≪P` by LLL (§5).

In U, `ES(P) ⇒ (G)ᵦ ⇒ (G)` by MODEL. Conversely a U-model with one such P and **no** algebra in 3 would refute IE₁ provability of ES. Notice the difference from a division algebra that *splits* at the given real place (compare (SR) in RISE §3). Nor is condition 3 merely a class of **exponent** two: it asks for degree two. We do not assume index equals exponent over K.

## 2. From the certificate to the algebra

For (G), write `r²+t=dj`. Use

```
                [ d   r   0 ]
            L = [ r   j   1 ].
                [ 0   1  4u ]
```

The leading minors are `d,t,P`, all positive, and the last vector gives the required test. This proves 1 ⇒ 2.

At 2 specialize by the ordinary remainder map `R→ℤ₂`. A primitive w of norm divisible by 4 admits y with `B(w,y)` odd and `Q(y)` even, where B is the pairing and `Q(y)=B(y,y)`. Indeed in the nonsingular odd-dimensional space mod 2 the characteristic vector representing the linear functional `Q mod 2` has odd norm: split off odd lines until the remainder is alternating of even dimension. Thus w is not that vector. Solve

```
         Q(w+2z y)/4 = Q(w)/4 + z B(w,y) + z² Q(y) = 0
```

by Hensel. This gives a primitive isotropic vector; conversely clear denominators and reduce to get the mod 4 test. We can split off an integral hyperbolic plane: take a dual vector of pairing one and even norm by the same linear observation, and subtract half its norm times the isotropic vector.

For 2 ⇒ 3 take the even Clifford algebra. It is definite at the given order; in a positive diagonal basis of entries a,b,c the symbol is `(-ab,-ac)`. It is Azumaya off `2P` (unimodular form, 2 invertible; diagonalize locally). At 2 it extends over `W=R_(2)[1/2]` by the same construction, and its specialization to `ℚ₂` splits since the ternary form is isotropic. The filling argument of QUAD §10 gives an Azumaya order over `R_(2)`. Gluing across this one prime gives 3. Details justifying the lattice gluing used here and below follow.

**One-prime patching.** In a Bézout localization B of R retaining a prime element q, each `B/q^e B` is the same as `B_(q)/q^e B_(q)` for ordinary `e≥1`: every element outside `(q)` is already invertible modulo these powers. Given a free lattice off q and a free lattice over `B_(q)` agreeing over `B_(q)[1/q]`, in the first basis the second lies between `q^e` and `q^{−e}` times the standard local lattice for some ordinary e. Pull the submodule between these two bounds back modulo `q^{2e}`. The result is finitely generated (lift the finite generators and include the lower bound), free by Bézout, and gives the prescribed modules. Multiplication and the Azumaya property when needed are local checks. This works over `R[1/P]` for q=2, with its localization at 2 unchanged.

## 3. From an algebra to a lattice

Assume 3. We can work with an Azumaya order in the division algebra itself (even a Brauer class extending would suffice for this step, by the division corner in BRAUER §1). On its pure quaternions, the reduced trace-zero subspace, take the reduced norm Q, positive definite for the given order. Its Gram determinant is a square in K: on a symbol basis of pure elements the diagonal is `−a,−b,ab`. Over `R[1/(2P)]` the trace-zero lattice is free and unimodular by the perfect reduced trace pairing and the orthogonal scalar summand.

At 2 the order is Azumaya over `R_(2)` and specializes to a split order over `ℤ₂`: over the finite residue field it splits, and a splitting lifts over `ℤ₂` by smoothness. The trace-zero module is free there and before specializing (the trace is onto by étale splitting). In matrix coordinates over `ℤ₂` the pure norm is `−x²−yz`. Restrict by `y≡z (2)`, an index-two submodule, giving the integral unimodular form `−x²−r²+s²` by `y=r+s, z=r−s`. Impose that same linear condition modulo 2 on the original local lattice. Its Gram matrix is integral since the polarized numerator is even on reduction, and unimodular by its specialized determinant. This choice only affects 2, not the order off 2.

At P, put `V=R_(P)` and `W_P=V[1/P]`. This is the punctured localization of QUAD §10, a valuation ring: the elements of V outside `⋂ P^j V` (ordinary j) are ordinary powers of P times V-units. In particular **every unit of `W_P`** is an ordinary signed-exponent power of P times a V-unit. Diagonalize the unimodular pure lattice over `W_P` (2 invertible; a unit diagonal value exists at each step), and scale its three basis vectors by powers of P so each entry is either a V-unit or P times a V-unit. This prescribes a V-lattice still agreeing over `W_P`. The determinant square condition gives zero or two entries of the second kind. With zero, the quaternion algebra extends over V by even Clifford of this unimodular pure form: its generic even Clifford algebra is the original quaternion, as is seen on the symbol basis above. This contradicts BRAUER §§1–2: the class would extend locally at **all** maximals and hence vanish, despite its real place. Consequently the three local valuations are `0,1,1`.

Patch these lattices as above (first at 2 over `R[1/P]`, then at P over R). The integral pure Gram matrix has determinant `P²`: no other maximal support, the unit ambiguity is ±1, and positivity fixes it. More explicitly its determinant divided by `P²` is a unit at every maximal, hence a global unit. On the dual lattice use the form **P times** Q. This is integral even at P by the diagonal valuations, its determinant is `P³/P²=P`, and it is isotropic at 2 since the pure space there was split. This proves 3 ⇒ 2.

## 4. A quantitative primitive lift

Here is the arithmetic step. A coefficient merely coprime **modulo m** is not a primitive pair in R, and simply assuming a bounded number of lifts suffice would give a false ordinary assertion.

**Lemma.** For `m>0`, `(A,B,m)=1` and `1≤T≤m` in the ordered real closure, there is a coprime pair in R satisfying

```
              X≡A, Y≡B mod m,         |X|≪m T,    |Y|≪m²/T.            (6)
```

*Proof.* The kernel of `(s,t)↦sA+tB mod m` has a basis of determinant ±m (use Bézout on A,B, then the common gcd is a unit modulo m; `m=1` is immediate). By the box lemma HOLZER §1 it contains a nonzero pair with `|s|≤m/T, |t|≤T`. Let `g=gcd(s,t)>0`, `s'=s/g,t'=t/g`. Complete this row to a determinant-one matrix with second row `(u,v)`. If both entries are nonzero choose `|u|≤|s'|, |v|≤2|t'|` by reduction of the row. For a zero entry use the signed coordinate completion.

Take `1≤h≤m`, `0≤l<m` representing the two entries of this matrix applied to `(A,B)ᵀ` modulo m. Now `m|gh`; write `h=m e/g₀`, `g₀=(m,g)`, `1≤e≤g₀`, so `e|h`. As `(h,l,m)=1`, also `(l,m,e)=1`. By unit progressions (z79 §12), choose `0≤j<e` so `(l+mj,e)=1`, with `j=0` allowed at e=1. The pair `h,l+mj` is primitive since `h|me` and `(h,l+mj,m)=1`. Invert the matrix. The bound `l+mj<mg` cancels the division by g on the first row, giving (6). In the coordinate cases h itself is at most m, and the other entry costs at most m times the absolute value of the nonzero original row entry. Furthermore for `1<m<P` we can obtain **two** pairs satisfying (6) that are independent modulo P: also take `j+e` in place of j. Coprimality is unchanged, and the determinant is `hme` up to sign, nonzero modulo P. ∎

## 5. From a lattice to a certificate

Take an LLL basis `x,y,z` of L, their norms `a,b,c`, respectively. We may interchange the last two to have `b≤c`. The usual fixed-rank bounds give

```
            1≤a≪b≤c,        abc ≍ P,         a≪Q(v)  (v≠0).            (7)
```

Indeed the Gram–Schmidt squares multiply to P, successive squares are at least half the preceding ones, and the size coefficients are at most `1/2` in absolute value. Use the last nonzero basis coefficient of v before the interchange for the last bound. Thus `a≪P^{1/3}`. All entries of this Gram matrix are `≪P` in absolute value.

**Dyadic adjustment.** We will use the following two changes of lattice, separately. In either case the new lattice lies between `4L` and `L/4`, with the same determinant and form on the rational space. In statements about modules we use L also for the lattice itself.

* (i) We may make `w=2x` primitive.
* (ii) Given the coordinate functional n vanishing on x and y and taking z to 1, we may make `2n` primitive integral on the new lattice and nonzero mod 2 on a vector of norm 0 mod 4.

Indeed at 2 the specialized unimodular lattice splits as a hyperbolic plane on e,f with `B(e,f)=1`, and a line on h of unit norm b₀ (§2). The isotropic vectors `e,f,e+2h−2b₀ f` span a submodule containing twice the lattice. For either primitive functional `B(x,·)` or n, choose one of those isotropic vectors u on which the functional has valuation `r=0` or 1. Complete u to such a hyperbolic basis `u,v,h'` as in §2. Use the new dyadic basis

```
                   u/2^{r+1},     2^{r+1} v,      h'.
```

In (i) the coefficient of `2x` at the second basis vector is a unit and the others are integral. In (ii) `2n` is integral and takes a unit value on the first isotropic vector. This is a finite congruence change: prescribe the indicated submodule of `(L/4)/(4L)` via the ordinary remainders mod 16. The preimage has a basis given by **ordinary rational** coordinates in the old basis, applying a basis change of the ordinary preimage over ℤ (the same congruences define it over R by division). It has unchanged determinant since the index ratio at 2 is 1 and there is no change at odd primes. Integrality of all pairings follows by the checked dyadic divisibilities of the numerators. The stated norm and primitivity tests transfer: at 2 they use just ordinary residues, and off 2 primitivity of `2x` or `2n` is automatic. There are only finitely many possible preimages. Thus in (i) we can complete w to a basis `U,V,w` with `Q(U)≪b`, `Q(V)≪c`: first choose a lift U of a generator along the y-axis of the projected lattice modulo x and then V completing this projected basis, all in bounded ordinary coordinates. In (ii) the kernel of `2n` has a basis X,Y in the x,y-plane with `Q(X)≪a`, `Q(Y)≪b` by the same triangular choice.

**Main construction.** Use (i) and write `m=Q(w)=4a`. For P above an ordinary constant we have `m<P`, so w has primitive pairing row: the adjugate shows that its content divides P and it also divides m. Put `f=B(w,U)`, `g=B(w,V)`. By (6) take a coprime pair `X≡−g, Y≡f mod m`. Then

```
                 v=XU+YV−((Xf+Yg)/m) w
```

is integral and perpendicular to w. Choose `l=l₁ U+l₂ V` with `Xl₂−Yl₁=−1`. This gives a basis `v,l,w`, and `B(w,l)≡1 (m)`, so by adding a multiple of w to l we can make this pairing 1. The Gram matrix now has the shape of §2. Set `d=Q(v)`, `t=dQ(l)−B(v,l)²>0`, `u=a`; we have `P+d=mt`, `−t` square mod d and `(d,t)=1` provided `t` is not a multiple of P. To check this last point, if `P|d,t` then `P|B(v,l)` by primality, and the **whole pairing row of v** is divisible by P. But the two choices at the end of §4 give independent v modulo P by projection onto the U,V coordinates. The radical modulo P has dimension exactly one: the determinant is P and not divisible by `P²`, so two independent radical vectors are impossible (lift an invertible basis change mod P and expand the determinant). Use a nonradical choice. This proves coprimality.

Since v is an orthogonal projection, we have

```
         d ≪ m² T² b + (m⁴/T²)c.                                       (8)
```

Take `T=√m (c/b)^{1/4}` capped at m. In the uncapped case `d≪a³√(bc)≪ a^{5/2}√P ≪ P^{4/3}`. In the capped case `d≪m²c ≪ P` by (7). This proves 4 for P above an ordinary constant. For the bounded range take an ordinary prime `d≡3 (4)` which is a nonresidue mod P (Dirichlet and CRT). Then `−P` is square mod d by ordinary reciprocity. Take `u=1`, `t=(P+d)/4`, and increase the absolute constants over finitely many P. The implication 4 ⇒ 1 is immediate.

## 6. The actual cutoff under a short-vector hypothesis

In the uncapped case we already have `d/P≪(a⁵/P)^{1/2}`. In the capped case `d/P≪a/b`. For the latter we give an alternative construction, useful when the first two vectors are both short. In fact it works for all large P.

Use the lattice (ii). Write U,V for the basis there of the kernel of `2n`, so `Q(U)≪a`, `Q(V)≪b`. Complete by a w with `(2n)(w)=1`, `Q(w)≡0 (4)`. Indeed in the dyadic lattice there is an isotropic vector with unit functional value; scale to value 1 and lift its two free coefficients mod 4 in any basis completing U,V. Write

```
              A=Q(U),   C=B(U,V),    D=Q(V),    t=AD−C².
```

Then `1≤t≪ab≪P^{2/3}`, so `t<P` for large P. Let `γ=(A,C)`. By adding `4sU+4rV` to w we may arrange `1≤f=B(w,U)≤4γ`. Keeping f fixed we may vary `g=B(w,V)` by multiples of `4t/γ` (use the direction `4(−C U+A V)/γ`). Since

```
              P=Q(w)t−(A g²−2C f g+D f²),
```

we have `(f,g,4t)=1`: a common divisor divides `4P` and cannot have a factor 2 because `Q(w)≡0 (4)` and P is odd; `t<P`. Reduce g modulo `4t/γ` and use the unit-progression lemma with modulus f (or just reduce g when `f=1`). This gives `(f,g)=1` and `|g|≪(t/γ) f≪t`.

Now `v=gU−fV` and a linear combination l of U,V with `B(w,l)=1` form a basis of the plane. Again `v,l,w` give the matrix of §2 with the same t, and `(d,t)=1` by `t<P`. This supplies

```
           d=Q(v)≪ a t² + b a² ≪ a³ b²,      d/P ≪ (b/a)² a⁵/P.
```

Hence in the capped case the smaller d from the two constructions gives `d/P≪min(a/b,(b/a)² a⁵/P)≤(a⁵/P)^{1/3}` up to an absolute constant. By (7), `a≪δ P^{1/5}` whenever the short-vector hypothesis holds, so choosing δ sufficiently small proves the stated cutoff in both cases (and can make the hypothesis empty for the bounded P). This is only a sufficient condition.

**Open gap.** The universal LLL bound in (7) gives exponent `1/3`, not `1/5`. Neither the dyadic changes above nor the primitive lift in §4 give a P-dependent saving in that exponent here. In the other direction, a witness for ES supplies 1, but the existence of the lattice, even with the short-vector saving, has not been shown to produce an actual ES triple.
