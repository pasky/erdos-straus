# CLASP — when can the factors of an active shift pay elsewhere?

## §0

Result: Simultaneously for all primitive `hp+v`, `hv≤X^.001`, outside `O(X^.998)` primes `X<p≤2X`, a solution sharing a prime `>X^(5/12)` in **any denominator**, or sharing a divisor `>X^.95` in their lcm, requires one of the exact coincidences (2) below. For `h,v≡1 (4)` this requires the NF1 payment on that very shift. For `h>v` in these classes, even a prime `>X^.45` shared with any NF1 modulus forces it. On balanced inverse-five residuals, even allowing the last large Type I slot of [SKEW §9](../z133/SKEW.md), the number of bad **pairs** `Q,m∈(Y,1.1Y]` is `O(Y^1.996)` (unconditional upper bound; no lower bound for the pair family; no power saving asserted on SKEW's fixed-gap locus). Under §4's prime hypothesis, both unrestricted minimum debts three and arbitrarily long initial shift exclusions coexist with this all-slot veto and a disjoint ★ hit.

Label: §§1–3 PROVED relative to the Elsholtz–Tao prime parametrization as in [z78 WILD_ES §6](../z78/WILD_ES.md), quadratic reciprocity and the elementary divisor bound. §5 CERTIFIED only at `p=1,354,779,721`, for the two primes Q,m, activation through price five, both debt minima, all-slot and NF1-modulus exclusions and the displayed ★; the NF1 exclusion on inactive shifts uses the elementary sign argument below. Both engines and coverage are specified in §5. §4's simultaneous prime supply CONDITIONAL on the quantitative bivariate Schinzel hypothesis stated there; also CRT, Dirichlet and quadratic reciprocity. The algebra of the two minima uses [SKEW §§7–8](../z133/SKEW.md) and [PUSH §1](../z132/PUSH.md) as credited below. No effectivity or priority claim.

Scope: All positive triples of both types, including p-slots of unbounded relative height. The exceptional set can contain a prescribed prime. The trap varies both factors; **not** a deletion estimate on SKEW's fixed gap, nor a deduction of its prime supply from a one-variable hypothesis. No exclusion of unrelated payments or proof or disproof of ES.

Review: cross-model hostile Claude Opus, [REVIEW_CLASP_OPUS](../../data/z134/xreview/REVIEW_CLASP_OPUS.md) at `04a634424`, ACCEPT-WITH-FIXES on note and script `5ec693cb8`. §§1–4 and §5 reductions checked by hand, author script replayed and the fixed-prime claims independently checked (report §§1–3 and Appendix; §5 below). Type I parametrization taken from TRYHARD/ET; no independent SKEW audit, prime-supply verification, numerical check of the asymptotics or positive controls for reviewer parts E/F. Review fixes here not separately re-audited.

Triage: BARRIER-SCOPED (reuse of factors of active shifts).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The incidence estimate is an upper bound at primes. The activation in §4 requires negative signs at Q and m, impossible for a coprime odd square.|
|F2 numerator eight|The exact exclusions use `e,f≡3 (4)` where indicated and the ties `4acd−1,4acd−p`. In §5 the ★ coefficient `5103` is odd. No payment claim at 8/131 or 8/241.|
|F3 composite zeros|The denominator list uses primality of p, not available at 105 or 4545. No assertion about their representations.|
|F4 restricted primes|No universal ★ or López assertion (409,2521); both types without the single-field restriction are counted (3361). At 2521 the inverse-five factors `11,191` are not in the balanced asymptotic construction; see the actual Type II retention in SKEW §5.|

**Exit tested.** At the soluble prime in §5 every solution avoids all negative prime factors of the first active shift in every denominator and NF1 modulus. Counting over inputs is only for the obstruction; there is no exchange of large factors between shifts, inference of a class from the sign alone or required separation from a square.

## 1. Exact coincidences

Take `X<p≤2X` prime, `p≡1 (4)`. For any solution use the usual positive Elsholtz–Tao coordinates `a,b,c,d,e`, `a≤b`, `a+b=ce`, with `a,b,c` pairwise coprime ([TRYHARD §2](../z113/TRYHARD.md)):

```
       equation                  denominators
 II    4abd=p+e                  abd, pacd, pbcd
 I     4abd=pe+1                 acd, bcd, pabd.                         (1)
```

In II, `e≡3 (4)` and `abd≍X`, since `e≤a+b≤2ab`. In I put `f=4acd−p`; then

```
       ef=4da²+1,             bf=pa+c,              e,f≡3 (4).
```

In particular `acd≍X` since `f≤p+2` by `a≤b`, `c≤2b`. The lcm is `pabcd` in either case.

Take `N=hp+v`, `(h,v)=1`, `hv≤X^.001`. Call the following **coincidences** (allow either order of a,b, recomputing f in I):

```
 II    ha=vc,       he=v,        h(4da²+e)=v;
 I     va=hc,       ve=h,        hf=v,        hvf=v²+4dh²c².           (2)
```

**Theorem.** There is an exceptional set `E_X` of primes in this dyad with `|E_X|≤X^.998` for sufficiently large X. For `p∉E_X`, for **every** such shift and **every** solution, if `gcd(N,pabcd)` has a prime `>X^(5/12)` or exceeds `X^.95`, that solution has a coincidence. In II even a prime `>X^.01` suffices.

For `h,v≡1 (4)` only the first entry in either row is possible: reduce the others modulo four. By primitivity the first entry sets `(a,c)=(v,h)` in II and `(a,c)=(h,v)` in I. Thus the respective factorizations are

```
       N=b(4hvd−1)        or        N=b(4hvd−p).                       (3)
```

These are actual NF1 payments ([TRYHARD §2](../z113/TRYHARD.md)). In particular, if *both* divisor tests `M|N`, `M≡−1 or −p (4hv)` miss, every solution avoids the indicated large overlaps. The divisor in (3) is not necessarily the shared prime. The distinction matters: retaining b is automatic on the corresponding line. For other dyadic classes we keep (2), not a claim that every exception to non-retention gives (3).

## 2. Counting the overlaps

We exclude (2) and count primes with a remaining overlap. Work first with h,v fixed and dyadic boxes of coordinates of (1). In §2 only, A,B,C,D,E,K denote scales of a,b,c,d,e,f, respectively. In §2.3 W is a residue numerator, not a scale. All numbers used as divisibility targets have polynomial size in X. Throughout `X^o(1)` pays for divisor choices of nonzero integers, dyadic subdivisions and constant factors. A modulus Q below is any **divisor** of N, not necessarily prime. It is coprime to `hpv`. When counting choices of Q through a specified other nonzero multiple we do not need to sum independently over the interval of Q.

### 2.1 Type II

Here `ABD≍X`. Suppose `Q>X^.01` divides one of `a,b,c,d`.

* For `Q|d`, fix a,b and `e|a+b`. Then `Q|he−v≠0`. There are `O(D/X^.01)` multiples of an eligible Q in the d-box (zero if d is too small), and p follows.
* For `Q|a` or `Q|b`, again `Q|he−v≠0`, so `e≥Q/h`, `c≪Bh/Q`. Fix a,d. With `Q|a`, select Q among the divisors of a. With `Q|b`, for each c select Q among the divisors of `ha−vc≠0`, using `a+b=ce`. In either case for each c, e runs in one class modulo Q through `e≪B/c`. Thus per a,d the count is

      ≪ X^o(1) ∑_{c≪Bh/X^.01} (1+B/(c X^.01)) ≪ B X^(−.009+o(1)).

  Now `b=ce−a` and p are determined.
* For `Q|c`, fix a,d,e; then `b≡−a (Q)` so `Q|h(4da²+e)−v≠0`. Count multiples c of Q up to `4B/e`, then recover b and p. The cost per a,d summed over e is `≪B X^(−.01+o(1))`.

This costs `≪X^(.991+o(1))` per shift. With none of these overlaps the gcd with the lcm is at most `X^.04`.

### 2.2 Type I: the free coordinate and the common multiplier

Here `ACD≍X`. For fixed a,d, choose `ef=4da²+1`; then c is free, `p=4acd−f`, `b=ce−a`.

* If `Q|c`, `Q>X^.01`, then `Q|hf−v≠0`, and counting multiples c costs `≪C X^(−.01+o(1))` per a,d.
* If `Q|b`, `Q>X^(5/12)`, and `C≥X^.01`, then `Q|ve−h≠0` by (1). As e is a unit modulo Q, `ce≡a (Q)` costs `≪C X^(−.01+o(1))` likewise.
* If `Q|d`, `Q>X^(5/12)`, write `d=d₀Q`. By (1), `Q|ve−h`, and hence `Q|hf−v` by `ef=4da²+1`. The numbers `r=(ve−h)/Q` and `t=(hf−v)/Q` are positive since neither is zero and `Q>h,v`. Then

      4hv d₀a²=ht+vr+rtQ,         min(r,t)≪√(hvD) A/X^(5/12).

  Fix c,a,d₀ and the smaller of r,t. If this is r, `t(h+rQ)=4hv d₀a²−vr>0` leaves only divisor choices; the other case is symmetric. Relative to `ACD` the count costs at most

      X^(o(1)) √(hvD) A/X^(5/6) ≪ X^(.0005+1−25/24+o(1)),

  since `D≫X^(5/12)` and `AD≪X`.

### 2.3 Type I: either leg, including the unrestricted large slot

Take `Q>X^(5/12)` dividing a or b. Put `g=0` for a and `g=hc` for b; in the latter case we can assume `C<X^.01`. Since `Q|ve−h`, we have the following **simultaneous** residues:

```
     va = g+sQ,       ve = h+rQ,          hvf = W+tQ,
     W = v²+4d g².                                                     (4)
```

Indeed `va≡hc` for `Q|b` and `hvf≡v²ef (Q)`. We have `s≠0` and `r≠0` by (2), and `t≠0` by the last two I entries of (2). In particular `g≪X^.011=o(Q)` so `s>0`, `s≪vA/X^(5/12)` and `D≪X^(1+.001−5/12)`. Substitution in `ef=4da²+1` gives

```
     j=4dh s²−rt,              jQ=ht+Wr−8dhgs.                        (5)
```

This j cannot vanish. If it did, multiplication of the second identity by r would give `4dh²s²+Wr²−8dhgsr=0`, impossible since this is `4d(hs−gr)²+v²r²`.

Fix a dyadic box, then **c,d,s**, not Q. We can complete in `X^o(1)` ways after fixing **any one** of r,t,j:

1. For r use `h+rQ | h[v²r²+4d(gr−sh)²]`, from `(h+rQ)(W+tQ)=h[v²+4d(g+sQ)²]`. For t use `W+tQ | h[v²t²+4d(gt−sW)²]`. Neither resultant vanishes; the chosen nonzero slope then determines Q from the divisor.
2. For j use `rt=4dh s²−j≠0` and the linear equation for Q in (5).

If `min(|r|,|t|)≤X^.4` we are done: the total cost is `≪ACD X^(.001+.4−5/12+o(1))`. Otherwise `W≪D X^.022≪X^.607` (enlarging constants at the displayed exponents), so both r,t are positive and

```
     min(E,K) ≫ X^.399 Q,             max(E,K) ≪ D A²/(X^.399 Q).
```

Since `max(E,K)≫A`, (4)–(5) give

```
     |j| ≪ D X^.023 max(E,K)/Q²
          ≪ X^(.023+2−.399−3·5/12) = X^.374.
```

In this last estimate the term `8dhgs/Q` costs `≪D X^.013 A/Q²`, absorbed as indicated. Fix j to finish. This argument uses no height restriction on `bcd` or `pabd`.

### 2.4 Type I: the lcm

Suppose `gcd(N,abcd)>X^.95` but none of the preceding large individual overlaps occurs. Then `Q₀=gcd(N,abd)>X^.94` and `Q₀|ve−h≠0`. Thus `e≥Q₀/v≥X^.939`, giving `f≪A X^.061` by `AD≪X`. Moreover `Q=gcd(N,d)>X^.10` since the gcds with a and b are each at most `X^(5/12)`.

Fix c,d and a divisor Q of d in this range. As in §2.2, `Q|hf−v≠0`, so `f≥Q/h` and there are `≪K X^(−.099)` choices of f in its box. For each, `4da²≡−1 mod f` permits `≪X^o(1)(A/K+1)` choices of a: f is odd and coprime to d, and there are at most two roots per prime power. This saves at least `X^(.038−o(1))` relative to `ACD`. Here e, b and p follow from the chosen coordinates.

This proves the theorem: all the per-shift costs are `≪X^(.991+o(1))`, and the number of shifts is `≤X^(.001+o(1))`. ∎

### 2.5 Even the NF1 moduli

**Extension.** For `h>v`, `h,v≡1 (4)`, enlarge the exceptional set within the same bound. Suppose a **prime** `Q>X^.45` divides N and one of the two NF1 moduli of a solution, namely `4dcu−1` in II or `4dcu−p` in I for `u=a,b`. Then outside the enlarged exceptional set the solution has a coincidence (2), hence (3) on N. These moduli include the NF1 divisors with arbitrary positive coprime parameters in [TRYHARD §2](../z113/TRYHARD.md), by its reconstruction and both orders of the legs in (1). We again count in the absence of (2).

**II.** Write w for the other leg. Since `4dcu−1 | pc+u`, we have

    Q | hu−vc,     Q | 4vdc²−h,     Q | 4hdu²−v.

The last two right sides are nonzero by parity. If `C<X^.01`, fix c,d and select Q from the second condition. The first, nonexact by assumption, forces `hu≥Q` since `vc=o(Q)`, so the number of u in its dyadic range of scale U is `≪Uh/Q`. Allow all w in its range. This costs `≪X^(.561+o(1))` by `ABD≍X`.

If `C≥X^.01` and `u=a`, fix a,d and use the third condition for Q. The first then costs `≪1+C/Q` choices of c and there are `≪B/C` choices of e. If `u=b`, fix a,d,e instead. Since `(he−v)c≡ha (Q)`,

    Q | 4hdv a²−(he−v)².

Since `h>v≥1` and `(h,v)=1`, there is a prime dividing h, and the right side is nonzero modulo every such prime. For each such Q the second condition gives at most two classes of c. Use `EC≪B` and recover `b=ce−a`. Both costs are `≪X^(.99+o(1))`.

**I.** We have `Q|vu−hc` since the modulus divides `pu+c`, and `Q|4dh²c²+v²` by substituting the two residues. For `C≥X^.01` fix a,d,e as in §2.2. If `u=a`, choose Q among divisors of f. If `u=b`, then `Q|(ve−h)c−va`, so

    Q | (ve−h)²+4dh²a².

Again there are at most two classes of c. This saves `X^(.01−o(1))`. For smaller C and `u=a` fix c,d, choose Q from `4dh²c²+v²`, and use `va≡hc (Q)`, `va≥Q` since equality over the integers is excluded and `hc=o(Q)`. There are `≪Av/Q` choices of a and then only divisor choices of e.

The remaining **large modulus**, `C<X^.01`, `u=b`, needs different coordinates. Define integers

    zQ=4dh²c²+v²,     rQ=vc e−(hc+va),     tQ=h²c f−v(hc−va).

Indeed `f=4dac−p` yields the last congruence, and `rQ=vb−hc`. We have `r≠0` and `t>0` since `h>v`. Substitute into `ef=4da²+1` and cancel to get

    rtQ + v(hc−va)r + (hc+va)t = v z a².

Fix a,c,z and either r or t. The other variable times `hc+va+rQ` or `v(hc−va)+tQ` is now fixed and nonzero (the two displayed linear factors equal `vce,h²cf`). Divisors determine Q and hence d up to `X^o(1)` choices. We have

    z ≪ D X^.022/Q,        min(|r|,t) ≪ X^.012 A√D/Q,

by `min(E,K)≪A√D` and the formulas above. Thus `D≫X^(.45−.022)`. Relative to `ACD` the count costs at most

    X^(.034+o(1)) A√D / X^.9 ≪ X^(.034+1−.214−.9+o(1)).

This is enough to sum over all shifts. ∎

## 3. What remains of both orientations of a split?

Fix coprime `h,v≡1 (4)` with `h>v` and put `κ=h+v`. In this section and §4 Q and m are distinct primes with

```
    hp+v=κ Qm,       Q,m≡3 (4),       Q,m≡1 (hv),       p≡1 (4hv),      (6)
```

and all prime factors of κ positive in `χ=(·/p)`. Then `χ(Q)=χ(m)=−1` by reciprocity: `χ(Q)=(−hv/Q)=−1`. Thus **every** negative divisor of the shift has one of the two forms `dQ,dm` with `d|κ` (take Q,m larger than κ). Since `κ≡2 (4)`, every **odd** d is at most `κ/2<hv−1` (use `hv≥5`, `h+v≤hv+1`). No divisor of `κQm` is `−1 mod 4hv`, and this excludes `−p mod 4hv` too.

Take `Q,m∈(Y,1.1Y]`. Unconditionally, at most `O_{h,v}(Y^1.996)` pairs satisfying these prime conditions have a solution sharing *even one* of Q,m in any denominator or NF1 modulus. Indeed `p≍_{h,v}Y²`, so §1 and §2.5 apply on a bounded number of dyads; each p gives at most two ordered pairs. This is an absolute upper bound, **not** a relative assertion on the prime family without a supply theorem. It does not exclude all the pairs on a curve such as `m=Q+L`.

Thus even **multiples** of negative labels are unavailable as NF1 divisors, at arbitrary prices, after the deletion. This does not require prescribing the factorization of `(p+Q)/4` or its partner.

### 3.1 Actual unrestricted minima at inverse five

Take `(h,v)=(5,1)`. Then (6) is the all-one branch with `Q,m≡11 (20)`. We use the debt convention of [SKEW §8](../z133/SKEW.md): at `x=(p+k)/4`, `0<k<p`, one tests either type at all `F|x` and roots `u>0`, `k|T+4Fu²`, `T=p` in II and `1` in I. The debt is `u/(u,x/F)`. Put

```
      n=54,       k=(nQ+1)/5,       x=Q D,       D=6(m+9)/20.
```

These are integers, `4x−p=k`, `D<.4Q` and `0<k<p` for large Y. The displayed full-credit lift `F=D/6, u=18Q` has debt three: `5k=1+9·6Q`, as in [PUSH (3)](../z132/PUSH.md). A debt one would give an ES completion at x by the two-unit split (equivalently [SKEW (1)](../z133/SKEW.md) and its I analogue), excluded after §3's deletion.

In **both** orientations, outside at most `Y^(1+o(1))` further pairs, no lift of debt two exists. Here are the details adapting SKEW §8.1. Write `u=2A, x=FAV` with V odd. In II substitution of `p≡4FAV (k)` and cancellation of the unit `4FA` gives `4A+V=Hk` for some positive H.

* `Q|F` is impossible since `4A+V≤4D+1<k`.
* If `A=Qb`, write `5V=H+iQ`, `20b=54H−i`. Negative i forces `H>Q`, `b>D`; zero requires H even while V is odd. Positive i is even, giving `V>2Q/5>D`.
* If `V=Qb`, write `20A=H+iQ`, `5b=54H−i`. Negative i again forces `b>D`; zero requires b even. Positive i gives `ib=b(54H−5b)≥40`: by concavity check `b=1` and `b=⌊(54H−1)/5⌋`. At the latter endpoint the products for `H=1,2,3` are `40,63,64`; for `H≥4` already `b≥43` there. Hence `D≥Ab>2Q`.

In I we have `k|16F A²+1`. According as Q divides V,F,A, use `nQ≡−1 (k)` to obtain

```
    16D²=w(ik+C),       C=−1, n, −n²,      respectively,
```

with `w=F(V/Q)²,(F/Q)V²,FV²` respectively. In the middle case `ik=16(F/Q)A²−n` is greater than `−k` and nonzero mod 4, so i is positive in all cases. For **fixed m** choose `w|16D²`. Then `k|16D²/w−C` determines Q up to divisor choices. The target is nonzero, including when `C=n` by the same nonzero check. This costs `Y^(1+o(1))` over m, and likewise on reversal. Thus the two minima really are three; the argument does not assert an attained minimum on a prescribed curve.

## 4. A first activation of arbitrary prescribed price in this class

Fix h,v as in §3, any integer `J≥hv`, and any auxiliary modulus M, **before** Y grows. Assume the following bivariate quantitative Schinzel hypothesis only for the fixed list below: a finite list of pairwise nonproportional irreducible nonconstant integral polynomials in two variables, positive and of polynomial growth tending to infinity on the boxes in use, with no prime dividing their product at every integer pair, takes simultaneous prime values at `≫Y²/(log Y)^t` integer pairs on those boxes (`t` the list length, axes of lengths comparable to Y after fixed affine substitutions). It suffices to have `≫Y^(2−η)` pairs along an unbounded sequence for any fixed `0≤η<.004`. No such estimate is asserted as known.

**Conditional trap.** There are arbitrarily large hard primes `p≡1 mod M` satisfying (6) such that:

1. Of all **primitive** shifts `ap+b` with `ab≤J`, only `hp+v` is active (has a negative divisor). Neither NF1 test pays through J; not even at any price with any negative divisor of that shift as the NF1 divisor.
2. No denominator or NF1 modulus of any solution is divisible by Q or m. For `(5,1)` both unrestricted debt-three minima of §3.1 occur.
3. There is a disjoint ★ hit.

This adapts [SKEW §7](../z133/SKEW.md) to two independent variables and general h,v. Set `p=(κQm−v)/h`. Use the polynomials

```
     Q, m, p,    (ap+b)/(a+b)    ((a,b)=1, ab≤J, (a,b)≠(h,v)).       (7)
```

Here are the progressions making (7) admissible. Choose a cutoff B larger than the total degree, all primes of M, all primes of the displayed denominators and `20J`. At odd primes through B set `Q=m=1` to sufficiently high precision, and at 2 set `Q=3,m=1/3` to sufficiently high precision. In all cases p is 1 locally. Thus we can arrange `p≡1 mod lcm(M,840,1,2,…,4J)` and (6)'s classes. The normalized shifts are units locally by the chosen exact factors. Take sufficient extra precision beyond every division for integrality of all coefficients after substitution. These congruences also make every prime through `2J` positive in χ.

Additionally choose a fixed integer `R>J` and a sufficiently large prime `P>B`, `P≡−1 (4R)` by Dirichlet. At P put `Q=1, m=(v−hR)/κ`; thus `p=−R`. All entries are units at P for P large since `aR>b` in the shift list and `hR>v`. Use CRT to write Q,m in these progressions with the same positive step. This plants ★ by `p=4R C B′−R−B′`, `C=(P+1)/(4R)`, `B′=(p+R)/P`.

Every remaining prime exceeds the total degree and divides none of the leading coefficients of the substituted forms, so the product cannot vanish everywhere modulo it. Before substitution the nonlinear polynomials up to scalar are `u Qm+w`, `uw≠0` by exclusion of `(h,v)` and primitivity. All are irreducible over the rationals by primitivity in one variable over the polynomial ring in the other, and pairwise nonproportional by the distinct shift ratios (including ratio zero for p). Invertible rational affine substitution preserves these properties; admissibility excludes content. Apply the hypothesis with `Y<Q,m≤1.1Y`, delete the diagonal and the pairs of §3 and, for inverse five, §3.1. The deletions have smaller order than the assumed supply.

For every other listed primitive shift, the factors of `a+b` have positive sign, as does the full shift since `χ(b)=1`. Thus the single remaining prime has positive sign too. With `p≡1 mod 4ab` as arranged here, either NF1 hit there would need a divisor `Z≡−1 mod 4ab`, giving `χ(Z)=(−ab/Z)=−1` by reciprocity. For the separate finite example where this congruence on p fails at `ab=4`, it suffices that either required class for Z is `3 mod 4` (see §5). Common factors of a,b in any nonprimitive hit can simply be cancelled as Z is coprime to them. On the active shift apply §3, including §2.5's stronger conclusion on all multiples of the negative labels. This proves all assertions. ∎

## 5. One ordinary prime, without the prime-tuple assumption

**CERTIFIED (one input only).** The assertions 1–3 of §4, with `J=5`, `(h,v)=(5,1)`, occur at

    p=1354779721 ≡1 (840),      Q=33391,    m=33811,
    5p+1=6Qm,      p=4·12·5531·5103−12−5531.

Here `p≡1 (4ab)` for `ab=1,2,3,5`, so inactivity excludes NF1 as in §4. For `ab=4` we have `p≡9 (16)`, not 1. But either NF1 class `Z≡−1,−p (16)` is `3 mod 4`. Hence `Z|ap+b` would give `χ(Z)=(−ab/Z)=(−4/Z)=−1` by reciprocity, also impossible on an inactive shift. This sign deduction, not an exhaustive NF1 search on inactive shifts, completes the exclusion through price five.

Author's Python engine [scripts/z134_clasp.py](../../scripts/z134_clasp.py) at `5ec693cb8`, replayed unchanged by Opus:

```
ulimit -v 850000; timeout 90 uv run --offline --no-project python -B scripts/z134_clasp.py
33391 16905 10143 2451322
33811 16695 10017 2416811
```

The engine checks primality and activation by trial division and Euler's criterion; at the two §3.1 levels it enumerates all `F,A,V` with `x=FAV` for debts `y=1,2`, `u=Ay`, `(V,y)=1`, and checks the exhibited debt three. In each row q denotes one of Q,m. The three counts following q cover:

* Least denominator x divisible by q. Every least denominator is `p/4<x≤2p/3` since at least one slot is a multiple of p. With (1) this least slot is `abd` in II and `acd` in I (a p-slot cannot be least). Test all `T|x²` for `4x−p | T+x` or `4x−p | 4T+1`; `T=da²` would work in the respective types.
* II with `q|c`: `e≤2ab/q≤(p+e)/(2q)` implies `e≤p/q`. At each such e, `x=(p+e)/4`, `T=da²|x²` would have `qe|T+x`.
* I with `q|b`: then `a=5c+s q`. Zero s forces `(a,c)=(5,1)` and `f≡4 (5)` dividing `5p+1`, impossible. Enumerate `s c≤2p/(3q)` for positive s, or `|s|a≤10p/(3q)` for negative s, using `acd≤2p/3`. Run d through the least-slot interval, require `ef=4da²+1`, `b=ce−a≥a`, `q|b`.

The additional `moduli` test uses §2.5: `q|100dc²+1` in I, `q|20du²−1` in II, with u either leg. Enumerate `dc≤2p/3` or `du≤p/2` by fixing the smaller coordinate and solving the linear or square congruence in the larger (`q≡3 mod 4`); then use (1) in the least-slot interval. In II the upper cutoff `abd≤p/2` follows from `e≤2ab`. These tests use no asymptotic threshold.

**Independent coverage.** Opus wrote and ran a separate Python engine `indep.py` (source in the [review Appendix](../../data/z134/xreview/REVIEW_CLASP_OPUS.md), `04a634424`, results in its §3). For this p alone, part A used deterministic Miller–Rabin, factorization and Jacobi symbols for primality, the split, signs and primitive activations through five, and checked ★. For **both** q, C checked coprime divisor pairs at every multiple of q in `(p/4,3p/4]`; D checked the II `q|c` range `e≤p/q` by divisor pairs where q does not already divide x; E reordered the I `q|b` progression loops and checked zero s separately. F used a square-root table and tested the two NF1 moduli in both types; G enumerated root classes modulo k and checked debts 1–3 for every coefficient in both types at both levels. No forbidden hits, and a Type II debt-three lift at each level. The independent enumeration checks the conclusions, not every intermediate count in the author's engine.

**Gap.** Even on the first active product the two orientations need not give a new divisor in the required class, or force any of their negative primes into a paid denominator. In §4 the separate solution uses a larger price and avoids those primes. The count proves no restriction at a single hypothetical ES failure, where there are no paid denominators to count. The missing positive step is to force a fresh payment when all these links fail, not merely to find a fresh negative factor.
