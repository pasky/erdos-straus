# REVIEW_MESH_OPUS — independent hostile cross-lab review of z131 MESH at `dd56f954c`

Reviewer: Claude Opus (Pi side agent z131-rmesh). Author lab: GPT/Astra. Object: `git show dd56f954c:notes/z131/MESH.md`.
The commit adds just this note (187 lines); there are no MESH scripts or data. Read for context, not re-audited:
[CHARGE](../../../notes/z129/CHARGE.md) §§1–4, DENSE §§0–2 and FLIP §§2.2, 3.1 at `dd56f954c`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and scope. I found no mathematical error in §§1–5.
**Triage:** NULL (partial descent input), as the note proposes. STATUS delta: none. **No CLAIMED proof of ES. No major flaw.**

## 1. What was checked, and how

Each line below says how I checked it: by hand, line by line (H), by a numerical replay (N), or at sketch/exponent level (S).

**§1 setup and arrival definition (H).**
* For p in the six classes, p≡1 mod 8.
* `k₀=(p+4H²)/t≡3 mod 4` holds for t≡3 mod 8 whatever the parity of H. The choice of t≡3 mod 8 rather than mod 4 is what makes `(t+1)/4` odd, and that is needed exactly when g₀ is even, since then 2|H. This is correct and necessary.
* `k₁` is integral: multiply the numerator by `4g₀`, use `16H²≡1 mod m`, and get `≡F≡0`. Both `(4g₀,m)=1` and `g₀|H` follow from `m≡−1 mod 4g₀`.
* `k₁≡3 mod 4`.
* `x₁=HV` with `mV=p+(H/g₀)b²`, derived from `m·4x₁=4H(p+Hb²/g₀)` and `(H,m)=1`.
* `(V,b)=1` because `b<p`.
* `d=(H/g₀)(b,V)=H/g₀`, so the debt is b and the credit is H.
* At k₀: `tx₀=p(t+1)/4+H²`, so `(H,x₀)|(t+1)/4`, and this is 1 by the lock prescription.
* `H>8X>4b`.
* No coprimality of B, v and g₀ is needed. B only has to be a unit mod m and mod the M-primes, which holds because B≤L^.01<L^C<q.

**CHARGE §3 interface (H).**
* At k₁ the lock data are `p=k₁m−4R`, `R=g₀(Hb/g₀)²`, `g=g₀` (squarefree, dividing x₁), `U=(H/g₀)b`, `D=H/g₀` and `W=b>1`.
* At k₀ they are `R=H²`, `g=1`, `D=1` and `W=H`.
* Bounds: `x₁/k₁≈m/4≤p^{.05+o(1)}`, `x₀/k₀≈t/4≤L¹⁶` and `R≤p^{.2+o(1)}`.
* The larger left side of CHARGE (2) is `≈x²R²W⁴/k²≤p^{.1+.4+.2}=p^{.7+o(1)}`, against `k≥p^{.95−o(1)}`. All margins are correct.

**§2 lower bound and launches (H, plus N for the Fourier formula).**
* Sizes: `log P≤JL^S=wL·e^{−w^.98}=o(L)`, `Q=p^{.05−o(1)}` and `q∉M`.
* GRH uniformity modulo `4g₀P` with the split sign: the relative error is `φ(4g₀P)L²/√Q=p^{−.025+o(1)}`. The twist stays nonprincipal because the Legendre factor at p survives, and p does not divide `4g₀P`.
* The lock primes t: the relative error is `8L·L²/L⁴` at `Y=L⁸`, which is correct. The density `(1/4)∏_{r|g₀}(1−1/(r−1))≫1/w` follows from the ratio `1−1/(r−1)²` and Mertens. The exclusion `t≢−1 mod r|g₀` is exactly what `(H,(t+1)/4)=1` needs when `g₀|H`.
* The probability is `1/(t−1)·∏(1−1/(r−1))≫1/(tw)`. The pair bound is `O(1/(tt′))`. The mean is `≫w^{−2}` and the second moment `O(1)`, so Paley–Zygmund gives `≫w^{−4}`.
* The order of operations is correct: the discrepancy Markov step happens after conditioning on `Pq≡−1 mod 4g₀`. Subtracting an unconditioned `L^{−.2}` exceptional fraction from a `w^{−4}/g₀` share would fail at g₀≈L, as the note says.
* The CRT cosine product: the ± pairing gives `cos(2π i z_r(B(P/r)q)^{-1}/r)` times a v-phase. The local mean of |cos| is ≤1/√2 because i≤L<r.
* Erdős–Turán gives `L^{−1}+w·2^{−J/2}`. With `J=w−w^.98+O(w^.1)` this is `L^{−.347+o(1)}≪L^{−.3}`. Markov then gives a failing fraction `L^{−.2}=o(w^{−4})`.
* Intervals: the normalized interval length `X/(Bm)∈[1/(64B),1/(32B)]`, with `L^{−.1}≪1/(64B)`. The z-interval lies inside `[0,m)`.
* Multiplicity: at most O(1) primes q of size `p^{.05−o(1)}` divide `F≪pL`. For fixed (b,q) the P lie in the single dyad `(32X/q,64X/q]`, so #tuples ≤ O(1)·Σ_A W. This gives (5).
* Elementary symmetric sums: `e_j(λ)` against `λ_i^j/j!` (repeat probability), and the Stirling bookkeeping `Σ[j log λ_i−log j!]=Sw+O(w^.4)`, including `|j log(λ_i/hw)|≲|λ_i−hw|`.
* Result: `ν(A)≫g₀⁻¹e^{Sw−w}=g₀⁻¹e^{−w^.98}`, which is correct.

**(6) block masses (H).**
* The Mertens error per block is O(1).
* The first block loses `log(Cw)`.
* The deletions cost at most `2w^.4` in total.
* The GRH quadratic bias from `L^C` on is `O(L^{2−C/2})`.

**§3 CRT, second moment, tail and Bonferroni (H).**
* Product of moduli: `exp(O(wL^S))=p^{o(1)}`, and the term count `|M|^{10⁴w}=exp(10⁴wL^S)=p^{o(1)}`.
* Each term has error `O(2^{#}B/X)`, whatever the size of the modulus.
* Bonferroni:
  * pointwise even-order truncation;
  * the first omitted term `(2w)^K/K!` at K≈10⁴w, negligible against `e^{−Sw}` even after multiplying by the listed product;
  * the no-hit product `≤e^{−Sw+O(w^.4)}`.
* Stirling gives exactly `−wI(t)`.
* The absolute error `p^{−.05}` is harmless against `e^{−O(w log w)}`.
* The second moment is `Π(1+6/r)≤L^{6S}`.
* The tail is `≤(2w)^k/k!≈L^{−291}`, and the Cauchy–Schwarz ν-cost is `L^{−47}`.

**§4 growing-q pivot moment (H).**

Steps:
* `W^q` ≤ the number of q-tuples within `ℓ` of the first.
* The relaxation to "list | F" comes after CRT.
* The preimage of V_i has dimension `d_i+1`, so `binom(m_i,j)^{d_i+1}`.
* The binary-entropy bound `binom(m,j)≤exp(whH_a(t))`. I checked it exhaustively for m<300.
* The number of space sequences is `(1+2^q)^{qN}`, with log `O(w^.3)`.
* The cofactor bound: each row of the inverse of a nonsingular {−1,0,1} matrix has l1-norm ≤ d!, so the pivot intervals have length ≤2q!.
* The Chebyshev cost per pivot is `(1+q!)L^{−(i−1)h}`.
* The padded nonpivot mass over the factorials is ≤ e^{2w+o(w)}.

Abel summation then gives the exponent `Σd_i(e_i−h)+hd₁+Σe_i≤qΔ+qh+100 log 2`. Here `100 log 2+2<100`, so (7) holds. The constants that grow with q:
* `O(Nq²)`;
* `O(q² log q)`;
* the CRT matrix count `2^{100qw}=p^{o(1)}`.

All three are o(w) or power-small, as stated.

The Markov step at `w(Δ+h+300/q)` leaves `e^{−200w}` per profile. The profile count is `(101w)^N=e^{o(w)}`.

**The identity `H_a−1=D(t)−D(t−a)−D(a)` and Δ≤I (H, N).** Checked by hand and numerically.

**§5 and the interface (4) (H, N).**
* The first bound of (4) needs `w^.98, w^.9, w^.1 log w, log g₀=o(d_*)`. All hold asymptotically.
* Profile selection: comparing the ν-mass with `μ(t)·sup W` gives `I−Δ=o(1/log w)`.
* The decomposition of `I−Δ` at the maximizing s.
* `D(a+y)≤D(2)+O(√D(y)+D(y))`: I sampled the worst ratio at 0.975.
* Cauchy–Schwarz gives `I≤D(2)+O(√(I−Δ))`.
* So `μ(A∖E)≥L^{−(2log2−1)−o(1)}`, with `o(1)=O((log w)^{−1/2})`.
* The endpoint profile `t_i≡2` has `I=Δ=S·D(2)`, so this exponent cannot be improved by this ledger. The note says so correctly.
* Every deletion variant (an absolute ν-allowance, a fraction of ν(ℬ), per-profile μ) reduces to the first bound by `ν(E∩t)≤μ(E∩t)·sup W`.

**Screens F1–F4 (H).** All consistent:
* At an odd square, `(−p/t)=(−1/t)=−1` for t≡3 mod 4.
* Primality of p is used for the p-ramified twists.

## 2. Numerical replays

All replays ran in the scratch directory `/tmp/meshrev.vtvty7`, from `mktemp -d`. Each used one process under `ulimit -v 2e6` and took under 3 minutes, with `uv --offline --with sympy`.

1. **Arrival identities and unrestricted minima**, 160 toys. Construction:
   * random squarefree g₀ ∈ {1,2,3,5,6,7,10,15,30};
   * `H≡0 mod g₀`, `m=4H−1`, `4b<H`;
   * a prime t≡3 mod 8 with `(H,(t+1)/4)=1`;
   * a prime p≡hard class mod 840 by CRT with `m|b²+4pg₀` and `t|p+4H²`, near 10¹⁰, 10²⁴ and 10²⁶.

   Each toy asserts every identity in §2 "These are actual arrivals". It then brute-forces the minimum debt over T∈{1,p}, all G|x, all d and all h up to the claim.

   Results:
   * k₀ minimum = H in 160/160;
   * k₁ minimum = b in 160/160;
   * the CHARGE (2) inequalities held in 99 toys. The minima also matched where they failed, as expected for a sufficient condition.
   * **Every** k₁ minimizer had credit divisible by H in 160/160. See fix 2.

   **Negative control.** Choosing t with `(H,(t+1)/4)>1` gave a k₀ minimum below H in 30/30. So the prescription is necessary and the test is sensitive.
2. **CRT Fourier formula**, 1,050 checks:
   * random p, g₀, B, v;
   * m with 2–4 split primes;
   * frequencies 1–7.

   Direct root sums agree with the full cosine product, including the q factor, to `7e−13`. The displayed bound without q always held.
3. **Mean |cos| over nonzero residues.** For primes r<1500 the maximum is `0.6364` (≈2/π), which is ≤1/√2.
4. **Inverse row l1/d!.** At most 1.0 over 3,000 random nonsingular {−1,0,1} matrices of size ≤6.
5. **Abel inequality** `Σd_i e_i'≤d₁·max(0,max prefix)` for nonincreasing d: 0 violations in 20,000 samples.
6. **Binary entropy bound** `binom(m,j)≤exp(m log m−j log j−(m−j)log(m−j))`: 0 violations for m<300.

## 3. Debate and stress points

* **Is the ν-share plausible, given that it is near one?** `ν(A)/ν(ℬ)≥L^{−o(1)}` looks surprisingly strong.

  Heuristically, `E[#profiled P|F]≈L^S`, spread over about L^S dyads of log P, so ν(ℬ)≈L^{o(1)}. A complementary prime q of size `p^{.05}/P` appears with probability about 1/L per dyad. Over about L^S·J dyads this gives about L^{−η}.

  This matches both sides of (1). No contradiction.
* **Is the ordinary-density bound L^{−.386} plausible?** It is the cost `e^{−wD(2)}` of the doubled profile. On that profile `W≈L^{D(2)}` per dyad, so the two exponents cancel in ν. The proof is a correct weighted-to-unweighted transfer, not a density heuristic.
* **Is GRH genuinely needed?** Yes, at least for the sign `(−p/t)` with t ≤ L¹⁶ and conductor ≈p. That range is far outside Siegel–Walfisz. The label is correct, and it uses the house convention (`notes/z84/LIT_SCOUT.md` §2).
* **Is the q-dependence in §4 really uniform?** Yes. Every q-dependent constant is explicit:
  * `(1+2^q)^{qN}`;
  * `(1+q!)^q`;
  * `2^{100qw}`.

  FLIP §3.1's `≪_{q,N}` is not reused. This is the main new technical content, and it is correct.
* **Are the numbers meaningful? Effectively, no.** `w^.98=o(.002w/log w)` needs `w^{.02}>500 log w`. That is roughly `log w≳650`, i.e. `log log p≳e^{650}`, and o(·) needs more. The core (1)–(3) needs at least `L^{.09}>64`, i.e. `w≳46`, together with `hw≫log(Cw)+w^.4`. The note says "No effective onset" but, unlike DENSE §0, does not state that it is numerically vacuous (fix 1).
* **What does "first whole-debt drop" mean here?** The drop is only by a factor `H/b∈(4,32)` or so. That is not a descent rate. The value lies in the weight interface and the g₀/v uniformity. Triage NULL is right.

## 4. Required fixes, by location

1. **§0 Label/Scope (required, minor): add a numerical-vacuity sentence** in DENSE's style. Something like: "Numerically vacuous: (4) needs `w^.98=o(d_*)`, i.e. `log log p` beyond about `e^{650}`; (1)–(3) already need `(log p)^{.09}>64`."
2. **§0 Scope (required, minor): correct the understatement.** "An exhibited minimizer … not a result about all minimizers" undersells the result. CHARGE §3, whose proof the note invokes, gives **every** minimizer at k₁ as Type II with `G=g₀b′²` and credit `g₀b′D=b′H`, a multiple of H. The toys confirm this (160/160). Either state "every minimizer's credit is a multiple of H (CHARGE §3); uniqueness only if b′=1", or say explicitly why the weaker phrasing is chosen.

## 5. Optional fixes

3. **§0 Label:** name the remaining inputs:
   * partial summation;
   * character orthogonality;
   * the prime count `≫Q/(φ(4g₀)L)` in progressions, from GRH;
   * Paley–Zygmund, as Cauchy–Schwarz;
   * the binary-entropy and cofactor bounds (elementary).
4. **§1 M:** say that removing the bands and the primes of `1+64pg₀s²` is unused here and serves downstream interfaces. Otherwise readers will look for its use.
5. **§0 Result:** mention the ordinary-density bound `μ(A∖E)≥L^{−(2log2−1)−o(1)}` and the drop factor `H>4b`. At present the sharper unweighted claim appears only in the Interface.
6. **Notation:** rename the §4 moment order q, which the note itself flags, e.g. to κ. Note too that h, W and D also have CHARGE meanings inside the §2 lock check.
7. **§5:** say that the o(1) in `L^{−D(2)−o(1)}` is `O((log w)^{−1/2})`.

## 6. Not checked

* GRH itself, the Lean check, and SIGN §2's estimate.
* The proofs of CHARGE §3 and of DENSE, FLIP, COUNT and MICRO. I read only the passages listed at the top, and only for their interface. CHARGE §3's conclusion was replayed in toys only.
* Downstream uses of interface (4).
* Priority or literature.
* Any computation at the asymptotic scale. The toys test the identities and the lock, not the profile analytics, (1)–(7) or the Erdős–Turán discrepancy at real J.
* §§3–4 were checked by hand, without a numerical model of the multi-block moment.
