# TRANSPORT — what an exceptional loan can actually finance

## §0

Result: For a §7 loan of [LOAN](../z122/LOAN.md), the two one-turn completions have exact arithmetic tests. LOAN §7 and THREE §12 already give Type II for opposite exceptional loans on any degree-three return, respectively one backwards edge on a symmetric degree-three return. Here the exceptional class forces an explicit test at an original cut, without deciding which splice pays; conflicts force both C tests at any degree.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5, [SPLICE](../z120/SPLICE.md) §1, [BRIDGE](../z121/BRIDGE.md) (1), [LOAN](../z122/LOAN.md) §§2,7–10, [THREE](../z122/THREE.md) §§3,8,12. The word-level tests in §§1–2 are elementary arithmetic given the one-turn sign formula and equations. No external priority claim.

Scope: At an actual supplied exceptional signed pair with its single reverse A traversal. Not arbitrary signed targets, nor a supply theorem for these pairs or for the divisor in §1. No proof of ES or eventual ES.

R2 (§§4–5): Two equal-cost directed arms at every prime `p=8t+9`, `t≥1`. If `p+16=(8a+3)(8b+3)` with `a,b≥1`, they supply actual centered loans (including one on each tape separately) on one and the same odd P. PROVED rel. EISEN §§5,6,8,10, MINWIND §5, SPLICE §1, LOAN §§2–3 and THREE §8; §§6–7 also use CRT, Dirichlet, the elementary two-fraction window criterion and the explicit ★ identity in §7. The construction is independent of payment and of any degree-one donor. These are **not** §1 loans: a reversed stretch can straddle the midpoint on two runs of one tape. No shortening conclusion. **§6:** explicit shortest degree three for this M in a reduced progression including 3361; the number of signed targets supplied on such a shortest path can be unbounded (also rel. Dirichlet). **§7:** two further supplies of degree three, one automatic in `9 mod 16`; at one prime there can be arbitrarily many such shortest-path centers with the same H (rel. Dirichlet, varying the prime with the requested number). The A arm at `b=1` was communicated by the parallel HALF lane; the B arm, simultaneous coupling and common R construction here do not assume any other z123 result.

R2 review: cross-model Opus [REVIEW_TRANSPORT_OPUSC](../../data/z123/xreview/REVIEW_TRANSPORT_OPUSC.md), `918517f88` on §§4–7 and §0's R2/F4 additions at `124199718` (base `be6941320`, supplements `ef92b3fa9`, `124199718`). ACCEPT-WITH-FIXES (§3 items 1–6 addressed). Line by line; independent §4 arm matrices through 5953, arm physicality through 1193, minimum c through 401; §5 replay of 36 ordered cases through 2521 (full P grid in 28); §6 checks at 3361, 7321, 15241, 31081 including `II₁` split enumeration and `U_s` identities. See the review's §1 table for coverage. No upstream re-audit, priority search, independent common-slit modeling, §6 physical-path replay of `U_s` or full P, or completed §7 sweep (timeout; hand checks only).

Review: cross-model Opus 5.5 [REVIEW_TRANSPORT_OPUS](../../data/z123/xreview/REVIEW_TRANSPORT_OPUS.md), `5ae27be05` on §§0–3 at `34b5bf43e`. ACCEPT-WITH-FIXES (§4 items 1–8 addressed). Line by line; independent exponents and completion replay to p=6000, open-cell and path replay to 1800 at total length ≤400, terminal matrix search to 6000. No upstream re-audit, independent general retiming proof, edge-level replay or search for the supply on actual P.

Triage: BARRIER-SCOPED

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | EISEN (5): the signed target already requires a negative character; the degree-three input does too. No claim for scaled solutions. |
| F2 numerator 8 | The two shears of size two give the factor 4 in (5). No guarantee the ET multiplier is even. No transfer at 241; 131 outside the prime class. |
| F3 composite | The prime degree and private-cusp classification of EISEN §8 underlie the graph; also `(p,E)=1` uses primality here. No such supply asserted at 4545. |
| F4 restricted | The completions use full Type II, not ★ or `II₁`. In particular a symmetric degree-three input need not result in a symmetric degree-one completion. R2's actual mixed loans at 3361 are compatible with no `II₁`; they have no decoder to full II here either. R2 uses the prime graph and negative Fricke midpoint (F1, F3), no claim for numerator eight (F2). |

**Screening.** At fixed p the two moving divisor tests are explicit. Neither matching a projected slit nor finding a negative character implies either test. We never infer a class from parity, an existence from a count, or a numerator-eight payment. The obstruction is for a particular short construction; there is no restriction on approaches introducing new turns away from this configuration.

## 1. Two tests on one integer

Let `p≡1 (4)` be prime. Use normalized `A,B` on both tapes. Orient a signed target as in LOAN (5) with `d>0` and the negative letter on g, reflecting and reversing or exchanging tapes as needed. Its tapes and coordinates are

    A^u B^v A^w,           A^S B^n A^(−1) B^h A^Z,
    R=4nS−1,  q=4hZ−1,    E=4uS−p,   W=4wZ−p,
    E=W+4d,    u=nE+d,    w=hW−d,    hZ=nS+vd,
    vW=R+S+Z,              W>2d,      Y=(R+2S)/(W+2d)>2v/3.          (1)

All variables here are positive. Take the reversal at f prefix `A^u B^i`, `0≤i≤v`. With `b=v−i` this gives the two directed arms

    U = (A^u B^i, A^S B^n),       V = (B^b A^w, B^h A^Z),
    T = U e⁻¹ V.

The **open edge** hypothesis gives `2i−1<Y`: the endpoints of the g slit in the contemporaneous f chart are `(R+4id)/(2d)>1` and `2i−Y`, and the latter must be below 1. Here `R>2vd` follows from `R+4S>2Z+4vd` by (1), and `4S≤R+1`. Thus `vW=R+S+Z>2vd`: (1)'s `W>2d` follows already from its other conditions. The edge positions with this strict inequality are exactly the middle-street positions: use THREE §3's strip proof (or §3 below). Put

    X=(p+E)/4=uS=wZ+d.                                              (2)

**Theorem.** A positive one-turn return can have suffix V exactly in case (C), and can have prefix U exactly in case (D):

    (C) d | X;
    (D) some positive divisor η of X is −d modulo E, and
        (n+ℓ)S/η ≥ i where ℓ=(η+d)/E.                                (3)

The suffix completion is **unique** in word pairs. The prefix completions are in bijection with the indicated divisors. Tests (C) and (D) concern genuine paths: whenever a completion exists with these projected words, a retiming realizes the arm at the very same cut. Indeed identify the lifts of the relevant O endpoints. The two tree itineraries agree up to the open cell for U, or backwards through V, and geodesics joining through that cell realize both orders. This argument uses the actual cut of T, not a projected slit. Only word-level necessity is used in §3's payment deductions. X in this section denotes the integer (2), not a prefix matrix.

Here are the outputs in the order `(f list; g list)`, starting in A:

    (C)  (d,hZ/d,w;  wZ/d,h,Z),
    (D)  (u,(n+ℓ)S/η,η;  S,n+ℓ,X/η).                              (4)

In particular the C return's first denominator is `(p+W)/4`, and the D return's is `(p+E)/4`. These really are the two neighboring pivots, not a new supply hidden in a longer loan. In (C), `d|X ⇔ d|nS ⇔ d|hZ` since `(d,E)=(u,E)=1` by primality and `p=4uS−E>3E` (since `u=nE+d>E`). With `g=(d,h)` the C hypothesis is `d/g | Z`, implying LOAN §3's direct `d/g | gZ` switch but not conversely: e.g. `p=809,(u,v,w,S,n,h,Z,d)=(35,2,206,6,1,14,1,4)` at `i=0`. In (D), `(E,η)=1` similarly, so `η|uS` and `(n+ℓ)E=u+η` give `η|(n+ℓ)S`. The one-turn equations of BRIDGE (1), from EISEN (7), in notation `(a,c,f; s,t,z)` are

    4as−p=4fz−p=(a+f)/t=(s+z)/c,       st=cf,       tz=ca.           (5)

Thus both lists in (4) are integral, satisfy (5), and contain the required arms: in C the f B length is `v+nS/d>v`. In D a divisor of X already gives a payment even if the `≥ i` test fails, just not a completion at this i.

**Necessity for U.** Put `a=u+j, t=n+ℓ`, with `j,ℓ≥0`, and `s=S`. By (5),

    f=ℓE−d+j(4tS−1),            cf=tS.

As `d<R/2<2nS`, any `j≥1` gives `f>tS`, impossible. Thus `j=0`, `ℓ≥1`, `f=η`, `z=X/η`, proving (D). This includes the case `i=0`, where the prefix itself does not fix a.

## 2. Necessity for V: exclusion of a second B continuation

Here the strict position inequality matters. In a one-turn completion put

    f=w+δ,    z=Z,      c=b+j,     t=h+ℓ,       δ,j,ℓ≥0,   bδ=0,
    W′=W+4δZ,        d′=d+δq,         m=bW−Z,    k=R+4id.

By (5), `a=ℓW′+d′`, `s=m+jW′>0`. From `ca=tZ`, `bδ=0` and `k=4(hZ−bd)−1` (equivalently `kW′+4d′m=p` since `qW−4dZ=p`), we obtain

    hZ−bd=ℓm+j(ℓW′+d′),       k=4ℓ(m+jW′)+4jd′−1.                   (6)

And `2i−1<Y` gives exactly

    k<2m+W+2d.                                                       (7)

If `ℓ=0` then `hZ=(b+j)d′`, forcing `δ=0` since `q>hZ`. This is precisely C of (4). Assume instead `ℓ≥1`. Then `j≥1` is impossible: (6) gives `k≥4m+4W+4d−1`, contradicting (7) since `2m+W+2d>0`. Hence `j=0`, `b≥1`, `δ=0`. Also `i≥1` since at i zero we would have `m=R+S` and `R=4ℓm−1`. Thus `v≥b+1`.

The remaining equations and inequalities are

    W=Z/b+(hZ/b−d)/ℓ,      (4h+2)Z<(2b+1)(W+2d)+1,
    6vd<(4h−1)Z.                                                     (8)

The last follows from `R+4S>2Z+4vd` and `nS=hZ−vd≥S`. As `hZ/b>d`, if `b≥2` use `ℓ≥1` in the first two to get

    ((2b−1)h−1)Z/b < (2b+1)d+1 ≤ (2b+2)d.

But the left side is at least `(4h−1)Z/3` (expand, using `b≥2, h≥1`), which exceeds `2vd≥(2b+2)d` by `v≥b+1`. Hence `b=1`. At `ℓ≥2` the same bound using 2 instead of 1 in the denominator yields `(5h−2)Z<9d+2≤11d`, whereas `(5h−2)Z≥(4h−1)Z>6vd≥12d`.

This leaves `b=ℓ=1`. Then `W=(h+1)Z−d` and `(h−1)Z≤3d`. From `vW=R+S+Z` we get

    S=((v−4)h+v−1)Z+3vd+1,          4vd<((5−v)h−v+1)Z

using `S≤hZ−vd`. If `v≥3`, the last right side is at most `2(h−1)Z`, whereas `4vd≥4(h−1)Z`. Thus `v=2`. Substituting for S now gives

    (3n+1)S=(h+1)Z+1,               4S+5>(4h−2)Z

by `nS=hZ−2d` and `R+4S>2Z+8d`. Hence `(h−1)Z<2`, forcing `h=1` since `hZ=nS+2d≥3`. But then `(n+1)S=4d+1`, and `4S+5>2Z` with `Z=6d+1−S` gives `S≥2d`. No integer `n≥1` works (`n=1` gives even left side; `n≥2` gives at least `6d`). This proves the theorem.

## 3. Opposite loans at degree three

**Corollary.** Let the *same* two tape words of a degree-three directed O-return P admit opposite exceptional loans of LOAN §7, on possibly different retimings. Then for at least one of the two targets (C) or (D) holds at its original cut. No symmetry, minimality or common chosen interleaving is assumed. The same applies to a single such loan on a symmetric degree-three return: its star is the other loan, and the two targets have identical tests in the orientation (1).

**Proof.** If the two original loan occurrences are ordered on the prefix grid, retime through both by LOAN §2. Use their actual path orientations in the notation `U_j e_j⁻¹ V_j`. With `P=P₀ e₁ P₁ e₂ P₂`, the three returns

    P₀ V₁,          U₁ P₁ V₂,          U₂ P₂

are directed, nonempty and have total winding five by LOAN §10. Some one has winding one. It has at least one indicated arm, which is still a prefix or suffix after reorientation, so §1 applies. In particular a middle payment would require a test on **each** target.

For initially conflicting occurrences there is a stronger fact: **both C tests hold**, with no bound on the winding of P. Indeed LOAN §§8–10 (through the exclusion of the last alternating rectangle, *before* moving a reversal along the final A) show that after adjusting along B both sides of their (9) have empty remaining words and terminal placements. They have the same tail up to tape exchange. Use hats for their current signed parameters, which need not have positive d. The two matrices are

    N_j = [[2d̂_j,−k_j],[−Ŵ_j,2Ẑ_j]],            N₂=p N₁⁻¹.

Thus `d̂₁=−Ẑ₂`, `d̂₂=−Ẑ₁` and `k₁=k₂`. Both hatted Z's are positive exponents, so both signed d's are negative: only the orientation reversed from (1) can occur. At that terminal placement `k=q−4d=R` in the original data. Thus `d₁=S₂, d₂=S₁` and `4n₁S₁−1=k₁=k₂=4n₂S₂−1`. This gives `d_j|n_jS_j` on each side. The tests are independent of the adjusted i; applying §1 after a move off the B street would not have been justified. ∎

In the original orientation (1), the open slit at i crosses the standard f quadrangle whenever `2i−1<Y`: its endpoints in the unshifted street are `R/(2d)>1` and `−Y<0`, and at positive i it crosses the vertical side corresponding to `2i−1` strictly above the real axis (THREE §3 in the reflected boundary coordinate). Directed joins before and after the crossing follow from the tree itineraries, as in §1. This is a statement about T. On the other hand **availability on P** means that P realizes the *same* segment; a projected slit visit at an unrelated relative state is not enough anywhere in this corollary.

**Shortest half** (after THREE §12, “Gap for R2”). Let `J=I e L` be a shortest directed path to a fixed negative Fricke cell M, in the sense of minimizing the winding r of `J J*` among paths to M. Suppose the reversal of an exceptional target (1) lies on J at this open edge e, and write `T=U e⁻¹ V` in this actual orientation. The directed return `U L J*` has winding at least r: twice its cost is that of `U L (U L)*` plus r, by star symmetry and the period homomorphism. The sum of its winding and that of `I V` is `r+1`. Thus `I V` is a one-turn return and `U L` is also shortest. When the orientation is (1) (or its tape exchange) this forces C; in the opposite orientation it forces D. This uses only that V is nonempty, and does not infer a loan from a tie. More generally on any symmetric odd P the two opposite exceptional loans `T,T*` exist together from one by star; unless a local test succeeds, LOAN §10 necessarily spends at least two at each of its three splices, hence needs `r≥5`.

## 4. R2: a pair of cheap arms without a payment hypothesis

Reset notation. Let p be prime, `p=8t+9`, `t≥1`. Keep **normalized** words but **original** relative matrices as in THREE §8. Thus with `D=diag(p,1)` and `E=[0,1;1,0]`, a prefix pair F,G from O has state `M=(E G E)⁻¹ D F`. A positive f step multiplies M by the letter on the right, a positive g step `A,B` premultiplies M by `B,A` respectively. Star reverses the order of the letters and exchanges the two tapes; on cells it acts by transpose. Put

    R = [−3,−2t;4,−3],        R* = [−3,4;−2t,−3].

There are two distinct directed paths from O to R*:

    U = (2t+3,1; 1,t+1),      V = (3t+3; 1,1,1),                    (9)

in exponent lists starting at A. Both have two switches total. Multiply their matrices: `(E G E) R* = D F` with original second matrices respectively `[−4t−3,2;−2t−2,1]` and `[−3,−4;−2,−3]`. The relative matrix sends the ends of the imaginary axis to opposite sides of zero, so the two open tiles overlap. This is a sufficient criterion only; M of §5 uses THREE (16) instead. The tree itineraries of a generic joining geodesic give the required positive paths (EISEN §10 and MINWIND §5); no common slit can occur with these two signs. This applies also to directed pieces between specified open cells below. The **costs** of U,V agree: in any directed completion to O the next letter if present is either A or B on each tape. At the two joints changing U to V changes the total switch count by at most two, and both totals are divisible by four. Such a completion exists by EISEN §8. Equivalently their difference has period zero, independent of the integral edge cochain used.

The stars give two equal-cost suffixes from R to O. This does **not** give a cheap incoming path to R. Choose **any** directed path `H:O→R` by strong connectivity, with no supplied O-return necessary. Its stars and (9) give two directed returns `H U*`, `H V*` of common cost c. In fact `c≥2` when `t>1`: if both were one, each tape would have exactly three runs. Since the f suffix of `V*` is ABA, H on f has no B. Since the g suffix of `U*` is `B A^(2t+3)`, H on g has shape `A^s B^h`, with zero exponents allowed (initial A is forced if nonempty). But `D F_H R⁻¹` has top row `(−3,2t)` as `F_H` is a power of A. Comparing with the original second word gives `1−4sh=−3, s=t`, impossible for `t>1`. At `p=17` the `s=h=1` case really works: take `F_H=A^5, G_H=AB`, so `D F_H R⁻¹=[−3,2;−2,1]`. The returns `H U*=(5,2,1;1,2,5)` and `H V*=(6,1,1;1,1,6)` both satisfy (5). All the applications below have `t>1`.

## 5. Four actual loans, on the same pair of words

Suppose

    p+16 = L K,      L=8a+3,       K=8b+3,       a,b≥1.

Then `t=8ab+3a+3b−2`. In particular this works for all primes `p≡1 (8), p≡6 (11)` with `(p+16)/11≥11`, by taking `b=1`. For the same H as above append the two positive runs `(B^b; A^a)` to reach

    M = B^a R B^b = [−L,4;4,−K].

This negative Fricke cell is open by THREE (16): `4<min(L,K)`. Both extreme orders are physical: `R B^b` and `B^a R` still send the ends of the imaginary axis to opposite sides of zero since `t>3b,3a`. Therefore every interleaving is allowed by the rectangle argument of LOAN §2, or by the same strict signs at the two extreme corners and ordered geodesic joins. Follow this half by its star to form P, a directed O-return; the midpoint is M. Write r for its degree, **not** a minimum. Its central block from R to R* reads

    f: B^b A^a,            g: A^a B^b.                               (10)

Define two directed prefixes of (9):

    U₀ = (2t+3,1; 1,t+1−b),         V₀ = (3t+3−a; 1,1,1).

Their endpoints are respectively

    N_A = M A^a = [−3,4;4−2aK,−K] = (R B^b)*,
    N_B = A^b M = [−L,4;4−2bL,−3] = (B^a R)*.

Indeed `A^b N_A=N_B A^a=R*`, so the last g `B^b` of U and last f `A^a` of V lead from these cells to R*. Both cells are open by star. These are the very same downstairs cells as on (10), not just slits projecting to the same label (MINWIND §5). Define two **signed** paths to M by

    J_A = U₀ followed by f A^(−a),        J_B = V₀ followed by g B^(−b).

The negative pieces reverse real edges of (10) after retiming by the indicated corners. Now **each** `J_i J_j*`, `i,j∈{A,B}`, is a signed winding-one O-walk, with net O departures at least one. Its only backwards steps form a single contiguous stretch of an actual retiming of P, traversed in reverse. To see the cost, the f lists of `AA,BB` are respectively

    (2t+3,1,−a,t+1−b,1),          (3t+3−a,−b,1,1,1)

and g lists the reversals. In `AB` they are

    f: (2t+3,1,−a,−b,1,1,1),       g: (1,t+1−b,3t+3−a),

with `BA` the star. Thus the f signs plus the g signs excluding both ends sum to four (EISEN (5), signed rule of LOAN §3). None of the reversed steps touches O: the cells before M in this block have lower-left entry 4, those after it upper-right entry 4.

Specifically in `ij` reverse the block from `N_j*` via M to `N_i` (actual backwards order from `N_i` to `N_j*`). The choices of order before and after M are independent. `AB` uses only f, **both runs** `B^b A^a`; `BA` only g, **both runs** `A^a B^b`. The two projections are complementary, but the stated occurrences cannot both be used in one order: they require different final steps into M, and different first steps out. The same issue affects `AA` and `BB`, which each borrow from both tapes. This is not a claim excluding every relocation or every other signed target.

In each case the two directed returns after cancelling just that loan against P are exactly one of `H U*, H V*` and one of `U H*, V H*`, by the two completions of `U₀,V₀` above. Hence

    r+1 = 2c.

This gives odd `r≥3`, even without assuming an odd supply to begin with. No use is made of P being shortest or not. At `r=3` all four operations thus give two degree-two returns, not a degree-one return. The arithmetic work still to do is to break the tie with a **different** operation; counting the two projected loans as paid independently would discard the ordering constraint.

## 6. Degree three, shortest at the chosen center

**Theorem.** For every prime `p≡3361 (3960)` use `b=1, a=(p−17)/88, K=11, L=(p+16)/11`. Then §5 can be implemented with `r=3` and **no** internal O. Moreover the least symmetric winding `r_M` at M is three. This is not a statement that the minimum odd winding over all O-returns, or even over all negative centers, is three. For arbitrarily large examples in `1 mod 840` the number of distinct signed targets obtained on this same P is unbounded, even for the two-run loan confined to f.

**A positive incoming arm.** Put

    x=(13p+2)/45,          z=(t+31)/45,        H=(x,6; 1,2,2,1,z).    (11)

These are integral since `p≡31 (45)`. Its first matrix F has top row `(1,−12)` and bottom row `(2x,1−24x)`. To check the second matrix compare `D F R⁻¹` with `B⁻¹ A^(−2) B^(−2) A⁻¹ B^(−z)`: both have top row `(45,2(t+18))` and lower-left entry `26`, by `45z=t+31` and `45x=13p+2`; the determinant fixes the last entry. Thus H is physical by §4, with no one-turn input.

By (10), P now has f word `(x,7,a+z,1,2,2,1)` and its reverse on g. This gives winding three. For instance at 3361 the f word is `(971,7,48,1,2,2,1)`. To check no internal O it suffices to check no intermediate f prefix returns to bottom-left entry zero mod p. It can first happen during an A run. In the first one `x<p`; during the second one 45 times the half-entry is `2−11j mod p` after j letters, nonzero since `1≤j≤a+z=(7p+233)/495`. At the end of that run the bottom row in coordinates `(half-left,right)` multiplied by 2025 is `(−143,−495) mod p`. So in the next A run the scaled half-entry is `−143+77j`, nonzero for `j=1,2`. The very last A run has only one letter. A visit with f already finished or not yet started cannot be internal O either: the intervening pure-g O-return would contradict injectivity of the projections.

**Why not one at M?** Suppose a positive path to M gave a one-turn symmetric completion. Let F,G be its normalized words, so `F rev G` on the completed f tape has exactly three runs `A^u B^v A^w`. Neither prefix can be empty, by THREE §8 (or the same matrix comparisons below). If F is a pure A power (including the empty word), then `G=A^w B^v A^j` with `j≥0` and `D F M⁻¹` has top row `(−K,−4)`. Comparing the original g word gives `wv=(K+1)/4=3, w+2=jK`, impossible. If G is pure A, exchange tapes: this changes the off-diagonal 4 of M to −4, leaving both diagonals fixed. Thus `wv=3, w−2=jK` in that orientation, again impossible. Otherwise both prefixes contain B, so

    F=A^u B^j,       G=A^w B^(v−j),         0<j<v.

Multiplying their relative matrices gives `4uw−p=L, w=jL−2, u=(v−j)L+2`. Thus `uw≥L²−4`, whereas `uw=3L−4`, a contradiction. This proves `r_M=3`, since the sign of M forces the symmetric winding odd by THREE §8 (the negative definite form forces negative diagonals on f).

**Further arms at the same prime.** Put `X=(p+3)/4=2t+3`, so `t≡2 (3)`. For **any** divisor `s|X, s≡1 (3)` take

    u=X/s,       v=(s+2)/3,        h=(u+t)/3,         U_s=(u,v;s,h).

These give additional positive paths to R*, of the same cost as U. Indeed `u≡1 (3)`, and `4us−p=3`, `u−3h=−t`, `3v−s=2` give the top-left `−3` and off-diagonals `4,−2t` of the relative matrix (determinant p). The endpoints and last letters are unchanged from U. Since `h>b=1`, truncating the last g run by b gives directed access to `N_A` as before. Use this independently for every occurrence of `J_A` in §5. In particular for `AB` the new f list is `(u,v,−a,−1,1,1,1)` and g list `(s,h−1,3t+3−a)`, so the signed windings are still one and the tape pairs distinct. All borrow exactly the same prescribed f stretch on one retiming; the stars give the opposite loans on the other retiming. The number of positions has not grown.

Impose `p≡3361 (27720)` for the `1 mod 840` subfamily. In addition require `p≡−3` at any fixed number j of distinct primes `>11` equal to 1 mod 3. CRT and Dirichlet give arbitrarily large p; at least `2^j` labels s then work. No uniformity or covering claim is used. Conversely, when the first ordinary window `X=(p+3)/4` misses, **all** its divisors qualify: any prime `2 mod 3` in X would already give an opposite divisor pair `1,ℓ` mod 3, and `p≡1 (3)` excludes 3. This last assertion is at a given prime and independent of the large multiplicity construction.

For a small control beyond the first two windows, take `p=31081`, prime by trial division through 176. It is in the subfamily, with `(p+3)/4=19·409`, `(p+7)/4=2²·29·67`. All prime factors of `p(p+k)/4` are quadratic residues modulo k at `k=3,7` respectively, so `−1` is not a ratio of divisors there (the two-fraction criterion follows by factoring `(ky−px)(kz−px)=(px)²` for `x=(p+k)/4`). The f word of P is `(8979,7,440,1,2,2,1)`. The supply did not require a hit at either window.

**Gap.** Even on these explicit shortest paths, the signed arms approach the same off-center cell R* with equal price. Exchanging any two at that cell conserves winding, and the two centered blocks across M require opposite orders. To extract a solution by these paths one might try to cross an arm **before** its last turn to an independently selected H: genuine different tails, not merely a different `s|X` in the same splice. No such extraction is established.

## 7. A simultaneous shortest-path supply

Suppose `p≡1 (8)` and §5's factorization is given, ordered with `L≥K`. Then `r_M≠1` by the argument of §6. The pure-power cases need only `wv=(K+1)/4` odd and `w+2<K`. Only the mixed case uses the ordering, to ensure `(K+1)/4<L` and hence `uw=L(K+1)/4−4<L²−4`. Swapping unequal a and b gives a different cell; we make no such minimum claim for the opposite ordering. Each of the following inputs now gives **one and the same incoming H for every such M**, attaining `r_M=3` with the four mixed loans.

* A divisor `q≡5 (8)` of `(p+1)/2`. In particular for `p≡9 (16)` use that entire integer. Write `j=(q+3)/8` and take

      x=2(p+1)/q,    z=((p+1)/q+6)/8,     H=(x,j; j,1,1,1,z).

  Indeed `(p+1)/q≡2 (8)`. With F the f word, `D F R⁻¹` has top row `(q,2(t+3j))` and lower-left `4`, since `qx=2p+2`. Compare with `B^(−j) A⁻¹ B⁻¹ A⁻¹ B^(−z)`: its top row is `(q,2(qz−3j+1))`, equal by `qz=t+6j−1`, and its lower-left agrees. At the automatic choice `x=4,z=1`.
* A divisor `q≡7 (12)` of `(p+3)/4`. Put `j=(q+5)/12, s=3j−1, h=4j−1` and take

      x=(p+3)/q,    z=(ht+4s)/q,        H=(x,j,1,1; s,1,z).

  Indeed `8(ht+4s)≡−12h+32s=4q mod q`. The matrix `D F R⁻¹` has top row `(−q,−2(ht+3s))` and lower-left `−2` by `qx=p+3`. This is `B^(−s) A⁻¹ B^(−z)`, by `4s−1=q` and `qz=ht+4s`.

In each comparison the determinant specifies the last entry. Thus H exists by §4. In the first case the f list of P is `(x,j+b,a+z,1,1,1,j)`, in the second `(x,j,1,b+1,a+z,1,s)`. Both have three B runs, proving the claim. The second test has a simple relation to the ordinary windows: if ES fails and these two supplies both fail, then **every prime factor** of `(p+1)/2` must be `1 mod 8` and every prime factor of `(p+3)/4` must be `1 mod 12`. Indeed a `3 mod 4` prime `ℓ=4C−1` in the former gives ★: for `f=(p+1)/ℓ`, `p=4Cf−1−f` and `(1,C,f; Cf,1,C)` satisfies (5). For the latter, ES failure implies `p≡1 (3)` (otherwise the pair `1,p` is opposite mod 3), so `3∤(p+3)/4`. All its prime factors are `1 mod 3` by the window criterion in §6, and the second test excludes `7 mod 12`. These are necessary conditions only in the stated joint failure, not conditions on ES failure alone. In particular crossing this second barrier has not been shown to pay ES.

**Many centers, same arm.** For any `m≥1` take arbitrarily large primes

    p≡9 (16),     p≡1 (105),    p≡−16 (11^(2m−1))

by CRT and Dirichlet. They lie in `1 mod 840`. For `K=11^(2j−1)`, `1≤j≤m`, we have `L=(p+16)/K≡3 (8)` as well, and `L≥K` for p large. Their reduced negative cells are distinct by the relative matrices. All m thus have minimum three with explicit midpoint prefixes from the first H; for each P both opposite-tape two-run targets have winding one and are individually available. This is a fixed finite list before choosing p, not an assertion on all negative cells. It does not show anything about the least odd cost at p. The free ends at R,R* are the same in all cases; changing only the factorization changes the central path, not the equal-cost result of §5.
