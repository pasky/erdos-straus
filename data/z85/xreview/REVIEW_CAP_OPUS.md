# Hostile cross-lab review: `notes/z85/CAP.md` (candidate commit 68419f0a3)

Reviewer: Claude Opus (other lab from the Astra author). Role: reviewer only. No master-file edits.

## Verdict: **ACCEPT WITH MINOR FIXES**

I found no gap that breaks Theorem A or Theorem B. I re-derived every exponent inequality in §§1–2. The algebra in §§4–6
holds step by step. The polylog claim is about the **log** of the cap, `log(1+e) ≪ (log U)^C`, so the cap itself is only
bounded by `exp((log U)^C)`, which is quasi-polynomial in `U`. This is a genuine improvement over the z81/z84
`exp(o(log U·log₃U/log₂U))`. It is not a false positive, provided Prop D holds. Prop D is new, load-bearing and written
in compressed form (§Rigor).

Suggested label: PROVED (rel. listed inputs; Prop D is a compressed new Zhang-type estimate, with one cross-lab review at
sketch-plus level). Effectivity is not claimed. The triage class RECORD (internal comparison) is fine. Before promotion, the
row must say "log-cap" (see C1).

## What was checked, and how

**Prop D, Type 0 (one factor `>X^.6`).** The class sum over a smooth variable longer than the modulus is exact to `O(1)`
per `m`. With `≤Tτ(d)` low characters this gives `X^{.4+o(1)}(1+T²/φ(d))` per `d`, which sums to `X^{.9+2δ+o(1)}`. OK.

**Combinatorics.** Either some factor lies in `[X^.32,X^.6]`, or all factors are `<X^.32` and the greedy product lies in
`[X^.32,X^.64]`. Hence `N≥X^.32` is always available. This is σ=.18>1/6, so no Type III is needed. That is consistent
with Polymath8a's Deligne-free Type I/II regime. OK, but see C2.

**Character split.** `{c(χ)>T}` is the disjoint union of `{c(χ_u)>T²}` and `{c(χ_u)≤T²<…, c(χ)>T}`. The first part is
exactly `1[mn≡1 (r)]·λ_u`. For the second, the conductor bound `T<J≪RT²≤X^{.5−8δ}` holds and the `(k,c,χ*)`
reparametrisation is injective. The large-sieve bound `X(1/J+1/√N+J/√X)≤X^{1−δ+o(1)}` is correct.

**`λ_u`.** The `ℓ¹` norm is `X^{o(1)}` by Möbius over conductors, and the Fourier support is at conductor `>T²`. Both are
correct.

**Zero mode.**
* For `g≤T²` it vanishes: a surviving pair `χ₁χ̄₂` forces `χ₁` to factor through `g`, which contradicts `c(χ₁)>T²`. Verified.
* For `g>T²`, the count `N(N/(Rg)+1)` with `(Q/g)²` pairs gives `MN²/R·(T^{−2}+R/N)`, and `R/N≤X^{−10δ}`. OK.

**Nonzero modes.**
* `H/Q²=C₀X^δR/M≤X^{−9δ}`, using `N≤M` and `R≤NX^{−10δ}`. `H≪X^{16δ}`, using `R≥NX^{−11δ}`.
* Total weight `≤HX^{o(1)}`. The diagonal `h/l=h'/l'` has weight `≪H/Q²·log³`. The bad-`r` count is
  `X^{o(1)}(RX^{−.01}+1)`; the `+1` is harmless because `R≥X^{.31}`.
* The final assembly is `(M/R)(N/R)·√(NR·RN X^{−9δ})=MN²/R·X^{−4.5δ}`. The single factor `M/r`, not its square, is
  correct because Poisson acts once on the expanded square. Verified.

**Differencing bound (2).**
* `rL≤RQ⁴≤X^{1.04+41δ}`.
* There is an `r₀|r` prime to `A` with `r₀∈[X^.10,X^.11]` (smooth, and `r/(A,r)≥X^{.31}`).
* The blocks `d_i≤X^.24` number at most 4 (the note says ≤5, which is harmless). The shifts are `≤X^.25<N^{0.79}`.
* Each Cauchy step keeps product structure: every local factor is a product of local translates.
* The final rational function has a simple pole: `∏(1−Z^{s_i})` has `(Z−1)`-order exactly `j<v`, while
  `Z^v−1=(Z−1)^v` over `𝔽_v`. This argument is correct and handles collisions.
* With Weil at good primes and a trivial bound at bad primes (product `≤32!·X^{.05}`), the result is `X^{−.025}`. After at
  most five square roots the saving is still `≥X^{−.0003}`, which exceeds the needed `X^{−.0002}`. And `H²X^{−.0002}≪X^{−9δ}`
  for `δ≤10^{−6}`. OK.

**Sanity check (false-positive screen).** The scheme works only because the dual length `H` is a tiny power, so any fixed
power saving in (2) wins. With more vdC steps and smaller δ it would extend below `N=X^.32`. That matches the known
picture (Polymath8a iterated q-vdC on densely divisible moduli, Type I/II only). It is not a red flag.

**Lemma S.**
* The `d`-count `X^{(.5+1.5δ)(1−1/C)+o(1)}` comes from `log(#/v)=(1−1/C+o(1))log z`. Verified.
* The low part `≫X/φ(d)` follows from (G0)/(G1) as stated in `H4_NOT_POLYLOG.md` l.292–299. The primitive twists `χψ` are
  distinct, so the subset sum is bounded by the full Gallagher sum.
* The exceptional character is removed by deleting one odd prime of its conductor. In the exceptional case (G1) gives
  `C_G(a/κ)(e^{−a}+a/U)x`.
* The mass `X^{1−(.5+1.5δ)/C}` beats `X^{1−δ/2}`. The pigeonhole on `b=(t−1)/(2d)` gives distinct `t` for distinct `d` at
  fixed `b`. With `γ=δ`, `h` is odd and `3|h`. OK.

**§4.**
* Bad-character count: `4/A≤.01γ` gives `≪Z^{1−1.93γ}`.
* Subset Fourier lemma: Newton/cycle expansion with `k²≪√N`, giving `(5X^{−ρ})^k≤X^{−ρk/2}`. Correct.
* Construction:
  - `η(−p)=−1` makes both `1,η` positive.
  - `t|s^h+1` follows from `(s/t)=(t/s)=−1` and the odd quotient `h/((t−1)/2)`.
  - `F=s²−s+1` gives `s∥K`.
  - `p∤F`: `p≡1 (24)` gives `6|(p−1)/2`.
  - `z` has reduced denominator `s^{h−1}`.
  - Scaling by `n/p` works because `s∤R`.
* GRH variant: `√V·log²(pV)≈e^{(D/2+2)U}≪V^{1−γ/4}`. OK.

**§§5–6 (B).**
* Radix coverage `J^k≥(q−1)/2`, with `log(b²D)≪U²/log U`.
* The GRH Fourier coverage `E|L_χ|²≤1/a+1/J+err` gives `J²(.51)^{k/2}+q(3/J)^{k/2}=o(1)`.
* The bad-conductor union bound `b^{2}k^jV₂^{−3jγ/4}→0` uses `b²≤V₂^{γ/50}`.
* `F₁≢F₂ (b²)`: they are distinct integers `<b²`.
* Parity and mod-8 bookkeeping: `qτ^ν≡3 (4)` because `(b/q)≡−q (4)`. The `5τ` lift is right.
* Both `1` and `η` are positive in the mod-`b` digit. The joint `b²`–`D` probability error is `≤X^{−ρk'/2}≪(b²D)^{−4}`.
* `K` is odd. `b∥K`, `D|K`, `(m,pK)=1` and `m` is squarefree (all `t,u<q`).
* `(G/q)=(−1/q)` and `(G/t)=−1`, so `−1/G` is a square mod `q`.
* `w≡−1` mod `q` and mod every `t|S` (`(3−1)/2=1`, `(7−1)/2=3|h`).
* The exponent parity matches `v_ℓ(K)`: odd on `G` and even on `D∖G`. `b∤w` is needed and is secured by `b∥K`.
* The identity checks out, as do `rad r|y` and `(r,2p)=1`. The cap is `≤(2J+1)h`, so `log(1+cap)≪log U+(log X)^C`.
  Windows: `U²/log U` unconditionally, `U` under GRH.

## Actionable corrections (none blocking)

* **C1 (wording guard, needed for promotion).** The STATUS/WAVES text must say "polylog **log-cap**: `log(1+e)≪(log U)^C`"
  and "cap `≤exp((log U)^C)`". It must never say "polylog cap". Also state "effectivity not claimed". The previous row says
  "ineffective". The new chain uses Gallagher (effectivity only an Assessment in H4_NOT_POLYLOG) and the z80 TZ/Stark
  supply.
* **C2 (§1 grouping).** The parenthetical "initial product first reaching `X^.32`, hence `≤X^.64`" is valid only when all
  factors are `<X^.32`. Add: "if some factor lies in `[X^.32,X^.6]`, take it alone".
* **C3 (δ consistency).** Prop D fixes `0<δ≤10^{−6}`. Lemma S additionally needs `δ≤δ_G(κ_G,C_G,c)`, so that
  `(4T)^{6c}≤X` and `C_G e^{−1/(κ_Gδ)}≤.01`. Say explicitly that `δ=min(10^{−6},δ_G)` and that Prop D holds for every such δ.
* **C4 (§2 vdC).** The relevant shifts after Cauchy are the differences `s_i=d_i(t_i'−t_i)≠0`. The excluded-prime
  condition should read `v∤∏(t_i'−t_i)` (`|t_i'−t_i|<X^.01`, product `≤X^.05`). The block count is `j≤4`. The cosmetic
  statement "five" is fine as an upper bound.
* **C5 (§6).** State explicitly that `F₁,F₂` are drawn from `𝒯₋`. The `η`-parity `k'+j+1[u≠1]≡ν` uses `η=−1` on their
  primes. Also state that `q>7` (true once `q→∞`), so that `u<q` and `u≠q`.
* **C6 (§2 bookkeeping).** Note that `Ŵ(hM/(rl))` depends on `r` and sits inside the `B_{r,k}` weights. Only its
  `r`-independent majorant `|Ŵ|≤‖W‖₁` is used in the bad-`r` count. Also write the bad-`r` count as
  `X^{o(1)}(RX^{−.01}+1)`.
* **C7 (priority / citations; no claim is made, but add pointers).** Power savings in dispersion estimates after
  subtracting small-conductor characters are known in spirit: S. Drappeau, *Sums of Kloosterman sums in arithmetic
  progressions, and the error term in the dispersion method*, Proc. LMS 2017. Deligne-free Type I/II on densely divisible
  moduli is in Polymath8a. Lemma S is a beyond-1/2 Prachar/Alford–Granville–Pomerance-type supply. Cite these and keep "no
  external priority claimed".

## Rigor assessment

* **§§4–6 (elementary / packet algebra): rigorous.** I re-derived everything independently.
* **§3: rigorous relative to (G).**
* **Prop D: a correct compressed proof.** It is a new Zhang-type theorem in about 1.5 pages. A referee would want these
  routine items written out: the Perron `t`-integration with twisted coefficients; the explicit interval bookkeeping after
  each vdC shift; and the CRT factorisation of the complete sum modulo `r₀`, with the `C^{ω(r₀)}=X^{o(1)}` constant. None
  of these looks risky.
* **Second opinion.** Because Prop D carries the whole improvement, I recommend that a second independent pass from either
  lab, focused only on §2, be logged before this enters any paper draft. One cross-lab review meets the AGENTS gate for an
  internal RECORD.

## Coverage

* **Checked in full:** every line of `CAP.md` §§0–7; (G0)/(G1) in `H4_NOT_POLYLOG.md`; the current STATUS §1B row and the
  z81/z84 comparison.
* **Not re-audited:**
  - the z80 `BEYOND_34` §11 TZ/Stark candidate-list statement (taken as previously reviewed);
  - MV III Thm 28.19 itself;
  - the Lean GRH artefact;
  - z81 Lemma I and z84 §6 as written (I re-derived the needed algebra directly instead);
  - an external literature search for Prop D or Lemma S priority;
  - F1–F4 data files (they are disclaimers, not used).
* **No computation was needed or run.**
* **ES status:** no proof or disproof of ES is claimed or implied. Bounded cap and cap zero do not follow.
