# Hostile cross-lab review B of z131 JOIN at `18a45b6a2`

Reviewer: Claude Opus (side agent z131-rjoinb), independent of the Astra author and of any other JOIN review.
Object: `git show 18a45b6a2:notes/z131/JOIN.md`. The diff `a0563abc2..18a45b6a2` contains no JOIN script or data, and
none was needed. The last commit (`814b1a513..18a45b6a2`) only rewrote the F2 screen, the `q|b` discard, the c-event
multiplicity sentence and the placement of `(t,D)=1`. I checked the rewritten text.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5 at the level checked (below). The fixes concern
framing (what "joining" and "followed by" mean), two unstated justifications and some wording. **No CLAIMED proof**: the
note claims nothing about ES beyond what was already classical (ES for almost all p).

**Triage: NULL** (agree). If the orchestrator keeps a FRONTIER §6 line about obstructions that test labels one at a time
(for example near SCARCITY or PIVOTS), JOIN may be merged into it as a one-clause METHOD-CX: "sterility of every label
individually, on all three faces, does not exclude a payment whose label is a product of label factors". STATUS delta:
none.

## 1. Coverage

| part | depth |
|---|---|
| §0 Result, Label, Scope, F1–F4 | line by line, against §§1–5 |
| §1 identity, the congruences, the class arithmetic | line by line by hand, plus exact rational replay |
| §2 levels, lifts, credits, debts, (4) | line by line by hand, plus replay at toy sizes |
| §3 ET+Markov, the face-2 lemma for s, faces 1 and 3 for s | line by line; face 2 replayed pointwise |
| §4 r,s supply, trial sets, (5), model moments, multiplicities | line by line at exponent and multiplicity level |
| §5 gcd discards, (6), the t choice, the lock inequalities | line by line at exponent level |
| CHARGE §3 lock | interface only (hypotheses (2), `W>1`, `g|x`, `p=kt−4gU²`); the lock proof itself was not re-audited |
| GRH, Elsholtz–Tao Thm 1.1, Mertens/PNT in progressions | used as black boxes, not reproved |
| priority | not checked |

## 2. Independent replays

All replays ran in `mktemp -d` (`/tmp/joinrev.lakix2`), with `uv run --offline --no-project python`, `ulimit -v 2000000`,
`timeout ≤ 88 s`, one process each.

1. **Face 2 of s, pointwise (§3).** For every prime `s≡7 mod 72` below 1500 and the first six primes p with `9p≡−1 mod s`,
   I tested whether `s/(pN)`, `N=(s+1)/4`, splits as `1/x+1/z`, using the coprime-divisor criterion with all divisors of
   `pN`. There were 66 tests. All 6 hits are at `s=7`, the predicted exception `s|4a²w−9=7` (witness `(d₁,d₂)=(1,2p)`, so
   `a=2,b′=w=1`). There are **zero hits for s≥79**, consistent with the pointwise claim at every large s.
2. **Faces 1 and 3 of s at small p (illustration only).** For 50 small pairs with `p` not much larger than `s`, the faces
   pay 5 times (X face) and once (Y face). This is consistent with §3 needing to average over p (p ≫ s^1000 there). It is
   not a test of the asymptotic statement.
3. **The algebra at toy sizes.** I built complete chains at `p=385081` (sizes outside the asymptotic bands, so the levels
   are not direct) and at the direct examples `p=602261599801` (`r,s,t,q,l,c=41,79,1531,31,1193,2601`, `H,b=318,23562`)
   and `p=603124080721` (`t,q,c=19,103,784`, `H=1056`). In each case I asserted exactly:
   * `F+1≡0 mod 36` and `F|9p+1`;
   * `4/p=1/(BD)+1/(9pD)+1/(9pBD)`, checked in exact rationals;
   * the integrality of `k₀,k₁,k₂`, with each `k≡3 mod 4` and, at the direct examples, `k<p`;
   * `t x₀=pC+H²`, `x₁=HI`, `x₂=bV`;
   * all three old identities `4/p=1/x_i+1/(pC_i)+h_i²/(pZ_i)`;
   * the exhibited (credit, debt) pairs `(1,H),(H,b),(b,c)`.

   At both direct examples a brute-force minimum over all `G|x`, `d|x/G`, both T and debts below 5000 gave **exactly H at
   k₀ and exactly c at k₂**. At k₁ it found no lift with debt below 5000, against `b=23562`. This is consistent with the
   claimed minima, although the CHARGE lock hypotheses do not hold at these sizes. At `602261599801` the toy faces of
   `t,s,n` were sterile while `q=31` and `m=1271` paid, as expected at small labels.

## 3. Hand checks of the main deductions

**§1.** Mod r, `4(pv+a)≡−vb²+4a`. Mod s, `4g(pv+a)≡−vc²+4ag`. Hence `F|pv+a`, using `(g,s)=1` and r,s odd. Then
`4aBD=(pv+a)(F+1)/(Fv)=p+(a+B)/v`, and the three reciprocals sum to `(pv+a+B)/(paBvD)=4/p`. With
`(a,v)=(1,9)` this is exactly Elsholtz–Tao Type II `(abd,acdp,bcdp)` with `(a,b,c,d)=(1,B,9,D)`.

For the classes, `41·7=287≡−1 mod 72`. We have `r≡5` and `s≡7 mod 36`. Since hard primes have `p≡1 mod 24`, we get
`−p mod 36∈{35,23,11}`, and neither r nor s is −1 or −p mod 36. `(2/s)=1` because `s≡7 mod 8`. The middle new denominator
is `9pD=p(F+1)/4`. So the payment is **the label F=rs on the second face**. F divides mn but no single label.

**§2.** The integrality of the three levels follows from `4H≡1 mod m` and `4b≡1 mod n`. The b part of `k₂` is even
because `n≡7 mod 8`. Next, `x₂=b(p+(b/2)c²)/n=bV`. With `G=2`, `u=bc/2` we get `d=(b/2)(c,V)=b/2`, so the credit is
`2d=b` and the debt is c. The coprimalities `(c,V)=(b,I)=1` and `(H,x₀)=1` follow from `(H,C)=1` and `ℓ∤p`.

For CHARGE (2), the worst left side is `≤P^(.7+o(1))` at all three levels, against `k≥P^(.95−o(1))`. At k₂ the lock is
used with `g=2`, where `g|x₂` because b is even and `p=k₂n−4·2(bc/2)²`. Since `W>1`, CHARGE §3 also gives "x_i has no
completion". The 3 mod 4 divisors of the labels are exactly `t,q,m,s,n`, because `r≡1 mod 4` and `l≡1 mod 8`. The drops
`H>8X>b>X>c` are strict.

**§3, ET+Markov.** `Σ_{p≤2P} f(p)≪PL²log L`, so `f(p)≤L⁶/9` outside `o(P/L)` primes. Each denominator determines at most
one z per face (PIVOTS §4). This bound counts labels, so it suffices only where each label kills O(1) successes, which is
correct for `t,q,m,n` and not for s.

**§3, face 2 of s.** The coprime-divisor criterion applies because `gcd(s,pN)=1`. A pair without p has sum `≤N+1<s`.
Otherwise `9b′≡a mod s`. Equality forces `9|N`, but `N≡2 mod 18`. Otherwise `b′>s/9`, which forces `aw≤2` and
`s|4a²w−9∈{−5,−1,7}`. All of this is verified.

**§3, faces 1 and 3 of s.** The residues are verified: `X_s≡p/4≡−1/36` and `Y_s≡1/4 mod s`. `3∤X_s` holds because
`p+s≡2 mod 3`. The sign forces `i+j` odd, so `v₃=−2(i+j)≠0`. The Y face fails by positivity. In the small case the
cleared integers are `≤324·s^.4<s`. The large-factor count is `P/(suv)`, with `suv≤P^(2/3)s^(5/3)=o(P)`, a harmonic
v-sum `≪s^(−.1)+L/s`, and a total of `≪PL²P^(−.1α)`. The cases are boundedly many. All of this is verified.

**§4.** The supply works out: `μ=log(.001/α)/φ(72)`, and Chebyshev on each class gives `P(no pair)≤2/μ+o(1)`, which can
be made `<δ`. On the trial side I checked:
* the q class mod `4t rad C`, which is consistent because C is odd and `r>C`;
* the l class mod 8r via `3sl≡5`;
* `K≍X/s`;
* `M≫X/(rs)L^(−O(1))≥P^(.048−o(1))`.

The second moment I checked case by case:
* With q shared, `b′≡±b mod q` leaves at most one other l. Then `K/(l′−1)=O(1)`.
* With l shared, b is the same and `c′≡−c mod l` leaves at most one c′. The new q-events sum to `O(Qr/X)=O(1/L)`.
* With both shared, at most one c′.

The joint moduli `≤P^(.203+o(1))` are fine under GRH. For the face multiplicities: `z=q` gives at most 2 b and then at
most 2 c each. `z=m` determines q. `z=n` determines l and b, then at most about 21 primes q divide `4p+b²`, then at most
2 c. The discards `q|9b²−4` and `l|9c²−8` correctly make successful ql prime to `9p+1`.

**§5.** I verified each discard and its cost.
* `gcd(D,Hb)>P^η` forces one of the two gcds above `P^(η/2)`. Each costs one extra class, and `(D,rs)=1`.
* For (6), one p-class is imposed mod d. The coefficient C is a unit or the event is empty, by `(C,H)=1`.
* For B, the reduction to `9H²−C`, `9Hb²−1`, `9(b/2)c²−1` uses `9p≡−1 mod d`. It needs no inversion of t, m or n: for
  example `d|I ⇒ d|9mI=9p+9Hb²`.

The 10 pairwise gcds give `P^(10η)≤P^(ε/2)`. For the t choice, the count is `≫L¹⁰/log L` by GRH for the character
ramified at p. Then `O(L/log L)` such t divide `D(9p+1)` and `≤L⁶` pay. The failure probability for a fixed t is
`O(P^(−η/3)+1/M+P^(−.25))`, so the union over `O(L¹⁰)` t and `O_α(1)` expected pairs is `o(1)`.

## 4. Challenges and debate

**C1 (substance: importance against the classical family).** The payment is classical. It is Elsholtz–Tao Type II at
`(1,B,9,D)`, equivalently FRESH §1.1's II test on `9p+1` with a divisor `≡−1 mod 36`. Moreover F is **chosen first**: r
and s are picked among prime divisors of `9p+1`, and then m and n are built to contain them. "Joining proper factors of
the two receiving labels" is therefore true by construction. It is not something the descent discovers. Nothing here
moves ES. ES at almost all p is classical (Vaughan), and here it already follows from one prime `≡35 mod 36` dividing
`9p+1`, as the note itself says.

The genuine content is two compatibility facts. First, exact two-step locks can be built with every label sterile on all
three faces while F, the product of one factor from each of two labels, pays on face 2. Second, the new denominators share
at most `P^ε` with the old ones away from p. The Scope already says most of this. But the Result line's "followed by an
ES payment" reads causally and should not. See fix R1.

**C2 (is "individually sterile" the right strength?).** Yes, for z in `{t,q,m,s,n}` and the x_i. It does **not** cover
the other 3 mod 4 divisors of mn: by design F does pay. Nor does it cover the other labels of the new solution, such as
`(B+1)/9` on face 1. The note does not claim either, but the Result should say "each 3 mod 4 divisor of t, m or n" rather
than leave readers to infer what "any one" excludes. See R2.

**C3 (the strongest worry: is s really sterile?).** s is a fixed divisor of `9p+1`, so the multiplicity trick cannot be
used for it. §3's pointwise face-2 lemma and its averaged faces 1 and 3 are, I think, correct. Replay 1 confirms face 2
numerically, with the predicted exception at 7. Replay 2 shows faces 1 and 3 can pay when p is small relative to s. So the
p-averaging, with the bound `PL²P^(−.1α)`, is essential and correctly scoped "apart from relative o(1)".

**C4 (GRH).** Every estimate is for an almost-all statement, and the moduli are at most about `P^(.36)`. A
Bombieri–Vinogradov or large-sieve route plausibly removes GRH. The note does not claim otherwise, so the conservative
label is acceptable. It is worth one sentence, though, so that readers do not take the GRH dependence as intrinsic. See
O1.

**C5 (onset).** "No effective onset" is correct. Concretely, the argument needs `P^(.048)≫L⁶` and
`log(.001/α)≫φ(72)/δ`, and §3 needs `P^(.1α)≫L³`. This is astronomically large. As in TWO, a "numerically vacuous"
remark would be honest. See O2.

## 5. Required fixes

**R1 (§0 Result and Scope).** Replace "two strict whole-debt drops **followed by** an ES payment joining proper factors" by
wording that makes F's role explicit. For example: "…drops, **together with** a classical Type II solution (Elsholtz–Tao
`(1,B,9,D)`) whose second-face label `F=rs` is the product of a proper factor of each receiving label. F is chosen
first and planted in m and n." In the Scope, add that the denominator `9pD=p(F+1)/4` is the face-2 slot of F.

**R2 (§0 Result).** Say "each 3 mod 4 divisor of t, m or n (namely t, q, m, s, n)". State that the products of factors
across labels, F in particular, are **not** sterile.

**R3 (§3, second paragraph).** Fix the garbled "first `p(s+1)/4` is sterile. Otherwise splitting…" to "First, `p(s+1)/4`
is sterile: if not, splitting…". Also say which criterion is used: coprime `d₁,d₂` with `d₁d₂|pN` and `s|d₁+d₂`, valid
since `gcd(s,pN)=1`.

**R4 (§5, "Since (D,rstql)=1").** Justify the q,l part: `D≤P^(.002)<q,l` by size. The r,s part comes from
`F≡−1 mod 36`, and the t part is the standing requirement.

**R5 (§5, "stays ≤P^(.253+o(1))").** This exceeds the `P^(.22)` range quoted in §4 for relative error `P^(−.25)`. Say
that only the upper bound `≪P^(o(1))/d` is needed here, which GRH gives for any modulus `≤P^(1/2−δ)`.

**R6 (§3, first paragraph).** Make the constant explicit: at most `9f(p)` paying (z, face) pairs, so `f(p)≤L⁶/9` suffices.
This is cosmetic.

## 6. Optional

* **O1.** One sentence noting that GRH is probably replaceable by averaged (BV-type) estimates, not claimed.
* **O2.** A "numerically vacuous" onset remark, as in TWO §0.
* **O3.** Notation clashes with the cited notes. s is TWO's multiplier but a prime here. D is CHARGE's `(U,x)` but
  `(F+1)/36` here. C is a ceiling in CHARGE but `(t+1)/4` here. A is used in both §3 and §5. Rename locally or add a
  sentence of warning.
* **O4.** Note that the labels' primes enter the new solution only through F: up to a possible `r²` or `s²` in `9p+1`, the
  new denominators are prime to `tmn`. This follows from the §4 discards and from sizes.

## 7. Not checked

* The CHARGE §3 lock proof itself; it has prior reviews.
* The GRH and Elsholtz–Tao inputs, and the exact form of the GRH error terms for prime-weighted classes.
* Priority.
* Any asymptotic-scale numerics: the toy chains do not satisfy §2's bands or the lock hypotheses.
* The pre-`814b1a513` history.
* Other z131 notes beyond the cited interfaces.
