## §0
Result: Minimum determinant protects records; even above that minimum at infinitely many constructed hard primes of least nonresidue 73 one can force any finite paid/unpaid word as consecutive strict records by different factorizations on a single shell. Label: PROVED (families relative to §3 inputs); CERTIFIED (1129/2521 record data and 42401209 shells, Python plus Opus C++ sweep and independent sympy shell check); EVIDENCE (other finite examples, §§9–10 partial replays as stated)
Scope: Hard primes as in `notes/z99/RECORDS.md`. The counterexample concerns two determinant shells, not the unrestricted method; no general forcing or proof of ES.
Review: cross-model §§1–6 at `4b11a14e1`, Opus `data/z102/xreview/REVIEW_RECORD_OPUS.md` (`85195e9ea`, accepts); Opus §§7–9 at `a25971a3a` (`data/z102/xreview/REVIEW_RECORD_R1B_OPUS.md`, `6a75e7d89`, accepts, partial finite coverage below); none on §§10 onward
Triage: METHOD-CX
STATUS delta: none

# Which actual determinants can erase a record?

## 1. Two different small integers

Keep p in the six Mordell classes, q its least quadratic nonresidue and χ its character. Use the **all-d** test of `notes/z99/RECORDS.md` §§1–2 (with `data/z99/xreview/REVIEW_RECORDS_OPUS.md`, `REVIEW_FIRST_OPUS.md`); a strict improvement, not a tie, is needed to erase a record. In particular

    x<y,  p∤dxy,  χ(xy)=−1,  n=4dxy−p(x+y)>0,  G=n/(xy).

Write `g=(x,y), a=x/g, h=y/g, D=dg, b=n/g`. Then `b=4Dah−p(a+h)` is prime to pah. Payment `n|pdxy` is equivalent to `b|D`; it gives the actual triple `(dx,dy,pdxy/n)`. This is Type I. In particular we need the divisibility, not closeness alone.

**Local bound (elementary). Every b≤3 pays.** For b=2, a and h are odd with the same residue mod 4. If D were odd, `a+h≡2 mod 8`. Reciprocity gives

    χ(ah) = (−2/ah) (h/a) (a/h)

(Jacobi symbols). If both are 1 mod 4 then `ah≡1 mod 8`; if both are 3 mod 4 then `ah≡5 mod 8`. Both give +1, impossible. For b=3 the product ah is even, and `S=a+h≡5 mod 8`. Put `ah=2^v m` with m odd. Then

    χ(ah)=(p/m)=(−3/m)(S/m)=(m/3)(m/S)=(ah/3),

since `ah≡−a² mod S`, `(2/S)=−1` and `(−1/S)=1`. Thus a,h are opposite modulo 3 and `3|D`. The case b=1 is immediate. Consequently **any** admissible pair at budget Y with `Y²G≤4` forces a paid record in its prefix: the actual minimizer has `n=xyG_min<4`. This need not be the given pair. It strengthens the determinant-one balanced test, but is not assumed to occur.

## 2. Global comparison (elementary)

Now use actual coordinates `X=dx, Y=dy`, with a different integer

    T=dn=Db=4XY−p(X+Y),     χ(T)=−1,
    G/d = 4−p/X−p/Y,         yG = T/X.

Here `T≡4d²xy mod p` and payment is equivalently `T|XY` by multiplying the divisibility by d and cancelling p. In particular `T≥q`. For another admissible row with `y′≤y, G′≤G`, at least one inequality strict, we have:

**Blocking lemma.** If `T′≥T`, necessarily `d′<d, X′>X, Y′<Y`. Thus when `d=1` a blocker must strictly decrease T. The same holds for `d>1` if `Y/X≤d/(d−1)`.

Indeed `T′/X′<T/X` gives `X′>X`. If `d′≥d`, the reciprocal sum weakly increases so `Y′<Y` and

    (X′−X)Y′ ≤ (Y−Y′)XX′/Y ≤ (Y−Y′)X.

The second inequality is strict since `X′≤Y′<Y`, giving `X′Y′<XY` and `T′=X′Y′G′/d′<T`. Thus `d′<d`, and `Y′≤Y(d−1)/d` proves both remaining claims.

**Consequence.** Take the least T attainable among *all* rows, regardless of record or payment. Every occurrence at `d=1` is a strict all-d record, and any occurrence can be moved to that lift by absorbing d. Even an exact tie at the same y must be identical: `X′≥X` by `T′≥T`, `Y′≥Y` by `d′≥1`, and the reciprocal sum cannot decrease. In particular, if

    A | N_q = p²+4q,        A≡−p mod 4q,                                      (R)

there is a paid record. Use the smaller of A and its complementary divisor (both in that class) as j; take `X=(p+j)/4`, `Y=(p+N_q/j)/4`. Then `T=q`, the coordinates are p-units by reduction mod p, of opposite sign and both multiples of q, so the record pays. Conversely T=q can pay only this way: `q|XY` implies `q|X,Y` by the determinant equation. This is just **one** Type I line (not the whole level `I_q` of `notes/z84/GEOM_LATTICE.md`). The new point is that no other lift or other determinant can spoil (R), no matter how late Y is.

The first obstruction is real: p=2521 has q=11, and the only `j≤√N_q` with `j|N_q, j≡3 mod 4` are 3 and 15, neither `−p mod 44`. The minimum T=11 does occur, but not paid. The two paid records of z99 §2 have `T=76`.

## 3. Long unpaid prefix and late strict payments on the same primes

**Theorem.** For each fixed `0<δ<1`, infinitely many primes `p≡1 mod 840` of least nonresidue q=73 have no payment up to `c log p` and `≫log log log p` strict unpaid records there, yet have at least `exp(c_δ log p / log log p)` **strict paid records** at `y>p^{2−δ}`. The latter are different actual pairs, all at lift one. This concerns the *presence* of late records, not the height of the first payment. Inputs: z99 §3, Linnik and PNT in a fixed progression. The constant c_δ depends on the Linnik exponent.

Use the sterile point π of z99 §3 (`notes/z86/WILD.md` §4 Construction, rel. ET Prop 1.9 and `notes/z80/R17_WALK.md` with dependencies). For large H let `M=lcm(1,…,H)`, require `p≡π mod 4M²`. This suffices for the unpaid prefix and drops in z99 §3 once `p>H, log p≪H`; the extra congruence supplying solubility there is not used. We have `p≡1` modulo the prime-to-q part of M, so `log p≥(1−o(1))H` by PNT. Let r be the unit class modulo 4q congruent to `3 mod 4, −π mod q`. Choose `m=⌊δH/(4 log H)⌋` primes in `(H,CH]` of class r by PNT in a fixed progression, taking C sufficiently large. At each such prime L impose `p²≡−4q mod L` by choosing either root: `(-q/L)=−(L/q)=1` by reciprocity and the choice of π. Linnik gives a simultaneous prime `log p≪H` since the product of those primes is at most `exp((δ/4+o(1))H)`.

Take all subsets of size nearest to m/2 congruent to 1 modulo the multiplicative order of r. Every product j is distinct, `j|N_q`, `j≡r≡−p mod 4q`, and `j<p^{δ/2}`. Section 2 gives the claimed strict payments since `Y≥p²/(4j)` and the binomial count is `exp((log 2+o(1))m)`. The same construction with subset size 3 modulo the order gives that many strict **unpaid** records in the same range: r is nonsquare mod 73, so `r³≠r` (both ±1 are squares). No Dickson assumption or independence between records. ∎

## 4. A change of lift that really forces payment

**Proposition.** Suppose `q≤t≤2q, t<p` and `j|p²+4t, j≡−p mod 4t, j≤√(p²+4t)`, with `χ(t)=−1`. Put

    x=(p+j)/(4t), y=(p+(p²+4t)/j)/(4t).

If `y≤p/6`, there is a paid record in this prefix, even if the lift-one copy at `ty` is not a record. No assertion that this y bound always holds.

Indeed the complementary divisor has the same class and this row has `d=t, n=1, T=t`, giving opposite signs and p-units. For a strict improvement in the prefix,

    G′/d′ ≤ G′ < G = 4t/[y(p+j)] < 4j/(p+j),

using `jy=px+1>t`. Thus `2p/X′≥4−G′/d′>4p/(p+j)`, so `X′<2X` and `T′<2t` by the slope `yG`. Also `d′>p/(2y′)≥3`. If unpaid then `n′≥4` by §1. But `χ(n′d′)=−1` makes at least one of these two integers ≥q, forcing `T′≥4q`. Thus either this row itself is a record or a minimizing competitor pays.

Example: `p=66529, q=13, t=19, j=6811`, `(x,y)=(965,9426)` with `y²G>9`. The lift-one payment `(18335,179094)` loses to `(18404,172767)` at `T=13` (`j′=7087`). The bound here is not explained by `y²G≤4` for the supplied row. The d=19 row is itself a strict record (Opus sweep, review §4).

## 5. Erasure at both lifts and attempted Type II escape

A tempting pivot when a paid row is blocked is to complete the *actual* smaller slot U of the blocker, or another factorization on its determinant shell. Put `l=4U−p>0, U<p`. A Type II completion with this p-free slot exists iff `r|U², r≡−U mod l` (positive divisors). Indeed solve `l/U=1/M+1/N` by `(lM−U)(lN−U)=U²`, giving the other two slots `pM,pN`. A Type I completion retaining U uses `r|U², r≡−pU mod l` instead, by `l/(pU)=1/M+1/N` and taking the factor `lM−pU` for M prime to p. This factor cannot involve p since `gcd(l,p)=1`. Conversely the complement contains p², giving a p-slot. These are exact alternatives, not character tests.

**Failure at 42401209** (529 mod 840). The first two integers with negative character are 13 and 23. In these two shells every row has `(4X−p)(4Y−p)=p²+4T`. Factorizations of those right sides are respectively `17·47·2250140831867` and `3³·66587500913399`. Taking all smaller divisors j that are 3 mod 4 gives exactly:

|T|j|X|Y|payment on this pair|Type II at X|
|---:|---:|---:|---:|:---:|:---:|
|13|47|10600314|9563109135737|no|no|
|13|799|10600502|562545808269|no|no|
|23|3|10600303|149821887655450|no|no|
|23|27|10600309|16646885828652|yes|no|

The first two are strict records at lift one by §2. **Neither even admits a different Type I completion at X.** The last has `gcd(X,Y)=23`, hence only two possible lifts. At d=1 the first row blocks it; at d=23 the second row does. Namely for the respective blocker `(U,V)` we have `dV<Y, 13XY<23dUV`. There is no other payment on these shells. This disproves the transfer from a payment on the first two nonresidue shells to a **paid** record on those shells, even allowing a Type II exit at any listed X. It does **not** preclude accepting the nonrecord payment as an ordinary ES solution, changing the determinant again, or using a different slot. In fact 42401209 has a paid record on another shell by the z99 §4 census (EVIDENCE).

The complementary risk is already visible at 2521. None of its 23 records (even the paid ones) admits a Type II completion at its actual X. There **is** an exit between the records: the unpaid `(x,y,d,n)=(43,269,17,4)` has `T=68` and `j=403=13·31`; replacing j by 31 on the same shell gives `U=638` with `2·29|U, 31|2+29`, hence `r=U·2/29` passes. A jump to a different factorization can matter. At 1129 all 27 records have `y²G≥39/8`, so not even the enlarged §1 sufficient test is universal (a nonrecord cannot lower the minimum of `y²G`).

**Replay** (Python, plus independent Opus cyclic sweeps at 1129/2521 and sympy shell check at 42401209, `REVIEW_RECORD_OPUS.md` §§4–5). The small cases use the z99 §2 exhaustive first-eligible-y bound; the two-shell certificate checks primality by trial division and enumerates all divisors from the displayed or scripted factorizations. No census extension.

```
(ulimit -v 500000; timeout 14 uv run --offline --no-project python -B scripts/z102_record.py)
```

## 6. Checkpoint

**Bridge and gap.** Any paid all-d record suffices by §1; the full target over Mordell primes plus the classical other classes and scaling would give ordinary ES. We have no forcing of (R) or substitute at a prescribed prime. T can be minimized without a payment. In particular a prime with no paid record would refute only the method. B1–6: p fixed throughout the comparisons; the growing determinant/divisor family avoids a bounded menu but retains B2 (`j|p²+4T`, class `−p mod 4t` in §4, or the exact §5 divisor). No counting main term, pigeonhole cover, pooling, signed transport or averaged inference to a given p. The large multiplicity in §3 occurs on a thin constructed sequence only.

|Screen (`data/z58/screens`)|Check|
|---|---|
|F1|At odd squares no negative Jacobi unit, hence no admissible T.|
|F2|The 4 in `4Dah` and the mod 8 split in §1 matter: replacing 4 by 8 no longer forces `a+h≡2 mod 8` when `b=2,D` odd. No 8/131, 8/241 or R₈ conclusion.|
|F3|Prime input; no transfer to 4545 or composite zeros.|
|F4|Neither (★) nor a subline of (★) is necessary. For example the hard (★) zero 83449 has `q=13, j=10931` in (R), hence a paid record regardless of its (★) failure.|

**Pivot test.** On an unpaid record let `T=dn` and allow every smaller divisor `j≡3 mod 4` of `p²+4T` up to its square root, not just its own j. Try to force a §5 completion for some such j over the **entire** record path, or exhibit a hard prime with no such exit from any unpaid record. In particular 42401209 kills restricting to the first-shell blockers; 2521 kills keeping j for Type II. This pivot would suffice if forced (the first record exists, so either it pays or the unpaid record set is nonempty). No such forcing established.

## 7. A terminal record at every hard p (R1b, elementary)

Write `j=4dx−p`, `W=dj`. Elimination of X,Y gives

    Y = (p+(p²+4T)/j)/4,     G = 16TW / [(p+j)(p²+pj+4T)].

For fixed `1≤L≤p`, every row with `W≥L` and `j≤p` has

    G ≥ B(L) := 16 q L / [(p+L)(p²+pL+4q)].

Indeed G increases with T and at T=q with W fixed decreases in j. Use `j≤min(W,p)` and that `z/[(p+z)(p²+pz+4q)]` increases up to `z=√(p²+4q)`. For `j>p` we have `X≥(p+1)/2`, hence `G≥4/(p+1)`.

**Terminal theorem.** Put `t=min{n>0: χ(n)=−1, n≡2 mod 3}`. This is q if q is 2 mod 3; otherwise it is either a prime below 2q or 2q (take 2q as candidate, and any negative below 2q must be prime). The unique absolute minimum is

    d=1, j=3, X=(p+3)/4, Y=(pX+t)/3, T=t.

Indeed `t≤2q<p` since χ is symmetric and takes both signs. The displayed pair is admissible by the determinant identity. At this d,j, it has the least possible T by `T≡−pX≡2 mod 3`. All other d,j have `W≥7` (d=2,j=3 would require `8|p+3`). But

    16·6q/[(p+3)(p²+3p+8q)] < B(7) < 4/(p+1),

by `6(p+7)²<7(p+3)²` for p≥73 and `q<p/2`. This proves the theorem, including strictness: the last record is not a free choice.

**Payment versus full Type II failure.** This terminal record pays iff `q|X` when `q≡2 mod 3`, or `t|X` when `t<2q` in the other case (equivalently, t prime and `t|X`; X is odd). Even when it misses, *any* prime factor `r≡2 mod 3` of X supplies a Type II completion by the opposite divisor pair `1,r` modulo 3. Thus in the absence of Type II all prime factors of X are `1 mod 3`, hence positive under χ by `χ(r)=(−3/r)`. Then `(X,Y)=1` since it divides t and X is odd with no negative factors; a negative prime must instead divide Y. No assertion this prime is in the required class for a different determinant.

## 8. Alternative factorizations: force an entire consecutive record block

**Pointwise terminal-switch criterion.** At the terminal t of §7, suppose `j≡3 mod 4` divides `p²+4t`, `j≤√(p²+4t)`, and `t|X²` for `X=(p+j)/4`. This switch pays (see §9). Use its lift-one gap G. If `G<min(B(L),4/(p+1))` for some `L≤p`, it suffices for a paid **record** that no negative `s<t` has a divisor `k≡3 mod 4` of `p²+4s` in `[j,L)`. Indeed any blocker has determinant `s<t` by §2 and `d′k<L` by §7. Since s is then prime, `d′>1` would make `n′=1`, a payment. At `d′=1` the budget requires `k≥j`: otherwise `p²(j−k)≥4p²>4tk` makes `(p²+4s)/k>(p²+4t)/j`. Here `j<p` follows from §7 and the strict gap hypothesis. Thus if the switch is blocked, every strict improvement pays, including a prefix minimum. This criterion does not assume the terminal record pays, or that its switch can be made early.

**Theorem (relative to §3 inputs).** Any prescribed finite nonempty word in `paid,unpaid` occurs as consecutive strict all-d records, in order of increasing y, at infinitely many hard primes with q=73. The records in this block are all **different factorizations of the same determinant shell `T=2q`**, while the smaller T=q is attained. Their budgets are `≍p²/log p`. The same primes can have the long unpaid prefix and the late paid-record multiplicity of §3 (for fixed δ). One may instead expand each prescribed letter to a run of `≫_word log p / log log p` copies. This forces payments if requested in the word, not on arbitrary input p.

**Construction.** Use the sterile π in §3. Choose disjoint positive-length subintervals of `(1,6/5)` ordered from right to left, one per letter. In each interval scaled by H choose a prime L with

    L≡7 mod 8,    L≡u mod q,

where `u=−π mod q` for paid and u is a different nonsquare unit mod q for unpaid. For the expanded version choose `⌊c H/log H⌋` primes in each with c sufficiently small, by PNT in fixed progressions. Write S for all these primes and `M=lcm(1,…,10H)/∏_{L∈S} L`, H a large integer. Require

    p≡π mod 4M²,      p²≡−8q mod L for L in S.

The second conditions are soluble: `(−2q/L)=−(L/q)=1`. Independently impose the §3 congruences for the m further primes in `(10H,CH]`, increasing C if needed. All moduli are coprime (the primes in S exceed √(10H)). Linnik and PNT again give `log p≍H`, `log p≥(1−o(1))H`; the §3 prefix and multiplicity conclusions hold since `lcm(1,…,H)|M`. In particular T=q occurs. Every positive integer below 3q except q and 2q has positive character by the congruence at the small primes and reciprocity. As `q≡1 mod 3`, the **unique terminal record is unpaid at t=2q** by §7. Thus the entire prescribed block will come from alternative factorizations of the mandatory last record, not from a freely chosen unrelated shell.

**Exclusion of blockers and interlopers.** Each j=L gives the row `d=1,T=2q`, with X,Y as in §2 replacing q by 2q. Since `8|p+L`, X is even. It pays precisely when `q|X`, i.e. at the prescribed paid class. As L decreases the budget Y increases and G strictly decreases by §7. Every row with gap at most the largest marked gap has `W<10H`: that largest gap is at most `(12/5)·16 q H/p³`, below both `B(10H)` and `4/(p+1)` eventually. But T=q cannot occur there. Indeed j≤10H dividing `p²+4q` avoids q and all marked primes, hence `p≡1 mod j` and `j|293`, impossible since 293 is prime 1 mod 4 and j is 3 mod 4. Thus §2 proves strict records at **all** the selected L.

Any record with budget between the extreme marked budgets also has gap at most the largest marked gap, and

    y = (p²+pj+4T)/(4W) ≥ p²/(4W),    y ≤ (1+o(1))p²/(4H).

Hence `W≥(1−o(1))H`. If `T≥3q`, monotonicity in T with `j≤W<10H` gives `G≥(3−o(1))·16 q H/p³`, impossible. Thus `T=2q`. Now `W≤(6/5+o(1))H` by the lower bound on y from the marked budgets. If j contains no L in S it divides `1+8q=585` by the same congruence argument, and `d|T` makes W bounded. Otherwise W is a multiple of L>H, so `W=j=L, d=1`. This exhausts every lift and proves consecutiveness. In particular every marked pair also has a d=2 lift, but that has W=2L and occurs before the interval. ∎

Thus an arbitrary interior segment, even restricted to a single nonminimal determinant and requiring consecutive strict improvements, need not contain a payment. Conversely one may force a new payment immediately after any such miss pattern. The construction does not exclude other Type I or II solutions in the same windows, or prescribe first payment.

## 9. Switching from an unpaid record: genuine payments and adversarial tests

**Finite protection for an alternative.** At any negative T represented by an unpaid record, take any `j≡3 mod 4` dividing `p²+4T` up to its square root, keeping the p-free slot `X=(p+j)/4`. Whenever `X<p`, §5 gives the direct Type II alternative, which must miss at every j under full Type II failure. The Type I alternative `r|X², r≡−pX mod j` has `r≡T mod j` but may change T. In particular **r=T** pays at the same determinant. Here `T|X²` is equivalent to `T|XY`: if T divides either product the determinant equation forces every prime of T to divide both X,Y, and `jY=pX+T` with j then a unit mod T proves the equivalence. A direct completion suffices for ES; the stronger step is to force an actual record.

For **any** such same-T payment, lift one needs only check shells `s<T` by §2. For `T<p, T|X` one may try `d=T` as well (`T|Y`); the calculation of §4 applies *without* `T≤2q` or `y≤p/6` up to the conclusion `s<2T`. Hence there is a record proof inspecting just these smaller-than-2T nonresidue shells, regardless of p: enumerate `k|p²+4s` with `k≡3 mod 4, k≤√(p²+4s)`, actual pair `U=(p+k)/4,V=(p+(p²+4s)/k)/4` and `e|(U,V)`. A strict blocker needs

    dV ≤ eY,     seXY < TdUV.

All rows so obtained are admissible since `χ(s)=−1`; equality of the gaps does not erase the candidate. A different sufficient certificate is that every strict blocker pays: then a prefix minimum pays. The cutoff bounds the number of determinants, **not** the sizes of their factors.

**Unrestricted shell-switch attempt (EVIDENCE).** I tested both §5 alternatives at *all* smaller-factor labels of every unpaid record, including the original j. To stress this pivot I looked for primes missing both types at all small additive gaps and separately at the labels of early and late unpaid records. No counterexample to the full switch obtained. The following narrower failures and positive switches are exhaustive at the individual p shown. Shell counts deduplicate T; labels count `(T,j)` pairs. Source indices count all records from one in increasing budget, not just unpaid records.

|p|paid / all|unpaid shells|labels|all source indices with either exit|
|---:|---:|---:|---:|:---|
|2521|2/23|12|47|8|
|5209|4/22|10|35|2,4,14,16,18,20,22|
|242617369|27/83|26|290|37,42,47,49,51|

* At 2521 the only successful `(T,j)` is `(68,31)`, by Type II or `r=3509` in Type I. **No** shell of an unpaid record has any payment retaining its determinant, even outside the records.
* At 5209 the whole Type II test on these 35 labels fails. However `(11,1655)` pays at r=11 and gives a strict record by §2, while `(1106,27)` has a Type I exit with r=539. These are all the hits. This is not a failure of unrestricted Type II.
* At 242617369 the record list is single-engine for records 45–83. Opus independently swept records 1–44, repeated the two payment/blocker checks and recomputed exits on the author's entire list; at 2521 and 5209 the independent sweep and exits are complete (`REVIEW_RECORD_R1B_OPUS.md` §4). At 242617369 the first 36 and last 32 records give no exits **from unpaid sources**. Exactly `(T,j)=(146,2087391),(642,13430207)` give same-determinant payments. Each has a strictly better competitor at lift one (4 and 71 such rows respectively), but none at `d=T` by the `<2T` enumeration, so the latter lifts really pay on the record path. The other successful labels are `j=31,135,155` at `T=356` and `j=239` at `T=642`, all admitting Type II. This input is not hostile to direct payment in the initial prefix, only to the unpaid-source method.

**Replay.** `scripts/z102_record_all.cpp` uses the z99 §2 bound `p/(4d)<x≤⌊p/(2d)⌋+1` and first eligible y; no unbounded tail is discarded. It checks all pairs up to `B=min(2000,⌊p/2⌋)` at minimum d, and chooses z<B with signs opposite at z and B. For `x≤z`, any `4d>p/x+p/z` already has an eligible y≤B; for `x>z` the z99 upper bound gives `d≤p/(2(x−1))`. A dyadic cache skips a row only if an actual strictly smaller gap at an earlier budget already beats the unconstrained first y; increasing y increases the gap. A sorted map removes dominated rows with strict inequality only, as ties at fixed y and distinct x<p would force equal reduced denominators. In the three runs the asserted `n≤10¹¹, y≤p²` keep gap cross-products below `10¹¹ p³<2¹²⁷`; ordinary `jy` uses the first rounding or a checked n (j≤3p, each increment adds j). The Python script checks all printed rows, factors the actual shell numbers via sympy, and independently tests the indicated two lifted payments via the protection bound, not a second full record sweep.

```
(ulimit -v 900000; set -e
 timeout 14 g++ -O3 -Wall -Wextra -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all scripts/z102_record_all.cpp -o /tmp/z102_record_all_check
 timeout 60 uv run --offline --no-project --with sympy python -B scripts/z102_record_jump.py /tmp/z102_record_all_check)
```

**R1b decision.** No proof that the full path contains a payment, no hard prime refuting that method. On a given unpaid shell one really needs divisor classes of `p²+4T`, and under full Type II failure all its §5 Type II tests are unavailable. §8 forces genuine switches but by controlling both lower blockers and the actual prime factors, not by inspecting the pattern of preceding records. Next falsifier: use every unpaid source and allow a Type II exit at any switched slot or a *same-determinant* paid record there; test if these two alternatives alone can miss jointly, before trying an argument that does not change T. This would still leave direct Type I exits changing determinant. The screens in §6 apply; in particular §7 uses `p≡1 mod 8` to exclude W=6 and §8 uses the actual coefficient 4.

## 10. R1c: a path that skips programmed blocks

Keep a row only if its inverse slope `w=1/(yG)=x/n=X/T` exceeds **all** earlier-budget inverse slopes and is maximal at its budget. Call this a fresh maximum. Every one is a strict gap record: a competitor with no larger gap at smaller budget would have strictly larger inverse slope. Conversely one may filter the complete gap records by this running maximum. At fixed y the maximizing x (with least admissible d) is the same two-colour cyclic predecessor as in z99 §4. Every fresh maximum is primitive: g>1 would already have produced the same w at `(x/g,y/g,dg)`. In particular w is in lowest terms, of denominator n; a denominator ≤3 forces an actual paid record by §1.

The entire programmed interval of §8 is invisible to this path. One of the extra §3 primes `j₀>10H` produces a smaller-budget row at T=q with strictly larger `(p+j₀)/(4q)` than any of the marked rows of determinant 2q. This is a genuine cross-budget constraint; it does not yet force a low denominator. At each increase, if payment fails then `x>4w_old` by §1. The live question is whether some primitive maximum must actually satisfy `n|d`.

**Global cutoff and sparse final part (elementary).** For every row

    4T w² ≤ 2p w+1,          w=(pY/T+1)/(4Y−p).

The first follows from `(4X−p)²≤p²+4T`; the second uses `X(4Y−p)=pY+T`. Thus the **first** budget attaining or exceeding any threshold z>0 can be found just from shells `T≤p/(2z)+1/(4z²)`: try the §9 labels and use the largest possible d=`(X,Y)` on each (w unchanged), minimizing budget and breaking ties by maximal w. If attained, this returns a fresh maximum, not merely a candidate. Along this path a transition to a weakly larger d must strictly decrease T: Y increases, and the second formula strictly decreases with Y and with T.

Let `t₀` be the terminal t of §7. There is always a crossing of `w₀=(p+3)/(4t₀)`; starting from that crossing **all** fresh maxima satisfy `T<2t₀≤4q`, by the cutoff (`t₀<p`). Every such T is sr for `s∈{1,2,3}` and a negative prime r≥q. In particular T is squarefree. At a fresh maximum `T=dn` and `n|d` can therefore hold only with `n=1`, and the converse holds. In the unpaid case `n≥4` forces `r|n` and `d|s`. This proves a dichotomy on this entire final part:

* paid, `d=T` and `n=1`; or
* unpaid, `d≤3, n≥q, y>p/6`.

For each T,d at most one label can occur on this path: a larger j gives both larger w and earlier y. Thus under nonpayment there are at most two maxima per determinant on the final part. Even an unbounded same-shell block as in §8 cannot make this part arbitrarily long at fixed q. To force a fresh payment it suffices to attain `w₀` by `p/6`; no assumption that the first crossing is this early is justified.

**Another pointwise protection test, not requiring early crossing.** Suppose q is the only negative integer below 2q, take the largest `J≡3 mod 4` dividing `p²+4q` up to its square root, and let j be the largest label in (R) on this same smaller side, assuming such labels exist. If `J≤qj`, the primitive lift of j is itself a fresh maximum. Indeed `w=(p+j)/(4q)≥(p+3)/(4q)` restricts all competing rows to `T<2q` and hence `T=q`. Every unpaid such row must have lift one and budget at least `(p+(p²+4q)/J)/4`, strictly larger than the tested budget `(p+(p²+4q)/j)/(4q)`. No larger j pays by choice; smaller j cannot compete, and the same j has no larger lift since its two coordinates have gcd dividing q. Example: at 12601, `q=11`, the smaller labels are `3,15,27,135`, and only 27 pays. The primitive row `(287,133944,11,1)` is fresh even though its budget exceeds p, and the largest label alone misses.

**Joint falsifier and fresh-max tests (EVIDENCE).** I did not find a joint failure of the last §9 test. I screened especially primes with no early additive-gap exit, then rejected candidates by checking eligible endpoints and common T on exact initial and terminal portions, finally sweeping selected full paths. No completeness claim for this hunt. A near failure is 4129129: across all 50 records there is no T common to paid and unpaid rows, and of the 15 unpaid shells only `T=556` has a Type II exit, at `j=191, r=25` and its complement. Even here 7 of the 11 fresh maxima pay. Conversely at 51769 none of the 13 fresh maxima among 50 records has `n≤3`, but `(x,y,d,n)=(89,169,222,6)` pays and is the only fresh maximum to do so. So neither a blanket small-determinant lemma nor the §8 word obstruction decides this path.

In the original z99 panel of 506923 hard primes through 300M, every prime also has a *paid fresh maximum*. Largest first budget 137083, at 138726361 (first such maximum is record 39, `x=30938,d=1374,n=3`). This different test is stricter than z99, not a census extension or a proposed bound. `scripts/z102_record_anchors.cpp` uses the z99 §4 ordered predecessor (before `y=p`, same gap at fixed y impossible), retaining strict increases of `x/n` even if other intervening records pay. The 250000 limit is a loud-failure search cutoff only. At `x,y≤250000`, `d≤p`, `4dxy<8·10¹⁹` alone is not a signed-64 guarantee, but by construction `4dxy≤p(x+y)+4xy<2·10¹⁴`; slope comparisons use signed 128. Panel: one engine. The four named inputs use the full §9 route (in addition to the panel's prefix check); no independent lab replay of this section.

```
(ulimit -v 900000; set -e
 timeout 14 g++ -O3 -std=c++17 -Wall -fsanitize=undefined -fno-sanitize-recover=all scripts/z102_record_anchors.cpp -o /tmp/z102_record_anchors
 timeout 65 /tmp/z102_record_anchors
 # after compiling /tmp/z102_record_all_check as in §9
 timeout 65 uv run --offline --no-project --with sympy python -B scripts/z102_record_path.py /tmp/z102_record_all_check)
```

**Bridge and pivot.** A paid fresh maximum gives an actual all-lifts record, hence Type I. A label with just a Type II exit would solve ordinary ES without proving the path claim. Even the fresh path is not a proof: it remains to force `n|d` at some step, with the tied divisor constraints of §§2,9 still present. Next pivot: at successive threshold crossings, test if all unpaid steps can avoid a Type II exit and the competing smaller-budget paid labels simultaneously, especially where T leaves the sparse range in reverse. §6 screens continue to apply.
