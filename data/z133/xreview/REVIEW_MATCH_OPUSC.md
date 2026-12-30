# Hostile cross-lab review (Opus, "C"): z133 MATCH at `013465381`

Reviewer: Claude Opus (Pi side agent z133-rmatchc). Author lab: GPT/Astra. Object: `git show 013465381:notes/z133/MATCH.md`
(159 lines, sole file in `b93aa04de..013465381`; no scripts or data added). ONETAG read at `1f8b93247` §5 only. Spot-read
for interfaces: HUB §§0,1,5, FLIP §3 (3.1–3.2), COVER §1, FORCE §1, HINGE §6 at `013465381`.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof and no major flaw. I found no mathematical error in §§1–4. Every
required fix below concerns form, links or labels. The note claims nothing about ES, and its scope statements and
self-limitations are accurate.

**Triage:** agree with BARRIER-SCOPED for §§1–3 (FRONTIER §6 one-liner at most, merged with the HINGE/RELEASE
next-credit line if one exists). §4 is a reusable lemma with no ES consequence, so NULL for STATUS. It needs its own triage
line in §0.

## 1. What was checked, line by line

### §1 lift algebra and the two output tests
* **Identities.** I checked by hand and replayed exactly (Fractions) every displayed identity on **all** Type I and
  Type II lifts for the first 40 primes `p≡1 mod 4` in `[13,433]`: 9,326 lifts of each type, 362 Type II payments. The
  replay covered:
  * (1) and its Type I analogue;
  * `kh=v+dz²` and `kh=v+pdz²`;
  * `nk=p+4Fd²z²`, `nv=ph+dz²` and `n | 4pFh²+z²`;
  * `min(Fd,dh,Fh)³≤C²`;
  * `kl=1+4Fd²z²`, `A|N(r)` for `r=min(k,l)`, `r≤3Az/√F`;
  * `(−F/t)=1` for every odd prime `t|r`;
  * the payment relabelling `d↔v`, which gives `k|p+4Fv²` (used for "both orientations").

  All passed. The coprimality `(k,4Fd)=1` (from `(k,x)=1` and `k<p`) makes the lift test equivalent to the h-identity, as
  claimed.
* **(2).** The three pair tests match the three products (`Fd`↔`nk`, `dh`↔`nv`, `Fh`↔`n|4pFh²+z²`). All three integers
  are positive and of polynomial size. `C=(n+1)/4` recovers the third factor, and `τ(A)` bounds the choices of b. The
  bound `Y p^{o(1)}` is correct. It is a short divisor-bound argument and should not be read as more than that.
* **(3).**
  * `k≡−p mod 4A` and `kl≡1 mod 4A` give `A|p+r` or `A|pr+1`.
  * `r≤√(kl)` gives the R.
  * An odd prime t dividing both r and F is impossible.
  * χ is odd, hence nonprincipal even for square F.
  * The upper bound `∑_{t≤Z}χ(t)/t≤log L(σ,χ)+O(1)≤O(log w)` needs only `L(σ,χ)>0` and partial summation, so there is
    no Siegel issue.
  * So `s≥w/2−O(log w)`, uniformly in `F≤L²`.
  * The F-sum `∑F^{−3/2}` and the `F>L²` branch (`R=3XL^{a−1}≥X/L²`) are correct.
  * `.5−.13=.37` gives the threshold exactly.

### §2 divisor-weighted short-interval bound with exclusion (4)
I checked this line by line against FLIP §3.1–3.2, from which it is adapted.
* **(5) packing.** Each non-final maximal block exceeds `X^.05`, so there are at most about 441 blocks. Outside M the
  reciprocal mass is `log(20w)+2log w+O(1)`, so the first moment is `L^{o(1)}`. The choice `Z=exp(L/w²)` is what makes
  this `o(1)` rather than FLIP's small-η device. Good.
* **Tail at divisor weight.** `E τ(N)²≤L^{K₀}` with `K₀` an astronomically large fixed constant (about `2^{2J}`).
  `P(Ω(N_M)>Tw)≤L^{2−T log 2+o(1)}` (divisor count with `2^{Ω}`, all `d≤Z^{Tw}=X^{o(1)}`), so Cauchy works once T is
  fixed after `K₀`. Hölder `(2,4,4)` gives `L^{1.5}·L^{o(1)}·L^{−4.5}`. Correct; the note should say that `K₀` is huge
  and T is chosen after it (fix M4).
* **Profile law.** Brun pure-sieve Bonferroni at order `10⁴w` has remainder `exp(−7·10⁴ w)` relative to `exp(−2w)`
  (replayed). The moduli are `≤Z^{O(w)}=p^{o(1)}`. Stirling gives `−s−wI` up to `O(log m)=o(w)`, replayed numerically.
  The classes `t|N` and `t|r` are distinct for both N, as claimed.
* **W moment.** These steps are as in FLIP and correct:
  * at most `2^{(1+d_i)m_i}` matrices per block;
  * greedy pivots from later blocks;
  * pivot harmonic cost `O_q(L^{−(i−1)h})`;
  * summation by parts `∑h(d_iv_i log2−d_{i+1})=∑d_i a_i+hd₁≤d₁(Δ+h)`, where `a_i=h(v_i log 2−1)` and `Δ≥0` by the
    empty prefix;
  * the factor `2^{∑m_i}≤2^{100w}` absorbed in `L^{100}`.

  Markov needs `h<ε/2` and large q.
* **Final step.** I checked `Δ≤I` and `D(v)−(v log2−1)=2−v+v log(v/2)≥0` (minimum 0 at v=2, also on a grid).
* **Gap of exposition, not of substance.** The deleted events cost `O(L^{−2})·R/f`. This is below the target only because
  `s≤∑_M 1/t≤w`, i.e. `exp(−s)≥L^{−1−o(1)}`. The note never says so (fix M4).

### §3 application
* **HUB interface.** I verified it against HUB §1 and §5:
  * `m=4H−1∈(32ZX,64ZX]`, so `H=X L^{.47+O(1)}` and `H/b=L^{O(1)}`;
  * `h=1`, so the old `C=H`, the second slot is pH, and `e=g` in `4C₀−1|y²+4pe`;
  * `n_s=4bs−1|c²+4pe` gives the second orientation;
  * `v=x₁/H=p^{.95+o(1)}`.
* **Deletion size.** The `o(XL^{−.13})` deletion is consistent with HUB §1's robustness clause.
* **Count of e.** The bound `exp(100wL^τ)=X^{o(1)}` is correct for `τ=1−10^{−7}`.
* **Retained-orientation argument.** Multiplying by `16j²` gives `4jy−1 | 1+64pej²`, so there are `p^{o(1)}` y per
  `(j,e)`. This is correct, and `y|C₀` is forced by `A|C=C₀`.
* **Corollaries.** The power-gap corollary for Type II (`C>X^{1.5(1−ε)}` against `H=X^{1+o(1)}`) and the `X^{1/3−o(1)}`
  debt at `C=X^{1+o(1)}` are correct.
* **Comparisons.** FORCE "price `ab`" and HINGE §6 "small height" agree at spot level. FREE was not checked.

### §4 root sieve (new arc tool, prime deletions, ONETAG use)
* **4.1, q-moment.**
  * Haar push-forward under a full-rank integer map is Haar. A row outside the rational span of the others gives
    vanishing joint characters, hence mean zero.
  * Repeated rows are harmless.
  * Normalised rank-d contribution: `O_q((Hλ)^{−(q−d)})`.
  * All-nonzero relation: a vector space is not a finite union of proper hyperplanes. The relation space equals `V^⊥`, so
    it is determined by V.
  * Complementing at negative coefficients gives an antichain. A random replay checked the count `≤binom(q,⌊q/2⌋)` for
    `q≤10`, 2,700 relations, worst ratio exactly 1.
  * The gain `(C2^K/√q)^m` is correct.
  * Coupling error `O_q(mL^{−B}λ^{−q})`, a union over j, a mesh at step `L^{−γ−2δ−1}`, and sandwiching are all fine
    because `Hλ≥L^{ρlog2−γ−2δ−o(1)}`.
* **4.2, anti-clustering.**
  * The good event is defined on the U's alone: `D/r` reduced mod n has fraction `∑±r^{−1}U_i`, independent of n.
  * The singleton grouping is right.
  * The reduced-numerator probability needs `B/φ(B)→1`, which holds since all factors are `≥L^B` and there are at most
    ρw of them.
  * The sum over `r≤p²` (enough since `n≤p²`) is `8^m(L^{−J}+wL^{−B})`.
  * I replayed the difference identity on 200 random toy CRT cubes (4 grid primes near 100–150, extra modulus ≤11).
  * This faithfully adapts ONETAG §5, without the A₀ scaling and without the q-root.
* **4.3, exclusions.**
  * The correspondence `y=v+ju ↔` arc `(I−v)/(jn)` of the subset sums of `j^{−1}U_i` is exact. I replayed it on 200 toy
    cubes, comparing the direct count with the arc count, with 0 mismatches.
  * Bonferroni at about `100 log w` has products `≤exp(400(log w)²)=L^{o(1)}`, so `j=Df≤L^{2δ}` and the arc stays
    `≥L^{−γ−2δ}`. That is why the tolerance is 2δ.
  * Relative losses: `w²(w^{−4}+L^{−δ})` and `w²(L^{2δ−J}+L^{−δ})`, plus `O(w²)` roots, all `≪1/log w`.
  * The extension to list primes dividing D via `Df|y` is correct.
* **Adaptivity is legitimate.** The good event is a set of grid tuples, and on it the conclusions hold deterministically
  for every n, translation and list. Transfer to actual arithmetic is correctly disclaimed.

## 2. Challenges and debate

1. **Weight of the barrier.** The result is genuinely weak, and the note says so:
   * Type I is excluded only up to credit·debt `XL^{.37}`, a log-power window above the incoming debt.
   * Type II is excluded only up to `C≈X^{3/2}`.
   * Larger credits and single exceptional b stay free.

   Is `X^{3/2}` an artefact of the `C^{2/3}` pairing? Probably yes; a better pairing should not be expected to change the
   picture. FRONTIER should therefore record this as a scoped no-go only, never as "next credit forced large".
2. **Can (3) fail on the population?** No. It is an absolute count over all k, F, d, z, independent of how HUB selects
   b. The only coupling is the size comparison `L^{a−1/2}` against `L^{−.13}`, which is exact.
3. **§4 is not used in §§1–3.** The note does not overclaim, and §0 lists it separately. But the title, Result line and
   triage speak only of "costs at the next credit". A reader of WAVES could miss that §4 is the more reusable output.
4. **"Near the entropy limit."** The slack `γ+2δ<ρlog 2` must be fixed. At slack `o(1)` the q-moment Markov step fails,
   since it needs a power of L. The note does say "fixed slack".

## 3. Required fixes (by location)

* **M1 (§0 Label, §4 intro, §3 "RELEASE").** Fix three dangling references:
  * The ONETAG link is dangling at `013465381`; `notes/z133/ONETAG.md` exists only on `side-agent/z133-onetag`
    (`1f8b93247`). Integrate ONETAG first, or mark the link "resolves on integration".
  * "independently observed by RELEASE" has no link or commit. Point to the z133 RELEASE note (e.g. `f114f4074`) or drop
    the attribution.
* **M2 (§0 Label for §§1–3).** Add the inputs actually used:
  * Bonferroni/Brun pure sieve;
  * Hölder/Markov moments;
  * the elementary upper bound for `L(σ,χ)` at real `σ>1`;
  * explicitly, FLIP §3.1's pivot moment.
* **M3 (notation).** Several symbols collide:
  * h is the lift multiplier in §1 and the block width in §2;
  * A is the credit in §§1–3 and the probability exponent in §4;
  * B is the exponent in `t_i≥L^B` and also the group products `B_i`;
  * H is `2^m` in §4 and the HUB credit in §3;
  * J is the block-count exponent in §2 and the `L^J` range in §4;
  * T is the lift type and also the tail constant;
  * L is `log p` and also `L(σ,χ)`.

  Rename in §2/§4 (e.g. `t_i≥L^{B₀}`, `𝒜`, `N_rows=2^m`).
* **M4 (§2).** Add two sentences:
  1. The second-moment exponent in (5) is a huge fixed constant, and T is chosen after it.
  2. All deleted events, at `O(L^{−2})·R/f`, lie below the target since `s≤w`, so `exp(−s)≥L^{−1−o(1)}`.
* **M5 (§3).**
  * Replace "hard prime" with "prime in the six Mordell classes, as in HUB §1".
  * State that "paying" means new debt `z=1`, as in §1's "Debt one pays".
* **M6 (§0 Triage).** Add "§4: lemma/tool, NULL for STATUS". Also add the Review line pointing to this file and its
  sibling reviews.

Optional:
* Note that (2) is a pure divisor-bound observation.
* Give (3)'s `F>L²` branch its own one-line justification, `r≤2Az/√F<3XL^{a−1}`; it is present but compressed.

## 4. Coverage and what was NOT checked

* **Checked:** everything in §1 above, by hand and by exact replay on a toy range far below asymptotic scale. §2 was
  checked by hand against FLIP's template. §4.1–4.3 were checked by hand; the combinatorial and CRT identities in §4 were
  replayed on toys. Constants replayed: `.37`, the `ω>100w` tail (`≈L^{−360}`), the Bonferroni remainder, Stirling and
  `D` positivity.
* **Not checked:**
  * HUB, CORREL, COSINE, COVER §§2–3, GRH and Hughes internals; the population is taken as given from HUB §§1,5;
  * FREE §§1–5 (comparison claim);
  * ONETAG beyond §5;
  * any asymptotic-scale numerics (none are possible);
  * priority/literature;
  * the post-`013465381` edits on this lane;
  * whether §4 is actually consumed correctly by any downstream note.

  The replay script lived in a scratch mktemp dir (`/tmp/matchrev.*`, about 1 s, <1 GB) and is not committed. Its
  content is reproducible from the checks listed above.
