# REVIEW_CORREL_OPUSF — hostile cross-lab review of CORREL §6 (and §5 diff) at 48288297a

Reviewer: Claude Opus (author: Astra). Object: `notes/z131/CORREL.md` at `48288297a`, diff `7cd06b59e..48288297a`
(commits `032665d07` §5 (4b) + collision cutoff; `48288297a` §6). Hughes v1 text (`campaign-z131/h.txt`) consulted for §8
(Thm 28 setup, major arcs pp. 35–37, (8.13)–(8.15)), Lemmas 29, 30, 33 and 34.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical gap found in §6 or in the §5 changes; all required fixes concern form
and scope. Not a CLAIMED proof of ES; nothing to escalate.
**Triage:** NULL for STATUS (agree). §6 is a uniformity extension of a pointwise sign input. STATUS delta none.

## 1. Coverage

Checked line by line, by hand: all of §6 (statement, restricted Lemma (2), the large-values bound (5), the GRH bound for
`N_β`, the central and exceptional t-ranges, the §3 interface, the "§§4–5 unchanged" claim). Also the §5 diff: the
cutoff `10A+20→10A+9` and the new (4b). I also checked the remaining §1–§5 text for hidden uses of `log x≍log p` or
of `L=log p` (§ 3 below).
Replayed numerically (uv, ulimit 1 GB, single process, <1 s, `mktemp -d` scratch): `D(.55)=.121190`,
`D(.5505)=.120891`, (4a) cost at η=5·10⁻⁶ `.120894<.121`, (4b) cost `(1−η)D(.55/(1−η))=.1211874<D(.55)`,
`.36−D(.55)=.2388>.233`, `1/24−.011=.0307`, `1/24−.022=.0197>.015`. Also the exponent/l of the (5) majorant over
sample l (§ 2.2 below).
**Not checked:** §2.1 (input by instruction, reviewed separately), the §2.2 band-GRH argument at `X=p^.05` beyond its
interface with §6, §4's moment transfer beyond checking that it never uses p, and the downstream uses (TWO, COVER, DENSE).
No Lean.

## 2. Substance: §6 step by step

### 2.1 Why the change is needed (agree)
At `X=(log p)^{100}` the band primes are `exp(Θ(l^{.05}))=x^{o(1)}`. A GRH prime sum there is
`≪N^{1/2}log²(pN)`, with `log p` possibly `x^{.011}`, so it is useless. Moving the conductor-p saving onto the Q-prime
k, which is ≥`x^{1/6}`, is the right fix. The minor-arc part §2.1 uses χ only as a unimodular function on band primes
(`σ(q)=χ(q)` in (8.3)). The only further requirement is that the band primes and k stay below p, and p≥x¹⁰ guarantees
this. In Hughes too the minor arcs are uniform in ξ (Thm 28: "ξ multiplicative on A_T with values in D"). So the claim
"§2.1 holds unchanged" is consistent with the source. I found no use of `log x≍log p` in §2.1. Its only appearance is
the Lemma's hypothesis line, which §6 replaces.

### 2.2 The large-values bound (5): correct
* `B_λ=Y^{-1}∑_{b∈𝒜∩[Y,4Y]}c_b b^{it}` with `|c_b|≪_K1`. This holds because `∏V_i^{-1}≍_K1`, ψ₀, the phase and ψ are
  bounded, and `|𝒜∩[Y,4Y]|≤4Y∏V_i` (U4).
* The representation count `(j!)^K` holds: each b has exactly one prime in each of the K disjoint bands, so an ordered
  j-factorisation is a choice of a bijection between slots and the band-i multiset in each band.
* The squared-coefficient sum is `≤Y^{-2j}O(1)^j(j!)^K|𝒜∩[Y,4Y]|^j≪(j!)^K(O_K(1)/Y)^j`. The length is `(4Y)^j≤x²`.
  The MVT and Chebyshev bounds hold as stated.
* Exponent: `2l+2Hj log l+K log j!+O(j)−j log Y`. With `l^κ/4≤log Y≤O_K(l^ϑ)` we get `j≪l^{1−κ}`, which gives
  `o(l)`. The bound `2l−j log(4Y)≤log 4Y` is correct.
* Stress: the `o(1)` is genuinely asymptotic. At the worst `log Y=l^{.05}/4`, with H=10 and K=50, my replay gives
  exponent/l ≈ 0.89 at l=10¹⁰⁰. The bound drops below the available `x^{.03}` only at far larger l (K is in the
  thousands in §2.1 step 4). This is covered by "No effective onset" and is not a flaw. It should not be read as a
  usable scale.

### 2.3 The pointwise bound `N_β≪x^{−.015}`: correct
* The class mod d expands into ≤φ(d) characters with weight 1/φ(d). A prime `k>N′>d` is a unit. The arc character
  `χ_k` mod q is included.
* For `χψ_dχ_k`, the primitive inducing character has conductor p·cond(ψ_dχ_k), because `p∤dq` (from `dq<p`). So it
  is nonprincipal, and it agrees with the imprimitive character on primes `k>dq`.
* The GRH step: Borel–Carathéodory on the disc centred at `2+iτ` of radius 1.49 (reaching σ=.51) gives
  `L′/L≪log(Q′(2+|τ|))` on σ≥3/4. Then Perron at height ≍N′, with horizontal segments `≪(log p+l)` and a vertical
  line `≪N′^{3/4}(log p+l)l`, gives `N′^{3/4}(log p+l)l^{O(1)}`. Here `|t±τ|≤2x⁵` keeps `log(2+|τ|)≪l`. The
  linearity in `log p` is right; the standard zero-sum route even gives `N′^{1/2}l(log p+l)`.
* Normalised, the bound is `x^{−1/24+.011+o(1)}=x^{−.0307}`, as claimed. Partial summation for `k^{−σ}/log k` with
  0≤σ≤1 is harmless.

### 2.4 Assembly into (8.13): correct
* Central good set: (8.14) on an interval of length `≍x l^{H₀+1}` gives `l³s₀^{-1}(1+T/x)≪s₀^{-1}l^{H₀+4}`, times
  `l^{-2H}`.
* Exceptional set: measure `x^{o(1)}`, with `|M_α^{(s₀)}|≪1/s₀` (multiples of s₀ in (M,2M] over M), `B_λ≪1` and
  `|N_β|²≪x^{−.03}`. That gives `s₀^{-2}x^{−.03+o(1)}≤s₀^{-1}l^{-H′}`. Each copy (Q₁ at t, Q₂ at s−t) has its own
  exceptional set inside `[−x²,x²]`. The central range `|t|,|s−t|≤2xl^{H₀+1}+l^{H₀+1}≤x²` holds.
* Cauchy in t, then `|F|≪l^C` over an s-range of length `l^{H₀+1}`, then the s₀,s₀′ sums via `τ(q)²`. All losses are
  fixed log powers against an arbitrary H.
* The tails use only `B_λ≪1` and (8.14) and are unchanged.
* Structurally this is Hughes's Lemma 34 split with the roles exchanged: a large-values set for the band factor, with a
  pointwise saving on β by GRH instead of on α by Lemma 30. It is sound.

### 2.5 The §3 interface: correct
* Q-primes `k∈(X^{.18},X^{.19}]` give N′≥x^{1/6}, because x≍Xsu with s,u≤(log X)^A.
* Unit classes mod `4suB≤4(log X)^{3A}≤l^{4A+4}` give d≤l^C, and `|ν|=|u−s|≤l^C`.
* Perron height x⁴ and line 1/log x put `k^{−1/log x+iτ}` with |τ|≤x⁴ inside the allowed σ∈[0,1], |τ|≤x⁵.
* `x^{10}≤p` holds since `x≤p^{.05+o(1)}`. `log p≤x^{.011}` holds since `x≥X≥(log p)^{100}`.
* The loss budget `D=D₁+10A+20` still covers the pieces, the boxes, Perron and `|U|∼X/B`.
* §§4–5 never use p (CRT over b, Mertens on P₀, collisions, tails). With L=log X everything is unchanged. In
  particular `∏_{P₀}(1−1/q)=L^{−1+o(1)}` holds with L=log X.

### 2.6 The falsifier screen I ran (passes; recommend recording it)
The extension cannot hold near X≈log p. Infinitely often, `(ℓ|p)=+1` for every prime ℓ≤c·log p·logloglog p
(Graham–Ringrose), and then all `n_s<log p` have bit +1. So any proof must use a lower bound on X against log p. §6 does:
it uses `log p≤x^{.011}`, in exactly one place, the N_β bound. Under GRH the natural limit is
`k≥X^{.18}≫(log p)^{2+ε}` (compare Ankeny's `n_p≪(log p)²`). The mark prime at `X^{.18}≥(log p)^{18}` sits safely
above it. Large character sums at `(log q)^A` (Granville–Soundararajan) bias smooth n. The W-weight forces a prime
factor in Q, so it escapes this bias. So the argument is consistent with the known obstructions, and the threshold 100
is not optimal: about 11.2 would do with the y^{1/2} GRH bound.

## 3. The §5 changes since 7cd06b59e
* **Cutoff `10A+9`:** this is a correction. The old `10A+20` left P₀ primes in `(L^{10A+9},L^{10A+20}]` outside the
  collision bound. The relative collision error is `≪j²∑_{q>L^{10A+9}}q^{−2}/(∑1/q)²=o(1)` for any growing cutoff.
* **(4b):** the derivation is correct. P₀∩𝓜=𝓜 minus the bands, with reciprocal mass `(1−η)w−O(log w)`. The product
  is only over P₀∩𝓜 since nothing is imposed elsewhere. This gives
  `log μ=w[−(1−η)+.55+.55log((1−η)/.55)]+o(w)=−(1−η)D(.55/(1−η))w`. The cost is monotone, by derivative `1−.55/t>0`.
  ω_𝓜 counts the `⌊.55w⌋−K` P₀ primes plus the K band primes, since 𝓜⊂P₀∪bands and Q lies outside 𝓜. Exponent
  one comes from the `q²` union bound. The exceptional fraction is `1/(Mμ)=L^{−.2388+o(1)}` and μ≥L^{−1}.
  * Stress: the strict margin is only `D(.55)−cost≈2.2·10⁻⁶` at η=5·10⁻⁶ (replayed). It is absorbed only once
    the o(1) in the exponent of μ (`≍log w/w` from the mass and the floor) falls below it. That is valid for fixed η,
    but the onset is doubly exponential. This is fine under "No effective onset", and worth one clause.

## 4. Required fixes (form/scope; none mathematical)
1. **§0 Result/Extension (lines 5–7).** State that in §6 *every* L-dependent quantity is in L=log X:
   * B≤(log X)^A and S⊂[1,(log X)^A];
   * δ, ρ and ε in "Use" and (1);
   * w, P₀, 𝓜=[L²⁰,exp(L^{1−η})], S=[1,L^{.36}] and the exceptional fractions `L^{−.233}` in (4a)/(4b).

   The current Result line says `B≤(log p)^O(1)`, and that does **not** carry over to small X. A downstream lane
   mixing the two (for example log p savings at X=(log p)^{100}) would be wrong by a power.
2. **§6 statement (line 175).** Add "under GRH" explicitly. Say that it supersedes the §2.2 band-GRH paragraph, which
   is invalid when log p≫l. §2.2 stays correct only for log x≍log p, as originally stated. State the hypothesis chain
   `X≥(log p)^{100}⇒log p≤x^{.011}` at the point where it is used (now only "for large p" at line 207).
3. **F1 screen row (line 21).** It says "medium-prime character twist in §2". Under §6 the nonprincipal twist sits on
   the Q-prime k, with conductor p·cond(ψ_dχ_k). Update the row to cover both regimes.
4. **(4b) (line 167).** Add one clause noting that the strict-margin step is asymptotic only, with a margin of about
   2·10⁻⁶ at η=5·10⁻⁶.

**Recommended (not required):**
* Record the §2.6 falsifier (below X≈log p the sign claim is false infinitely often; the proof uses log p≤x^{.011}).
* Say "for each copy separately" for the exceptional set of (5).
* Note that (5) is an ineffective `x^{o(1)}` with an astronomically late onset.

## 5. Label and scope
The label (PROVED rel. Hughes v1 + GRH + standard tools; no effective onset; not formalized) is appropriate for §6,
given §2.1. The scope line ("not … sign rank, short lift, … or ES") still holds. The §6 sentence "concerns the bit, not
the supply of arrivals or the sign rank" is correct and important.
