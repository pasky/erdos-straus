# ESCAPE — both exponents free at a small-side minimum

## §0

Result: A defect-five minimum can pay by the Type I cut when neither supplied factor pays its Type II cut; there are arbitrarily large prime minima with arbitrarily many **v=t=1** sites where all the tests in §2 fail, including full three-pivot tests at both factored windows, at both original factors, and on bounded lists of moved labels. Separately, §8 gives two Type I splits and a large-diagonal Type II exit on REM §3's planted family.
Label: PROVED (rel. quadratic reciprocity, fixed-AP PNT, Bombieri–Vinogradov, fundamental lemma / upper and lower bounds of the fixed-dimensional sieve, Mertens, divisor bound, ideal factorization and units in quadratic fields; geometric interpretation only rel. `notes/z120/UNWIND.md` §12).
Label for §8: PROVED (elementary on the specified REM planting congruences, not an assertion of supply).
Scope: Signed minimum through `q ≤ ℓ^{2−ε}`, ℓ the least nonresidue of p. Both first B exponents unrestricted when minimizing, **not** when asserting failure of the exits. Other minimizers can occur. The primes are soluble elsewhere. No obstruction at the global minimum, no power-of-p search range, no proof or disproof of ordinary ES.
Review: cross-model [Opus review](../../data/z121/xreview/REVIEW_ESCAPE_OPUS.md) at `08e7a8cd2`, reviewing `dcdfff38b` and `f4bafc860`, ACCEPT-WITH-FIXES. Review §4 specifies coverage: identities, mod-80 and REM exits, small-side and pivot calculations, shape of partial-factor sieve; not independent verification of BV/sieve bookkeeping, §4 r supply, SHORTCORE/OVERLAP comparison or screen data. [Recheck §7](../../data/z121/xreview/REVIEW_ESCAPE_OPUS.md) at `6cb4e1209`: ACCEPT of `7974f64bf` with F1–F5 applied, including the narrower v=t=1 obstruction.
Triage: BARRIER-SCOPED
STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The signed minimum uses χ(q)=−1, impossible for the Jacobi character of an odd square. |
| F2 C-even / 8 | The positive branch uses `16r ∣ p+E`, not `32r ∣ p+E`; one can even impose `p+E≡16 mod 32` in §3. No 8/241 inference; 131 outside the classes. |
| F3 composites | The three-pivot equivalence uses prime p as a single divisor slot. No conclusion on the composite zeros or strict II at 4545. |
| F4 restricted zeros | At unit exponents the exact contact would need `q ∣ 4p+1`, unavailable at all 14 (★) prime zeros. The exit in §3 is I. The obstruction deliberately allows (★) at an unrelated modulus. |

## 1. What a near-contact site actually supplies

Take p prime in a Mordell class, χ its Legendre symbol. In `UNWIND` §12 write

    q=4st−1,  Q=4vu−1,     qQ=4vtp+ρ,
    w=qu−pt,  W=Qs−pv,     F=4su−p.

All four letters are positive; require χ(q)=−1, ρ positive (necessarily 1 mod 4). Then

    4vw=q+ρ,     4tW=Q+ρ,      u+w=tF,       s+W=vF,
    p+F=4su,     p+ρF=4wW.                                        (1)

Thus the two opposite residues at F are **on different windows**. At ρ=1 they are on the same one: for instance u and w are opposite divisors of `su=wW`, so there is a Type II solution (`F≤u+w≤2su` gives `su<p` and hence `(su,F)=1`). Requiring `2w<q, p>200v²q²` gives the active compulsory-prefix geometry of `UNWIND` §12.1. In our minimum searches it makes no difference whether these guards are imposed (§§2–4); we exclude lower defects even without them.

Try a direct cut on the *other* product `S=4vtp+ρ`. For `E D=S` the two sufficient tests are

    II: E≡−1 mod 16vtρ;       I: E≡−p mod 16vtρ.                      (2)

Indeed put `a=ρ,c=4vt`. In II, `b=D,d=(E+1)/(4ac)` give `4abcd=a+b+pc`, with denominators `abd,pacd,pbcd`. In I put `x=(p+E)/4`; the denominators are `x,pDx/a,Dx/c` by `ED=pc+a`. This is the fourth cut of `notes/z120/SHORTCORE.md` §12, not a new identity. At the **unit-exponent** minima of §2 and the exhibited site in §3, `v=t=1` and `(S,4ρ)=1`, so (2) also exhausts the integrality test (19a) there on that ordered pair. By `notes/z88/OVERLAP.md` §12 (14) the II test on a pair also has an unrestricted positive-charge collision reading when its donor hypotheses hold.

**Positive case.** Suppose `ρ=5`, `v=t=1`, `q≡7 mod 8`, `p≢1 mod 80`. Then **one of q,Q itself** pays (2). Indeed by reciprocity `−1=χ(q)=(−5/q)=−(q/5)`, so `q≡±1 mod 5`. Also `qQ≡1 mod 8`. The unordered residues of the pair mod 80 are therefore

| p mod 80 | {q,Q} allowing repetition | payment |
|---|---|---|
| 9,49 | {31,71} or {39,79} | I or II respectively |
| 41 | {31,39} or {71,79} | I or II respectively |

This is a test of the actual factors, with no auxiliary factor hypothesis. §3 realizes the I-only row `{31,39}` at a genuine signed minimum in a growing search. §3 also shows that neither extra residue condition can simply be dropped for this two-factor rule.

## 2. Scope of the obstruction

For `j≡3 mod 4`, write

    X_j=(p+j)/4,    C_j=(j+1)/4,    Y_j=(pj+1)/4.

Test **all** two-term completions after any of `1/X_j, 1/(p C_j), 1/(p Y_j)`; call these the three pivots. For `p∤j` they ask respectively for opposite divisors modulo j in

    p X_j,           p C_j,         Y_j.                             (3)

Indeed `j/N` in lowest terms splits iff two divisors of N are opposite: cancel their common gcd to get a pair with product dividing N; conversely divide the two denominators by their gcd (also `notes/z89/OBSTRUCT.md` §§2,11). All our labels satisfy the guard. In particular (3) includes the same-pair Type I payment `D=(qQ−1)/4 | X_q²` and every other inverse lift with that first label, as well as transposition. It tests *both* types after `1/X_j`.

**Theorem.** Fix `0<ε<1` and an integer `J≥1`. There are arbitrarily large primes `r≡1 mod 16`, then arbitrarily large primes ℓ, then arbitrarily large primes `p≡1 mod 840` of least nonresidue ℓ, with the following properties. Put `L=r+4`, `H=ℓ^{2−ε}`.

* Over **all** signed sites of §1 with `q≤H`, the least positive defect is r. The minima with `v=t=1` are `q=mℓ` for `m|L, m≡1 mod 4`; there are at least `2^J` such m. Each satisfies both geometric guards and has v minimal. In particular `r/q` can be arbitrarily small. Both factors q,Q have negative sign at p, since `χ(r)=1`. Additional minima with nonunit exponents may occur (§4).
* At every **v=t=1** minimum, **all divisors of S** fail both tests (2). All three pivots (3) fail at **every** one of:
  1. `q,Q,F,rF`;
  2. `4(⌈w/r⌉+i)−1, 4(⌈W/r⌉+i)−1` for `0≤i≤J` (including the label of the least third run on P and the arithmetically reversed test);
  3. the first `J+1` positive lifts of each of `−p,−1/p mod 4q`. Thus even changing **both** Type I labels in the moved-lift test of `OVERLAP` §§4–5 with these lift budgets cannot pay, regardless of what other factors are used in the payment.
* There is nevertheless a (★) triple at p. The search cut is essential.

The proof uses p varying only to **refute** a forced exit at the unit-exponent minima. It does not refute “some minimum pays” when the additional sites of §4 occur. For each p produced all moves and all divisors claimed in the theorem are tested at that same p. The exact tie in (2) and the need for actual opposite divisors in (3) are not replaced by quadratic signs or counts. Compare the minimum traps of `notes/z98/INDEX.md` §§10–12 (different charge, fixed ends) and `OVERLAP` §5 (local, fixed paid part).

## 3. Isolating the small defects, with v and t free

First fix an odd prime r and take a large prime `ℓ≡3 mod 4` with `(−r/ℓ)=−1`. Prescribe

    4p≡−r mod ℓ,      p≡1 mod n for every odd n≤H prime to ℓ,    p≡1 mod 8.   (4)

The signs through H are negative exactly on multiples of ℓ by reciprocity (`H<ℓ²`). For `q=mℓ≤H` negative we have `m≡1 mod 4`. Put `A=4tv, B=4sw`. For any `ρ≤r` the following hold:

    AB=(q+1)(q+ρ),       A≡−ρ mod m,       m|ρ(B+1),
    r A≡4ρ mod ℓ,        4B≡r mod ℓ.                               (5)

These follow from (1), (4) and `Ap+ρ=qQ`. No assumption that the auxiliary product is coprime to ρ is needed.

**Small-side lemma.** Except for `o(X/log X)` primes `X<ℓ≤2X` (before imposing any additional fixed progression on ℓ), the only possibilities in (5) are

    (a) A=4, ρ=r, m|L;
    (b) r A=4ρ(q+1), m|ρL;
    (c) r A=4(q+ρ), m|ρL.                                         (6)

All constants may depend on r and ε. At least one of A,B is ≤`q+r`. If it is A, write `r A=4ρ+hℓ`, `0≤h≪_r m`. Zero gives (a). Otherwise

    c=ρ(h−4ρm)(h−4m)/A

is integral by multiplying the two factors of `AB` by h and reducing mod A. If c vanishes we get (b) or (c); substitute `A≡−ρ mod m` for the asserted divisibilities. Otherwise `h |c| ≪_r m²/X`, so `h=o(m)` and `c>0`. Reducing the dividend mod m gives **`m|ρ(c+h²)`**. For B small use `4B=r+hℓ`, `1≤h≪_r m` (r odd), and

    c=(h−rm)(ρh−rm)/B,      m|ρ(c+ρ h²).

Indeed `hℓ≡−r mod B`. Here too c is integral and may vanish: `h=rm` gives (c), `ρh=rm` gives (b), by substituting for B in (5), with `m|ρL` as before. Thus (b),(c) can arise with **either** side small. For nonzero c we again have `h |c| ≪_r m²/X`, hence `h=o(m)` and `c>0`.

In either case `m≪X^{1−ε}`. There are `O_r(1+X^{1−2ε} log X)` possible positive pairs h,c, each allowing `X^{o(1)}` values of m by the displayed nonzero divisibilities, then determining A or B and ℓ. This proves the lemma (the finitely many ρ are harmless). The gain is to count the *two small quotients* first, rather than charging a divisor bound for every m. Compare `SHORTCORE` §8.2 for a different product cut.

**Actual positive minimum.** Set `r=5`, `ℓ≡39 mod 80` and also require `p≡9 mod 16`. We may choose ℓ outside the exceptional set by fixed-AP PNT, and arbitrarily large p by CRT and Dirichlet. At `ρ=1` both (b),(c) need `m|9`, `5|q+1` and `16|q+1` (use `4|B`); neither `m=1` nor 9 works. At `q=ℓ`, `v=t=1` we get a site since `q|4p+5`, and `w=(q+5)/4`, so the guards hold at large p. It has `p≡41, q≡39, Q≡31 mod 80`, hence pays I in §1 and neither supplied factor pays II. The choice of p modulo 32 can be refined freely above 9 mod 16. In contrast, take `p≡1 mod 16` instead, keeping ℓ: now the same factor classes 39 and 31 both miss (2). Or keep `p≡9 mod 16` but take `ℓ≡51 mod 80`; again the sign holds, ρ=1 is impossible (both 51 and `9·51` are 3 mod 8), and now the factor classes 51 and 19 miss. These are misses for just the two factors, not all divisors. This paragraph excludes ρ=1 and exhibits a ρ=5 site in each case; it does not list all minimizing sites.

## 4. Many minimizers and no smaller site

For the negative family choose arbitrarily large prime `r≡1 mod 16` such that `Ω(L)≤K_J` for a fixed constant and L has at least J distinct prime factors 1 mod 4. To see this, prescribe the latter primes to valuation one in `r+4` by CRT, write D for their product and sieve `(r+4)/D` on primes in this progression to `X^δ` for `X<r≤2X` and fixed sufficiently small δ. At the prescribed primes and 2 there are no roots, elsewhere one reduced class; Bombieri–Vinogradov to `X^{1/3}` and the dimension-one lower-bound sieve give `≫_J X/log²X` choices, so `K_J=J+⌈2/δ⌉` suffices. Here Ω counts with multiplicity.

Use the small-side lemma with

    ℓ≡11 mod 16,    ℓ≡−2 mod r.                                    (7)

This gives `(−r/ℓ)=−1` by reciprocity. Further fixed coprime pins on ℓ are allowed. In (b) **with ρ<r**, `16ρ|r(q+ρ)` by `4|B`, so `ρ|m` and `m=ρ x` with `x|L`. Thus `ℓ x≡−1 mod 16`, giving `x≡13 mod 16` and `y=L/x≡9 mod 16`. Also `r|q+1`, so `2ρx≡1 mod r` and `8ρ=y+jr` with `0≤j≤7` by size. Modulo 16 this requires `j≡15`, impossible.

In (c) write `m=z x`, `ρ=z n` with `x|L` by `m|ρL`. If `r∤z`, `r|q+ρ` gives `n≡2x mod r`. This is impossible: n is odd in `[1,r]`, and `2x<r` for proper divisors x of L (L odd), while `2L≡8`. If `r|z`, then `ρ=z=r` and `A=4(xℓ+1)`; `m|A+ρ` requires `2x≡1`, again impossible.

This excludes every `ρ<r`. In (a), conversely, `(4p+r)/q` is integral for each listed m and 3 mod 4, so it supplies Q and u. All guards follow for large p.

**Additional sites, not covered by the exit obstruction (Opus F1–F2).** In (b) at `ρ=r`, `A=4(q+1)`, so `m|L`, `v=4s`, `t=(q+1)/(4s)` and `w=(q+r)/(16s)`. Thus `m≡13 mod 16` by (7). Conversely at each such m and every `s` with `4s|q+1, 16s|q+r` (including 1), `q|pt+w` since `16s(pt+w)≡4p+r mod q` and `(16s,q)=1`. These are genuine sites; `4s|r−1` bounds s, and both guards hold for sufficiently large p. Thus the extra sites occur precisely when L has a divisor 13 mod 16. The sieve on L did **not** exclude that class.

From here on **only (a) is tested**. Take r and then ℓ fixed, sufficiently large in that order. We may prescribe `p≡1` at arbitrarily high fixed powers of any finite set of primes **other than ℓ**. In particular include r and all required 2-powers. To make solubility explicit, at the end choose a fresh large prime `λ≡3 mod 4` and prescribe `p≡−1 mod λ`. This gives `p=(4C−1)B−1`, `C=(λ+1)/4, B=(p+1)/λ`.

## 5. The large labels: whole pivots, not just fixed factors

Here and below the size parameter T is for p, with `T<p≤2T`. Implicit constants in this section may depend on **all** fixed labels and pins. For each site set

    s=(q+1)/4, w=(q+r)/4, u=F−w, W=F−s, p=qF−4sw.

For each m impose on ℓ, at separate fresh odd primes not dividing `mr(r−1)`, that one divides s and another divides w (solve the two linear congruences separately). They can be used in the `p≡1` pins. For each large label k write `B p=A k−N` as follows, reusing A,B locally:

| k | A | B | N |
|---|---:|---:|---:|
| Q | q | 4 | r |
| F | q | 1 | `4sw` |
| rF | q | r | `4rsw` |
| `g=4(⌈W/r⌉+i)−1` | qr | 4 | `4qe+r` |

In the last line `e=r(⌈W/r⌉+i)−W`, `r g=Q+4e`. It is fixed because `e≡1/(2m) mod r`, `ir<e≤(i+1)r`. In particular `e≠1` since `2m≢1 mod r`, as in §4. Also `r∤sw` since `q≡−2m mod r`. All k grow linearly with p and are coprime to it. We may pin `p≡1 mod N` in each row since `ℓ∤N`.

**The X pivots.** If opposite divisors of X alone suffice, write `X=X_k=dab`, `a≤b`, `k|a+b`. Then `ad=O(1)` since `b≥k/2`. Hence `N=4B a²d` by reducing `4BX=(A+B)k−N` modulo k. For Q and g this fails by parity. For F and rF it would require `sw|X²`. At F we have `X=su`; the reserved prime in w divides neither s nor u (`p=qu−w`). At rF we have `X=wW`; the reserved prime π in s divides neither w nor W: `4w≡r−1`, `F≡−1`, `W=F−s≡−1 mod π` by the pins.

If the external p is used on just one side of the ratio, there must be `D D'=X²`, `4D≡−1 mod k` (multiply `pa/b≡−1` by `4X/p`). Consequently

    4D=j k−1,    4B² D'=i' k−N²,
    (j k−1)(i' k−N²)=((A+B)k−N)².

The positive j and i' are bounded by the product, so at large k only polynomial identities are possible. Comparing roots requires `j=(A+B)/N`. For F and rF this is `1/w,1/(rs)` respectively; for Q it requires `r|q+4`, impossible since `m≢2 mod r`. For g it requires `N | 4e(qr+4)−rN=16e−r²`, impossible by size and parity.

**The C pivots.** Since `C=C_k` has `C+1<k`, we need `D D'=C²`, `4D≡−p mod k` as above using `4C≡1`. Thus

    4B D=N+j k,    4N D'=B+i' k.

For large k, `j,i'≥0`. The case `i'=0` is impossible by size. For `j=0` only F or rF could give an integer D. Both require `D=sw|C²`: the reserved prime of w is absent from `C_F` since `F≡−1/r` there, and π from s is absent from `C_{rF}` since `rF+1≡1−r mod π`. For both indices positive they are bounded as before and comparing roots forces `j=N, i'=B`. This needs `N | B C`. At rF this means `4sw|C_{rF}`, impossible by the same π. In all other rows `(N,B)=1`, so `N|k+1` and thus `N|A+B` by the pin on p, already excluded.

**The Y pivots.** Only `O(T^{1/2+o(1)})` inputs in the interval can pay any one such pivot, even counting integers. Write `Y_k=dab`, `a≤b`, `a+b=h k`. Then

    j=(4da²+1)/k ∈ ℕ,    4dah=p+j,    4da(Bjh−Aa)=B j²−Nj+A.

The polynomial on the right has no rational root. For Q the discriminant is negative. At F and rF it lies strictly between `(N−1)²` and `N²` for large ℓ. For g a rational smaller root would have denominator dividing 4 and be bounded in terms of r (`≤2qr/N`); in `q(r−4ej)+4j²−rj=0` this would force both coefficients to vanish, requiring `e=1`. Thus for `j≤√T` the divisor bound gives `T^{o(1)}` choices of a,d per j, determining k. Otherwise `j≪T/(d h²)+1/k` by `a≤2Y_k/(hk)`, so `dh²≪√T`. For fixed d,h put `U=dBh²−A`. Then

    U k²+N k−B=dB(a−b)²,
    (2U k+N)²−4U dB(a−b)²=N²+4BU.

For `U=0` only boundedly many d,h occur, giving `O(√T)` possibilities by the first line. Otherwise the right side is nonzero (positive except possibly Q, there odd). The second equation has `T^{o(1)}` solutions of these sizes uniformly: factor directly for a square coefficient, and otherwise use principal ideals of norm `|N²+4BU|` in the quadratic field of `√(4U dB)`. There are at most the divisor count of that norm by prime ideal factorization. Generators differ by units, with bounded torsion and `O(log T)` possible powers since both conjugates have polynomial size and a real quadratic unit of absolute value >1 is at least the golden ratio. Summing proves the assertion. This loss is negligible in §6.

## 6. The small labels: sieve the private factors too

For every fixed small label j on the list, write `C=C_j`. Besides q these are

    f=(q+4d)/r,    d=r(⌈w/r⌉+i)−w,   0≤i≤J;
    4a=cℓ+r,      rb=c'ℓ+4,

where a,b are the instructed lifts of `−p,−1/p mod 4q`, respectively. They are fixed by (4). Here `d≡m/2 mod r` with `ir<d≤(i+1)r`; `d≠1` since `m≢2 mod r`. The positive odd c satisfies `m|c` by (4), `c/m≤16(J+1)` and therefore `r∤c` for large r. Also `c'≡2 mod r`, so `c'>1` and `c'∤L`. These letters are bounded in terms of r,J, not ℓ. Except for q, each j is prime to ℓ, and in every case `ℓ∤C`. At f this follows from `rf=q+4d`; also `ℓ∤X_f Y_f` since `16d≠r², d≠1`. At a,b only `X_a,Y_b` respectively contain ℓ, and we choose the p lift modulo `ℓ²` to make these valuations and that of `S=4p+r` exactly one. This omits only boundedly many lifts. At all fixed primes other than ℓ we can take p sufficiently close to 1, so X and Y have the corresponding valuations of C, and S those of L. Thus write

    X_j or Y_j = C ℓ^δ R,    S=Lℓ R_*,

where `δ=1` just in the two cases stated and R is separate per form. Use one copy of each distinct form. The fresh λ of §4 can be chosen to avoid all valuations here, as at −1 the numerators are nonzero. We will make the remaining factors rough.

**Tests using the entire remaining factor or none.** This includes `p C_j` in full. At q reduce modulo ℓ. Since `4C≡1`, R reduces to p for X and 1 for Y. A hit would require

    d₁ p^n ≡ −d₂ mod ℓ,   d₁d₂|C,   |n|≤2,    p≡−r/4 mod ℓ.

Write this as `α d₁+β d₂≡0` with fixed nonzero integer coefficients. If both terms are small this could be an equality for odd n; but it needs `r|C`, already excluded. Otherwise, interchanging sides as needed, `d₁≫_r ℓ`, so `C=d₁ d₂ z` with `d₂,z=O_r(1)`. Then `α+4β d₂² z=0` by reduction and size. This is impossible for even n by sign and for odd n since neither `r/4` nor `4/r` is four times an integer.

At all remaining j, p is 1 modulo j. Since `4C≡1`, R is `ℓ^{−δ}` there. For f there is no hit since `d₁+d₂≤C+1<j`. At a,b the net power of ℓ can have exponent 0, ±1 or ±2. At zero the same argument works. At ±2, orient it as `j|ℓ² d₁+d₂`: multiplying by `c²` or `(c')²` gives a positive combination with coefficients bounded in terms of r,J, impossible by the large-factor argument above with `4C≡1 mod j` (the two coefficients would have opposite signs). At ±1 orient to `j|ℓ d₁+d₂`. At a this gives `a|c d₂−r d₁`; at b, `b|c' d₂−4d₁`. An equality would force `cr|C_a` or `c'|C_b` by coprimality. The former needs `c|L` and `c≡2 mod r` by `4(a+1)=cℓ+L`, impossible for a divisor of L; the latter needs `c'|L`. For a nonzero multiple the same large-factor argument as at q forces one of `c/r,r/c,c'/4,4/c'` to equal four times an integer, impossible by parity and `c'>1`.

At S use only reduction modulo r. Both targets in (2) are `−1`. If R_* is used, take the complement to get target `−4`. Divisors of `Lℓ` reduce to `x,−2x` for `x|L`. Neither is `−1` or `−4` by oddness, `L≡4` and the size of its proper divisors.

**Sieve justification.** There are boundedly many forms R (including R_*), say K, in terms of J only, since `Ω(L)` is bounded. Pin p to one progression modulo M as specified. Include in M all primes up to `2K+10`, all primes in the coefficients' denominators and nonzero slopes, pairwise resultants (including against p), labels, and fixed factors of the forms; take valuations deep enough that every R is integral and a unit at every prime of M. This is feasible by the preceding valuation checks: the roots in the p variable are distinct among `0,−j,−1/j,−r/4` after deduplication, and M can use arbitrarily many primes. Choose λ last. For the remainder use `z=T^η` with η sufficiently small in terms of K only. Count primes p in the progression with every R free of primes below z. Their number is

    ≫_K T/M · V,     V=∏_{l<z, l prime, l∤M}(1−(K+1)/l).

Indeed the lower-bound sieve on those primes has K excluded reduced classes at each l, with level `T^{1/3}` by Bombieri–Vinogradov for fixed M (the usual `O_K(1)^{ω(d)}` weight is absorbed by Cauchy, the trivial `O(T/d)` bound and divisor moments). The resulting scale `T/(φ(M) log T) ∏(1−K/(l−1))` is comparable by Mertens for T sufficiently large relative to M, uniformly in its leading constant. This dominates the discarded set in §5.

To bound a hit involving only **part** of R, separate its prime occurrences into products according to their exponents `−1,0,1` in the ratio (only `0,1` at S). At least two products are nonempty. Leave the numerically largest free, writing the others as A,B with `A>1`, `AB≤R^{2/3}`. The whole R has fixed unit residue modulo the test modulus n (`ℓ` at q, j itself at f,a,b, r at S). Eliminating the free product gives

    A^u B^v ≡ c₀ mod n,    1≤|u|≤2,

for each fixed allocation of the constant factors and the p slot. This does not require distinct prime factors. For each such A,B the condition `AB|R` specifies one progression modulo `MAB`, since all their primes are ≥z. An upper-bound sieve on integers there, with p and all K forms rough, costs `≪_K (T/(MAB)) V`: the length is `≫_M T^{1/3}`, so e.g. level `T^{1/5}` and the elementary counting errors `O((K+1)^{ω(d)})` suffice. All primes of `AB` are outside the sieving range.

The sum of `1/(AB)` over these possibilities is `≪_K 2^{ω(n)}/φ(n)` per target. Indeed B has harmonic cost `O_η(1)` including 1. For fixed B there are at most `2^{ω(n)}` allowed unit classes of A (n odd); the harmonic cost of rough `A≥z` up to `O_M(T)` in one class is `O_η(1/φ(n))`. On each dyadic interval of scale Z this follows by the dimension-one upper sieve to `z^{1/10}` in the progression, giving `≪ Z/(φ(n) log z)` by Mertens, for T large with n fixed. Sum the intervals. The same proof with modulus one gives the B bound.

At S there are `O_J(1)` targets, so choose r sufficiently large first. At each small label the targets number `≪_J τ(C)^2` up to an absolute factor for the exponent allocations. The loss is then `ℓ^{−1+o(1)}` for fixed r,J and large ℓ since `j≍_{r,J}ℓ`. Choose ℓ sufficiently large next. The sieve estimates have constants independent of the later fixed progression M (onset may depend on it). The total discarded for partial factors is therefore less than half the lower bound. This proves the theorem.

## 7. Gap

The construction is for large r, not a classification of defect 5 when §1's simple test fails. The minimum extends to almost the square of the least nonresidue, **not** to the whole region `p>200 v²q²`. Both exponents were free in excluding smaller defects. The obstruction to (2)–(3) applies only to the `t=v=1` minimizing sites. In particular a selector could try the additional nonunit minimizers when L has a divisor 13 mod 16; this note does not show simultaneous failure at those sites. The moved lifts here have fixed list lengths, not unrestricted height, and no assertion is made about solving the unrelated shifts of the same p. ES remains open.

## 8. Separate addendum after `dcdfff38b`: paying the exact REM family

**Result (PROVED, elementary).** The defect-five terminals constructed in `notes/z121/REM.md` §3 at `a9ee07be0` have **two Type I exits at the same inverse label**, one using the large diagonal Q of the terminal, the other using only the supplied small data to select a split. They also pay Type II on Q. This uses just the planting congruences, not the avoidance proof or the auxiliary prime giving (★) there. It does not contradict REM's exclusion of Type II with a small diagonal.

**Alignment at a general site.** Take any positive a, in particular the least third run `⌈w/ρ⌉`. Write

    e=ρa−w,   K=4va−1,   X=(p+Q)/4,   Y=(pK+1)/4,   D=(QK−1)/4.

A triple with first two denominators `X,pY` exists iff `D|Y²`: its third denominator must be `XY/D`, since `QY−X=pD`, and `KX−Y=D` gives the divisibility equivalence as `(K,D)=1`. Now

    ρK=q+4ve,        qD−4vtY=v(e−t).                               (8)

Consequently whenever `v²(e−t)²<D`, payment of this pair is **equivalent** to

    e=t,      4vt/g | Y,     g=gcd(q,v).                            (9)

Indeed `D|Y²` implies `D|gcd(D,Y)²`, which by (8) forces equality of the excess and t. At equality `D=4vtY/q` and `(q,t)=1` give exactly the other test. Sufficiency at `e=t` needs no size hypothesis. Under the geometric guards the size hypothesis holds in particular at `e=1`: `Q>4vtp/q`, `K≥3v` give `D>3v²tp/q−1/4>v²t²`. This distinguishes excess one from a generic Type I transition: for the pair above it needs **t=1** too.

**Second split.** If `e=t`, then `qa+t=wK` and `4tY=q(uK−a)`. Thus another sufficient condition is `qa|Y, t|Y`: the divisors `qa,t` are opposite modulo K, giving

    pY,    wY/(qa),    wY/t.                                      (10)

In particular at `e=t=1` the divisibilities follow already from `(q,a)=1` and `p≡1 mod 4a`: the second identity gives `q|Y` and the pin gives `a|Y`. This needs neither `4|a` nor `p≡1 mod v`.

**Application.** In REM §§3–3.1 take `q=f`, `t=1`, `ρ=5`, `w=(f+5)/(4v)`, `a=(w+1)/5`. For the arbitrarily large f there, take `f>80v`. We have `v≡3 mod 4`, `v≡1 mod 5`, `f≡−1 mod 16`, `f≡1 mod 5`, so `w≡−1 mod 20`. In particular `4|a` and `e=1`. Since `4a<f≤H` and f is prime, REM (7) gives `p≡1 mod 4a`, hence (10). Also `p≡1 mod 16v`, so `Y≡va≡0 mod 4v`. Thus (9) pays on Q. In both triples `pY` is the only p-multiple for p sufficiently large: `p∤XY`, and `w<p`. The triples are distinct: `Y=qX/5` by `q+4v=5K`, so the small denominator `wY/(qa)=wX/(5a)` in (10) is strictly less than X, whereas `XY/D=qX/(4v)>X` in (9).

Finally `p≡1 mod 80v`, so `u=(p+w)/f≡0 mod 20` and `Q=4vu−1≡−1 mod 80v`. Both tests (2) pay with `E=Q`. Type I is (9) again, with denominators `X,pfX/5,fX/(4v)`. In II the tuple is `(5,f,4v,u/20)`; both diagonals `Q,4f·4v·(u/20)−1` tend to infinity with p at fixed small data. The force here is the **particular** excess, parity and p pins. Neither (9) nor (10) obtains such a site at an arbitrary prime. The screens of §0 still apply: the families use the signed prime seed, no extra even multiplier is forced or used by the general tests, and there is no composite or (★) lower bound.
