## §0
Result: Both integer error shells at B=p^b (2/3<b<1) have ≫_b B log³p distinct signed inverse pairs at every large hard prime, not a result at error zero. Label: PROVED rel. Weil, Salié, Selberg and elementary divisor bounds (internal)
Scope: Pointwise auxiliary count, not a lower bound for ES or (★).
Review: none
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

**Central atom (elementary).** `r_j=0` gives a positive integral ES solution. Indeed `h|ab` and `h|a+b`, so writing `h=s²v` with v squarefree, `sv|gcd(a,b)` (at every prime, the smaller valuation is at least half the valuation in h). Put `u=a/(sv), w=b/(sv), c=As`. Then `4vuw=p+j` and `u+w=cj`. Thus `4cuvw=u+w+cp`, giving the denominators `vuw, ucvp, wcvp`. Conversely the primitive Type II equations `p=4vuw−(u+w)/c` with v here allowed arbitrary give `d=4ucv−1, g=4wcv−1`, `C=c²v` and a zero at A=c whenever both factors are <p. The sign follows from `d|cp+u` and `(-uc/d)=−1` (Jacobi: every odd prime of uc has symbol +1 against d by reciprocity and `d≡−1 mod 4uc`; if uc even then `d≡7 mod 8`). Hence `(d/p)=(p/d)=−1`. This is a subfamily via the height condition; it need not exhaust Type II. The test allows more than (★): `C|((d+1)/4)²` is enough, not `C|(d+1)/4`. In fact given the inverse pair this square divisibility is equivalent to `T` integral **with `T≡−p mod 4`** because `(d+1)(g+1)=4Cp+d+g+2`, and `d(d+1)(g+1)=(d+1)²+4Cp(d+1)≡(d+1)² mod 16C` with d a unit there.

The multiplicity over A is intentional: for fixed d,g, `A|gcd((d+1)/4,(g+1)/4)` and `A²|C`. All these rows enter the central atom together. The noncentral rows have different integer spacings. One-sided idea: can the same-prime costs at small nonzero r be charged to the central atom? For these rows we have the exact factorization

    (jd−p)(jg−p)=(p+j)²−16A²pj r_j.                             (2)

The r=0 argument does not use rounding; nonzero r do not count as solutions.

## 3. First pointwise estimate

**Proposition (relative to classical Weil and Salié bounds and Erdős–Turán).** Fix positive α,δ,β such that

    3δ + 3α + 2β < 1/2.

Let `D=p^{1−δ}`, `A∈[p^α,2p^α]` integral. Restrict `D<d,g≤2D` with all conditions of §2. For every interval I on the unit circle of length ≥`p^{−β}` the number with `(T+p)/4 mod 1` in I is

    (1+o(1)) |I| D²/(32 p A³),

uniformly in A,I. In particular we count actual signed divisors of `4Cp+1` in `−1 mod 4A` with **the extra full A digit** `A²|C`, and with prescribed shrinking error in the central test. But `h ≍ p^{1−2δ−2α}`: taking the interval about 0 still leaves an unbounded range of r.

*Proof.* The a,b intervals each have length `L=D/(4A)` before endpoint rounding. Write `A|a+b` by the normalized Fourier sum of `e(t(a+b)/A)` for `0≤t<A`, where `e(z)=exp(2πiz)`. Replace `(T+p)/4` by `p/4+p/(4d)+p/(4g)`; the uniform error is `O(p/D²)=o(p^{−β})`, so sandwich I by intervals with that much padding/erosion. Use completion separately on the a and b intervals modulo p. For either letter the normalized discrete Fourier ℓ¹ norm of the indicator times

    e(t a/A + k p/(4(4Aa−1)))

is `≪ log p + √(1+k p/D)` for integer k≥0. Indeed within `O((1+k p/D)/L)` of the linear frequency t/A on the circle, use Cauchy and Parseval (at most `O(1+p(1+k p/D)/L)` frequencies, squared norm `O(L/p)`). Else the derivative is monotone and stays away from integers by at least half that distance; the first derivative test followed by harmonic summation gives the log. This is uniform in t.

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
|F4 restricted zeros|All 14 listed (★) failures tested, plus `17401609,193,2521,3361`; no new ES failure. A central witness escapes (★) at 13 of the listed 14. The other restricted tests (e.g. 𝔊*) are not necessary for the central witness.|

**Replay (single lane, exact integer code; no independent check).** From the root:

    ulimit -v 6000000
    timeout 150 uv run --offline --no-project python -B scripts/z97_lower.py > data/z97/lower/panel.txt

`raw` omits central multiplicities; `central` includes them; shell columns sum both signs, excluding zero. `distinct_broad` retains only the largest admissible A on each pair at width `⌊p^.75⌋`: this gives the smallest absolute r and counts the union, not the possibly smaller squarefree-h subfamily of §4.1. For general numerator `m=4,8` use `x=(d+1)/m, y=(g+1)/m, C=(dg−1)/(mp)`, and `R=xy mod C` centered; then `j=(x+y−mR)/C` and `r=R/A²`. Swapping d,g preserves `Jacobi(p,d)` since the factors have the same residue mod 4 and are reciprocal mod the odd input. The code checks the raw zero-error count against a separate direct Type II parameter loop for `n=1 mod 4, 5≤n<400` and verifies (2) on all retained records. Only the finite arithmetic is tested.

## 6. Next attack: asymmetry on the noncentral side

**Elementary constraints.** Write `h=2^e H`, H odd. For every error record, including nonprimitive ones,

    (a−b)² ≡ 4r(4A²r−1) mod h,
    Jacobi(z,H) = (2/d)^e   for z in {−r, 1−4A²r} with gcd(z,H)=1.         (5)

Indeed `ab≡r`, `a+b≡4Ar mod h` give the first relation. Since `db−a=pAh`, `(p/d)=−(h/d)` by the same reciprocity as in §2. Thus `(h/d)=1` and `(-d/H)=(H/d)=(2/d)^e`. Now `dr≡a²` and `d(4A²r−1)≡(2Aa−1)² mod h`. This proves the separate Jacobi constraints. The finite code checks (5) at all retained `|r|≤16` records for m=4. In particular with odd h the first **positive** error `+1` costs `h≡1 mod 4`, the first **negative** error has no such restriction from `−r`. At zero the two tests are vacuous or automatic in the odd case.

**Gap and next step.** Neither varying A inside the same pair nor counting its aliases can change a miss to a hit. Try a one-sided comparison of small signed errors after the squarefree-h pruning: (5) constrains each *nonzero* error through primes of h in the discriminant test, and by a global symbol not symmetric in the two signs. Test whether local thinning of the two error sides can actually remove the noncentral mass at a controllable scale, before trying an upper sieve on (2). The key problem is scale: sieving a fixed finite set of errors on otherwise unrestricted h would not suffice; conditioning h to eliminate those errors must preserve enough signed inverse pairs **at that width**. No implication of this kind proved.
