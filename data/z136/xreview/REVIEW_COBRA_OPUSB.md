# Hostile cross-lab review of z136 COBRA (Opus, reviewer B)

Object: `notes/z136/COBRA.md` at f1bcf7283 (diff fe0055107..f1bcf7283: this note only; no scripts or data were added).
Reviewer: Claude Opus (cross-lab for Astra-authored work). I made no edits to the work.

**Verdict: ACCEPT-WITH-FIXES** (the fixes are minor and expository). **Triage: BARRIER-SCOPED / METHOD-CX** (I agree).
**STATUS delta: none** (I agree). I found no claimed proof of ES and no major flaw.

## 1. What I checked line by line (by hand)

**§1, the exit identity (1).** `4/p−1/X−1/(pY)=W/(4XY)` expands correctly. `W=4(SX−Y)` and `gcd(W,S)=1` hold. The
valuation argument for `W|4XY ⇔ W|Q²` is correct at every prime, including 2. `2Q|W` holds because `g|SX−Y`. The Type I
dictionary agrees with ALLOY §2 (3): `4AUt−p=R`, `Y=AUV`, `Q=2AU·gcd(t,V)=2AU`, `W=4AU²`.

**§1, the integer case (3).** From `F b=a RS` and `F≡RS≡1 (mod C)` we get `a≡b (mod C)`, and
`e=RS/b²∈ℤ` because `b|gcd(R,S)`. Identity (3) is correct. For the descent:
* `x′>0` needs `es²>1`, which holds when `e>1`;
* `e s s′=Ax′²+1` checks;
* (3) at `(x′,s′)` reduces to `e s′(s′−s+kAx′)=0`.

The descent is valid, so `e=1`, which forces `R=S=b`. The conclusion is correct: at distinct labels the only integer
collision is `W`.

**§1, the b=1 case (BRACE recall).**
* The Vieta step `Axc=a−By²` is correct.
* `c>0` gives `x<a` and `x>aℓBy≥2a` at once, a contradiction.
* `−c<x` follows from the ordering `u≥v`.
* Coprimality is preserved. Original coprimality forces `gcd(a,By)=gcd(a,Ax)=1`, and a is invariant under the descent.
* At termination `B=y=1` and `a=1`, and `x≡∓x (mod ℓ)` gives `ℓ|ABxy`, so `W|C²`.

The case is correct.

**§1, cost comparison.** I rechecked `e b b′=kv²−1`, `0<b′<b` (using `v≤u`) and `k v u′=e b′²−1` algebraically. This
is a minimal-counterexample descent over all positive triples at fixed `(a,e,k)`, so it needs no gcd, and it is correct.

**§1, activity.**
* `(q/R)=(−R/q)=(p/q)=(q/p)` holds for odd `q|Q`.
* `2|X ⇔ R≡7 (mod 8)`.
* For `R≡3 (8)`, X is odd, so `v₂(W)=2` exactly.
* For unenlarged collisions, `(uv/R)=(−v²/R)=−1`.
* At `R=S` the ★ step holds: `p≡∓1 (q)` and `q≡3 (4)`.

All of this is correct. One sentence is unclear (fix F5).

**§3, bound (5).** I re-derived all four box counts:
* `C b²/v`: binary-form representations, with nonzero discriminant because `A=B=1` is impossible (−1 is not a square
  mod R). The ideal/unit count is standard.
* `b²` (k>0) or `C b² v/u` (k<0): I checked `a | v(b²v+Ak²)`, `k≤a/M≪b/(AN)` and `|k|≤bv/M`.
* `u/a`.
* `abN`.

The product is `C²b⁶uN² ≤ C⁴b⁶`, and its sixth root is `C^{2/3}b`. This is correct for negative k.

For **positive k**, "enough alone" (`b²`) only gives (5) when `b≤T^{2/3}`. I checked whether combining it with the
other bounds would cover the rest, and it does not do so uniformly: the ratio is `x/(AB²y³)`. However, (5) holds
**trivially** for `J≥T^{1/3}`, because the total number of patterns with `C|Q≤2T` is `T^{1+o(1)}`. So (5) is true, but
the proof needs one more sentence (F1). The application (`J=Q^{1/3−ε}`) is unaffected.

**§4, independent relations (the crux; uniformity in D).**
* The digit allocation is valid: `|ν_q(w)|≤2ν_q(Q)` and `|ν_q(z)|≤Dν_q(Q)`.
* `n≤15D`.
* `gcd(d,[R,S])≥√d` holds prime by prime.
* After discarding imprimitive w, `z∉w^ℤ` means z is independent of w.
* **(0,0) case.** The divisor saving of X₀ is correct.
* **(i,j)≠(0,0), L>X₀.** The cleared difference is nonzero (`P=1` would force `w^j=z^i`), has size ≤`2(2T)^{4D}`,
  and gives divisor-many L. The x₀ classes number ≤`(2D+2)^{ω(L)}`.
  * The saving is `X₀≥T^{1/(15D)}/2`, against a loss of `exp(O(D log T/log log T))`.
  * This requires exactly `D² ≪ log log T`, which **justifies the `c√log log Q` range**.
* **L≤X₀.** The bound `Y₀≥L^{1/(100D²)}/4` follows from at most 15D factors each raised to at most 4D (60D² suffices).
  * The Smith-form kernel bound `≤|det|≤4D` per cyclic component is correct, and it avoids squaring the class loss.
  * The harmonic sum gives `H^{−δ}=(log T)^{−KD/200}` against a loss of `(log T)^{O(D)}`.
  * This **justifies the `KD³` exponent**: with D² the saving would not beat the `(log T)^{O(D)}` losses.
* **(6).** The Landreau/BLIND-type divisor reduction, the coprimality of the coefficients via `(u,v)=1`, and the
  `4·2^{ω(h)}` root count are correct, and the Cauchy step is correct.

**§5, realization.**
* Brun–Titchmarsh at modulus `lcm(2Q,M₀)≤2√P M₀` is correct.
* The `2^{ω}/φ(2Q)` relative cost is correct, and the weighted Cauchy step (`τ(F)^8` and `Σ16^{ω(Q)}τ(Q⁴)`) is correct.
* The dyadic sum `Σ(log T)^{−8}log log T` goes to 0 as B₀ grows, and the `√P<Q<2P` range is `P(log P)^{−7}`.
* `Q≤B₀ ⇒` no pair is active.
* The Type I construction holds: `S≡3 (4)`, `pS+1=(p+q)(p+1)/q`, `Y=X(S−1)`, `W=2Q=p+q`, `4|p+q`.
* Its proportion is `≥1−e^{−(log2)/2}≈0.29`, which is independent of the population by CRT.
* The uniqueness logic holds: `d=max(R,S)>√(2Q)` and `D=2` give `w′=w^{±1}`, using `B(w)>Q^{2/3}` and the fact that
  j must be odd. It does rely on deleting **all** small or imprimitive w, not only violations of (4) (fix F2).

**§6, sharpness at D=3.**
* The Mertens divergence of `Σ1/(q−1)` over `(f, L^{1/4}]` is correct.
* Conditional first and second moments of the r-count via BV at moduli ≤`P^{.25}`: correct.
* Chebyshev, union-bounded with weights `1/(q−1)`, gives `O(log log L/log L)`.
* The square-divisor exclusion is `o(P/L)`.
* Pigeonhole: `2^m/(m+1)≈L^{0.35}>q≤L^{0.25}`.
* `z=W(s/t)²` satisfies: `B(z)=Ws²`, `2s²|Q²` (Q is even), `z≡−1 (mod q)`, and z is independent of W.

All correct. The statement is consistent with §2 (`q≤(log P)^{1/4}` lies far below `(log Q)^{27K}`), and the only
optimality claim made is polylog versus a subpower of log, which is honest.

## 2. Independent replays (all in `mktemp -d`, `ulimit -v 1e6`, under 45 s each, one process)

1. **The §1 inline replay** ("a single lost 3"), extracted verbatim from the note: **passes**. This includes the
   primality of p, ★, the collision, `gcd(R,S)=3`, and divisor-residue set sizes `[114,22,12,8,16,8]`. On top of that, I
   checked: `Q=495154`, the pair is not paid, the pair is **active** (71 is a nonresidue), and `b=3 < Q^{1/3}≈79`. So
   this p lies outside the §2 set, which is consistent.
2. **Exhaustive check of the §1 pointwise claims** for every prime `p≡1 (8)` with `p<700`. The enumeration covers all
   `R<p` with R≡3 (4), every divisor g of X, and every `S≤Q²+1` in the class with `Q=2g` exactly. This covers every
   collision, because `S|F≤Q²+1`, and every paid pair, because `W≤Q²`. For every coprime `u>v` with `uv|Q²` I tested
   (2). The run covered 576,837 pairs, 565 collisions and 143 fractional ones. Results:
   * integer collisions other than W at `R≠S`: **0**;
   * `b=1` collisions that are unpaid: **0**;
   * W a strict multiple of `B(w)` at `R≠S`: **0**;
   * paid pairs that are not active: **0**.
3. **The cost-comparison equations** directly: no positive u,v with `u+v=abe` and `kuv=eb²−1`, for `e∈[2,30)`, `b,a<60`
   and all `k≥2` dividing `eb²−1`. **0** found.
4. **The §6 construction** at 5 concrete primes `p≡1 (840)` near 8.4·10⁶, with q∈{7,…,47}. All of the following hold:
   `W=2Q=p+q`, `W|Q²`, `B(z)|Q³`, `z≡−1 (mod q)`, and the denominator is >1.
5. **Illustration that §2 is genuinely asymptotic** (this is not a flaw). At p=41, the pair R=3, S=15 has Q=22. It is
   paid and active, and it has the fractional collision w=11/4 besides W=44. This is allowed, because Q≤B₀ and
   `B(w)=44≤Q^{2/3}`-scale effects are deleted only asymptotically.

**Not checked:**
* BRACE §1 and ALLOY §2 beyond the dictionary above.
* The asymptotic constants numerically: K is ineffective, implicitly about 10⁴.
* The F2–F4 screen claims beyond F1's `R=S=3` example, which I hand-verified.
* §6's probabilistic estimates numerically. I checked them by hand only.

## 3. Required fixes (all minor)

* **F1 (§3, k>0 bullet).** "enough alone" proves (5) only for `b≤T^{2/3}`. Add: "for `J≥T^{1/3}`, (5) is trivial since
  all patterns with `C|Q<2T` number `T^{1+o(1)}`". Alternatively, restrict (5) to `J≤T^{2/3}`.
* **F2 (§4 "Discard" and §5 uniqueness).** State explicitly that **all** patterns with `B(w)≤Q^{2/3}` or imprimitive w
  are deleted, counted as `T^{2/3+o(1)}`, and not only those that violate (4). "§4's deletion" is ambiguous as written.
* **F3 (§4 first count).** Where "every factor is a unit at L" is used, add the requirement `gcd(L,Q)=1`. It follows
  from `L|RS` and `2Q|RS−1`, but the first count says "requiring only".
* **F4 (§0 Result).** "soluble primes" is ambiguous, since all primes are conjecturally ES-soluble. Write "primes having
  a Type I solution (§5)". Also flag in the Result that the set is chosen depending on ε, with B₀ fixed afterwards.
* **F5 (§1).** "At a unit odd square the same reciprocity calculation precludes payment" is unparseable. Say which
  quantity is meant to be a square: presumably "if every odd prime of Q is a residue mod p".
* **F6 (§2).** "Conversely" is a misnomer; this is a restatement via uniqueness. Optionally add the p=41 example to show
  that the asymptotic restriction is necessary.
* **Label.** The §1 countertest can now cite this independent replay. The §§2–6 PROVED labels are acceptable after
  F1–F3.

## 4. Scope

The Scope line is accurate. The result is a method barrier on a chosen positive-density set: on that set, paying pairs
admit no fractional or independent common words. It is not an exclusion of fractional collisions in general, and it
says nothing about ES. I found no overclaim in the master-file sense, and STATUS delta none is correct.
