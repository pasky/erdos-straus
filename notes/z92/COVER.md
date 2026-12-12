# COVER — two endpoint tests for one prime

## §0
Result: The first negative layer can fail; projected boxes need not lift over arbitrarily long initial segments; joint capacities force endpoints at the two independent-line misses; the numerator-two source has a depth/sign conservation law and a cross-depth exit at 2521. Label: CERTIFIED (§1 example, Python trial division and Euler's criterion, independent SymPy replay in Opus review); PROVED (§1 and §5 algebra, Legendre's criterion; §3 rel. Mertens); CONDITIONAL on Dickson (§2 construction, relative inputs below); PROVED (§§6–11, elementary including quadratic reciprocity); CERTIFIED (§§6–7 tables and §8 inverse at four primes, independent Opus engines as below); EVIDENCE (§5 and §9 computations, §6 fourteen-zero control, §8 modular sieve, §§9–11 pressure tests)
Scope: A stress test for a pointwise proof, not a prime failure of ES, U₇ or the good-word conjecture; no upper height bound for the primes constructed.
Review: cross-model (§§1–4 at e4d858249, `data/z92/xreview/REVIEW_COVER_OPUS.md`, ACCEPT WITH MINOR FIXES, applied; §5 at d3b3ef9d6 `data/z92/xreview/REVIEW_COVER_R1B_OPUS.md`, pass with minor fix, applied); cross-model (§§6–7 at f773be0b7 `data/z92/xreview/REVIEW_COVER_R1C_OPUS.md`, ACCEPT; §8 at 6a11691a4 `data/z92/xreview/REVIEW_COVER_R2_OPUS.md`, ACCEPT); §9 cross-model (`data/z92/xreview/REVIEW_COVER_R2B_OPUS.md`, ACCEPT); §§10–11 cross-model (`data/z92/xreview/REVIEW_COVER_R2C_OPUS.md` at 9459daaae, ACCEPT)
Triage: METHOD-CX
STATUS delta: none

## 1. First obstruction and target

At fixed hard prime p write N(t,s)=tp+s for coprime positive t,s; layer k=ts. A divisor f≡−1 mod 4k gives an integral Type II certificate: b=N/f, d=(f+1)/(4ts), 4stbd=tp+s+b, hence t|s+b, p+(s+b)/t=4sbd. Use denominators sbd, ptbd, ptsd. Such f must have negative Legendre sign at p, by reciprocity: (p/f)=(−st/f)=−1. Every prime factor r with negative sign occurs by layer r−1 at latest (take t=1, s=−p mod r), so the first negative layer occurs strictly below the least nonresidue. It has at least two negative factors with multiplicity in its offending row, since (N/p)=(s/p)=1. This suggests using the *first* such layer and the other orientations at that layer to force an exact hit. The Type I target on the very same row is also available: f≡−p mod 4ts (`EXP_OPEN.md` I-ac). Indeed if fb=tp+s and f=4tsd−j then

    4/p = 1/(sbd) + 1/(ptbd) + j/(ptsd).

Thus j=1 and j=p both work; the sign argument above is for j=1 only.

This fails at 908041 ≡1 mod 840. For k=1,2,3,4 the prime supports, listing p+k before kp+1 and omitting repeats at k=1, are (2,454021); (3,302681),(3,201787); (2,227011),(2,13,52387); (5,181609),(5,97,7489). All have positive sign. At 5 the p+5 support is 2,3,61,827 (positive), but 5p+1=2·3·11·68791 with the last two negative. Its divisor residues mod 5 are 1,2,3, missing −1 even for the unrestricted middle-letter word. Here p≡1 mod 20 so the two f targets coincide. The full p is soluble, e.g. (7,11,11948) gives p=7·11·11948−7−11948 with 4|11948. Thus this test does not use all layers.

## 2. Simultaneous high-resolution test

Try *all* layers; test whether full generation and coverage modulo every substantially smaller divisor can force either an exact −1 or a hit somewhere nearby. The relevant ET windows for k≡3 mod 4 are X=(p+k)/4 and Y=(kp+1)/4. Write B(Z;k)={a/b mod k : a,b|Z}; these are precisely products of the primes of Z with arbitrary integer exponents in [−v,v] for v their multiplicity. −1 in B(X;k) or B(Y;k) suffices for ES; −1 in B(pX;k) is **equivalent** to a solution containing X (`notes/z84/SUMPROD_EXPAND.md` §1). On a finite strip even the following is consistent.

**Proposition (CONDITIONAL on Dickson for linear forms, rel. Dirichlet, `Z66_UCOVER.md` Thm T, ET Prop. 1.9 as used in `notes/z86/WILD.md` §4).** There exist a fixed least nonresidue q (Thm T threshold not computed), a constant K depending on the profile below, and positive δ(k)→0 such that for every T>K there are arbitrarily large hard primes p with this q and:

* no hits in any of the three boxes above for 3≤k≤T, k≡3 mod 4; no f hits of either type from §1 for any k≤T; no word p=xyz−x−z with min(x,y,z)≤T and one of x,y,z,xy−1,yz−1 divisible by 4 (this includes every U₇ word with a letter ≤T);
* for every K≤k≤T and **every** coprime pair ts=k, B(N(t,s);k) generates the entire unit group, has size ≥k^{1−δ(k)}, and projects onto all units mod h for every h|k with h≤k^{1−δ(k)}. For X,Y the same assertions hold *after* removing the factor 4.

In particular for T large there are forced windows (k≡3 mod 4 divisible by q to odd order, so (X/p)=(k/p)=−1 by reciprocity), and the large-box conclusion is simultaneous on both types. The primes can themselves be guaranteed soluble outside the strip, even by a U₇ word.

**Profile.** Choose π in the profinite units equal to 1 off a large q, nonsquare at q and avoiding all seven ET families. Thm T gives positive Haar measure on that line. Require π_q irrational and q^{v_q(tπ+s)}≪(k+1)^4 simultaneously: for each pair the measure for exceeding (k+1)^4 is O((k+1)^{-4}) (zero if q|t), summable over pairs, so only finitely many exceptions almost surely. Thus D=∏ℓ^{v_ℓ(tπ+s)} ≤ (t+s)·O((k+1)^4) is polynomially bounded, and D divides N on a progression through π. As in z86 §4, no positive polynomial triple works on a progression through π, by ET and Dirichlet.

**Packet argument.** In each large row, prescribe m independent uniform unit residues g_i mod 4k as prime factors, with m just below log₃ k. Leave one final prime of residue g₀=(N/D)∏g_i^{-1} mod 4k, where N/D is evaluated at π. It is a unit. In testing a ratio for −1, exponents on these m+1 primes in {−1,0,1} become the differences e_i−e₀. If not all zero differences, a bad equality mod k has probability ≤ |G[2]|/|G|=k^{-1+o(1)}, G=(ℤ/k)^×. There are only 3^{m+1} k^{o(1)} choices by the divisor bound for D, including the p factor. Each f test similarly needs exponents in {0,1}, and we may discard the mod-4 part to bound the probability. Also avoid any such mixed divisor ≡−1 mod k for N=p+k or kp+1. A word with outer letter k has p+k=(ky−1)z after reversal if necessary; with middle letter k use kp+1=(kx−1)(kz−1). Thus these additional exclusions suffice for mixed words. All estimates are per row, not a simultaneous probability bound over rows.

**Unmixed case.** If the differences all vanish the packet is treated as one factor N/D. All potential splits are now polynomial on a progression through π. More explicitly:

* For the f test, f and b=N/f are each constant or linear, so §1 works polynomially. For a box with Z=pX, take coprime a,b with ab|Z and k|a+b. The allocation of the packet, of the constants in D/4, and of the p factor gives a,b,W=Z/(ab) polynomial. Then X,Wa(a+b)/k,Wb(a+b)/k are the required denominators. This includes Z=X hits by putting the p into W. For Z=Y take d=Y/(ab), c=(a+b)/k; use acd,bcd,pabd.
* From either word factorization all three letters are polynomial: the outer case uses the complement z and (divisor+1)/k, the middle case adds 1 to both factors and divides by k. If 4 divides the middle letter use (★). If 4|x use X′=(p+z)/4=(x/4)(yz−1), a=yz−1,b=1,k′=z in the first box formula; if 4|xy−1 use Y′=(yp+1)/4, a=yz−1,b=1,k′=y in the second. Reversal gives the other two cases. These are identities and need no restriction excluding a letter 1.

All divisibilities of the fixed denominators (including the word congruences) are retained by making the progression through π sufficiently narrow, before adding any private primes. Only finitely many allocations are involved for fixed T. Positivity on large integers follows from the indicated positive products and linear factors. Hence all these successes are impossible by the profile property. The unit test for g₀ used above follows since D has the exact valuation of N at every prime of 4k. In particular these primes are not in the packets. No allocation of a prime to two places is needed since we take ratios after cancellation and all private primes have multiplicity one.

**Size and projection.** Put η=(log log k)^{−1/2}, m=⌊(1−η)log₃ k⌋, L=⌊(1−2η)log₃ k⌋ for sufficiently large k. By the usual maximal divisor bound all losses above, including the 2-torsion (at most 2^{ω(k)+1}) and k/φ(k), are exp(O(log k/log log k)). Thus the total bad probability per row is o(1). The residues g_i generate G with probability 1−o(1): for a maximal subgroup of index ℓ the probability of containment is ℓ^{−m}; there are at most ℓ^{ω(k)+1} such subgroups for each prime ℓ by the prime-power unit group structure, and summing even over all integers ℓ≥2 suffices.

For h|k, let H=(ℤ/h)^×. Count the words of the first L generators with coefficients −1,0,1, writing n_a for multiplicity at a∈H. The mean number of ordered collisions is at most

    3^L + 9^L/|H| + 5^L |H[2]|/|H|.

Indeed a difference ±1 anywhere gives a uniform product by independence and surjectivity of reduction; otherwise there are at most 5^L pairs, and for distinct words a nonzero difference ±2. For h=k, the off-diagonal expectation is o(3^L), so with probability 1−o(1) the support has ≥3^L/2 elements. For h≤k^{1−3η}, subtract 9^L/|H| to bound the mean square deviation summed over a. Every missing element contributes (3^L/|H|)^2, so the expected missing fraction is at most |H|/3^L + (5/9)^L |H[2]| ≤ k^{−η+o(η)}. By Markov and τ(k)=k^{o(η)}, simultaneously on all such h it is ≤k^{−η/2} with probability 1−o(1). Condition on this. The remaining m−L fresh generators independently translate the first support. For each target a the probability all translates miss is at most k^{−η(m−L)/2}. Union over at most k τ(k) targets suffices since η(m−L)→∞. Each translate lies in the actual ternary box. Thus δ=3η works above an absolute cutoff for the chosen profile. The conditions can be imposed row by row because the residue g₀ is computed *within* that row.

**Realization.** At all small primes (including all primes ≤ a bound larger than T², q and the number of linear forms) pin p close enough to π to fix D and N/D mod 4k in each row. At small k<K take empty packets. Choose distinct primes in the prescribed classes above this bound, using Dirichlet. Each such prime divides only its row by the nonzero determinant bound |ts′−t′s|≤T². Prescribe valuation one there by CRT. Now require p and all residual cofactors N/(D·product of prescribed primes) prime simultaneously. These are nonproportional linear forms on the resulting progression, admissible by the fixed valuations and the bound on the number of forms at unpinned primes. To force a solution outside the strip, set u=T+1 (integer T) and choose a fresh prime r≡−1 mod 8u larger than (T+1)² and all primes used so far, by Dirichlet. Pin p≡−u mod r. No N vanishes there since tu>s and tu−s<r. This gives the U₇ word (u,(r+1)/u,(p+u)/r); enlarge r and then p to make all three letters >T. Take Dickson's primes large enough for all residuals to exceed every prescribed prime. They are distinct from one another by the determinant bound. The prime q is the least nonresidue by reciprocity since π is 1 off q (take the small-prime cutoff also above 840). This proves the proposition.

## 3. Where the actual endpoint intervenes

**Proposition (PROVED, rel. Mertens).** Let K→∞ and p be pinned with log p=O(log² K). In any rectangle A≤t<2A, B≤s<2B, A,B≥1, AB=K, all but o(K) primitive pairs satisfy

    log |B(tp+s;ts)| ≤ (log 3) log p / log K + o(log K),

and the analogous bound for the number of ordinary divisor residues has log 2 instead of log 3. When some divisors are not units, use the number of formal exponent vectors instead of the residue count. In fact (tp+s,ts)=1 for p>2B. This bound holds also with an extra p in the signed box (cost ≤log 3) or after removing a factor. Thus on a positive proportion of rows even *projected* coverage of all units for a single h|k, h≥k^{1−o(1)}, is impossible once log K≥(√(log 3)+ε)√(log p). In the actual construction the prescribed primes >T² already cost at least (2/log 3−o(1))log² T in log p at k=T. Neither is an assertion of a sharp cutoff for ES.

**Proof.** For any integer d>1 the rows divisible by d have distinct slopes s/t separated by ≥d/(4A²): a nonzero determinant divisible by d. So there are ≤1+8K/d such rows. This works even for A=1 (usual shifts) or B=1 (reciprocal shifts). Set η=1/√log K for this paragraph. For primes ℓ≤K^{1−η} count the valuations through powers ℓ^j≤K; the total is O(K log log K) by summing the spacing bound and Mertens. This contributes O(K log log K) to total log box size since log(2v+1)≤v log 3. For each such ℓ at most nine rows reach the first power above K, costing O(log log K) each for its **whole** log box factor since log(tp+s)=O(log² K). By Markov the small-prime contribution is o(log K) off o(K) rows. For larger primes use

    Σ v_ℓ(tp+s) ≤ log(tp+s)/((1−η)log K) ≤ (log p + O(log K))/((1−η)log K).

This proves the claim; v+1≤2^v handles the ordinary box. For the consequence use φ(h)=h^{1−o(1)}.

**Interpretation (Assessment).** The §2 construction decorates the sterile-profile argument of `notes/z86/WILD.md` §4 with full generators and high-resolution projections at *every* large row of the finite strip, unlike a split-only square mimic (`Z62_INVERSE.md` Prop 4), a bounded-shift word cascade (`Z68_U7O.md` Prop K), or a selected forced window (`notes/z84/BUDGET_MULTI.md`). Prior low-cut saturation: `notes/z90/BRIDGE.md` §17, rel. Dirichlet GRH as in z84, PNT and divisor bound, obtains tagged equidistribution on all small cuts of many individual rows at a prescribed prime. See also `notes/z84/CAP_TO_ZERO.md` §6 on allocating factors to a composite root, and `notes/z84/CAP_TO_ZERO.md` §§4,8 and `notes/z86/PAYMENT.md` A on prefix failure. The distinction here is simultaneous coverage up to near-full modulus (not h=k) at **every** large row of one finite strip, even given the first negative layer and both ET orientations. §3 rules out blindly extending this particular configuration to power-sized rows. It does **not** go in the direction ‘failure implies large boxes’: the actual hits may be isolated, and almost all large rows can be very sparse even at soluble p. The open step must exploit scarcity or individual residues, not assume all rows look like §2. In particular neither compactness of the profiles nor the height inequality gives the desired existential conclusion.

§5 tests the two actual endpoint jumps together.

## 4. Checks

| `data/z58/screens` | Behavior |
|---|---|
| F1 odd squares | No least nonresidue as used here; the f class has Jacobi sign −1 and is impossible. The fixed profile has a nonsquare component even before installing packets. |
| F2 numerator 8 | The exact tests use 4ts, (p+k)/4, (kp+1)/4 and all five mod-4 word slots, not the C-even line. The first example's displayed word has 4∥11948. No implication of positivity on the twelve R₈ zeros or 8/131, 8/241 is used. |
| F3 composites | The proof constructs primes, not assertions about rescue at the 285 composites or the eight U₇ zeros. |
| F4 restricted zeros | The finite strip can fail even with a U₇ exit; neither (★) nor 𝔊* is claimed at the 14 or 38 zeros. |

B1: profiles used only in the negative test, no covering of all residues. B2: exact target −1 at the full tied modulus; the gap is lifting, not finding negative signs. B3–4: no estimate with a power main term for ES, no full-cover assumption on transparent factors. B5–6: q, p fixed in the relevant arguments, no averages over the input. No BM, signed-to-positive transport or pooling of private primes. `Z68_U7F.md` Lemma 1 and `notes/z81/S_U7_FORCE.md` §1 are reasons not to require a prime f or a small cofactor. The hard endpoint issue persists even though §2 gives arbitrarily long prefixes of simultaneous misses.

Replay §1 (trial division, Euler's criterion; no other finite computation used):

```sh
ulimit -v 1000000; timeout 12 uv run --offline --no-project python - <<'PY'
from math import isqrt
def ds(n):
    return sorted({j for i in range(1,isqrt(n)+1) if n%i==0 for j in (i,n//i)})
p=908041
assert ds(p)==[1,p] and p%840==1 and p==7*11*11948-7-11948
for k in range(1,6):
    for t in ds(k):
        s=k//t
        D=ds(t*p+s)
        neg=[d for d in D if pow(d,p//2,p)==p-1]
        print(t,s,[d for d in D if len(ds(d))==2],neg)
        assert bool(neg)==(t==5)
        if neg: assert {d%5 for d in D}=={1,2,3}
PY
```

## 5. R1b: the three jump budgets

`notes/z84/GEOM_LATTICE.md` §5 already gives the exact complementary-tail condition at j=1. `notes/z86/WILD.md` §6 and `Z68_SIGN.md` §§2–3 warn that cuts of one word need not be independent, and a short contraction needs an exact integer defect. `BRAINSTORM/farey_ford_cf.md`, `farey_chain_frieze.md` there, and `notes/z83/ES_JUGULAR.md` C (including the semiconvergent gate) rule out treating a Farey size bound or a fixed formal selector as enough. Here both the rational target and the length of the list vary, but p never does.

Take all positive b,t,s,d with (t,s)=1,

    4sbtd=pt+jb+s,   1≤j≤p,   f=4std−j>2st.

Impose separately j≡1 mod 4. Set N=(p−1)/4, a=(j−1)/4, and k=4sbd−p, u=4btd−1. The identities

    fb=pt+s,    kt=s+jb,    us=pt+jb

give s≤p(t+b)/(4bt−1)≤2p/3 (3(t+b)≤8bt−2). Thus p∤b, by fb=pt+s. They also imply (b,t)=(b,s)=1 since a common factor of b,t divides s, and a common factor of b,s divides pt. Hence b/t is an upper regular convergent to p/f since b/t−p/f=s/(tf)<1/(2t²). No converse on all regular convergents or semiconvergents is needed. Either a=0 or a=N gives ES by §1. The three budgets keep repeated slopes; an occurrence is a tuple, not a rational value.

* D: hold f,t,s (thus b), vary d. The period of a is ts, with j≤p.
* U: hold b,t,d (thus the actual slope), vary f. Here j=uf−4dpt², s=fb−pt; f advances by 4, a by u. Clip by (2tb−1)j<(4d−2)pt², precisely f>2st.
* K: hold s,b,d, vary t. When (p,b)=1 the congruence pt≡−s mod b fixes t mod b; f≡3 mod 4 refines to mod 4b. Thus a advances by k. Clip by (2sb−p)j<(4d−2)s², precisely f>2st.

Let M be the largest allowed a including the clip and a≤N; drop empty ranges. The number J of jumps on a line of period h satisfies

    number of endpoint jumps ≥ J − ceil(min(M,N−1)/h).

Indeed the interior positions lie in [1,min(M,N−1)] in one class. For full M=N a strict overflow can occur only when h|N or h|N−1 (compare ceil((N+1)/h) with ceil((N−1)/h)). At M<N one needs h|M. For example D actually overflows at 2521: (j,b,t,s,d)=(1,159,7,2,2), h=14, J=46, capacity 45. But at p=174169≡289 mod 840 **not even one** of the three slices overflows, including clipped capacities, although 72 first and 81 second endpoint records survive. This first comparison uses the unfiltered count allowing nonprimitive interior jumps against the correspondingly unfiltered capacity.

**Why one chart needs sharpening (PROVED).** Full-range U with the unfiltered capacity cannot itself overflow at any hard prime p>7. For u|N, p≡1 mod u, so either endpoint would require u|t+b, impossible since u>t+b. For u|N−1 we have p≡5 mod u, (u,p)=1 (u≡3 mod 4 cannot divide 5); j=p is ruled out the same way. At j=1 one needs u|5t+b. Then (4bd−5)t≤b+1 forces b(4d−1)≤6. The pair (b,d)=(1,1) gives u|9 and hence u=3, impossible since p≡1 mod 3. The pair (1,2) gives 3t≤2; (2,1) forces t=1,u=7,p≡5 mod 7 outside the hard classes. This uses the actual slope period, not an expectation over p.

**A selective occupancy inequality (PROVED, elementary).** Charge *only* primitive jumps and count how many interior slots could in principle be primitive. Write m=1,t,s respectively on D,U,K. On a U line meeting the primitive records, (b,t)=1 and (s,t)=(fb,t)=(f,t)=(j,t). On a K line meeting the primitive records, (s,b)=1, (k,s)=1 and (s,t)=(s,j) by kt=s+jb. Therefore the exact unit filter is (4a+1,m)=1. Let I=min(M,N−1) and write

    C(h,m,I) = max over r mod h of #{1≤a≤I : a≡r mod h, (4a+1,m)=1}.

For *any* finite set of such lines with J_L now counting the actual primitive records, and any nonnegative weights w_L whose sum through each record is at most 1,

    #endpoint records ≥ Σ_L w_L ( J_L − C(h_L,m_L,I_L) )₊ .

Proof: on each line delete endpoints and apply the definition of C to the surviving class; charge endpoint records by the weights. This allows overlapping lines but makes no disjointness claim for denominators or rational values. Distinct visits to the same reduced slope b/t occur on different U lines as d varies and at different f on a single U line. No extension at negative f is counted: for U the equations give s=(pt+jb)/u>0, f=(pt+s)/b>0; for K they give t=(s+jb)/k>0, f=(pt+s)/b>0. For D the increase is in positive d=(f+j)/(4st). Conversely starting at any record, all integral steps indicated above in the clipped range are genuine apart from the stated primitive filter. For instance on K increasing a by k changes t by 4b and f by 4p, and on U increasing a by u changes f by 4 and s by 4b. Thus the budgets use actual jumps rather than a volume approximation.

**Pressure test (EVIDENCE, exact single-engine computations).** The unit inequality now succeeds at 174169: on K with (s,b,d)=(19,4,573), k=23, M=N=43542, J=1795, C=1794. Here the primitive phase of a=0 starts at t=1, f=43547. The filtering really matters. However at **977209** no line in any orientation exceeds even its unit budget. The weight inequality therefore has zero right-hand side for *every* choice of admissible weights there. This is not a scalable counterexample or a bound on the actual count of ES solutions.

|p|primitive j=1 before/after CF cut|primitive j=p before/after CF cut|unfiltered overflowing orientations (clipped)|unit overflowing orientations|
|---:|---:|---:|---|---|
|2521|6/6|12/10|D|D|
|3361|4/4|26/22|D,K|D,K|
|174169|72/72|108/81|none|K|
|977209|82/82|140/109|none|none|
|1083289|78/78|136/107|none|none|

**Exhaustion.** In the table, both the unfiltered and unit comparisons are restricted to lines through primitive CF endpoint records. A line not meeting an endpoint cannot overflow for the unit test; allowing nonprimitive *interior* jumps is a comparison on this same set of lines, not a search for nonprimitive endpoints. To get all endpoint records with their lines, at j=1 use k≤s+b≤2sb≤2sbd, implying X=sbd≤p/2. At j=p first impose b≤t by symmetry, so 4sbd=p+(s+pb)/t≤2p+s≤2p+X, giving X≤2p/3. Restore both orders *before* imposing f>2st. This operation preserves primitivity by the pairwise coprimality above (the argument used no CF bound). Both have X>p/4. The code tries every X through 3p/4, splits into s,b,d and tests t=(s+jb)/k. For each endpoint incidence it then counts along the arithmetic progression through it. The unfiltered count is 1+⌊(j−1)/(4h)⌋+⌊(M−a)/h⌋. The unit maximum is truncated once it reaches the actual count, which does not affect the positive part. Incidence totals are not distinct-line counts. Storage for the bounded sieve of divisor lists is O(p log p) references, reused within one input; the final cap-check table is bounded by 4096 cache entries.

```sh
ulimit -v 1000000; timeout 180 uv run --offline --no-project python scripts/z92_cover_budget.py 2521 3361 174169 977209 1083289
```

**Gap and next attack (Assessment).** All variations retain both slots j=1,p, hence the factor 4 and T1. None asserts that a positive frequency of interior jumps gives one endpoint. Large unfiltered counts for h≪N spend essentially the same N/h main term in capacity. The unit comparison probes a discrepancy of order one; it does not infer a lower bound from a count averaged over inputs. §4 still applies. What was relaxed is the **common phase**: for fixed k and X=(p+k)/4 all K lines arise by splitting the *same* X=sbd. Their costs obey j≡−s/b mod k, and hence phases from different splits multiply and invert with prescribed signs. A next test is to maximize their combined primitive counts over one multiplicative phase assignment respecting those identities, not to maximize each independently. It would have to use only partial information on the assignment: fixing the residues of all primes of X individually just retests the box.

## 6. R1c: joint interior capacity and common labels across levels

**Theorem (PROVED, elementary).** Pin a prime p≡1 (4) and 3≤k<p, k≡3 mod 4. Set X=(p+k)/4, G=(ℤ/k)×. Take the coprime ordered splits sb|X, d=X/(sb). On these K lines there is no clipping: 2sb≤2X<p. Compute J(s,b) on the slope side, counting integers t with

    (s+b)/k ≤ t ≤ (s+pb)/k,    kt≡s+b mod 4b,    (t,s)=1.

Indeed j=(kt−s)/b, so these are precisely the actual convergent records, with multiplicity as in §5. No phase mod k is needed for this count. Let C_s(c) count 5≤j≤p−4 with j≡1 mod 4, j≡c mod k, (j,s)=1. Use any family of multiplicative labels z on primes of X with values in G, containing the genuine assignment (reduction mod k). Write z on products and ratios by extension. On any subset W of these splits, the endpoint count is at least

    Σ_W J(s,b) − max_z Σ_W C_s(−z(s)/z(b)).                        (6.1)

Proof: actual interior records match the second sum at the genuine assignment, since k|s+jb and primitivity is exactly (j,s)=1. This is a joint capacity, not the sum of separate maxima; no assignment is discarded by testing for an endpoint.

**Reciprocal pair (CERTIFIED, exact Python calculations and independent Opus direct scan; 409 a non-hard (★)-zero control).** On W={(s,b),(b,s)} relax the two phases to an arbitrary c∈G and c⁻¹. At these examples max C_s and max C_b individually equal the two J's, yet max(C_s(c)+C_b(c⁻¹)) falls short:

|p|k|s,b|J(s,b),J(b,s)|joint maximum|
|---:|---:|---|---|---:|
|977209|11|305,3|17477,14807|32283|
|1083289|31|265,14|6858,7489|14346|
|409|7|13,1|14,15|28|

**Using other levels (PROVED).** Merely requiring z(X)=X mod k need not win even in aggregate. Instead assign a single multiplicative label on all primes not dividing k up to 3p/4. Require

    z(n)=X mod k whenever p/4<n≤3p/4 and n≡X mod k.             (6.2)

These are exactly the product identities from windows 4n−p divisible by k, reduced mod k; no labels of individual prime factors were supplied. For p≥32k³ the restrictions on divisors of X are **exactly** z(a)=F(a mod k), F:G→G an endomorphism fixing X mod k. The converse follows by choosing F on all primes by residue.

To prove necessity let T=p/(8k)≥4k². For integers r≤v≤2r with r,v≤T and r≡v mod k units, take an integer n≡X/r mod k in (p/(4r),3p/(4v)]. Length ≥p/(8r)≥k. Comparing rn,vn via (6.2) gives z(r)=z(v). Chain consecutive representatives in [k,T] of each unit residue, defining F. Multiplying two representatives in [k,2k) stays within [k,T], so F is multiplicative. Multiplying by k+1 brings the small representatives in too, since F(1)=1. At most one prime occurrence in X can exceed T because T²>X; its label is forced by z(X)=X once F(X)=X is known. To see F(X)=X, take r in [4k,5k) in class X and n≡1 mod k in (p/(4r),min(T,3p/(4r))]. This interval has length ≥p/(16k)≥k and r≤T. Hence z(rn)=F(X)=X as required.

**Cross-level effect (CERTIFIED, same two engines).** k prime here, so just maximize over powers i=1,…,k−1 with X^i=X mod k. W consists of *all* coprime splits. The displayed loose capacity is achieved by one assignment satisfying z(X)=X alone (in ascending order of primes). Thus even the sum of all J would not exceed the uncoupled maximum. The cross-level maximum leaves the last-column surplus:

|p,k|splits|powers|Σ J|loose capacity (labels)|cross maximum|surplus|
|---|---:|---:|---:|---|---:|---:|
|977209,31|81|15|577643|577653 (1,1,9,24)|577638|5|
|1083289,31|243|2|1866594|1866618 (1,1,1,1,14)|1866589|5|
|83449,11|81|2|123796|123822 (1,1,1,9)|123789|7|
|8813281,11|27|10|4794352|4794353 (1,8,7)|4794349|3|

At the last example X≡1; even the trivial endomorphism survives the product constraints and sends every phase to −1, neither 1 nor p≡4. Thus it is the occupancy test, not the abstract endpoint classes of every admissible assignment, that wins. The two last rows are (★) zeros, not U₇ or ES zeros. On the other hand X≡−1 in the first row already gives a direct hit, so it is only a comparison of budgets.

Replay: `ulimit -v 1000000; timeout 15 uv run --offline --no-project python scripts/z92_cover_joint.py`. Pure Python, exact; independent NumPy direct scan for the tables in `REVIEW_COVER_R1C_OPUS.md` §§4–5, same engine only for the 14-zero control. Inclusion-exclusion over odd primes of s in both counts (even s forces odd t; j always odd), one split per signed exponent vector. Extra controls: on the fourteen (★) zeros, (6.1) with all splits and primes k≤69 meeting the cross-level size condition gives positive surplus on 8, not all (the first two have no eligible k). These are isolated tests, not an exhaustive search over p or over menus.

## 7. Can one avoid measuring J? (R1c)

**Worst-case lower bound (PROVED, elementary).** Use D_s(c) defined like C_s(c) but on the closed interval [1,p]. For any family of endomorphisms fixing X that contains the identity, replace ΣJ in (6.1) by

    min_F Σ_W D_s(−F(s/b)).                                    (7.1)

Indeed the identity gives exactly ΣJ. This allows different adversaries for the two terms. In particular use all endomorphisms in the interior maximum, but only automorphisms in the minimum, corresponding to retaining that distinct unit residues have distinct labels for the full count. Or retain just F(−1)=−1 for the full count (odd powers for prime k). No need to evaluate t or ask whether a split hits. This is independence of the *choice* of the actual phase assignment, **not** independence of the multiplicative incidence data. On the examples in §6 in order the same script gives:

|p|full minimum, all|full minimum, F(−1)=−1|full minimum, automorphisms|last minus unrestricted interior max|
|---:|---:|---:|---:|---:|
|977209|577634|577634|577639|1|
|1083289|1866589|1866594|1866594|5|
|83449|123789|123796|123796|7|
|8813281|4794346|4794350|4794350|1|

**CERTIFIED (same two engines).** The first and last minima over automorphisms still allow 8 and 4 powers respectively; the two middle minima over automorphisms have only the identity and hence buy nothing new. For 8813281 just the weaker sign constraint (5 powers) buys the positive comparison to the full 10-power maximum. Thus a collective overflow can really occur without knowing which of those powers is actual. This does not yet explain why *some* level should allow such a comparison at every prescribed prime. In fact for X≡1 mod prime k the full minimum over *all* powers cannot beat the interior maximum: the trivial endomorphism gives only −1 phases, missing both endpoints since p≡4 mod k (for k≥3, k≡3 mod 4). More generally positive surplus forces an endpoint for every assignment retained in the lower minimum. Conversely, at a forced prime window (X/k)=−1, all powers fixing X are odd, so if one is free to select W after seeing a Type II hit then its singleton split already has invariant phase 1. This is why the all-splits comparison is more interesting than optimizing the weights after inspection.

**Archimedean cost cancellation (PROVED).** There is an exact simplification of (6.1), (7.1) that limits this route. For each odd g|s let h be the representative in [1,4k] with h≡g mod 4 and gh≡c mod k. Use Möbius inversion to count j=gℓ. Write X/g=kQ+R, 0≤R<k. Then in D_s(c) the g-term before multiplying by μ(g) is

    1 + Q + floor((4R − h − k/g)/(4k)).

In C_s(c) replace k/g by (k+4)/g and subtract 1 if g=h=1 (the lower endpoint). This follows by counting positive ℓ=h+4ki, with upper bound (4X−k)/g or (4X−k−4)/g. The large term 1+Q cancels identically between the two budgets for *every* pair of assignments. The §6 replay compares both formulas against arithmetic-progression counts at every tested split and every unit c, same engine. If g≥k+4 the subtraction inside either floor is positive and ≤1; since 4R−h is odd it can be replaced by 1. Thus it suffices to retain the multiplicities and residues mod 4k of the primes of X plus exact values for primes below k+4: they give R, all h, and all small g. This is a cancellation at one fixed p, not an estimate averaged over p or a projection on small factors. It includes the large prime residues and is not a forbidden transparent certificate of B4.

**Assessment.** This explains why replacing counts of order p/k by a relative estimate is not enough: the comparison is decided by bounded rounding terms per squarefree divisor in each split. The sharp surplus at 8813281 is 1 on totals near 4.8 million. Products of all windows in (6.2) restrict the legal interior maxima but, after the common-label reduction, supply no further joint term in the surplus at k. Still missing is a lower bound for *some* k on the resulting signed residue sums, without selecting levels by actual successes. No transfer from these finite computations to MS-U₇ or full ES. Tests F1–F4 in §4 apply: the genuine assignment is present on both sides, so this cannot force an endpoint where the exact box is empty; it uses both numerator-four endpoints and neither asserts nor needs positivity on restricted zeros or at numerator 8.

## 8. R2a: reciprocity, then a different construction

Summing §7 at the actual assignment over the whole 3≤k<p range and interchanging g and the windows gives a very short calculation: each odd g>1 divides s<p, so it divides neither 1 nor p. Its two floors agree individually. For g=1 the losses simply count k|s+b and k|s+pb. Writing X=sbd the first global sum is over divisors k|s+b, k≡−p mod 4sb, and the second over k|s+pb with the same congruence, subject to the original range. Conversely a positive such k gives d=(p+k)/(4sb). This is just the old two-chart divisor count; no estimate on either floor was needed. I leave this line.

**Lorentz projection attack (PROVED identities, no existence claim).** Keep p prime 1 mod 24. Put x=(p+3)/4, y=(px+2)/3, z=(pxy−1)/2. These are integers and `4xyz−p(xy+yz+zx)=−1`. Thus the unrestricted real lattice with Gram matrix

    A=4 diag(x,y,z)−p 11ᵀ

has leading principal minors 3,8,−16. Instead of the positive-definite interior frames counted in `notes/z90/JOINT.md` §§7–16 or the four-term denominator operations of `notes/z84/EGYPT_DESCENT.md`, start from this *indefinite* integral near miss. A negative line h=(a,b,c)>0 with Δ=−hᵀAh>0 gives a genuine rank-two positive semidefinite Gram matrix `B=A+uuᵀ/Δ`, u=Ah. Require all `F_i=pΔ−u_j u_k` positive ({i,j,k}={1,2,3}). Rescale by positive diagonal entries λ_i with `λ_j λ_k=pΔ/F_i`. This makes all off-diagonal entries −p again. The new diagonal entries, written 4X_i−p, satisfy

    X_i = 4pΔ h_j h_k/(F_j F_k),         4/p = Σ 1/X_i.

Indeed the kernel is positive after diagonal scaling; the second identity follows by the determinant lemma. The ij principal minor before scaling is 16h_k²/Δ by taking the determinant on e_i,e_j,h and a Schur complement. After scaling it is `4p X_i X_j/X_k`. Multiplying two such equations proves the first formula. If the three explicit quotients are integers, this is a solution. A common multiple scaling of h changes none. For the greedy near miss all negative lines are parameterized by the *fixed* open ellipse

    U=3a−p(b+c),  V=2b−px c,     3Δ=6c²−U²−2V².

This follows by completing squares. The hope is to choose a rational point of this p-independent domain paying the three integrality conditions simultaneously. The denominators and numerator 4 enter the actual projection; no assumption on residues above 8 and 3.

**Where to search (PROVED).** Normalize a rational direction by taking U,V,c=C integral with gcd(U,V,C)=1; the inverse formulas for a,b involve only 2 and 3. An integral projected triple requires

    C>p/√6,    p|UVC.

Indeed mod p, A is diagonal with units since p∤xyz. If all h coordinates are units then all F_i are units, so p divides all X_i, impossible by positivity (4 would be a sum of three reciprocals of integers). Since 3a≡U, 2b≡V, this gives the product. If just c vanishes mod p, F_1,F_2 vanish, so integrality of X_3 forces p|Δ, i.e. U²+2V²≡0 mod p. It remains to treat the two central diameters, since |U|,|V|<√6 C.

* For V=0 put w=U/c. Direct substitution gives `X_1=x(1−w²/6)/(1+w/p)`. Thus X_1≤x+x·3/(2p²(1−√6/p))<x+1 by completing the square. In an integral solution X_1≥x, so w=0 or −6/p. The center gives (x,y,z+1/2), the other gives X_2=y−4/p² by substitution.
* For U=0, u_1=0. Scale u to (0,n,−r), n,r coprime signed integers (the overall sign is immaterial). Write M=px, L=4xy−p(x+y)=2, R=4xz−p(x+z)=(M²−3)/2. The inverse of A gives `Q=4Δ=Rn²−2Mnr+2r²`. The off-diagonal normalization gives λ_2²=λ_3²=pQ/(pQ+4nr), λ_1² reciprocal. Hence with α=X_1−x we have

      α=3nr/(pQ),   (3+4α)X_2=3y+3n²/Q+pα,
      (3+4α)X_3=3z+3r²/Q+pα.

  Integrality implies Q|3 by coprimality. But `2Q=(2r−Mn)²−3n²` precludes Q=1 modulo 3. So Q=3, and

      D=4X_1 X_2−p(X_1+X_2)=2+n²=3v²,  v=(2r−Mn)/3.

  This is impossible: `(4X_1−p)(4X_2−p)=p²+12v²`. Every prime factor of this odd product is 1 mod 3: it is not 3, and either it is p or −3 is a square modulo it, by reciprocity. Thus X_1,X_2 are both 2 mod 3, contradicting `D X_3=p X_1 X_2`.

**First modular lifting attempt (EVIDENCE).** Seek a direction using an actual root of −2 mod p, not a phase chosen after finding a solution. At C=p the case of one vanishing coordinate has U≡±√(−2)V mod p; include also both other possible branches p|U or p|V. Enumerate the resulting lattice points in the open ellipse, discarding imprimitive ones. For p=73,97,193,241,409,577,1009,2521,3361 there is **no** point even paying two of the three quotient integrality conditions with F_i>0. At 3361 the 179164 directions after the modular sieve give 12534 positive triples, two with exactly one integral coordinate. At 409 these counts are 21764,1895,2. Replay: `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z92_cover_lorentz.py` (bounded exact Python arithmetic, single engine; scales h by 6). No assertion about larger C, irrational directions, other starting tripods or unrestricted solutions. The greedy source is genuinely one-sided, H=−1, not a conversion of signed ES. The determinant and inverse calculations are specific to 4, not numerator 8; §4 controls still apply and the two small (★) zeros above are actual inputs. The prime step excludes dividing all denominators by p and is not a square-class forcing law.

**Decisive inverse test (CERTIFIED, two exact engines, Opus eliminated the other variable and checked positive controls, `REVIEW_COVER_R2_OPUS.md` §§3–4).** The modular seed fixes one obstruction to integrality, not the simultaneous division of `4pΔ h_j h_k` by both F's. The stronger conjecture that some rational direction works, with *no* bound on C, already fails for this greedy starting frame at **2521≡1 mod 840**. At 73,97,409,2521 the 42,48,90,54 ordered ES triples respectively had **zero** admissible rational preimages. This explicitly tests a proposed construction, not a way to prove existence by testing successes.

Replay: `ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python scripts/z92_cover_inverse.py` (SymPy 1.14.0). Enumerate sorted denominators r≤s≤t by p/4<r≤3p/4 and pr/(4r−p)<s≤2pr/(4r−p), with t forced, then permute. A lift of any target (X₁,X₂,X₃) must satisfy both homogeneous cubics `X_i h_i F_3 = X_3 h_3 F_i`, i=1,2. Scale to c=6 (no admissible point lost), i.e. a=2U+p(b+6), b=3(V+px) in rational variables. Here V is the ellipse coordinate divided by c, while U is the first ellipse coordinate divided by c **minus** p(V+px+2), an invertible shear. Eliminate V by the resultant, nonzero at every tested triple. For every rational root U of the resultant take the rational roots of a surviving nonzero equation in V (they never both vanish identically), check both equations and positivity of a,b,Δ,F_i. `ground_roots` uses exact polynomial factorization, not a precision cutoff. This leaves real irrational directions or different starting lattices as separate questions; no reason found for a simultaneous rational lift from the greedy lattice at all large primes.

## 9. R2b: double a different rational identity

Work only with triples at **2/p with one odd and two even denominators**, excluding all-even inputs (they would already give ES). For a bad-parity triple (u,v,w) with u odd and v,w even retain v and put k/N=2/p−1/v in lowest terms. Then k odd, N even, and

    d=ku−N odd,    (ku−N)(kw−N)=N²,    d≡−N mod k.

Conversely every odd d|N² in this class gives such a pair for v. The inverse formula uses u=(N+d)/k, w=(N+N²/d)/k. If two odd outputs at v have the same square class, write d₁=G A², d₂=G B², G=gcd(d₁,d₂), (A,B)=1. Then AB|N/2 and A²≡B² mod k. When A≡−B mod k, put T=(N/(2AB))((A+B)/k). This gives

    4/p=1/(v/2)+1/(TA)+1/(TB).

In particular at a prime k≡3 mod 4, opposite quadratic signs of the two roots suffice without checking the class. This uses cancellation of odd valuation vectors *before halving them*, not just an odd product of available ratios (`notes/z91/AMPLIFY.md` §9); there is no denominator path from a specified four-term seed (`notes/z84/EGYPT_DESCENT.md`, `notes/z86/ESCAPE.md`). The problem is to force an opposite-root collision globally.

**A product-growth criterion (PROVED, elementary).** For v even, v>p/2, let S_v be the set of all odd outputs d above. For each square class take the subset C in that class. For **prime power k** (odd) consider

    m(v) = max_C |C·C|, or 0 for an empty fibre.

A single m(v)>|S_v| suffices, as does a positive sum of m(v)−|S_v| over any finite set of these v. This tests growth of the *one-odd* representations alone, before computing signs of roots or looking for an even representation. Indeed every √(d₁d₂)=GAB here is again an odd divisor of N². Its residue is ±N, since these are the two roots at an odd prime power. At −N it belongs to S_v, so expansion forces the other sign, i.e. B/A≡−1 by comparison with d₁, proving the claim. In particular |C·C|≥2|C|−1 by ordering, and the same lift works if two consecutive elements of S_v have equal square class: their strict geometric mean cannot be in S_v. This last version does not require the elements in C to outnumber other classes. It is not legitimate to drop the prime-power guard: distinct CRT signs can differ at only some components.

**Pressure test (EVIDENCE, exact single engine).** On 13,17,73,97,193,241,337,409,577,1009,2521,3361,5569,9601,21841 the product-growth test restricted to prime k fires except at 241,409,2521,5569,9601. For example at 21841, v=10926, k=11, m=6, |S_v|=5. Consecutive pairs at prime k suffice except at 241,2521. Allowing all pairs and testing A+B even at composite k still leaves **2521**: 22 distinct equal-square-class pairs over 141 v, none with the required opposition. At 409 the only adjacent collision has v=210,k=11,d₁=8196769,d₂=37638225. These tests are on source outputs only, not preselected successful denominators.

**A second source of midpoint relations.** Write ρ=2v/p in lowest terms; ρ≡1 mod k since gcd(2v,p) divides gcd(2v−p,pv). Both numerator and denominator of ρ are units mod k. For a,b∈S_v, possibly equal, any integer t, ε=±1, take

    W=(a/N)(b/N)^ε ρ^t.

W≡1. If W=(A/B)² in lowest terms, AB|N/2 and k|A+B, use the same T. At 2521 this works with v=N=110924, k=87, a=b=1, ε=1,t=2, A/B=2/2521. This particular exit is an elementary shift, not evidence that general pair collisions are forced. With ε=−1,t=0 and distinct inputs one recovers the first test.

**Replay.** `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z92_cover_halves.py`. Enumerate 2/p from its smallest denominator x∈(p/2,3p/2]. For the other two use `(ky−n)(kz−n)=n²`, now k=2x−p,n=px, and (smaller factor)≤n with both integrality checks. All divisors of n² arise from products of divisors of x² and p² even at x=p. Retain only odd-sum triples, recording both even coordinates. Two or three odd coordinates are impossible by clearing denominators modulo 2. Source count is finite without prescribing any target. The last test uses −2≤t≤2; each output is checked in exact fractions.

**Gap (Assessment).** No global lower bound on product growth yet. At a hypothetical prime failure every prime-power fibre is closed under integral geometric midpoints of pairs from the same square class. The challenge is to use the simultaneous incidence of the *same* one-odd triple in two fibres, or a new guaranteed family of source pairs not confined to equal signs. Neither a count of available 2/p solutions nor mere common square class suffices. The exact AB|N/2 is the 4-specific step (AB|N/4 would be needed for 8 in the analogous residual, and v/4 integral); F1/F3 are not used as prime hypotheses and 409,577,5569,9601 are (★)-zero controls, all passing the consecutive-pair test. No p-average or signed-denominator transport.

## 10. Simultaneous incidence from both slots

**An invariant of the whole triple (PROVED, elementary).** Pin p≡1 (8) prime. Use only one-odd 2/p triples (u;v,w) as in §9, u odd. At v the quotient d_v/N_v is u/w. Divide by the neutral factor 2v/p of §9 and get

    C = pu/(2vw) = (d_v/N_v)/(2v/p) = (d_w/N_w)/(2w/p).

C is −1 modulo both k_v and k_w, with fractions reduced. Write puvw=D T² with D squarefree. Each denominator divides T since e.g. puv/w=2uv−p(u+v) is integral. Put A=T/u, B=T/v, E=T/w. Then

    2DABE=p²(A+B+E),    D A E=pv,   D A B=pw,   D B E=pu,
    C=p²/(2D A²),       p²+2D A²=(2v−p)(2w−p).

Indeed the first four equalities follow by substitution and the last by expansion. Since v,w have common 2-adic valuation a≥1 and D is odd, v₂(A)=a and B,E odd; also v₂(B+E)=a. Thus the product of the **two** raw levels is quadratic in the same root A and v₂(p²+2D A²−p²)=2a+1. The raw levels are the reduced levels up to powers of p. There is no need to identify an incidence path.

**A genuine cross-depth transfer (PROVED).** Take an anchor v with k=k_v prime to p. A second source of the same D with root H at depth h<a supplies the square identity (H/A)²≡1 mod k whenever k divides its product of raw levels. Indeed k is prime to 2DA. Write L=A/gcd(A,H), R=H/gcd(A,H). If k|L+R and LR|N_v/2 the §9 formula with L,R gives ES. The dyadic cost is automatic: v₂(LR)=a−h≤a−1. For the odd part, A is already supported on pv, though the p-part can be lost when reducing to N_v. Opposite signs must be simultaneous on all components of k. For a prime power, it suffices to rule out equal residues.

**At 2521 (EVIDENCE, exact Python).** Anchor (2488227;1316,30252) gives D=2521,A=4,a=2,k=111. Source (1265;388234,4058810) gives the same D, H=35294,h=1. The second raw-level product is divisible by 111; L=2,R=17647, L+R=159·111 and N_v/(2LR)=47. Hence the denominators are **658,14946,131876031**. Neither source uses an all-even triple or the k=87 shift from §9. The 2521 source splits 83,6,4 at depths 1,2,3. This particular transfer across *strictly* decreasing depth, tested on both anchor slots, succeeds at 73,337,2521 and not at 97,193,241,409,577,1009,3361,5569,9601,21841. Replay `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z92_cover_strata.py`; same complete source engine as §9. The gcd used to extract D is that of DA², DB², DE², hence has squarefree part D.

**Global consequence of no payment (PROVED).** For fixed D collect the *distinct* roots A across all strata. For each pair A,H of depths a>h, collect the levels k_v from both even slots of **all** records with A where k_v is a prime power coprime to p, divides p²+2DH², and the odd part of LR divides N_v as above. Write J(A,H) for their lcm (1 if none). None of these definitions tests the choice of opposite sign. If no such transfer pays anywhere then every k_v collected divides A−H by the odd prime-power square-root dichotomy. Since v₂(A−H)=h, necessarily

    ∏_{D,A,H} 2^h J(A,H) ≤ ∏_{D,A,H} |A−H|.

This charges each distinct level only up to the maximum valuation at its prime, without counting duplicate incidences as independent signs. The same divisibility holds for any subproduct. No estimate forcing the reverse strict inequality was found: the common-level and odd-part price requirements can leave J=1. In particular this prime-power inequality is *not* how the composite 111 exit above was found.

## 11. Exact sign conservation across the dyadic cut

**Theorem (PROVED).** For a prime p≡1 (8) and an ordered triple for 2/p, take the pair r,s of the same p-divisibility (both prime to p or both divisible by p), write r=G b, s=G c with (b,c)=1. Mark the triple by ε=(bc/p). If all three are divisible by p, mark it +1 instead: after dividing the denominators by p the only triple for 2 is (1,2,2) up to order. Then:

* on the one-odd source ε=+1 exactly in depth 1, and ε=−1 at every depth ≥2;
* every all-even triple has ε=−1.

Proof. Let t be the remaining denominator. If r,s are p-free then t=pz. Clearing the equation gives `pz(b+c)=(2z−1)Gbc`; hence p|2z−1. Set m=(2z−1)/p. If r,s are divisible by p then take z=t and m=2z−p. In both cases `z(b+c)=m G′bc` with G′ respectively G or G/p, and (z,m)=1. Thus z=dbc, m|b+c, G′=d(b+c)/m and p∤bc (in the first case from r,s; in the second from z). Here m is odd and positive. For every odd divisor f of bc, reciprocity gives `(f/p)=(−m/f)`: p≡−m or pm≡−1 mod f. Consequently for m≡3 mod 4 this equals (f/m), and for m≡1 mod 4 it equals (−1/f)(f/m). Also `(bc/m)=(−1/m)` by m|b+c, including the convention at m=1.

If d even all denominators are even; if d odd, precisely one is odd by separating bc even and odd. With d even we have m≡3 mod 4, and m≡7 mod 8 if bc is even. Thus ε=−1 including the factor 2, since (2/p)=1. With d odd and bc even the depth is a=v₂(bc); m≡3 mod 8 for a=1 and 7 mod 8 otherwise. Hence ε=−(2/m)^a. Finally for d and bc odd, m≡1 mod 4, ε=(−1/bc), positive exactly when b+c≡2 mod 4, i.e. at depth one. This proves the theorem.

Let R₄ count ordered ES triples and W⁻ count ordered negative marks at 2/p. For each odd u>p/2 write `K/B=2/p−1/u` in lowest terms, B odd. Define `L_j(u)=#{e|B² : e≡−B mod 2^j K}`. Then the exact conservation formula is

    R₄ = W⁻ − 3 Σ_{u odd >p/2} L₂(u).

Indeed the two even denominators at u are `(e+B)/K,(B²/e+B)/K`; both have depth ≥j iff e contributes to L_j. Thus the exact-depth correction is `3 Σ_u (L_j(u)−L_{j+1}(u))` for every j≥2. The factor 3 chooses the odd slot, with order of the other two already counted, including ties. These sums have finite support by the usual sorted-denominator bounds. All-even triples halve bijectively to ES. The §10 replay also checks the sign rule on the one-odd source.

**Comparisons and gap (Assessment).** `Z62_PARITYF.md` §1 gives the master equation, and `notes/z84/EGYPT_DESCENT.md` Lemma 2 gives the negative orientation on pre-existing numerator-four solutions. Its dyadic tower merges equal coordinates modulo 2; the present equality counts exact depths *before* halving, with a sign determined on the numerator-two source. `notes/z75/PROOF_WILD.md` §1 item 4, `EGYPT_DESCENT` §6, `notes/z85/DESCENT.md` and `notes/z86/ESCAPE.md` use splits/merges or rerootings, not the simultaneous level product and its quadratic marker. `notes/z79/LOWER_TAIL.md` on doubling from 8 to 4 concerns the all-even subcount; `notes/z91/AMPLIFY.md` §9 combines ratios at common levels without this same-squareclass half-power transfer. I found no earlier proof of strict excess in the displayed formula. Crucially W⁻ itself includes the sought solutions: without an *independent* lower bound beating the depth correction, conservation does not force any. The new 2521 exit is a direct recovery from two one-odd triples, not a proof of universal transfer. No standard conjecture supplying either missing inequality identified. F1–F4 as in §9, with T1 entering via the primitive Legendre orientation at p, not by denying ES at composite squares.
