# Hostile cross-lab review C — z133 INVERSE §§4–7 (`notes/z133/INVERSE.md` at `3616e78e8`)

Reviewer: Claude Opus (side agent z133-rinversec), independent of the Astra author. Read via `git show 3616e78e8:…`.
`git diff 9c724ee52..3616e78e8` touches only the note (no script, no data): §0 Extension/Label/Scope, one F4 sentence, and
new §§4–7. §§1–3 are unchanged since `9c724ee52`, which already has Opus reviews A (`bb3ec0829`) and B (`a1f272df0`) on
other branches; I re-checked only the parts of §1 that §§4–6 use. Compared against ISLAND §1 (lift notation), WILD §2.1,
TRYHARD §2 NF1, FIVE §1 and SKEW §4 (`44baded82`).

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and no mathematical error. I checked both edge bounds (9) and
(10), the equality analysis, the old-minimum lock in §6, the identity (13), and the §7 admissibility and WILD screens by
hand, and I replayed them numerically. The fixes are about framing and hypotheses:
* The two bounds are necessary conditions only, and they bind only when `Q≳3m/80`. That is far outside the ISLAND regime
  (1) of §1.
* The Type II edge is §1's own criterion (3) at the reversed level.
* The Type I edge is a polynomial-identity ES family on a cubic locus.
* The no-`4 mod 5`-divisor hypothesis and the primality of p are both essential, and I give a replayable counterexample
  when the first is dropped.

Triage NULL and STATUS delta none: **agree**.

## 1. Line-by-line checks (by hand unless marked)

**(8).** `5K=20x−5p=20x−6Qm+1`, so `nQ=20x−6Qm`, `n=20D−6m`. Each residue has its own source:
* `n≡2 mod 4` comes from `K≡3 mod 4` and `Q≡3 mod 4`.
* `n≡4 mod 5` comes from `Q≡1 mod 5`.
* `n≡0 mod 3` comes from `3|x`, `3∤Q`, hence `3|D`.

Together these give `n≡54 mod 60`. `n≥54` holds since `K>0`, and `n<6m` since `K<p`. ✔ The note's phrase "the residues
follow from `m≡11 mod 20`" is incomplete (fix 3). The brute force asserts `n≡54 mod 60` at every admissible x and never
failed.

**(9), Type II.**
* `K|p+4FA²` together with `p≡4x mod K` and `(K,x)|p` gives `K|A+V`. This needs `(K,x)=1`, i.e. **p prime**: see §3,
  where composite p gives spurious hits.
* Case `Q|F`: `D≥AV≥A+V−1≥K−1`, so `6m≥216Q−70>160Q−14`. ✔
* Swapping A and V is legitimate because only `3|x` is used. ✔
* With `A=Qa`, `5(A+V)=h(1+nQ)` gives `i=(5V−h)/Q`, `5a=nh−i`, and `i≡−h mod 5`. ✔
* Case `i<0`: `h≥Q+5V`, so `D≥a>nQ/5`. ✔
* Case `i=0`: `5p+1=nQ(20FV²−1)`, which needs a divisor `≡4 mod 5`. That is excluded, but **only** by the all-one
  hypothesis. ✔
* Case `i>0`: `i(nh−i)` is concave in i. The lower endpoints are `4,3,2,≥1` for `h=1,2,3,≥4`, and the upper endpoint gives
  `nh−5≥(4n−16)/5` for `n≥9`. So `ai≥4(n−4)/5`, with equality only at `h=1,i=4`. ✔
* `6m+n=4Fa(iQ+h)`. At `n≥114` this gives `6m≥352Q−110`. At `n=54`, `Fai=40` forces `F=1,h=1,i=4,a=10` and
  `6m=160Q−14`. Otherwise `Fai≥41` gives `4Q+4Fah≥40`. ✔
* The equivalent form in p is `(2Q(80Q−7)−1)/5`. ✔

**(10), Type I.**
* `t≡3 mod 4`. ✔
* `F≥11`: `(−F/K)=1` and `(−1/K)=−1`. For odd `r|F`, `(r/p)=(p/r)=(−K/r)=(r/K)` because `(K−1)/2` is odd; for `r=2`,
  `p≡−K mod 8`. So `(F/p)=−1`, while 2, 3, 5, 7 are residues in all six Mordell classes. ✔ The (Jacobi) argument also
  needs `(A,K)=1`, which follows from `(K,x)=1`.
* Case `Q|V`: `FA≤D` and `t≥3` give `Q≤(20D²/11+2)/(3n)`, slightly sharper than stated. ✔
* Case `Q|A`: `t≡5 mod Q`, `j>0`, `4Fa²Q=n+jK`, `l=(j+5n)/Q=20Fa²−jn`, `4Fa²+n²=lK` and `4|l` all check. ✔
* Comparison: `(6m+n)²/n` is decreasing on `n<6m`. The crude envelope `(m+9)²/1320+7.5m<(m+19)²/380−16/19` holds from
  `m≥3957` (computed), so the threshold `m≥5000` is safe. ✔
* Case `F=Qf`: `j≡2 mod 4` (from `2+3j≡0`), `3|j`, and (11). ✔
* `n=54`: `fV²j≥18`. If `f∈{1,2}`, then `3|A`, so `9|54+jK` and `9|j`. Hence `Q<(m+9)²/540`. ✔
* `n≥114`: the right side is decreasing in j at a positive numerator, and convex in n. At `n=114` it is
  `(m²+38m+41)/380=(m+19)²/380−16/19` exactly. The `n=6m` end is ≈`m/5`. Equality forces `n=114, j=6, f=V=1`. ✔

**§6.**
* `D=3B`, `Q=(5B²−16)/19`, `K=6B²−19`, `(5+6Q)K=36QB²+1` and `h=5+6Q−3B`. (13) is a **polynomial identity in B** (via
  `p=P(B)/19`). ✔
* Odd B gives `m≡Q≡11 mod 20`. ✔
* Old side: `G=(B−1)/2`, `x_old=3Q(B−1)`, `k=(54B²−169)/19`, and the gcd of the two credits is `3Q`. ✔
* Old minimum, Type II:
  * `Q|F` gives `V+Az²≤4D+1<k`.
  * Otherwise `h<5B`, and modulo Q we get `h=5V` or `h=5Az²` exactly (`20D<Q` at `B≥1000`).
  * This gives `Az²=54QV` or `V=54QAz²`, so `27|a` or `54|D/(FA)`. Either way `9|D=3(B−1)`, but `B−1≡m mod 3`. ✔
* Old minimum, Type I: the three `(U,L,C)` identities are rederived. `UL(k−54²)≤144(B−1)²` gives `UL≤51`, and
  `|54UL−684z²|=18|3UL−38z²|≥18` (`38` and `152` are not multiples of 3). The final inequality fails at `B=1000`
  (`18·10⁶` vs `8.36·10⁶`). ✔
* `n=114` is not of the form `6y²`. ✔

**§7.**
* `(p+Q)/4=2RT` and `(p+m)/4=BU` hold as rational identities. ✔
* Discriminants 320, 5529, 3369 are nonsquares. ✔
* Degree total 36. ✔
* WILD at the labels:
  * Modulo m, `B≡19/10` and `U≡−1/38`. None of the nine `B^eU^f` equals 5. ✔
  * Modulo Q, `RT≡−1/40`, and no `2^e(−1/40)^g` equals 5.
  * Reduced modulo `5B²−16`: `R=(3B−5)/76`, `R²=(269−150B)/28880`, `R⁻¹=100+60B` and `R⁻²=21520+12000B`. All have nonzero
    B-coefficients. ✔
* WILD §2.1 indeed leaves only Type I at labels Q and m. ✔
* Price-4 NF1: any `f|ap+b` has `(p/f)=(−ab/f)` irrespective of type. With `f≡3 mod 4` this gives −1, which is
  incompatible with a positive prime cofactor. ✔

## 2. Numerical replays

Scratch `/tmp/rinv.CcrHM6` (mktemp), `ulimit -v 2000000`, one process, each run < 7 s. Primality is Miller–Rabin, and the
two example p are additionally checked by full trial division.

| check | result |
|---|---|
| §4 example `Q=97511, m=2600291, p=304268370841` | all prime, `p≡1 mod 840`, `3m=80Q−7`; identity with `A=10Q,V=(4Q+1)/5` exact; **`K=(54Q+1)/5` and `x=6QG`, `G=(4Q+1)/3`** |
| §6 example `B=19619` | `Q=101290831, m=196171, p=23844388329721` prime, `p≡1 mod 840`; `p+1=2·8803·1354333087`; (12), (13), `K=6B²−19`, `h=5+6Q−3B` exact |
| old level k at the §6 example: **all** lifts (I, II) with debt `z≤3`, all ordered `F·a·v=x_old`, `(z,v)=1` | exactly one: II, `z=3`, `F=G=9809`, `a=6Q` — old minimum 3 ✔ |
| §6 example: **all** debt-one I/II lifts with `Q|x`, `3|FA`, over all admissible `n` (≈19.6k levels) | exactly one: I, `n=114`, `(F,A,V)=(Q,3B,1)` — uniqueness of the equality configuration ✔; no Type II ✔ |
| same m, the next two primes `Q≡11 mod 20` above the edge with `p` in class | no lift (composite p there; algebraic check only) |
| (9) small: `(Q,m)=(71,1891)`, `(131,3491)` at equality | Type II at `n=54` exactly the predicted `(1,10Q,(4Q+1)/5)` (+ swaps; at 131 also two other equality-compatible lifts) |
| (9) below bound, hypotheses kept: `(71,1871)`; prime-p samples at `Q=631,691,671,1271` | none ✔ |
| §7 progression `B≡` table mod `ℓ^10`, `s=0,1,2` | all 17 forms integral and units at every `ℓ≤31`; `p≡1 mod 840`, `p≡9 mod 16`, `m≡Q≡11 mod 20` |
| §7 irreducibility primes `7,7,11,23,17,11,17,23,31` | leading coefficient unit, no root ✔ |

## 3. Challenges and plausible failure points

1. **Role of the all-one hypothesis (falsifier).** At `p=545641` (prime), `Q=131`, `m=3471=3·13·89` we have
   `5p+1=2·3²·13·89·131`. The Type II payment `x=139908=2·69954`, `(F,A,V)=(2,1,69954)`, `K=13991`, `h=5` exists. It has
   `Q|x` and `3|x`, but `m<3491=(80Q−7)/3`. This is exactly the `i=0` branch with `n=534|5p+1`, `n≡4 mod 5`. So (9) is
   false without "every prime of Qm is `1 mod 5`". The note states the hypothesis but does not flag it as load-bearing.
   (This p is not in a Mordell class; the Type II proof never uses the class.)
2. **Role of p prime.** With composite p, `(K,x)` can exceed 1. Brute force then finds spurious "Type II" hits below the
   bound, e.g. `Q=631`, `m=2311`, `p=29·83·727`. The bounds are pointwise statements at prime p. The note's F3 row covers
   this only implicitly.
3. **Role of Q prime.** The bounds use `Q|FAV ⇒` Q divides one factor. For composite `Q≡11 mod 20` (e.g. `671=11·61`)
   the proof does not apply. Prime-p samples found no violation, so I have no evidence either way. The Scope says Q is
   prime: fine.
4. **Regime.** In the §1 input, (1) forces `Q≤(p/9·10⁴)^{1/5}` and `m≍p/Q≫Q⁴`. Both (9) and (10) are vacuous there. They
   bind only when Q is comparable to m or larger, which is the regime of the opposite orientation used in §6. The headline
   "Type I can do more than Type II" compares two **necessary** ranges, linear (`Q≲3m/80`) versus quadratic
   (`Q≲m²/380`). It is not an existence result away from the two edge loci.
5. **Type II edge = §1 mechanism.** The Type II equality payment sits at `K=(54Q+1)/5`, the reversed level k of (2) itself,
   with `x=6QG`, `G=(4Q+1)/3`, `h=1`. It is §1 criterion (3) with Q placed in the uncredited factor `V=10Q`, outside both
   displayed uses (which need `ab|G`). So the "edge" of Type II is the §1 transfer at the special locus
   `m=(80Q−7)/3`, where the reversed debt-three lift is not minimal.
6. **Type I edge = polynomial identity.** (13) holds identically in B on `p=P(B)/19`. So §7 is a Schinzel family on which ES
   is solved by a fixed parametric Type I formula, like FIVE's. The "transfer from an unrestricted minimum" is bookkeeping
   about which unpaid vertex the solution is compared with. It is correctly not a supply result, but §0 should say so in
   one clause.
7. **§6 example vs §7 progression.** `B=19619≡−8 mod 19` makes `R=14713/19` non-integral, so the example is not on §7's
   progression. That is harmless: the note already says it pays at 8803.

## 4. Coverage pin

* **Checked by hand:** (8), all of §4, all of §5, all of §6 (including the old-minimum lock and the final inequality at
  `B=1000`), §7 identities, discriminants, field reductions and NF1 screens, and the F4 sentence (`2521`, `2801` prime).
* **Checked numerically:** the instances in §2 above only. These are not sweeps. The uniqueness test covers one B, and
  the bound tests use a handful of `(Q,m)`.
* **Not checked:**
  * §§1–3, which are covered by reviews A and B; the sieve was not re-audited.
  * WILD §2.1 itself (trusted).
  * Whether (10) fails for some `m<5000`; small samples found none.
  * Composite Q.
  * Schinzel H supply.
  * Any priority search.

## 5. Required fixes (by location)

1. **§0 Extension.** Replace "Type I can do more than Type II" with a statement of the two necessary ranges, linear versus
   quadratic in m. Add that both are vacuous in the ISLAND regime (1) and bind only for `Q≳3m/80`.
2. **§4, after the example.** State that the Type II edge payment is at the reversed level `k=(54Q+1)/5` with `x=6QG`,
   `G=(4Q+1)/3`, `h=1`. It is an instance of §1 (3) with `V=10Q`, not a new mechanism.
3. **§4 (8).** The residues of n come from `K≡3 mod 4`, `Q≡11 mod 20` and `3|D`, not from `m≡11 mod 20` alone.
4. **§4/§5, hypotheses.** Mark as load-bearing: p prime (for `(K,x)=1`), and every prime of Qm being `1 mod 5` (for the
   `i=0` branch). Add the falsifier `p=545641, Q=131, m=3·13·89` (Type II with `3Q|x` below (9)) to the screen table or a
   remark.
5. **§6/§0.** Say in one clause that (13) is a polynomial Type I identity on `p=P(B)/19`. Say that §7 is therefore a
   parametric family covered by a fixed formula (like FIVE), not a supply of payments for unstructured residuals.
6. **Label.** The numerical examples are CERTIFIED (trial division), not part of "PROVED elementary".
7. **§7.** "even when p need not equal 1 mod 16": on this progression `p≡9 mod 16` exactly. Say so. Delete or explain the
   phrase "(the negative factor must be omitted)".
8. **Review line and links (on integration).** "Review: none" is stale against Opus A/B of `9c724ee52`, whose fixes are not
   at this pin. Merge them, and cite this review for §§4–7. The SKEW link resolves only once `44baded82` is on the same
   branch.

**Triage:** NULL (positive conditional partial transfer, polynomial loci). **STATUS delta:** none. A FRONTIER §6 one-liner
is optional ("retaining a prime split factor Q in x with `3|x`: Type II needs `m≥(80Q−7)/3`, Type I `Q≤(m+19)²/380−16/19`,
both sharp on polynomial loci").
