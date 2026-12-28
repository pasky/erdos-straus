# z120 ARTIN — positive interpolation on the **actual** divisor labels

## §0

Result: Positive interpolation needs paid shifts; the maximum number of distinct primes occurring at least b times in the least denominator of a solution has normal order `(3/b) log₂ p/log₃ p` for each fixed b≥2, with a different threshold in the forced prime band, but no pointwise hit was forced.

Label: PROVED (Theorems P and Q §7, relative to ET Prop. 1.4, BV, BT, PNT, standard sieves and the cited elementary estimates; §2 prescribed-p supply relative also to Dirichlet GRH; counterfamilies §§3–6 relative to specified classical inputs, **not** GRH); Assessment (transfer); EVIDENCE (§8 panel).

Scope: §7 is about actual positive integral ES solutions, **almost all primes**, not each prescribed p. §§3–6 concern selected windows, not the whole search. No proof or disproof of ES; no verification or refutation of an external manuscript.

**Second pass:** PROVED (§§9–10, elementary except for the prescribed-p row supply as in §2): on separated squarefree reserves of d primes a common `O(d² log k)`-character test of actual residual labels, simultaneously for every reserve partition, has optimal order `1/d` pair margin; the optimal purely odd margin is only of order `2^(−d)`. PROVED (§§11–14 relative to the sieve inputs of §§5–6, Linnik and Siegel–Walfisz): at fixed public data on J selected prime rows one can program the exact required reserve word, or on misses positively annihilate any preselected `c_J q/(3^d log q)` nonprincipal modes even with (32)'s Mellin jets. For relative accuracy at pushed energy `≥1/B`, a nonprincipal quadratic overlap test costs `B q^{o(1)}` modes at fixed precision, sharp in the exponent for the uniform no-hit lower bound of §14.2 at `B=q^b`, `0<b<1`. These are row tests and method counterexamples, **not** existence at some row for each p.

Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [ARTIN](../../data/z120/xreview/REVIEW_ARTIN_OPUS.md), [ARTINB](../../data/z120/xreview/REVIEW_ARTINB_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §7 P,Q also rely on z80 EXTREME §1, z79 LOWER_TAIL §§2,4.3 and z84 SUMPROD_EXPAND §§1–2; interchange a,b as needed in ET Prop. 1.4. Q's population in (14)–(15) is **all** primes p≡1 (8) in (X,2X], including zeros; maximize only over solutions with prime q=4x−p in (T,2T], T=(log X)^64, q≡3 (8), (p/q)=−1, least prime factor of (q−1)/2 > T^.02. The upper bounds do not need forcing or roughness. In (16) require R dividing the least denominator of some solution; “both active lengths are smaller” means smaller than k. In the G(h) calculation the bound on an averaged term is per j. No uniformity as the fixed exponent b grows.
> * §§2,10.1 prescribed-p supply relies on Dirichlet GRH (external Lean check reported, unrefereed). The PNT in the fixed class gives log R≤(.4+o(1))log T for the first d primes; this already suffices since .56+2/64=.59125<.6, regardless of the sign of o(1). In §3 take arbitrarily large prime h≡1 (4). The §8 F4 diagnostic also includes q≡7 (8) and reserve 2, outside (6); §1's paper1 reference at line 2179 uses log r_n.


Triage: HEADLINE (§7 P; Q restricted as in the erratum; priority unchecked); METHOD-CX (§§3–6, including a scoped negative answer to `Z52D_FOURIER.md` §3.6, and §§9–14). No additional STATUS delta for the second pass.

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

**First-pass lead (Assessment; revisited below).** In (6) use the groups of §7.4 with `d=⌈(1−ε)H₀⌉`, `T=L^64`, fixed `0<ε<1`, not the overspent top value; use only S at `ρ=exp(−.02d)`, and the residual complementary pairs `{a,M/a}` at `M=x/R`. For each pair take the midpoint of the two vectors `(√W(χ)χ(a))_{χ∈S}`, `(√W(χ)χ(M/a))_{χ∈S}`. The common phase at each χ makes these real after rotation. If at **one** row the squared distance of their convex hull from zero is `<(1−ρ)m/τ(M)`, (3) gives a positive integral Type II hit. Consequently, on a global failure every such row has a unit separating direction with every such midpoint's projection at least `√((1−ρ)m/τ(M))` (nearest point in a convex hull). This is an explicit joint separation problem on `≤m exp(−.19d)` modes, not a hypothesis that one mode is exceptional. Try to exploit the dependence of these directions on the **same p** as q varies, with the fresh factors of M kept; individual order bounds and near-null spectral interpolation do not provide it. Theorem Q shows zero distance is usual (use the opposite pair and average with its complement); it gives **no** estimate forcing small distance on even one row at an arbitrary p. This would require new information beyond prime averages or a fixed menu. No signed Egyptian, BM, thin-family, or weak-arithmetic transfer is used.

## 9. Second pass: use the **other parity** to pay for a sharper cutoff

### 9.1 A squarefree version of (3) (PROVED)

In §§9–14 reset `R=∏_{i=1}^d l_i | N` (one copy each), `M=N/R`, `W=∏(1+Re χ(l_i))`. Then (3), (5) remain valid: the local coefficients at 0 and ±1 are 1 and 1/2. If `2R²<k`,

    |S|/m ≤ ρ^(−1/2) (2√2/3)^d.                                    (20)

Indeed for `y=cos θ`, `u=y+1/2`,

    √(1+y) ≤ (1+u−2u²/9)/√2.

This is the quadratic interpolant with a double node at −1/2 and a simple node at 1; the third derivative of the square root is positive, so use the Hermite remainder and continuity at −1. Its circle mean is `2√2/3`. Multiply these nonnegative majorants: orthogonality leaves just the product of means since all exponents are at most two in absolute value. Apply Markov to `√W`. In particular `ρ=exp(−.02d)` saves a factor `exp(−.048d)`. At a forced prime q the quadratic term for uniform `M=x/R` still vanishes: either some reserved prime is negative and W vanishes, or M is negative and the complementary average vanishes.

The trouble with (20) isn't just the saving in the exponent. On a residual pair whose ratio becomes −1 only with **every** reserve digit nonzero, a unique such shift in the absence of other coincidences contributes only `−2^(−d)` to the off-diagonal entry in (5). Dropping terms by an absolute bound `ρ` much bigger than this doesn't certify that pair. The next test detects **every** hit at the row, including those corners, with an inverse-linear rather than exponential gap. It uses a positive combination of squared Fourier amplitudes; the even component is essential for the uniform gap in §10.2. Compare the signed-lift versus Boolean-label question in `SYNTHETIC.md` §§5–8 at `e77e2300a`: the correction here is to a kernel on the projected ratios, not a simultaneous choice of legal lifts.

### 9.2 The simultaneous margin theorem (PROVED)

Write `l^v=∏l_i^{v_i}` in G. Suppose `d≥1` and

    |v_i|≤12d,    l^v=±1 in G      ⇒      v=0, sign +.                 (21)

For **every** subset I of the d axes take `R_I=∏_{i∈I} l_i`, `M_I=N/R_I`, and

    C_I = {−l^v : |v_i|≤[i∈I]}.

By splitting two divisors into reserved and residual parts, (1) is equivalent to `a/b∈C_I` for some `a,b|M_I`, for **each** I separately. This holds also when a reserved prime divides M. Set

    h=3d,     b₀=h/(h+1),     λ=(2h+1)/(2h+2),
    γ=(1−λ)b₀^d/(1+λ) ≍ 1/d.

There is a common list of `O(d² log k)` characters, depending only on the modulus and the axes, and for each I a probability on the list giving a real kernel `K_I(g)=Σ w_{I,χ} Re χ(g)` with

    K_I(1)=1,    K_I(g) ≥ 0 outside C_I,    K_I(g) ≤ −γ/2 on C_I.     (22)

There is also a deterministic formula **before sampling**, with gap γ, below. No alias tests involving residual labels are hypotheses. A signed digit of size 2 or more need **not** be payable, and can even give −1 on the actual residual list: the test guards against this.

Here is the joint convex-hull form. For fixed I put `F(a)=(√w_{I,χ} χ(a))_χ`, with real inner product, on the **divisors** of `M_I`. Write `D=τ(M_I)`. For a miss, simultaneously in I,

    ‖Σ_a μ_a F(a)‖² ≥ Σ_a μ_a²                      (μ_a≥0).         (23)

Indeed one may use the sum of squares **after** pushforward, by (22). For a hit, for every I there is a probability giving a ratio of left to right `≤1−γ/2`: use two opposite-after-reserving labels with equal masses (distinct by (21)). Equivalently on a miss, for every strictly positive unit vector t in `ℝ^D`,

    dist(0, conv{ F(a)/t_a : a|M_I }) ≥ 1.                            (24)

Use Cauchy, then take t tending to `μ/‖μ‖₂` for the converse. More explicitly the infimum of the squared distances is the infimum of the ratios in (23), by writing convex weights proportional to `μ_a t_a`. Thus a hit forces the infimum to be `≤1−γ/2`. The separating directions for (24) must pay **every** allocation t, not just the constant t of §8. Conversely we don't claim a prescribed t will see the deficit. We keep the original divisors: symmetrizing with the complement preserves zero in §8, but can dilute a nonzero deficit here. Nor does an unknown violating t make (24) a single convex program.

### 9.3 Proof: an even majorant only where the extra powers would cheat

Use the nonnegative polynomials on the circle

    A_j(z) = (1+Re z)^j / c_j,     c_j=2^(−j) binom(2j,j),
    Q(z) = λ A_{2h}(z) + 1−λ.

The Laurent coefficient of `A_j` at `±r` is `a_j(r)=binom(2j,j−r)/binom(2j,j)` for `r≥0`, zero past j. All central coefficients are 1. For a character write `z_i=χ(l_i)` and use

    P = ∏ A_h(z_i),      B_I = ∏_{i∈I} Q(z_i) ∏_{i∉I} A_{2h}(z_i),
    K_I^0(g) = [Σ_odd P χ(g) + λ Σ_even B_I χ(g)] / [m(1+λ)].        (25)

By (21) the two means are one, also by parity orthogonality for even characters (`[g=1]+[g=−1]`). This is real by conjugation. Distinct signed monomials `±l^v` through `|v_i|≤2h` are distinct labels, by differences. At `g=±l^v` the value is

    [±p_v + λ b_{I,v}]/(1+λ),

where the lower-case letters are the Laurent coefficients of P and `B_I`; elsewhere it is zero. In a reserved coordinate `λ a_{2h}(1)=b₀=a_h(1)`. Thus on legal v both products equal `b₀^{|supp v|}`. On any **illegal** v we have `λ b_{I,v}≥p_v`. To check this when `p_v>0`, the ratio `a_{2h}(r)/a_h(r)` starts at 1 and grows by successive factors

    [(2h−j)/(2h+j+1)] / [(h−j)/(h+j+1)]    (0≤j<h).

The first is `1/λ`; all are at least `1/λ` since each is `1+h(2j+1)/((2h+j+1)(h−j))`. An unreserved nonzero digit earns the first factor. A reserved nonzero digit spends it via Q, but an absolute digit ≥2 earns another. This proves the guard and (22) with γ for (25). Merely taking P on the odd spectrum would reward an unpaid exponent.

**Deterministic compression.** Take `ρ=γ/32`, `B_*=∏ Q(z_i)` and keep only

    odd: P>ρ,        even: λ^(−d) B_*>ρ.                              (26)

This is one list for all I since `B_I≤λ^(−d) B_*`, `λ^(−d)≤exp(1/6)`. At most ρ probability mass is discarded for each I. Adding that much **actual discarded mass** at the trivial character preserves the diagonal, raises all real entries and changes any by at most `2ρ`. The list occupies a fraction

    ≤ ρ^(−1/3) (C d^(−1/3))^d                                      (27)

of the full spectrum for an absolute C. Indeed `A_j^(1/3)` for `j=h,2h` is a Laurent polynomial with circle mean `c_{j/3}/c_j^(1/3) ≪ j^(−1/3)` by Stirling. Use `Q^(1/3)≤λ^(1/3) A_{2h}^(1/3)+(1−λ)^(1/3)`. Product means on either parity are exact for the resulting polynomials by (21). Apply Markov. The principal character is retained, not an invisible pedestal.

**Sharper geometric cutoff.** Write `u_i=(1−Re z_i)/2`, `s=Σ u_i`. In (26) one can also insist on

    s ≤ log(e^(1/6)/ρ)/log 2.                                         (27a)

Indeed `2^s≤∏(1+u_i)`. Under each parity probability of (25) the latter product has expectation `≤(1+1/(2h+2))^d≤e^(1/6)`: coordinate means of `Re z_i` are at least `b₀`, and (21) applies through `2h+1`. The additional loss is at most ρ. On **uniform** characters of either parity the fraction with `s≤Z`, `1≤Z≤d`, is at most

    (C √(Z/d))^d.                                                     (27b)

Take `r=⌊d/Z⌋`. On this region `∏(1−u_i/2)^r ≥ 2^(−rZ)`; its mean is at most `(C/√r)^d` by (21) and the circle integral (use `1−u_i/2≤exp(−c θ_i²)` for principal angles). Thus (27a) alone improves the exponent 1/3 in (27) to `1/2−o(1)`. To use both cuts together run them with ρ/2 instead of ρ.

**Sampling proof of the shorter list.** On the retained list use the reference masses in (25) with full I (i.e. `B_*`), conditioned on retention. The density of the **unnormalized retained restriction** for any I relative to that probability is at most `λ^(−d)<2`. Draw `O(ρ^(−2)(log |G|+d+1))` independently, reweight by these known densities, and average. Hoeffding and a union bound over `2^d |G|` real entries give a choice with errors ≤ρ everywhere, including at the identity. Add `2ρ` at the principal character and divide each kernel by its resulting mass, between 1 and `1+3ρ`. Off the targets the numerator is nonnegative, and on them it is at most `−γ+4ρ`, proving (22). The term d is absorbed by `log k` by (21). This existence proof uses no residual labels. It does not say a modest sample estimates a deficit of order `1/τ(M_I)` to small relative error; **one-sidedness of each off-diagonal** is why the sparse test is sound even on long lists.

## 10. What is available at a prescribed prime? What does the parity gain buy?

### 10.1 Supply and a pointwise deletion (PROVED; supply relative to the §2 inputs)

Take a sufficiently large prime `p≡1 (8)`, `L=log p`, `T=L^64`, fixed `0<t≤2`, `d=⌈t log L/log log L⌉`. Take d primes `3 mod 4` after any fixed initial segment, in order; `R=L^{t+o(1)}`. Outside the §2 elementary exit, there are `≫ T/(R log² T)` rows (6) with this **squarefree** R and (21) at this p. Indeed the proof in §2 only needs R odd of the indicated size and no `l_i|p+1`. For (21) each unwanted relation puts q among the prime factors of a nonzero integer of size at most `2R^{12d}`. This costs at most

    (24d+1)^d O(1+d log R) = L^{t+o(1)}

primes. On these separated rows (27a,b) retain at most a fraction `L^{−t/2+o(1)}`; the sampled common list is only `O((log L)³/(log log L)²)`. In contrast to §7 the number d here is **not** a normal-order assertion for primes occurring once. The repeated-prime statistic gives no such upper bound.

I tried to exploit the dependence of (24) on p via the same factors occurring on many rows. Here is a quantitative limit, keeping the complete list available. Fix any small constant `δ>0` and put `Y=T/(R L^{1+δ})`. On all but `o(T/(R log² T))` prime rows with `R|x` in the band, **every** hitting word with full reserve I requires the following of its residual part. Write `M=x/R=abc` where a,b are the two sides after cancellation on M, c is unused, and keep the p-digit separate if allowed. Then

    min(ab,ac,bc)>Y.                                                 (28)

Indeed if one pair has product ≤Y enumerate that pair and omit the third group as in `notes/z108/POWER.md` §7. Its residue is `p/(4R)` divided by the product of the pair. Insert that in `p^j (a/b) l^v`, with `|j|,|v_i|≤1`. This positive rational depending on p, not q, is never −1 as a rational. Adding one, its numerator is of polynomial height in p. Each choice deletes `O(L/log T)` primes q, and there are `O(3^d Y log(2Y))` choices. This proves (28) for prescribed p without GRH. Each of the **three products** can then divide `(p+q′)/(4R)` for at most `O(L^{1+δ})` rows in this band, by spacing. Individual prime factors could still be reused across many more rows. Nor can we throw away the exceptions in a proof requiring only one hit. This leaves a serious obstacle to using just a few highly shared packets in (24).

### 10.2 Sharp orders for universal pair tests (PROVED)

For full I consider unit vectors attached to all `g∈G`, required to have inner product `≤−η` for ratios in `C_I` and `≥0` for all others. This is a uniform **pair margin**, not a lower bound for arbitrary decision procedures. Under (21):

* With arbitrary real unit vectors the best order of η is `1/d`.
* With the real kernel of a probability on **odd characters alone** it is `2^(−d)`, even using the entire odd spectrum.

For the first upper bound, set `r=⌊d/3⌋≥1` (smaller d are trivial) and make r blocks of three axes. For words `u,v∈{1,2,3}^r` take one label to be the product selecting u in each block, the other **minus the reciprocal** of that selecting v. Their ratio is in `C_I` iff they differ at every position: any agreement creates exponent 2, by (21). On three letters write `D=(J−Id)/2` with J all ones. Compare the Markov operators `T₀=D^{⊗r}` and `T₁` averaging the replacements of one factor by Id. The corresponding expected cross inner products, starting u uniformly, differ by at least η. They differ by at most `‖T₁−T₀‖` by vector-valued Cauchy, since both fields of vectors have mean squared norm 1. On a tensor with j mean-zero coordinates and all others constant, the difference has eigenvalue `−(3j/r)(−1/2)^j`. Thus `η≤3/(2r)`. This uses a real submatrix of the ratio test, not a dimension bound on the vectors.

For the odd-only assertion write K for the even-in-inversion real part of the transform. Since `K(−g)=−K(g)`, positivity forces **zero** off `±{l^v: |v_i|≤1}`, and `K(l^v)≥η` on the cube. Smooth the distribution of `χ(l_i)` (symmetrized by conjugation) by independent Fejér kernels of order `n=d+1`, coefficients `(1−|j|/n)₊`. This is a nonnegative torus polynomial. By (21) only frequencies in the cube survive. Its average at the `2^d` sign vectors is 1, so its average there times the product of the signs has absolute value at most 1. The latter is exactly

    (1−1/n)^d Σ_{v∈{±1}^d} K(l^v) ≥ (1−1/n)^d 2^d η.

Hence `η≤e·2^(−d)`. The odd product in §9.1 attains `2^(−d)` by orthogonality. Compare §9.3: the even component permits a **positive** value at both antipodes of an illegal word rather than forcing two exact zeros. The argument does not bound tests allowing negative errors at nontargets, or using the private residual factors to design the kernel.

### 10.3 Inverse theorem: a principal pedestal is not the parity gain (PROVED)

In fact if a probability on characters attains uniform pair margin `η≥c/d` for fixed `c>0`, it must give **positive constant mass** to each of two rare sets for large d. In the notation of (27a), for constants `a>0, B<∞` depending only on c these are

    odd:  a≤s≤B,           even:  s≤B and max_i u_i≥a.

Each set has relative size `≤(C_c/√d)^d` on its parity by (27b). So a substantial nonprincipal even part must be near the joint return but have at least one definite displacement. This also explains the shape of Q in (25): occasional free coordinates on top of a very concentrated product.

Here is the proof. Evaluate the kernel at `−l^v`. Consider independently choosing digits 0,1,−1 with probabilities 1/2,1/4,1/4. The averaged phase before the minus sign is `P₀=∏ p_i` with `p_i=1−u_i`. Compare with two new distributions, each replacing **one uniformly random coordinate**. In the first replace its characteristic function by `7/8+cos(2θ_i)/8 = p_i+u_i²`; in the second by `p_i cos θ_i = p_i−2p_i u_i` (add an independent fair ±1 to the digit). Both are positive laws. On a legal v with n zeros their masses relative to the original law are respectively

    7n/(4d),              1−n/(2d).

Both ratios are ≤.95 when `.4d≤n≤.54d`, and bounded absolutely elsewhere. The exceptional original probability is exponentially small by Hoeffding. Outside the cube the kernel is nonnegative, inside it is `≤−η` and everywhere bounded by one. Therefore **each** replacement raises its expectation by `≥.05η−O(exp(−c₁d))` for an absolute `c₁>0`.

The first phase change is `Σ u_i² ∏_{j≠i}p_j /d ≥0`, so only even mass can help. The second is `−2s P₀/d`, so only odd mass can help. Multiplying by d, the absolute changes are bounded by `e^{1−s} s max_i u_i` and `2s e^(−s)`, respectively. These are bounded everywhere and uniformly small off the respective sets for a small and B large. This proves the claim. In particular with only a principal pedestal on top of odd modes the first change contributes nothing positive and even an **exponentially small** upper bound follows. This argument uses only the signed words through absolute exponent two; §11 realizes those ratios on actual lists with common public data.

## 11. Programming the exact reserve charge, not just the hit bit

**Theorem (PROVED relative to the inputs of §§5–6; no GRH).** Fix J and `0<t≤2`. At arbitrarily large common scales P take `L=log P, T=L^64`, d as in §10.1 with this L. There exist J distinct prime rows q in `(T,2T]`, one common squarefree R from §10.1, and fixed digits of p at the q's and modulo `840 R²`, as follows. In each row independently prescribe

    σ∈{+,−},        w∈[−d,d]^d ∩ ℤ^d.

For **every tuple of prescriptions** some prime `P<p<2P`, `p≡1 (840)` with those fixed public digits realizes all of them. The prime may change with the tuple. At all rows:

1. (6), (21) hold, `x mod q` is a primitive root, `x` is squarefree with `R|x`, and `l_i∤p+1`. The Fourier bounds (9) (also after removing any subproduct of R) and the thin-shell and proper-quotient assertions of §4 hold with a common c. No first-window claim.
2. For `M=x/R` or `px/R`, the **only** coincidences

       (a/b) l^v = ε  in G,    a,b|M,    |v_i|≤12d,    ε=±1           (29)

   have `(v,ε)=(j w, σ^j)` for `j=0,±1,±2`, and all these possibilities occur. For `j=1` one may take b=1 and a the product of two private primes of x (each bigger than `2T`).
3. Thus there is a hit at this row iff `σ=−` and `‖w‖∞≤1`, and then the reserve digits are necessarily w or −w. In particular every corner is realizable, even with no hit using fewer reserved letters. A minus prescription with `w=2e₁` is a genuine false positive for an unguarded enlargement. With `σ=+,w=0` **all** the kernels (25) on the common residual M give exactly `Σ_g μ(g)²` as their quadratic form for every probability, since only `v=0,ε=+` occurs. For the larger lists `M_I` we claim (23) on a miss, not this equality.

Consequently the pair tests of §10.2 are not forced to handle purely fictitious ratios. Even with the public data fixed, on **misses** both signs of every illegal word through d, and the positive sign of every legal word, occur on actual residual pairs; every legal target ratio occurs on **hits**. This suffices for both upper-bound proofs for translation-invariant tests fixed by these data which require the stated pair margins on the actual lists. No assertion about a kernel that can inspect p in full before choosing its weights. Compare `notes/z84/BUDGET_MULTI.md` Thm A (first forced windows but not this prescribed charge) and `SYNTHETIC.md` §§5–6 (selected late misses at each given p, not varying p to switch a low row).

**Proof: changes to §§5–6.** The exponents in the following count are useful because the set of guard tests is no longer `T^{o(1)}`. Let C be the product of the odd primes up to `2J+7`. Start the primes of R after them and take `B₀=CR`. Use the §5.1 B supply with `q≡−1 mod C²` instead of `−1 mod 105`, and `P⁻((q−1)/2)>T^.10` (still ratio 3 at level `T^.3`). Exclude also every q dividing a nonzero signed difference implementing

    (4B₀)^a u l^{v−jw} = ±1,
    |a|≤1,    u a signed divisor word on C,    |v_i|≤12d,    |j|≤2,

for any w as above, unless already an equality of rationals. Here `u` has digits 0,±1. The integers after clearing denominators have log size `O_J(d log T)`; the differences `v−jw` have coordinates of size `≤14d`. This costs `≤T^{t/64+o(1)}` primes and guarantees (21). After the bin deletion of §5.1 there remain `≫T/log² T` candidates. Choose J in a **common class modulo R** by pigeonhole. These choices precede all prescriptions.

Use §5.2 with `s=2⌊.285 log q⌋` inverse noise pairs instead of `2⌊.30 log q⌋`. In addition to the markers there, insert a pair of good classes with product `η=σ l^{−w}` and another with product `η⁻¹`, four distinct primes, both products allowed to be 1. Thus `F≡1` remains true. A selection with equal digits within each of the two new pairs contributes `η^j`, `|j|≤2`. All the prescriptions at one row number at most `T^{t/64+o(1)}`. The guard digits v cost another such factor. We may choose the original markers and noise in common across these alternatives and choose the four extra primes separately; the estimates below even union-bound the **single-row** failures over its alternatives, not over the J-fold Cartesian product.

* For (11), test **both** signs with `u l^v` replacing the old u. When the noise has net zero and every marker and new pair has equal digits within that pair, a nonzero old generator digit costs `O(T^{−.10})` as in §5.2. The other choices including the alternatives and v cost `T^{2t/64+o(1)}`; the number of old marker products is bounded. When all old generator digits vanish, the q-deletion makes the test rational. Unique factorization forces `a=0` by the factor 2, `u=1`, `v=jw`, sign `σ^j`. Retain just these forced coincidences.
* Otherwise the random first class in a pair has nonzero exponent of absolute value 1 or 2 and hence costs `O(1/q)` for either sign. Count net noise digits, and the boundedly many individual marker and new-pair digits. The total exponent before this saving is at most

      κ₀=.57 log 5 + 2t/64 < .981.

  Thus we can avoid all those coincidences. Independently of the pair-avoidance argument, the high-order failure exponent in §5.3 is now `1+.004·64+.57 log(.103)<0`; the low-order one is `.008+.57 log(.612)<0`. This is a **single common** event for the noise, not one cost per alternative. The good-class supply permits distinct primes for any simultaneous choice, even fixing the common factors before assigning the four variable primes. For (13) with `a+e≠0` the same bound `T^{κ₀+o(1)}` counts the exclusions for a common primitive `g_i`. With `a+e=0` use the preceding (11) analysis. Impose also `4g_i+q_j≠0` as before. This fixes the public digits modulo every q.
* Apply the CRT and sieve of §6 **separately** for each tuple. Include in W also all prime divisors of the nonzero `q_i−q_j`; their product costs `T^{O_J(1)}`. At each `r|C` choose `p≡1+r mod r²`. At each `r|R` choose `p≡−q_i mod r` (common), avoiding all J lifts `−q_i mod r²`, possible since `r>J`. These digits and `p≡1 mod 8` are fixed across all choices; at the reserved primes `p≢−1` by roughness. At remaining small or difference primes outside the planted factors and the q's, choose units avoiding `−q_i` (these primes exceed `2J+7`). The F-primes exceed `2T`. Hence all the `L_i` are units on W (choose all digits at F-primes as in §6), `rad(W)|W/C_i` as before, and the J sieve roots are distinct outside W. The small-prime log cost apart from the neutral and bin primes is `o(log P)`, so the same choices of small parameters work. Unequal L-prime digits lose at most `O_J(M₀ T^{κ₀−1+o(1)})` per row by the last-prime and harmonic bounds of §6. All errors are uniform; the clean-scale input bounds the **sum** of errors over conductors before specifying the progression. We need a prime for each tuple, not one prime for all incompatible tuples.

This leaves exactly the stated possibilities in (29). They are attained using the new two-prime products, their inverses or their ratio, which are paid even for `|j|=2`. The bin proof and shell proof of §§5.3–5.4 work with n increased by two, `τ(B₀)=T^{o(1)}`, and the same central choices using only noise and old markers. This proves all parts. ∎

## 12. The price of a **diffuse** hull test on actual windows

**Theorem (PROVED relative to the §11 inputs).** At the public data of §11 (scale, rows, R, digits modulo `840 R²` and each q), for each row and I fix a probability on at most r characters. Suppose (23) is necessary for misses, for **all** nonnegative inputs on the corresponding actual divisor lists at these public data. It suffices to assume this on primes missing at the J rows, not on all hypothetical label sets. Use either `N=x` or `px`. Then its principal weight satisfies

    w₁ ≥ 1/(2r) − O_J(3^d/q).                                        (30)

There is another prime with the **same public data** at which, in every row, even `A(x/R)=G` and the uniform divisor law on each `M_I` has pushed energy `≤2/(q−1)`. It still has (9) and the thin-shell property. Consequently for `r=o(q/3^d)` at these hits:

* no (24) with `max_a t_a²=o(1/r)` can see a deficit, even if one indexes the **distinct residues** instead of the divisors;
* the uniform divisor law cannot violate (23) even with the strengthened pushed-energy right side.

Indeed the principal coordinate alone certifies these inequalities. In particular **every partition** can fail the constant allocation test even though every one passes the adaptive deficit criterion in §9. What is required to obstruct a fixed allocation here is exact unscaled soundness (23); this is not a no-go for the slack in (3), a kernel depending on the private factors, or detection on a different row.

**Proof of (30).** For a universal ratio test (22) the Fourier proof below applies immediately, but the same bound holds on the actual misses alone. In this argument a miss means no hit at the selected row even for `N=px`, not failure of ES at p. Keep the public data. Apart from `O_J(3^d)` exceptions, **any** `z∈G` can be a residual divisor on a true miss. In §11 put `η=z` and allow all the private bin classes to be chosen anew. Ask only to exclude −1, with **legal** v. In the analogue of (13) with old marker digits zero, noise net zero, equal digits within the pairs and new digit `j≠0`, exclude z solving

    u l^v 4^a B₀^(−e) g_i^(a+e) z^j = −1,    |j|=1 or 2.

There are at most two roots per equation and `O_J(3^d)` equations. At `j=0` the public digits already avoid the relation by the choice in §11 (including its rational check). With a nonzero old generator digit the conditional cost is `O(T^{−.10})` as before; otherwise a free random class suffices for the remaining exclusions. The same argument for unequal large-prime digits works unchanged. The fixed primitive residue `g_i` need not be reselected: with it already fixed, the old marker and random-class exclusions are now run directly in (13) for **all** a,e. No union bound over z is needed because p may change. The two bin primes realizing z are in every `M_I`. For the other rows use the true-miss option of §11. This proves the assertion, including (9).

Apply (23) to the pair 1 and that divisor. Thus `K(z)≥0` except on `O_J(3^d)` labels. Symmetrize the probability by conjugation so that K is its transform and the support size is at most `2r`. Its largest atom is at most `Σ_g |K(g)|/|G| ≤ w₁+O_J(3^d/q)` since `|K|≤1` and the signed mean is `w₁`. This proves (30).

**Full hit with the same data.** In choosing q's initially we may strengthen the §5.1 bin deletion to an inner-sum bound `(log T)^(−4)`, at cost `O(V log⁴ T)` negligible here. Then the proportion of nongood classes is `O((log T)^(−4))`. Write `m=(q−1)/2`, `n₀=⌈log m/log 2⌉`. There is a primitive root g with `g^{±2^i}` good for `0≤i≤n₀+1`. Indeed `m` is odd with all prime factors above `T^.10`; there are `φ(m)∼m` primitive roots of G, and for `i≥1` the map from those to generators of the order-m subgroup is a bijection. Use a union bound. This g is independent of the prescribed product residue `g_i`.

Keep the common quiet noise of §11; instead of all markers and the two new pairs use inverse pairs in these `n₀+2` classes and their inverses, one prime per occurrence. Each list F still has product 1 modulo its q. We need no exclusions on the unknown large-prime digits now. With `O_J(log T)` bin primes per row the CRT/sieve proof of §6 still works (choose ε sufficiently small from the start). Choosing independently the prime of class `g^{2^i}` in each of the first `n₀+1` such pairs with probability 1/2 gives a consecutive uniform binary interval of exponents of length `2^{n₀+1}≥q−1`. This gives every class; each mass is at most `2/(q−1)` and convolution with the other divisor choices preserves this bound.

The quiet factors giving (9) are unchanged. For the common shell of §5.4 only its central-subset argument needs an adjustment. Take half the even number of noise pairs in full. At `1≤i≤n₀` take one prime of each new pair; the sums `Σ ±2^i` give every even exponent modulo `2m`, being a progression of step 4 and length `2^{n₀}≥m`. At `i=0,n₀+1` take one prime each to add a fixed odd exponent, or omit one pair and take the other entire to add zero. These central subsets attain every class. The bin length, population and coefficient bounds still apply since the new bin count is `O(log q)`. This finishes the proof. ∎

## 13. Returning to positive interpolation: even the whole short nonprincipal list can vanish

### 13.1 Theorem (PROVED relative to §11, Linnik and Siegel–Walfisz)

Use the same public data and scales as §11. **After** these are fixed, at each row specify any list of up to

    c_J q/(3^d log q) = q^{1−o(1)}                                  (31)

nonprincipal characters, for sufficiently small `c_J>0`. There is a prime at those data missing even on `px` at **all J rows** with the following property at each. A probability on the actual divisors of `x/R` annihilates all listed characters simultaneously. Thus it works for every partition. Moreover, in (8) one may demand:

* at zero frequency, annihilation on the list through any **fixed** jet depth;
* at every nonzero frequency in a prescribed symmetric set Γ, annihilation on **all characters**, including the principal, through specified depths `j_γ=j_{−γ}`.

For fixed `A>0, 0<α<1` allow `0<|γ|≤L^A` with

    Σ_{γ>0} (1+j_γ)(L^α + 1/γ) = o(L).                               (32)

Here L is `log P`. No lower bound on differences of distinct nonzero frequencies is required. At zero on the listed types, and at nonzero frequencies on those types and the principal, even **arbitrary Hermitian jet data** can be interpolated by nonnegative weights without a total mass bound (then leave unlisted types at nonzero frequencies unconstrained). Take conjugate closure of the list, adjusting the absolute constant. No interpolation of the principal value at zero is asserted. The prime can depend on the lists and frequencies; these misses need not have (9). In particular this works on the nonprincipal part of **all of (26)**, by (27), for large d. Dropping the principal from the positive test would not be harmless.

### 13.2 Arithmetic supply of whole progressions on true misses

A power of two `2≤K≤c′_J q/3^d` may be chosen at each row. For at least 9/10 of the primitive roots z there, the labels

    1,z,…,z^{K−1}                                                    (33)

can be realized on `x/R`, on a miss of `px`, with representatives of log size `O_J(log² T)`. This is a separate set of good roots at each row and all combinations work at some prime. We can include additionally `o(L)` **total logarithmic size** in prescribed distinct neutral primes `>2T` at each row, all planted primes distinct across rows outside `B₀`. These are paid with exponent one.

Indeed, in place of the bin, marker and noise primes use inverse pairs of classes `z^{±2^i}`, `0≤i<log K/log 2`. Supply distinct primes `>2T` of size `T^{O(1)}` by Linnik as for the neutrals of §5.2. The product is neutral and the signed support lies among `z^n`, `|n|≤2(K−1)`. To exclude −1 in (13) with common exponents, replace the switch `z^j` of §12 by `z^n`. At `n=0` we again have the public exclusion. At the other n, for each fixed right side, the number of roots summed over n is

    ≤ 2 Σ_{1≤n≤2K} gcd(n,q−1) ≤ 4K τ(q−1) = O(K),

since `(q−1)/2` has boundedly many prime factors with multiplicity by the stronger roughness in §11. The number of right sides is `O_J(3^d)` (only legal v). As `φ(q−1)≍q`, taking `c′_J` small leaves the claimed fraction. The §6 CRT/sieve still applies with the same public digits. For unequal large-prime exponents we need the constant, not just an exponent in T: the loss per row is `O_J(M₀ 3^d K/q)` since there are `O_J(3^d K)` net trials, the number of large primes is bounded, and the restricted-prime harmonic cost there is `O_J(1/q)`. The neutral primes create no extra trials. Choose `c′_J` small against the lower-sieve constant, with the sieve parameters fixed first. This proves (33); no uniform lower bound for primes in an individual growing-modulus progression beyond the clean-scale input is being invoked.

**A consequence for slack.** In §12 replace (23) by the same inequality with its right side multiplied by any fixed `0<β≤1`, required on all actual misses at the public data (not just misses satisfying (9)). Then still `w₁ ≫_β 1/r` if `r=o(q/3^d)`, so the diffuse-test obstruction survives. For random primitive z and any nonprincipal χ write `t_χ∈(0,1/2]` for the distance to an integer of `arg χ(z)/(2π)`. We have `Pr(t_χ≤u)≪u`: `χ(z)` is uniform among primitive roots of its order n, with `φ(n)≍n` by roughness. Discard `t_χ<c/r` for any of the r modes with χ nonprincipal, for a small absolute c. The cost is below 1/10. On the remaining set the contribution of each nonprincipal mode to the mean squared amplitude of the uniform law in (33), averaged over z with the deletion indicator, is `O(r/K²)` by summing `O(1/(K t_χ)²)` on dyadic intervals from `c/r`. Hence for some arithmetically good z the weighted total energy is `≤w₁+O(r/K²)`. The law on those K distinct divisors requires at least `β/K`. Take K the first power of two above a sufficiently large absolute constant times `r/β`. This proves the claim. It applies to normalized kernels satisfying that inequality, not to an arbitrary choice of a smaller threshold depending on the residual factors.

### 13.3 Positive interpolation on the progression

Let r count the listed types after conjugate closure. Choose K maximal in §13.2. From the same distribution of `t_χ` and `t_χ≥1/(q−1)`, its reciprocal has expectation `O(log q)`. Choose an arithmetically good z with `Σ_χ 1/t_χ ≪ r log q` on the listed characters. For each, take `n=⌈1/(4t_χ)⌉` so `Re χ(z^n)≤0`. On indices `0,n,2n` use weights proportional to `1,−2 Re χ(z^n),1`: their transform vanishes at χ. Convolve all these probabilities, then convolve with the uniform law from 0 to `2r+1`. For (31) with a small enough constant all indices are `<K`. We have a null law **positive at the first `2r+2` indices**. The representatives a in (33) use just the positive binary powers.

Write `j₀` for the zero jet depth. First make the moments of `log a` through `j₀` common by adding neutral factors. Take `j₀` distinct neutral primes with logs `L^α+O(1)`; allow products of their first b members, `0≤b≤j₀`. For each a the new log nodes divided by `L^α` are `b+o(1)` uniformly. Solve the ordinary Vandermonde system for the first `j₀+1` moments of the uniform law on `0,…,j₀`. The weights are strictly positive by continuity, including at the empty product. The required zero-frequency nulls now hold, by conditioning on the index.

For each positive γ buy `1+j_γ` independent three-point laws. One such law uses 1 and two distinct neutral primes with γ times their logarithms close modulo `2π` to `2π/3` and `4π/3`, respectively. The three phases surround zero, so strictly positive weights annihilate that frequency and its negative on **every** character. Choose logs in `[U,12U]`, `U=L^α+1/γ`. Each prescribed small arc allows a log interval of length `≫_A L^{−A}` there. Siegel–Walfisz for primes `1 mod q` supplies more than enough primes even on these intervals by subtraction, since `q=L^{O(1)}` and the log scale is at least `L^α`. The cost is allowed by (32). Multiply the previous variable by these independent factors: transforms multiply, so the orders of vanishing are sufficient, and zero-frequency nulls persist. This is a finite positive annihilator on actual divisors, not a signed Egyptian solution.

For arbitrary data, multiply also by independent binary choices 1 or a fresh neutral prime, with positive probabilities. Take `D−1` such primes, where `D=Σ_{γ∈Γ∪{0}} (1+j_γ)` (count zero once). Use logs `L^α+O(1)` avoiding exact phase coincidences among these frequencies; each difference excludes at most one prime. These too fit (32) plus the fixed-depth overhead. On the subset log sums of their logs, the D complex functions `s^j exp(iγs)` have full column rank, also after any common translation. Indeed in a vanishing relation fix a frequency γ. For each other frequency v apply `1+j_v` operations `f(s)↦f(s+h)−exp(ivh) f(s)`, using a different one of the logs h at each operation. Each operation leaves a relation on the remaining subset sums. It lowers the polynomial degree at v and preserves any nonzero leading term at γ. At least `j_γ` logs remain, giving at least `1+j_γ` distinct nodes, impossible for a nonzero polynomial of that degree.

On these nodes with all other optional neutral choices empty and at each of the first `2r+2` indices the law is strictly positive. First interpolate arbitrary signed jets in the time coordinate per index, using the rank just proved. The indices evaluate characters as powers of distinct `χ(z)` (include the principal); their Vandermonde gives the desired data across characters for each jet. Symmetrize by conjugation for real signed weights, assigning zero to any extra tested coordinates as needed. Finally scale up the positive null law to dominate all negative weights. This proves §13.1. ∎

## 14. A way around the pedestal for effective support B, and its limit

This is the positive part of the second pass I would try to use. It *does* pay on the programmed hits in §11 with the **uniform** divisor law and no prior choice of the private pair, using just `q^{.560+o(1)}` nonprincipal modes. The price is a floor on the energy at which it has relative precision. The need for a floor or more modes is already sharp in its **power of q**, on actual arithmetic misses with the same public data. All probabilities in this section are on residual divisors; E is their **pushed** energy.

### 14.1 Uniform overlap sketch (PROVED)

Write `n=|G|`, fix `1≤B≤n` and `0<η≤1`. A single list of

    O(B η^(−2) log⁴(2n))                                            (34)

nonprincipal characters, chosen without M or even R, suffices for the following simultaneous estimates for **every** probability and every `g∈G`. We may use all n−1 if cheaper. Put

    J_g=Σ_z μ(z) μ(gz),     Q_g=E−J_g=½‖μ−gμ‖₂²,
    Q̂_g=Σ_χ w_χ (1−Re χ(g)) |U(χ)|²,     Ê=1/n + Σ_χ w_χ |U(χ)|².

Here `gμ` means translation and the same weights `w_χ≥0` (sum `1−1/n`) work throughout. With `H=max(E,1/B)`, `Ĥ=max(Ê,1/B)`, we can secure

    |Q̂_g−Q_g|, |Ê−E| ≤ (η/16) H.                                   (35)

The `1/n` is a known scalar for total mass one, **not** a principal term in the positive quadratic test `Q̂_g`. For any partition and any `g∈C_I`,

    Q̂_g < Ê − (η/2) Ĥ      ⇒     actual hit.                          (36)

This succeeds whenever `J_g≥η H` at any such g. Both statements follow from (35) and `|Ĥ−H|≤ηH/16`; evaluating all shifts does not cost additional modes. Alternatively, to detect `Σ_{g∈C_I} J_g≥η H` run (34) with `η/3^d` and average all `Q̂_g` over the legal targets, using the corresponding threshold in (36). The averaged multiplier on `w_χ` includes the sign of the **target**:

    1 − χ(−1) ∏_{i∈I} [(1+2 Re χ(l_i))/3].

Use (21) here to count shifts once. This variant needs at most a factor `9^d` more modes. It is not a reduction in computation over direct divisor testing in every regime. It provides a joint lower-tail target using only weighted positive quadratic energies, and (35) makes its precision explicit even on lists with huge multiplicities.

**Proof of (35).** Here are details of the standard empirical covering argument for Fourier restricted isometry, to specify the uniformity and avoid a loss of another factor B. Take r independent uniform nonprincipal draws and weights `(1−1/n)/r` per draw. On the real set `V={x:‖x‖₂≤1, ‖x‖₁≤√B}` let Z be the supremum of the absolute error between the sampled weighted mean of `|x̂(χ)|²` and its expectation `‖x‖₂²−|Σ x|²/n`. Write `x̂(χ)=Σ_g x_g χ(g)`, `D(x)=max_χ |x̂(χ)|` over all characters. For `0<u≤√B` a D-net in V at radius u has log cardinality

    ≪ B u^(−2) log²(2n).

Indeed x is the expectation of a variable on 0 and the signed coordinate vectors scaled by `√B`. Average `O(B u^(−2) log(2n))` copies and apply Hoeffding to real and imaginary parts on n frequencies, obtaining a choice within `u/2`. Count the possible averages and recenter nonempty balls in V.

By symmetrization `𝔼 Z` is bounded by twice the expected supremum of the absolute signed sampled mean, with independent fair signs (insert an independent copy of the draws, randomly swap each pair, then use the triangle inequality). Conditional on the draws this process has subgaussian increments of scale `≤2√(1+Z) D(x−y)/√r`: square the changes of the squared moduli, use `D(x−y)` on one factor and the sampled second moments on the other. Start at zero and use successive nets at radii `u_j=2^(−j)√B` down to `u_j≤n^(−2)`. For adjacent approximations of the same point the D-distance is `≤3u_j`. Bounding the expected maximum increment by its scale times `O(√log(2·number of pairs))` thus costs `O(√(1+Z) √(B/r) log(2n))` per scale. The terminal error is at most `2√(1+Z) n^(−2)` by Cauchy. Summing and taking expectations gives

    𝔼 Z ≪ √(1+𝔼 Z) (√(B/r) log²(2n) + n^(−2)).

Hence some sample of size (34) gives `Z≤η/32`, using the full spectrum if the required size reaches n. Both `μ/√H` and `(μ−gμ)/(2√H)` lie in V. Their two estimates give (35), since the latter vector has sum zero. ∎

### 14.2 Sharp scale and checks against the actual switches

**Lower bound (PROVED relative to §13).** Even if we only ask one nonnegative quadratic character test of total weight ≤1 with **no** principal term to pay `≥β E` on all actual misses for `E≥1/B`, with fixed `β>0`, at the public data of §11 it needs

    r ≫_{β,J} min(B,q/3^d).

Otherwise take K just above a large constant times `r/β` as in §13.2, with `K≤B` and within (33); the arithmetic progression has `E=1/K` and forces a nonzero principal mass, a contradiction. This is a lower bound for that requirement, not for arbitrary tests of the characters. For example `Q̂_g/2` meets the mass constraint and pays a fixed fraction under (35) on a miss. Thus for `B=q^b`, `0<b<1`, and fixed precision the exponent b in (34) is sharp up to `q^{o(1)}`. A simultaneous nonprincipal null law from §13 can be far below the floor where (36) is sensitive.

**Uniform input at the switches (PROVED relative to §11).** At a programmed hit choose full I and uniform divisors of `x/R`. The two switch primes have product of residue `g∈C_I`. For the law ν without them, μ is the average of four translates of ν, two of which differ by g. Thus `J_g ≥ ‖ν‖₂²/16 ≥ E/16` without any collision hypothesis. Also

    E ≫_J (3/8)^s = q^{−.57 log(8/3)+o(1)},      .57 log(8/3)<.560.

Indeed on a noise pair the net digit probabilities are `1/4,1/2,1/4` and identification of labels can only increase the sum of squares over the independent digit tuples. The neutrals do nothing; the remaining factors have bounded count in terms of J and the fixed sieve parameters. Take `B=q^.560`, `η=1/16` and use the single averaged version. Even with `9^d` this is `q^{.560+o(1)}` modes. It distinguishes **all** the programmed hits from the misses, including every corner and the enlarged-only alternatives. It is not claimed to detect the nearly flat full hit of §12 with this input; (30) and §13 explain the change of regime.

### 14.3 Second-pass controls and open step

**Normalization check (EVIDENCE, same replay as §8, one local engine).** At `q=4283`, `R=3·7`, `x=21s` use the following primes (not asymptotic examples of §11):

|p|s|residue test|`K^0` of (25) on s, full I|averaged `Q_g` of §14.1 on uniform `{1,s}`|
|---|---|---|---|---|
|1777441|21211|`3·7s=−1`; Type II|`−4/147`|`4/9`|
|44241961|526741|`3²·7s=−1`; even px misses|`41/1029`|`1/2`|

Both are forced, `p≡1 (840)`. The unguarded odd high power rewards both, including the illegal one. The script checks (21) by differences, the guard for all ratios on all four partitions with exact fractions, and the two rows by integer divisors. It separately evaluates (25) on these ratios and the identity and the averaged overlap by floating character sums, with (26) retaining 3068 of 4282 modes before the geometric cut. The F1–F4 table of §8 and its limits are unchanged: no use of p's separate factors for an odd square, no general numerator-8 implication (these same q give no integral 8-window), no transfer of the prime supply to composites and no restriction to (★) or G-star. The §7 laws were rechecked as an author pass, not reviewed: in (16) the long passive line pays the prime saving, the pinned variable in (19) costs `φ((f,m))` **only with the compatibility indicator**, and §7.4 needs `J→∞` in the small-reserve same-index term even though the number of prescribed rows J in §11 is fixed. No change of the P,Q statements.

**Open step (Assessment).** A specific remaining statistic at a prescribed p is (36) averaged over the full reserve as in §14.1, with **uniform** residual divisor law, for example `t=1` in §10.1, `B=q^.560`, `η=1/16` before the `3^d` loss. Each input `|U(χ)|²` is then a product of local geometric-sum squares on the actual remaining prime powers. Try first to force the deficit on a row or on a subbox chosen by factor size, allowing losses in the constants or in the exponents of B and η subject to `B η^(−2) 9^d log⁴ q=o(q)`. This does not require the discovery of a negative pair in advance or a prior upper bound on the number of unhelpful equalities. Its falsifiers differ from the original hull's: it handles §11 but must allow for §13's diffuse null laws; (28) restricts paying only from factors shared across many rows. No argument here controls even the sign of that deficit at any row for arbitrary p. A uniform all-p assertion at these particular parameters would be much stronger than the row theorems; no such conjecture is assumed. **ES remains open.**
