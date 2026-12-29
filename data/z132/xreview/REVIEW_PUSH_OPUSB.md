# Hostile cross-lab review B of z132 PUSH (Opus, Claude lab) at `f4b35986b`

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL and STATUS delta none are correct. I found no error that changes a
claimed result. There is one proof-text gap in §1, which is fixable in one line. The main problem is **scope**: the branch
that §4 calls "a positive relative proportion in each hard class" is, in its p≡4 (5) half, entirely ES-paid by an
elementary NF1 Type I identity, and its unpaid residual in the p≡1 (5) half has relative density zero. No CLAIMED proof, no
major flaw, no service issue.

Read: `git show f4b35986b:notes/z132/PUSH.md`. The diff `471e59584..f4b35986b` touches only that note; there are no
scripts or data. For interfaces I also read THREE, MESH (all of it), CHARGE §§1–4, z127 WILD §§1–2.1 and TRYHARD NF1.

## 1. §1, the dual Type II lock (checked line by line)

* The direct lift `F=G,u=dy` gives `a=(dy,d)=d`, credit `Gd=x` and debt y. The congruence `p(1+dy²)≡0` is correct
  because `4Gd=4x≡p (k)`. ✓
* W₂ lift: `F=G/s²`, `u=dsy` gives `a=(dsy,ds²)=ds²`, debt `y/s` and credit x. ✓ W₁ lift: `F=g`, `u=ty`, Type I
  `1+dy²`, `a=t(y,4Gt)`. Since y is odd, `W₁=y/(y,Gt)=y/(y,G·S(d/4))`. ✓
* Competitor congruences: from `py²≡−4G` and `xy²≡−G`, both of the derived pairs of congruences
  (`k|y²v−4Gaz²`, `k|v+az²`; then `k|Fv²y⁴+4G²z²`, `k|Fv²y²−Gz²`) are correct. ✓ The Type I equality case
  gives `F=ge²`, `ea|(ty,4Gt²)` and `z≥W₁`. ✓ The large-a case gives `Fv²≤x²/a²≤16C²G²W⁴`; the excluded and equality
  cases there are correct, and `(y/(y,z))²|G` gives `z≥W₂`. ✓
* **Gap (fix F1).** The proof states a single case split, "either `v≥k/(2y²)` or …", for both types, and then bounds
  `Fa²≤4C²y⁴` in the large-v case. For **Type II** this bound does not give `Fa²z²y²<k` from (2). It gives only
  `4C²y⁶W²`, and that is `≤16C²G²W⁴y⁴` only when `y≤2GW`. The latter can fail when `W=W₁<y` and `(y,Gt)>2G`, e.g.
  `G=1`, `y=15`, `5|t`, `W₁=3`. The repair: in II, `v+az²≥k` gives `v≥k/2`, so `Fa≤2C` and
  `Fa²z²y²≤4C²W²y²<k` by (2). The lemma is true; only the written bound is wrong. My toys never hit this window (0
  cases), which is consistent with that.
* Parametrization (3): `k=(py²+4G)/m`, `kh=1+dy²`, `x=Gd`, `k≡3 (4)`, and `k<p` if `m>y²`. All re-derived ✓. The
  exponent test `5α+2β−2γ<1` follows from `16C²G²W⁴y⁴≲4m⁴y⁴/h²` against `k≥py²/m`. ✓
* The claim that an even y never minimizes ✓ (`F=d`, `u=y/2`).

**Replay (CERTIFIED toy, brute force over all `F|x`, `a|x/F`, both types and all `z<W`; sympy; scratch `mktemp -d`; each run
<90 s and <1 GB):**
* 334 instances of (3) with p a prime ≡1 (8) in `[10⁹,10¹³]` and h∈{1,2,3,5,7,11}, among them 22 with `W₁<W₂` or
  `W₂<y`. All 334 satisfying (2) have their minimum exactly W, and the exhibited lifts have debt W and full credit x.
* Controls outside (2) at `p<10⁵` and larger m: 14 of 341 have a strictly smaller debt, so (2) is not vacuous.

## 2. §2: m range, the first two drops and the supply

**Locks and range (checked by hand).**
* `m≡11 (20)` and `H≡3 (10)` give `20|m+H²`. Then p≡1 (4) suffices for `5p+1≡2 (4)`, so `d≡2 (4)` and `W₁=∞`.
* `(H,m)=1` and `H` prime to 10 give `(G,H)=1`, hence `W=H` with full credit `x₁=Gd`. ✓ Also `(G,m)=1` holds
  automatically.
* `H≤(64X+1)/4<17X`, so `H²<289X²<1024X²≤m`. ✓ `G≥51X²` and `H<17X` give `G/H>3X`. ✓
* At k₁, (2) is about `m⁴H⁴/400` against `pH²/m`, which needs `5α+2β<1`: `.72<1`, a wide margin. ✓
* At k₀, CHARGE §3 (2) with `R=G²` and `W=G` (D=1 since `(G,(t+1)/4)=1` and `tx₀=p(t+1)/4+G²`) needs
  `64(x/k)²G⁸≲L³²m⁸<p^{1−o(1)}`. **This, not (2), is the binding constraint**: `8α<1`, so `.124` sits against the
  limit `.125`. The note does state the cost `p^{8·.124}`, but it should say this is what fixes the upper end (fix F6).
* The range `[1024p^{.1},p^{.124}]` is nonempty only for `p>2^{417}`. That is harmless ("sufficiently large").
* First two drops: `(1,G)` at k₀, `(Gd,H)` at k₁ and `(H,b)` at MESH's `(p+4H²b²)/(Pq)`. These levels use only §1,
  CHARGE §3 and MESH's supply. ✓

**Replay of the chain (toy):**
* 1,244 k₁ levels built from (4)-shaped data (`m|5p+1`, `m≡11 (20)`, `(H,m)=1`, p≡1 (8)) have brute-force
  minimum exactly H, attained at credit `x₁`.
* 394 k₀ levels have minimum exactly G at credit 1.
* 27 complete `G→H→b` chains (`H∈{13,23}`, `G` from 19 to 100, `b` from 2 to 5, `p` up to `10¹⁷`) have all three unrestricted
  minima confirmed by brute force, with each credit divisible by the preceding debt. Several of them lie outside
  CHARGE (2) at k₀ or k₂ and still lock.

**Supply (checked at careful-sketch level, not re-proved).**
* The quartic `(m+H²)²≡−100p (t)` is handled correctly. `(−p/t)=1` gives z, and
  `((m²+100p)/t)=−1` makes exactly one of `−m±10z` a nonzero square. So there are exactly two roots H, one of which
  has `4H−1` a unit.
* Independence: `m²+100p≡5 (8)`, it is ≡1 (5) and prime to p, and its squarefree part is ≡5 (8), so it cannot be
  1 or 3. Hence χ₂ is ramified at some ℓ∉{2,3,5,p}, while χ₁ and χ₁χ₂ are ramified at p. All twists by characters mod
  120 are therefore nonprincipal, with conductor `p^{O(1)}`. The GRH error `L²/√Y` at `Y≥L⁸` is fine. The density is
  `1/128·(1+o(1))`. ✓
* `t≡1 (15)` and `t≡3 (8)` force all prime factors of `(t+1)/4` to be at least 7. ✓
* Exclusions per prime: at most 2 of the `r−1` unit classes, and 1 of 2 at `r=3`. Note that `3|5p+1` always, so `3|m`
  is possible. The survival product is `≫w^{−2}`. ✓
* Bonferroni at an odd order ≈100w: the terms, moduli and class counts are `exp(O(w²))=p^{o(1)}`, and the omitted
  sum `(O(log w))^j/j!` is negligible. ✓
* The second moment gives `≫w^{−4}`. ✓ Large `r|m`, `r|H` cannot divide P because `4H−Pq=1`. The GRH range plus the
  trivial range lose `O(1/L)`. ✓
* §3's device, applying MESH's discrepancy Markov bound to **all** conditioned q and only then intersecting with the
  `≫w^{−4}` survivors, is correct. It avoids any conditional equidistribution. The w-power loss is
  `O(log w)=o(d_*)` in the exponent, so MESH (1), (4) and §5 transfer. ✓ I did not re-audit MANY, REACH, SIDESTEP or
  INTERSECT. §3 is a substitution into THREE, and I checked only that nothing downstream uses the old t at H. It does not:
  in MESH, t enters only the k₀ lock.

## 3. §4 branch size and scope (main fix)

* The BV, fixed-AP PNT and Mertens count is correct: one reduced class mod `840m`, and `(1/8)log(12/11)`. ✓
* **The p≡4 (5) half is already ES-paid, entirely and elementarily (fix F2).** If `m|5p+1`, `m≡11 (20)` and `p≡9 (20)`,
  then NF1 Type I with `(a,c)=(1,5)` and `Q=m`, prime or composite, gives the solution
  `4/p=1/(5d)+1/(bd)+1/(5bdp)` with `d=(m+p)/20` and `b=(5p+1)/m`.
  Replay: 373/373 (random m) and 381/381 (all composite m) exact Fraction checks, p up to `10¹²`. So in the classes 169,
  289 and 529 mod 840 every prime of the branch has an ES solution, and the chain adds nothing there.
* **The p≡1 (5) half.** WILD's first bullet pays unless every prime factor of `(5p+1)/6` is ≡1 (5). That residual
  set has relative density zero among primes by a standard upper-bound sieve of dimension 3/4 on `5p+1` (BV level),
  `≪x/(log x)^{7/4}`. This is my Assessment; please either prove it in a line or label it.
* §0's "positive relative proportion in each hard class, not necessarily … without the easier exits" understates this:
  outside the easy exits the branch is a density-zero set. Required: say so in §0 Result and in §4.
* The pointer should be **WILD §2.1 (5)** for the Type I payment, not §2 (fix F3).

## 4. Form, labels, falsifiers

* **F4 Label.** "PROVED relative to MESH's §0 inputs" for the two-drop claim hides Dirichlet GRH. Write CONDITIONAL on
  Dirichlet GRH (plus the named classical inputs), as THREE does. §1 is PROVED, elementary, once F1 is applied. §4 is
  PROVED (BV is unconditional). ✓
* **F5 Notation.** `d=(5p+1)/m` collides with THREE's bank size `d=⌊.002w/log w⌋` in §3 ("keep exactly THREE's
  parameters"). There are further collisions: m (PUSH) with MESH's `m=Pq`; `C=x/k` with CHARGE's ceiling C; F with MESH's
  `F=b²+4pg₀`; h=5 with MESH's `h=S/N`; W with MESH's `W(b)`. Rename at least d and m in §§2–3.
* **F6 Result emphasis.** The new decrease starts from a **larger** debt `G=p^{.1….124}` and ends at THREE's start H.
  The terminal debt `z=p^{.05+o(1)}` is unchanged. "Four strict decreases" is a longer chain, not a smaller final debt.
  Say so in §0, and name the `8α<1` constraint at k₀.
* Screens F1–F4 are correct: at an odd square `(−n/t)=−1` for every `t≡3 (4)`, so no k₀; the coefficient is 4; p is prime;
  there is no restricted prediction. The note makes no numeric falsifiable prediction, since everything is asymptotic
  and the onset is beyond `2^{417}`.

## 5. Coverage and what was not checked

Checked:
* §1 line by line, with the gap found.
* §2's locks, m range, exponents, quartic and character independence, exclusion counts, Bonferroni sizes and second
  moment, all by hand.
* §3's interface with MESH, at the level of which hypotheses transfer.
* §4's count and the earlier exits, including the new payment observation.
* Replays: about 2,000 brute-force unrestricted minima at toy scale, and 754 ES identities.

Not checked:
* GRH estimates and MESH/THREE internals.
* MANY, REACH, SIDESTEP, INTERSECT and the Hughes adaptations.
* Any realization of the asymptotic ranges. The toys are far below `2^{417}`, and not all toy p lie in the 840 classes;
  §1 needs only p≡1 (8).
* A proof of the density-zero sieve claim.
* Priority.

The replay scripts were in scratch only (`/tmp/push_opusb.*`). Their core is a brute-force `min z<W` over `(T,F|x,a|x/F)` with
`k|T+4Fa²z²`, plus exact `Fraction` checks.
