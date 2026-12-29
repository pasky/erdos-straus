# REVIEW_HINGE_OPUSF — hostile Opus audit of HINGE §5 (two power drops) at `0565630e4`

Reviewer: Claude Opus (cross-lab to the Astra author). Target: `notes/z132/HINGE.md` at `0565630e4`, diff `4a3e5c3b1..0565630e4`.
In this range the lane note changed only in §0 (Result and Label) and the new §5. No lane scripts or data changed.
Audit scope: §5 line by line, its interfaces with §1 (equality row), §2 (lock plus the new uniqueness extension), §3 (unit
model, BV transfer, weighted Cauchy–Schwarz) and CHARGE §3 (unrestricted lock), and the §0 changes.
**Not re-audited:** §§1–4 beyond these interfaces, the CHARGE §3 proof (reviewed in CHARGE A–D; I re-checked only its
statement and hypotheses (2) at the §5 level), and the cited analytic theorems (BV, PNT/Mertens in a fixed AP). I did no
priority audit.

**Verdict: ACCEPT-WITH-FIXES** (form and scope only). Every identity, congruence and lock interface in §5 checks by hand,
and the second-moment argument is correct: conditional independence, both BV uses, the c and q weights, the transfer to actual
primes and the averaging over λ. I found no CLAIMED proof of ES and no major flaw. Triage NULL and STATUS delta none are
correct, and arguably generous: the chain decorates a prime that the supply data already pays.

## 1. Arithmetic of the chain (9)–(11), line by line

* **(10) and the middle level.** `p=8rtq−v`, `v=r+2q`. Then `(p+k)/4=(8rtq+4r²t)/4=rt(2q+r)=rtv=x` ✓ with `k=v+4r²t` in (1),
  using `G=r, d=t, y=2r, h=1`. `v≡3 (4)` because r≡1 and q is odd. Then `p≡−v≡1 (4)` and `k≡v≡3 (4)` ✓. `0<k<p` holds since `4r²t<8rtq` ✓.
  `(2r,v)=1` because v is odd and `(r,2q)=1` (q is a prime above r) ✓. The third denominator `prv/(4r²)=pv/(4r)` has odd numerator, so it is nonintegral ✓.
  The lift is `F=r, u=dy=2rt`, with `a=(2rt,tv)=t(2r,v)=t`. So the credit is rt and the debt 2r ✓.
* **§2 hypotheses.** G=r is squarefree, `(G,v)=1`, `v>1`, and `G,v,y≤p^.06` ✓. Also `4Gv−Y=4r(r+2q)−4r²=8rq>0` ✓. §2's final step
  "`Y|Gz²` ⇒ `y|z`" holds for even y too: valuationwise `2e≤g+2f` with `g≤1` gives `e≤f`. So the minimum is 2r ✓.
* **Uniqueness extension (new, in §5).** In §2's large-a branch, equality is `YFV²=Gv²z²`, and `z=y` at a minimizer, so
  `FV²=Gv²`. Squarefreeness of G gives `F=Gb², bV=v`. Then `x=FaV=Gbav=Gdv` gives `ab=d`. Since `(d,v)=1` (by p prime and
  `p=(4Gv−Y)d−v`, `v<p`), b=1, which recovers `F=G, a=d, V=v, u=dy`. The large-V branch and Type I admit no competitor at all with
  `z≤y` (§2: `Y|G` is impossible, and the Type I dividends are positive and below k). So the minimizer is unique ✓. The argument
  is correct, but it amends §2's statement from inside §5 (fix F5).
* **Final lift at k′=v.** `x′=(p+v)/4=2rtq` ✓, `p+4tr²=v(4rt−1)` ✓, and `a=(r,2rq)=r`, so the credit is rt and the debt 1. The
  quotient is `(2q+r)/v=1` ✓. The payment identity `(p+2q+r)/(2prtq)=4/p` ✓, and the shared denominator `pC=prt` ✓.
  §1 equality row: `hk′=v`, `R′=dY/4=tr²`, `R′|C²=r²t²`, `(p+4R′)/(4C−1)=v` ✓. "Price" 2r²t = credit × debt at the middle
  level, and it is not wholly paid ✓.
* **First level (11).** `λ≡3 (8)` is needed twice: once for `k₀≡3 (4)`, and once so that `(λ+1)/4` is odd, which is compatible
  with `2|W`. `λx₀=p(λ+1)/4+W²` ✓, so a common prime of x₀ and W divides `p(λ+1)/4`, which is excluded ✓. The phrase "and λ∤W" is
  superfluous, since `λ|W` would force `λ|p`. CHARGE §3 applies with `g=1, U=W, D=1, t=λ, R=W²`, and `x₀/k₀<(λ+1)/4`. Both
  left sides of CHARGE (2) are `O_λ(W^8)=O_λ(P^.096)`, far below `k₀≍p/λ` ✓. So the minimum is W, the minimizer is Type II with
  `Gu²=W²`, `G=b²`, `b|D=1`, and it is unique ✓.
* **Link and factors.** `2c|t` gives `W=2rc|rt` and `2r|rt` ✓. The drop factors are `c>P^.006` and `2r>2P^.002>p^.002` ✓.

## 2. Supply: the hostile points

* **(12)/(13) encoding.** `2c|t` ⇔ `16rcq | p+r+2q`. Since q∤16rc, this splits into `q|p+r` and `2q≡−(p+r) (16rc)`. The
  second is equivalent to `q≡−(p+r)/2 (8rc)`, because p+r≡2 (4) makes (p+r)/2 odd ✓. This class is a unit modulo r (it is
  `≡−p/2`), modulo 8, and modulo c unless `c|p+r`, in which case there is no hit, because q≠c ✓. For each r there are exactly
  two c-classes modulo λ, namely `rc≡±s/4`, and taking one is fine. The r constraints are coprimality to λ, for solvability,
  and to `(λ+1)/4`, for (11) ✓.
* **Conditional independence.** Under the unit model conditioned on p (16λ), the coordinates p mod q, for primes q in
  `(P^.03,P^.04]`, are independent of each other and of the revealed p mod r and mod c. The ranges are disjoint and the
  moduli coprime ✓. Write `B=∑_q B_q` with `B_q=∑_r 1[p≡−r (q)]·N_{r,q}`, where `N_{r,q}` is the number of valid c and is
  deterministic given the revealed digits. At most one r hits each q, since `|r−r′|<q` ✓. The `B_q` are conditionally
  independent, so `Var(B|rev)≤∑_q E(B_q²|rev)=∑_{q,r}N_{r,q}²/(q−1)`, and `N²=N+2·#pairs` ✓.
  The decomposition `E(B−μ)²=E Var(B|rev)+E(S−μ)²` is used implicitly. It is correct but unstated (fix F4).
* **Pair term (c,c′ with common r,q).** The probability that p satisfies the tests mod r, c, c′ and q is at most
  `1/[φ(r)(c−1)(c′−1)(q−1)]`, while the factor at 16 is 0 or 1 and the λ-class constraint only lowers it ✓.
  The sum is `∑_r 1/φ(r) · ∑_q 1/q · (∑_c 1/c)² ≪ log P·1·1` ✓.
* **First BV (q-side, (14)).** The moduli satisfy `8rc≤8P^.012<P^.015=√(P^.03)` at the lowest dyad ✓. Each modulus occurs
  once, since c is the largest prime factor of 8rc ✓. Uniformity in p comes from bounding `∑_{r,c}|E(8rc,a_{r,c}(p))|` by
  `∑_Q max_a|E|` ✓. After partial summation, the dyadic error `(log P)^{−A}` costs one logarithm ✓. The main-term constant
  `log(4/3)·∑1/φ(8rc)` agrees with a direct CRT expectation: 1/4 at 2-adic compatibility, then `1/φ(r)`, `1/(c−1)` and
  `log(4/3)` ✓. `μ_λ(P)` depends only on the fixed class modulo 16λ, and it is `≍_λ log P` by Mertens in fixed APs mod λ and the
  positive density of allowed r ✓. The omitted mass satisfies `E≪∑_r1/φ(r)∑_c c^{−2}≪P^{−.006}log P` and is at most `μ_λ`,
  so `E(omit²)=o(1)` ✓.
* **Second BV (transfer to actual primes).** A single test has modulus `16λrcq≤16λP^.052`. A pair has modulus
  `≤16λ·rr′·cc′·qq′≤16λP^.104<P^{1/2−ε}` ✓. Incompatible pairs (same q, different r) contribute 0 on both sides ✓. The prime
  main term of a compatible pair, normalized by the primes in the fixed class, equals `φ(16λ)/φ(M)`, which is the model
  probability ✓. All six parameters divide M, so the multiplicity is `≤τ(M)^6`. Cauchy–Schwarz then needs `∑τ^{12}/n≪(log P)^{4096}`,
  which BV absorbs ✓. The errors must beat `μ²·#primes≍P(log P)` and do so for large A ✓.
* **Chebyshev and averaging over λ.** `P(B<μ/2)≪log P/(log P)²→0` in each class modulo 16λ ✓. For distinct `λ_i≡3 (8)`,
  the events `(−p/λ_i)=1` are independent with density 1/2 by CRT and PNT in APs. Fixing the list, taking the limsup in P
  and then letting the list grow gives density-one coverage, with no uniformity in λ needed ✓.

**Weak points that survive:** none affects correctness.

## 3. Replay (independent, mine)
`/tmp/hingeF.vQxmAw/toy.py` (scratch only, not committed, sha256 `958e8bd0…a79a6b2`), run with
`uv run --offline --no-project python`, `ulimit -v 2000000`, `timeout 90`, a single process and seconds of runtime.
Random toys used λ∈{3,11,19,43,59,67,83}, r≤57 (squarefree, ≡1 mod 4, coprime to λ(λ+1)/4) and c≤199 (prime). I took 36 instances
(seeds 1–3, 12 each) with p prime up to 4·10⁹ and `k₀<p`. For each instance I brute-forced all lifts of both types, with every
`F|x` and every `a|x/F`, at k₀ (z≤W) and at k (z≤2r). **All 36** have unique minimizer `(II,F=1,a=1,z=W)` at k₀ and
`(II,F=r,a=t,z=2r)` at k. The script also asserted all congruences, `0<k,k₀<p`, `(x₀,W)=1`, the exact payment identity and
the nonintegral third denominator. Caveat: none of the toys satisfies CHARGE (2) (the "CH2=False" flag), so they are
out-of-regime robustness evidence, not in-range tests. I ran no numerical check of the asymptotic count. I checked the
second-moment bookkeeping by hand only.

## 4. Required fixes (all form/scope; none changes a result)
* **F1 (§0 Scope).** The Scope line still describes only §3 ("parameter pairs", "the positive result"). It should add for §5:
  (a) the three levels are chosen jointly, and k₀ and k are linked only by the numerical divisibility `W|rt`, as in CHARGE §5.
  No denominator, shift or level is shared on the first arrow, and k₀ is an auxiliary λ-level constructed after the fact.
  (b) The supply data already give the elementary payment at k′=v, so the "drops" end in a payment that is an input, not a
  consequence. (c) Counts are of triples (r,c,q), not of distinct chains.
* **F2 (§5 Theorem).** "★" is undefined in HINGE. Cite its source (e.g. FORCE §1) or say "the classical two-divisor solution
  displayed below".
* **F3 (§5 Supply).** It opens with "a reduced class modulo 4λ" and later "fix p modulo 16λ". State the supply per reduced
  class modulo 16λ from the start.
* **F4 (§5 variance).** Make the identity `E(B−μ)²=E Var(B|rev)+E(S−μ)²` explicit. Write "p mod q is independent of the revealed
  digits", not "q is independent", and "p mod c is uniform and independent of p mod r", not "c is independent of r". Replace
  "independent of the fixed class" for the pair bound with "uniformly in the fixed class (the 2-adic factor is 0 or 1)".
* **F5 (§2/§5 interface).** The uniqueness extension modifies §2's statement. Either state uniqueness in §2 (for y>1, using
  `(d,v)=1`) or have the §0 Label cite "§2 with the uniqueness addendum in §5". Also note that Type I and the large-V branch
  admit no competitor with `z≤y`, which is the uniqueness argument's other half.
* **F6 (minor).** Drop "and λ∤W" in the coprimality sentence, since it is automatic. In the Theorem, say which "factors" exceed
  `p^.002`: the ratios c and 2r.
* **F7 (§0 Review).** Record this review once the fixes are applied. The fixes were not separately re-reviewed.

## 5. Triage
I agree with NULL for STATUS and STATUS delta none. §5 is a jointly chosen decoration of primes that the ★-type identity
(4)/(10) already pays, and it is no descent from arbitrary states. At most a WAVES line is warranted. No FRONTIER §6 line is needed
beyond any existing CHARGE §5 "numerical-divisibility link" entry. If one is added, merge it there, since the root cause is the same.
