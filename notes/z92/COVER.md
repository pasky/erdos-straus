## §0
Result: The first negative layer can fail; even simultaneous coverage in large reductions of the actual divisor boxes need not lift over arbitrarily long initial segments. Label: PROVED (example, §3 rel. Mertens); CONDITIONAL on Dickson (§2 construction, relative inputs below)
Scope: A stress test for a pointwise proof, not a prime failure of ES, U₇ or the good-word conjecture; no upper height bound for the primes constructed.
Review: none
Triage: METHOD-CX
STATUS delta: none

## 1. First obstruction and target

At fixed hard prime p write N(t,s)=tp+s for coprime positive t,s; layer k=ts. A divisor f≡−1 mod 4k gives an integral Type II certificate: b=N/f, d=(f+1)/(4ts), 4stbd=tp+s+b, hence t|s+b, p+(s+b)/t=4sbd. Use denominators sbd, ptbd, ptsd. Such f must have negative Legendre sign at p, by reciprocity: (p/f)=(−st/f)=−1. Every prime factor r with negative sign occurs by layer r−1 at latest (take t=1, s=−p mod r), so the first negative layer occurs strictly below the least nonresidue. It has at least two negative factors with multiplicity in its offending row, since (N/p)=(s/p)=1. This suggests using the *first* such layer and the other orientations at that layer to force an exact hit. The Type I target on the very same row is also available: f≡−p mod 4ts (`EXP_OPEN.md` I-ac). Indeed if fb=tp+s and f=4tsd−j then

    4/p = 1/(sbd) + 1/(ptbd) + j/(ptsd).

Thus j=1 and j=p both work; the sign argument above is for j=1 only.

This fails at 908041 ≡1 mod 840. For k=1,2,3,4 the prime supports, listing p+k before kp+1 and omitting repeats at k=1, are (2,454021); (3,302681),(3,201787); (2,227011),(2,13,52387); (5,181609),(5,97,7489). All have positive sign. At 5 the p+5 support is 2,3,61,827 (positive), but 5p+1=2·3·11·68791 with the last two negative. Its divisor residues mod 5 are 1,2,3, missing −1 even for the unrestricted middle-letter word. Here p≡1 mod 20 so the two f targets coincide. The full p is soluble, e.g. (7,11,11948) gives p=7·11·11948−7−11948 with 4|11948. Thus this test does not use all layers.

## 2. Simultaneous high-resolution test

Try *all* layers; test whether full generation and coverage modulo every substantially smaller divisor can force either an exact −1 or a hit somewhere nearby. The relevant ET windows for k≡3 mod 4 are X=(p+k)/4 and Y=(kp+1)/4. Write B(Z;k)={a/b mod k : a,b|Z}; these are precisely products of the primes of Z with arbitrary integer exponents in [−v,v] for v their multiplicity. −1 in B(X;k) or B(Y;k) suffices for ES; −1 in B(pX;k) is **equivalent** to a solution containing X (`notes/z84/SUMPROD_EXPAND.md` §1). On a finite strip even the following is consistent.

**Proposition (CONDITIONAL on Dickson for linear forms, rel. Dirichlet, `Z66_UCOVER.md` Thm T, ET Prop. 1.9 as used in `notes/z86/WILD.md` §4).** There exist a fixed least nonresidue q, a constant K, and δ(k)→0 such that for every T>K there are arbitrarily large hard primes p with this q and:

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

**Interpretation (Assessment).** The §2 construction decorates the sterile-profile argument of `notes/z86/WILD.md` §4 with full generators and high-resolution projections at *every* large row of the finite strip, unlike a split-only square mimic (`Z62_INVERSE.md` Prop 4), a bounded-shift word cascade (`Z68_U7O.md` Prop K), or a selected forced window (`notes/z84/BUDGET_MULTI.md`). Thus coverage in all those projections does not suffice, even given the first negative layer and both ET orientations. §3 rules out blindly extending this particular configuration to power-sized rows. It does **not** go in the direction ‘failure implies large boxes’: the actual hits may be isolated, and almost all large rows can be very sparse even at soluble p. The open step must exploit scarcity or individual residues, not assume all rows look like §2. In particular neither compactness of the profiles nor the height inequality gives the desired existential conclusion.

**Next attack.** On each fixed input try a two-endpoint inequality on the actual reduced fractions b/t above p/f, not another statement about large boxes. When f>2ts, b/t is a continued-fraction convergent since b/t−p/f=s/(tf) (coprimality from fb=tp+s). Here f can be as large as order p². For f≡3 mod 4 mark (−1−f)/4 mod ts on the interval [0,(p−1)/4]. ES follows if either endpoint is marked in any row. Seek control of the two boundary jumps together, using the determinant separation in §3 to account for overlapping interior marks. No such inequality is claimed.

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
