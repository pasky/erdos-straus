# REVIEW_OVERFLOW_OPUSF — independent hostile cross-lab review of z128 OVERFLOW §8 and the new §0 delta

Reviewer: Claude Opus (Pi side agent z128-roverflowf), reviewing Astra-authored work.
Object: `notes/z128/OVERFLOW.md` at `5d1c22c8a` (read with `git show`), diff `b5f76135a..5d1c22c8a` (the note only; no
scripts or data in the diff). Scope: §8, the new §0 lines (Result §8, Label and scope §8, Triage, STATUS delta). §§1–6 were
not re-audited.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §8 checks line by line; I found no gap. The required fixes are about
statements and comparisons: the "as in (1)" reference, the GRH comparison, the size of γ, and the wording of the STATUS
delta. No CLAIMED proof of ES. ES remains open.

**Triage:** RECORD-qualifier, repository-only. Relative to z85 A it improves the unconditional shift for **prime-power-root**
packets at primes `p≡1 (8)`, at the same `(log log p)^C` log-cap scale, from `p^{O(1)}` to `p^{(4−γ)θ}`. Here
`4θ=e^{−1/2}≈0.6065` and γ is tiny. This gain holds only without GRH. It is not a cap improvement or a new kind of
result. Promote at most one compressed clause in the existing §1B capped-relaxation row (see F4), not a new row. WAVES
alone would also be defensible.

## 1. Line-by-line check of the §8 proof

Notation: `θ=1/(4√e)`, `U=log Q`, `X=⌊U^A⌋`, Lemma S pool `𝒯` of size `P≥X^{.5+γ}`, `j=⌊(2−γ)U/log 2X⌋`, `h=j−2`,
`l=2j−1`.

1. **Lemma S interface.** z85 CAP §3 Lemma S gives an odd `h_S` divisible by 3 with `log h_S≪(log X)^C`, and at least
   `X^{.5+γ_S}` primes `t∈(X,2X]` in a single class τ∈{3,7} mod 8, hence all `t≡3 (4)`, with `(t−1)/2 | h_S`. §8 takes
   `γ≤γ_S` (allowed, since the pool only gets larger relative to `X^{.5+γ}`). The pool depends on X alone, so it is
   constant on a dyad and independent of q and p. This is essential for the large sieve, and the note states it ("the
   sign filter depends on q but the large-sieved pool does not"). ✓. Note `γ_S=δ≤10^{−6}` in z85 §3, so in practice γ is
   at most `10^{−6}`.
2. **(8).** Nonprincipal characters to a prime modulus are primitive. The coefficients `a_n` count ordered h-tuples
   with product n, so `a_n≤h!`, `Σa_n=P^h` and `Σa_n²≤h!P^h`. The length `(2X)^h≤Q^{2−γ}/(2X)^2<Q²`. All prime
   factors are `≤2X<Q`, so no `χ(n)` vanishes. The large sieve with moduli `≤2Q` gives `≪(N+4Q²)h!P^h/P^{2h}≪Q²h!/P^h`
   ✓. Margin: `h log P−log h!≥h((.5+γ)log X−log U)` and `log h≤log U=log X/A`. With `h=(2−γ+o(1))U/log X` this is
   `(2−γ)(.5+γ−1/A)U(1+o(1))`, and the excess over `(1+γ)U` is `γ/2−γ²−(2−γ)/A>0` for `γ<.01`, `A>10⁴/γ`.
   Replayed numerically on a γ grid (§3). ✓
3. **Discard and smallness.** By Markov at most `O(Q^{1−γ/2})` primes are discarded. On the survivors every nonprincipal
   `|μ(χ)|≤Q^{−γ/(4h)}=(2X)^{−γ/(4(2−γ))+o(1)}`, so `|μ(η)|=o(1)` ✓. The restricted means formula
   `μ′(χ)=(μ(χ)+σμ(χη))/(1+σμ(η))` is correct (indicator `(1+ση)/2`). For `χ≠1,η` both χ and χη are nonprincipal.
   `|a+b|^{2h}≤2^{2h−1}(|a|^{2h}+|b|^{2h})` gives `exp(O(h))Q^{−γ/2}`, and `exp(O(h))=Q^{O(1/log X)}=Q^{o(1)}` ✓.
4. **Signs.** `σ=−(−1/q)`. With `t≡3 (4)`, reciprocity gives `(q/t)=(−1/q)(t/q)=−1` for both residues of q mod 4 ✓.
   Then `p≡1 (4)` gives `(p/q)=(q/p)=−1`, so `η(−p)=(−1/q)(−1)=σ`. For odd l, `η(k)=σ^l=σ` ✓.
5. **Inversion.** `Pr[k≡a]=(q−1)^{−1}Σ_χ χ̄(a)μ′(χ)^l`. The characters `1,η` contribute `1+η(a)σ^l∈{0,2}` exactly. The rest
   is at most `Σ_{χ≠1,η}|μ′|^{2h}=o(1)` because `|μ′|≤1` and `l≥2h` ✓. Both "(2+o(1))/(q−1)" and "O(1/q) for every class"
   follow.
6. **Squarefree.** For a fixed pair of positions, `Pr[equal]=1/P′`. Given the pair, the other `2j−3=2h+1≥2h` draws are
   independent and must land in one class, which costs `O(1/q)`. The union is `≤l²/(P′q)`, with `l²/P′≪U²/U^{A/2}→0`.
   Triple and higher repeats are covered by the pair union ✓.
7. **`q∥x`.** Condition on the first j draws, whose product is coprime to q. The last `j−1` draws have product
   `<(2X)^{j−1}<Q^{2−γ}<q²`, so at most one positive integer lies in the required class mod `q²`. The number of ordered
   tuples is `≤(j−1)!`, so the probability is `≤(j−1)!/P′^{j−1}`. Here `P′^{j−1}=P^{h+1}2^{−h−1}(1+o(1))^{h+1}` and
   `h log 2=o(U)`, so the same margin gives `Q^{−1−γ+o(1)}=o(1/Q)` ✓. Hit, distinct and not mod `q²` together have
   probability `≥(2−o(1))/(q−1)−o(1/Q)>0` ✓.
8. **Packet algebra.** Here k is squarefree, a product of an odd number of primes `≡3 (4)`, so `k≡3 (4)`. Since
   `p≡1 (8)`, `x=(p+k)/4` is an integer. For `t|k`, `(q/t)=−1` gives `q^{(t−1)/2}≡−1`, and since `H/((t−1)/2)` is odd,
   `q^H≡−1 (t)`. So `k|1+q^H` by squarefreeness and y is an integer. Moreover `v_q(y)=v_q(x)=1`, because `q≠p`,
   `q∤k` (`q>2X`) and `q∤1+q^H`. Hence `den z=q^{H−1}=r²` with `e=(H−1)/2≥1` (as `3|H`), `(r,2p)=1` and `rad r|y` ✓.
   `log(1+e)≤log H≪(log X)^C=(A log U)^C≪(log log p)^C` ✓. The shift is `k≤(2X)^{2j−1}<Q^{4−2γ}≤q^{4−2γ}` ✓.
9. **Mass argument.** Burgess at `p^{1/4+ξ}` and Mertens give
   `Σ_{q≤p^{θ′},(q/p)=−1}1/q≥1/2−log((1/4+ξ)/θ′)−o(1)=log((1+γ/8)/(1+4ξ))−o(1)≈γ/8−4ξ>0` for `θ′=θ(1+γ/8)` and `ξ<γ/32`.
   This holds without a lower cutoff, so the mass sits on primes `≥ℓ`. The discards on dyads `Q≥T` have reciprocal mass
   `O(T^{−γ/2})`, which is below half that bound for an absolute T of size `exp(O(γ^{−1}log γ^{−1}))`. The discards are
   **p-independent**, which is why uniformity in p is automatic. If `ℓ>2T`, every negative prime lies on dyads `≥T` ✓.
   Shift exponent: `(4−2γ)(1+γ/8)=4−1.5γ−γ²/4<4−γ` ✓.
10. **Fallback.** z81 Cor. P holds for any odd prime s with `(s/p)=−1` and `p≡1 (8)`. It gives a root that is a power of s
    and exponent `≤13(q′−1)/4`, where q′ is a Linnik prime. When `ℓ≤2T` is bounded, the cap and shift are bounded, and ℓ
    is odd because `p≡1 (8)` ✓.

No substantive gap. The plausible failure points were the q-dependence of the pool, the strictness of the margin, the
mod-`q²` step, the sign at both residues of q mod 4, the uniformity in p and the fallback threshold logic. All of them hold.

**The method's limit (debate, not a fix).** Controlling the moment requires `P^h>Q^{1+c}`, which forces `(2X)^h≈Q²`.
Inversion with `l<2h` via Hölder loses `q^{1−l/2h}`, and discarding by a pointwise max instead of a moment costs a power
`1/c`. So `q^{4−}` is the natural ceiling of this large-sieve route, and `4θ=e^{−1/2}` is the barrier of this method, not
of the problem. The note could say this in one clause; this is optional.

## 2. Comparison with old trades (all of these hold up)

* **z85 A** (prime-power root, `log(1+e)≪(log log p)^C`). Unconditionally its window is `log m≪U=log p` with a large
  absolute D, so the shift is `p^{O(1)}`, not shown to be sublinear. §8 strictly improves the unconditional shift at the
  same cap scale. **Under Dirichlet GRH, z85 A (U=log₂R) already gives a prime-power root with `log m≪log log p`**,
  which supersedes (7) outright. The note's sentence "not over their small-nonresidue consequences under GRH" misnames
  this: it is z85 A's own GRH branch, not a small-nonresidue consequence (F2).
* **z120 P**: at most three root primes `Qb`/`Qbc`, shift `≤Q^M` with M absolute but **unquantified**. With
  `Q≤p^{θ+ε}` it would be sublinear only if `M<1/θ≈6.6`, which has not been shown. "Neither … is sublinear" should read
  "neither is shown sublinear (M, D unquantified)". §8 improves the support from three primes to one, at an unprescribed q.
* **z127 LEAST §§5–8**: shift `p^{θ+ε}`, the same cap scale, unbounded root support. **OVERFLOW §§1–6**: `≤N` small
  primes. **BANK**: log-cap `√(log p log log p)`. **z116 §21 (16)**: cap a power of ℓ. **z81 P**: polynomial cap. None
  of these already achieves one prime with a sublinear shift and a polylog log-cap. As a repository comparison the
  qualifier is new; this relaxation has no external literature to establish priority against.
* At non-hard primes `p≡1 (8)` (mod 840), the Mordell integral solutions already give cap 0. The comparison only matters
  at hard primes. This does not affect correctness.

## 3. Replays (scratch `mktemp -d` at `/tmp/ovf_opusf.UPo3`; uv, `ulimit -v 2000000`, `timeout 90`, one process, under 5 s)

* **Margins** on the grid `γ∈{1e−7,1e−6,1e−4,1e−3,5e−3,9.99e−3}` with `A=1.0001·10⁴/γ`:
  * the (8) margin is positive (`5.0e−8` at `γ=1e−7`);
  * the shift margin `(4−γ)−(4−2γ)(1+γ/8)` is positive;
  * the Burgess–Mertens margin `1/2−log((1/4+γ/40)/θ′)` is positive (`2.5e−9` at `γ=1e−7`);
  * 0 failures in all three; `4θ=0.60653`.
* **Toy packets.** 60 primes `p≡1 (8)` in `[10^5,1.4·10^5)`. Each uses a random negative prime `q<60` and the pool of
  primes `7≤t<200` with `t≡3 (4)` and `(t/q)=σ`. The script asserts `(q/t)=−1` on every pool. It searches products of 1,
  3 or 5 distinct pool primes with `k≡−p (q)`, `k≢−p (q²)` and takes `H=lcm(3,(t−1)/2)`. Exact `Fraction` checks
  confirmed, for all 60, the identity, `q∥x`, `k|1+q^H`, `v_q(y)=1` and `den z=q^{H−1}`. 0 failures. These checks test
  the algebra and signs only, not the asymptotics.

  Script core: `sig=-(1 if q%4==1 else -1)`, `pool=[t for t in primes 7..200 if t%4==3 and L(t,q)==sig]`, search over
  `combinations(pool[:14], l)`, then `assert F(1,x)+F(1,y)+F(y,w)**-1==F(4,p) and den==q**(H-1)`.

**Not checked:** the internals of z85 §3 Lemma S (Gallagher (G), HB identity, Weil), z81 P, LEAST §2's Burgess input
constants, §§1–6 of OVERFLOW, onsets, effectivity, external priority, and anything after `5d1c22c8a`.

## 4. Required fixes

* **F1 (§8 Theorem, "a packet as in (1)").** (1) also asserts `k≤p^{θ+ε}`, `ω(r)≤N`, root primes `≤(log p)^C` and the
  N-dependent cap. Say instead: "the identity and denominator conditions of (1) (x, y integers, `den z=r²`,
  `(r,2p)=1`, `rad r|y`), with (7) replacing the shift, support and cap lines."
* **F2 (§8 comparison paragraph).** Replace "not over their small-nonresidue consequences under GRH" with: "Rel.
  Dirichlet GRH z85 A already gives a prime-power root with `log(4x−p)≪log log p`, so the gain is unconditional only."
  Also replace "Neither polynomial shift bound … is sublinear" with "neither is shown sublinear (z85 A's D and z120 P's
  M are unquantified)."
* **F3 (§0 Result (§8) and STATUS delta).** Replace "one prime alone suffices" with "root `r=q^e`, a power of one odd prime
  nonresidue `q≤p^{θ(1+γ/8)}` (not necessarily small)." State the size: `(4−γ)θ` lies just below `e^{−1/2}≈0.607`,
  with γ at most Lemma S's δ (`≤10^{−6}`). Otherwise "sublinear" with an unspecified γ invites over-reading.
* **F4 (STATUS delta).** Add "the gain is without GRH (z85 A rel. GRH has polylog shift)". Fold §8 into the existing z127
  sentence as one clause, so the §1B item stays within the 6-line cap. The current text adds two long sentences to an
  already long row. The proposed input list mixes §§1–6 and §8 inputs; for §8 it is z85 S with its inputs, the
  primitive large sieve, Burgess, Mertens, reciprocity and z81 P (no BT and no z85 D).
* **F5 (§0 Review).** Update "none" to cite this review and any others.

## 5. Optional

* One clause on the `q^{4−}` method ceiling (§1, debate).
* In §8's last paragraph, `k=Q^{4−2γ+o(1)}` is fine; "this direct replacement is impossible" just means `k>q+1`.
