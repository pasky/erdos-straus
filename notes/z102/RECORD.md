## §0
Result: The least attainable nonresidue determinant at lift one forces strict records (including late payments on a constructed family), but at 42401209 both lifts of the only payment on the first two nonresidue shells are masked. Label: PROVED (family relative to §3 inputs); EVIDENCE (finite tests, single Python engine)
Scope: Hard primes as in `notes/z99/RECORDS.md`. The counterexample concerns two determinant shells, not the unrestricted method; no general forcing or proof of ES.
Review: none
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

**Theorem.** For each fixed `0<δ<1`, infinitely many primes `p≡1 mod 840` of least nonresidue q=73 have no payment up to `c log p` and `≫log log log p` strict unpaid records there, yet have at least `exp(c_δ log p / log log p)` **strict paid records** at `y>p^{2−δ}`. The latter are different actual pairs, all at lift one. This concerns the *presence* of late records, not the height of the first payment.

Use the sterile point π of z99 §3 (`notes/z86/WILD.md` §4 Construction, rel. ET Prop 1.9 and `notes/z80/R17_WALK.md` with dependencies). For large H let `M=lcm(1,…,H)`, require `p≡π mod 4M²`. This suffices for the unpaid prefix and drops in z99 §3 once `p>H, log p≪H`; the extra congruence supplying solubility there is not used. We have `p≡1` modulo the prime-to-q part of M, so `log p≥(1−o(1))H` by PNT. Let r be the unit class modulo 4q congruent to `3 mod 4, −π mod q`. Choose `m=⌊δH/(4 log H)⌋` primes in `(H,CH]` of class r by PNT in a fixed progression, taking C sufficiently large. At each such prime L impose `p²≡−4q mod L` by choosing either root: `(-q/L)=−(L/q)=1` by reciprocity and the choice of π. Linnik gives a simultaneous prime `log p≪H` since the product of those primes is at most `exp((δ/4+o(1))H)`.

Take all subsets of size nearest to m/2 congruent to 1 modulo the multiplicative order of r. Every product j is distinct, `j|N_q`, `j≡r≡−p mod 4q`, and `j<p^{δ/2}`. Section 2 gives the claimed strict payments since `Y≥p²/(4j)` and the binomial count is `exp((log 2+o(1))m)`. The same construction with subset size 3 modulo the order gives that many strict **unpaid** records in the same range: r is nonsquare mod 73, so `r³≠r` (both ±1 are squares). No Dickson assumption or independence between records. ∎

## 4. A change of lift that really forces payment

**Proposition.** Suppose `q≤t≤2q, t<p` and `j|p²+4t, j≡−p mod 4t, j≤√(p²+4t)`, with `χ(t)=−1`. Put

    x=(p+j)/(4t), y=(p+(p²+4t)/j)/(4t).

If `y≤p/6`, there is a paid record in this prefix, even if the lift-one copy at `ty` is not a record. No assertion that this y bound always holds.

Indeed the complementary divisor has the same class and this row has `d=t, n=1, T=t`, giving opposite signs and p-units. For a strict improvement in the prefix,

    G′/d′ ≤ G′ < G = 4t/[y(p+j)] < 4j/(p+j),

using `jy=px+1>t`. Thus `2p/X′≥4−G′/d′>4p/(p+j)`, so `X′<2X` and `T′<2t` by the slope `yG`. Also `d′>p/(2y′)≥3`. If unpaid then `n′≥4` by §1. But `χ(n′d′)=−1` makes at least one of these two integers ≥q, forcing `T′≥4q`. Thus either this row itself is a record or a minimizing competitor pays.

Example: `p=66529, q=13, t=19, j=6811`, `(x,y)=(965,9426)` with `y²G>9`. The lift-one payment `(18335,179094)` loses to `(18404,172767)` at `T=13` (`j′=7087`). The bound here is not explained by `y²G≤4` for the supplied row.

## 5. Erasure at both lifts and attempted Type II escape

A tempting pivot when a paid row is blocked is to complete the *actual* smaller slot U of the blocker, or another factorization on its determinant shell. Put `l=4U−p>0, U<p`. A Type II completion with this p-free slot exists iff `r|U², r≡−U mod l` (positive divisors). Indeed solve `l/U=1/M+1/N` by `(lM−U)(lN−U)=U²`, giving the other two slots `pM,pN`. A Type I completion retaining U uses `r|U², r≡−pU mod l` instead, by `l/(pU)=1/M+1/N` and taking the factor `lM−pU` for M prime to p. This factor cannot involve p since `gcd(l,p)=1`. Conversely the complement contains p², giving a p-slot. These are exact alternatives, not character tests.

**Failure at 42401209** (529 mod 840). The first two integers with negative character are 13 and 23. In these two shells every row has `(4X−p)(4Y−p)=p²+4T`. Factorizations of those right sides are respectively `17·47·2250140831867` and `3³·66587500913399`. Taking all smaller divisors j that are 3 mod 4 gives exactly:

|T|j|X|Y|payment on this pair|Type II at X|
|---:|---:|---:|---:|:---:|:---:|
|13|47|10600314|9563109135737|no|no|
|13|799|10600502|562545808269|no|no|
|23|3|10600303|149821887655450|no|no|
|23|27|10600309|16646885828652|yes|no|

The first two are strict records at lift one by §2. **Neither even admits a different Type I completion at X.** The last has `gcd(X,Y)=23`, hence only two possible lifts. At d=1 the first row blocks it; at d=23 the second row does. Namely for the respective blocker `(U,V)` we have `dV<Y, 13XY<23dUV`. There is no other payment on these shells. This disproves the transfer from a payment on the first two nonresidue shells to a **paid** record on those shells, even allowing a Type II exit at any listed X. It does **not** preclude accepting the nonrecord payment as an ordinary ES solution, changing the determinant again, or using a different slot.

The complementary risk is already visible at 2521. None of its 23 records (even the paid ones) admits a Type II completion at its actual X. There **is** an exit between the records: the unpaid `(x,y,d,n)=(43,269,17,4)` has `T=68` and `j=403=13·31`; replacing j by 31 on the same shell gives `U=638` with `2·29|U, 31|2+29`, hence `r=U·2/29` passes. A jump to a different factorization can matter. At 1129 all 27 records have `y²G≥39/8`, so not even the enlarged §1 sufficient test is universal (a nonrecord cannot lower the minimum of `y²G`).

**Replay** (one Python engine, no independent check). The small cases use the z99 §2 exhaustive first-eligible-y bound; the two-shell certificate checks primality by trial division and enumerates all divisors from the displayed or scripted factorizations. No census extension.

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
