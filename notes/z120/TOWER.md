# z120 TOWER — exact gcds and interpolation in a single prime tower

## §0

Result: At one prescribed prime, an entire finite list of eligible exact Type I gcds occurs with arbitrarily many completions of **one common smallest denominator** on a progression of odd powers in any odd phase. Mixed patterns, both clean edges and local digits can be synchronized. Label: PROVED rel. Murty–Petersen, the linear sieve and classical inputs in §3. Every intermediate valuation at once: PROVED rel. also to Dedekind GRH as specified in §4.
Result: No two-row reciprocal line, even with arbitrary signed weights, descends from the explicit large-parameter Liu supply to a fixed base triple. The stronger common-denominator supplies can have the same defect. Label: PROVED (elementary, §§6–7).
Scope: Powers of a fixed prime p≡1 (8); not a theorem at exponent one. No ES proof or disproof. No external priority claim.
Review: none
Triage: BARRIER-SCOPED (plus positive prime-power theorem; not a record claim)
STATUS delta: none

The aim was to get back to **ordinary** denominators at p. The point of increasing the exponent here is that it lets one turn *whole prime powers* on or off inside a single occupied window, not merely generate a subgroup there. The same operation lets one test exactly what extra information the supply buys at exponent one.

| Screen | Test |
|---|---|
| F1 odd squares | Only mixed patterns are used at even exponents; the two clean edges use odd exponents. The sign obstruction appears in (2), before lifting. |
| F2 numerator 8 | The whole strengthened supply works also for 8 at 241, where there is no base solution. 131 is outside the prime hypothesis. No inference to C-even ★. |
| F3 composite zeros | No inference to Type II at 4545. The local sign uses one prime. |
| F4 restricted primes | All base triples as targets; no assumption on ★, the b=1 line or a prime modulus at the base (3361). |

B1–6 / `FRONTIER.md` §§2–4,7: unbounded powers and primes, one fixed base, no transfer of main terms, signs, local cylinders or average estimates to exact hits. Compare `notes/z93/DIRECT.md` §§4–8 (power marks at a fixed height; chords of 2/p donors), `notes/z100/MULTIPLE.md` §§1–3 (fixed reciprocal midpoint), `notes/z108/GEOM.md` §§1–2,8,11 and `notes/z110/CONTACT.md` §§6–10 (sector and rate requirements; no such sector hypothesis here). Source: Liu II, Zenodo 25677214, §§2,4,6, cached `25677214.md`, unrefereed. The proof of the new supply below does not assume his multiplicity or quaternion theorem.

## 1. The supply theorem

Fix a prime p≡1 (8), χ the Legendre symbol mod p. Take **any** progression of positive e of fixed parity. Fix D,J≥1 and a finite list of requests. A request specifies:

* numerator h=4 or 8, exact gcd g≥1 prime to p, and K=hg;
* the sign σ=±1 of the prime offset q mod p (one may prescribe **any** unit class mod p^D of this sign); the same q can be used for every request of the same class;
* any p-unit c mod p^D, for the C label of §2; and b=e−j, where the desired denominator valuations are (0,j,e).

Use the following table. Here b must lie in [0,e].

| e | b | condition |
|---|---|---|
| odd | odd (including b=e, Type I) | χ(g)=−1; either σ |
| odd | even (including b=0, Type II) | σ=−χ(g) |
| even | odd | σ=−1; any g |
| even | even | forbidden |

**A. Finite patterns.** For b take any fixed integer affine function of e per request, valid on the progression eventually. There are arbitrarily large prime offsets q as above and a common infinite subprogression of e such that at **every sufficiently large e on it**, for every request there are ≥J distinct unordered positive solutions of `h/p^e` as specified, all with smallest denominator

    x = (p^e+q)/h.

Multiple offsets in the same class may equally be requested. They may all be taken in `(X,(1+η)X]` for any fixed η>0 and all sufficiently large X. One can in particular take e≡1 modulo an arbitrarily large prescribed modulus. No assertion that e=1 is on the subprogression.

**B. All patterns.** With the additional GRH input of §4 one needs **no list of b's**: for each request (h,g,q-class,c) all b allowed by the table work simultaneously at each such e. Thus for instance at a single q of square class σ=+1 and odd e, one can take every b=0,…,e and every one of any prescribed finite set of nonresidue g's. This includes both clean types at one x with the same exact gcd, as well as all the genuinely mixed types. In either A or B the finite list may include every c and every q-class of interest. There is no almost-all-p qualifier.

Liu II §4 gives a much more quantitative large multiplicity with no gcd prescription. His §6.1–2 realizes an eligible gcd by moving to `p s²` with a **different** prime s. Here the prime support stays `{p}`, and the clean gcd spectrum on the union of any odd exponent progression is exact. The least eligible Type I gcd need not occur at exponent one.

## 2. Trading one exponent for actual prime-power divisibility

Put P=p^e, s=p^b. Use positive p-units A,B,C:

    KABC = P A + s B + C,          triple (gBC, p^(e−b) gAC, P gAB).

This is the two-gap parametrization of Liu II §4.1. In a triple with this valuation pattern (minimum 0, maximum e), after stripping p from the denominators, divide their lcm L by each stripped denominator, giving A,B,C. They are pairwise coprime: if a prime divided two, the cleared equation `hL=PA+sB+C` would force it to divide all three, contrary to minimality of L. Hence `L=gABC` with g the actual gcd. Conversely pairwise coprimality gives the claimed gcd and summation proves the equation.

Set `q=KBC−P`. Our sufficient tests, with q a prime coprime to pK, are

    KC | P+q,       B=(P+q)/(KC),       (B,C)=1,
    K C² ≡ −P s mod q.                                                (1)

Indeed `qA=sB+C` is soluble integrally by multiplying by the unit KC mod q. Positivity is automatic. A prime common to A and B or to A and C would divide both B and C. B is a p-unit. So is A if b>0; for b=0, `p|A` would give `q≡−KC² mod p`, excluded by σ=−χ(g). Finally `q<P` makes x uniquely smallest: the residual sum is `q/(Px)<1/x`. At fixed g and b each unordered triple accounts for at most two C choices by the labelled lcm construction.

The elementary sign calculation for a prime q in (1) is

    (−K/q) = −χ(g)^e = (p/q)^(e+b) = σ^(e+b).                       (2)

Indeed `q≡−P mod K` and the odd character of `ℚ(√(−K))` has conductor dividing K; also `χ(K)=χ(g)`. This gives the table. At b=e the gcd restriction holds even without primality of q: use the same Jacobi calculation on q, coprime to KC since `q=KBC−P`, and `(KCA−s)q=Ps+KC²`. This is the clean Type I necessity. For e and b both even, the same calculation precludes the indicated pattern. The maximum valuation in a clean Type I triple is automatically e, since exactly one term has negative p-order.

On the clean edges the simultaneous local content is explicit. For e≥D, `B≡q/(KC) mod p^D`. At b=e, `A≡C/q`, so `−B/A≡−q²/(KC²)`. At b=0, `−(KAB−1)≡−B/C≡−q/(KC²)`. For h=4 these are orientations of `I_e,J_e` of Liu II §4.6 respectively. **Every nonsquare class modulo p^D** occurs on each edge (at eligible g) at one common e by varying c with q fixed, σ=+1. This differs from `notes/z78/R17_PUSH.md` §2's density of centres without the simultaneity and gcd requirement. It says nothing about filling the much deeper actual cylinders of depths e and (e+1)/2.

## 3. Proof of A — whole blocks in one window

Freeze one sufficiently large exponent E on the original progression. Start a period M divisible by its step, by 2 and by the orders of p modulo every K. For a group of requests sharing q, write K₀ for the lcm of those K. Require

    q≡−p^E mod K₀,        q in the prescribed class mod p^D.

All q are 3 mod 4. Let R be the squarefree product of odd primes dividing `pK₀` at which these requirements force q≡1. Write `a=max(2,φ(R)−2)`. We use blocks of k distinct odd primes ℓ with `k>4a`, **one disjoint block for each desired C**; take 2J blocks per request. Choose all these primes in one sufficiently high dyadic interval by the fixed-AP PNT. They exceed `Mp^E+M+1` and all K. Thus no ℓ divides another's ℓ′−1. In each block one prime has class c modulo p^D, all others have class 1. Write

    w_ℓ=v_ℓ(p^(ℓ−1)−1)≥1.

At **all** blocks impose on **every** q the further congruences `q≡−p^E mod ℓ^(w_ℓ)`; in particular ℓ∤q−1. The next lemma allows q to be chosen so that in each of its own blocks the squares of the primes *other than the class-c prime* generate all squares mod q; take k larger if necessary so there are >4a of these primes.

**Prime selection lemma.** Let F be the modulus of the fixed reduced class above (including all ℓ powers), with q≡3 mod 4. The odd primes forced to divide q−1 are just those dividing R. In each of finitely many disjoint blocks of >4a primes dividing F but not R, the squares may be required to generate the squares modulo q, for ≫`X/log² X` primes q in the class in the stated interval. Constants may depend on all fixed data.

*Proof.* Mark one generator prime l per block. For each prime r|R require l not an r-th power modulo q. To see the simultaneous condition, over `ℚ(ζ_F)` adjoin all `l^(1/r)`, r|R. At fixed odd r the different l are Kummer independent: a nontrivial product with exponents between 0 and r−1 has irreducible radical binomial by the valuation at one l, and its real r-th root generates a nonnormal extension of ℚ, so is not in an abelian field. Distinct r give relatively prime degrees. Thus a lift of the prescribed cyclotomic automorphism can be chosen acting nontrivially on each such radical (it fixes ζ_r); every conjugate has the required property. In the full Galois field L so formed the group over `ℚ(ζ_R)` is abelian: the radical extension over `ℚ(ζ_R)` and the cyclotomic extension there are both abelian. This subgroup meets the chosen class and has index φ(R), **independent of how many block primes are added**. For R=1 use just the cyclotomic field.

Apply Murty–Petersen, *A Bombieri–Vinogradov theorem for all number fields*, Thm 0.2 (statement in `sources/uo/murty-petersen-BV-all-number-fields-eprint.pdf`, p.2) with base ℚ and this conjugacy class. The level is at least any θ<1/a, since the largest abelian subgroup meeting the class has index ≤φ(R). Sieve q−1 by odd primes not dividing F up to `z=X^(1/(4a))`. For squarefree d composed of these primes, `L∩ℚ(ζ_d)=ℚ` by disjoint ramification (L unramified outside F); hence class density times `1/φ(d)` is the required main term for `q≡1 mod d`. Take level `X^(3/(4a))`, sieve parameter 3. The lower linear sieve (e.g. Friedlander–Iwaniec, *Opera de Cribro*, Thm 11.13; Mertens) gives ≫`X/log² X`: the local weights `1/(r−1)` have dimension one and the summed errors are `≪X/log^4 X` by that theorem of Murty–Petersen, using both endpoints. Compare `UNIT_ORBIT_ES.md` §§2.2–2.4 for the rational-class version.

In any block of m>4a generators the index of the group they generate has no prime divisor r|R, by the marked prime test. Every other odd prime divisor of that index would be ≥z, giving image size `≤(1+η)X/z`. Only `O(Y^(1+1/m))` primes can have image size ≤Y: among products with each exponent from 0 to `⌊Y^(1/m)⌋` there is a collision, and there are `O(Y)` nonzero difference vectors, each giving an integer of log size `O(Y^(1/m))` after clearing denominators. Unique factorization makes those integers nonzero. This is the Gupta–Murty count. With the indicated Y it costs a power saving on X. Removing the exceptions in every block leaves index ≤2; since q≡3 mod 4, squaring the subgroup gives all squares. ∎

Choose the distinct q's. Enlarge M by lcm with every q−1 and every ℓ−1. Still ℓ∤M. For a block put `C=∏ℓ^u_ℓ` with `u_ℓ≥w_ℓ`. For the class-c prime require `u_ℓ≡1 mod φ(p^D)`; fix this exponent first. The second test of (1) at E is then attainable by the other exponents, by (2) and the lemma; exponents can be increased by q−1. For `e=E mod M` this test persists since b is integral affine. It remains to pay for these exponents in **actual** `p^e+q`.

For `e=E+Mt`, the powers of `p^M` fill `1+ℓ^w_ℓ ℤ` modulo every higher ℓ-power, since `v_ℓ(p^M−1)=w_ℓ` and each ℓ-th powering raises that valuation by one. Thus by one class of t modulo `ℓ^(u_ℓ+1−w_ℓ)` one can force `v_ℓ(p^e+q)=u_ℓ` exactly, using the q assigned to this block. The choices are independent by CRT. Since ℓ∤K this ensures both divisibility and `(B,C)=1` in (1). Disjoint supports give distinct C's. The resulting infinite exponent progression proves A. No assumption about Wieferich primes enters.

**All b without GRH if square factors of the gcd can change.** Add a spare generator block per q, all its primes 1 modulo p^D, with the same prime selection. When lifting, force valuation ≥`2(q−1)` in `P+q` at every spare prime. This is possible on the same principle, and the old exact payments stay valid. For *any* b with the indicated sign at this q take a product U of the spare primes, with exponents between 0 and q−2, such that `K U²≡−P s mod q`. Replace g by `gU²` and use C=1 in (1). Thus all b can be supplied at once, with exact gcd in the original square class (and unchanged modulo p^D), as well as the original exact-g requests. This variant does not prescribe C digits. The difficulty at fixed g is that whole powers, **not independently chosen portions** of those valuations, must go into C to preserve coprimality with B.

## 4. Proof of B — one squarefree divisor bank serving every b

Here we do not use A's prime selection. We use Dedekind GRH only for `ℚ(ζ_r,p^(1/r))` at odd primes r. This is the same input as in `notes/z108/GEOM.md` §11 (see its erratum, `notes/z99/LIT_UPDATE.md` §1 and `notes/z113/LIT.md` §3 on the external Lean checks, unrefereed; no formalization here). The point of the argument is to put **all** square residues into an actual box of *unitary divisors*, not just the subgroup. Crucially, one need not have chosen the exponent before making the box.

Use E, the **initial** M and the q classes modulo `p^D K₀` of §3. Put `Y=X³`, fix `0<β<α<1/4` and `0<η≤1` (reduce η if needed). Write `H=φ(p^D)` and choose a primitive root v modulo p^D.

### 4.1. Pool of primes

There are `L≫Y/log²Y` primes ℓ in `(Y,2Y]` with

    ℓ≡3 mod 4,    ℓ≡v mod p^D,    (ℓ−1)/2 free of primes < Y^α,
    p primitive modulo ℓ.                                             (3)

For the first three conditions use the ordinary Bombieri–Vinogradov theorem and the lower linear sieve, weights `1/(r−1)` off 2p as in §3, level `Y^θ` with `2α<θ<1/2`. The condition at p already excludes `ℓ≡1 mod p`. Quadratic reciprocity gives `(p/ℓ)=−1`. A failure of primitivity costs an odd prime `r≥Y^α` dividing the index of p, i.e. ℓ splits completely in the displayed degree `r(r−1)` field. Here r≠p for large Y; Eisenstein over the cyclotomic field at p gives the degree.

For `r≤√Y/log⁶Y` use the GRH prime ideal theorem: after dividing by the degree, the bound per r is

    ≪ Y/(r(r−1) log Y) + √Y log²(2prY).

This follows also with the extra log in the prime ideal error since the log discriminant divided by the degree is `O(log(pr))` by the cyclotomic discriminant and the relative power basis. The sum is `o(Y/log²Y)`. For `r>√Y log²Y`, ℓ divides some `p^i−1` with `i≤2√Y/log²Y`; the product has log `O_p(Y/log⁴Y)`.

It matters here to save another log in the middle range. For each remaining r write `ℓ=2rm+1`. Then m is `Y^α`-rough. Upper-sieve m and `2rm+1` by primes below `Y^δ`, for a sufficiently small fixed `0<δ<min(α,1/100)`; the ordinary dimension-two upper sieve gives `≪_δ Y/(r log²Y)` possibilities. Indeed at every odd sieving prime the two forbidden classes are distinct since r is larger; the product bound is `≪1/log²Y` by Mertens, and at level `Y^(1/4)` the sum of absolute squarefree remainders is `≪∑_{d≤Y^(1/4)}2^ω(d)≪Y^(1/4) log Y`, negligible. The sum of `1/r` over this band of primes is `O(log log Y/log Y)` by PNT or Chebyshev and partial summation. This proves (3).

### 4.2. Avoid the lifting exception and retain cancellation

For all but `O(log²Y)` primes q in the offset interval, **every** nonprincipal character ψ mod q has

    |∑_{ℓ in pool} ψ(ℓ)| ≤ L/100.

Indeed the multiplicative large sieve (primitive characters; q prime) bounds the sum of squares by `O((Y+X²)L)`. Also, for all but `O(X^(3/5))` primes q, at most `L/100` pool primes satisfy `q^(ℓ−1)≡1 mod ℓ²`. For each ℓ there are just ℓ−1 such residues mod ℓ². Products of five q's are `<ℓ²` for X large, distinct for distinct multisets, and still satisfy that congruence, so there are at most `O(ℓ^(1/5))` bad q's at that ℓ. Sum and apply Markov. The fixed-AP PNT now permits the choice of all requested q's outside both exceptions.

For a given q use the subpool on which

    (−q/ℓ)=(ℓ/q)=(−1)^E,       q^(ℓ−1)≢1 mod ℓ².                     (4)

Here both primes are 3 mod 4. The subpool has size ≥0.48L. For any nontrivial character ρ of the squares mod q the mean of `ρ(ℓ²)` there has absolute value <1/10. Indeed the character on all units is neither principal nor quadratic (q≡3 mod 4). Projecting to the specified Legendre class uses two nonprincipal character sums, and the deleted ℓ's cost ≤L/100.

### 4.3. Binary coverage, not arbitrary powers

For each q take `N=⌊Y^β⌋` independent uniform samples from its subpool. With positive probability, after deleting `o(N)` samples per pool, all the following hold:

1. Across **all** chosen q's the remaining ℓ's are distinct and the odd numbers `(ℓ−1)/2` are pairwise coprime.
2. In each remaining list of length n the mean of `ρ(ℓ²)` has absolute value ≤1/3 for every nontrivial ρ.

Indeed for one pair, even from different lists, the probability of a shared odd prime is `O(log⁴Y/Y^α)` by counting at most `O(Y/d)` integers ≡1 mod d in the interval for each prime `Y^α≤d≤2Y`, and using the size of the pools. This includes repetitions. So the expected number of bad pairs is `o(N)` and Markov allows deletion of `o(N)` samples. Before deletion failure of the 1/4 bound for any fixed character has probability `O(exp(−c₁ N))` by the bounded-variable Hoeffding inequality on real and imaginary parts. A union bound over `O(X)` tests and the small deletion give the assertion.

Use the subsets of one remaining list and let C be their squarefree product. For every unit class c mod p^D and every square u mod q, the number with

    C≡c mod p^D,        C²≡u mod q

is `(1+o(1))2^n/(H·(q−1)/2)`. In the product of the two groups each random bit contributes either `(1,1)` or `(v,ℓ²)`. For characters λ,ρ on the two groups the normalized Fourier coefficient is

    ∏_ℓ (1+λ(v)ρ(ℓ²))/2.

For nontrivial ρ, its squared absolute value is ≤`(2/3)^n` by AM–GM and item 2. Otherwise for nontrivial λ it decays exponentially since v generates the fixed first group. Fourier inversion gives the claim, uniformly over both targets. No rate uniform in D is used.

### 4.4. Simultaneous payment

At each retained ℓ require `p^e≡−q mod ℓ` for its assigned q. By (3) this is one class modulo ℓ−1, of the prescribed parity by (4). It can be refined modulo `ℓ(ℓ−1)` to force `ℓ∥p^e+q`. If `p^(ℓ−1)≢1 mod ℓ²`, avoid the one bad lift. Otherwise **every** lift works because of (4). The refined moduli have pairwise gcd 2: use item 1 and the common dyadic interval of odd primes. Their gcd with the initial M is also 2 for large X. Hence CRT gives a progression with `e≡E mod M` and all these payments.

For any sufficiently large e on it, K divides `P+q`. Every C of §4.3 is prime to K and uses only primes occurring **exactly once** in `P+q`. Thus (1)'s first line holds. For **each** allowed b the second line asks for the square `u=−P s/K mod q`, a square precisely by (2). The binary coverage supplies more than 2J such C's in every c. This proves B. Quantitatively the step is at most `exp(O(N log Y))`, and the counts per b,c,g,q are at least `exp((log 2−o(1))N)`; constants may depend on the fixed list. This does not improve the unrestricted multiplicity scale in Liu II §4.

## 5. Arithmetic extrapolation: a working division and a missing coincidence

There is a different interpolation from taking a line through the normalized fractions. At a *common* positive offset q≡3 mod 4 prime to p (now composite q is allowed), write `X_i=(p^i+q)/4` and work at h=4. Each primitive row of §2 anchored there supplies an **integer charge**

    d_i = g C²,       d_i | X_i²,          4d_i ≡ −p^(i+b_i) mod q.   (5)

Conversely set `G=(d_i,X_i), g=G²/d_i, C=d_i/G, B=X_i/G`. Then g is integral prime by prime, `gBC=X_i` and B,C are coprime. Equation (5) pays for `A=(p^b_i B+C)/q` by the same multiplication as in (1). At b_i>0 all three labels are p-units; at b_i=0 the identity still gives a solution, whether or not A is a p-unit. No assumption of exact support at b_i=0 is needed in this direction.

**Extrapolation test.** Take two actual rows at `i=1+M`, `j=1+2M` with M positive. If

    d_i | d_j | d_i²,         2b_i−b_j = 0 or 1,                        (6)

then the charge `d=d_i²/d_j` gives ordinary ES at p. Indeed it is an integer dividing both charges. A common divisor of `4X_i,4X_j` divides `p^M−1` (subtract and cancel p), hence divides `p+q`. Consequently `d|X_1²`. The congruence in (5) divides as well, since q is prime to all charges; the exponent becomes `2(i+b_i)−(j+b_j)=1+2b_i−b_j`. Apply the converse at exponent one. This works with unequal gcds and **neither charge** having the desired residue initially. The test uses no known base divisor as input.

Here are actual joins (selected by reverse exploration, so not evidence for a supply theorem). In each pair both input rows are mixed, neither input charge has either base residue, and the two input gcds and output gcd are all different:

| p | q | M | b_i,b_j | d_i,d_j | g_i,g_j → g |
|---:|---:|---:|---|---|---|
|409|7|1|1,2|2,4|2,4 → 1|
|2521|55|88|9,18|2576,414736|161,49 → 1|
|3361|599|60|9,17|990,17820|990,495 → 55|

**How close the supply gets.** In A and B one can simultaneously use **any fixed finite list** of indices `e=E+iT`, i positive, on a progression of the same T divisible by the initial M of §3. E may be 1. In A give each new request its own blocks, choosing ℓ larger than the indices too. Take T a multiple of the enlarged M. The lift with `p^(iM)` still has exact starting depth `w_ℓ`. In B take a separate sample list per (q,i) and perform the same joint deletions. The congruence for `E+iT` at ℓ is soluble with T a multiple of the initial M, because `ℓ(ℓ−1)/2` is coprime to iM by roughness. The CRT thus works on the common parameter. Nothing requires changing q with i. In particular with E=1 and i=1,2 we can demand all b pairs in (6) at once, with many choices at each coordinate.

One may even take `≫N/log Y` consecutive positive indices in B for fixed requests and J. For each q partition the original N samples into chunks of length `⌈C₀ log Y⌉`, ignoring the last incomplete chunk. Take C₀ sufficiently large depending on the fixed data. The Hoeffding argument holds simultaneously on all chunks with pre-deletion bound 1/4. Discard chunks losing >1/20 of their members; only a vanishing fraction is lost. Remaining chunks have bound ≤`(1/4+1/20)/(1−1/20)<1/3`; taking C₀ large gives (by the same Fourier bound) more than 2J completions per class and b even **within** a chunk. Assign the indices to retained chunks after deletion. They are below the roughness threshold. The CRT step for T is still `exp(O(N log Y))`.

**What is not obtained.** For (6) the actual valuation overlap is essential. For example B can retain a common mandatory ℓ in each list (or chunk), all different across lists, by conditioning its bit to 1. This translates the Fourier law and removes only one term from the exponential estimate. The marker is larger than p+q, and private to that list among the selected C's. Thus no such pair from different lists satisfies the divisibility in (6). More generally even arbitrary rational products `∏d_r^a_r`, `∑a_r=1`, from these supplied rows cannot yield a positive integer supported below Y: the order at each marker is twice the sum of coefficients in its list. Cancellation at all of them would give total zero. This last assertion permits even changing q, but not drawing more factors from elsewhere than the charges. Conversely, strengthening (6) to *equal* charges and the same clean type permits reverse coding any base solution at the same q: choose M to preserve its charge divisibility and residue by multiplicative orders. It does not force the first solution.

**A precise phase falsifier.** Call a pair strict if both `−4d_i,−4d_j` avoid **both** base residues `p,p² mod q`. Even allowing all positive charges, composite q and unrestricted initial gcds, strict (6) with `q<p` and `M→0` in the profinite integers fails at 97 and 193. Here this phase means M is eventually divisible by each fixed integer.

Indeed put `d=d_i²/d_j, r=d_j/d_i`. Then `d_i=d r` divides both `X_i²,X_j²`, hence divides `X_1²`; also `r≡p^(M+b_i−t) mod q`, `t=2b_i−b_j`. These give finite lists for q<p. Along a subsequence freeze q,d,r,t. Now `d_j=d r²` must divide `X_1²` too, by taking the order of p modulo `4d_j` in the phase condition. Conversely, given `−4d≡p^(1+t) mod q`, `r∈⟨p⟩ mod q`, `d r²|X_1²`, and strictness, choose a fixed large `b_i` with `p^(b_i−t)≡r mod q`, put `b_j=2b_i−t`, and take M arbitrarily divisible. These give mixed rows by (5), since the congruence and divisibility at the two high powers are preserved. Thus the last divisibility is an exact test, not just a possible loss in the construction. Before that last test the surviving `(q,d,r)` are only `(15,2,28),(15,14,7),(39,17,4),(39,17,34)` at 97 and `(15,104,13)` at 193; none passes (§8). The range `q<p` is appropriate for the smallest denominator at p (§7); it need not hold at a secondary unit denominator. Without the phase restriction a pair exists even at 193 (§8).

## 6. No two-row line even with signed extrapolation

Here the weights need not be prescribed or small. Normalize each triple by taking coordinates `p^e/(hX_i)` summing to one. Allow arbitrary permutations, different exponents, valuation patterns and gcds. A line through two different normalized points contains the proposed target iff the determinant of their projective vectors and the target vanishes. The following holds for **every fixed positive rational target**, not just unit fractions.

**Theorem.** Consider any pairs of the following three types of projective rows, with all coordinates permutable:

    L = (1, 2d/p^j, p^(−e))                          0≤j≤e,
    L′= (1, (1+p^(−j))/(d p^(e−j)), p^(−j))          0<j≤e,
    G = (P[s(P+q)+KC²], q s(P+q), KqC²)              P=p^e, s=p^b, 0≤b≤e.

For L,L′ let d have a prime factor tending to infinity. For G require a prime q tending to infinity, prime to pKC. Let H be the smaller of the two depths (e for L and G, j for L′); suppose H→∞ and `log d, log(qKC)=o(H)` wherever relevant. Then eventually **no** line through two different such points meets the target. Thus there is no descent from any of these pairs by affine interpolation of the normalized reciprocals, not even by permitting signed weights and changing all output slots. For ordinary ES(p) there are only finitely many targets: order the denominators and bound the least by the number of terms left divided by the positive residual at each step.

**Application.** L,L′ are exactly Liu II (4.7),(4.6) respectively after clearing denominators. In his §§4.2–4.4 at a common supply parameter W every applicable depth is at least his h, while uniformly `log d=o(h)`. Indeed in his notation the auxiliary primes are in `(exp(Y)/2,exp(Y)]`, there are at most `Y^k` candidates at the chosen u, and `h≥u≫exp(Y)/Y^k` with `k log Y=o(Y)`. This uses no analytic lower bound on their count. His extra Type II construction with `d|p^e+1` in §4.5 is also L′ at j=e. G is the vector `(PA,sB,C)` of §2 multiplied by `KCq`. In A and B one can first choose all labels q,K,C used, then take all exponents sufficiently large on the final progression, ensuring the required size gap as X grows. In B this is uniform in b since all C's are drawn from a fixed finite set at that X. This is not a classification of all primitive triples at high powers.

### 6.1. From gaps to a polynomial identity

Suppose there were incidences along an infinite sequence; fix the row types and permutations. Treat the powers with positive exponents e,j,e−j,b,e−b used in these formulas as a finite vector of nonnegative exponent parameters (retaining their linear relations). The determinant is a fixed finite sum of signed powers of p with rational coefficients of height `exp(o(H))`; its exponents are integer linear forms in those parameters. Pass to a subsequence so that every parameter and every absolute difference of determinant exponents, divided by H, has a limit in `[0,∞]`. Group terms whose exponents differ by `o(H)`. **Each group vanishes separately**: after dividing out its least power a nonzero group has size between `exp(−o(H))` and `exp(o(H))` by common denominators. Distinct groups have gaps at least a positive multiple of H. The last nonzero group could not cancel.

Assign each parameter a nonnegative integer slope, zero on parameters of size `o(H)` and positive on the others, preserving the original linear relations and giving equal slopes to exponents within each group. To see existence, divide the parameter vector by H and project onto the kernel of this finite rational homogeneous system (including the vanishing parameters). The displacement is o(1), by a fixed right inverse on the image. All strict inequalities therefore survive, and rational approximation within the kernel and clearing denominators suffice. In particular each depth has positive slope. Substitute `p^m → p^m Z^(slope of m)` consistently in each row. Group cancellation gives a Laurent polynomial identity in Z. Multiply each row by a monomial so that its least occupied degree is zero. This preserves the identity and evaluation at Z=1 gives the original incidence.

### 6.2. No base points, then signs

For each polynomial row R(Z) the three components of `T×R(Z)` have no common nonconstant factor, where T is the target with fixed positive integral entries. Indeed in L,L′ the Laurent vector **before** the monomial shift is

    (1, u Z^(−a) (1+ε v Z^(−c)), v Z^(−c)),  c>0, a≥0,

with ε=0,1 respectively, v a pure p-power, u equal to `2d/p^j` or `1/(d p^(e−j))`. After shifting, the constant coefficient has at most two occupied coordinates (the first and third monomials have distinct degrees), so zero is not a common root. At any other common root the last Laurent coordinate would equal the corresponding fixed positive ratio z of T. Thus Z is a unit at any sufficiently large prime of d (extend that valuation to the algebraic numbers). But then the middle coordinate has nonzero valuation there since `1+ε z` is a fixed positive rational. Impossible.

In G let `P′=P Z^a`, `s′=s Z^c`, `a>0,c≥0`. At a common root, in that row's order,

    P′ = q T₁/(T₂+T₃),      s′ = KC² T₂/[T₃(P′+q)].

Indeed `R₁=(P′/q)(R₂+R₃)` and `R₂/R₃=s′(P′+q)/(KC²)`. For large q the q-orders must be +1 and −1 respectively, impossible since the first forces positive order of Z. This proves primitivity in all cases.

Consequently the identical collinearity forces `T×R₁(Z)=λ(T×R₂(Z))` for a **constant** nonzero rational λ: proportionality over the rational function field reduces to this by coprimality in `ℚ[Z]`. Each coefficient vector of each row is nonnegative with at least one zero. For positive λ, every coefficient of `R₁−λR₂` has both a nonpositive and a nonnegative entry. Being parallel to T, it vanishes. This contradicts distinctness at 1.

For negative λ, every nonzero coefficient of `R₁+|λ|R₂` must be positive in all three entries. Thus the supports in degrees agree. If G occurs, at the top degree it has a singleton coordinate (the term `P′²s′`). Two G's are impossible. A two-entry coefficient in L or L′ has entry ratio involving a large prime of d to nonzero order: the pure Laurent coordinates 1 and `v Z^(−c)` never occur together. Hence it cannot supply the two missing entries of T next to a singleton. This excludes G and requires **both** L-type rows to have two entries at every occupied degree. Only L′ with a=0 does: for L there are just three monomials, and for L′ with a>0 the top coefficient is a singleton. For L′ with a=0 the top vector is `(1,u,0)` up to permutation, `u≤1/d→0`. A positive combination of two such top coefficients normalized to sum one has at least one coordinate tending to zero, not the fixed positive direction T. Contradiction. ∎

## 7. Many-row interpolation has a different obstruction

At a fixed e use **any number** of rows with the same smallest denominator `(P+q)/4`, in any permutations, and any nonnegative rational weights of sum one. For `q=o(P)` the smallest common denominator of the weights needed to reach an ordinary ES(p) triple is at least `P/(2p q)` for P large. In particular neither an unweighted mean of the entire selected high-multiplicity set of §4, nor any subcollection, can suffice when e is taken sufficiently large compared with the list size. This is a different bound from the two-row obstruction; it needs nonnegativity.

Indeed an ES(p) triple has least denominator x **strictly below p/2** (compare `ES_CONNECTIONS_TODO.md` Z0283). If two denominators are multiples of p, their sum of reciprocals is ≤2/p. Otherwise for the unique such denominator pk, clearing gives `p|4k−1`, so `k≥(3p+1)/4`. If the other two denominators were ≥(p+1)/2 their sum would leave at least `4/[p(p+1)]` unpaid, more than `1/(pk)`. Three multiples are impossible. Thus the largest target share `z=p/(4x)>1/2`.

Each input has one share `1−δ`, `δ=q/(P+q)`, and its two other shares sum to δ. Let a be the total weight placing the large share at the target's largest coordinate. Then `a(1−δ)≤z≤a(1−δ)+(1−a)δ`. Hence `0<a−z≤δ` for δ<1/2, by the upper inequality and `z>1/2`. If the common denominator is D then `a−z≥1/(4xD)`, proving the bound. The same argument works for many q in §1's interval with `η<1/p`: if a≤z the coordinate is ≤`z(1−δ_min)+(1−z)δ_max<z` since `δ_max/δ_min≤1+η<z/(1−z)` by `2x≤p−1`. Use the largest q in the bound.

Conversely with a fixed q and **given** a target, denominator `O_p(P)` suffices as P grows. Choose three different source triples, place one large share in each position and average each pair of minor-slot swaps. To achieve target shares z_i use total weights `(2z_i−δ)/(2−3δ)` on these three pairs, dividing each evenly. This is positive eventually and exact. Thus an unrestricted incidence with three or more source rows can simply encode the target, with no mechanism to select the weights. This reverse observation is not used in (6).

## 8. Checks, scope and next lead

**CERTIFIED, selected joins, controls and the two small strict-phase tests only.** One Python integer/Fraction engine, no independent replay. The join checks reconstruct the two input triples in full, check their actual reciprocal sums and gcds, recover the charges by `gcd(X,Y)²/gcd(X,Y,Z)` and check the output. The three outputs in §5 order are `(104,6135,638040)`, `(644,30252,1217643)`, `(990,5555,336066390)`. Direct enumeration of `h/p` orders `x≤y≤z`, loops `p/h<x≤3p/h`, then `1/R<y≤2/R` for residual `R=h/p−1/x` and tests the final reciprocal. It gives no triple for 8 at 131 or 241; at 2689 the least nonresidue is 13 but the least Type I gcd is 17 (compare `notes/z119/SWEEP.md` §2 on Kastoris). For the strict-phase checks the script loops through all `3≤q<p`, `q≡3 mod 4`, all `dr|X_1²`, testing the congruences, strictness and subgroup membership by cycling p, then `dr²|X_1²`. At 17 the eligible gcd 6 misses in Type I (Liu II §6.6), but at `17^5` already `(q,A,B,C)=(7,12000022854,59161,1)` gives it in the same prime tower.

```sh
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z120_tower.py)
```

**Gap (Assessment).** The prime selection in §§3–4 occurs **before** the exponent is chosen. It gets actual divisibility by moving that exponent independently at many primes. At e=1 this freedom disappears. In §4 even each individual bank prime is eventually larger than p+q. Interpolating charges rather than reciprocals does work in §5, but the valuation overlap in (6) is not forced. A sharper next test is to force a **nested charge pair without the profinite phase** across the two windows: write `d_i=d r`, `d_j=d r²` in (6), and permit the entire removed r to sit on **higher valuations at j**. Requiring both charges already to divide `X_1²` loses this option: at 193, q=15, `M=12`, `b_i=2,b_j=3`, the charges `1352,17576` descend to 104, but `17576∤52²`. The actual bound on r comes from `d r|gcd(X_i,X_j)²|X_1²`, not from a fixed small-factor sieve. A noncircular proof would need to select the overlapping prime powers before knowing d, and use the numerator-four budget: the abundance and synchronization theorems alone survive at 8/241. No such selection or proof of ES here.
