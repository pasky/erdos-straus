# REVIEW_ONE_OPUSB — hostile cross-lab review of z131 ONE §§3–4 at `75a7820b3`

Reviewer: Claude Opus (Pi side agent z131-roneb), independent of the Astra author and of [REVIEW_ONE_OPUS](REVIEW_ONE_OPUS.md)
(which covered §§1–2 at `59c12d9bd`). Object: `git show 75a7820b3:notes/z131/ONE.md`, diff `59c12d9bd..75a7820b3`
(note only; no scripts or data were added). Scope of review: the new §0 text and §§3–4. §1 is used as given (accepted in
REVIEW_ONE_OPUS); only its application in §3.2 is checked here.

## 0. Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL (partial transfer)** and **STATUS delta none** are agreed. No claimed proof of ES and
no major flaw. The Lemma (§3) and the two-step Theorem (§4) are correct as stated, relative to Dirichlet GRH. I checked
the prime transfer (5), the sieve counts, the second moment and the two Markov steps line by line, and found no gap
beyond lossy constants. The fixes are about the sharpest sentence in §0: "even conditioning on all the original BIT
signs being unfavorable". The note does not check its sign-test hypothesis for BIT's labels, and it can fail. There is
also a dangling "as detailed below", a wrong section range, missing positioning against existing p-varying chains, and
an unstated structural cap of two steps.

## 1. §3.1 prime transfer (5) — correct

* Signs. `(·/n)` is a character mod n for odd n, and `p>Y>n_i` gives `(p,n_i)=1`. The indicator of the signs is
  `2^{−s}∑_T ε_T(·/∏_{i∈T}n_i)`. For `T≠∅`, `v_{r_i}(∏n_T)` is odd at any `i∈T`, because `r_i` has odd valuation in `n_i`
  and divides no other `n_j`. Since `r_i∤M'`, the `r_i`-component of `ψ·(·/n_T)` is the Legendre symbol mod `r_i`, so
  the product is nonprincipal. ✔
* Error. Conductor `D≤M'∏n_i≤Y^{.48}·Y^{.2L/w}`, so `log D=O(L²/w)` and `log²(DY)=O(L⁴)`. Summing `φ(M')2^s` characters,
  each with error `O(√Y L⁴)`, against the main term `|I|/(2^sφ(M'))` gives relative error
  `2^sφ(M')L⁴/√Y≤Y^{.48−.5+O(1/w)}`, which is `≤Y^{−.018}` eventually. Principal terms: `p>Y` is coprime to M'. ✔
* Weights. Log weights differ from counting by a factor in `[1,1+log2/L]`. ✔
* Remark: the conductor is huge, so this is genuinely GRH-dependent. Unconditional tools (BV, Siegel–Walfisz) do not
  give individual moduli up to `Y^{.48}` with `L/w` quadratic twists. The label is right to cite GRH.

## 2. §3.2 trials and lock — correct (toy replay 60/60)

* `2J≡−H²−a⁻¹ (8v)`: the RHS is even, and since `H²≡a⁻¹≡1 (8)` we get `J≡3 (4)`. J is a unit mod v iff `H²≢−a⁻¹` at each odd
  `l|v`. This gives at most two classes, and none at 3 because `a≡1 (3)` makes `−a⁻¹` a nonresidue. Without that, l=3
  would leave zero admissible classes. ✔
* `(6)`+CRT: `p(2J+H²)+1=2J(p+k)`. Since `8vJ` divides it with `(J,8v)=1`, we get `4v|p+k`, so `v|x`. Next, `2J|pH²+1`
  (J odd, `pH²` odd) gives integrality, and `p≡1 (4)` gives `k≡3 (4)`. Finally `k<p⇔H²<2J−1/p`, which is true since
  `H²≤v²/L<v^{2.02}`. ✔
* Sieve for H. There are `O(L/w)` primes in total: `π(L)`, `ω(M)≤.27L/w(1+o(1))`, at most L/w primes `r_i`, and `ω(v)`.
  Each prime has at most 3 excluded classes, so inclusion–exclusion error is at most `4^{O(L/w)}=Y^{o(1)}`, far below
  `U/w³≈Y^{.05}`. The main factor is `∏_{l≤L}(1−1/l)·∏_{5≤l≤L,l|v}(1−3/l)/(1−1/l)·(1−o(1))≫w^{−3}`. ✔ The phrase
  "Mertens through L²" is idiosyncratic but harmless.
* Sieve for J: there are `≫V/(vw)` admissible J per dyad, with `V/v≥v^{1.02}≫Y^{o(1)}` rounding. ✔
* Lock: `x/k=J/(2H²)+O(1)≤2Lv^{.08}≤Y^{.004+o(1)}`, `H≤p^{.05}`, `(x,k)=(p,k)=1`, and §1 with `d=y=1, q=H²` applies. ✔
  Distinct pairs give distinct k. ✔
* **Replay.** Script `/tmp/tmp.r9hD4JZqPh/toy.py` (uv + sympy, ulimit 2 GB, under 90 s; not committed). I used random
  primes `p≡1 (24)` in `[10⁷,10⁹]`, `v∈{5,…,33}` and `H∈{3,…,13}`. For each I took every admissible `J|pH²+1` satisfying
  the §3.2 congruence with `(H,x)=1` and the two inequalities (1). I asserted integrality, `k≡3 (4)`, `v|x` and
  `k|1+4xH²`. I then brute-forced the unrestricted minimum over both T, all `G|x`, all `D|x/G` and all `h`. **60/60**
  levels had minimum exactly H, only Type I minimizers, and a minimizer with `G=x` (credit x). These are toys checking
  the algebra and §1's application, not the asymptotics.

## 3. §3.3 second moment — correct

* Joint weight: compatibility `H²≡H'² (g)` and `φ(lcm)φ(gcd)=φ(J)φ(J')` give exactly `λ_Jλ_{J'}φ(g)`. The modulus
  `MJJ'≤Y^{.27+.208+o(1)}≤Y^{.48}` fits (tight but valid). ✔
* `μ` lower bound: `(U/w³)·Σ_dyads (V/(vw))/(2V)` over `≈.0043L` dyads gives `UL/(vw⁴)=√L/w⁴`. ✔
* `H=H'`: `4vg|J'−J` and the harmonic sum give `≪wL/(vg)`. The `φ(g)` factor and `τ(J)=v^{o(1)}` make this
  `v^{−1+o(1)}` per first trial, so `o(μ)` in total. ✔
* `H≠H'`, `g>v`: here `g|H²−H'²≠0`, so `g<v²`, and this also kills `J=J'`. The per-g term is
  `g·w²(L/(vg)+v^{−2.02})²≪v^{−2.04+o(1)}`, times `v^{o(1)}` divisors and `≤v²/L` pairs, so `o(1)`. ✔
* `L<g≤v`: there are `≪Uτ(g)(1+U/g)` pairs (odd g, unit square roots). The total is
  `(wL/v)²U(L²+Uw/L)=w²L^{3.5}/v+w³`. Since `μ²≥cL/w⁸`, `w³≪μ²w^{11}/L` holds. ✔ (The note states the conclusion
  without this one-line computation; adding it would help.)
* Chebyshev gives `≪1/μ+w^{11}/L≪w⁴/√L`. ✔ The `(H,x)>1` discard uses `l|x⇔p≡−(2J)^{-1} (l)`, a single class, and
  `#{H:l|H}≤U/l`. It sums to `≪w/√L≪μw⁵/L`, and Markov at `μ/4` costs `O(w⁵/L)`. ✔

## 4. §4 two-step theorem — correct

* Refinement modulus `MJH≤Y^{.11+.104+.05+o(1)}≤Y^{.27}`. It is divisible by `lcm(8H,840)`, coprime to R, and keeps
  `a≡1 (24)`. New `v=H∈(Z/(2√L),2Z/√L]⊂(Z/L²,2Z]`. The second-moment modulus is
  `≤Y^{.264+.208+o(1)}≤Y^{.48}`. ✔
* `(H,x)=1` depends only on `p mod H` given J, so each first success is a disjoint union of refined populations. The
  lemma's uniform exceptional proportion and summation over trials give `O(μw⁴/√L)`. Markov at `μ/8`, together with
  the §3 events, leaves `≥μ/8` first levels. ✔
* **Unstated cap (fix S3).** Each application consumes modulus `JH≈Y^{.154}` while the debt stays `Y^{.05−o(1)}`. Even
  starting from `M≈8v·840≈Y^{.05}`, a third application would need `Y^{.358}>Y^{.27}`. So this method gives exactly two
  steps of factor `≈√L`. Reaching debt 1 needs `≈.1L/log L` steps. The note should say this.

## 5. The BIT/SIGN application (§4 last paragraph, and §0 Result) — needs fixes

* **Sign-test hypothesis not verified (fix S1, the main one).** The labels are `n_s=4bs−1`, `1≤s≤S`. The note uses
  `(n/p)=(p/n)` from Jacobi reciprocity at `p≡1 (4)`, without saying so (fix m3). The counts fit: `S≤L/w`, and
  `n_s≤Y^{.2}`. But each `n_s` needs a private odd-valuation prime outside M, and this is not automatic:
  * Shared primes divide `s−u<S`.
  * M must contain 840, b, t and `m=Pq` to fix BIT's locks. Labels are coprime to b, 2 and P, but can be divisible by 3,
    5, 7, t or q.
  * So some `n_s` can have all their odd-valuation primes in M or shared. One example is `n_s=t·□`, where the class
    forces `(p/t)=−1` (t is 3 mod 8 and split for −p). That makes the "all positive" population **empty**.

  The fix is cheap. Do F₂ elimination on the odd-valuation vectors of the `n_s` outside M's primes, then use pivot
  primes as R. Labels in the span of M-characters have their sign fixed by the class: if one is forced −1, a
  favorable bit exists already, so the conclusion is vacuous-but-good. Otherwise apply (5) with s = rank. Products of
  up to L/w labels keep `log D=O(L²)`. The note should either add this or restrict the claim to label sets satisfying
  the hypothesis.
* **Dangling reference (fix S2).** "in a progression fixing those locks as detailed below" has nothing below. State the
  progression: `p≡` BIT's classes mod `lcm(8b,840)·t·m`, with modulus `Y^{.1+o(1)}≤Y^{.11}` ✔. Note also that BIT's
  `b∈(p^{.05},2p^{.05})` can exceed `2Z=2Y^{.05}` for `p∈(Y,2Y]`. Allow `Z<v≤3Z`; every exponent above survives.
* **Positioning (fix S4).** z129 SIGN §5, RELAY §§1–3 and BIT §5 already give p-varying chains of full drops with many
  more steps and stronger exceptions, some without GRH for supply. ES for almost all primes is classical. The new
  content is compatibility with an arbitrary prescribed incoming progression and independent sign conditioning. The
  latter is "free" by GRH independence of characters with private ramification, and the note does not say that either.
  It does not address BIT §3's fixed-p correlation, as the note correctly says.

## 6. Required fixes by location

* **S1 (§0 Result (§§3–4); §4 last paragraph).** Either add the F₂-pivot reduction above, or qualify the claim: "for
  label families with private odd-valuation primes outside M (or after the reduction …)". Mention that a class-forced
  negative sign already gives a Type II drop.
* **S2 (§4 last paragraph).** Replace "as detailed below" with the explicit progression and modulus bound. Widen to
  `v≤3Z`, or say how BIT's b fits `(Z,2Z]`.
* **S3 (§0 Scope; §4).** State that the method is capped at two applications by the modulus budget (`Y^{.48}` transfer,
  `≈Y^{.154}` per step). Debt after both steps is still `Y^{.05−o(1)}`, so there is no iteration toward debt 1.
* **S4 (§0 Scope or §3 intro).** Position against z129 SIGN §5, RELAY and BIT §5, and the classical almost-all ES
  results. State that this is an almost-all-in-progression relaxation, not a fixed-p result.
* **m1 (§3 intro).** Change "throughout §§3–6" to "§§3–4".
* **m2 (§0 Result (§§3–4)).** Replace "relative density 1" with "all but `O((log₂Y)⁴/√log Y)` of the population (log or
  counting weight)". Name the constraints: v ≍ Y^.05, `M≤Y^{.11}`, `a≡1 (24)`, ≤L/w sign tests with private primes. The
  Label should also say "rel. Dirichlet GRH" for §§3–4 in the Result sentence itself, and list SIGN §4 and BIT §1 as
  inputs of the §4 remark. "CHARGE §3 for the Type II steps" concerns §2, not §§3–4.
* **m3 (§4 last paragraph).** Say `(4bs−1|p)=(p|4bs−1)` by Jacobi reciprocity at `p≡1 (4)`.
* **m4 (§3.2).** Either use "(J,H²−1)=1" or delete it; it is never used.
* **m5 (§3.3).** Add the one-line evaluation `(wL/v)²U·Uw/L=w³≤μ²w^{11}/L`.
* **m6 (§0 screens).** Extend the F1–F4 rows to §§3–4 (primes only; `a≡1 (24)` covers the Mordell classes).
* **Carry-over.** REVIEW_ONE_OPUS fixes M1–M3 and m1–m4 on §§1–2 are still unapplied at `75a7820b3`. In particular, M2
  (the minimizer set) qualifies §3's "credit x" as holding for the exhibited minimizer only.

## 7. Coverage

**Checked by hand:** §0 new text, the whole of §3.1–3.3, and §4's proof and exponent budget. **Replayed:** §3.2
algebra, lock application and minimum on 60 toys.

**Not checked:**
* the GRH input itself or the z84 Lean report;
* the constants and onset (none is claimed);
* the BIT/CHARGE locks inside a progression, beyond the modulus count;
* priority and literature beyond the z129 pointers above;
* §§1–2, which are covered by REVIEW_ONE_OPUS;
* master files (none edited).

No asymptotic numerics are feasible at the relevant sizes.
