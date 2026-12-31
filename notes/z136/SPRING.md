# SPRING — a bounded-length island for **both** signs

## §0

Result: For arbitrarily large **fixed** prime least nonresidues q there are ★-soluble hard primes p tending to infinity on which, at signed rational height `≤(log p)^c` for any preassigned `0<c<5/3`, all HJ labels of length ≤4 are reductions of one fixed finite set; its negative part consists of exactly **eight** rationals, all length four (§§1–5). This obstructs monitored walks for unlimited time, including sign changes.

Label: **PROVED rel.** quadratic reciprocity, the divisor bound, quadratic ideal factorization and unit theorem, fixed-AP PNT, and [z79 WILD_ES §§8,9.2–3](../z79/WILD_ES.md) (finite local-lemma/energy minorant, clean scales via Landau–Page, classical Dirichlet zero-free region, Montgomery density and the smoothed explicit formula). The one-digit norm argument adapts [z126 WILD §3](../z126/WILD.md). No computation or prime-tuples input for this result.

Extensions (separate sequences allowed): **CONDITIONAL on HU** of §1, simultaneous for every fixed length ceiling and every fixed power of log p. **CONDITIONAL on qualitative affine Dickson**, a related finite-set obstruction allowing all divisors of affine forms, in particular unrestricted multipliers in the rescaling moves of [Z68_SIGN §2](../../Z68_SIGN.md) including their reverses, still in both signs. With Dickson alone ceiling four; with HU too every fixed ceiling (§6). No power-log range claimed for the Dickson extension.

Scope: The target is a negative HJ label of length ≤3, sufficient for ordinary ES. The obstructions apply to the searches stated, not arbitrary height jumps, unrestricted unmonitored computation, or other ES exits. The primes are selected, not arbitrary. **No proof or disproof of ES.** No priority claim.

Review: none.

Triage: BARRIER-SCOPED.

STATUS delta: none.

## 1. Exit and statements

Let `p≡1 (840)` be prime. A label `a∈{1,…,p−1}` has sign `(a/p)`, length `r(p/a)` in the ceiling continued fraction (HJ, digits ≥2), and **signed rational height**

    min max(|U|,V),   U/V≡a mod p,  U∈ℤ, V>0, (U,V)=1, p∤V.

A negative label of length ≤3 suffices. At length two it gives a negative divisor of `p+1`; at length three `p=tuv−u−v`, and one of `u,v,t,tu−1,tv−1` is divisible by four; use [DEDEKIND_ES §4](../../DEDEKIND_ES.md). This uses all five slots, not a particular family. In particular no passage to eight is valid. Write ★ for `p=4duv−u−v`, with denominators `duv,pdu,pdv`.

**Theorem A.** For arbitrarily large primes `q≡11 (20)`, and each fixed `0<c<5/3`, there are primes p as above with least positive quadratic nonresidue q, tending to infinity, satisfying ★, with the following property. The labels of length ≤4 of signed rational height `≤(log p)^c` are exactly the reductions of a finite set `S₄` of positive rationals independent of p. Each keeps its length and sign along the sequence. Its negative members are exactly

    2q,  3q,  2q/5,  3q/5   and their reciprocals,                    (1)

all of length four. In particular **every** short negative exit has height greater than the cutoff, even though length four is attained already at `2q`.

**HU** denotes the all-numerators bound `∑_{m≤jN} f_j(m,N) ≪_{j,ε} N^ε` for every fixed j, ε>0, counting positive j-term Egyptian expansions of `m/N`. See [z108 HU §4](../z108/HU.md) (conditional on rational truncated Vojta and Hu's unrefereed deduction; see STATUS §1B on external check scope).

**Theorem B (conditional on HU).** For the same q one can take a single sequence with the finite-set property simultaneously for each fixed length ceiling L and each fixed height exponent `c>0`, with nested sets `S_L` depending only on L and the chosen profile. For each fixed L,c the assertion holds eventually. The description (1) at four is unchanged.

**Walk consequence.** Allow labels of **either sign** up to the stated length ceiling, and arbitrarily many transitions. Start with **all** such labels through the height cutoff. If every transition from the fixed set, including all possible pooling of its labels, has signed rational height within the cutoff, no walk reaches the exit. For example in A one may take ratios of arbitrary integral polynomials in all currently learned labels, of total degree `o(log log p)` and coefficient ℓ¹ norms `≤(log p)^b`, `0≤b<c`, evaluating in the field with nonzero denominator. Indeed on a fixed list of rationals one can clear denominators by a fixed integer to the power of the degree, so the resulting height is `≤C^degree (log p)^b`. In B one may take `O(log log p)` degree and any fixed b, enlarging the cutoff power. This permits signed additions, divisions and bounded-complexity batches between length checks, not just positive ratio splices. Feeding back arbitrary raw intermediate field elements without length checks is **not** permitted. §6 treats arithmetic factors not free in this model.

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

Indeed the middle digit is `(p+Ux+Vy)/(UV)≥2`; surround it by the reversed word of `V/x` and the word of `U/y`. The continuant split gives numerator p and denominator congruent to `U/V` (see [Z68_SIGN Lemma 1](../../Z68_SIGN.md)). Thus the mark gives a **single** atom in p modulo `UV` for each pair of arms, namely `p≡−Ux−Vy`. The arm fractions are reduced. A negative rational `−U/V` has length at least `p/(UV)−1`: the positive solutions of `Ui+Vj=p` are all record minima on `j≡ai mod p`, since a strict coordinatewise improvement would give a smaller positive multiple of p. Count i in its single class mod V in `(0,p/U)`; the identification of records with HJ steps is [FREE §1](../z110/FREE.md). This excludes negative rational *representatives* in our height boxes, not the negative Legendre sign.

Take the profinite unit π equal to 1 off q and equal to `z∈ℤ_q^×` at q, with `z≡−5 mod q`. Define `S_L` by (2)–(3) with π in place of p and length ≤L. The eventual sign of a fixed rational is negative exactly when the q-part `Q=q^k` of `UV` has k odd: `(−5/q)=−1` by `q≡11 (20)`, and the other factors are positive by reciprocity. In applications to actual p this sign assertion requires agreement on the primes of UV and at 8.

Here is the useful count, also with partial pinning. If the atom agrees with 1 modulo `UV/N` for some `N|UV`, then

    x/V + y/U + 1/(UV) = D/N,       D a positive integer.            (4)

For fixed L,N the number of ordered data `U,V,x,y` with (4) and (3) ≤L is finite; **under HU** it is `≪_{L,ε} N^ε`. Indeed the reciprocal of an HJ expansion of length j is a sum of j positive unit fractions: from zero its convergents increase by `1/(K_i K_{i−1})` with prefix continuants `K_i` (see [z108 REFINE §3](../z108/REFINE.md)). Use the two lists and the last summand in (4), recording lengths and order at bounded cost. Their sums recover the two reduced fractions, hence all the data. Finiteness alone needs no HU: there are finitely many D (`D≤LN`), and for each positive rational sum of j terms the smallest denominator is at most j divided by the sum, then induct. Compare the positivity step of [LOGJAM §2](../z135/LOGJAM.md); here the possibly large denominator N is essential.

For full agreement with π take `N=Q`. For uniformly sampled z in its first-digit cylinder, any specified residue modulo Q costs at most `q/Q`. Thus under HU almost surely **for each fixed L** only finitely many marks of length ≤L survive: sum (4) with `ε=1/2` over q-powers, then intersect the probability-one statements. For length four we next give a different, unconditional estimate for the partial pinning, and identify the exceptional low-level negative marks.

## 3. An elementary bound at length four

For coprime `N₁,N₂≥1`, put `N=N₁N₂`. Count all marks as in (2)–(3) of length ≤4 with `V=N₁ A, U=N₂ B` and

    A | Ux+1,          B | Vy+1.                                    (5)

These are the conditions of agreement with 1 modulo `AB`. There are `≪_ε N^{3/5+ε}` marks. The following proof uses the small-coordinate idea of Elsholtz–Tao Prop. 1.7 (compare [Z66_UCOVER §4](../../Z66_UCOVER.md)), but must allow two arbitrary factors `N₁,N₂` and no factor four.

**I.** Up to exchange of the two arms, except for a single arm of length three, we can take `x=1` if `V>1`, `x=0` otherwise, and `y|U+1` if `U>1`. The both-empty case is a singleton. Indeed an arm of length one has numerator one, and at length two the numerator divides the denominator plus one. We have `A|U+1` also. Write

    g=(A,y),  A=g b,  y=g c,  U+1=g b c h,  d=b c.

Then `g h d=N₂ B+1`, and multiplying `B|Vy+1` by h gives `B|h+N₁g`. Put `B t=h+N₁g`. Thus

    E=g d t−N₂,   F=h d t−N,   E h=N g+t,   F g=N₂ h+t,
    E F=N N₂+d t².                                                  (6)

In particular E,F are positive. As `g h d≥2`,

    t ≤ 2N₂(h+N₁g)/(ghd).

When `N₁g≤h`, this gives `gdt≤4N₂`, `BE≤2(Ng/t+1)≪Ng/t`, hence `BE(dt)²(gt)≪N³`. When `N₁g>h` we have `hdt≤4N`. If also `t≤N₂ h`, then `BF≤4Nh/t`, hence `BF(dt)²(ht)≪N³`. Otherwise `g F<2t`: if `t≤N^{3/5}`, then `(gt)F<2N^{6/5}`, and if not then `hd≤4N^{2/5}`.

In each case one of `B,E,F,dt,gt,ht,hd` is `≪N^{3/5}`. Fix it. B gives the product `ghd`, E or F a triple product, dt fixes `EF` after splitting, gt or ht uses respectively `Eh` or `Fg` in (6). For hd use

    (ghd−1)(hdt−N)=N+N₂ h² d.

Each leaves `O_ε(N^ε)` choices by the ordinary divisor bound, including splitting d. All products used after fixing the small coordinate are polynomial in N. This proves the estimate for I.

**II.** We also need the following count for positive `a,b,c,d`:

    a+b=c e,      d a b = N+e,      F=c d a−1,  F′=c d b−1.         (7)

Here `e` is a positive integer. The number is `≪_ε N^{2/5+ε}`. Indeed `dab≪N`: order `a≤b`; `cda≥2` since `bF=Nc+a`, and `N≥dab/2−a` suffices for `b≥4`, the rest being immediate. Then `e²(ad)(ac)(cd)=(a+b)² a²d²≪N²`. Fix the smallest of `e,ad,ac,cd` and use `dab=N+e`, `eF=N+da²`, `bF=Nc+a`, `FF′=Ndc²+1` respectively, splitting products as necessary. This argument counts all tuples, not just actual unit-fraction solutions.

For the remaining single arm take `V=1`, `U=N B`, `U/y=[[v,t,u]]`, so `y=tu−1`, `U=tuv−u−v`. Then `B|tu` and `B|u+v`. Put `j=(B,u)`, `B=j c`, `u=j a`, `v=j b`, `t=c D`. This gives (7) with `d=jD` and `F=y`. Splitting d recovers the mark at divisor cost. This finishes the bound.

**A second use of II.** In I with `N₂=1` put `k=(U+1)/y`, `j=(A,k)`, `A=j c`, `k=j a`, `U+1=j c a h`. Since `U|1+Vy`, we have `U|V+k`, hence `U b=N₁ c+a` for a positive integer b. This is (7) with `d=jh`, `F=U`. Both conversions to (7) preserve the indicated orientation. This is needed for the one-digit analysis, not merely the count.
