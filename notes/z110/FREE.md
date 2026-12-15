## §0

Result: At **each fixed** prime least quadratic nonresidue q≥11 there are soluble primes at which even the least **positive rational height** of a negative HJ word of length ≤3 exceeds exp((log p)^κ), for each κ<1/3. Label: PROVED rel. the §1 inputs (including the small-q integer check in §2).
Scope: Lower bound infinitely often, not an obstruction to ES or even to existence of a short negative word at those primes. Also applies to simultaneous record splices as specified in §6.
Review: cross-model R1 ACCEPT at `de465d5c6`, `data/z110/xreview/REVIEW_FREE.md` for coverage; W1–W6 clarifications incorporated afterwards.
Triage: RECORD (repository comparison); BARRIER-SCOPED for splices.
STATUS delta: §1D witness sizes: sharpen the z79 A_min infinitely-often clause to “For each fixed prime least nonresidue q≥11 and fixed κ<1/3, infinitely many primes p≡1 (840) have least max(U,V) of a positive rational slope U/V mod p giving a negative HJ word of length ≤3 finite and >exp((log p)^κ) (z110 FREE §§1–5, same transfer inputs as z79 WILD_ES §9, computer-assisted).” Retain z79's prescribed-endpoint result. No external priority claim.

# Negative slopes from many seeds

## 1. Statement and target

For odd prime p write χ for the Legendre symbol there. Put

    J(p) = min max(U,V),    U,V>0,  a≡U/V (p),  0<a<p,  χ(a)=−1,  r(p/a)≤3,

where V is a unit mod p, r is Hirzebruch–Jung length (ceiling Euclidean algorithm), and an empty minimum is infinity. Only **positive** rationals count here. By `DEDEKIND_ES.md` Thm 4.5, Cor. 4.6 at p≡1 (8), finiteness suffices for ES. It is not known here that every such prime has finite J.

**Theorem.** Fix any prime q≥11 and any 0<κ<1/3. For infinitely many primes p≡1 (840) with least positive quadratic nonresidue **q**,

    exp((log p)^κ) < J(p) < ∞.

Indeed we can impose a negative interior length-three word. In contrast, the bound in `notes/z86/WILD.md` §4A was qualitative and required q=73 or q≥83; `notes/z79/WILD_ES.md` §9 gives the exponent for the least ordinary good denominator without fixing q. A large ordinary denominator does not preclude a small ratio. The proof here uses **neither** full seven-chart sterility **nor** a shift of the least nonresidue to a large scale. It works by fixing *all* small-prime digits, which requires new estimates even for the first moment on the remaining digits.

Inputs beyond elementary arithmetic and reciprocity: the finite check below; the low-level avoidance minorant and prime transfer in `notes/z79/WILD_ES.md` §§9.2–3 (unrefereed; for the subsequence use the Montgomery density, Landau–Page, Dirichlet zero-free region, smoothed explicit formula, Page–Landau bound, Bertrand and fixed-modulus PNT inputs there). Alternatively use its transfer relative to Gallagher (G). The HJ-to-ES implication uses `DEDEKIND_ES.md`, not needed to prove the height bound.

**Records.** The successive record minima y=ax mod p as x runs from 1 to p−1 are the pairs in the recursion starting at (0,p),(1,a), appending c times the current pair minus the previous one, with c the ceiling of the previous ordinate divided by the current one. Omit the endpoints on the axes. Indeed consecutive pairs form a basis of the lattice y≡ax, since their determinant is −p. They run in order of decreasing slope to (p,0), by the Euclidean algorithm, with abscissae strictly increasing and ordinates strictly decreasing. A nonzero lattice point between two successive rays is a nonnegative integral combination of their generators, hence dominated coordinatewise by a generator. This gives exactly the records, in number r(p/a). Any reduced (V,U) as in J with UV<p is one of them: a distinct smaller point off its ray would force a nonzero determinant of absolute value <p; on the ray use primitivity.

Take a large prime T≡7 (8), L=log T. We forbid the following unit residue classes for 2≤m<T (each description counts as an atom), keeping only residues h with Jacobi symbol `(h/m_odd)=−1` on the odd part:

    D:   h=−u mod m,  u | m+1,  u>0;
    P:   h=−x−y mod m,  x,y>0,  xy=m,  (x,y)=1.

At p≡1 (8), p>2T, this excludes every slope in J with max(U,V)<√T. Indeed reduce the fraction. If V=1 then a=U; length two gives U|p+1, and length three gives U=tu−1 and p+u=vU by the recursion. These give D. Likewise for U=1 by reflection across the diagonal (inverse slope). Otherwise (V,U) is the only interior record between (1,a) and (a*,1), where a* is the inverse representative. Then a=tU−1, p=Va−U, hence P. The sign of m is negative by χ(UV)=χ(a) and equals the atom sign by reciprocity. Length one has positive sign.

## 2. A small-prime line for just these atoms

In the profinite units take π=1 off q, with π_q a nonsquare unit. The set of π_q avoiding all D and P, at **all** m, has positive Haar measure, normalized on units. This is not a claim for all ET classes.

Indeed at a match q must occur in m to odd exponent a by the sign. Write Q=q^a, m=QM. For D both u and (m+1)/u are −1 mod M, say kM−1 and lM−1. For P after exchange x=QA, y=B with AB=M; necessarily A|B+1 and B|QA+1. Write B=kA−1; then (QA+1)/B=lA−1 since it is −1 mod A. Consequently for either match there exist positive integers k,l,D₀ with q∤D₀ and

    klD₀−k−l=Q,    π_q≡1−kD₀ mod Q.                             (1)

For P it is D₀=A, **not** M=AB; for example A=Q+2 and B=Q+1 allow M=(Q+1)(Q+2) in the two divisibilities (independently of the sign filter). Count both k and l as possible first letters. For fixed Q the number of such classes is ≤2∑_{k≤1+√(Q+1)} τ(Q+k), since on ordering k≤l one has (k−1)(l−1)≤Q+1 and l|Q+k. For Q≥121 this is ≤3√Q(log Q+4): count divisors through √(Q+k)≤√Q+1, at most (√Q+2)/d+1 multiples per d, and use the harmonic bound. Thus the tail from odd a onward, multiplied by q−1, is at most

    3 q^(1−a/2) g (a log q + 4 + 2g log q/q),    g=q/(q−1).

At q≥10000 even the tail from 1 has mass <1/2 by substitution and monotonicity after division by q−1. For smaller primes the following exact calculation removes (1) at level 1, then if needed at levels 3 and 5, subtracting counts above still available level-one residues (overlaps may be subtracted twice). It uses bit length for the upper log bound and floor square root for a lower square root bound.

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z110_free_profile.py)
primes 1225 depths [(1, 1217), (3, 6), (5, 2)] minimum bound, q (Fraction(166, 12167), 47)
```

This completes the proof of positive measure (one exact engine; independent cross-lab enumeration of classes, with a different tail estimate, for all 1225 primes, plus sampled direct D/P checks per §0). Below choose π_q randomly from that avoiding set with normalized restricted measure. Any single prescribed unit residue mod Q has probability O_q(1/Q), including Q=1. We do **not** assume independence across different a.

## 3. Pinning and two weighted counting facts

Fix 0<ε<1/20. Put

    Y=L^(2+ε),   H=exp((log L)^3),   δ=ε/100,   β=1+L^(−δ).

Take T large enough that q≤Y. Pin the full π digits at every prime ≤Y to depth floor(L/log prime). The log of the fixed modulus is ≤Y L. Remaining prime coordinates are independent uniform unit digits. Every surviving atom still involves a prime >Y by §2. For each atom let m=Q M n, Q the exact q-part, M the rest of the Y-smooth part, n the Y-rough part. Its conditional probability if still live is 1/φ(n). Here and below n/φ(n)≪1 by ∑_{ℓ|n}1/ℓ≤L/(Y log Y). The weighted mass of the atom is β^ω(n)/φ(n), and its load at each ℓ|n is this same weight. We need some choice with total mass S≤L^(2+ε) and **each** load ≤η=(3/4)log β.

The other pinned primes give these parameterizations (we may overcount in upper bounds):

* D: u=kM−1 and (m+1)/u=lM−1, hence F=klM−k−l=Qn≥1. In particular F≥klM/6: for M≥2 check the maximal (1/k+1/l)/M below 1; for M=1 use 1/2+1/3. Thus unweighted mass ≪Q/(klM). For each fixed Q and π_q **both** k,l are prescribed mod Q by u and its inverse. Each actual atom has only one Q, determined by F.
* P: x=A s, y=B r, AB=M, sr=Qn. Then B|As+1 and A|Br+1, with (A,B)=1. Unweighted mass ≪Q/(sr). If Q>1 it divides exactly one of s,r; the other is prescribed mod Q by the atom (since p≡−As−Br mod Q). Thus after selecting one of two orientations **both** s,r are prescribed mod Q. Again each actual tuple determines Q.

When taking expectations the Q in the mass bounds cancels by §2. In particular no penalty proportional to the *number* of powers is needed for expected mass bounds ignoring Q. All variables are ≤2T. Write W(Z) for any bound O((1+log Z)^C) with an absolute constant C, allowed to increase. Thus W(H)=L^o(1).

### 3.1 An elementary small-box estimate

For variables at most Z≥2 we have the following bounds for any prime power d≥2, with no smoothness required:

    ∑ 1/(klM) ≪ W(Z) d^(−1/10)   for d|F, F>0;
    ∑ 1/(sr)  ≪ W(Z) d^(−1/10)   for P divisibilities, d|r, (d,A)=1.      (2)

The second holds also after swapping the two sides. Its (d,A)=1 is automatic from d|r and A|Br+1. To see the first bound, a largest variable is ≥d^(1/3). If this is k or l then the congruence fixes it mod d, since (lM−1,l)=1 and similarly for k. If it is M, either (kl,d)≤√d and M is fixed modulo ≥√d, or k or l contains a power of the underlying prime >d^(1/4). Use the harmonic sum on a progression of spacing h starting at ≥b, bounded by 1/b+(1+log Z)/h, or sum multiples of that prime power.

For P first take s≥B/d^(.1). Summing s in its progression costs ≪(d^(.1)+log Z)/B. At fixed B,r there are ≤τ(Br+1) choices of A. With z=Br, the remaining sum is bounded by

    ∑_{z≤Z²,d|z} τ(z)τ(z+1)/z ≪ W(Z) / √d.                      (3)

Use Cauchy with ∑_{d|z}1/z and the fixed divisor moments of z,z+1 under harmonic weight. Throughout, these moments are ≤W(Z) by Euler products (the shift uses 1/z≤2/(z+1)). Without a divisibility constraint, the same argument gives the unweighted P bound W(Z) on the whole box: either s≥B/3 or r≥A/3 since AB|As+Br+1 (if both fail, A,B>3).

In the remaining case s<B/d^(.1), put j=(As+1)/B and t=(r+j)/A; t is integral since Bj≡1 mod A and Br≡−1 mod A. Then j≤2A/d^(.1), r≥tA/2 for large d (bounded d use the preceding whole-box estimate). Given s,j,t, we have

    As≡−1 mod j,   tA≡j mod d,   h=(t,d)=(j,d).

Here (A,d)=1 is used. If h>d^(.25) the t harmonic sum saves d^(.25), and the sum over A in its first progression costs ≪W(Z)/j. Otherwise the combined spacing is at least j d/h²≥j√d. Since A≥j d^(.1)/2 the A sum now saves d^(.1) compared with W(Z)/j. The weights are ≪1/(stA); B and r are determined, and j,t≤2Z². This proves (2).

### 3.2 Discarding tails in expectation

We can discard atoms with any of M>H, Q>H, ω(n)>L^δ at expected **weighted** cost O_{q,J}(L^(−J)) for any fixed J. Here are details so that the later estimates can use constant weights.

First take γ=1+L^(−δ/2) and α=1/log Y. In the expected sums after cancellation of Q, even weighting by γ^ω(n) M^α costs at most W(2T). To check D, in dyadic boxes of largest scale X, sum in a largest variable the extra factor 2^ω(F). After removing the content of this linear polynomial, its positive values w≤X³ (take X the upper endpoint) satisfy

    2^ω(w) ≪ ∑_{v|w, v≤X} 8^ω(v).

Indeed all subset products of the smallest floor(ω(w)/3) distinct primes are ≤X. Each v tests at most one progression mod v for a primitive linear polynomial; summing with harmonic weight in this box costs W(2T). The content is 1 for k or l and divides (k,l)² for M; its 2^ω factor can be paid by τ(k) in the latter case. To retain M^α when M is largest, apply Cauchy in the whole sum: the same divisor argument works with 4^ω(F) by replacing 8 by 64 and squaring the content bound, while ∑_{M smooth} M^(2α)/M≤W(Y) by the Euler product (for large Y, ℓ^(2α)≤e² at ℓ≤Y and α→0). Other variables cost harmonic sums. This proves the claimed D bound.

For P, order so r≥A/3. On r≤A², γ^ω(r)≤A^α for large T. For r>A², summing γ^ω(r)≤τ(r) with weight 1/r in the progression r≡−1/B mod A costs ≪W(2T)/A: in a dyadic block of scale R sum divisors up to √(2R), counting O(R/(Av)+1) per divisor v as r is coprime to A. This pays for the 1/A also available from the unweighted r sum on [A/3,A²]. With z=As and B|z+1 we are left with at most W(2T) times

    ∑_{z≤4T²} τ(z)² τ(z+1) [z_Y (z+1)_Y]^(2α) / z,

where the subscript means Y-smooth part. This costs W(2T) by Cauchy and Euler products: at every fixed moment the Euler factors at ℓ≤Y are 1+O(1/ℓ) with a moment-dependent constant (ℓ^α≤e and α→0). This finishes the weighted bound. Consequently M>H or ω(n)>L^δ is negligible by H^(-α) or (β/γ)^(L^δ). After excluding the latter, β^ω(n)≤e. Now sum (2) at Z=2T over q-powers Q>H (with d=Q, using Q|s or Q|r in P). These too are negligible. A discarded mass bounds each of its individual prime loads, without summing over primes.

## 4. Simultaneous late loads

Keep M,Q≤H and ω(n)≤L^δ. In expectation the remaining total mass is ≪_q L² W(H). For D sum the harmonic weights directly, using M≤H. For P take r≥A/3, sum it at cost ≪L/A and use

    ∑_{A,B≤H, s≤2T, B|As+1} 1/(As) ≪ L W(H).                   (4)

For s≥B sum in its progression (impose (A,B)=1, automatic here), at cost O(L/B). For s<B use z=As≤H² and the unrestricted version of (3).

Fix any prime ℓ>Y and bound its load. Except for the last, explicitly aggregated, bound, estimates are **deterministic** in π_q. There are O(1+log H) powers Q≤H; this is included in W(H).

* D requires ℓ|F. If k≥Qℓ, sum k in its one class mod Qℓ, using the prescribed residue mod Q and the linear test mod ℓ. With the Q weight this gives ≪L² W(H)/ℓ. The same holds for l≥Qℓ.
* P: say ℓ|s. For s≥B Qℓ, sum s in its class mod B Qℓ. After restoring the Q weight, use (4) with r,B,A in place of s,A,B, obtaining ≪L² W(H)/ℓ. If instead s<B Qℓ but r≥A Q, sum r in its class mod A Q at cost O(L/(A Q)). The resulting load is ≪L W(Hℓ)/√ℓ by (3) at z=As≤H³ℓ, with at most τ(z+1) choices for B. These progression sums only use necessary conditions.
* All remaining variables are ≤H²ℓ. For Q≤ℓ^(.01), use (2) with d=ℓ, paying the Q factor without cancellation. The load is ≪W(Hℓ) ℓ^(−.09). Together the preceding bounds are o(η) uniformly, since ℓ>Y=L^(2+ε) and δ=ε/100.
* For Q>ℓ^(.01), now **sum over all such ℓ in the small boxes** in expectation. Each tuple has variables ≤H^102 and contributes at most O(log H) incidences by prime divisibility. Cancel Q by expectation, and use (2) with d=Q, ignoring ℓ. This costs at most

      O_q(W(H) ∑_{Q=q^a>Y^(.01)} Q^(−.1)) = O_q(W(H) Y^(−.001)) = o(η).

Thus by Markov, simultaneously S≤L^(2+ε) and all loads ≤η on some pinning: the expected exceptional masses are o(η), and the deterministic load bounds hold for each prime without a union loss. This proves the required interface. In particular, fixing q did not amount to assuming that every fully tested event is false for **arbitrary** square digits at the other primes.

## 5. Transfer

Use `notes/z79/WILD_ES.md` §9.2 on this fixed fibre. Its hypotheses are the independent remaining prime digits, absolute moduli <T, weights β^ω(n)/φ(n) with η=(3/4)log β≤1/4 and the simultaneous load bound. Its proof works verbatim for this β (the inequalities there use only the displayed relationship with η and smallness). In particular the energy inequality uses **absolute** atom moduli: P also has m<T because the height cutoff is √T. No pin leaves a free digit at ℓ≤Y, as the depth covers v_ℓ(m). The number of indexed atoms is O(T²), so using the actual count in its truncation formula changes no order of magnitude. We obtain a cell minorant of avoidance with positive mean μ, mean absolute value ≤1.03μ and log level ≪L(L+S)≪L^(3+ε). This step imports the relative error, not merely a positive Haar probability.

Append the disjoint congruences p≡−2 mod T and p≡1 mod a prime in (3T,6T), exactly as in §9.3 there. The log of the combined fixed modulus times the level is O(L^(3+ε)). The same clean-scale subsequence transfer in §9.3 therefore yields, along unbounded T, primes p>2T in these classes avoiding every atom with log p≪_ε L^(3+2ε) (use its upper scale with the enlarged exponent). Indeed the character coefficients are bounded by 1.03μ divided by the totient of the fixed modulus and only conductors up to the combined level occur, as there; no special condition on the **values** of fixed digits enters the clean-scale argument. Alternatively its (G) transfer applies at every sufficiently large such T: the cylinder inequality there for a free odd conductor prime uses the same η. No prime-distribution input is used **at** a prescribed p.

Quadratic reciprocity gives the least nonresidue q by the pinned digits. Since (−2/T)=−1, a=T gives χ(a)=−1 and an interior word with outer letters 2,(p+2)/T and middle (T+1)/2. Thus √T≤J(p)≤T; the least ordinary good denominator is T itself by the D exclusions. This does not identify J(p) exactly or address every admissible endpoint class of z79. Taking ε small in terms of κ proves §1.

## 6. Many-seed obstruction and checks

Let 0≤b<κ<1/3 and C≥1 be fixed. Start at **all** slopes represented by positive U/V of height ≤C exp((log p)^b), even without a sign filter. In one parallel round, form a ratio of any two positive record coordinates from any two currently available slopes, reducing modulo p; old slopes and their inverses may be retained. At the §1 primes, to reach a negative length ≤3 slope takes at least

    ((κ−b) log log p − O_C(1))/log 3

rounds, if it is reached. Indeed at current height h with h²<p a reduced (V,U) is a record. Every abscissa x is ≤V or x≡Vy/U for y≤U; symmetrically for y. Thus each coordinate has positive numerator ≤h² and denominator ≤h, and every new ratio has height ≤h³. Iterate until the first crossing of exp((log p)^κ). In the narrower operation taking just one coordinate or its inverse at a time (endpoint projection), replace 3 by 2. This obstruction uses **positive** coordinates, not arbitrary field arithmetic, and leaves open large seeds and longer walks. It does not bound the number of solutions or exclude the five slices. At a fixed p the missing step remains the tied divisibility UV|p+U+V or a boundary hit.

For the proposed greedy version at p=2521 the negative slope 22 has records (1,22),(115,9),(344,5),(573,1); choosing the negative coordinate of either interior record gives 115 or 344, of lengths 4 and 6. There is no strict shortening by this step. As pointed out during review, the argument must also distinguish p≡1 (4): at p=311 there is no negative length ≤3, although the projection is defined. The theorem uses p≡1 (8) in both the activation and the exclusion of atoms.

**Finite checks** (single Python diagnostic engine with direct permutation cross-check for odd n<350, EVIDENCE for method comparisons). `data/z58/screens/`; search denominators a≤20000 by b=(−n mod a), b|a+1, Jacobi (a/n)=−1; no implication at a prescribed larger n.

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z110_free_screens.py)
```

|Screen|Outcome and scope|
|---|---|
|F1 odd squares|No Jacobi-negative unit; checked through 17². No statement about all mixed ES solutions.|
|F2 numerator 8|All 12 R₈ zeros have negative short words. The five-slot implication in `DEDEKIND_ES.md` is for 4 only; 11,17,131,241 pass the negative-word test, not the numerator-8 conclusion.|
|F3 composite zeros|284/285 have a negative short word in the check; 105 does not. 4545 has a negative word (a=41), not a claim about full Type II. Transfer and least-nonresidue assertion are for primes.|
|F4 restricted primes|14/14 (★) and 38/38 restricted zeros have a negative short word, including cases requiring other slots. Both 2521 and 3361 have one at a=29.|

**Decision (Assessment).** Retire bounded-depth positive splicing from the indicated pool. The invariant is silent on signed heights, e.g. −q can have a very long chain with very large positive coordinates. Testing all signed seeds for reachability alone would still require showing where the short negative word comes from.
