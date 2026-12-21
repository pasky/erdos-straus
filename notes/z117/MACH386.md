# z117 MACH386 — what the internal constructions supply at one integer

## §0

Result: For the simultaneous log-tangent construction on the actual levels `1+hjn`, a congruence-preserving ordinary variation can put **only private primes** into a reduced coordinate denominator, with an exact converse. On a near-linear initial segment this misses even the López union at almost all primes, even with no size bound on the variation.

Label: PROVED (§1 elementary and PNT for size; §2 relative to Brun–Titchmarsh, Mertens and PNT in fixed progressions; §4 orbit test relative to Weil, PNT and divisor bound; §5 projection check relative only to the stated projection rules). Assessment for transfers. Source statements below are **unverified manuscript claims** unless explicitly marked otherwise.

Scope: Testing actual internal constructions of families 386 and 383, not their headline theorems. The obstruction applies only to a decoder requiring (3), our extra compatibility, on a whole initial menu of length J. It excludes even small j inside such a menu, **not** tests applied to small j separately. No necessity theorem for ES or theorem against arbitrary uses of log vectors. No ES proof or disproof.

Review: live cross-lab by RMACH386 (Opus), R1–R2 on proposals only; independent replay of (★) at 3361.

Triage: METHOD-CX

STATUS delta: none

**Sources.** `openai/math` at `25d68c071b4859f800ddbe07a3d51f37830104d2`; references are to `preprints/<title-slug>/build/main.tex` by line. B, S, R = Dec 19 BSD, finiteness of Tate–Shafarevich groups, elliptic and symmetric-power RH. V, T, A = Dec 11 Vojta and strong Bombieri–Lang, Arithmetic tensor geometry, Adelic comparison for tensors and Hodge filtrations. No Dec 14 B/E/H/A results used. Read-only static inspection, no Lean build or external code execution. For the scope of the top-level checks (rel. Lean-checked comparator statements, unrefereed), see `lean/docs/{386,383}.md`, `../z113/LIT.md` §1 and the wave source index. I do **not** infer verification of a TeX intermediate statement from these checks. Neither §1 nor §2 assumes any manuscript result.

## 1. Making a tangent denominator into an actual divisor

### The input (V:5198–5250, 5316–5342, 5415–5454; unverified manuscript claim)

For fixed smooth projective pair with strict normal crossings, fixed model, embedding, finite exclusions and degree bound, outside a proper closed exceptional set V asserts an `F=K(x)`-basis of the log tangent space with archimedean norms `≤ exp(δ h_A(x)+C_δ)` for any fixed rational δ>0. At an excluded prime the vectors must be integral in the specified metric. At a good prime q one allows `q v` integral with reduction `c_q θ_w` **simultaneously** at all `w|q`, with one scalar in `F_q` for that vector. At a rational point over ℚ the Euler direction θ pairs with a log form by summing residues times contact orders; for ordinary differentials it is zero. It is the basis that is produced, not prescribed values of the scalars. No prime needs to be sampled here.

**Attempt.** Fix odd n and `h=1,4,8`. Put `t=hj`, `z_j=1+tn` for `1≤j≤J`. For h=4 a divisor `d≡−1 mod t` of `z_j` is exactly a (★) hit at j: the complementary factor also has residue −1, so

\[
 d=tu-1,\qquad z_j/d=tv-1,\qquad n=tuv-u-v.                  \tag{1}
\]

For h=8 this is the numerator-eight line. For h=1 use the stronger modulus `L_j=j` if `4|j`, `4j` otherwise for the López union `U_II` (`Z59_CONV2.md` Lemma 1(iii)); (1) is still necessary. The `U₇` modulus is `lcm(8,j)` (`Z60_LOPEZ.md` Lemma 7). We want to take **d itself** from an actual denominator of a short vector. This is stronger than asking if the primes generating a subgroup could produce the class.

Use the toric pair `(ℙ¹)^J` with zero and infinity boundaries in each coordinate, with the displayed point z. In log coordinates `v_j=δz_j/z_j`, the finite conditions with all primes good are exactly

\[
 qv_j\in\mathbb Z_q,\qquad qv_j\equiv c_q e_{qj}\pmod q,
 \qquad e_{qj}=\operatorname{ord}_q z_j.                       \tag{2}
\]

In particular `w_j=z_j v_j` is integral. Conversely (2) is elementary to impose. Even the standard unit basis in log coordinates satisfies it with all `c_q=0` and bounded log-tangent norm (trivial log tangent bundle, fixed J). So the global conclusion on this ambient already holds without giving any divisor. To keep the levels tied together, take a variation along the actual line `z_j=1+jX`, `X=hn`, namely `w_j=j δX`. More liberally, allow **every** variation satisfying just

\[
 w_{j+q}\equiv w_j\pmod q
 \quad\text{if }q\mid z_j,\quad 1\le j<j+q\le J.              \tag{3}
\]

This includes arbitrary integer-coefficient polynomial changes `w_j=P(j)`. Condition (3) is ours, **not** implied by V for arbitrary ambient directions.

### Exact projection (PROVED)

Call q private if it divides just one `z_j`. Define

\[
 D_j=\prod_{q\mid z_j,\ q\ \mathrm{private},\ q\nmid e_{qj}}q,
 \qquad L=\operatorname{lcm}_j z_j,\qquad D=\prod_j D_j .
\]

The possible tuples of positive reduced denominators in (2)–(3) are **exactly** `∏_j {d:d|D_j}` (denominator of zero = 1). Already line variations give them all, and the allowed line parameters are exactly `δX∈(L/D)ℤ`.

*Proof.* By (2) a prime occurs to at most the first power, and only if `c_q e_{qj}≠0 mod q`. If q is shared, q does not divide X and all contact indices form one arithmetic progression of step q. There are two successive contacts i and i+q. Write `a=z_i/q`, `b=z_{i+q}/q=a+X`. They cannot both vanish mod q. At an index with leading quotient a, (2) gives `w_i≡a c_q e_{qi} mod q`. If a is nonzero then the order is one, otherwise the right side is zero. Thus always `w_i≡a c_q mod q`, and similarly at b. By (3), `X c_q≡0 mod q`, hence `c_q=0`. This excludes every shared q. For the line, `δX=w_1` is integral; at each q dividing `z_j` the index j is a unit. The conditions require divisibility of `δX` by the full q-part of L except for the one power allowed at a private prime in D. These conditions suffice since the single nonzero component of `qv mod q` at such a prime can always be matched by choosing `c_q`. To get any tuple take `δX=L/∏_j d_j`. ∎

Thus a private *simple* contact imposes no ordinary congruence on its one coordinate, but a shared contact is not free fuel for a joint construction. Dropping (3) does allow shared primes, with the zeros of `c_q` selecting whole simultaneous groups. Neither (2) nor the short basis asserts a particular selection. Taking gcds with arbitrary unrelated entries, or choosing a sparse rather than consecutive level set, is not excluded. We do not apply a fixed-variety height theorem uniformly in J.

**Size check (PROVED rel. PNT).** Every q≤J/2 prime to X is shared. Hence `log(L/D) ≥ ϑ(J/2)−log X` where ϑ is the prime log sum. A nonzero line variation has `max |v_j|≥(L/D)/(1+X)`. For `J/log X→∞` this excludes even a polynomial bound in X in these coordinates. The next obstruction survives *arbitrarily large* vectors, including those engineered to choose any subset of the available primes.

## 2. A long menu makes this decoder fail almost always

**Theorem (PROVED relative to the classical inputs in §0).** Fix `C>0` and `0≤α<2 log 2−1`. For all but a relative density zero set of primes p, for **every** `J≥p/(C(log p)^α)` and `h=1,4,8`, there is no denominator `d>1` from (2)–(3) at any index j with `d≡−1 mod hj`. This includes the weaker requirement mod j alone in the all-level h=1 test. The same holds relative to any fixed reduced prime progression, in particular `1 mod 840`. Even allowing a divisor of a reduced denominator makes no difference. This is an upper bound on the **method's successes**, not an averaged proof of ES. Compare the small-factor tilt of `../z108/STANDARD.md` §§6–11: the object constrained here is **not the least ES denominator** but the tied factor `tu−1`.

In particular the bound is on **J**, not j. Even when `J=p`, `u` may be very large: for `j=3,h=4,v=1` one has `u=(p+1)/11`, `d=12u−1`. At `p=78121≡1 mod 840`, `u=7102=2·53·67`, `d=85223>p` (p,d prime by trial division through 292), `z_3=11d`; d is private. Here the least ES denominator `x=3u` has `x/P⁺(x)=318`. For this shape d is coprime to x, whose own factors need not include a dominant prime. Thus the restriction on x in STANDARD does not directly apply to d. More generally the large prime comes from the menu, not a bound forcing `uv` small. This is why the sieve below sums over the factorizations of `p+v`, not just polylogarithmically many pairs. No optimality for α is claimed.

*Reduction.* In (1), `d≤2p+1`: this is immediate for `t≤2`, and for `t≥3` divide `1+tp` by at least `t−1`. All prime factors of a candidate are `>J/2`. Hence at large p the candidate is prime, with

\[
 v=(p+u)/d\le 2p/J+2,\quad u=(d+1)/t,\quad
 p+v=u b,\quad b=tv-1,\quad p+u=v d.                       \tag{4}
\]

We show that almost no prime admits (4) with `v≪(log p)^α` and d prime of this size. No upper bound on t is needed.

*High factor count.* Let `X<p≤2X`, `L=log X`, `λ=log L`, `V≍L^α` sufficiently large to bound v, and ω count distinct prime factors. Choose `1<β<2` with `I(β)=1−β+β log β>α`. For fixed `1≤v≤V`, the number with `ω(p+v)≥βλ` is at most

\[
 X L^{-1-I(β)+o(1)}.
\]

Indeed, the sum of `(β−1)^{ω(r)}` over squarefree `r|p+v` is `β^{ω(p+v)}`. Under these normalized weights the expected log r is at most `((β−1)/β)log(3X)`; a fixed positive fraction of the weight therefore lies below `√(3X)`. For these moduli Brun–Titchmarsh applies to `p≡−v mod r` (nonunit classes cannot occur); the weighted prime count is `≪_β (X/L)∏_{q≤√(3X)}(1+(β−1)/(q−1))≪_β X L^{β−2}`. Divide by `β^{βλ}`. Summing over v costs `O(V)`, still `o(X/L)`.

*Low factor count.* Put `s=β/2<1`. Count pairs in (4) weighted by `s^{ω(ub)}`. Fix the smaller factor `a=min(u,b)≤√(3X)` (ties can be counted twice), and fix v. The two forms to sieve in the other variable m are

| fixed | `p` | `p+u` | additional restriction |
|---|---|---|---|
| `u=a` | `am−v` | `am+a−v` | `m≡−1 mod v` |
| `b=a` | `am−v` | `(a+1)m−v` | `v∣a+1` |

In row one `a=v` would give `p=v(m−1)` and then `v=1, d=p+1`, impossible. Thus outside primes dividing the nonzero integer `6av(a+1)(a−v)` in row one or `6av(a+1)` in row two, the roots of the two forms and 0 are three distinct classes. Both form roots are forbidden at primes up to `Y=X^{1/λ²}` outside this exclusion, since `p+u=v d` and d is large. Independently forbid also 0 at each such prime with probability `1−s`. Expected surviving weight times `s^{ω(a)}` majorizes the desired weight: only new small prime factors of m are charged.

For clarity, inclusion-exclusion through an even `k=2⌈50λ⌉` gives a uniform upper bound for the weighted count at fixed a,v of

\[
 s^{ω(a)}\,\frac{X}{a V_0}\,L^{-(3-s)+o(1)},\qquad
 V_0=v\text{ in row one},\quad V_0=1\text{ in row two},
\]

up to an absolute factor. Indeed `m≤3X/a`; for each chosen set of i primes the CRT count for each tuple of forbidden classes is `3X/(a V_0∏q)+O(1)`. Total rounding costs at most `(k+1)(3Y)^k=X^{o(1)}` before the fixed weight. The expected main product is `∏(1−(3−s)/q)`; by Mertens the sum of reciprocals kept is `λ+o(λ)`, since the omitted integer has size `X^{O(1)}` (split at `L²`). The truncation tail is bounded by `∑_{i>k}(4λ)^i/i!≤L^{-10}` at large X.

Row one sums over v at harmonic cost `L^{o(1)}`, and `∑_{a≤√(3X)} s^{ω(a)}/a≪ L^s` by the Euler product. In row two the analogous sum with the extra weight `τ_{≤V}(a+1)=#{v≤V:v|a+1}` is `≤L^{s+o(1)}`. Indeed every fixed positive integer power r of this extra weight has harmonic sum `≤L^{1+o(1)}`: for `a≤V^r` use the elementary divisor bound, and above it expand the r-tuples. For lcm `l≤V^r` the harmonic sum on `a≡−1 mod l`, `a>V^r` is `≪ L/l`. Summing the reciprocals of the lcms costs at most

\[
 \prod_{q≤V}\left(1+\sum_{k≥1}\frac{(k+1)^r-k^r}{q^k}\right)=(\log(3V))^{O_r(1)} .
\]

Use Hölder with exponents `r/(r−1),r` and the Euler product at `s^{r/(r−1)}`; let fixed r tend to infinity after taking the log-exponent limsup. Thus the total weighted bound is `X L^{-3+2s+o(1)}`. Removing the weight on `ω(ub)<βλ` gives

\[
 X L^{-1-[2-β+β\log(β/2)]+o(1)}=o(X/L)
\]

since β<2. PNT in fixed progressions gives the asserted relative statement. ∎

## 3. Falsifier checks

The screens are for *proposed implications* from supply to positivity, not counterexamples to the source theorems. Zero inputs are those of `FRONTIER.md` §4 items 1,2,14 and `data/z58/screens/`; they do not falsify an eventual assertion excluding them.

| gate | denominator test and ordinary meaning |
|---|---|
| F1 odd `m²` | The vector basis still exists. With the actual class modulus (not bare j for h=1), a hit d would have `(-t/d)=1` by `tm²≡−1 mod d`, but `(-t/d)=−1` by reciprocity: `d≡3 mod 4`, odd prime factors of t are squares mod d in Jacobi symbol, and `8∣d+1` when t even. |
| F2 `8/131,8/241` | h=8 gives the numerator-eight version of (1). Its absence is compatible with every tangent supply assertion. A uniform positive extraction fails. |
| F3 `4545` and composite zeros | No full Type II at 4545, hence no López or (★) extraction there; the 285 (★) composite controls kill h=4 extraction regardless of shortness. |
| F4 fourteen (★) primes; 3361 | At all 14 the same h=4 implication fails, not ES. At 3361, the `II₁ ∪ I_q` miss, **even the successful (★) line** loses both candidates by J=12. |

**3361 (PROVED by small enumeration).** The only unordered triple in (1) for h=4 is `(j,u,v)=(5,5,34)`; `z_5=99·679`, with `99=9·11`, `679=7·97`. The first cannot be a reduced denominator even without (3), and 7 is shared at 5 and 12. To replay the enumeration, `u≤v` gives `4u²−2u≤3361` and `j≤(3361+2)/4`. This checks a single input, not a new census:

```sh
uv run --offline --no-project python -B - <<'PY'
print([(j,u,(3361+u)//(4*j*u-1)) for u in range(1,30) for j in range(1,841)
       if (3361+u)%(4*j*u-1)==0 and (3361+u)//(4*j*u-1)>=u])
for n in [131,241]:
    assert not any((n+u)%(8*j*u-1)==0 for u in range(1,n+1) for j in range(1,(n+2)//8+1))
PY
```

## 4. Can a single small Galois orbit pick the divisor?

**Source audit (unverified manuscript claims).** S:1498–1540,1701–1756 (`abseed:requests`) fixes a geometrically simple principally polarized abelian variety over F. As M grows it **chooses** a split prime with `P=log p∼(log M)^{1/102}`, `l=⌈P^300⌉`, `f=P^{−2/5}`. For `1≤D≤P^B` (fixed B), locally soluble torsor, origin t with all Galois differences killed by M, and centers at `v|p`, the ordinary request gives an algebraic point z with `ĥ(z−t)≪P/D²` and probability `≥1−P^{−200}` of a reduction differing by *some* D-torsion. The switch for **specified** τ needs period `>C_per D^{2g}l^g`; then `ĥ(z−t)≪1+P f^{1+1/g}` and each of the two reductions has probability ≥f over embeddings conditional on the common base embedding. These are disjoint events when the marks are distinct. At another prime a single reduced closed intersection point enforces transitivity (S:2867–74); the period hypothesis upgrades one Minkowski section to a **spanning family** for local approximation (S:3045ff). A common field with ramification control for all switches is not a simultaneous-success event (S:3572–3631).

**Lean distinction (static inspection only).** Under `lean/OAI/NumberTheory/`, `ShaAV/Seed/Request.lean:23–73` defines `SAV.Approx.Requests` differently: after the fixed field and exceptions and eventually in `largeV`, **all** p,M,twists meeting `Input` are allowed. This includes `u.P≤log p≤2u.P`, `p≤M`, `log M≤u.P^103`, exclusion, killed and `Hard(exp(u.P^101))` conditions. `Hard` lower-bounds the size of every finite set containing a twisted orbit (`ShaFiniteness/Twist/Defs.lean:44–45`). `Output` uses bounds `u.P²/u.D²`, `u.X^20` and two separate `Often` predicates (`Twist/Approx.lean:38–41` under `ShaFiniteness`, counting restrictions of embeddings). See `ShaAV/Seed/Proof.lean:15–18`, `Seed/Assembly.lean:27` (`stageTwo`), `Bridge/Contradiction.lean:71`, `Finiteness.lean:34–45`. These are source links, not an independent kernel/export audit. Thus even allowing the prescribed prime subject to hypotheses does **not** solve the hard-twist or descent issue. The TeX period lower bound in particular is not a resource supplied for a fixed variety and field.

### A stronger orbit test than just two reductions (PROVED rel. the classical Weil bound for Kloosterman sums and the divisor bound)

Take **any fixed finite list** of distinct positive multiples t of 4. At **every sufficiently large prescribed prime p** there are algebraic integers `x_t,y_t` with

\[
 x_ty_t=N_t=1+tp,\qquad x_t,y_t\equiv-1\pmod{t\mathcal O},
 \qquad (x_t)+(y_t)=\mathcal O.
\]

Each pair is a quadratic conjugate orbit, both real numbers `p^{1/2+o(1)}`, both of absolute logarithmic Weil height exactly `(log N_t)/2` (minimum for quadratic integers of this norm). The common multiquadratic field splits completely at p. The two reductions for each pair are distinct; **every joint choice** occurs among embeddings with equal frequency. The reductions are not prescribed in advance. Even in this model, with the *exact product at one integer* rather than just probe congruences, contraction gives `(x_t)∩ℤ=(y_t)∩ℤ=(N_t)`, not a proper factor.

*Proof.* Write N for `N_t`. Seek roots of `X²−sX+N` with

\[
 s\equiv-(N+1)\pmod{t²},\qquad (s,N)=1,\qquad s>2\sqrt N.
\]

Then `(X+1)/t` on these roots has integral trace and norm, giving the asserted congruences. To enforce independence, choose a distinct prime `r_i>5` per level, coprime to all t, all `N_t` and p, of size `O(log p)` by PNT. For level i require `s²−4N` nonsquare at `r_i` and nonzero square at every other `r_k`. Both signs occur by counting `(s−z)(s+z)=4N` in the prime field (the quadratic-character sum is −1). Fix one resulting progression `s≡a mod M`, `M=t²∏r_i`, coprime modulus to N. The sign matrix proves independence of the discriminants in rational squareclasses.

Use the first `H=⌈√p τ(N)^3 log²p⌉` terms after `2√N`. By inclusion-exclusion at least `H φ(N)/N−τ(N)` are coprime to N. On these terms the sum of `χ_p(s²−4)` is `O(τ(N)√p log p)`: expand the same exclusion over `d|N`, with invertible step `Md mod p`, and complete the interval by finite Fourier inversion (normalized ℓ¹ cost `O(log p)` by the geometric series). Indeed the nonzero additive Fourier modes of `χ_p(s²−4)` are the Kloosterman sums obtained by parametrizing `z²=s²−4` by `s=(a+4/a)/2`, `a≠0`; the zero mode is −1. Since `φ(N)/N≥1/τ(N)` and `H<p` eventually, removing at most two zeros leaves a positive-sign choice. This splits each quadratic at p; CRT on the independent quadratic conjugations gives the frequencies. The size follows from `MH=p^{1/2+o(1)}` and the product, hence the height formula. Coprimality follows from the trace and norm. ∎

**Exact limit of the descent (PROVED).** For one pair, in this common ring every expression generated from `(x),(y),𝒪` by ideal multiplication, nonzero ideal sums, intersections and fractional ideal inversion has form `(x)^a(y)^b` for integers a,b: the supports are disjoint so the operations take coordinatewise sums, minima, maxima and negatives. Over each `q|N`, the primes on each side are nonempty by conjugacy and have the full local order of N there. Thus contraction to ℚ gives the fractional ideal `(N)^{max(a,b)}`. This rules out that specific ideal descent, not tests using other elements or isolating a new prime ideal. In particular it would be wrong to say that possession of an algebraic solution precludes rational solutions.

**Screens (elementary replay).** Even without an asymptotic threshold, in the order `9,4545,131,241,3361` followed by the fourteen primes in `data/z58/screens/star_prime_zeros.txt`, use respectively

```
26 282 614 118 266   154 138 314 394 634 1194 1322 2298 3386 4266 5274 5274 9162 11882
```

as traces, t=8 for 131 and 241 and 4 otherwise. Direct substitution gives `2√N<s≤N`, the progression and coprimality above, positive nonsquare discriminant, and at prime n a nonzero square discriminant mod n. Thus even the minimum-height quadratic solution with contraction blindness survives F1–F4. For arbitrary odd squares the congruence and positivity alone are immediate by taking arbitrarily large traces coprime to N (only finitely many square discriminants by factorization). The common-field construction for fixed lists is not a uniform height assertion for a growing list.

## 5. Arithmetic square, masks and codes in the 386 manuscripts

**Source audit (all TeX assertions in §§5–6: unverified manuscript claims).** Here n in source inequalities is a scale, not the ES input.

* **R:9633–9676,10568–10600.** For Euclidean placements, one global H and for each scale λ>0 and rational prime a law of local functionals P. On nonzero integral tensors `P≤H` pointwise and `∑ E(H−P)≤λ h∞`; the number-field/apartment version with fixed embeddings uses `λ=1/t` and normalized local weights. This bounds total loss from above, not the value of a specified coefficient from below. Unlike a prime average the inequality *can* test one place. It needs a nonzero tensor to start.
* **R:9917–10046,10107–10156,10262–10340 (`B:supply`).** There really is production: for a fixed Galois field of degree D, a finite list of sectors, coordinate boxes of side `exp u`, branches σ, positive frequency bands `(a,b)` of log length `l≤.61`, order `m≥1`, tolerance `0<ε≤1`, one finite family of pressure systems with packets (tuples on a ready leg, possibly dependent). `E e_pkt/ω ≥ Du−ml−εDm`, `E h_pkt/(ω m(1/a−1/b))` **at most** `u+B_K+m R_K/2` plus the explicit logarithmic costs of R:10314ff. Entropy is a copy-pressure increment; the height is a feasible pressure height, not the log house of one solution. On strictly interior J the tag is `e_J W(z)∈ξ_σ^m 𝒲_K` at every place; `ξ_σ` generates a branch evaluation kernel. Not `q^m|z` for an entry at a chosen q.
* **Angular and simultaneous digits.** R:24397–24432 localizes per unit Gaussian angular mass, allowing box enlargement when joining slabs. R:25434–25518 uses flatness modulo successive p-powers; killing projected rows in spectral rectangles costs **at most** cell mass times the length of a scalar submodule carrying their joint values. Repeated rows need only the diagonal. R:37721–35 gives generic predicates of codimension `ρ t l` at `w>t log 2`; the reduction is contained in the digit kernel, equality and surjectivity at a place over p require `w>t log p` in that assertion. R:32573–32596 splits exact sequences in an **extension** of a characteristic-zero tensor rank category after tensoring by a diffuse object of length one; no splitting into original integer labels is asserted.
* **S:14488–14523,14631–14899 (`a:thm:masks`).** Same positive-band tags on each lane of `y−∑ A_{ji}x_j`, not independently resampled x for each record i. Finite family, disjoint bands per color, size bounds of S:14709–47, width `w≥μ` (mean thickness times log length summed over colors), local cokernel annihilation S:14820–27. Also require wide output, or the prime criterion, or `−log ω≤n^.05`. An auxiliary unramified prime may be specified if `k log p/n≤w−n^{−.6}` and active orders total ≤k per component. It need not occur in the local savings. The normalized mean entropy is **at least** `∑w_j+w−μ−exp(−n^.25)`; the mean height **upper** bound subtracts weighted cokernel lengths. Local compatibility is not global extension (S:14801–18).
* **Simultaneous realization vs solving equations.** S:20017–20136 gives closed convex constraints on test values and heights, feasible for at most `M=exp(d^.001)` instances of Q1–Q7,H1–H5 at large d under the stated hypotheses. S:21916–22048,22072–22107 realizes prescribed primitives on a common list with common repetition, including *wide* masks. In a gate primitive a fresh bit per label and shard is shared: multiply the source by that bit, project to the output cell, scale and sum. S:14368–14437 compares two orders with equal tile coefficients. S:32650–76,32973–33033 obtains near-full tape ranks for the designated terminal/wave activation tests (specified stacks, disjoint labels across batches, repeated within, negligible error in the specified scale). Not a theorem of surjectivity onto any marked word, nor a license to impose arbitrary output equations on the graph of a multiplication.
* **Initial square and actual collision.** S:10957–11024 fixes even the unramified prime and field, takes extensions with a model of slot degrees and probe deficits (`D_S(μ)≤Ctν` for `.09≤log(b/a)≤.11`); S:11145–62 requires prior feasibility for local simultaneous selection. S:4610–4650 with centered scores, register independence, the join exponential-moment bound `B/2+H` for all nonnegative finite weights, and unit root distances, gives two endpoints distance `≤2H/log N` in each register, sharp. S:44442–84 obtains a nonzero signed `e∈{−1,0,1}^m` with **small absolute pairing difference** for the specified homomorphisms into a finite abelian 2-group and bit blocks. This is not a prescribed difference in that group. Even equality of two divisor products modulo t gives ratio +1, not −1.

**Projection check (PROVED from the stated projection rules, not a no-go for tensor methods).** A scalar constant is held at every displacement. On a strictly positive band the R:9933–44 valuation lower bound for displacement `Le` tends to infinity as `L→∞`. Thus the projection kills the scalar. The Witt statement follows from `θφ^i e_J=e_{p^iJ}θφ^i` and separation by evaluations `i≤0` (R:9985–10012; coefficientwise). Consequently for arbitrary fixed joint input signals, even with arbitrary variation and common factors in the products, the entire family of positive-band projections of `W(x_j y_j−1−t_j n)` is independent of the target n. So are linear combinations with fixed scalar coefficients before projection, and tests of the projected data. This includes every F1–F4 control. It does **not** cover the central cell (R:16065–69), pointwise tests, a height bound that changes with n, or multiplying the residual by a varying signal before projection. That last move can indeed make a constant visible. But a mask on `(xy−N)Z` with a prescribed, detecting Z and the same x,y on the original ranges is not a free linear mask on fresh boxes: the gate laws preserve compositions, not a preassigned scalar fibre. This obstruction differs from the profile comparisons in `../z112/GAIN2.md` §§7–11.

## 6. The other Vojta constructions

**One target (V:1259–1414).** The theorem is an incompatibility, not nonvanishing on a desired ES fibre. Fix Witt length `s≥2`, degree/order factors and a fixed saving ζ, then choose B,k large in order, dyadic Q, large channel count n divisible by Q², then H large. For `H≤T≤2H`, `X=nB`, it rules out simultaneous (i) bounded target and two disjoint-support full column rank probes with `∑_v min_a log‖S_a‖_v ≤−ζTH`, (ii) sufficiently small helper labels/probes, (iii) at least `exp(900X)` simulation primes with log in `[exp(−400X)H,exp(−399X)H]` and `z_i≡z_* mod ℓ^s`, `∑_{i∈I_ℓ} D_i≡S₁−S₂ mod ℓ^{⌊exp(−10X)T⌋}`, and (iv) for arbitrarily large certificate primes `p≡1 mod 4` a polynomial matrix with `GS₁≡I` at target and `GD_i≡0` at helpers through weight `ρT p^{s−1}`, degree `≤C_* T p^{s−1}`. See V:1356–1410 for dimensions and sizes. The saving comes from *different* matrices at different places. V:1598–1626 transports via rational invertible matrices of common mask multiplicities, congruent at assigned simulation primes, with summed target height `≤ζTH/4`, helper-family height `≤exp(−200X)TH` and small common-kernel-codimension plus individual-rank discrepancies at large certificate primes. The congruence precision is on the transport matrices, not on the original integer tuple.

**Supply (V:3544–3612,3639–3716,3818–3860,3984–4123).** Transference supplies a full system of rows `v_β=u x^β+t w'_β`, `0≤u<t`, `|v_β|≤t exp(−cH)` for `log t=MH+o(H)`. It uses independence over the small field (so no relation of size `<exp(2cH)`); inserting tied coordinates carrying a short monomial relation of the tested degree breaks that premise. Digit labels already include **the divisors and quotients** at the target. An invertible row matrix detects a nonzero elimination coefficient at each sufficiently large certificate prime, giving two jet representatives, one low degree and one divisible by `m₀`, with common nonzero target value. Taylor probes trade small degree against that divisibility. For one helper per simulation prime ℓ avoiding the target factors they do solve exact integral equations: lift pairwise coprime divisors by CRT, move x to multiples of their product to a high power, correct Bézout coefficients and adjust the units digits. The small labels have log size `O_K(log ℓ)`. The Taylor **combination** of higher helper orders recovers the probe modulo a much larger ℓ-power; it does not upgrade the congruence of the moved x. In particular imposing `xy=N` at the target first assumes the factorization, while imposing it only on shifted helpers loses N.

**Twisted sections (V:6383–6405,8229–8267,8430–8460).** On a fixed smooth projective ℚ-rational variety, nonzero twisted Witt sections at infinitely many `p≡1 mod 4` of specified weight and degree `D₀=T₀p^{s−1}` yield `h_L(x)≥−ε h_H(x)−O(1)` off a proper closed subset, for ample H. Polynomial witnesses on the multicone for each sufficiently large admissible prime and target passing a bounded-degree base exclusion have common nonzero value there, jets agreeing even transversely through `ρD`, and different large monomial factors. These are **slot polynomials over the algebraic closure of a finite field**. The nonzero value is not a nonzero count at the prescribed prime. No witness for (1) is obtained from a height lower bound on already supplied points.

**Assessment.** For every n, including the square and all finite negative controls, for `t≥4` one can simulate the *shape* of (1) at a fresh ℓ not dividing `t(t−1)` with positive integers: set `u=1`, take `v≡(n+1)/(t−1) mod ℓ^s` sufficiently positive and put `n'=(t−1)v−1`. This gives the equation exactly with `n'≡n` and one may add ℓ-powers to avoid `n'=n`. It does not simulate V's saving or jet hypothesis. No way found to turn the absence of one divisor class into that strict saving **and** the certificate; the simulation primes and the arbitrarily large certificate primes play neither the same role nor the role of the ES input.
