## §0
Result: The normalized excess `y²G−1` of the best early paid fresh maximum has order `1/log p` in prime probability (§21); the path can have long consecutive unpaid and paid runs meeting at the first payment (§§11–13). Label: PROVED (§10 elementary; families relative to §3 inputs and, for the longest runs, Weil and the linear sieve in §12); CERTIFIED (1129/2521 record data and 42401209 shells, Python plus Opus C++ sweep and independent sympy shell check); PROVED (§§15,17 elementary; §16 relative to Burgess; §§18–21 relative to Bombieri–Vinogradov, Mertens, Brun–Titchmarsh and PNT in fixed progressions, and the Lovász local lemma for the comparison in §20); CERTIFIED (29761, §17); EVIDENCE (other finite examples and §10 panel, independent coverage as stated)
Scope: Hard primes as in `notes/z99/RECORDS.md`. The counterexamples concern two determinant shells and the inverse-trigger band with its own Type II exits, not the unrestricted method. §§11–13 force the first payment on a constructed family with bounded-range Type II exclusion only. §§18–21 are exceptional-set and quantile statements, not general forcing or a proof of ES.
Review: cross-model §§1–6 at `4b11a14e1`, Opus `data/z102/xreview/REVIEW_RECORD_OPUS.md` (`85195e9ea`, accepts); Opus §§7–9 at `a25971a3a` (`data/z102/xreview/REVIEW_RECORD_R1B_OPUS.md`, `6a75e7d89`, accepts, partial finite coverage below); Opus §10 at `84c3affe9` (`data/z102/xreview/REVIEW_RECORD_R1C_OPUS.md`, `3dc713b74`, accepts); Opus §§11–14 at `b06b31cb2` (`data/z102/xreview/REVIEW_RECORD_R2_OPUS.md`, `2c562e84e`, accepts); Opus §§15–17 at `5cd31548e` (`data/z102/xreview/REVIEW_RECORD_R2B_OPUS.md`, `d41c33c9a`, accepts); Opus §§18–21 at `5b5fd874a` (`data/z102/xreview/REVIEW_RECORD_R2C_OPUS.md`, `16b9675a6`, and `data/z102/xreview/REVIEW_RECORD_QUANTILE_OPUS2.md`, `e8a6dba30`, independent audits, both accept).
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

The entire programmed interval of §8 is invisible to this path. Its d=1 rows are not even primitive since both coordinates are even. The following comparison also excludes their d=2 lifts. One of the extra §3 primes `j₀>10H` produces a paid smaller-budget record at T=q with strictly larger `(p+j₀)/(4q)` than any of the marked rows of determinant 2q. This is a genuine cross-budget constraint; it does not yet force a low denominator. At each increase, if payment fails then `x>4w_old` by §1. The live question is whether some primitive maximum must actually satisfy `n|d`.

**Global cutoff and sparse final part (elementary).** For every row

    4T w² ≤ 2p w+1,          w=(pY/T+1)/(4Y−p).

The first follows from `(4X−p)²≤p²+4T`; the second uses `X(4Y−p)=pY+T`. Thus the **first** budget attaining or exceeding any threshold z>0 can be found just from shells `T≤p/(2z)+1/(4z²)`: try the §9 labels and use the largest possible d=`(X,Y)` on each (w unchanged), minimizing budget and breaking ties by maximal w. If attained, this returns a fresh maximum, not merely a candidate. Along this path a transition to a weakly larger d must strictly decrease T: Y increases, and the second formula strictly decreases with Y and with T.

Let `t₀` be the terminal t of §7. There is always a crossing of `w₀=(p+3)/(4t₀)`; starting from that crossing **all** fresh maxima satisfy `T<2t₀≤4q`, by the cutoff (`t₀<p`). Every such T is sr for `s∈{1,2,3}` and a negative prime r≥q. In particular T is squarefree. At a fresh maximum `T=dn` and `n|d` can therefore hold only with `n=1`, and the converse holds. In the unpaid case `n≥4` forces `r|n` and `d|s`. This proves a dichotomy on this entire final part:

* paid, `d=T` and `n=1`; or
* unpaid, `d≤3, n≥q, y>p/6`.

For each T,d at most one label can occur on this path: a larger j gives both larger w and earlier y. Thus under nonpayment there are at most two maxima per determinant on the final part. Even an unbounded same-shell block as in §8 cannot make this part arbitrarily long at fixed q. To force a fresh payment it suffices to attain `w₀` by `p/6`; no assumption that the first crossing is this early is justified.

**Another pointwise protection test, not requiring early crossing.** Suppose q is the only negative integer below 2q, take the largest `J≡3 mod 4` dividing `p²+4q` up to its square root, and let j be the largest label in (R) on this same smaller side, assuming such labels exist. If `J≤qj`, the primitive lift of j is itself a fresh maximum. Indeed `w=(p+j)/(4q)≥(p+3)/(4q)` restricts all competing rows to `T<2q` and hence `T=q`. Every unpaid such row must have lift one and budget at least `(p+(p²+4q)/J)/4`, strictly larger than the tested budget `(p+(p²+4q)/j)/(4q)`. No larger j pays by choice; smaller j cannot compete, and the same j has no larger lift since its two coordinates have gcd dividing q. Example: at 12601, `q=11`, the smaller labels are `3,15,27,135`, and only 27 pays. The primitive row `(287,133944,11,1)` is fresh even though its budget exceeds p, and the largest label alone misses.

**Joint falsifier and fresh-max tests (EVIDENCE).** I did not find a joint failure of the last §9 test. I screened especially primes with no early additive-gap exit, then rejected candidates by checking eligible endpoints and common T on exact initial and terminal portions, finally sweeping selected full paths. No completeness claim for this hunt. A near failure is 4129129: across all 50 records there is no T common to paid and unpaid rows, and of the 15 unpaid shells only `T=556` has a Type II exit, at `j=191, r=25` and its complement. Even here 7 of the 11 fresh maxima pay. Conversely at 51769 none of the 13 fresh maxima among 50 records has `n≤3`, but `(x,y,d,n)=(89,169,222,6)` pays and is the only fresh maximum to do so. So neither a blanket small-determinant lemma nor the §8 word obstruction decides this path.

In the original z99 panel of 506923 hard primes through 300M, every prime also has a *paid fresh maximum*. Largest first budget 137083, at 138726361 (first such maximum is record 39, `x=30938,d=1374,n=3`). This different test is stricter than z99, not a census extension or a proposed bound. `scripts/z102_record_anchors.cpp` uses the z99 §4 ordered predecessor (before `y=p`, same gap at fixed y impossible), retaining strict increases of `x/n` even if other intervening records pay. The 250000 limit is a loud-failure search cutoff only. At `x,y≤250000`, `d≤p`, `4dxy<8·10¹⁹` alone is not a signed-64 guarantee, but by construction `4dxy≤p(x+y)+4xy<2·10¹⁴`; slope comparisons use signed 128. Panel: author's predecessor engine plus Opus independent predecessor over the full range (prime-by-prime first budgets agree), independent brute force at 75,729 primes below 40M and the peak. The four named inputs use the full §9 route; for independent partial sweeps and the limits on complete-path coverage see `REVIEW_RECORD_R1C_OPUS.md` §§2–4,7.

```
(ulimit -v 900000; set -e
 timeout 14 g++ -O3 -std=c++17 -Wall -fsanitize=undefined -fno-sanitize-recover=all scripts/z102_record_anchors.cpp -o /tmp/z102_record_anchors
 timeout 65 /tmp/z102_record_anchors
 # after compiling /tmp/z102_record_all_check as in §9
 timeout 65 uv run --offline --no-project --with sympy python -B scripts/z102_record_path.py /tmp/z102_record_all_check)
```

**Bridge and pivot.** A paid fresh maximum gives an actual all-lifts record, hence Type I. A label with just a Type II exit would solve ordinary ES without proving the path claim. Even the fresh path is not a proof: it remains to force `n|d` at some step, with the tied divisor constraints of §§2,9 still present. Next pivot: at successive threshold crossings, test if all unpaid steps can avoid a Type II exit and the competing smaller-budget paid labels simultaneously, especially where T leaves the sparse range in reverse. §6 screens continue to apply.

## 11. Forcing the **first** payment, after a long unpaid fresh climb (R2a)

**Theorem.** For infinitely many primes `p≡1 mod 840` of least nonresidue 73, there are `≫log p/log log p` consecutive unpaid fresh maxima **immediately followed** by `≫log p/log log p` consecutive paid fresh maxima. The change is the **first payment at any budget**, even allowing nonrecords and ties. Both runs occur at `y≍log p`. Throughout this prefix, even through the end of the paid run, there are **no Type II solutions with both reduced endpoints in the budget**. This last assertion is not full Type II failure; precise meaning below. The rows are consecutive in the ordinary all-d gap records as well. Inputs: §3 (including Linnik and fixed-progression PNT), Weil's classical Kloosterman bound and the upper-bound linear sieve (§12; elementary cost in run length if omitting the latter two). §13 gives a larger Type II exclusion with shorter runs.

**Construction.** Use large integer H and budget `Y=2.01H`. Select two lists of pairs of primes in the following open intervals scaled by H. In each list both coordinates increase strictly, and all primes across both lists are distinct.

|list|first prime|second prime|row `(x,y)`|n|
|---|---|---|---|---:|
|U|`a∈(1.81,1.82), a≡1 (16)`|`b∈(1.85,1.87), b≡3 (16)`|`(a,b)`|4|
|P|`r∈(1,1.005), r≡1 (4)`|`c∈(1.95,1.96), c≡5 (8)`|`(c,2r)`|1|

Write S=x+y on a row. At each of its two primes u prescribe `p S≡−n mod u`. These classes are units, because u divides just one coordinate of the row and is odd. Elsewhere require `p≡π mod 4M²` with the sterile π of §3, `M=lcm(1,…,⌊Y⌋)` divided by the product of **all selected primes**. Here the common budget means `y≤Y=2.01H` for Type I and `max(A,B)≤Y` in the Type II convention of §12. Each selected prime exceeds √Y. Linnik gives `log p≪H` and `log p≫H` follows as in §3 since M contains `lcm(1,…,H)`. Thus p is hard with q=73. The list selection in §12 ensures the extra Type II assertion; all the Type I and path assertions apply to **any** such increasing lists.

The prescribed rows have positive integral `d=(pS+n)/(4xy)<p`. On U, `S≡4 mod 16`, so `d=(pS/4+1)/(ab)≡2 mod 4`; the row does not pay. It has opposite signs by reciprocity: `χ(ab)=(−4/a)(−4/b)(b/a)(a/b)=−1`. On P, `S≡7 mod 8` and the row pays with opposite signs by z99 §1. These are actual pairs before taking any minimum.

**No accidental payments.** Any payment with larger coordinate ≤Y gives coprime reduced coordinates `A<B≤Y` and `e≡3 mod 4` with `4AB|pe+1, e|A+B`, by z99 §1. They cannot both avoid the selected primes, for then `4AB|4M²` and the sterile-point contradiction of z99 §3 applies verbatim. If a selected U prime u occurs then `e≡S/4 mod u`. Here `S/4≡1 mod 4`; the least positive representative satisfying both congruences is `S/4+2u>4.02H`, exceeding `A+B`. If a selected P prime u occurs then `e≡S mod 4u`. As `3.95H<S<3.97H`, `4u>4H`, `e≤4.02H`, this forces `e=S`, and hence `A+B=S`. The endpoint containing u can only be c, r or 2r; r would require `c+r>Y` as partner. Thus the endpoints are exactly c and 2r. There is no room for an additional common factor in the budget; the primitive charge `(A+B)/e=1` fixes d. This proves the claimed first-payment assertion.

**No interfering maxima.** Consider any row in the budget with `w>1.81H/4` **or** `G≤4/(1.81·1.85·H²)`. In either case `n≤4` by `x<y≤Y` and `4·2.01²<5·1.81·1.85`. For `n≤3` it pays by §1. For `n=4` it is primitive (otherwise it pays by §1, impossible since the only payments have n=1), both coordinates odd, their sum divisible by 4, and both in `(1.65H,2.01H]` since `1.81·1.85>1.65·2.01`. If neither coordinate contains a selected prime then p acts as 1 on each prime power other than powers of 73. At least one coordinate avoids 73. If it is x, then `x|y+4`, impossible in this range. If it is y, then `y|x+4`, forcing `y=x+4`, inconsistent with `4|x+y` for odd x. If a U prime occurs it is itself an endpoint and the other endpoint must be the prescribed partner modulo it, hence exactly that partner by interval length. The only possible selected P prime in an odd endpoint is c. Its partner would be `4S≡8r mod c`, but `8r−3c>2.01H` and `8r−4c<1.65H`. This exhausts the possibilities. The rows passing either threshold are therefore exactly U and then P; all increase strictly in both y and `w=x/n`, hence decrease strictly in G. This proves consecutiveness in both paths. ∎

## 12. Suppress every Type II test with both reduced endpoints ≤Y

At an actual Type II slot `X` use the coprime endpoint form

    X=DAB,    k=4X−p>0,    k | A+B,    (A,B)=1.

Indeed `k/X=1/M′+1/N′` with the p-slots `pM′,pN′`; removing `gcd(M′,N′)` gives the coprime pair A,B and `AB|X`, `k|A+B` by `gcd(X,k)=1`. Conversely `A+B=fk` gives `(DAB,pDAf,pDBf)`. At `A,B≤Y` this asks for `k|A+B, 4AB|p+k`. If both avoid the selected primes, this is again a polynomial triple on a primitive progression through π, impossible.

If A contains a selected prime u, then `A=u` or `2u` and its requirement is

    k S≡n mod u,      1≤k≤2Y.

For fixed u this determines the partner prime of u modulo u from k (since `S≡λ·partner mod u` with `λ=1` or 2), hence at most one partner in its specified interval. If B contains no selected prime, write `B=73^v B₀` so `B₀|k+1`. For `k>√H` we have `f=(A+B)/k≪√H` and `B₀|A+f`. For fixed A this gives at most `H^{1/2+o(1)}` possibilities for B and k by the elementary divisor bound and O(log H) choices of v. Smaller k give at most √H further possibilities. Remove these forbidden partners on both sides of each grid. These exclusions range over all B satisfying the indicated necessary conditions, even primes that might later be discarded from a grid. Likewise build conflicts for every possible surviving simultaneous choice; discarding cells cannot introduce a new allowed conflict.

Both endpoints cannot use the same prime. If they use the two primes of **one** chosen pair u,v, then `uv|S(A+B)−nf`. For U this would require `ab|(b−a)²−4f`, strictly between zero and ab for large H. For P, either `A+B=S` or `A+B=r+c`. In the first case `S²−8rc=(2r−c)²` lies between a fixed positive multiple of H² and `rc`; in the second `(r+c)S/(rc)=3+c/r+2r/c` lies strictly between 5 and 6 bounded away from both. Subtracting `f=O(H)` cannot give a multiple of rc.

For two **different** pairs, first also exclude partners yielding any `k≤ηH` in the displayed congruence, for small fixed η>0. The cost per u is `O(ηH/log H)+o(H/log H)`, uniformly with absolute implied constant. Indeed for any positive `d≤H^{1/8}`, the number of prospective partners `v∈I` (the partner interval, without the AP condition), `d|v`, with `kλv≡n mod u, 1≤k≤ηH`, is

    |I| ηH/(ud) + O(H^{1/2} log² H).

Complete the indicator of each interval (for v/d and k) modulo the prime u; the zero frequencies give the main term up to O(1), the other complete inverse sums are bounded by `2√u` by Weil (one nonzero frequency gives −1), and the normalized absolute Fourier sums of intervals are `O(log u)` by geometric summation. The dimension-one upper linear sieve at level `H^{1/8}`, sieving primes below `H^{1/32}`, has local densities `1/ℓ`, product `≪1/log H` by Mertens and total remainder `O(H^{5/8} log² H)`. All prime partners survive this sieving. This gives the stated cost.

Take η sufficiently small using PNT in the fixed APs. Each remaining bipartite grid has `≫(H/log H)²` cells, so some diagonal in the ordered prime indices (constant index difference) gives `≫H/log H` pairs increasing on both sides, with no repeated prime. On the two resulting lists put a conflict between any two pairs that could supply a Type II test together. Degree is bounded: fix one pair and A, then k is fixed modulo u with `k≤2Y`, hence O(1) choices. Now `f≤2Y/(ηH)=O_η(1)`, so `B=fk−A` has only boundedly many possibilities and identifies at most one other pair per possible selected prime divisor of B. Greedily choose a sufficiently small positive proportion of the U list, removing neighbors, then do likewise from the still positive proportion of P. This yields the desired compatible lists. Without Weil and the sieve step one may instead exclude `k≤cH/log H` by trivial counting; degree becomes `O(log H)`, allowing `≫H/log² H` pairs of each kind. ∎

## 13. Nearly quadratic Type II exclusion (relative to §3 inputs only)

**Variant.** Fix `0<ε<1` and put `L=H^{2−ε}`. Use the same height budget Y for the Type I construction; forbid Type II with **both** coprime endpoints up to L. One can retain `≫H^{1/3}` consecutive rows of each kind. Thus if F is the very first payment budget, there are `≫F^{1/3}` fresh misses immediately before it, and Type II has no reduced pair with maximum endpoint `≤c_ε F^{2−ε}`. Here `F≍H≍(log p)^{1/(2−ε)}`, so each run has length `≫(log p)^{1/(3(2−ε))}`. This comparison concerns reduced endpoints, not the additive gap `4X−p` or the size of the actual first slot.

Use L instead of Y in M. Since every selected prime exceeds √L, each is removed once; the omitted primes cost `O(H)` in log modulus by Chebyshev, so PNT and Linnik give `log p≍L`. The proof for Type I through Y is unchanged. As in §12, a prospective Type II solution must use at least one selected prime u. Write `A=m u`, so `m≤L/H<H`. Neither endpoint can contain a product of two selected primes, even with repetition. Separate powers of 73 by `m=Q m₀`, with Q a power of 73 and `73∤m₀`. Write `B=Q′b₀` if B uses no selected prime, or `B=Q′ b₀ v` if it uses the selected prime v, again with `73∤b₀` and Q′ a power of 73. Both powers may be 1.

**Count the two multipliers together.** Since `p≡1 mod m₀ b₀` by coprimality of the endpoints and the unedited congruences, `k+1=m₀ b₀ h` for some positive integer h. Thus

    m₀ b₀ f h = f(k+1) = A+B+f ≤ 4L.

There are only `L^{1+o(1)}` tuples `(m₀,b₀,f,h,Q,Q′)` by the divisor bound and O(log L) choices for each power. A tuple fixes k. Throughout, the orientation and the type of either selected prime in the grids cost only constantly many choices.

* If B uses no selected prime, `m u=fk−Q′ b₀` determines u. Its partner is then unique if any, since `k S≡n mod u` and the partner interval is shorter than u, exactly as in §12.
* If B uses the partner v of u, write `m′=Q′ b₀`, so `m u+m′v=fk`. Now `kλ v≡n mod u` gives `u | λ f k²−n m′`. This integer is positive (`f k²≥m′ v>4m′`) and polynomially bounded in L. Thus each tuple has `L^{o(1)}` possible u, with v then determined. Remove all cells in these two cases, at cost `L^{1+o(1)}=o(H²/log² H)`.
* If B uses a prime v from a **different** cell, allow all O(H) possible u per tuple. Again `m u+m′ v=fk` determines v. Now `k S≡n mod u` and the other cell's `k S′≡n′ mod v` determine both partners, so there are at most `H L^{1+o(1)}` conflicting pairs of cells. Delete cells of degree above `H^{1−ε/2}`; this loses at most `H^{2−ε/2+o(1)}` further cells. No average over the eventual p is being used.

Partition each side of each grid in order into `K=⌊H^{1/3}⌋` blocks with counts differing by at most one. After the deletions `1−o(1)` of the cells remain. Consequently `1−o(1)` of the block pairs still contain at least half their cells. Along some diagonal in the block indices there are `≫K` such block pairs, each containing `≫H^{4/3}/log² H` good cells. From these block pairs on both grids choose one cell each in succession. Ordered disjoint blocks already give increasing coordinates; previous choices exclude `O(K H^{1−ε/2})=o(H^{4/3}/log² H)` cells at each step. This gives both lists. ∎

## 14. Two inverse digits along the path

For each p-unit u let `Z_u` be the positive inverse of `−p mod 4u` below 4u. At a fresh maximum form

    m=(n Z_y−x)/y,      l=(n Z_x−y)/x.

These are integers, both 1 mod 4, since `n Z_y≡x+y mod 4y` and symmetrically. In particular `1≤m<4n` by `x<y`; l can be negative. Also `ml≡1 mod 4n`: eliminating y gives `n(Z_y−m Z_x)=x(1−ml)`, and `Z_y−m Z_x≡0 mod 4` since both inverses are 3 mod 4. Use `(x,n)=1` and x odd, or the symmetric argument if y is odd. The exact test at these primitive rows is

    m=1  ⇔  n|d.

Indeed if `n|d` then `Z=(x+y)/n` is an integer with `pZ+1=4(d/n)xy` and `0<Z<4y`, hence `Z=Z_y`. Conversely `m=1` gives `pZ_y+1=4dxy/n`, so `n|dx` and `n|d`. In particular a fresh increase to `w≥Z_y/6` forces payment, since `Z_y/w=1+m y/x>1+m`. More generally if `Z_y≤6w_old` then **any** fresh increase at y pays. This is a pointwise trade against the previous maximum, not a proof of an increase at any such y.

On the entire U run, `Z_y=S/4+2y, Z_x=S/4+2x`, since `p S/4+1=dxy`, `d≡2 mod 4`, x,y odd and comparable. Hence **both digits are 9 throughout**. On the P run both equal 1 by the same height bounds. Thus even a fixed pair of nonpaying inverse digits can persist arbitrarily long before the first payment, in the presence of the §13 Type II exclusions.

**Checkpoint.** The forced strict maxima in §11 use the jump from n=4 to n=1, not a local inference from preceding misses. Full Type II failure would imply all the endpoint exclusions here, but the reverse does not follow. The primes are selected by simultaneous congruences, not arbitrary, so B1/B2 remain; the F1–F4 distinctions of §6 apply (in particular the constructive signs use the two odd residues mod 4 and the n=1 congruence uses 8). One still needs an actual charged pair for a prescribed p. A next pivot is to try to force an increase *at a budget with small inverse relative to the preceding maximum* or use those skipped budgets for a direct Type II exit. A bound depending only on q on the number of successive n=4 steps is refuted here.

## 15. Which skipped budgets could force anything? (R2b)

Write `W(h)` for the largest inverse slope at budget ≤h, zero on the empty prefix. Fix a p-unit y, put `W=W(y−1)`, `z=Z_y`, and `B=(p z+1)/(4y)`; B is the representative in `[1,p)` of `(4y)⁻¹ mod p`. At an increase, §14 gives `w=z/(1+m y/x)<z/2`. Thus **no** increase is possible if `z≤2W`. At the remaining budgets in the proposed trigger `z≤6W`, we have the exact rule

    2W < z ≤ 6W:     increase iff some x|B has yW/(z−W) < x < y and z|x+y.       (S)

Indeed every such increase pays with m=1, so `x+y=nz`, `dx=nB` and `x|B` by primitivity. Conversely set `n=(x+y)/z`, `d=nB/x`. Then `4dxy−p(x+y)=n` and `n z=x+y≤xy+1≤By+1=(pz+5)/4`, so `n<p`. Consequently `p∤d` and the integer payment implies opposite signs by z99 §1. It beats W; any maximizing row at y then pays, too.

In fact put `E=B/x`. Then `4Exy=pz+1`, so `χ(E)=χ(xy)=−1`. Thus **every candidate in (S)** must satisfy

    B/y < E < B(z−W)/(Wy) ≤ 5B/y,    E|B,    χ(E)=−1.

This prescribes a divisor interval before testing `z|x+y`. In particular the entire region `y≥5B/q` is **automatically skipped**. This is a geometric loss, not lack of accurate data on W. A rise also requires `j=4dx−p>p/5`, since `jy=px+n` and `x>y/5`. Thus it is impossible to activate a large supply of late unbalanced payments via this narrow trigger. The Type II exit tested here uses the actual slot `U=(p+z)/4` when z<p: as in §5 it requires opposite divisors `u,v` with `uv|U` and `z|u+v`. A hit gives ordinary ES, not a payment certificate on the record path.

## 16. Long runs of skipped inverse labels at every large p

**Theorem (relative to Burgess's character bound on intervals of length ≥p^{1/4+δ} for fixed δ>0, prime modulus).** Fix `0<ε<1/4`, `K=p^{1/4−ε}`. For all sufficiently large hard p and **every** `1≤B≤K`, there is an h with `4K≤h<p/q+1/p` such that **every**

    h < z ≤ 3h,    p z ≡ −1 mod 4B

occurs in (S) at `y=(p z+1)/(4B)` and is skipped. All these y are before the unique terminal record. This gives `≫K log K` distinct skipped budgets. For `B=1` it includes a whole interval of levels `3 mod 4`, not just sparse samples. It does not force any of their divisor tests.

*Acquire inverse slope without assuming a payment.* Put `D=p^{1/4−ε/2}`. There is an **even** m in `(√(p+1)−p^{1/4+ε/2},√(p+1))` with opposite signs at m−1 and m+1. Otherwise all the consecutive odd numbers in this range have constant sign. Removing the common step 2 modulo p gives a constant sign on a translated interval of length `≫p^{1/4+ε/2}`, impossible by Burgess. Use

    x=(p+1−m)/2,    y=(p+1+m)/2,    d=1,    n=p+1−m².

Here `χ(n)=χ((m−1)(m+1))=−1` and `0<n≪p^{3/4+ε/2}`, so `W(p−1)≫D`. Under full Type II failure this particular pair cannot pay: payment would require `n|xy`, hence every prime factor of n divides `p+1=x+y`. But any prime `r≡3 mod 4` dividing p+1 gives (★) with `u=1, C=(r+1)/4, B′=(p+1)/r`. All remaining prime factors of p+1 have positive character at p by reciprocity and the supplement, contradicting `χ(n)=−1`. This uses a pair to control a threshold, not a claim that the pair itself is a record.

*Last crossing on a progression.* Among positive z in the progression let h be the **last** satisfying `z≤2W(y−1)`. It exists: a z between `4K` and `8K` has `y≥p` and works by the preceding estimate. Also `2W≤(p+√(p²+4q))/(2q)<p/q+1/p` by §10. Thus at every specified later z the strict lower inequality in (S) holds by choice of h, and the upper one holds by monotonicity from h. Indeed `Z_y=z` since `4By=pz+1` and `B<p`. All have `y≥p>5B`, so no increases. As `q≥11`, even `y≤(3ph+1)/4` lies below the terminal budget in §7. Each progression contributes `⌊2h/(4B)⌋≫K/B` budgets, and y determines B uniquely. ∎

Thus any proof forcing Type II at a level `z≡3 mod 4` in the interval `(h,3h]` for B=1 would suffice. These are genuine levels passed over by the running maximum, not merely a list of residues. But there is no implication from length alone: one needs opposite divisors inside the **individual** inventories `(p+z)/4`.

## 17. First activation versus all skipped slots

**Restriction on a first fresh payment.** Suppose a paid fresh maximum uses (S), and its unpaid predecessor in the fresh path is `(u,v,D,N)` in the `(x,y,d,n)` convention. There is a predecessor since W>0. Necessarily

    4 ≤ N < 6ny/(x+y) < 5n,        1 < w/W ≤ 6x/(x+y) < 3.

Indeed `W=u/N`, `z=(x+y)/n≤6W`, `u<v<y`, and the predecessor is unpaid. In particular with `n=1` it must immediately follow `N=4`, and `2x<y<5x`, `u/v>4/5`, `w/W<2`: use `u≥2(x+y)/3` and `x>y/5`. The first paid row of §11 is outside (S), not a trigger proof. A strategy relying on a large jump to activate (S) has the direction backwards.

**Joint failure at 29761 (CERTIFIED, author replay below plus Opus independent fresh sweep with cutoff and divisor criterion for Type II, `REVIEW_RECORD_R2B_OPUS.md` §4).** Consider the proposal: somewhere at `2W<Z_y≤6W`, either a fresh rise occurs (automatically paid), or a skipped y gives Type II at **its inverse label** `Z_y` as additive gap. This fails even testing all budgets with no upper bound. At this prime the complete fresh list `(y,w)` is

    (11,1/16) (13,11/164) (14,11/103) (17,13/10) (25,11/4)
    (185,54) (257,126) (7649,742) (22780,11049/11).

There are 8969 budgets in the band, giving 1130 different z. None increases w, and none of these z gives a Type II solution at `(p+z)/4`. The necessary interval for negative E in §15 gives 29 offers counting `(y,E)` before the class condition, 20 even with `x+y≥z`; none has `z|x+y`. This is not a failure of fresh payment: `(x,y,d,n)=(13,17,1010,10)` at z=3 pays by `10|1010` but overshoots the band (`W=11/103`). Nor does it rule out an ES exit at other slots or at `z≤2W`. For example, additive gap 7 has a Type II hit at `U=7442` using `2·61|U` and `7|2+61`. It is outside all 1130 labels of this band.

**Replay.** Use the §9 C++ engine and `scripts/z102_record_skip.py`. From the fresh list one only needs `z≤⌊6 max w⌋=6026`, and for each `z≡3 mod 4` enumerate all `y|(p z+1)/4` with `4y>z`. These are exactly the budgets with `Z_y=z`: p does not divide the inventory. Test (S) using divisors of B and the necessary sign; independently of the Type I test, enumerate `u,v` with `uv|U` at each proposed Type II level (all z<p here). No extension in p.

```
(ulimit -v 900000; timeout 14 uv run --offline --no-project --with sympy python -B scripts/z102_record_skip.py /tmp/z102_record_all_check)
```

**What a no-payment path must do at overshoots (elementary).** Call a pair `x<y` balanced here if `y<5x`. In contrast to (S), when `Z_y=z>6W(y−1)` **any** divisor `x|B` in `(y/5,y)` with `z|x+y` forces a paid fresh maximum. Indeed the construction in §15 gives `w>z/6>W(y−1)`, and any fresh maximum reaching that weight has `m=1` by §14. This is not a criterion for unbalanced payments, which can occur, for instance the only paid fresh rows at 1801 have `(x,y)=(5,114),(44,587)`.

More generally suppose there is no paid fresh maximum. For **every** `z≡3 mod 4` and `x<y<5x` with `xy|(pz+1)/4, z|x+y`, the first crossing of `w≥z/6` must be at **strictly smaller** budget v than y and have `Z_v>z`. Here `z=(x+y)/n<4y` assures `Z_y=z`; the pair itself would exceed z/6 and a first crossing at y could not be unpaid. Thus the absence forces an ascent in labels against a descent in budgets, not merely a missed congruence at the given y. Starting from any such balanced pair one cannot continue finding balanced pairs of the new label with budget ≤v indefinitely. The missing step is to force an initial balanced pair and prevent the ascent from stopping (or get a Type II exit when it stops). Neither is established.

**Decision.** The full path assertion is open. §§15–17 isolate a loss: the inverse-trigger interval exists at every sufficiently large p, but has a provably long part that cannot give a fresh hit; even adding Type II at every skipped label in that interval fails at a hard prime. Full Type II failure remains stronger than this hypothesis. The §6 screens apply, with no transfer in the numerator (in particular the least nonzero excess in the digit is 4), no averaging over p and no inference to divisibility from character cancellation. A next test must see the **overshoots** `Z_y>6W` where the first payment can live, not merely the list of skips.

## 18. Global attack by balanced determinant-one pairs (R2c)

**Deterministic bridge.** Suppose `L≤x<y≤1.3L<p` and

    p(x+y) ≡ −1 mod 4xy.                                              (B)

Then there is a paid fresh maximum **inside `[L,1.3L]`**, with `n=1`, regardless of all earlier maxima. Indeed (B) gives a positive integral `d=(p(x+y)+1)/(4xy)`, a p-unit by reduction, with charge one and opposite signs. At the first crossing of inverse slope x (at latest y) the maximizing row has `x′/n′≥x`, `x′<y′≤1.3L`, hence `n′=1, x′≥L`. Its inverse label is `x′+y′`, and `(y′)² G′=y′/x′≤y/x`. This does not require the triggering pair itself to be fresh. It protects large jumps: in particular, if this is the first paid fresh maximum it must overshoot the band by §17.

**Theorem (relative to Bombieri–Vinogradov).** There are absolute `c,c′>0` such that in **any interval of N consecutive integers** (N sufficiently large), except for `O(N exp(−c√log N))` integers, every hard prime p has `≥c′√log N` distinct paid fresh maxima with `n=1`, at budgets `≤exp(√log N)`. More generally, let `K≥1` be integral with `σ=√((log N)/K)≥σ₀` for a sufficiently large absolute constant σ₀. In any progression of N terms with positive step `Q≤exp(exp(c Kσ))`, except for `O(N exp(−cσ))` indices, every hard prime p has `≥c′σ` distinct paid fresh maxima with

    n=1,     y²G=y/x≤1+0.3/K,     y≤exp(Kσ).

The step may also be arbitrarily large if supported on primes `≤exp(c Kσ)`. This is a lower-tail theorem for actual fresh records, not a result at every prime in that progression; it does not improve the general ES exceptional-set exponent (`STATUS.md` §1A).

Put `H=exp(δ Kσ)` with a sufficiently small fixed δ and then choose σ₀ large enough that `δσ₀≥10`. Use the `J≍log H` powers of two L in `[H,H^{1.01}]`. At each L take K disjoint cells indexed by `i=0,…,K−1` with `U=1+i/(2K)`. The criterion (B) is the inverse of the (★) residue at a pair. We bound simultaneous absence on most cells, not just the loss at one scale. In the proof any `≥JK/3` of the cells may be retained.

**Uniform supply before the two largest primes are tested.** In each retained cell take

    x=A q,     U≤x/L≤U+0.1/K,          H^.01≤A≤H^.02, A odd,
    y=B r,     U+0.2/K≤y/L≤U+0.3/K,    H^.04≤B≤H^.05, B even, (A,B)=1,

where q,r are primes (local notation; q is NOT the least nonresidue). Their ranges are disjoint: `q≥H^.98, H^.95≤r<H^.98`. Keep `r≡1 (4)`. First fix **arbitrary compatible unit residues θ** at every prime power needed for `4AB`, with `θ≡1 mod 4`. Satisfy (B) modulo `4AB` by requiring

    q ≡ (−θ⁻¹−B)/A mod 4B,        r ≡ −(θ B)⁻¹ mod A.

These are reduced classes. The remaining demands are exactly one label on each large prime:

    p ≡ −y⁻¹ mod q,               p ≡ −x⁻¹ mod r.

Call the resulting options edges between q and r, retaining the two labels. With weight `1/(qr)` each, every cell has total weight `≍K^{−2}` **uniformly in θ**.

To verify the weight assertion, replace weights within each A,B by `AB/L²` up to constants. The two prime counts have expected sizes comparable to `L/(K A φ(4B) log H)` and `L/(K B φ(4A) log H)`. The error from replacing both by their li main terms in this weighted product sum is `o(K^{−2})`. Indeed both a count and its main term are `≪L/(AB)` by spacing and the elementary totient bound. Thus either count error enters with multiplier `O(1/L)`. At each fixed A, summing the first absolute error over B costs `≪(L/A)/log^{10} H` by Bombieri–Vinogradov with the maximum over reduced classes; likewise at fixed B for the second count over A, including its class mod 4. All moduli are far below the square-root range. Sum over A or B to get `O((log H)^{-9})`, sufficient as `K≤log H` eventually. For the main terms use `∑_{m≤u}1/φ(m)≪log(2u)` and the lower harmonic mass `∑1/(AB)≫log² H` over the indicated coprime pairs. The former follows from `m/φ(m)=∑_{d|m} μₘ²(d)/φ(d)` (μₘ denotes Möbius); for the latter take A and B/2 odd and remove common odd primes by a union bound (relative cost `≤∑_{ℓ≥3}1/ℓ²+o(1)<1`, by harmonic summation: at each odd prime ℓ the mass in either interval is at most the total odd mass divided by ℓ plus `O(1/ℓ)`).

## 19. A matching polynomial that survives the moving small residues

Condition on θ. Give all large prime vertices independent uniform residues **including zero**. Thin each retained edge independently with a small constant probability ρ of keeping it; let `I_e` indicate both keeping e and hitting its two labels. Write `a_e=ρ/(qr)` and `μ=∑a_e`. By §18 choose ρ so that, uniformly even after any permitted scale deletion,

    c₀ (log H)/K ≤ μ ≤ .05 (log H)/K.

**Sparsity.** At any vertex the sum of incident weights is at most `η=H^{−.7}`. Even if one fixes the residue there, the expected number of incident successes is at most η (the other vertices still independent uniform). Indeed for fixed q and a fixed compatible label, y lies in a single class mod q, so there are `O(H^.03)` possibilities for y. This determines B,r uniquely since r is a prime ≥`H^.95` and y≤`1.5 H^{1.01}`. There are `O(H^.02)` choices of A. Each resulting edge has conditional probability ≤`H^{−.95}`. At fixed r the count is `O(H^.06 H^.05)`, choosing x then B. The unconditional bound follows by averaging. Moreover for two fixed endpoints and fixed labels **at most one** edge can succeed: the q label fixes B modulo q once r is known, the r label fixes A modulo r once q is known, and the dyadic cells are disjoint.

In all cases discard q or r dividing Q (and incident edges). With `c≤.3δ` there are none in the smooth-step case, and at most `O(H^.3)` such vertices in the bounded-step case. Hence the total deleted weight is `O(H^.3 η)=o(1)` and the bounds on μ still hold, with c₀ decreased.

Let `M_k` count k-edge matchings of successes, `M₀=1`, and let C count unordered pairs of **distinct** successful edges sharing a vertex. For `m=2⌈(log H)/K⌉`,

    1[no success] ≤ P := ∑_{k=0}^m (−1)^k M_k + C ∑_{k=0}^m M_k.

This is pointwise: if C vanishes use even Bonferroni, otherwise P is nonnegative. It is important not to apply independent probabilities to arbitrary tuples merely because their two primes are large.

The first sum has expectation at most

    exp(−μ) + μ^{m+1}/(m+1)! + O(μη exp(μ)).

Indeed `E M_k` is the weighted matching sum by disjointness. Its difference from `μ^k/k!` for k≥2 is at most `μη μ^{k−2}/(k−2)!`, by selecting two positions of a repeated vertex (`∑_e a_e ∑_{f touching e} a_f ≤2μη`, including repeats). Now use Taylor's theorem. For the second sum `E C≤μη`, by conditioning on success of one edge: a different successful edge must use just one of its endpoints, and each endpoint contributes at most η in conditional expectation. Given two touching successes, the three prescribed vertex labels are fixed, and all other vertices and all untouched thinnings retain their law. The expected total number of matchings of any size conditional on this pair is `O(exp(μ))`. To see this, first choose the ≤3 matching edges meeting those vertices. Edges between prescribed vertices have at most three compatible options altogether. For each of the three vertices the sum of conditional probabilities for edges going outside is ≤η, and these probabilities multiply for disjoint edges. Thus the sum of weights for this first choice is at most `2³(1+η)³`. Given the chosen edges' success, the remaining matching avoids all used and prescribed vertices and contributes at most `∑ μ^k/k!`. This proves the claimed bound on the correction term. Consequently `E P ≪ exp(−c₁ (log H)/K)` for an absolute `c₁>0`.

## 20. Transfer and pointwise limitation

To use a polynomial with a fixed set of indices, take **all** tuples of §18 before the θ tests and set `I_e=0` when the tests fail. For an integer argument v, form its synthetic small-prime residues: at each odd prime ≤`H^.06` use v if a unit there, 1 otherwise, and at 2 use v if `1 mod 4`, 1 otherwise. Thus the tests of an edge depend only on v modulo `4AB` and the two large primes. For a hard prime `p>2H^{1.01}` nothing is altered. For `v=a+iQ` with i uniform on a complete period of all tests, conditional on the small residues the large residues are independent uniform by CRT because all surviving large primes are coprime to Q. Hence the preceding expectation estimate holds on that period.

We do **not** pay for that period in passing to N consecutive indices i. Expand P and average also over the independent thinnings. Each term depends only on i modulo the product of ≤`m+2` edge moduli `4ABqr=4xy≤H³`. Including multiplicity there are `H^{O(m)}` terms because there are at most `H³` possible edges, by unique factorization of x,y at the indicated sizes. Each term is bounded by 1, so the total discrepancy of the **means** is `≤exp(O((log H)²/K))/N`, negligible for small enough δ. For hard primes missing every candidate on the retained cells there is no success even after thinning. Thus there are `O(N exp(−c₁ δσ))` such indices (absorbing `O(H^{1.01})=O(N^{1.01δ/σ₀})` small primes if necessary).

Finally retain a uniformly random half of the JK cells (round down). If fewer than `γσ` cells hit on a given input, the probability of missing all hits is at least `3^{−γσ}` for sufficiently small absolute γ: expose the deletion status of those cells first, using `JK≫δσ`. Average the preceding bound over the retained subsets and take `γ log 3<c₁δ/2`. Apply the §18 bridge with UL in place of L. Each hit cell forces its **own** paid fresh maximum since the intervals `[x,y]` of different cells are disjoint. Its budget ratio is at most `1+0.3/K` and `1.5 H^{1.01}≤exp(Kσ)` for large N. Reducing the theorem's c if needed gives all stated bounds; K=1 includes the first assertion. ∎

**Why this is not pointwise.** Even before thinning, for *every* θ the independent large-prime model on **unit residues** gives probability at least `exp(−C (log H)/K)` of no hit on any scale. Indeed individual event probabilities `1/((q−1)(r−1))` are `O(1/(qr))` and incident sums are `O(η)` by §19. Apply the asymmetric Lovász local lemma with parameters twice these probabilities and dependency by sharing a vertex: each neighborhood product is at least `1−O(η)>1/2`, and the product over all edges is `≥exp(−O((log H)/K))`. This concerns avoidance of the specified packets, not every balanced pair. It shows specifically why the uniform conditional supply and the two-label sparsity calculation do not force the actual residues of p to succeed. Every individual p still needs at least one pair of simultaneous labels, or an exit beyond this sufficient family.

## 21. Sharp scale in prime probability (not pointwise)

**Prime cost.** For Q=1 the §18 exception among primes is actually `O((N/log N) exp(−cσ))` after adjusting c. This factor matters for bounded or slowly growing σ. The estimate is absolute; the comparison to a prime population of order N/log N is for intervals such as `[N,2N]`, not arbitrary translates. Here are details so no assumption of independence at prime arguments is needed. Take `D=⌊N^.03⌋` and let ℒ be the squarefree integers ≤D with no prime factor in `[H^.95,H^1.02]`. Write μₘ for the Möbius function (not the weight μ of §19), and put

    G₀ = ∑_{r∈ℒ} 1/φ(r),   b_r = μₘ(r)/(φ(r) G₀),
    λ_d/d = ∑_{r∈ℒ: d|r} μₘ(r/d) b_r,   S(v) = (∑_{d|v} λ_d)².

Then `G₀≫log N`: start with the squarefree harmonic sum `(6/π²+o(1))log D` and discard at most `(1+log D)∑_{H^.95≤ℓ≤H^1.02}1/ℓ` for prime ℓ, with the last sum `log(1.02/.95)+o(1)` by Mertens. Also `λ₁=1, |λ_d|≤d` and λ vanishes off ℒ. On a full period,

    E S = ∑_{d,e} λ_d λ_e/lcm(d,e)
        = ∑_{r∈ℒ} φ(r) (∑_{d:r|d} λ_d/d)² = ∑_{r∈ℒ} φ(r)b_r² = 1/G₀

by the gcd expansion and Möbius inversion. S is nonnegative and equals one at primes >D. Multiply the nonnegative polynomial majorant P of §19 by S. Conditional on **all** residues entering S and the small-prime tests, all large vertex residues are still independent uniform, since the sieve omits that prime band. The full-period expectation is at most `O(exp(−c₁δσ)/G₀)`. In the transfer to N integers the discrepancy costs an extra factor at most `O(D⁶)` (`O(D⁴)` for the total absolute coefficient weight, `D²` for the extra period). This is still negligible for δ sufficiently small. The final random deletion of cells works verbatim with this weight, absorbing primes ≤D and ≤`2H^{1.01}` trivially.

**Quantile theorem (relative to §§18–20, Mertens, Brun–Titchmarsh and PNT in a fixed progression).** For fixed `0<α<1/2` take p uniform on the hard primes in `[N,2N]`. Let R be the minimum of `y²G−1` among paid fresh maxima with `y≤N^α`, or infinity if none. Then `R log N` is tight and bounded away from zero in probability, in the following sense: for every ε>0 there exist `0<b<B<∞` depending on α,ε with

    Pr[b ≤ R log N ≤ B] ≥ 1−ε

for all sufficiently large N. This is not a two-sided asymptotic or a limiting law. The same quantile bounds hold for the minimum over **all** admissible pairs in that budget. Indeed an excess <1 forces `n=1, x>y/2`, and first crossing of inverse slope x gives a paid fresh maximum with no larger excess by the proof of §18 (using `y<2x`).

For the upper quantile fix large constant `s>max(σ₀,1/α)` and take `K=⌊log N/s²⌋`; then `σ≥s`, `exp(Kσ)≤N^{1/s}`. The prime cost and PNT in the six fixed classes give failure probability `O(exp(−cs))`; take s large and then `B>s²`.

For the lower quantile, excess ≤τ<1 requires `n=1, x<y≤(1+τ)x`, hence (B) of §18, one reduced class modulo `4xy` or none. Since `4xy≤4N^{2α}`, Brun–Titchmarsh on each gives probability

    ≪_α ∑_{1/τ≤x≤N^α} 1/φ(x) ∑_{x<y≤(1+τ)x} 1/φ(y) ≪_α τ log N.

Here φ(xy)≥φ(x)φ(y), and the inner sum is `≪τ+log(2x)/x` by the totient expansion in §18, counting multiples of d in an interval by `τx/d+1`. Summing the remainder dyadically from `1/τ` costs `O(τ log(2/τ))` when the range is nonempty. Take `τ=b/log N` for sufficiently small b. ∎

**R2c decision.** This handles the whole path on most inputs: past overshoots, collisions, and later records cannot erase these crossings. It gives no lower bound for a prescribed prime. In the §6 screens, (B) fails on odd squares by the payment sign obstruction, and uses the actual 4 in both the lift and the small congruence; no transfer to 8, no need for (★), no claim on the composite zeros. B6 is the explicit limitation of §20: the first averaging over *input* is exactly where the two large vertex labels are sampled. The bounded-degree calculation transfers that mean, not a simultaneous hit at fixed residues.

A targeted search for a full-path counterexample, including primes with 11 and 13 both residues and `p≡9 mod 16` chosen to stress the long overshoots seen in §10, found none (null search, no new range claim). The uniform supply at fixed θ would only justify another direct round given a way to control the two remaining labels **as functions of a single small integer p**, not just individually or in small groups. Even a coherent adversarial sequence of unit residues avoiding these packets is easy: take the H scales sufficiently far apart that the large vertices are new each time, prescribe the intervening small residues arbitrarily and use §20's local lemma successively. This is not a sequence of actual failing primes. I do not have a further pointwise route on this path.
