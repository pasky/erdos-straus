# z120 ARTIN — positive interpolation on the **actual** divisor labels

## §0

Result: Positive interpolation needs paid shifts; the maximum number of distinct primes occurring at least b times in the least denominator of a solution has normal order `(3/b) log₂ p/log₃ p` for each fixed b≥2, with a different threshold in the forced prime band, but no pointwise hit was forced.

Label: PROVED (Theorems P and Q §7, relative to ET Prop. 1.4, BV, BT, PNT, standard sieves and the cited elementary estimates; §2 prescribed-p supply relative also to Dirichlet GRH; counterfamilies §§3–6 relative to specified classical inputs, **not** GRH); Assessment (transfer); EVIDENCE (§8 panel).

Scope: §7 is about actual positive integral ES solutions, **almost all primes**, not each prescribed p. §§3–6 concern selected windows, not the whole search. No proof or disproof of ES; no verification or refutation of an external manuscript.

Review: none

Triage: HEADLINE proposed (§7 P,Q, cross-review and priority check owed); METHOD-CX (§§3–6, including a scoped negative answer to `Z52D_FOURIER.md` §3.6).

STATUS delta: proposed §1D least-denominator entry after review: “For fixed b≥2 at almost all primes, maximizing over solutions, the most distinct primes l with `l^b|x` is `(3/b+o(1))log₂ p/log₃ p` and the largest such l (even largest integer s with `s^b|x`) is `(log p)^{3/(b−1)+o(1)}`, also for Type II alone. Both 3s become 2 restricting to the forced prime-offset band at log-power 64 on `p≡1 (8)`. PROVED rel. ET Prop. 1.4, BV, BT, PNT, standard sieves and elementary moments (`notes/z120/ARTIN.md` §7 P,Q).”

**Route.** See §7 for the denominator laws. The positive test (3) asks a weighted **joint** lower-tail question on a small part of the spectrum at a fixed p. The loss is explicit. The strongest counterchecks differ: §3 has exact interpolation but composite window moduli. In §§4–6 the first fixed J forced windows can all be prime, missing even though **all** nonprincipal Fourier coefficients are power-small throughout a long finite frequency band, with many close divisors representing the target in every proper quotient. In the log-power construction the no-hit bound underlying (3) is actually an equality before spectral truncation. No priority claim.

## 1. Which engine, what support?

**Source reading (Assessment; external claims unverified).** `openai/math` at `0364b3e06d1c3b91010358658966a9ae79491f15`, Dec 25 *Artin holomorphy and positive interpolation*, `paper1.tex` in the z120 cache, lines below. The 387 comparator list is not an independent verification of these intermediate results.

* Lines 488–600, 650–772, 1183–1356: the explicit formula has **minus** the prime-power overlaps. At the digit comparison the lower bands' valuation lengths add for each upper band, but the entropy shortfall is subtracted once per prime. That same shortfall lowers the entropy revealed by the differences; its net coefficient is nonpositive. This bounds overlaps **above**, not positively below. An overlap at label −1 in a cyclotomic field would itself concern prime powers in that class, not divisibility of a specified integer. The label-mean/Landau step (1357–1459) removes possible off-line poles of the Laplace transform, not zero coefficients at one prime.
* Lines 1495–1650: separated returns, amplitude `b(t) ≍ 1/t`, cost `O(1+Σ t b²)`, divided by squared total amplitude. The divergent sum at recurrent phases is essential. For a finite budget of times the cost ratio `Σ t b²/(Σ b)² ≥ 1/Σ(1/t)`; unlimited powers of an available prime are not divisors. More importantly the weight `dim τ + Re(e^(−ivt) χ_τ(g))` is allowed because its pedestal is invisible: the trivial type at ordinate zero isn't tested. Nonnegativity of a signed order becomes **strict** only at an already nonzero order.
* Lines 1827–1934, 1941–1996, 2065–2130, 2144–2168, 2260–2379: the positive majorant averages independent shifts `±π/(2γ)` with multiplicities; it has the nonzero Fourier zeros, and the same term at every label changes only common zero-frequency jets. A grouped divided difference avoids inverse gaps; cutting off in intervals of length `A+(M+5)log(2+|n|)` leaves a tail contracting even the zeroth norm, costing derivatives only on the retained part. Neither those unbounded intervals nor an arbitrary label at every time is available here. The optional mass is **one** pole mass, not all label masses. Matching all zeta jets by a nonzero compactly supported measure is already impossible by the manuscript's Jensen argument (1912–1928; entire exponential type versus `≫r log r` zeros).

**Transfer attempted.** Let p be prime, `p≡1 (4)`, `0<k≤2p`, `k≡3 (4)`, `x=(p+k)/4`. Write `G=(ℤ/k)×`, `m=|G|/2`, `D(N)` for the positive divisors, `A(N)` their residues. A row is *forced* when `(p/k)=−1` (Jacobi), not a claim of success. Put `N=x` (Type II) or `px` (general). The required event is

    A(N) ∩ −A(N) ≠ ∅.                                               (1)

Indeed `a,b|N`, `a+b=ck` give denominators `x,cpx/a,cpx/b`. The converse is the two-slot criterion (`notes/z84/SUMPROD_EXPAND.md` §§1–2); a general hit somewhere is equivalent to ES(p). Equivalently a ratio `a/b ≡ −1` has `ab|N`, after cancellation. A *single* nonzero positive measure on the actual divisor labels annihilating the odd characters is necessary and sufficient for (1): inversion gives equal masses at g and −g. The actual set of labels, not just the group it generates, must carry the positive correction. For (1) the relevant missing datum in a null-majorant construction is the **zero ordinate in odd types**, not the common mass.

This keeps the origin which the label-isometries of `notes/z117/MACH386.md` §8 can forget. It differs from the unknown spectral measure of `notes/z103/FOURIER.md` §1 (Gram constraints under a miss), the all-odd failure majorant in `notes/z80/EXTREME.md` §6, and the relative trace sign test of `notes/z97/RECIPROCITY.md` §3. We try to make a positive test on a strict **subset** of the odd characters by paying for shifts in the actual box. Then we attack individual-coefficient substitutes for it, strengthening `notes/z117/CAT4.md` §9 (proper quotients).

## 2. A positive test with a shrinking fraction of the odd spectrum

### Reserve lemma (PROVED)

Suppose `R=∏_{i=1}^d l_i² | N` with distinct prime `l_i`. Put `M=N/R`. No coprimality between M and R is needed. Let μ be a probability on `D(M)`, also writing μ for its pushforward to G; use `E=Σ_g μ(g)²`, `U(χ)=Σ_g μ(g)χ(g)`. Define

    W(χ) = (2/3)^d ∏ (1+Re χ(l_i))²,     S = {χ odd : W(χ)>ρ},    0<ρ<1,     (2)

Then

    (1/m) Σ_{χ∈S} W(χ)|U(χ)|² < (1−ρ) E      ⇒      (1).             (3)

In particular `E` can be replaced by `1/τ(M)` with **no** residue-collision count. If `2R<k`, then

    |S|/m ≤ ρ^(−1/2) (2/3)^(d/2).                                    (4)

**Proof.** Each factor after normalization is `1+(2/3)(z+z⁻¹)+(1/6)(z²+z⁻²)` at `z=χ(l_i)`. All coefficients are nonnegative, the central coefficient one. Orthogonality on the odd characters returns `[g=1]−[g=−1]`. Under a miss the latter terms are all absent, even after multiplying a ratio of two M-divisors by **any** of the R shifts with digits in `[-2,2]`. Thus

    (1/m) Σ_odd W |U|² ≥ E = (1/m) Σ_odd |U|².                         (5)

The discarded contribution is at most `ρ E`. For (4), average `√W` over the odd characters. With digits in `[-1,1]`, unique factorization and `2R<k` leave only the constant term; the mean is exactly `(2/3)^(d/2)`. Apply Markov. ∎

Thus **exact** positive annihilation on S alone suffices, but a much weaker energy deficit suffices too. The weight is the square of a finite positive shift average, a replacement for the source's blind padding: each letter is spent at most twice. The sign of the test matters; using the **even** spectrum would not give (5). As in (1), any violation extracts an ordinary integer solution, with no coprime-factor or height loss.

### Supply at a prescribed prime (PROVED relative to Dirichlet GRH, PNT in fixed progressions and the linear sieve)

Use the Dirichlet-only GRH input scoped in `notes/z84/LIT_SCOUT.md` §2 (external Lean check reported, unrefereed; this deduction not formalized). Take any sufficiently large prime `p≡1 (8)`, `T ≍ (log p)^64`,

    2≤d≤⌊.20 log T/log log T⌋,    l_i = the first d primes 3 mod 4,    R≤T^(.4+o(1))

with R as above (the same proof allows any d distinct primes 3 mod 4 with this size bound on R). If some `l_i|p+1`, the (★) word `u=1,C=(l_i+1)/4,B=(p+1)/l_i` works. Otherwise there are `≫ T/(R log² T)` primes `T<q≤2T` with

    q≡3 (8),  (p/q)=−1,  R | x=(p+q)/4,  P⁻((q−1)/2)>T^.02.         (6)

Here `P⁻` denotes the least prime factor. This is a variant of `notes/z97/RECIPROCITY.md` §6 with many more axes, not a generator assertion. Impose `q≡4R−p (8R)`; `q−1` has no factor among the `l_i` by the exit. For each odd squarefree `a≤T^.06` coprime to R impose also `q≡1 (a)`. Orthogonality and the GRH explicit formula give the prime-log sum with `(q/p)=−1` as `T/(2φ(8R)φ(a)) + O(√T log² p)`: no twist by `(·/p)` is principal. Summed error `O(T^(.56+2/64))` is power-smaller than `T/R`. Use the one-dimensional lower linear sieve at level `T^.06` and limit `T^.02` (ratio 3, densities `1/(l−1)` on unexcluded odd primes; Mertens, omitting primes only helps). Remove the prime log weight. This fixes p throughout.

Choose `ρ=exp(−.02d)`. At each such **prime** modulus, (3) needs at most

    m exp(−.19d)

odd characters. For the uniform law on the divisors of `M=x/R`, even the quadratic one vanishes: `(M/q)=−1` and complementary divisors pair off. The remaining characters all have order `>2T^.02`. This last cancellation uses `M=x/R` (for uniform `px/R` one can also pair along the p-axis). For general μ on either list the same test works retaining the quadratic mode if needed. No R-factor or size claim is hidden in the residual M. At the log-power scale we have **not** proved the requisite deficit at even one row for arbitrary p outside the exit. In fact (§7) the largest allowed d here is **too large** for an all-p assertion. The prime count alone does not force a hit.

**A genuine test at a (★) zero.** `p=83449, q=107, x=20889=3²·11·211`, reserve 3². For uniform M-divisors the four labels are `1,11,−3,−33`, with no opposites. The full left side of (5) equals `E/3`: the only noncentral correlations at `3^{±1},3^{±2}` are the two negative pairs `1↔−3, 11↔−33` with coefficient `2/3` in both orientations. So (3) works at `ρ=1/2` even by bounding the omitted contribution below by zero. The actual pair `3,211` is now paid. This example verifies the inequality, not a supply rule.

## 3. Exact interpolation, missing only one conjugate pair

**Theorem (PROVED relative to Maynard, BV, Dirichlet and Chebotarev as specified below).** For arbitrarily large prime h and any fixed J there are infinitely many primes `p≡1 (840)` with J distinct forced windows `k<p` of the following kind. The k can all exceed any fixed bound; they are composite, not prescribed or claimed to be first. There is a surjection `π:G→ℤ/(2h)` with `π(−1)=h`, writing `L=(h−1)/2`, such that

    A(x)=A(px)=π⁻¹{−L,…,L}.                                         (7)

Thus both residue sets generate G, and their ratios miss **exactly** `π⁻¹{h}`. In particular neither type hits. Nevertheless write `χ₀(g)=exp(π i π(g)/h)` (the π in the exponent's first factor is the circle constant). For each such k let Γ be any prescribed finite symmetric set of real frequencies including 0, with any finite jet depths invariant under reflection. These requests may be functions of k, specified before building the prime tuple. There are nonnegative weights on the **actual divisors of x**, not all zero, whose

    Σ_{a|x} w_a χ(a) a^{iγ} (log a)^j                                (8)

vanish, through the requested depths, for **all** characters at every nonzero frequency and for all odd characters except `χ₀,conj χ₀` at 0. Even arbitrary Hermitian data on the latter tested odd characters at 0 can be interpolated this way (still zero at nonzero frequencies). Thus one could include, for example, all the nonzero ordinates of all Dirichlet zeros for this modulus up to a prescribed finite k-dependent height, with their multiplicities. This does **not** handle a bound depending arbitrarily on p once the tuple has been chosen, nor an infinite set. The test is in real frequencies, not interpolation off the critical line.

### 3.1 Positive interpolation on the arc

On the full inverse image (7) of the arc put `u(g)=Re χ₀(g)`, zero elsewhere. There `u≥sin(π/(2h))`; the odd part `u(g)−u(−g)` is exactly `Re χ₀(g)`. Any Hermitian data on the tested odd types at 0 can first be interpolated by signed masses on the arc: fill the omitted data by zero and take the odd inverse, moving a mass outside the arc with reversed sign to its antipode. The same holds for each jet. The missing pair is essential since the real part of its evaluation at order zero on any positive probability supported there is at least `sin(π/(2h))`.

Here is the time-coordinate detail. We will realize each arc label g by a fixed divisor `a_g` and pay for a fresh prime `l≡1 (k)` to an arbitrarily high fixed power B, coprime to all `a_g`. Choose l so the phases `exp(iγ log l)` are distinct for distinct requested frequencies: each nonzero difference excludes at most one prime (logs of two distinct primes have irrational ratio). Use the nodes `a_g l^b`, `0≤b≤B`. Take a common maximum jet depth n, and `t_b=log(a_g l^b)/(B log l)`. On those nodes the real functions

    t_b^j,  t_b^j cos(γ log(a_g l^b)),  t_b^j sin(γ log(a_g l^b))     (0≤j≤n, γ>0)

have limiting Gram matrix for uniform b equal to blocks `(1/(i+j+1))_{0≤i,j≤n}` and copies scaled by 1/2, by geometric summation and partial summation; the symmetric frequency condition also rules out phase −1. All blocks are positive definite by integration of polynomial squares. The limiting mean vector is `(1/(j+1))` on the first block, zero elsewhere. For large finite B these means can be attained **exactly** by strictly positive weights. Indeed multiply the uniform weights by `1+v·F_b`, with `F_b` the column of functions and v the inverse empirical Gram matrix applied to the difference between desired and actual means. Then `v=o(1)` and the columns stay bounded. One B works for all finitely many g. Undoing normalization, the resulting jets at 0 are common to all g on (7), and all jets at nonzero frequencies vanish. Weight these laws by u. Full Gram rank also supplies signed changes for arbitrary moment data per g with the nonzero jets kept zero. Scale up the positive null law to dominate any such signed correction. This is the finite-label counterpart of the source's pedestal step; it works here **on a miss**.

### 3.2 Paying for (7) and the nodes

We adapt `notes/z81/GEOM_COMB.md` §2. That construction pays for many bad shifts in a **quotient**; we need the entire inverse image of the arc, with time copies. Use the same fixed-form consequence of Maynard, *Dense clusters of primes in subsets*, Thm 3.1: for N sufficiently large in terms of J, any admissible fixed system of N pairwise nonproportional positive-slope primitive integral affine forms has `J+1` simultaneous prime values infinitely often (BV and PNT in fixed progressions verify the distribution hypotheses as in that note). Choose N before constructing the forms. Index them `1,…,N`, seeking

    P_N=n,      P_i=M_i P_{i+1}−z_i,       P_i=M_{ij}P_j−k_{ij}   (i<j),
    M_{ij}=∏_{i≤t<j} M_t,      k_{ij}=Σ_{i≤t<j} M_{it} z_t,     M_{ii}=1.

All M,z are positive. Take `B₀=lcm(840,∏_{l≤2N+11, l prime} l)`. Require each M divisible by B₀, and each z congruent to `−1 mod 840`, `1 mod 11` and a unit at every prime of B₀. Thus all k are units there. We will get `p≡−1 (11)` as well, so these primes even have an unrelated (★) solution.

For every pair preassign two fresh, mutually distinct primes `r_{ij},s_{ij}>2N+11` larger than the requested k floor. Take `h≡1 (4)` prime. Choose each r to be `3 mod 4`, `1 mod h`, with every prime of B₀ a `2h`-th power modulo r. Indeed first adjoin `ζ_h` and the square roots of the primes of B₀. Choose h larger than all primes of B₀. The quadratic subfields are real (the only quadratic cyclotomic subfield is real and ramifies at h, so the two fields are disjoint); adjoining h-th roots additionally has odd degree, so the resulting Galois field still does not contain i. Apply Chebotarev after adjoining i. Thus the cyclic order-`2h` quotient at r has −1 nontrivial and B₀'s primes trivial. There is no splitting condition on s.

Construct columns in increasing j, starting at j=2. First choose `z_{j−1}` so all the new `k_{ij}` are pairwise coprime and coprime to all old k and all old M, and contain exactly one copy of their two designated primes and no other designated primes. To see the CRT freedom, the new column entries are `k_{i,j−1}+M_{i,j−1} z_{j−1}` (empty k zero). At a new designated prime the slopes are units, and roots distinct because a common zero for rows i and a, `i<a`, would kill the old `k_{ia}`. Prescribe the appropriate root and avoid its lift modulo the square. At any other old or reserved prime outside B₀ avoid the at most N roots (a constant form there is a unit by the old coprimality). This also ensures pairwise coprimality within the column by the same `k_{ia}` identity. At B₀ use the specified units. All M will avoid all designated primes.

Now choose `M_{j−1}`. For row i let π be the designated cyclic quotient at `r_{ij}` pulled back to `G_{k_{ij}}`. **Every** earlier M-factor is trivial there, prime by prime, by construction. In addition to B₀, insert into `M_{j−1}` distinct primes representing every element of `ker π` and L copies each of classes projecting to +1 and −1 (distinct primes even for repeated classes). Make each new prime 1 at the other k of this column and all future designated primes. This is possible by CRT and Dirichlet, taking the primes larger than all k so far and the designated primes. Repeat for each row in the column. Then `M_{ij}/4` pays every arc label by a divisor, and no other; its own projection is zero. Lastly insert the neutral prime powers from §3.1, with primes 1 on this whole column and at future designated primes. This choice is made **after** the k and the representative divisors for this column are known. Later choices do not change these `M_{ij}` or k. Distinct primes for new factors are always available. This maintains the asserted coprimality with old k.

Finally choose n on one progression. At B₀ make `n≡1 (840), −1 (11)` and a unit everywhere there. At each prime of `k_{ij}` all slopes in n are units. At r require `π(P_j)=0`, possible while avoiding zeros of all N forms by taking r large enough that `(r−1)/(2h)>N`. Then `π(P_i)=0` too, and `P_i` is a square modulo r. At s require `P_i` nonsquare, at every other prime of this k require `P_i` square, always avoiding the N zeros. These choices do not interact across pairs. At primes dividing some M outside B₀, any constant form is a unit since `P_i≡−k_{i,t+1}` there if the prime divides `M_t`, `t≥i`; avoid the other zeros. All unaddressed primes exceed N, and nonproportionality follows from positive k. Hence the restricted tuple is admissible and primitive. Apply Maynard and pass to an infinite subsequence with the same `J+1` prime indices. Take p to be the prime at the **smallest index** i, using each other selected j. Then `(p/k_{ij})=−1`, `x=(M_{ij}/4)P_j`, and both extra primes `P_j,p` are neutral in π. This proves (7) and the theorem. ∎

## 4. Can a miss hide when **all** the individual tests are small?

**Theorem (PROVED relative to the classical inputs in §§5–6; no GRH, no Dickson).** In each of the following two regimes there are infinitely many primes `p≡1 (840)` with the indicated forced prime rows q. Let `H=exp(c log p/log log p)`, for some sufficiently small fixed `c>0` (depending on J in A).

* **A.** The **first J forced windows**, counting composite k too, for any fixed `J≥1`. All these q are `≍_J log p`.
* **B.** One row (6) at `T ≍ (log p)^64` with R built from the **first** d primes 3 mod 4 for any prescribed allowed `d=d(T)`, `l_i∤p+1` for every reserved prime. No assertion about this row's position.

At each indicated row, `x mod q` is a primitive root. Nevertheless even `A(px)` misses its negative. Moreover:

1. Take `N=x` or `px`; in B one may also take `N=x/R` or `px/R`. Let z be a uniform positive divisor of N, **or** the product of prime powers of N with independent uniform integer exponents `−v_l(N),…,v_l(N)` (a positive rational, with numerator times denominator dividing N). For every nonprincipal character χ mod q and every complex f on the log axis of sup norm ≤1 and Lipschitz constant ≤H,

       |𝔼 χ(z) f(log z)| ≤ q^(−.003).                                 (9)

   In particular this holds for Mellin frequencies `|γ|≤H/2` and jets `j≤H/2` normalized by `(log N)^j`: use `f(t)=e^(iγt)(t/log N)^j` on the possible range, continued constantly beyond the endpoints. At `f=1` in the ratio case this is `|c(χ)|` of `Z52D_FOURIER.md` §2 for `N=x`, **including arbitrary orders**. Thus the fixed positive share sought in §3.6 there fails even in absolute value, with full generation, already at the first forced prime window. A miss does require an aggregate contribution, not a large atom.
2. In **one and the same** interval of log length `1/H`, at least H distinct divisors of x represent the image of −1 in **each** proper quotient of G (representatives may differ by quotient). On the uniform law of **all** the x-divisors in this very interval, every nonprincipal Fourier coefficient has magnitude `≤q^(−.003)`. This strengthens the different-interval conclusion in `notes/z117/CAT4.md` §9; not every divisor hits every quotient simultaneously.
3. In B, (5) is **equality for every μ** on either residual list. Thus even when (9) holds the ratio of the left side of (3) to E stays in `[1−ρ,1]`, including at `ρ=exp(−.02d)`. There is no universal slack to gain by softening the constant to `1+ε`.

These are windows of genuine primes, not assertions that p fails ES. In particular A does **not** preclude a hit at an earlier unforced window. Compare `notes/z90/BRIDGE.md` §17, which achieves much stronger distribution relative to the uniform probability on *small cuts*, not a power-small absolute bound at every frequency of the full prime modulus on a thin log shell.

## 5. Building a spectrally quiet divisor list

### 5.1 Common short interval of primes

We will use primes `P<p<2P` at the clean scales of §6. Put `V=log P/log log P`. In A take `T=α log P` with α small fixed; in B take `T=(log P)^64`. All q lie in `(T,2T]`. In A choose J of them `3 mod 8` and `1 mod l` at every odd prime `l≤2J+7` (fixed AP PNT). In B choose one `3 mod 8`, `−1 mod 105`, with `(q−1)/2` free of primes `≤T^.02`. There are `≫T/log² T` candidates in B: on the fixed progression exclude `q≡1 (l)` at all other odd primes to that limit, using BV at level `T^.3`, the linear sieve with densities `1/(l−1)` and Mertens. There are no such factors at 3,5,7.

Take `Y=exp(ε V)` with ε sufficiently small, fixed after α. In `[Y,2Y]` there is an interval of length `√Y` with `≫√Y/log Y` primes by PNT and pigeonhole. On this interval take the uniform probability λ on primes. The multiplicative large sieve (standard primitive-character form, interval length plus squared modulus limit) gives

    Σ_{q prime in (T,2T]} Σ_{χ≠1 mod q} |𝔼_λ χ|² ≪ log Y.

Indeed every such character is primitive, `T²=o(√Y)` and the squared coefficient norm is the reciprocal prime count. Discard q with inner sum above `10^(−5)`. The loss is `O(ε V)`, affordable among the A candidates by choosing ε small, negligible in B. Choose the required q after this deletion. For each, by Plancherel all but a proportion `4·10^(−5)` of the unit classes have mass at least `1/(2(q−1))`. Call these good. Thus every demanded list of `O_J(log T)` good classes can be represented by **distinct** primes from this common bin, even across all J lists.

### 5.2 The residue design

Suppress the row index. Write `x=B₀ F L` with L the future rough cofactor (the B₀ here is local to §§5–6). Let `B₀=1` in A, `5R` in B. We prescribe the prime factors of F so that `F≡1 mod q`. Its list is:

* `s=2⌊.30 log q⌋` inverse pairs `b_i,b_i⁻¹` of good classes, called noise pairs. Choose their first classes independently uniformly on the possibilities.
* For each odd prime `r|(q−1)/2` take a generator `ζ_r` of the order-r subgroup. We need two marker products `η=−ζ_r` and `η⁻¹`. Realize each as a **pair** `a,η/a` with both good, again independently uniform in a for that product. Both here and for the noise pairs, the set of possible first classes has relative size `≥1−8·10^(−5)` by the union bound. All these pairs are to be represented by primes in the bin.
* `b=⌊κ V⌋` further distinct primes `≡1 mod q`, called neutrals, larger than `2T` but at most `T^{O(1)}`, with `0<κ≪ε` small fixed. Linnik suffices: assign distinct tags in `(2T,U)` modulo one common prime `U≍T³`, and use the simultaneous residue modulo Uq. This also separates rows. Bin primes are larger still.

Let S be the signed box on F alone. Then

    |S| ≤ 5^s · 9^{2ω((q−1)/2)} ≤ q^(.60 log 5+o(1)) = o(q^.97).     (10)

A noise pair gives only the five net digits `−2,…,2`. The size of the **list** of primes can be much larger than the log of this support because of the neutrals. We require:

* In A: `−1,−4,−1/4` are absent from S.
* In B: for `u` in the signed box on `5R`, `a∈{−1,0,1}`, `v∈S`, require

      u v (4B₀)^a ≠ −1;    if u uses any reserved prime nontrivially,
      also u v (4B₀)^a ≠ +1.                                      (11)

  The digits in u are `−1,0,1` at 5 and `−2,…,2` at each reserved prime, none equal to 5.

**Proof that these avoidances are possible.** First consider selections with net zero in every noise pair and equal digits within each marker pair. Then v is a product `∏(−ζ_r)^{j_r}`, `|j_r|≤2`. It cannot equal −1 since projection to each odd component would give `r|j_r` and force every digit zero. In A choose the generators as in `CAT4.md` §9: the order of 4 tends to infinity. If not squarefree, its odd-order part cannot occur (4 has odd order since q is 3 mod 4). Otherwise it has a prime factor `r≥7` for large q, where the component of 4 can be avoided by the four nonzero digits, by choice of generator. This works also for the inverse.

In B, for v=1 neither forbidden relation occurs as rational numbers, by positivity and unique factorization including the prime 2. Numerator and denominator of `u(4B₀)^a` are at most `4B₀²≤T^(.8+o(1))`, so the same holds mod q. For each nonzero marker digit vector, after fixing the other generators, a nonzero digit at r costs at most one choice of generator for each forbidden value since `r≥T^.02` and the digit has absolute value ≤2. The number of choices of digits and forbidden values is `T^{o(1)}`. Random generators therefore succeed.

Finally in both regimes every remaining putative relation uses a first random class in a pair with coefficient `±1` or `±2` in the exponent. Fix the others; there are at most two solutions. By the count in (10), counting **net** digits of noise pairs, and the `q^{o(1)}` possibilities for u, the failure probability is `o(1)`. This proves the claimed avoidance with high probability over the pairs.

### 5.3 Simultaneous Mellin control

For each nonprincipal χ put `z_i=χ(b_i)e^(iθ)`, where θ is a common free angle. With probability tending to one **both** products

    ∏_{i=1}^s (1+z_i)/2,                ∏_{i=1}^s (1+z_i+conj z_i)/3    (12)

are bounded by `q^(−.004)` in modulus for **all** χ and θ. Here each denominator is local. For the proof let `y=|cos(arg(z_i)/2)|`. The magnitudes of the factors are y and `|(4y²−1)/3|≤max(y,1/3)`. At order `>32`, the expectation of the 64th power of either is `<.103`: for an unrestricted uniform class use `binom(64,32)/4^32 + 3^(−64)` by expansion, then divide by the allowed proportion. At orders `2,…,32` the second moment is `<.612` by the same argument with `1/2 + 1/9`. Independence gives the respective powers s. For a nonnegative trigonometric polynomial of degree D the supremum is at most `(2D+1)` times the mean, by its Fourier coefficients. Apply this to the respective powers of (12) in θ with `D≤64s`. The total high-order failure probability is

    ≪ s q^(1+.004·64) .103^s = o(1),

and the boundedly many low orders cost `≪ s q^.008 .612^s=o(1)`. Thus we fix pairs satisfying both this and §5.2. The common angle is important; we do **not** take a union bound over the exponentially long frequency interval.

Write `y₀` for the left endpoint of the prime bin. In either law of (9) the digits at the s first primes of noise pairs are independent and uniform, binary or ternary. Freeze all other digits. Replace each of their logs by `log y₀`; this costs `O(Hs/√Y)` in f, negligible by choosing `c≪ε`. At a given total digit, the character-weighted probability is the corresponding coefficient of (12), bounded by `q^(−.004)`. There are at most `2s+1` choices of total; (9) follows. This argument uses the **exact single occurrences** supplied in §6, also for the residual M. At zero frequency the higher-order inverse test fails even without any smoothing.

### 5.4 All divisors of one shell

Set `w=1/H`. Among logs of the neutral subproducts take a length-`w/4` interval of maximum population Z, center v. There are `2^b` distinct subproducts with log span `O(log P)`, so `Z≥H` for `c≪κ`. Write `2n` for the number of bin primes counting all noise and marker pairs; `n=s+2ω((q−1)/2)` is even and `n/2≤s` eventually. Center a length-w interval near `v+n log y₀`, allowing displacement at most `w/8`. For each product of a neutral divisor and a divisor of B₀, and each number j of bin primes, arrange that either **all** corresponding j-subsets enter or none do. Indeed the endpoint exclusion needed per choice is `O(n/√Y)`; the total `O(2^b τ(B₀) n²/√Y)=o(w)` by `c≪κ≪ε` and `τ(B₀)=T^{o(1)}`. This interval still includes the Z maximizing neutral choices (with divisor 1 of B₀) and all central n-subsets. Primes of L are excluded by size (`B₀ F<P^{δ/4}`, `P⁻(L)≥P^δ` below). For each j, at most `O(Z τ(B₀))` small products participate, by covering a length `2w` interval. The whole shell contains at least `Z binom(2n,n)` divisors. Its absolute χ-sum is at most `O(n Z τ(B₀) 2^{2n} q^(−.004))`: the uniform subset polynomial for the bin is (12)'s binary product times factors of modulus ≤1, and coefficient extraction fixes j. This proves the stated normalized bound since `n=O(log q)`.

In any proper quotient killing −1 take n/2 full noise pairs. Otherwise the kernel contains an order-r subgroup for some odd r; take the marker pair with product `−ζ_r` and `n/2−1` full noise pairs. All Z neutral choices work in the **same** shell. This proves the shell claims once the prime supply is checked.

## 6. Prime realization and removal of accidental hits

Here are the changes and uniformities needed to use the sieve of `notes/z117/CAT4.md` §9 (also `notes/z84/BUDGET_MULTI.md` §1.2). In B use just one index i; write J=1 in this section in that case. Put `C_i=4B₀ F_i`. Require `p=C_i L_i−q_i` with `L_i` squarefree and `P^δ`-rough, for a small fixed δ below. We will not assume simultaneous primality of the `L_i`.

**Constant exponents.** Prescribe `x_i≡g_i mod q_i` primitive, hence `p≡4g_i`, `L_i≡g_i/B₀` there. Require `4g_i+q_j≠0 mod q_i` for all j. For exponents a of p and e common to the L-primes, both in `{−1,0,1}`, exclude

    u v 4^a B₀^(−e) g_i^(a+e) = −1 mod q_i,                          (13)

and in B also `=+1` if u uses any reserved prime nontrivially. In A set `u=B₀=1`. For `a+e=0` these exclusions were already imposed in §5.2. Otherwise there are at most two roots per equation. This leaves choices by (10), `τ(B₀²)=q_i^{o(1)}` and `φ(q_i−1)=q_i^{1−o(1)}`.

**CRT.** Let W contain 8, 105, the q's and all primes through `2T` in A, through `log log P` in B, taking the lcm with every `C_i rad(C_i)`. Use no other factors. In A this includes all prime divisors of `q_i−q_j`. At 2 take `p≡1 (8)` so each x is odd. At `r|F_i` take `p≡−q_i+r mod r²`; no collision since `r>2T`. At `l^a∥B₀` in B take `p≡−q_i+l^a mod l^{a+1}`; this covers 3,5,7 and gives `p≡1` at those primes, and `p≢−1` at each reserved l by roughness of `(q_i−1)/2`. At q's use the prescribed digits above. At remaining small odd primes in A take a nonzero square avoiding every `−q_i`: use 1 through `2J+7` and note there are more than J squares thereafter. In B take any unit avoiding the one forbidden residue. Thus `p≡1 (840)` and every `L_i` is a unit at every prime of W. Also `rad(W)|W/C_i`. In A a forced `k≤2T` must contain some q to odd exponent, hence equal that q by size. This proves the first-J specification, including composite candidates.

**Sieve parameters.** Use the unbounded clean scales U of `notes/z79/WILD_ES.md` §8 and `notes/z111/STEER.md` §4, (7) and following (Landau–Page, zero-free region, smoothed explicit formula, Gallagher/Bombieri log-free density). The exact input is: for a fixed nonnegative smooth bump in `(1,2)` with integral I and `P=U^A` for sufficiently large fixed A, the sum over primitive characters of conductor `≤U` of absolute errors of the smoothed prime-log sums from their principal term is `<IP/5`. We use this **subsequence** input, not a prime number theorem in every progression at every scale. Choose δ small in terms of A,J for the fundamental lemma at level `U^{1/2}`, limit `z=P^δ`; then choose α small in A, then ε,κ as in §5. We have `W≤P^{δ/4}`: the small-prime log expense is `O(α log P)` in A and `o(log P)` in B, bin cost `O_J(ε V log T)`, neutral cost `O_J(κ V log T)`, other factors `O_J(log T)`. In particular `WU^{1/2}≤U` and all planted primes are below z. These choices do not require a fixed lower bound on c in (9).

On units in this progression sieve out the J distinct roots `p≡−q_i (l)` at primes `l<z, l∤W`. Their density is `J/(l−1)` with survival product `V₀=∏_{l<z,l∤W}(1−J/(l−1)) ≍_J ((W/φ(W))/log P)^J` by Mertens. Use the lower fundamental lemma in dimension J as in the two cited notes (the inverse-product bound only improves on omitting primes). Including the progression, the minorant has mean `μ₀≥V₀/(2φ(W))` on the product of the unit groups. Its positive part is bounded by the survivor indicator, so mean absolute value `≤2V₀/φ(W)−μ₀≤3μ₀`. Each character coefficient thus costs at most `3μ₀`; each occurring character has primitive conductor at most `WU^{1/2}` since every minorant term factors through such a modulus. Prime inputs in the bump are units everywhere on this finite product. The clean-scale bound leaves prime-log mass `≥(1−3/5)IPμ₀`. Thus the survivor count is

    ≫_J M₀,     M₀=(P/W)((W/φ(W))/log P)^(J+1).

Deleting squares of primes ≥z from the `L_i` costs `O_J(P/z+√P)=o(M₀)` even over integers. Each `L_i>1` has boundedly many prime factors in terms of J and δ.

**Unequal exponents.** At i write `L_i=l₁⋯l_t` in increasing order and `u₀=∏_{j<t} l_j`. For exponents `e_j∈{−1,0,1}` not all equal, substitute for the last prime using the prescribed `L_i mod q_i`. Some earlier `l_j` now has exponent `e_j−e_t` of absolute value 1 or 2. Thus either forbidden sign in (13) with the actual factor exponents restricts that prime to at most two classes with other earlier residues fixed.

For fixed earlier primes the number of admissible last primes is `O_J(M₀/u₀)` (δ fixed). Indeed the last prime occupies one progression mod `W/C_i`, of length `P/(Wu₀)+O(1)≫z/W` when feasible. Apply the interval upper sieve to `l_t,p,L_j (j≠i)` in its progression parameter, with level `P^{δ/3}` and prime limit `P^η`, `0<η≪_Jδ`. At primes of W they are units; outside W below this limit slopes are units and roots distinct, corresponding to `p=−q_i,0,−q_j`. The dimension `J+1` product is `≍_J ((W/φ(W))/log P)^{J+1}`. The elementary interval remainders cost `O_J(P^{δ/3}(log P)^{O_J(1)})` by summing `(J+1)^{ω(d)}` through the level; this is absorbed since `z/W≥P^{3δ/4}`. For the earlier primes in `[z,3P]` the harmonic mass is bounded, and for the restricted prime `O_J(1/q_i)` by Brun–Titchmarsh and partial summation, uniformly since `q_i≪(log P)^64`. Sum the last-prime bound, ignoring order restrictions for harmonic sums. By (10) the total loss per window is at most

    O_J(M₀ · q_i^( .60 log 5 − 1 + o(1))) = o(M₀).

This completes the realization. In B the extra sign exclusion means all nonconstant reserve terms in (5) vanish even on the **positive** side, since each reserved prime occurs exactly twice in x. Therefore equality holds for all the stated weights. ∎

## 7. How much positive padding is actually payable? A sharp almost-all law

**Problem at the top end of (6).** `R=(log p)^(25.6+o(1))` is not merely expensive to force in a *successful* row. For almost all p **no** solution has that many distinct primes squared dividing its least denominator, even allowing adaptive choices and both types. The obstruction is not the existence of the rows. Here is the transition, including a positive result on the other side. Logs with subscripts in this section are iterated natural logs. Work on `X<p≤2X`, `L=log X`, `λ=log L`, `H₀=λ/log λ`.

### 7.1 Statement

**Theorem P (PROVED relative to Elsholtz–Tao Prop. 1.4, BT, BV, PNT, standard divisor bounds and the elementary moment inputs below).** For fixed integer `b≥2` take the following maxima over all sorted positive solutions `x≤y≤z` of `4/p=1/x+1/y+1/z`. Use zero for an empty count and one for an empty multiplicative maximum. Type II means both larger denominators are divisible by p.

* `D_b(p)`: maximum number of **distinct** primes l with `l^b|x`.
* `B_b(p)`: largest integer s with `s^b|x` for some solution; `P_b(p)` the corresponding largest prime.

On primes in probability,

    D_b(p)/H₀ → 3/b,        log P_b(p)/λ, log B_b(p)/λ → 3/(b−1).      (14)

Indeed for fixed `t>0` the proportions above `D_b ≥ t H₀` and `P_b or B_b ≥ L^t` (each separately) are respectively

    L^{min(0,3−bt)+o(1)},       L^{min(0,3−(b−1)t)+o(1)},             (15)

with probability tending to one strictly below the thresholds. Each result also holds for the Type II maxima only. The lower bounds are on solutions where the selected powers are entirely spare: the two opposite divisors have product dividing x **after** division by the selected power product. For example `P₂=(log p)^{3+o(1)}` in prime probability and the maximum number of reserved squared primes is `(3/2+o(1))H₀`. Upper bounds include all general solutions. These are intrinsic denominator statistics, not a count of unsuccessful trials. The almost-all limits survive restriction to any fixed positive-relative-density prime classes. The tail estimates in (15) are stated on all primes. Compare `notes/z108/STANDARD.md` §§6–11 on prime factors occurring **once** in **every** solution; this is a different extreme.

**Theorem Q (PROVED, additional inputs standard linear and upper-bound sieves; no GRH).** Restrict instead to `p≡1 (8)` and solutions with `4x−p=q` a prime in `(T,2T]`, `T=L^64`, retaining `q≡3 (8), (p/q)=−1, P⁻((q−1)/2)>T^.02` as in (6) but **not** pre-imposing R. Then (14) and (15) hold on this prime population with **every 3 in their exponents and limits replaced by 2**, again even for Type II and spare powers for the lower bounds. For example `D₂/H₀ → 1`. The upper bounds need neither roughness nor forcing.

**Why the top value in §2 really fails even after the elementary exit.** At `T=L^64` that value is `(12.8+o(1))H₀`. Require `p≡1` modulo 840 times the product of those first d primes. By Siegel–Walfisz the relative prime population is `L^{−12.8+o(1)}`, and none of these primes takes that exit. Yet by (15) only a fraction `≤L^{−22.6+o(1)}` of **all** primes can have that many repeated primes at any solution (sandwich d by fixed multiples of H₀). Thus a shrinking fraction even on this fibre can satisfy the top-budget test anywhere.

For clarity, these are new arguments for the reserve statistic using the reverse counts of `notes/z80/EXTREME.md` §1, the pinned-atom method of `notes/z79/LOWER_TAIL.md` §§2,4.3, and the eight-cell argument of `notes/z81/GEOM_COMB.md` §8. No expert or cross-lab review yet. We detail the uniformity since an ordinary mean lower bound on solution counts would not suffice.

### 7.2 Upper bounds for both types

First fix an arbitrary integer `1≤R≤L^C`, C fixed. The number of primes in the dyadic range admitting a solution with `R|x` is

    ≪ X L^{2+o(1)}/R     in general,    ≪ X L^{1+o(1)}/R    at a prime k in (T,2T].   (16)

In the second estimate we count primes admitting **some** such k across the entire band. The little-oh is uniform at fixed C. Indeed `X/4 < x ≤ 3X/2`, `k=4x−p`, `(k,px)=1`. Cancel an opposite pair from (1), orienting p first if present (for P we allow also `p≡3 (4)`, including the trivial `k=1`; the two-slot criterion needs no 1 mod 4 assumption). Writing `x=u v w`, `(u,v)=1`, one has either

    k | u+v                  or                k | 4u²w+1.            (17)

For the latter substitute `p≡4x` in `k|pu+v` and cancel v. Call the two variables in the displayed polynomial active, the remaining one passive. Remove R by splitting it among the three variables (`≤τ₃(R)=L^{o(1)}` choices). With the remaining variables `a,b′,c` in active, active, passive order, `x=R a b′ c`; the polynomials become `A a+B b′` or `K a² b′+1`, coefficients positive and ≤`4R²`. The actual k is coprime to every removed factor.

For `a b′ ≍ Y` the total number of candidate divisors k is `≪ Y L^{2+o(1)}`. For the quadratic expression apply [Elsholtz–Tao, Prop. 1.4](https://arxiv.org/abs/1107.1010) (`sources/elsholtz-tao-1107.1010.pdf`) in `O(L)` dyadic boxes of product `≍Y`: the sum of `τ(K a² b′+1)` per box is `≪Y log(2Y) log(1+K)` when `K≤Y^{O(1)}` (enlarge bounded ranges to 2). For the linear expression count divisors through the square root and double. The coefficient of the longer side, of length `V≥c₀√Y`, is a unit modulo each counted divisor by `(u,v)=1`. Thus each divisor costs `O(V/k+1)` choices on that side. The cutoff is `O(√(RV))=O(V)` for `Y≥L^{4C+4}`, giving the same estimate. For `Y<L^{4C+4}` both polynomials are polylogarithmic, so the divisor bound suffices.

On a passive dyad `c≍Z` the line `p=4R a b′ c−k` costs `≪ Z L^{o(1)}/log(2Z)` by Brun–Titchmarsh on an interval and the maximal order bound for `n/φ(n)` (use the trivial count on bounded dyads). Only reduced lines are needed. Take `Y≍X/(RZ)`; summing `1/log(2Z)` over dyads costs `L^{o(1)}`. This proves the first bound.

For the second, fix the prime k. Take coordinate dyads of product `≍X/R`, at most `O(L²)` choices. If an active side has length ≥k, that side has ≤2 classes modulo k for fixed other variables by (17), and costs its length divided by k up to a constant. Sieve for p on the **longest** side by BT: if active and longest, impose its k-class first, otherwise use the long passive side. The progression length in its index is `≥X^{1/3−o(1)}` and the sieve saves `L^{1−o(1)}`. This gives `(X/R)L^{1+o(1)}/k` per k summed over such dyads. If both active lengths are smaller, their entire harmonic cost is `O(log² T)` and each active pair has `O_C(1)` possible prime k by size of its polynomial; use BT on the passive side **after summing out k**. Summing proves (16).

**Removing the size limit.** The count of x with any `s^b|x`, `s^b>L^C`, is `≪ X L^{−C(1−1/b)}`. The sparse-set transfer of `notes/z80/EXTREME.md` §1 makes the input-prime proportion `O_A(L^{−A})` by taking C sufficiently large for b,A. Its input is the second moment `≪X L^{O(1)}` of the sum over `uvw=x` of the two divisor counts in (17); Cauchy over x suffices. For smaller powers, summing `1/s^b` over `s≥L^t` costs `≪L^{−(b−1)t}`. For d distinct reserved primes, summing `1/R` over their b-th power products costs at most

    d^(−bd) ∏_{l prime}(1+d^b/l^b) ≤ exp(−bd log d+O_b(d)).           (18)

Use all integers ≥2 for the product, Stirling below d and a convergent tail above. With `d=⌈tH₀⌉` this is `L^{−bt+o(1)}`. Dividing (16) by the prime population gives the upper estimates of P and Q.

### 7.3 Lower bounds for P: insert a spare product without destroying the pinned moment

Use a list of distinct pairwise coprime integers `R≤L^C` with `w=Σ_R 1/R=o(1)` and `w≥L^{−C}`. A singleton is allowed. Take `a,c,d` independently in `[X^.04,X^.045]`, with `(a,c)=1` and d divisible by at least one R. For

    f=4acd−1,    p≡−a/c mod f,

count the atom with weight `φ(f)/f`. A hit gives `b′=(cp+a)/f`, `k=4adb′−p=(a+b′)/c=(p+4a²d)/f`, so `x=ab′d=(p+k)/4`. Here `0<k<p`, and `a,b′` are opposite divisors paid without using R. The resulting Type II denominators other than x are at least p, so x really is least. The notation b′ is independent of the exponent b in (14).

For the weighted count N on Haar units (independent uniform units at each prime power, consistent under reduction),

    μ=𝔼N ∼ (.005 L)³ w /(4ζ(2)),      𝔼N² ≤ μ+(1+o(1))μ².             (19)

The first assertion follows by harmonic summation of `1/f`, Möbius for primitivity, and the first two inclusion-exclusion bounds on the list (pair intersections have total harmonic density `O(w²)`). In fact the d harmonic mass for one multiple condition m is `.005 L/m + O(X^{−.04})` for every `m≤L^{2C}`. For the second, pin any atom i, with `p≡v (m)`, `m=f_i`, v a unit. The conditional expectation of another atom's contribution is

    (1/f) φ(g) [a+vc≡0 mod g],    g=(f,m).

Delete the pin itself; bound the list indicator above by the sum of the individual divisibilities. For each `d=R D` the remaining sum is `(1+o(1))(.005 L)³/(4ζ(2)R)` uniformly, as we now verify. The factor φ(g), not g, allows ordinary complete averaging without a primorial cutoff.

Expand it with the indicator as `Σ_{h|m,h|f} Σ_{j|h} μ_Mob(h/j) φ(j) [j|a+vc]`. In the complete residue model on `(a,c,D)`, for any h coprime to R, conditional on `h|f` the a,c residues are independent units mod h (D uniquely prescribed). Primitivity at primes dividing h is automatic. Averaging the j term cancels `φ(j)` exactly, so after summing j only `h=1` remains, with primitive density `1/ζ(2)`. Even h never occurs and h sharing a prime with R cannot divide f. Each term after averaging in absolute value is ≤`1/h` since D had to be prescribed. Thus the completed terms `h>X^.001` cost a power saving, as there are only `X^{o(1)}` terms.

To justify completion on smaller h, use the harmonic weight `1/(4RacD)` in place of `1/f` before expansion (relative `1+O(X^{−.12})` on nonnegative terms). Insert Möbius for `(a,c)=1` through `X^.005`. Per dyadic subbox of side scales ≥`X^{.04−o(1)}` the omitted common-divisor tail, even times j, is `O(X^{.001−.005+o(1)})` in harmonic mass after removing `1/(4R)`; this follows by counting multiples in each of a,c, also in the complete model. For each retained divisor the harmonically weighted residue average differs from its complete mean by `O(X^{.001+.005−.04+o(1)})` before multiplying by j, by splitting each interval into periods (including clipped ends). Summing those errors, with j, still saves a power. Deleting the single pin in this range is negligible.

For large h on the actual dyads `A,B,E` for `a,c,D`, keep primitivity. Distinct fractions `a/c` satisfying `j|a+vc` are separated by `≥j/(4B²)`; there are `O(1+AB/j)` of them, each allowing `O(1+E/h)` choices of D. The harmonic cost after multiplying by j and removing `1/(4R)` is

    ≪ 1/h + 1/E + j/(ABh) + j/(ABE).

The last term also saves a power: `j|a c_i−a_i c`, so when the determinant is nonzero `j≤2X^.09`, whereas `ABE≥X^{.12−o(1)}`. Otherwise the reduced pair is identical and `h | d−d_i`, nonzero by pin deletion. This proves the uniform nonpin estimate. Adding the diagonal with weights ≤1 proves (19).

Both moments transfer to primes up to additive `O_A(L^{−A})` for every fixed A by BV exactly as in `notes/z79/LOWER_TAIL.md` §4.3. Indeed joint moduli are `≤X^.28` and at modulus l multiplicity is bounded by `(Σ_{f|l}τ₃(f+1))²` even here (list union counted once). Its square summed with weight `1/φ(l)` costs only log powers: `(Σ_{f|l}τ₃(f+1))⁴ ≤ τ(l)³ Σ_{f|l} τ(f+1)^8`; write `l=fv` and use `τ(l)≤τ(f)τ(v)`, `l/φ(l)≪log log(3l)`, Cauchy and fixed divisor moments also on `f+1` as in that proof. Cauchy applied to the maximal progression discrepancy with one copy bounded by `O(X/φ(l))` and the other summed by BV pays arbitrary log powers, including division by the prime population. No GRH here.

It follows that the prime probability of a hit is at least `μ/(1+(1+o(1))μ)` up to a relative `1+o(1)`. For `D_b` take the singleton R equal to the b-th power of the product of the first `⌈tH₀⌉` primes; `w=L^{−bt+o(1)}` by PNT. For `P_b` take all `R=l^b` with l prime in `[L^t,2L^t]`; `w=L^{−(b−1)t+o(1)}`. This proves P, including the lower tail-size estimates above the typical maximum. ∎

### 7.4 Lower bound for Q: a growing reserve and a prime offset on the same row

First pick the entire set 𝒬 of primes `T<q≤2T`, `q≡3 (8)`, `P⁻((q−1)/2)>T^.02`. Then `|𝒬|≍ T/log² T` by BV and the linear sieve as in §5.1; the upper bound also follows from the dimension-two upper sieve on q and q−1 at odd primes. The sign `(p/q)` will be imposed on **p**, so we need no GRH. Take one of two lists of pairwise coprime reserves:

* For `D_b≥t H₀` take `d=⌈t H₀⌉`, `J=⌈log d⌉`. Make J disjoint groups of d primes each, in order from the `(d+1)`st prime `3 mod 4` onward. For each group take `R_i` equal to the b-th power of its product. Then `R_i=L^{bt+o(1)}` uniformly by PNT.
* For `P_b≥L^t` take all `R_i=l^b` for primes `3L^t<l≤6L^t`, writing J for their number. Then `R_i=L^{bt+o(1)}` and `J=L^{t+o(1)}`. Even at `t=64`, no q is one of these primes.

In either case `J→∞`, `R_i/φ(R_i)≪1`. Put `Z=L^{256+t}`. For each i and q use atoms

    a∈[X^.01,X^.02],   b′∈[X^.03,X^.04],   q | a+b′,
    p≡−q mod R_i ab′,      (p/q)=−1,

with a,b′ squarefree, coprime and having all prime factors >Z. These are Type II hits with `R_i|x`, `ab′|x/R_i`, `k=q<p` and x least. On Haar units conditioned on `p≡1 (8)` each atom has mean `1/(2φ(R_i)φ(ab′))`. On each contained dyadic pair of scales A,D there are `≫ A/log Z` choices of a and then `≫D/(q log Z)` of b′ by the ordinary linear sieve (level `X^.002` on the respective intervals/progression, primes up to Z, excluding q on the progression). Removing squares costs `O(A/Z+√A)` or `O(D/Z+√D)` and common factors cost `O((D/Z+1)L)` for fixed a. Thus `β_q=Σ_{a,b′}1/(2φ(ab′))≥β₀=c L²/(T log² Z)` with sufficiently small c.

Weight every atom by `(β₀/β_q) w_i`, where `w_i=φ(R_i)/F≤1`, `F=max_i φ(R_i)`. Write `w=Σ w_i/φ(R_i)=J/F`, so total mean `μ=|𝒬|β₀ w=L^{2+o(1)} w`, and every i contributes `μ/J`. We claim the variance is `O(μ)+o(μ²)`, even if μ is small.

* At distinct q and distinct i the atoms are independent or incompatible: a shared denominator prime exceeds the difference, and the reserve, sign and rough-label prime sets are disjoint. At distinct q with the same i, compatibility requires `q≡q′ mod R_i` and the joint probability is at most the product times `φ(R_i)`. If `R_i≤√T`, each q has `O(|𝒬|/R_i)` possible q′. Indeed on a progression of that modulus and fixed class mod 8, sieve out 0 and 1 at odd primes through `T^.02` except those dividing `R_i`, applying the dimension-two upper sieve at level `T^.25`; omitted factors cost `O((R_i/φ(R_i))²)`, the progression length is `≫√T`, and the remainder `O(T^.25 log^{O(1)}T)` is absorbed. This case costs `O(μ²/J)`. If `R_i>√T` the trivial `O(T/R_i)` bound for **other** q′ suffices, zero for `R_i>2T`: the cost per i is `O(log² T · (μ/J)²)=o(μ/J)` since then `μ/J≤L^{−30+o(1)}`.
* At the same q the diagonal costs ≤μ. Identical `(a,b′)` at different i cost `O(|𝒬|β₀ w²)=o(μ²)` in total since `(β₀/β_q)² β_q≤β₀` and `|𝒬|β₀=L^{2+o(1)}`. For **different** label pairs group primes of the lcm of `ab′` and its counterpart into the eight nonzero types in `{−1,0,1}²` by their exponents in the two ratios. The rows have rank two (proportionality means identical or reversed, impossible). Two occupied columns have determinant `±1` or `±2`. With the other products fixed the two opposite-ratio equations allow at most two pairs of residue classes for these cell products by elimination. Each occupied product exceeds Z, hence its harmonic cost in one class is `O(L/q)`, versus `O(L)` unrestricted. The cell products determine the labels; replacing inverse totient by reciprocal costs `L^{o(1)}`. Summed over q this costs `≪ L^{8+o(1)}/T` before the reserves; including them multiplies the bound by at most `w+w²`, since `Σ w_i²/φ(R_i)≤w`. This is `o(μ+μ²)`.

Transfer both moments to primes in `1 mod 8` as in §7.3: moduli are `≤X^.13` including reserves and q's, and multiplicities at l are at most `L^{O(1)}τ(l)^{O(1)}` by choosing i's, q's and sign classes (polylogarithmic), then factors of l. BV therefore supplies arbitrary additive log savings even relative to these moments at each fixed t. The probability of a hit tends to one if μ tends to infinity and is `≫min(1,μ)` in general. Substitution of w gives both lower assertions with the claimed exponents. ∎

## 8. Self-attack, controls and remaining step

**Could nonvanishing itself work?** In B, `U(χ)` for the uniform list `M=x/R` is a product of geometric sums. At a faithful χ a zero requires a prime-power factor `l^a∥M` with `ord_q(l)>1` dividing `a+1`. At an even such order the half-order already pays −1; an odd order can instead pay a whole positive subgroup. Neither the poles nor the zero-free half-plane of a complete L-function provides such a factor of M. And none of our no-hit estimates bounds a signed combination with enough relative precision to contradict (5). In §3 knowing only the nonzero-ordinate jets, even with no error, is weaker still.

**Falsifiers.** New panel checks are EVIDENCE (one local exact integer engine, no independent replay; the illustrative spectral scores in the script use floating point). `scripts/z120_artin.py` tests the integral identity by cross multiplication. First k below means first in the scan, not first forced k. Asymptotic constructions are not inferences from the controls.

|Screen|Outcome|
|---|---|
|F1 odd squares|No forced row at a coprime odd square. For `n=m²`, Jacobi is + on every x-factor and the whole n-block by `notes/z84/SUMPROD_EXPAND.md` §2. This does not apply to separate factors of n. No opposite pair with the whole block at 9,25,49.|
|F2 numerator 8 / C-even|The q in (6) and §§4–6 is 3 mod 8 at p≡1 mod 8, so the 8-window is **not integral**. No full 8-hit at 11,17,131,241 in the complete smallest-denominator range (131 also lies outside our p-domain). All 12 `data/z58/screens/r8_zeros_1e10.txt` primes and `6955940568721` have full 8-hits by k=23, not (★)-line 8-hits. The group lemma alone is numerator-blind.|
|F3 composites|At 4545 no coprime x-only hit through `2n`; including the whole n-block, k=31 works. At the (★)-miss 17401609, k=15 works already x-only. No extrapolation of a prime-only statement.|
|F4 restricted primes|At all 14 (★) misses in `data/z58/screens/star_prime_zeros.txt`, x-only hits occur by k=23; at 3361 k=3 works. The forced-prime **compressed** diagnostic through 301, requiring a square reserve, no residual hit, a nonzero proper truncation and a score in `(10⁻⁵,.95)`, finds examples at 10 of the 14, not at 3361. Failure of that restricted diagnostic says nothing about ES.|

Replay from the repo root:

```sh
. ~/.bashrc
(ulimit -v 900000; timeout 80 uv run --offline --no-project python -B scripts/z120_artin.py)
```

**Next lead (Assessment).** In (6) use the groups of §7.4 with `d=⌈(1−ε)H₀⌉`, `T=L^64`, fixed `0<ε<1`, not the overspent top value; use only S at `ρ=exp(−.02d)`, and the residual complementary pairs `{a,M/a}` at `M=x/R`. For each pair take the midpoint of the two vectors `(√W(χ)χ(a))_{χ∈S}`, `(√W(χ)χ(M/a))_{χ∈S}`. The common phase at each χ makes these real after rotation. If at **one** row the squared distance of their convex hull from zero is `<(1−ρ)m/τ(M)`, (3) gives a positive integral Type II hit. Consequently, on a global failure every such row has a unit separating direction with every such midpoint's projection at least `√((1−ρ)m/τ(M))` (nearest point in a convex hull). This is an explicit joint separation problem on `≤m exp(−.19d)` modes, not a hypothesis that one mode is exceptional. Try to exploit the dependence of these directions on the **same p** as q varies, with the fresh factors of M kept; individual order bounds and near-null spectral interpolation do not provide it. Theorem Q shows zero distance is usual (use the opposite pair and average with its complement); it gives **no** estimate forcing small distance on even one row at an arbitrary p. This would require new information beyond prime averages or a fixed menu. No signed Egyptian, BM, thin-family, or weak-arithmetic transfer is used.
