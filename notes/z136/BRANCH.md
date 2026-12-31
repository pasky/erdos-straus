# BRANCH — mixed prime-square donors and the price of changing grade

## §0

Result: Outside the elementary `p+1` exit there are exactly two divisibility tests for paying by regrading a mixed donor, and on selected soluble inputs even **all** mixed donors fail both tests (conditionally); at 2521 one mixed donor is isolated among the full pivot orbits of all donors and payments under the §5 moves.

Label: PROVED elementary §§1–3 and §5's separation tests (compare [HSUPPLY](../z113/HSUPPLY.md) §7); §4 CONDITIONAL on Dickson for fixed admissible lists of affine forms, using Dirichlet and quadratic reciprocity. §5 finite exclusion: CERTIFIED for the specified source against the other 197 donors and nine payments at 2521 (author Python trial division; independent Opus A Python/SymPy and Opus B C/Python engines).

Scope: Prescribed prime `p≡1 (8)`. At the primes constructed with `G=(p²−1)²`, §4 excludes even the paying `u|v` switch of [WEDGE](../z135/WEDGE.md) on **any** of its eligible Y inputs, not just symmetric ones. §5 allows unbounded pivot words and iterated switches but restricts the intervening orbits. Neither result excludes arbitrary changes of denominator. No ES proof or disproof, no priority claim.

Review: Hostile cross-lab [Opus A](../../data/z136/xreview/REVIEW_BRANCH_OPUS.md) `016ecf073` and [Opus B](../../data/z136/xreview/REVIEW_BRANCH_OPUSB.md) `85b9a92f6`, both ACCEPT-WITH-FIXES on `6832dccd9`. Both checked §§1–5 by hand including the sign and pivot arguments, replayed the author script and independently checked §5's full source cut. A also compared §1 against brute force at six small primes and tested §4 signs on 906 payments. B enumerated all 207 solutions at `4/2521²` via the least denominator without the §5 bound, checked (1)–(4) and all six grades on all 198 donors. No priority audit or numerical realization of §4; post-review fixes not separately reviewed.

Triage: BARRIER-SCOPED / METHOD-CX. STATUS delta: none.

**Actual exit.** From `4Dabc=a+p b+p² c`, one of `ab,bc` dividing `(p²−1)/4` pays at p, with **no** retention of a denominator required. The first is a WEDGE cancellation; the second changes to the other type. The issue is not just that one chosen donor can miss. Under Dickson, for each fixed product of affine forms (in particular any fixed power of `p²−1`) there are infinitely many soluble hard primes (here `121 mod 840`, least nonresidue as large as prescribed) with arbitrarily many donors yet no payment with even two of its three primitive letters funded by that product. For an unrestricted exit one needs more than donor supply and regrading.

## 1. The symmetric branch

Use positive integers throughout. By a donor mean a solution of `4/p²` not obtained by multiplying all denominators of an ES solution by p. Its three denominators, in order of p-valuations 2,1,0, are exactly

    p² Z, p A, T,        Z=Dbc, A=Dac, T=Dab,
    4Dabc=a+p b+p² c,     (a,b)=(b,c)=(a,c)=1,  p∤Dabc.              (1)

Here D is the common gcd; `a,p b,p² c` are the primitive integer share numerators, i.e. proportional to the reciprocals with gcd one. This is the mixed branch of [AMPLIFY_EXCEPTION](../../AMPLIFY_EXCEPTION.md) Prop. 3.4 and [PROPAGATION_CLOSURE](../../PROPAGATION_CLOSURE.md) §3. For completeness, choose a p-free T, `C=4T−p²>0`, and write the other denominators in ratio U:V in lowest terms. Splitting `C/(p² T)` shows `UV|p² T`, `C|U+V`, since `(C,pT)=1` and `(UV,U+V)=1`. Every prime factor of T has Jacobi +1 at C (reciprocity from `−C≡p²` at odd primes, and `C≡7 (8)` if T is even). But `(UV/C)=−1`. Thus exactly one copy of p occurs, and `(p/C)=−1`. Orient the two coprime letters as `a,p b`; then `c=(a+p b)/C`, `D=T/(ab)` give (1), including all coprimalities by reduction. The equations conversely verify the triple.

In [BILATERAL](BILATERAL.md) (1), the specialization `k|T²` is in bijection with (1): reduce `k/T=a/b`, so `ab|T` and `a+p b≡0 mod C`. Conversely `k=D a²`. Define

    r=(4Z−1)/p=(b+p c)/a,     F=4A−p=(a+p² c)/b.
    Cr=p+4Db²,       rF=1+4pDc²,        CF=p³+4Da².                  (2)

All of `C,r,F` are positive p-units `≡3 (4)`. These identities follow by substitution. With `χ=(·/p)` we have

    χ(ac)=χ(T Z)=χ(C)=−1,                                           (3)

using `4Z≡1 mod p` and reciprocity. The *input* `p²` is an odd square, but its extra letter p has `(p/C)=−1`. Replacing that letter throughout (1) by an odd square `s²` with `(s,C)=1` would make `(s²/C)=+1`, contradicting the same Jacobi calculation for `a+s² b=C c` with `ab|T` and `4T=s⁴+C`.

## 2. Two changes of face

The Y input of BILATERAL for this k has

    R=r+4Dc²,   N=(pR+1)/4=A r,   R b=c+a r².

Indeed in its (3) take `(e,f,t,u)=(c,a,b,1)` and D unchanged. This is a genuine [WEDGE](../z135/WEDGE.md) (1) input: `r≥3`, `(r,Dbc)=1`, `4Dcb−p r=1`. The inverse word `w=c/(a r²)≡−1 mod R` is over budget by **exactly r**. For the two one-sided returns to X compute directly

    g=N² w=D²ac³,     (1+16g)/R=F,            (p+F)/4=A,
    h=N/w=Da²r³,      (1+4h)/R=B=4rT−p,       (p+B)/4=rT.            (4)

For instance `(r+4Dc²)F=1+4Dc²(p+F)` and `(r+4Dc²)(4rT−p)=1+4Da²r³` by (1)–(2). Neither `N|g` nor `h|(rT)²` can hold: each requires r to divide a number coprime to r (`Dc²` or `Db²`). These are two readings of the same shortage, not an obstruction to a different word. The first X value A is already present after dividing the denominators of (1) by p. The second is present after **one** share pivot, replacing `a,p b,p² c` by `p a r²,b,p c` (the denominators become `Z/r,p A r,rT`). Labels here need not be in the short X range.

## 3. Changing the grade and even the common gcd

A regrading keeps just the three p-free primitive letters `a,b,c`, up to order, allowing an arbitrary new gcd. Thus we ask for positive integral d and

    4dabc=p^i a+p^j b+p^l c,     (i,j,l) a nonconstant binary triple.

These are exactly the possible grades for a payment: at least one ES denominator is a multiple of p, not all, and no exponent can exceed one. Indeed if it did the largest exponent would occur twice by cancellation; the remaining denominator X would leave at least `4/(p(p+1))>2/p²` since `4X−p≥1`. With d the gcd, the primitive formula follows e.g. by splitting after the unique p-free slot (Type II) or the unique p-multiple (Type I), as in [ALLOY](../z135/ALLOY.md) §2. Conversely the identity gives denominators `p^{1−i}dbc,p^{1−j}dac,p^{1−l}dab`.

**Proposition.** Put `P₂=(p²−1)/4`. Unless some prime `3 mod 4` divides `p+1`, a regrading exists iff

    ab|P₂      or      bc|P₂.                                      (5)

The first gives `(0,1,0)` with `d=D−P₂/(ab)` (positive by the identity); the second gives `(1,0,1)` with `d=(p+r)/(4bc)`, integral since `p r=4Dbc−1`. Thus the second is a dual, Type I switch. The exception already pays: `q|p+1, q≡3 (4)` gives `p=4·1·((p+1)/q)·((q+1)/4)−1−(p+1)/q`, the ★ identity.

**Proof of necessity.** For `(0,1,0)` subtract (1); for `(1,0,1)` multiply the new sum by p before subtracting. This gives exactly the respective divisibilities. For `(0,1,1)` subtraction requires `4ab|p−1`. For `(0,0,1)` the difference is `(p−1)(b+p c)=a r(p−1)`, requiring `4bc|p−1`. For `(1,j,0)` reduce the two equations modulo a and c: `a|p^{1+j}−1`, `c|p^{2−j}−1`. Hence `ac|p²−1`, impossible by (3) outside the exception: a negative prime of `p²−1` must divide `p+1` and be `3 mod 4`, by reciprocity. ∎

**The dual exit can be necessary on the given input.** At `p=2521` use `(a,b,c,D)=(17,4,91,23366)`. Here `C=111`, `r=13495`, `bc=364|P₂`, giving `d=11` and denominators `4004, 17·91·11p, 748`. But `ab=68∤P₂`. The `ab` exit is WEDGE with `u=1`, and no other WEDGE presentation of this `(C,k)` could pay: `f u²/t=k/T=17/4` is reduced by [WEDGE](../z135/WEDGE.md) §4, hence `u=1`.

In fact any paying `u|v` switch from that note, even **outside** this symmetric branch, supplies a payment with two primitive letters whose product divides `(p²−1)²`. In WEDGE's notation `g=u, h=f u²` and `4B h e t=h+e+p t` by (4) there. The letters `h,e,t` are pairwise coprime by (1)–(2) and §4 there, and `h t=f u² t|(p²−1)²` by `4 f t u|p²−1`. The extra u is **not** assumed to divide WEDGE's D. It does exactly in the symmetric case: `T=D f t u`, `k/T=f u²/t=a/b` reduced, so `ab|T` iff `u|D`. Then the cancellation condition `4 f t u²|C+1` in WEDGE §4 implies `4ab|p²−1`, giving precisely the first branch of (5).

By contrast mere pivots preserving the labels and D can never pay, as already follows from HSUPPLY §7. Here `a=(b+p c)/r<p c` since `b=(p r+1)/(4Dc)` and `r≥3`; thus `4Dabc>p(a+b+c)`, violating its (9). Changing D is substantive.

## 4. A simultaneous obstruction on all donors

**Theorem (CONDITIONAL on Dickson).** Fix a positive integer J and any product `G(p)` of a positive integer and finitely many nonconstant integer affine forms, with repetitions allowed and positive slopes. For infinitely many primes `p≡121 mod 840`:

* ★ holds (`p=4uBC−u−B` for positive integers `u,B,C`), and (1) has at least J distinct donors;
* **no** ES solution has a pair of its three primitive p-free letters with product dividing `G(p)`.

The least quadratic nonresidue can be required to exceed any fixed bound. Taking `G=(p²−1)²` kills (5) and the general WEDGE cancellation. There is no exceptional `p+1` exit for this choice: such a q would itself give a ★ payment with two letters 1 (the two outer letters 1 and `(p+1)/q`, and the third primitive letter 1). Thus no regrading at all works, on **any** donor.

This is an instance of the fixed-menu character obstruction of [POINTWISE_SIZE](../../POINTWISE_SIZE.md) Thm C. Even with the third letter unrestricted and J donors and ★ planted simultaneously, **only affine forms** need prime residuals here, not the higher-degree polynomials produced by substituting moving divisors in the remaining equations. Nor do we invoke Dickson for a family growing with p.

**The sign to exclude.** In a payment the two primitive letters of equal grade have negative product in χ. Indeed for letters U,V of equal grade and third letter t, the equations are

    U+V=tL,     4dUV=p+L    or    4dUV=pL+1.

In both cases `L≡3 (4)` and every prime of UV has the same Jacobi sign at L as at p by reciprocity (`L≡7 (8)` when UV is even). But `(UV/L)=−1`. Thus if every prime of G apart from p is χ-positive, a funded pair `u,v` must have different grades. Write u at grade zero, v at grade one, and m for the remaining letter. Necessarily

    f m=u+p v,      f=4duv−δ,       δ=1 or p,      χ(m)=χ(f)=−1.   (6)

Indeed m pairs in grade with u or v, and `χ(fm)=χ(u)`. We will exclude (6).

**The affine factors.** Remove factors p (they cannot fund any letter), absorb integer contents into the constant, and coalesce repeated primitive forms. Write the remaining distinct forms as `L_i(p)=a_i p+b_i`, `a_i>0, b_i≠0`. At each prime ℓ prescribe a positive integer model value `z_ℓ` for p which is a unit square modulo ℓ (at 2 use `1 mod 8`), with `121 mod 840` imposed at its prime powers, and with no `L_i(z_ℓ)=0` as integers. For n such forms and constant factor g, take as prefix all primes through `ℓ₀=max(7,2n+1,g,a₁,…,a_n)`. Outside the prefix avoid all the roots of the `L_i` modulo ℓ: every slope is a unit and `(ℓ−1)/2>n`. Set

    h_i=∏ ℓ^{ord_ℓ L_i(z_ℓ)},       Q_i=L_i(p)/h_i.

Thus the `h_i` are fixed integers supported on the prefix. We shall impose enough digits there and up to an arbitrarily large **fixed** cutoff M, and take all `Q_i` prime. The p-free inventory is then

    W ∏ Q_i^{e_i},

where W is the fixed constant times the corresponding powers of `h_i` and the `e_i` are the multiplicities. For large p these primes are distinct and larger than M. All inventory primes are positive in χ: for `Q_i` use `h_i Q_i≡b_i mod p`, taking M large enough to include the prime factors of all nonzero constants here. Every nonzero integer of absolute value at most M has χ positive.

**Large letters need no further prime values.** There are only finitely many possible pairs of rational polynomials `u(p),v(p)` from this inventory, since the exponents are bounded. Suppose `Q_i|uv`. We show that (6) forces m to be a bounded rational constant modulo p, contrary to its sign. All bounds below depend only on this fixed inventory, not on M or p.

First `f≫p`, since `Q_i|f+δ`. For `δ=1` this is immediate. For `δ=p`, `Q_i|a_i f−b_i`; equality `a_i f=b_i` would make f a fixed positive integer at most `|b_i|`, excluded by its sign (take `M≥|b_i|` for every i). Since `Q_i≍p`, the bound follows. If `4uv≥2p` then `f≥2uv`, so `m≤(1+p)/2`; otherwise `u,v<p/2` and still `m≪p`. But (6) reduced at `Q_i` gives

    m ≡ −(u+p v)/δ ≡ H_i   (mod Q_i),

where the fixed rational `H_i` is obtained by evaluating at `p=−b_i/a_i≠0`. Exactly one of the coprime u,v contains `Q_i`, and the other does not vanish there: distinct primitive forms with positive slopes have distinct roots. Thus `H_i≠0`. Write `H_i=A_i/B_i` in lowest terms. For sufficiently large p, `Q_i` is coprime to `a_i,B_i` and every fixed denominator involved. Then `B_i m=A_i+j Q_i` with j an integer in a fixed bounded range. Hence

    B_i h_i m ≡ A_i h_i+j b_i   (mod p).

Only finitely many constants occur. The right side cannot vanish because m is a p-unit. Taking M large enough for these constants and denominators excludes `χ(m)=−1`. There is no circular choice: the form list, W, all rational polynomials and the bounds for j were fixed by the initial prefix, using only signs of the initial constants.

**Small letters.** Otherwise `uv|W`. Add the finitely many forms `u+p v` for coprime ordered pairs with `uv|W`. Choose a positive K with `K∤W` and all `L_i(−K)≠0`. Increase M beyond `ℓ₀,W,K` and `2n′+1` where n′ counts all forms including p and the new ones. This also covers every slope and leaves the original prefix products `h_i` unchanged. At every ℓ through M freeze exact valuations also for these new forms at the same `z_ℓ`. Demand a prime residual for each after dividing by its fixed part supported through M. Since `χ(u+p v)=χ(u)=+1`, that last prime is positive as well. This excludes every negative factor f in (6).

**Planting the witnesses and applying Dickson.** The previous prescriptions fix one progression by CRT. To plant donors, choose a positive integer t with no `L_i(t)=0`. For each donor take a fresh sufficiently large prime A and then a fresh sufficiently large prime Q with

    Q≡3 (4),   Q≡−t² mod A;       prescribe p≡t mod A, p≡−A mod Q.

Dirichlet supplies Q; take `A>t,M` and avoid integer roots `L_i(−A)=0`. These prescriptions give `C=Q, a=A, b=1, c=(p+A)/Q, D=(p²+Q)/(4A)` in (1). Take all Q distinct. For ★, `K∤W` means exactly that `u−K v≠0` on the coprime small list (a zero would have `v=1,u=K`); in particular `K≠1`. Take a further sufficiently large prime `q≡−1 mod 4K` and prescribe `p≡−K mod q`: then with `y=(p+K)/q` we have `p=4K·((q+1)/(4K))·y−K−y`. Consistently, `(K/q)=1` by reciprocity and the supplement at two, so `χ(q)=(−K/q)=−1` and `χ(y)=−χ(K)=−1` since `K<M`. Thus the ★ letters `1,K,y` furnish no funded pair. Take `A>W`, so also `u−A v≠0` in the small list. Take the new moduli successively so large that none divides any of the evaluations of p or the affine lists at its prescribed value (at t, −A, or −K respectively).

On the resulting progression all residuals are integer affine forms of positive slope in its parameter. At each prime dividing the progression modulus none vanishes modulo that prime, by the frozen valuations or the extra prescriptions. At any other prime, larger than M, each excludes at most one class (take M also above the original slopes), so the tuple is admissible. Discard duplicates; proportional primitive forms of positive slope coincide. Dickson now gives the claimed infinitely many primes. ∎

## 5. Even iterated changes of donor: a finite cut at 2521

Here there is **no** hypothesis on primes. Use all positive rational triples of `4/p` obtained by dividing the denominators of *any* solution of `4/p²` by p and applying any permutations and share pivots. These are the orbits of the mixed seeds and all ordinary ES payments. A pivot interchanges one normalized share with the sum of the others, preserving the ratio of the others. We allow arbitrarily many of the following transitions within this union:

* change orbit keeping one denominator or one ratio of two different slots, even up to multiplication by an arbitrary integer power of p;
* move between any two seeds with a common **label** on these cards. At a p-free slot part w record every positive integer among `4w−p,4w−1,(4w−1)/p`, i.e. all X,S,Y readings (without short-range restrictions). At a payment use the p-free parts of all three denominators. At a donor use `T,A,Z,rT,rA` and also record C itself. This includes all five labels `C,F,r,R,B` of §§1–2. A path may visit a seed by undoing its pivots. The card rule does not extend to labelling arbitrary rational points along a pivot walk.

**Example.** At `p=2521`, take `(a,b,c,D)=(8,207,145,960)`. Here `(C,r,F,R,B)=(3599,45719,4451879,80781719,290728947239)`. This seed is isolated under these rules: no transition reaches another seed's orbit, in particular none pays. Both tests (5) miss, and `p+1=2·13·97` has no boundary exit. The source is selected: [Opus B](../../data/z136/xreview/REVIEW_BRANCH_OPUSB.md) §1 reports it was the **only** one of 198 donors for which these screens excluded every transition (EVIDENCE, B's all-source run only). A surviving candidate does not prove a transition for any of the other 197. Allowing unrestricted rational intermediates for two slot resplits instead would reach any target trivially (HSUPPLY §11).

**Unbounded cut.** Use [HSUPPLY](../z113/HSUPPLY.md) §7 (8), spelling out the invariant. At a mixed seed label the indices `0,1,2` by the letters `a_i=a,b,c`, respectively, and similarly use the primitive p-free letters and their grades at a payment. Throughout the orbit the primitive integer share numerators and their sum have the form

    u_i=p^{e_i}a_i L_i²,          Σu_i=p^h 4D a₀a₁a₂ L₀L₁L₂,
    p∤L_i,   (L_i,D)=1,   (a_i L_i,a_j L_j)=1  for i≠j,

where all roots `L_i` are odd, initially one. Indeed the pivot at i replaces its numerator before renormalization by `(u_j+u_k)²/u_i`, so the new root is the p-free part of `p^h 4D a_j a_k L_j L_k−p^{e_i}L_i`, still odd and coprime off p to `D a_j a_k L_j L_k`; only p-powers renormalize, and the sum changes by the factor `(u_j+u_k)/u_i` before renormalization. In particular every `e_i+e_j` has invariant parity.

A ray match needs two individual matches of letter squareclasses, since the p-free parts of the two ratio terms in lowest terms are `a_i L_i²,a_j L_j²`. At slot i the p-free part in lowest terms is

    D a_j a_k L_j L_k / L_i.

Its dyadic valuation is fixed. For an additional slot veto suppose an odd prime ℓ other than p divides the fixed base `D a_j a_k` on one side and not the matching base on the other. On the other side it must divide one of the two complementary roots. This is impossible if it divides that side's own slot letter. Also, when a root vanishes modulo ℓ the other two share numerators are units summing to zero, so their negative ratio must be a square. Thus for the proposed slot i on that other side at least one of

    −a_i a_j p^{e_i+e_j},    −a_i a_k p^{e_i+e_k}

must be square modulo ℓ, tested already at the seed. These necessary conditions hold regardless of pivot lengths or p-power adjustments.

**Finite enumeration.** For (1), `r C F=C+p F+2p²+p³ r` by (2). Hence `min(C,F)≤2p^{3/2}`: otherwise division by `rCF` gives `1<1/4+(p+1)/(6p^{3/2})+1/(6p)<1`. For each C through this bound try all ordered coprime pairs `ab|T` and recover c; for each F likewise `ac|A` and recover b. For ordinary payments try the least `p/4<x≤3p/4` and `ij|p x`, `(i,j)=1`, `4x−p|i+j` as in §1. The 198 distinct mixed donors and nine payments give no other matching card or ray candidate. Every paid slot misses by dyadic valuation (source `6,9,9`, payments at most 2); among the remaining donors the 17 dyadically matching slot pairs all fail the odd-prime veto in one direction or the other.

Replay (author engine):

```
(ulimit -v 800000; timeout 30 uv run --offline --no-project python -B scripts/z136_branch.py)
```

**Screens.** F1 is (3), with the mixed/scaled distinction essential. For F2 even the analogous mixed donors at numerator eight exist at 131 and 241: replace 4 by 8 in (1) and take respectively `(1,2,1,1089)` and `(1,23,88,316)`. They cannot uniformly descend; neither (5) nor a pivot is asserted to work there. F3 uses an indivisible prime p and its character throughout, not a transfer at 4545. F4 uses both types, not ★ or a fixed gcd as a necessary condition at 409,2521,3361. No averaging, exclusion of near-square inputs or assumption about the availability of ordinary solutions enters the prescribed-p test. What is missing is a way to force a genuinely new choice of letters and denominator at a prescribed prime, or another exit when both divisibilities fail.
