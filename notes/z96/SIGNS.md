## §0
Result: Only Type II contributes to integral conorm similarity (exact multiplicity, minimum index 316608 at 3361), whereas only Type I can supply either positive type preserving the ratio of the two negative slots. Label: PROVED (relative to signed valuation and colour, elementary lattice theory); CERTIFIED (§3 at 3361 and §7 one-sided tests and §§7–8 exchange examples, two engines); EVIDENCE (other new finite tests)
Scope: Standard 4/p, p prime 1 mod 4; binary-lattice and ratio transfers, NOT a general existence result. Lane incomplete; only reviewed work through R1b included.
Review: cross-model (Opus `data/z96/xreview/REVIEW_SIGNS_OPUS.md`, through §5 at `1917d4412`; §§6–8 at `4b1af484c`, `data/z96/xreview/REVIEW_SIGNS_R1B_OPUS.md`)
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

where q is the least nonresidue. Indeed t is integral by matrix content, as is the reverse multiplier `t'=det(T)²/t` from the adjugate. Since `t'/t=V²/U²`, the formula follows. Here p divides neither U nor V since e,b,d,f are p-free by the valuation lemma. If p does not divide m, then T is invertible mod p, and at each end the reduction of F is a square times `±bd` (rank one; take a to be the p-free conorm). Thus χ(m)=−1; if p divides m the lower bound is automatic. This leaves a genuine twist available, not an isometry claim disguised as a similarity. For example q is unbounded even for hard p by Dirichlet and reciprocity, so no bounded-index operation on these planes works uniformly.

## 3. Exact minimization and pressure test

For a fixed compatible pair write `F_S=[[a,b],[b,c]]`, `F_P=[[A,B],[B,C]]` (local notation). For either orientation `w=±V`, the second column of T is forced by the first column h to be

    l = (UB I + w J F_S) h / (UA),      J(x,y)=(−y,x).

Indeed its pairing with h and the oriented area are prescribed relative to `F_S[h]` by (1),(2). Conversely this identity gives the pairing and area with `t=F_S[h]/A`; the determinant then forces the remaining length. So find the shortest nonzero h for F_S in the simultaneous congruence kernel making l integral. Each row `(r,s)` acting on the current basis gives coefficients i,j; if `d=gcd(i,j)>0` and `ix+jy=d`, change basis by columns `(x,y)·UA/gcd(UA,d)` and `(−j/d,i/d)`. This is exact by Bézout. Ordinary binary Gauss reduction finds the minimum: when `2|⟨u,v⟩|≤F_S[u]≤F_S[v]` every integral nonzero combination has norm at least `F_S[u]` by `x²−|xy|+y²≥1`. Otherwise subtract the nearest multiple and swap when shorter, decreasing the minimum until reduced.

**CERTIFIED at 3361 (script below plus Opus independent signed enumeration and brute-force minimum check by Cramer's rule; no extrapolation of the second minimum check to higher primes).** At p=3361 there are 15 positives, 488 one-negative and 420 two-negative. Only `(r,kernel(e))=(2,5)` matches; the only compatible positive is `(850,84025,571370)`. The separate minima of UV and m are 210 and 39; the minimum index is **316608**, at `S=(−2688800,−16805,800)`, `U=16,V=17,m=1164`, columns `(0,97),(3264,−3264)` in displayed triple orders. Even the freedom to choose any input and any homothety doesn't give a cheap sign change here. The minimum uses a *known output*; it cannot be cited as supply.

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
| F4 hard lines | The test uses both types, not (★) or 𝔊*. Transfers at all nine tested inputs 73,193,409,577,1009,2521,3361,5569,9601; among them 409,577,5569,9601 are (★) zeros. Not a proof of supply on any zero list. |

B1–6: p fixed throughout, no bounded menu, no pooling large primes, average, detector estimate, class inference from parity or finite-level test (`notes/z75/DISPROOF_OBSTRUCT`, `notes/z77/DISPROOF_KUMMER`). A single P can accept arbitrarily many matrices. In particular a lattice-point count of matrices is not a count of P's. The exact tie is the integer quotient in §1, equivalently at a positive Type II endpoint `4efb−1 | p+4eb²` with the divisor in `−1 mod 4eb`. Even the exact multiplicity in (3) leaves its leading coefficient unknown without first selecting outputs. §6 tests the open projections directly.

## 6. W without P: angular variable (PROVED)

Write `F=F_S`, `D_S=4pe₀ n²` in signed Type II. Take columns h and `h−w`, fix the difference w, and put

    s=F[w],  x=⟨h,w⟩/s,  y=det(w,h)/s.

Up to the common factor s the conorms are exactly `(D_S y²−x(1−x),x,1−x)` by the Gram determinant. At rational level x,y run independently over all rationals at any nonzero w (solve the invertible linear system). Clearing both columns together leaves the primitive conorms unchanged. Permute so that the first conorm must be the p-free one; write `x=b/(b+d)` in lowest terms, `0<x<1`, and `η=2n(b+d)|y|`. The first conorm after scaling the latter two to b,d is

    (p e₀ η²−bd)/(b+d).

Strict positivity just asks for the open range `p e₀ η²>bd`. But §2 applied to any paid point requires this quotient to equal `bd/(p f)` with f a positive integer. Its desired gcd e then satisfies

    e = (pf+b+d)/(4bdf) = e₀·(pη/(2bd))².

Conversely for any such integer e in this squareclass, choose η by this formula. All that is left is `4ebd−p>0` and `4ebd−p | b+d`. In particular *every* slope admits open angular choices even at 13, where the j-family supplies no matching donor (§4). On fixing the projection, the angle is already prescribed by the gcd and yields no extra rounding parameter. I left W rather than count angles as if they were independent.

## 7. A constructive exchange outside the similarity model (PROVED)

Instead take the Type I donors, which cannot contribute to W. Start with **any** two-negative Type I donor at p, its only positive slot first, and write

    S = u(ab,−bt,−pat),     k=p−4abu>0,     kt=pa+b,    (a,b)=1.

This is §2 with renamed parameters. Conversely one may choose coprime a,b and any divisor `0<k<p` of `pa+b` in the class p mod 4ab; `u,t` follow. Try to make *all* slots positive, allowing the last two to scale by the same negative rational, and the first by an independent positive rational. Pick coprime `m|k, n|t` with

    m+n=4ab r.

Then set `j=k n/m`, `e=u+(k/m)r`, `h=t m/n`. This gives the positive triple

    P=e(ab,bh,pah).

Indeed `j=4abe−p`, `jh=pa+b`. No denominator retained by assumption. In reverse any positive Type I triple paired at this ratio with the p-slot still last has `j≡−p mod 4ab`; divide j,k by their gcd to get n,m (use `(k,4ab)=1`). Thus the exchange must take **opposite divisor classes on the two actual sides of the factorization kt**, not two arbitrary divisors of their product. A Type II donor with both p-slots last cannot do the analogous exchange: it would require `k,j|a+b` and `4ab|k+j`, impossible for `ab>1` since `2(a+b)<4ab`, and for `a=b=1` since `j≡3 mod 4`.

**A second output.** In either one-sided exchange (`m=1` or `n=1`), `L=4ab r−1` is the larger of m,n and divides `pa+b`; `d=(pa+b)/L`. The same data give the positive Type II triple

    r(bd,pab,pad),     4rabd=pa+b+d.

Conversely start from any Type II in §2 with `e=r,f=a`. Mark b (allow both orders). If `k|d` and `k≡p mod 4ab`, take the signed donor at k and `n=L,m=1`; here `d<p` since `rbd<p`. If `j|d, j≡−p mod 4ab` and `jL<p`, take `k=jL, m=L,n=1`. This enumerates both one-sided tests exactly. In particular the k=1 subcase of the first is just `notes/z93/DIRECT.md` §2 (2), already known to fail; no claim that this part is new.

**CERTIFIED (two engines).** At 422041 (z93's order-one failure) `k=9,a=13,b=2,d=3105,r=17` works. But at 317209 all 54 ordered Type II options miss the `m=1` test. Exactly one gives the reverse orientation: `a=5,b=1,d=154,r=515,j=11`. Its signed input `(50980,−142744,−226398407480)` gives the two outputs with `(m,n)=(10299,1),(33,7)` respectively (the second is genuinely two-sided). **Both one-sided tests fail** at 16267729: none of the 98 ordered Type II options works. Yet `a=9,b=1,k=13,j=59` gives an exchange `(13,59)` from signed `(4066929,−5089207637394,−745108656028702724034)` to `(4066947,1121355798394,164177210167670045034)`.

Replay: `(ulimit -v 900000; timeout 25 uv run --offline --no-project python -B scripts/z96_signs_ratio.py)`. Enumerate `p/4<X=rbd≤(p+1)/3` by `4X−p≤b+d≤bd+1≤X+1`. For `i=min(b,d)`, `l=max(b,d)` use `3ri²≤p+1` and `p/(4ri)<l≤(p+i)/(4ri−1)`; equality `i=l` is impossible by coprimality and `4X−p≥3`. Check both orders, with `a=(b+d)/(4X−p)` when integral. Independent Opus replay by enumeration of the p-free slot and binary completion, with exact Fraction checks of the exchanges (§§7–8); see `REVIEW_SIGNS_R1B_OPUS.md`.

**Gap and screens.** The exchange pays both types in the one-sided case and uses the actual signed supply. But at fixed k,t the existence of a pair of divisors summing to zero modulo the actual `4ab` has not been forced. No symmetry of independent orientations or large supply by itself implies this. F1 and F3 use the prime valuation/colour facts, F2 uses 4 in the sum and would need 8 dividing the corresponding sum at numerator 8; F4 does not assume any restricted line. No p-average, pooling or lift from a finite-level test.

## 8. What if the p-slots change? (PROVED)

The preceding exchange was I to I, with an extra II output only guaranteed in the one-sided cases. Allow any ordered positive output preserving the ratio of the two negative slots. Their p-valuations differ for a Type I donor and agree for Type II. This forces the p-slot positions for each output type, by the valuation lemma. In the I to II case we need exactly

    L | kt,     L≡−1 mod 4ab,

because the positive denominators must be `r(pab,bd,pad)` and `L=4abr−1, Ld=pa+b`. This permits L taking parts of **both** k and t. At 16267729 take `a=17,b=1,k=21,L=5439,d=50846`, so `L=21·259` and `r=80`. These are exact identities, and give a second way out after the one-sided failures.

**II to I is impossible, too.** Write the donor as `u(ab,−pat,−pbt)`, with `(a,b)=1`, `k=p−4abu>0`, `kt=a+b`. A Type I output preserving this ratio would be `e(pab,ah,bh)` with `p∤h` by §2. Hence `pj=4eab−1` and `jh=a+b`. So `jk≡−1 mod 4ab`. Put `R=(jk+1)/(4ab)` and `M=ht`. These positive integers would give

    (a+b)² + M = 4RMab.

This is impossible even without the divisibilities, by Vieta jumping. For RM=1 the equation says `(a−b)²+1=0`. Otherwise fix R,M and take a solution minimizing a+b with `a≥b`. The monic quadratic in a has a positive integral other root `a′=(4RM−2)b−a=(b²+M)/a`. At b the polynomial is `M−4(RM−1)b²<0` since `4(RM−1)>M` for RM≥2. Thus `a′<b<a`, contradicting minimality. Together with §7 this excludes **every** two-negative Type II donor in the ratio construction, opposite to §2's restriction for conorm similarity. It does not rule out changing both the ratio and the plane.

**Remaining issue.** For Type I, signed supply is easy at `k=1`, but then both ratio targets reduce to z93's restricted divisor test. Escaping that restriction at a fixed p needs a signed row `k>1` supplying either a genuine two-part opposite pair (§7), a divisor of the combined kt as above, or another one-sided exchange. The finite examples do not force such a row.
