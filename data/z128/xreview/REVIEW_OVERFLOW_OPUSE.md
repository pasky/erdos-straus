# Hostile independent review: z128 OVERFLOW §8 and §0 delta (candidate 5d1c22c8a)

Reviewer: Claude Opus (author lab: Astra/GPT); cross-lab per AGENTS §3. Scope is only §8 and the §8 lines of §0 and the
STATUS delta. §§1–7 and the first STATUS sentence are **not** audited here.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and scope; none is a gap in the proof. No CLAIMED proof of ES.
I found no major flaw.
**Triage:** RECORD (a minor repository-comparison qualifier, unconditional only) is acceptable. Under GRH, z85 A
already gives a prime-power root with polylogarithmic shift.

## 1. What was checked line by line

Every check below was done by hand unless marked [replayed].

1. **Packet algebra.** With `x=(p+k)/4`, `w=q^H`, `y=px(1+w)/k` and `z=y/w`, one has `1/x+(1+w)/y=1/x+k/(px)=4/p`. The
   proof needs `(k,px)=1`. This holds because the pool primes `t≤2X` are polylogarithmic, `t∤p`, and `t|x` would force
   `t|p`. It also needs `q∤k`, which holds because `k≡−p≢0 mod q`.
   * `v_q(y)=v_q(x)=1` because `q∤p,k,1+w`. Hence `den z=q^(H−1)` exactly, `r=q^((H−1)/2)`, `rad r=q|y` and
     `(r,2p)=1`.
   * H is odd, so `H−1` is even, and `e=(H−1)/2≥1`.
   * `log(1+e)≤log H≪(log X)^C≍(A log U)^C≤(C' log log p)^C`. ✓ [replayed: 71 toy packets exact, see §3]
2. **Signs.** For `t≡3 mod 4`, `(t−1)/2` is odd, so reciprocity gives `(q/t)=(−1/q)(t/q)`. Therefore `η(t)=σ=−(−1/q)`
   is equivalent to `(q/t)=−1`.
   * Euler's criterion then gives `q^H≡(−1)^{H/((t−1)/2)}=−1 mod t`, because the quotient is odd: H is odd.
   * Since k is squarefree, `k|1+w`.
   * `η(−p)=(−1/q)(p/q)=(−1/q)(q/p)=σ` uses only `p≡1 mod 4`.
   * `l=2j−1` is odd, so `σ^l=σ` and the target lies on the compatible coset. ✓ [replayed: 5857/5857 sign instances]
3. **Moment (8).** The characters mod a prime q are primitive. The h-fold product has length `(2X)^h≤(2X)^j≤Q^(2−γ)<Q²`.
   * The multiplicity `a_n≤h!` (multinomial), so `Σa_n²≤h!Σa_n=h!P^h`.
   * The large sieve gives `≤(N+4Q²)h!P^h/P^(2h)≪Q²h!/P^h`.
   * Exponent: `h log P−h log h ≥ (2−γ)U((.5+γ)−1/A)(1+o(1))−O(log X)`. This is `>(1+γ)U`, because
     `.5γ−γ²>.49γ>(2−γ)/A` for `γ<.01`, `A>10⁴/γ`. ✓ [replayed on a γ-grid]
   * A larger P only helps.
4. **Discard.** Markov removes `≤Q^(1−γ/2)` primes, with reciprocal mass `≪Q^(−γ/2)` per dyad, summable.
   * On the survivors, `|μ(η)|≤Q^(−γ/(4h))=exp(−γU/(4h))`, where `U/h≍A log U`. This is `U^(−Ω(1/…))`, tiny, so
     `(1−|μ(η)|)^(−2h)=O(1)`.
5. **Restricted means.** `μ′(χ)=(μ(χ)+σμ(χη))/(1+σμ(η))` is correct (indicator `(1+ση)/2`).
   * For χ ranging over `χ≠1,η`, `χη` ranges over the same set, so the bound is `≤4^h(1+o(1))Q^(−γ/2)`.
   * `exp(O(h))=Q^(O(1/(A log U)))=Q^(o(1))`. ✓
6. **Inversion.** The terms `1,η` give exactly 2 on the coset, since `μ′(η)=σ` identically on the restricted pool.
   * The remainder is `≤Σ|μ′|^l≤Σ|μ′|^(2h)` for `l≥2h`, using `|μ′|≤1`. Here `l=2j−1≥2j−4=2h`. ✓
   * The bound is uniform in the target class. This matters, because the target `−p` varies with p.
7. **Repeats.** There are `≤l²` pairs, each with probability `1/P′`. Conditionally, `2j−3≥2h` free draws remain, giving
   `O(1/q)`.
   * Total: `O(j²/(P′q))`, with `j²/P′≤U²/X^.5→0`. ✓
8. **`q²` exclusion.** The product of the last `j−1` draws is `≤(2X)^(j−1)<Q²<q²`. So at most one integer lies in the
   required class mod `q²`.
   * Its probability is `≤(j−1)!/P′^(j−1)`. Compared with (8), the ratio is `≥2^(−j)(1−o(1))^j·P/(j−1)`, which is
     `Q^(−o(1))`. Hence the bound is `≤Q^(−1−γ+o(1))=o(1/Q)`. ✓
   * This replaces z81 Lemma I's `F` factor legitimately.
9. **Assembly.** `P(hit ∧ distinct ∧ ¬q²) ≥ (2−o(1))/(q−1)−o(1/Q)>0`.
   * k is squarefree and `≡3 mod 4` (odd count of primes `≡3 mod 4`), so `4|p+k`.
   * `k≤(2X)^(2j−1)<Q^(4−2γ)<q^(4−2γ)`.
10. **Choosing q.** The Burgess–Mertens step works with `y=p^(θ(1+γ/8))`.
    * Nonresidues `≤p^(1/4+ξ)` have density `1/2+o(1)`. Those with a prime factor `>y` cost
      `log((1/4+ξ)/(θ(1+γ/8)))=1/2+log(1+4ξ)−log(1+γ/8)`.
    * So the negative primes in `[ℓ,y]` have reciprocal mass `≥log(1+γ/8)−log(1+4ξ)−o(1)>0` for `4ξ<γ/8`. ✓
    * The discard set and the threshold `Q₀` (where all the o(1)'s are uniform in q) depend **only on the dyad, not on
      p**. This is the key legitimacy point, and it holds: the pool depends on Q, the filter on q, and only the target
      class on p.
    * `(4−2γ)(1+γ/8)=4−1.5γ−γ²/4<4−γ`. ✓ [replayed]
11. **Fallback.** For `ℓ≤2Q₀`, a bounded number, z81 Cor. P at `s=ℓ` applies. Its proof handles `s≡3 mod 4` via `F_5`
    or `F_13`.
    * It gives a root that is a power of ℓ, bounded exponent and bounded shift `O(ℓ^(L+12))`, which is
      `≤p^((4−γ)θ)` eventually.
    * ℓ is odd since `p≡1 mod 8`. ✓
12. **Handling `q≡3 mod 4`.** z81 Lemma I needs `s≡1 mod 4`. §8 handles both classes through σ, and this is correct.
13. **Closing paragraph.** It checks out: `k=Q^((4−2γ)(1+o(1)))>q+1`, so a payment with one copy is impossible. The
    F1/F2 screen language is accurate.

No step uses pooling across shifts, a p-distribution statement or GRH. The only averaging is over the auxiliary q and
the draws.

## 2. Required fixes, by location

* **R1 (§8 Theorem, "a packet as in (1)").** Equation (1) also contains `k≤p^(θ+ε)`, `ω(r)≤N`, the size bound on root
  primes and the N-dependent log-cap. All of these are replaced or dropped here. Say instead: "satisfying the identity,
  `den z=r²`, `(r,2p)=1` and `rad r|y` of (1), with (7) in place of its remaining lines". Also note that in the fallback
  `r=ℓ^e` with `e≥0`.
* **R2 (§0 "Label and scope (§8)").** "its inputs above" should name the inputs:
  * Gallagher (G) as qualified in H4 §5, the dispersion estimate of z85 §§1–2, and PNT, all via Lemma S;
  * z81 P **rel. effective Linnik**;
  * "no effective onset" (Lemma S/Gallagher). The same holds for the onset of `Q₀`.
* **R3 (STATUS delta, second sentence).** Add "unconditional; under Dirichlet GRH z85 A already gives a prime-power root
  with polylogarithmic shift". Without it, a reader of STATUS alone could take `p^((4−γ)θ)` as the frontier for
  prime-power roots.
* **R4 (§0 Review line).** Record this review. A cross-model review exists only for §8; the §§1–6 parts remain
  "cross-review owed" unless reviewed separately.

Optional clarity points:
* In the `q²` bullet, state `(2X)^(j−1)<Q²<q²` and the `P′` versus `P` margin `2^(−j)=Q^(−o(1))`.
* In the Burgess step, state `4ξ<γ/8` and that the discards and `Q₀` are p-independent.
* §8 reuses γ (§2 sets `γ=δ`) and h (z85 S's h is §8's H). Say "§8 uses its own γ, h".

## 3. Replay (exact coverage)

* `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, `timeout 90`, scratch directory from `mktemp -d`,
  one process, under 1 GB.
* (a) On 1000 values of `γ∈(0,.01)`: `(2−γ)(.5+γ−1/A)>1+γ` with `A=10⁴/γ`, and `(4−2γ)(1+γ/8)<4−γ`. No failures.
* (b) The sign identities `(q/t)=−1⇔(t/q)=σ` for `t≡3 (4)`, and `η(−p)=σ` for `(q/p)=−1`, `p≡1 (8)`. Ranges: odd
  primes below 400 and `p<2000`. 5857/5857 pass.
* (c) Toy packets.
  * Inputs: the first 25 primes `p≡1 (8)` from 17 upward; up to three nonresidues `q<60` each, in both classes mod 4.
  * Pool: primes `t<48`, `t≡3 (4)`, `(q/t)=−1`, with `H=3·lcm((t−1)/2)`.
  * Search: odd-size distinct products `k≡−p (q)`, `k≢−p (q²)`.
  * Checks: exact Fraction identity, `den z=q^(H−1)` and `v_q(y)=1`. 71 packets, 0 failures.
  * The toys check the algebra and valuations only, not the asymptotic analysis.

**Not checked:**
* Lemma S itself (relied on as previously reviewed in `data/z85/xreview/`);
* z81 Cor. P beyond its statement and the proof sketch;
* the comparisons with z120 SYNTHETIC P and z127 LEAST;
* §§1–7 and the first STATUS sentence;
* external priority.
