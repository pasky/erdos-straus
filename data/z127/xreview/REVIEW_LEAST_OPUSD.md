# Hostile cross-lab review — z127 LEAST at `d2ee8fbd5` (Opus, reviewer "OPUSD")

Target: `git show d2ee8fbd5:notes/z127/LEAST.md` (Astra-authored). Diff `61a291a9c..d2ee8fbd5` touches only the note
(no scripts or data). It adds §0's R2 block and §§5–8, and rewords §2's Lemma quantifier and §3's fallback sentence.
Focus: R2 smooth packet §§5–8 (RECORD candidate). I also hand-checked §§1–3, which are not in the diff.
Other reviews of LEAST were deliberately **not** read before writing this one.

## Verdict

**ACCEPT-WITH-FIXES.** Triage: **RECORD** (repository comparison, §1B capped relaxation; "cross-review owed" until a
second review lands). I found no mathematical gap in §§5–8. Every step I checked line by line holds, including the sign
bookkeeping, parity, lift, collision-pair, diameter and valuation steps, and the quantifier order. The required fixes are
about labels and dependencies, plus one wording overclaim. No CLAIMED proof of ES; ES remains open.

## 1. What is new, and whether it is real

Claim (3): at every sufficiently large prime `p≡1 (8)` there is a linked packet. It has square denominator `r²`,
`(r,2p)=1` and `rad r|Y`, with `log(1+cap) ≪_ε (log log p)^C` and **at the same time** `0<k=4x−p≤p^{θ+ε}`,
`θ=1/(4√e)≈0.1516`.

How this compares with the repository masters (STATUS §1B):
* z85 A at a prime gives `log m ≪ log p`. That is a large power of p, so x lies far outside the ES range.
* z85 B gives `log m ≪ (log q)²/log log q` unconditionally, which is superpolynomial in p when `q=ℓ≈p^θ`.
* z120 P gives `m≤Q^M` with a large absolute M, so `m>p` is possible at `Q=ℓ>p^{1/M}`.

So a shift **below p, indeed ≤p^{0.152+ε}**, together with a polylog log-cap is new to the repository, unconditionally.

Could this follow trivially from older results? No. Taking s=q (a negative prime ≤p^θ) in z85 A forces `m₀≡−p mod s` at
size about `s^{6/ρ}≫p`. The genuinely new mechanism is this:
1. Put the large negative prime q **into the window**, `k=qS`, with only a polylog-smooth cofactor S.
2. Pay for the correction at q in the *root exponents*. The digit budget is polylog for all q outside an `o(1)`
   reciprocal-mass set: a collision-pair second moment *averaged over q*, then a Cayley-graph diameter bound.

This replaces z85 B's GRH-or-radix correction basis by averaging over the free choice of q, which is legitimate because
q is an auxiliary variable at fixed p. The idea is clean and correct.

The significance is modest but real. The cap is still `exp((log log p)^C)` and the root support is unbounded (the note
says so honestly). The gain is a new *quality* dimension, namely the window, for an existing relaxation record.

## 2. Line-by-line check of §§5–8 (hand-verified)

**§5 branch split.**
* **Small ℓ, `Q₀<ℓ≤p^κ`.** SYNTHETIC P (13) gives `m≤ℓ^M≤p^{κM}<p^{θ/2}`, uniformly in p (SYNTHETIC §11, "uniformly in
  p"). Its packet `x=K, y=pK(1+s^H)/m, z=y/s^H` has `r=s^{(H−1)/2}`, `(r,2p)=1`, `rad r|y` and
  `log H≪(log log Q)^C≤(log log p)^C`. ✔
* **Bounded ℓ ≤ Q₀.** CAP_ZERO Corollary P: the window is q or qF_a, where q is the least prime `≡3 (4)`, `≡−p (ℓ)`, so
  the window is bounded in terms of Q₀, and so is the cap. ✔
* **Large ℓ, `ℓ>p^κ`.** Here every polylog prime is a residue at p. ✔
* The three branches cover all p. κ is absolute because it depends on SYNTHETIC's M. The threshold in p depends on ε. ✔

**§2 lower bound (used in §7).**
* Burgess at `Z=p^{1/4+ξ}` gives `(1/2+o(1))Z` negative-character integers.
* Mertens: at most `(log u+o(1))Z` integers have a prime factor above y.
* With `u=(1/4+ξ)/(θ+ε/2)`, `u<√e` iff `ξ<√e·ε/2`, which is satisfiable.
* Every surviving negative integer has a negative prime factor in `(p^κ,y]` because `ℓ>p^κ`. Counting multiples gives
  reciprocal mass `≥1/2−log u−o(1)>0`. ✔
* The Brun–Titchmarsh class count `φ(D)2^{−|J|}` is correct (fix q mod 4, then reciprocity and CRT). The dyadic sum over
  `(p^κ,y]` is `O(log((θ+ε)/κ))=O_κ(1)`. ✔

**§6 bank.**
* (4): `log D≤n·EA log U≤δEAU`. ✔
* Conductor ranges sit inside CAP §4's window `[X^{100/γ},exp(U³)]`: `V₁/2≥X^{100/γ}` since `B>2000/γ`, and
  `b²D≤exp(O(U))`. ✔
* Random-draw union bound: `Σ_j b^{2(1−γ)}(Cn log V₂·V₂^{−γ})^j=o(1)`, using `b²≤V₂^{γ/100}` (from `E>200B/γ`) and
  `n log V₂≤V₂^{γ/4}`. ✔
* The η-cut pool has size `≥.49|𝒯|` because η, of conductor b, is not bad. ✔
* `F₁,F₂`:
  * j-products are `<(2X)^j≤b²/e`;
  * there are more than b of them because `(1+2γ)log b−O(log X)>log b+O_B(1)` when `b>X^{1000/γ}`;
  * two of them are equal mod b, and distinct integers below b² that agree mod b differ mod b². ✔
* Mod-8 bookkeeping. I checked both cases:
  * if `u=1`, then `qS≡qτ^ν≡3`;
  * otherwise `qτ^ν≡7 (8)` and `S≡5τ^ν`, so `qS≡35≡3 (8)`.

  `(b/u)=−1` from b being a nonsquare mod 3 and 7. ✔
* η-sign of the target: `η(−p/q)=η(p)η(q)=(b/q)` (using `b≡1 (4)` and `b<ℓ`). This matches
  `η(uF₁Z)=(−1)^{[u≠1]+j+j′}=(−1)^ν`, so the η term contributes exactly +1. ✔
* The other characters mod b are each `≤(b²D)^{−4}`, and there are fewer than b of them, so the error is <1. ✔
* Joint b²/D step: expand `1[Z≡z₀ mod b²]` over all characters mod b². Every product with a nontrivial D-part involves
  some v_i, so it is not bad. The error is `≤X^{−ρj′/2}≤(b²D)^{−4}`, below the main term `≥1/(b²φ(D))`. ✔
* Uncontrolled conductor-b² characters with trivial D-part are never needed, because z₀ is fixed by pigeonhole. This
  correctly avoids the gap CAP §5 flags. ✔
* Conclusions:
  * `bD|x` and `b²∤p+qS`;
  * S is squarefree (u, the F primes and the Z primes are disjoint);
  * x is odd.

  The S budget: `8δAE/ρ=0.08ε<ε/2`. ✔

**§7 correction at q.**
* Discards:
  * failure of (5) at all J of the b: mass `≪2^{−J}`;
  * the first n₀ v_i all squares at q: mass `≪J2^{−n₀}`.

  Both use Brun–Titchmarsh with a polylog modulus, fixed before q. ✔
* Collision pairs: an off-diagonal pair gives a nonzero integer of log size `≤2R log D`, which has at most
  `2R log D/log Q=O_κ(R)` prime divisors in the dyad (because `log D/log Q≤δEA/κ`). Hence
  `Σ_qC_q≪QN+RN²≪RN²` since `N≥Q`. ✔
* Markov exceptions: `O(Q/U³)` per dyad, total mass `O(J/U²)=o(1)`. Cauchy then gives `|image|≥N²/C_q≥Q/(RU³)`. ✔
* (7): `(x/q)=(p/q)=−1` gives `(W/q)=−(b/q)=(−1/q)`. `(x/t)=(p/t)=1` gives `(W/t)=−(b/t)=−1`. Coprimality holds since
  `gcd(x,k)|p` and `x<p`. ✔
* A₀ contains a nonsquare v_i, so it has odd index, so `−1∈A₀`. Then `−1/W∈A₀∩□=A₀²`, because squaring is bijective on
  `G/A₀`. ✔
* Diameter: the step set is the symmetric cube, which contains 0. Balls around every third vertex of a geodesic are
  disjoint, so `(L/3+1)|C|≤|A₀²|<2Q`, giving `L≤6RU³`. The covering radius is `L·R`, and translating by
  `(W∏v_i)^{2c}∈A₀²` keeps coverage, so nonnegative exponents ≤J₀ suffice. ✔
* `R≤U^{2/δ}+1`, so `J₀≪U^{3+4/δ}`, which is polylog. ✔

**§8 packet.**
* `A₁≡−1 (q)` and T odd give `w≡−1 (q)`.
* At `t|S`, `A₁` is a nonresidue and T is an odd multiple of `(t−1)/2`, giving `−1`. For u=3,7 this needs `3|T`, which
  Lemma S supplies. ✔
* Identity: `1/x+(1+w)/Y=1/x+k/(px)=4/p`. ✔
* Valuations, at every prime l of w (all such l divide x and are prime to pk): `v_l(Y)=v_l(x)` and
  `v_l(w)≡v_l(W)≡v_l(x) (2)`. This holds both when `v_i|W` and when `v_i∤W`, and `v_b(w)=0` thanks to `b∥x`. The last
  point is exactly why `b∥x` is needed: if `v_b(x)` were even, the parity would fail at b. ✔
* `cap≤T(1+4J₀)/2`. ✔

**Toy replay (algebra only, CERTIFIED-level for the finite identities, not for any asymptotic input).**
* Setup: scratch `mktemp -d`, uv with sympy, `ulimit -v 2e6`, ≤90 s, one process.
* The script implements §§6–8 with small parameters: `p≈10⁷`, one v, b=17, q of a few thousand, and pool primes below
  800 cut by `(t/p)=1` and `(t/b)=−1`.
* Over about 50 p, it found 7 packets with a covering exponent in `[0,40)²`.
* All assertions passed in every case: the exact `Fraction` identity `4/p`, `den Z=r²`, `(r,2p)=1`, `rad r|Y`, `b∥x`,
  `D|x`, x odd, the (7) signs, and `qS|1+w`.
* Example: `p=10005601, q=3253, S=199, k=647347, W=156661, d=(7,28), T=99`, with root primes `{41,3821}`.
* There were no failures. The 'nosol' outcomes only mean the toy box was too small.

The toy does not test the size constraint `k≤p^{θ+ε}` (toy k can exceed p) or the analytic existence claims.

## 3. Inputs and the use of (G)

* §§6–8 invoke no Gallagher, Linnik or Page step **directly**:
  * the b primes come from a *fixed* progression mod 84 (fixed-AP PNT);
  * the v_i are plain PNT primes;
  * all progression counts are Brun–Titchmarsh upper bounds at polylog moduli.
* (G) enters **only** through z85 Lemma S (the conductor limit `4X^δ` at `X=U^A`, with the exceptional-prime omission
  there) and through the small-ℓ fallback SYNTHETIC P §12 (b_i in a progression of modulus polynomial in Q).
* Both are previously reviewed imports, used at their stated hypotheses. Lemma S is used at "every large X"; SYNTHETIC P
  is used for any large prescribed nonresidue Q, uniformly in p.
* No new uniformity is asked of (G). Taking no effectivity claim for R2 is correct, because Gallagher-route effectivity
  is only an Assessment (H4_NOT_POLYLOG Lemma 7b).

## 4. Required fixes (by location)

1. **§0 R2 label: dependencies are both over- and under-listed.**
   * Over: "z85 CAP §§3–6" imports CAP §§4–6, whose CAP label carries z80 TZ/Stark, z81 I/P and z84 §6. None of these is
     used: TZ/Stark only serves Theorem A's choice of s. What is actually imported is Lemma S (§§1–3), and from §4 only
     the bad-character count and the without-replacement shortening. The §5/§6 arguments are re-proved in LEAST §6.
     Replace with that.
   * Under: z81 CAP_ZERO Corollary P (rel. effective Linnik), used in §5's bounded-ℓ case, is missing. Brun–Titchmarsh
     and reciprocity, used in §7, should be named in this label too, not only via "§2's prime inputs".
2. **§5 Comparison, "q outside a sparse exceptional set suffices".** This overstates. The discards from (5) and from the
   squares test remove up to half of the q-mass; only the collision exceptions are `o(1)`. Reword to "q outside a set of
   at most half the negative reciprocal mass".
3. **§0 R2 STATUS delta.**
   * Drop "absent a stronger result".
   * Say explicitly that the delta is merged into the existing z120 row of §1B (it must not become a new row; the §1B
     6-line cap is already strained). Suggested clause: "z127 LEAST §§5–8: same log-cap scale at `U=log p`
     simultaneously with `4x−p≤p^{1/(4√e)+ε}` at every large `p≡1 (8)` (root support unbounded; rel. z85 Lemma S, z120
     P, BT, Burgess)."
4. **Notation (form).** Letters are reused with different meanings:
   * B: §2 bound vs §6 exponent;
   * J: §2 prime set vs §6 count;
   * D: §2 `4∏b` vs §6 `∏v_i`;
   * M: §1 `(p+k)/4` vs SYNTHETIC exponent;
   * Z: Burgess length vs third denominator vs subset product;
   * T: dyad vs Lemma S's multiple;
   * Q: dyad vs SYNTHETIC's Q.

   Rename at least in §§5–8 (e.g. B→β₁, E→β₂, Z_sub, the dyad `(Q,2Q]`→`(Q₁,2Q₁]`).
5. **§7.** Name n₀, the number of first v_i used in the squares discard, and state the choice order:
   `ε → κ → J → n₀ → p`. §7 also says "Choose J in §6", which reads circularly; state once that J depends only on
   (ε,κ).
6. **§5 Theorem.** "Indeed such q have reciprocal sum ≫_ε 1" should refer to the *eligible* q after the §7 discards.

None of these changes a statement's truth.

## 5. Labels, scope, falsifiers

* **Labels and scope.**
  * PROVED (rel. the inputs, after fix 1) is appropriate.
  * The scope is honest: no polylog cap, unbounded root support, not necessarily the §3 window, no effectivity, no
    priority, no ES.
* **F1–F4.**
  * F1 passes: at odd squares there are no negative primes, and only primes are claimed.
  * F2 passes: `p+k≡4 (8)`.
  * F3 passes: primes only.
  * F4 passes: no restricted-line claim.
* **FRONTIER §4 screens.** No pooling over shifts, no averaging over p, no local-global principle. All averaging is over
  auxiliary choices at the fixed p. ✔
* **Sharpest claim, "polylog digit budget before the common power".** True: `J₀≪U^{3+4/δ}`. The cost is dominated by T
  from Lemma S.

## 6. Coverage: what was and was not checked

**Checked by hand:**
* §0 statements versus the body;
* §§2–3, all signs and the Linnik / bounded-h / k=3 cases;
* §§5–8 line by line, as in §2 above;
* the interfaces to SYNTHETIC P (13) and its packet, read in full in §§10–13;
* CAP_ZERO Corollary P (statement and proof read);
* CAP §4's bad count and shortening lemma (read; the statement matches the use).

**Toy replay:** the §§6–8 algebra, as in §2 above.

**Not checked:**
* CAP §§1–3 (dispersion estimate D, Lemma S) internals;
* SYNTHETIC §§11–13 internals beyond the structure;
* the (G) / MV III provenance;
* Burgess, Brun–Titchmarsh and Mertens as standard;
* §§1–3's effectivity in detail;
* external priority or literature;
* §4's REMDESC/WILD3 comparison sentences;
* §8's "Next test" paragraph (heuristic, no claim).
