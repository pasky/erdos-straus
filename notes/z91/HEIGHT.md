## §0
Result: Ordinary abc forces a simultaneous squarefree law on moving levels at each prescribed prime, compatible with complete two-type failure along polynomially many signed square rays. Label: CONDITIONAL on abc (law); PROVED (ray misses, rel. PNT in fixed progressions)
Scope: No implication to eventual ES; a pointwise way of checking proposed radical contradictions, not a lower bound for solutions.
Review: none
Triage: NULL
STATUS delta: none

# HEIGHT — a simultaneous abc test at one p

## 1. Contrapositive to try

Let p be a hypothetical exceptional prime, hence 1 mod 24 (`notes/z80/ES_JUGULAR.md` §11). At every t≡3 mod 4, both

    A(t)=(p+t)/4,       B(t)=(pt+1)/4

lack divisors u,v with u+v=0 mod t. Here t<p; drop gcd(u,v) so uv divides the relevant integer K, and put h=K/(uv), c=(u+v)/t. The actual triples would be `(K,phcu,phcv)` for A or `(uhc,vhc,pK)` for B (`Z62_INVERSEF.md` §3). Thus there is no payment relaxed to a generated group.

Take e≡3 mod 8 with (e/p)=−1, say e≤p^.16 for large p: multiply the least nonresidue by one of 1,3,5,7 to arrange this (Burgess–Vinogradov, and p in the Mordell classes). For every odd r with t=er²<p, A,B are odd and `(A/p)=−1`, `(B/p)=1`. In particular **some** prime factor of A has negative sign at p, with odd valuation. I tried to force a violation of abc by showing that all-level failure would require repeated prime factors along this ray. An isolated negative sign need not be paid. The proposed stronger step was that failure at *all* r would entail a squarefree deficit even with e moving. Here is exactly the deficit one would need, and a stress test.

## 2. A fixed-object abc inequality applied twice

**Lemma (CONDITIONAL on ordinary abc).** For fixed distinct nonzero rationals z₁,…,zₖ write Fᵢ(X,Y)=bᵢX−aᵢY for zᵢ=aᵢ/bᵢ in lowest terms. For coprime integers X,Y with XY∏Fᵢ≠0 and M=max(|X|,|Y|),

    Σ log(|Fᵢ|/rad Fᵢ) ≤ (2+ε) log M + O_{z,ε}(1).

Indeed the abc inequality on the projective line marked at 0,∞ and these k points gives `log rad(XY∏Fᵢ) ≥ (k−ε) log M − O(1)`. To recall the reduction: start with this finite rational set, affinely normalize its finite extremes to 0,1. Send an interior rational a/(a+b) to 1 by the polynomial `x^a(1−x)^b` divided by its maximum on [0,1]. It sends both endpoints to 0 and has critical values among 0,1,∞. Iterate until the image is in {0,1,∞}. The resulting degree D map has D+2 distinct points over these three values by Riemann–Hurwitz. Apply ordinary abc to its value at X/Y (log height D log M + O(1), from coprime homogeneous coordinates and their fixed resultant). The radical outside the marks is at most O(M^(D−k)): away from fixed bad primes it divides the product of the other distinct homogeneous factors, total degree D−k. Take the abc loss small compared with ε/D. The finitely many remaining preimages of 0,1,∞ give only bounded heights. Now XY costs at most 2 log M and each |Fᵢ|≤O(M). This proves the lemma; no uniformity in k or z is assumed.

**Theorem (CONDITIONAL on abc).** Fix η>0. Uniformly for the p,e above and `p^η≤H`, `eH²<p`, on odd r≤H the proportion with A(er²), B(er²) **both squarefree** is

    ∏_{ℓ odd prime} (1−ρ(ℓ)/ℓ²) + o_η(1),
    ρ(ℓ)=#{s mod ℓ² : ℓ² | (p+es²) or ℓ² | (pes²+1)}.

This is squarefreeness of each, not necessarily coprimality. Each ρ≤4 by lifting simple roots (no solutions when ℓ|pe). The product is bounded below by the absolute positive product with all ρ replaced by 4.

*Large-square proof.* Set δ=η/2. For each odd m≤H and **fixed** odd j≤J the first and second expressions at r=jm are the linear forms

    X+j²Y at (p,em²),     j²X+Y at (pem²,1).

In each application all marked points are independent of p,e,m; both heights ≤p². The lemma (ε=1) implies that for each m, at most 12/δ indices j give a multiple of ℓ² for any prime ℓ>p^δ in either form, once p is large depending on J,δ. A square costs at least δ log p. Write E for the exceptional odd r≤H with such a square. Counting factorizations r=jm gives

    Σ_{r∈E} #{odd j≤J : j|r} ≤ (12/δ)H.

For arbitrary fixed L the fraction of odd r with fewer than L such divisors tends to zero in the iterated limit H→∞ then J→∞. Just count odd prime divisors ≤J: by CRT their limiting mean is Σ1/ℓ→∞ and variance ≤mean. Thus limsup |E|/H ≤12/(δL), then let L→∞. This multiplicity argument is about a *loss forced by a square*, not a claim that many divisors imply a small radical. For fixed Z and Z<ℓ≤p^δ the elementary union bound costs `O(H/Z + p^δ)`. For ℓ≤Z use CRT on the odd integers and then let Z grow. All these estimates retain the prescribed p. ∎

In particular abc gives a valuation-one negative prime of A in a positive proportion of the levels. The exact contrapositive is stronger: a fixed discrepancy from the displayed **local** density on any such sequence of rays would violate abc. A single prime, or even an unbounded sequence with vanishing discrepancy, need not do so. No claim that ES failure implies this discrepancy.

## 3. Early kill and falsifiers

Replay from root (one SymPy integer-factorization engine; each hit checked by clearing denominators; no independent replay):

```
(ulimit -v 1200000; timeout 60 uv run --offline --no-project --with sympy python -B scripts/z91_height.py >data/z91/height/screen.txt)
```

Took the first e<500 as above, Jacobi for composites, r odd coprime to n, er²<n, r≤19 except r≤2001 for the 14 F4 zeros (there the cap never binds). `sf` means both squarefree. `hits` counts levels paying at least one of the two exact prices. EVIDENCE only.

|Screen (`data/z58/screens`)|Outcome|
|---|---|
|F1 odd squares|No negative seed by Jacobi; checked m² for odd 3≤m≤101. The sign is essential.|
|F2 12 R₈ zeros|87 sf in 120 levels, 14 sf hits for 4. At 10868474401 all 10 are sf, no hit. No even normalized level or 8/n inference: 131 is outside n≡1 (4), 241 tested for 4 only.|
|F3 285 composite zeros|1,450 sf in 1,718 eligible levels with 85 sf hits. The positive formulas still work but primality is assumed in the theorem.|
|F4 14 prime zeros|711 sf in 1,114 levels, **only two sf hits**. At 1726201, e=19, 122/151 sf and *neither* family hits on any r in range. Extra 38 G-star controls and 3361,5101441 in output. These are not ES failures.|

**Assessment / checklist.** B1: fixed menus can be mimicked (`Z62_INVERSE` Prop 4, `notes/z86/PAYMENT.md` A); the theorem ranges over a power of p instead. B2: the still-unpaid price is opposite actual divisors mod er². B3–4: no inference from the number of tested levels or available factors to a winner (`CONDITIONAL_ES.md` §§0,2,5,7). B5–6: signed seed, no averages over p. In contrast with `notes/z78/R17_ENDPOINT.md` the bad event to rule out is a miss, not a deep hit. The tests kill an unconditional finite implication from simultaneous squarefreeness along one ray to payment there, not a large-p one. The next issue is whether the contrapositive can use *linked* levels in a way that changes the cost of the missing class rather than just providing squarefree factors.

## 4. Asymptotic kill: many entire signed rays can be silent

**Proposition (PROVED, elementary counting and PNT in fixed progressions).** For every large X choose ⌊X^.04⌋ distinct primes ℓ≡3 mod 8 in [X^.15,2X^.15]. For a relative density 1 of primes X<p≤2X with `p≡1 (840)` and `(11/p)=−1`, **every** e in the list of all ℓ,33ℓ has both A and B prices unpaid at **all** odd r with er²<p. At each such p exactly one e in each pair has `(e/p)=−1`; these selected e are squarefree, ≡3 mod 8 and ≤p^.16 eventually. So on abc the law in §2 holds simultaneously at this same p on all these silent signed rays, e.g. up to H=p^.4. This uses averaging over inputs to **refute** a proposed payment criterion, never to recover a solution at one prescribed input.

*Proof.* For a specified e in the list we count all inputs in the dyadic range admitting a hit, even dropping primality. For A sort u≤v, write v=ct−u≥ct/2. Then uch≪X/t and each u,c,h,t determines the input. Summing the elementary triple count over t=er² gives `≪X(log X)²/e`.

For B the same ordering gives uch≪X. Also `t | 4u²h+1` since `4uvh=pt+1`. First impose **only** `e | 4u²h+1`. In dyadic boxes u≈U, h≈W the number of such pairs is

    ≪ UW/e + min(U,W).

Indeed one way fixes h and solves for u with at most eight roots (e is odd, squarefree with at most three prime factors); the other fixes u and solves for h with one root. Nonunits yield none. For each pair, t has at most X^o(1) options by the divisor bound, and c≪X/(UW); these choices determine p. Since U²W≫e in nonempty boxes, max(U,W)≫e^(1/3). Thus there are at most `X^(1+o(1)) e^(−1/3)` inputs after summing boxes. The union over both lists costs `≪X^(.99+o(1))`. The progression conditions have ≫X/log X primes, and `(33/p)=−1`. ∎

**Limit.** This does not impose any absence at unrelated levels and in particular does not control the *least* signed seed. It kills the step “a full ray of misses, or even polynomially many, forces a radical deficit” in the generality of §2. To exploit abc one needs a different inverse implication using overlap with the rest of the levels. No route yet from all-level failure to such a deficit.
