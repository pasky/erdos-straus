## §0
Result: The signed-to-positive integral similarity count has an exact linear main term weighted by the lcm of conorm determinants; only Type II at matching gcd squareclass contributes and even the minimum index at p=3361 is 316608. Label: PROVED (relative to signed valuation and colour, elementary lattice theory); EVIDENCE (finite tests)
Scope: Standard 4/p, p prime 1 mod 4; one binary-lattice transfer attempt, NOT an existence result.
Review: none
Triage: NULL
STATUS delta: none

## 1. Change the lattice, not just the basis

Try to pass globally from signed triples to the positive octant by reduction of binary lattices. This uses all signed points, not just the component sharing denominators with the seed (`FORMAL_CLOSURE`), not chords of the cubic (`notes/z81/B2_DUALITY` §2), and does not assume the ambient basis or even lattice stays fixed. The first question is how much lattice surgery one must allow. This is different from the marked forms of `notes/z84/GEOM_LATTICE` §1: the conductor here includes the *actual* denominators.

Take a triple T, g its positive gcd. Let (a,b,c) be T/g if positive and −T/g if two-negative. Use the integral matrix of

    F_T = a(u+v)² + b u² + c v²,    D_T = det F_T = ab+bc+ca.

Permutations are unimodular basis changes. The matrix has content one. In either case it is positive definite: in the signed case both negative denominators exceed the positive one in magnitude, and in both cases `D_T=4|T₁T₂T₃|/(pg²)`. One-negative triples instead give negative determinant; they cannot feed a positive solution by rational similarity. Conversely, given this **based** primitive plane with a,b,c positive, the only possible common factor is `g=pD_T/(4abc)`. Even if reduction makes all three conorms positive, the new common factor must be integral. This is essential.

Use a two-negative input S, and allow *arbitrary finite index* sublattices followed by any rational homothety of the form. To get a positive P we need a nonsingular integer matrix T and

    Tᵀ F_S T = t F_P,     t > 0.                                    (1)

Allowing rational T adds nothing here by clearing denominators. Do not prescribe t, the index, or the reduced basis. Merely producing an isogeny between two orders will not meet the displayed common-factor requirement.

## 2. Index price (PROVED)

Let p≡1 (4). Write χ for its quadratic character. By `SIGNED_REFACTOR.md` §2 exactly r=1 or 2 coordinates carry p, each just once. The p-free parts of those two coordinates of like valuation have product character +1 at S and −1 at P. At both ends the only or smallest positive slot X is p-free (in the positive case `X≤3p/4`; in S `X<p/4`).

Type I has magnitudes `(X,Y,Z)=(ebd,ehd,pebh)` with e=g, signs `(+,σ,σ)`, where σ=+1 at P and −1 at S. Indeed write X,Y as M times coprime b,h. Then `M(4bh(Z/p)−σ bh)=p(h+σ b)(Z/p)` by clearing denominators, so `bh|Z/p` and on setting `Z/p=ebh` we have `e|M`; hence M=ed and e=g. Thus `4ebh≡σ (mod p)`. By colour χ(bh) has opposite signs at S and P, so χ(e) does too.

Type II has magnitudes `(ebd,pebf,pedf)`, e=g, with `4ebdf=pf+σ(b+d)`. Indeed writing the last two after p-removal as M times coprime b,d gives `(4X−p)Mbd=σ X(b+d)`, so `X=ebd` and `(4X−p)M=σ e(b+d)` forces `e|M`. Here χ(bd) is + at S, − at P. In each type the determinant is `4 p^{r−1} e n²`, with `n=bhd` in I and `n=bdf` in II.

Therefore (1) requires equal r and equal squarefree kernel of e. This excludes Type I entirely. In Type II write

    D_S / D_P = U² / V²      ((U,V)=1, U,V>0).

Then necessarily

    t = m U²,   |det T| = m U V,   m a positive integer ≥ q,        (2)

where q is the least nonresidue. Indeed t is integral by matrix content, as is the reverse multiplier `t'=det(T)²/t` from the adjugate. Since `t'/t=V²/U²`, the formula follows. If p does not divide m, then T is invertible mod p, and at each end the reduction of F is a square times `±bd` (rank one; take a to be the p-free conorm). Thus χ(m)=−1; if p divides m the lower bound is automatic. This leaves a genuine twist available, not an isometry claim disguised as a similarity. For example q is unbounded even for hard p by Dirichlet and reciprocity, so no bounded-index operation on these planes works uniformly.

## 3. Exact minimization and pressure test

For a fixed compatible pair write `F_S=[[a,b],[b,c]]`, `F_P=[[A,B],[B,C]]` (local notation). For either orientation `w=±V`, the second column of T is forced by the first column h to be

    l = (UB I + w J F_S) h / (UA),      J(x,y)=(−y,x).

Indeed its pairing with h and the oriented area are prescribed relative to `F_S[h]` by (1),(2). Conversely this identity gives the pairing and area with `t=F_S[h]/A`; the determinant then forces the remaining length. So find the shortest nonzero h for F_S in the simultaneous congruence kernel making l integral. Each row `(r,s)` acting on the current basis gives coefficients i,j; if `d=gcd(i,j)>0` and `ix+jy=d`, change basis by columns `(x,y)·UA/gcd(UA,d)` and `(−j/d,i/d)`. This is exact by Bézout. Ordinary binary Gauss reduction finds the minimum: when `2|⟨u,v⟩|≤F_S[u]≤F_S[v]` every integral nonzero combination has norm at least `F_S[u]` by `x²−|xy|+y²≥1`. Otherwise subtract the nearest multiple and swap when shorter, decreasing the minimum until reduced.

**EVIDENCE (one engine).** At p=3361 there are 15 positives, 488 one-negative and 420 two-negative. Only `(r,kernel(e))=(2,5)` matches; the only compatible positive is `(850,84025,571370)`. The separate minima of UV and m are 210 and 39; the minimum index is **316608**, at `S=(−2688800,−16805,800)`, `U=16,V=17,m=1164`, columns `(0,97),(3264,−3264)` in displayed triple orders. Even the freedom to choose any input and any homothety doesn't give a cheap sign change here. The minimum uses a *known output*; it cannot be cited as supply.

Replay: `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z96_signs.py)`. Enumerate by least positive x≤3p/k and `(a y−b)(a z−b)=b²`, `a=kx−p,b=px`, either sign and smaller absolute factor first. No cap on y,z. Both numerator controls agree with `notes/z80/EXTREME` §8. The comparison at 131 is for counts only (p not 1 mod 4).

## 4. Remove all height escape and account for multiplicity (PROVED)

There is a way to ask for a large count here without contradicting the ES scale. For a fixed two-negative S, take **all** nonsingular integer matrices T with `|det T|≤L`. Divide `Tᵀ F_S T` by its matrix content, read off a,b,c as in §1, and retain iff

    a,b,c>0,     4abc | p(ab+bc+ca).

Call the count W_S(L). This definition does not need any supplied target. For fixed p,S,

    W_S(L) = 2π L Σ_P 1/√lcm(D_S,D_P) + O_{p,S}(√L),               (3)

where P runs over **ordered** positives matching r and the squarefree kernel of e. Also W_S is nonzero somewhere iff nonzero already by

    L = (2/√3) max_P √lcm(D_S,D_P),

with empty maximum zero. One can use the coarse target-independent bound `(4/√3)√(D_S p⁵)` instead: only Type II contributes, and there `X=ebd<p`, `f≤b+d≤bd+1≤p`, so `D_P=4pe(bdf)²≤4p⁵`. Thus a putative existence proof does not have to rely on index escaping to infinity. Conversely the many matrices counted do **not** give many distinct positives.

**Proof.** Each retained matrix has a unique ordered primitive conorm triple and hence a unique P. Fix such a compatible pair, set `H=gcd(D_S,D_P)`, so `D_S=H U², D_P=H V²`. In the congruence kernel of §3 let `M=UB I+w J F_S, K=UA`. Then `det M=U²AC`. Its kernel modulo K has index exactly K in ℤ² (meaning the preimage in ℤ²). Indeed, by Smith normal form the index is K² divided by the gcd of `K²`, `K·(each entry of M)`, `det M`. Removing K leaves the gcd of K, the entries of M, and UC. A prime dividing that gcd and U would divide all entries of `F_S`, since w is a unit there. A prime not dividing U forces A,C both zero mod that prime and B a unit. The trace forces that prime to be 2, incompatible with `4|D_P` since `D_P=AC−B²`.

Hence `m=F_S[h]/(U²A)` on the rank-two kernel has determinant exactly H: the basis change multiplies the determinant by K². Every nonzero h there gives an integral similarity by §3; m is integral by §2. By reduction the minimum satisfies `3m²≤4H` (the determinant in a reduced basis is at least three quarters the square of the first length squared). Nonzero vectors with `m≤L/(UV)` number `π L/(UV√H)+O_{S,P}(√L)` per orientation by the area estimate for a fixed ellipse, e.g. covering the boundary by unit squares. This proves both assertions since `UV√H=√lcm(D_S,D_P)`; the positive set at fixed p is finite by §3's enumeration. The replay now also checks the kernel index and minimum bound separately in both orientations.

**A supply of S, not P.** For every divisor e of `j=(p−1)/4`, use `b=1,d=j/e,f=d+1` in the two-negative Type II formula. Thus summing (3) over this explicit family would at least include any Type II P with gcd squarefree kernel dividing j. The unrestricted W-count over all S may cover more; no assertion that this restriction is universal. In fact at p=13, to test just Type II use `X=ebd`, `p/4<X`, `4X−p≤b+d≤X+1`, giving `X=4`. The only split `1/Y+1/Z=3/4` is `(2,4)` up to order, so its gcd label 2 does not divide j=3. This also warns against assuming e=1 from the existence of the e=1 donor.

## 5. Screens and gap

| Test | Result |
|---|---|
| F1 odd squares | Primality and the p-character distinction in §2; no typed witness inferred at squares. |
| F2 numerator | Counts by 0/1/2 negatives: 8/131 `0/11/11`, 8/241 `0/60/56`; 4/131 `32/48/16`, 4/241 `8/117/98`. Reduction alone is numerator-blind. Changing 4 to 8 halves the permitted common factor; it must still be a positive integer. No assertion on C-even hits. |
| F3 composites | The valuation argument is for primes. Nothing on 4545 or the 285 restricted zeros. |
| F4 hard lines | The test uses both types, not (★) or 𝔊*. Actual transfers at 409,577,5569,9601, but not a proof of supply on any zero list. |

B1–6: p fixed throughout, no bounded menu, no pooling large primes, average, detector estimate, class inference from parity or finite-level test (`notes/z75/DISPROOF_OBSTRUCT`, `notes/z77/DISPROOF_KUMMER`). A single P can accept arbitrarily many matrices. In particular a lattice-point count of matrices is not a count of P's. The exact tie is the integer quotient in §1, equivalently at a positive Type II endpoint `4efb−1 | p+4eb²` with the divisor in `−1 mod 4eb`. Even the exact multiplicity in (3) leaves its leading coefficient unknown without first selecting outputs. The potential next attack is on W directly, by fixing the difference w of its columns and slicing along the line of fixed pairing with w. For instance when a is the p-free conorm and p divides both others, b,c are proportional to the two complementary projections onto w. This has to produce an actual integral quotient, not just approximate the continuous angular sector.
