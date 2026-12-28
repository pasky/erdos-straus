# VERIFY — Nontrivial half loans and ties at a Fricke minimum

## §0

Result: On any shortest path to a prescribed negative Fricke cell, **every** one-half loan supplies full Type II directly by splicing; one leaving any negative letter after free reduction exists **iff** there is a second shortest word pair *and* full Type II holds. R2: a signed one-edge construction on a shortest path at a cell M constructed by (5)–(6) with `r_M=3`, on an infinite progression in `1 mod 840` inside one explicit Type II family.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5, [SPLICE](../z120/SPLICE.md) §1, [LOAN](../z122/LOAN.md) §§2,3 and [THREE](../z122/THREE.md) §§8,12. §3 PROVED by substitution rel. also [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12 for shortestness, independently replayed below. §4 shortest-path table and length minima CERTIFIED (two engines for the eight listed primes ≤3361, author engine only at 5569). R2 §§5–6 PROVED relative to the geometry above and Dirichlet; §7 at 7681 PROVED by substitution rel. also GEOM_LATTICE §7.2; §7 local screen CERTIFIED (one author engine, Opus replay and hand check of enumeration bounds, no second engine).

Scope: Genuine prime `p≡1 (4)`, undeleted directed graph, fixed negative cell, shortest **winding**, one contiguous reversal inside one half. No proof of general Type II supply or of ES. In particular supplying ties is not a construction of the signed target. The R2 progression does **not** assert `r_sym=3` or avoidance of simpler ET families. The §7 exclusions concern (5),(7) only.

Review: cross-model [Opus at `735e21a4a`](../../data/z123/xreview/REVIEW_VERIFY_OPUS.md), report `cd6266979`, ACCEPT-WITH-FIXES (F1–6 addressed). §§1–4 line by line, full author replay, independent table enumeration except 5569, independent checks of (4) and of actual §3 interleavings. Upstream geometry and graph completeness taken as inputs; no all-loans brute force. [Supplement on `20a4866e6`](../../data/z123/xreview/REVIEW_VERIFY_OPUS.md), report `78b318339`, ACCEPT-WITH-FIXES (also F7 addressed). Length control by hand, author replay throughout, independent direct-reduction minima except 5569. [Opus R2 on `2ec87503a` and `3c5eea8f6`](../../data/z123/xreview/REVIEW_VERIFY_OPUSC.md), report `19db13991`, ACCEPT-WITH-FIXES (F1–7 addressed). Reviewed `b87bb365c..3c5eea8f6` only: symbolic §5 identities, terminal and arrival proofs, §6 progression and examples, §7 matrix walk, author-engine replays and screen bounds. §§1–4 interfaces only; upstream inputs including LOAN §3 and the two §7 screen primes’ `II₁` misses not re-audited; no second R2 enumeration engine.

Triage: BARRIER-SCOPED

STATUS delta: none

| Screen | Application |
|---|---|
| F1 odd squares | Odd winding on a paired-positive return uses a nonsquare (EISEN (5); square exclusion also [WINDSEMI](../z116/WINDSEMI.md) §6). |
| F2 numerator 8 | Width two on each tape gives 4. No guarantee that the ET multiplier is even: §3 gives 5. No numerator-8 conclusion at 241; 131 outside the prime class. |
| F3 composites | Prime dual geometry and prime decoder argument below. No transport to 4545. |
| F4 restricted | §3 at 3361 needs full Type II, not `II₁`; §4 includes 409,577,5569 where ★ fails. R2 splices full II; no `II₁` on that cell, no assertion about `II₁` elsewhere. |

## 1. Statement and necessity

Use normalized positive tapes F,G of SPLICE, both starting and ending A on a nonempty O-return. In **original** g coordinates use the relative matrix `Y⁻¹ D X` where `D=diag(p,1)`, X is the f prefix and Y replaces A,B on the normalized g prefix by `B⁻¹,A⁻¹`. Here `A=[1,0;2,1], B=[1,−2;0,1]`. Star reverses the traversal and applies Fricke, so reverses both words and exchanges tapes, and transposes the relative matrix. Let

    M=[−U,z;z,−K],      UK−z²=p,    U,K≡3 mod 4,    |z|<min(U,K),   z even

be a negative fixed cell (THREE (16)); denote it briefly by `(U,z,K)`. Among directed paths `J: O→M` minimize `ν(J J*)`, always positive odd by THREE §8. Write `r=r_M` for this minimum, not the global minimum `r_sym` over negative cells or the minimum odd winding over all directed O-returns, which may be smaller still. Call these shortest. A tie means **distinct pairs of words** at this minimum, not distinct interleavings. For any two paths J,H to M the difference of the costs of `H J*` and `J J*` is

    Δ(H,J) = (ν(H H*)−ν(J J*))/2,                                    (1)

since `ν(H J*)=ν(J H*)` by star and winding is additive on closed walks (use an edge cochain). Replacing J by H before **any** common completion to O has this same difference. A shortest J never revisits O, by deleting the positive-cost O-return.

Consider the one-half test of THREE §12: `J=I B₀ L`, `T=V B₀⁻¹ W`, with the reversal of a nonempty stretch of a retiming of J, all other paths directed, T based at O, `ν(T)=1`, net O departures at least one. Allow a second-half reversal by star (net arrivals then equal net departures). We call T **surviving** if, after ordinary free reduction separately on both tapes of the based T, a negative letter remains on at least one. No cyclic reduction is requested.

**Theorem.** For a specified shortest J, every loan, surviving or not, supplies a Type II return by direct splicing (or cutting off a prefix in the empty case). This part is THREE §12 with minimality at M: there is no further descent on this half after imposing shortestness. The extra content here is the tie criterion, sufficiency and exact gap rule (4). A surviving loan exists iff there is at least one other shortest pair to its M and Type II holds at p. In the sufficient direction, *any* other shortest pair and *any* Type II tuple suffice, after choosing the orientation of that tuple. This applies in particular when `r>1`; when `r=1`, Type II already holds. There are genuine failure cells even at primes with Type II (§4).

**Necessity.** Let `H=V L`, `C=I W`. Cancelling the borrowed piece gives

    1=ν(C)+Δ(H,J),                                                  (2)

where the empty return has cost zero. Indeed use `V L J*` versus `I B₀ L J*`. When C is nonempty it is Type II by EISEN §6 and H is shortest. The signed pair is `H J⁻¹ C` in the two free groups. Survival forces H distinct from J. In the other case `I=W=∅`. The forward B₀ begins at O. Thus V must depart O at least twice, since T has net departures at least one. Take the first nonempty O-return C on V and write `V=C V′`; `V′` reaches the end of B₀. Now `H′=V′ L` is also an O→M path, with `ν(C)+Δ(H′,J)=1`. Thus C costs one and H′ is shortest. Here the original pair is **`C H′ J⁻¹`**, so again survival requires distinct words. No rebasing is needed: the prefix C stays at the start of T. ∎

## 2. Sufficiency and exact borrowing

Fix distinct shortest word pairs J,H ending at M. Strip their longest common suffix on **each** tape, writing `J=J₀ L`, `H=H₀ L`. For the next calculation this need only be an algebraic cut. The two prefixes have equal relative matrices since the full matrices and suffixes agree.

**Claim.** J₀ contains B on some tape. Otherwise write J₀ as `A^i,A^j` (allow zero lengths). H₀ can have at most one switch on each tape. Indeed compare the full returns after appending `L J*` to both prefixes. They have equal total switches by (1) and EISEN (6). A prefix `A^i` with `i>0` costs at most one switch, including the seam to the common remainder. If the replacement ends in A it can save nothing at that seam; if it ends in B it already costs at least one switch. An empty replacement could save a switch only if the common remainder began B, impossible on a full O-return. With `i=0` the remainder begins A. Thus neither tape can save and both replacements have at most one switch. Consequently H₀ has form `A^u B^v,A^s B^l`. Compare relative matrices with `D=diag(p,1)`:

    Q=p−4ij=p−4us,    i=u+lQ,    j=s+vQ.                              (3)

Indeed the H₀ matrix is `A^l B^s D A^u B^v`. If `ij>0`, the products `ij=us` and `Q≠0` force `l=v=0` by monotonicity. If `ij=0`, Q is positive; `i=0` forces `u=l=0` and thus `v=0` since a tape cannot start B. For `j=0` similarly. In all cases the pairs coincide, proving the claim.

For Type II write `p=4D₀ab−e`, `e=(a+b)/d`. Then `a≠b`: else odd `e≡3 (4)` divides a, hence divides p, impossible since `4D₀a²=p+e=2e` if `e=p`. For any coprime split `D₀=mk` the two tapes of the return C have run lists `(kb,dm,ka),(ma,dk,mb)`. Its two orientations (swap a,b) therefore give distinct first A lengths on each tape. On a tape with B in J₀ choose the orientation differing in that first A length. The negative B in `H J⁻¹ C=H₀ J₀⁻¹ C` at the first B of J₀ on that tape cannot cancel: its matching prefix with C stops before it, and there is no further matching suffix with H₀.

To realize this signed target, take I to be the very first A on f, V the whole of H, `B₀` the rest of J, W the rest of C after that A. Both J and C admit the very same first step: the f-A exit from O exists (D maps the endpoints to `0,p`, so its open image enters the other quadrangle). Use that cell and generic geodesic segments to the ending lifts; positive reduced words fix the remaining itineraries. J and H both use each tape since `J J*` and `H H*` cannot have a zero-length half prefix by THREE §8. The loan is nonempty and reverses no O departure, H supplies one, and (2) gives winding one. ∎

**Exact gaps for `C=I W` nonempty.** Conversely for arbitrary distinct shortest J,H and a Type II C, on each tape t put

    x_t=LCP(J_t,C_t),         y_t=|J_t|−LCS(J_t,H_t),                 (4)

in letters. In the signed pair `H J⁻¹ C` the negative letters are exactly the reversals of `(x_t,y_t]` if `y_t>x_t`, none otherwise. Their total number is a lower bound for the actual length borrowed. When positive, this length is attainable. Indeed the prefix and suffix medians of LOAN §2 are actual cells at x and y (use a common terminal lift of M for J,H). If incomparable, take the rectangle there; in all cases `min(x,y)` precedes y on a retiming of J. Take the prefix of H to y, reverse to `min(x,y)`, and append the suffix of C there. This uses precisely the two indicated intervals in a single stretch, with cost (2). The cut `min(x,y)` is not the start because both x coordinates are positive and y is nonzero. The prefix of H is nonempty since y is a noninitial cell on J, and none of J after the start departs O. Thus it meets the net-exit test. Formula (4) is a control using Type II, **not** an independent way to force Type II.

## 3. Building the signed target before the Type II splice at 3361

Here is a direct input independent of a Type II search. The order of construction is the point: `I W` then pays automatically by §1, not by a mechanism outside Type II. In LOAN (4) take `v=−1`, `S=2,n=3,j=2,h=4,Z=5`; then

    R=4nS−1=23,      q=4hZ−1=79,     p=j Rq−RZ−qS=3361.
    t=4njh−n−h=89,   u=t Z−nj=439,  w=t S−hj=170.

So the signed tapes are `(439,−1,170),(2,3,2,4,5)`. All run lists start in A unless indicated. Build

    V: O→y   (439), (2,3,2)          y=[−39,88;−28,−23]
    e: x→y   f B only                 x=[−39,10;−28,−79]
    W: x→O   (170), B⁴ A⁵.

Direct matrix multiplication gives these endpoints. The f-B side at x has images `39/28,−49/51` of `∞,−1`, hence enters the open g quadrangle across its imaginary diagonal. This is a genuine edge. The positive arms with these endpoints are realized by generic geodesic segments as in §2. `V e⁻¹ W` has winding one by the signed formula of LOAN §3 and net exits at least one. It is not a positive word and the negative B survives.

The edge occurs on `J=I e L` to `(79,6,43)`, with

    I: O→x   (25,1), (34,1)         L: y→M   B²⁴, A B A⁸.

Again multiply, using the same open cells. The pairs J and `V L` have lists `(25,26),(34,1,1,1,8)` and `(439,24),(2,3,3,1,8)`, both of symmetric winding 3. They are shortest since `II₁` fails at 3361 ([GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12; the §4 engine also confirms the costs, and the [Opus review](../../data/z123/xreview/REVIEW_VERIFY_OPUS.md) gives a second engine). Splicing I W yields `(25,1,170),(34,5,5)`, so `4/3361=1/850+1/(3361·25)+1/(3361·170)`. This is not `II₁`. The small parameters here are a demonstration, not a way to force this input at general p.

## 4. Full-graph checks (table CERTIFIED as in §0)

```
ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z123_verify.py 13 37 97 181 193 409 577 3361 5569
```

The script starts at D. At a matrix N the four directed successors are `N A,N B,B N,A N`, keeping a move only if its open side enters the other open quadrangle. Equivalently the two transformed endpoints lie in **no common closed arc** between consecutive vertices `−1,0,1,∞`: each arc defines an excluded half-plane, the four open removed half-planes are disjoint, and the complete geodesic cannot pass between them via an ideal vertex. The original g exits are `[∞,1],[0,−1]`; transport them by `N⁻¹`. Use exact projective integers. By EISEN §8 and MINWIND §5 the resulting enumeration is complete and matrix equality identifies the cells. The engine checks transpose/star on every edge.

Track both last letters (initial A by convention) and charge each switch one via 0–1 shortest paths. For a path ending at a negative cell with s switches, symmetric winding is `(s+[last letters differ])/2` by doubling the path. Both tapes are nonempty there. Trace back all minimizing states and all tight predecessor paths with identical word pairs deduplicated at each state (hash-cons each word by prefix and next letter). The tight predecessor subgraph is acyclic: any cycle would have no switches, contradicting positive cost on all directed circuits ([MINWIND](../z115/MINWIND.md) §6, EISEN §10). The table records the number of cells by minimum r and the number N of distinct shortest pairs. Counts include both signs of z.

| p | total cells | `(r,N): negative cells` |
|---|---:|---|
| 13 | 142 | (3,5):2 |
| 37 | 670 | (3,1):2 |
| 97 | 2550 | (3,13):4 |
| 181 | 5870 | (3,7):4, (3,17):2, (3,19):2, (9,27):2 |
| 193 | 6390 | (3,6):4 |
| 409 | 16942 | (1,1):4, (1,2):2, (3,3):4, (3,4):4, (3,40):2 |
| 577 | 26246 | (1,1):4, (3,2):4 |
| 3361 | 233702 | (3,1):4, (3,12):6, (3,13):2, (3,31):4, (3,33):2, (3,34):2, (5,2):4 |
| 5569 | 430678 | (1,1):6, (3,3):2, (3,4):2, (3,5):6, (3,8):2, (3,34):2, (3,35):2, (3,52):2, (3,68):2, (3,74):2, (5,124):2, (5,131):2 |

At 37 both M are `(19,±18,19)`; the positive-z path has lists `(3,1,1,1),(4,1,1)`. Type II holds (`37=4·2·1·5−(1+5)/2`). At 3361 the four unique cells are `(103,±48,55),(55,±48,103)`. Thus even among hard primes **not every prescribed M** supports the test. The winding-five cells are `(163,±148,155),(155,±148,163)`; at `(163,148,155)` the two shortest pairs are

    J: F=(29,10,30,3,1,1), G=(29,297,6,1,1)
    H: F=(4,2,1,3,2,1),    G=(218,6,1,1,1).

**Length control (minima CERTIFIED as in §0).** To minimize the actual number of reversed letters of a surviving loan at M, it suffices to take the least **positive** sum of the two gap lengths in (4), over all distinct shortest J,H and all Type II pairs C. The exceptional `I=W=∅` of §1 cannot improve this. In that case the B₀ prefix of J has length at least `y_f+y_g` for J,H′: the remaining suffix L is common. By §2 some orientation of the extracted C gives a positive sum for J,H′ strictly less than that, since each common prefix has at least one A. This comparison concerns actual length, not how much survives when changing basepoint.

As a separate **control** after §3, `ii_control` enumerates `u=kb`, m and a using `3uma≤p+1` and `p<4uma≤p+u+a`, both from `e=(a+b)/d≤a+b≤ab+1`; it takes all `k|u` prime to m and tests exact positive d. These are all oriented Type II pairs by EISEN §6. The symmetric ones check the `r=1` counts independently of the shortest-path computation, not the higher costs. `min_loan` computes the above minimum from (4). With positive z (tape exchange sends `(U,z,K)` to `(U,−z,K)` without changing U,K, by the SPLICE exchange matrix; counts and minima agree):

* At 3361 the two `r=5` minima are **15** at `(163,148,155)` and **22** at `(155,148,163)`. At the first cell, use J,H in the order displayed above and `(29,10,841),(29,290,1)` for C, giving `x=(69,319), y=(72,331)`. Among `r=3` cells, `(67,18,55)` requires 4; all others with ties admit 1. The unique ones admit none.
* At 5569 the two `r=5` cells both admit 1, but `(127,20,47)` at `r=3` requires 21. At 577 the two `r=3` cells require 2 and 3. At 409 the `r=3` lengths range from 1 to 3. In particular there is no one-edge conclusion at all tied cells, nor monotonicity in `r_M`.

**Remaining problem.** A surviving half loan on a shortest path would pay even if based at an M with large symmetric cost. But the equivalence already predicts many such loans at soluble primes with ties: it is essential to build T independently, as in §3, rather than count these as separate evidence for a mechanism supplying Type II.

## 5. R2: forcing a shortest tie and a one-edge loan from a signed input

Here the choice of cell is part of the construction. First make an **actual signed edge** at a given prime, without needing any other directed word. Then a terminal divisibility makes the path through the head of that edge a shortest half. A separate arrival test forces the tie through the edge and hence full Type II. All matrices are in the original g chart. The uppercase D below is a *positive integer*, not the diagonal matrix of §1.

Take positive `S,n,j,h,Z` with

    R=4nS−1,     P=jR−S,     E=P−Z>0,     D=hZ−nS>0,
    p=R E+4P D = (4hZ−1)P−RZ.                                     (5)

In particular `R≥3S`, `2P>R`. Define `u=nE+(4nj−1)D`, `w=hE+D`. As in §3 take

    V: O→y   A^u, A^S B^n A^j          y=[−E,2P;−2D,−R]
    e: x→y   f B only                   x=[−E,2Z;−2D,−R−4D]
    W: x→O   A^w, B^h A^Z.

These follow by multiplying matrices; for instance `p n−R u=−D`, `R+4D=4hZ−1`. The f-B side at x has images `E/(2D)` and `−(E+2Z)/(R+2D)` of its endpoints, so crosses the imaginary diagonal of g. Thus both x and y are open cells and this is a genuine edge. As in §3, realize the arms by geodesics. The signed target `V e⁻¹ W` has winding one, positive net departures and a surviving negative B. This is the `v=−1` case of LOAN (4); its direct §3 switch after reversing the lists would require `D|gcd(D,n)² S`, which we do **not** assume.

**Terminal test.** In addition take positive `v,g,b` with

    Q=4bg−1,   N=4vP−R,   K=Q N−4bP,   z=−2(g N−P),
    i=((vQ−b)E+Q D+g N−P)/K  integral,       p+z²>K².                (6)

Then with **no arrival test yet**, the positive continuation

    L: y→M   A^i, B^v A^g B^b

makes `V L` shortest to the negative cell `M=((p+z²)/K,z,K)`, with `r_M=3`.

Indeed `N>2P`, whence `K=2b|z|−N>|z|` since `|z|>N`; also i is positive. Multiplication `A^b B^g A^v y A^i` gives entries `M₁₂=z, M₂₂=−K` and

    M₂₁=2((vQ−b)E+Q D−iK)=z.

Determinant gives `−M₁₁=U=(p+z²)/K>K`. This is an open negative cell by THREE §8, so the positive L is realizable. `V L` has pure F and three B-runs on G, giving winding three on doubling. Here is why the extra twist in L **excludes** a shorter half to this same M, no matter what other Type II solutions p has.

For `U>K`, `z<0`, a winding-one half requires `2|z|` to divide `K+1`. In fact if both tapes end B they must be `A^a B^l, A^c B^s`, all powers positive, since the total B-run count on the doubled f tape is one. Then `U=4ac−p`, `a=sU+z/2, c=lU−z/2`; consequently `K=4lsU+2(l−s)z−1>U`. Otherwise exactly one tape has a B-run. For `A^a B^l A^t,A^c`, `t≥0`, the bottom row gives `K=4al−1, z=2a−2tK`. At `t>0` this violates `|z|<K`, and at zero gives the wrong sign. Tape exchange gives `z=−2a` for the other order, proving divisibility. But in (6), `K+1=2b|z|−(N−1)` with `0<N−1<2|z|`. This proves the terminal test.

**Arrival test.** Suppose some positive a gives integral

    s=(a+D)/E,       l=(s+h)Z/a,        c=lE−Z.                      (7)

Then `ac=wZ`, so c is positive. There is a second arrival

    I: O→x   A^a B^l, A^c B^s.

Indeed `p=4wZ−E`, so the relative matrix of I has first row `−E,2(lE−c)` and lower left `2(a−sE)`, determining x. This is another genuine positive arm. Now `I e L` is also shortest: its tapes are `A^a B^(l+1) A^i, A^c B^(s+v) A^g B^b`, doubling to winding three. Thus (5)–(7) provide a surviving one-edge loan on a shortest path to M. The splice `I W` pays Type II. A simple sufficient choice is `a|Z` with `a≡−D mod E`, but (7) permits more.

**Exact scope of the second test.** In fact under (5)–(6), e occurs anywhere on a shortest O→M path iff (7) holds. Let `J′=I e L′` be shortest, with arbitrary `L′`, and put `H′=V L′`. Equation (2) gives `1=ν(I W)+Δ(H′,J′)`, with `Δ(H′,J′)≥0` by minimality and `ν(I W)≥1` since `x≠O`. Hence `ν(I W)=1` and the prefix difference vanishes. Replacing `L′` by the L of (6) preserves this difference by (1), so `I e L` doubles to winding three just like `V L`. As `W_g=B^h A^Z`, the three runs of `(I W)_g` force `I_g=A^c B^s`, `c>0, s≥0`. Thus the g tape of `I e L` already has two B-runs. Its f tape ends A, so it has just one B-run. Since e reads B this forces `I_f=A^a B^l`, `a>0,l≥0`. The first row and lower left of x force `c=lE−Z`, `sE=a+D`, `ac=wZ`, hence (7). No tie avoiding the specified edge has been excluded.

Even without (6) the two positive arms I,W under (5),(7) give the payment. In particular (7) includes a genuine tied divisor test on `wZ`; (6) does not magically imply it. The gain is a direct way to make both the signed input **and its availability at a shortest Fricke cell** under the displayed arithmetic conditions. The terminal test alone is not an ES test.

## 6. The infinite lift and remaining supply question

Retain `S,n,j,Z=2,3,2,5` of §3 but vary `h=4+195t`, so

    R=23, P=44, E=39, D=14+975t, p=3361+171600t.

For (7) take `a=25`, `s=1+25t`, `l=1+44t`, `c=34+1716t`. Take `v=g=b=1` in (6): `K=283, z=−218`, `i=(229+2925t)/283`. Then

    t=364+1981m,   i=3763+20475m,
    p=62465761+339939600m,     m≥0.

This is a reduced prime progression in `1 mod 840` (gcd one), so supplies infinitely many primes by Dirichlet. `p+z²>K²`, and `D>gcd(D,n)² S` throughout. Thus there are arbitrarily large hard-class primes where the signed target is available on an actual **fixed-cell shortest** half, not paid by LOAN §3's direct switch. This does not say `r_sym` is three; in particular this is a congruence family, not a way around B1. Every member already satisfies the classical Type II identity `p=4·5·5·c−39`, with `c=(p+39)/100`, `d=l=(c+5)/39` and multiplier 5. In EISEN (7), the middle powers are `l,5l`, and the exterior exponents on f are `25,5c`, those on g `c,5`. The result here is the placement of the signed edge on a shortest half, not ES for a new family.

A small separate instance of both tests is `p=181`: choose `(S,n,j,h,Z)=(2,1,1,5,2)`, `v=g=b=1`, `a=1`. This gives `K=19,z=−16,i=2`, `M=(23,−16,19)` and `(l,c,s)=(16,46,3)`. At 3361 itself use §3, **not** this AP lift: its L has a different form.

The choice of (5) was motivated by §3; verifying (5), (6), then (7) in this order takes no precomputed Type II list. Conversely, searching (7) blindly would just plant a Type II tuple. An open supply test is whether at hard primes missing `II₁` one can force a shortest half at a minimum negative cell `r_M=r_sym` with a surviving **single-edge** loan, allowing **all** shapes and not insisting on (5)–(7). At 3361 §3 gives exactly this; 37 shows a soluble prime can have only tie-free negative cells, and 577 shows why even a supply of ties at degree three cannot justify the one-edge restriction. No mechanism forcing such a loan, or a switch to Type I at its absence, has been proved here.

## 7. Two screens for this question

At **7681**, take a different signed shape `(1,13,8,−1,137),(1958,30,14)`. The paths are

    V: O→y   (1,13,8), (1958,27)        y=[9,10;−328,489]
    e: x→y   f B only                   x=[9,28;−328,−167]
    W: x→O   (137), B³ A¹⁴
    I: O→x   (3,14,1), (644)            L: y→M   B⁷ A, B²² A³.

Multiply to obtain these endpoints and `M=(355,22,23)`. The f-B side has images `−9/328,19/161` at x, giving the crossing and hence all arms as in §3. Both `I e L` and `V L` have three B-runs in total, their tapes ending A, so their doubles have winding three. This is `r_M=r_sym` by the `II₁` miss at 7681. Here `I W` has lists `(3,14,138),(644,3,14)`, hence winding one. By the cancellation identity behind (2), `ν(V e⁻¹ W)=ν(I W)+Δ(V L,I e L)=1+0`. The inverse B survives on f.

The **narrower** (5),(7) already fail together at two hard `II₁` misses, even omitting (6). In `scripts/z123_verify.py --screen 225289 231961` there are respectively 29 and 34 frames (5), none passing (7). Indeed `q=4hZ−1=R+4D>R` gives `p=jRq−RZ−qS≥Rq/3` and `D≡−np mod R`. Enumerate `R≤√(3p)`, `nS=(R+1)/4`, such D through `Rq≤3p`, and `Z|(q+1)/4`; this determines j. For (7) only `a|(hE+D)Z` need be checked. This does not exclude other placements of the signed step or other signed shapes.
