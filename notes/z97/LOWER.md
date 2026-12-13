## §0
Result: Same-period primitive windings with nonunit source and defect ≤K could pay at most X^{8/9+ε} K^{4/3} joint-failure primes in (X,2X] up to constants, and a direct Type I first-crossing rule fails. Label: PROVED (elementary grouping; Salié evaluation for the dual; §§1–10 rel. Weil, Salié, Beurling–Selberg, Kusmin–Landau, Mertens and elementary divisor bounds; internal)
Scope: Pointwise auxiliary counts and tests, no positive lower bound for ES or (★). §7 is purely asymptotic (astronomically large inputs).
Review: cross-model Opus ACCEPT through §6 at `c6105601a`, including independent arithmetic replay (`data/z97/xreview/REVIEW_LOWER_OPUS.md` at `bcafbda32`); Opus ACCEPT §§7–10 at `b0074bf06` (`data/z97/xreview/REVIEW_LOWER_R1B_OPUS.md` at `713d1fff4`; local factor at 2 corrected below); Opus ACCEPT §11 at `b6b20645d` with frequency correction applied (`data/z97/xreview/REVIEW_LOWER_R1C_OPUS.md` at `d8d317007`); Opus ACCEPT §12 at `b4471860f` (`data/z97/xreview/REVIEW_LOWER_R2_OPUS.md` at `27093e258`); §§13–14 at `694bdc64d` accepted in `data/z97/xreview/REVIEW_LOWER_R2B_OPUS.md` (`f1f29b76a`).
Triage: NULL
STATUS delta: none

# z97 LOWER — separate central and noncentral costs at the same prime

## 1. Attack and preflight

Fix a hard prime p, thus p=1 mod 8. `notes/z84/NONCRT_POINTWISE.md` §§1–3 raises two issues for a minorant. Even the three-axis capped shadow lower bound there can be paid by divisors smaller than the target's least representative, and a per-level bound on the negative part suffers essentially the whole main term. `Z53_GENUSX.md` §1 and `Z54_EXACTSUM.md` §§0–1 isolate an exact layer left over even after paying for one congruence. Do **not** bound primitive conductor blocks absolutely. `notes/z79/LOWER_TAIL.md` §1 does not transfer a conditioned second moment to a prescribed point. We use no input averages. `LOWER_TAIL_ASTRA.md` §5 rules against demanding a least-nonresidue root; `LOWERTAIL_DEEP_FABLE.md` §2 explains why positivity of theta majorants does not suffice.

Use the modular inverse pair of `Z60_DYNAMICS.md` §§1–2 but aim at **full Type II**, cf. `Z57_BFII.md` Lemma 1.1. Below, both factors exceed the level 4C by polynomial factors. B1: no fixed menu. B2: exact missing digit specified below. B3: the power count is for a thickened test only. B4: no claim that any whole coset of divisors is covered. B5: use the negative Legendre half, empty for an odd square with Jacobi in place of Legendre. B6: completion only modulo the pinned prime. Neither bounded characters nor a signed solution nor sharing a large prime across shifts yields the desired inference. No estimate here uses an exception-free lift out of a prime average.

## 2. A nested central atom

Take `1≤d,g<p`, `dg≡1 mod p`, `d,g≡−1 mod 4`, `(d/p)=−1`. Put

    C=(dg−1)/(4p),     T=p(d+g+2)/(dg−1).

Keep **every** integer A≥1 satisfying

    d=4Aa−1,  g=4Ab−1,   A²|C,    h=C/A².

Equivalently, given the first two conditions (with positive integral a,b), `A|a+b` since `p∤A`. Then

    4ab−(a+b)/A = ph,     T=(a+b)/(Ah),
    r_j = h(T−j)/4 = ab−h(p+j)/4   for j≡−p mod 4.               (1)

**Central atom (elementary).** `r_j=0` gives a positive integral ES solution. Indeed `h|ab` and `h|a+b`, so writing `h=s²v` with v squarefree, `sv|gcd(a,b)` (at every prime, the smaller valuation is at least half the valuation in h). Put `u=a/(sv), w=b/(sv), c=As`. Then `4vuw=p+j` and `u+w=cj`. Thus `4cuvw=u+w+cp`, giving the denominators `vuw, ucvp, wcvp`. Conversely the primitive Type II equations `p=4vuw−(u+w)/c` with v here allowed arbitrary give `d=4ucv−1, g=4wcv−1`, `C=c²v` and a zero at A=c whenever both factors are <p. The sign follows from `d|cp+u` and `(-uc/d)=−1` (Jacobi: every odd prime of uc has symbol +1 against d by reciprocity and `d≡−1 mod 4uc`; if uc even then `d≡7 mod 8`). Hence `(d/p)=(p/d)=−1`. This is a subfamily via the height condition; it need not exhaust Type II. Within the height cut it contains every (★) solution with both endpoints ≥2 (`Z60_DYNAMICS.md` Lemma 1); a boundary solution need not occur, e.g. `(382,1,3)` at `p=4201` has factor `4583>p` (Opus O1). The divisibility condition is weaker than (★)'s: `C|((d+1)/4)²` is enough, not `C|(d+1)/4`. In fact given the inverse pair this square divisibility is equivalent to `T` integral **with `T≡−p mod 4`** because `(d+1)(g+1)=4Cp+d+g+2`, and `d(d+1)(g+1)=(d+1)²+4Cp(d+1)≡(d+1)² mod 16C` with d a unit there.

The multiplicity over A is intentional: for fixed d,g, `A|gcd((d+1)/4,(g+1)/4)` and `A²|C`. All these rows enter the central atom together. The noncentral rows have different integer spacings. One-sided idea: can the same-prime costs at small nonzero r be charged to the central atom? For these rows we have the exact factorization

    (jd−p)(jg−p)=(p+j)²−16A²pj r_j.                             (2)

The r=0 argument does not use rounding; nonzero r do not count as solutions.

## 3. First pointwise estimate

**Proposition (relative to classical Weil and Salié bounds, Kusmin–Landau and Beurling–Selberg).** Fix positive α,δ,β such that

    3δ + 3α + 2β < 1/2.

Let `D=p^{1−δ}`, `A∈[p^α,2p^α]` integral. Restrict `D<d,g≤2D` with all conditions of §2. For every interval I on the unit circle of length ≥`p^{−β}` the number with `(T+p)/4 mod 1` in I is

    (1+o(1)) |I| D²/(32 p A³),

uniformly in A,I. In particular we count actual signed divisors of `4Cp+1` in `−1 mod 4A` with **the extra full A digit** `A²|C`, and with prescribed shrinking error in the central test. But `h ≍ p^{1−2δ−2α}`: taking the interval about 0 still leaves an unbounded range of r.

*Proof.* The a,b intervals each have length `L=D/(4A)` before endpoint rounding. Write `A|a+b` by the normalized Fourier sum of `e(t(a+b)/A)` for `0≤t<A`, where `e(z)=exp(2πiz)`. Replace `(T+p)/4` by `p/4+p/(4d)+p/(4g)`; the uniform error is `O(p/D²)=o(p^{−β})`, so sandwich I by intervals with that much padding/erosion. Use completion separately on the a and b intervals modulo p. For either letter the normalized discrete Fourier ℓ¹ norm of the indicator times

    e(t a/A + k p/(4(4Aa−1)))

is `≪ log p + √(1+k p/D)` for integer k≥0. Indeed within `O((1+k p/D)/L)` of the linear frequency t/A on the circle, use Cauchy and Parseval (at most `O(1+p(1+k p/D)/L)` frequencies, squared norm `O(L/p)`). Else the derivative is monotone and stays away from integers by at least half that distance; the Kusmin–Landau first derivative test followed by harmonic summation gives the log. In the range used below, `kpA/D²≪p^{β+η+α+2δ−1}=o(1)` by the hypothesis with small η; thus the reciprocal phase per step stays below one. This is uniform in t.

At each frequency pair the completed sum over `dg=1 mod p` with sign cut is a linear phase times half the difference of Kloosterman and Legendre-twisted Kloosterman sums (invert the affine maps). The constant pair gives `(p−1)/2`, all others are `O(√p)` including a single zero frequency. Thus the raw k-th Fourier sum has error `O(√p(log² p+k p/D))` over its **independent-letter** model, the sum on the same intervals with `A|a+b` but no inverse or sign test, times `(p−1)/(2p²)`. At k=0 this model gives `(1+o(1)) L²/(2pA)`. At positive k≤`p^{β+η}` with η sufficiently small, fix b; a runs with step A and the reciprocal phase has monotone absolute derivative in step units comparable to `k(p/D)A/L=o(1)`. The first derivative bound gives `O(L/(Ak p^δ))` per b. Thus the model Fourier bound is `≪ L²/(pA k p^δ)`. For intervals of length as small as `p^{−β}`, use the Selberg form of Erdős–Turán (trigonometric majorant/minorant of degree K with constant coefficient `|I|±1/(K+1)` and other coefficients `O(min(|I|+1/K,1/k))`), not just `1/k`. Take `K=⌊p^{β+η}⌋`. The model's nonzero modes are a relative `O(p^{−δ} log p)`; the completion errors cost `O(√p(log³p+Kp^δ))=o(p^{−β}L²/(pA))` by the displayed strict inequality. This proves the proposition.

**Scale check.** Formally evaluating this density at one r-cell of width `1/h` gives order `1/A` per A (since `h≍D²/(pA²)`). Summing A over a dyad gives order one, not a power main term. The proposition makes **no** such extrapolation. Averaging the negative part of the error per A would again charge vacant cells.

## 4. A lower bound in integer units (not for the central atom)

For each ordered inverse pair and A take only the nearest j to T in `−p mod 4`, dropping ties and j≤0. Let N(r) count the resulting records with `r_j=r`, **including** their A multiplicities.

**Corollary (PROVED relative to §3).** Fix `2/3<b<1`, `B=⌊p^b⌋`. At every sufficiently large hard prime, each of the positive and negative shells separately satisfies

    ∑_{B/2<r≤B} N(±r) ≫_b B log³p.                                         (3)

No extrapolation down to bounded B. These are counts of non-solutions to the desired central test. They do show that a comparison with the pooled nonzero costs would have something to draw on at the prescribed input, even without measuring a genus main term. In particular (3) does not just count residues at modulus p failing positivity or height before the last test.

*Proof.* Take disjoint dyads for d,g,A with lower endpoints `D=p^{1−δ₁}, G=p^{1−δ₂}, p^α`. Now `h≍H=DG/(4pA²)` uniformly for each A. Write `s=1−δ₁−δ₂−2α`, `β=s−b`. The argument of §3 gives the same conclusion with `D²` replaced by DG whenever

    β>0,     δ₁+δ₂+3α+max(δ₁,δ₂)+2β<1/2.                             (4)

Indeed the reciprocal approximation error is `O(p/(DG))=o(p^{-β})`. Each ℓ¹ factor is at most the earlier bound with the smaller of D,G; fixing the other variable at k>0 again works since `β+2δᵢ+2α<1` by (4). The proof works also down to any fixed positive constant times `p^{-β}`, on a compact box with all inequalities strict. Such a box exists: take `δ₁=δ₂=δ` and `α+δ` just below `(1−b)/2`, both positive. The second left side in (4) tends to `3(1−b)/2<1/2`.

Use a fixed small subrectangle of each d,g dyad, for example their first hundredths, so `0.99H<h<1.03H`. The completion argument is unchanged with each side shortened by this constant. On the circle put the signed fractional displacement `(T+p)/4` in `[.65B/H,.8B/H]` or its reflection. This yields the intended sign and integer shell by (1), with unique nearest j positive since `T≫p^{min(δ₁,δ₂)}`. Each chosen A contributes `≫(B/H)DG/(pA³)≫B/A` terms. There are `≫_b log³p` disjoint triples of dyads, giving (3).

### 4.1. Remove the multiplicity, still at the pinned prime

**Strengthening (same label, plus elementary divisor bound).** Both estimates (3) persist with **h squarefree**. In particular they count that many *different ordered inverse pairs*, not repetitions with a different choice of A. With this condition the central test is just `h|a` (hence `h|b`): if `h|a`, then `h|(a+b)/A` by (1), and conversely use the valuation argument of §2. This is the actual class `d≡−1 mod 4Ah`, of which `−1 mod 4A` is paid and `h` unpaid. Every central pair is represented exactly once after this pruning: writing `C=A²h` canonically, use `C|((d+1)/4)²` and its analogue for g.

*Proof.* Keep (4) and write its strict margin as γ. In choosing the box take α and β sufficiently small and positive and δ₁,δ₂ close to `(1−b)/2` from below. In the limit γ tends to `1/2−3(1−b)/2>0`. Thus we can arrange throughout the box for a fixed ρ that

    α+β < ρ,     α+3ρ < γ,     β+2δᵢ+2α+2ρ < 1  (i=1,2).

Use the subrectangles and the same circle intervals as for (3). For a prime `q≤Q=p^ρ`, the extra `q²|h` together with `A|a+b` is just

    (4Aa−1)b ≡ a mod A q².

Indeed `p h A=4Aab−a−b` and `q≠p`. For each a residue class mod `A q²` there is at most one class for b, since `(4Aa−1,a)=1`; this works also for q dividing 2A. Apply the same completion on each such class pair. The normalized ℓ¹ bound stays the same up to a constant: in step units the interval shortens by `A q²`, the phase makes the same total number of turns, and the affine step is invertible mod p. In the model, for each class pair the k=0 term is the independent product of the interval lengths in step units times `(p−1)/(2p²)` up to a uniform relative `o(1)`; both lengths grow by powers. The reciprocal derivative stays `o(1)` by the third margin (choose η smaller if needed), so nonzero model terms still cost relative `o(1)` after interval estimation. Hence the model part summed for this q is at most `(1+o(1))/q²` times the original main term. All the completion errors combined cost at most an extra `O(AQ³)` times the old error, still negligible by the second margin. Thus primes up to Q remove at most `∑_{n≥2}1/n²+o(1)<.65` of the original main term.

For larger q, at most `O(H/Q)` positive h in range have such a square divisor, by summing `⌊2H/q²⌋`. Each supplies at most `τ(4pA²h+1)=p^{o(1)}` ordered pairs. This costs `o(B/A)` by the first margin. A positive fraction remains per A. Uniqueness of A from C on these records proves the strengthening.

## 5. One-sided comparison: first falsification

A sharp trial is to ask whether at the hard primes the central mass **strictly** dominates a two-sided average of the integer errors,

    N(0) > (1/(2B)) ∑_{0<|r|≤B} N(r).                                  (4a)

This never asks for an upper bound on the central spikes. At `B=⌊p^.75⌋`, (3) supplies the entire right-hand lower bound eventually, but the left inequality is open; it would ask for far more than one solution. An all-scales version would need a cutoff: at `p=577` (outside 𝔐) even the inverse-pair subfamily central mass is zero, against 2 ordered records at `|r|=1`. At `3361` and `5569` the `B=1` test has **equality**, respectively `2=4/2` and `4=8/2`. The extra A-multiplicity matters: without it, at `1724209` the raw central mass is only 14 against 56 records with multiplicities in the first shell (not a like-for-like comparison). On the 14 (★)-zero prime rows, (4a) at `B=⌊p^.75⌋` holds on 13, failing at 577. These finite inequalities are **EVIDENCE** only; in particular broad shells with `B` comparable to attainable h are severely clipped.

### Falsifier table

|Screen|Step / finite test|
|---|---|
|F1 odd squares|The signed starting set is empty: `Jacobi(n,d)=+1` for every inverse pair. Checked also at `9,25,121,841,10201`. The completion argument needs a nonprincipal Legendre symbol.|
|F2 numerator 8|Replacing 4 by 8 requires both factors `−1 mod 8`, `j≡−p mod 8`; (4a) is not asserted there. All of `11,17,131,241` have zero central counts for 8. At 131 the numerator-four test already has `(d,g,j)=(7,75,21)`, excluded at 8. At 241 even the numerator-four test misses; the signed noncentral count in the 8-test is positive at width 16. The `data/z58/screens/r8_zeros_1e10.txt` rows restrict (★) to even C, not full Type II, and are not assumed to be zeros of our test. No eventual argument distinguishing 4 from 8 has been obtained.|
|F3 composite rows|At 4545 the central count is zero but there are 30 records in `0<|r|≤16`; no inference from the latter. At 105 the central factor pair (71,71) occurs. No use of primitivity of denominators at composite inputs.|
|F4 restricted zeros|All 14 listed (★) failures tested, plus `193,2521,3361` and the composite `17401609=47·370247` (Jacobi row); no new ES failure. A central witness escapes (★) at 13 of the listed 14. The other restricted tests (e.g. 𝔊*) are not necessary for the central witness.|

**Replay (CERTIFIED, exact integer code; independent Opus replay of all 33 rows' counts and ES check for all m=4 central pairs, review §6).** From the root:

    ulimit -v 6000000
    timeout 150 uv run --offline --no-project python -B scripts/z97_lower.py > data/z97/lower/panel.txt

`raw` omits central multiplicities; `central` includes them; shell columns sum both signs, excluding zero. `distinct_broad` retains only the largest admissible A on each pair at width `⌊p^.75⌋`: this gives the smallest absolute r and counts the union, not the possibly smaller squarefree-h subfamily of §4.1. For general numerator `m=4,8` use `x=(d+1)/m, y=(g+1)/m, C=(dg−1)/(mp)`, and `R=xy mod C` centered; then `j=(x+y−mR)/C` and `r=R/A²`. Swapping d,g preserves `Jacobi(p,d)` since the factors have the same residue mod 4 and are reciprocal mod the odd input. The code checks the raw zero-error count against a separate direct Type II parameter loop for `n=1 mod 4, 5≤n<400` and verifies (2) on all retained records. Only the finite arithmetic is tested.

## 6. Next attack: asymmetry on the noncentral side

**Elementary constraints.** Write `h=2^e H`, H odd. For every error record, including nonprimitive ones,

    (a−b)² ≡ 4r(4A²r−1) mod h,
    Jacobi(z,H) = (2/d)^e   for z in {−r, 1−4A²r} with gcd(z,H)=1.         (5)

Indeed `ab≡r`, `a+b≡4Ar mod h` give the first relation. Since `db−a=pAh`, `(p/d)=−(h/d)` by the same reciprocity as in §2. Thus `(h/d)=1` and `(-d/H)=(H/d)=(2/d)^e`. Now `dr≡a²` and `d(4A²r−1)≡(2Aa−1)² mod h`. This proves the separate Jacobi constraints. The finite code checks (5) at all retained `|r|≤16` records for m=4. In particular with odd h the first **positive** error `+1` costs `h≡1 mod 4`, the first **negative** error has no such restriction from `−r`. At zero the two tests are vacuous or automatic in the odd case.

**Gap and next step.** Neither varying A inside the same pair nor counting its aliases can change a miss to a hit. Try a one-sided comparison of small signed errors after the squarefree-h pruning: (5) constrains each *nonzero* error through primes of h in the discriminant test, and by a global symbol not symmetric in the two signs. Test whether local thinning of the two error sides can actually remove the noncentral mass at a controllable scale, before trying an upper sieve on (2). The key problem is scale: sieving a fixed finite set of errors on otherwise unrestricted h would not suffice; conditioning h to eliminate those errors must preserve enough signed inverse pairs **at that width**. No implication of this kind proved.

## 7. R1b: isolating the actual central atom

Here the radius is in **integer error units**. We arrange a *forbidden punctured interval* by using only a few of the prime factors of h already on the pair, not by demanding that h be divisible by a particular large primorial. We then put a low-degree test entirely inside this gap in the one-sided sense. The result is a sufficient inequality with no leakage problem at zero. I cannot prove the inequality.

Use `L=log p`, `l=log L`, natural logs. Fix constants `c>0`, `0<κ<c log 2`, and set

    B=⌊L^κ⌋,   k=⌈c l⌉,   I(c)=1−c+c log c.

Say `(A,h)` passes **isolation** if for every `0<|r|≤B` some odd prime q dividing h has

    (r(4A²r−1)/q) = −1.                                                 (6)

By (5), *no actual error* on such a row can be in this punctured interval. For the analytic lower bound we use just primes in `𝒬=(L^{10+κ},exp(L/l²)]`. The additional global sign tests in (5) may only enlarge the collection of isolated rows if used as **alternative obstructions** for each r. Their finite effect is substantial (§9).

**Proposition P (PROVED relative to §4.1 and Mertens).** Take the inverse-pair dyads in a small fixed box as in §4.1, with separate D,G and now `U≤A<2U`, `U=p^α`. Use `H₀=DG/(4pU²)`. Among the signed pairs with the nested digit of §2 and squarefree h, take those with exactly k factors of h in 𝒬 and satisfying (6) using 𝒬. Their number in each triple of dyads is

    H₀ L^{−I(c)+o(1)}.                                                     (7)

In particular `∑1/h = L^{3−I(c)+o(1)}` on the whole panel (all disjoint dyad triples from this box). This is a fixed-p statement, not an expectation over primes. Even imposing either broad outer shell from §4 (there `B₀=⌊p^b⌋`, not the isolation radius B) retains `≫ p^b L^{3−I(c)+o(1)}` in total there. Only the **total panel**, not these two outer shells, is used to seek the central atom. Different records represent different pairs because h is squarefree; the count does not sum over repeated aliases.

*Proof: local digits.* Before the squarefree cut or marking, use the independent-letter main term from §3, optionally with the subrectangle and circle interval in §4. At fixed A, adding `m|h` for `m` coprime to p means

    (4Aa−1)b ≡ a mod A m.

There are exactly `A m ∏_{q|m,q∤2A}(1−1/q)` possible a residues mod `A m`, and each determines b. Thus the main-term proportion for `m|h` is `m^{-1}∏_{q|m,q∤2A}(1−1/q)`. In particular at fixed A the q marks are independent in this model with probabilities

    λ_q(A)=(1−1[q∤2A]/q)/q.

In particular `λ₂(A)=1/2` also for odd A: `4Aa−1` is always odd (Opus R1b O1; no effect on 𝒬 or the upper bound for the squarefree cut).

The formula for `q^e|h` is `λ_q(A) q^{1−e}`. The weight when averaging over A is a constant times `A^{-3}` in (7), or `A^{-1}` in the subrectangle with interval width proportional to `p^b/H` from §4. In either case A digits modulo products of `O_c(l)` primes of 𝒬 are uniform and independent to main-term precision, by summing a monotone power on progressions of modulus `p^{o(1)}` inside `[U,2U)`.

*Precision of this comparison.* Any list of `O(l)` primes of 𝒬, with bounded powers, costs `p^{o(1)}` both in modulus and in number of expanded terms summed over such lists (also allowing a bounded number of possible states per prime). For a required mark at q we may impose any subset of A mod q, e.g. the subset not obstructing a specified r. For each fixed A the progression-count and completion proof of §4.1 works for the combined modulus `A m`, with `A m` possible class pairs instead of A, and the same two short-interval margins; summing over A, residue restrictions and all lists loses only `p^{o(1)}` beyond the extra A cost already allowed in §4.1. The endpoint and model nonzero-mode errors there have power savings too: keep the strict margins on the compact box, and in the interval sandwich the relative padding is power-small. The progression error for averaging A costs `p^{o(1)}/U` relatively to the unrestricted main term. Hence all these comparisons have error smaller than any fixed negative power of L times the unrestricted mass. No independence of the *whole* factorization at the prescribed input is asserted.

*Number of marks and failed exclusions.* Uniformly for fixed A in the model, `∑_{𝒬} λ_q(A)=l+O(log l)` and `∑_{𝒬} λ_q(A)²=o(1/l²)`. The probability of exactly k marks is `L^{−I(c)+o(1)}`: multiply `∏(1−λ_q)` by the kth elementary symmetric function of the odds `λ_q/(1−λ_q)`; this function is `(1+o(1))(∑ λ_q/(1−λ_q))^k/k!` since the relative cost of a repeat in k draws is `o(1)`. Apply Stirling. For a fixed `0<|r|≤B`, conditional on a q-mark in the independent A-digit model, the chance of **not** obstructing r at q is at most `1/2+O(1/q)`. Indeed the quadratic character of `4r² A²−r` sums to −1 over A mod q by counting differences of squares, with at most two zeros, and the mark slightly reweights the zero residue of A. Under this model the marked digits stay independent conditional on the entire marked set. Thus the probability of exactly k marks and a failure of isolation at some r is at most

    L^{−I(c)+o(1)} · 2B · (1/2+O(L^{−10−κ}))^k = o(L^{−I(c)+o(1)})

with a fixed power of L to spare (the saving is `c log 2−κ`).

To transfer these statements one need not compare all digits at once. Sum over the k distinguished marks (each required to pass that r when testing a failure) and impose absence of all other marks by successive even and odd Bonferroni truncations at `J=⌊C l⌋` and `J+1`. The width in the model is bounded by `(∑ 1/q)^{k+J+1}/(k!(J+1)!)` with the sum over 𝒬, after choosing the parities as these two neighboring integers. It is smaller than any prescribed log power with C large in terms of c,κ and that power. This pays for the union over r too. The expansions satisfy the preceding precision comparison. This is the same bounded-list principle as `notes/z84/NONCRT_POINTWISE.md` §9; here we mark the actual level quotient of a signed inverse pair.

*Squarefree cut.* Discard all `q²|h` with `q≤p^ρ` as in §4.1. For `q≤L^{10+κ}` outside 𝒬 the preceding comparison for exactly k marks applies with the additional `q²|h`: in the model the cost at each A is at most `1/q²` times its exact-k mass. For 𝒬 use the following direct estimate. Conditional on exactly k marks at fixed A, a marked q has one more digit with probability `1/q`; the total cost is at most `k/L^{10+κ}`. This comparison uses the same lists with one distinguished index repeated; summing over it costs only `p^{o(1)}`. For unmarked-range primes `q>max 𝒬` through `p^ρ` the unrestricted estimate of §4.1 costs `o(L^{-N})` relatively for any fixed N (the summed main fractions are `≪1/max 𝒬`, and the completion error has power saving). For primes beyond `p^ρ` the divisor estimate of §4.1 saves a power even relative to the thinner shell; the argument only uses `α+β<ρ`. Hence the squarefree cut costs at most `.65+o(1)` of the exact-k mass before removing the negligible failed exclusions. This proves P.

**Sharp transition for this particular choice of blockers (PROVED relative also to Weil's multiplicative character bound for squarefree quartics).** If instead `κ>c log 2`, then among the exact-k rows in (7) *before* imposing (6), the fraction isolated using 𝒬 goes to zero, even on the squarefree-h panel. Indeed, let V be the number of nonzero trials `|r|≤B` surviving the selected marks' discriminant tests. In the independent A-digit model, conditional on any particular k marked primes, the first moment is `(1+O(k/Q₀)) 2B/2^k`, `Q₀=L^{10+κ}`. For two distinct trials r,s, at one marked q their joint survival probability is `1/4+O(q^{-1/2})`: the polynomials `4r² A²−r,4s² A²−s` have simple roots and no common root over the algebraic closure mod q (`q>2B`), and the quadratic character sum of their product has magnitude `≤3√q`. Zero digits and the bias of A cost `O(1/q)`. Thus conditional on the marked set, the relative mean square deviation about `2B/2^k` is `O(2^k/B+k/√Q₀)`. The preceding bounded-list comparison transfers the first two moments with any needed fixed log saving: simply require the k marks to let one or two specified r's survive, and choose the truncation constant before summing over the `O(B²)` choices. This bounds the fraction with `V=0` by `o(1)`; the squarefree restriction retains positive proportion and so cannot reverse this conclusion. This is a threshold for **typical isolation by the designated marks only**, not a no-go using all prime factors or the global sign or selecting a much thinner family.

**Scope.** With c=1 any `κ<log 2` costs no fixed log power. More aggressively one may use `c=4, κ=2.7`, with `I(4)=4 log 4−3<3` so that reciprocal mass still tends to infinity. These are **not** estimates of the mass in `|r|≤B`: on this panel the latter would be an estimate of actual solutions. In particular P makes it unsafe to just assume a continuous law down to a polylogarithmic width.

## 8. Transfer without a leakage hypothesis

**Proposition K (PROVED, elementary).** Use any collection of the signed inverse pairs of §2 on which nonzero integer errors `|r|≤B` are impossible (e.g. §7, or the enlarged isolation rule using (5)). Require `h≥4B`, squarefree, and `B≥1` integral. Group h in dyads `H≤h<2H` with H a power of two, so `H>2B`. Use the *separated* phase

    θ = p/4 + p/(4d) + p/(4g),
    h((p+T)/4−θ) = (2+1/d+1/g)/(16A²) ≤ 1/(6A²).                           (8)

Since T is positive and `j≡−p mod 4`, a central record is exactly `(p+T)/4∈ℤ`; in the absence of one the distance to the nearest integer is ≥`(B+1)/h` by isolation. Thus the following is an actual one-sided test, not a way of paying for a near miss. Set

    ρ=B/(2H),   K=⌈2/ρ⌉,   F(θ)=|K^{-1} ∑_{0≤a<K} e(aθ)|²,
    W_m(θ)=F(θ)^m (1−sin²(πθ)/sin²(πρ)),    m≥2 integral.

Every off-center record has `‖θ‖>ρ` and hence `−16^{-m}≤W_m≤0`: use `F≤(K sin πθ)^{-2}` (absolute value understood) and `K sin(πρ)≥4`. On a central record, `‖θ‖≤1/(6h)` and `K‖θ‖≤(4+B/H)/(6B)≤.75/B`, so `W_m>0`, and `W_m=1−O(m/B²)` for large B. These statements use the non-rounded phase and, for positivity of j at an integer T, positivity of T itself.

**Positive Fourier coefficients.** `W_m` is even of degree ≤`m(K−1)+1`, with nonnegative Fourier coefficients summing to one. For `m=2` write `u(n)=(K−|n|)_+`, `f=(u*u)/K⁴`, the coefficients of `F²`. Those of `W_2` are `f(n)+Δ²f(n)/(2(1−cos(2πρ)))` with centered second difference

    K⁴ Δ² f(n) = u(n+K)+u(n−K)−2u(n).

The difference is negative only for `|n|<2K/3`. There `f(n)≥1/(24K)` by restricting convolution indices to `[n/2−K/6,n/2+K/6]` (at least K/6 integers since K≥8). The negative correction has magnitude at most `1/(K³·8ρ²)≤1/(32K)`. Thus in that interval the coefficients are even `≥1/(96K)`. Higher m follows by convolution with the coefficients of `F^{m−2}`. For the constant coefficient `w_{m,H}(0)` we have

    w_{m,H}(0) ≍ 1/(K√m).                                                   (9)

Here are details. On `‖θ‖≤1/(10K√m)` the sinc quotient gives `F^m≫1` and the sign factor is ≥1/2. For `|θ|≤1/(2K)`, `1−F` is the average of `1−cos(2π(a−b)θ)` over `a,b<K`, so `F≤exp(−c₀ K²θ²)` there with absolute `c₀>0`. For `1/(2K)≤|θ|≤1/K`, `K sin(π|θ|)≥K sin(π/(2K))≥√2`, and beyond that `F≤(2K|θ|)^{-2}` on the remaining half-period. These give the upper bound by integrating `F^m`. To get the lower bound without a negative-tail loss, convolve `W_2` with the coefficients of `F^{m−2}`: just using the single index 0 would lose a K. Instead note for `m≥3` that **each** coefficient of `F^{m−2}` at `|n|≤K/4` is `≫1/(K√m)`. Indeed in its cosine integral the negative region is beyond `1/K`, costing `O(4^{−(m−2)}/(K(m−2)))`, while the small interval gives the stated positive order. For bounded m use convolution directly, keeping the first `m−3` indices within `K/(4m)` of zero (including index zero if this is <1), leaving the last within `K/2`. Sum against the above `1/(96K)` lower bound on `W_2`. This proves (9).

**Exact remaining inequality.** Let `S_m` be the sum of W over §7's full panel and `Z_m` the sum of the constant coefficients. With `S_m=Z_m+Y_m`, the signed term is exactly

    Y_m = 2 Re ∑_H ∑_{1≤ν≤m(K−1)+1} w_{m,H}(ν) e(νp/4)
                       ∑_{panel, H≤h<2H} e(νp/(4d)) e(νp/(4g)).

Here `Z_m=(B/√m) L^{3−I(c)+o(1)}` by P and (9). It is enough to prove `Y_m>−Z_m`, with **no** upper control. At m=2 this suffices at frequencies only `O(H/B)`. At `m=⌈log p⌉` and `κ>1/2` the test is even an equivalence on this panel for large p: the total negative leakage is at most `p·16^{-m}=o(1)` since there are at most `p−1` ordered pairs and no repetitions, and a single central record contributes `1−o(1)`. A zero forces `−p·16^{-m}≤Z_m+Y_m≤0`; any positive count gives `Z_m+Y_m≥1−o(1)`. The equivalent test has cutoff `O(H L/B)`, e.g. `O(H/L^{1.7})` at `c=4, κ=2.7`. It actually tests the central atom; in contrast a positive Fejér peak alone would be consistent with **only** leakage. Thus within this typical-isolation calculation the optimum equivalent-test log saving compatible with a growing reciprocal mass exponent is approached as `c↑c₀`, `κ↑c₀ log 2` from below with `κ<c log 2`, where `c₀>1` solves `I(c₀)=3`: the cutoff exponent saving tends to `c₀ log 2−1`. This optimization concerns the displayed constant-parameter family, not arbitrary panel selection. The gain is logarithmic over resolving individual integer spacings, not over the available analytic estimates, which lose powers. The shorter cutoff does **not** make the panel weights independent of `d,g`: squarefreeness, the exact number of marks and isolation still have to be handled in Y. Nor should one expect a fixed relative margin over `−Z_m` merely because of a single hit. I have no lower bound for this signed sum.

## 9. R1b stress test

`data/z97/lower/filter.txt` tests `B=1,3,8` on the entire height cut with canonical squarefree h and `h≥4B`, not the very narrow asymptotic box of §7. `disc_cent` counts central records surviving isolation by (6) using all odd primes of h. `both_cent` allows either test of (5) as well, separately per r; `isolated` counts all records passing this enlarged isolation. `kernel_sum` uses `W_2` on this enlarged collection. `sum_inv_h` is its reciprocal mass. The integer columns are **CERTIFIED** (Opus R1b §5, independent replay of all 63 rows); kernel and reciprocal sums floating-point diagnostics only. This analogue imposes no exact-k condition or 𝒬 restriction: in the asymptotic regime even nonemptiness of 𝒬 requires `L>(10+κ) l³`, far beyond these inputs.

* A sharp test of actual forcing fails even at width 1: at 3361 there are two raw central records above the height floor on h, **neither** isolated, versus 54 isolated records. At 8813281, width 3, 88138 isolated records, positive reciprocal mass, but again no isolated central one despite six raw. Thus isolation can eliminate the *solutions*, not merely the spurious near misses. No implication of positivity just from many isolated trials.
* The asymmetric sign is useful at actual hits: at 5212561, width 3, (6) retains 0 of 16 central pairs; (5) rescues six, with kernel sum about 5.997. At 9601, width 1, the analogous change is 0 to 2. At width 8 none of the tested rows has an isolated central hit. This refutes no eventual criterion.
* Screens: F1 still empty (121). F2: for 8 the inverse congruences and central j change as in §5; the discriminant becomes `4r(16A²r−1)` with the same generic quadratic character calculation, so the frequency saving alone does **not** distinguish 4. F3: at 4545 width 1, 34 isolated records and zero central; the row at 17401609 is composite as before. F4: includes all 14 (★)-zero primes. Nothing transfers through averaging the input.

Replay (one unsigned-int sieve table of `⌊17401609/4⌋+1` entries, streaming pairs):

    ulimit -v 6000000
    timeout 180 uv run --offline --no-project python -B scripts/z97_lower_filter.py > data/z97/lower/filter.txt

## 10. Exact interpolation even when the nearest error survives

**Proposition E (PROVED relative to §7).** There is another way to avoid *all* off-center leakage, at the price of coefficients depending on A,h. Use the same exact-k squarefree panel **before** imposing isolation. For each A,h let S consist of `1≤s≤h/2` for which at least one of the errors `±s` is not obstructed by the marked primes of h in (6). Do not use knowledge of d or g beyond A,h. Define

    J(A,h)=∑_{s∈S} 1/s.

Then, discarding `o(1)` of the pairs per triple of dyads, we have `J≤L l·2^{-k}`. On **every** pair (even discarded ones, using its own J), a trigonometric polynomial with nonnegative Fourier coefficients summing to one, of degree `≤2h J`, gives exactly 1 at a central hit and exactly 0 otherwise. Its constant coefficient is at least `1/(1+2h J)`.

*Harmonic budget.* For any fixed nonzero integer `|r|≤p`, not just the small trials, the conditional probability of passing all marked primes in the independent-digit model given exactly k marks is `≤(1+o(1))2^{-k}`, uniformly. Indeed the only new issue is primes `q|r`. Their total odds are `O(L/L^{10+κ})` since there are at most `O(L)` distinct such primes. Average each mark probability over the uniform A digit; the odds of a marked q are `w_q=Pr(mark)/Pr(no mark)`. Requiring survival at that q replaces its odds by `w_q·Pr(pass | mark)` in the elementary symmetric polynomial, leaving the prefactor unchanged. The new sum of odds is at most `(1/2+o(1/l))∑w_q` by the character calculation of §7, bounding the conditional survival probability by one at the exceptional primes. Bound the new kth elementary symmetric function from above by the kth power sum-of-odds bound divided by k!, and use the no-repeat estimate of §7 in the denominator. This proves the probability assertion. The same bounded-list transfer applies with log-power savings uniformly per r, since r enters only via allowed residue sets for A. Summing the errors with weights `1/|r|` costs only `O(L)`; enlarge the s range to `1≤s≤p` for this upper bound. The squarefree cut retains positive proportion by §7, so the mean of J is `O(L·2^{-k})`. Apply Markov. This step averages only over inverse pairs at the fixed input.

*Exact test.* For `s∈S` choose n the nearest integer to `h/(2s)` and `z=cos(2π n s/h)`. Then `|ns/h−1/2|≤s/(2h)≤1/4`, hence `z≤0`. The factor

    (cos(2π n t)−z)/(1−z)

has nonnegative Fourier coefficients totaling one, degree `n≤h/s`, and vanishes at both `±s/h`. Multiply over S (empty product one) and square. By Cauchy the constant term of the square is at least the reciprocal of the number of frequencies of the product, hence the stated bound. Evaluate at the **exact** `t=(p+T)/4 = p/4+(d+g+2)/(16A²h)`; the nearest displacement is some `r/h`, and if not zero then `|r|∈S` by (5), even at a tie. This proves E. Considering the empty product does not presume such panels exist.

In particular at `c=4` the typical degree is at most `2h L^{1−4 log 2+o(1)}`, with no sign ambiguity or assumption that **all** the near errors are killed. On these retained rows one can replace the kernel in §8 by this polynomial, obtaining the actual count and again needing the signed nonconstant contribution strictly above minus its constant term. Unlike K this does **not** give common coefficients per dyad or a separated reciprocal phase independent of h. The shortening by itself therefore does not imply a corresponding saving on the analytic remainder. The finite examples of lost hits in §9 motivate retaining small surviving s rather than imposing a rigid gap. No estimate here forces even one actual solution.

## 11. R1c: group by a common divisor, not by the obstructing primes

Take `p≥17` prime, `p≡1 mod 4`, not necessarily in 𝔐. There is a power-scale alternative. It avoids both possible losses in §§7–10: the close errors are separated **on the support of the actual arithmetic weights**, and no central hit needs to be discarded. The tradeoff is that now even counting the support is hard. There is no reason to carry over P's lower mass.

**Grouping lemma (PROVED, elementary).** Allow all positive inverse pairs `dg≡1 mod p, d,g≡−1 mod 4`, not just `d,g<p`, and do not impose a sign. Let `x=(d+1)/4, y=(g+1)/4`. As in §2 let `C=(dg−1)/(4p)`, `T=(x+y)/C`. For *each* common divisor `M|x,y` write

    x=M a,      y=M b,      C=M n,      4Mab−a−b=pn.                      (10)

Here `p∤M` is required and will be imposed throughout; (10) follows from `pC=4xy−x−y`. For `t=(p+T)/4` we have `nt=Mab` exactly. Consequently either `t∈ℤ` or `‖t‖≥1/n`, **without** squarefreeness, a probabilistic conditioning assumption, or a typical-spacing assertion.

At `t∈ℤ` suppose `M₀=gcd(x,y)` is prime to p. Write `a₀=x/M₀,b₀=y/M₀,n₀=C/M₀`. Then `(n₀,a₀b₀)=1` by (10), whence `n₀|M₀`. Thus the largest common divisor satisfies `M₀≥√C`. This is why a cut *from below* on the common divisor can keep the central hits. More generally, without a restriction on `M₀`, at an integer t we still have `C|xy` and `C|x+y`. Write `C=s²v` with v squarefree; then `sv|x,y` and `u=x/(sv), w=y/(sv), c=s` give

    p+j=4vuw,      u+w=cj,      j=T>0.                                     (11)

Indeed `j=(x+y)/C`; the sign `χ_p(d)=−1` follows as in §2 since `d=4ucv−1` and `d|cp+u`. These are actual positive denominators by §2. Conversely from any (11) in positive integers (v need not now be squarefree),

    d=4ucv−1,  g=4wcv−1,  C=c²v,  M=cv,  n=c

satisfy (10) with t integral. To see `p∤M`, `p∤v` is automatic since otherwise the three ES denominators would all be divisible by p; if `p|c` then `u+w≥p j`, yet `p=4vuw−j≥2vuw` because `j≤u+w≤2uw`. Thus `u+w≤uw+1≤p/2+1<p`. In particular `c≤p`. The large common divisor is explicit on these hits; we do **not** insist on computing a gcd or knowing the hit's decomposition in order to choose a weight.

### 11.1. A lossless three-chart test for full Type II

Take `P=⌊p^{1/3}⌋`. Orient a solution (11) so `u≤w`. Then

    (uv) c j = uv(u+w) ≤ 2vuw ≤ p.

Hence one of `j,uv,c` is ≤P. These are familiar divisor charts (`Z57_BFII.md` Lemma 1.1); the point here is how to perform the last one using common grouped frequencies.

* J: For `j≤P, j≡−p mod 4` put `X=(p+j)/4`. Test for a divisor `z|X²` with `z≡−X mod j`. Necessity: `z=v u²`; sufficiency: write `z/X=u/w` in lowest terms, so `uw|X` (using also `X²/z∈ℤ`). Since `(X,j)=1`, `j|u+w`. Set `v=X/(uw), c=(u+w)/j`.
* U: For `m≤P`, `u|m`, test for a divisor `d|p+4um` with `d≡−1 mod 4m`. This is (11) with `m=uv`: `c=(d+1)/(4m), w=(cp+u)/d` since `4m(cp+u)≡p+4mu mod d`. The U test is symmetric in the choice of orientation of (11), so `wv≤P` also suffices. J and U both have exact finite additive Fourier tests of length ≤4P, by ordinary orthogonality. They require the actual divisors.
* G: For `c≤P`, the pair above lies in `3≤d,g≤4pP`, `M≤2p` since `cv≤(u+w)v≤2uvw≤p` (the looser cutoff is harmless). Use the rectangles below. G may also capture hits of larger c. A G hit **always** gives (11).

Partition each axis into integer intervals `D≤d≤1.01D` starting at D=3 and starting each next interval at the next unused integer, clipping at `4pP`; similarly for g with lower bound G₀. On a given rectangle put

    Q=max(1,(D G₀−1)/(4p)),   H=⌊(33/32) min(P,√Q)⌋.

Sum over **all** `M≤2p`, `p∤M`, `M≥max(√Q,Q/P)`, and all `d,g` in that rectangle in the single class `−1 mod 4M` on both axes with `dg≡1 mod p`. Call this a record, keeping the M multiplicity. On such a pair `Q≤C≤(33/32)Q` by `D G₀≥9`, so `1≤n=C/M≤H`. No true `c≤P` hit is lost: `M=cv≥√C` and `M=C/c≥C/P`. This use of `C` inequalities does not couple the two interval weights once the rectangle and M are fixed.

### 11.2. A signed lower bound with controlled loss

Use the separated θ of (8) and the **same H for the entire rectangle**, including all M. Then

    0<t−θ=(2+1/d+1/g)/(16C) ≤ 1/(6Q) ≤ 11/(64H).

Thus on an exact hit `H‖θ‖≤11/64` and at every non-hit `H‖θ‖≥53/64`, by (10). With

    F(θ)=|(2H)^{-1} ∑_{0≤k<2H} e(kθ)|²,

we have `F≥3/5` on the former, `F≤1/10` on the latter. For the lower bound use `sin z/z≥1−z²/6` for `0≤z≤11π/32`, then square. For the upper use `|sin(πθ)|≥2‖θ‖` to get `(16/53)²`. This covers H=1 too, when there cannot be a non-hit. The cut is arithmetic, not an expectation that small errors remain rare after reweighting.

Let `N_G` count central G records, with multiplicities, and for positive integer R put

    S_R=−∑_{G records} χ_p(d) F(θ)^R,    N=#G records.

**Theorem G (PROVED, elementary).** At the prescribed prime,

    (3/5)^R N_G − 10^{−R} N ≤ S_R ≤ N_G + 10^{−R} N.                      (12)

The sign on the central records is crucial for the first inequality. With `R=⌈8 log p⌉` and `N≤2p(4pP)²≤32p^{11/3}`, (12) proves

    N_G>0   iff   2^R S_R>1/2                                             (13)

for p≥17: the total scaled leakage is `≤32p^{11/3} 5^{−R}<1/2`, and one hit contributes `≥(6/5)^R`. Thus J or U or (13) is **equivalent** to full Type II, without a prescribed-prime exception, and it suffices to prove a one-sided inequality only when both J,U fail. This is not a guarantee of any positive count. The interest in the signed version is that the dual no longer needs the ordinary Kloosterman sum and there are no row-dependent interpolation coefficients. No claim on complexity: these are cutoff lengths in the displayed characters, not the number of records, divisors, or complete sums.

### 11.3. What to lower-bound at the prescribed prime

The separation is useful because the **exact dual** is now a sum of explicitly signed square roots, not an arbitrary-coefficient Kloosterman discrepancy. On each rectangle let `w(k)` be the probability coefficients of the R-fold convolution of `(2H−|k|)_+/(2H)²`, supported on `|k|≤R(2H−1)`. For one admissible M, put

    A_k(r) = p^{-1} ∑_{d in first interval, d≡−1 mod 4M} e(kp/(4d) − rd/p)

and similarly `B_k(s)` for g. Then the contribution to `S_R` is exactly

    −√p ∑_k w(k) e(kp/4) ∑_{r,s mod p} A_k(r) B_k(s) L_p(r,s),
    L_p(r,s) = χ_p(s)∑_{z²=4rs mod p} e(z/p)    if s≠0,
               χ_p(r)                           if s=0.                       (14)

Indeed invert the two additive Fourier transforms on residue classes (sum all lifts first). On `dg=1 mod p` the complete sum is the Salié sum `∑_{x≠0}χ_p(x)e((rx+s/x)/p)`; use its classical evaluation at `p=1 mod 4` and Gauss at `s=0` (`Z60_DYNAMICS.md` §4). Thus after grouping, even very close *nonzero* errors have been handled uniformly; (13) requires this **signed** sum above `2^{−R−1}`, with no upper bound, not a preservation of spacing in some independent model. It has no zero-frequency `(r,s)=(0,0)` main term. I cannot control its sign. The power shortening from the generic C-sized grid to `O(p^{1/3} log p)` does not put (14) within reach of termwise complete-sum estimates.

**A sharper falsifiable sufficient inequality.** Let `T₁=∑ F(θ)` over the same G records, with no character. Then

    (9/10)N_G ≥ S₂ − T₁/10.                                                  (15)

On off-center records `F²≤F/10`; on a hit `F²−F/10≤9/10`. So strict positivity of (15)'s right side suffices with angular frequencies `≤4H−2≤4⌊33P/32⌋−2`, still retaining the sign in (14) on the first term. The second term has the same transform with ordinary Kloosterman in place of Salié and no minus sign. A direct positive-part test charging `N/10` against `S₁` instead loses even when the off-center mass is actually tiny. For instance at 3361 that cruder bound is negative. This is a fixed-p comparison, not a bound for one column inferred from its marginal distribution.

### 11.4. Hostile subtest and replay

Test also the **open rectangles** left by J and U, retaining only groups satisfying

    p min(D+G₀+2, M(D+1), M(G₀+1)) ≥ (P+1)(D G₀−1).                         (16)

If J,U both fail, the recovered true record with `M=cv` has `j,uv,wv≥P+1`, and these three quantities equal `p(d+g+2), pM(d+1), pM(g+1)` respectively divided by `dg−1`. Each ratio is decreasing in each coordinate; thus (16) preserves the equivalence conditional on those failures, with the same separable weights. This is a stress test of whether the signed lower bound is just paying for easy solutions.

`data/z97/lower/group.txt` (CERTIFIED integer columns by independent Opus replay, R1c §6; kernel values floating diagnostics) shows:

* On all 17 rows tested the unrestricted right side of (15) is positive. But **every** row also has J or U, so none demonstrates a rescue in the event of joint failure. In particular at the (★)-zero `p=577` the height cut from §§1–10 misses, whereas the new G test has 14 central records. The record count includes both order and M multiplicity.
* At `p=23041` (`361 mod 840`, a 𝔊*-zero), J and U succeed already at `j=11,m=1`, and unrestricted G has 28 central records. The open test (16) has four records and **no** central record, and `S₂−T₁/10≈−1.52·10^{-4}` there. At the (★)-zero `23929` (`409 mod 840`, outside 𝔐) again four open records and none central. Thus the unconditional positive-source conjecture on all nonempty open panels fails even inside the hard classes. At 3361, U fails, J succeeds, but two open records are central. The screening question is genuinely conditional on excluding **both** other exits, not just applying (16).
* F1: central records force `Jacobi(p,d)=−1`; there are none at odd squares. Formula (14) also needs the nonprincipal prime character. F2: the periods and the divisibility of `p+j` are numerator-four conditions; a numerator-eight test has different periods and j residue, and (12) gives no positive source uniform in the numerator. In particular 17,131,241 do not license such a transfer. F3: no prime-dual inference from any composite row. F4: includes the seven listed (★)-zero primes through 102001, the boundary example 4201 and the controls in §5. No contradiction with the larger censuses; no asymptotic inference from the panel.

Replay:

    ulimit -v 6000000
    timeout 60 uv run --offline --no-project python -B scripts/z97_lower_group.py > data/z97/lower/group.txt

For efficient finite enumeration the code uses `n≤33P/32, M≥32n/33` (from `C≤33Q/32≤33M²/32`) and `pn≥2Mab` from (10), so `a≤√(33p/64)` in the `a≤b` orientation. For each n,a it factors `pn+a` for possible d, restores both orders, and cross-checks the records directly by inverse congruences for the tested `p≤577`. The `hopen` column counts central records in (16), `Lopen` is the right side of (15) there. The code also checks the Salié/Gauss evaluation at p=17,41 numerically; Opus R1c R2 covers (14) end to end. Separately, Opus R1c §5 reports no joint J,U failure among the 928777 primes `p≡1 mod 4` in `[17,3·10⁷]` (EVIDENCE, reviewer scan only): the conditional branch was not exercised there. No replay of a generic bound for the signed dual is implied.

**Remaining gap.** Forcing through these short frequencies needs a lower bound for (14) conditional on the actual simultaneous J,U failures. The natural next experiment is to exploit those failures in (10), rather than treating (16) as their replacement: for `n≤H`, a near error `r=Mab−n(p+j)/4` also satisfies `a+b=nj+4r`, coupling a shifted J input to a factorization. It is not permissible to round that factorization or to assume a missing small-modulus divisor at `r=0` controls its shift.

## 12. R2a: try to pay from a nonzero error

**Trial.** Instead of replacing simultaneous failures by the size cut (16), try to force an actual exit from the *same* signed record, using either J, U, or a new denominator. With `M₀=gcd(x,y)` put `a=x/M₀,b=y/M₀`, `n₀=C/M₀` when `p∤M₀`. Here we may also begin with any positive primitive row of the following shape. Write `c=gcd(n₀,M₀), n₀=ck, M₀=cv`. Then

    4vab=kp+j′,    a+b=cj′,    (a,b)=(k,vab)=1,    d=4cva−1.               (17)

Indeed `n₀` is coprime to ab by (10) and `c|a+b`. Here `t=vab/k`; the reduced denominator k is the **actual defect**, not its centered residue. This is the Type II equation at kp, *not* at p (`Z59_CONV2.md` §4 explains the issue with scaling). A negative sign at d is equivalent to `(k/d)=1` by Jacobi: `d|ckp+a` and `(-ca/d)=−1`. Thus each of the following tests can be made on rows even before imposing negativity. They do not use average p or pool private primes.

### 12.1. Genuine payments and their conditioning

**Elementary.** For `k∈{2,4}`, `j′=kz` with z integral since `k|4`. A signed row with `a=1` gives a positive (★) witness at p. Put

    u=4v/k,    w=z,    v₁=ck/4.

At k=2, v is odd and `(2/d)=1` requires `2|c` since `d=4cv−1`; at k=4 integrality is automatic. Now `b=ckz−1` and `p=(4cv−1)z−u`, so `p=4v₁uw−u−w`. In particular simultaneous J,U failure forces **both** `u+z>P` and `cv>P` for every such signed row, and if even one exists ES is paid. This particular route is not an independent positive source: the identity reads backwards on a witness with the indicated coprimalities. Do not count the common representation at kp as evidence for one at p.

**A Type I escape at k=3.** At `j′=1` put `X=vab=(kp+1)/4`. If `k|a+b` then

    4/p=1/(p X)+1/(a v ((a+b)/k))+1/(b v ((a+b)/k)).

At k=3 every negative row of (17) **with j′=1** satisfies this hypothesis: `(3/d)=1` and `d≡3 mod 4` imply `d≡−1 mod 3`, hence `3|c` since `3∤va`. This is a true integral payment, but no new universality assertion: it falls inside the known B test (`notes/z91/HEIGHT.md` §8); e.g. if `B=(3p+1)/4` is prime in the hard classes, all divisors are 1 mod 3 and the required sum cannot occur. There is no reason from just the sign for a general k to divide a+b.

### 12.2. Non-native collision using the same d

Can a noncentral row with `a>1` still pay by retaining the p-denominator indexed by d? By `Z57_BFII.md` Lemma 1.1 we need positive `U,V,C₁` with

    U V C₁=cva,    U/C₁≡a/(ck) mod d.                                    (18)

This produces `W=(C₁p+U)/d` and (11) with letters `U,W,V,C₁`. In particular if `UV≤P` this contradicts U failure, and if `(U+W)/C₁≤P` it contradicts J failure. The identity `Uck=aC₁` is impossible for k>1: `(a,ck)=1` by (17), so `a|U, ck|C₁`, forcing `k|v`. Thus a genuine collision has nonzero winding.

**An adjacent-shift calculation (PROVED, elementary).** For k=4 the target in (18) is `v a² mod d` since `4cva≡1`. In the first positive winding `U=v a² C₁−d`, requiring the smallest positive remainder `a C₁−4c=1` gives

    C₁=(4c+1)/a,    U=va+1,    V=cva/(U C₁).

For `a>1` these are integral **if and only if** `v=1, c=(a²−1)/4, a≡1 mod 4`. Indeed `C₁|va` since it is coprime to c. Also `va+1|c`, so `a C₁≡1 mod va+1`, giving `C₁≡−v mod va+1`. The only candidate is `C₁=va+1−v>va/2`, which divides va only if `v=1`. This gives the asserted c, and `V=(a−1)/4` settles integrality and the converse.

Concretely the original row has `b=(a²−1)z−a`, `j′=4z`, giving

    p=(a³−a−1)z−a².

The new (11) letters are `U=a+1, W=az−1, C₁=a, V=(a−1)/4` and **the paying window is `j=z+1`**, not z. The identity gives ES on this family for every integer `a>1, a≡1 mod 4, z≥1`, regardless of primality, using the denominators of §2. The source is primitive as in (17) iff `(a,z)=1`, since `(a,4c)=1` and ab is odd. For p prime, joint J,U failure would force `z+1>P` and `(a²−1)/4>P`. No novelty claim for this parametric family: fixed a gives a single ordinary Type II progression. The attempted application to the open signed mass fails for a stronger reason. The source row has `C=c² k v`, `M₀=cv` and hence `C/M₀²=4`, whereas any rectangle record in §11 has `C/M²≤33/32` and `M≤M₀`. This particular adjacent-shift rescue can **never** come from those grouped off-center records.

### 12.3. Growing winding repairs the support problem

**Positive transfer (PROVED, elementary).** Still take k=4. In `U=va² C₁−t₀ d` let `E=a C₁−4c t₀>0` and `t₀≥1`. This gives the necessary bound

    v < t₀(1+1/E).

Indeed `U=vaE+t₀` and `C₁|cva` imply `D=vaE/C₁` is integral. From `UV C₁=cva` obtain `va²=D+4t₀ V U`, or `va B=D+4t₀² V` with `B=a−4t₀ V E>0`. Since `D|vaE`, also `D|4t₀² V E`. Thus `va≤va B≤4t₀²V(E+1)<a t₀(1+1/E)`. This explains why bounded positive windings of this kind miss large v.

Take instead `t₀=v, E=1`. For **arbitrary** positive v, V and z put

    a=4vV+1,  c=(a²−1)/(4v),  b=4cz−a,  d=a³−a−1,
    p=d z−v a².

Then b and p are positive and `4vab=4p+4z`. There is an **actual** payment

    C₁=a,   U=v(a+1),   W=az−v,   V=(a−1)/(4v),   j=z+v.

Indeed `U+W=aj`, `4UVW=p+j`, and `4U V C₁−1=d`. This uses the same d even though the window has shifted by v. It proves ES on the displayed integer family, regardless of primality, using §2. The source is primitive as in (17) iff v is odd and `(a,z)=1`: a,b are odd and `(a,4c)=1`, so `(a,b)=(a,z)`. Neither condition is needed for the payment. For a prime, if the original J and U both fail, the payment still works, necessarily with `z+v>P` and `UV=(a²−1)/4>P`. No priority or coverage claim for the family; the identity can also be found by prescribing the output letters.

Unlike §12.2 the source is compatible with **all the size cuts** of the open test. For instance let `V=1`, `v→∞` through `1 mod 4`, `z=a²+1`. Then `p≡1 mod 4`, `p∼a⁵`, `P∼a^{5/3}`, `(a,b)=1`, `vab` odd. The noncentral record has `M=cv`, `n=4c=4(a+1)`, `C=Mn`, `g=4Mb−1`; `n≤P` and `M≥n` eventually, `d,g≤4pP`. Its three unrounded ratios in (16) are `z, va/4, vb/4`, all greater than `P+1`, and the two *paying* short-chart parameters `z+v, UV` are also larger than P. The source sign is negative by the k=4 calculation (Jacobi even at composite p). The full unrounded inequalities hold for `v≥1025` on this progression (`a≥4101`, p already of order `10¹⁸`): the binding comparison is `va/4=a(a−1)/16>a^{5/3}+2>P+1`, verified by cubing at 4101 then dividing through by `a^{5/3}` for monotonicity. Opus R2 §5 reports a prime member at `v=69` (`p=1630787653849`, EVIDENCE, below this threshold). This illustrates the inequalities, not any joint failures on this sequence. The actual error is at a quarter of a turn, not arbitrarily small: the denominator of t is 4. Thus a direct payment need not come from the large Fejér peak of the source record.

**Screens and gap.** F1 still excludes negative d at odd squares. F2 the defect-k arithmetic and `4cva−1` are for numerator 4; no transfer to 8. F3 the displayed identities give solutions without prime assumptions when their positive integer hypotheses hold; no coverage of all composites. F4 the joint branch is not exercised by the reviewed finite range, and no new scan was made. These exact payments leave the issue of forcing a row; in particular I have no strict lower bound under joint failure. A remaining direction is to force a supply in (17) admitting more general windings of (18), beyond the special E=1 family. At present no reason is known why even one such source must exist at a prescribed surviving prime.

## 13. R2b: does the unrestricted winding have a source?

**A quantitative reason to switch constructions (PROVED, elementary + divisor bound).** Let `X<p≤2X`, with J and U both failing at §11's cut. Count p having *any* successful collision (18) from a primitive row (17) with `a>1` and `2≤k≤K`, with no restriction on winding or location of the source. For `2≤K≤X` their number is

    ≪_ε X^{8/9+ε} K^{4/3}.                                                  (19)

In particular forcing such a source with `K=X^η`, `0<η<1/12`, would itself imply a power saving for **joint J,U failure**, not just for ES failure. This does not refute that possibility: the intersection might even be empty. It is not a bound for joint failure unless such a forcing step is actually proved. The point is to test how much breadth is bought by opening up all windings of §12.3, not to assert failure of ES by a density argument.

*Proof.* Write `m=acv=U C₁ V` and `d=4m−1`. A payment (18) gives `W=(C₁p+U)/d` and `j=(U+W)/C₁`. By J and U failure, `j, UV, WV > P`. Since `4UVW=p+j` and `j≤U+W≤2UVW`, we have `UVW≤p/2`. Moreover `C₁=(U+W)/j≤p/(P+1)²` because `U,W≤p/(2(P+1))`. Thus

    X^{1/3}<m≪X^{4/3}.                                                       (20)

Fix k and take `Y≤m<2Y`. Spread the prime factors of m with multiplicity over a 3-by-3 array of positive integers, with row products `a,c,v` and column products `U,C₁,V` (for each prime match the two lists of its copies in any order). Give the rows exponents `+1,−1,0` and columns `−1,+1,0`. Let `B_i` be the product of entries whose exponents add to i. Then `∏_{i=−2}^2 B_i=m`, and

    a C₁/(c U) = ∏ B_i^i,    B₂² B₁ ≡ k B_{−2}² B_{−1} mod d.

The congruence is not equality by §12.2. Therefore some `B_s≫(Y/k)^{1/3}`. Fix its index s and the other four products; there are `≪_ε Y^{2/3+ε} k^{1/3}` possibilities by their product bound. Modulo d substitute `B_s=(4∏_{i≠s}B_i)^{-1}`. Hence d divides the cleared numerator of

    4^{-s} ∏_{i≠s} B_i^{i−s} − k.                                           (21)

This numerator has size `X^{O(1)}`. Crucially it is **nonzero**. Otherwise `a C₁/(c U)= k (4m)^s` over the rationals. For s=0 this is §12.2's impossible equality. For s≥1, `a C₁=4m k c U (4m)^{s−1}` implies `C₁` is divisible by `4k c²v U` and so `a=m/(cv)` is divisible by k, impossible. For s≤−1, `kU=4v a² C₁ (4m)^{−s−1}`; `(va,k)=1` gives `v a²|U|cva`, so `a|c`, impossible because `a>1` and `(a,c)=1`. Here a unit source could escape the argument: for a=1 even the s≤−2 identity is not excluded by this step. The bound (19) assumes a>1.

The divisor bound on (21) gives `X^{o(1)}` choices of d, hence of m, then another such factor for all factorizations. For each fixed label, `p≡−U/C₁ mod d` costs at most `O(1+X/Y)` integers. By (20), both `Y^{2/3}` and `X/Y^{1/3}` are `≪X^{8/9}`; sum dyads and k to obtain (19).

**Unit escape.** The s=−1 rational identity with a=1 says `kU=4v C₁`. These are not new independent trials: every primitive payment with `(U,C₁)=1` can be presented this way by taking `g=(U,4)`, `a=1`, `v=U/g`, `k=4C₁/g`, `c=g C₁ V`. Indeed `kp+4v=g^{-1}4d W` and `b=(ckp+1)/d` is integral since `ckU/C₁=4c v=d+1`, giving `ckp≡−1 mod d`. Thus `b` is positive, `4cvb−1−b=ckp`, and `(k,vb)=1` by the chosen g and the last identity. This also covers `k=1`, when it is no defect. Consequently a proof using the exceptional rational identity on unit rows needs actual control of a family that already contains the desired payments, not just a count of rows with a negative symbol.

## 14. Constructive pivot: try the first positive Type I crossing

Instead of correcting a Type II fraction at the same period, construct two p-free denominators at a time. For a hard prime p, choose an integer k≥1 and `S=p+k`. Take the **largest** nonnegative B of the parity of S with `B²<k S`. Then

    x=(S−B)/2,  y=(S+B)/2,  F=4xy−p(x+y)=kS−B² ∈ (0,4B+4].

Thus the third denominator would be `p x y/F`. Work only with `p∤F`. The following is an exact payment test:

    F|S  and  S/F≡3 mod 4.                                                   (20a)

Indeed `F|xy` implies `F|S` by the displayed identity, and if `F|S` then `xy/F=(1+p(S/F))/4`. At a payment x and y are prime to p because `4xy≡F mod p`. This approach seeks Type I, not an interpolation of the errors at kp. It is related to the quadratic slice in `WINDMILL_REDUCTION.md` §6 by `(4x−p)(4y−p)=p²+4F`; the novelty sought was the *selection rule*, not this factorization.

**Sign and parity (PROVED, elementary).** Every payment has `(F/p)=−1`. Conversely for `4∤F`, just `F|S` and `(F/p)=−1` suffice. Here is a check valid for every B giving F positive, not only the first crossing. Put `q=4x−p` and `F=2^e D`, D odd. Then `q>0`, `q≡3 mod 4`, `gcd(q,F)=1` and `(-F/q)=1` from the factorization. If `F|S`, each odd prime of D divides B and S and hence x, so reciprocity gives `(D/q)=(p/D)=(D/p)`. Therefore `(F/p)=−(2/q)^e` since `p≡1 mod 8`. For odd F, `4xy=F+pS` gives (20a) automatically when `F|S`. For even F at a payment, S is even and `F|xy`, so both x,y are even and `(2/q)=1`. Finally if e=1 and the sign is negative then `(2/q)=1`, x and y are even, giving `F|xy` because D already divides xy.

**Sharp failed trial.** Minimize the *negative-symbol* F among first crossings `1≤k<p`. Does a minimizer pay, perhaps after rechoosing the pair with the very same F? No, even on a hard U failure. At `p=3361` (§11.4), `k=182, B=803` gives `S=3543, F=17, S mod F=7`. In the whole range `1≤F≤17` the nonresidues modulo p are just `11,13,17`. The possible smaller factors `q≡3 mod 4` of `p²+4F` are respectively `{3,15}`, `{11}`, `{3,39,163,2119}`. Only the last q at F=17 gives `S=(q+(p²+4F)/q+2p)/4<2p` (the cut `k<p`). Dropping that cut actually **repairs** this example: `q=39` gives `S=74103=17·4359`, satisfying (20a). But the repair fails at the hard J failure `p=2521`. The minimum with `1≤k<p` is `F=19` at `k=460,B=1171`. Even without the k cut the only smaller factors `q≡3 mod 4` at this F are `7,1099`; both yield `S≡17 mod 19`. Thus going to all orientations at the minimum does not always pay. Returning to 3361, at a later actual first crossing `k=3184, B=4565, F=55` one has `S=6545=119F`, so `(x,y)=(990,5555)` and (20a) pays. This is a falsifier, not a census or a new family. J succeeds at 3361 and U at 2521, so this is not a refutation conditional on simultaneous J,U failure.

Two-example replay (CERTIFIED for the 3361/2521 calculations, exact Python and independent Opus replay, R2b §4):

    ulimit -v 6000000
    timeout 10 uv run --offline --no-project python -B - <<'PY'
    from math import isqrt
    p = 3361
    for F in range(1,18):
        if pow(F,(p-1)//2,p) != p-1: continue
        N = p*p+4*F
        for q in range(3,isqrt(N)+1,4):
            if N%q: continue
            S = (q+N//q+2*p)//4
            print(F,q,S,S%F)
    for k in (182,3184):
        S=p+k; B=isqrt(k*S-1); B-=(S-B)%2; F=k*S-B*B
        print(k,S,B,F,divmod(S,F))
    p=2521; N=p*p+4*19
    rows=[]
    for k in range(1,p):
        S=p+k; B=isqrt(k*S-1); B-=(S-B)%2; F=k*S-B*B
        if pow(F,(p-1)//2,p)==p-1: rows.append((F,k,B))
    print(min(rows))
    for q in range(3,isqrt(N)+1,4):
        if N%q==0: print(q,((q+N//q+2*p)//4)%19)
    PY

**Screens and status.** §13 uses no averaging to infer a solution at one p; its dyadic upper bound only assesses a proposed method. §14 uses negative Jacobi sign, impossible at an odd square, and (20a) uses the exact numerator 4 (an 8 version would require `1+p(S/F)≡0 mod 8` and a different crossing). No composite or restricted-zero coverage is asserted. The real gap here is the divisibility of S, not detecting a sign change of F. I do not have a route from the two absences to either type of payment.
