# REVIEW_WIDE_OPUSK — hostile cross-lab review of z131 WIDE §§10–12 at `a772426e7`

Reviewer: Opus (Claude), side agent z131-rwidek. The author is Astra (GPT). Object: `git show a772426e7:notes/z131/WIDE.md`, diff `643c46606..a772426e7` (the only changed file is the note: §0 plus new §§10–12, 125 lines; no scripts or data in the diff). Inputs were read at their pinned commits: DENSE §4 `265005188`, COUNT §§2–4 `1aff9c7d1`, FLIP §3.1 `5adf09fca`, COVER §§1–3 `34d59edc1`, COSINE §§3–4 `51ae2e9cb`, DUAL §§1–3 `08b2b42d6`, THIRD §3 `d98bdb82f`, CORREL §§1,5 `48288297a` and CHARGE §3 `a0563abc2`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern labels, pins and wording. I found no substantive gap in the exponent and bookkeeping chain §10.1 → §11 → §12, in the inverse-multiplicity step (11), or in the four direct locks, *given* their inputs. The result rests on an unreviewed analytic stack: WIDE §§2,7,8, which adapts Hughes with growing K, and the sibling notes, all of which say `Review: none` at their pins. It is not three strict drops, it does not lower a minimum over levels, and it implies nothing about ES. No CLAIMED proof. **Triage: NULL** (WAVES line only), STATUS delta none.

## 1. What is claimed (§0, §10)

The note claims that at every sufficiently large hard prime there is **one** chain of four distinct direct levels, each at its unrestricted minimum: (credit, debt) `(1,H)→(H,b)→(bs,c)→(cj,d)`, with `H≍XL^.39`, `b≍X`, `c≍XL^.218`, `d≍XL^.385`, and therefore `H/d>4L^.005`. All the counting is used only to show that such a chain exists: actual c must escape exceptional sets that are measured over all c. The chain's minimum debt is b, at the second level. The last two debts rise above b by `L^.218` and `L^.385`. The "net fall" is measured from a deliberately prepared large H. DENSE §4 already gives a single drop of `L^.39` from such an H, so the content is that two exact rises cost less than the prepared first fall. The scope paragraph of §10 says this correctly. §0 should say it too (fix F6).

## 2. Line-by-line checks of the main deductions

### §10.1 (the supply of distinct b)
* DENSE §4 at `B=1`, `Z=L^.390`. The condition `BZ≤L^{C log2−ε}` needs `ℓτ∑l_iα_i=.3903256>.390` ✓. `E=A=η+τ∑l_iD(α_i)=.1308896<.130890` ✓. DENSE §4 states that the restriction `a_i∈[.5,1]` exists only to match FLIP. I read FLIP §3.1: the matrix count `binom(m_i,⌊αhw⌋)≤L^{e_i}`, `∑e_i≤Cℓ`, the row projection and the pivot saving never use `α≥.5`. So the extension to `α=.36,.468` is credible, but it is **asserted, not proved, in a pinned source** (fix F2).
* The prefix reduction `Δ≤(1−q_k)I−τ∑_{i<k}l_ic_{ki}` is valid. Each summand satisfies `H−1=D(t)−D(α)−D(t−α)≤(1−q_k)D(t)−c_{ki}`. Blocks with `t′<α` contribute `−1`, which is smaller. `D≥0` lets the prefix be enlarged to I, and `c_{kk}=0` handles the partial band. Interpolation `min(m,L^{−I})≤m^{q_k}L^{−(1−q_k)I}` ✓.
* Table replay (mpmath, 40 digits): all 21 tangent points agree to 6 decimals. `|f′|≤4.8·10⁻⁷` at the listed points, with sign brackets at ±.0001 ✓. Every listed lower bound holds. **But** the claim "values exceed the listed bounds by `>10⁻⁸`" is false at (k,i)=(6,4): the margin is `6.20·10⁻⁹`. The conclusion is unaffected because the convex tangent loss is `≤4.8·10⁻¹¹` (fix F5). The row margins `.144q_k+τ∑l_ic_{ki}−A−.000014` are .000897, .000719, .000463, .000225, .0000718 and .0000015, all positive. Row 6 is tight but fixed.

### §11 (all-split application, against §§7–8)
* Hypotheses of §8(i): `σ=.6632<1`, `ρ=.643∈[.5,1]`, `η=10⁻⁷≤.001`, fine widths fixed. The K bands of §1 lie at scale ≈.05 inside 𝓜 and occupy `o(1)` scale width, so `⌊ρh′w⌋−#bands≥0` for large w ✓. `a=η+τ(D(ρ)+ρℓ)=.5187381<.518739` ✓. Hence the exceptional proportion is `L^{−.14446}` against the supply `L^{−.144}`. The margin is `L^{.00046}`, which is the source of `XL^.00043`. The note should make this explicit.
* I re-derived §8's inner steps that matter here:
  * `m₀=L^{−a+o(1)}`: no-hit factor `L^{−1}`, split mass `h/2`, Stirling.
  * The Chebyshev exponent `−σ+a`, from (9) with `z=J′`.
  * The `I_s` lower bound. This is the only place where `σ<1` is used: the period `e^{J′}=p^{o(1)}`.
  * The `τ^j` moment, which needs `(8XJ′)^{1−2^{−j}}<X` (true for polylog J′).
  * The (8) decomposition: the distinguished prime k is `>Z₀`, and m contains a Q-prime because the W weight counts pairs of distinct Q-primes. This meets §7's length hypothesis.
  * `W₁>0` ⇒ every prime of n splits ⇒ `χ(n)=−1`, since `p≡1 mod 8` and `n≡3 mod 4` ✓.
  * All-split is in fact *necessary* for a G=1 root, because `n|c²+4p` forces it.
* COVER §2 with `g=1`: the orientation count is `.64299<τρ`, `γ=.44545<.64299ℓ=.445687`, and `nL^{−.44545}≤8XL^{.21775}<Y`. COVER needs `s≤L^K` with `K=2` ✓. Lifting periodically when `Y>n` is legitimate. Square discard: `S·(XL^{−20}+X^{1/2+o(1)})` ✓.
* **Inverse multiplicity (11).** I checked each step.
  * (i) Only `L^{o(1)}` choices of s per n: `binom(r+⌊w/ℓ⌋,r)=exp(O(r log log w))`. The exceptional n cost `XS(O(log w))^r/r!=XL^{−ω(1)}`, and the moduli are `L^r=X^{o(1)}` ✓.
  * (ii) A c with ≥100r prime factors above `Z₀`: the smallest r of them have product `≤F(c)^{1/100}<X^.3`. The cost is `(O(log w))^r/r!`, and charging `Sτ(F(c))` preimages by Cauchy plus COSINE (7) is negligible ✓.
  * (iii) Under the §8 tests, n has no prime `<L²⁰` and none in `(exp(L^τ),Z₀]`. So n = (profiled 𝓜-part) × (squarefree part from at most 100r primes of F(c) above `Z₀`), which gives `2^{O(r)}=L^{o(1)}` choices. The 𝓜-part lies in `O(w)` dyads and has exactly the ρ-profile of W(c) ✓.

  (11) holds.
* Pigeonhole and (12)–(13): the normalized W-mass is `≥L^{.00043−.218−o(1)}=L^{−.21757−o(1)}>L^{−.2176}` (margin `3·10⁻⁵`), and the unweighted mass is `≥L^{−.2177−Δ}`. The joint (v,t′) mass bound is COUNT §2 (4) with `D_τ(v)≥D(v)−η`. FLIP's tolerance `10⁻⁶` needs widths `≤5·10⁻⁷`, and the note's are `≤10⁻⁷` ✓. `min_{t≥ρ}[D(ρ)+D(t−ρ)−D(t)/3.1]=.00011192` at `1.8658729`, `>.00011` ✓. Blocks with `t′<ρ` contribute −1, so `Δ≤(2.1/3.1)I`. Then `D(v)≤μ−.0003+η+o(1)` and `0≤μ≤.218` ✓.

### §12 (third transfer)
* (14): when `μ≥D(.5)`, the minimum of `vℓ+D(v)` is .5. Otherwise it is `v₋=r₀`, since g is increasing beyond .5 ✓. `1.1(1−2^{−1/1.1})=.514227>.514` ✓. At `μ=.218`: `r₀=.406840` and the value is `−.5125256<−.5125` (margin `2.6·10⁻⁵`) ✓. Rounding loss `≤.0003·|log(r/2)|<.00048` ✓, and `.0002ℓ=.000139>.00013` ✓.
* Grid sweep of `μ∈[0,.218]` (step `10⁻⁴`, worst case `Δ=(2.1/3.1)I`): (14) and both lines of (15) hold at every point. This corroborates the hand proof but is not a proof.
* CORREL comparison: its exceptional set needs `.2177+Δ+D(r)−rℓ<.166`, and (15) gives `<.1642` ✓. The rank comparison needs `D(v)+I+(v−r)ℓ>.2177+Δ+3η+.00001`, and (15) gives `≥.218+Δ+.00013` ✓.
* The inequalities force `v≥r`. This is consistent, since otherwise rank failure would be deterministic.
* CORREL `A=B=1`: `J′=L^{.166+rℓ}≤L^{.86}≤L`, `P₀` starts at `L¹⁹` below 𝓜, `μ≥L^{−1}` since `D(.406)≈.228`, and `r≤.9998≤1` ✓. `D_τ(r)≤D(r)`, because `tD(r/t)` is increasing in t.
* (16) matches COSINE §3 (6) and DUAL §3 (5) term by term:
  * the c-list uses only the positive half (`L^{−vℓ}`), via GRH for the nonprincipal `(·/f)`;
  * N's 𝓜-profile contributes `L^{−D(r)}`;
  * the `2^{⌊rw⌋}` convolution comes from f's 𝓜-part;
  * the outside-𝓜 harmonic sum `∏_{q<L²⁰}·∏_{exp(L^τ)<q≤√N}` contributes `L^{η+o(1)}`;
  * the three disjoint hit lists have union mass `3τw`, using the deletion of common F/N primes via `1+64pj²`.

  The `3η` accounting is right. N's rows outside 𝓜 (small primes, or primes above `exp(L^τ)`) are covered by the f-sum.
* COVER at `c`: `γ=rℓ−.0002`, `NL^{−γ}≤8YL^{.1662}=8XL^{.3842}<Z`, and g is supported on the 𝓜-primes of c ✓. `I≤.218·3.1=.6758`, `Δ≤.4578` ✓. The removals cost `L^{−17}` or `L^{−30}`, far below `L^{−.68}` ✓.

### Direct locks (CHARGE §3 (2))
At all four levels `R=Gu²≤p^{.2+o(1)}`, `W≤p^{.05+o(1)}`, `x/k≤p^{.05+o(1)}` and `k≥p^{.95−o(1)}`. The left sides are `≤p^{.7+o(1)}` ✓.
* Level 0: `D=(H,x₀)=1` needs `(H,(t+1)/4)=1`, which DENSE provides.
* Level 2: `x=bsV`, `nV=p+bsc²`, `(V,c)=1`.
* Level 3: `x=cjV′`, `NV′=p+(cj/g)d²`, `g|x`, `(u,x/g)=cj/g`, credit cj, debt d.

`k≡3 mod 4` holds at each level. The four debt intervals are pairwise disjoint (`2X<XL^.218`, `2XL^.218<XL^.385`, `2XL^.385<8XL^.39`), so the four levels are distinct ✓.

**Toy replay** (pure Python, 40 primes in `[10⁵,3·10⁵]` in the six classes mod 840, seeded random b, s, c, j, brute-force g and d):
* 372 level-2 lock identities and 127 level-3 lock identities, including the credit/gcd identities, integrality and `k≡3 mod 4`;
* 556 cases of reciprocity `(q/N)=1` for odd q dividing c;
* 372 cases of the parity identity `(−p/N)=−(N/p)`;
* 74 cases of the common-prime identity `l|1+64pj²`.

All passed. Minimality itself cannot be tested at toy p, because CHARGE (2) is asymptotic.

## 3. Stress points considered, none fatal
1. *Selection of r after seeing the actual set of c.* Harmless: r takes finitely many values (a grid of .0001), and each exceptional set is bounded over all c.
2. *Sparse actual c inside exceptional sets.* This is handled by measuring unweighted mass per profile, with Δ retained. The note says correctly that a global worst-case Δ would lose the margin.
3. *Column deficit from the non-𝓜 primes of N.* Covered by the `L^η` harmonic factor in (16).
4. *Using CORREL/COUNT/FLIP/COVER at Y instead of `X=p^.05`.* These are routine CRT-scale changes, since `Y=p^{.05+o(1)}`. The analytic part is CORREL §2, a fixed-K Hughes adaptation, at `x≍Ysu`. This is asserted rather than proved (see F3).
5. *Tight margins.* `L^{.00046}` (b supply), `3·10⁻⁵` (W-mass), `1.5·10⁻⁶` (row 6) and `2.6·10⁻⁵` (endpoint of (14)). All are fixed and positive, and all are sensitive to typos in the constants. I replayed every constant in §§10–12.

## 4. Required fixes
* **F1 (§0, label of §§10–12).** Pin the inputs that §§10–12 actually use: DENSE **§4** and COUNT **§4** (not only §§1–3); FLIP §3.1's uniform variant; CORREL §1 (profile version) and §5 (4b) at `A=B=1` (not just §§2–4); COSINE **§3 (6)** besides §4 (7); DUAL §§1,3; THIRD §3; COVER §§1–3; CHARGE §3. "Inputs of §§4–6" does not cover them.
* **F2 (§0 and §10.1).** State as a new, unreviewed claim that FLIP §3.1's F-only variant and DENSE §4 are extended to `α=.36,.468<.5`. Add the one-line reason: no step uses `α≥.5`.
* **F3 (§0).** Record the review state of the stack. §§2,7,8, the growing-K and ξ-variant Hughes adaptation (including measure bound (7)), have no review. CORREL `48288297a`, COSINE `51ae2e9cb`, DUAL `08b2b42d6`, THIRD `d98bdb82f` and FLIP `5adf09fca` each say `Review: none` at their pins. Several of these files are absent from the lane tree, so the links break until integration. Say so, as COUNT does.
* **F4 (§0, Triage line).** It still reads "NULL (partial sign input)". Update it to cover §§10–12: NULL, scoped existence of one chain, WAVES only.
* **F5 (§10.1).** Change "exceed the listed bounds by `>10⁻⁸`" to `>5·10⁻⁹`, or lower `c_{64}` to `.053078`.
* **F6 (§0 result).** Add that the chain's minimum is b, at the second level; that the final d exceeds b by ≍`L^.385`; and that the fall is measured from a prepared H (DENSE §4 alone gives `L^.39`).
* **F7 (§12, optional).** Write out the scale change of CORREL §1 from X to Y once, pointing to the `x` range of WIDE §2, rather than "unchanged".

## 5. Coverage and what was not checked
**Checked by hand:**
* all of §§10–12;
* the parts of §8 that §11 relies on (§§8.1–8.4 at the level of the bookkeeping);
* the hypotheses of §7 as §8.2 uses them;
* the interfaces with COVER §§2–3, CHARGE §3, DENSE §4, COUNT §§2–4, FLIP §3.1 (reading the proof for α-dependence), COSINE §§3–4, DUAL §§1–3, THIRD §3 and CORREL §§1,5.

**Replayed numerically:** every constant in §§10–12, plus the toy identities above.

**Not checked:**
* the Hughes-based analytic proofs of WIDE §§2,7 (minor/major arcs, the growing-K uniformity, the measure bound (7), the ξ reduction);
* the model-transfer details of §8.3 beyond structure;
* §§4–6 and §9 (the bank and the overshoot), which §§10–12 do not use;
* DENSE §4's random-translation proof at `α<.5`, beyond the interface;
* GRH itself;
* effective onsets: everything is "sufficiently large p", astronomically so;
* priority.

The replay scripts were run in `mktemp -d` scratch with `ulimit -v 2000000` and `timeout ≤90 s`. They are not committed, because only this file was to be written.
