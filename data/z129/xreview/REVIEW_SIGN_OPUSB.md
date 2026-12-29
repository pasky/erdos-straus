# REVIEW — z129 SIGN (`notes/z129/SIGN.md` at `d7d5ef947`), hostile cross-lab review, Opus B

Reviewer: Claude Opus (Pi side agent z129-rsignb). Author: GPT Astra.
Object: `git show d7d5ef947:notes/z129/SIGN.md`. `git diff 99168bf2a..d7d5ef947` touches only this note (no scripts, no data).
Dependency read: CHARGE §3 at `8c30c331b` (`git show 8c30c331b:notes/z129/CHARGE.md`), which is not yet integrated and has
`Review: none`. SWAP §1, REVERSE §3, DEFECT §3 and z84 LIT_SCOUT §2 were read for context and conventions.

**Verdict: ACCEPT-WITH-FIXES.** I find no mathematical error in §§1–4 or in the CHARGE §3 lock they rely on. No CLAIMED proof
or disproof of ES, and no claim beyond the stated scope. The fixes below concern dependency and review labels, clarity of the
§0 Result, one omitted structural limitation and notation. **Triage NULL (partial forcing) and STATUS delta none: agreed.**

## 0. Coverage

* **Hand-checked line by line:**
  * SIGN §1: the label congruence `t≡−1 mod 4Gd` and the definitions.
  * The Theorem as a statement against its proof.
  * §2: the existence of t and of the J split primes, the class mod M, the q count and its equidistribution modulo P, the
    CRT Fourier product, the second-moment cosine bound, Markov, the union bound, Erdős–Turán, the window length against
    the discrepancy, the pair count (2), O(1) q per b, and (3).
  * §3 in full: the column parity, the orthogonal-complement reformulation, the nonsquare f, the small-f GRH step and its
    exponents, the large-f sieve count, the avoidance of `64ps²+1`, and the comparison with (2).
  * §4 in full: both levels, the debts, the application of CHARGE (2), 3⇒1, 1⇒2 including the gcds and the
    credit/debt bookkeeping, and 2⇒3.
  * **CHARGE §3 in full** (both cases of the proof, both types).
* **Toy replays.** These are algebra and falsifier checks, not asymptotics; the analytic conditions are vacuous at
  accessible p. All ran once each, in one process, in `mktemp -d` scratch `/tmp/signrev.Y2pfkS` (not committed), with
  `ulimit -v 2e6` and `timeout` ≤600 s:
  1. **CHARGE §3 lock** (`lock.py`). 51 random instances with p≡1 (4) prime in `[10⁶,10⁸]`, t≤43, g squarefree ≤15,
     2≤U≤6, `W>1`, g|x and both inequalities (2) checked numerically. Exact brute force over every `G|x`, `d|x/G`, `h<W`
     and both T found **0 lifts with debt <W**. Every debt-W minimizer was Type II with `Gu²=R` (0 exceptions).
  2. **Levels (1) and the §4 construction** (`toy.py`). 40 Mordell-class primes near 2·10⁶ gave 21 pairs `(k₀,k₁)` with
     6|b. Assertions passed for:
     * integrality and `k≡3 mod 4`;
     * `(H,x₀)=1`, `H|x₁`, `(b,x₁/H)=1`;
     * 26 constructed recipients via (4): `n|p+4Gu²`, `b|x`, `nV=ps+Dc²`, credit `=b(c,V)`, debt `=c/(c,V)`.

     The minimality checks are not informative at this size: (2) fails there by orders of magnitude, and as expected one
     k₀ and six recipients had smaller debts.
  3. **Equivalence 1⇔3** (`equiv.py`). 25 Mordell primes in `[10⁷,10⁸]`, 60|b≤1260, s≤3: 1,575 cases.
     * 3⇒1 was violated 0 times.
     * The sign rank with letters {2,3,5} was full in every case.
     * All 758 cases with χ(n)=−1 have a Type II lift with label n, found by exhaustive search over `G|(n+1)/4` and all u.
  4. **The Jacobi gap is real** (`dbg2.py`). I took 12 composite `n=4b−1` (60|b) whose letters {2,3,5} fail to span, and
     6 primes. Of the 44 pairs with χ(n)=−1, **13 have no Type II lift at any level** (e.g. p=26692129,
     n=128639=7·17·23·47). Jacobi χ(n)=−1 alone does not give a lift, so §3 is load-bearing, and the note supplies it.
  5. **No hidden sign forcing on the root-selected b** (`bits.py`). Set B=12, took m a product of three random split primes
     <400 with m≡3 (4), and all `b=Bz`, `B²z²≡−4p mod m`, for 300 primes p≈10¹⁰–10¹²: 12,016 values of b.
     * The frequency of χ(4bs−1)=−1 was 0.497; each s≤6 lay in 0.49–0.51.
     * All six bits were +1 for 172 values of b, against 188 expected under independence.

     No reciprocity identity links the root condition `m|4p+b²` with these bits.
* **Not checked:**
  * The GRH prime-character estimate and its uniformity, quoted as standard. I checked only that the exponents in which it
    is used are consistent.
  * DEFECT §3 and REVERSE §3 themselves: SIGN §§2–3 are self-contained adaptations, and I checked those adaptations
    directly.
  * CHARGE §§1, 2 and 4, which SIGN does not use.
  * Priority, any Lean formalization, and effectivity or onset. The onset is astronomically large, e.g.
    `L^.035≫1` and `.01L^.6>1.05L^.35 log L`.

## 1. §1 and the Theorem

* **The label congruence holds.** `k≡−p mod 4Gd` (since `4Gd|4x`) and `4Gu²=4Gd²h²≡0 mod 4Gd` give `−pt≡p`. Also
  `(p,Gd)=1`, since `Gd|x<p`. Hence `t≡−1 mod 4Gd`.
* **Levels (1).** k₀ is integral because `(−p/t)=(−1/t)(t/p)=1`, and `k₀≡3 (4)`.
  * At k₁, `4H≡1 mod m` gives `4(p+4H²b²)≡4p+b²≡0`. Then `k₁≡3 (4)` and `0<k₁<p`.
  * `t x₀=p(t+1)/4+H²` and `(H,(t+1)/4)=1` give `(H,x₀)=1`.
  * `m x₁=H(p+Hb²)` with `(m,H)=1` gives `x₁=HI`. A common prime of b and I divides p, so `(b,I)=1`.
  * The exhibited debts are H and b, with credits 1 and H.
* **Minor (F6).** At k₁ the minimizers are not unique. CHARGE §3 gives `G=c²`, `cd=H`, credit `cH` for any `c|H`. The
  Theorem's "(credit, minimum debt)=(H,b)" is correct only for the indicated G=1 lift. The Theorem says "indicated", but
  CHARGE §4's "credit of exhibited minimizer" is clearer.

## 2. §2 sampling

All the deductions go through.

* **Existence.** Under GRH the t in `(L^8/2,L^8]` and the J split primes in `(L^20,2L^20]` exist, with errors `≪L^6` and
  `≪L^12` against the main terms.
* **The class mod M is consistent.**
  * At t one root orientation avoids `4H≡1`.
  * At l=3 the conditions force `H≡2`.
  * At 2, odd H means `m≡3 mod 8`. M contains 8 whenever `2|(t+1)/4`.
* **Equidistribution of q.** Error `√(X/P)L²` per class mod PM against main `X/(Pφ(PM)L)` gives a relative error
  `p^{−.025+o(1)}`, because P and M are `p^{o(1)}`.
* **Fourier coefficients.** The CRT formula `z/m≡Σ_l z_l((m/l)^{-1})_l/l mod 1` with `z_l=±` gives the cosine product.
  Dropping the q factor is legitimate.
* **Primes dividing j.** At most `.02J/(20 log L)=o(J)` of the l divide j.
* **Mean of the cosine product.** For units, `E|cos|≤(1/2−1/(2(l−1)))^{1/2}<1/√2`. With the relative error this gives a
  mean `≤exp(−(ln2/2)(1−o(1))J)≤exp(−.3J)`.
* **Markov and the union bound.** Markov at `exp(−.1J)` with a union over `j≤exp(.02J)` leaves an `exp(−.18J)` fraction.
* **Erdős–Turán.** It gives `≪exp(−.02J)+J exp(−.1J)`, stronger than the `exp(−.01J)` claimed.
* **The window is long enough.** `1/(64B)=exp(−(1.05+o(1))L^.35 log L)` exceeds `exp(−.01J)` for large L. The window lies
  inside `(0,1)` because `2X/(Bm)<1/(16B)`.
* **(2) and (3).** Each b has at most `1/(.05−o(1))` large prime factors q, so O(1) values of q. (3) gives exactly `2^J`
  classes mod PB.
* **The final count.** `X2^J/(PBφ(M)L)=X^{1−o(1)}`, since `2^J/P≈L^{−20J}=p^{−o(1)}`. Divisibility by B costs only
  `p^{o(1)}`.

**Form (F4).** The P primes must also avoid `64ps²+1`, but this constraint is imposed only in §3, after P is "fixed" in §2.
Move it into §2's choice of P.

## 3. §3: simultaneous rank. Is a Jacobi obstruction missing?

**No.** The potential gap is that Jacobi `(−p/n)=1` does not imply a square root mod composite n. Replay 4 shows that the gap
is real. §3 closes it, and does so correctly.

* **Column parity.** Every letter `l≤A` divides B, hence b, so `n≡−1 mod l`.
  * For odd l, `(l/n)=(−n/l)=1`.
  * For l=2, `8|4b`, so `n≡7 mod 8`.

  Hence each column has `Π_{l'|n}(l/l')^{v_{l'}(n)}=1`: it lies in the hyperplane orthogonal to the valuation-parity
  vector. That vector is nonzero because n≡3 (4) is not a square.
* **Complement.** The span is all of the hyperplane iff its orthogonal complement is exactly {0, parity}. A further
  complement vector is a squarefree `h|n` with `h∉{1,sqf(n)}` and `(l/h)=1` for every letter. Then `(l/(n/h))=1` too, by
  multiplicativity in the denominator; no coprimality is needed.
  * h is nonsquare because it is squarefree and not 1.
  * n/h is nonsquare because `h≠sqf(n)`.

  So `f=min(h,n/h)` is odd, nonsquare and at most `√n`, and every letter is a unit mod f (the primes of n exceed A).
* **Small f** (`f≤exp(L^.07)`). `(·/f)` is nonprincipal. Under GRH,
  `Σ_{q≤A}(q/f)log q≪√A log²(fA)≈L^{.175+.14}=o(L^.35)`, against the value `θ(A)~A` when every sign is +1. The margin is
  thin (`L^{.035}`) but correct.
* **Large f.** Take `r=⌊L^.04⌋` test primes, so `E≤exp(.35 L^.04 log L)=exp(o(L^.07))`.
  * Each dyad `F≥exp(L^.07)≫E2^r` contains `≪2^{−r}F` admissible f.
  * Per class (3), each f leaves `≤X/(PBf)+1` choices of b, and `X/(PBf)≥√X/(PB√(8S))≫1`.
  * `(f,B)=1` and `(f,4s)=1` are automatic.
  * `(f,P)=1` holds because a common l would need `l|64ps²+1`, and such l were removed. This removes `O(SL)` primes.
  * The total `≪X2^J S L/(PB2^r)` is smaller than (2) by `SL²φ(M)/2^r=o(1)`, because `2^{L^.04}` beats every power of L.
  * The bound is deterministic over all b in (3). It needs no equidistribution of the selected b, which makes it robust.
* **What the rank buys in §4.** The target `((−p/l'))_{l'|n}` has weighted sum `(−p/n)=−χ(n)`. It therefore lies in the
  hyperplane iff χ(n)=−1, so a letter product g with `(−pg/l')=1` at every `l'|n` exists exactly then. Hensel lifting then
  gives a unit root of `z²≡−4pgs²` mod n, because `(gs,n)=1`.
* **Other obstructions.** None is hidden in (4):
  * `G=ga²|B|b|x` holds automatically;
  * `0<k<p` and `k≡3 (4)` hold automatically;
  * `(a,c)=1` follows from `(a,j)=1` and `(a,n)=1`.

## 4. §4: minimality, and the logic of 1⇔2⇔3

* **Both levels satisfy CHARGE (2).** At k₀: `x/k≈t/4`, `R=W²=H²`. At k₁: `x/k≈m/4`, `R=H²b²`, `W=b`. In both,
  `64(x/k)²R²W⁴≤p^{.7+o(1)}<k=p^{.95+o(1)}`, and `W>1`.
* **3⇒1.** `G|(n+1)/4` and reciprocity give `(G/n)=1`; at 2, if G is even then `n≡7 (8)`. Next, `(u,n)=1`, because a
  common prime would divide p and `n<p`. Hence `(−p/n)=1`, and `(p/n)=(n/p)` because p≡1 (4). This direction holds for
  **every** Type II lift, with no hypothesis on b or s.
* **1⇒2.** Dirichlet's theorem gives `1≤a≤A` with `c≤n/(A+1)`, and `c>0` because `n∤az`.
  * Integrality comes from `4GDs=4bs≡1`.
  * `nV=ps+Dc²`, so `(c,V)|s`.
  * The lift has `d=D(c,V)`, credit `b(c,V)∈[b,bs]`, and debt `c/(c,V)≤(4bs−1)/(A+1)`.
  * The canonical form is `R=g(aDc)²`, with `D_CHARGE=aD(c,aV)=aD(c,V)`, so W equals the debt.
  * The size bounds give (2) at the recipient: `R≤b²c²≤p^{.2+o(1)}`, `x/k≈n/4`, `k≥p^{.95−o(1)}`.
  * The gain is `(A+1)/(4s)≥L^{.25}/4`.
* **2⇒3** is immediate.
* **CHARGE §3, checked independently (the minimality rests on it).** `x≡−R mod k` and `(Gd,k)=1` give (3) for both types.
  The I-dividend `v−4Rdh²` is nonzero, since `W>1` excludes `R|x`.
  * **Case `v≥k/2`.** Use `d≤x/v`. Then `4Gu²≤16x²W²/k²`, which kills I. In II, `Gu²=R` and `G=gc²`, `cu=U`, so
    `cd|(U,x/g)` and `h≥W`.
  * **Case `d≥k/(8RW²)`.** Then `Gv²≤64x²R²W⁴/k²`, which kills I. In II it forces `Gv²=Rh²`, so `G=gc²`, `cv=Uh`, and
    `x/g=c²dv=cdUh`, which is divisible by U. That contradicts W>1, so this case is empty.

  The lemma is **correct as stated** and replay 1 confirms it. (CHARGE reuses the letter b for the square factor; this is
  harmless there but clashes with SIGN's b; see F5.)

## 5. Debate and challenges (substance)

1. **The labels 4bs−1 are exhaustive, which sharpens "precisely".** *Every* Type II recipient whose credit is a multiple of b
   has label `≡−1 mod 4Gd`, hence `≡−1 mod 4b`, so its label is `4bs−1` for some s≥1. Combined with 3⇒1, if
   `χ(4bs−1)=+1` for every s≤S, **no** Type II recipient paying b has a label below `4b(S+1)`. The bit is therefore not an
   artefact of choosing n. Restricted to Type II, it is the whole obstruction in that range. Worth one sentence in the note.
2. **Type I recipients are outside the equivalence.** A Type I recipient paying b has label `t'≡−p̄ mod 4Gd`, and needs
   `(G/p)=−1`, with no fixed bit of p. Its obstruction is a divisor of `1+4Gd²h²` in a prescribed class, which is the tied
   divisor event of FRONTIER §2. So the equivalence says nothing about whether *some* second drop exists when all bits are
   +1. The Scope line restricts the equivalence to Type II, but the §0 **Result** sentence does not (F2).
3. **A third move fails for structural reasons, not only because of a bit.** The construction needs `B=(A!)³` to divide the
   current debt, which supplies the letters for §3 and lets `G=ga²` divide the debt.
   * The first debt b has this property **by design**, since §2 samples `b=Bz`.
   * The new debt `c/(c,V)` is a Dirichlet-approximation numerator, with no B-divisibility and no letters.
   * So even a favorable bit leaves the third move with neither the rank argument nor the coefficient choice of (4).

   "One bit per multiplier" therefore describes the second move only. The "Missing step" paragraph should say so
   explicitly (F3), so that a reader does not extrapolate to "ES ⟸ a sequence of favorable bits".
4. **Why the bit is hard.** Over **all** b≡0 mod B (in classes (3)), the sign of `χ(4bs−1)` is an initial-segment
   character sum over a progression of modulus `4PB=p^{o(1)}` and length `p^{.05}`. That is plausibly within reach of
   GRH-type short-sum technology. The selected b, however, are lifts of roots of `b²≡−4p mod Pq`, a `(φ(M)L)^{-1}`-type
   fraction that is far too thin for a density argument. Controlling χ at the integer lifts of quadratic roots modulo
   varying q is a joint root-equidistribution and multiplicative-character problem, beyond what this note uses.
   * Reversing the choice order (fix b with a favorable bit, then demand a factor `m=Pq≈32–64X` of `4p+b²` in a prescribed
     class) turns the problem into a divisor-in-range event for a quadratic polynomial with local conditions.
   * Neither order is shown here. The note's "Missing step" is honest about this. I add only that replay 5 found no
     algebraic correlation that would make the bit systematically unfavorable.
5. **Value.** The positive content is 1⇒2 with *simultaneous* full rank. It is clean, and it pins the second transfer to a
   single explicit Legendre symbol per multiplier. It is not a step toward ES at p unless items 3 and 4 are addressed. NULL
   is the right triage.

## 6. Required fixes (by location)

* **F1 (§0 Label/Review).** SIGN's minimality rests on CHARGE §3 at `8c30c331b`, which has `Review: none` and is not yet
  integrated.
  * Label: "rel. CHARGE §3 (elementary; unreviewed at `8c30c331b`; §3 proof hand-checked in
    `data/z129/xreview/REVIEW_SIGN_OPUSB.md` §4)".
  * Do not let SIGN be cited as reviewed until CHARGE is committed on the branch SIGN lands on.
  * Replace "Review: pending" with the format's `none | internal hostile | cross-model (file)`.
* **F2 (§0 Result).** Say "a second **Type II** drop at complementary label `4bs−1` exists precisely when…". Add "(Type I
  recipients are not covered)".
* **F3 (§4 Missing step and Scope).** State that a favorable bit gives the **second** move only. The new debt
  `c/(c,V)` is not divisible by B, so neither §3's letters nor (4)'s coefficient choice is available for a third move. "One
  bit per multiplier" does not iterate.
* **F4 (§2).** Impose the avoidance of `64ps²+1` (s≤S) when P is chosen in §2, not retroactively in §3.
* **F5 (§4 notation).** `D=b/G` in (4) clashes with CHARGE's `D=(U,x/g)`, which the same paragraph invokes ("in its
  notation"). Rename one of them, e.g. `D'=b/G`.
* **F6 (§1 Theorem).** Write "(credit of the exhibited minimizer, minimum debt)". At k₁ the minimizers have credit `cH`
  for each `c|H`.
* **Optional.**
  * Add §5 item 1, the exhaustiveness of the labels, as a remark after 3⇒1.
  * In §0, replace "its classical prime-character estimate" with an explicit "the GRH bound `ψ(Y,χ)≪√Y log²(qY)`".

## 7. Triage

NULL (partial forcing). STATUS delta none. At most a WAVES line. FRONTIER §6 gets a one-liner at most, and only if the
orchestrator wants the "Type II second transfer = one bit χ(4bs−1); third move lacks letters" dead end recorded. No
CLAIMED ES result, no major flaw, no service issue.

## Appendix: replay core (scratch, not committed as scripts)

`lock.py` (core): random `p≡1 (4)` prime, `t∈{3,…,43}`, `g` squarefree, `U∈[2,6]`, `R=gU²`, `k=(p+4R)/t` integral and
`≡3 (4)`, `g|x`, `D=(U,x/g)`, `W=U/D>1`, both inequalities (2) checked. Then

```
for G in divisors(x): for d in divisors(x//G): for h in range(1,W): for T in (1,p):
    if (T+4*G*d*d*h*h)%k==0: violation
```

This is exhaustive, because a debt `h` lift has `u=dh` with `d|x/G`. The minimizer check is the same at `h=W`, requiring
`T=p` and `G·u²=R`.

`equiv.py` (core): a Type II lift with label n exists iff, for some `G|(n+1)/4` and some root r of `4Gr²≡−p mod n`, some
`u≡r (n)` with `u≤√(p(n−1)/(4G))` gives `k=(p+4Gu²)/n` with `0<k<p`, `k≡3 (4)` and `G|(p+k)/4`. The search is exhaustive,
because `G|(n+1)/4` is necessary by §1.

**Erratum to my own run.** The first run of `equiv.py` used the slightly smaller cap `√(p(n−2)/(4G))`. This cannot affect
replay 3's counts: lifts that were found are genuine, and a missed lift could not create a 3⇒1 violation. Replay 4 was
rerun with the correct cap and gave identical results (44 cases, 13 with no lift).
