# REVIEW_CUBE_OPUSB — hostile cross-lab review of z128 CUBE (Astra author)

Reviewer: Claude Opus (Pi side agent z128-rcubeb), 2026-12-29. Object: `notes/z128/CUBE.md` at `82116a9dc`
(the diff `752b47eba..82116a9dc` adds only this note; there are no scripts or data to replay).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and precision only. I found no mathematical gap in §§1–6. Triage NULL and
STATUS delta "none" are correct. Nothing here is a CLAIMED proof of ES, and no major flaw needs an alert.

## 0. Coverage

* **Hand-checked line by line:** §1 (all of (1)–(4) and the surrounding deductions); §2 (the sign alphabets, the evaluation
  `v_i(z)=0`, surjectivity, the choice of the s_j, and the circuit rule); §3 (the alternative, the construction of χ, and every
  branch of the character case, including the size bookkeeping for (7)); §4 (the Burgess/Vinogradov mass and the BT cost of
  leaving 𝒟); §5 (the Fourier/CRT formula, the moment, Markov/union/Erdős–Turán, the sieve set-up, the level and the large-square
  switch); §6 (the gcd claim, the three-term identity, the reduced-denominator claim, and the factorial-tail count).
* **Replayed** (`uv run`, scratch dir from `mktemp -d`, ulimit 2 GB, <90 s, one process; script not committed):
  (a) for primes s≡5 (24) up to 5000, `(2/s)=(3/s)=−1`;
  (b) `(q/z)=1` when `z≡−1 mod 8q`, and `(q/z)=(p/q)=(q/p)` when `z≡3 mod 4, z≡−p mod q` (q ≤ 31, many p);
  (c) the mean of cos²(2πx/s) over units x is `(s−2)/(2(s−1))≤1/2`;
  (d) a toy instance at 12 random primes p≈10^49–10^50, p≡1 (24), with D_s=8, D_m=9, F_s=2·5·11 and F_m=3·7·13.
  For each, k is 4 primes ≡5 (24) times a prime ≡ z/m mod M, with (p/k)=−1. G_s and G_m were found by the sign rule (6)
  (G_m with (G/p)=1), and roots of (1) exist at every prime of k. Over all 2^5 roots: the moving identity
  `x/G=k(T+1)/(4G)−u²` with `4G|T+1`; equality of e with the BANK §8 floor (j, v, e); `D|u ⇒ D|e`. Static side:
  `X/G=UT−u²=uv+Te`, `0≤e<u`, `u<T/2<v`, the REMDESC §1 Type II equation `4G(uv+Te)=p+T` with `T≡3 (4)`, secondary label
  `=k`, and `h=4GJu−k=1−4Ge`. Other side: `4X₊−p=hT`, with `(h,J)=1` whenever `(J,k)=1`. §6: the three-term identity on both
  tests, `C=GU` (static), `gcd(u,X/G)=gcd(u,U)`, and the reduced denominator `=(u/g)²` at the D|u states with r squarefree and
  coprime to GD. All asserts passed.
* **Not checked:** the asymptotic analysis by machine (no p is large enough); the constants of the fundamental lemma; the
  priority comparison with JOINT §§18–21 beyond reading §0; the CAP_TO_ES pivot terminology beyond Theorem A and its
  corollary; the F-screen sample inputs (131, 241, 2521, 3361, 4545). CUBE makes no assertion at those inputs, so the screens
  are vacuous as stated.

## 1. §1 statement and algebra — correct

* (1)–(3) are pure identities given `k≡−1 mod 4D_sF_s` and `k≡−p mod D_mF_m`. With `kT=p+4Gu²` and `k≡3 (4)`: `T≡3 (4)`,
  so `4|p+T`; `4G|k(T+1)`, and `(k,4G)=1` gives `4G|T+1`; `D|U`, `D|u ⇒ D|e`, `D|X/G`.
  `e≤U/Y²≤Ju/(Y²−1)≤2u/Y` uses J≤Y. `e<u` gives `J=⌊U/u⌋`. `T≍p/k≫k` because `k≤p^{0.162}`.
* (4): `4Guv−p=T(4GJu−k)` and `4GJu=k+1−4Ge`, so `4X₊−p=hT`. `(h,J)|(k,J)=1`. "Pay iff h=1" holds for these u,v: if h>1,
  then `h|u` forces `h|p`.
* The moving side needs `G_mD_m|x` even when `3|G_m`. This works because the modulus `D_mF_m` contains `3D_m`. It deserves
  half a line (fix 6).
* `ω(r),ω(|h|)=O_ε(log log p)`: `log k/log Z=O_ε(log L)`. Correct.

## 2. §2 sign alphabets and the circuit rule — correct

* `v_s(z)=0`: `(2/z)=1` at z≡7 (8), and `(q/z)=(z/q)(−1/q)=1`. `v_m(z)=0`: `(q/z)=(−p/q)(−1/q)=(p/q)=(q/p)`. This is why the
  moving space is cut to `(G/p)=1`; it needs only p≡1 (4). `(3/p)=1` needs p≡1 (3). **Only p≡1 (12) is used.** The restriction
  to 1 (24) is harmless (the hard class).
* Joint surjectivity holds: the lift mod 8 and each Legendre digit at a≡1 (4) can be chosen independently. `w_s,w_m≠0` by
  `(2/s)=(3/s)=−1` (replayed). The pigeonhole over `2^{1+π(B)}=L^{o(1)}` patterns leaves `≫L/L^{o(1)}≫n` primes.
  `S≤(2L²)^n=p^{δ/10+o(1)}`.
* Circuit rule: we need G with `(G/l)=(−p/l)` for all l|k, i.e. a solvable root of (1). Since `π(k)=π(z)=0`, the last vector
  is automatically the sum. Independence of `w,v(t_1..t_{j−1})` in V_i^* lets us prescribe these values. The last condition
  follows from `(G/k)=v_i(z)=0` and `(−p/k)=+1`, which uses `(p/k)=−1` and k≡3 (4). Correct, and consistent with F1.

## 3. §3 producing the circuit — correct (the strongest part)

* Alternative branch. Let c=z/(Shab). Over F₂ two vectors are independent iff they are nonzero and distinct, so:
  `π(c)=α+π(a)+π(b)≠0`; both lists (h,a,b,c) and (h,ab,c) are circuits; and the classes a, b, c, ab are pairwise distinct (in
  particular `π(ab)` and `π(c)` differ by α≠0). So the Linnik primes are distinct, and none lies in S because `π(s_j)=0`.
  h>p^{4δ} exceeds them all. The two completions differ in p-sign by `f(ab)f(a)f(b)=−1`. The pigeonhole over h mod M and
  (p/h) costs Y^{2+o(1)}. With `|ℋ|≥p^{4δ}/(L^{1+o(1)}Y^{2+o(1)})≥H/Y⁴` and `m≤p^{.11δ+o(1)}≤H^{.4}`, all checked.
* χ construction. The minimal avoidance set for b is `{0,τ(z′),τ(z′a)}` for each a. The note's list is a superset, so the
  argument is fine. Multiplicativity by telescoping and `χ=f` on 𝒟 are both correct.
* Character case. `(p/k)=(p/S)σ(P)χ(z/S)` gives (8) exactly. I checked all four sign branches: (8)±, h alone, or fixed q
  then qh. In each, the circuit and distinctness hold (c∈𝒟 via `τ(c)=τ(h)` or `τ(q)+τ(h)`). The m bound holds since
  `q≤2p^δ` and `H=p^{4δ}` give `m≤p^{1.11δ+o(1)}≤H^{.4}`. `|ℋ|≫H/(LY^{2+o(1)})`. A fixed q lies off S and off M.
* α depends only on the trial dyad and is fixed before 𝒟 is defined. The later dyads use the same 𝒟. This is consistent.

## 4. §4 twisted negative supply — correct

* χ is real, so it factors through `8F_sF_m` (odd prime-power kernels have odd order). `σ=(·/p)χ` is nonprincipal because the
  conductor of χ is <p. Burgess applies uniformly on each class mod N=L^{o(1)} once V/N=p^{1/4+ξ−o(1)}.
* We have `log(log V/log y)<1/2` exactly when `ξ<√e·ε/2`, so the positive constant `1/2−log u` holds uniformly in the
  stated window. The error term `2^{π(B)}π(V)` is `o(Vφ(M)/M)` because `(log log L)²=o(log L)`.
* Leaving 𝒟: on each side `v_i(q)∈span(w_i,α_i)`, so at most 4 functionals, hence ≤8 raw patterns because of the (G/p)=1
  cut. The restriction to letters ≤R has proportion `O(2^{−π(R)/2})`. The modulus is ≤Q^{0.11}≤√Q, and BT gives cost
  `≪2^{−π(R)/2}/log Q`. The early series `Σ_k 2^{−π(k/14)/2}/k` converges, and its tail beyond log B tends to 0. The late part
  is `2^{−π(B)/2}log L→0` because `π(B)≫log log L`. Correct.

## 5. §5 sieve and large squares — correct

* Fourier/CRT formula: `E_s=(k/s)·((k/s)^{-1} mod s)`. `b^{-1}E_s` mod k depends only on b mod s, which gives
  `|cos(2πj z_s(bk/s)^{-1}/s)|`. The other roots and the shift give unit phases. For uniform l in (Z/S)^* the factors are
  independent with `E|cos|≤(E cos²)^{1/2}≤2^{−1/2}` (Cauchy–Schwarz is implicit; fix 5). At most o(n) primes s≥L² divide
  j≤e^{.02n}. The mean is `≤e^{−.33n}`. The per-class count `1+H/S`, together with `S≤H^{.4}` and `|ℋ|≥H/Y⁴`, costs O(Y⁴).
  The failure probability is `O(Y⁴)e^{−.23n}`, and the union over `e^{.04n}·2` cases is o(1). Erdős–Turán with K=e^{.02n}
  gives discrepancy `≪e^{−.02n}`.
* Sieve: a class mod Db gives a single arc of length `|I|/(Dbk)`, because the t-interval is shorter than k. The modulus is
  `Db≤Y e^{.01n}≤e^{.02n}`. The forbidden classes are `{0}` and `{k/(4GJD)}`, distinct and ρ(2)=1 (h is odd). Primes of k
  impose nothing. The remainder sum `≪n e^{−.01n}` is ≪Y^{−5}. Dimension 2, level `Z^{100}` (s=100) and
  `V(Z)≫(1e−4 n)^{−2}` give main `≫|I|/(Dkn²)≥Y^{−4−o(1)}`. That leaves enough room for the stated Y^{−5}.
* Large squares: `w²|r` with w>Z forces w∤m, since r is a unit at k. There are `2^{ω(m)}≤2^{n+3}` unit classes mod m, and
  for fixed r there are `O(1/δ)` primes l≥p^δ. The per-J loss bound does not depend on the interval, so the sum over J≤Y and
  both sides is a factor Y. The ratio to `|ℋ|2^nY^{−5}` is `≤Y^{10}(Z^{−1}+H^{−.3})→0`. The h-version holds:
  `h²+4GpJ²≡0 mod k` and u=(h+k)/(4GJ). Two o(|ℋ|) exceptional sets give a common good l. `2^{n−1}Y^{−5}≥e^{.6n}`.
* Key point: the large-square switch really does need the **prime** l to vary with m fixed. The note says this, and it is
  the right reason.

## 6. §6 payment gap — correct, and honestly scoped

* `gcd(u,X/G)=gcd(u,U)`, and the unfunded part divides r. The identity `4/p=1/A+1/(pC)+Gu²/(pAC)` holds on both tests, with
  `C=GU` static and `C=(T+1)/4` moving (G|C). For the reduced denominator `(u/g)²`, primes of D cancel. This includes
  `3|G_m`, where `v_3(C)≥a+1`. The note's word "therefore unlinked" matches CAP_TO_ES Theorem A, where a=0 means no word
  lowers the debt.
* Factorial tail: `Σ_{ω(k)≥h}1/k≤(log log P+O(1))^h/h!=P^{−c+o(1)}`, and `τ(k+1)G` choices give P^{o(1)}. Hence
  `P^{1−c_ε+o(1)}` inputs, as in SCARCITY §2. This is correctly limited to this auxiliary label.

## 7. Critique, debate and required fixes

**Substance, debated.** The partial payment D|gcd(u,X/G) is *planted*: D|x/G comes from the congruence on k, and D|u is
sieved. The relative floor error ≤2/Y is likewise just "a root in a relative window of size Y^{−2}". The real content is the
unconditional construction:
* a short squarefree k with n≍log p/log log p primes;
* (p/k)=−1, obtained via the f/χ dichotomy and Burgess, with no GRH (an improvement over JOINT's GRH);
* two simultaneous coefficient systems;
* an equidistributed 2^n root cube, with the varying-prime square switch.

This is sound and reusable. It does **not** move toward e=0 / r|U/D, and §6 says so itself (B2). The "next test" stays
Assessment. NULL is the correct triage. A merge into the existing FRONTIER §6 SCARCITY factorial-tail line is optional,
because §6 adds no new root cause.

**Required fixes (form):**
1. **§0 Result:** "exponentially small relative floor error" can mislead. State it as
   `e/u≤2Y^{−1}=2exp(−10^{−7}n)=exp(−c_ε log p/log log p)=p^{−o(1)}`, exponentially small in n≍ω(k) but *not* a power of p.
   Likewise quantify the partial payment: `D` is a power of 2 or 3 in `(Y/3,Y]`. "Rough" means primes `>Z=p^{c_ε/log log p}`.
2. **§0 Prior / §6:** `SCARCITY.md` is not in the tree at `82116a9dc`, whose base `752b47eba` predates `35f2d156f`. The link
   and the "SCARCITY §2/§4" citations dangle until the rebase onto main. Check them after the rebase, or pin them.
3. **§3 notation:** "In (7) only, h denotes the variable prime" is wrong as written. h is the variable prime throughout §3,
   while §1 (4) and §5 use h for the price `4GJu−k`. Say "in §3 and (7)". Also flag the overloads b (letter, class, modulus),
   a (class, shift) and e (Euler's number, floor).
4. **§0 Label:** after this review, update `Review:` to point to this file. Optionally note that only p≡1 (12) is used.
5. **§5:** say "first moment ≤ 2^{−1/2} by Cauchy–Schwarz" where the second moment is invoked.
6. **§1 moving bullet:** add that `G_mD_m|x` also holds when `3|G_m`, because the modulus `D_mF_m` contains `3D_m`.

None of these changes a claim. After fixes 1–3 the note can be exported as a WAVES line.
