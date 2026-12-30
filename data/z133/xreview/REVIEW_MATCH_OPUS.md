# Hostile cross-lab review: z133 MATCH (Opus, of Astra work)

Target: `notes/z133/MATCH.md` at `b93aa04de` (the commit touches only that note; no scripts or data in
`64dabdfcc..b93aa04de`). Context read: HUB §§0,1,5 and FLIP §§0,3 at `64dabdfcc`, FORCE §§0–1 (for the price
comparison), plus the §0 blocks of RELEASE (`2a483f9d0`) and INVERSE (`3616e78e8`) to check overlap.
Reviewer: Claude Opus, hostile, independent of the author lane.

**Verdict: ACCEPT-WITH-FIXES.** I found no error in the deductions. The algebra replays exactly. The Type I sieve and
dyadic argument is a faithful and sound adaptation of FLIP §3. However, the note does not say that its Type I threshold
lies **below** the old HUB credit, and a reader of the title and §3 could take Type I as "matched". The fixes are about scope
and form.
**Triage:** BARRIER-SCOPED (agree). One FRONTIER §6 line at most, merged with RELEASE's orientation line where the root
cause coincides. STATUS delta: none (agree). **No CLAIMED proof, and no major flaw.**

## 1. What was checked, line by line

### §1 Setup and identity (1)
* Type I: `k h = v + p d z²` ⇒ `4/p = 1/x + 1/(phA) + z²/(hFv)`. Checked by hand: the right-hand side equals
  `(v+pdz²)/(phFdv) = kh/(phx) = k/(px) = 4/p − 1/x`. The congruence follows from `v(1+4Fd²z²) = v+4xdz² ≡ v+pdz² (mod k)`.
* Type II: likewise `k | v+dz²` follows from `k | p+4Fd²z²` and `(p,k)=1`. The identity was checked by hand.
* `d=(u,x/F)` is equivalent to `(v,z)=1`. Checked.

### (2) Type II
* `n k = p+4Fd²z²` (multiply `kh=v+dz²` by `4Fd`), `n v = ph+dz²`, and `n | 4pFh²+z²` (multiply by `4Fh`). All three are correct.
* Each of the three pairs `(F,d)`, `(d,h)`, `(F,h)` has its own test integer, namely `p+4Fd²z²`, `ph+dz²` and `4pFh²+z²`. All
  three are positive and of polynomial size, because `C ≤ Y^{3/2} ≤ p^{3/2}` and `z ≤ Y`. Since `min ≤ (Fdh)^{2/3} = C^{2/3}`, the
  counting gives `∑_z O((Y/z)log Y) · τ · τ(A) = Y p^{o(1)}`. Correct.
* The relabelling at z=1 swaps `d ↔ v`. This is legitimate because `v ≡ −d (mod k)` gives `k | p+4Fv²`. Replayed.
* Toy sanity check (not evidence for the asymptotics): an exhaustive z=1 enumeration at p=100129 and p=1000081, with all k<p and
  Y∈{20,60,150}, gives a ratio (distinct covered b)/Y between 0.48 and 1.15. This is consistent with (2).

### (3) Type I, the focus of this review
* `min(k,l) ≤ √(1+4(Az)²/F) ≤ 3XL^a/√F`. Correct.
* `k ≡ −p (mod 4A)` and `kl ≡ 1 (mod 4A)`. Hence `4A | p+k` and `4A | pl+1`, so `A | N(r)` for the smaller side, which is fixed before
  counting. Correct.
* At an odd prime `t | r`, we have `−F ≡ (2dz)^{−2}`, so `χ(t)=(−4F/t)=1`. Primes of F are below `L^{20}`, so they never meet M. Correct.
* **Uniformity in b.** The bound is an absolute count of pairs `(r, b|N(r))` over both N-families and all `F≤L²`, with a
  single progression `F|N(r)`. It never uses `A/b`, z, k or any selection, so it is uniform in b and in the HUB targets.
  The F-sum is `∑ 3XL^{a−1/2+o(1)} F^{−3/2}`. The `o(1)` is uniform for `F≤L²`, since the conductor is `≤4L²` and every
  `log L(σ,χ) ≤ log O(w)`. The branch `F>L²` gives `r<3XL^{a−1}`, with `R ≥ X/L²` still inside §2's range. Correct.
* **Credit exponent.** `XL^{a−1/2+ε} = o(XL^{−.13})` if and only if `a < .37`. The `−1/2` comes from
  `s = ∑_{t∈S}1/t ≥ (w − O(log w))/2`. I re-derived the chain `∑_M χ(t)/t ≤ log L(σ,χ) + O(1) + O(log w)` term by term:
  * the Euler-product prime powers cost O(1);
  * the conversion from σ-weights to 1/t costs `(1/log Z)∑ log t/t = O(1)`;
  * the tail costs O(1);
  * removing `t<L^{20}` costs O(log w);
  * Mertens over M gives `w − 2log w − log(20w) + O(1)`.

  Positivity and `L(σ,χ) ≪ log q` are the easy direction, so only an upper bound on the signed sum is needed. Correct.

### §2 Dyadic count under a sieve exclusion
* **Packing (5).** Since `N < X^{22}` (`pr+1 ≤ X^{21+o(1)}`), there are at most 441 blocks and at most 440 large primes. P(d|N) is at most
  `2(f,d)/d`, because `lcm(f,d) ≤ L²X^{.1} ≪ R`. The reciprocal mass outside M up to `X^{.1}` is O(log w) on both sides
  (`log(20w)` and `log(.005w²)`), and the prime-power factors at `f` give `τ(f)^{O(1)} = L^{o(1)}`. Correct.
* **Deletions.**
  * The nonsquarefree case is `O(L^{−20})`.
  * `ω_M>100w` is about `L^{−100 log(100/e)} ≈ L^{−360}` (replayed).
  * The `Ω>Tw` tail is `2·2^{−Tw}L^{2+o(1)}`, with moduli `Z^{Tw} = X^{o(1)}`.
  * The Hölder (2,4,4) bound is `L^{1.5}·L^{o(1)}·L^{−4.5}`.

  All are as claimed. The `O(1)` in `𝔼τ(N)² ≤ L^{O(1)}` is about `2^{2J+1}` with J≈900. It is fixed but astronomically large,
  and T must be chosen after it; the text implicitly does this.
* **Profile probability.**
  * The classes `t|N` and `t|r` are disjoint: `p+r` and `r` share no prime t∈M, and neither do `pr+1` and `r`.
  * Even-order Bonferroni at order `10⁴w`: the moduli are `Z^{O(w)} = p^{O(1/w)}`, and there are `p^{o(1)}` terms against
    `R/f ≥ p^{.05−o(1)}`. The remainder `(3w)^J/J!` is about `L^{−7·10⁴}` (replayed), relative to the list-conditioned no-hit product.
  * Stirling gives `exp(−hwD(v)+O(log m))` per block. The Mertens error `(hw+O(log w))^m` costs `w^{O(1/h)} = L^{o(1)}`.

  Correct.
* **The W moment.** I redid FLIP §3.1's pivot count in MATCH's normalization:
  * `2^{(1+d_i)m_i}` matrices per block (the first-row bit plus `d_i` coordinates; the projection is injective on `V_i`);
  * `d_i − d_{i+1}` pivots in block i, each at harmonic cost `O_q(L^{−(i−1)h})`;
  * saving `h∑_{i≥2}d_i`.

  The level-set decomposition gives `∑_i h(d_i v_i ℓ − d_{i+1}) = ∑_{j≤q−1}[prefix_{i_j} h(v ℓ−1) + h] ≤ (q−1)(Δ+h)`.
  The constant is `1 + 100ℓ ≈ 70.3 ≤ 100`. Markov at `h<ε/2` then gives `L^{100−qε/2}`. Correct.
* **Final comparison.** `D(v) − (vℓ−1) = 2 − v + v log(v/2) ≥ 0`. The minimum is 0 at v=2 (replayed numerically: min `2·10^{−19}` at
  `v=2.000`). Because `D ≥ 0`, `Δ ≤ I`. Equality at v≡2 shows that the method loses nothing more than `L^{o(1)}`, which matches the
  known Hooley-Δ mean. The exceptional sets are charged absolutely, at `O(L^{−2})`, not multiplied by `e^{−s}`. That is fine,
  since `L^{−2} ≪ L^{−1/2}`. Correct.

### §3 Application
* From HUB §1 at `Z=L^{.47}`: `m=4H−1 ∈ (32ZX, 64ZX]`, so `H ∈ (8XL^{.47}, 16XL^{.47}] = X^{1+o(1)}`. The old Type II lift
  has `C=H`, `h=1` and `u=Hb/g`. The shift price is `v = x₁/H = p^{.95+o(1)}`. All checked.
* Type II: `C > X^{(3/2)(1−ε)}` against `H = X^{1+o(1)}`, so the slot must grow by a power. Correct.
* Orientation paragraph: `4jy−1 | y²+4pe` implies `4jy−1 | 1+64pej²`, since `16j²y² ≡ 1`. Replayed on 11,365 constructed
  and random cases. The j bounds are `16L^{.47}` (y=b) and `2L^{.36}` / `2L^{.3622}` (y=c). Correct.
* FORCE price: FORCE's `x=Gdb`, `ka=b+αdy²` becomes MATCH's `x=Fdv`, `kh=v+dz²`, so the price is `hv`. The claimed difference is accurate.

### Replays
`mktemp -d` scratch `/tmp/rev_match.QYMecP`, `ulimit -v 2GB`, at most 85 s each, one process. The scripts are not committed;
the review is hand-based.
* Six primes in the Mordell classes (10369–12889), `k<4000`, all `F|x`, `d|x/F`, `z≤24`:
  * 3,380 Type I lifts: identity, `A|N(r)` for both sides, `r ≤ 3Az/√F`, and `−F` a QR at every odd `t|r`;
  * 5,393 Type II lifts: identity, `nk`, both divisibilities, `n v = ph+dz²`, the min-pair `≤C^{2/3}`, and the z=1 swap.

  **0 failures.**
* Orientation identity: 11,365 cases, 0 failures.
* Constants: `.5−.13=.37`, the Bonferroni remainder, the `ω>100w` tail, the packing counts and the moment constant.

## 2. Critique: what the note gets wrong or leaves misleading

**(M1) The Type I threshold sits below the old credit. This must be stated.**
* The old credit is `H > 8XL^{.47}`, so `H/b > 4L^{.47}`.
* (3) excludes only `Az ≤ XL^{.37}`, i.e. `Az/b ≲ L^{.37}`.
* So a Type I payment covering b with credit anywhere in `(XL^{.37}, 16XL^{.47}]`, in particular **at or below the old
  credit H** and with `z=1`, is *not* excluded.

The title ("costs at the next credit") and §3 ("paying b in I requires credit `>XL^a`") never make this comparison. The only
"cannot stay near the old slot" conclusion is Type II, and §0 says so correctly. Still, a note named MATCH should say explicitly
that Type I can match or undercut the old credit as far as this note knows.

Moreover, the `−1/2` is just the inert-prime density for `−F`, and the dyadic step loses only `L^{o(1)}`. I see no further
saving inside this argument. (Assessment: heuristically, Type I lifts with free z have about `XL^{a−1/2}` covered b, so `.37` is
roughly the method's natural edge, not slack.)

**(M2) The Type II bound is far from the heuristic truth.** This is scope, not error. A random-model count of z=1 Type II
payments of a fixed `b≈X` with `C≤T` is about `(log T)³/X`. Against that, (2) only removes `C ≲ X^{3/2}`. That is fine for
an unconditional barrier, but "cannot stay within a subpower factor" should not be read as evidence that payments with
larger C exist.

**(M3) Ambiguous slot.** After relabelling, the phrase "second denominator" in §0 means the p-slot whose credit b divides.
The other p-slot (`phFv`) is unconstrained and may well be close to `pH`.

## 3. Required fixes (by location)
1. **§0 Scope, and §3 after "paying it in II requires …".** Add: "Type I threshold `XL^{.37}` is below the old credit
   `H∈(8XL^{.47},16XL^{.47}]` (HUB §1 at `Z=L^{.47}`). Type I payments covering b at credit ≤H, including z=1, are **not**
   excluded; no Type I 'match' conclusion." (M1)
2. **§0 Result, Type II sentence.** Replace "second denominator" with "the p-slot whose credit contains b (after the z=1
   relabelling)", and say the other slot is unconstrained. (M3)
3. **§0 Label.** Add Bonferroni, Hölder, Markov, Cauchy–Schwarz, summation by parts, and the elementary bounds
   `0 < L(σ,χ) ≪ log q`, σ>1. Also note that the FLIP §3.1 adaptation is itself unreviewed here (FLIP's own reviews cover FLIP,
   not this normalization).
4. **§2 block partition.** The coordinate `(log log t)/w` starts at `log(20w)/w = o(1)`, not at 0. Say "from
   `(log log L^{20})/w`", or shift the coordinate. Optional: state that the moment constant is `1+100 log 2 < 100`, and that
   T is fixed after the `L^{O(1)}` exponent of (5).
5. **§3 orientation paragraph.**
   * Link RELEASE with its commit (`2a483f9d0`).
   * For y=c, add that b is recovered as `b=jc/s`, so the `X^{o(1)}` deleted c cost at most `X^{o(1)}L^{O(1)}` b.
   * State the (e,j) counts: `#Γ·16L^{.47}` for y=b, and `exp(100wL^τ)·2L^{.37}` for y=c.
6. **Review line.** Update it with this review once the fixes are applied.

## 4. Not checked
* HUB §§1–5 and its GRH and Hughes inputs.
* FLIP §3.1 beyond the structural re-derivation above.
* The FREE/HINGE comparison sentences in §3 (I checked only FORCE's price).
* Exact Bonferroni bookkeeping beyond orders of magnitude.
* Any asymptotic-scale numerics: everything here is vacuous at computable p.
* Priority and literature.
* Whether RELEASE §§4–6 already contains the orientation argument (MATCH credits RELEASE, which is fine).
