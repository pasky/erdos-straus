# WILD2 — two orthogonal pairs on one determinant-p lattice

## §0

Result: One integral basis change can reach Type I although the two pivot orbits admit no single slot/ray resplit between them; from selected prime-q-plane families containing a frame of index **three**, reaching either type can require product of indices `>p^(1/4−ε)`.

Label: PROVED (elementary §§1–5.1, §5.4 construction and §5.5; quadratic reciprocity §1, divisor bound §3 (5), optional §2 comparison uses SELLING §4, §4 also Dirichlet for infinitude; §§6–9 also PNT in progressions mod 36 and Bombieri–Vinogradov). CERTIFIED §§5.2–4 (integer Python checks, author engine and independent Opus B replay). CONDITIONAL on Bunyakovsky (p) or Schinzel H (p and N) for the infinitudes in §5.4. No priority claim.

Scope: Ordinary primes `p≡1 (4)`. §5 is pointwise. The chain lower bound is on a positive proportion of **soluble** primes `1 mod 840`, for selected `q|9p+1`, `q≡11 mod36`, and the decoder of §1 including its nonprimitive variants. The exponent 1/4 comes from §3's range, not known sharp. It forces at least logarithmically many bounded-index steps, not failure of logarithmic walks or searches. No proof or disproof of ordinary ES.

Review: cross-model Opus 5.5 on `05299fa0e`, all ACCEPT-WITH-FIXES, edits incorporated (not re-reviewed): [A](../../data/z126/xreview/REVIEW_WILD2_OPUS.md) `0940b4513` §§0–4 incl. both directions of §2 except the optional comparison; [B](../../data/z126/xreview/REVIEW_WILD2_OPUSB.md) `3bb27039f` §§5,10, independent §§5.2–4 enumeration incl. theta check for §5.3, author's script and snippets, §5.5 identity tests; [C](../../data/z126/xreview/REVIEW_WILD2_OPUSC.md) `f1ea3ae97` §§6–9 and inputs §§1,2 forward,3 incl. (5), §10 exponent, independent frame counts. §0 portions per report. Not priority or a fresh audit of cited inputs.

Triage: BARRIER-SCOPED (ternary neighbour descent to either type); positive transfer §4.

STATUS delta: none.

**Screen.** I tried to use a primitive orthogonal pair and a transverse lattice direction to choose an actual denominator, not to infer integrality from the genus. The construction below grew out of the three-vector basis of [ORDER §2](../z111/ORDER.md) and the metric of [SELLING §§4,6](../z114/SELLING.md). The mixed scalar equations themselves occur already in [HSUPPLY §§12–13](../z113/HSUPPLY.md). SELLING's lower bound is for **price ≤2**, not for the unrestricted Type I and II frames here; conversely the negative result here does **not** preclude finding a price-two basis. Neither criterion for reading a solution from a lattice is being substituted for the other.

| `FRONTIER.md` §4 | Test |
|---|---|
| F1 odd squares | The primitive frame has an actual negative Jacobi symbol (§1). This sign is impossible at a coprime odd square. Scaled, nonprimitive ES at squares is not in question. |
| F2 numerator 8 | Orthogonality gives a factor two, the even cross-pairing gives another, not three. At 241 the pure frame `(b,t,g,d,I,a)=(1,69,1,2,1,35)` yields `(69,482,33258)` with odd first denominator. No all-even conclusion at 241; 131 outside the prime class. |
| F3 composites | The proof that every solution has a frame uses a prime. No assertion for the strict families at 105, 4545 or the composite ★ zeros. |
| F4 restricted primes | All solutions, not just ★, `II₁` or the least-gcd line, are targets. At 3361 an individual mixed frame reaches I (§4), whereas **no** basis in **any** lattice with a primitive plane of determinant 11 pays (§5). |

B1–B6: §1 tests the **whole** divisibility, not a quadratic substitute; it does not supply the frame. §§2–5 work at prescribed p, allow unbounded integral bases and do not use a fixed list to cover p. The only averaging in §§7–9 constructs counterexamples to a universal descent rule. In particular that step is not used to obtain any solution at a prescribed prime. No signed reflection, local-global principle, independent-shift model, or power-sized ES count is invoked.

## 1. The index between the two orthogonal pairs

An integral lattice here is positive definite, of rank three and Gram determinant p. Write `Q(x)=(x,x)`. Choose **orthogonal** nonzero `W,Z` with a common partner `l`:

    (W,Z)=0,              (l,W)=(l,Z)=1.

Write `Z−W=2d U` with `d` a positive integer and `U` primitive. Require `(W,U)` even. Thus `U,l` are a second orthogonal pair. Require also that W generates the quotient by the **saturated** plane `Π=L∩span_ℚ(U,l)`. Set

    H=Q(U),           I=[Π:ℤU+ℤl]=[L:ℤU+ℤl+ℤW].

We have `I|H` automatically. Put `a=H/I`. **Frame test: `I|a` or `a|I` (equivalently `gcd(I,a)∈{I,a}`) suffices for ordinary ES.** Call this a paying frame. In particular, if H is a prime power the frame pays. Every ordinary solution occurs with `I=1` (Type II) or `a=1` (Type I). All assertions about reaching a payment below include the divisibility alternatives, not only those two equalities.

**Proof.** Exchanging W,Z negates U and leaves the conditions unchanged. Orient so `Q(W)≤Q(Z)`. Orthogonality gives

    Q(W)=4bd,    Q(Z)=4td,    b+t=dH,    1≤b≤t,   (U,W)=−2b.

Indeed `Q(W)=−2d(W,U)` and `Q(W)+Q(Z)=4d²H`. The vector l is primitive by its pairing with W. Complete it to a basis `v,l` of Π and adjust v by l so `(W,v)=0`. Choose the sign so

    U=I v−2b l,         (I,2b)=1.

Here and in scalar formulas `( , )` between integers denotes gcd. Since `(U,l)=0`, we have `Q(l)=g I`, `(v,l)=2gb` with g a positive integer. With `k=Q(v)`, the Gram matrix and determinant give

    G = [ k    2gb     0  ]
        [ 2gb   gI     1  ]                                           (1)
        [ 0      1    4bd ],

    a=kI−4gb²,     H=aI,        p=4gabd−k,
    4gbt=pI+a,     b+t=daI,     kI=4gb²+a.                           (2)

In particular I is odd, `a≡−I mod 4`, `H≡3 mod 4`. Conversely, positive integers in the last line of (2) with `(I,2b)=1` give (1) with determinant p. The leading minors are `k,ga,p`; the displayed vectors in this basis, `W` the last basis vector and `Z=W+2dU`, recover the frame. No restriction that a frame be reduced. In the notation of HSUPPLY §12 the six scalar parameters `a,c,J,F,t,d` there are `b,t,g,d,I,a` here.

The coprimality gives `(I,2bt)=1`. With `δ=(I,a)`, (2) implies `δ|g`. Replace

    (g,I,a,d) by (g₀,I₀,a₀,d₀)=(g/δ,I/δ,a/δ,dδ²),                 (3)

keeping `b,t,k`. This preserves (2), **not necessarily the lattice**. The frame test accepts when one of `I₀,a₀` is 1. By substitution the three denominators are then

    I₀=1:    (g₀bt, p g₀bd₀, p g₀td₀),
    a₀=1:    (g₀bd₀, g₀td₀, p g₀bt).

For completeness, clearing denominators shows exactly one or two of the three must be multiples of p (all three would give `4≤3`). Divide those by p and take out the full common gcd g of the resulting three numbers. After this gcd removal, any prime appearing has its maximal valuation on exactly two of the numbers: for a prime different from p this follows by clearing the equation, and at p the reduced numbers also have no unique maximum. Indeed, with two p-multiples the equation is `4=p/x+1/Y+1/Z` with `p∤x`, forcing equal valuations if either Y or Z is divisible by p; with one p-multiple `4=p/X+p/Y+1/Z` forces `p∤Z`. Thus the original reduced numbers, before removing g, are `gbt,gbd,gtd` with `b,t,d` pairwise coprime; assign `gbt` to the exceptional slot. With two p-multiples one gets `d(4gbt−p)=b+t`; with one, `d(4gbt−1)=p(b+t)` and `p∤d`, hence `4gbt=pI+1`, `dI=b+t`. In both cases `(I,2b)=1` and `k=(4gb²+a)/I` is integral by (2). This is the usual ES parametrization, cf. [GEOM_LATTICE §2](../z84/GEOM_LATTICE.md).

**Sign and size.** Since `a≤2t≤2gbt`,

    2gbt≤p I,     k/p=(4gb²+a)/(4gbt−a)≤3,     gabd≤p.             (4)

Equality `k=3p` would require `b=t, a=2t`, inconsistent with odd a. Thus `ga<p`. Now `k≡−p mod 4ga`, so `gcd(ga,k)=gcd(ga,p)=1` by `ga<p`, and `(2gb)²≡−ga mod k` by (1). Quadratic reciprocity gives `1=(−ga/k)=−(ga/p)` in Jacobi symbols: for an odd prime dividing ga the two signs from `k≡3 mod 4` and `k≡−p` cancel, and use the supplement at 2 if `2|ga`. The same sign calculation with an odd square in place of p is impossible when coprime. ∎

## 2. How far does changing a lattice really go?

All chain lattices are positive integral of determinant p. A step places two lattices in one rational quadratic space by an isometry and costs the index of their intersection in either (equal by the determinants). Cost along a chain is the product. A primitive plane is a saturated rank-two sublattice. Its determinant, for a primitive normal covector n, is `adj(G)[n]=nᵀ adj(G)n`, by completing a basis of its kernel. A specified q below denotes a **prime** different from p.

**Exact reach from the q-plane family below p.** Given a lattice L, the least cost `<p` of reaching L from **some** lattice having a primitive plane of determinant q is the least positive `w<p` for which L has a primitive plane of determinant `N=q w²` (both minima infinite if empty).

**Proof of the truncated assertion.** Transport the rational plane through the identifications, taking its primitive section each time. The two plane indices at a step divide the ambient index by injection. Hence at the end the determinant is `q w²`, with w positive rational whose reduced numerator divides the chain cost. Integrality and squarefreeness of q force w integral. This direction is the index observation of SELLING §6.

Conversely suppose `N=q w²` occurs in L with normal n. Put `u=adj(G)n`, so `Q(u)=pN`, `n(u)=N`, `(u,x)=p n(x)`. In the same space take

    K={x∈L:w|n(x)},              L′=K+ℤ(u/w).

The pairings are integral, including `Q(u/w)=p q`. At each prime of w some entry of u is a unit by primitivity of n and invertibility of `adj G` there (`p∤w` since `w<p`, and `det adj G=p²`). Thus `L∩L′=K` and the index on each side is w. On L′ the functional `n/w` is integral and primitive already on K. Its plane has determinant `q` by the dual norm formula. This proves the claimed converse below p. ∎

This test is **from the family**, not a chosen start. For one specified start the plane replacement of SELLING §4 costs at most an extra `√q` when `q<p`. The obstruction below applies even with the whole family free at the beginning. No upper comparison is needed.

## 3. Rigidity of short plane determinants

For (1), the following four primitive planes come with the frame. Both orientations may be used, but only the one with `b≤t` is needed for necessity.

| plane | determinant |
|---|---:|
| `v,l` | `ga` |
| `l,W` | `4gIbd−1` |
| `U,W` | `4bt` |
| `v,W` | `4bd k` |

In the third row use `(I,2b)=1` and `Q(U)=aI`. The following is **for every prescribed p**, even for mixed frames.

**Short-plane lemma.** If `N≥2` is a primitive plane determinant and `p>2N³`, the plane is in the table. For `p>4N²` the only possible additional plane has primitive normal `(x,y,0)` with `xy(I x−2b y)≠0`. For the latter range, among all p in `(P,2P]`, given N, the number of p admitting this additional case in **any paying frame** is

    ≪ P^{o(1)} N^(5/2)/√P.                                        (5)

Here we count exceptional *inputs*, not all solutions with multiplicities.

**Proof.** For primitive normal n of the tested plane, Cauchy gives `p n(V)²≤N Q(V)` for every vector V. Also two distinct primitive planes of determinants `N,D` have `N D≥p`: the two-by-two Gram determinant of their normals under `adj G` is positive and divisible by p since `adj G` has rank one mod p. If the plane is not `v,l`, then `ga≥p/N`, so `bd≤N` by (4). In particular `n(W)=0` when `p>4N²`. Write `n=(x,y,0)`. If `x=0`, `y=0`, or `r=I x−2b y=0`, the plane is one of the last three rows.

Otherwise `k,gI,H≥p/N` from `v,l,U`. Put `z=a/(4gbt)≤1/(2gIbd)≤N/(2p)`. Then

    1/N ≤ k/p = (b/t+z)/(1−z),     b/t ≥ 1/N−(N+1)/(2p).

For `p>4N²`, `N≥2` this gives `t≤(3/2)Nb`, hence `H=(b+t)/d≤2N²`. This rules out the additional case at `p>2N³`.

Here is the saving when that last exclusion fails. Direct expansion gives

    m=(N+x²)/(4bd) = gI x²−4gb xy+k y²,      m I = g r²+a y².       (6)

We have `|r|≤√(N H/p)≤√2 N^(3/2)/√P`. Since r is a **nonzero** integer, this costs at most `2√2 N^(3/2)/√P` choices without any `+1`. Also

    |xy|≤ (N/p)√(k g I) = (N/p)√(4g²b²+ag) ≤ 3N

since `gb≤gabd≤p` and `ag≤p` by (4). Fix x,y,r. The positive b,d have only `P^{o(1)}` possibilities by the first part of (6); then `I=(r+2b y)/x` is fixed since `x≠0`. If `a|I`, only divisor-many a remain, and the second part of (6) fixes g because `r≠0`. This gives (5) by summing the `O(N log(2N))` pairs x,y.

For `I|a`, write `a=I a₀,g=I g₀`. Then `k=4g₀b²+a₀`, `gI≥p/N` and `gabd≤p` imply `a₀≤N`. Since `k≥p/N>4N`, `k≤ 6g₀ b²`. Consequently

    |xy| ≤ 3N g₀ I b/p ≤ 3N/(I a₀ d).

Now choose x,y,**a₀** together with `|xy| a₀≤3N`, costing `O(N log²(2N))`. Again choose r, b,d as above, and recover I,a,g and p. This proves (5) including frames only paying after (3). ∎

## 4. A whole-basis repair, not a pivot or a slot resplit

At `p=3361` the following mixed and pure data have the **same ternary lattice**. In fact take

    p=3361+5148j,    d=6+9j,    D=8+11j,
    (b,t,g,d,I,a) = (11,91d−11,1,d,7,13),
    (b′,t′,g′,d′,I′,a′) = (9,11D−9,13,D,11,1).

For each prime of this form with `j≥0`, the two k's are 71 and 383. From the first basis the second has columns

    (8,−19,0),    (5,−12,0),    (5,−17,1).

Indeed the determinant is −1 and conjugating (1) gives (1) for the second row: the upper planes have entries `71,22,7` and `383,234,143`, and the third norm changes by 24. This reaches the Type I triple `(117D,13t′D,117pt′)` from an unpaid frame, even keeping the **plane**, not a pair of denominator slots. It does not force any unknown prime into this progression.

**This lattice is outside the old price ≤2 target.** In an obtuse superbase of that price, after omitting a vertex the three remaining nonpositive links have absolute values summing to at most 2 ([SELLING §1](../z114/SELLING.md)). Either a line splits off or there is a path with both links −1. Here no vector has norm 1: off the plane of determinant 13 its norm is at least `p/13` by Cauchy, and in the plane the norm is `((22x+7y)²+13x²)/7`. Splitting off a line would require a unit vector (the determinant is prime, and a positive integral binary unimodular lattice represents 1 by Gauss reduction). For a path with diagonal `A,B,C≥2`, `p=ABC−A−C≥ABC/2`. A primitive plane of determinant 13 would have a coordinate normal, since two nonzero coordinates force two diagonals `≥p/13` by Cauchy, impossible here. Thus `AB−1=13`, `BC−1=13` or `AC=13`. The last is impossible. The other cases require `p≡−j mod13` with `j|14`, contrary to `p≡7 mod13`. Hence even a successful same-lattice repair can reach something other than a cheap path.

**Separation from one resplit.** Require in addition `j≡0 mod (840·11·16·25)`, still infinitely many primes by Dirichlet (3361 is prime and coprime to the combined step). Here 840 keeps `p≡1 mod 840` including the inessential 7 and fixes `d,D mod 3`; 11 fixes d and t′ mod 11, 16 fixes the dyadic valuations and 25 the indicated residue mod 25. Even allowing arbitrary positive share pivots and permutations on either side, the two associated rational triples

    (g a b d, g a t d, p g b t/a)

cannot share any denominator variable or any ratio of two. This is a separation between **these two orbits**, not from all possible integral triples. It also distinguishes the repair from running on one mixed center by pivots alone.

Here is the invariant, following [HSUPPLY §§7,11–13](../z113/HSUPPLY.md). The shares `p/(4X_i)` are proportional to `p t,p b,d a²`. Their sum before division is `4g b t d a`. They have the form

    u_i=p^{e_i} c_i R_i²,    Σu_i=p^h 4g c₁c₂c₃ R₁R₂R₃,
    (c₁,c₂,c₃)=(t,b,d),     (R₁,R₂,R₃)=(1,1,a) initially.

All the `c_i R_i` are pairwise coprime, the roots are odd and prime to `p g`, and p divides none of `g c₁c₂c₃`; initially use `(11,d)=(9,D)=1`, `13∤11t` in the old row and the displayed sizes. A pivot replaces a share by its complement, keeping the other ratio. On the unnormalized vector it replaces `u_i` by `(u_j+u_k)²/u_i`, fixing the other two. Thus `R_i` is replaced by the p-free part of `p^h 4g c_j c_k R_j R_k−p^{e_i}R_i`, after removing an overall power of p. This integer is odd and coprime to `g c_j c_k R_j R_k`; the new sum is the old sum times `(u_j+u_k)/u_i`. This proves the invariant, renormalizing to a primitive integral vector each time.

Ignoring p, the reduced numerator of slot i is `g c_j c_k R_j R_k`, and the reduced ratio of two shares has components `c_i R_i²,c_j R_j²`. The old slot valuations at 2 are `1,1,0`, the new ones `3,3,0`. For the only possible match (slot 3), the old numerator cannot contain 3 since `3|d`, whereas the new one contains 9. In a ratio, even labels have different 2-valuations and odd labels cannot match: both old odd labels contain 5 or 11, respectively, to **odd** valuation, and neither new odd label does. For the valuation at 5 use `t≡535 mod 25`. In particular the entire calculation applies at 3361. ∎

## 5. What can one ask at the first nonresidue?

### 5.1 Pointwise consequence

For any odd prime `q` with `p>2q³`, **some** lattice with primitive plane determinant q has a paying frame if and only if one of these holds:

1. Type I at level q: `4qbt=pI+1, b+t=dI` with positive integers (no primitivity required), giving `(qbd,qtd,pqbt)`.
2. `4bt=p+q`, `q|b+t` (Type II with multiplier 1).
3. For positive b,d, `bd|(q+1)/4`, `q|p d+b` (only when `4|q+1`).

Indeed in §3 only the first two planes have odd determinant. At `ga=q`, (3) needs `δ²|q`, hence `δ=1`; for Type II `I=1` gives `a≡3 mod4`, so `g=1,a=q`. At `4gIbd−1=q` the expression is unchanged by (3). The normalized Type I case would have `p=4g₀bd₀−k≤q`, impossible. In Type II, `q t=p d₀+b` follows by multiplication. Conversely the third test gives `g=(q+1)/(4bd), t=(p d+b)/q`, `a=(b+t)/d=(p+4gb²)/q` integral, so (1) applies, as it does directly for the first two tests. No sorting convention is needed for these constructions. In particular if `q≡1 mod4` **only** the first test is available, even with arbitrary changes of basis and cancellation of any common index. Tests 1 and 2 require `(q/p)=−1` by §1 (`ga=q`). Test 3 also forces it: every odd prime factor of `(q+1)/4` is a square mod q by reciprocity, and 2 can occur only for `q≡7 mod8`, so `(p/q)=(−b/d | q)=−1`. Thus no test works at a residue q. At the least nonresidue q the criterion applies whenever q is odd and meets the bounds; it does not prove a hit there.

### 5.2 Adverse control

At `p=3361`, `q=11`, the mixed frame `(1,2750,1,1,3,917)` has `4gIbd−1=11`. But all three tests fail. For test 2 use `bt=843=3·281` and for test 3 the possible values of `−b/d mod 11` are `10,7,8`, not 6. In test 1 use `11bd≤p` by (4) after sorting and `k|44b²+1`; this elementary exhaustive loop returns `[]` (author and independent Opus B replay):

```sh
ulimit -v 850000
timeout 12 uv run --offline --no-project python -B - <<'PY'
print([(b,d) for b in range(1,306) for d in range(1,306//b+1)
       if 0<(k:=44*b*d-3361) and not (44*b*b+1)%k])
PY
```

Thus changing from the 11-plane family to the 13-plane family in §4 is not cosmetic.

### 5.3 All the cheapest failures, at a different prime

Take `p=1801≡121 mod 840`. A vertex is any frame of §1, up to isometry and exchange of W,Z. Give it price `min(I₀,a₀)`. Allow either of two moves:

* Refit the entire frame on the same integral lattice.
* Keep just the rational squareclass of **any** of the four plane determinants in §3, using **either** orientation independently at each end. No bound on lattice index and no requirement to keep which row it is. This allows, in particular, passing a rational plane through any chain if it starts and ends marked in the table.

**CERTIFIED.** There are 47 parameter tuples, 26 paying. From **none** of the five price-three tuples does either move go straight to payment. The three with `I=3` are even closed **as a set**, so from these no number of such moves works, even allowing the price to rise. The other two have `a=3,I=53` and the latter claim is not made for them. This is not a trap for arbitrary resplits: `455` from `(b,t,g,d,I,a)=(1,104,13,7,3,5)` is an integral slot `gabd` and occurs in the Type II solution from `(1,455,1,24,1,19)`.

Replay (exact integers; independent Opus B replay uses a theta series instead of the signature):

```sh
ulimit -v 850000
timeout 12 uv run --offline --no-project python -B scripts/z126_wild2.py
```

Completeness: enumerate `p/4<X=gabd<p` by (4), all ordered splittings, then recover I from `k=4X−p`, and t from (2). The parameters fix the lattice and frame by (1). For the second move test whether a product of the two indicated determinants is a square. To exclude isometry it suffices to compare the **sorted seven minima in nonzero cosets mod 2**. The elementary Selling calculation as in [SELLING §§1–2](../z114/SELLING.md) is short: add to a basis its negative sum to give a superbase. For a positive inner product of columns j,k, negate j and add its old value to each of the two columns other than j,k. This preserves the superbase property and reduces the sum of norms by twice the inner product. At termination all off-diagonal entries are nonpositive. Then `Q(Σx_i e_i)=Σ_{i<j} −(e_i,e_j)(x_i−x_j)²`; a zero-one representative with the last coefficient zero simultaneously minimizes each summand in its parity class. No converse to this isometry test is needed.

§6 instead allows **unmarked** planes at the destination, for a range of costs.

### 5.4 A tilt really can supply the missing solution

This example tests whether the threshold `2q³<p` in §5.1 was merely an artifact of Cauchy. It gives a construction through a **different** plane when every one of the three conclusions fails at that very q.

Take odd `b≥5`, `y=b+2`, and set

    I=1+2by,   g=I−y²=b²−3,    k=4b²−2by+1,
    d=a=1,     t=I−b,          p=4gb−k=4b³−2b²−8b−1.

We have `kI=4gb²+1` and `(I,2b)=1`, giving (2) and a Type I solution whenever p is prime. For the primitive normal `(1,y,0)`, the second equation of (6) gives `m=1` since `r=1`, hence

    N=4b−1,             p∼N³/16.

This plane is not any of the four rows (its normal fails all four tests in the proof of §3). Thus for **the given frame** even the exponent 3 in the short-plane rigidity cannot be decreased, conditional on Bunyakovsky for infinitely many prime p, on Schinzel H for infinitely many pairs with both p and N prime. Indeed for `b=95+840j` both polynomials are irreducible (for the cubic check the candidates `±1,±1/2,±1/4` before substitution), positive at infinity and admissible: at primes dividing 840 use the nonzero values at 95 from the finite check below; every other prime exceeds the degree sum. Here `p≡289 mod 840`. This conditional assertion is about rigidity for the frame, **not** absence of other frames at the same prime. No assertion of infinitely many primes requires the conditional clause elsewhere in this note.

**Actual escape at one hard prime.** At `b=95`, `p=3410689`, `q=N=379`, even `p>4q²` holds. None of the three tests of §5.1 works at this q, yet the displayed frame pays, giving `(95g,tg,95pgt)` at `g=9022, t=18336`. The following exact loop gives three empty lists. For I, bound `bd` by (4) and test the necessary divisibility; II uses the smaller divisor. Thus price-one access in a q-plane lattice does not, without the threshold, require any of those three arithmetic exits.

```sh
ulimit -v 850000
timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
p,q=3410689,379
assert all(all(n%d for d in range(2,isqrt(n)+1)) for n in (p,q))
print([(b,d) for b in range(1,p//q+1) for d in range(1,p//(q*b)+1)
       if 4*q*b*d>p and (4*q*b*b+1)%(4*q*b*d-p)==0])
n=(p+q)//4
print([b for b in range(1,isqrt(n)+1) if n%b==0 and (b+n//b)%q==0])
print([(b,d) for b in range(1,96) for d in range(1,96//b+1)
       if 95%(b*d)==0 and (p*d+b)%q==0])
PY
```

### 5.5 Inverting the tilt at the cubic threshold (pointwise)

**Proposition.** Fix `c>0`. For given `p,N` with `p≥c N³`, `p>4N²`, the entire tilted case of §3 — **including nonpaying frames** — is obtained from `O_c(1)` quadratic equations. Specifically there are `O_c(1)` pairs (oriented frame `b≤t`, tilted normal `±n` with `adj(G)[n]=N`) up to integral isometries, each obtained from a quadratic in `Y=ay`. Moreover, at one given p, *without specifying N*, all such tilts on frames with `a=1` are obtained using the actual divisors of `O_c(1)` integers `rp+x` with bounded coefficients. On frames with `I|a`, the corresponding p's are contained in finitely many cubic polynomial images over ℚ (constants may depend on c).

**Proof.** Write `≪` with constants depending on c, and assume N sufficiently large in terms of c (the bounded remainder is finite since a tilt has `p≤2N³`, and (4) bounds all frame parameters by first bounding X as in §5.3). The proof of §3 gives

    |r|≪1,    N²≪H≤2N b/d,      bd≤N.

Thus `d≪1, b≍N, t≍N²`. Since `k/p=(b/t+z)/(1−z)` and `z≤N/(2p)`, also `|x|≪1` by Cauchy. Hence `m=(N+x²)/(4bd)≪1` and `I=|2by+r|/|x|≫N` as `y≠0`. Consequently `a=H/I≪N`.

Choose the bounded nonzero integers `x,r,d,m`. They determine b. Instead of taking a free factor of H, reduce `p I+a=4gbt` modulo b after multiplying by x:

    b | p r + a x.                                                   (13)

There are `O_c(1)` choices for a, since `b≍N`, `a≪N`, and the modulus for a is `b/gcd(x,b)`. For each set `Y=a y` and solve

    4bd x Y²−2b(N+2x²)Y+x(p r²+4m b²)−N a r=0.                    (14)

Indeed `g r²=m I−a y²` by (6); multiplying `p=4gabd−(4gb²+a)/I` by `r²` and using `4b²y²−r²=I x(I x−2r)` gives (14) after substitution of `I x=2by+r` and `4mbd=N+x²`. Equivalently the discriminant divided by four is

    (bN)²−4bd x r(xpr−N a).

Recover y,I,g,t,k in turn, checking integrality, the equations (1)–(2),(6), coprimalities, positivity, `b≤t` and `gcd(x,y)=1`. This is a finite inverse; the inequalities in the proof use only elementary absolute constants. At `a=1` one can instead begin with the divisors in (13) (the dividend is nonzero for large p) and then set `N=4mbd−x²`.

If `I|a`, then `a=I a₀, g=I g₀`, so `I≍N`, `a₀≪1`, and `g₀ r²+a₀ y²=m` bounds `g₀,y`. Now

    p = 4g₀ a₀ b d ((2by+r)/x)²−4g₀ b²−a₀

is cubic in b with every other letter bounded. This proves the proposition. The `a=1` assertion does **not** substitute a fixed numerator for the moving a on the whole `a|I` side. ∎

## 6. The obstruction with growing cost

**Theorem.** For every fixed `ε>0`, at `≫_ε P/log P` primes `p≡1 (840)` in `(P,2P]`, for all sufficiently large P, the following coexist:

* A Type II solution exists, even on ★.
* There is a prime `q` and a frame with `I=3`, `a>3` coprime to I, in a determinant-p lattice with a primitive plane of determinant q. The normalized price `min(I₀,a₀)` is as small as possible without paying.
* From **every** lattice with a primitive plane of determinant q, **any** chain ending in a lattice admitting **any** paying frame of §1 costs `>p^(1/4−ε)`. This includes arbitrary changes of bases and composite or even neighbour indices. No constraint at all on finding a frame at intermediate lattices.

This is different from the price-three-to-two barrier of SELLING: the *index of the orthogonal pair in its saturated plane* is three here, not a sum of conorms. Neither theorem permits charging just the largest step rather than the product. We do not exclude an inexpensive solution by leaving the lattice method, including at the specific primes in the proof.

It suffices to treat `0<ε<1/20`. Put `η=ε/4` and work with the following pairs of primes:

    P^η≤ q ≤ P^(2η),      q≡11 mod 36,
    P<p≤2P,     p≡1 mod 12600,     p≡−1 mod 11,     9p+1=q M.      (7)

Write `W₀=P^(η/10)`, `W*=(2P)^(1/4−ε)`. We require

    s² ∤ M   for every integer 2≤s≤W₀.                             (8)

The easy solution is `p=4·3·1·B−1−B`, `B=(p+1)/11`, giving denominators `3B,3pB,3p`. The frame is

    b=d=1,   g=(q+1)/12,    I=3,    t=M,    a=(M+1)/3.

Indeed `q≡2 mod9` gives `M≡5 mod9`, so `a≡2 mod3`, and `4g t=3p+a`. The frame's `l,W` plane has determinant `4gI−1=q`. The character is correct also directly: `(p/q)=(−1/q)=−1`. This gives the first two parts for every pair, without any asymptotic transfer.

By §2 it remains to exclude primitive plane determinants

    N=q w²,             1≤w≤W*                                      (9)

on paying frames. Here `N≪P^(1/2−2ε+2η)`, so the second range of §3 applies. In the rest of the proof we discard `o(P/log P)` pairs, counted with their q's, from (7)–(8). Repetitions in all upper bounds are harmless.

## 7. Two sparse alternatives: tilted planes and the first row at Type I

**Tilted planes.** The count (5) over all q,w is at most

    P^{o(1)} P^(2η) W* (P^(1/2−2ε+2η))^(5/2) / √P
       ≪ P^(1−6ε+7η+o(1)).

Thus we can use just the table of §3. Here `p` is varied **only** to exclude a descent method on a population, not to infer pointwise supply.

**First row, Type I.** If `ga=N` and `a₀=1`, then `g₀=N/δ²=q (w/δ)²`, with `δ|w`. In the normalized Type I solution put

    h=(w/δ)b,    v₀=(w/δ)d₀,     K=4q h v₀−p=k.

Thus a hit at **any** of these levels would give

    q h≤p,      K I₀=4q h²+1,      K≡I₀≡3 mod4,
    9K≡1 mod q,             I₀≡9 mod q.                            (10)

The first inequality uses (4). In particular `K≥q/9` and `I₀>q`, since the positive candidate 9 has the wrong residue mod 4. For fixed q and a dyad `R≤h<2R` consider the smaller of K and `I₀`, say f. We have `q/9≤f≤5√q R`, in one of two progressions mod q. The number of f is `O(R/√q)` (a nonempty dyad has `R≫√q`). The sum of `1/f` is `O(log P/q)` by the same progressions with the lower cutoff. For each f, `4qh²≡−1 mod f` has `P^{o(1)}` classes by prime powers, as f is odd and coprime to q. Thus there are `≪P^{o(1)} R/√q` pairs `(h,f)`. Each specifies at most two K's, and `p≡−K mod 4q h` costs `O(P/(qR))` possibilities, since `R≤2P/q`. Summing the resulting `P^{1+o(1)}/q^(3/2)` over all q in (7) discards `o(P/log P)` pairs. This is an absence result on the particular phase (7), not on all primes with `(q/p)=−1`.

## 8. The rest of the table

In the following analysis of the four rows, use (3) and denote the normalized parameters by `g₀`, `d₀=δ²d`, `A=a₀`, `J=I₀`. Thus

    4g₀bt=pJ+A,      b+t=d₀ A J,      kJ=4g₀ b²+A,
    p=4g₀ A b d₀−k,                AJ≡3 mod 4.                       (11)

The target is **pure** at these parameters: `A=1` (I) or `J=1` (II). Note carefully that the last plane in the table still uses **d**, not d₀. We first give counts sufficient for `w>W₀`, then handle the short range. For each fixed N, costs of the form

    ≪ P^{o(1)} (P/N+√P)                                           (12)

suffice for the longer range, because their sum is

    ≪ P^{o(1)} (P log P/W₀ + √P W* P^(2η)) = o(P/log P).

A cost just `P^{1/2+o(1)}` per N is negligible in **both** ranges.

### 8.1 First row at II

Here `g₀ A=N/δ²=q u²`, `u=w/δ`, `δ|w`. Instead of (12) we count **once** at `N′=q u²`, `1≤u≤W*`. For a split `g₀ A=N′`, `b≤√(P/g₀)` by `4g₀b²≤4g₀bt=p+A≤4P` (`b≤t`, `A≤N′`), and given b the variable t satisfies `t≡−b mod A`, `t≤P/(g₀b)`. This gives (12) with `N′` for the whole split sum by the divisor bound. Hence take `u≤W₀`.

If `q|g₀` then `A≤u²` and `9A≡1 mod q`, impossible. Thus `q|A`, `g₀≤u²`, and

    36g₀ b² ≡1 mod q

by (7), (11) and `t≡−b mod q`. There are at most two classes of b modulo q, with `b≥√q/(6√g₀)` since `36g₀ b²≠1`. Counting t again gives per split at most

    ≪ (P/(g₀q)) (√g₀/√q + log P/q) + √P/q + 1
    ≪ P^{1+o(1)}/q^(3/2).

The reciprocal sum here keeps the first b in each progression separately. Summation over `u≤W₀`, splits and q still costs `o(P/log P)` since `W₀=P^(η/10)`.

### 8.2 Second row

Here `N=4g₀Jbd₀−1`. At I this is at least p, impossible. At II we have

    p≡−4g₀ b²≡−b/d₀ mod N,           4g₀ b d₀=N+1.

Thus (12) follows by counting divisors of `N+1` and a progression mod N. For `w≤W₀` we have `d₀≡9b mod q`. If `d₀≥q`, then `g₀b≪w²` and `36g₀ b²≡1 mod q`, impossible since `w⁴=o(q)`. If `9b≥q`, then `g₀d₀≪w²` and `4g₀ d₀²≡9 mod q`, also impossible (equality cannot hold). Thus `d₀=9b`. But then

    N=36g₀ b²−1,       9p+1=(9A−1)N.

Consequently `w²|M`; (8) forces `w=1`, contrary to `q≡11 mod36`.

### 8.3 Third row

Here `N=4bt`, and `H₀=A J` divides `b+t`. At II we need `p≡−H₀ mod N`, at I `p H₀≡−1 mod N`. This gives (12). For `w≤W₀` interchange the two sides if necessary so `q|t`, `b≤w²/4`. At II, `9H₀≡1 mod q`; at I, `H₀≡9 mod q`, with 9 itself excluded mod 4. Thus `H₀≫q`, `d₀=(b+t)/H₀≪w²`. In II it follows that `d₀≡9b mod q`, hence `d₀=9b`, giving

    9H₀−1=t/b=q(w/(2b))².

In I we instead have `b≡9d₀ mod q`, hence `b=9d₀`, giving

    H₀−9=t/d₀=q(w/(6d₀))².

Each rational square is integral since q is prime and the left side integral. Both left sides are 2 mod 4, impossible.

### 8.4 Fourth row, with the index cancellation allowed

Now `N=4bd k`; fix b,d,k at divisor cost. At II we have `k=4g₀ b²+A`, `p+k=4g₀ A b d δ²`. For each g₀ the number of positive δ is at most `O(√(P/(g₀ A bd)))`. The sum over g₀ is `O(√P)` because

    Σ_{1≤g₀<k/(4b²)} (g₀(k−4b²g₀))^(−1/2) ≪ 1.

Indeed up to `k/(8b²)` use `k−4b²g₀≥k/2`; in the rest use `g₀≥k/(8b²)` and sum inverse square roots in a progression of spacing `4b²` starting at ≥1. When nonempty `b≪√k`. This handles the whole II range.

At I use `k|4g₀ b²+1` and `p=4g₀ b d δ²−k`. Thus g₀ is fixed mod k when possible and `δ≪√P`. For each δ there are `O(P/(N δ²)+1)` choices. This gives (12), and even on `w≤W₀` the part `δ>W₀` costs `O(P/(N W₀)+√P)` for fixed b,d,k, negligible after summing. We are left with `w,δ≤W₀`. If `q|bd` then `k≤w²/4` and `9k≡1 mod q`, impossible. So `q|k`, `bd≤w²/4` and `k|p b+d₀` by (11) at I. Thus `b≡9d₀ mod q`, forcing `b=9d₀` since `d₀≤W₀⁴=o(q)`. Now

    k=q (w/(6δd))²,             p=36g₀ d₀²−k,           k|9p+1.

The last divisibility uses `k|4g₀ b²+1`. The rational ratio in the first equality is integral by squarefreeness, and its square divides M. By (8) the ratio is one. But `9∤p+q` by (7). This exhausts the table.

## 9. There are enough source pairs

For clarity the sieve here needs only small moduli. Take `m=12600·11`; the two fixed conditions on p in (7) give a reduced class mod m. The prime q is eventually coprime to m. For each q the further condition on `9p+1` fixes a reduced class mod q. Write `L=li(2P)−li(P)`. Bombieri–Vinogradov and the PNT for primes `q≡11 mod 36` give

    #pairs before (8) = (L/φ(m)) Σ_q 1/(q−1) + o(P/log P) ≫ P/log P,

because the sum over the power interval tends to `log(2)/φ(36)`. In (8) it suffices to exclude prime squares. At `2,3,5,7,11` the fixed congruences already exclude them in `9p+1`. For any further prime `s≤W₀`, impose `s²|9p+1` to count failures. In both uses apply Bombieri–Vinogradov to the difference of the prime counts at `2P` and P, taking the maximum over reduced classes at each modulus. The moduli `m q`, `m q s²` are distinct over the choices of q and `(q,s)` and `≪P^(2η+η/5)`, hence below `√P/log^B P` for any fixed B at large P. The union bound therefore costs at most the preceding main term times

    Σ_{s prime, s≥13} 1/(s(s−1)) ≤ 1/12,

plus `o(P/log P)`. This proves the claimed supply after (8), and §§7–8 remove only a lower-order count of pairs. Each p can occur `O_η(1)` times since the q's divide `9p+1` and exceed `P^η`. This proves §6. ∎

## 10. Decision and next test

**Assessment.** In the first attempt I tried to lower an individual off-diagonal entry in the three-vector genus construction. Its divisibility condition was the old positive-root move of [RAW §1](../z112/RAW.md). Allowing the second orthogonal pair instead produced the actual change of center in §4. The small-plane calculation then ruled out always doing this at the available index, even with no requirement of staying centered during the search. The proof does not distinguish an absent solution from a bad *choice* of the small plane at the start; indeed §6 deliberately makes the former impossible.

The exponent 1/4 is the limit from `N=q w²<√p/2` in §3; sharpness is unknown. A bound c>1 on individual step indices forces more than `(1/4−ε)log p/log c` steps from the §6 starts, not failure of logarithmic walks or searches.

A sharper **pointwise** test for a new launch selector is §5.1: in the region `2q³<p`, an odd prime plane outside the three stated tests cannot possibly carry a paying frame. In particular starting at a prime `q≡1 (4)` with `(q/p)=−1` and hoping to manufacture Type II by varying the integral basis, even after freely replacing the entire plane with one of the same determinant, cannot bypass the Type I gcd test. This last restriction holds for every prime `q≡1 (4)`; for a residue even that test is impossible. For a different next test allow the transported plane to **tilt**. At the cubic threshold, §5.5 leaves only a bounded collection of shifted dividends for `a=1`, and just cubic families on the `I|a` side. But even including the remaining `1<a|I` branch, by (5) the number of p in `(P,2P]` admitting a paying tilt with `N≤P^ρ` is `≪P^((7ρ−1)/2+o(1))` for `ρ<1/2`. Thus no tilt selector in this range with fixed `ρ<3/7` can work at every large p. A sharper test would be to use (13)–(14) with growing coefficients at `P^(3/7)≤N≪√P` and identify the first range in which tilted contacts can occur on a positive proportion. The square must give `a|Y` and in the Type I branch `a|I=(2by+r)/x`, as well as (6), not just an integral discriminant root. No procedure here chooses a successful launch or a successful tilt at every prescribed prime. That is the unresolved supply step, not a genus or reachability assertion.
