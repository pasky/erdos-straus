# LADIC — Eisenstein periods and an extremal cyclotomic trace

## 0. Status

Result: Type II at p≡1 (4) is equivalent to equality somewhere in a cyclotomic trace inequality (§5); a crossed symbol with Merel cusp obstruction reads the existing five-slice record test (§§1–3).
Label: PROVED (relative to the elementary modular/continued-fraction inputs below); EVIDENCE for the finite probes.
Scope: A selector and a prescribed central value, not yet a value forced **on short loops**. No forcing of equality, hence no proof of Type II, ES or eventual ES.
Review: cross-model RLADIC ACCEPT-WITH-FIXES through §4 (4fff055df; wording fixes applied); §5 pending.
Triage: NULL
STATUS delta: none

The distinction is important. At a fixed prime level two abelian characters can be lifted *together*. The derivative of the lift need not be a homomorphism, and the ambiguity in that derivative is large. We give an actual formula, not just existence by group cohomology. On the other hand it is linear on a higher cover. Our way out of the real-period cap of `notes/z114/EISEN.md` §13 is **not** to claim a better real LP functional: we work instead on the canonical loops of §§1–2 there, and count equality places of the crossed symbol. We use `DEDEKIND_ES.md` §4 and `notes/z110/FREE.md` §1 (Records) for the existing decoder.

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
