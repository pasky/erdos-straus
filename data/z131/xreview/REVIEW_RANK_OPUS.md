# Cross-lab hostile review of z131 RANK (Opus) — `notes/z131/RANK.md` at `3545f7d20`

**Verdict: ACCEPT-WITH-FIXES.** All fixes are presentational. I found no mathematical gap in §§1–3. **Triage NULL agreed. STATUS delta: none agreed.** No proof or disproof of ES is claimed, and none follows.

Reviewer: Claude Opus (cross-lab to the Astra author), side agent `z131-rrank`. The reviewed range `a0563abc2..3545f7d20` adds only `notes/z131/RANK.md` (110 lines). The lane has no scripts or data, so there are no lane artefacts to replay. The replays below are mine.

## 1. Coverage: what I checked and what I did not

**Checked by hand, line by line:**
* §1: the statement against §§2–3.
* §2: the k₀ construction and the CHARGE §3 lock hypotheses.
* The Bourgain–Garaev input, together with the Fourier completion, the pair sieve and the λ-deletion.
* The rank argument, including reciprocity, h≠t, the dyadic count and the multiplicity bound.
* §3: G, f, the identity (2), the V-sieve, the b-deletion and the whole Guard.

**Source check.** I compared BG Theorem 8 against the PDF page image (p. 7 of `sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf`):

    |ΣΣ α₁α₂ e_p(a x₁* x₂*)| < C(k₁,k₂)(log p)^{2(k₁/k₂+k₂/k₁)} (N₁^{k₁−1}/√p+√p/N₁^{k₁})^{1/(2k₁k₂)} (same for N₂) N₁N₂.

The theorem holds uniformly in k₁, k₂ and in `(a,p)=1`, with arbitrary weights `|αᵢ|≤1` on `[1,Nᵢ]`.

**Exponent arithmetic, replayed exactly:**

| quantity | value | result |
|---|---|---|
| BG saving | `N=p^{1/19}`, k=10: `N⁹/√p=√p/N¹⁰=p^{−1/38}`, giving `p^{−1/3800}=p^{−.000263}` | the claimed `.00025` holds after logs |
| pair-sieve error vs main term | error `p^{4η−1/3800}`, exponent `−.000243`; main term `p^{−δ}`, exponent `−.00004` | the error is smaller by a power |
| `2^m` | `L^{69.3}` | |
| f-selection | main `L^{130.7}` vs error `L^{102}` | main term dominates |
| rank loss | `L^{−68.3}` vs main `L^{−28}` | loss is negligible |
| `8α` | `16/19<1` | |
| b-sieve | `W=p^{δ/2−c}` vs remainder `p^{η}=p^{δ/8}` | |

**Toy replay.** Scratch directory from `mktemp -d`, under `ulimit -v 2 GB`, using `uv` with sympy. The sample was 400 primes in (10⁵, 3·10⁶) in the six Mordell classes, with up to 60 random squarefree H ≤ 400 each. For every G|H with a root of `1+4GD²b²≡0 mod t` (t ≤ 4000), I took b in two root classes with `b<H`. In total there were 21,931 levels k with `0<k<p`.
* `t≡3 mod 4`, `t≡−p⁻¹ mod 4H`, `(t,H)=1`, `k≡3 mod 4`: always.
* `t x=H(λ+Db²)`: 21,931/21,931.
* When `(V,H)=(b,V)=1`, the displayed Type I lift has credit exactly H and debt exactly b: 9,168/9,168.
* Rank identity `(r/t)=(p/r)` for odd r|H: 22,630/22,630.
* **Guard.** I brute-forced all lifts (both types, all G|x, all d, h ≤ b) and kept those with credit C|H. This gave 716 competitors (587 Type II and 129 Type I). For every Type I competitor:
  * `t′≡t mod 4C` held;
  * `t′≤Gt` held;
  * `1+4C²b²≥k` held.
* **The size hypotheses are load-bearing.** No competitor occurred where both `t<4C` and `Gt<4C` held, so there were 0 violations. However, competitors do exist whenever those hypotheses fail, which they do at toy sizes.
* **f test.** None of the Type II competitors sat at a level with an f|k meeting the §3 sign conditions. This test is weak, since I did not plant f. The Legendre argument itself is checked by hand in §2 below.

**Not checked:**
* the asymptotic inputs themselves: the GRH prime-character estimate, the Ankeny/Bach least-nonresidue bound, the constants in the fundamental lemma, and the proof of BG Theorem 8;
* CHARGE §3, which I did not re-prove. Several earlier Opus reviews cover it. I re-read the statement and verified that its hypothesis (2) holds here;
* any effective onset, which the note does not claim;
* the toys exercise only the elementary algebra (identities, the Guard congruence chain, reciprocity). They say nothing about the sieve or BG counts.

## 2. Substance, by section

**§2, k₀ and the lock: correct.**
* Mordell classes give p≡1 mod 8, and `(2/p)=(3/p)=(5/p)=(7/p)=1`, so `Q≥11` indeed holds.
* `t₀≡3 mod 4` gives `k₀≡3 mod 4`, and `t₀x₀=p(t₀+1)/4+H²`.
* `(x₀,H)=1` holds because a common prime would divide `(t₀+1)/4`:
  * `Q∤t₀+1` since `t₀≡1 mod Q`;
  * B avoids `t₀+1`;
  * `aᵢ>t₀+1`.
* CHARGE §3 applies with `g=1, U=W=H, D=1`, and both sides of its (2) are `≤p^{16/19+o(1)}`. So H is the unrestricted minimum, attained uniquely by `G=1,u=H` (Type II).
* The GRH count for t₀ is fine (main `L¹²/Q` vs error `L⁸`). Siegel–Walfisz would already suffice for the count A.

**§2, BG input and the λ-sieve: correct.**
* `λ≡(4P)⁻¹a₁*a₂*`, so `e_p(jλ)` is exactly the BG bilinear phase with `a=j(4P)⁻¹`, which is a unit.
* The restrictions mod t₀ and mod a are separable weights on [1,⌊N⌋].
* The progression `{λ≡c mod a}` inside (1) does not wrap modulo p. The L¹ norm of its Fourier transform is O(log p), by the substitution j→ja.
* The main term `p^{−δ}/a`, the per-prime class count (1 or 2 according to r|2P, since `aᵢ>p^η` are units) and the `a³`-combination error sum all hold.
* The λ-deletion holds: `aᵢ|λ` gives `pt≡−1 mod aᵢ²` with `t≤8T₀<aᵢ²`, and the multiplicity is O(1).

**§2, rank: correct.**
* For odd r|P, with t≡3 mod 4 and t≡−p⁻¹ mod r: `(r/t)=(−t/r)=(p/r)=χ(r)`.
* h≠t holds:
  * if t is squarefree, h=t would give `(Q/t)=+1`, contradicting χ(Q)=−1;
  * otherwise `h≤rad t<t`.

  The note leaves this implicit; see fix 2.
* s=t/h has profile χ(r) by multiplicativity of the Jacobi symbol in its denominator. This needs no coprimality of h and t/h.
* The counts are `2φ(B)/2^m` classes per s mod 4, then `T₀/(Ps)+1` choices of t per s, so the total loss is `T₀L/(P2^m)`. That is negligible, as claimed.

**§3, construction: correct.**
* Full rank lets G|P meet `∏_{r|G}(r/q)=(−1/q)` at every q|t. Hensel's lemma applies since t is odd and coprime to 2H.
* The identity `4tx=4Hλ+4GD²b²` gives (2), and `(t,H)=1` gives V∈ℤ.
* `d=(Db,DV)=D(b,V)`, so credit `GD=H` and debt b, once `(b,V)=1`. The λ-deletion secures this, because `q|b, q|V` implies `q|λ`.
* The f-selection has m+O(1) independent quadratic conditions with conductors dividing 4pH, so the main term `L^{200}2^{−m}` beats `L^{102}`.
* f|k excludes Type II for every G′ supported on H: `−pG′` has symbol −1 at f.
* f∤V because f|k and f|x would give f|p.
* V-sieve:
  * root counts are ≤2 (≤1 at 2, 0 at r|D);
  * r|M is handled by the class condition;
  * dimension ≤2 at level `p^η` and cutoff `p^c`.

  The claim that `(V,H)=1` follows: primes of P are sifted, and `λ+Db²≡λ≢0 mod aᵢ`.
* k has size `≈4H³/G·const=p^{6/19+o(1)}<p`.

**§3, Guard: correct.**
* C|x together with C supported on H or C≤p^c gives C|H, because V is rough and coprime to H.
* f leaves only Type I.
* `k≡−p mod 4C` gives `t′≡−p⁻¹≡t mod 4C`.
* `1+4G′d′²h²≤1+4C²b²` gives `C²≳H²/(Gt)`. With `t≤8Hp^{−δ}` and `G≤P`, this means `C≫Np^{δ/2}≫PN`. So both aᵢ divide C, and `t<4C`.
* `t′≤Gt` holds because `(1+X)/(1+X/G)≤G` with `kt=1+4H²b²/G`; and `Gt≤8P²a₁a₂p^{−δ}<4C`. Hence `t′=t` and `G′(d′h)²=G(Db)²`.
* Squarefree G, G′ (both divide the squarefree H) then force an identical lift.

**Stress points:**
* Can any hypothesis be bypassed? I tried two routes:
  1. a competitor credit using a prime of V. The note explicitly excludes this; it is the stated scope limit.
  2. a non-squarefree G′. This is impossible, since G′|H.

  Neither route breaks the stated claim.
* The real weakness is **significance**, not correctness:
  * the guard ceiling p^c is a tiny power;
  * every prime of V, of size above p^c, is a potential cheaper credit;
  * x≈p/4 has many such divisors, so the unrestricted minimum at k could be far below b;
  * the drop exponent δ/2=2·10⁻⁵ is numerically vacuous.

  The note says the first two points itself (Scope, last paragraph). NULL is the right triage.

**Prior art inside the repo.**
* SIGN §1 gives an unrestricted-to-unrestricted H→b transfer with a constant-factor drop.
* CHARGE §4 gives one with an `exp(c log p/log log p)` drop.
* CHARGE §2 gives a power drop without determining the recipient minimum.

RANK's genuinely new combination is a **power** drop plus an exact credit plus a guard over the restricted class, with free residue prescription on b. The comparison paragraph in §1 mentions only CHARGE.

**Labels and screens.**
* The PROVED-relative label lists the inputs actually used. BG Thm 8 is published (Izv. Math. 78 (2014)); the citation is to arXiv. The note's GRH dependence (Q, t₀, f) is properly declared.
* The F1–F4 screens are accurate:
  * at an odd square p, Q does not exist, and `(−p/t₀)=1` with t₀≡3 mod 4 is impossible;
  * primality of p is used in BG and in the lock.

## 3. Required fixes (all minor and presentational)

1. **§1 Theorem, first bullet.** Name the level `k₀=(p+4H²)/t₀` with t₀ as in §2. State that the minimizer there is unique (CHARGE §3 with D=1). In the second bullet, say that G|P is squarefree and that f depends on M.
2. **§2 Rank, "h≠t".** Add the one-line reason. If t is squarefree, h=t contradicts `(Q/t)=−1`; otherwise h≤rad t<t. This mirrors SWAP §4.
3. **§2, t₀.** Say why `t₀≡1 mod Q` is imposed: it ensures Q∤t₀+1, which is needed for `(x₀,H)=1`. Either justify `t₀≡3 mod 8` or weaken it to `3 mod 4`, since only the latter is used.
4. **§3, "For each prime dividing H but not D, the second term … need not vanish".** This is garbled. Replace it with: "At primes of G the sum λ+Db² may vanish and is sifted; at primes of D it is ≡λ, a unit."
5. **§3, f "exceeding L³".** This condition is vacuous given f≍L^{200}. Drop it, or state its use.
6. **§0 Result, "planting the next bank, not its sign".** "Bank" is undefined. Say instead: "b may be prescribed modulo any M≤p^c (e.g. M|b), but not the sign χ(4bs−1)".
7. **§1, comparison paragraph.** Also cite SIGN §1 and CHARGE §4 as the unrestricted-lock drops, of constant size and `exp(c log p/log log p)` respectively. Then the trade-off (power drop vs restricted guard) is explicit.
8. *(Optional)* In the Label, note that Siegel–Walfisz suffices for the pair count A, and give the published BG reference.

**Triage: NULL.** At export this gets a WAVES line only. There is no FRONTIER §6 line, as it is not a barrier, and no STATUS change. Once the fixes are applied, the note's Review line may cite this file.
