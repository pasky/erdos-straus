# Independent hostile review of `notes/z127/FRESH.md` (a00e2e83d), Opus, reviewer B

Read from `git show a00e2e83d:notes/z127/FRESH.md`. The diff `446540a69..a00e2e83d` touches only this note: there are no
scripts or data. Cross-references read: UNROLL §§1, 7.1–7.3, 11 and z99 LIT_UPDATE §1 (status of Dedekind ERH), both at
446540a69.

**Verdict: ACCEPT-WITH-FIXES.** **Triage: NULL** (a `WAVES.md` line only). **STATUS delta: none.** No CLAIMED proof of ES.
No major flaw: the deductions I checked line by line hold. The required fixes concern scope and wording. The most important
is F3: the "single common pair" is nearly automatic, and the note should say so.

## 1. Coverage: what I checked and how

| part | method | result |
|---|---|---|
| §1: slots, (1), the table's two exits, the denominators, `e≡7 (8)`, the 2:q ratio and distinctness, (3), and the `q∤3p+2, 2p+3` claim | by hand | all correct. `V/S≡−p·VS`; `(h/q)=−(−2/h)=−1`; on II `P≡(h−2)/h`, on I `P≡(2−h)/2`, which gives (3); `q|2(h−3)` or `q|3h−4` |
| §1 example at `p=583689289` | replay in Python with sympy, under `ulimit -v 1e6` and `timeout 90`, in a mktemp scratch directory | `p`, `3p+2` and `2p+3` are prime, `p≡169 (840)`, the norm is correct. All four residues mod `q²` match for q=587 and for q=131. VS is +1 at 587 and −1 at 131. Both cross tests hold. D = 124295 and D = 3898688. Both triples sum exactly to 4/p. σ is +1 at 587 and −1 at 131, consistent with (3) |
| §1.1: (T), both rows, and the identities `hp+a=qb(4ahD−1)` and `hp+a=qb(4ahD−p)` | by hand | correct |
| §1.1 example at 3361 | replay | `(V,u_j,S,A_m)=(40,22,118,88)` mod 121, VS ≡ 1, h = 9, W = 2750. The residue set mod 36 is exactly as listed, so 35 is absent and there is no II row. f = 275 gives D = 101 and the triple sums to 4/3361. The least nonresidue is 11 |
| §4 local events | brute force over all `q<400` with `q≡3 (8)` and λ of full order, every `h≡3 (8)` dividing q+2, and both signs where `(p₀/q)=(p₀+1/q)=−1` | `A_{(q−1)/2}≡0`. `S` and the zero persist at `m=5i` and `9i`. The event has exactly `(q+1)/4` pairs, all with norm `−p₀`. The norm coset has q+1 pairs. 0 failures |
| §4 end-to-end | synthetic search: `(q,h,ε)=(19,3,+)` and `(131,19,−)`, random pairs (u,v), CRT for j, m a multiple of i with m≡1 (4) | found `p=319532384473` with `j=368`, `m=585`. At both q: `q|u_j`, `q|A_m`, the sign of VS is as prescribed, the cross test holds, and the ES triple is exact. So **one pair pays II at 19 and I at 131** |
| §6 `δ_l` formula | brute force for primes `5≤l<60` | correct |
| §2–§5 analytic argument | line by line by hand, details in §3 below | sound relative to the listed inputs |
| §6 (the reference set, the list sizes, the box sieve, compatibility) | by hand, at the level of exponents and constants | sound. One gap is minor (F5) |

**Not checked:**
* the Kummer degree and discriminant claims of UNROLL §11 beyond my own derivation of the central involution (§3 below);
* the constants in the semilinear sieve;
* the MIT ERH report itself;
* the cross-references to TRACE, WILD, GEOM_LATTICE, EXTRACT and CRITICAL beyond their quoted content;
* priority (the note makes no priority claim);
* the "next test" of §7, which I did not run.

## 2. Main substantive finding: the walk content is a mod-4 alignment

On reading §4 closely, the common pair is almost free.
* For `q≡3 (8)` with λ of full order, `⟨λ⟩` is the whole norm-one torus of order q+1.
* Given `p≡p₀ (q)`, the element `π/c`, with `c=ε/S_i`, lies in that torus. Hence `πλ^j=c` for exactly one j mod q+1.
* Event (7) adds only `j≡0 (4)`. Its conditional probability given `p≡p₀` is therefore exactly 1/4. My brute force confirms
  this: the event has `(q+1)/4` pairs out of the q+1 with that norm.
* The tie zero at `i=(q−1)/2` is automatic once `(p/q)=(P/q)=−1`, which p₀ forces.

So Theorem §2 is equivalent to the following classical statement. For almost all p ≡ 1 (8), among list primes q with
pairwise coprime odd parts of (q+1)/4, ≫R satisfy `p≡−2/h` (II) and ≫R satisfy `p≡−h/2` (I), and in addition the values
`j mod 4` they induce all agree. The note does say that "the exits are classical ET congruences after eliminating the walk
coordinates". But the headline wording ("a **single pair of positions on each walk** carries …") sells as structural what is
a Poisson multiplicity count with a 4^(−k) CRT penalty.

The same holds for the "both signs" selling point: on one pair the sign is fixed by `j mod 4`. A common residue other than 0
would work equally well. This does not make the theorem wrong. It is why NULL is the right triage.

§1.1 likewise needs no walk. For **any** prime q dividing hp+a, the two rows are the classical divisor tests
`f≡−1` or `f≡−p (mod 4ah)` on the cofactor of `(hp+a)/q`. The walk only fixes `h≡−a/p (mod q)`, which is the same as
`q|hp+a`. The phrase "Only the q-part has to come from the walks" overstates this: q can be any divisor and can be absorbed
into b.

## 3. §§2–5: hostile line-by-line check of the order sieve, uniformity and dependencies

* **(5) before the order test.** I confirmed the following.
  * The modulus is `8h(h−2)d` with `d≤T^{o(1)}`, so the GRH errors total `T^{.504+o(1)}`.
  * The Bonferroni truncation at `(log log T)²` factors has a tail of `S^{k}/k!` with `S≍log log K`, which is negligible.
  * The "third" claim holds: the squarefree part of h−2 is `≡1 (8)` and greater than 1, so it has a prime `l≥5`. At l=5,
    after removing −1, the classes are 1 residue against 2 nonresidues.
  * `∑1/h ≫ log T` survives both the cutoff `h/φ(h)≤C₀` (by Markov) and the removal of `b²+2`.
* **Full 2-part.** `λ^((q+1)/2)=N(1+√2)=−1` is correct, so only odd `r>K` can cut the order.
* **Kummer range `K<r≤T^.01`.** I rederived this independently.
  * Elements act by `α↦ζ^tα^{χ}`.
  * `(t,c)²` sends α to `ζ^{−2t}α`, so the bad Frobenius is exactly `c₀=(t=0,c)`.
  * `c₀` commutes with every element, so it is central and its fixed field has degree `r(r−1)`.
  * The bad primes in our class are exactly the primes that split completely there.
  * F is disjoint from `ℚ(ζ_h)` by Minkowski, since `r∤h` (because `r|q+1` and `h|q+2`).
  * The main sum is `O(T/K)`. The errors are `≤T^{.5+.006+.05+o(1)}`, consistent with `O(T^.56)`.
* **Ranges up to `T^{.5−η}` and above `T^{.5+η}`.** The split-prime count is π_F divided by the degree. The norm of
  `λ^i−1` has size about `λ^i`. Both give power savings that absorb the `τ(q+2)` weight. Correct.
* **Middle range (6).** The progression mod hr has length at least `T^{.48}`. The sieve of dimension at most 2 at level
  `T^.2` has sieving primes up to `T^.01`. The omitted primes of h are automatic (`q≡−2`) and cost at most `C₀²`. The
  constant is independent of η, and `∑1/r≈4η`. Correct.
* **§5.**
  * The conflict prime is always greater than K. The loss is `O(ML·L²/K)=o(1)` with `K=L^8`.
  * The greedy-failure union is `∑_{k≤.02M}(4M)^k/k! ≈ e^{.126M} ≤ e^{.2M}`, against `e^{−.9M}`.
  * The upper Bonferroni at `k₀≥30M` has tail `(e/15)^{30M}`.
  * The moduli are at most `exp(64ML)=X^{O(κb²)}`.
  * The relative box error is O(D/√X) per term, because each residue class of pairs is counted.
  * The final count, `O(X e^{−c₁M})` primes from bad pairs out of about X lattice points, is nontrivial since
    `e^{−cR}=o(1/log X)`.
  * The index bound `≤X^{1/4}` follows.
* **Dependencies.** Dedekind ERH is used for the effective Chebotarev bound and the prime ideal theorem. Dirichlet GRH, which
  the note lists separately, follows from ERH for cyclotomic fields. Within the campaign, ERH carries the status "reported
  Lean-checked (MIT, Dec 12), unrefereed" (LIT_UPDATE §1). That convention matches UNROLL's. It is still a hypothesis
  outside this repository's own checks.
* **Remark (not a required fix).** The order sieve is used only to make `⟨λ⁴⟩` large and its index uniform. With a
  weight of `ord(λ⁴)/q²` and coprimality of the orders, a version for non-full-order primes might reduce the dependence on
  ERH. I have not verified this.

## 4. §6 check

* **`|𝒫(X)|≫X/(log X)^{3/2}`.** The argument is correct. The lower semilinear sieve contributes `√(s−1)≍√δ`. The level
  `X^{.5−δ/2}` is within reach of Bombieri–Vinogradov. The tail with two large factors is `O(δ^{3/2})` relative.
* **The case r = t.** The decomposition `n=drt` does not mention it (a square of one large prime). It contributes
  `O(X/z₀)`, which is negligible but should be said (F5).
* **The box sieve.** The density is `∏(1−δ_l)≍(W/log X)^{3/2}`. The disjointness at q, inside its own exclusion, is
  verified. The Bonferroni truncation at 100W gives `(log X)^{−100}` against the main term `(log X)^{−3/2}`. The moduli are
  at most `X^{.102}`.
* **List mass and compatibility.** I confirmed the list mass `≍W/(φ(h)log K)` and the cutoff
  `H≍c_B W/(log W)²`. The uniformity in h is handled correctly through `U_h`. The compatibility bound
  `∑m_r²≪H²W²/K=O(W^{−B−6})` holds, and so does the final bound `O_B(X(log X)^{−3/2}W^{−B})`.

## 5. Required fixes, by location

* **F1 (§0 Triage).** "NULL for pointwise ES; positive restricted almost-all theorem" is not a single AGENTS class. Write
  `NULL`.
* **F2 (§0 Label).** Split the label as follows:
  * §§1–1.1: PROVED (elementary).
  * §2: PROVED rel. Dedekind ERH (reported Lean-checked, unrefereed; see LIT_UPDATE), with Dirichlet GRH as a consequence,
    plus the listed classical theorems.
  * §6: the same, plus the semilinear sieve and Bombieri–Vinogradov.

  Any `WAVES.md` line must carry "rel. ERH".
* **F3 (§0 Result, §2 and §4, the central scope issue).** State that given `p≡p₀ (q)`, event (7) has conditional
  probability exactly 1/4 (only the alignment `j≡0 mod 4`). State that the common pair is therefore automatic up to this CRT
  alignment, and that Theorem §2 is an almost-all multiplicity result for the classical congruences `p≡−2/h` and `p≡−h/2`
  mod q at primes with pairwise coprime `(q+1)/4`. Tone down the bolded "single pair carries" and the "opposite signs on one
  common pair" accordingly.
* **F4 (§0 and §1.1).**
  * The §0 phrase "with the old sign entirely blocked there" means only that this one W at `(q,a,h)=(11,1,9)` has no II
    divisor. Say so, as §1.1 already does.
  * In §1.1, say that q may be any prime dividing hp+a and that the walk only fixes the residue of h. Replace "Only the
    q-part has to come from the walks".
  * Clarify or drop "uses full gcd 101, not 11".
  * The F4 screen's phrase "Winding one decodes II only" is unclear.
* **F5 (§6, size of the reference set).** Mention the case r = t, a square of one large prime, with its `O(X/z₀)` cost.
  Define "hard prime" in §0, or write "p≡1 (840)".
* **F6 (§0 Review).** Point to this file and to the companion review.

## 6. Falsifiers and plausible failure points examined

* **Sign consistency at a common q across the two lists.** The blocks alternate, so each q has one σ. Fine.
* **Distinct q per type.** Fine, by the 2:q ratio together with q < p.
* **Dependence of B on the observations.** Handled by the union bound over all subsets.
* **CRT across the two types.** One j satisfies all 2J primes: the moduli are coprime and `4|j` throughout. Fine.
* **Whether `q|3p+2` could sneak in.** Excluded, since `3h−4` and `h−3` lie strictly between 0 and q. Fine.
* **§6 exclusion at l = q.** Disjoint from the success event. Fine.

I found no counterexample. The §7 falsifier, a hard prime with no admissible common q, is a reasonable finite test and was
not run here.
