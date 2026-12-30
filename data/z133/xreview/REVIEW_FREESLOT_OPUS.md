# Hostile cross-lab review: `notes/z133/FREESLOT.md` at `aa71c0fd3`

Reviewer: Claude Opus (Pi side agent z133-rfreeslot), independent of the Astra author.
Object: `git show aa71c0fd3:notes/z133/FREESLOT.md` (the only file in `64dabdfcc..aa71c0fd3`; no scripts or data).
Interfaces read: `notes/z129/CHARGE.md` §§1,3 (lock (2)), `notes/z132/CUT.md` §1 (arrival (2)), `notes/z131/MICRO.md` §5 (ET tied test), FRONTIER F2 line (8/131, 8/241).

## Verdict

**ACCEPT-WITH-FIXES.** §§1–3 are correct as far as I checked. I found no mathematical error and no proof gap
that changes a claim. The fixes are about scope, labels and novelty: in particular the receiver test (3) is a
strict special case of the classical Elsholtz–Tao Type II criterion, and §2 holds only at astronomically large p
and only for almost all p. Triage **BARRIER-SCOPED** is right (one FRONTIER §6 line, merged with the MICRO §5 /
ET tied-test line). STATUS delta: none, agreed. No CLAIMED proof, no major flaw.

## 1. Line-by-line audit

### §1 (receiver), checked by hand
* (1): with `kc=v+αah²` the sum `1/(pGac)+h²/(TGvc)` equals `T(v+αah²)/(pTGavc)=k/(px)`, and `4/p−1/x=k/(px)`. ✓
  c is integral: multiply `k|T+4Ga²h²` by v, use `4x≡p` and `(k,T)=1` (k<p). ✓ `(h,k)=1`. ✓
  The second II denominator is `p(n+1)/4`, since `4Gac=n+1` ⇔ `4Gav=p+k`. ✓
* (2): `k₀` is integral because `4g·mk₀≡M≡0 (m)` and `(m,4g)=1` (g|H, `(H,4H−1)=1`). `k₀≡3 (4)`. `x₀=HV` with
  `mV=p+(H/g)b²`, and `(b,V)=1` (a common prime would divide p). ✓ The CHARGE §3 lock applies with `R=gU²=H²b²/g`,
  `U=Hb/g`, `D=(U,x₀/g)=(H/g)(b,V)=H/g`, `W=b`. The exponent arithmetic .14+.524+.244=.908<.93 is right, and the
  first inequality is far smaller. ✓
* "Third denominator nonintegral since b²∤g": this is true, but the stated reason is incomplete. You also need
  `(b,pVc)=1`. Here `(b,c)=1` follows from `ck₀=V+(H/g)b²` together with `(b,V)=1`. **Fix F5.**
* (3) gives the payment. Since `16g|b`, `b²/(4g)≡0 mod 4b`, so `N≡p (4b)` and `k≡−p (4b)`. Then `k≡3 (4)`, `b|x`,
  `Ga²=b²/(16g)`, `k|N`, `c=(n+1)/(4b)`, credit `Ga=b`, and `gcd(a,x/G)=a`. The debt is 1. ✓
  The identity for 64g/p and `64gavc=pc+a+v` both check. ✓ The slot-change argument holds: `k≠k₀` because k₀ has
  minimum debt b>1, `x<p<`(p-slots), `n≠m`, and `16gvc≥4p/b>H`. ✓
* **Novelty:** (3) implies MICRO §5's Elsholtz–Tao test (`n|N_b`, `n≡−1 mod b`, with the same `N=p+b²/(4g)`). So (3)
  is a *strictly stronger hypothesis* than a classical sufficient condition for ES. The note says "Compare MICRO §5",
  but §0 ("a divisor test on the incoming quadratic pays the entire debt b") can be read as a new ES criterion. The
  only new content is that the resulting credit is exactly b. **Fix F1.**

### §2 (converse count), checked line by line
* Coprimality: `(k,x)=1` (because `4x=p+k`, `k<p`) and `b|Ga|x` give `(j,b)=1`. Then `j|b²+4gp` and k odd give
  `(j,2g)=1`. `(h,k)=1` gives `(j,h)=1`. The note compresses all of this into "since j|b²+4gp". It is correct but
  terse. **Fix F8 (minor).**
* The prime-by-prime split `b=b₁b₂`, `b₁|a`, `b₂|G` is right (`e₁=min(e,v_q(a))`).
* (6a): `p≡−4Ga²h² (k)` gives `M≡b₁²b₂(b₂−16gut²h²) (j)`. ✓ k-test `v≡−b₁th² (k)`. ✓
  The zero case is `b₂=16gut²h²`. It gives `Ga²h²=b²/(16g)`, then `k|N` and `N/k≡−1 (4b)`, which is (5). ✓
* (6b): middle `j|4gv−b₁³b₂²th²` from `p≡−v/(ah²)`. Last: substituting t into the first test is verified symbolically.
  The first and last dividends are positive. A zero middle forces `v≥b²/(4g)`. ✓
* Unweighted count: the choice of free variable and Δ checks out in all five sub-cases. Each Δ omits its free
  variable, and Δ≠0 off the zero cases. Each remaining congruence is linear in the free variable with a unit
  coefficient mod d. The W-variable tests are linear, or unit square-root tests at odd d (≤`2^{ω(d)}` classes,
  prime powers included).
  * Large-prime branch: `O(L)` primes >√X divide Δ. The free scale is `≫√X`, which absorbs rounding. ✓
  * Smooth branch: d is in `[√X,X]`.
  * The displayed `X^{-1/2}∑2^{ω(d)}/d` correctly charges the free variable `1/√X`, not `1/d`, since its scale may be
    smaller than d. W≥X≥d handles the W rounding. ✓
  * Zero-middle I: `O(Pg/X²)` per box. ✓
* (7):
  * The case W≤X^100 uses the divisor bound.
  * Otherwise `Q≤W^{3.1}` (II: trivially; I: `u t²≤W³`, `X^{3.02}≪W^{.1}`).
  * At most 31 large prime occurrences, and at most 4 greedy blocks (3 closed blocks would already exceed `W^{2.7}`,
    4 would exceed `W^{3.6}`). This gives `A^{3/2}≪∑τ(d)^6`.
  * The averaged variable needs only `(d,2b₁h)=1` (II) or the automatic coprimality (I); the extra coprimality with
    the averaged variable can be dropped in the upper bound. The Euler-product coefficient is 2·2⁶=128. Higher powers
    are summable. ✓
* Hölder: `(PL⁷X^{-1/2})^{1/3}(PL^{133})^{2/3}=PL^{91}X^{-1/6}`. ✓ Then `×X^{.01}` with `L^{91}≤X^{.091}` gives
  `X^{-.0657+o(1)}≤X^{-.05}`. ✓
* "Conversely (3) suffices …; for the equivalence within (4) impose N/n≥√X": k=N/n divides M, so j=k. ✓
* **Numerical vacuity, not stated:** `L^{1000}≤P^{.06}` needs `L/ln L≥16,667`, i.e. `log p≳2·10⁵`, before any
  implied constants. The exceptions are only shown to be few. They are not shown to be absent, and the statement is
  silent at any prescribed p (the Scope says so). **Fix F4.**

### §3 (meaning and CRT example)
* The first paragraph follows from §2, but **only within §2's ranges**:
  * b in `(X,2X]` with `L^{1000}≤X≤P^{.06}`, so b from (2) up to `p^{.061}` is not fully covered;
  * `g,h≤X^{.005}`, whereas (2) allows squarefree `g|H` up to `p^{.07}`;
  * overlap ≥√X;
  * almost all p.

  §0's "on this route 16g|b is essential" must carry these qualifiers. **Fix F2.**
* CRT example, by hand:
  * `3m−2n=11`. m and n are units at 2, 3, 5, 7, 11 (residues m≡1, 1, 4, 8 and n≡2, 1, 4, 1 at 3, 5, 7, 11).
  * `(mn,b)=1`. H≡5 (11) and H≡2 (3).
  * `11x=3p+H²` gives `(x,H)=1`. `c=12b/(4b)=3`. m|k since m|N and `(m,n)=1`. ✓
* The example uses Dirichlet's theorem, and its minima use CHARGE §3. The §0 Label ("§§1–3 PROVED elementary") omits
  Dirichlet. **Fix F3.**

### Screens
* F1 is correct; checked independently below. The qualifier "for unit labels" is redundant: `(n,s)=1` is automatic,
  because `n|s²+64ga²` and `(n,2b)=1`. The decisive symbol is `(−g/n)=−1`: (g/n)=1 by reciprocity, since n≡−1 mod 4b
  and n≡−1 mod 64, while (−1/n)=−1. **Fix F6 (wording).**
* F2 is correct, but "in range" is misleading. (3) gives a 3-term representation of 8/p for every b and g (with k not
  even required to be <p), so it can **never** occur at 131 or 241. **Fix F6.**
* F3 and F4 are fine.

## 2. Independent replays

All replays used `uv run --offline --no-project python` with `ulimit -v 2000000`, one process, scratch in
`mktemp -d`, under 40 s each. The scripts were scratch only and were not committed.

1. **Algebra of (1), (6a), (6b), (5) and the §1 payment, exhaustive in a box.** Every prime `p≡1 (4)`, `p<2000`, every
   `k≡3 (4)<p`, every `G|x`, both types, every `u₀<k` with `k|T+4Gu₀²`: **388,700 lifts**. For each lift: every
   divisor `2≤b≤200` of the credit and `g≤4`, giving **6,373,888 (lift,b,g) tests**.
   * Asserted: identity (1) (exact Fractions), `(v,h)=1`, `(h,k)=1`, `(j,2ghb)=1`, the II k-test and j-test, and all
     three I dividends.
   * In the II zero case (**31** instances), asserted (5) **and** that the §1 allocation gives an exact ES solution at
     the same k. **1,215** zero-middle I cases were seen at toy scale; the count treats them as
     exceptional.
   * All assertions held.
   * As an illustration only, **679,987** nonzero-Δ tests with `j²≥b` exist at this toy scale. That is expected:
     §2 is asymptotic, and this is not evidence against it.
2. **§1 receiver.** All solutions of (3) with `b≤400`, `g≤3`, at primes `p<3000`: 59 instances. In each:
   * `0<k<p`, `k≡3 (4)`, credit b, `gcd(a,x/G)=a`;
   * exact 4/p and 64g/p identities;
   * MICRO's `n≡−1 mod b` also holds (the containment in Fix F1).
3. **F2.** An exhaustive search finds no 3-term unit-fraction representation of 8/131 or 8/241. Controls 4/131 and
   8/137 are found. There are no solutions of (3) at 131 or 241 for `b≤3000`, `g≤6`.
4. **F1.** Odd squares `s²`, `3≤s≤401`, `g≤6`, `16g|b≤1600`: **48,800 tests, 0 hits**. The non-square control `s²+4`
   gives 187 hits on the same grid.
5. **§3 CRT example, end to end.** The smallest admissible b values are 5216, 23696, 42176. For b=5216 and b=23696,
   I took the least probable prime `p≥b¹⁷` in the class: about 10⁶³ (modulus 24,134,741,594,040) and about 10⁷⁴
   (20-base Miller–Rabin, not proven prime). Exact checks:
   * the 840/mn/11 classes;
   * `11 | p+4H²`, `11x=3p+H²`, `(x,H)=1`;
   * `M≡0 (m)`, k₀ integral and `≡3 (4)`, `mV=p+Hb²`, `(b,V)=1`, `(Hb,x₀)=H`;
   * **both CHARGE §3 (2) inequalities, exactly, at both levels** (so the minima H and b hold, rel. CHARGE §3);
   * b ≤ p^.061 and H ≤ p^.07;
   * `n|N`, `n≡−1 (4b)`, `0<k<p`, `m|k`, `c=3`;
   * an exact ES identity;
   * old slots {x₀, pH} disjoint from the new slots.

**Not checked:** the asymptotic counts of §2 numerically (they cannot be tested at feasible scales); CHARGE §3's
proof (used as cited, previously reviewed); HUB; priority or literature for §2's counting lemma; the brute-force
minimum debt at the CRT levels (infeasible at about 10⁶³; I relied on the CHARGE inequalities instead); u₀≥k in
replay 1 (only representatives below k).

## 3. Debate and challenges

* *Is §2 more than "generic divisibility is rare"?* Somewhat. The content is that the **only** non-rare way for a
  b-crediting, low-debt label to share a factor ≥√X with M is the polynomial identity `b₂=16gut²h²`, which forces
  the ET divisor exactly. This is a clean method-scoped no-go for "reuse the incoming quadratic" receivers. It is not
  a barrier against existence: (3), and the ET test containing it, still need a supply theorem. §3 says this honestly.
* *Does "16g|b essential" overstate?* Within §2's ranges, no. Without credit-b, MICRO's `4g|b` test already pays.
  §0 should say "essential for crediting b in full" and give the ranges.
* *Fixed p:* the exceptions are only bounded by `O(PX^{-.05})`. At a prescribed hard p, nothing excludes a
  large-overlap non-ET receiver. The Scope line covers this, and §0 Result should echo it.

## 4. Required fixes (by location)

* **F1** (§0 Result; §1 after (3)): state that (3) ⇒ the Elsholtz–Tao/MICRO §5 test (`n≡−1 mod b`, same N). It is a
  strict special case and not a new ES sufficient condition. The only addition is credit exactly b.
* **F2** (§0 Result; §3 ¶1): quantify where §2 applies:
  * L^1000≤X≤P^.06, b∈(X,2X];
  * g,h≤X^.005 and overlap ≥√X;
  * outside O(PX^{-.05}) primes.

  "16g|b essential" holds only there and only for crediting b in full. Note that (2)-arrivals with `g>b^{.005}`, b
  below (log p)^1000, or b in (2P^.06, p^.061] are not covered.
* **F3** (§0 Label): add "§3 example rel. Dirichlet and CHARGE §3".
* **F4** (§0 Scope): "no effective onset; the §2 range is nonempty only for log p ≳ 2·10⁵".
* **F5** (§1, after (2)): justify the nonintegral third denominator via `(b,c)=1`.
* **F6** (screens): F2: drop "in range", since (3) can never occur at 131 or 241. F1: drop "for unit labels" and name
  the symbol (−g/n).
* **F7** (§0 form): make Result one sentence; update Review to this file.
* **F8** (§2 proof, minor): spell out `(j,b)=1` from `(k,x)=1`, and `(j,g)=1` from it.

Triage: **BARRIER-SCOPED** (FRONTIER §6 one line, merged with the MICRO §5/ET tied-test line). STATUS delta: none.
