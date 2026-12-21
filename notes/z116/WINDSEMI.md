# WINDSEMI — cutting two positive tapes at fractional runs

## 0. Status

Result: Both ET exits occur in a based rational shear monoid with an odd-square obstruction at every odd winding; every one-turn word has 6, 8 or 10 runs and all three lengths occur.
Label: PROVED (relative to ET, the odd-square obstruction and EISEN as specified); EVIDENCE (finite tests).
Scope: Necessary shapes and the six-run decoder; 8 and 10 runs do NOT have an ES decoder here. No proof of Type II, ES or eventual ES.
Review: cross-model RWINDSEMI #5 accepted §§1–4 with fixes (applied here); later sections pending.
Triage: NULL
STATUS delta: none

`EISEN` = `notes/z114/EISEN.md`; `MINWIND`, `LADIC` = `notes/z115/{MINWIND,LADIC}.md`. Unless noted, p is a prime 1 mod 4. We need *one* payment at the given p; there is no averaging here. In particular a higher-degree theta return is not a payment and a primitive group period is not a primitive positive period. The proposal is to allow a move to change not just the word or trace but **which of the two cusps has a fractional exponent**. This changes Type II to I (§2). The group is larger than Θ; its winding is a path invariant, not an assertion about a modular unit on that larger group.

| Screen | Outcome |
|---|---|
| F1 odd squares | The unrestricted rational monoid **does** have six-run words at squares, including at 9 with two nonintegral runs, both of denominator 3. Primality matters in the decode. Requiring every nonintegral run to have exact denominator n and width one restores the square obstruction for six runs (§§2–3), in fact for **all** odd w (§6). No unit-pair matches found in the screen at 9,25,49,121,625. |
| F2 8/131, 8/241 | The coefficient 4 comes from using two steps of size 2 in §1. For 8 one needs the additional even multiplier in the 4-ET equations. Both direct exhaustive three-term tests for 8 fail. 131 is outside the prime 1 mod 4 geometry. |
| F3 4545 | I survives: `(a,b,c,D)=(1,41,6,194)`; one can also use `(1,97,14,82)` with unit c. II fails (EISEN §§6,9), despite actual odd winding 3. No transfer from I to II at composites is asserted. |
| F4 restricted | Both kinds of six-run words and both Hardy checks at each of 73,193,241,409,577,2521,3361,5569,9601,21841 and all 14 (★) zeros. The II outputs at the latter all have c>1; 3361 uses `(5,34,1,5)`. |

## 1. Six runs and real winding (PROVED rel. ET and the Type II square obstruction)

Write `A^t=[[1,0],[2t,1]]`, `B^t=[[1,−2t],[0,1]]`, allowing rational t. A nullword is a product of alternating powers equal to the identity, considered cyclically with an **even** number N of nonzero runs. A positive word uses positive exponents. Work with exponents in `(1/p)ℤ`, i.e. the two generators `A^(1/p), B^(1/p)`. Interpolate each right multiplication from exponent 0 along the shear. Write w for the winding (in turns, counterclockwise) of its first column. It is the same for the second column, since their oriented angle is always in `(0,π)`. The first column turns only at A runs, through an angle of absolute value strictly below π and of the sign of the exponent (the determinant with the final column equals twice that exponent). Similarly for B and the second column. Winding adds on products of nullwords and is cyclically invariant: left multiplication by a fixed determinant-one matrix preserves winding. Thus any positive nullword has w≥1 and N≥6; for N=6 any **signed** nullword with w nonzero has all signs equal, and `|w|=1`.

**Six-run criterion.** A positive six-run nullword exists iff ES(p). Indeed, starting at an A, its list of exponents **multiplied by p** is necessarily and sufficiently

    (Yx, Xz, Yy, Xx, Yz, Xy),       4XYxyz = p²(x+y+z),                (1)

all entries and parameters positive integers. Equate the first three runs with the inverse of the last three. The two diagonal equalities say that the products of consecutive scaled exponents agree with the products opposite. Thus the fourth to first, second to fifth and sixth to third ratios coincide; write that ratio as X/Y in lowest terms. Equating the lower-left entries now gives (1); the upper-right equality follows from the determinant since the lower left of the inverse side is nonzero. Coprimality is unnecessary for sufficiency.

Equation (1) is the double-cover equation of `BRAINSTORM/z45_etale_descent.md` §1 at **p²** with integral positive twist `XY`, not arbitrary ES(p²). For the decode divide x,y,z by their common gcd and multiply `XY` by its square. Write `T` for this new multiplier and x,y,z for the primitive triple. We cannot have `p²|T` since `4xyz>x+y+z`. At least one of x,y,z is divisible by p. If `p|T`, exactly one is divisible (two would give unequal valuations since the sum would be a unit), say `z=pc`. We get II with `(a,b,c,D)=(x,y,c,T/p)`. If `p∤T` and only one is divisible, then `p²|z` after permutation and (1) gives **Type II at the odd square p²**, impossible by the square obstruction (see e.g. `NEAR_SQUARE.md` Lemma 1.3, which gives a Jacobi-negative unit). Otherwise exactly two are divisible, each to order one, say `x=pa,y=pb`; this gives I with `(a,b,c,D)=(a,b,z,T)`. The equations are

    II: 4Dabc = a+b+pc,                I: 4Dabc = p(a+b)+c.             (2)

Conversely take `x=a,y=b,z=pc,XY=pD` or `x=pa,y=pb,z=c,XY=D`. Use the usual prime ET parametrization (`CONDITIONAL_ES.md` Lemma 1.2) for equivalence of their union with ES(p). The argument also shows that **every** positive six-run nullword has exactly two exponents outside ℤ: the gcd removed cannot contain p; in II only one of X,Y contains p once, and in I neither does. This criterion does not turn a scaled ES solution at a composite into one of its ET types. For instance the six-run examples for 9,25,49 in `null.txt` include words with four fractional runs and gcd of scaled exponents prime to the level (examples from RWINDSEMI #3).

## 2. Two kinds of cuts (PROVED rel. EISEN §§5–6, LADIC §8)

For γ on the paired-positive based cone of EISEN §6, write down `fγ` followed by the word of `(gγ)⁻¹` with A exponents multiplied by p and B exponents divided by p. This is a positive nullword because `gγ=Δ(fγ)Δ⁻¹`, `Δ=diag(p,1)`. It has `N=4ν+2` by EISEN (6). In fact `w=ν` by §3 below. Its **width is one**, meaning that every contiguous product, including across the cyclic junction, has entries in `(1/p)ℤ`: a subproduct meeting only one scaled block has this property by the conjugation, and for one containing the whole integral block use the inverse complementary subproduct. In particular the odd w bound of MINWIND §8 applies here, not to an arbitrary rational product.

With just two nonintegral powers, any nullword has width one by the same complement argument. At six runs they cannot be adjacent: their product has a diagonal entry of denominator p². There are two possibilities:

* **Same letter**, say B. The intervening single integral A power has exponent divisible by p (the triple with fractional B powers has denominator at most p; inspect its upper right). Thus after rotation this is exactly the EISEN pair above with three runs per side, i.e. Type II. Exchanging A and B is conjugation by `[[0,−1],[1,0]]`.
* **Opposite letters**. The word is

      B^(m/p) A^u B^v A^(l/p) B^s A^r.

  Comparing `B^(m/p) A^u B^v A^(l/p)` with `(B^s A^r)⁻¹` gives

      q=4uv−1=4sr−1,     m=p(v+s)/q,     l=p(u+r)/q.                 (3)

  Necessarily `q=pe`; put `g=gcd(u,r), a=u/g, b=r/g`. Then `e|a+b` since `(e,uv)=1`; `ab|uv` by the lcm. We get I with `D=uv/(ab), c=(a+b)/e`. Conversely use `u=a,r=b,v=Db,s=Da,m=Dc,l=c`. At the fixed pair `(a,b)` the same c is `J_a+J_b` by LADIC §8, just as on the II side. These are not two tests at one preselected modulus: they *change the pair*.

Both decodes still work with an odd composite level n ≡ 1 mod 4 provided both fractional exponents have exact denominator n. For II use the algebra of EISEN (7), not the prime-level construction. Thus they cannot occur at odd squares by ET's square obstruction for both types (`NEAR_SQUARE.md` Lemmas 1.1 and 1.3).

## 3. A sharp bound on a one-turn surgery (PROVED)

**Theorem.** At a prime p ≡ 1 mod 4, or an odd composite n ≡ 1 mod 4 with every fractional exponent of exact denominator n, a positive nullword of width one with w=1 has precisely one of the following shapes. Let f count the fractional (nonintegral) runs. Gaps count intervening whole integral runs between successive fractional runs, cyclically.

| N | f | gaps |
|---|---|---|
| 6 | 2 | 1,3 or 2,2 |
| 8 | 3 | 1,2,2 |
| 10 | 4 | 1,2,1,2 |

This is only a necessary condition: the last gap pattern occurs also at w=2 (§7). All three rows occur at primes; see §4. In particular the obstruction to one-turn shortening in this model consists of *two* short shapes, not an uncontrolled number of blocks. No claim that these obstructions can always be removed.

**Proof.** Write the runs as `A^{t₁} B^{t₂} ⋯ B^{t_N}`. For the standard basis vectors set `v₀=−e₁,v₁=e₂` and continue by the quiddity recurrence

    v_{i+1} = 2 t_i v_i − v_{i−1}.

The vectors are the successive moving columns with signs: `v_{2j}= (−1)^{j+1}` times the current first column and `v_{2j+1}=(−1)^j` times the second after `2j` steps. Thus `v_{i+N}=(−1)^{N/2} v_i`. Each pair has determinant −1. Follow the directions clockwise, taking each successive angle in `(0,π)`; the sum of neighboring angles is <π by `t_i>0`. The total angle of N successive edges is

    π(N/2 − 2w).                                                     (4)

Indeed from `v_{2j}` to `v_{2j+2}` the vector representing the first column advances by some `δ∈(0,π)` counterclockwise on the A step but the sign convention changes. Thus the clockwise angle on these two edges, known to be <π, is `π−δ`. The B steps do not move the first column. Sum over the N/2 pairs, with `Σδ=2πw`; the terminal ray is `−v₀` when `N/2` is odd.

An arc whose **interior** exponents are all positive integers turns by <π. With its first two vectors as local coordinates, the coefficients of the second vector in the successive rays start at 0,1 and increase strictly by the recurrence. So the arc never leaves the open half-plane after the first ray. The result holds also for alternately scaled integral exponents `m/p, pn, m′/p, pn′,…` in either phase. Rescale vectors at the `m/p` positions by `1/p` and leave the others unchanged, extending the alternating rule to the endpoints. This leaves directions fixed and gives the integral recurrence. In particular the two blocks in §2 from any paired return each turn by <π (cover the circle with two arcs having their respective interior indices in the two blocks). In (4) with `N=4ν+2` the total is an odd multiple of π, hence π and `w=ν`.

Mark the f fractional runs. There must be at least two by freeness at integral level and integrality of inverses. No two are adjacent, and every gap of size 1 is a multiple-of-p power by the width test of §2. Write `h_i≥1` for the gaps. All the arguments hold over a composite level if each fractional run has exact denominator the level. The arcs from mark to mark have integral interior, so (4) gives

    Σ(h_i−1) = N−2f < 4w.

This even number cannot be zero: otherwise alternating scaling makes the entire word integral positive by diagonal conjugation, contradicting freeness. At w=1 it is therefore 2.

If there is just one gap of size 3, the complementary block of `2f−1` runs is alternately scaled integral, and the two-arc argument gives total turn <2π. By (4) the turn is `(f−1)π`, hence `f=2`. Otherwise there are two gaps of size 2. For each string of marks linked by size-1 gaps, take the arc from the preceding vertex to the following vertex, including all marks strictly inside. Its interior exponents alternate as above. These two arcs and two leftover single edges cover the circle exactly. Total turn <4π implies `f≤4`. If `f=4` and one string has a single mark, combine the two size-2 gaps as **two mark-to-mark arcs** (integral interiors). The remaining arc between the first and last of the other three marks has alternately scaled integral interior, so the turn is <3π, impossible. This proves the table. ∎

## 4. Falsifier replay (EVIDENCE)

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_null.py | diff -u data/z116/windsemi/null.txt -
```

One exact integer/Fraction engine; the 9,25,49 four-fractional examples were independently supplied by RWINDSEMI. The screen finds one witness each, not absence outside its range. In I it tries divisors u,r of `(pe+1)/4` in (3); in II it tries divisors u,r of `(q+1)/4` with `q|p+4ur` (MINWIND §5). It checks (2), the two Hardy values and all cyclic subproducts. For explicit nullwords it counts turns by the first column leaving the lower closed half-plane; each positive step has angle <π. The last two examples, written with exponents multiplied by p, are

    13: (1,169,1,52,117,1,65,26),
    73: (1,5329,1,1168,584,2,5329,1,1533,1460).

For comparison `(1,5,5,1,25,7,1,75)` at 5 has w=1 but fails width one. The full tests at 8/131, 8/241 use ordered denominators `x≤y≤z`, `x≤3p/8`, `y≤2/(8/p−1/x)` and exact division for z.

## 5. The second Hardy lift (PROVED)

Here is the arithmetic needed to compute the cost of *any number* of changes of tape. No priority claim on Hardy sums. Use the `Γ(2)` lifts generated by A,B as in EISEN §5. Write α,β for the respective signed exponent sums. With Φ as in EISEN (5) let

    Ω(M) = (Φ(M)+2α(M)+2β(M))/3.

This Ω is a number, not EISEN's relative class. Its product correction is `−sgn(c_M c_N c_{MN})` with c denoting lower left. For coprime integers a,c of opposite parity define

    K(a,c) = −sgn(c) Σ_{1≤j<|c|} (−1)^{j+⌊aj/|c|⌋},     K(a,0)=0.

For `a≡1 (4)`, positive i prime to a, write

    H_a(i) = (1+K(a,2i))/2,     J_i(a) = −Σ_{1≤j<i} (−1)^{⌊aj/(2i)⌋}.

J is LADIC's sum. For `M` with first column `(a,2i)` we have

    Ω(M)=K(a,2i),         α(M)=H_a(i)−J_i(a).                       (5)

For negative i use odd extension of both right sides from positive i at the same a. Both vanish at i zero. Moreover `H_a(i) ≡ (i/a₀) (mod 4)` with Jacobi symbol at **any positive** `a₀≡a mod 4i` (take i positive).

**Proof.** K is odd in either argument, invariant under `a→a+2c`, and for nonzero a,c satisfies `K(a,c)+K(c,a)=sgn(ac)`. For positive inputs merge the ordered lists of proper fractions `j/c,k/a`; their ranks starting at 1 are `j+⌊aj/c⌋, k+⌊ck/a⌋`. There are `a+c−2` entries, an odd number. The zero case for K uses `K(0,±1)=0`. Thus under left multiplication by `A^t`, changing c to `c′=c+2ta`, the increment is `sgn(a)(sgn(c′)−sgn(c))`. This equals `sgn(t)(1−sgn(cc′))` (zero t allowed), the increment of Ω by its product law, since `Ω(A^t)=sgn t, Ω(B^t)=0`. A left B power changes neither K nor Ω. This proves the first formula.

For `c=2i>0`, reflection about i in the sum gives

    H_a(i)−J_i(a) = Σ_{1≤j<c, j odd} (−1)^{⌊aj/c⌋}.

Indeed the j=i floor has even parity since `a≡1 mod 4`. A left B power preserves the sum. Under `c→c+2a` its signed extension increments by 1. For `a>0` count odd integers in each interval `(r c/a,(r+1)c/a)`, `0≤r<a`, with weight `(−1)^r`. Use oriented counts also for negative c (negate the odd integers), zero at c=0. Endpoints are never odd integers; increasing c by `2a` adds one net odd integer in each interval. For negative a the sum changes sign from that with `|a|` and c steps backwards, giving the same increment. Hence the signed sum equals α by generation. Finally `H₁(i)=1`; modulo 4 the change to `H_{a₀}(i)` equals twice `Σ_{1≤j<i}⌊a₀j/(2i)⌋` by pairing j and `2i−j`. This last sum and `Σ_{k=1}^{(a₀−1)/2}⌊2ik/a₀⌋` partition a rectangle of even size. Gauss's lemma in Jacobi form gives the assertion. ∎

## 6. The based monoid, at arbitrary degree (PROVED)

Let n be odd, `n≡1 (4)`. Impose width one and require each fractional exponent to have denominator **exactly n**. Base the words by starting at a fractional B, exchanging A and B if necessary. Then the positive cyclically alternating nullwords (and the empty word) are a monoid with additive w. **At a square n, every w is even.** This includes products involving both types of §2. There is no assertion of closure if one cuts words at arbitrary positions.

Here is a two-state computation. Put `D_B=diag(n,1)`, `D_A=diag(1,n)`. At a fractional run of letter T, use chart `D_T`. A fractional step `T^(j/n)` now reads `T^j`. For an integral gap word X between fractional runs of letters T,R, read

    Y = D_T X D_R⁻¹.

Each Y belongs to the integral `Γ(2)` lifts. Indeed in `T^(j/n) X R^(k/n)` the width requirement forces the coefficient of `4jk/n²` to be divisible by n. It is up to sign the lower left of X for B,B; upper right for A,A; bottom right for B,A; and top left for A,B. These are precisely the chart integrality conditions. Reduction mod 2 and of the diagonals mod 4 gives the specified lifts. The converse is also true: if all these bridges are integral, then every partial product has width at most one. A subword from one fractional run to another has form `D_T⁻¹ M D_R` with M integral; partial integral gaps at either end do not increase denominators. This proves the monoid assertion as both seams remain valid at the chosen base. The first run of the product is B and the last is A. The empty level n=1 has no nonempty word.

**Winding formula.** Over all integral gaps in one cyclic traverse,

    4w = Σ (Ω(X)−Ω(Y)).                                               (6)

To see this, for an interpolated path starting at the identity write s for the odd integer `2⌊θ/π⌋+1`, θ the lifted final angle of the first column, with convention `s=2θ/π` on multiples of π. Under concatenation with left translation s has exactly the product correction of Ω. In fact the first matrix acts on lifted angles by an increasing map commuting with addition of π, sending 0 to its own θ. If neither angle is a multiple of π, write them as `jπ+δ,kπ+ε` with `0<δ,ε<π`. The composed angle lies strictly between `(j+k)π+δ` and `(j+k+1)π+δ`; comparison to `(j+k+1)π` gives corrections `−1,0,+1` below, at or above, respectively. These equal `−sgn(c_M c_N c_{MN})`. If either angle is a multiple, correction is zero. On individual integral shears s equals Ω, hence also on the lifted free word paths.

For each gap the path `D_T X(t) D(t)⁻¹` interpolates to Y, with D(t) interpolating diagonally from `D_T` to `D_R` with determinant n. Its s is `Ω(X)` because the positive diagonals preserve every open half-turn interval and fix its ends. The product path of all transformed pieces has winding w: along it the original partial path M(t) becomes `D_B M(t) D(t)⁻¹`, with the same fixed-end property. Replace each gap path by the free word path of Y. Product corrections depend only on endpoints, fractional letters already use integral paths, and the resulting whole integral word has Ω zero since its product is the identity. Subtraction gives (6).

At square level each difference is divisible by 8. Indeed the first columns for X,Y have the same signs; apart from the horizontal case, exactly one of a and `|c|/2` scales by n or `1/n`. In (5) the Jacobi symbol is unchanged. For a scaled index choose a common positive lift of a mod four times the larger index; for scaled a choose corresponding positive lifts in ratio n. They are coprime to the respective indices by unimodularity. Now use that n is an odd square. This proves the claimed parity for arbitrary degree.

## 7. Both tapes pay the same Hardy cost (PROVED, elementary + LADIC §8)

For a bridge `X=A^u B^v` between B and A marks we have

    W_u=Y=[[n,−2v],[2u,−d]],      4uv=1+nd.

Reversing the word as an anti-automorphism exchanges diagonal entries, so a bridge `B^s A^r` in the reverse direction gives the reversal of `W_r` with v replaced by s. Reversal preserves Ω (invert and negate the off-diagonal entries by conjugation) and both exponent sums. Also `H_n(u)=H_n(v)`: by K reciprocity it suffices to compare `K(2u,n)` with `K(2v,n)`. In the first sum each sign is `(−1)^{j+k}` for `k=2uj mod n` in `[1,n)`, since the floor has parity k. The second sum uses the inverse permutation. By (5), applied also to the transpose with both off-diagonal signs changed (the anti-automorphism exchanging A,B),

    α(W_u)=H_n(u)−J_u(n),    β(W_u)=H_n(v)−J_v(n).

**Two-bridge law.** In the 6,8,10-run cases with two size-2 gaps (and even for longer words with two such gaps and the others size 1), write in chart order

    P W_u Q reverse(W_r) = I.

P,Q are the positive integral strings of scaled runs (`B…B` and `A…A` respectively); a size-1 interior exponent `nk` becomes k. Then

    H_n(u)+H_n(r) = H_n(v)+H_n(s) = 2−2w,
    J_u(n)+J_r(n) = α(P)+α(Q)+2−2w,
    J_v(n)+J_s(n) = β(P)+β(Q)+2−2w.                                 (7)

Indeed a size-1 gap contributes zero in (6) and each size-2 X has Ω=1. Use (5),(6), then take the two free exponent sums. At one turn the two J sums thus give **exactly** the two letter counts. But it is possible for both pairs to miss. For n=241, `P=B A^16 B`, `Q=A²`, `(u,v,s,r)=(61,161,37,57)`, the sums are 18,2. Even allowing **any two divisors** of the entries in the list `1,16,61,161,2,37,57,163,35,3,13` gives no ET match of either kind (script below; `163,35` are d for the two bridges, `3,13` are `4u−n,n−4r`). Thus taking factors of just these data does not always shorten at the supplied word.

**Single II bridge.** For positive `i,y,c,d` prime to n as regards `i,y` only, assume `nd+i+y=4ciy`. Write `V=1−4cy`. Even if the second tape is not positive, there are two identities

    H_n(i)+H_n(y)+H_V(d)=1,      J_i(n)+J_y(n)+J_d(V)=1.              (8)

Take `4ix≡4yz≡1 mod n` and use `W_i,W_y` with v entries x,z. Put a bar for changing the off-diagonal signs. Directly,

    M = A^(−i/n) B^(−nc) A^(−y/n) = [[V,2nc],[2d,1−4ci]]
      = bar(W_i) B^((x+z−c)/n) W_y⁻¹.

The exponent is integral. The two outside factors have negative lower left and the product positive, so `Ω(M)=−Ω(W_i)−Ω(W_y)−1`. This gives the first identity by (5); taking α gives the second. If M is letter positive starting and ending B, this is a genuine based pair with one side `A^i B^c A^y`. If M has k A-runs, `Ω(M)=2k−1` by the Φ law (or EISEN §6); thus

    k=1−H_n(i)−H_n(y),        J_i(n)+J_y(n)=1+α(M)−k.

In particular the zero H-sum really tests one turn **under positivity**, not on the unrestricted labels. The J-sum in (8) is also the LADIC §9 wave statistic with swapped indices, since `1−J_d(V)` is the paired floor sum; no appeal to a lower bound for a projector is being made.

**Replay (EVIDENCE).** Single-engine finite checks; uses EISEN's `phi`, `syllables`, `winding` and the script of §4. The w=2 example at n=25 with the last gap pattern was supplied by RWINDSEMI #6. In the 4545 cone example of EISEN §9 not all fractions have exact denominator, unlike the I word recorded here.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_bridge.py | diff -u data/z116/windsemi/bridge.txt -
```
