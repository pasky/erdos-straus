# TRANSPORT — what an exceptional loan can actually finance

## §0

Result: For a §7 loan of [LOAN](../z122/LOAN.md), the two one-turn completions have exact arithmetic tests. LOAN §7 and THREE §12 already give Type II for opposite exceptional loans on any degree-three return, respectively one backwards edge on a symmetric degree-three return. Here the exceptional class forces an explicit test at an original cut, without deciding which splice pays; conflicts force both C tests at any degree.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5, [SPLICE](../z120/SPLICE.md) §1, [BRIDGE](../z121/BRIDGE.md) (1), [LOAN](../z122/LOAN.md) §§2,7–10, [THREE](../z122/THREE.md) §§3,8,12. The word-level tests in §§1–2 are elementary arithmetic given the one-turn sign formula and equations. No external priority claim.

Scope: At an actual supplied exceptional signed pair with its single reverse A traversal. Not arbitrary signed targets, nor a supply theorem for these pairs or for the divisor in §1. No proof of ES or eventual ES.

Review: cross-model Opus 5.5 [REVIEW_TRANSPORT_OPUS](../../data/z123/xreview/REVIEW_TRANSPORT_OPUS.md), `5ae27be05` on §§0–3 at `34b5bf43e`. ACCEPT-WITH-FIXES (§4 items 1–8 addressed). Line by line; independent exponents and completion replay to p=6000, open-cell and path replay to 1800 at total length ≤400, terminal matrix search to 6000. No upstream re-audit, independent general retiming proof, edge-level replay or search for the supply on actual P.

Triage: BARRIER-SCOPED

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | EISEN (5): the signed target already requires a negative character; the degree-three input does too. No claim for scaled solutions. |
| F2 numerator 8 | The two shears of size two give the factor 4 in (5). No guarantee the ET multiplier is even. No transfer at 241; 131 outside the prime class. |
| F3 composite | The prime degree and private-cusp classification of EISEN §8 underlie the graph; also `(p,E)=1` uses primality here. No such supply asserted at 4545. |
| F4 restricted | The completions use full Type II, not ★ or `II₁`. In particular a symmetric degree-three input need not result in a symmetric degree-one completion. |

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
