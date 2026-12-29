# REVIEW_HUB_OPUSD — hostile cross-lab review of HUB §6 at `bdb26ccb5`

Reviewer: Claude (Opus, side agent z132-rhubd). Target: `notes/z132/HUB.md` at `bdb26ccb5`. Diff `907df058f..bdb26ccb5`
touches only `notes/z132/HUB.md` (+38 lines: one new §0 label paragraph and §6). No scripts or data in the diff.
Inputs read: MANY §§1–6 at `471e59584`, TAIL §§0–3, §6 at `65863a2cc`, SIDESTEP §1 at `471e59584`. §§1–5 of HUB were
**not** re-reviewed (by instruction); only §1's statement is used as an interface.

**Verdict: ACCEPT-WITH-FIXES.** The conditional implication "(5) ⇒ profiled TAIL (1) at θ=.134" checks line by line. I
found no gap in the signed passage, centering, prerequisites, emission of the lift, or numerical exponents. The fixes are
about labels, scope and notation, plus one strength-of-hypothesis caveat. No CLAIMED proof. ES remains open.
Triage: **NULL for STATUS** (a conditional reduction to a parity-sensitive k-point hypothesis). Not a TARGET.

## 1. Structure checked

1. **Supply side.** §1 is used at `Z=1, B=D, v=0`. `BZ=D=L^{.004+o(1)}≤L^{.472}` (log D = 2d log w+O(d) = .004w+O(w/log w)).
   §1 gives μ-fraction `≥L^{−.13}` on `D|b`, so `X L^{−.134−o(1)}` distinct `X<b<2X`, which is θ=.134. `H>4Zb=4b` matches
   TAIL (1). ✓
2. **TAIL (1) interface, profiled.** `s≤z=L^{ℓ}2^{−d/3}<L` ✓. `g|D` gives 2^d=L^{o(1)} squarefree odd values `≤L`, fixed in advance,
   with `g|b|bs` ✓. 𝓜* with `C=10⁹` equals TAIL's `M_g=[L^{10⁹},exp(L/exp(w^.98))]`, because `L^{1−η}=L/e^{w^.98}` at `η=w^{−.02}` ✓.
   The blocks, `N`, `h` and `j₀=⌊hw⌋` coincide ✓. The union deletion over `g|D` of the divisors of `1+64pgj²` is explicitly
   allowed in TAIL §2 ("omit the union over g beforehand") ✓. The top of `M_g` is below `Z₀`, so the large cofactor is not in
   `M_g` ✓. Exponent one gives TAIL's distinct-prime count ✓. TAIL §2 warns that an unweighted count from a *different* launch
   does not give (1) "unless it survived that profile's own second-exit deletion". §6 does exactly this: its exceptions are
   defined on the **whole** progression and then deleted from §1's survivors ✓.
3. **Deletion budget.** The exceptions are the unsigned lower tail `L^{−.277+o(1)}` (stated as `O(L^−.20)`), spacing
   `O(L^−.2)`, the sieve `O(L^−100)` and the (5)/Markov step `L^{−.131+o(1)}`. All are `o(L^{−.13})`. So even the *plain* §1
   lower bound suffices; §4's robustness to arbitrary deletions is not needed here (the note could say so, fix F8). ✓
4. **Need for k moments.** `T=2^{2d/3+o(d)}=L^{o(1)}`. A second moment gives only relative `1/T=L^{−o(1)}`, so it cannot
   produce an absolute `L^{−.131}`. Growing `k≍log w` is necessary, and `(k/2)log T=.4ℓw` gives `T^{k/2}=L^{.2773}`. I replayed
   `300·(2/3)·.002·ℓ=.27726`. This matches the §5 closing remark that MANY's `exp(−Θ(w/log w))` relative saving cannot be
   matched against §1's `1/g` rarity (MANY's Φ cannot see q above 𝓜*). (5) is therefore needed, not decorative. ✓

## 2. Signed hypothesis (5): centering and plausibility

* **Centering (k=1).** On `Y_s=1` the cofactor `Q_s` is `Z₀`-rough. `I_s` covers primes `≤z`, and "no other hits" covers
  `(z,Z₀]`. Exponent one prevents a listed prime from recurring. In a progression mod `q=4sD·P` the prime/rough density
  ratio is `(q/φ(q))/(log y·∏_{r≤Z₀,r∤q}(1−1/r))=c_Z/log y`, so `(log Q)1[prime]/c_Z` has conditional mean `1+O(u^{−u})`,
  `u≍w²`. The factor `1−(n_s/p)`: `(n_s/p)=(P/p)(Q/p)`, and `(Q/p)` averages to 0 over primes under GRH (length `p^{.05}`, √-saving).
  On successes `(n_s/p)=−(−pg/Q_s)`, with `(−g/Q_s)` fixed by `P mod 4g` and `(p/Q_s)` free, so there is no built-in bias.
  **Toy replay:** over 267,424 `61`-rough `n∈[2·10⁶,4·10⁶)`, mean `log n·1[prime]/c_Z=0.99988` and with `(1−(n/p))` it is
  `1.0028` (p=100129, the first prime ≥10⁵ in the six classes). ✓
* **k-point heuristics.** For distinct `s_i≤z<Z₀` the labels `4s_ib−1` have distinct roots at each `r>Z₀`. The HL local
  factor is `∏(1−k/r)(1−1/r)^{−k}=1+O(k²/Z₀)`, and all primes `≤Z₀` are fully conditioned. The χ-part of the product is
  `(∏n_{s_i}/p)`, a short character sum of a squarefree polynomial in b of length `p^{.05}`. Under HL and random-χ heuristics
  (5) holds with a large margin (in the independent model the expectation is exactly 0). It is consistent with heuristics.
* **Strength (hostile).** (5) is a parity-sensitive Hardy–Littlewood k-tuple correlation with `k=2⌈300 log w⌉→∞`. It
  requires cancellation in `∑_b χ_p(f(b))` for polynomials f of degree up to k, at length `p^{.05}`. That is far beyond GRH,
  Burgess and Weil, and also beyond the two-point bilinear (H)/Hughes-type input. It is not numerically testable: d≥1 already
  needs `w≳4·10³`, and `T>w⁶` needs `w≳10⁶`. The note's "sufficient **open** estimate" is accurate but undersells this. Scope
  should say it (fix F2).
* **F1 falsifier passes.** At an odd square p every `(n/p)=1` (replayed: values {1} at p=10007²). Then `E_s=−Y_s` and the
  distinct sum is the falling factorial `N^{(k)}≈(T/w)^k≫L^{−.131}T^k`, so (5) is **false** at squares, as it must be. Worth
  recording in the F1 row (fix F2). At composite non-square p, (5) might heuristically hold. The deduction then needs
  primality in the gcd `(V,c)=1` (r|c, r|V ⇒ r|p) and in CHARGE's lock, so F3 is safe.

## 3. Unsigned estimates and (6): line checks

* The labels' classes are disjoint at every `r>z`, since `r|n_s,n_{s'}` forces `r|b(s−s′)` and then `n_s≡−1`. So actual hits
  `H′=V`, the inversion tail is `(1+3^t)(2kw)^t/t!` with `t=w^{3/2}`, which is `exp(−(½−o(1))w^{3/2}log w)≪L^{−20k}=exp(−O(w log w))` ✓.
  CRT moduli `Z₀^{O(t)}=X^{w^{−1/2}}` and the period `e^{O(z)}=exp(L^{.7})` are `X^{o(1)}` ✓.
* Ratio `1+O(k²/z)`: `z=L^{.693−o(1)}`, so it is `≤L^{−.6}` ✓. Used primes include the band primes `exp(w_i)≥exp(e^{w^.7})≫L^{10⁹}=e^{10⁹w}` ✓
  (this check is not spelled out in the note but holds). Double-g overcount: by MANY (5), `log m_{gg′}−log m_g=−wℓ+ℓw^.98`, so
  the overcount is `2^dL^{−ℓ+o(1)}` ✓.
* Binomial comparison: the all-positive expansion is `𝔼(N_bin+Ja)^k≤(2T)^k(1+o(1))` with `k²=o(T)` ✓. The centered binomial
  moment is `exp(O(k log k))(Ja)^{k/2}` with `Ja≥1` ✓. Markov at `Ja/2`: `w^kT^{−k/2}e^{O(k log k)}+L^{−.6}(2Cw)^k=L^{−.277+o(1)}`,
  using `w^k=exp(O(log²w))=L^{o(1)}` ✓.
* Sieve: MANY §4 needs `z^{1/50}=L^{.01386}>D=L^{.004}` ✓. The primes of D divide b, so `n_s≡−1` there ✓.
* `T=2^{2d/3+o(d)}`: dropping the Q-pair factor costs a constant ✓. The "at least one hit above `exp(L/exp(2w^.98))`" condition
  is **automatic**: the final block in log-log coordinates is `(1−η−h,1−η]⊂(1−2η,1−η]` since `h≈w^{−.1}<η=w^{−.02}`, and its
  quota is ≥1 ✓. The note half-says this (fix F5).

## 4. Spacing and emission

* Defective: for fixed disjoint lists the second digits give independent nonzero grids (MANY §5). Per label the failure is
  `exp(−Ω(d log w))=exp(−Ω(.002w))=L^{−c}` ✓. The j-th factorial moment is `≤T^jL^{−cj}`, and Markov at `T/w⁶` gives
  `w^{6j}L^{−cj}` ✓ (j>1/c gives `L^{−1+o(1)}`, more than needed).
* Contradiction: if no nondefective success has prime Q and negative bit, then
  `S₁≤−(N−#def)+M·#def≤−N+O(w²T/w⁶)`, with `M≤2log Q/c_Z+1≈2e^{−γ}w²+1` ✓. With `N≥c₀T/(2ℓw)` this gives `|S₁|≫T/w`, which is
  excluded off `L^{−.131+o(1)}` ✓.
* Emission: `(g/n_s)=1` because `n_s≡−1 mod q` for `q|g` and `n_s≡3 (4)`. Then `(−pg/n_s)=−(n_s/p)` for `p≡1 (4)`, so the
  negative bit makes `Q_s` split. `n_s` is squarefree, the roots exist, and MANY §5 gives coverage at
  `λ=2^{−w+d/6}`. Also `n_sλ≤8X2^{−d/6}<X/4` ✓. The lift is `A=bs, G=g|A, U=(A/g)c`, with credit bs and debt c ✓.
  **Replays:** reciprocity on 4,000 random `(p,g,b,s)` with p in the six classes mod 840 gave 0 failures. The full lift
  identities (`k≡3 (4)`, integrality, `g|x`, `gcd(U,x/g)=bs/g`, credit `bs`, debt `c`) held on 27,870 toy instances with
  all-split squarefree `n_s` and 0 mismatches. The CHARGE size lock was not replayed; it is inherited from MANY §5.

## 5. The one-sided passage

* The identity `∑_{distinct}∏x=∑_σ sgn σ∏_{cycles}p_{|c|}` (that is, `k!e_k`) and the bound
  `≥½S₁^k−A^kk!U^k` with `A=√(2k!)` held in 300 brute-force random cases (k=2,4,6, n≤9). In the regime `|S₁|≥AU` (3,000
  cases, k≤8, N up to `6k!`) the minimum of `distinct/S₁^k` was `0.795>½`. The "half" relies on there being only `k!/j!`
  permutations with j fixed points, so the error is `≲(k/A)²S₁^k`; the crude bound `k!` per class would not give it. The
  text should state this count, and `|p_m|≤M^mN≤U^m` for m≥2 (N≥1) (fix F6).
* k is even, so `S₁^k≥0` and the one-sided (5) is the right direction:
  `𝔼S₁^k≤2·LHS(5)+2e^{O(k²log k)}M^k𝔼N^{k/2}`. With `k²log k=O(log²w·log log w)=o(w)` and `𝔼N^{k/2}≤L^{o(1)}T^{k/2}`, the second
  term is `L^{−.277+o(1)}T^k` ✓. The Markov loss `(w/c₀)^k` is `L^{o(1)}` ✓.

## 6. Required fixes (by location)

* **F1 (§0, "Separate result").** State that §6 is also relative to §1, and hence to all §§1–4 inputs (GRH, DENSE, MESH,
  COUNT, CHARGE §3), and to MANY §5's COVER and CHARGE inputs. Give pins for MANY and SIDESTEP (`471e59584`). At present the
  §6 label lists only MANY §§3–5 and (5).
* **F2 (§0 Scope and §6 after (5); Screen F1 row).** Describe (5) as a parity-sensitive, growing-k (`k≍log w`) HL-type signed
  correlation. It needs short polynomial character sums mod p at length `p^{.05}`, is beyond GRH and two-point Hughes, and is
  not numerically testable. Add to F1 that (5) is false at odd squares, since `E_s=−Y_s` there.
* **F3 (§0 Triage).** Give §6 its own triage: NULL for STATUS (conditional reduction; also needs TAIL (10) for any fourth move).
* **F4 (§6 notation).** Several symbols collide: `c` is both a debt and the spacing constant, `k` both the level and the moment
  order, `M` both the sup bound and 𝓜*, `t` both §1's prime and the truncation, and `d` both the bank size and §1's gcd.
  Rename the local ones.
* **F5 (§6, second paragraph).** Say that the upper-subinterval hit is implied by the final-block quota.
* **F6 (§6, one-sided passage).** Make explicit the permutation count `k!/j!`, the bound `|p_m|≤U^m` and the displayed
  expectation/Markov chain.
* **F7 (§6 (6)).** Say that the probability is conditional on the period residue, and that `a=∑m_g` does not depend on s.
  Also note that the band primes exceed `L^{10⁹}` in the "used primes" ratio.
* **F8 (§6, last paragraph).** Note that `L^{−.131+o(1)}=o(L^{−.13})`, so §4's robust-deletion form is not needed for §6.

## 7. Coverage and what was not checked

* **Checked:** all of §6 line by line, and the §0 label/scope paragraph. The interface to §1's statement and to TAIL (1)
  (profiled) at `65863a2cc`. The use of MANY §§3–5 statements (not their proofs, which have reviews A–D). All exponents and
  thresholds. Toy replays (sympy, one process, under 15 s, in a `mktemp -d` scratch directory) of the cycle identity and lower
  bound, reciprocity, the lift identities and k=1 centering.
* **Not checked:** HUB §§1–5 proofs (including whether §1's count is correct). MANY's internal proofs (transfer, sieve,
  spacing lemma). Hughes, INTERSECT and GRH inputs. The CHARGE §3 lock numerics. TAIL §§2–6 beyond the input definition and
  the §6 θ threshold (`.134<.215` profiled, so TAIL's (10) test is in range). Any truth of (5) beyond heuristics.
