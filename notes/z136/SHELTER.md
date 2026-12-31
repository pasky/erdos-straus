# SHELTER — polynomial-height words with exceptions in the support and congruence

## §0

Result: The subpower bound of [THROAT](THROAT.md) §§6–8 extends to the inputs of §3 (including odd n with all prime factors 1 mod 4), even allowing support and congruence exceptions as in §1. The resulting linear dependence on a bound Y for the product of two residual roots is sharp up to subpower factors throughout `H^δ≤Y≤H` for any fixed `0<δ<1` at `n=p≡1 (8), m=4, H=2p` (§4, prime sequences as in the Label). For fixed `0<δ,η<1`, sufficiently large primes `p≡1 (4)`, on each face X,S,Y in `p^δ≤T≤p/2`, `T<R≤2T`, `R<p`, `R≡3 (4)`, outside `O_{δ,η}(T^{1−η/2})` labels the minimum root product is infinite or in `(T^{1−η},T^{1+η}]` (§5). Relative to Dirichlet GRH, asymptotically half the prime labels there have finite minima on all three faces simultaneously.

Label: CONDITIONAL on Barreto–Price (BP) Corollary 1.4, including their unrefereed deduction from the empty-boundary rational Vojta inequality over ℚ; relative also to THROAT §§6–8 at `25c551dd9` for the surface, local polynomial calculation and height argument, to [SWITCH](../z87/SWITCH.md) §2, elementary divisor bounds and quadratic reciprocity. The lower examples in §4 are PROVED independently of BP, using the PNT, ideal factorization in imaginary quadratic fields, Dirichlet for infinitely many primes and additionally Dirichlet GRH only for uniformity at every large prime `1 mod 8`. §5 feasibility and upper prices PROVED elementary, lower prices CONDITIONAL on (S), count of eligible prime labels additionally relative to Dirichlet GRH. No independent audit of BP or the underlying height conjecture; no priority claim.

Scope: Uniform but ineffective **upper** bounds in §§1–4, not a way to pay, not finiteness at unbounded height, not unrestricted n. We count words, not all possible root/reserve decompositions. Our denominator hypothesis holds in particular when n has only prime factors `1 mod 4`, including all hard primes.

Supplement §6: lower bound PROVED elementary, upper bound at exponents 1–2 CONDITIONAL on BP via PRIORITY §1 case M and THROAT §1 application 3, BARRIER-SCOPED (no separate STATUS delta). The polynomial-height supported-word count fails if extended to every odd n, already at 3 and 9 with `m=4` and cost dividing `Z³`. This does not refute (S), BP, or a result with its stated root hypothesis.

Supplement §7: CONDITIONAL on BP **Theorem 1.3** under the same Vojta input, with an elementary degree lemma. At fixed odd n the cubic-budget count of §6 with `4|m, B(w)≤H` is `≪_{n,ε} H^{1/12+ε}`, sharp in exponent for `3|n`. See §8 for uniform upper bounds in n. The degree bound is PROVED elementary; without `4|m` the exponent changes to 1/10 (lower bound PROVED, upper bound a corollary under the same BP hypothesis, end of §7). Triage: BARRIER-SCOPED.

Supplement §8: CONDITIONAL on BP Theorem 1.3 as in §7. Rigidity itself PROVED elementary. The supported-word and square-split bounds hold at **all sufficiently large primes**, even `3 mod 4`, with an ineffective cutoff `C(ε)` not uniform as ε tends to zero. The supported-word conclusion fails at n=3 by §6. More generally every prime factor of odd n congruent to 3 mod 4 need only exceed the cutoff; powers are allowed. Both cubic upper exponents in §7 (1/12 for `4|m`, 1/10 without that requirement) are uniform in odd `n≤H`. Triage: RECORD as an extension to the same conditional upper row.

Supplement §9: CONDITIONAL on BP Theorem 1.3, the sharp `H^{1/12+ε}` bound for `4|m` and **all** odd n also holds without the valuation cap (still `B(w)≤H`). Internal RECORD for a relaxation, using §8 rigidity and SWITCH §2. The dyadic falsifiers at the end are PROVED elementary.

Supplement §10: PROVED rel. Dirichlet GRH, classical prime and probability inputs there. For each fixed δ in §5, at every sufficiently large prescribed prime p the fraction of **all** labels in that dyad with finite square-split minima on all three faces is at least `1/8−o(1)`. The fraction with simultaneous full 2-primary generation, even after deleting up to `(log log p)^{1/5}` distinct prime factors other than p per face, is `1/8+o_δ(1)` under the same inputs. The price window and absence of even one supported −1 word of cost `≤p^A` there outside negligible exceptions are additionally CONDITIONAL on BP Cor. 1.4 via §§3–5 (A fixed before p tends to infinity, ineffective). Triage: BARRIER-SCOPED.

Supplement §11: PROVED (elementary divisor bounds, Mertens and Chebyshev), without BP. At fixed cost bound `p^A`, supported hits have a power saving over labels on S at all §5 scales and X at `T≥p^{1−η(A,δ)}` for **each** large prime p, also on Y averaged over p. Even at cost `≤p^{A(p)}`, `1≤A(p)=o(log log p)`, almost all labels miss on S, on X when `T=p^{1−o(1)}`, and on Y on average over dyadic primes (use `A(P)`). Final generation corollary PROVED rel. Dirichlet GRH via §10. Triage: BARRIER-SCOPED.

Review: Internal hostile Opus on §§1–5, all ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_SHELTER_OPUS.md) `64c82a8b2` and [B](../../data/z136/xreview/REVIEW_SHELTER_OPUSB.md) `c9d8845a5` on §§1–3 at `ad9fd087b`: Jacobi calculation, disk argument, threshold and transfer, with small replays (B's threshold check at sketch level). For THROAT §§6–8 see also its [D](../../data/z136/xreview/REVIEW_THROAT_OPUSD.md), [E](../../data/z136/xreview/REVIEW_THROAT_OPUSE.md), [F](../../data/z136/xreview/REVIEW_THROAT_OPUSF.md). [C](../../data/z136/xreview/REVIEW_SHELTER_OPUSC.md) `0d0407dec` on §4 at `14ddd1f90`: (S), originally called (3), and single-square sharpness including exact small replays. [D](../../data/z136/xreview/REVIEW_SHELTER_OPUSD.md) `138b5280c` on §5 at `412529fb1`: (4), interface with §4, dyads and GRH application, including exact small replays. [E](../../data/z136/xreview/REVIEW_SHELTER_OPUSE.md) `2b5a82b9b` on §4 full-scale addition at `b4e0aef79`, including independent replay at full Y. [F](../../data/z136/xreview/REVIEW_SHELTER_OPUSF.md) `7b9a484c0` on §6 at `dd694e6d8` (before the final threshold comparison): verified the construction and count, replayed symbolic division and small examples. [G](../../data/z136/xreview/REVIEW_SHELTER_OPUSG.md) `f2438e691` and [H](../../data/z136/xreview/REVIEW_SHELTER_OPUSH.md) `06ba60647` on §7 at `ee5980d31`: ACCEPT-WITH-FIXES, covering BP transfer and elementary degree cases (not BP's proof or THROAT's surface threshold); both independently extracted and replayed the odd-m counterexample from the degree proof. [Export C](../../data/z136/xreview/REVIEW_EXPORT_OPUSC.md) `30dbf89d0` checked the final §6 threshold comparison. [I](../../data/z136/xreview/REVIEW_SHELTER_OPUSI.md) `af3c7d261` and [J](../../data/z136/xreview/REVIEW_SHELTER_OPUSJ.md) `51292cf50` on §8 at `24108dc03`: ACCEPT-WITH-FIXES, including the arbitrary-powers strengthening communicated separately (written out at `a9272a918`), BP statements, rigidity, uniformity and STATUS scope; small symbolic checks. [K](../../data/z136/xreview/REVIEW_SHELTER_OPUSK.md) `1146e3315` on the “Simultaneous finite costs” addition at `5af36e450` and proposed FRONTIER sentence: ACCEPT-WITH-FIXES (wording), assuming (4). [L](../../data/z136/xreview/REVIEW_SHELTER_OPUSL.md) `b8b1c54e7` and [M](../../data/z136/xreview/REVIEW_SHELTER_OPUSM.md) `c819775d3` reviewed §9 and proposed STATUS/WAVES scope at `d48afbb31`, ACCEPT-WITH-FIXES, including the degree enumeration, curve algebra, local tests and transfer assuming earlier sections. Both replayed the last curve; L also replayed the quartic transfer. [N](../../data/z136/xreview/REVIEW_SHELTER_OPUSN.md) `0823db23e` and [O](../../data/z136/xreview/REVIEW_SHELTER_OPUSO.md) `c91db39e8` reviewed §10 at `c9cee4655` with corollaries at `a66874307`, both ACCEPT-WITH-FIXES, including the proposed FRONTIER scope, rank and truncation arguments and small checks, assuming earlier sections. [P](../../data/z136/xreview/REVIEW_SHELTER_OPUSP.md) `4e59c7c00` and [Q](../../data/z136/xreview/REVIEW_SHELTER_OPUSQ.md) `2808925f3` reviewed §11 at `1e807a840`, both ACCEPT-WITH-FIXES, including the allocation, growing cost, averaging, small replays and proposed FRONTIER scope. Fixes applied; no end-to-end re-audit or review of BP’s proof.

Triage: RECORD candidate only as an extension to the conditional upper side of THROAT (§§1–4), with sharpness for context; no separate row. §5 BARRIER-SCOPED, no STATUS delta.

STATUS delta: extend THROAT’s conditional supported-word count to every odd n with all prime factors 1 mod 4 and include (S) under the same hypotheses on n,m,X; see §1 for arbitrary prescribed exceptions of polynomial product, and linear cost in the radical bound for further violations. Under BP Theorem 1.3 both bounds extend to odd n whose primes 3 mod 4 all exceed a cutoff depending on ε (§8).

**Credit and comparison.** The signed-word surface and prime theorem are THROAT's; the BP input was brought to the campaign by [PRIORITY](PRIORITY.md) §1. The local argument here combines THROAT's disk matching with a Jacobi product across *all* denominator primes, rather than a Legendre obstruction at one. The real-sign step below gives a positive leading ratio; even a sign ambiguity would suffice since `(−1/b₀)=1`. I give the details to make clear where a mod-four assumption on the denominator enters.

## 1. A fixed exceptional set and a variable loss

Write `B(w)` for numerator times denominator of a reduced positive ratio. Let `H≥2`, `1≤Y≤H`; prescribe a set S of rational primes with product `≤H^A` for fixed `A>0`. Count pairs

    x=a/b>1,    (a,b)=1,    4|a,   a≤H,
    w>0 rational,   B(w)≤H,    v₂(w) even if 4∥a.                   (1)

Require that **every** representation `b=b₀^v` in positive integers has `b₀≡1 (4)` (including `v=1`). At primes l outside S impose these three local conditions:

* `l∤b`;
* `v_l(w)≠0` requires `l|a`;
* if `l|a−b`, then `w≡−1 mod l^{v_l(a−b)}`.

Allow the product of the **distinct primes violating any** of these conditions outside S to be `≤Y`. In particular the entire power at a violating prime may be wrong. The condition in (1) at two is never waived.

**Theorem.** For every `ε>0` the count is

    ≪_{A,ε} Y H^ε.                                                   (2)

It is enough to prove this at `Y=1`: enlarge S by the primes of any positive integer `≤Y`, losing a factor at most Y. The bound is uniform even if S contains all the primes through `c log H` for a fixed c. There is no restriction on the size of the exponents in w besides its height.

## 2. Why a polynomial curve would give the wrong Jacobi symbol

As in [THROAT](THROAT.md) §7, for any fixed positive integer d take

    J=x^d w,       L=x^d/w,       G=(J+1)/(x−1),
    V_d:  ((x−1)G−1)L=x^{2d}.

The coordinate G (B at `25c551dd9`) follows THROAT at `e0f237805`. **Even without the three local conditions**, no positive-threshold curve in BP Cor. 1.4 on this affine surface can meet a point of (1) in the smooth locus of that curve. Here and below we include the mod-four root condition on b.

Otherwise, by [BP](https://hexagonmath.org/pdf/2612.02325v1) Lemma 2.3 and the smooth-point qualification, take polynomials `x,G,L` over ℚ attaining the given values at a rational parameter t, with `J=(x−1)G−1`. The polynomial x cannot be constant (then `JL` is constant nonzero and `x≠1`). Nor is J constant: at a root of `x−1` it is −1. At every root of J we have `x=0`, `A₁=x−1=−1`, `G=−1`. Constant G would have to be −1, giving `J=−x<0` at t, so G is nonconstant too. On the whole real line `x>1,J>0`: to leave this region continuously from t would require `x=1` where `J=−1`, or `J=0` where `x=0`. Thus `A₁,J` have positive leading terms.

Write `deg J/deg A₁=u/v` in lowest terms, `u,v>0`. At any prime l, THROAT §7's Gauss disk calculation applies to `A₁,G,J` since `J=A₁G−1` and both factors take value −1 at all its zeros. If `|A₁(t)|_l≤1`, then `|J(t)|_l≤1` by contraposition (the normalized-log equality when `|J(t)|_l>1` forces `|A₁(t)|_l>1`), and G too is integral there. At `|A₁(t)|_l>1`,

    v_l(J(t))=(u/v) v_l(A₁(t)),     J(t)^v / A₁(t)^u ≡ 1 mod l.      (3)

For the second assertion, in each initial disk of norm one for J, the roots of J repeated v times match the roots of `A₁` repeated u times, counting multiplicity: both polynomials have the same *fraction* of their roots in each disk. All roots of `A₁` lie in initial disks since `J=−1` there; hence this exhausts both multisets. The point t is outside every such disk because `|J(t)|_l>1`, so all matched ratios reduce to 1. The leading coefficient factor `lc(J)^v/lc(A₁)^u` is 1, not just a unit: it has absolute value one at every finite prime by the norm law at large radius (or by the resultant in THROAT §7), and is positive by the real argument.

We evaluate the polynomials at t from now on. Since `A₁=(a−b)/b`, (3) shows that

    b=b₀^v,     J=c/b₀^u,      (c,b₀)=1,     c>0 integral.

Every prime of c divides a by `JL=x^{2d}` and integrality of L away from b. To justify that last integrality, interchange J and L on the polynomial curve: `1+L=1−x^{2d}+L(J+1)` is divisible by `x−1`, and the same disk argument applies. Alternatively, `|J(t)|_l<1` already forces `A₁(t)≡−1` by the strict-disk assertion. At primes of `a−b`, G is integral, so `J≡−1 mod a−b` even at the primes in S. At primes of `b₀`, (3) gives `c^v≡a^u` since `(a−b)/a≡1` there.

Put `s=a−b≡3 (4)`. For odd `l|c` we have `(l/s)=(−s/l)=(b/l)=(l/b)`, using `b≡1 (4)`. At two, if `8|a`, then `(2/s)=(2/b)`; if `4∥a`, the exponent in c is even by (1). Thus `(c/s)=(c/b)`. Also `(b₀/s)=(s/b₀)=(a/b₀)` since `b₀≡1 (4)`. With the Jacobi symbol of a unit fraction defined by reduction, this gives

    −1 = (J/s) = (c/b) (a/b₀)^u = (c^v a^u / b₀) = 1,

where the penultimate symbol has numerator `c^v a^u` and denominator `b₀`; the last equality follows prime by prime, including the empty product at `b₀=1`. This contradiction proves the assertion. It uses no special property of S.

**Counting.** At `Y=1` choose `d>3/ε` and enlarge S by all primes l outside it where `|v_l(w)|>d v_l(a)`; their product is at most `H^{1/d}` by the support and cost. There are at most `H^{1/d}` choices of this extra squarefree integer. Then `x,G,L` are integral away from the enlarged set: for G use the full local congruence at the remaining primes of `a−b`. The heights are at most `H^{O_d(1)}`. For each fixed enlarged set there are `H^{o(1)}` possible common least denominators by THROAT §8's elementary Rankin bound. For each denominator use BP Cor. 1.4 on the integral dilate, at cost `O_{d,ε}(H^{ε/3})`. Indeed the surface has log threshold zero by the two-form of THROAT §7, points qualify, and we just excluded the curves of positive threshold. Uniformity in the dilation is essential. Recover w from x,J. This proves (2).

## 3. Application to the input denominator

For odd `n≤H`, take any positive integers `m,X` with `4|m`, `n<mX≤H`, and write

    R/Z = m/n − 1/X    in lowest terms,         x=mX/n=a/b.

If `w≡−1 mod R` is positive with `B(w)|Z`, the two denominators `Z(1+w)/R,Z(1+1/w)/R` are integral and together with X pay. Count instead **all** `w≡−1 mod R`, `B(w)≤H`, `rad B(w)|Z`, subject to the condition on b in §1. Over **all** m and X together at fixed n this costs `O_ε(H^ε)`: take S to be the primes of n. Outside S a prime of Z divides X and hence a, and the valuations of R at primes of `a−b` there are those of `a−b`. Also `4∥a` forces X odd and Z odd, so (1) holds. The multiplicity at fixed x is at most the divisor count of `nx=mX`. This recovers THROAT §6 at prime `n≡1 (4)` and extends it e.g. to every n whose prime factors are all `1 mod 4`. At this stage we omit tuples failing the root condition on `b=n/(n,mX)`; §8 recovers some of them. Equally (2) permits errors of radical cost Y in these local requirements, retaining (1).

This applies to the bounded-height linked packets of THROAT §6, by its elementary argument with n in place of p. In particular any prime divisor of `RY₂−Z` not in Z (here Y₂ denotes the second integral denominator) cannot divide Y₂, so it remains in the denominator of `ZY₂/(RY₂−Z)` and contradicts linkage. The subpower conclusion concerns polynomial heights (take H a fixed power of n), not uncontrolled exponents at unbounded height. This is only an upper bound: it covers `8/241`, squares of primes 1 mod 4 and 409/2521/3361. At `8/131` and `n=q²` with q prime 3 mod 4, the original root hypothesis covers only `b=1`; for `b=q²` the possible root `b₀=q` would reverse a reciprocity sign. Section 8 excludes the need for that root at sufficiently large q. At 4545 it also only covers the specified b. No positive lower bound for ES is inferred at a prescribed prime.

## 4. A sharp bound for the price of leaving two squares

At fixed odd `n≤H`, over **all** `4|m`, `n<mX≤H`, with the same restriction on `b=n/(n,mX)`, count all ordered pairs of positive rational summands of `m/n−1/X` whose two ordinary numerators in lowest terms are squares `r²,s²`, with `rs≤Y≤H`. No height restriction on the two summands is needed. The count of tuples (including m,X) is

    ≪_ε Y H^ε.                                                       (S)

In particular this bounds the number of first slots at a given prime and numerator that admit such a completion. There is no linkage requirement. Compare [BYPASS](../z133/BYPASS.md) §§1–5 on the first *possible* price in a prefix at selected soluble primes; we instead give a uniform upper count.

Write the ratio of the two terms as `w=u/v` in lowest terms. Then they are `Ru/(Z(u+v)), Rv/(Z(u+v))` with the notation of §3. Since `(R,Z)=(u,v)=1`, the product of their reduced numerators is

    (rs)² = λ² uv/(uv,Z),     λ=R/(R,u+v),

as in [CARRY](CARRY.md) §2. Hence `uv≤H² Z≤H⁴`. Outside the primes of n and rs we have `l∤b`, `l|uv ⇒ l|Z ⇒ l|a`, and at primes of `a−b` there, the full prime power in R divides `u+v`. Also if `4∥a`, Z is odd, so `v₂(w)≡v₂(uv)≡0 mod 2` by the displayed identity. Apply (2) with height `H⁴`, exception product ≤Y outside the primes of n, and a sufficiently small exponent; as before there are `H^{o(1)}` splittings of `nx` and the ratio determines both summands. This proves (S). In fact the proof only needs the product of ordinary numerators to be a square of root at most Y.

**Sharpness.** Take `n=p≡1 (8)`, `m=4`, `H=2p`. At every large such prime, relative to Dirichlet GRH, take a prime `l≡3 (8)` with `(p/l)=−1` and `l≤(log p)^8`. This follows by the GRH prime-character estimate as in [RECUR](../z135/RECUR.md) §2 (the negative half of the progression `3 mod 8` by reciprocity and twisting by the nonprincipal character at p). Alternatively take `l=11` at primes `p≡6 (11)` with `p≡1 (8)`, e.g. even inside the class `1 mod 840`; this gives unconditional examples at arbitrarily large p by CRT and Dirichlet.

First, for `Y=p^δ` with `0<δ<1/2`, choose `Y/2<r≤Y`, `4|r`, `r²≡−p mod l` (soluble by reciprocity), with no odd prime divisor of `p+l` dividing r. There are `Y p^{−o(1)}` such r: in one progression modulo `4l` coprime to the odd part of `p+l`, inclusion-exclusion has error `O(τ(p+l))` and main term `Y/(8l)` times the totient ratio of that odd part. Now `R=r²+l<p`, `X=(p+R)/4` is odd and divisible by l, and `(r,pX)=1`. We have

    4/p = 1/X + l/(pX) + r²/(pX).

These are distinct direct slots with reduced numerators `1,r²`. Thus the exponent of Y in (S) cannot be lowered, even with one unit fraction in the remainder.

**Full scale by using both squares.** Still at `p≡1 (8), n=p, m=4, H=2p`, for any fixed `0<δ<1` now take `H^δ≤Y≤H`. Set `D=√(Y/l)/2`. Choose a prime `D/2<s≤D` and an integer `D/4<r≤D/2` in one fixed class `r≡0 (4), r²≡−p (l)`, requiring

    gcd(r,oddpart(p+l s²))=1,      s∤p+r².

For each such s (in particular `s>l` for large p) inclusion-exclusion as above gives `D p^{−o(1)}` choices of r coprime to this odd part, and the final veto deletes at most two values since the interval is shorter than s. By the prime number theorem this gives `Y p^{−o(1)}` pairs. Now

    R = r²+l s² ≤ (1+1/(4l)) Y/4 < p,      X=(p+R)/4,
    4/p = 1/X + r²/(pX) + l s²/(pX).

Again X is odd and divisible by l; `rs<Y`, `(rs,pX)=1`, and the reduced numerators are `r²,s²`. Even **distinct X** number `Y p^{−o(1)}`: at a common R the algebraic integers `r+s√(−l)` have norm R. In the maximal order there are at most `τ(R)` ideals of that norm by unique factorization of ideals (at most `e+1` choices at each prime power of exponent e), and at most six generators per principal ideal. This is a lower bound for **unpaid** splits; it says nothing about whether one can take `r=s=1`.

## 5. The price at each label

For positive reduced `R/Z`, R odd, let `P(R,Z)` be the minimum product of the square roots of the two reduced numerators among all splits into positive rationals with both numerators squares. Use infinity for the empty set. Thus `P=1` is the actual two-unit test. Write `R=λ₀ M` with `λ₀` a square and M squarefree, not necessarily coprime to `λ₀`. Then

    P<∞  iff  there is g|Z with −g a unit square modulo M.
    If finite, P ≤ R · 10^{1+ω(RZ)}.                                (4)

Compare [BYPASS](../z133/BYPASS.md) §§1–2,5 for necessity in the split dictionary and the prime least-nonresidue upper example; (4) gives a uniform converse even with square factors and a large Z.

Indeed in §4 the two reduced numerators are `λ u/(u,Z)` and `λ v/(v,Z)`: R can only cancel against `u+v`, and u,v against Z. The terms after λ are coprime, so each prime is missing from at least one of them and has even exponent in λ. Thus λ is square and divides `λ₀`. Write `u=e i², v=f j²` with `ef|Z`. Modulo M we have `e i²+f j²≡0`, with i,j units by reduction, so take `g=ef`. Conversely choose one root class `r₀` of `g r₀²≡−1 mod M`. We want `r≡r₀ mod M` positive, coprime to Z, with `(R,gr²+1)=M`. On writing `r=r₀+Mh`, primes of Z forbid one class of h each. At a prime q of M with `q²|R` forbid the single class giving a zero modulo `q²` (the root is simple). At primes of R outside M forbid at most two classes giving a zero modulo q. These primes are odd, so there is always room. For `k=ω(RZ)`, inclusion-exclusion in the first `10^{k+1}` nonnegative h counts at least `10^{k+1}3^{−k}−3^k>0` choices by CRT, taking `1≤r₀≤M` (also for M=1). The ratio `u/v=gr²/1` then gives the two reduced numerators `λ₀ r², λ₀`, as required. This proves (4).

**Consequence at a prescribed prime, conditional on BP.** Fix `0<δ<1, 0<η<1` and take any sufficiently large prime `p≡1 (4)` depending on δ,η, at numerator four. At each of the three faces with `p^δ≤T≤p/2`, `T<R≤2T`, `R≡3 (4)`, `R<p`, the polynomial budgets Z are `p(p+R)/4` (X), `p(R+1)/4` (S), `(pR+1)/4` (Y). With at most `O_{δ,η}(T^{1−η/2})` exceptional R, each minimum is either infinite or

    T^{1−η} < P(R,Z) ≤ T^{1+η}.

For the upper side use (4) and `ω(RZ)≪log p/log log p`; for the lower side each label identifies a separate first denominator on that face, so take `H=4p³`, `Y=T^{1−η}` in (S) and exponent sufficiently small depending on δ,η. This does not exclude sparse labels with cost one. **Simultaneous finite costs.** Relative to Dirichlet GRH alone, asymptotically **half** of the prime labels `R≡3 (4)` in each such dyad have finite costs on all three faces at once. In fact (4) holds in its finite alternative on X and Y at all but a proportion `O_δ(1/log log p)` of these prime labels, and on S exactly when `(p/R)=−1`. Thus with the additional BP input the bounds above on the three prices hold simultaneously on a proportion `1−o(1)` of the negative prime labels. The average here is only over labels, never over the prescribed prime.

Indeed every prime dividing `(R+1)/4` has symbol +1 at R, by reciprocity and the supplement at two; this proves the S criterion by (4) without GRH. On X the choice `g=p` also suffices at every negative prime label. The proportion with `(p/R)=−1` is `1/2+o(1)` by the prime-character estimate as in §4. For X and Y take the set of primes q between `(log p)^8` and `T^{1/10}` with `(p/q)=−1`. Its sum of `1/(q−1)` is `μ∼(log log p)/2`, by Mertens and partial summation of the Dirichlet GRH prime-character estimate `∑_{q≤t}(p/q) log q ≪ √t log²(pt)`. On X count such q dividing `p+R`; on Y count those dividing `pR+1`. In each case a single q suffices: `(q/R)=(−R/q)=−1`, so take `g=q`.

For either count over the prime labels, each q asks for one reduced residue modulo q, and distinct q,q′ ask for one modulo `qq′`, in addition to the class modulo four. Thus the mean is `μ+o(1)` and the variance `O(μ)`: use the Dirichlet GRH progression PNT with common main factor `(li(2T)−li(T))/2` and weights `1/(q−1)` or `1/((q−1)(q′−1))`. Even summing the errors in absolute value costs `O(T^{1/5}√T log²(pT))` before dividing by the prime-label count `≍T/log T`, negligible even with an extra factor μ. The claimed exceptional fraction follows by Chebyshev and a union bound. This proves neither joint payment nor even one payment.

## 6. A positive polynomial curve where the upper bound really fails

This is a counterexample to **dropping** the hypothesis on b in the supported-word bound of §3. It is not a counterexample to ES, to the conditional theorem, or to an upper bound on the number of actual solutions. It goes beyond just reversing the sign in a Jacobi calculation. For **each fixed multiple n of 3**, including 3 and 9, use `m=4`. At height `H→∞` there are `≫_n H^(1/12)` different first slots giving positive supported words with `B(w)|Z³`. There is no valuation-unbounded loophole to blame. In fact one can also take `H=n³` and let such n grow.

**Construction.** First take `n=3`. For any positive integer `t≡3 mod 64` let

    a=13(1+39t²),   h=a+156t+12,   E=a+78t,   X=ah/256,
    R=4X−3,         Z=3X,          w=(a/h)³.

Letters here are local, in particular a is not the numerator of x in §1. We have `v₂(a)=5,v₂(h)=6` (values at 3 are 4576 and 5056, unchanged mod 128 since the two derivatives are even); both are 1 mod 3. Thus `8|X`, the parity condition of (1) is vacuous, `3∤X`, and `4/3−1/X=R/Z` is reduced. Even `B(a/h)=ah/(a,h)²` divides X. The key identities are

    ah−192=E²−36=64R,
    a+h=2(E+6),     a²−ah+h²=(E−6)(E+54).

Indeed `(78t+6)²+48=12(E−6)`; this gives the first identity on expanding `ah=(E+6)²−(78t+6)²`, and the last from `ah+(h−a)²`. Consequently `a³+h³=128R(E+54)` and `w≡−1 mod R` (both a,h are units as `ah=256X`, R odd). The cube thus costs a divisor of `X³`. The associated polynomial map on §2's surface at `d=3` is

    x=ah/192,      J=(a²/192)³,      L=(h²/192)³,      G=(J+1)/(x−1).

Here G really is polynomial: modulo `ah−192`, h is invertible and `a³+h³=0`, whence `a⁶=−192³`. On the whole real line `x>1,J>0` since the minimum of E is 10. Here `deg J/deg(x−1)=3`, so at our parameters `x=4X/3` has `b₀=b=3`, exactly outside §1. Compare the different polynomial example in [THROAT](THROAT.md) §8 for enlarged triple-product allowances.

**Scaling and count.** At `n=3k` take first slot `kX`; the remainder is `R/(kZ)`. Reduction only replaces R by a divisor and Z by a multiple, so the same words work and b remains 3. For t up to a sufficiently small absolute constant times `H^(1/12)` the cost is ≤H since `X≪t⁴`. Also `4kX≤H` whenever `n≤H^(1/3)` and H is sufficiently large, and `n<4kX`. The slots increase strictly. This proves both versions, with the implied lower constant even uniform for `3|n≤H^(1/3)`. In particular `n≡1 mod 4` **alone** is insufficient (take odd multiples of 3 in that class). No counterexample here at a prime `p≡1 mod 4`, at cost `B(w)|Z²`, or for square-numerator splits of bounded root product.

**A threshold among integer powers, conditional on BP on the upper side.** For arbitrary `2≤n≤H`, use all positive integral `m,X` with `n<mX≤H`, taking `R/Z=m/n−1/X` reduced. Count distinct tuples `(m,X,w)` with `w>0` rational, `w≡−1 mod R`, `B(w)|Z^j`, with fixed integer `j≥1`. For `j=1,2` the count is `≪_ε H^ε`, without any mod-four conditions; for `j≥3` this fails for multiples of 3 such as n=9, even if one also requires `B(w)≤H`, `m=4`, and `n≡1 (4)`. The negative side just proved is unconditional. No claim about interpolating between integer powers.

For the positive upper bound use [PRIORITY](PRIORITY.md) §1 case M under BP as in §0, and the doubled-word decoder of [THROAT](THROAT.md) §1, application 3. Explicitly, with `w=u/v` reduced and `G=(u+v)/R`, use slots `X,Y=ZG/v,W=ZG/u` with sum of reciprocals `m/n`. Their heights are `H^{O(1)}` since `Z|nX` and `uv|Z²`. The product `YW` is integral and both reduced denominators divide Z. Hence with `S={l prime:l|n}` every pair product is integral outside S, even after scaling the slots by `m/n`: away from n the Z-part divides X. The normalized triples therefore number `≪_ε H^ε` by case M. Recover `mX` from the first coordinate, split at divisor cost, and recover `w=Y/W`. This explicitly uses PRIORITY's **height H** version, including at fixed n.

## 7. Sharpness of the cubic example for fixed odd denominator

**Theorem.** Fix any odd positive n. Over all `m,X` positive integral with `4|m`, `n<mX≤H`, `R/Z=m/n−1/X` reduced, the number of tuples `(m,X,w)` with `w>0` rational, `w≡−1 mod R`, `B(w)≤H`, `B(w)|Z³` is `≪_{n,ε} H^{1/12+ε}` under BP Theorem 1.3. We need the covering there **independent of the height cutoff**, not just the numerical bound of Cor. 1.4. The condition `4|m` here matters to the proof, unlike the squared bound of §6. Together with §6 this gives exponent 1/12 for each fixed odd n divisible by 3, even if m is fixed at four. No lower bound at a hard prime is claimed.

Use §2 with `x=mX/n`, `d=3`. The coordinates `x,J,L,G` have heights polynomial in H and bounded denominators depending only on n. Indeed `Z|nX` gives `n⁶J,n⁶L` integral. Away from n the verification for G is as in §2. At `l^e∥n`, if `v_l(x−1)=k>0` then `v_l(X)≤e` and `R/Z=(x−1)/X`. For `k>e` the congruence thus gives `v_l(J+1)≥k−e`; for `k≤e` the crude denominator bound on J suffices. So the integral dilation by `n⁷` works for `x,G,L`.

Apply [BP](https://hexagonmath.org/pdf/2612.02325v1) Theorem 1.3 to that **fixed** dilated surface, with arbitrarily small exponent slack. Its threshold is zero by THROAT §7. Outside finitely many fixed polynomial curves the number of points is `≪_{n,ε}H^ε`: indeed the covering counts on open subsets of smooth loci, points and the surface have threshold zero, and positive-threshold curves are polynomial by BP Lemma 2.3. Undo dilation. As in §2, on each such curve with a counted smooth point take a birational polynomial parametrization over ℚ; the normalization of BP Lemma 2.3 is an isomorphism over the smooth locus, so each counted rational point lifts to a rational parameter. These parameters have bounded denominators: clear coefficients in `nx` by a fixed integer; the rational root theorem for that polynomial minus the corresponding integer value bounds the parameter denominator by the absolute leading coefficient.

Write `w=J/x³=P/Q` in coprime rational polynomials. As in §2, x is nonconstant and `x>1,J>0` throughout the real line. All roots of P,Q are among those of x and `PQ|x³` in the polynomial ring by `JL=x⁶`. Choose both P,Q positive on ℝ: they have no real roots since x has none and their ratio is positive. Then

    x−1 | P+Q,         K=deg x,       U=deg P ≥ V=deg Q,

where the divisibility follows from `x−1|J+1`, and inversion of w is allowed. All degrees are even. We prove `U+V≥12` below. This suffices: for rational parameter t of bounded denominator, the gcd after clearing the values of P,Q by a fixed integer is bounded by Bézout's polynomial identity. Thus `B(w)≫|t|^{U+V}` for large `|t|`, with curve-dependent constant. There are `O(H^{1/12})` such t of bounded denominator and each point has at most divisor-many splittings of `nx`. The cover and constants can depend on n and the slack.

**Degree lemma.** Suppose `U+V≤10`. We have `U≥K` by divisibility and positivity. If x is irreducible over ℚ (in particular if `K=2`, since x has no real roots), P and Q are constant multiples of powers of x. Reducing modulo `x−1` makes w a positive constant, impossible. Write `D=gcd(x,P)` monic and `F=(P+Q)/(x−1)`. Then `P|D³` and `D|F+Q` since `xF−P=F+Q`; these polynomials are nonzero. Hence

    U/3 ≤ deg D ≤ max(U−K,V).

For `K≥6` with `U>K` the only surviving case by evenness is `K=6,U=10,V=0,deg D=4`. Normalize `Q=1`. Write `x=Dh, F+1=cD` with h quadratic and c a positive constant. Then `P/D=h(cD−1)−c`. D has no real roots. If D is irreducible, `4|U`, impossible. If D has distinct quadratic factors, their exponents in P must be 3 and 2, so both divide `h+c`, impossible. If `D=f²` with f monic quadratic, then `P` is proportional to `f⁵` and `h=bf−c` with `b>0` since `f|h+c`. But `(bf−c)(cf²−1)−c` has nonzero linear coefficient in f and cannot be proportional to `f³`.

**Equal leading degree `U=K≥6`.** Normalize F to one by rescaling both P,Q, so `x=1+P+Q`. The inequality leaves `(U,V)=(6,2),(6,4)` (for U=8 use evenness). Write `D` as above. Then `D|1+Q` and every irreducible factor of Q divides `1+P`.

If `deg D=4`, then `Q+1` is proportional to D and `x=D(c+P/D)` for `c>0`. Thus Q has only one irreducible factor, quadratic and proportional to `c+P/D` (since `deg(P/D)=2`), and `P/D` divides D because it is an irreducible factor of P. Modulo `P/D`, Q is therefore a positive constant, impossible since `P/D | D | 1+Q`. Otherwise `deg D=2`, `P=f³` for a positive quadratic f (allow real scaling). For V=2, `Q+1` is proportional to f, so f takes a positive constant at the roots of Q, impossible. For V=4 with two distinct irreducible quadratic factors or a single irreducible quartic, `Q|1+f³`, so `x` is a constant multiple of `fQ` by degree; thus `1+f³=Q(kf−1)` with `k>0`, impossible at any complex root of `f−1/k`.

It remains that `Q=h²` for a positive quadratic h. We have `f|1+h², h|1+f³`. Use real affine z with `f=a(1+z²)` and `h=c(z²+bz+d)`, `a,c>0`. Then `h(ι)=±ι` at `ι²=−1`, so `d=1`, `cb=±1`. At a root ζ of h the value `f(ζ)=−abζ` has positive real part `ab²/2` and modulus `a|b|`. As its cube is −1, these are `1/2,1` respectively, forcing `a=c=1, b=±1`. The affine variable z is rational over ℚ: its centre is rational from P, its slope squared is rational from the ratio of coefficients of P at that centre, and the linear coefficient of Q there is ± twice its slope. For rational z with negative 2-valuation, `x=1+f³+h²` has negative 2-valuation. For 2-integral z it is 2 mod 4 at odd z and 3 mod 4 at even z. Neither permits `x=mX/n` with `4|m` and n odd.

**Quartic case.** If x is irreducible the same constant reduction excludes it. Otherwise write `x=fg` with positive real quadratics over ℚ, permitting repeated factors. Since w is a positive constant times a signed monomial in f,g with total absolute exponent at most five, modulo `x−1` replace g by `1/f`. After possibly inverting, we obtain

    x−1 | f^k + α^k,        1≤k≤5,       α>0.

Normalize f by a positive constant and change variable over ℝ to `f=1+z²` (rescale α as needed); the centre `z=0` is a rational parameter. The four roots of `x−1` come from two distinct conjugate pairs of `f^k=−α^k` (simple roots only, since `f′=0` only at `z=0` where `f=1`). Write the corresponding two monic real factors as `z²+b_i z+c_i`, `i=1,2`. At `z=ι` (imaginary unit) their values are `c_i−1+ι b_i` with `ι²=−1`; their product is a negative real since `x−1=−1` there and the leading coefficient is positive. Both values have modulus α: at a root ζ of the quadratic, `|1+ζ²|²=(1−c_i)²+b_i²`. Hence they are negatives of one another's conjugates, so `b₁=b₂=b`, `c₁,₂=1±h` with `h²+b²=α²`. Here b cannot be zero since at most one negative real value of f is available and a positive real value never occurs. The two f-values in the closed upper half-plane have real parts `b²/2±h` (one from each conjugate pair). They are distinct, since equality would give identical quadratics. Their sum of real parts is positive. Of the arguments `(2j+1)π/k` in `[0,π]` for `k≤5`, only `π/5,3π/5` at k=5 give such a pair.

Thus `b²=α/2`, `h²=5α²/16`, so `α=8/11`, `b²=4/11`. Evaluation at `z=ι` fixes the leading factor `1/α²`, giving

    x = 1 + ((1+z²+bz)²−h²)/α² = ((11(1+z²+bz))²+44)/64.

The polynomial inside the square is rational in the original parameter: its square is rational and its value at the rational centre is 11, so expansion there successively determines rational coefficients. But for any rational u, `v₂(u²+44)≤4` (when `v₂(u)=1` use odd squares modulo eight after removing four). Thus x is never 2-integral at a rational parameter, contrary to n odd. This finishes the degree lemma and the theorem.

**Why `4|m` matters.** Both §7 reviewers pointed out that the `(U,V)=(6,4)` possibility really occurs without that restriction. For positive integral z put

    f=1+z²,     h=z²+z+1,     m₀=z²−z+3,
    x=1+f³+h²=f h m₀,        w=f³/h².

Take `m=n, X=x` (review H), or `m=m₀, X=nfh` (review G). In either case `mX=nx` and the remainder is `(x−1)/X`, to be reduced. Since `fh|X`, `fh|x`, `(f,h)=1`, we have `fh|Z`, `R|f³+h²`, hence `w≡−1 mod R` and `B(w)|Z³`. For fixed odd n these odd-m examples give `≫_n H^{1/10}` different slots, since `B(w)≍z¹⁰`, `mX≍_n z⁶`. Conversely the preceding proof already shows `U+V≥10` without the `4|m` assumption: that condition was used only to exclude this degree-ten case. Thus, with m unrestricted, the same BP argument gives the matching upper exponent 1/10 at fixed odd n. This last observation is a direct corollary of the degree proof.

## 8. Uniformity by rigidity, and the missing primes

**Bounded-degree rigidity (elementary in characteristic zero).** For fixed d the surface `V_d` of §2 has only finitely many distinct images of polynomial maps from the affine line over ℂ of any given bounded degree, ignoring constants. The surface is irreducible by linearity in L and coprimality of `(x−1)G−1` with `x^{2d}`. The tuples of coordinate polynomials of degree at most D satisfying the equations form an affine variety of finite type by coefficient comparison. Remove the closed set of constant tuples. If infinitely many images occur, one irreducible component of this open set gives a dominant evaluation map to the surface from its product with the affine line: otherwise each component gives at most one nonconstant image since its image closure is irreducible of dimension at most one. Work at the generic point of that component with function field K and take the line variable t. The two-form

    ω = dlog(x−1) ∧ dlog J

pulls back nontrivially by dominance in characteristic zero (the functions x,J are algebraically independent). Its component involving `dt` is nonzero too: generically x is nonconstant in t (a constant other than 0 or 1 forces J,L and G constant by `JL=x^{2d}`, and the exceptional values are excluded by dominance), so contraction with `∂/∂t` is nonzero by independence of their differentials. Consequently, contracting against some ℂ-derivation δ of K extended by fixing t, and restricting to the line, gives a nonzero rational differential `ω(δ,∂/∂t) dt` on `ℙ¹_K`.

It has no finite poles: where J is a unit use `dx ∧ dG/J`; at a zero of J, x also vanishes, and use `x/(x−1) · dlog x ∧ dlog J`. Indeed at any irreducible polynomial uniformizer in `K[t]` the two logarithmic differentials have at worst the **same** simple polar direction `dπ/π`, so wedging gives at most a simple pole, cancelled by x. At infinity use the original two dlogs with uniformizer `1/t` to get at most a simple pole. The derivation on coefficients preserves the finite local rings and the infinity chart, so these bounds hold after contraction and passage to relative differentials. This is impossible for a nonzero differential on the projective line. This proves rigidity.

**Uniform cubic count.** In §7 apply BP Theorem 1.3 to each dilate by `n⁷`, now with n variable up to H. BP p. 3: “The covering does not depend on P, and the bounds do not involve the heights of the equations of V”. Thus the number of strata, their degrees and the counting constants are uniform (ambient dimension three, degree six); `n⁷` costs only a fixed power in the box. Undo the dilation. Each positive-threshold curve Y has a polynomial parametrization with `max deg fᵢ=deg Y` by Lemma 2.3. Hence by rigidity there is just **one finite list** independent of n, for fixed exponent slack; fix a rational parametrization as in §7 for each occurring curve. For a parameter `t=A/B` reduced with `B>0`, the rational root theorem applied to `nx(t)` as above gives `B|c n` with c a fixed positive integer depending on the curve. Thus there are `H^{o(1)}` choices of B. For fixed coprime P,Q of §7, clear coefficients together and homogenize separately to degrees U,V. Their values at `(A,B)` have bounded gcd by the homogeneous resultant (no common projective root), and their product in absolute value is `≫max(|A|,B)^{U+V}` by absence of real zeros, including at infinity. To recover w, one of these values is additionally multiplied by `B^{U−V}`. The other has bounded gcd with B by its fixed leading coefficient, so cancellation is still bounded. Thus `B(w)≫max(|A|,B)^{U+V}` (here `B(w)` is the cost, not the parameter denominator). Counting A and then splitting `nx` proves §7 with constants independent of odd n, for both upper exponents.

**Supported words.** For every fixed `ε>0` and `A>0` there is a constant `C=C(ε)` (A affects counting constants, not the choice of d or of the covering slack) such that the bound (2) of §1 still holds if, in place of its root condition, **some** prime `q>C` occurs to exponent **one** in b. All other conditions may be kept. Indeed in §2's counting paragraph first fix d and the BP exponent slack, and use Theorem 1.3 instead of Corollary 1.4 for each integral dilate. The surface and point strata cost as before, and the polynomial curves after undoing dilation again belong to one finite list by rigidity. On each curve with a counted point in the BP smooth open stratum the rational polynomial x has even degree `K≥2` by real positivity as in §2. Outside finitely many primes its coefficients are integral and its leading coefficient is a unit. At such a prime its rational value has either no pole or pole order a positive **multiple of K**, according as the rational parameter is integral or not. This excludes every counted point with a rational parameter (in particular every counted point of the smooth open stratum) once q exceeds the finite bad list. No effective threshold is claimed.

In particular in §§3–4 take **any odd prime `n=p` sufficiently large depending on ε**, retaining `4|m`. Then either `b=1` (already covered) or `b=p`. Thus both the `≪_ε H^ε` supported count and `≪_ε Y H^ε` square-split count apply, with the same height ranges and with the threshold chosen after the exponent rescaling for (S). Equally one can use odd n all of whose prime factors exceed a sufficiently large constant and whose exponents are one. The order of quantifiers matters: no single cutoff has been proved to work for every ε. This is still only an upper bound.

**Arbitrary powers of the large primes.** In fact in (2) we can replace the root condition by requiring that **every prime factor of b congruent to 3 mod 4 exceeds C**, with no multiplicity restriction. Suppose a polynomial curve from the finite list meets the counted set at a smooth point. In §2 the reduced degree ratio `u/v=deg J/K` has `K/v=gcd(K,deg J)` even: J too is nonconstant and positive throughout ℝ. The disk argument through (3) did not use the mod-four root condition. In particular `b=b₀^v`. At each prime `q≡3 (4)` of b the exponent is a multiple of K by the good-prime argument above, so its exponent in this particular `b₀` is even. Hence `b₀≡1 (4)` and `b≡1 (4)`. These are exactly the two signs used by the rest of §2, giving the same contradiction. Thus §§3–4 apply to all odd n having **no prime divisor `q≡3 (4)` below or equal to a sufficiently large cutoff depending on ε**. Indeed `b|n`; choose the cutoff after absorbing the height changes and divisor costs. Small primes `1 mod 4` need not be excluded. This criterion and the single large prime of exponent one in b are alternatives; neither replaces the other. The cutoff matters: §6 has `b=3`, with x-coefficients not integral at 3, and rules out allowing that prime unconditionally in the supported bound for all ε.

## 9. Removing the cubic cap at the sharp exponent

**Theorem (conditional on BP Theorem 1.3 as in §8).** Drop the root condition in §1 entirely, keeping (1), including its dyadic clause. Then the bound in (2) becomes

    ≪_{A,ε} Y H^{1/12+ε}.

In particular in §3, uniformly for **every** odd n, the count of `(m,X,w)` with `4|m, n<mX≤H`, `w≡−1 mod R`, `B(w)≤H`, `rad B(w)|Z` is `≪_ε H^{1/12+ε}`. The exponent cannot be reduced (§6). No assertion of sharpness for every n or sharp dependence on the extra loss Y. For hard primes §3's subpower bound is stronger.

**Reduction.** As in §1 it suffices to treat `Y=1`. Apply §2's counting paragraph with BP Theorem 1.3 as in §8. The non-polynomial strata already cost `≪H^ε` in total; by rigidity on the fixed surface (d may depend on ε), all polynomial curves that must be treated after undoing dilation belong to one fixed finite list. On such a curve the rational parameter denominator divides a fixed integer times b by §8. Here b is supported on S and `b≤H`, so there are `H^{o(1)}` possibilities for b by the same Rankin estimate as for the dilations. By §8's homogeneous argument it suffices to prove `U+V≥12` at every curve with a counted smooth point, with `P/Q=w=J/x^d`. For §3 use the primes of n as S, and divisor-many choices for splitting `nx` as usual, reducing exponent slack if necessary.

**Degree lemma without the cap.** Use §7 notation `K,U,V,D,F`, but now `PQ|x^d` with arbitrary d. We still have positive polynomials, `x−1|P+Q`, `U≥K`, all roots of `PQ` among those of x, and

    2 ≤ deg D ≤ max(U−K,V).

Indeed `x−1|P+Q` gives `U≥K` by positivity. P is nonconstant, with roots among those of x and none real, hence `deg D≥2`. Also `D|F+Q` as before and `F+Q` is strictly positive on ℝ. Only the lower bound `U/3` has been dropped. The irreducible and quartic arguments remain verbatim: for `K=4` the sum of absolute exponents in the signed monomial is bounded by `(U+V)/2≤5` when seeking a contradiction. For `K≥6, U=K`, `V=0` is impossible since `deg D≤V`. At `U=6, deg D=2` we still have `P=f³` by degree, since the irreducible quadratic D accounts for all distinct roots of P. Add only `(U,V)=(8,2)`: then `D` is quadratic, `P=f⁴` with f positive quadratic, `F=1` after normalization and `1+Q` proportional to f. A zero of Q makes f a positive constant, contradicting `1+f⁴=0`. In `(6,4)` every use of `P/D|D` at degree four still holds: `P/D` is an irreducible quadratic (no real roots) with all roots among those of D.

Consider `U>K≥6`, still with `U+V≤10`. At `deg D=4` only `(K,U,V)=(6,10,0)` remains. In §7's case of distinct quadratic factors of D we must now allow exponents 4 and 1 in P. But then `P/D` is proportional to `f³` for one factor f, so `h+c` is proportional to f, and at a zero of h this makes f a positive constant, contradicting `h|P/D+c`. The other cases with degree four were already excluded.

It remains that D is quadratic and P is a positive constant times `D^{U/2}`. If Q is constant, normalize it to one. For `U−K=2`, F is quadratic and `F+1` proportional to D, so a zero of F contradicts `P+1=0`. For `U−K=4` we have `U=10,K=6`. Apply the quartic argument of §7 to **`F+1`**: replace §7's quartic x by `F+1=Dg′`, f by normalized D, and `x−1` by F. Both quadratic factors are positive, `F|P+1` with P proportional to `D⁵`, and F equals −1 at the roots of D. Thus `F+1` cannot be 2-integral at a rational parameter. But `P=(x−1)F−1`, and at each root of P both factors `x−1,F` equal −1 since x vanishes there. The local law of SWITCH §2 with the two nonconstant factors `x−1,F` and product minus one P implies F is 2-integral whenever `x−1` is. Contradiction since b is odd. This branch is real: as replayed in review L, put `f=11t²−2t+12/11`, `P=(11f/8)⁵`, `F=((10+121t²)²−20)/64`; by expansion `F|P+1`, giving the degree-six polynomial `x=1+(P+1)/F` divisible by f.

**The last curve.** For nonconstant Q the only remaining case is `(K,U,V)=(6,8,2)`. Normalize `P=f⁴` with f a positive quadratic and `F+Q=c f` with `c>0`. Thus `xF=f(f³+c)`. The irreducible quadratic Q divides x by the root condition, and F is coprime to f since otherwise `f|Q`, against coprimality. Thus `FQ|f³+c`. Set `g=f/c^{1/3}`, so `F+Q=c^{4/3}g` and `FQ|g³+1`. In real affine coordinates `g=a(1+z²)`, `a>0`. The three real monic quadratic factors of `g³+1` are one with no linear term (from `g+1`) and the other two of the form `z²±bz+h` with `b≠0` (from the conjugate nonreal values `g=exp(±ιπ/3)`). All are distinct since `g³+1` has simple zeros. The sum condition forces F,Q to be the latter two in some order, with equal positive leading coefficients, and `h=1`. At a root ζ of one of them the real part and modulus of `g(ζ)` are `ab²/2` and `a|b|`, so `a=1, |b|=1`. After reflection take `Q=c^{4/3}(z²+z+1)/2`. Thus

    x=2g(g+1)(z²+z+1),      w=2g⁴/(z²+z+1),      g=1+z².

The affine z is rational over ℚ by the centre of P and the linear coefficient of Q divided by its value there. At a rational parameter with `v₂(z)<0`, x has negative 2-valuation. Otherwise `v₂(x)=2` (exactly one of g and `g+1` is twice an odd unit), yet `v₂(w)` is odd, even if w was inverted. This violates (1). This proves the lemma and the theorem.

**Without the dyadic clause the last curve really pays the relaxed test** (reviews L,M). Indeed `(x−1)(z²−z+1)=2g⁴+z²+z+1`, and g and `z²+z+1` are coprime even at integral z. Thus `J,L,G` are polynomial for `d≥4`. At positive integral z all §1 conditions with `S=∅, Y=1` hold except the parity clause: the primes of w divide x and `w≡−1 mod x−1`. This gives `≫H^{1/10}` pairs since `B(w)≍z¹⁰`. Even in a remainder test one can take `m=2n, X=x/2` at any fixed odd n: `R=x−1, Z=X` and still `rad B(w)|Z` since `4∥x`. For example at `z=1`, `x=36,w=32/3`. Thus the restriction `4|m` cannot simply be dropped.

## 10. Simultaneous feasibility on a positive proportion of all labels

**Theorem.** Assume Dirichlet GRH. Fix `0<δ<1`. For primes `p≡1 (4)` tending to infinity and `p^δ≤T≤p/2`, take the uniform distribution on

    T<R≤2T,   R≡3 (4).

With probability **at least** `1/8−o_δ(1)`, all three minima in §5 are finite. Here `o_δ(1)` is uniform in T. In fact finiteness on S forces `(p/R)=−1`: the primes of `(R+1)/4` all have positive Jacobi sign by reciprocity, also for composite R, whereas (4) requires a divisor with negative sign since R differs from M by a square and `R≡3 (4)`. Thus under the additional BP input of §5, for every fixed `0<η<1`, all three minima lie in `(T^{1−η},T^{1+η}]` on at least this proportion. We do not claim an exact limiting probability for finiteness. For full generation of the 2-primary part the limiting probability is exactly 1/8, as proved below. The labels need not be prime or squarefree. Finiteness does not mean payment: the following argument generates the required **square classes**, not the required residues of actual divisors.

**Setup.** Put `L=log log p`, `W=(log p)^{10}`, `Q=T^{1/L³}`, `D=T^{1/L}`. Use primes `W<q≤Q` not dividing `p(p²−1)`. Write `r₀,r_X,r_Y,r_S` for the numbers of these primes dividing respectively

    R,        R+p,       pR+1,       R+1.

For any R use the binary vector of Legendre signs of an R-unit at the distinct primes of R, with bit 1 denoting a minus. Its parity functional weights each coordinate by the exponent of that prime in R, reduced modulo two, and reads the Jacobi symbol. At X and Y the r primes have parity given by `(p/q)`; at S they have parity zero, by reciprocity as in §5. We prove two assertions:

1. With probability `1/8+o_δ(1)`, `(p/R)=−1` and each of `r_X,r_Y,r_S` exceeds `ω(R)+L^{1/4}`.
2. Outside `o_δ(1)` of the labels, **whenever** the corresponding count exceeds this threshold, the vectors of those primes span the entire space on X or Y, or the parity kernel on S.

Together these suffice by (4). On X,Y use a squarefree product g of the primes to match the vector of −1. On S additionally use p, which supplies the missing parity. Then `−g` is a unit square at every prime of R, hence modulo M in (4). All the primes used divide the corresponding actual Z; p is not one of the counted primes.

**Size race.** The four counts, centred at L and divided by `√L`, converge jointly to independent standard normals. Indeed the four roots in R are distinct modulo each eligible q. With independent trials across q and probability `1/q` for each one of the four mutually exclusive alternatives, the mean per count is `L+O_δ(log L)` by Mertens (discarded primes above W dividing `p(p²−1)` have reciprocal sum `O(log p/W)`). The covariance matrix divided by L tends to the identity, since the total cross terms are bounded by `∑1/q²`. Apply the bounded-summand Lindeberg theorem and Cramér–Wold; all fixed moments converge as well, e.g. by the uniformly bounded exponential moments of the normalized sums by independence and Taylor expansion. For the actual counts, CRT gives error `O(1/T)` per product of indicators in any fixed moment, including the class mod 4, with incompatible products zero. Even `O_j((1+L)^j(1+Q)^j/T)` tends to zero at each fixed order j. This proves convergence by the method of moments. Also `ω(R)−r₀=o(√L)` in probability by Markov: the expected omitted count is `O_δ(log L)` by Mertens below W and between Q and `2T`, with `O(1/T)` rounding per prime. Hence the probability of the three strict inequalities is `1/4+o_δ(1)` by symmetry of the four normals and absence of ties.

**Exposing the largest prime.** Outside `o(T)` integers in the dyad, `R=a b` where b is the largest prime factor, `b>D`, and `b∤a`. Indeed `∑_{q≤D}∑_{j≥1,q^j≤2T} log q · ⌊2T/q^j⌋ ≪ T log D` by the elementary Mertens estimate, and every D-smooth R contributes at least `log T`. Large squares cost `≪T/D` by summing `2T/b²`. For each odd `a≤2T/D` take primes b in the interval

    max(T/a,D,P⁺(a)) < b ≤ 2T/a,        b≡3a mod 4

(with `P⁺(1)=1`, empty intervals omitted). Then `ω(R)=1+ω(a)`, and `r₀` is fixed. Omit q dividing a from the other three counts; they cannot occur. For each remaining q, each of X,Y,S specifies one distinct reduced residue of b modulo q, since a is invertible there. In addition track the sign `(p/R)=(p/a)(b/p)`.

We can replace the three marked subsets of q, jointly with the sign, by the following independent-prime law, with total error `o(T)` in counts **summed over a**, even for arbitrary events depending on a. Weight each interval by half its logarithmic integral. Use an independent fair sign, and at q each of X,Y,S with probability `1/(q−1)` (mutually exclusive), no mark otherwise. To prove this, a prescription of distinct marks at j distinct primes has the stated product weight (and factor 1/2 for prescribed sign), with error

    O(√(2T/a) log²(pT))

by the Dirichlet GRH prime estimate for progressions, twisting also by the nonprincipal character at p for the sign. Indeed the progression modulus is coprime to p, and for `j≤⌈100L⌉` the total modulus including p is at most `4p Q^j≤p³` for large p. Endpoints b=p cannot occur since `R≡3 (4)` and `R≤p` with p prime `1 mod 4`.

For clarity, let `J=⌈100L⌉`. Summing the absolute errors of these inclusion probabilities through order J, even with a weight `2^j`, costs

    ≪ T D^{−1/2} log²(pT) (1+6Q)^{J+1} = o(T).

To pass to exact mark sets of size i<J, exclude additional marks by Bonferroni through total order J; the difference between the two adjacent bounds, summed over such sets, is at most `2^J` times the sum of order-J inclusion counts (each J-set has at most `2^J` subsets). The mass with at least J marks is bounded by the same order-J sum. For the product law this weighted bound is `≪(6L+O_δ(log L))^J/J! = o(1)` per unit weight. Total interval weight is `O(T)` by the order-zero estimate. These bounds prove the replacement, including the reverse transfer for events in the actual counts. In particular the fair sign halves the size-race probability, proving assertion 1.

**Ranks.** On each fixed interval describe the vector by its `ω(a)` bits at the primes of a and its parity; these are coordinates because b occurs once. For a mark q the vector in these coordinates is independent of the actual b: its bits are determined by `(q/l)` at primes `l|a` and by the parity rule above. Write `λ_q=1/(q−1)` over the remaining q. For each face separately, conditional on exactly r of its marks under the product law, the unordered marked set has the distribution of r independent q draws with weights proportional to `λ_q/(1−λ_q)=1/(q−2)`, conditioned to be distinct. For `r≤J` the conditioning costs `1+o(1)` uniformly by the union bound on collisions (total weight `∼L`, largest individual weight `≪1/W`).

Any nonzero linear functional on the indicated space or kernel has sign `(q/d)(q/p)^e` with d a squarefree divisor of a and e either zero or one (only zero for S), not both `d=1,e=0`. This is a nonprincipal quadratic character of conductor at most `ap` since p is prime to a. With the indicated single-draw weights the sign has mean `o(1/L)` uniformly: partial summation of the GRH estimate as in §5 gives numerator `≪ log²(pT)/√W`, plus `O(log(pT)/W)` for omitted primes and the change from `1/q` to `1/(q−2)`. Thus the chance that all r draws vanish under this functional is at most `(1+o(1))2^{−r}`, including distinctness. A union bound over at most `2^{ω(R)}` functionals costs `o(1)` when `r>ω(R)+L^{1/4}`. Larger r than J have negligible mass as above. Sum over the three faces and use the replacement to obtain assertion 2. This completes the proof.

**A sharp generation statement.** Relative to Dirichlet GRH, a proportion `1/8+o_δ(1)` of the labels have the following property simultaneously for X,Y,S: the subgroup generated by the primes of the respective budget Z contains the **entire Sylow 2-subgroup** of `(ℤ/R)×`. This is equivalent to spanning all `ω(R)` Legendre coordinates. Indeed the kernel of the vector map is the squares by CRT and lifting at odd prime powers. For a finite abelian group, a subgroup surjects modulo squares iff the quotient by that subgroup has odd order. Full span gives (4)-finiteness by matching the vector of −1 with a subset product. In this generation statement one may even require the property after arbitrarily deleting up to `L^{1/5}` distinct prime factors other than p from each budget.

For the lower bound, assertion 2 supplies the span at every face on the stated event up to negligible exceptions (include p on S). At `r≤J`, the additional union bound over deletion choices on the r draws costs at most `(1+J)^{1+L^{1/5}}` and each deleted draw loses at most a factor two in the bound `2^{−r}`. This combined loss is `2^{o(L^{1/4})}`, absorbed by the rank margin. No deletion assumption is needed for the upper bound. Even with **all** primes available, S requires `(p/R)=−1`. On each face, `ω(Z)−r_i` for `i=X,Y,S` is `o(√L)` in probability: p and 2 contribute at most two, primes larger than T contribute `O_δ(1)` by size, and the expected omitted count up to T is `O_δ(log L)` by the same reciprocal-sum estimate as for `r₀` (a prime divisor of `p²−1` above W costs negligible reciprocal sum). Each odd prime up to T requires just one residue in R. Full span requires `ω(Z)≥ω(R)`. Hence, up to negligible exceptions, every `r_i≥ω(R)−L^{1/4}` by the expectation estimate and Markov. The same normal comparison and fair-sign replacement give the upper bound `1/8+o_δ(1)`.

**Generation versus payment.** On every such label, each face admits a positive rational `w≡−1 mod R` supported on its own Z, since −1 has order two. But additionally CONDITIONAL on BP Cor. 1.4 via §3, for each fixed A, at most `O_{A,ε}(p^ε)` labels in this dyad have **any** such word of cost `B(w)≤p^A` on even one face, for each ε>0. Indeed take height `H=max(4p³,p^A)` and reduce the exponent in §3; on each face distinct labels give distinct first slots. Thus on a proportion `1/8+o_δ(1)` of all labels one has simultaneous full 2-primary generation and still every supported representative of −1 on every face costs more than `p^A`. Fix A before sending p to infinity. In particular with `A=2` no face pays there (`Z≤p²`); this says nothing against a rare paying label elsewhere.

## 11. Height loss without BP

The separation in §10 need not depend entirely on the conjectural upper bound. Keep `p≡1 (4)` prime and `R≡3 (4)`, `T<R≤2T`, `p^δ≤T≤p/2` as in §5. Count labels admitting a supported `w≡−1 mod R` (positive, `rad B(w)|Z`), still with **no cap on exponents beyond the cost bound**.

**Theorem.** For any fixed `A≥1`, at cost `B(w)≤p^A` there are `≪_{A,δ} T^{1−η}` such labels on S and, if `T≥p^{1−η}`, on X, for some `η=η(A,δ)>0`. We can also count the words, not just labels. This holds at every prescribed sufficiently large p. If `1≤A=A(p)=o(log log p)`, the label bound is `o(T)` on S and on X with `T=p^{1−o(1)}`. On Y both statements hold instead averaged over primes: for `P<p≤2P` and common `P^δ≤T≤P/2`, count pairs `(p,R)` with the same conditions except the lower cutoff is `P^δ`. At fixed A even counting words gives `≪_{A,δ} (P/log P) T^{1−η}` pairs with multiplicity; for `1≤A=A(P)=o(log log P)` the number of pairs admitting a word of cost `≤p^A` is `o(PT/log P)`. All these upper bounds are unconditional.

**Eliminating a whole group of factors.** Write `N=(R+1)/4,(R+p)/4,(pR+1)/4` respectively on S,X,Y, so `Z=pN,pN,N` respectively. Use a common integer e assigned to the copies of primes in D, including possibly zero. We allocate by rounding in the fixed-A proof and use `e=v_q(w)` for a single copy `D=q` in the growing-A proof. We need the following elementary reduction. Given any divisor `D|N` and integer e for which

    m=N/D,     w=D^e v,     rad B(v) | pm  (S,X),   rad B(v) | m  (Y),

and `|e|≤E, B(v)≤p^F`, one gets the divisor test

    R | num(1+v (c/(4m))^e),       c=1,p,1  on S,X,Y.

Indeed `4N≡c mod R` and `gcd(pN,R)=1` by the formulas and `R<p`. Thus every denominator is a unit modulo R and the dividend is positive. Its size is `≤p^{O(1+E+F)}`. Thus for each fixed m on S or X (p fixed), the count of words and labels in this reduction is

    ≪ exp(O((1+E+F) log p / log log p))                           (5)

in the ranges used below, `1≤E+F≤(log log p)²`. The number of possible v is bounded by (5): with `k=ω(pm)≪log p/log log p`, the sum of absolute exponents at the **largest** primes (those above `√log p`) is at most `2F log p/log log p`, so count by signed weak compositions into k parts. The `≤√log p` primes each take `O(1+F log p)` values. For each v and e apply the ordinary divisor bound to the displayed dividend, and recover D from R,m. On Y the dividend and v are independent of p given m (use `2P` for height bounds). The same estimate with P counts `(R,v,e)`; for each of these there are `O(P/m+1)` choices of p by `pR≡−1 mod 4m`.

**Fixed A.** The following detail is essential: when a prime has high multiplicity in N, repeating its exponent for every copy need not be affordable. Instead allocate for each `q^a∥N` the integer `v_q(w)` as a sum of a integers of the same weak sign, each the floor or ceiling of `v_q(w)/a`. Group the individual copies by their allocated integer. The total weighted cost (absolute allocation times `log q`) is at most `A log p`. Since `log N≥(δ/2) log p` for large p, at least half the log mass lies at absolute allocation ≤`4A/δ`. One such group has product `D≥p^ρ` for a constant `ρ=ρ(A,δ)>0`. Its integer allocation e satisfies `B(w/D^e)≤B(w)`; if the residual exponent at q is nonzero then q has a copy left in m. Thus (5) applies with E,F bounded. On S sum over `m≪T p^{−ρ}`, on X over `m≪p^{1−ρ}`, on Y over `m≪PT P^{−ρ}` with the extra factor `P/m+1`. The Y total is at most `P^{o(1)}(P log P+PT P^{−ρ})`. These bounds suffice, e.g. after decreasing ρ below δ, take `η=ρ/4`.

**Growing A.** Let `L=log log p` (replace p by P on the averaged side) and `α=(A/L)^{1/4}`, enlarged on X if needed to at least `2 log(p/T)/log p`. Thus `α=o(1)` and `α log p` dominates `log log p`. Except on `o(T)` labels, N has a prime `q>p^α`. Indeed a row supported below that threshold contributes `≥(δ/2) log p` to the sum of `log q` over its small prime factors counted with multiplicities. Across the dyad this sum is

    ≪ T ∑_{q≤p^α} log q/(q−1) + O(p^α log p) ≪ T α log p,

by counting solutions for R modulo each prime power up to `p³` and Mertens. This holds on Y even at fixed p (average using `P^α` as cutoff). For a label with such a prime take `D=q`, `e=v_q(w)`, leaving `F≤A`, `|e|≤A/α`. Then (5) is `p^{o(α)}` since `A/(α² L)→0`, and `(1+A)/L=o(α)` as well because `α≥L^{−1/4}` and `A/L≤α⁴`. Repeat the sums with ρ replaced by α. They are negligible compared to T or `PT/log P` respectively; the discarded smooth labels were few by the preceding estimate and the prime number upper bound. This proves the theorem.

This is a bound on **supported words**, not a new global record on payments: for instance the Elsholtz–Tao `p^{3/5+o(1)}` bound for actual solutions already beats the resulting `T^{1−η}` for paying labels at `T≍p` (each label identifies a distinct first slot on a given face).

**Corollary (PROVED rel. Dirichlet GRH via §10 for generation; exclusion unconditional).** On the full scales `T=p^{1−o(1)}` the simultaneous `1/8+o(1)` generation result still holds after insisting that there be no supported word on **either X or S** even at cost `p^{A(p)}`, for any fixed choice of `A(p)=o(log log p)` as above. Extending this last exclusion to Y at **every** prescribed prime is not justified by the average. None of these savings rules out exceptional paying labels.
