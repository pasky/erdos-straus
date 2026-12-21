# LADIC — from Eisenstein periods to a two-term Hardy sum test

## 0. Status

Result: Both ET tests separate into divisibility conditions on Hardy sums (§8); dividing their sum by the target residue d gives 1 on matches, at most 1/5+4/(5d) otherwise (§§9–10).
Label: PROVED (relative to the elementary modular/continued-fraction inputs below); EVIDENCE for the finite probes.
Scope: Exact dictionaries. The mod-ℓ calculation forces a peripheral value, not a short loop. The small threshold in §11 costs an extra divisibility on a witness. §12 removes that restriction by shifting levels, yielding a weighted count identity. An independent lower bound at 1/2 is equivalent to ES(p) for large primes (B3); sparse additive modes cannot furnish it (§13). No proof of Type II, ES or eventual ES.
Review: cross-model RLADIC ACCEPT-WITH-FIXES through §12 (4fff055df, 7e1209baf, 1e636aba7, 960855d74, 04b372b11, 03067b847, 3be14e43f, 93ecb229d; wording fixes applied); §13 ACCEPT (7e4f7184b).
Triage: NULL
STATUS delta: none

The ET cofactor (u+v)/e at a match is computed by a sum of two **one-index** functions (§8). Choosing the pair is still the B2 atom. No priority claim: the literature on this specific dictionary has not been checked. At a fixed prime level two abelian characters can be lifted *together*. The derivative of the lift need not be a homomorphism, and the ambiguity in that derivative is large. We give an actual formula, not just existence by group cohomology. On the other hand it is linear on a higher cover. Our way out of the real-period cap of `notes/z114/EISEN.md` §13 is **not** to claim a better real LP functional: we work instead on the canonical loops of §§1–2 there, and count equality places of the crossed symbol. We use `DEDEKIND_ES.md` §4 and `notes/z110/FREE.md` §1 (Records) for the existing decoder. After the ℓ-adic probe we use untruncated coefficients. The trace argument does not assume ℓ-adic nonvanishing. The cyclotomic factorization separates its two inputs (§6); the remaining equality problem is B2. Beyond requiring unit pairs, the pairwise identity in §8 does not use primality.

| Screen | Check |
|---|---|
| F1 odd squares | The required Jacobi-negative part is empty. The prime-level presentation below also uses that every nonzero residue is a unit. |
| F2 numerator 8 | The decoder for primes 1 mod 8 uses the union of **all five** 4-slots, not 8. At 241 the word `[[35,2,4]]` pays with 4, not 8; at 131 the decoder is out of scope. Neither has a numerator-8 Type II tuple. |
| F3 composites | 4545 has the negative `[[111,7,6]]` (4 divides 111·7−1, Type I); it has **no** Type II, despite the positive period 3 and nilpotent positivity at 1 (`EISEN` §§6–9). At 105 not even a negative short word exists. We neither extend the prime-level cochain by fiat nor infer paired winding one from a short word. |
| F4 restricted | All 14 (★)-zero primes have negative short words. 409, 2521 and 3361 are among the Merel-sum zeros tested. Neither one slot nor any bound on the height of the positive ratio in `FREE` is imposed. |

## 1. An affine symbol, including the boundary (PROVED)

Let p≥5 be prime. Use Γ=Γ₀(p) in PSL₂, T the translation by 1, S:z↦−1/z, W:z↦−1/(pz). Put G=𝔽ₚ^×/{±1}; write [x] for a group-ring basis element. In ordinary arithmetic x and x* are **positive** representatives of a unit and its inverse, both <p. Use

    γ(x) = [[x*, (xx*−1)/p], [p,x]],      σx=−1/x,    τx=1/(1−x).

An affine symbol means a crossed homomorphism C on Γ:

    C(gh) = C(g)+[d_g] C(h),

with d the bottom right entry. Thus g↦([d_g],C(g)) is a homomorphism to a semidirect product. Values lie in ℤ[1/(6p)][G]. The following is one particular normalization, not an assertion of uniqueness, Hecke eigenstatus, or priority relative to the literature on Eisenstein cocycles and generalized Dedekind sums. Set

    P(j) = {j/p}−1/2,       B(j)=P(j)²−1/12,       Rg=Σ B(j)[j].

Sums in the symbol formula run over j=1,…,p−1 (both signs). Then one can take

    C(T) = 0,
    C_x := C(γ(x)) = Σ P(j)P(xj)[xj] − (x* + (x−p)[x]) Rg/2.            (1)

In particular C₁=p Rg/2 + Σ[j]/12.

**Presentation check.** With T killed, one can assign γ(x) elements Hₓ of a group provided

    Hₓ H_{σx} = 1,                Hₓ H_{τx} H_{τ²x} = 1   (x≠1).          (2)

The first identity is for all units. To see sufficiency, apply Schreier rewriting to PSL₂(ℤ)=⟨S,T | S²=(ST)³=1⟩ with coset representatives 1 at ∞ and STᵏ at 0≤k<p, by bottom row [1:k] (∞ means [0:1]). First kill WTW⁻¹=L^(−p), L=S T⁻¹ S⁻¹; this kills the T wrap from p−1 to 0. The T loop at ∞ remains. The S steps from 0,∞ have trivial label. At k≠0,∞ the S label is

    STᵏ S (ST^{k′})⁻¹ = [[−k′,−1],[kk′+1,k]] = W γ(k*) W⁻¹ L^p,
    k′=−1/k  mod p,   1≤k′<p.

Conjugate back by W. The S² and (ST)³ relations now give (2): ST sends k to 1−1/k, hence k* to τ(k*). The special orbit ∞,1,0 merely identifies the remaining T loop (conjugated back) with H₁⁻¹. This also proves generation. Conversely the relations follow by matrix multiplication. At elliptic fixed cosets take the indicated powers, not just one copy.

**Formula check.** The horizontal parts [x] satisfy (2). In the first sum of (1) substitute xj for j to check inversion; the correction in (1) is skew too. For the triangle put y=τx, z=τ²x, a=j, b=xj, c=(1−x)j mod p. Then a=b+c, and

    P(a)P(b)+P(c)P(a)−P(b)P(c) = (B(a)+B(b)+B(c))/2

by squaring P(a)−P(b)−P(c)=±1/2. Weight by [b]. The three terms on the left sum to the raw parts of Cₓ+[x]Cᵧ+[xy]C_z. The right sums to (1+[x]+[xy]) Rg/2. This is precisely the subtracted part: for example x*+z−p=1, and cyclically. This proves (1).

**What is nonlinear here.** Restriction to d=±1 mod p is additive (the open Γ₁(p) cover, not necessarily compact homology); this includes restriction to its intersection with Θ. More generally if λ is a real linear functional on the coefficient module and λ∘C is additive on Θ of `EISEN`, λ([u]C(g))=λ(C(g)) there for every u∈G: d:Θ→G is onto by reduction mod 2p. Average over G. Only augmentation survives on these values, so this cannot improve the level-p additive period test (§13 there) when it descends to that test. The next two sections instead use the affine multiplication and individual coefficients.

## 2. A class-two calculation, not just the two characters (PROVED)

Let ℓ≥5 be prime dividing p−1. Take a nonzero additive character L₀:G→𝔽_ℓ (logarithmic notation); set

    M=Σ_{j≤(p−1)/2} j L₀(j),      R=Σ_{j<p} B(j)L₀(j).

Here and below positive summation indices are understood. R=−4M/3. Indeed Σ L₀(j)=Σ jL₀(j)=0 by the group sum and pairing j,p−j, so R=Σ j²L₀(j). Replace j by 2j reduced mod p in this last sum. The term in L₀(2) vanishes by Σ j²=0 mod ℓ; reduction for j>p/2 adds Σ(1−4j)L₀(j)=4M since p=1 in the coefficient field. Hence R=4R+4M.

Map [u] to (1+t)^{L₀(u)} in 𝔽_ℓ[t]/t^ℓ. Write C(g)↦b(g)+t c(g)+…, a(g)=L₀(d_g). Then

    H(g)=(a,b,Z),   Z=c−ab/2,
    H(gh)=H(g)+H(h)+(0,0,(a(g)b(h)−b(g)a(h))/2).                    (3)

Here b(γ(x))=s(x,p)=Σ P(j)P(xj) mod ℓ, since Σ B(j)=−(p−1)/(6p). Thus b=−Ψ/12 on Γ, with Ψ=Φ−Φ∘Ad(diag(p,1)) for the Dedekind–Rademacher function Φ as in `EISEN` §5. Indeed on γ(x), Φ=(x+x*)/p−12s(x,p), the conjugate has lower left 1, and Ψ(T)=1−p. These formulas and additivity use the classical Dedekind formula and Φ product law there. In particular for L₀ and Ψ the lift is by an explicit first derivative of (1), **not** a higher Hecke-module element evaluated as a linear functional. Higher t-coefficients here are in this same metabelian representation; no identification with higher Eisenstein elements in the Hecke algebra is required.

**Compact lift criterion.** The central value H(γ(1))=(0,0,R/2)=(0,0,−2M/3) is forced for any lift (3) with the same a,b and H(T)=0. Indeed two lifts differ by an additive central character vanishing at T. Sum the additive triangle relations in (2) over x≠1; this gives 3 times the sum over x≠1 equal to zero. The inversion relation gives the sum over all x equal to zero. Thus their difference is zero at 1. The two cusps are generated by T and γ(1)=L^p up to inversion. The finite target has ℓ-power order, so elliptic stabilizers are killed. Hence a lift through π₁(X₀(p)) exists iff M=0. This proof is elementary; the name Merel refers to M=0 saying that ∏_{j≤(p−1)/2} j^j is an ℓ-th power mod p (compare Lecouturier arXiv:1709.09114 Thm 1.1 via the z113 board). No comparison of scheme-theoretic pairings or assertion for ℓ=2,3 is used. Nor does M vanish at all primes. The forced value is peripheral, **not** supported on short negative loops.

## 3. Recovering a contact statistic at Fricke (PROVED)

For x=A and 1≤j<p write yⱼ=Aj mod p in (0,p), and

    N_A(j)=#{k: 1≤k<j, yₖ<yⱼ}.

Use Φ_A=Φ(γ(A)). The coefficient of [j] in C(Wγ(A)W⁻¹) is exactly

    (3−Φ_A−p)/6 + j(yⱼ−j)/p + j−1 − N_A(j).                       (4)

Thus the displayed upper envelope has **nonnegative integral slack**. One need not retain the full rational value: after multiplying (4) by 6p, precision mod p² suffices to tell slack zero, since N_A(j)<p. This is not a reduction mod ℓ of §2. For p≡1 (8) and χ(A)=−1, the forced contacts are 1 and A*. At most one other contact is exactly the HJ length ≤3 test: the number of records of yⱼ is the length of the negative continued fraction p/A (`FREE` §1). This is a dictionary: the contact set **is** the record set of `FREE`, not a new test for existence. This supplies a 4/p solution by `DEDEKIND_ES.md` §4, not necessarily Type II.

**Proof.** Write p/A* = [[b₁,…,bᵣ]] in negative continued fractions, so all bᵢ≥2. Use q₀=0, q₁=1, qᵢ₊₁=bᵢqᵢ−qᵢ₋₁. Thus qᵣ=A, qᵣ₊₁=p by the continuant determinant, Φ_A=Σ(3−bᵢ) by the Hirzebruch–Zagier formula (`DEDEKIND_ES.md` §2). Put xᵢ=qᵢ₊₁/qᵢ mod p for i<r. In the presentation of §1,

    Wγ(A)W⁻¹ = ∏_{i=1}^{r−1} γ(σxᵢ)      modulo the normal closure of T.

Indeed γ(A)=S T^(−b₁) S T^(−b₂) S … T^(−bᵣ) S projectively. Before the intermediate S steps the coset is k=−xᵢ, before the final S it is 0; the T steps are all at finite k and wraps are killed after W conjugation. In the crossed sum the i-th symbol is shifted by [qᵢ⁻¹]. In (1) its raw coefficient is −2P(jqᵢ)P(jqᵢ₊₁), and its correction is

    (xᵢ−p) B(jqᵢ) + xᵢ* B(jqᵢ₊₁).

Collecting gives the coefficient in (4) as E(j)−pB(j), where

    E(j)=Σ bᵢ B(jqᵢ) − 2Σ_{i<r} P(jqᵢ)P(jqᵢ₊₁).

Indeed x₁=b₁, xᵣ₋₁*=bᵣ and xᵢ+xᵢ₋₁*=p+bᵢ for 1<i<r: xᵢ₋₁* qᵢ≥p+qᵢ₋₁>bᵢqᵢ. For r=1 the formula holds separately with E=pB.

Here is the carry calculation; it is what gives the **individual**, not just summed, slacks. Let Q have diagonal bᵢ and adjacent entries −1. Write w=(qᵢ/p)₁≤ᵢ≤ᵣ, v={jw}, v′={(j+1)w}, h=v+w−v′. Then Qw=eᵣ, Qv and Qv′ are integral, and

    E(j)−E(0) = vᵀQv−1ᵀQv,        E(0)=(3−Φ_A)/6.

For 0≤j≤p−2 the difference E(j+1)−E(j) equals vᵣ+v′ᵣ−1. In fact the expansion has leading terms 2vᵣ+wᵣ−1 plus −2hᵀQv′−hᵀQh+1ᵀQh. For each maximal consecutive block a,…,b with hᵢ=1,

    Σ_{a≤i≤b} (Qv′)ᵢ = −1 + [b=r].

To see this extend v′ by zeros at both ends, w by 0,1. The block cannot start at 1. The sum is

    v′ₐ−v′ₐ₋₁ + v′ᵦ−v′ᵦ₊₁ + Σ_{a≤i≤b} (bᵢ−2)v′ᵢ.

It is >−2 (and >−1 at b=r). On the block v′ᵢ<wᵢ, just before it v′ₐ₋₁≥wₐ₋₁. Thus the sum is strictly less than wᵦ₊₁−v′ᵦ₊₁ by the continuant recurrence, which is ≤0 if b<r and 1 if b=r. Integrality proves the assertion. The contribution from hᵀQh−1ᵀQh is 2−[b=r] per block, so the extra terms total −hᵣ, as required.

Finally sum the increments with y₀=0. Then

    p(E(j)−E(0)) = 2Σ_{0<k<j} yₖ + yⱼ − pj = j yⱼ − p(1+N_A(j)).

Pair k with j−k: yₖ+yⱼ₋ₖ is yⱼ or yⱼ+p according as yₖ<yⱼ or not. Subtracting pB(j) gives (4). ∎

## 4. Falsifiers and replay (EVIDENCE)

```
ulimit -v 900000
timeout 180 uv run --offline --no-project --python 3.14 --with python-flint python -B scripts/z115_ladic_symbols.py | diff -u data/z115/ladic/symbols.txt -
```

Single-engine exact integer/FLINT checks, including (4) for all A,j at eight small primes. The composite and numerator counts reuse `scripts/z114_eisen_theta.py`. The logarithm is specified by L₀(j)=r for j^((p−1)/ℓ)=w^r. On the board pairs at 15121 (ℓ=7,w=9543) and 26881 (ℓ=5,w=67), (3) gives respectively (5,4,1) vs (5,4,5) and (4,4,2) vs (4,4,0). Both split.

For the 20/68 control of `data/z113/board/memo.md`, I rebuilt the board's comparator (its T₂,T₃ matrices, nullspaces independently computed over FLINT and loops read by HJ denominators). Namely use functions on projective bottom rows satisfying S-pair and order-three Manin relations, then the joint generalized eigenspace at (3,4); dimensions 5, kernels stable from powers 5 to 6. Compare negative paths ∞→x/p (corresponding here to γ(x*)). As on the board, 20 short labels at (281,5),(401,5),(761,5),(1289,7) have a long match. Among the 24 short/long pairs, (3) separates 22. The two surviving ties at 761, (7,488) and (435,223), split at degree two in t. Under inversion of **both** labels the list of matched pairs is permuted, so using γ(x) rather than γ(x*) in the jet test makes no difference to these counts. Among all 339 unordered long/long pairs with that same board-vector matching rule, degree one separates 256. This is not a claim of statistical enrichment, and adding coordinates to a key is not a forcing argument. In particular (4) alone is a selector with the B2 gap still at the number of contacts.

## 5. A single extremal trace, with the numerator visible (PROVED)

Instead of asking for few zeros of (4), use the **arithmetic progression of contacts under dilation**. Its natural units are in ℚ(ζ), ζ=exp(2πi/p). There is an upper bound with a sharp integrality gap: only **one** trace per pair is needed. It still uses the entire Galois orbit; this is not extraction from a bounded set of Fourier modes.

**Theorem.** Take L=4 or 8, p prime, p≡1 mod L. In ℤ[ℤ/p] (additive, unlike §1) set

    U_i(X)=Σ_{1≤r≤i} X^(r/i),     1≤i<p,    exponents mod p.

At ζ this is the cyclotomic unit ζ^{i*}(1−ζ)/(1−ζ^{i*}). For **any** i,y∈[1,p−1] let q be the representative of i*+y* mod p in [0,p). Require q≠0 and L|q. Set

    d=(qiy−i−y)/p,    g=gcd(i,y),    h=d/g.

These are positive integers. Define w(m) to be −1 if m mod L is in [2,L/2+1], +1 otherwise, and W(X)=Σ_{0≤m<p} (w(m)−[m=1]) X^m. Then

    Z = Tr_{ℚ(ζ)/ℚ}(W(ζ⁻¹) U_i(ζ) U_y(ζ))/p   ≤   d−1,                 (5)
    Z is integral,            equality  ⇔  Lh | q.

For L=4 the periodic weights are ++−−, W(ζ⁻¹)=2/(ζ+ζ⁻¹)−ζ⁻¹. There is **no** product-height bound, coprimality hypothesis, or character restriction on i,y. Existence of an equality pair is equivalent to a Type II tuple at numerator L. In particular with L=4, at a prime 1 mod 4, it is equivalent to winding one on the actual paired-positive cone of `EISEN` §6. The open part is attainment; the bound itself goes the other way.

**Proof of the inequality.** Since W(1)=0, the trace divided by p is exactly the sum of w(m)−[m=1] over the box 1≤r≤i, 1≤s≤y, with m=r/i+s/y read modulo p in [0,p). This uses orthogonality; for L=4 multiply the periodic polynomial by 1+X² modulo X^p−1 to check the stated value. To evaluate the sum, lift each point uniquely by

    m=(tp+ry+si)/(iy),      0≤t<iy,    t≡0 mod g.                      (6)

Now m is an integer in (0,p+2), not reduced yet. The map (r,s)↦ry+si mod iy has image the multiples of g and g points in each fibre, by the homomorphism on ℤ/i × ℤ/y. Reflection (r,s)↦(i+1−r,y+1−s) sends t to d−t mod iy, since d corresponds to (1,1); 0<d<iy. On 0≤t≤d the reflected m is q+2−m, on d<t<iy it is p+q+2−m.

For clarity, the following bookkeeping includes the two ends of the lifted period.

* For t=0 one has m=1 with multiplicity g−1, m=2 once. At t=d one has q+1 with multiplicity g−1, q once. Total weight after reduction: g−1.
* For 0<t<d the exponents satisfy 1≤m≤q+1≤p. Pairing by reflection gives their total as Σ f(m) minus the number with m=1, where f(m)=(w(m)+w(2−m))/2. Indeed w(p)=w(0). For both L, f≤1 and f=1 **only** at m≡1 mod L.
* For d<t<iy one has q<m≤p+1 (use ry+si≥i+y). The periodic weights cancel since w(3−m)=−w(m). Reduction and the correction at 1 add exactly one at each m=p+1, and nothing else. Their number equals that of m=1 in the preceding bullet: send (r,s,t) to (i−r,y−s,iy−t). Neither coordinate is maximal at m=1 or p+1 by (6) (for p+1 a maximal coordinate would force p to divide the other). At a positive t with m=1 one has t<iy/p and d>iy/p, the latter by q≥4. Conversely m=p+1 gives m=1 with positive t under this map. Thus the two corrections cancel.

Consequently Z=g−1+Σ_{0<t<d} f(m), the sum over d−g points, giving (5). For equality every interior point must have m≡1 mod L.

**Rigidity of the equality case.** Write i=g u,y=g v. For each k≥1 there is a unique pair of positive residues Rₖ≤u, Sₖ≤v with

    Eₖ=(kp+Rₖv+Sₖu)/(uv) integral.

This follows from gcd(u,v)=1; the upper endpoint represents zero. E_h=gq with R_h=S_h=1. At t=gk, 0<k<h, the g points above give m=(Eₖ+a+b)/g for 0≤a,b<g with a+b≡−Eₖ mod g. All m are 1 mod L iff Eₖ≡1 mod Lg. Indeed for g>1 the possible sums a+b give two consecutive m unless a+b=g−1 throughout; g=1 is immediate.

If h>1 and all these congruences hold, Eₖ−Eₖ₋₁ for 2≤k<h belongs to {E₁,E₁−1,E₁−2} by residue addition. It must equal E₁−1. Also E₁+E_{h−1}=E_h+2 since the paired positive residues sum to u+1 and v+1. Hence E_h=h(E₁−1), giving Lh|q. Conversely if Lh|q, then

    Eₖ − k gq/h = Rₖ/u + Sₖ/v − (k/h)(1/u+1/v) ∈ (0,2)

for 0<k<h. It is integral, so equals 1 as required. For h=1 the assertion is automatic.

**Decoder in both directions.** Equality gives p=L D u v−(u+v)/h, D=gq/(Lh), the Type II tuple, paying by `EISEN` §6 with L in place of 4. Conversely from such a tuple one can assume gcd(u,v)=1: their common divisor divides hp, is <p by p≥Luv−u−v, and thus divides h; absorb its square into D. Now h≤(u+v)/(L−1) since (u+v)/h≡−1 mod L. We have u,v<p and 0<L D h<p. For the last bound, h=1 gives p≥LDuv−u−v>LD except possibly uv≤2 (check separately using p≡1 mod L); for h≥2 use u+v≥2(L−1) and uv≥u+v−1, so LD(uv−h)>(u+v)/h. Taking i=u,y=v gives q=L D h and equality. ∎

**Checks and scope (EVIDENCE).** Direct convolution over all i≤y at ten primes for L=4 and eight for L=8; the primitive equality list is compared with `z114_eisen_theta.py`. At 241 there are six equalities for 4 (four primitive) but none for 8. At 131 the L=8 hypothesis fails and the direct tuple test of §4 is empty. The proof uses invertibility modulo p of **every** index i,y; it asserts no attainment at 4545. No step yet forces Z to attain the upper bound rather than fall short by a positive integer.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z115_ladic_trace.py | diff -u data/z115/ladic/trace.txt -
```

## 6. The trace separates (PROVED)

**Theorem.** No priority claim for the Hardy–Dedekind identities in (8). For L,p as in §5 and 1≤i<p put

    J_i=−Σ_{1≤r<i} (−1)^floor(pr/((L/2)i)),       F_i=i+pJ_i.

Then for **every** i,y in this interval, Z=J_i+J_y−1 (no q condition needed). Hence Type II at numerator L is equivalent to

    F_i + F_y is a positive multiple of L i y    for some i,y.           (7)

The winning pair need not be primitive; its primitive projection gives the tuple. Unlike in §5, **no auxiliary multiplier d has to be chosen or tested for divisibility**. For L=4, writing χ for Legendre,

    F_i ≡ i mod p,      F_i ≡ χ(i) mod 4,
    F_i = p − 2p(s(2i,p)−2s(4i,p))
        = p(1+(p−1)/2) − 2Σ_{1≤k≤(p−1)/2} (4ik mod p).               (8)

So one can put bᵢ=(F_i−χ(i))/4 and seek opposite signs with bᵢ+bᵧ a positive multiple of iy. This leaves a moving modulus. For any **fixed** pair the J's only see p mod lcm(Li,Ly); a fixed menu is not proposed. The input in (8) uses the **individual integer lifts**, not the parity law by itself or an equidistribution estimate.

*Proof.* The kernel K=W(ζ⁻¹)(1−ζ)² is anti-real: the coefficients w(m)−[m=1] at m and 2−m mod p are opposite (check m=0,1,2 separately). For V_a=ζᵃ/(1−ζᵃ), complex conjugation sends V_a to −1−V_a. Thus V_a V_b minus its conjugate is −1−V_a−V_b. Only this difference divided by two contributes against K in the trace. Consequently Z(i,y)=Z(i,1)+Z(1,y)−Z(1,1). The exponents in U_i are 1+⌊rp/i⌋, 0≤r<i, as a set: multiplying by i gives the representatives 1,…,i. U₁=X. Therefore Z(i,1)=J_i−1 by the weight definition (w(p)=w(0)), Z(1,1)=−1.

In (7) the quotient q′=(F_i+F_y)/(iy) is then a multiple of L congruent to i*+y* mod p. It satisfies q′<p since J_i≤i−1 and i+y≤p((i−1)(y−1)+1) (equality cannot give a multiple of L). Thus it is q, and (7) is equality in (5), which proves the criterion. In the reverse direction a tuple first gives a primitive equality pair by §5. In particular a pair passing (7) automatically has Lh|q as in §5.

For L=4 write m=(p−1)/2, even. Counting thresholds in the floor sum gives

    J_i=1−i+2Σ_{k=1}^m (−1)^k ⌊2ik/p⌋.

Indeed the number of r<i with pr/(2i)≥k is i−1−⌊2ik/p⌋, and the alternating constant terms cancel. Thus F_i=p−2Σ (−1)^k (2ik mod p). For even k=2j the arguments are 4ij; for odd k=p−2j they are −4ij. This proves the last equality of (8). Since P(2j)−2P(j) is +1/2 for 1≤j≤m and −1/2 in the other half, the Dedekind-sum identity follows by summing against P(4ij). Finally the least absolute values of 4ik are 1,…,m in some order. The parity of the sum of the positive representatives is the parity of Σ k plus the number of representatives above p/2. Apply Gauss's lemma to 4i, using p(m+1)−m(m+1)≡1 mod 4. ∎

`z115_ladic_trace.py` (§5) checks the separation also on inadmissible pairs, (7) and the half-sum lift in (8). The unit-pair version of (7) finds no hits at 625 or 4545. The proof over primes uses a full unit index set; the (5) coefficient argument (not the displayed prime-field trace) and reduction to (7) still work on unit pairs mod an odd composite 1 mod L. In particular one cannot expect nontriviality of its Jacobi character alone to force a match.

## 7. Hecke normalization and the scale spectrum (PROVED, classical inputs indicated)

This explains the passage from (4) to the additive units of §5 and checks which normalization is actually Eisenstein. No external priority claim for the Siegel-unit or generalized Dedekind-sum identities; the needed comparisons are given here. Write z∈ℍ, Q=exp(2πiz), and

    V_j(z)=2 sin(πj/p) Q^(1/12) ∏_{n≥1}(1−ζʲ Qⁿ)(1−ζ^(−j) Qⁿ),
    B_j(z)=Q^{p B(j)/2} ∏_{n≥1, n≡±j mod p}(1−Qⁿ).

Use the displayed product logarithms (principal logarithms of each parenthesis, the Q power read in z). In this section 1≤j<p and subscripts reduce mod p. Define

    E_j(g)=−2 Im(log V_j(gz)−log V_{d_g j}(z))/(2π).

These periods are independent of z by the classical Jacobi theta, triple-product and eta transformations. In detail V_j=ϑ₁(j/p,z)/η(z) in the convention with periods 1,z. In the transformation for ϑ₁(u/(cz+d),gz), take u=(cz+d)j/p. The c j/p integral shift by z cancels the z-dependence in exp(πi c u²/(cz+d)); the eta factor cancels the weight. Only a constant multiplier remains. Similarly B_j(Wz)=V_j(z) up to a constant by S, with phase fixed along the imaginary axis. Thus E is crossed with index permutation j↦d_g j. In particular E_j(T)=−1/6 and E_j(WTW⁻¹)=−p B(j).

For g with lower row (c,d), c>0, let I=cj/p, Y=dI mod c, and let N be the count in 0<X<I, 0<Y′<Y, Y′≡dX mod c. Then

    E_j(g)=(3−Φ(g))/6 − (1+N−IY/c).                                  (9)

Here is a direct cusp evaluation. Put g's top left entry equal to a. Take z=−d/c+iT₀, T₀→∞, so gz approaches a/c vertically. Split the product at a/c into progressions mod c. Write P_c(n)={n/c}−1/2 except P_c(0 mod c)=0. The limiting argument in turns is

    a/(12c) − Σ_{n=1}^{c−1} P_c(n)P_c(an+I).

Indeed for phase e^(2πiθ)≠1 apply the elementary first-order Euler–Maclaurin formula to Im log(1−e^(2πiθ) e^(−x)) along each progression: the constant term at shift n/c is (1/2−n/c)πP_c(cθ). The function and its first two derivatives decay at infinity and are bounded at zero. Phases 1 contribute zero; the integral terms cancel in conjugate pairs. The two signs of j give equal sums by n↦c−n; at n=c their constant terms cancel. Subtract the outgoing argument −d/(12c). For the unshifted sum the result after multiplying by −2 is −Φ(g)/6 by Dedekind's formula. The change is 2Σ_{k<I}P_c(dk)+P_c(dI) (positive k), by replacing an by its residue and counting wraps. Pairing k with I−k as in §3 gives (9).

Equivalently the [j] coefficient of (1) is E_j(Wγ(x)T⁻¹W⁻¹). To see this without a second cusp calculation apply (4) and (9): for every A their difference gives

    E_j(γ(A))=pB(j)+C(Wγ(A)W⁻¹)_[j].

In the Schreier word for Wγ(A)W⁻¹ in §3 **before** killing T, the initial T^(−b₁) has one backwards wrap, contributing T⁻¹; the other negative powers do not wrap by xᵢ₋₁*≥bᵢ. Each intermediate S gives γ(σxᵢ)T⁻¹. Alternatively and directly, take the B_j logarithm at x*/p for γ(x). The same progression calculation now gives x* B(j)/2−P(j)P(x*j) turns, while the outgoing argument at −x/p gives −x B(x*j)/2. Subtract the translated T term. This gives (1) coefficientwise. The affine symbol of §1 killed T; it is the **shifted** generators of the Siegel-unit period we have just identified, not an assertion that the whole T-killed normalization is a characteristic-zero Hecke eigenclass.

**Transfer.** Let q be prime, q≠p, r_k=[[1,k],[0,q]] (0≤k<q), r_∞=diag(q,1), and write r_k g=δ_k r_{π(k)} for the usual permutation, δ_k∈Γ. Then exactly

    E_j(δ_∞)+Σ_{k<q} E_{j/q}(δ_k) = E_j(g)+q E_{j/q}(g).                (10)

Indeed sum log V_j(qz) and log V_{j/q}((z+k)/q). The product factors by whether q divides n, giving log V_j(z)+q log V_{j/q}(z) plus a constant with imaginary part independent of j (only the linear Q powers contribute). Apply this identity at gz and z; d_{δ_k}≡d_{r_k}d_g/d_{r_{π(k)}} mod p permutes the terms. For γ(A), the lower-left entries of the lifts are p twice and pq another q−1 times. The two reduced lower-right labels are A/q and qA; the other labels are lifts of A mod p. The cusp correction in (9) respects transfer: Σ Φ(δ_k)=(q+1)Φ(g), since in the multiplication formula each of the q+1 lower-left signs agrees with the original, so the difference is an additive character of PSL₂(ℤ) (the same representatives there), hence zero.

**Positive version and attempted forcing.** For fixed i,y∈[1,p−1], A=y/i mod p, let N(n) count lattice points of Y≡AX mod p in 0<X<ni, 0<Y<ny. When p∤n this is read off from (9) at j=ni mod p for γ(A), by adding

    ((ni−1)(ny−1)−(j−1)(Y₀−1))/p,         Y₀=ny mod p,

to the small rectangle count (split into full periods). The sublattice sum at n=q prime is N(q)+qN(1): partition by the q+1 lines modulo q, counting the common zero q extra times. Two summands rescale to p and q−1 lift to pq. This positivity alone propagates emptiness, not shortness.

For gcd(i,y)=1, use E_t of §5 with (u,v)=(i,y). A more selective consequence of reading the whole scale sequence is

    N(n)=n−1+2Σ_{t>0} (n+1−E_t)₊ .                                   (11)

Indeed the diagonal contributes n−1. For iY−yX=tp>0 write X=R_t+a i and ny−Y=S_t+b y. The only constraint on nonnegative a,b is a+b=n−E_t. Reflection gives the other half. Thus half the second difference at n,n−1,n−2 gives the number of E_t=n for n≥3. And E_t mod p for 1≤t≤iy is exactly the exponent multiset of U_i U_y by (6). At 3iy<p the E_t increase strictly, ending at p+2; when q≠0 is a multiple of 4 as in §5, the special exponent q occurs at t=d. It need not give a match just because it comes early. Even minimizing q among all such pairs with χ(iy)=−1, 3iy<p and gcd(i,y)=1 fails at 114601: the first pair is (87,412) up to exchange, q=16, d=5. This retires the minimum-q rule, not (7).

**Checks (EVIDENCE).** `z115_ladic_hecke.py` tests (10) using (9) on T and all γ(A) for p=13,17,41 and q=2,3,5,7; tests (11) and the primitive tuple comparison on four levels and scans first q by solving (qi−1)y=i mod p. The analytic input in (9) is not tested by this script.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z115_ladic_hecke.py | diff -u data/z115/ladic/hecke.txt -
```

## 8. Both types, automatic positivity and a separated cofactor (PROVED)

Let L=4 or 8, n>1, n≡1 mod L. The indices i,y are **arbitrary positive integers** prime to n. Set J_i=J_i(n) by §6 (p replaced by n), F_i=i+nJ_i, and

    G_i=ni+J_i.

Put g=gcd(i,y), u=i/g, v=y/g, M=L g u v. Then

    L i y | F_i+F_y     ⇔   some e | u+v satisfies M | n+e;                (II)
    L i y | G_i+G_y     ⇔   some e | u+v satisfies M | ne+1.               (I)

Either match implies J_i+J_y>0 and e=(i+y)/(J_i+J_y). In particular even (II) needs **no positive sign test**. For L=4 both F_i and G_i reduce to (i/n) mod 4. At primes p≡1 mod 4, these tests together are equivalent to ES(p), by the standard Type I and II parameterization (`CONDITIONAL_ES.md` Lemma 1.2, rel. Elsholtz–Tao). In that parameterization one can take g=1: e divides the sum and is coprime to both indices, by the congruence and the unit condition (automatic in Type I, and by the Type II size bound just below). Thus e still divides the sum after removing the gcd. The indices are both prime to p, automatically in Type I, and by p≥4uv−u−v in Type II. This last assertion is about the primitive parameterization. Conversely matches give precisely those tuple conditions at u,v, with an additional factor g absorbed in the multiplier. This is a fixed-pair identity, **not** a way to choose the pair; the modulus Liy is still tied to the two indices. Even originally e was unique since e≤u+v<M and the congruence fixes it (RLADIC #14). The point is not cost at a fixed pair but separation into two Hardy values.

**Proof.** The arguments of §§5–6 for the coefficient formula of Z, the bound and trace separation work with any N≡1 mod L in place of p and with i,y units less than N. Here use the box sum for Z, not a prime-field trace. For separation, apply the coefficient argument at every nontrivial N-th root: the denominators are nonzero since the indices are units; use W(1)=0 for the trivial root. The expression for J_i(N) depends only on N mod Li.

Take N arbitrarily large, N≡n mod Liy. Suppose (II) holds on the left. Write ρ=J_i+J_y, so Z=ρ−1 and q₀=(i+y+Nρ)/(iy) is a multiple of L. Then ρ≠0 and |ρ|≤i+y−2<iy. If ρ<0, q₀∈(−N,0), and q′=N+q₀≡1 mod L. Put d′=iy+ρ. In the box (6) use N in place of p. In computing Z with the **unreduced** m, the total correction to Σ w(m) is −(g−1): m=1 at t=0 accounts for g−1 points; all remaining m=1 and m=N+1 points cancel in pairs by (r,s,t)↦(i−r,y−s,iy−t) as in §5. Now on 0≤t≤d′ reflection pairs exponents to q′+2≡3 mod L, so the weights cancel. Only −ρ−g points are left. Therefore Z≥ρ+1, impossible.

Thus ρ>0, 0<q₀<N, and §5 gives g|ρ, L(ρ/g)|q₀. Write h=ρ/g. Then

    N h+u+v=q₀ g u v,

so h|u+v and M|N+(u+v)/h, as required. Conversely let e|u+v, M|n+e. Write h=(u+v)/e and q₀=h(N+e)/(g u v). Since e≡−1 mod L, h≤(u+v)/3<g u v. Hence 0<q₀<N for N sufficiently large, and Lh|q₀. Formula (5) at this pair is an equality, so Z=gh−1 and ρ=gh. This proves both directions, including the asserted divisor recovery.

To pass to (I), the same Hardy sum works under inversion:

    J_i(n′)=J_i(n)    whenever nn′≡1 mod Li.

Indeed partition r=1,…,i−1 by the slab s with nr mod Li in (si,(s+1)i). Reflection r↦i−r preserves the list of sizes while sending s to −s mod L because n≡1 mod L. Inversion also sends s to −s: write nr≡si+r′ with 0<r′<i, so n′r′≡r−si. The summand defining J_i depends only on s. Thus apply (II) at n′≡n⁻¹ mod Liy and multiply by n. The mod-4 assertion follows from the same proof as (8), using the Jacobi version of Gauss's lemma (or take a prime N≡n mod 4i by Dirichlet and use quadratic reciprocity and periodicity). ∎

**Screens (EVIDENCE).** `z115_ladic_match.py` checks (I),(II), divisor recovery and inversion on the indicated boxes, including nonprimitive indices, indices beyond p, 625 and 4545. At L=4 the latter has unit-pair matches for I but none for II. At 241 the L=8 tests both have zero matches; 131 is outside n≡1 mod 8. The inverse argument is not itself specific to 4: a forcing step still needs the sharper 4-weights, the mod-4 law or a threshold.

```
ulimit -v 900000
timeout 100 uv run --offline --no-project python -B scripts/z115_ladic_match.py | diff -u data/z115/ladic/match.txt -
```

## 9. A factor-three gap from a half-interval correlation (PROVED, elementary + small finite check)

**Theorem.** In §8 take L=4 and arbitrary positive i,y prime to n. Set S=J_i+J_y, and take either of the following positive representatives modulo 4iy:

    d_I    = −n(i+y) mod 4iy,
    d_II   = −n⁻¹(i+y) mod 4iy.

For d=d_I or d_II we have the dichotomy

    S = d on a match of that type,        3 |S| ≤ d otherwise,           (12)

where |S| denotes absolute value. The factor 3 is sharp even with opposite characters: n=41, i=1, y=13, d_II=6 and S=2. Thus for a prime p≡1 mod 4 it suffices to force

    3 |J_i+J_y| > min(d_I,d_II)

somewhere. The source of the gap is an actual multiplicative action on a **different** cyclic group for every pair, not a random spacing estimate. It does not by itself put any value into the gap. Since |S|≤i+y−2, a pair with d<3(i+y) is already necessary to pass this threshold; the gap is rigidity, not enlargement of the target set.

*Proof.* Take N large congruent to n (II) or n⁻¹ (I) modulo 4iy, as in §8. Then q=(Nd+i+y)/(iy) is a positive multiple of 4, not necessarily less than N. By §8, S≡d mod 4iy holds iff there is a match. At a match S>0, and |S|≤i+y−2<iy always, so a match means exactly S=d.

Use the box (6) with N. If d≥iy, write d=d₀+k iy with 0≤d₀<iy and q=q₀+kN. If d<iy take k=0 and d₀=d. For 0<t<d use (6) with t **not** reduced mod iy: the exponent m may now exceed N. Put f(m)=sin(πm/2) for integer m. We claim

    S = g + Σ_{0<t<d} f(m),                                             (13)

counting every point of the box at each such t for which m is integral. For d<iy this is §5. In general let ι be the imaginary unit. Split the base box 0≤t<iy into 0≤t≤d₀ and the rest, with phase sums A and B of ι^m respectively. Just as in §8, Z=Σ w(m)−(g−1) in this base box with m unreduced, so S=2−g+Re(A+B)+Im(A+B). Reflection gives A=ι^(2−k)·conj(A) and B=ι^(3−k)·conj(B) since the corresponding sums of exponents are q₀+2 and q₀+2+N. Thus the sum of f(m) on the extended box 0≤t≤d is

    Im( Σ_{j=0}^k ι^j A + Σ_{j=0}^{k−1} ι^j B ) = Re(A+B)+Im(A+B).

Indeed, t→t+iy multiplies the phase by ι, and the geometric sum for A is (A+ι·conj(A))/(1−ι), likewise for B. Removing t=0 and d removes exactly 2(g−1) in sine weight, giving (13).

For a=1,…,d−1 take t=−ia mod d in [0,d), b=(qi−1)a mod d, r=(ia+t)/d and s=(yb+t)/d. The identity (qi−1)(qy−1)=1+qNd shows b is nonzero and s integral. Both r and s are in range, and

    m=(qt+a+b)/d=q⌈ia/d⌉−⌊(qi−1)a/d⌋.

This map is injective into the extended box (a is recovered from r,t). It takes g−1 points to t=0, m=1, and all others to the d−g points at 0<t<d, since gcd(i,d)=g. Hence (13) gives

    S = Σ_{a=0}^{d−1} cos(π⌊Va/d⌋/2),        V=1−qi.                    (14)

Indeed sine of the displayed m equals that cosine for a≠0. V is a unit mod 4d congruent to 1 mod 4. For B the square wave +1 on 0≤x<2d and −1 on 2d≤x<4d, the right side is

    (1/4) Σ_{x mod 4d} B(x) B(Vx).

Group x=a+jd, j=0,1,2,3 to see this. V=1 mod 4d iff d/g divides q/4. At V≡1 the correlation gives S=d. Otherwise the bound below excludes S=d.

**Bound off identity.** At d<15 the finite check `scripts/z115_ladic_gap.py` enumerates all V≡1 mod 4 with 1<V<4d and gcd(V,d)=1 using just the square wave. Assume d≥15, and let v be the least absolute value of V mod 4d. Then v≥3. Translation by t changes B at 2‖t‖ places, where ‖ ‖ denotes least absolute residue mod 4d. Comparing B with whichever of ±B(V·) is closer, the Hamming triangle inequality gives

    ‖Vt‖−‖t‖ ≤ 2(d−|S|).

For 5≤v≤d choose t nearest to 2d/v. This gives |S|≤v/4+d/v+1/4≤d/3 by convexity and the two endpoints. For v≥d use t=1,2: max(v−1,4d−2v−2)≥(4d−4)/3, so |S|≤(d+2)/3. By S≡d mod 2 this suffices except possibly at equality when d≡1 mod 3 and v=(4d−1)/3. Then 3V≡−1 mod 4d and one may replace V by its inverse −3 in the correlation. That leaves only V=−3, also the case v=3. Formula (14) gives S=1−#{a: d/3<a<2d/3}, which suffices since 3∤d. ∎

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z115_ladic_gap.py | diff -u data/z115/ladic/gap.txt -
```

## 10. The positive threshold and the forced secondary value (PROVED: d≥200 by lattice argument, d<200 by 15,954-case enumeration)

**Theorem.** In §9, off a match,

    5S ≤ d+4,      equality iff d≡1 (5) and V≡5 or 5⁻¹ (4d).              (15)

For d≥200 only those two multipliers can have S/d>1/5. For **every** n=24k+1, k≥1, the II pair i=1, y=6k+1 is a nonmatch with

    d=10k+2,      V≡5 mod 4d,      S/d=1/5−2/(5d).

Indeed q=4d−4 works with N=n in §9, by multiplication. Thus even when a value tending to the positive cutoff is supplied uniformly there is a specific missing step — excluding the multiplier 5 does not give a different near-maximizer. The example works at 625 too, where no unit pair of either type can pay. This part is not T1-sensitive: reaching this scale alone cannot supply the input that must fail at squares.

*Proof.* For 2≤d<200, `z115_ladic_gap.py` in §9 enumerates all 15,954 off-identity cases. For d≥200 let Λ={(a,b): Va≡b mod 4d}. Take a shortest nonzero vector in sup norm M. By pigeonhole on [0,⌊2√d⌋]², M≤2√d. We can take a>0, and b≠0 by invertibility. The vector is primitive **in Λ**, so extend it to a basis. Lines parallel to it through lattice points have successive determinants spaced by 4d. There is therefore a point of one such line at ℓ¹ distance ≤2d/M from (0,2d): adjust the coordinate multiplying a coefficient of absolute value M in the determinant. Rounding along the line gives a lattice point (h,k) at distance ≤2d/M+M. Now ‖Vh‖≥2d−|k−2d|. The Hamming inequality of §9 gives

    |S|≤d/M+M/2.

This is strictly below d/5 for 6≤M≤2√d by convexity. For M≤5 write Va=b+4dt. Then gcd(t,a)=1 by primitivity in Λ. Write B₀(x) for the 1-periodic function +1 on [0,1/2), −1 on [1/2,1). The correlation S/d in §9 is within (7a+4|b|)/(4d) of

    (1/a) Σ_{r=0}^{a−1} ∫₀¹ B₀(x) B₀((b x+tr)/a) dx.

Indeed group the grid indices by residue r mod a. The integrand has at most 2+2|b|/a possible interior discontinuity points, and the count in each resulting open interval differs from its scaled length by at most one. Count the endpoints separately, allowing 0 but not 1. This gives the stated error even for b<0. The integral average is zero for a even, and 1/(ab) for a odd: in the latter case summing the second wave yields B₀(b x) almost everywhere, and b too is odd. The correlation of B₀(x) with B₀(b x) integrates to 1/b by splitting at the half-periods. As a≡b mod 4, ab positive and odd must be 1, 5 or ≥9; 1 gives identity and 1/9+55/(4d)<1/5. Thus only ab=5 remains, precisely V=5 or its inverse. For these two, which give the same correlation by permutation, (14) gives

    S=⌈d/5⌉−⌈3d/5⌉+⌈2d/5⌉+d−⌈4d/5⌉.

This proves (15) and the displayed example. ∎

**Trying to turn the secondary value into payment.** Take d=d_II of §9 and N=p (q=(dp+i+y)/(iy) in §9, possibly >p; V mod 4d is unchanged upon replacing N by a congruent larger level mod 4iy). Let a,b be positive and bV≡a mod 4d. Then

    e=(bi+ay)/d,   A=(a(qy−1)+b)/(4d),   B=(b(qi−1)+a)/(4d)

are integers: use (qi−1)(qy−1)≡1 mod 4d and y(qi−1)=dp+i. They satisfy

    4Ai=ap+e,      4By=bp+e,     4(A+B)=q e.

For a=b=1 this is an ordinary tied divisor pair; for 5,1 it gives divisors of **two different integers**. In the forced example the two inputs are (5p+3)/4 and (p+3)/4, e=3. Extracting a hit in the latter is impossible already at p=73, where it is 19 and has no opposite pair of divisor residues mod 3. This retires direct transfer at that same e, not every possible transfer.

## 11. Transferring a nonidentity correlation (PROVED)

**A different use of the gap.** The 5-mode does not generally pay. But there are nonidentity multipliers at one pair that do force an identity **at another pair**. For this, keep the shared factor g; discarding imprimitive pairs at the outset would miss the transfer. Requiring a large specified g is a **stronger** witness condition (g|hD below), not a route to supply by itself.

Take the notation of §§8–9 with i=gu, y=gv, d=g h. Let B(g) be the least positive odd integer not dividing g. Then

    |J_i+J_y|/d > 1/B(g)² + 1/(2g)     ⇒     (u,v) matches.               (16)

The type is the one used to compute d. The threshold tends to zero if g is the lcm of the first k odd integers and k→∞. This is a sufficient test on a restricted set of pairs; the demand on g is real (see below). In particular (16) does **not** make a vanishing-threshold demand on an unrestricted pair.

*Proof.* Write q=4c as in §9, and let t be the denominator of (V−1)/(4d) in lowest terms, V=1−qi. Thus t=h/gcd(h,c) as gcd(u,h)=1. Write 4d=tM and V=1+Mz, where (z,t)=1. In particular 4|M. The square-wave formula (14) has a second evaluation:

    S = [t odd]·d/t² + (2/t) Σ_{1≤j<t/2} ( ((a+M)j mod t) − (aj mod t) ),    (17)

where a is inverse to z mod t (empty sum for t=1).

Indeed, in a residue class x=r mod t, multiplication by V adds the constant Mj mod 4d, j=zr mod t. The idealized contribution to S of that class under uniform continuous translation of the M-point grid is (M/4)(1−4 min(j/t,1−j/t)); summing this triangle wave gives the first term. For 0<j<t/2 the actual count in the first half that moves out of it is the number of grid points (k+r/t)/M in [1/2−j/t,1/2), namely ⌊(Mj+r)/t⌋. Here M is even and Mj+r is not 0 mod t, since it is Vr mod t. The opposite half has the same count. Thus the correction in S is Mj/t−⌊(Mj+r)/t⌋. The class for t−j gives the same correction by reflection; neither wave meets a discontinuity there since V is a unit. The shift at j=0 or j=t/2 needs no correction. This proves (17).

Both multipliers a,a+M are units mod t. The two lists of remainders in (17) are systems of representatives of the nontrivial pairs ±j, omitting 0 and t/2. With k=⌊(t−1)/2⌋ their sums differ by at most k(t−k−1), by taking all the larger or all the smaller representatives. Thus

    | S/d − [t odd]/t² | ≤ (t−1)²/(2td) < t/(2d) ≤ 1/(2g).

Under (16) we must have t odd, t<B(g), so t|g. Hence h|cg. Now Nh+u+v=4cg uv, so h divides u+v and N+(u+v)/h is divisible by 4uv. The choice of N in §9 gives (II) or (I) at the **primitive** pair. ∎

**Example and limits.** At p=337, i=15, y=255, d_II=90 and S=10. Here B(15)=7, t=3 and the ratio 1/9 passes (16). This is not a match at (15,255), but (1,17) pays: 337+3=4·5·17. Conversely, for a successful transfer at n with e=(u+v)/h, write D=(n+e)/(4uv) or D=(ne+1)/(4uv) according to type. Necessarily g|hD, by reducing Nh+u+v=4cg uv back to the original level modulo 4g uv (and multiplying by n in case I). So large g requires a large factor in a particular part of a witness, not just large n. No general supply is proved. `z115_ladic_projection.py` checks (17) directly at 9,165 multipliers and tests (16) on seven prime boxes (EVIDENCE; at g=15 and u,v≤32 only two of those boxes have a hit).

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z115_ladic_projection.py | diff -u data/z115/ladic/projection.txt -
```

## 12. Removing the dilation restriction by a quadratic average (PROVED as an identity)

**Goal.** Avoid raising the correlation to powers ≫log p to separate the identity. Instead, can a quadratic statistic see just the matches, at polynomial-size levels, with negligible total leakage from misses? Yes, with Möbius subtraction. The estimate below is uniform in the pair. It removes the extra divisibility of §11 by allowing *all lifts* of its level, not by manufacturing extra divisors at p. The result is a detector; positivity after subtraction has **not** been forced.

Fix coprime u,v with uv prime to p, and put M=4uv. For Type II take n=p, for I take n an inverse of p mod M, positive. Thus in either case n≡1 mod 4, and the event of interest at this pair is

    some e|u+v has M|n+e.                                              (18)

For odd N use the regularization

    J°_j(N) = −Σ_{1≤k<j} sgn sin(πNk/(2j)),       sgn(0)=0.

It agrees with §6 on unit pairs. For each g≥1 use levels N_r=n+Mr with 0≤r<g. Sum over 1≤h≤Mg subject to N_r h+u+v≡0 mod Mg:

    A_g = Σ_{r,h} ((J°_{gu}(N_r)+J°_{gv}(N_r))/(gh))².                (19)

The congruence in this sum has **no condition** h|u+v, and the Hardy values in the numerator depend on r, not h. If (18) holds then A_g≥1 for every g, by choosing h=(u+v)/e and N_r+e divisible by Mg. The proof below also explains the use of nonunit levels in this assertion.

**Quadratic projector.** For H≥1 and a power of two L≥1 (L here denotes a dilation, not the numerator), let

    P(H,L) = Σ_{m≤H} Σ_{a|m} μ(m/a) A_{aL}.

Then, with absolute implied constants except for ε,

    P(H,L) = 1_{(18)} Σ_{odd t | (u+v)/e} φ(t)/t⁴
             + O_ε(H^{−2+ε} + H log(2L)/L).                            (20)

The main term is read as zero on a miss. Recall e is unique. In particular with H=p⁴ and L the first power of two ≥p¹², the error is O(p⁻³) even **summed** over both types and all coprime unit pairs up to height p² (take ε=1/4). Use the least positive n for Type I; the levels are polynomial-size. These boxes contain all necessary primitive pairs: for II see §8. For I write 4Duv=pe+1 with u≤v and h=(u+v)/e. Then u≤p/2 from 4uv≤2pv+1, and v=(pu+h)/(4Dhu−p)≤p² by splitting h≤p and h>p. Thus a lower bound 1/2 for the summed projector is equivalent to ES(p) for large primes by §8 (B3). No such bound follows from (20). In particular (20) at the unit-pair zeros, e.g. 625 for both types, has zero main term, not a positive mean-square contribution.

**Regularization proof.** Write N=N_r, c=(Nh+u+v)/(Mg), d=gh, i=gu, y=gv, V=1−4ci. The numerator in (19) is still the correlation in (14). Here are details about the potentially nonunit indices. Let R=gcd(g,N), i′=i/R, y′=y/R, n′=N/R. Then n′ is prime to i′y′, and n′d+i′+y′=4Rc i′y′, with V unchanged. Also gcd(i′,d)=g/R since gcd(u,h)=1 and R is prime to u. Formula (14) applies for n′≡1 mod 4: the extended box argument works for any d>0 with that divisibility, even beyond one period. The sine sum at (i,N) is the same as at (i′,n′) since R≡1 mod 4 and its summand has full periods of length 4i′ summing to zero. Similarly for y.

If n′≡3 mod 4, R≡3 mod 4 too. Now J°_i(N)=1−J_{i′}(−n′) by completing the last 3i′ terms to a period (reflection changes the sign, and the term at i′ for n′ has sign −1). Use §9 at argument −n′, shifted to a large positive representative mod 4i′y′, and at d′=4k i′y′−d>0. To check the sign, write (13) with **inclusive** endpoints, i.e. S=2−g′+Σ_{0≤t≤d′} f(m), g′=g/R. The sine sum over the full 4k periods of the box is zero since the exponents rotate by quarter turns. The complementary range d′<t<4k i′y′, read backwards, is exactly the range 0<t<d for argument n′, modulo 4 in the exponents. Thus 2−S is g′ plus that interior sum, as needed for (14) at n′. This proves the claimed correlation in all cases. For the lift on (18) above, h|c, hence V≡1 mod 4d and this term is 1.

**Local multiplicity and proof of (20).** As in §11 put t=h/gcd(h,c); (17) approximates each unsquared ratio by [t odd]/t² with error ≤1/(2g). At a given t we must have

    E=(u+v)t/h a positive divisor of u+v,     nt+E≡0 mod M.

Indeed h/t divides c and hence u+v. There is at most one E, since u+v<M. In its absence define W_g(t)=0. Otherwise put D=(nt+E)/M and

    W_g(t)=#{0≤r<g : g|D+rt, gcd(t,(D+rt)/g)=1}.

This counts exactly the summands of order t when h=(u+v)t/E≤Mg, by substituting c=(h/t)(D+rt)/g. In particular W_g(t)≤min(g,t), and the height cutoff is automatic for t≤g. Removing it in the sum of [t odd]/t⁴ costs O(g⁻²). The number of original summands is ≤Σ_r gcd(N_r,g)≤g τ(g), by counting r with N_r divisible by each divisor of g (divisors not prime to M cannot occur). Thus

    A_g = Σ_{t odd} W_g(t)/t⁴ + O((τ(g)+log(2g))/g).

The cross error uses Σ_{t≥1} min(g,t)/t² ≪ log(2g). On Möbius subtraction, the errors sum to O(H log(2L)/L) by τ(aL)≤τ(a)τ(L) and convergence of Σ τ(a)/a².

Equivalently W_g counts solutions of g z≡D mod t with z a unit mod t. Hence it depends on g only via gcd(g,t) (unit multiplication acts transitively on a gcd class). In particular for odd t, W_{aL}(t)=W_a(t), and the Möbius difference at m vanishes unless m|t: if a prime exponent in m exceeds that in t the last two values cancel. Summed over all m|t the differences give W_t(t). Truncation at H costs at most

    Σ_{t>H} τ(t)²/t³ ≪_ε H^{−2+ε}.

Finally W_t(t) equals φ(t) if E exists and t|D, zero otherwise. The former requires t|E, say E=t e, and M|n+e. Conversely such E exists precisely on (18) with t|(u+v)/e. This gives (20). ∎

**Replay (EVIDENCE).** Direct checks include 175 nonunit summands and small exact signed projections; these need not be positive at finite parameters (−0.014… at 73 and (1,2), −0.0036… at 625 and (1,8)), even though each A_g is nonnegative. The only lower bound from taking a single selected summand above presupposes a known match. To get ES from this route requires estimating the aggregate before the mode decomposition, not just evaluating the limiting character projection.

```
ulimit -v 900000
timeout 60 uv run --offline --no-project python -B scripts/z115_ladic_projector.py | diff -u data/z115/ladic/projector.txt -
```

## 13. Testing an independent evaluation (PROVED for this expansion)

In the aggregate of §12 (parameters H=p⁴, L≈p¹²), first impose the base congruence nh+s≡0 mod M exactly, s=u+v. Expand **only** the remaining divisibility in (19) as

    (1/g) Σ_{b mod g} exp(2πi b ((nh+s)/M+rh)/g).

Even retaining p^{3−η} arbitrary frequencies per cell (any fixed η>0) gives o(1) total, after taking absolute values of individual frequency contributions. Choices may vary by pair, type, g and even h. In particular neither the zero mode nor a polylogarithmic collection of specially chosen modes gives an independent diagonal main term. This is a limitation of that expansion at those parameters, **not** of a full coherent sum or another normalization.

*Proof.* Write S_r for the sum of the two J° in (19). We have

    Σ_{r<g} S_r² ≪ g² M s τ(g)² log²(2guv).                           (21)

Indeed expand the sine sign for J°_{gu} on the cyclic group of order 4gu. The normalized Fourier coefficients at nonzero frequencies k in the centered interval are O(1/|k|), by bounded variation, and the constant is zero. For harmonic k the squared norm over r of the inner sum over 1≤j<gu is ≤g²u² gcd(kv,g): on expanding the square the r sum requires j≡j′ mod g/gcd(kv,g). Thus by the triangle inequality the norm of J°_{gu} is

    ≪ gu √gcd(v,g) Σ_{1≤k≤2gu} √gcd(k,g)/k
    ≪ gu √v τ(g) log(2gu).

For the last inequality sum √a over a|k,g and interchange. Use also the swapped estimate to get (21).

The cost per retained frequency and h is at most (21) divided by g³h². We claim that over u≤v≤p² and h≤Mg with the base congruence,

    Σ M s / h² ≪_ε p^{5+ε}.                                            (22)

All variables are polynomial in p (in particular h≪p²⁰), so divisor counts cost O_ε(p^ε). For II, 4uv|ph+s implies u≪√(ph) and v|ph+u. For fixed h sum Ms≪p⁴u over these u and choices of v, giving O_ε(p^{5+ε} h). For I, 4uv|ps+h implies u≪p+√h and v|pu+h. When h>p² the same sum is O_ε(p^{4+ε} h). At h≤p² write 4Duv=ps+h, δ=4Du−p=(pu+h)/v≥1. Then u≪p, v≪p²/δ, and u divides δ+p. Thus summing first over u and then δ gives O_ε(p^{5+ε} Σ δ⁻²) for each h. Dividing by h² and absorbing logarithms proves (22).

Consequently even allowing all those modes the absolute bound for the projected sum is

    ≪_ε p^{3−η+5+ε} Σ_{a≤H} ⌊H/a⌋/(aL) ≪_ε p^{−η+ε}.

This proves the assertion. The large dilution is artificial: the tower was introduced to suppress misses without high powers. Concentrating the surviving signal requires reassembling the frequencies; the orthogonality identity itself only returns (19). This is where the independent-evaluation attempt stops. ∎
