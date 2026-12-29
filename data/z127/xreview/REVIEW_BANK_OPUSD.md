# Hostile cross-lab review (Opus) of z127 BANK at `99ac3e9ce`

Reviewed: `git show 99ac3e9ce:notes/z127/BANK.md` (123 lines; the commit adds only this note: no scripts, no data).
Context read: LEAST at `745dbcf8b` (§§0–8), H4_NOT_POLYLOG §5 Lemma 7b ((G0), (G1), (20)–(23)), STATUS rows 92 and 129.
Not an external record claim. No CLAIMED proof of ES. No major flaw found.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are clarity and scope fixes; I found no gap in substance).
**Triage: RECORD-qualifier** at most. This means one clause in the LEAST `K_sub` row once LEAST is integrated, not a new
row. Otherwise it is a WAVES line. The cap is not a record (see U2).

## 1. What was checked line by line (by hand)

**Packet algebra (§1).** I checked `1/x+(1+w)/y = 1/x+k/(px) = 4/p`. The integrality `k|1+w` follows from `w≡−1`.
Also `gcd(x,k)|p` and `p∤k`, `p∤x`, so `v_l(y)=v_l(x)` at every `l|w`. The parity condition at V makes
`v_l(x)−v_l(w)` even. Primes of W outside V have `v_l(w)=1≤v_l(x)`. Hence `den z=r²`, `rad r⊆V`, `rad r|y` and
`(r,2p)=1`. On sizes: `log rad r ≤ |V|(100 log L+log 2)` and `n log Y ≈ 100D` (since `D²=L log L`). This gives ≤400D in
§5 (4n letters) and ≤200D in §4 (first bank only). Finally `max v_l(r) ≤ j_v+1`. All correct.

**Joint vs factorwise (the main hidden-hypothesis test).**
* *Squares.* `G²=∏ Sq(t_i)` is a product of cyclic groups. If they have pairwise coprime orders `(t_i−1)/2`, then a
  subgroup that surjects onto each factor is the whole group. I checked that every prime s is handled:
  * s=2: the mod-4 prescriptions (3,3,3), (3,1), or `h≡−q (4)`.
  * odd s≤T: "avoid 1" at all but the last position. In §4 h avoids 1 at every odd s|U.
  * s|F: avoid 1 in §5. In §4, q≢1 is discarded.
  * s=ℓ (§5): avoid 1.
  * s>T, s∤m: the B-exclusion of §3, with B small enforced on all non-last primes. This works because B on a class omits
    s|m, and avoiding 1 at s|m makes it equal the full B.

  Coprimality is needed, not decorative (toy replay below: 56/176 non-coprime cases fail jointly).
* *Signs.* `G/G²≅F₂^j`, and the reachable sign set is `sign(W_V)+span(letters outside V)`.
  * §4: the vectors are x=(−,+), b=(−,−), and every list letter has total sign `(v/k)=(p/v)=+1` (since `v<ℓ`). The four
    choices K, K·b^{±1}, W_V and W_V·b^{±1} hit all four cosets, and each is squarefree and divides x (`b|F|x`, b∉V).
  * §5: the ℓ column has product `(ℓ/k)=(p/ℓ)=−1`. The auxiliary columns have product `(r/p)`. Multiplying the
    negative-product columns by c_ℓ and prescribing their first j−1 coordinates to be `e_i` gives a basis of the +1
    hyperplane, so together with c_ℓ a basis of `F₂^j`. Each needed sign class mod r∈{7,11,13} has a representative ≠1.
    If ℓ=3, "avoid 1" forces the residue, but c_ℓ is only needed to have product −1, which reciprocity makes automatic.
    The ordering ℓ → aux → d is acyclic in every sub-case (d=ℓ: the aux primes are <ℓ, so they have positive product;
    d∈U with ℓ>T: ψ omits ℓ). There are enough aux primes: d→∞ because a squarefree conductor →∞ has largest prime →∞,
    so only ℓ can remove one of 7, 11, 13.
* *Valuation parity.* W_V is the set of odd-valuation list primes in both branches. External letters (ℓ, aux, b, 2 or
  small primes of U) carry no constraint and appear with exponent ≤1. Correct.

**§2 bank lemma.**
* Collision count: distinct integers. `log|diff| ≤ 2R n log 2Y = O(RD)` and `log P≥D` give O(R) prime factors per pair.
  `#t≤P≤N` gives `ΣC_t ≪ RN²`. Markov and Cauchy give image ≥ `P/(RL^30)` off `P/L^30`, hence index ≤ `2RL^30 ≤ exp(2D)`
  (`R≤⌈exp(L/n)⌉≤2e^D`).
* Large sieve: `Σa_n² ≤ j!M^j`, length `(2Y)^j≤P²`, conductors ≤2P, primes t give primitive characters. The count is
  `≪P²(jY^{.2}/M)^j`, with parenthesis `L^{−79+o(1)}`. Also `j log Y=(2−o(1))log P` because `log Y=o(D)`, so the count is
  `P^{.46+o(1)}`. The note's `P^.8` is safe.
* Random completion: maximal subgroups containing H₁ have prime index l | index (O(D) of them). Orthogonality gives
  `1/l+Y^{−.1}≤.51`. The failure probability is `O(D·.51^n)`, which is smaller than any power of L since
  `n≍√(L/log L)`. Markov per dyad plus a union over O(L) dyads and 4 banks works.
* Property 2: the cube contains the forward cube of the first half and generates Sq (squares of generators of a cyclic
  group generate its squares). Diameter ≤ `3|Sq|/|S|`, then radius ×R and a translation give exp(O(D)). Correct.

**§3 primes in progressions.** I checked against the exact (G0)/(G1) in H4_NOT_POLYLOG §5:
* With `U_G=exp(C₀D)` and `x=exp(CD)`, the exceptional definition gives `u=(1−β)log x < C/(κ_G C₀)`. So (G1)
  ≤ `C_G u e^{−C/C₀}x` (plus a negligible term), which is small for C/C₀ large. (G0) needs `C≥6cC₀`.
* The class count divides the total error by φ(m), so the bound is uniform. The induced→primitive correction is ≤ log m.
  The exceptional term `+x^β/β` is favourable when ψ(a)=−1. Page uniqueness is inside (G). A fixed conductor cannot be
  exceptional for large U, so f→∞.
* The deficient-class count `O(φ(m)D/L^{25})` holds.
* B estimates: BT at s≤√P, and at most 2 large s otherwise. Summing dyads gives `Σ_dyads 1/log P ≍ log L`, so the
  q-mass is `O(log L/(T log T))=O(1/log log L)`. Correct. The progression version at ms≤X^{.6} and the exclusion error
  term are both correct.

**§4.** The q-range starting at ℓ is right: every negative integer has a negative prime factor, and that factor is
automatically ≥ℓ, so LEAST §2's lower power p^κ is indeed unnecessary. The mass is `≥1/2−log u−o(1)`. Discard masses:
* §2 exceptions: `O(L^{−24})`;
* q≡1 mod s|F: `O((n/Y)log L)`;
* B: o(1);
* deficient h-class by inversion with BT mod F (`q≥X³≥F²`): `O(φ(U)L^{−24}log L)`.

The signs follow from reciprocity with `4x≡p`. The conditions `h<ℓ` and `b<ℓ` hold (`b≤2Y<2X<X³<ℓ`). Also `k=qh≤p^{θ+ε}`.
§6's diameter step loses a factor ≤3|Sq(h)|, which is exp(O(D)).

**§5.** List choice: the two lists are disjoint, and odd real conductors are squarefree with 2-part ≤8, so f divides
both `lcm(U,ℓ)F_i` only if f | lcm(U,ℓ). The parity of j gives `ψ(k)=(−1)^j=ψ(−p)`. The m-size budget is
`C₀=3A+600 ≥ 3A+400+o(1)`. Random residues at the large primes of m give class probability `O(φ(U)/φ(m))`, so the
expected number of deficient hits is `O(L^{−22})`. `k=exp(O(D))`, and exponents mod |G²| are ≤k. Correct.

## 2. Independent replay (toy, algebra only)
Scratch was `mktemp -d` (`/tmp/bankrev.kJkM/toy.py`), run with `uv … --with sympy`, `ulimit -v 2e6`, in under 60 s,
one process. The test domain:
* primes 10000<p<10600, p≡1 (4);
* k=t₁t₂ with t_i odd primes <60 and k≡3 (4);
* toy "list" V = the odd primes >3 dividing x; the free sign letters are the rest.

Results:
* `(r/k)=(r/p)` held for all 3909 odd primes r|x (the reciprocity identity behind every sign column).
* Coprime half-orders with both projections of V² surjective: 956 cases, 0 joint failures.
* Non-coprime half-orders with both projections surjective: 56 of 176 fail jointly (the coprimality hypothesis is
  necessary).
* 187 parity-constrained packets w≡−1 were built and checked exactly in `Fraction`: the identity `4/p=1/x+1/y+1/z`,
  `den z` a square with `rad ⊆ V`, `rad|y`, `(r,2p)=1`. 0 failures.

**Not checked:** asymptotic thresholds, the constants A, A′, C, C₀, any numerical onset, (G) itself beyond the H4
formulation, Burgess, effectivity (none is claimed), the literature or priority, and the LEAST §§5–8 comparisons beyond
reading them.

## 3. Challenges (utility, scope, falsifiers)
* **U1, utility.** By the note's own Limit, full generation is not a route to cap 0. For polynomial k the divisor count
  of x is p^{o(1)}, so actual divisors cannot cover G. `K_full` is not a tracked quantity. The gain over LEAST is also
  qualitative only: H=G instead of odd index, at the same exponent, and it loses effectivity (LEAST §3 is effective,
  while BANK uses (G) with effectivity only an Assessment). Worth one clause in STATUS at most.
* **U2, cap.** `log cap ≍ √(log p·log log p)` here, against `log(1+cap) ≪ (log log p)^C` in LEAST §5, SYNTHETIC P and z85
  A. So it is not a cap record. The genuine new point is the *root support*: every root prime is ≤2(log p)^{100}, with
  ≤4n of them, in a Burgess window, at every large p≡1 (4). In LEAST §8 the root also contains W's odd-valuation primes
  of x/b, which can be large (`v_l(w)=(1+2d₀)T`). In SYNTHETIC P it contains the prescribed Q. The note compares only
  with SYNTHETIC.
* **U3, the screens are adequate.** F1 matches my check: at odd-square N every letter has `(r/k)=(N/r)=1`, and `(2/k)=1`
  when 2|x because `k≡7 (8)`. F2 and F3 are honest. Nothing averages over p.
* **Priority** is unchecked (the note makes no priority claim).

## 4. Required fixes (by location)
1. **§5, first paragraph.** State that the §2 lists are built excluding ℓ (it is said only at the start of §4, before
   the case split). This matters only in §5, where ℓ≤X³ may lie in [Y,2Y], and both the parity-free ℓ column and
   `lcm(U,ℓ)F` need ℓ∉V.
2. **§3, "(1−β)log X=O(C/C₀)".** Rewrite it as `u=(1−β)log X<C/(κ_G C₀)`, so that (G1) ≤ `C_G u e^{−C/C₀}X`, and require
   `C≥6cC₀`. Cite H4_NOT_POLYLOG §5 Lemma 7b (G0)/(G1), not "around (20)", in §0 and §3.
3. **§2, pool for the second halves.** Say that all four banks draw sequentially from one pool that excludes all first
   halves and the excluded prime, with distinctness across banks (the current wording is "the first lists").
4. **§0 Scope / §1.** Quantify the cap: `log max v_l(r) ≪ √(log p log log p)`, i.e. p^{o(1)}, far above LEAST §5. Add the
   LEAST §8 root-support comparison (U2). Note that in the small-ℓ branch `k=exp(O(D))`.
5. **§0 Label.** Add "Page–Landau (inside (G))". Say explicitly that, unlike LEAST §3, this result is not claimed
   effective.
6. **STATUS delta.** Keep LEAST's effective `K_sub` clause separate from the BANK clause, for example:
   "(z127 BANK, rel. additionally (G) and the large sieve, not claimed effective: at some such window even ⟨primes of
   x⟩=(ℤ/k)^×, with root support ≤2(log p)^{100})".
7. **Export hygiene.** `notes/z121/BANK.md` already exists and is cited in FRONTIER §6. Always cite the full path
   `notes/z127/BANK.md`.
8. **Review line.** After this review, record it as one cross-lab review, with the toy algebra replay only.
