# SPRING — a bounded-length island for **both** signs

## §0

Result: For arbitrarily large **fixed** prime least nonresidues `q≡11 (20)` selected as in §4 (asymptotic, with exceptions; no explicit q certified), there are ★-soluble primes `p≡1 (840)` tending to infinity on which, at signed rational height `≤(log p)^c` for any preassigned `0<c<5/3`, all HJ labels of length ≤4 are reductions of one fixed finite set; its negative part consists of exactly **eight** rationals, all length four (§§1–5). This obstructs monitored walks for unlimited time, including sign changes, yet on the **same primes** a single sign-preserving rescaling by an actual divisor takes each of `2q,3q` directly to a length-three exit (§5). A converse for bounded-height confinement after arbitrary one-step rescalings on this profile is in §6.

Label: **PROVED rel.** quadratic reciprocity, the divisor bound, quadratic ideal factorization and unit theorem, fixed-AP PNT, and [z79 WILD_ES §§8,9.2–3](../z79/WILD_ES.md) (internal, cross-reviewed, unrefereed; finite local-lemma/energy minorant, clean scales via Landau–Page, classical Dirichlet zero-free region, Montgomery density and the smoothed explicit formula). The one-digit norm argument adapts [z126 WILD §3](../z126/WILD.md). No computation or prime-tuples input for this result.

Extensions (separate sequences allowed): **CONDITIONAL on HU** of §1, simultaneous for every fixed length ceiling and every fixed power of log p. **CONDITIONAL on qualitative affine Dickson**, a related finite-set obstruction allowing all divisors of affine forms, in particular unrestricted multipliers in the rescaling moves of [Z68_SIGN §2](../../Z68_SIGN.md) including their reverses, still in both signs. With Dickson alone ceiling four; with HU too every fixed ceiling (§6). The one-step equivalence at the start of §6 is elementary, with neither hypothesis. No power-log range claimed for the Dickson extension. The extra arbitrary-completion exclusion in §6 requires a further selection of q and π and uses also [z126 WILD §§2–5](../z126/WILD.md) (internal, unrefereed digit lemma, including Z66_UCOVER, Elsholtz–Tao counting, the divisor bound and quadratic ideal estimates), Elsholtz–Tao Prop. 1.9 in the form of [Cited Theorem ET19](../../paper/es-coverings-note.tex), and Dirichlet.

Scope: The target is a negative HJ label of length ≤3, sufficient for ordinary ES. The obstructions apply to the searches stated, not arbitrary height jumps, unrestricted unmonitored computation, or other ES exits. The primes are selected, not arbitrary. **No proof or disproof of ES.** No priority claim.

Review: Two independent hostile cross-lab Opus reviews of `7ebb6db1c`, both **ACCEPT-WITH-FIXES**. [A](../../data/z136/xreview/REVIEW_SPRING_OPUS.md) `d80728572` checked §§1–5, the main §6 steps and polynomial-h argument, not the detailed reverse move or the rest of the completion exclusion; replayed three prime windows and escapes and the §4.2 tuple census for `q<20800`. [B](../../data/z136/xreview/REVIEW_SPRING_OPUSB.md) `d09b163f2` checked §§2–6 including the reverse move (completion exclusion: logic only), with numerical §1 exit, §2 length, level-one mark and escape checks. Both checked the z79 interface, not its proofs; neither reverified HU, the z126 digit lemma or ET19. Corrections below, including §4.2, not separately audited.

Triage: BARRIER-SCOPED.

Proposed FRONTIER §6 (merge with monitored-walk limitations): z136 [SPRING](SPRING.md) §§1–5, PROVED rel. §0: at selected soluble primes both signs through HJ length four and signed height `(log p)^c`, `0<c<5/3`, stay in a fixed finite set with no negative short exit, yet one actual divisor rescaling exits; §6 traps unrestricted rescalings on separate primes CONDITIONAL on affine Dickson (each fixed length ceiling additionally on HU).

STATUS delta: none.

## 1. Exit and statements

Let `p≡1 (840)` be prime. A label `a∈{1,…,p−1}` has sign `(a/p)`, length `r(p/a)` in the ceiling continued fraction (HJ, digits ≥2), and **signed rational height**

    min max(|U|,V),   U/V≡a mod p,  U∈ℤ, V>0, (U,V)=1, p∤V.

A negative label of length ≤3 suffices. At length two it gives a negative divisor of `p+1`; at length three `p=tuv−u−v`, and one of `u,v,t,tu−1,tv−1` is divisible by four; use [DEDEKIND_ES §4](../../DEDEKIND_ES.md). This uses all five slots, not a particular family. In particular no passage to eight is valid. Write ★ for `p=4duv−u−v`, with denominators `duv,pdu,pdv`.

**Theorem A.** For every sufficiently large prime `q≡11 (20)` outside the §4 level-one exceptional set (`O(X^{.98+o(1)})` exceptions in `(X,2X]`), and each fixed `0<c<5/3`, there are primes p as above with least positive quadratic nonresidue q, tending to infinity, satisfying ★, with the following property. The labels of length ≤4 of signed rational height `≤(log p)^c` are exactly the reductions of a finite set `S₄` of positive rationals independent of p. Each keeps its length and sign along the sequence. Its negative members are exactly

    2q,  3q,  2q/5,  3q/5   and their reciprocals,                    (1)

all of length four. In particular **every** short negative exit has height greater than the cutoff, even though length four is attained already at `2q`. Nevertheless each of `2q,3q` has a sign-preserving rescaling by a divisor of its first digit to a negative word of length three. The sequences below in B can have this property too.

**HU** denotes the all-numerators bound `∑_{m≤jN} f_j(m,N) ≪_{j,ε} N^ε` for every fixed j, ε>0, counting positive j-term Egyptian expansions of `m/N`. See [z108 HU §4](../z108/HU.md) (conditional on rational truncated Vojta and Hu's unrefereed deduction; see STATUS §1B on external check scope).

**Theorem B (conditional on HU).** For the same q one can take a single sequence with the finite-set property simultaneously for each fixed length ceiling L and each fixed height exponent `c>0`, with nested sets `S_L` depending only on L and the chosen profile. For each fixed L,c the assertion holds eventually. The description (1) at four is unchanged.

**Walk consequence.** Allow labels of **either sign** up to the stated length ceiling, and arbitrarily many transitions. Start with **all** such labels through the height cutoff. If every transition from the fixed set, including all possible pooling of its labels, has signed rational height within the cutoff, no walk reaches the exit. For example in A one may take ratios of arbitrary integral polynomials in all currently learned labels, of total degree `o(log log p)` and coefficient ℓ¹ norms `≤(log p)^b`, `0≤b<c`, evaluating in the field with nonzero denominator. Indeed on a fixed list of rationals one can clear denominators by a fixed integer to the power of the degree, so the resulting height is `≤C^degree (log p)^b`. In B one may take `O(log log p)` degree and any fixed b, enlarging the cutoff power. This permits signed additions, divisions and bounded-complexity batches between length checks, not just positive ratio splices. One can also supply all record coordinates of the admitted labels: they are prefix or suffix continuants, hence reduce to fixed rationals by the affine observation in §6 (no Dickson needed for that observation). Feeding back arbitrary raw intermediate field elements without length checks is **not** permitted. §6 treats arithmetic factors not free in this model.

**Comparison.** [z110 FREE §§1,6](../z110/FREE.md) gives a much larger empty height range for negative length ≤3, but its positive record-splice obstruction is depth-bounded. [z120 SHORTCORE §8](../z120/SHORTCORE.md) classifies a length-four locus at product below `q^{3−ε}` on a different profile; its marked words pay. Here q stays fixed as the height grows without bound, and the argument must control **all powers** of q. [z135 LOGJAM](../z135/LOGJAM.md) handles arbitrary multiplicative reuse and further payment tests under a prime-tuples asymptotic. The distinctions here are a height gap without a prime-tuples assumption, both signs, and signed arithmetic between monitored states; we do not get that unrestricted factor-pool result.

|Screen|Where used|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol. The nonresidue in (1) uses `(−5/q)=−1`.|
|F2 numerator eight|The decoder spends four only, as does ★. 131 is outside the input class; e.g. at 241 the word `(4,2,35)` has no slot divisible by eight.|
|F3 composite zeros|The sign test uses prime p and reciprocity. No assertion for 105, 4545 or other composite zeros.|
|F4 restricted zeros|★ is planted on the constructed sequence only. No universal ★, López or single-field claim at 409, 2521 or 3361.|

**Gap at an arbitrary prime.** The hoped-for discrete invariant was an escape from short nonresidue labels via a bounded-length component, even permitting a sign change. The missing step is a jump from that component to a genuinely new small-length label, not a parity computation for the local moves. The estimates below construct method counterexamples; no mean-value recovery at a prescribed prime is assumed.

## 2. At a small rational mark

For positive coprime U,V use the mark `(V,U)` of the label `a=U/V mod p`. For `p>2UV` put

    x=[−p/U]_V,    y=[−p/V]_U,                                      (2)

where brackets are least nonnegative residues (zero at modulus one). Then

    r(p/a) = 1+r(V/x)+r(U/y),       r(1/0)=0.                        (3)

Indeed the middle digit is `(p+Ux+Vy)/(UV)≥2`; surround it by the reversed word of `V/x` and the word of `U/y`. The continuant split gives numerator p and denominator congruent to `U/V` (see [Z68_SIGN Lemma 1](../../Z68_SIGN.md)). Thus the mark gives a **single** atom in p modulo `UV` for each pair of arms, namely `p≡−Ux−Vy`. The arm fractions are reduced. A negative rational `a₋=−U/V mod p` has length at least `p/(UV)−1`: the positive solutions of `Ui+Vj=p` are all record minima on `j≡a₋i mod p`, since a strict coordinatewise improvement would give a smaller positive multiple of p. Count i in its single class mod V in `(0,p/U)`; the identification of records with HJ steps is [FREE §1](../z110/FREE.md). This excludes negative rational *representatives* in our height boxes, not the negative Legendre sign.

Take the profinite unit π equal to 1 off q and equal to `z∈ℤ_q^×` at q, with `z≡−5 mod q`. Define `S_L` by (2)–(3) with π in place of p and length ≤L. The eventual sign of a fixed rational is negative exactly when the q-part `Q=q^k` of `UV` has k odd: `(−5/q)=−1` by `q≡11 (20)`, and the other factors are positive by reciprocity. In applications to actual p this sign assertion requires agreement on the primes of UV and at 8.

Here is the useful count, also with partial pinning. If the atom agrees with 1 modulo `UV/N` for some `N|UV`, then

    x/V + y/U + 1/(UV) = D/N,       D a positive integer.            (4)

For fixed L,N the number of ordered data `U,V,x,y` with (4) and (3) ≤L is finite; **under HU** it is `≪_{L,ε} N^ε`. Indeed the reciprocal of an HJ expansion of length j is a sum of j positive unit fractions: from zero its convergents increase by `1/(K_i K_{i−1})` with prefix continuants `K_i` (see [z108 REFINE §3](../z108/REFINE.md)). Use the two lists and the last summand in (4), recording lengths and order at bounded cost. Their sums recover the two reduced fractions, hence all the data. Finiteness alone needs no HU: there are finitely many D (`D≤LN`), and for each positive rational sum of j terms the smallest denominator is at most j divided by the sum, then induct. Compare the positivity step of [LOGJAM §2](../z135/LOGJAM.md); here the possibly large denominator N is essential.

For full agreement with π take `N=Q`. For uniformly sampled z in its first-digit cylinder, any specified residue modulo Q costs at most `q/Q`. Thus under HU almost surely **for each fixed L** only finitely many marks of length ≤L survive: sum (4) with `ε=1/2` over q-powers, then intersect the probability-one statements. For length four we next give a different, unconditional estimate for the partial pinning, and identify the exceptional low-level negative marks.

## 3. An elementary bound at length four

For coprime `N₁,N₂≥1`, put `N=N₁N₂`. Count all marks as in (2)–(3) of length ≤4 with `V=N₁ A, U=N₂ B` and

    A | Ux+1,          B | Vy+1.                                    (5)

These are the conditions of agreement with 1 modulo `AB`. There are `≪_ε N^{3/5+ε}` marks. The following proof uses the small-coordinate idea of Elsholtz–Tao Prop. 1.7 (compare [Z66_UCOVER §4](../../Z66_UCOVER.md)), but must allow two arbitrary factors `N₁,N₂` and no factor four.

**I.** Up to exchange of the two arms, except for a single arm of length three, we can take `U>1`, `x=1` if `V>1`, `x=0` otherwise, and `y|U+1`. The both-empty case is a separate singleton. Indeed an arm of length one has numerator one, and at length two the numerator divides the denominator plus one. We have `A|U+1` also. Write

    g=(A,y),  A=g b,  y=g c,  U+1=g b c h,  d=b c.

Then `g h d=N₂ B+1`, and multiplying `B|Vy+1` by h gives `B|h+N₁g`. Put `B t=h+N₁g`. Thus

    E=g d t−N₂,   F=h d t−N,   E h=N g+t,   F g=N₂ h+t,
    E F=N N₂+d t².                                                  (6)

In particular E,F are positive. As `g h d≥2`,

    t ≤ 2N₂(h+N₁g)/(ghd).

When `N₁g≤h`, this gives `gdt≤4N₂`, `BE=(h+N₁g)(Ng+t)/(ht)≪Ng/t`, hence `BE(dt)²(gt)≪N³`. When `N₁g>h` we have `hdt≤4N`. If also `t≤N₂ h`, then `BF=(h+N₁g)(N₂h+t)/(gt)≪Nh/t`, hence `BF(dt)²(ht)≪N³`. Otherwise `g F<2t`: if `t≤N^{3/5}`, then `(gt)F<2N^{6/5}`, and if not then `hd≤4N^{2/5}`.

In each case one of `B,E,F,dt,gt,ht,hd` is `≪N^{3/5}`. Fix it. B gives the product `ghd`, E or F a triple product, dt fixes `EF` after splitting, gt or ht uses respectively `Eh` or `Fg` in (6). For hd use

    (ghd−1)(hdt−N)=N+N₂ h² d.

Each leaves `O_ε(N^ε)` choices by the ordinary divisor bound, including splitting d. All products used after fixing the small coordinate are polynomial in N. This proves the estimate for I.

**II.** We also need the following count for positive `a,b,c,d`:

    a+b=c e,      d a b = N+e,      F=c d a−1,  F′=c d b−1.         (7)

Here `e` is a positive integer. The number is `≪_ε N^{2/5+ε}`. Indeed `dab≪N`: order `a≤b`; `cda≥2` since `bF=Nc+a`, and `N≥dab/2−a` suffices for `b≥4`; for `b≤3`, use `dab=N+e≤N+6`. Then `e²(ad)(ac)(cd)=(a+b)² a²d²≪N²`. Fix the smallest of `e,ad,ac,cd` and use `dab=N+e`, `eF=N+da²`, `bF=Nc+a`, `FF′=Ndc²+1` respectively, splitting products as necessary. This argument counts all tuples, not just actual unit-fraction solutions.

For the remaining single arm take `V=1`, `U=N B`, `U/y=[[v,t,u]]`, so `y=tu−1`, `U=tuv−u−v`. Then `B|tu` and `B|u+v`. Put `j=(B,u)`, `B=j c`, `u=j a`, `v=j b`, `t=c D`. This gives (7) with `d=jD` and `F=y`. Splitting d recovers the mark at divisor cost. This finishes the bound.

**A second use of II.** In I with `N₂=1` put `k=(U+1)/y`, `j=(A,k)`, `A=j c`, `k=j a`, `U+1=j c a h`. Since `U|1+Vy`, we have `U|V+k`, hence `U b=N₁ c+a` for a positive integer b. This is (7) with `d=jh`, `F=U`. Both conversions to (7) preserve the indicated orientation. This is needed for the one-digit analysis, not merely the count.

## 4. The first digit and the full profile

We show that for all large q as above outside `O(X^{.98+o(1)})` exceptions in `(X,2X]`, **at level `Q=q`** the only marks of length ≤4 are (1). Here we have `z≡−5 mod q` and do not yet choose the higher digits. The saving is only `X^{.02−o(1)}` against X. The claim is not uniform over all q: e.g. the extra negative level-one marks `U/V=279/7` at `q=31` and `3479/29` at `q=71` have `x=1` and respectively `y=14,174` in (2) (`V|U+1`, `Vy≡5 mod q`, `Vy≡−1 mod U/q`, `U=20y−1`). Thus (3) gives length four regardless of the higher digits. See the two §0 reviews for additional exceptions.

### 4.1. The tuples (7)

When `N₁=q,N₂=1` in I, or in the single length-three arm of II with `N=q`, the respective conditions `V|π+U` or `U|π+y` give `F≡5 mod q`. Order the two outer variables `a≤b` temporarily; swapping them exchanges F and F′, so by `FF′≡1 mod q` this leaves `F≡5` or `1/5`. We have `e(F−1)≤2q` from `eF=q+da²≤2q+e`. Thus with `S=(4q+1)/5`, the possibilities are `5,q+5,S,S+q`.

* At `q+5` we get `e=1`, `da²=5`, incompatible with `cda=q+6`.
* At `S,S+q` use `j=4,9` respectively. Then `jda²=(je−5)F+1`, so `da|6−je`. This nonzero number is bounded as e is bounded. But the right side of the equation for `jda²` is unbounded in absolute value.
* At 5, `cda=6` and `da²≡4 mod 5`, giving precisely `(a,c,d)=(2,3,1),(3,2,1)`. These are also in the original order since `5≢1/5 mod q`.

Consequently in I we get `U=5,V=2q` or `3q`; in II `V=1,U=2q` or `3q`. All occur and have length four. In I the arms are `x=1` and `y=2` or `3` at `U=5`. In II `y=5`, and `2q/5=[[(2q+3)/5,2,3]]`, `3q/5=[[(3q+2)/5,3,2]]`. Arm exchange gives the reciprocals.

### 4.2. The remaining orientation in I

Here `N₁=1,N₂=q`. Since `Vy=g²bc`, `g h b c≡1 mod q`, we need `g/h≡5 mod q`. Thus `g h d=qB+1`, `B|g+h`. Divide both g,h by their gcd and multiply d by its square; B is coprime to this gcd. On ordering the resulting pair, renaming parameters, we need

    x≤y,   (x,y)=1,   xyD=q f+1,  x+y=f w,   βx≡αy mod q,
    (α,β)=(5,1) or (1,5).

We give the adaptation of [z126 WILD §3](../z126/WILD.md) since deleting its factor four changes **all** exact coincidences. Set

    e=xDw−q,    e′=yDw−q,    ey=qx+w,    e′x=qy+w,    ee′=q²+D w².

These are (6); `xDw≪q`. Also `βx²D≡α`, `βxe≡αw` and `αe′≡βe` modulo q. The numbers x,y,w,e are units there since `x+y` is a unit. Exact `βx=αy` would force `(x,y)=(1,5)` and `f|6, f≡4 mod 5`, impossible. Hence `y≫q` and `e≪x`. Exact `βx²D=α` would require `x=1,D=5`, again `f|6` (since `5+5y=qf+6`), impossible.

If `βxe=αw`, then `e|αq`, so `e|α`. Also `αy=x(αq/e+β)` gives `x|α`. At `α=1` we get `x=e=1,w=5`, impossible since `q≡1 mod 5`. At `α=5` we have `(x,e)=1` and `xe=5w`, hence `w=1`, `xe=5`. Both `e=5` and `x=5` force `5|q+1` by `ey=qx+1` and `xD=q+e` respectively. Thus

    n=(βxe−αw)/q ≠ 0,    x(βe−nDw)=αw−ne ≠ 0.

For the last nonzero assertion, equality would imply `βe=nDw` and `αw=ne`. Thus `n>0` and `n²D=αβ=5`, forcing `n=1,D=5`. At `β=1` we get `e=5w`, hence `q=xDw−e=5w(x−1)`, impossible. At `β=5` we get `e=w`, hence `q=e(5x−1)`. Since q is prime and `5x−1>1`, we have `e=1`, giving `q≡4 mod 5`, again impossible.

Count admissible q in `(X,2X]`.

1. If `w≥X^.02`, use `xD≪X^.98` and the divisors of `βx²D−α`, costing `X^{.98+o(1)}`.
2. Otherwise, when `xe≤X^{1.1}`, use `e≪X^.55`, `|n|≪X^.1` and the divisors x of `αw−ne`. This determines q given `e,n,w,x` and costs `X^{.67+o(1)}`.
3. When `xe>X^{1.1}`, put `n′=(αe′−βe)/q`. We have `Dw(1+|n′|)≪X²/(xe)≪X^.9` by `e≪X`, `e′≪X²/e`. For each such triple,

       (2βe+n′q)²−((n′)²+4αβ)q²=4αβD w².

   There are `X^{o(1)}` possibilities per triple. For square discriminant factor the difference of squares. Otherwise in the full quadratic integer ring the principal ideal of the corresponding element divides the nonzero right side, with at most a fixed power of its divisor count many choices. Both conjugate magnitudes lie between reciprocal polynomial and polynomial bounds in X. Unit multiples thus cost `O(log X)` per ideal by the uniform lower bound >1 on the expanding real unit (square it to have norm one and trace ≥3). This uses no unique factorization of elements.

This completes the level-one assertion. Fixed-AP PNT leaves arbitrarily large q.

### 4.3. Closing all levels

At each `Q=q^k`, the number of possible marks of length ≤4 before imposing the q-adic match is `≪ Q^{3/5+o(1)}` by §3 with Q on either side. Each costs at most `q/Q` on our first-digit cylinder. Thus removing **all levels `k≥3`**, even and odd, costs `o(1)` as q grows (`1−3·2/5<0`). Take q sufficiently large and fix a second digit leaving positive measure after removal, also requiring `z≢−5 mod q²` (extra cost `1/q`). Levels zero and two give finite lists, independent of all remaining choices of z, and have positive sign. For nonexceptional q and z retained by this higher-digit avoidance, the negative part of `S₄` is therefore exactly (1); we make no such assertion for arbitrary lifts of the first digit. The asymptotic removal bound supplies no numerical threshold here; no explicit q is certified for the full construction. For A one may still sample z within the remaining set, with probability `O_q(1/Q)` for any specified residue modulo Q. For B take a single z in this set satisfying the probability-one conclusions of §2. We can also require z not rational, in either case.

## 5. From a profile to primes with a height gap

Here is the quantitative step. For A let `3/5<σ<1` with `σc<1`. For B fix L≥4 and c for now and allow **any** `0<σ<1` with `σc<1`. For large T set `Y=T^σ`. Pin p to π modulo the highest powers ≤T of every prime through Y. Log modulus `O(Y log T)` suffices. Forbid every atom (2)–(3) with length at most the selected ceiling, `U,V≤T`, except those in the fixed set. This includes **both signs**. Write

    UV=Q M n,    Q=q^{v_q(UV)},

with M supported on primes ≤Y other than q, and n supported above Y. Discard atoms contradictory at pinned digits. Since U,V are coprime, every prime power needed at a pinned prime is ≤T. No surviving forbidden atom has `n=1`, by the profile construction.

For the remaining independent uniform unit digits, give each surviving atom weight `β^{ω(n)}/φ(n)` for a fixed `β>1` sufficiently close to one. As `ω(n)≤2/σ`, this is `O_σ(1/n)`. Write S for the total weight, and the load at a prime for the sum of weights using that prime. We need all loads `o(1)` and `S≪T^{σ+o(1)}`.

**B.** For each Q,n, apply (4) at `N=Qn≤T²`: at most `O_{L,ε}(T^ε)` marks for every ε>0. Sum `1/n` up to `T²`, with `O_q(log T)` choices of Q. Thus `S≪T^{o(1)}` and the load at a prime ℓ is `≪T^{o(1)}/ℓ`. No further sampling of z is needed.

**A.** Each of U,V can contain at most one prime >Y, to exponent one. Orient as in §3.

* With two large primes, say `ℓ|V,r|U`, we are in I. At given ℓ,r there are at most `T^{1+o(1)}/r` marks: choose U divisible by r, then `y|U+1`, and the part of V outside ℓ,q divides `U+1`. The q-power takes logarithmically many choices. Summing with weight `O(1/(ℓr))` costs `T^{1−σ+o(1)}` in total, `T^{1−2σ+o(1)}` at any one prime, whether fixed as ℓ or r.
* With just one large prime ℓ, for each Q ignore the q-digit match momentarily. By §3 there are `≪(Qℓ)^{3/5+o(1)}` marks, allowing all placements of these factors. In expectation over z, restoring this match costs `O_q(1/Q)`. Thus the total expected weight is `≪_q T^{3/5+o(1)}` after summing Q and ℓ. One choice has at most twice this bound. In A that choice of z may depend on T: its first two digits and avoidance of all levels `k≥3` at length ≤4 are common, so `S₄` stays fixed. In B the whole z is fixed.
* The one-prime **loads** are small deterministically. In the single length-three arm case `Qℓ≤T`, so §3 II costs `T^{2/5+o(1)}/ℓ` in load including all q-powers. In I with `ℓ|U` choose U, and then `y` and the part of V away from q among divisors of `U+1`; load `≤T^{1+o(1)}/ℓ²`. In I with `ℓ|V` and `Q|V`, `Qℓ≤T` gives load `≤T^{3/5+o(1)}/ℓ` by §3. Finally take `ℓ|V,Q|U`. At `Q≤T^{2/5}`, §3 gives load at most `T^{6/25+o(1)}ℓ^{−2/5}`. At larger Q there are `≤T/Q` choices of U, then `V/ℓ,y|U+1`, so the load is at most `T^{3/5+o(1)}/ℓ`. All these are `o(1)` for `σ>3/5`.

**Transfer interface.** Apply [z79 WILD_ES §9.2](../z79/WILD_ES.md) with its log scale `log(2T²)`. Each event is a single prefix cylinder, each absolute modulus ≤`T²`, and their number is at most `T⁴` by counting quadruples. The loads just proved are below `(3/4)log β≤1/4` eventually. That argument gives an avoidance minorant of positive mean μ, mean absolute value `≤1.03μ` and log level `O(log T (log T+S))` on the free digits. The use of `(2T²)` ensures its count and level bounds even for repeated events. Append a fresh prime `f≡7 (8)` between `2T²` and `4T²`, with `p≡−2 mod f`. This plants ★ with `u=2,d=(f+1)/8,v=(p+2)/f` for `p>2f`. Also append distinct primes `d₂≡7 (20), d₃≡3 (20)` in `(5T²,10T²)`, with `p≡−5` at both. These fixed-at-transfer conditions all use fresh primes.

On unbounded clean scales Z of [WILD_ES §§8,9.3](../z79/WILD_ES.md) take `T=(log Z)^b` with `c<b<1/σ`. The fixed modulus including `f,d₂,d₃` times the minorant level has logarithm `≤T^{σ+o(1)}=o(log Z)`. Thus its character expansion has conductor support ≤Z and maximum coefficient ≤1.03 times its positive principal coefficient. The clean-scale lemma gives a prime in `(X,2X)` with `X=exp(C log Z log log Z)` for sufficiently large absolute C, satisfying all pins and avoiding the forbidden marks. In particular `p>2f`, `p/T²→∞`, `(log p)^c<T`. By (2)–(3) and the negative-representative bound this proves A and the fixed-parameter assertion of B. Each fixed finite set is eventually contained with distinct reductions and the predicted signs. For B use increasing integer ceilings and exponents, the **same profile**, and choose the primes sufficiently large at each stage for all preceding bounds; lengths are fixed on each `S_L`. This proves simultaneity.

**A one-move escape on those very primes.** For `i=2,3` the first digit at `iq` is `(p+5)/(iq)` and is divisible by `dᵢ`. Rescale by this factor: divide the first digit by `dᵢ` and multiply the tail fraction `iq/5` by `dᵢ`. This is the endpoint move of [Z68_SIGN Lemma 2](../../Z68_SIGN.md), with multiplier coprime to 5; the new first digit is still ≥2. Equivalently `A=iq dᵢ≡4 mod 5` and

    p/A = [[ (p+5)/A, (A+1)/5, 5 ]].

Its sign is negative since `(dᵢ/p)=(−5/dᵢ)=+1`. The height is A itself: `p>2A²` eventually. So the failure with bounded height does not even imply two unrestricted steps are needed at these inputs.

## 6. Unlimited iterations with actual divisors (separate primes)

**Why one cannot simply keep all those rescalings inside a finite list.** Fix q as in A and consider any sequence of primes tending profinitely to π as in §4.3. Write `p=6qR−5`; R is integral eventually, and has no fixed prime factor eventually (at each fixed `ℓ≠q`, compare `p+5` with 6, and at q use the second digit). The following are equivalent:

1. All one-step neighbors of `2q,3q` by [Z68_SIGN Lemma 2](../../Z68_SIGN.md), either direction, either sign, **of length ≤4**, have bounded signed rational height uniformly along the sequence.
2. R is prime eventually.

In fact if `R=d e` with d,e both tending to infinity along a subsequence (automatic for any nontrivial factorizations here), at least one of `A=2qd,3qd` is not 1 mod 5, and neither is zero there. This is an allowed endpoint rescaling since `p+5=6qde` and the required `gcd(d,5)=1` holds eventually (`5∤R`). At residues `2,3,4 mod 5` the length of `A/5` is at most three. But `A` has unbounded signed height: for any bounded positive denominator V, `AV→∞` and `AV/p→0`. Conversely if R is prime the only unbounded digit of either start is the first, `3R` or `2R`. All its divisors reduce to a fixed finite set of rationals since `R≡5/(6q) mod p`. This covers forward moves. In a reverse move the multiplier k divides the current left or right arm continuant X, and `X/k` must exceed its adjacent continuant `X′` (delete the digit next to the cut). A right arm is bounded. A nonempty left arm is either just the first digit or has `X/X′` at most its last digit, bounded. This proves the equivalence. Therefore even this **finite-height confinement**, not mere failure of the search, would produce infinitely many simultaneous primes `R,6qR−5`.

**Theorem C (conditional on qualitative Dickson).** Fix q from A. There is a sequence of ★-soluble primes `p≡1 (840)` with least nonresidue q on which the following search misses the negative length-≤3 target. Each fixed finite menu is defeated eventually. Use length ceiling L=4, or under HU additionally allow **any fixed L≥4** on the same sequence.

* Start at all labels of either sign through any fixed signed rational height, subject to the ceiling. At every admission allow reversal and expose the digits and **all proper contiguous subword continuants**, including the integer label and its least positive inverse. Expose all positive divisors of all these integers. Also allow all positive divisors of each of finitely many fixed integer affine forms `a p+b` with `a≥0`, `a+b≠0`, positive for large p. In particular any fixed range of positive shifts is allowed.
* Pool everything exposed. For each new label take the residue of an expression using any bounded number of field operations on these data and bounded integer constants (bounds chosen before p); divisions require nonzero divisors in the field. The positive representative is admitted iff nonzero and of length ≤L. Only the admitted label and its specified data persist, not unmonitored intermediates. Reuse indefinitely. The bound is **per transition**, not total, and no bound is placed on the sizes of the exposed integer divisors.

This includes all rescalings in [Z68_SIGN Lemma 2 and §10](../../Z68_SIGN.md) in both directions under the length ceiling. A forward step multiplies or divides the label modulo p by a divisor of a digit. In the reverse direction the multiplier divides the present left or right arm continuant: the forward move replaced one of those continuants by k times itself, with the opposite neighboring continuant divided by k. Thus no bound on k is needed. It also includes all cut moves (1) of [z132 OPEN](../z132/OPEN.md): a divisor of the product there splits into one divisor of the label and one of the prefix. This is not a bound for unrestricted numbers of multiplications between tests.

**Proof.** Fix an irrational z as in §4.3. On any of the finite lists `S_L`, all digits are constant except the middle one in §2, which is rational affine in p, integral at the profile. Every proper contiguous subword continuant is constant or affine with positive slope and positive intercept. To see the strict intercept, for a subword containing the moving digit use the split formula: it equals `LR(b−s−t)` where L,R are its arm continuants, b the moving digit, and s,t the two reciprocal arm fractions. Truncating either arm at its far end strictly decreases that reciprocal fraction by the positive-convergent identity in §2. For the entire word the intercept is zero. This also handles empty arms. In particular no nonconstant form vanishes at 1.

Consider one finite list of such forms and the additional menu. For a rational affine form `F` on it which is integral at π, the product `c_F` of its profile prime powers is a **finite positive integer**: off q the value is `F(1)≠0`, at q irrationality prevents a zero for a nonconstant form. We can pin p to π to sufficient precision that each `F(p)/c_F` for nonconstant F is an integral affine polynomial in the progression parameter, a unit at all pinned primes. The residual forms, including p itself, may be merged when proportional (positive slopes; after ensuring primitivity the proportional ones coincide). At all unpinned primes arrange the original rational slopes to be units and the primes to exceed the number of forms, by including a sufficiently large initial segment, enlarged further below. Thus each surviving test forbids at most one class at each such prime.

For a fixed list and fixed operation bounds, the residues of all possible divisors if these forms take prime values **after content removal** belong to one finite rational set: use divisors d of `c_F` and the values `d F(0)/c_F`, including zero if needed. Constant forms require only their ordinary divisors. Their field expressions with the fixed bounds again come from a finite rational set. For all sufficiently large p every admissible division is reduction of a rational division (a zero rational divisor never becomes usable). Pin the profile on numerators and denominators of every nonzero output, as well as all proposed starts, sufficiently to enforce (2), and also pin 840 and the primes through q. Negative rational representatives are excluded eventually by §2. Any output meeting the ceiling is now in `S_L`. This does not presuppose that every short label belongs to `S_L`; it is induction on the admitted labels, and all their exposed forms were already included. The finite rational output list uses the **profile contents**, which do not change under these extra pins.

To plant ★ choose a fixed positive integer u such that `F(−u)≠0` for every nonconstant form, and a fresh sufficiently large prime `f≡−1 mod 4u` with `p≡−u mod f`. All residual forms are units there. The added prime does not affect the preceding admissibility argument. By qualitative Dickson on the finite admissible list there are arbitrarily large prime inputs with all desired residual values prime. Then `d=(f+1)/(4u), v=(p+u)/f` give ★. Taking increasing finite menus, height and operation bounds (and ceilings in the HU case), choosing p large enough at each stage, proves the assertion. Smaller ceilings are covered since every admitted label retains its length and sign, and no `S_L` has a negative member of length ≤3. ∎

**Arbitrary completions at exposed denominators (additional inputs in §0).** We may choose the q and the sequence in C so that eventually no solution contains **any** integer equal to a bounded product of exposed positive divisors times a positive rational from a fixed finite set. As in C, each fixed menu and bound holds eventually. The other two denominators are unrestricted. In particular for each admitted label a and each fixed positive rational multiplier, at `k=multiplier·a` integral, `0<k<p`, `k≡3 mod 4`, the full X,S tests of [z135 LOGJAM §1](../z135/LOGJAM.md) miss: they remove `(p+k)/4` or `p(k+1)/4`. Indeed the integer label is one of finitely many constant or affine forms with positive intercept by the subword formula (length one gives 1). Thus clearing constant denominators gives products of permitted affine forms and fixed rational scalars. This also applies to Y removing `p(pk+1)/4` at **fixed k**, not to general quadratic `pk+1`.

To see this, intersect the choices in §4.3 **before fixing a second digit** with [z126 WILD §2, digit lemma](../z126/WILD.md) at `R=5,Z=q` (`q≡3 mod 4`, `5|4q+1`). The extra exceptional primes are `O(X^{1−.00025})` per dyad, and the extra excluded first-cylinder fraction is `o(1)`. We can therefore require π to lie on no ET class. Arrange `p→π` profinitely in the diagonal selection by pinning successively higher precision on each fixed finite set, choosing the fresh f afterwards. As in [WILD §8](../z126/WILD.md), no fixed polynomial triple over ℚ can work infinitely often: the identity would be polynomial after clearing denominators, integrality periodic and positivity eventual, giving a polynomial-soluble primitive progression through π. By ET19 its sufficiently large primes would lie in finitely many ET classes. Refine the progression through π to avoid them, contradicting Dirichlet.

For fixed bounds, each proposed denominator z is chosen from a finite list of polynomials in p: after content removal every exposed divisor is a constant or a fixed rational multiple of its source form. Moreover **every divisor of `pz`** is also in a finite polynomial list. For this, multiply by a fixed positive integer to clear the final rational scalar, and split a divisor among the resulting bounded number of constant and stripped-prime factors, including p. Write the two other denominators as `hu,hv`, `(u,v)=1`. Then

    (4z−p) h u v = p z (u+v),       uv | pz.

Thus on an infinite successful subsequence fix polynomial choices of z,u,v. The rational function giving h must also be polynomial: after polynomial division the proper part tends to zero and the polynomial part takes values on a fixed rational grid at integers. This gives the forbidden polynomial triple. Only qualitative Dickson is used for supply. In contrast, the more general exclusion for **every** fixed rational-function denominator in WILD §8 uses a quantitative prime-tuples hypothesis.

**What remains.** Even large batches of genuine divisors do not remove the need for an escape if every new state must stay short. On C's sequence ★ already gives an exit outside the trapped set. No upper bound on the cost of reaching that other component, or on the minimum length at a prescribed prime, follows.