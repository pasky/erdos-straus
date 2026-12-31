# Hostile review: `notes/z136/REACH.md` at `0477dfea0` (Opus 5.5, cross-lab of Astra work)

**Verdict: ACCEPT-WITH-FIXES** (fixes are form, scope and wording; I found no mathematical error).
**Triage: BARRIER-SCOPED is confirmed.** STATUS delta: none. Put it in FRONTIER §6, **merged** with the existing
quadratic-character / Type I sign root cause; do not open a new line (see §5 below).
No CLAIMED proof, and no major flaw.

Scope of this review: I read the note in full (§0–§6 and the screens). The note adds no scripts or data, so the diff
`fe0055107..0477dfea0` restricted to the lane note has only `notes/z136/REACH.md`. I re-derived every displayed identity
by hand and replayed the finite claims below (uv/sympy, one process, `ulimit -v 2000000`, scratch in `mktemp -d`,
each run under 60 s).

## 1. Line-by-line check of the deductions

**§2, cross-ratio.** For `s=(0,1/x,1/x+1/y,4/n)`, `u=y²/((x+y)(y+z))`. Since `4xyz=n(xy+xz+yz)`, we get
`(x+y)(y+z)=y²+4xyz/n`, so `1/u=1+4xz/(ny)`. ✓. Under S₄ the orbit of `u∈(0,1)` meets `(0,1)` only in `{u,1−u}`, and
`1−u=1/(1+4·(1/(16R)))`. ✓. Any real Möbius bijection between the two 4-sets preserves the cross-ratio of the matched
labelling, so `u_S∈{u_T,1−u_T}`. Conversely, triple transitivity gives the map. ✓. The three middle choices give the three
R values, and their ratios are squares. `nxyz/R=(ny)²` and `(1/(16R))/R` is a square, so `K=sf(nxyz)` is invariant along
any chain through any inputs. ✓.

**Normal forms.**
* (1): `1/(GAB)+(A+B)/(qGABt)=(q+m)/(qGAB)=4/q`. ✓. Also `2GAB≤q`, so `G<q`, `qG` is squarefree, and `qGt²` is the only
  integral R. That makes the normalization unique. ✓.
* (2): the identity holds, and absorbing the square part of K into a, b, c leaves h unchanged. ✓.
* (3) and the R-lists of (2) are correct. ✓.
* At a prime, p cannot divide all three slots, since `4=1/x′+1/y′+1/z′` is impossible. So targets at p are Type I or
  Type II, and a Type II target has `p|K`. ✓.

**Direct-move test.** I checked all 3×3 equalities and 3×3 complement equalities.
* `qGt²` integral matches only `Kb²` or `Kc²`. The complements `1/(16Kb²)` and `p²/(16Ka²)` have even reduced
  denominators, since p is odd.
* `GA²/q` has reduced denominator exactly q. It matches neither `Ka²/p²` nor any even denominator.

So a direct move holds iff `K=qG` and `b=t`. ✓. For (4), `k=4Kat−p` gives `kh=4Kt(t+c)−ph=N`. ✓. The converse gives
`4Ktc=ph+1`, hence `c>0`. ✓.

**Relay (5).** `(Kt(t+b),Kb(t+b),nKtb)` with `n=4Ktb−1` is (2) at `h=1`. Its integral R values are `Kb²` and `Kt²`. ✓.
"Arbitrary intermediates are exactly as powerful as one" is correct: the invariant forces any chain to end in a Type I
target with `K=qG`, and (5) reaches every such target in two moves. ✓.

**Sign.** Every prime ℓ of `k|1+4Kb²` is odd, does not divide K, and has `(−K/ℓ)=1`. Also `χ(k)=χ(−p)=−χ(p)`, because χ is
odd. For `p≡1 (4)` this gives `(K/p)=−1`. ✓. This is the classical Type I quadratic obstruction, recast. q=2 has `K=2`,
which is impossible since `p≡1 (8)`. ✓.

**§3, Lemma (6).**
* The identity `N=(4GtA−1)(4GtB−1)` with `B=tm−A` is correct. ✓.
* `Q≍UTFM`. ✓.
* (7): the case split on `max(F,M)` versus UT is exhaustive. In each averaged case the constant term is prime to the
  coefficient (`≡−1 mod 4Gd`, resp. prime to `4Gd²`), the size is `O(Z³)` and the polynomial has no zero. ✓.
* I re-derived the greedy-block second-moment lemma: a bounded number of blocks, then `τ(n)²≪Σ_{h|n,h≤Z}τ(h)^j`, at most
  one root mod `h` coprime to the coefficient and none otherwise. It is uniform in the coefficient. ✓.
* Short periods: `≤τ(N)(2X/(4qGt)+1)≪Xτ(N)/(qGt)`. ✓.
* Long periods: `qGat>2X>p`, and `pKtc>p`. So the least slot `qGac≤3p/4`, giving `ac≪X/(QU)≪T`. ✓.
* (8): mod `t+c` we have `N≡−(4GcA+1)(4Gc(cm+A)−1)`. ✓. The tuple `(G,A,m,a,c,divisor)` determines t, then q, h and p.
  This injection is valid. ✓.
* Final count `X(UT)^{−1+ε}L^{C+O(1)}`. ✓.

**§4, supply.**
* `4du=l+1` gives `4duv=q+u+v`. This is (★) of FRONTIER §2.1 with `(u,B,C)=(u,v,d)`. ✓.
* `Gt=Gw≥√d≥Z^{.4}`. ✓. Distinct l give distinct answers, via `qdu=q(l+1)/4`. ✓.
* `μ≍log Z` needs many u: u=1 alone gives O(1). So BV, or at least an average over moduli up to `Z^{.1}`, is genuinely
  used. ✓.
* The 2r-th centered moment bound `O_r(μ^r)` is correct (Bernoulli, no singletons).
* The CRT-to-integer transfer error is `Z^{8r}/Q=Q^{−0.92}`. ✓.
* Markov then gives exceptions `≪Q/log^r Q`, even among integers. ✓.

**§5, profile.**
* The count of Type II answers at q is `O(q^{2/3+o(1)})`. This uses `q+4GA²=m(4GAt−1)`, which I checked, and then
  `AB<q^{2/3}` with t|A+B fixing G. ✓.
* Forbidden classes `−k mod q` are nonzero, since `N≡1 (q)`. ✓.
* At least 1/3 of the unit classes remain above an absolute cutoff. ✓.
* The modulus `4qGt≤4q²`, because `Gt≤2GB≤q`. ✓.
* (9), the BT relative bound and the conditioning factor (≤2 at primes ≤B, ≤3 at B<ℓ≤H, bounded at 2·3·5·7). ✓.
* Outside E: `(UT)^{−1+2ε}=(UT)^{−3/4}`. ✓.
* On E: (4) depends only on `(q,G,t)`, and Cauchy against `|E|≪_{C,J}Q/log^C Q` is fine with C chosen after J. ✓.
* For `q>X^{1/10}`: (6) applies with `V=(log X/10)^J≤log^J(2q)`. On E, `(X/Q+1)τ(N)` per pair. ✓.
* The quantifier order J → B₀ → profile → X is stated and consistent. ✓.

**§6, relay.**
* `χ(k)=1` on the progression `k≡−p (4Ka)`, so there are two unit classes for p mod k. The product
  `∏(1−2/(k−1))→0` because the reciprocal sum over the progression diverges. ✓.
* `gcd(k,Ka)=1` because `k<p` (the note leaves this implicit).
* `b=(p+k)/(4Ka)`, `k|1+4Kb²`, `c=ah−b>0`. ✓.
* With `a=2t`, `n=(p+k)/2−1<p` and `n≡3 (4)`. ✓.

**§1 nonvacuity example.** `G=A=1, B=(q₀+1)/4, t=B+1, m=1` gives q₀. ✓. It needs `q₀≡3 (4)`, which explains that hypothesis.

## 2. Independent replays (exact coverage)

1. **Cross-ratio identity** `u=1/(1+4R)`, checked for all 6 slot orders of every solution at every n in `3..59`. Also
   checked: one square class of the three R values, equal to `sf(nxyz)`. 0 failures.
2. **Type I sign.** All 848 Type I solutions at primes `p≡1 (4)`, `5≤p<700`, have `(K/p)=−1`. Every Type II solution at
   these primes has `p|K`.
3. **Type I normal form (2).** All 2209 Type I solutions at primes `3≤p<500` decompose as (2) with K squarefree.
4. **Type II normal form (1)** recovered for every Type II solution at `q≤31`, with integral t, `A≤B` and
   `q=4GAB−m`.
5. **Exact test (4) against brute-force projective matching** (R-value or complement equality over all solutions at p):
   1274 (donor, prime p) pairs, with every Type II answer at `q∈{3,…,31}` and every prime `q<p<260`. There were 97
   moves and **0 mismatches**.
6. **Relay (§6) construction**, for primes `p≡1 (840)`, `p<3·10⁶`, whose least nonresidue `q₀≡3 (4)`, using the §1
   donor and a prime `k<p`. There are 675 such primes. A prime k exists for only **16** of them, the first being
   467881 with `q₀=11`. In each of those 16 cases the target, the intermediate (`n<p`, `n≡3 (4)`) and both moves were
   verified exactly. At 2521, 3361, 4201 and 5881 no such prime k exists.

Not checked numerically: the asymptotic counts (6), (7), (9) and the §4 moment bound (all checked by hand only), the BV
main-term constant, and the BT uniformity constants. No sweep of the direct-exclusion density.

## 3. Required fixes (by location)

1. **§0 Label.** "PROVED rel. §1–§6 (…)" conflates the note's own sections with the external inputs. Write:
   "PROVED rel. Bombieri–Vinogradov, Brun–Titchmarsh, PNT in fixed APs, Mertens, quadratic reciprocity (§§1–6)".
2. **§0 Result, second sentence.** "one additional elementary input instead reaches exactly the eligible square classes
   on the same examples" is opaque. State it plainly: for donors at `q≤H`, **one intermediate solution** (at some
   `n<p`, `n≡3 (4)`) reaches p iff `(qG/p)=−1`, and this holds for all but a density-zero subset of the same primes.
   Also add "asymptotic; ineffective" (see fix 5).
3. **§1 / §4, notation (★).** It is used without a definition or pointer. Add "(★) as in FRONTIER §2.1:
   `q=4uBC−u−B`; §4 uses `(u,B,C)=(u,v,d)`".
4. **Letter clash.** The cutoff B collides with the letter B of (1). The disclaimer at the end of §1 is not enough, since
   §5 mixes the two ("primes through B", "A,B in (1)"). Rename the cutoff (e.g. `Y₀`) throughout.
5. **§6 / §1(c), scope of the relay.** The relay is almost-everywhere with no rate. The miss density decays only like
   `∏_{k≤p, k≡−p (4Ka)}(1−2/k)≈(log p)^{−2/φ(4Ka)}`. In the replay (§2.6) a prime relay k exists for only 16 of 675
   eligible primes below `3·10⁶`, and for none of the 840-class examples 2521, 3361, 4201, 5881. Add one sentence saying
   the relay has no finite-range content at small p. Optionally note that composite k with `(k,4Ka)=1` and `k<p` also
   works, by the same congruence, which would help numerically.
6. **§6, CRT step.** Say explicitly that the finite list of k is taken with `k>H` (coprime to the profile modulus and to
   4Ka). Only then are "survives restriction to any fixed profile" and "∏(1−2/(k−1))" literally correct. Also record that
   `gcd(k,Ka)=1` follows from `k<p`.
7. **§2.** "`A,B,t<q` by oddness": t<q follows from `t≤A+B≤q/2+1`, not from oddness. Minor.
8. **§3 Lemma.** The sentence "We actually need only `p≡1 (4)`" is unclear here. Delete it or say what it refers to.
9. **Screens F2–F4.** Point to the FRONTIER §4 checklist lines that the bare numbers (131, 241, 105, 4545, 409, 2521,
   3361) answer.

## 4. Challenges (debated; none blocking)

* **Novelty.** The invariant is `sf(nxyz)`. The core obstruction, Type I with coefficient K at `p≡1 (4)` forcing
  `(K/p)=−1`, is classical (Mordell / Yamamoto-type). What is new is:
  (i) the observation that arbitrary real Möbius transport, all slot orders and permutations, and unbounded chains all
  reduce to this invariant;
  (ii) the exact two-move relay (5);
  (iii) the uniform tail count (6) for direct moves from large-D Type II donors.
  The note does make "no priority claim", which is appropriate.
* **Why only Type II donors?** Type I donors at `q<p` carry arbitrary squarefree K with `q∤K`. Such a K could have
  `(K/p)=−1` without any constraint linking it to q. The theorem does not cover those lists. §1 says so explicitly, which
  is correct scoping, but it is the obvious hole in the "barrier": the obstruction lives in the choice of a Type II donor
  menu.
* **Strength of the barrier.** For q above H the theorem blocks only **direct** moves, and only from the listed donors
  with `D≥log^J`. Two-move reach from those donors is not excluded, and by §2 it holds whenever `(qG/p)=−1` admits any
  Type I at p. The note states this ("does not preclude … multiple moves"). The headline in §0 ("can simultaneously fail
  to project to p") is accurate only for the direct reading, and §0's second sentence should make the contrast explicit
  (fix 2).
* **Density.** "Positive lower proportion" carries the factor `≈2^{−π(B)}`·(profile) and has no explicit constant. That
  is fine for a method obstruction.

## 5. Triage advice for the orchestrator

BARRIER-SCOPED, one FRONTIER §6 line. Its root cause is the same as the existing Type I quadratic-sign obstruction
(square class `sf(nxyz)` invariant, `(K/p)=−1` forced at `p≡1 (4)`), so **merge** it with that line. Suggested wording:

> "projective (Möbius) transport of whole paths preserves `sf(nxyz)`; Type II donors reach p only via Type I with
> `K=qG` (two moves suffice); direct moves blocked on a positive density (REACH, PROVED rel. BV/BT)".

No STATUS change.
