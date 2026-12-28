# z120 TOWER — exact gcds and interpolation in a single prime tower

## §0

Result: At one prescribed prime, an entire finite list of eligible exact Type I gcds occurs with arbitrarily many completions of **one common smallest denominator** on a progression of odd powers in any odd phase. Mixed patterns, both clean edges and local digits can be synchronized. Label: PROVED rel. Murty–Petersen, the linear sieve and classical inputs in §3. Every intermediate valuation at once: PROVED rel. also to Dedekind GRH as specified in §4.
Result: No two-row reciprocal line, even with arbitrary signed weights, descends from the explicit large-parameter Liu supply to a fixed base triple. The stronger common-denominator supplies can have the same defect. Label: PROVED (elementary, §§6–7).
Result: At three powers, two one-odd 2-rows and one 1-row at **different offsets** attain the exact joint phase set, including the dyadic budget, for all eligible q<p simultaneously. With neutral surplus, two actual input triples can be fixed in advance per family, only `p^o(1)` families needed. Label: PROVED rel. §3 inputs (§§14–15, no GRH); examples CERTIFIED (one engine).
Result: Exact order test for the non-profinite two-row lift (§9), common-offset three-row rule (§10), saturation there rel. Dedekind GRH (§11). Even all proper phase quotients can miss the joint test; §13 gives a four-only exit from one such quotient. Label: PROVED (elementary except §11 as stated there and Kneser in §13; finite controls CERTIFIED §§9–10,12–13).
Scope: Powers of a fixed prime p≡1 (8); sufficient descents, not a supply of successful joins at every p. No ES proof or disproof. No external priority claim.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [TOWER](../../data/z120/xreview/REVIEW_TOWER_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §§11,14–15: success at q is **equivalent** to a solution of 4/p with least denominator (p+q)/4 (§§7,15); this is an exact re-encoding through q<p, not an easier sufficient criterion.
> * Include Kummer theory and Gupta–Murty in A; B uses BV, large sieve and Dedekind GRH for ℚ(ζ_r,p^(1/r)), not Murty–Petersen. §11 offset counts also use Dirichlet GRH. Result 2 uses the Liu II §§4.2–4.5 sizes quoted in §6. Keep 2v+1≥r in §13's sufficient condition.

Triage: BARRIER-SCOPED (plus positive prime-power theorem; not a record claim)
STATUS delta: none

The aim was to get back to **ordinary** denominators at p. Increasing the exponent lets one turn *whole prime powers* on or off inside a single occupied window, not merely generate a subgroup there. For the descent read (5), (8), then §§14–15. The strongest supply fixes two actual triples before searching for the third. The obstruction that survives even that supply is (20), not a lack of mixed valuations.

| Screen | Test |
|---|---|
| F1 odd squares | Only mixed patterns are used at even exponents; the two clean edges use odd exponents. In §14 the two even powers use numerator **2**, and the donors cannot be halved. |
| F2 numerator 8 | §§1–4 work also for 8 at 241, with no base solution. §§10,14 use 2·2/1; §12 separates the targets at q=7, and under (16) switching the side rows to 4 is impossible at their offsets. 131 is outside the prime hypothesis. |
| F3 composite zeros | No inference to Type II at 4545. The local sign uses one prime. |
| F4 restricted primes | No assumption on ★ or a fixed ET line. Composite q allowed throughout the descents. §10 uses odd output charge before possible complementation and is tested at 3361. §§14–15 include even output charges too. |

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

**First-pass gap (Assessment; continued in §§9–15).** The prime selection in §§3–4 occurs **before** the exponent is chosen. It gets actual divisibility by moving that exponent independently at many primes. At e=1 this freedom disappears. In §4 even each individual bank prime is eventually larger than p+q. Interpolating charges rather than reciprocals does work in §5, but the valuation overlap in (6) is not forced. A sharper next test is to force a **nested charge pair without the profinite phase** across the two windows: write `d_i=d r`, `d_j=d r²` in (6), and permit the entire removed r to sit on **higher valuations at j**. Requiring both charges already to divide `X_1²` loses this option: at 193, q=15, `M=12`, `b_i=2,b_j=3`, the charges `1352,17576` descend to 104, but `17576∤52²`. The actual bound on r comes from `d r|gcd(X_i,X_j)²|X_1²`, not from a fixed small-factor sieve. A noncircular proof would need to select the overlapping prime powers before knowing d, and use the numerator-four budget: the abundance and synchronization theorems alone survive at 8/241. No such selection or proof of ES here.

## 9. Second pass: solving the extra-valuation problem in (6)

First pin `6a43cb99dd8aac968de19aa0a45844ad7a927023`. Keep q positive, 3 mod 4 and prime to p, and write `x=(p+q)/4`. The offset q need not be prime. This section decides existence of **some** M for a proposed pair, not by an unbounded search over the tower. It also distinguishes a genuine lifting failure from a collision between orders at different primes.

For an integer y>0 let `ρ(y)=∏ℓ^⌈v_ℓ(y)/2⌉`, so `y|z²` iff `ρ(y)|z`. Take proposed first and second charges `u|v|u²`. Put

    L=4ρ(u),   V=4ρ(v),   o=ord_L(p).

**Exact lift.** There is an M with these charges in (6), and `2b_i−b_j=t∈{0,1}`, iff

    u | x²,           r=v/u ∈ ⟨p⟩ mod q,         −4u ≡ r p^(1+t) mod q,
    gcd(V,p^(2o)−1) | p+q.                                            (7)

Here the first condition makes o defined. If it works one can take both rows genuinely mixed with `M<q+V≤q+4x²`, and there are arbitrarily large such M. Strictness is just the two further residue exclusions of §5. A new valuation at the second order means `V∤p+q`.

*Proof.* The first line is necessary by §5 without the profinite assumption. Since `L|p+q`, the first payment is equivalent to `M≡0 mod o`. Write `M=o m`; the second payment requires `(p^(2o))^m≡−q/p mod V`. The moduli L and V have the same support, `L|V|4u`. At each prime ℓ of V the base is 1 to depth `s_ℓ=v_ℓ(p^(2o)−1)≥1` (≥2 at 2). Its powers modulo `ℓ^a` fill the units equal to 1 modulo `ℓ^min(a,s_ℓ)`: powering by ℓ raises the depth by exactly one, also at 2 in this range. Their period is an ℓ-power, so the conditions on m combine freely. This gives exactly the last test in (7). The period in M divides `ord_V(p)`. Choose M at least `ord_q(p)` and less than `q+V`. Take `1≤b_i≤ord_q(p)` with `p^(M+b_i−t)≡r mod q` and `b_j=2b_i−t`. Both rows are mixed and (5) holds in both. ∎

Thus an overdrawn odd prime ℓ needs

    v_ℓ(p+q) ≥ v_ℓ(p^(ℓ−1)−1) + v_ℓ(o).

In particular if odd ℓ is the largest prime of u, `ℓ²∥u`, `ℓ∥x` and `ℓ²∤p^(ℓ−1)−1`, it automatically passes the extra test there. For an overdrawn 2 one needs `v₂(p+q)≥v₂(p−1)+1+v₂(o)`. In both tests o is the **joint** order. For `p=409,q=7,u=2704,v=u²` the first line holds with t=0 and the charges are strict. At `(L₂,V₂)=(16,64)` the local order 2 gives gcd 32; at `(13,169)` order 12 gives gcd 13. Both divide 416. Together `L=208,V=10816,o=12` give gcd **832**, impossible. Dropping the 13 entirely works: `u=16,v=256,M=2,b_i=b_j=0` gives actual clean Type II inputs, with `v₂(X_1),v₂(X_3),v₂(X_5)=3,2,5`. The output is at the ★ miss 409, not necessarily on that line.

**Finite check (CERTIFIED, one engine, §12).** For `q<p`, counting `(q,u,v)` once each, the numbers of strict (6) pairs with **some** extra valuation at j are

| p | 17 | 89 | 97 | 193 | 409 | 2521 | 3361 |
|---|---:|---:|---:|---:|---:|---:|---:|
| pairs | 0 | 0 | 1 | 1 | 33 | 15 | 24 |

The 97 and 193 phase failures are therefore recoverable only with extra payment in this strict rule. Forcing the *need* for extra payment at every prime would be false. The issue for existence remains that all of u is paid at the base even in (7). We next remove that requirement.

## 10. Three different powers, no numerator-four inputs

The new interpolation takes **two one-odd triples for numerator 2** and one triple for numerator 1. It can use actual charges **all three of which fail the base divisibility**. Even the two positive inputs may use disjoint and arbitrarily large sets of primes foreign to the base window. We give the four-only payment first, followed by a simultaneous supply and its precise missing correlation.

At numerator h and level e, write `Y=(p^e+q)/h`. A mark is a positive integer U with

    U | Y²,       −h U ≡ p^(e+i) mod q,       0<i<e.                   (8)

Here q is prime to p and h, and Y integral. It is an actual primitive triple: use §5 with 4 replaced by h, `g=gcd(U,Y)²/U`, and `C=U/gcd(U,Y)`. This works even for h=1,2. For h=2 and q≡3 mod 4, Y is even. When U is odd, g,C are odd, B even and A odd by `qA=p^i B+C`. Thus exactly the middle denominator is odd. Halving the denominators of such a row is impossible.

Take integers n,H≥1, and set

    a=1+nH,     b=1+(n+1)H,     c=1+(2n+1)H=a+b−1.

Use (8) at `(e,h)=(a,2),(b,2),(c,1)` with **odd** charges U,V,W respectively and indices i,j,k. Suppose

    lcm(U,V) | W | U V,        1+i+j−k ≡ 0,1 or 2 mod ord_q(p).      (9)

**Then ES(p) holds.** Indeed `D=UV/W` is an integer dividing both U and V. Every divisor common to `p^a+q,p^b+q` divides `p^H−1`, hence `p+q`. As D is odd, `D|((p+q)/4)²`. Dividing the actual congruences gives

    −4D ≡ p^(1+i+j−k) mod q.                                         (10)

At residues 1 or 2 use (5) at level one; at zero replace D by `((p+q)/4)²/D`, giving residue 2. Thus the factor 4 comes from `2·2/1`, and **oddness** lets one take the smaller divisor box. This gives no extra factor 2 to pay at eight. There is no need to test any base triple before trying (9). In particular `W=lcm(U,V)` is a forward trial on the two donor lists, with output charge their gcd. It does not impose equality of input gcds, charge sizes, slopes, signs or valuations.

**Forward search (CERTIFIED, selected joins only, §12).** We fixed a small prime-power pool for all inputs and formed the two side lists using the *high* common factors with the third level. No base hit or successful q was fed in. With W the lcm the following are first hits in that search. Neither U nor V nor W divides `((p+q)/4)²` in any row. All three are mixed. The last column is the output's three denominators.

|p|n,H|q|U,V,W|i,j,k|output|
|---:|---:|---:|---|---|---|
|97|4,140|3|15625,85,265625|1,1,2|25,970,4850|
|193|8,76|7|45125,36125,13041125|3,3,6|50,4825,1930|
|241|6,18|7|29,13,377|4,1,5|62,2169,134478|
|2521|6,132|55|181447,959077,6713539|4,7,11|644,1217643,30252|
|3361|3,84|3|493,15979,271643|1,1,2|841,974690,28266010|

**Where the extra factors live.** If a prime power divides both `p^a+q,p^c+q`, it divides `p^((n+1)H)−1`, and raising `p^(nH)≡−q/p` to n+1 shows it divides `p^(n+1)−(−q)^(n+1)`. On the b,c side the bound is `|p^n−(−q)^n|`. These can be much larger than p+q. They also show that **fixed n**, even with arbitrarily growing H, cannot carry arbitrarily large new primes at a fixed q. It is important to choose n as well as H in the next result.

## 11. The same three powers can realize the full set of possible phase triples at every prescribed offset

**Theorem (PROVED relative to the Dedekind GRH input of §4, Chebotarev, Kummer theory and the classical estimates below).** Fix p as before, and **any finite set of q's**, including composite q, coprime to p. One can in particular take every `3≤q<p`, `q≡3 mod 4`. Use the following convention to include an adverse control: target `h=4 or 8`, `q≡−p mod h`, side and central numerators `h/2,h/2,h/4`. Put `t=ord_q(p)`, Z the odd part of `(p+q)/h`, and

    E_h(q)={w mod t : p^w ≡ −h D mod q for some D | Z²}.

At **one common choice of n,H**, with H as divisible as requested, for each q take all triples of marks (8) on the grid of §10 with odd charges, `W=lcm(U,V)`, each charge containing a prime larger than any prescribed bound, foreign to `p+q`. The projection to `(i,j,k) mod t` is exactly

    { (i,j,k) : 1+i+j−k ∈ E_h(q) }.                                  (11)

In fact the sufficiency holds for each **actual** i,j,k in their interior ranges satisfying this test, simultaneously. Every such triple of indices has as many different realizations as requested, with arbitrarily many distinct foreign primes on each side. The estimate does not need q to grow with the number of requested triples. Formula (11) gives the upper inclusion even with `lcm(U,V)|W|UV`. Thus there is no further issue of compatibility of the discrete logarithms, the exponents on the grid or payment at the **foreign** prime powers. The issue is the three-way correlation on the *retained* part.

**A letter lemma.** Given a positive even modulus B divisible by pq, and a unit r mod q with `(r/q)=−1` (Jacobi), there are arbitrarily large prime letters ℓ such that

    ℓ≡r mod q,     ord_ℓ(p)=2m with (m,B)=1,
    −q/p ∈ ⟨p²⟩ mod ℓ.                                                (12)

Here q≡3 mod 4. To prove this, prescribe also `ℓ≡3 mod 4` and a nonsquare class mod p. At each odd prime l|B fix a compatible class giving a finite exact `s_l=v_l(ℓ−1)`, taking zero where possible. Let `T=∏_{l|B, l odd} l^s_l` and F a multiple of B and of the prescribing moduli, with no new primes. Fix one reduced lift mod F. It is 1 mod T. We can require both p and q to be T-th powers modulo ℓ in this class, even if q is a perfect power. Indeed let

    L=ℚ(ζ_F,p^(1/T),q^(1/T))

with the two real roots. Lift the cyclotomic automorphism to σ of L. It fixes ζ_T. If the two root multipliers are given by exponents u,v mod T, conjugation of σ by complex conjugation gives a lift with exponents −u,−v. The quotient acts trivially on the cyclotomic field with exponents 2u,2v. As T is odd we can correct both exponents to zero with a power of this quotient. Every conjugate of the corrected lift fixes the roots too. Use its conjugacy class.

For odd primes l∤B exclude complete splitting in `L_l=ℚ(ζ_l,p^(1/l))`. This field has the full affine group over `𝔽_l` by the degree computation in §4.1. It is disjoint from L: a nontrivial Galois intersection would have a nontrivial abelian quotient by solvability, but the maximal abelian subfield of `L_l` is cyclotomic of conductor l (translations form the commutator), and L is unramified at l. For each fixed finite cutoff Chebotarev and a union bound therefore lose a fraction at most `∑_{l≥3}1/(l(l−1))≤1/2` of the specified class. No joint disjointness of all the fields is needed. The tail beyond cutoff R has upper prime density `O(1/R)` among all primes: use the GRH and large-index product estimates of §4.1, now summing the main terms from R; in the middle range use Brun–Titchmarsh for `ℓ≡1 mod l`, giving `O(Y log log Y/log²Y)` in `(Y,2Y]`. Take R large after fixing L. Thus infinitely many ℓ survive.

At such ℓ, p is a nonsquare, and the index of its subgroup is exactly T: its l-part for odd l|B is the whole l-part of ℓ−1 by the power conditions; every other odd factor was excluded. Also `(−q/ℓ)=(ℓ/q)=−1`, and −q is a T-th power too. Hence the quotient `−q/p` is in the squares of the subgroup, proving (12).

**Construction of the grid, before choosing any retained charge.** Start B divisible by 2, all pq, all `ord_{(p+q)²}(p)` and the demanded divisibility for H. For each q choose two disjoint squarefree products of fresh primes, left and right, each having **every unit class mod q** represented arbitrarily often by nonempty subproducts. Indeed choose a prime by (12) in every negative Jacobi class; every positive class is a product of two negatives. Use separate primes even for identical classes, and insert pairs with product 1 mod q for any requested length. Require all primes larger than every p+q. Across all lists make the m's of (12) pairwise coprime by including previous m's in the letter lemma's modulus, **not** in the starting B.

Take H a multiple of the starting B. At each left prime require `p^H≡−p/q`, and `n≡−1 mod m`; at each right prime require `p^H≡−q/p`, and `n≡0 mod m`. This is possible simultaneously: `p^B` generates `⟨p²⟩` there, and the odd periods are pairwise coprime. Both n,H can then grow arbitrarily. Each left prime divides both `p^a+q,p^c+q`; each right prime divides both `p^b+q,p^c+q`. Meanwhile `(p+q)/h` divides all three high denominators Y at this offset by the starting B. This is the step that forces actual division without retaining the first charge. The potentially incompatible odd parts of n and n+1 have been assigned to different sides.

To verify coverage take any D dividing Z². For each i and j choose left and right products L₀,R₀ giving

    U=D L₀ ≡ −p^(a+i)/(h/2),      V=D R₀ ≡ −p^(b+j)/(h/2) mod q.

Both charges divide their high windows squared. So does `W=D L₀ R₀` at the third, by the simultaneous construction. Its congruence is exactly `−hD≡p^(1+i+j−k)` by division, as in (10). This proves sufficiency; the same calculation with `D=UV/W` gives necessity. Choosing the grid required **no** D as input. Invoking a particular successful D to choose the subproducts would of course be reverse coding, not a proof of ES. ∎

**What is supplied independently of base hits.** If `q≡3 mod 8` is prime and χ(q)=−1, at h=4 the set in (11) is nonempty: take `D=Z=(p+q)/4`, giving `w=1+t/2`. Hence *every pair* of the three phase coordinates has full projection. The central value here is usually the **wrong** one: when t>2 it is outside `{0,1,2}`. There are `≫Y/log Y` such offsets in `(Y,2Y]` for `Y=C log²p`, C sufficiently large, p sufficiently large, relative also to Dirichlet GRH. Indeed with a fixed nonnegative smooth nonzero weight supported inside `(1,2)`, weighted von Mangoldt summation on these classes gives the principal term `Y∫w/8` with error `O_w(√Y log(2pY))` by the smooth explicit formula on the four characters mod 8 and their twists by χ (the Mellin transform decays faster than any power; the usual unit-interval zero count is `O(log(2p(2+|t|)))`); prime powers cost `O(√Y log Y)`. The supply theorem allows all these offsets in the *same* grid. No uniform bound on the grid size is asserted.

## 12. Sharp adverse controls and replay

**Exact finite checks (CERTIFIED, one engine).** In the following controls, (11) can be realized without GRH, replacing the condition on fresh primes by *arbitrarily high valuations on two fixed foreign primes*. The two numbers in the last column are left and right primes.

|p,q,h|t|E_h(q)|letters|
|---|---:|---|---|
|241,7,8|6|3,4,5|383,647|
|241,7,4|6|1,2,3|383,647|
|2521,11,4|10|3,…,9|2543,2659|
|3361,11,4|10|3,…,9|3467,3659|

Indeed each letter ℓ is 3 mod 4, primitive mod q, and p is primitive mod ℓ with `p^(ℓ−1)≢1 mod ℓ²`, hence primitive modulo every power by lifting. The two odd numbers `ℓ(ℓ−1)/2` are coprime to one another and to `B=2 ord_q(p) ord_{(p+q)²}(p)`. Thus for any sufficiently large requested height J one can run the same CRT proof with `m=ℓ^(J−1)(ℓ−1)/2` and work mod `ℓ^J`. Use powers 1 through J as the high charge factors, or any interval of q−1 exponents ending at J to make both cancelled valuations large. This gives unbounded H for arbitrarily large J, not H divisible by every integer. The E columns are computed on all odd divisors of the squared base window.

In the first, third and fourth rows exactly the three useful residues are missing. Every pair of phase coordinates projects fully and even the **triple projects fully modulo every proper divisor of t** by (11), since the displayed interval covers each such quotient. The first is a genuine numerator-eight failure. The h=4 control there uses the *same* odd base divisors and changes the multiplier, translating the phase set by −2 since `2≡241² mod 7`. At 2521 and 3361 the obstruction is at that offset only. Thus pairwise synchrony, charges with exact valuation overlap, and all proper phase quotients do not force the last congruence. With §11's GRH input the same examples also allow completely fresh primes.

**Replay.** Same command as §8, `scripts/z120_tower.py`. For §9 enumerate `u|x²,r|u,v=ur`, test strict residues, the subgroup by cycling and the last gcd by modular powering. For §10 scan n=2,…,15, H=1,…,160, `3≤q<min(200,p)` in order, step 4 in q. With L the lcm of odd integers through 500 use all odd divisors of `gcd(L,p^a+q,p^(c−a)−1)²` on the left and analogously on the right, retaining only terms not dividing the squared base window. For each side take the least positive feasible i or j by cycling; in the centre try `k=i+j,i+j−1`. This search reads no base solution or list of base divisors. The checker reconstructs each of the three full input triples and the output with integer arithmetic, verifying the reciprocal sums by cross multiplication, exact valuation patterns, gcds and recovered charges. Largest searched exponent ≤4961, p≤4000 on this panel. The §12 letter checks use trial division, exact orders and modular powering only, not the enormous CRT indices. No independent engine.

**Self-check of first estimates.** In §3 the costly degree for the sieve is bounded by the cyclotomic index φ(R), not by the full field degree after adding the blocks; the abelian subgroup actually meets the selected class. In §4.1 the middle index range would cost too much with Brun–Titchmarsh alone; sieving the rough cofactor is essential there. The small-index errors sum to `O(Y/log⁴Y)` apart from the `O(Y^(1−α)/log Y)` main-term tail. In §4.3 collisions cost `O(N² log⁴Y/Y^α)=o(N)`, not necessarily o(1), so deleting samples rather than assuming no collisions matters. The proof of (12) only needs density relative to all primes and fixes the finite number field before taking the tail cutoff. No estimate here transfers a mean over base primes to a fixed base.

## 13. When a proper phase quotient really suffices for four

The preceding proper-quotient failures keep the numerator fixed. Now use an **eight** grid: two high 4-rows and one high 2-row as in §11. Let q be prime, `q≡7 mod 8`, `2∈⟨p⟩ mod q`, and put

    t=ord_q(p),   r=ord_q(2),   f=t/r,   v=v₂((p+q)/4).

**Four-only exit.** Suppose `2v+1≥r` and the charges satisfy the divisibilities of (9) with odd U,V,W. Then it suffices to have `1+i+j−k ≡ 0,1 or 2 mod f`, rather than mod t. Indeed with `D=UV/W`, `θ=1+i+j−k` we have `−8D≡p^θ` and D divides the square of the odd part of `(p+q)/4`. Choose `s∈{0,1,2}` with `θ≡s mod f`. Since `p^(s−θ)∈⟨2⟩`, some `0≤l≤2v` has `2^(l−1)≡p^(s−θ)`. Now `2^l D` divides the actual squared four-window and `−4·2^l D≡p^s`. Complement for s=0. At eight the corresponding exponents would be `0,…,2v−2` instead of `−1,…,2v−1`; the two lost endpoints matter.

**Sufficient condition independent of finding a triple.** Suppose further p generates the units mod q and `f=2m` with m an odd prime. Let Z be the odd part of `(p+q)/4`. Count prime occurrences of Z outside `⟨2⟩ mod q`, with multiplicity. At least `m−1` suffice for an ordinary 4-hit at this offset. At exactly `m−2` occurrences there is a miss iff every one lies in `p^±1 ⟨2⟩`. This uses the *whole-product* constraint; compare `notes/z84/BUDGET_MULTI.md` §2 on paid subgroups and optimal budgets for arbitrary negative letters without that constraint. No priority claim.

*Proof.* Write the quotient additively in base p modulo 2m. The logs of the occurrences sum to 1 since Z is p times a dyadic unit. The attainable logs of `−8D` for `D|Z²` form `m+1+S`, where S is the sum of `{−a,0,a}` over these logs a. The preceding dyadic correction works directly on any D. Conversely at `x=(p+q)/4` a four-hit gives `(qy−px)(qz−px)=(px)²`; one factor is `p^i d` with `i=0 or 1`, `d|x²`, so `−4d≡p^(2−i) mod q`. Write `d=2^l D`. Thus a miss means exactly that S avoids `m−1,m,m+1`. The stabilizer of S has odd order since 0 is present but m absent, and cannot have order m since S contains 0 and 1. Thus it is trivial. Kneser's theorem gives `1+2n≤|S|≤2m−3` for n nonzero occurrences, none of which has log m. At equality every two-letter partial sumset has size at most five, again by Kneser after grouping those letters. Some a is odd and hence a generator. Scaling by its inverse, a second letter not ±1 would, up to sign, be `2≤b≤m−1`; the partial sumset then contains the six distinct residues `0,±1,±b,b+1`. Hence all are ±a. The three omitted residues are `m,m±a`, so `a=±1`, and the converse is immediate. ∎

**All classes at 31.** At q=31, `16|p+31`, p primitive mod 31, **two** odd prime occurrences outside `{1,2,4,8,16} mod 31` are necessary and sufficient for completion at this window: here `m=3,r=5,v≥2`, and with just one its log is 1. In fact for the *direct window classification* drop primitivity of p and write a for its class in the cyclic quotient of order 6 by `⟨2⟩`, in any generator. The same proof with Z of total class a asks for S meeting `{3,3±a}`. At `a=±1` the same two-occurrence rule holds. At `a=3` there is always a hit. At `a=±2` exactly one or more occurrences of odd class suffice and are necessary. At `a=0` the only misses are all classes even, or (after deleting zeros) just `1,−1`. Indeed an occurrence 3 hits, ±1 together with ±2 hits, and three occurrences ±1 hit; use the total class for the remainder. These are fixed-window results, not a way to prescribe such a q at every p.

**Forward example (CERTIFIED, same engine).** At `p=155569≡169 mod 840`, q=31, the eight-window has **no completion**. The odd phase set is `7,8,9,17,18,19,27,28,29` mod 30. Searching just the proper quotient mod 6 gives `n=5,H=52`, orders `261,313,573`, charges `65,55,715`, indices `17,19,18`. The side search is §12 with numerator 4 instead of 2 and q fixed at 31; for the centre take the first positive index from its numerator-2 congruence, accepting phase 0,1,2 mod 6. Now θ=19 and `p^18≡2`, so l=0 pays four with D=5, yielding `(38900,195239095,1518960159100)`. As in §12 the engine cross-multiplies the actual high triples (largest exponent 573), and checks the eight-window directly on all divisors of `19450²`. This is not a failure of 8 at p globally.

## 14. Changing offsets removes GRH, and admits the full dyadic budget

Use distinct even powers a,b, and `c=a+b−1`. Take two different auxiliary primes R,S, prime to pq, and use (8) on this array:

|level|numerator|offset|charge|index|
|---|---|---|---|---|
|a|2|qR|U|i|
|b|2|qS|V|j|
|c|1|qRS|W|k|

Here as before `p≡1 mod 8`, `q≡3 mod 4`, `(q,p)=1`. Take `R,S≡1 mod 4`, `x=(p+q)/4`, `v=v₂(x)`. Insist on **odd** charges. Fix an odd prime L prime to `pqRS` with `L≡2 mod q`. For any `0≤d≤2v` use the following test on the two side lists:

    L^d | U,        U′=U/L^d,       W=lcm(U′,V).                      (13)

**Division.** Put `D=(U′,V)`. A prime power dividing all three numbers `p^a+qR,p^b+qS,p^c+qRS` divides `qRS(q+p)`, by `p^a p^b=p p^c`; it is prime to qRS and hence divides p+q. Apply this to each prime power of `ρ(D)` in §9's notation. Indeed D divides the square of each of the three numbers. Thus `2^d D | x²`. Dividing the congruences gives

    −4·2^d D ≡ −4UV/W ≡ p^(1+i+j−k) mod q.                           (14)

So the same three residues 0,1,2 suffice. The cofactor product RS is essential to this proof of division. L is an odd factor paid **on the left only** that can be replaced at the output by 2 with exactly the indicated valuation cap. No base triple need be inspected before testing (13).

**Theorem (PROVED rel. §3 inputs, no GRH).** Take any finite set of such q's, e.g. *all* q<p in the indicated class. Use at most four pairs R,S, one pair for each value of `((p/q),(2/q))`, and a separate L for each q. There exist choices and **one common triple of powers** as above such that, writing `t=ord_q(p)`, the set of actual interior indices i,j,k attainable by (13) for each q is exactly

    1+i+j−k mod t ∈ F(q)={w mod t : p^w ≡ −4y mod q, y|x²}.           (15)

In fact this holds with d fixed if y is restricted to `v₂(y)=d`. There are as many distinct realizations of each allowed triple as requested, each charge containing arbitrarily many distinct prime factors larger than any prescribed bound and not dividing p+q. The donors have exactly one odd denominator each. Neither the levels nor the auxiliary primes require knowing any successful q, y or even an element of F(q). **Separately**, for any d and i,j,k, there are always abundant actual side pairs for which the lcm satisfies the full divisibility at the centre and the centre congruence modulo RS. Only the congruence modulo q is then outstanding.

This statement about all *three* phases is not deduced just from lifting a base triple. In particular (15) includes phases with no known base interpretation as a split. The proof constructs two independent groups of factors, each able to pay the *other* side's cofactor in the centre congruence.

### 14.1. Prescriptions on the two prime multipliers

Group the offsets by their two signs. Write `Z=x/2^v`. In each group require both primes R,S to be 1 mod 4 with

    (2/R)=(2/S)=−(2/q),     (p/R)=(p/S)=(p/q),
    R≡S≡p mod Z for every q of the group.                             (16)

These are compatible fixed reduced classes by reciprocity and CRT: specify one class mod 8 and one mod p (different from 1), and use p mod the lcm of the odd Z's. In particular `qR,qS≡3 mod 8`. At the remaining odd primes of all `q φ(q)` not already prescribed choose classes other than 0 and 1. Let J be the squarefree product of odd primes forced into `R−1,S−1` for the group. Only primes of the Z's can enter J. These choices precede the following large auxiliary primes.

Take all L's and two separate blocks of primes ℓ per q in a sufficiently high common dyadic interval; they are all distinct, larger than every `p²+q`, all fixed moduli so far and the desired bound. Use the fixed-AP PNT. For L impose `L≡2 mod q` and prescribe

    R≡−p²/q mod L^max(1,v),          S≡−1 mod L^max(1,v).

For each ℓ write `w_ℓ=v_ℓ(p^(ℓ−1)−1)` as before. Impose on the multipliers of its group

    left block:   R≡−p²/q,   S≡p     mod ℓ^w_ℓ;
    right block:  R≡p,       S≡−p²/q mod ℓ^w_ℓ.                       (17)

In the other groups impose −1 at these auxiliary primes. No new odd prime is forced into either multiplier minus one. The congruences in (17) are precisely what will pay ℓ on its own side *and at the centre* by lifting a and b separately.

### 14.2. Exact residue groups of the blocks

In the product of the three unit groups at `q,R,S`, we can ensure that the left block generates **exactly**

    {(z_q,z_R,z_S) : (z_q/q)=(z_R/R)},                               (18)

and the right block generates the analogous subgroup with S replacing R. Indeed for any left prime ℓ, `(ℓ/R)=(−q/ℓ)=(ℓ/q)` and `(ℓ/S)=(p/ℓ)` by (17); the roles reverse on the right. Choose primes representing every unit class mod q in each block. Also include one prime ≡1 mod q with `(p/ℓ)=−1`. Thus the projection onto q and the free sign is full. It suffices to generate the squares at R and S independently using block primes ≡1 mod q with `(p/ℓ)=1`.

In each block use more than `4 max(2,φ(4J)−2)` of those latter primes, including two marked primes ≡1 mod 4. At R for every r|J require the first mark to be a non-r-th power and the second an r-th power; at S reverse the requirements. (All r in this prescription are prime.) Select R then S by the prime selection proof of §3. For S also avoid 1 modulo every odd prime of R−1 not already in the prescribing modulus, by a fixed reduced class after R has been chosen. This adds nothing to J. Choose all multipliers distinct and larger than all the blocks. Here are the details of the slight changes to §3:

* The two radical prescriptions, including **trivial** action on one radical, are possible by the same Kummer independence; trivial versus nontrivial action is conjugacy-invariant since the lift fixes the r-th roots of unity. The same sieve and image-size bound work with `4J` in the index bound in place of §3's R, as justified below. Nothing through the odd-index estimate requires a prime 3 mod 4.
* Thus the subgroup generated by the indicated primes in each individual multiplier has index a power of 2. All the indicated residues are squares. To generate **the squares**, not just an odd-order part, also require the first mark to be a square but not a fourth power at R and a fourth power at S, and reverse this for the second mark. This additional step, when needed, is justified below.
* The only common odd prime factors of `R−1,S−1` divide J. For every such r the two marked elements span both coordinates modulo r-th powers. For an odd prime occurring on just one side use that individual projection. At 2 the fourth-power conditions give the same assertion in the two groups of squares modulo their squares. Thus the product of square groups is generated, since a proper subgroup of a finite abelian group is detected modulo some prime.

For the fourth-power step the cyclotomic prescribing field contains the square roots of the marked primes. Over it their fourth roots give independent quadratic extensions: a product of distinct such primes is not a square over the rationals, and its real fourth root generates a nonnormal quartic extension by Eisenstein, so cannot lie in an abelian field. These extensions are disjoint from the odd radical extensions by degree. Since (17) already gives square signs +1 at both multipliers on those marks, the cyclotomic prescription fixes the square roots. The fourth-root signs can therefore be specified independently and are invariant under conjugacy of the lift (which fixes the fourth roots of unity). For the Murty–Petersen index bound one must now use the abelian subgroup over `ℚ(ζ_{4J})`: the fourth-root radical field is abelian over the field containing the fourth roots of unity. This accounts for the stated block size. All added ramification is in the prescribing modulus. This proves (18).

### 14.3. Simultaneous payment and the remaining phase

Start a period M divisible by 2, all `φ(q)`, the orders of p at the odd Z's, the `φ(L^max(1,v))`, the block primes minus one and every multiplier minus one. No block prime divides M by construction, taking the lcm. Require `a≡b≡2 mod M`. Then Z divides the three high windows at its q by (16); `L^v` divides the left one and L divides neither of the others. For each left block prime force to any fixed requested depth

    p^a≡−qR,     p^(b−1)≡S mod the prime power.

For a right prime force `p^b≡−qS, p^(a−1)≡R` instead. These start correctly by (17); the independent lifts of `(a−2)/M,(b−2)/M` work exactly as in §3. This pays arbitrarily high fixed powers of each block prime on its side and at c. Now a,b may be arbitrarily large and distinct, so all input offsets are smaller than their respective powers of p. Only a **finite** depth was needed: to realize any element of (18) take each exponent between 1 and `φ(q)(R−1)(S−1)`, and increase the bound by a fixed factor for any requested multiplicity. These depths are specified before the lift and do not depend on the final indices.

For fixed d take any odd `D|Z²` and seek

    U=L^d D A,        V=D B,        W=D A B

with A and B products on the left and right blocks. This gives (13) and all actual divisibilities. At q and R impose `−2U≡p^(a+i)`; at q and S impose `−2V≡p^(b+j)`. For A these two prescriptions have matching signs in (18): the p signs agree, the signs of −2 agree by (16), `(D/R)=(p/D)=(D/q)` since D is supported on Z, and `(L/R)=(L/q)` by the L prescription. Likewise for B. At R impose the remaining centre congruence `−W≡p^(c+k)` by choosing B's free R class. At S do so by choosing A's free S class. Thus the whole construction up to this point works even with `D=1` for **any** indices; neither side is missing an actual triple. The centre congruence at q is now equivalent by division to (14). This gives both assertions and the exact set (15). ∎

The distinction from eight is structural. In this array `qR≡3 mod 8`, `(p/qR)=+1`, and a is even. A numerator-4 mark at this same side offset would be odd, since `(p^a+qR)/4` is odd. Every prime ℓ in that charge would have `(ℓ/qR)=(−qR/ℓ)=1`, but `−4` has sign −1 and every p-power sign +1. So changing the inputs to 4,4,2 here is impossible. The 2-rows have exactly one odd denominator, so halving them is not a substitute.

**Small forward test of (13) (CERTIFIED; not the prime selection proof).** With `p=193, q=7, R=13, S=53` the three different offsets are 91,371,4823. At `a=110,b=22,c=131` the charges `4446245,45,75645` work with indices `12,2,128`. Here `L=23,d=2,U′=8405`, so the odd gcd 5 pays 20 after the swap; phase 1 mod 3 gives `(50,1930,4825)`. The three charges all fail divisibility at `50²`. In `changed_offsets()` scan distinct even a,b through 110 and use the pool of §12. Intersect the pool on the left with `p^a+qR,p^(b−1)−S`, and on the right with `p^b+qS,p^(a−1)−R`; take divisors of their squares for U′ and V with nontrivial gcd and neither dividing `50²`. Try L in the pool dividing the left window but neither intersection and not dividing `p+q`, d=1,2, testing (13) at the first positive indices from the congruences. The same integer engine checks the four actual triples. The search fixes q and the two multipliers but reads no successful charge. The theorem's extra conditions (16) are not assumed for this example.

## 15. Two actual triples fixed before looking for a hit; all q<p in subpolynomially many families

One weakness of the preceding supply is that **all three** input triples may change with the desired output. Here even the *charges* of the first and third rows can be frozen in advance, not just their offsets or indices. Only one donor list needs to be searched. The price is a surplus in the third charge; its exact residue matters.

A family consists of q's in one sign group of §14 with

    gcd(lcm_q q, Z*)=1,       Z* = lcm_q Z_q,     Z_q=odd part of (p+q)/4.

They need not be pairwise coprime. Take Q a multiple of all q, prime to `p Z*`, in the same class mod 8 and with the same Jacobi sign `(p/Q)=(p/q)`. This is possible by multiplying the lcm by one large prime in a fixed class mod 8p. In §14 use instead

    level a, numerator 2, offset Q R,    charge U, index i;
    level b, numerator 2, offset q S,    charge V, index j;
    level c, numerator 1, offset Q R S,  charge W, index k.

Here R,S will be primes larger than Q. Use the auxiliary `L=L_q≡2 mod q` on the **right** now. Require

    0≤d≤2v,   V′=V/L^d integral,   W=lcm(U,V′) N,   N≡1 mod q.        (19)

Equation (14) with `D=gcd(U,V′)` follows exactly as before: the common prime powers divide `QRS(p+q)` and are prime to QRS by the third window. Now `UV/W=L^d D/N`; the surplus disappears only in the congruence, not by pretending it is 1 as an integer.

**Frozen-pair theorem (PROVED rel. §3 inputs; no GRH).** At one choice of a,b,c for any finite list of families, for each fixed i,k in their interior ranges one can fix actual marks U,W for an entire family, without any successful y, such that for each q in the family **the attainable right indices j in (19) are exactly (15)**, also with d fixed as in §14. Again all charges can contain arbitrarily many large foreign primes. For *each* j,d there are as many actual right marks as requested satisfying all the divisibilities of (19) with the fixed U,W; it is `N≡1 mod q` that can fail. The success test can even be strengthened to the one fixed modulus `N≡1 mod Q` for the whole family (§15.3).

In particular fix `i=1,k=2`. With these same two triples one need only try **j=1,2**. A join at either gives an ordinary split at p, and if there is an ordinary split with first denominator `(p+q)/4` there is such a join at this q. Indeed the factorization in §13's proof gives residue 1 or 2. Thus, taking all q<p by §7, the test loses no ordinary solution at the level of existence. It is not a complexity bound: no manageable sizes for the three powers are claimed.

**Family count.** All eligible q<p can be partitioned into `exp(O(log p/log log p))` such families. Independently color primes red or blue with equal probabilities. Any q with support red and Z_q with support blue is selected, with probability `2^(−ω(q Z_q))` since those supports are disjoint. The number of distinct primes of `q Z_q<p²` is `O(log p/log log p)` by the factorial bound. Take `⌈2^m · 2 log p⌉` independent colorings where m is the maximum such number. A union bound gives a covering; assign each q once and split by the two signs. For **prime** q alone `O(log p/log log p)` families suffice: direct an edge from q to each other listed prime dividing Z_q. Outdegrees are `O(log p/log log p)` so every induced subgraph has a vertex of undirected degree at most twice this bound; delete and color in reverse order, then separate signs. No split is used to make the families.

The order of the exponent for all q is necessary if we insist on realizing **every** `D|Z_q²` before the N test. Indeed take all odd primes `ℓ≤(log p)/2`; the product times 4 is less than p for p large by PNT. For each binary word take the least positive `q≡3 mod 4` with `q≡0` or `−p mod ℓ` according to the bit. Two different words conflict at some prime dividing the first q and the second Z, in one order or the other. The first requires that prime to divide Q, so it cannot divide U, while to realize every D at the second it must divide U. This gives `exp(Ω(log p/log log p))` different pairs. This lower bound does **not** apply to getting just one useful D or representing just the set of phases.

### 15.1. Changes to the prime choice

Use one left block per family, one right block and one L per q. Keep the signs and classes mod 8 and p of (16) but now take

    R≡−p²/Q,   S≡p     mod Z*.

At L use `R≡−1, S≡−p²/q mod L^max(1,v)`. Take all auxiliary and block primes again in one interval, beyond all fixed data including every `p²+Q` and `p q+Q`. At the block primes use

    left:     R≡−p²/Q,     S≡p      mod ℓ^w_ℓ;
    right q:  R≡p q/Q,     S≡−p²/q  mod ℓ^w_ℓ.

No new forced divisor of a multiplier minus one occurs here; in particular `Q/q≠p`. Use −1 at other families' letters as before. In §14.2 the odd forced products J for R and S may differ now: use each one's own J for its Kummer and sieve step, block sizes above both bounds, and again avoid 1 at S for primes of R−1 not already in the modulus. The common odd primes are forced at both. Include the primes of `Qφ(Q)` in the initial prescriptions as in §14.1.

The full groups generated in the product at `Q,R,S` are now

    left:    (z_Q/Q)=(z_R/R),
    right q: (z_Q/q)=(z_S/S).

Indeed the left proof is unchanged. For right primes `(ℓ/R)=(p/ℓ)(ℓ/(Q/q))` since `Q/q≡1 mod 4`, while `(ℓ/S)=(ℓ/q)`. Thus representing every unit class mod Q, and an extra prime ≡1 mod Q with `(p/ℓ)=−1`, still gives the free sign. The square-group argument uses the primes ≡1 mod Q with `(p/ℓ)=1`, exactly as before.

Choose M and lift as in §14.3 using Q in the periods (use the orders at every Z* as well). Now `Z*` divides the first and third windows, Z_q the second at q, and `L^v` the second there. Left powers are paid as in §14.3 with Q. Right block powers for q are paid by `p^b≡−qS, p^(a−1)≡R Q/q`, hence divide both their right window and the common third. All these conditions on a,b still combine by the same CRT.

### 15.2. Freezing the charges

Set `g=2p^(c+k−a−i)` in the unit group mod QR. For each q take a product B_q of its right block with class g mod QR and **any** permitted S class. Such products exist by the right group assertion. Use positive integers `e_q` whose sum is 1 mod `φ(Q)(R−1)` and set

    B=∏ B_q^e_q,       U=(Z*)² A,       W=U B.

Then `B≡g mod QR`. Choose A on the left with `−2U≡p^(a+i) mod QR` and `−U B≡p^(c+k) mod S`. These are permitted by the left group: Z* is squared, the signs of p and −2 match at Q,R and the S class is free. This gives both fixed triples since B supplies precisely the missing centre congruence mod QR. **No D, d or j entered these choices.** The factor `(Z*)²` stores the entire odd budgets, not a selection from them. In particular this technique is not a way to shrink the original box.

Choose the B_q products from the outset with sufficiently high valuations that subproducts `B′|B_q` can realize every class in the right group, as often as requested and using every block prime. This only requires a finite extra depth in §14.3: for group-size bound `T=φ(Q)(R−1)(S−1)`, add a fixed multiple of T to each exponent of B_q, bound each `e_q` by T, and pay the resulting worst-case exponents before fixing a,b. Thus there is no circular dependence on their size or the final i,k.

Given any `D|Z_q²` and d try `V=L^d D B′`. Then `(U,V′)=D` and `N=B/B′` is integral. First, for arbitrary j we can always make V a right mark: prescribe its congruence mod q and S, lifting the q class to Q by surjectivity on units. The signs match since `(D/S)=(D/q)` and `(L/S)=(L/q)` as in §14.3. Even D=1 works here. Second, the class of B′ mod q forced by this mark is g **if and only if** (14) holds. This is precisely `N≡1 mod q`. This proves the theorem, including sufficiency for every allowed j with unchanged U,W. ∎

### 15.3. What the surplus can and cannot buy

**Full residue law.** Write `θ=1+i+j−k`. With only the divisibilities of (19), for each q and j the set of actual N residues mod Q is exactly

    {n ∈ (ℤ/Q)× : n≡−4 y p^(−θ) mod q, y|x²}.                         (20)

Necessity follows by division as before; N is a unit since W is. For sufficiency write `y=2^d D`. In §15.2 prescribe `B′≡g/n mod Q` instead of an arbitrary lift. Its class at q is precisely right and the sign at S is still compatible. In particular a success mod q can be made a success mod Q, with no change to U,W or j. For fixed d restrict y to valuation d.

**Two offsets with one pair (CERTIFIED finite hypotheses, one engine; conclusion by CRT).** Take `p=1777`, `q=3,27`, `Q=27`, `R=983153`, `S=12846257`, `Z*=200695`. No dyadic swap is needed. Use these small blocks instead of the existence argument:

|block|first prime|second prime|
|---|---:|---:|
|left|5483|31723|
|right 3|6599|9403|
|right 27|10499|5683|

`frozen_pair()` checks the classes of R,S and the following by trial division, exact orders and modular powering. For each ℓ write `ord_ℓ(p)=2m`; m is odd, the `ℓm` are pairwise coprime and coprime to `2·18·(R−1)(S−1) ord_{Z*}(p)`, and `p^(2m)≢1 mod ℓ²`. With `(f,g)=(−QR,S)` on the left and `(−qS,RQ/q)` on the right, `f^m≡1,g^m≡−1 mod ℓ`. Thus the conditions on `p^a,p^(b−1)` (interchanged exponents a,b on the right) are soluble with both a,b equal to 2 mod the displayed period. Indeed p to that period generates the subgroup of order m, and lifting to arbitrary depth adds only powers of ℓ to the periods in the two free variables. For residue generation, the first prime generates both multiplier groups individually and its square has order 9 mod 27. The odd parts of the three group orders are pairwise coprime. The two primes have independent pairs of signs at R,S, the first `(−,−)` and the second `(+,−)` on the left or `(−,+)` on the right. Their signs mod 3 are −,+. Thus they generate the required groups: projecting to the square at 27 and both multiplier coordinates is an isomorphism on either sign subgroup. With `i=1,k=2` this single pair serves both offsets. The numbers of distinct output charges y for `j=1,2` are respectively 4,4 at q=3 and 0,1 at q=27, independently enumerable on `x²`; the unique one at 27 gives `(451,29684,580233148)`. This is a selected illustration of the theorem, not a forward search or numerical construction of the enormous high powers.

**Adverse test (PROVED rel. `notes/z84/BUDGET_MULTI.md` Thm A).** Even in one family with the **same two frozen triples** one can prescribe an arbitrary binary pattern of successes at the first J forced offsets (`(p/q)=−1`), with failure meaning no right join at either j=1,2. Indeed take the packet there: p is 1 mod 840, the J offsets are primes 7 mod 16 of negative sign, and the CRT in its §1.1 avoids `p≡−q_i mod q_j` for all distinct indices. Thus the family condition holds, so apply §15 with `i=1,k=2`. A 1 gives an actual Type II hit. At a 0 the full signed box on `p x` misses −1: equivalently neither of our two residues is available, since a signed box element has the form `p^u y/x`, `u=−1,0,1`, `y|x²`, and residue zero in the exponent test is equivalent by complementation to residue two. Thus (20) misses 1 at the required q. Yet even at such a 0 we can satisfy the N test at **all other primes of the packet at once**, at either j, by CRT in (20). This is not a failure at every q<p. It rules out transferring success between offsets just because of the two shared high triples and all the off-target congruences.

**Remaining step (Assessment).** The extra-valuation and changed-offset constructions solve the lifting and foreign-factor compatibility problems, not the selection of a good retained part. With the pair frozen, the task is to get one right donor at j=1 or 2 with `W/lcm(U,V′)≡1 mod Q`. The spare prime powers in §15 cannot fix a wrong residue at q: (20) is exact. A next test is to exploit **conflicting** offsets instead of avoiding them: if `ℓ|q₁` and `ℓ|Z_{q₂}`, the first forbids ℓ in U while the second can spend it. Try a change of the frozen pair along this edge, exchanging an ℓ-factor of Q for an ℓ-axis of U with a controlled change in the remaining surplus. The independent-family CRT gives no such transition. No proof of ordinary ES.
