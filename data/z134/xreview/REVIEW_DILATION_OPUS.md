# Review of z134 DILATION (`notes/z134/DILATION.md` at `df62f52e1`): independent hostile cross-lab review (Opus)

Reviewer: Claude Opus (side agent z134-rdilation). Author: Astra. Diff `2585d112f..df62f52e1`: one file, the note itself. It has no
scripts or data, and the note claims no computation.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. All the fixes concern scope, form and presentation.
There is no CLAIMED proof of ES, no proof of ES for large primes, and no major flaw. **Triage:** NULL, as proposed. The
upper bound (5) could also become one line in FRONTIER §6, merged with PINCH's density-loss line. **STATUS delta:** none.

## 1. Coverage

**Checked by hand, line by line:**
* §1: the identities (1); the debt-one payment and its denominators; the paying-hit algebra (`x=k(M+1)/4−gu²`, `g|x`,
  `d=u`, `y=1`); the bridge (`g|H`, `M|p+4H²b²/g`, `x=HV`, `(V,b)=1` from `p` prime, credit `H`, `y|H`); the first level of
  (4) (`s x₀=p(s+1)/4+H′²`, so `(H′,x₀)=1` under `(H′,(s+1)/4)=1`); the residues mod 8 of both levels (both levels are
  `3 mod 4`, the second `7 mod 8`, using `p≡1 mod 8`, `H′` even, `s≡3 mod 8`, `Pq≡7 mod 8`); and `H′>4y`.
* §2: the upper bound (5). This covers strictness giving `m>4Y−1`, the bound `τ₃≤τ²`, the unit square-root count, the
  interval being shorter than m, the maximal-order divisor bound, the Rankin step with `z=J`, and the Euler product split
  at `√λ`. The tail is `∑_{r>√λ} r^{−σ} ≈ E₁(1/2)=0.56`. I also checked the β-extension, the reduction calculus (`d′,v′,y,h′`,
  `e|ch`, and m invariant) and the tall-label bound (6). For (6) I checked the three congruences derived from
  `4Gdh≡1 mod m`, the coprimality of each tag to the fixed coefficients, and the Euler-product sum.
* §3, the lower bound (7): tag sizes in both ranges, `Q≥Y^.998`, the moduli `P·L³²≤Y^.018`, the GRH error per class, and
  that `s∤P`. For (4) I checked the orientation, the Brun–Titchmarsh mean bound, the joint bound and Cauchy. For the Fourier
  step I checked the cosine product and the claim that `o(J)` tags divide b in both ranges. I checked the second moment
  (`≤(1/√2)^{J−o(J)}`), Markov, the union over `b` and over `d≤Z^10=exp(o(J))`, and Erdős–Turán. The discrepancy
  `exp(−.03J)` is below the normalized length `≍1/(dU)`. I checked the sieve errors against the main term `2^J/(U log Z)`,
  the per-P count `Y2^J/(Pλ log Z)`, `e_J(1/r)=(1−o(1))A^J/J!`, and the repeat estimate.
* I checked that A is bounded below unconditionally. For `r≡3 mod 8` and `p≡1 mod 8`, exactly one of `−p` and `−2p` is a
  square at r, so the pools for `g₀=1,2` partition the class.
* (8), and the step to distinct y in the thick range: the bound `binom(T,J)≤4^J binom(T,2J)`, q-multiplicity `O(L/λ)`, and
  `t=O(J)` in the thick range.
* §4, (9): Hölder with exponents `500/499, 500`; `T^k=∑ j!S(k,j)binom(T,j)`; `j!S(k,j)≤j^k`; `O(k log k)=o(a)`; and the
  bound `≤Y` on products of `500J` pool primes.
* §5, (10): that `I(P,y)≤cutoff` has mass `o(1)` under no-chain; the q size window `(L^1900,L^2001)`; the SPLICE §7.1 row-1
  interface (cutoff `L^4000=Y²`, `log G=O(λ²)`); the reductions `(f/q)=−1` and `(f/r)` constant on P via mod-8 classes; and
  `f=1` excluded. For the size thresholds I checked the Gram argument, `2(.9c)²>c(1−c)` for `c≥1/2`, and
  `exp(.01J)·.95^J=o(1)`. I also checked that the opposite roots have opposite Legendre signs at `r≡3 mod 4`, which gives
  at most 2 root vectors, and the comparison `exp(.5J)` versus `2^J/U`. The extra sign is removed for s through
  `(s(s+1),f_*)=1`, at cost `o(1)`.
* §0, the label and screens: F1 at odd squares and the stated scopes.

**Interfaces read at `2585d112f`, checked as statements but not reproved:** TENSOR §9, DIRECT §§6–6.2 (including (9) and (10)),
SPLICE §§1–2 and §7.1, and PINCH §§1, 5, 5.1.

**Not checked:** CHARGE §3 (the minimum lock); the proofs inside TENSOR §9, DIRECT §6, SPLICE §7.1, BACKBANK §§9–11 and KIT
§1; Dedekind ERH and the Hecke inputs; GRH itself; the existence of a bank; any effective onset; priority.

**Replayed:** a toy script with `uv run --offline --no-project --with sympy --with mpmath`, `ulimit -v 2000000`, under 10 s,
in a mktemp scratch directory. It covered:
* identity (1) on 889 actual Type II lifts at `p∈{1009,1129,1201}` (all `≡ allowed classes mod 840`), including
  `m|p+4Gd²y²`;
* the reduction calculus on 2644 raw lifts: `d′=(cdB,x/G₀)`, `e|ch`, `h′` and m invariant;
* the bridge on 673 instances (`M|y²+4pg₀`, `M≡7 mod 8`, five primes): the level is an integer and `3 mod 4`, `x=HV`, and the
  lift test holds;
* the first level of (4) on 233 instances: `k≡3 mod 8`, `s x₀` identity, `(H′,x₀)=1`;
* the combinatorial inequalities and identity above, the Gram numbers, `E₁(1/2)`, the opposite-sign lemma, the `g₀`
  partition, and the cosine mean `<1/2`.

The toys check identities only, not minimality or asymptotic sizes. The script is not committed; it is a scratch replay.

## 2. Assessment of the substance

1. **Upper bound (5).** This is correct and elementary. It is the note's real contribution: the progression density loss
   in PINCH is intrinsic to labels with `≥J` prime factors and `m≤Y^{1+o(1)}`, whatever the roots, coefficients or
   reductions. It is a Rankin count of the labels (`#{m≤Y^{1+o(1)}, ω≥J}·2^ω`), so it is soft. That is consistent with
   NULL triage.
2. **Lower bound (7), and the matching thick-range statement.** This is correct. It closely copies PINCH §5 and §5.1 with
   the tag set now variable. I checked one possible failure point with care. The y must avoid up to 16 prescribed primes
   `ℓ∈(Z,n^55]`. These are far above the discrepancy-resolvable scale (`n^55≫exp(.03J)`), and the trivial
   `O(L/λ)`-multiplicity bound does not work either (`ℓ<L`). It is still fine. Only an *upper* bound is needed at
   `d=ℓ`, and the per-q count `2^{J+1}(Y/(2ℓPq)+O(exp(−.03J)))` sits below the main term `2^J/(U log Z)`, since
   `exp(−.03J)≪exp(−.001J)/log Z`. This is the same mechanism as PINCH §5.1 and DIRECT §6.2 (10). The note says only "the
   extra-prime losses are negligible", which is too terse (fix 5).
3. **(9).** This is correct and a clean device. Because the 500th binomial moment of the tag count is available
   (`500×.002=1`), the per-P cutoff controls the pair count over any thin ambient set. The per-P cutoff (not the
   total-multiplicity cutoff at y) is a genuine nuance relative to DIRECT §6 (9).
4. **Bank specialization and §5.** These are logically correct given the imports. Under no-chain, every law point y lies in
   the TENSOR exception, so (9) kills the low-multiplicity mass. On high-multiplicity pairs, the q's are numerous enough
   for SPLICE §7.1 row 1. The size thresholds of (10) follow from the argument shown. These conclusions are the same as
   DIRECT §6 (9) (bridge at cutoff `n^{1−δ}` for its fixed `P₀=n^{o(1)}` law) and SPLICE §5 (thresholds `exp(.01J)` and
   `exp(.5J)`), now for a law with power-sized variable P. The new content is methodological: a variable P avoids the
   `P/2^J` progression price. It does not strengthen what is known about the join. The note's "Gap" paragraph states the
   decisive limitation correctly. The thick range, where PINCH lives, loses `exp(J log J)`, which beats every fixed power
   of n, so the two halves of the note do not meet.
5. **Labels and scope.** The PROVED-relative and CONDITIONAL split matches what is used. §4's incidence estimate needs only
   §3 inputs. The bank step and §5 need DIRECT, TENSOR, SPLICE and BACKBANK. The disclaimers (no unconditional bank, veto
   not removed, no payment, no ES) are accurate. The onset is astronomically late: `580 log w = o(w^.04)` needs
   `log w` in the hundreds. "No effective onset" covers this.

## 3. Required fixes, by location

1. **§0 Result, first sentence.** Say inline that the full-group hit is conditional on a supplied DIRECT §6 (KIT) bank via
   TENSOR §9, and that it holds at per-P multiplicity `≤n^{.998−δ}`. Replace "single one-use subset hit in the full group"
   with plain words, e.g. "some bank label `≡−1 mod y`". As written, the sentence reads as unconditional.
2. **§0 Result, second sentence.** Define "comparable": a Type II receiver with `ω(m)≥J` and `m≤2YU`, extended in §2 to
   `m≤Y exp(βJ log J+O(J))`, `β<1`. Say that the matching *lower* bound is for the thick range (§3 end). Type I receivers
   are not covered; state this.
3. **§0, or the start of §4: comparison.** Add one sentence. DIRECT §6 (9) already yields the same bridge for its
   fixed-`P₀` law at cutoff `n^{1−δ}`, and SPLICE §5 the same (10) thresholds. The new content is the per-P cutoff for
   power-sized variable P (cutoff `n^{.998−δ}`) and the bounds (5) and (6). Without this, a reader may take §4 and §5 for
   a new partial join.
4. **§5 proof.** "outnumber `4·10⁶+ω(y)+2`" does not match SPLICE §7.1's requirement `K+r_B=10⁶+ω+2` (with K from SPLICE §1).
   The over-requirement is harmless, but state the reason or use SPLICE's constant.
5. **§3, the end of the root paragraph.** Expand "extra-prime losses are negligible" by one sentence. For each of the ≤16
   primes `ℓ`, use the discrepancy at the single multiplier `ℓ`, an upper bound only, with error `2^{J+1}exp(−.03J)` per q,
   below the main term, as in PINCH §5.1 and DIRECT §6.2 (10). Note that `ℓ` may far exceed `exp(.03J)`.
6. **§1, bank paragraph.** "Each `M|b²+4pg` satisfies `M≡−1 mod 4g`" is false for arbitrary divisors. Write "each label M
   (8) divides `b²+4pg` and satisfies `M≡−1 mod 4g`".
7. **§2, tall-label paragraph.** Write "m has at least J distinct prime factors, some J of which have product `≤Y`".
8. **Label.** List PINCH §5/§5.1 and CUT §2 as provenance, since §3 adapts them and reproduces the needed parts. Add
   Hölder to the elementary inputs (cosmetic). Update Review to cite this file.

**Optional.** Use the FRONTIER §6 one-liner for (5): "labels with `≥J≍λ/log λ` primes and `m≤Y^{1+o(1)}` reach only
`Y exp(−J log J+O(J))` distinct debts; PINCH's sparsity is intrinsic (z134 DILATION §2)", merged with PINCH's
density-loss root cause.

## 4. Falsifier screens
F1 is correct: at `p=s₀²`, `s≡3 mod 4` cannot split `−p`, and `q≡7 mod 8` gives `(−g₀/q)=−1`. F2–F4 make no claims that
need testing. Every estimate fixes p, and the products come from a single shift. No screen failure.
