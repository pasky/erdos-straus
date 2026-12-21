# WINDSEMI — cutting two positive tapes at fractional runs

## 0. Status

Result: At every prime p≡1 (4) the paired-positive based cone has an odd winding ≪p^(1/11), via a cut-by-cut argument with trimmed primal heights and a pressure estimate (§19); §§11–18 concern separate exact Hardy exits.
Label: PROVED (relative in §19 to EISEN §§5–6,8,10–12 and MINWIND §8, including congruence expansion, and a finite integer check in §19.6; elsewhere to ET, the odd-square obstruction and EISEN as specified; §§10,14,18 also finite integer tests; §§15,20 use the least nonresidue bound, §20 also §14 and Dirichlet); EVIDENCE (examples).
Scope: §19 concerns a relaxation, odd winding, NOT winding one. §§11–13 count actual triples at primes, not all parametrizations, and do not supply a paying label. Extraction (§§8–10) means keeping six run-center directions, even with arbitrary reordering, projective change and individual rescaling. Not changing or adding rays, or choosing a different submonoid. The rational shear extension has odd-square parity at every winding under width one and exact fractional denominators (§6); its one-turn cases of 8 and 10 runs do NOT have an ES decoder here. No proof of Type II, ES or eventual ES.
Review: cross-model RWINDSEMI #5 accepted §§1–4 and #7 §§5–7 with fixes (applied here); #11 accepted §§8–10 with independent finite checks at 3361; #17 accepted §§11–13 (independent small-range replays); #21 accepted §14 (path, gap and screens independently tested; wording expanded per #21–22); #25 accepted §15; #28 accepted §§16–17; #30 accepted §18. §§19.1–5 cross-lab by reading, RWINDSEMI #34/#36/#37 ACCEPT (fixes applied); no machine check of the geometric argument. §19.6 RWINDSEMI #39 ACCEPT at `fae8c1ca3`, exact replay plus independent numerical tangent check, #40 accepted the §19.2 fan clarification. §19.7 RWINDSEMI #41 ACCEPT by reading at `1e053fad7`. §20 RWINDSEMI #44 ACCEPT at `b248a06b0` (including the original Fourier proof of (37)); #45 ACCEPT at `3e821e079` for the sharper elementary estimate and (38), the latter also independently tested on 565,756 small splits.
Triage: RECORD (§19, repository comparison, no external priority claim); BARRIER-SCOPED (§§8–10); NULL for ES forcing (§§1–7,11–18,20; §20 forces and tests an ordered signed Hardy spectrum, not a payment)
STATUS delta: proposed §1B if promoted: For primes p≡1 (4), minimum odd θ winding in the actual based paired-positive cone ≪p^(1/11) (z116 WINDSEMI §19, rel. EISEN, MINWIND and their inputs including Bourgain–Gamburd, finite pressure test; ineffective, geometry reviewed by reading, pressure replayed); not winding one. Supersedes the exponent 1/5 in MINWIND §8.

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

Explicitly let `χ₀(M)=(|c|/2 / a₀)` with positive lift as in (5), using 1 if c=0. Then `(-1)^w=∏ χ₀(X)χ₀(Y)` over the gaps. Indeed first-column signs agree in each pair, so by (5) its difference in (6) is divisible by 4, and divisible by 8 precisely for equal signs of the two symbols. At square level they always agree: apart from the horizontal case, exactly one of a and `|c|/2` scales by n or `1/n`. In (5) the Jacobi symbol is unchanged. For a scaled index choose a common positive lift of a mod four times the larger index; for scaled a choose corresponding positive lifts in ratio n. They are coprime to the respective indices by unimodularity. Now use that n is an odd square. This proves the claimed parity for arbitrary degree.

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

Indeed a size-1 gap contributes zero in (6) and each size-2 X has Ω=1. Use (5),(6), then take the two free exponent sums. At one turn the two J sums thus give **exactly** the two letter counts. This is a consequence, not a way to produce a turn or a payment. Both pairs can miss. For n=241, `P=B A^16 B`, `Q=A²`, `(u,v,s,r)=(61,161,37,57)`, the sums are 18,2. Even allowing **any two divisors** of the entries in the list `1,16,61,161,2,37,57,163,35,3,13` gives no ET match of either kind (script below; `163,35` are d for the two bridges, `3,13` are `4u−n,n−4r`). Thus taking factors of just these data does not always shorten at the supplied word.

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

## 8. Which nonlocal surgeries? (PROVED)

Return to primes `p≡1 (4)` and EISEN's **original** cone. Use the actual product in Θ. Its two-tape word of §2 on multiplying two elements is `f₁ f₂ h₂ h₁`, with `h=Δ⁻¹(gγ)⁻¹Δ`, not the product of their nullwords. From either tape allow the retention of any six distinct projective lines `[v_i]` of §3, one per selected run. They are the directions **fixed** while each shear acts on the right, with the current prefix acting on the fixed direction. Allow any permutation, arbitrary common real projective transformation (even orientation reversing), and rescaling of each vector individually. Call the extraction successful if these lines become the quiddity lines of **any** positive six-run word of §1 at p. The target allows both ET types. It is not required that the corresponding subwords be contiguous, that their matrices agree in any quotient, or that individual exponents be retained. But intermediate moving columns inside a run are not among these lines.

**Screen for six ordered distinct lines.** Use the signed projective invariant

    R(a,b,c,d) = [ac][bd]/([ab][cd]),        [ac]=det(a,c).

On the quiddity lines of a positive six-run word three consecutive values of R on consecutive quadruples are `4x/p,4y/p,4z/p`, where `(x,y,z)` is an ES solution in some order. Indeed the consecutive determinants are −1, so the ratios are products of neighboring coefficients `2t_i,2t_{i+1}`. In (1) those products are four times the three pair-products times `XY/p²`. The three pair-products times XY, after normalization and by the valuation cases of §1, are exactly p times the ET denominators. Conversely a triple of positive integers `(x,y,z)` with `4/p=1/x+1/y+1/z` determines a sextuple of projective lines up to projectivity and ordering. One convenient list of recurrence coefficients is

    1, 4x/p, y/x, 4zx/(py), y/z, 4z/p.                               (9)

Indeed the first three products are as desired, and three consecutive R values determine all six ordered lines by successive recovery of the fourth point from the previous three. All orderings of the triple are covered by cyclic shifts and reversal. The list closes by the ES identity (also follows from the construction of §1 and alternating rescaling). The coefficients in (9) themselves need **not** be permissible shear steps. For necessity in §10 we need only that the targets include all six-run words.

**Uniform height bounds.** Every target has a model with integral representative vectors of ℓ¹-norm `≤p^60`. In fact for `x≤y≤z`, `x≤3p/4`, `y≤2px/(4x−p)≤2p²` and `z=pxy/(4xy−p(x+y))≤2p⁴`. The numerators and denominators in (9) are ≤`p^12` for `p≥5`. Apply the first four recurrence steps to the two initial unit vectors, clearing the product of all denominators so far; each step grows the bound by at most `2p^12`. Thus every absolute R of a target is `≤p^240`, even on nonconsecutive lines.

**Two nested chains.** Write X for the positive-entry lift of γ and `Y=ΔXΔ⁻¹`, `Δ=diag(p,1)`. Let C be the closed positive projective quadrant, including the axes. Use the nonnegative unimodular factorization into `L=[[1,0],[1,1]], R₀=Lᵀ` (R₀ is not the ratio R). The cone intervals of successive prefixes are nested; each step adds one column to the other. The f lines are exactly the successive distinct **second** columns of X's prefixes. Indeed for an f word with exponents `u₁,…,u_j`, EISEN §6 gives

    X = L^(2u₁−1) R₀ L^(2u₂−2) R₀ ⋯ R₀ L^(2u_j−1).

Starting from `e₂`, the second column after the first `R₀` is `(1,2u₁)`; each remaining update satisfies the recurrence of §3 because the first column just after an update is the difference of the new and old second columns. Similarly the h lines are `Δ⁻¹` applied to the successive distinct **first** columns of Y's prefixes. Read this half backwards from its terminal identity, thus using g rather than its inverse, and exchange coordinates to turn `B⁻¹,A⁻¹` into `A,B`. These chains include the two axes and the two boundary points of `X C`. All the lines lie outside the open interval `int(X C)`, since a boundary of a larger nested interval cannot be inside a smaller one.

Consequently for any product with factors `X₁,…,X_m` the set of lines is the union of

    P_j S(X_{j+1}),   0≤j<m,    P_j=X₁⋯X_j,   S(X)=both chains above.    (10)

This follows from concatenation of the nonnegative words on both sides, or because merging two adjacent runs of the same letter identifies their fixed directions. The j-th set is in `P_j C` but outside `int(P_{j+1} C)`. This is the nesting used below.

## 9. Universal locality (PROVED rel. EISEN §§6,8,10)

**Theorem.** There exists an absolute integer L such that for every p, every list of factors in EISEN's paired-positive based cone and every product of that list, if six lines give a successful extraction, the *same* six lines up to projectivity already occur in a block of at most L consecutive factors. The factors need not be distinct, bounded trace, bounded winding or chosen in advance. The argument does **not** place the six lines in a bounded number of individual runs.

**Bounded partial quotients for the two chains.** All `L,R₀` runs of both X and Y have length ≤`2p` (here X may be the entire product). To see it, realize the paired words by a geodesic as in EISEN §10. In either chart it never crosses a common slit (directions opposite). A standard slit is common after a prefix if one endpoint reduces to the distinguished line mod p: ∞ in the f plane, 0 in the g plane, by the determinant test of EISEN §8. Neither tape can contain p consecutive copies of a letter or p consecutive copies of one alternating pair. Indeed each such block acts on the projective line mod p by a nontrivial parabolic; it fixes one endpoint of the first slit, and its orbit on the remaining lines has length p. For A,B the fixed points are 0,∞; for AB,BA they are 1,−1, incident respectively to the A exit `[0,1]` and B exit `[∞,−1]`. Inverting the blocks uses the incoming slits, incident to the same fixed points. With the preceding prefix applied, one of these slits would have to be common. Thus each exponent `u_i<p`, and any `2p` contiguous unit exponents are excluded. The displayed factorization of §8 and its exchange now give the bound (an `R₀` run of length k requires `k−1` internal unit exponents).

**Separation at a fixed height.** Give each rational line in C its primitive nonnegative integer column v and height `h(v)=‖v‖₁`. Choose a real vector ξ of norm 1 in the positive quadrant by continuing X's `L,R₀` chain indefinitely with alternating letters starting with the opposite of its last letter. The nested intervals shrink to one point since the endpoint heights tend to infinity and consecutive determinants are 1. The heights of the two columns at any stage have ratio at most `2p+1` in either order; before a new run the column about to be increased is the smaller. For every line in (10),

    p^(-4)/h(v) ≤ |[vξ]| ≤ p^4/h(v).                                (11)

For the lower bound (valid for all rational lines in C) stop at the first time both column heights exceed `2h(v)`. The larger is then at most `4(2p+1)h(v)`: immediately before this step the smaller was ≤`2h(v)`. In that basis v has nonzero integer coordinates of opposite signs, since otherwise its height would be too large. The coordinates of ξ are nonnegative and their sum is at least the reciprocal of the larger column height. Take determinants. For the upper bound on the f chain use the stage with v as a column: the other column has height at least `h(v)/(2p+1)`. For the other chain use that Δξ lies in the final Y interval. Pull an enclosing column pair back by `diag(1,p)` representing `Δ⁻¹`, and reduce both to primitive columns. The absolute determinant is now at most p and the height ratio at most `p²(2p+1)`: in fact each original primitive height changes by a factor between `1/p` and p. The resulting bound `p³(2p+1)/h(v)` can be sharpened directly: before either reduction the determinant is p and the height ratio at most `p(2p+1)`; reducing the v column only decreases `h(v)|[vξ]|`. This gives (11).

It follows for distinct lines, `h(v)≤h(u)`, `T=h(u)/h(v)`, that

    p^(-5) T ≤ |[vu]| ≤ p^5 T.                                      (12)

Expand along ξ using the functional `x+y` to see the upper bound and the lower bound `T/p⁴−p⁴/T`. If `T<2p⁴`, use integrality instead.

**Middle four, then the outliers.** Sort the six selected lines by height `h₁≤⋯≤h₆`. By (12) the absolute ratio R on lines 1,2,5,6 in that order is at least `p^(−20)(h₅/h₂)²`, so `h₅/h₂≤p^130` by §8. Hence all determinants among the middle four are `≤p^135`. To bound the others use the projectivity to the target, which in the following computation needs no bounded choice of matrix. Take an outlier u. Let A,B,C,D be the target representatives of `v₂,v₃,v₄,u` respectively. Then u is projectively

    [AC][DB][v₄v₃] v₂ + [CB][AD][v₂v₄] v₃.                         (13)

Indeed expand C,D relative to A,B and use the known images of the first three points. Both coefficients are integers of size at most `p^375`. The displayed integral vector is nonzero and is a multiple of the primitive u. Therefore `|[v₂u]|≤p^510` for either outlier. By (12) this gives `h₆/h₁≤p^1030`.

**Back to factors.** Put `H_j` equal to the smaller column height of `P_j`. Every ray in the j-th set of (10) has height at least `H_j` by unimodularity. Its height is at most `p⁶ H_{j+1}`: for f use the height ratio at the end of the larger prefix and monotonicity of column heights. For g the conjugated prefix `ΔP_{j+1}Δ⁻¹` costs at most p in maximum height, and pulling the line back at most another p. Every three consecutive factors have every entry ≥p by the elementary product (all entries are positive and the middle factor has lower left ≥p). Hence `H_{j+3}≥p H_j`. If the earliest and latest contributing sets have indices j,k, this bounds `⌊(k−j−1)/3⌋≤1036` when `k>j`. Thus for example 3200 consecutive factors suffice. Strip `P_j` by projectivity. ∎

## 10. A supplied positive submonoid that never extracts (PROVED rel. §§1,8–9, finite test below and Dirichlet)

**Theorem.** There exists a reduced progression contained in `1 mod 840` such that for every sufficiently large prime p in it there are two paired-positive based θ returns of windings **2 and 3** from which **no** product, even adjoining reversal and Fricke, admits a projective six-ray extraction. No onset is evaluated (the finite rational-function argument is in principle effective). The winding semigroup of this supplied submonoid consists of every integer ≥2. In particular unbounded trace, arbitrary powers, the entire conductor-one-gap winding law and the option to pay by either ET type do not force a successful extraction of this kind. This is a scoped barrier, not a prime zero: other generators can be available, and in fact we can keep a known solution on the progression by another congruence.

Take `p₀=3361` and the positive lifts and f words

    X₂=[[893225,528],[1774608,1049]],    A B^38 A B^2 A^846,
    X₃=[[896027,514],[1727554,991]],     A B^7 A^5 B A B A^872.

Use the lifts with the displayed positive matrices for projective computations (X₃ has a minus sign in the actual shear word). Both satisfy `ΔXΔ⁻¹=Xᵀ`, so taking the second tape gives the first in reverse order with exchanged letters. Reversing a word interchanges the diagonal entries, and the Fricke operation `X↦(ΔXΔ⁻¹)ᵀ` fixes each of these and their reversals (it reverses the order of factors). These four are the full alphabet used below.

**Exact finite check at 3361.** At this level use a sharper bound on the middle four, sorting the six selected rays by set index in (10). If indices 2 and 5 differ by at least 3, strip the prefix ending just after index 2. The first two rays now have coordinates of opposite signs or a zero coordinate, while rays 5 and 6 are in `B C`, B a product of at least two subsequent factors. If m is the least entry of B and a is a representative of one of those first rays, `|[a,Bx]|≥m‖a‖₁‖x‖₁` for any x in C. Using determinant one on the last pair gives absolute R at least `m²` on these four. Every pair-product entry is ≥1,018,748, whereas the maximum target absolute ratio is 122,449,611,601. Thus rays 2 through 5 all come from at most **three** consecutive factors. A shorter block can be padded by (10).

`scripts/z116_windsemi_shells.py` exhausts the 15 triples at 3361 by the bound in §8 and exact division. It constructs the corresponding lines by (9) and computes all ordered quartet ratios (738 distinct). On all 64 three-factor blocks it tests all 2,480,864 unordered quartets of distinct lines using one order per quartet, since all target orders are allowed. **Zero** ratios match. Thus the middle four do not exist. This check is on products of unbounded length by the preceding argument, not an extrapolation from length three.

**Progression transfer.** In each original matrix with top right b, bottom right q replace the top left by `(1+p b²)/q` and lower left by `pb`. For primes `p≥p₀` congruent to `p₀` modulo `840·1049·991`, this simply appends `A^{b(p−p₀)/(2q)}` on the right. Thus the same positive forms, Fricke invariance and windings persist. For each of the finitely many products of at most 3200 letters the ray representatives can be taken rational functions of p by (10), using the two fixed run lists with affine exterior exponent and the two tapes of §2. Use **distinct slots** in the merged word; these are distinct also at `p₀`, by total turn π in §3. It is immaterial how many templates this gives; no such enumeration is required.

For each choice and order of six slots compute `x(p),y(p),z(p)` as p/4 times the three successive ratios of §8. These rational functions are regular at `p₀`. Enlarge the modulus by every denominator of every coefficient of these functions that are polynomials, retaining the residue of `p₀`. The resulting progression stays reduced by the coprimality check below. If extractions worked infinitely often, §9 and finiteness would give one fixed template paying infinitely often. Each function must be a polynomial: after Euclidean division the polynomial part takes values of bounded denominator, while a nonzero proper fraction tends to zero without vanishing eventually. The ES identity is then an identity of rational functions. At `p₀` the values are positive (the successful cyclic order persists, since the total projective turn is π and the slots stay distinct). They are integral there by the enlarged congruence, so (9) and the three consecutive ratios contradict the finite check. Dirichlet supplies a positive-density set of primes. For instance one can also keep the known II solution class at 3361 with `(a,c,D)=(5,1,5)` by including `4acD−1=99` in the modulus (`99b=p+5`).

**Coprimality check.** Here care is needed: adding even one factor `p₀` to the modulus would invalidate the transfer. With formal parameter T in place of p, we show that every chord determinant can be represented by a polynomial over `ℤ_(p₀)` with **nonzero reduction** in `𝔽_{p₀}[T]`. It suffices to do this with a consistent choice of polynomial columns per line, since rescaling cancels in R. Then every polynomial value-function `T R/4` has coefficients in `ℤ_(p₀)` by Gauss's lemma: the denominator polynomial has content a unit locally.

In (10) assign the inner ends `X e₁,X e₂` to the next shell, appending one dummy letter if needed. The local f lines at an original generator are constant vectors from the recurrence in §3 (its final exponent is not used); those at a reversed generator are the reversed-word centers at `p₀` acted on by `L^{(T−p₀)b/q}`. The g lines come from the other f list by `(u,v)→(v,Tu)`, by transposition and exchange as in §8. All local representatives have degree ≤1 in T. Thus to have a vanishing chord after reduction, two lines from a single list would have to coincide over `𝔽_{p₀}(T)`, or a product of length k≥1 would take a local line from a later shell into an earlier one. The earlier list is the one for the first letter of this product. The common prefix cancels by determinant one. For `k≤6`, including the within-list case, the script tests simultaneous equality after reduction at `T=1,2,3` and finds none. At each evaluation each representative is nonzero, as checked by the script.

For longer products work directly over `𝔽_{p₀}[T]`. Each unreversed matrix is

    [[1/q,b],[0,q]] L^{Tb/q},

and each reversal is `L^{Tb/q} [[q,b],[0,1/q]]`. After merging adjacent factors of like kind, the lower shears have nonzero slope, and each intervening constant upper triangular matrix has nonzero upper right. Indeed mergers have length at most two and the script checks `b/q+c/r ≠ 0` and `qc+br ≠ 0` mod `p₀` for all choices `(b,q),(c,r)`. At length ≥7 at least four lower shears remain. Apply the product from the right to a primitive polynomial vector (divide out its polynomial gcd) of degree ≤1. Once the first coordinate has degree at least the second, a lower shear raises the degree by one and the next constant upper triangular factor restores first-coordinate dominance; all subsequent lower shears raise degree. Otherwise the first is zero or a constant. A zero first coordinate is handled by the next upper factor since the second is nonzero. A constant first coordinate can cancel the linear term in the second coordinate only by leaving a constant pair; if it does not, the next upper factor restores dominance. Thus even allowing one cancellation and one zero first coordinate, four lower steps give degree ≥2, unaffected by a final invertible constant factor. The vector remains primitive by determinant one and hence cannot be projectively equal to a line represented in degree ≤1. This proves the check.

**Replay.**

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_shells.py | diff -u data/z116/windsemi/shells.txt -
```

## 11. Two period readings of a Type II label (PROVED)

**A different attempt at forcing.** Following the inverse classes in HPARITY's z116 live work, use `[x]={x,x⁻¹}` in the prime field. The character is only a sign. We now use the actual integer lift of §5 to identify the whole payment at one label, without having to search the divisors of the level, then use a noncommuting word to show that lifting the inverse representative cannot introduce a third payment. No priority claim; compare MINWIND §7's uniqueness for a **different** invariant (the trace sum of denominators divided by p).

Use the primitive representation of (2) II with `gcd(a,b)=1`. Identify `(a,b)` with `(b,a)` when counting triples. This gives exactly one parametrization per unordered Type II triple: the two p-divisible denominators in §1 have ratio a/b, and the remaining denominator `Dab` and either of those denominators then fix D and c. Indeed `a,b<p` by `p≥4ab−a−b`, so `p∤ab`, and `p∤D` by the same size bound (if `D≥p` then `4Dab−a−b>p`). If given a nonprimitive tuple, its gcd g divides c by (2); divide a,b,c by g and multiply D by `g²`, keeping the denominators. The following claims concern the primitive parity of c, **not** that of its multiples.

Put

    e=(a+b)/c,    q=4Dac−1,    r=4Dbc−1,    m=4Da².

Then `p=e q−m`, `q b=p c+a`, `r a=p c+b`, `qr=1+4p D c²`. Thus the label of the triple is `[a/b]=[q]`. We can choose `a<b` (e≥3 excludes equality in the primitive form); then `q<p` since `4Da(b−a)>e` implies `m<p` and `q=(p+m)/e`. Moreover `⌊r/p⌋=⌊c/a⌋` since `b<p`.

For a unit x define the integer lift, with least positive residues,

    4T_p(x) = Σ_{1≤j<p} (−1)^{j+(xj mod p)}.

By K reciprocity in §5 this is `−K(2i,p)=2H_p(i)−2` if `2i≡x`; H is odd. It is invariant under inversion and changes sign under negation. At `p≡1 (8)` its parity detects the quadratic character: T odd iff x is a nonresidue. Thus the mere condition **positive odd T** holds at exactly `(p−1)/4` residues, not at just the Type II labels.

**Theorem.** With the primitive data above, in either orientation, and Φ as in §5,

    4T_p(q)+3 = e + 4D·[c even],
    9−Φ([[q,4D c²],[p,r]]) = e + 4D.                               (14)

Both formulas also apply to any integer `p≡1 mod 4`, `p>1`, with primitive data of (2) II. In particular T is strictly positive on all Type II labels at primes 1 mod 8: e≥3, and when c is odd, ab even implies `e≡7 (8)`. **Not a Type I rule**: at 73 the I tuple `(2,21,1,10)` has `4T_p(a/b)=−4` by direct summation.

**Proof.** Since q is odd and prime to p, the parity in the sum is that of `⌊q j/p⌋`. Counting thresholds gives

    4T_p(q)=p−1+2Σ_{h=1}^{q−1}(−1)^{h−1}⌊ph/q⌋
            =e−m−1+2Σ_{h=1}^{q−1}(−1)^h⌊mh/q⌋
            =e−2−Σ_{k=1}^{m−1}(−1)^{⌊qk/m⌋}.

In the second line use `p=eq−m`, with `(m,q)=1`; in the last, summing from `h=⌊qk/m⌋+1` through the even endpoint `q−1` gives 1 exactly when that floor is odd. Now `q/m=c/a−1/m`. Write `k=ah+j`, `0≤j<a`, `0≤h<4Da`, and `s=cj mod a`. The floor is

    ch+⌊cj/a⌋−[h≥4Ds]

for k positive. Include the term −1 this rule would give at k zero. For odd c each h-sum vanishes, as both the switch and endpoint lengths are even. For even c, a is odd, and `⌊cj/a⌋≡s (2)`. Summing the h-rows gives `Σ_{0≤s<a}(−1)^s(8Ds−4Da)=−4D` by `(a,c)=1`. Remove the spurious −1. This proves the first formula.

For the second, writing `L=[[1,0],[1,1]]`, `R=[[1,1],[0,1]]` (from here R denotes the shear), the matrix is

    L^e Π,       Π = −I + 4D (c,−a)ᵀ (a,c).

Projectively Π is conjugate to `R^(−4D)` by any integral unimodular matrix with first column `(c,−a)ᵀ`. Thus the limit of `Φ(Π^j)/j` is `−4D` by bounded defect. All positive powers of `−Π` have positive lower left, so the Φ product law gives `Φ(Π)=3−4D` (Φ is projective). Since `Φ(L^e)=3−e` and the product correction using Π is +3, this gives (14). ∎

## 12. Two candidates, no divisor search (PROVED)

For `q=4C−1`, `1<q<p`, `(p,q)=1`, write `r₀` for the inverse of q in `[1,p)` and `t₀=(qr₀−1)/p`. Define

    S=4T_p(q)+3,           K₀=9−Φ([[q,t₀],[p,r₀]])−S,
    U=(qS−p)/4,            V=(t₀+q K₀)/4.                            (15)

Then **all positive divisors** `u|C²` with `4u≡−p mod q` are given by the following two tests:

* Include U if it is positive integral and divides `C²`.
* Include `C²/V` if V is positive integral and divides `C²`.

These can be evaluated by Euclidean algorithms and two exact divisions. They make no primality or factorization demand on C. They do not say how to choose q.

Indeed write any such divisor uniquely as `u=D a²`, `C=D a c`, `(a,c)=1`, by reducing `u/C=a/c`. Then `b=(pc+a)/q` is integral since `4u c=(q+1)a`. We have `q b=p c+a` and hence a tuple of II shape. At primes `(a,b)=1` by this equation, `(a,c)=1` and `a<p`. Even for composite p the two calculations of (14) only need `(a,c)=1`, as is clear from their proofs. For odd c, (14) gives `U=u`. For even c write `r=r₀+v p`. The matrix in (14) is `[[q,t₀],[p,r₀]]R^v`, whence `K₀=v` and `V=D c²=C²/u`. Conversely U has the correct congruence by definition, and `4pV≡−1 mod q` gives the correct congruence for `C²/V` since `4C≡1`. The q search covers all Type II by §11. Equivalently for the second test one can take the U reading with any level `n>q`, `n≡1 mod 4`, `np≡1 mod q`: the divisor variables exchange and at least one of a,c is odd.

In particular **at most two divisors of C² can occupy any single residue modulo `4C−1`**, one per c parity. A nonunit residue is empty, and for a unit residue choose a positive level p in the required class mod q and 1 mod 4. Both parity readings in (14) are valid for that choice. This also shows precisely when collisions occur. Suppose there are two; use `(D,a,c)` for the odd-c one and E for the multiplier of the other. The odd-c divisor is larger by `qE` by (14). On the odd-c lift `K₀=4D+v`, so `V=D c²+qD` and the smaller divisor is `C²/V`. Thus

    E = D a²/(c²+q),           D a²−4DE a c−E c² = −E.                 (16)

Conversely if (16) holds with c odd and D,E,a,c positive, `(a,c)=1`, then `D a²` and `E c²` are distinct divisors of `C²` congruent mod q: `C²/(E c²)=D(c²+q)`. All such pairs arise from `(a,c)=(0,1)` by iterating

    (a,c) ← (a,c+4Da),    then    (a,c) ← (a+4Ec,c).

That is, from a reduced pair `(x,y)` the predecessor is `c=y+4Dx`, `a=x+4Ec`. In particular start with `c=1, a=4E`. To verify descent put `x=a−4Ec`; then `D a x=E(c²−1)`, so `0≤x<c`, and `y=c−4Dx` satisfies `E c y=D x²+E`, hence `0<y≤c`. The pair `(x,y)` satisfies the same equation, with smaller first coordinate; the zero first coordinate forces y=1. The inverse operations preserve gcd and odd c.

## 13. No third payment from the inverse representative (PROVED)

**Theorem.** At every prime `p≡1 mod 4`, for each inverse class `[x]` there are at most two unordered Type II triples with that label, one per **primitive** c parity. In the case of two, their integer pairs `q,r` of §11 have a common entry and their data at that entry are given by (16). For example at 41 the primitive tuples `(1,11,4,1)` and `(3,4,1,1)` share the actual entry 15. Nonprimitive copies `(ga,gb,gc,D/g²)` for `g²|D` do not give new triples.

It suffices to rule out two triples whose smaller entries `q₁,q₂` are distinct and whose larger entries are both ≥p. Otherwise either they share the same small entry, or one unwrapped pair contains both residues themselves. Since all small entries are <p, the shared entry is then available for §12. In particular a pairwise-sharing family must have a common entry: the pairs join the two residue classes, so cannot form a triangle (a singleton class has just one possible small entry).

Suppose we have two such wrapped triples. Then `r_i=q_{3−i}+v_i p`, `v_i=⌊c_i/a_i⌋` positive multiples of 4. Suppress i and put `s=c−va`, `0≤s<a`. Write `P=[[q,t₀],[p,r₀]]`. The two P words are reversals of one another: reversing a nonnegative unimodular word in L,R interchanges its diagonal entries. Let τ exchange L,R, so transposition is reversal followed by τ.

**Word formula.** For `s>0` let U₀ be the unique nonnegative unimodular word carrying `(1,1)` to `(s,a)` (subtractive Euclid), and put `W=τ(U₀)`. Then

    P = Z W R L^{4D−1} R Wᵀ,       Z = L^{e−1} R L^{v−1}.             (17)

If `s=0`, then `a=1` and `P=L^{e−1} R L^{v−2} R L^{4D−1}`. To see the formulas put `J=diag(1,−1)`, `F=[[0,1],[1,0]]`. For V carrying `(1,1)` to `(c,a)`,

    J Π F = [[4Dc²,4Dac−1],[4Dac+1,4Da²]] = V L R^{4D−1} L Vᵀ

by multiplication (the skew part is preserved by determinant one). Here `V=R^v U₀` if s is positive, `R^{v−1}` otherwise. Now `P=L^e Π R^{−v}`, `L J R^v=R L^{v−1} F` and `F U₀ F=τ(U₀)`, proving (17) and its boundary case.

By (14), `k=e+v+4D=9−Φ(P)` is common to both orientations (use the nonnegative word law `Φ=#R−#L+3`). The length is `k−2` at `s=0` and `k+2|W|` otherwise. Thus the boundary case would occur on both sides, impossible since the first and reversed final L runs have respective lengths 2 and 3 modulo 4. Otherwise `m=|W₁|=|W₂|`.

In the common word `P₁=reverse(P₂)`, its prefix of length m is `τ(W₂)` and likewise with indices exchanged. Thus `W₂` is the length m prefix of `(τ(Z₁) Z₂)^∞` and similarly `W₁` of `(τ(Z₂) Z₁)^∞`, by successive substitution. In particular `Z₁ W₁` begins the periodic word `(Z₁ τ(Z₂))^∞`. Remove the first and last m letters of the common word. What remains satisfies

    A₁ R L^{4D₁−1} R = R L^{4D₂−1} R reverse(A₂),

where `A_i` is the length `|Z_i|` segment starting at offset m (zero-based) of `(Z_i τ(Z_{3−i}))^∞`. The two displayed central blocks cannot overlap. Any overlap of more than one letter is impossible since their only R letters are their ends (and both outside pieces are nonempty). An overlap of one would put the second R of the initial block at position `|Z₁|≡2 mod 4`, whereas it is at `4D₂≡0 mod 4`.

Thus the initial `R L^{4D₂−1} R` occurs inside the first periodic word beginning at m. The three possible nonzero L-run lengths in a period are `e₁−1, v₁−1, 1`; only `v₁−1` is 3 mod 4. So `v₁=4D₂` and m is congruent to `e₁−1` modulo the period. Similarly `v₂=4D₁` and `e₂=e₁=e` by equality of k. We obtain `U₀` of the first word as `(Z₂ τ(Z₁))^j L^{e−1}` for some nonnegative j. Acting on `(1,1)` modulo e the last factor gives `(1,0)`, and `τ(Z₁)` sends that to `(0,1)` while `Z₂` sends it back. Hence `e|a₁`, contradicting `(a₁,b₁)=1` and `e|a₁+b₁`. ∎

**Replay (EVIDENCE).** Single lane engine, all residue classes for `C≤200` (2,542 singletons, 207 doubles), full label comparisons against EISEN's primitive tuples at the indicated small controls, one witness per remaining (★) zero. These results restrict a **supplied** label: no means of selecting a paying one from all x has been proved. A direct obstruction test at the label now has two scalar divisor candidates, not an unrestricted family of lifts. It still needs an exact divisor of `C²` at a moving C (B2).

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_labels.py | diff -u data/z116/windsemi/labels.txt -
```

## 14. A rigidity gap for coupled periods (PROVED, includes a small polynomial check)

There is a positive exit requiring **no** exact match of either period in (15). A strict inequality suffices. Here q, p, C are as in §12, allowing any `p≡1 (4)`. Write k for the least positive representative of −p mod q. Then, for `U,V>0`,

    UV/(4C³) ≤ 9/16   or   UV/(4C³) = 1.                            (18)

The latter (a peak) occurs iff `2k | q+1`. The sharp second value is attained at `(q,k)=(7,5)`. Thus **if** at a Jacobi-negative q one gets above 9/16 with both periods positive, one gets Type II. This is a relative gap, not an absolute error of one integer.

**Which family?** At a peak put `h=(q+1)/k`. If `4|h` take `(a,b,c,D)=(k,(p+k)/q,1,h/4)`. Otherwise h is 2 mod 4, k even, and Jacobi `(p/q)=−1` forces `4|k`. Indeed every odd divisor of `q+1` has symbol +1 by reciprocity; if k were 2 mod 4, `q≡3 mod 8` would give `(p/q)=+1`. Take `(a,b,c,D)=(1,(1+ph)/q,h,k/4)`. These solve (2) II. Conversely the two lines `c=1` and `a=1, c≡2 (4)` give negative peaks when `q=4Dac−1<p`, by the same symbols (in the first line k=a, in the second k=4D). The first line can always use the smaller a at primes; q in the second line is automatically <p since `p=e q−4D` and e≥3. In the terminology of `Z60_LOPEZ.md` Lemma L this is a restriction of the prior López Conjecture 1 (U_II): keep branch B and restrict the additional A witnesses to even h. This is a restriction on witnesses, **not** a separation in the existential problem at primes. It also differs from the sign-free U₇ test `q≡7 mod 8, k|q+1`.

**Path rule.** Put `w=k⁻¹ mod q` in `[1,q)`, `G=[[k,(kw−1)/q],[q,w]]`. Read its nonnegative L,R word from left to right with counters `u=1,v=2`. At every letter inspect the current bottom row `(i,j)` **before** multiplying:

* L adds one to u if j is even, to v otherwise.
* R subtracts one from u if i is even, from v otherwise.

Then

    4U=q u+k,             4V=q v+w.                                  (19)

In particular the values are unchanged under `p↦p+4q`. The counters can be updated by whole runs (ordinary Euclid, not time proportional to the run lengths).

To prove this write `p=fq−k`. The threshold count of §11 with m replaced by k gives `S=f+1−H(k,q)` where `H(x,y)=Σ_{j=1}^{x−1}(−1)^⌊yj/x⌋` for x positive (local notation). For two nonnegative determinant-one columns X,Y with X first coordinate positive, `H(X+Y)=H(X)+(−1)^i(1+H(Y))`, where i is the height of X; set `H(0,1)=−1`. This follows by cutting the floor sum at the first coordinate of X: the line to X+Y passes through no other integer height at integral abscissae, and differs from the two joined segments by at most `1/(X₁+Y₁)` (or check Y vertical directly). A primitive column of even height has H zero by pairing. Thus along prefixes one has `u=1−H(X)` if i is odd, `u=−H(Y)` otherwise: when both heights are odd, `H(X)=1+H(Y)` by applying the sum rule to their even-height sum. This proves the first equation. For the second, the matrix of (15) equals `L^f [[0,1],[−1,0]] G`, so `t₀=w` and `Φ=3−f+Φ(G)` by the product law. Thus `K₀=6−Φ(G)−u=3+#L−#R−u=v`.

**Proof of gap.** The word starts and ends with L since k and w are less than q. Let m be its number of L-runs. The normalized quantity in (18) is `(qu+k)(qv+w)/(q+1)³`.

* For m=1, `G=L^q`, `u=1,v=q+2`: a peak with k=1. For `G=L^a R L^b` with a odd one has `k=b+1, w=a+1, q=kw−1`, `u=k,v=w`: again a peak. These account for **every** `2k|q+1`: if `k>1`, then `w=(q+1)/k`.
* For m≥4 let `x_j≥0` be the excess over one of each L length. Fix the actual parity slots and R costs. Bound `u+1,v+1` by evaluating the affine formulas at all `x_j=0`, replacing any negative constant by zero, then adding each `x_j` in its assigned slot. The product has constant ≤9 (before clipping the constants sum to ≤6), linear coefficients ≤`m+1`, and mixed coefficients ≤1. Indeed, the constant in `u+1` is at most `2+(m−1)`, since the first L adds to v. The constant in `v+1` is used as a linear coefficient only if some L-run adds to u. Then at most m−1 L-runs add to v and some R subtracted from v (to make the bottom-right entry even), so that constant is ≤`3+(m−1)−1`. No squares occur. Lower-bound q coefficientwise by replacing R lengths by 1. This gives constant `F_{2m}≥21`, linear coefficients `F_{2j−1}F_{2(m−j)+1}` and mixed coefficients for `j<l` of `F_{2j−1}F_{2(l−j)}F_{2(m−l)+1}`, by multiplying the L,R matrices (`F₁=F₂=1`). The linear coefficients are at least 10 at m=4 and the minimum at least doubles each step (shorten either index by 2); the mixed ones are ≥2. Hence `9q>16(u+1)(v+1)` as u,v are nonnegative here, sufficient for (18).
* Remaining `m=2,3`: a finite polynomial check with **unbounded** run lengths. Start each length at its parity minimum 1 or 2, except that in the already treated m=2 odd-a odd-R case the remaining R lengths start at 3. Add a separate nonnegative variable to each length; the actual variables are even. Fix the slots from the base word. Discard even q and words where u stays negative (no L in its slot and ≥2 R there). This leaves 4 and 15 bases respectively. Evaluate the matrix exactly with the extended lengths, but upper-bound u,v by **ignoring any extra R costs**. Compute the coefficients of

      9(q+1)³−16(qu+k)(qv+w)

  with those upper bounds. They are all strictly positive except the constant at base `(1,2,2)`, which is zero. This proves the bound, since both factors are positive and can only increase with the overestimate. For a reproducible certificate `coefficients()` uses exact tensor interpolation on `{0,1,2,3}` for each variable (multidegree ≤3 since each L contributes to just one slot and G is multiaffine). The row minima are in `peak.txt`. ∎

**Forcing test (EVIDENCE).** All hard primes, all 14 (★) zeros, all 38 G* and 12 R₈ controls in `data/z58/screens/`, and 3361,21841,76441,2238327841,4367159449 have negative peaks with `q≤400000`, using the second branch necessarily on (★) zeros. At 241 the first gives `q=7,k=4,h=2,D=1`, not an 8/241 solution. The square panel and all eight U₇ composite zeros including 4545 miss for `q<p`. The finite replay compares (15),(19) on all unit classes for `C≤150` as well. **Open:** the path rule gives a gap and a narrow exit but not yet any q above the threshold at a prescribed prime. No lower bound on the maximum follows by itself.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_peak.py | diff -u data/z116/windsemi/peak.txt -
```

## 15. Redistributing whole cuts: simultaneous interior contacts (PROVED rel. the stated inputs)

**Attempt.** Go beyond the peaks to a short negative HJ path (`DEDEKIND_ES.md` §4 and `FOREST_CONNECTIVITY.md` §2, so the exit can use either type). Here p is prime, `p≡1 (8)`. This is a change of **whole** paths via two factorizations of a split of p; there is no constraint of keeping run centers, sharing factors with a chosen expansion, or using a bounded-trace difference in the theta group. It is not a descent in θ winding.

Use the path of `notes/z114/WINDMILL.md` §2: a cut is `p=xu+yv` with positive entries, label `A=u/y mod p`, and all cuts of A occur in subtractive Euclid from `(1,1,A,p−A)` to `u=v=1`. Keep negative labels (`χ(A)=−1`) up to sign and inverse; both operations preserve the unordered pairs of summands, by swapping the columns or transposing. A cut is **interior** if all four entries exceed one. Allow a move when two paths have cuts with identical unordered summands; one can require at least one cut interior to remove the automatic contact from the product of two small representatives. Windmill's positive crossings are particular redistributions. The length used below is the lesser of the ceiling or HJ lengths at A and −A, unchanged under inversion. Length ≤3 is called short. For words of §14, `[[q,t₀],[p,r₀]]=L^f [[0,1],[−1,0]]G`, and a peak gives length ≤3 at q: `p=fq−k`, with `k=1` or `q=kh−1`.

**Records and the contact arithmetic.** For the directed label A form its positive records `(a,b)`, starting at `(A,1)` with predecessor `(p,0)` and appending the ceiling quotient times the current pair minus its predecessor, up to but not including the horizontal axis end. Here `a≡Ab`. As in `notes/z110/FREE.md` §1 (coordinates exchanged), these are all lower records of the least positive residue and successive determinants have magnitude p. The cut summands attached to a record are exactly

    K≡0 mod a,       K≡p mod b,      0<K<p;     (x,y,u,v)=(K/a,b,a,(p−K)/b).

Indeed that quadruple works. Conversely in a cut `(u,y)` is a record: for any positive `a′≤u, b′≤y` with `a′≡Ab′`, `x a′+v b′` is divisible by p and at most p, so both inequalities are equalities. Consecutive record determinants imply `(a,b)=1`; the product ab need not be small. To contact a second record `(c,d)`, use either order for c,d and replace a,b in the congruences by `lcm(a,c), lcm(b,d)`. This is an exact one-variable CRT test. To require interior on the first side add `a,b>1, K>a, p−K>b`, similarly on the second.

**Bound on record products.** If the HJ length at A is r then some record has

    ab ≤ p/(p^(1/r)−2)                                               (20)

when the denominator is positive. Write `a₋,a₊` for the preceding and following first coordinates and similarly for b. At the digit H, `p=a₋ b−a b₋=H ab−a₊ b−a b₋`. Use a largest digit: the product of the r digits is at least p by the recurrence. The estimate does not need `ab<p` at every record (indeed `A=p−1` gives the records `(p−b,b)`).

**All negative vertices have diameter ≤3 without the interior restriction.** By pigeonhole use a signed slope `±A` with a positive primitive ratio `a/b` in which `a,b≤⌊√p⌋` (use a smallest circular gap among the first `⌊√p⌋+1` multiples, starting at zero). Since `ab<p` this is a record by the determinant test. It gives a split by CRT. A negative prime divisor of a or b is available, and at that split its path occurs by taking the prime itself for u and 1 for y, after interchanging summands if needed. All such primes see each other through their product. This enlarges the positive-chamber graph, which need not be connected in `WINDMILL`.

**Simultaneous contact theorem.** Let `θ=1/(4√exp(1))`. Fix `3≤m≤6` and `0<β<1/m−θ`. At every sufficiently large p take q the least nonresidue. For a prime `p^β<t<2p^β`, `t≠q`, use the negative path with representative

    B=X/t,      X=q if χ(t)=+1,  X=2 otherwise.

These give distinct orbits. Take **any** family of J negative orbits of length ≤m. All but `O_β(J)` of the indicated primes t work simultaneously for the whole family: each chosen orbit has at least

    p^(1/m−θ−β−o(1))

common unordered splits with B, **interior on B**, between distinct vertices. For example for short paths one can take β=0.18; thus one may prescribe any `J≤p^0.17` of them and still get almost all of the anchors t. No count of short paths is assumed. The estimate is a worst-case lower bound for each contact.

**Proof.** By the classical Burgess–Vinogradov bound `q≤p^(θ+o(1))` (as in `notes/z86/WILD.md` §2). By product size, congruence up to sign or inverse between two anchor ratios is rational equality up to sign or inverse, which forces the same prime. Exclude these coincidences with the J vertices, at most J primes. For each vertex choose a record from (20), excluding also the `O_β(1)` primes t dividing ab. Orient so that `(b,X)=1` (X is prime and `(a,b)=1`). Apply CRT with `c=X,d=t`. The two moduli are coprime, their product at most `abXt≤p^(1−1/m+θ+β+o(1))`. Hence the count follows even after throwing away K=X or `p−K=t` and allowing for ordering. Here `(X,t)` really does give a cut of B at every such split by substitution. Nonemptiness of the t range for the example follows by PNT. ∎

**What one must still force.** For instance at length three the records of `[[f,h,k]]` are `(hk−1,1),(k,f),(1,fh−1)`. Asking for an earlier short neighbor of the least length-four negative therefore asks for the usual negative equation `p=fhk−f−k` (or the length-two boundary), **plus** the displayed CRT compatibility with one of those records. The theorem makes such compatibility abundant from other starting paths **if** a short word exists. It does not choose f,h,k or by itself imply the move from a minimum. Unlike pure graph connectivity it specifies both input and output scales and puts the anchors in the interior, but counting the required short neighbors is still B2.

**Descent screen (EVIDENCE).** Order by length, breaking ties by the least representative up to sign and inverse. In the hard and (★) panel plus 76441, 2238327841 and 4367159449, every length-four negative has an earlier negative neighbor if at least one cut must be interior. Same-length moves are necessary at 2521 (2 starts), 9601 (2), 83449 (1), 1726201 (4). Both-interior fails even for the least start at 409,2521,21841,1726201,5212561,76441. The two large controls have respectively 934 and 978 length-four starts; no ties needed there. `cut.txt` gives both escapes from the EISEN §3 examples (938→328 at 5569 and 84→59 at 409), and composite minima 4 at 105 and 3 at 4545 (I allowed). Squares have no negative unit; see §14 and `WINDMILL` §1 for 8/241 and scope at 131. This is a screen for a **proposed** order, not a proof of descent.

**Replay.** For length four `[[a,b,c,d]]` take the smaller `t=ab−1≤cd−1` by reversal. Then `p+t=d(tc−a)`, and `p=(ab−1)(cd−1)−ad≥t(cd−1)/2` since `a/(ab−1),d/(cd−1)≤2/3`. Thus `t≤2√p`, and each `v=(p+t)/d` recovers a as `−v mod t`. Similarly at length three take the smaller outer digit t, using `p+t=d(bt−1)`. A single exact engine checks against direct HJ scans up to panel level 83449, and against direct path intersections at panel levels <10000.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_cut.py | diff -u data/z116/windsemi/cut.txt -
```

## 16. The two parabolics on a Hardy pair (PROVED)

Return to Γ(2), not HJ. There are **two** parabolic traces on a paired lift. One gives HPARITY's rectangles; the other is a signed relation and can be coupled to the first to give an ES exit. In particular the two successive traces need not use the same lift. I use the terminology of the concurrent `notes/z116/HPARITY.md` §2, equation (2.1); the correspondence and period calculations below are direct.

Fix `p>1, p≡1 (4)`, coprime positive i,y prime to p. Write `s=i+y, m=4iy`. Take **any** positive lifts (not necessarily least)

    d≡−s/p,    f≡−ps   (mod m),     c=(pd+s)/m,    r=(f+ps)/m.

Use the signed M in (8) of §7, and N as follows:

    M=[[1−4cy,2pc],[2d,1−4ci]],      N=M B^(−r),
    tr N=2+4δ,            δ=rd−cs=(df−s²)/m.                          (21)

Let `H=H_p(i)+H_p(y), J=J_i(p)+J_y(p)`. For j=i,y take `x_j=(4j)⁻¹ mod p` in `[1,p)`; set

    F*=Σ_{j=i,y} (x_j+p J_{x_j}(p)),     L=(F*−pr−c)/p,

with multiplicities. Section 7 gives the three readings

    Ω(N)=1−2H,         α(N)=J−H,         β(N)=L−H.                    (22)

Indeed the first two are unchanged from M. In (8) the bar negates β, `β(W_j)=H_p(j)−J_{x_j}(p)` and the remaining B exponent is `(x_i+x_y−c)/p−r`.

**Positive trace.** At `δ=0`, write `d=T D², f=T C², (C,D)=1`, uniquely by `df=s²`. Then

    i+y=TCD,       C+pD=Uiy,       4|TU,                             (23)

precisely the rectangle with coprime first direction i,y and primitive second direction C,D. Indeed `4c=TD(C+pD)/(iy)` and `4r=TC(C+pD)/(iy)`, and `(T,iy)=1`. No unit assumption on D modulo p is needed. Conversely substitute (23). The three readings are

    U mod 4       H         J         L
       0          0         T         0
       2          T         0         0
      odd         0         0        T/4.                            (24)

Thus the third coordinate, not just H,J, sees the rows in which U is odd. This uses full positive lifts for d,f; reducing them modulo m can lose the rectangle entirely.

To prove the table, compute

    N=I+(T/2)(−Uy,2D)ᵀ(2D,Uy).

Let g be the gcd of the vector. As `(Uy,D)=1`, g is 1 if U odd (then i,y odd), 2 otherwise (then C,D odd). Dividing the vector by g gives a primitive cusp with positive unipotent exponent `h=Tg²/4` in the convention `I+2h(a,b)ᵀ(b,−a)`. Up to conjugation by Γ(2) the parity classes of the primitive vector give `A^h, B^h, (AB)^(−h)` projectively for even–odd, odd–even and odd–odd respectively. Indeed primitive columns with the same parity can be completed to congruent unimodular matrices by tweaking the second column, then compare the representatives `(0,1),(1,0),(1,1)` by multiplication. Thus the exponent sums are `(h,0),(0,h),(−h,−h)`. For a positive exponent with nonhorizontal cusp `Φ=3−2h` by the same bounded-defect and equal-sign powers argument as in §11. Hence Ω is 1 in the first two cases and `1−2h` in the third. The three parity classes correspond respectively to `4|U`, U odd, and `U≡2 (4)` (in the last case T is even and i,y odd). Now (22) proves (24).

**Negative trace.** At `δ=−1`, take `i<y`; now `df=(y−i)²`. Write `d=T D², f=T C², y−i=TCD` with `(C,D)=1`. Then T,C,D are odd. Indeed if i,y were both odd, `s≡2 mod 4` would make both d,f equal 2 mod 4 and `4|y−i`, impossible; `4|s` would give the opposite contradiction. Directly

    cs=1+rTD²,   rs=p+cTC²,   X=rD+cC,   Y=rD−cC,
    2ci−1=TDY,      2cy−1=TDX,     2iX=pD+C,     2yY=pD−C,
    N=−I−2T(X,−D)ᵀ(D,X).

In particular `X,Y>0` and odd, `(X,D)=1` by `cs≡1 mod D` and `(C,D)=1`. Thus N is projectively conjugate in Γ(2) to `(AB)^T`; the exponent is **positive**, with Φ now `2T−3` and Ω `2T−1`. This gives the second parabolic rule

    H=1−T,           J=1,           L=1.                             (25)

The signed relations alone do not mark a rectangle at this pair. In particular an odd square can have negative trace, but not `T=1` there: by (5) at a square H is 2 mod 4. In all formulas the third reading is symmetric in the two lifts after moving the explicit terms to the left:

    W = (m F*−(p²+1)s)/p = d+f+m L.                                  (26)

## 17. Coincidence: a positive exit and its exceptional Pell locus (PROVED)

**Theorem.** Suppose `p≡1 (8)` is prime. For `i<y≤969i` as above, the following are equivalent:

* On the same pair i,y there is a lift of each trace `2,−2` in (21).
* Equation (2) I or II holds with `(a,b,c)=(i,y,1)` and some positive multiplier.

Without the ratio restriction the second still implies the first; the extra possibilities are described by two solutions of the **same** Pell equation below. The criterion is not that some unmarked parabolic exists; both channels on the same pair are needed. This is a relative-width statement about a supplied pair, not a way to find it.

**Proof.** In II the residue for d is 1; take that lift and `f=s²,(y−i)²` successively. These f have the correct residue; the difference is m. For I interchange d and f. Conversely, if both traces occur, (24) and (25) force `H=0,J=1`, both T equal 1 and `4|U` in (23). Thus the positive pair of lifts is `(D²,C²)` with `CD=s`, and the negative pair is `(b²,a²)` with `ab=y−i`, using local variables a,b. If any of those four roots is 1 then one residue is 1 and we get (2) as claimed.

Assume none is 1. Reflect both pairs if necessary to have `D<C` (they are coprime); the symmetric difference in (26) is unaffected. Then `D²≤s<m`, `b²≡D² mod m`, and equality would give `D²(C²−a²)=m`, impossible by `(D,m)=1`. Thus `b²=D²+j m` with `j≥1`. The crucial unit difference comes from the cusp readings: by (26), `D²+C²=b²+a²+m`. Hence `C²=a²+(j+1)m`, and using `D² C²−a² b²=m` gives

    (j+1)D²−j a² = (j+1)b²−j C² = 1.                              (27)

Conversely take two positive solutions `(D,a),(b,C)` of (27) with `b>D`, and set `i=(DC−ab)/2, y=(DC+ab)/2`, retaining positive integral coprime i,y and the prescribed p-unit conditions. If the plus pair has the two required residues in one of the orientations then the minus pair does too: (27) gives `b²−D²=j m, C²−a²=(j+1)m` by multiplication. This proves the claimed description before the ratio bound.

For clarity, the positive solutions `(u,v)` of `(j+1)u²−jv²=1` are the iterates from `(1,1)` of

    (u,v) ↦ ((2j+1)u+2jv, 2(j+1)u+(2j+1)v).

Indeed for `u>1` put `t=v−u>0`; then `u(u−2jt)=jt²+1`. The inverse step gives `u′=u−2jt` and `v′=t−u′`, both positive since `u≥2jt+1` implies `jt²+1<ut`. This decreases u. In particular the first nontrivial u is `4j+1`. If j is odd then this first u is 5 mod 8. Also all v are ±1 mod 8 in this case: the first two are 1 and `4j+3≡−1`, and the recurrence has trace `4j+2≡−2`. Since `8|m` and `p≡1 mod 8`, the condition `C+pD≡0 mod 8` is symmetric under reflection and excludes D equal to that first u for odd j. Thus D is at least 29 for odd j (the next u at j=1), and at least 9 otherwise. Finally

    (i+y)²/(iy) = D² C²/(iy) > 4(j+1)D² ≥ 972.

This contradicts `1<y/i≤969`. ∎

**Checks and scope (EVIDENCE).** At `p=3406009` the pair `(10,9701)` admits exactly `(C,D)=(1079,9)` on the plus side and `(11,881)` on the minus side, both T=1. Neither residue is 1. This is a failure of the unrestricted *same-pair* converse only. At the hard panel and all 14 (★) zeros the bounded test succeeds, with I necessary on those zeros. The factors 4 and the odd-square obstruction enter (21)–(25); the 241 match need not pay 8, and 131 is outside the criterion. 4545 has the I hit `(13,1906)` in the arithmetic test, no prime classification inferred. `parabolic.txt` also checks the readings directly by free words and sums at all lifts over boxes `1≤i≤y≤96` at the smaller controls (including squares). Single lane engine. No assertion about every prime having a simultaneous pair.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_parabolic.py | diff -u data/z116/windsemi/parabolic.txt -
```

## 18. A one-index quadratic Hardy exit for either type (PROVED; small coefficient check)

**Theorem.** Let p be prime 1 mod 8. At any positive y prime to p put

    x=(4y)⁻¹ mod p in [1,p),    F=x+pJ_x(p),    E=(4yF−p²−1)/p,
    j=J_y(p),                  R=j(E+2y−j)/(y+1)².

Require `H_p(y)=−1, j>0`. Then:

1. `R=1` or `R<3/4`. The peak is exactly the union of I and II in (2) with outer pair `1,y`. This includes the López Type A line. It is not the family of §14: (★) fixes c=1 on the II side instead of fixing an outer argument.
2. **`R≥1/2` suffices for ES**, with the explicit decode below even when the peak is missed.

These are conditions on a supplied index; in particular this is **not** a lower bound on max R. The score arises by using both inverse Hardy values in the parabolic equations: the W of (26) at `(1,y)` is `E+2y` (the E at 1 is 2). At a marked pair `1,y` the two lifts are `j` and `(1+y)²/j`. An analogous separable test at arbitrary i,y has false positives: e.g. at `p=193, (i,y)=(5,18)` the sums H,J are 0,1 and `W=23²+1`, but neither `4iy | p+23` nor `4iy | 23p+1` holds. The proof here uses that the first index is one.

**Core.** Use (5) and §7 to normalize the bridge by

    Z=W_y B^{J_x(p)}=[[p,−2F],[2y,−p−E]],
    α(Z)=−1−j,        β(Z)=−1,         Ω(Z)=−3.

Remove any outer B powers, leaving a core word that starts and ends with A powers. All of `H_p(y),j,E` are unchanged by `p→p+4y`: the first two by (5), the last since the raw bridge then changes by left and right B powers, whereas the normalized Z has specified β, so changes by B-conjugation. Indeed two integral Γ(2) lifts with identical first column differ by a right B power. The E at 1 follows in the same way directly from the core A and β=1 there.

For clarity, let n denote the odd number of syllables of the core, with exponents `−z₁,…,−z_n`. Its bottom-left entry has absolute value `K(2z₁,…,2z_n)=2y`, where here K denotes the **absolute** negative continuant (diagonal these digits, adjacent entries 1); the absolute values of its two diagonals are the continuants omitting one end each. These assertions follow by multiplying successive shear powers, or the two-term determinant recurrence. All digits have magnitude ≥2, so the absolute continuants grow strictly upon adjoining a digit. In the product law for Ω, when appending `B^b A^a` to any prefix ending at an A power, the sign of the lower left changes by the factor `−sgn(ab)` by the same dominance. The increment is `sgn(a)+sgn(b)`. Thus Ω is the sum of exponent signs of the core and

    Σ sgn(z_l)=3,      j=Σ_{odd l} z_l−1,       v=Σ_{even l} z_l,
    E=4y(v−1)−tr(core).                                              (28)

The last identity uses that the outer B exponents sum to `v−1`. In particular n≥3.

**Three syllables and decode.** Write `(z₁,z₂,z₃)=(u,v,w)`, all positive. Then

    y=4uvw−u−w,   p=4ty−(4vw−1),   j=u+w−1,
    1−R=16v²uw(u−1)(w−1)/(y+1)²,                                    (29)

by (28), where the left B exponent is `−t` and t is positive since `p>0`. Thus `R=1` iff u or w is 1. For w=1 take II with `c=u,D=t`; for u=1 take I with `c=w,D=t(4v−1)−v`. Conversely at a solution on `(1,y)`, `e=(1+y)/c≡3 mod 4`; take `v=(e+1)/4`. In II use `(t,u,w)=(D,c,1)`. In I use `(t,u,w)=((D+v)/e,1,c)`, integral since `4Dy=pe+1` and `y≡−1 mod e`. The resulting word `B^(−t) A^(−u) B^(−v) A^(−w)` has first column `(p,2y)`; uniqueness up to a right B power gives this core and both Hardy conditions.

If u,w≥2 then `R<(u+w−1)/(uw)≤3/4` by (29). For `R≥1/2` one of u,w is 2 or both are 3. Either `w|tu` or `u|w(t+v)` holds: when a digit is 2 use `tu+w(t+v)` even, by `p≡1 (8)`. This is the K4 of `MINWIND` §2 in order `(t,u,v,w)`. Explicitly, in the first case take `(N,e,k)=(ty,4vw−1,w)` for II. In the second take `(N,e,k)=(y(4tuv−t−v),4uv−1,u)` for I. Set `g=gcd(y,k)`, `a=y/g,b=k/g,c=(a+b)/e,D=N/(ab)`. Indeed `e|y+k`, `(e,k)=1`, and `k|g²(N/y)` by the indicated divisibility, using `y≡−u mod w` and `y≡−w mod u`. These give (2) by substitution. This is a sufficient extraction in the stated cases, not a transfer from every K4.

**Exclusion of longer cores.** We show `R<1/2` for every n≥5. For n=5 one exponent is positive. For each of its five locations write `|z_l|=1+x_l`. The polynomial

    (y+1)²−2j(E+2y−j)

with entries from (28) has strictly positive coefficients in the x's: minimum coefficients `7,128,87,128,7` respectively. This small integer check uses `small_checks()` below: the degree in each variable is at most two since the matrices are multiaffine, and j and v use disjoint variables. Interpolate on `{0,1,2}` in each coordinate. In evaluating the polynomial use half the actual lower left for y (the leading continuant sign is fixed, positive for all five patterns).

For n≥7, `|tr(core)|<4y` by the continuant bound. Thus it suffices to show `y≥(8v+4)j`. Write `σ_l=sgn z_l`. Let `j₀,v₀` be the values of j,v with all magnitudes one, so `j₀+v₀=2`. For an upper bound on the product discard the excesses of the negative z's (we may suppose `8v+4>0`, and j is positive). This leaves a polynomial with constant `(8v₀+4)j₀`, linear coefficients `8v₀+4` at odd positions, `8j₀` at even positions, and mixed coefficients 8 between opposite parities, only at `σ_l=1`.

The absolute continuant for `2y` has nonnegative coefficients in all excesses. The determinant recurrence after taking absolute values subtracts the preceding shorter term for equal adjacent signs and adds it at a switch. This follows by dominance, the sign being the product of digit signs. For explicit coefficient bounds, a subword of length h at unit magnitudes has absolute continuant at least

    h+1 + 2Σ l(h−l),

summing over sign switches after position l **within** that subword. Indeed at a switch the first difference of successive absolute continuants increases by twice the value two lengths earlier (at least l); otherwise it stays constant. A coefficient of a product of b distinct excesses in `2y` is `2^b` times the product of the absolute continuants in the complementary intervals at zero excess: expand the determinant on these diagonal positions and use the sign rule. Thus the mixed coefficient in y for indices `l<k` is at least `2l(k−l)(n−k+1)≥2(n−1)`, enough. The constant and linear comparisons for n=7,9 are checked directly by `small_checks()` over 21 and 84 sign patterns.

For n≥11 the constant of y is at least `(3n−1)/2` from one sign switch, while `(8v₀+4)j₀≤12`. The linear coefficient at position l is at least `l(n−l+1)` and may be increased by the switch bounds in the two subwords. Use the alternating sum `Σ(−1)^{l−1}σ_l=3−2v₀=2j₀−1`.

* At an even l with `σ_l=1`, if the two subwords are both constant then `2j₀−1≤1` (two odd subwords and a contribution −1). Otherwise one odd subword of length h≥3 has a switch, giving at least a factor `1+2(h−1)/(h+1)≥2` above the basic bound. Thus the coefficient is at least `4(n−1)≥8j₀` in this latter case.
* At an odd interior l with `σ_l=1`, the basic bound is `3(n−2)` or more. It suffices if `v₀≤2`. Otherwise the remaining alternating sum `2−2v₀` has magnitude ≥4, so some even subword has a switch. This gains a factor at least `5/3`, giving `5(n−2)≥4n≥8v₀+4`.
* At an endpoint with `σ_l=1`, the remaining subword is not constant since the total sign sum is 3. Its coefficient bound `n+2(n−2)` suffices if `v₀≤2`. Otherwise its alternating sum has magnitude at least four, requiring ≥3 switches, hence the bound `n+6(n−2)≥4n`.

This completes the comparison and the proof. ∎

**Checks and remaining target (EVIDENCE).** Single exact engine compares the peak with all unit classes for `2≤y≤200`, and checks the decoders for every score ≥1/2 in the panel windows in `score.txt` (`y<min(p,650)`, `y<300` at 4545). All hard and (★) controls have a peak, as do the three López Type A zeros 193,2521,66529 (`STATUS.md` §1F) on the I side; 105 and the square controls have none, 4545 has the I hit at 41. E.g. 241 pays 4 with `y=21`; the mod-8 use of the K4 identity above does not supply the extra even multiplier for 8. At 9601 even the subpeak `y=115` pays at `(115,3,2,7)` II. **Open:** force a single score ≥1/2 at the prescribed prime, or extract an exit without attaining this threshold. The gap is pointwise and does not give the needed lower bound.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_score.py | diff -u data/z116/windsemi/score.txt -
```

## 19. Directed layer growth after removing long cusp grids

**Theorem (PROVED relative to EISEN §§5–6,8,10–12, MINWIND §8 and their inputs; ineffective constants inherited from MINWIND §8's compactness arguments, reviewed by reading).** At a prime `p≡1 (4)` there is an actual paired-positive return at O with odd winding

    ν ≪ p^(1/11).

This supersedes `MINWIND` §8's `p^(1/5)` in the repository. It improves a relaxation, not the winding-one target. With exactly their `4/5` anchor exponent we first obtain `ν ≪ p^(1/10) √log p` (§§19.1–5); §19.6 proves the stated version using the same limit set. The change is to use the balance of a flow **on each distance cut**, not a global budget for all jumps. Retaining enough balance when deleting thin parts of that flow is essential. The two estimates below have different jobs: constant-weight comparisons give a minimum cut capacity from the start, then comparisons with congestion O(T) give a quadratic growth bound as we advance through the layers, by choosing T separately at each cut.

### 19.1. Graph and notation

Work on the χ double cover in EISEN §11. We recall the ingredients used as inputs.

* The f and g quadrangle tessellations have sides called slits. Cut at common slits and truncate cusps as in EISEN §8. The private slits, subdivided at crossings, form the primal graph directed from one boundary to the other, the f slits oriented towards color 1, the g slits away from it. The dual goes from left to right across each directed segment. The dual graph is strongly connected. Let `D(V)` be the least total switch count to cell V from O₊, with initial letters as in EISEN §11. **Every directed edge increases D by at most 1**: extend a minimizing path. `L=D(O₋)` is four times the least odd winding sought. No reverse bound on one edge is assumed.
* At a crossing write `a,b,c,d` for the four absolute determinants of EISEN §12, so `ad+bc=p`. In a chart straightening the f side from 0 to ∞, up to reflection the crossing g slit has endpoints `−a/c,b/d`. The crossing height Y satisfies `Y²=ab/(cd)`. The ratio `P=a/d` strictly increases along each primal path. Each quadruple occurs at most O(1) times by EISEN §8. Furthermore either column `(a,c)` or `(b,d)` specifies the **f side label** up to O(1) choices: the mod-p projective bottom row of its f chart annihilates the corresponding nonzero column, and the mod-2 choices and the two sheets cost bounded factors (EISEN §11 Step 2). Both O(1) multiplicities are uniform in p. Thus side labels at which, say, `ac≤B` occurs number `O(B log(2B))`, without a factor for the number of encounters along one side. Interchange f,g by interchanging b,c. This also applies after reversing both orientations (swap a,d and b,c).
* Use the following table of consecutive crossings, from EISEN §12. Here s,t denote f source and target; primes on s,t denote their g counterparts. A shared endpoint is one on the **opposite** tessellation. The shared rows are the moves when the indicated subtraction stays strictly positive (e.g. along g, `b>d` means travel across the f corner at t); this follows also from the other sides of the quadrangle as in that proof.

|travel|shared|new `(a,b,c,d)`|
|---|---|---|
|f|s′|`a,b+a,c,d−c`|
|f|t′|`a+2b,b,c−2d,d`|
|f|none|`a+2b,a+b,2d−c,c−d`|
|g|s|`a,b,c+2a,d−2b`|
|g|t|`a+c,b−d,c,d`|
|g|none|`a+c,d−b,c+2a,2b−d`|

* In either tessellation there are `2(p+1)` quadrangle labels with the usual fixed-degree adjacency graph, a congruence Schreier expander by Bourgain–Gamburd as in EISEN §11. We can ignore O(1) adjacencies at common sides. Only O(1) quadrangles have a vertex of local degree one in their own projection. Discard these in local comparisons: in particular an opposite private slit cannot then end in the closure of the quadrangle at a cusp (it would be of this exceptional type). It cuts the quadrangle by a chord, with endpoints at two side crossings. Each such chord is a **single segment**, since no slit of the quadrangle's own tessellation crosses its interior. In particular it belongs to one tile only and is incident to just two of that tile's sides. Statements about quadrangles, chords and cells may be made upstairs, so that incidences count with multiplicity.

Assign heights `a/(a+d)` at crossings, 0 at sources and 1 at sinks. Differences give a positive weight μ on each segment and its dual edge. It is a circulation by telescoping around each dual cell (the boundary intervals contribute zero), and each whole private slit has total weight one. Thus total mass is O(p).

### 19.2. Deletion with small imbalance

Take `10≤T≤√p/10`. We remove edges from the **measure only**, not the distance graph. The shared rows in the table come in two grids. For the pair sharing t or s′ take `h=c, l=h`; for the pair sharing s or t′ take `h=b, l=2h`. In either grid the two moves increase a by l or decrease d by l, keeping h fixed and adjusting the fourth entry from the determinant. Delete such a segment if `max(a,d)>Th` at **either** endpoint. Keep all other segments, including terminal and opposite-side segments. Denote the resulting measure by w. Every deleted segment has μ at most `O(1/T)`.

**Imbalance lemma.** The sum over dual vertices of the absolute divergences of w is `O(p log p/T²)`.

Here are details of the grid cancellation. In coordinates `(a,d)` the square with neighboring coordinates spaced by l exists whenever all four pairs are positive with product less than p and integral fourth entries, starting from an actual grid edge. Indeed the forward and backward shared rows apply on the two sides under exactly these inequalities. To see the square upstairs, straighten the f side as in §19.1. In the c-grid the two fans have centers ∞ and `−a/c`. The f neighbors are vertical lines at integers n. The g neighbors have other endpoint `(b+j a)/(d−j c)`, since in the g Farey basis a fan step subtracts the source column from the other column. Their crossing on the indicated side of both cusps has coordinates `a+n c, d−j c`, with positivity and product less than p exactly the strict interlacing inequalities. For the b-grid reverse both arrows and use the same picture with steps of two (only every second Farey neighbor is retained at the other colors). Thus the shared rows commute geometrically, and each side joins consecutive crossings. The four sides bound a single cell, since there is no intervening crossing or interior cusp. Thus when all four edges are deleted, the entire divergence of the deleted flow at that dual vertex is zero. This argument only uses individual squares, not injectivity of a whole grid in the quotient.

Write an edge in increasing order of the changed coordinate as `(u,v)→(u+l,v)` where `(u,v)=(a,d)` or `(d,a)`. Its weight and constraints are

    μ = lv/((u+v)(u+v+l)),      uv≡p mod h,      (u+l)v<p.             (30)

In particular u,v are units mod h. Each deleted edge has both incident cells fully deleted squares unless at least one of

    v≤l,       |max(u,v)−Th|≤l,       (u+l)(v+l)≥p                    (31)

holds. Indeed otherwise one can move v by ±l while all corners stay in the grid and above threshold. It suffices to sum (30) over these boundary exceptions with a bounded multiplicity, since any uncanceled incidence belongs to them. The estimates below only use the table, not a heuristic on the number of strips.

1. If `v≤l`, then `u>(T−2)h`, `hv≤2p/T`. With h,v fixed, u is in one class modulo h. Summing `O(hv/u²)` over that progression costs `O(v/(Th))=O(1/T)`.
2. In the threshold band, suppose u is within l of Th. Then `hv≤2p/T`; for each h,v only O(1) choices of u arise. Similarly interchange u,v. Each costs `O(1/T)`.
3. For the last exception, if `v>(T−2)h`, then `hu≤2p/T` and v is in an interval of length l for fixed h,u, by (30)–(31). Otherwise `u>(T−2)h`, `hv≤2p/T`. We may assume `v>l`. At fixed h,v the interval for u is `[p/(v+l)−l,p/v−l)`, giving `O(1+p/v²)` choices. Weight per choice is `O(1/T)` and also `O(hv³/p²)` since `u+v≥p/(v+l)`. Thus total `O(1/T+hv/p)=O(1/T)`.

Each two-index range has size `O((p/T)log p)`. This proves the lemma.

The mass of **all** deleted edges, as opposed to their imbalance, is `O(p log p/T)`. Indeed in (30), for `u>(T−2)h`, fix h,v with `hv≤2p/T`. The weights sum to O(1) over u in its progression by telescoping (step h and difference l equal to h or 2h). For `v>Th`, fix h,u with `hu≤p/T`. Sum `O(h/v)` over v in its progression from Th to `p/u`, obtaining `O(1+log(p/(Thu)))`. Grouping `hu` dyadically downwards from `p/T` proves the stated bound. This estimate by itself is too weak to use for imbalance.

### 19.3. Two comparison bounds

For a set S of cells denote total w on edges between S and its complement, in both directions together, by B. Write V(S) for total **original μ** leaving vertices in S, including edges internal to S, independent of T. We will use

    B ≫ p^(4/5)                       for S={D≤j}, K log p≤j≤L−K log p,  (32)
    min(V(S),V(Sᶜ)) ≪ T B + p log p/T                  for every S.        (33)

**Strong comparisons (32).** Apply MINWIND §8.1–3 with its fixed constants. Its retained f labels have expansion in bounded-length walk comparisons, and include `≫p^(4/5)` anchors on each side of the indicated cut for sufficiently large K by §8.2 (including the fixed terminal switch allowance). Hence `≫p^(4/5)` comparison paths cross, even after the O(1) discards. The comparison paths have bounded multiplicity on any segment and at every crossing endpoint of a segment used the four determinants are **all** between `c₀√p` and `C₀√p` for absolute positive constants by §8.3. By the table an interior segment therefore has μ bounded below, as a increases or d decreases by at least `c₀√p`; terminal segments used have the same weight bound by the endpoint height or total weight one. None are deleted for large T. This establishes (32) with our explicit weights, independently of the choice of weak anchors below.

**Weak comparisons for (33).** Choose one anchor per f and per g quadrangle label within fixed compact parts of their charts, generically off the slits. We can and do choose `≫p` disjoint f,g pairs to have **identical** anchors. Indeed take compact parts covering more than 3/4 of each fundamental domain by hyperbolic area. Their two unions overlap on more than half the surface, and greedy matching of positive-area overlaps works since each selected pair removes at most twice the fixed area of a tile. This argument is before cutting (common sides have measure zero). We may enlarge the compacts and connect any chosen anchor to a middle point on each side by bounded paths in these enlarged compacts, using e.g. the convex hull with a small buffer. Use common middle points on adjacent sides at heights `1/2≤Y≤2` on a straightened side. **Do not cross one's own side there.** Instead move along the side from that middle point to the segment whose endpoint heights `a/(a+d)` bracket 1/2 (choose either if tied, use 0 and 1 at source and sink). Cross there and come back parallel to the side in the neighboring quadrangle. Take these paths just off the side, so in each quadrangle they cross only the incident chord segments at the intervening crossings. They are permitted to leave the compact. This is possible in the finite subdivision by choosing a sufficiently close transverse perturbation for each path. All constants in compact estimates may depend on the fixed compact choices.

We show that except at `O(p log p/T)` tile labels, **every** segment needed for these comparisons is retained and has `μ≫1/T`. This includes the opposite chords crossing the fixed chart compact, not only the particular paths chosen. Even on a long detour a g segment can be encountered only from the two sides at its ends, and an f segment is used for its own adjacency only. Hence each segment is used in O(1) comparisons. Full Schreier expansion gives, for the number `n_f` of f anchors in S and `N₀=2(p+1)`,

    min(n_f,N₀−n_f) ≪ T B + p log p/T,

and similarly for `n_g`. The matched anchors imply the same bound on `min(n_f+n_g,2N₀−n_f−n_g)`: if the two majorities disagree, the sum of minority sizes is already `≫p`.

Here is the small-segment verification. It suffices to consider `μ≤C/T` since deleted edges meet this condition. We work in f charts; exchanging b,c gives the g calculation, with the roles of the two fan widths interchanged. Reversing both directions replaces the height by its complement. In either operation the shared steps have width 1 or 2, which only changes absolute constants.

* For a g chord across the f corner at t, `b>d` and `μ=cd/((a+d)(a+c+d))`. If `a≤d`, small μ implies `c/d≪1/T`, so `ac/p≪1/T`. If `d≤a≤c`, it gives `d/a≪1/T`, so `bd/p≪1/T`. If `a≥d,c`, it gives `cd/a²≪1/T`. Write `b′=b−d`. On the chord `Y²=(X+a/c)(b/d−X)` for `0≤X≤1`; visiting the compact therefore implies `b′/d≪c/a`. Hence `b′d/p≪cd/a²≪1/T`, using the second crossing. The source-corner version follows by reversal (strip width 2).
* A g chord between opposite f sides has `a′=a+c, b′=d−b, d′=d−2b′`. Its μ is `(cd+2ab′)/((a+d)(a′+d′))`. For `a≤d` or `d≤a≤c` the preceding small-product bounds still apply. For `a≥d,c` use `b′/a≪1/T` to obtain `b′d′/p≪1/T`. No compact assumption is necessary here.
* For the parallel detour on an f side, reverse both orientations if necessary to travel **upwards** from the middle. At each intervening crossing `a≤d` since P increases, and `ab≥cd/4` by the geometric height. Hence `c/d≥ac/p` and `a/d≫ac/p` (use `p≥ad+c²d/(4a)`). For either incident g segment sharing t, its weight is `≫min(c/d,1)` by the shared row or its reverse, since `a≤d`. For either incident g segment sharing s its weight is `≫(a/d) min(b/d,1)` by the shared row changing d by `2b` or its reverse. This too is `≫ac/p` by the two inequalities and `ab≥cd/4`. Opposite-side segments were handled above without a compact hypothesis. Thus small μ in the detour again forces an exceptional column.
* Finally the f segment where one actually crosses the side has height interval bracketing 1/2. If its weight is small then neither endpoint can be terminal, and both endpoint ratios are `1+O(1/T)`. Thus `a′−a,d−d′≪a/T`, by monotonicity of the two coordinates. The f rows give `c≪a/T` or `b≪a/T`, so one of `ac,bd` is `≪p/T`.

In the width-interchanged table the same comparisons use `a′−a` or `d−d′` within a factor two of the displayed change (for opposite moves the latter is one or two times the **new** relevant coordinate). Thus in every case an f side label is specified up to O(1) by a column with product `≪p/T`. This proves the claimed exception bound by §19.1.

### 19.4. Charging the layer volume

A cell need not meet either compact patch. To get (33), charge an outgoing f segment to the f quadrangle on the tail side. The deleted mass costs `O(p log p/T)` globally by §19.2. Each quadrangle has at most four units of f-side mass. Exceptional labels in §19.3 therefore cost `O(p log p/T)`; the low anchors, those in S, cost `O(n_f)`. In a remaining quadrangle, if the tail belongs to S but the anchor does not, join the tail to the anchor inside the quadrangle, starting very near an interior point of the segment and using a geodesic, with a generic perturbation if needed. Some g chord separating that segment from the anchor crosses the cut. For a chord meeting the comparison compact or running between opposite sides, the full mass charged to it is `≤4≪T w` by §19.3. We must account for the other chords, **including deleted ones**.

Consider a chord cutting off t and not meeting the compact. The anchor is outside the t corner, since we included compact paths to all four side middles. Thus any segments separated by this chord lie in the two subarcs ending at t. Their total μ is at most

    d/(a+d) + d/(a+c+d).

For a retained chord this is at most `(1+2(a+d)/c) μ ≪ T w` by (30) and the deletion rule. If deleted because `d>Tc`, then `ac≤p/T` and we can discard that tile, as in §19.3. Otherwise `a+c>Tc`. Along each subarc past the chord, the f moves sharing s′ keep a,c fixed (use `a+c` instead of a on the second subarc) and decrease d by c until `d≤c`. Thus if `a>Tc` they are all deleted up to the point where remaining μ to the sink is at most `1/T`. If `(T−1)c<a≤Tc` and `d≥c`, then `c²≤p/(T−1)`, and there are only `O(p/T)` possible `(a,c)` pairs in this band, so discard the corresponding tiles too. For `d<c` the remaining mass is already `O(1/T)`. The widths 2 case just uses `2c` in place of the step c and a band of width `2c` (and the reversed picture for a source). **Do not sum** this last `O(1/T)` over all chords: on a given side the affected retained pieces are confined to its last `O(1/T)` of height before the endpoint, so this is paid only once per end. Thus the f part of V(S) is `O(n_f+T B+p log p/T)`. The g part is symmetric. Apply this also to the complement and use the anchor comparison to obtain (33).

### 19.5. Growth instead of global variation

For every integer j in the middle interval of (32), put `S_j={D≤j}`, `V_j=V(S_j)`, `V_*` the total volume and `m_j=min(V_j,V_*−V_j)`. Let `Q_j` be the **original μ** from S_j outwards. The exact original circulation and (32) give `Q_j≫p^(4/5)`, by taking any sufficiently large T in range. For **any** T in range, `w(in)−w(out) ≤ Σ_{V∈S_j}|div_w(V)|` on this cut. Since outgoing w is bounded by outgoing μ, §19.2 gives `B≤2Q_j+O(p log p/T²)`. Hence (33) gives

    m_j ≪ T Q_j + p log p/T.

Take `T=√(p log p/Q_j)`: this lies in the permitted range at large p since `p^(4/5)≪Q_j≪p`. Thus `Q_j≫m_j²/(p log p)`. But **outgoing** cut edges have tail at level exactly j, since a directed step raises D by at most one. Consequently

    V_j−V_{j−1} ≥ Q_j ≫ max(p^(4/5), m_j²/(p log p)).

Split at `M=p^(9/10)√log p`. The two end bands `m_j≤M` have `O(1+M/p^(4/5))` middle levels. For `Z<m_j≤2Z` with Z running dyadically upwards from M there are `O(1+p log p/Z)` levels by monotonicity of V_j, counting the first jump into either band separately. Summing and including the `O(log p)` initial and terminal allowances gives `ν ≪ p^(1/10) √log p`. More generally, replacing `4/5` by any fixed available anchor exponent `0<δ<1` in (32) gives

    ν ≪ p^((1−δ)/2) √log p,                                         (34)

using `M=p^((1+δ)/2)√log p` instead. The admissibility of T follows just as before.

### 19.6. A pressure lower bound for the same anchors

Keep the finite maps `φ₁^(j−1)∘φ_k`, `1≤j≤400, 2≤k≤400` of EISEN §11 Step 3, with `φ_k(x)=1/(2k−x)`. We show some **fixed block length** gives a system meeting the minimum derivative criterion there for `δ>9/11`. This is a pressure argument: one need not take the minimum separately at each letter.

Conjugate by `t=h(x)=x/(6−x)` to `[0,1/5]`, and write ψ for a conjugated map. Put `s=9/11`. Direct differentiation gives

    ψ′(t)^s=(6/(b+ct))^(18/11),
    b=(5j+1)(2k−1)+5,         c=(5j+1)(2k−7)+5.

This function is convex. Sum its tangents at `t=1/20` over the alphabet. The resulting affine function is >1 at **both** endpoints. Specifically put `m=20b+c`; the tangent values are `(120/m)^(18/11)` times `(11m+18c)/(11m)` and `(11m−54c)/(11m)` respectively, with positive multipliers. Rounding the power down in units of `10⁻⁹` by exact eleventh powers, then rounding the products down in the same units, gives lower sums `1.030009177, 1.022712959` (finite integer check).

Consequently `Σ ψ′(t)^s≥1.02` uniformly. By the chain rule the sum over all compositions of length n at any fixed t is at least `1.02^n`. Each summand loses at most a constant factor on taking its own minimum on the interval: log derivatives of the finite maps are uniformly Lipschitz and the maps have a common contraction ratio less than one, so the log distortion of every composition is bounded by the geometric series. Conjugating back costs only another constant since h′ is bounded above and bounded away from zero. For some fixed n, therefore, the sum of the **original** block minimum derivatives to power s exceeds one. By strictness and finiteness this still holds at a fixed `δ>s`. Equal-length blocking preserves separation, the bounded-digit and bounded-2-run conditions and the limit set. Thus the anchor construction in EISEN and `MINWIND` §8 applies with this δ. Equation (34) now gives the theorem, with the strict power saving absorbing `√log p`. ∎

```
ulimit -v 900000
timeout 20 uv run --offline --no-project python -B scripts/z116_windsemi_pressure.py | diff -u data/z116/windsemi/pressure.txt -
```

### 19.7. Nonlocal supply at the same scale (PROVED relative to the same inputs)

In fact the small odd winding is not confined to one corridor. At all sufficiently large primes in the theorem there are `≫p^δ` such returns, for the fixed `δ>9/11` of §19.6, with **pairwise edge-disjoint middle paths** in the signed cover, joining distinct forward anchors to distinct backward anchors of MINWIND. Their g words can be chosen prefix-free. In particular at **one common odd winding** `ν₀≪p^(1/11)` the cone contains `≫p^(8/11)` free monoid generators. This is not a claim of disjointness at O or of a prescribed value of ν₀.

**Many middle paths.** The proof of (32) works for any cut with `≫p^δ` retained f anchors on either side. Use unit capacities and cost one on all directed dual edges. Attach a source to the forward anchors and the backward anchors to a sink, with cost zero and unit capacity per attachment. For any minimum-cost integral flow of value `k≤ε p^δ`, ε a sufficiently small fixed constant, take residual distances from the source: unused arcs retain their cost, used arcs reverse and negate cost. No residual negative cycle exists by minimality.

On an integer distance cut `{distance≤j}` with `0≤j<distance(sink)`, no used original arc enters the cut: its reverse would give a path of no greater cost. Hence precisely k used arcs leave the cut including attachments. All but at most k forward anchors are inside and all but at most k backward anchors are outside. Thus the original μ outflow `Q_j` on real edges is `≫p^δ` by (32) and exact balance, with the implied constant fixed using just half the two anchor supplies. At most k of this weight is used, since each μ is at most one. The sink is reachable: otherwise the same argument on the reachable set would exhibit an unused outgoing edge. For finite sink distance the remaining `≥Q_j/2` outflow has tails at level j by the unit residual cost. Applying (33) and §19.5 verbatim with these cuts and the factor 1/2 gives residual sink distance `O(p^(1/11))` (automatic if nonpositive). Starting at zero and augmenting on a shortest path at each step bounds the minimum cost at the next value by the previous minimum plus this bound; one may re-minimize after each augmentation. At value `⌊εp^δ⌋` decompose into paths, discarding cycles. At least half the paths have `O(p^(1/11))` edges. Attach the original `O(log p)`-switch initial and terminal paths, allowing two switches per join; this gives the asserted odd returns.

**Separating the beginnings.** In EISEN §11 Step 3's coordinate `−1/(pz)` the forward construction follows the vertical towards `−x` for a bounded-digit limit point x down to height at most `2H/p`, for a fixed H from MINWIND §8.2. The ensuing bounded shift crosses no g side. The selected x's have spacing `≫1/p` and are uniformly badly approximable. In the negative g itinerary take a slit incident to a convergent of denominator `Q≍η√p`, `Q≤η√p`, for a sufficiently small fixed η: these slits occur by EISEN §11 and successive denominators have bounded ratios. It separates the starting quadrangle from `−x`. Its other endpoint has denominator `Q′≍Q`: the Farey width `1/(QQ′)` bounds both distances to `−x`, which are at least `c/Q²,c/Q′²` respectively. The slit is crossed at geometric height at least `c/(QQ′)>2H/p` by the semicircle formula and choice of η. Thus each completed path has a g prefix specifying a slit interval of width `O(1/p)` containing `−x`. These are prefixes in the free group, since all g letters have the same sign; read individual letters, not maximal syllables. Comparable prefixes have nested intervals by the quadrangle tree. Thinning by a fixed factor gives pairwise incomparable prefixes, hence prefix-free full g words. Products have no cancellation there, so they freely generate. Pigeonhole among the `O(p^(1/11))` values of the odd winding to obtain the common-winding assertion. ∎

**Scope and screens.** The argument uses the connected signed cover and prime-level expansion and charts, not just gcd of the period semigroup. At squares the odd-winding premise fails, at 4545 the prime-level comparisons are not asserted and even odd winding 3 does not pay, and nothing controls the additional numerator-8 parity at 241 or covers 131 by these hypotheses. There is no restriction to (★) or any proper family of Type II; nor does this size estimate force winding one, even asymptotically. The only new computational input is the two tangent sums in §19.6.

## 20. Forcing the largest signed Hardy values, and testing their dual peaks

**Result (PROVED relative to §14, Burgess–Vinogradov, Dirichlet).** Fix a large prime `p≡1 (8)` and write q for its least quadratic nonresidue. Among `1≤y<p` of negative character, `H_p(y)` attains its maximum **precisely** at `(p+q)/2` and its partner under `y↦(4y)⁻¹ mod p`. At either maximum, a coupled score above 9/16 as specified below suffices for ES. In fact one can force and order whole layers of large values through height `q²`. But for any fixed `0<ε<1` there are arbitrarily large q with infinitely many such primes p at which **all** the negative layers through `q^(2−ε)` miss this score threshold. The failure is for the dual score at the top of the spectrum, not for general ES or all peaks. This section does not depend on §19.

### 20.1. The transfer and the two parities

Use `x=(4y)⁻¹ mod p` in `[1,p)`, `h=(4xy−1)/p`, `H=H_p(y)=H_p(x)`, `j=J_y(p), k=J_x(p)`. Require both factors below positive and test

    4 [h(j+1)−y] [h(k+H+2)−x] / (h+1)³ > 9/16.                       (35)

**Exactly** the following two kinds of peaks pass; the score is then one. Parameters are positive integers.

* Even: `h=4uv−1, y=hw−u, x=ht−v`. This is K4, `p=4ty−4vw+1` in the order `(t,u,v,w)` of §18 and `H=−1`. Payment is not automatic here.
* Odd: `h=4ab−1, 2y=hm−a, x=ht−2b`, a and m odd. Then

      H=2b−1,  j=(m+a−2)/2,  k=t−1,
      s=2at−1,      p=s(4bm−1)−2mt,      2mx=p+s,   2sy=ap+m.        (36)

  Thus χ(y) is negative exactly for b even by (5). In that case `2t|b` pays (★) with outer arguments `s,2mt`, multiplier `b/(2t)`; in particular this works for `k=0`. Also `j=0` gives `m=a=1` and `p+1=(4t−2)(2b−1)`, paying (★) on `1,4t−2` with multiplier `b/2`. Even t always gives K4 by halving t, using `(t/2,a,b,m)`; with `m=1` this pays II on `1,2y` with `c=a,D=t/2` by (29).

**Proof.** The two brackets doubled are the two path outputs (19) with modulus h and first label `z=−2y mod h` (least positive); `z′=−2x mod h` is its inverse. This is purely the path calculation, without requiring that the input `2y` be a prime. Put `z=fh−2y, z′=gh−2x` and `G(d)=∑_{i=1}^{d−1}(−1)^⌊hi/d⌋`. Since the reversed bridge `W_y` of §7 has first column `(−h,2y)` and the same α and Ω, (5) gives `J_y(−h)=j`. Thus `G(2y)=2j−1` by reflection, using `h≡3 (4)`. Also `G(z)+G(2y)=f−2`: count the terms separately at each floor `l=0,…,h−1`. Before weighting, the two counts add to f in the interior, `f−1` at each end, by complementarity of the nonintegral cut points. So the first counter `1−G(z)` is `2j+2−f`.

For the second use the path matrix

    [[z,(zz′−1)/h],[h,z′]] = R^f W_yᵀ [[0,1],[−1,0]] R^g.

Here R is the unit upper shear of §13. By (5), `Φ(W_y)=2H−3+2j+2k`, and transpose negates Φ on Γ(2) (it exchanges the letters with sign change; use (5) and §7 for Ω here). The product law gives Φ of the displayed matrix `f+g−Φ(W_y)−3`; the two counters sum to 6 minus this value by §14. This proves the transfer.

By the gap (18), (35) is equivalent to `2z|h+1`. If `z=2u`, write `h+1=4uv`, giving the first case by the two residues; the actual word is `B^(−t) A^(−u) B^(−v) A^(−w)` by multiplication, giving `H=−1` by §18's sign rule (or (5)). Otherwise write `z=a`, `h+1=4ab`; then `2x≡−4b mod h`, giving the second case. The unwrapped peak outputs are `a(h+1),4b(h+1)` by §14, also when a is one. Now `2H=K(2y,h)` by reversal and K reciprocity. As m is odd this is `∑_{i=1}^{h−1}(−1)^⌊ai/h⌋=4b−2`: there are `4b` terms per floor with one deleted from each end. Substitution gives (36). Conversely the displayed shapes give the stated z and hence (35).

### 20.2. Ordered supply

Let `d=2y−p`. In the lattice `R≡dn mod 2p` consider odd pairs `(n,R)` with `|n|,|R|<p`. If any have `|nR|<√p`, all those pairs are on one line: their determinants are multiples of `2p` of magnitude `<2p`. The primitive representative `(N,D)` with N positive still belongs to the lattice, since the common divisor removed is prime to `2p`. Write `r=|ND|`. Uniformly,

    2H−2 = p/(ND) + O(N+|D|)               if this line exists,
         = O(√p)                            otherwise.               (37)

Indeed `2H−2=∑_{i=1}^{p−1}g(di/p)` by (5) and K reciprocity, where `g(t)=(−1)^⌊t⌋`. More generally write `dN=pA+D`, `N>0`, `(A,N)=1`, `D≠0`. On `i≡l mod 2N` replace the sum by

    (1/(2N)) ∫₀ᵖ g(Al/N+Dt/(pN)) dt.

The error is `O(1+|D|/N)` per class by counting on intervals of constancy. If A is odd the integrals cancel in pairs at `l,l+N`. If A is even then N is odd and the integrands summed over a complete set of classes give `2g(Dt/p)`: for real z the sign sum over the N translates `z+2j/N` equals `g(Nz)` (alternating jumps at multiples of `1/N`, value 1 at zero). For odd D the resulting main term is `p/(ND)`. This proves the first line since the primitive pair gives even A with `(A,N)=1`.

In the absence of the line, approximate `d/p` by pigeonholing multiples up to `⌈√p⌉`, giving `1≤N≤⌈√p⌉`, `0<|D|≤√p`, reducing out any common divisor of N and A. In the even-A case N,D are both odd and `|ND|≥√p`, so even its main term is `O(√p)`. This proves (37).

For any fixed `0<η<1/3` put `L=p^(1/3−η)`. Every positive odd `r≤L` supplies all its primitive ordered splits `ND=r` with positive factors via `y=D/(2N) mod p`; there are no collisions by the determinant test. The sign is `χ(r)` since 2 is a square. These are the **top** layers, strictly decreasing between different r (not asserting an internal order at equal r). Indeed adjacent main terms differ by `≫p/L²` up to `2L`, dominating the `O(L)` errors. All larger products, negative products and the no-line case are below the last layer by (37), since `√p=o(p/L)`. Taking e.g. `η=1/100` includes `q²` by Burgess–Vinogradov. The first negative r is the prime q; its two values are equal by §7, proving the maximum assertion.

### 20.3. Can the forced top pay?

**Exact selection rule even beyond the strictly ordered range.** Take any primitive positive odd split `ND=r≤p^(1/2−η)`, with `y=D/(2N) mod p` as above. Write `2Ny=αp+D, 2Dx=γp+N` (α,γ positive odd). Then (35) holds iff

    γ=1,             α | N+1.                                         (38)

Indeed (35) can only use (36), since H tends to positive infinity. Moreover (36) gives `p/(sm)=4b−1/m−2t/s=2H−2+O(1)` as `t≤s`. Thus `sm∼r` by (37). But `2sy=ap+m` now puts the odd pair `(s,m)` on the unique line of §20.2, and it is primitive by `2mx=p+s`. Hence `s=N,m=D` and (36) implies (38). Conversely at γ=1, `Dh=2y+α` and `Nh=2αx+1` by substitution. Since `2x>N` we have `α<h`; thus `z=α`, and `α|N+1` gives `α|h+1` since `(α,N)=1`. As α is odd this gives `2z|h+1`, proving (35).

In particular at the negative maximum either `s=1` (so `t=1` and the (★) exit applies) or `m=1, s=q` if the test passes. In the latter case `ap≡−1 mod q` and the odd a divides `q+1`, so `(a/q)=1` by quadratic reciprocity. Hence `q≡3 mod 4` by `χ(q)=−1`. Therefore t is even, giving the II exit of §20.1. No need to assume payment from arbitrary K4.

**Failure even with many further ordered trials.** Fix any sufficiently large odd prime q and `B=⌈q^(1−ε)⌉`. Require p to be 1 mod 8 and 1 at each odd prime up to `qB` except q, with p a nonresidue at q. Every negative height `r≤qB` is then a multiple of q. Exclude (36) for every `sm≤qB` divisible by q. If `q|m` just avoid `p≡−s mod q` for `s≤B`. If `q|s`, write `s=qv`; avoid `ap≡−m mod q` for `m≤B/v` and each `a|qv+1`. This removes at most

    B + ∑_{v≤B} (B/v) τ(qv+1) = O(B q^o(1)) = o(q)

classes by the elementary divisor bound. Thus a nonresidue remains; use CRT and Dirichlet, taking p arbitrarily large for each q. This proves the failure assertion, even though e.g. all odd multiples of q up to this cutoff have negative sign.

**Scope and screens (EVIDENCE for the numerical checks).** The sign requirement already excludes odd squares. Without it (35) is automatic at `y=1` even there (`a=b=m=1`). At 241 the maximizing pair `124,155` misses; at 131 the hypotheses fail. Nothing supplies the extra parity for numerator 8. At 105 the analogous composite prediction even of the maximizers fails; at 4545 it holds but both miss (35). The `s=1` exit alone necessarily misses all 14 (★) zeros; at 3361 there are ten negative peaks but neither maximizer is one. Among primes `p≡1 (8)` below 1000 only 17 and 73 have extra maximizers (single engine; RWINDSEMI #43 independently reports the same exceptions below 6000). The remaining selection problem is to leave the high-H layers or bring in additional information about the moving factorizations. No conclusion that (35) ever passes at a negative maximizer for an arbitrary prime.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z116_windsemi_spectrum.py | diff -u data/z116/windsemi/spectrum.txt -
```
