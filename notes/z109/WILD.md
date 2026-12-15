## §0
Result: One can independently prescribe which of ⌊B^.01⌋ initial prime nonresidues near B^.96 are minima of Type II good classes; the others fail across small classes and both short norm charts, with first good minimum exactly B on the all-miss string. Label: PROVED rel. z79 `WILD_ES` §8 clean transfer (Landau–Page, zero-free region, Montgomery density and smoothed explicit formula), BT, Mertens, PNT in progressions, Stirling, Bonferroni, divisor bound and quadratic form/ideal correspondence. §6 finite checks EVIDENCE.
Scope: A sequence of soluble ordinary hard primes, all Type II levels e; no exclusion of large classes, long indices or Type I, no pointwise lower bound for solutions. Prescribed endpoint variant rel. Dirichlet GRH (Lean-checked, unrefereed). No effective threshold or size record for A alone; see §6.
Review: cross-model, `data/z109/xreview/REVIEW_WILD_OPUS.md` (`2a67ec75f` on `1a1b01e06`, math accepted; priority and scope edits applied).
Triage: BARRIER-SCOPED
STATUS delta: none

# Small split classes and a transfer through the seed prime

## 1. Statement

Use `notes/z84/GEOM_LATTICE.md` §2. At a prime p≡1 (840), allow **every** positive tuple

    pf+b+d=4efbd,   U=4ebd−p=(b+d)/f,   A=4efb−1,   A′=4efd−1.

It gives denominators `(ebd,pebf,pedf)`. No coprimality normalization required. Its good form is `[A,4eb,eU]` of discriminant `−4ep` as in `Z70_CLASS.md` §1 (there e denotes our U and d denotes our e). The minimum of the class means the least positive value on integer vectors, not just the least leading coefficient displayed in a solution.

**Theorem.** For arbitrarily large prime B≡3 (4), prescribe **any** `R=⌊B^.01⌋` primes q≡3 (4) in `[Q,2Q]`, `Q=B^.96`, and any subset to be on. There is a prime `p≡1 (840)` with `log p=B^{1+o(1)}` such that:

1. The prescribed primes in increasing order and then B are exactly the prime quadratic nonresidues of p up to B. In particular these q split in `ℤ[√−p]`. B is always on.
2. Each on prime r (including B) is the class minimum of an actual e=1 solution. For **every** off q, **no** good Type II class at any level e of minimum `<B` has minimum divisible by q. In fact none of `A,A′,eU` can be `<B` and divisible by q. Thus on the all-off string the first minimum over all good classes is **exactly B**, a factor `≥ B^.04/2` above the least nonresidue.
3. For each off q, any `m=4en≤B`, and **either**

       N=p+4en²   or   N=1+4pen²,

   if `q|N`, **no divisor of N is −1 mod m**. This tests all divisors, even those not containing q, and all lifts n within this bound. Equivalently it forbids the corresponding marked Type II hit on both the arm and the f chart. The on primes r<B admit both kinds: take `(e,n)=(1,1)` and `(1,(r+1)/4)` respectively.

The first minimum for a mixed string is the first on prime. This does not control Type I solutions at p. With the stronger prime input of §4 one can prescribe **every sufficiently large** B≡3 (4) prime and have `log p ≍ B`. The result does not say a prime with the specified initial signs always has these properties.

**Consequence for descent.** Even starting at the least negative split prime q on the all-off string, *arbitrary* changes of basis and inversion in its ordinary ideal class, interspersed with multiplications by integral ideals of total norm product `< B/q`, cannot reach a good e=1 class. This includes every sequence of the coprime root flips in z107 `LINES` §8 with product of the flipped norms `<√(B/q)` (within discriminant `−4p`, on the prime-to-p data there). Separately, the second selector in §§8–9 there, starting at **any** off q, never pays when `4en≤B`, even allowing any quotient D rather than its least representative: a payment would give `qD=U, b=n` and `A|p+4en²`. In particular this rules out every `2n<q` at every `e≤B/(2q)`. No claim about arbitrary e or all the quaternion exits of z107.

## 2. Why it suffices to control the three norms

The identities are

    AU=p+4eb²,     AA′=1+4pef².

Here A is prime to p, and `(p/A)=−1` by Jacobi reciprocity: `p≡−4eb² mod A` and `(e/A)=1` since `A≡−1 mod 4e` (including the supplement at 2). Thus `(A/p)=(eU/p)=−1`, the second by `A·eU≡(2eb)² mod p`; p cannot divide ebd since all denominators would then be multiples of p. Likewise for A′. Compare `Z57_BFII.md` Prop 2.2. The form is primitive since `(A,4eb)=1`.

Swap b,d if necessary so b≤d: substituting `(x,y−2fx)` and reflecting y exchanges the two forms without changing their values. Then `A·eU=ep+4e²b²≤2ep+eU`, so `A·eU≤3ep` as A≥3. A vector with both coordinates nonzero has value at least `max(ep/A,ep/(eU))≥√(ep/3)` by completing squares in both orders. Hence a minimum below B must be A, A′ or eU. This is the small-height direction needed in addition to `Z70_CLASS.md` SR/RF/FR. An on r will have `p≡−4 mod r`: take `e=b=1`, `f=(r+1)/4`, `d=(pf+1)/r`. Its form represents r and has minimum r: two independent vectors have product of values ≥ the Gram determinant p, and the representing vector is primitive. These facts give the first-minimum assertion once the exclusions of item 2 hold.

For the walk consequence, the class after multiplications/inversions contains an ideal of norm `qh<B`, q∤h (conjugate to implement inversion). Thus its form represents qh, by the usual ideal/form correspondence up to inversion. Its shortest vector is collinear with this vector as `(qh)²<p`, so its minimum is divisible by q. A seed `[A,4n,q]` represents q. For a flip on `A=dj`, `(d,j)=1`, `A|p+4n²`, `(A,2p)=1`, replacing n by `z≡−n (d), z≡n (j)` replaces the norm-d component of `(A,2n+√−p)` by its conjugate and leaves the other component unchanged by CRT. The class therefore changes by the square of a class represented at d, costing `d²`. This covers translations, swapping axes and reflection as well. A discrepancy in one basis is not the obstruction: **all** bases in the stated region fail.

## 3. A genuine change of prime

Put `m=4en`, `V=1+mn`. When `p≡1 mod m`, both charts have `N≡1 mod m`. Suppose a target factor is `qD`, `D|V`. Then

    qD=mt−1,    D|n+t,    w=(n+t)/D,    4entw=q(n+t)+w.           (1)

Indeed `m(n+t)=mn+1+qD`. This is Type I at **q**, with denominators `(enw,etw,qent)` (q∤ent by (1), and q|w would make all three denominators multiples of q). Conversely (1) gives `D|V` and `qD≡−1 mod m`; if `p≡1 mod D`, `q∤D` and `q|N`, it gives an actual hit at p. For instance `q=11,e=1,n=4,D=13,t=9,w=1,p=196561` yields `U=143,d=12294,f=86` in the first chart. A donor solution alone does not force the root `q|N`.

For each q the number of ordered pairs `(e,n)` arising in (1) is `≤q^{2/3+o(1)}`. To count the tuples, first take n≤t by symmetry. Then `4enw≤2q+w`, hence `3enw≤2q`. At least one of `en,ew,nw` is `≤(2q/3)^{2/3}`. Fix its factors. For en fixed use `D|1+4en²`; for ew use `(4ewn−q)(4ewt−q)=q²+4ew²`; for nw use `t|qn+w`. Each leaves `q^{o(1)}` choices by the ordinary divisor bound, and undoing the ordering costs at most two. Thus even *all* these transfers select only `O(q^{2/3+o(1)})` possible p digits at q, since each chart selects at most one per pair. This will handle the case where a whole side comes from small primes. There is no assumption that a generic hit has such a side.

## 4. Input primes and a weighted count

Write `L=log X=B^{1+o(1)}`, `H=log L`, `M=lcm(1,…,B)^5`. We use `M≤X^.1` and

    #{X<p≤2X : p≡a mod M} ≫ X/(φ(M)L)                           (2)

uniformly for units a. For the subsequence take clean scales J of `notes/z79/WILD_ES.md` §8 (clean transfer lemma (4), rel. Landau–Page, zero-free region, Montgomery density and smooth explicit formula). Choose B≡3 (4) prime in `[.07 log J,.08 log J]` by PNT in progressions and `X=exp(C log J log log J)` as there. Then `log M∼5B`, `M≤J`; orthogonality costs at most the sum in (4) divided by φ(M) as each primitive character induces at most one at M, and the bump is supported in `(1,2)`. This gives (2). For every prescribed large B take `X=exp(100B)` using Dirichlet GRH's `O(√X log²(MX))` log-weight error (external verification scope `STATUS.md` §1B; unrefereed). No GRH is needed for the subsequence.

**Grid.** Call the R primes and B markers. Prescribe p mod M independently at each prime power: 1 off the markers, −4 at on markers, and at each off q any nonsquare digit mod q, all higher lifts free, except exclude `−k` for

* `1≤k≤B/Q`, or
* `k<B` a positive multiple of any marker.

Only `O((R+1)B/Q)=o(Q)` digits are deleted. For any one off q, freeze all other digits including their lifts, so `p≡a mod F`, `F=M/q^5`. The population in this fibre is `≫X/(φ(F)L)` by (2). All bounds below are proportions in this fibre, uniform in the other digits, so can be summed over q after unfreezing. In particular prescribing any one residue at q or q² costs `O(1/q)` or `O(1/q²)` by Brun–Titchmarsh (BT). These are *upper* bounds even if some prescriptions are impossible.

Here are the sieve details used twice. Let N be one of the two linear forms in item 3 of §1, or `p+k` with `1≤k<B`. Its leading coefficient and constant have only primes ≤B. Work with one additional unit residue of p mod q. Put `Z=X^{1/H²}` and `W(N)=#{primes r|N : B<r≤Z}`. Set `a₀=1.4`, `z=.7`, `I(a)=1−a+a log a`.

* The cost of `W(N)≥a₀H` with that digit is `≤ q^{-1} L^{-I(a₀)+o(1)}`. Take the binomial moment of order `j=⌊(a₀−1)H⌋`: every list of j distinct band primes fixes one further unit class per prime. Their product is `≤Z^j=X^{o(1)}`. BT at the combined modulus bounds the moment by `O(q^{-1})(H+O(1))^j/j!` by Mertens. Divide by `binom(⌈a₀H⌉,j)` and use Stirling.
* For any `1≤c≤2B√X` with all primes >B, the weighted cost of `c|N` with the digit, weighting by `z^{W(N)}`, is

      ≪ (cq)^{-1} z^{W(c)} L^{z−1+o(1)}.                       (3)

  Indeed take the progression modulo `Fcq`, and for each band prime `r∤c` delete the p-zero class, and weight the N-zero class by z. They are distinct. These deletions give an upper bound since the required p are prime. The factor at primes dividing c is already extracted **once**, even for repeated primes. Upper Bonferroni to even order `2⌈50H⌉` (independent thinning of the weighted deletions) gives at most the progression length times

      ∏(1−(2−z)/r) + O(L^{-10}) ≤ L^{z−2+o(1)},

  plus `X^{o(1)}` rounding error. Indeed the exponential-series tail past that order with parameter ≤`2H+O(1)` is `O(L^{-10})`; there are at most `(2Z)^{O(H)}=X^{o(1)}` conditions and each loses O(1). Removing r dividing c costs `o(H)` reciprocal mass by splitting at `L²`; omitting primes ≤B also costs `o(H)`. The progression length `X/(Fcq)≥X^{.39}` absorbs the rounding error. Divide by the fibre population.
* Uniformly for `m≤B` and any unit class u, restricting c as above,

      ∑_{c>B, c≡u (m)} z^{W(c)}/c  ≤ m^{-1} L^{z+o(1)}.         (4)

  Below `B³` use the trivial dyadic count `O(T/m)` on `[T,2T)`, at cost `O(log B)/m`. For `T≥B³`, use just the primes `B<r≤min(Z,T^{1/H²})` to weight the zero class on this progression by z, ignoring all the other factors. The same Bonferroni calculation gives at most `(T/m)(log T)^{z−1} L^{o(1)} + T^{o(1)}` weighted integers, since the reciprocal mass is `log log T + O(log H)` by Mertens (also when the band is empty). The error is absorbed since `T/m≥T^{2/3}`. Summing dyadically proves (4). With no progression restriction and allowing `c=1` use `L^{z+o(1)}`.

Consequently for a witness with a factor c as in (3) and `W(N)<a₀H`, summing over c costs at most

    L^{J₀+o(1)}/(q m),    J₀=2z−1−a₀ log z < .900,              (5)

when `c>B` is required in a specified unit class modulo m. Use `m=1` if unrestricted, including `c=1`. This uses `z^{-a₀H}` to remove the weight. The saving comes from **two** complementary factors, not three free signed digits; compare the different tilt for ratio sets in z81 `SPECIFIC_CLASS` §§1,6.

## 5. Exclusions

**Small norms.** `A<B` divisible by an off q has at most `B/q` possibilities and `B^{o(1)}` factorizations `efb=(A+1)/4` each. The condition `q|p+4eb²` costs `O(1/q)`. The same applies to A′. For `eU<B` divisible by q, `q|e` is impossible by the first grid deletion (`p≡−U mod q`), so `k=U` is a multiple of q and `e<B/q`. We have

    p+k=4ebd,   b+d≡0 mod q.

Since `4e|p−1`, `e|(k+1)/4`. The entire part of `p+k` supported on primes ≤B divides `(k+1)|k−4|`: away from markers its valuations equal those in `k+1`, at on markers those in `k−4`, and off markers are absent by the grid. The fixed precision suffices because every prime power used in M at r≤B exceeds `B²` (indeed `5⌊log_r B⌋>2 log_r B`). Here `k≥q>4`. Order b≤d and write `b=h c` with h its part at primes ≤B. Thus e,h have `B^{o(1)}` possibilities at each k. Given c the digit is `p≡−4eb² mod q`, a unit, since `q∤p+k`. In this use of (5) the digit **varies with c**, which is valid in (3) termwise. For the high-W tail sum the binomial bound over all q digits **once per k**, without fixing c. In total across q and k the cost is at most

    O(RB/Q²) B^{o(1)} + (RB/Q) L^{o(1)}(L^{-I(a₀)} + L^{J₀}/Q) = o(1),

since `I(1.4)>.071`, `RB/Q=B^.05` and `J₀<.900`.

**Both short charts.** Fix an off q and a chart. The `m=4en≤B` give `≤B^{1+o(1)}` pairs; `q|N` forces `q∤m` and one p digit. Remove the following exceptional incidences:

* `q²|N`, costing `O(B^{1+o(1)}/q²)`;
* another marker r divides m or N. The former occurs on `≤(B/r)B^{o(1)}` pairs per r. For the latter the frozen p digit forces `4en²` into one nonzero class mod r. There are `O(√B+(B/r)log B)` pairs: for `n≤√B` sum the single e-class; otherwise `e≤√B` and there are at most two n-classes. Each pair still costs `O(1/q)` for `q|N`.

Even summed over all q and r these are `o(1)`. Thus `p≡1 mod m` and the part of N on primes ≤B divides `qV` where `V=1+mn≤B²`, by the same precision argument. If a target factor exists, **both** it and its complement are `−1 mod m`. If either is supported on primes ≤B and omits q, it divides V, impossible since every such divisor has `(-e/·)=+1` whereas the target has symbol −1. If a wholly small side contains q it is `qD` with `D|V`; §3 excludes all these incidences at cost `q^{-1/3+o(1)}` per q.

Otherwise the smaller side is `h c≤√N≤2B√X`, with `h|qV` and `c>B` supported on primes >B. Its congruence fixes c in one unit class mod m. Apply the high-W bound per `(e,n)` and (5) per `(e,n,h)`; `∑_{4en≤B}1/(4en)≪log² B`. The combined cost across q is at most

    R L^{o(1)} (B L^{-I(a₀)}/Q + L^{J₀}/Q) = o(1).

Thus the proportion excluded in the grid tends to zero, proving §1.

## 6. Screens and decision

The blind sign pitch was `q<p` prime with `q≡−p mod 4`, `X=(p+q)/4`, `d|X²`, `4d≡−1 mod q`. It works by using `p²d` in `(qy−pX)(qz−pX)=(pX)²`; for odd `r|X`, `(r/q)=(p/r)` when `p≡1 (4)`. It cannot use generation as a class test: see z81 `GAP_ES` §10 (4063936801, first break 11 but g=55), z84 `BUDGET_MULTI` C and z108 `POWER` §7. The second pitch `4f²p+1` with divisor `−1 mod 4f` is exactly II₁ (`LATTICE_MEETING.md` §1, z84 `GEOM_LATTICE` §§2,7; fails e.g. 3361 and 11119687681). The theorem above is about **where** solutions cannot lie even when II₁ is nonempty.

| Screen | Check |
|---|---|
| F1 odd squares | Jacobi in §2 excludes strict Type II, and there is no nonresidue marker. At coprime squares every prime of X in the sign pitch is square mod q by reciprocity (including 2 if present). 29 odd squares 9…3481: neither pitch hits. |
| F2 numerator | Uses `4en`, the `−1` class and odd normalized e=1 at on hits, not a transfer to even levels. Both pitches hit at 11,17,131,241 for numerator **4**; at 131,241 use `(b,f)=(1,1),(1,2)` respectively, with an odd denominator. No implication on R₈: both hit on all 12 z58 R₈ controls and 6955940568721; f need not be 1 and on e=1 hits with b=1 do not halve. |
| F3 composite | Only a prime-population theorem. At 285 z58 composite zeros the bounded pitches hit 282,276 respectively, union 285. At 4545 only the first hits (q=31,d=1573); at 17401609,29210401 both hit. |
| F4 prime | Both hit at all 14 z58 star zeros, counts 38,36 on the 38 G-star controls. First hits at 193,2521,66529,3361,5101441,11119687681. No claim for a specific off/near-square input. |

Replay (one Python/SymPy engine; `data/z58/screens/*.txt` and named controls, `q<min(n,1000)` and `b<3000` respectively, positive checks by cleared products, no completeness inference from bounded misses):

```
(ulimit -v 500000; timeout 40 uv run --offline --no-project --with sympy python -B scripts/z109_wild.py)
```

**Priority and scope.** Much larger first heights are known for A and A′ alone: compare `POINTWISE_OMEGA13.md` Thm 5.1 and row II2 of `notes/z78/WILD_ES.md` §6, with their respective hypotheses (`A=4efb−1`, `p≡−4eb² mod A`). The exact endpoint uses the device of `notes/z79/WILD_ES.md` §§8–9. The point here is to control **eU as well**, by the weighted complementary-divisor sieve: II1 and II3 of the seven-period argument do not bound this class coefficient. This gives the minimum over all bases and levels, with independent choices on the first `⌊B^.01⌋` nonresidues and the two short-chart exclusions of item 3. No external novelty claim.

**Assessment.** This does not use a class-field menu to recognize congruences (z81 `S_U7_FORCE` §§4,6), nor just the lower bound by the least nonresidue for A,A′ in z57 or the class identities in z70. Unlike z84 `CAP_TO_ZERO` §8 or z108 `SEEDS`, the exclusions concern complementary divisors/short chart indices and entire good classes, **not** absence of full three-term solutions at all these windows. The sign gap by itself does not produce a point: the hit here was separately imposed at B. The prime change (1) can pay, but the root residue is scarce and the two-large-factor escape can jointly fail in the indicated region. Larger class walks, `4en>B`, unmarked norms and Type I at p remain open to other attacks. This is a negative test over a constructed population, not a lower-tail estimate at a prescribed input (B2/B6), a numerical ES threshold or a solution of ES.
