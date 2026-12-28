# CUTS — moving seams, rigidity near a rational ray, and fan surgery

## 0. Result

Result: A sharp gap and shrinking-band exponent near half obstruct retention of an outer product on FLOW survivors, but a two-frame fan move releases it and pays both types almost always; for any fixed one-input arithmetic tree there are pairs of eight-run inputs that beat it.
Label: PROVED (relative to `notes/z116/WINDSEMI.md` §§1–3,6–8, ET and `NEAR_SQUARE.md` §1; §§4–7 also Hilbert irreducibility, Chebotarev, Dirichlet, Bombieri–Vinogradov; §§8–10 also EISEN, MINWIND, PNT, Burgess–Vinogradov and stated winding inputs; §§11–14 also FLOW at `b880ef9ed`, Montgomery density, Siegel–Walfisz, smoothed explicit formula and inherited lower tails as specified; §§16–17 also `Z60_LOPEZ.md` Lemma 7, Siegel–Walfisz, BT, §7 here and its inputs); EVIDENCE (examples). No external priority claim.
Scope: §§11–13 count primes with **any one** ES denominator near a **fixed** rational slope; §14 gives actual integral fan cuts under specified arithmetic conditions, not their supply at every p. §16.3 separates radii at one denominator, not globally; §17 concerns a prescribed tree with one supplied input. No ES proof.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [CUTS](../../data/z120/xreview/REVIEW_CUTS_OPUS.md), [CUTS2](../../data/z120/xreview/REVIEW_CUTS2_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §§11,14 survivor statements use FLOW §9.2 at b880ef9ed, not needed in §§11.1–13. In §12 𝔐 denotes the six hard classes, but the proof of (11) needs only p≡1 (24). For the other constants equality occurs at 41 with (18,24,2952) and 5 with (2,4,20).
> * §14.2's transfer requires the proof-internal atom counts of z79 LOWER_TAIL (Theorem L's Z_I lower tail and the atoms in the proof of J as in the three-quarter paper), not just the bare theorem statements. In J use s=3 and the hit-prime count Z; the paper’s X is z79’s Y.
> * §7 carries all branches simultaneously, without requiring tests to stabilize. For a polynomial part P and small ε, ⌊P+ε⌋=⌊P⌋+⌊{P}+ε⌋; use fixed denominator residue classes and the eventual sign at a tie. After clearing a polynomial denominator D the gcd output ±Γ·g₀/D is again rational with eventual sign. In §7.4 C=12X·C′ gives P≡−11 mod X independently of u_n.
> * In §17 the converse uses U₇’s f≡7 (8); the radius corollary uses §14.1’s converse and uniqueness of coprime-normalized II from gcd(2u,w)=1.

Triage: BARRIER-SCOPED (§§4–7,10–14,17); METHOD-CX (§§1,16.3)
STATUS delta: proposed §1D if promoted: Among primes p≡1 (4), for any fixed rational α>1/4, outside finitely many explicit ET parameter rays, |x−αp|≤H for any denominator of any triple requires p=O_α(H²), and occurs at most at H^{1+o(1)} primes; dyadic exponent 1−ξ attained up to subpower factors in power bands 0<ξ<1/6 even on 1 mod any fixed M. At α=1/2 no exceptions; (23/22)(|2x−p|+1)²≥p+1 on 𝔐, constant attained.

| Screen | Outcome |
|---|---|
| F1 odd squares | The width-one one-turn premise with full fractional denominators fails (`WINDSEMI` §6). |
| F2 8/131, 8/241 | 131 lies outside our range. The relation `4r²r′≡−1` and the chart multipliers use 4, not 8. At shift 11 the two splices below have multiplier `r′` odd on `p≡1 (8)`; 241 has no such pair. |
| F3 4545 | No inference from mere odd winding to one turn, or from I to II at composites. The excluded valuations and prime character in §§4–6 use primality. |
| F4 branch tests | §3 switches to I at two of the fourteen (★) zeros. 3361 does not meet the two-input test. §14's j=1 fails at 2521; j=2 pays there. |

**Guide.** Start with §2 for the cut, §§11–13 for the rational-ray theorems (independent of the word arguments), §14 for the positive fan transformation. §§3–7 separate one supplied input from two; §§8–10 distinguish a large supply at a prescribed prime from a useful supply. §§16–17 give a U₇ involution link, but also witnesses of U₇ and radius two isolated from every other ES triple under prescribed bounded arithmetic. `EISEN` = `notes/z114/EISEN.md`, `MINWIND` = `notes/z115/MINWIND.md`; the prime ET normalization is as in `CONDITIONAL_ES.md` §1 (c,D ordered as in `WINDSEMI` (2)). Throughout p denotes a prime `1 mod 4` unless explicitly stated otherwise.

## 1. Resolving four crossing cuts

Use `WINDSEMI` conventions: `A^t=[[1,0],[2t,1]]`, `B^t=[[1,−2t],[0,1]]`. A nullword is a cyclically alternating product equal to I, positive if its exponents are positive; legal runs have exponents in `(1/p)ℤ`. Width one means every contiguous subproduct has entries in `(1/p)ℤ`. At a prime `p≡1 (4)` write the eight-run input starting at B, giving the **actual** exponents:

    (i/p, pk, j/p, u, v, l/p, s, r).

Set `d=(4uv−1)/p`, `e=(4rs−1)/p`; both are positive integers `≡3 (4)` by width. In the integral charts of §7 the matrix identity is

    [[p,−2v],[2u,−d]] A^l [[−e,−2s],[2r,p]] = B^(−j) A^(−k) B^(−i).

Its bottom-left and diagonal equations give

    k=ue+dr−lde,    jk=r(v+s)−vle,    ik=u(v+s)−sld.

Hence `z=v−dj=ei−s=(e−d)/(4k)`, nonzero since `d∤v`. By reversal take `z>0`. Put

    A₀=p−4uj=(4uz−1)/d,    B₀=4ri−p=(4rz+1)/e,
    t=r−kB₀=(dB₀−1)/(4z),  w=u+kA₀=(eA₀+1)/(4z).

All four are positive integers. Thus `u+t=dl, r+w=el, A₀+B₀=4zl, ri=uj+zl`. Finally `h=4ijk−i−j=p(v+s)−4vls>0` by the upper-right equation.

For five successive alternating runs of exponents `(a,b,c,f,g)` we can contract to `(a+cf/D,D,g+bc/D)` with `D=b+f−4bcf` when positive (matrix multiplication). Around the eight centers c the D's are `t,−h/p,w,z,−t,h/p,−w,−z`. For a positive contraction multiply each of the three consecutive adjacent products of the resulting six-run list by p, as in `WINDSEMI` §§1,8. By substitution these are the following triples (cyclic order immaterial), always summing reciprocally to `4/p`:

| center | denominators | integrality |
|---|---|---|
| `i/p` | `puv, vl, uvl/t` | `t ∣ v l²` |
| `j/p` | `prs, sl, rsl/w` | `w ∣ s l²` |
| `u` | `prs, ri, rsi/z` | `z ∣ r i²` |
| `l/p` | `pik, pjk, pijk/h` | `h ∣ pijk` |

For the divisibilities use `u+t=dl, r+w=el, s+z=ei` and `(t,d)=(w,e)=(z,e)=1`. Any integral triple gives a legal positive six-run word by `WINDSEMI` §1 (not necessarily literally the contracted exponents). At `p=241` use the reversal of `WINDSEMI` §7's example: `(i,k,j,u,v,l,s,r)=(1,16,1,57,37,2,161,61)`, `d=35,e=163,z=2,t=13,w=265,h=62`; no integrality test passes.

In fact the fourth contraction **never** pays. We have `p∤h` by `h=p(v+s)−4vls` and the input hypotheses, while `h≥2ijk`. The other three may have genuine debt. This motivates moving the interior rays instead of just contracting.

## 2. A moving-interior surgery with two fixed exterior powers

This cut works on **any** input nullword over the two positive rational shears of `WINDSEMI` §1 with a cyclic seam `A^r B^(i/p)`, `i,r` positive integers, `p∤ir`. We keep the seam **exactly** and replace everything between its ends by four positive runs. Their product is therefore precisely the old interior product in `SL₂(ℚ)`. This is not a trace-bounded loop substitution in the integral two-tape graph. We may change the fractional positions, the tape type and the projective directions. All exponents, including the new ones, are in `(1/p)ℤ`.

Write `x=ri, B₀=4x−p` and suppose `B₀>0`. Here and below a list starts at the fractional B.

**Seam lemma.** The following two lists give all legal outputs with this seam. For each divisor `V|x`, test the indicated congruence:

* **I:** `4rV≡−1 (mod B₀)`. Put `s=(pV+i)/B₀, u=rs/V, l=x/V`. Output `(i/p, u, V, l/p, s, r)`.
* **II:** `V≡−i (mod B₀)`. Put `w=(i+V)/B₀, k=rw/V, u=x/V`. Output `(i/p, pk, V/p, u, w, r)`.

Indeed `B₀` is prime to `x`. In I, `e=(4rV+1)/B₀` is integral, `s=ei−V` is positive and `V|rs`; `u+r=el`, `4rs−1=pe`. Use `WINDSEMI` (3). In II, `V|rw` and `4ikV−i−V=pw`; the adjacent products or `WINDSEMI` (1) check closure. Conversely §2 there gives precisely the displayed positions for the second fractional run (a same-letter fraction across r would require `p|r`). In I use `(3)` to get `uV=rs, u+r=el, V+s=ei`, giving `V l=x` and the test. In II the opposite-product equalities give `Vu=x, Vk=rw`; the remaining equality gives `4ikV−i−V=pw` and hence the test. The tests coincide if `p≡1 (B₀)`.

At the §1 seam the positive contraction at u tries **just** `V=z` before allowing rescaling: `4rz+1=eB₀`. Without fixing the two exterior powers it could still pay at `z∤x` if `z|ri²`. Now the lift `V` can be a completely different divisor of `x`. At a *second* input with seam `A^{r′} B^{i′/p}` with `r′i′=x`, try the common integer `V=rr′`. This succeeds in I whenever

    rr′ | x,       B₀ | 4r²r′+1.                                    (1)

It also succeeds in II if `p≡1 (B₀)`. In particular with `C=x/(rr′)` the standard `WINDSEMI` (2) coordinates `(a,b,c,D)` are

    I:   ((pr+C)/B₀, r, C, r′),
    II:  (C, r, (C+r)/B₀, r′).

These pay with integral denominators `(pDab,Dac,Dbc)` and `(Dab,pDac,pDbc)` respectively. The supplied word need not already be a six-run solution; the other input supplies a factor, not a preselected target trace.

**Where the difficulty went.** With arbitrary `r|x` this is still the tied modulus. For example `rV|x²` in I, and in II the congruence is `rV≡−x`. Conversely each divisor of `x²` factors into two divisors of `x`, giving the unrestricted window tests (compare Liu II, Zenodo 25677214, Lemma 2.1; no input from its distribution or lifting claims). A genuinely supplied seam fixes one factor, and (1) no longer tries all divisors. We next show there is a family where *two* supplied words suffice but a single one cannot generally be used even by algebraic formulas unrestricted to this window.

## 3. Unbounded shifts, and the sharp split at 11

**Inputs for (1).** Fix `t≥2, t≡2 (3)` and put

    B₀=(4t³+1)/3,      l=(t+1)/3,      z=t²,     A₀=(4t²−1)/3.

At `p≡1 (4)` take *any* divisor `r>t` of `x=(p+B₀)/4` with `r≡t (B₀)`. It gives the following width-one eight-run input of §1:

    k=(r−t)/B₀,    i=x/r,     u=1,   j=x−zl,   d=3,
    v=3j+z,        e=3+4kz,    s=ei−z.                                 (2)

Indeed `B₀≡3 (4)`, `x≥r≥B₀+t>zl` and `p>x`. The fractional numerators `i,j,l` are positive and less than p. By substitution `4v−1=3p, 4rs−1=pe` and the three equations for `k,jk,ik` in §1 hold, proving the matrix identity by determinant one (`k≠0`). The gaps satisfy the width test of `WINDSEMI` §6; the four positive A steps give winding at least one and strictly less than two. Now **any two** such r and r′ with `rr′|x` meet (1) by `4t³+1=3B₀`, with unbounded `B₀` allowed. We do not claim a uniform supply of these divisors.

**For the rest of §§3–7 take `t=2`, so `B₀=11`.** Here `l=1,z=4`. At `p≡1 (8)` all four contractions of *every* such input fail: `x,i,r,j,v,s,k` are odd, `t=2,z=4,w=1+5k` are even. Nevertheless the two-word move applies to any two coprime such r's; the `(i/p,r)` seam survives exactly. We quantify a case where **no other one-input algebraic menu** escapes either in §§4–6.

**Exact arithmetic test.** At `p≡1 (264)` put `K=(p+11)/12=XY`, `X≡2, Y≡6 (11)`. Then `x=3K, r=X, i=3Y`; these are admissible inputs since X is odd. Exactly one of the following holds:

1. After deleting all occurrences `1 (11)` from the prime factorization of K, the multiset of residue classes is `{2,6}`. In this case **no integral ES triple at all can contain x**.
2. A divisor of X outside `{1,2}` mod 11 or of Y outside `{1,6}` mod 11 exists. A single such factor lets one produce both lists of §2 keeping this seam.

To prove it use base 2 in the units mod 11 (order 10). In case 1 the available factors of x have log classes `−2,1,−1` plus zeros, one of each nonzero class. Signed products with each factor used at most once give logs between `−4` and `4`. Yet a completion requires `−1` of log 5: use `(11y−px)(11z−px)=(px)²` and `p≡1 (11)`. In case 2 a divisor of X with log j supplies among divisors of K the logs `±j, ±(1−j)` by complementation in X and K. For `j∉{0,1}` these include 2 or 4 (check the eight residues). In Y use inversion. Log 2 gives the needed `V≡4 (11)`; log 4 does too after multiplication by 3. These are divisors of `3K`, as required. If no such factor exists then every prime of X is 1 or 2 mod 11, and there is exactly one 2 (two would give divisor class 4). Similarly for Y, proving exhaustiveness. Compare `notes/z84/WORD_SIGN.md` §2 for a *different* classification at 11, involving a negative HJ word and, on the outer side, a nonresidue p mod 11.

For instance `p=1358281=12·13·8707−11`, `X=13`, is in case 1. At `p=9526441=12·13·79·773−11` take `r=13,r′=79`, giving both types. Both primes are `1 mod 9240`.

## 4. A one-word / two-word separation

**Theorem.** Fix any positive integer M and any finite list of nonzero polynomials `F(P,X,T)∈ℚ[P,X,T]`. There exists a reduced progression contained in `1 mod lcm(M,9240)` with the following property at a relative density one of its primes p. There are `≫ log log p` **distinct primes X** giving words (2) at `t=2,r=X`, such that:

* At each individual X there is **no** ES triple for which all three denominators occur among the roots of the listed `F(p,X,T)`, allowing the choice of polynomial and root separately in each of the three positions. This holds even with arbitrary selection and **without** retaining any rays, the seam, the width, the window, or the branch of the supplied word.
* At this very p **any two different members** of the supplied set give legal six-run outputs **of both types** by the same rational formulas in §2. Both outputs include `x=(p+11)/4`.

Thus an arbitrary fixed finite menu of algebraic readings of one input can fail simultaneously on many independent one-turn inputs, while a two-input splice has no misses on their distinct pairs. A finite list of algebraic functions of all the run entries is included if the expressions are algebraic on the family (2): these entries lie in `ℚ(P,X)` and the coordinates satisfy polynomial equations there. This includes a bounded number of rational substitutions with arbitrary tests among finitely many branches, including ordinary projective extraction from any six supplied run centers (`WINDSEMI` §8). It does not include even one arbitrary integer-factor request, a variable-length rational procedure, or an algorithm free to select *another* word. This is a distinction between the data, not a complexity lower bound for ES.

We prove the theorem in §§5–6. Compare `notes/z115/MINWIND.md` §3 (a rational menu from a single K4). Its unit argument alone would not suffice here: the zero fibre has degree-one units and some of the dangerous polynomial triples **do** satisfy the required identities. Both the specialization and the elementary shift-11 obstruction matter.

## 5. Polynomial obstruction at the split shift

Work over `R=ℚ[X,Y]` with `P=12XY−11`. For any finite list of polynomial triples in R, there is a fixed integer L divisible by 11 such that none gives an integral positive ES solution at sufficiently large prime values `p=P` with

    X,Y>0 integers,   X≡2, Y≡6 (11),    XY≡1 (L),                    (3)

**provided** the reciprocal identity already holds in `Frac R`. Nonidentities are handled in §6. We may enlarge L throughout: for any finite list of nonzero rational constants we may ensure that X and Y are units at all their numerator and denominator primes and that the constants are quadratic residues modulo p, by reciprocity and `p≡1 (L)` with L divisible by 8. This does **not** make X,Y squares modulo p. For instance `p≡−11 (X)` gives `(p/X)=(X/11)=−1` for the odd X of (3).

**No polynomial triple through the common x.** If the polynomial triple contains `x=3XY`, one has identically

    (11y−Px)(11z−Px)=(Px)².

The first factor has form `λ P^a X^b Y^c`, `0≤a,b,c≤2`, and the other has scalar `9/λ`, by unique factorization. At a positive integral success both factors are positive integers. Hence `λ,9/λ` are positive integers, by the choice of L, so `λ∈{1,3,9}`. Modulo 11, dividing the first factor by `px` would require `−1` to equal `λ X^{b−1} Y^{c−1}/3`. The log in base 2 on the right is represented in `[−4,4]`, impossible. This is only a polynomial obstruction: splitting X or Y nonalgebraically can make the very same x pay.

**Reduction to polynomial ET data.** Here are details to avoid assuming integrality of those data at specialization. By the P-valuation of the identity, at least one of the three nonzero polynomials is divisible by P. At a successful large prime specialization not all three can be: their reciprocals would sum to at most `3/p`. If one, the P-order is one; if two and either order exceeds one, both do by cancellation. That is impossible since `4/p−4/(p+3)>2/p²` for `p≥5`, and the third denominator is at least `(p+3)/4`. Divisibility in R implies integer divisibility at the specialization here and below since p avoids all fixed rational denominators.

Strip off P once wherever present. At any other polynomial prime the maximum multiplicity in the three stripped polynomials occurs at least twice, again by the identity. Thus they can be written `abd, acd, bcd` in R, giving the common minimum multiplicity to d and any excess to the shared factor of the maximal pair. Rational scalars can be absorbed (for scalings `x₁,x₂,x₃` multiply `a,b,c,d` by `1/x₃,1/x₂,1/x₁,x₁x₂x₃`). Put the exceptional denominator first: the stripped one in I, the unstripped one in II. Then

    I:   4abcd=P(a+b)+c,        II:   4abcd=a+b+cP.

Here `a+b≠0` since a and b have the same sign at success. Take `deg a≤deg b`, total degrees. At specialization `abd,acd,bcd` are integers; a,b,c have like signs and `d>0`.

In II put `f=4acd−1`; this is nonresidual modulo p at success by the ordinary prime ET parametrization and `NEAR_SQUARE.md` Lemma 1.3 (it is four times a stripped denominator minus one). In I, `e=(4abd−1)/P` is polynomial since `P∤c`, so `abd` specializes to a p-unit. Neither `acd` nor `bcd` can vanish mod p: that would force c to vanish and all three actual denominators to be p-multiples. The product of the three stripped values has square class d, as it does for the ordinary integral ET tuple giving the same triple. Thus d is nonresidual by Lemma 1.1 there. We use these facts for the *actual* prime triples, not for hypothetical integral specializations of all polynomial factors.

In both branches `deg(acd)≤2`. For I use `ce=a+b`, `deg e=deg(abd)−2` (e is nonzero). For II, `c(4abd−P)=a+b` gives `deg(abd)≤2`: otherwise `a,c,d` are constant and `fb=a+cP` is impossible by degree. Also `deg c≤deg b`. Now the nonresidual observation applies to **units** modulo P: in I use `4abd=1+Pe`, in II `f(4bcd−1)=1+4Pc²d`. In `R/(P)=ℚ[X,X⁻¹]` a unit has form `λX^j`. For a representative of degree at most two, `|j|≤2`. Even j is excluded by (3). Thus after interchanging X,Y if necessary (the residue pair is now ordered either way), the relevant polynomial **d in I or f in II** must be

    λX+κP,        λ∈ℚ* , κ∈ℚ.                                       (4)

**I.** Set `f=4acd−P`, so `fb=aP+c`, `fe=4a²d+1`; f specializes to a positive integer because `acd` is an actual denominator. We treat (4) for d.

* For a,c constant, `f=4acλX+(4acκ−1)P` divides `aP+c`. Its P coefficient must vanish by degree and comparison of the X term. Thus `f=F X`, `c=11a` by evaluating the divisibility at `X=0`, and `b=12aY/F`. Here F is a positive odd integer by (3). We have `4abd=(P+FX)12Y/(11F)`, so `F|12` by (3) and p large, and `11|12Y+F` since X,Y are units at 11. Neither `F=1` nor 3 works at `Y=2,6 mod 11`.
* Otherwise `κ=0`, and exactly one of a,c is linear. For a constant, `fe=4a²λX+1` forces `deg f≤1`, so `c=3Y/(aλ)+C`. If `C=0`, then `acd=3XY`, excluded. Otherwise `f=4aλ C X+11` forces `e=1/11`, impossible by `4abd=1+p/11` at success.
* For c constant the linear a is a unit mod P and hence a multiple of X or Y. For a multiple of X, f depends on Y and cannot divide `4a²λX+1`. For `a=μY`, `f=(4μcλ−12)XY+11`: if nonconstant, setting XY equal to its nonzero root leaves `4μ²λXY²+1` nonconstant, impossible. Otherwise `acd=3XY` again.

**II.** Now (4) holds for f, with `fb=a+cP`.

* If `κ≠0` and `1−11κ≠0`, `f+1` is irreducible by linearity in Y and coprimality of the coefficients. So `a,c` are nonzero constants mod f, forcing `f|P+z` for constant z, impossible by degree and the X term.
* If `κ=1/11`, write `f+1=Xg`, `g=λ+12Y/11`. In the quotient by f, `Xg=1` and `a/c=−P=11λX`. Since a,c,d split the two factors X,g of `f+1`, the only possibilities for `a/c` in `Frac R` are `Q X, Q/g`, `Q=11λ` (the quotient by f is a Laurent ring). For `Q/g`, `b/c=12Y/g` by substitution, hence `abd=3XY`, impossible. For `Q X`, `Q>0`, `b/c=11`, and

      4acd=X(Q+12Y)/11,      4bcd=(Q+12Y)/Q.

  Thus Q is an integer by (3), divides 12, and is a multiple of four by the first displayed value (X odd). Neither 4 nor 12 gives `Q+12Y≡0 (11)` at `Y=2,6 (11)`.
* If `κ=0`, write `F=λ`, `H=FX+1`. Then F is a positive odd integer, since `FX=4acd−1` at success. Here `a/c=11 H^s` with `s∈{−1,0,1}` by splitting H and setting `X=0` in `a+cP`. At `s=1`, `4bcd=(12Y+11F)/(11 F)`, impossible modulo 11. At `s=0`, `4abd=12Y H/F, bcd=abd/11`. At `s=−1`, `4abd=P+12Y/F, bcd=H abd/11`. In both latter cases `F|12` by (3), and `11|H`: in the last case reduce `4bcd` after multiplying by `11 F` to get `12Y H²≡0 (11)`. But `F X≡−1 (11)` fails for `F=1,3` and `X≡2,6`.

This completes the polynomial obstruction. Every enlargement of L concerned only finitely many constants of the input polynomial triples and their fixed factorizations.

## 6. Realization on prime inputs

Substitute `P=12XY−11` in each polynomial in §4. This preserves nonzeroness by algebraic independence. Factor over `ℚ[X,Y,T]`, clearing numerical denominators. For the linear factors in T take their rational-function roots in `Frac R` in lowest terms; form all triples from the **polynomial** roots, and prepare (3) for them. Enlarge L so `12L` is a multiple of `lcm(M,9240)`.

We can force the following exclusions by a single pair of congruences `X≡a, Y≡b (W)`, where `L|W`, `a≡2, b≡6 (11)`, `ab≡1 (L)` and `a,b,12ab−11` are all units modulo W. Start with such a pair modulo L, then use fresh primes not dividing the running modulus:

1. For each irreducible factor of T-degree ≥2, use Hilbert irreducibility to specialize X,Y to integers with the T-polynomial irreducible of the same degree, `XY(12XY−11)≠0`. The transitive action on its roots contains a derangement (average fixed point count one, identity fixes more than one). Chebotarev gives arbitrarily large primes where the polynomial has no root in the residue field, avoiding the leading coefficient, discriminant and `XY(12XY−11)`. Impose that specialization modulo one such prime to prevent any integral output from this factor.
2. For a rational root with denominator in `ℚ[X]` having a nonconstant irreducible factor H other than X, force `H=0` and numerator nonzero modulo a fresh prime, with X,Y and P nonzero. Indeed specialize Y to a nonzero integer so H stays coprime to the numerator and P (avoid finitely many exceptions by resultant). Apply Schur's theorem on prime values **dividing** a nonconstant polynomial to H, avoiding also its constant term and the finitely many bad resultant primes. This forbids an integer value.

Restrict X to be a sufficiently large prime in its progression and Y sufficiently large compared with X, say `Y>X^C` with C fixed large depending on the finite lists. Then no nonzero polynomial in X,Y on the lists can vanish, by dominance of its leading term in Y (and then in X). Include here factors independent of T, denominators, and cleared nonidentities. A rational root whose reduced denominator has positive degree in Y cannot be integral either: divide over `ℚ(X)[Y]`. The polynomial part has bounded-power denominator in X, whereas the nonzero remainder fraction is `O(X^{O(1)}/Y)`, smaller than the reciprocal of that bound for C large. This leaves only denominators proportional to positive powers of X. For each such root with numerator N exclude the `O(1)` classes `Y mod X` where `N(0,Y)=0 mod X`, since this is a fixed nonzero polynomial and X is a sufficiently large prime. This single bounded list of exclusions suffices. Section 5 now forbids all remaining triples.

**Many simultaneous words.** Take the fixed reduced progression `p≡12ab−11 (12W)`. In `N<p≤2N` let X range over primes above a sufficiently large constant, `X≡a (W)`, `X≤N^η` with `0<η<min(1/5,1/(C+2))`. Count those dividing `K=(p+11)/12`. Then `Y=K/X` automatically lies in the prescribed class and `Y>X^C`. On this progression the count has mean `λ+o(1)` and variance `O(λ+1)`, where `λ=Σ_X 1/(X−1)∼(log log N)/φ(W)`. Indeed use the PNT in the fixed progression for the last estimate, and for each first or distinct second moment use CRT at `12W X` or `12W X X′` with extra residues `p≡−11`. Bombieri–Vinogradov in the usual maximum-residue form gives total error `O_A(N/log^A N)` for arbitrary fixed A before normalization, since the moduli are `O_W(N^{2η})` and each is used at most twice. The prime count in the fixed progression can be normalized with the same arbitrary-log precision. Each excluded `Y≡y (X)` requires `p≡12X y−11 (X²)`; the expected number lost is `O(1)` by the same estimate at `12W X²` and convergence of `Σ_X 1/φ(X²)`. Chebyshev and Markov therefore leave `≫ log log p` good X's at relative density one. They are distinct prime divisors of K, so any two satisfy (1). This proves §4.

For *any prescribed finite number* of inputs one can even take a further reduced progression on which **every sufficiently large prime** has that many: prechoose distinct large primes X in the indicated class by Dirichlet, and choose one allowed class for Y modulo each X by the `X²` congruences just used. This is an existence result **on the resulting progression**, not every prime in the original progression or a method of addressing a given prime.

## 7. Bounded adaptive surgery, including integer division and gcd

The obstruction in §4 is not just that `⌊Y/X⌋` is nonalgebraic, or that geometrically normalizing an integral ray can require a gcd. Here is a stronger **finite-supply** version. There is no density-one claim for the enlarged model.

**Theorem.** Fix `J≥2`, M as in §4. In addition to `(p,X)` (hence the supplied word (2)) allow any finite computation tree using rational constants, field operations, floors and gcd on integer-valued arguments. Allow arbitrary tests/selection among its branches, and at the end also roots of fixed polynomials over these data, independently as in §4. An equation for a coordinate must specialize to a **nonzero** polynomial in that coordinate to make a prediction; undefined readings can be discarded. There are J distinct primes X and a reduced progression inside `1 mod lcm(M,9240)` such that at **every sufficiently large prime** p there, all J primes X supply (2), no one of those J inputs gives any solution by the tree, and any two give both splices.

The number of operations is bounded before choosing the primes. In particular variable-length Euclid for Bézout coefficients is not a gcd gate. There is no oracle handing out arbitrary factors. Compare the differently scoped `POINTWISE_SIZE.md` B1 formal programs, including factorization with a prime-realization hypothesis. Here we require no simultaneous primes conjecture, and the inputs already carry a quadratic nonresidue. The new issue is to trap a computation with **two** independent variables, while obtaining several different traps at **one** prime.

### 7.1. Independent remainders for floor gates

Use a polynomial ring over ℚ with ordered integer variables `u₁,…,u_n`, initially `X,Y` and always with `P=12XY−11`. Say a property holds eventually in this order if for all sufficiently large positive `u₁`, then for all sufficiently large `u₂` depending on the first, and so on, it holds. In particular a nonzero polynomial is eventually nonzero. We will retain the freedom to choose each variable arbitrarily large after fixing the preceding ones.

For **any fixed finite list of rational functions** in the ordered variables, one may extend the ring by independent polynomial variables and change integral coordinates so each floor on the list is eventually among finitely many polynomials with rational coefficients. All prior eventual conditions are preserved. The change is

    u₁=w₁,   u_j=G_j(u₁,…,u_{j−1}) w_j + z_j     (2≤j≤n),           (5)

with new order `z₂,…,z_n,w₁,…,w_n`. Each `G_j` is a nonzero integer polynomial, eventually positive (one can square a common denominator). The ring in new variables equals the ring in `u₁,…,u_n,w₂,…,w_n`, integrally as well, by solving for the z's. In particular all polynomial coprimalities in the old variables persist.

To choose (5), divide each function in `u_n` over the fraction field of the earlier variables. The proper fraction tends to zero as `w_n` grows, after all earlier variables are fixed. Take `G_n` divisible by the coefficient denominators of the polynomial parts. After substitution the terms involving `w_n` are polynomial; what remains, apart from the proper fractions, is a polynomial in `z_n` with rational functions of earlier u's as coefficients. Perform the same construction for **those coefficients**, descending one variable at a time; the common denominators need not depend on any z. At `u₁` use ordinary univariate division, with no change. Thus the original functions are polynomials plus finitely many errors: each is a proper fraction in some `u_j` multiplied only by powers of the z's. For fixed z's each error is eventually less than any fixed positive constant in absolute value, in the indicated order. Each polynomial has fixed numerical denominator, proving the finite claim. Positivity of the `G_j` gives preservation of the order conditions. Repetition accommodates arbitrary **fixed** nesting depth.

Two features will be important. First, `X,Y` remain part of a polynomial coordinate system over ℤ. Second, in the ultimate order `u₁,…,u_n`, X is integral affine in one variable `u_j`, `j<n`, depending otherwise only on earlier variables; P is integral affine in **the last** `u_n`. Both leading coefficients are eventually positive. These properties hold initially and are preserved by (5), including for variables that are no longer first.

### 7.2. Freezing gcd gates

Proceed through the finite tree, keeping finite rational descriptions of all answers so far; a floor step uses §7.1 on the currently possible descriptions. For a gcd step clear common denominators in each pair of rational arguments and remove a common polynomial factor, obtaining an integer polynomial pair A,B coprime over ℚ. If their evaluated gcd is fixed then the original gcd is among finitely many rational expressions: use absolute value of the removed factor divided by the common denominator times that fixed integer. This holds whenever the original two arguments are integers. Treat identically zero arguments directly.

Here is how to choose the constants before continuing. For the residual pairs already encountered, keep a finite set S of primes including 2,3,11. At primes in S keep nonempty relative open sets of integral local values on `XY=1`, with X a unit, `X≡2 (11)` at 11, and the gcd valuations fixed and finite. At every other prime require gcd valuation zero, with the requirement so far feasible simultaneously for all the pairs **at that prime** on `XY=1` mod that prime. This holds initially and persists after (5), which simply adds independent coordinates. The local points concern the polynomials, not execution of the original divisions at `P=1`.

For a new finite collection of pairs, no pair vanishes identically on `XY=1`, since this is an irreducible hypersurface in the independent coordinates and the pair is coprime. Hence for all sufficiently large primes there is a simultaneous avoidance mod the prime: set `Y=1/X` and use the elementary polynomial zero bound on the product of one nonzero restriction per pair after clearing X. Enlarge S to include all exceptions. At newly added primes start from the previously feasible classes and lift on `XY=1`. These give relative open sets there. At every prime of S avoid exact simultaneous zeros of each new pair inside the open set (a nonzero polynomial over the local field cannot vanish on an open box in the parametrization); then shrink the open sets to freeze the new valuations. This gives fixed gcd's and permits the next gate. There is no circular dependence on constants introduced later.

### 7.3. Reduction of outputs

At the end we have finitely many polynomial equations for the outputs in the enlarged variables, after clearing denominators. Discard identically zero equations; as in §6 factor the rest. In any triple of **polynomial** roots satisfying the reciprocal identity and capable of a positive specialization, all three denominators actually belong to `ℚ[X,Y]`. Indeed in the independent coordinates X,Y and the extra variables, let any one extra variable tend formally to infinity. The sum over terms constant in that variable already equals `4/P`; at a positive success no terms of positive degree in that variable can remain. Thus §5 applies unchanged.

Impose its L, enlarged as in §6, **without changing the prepared constants**: take the local values above to sufficient precision, lifting any new primes of L on `XY=1`. Then add fresh primes for the nonlinear factors in the output-coordinate variable, and for rational roots whose reduced denominator is independent of `u_n` and has an irreducible factor H₀ other than X. In the Hilbert specialization of §6 require that none of the residual gcd pairs vanishes simultaneously, and that XP is nonzero; exclude primes of bad reduction of those values. In the Schur step keep X, P, the numerator and one member of each gcd pair nonzero. None of these selected polynomials is divisible by H₀: for P use its irreducibility and dependence on `u_n`, for the pair use coprimality. Specialize all but one variable in which H₀ has positive degree, preserving coprimality to the product by resultant, and apply Schur as before. We need X and P units at these primes, **not Y**.

This fixes classes of all variables modulo a modulus W supported on S and the added primes; X and P are units there. Outside W our remaining coprimality requirements are the residual gcd pairs, plus the following extra pairs:

* `(X,N)` for a rational root with reduced denominator proportional to a positive power of X and numerator N after clearing numerical constants. Since X is a polynomial coordinate these pairs are coprime. The plan is to make X a large prime, so each such reading will be nonintegral.
* The pairs of coefficients of the two affine polynomials X and P in their respective distinguished variables. They are coprime by irreducibility. They cannot vanish simultaneously at primes of W by the unit conditions.

Rational denominators actually depending on `u_n` will be handled by ordinary univariate division for large `u_n` as in §6, fixing earlier variables to preserve the nonzero leading coefficients and remainder. All polynomial nonidentities and other nonvanishing tests hold eventually in the order.

### 7.4. Simultaneous realization

For clarity, we detail why all the coprimalities outside W can be realized without obstructing the primality requirements. For each coprime pair A,B in an initial segment, letting T be its last variable, fix a nonzero integer polynomial H of the earlier variables in the ideal `(A,B)` (univariate Bézout and clearing denominators). If there are earlier variables also add to the list a **coprime pair** of integer linear combinations of the T-coefficients of A,B. Indeed take any nonzero coefficient first; no nonconstant irreducible divides all the coefficients, so a second combination can avoid all prime factors of the first by avoiding finitely many proper linear subspaces. Iterate, down to constant H for pairs in `u₁` alone (constant pairs simply cost their finitely many exceptional primes). At a prime where that earlier pair does not vanish simultaneously, at least one of A,B stays nonzero as a polynomial in T; to keep A,B from vanishing simultaneously only a bounded number of classes for T need be avoided, and **only at primes dividing H**.

Write `P=C u_n+D`. Form the fixed nonzero polynomial of the earlier variables

    E=X C ∏ H,                                                       (6)

including all the Bézout H's. Add to W all remaining small primes needed below: include primes of all constant H's, content primes of E, and all primes up through its degree and the sum of all variable-degree bounds for the forbidden classes plus two. Use the already feasible residual gcd classes on `XY=1` at the newly added primes. The auxiliary pairs introduced in the elimination, and the numerator exclusions, are needed **only outside W**. Fix an integral representative vector of the W-classes with `C≠0`, and take U supported on W with

    v_ℓ(U)=1+v_ℓ(W C)   (ℓ|W)

evaluated at that representative.

For each of the J inputs we will make the prime divisors **outside W** of (6) disjoint from all preceding ones. At every outside prime of the previously chosen E's prescribe classes for the earlier variables making (6) nonzero modulo that prime. This is possible by the elementary polynomial zero bound. In particular X is a unit. The prescriptions are finite at each step. For primes in W prescribe the representative classes modulo U.

Choose the earlier variables in order, as large as needed. At each step enforce the coprimalities outside W that end at this step. By induction the auxiliary pairs involving fewer variables already have this property. Thus one need only avoid boundedly many classes at each outside prime of finitely many already evaluated H's (keep all H's nonzero, eventually automatic). None is a previously prescribed outside prime, since the nonvanishing of E there includes the very same H's. The primes are large enough for all these avoidances together. At the variable of X also make X a unit modulo each such prime: this excludes at most one more class since its coefficient pair is coprime. CRT gives an arithmetic progression for the variable, and in the X step Dirichlet makes X an arbitrarily large prime. Indeed the affine coefficients are coprime at every prime and the prescribed X residues are units. All other earlier variables need only CRT and largeness.

Finally take `T₀` the squarefree product of outside primes in (6). Choose a class for `u_n` modulo `W T₀`, using the representative modulo U for its initial lift at W. At each prime of `T₀` exclude the bounded number of bad classes for the final coprimalities and require P nonzero, again possible by the coefficient pair. Thus p runs through a reduced progression of modulus `C W T₀`. Its prime divisors outside W are disjoint for different inputs. At primes of W the modulus divides U locally, and the residue of p agrees with evaluation at the original representative since all earlier variables match it modulo U. Thus CRT gives a common reduced progression. For large primes there, `u_n` in each input is a positive integer in the chosen class and tends to infinity. Every eventual condition was imposed with the freedom to take successive variables as large as necessary. The residual gcd's have the prescribed valuations everywhere, and §§5–6 apply. The J primes X are distinct by (6), and each divides `(p+11)/12`. This proves the theorem.

## 8. Putting two seams on an actual positive return

Here we go back to the original cone of `notes/z114/EISEN.md` §§5–6,8. The seam construction is not confined to eight runs. A cone element gives `f` positive starting and ending at A and `g` negative starting and ending at B. Their four outer powers, read together, give a pair of seams: if f starts `A^r` and g starts `B^(−i)` the initial address is `(r,i)`, similarly at the end. In the rational nullword of `WINDSEMI` §2 the terminal address is a seam of the orientation in §2 here; the initial address is one after reversal. Reversal of both tapes is legal: the anti-automorphism given by inversion and diagonal reflection fixes the letters and commutes with the chart conjugation. No projective extraction restriction is imposed.

**Interpolation.** Call a pair interlaced if

    0 < 4ri−p < 2 min(r,i).                                         (7)

At a prime `p≡1 (4)`, **any ordered pair of interlaced addresses**, not necessarily having the same product, occurs as the initial and terminal addresses on a single positive return at **every sufficiently large prescribed winding**. The common threshold is `O(p² log⁴p)` by `EISEN` alone, or `O(p^(12/11) log²p)` relative also to `WINDSEMI` §19 and its inputs.

Indeed, in the f plane the first switch after `A^r` crosses the translated B slit with ends `1/(2r),1/(2r−1)`. The first switch in g after `B^(−i)` crosses the translated inverse-A slit, pulled back to ends `(2i−1)/p, 2i/p`. Condition (7) says precisely

    (2i−1)/p < 1/(2r) < 2i/p < 1/(2r−1).

The slits cross. Thus the two open quadrangles just across those slits have nonempty intersection: take a point sufficiently close to the crossing in the appropriate sector. A generic geodesic from the base quadrangle intersection to this point has reduced itineraries `A^r B` and `B^(−i) A⁻¹` by the separate quadrangle trees. In particular it is directed and crosses no common slit. Complete it by a simple directed route back to the base by `EISEN` §8. It fixes both initial runs. Costs are `O(p log²p)` switches since the dual has that size and `ri<p/2`. Reverse a return for the second address and multiply, inserting any desired middle return. Outer runs survive since both outer returns already have switches on both tapes.

For the threshold, `EISEN` §§5,6,8 give additivity and gcd one, already on returns of winding `O(p log²p)`: use the construction there with simple paths to and from each vertex, including their concatenations and the concatenations with one inserted directed edge. Their group quotients give the usual generators from vertex paths. Given any available positive winding h, the residues of the bounded generators generate `ℤ/h` also as a monoid. Simple paths there give every residue with at most `h−1` generators; fill the rest by h. Apply this to the middle return, first taking h from the bounded set, then using `h≪p^(1/11)` from `WINDSEMI`.

In particular the independent prime inputs of §4 or §7 can also be used as the two ends of an actual long return: `r,r′≥13` and `i≥r′, i′≥r` at `B₀=11`. The splice reads just those ends. The menu obstruction does **not** apply to other data from the interpolated return.

**Trace check.** One can moreover force an arbitrarily high price in the signed difference loop when paying by II. Fix any trace bound H. In §7 include in M the conductor of the maximal abelian subextension of the complete-splitting field of `MINWIND` §9 (Kronecker–Weber). The resulting prime progression has infinitely many members splitting completely in that field: its prescribed cyclotomic action is trivial on the intersection, so the two actions are compatible and Chebotarev applies. At such a large prime choose a sufficiently large odd winding `ν` with `(p−1)/2 ∤ ν−1`. The II output is itself a cone return at winding one by `WINDSEMI` §2. The quotient has winding `ν−1`, not a peripheral multiple, and so is hyperbolic of absolute trace `>H` by `MINWIND` §9. Thus the surgery can really change unbounded-trace segments. This is not a reduction of arbitrary high-winding inputs.

## 9. Pointwise supply of distinct splice labels in both Jacobi classes

Here the prime p is prescribed. At a fixed `x`, require both outer addresses `(r,i),(V,x/V)` interlaced, `ri=x`. Apply §2 using the **other r-coordinate itself** as the test divisor V (not the product used in (1)). With `B₀=4x−p`, set

    L = rV/x  mod B₀.     The targets are  −1 (II),  −1/p (I).        (8)

**Theorem (PROVED rel. §8, Burgess–Vinogradov least nonresidue and PNT).** At every sufficiently large prime `p≡1 (4)` there is a *single* x with `p/4<x<p/2`, `B₀>p^(1/4)`, where **each** Jacobi class modulo `B₀` has at least

    exp(0.108 log p / log log p)

**distinct** labels (8) on actual positive returns at any one sufficiently large common odd winding of §8. If the least nonresidue `q=p^{o(1)}`, the 0.108 can be replaced by any constant below `(log 3)/3`; this includes the uniform conclusion relative to the Dirichlet GRH input of `STATUS.md` §1B. No hit of either target is inferred. This is a lower bound for the supply before the final congruence, not a count of the decoded triples.

**Forcing a balanced product.** Write `θ=1/(4√exp(1))`; the least nonresidue q is prime and `q≤p^{θ+o(1)}`. Choose a constant κ below and let K be the product of primes through `κ log p` except q, `T=qK`. By PNT `K=p^{κ+o(1)}` and `m=ω(K)∼κ log p/log log p`. For any subset of `λm+O(1)` primes of K its product is `K^{λ+o(1)}` uniformly: apply the upper bound from `κ log p` to that subset and its complement.

Take `N=⌈√(p/T)⌉+1`, `D=N²−p/T ≍ √(p/T)`. Take u the largest integer `≤√D−2` of the same parity as N. With `a=(N−u)/2,b=(N+u)/2` put `x=Tab`. Thus

    a,b ≍ (p/T)^(1/2),     B₀=T(D−u²) ≍ p^(1/4) T^(3/4).             (9)

In the ranges below `T<p^{1/3}` with power slack, so `T≪B₀`, `B₀=o(√p)`, `p/4<x<p/2`. For any prime `ℓ|T`, quadratic reciprocity and `B₀≡−p (4T)` give `(ℓ/B₀)=(ℓ/p)`, including ℓ=2 by the supplement.

Use `r=a d, V=a e` for divisors d,e of T; the partners are `bT/d,bT/e`. The resulting labels are `(a/b)·(de/T)`. Assign each prime of K one of three signs: `+` if in both d and e, `−` if in neither, and `0` if in just one; we will specify the orientation of zeros. The reduced ratio `de/T` records all these signs. We check both that reduction modulo `B₀` keeps the ratios distinct and that all four addresses' coordinates exceed `B₀/2`. Then §8 gives the claimed realization. For sizes note

    B₀/min(a,b) ≍ p^(−1/4) T^(5/4).

**Small q.** For `q=p^{o(1)}` take any `0<κ<1/3`. Use a third of the primes for each sign, rounding with bounded error; orient the zeros half each, by a fixed rule. Put q in neither, or in e alone. This toggles the Jacobi sign, regardless of the signs on K. Each of `d,e,T/d,T/e` has size `p^{κ/2+o(1)}`, sufficient by the last display. Cross products of numerator by denominator between two reduced ratios are at most `q K^{2/3+o(1)}<B₀`, giving injectivity. The multinomial coefficient is `exp((log 3+o(1))m)`. This applies in particular at `q≤log p`.

**Larger q.** At `q>log p` all primes of K have positive sign. Use `κ=0.1205`, so `κ<(1−5θ)/2`. For negative `de/T` in Jacobi symbol take proportions `(5/8,1/8,1/4)` for `+,−,0`, splitting the zeros equally as before; put q in neither. For positive take `(1/4,1/4,1/2)`, all zeros in d, and q in e alone. In both sets `d,e,T/d,T/e` are each either `K^{3/4+o(1)}` or `q K^{1/4+o(1)}`. Dividing `p^(−1/4) T^(5/4)` by each size gives at most

    p^{−1/4+5θ/4+κ/2+o(1)}   or   p^{−1/4+θ/4+κ+o(1)},

both power-small. All cross products are at most `q K^{7/8+o(1)}<B₀`. Finally the entropy `−Σ λ log λ` in each multinomial is at least `0.900`, and `0.900κ>0.108`. This proves the theorem.

**Limit.** In this construction the signed ratios in the d,e slots are even injective before searching the particular target. They occupy a subpower number of classes in a polynomial-size modulus; there is no pigeonhole. In particular one cannot use `≫ log log p` words here as a substitute for the successful collection of §4: those were chosen with the special cubic relation (1), not just for distinguishable labels or both signs. The construction also cannot produce an odd return at a square and uses the prime nonresidue before the packing.

## 10. Large label sets can be forced to miss, at that very p

In fact the supply in §9 can always be arranged **without any hit of (8)** among the displayed address factors, on polynomially many different x's at a prescribed prime. This is not a statement that all possible factorizations of these x's fail.

Use the same N,D as in §9, and replace u by each of `u−2j`, `0≤j≤p^δ`. Take `δ=0.0001` for the unconditional count with `κ=0.1205` also in the small-q branch. Indeed `1/4−5θ/4−κ/2>0.0002` and `1/4−θ/4−κ>0.09`; all interlacing inequalities still hold if `B₀` increases by `O(p^δ)`. Here and below this is a **multiplicative** cost. For the improved small-q count fix `κ<1/3` sufficiently close to `1/3`, and then `δ>0` sufficiently small in terms of κ. These j's give distinct positive differences, `a,b` stay comparable to (9), and `B₀` is between its original value and `O(p^δ)` times that value by the difference of squares. Thus the injectivity and common-winding statements persist.

For all but `p^{o(1)}` of these x's there is no hit even allowing **any** two of `a d,b d` for `d|T` as r,V, or taking V to be a product of two such terms when it is a divisor of x. More generally one may test `p^{o(1)}` rational label formulas `F(u)/G(u)` with integer polynomials of bounded degree and coefficients `p^{O(1)}`, chosen for the whole family (u now denotes the varying difference). It suffices that both polynomials are positive at the two **real zero-shift points** `u=±√D`. This includes the stated monomials `L=rV/x` since both real values of each of a,b are positive, and x is positive there. No claim for unrestricted sign-changing formulas.

Indeed, for `M=1` or p a hit implies `B₀ | MF(u)+G(u)`, including if a denominator was cancelled first and the resulting ratio is defined modulo `B₀`. But `B₀=T(N²−u²)−p` divides the resultant of this quadratic polynomial with `MF+G`. The resultant is a nonzero integer of polynomial size by the real-point test. It has only `p^{o(1)}` divisors. For instance for `L=(a/b)(U/V₀)` with positive fixed `U,V₀` the integer one can use is

    4T M U V₀ N² + p(MU−V₀)²,

by squaring `N(MU+V₀)≡u(MU−V₀)`. This is a fixed-p obstruction even with many actual seams in the restored, unrestricted graph. There is also a simple height warning: for small q and `κ>3/11`, the balanced ratios of §9 alone have `aU+bV₀<B₀` at the II target, by (9) with `U,V₀≤p^{κ/3+o(1)}`.

## 11. The deleted-slit test and rational rays

Use the independent `notes/z120/FLOW.md` at `b880ef9ed` §§1,9,12. In the whole-slit deletion (15) **every** interlaced address of §8 above is lost. Indeed both indices are at least two (`B₀≡3 (4)`), and one is below `√p`; that tape's first switch is deleted. This applies at either end by reversal. So our interpolation uses specifically forbidden slits, not just transitions in the supplied graph.

There is a stronger obstruction for the segment deletion (16). Fix `0<ξ≤1/10`, `J₀=⌊p^ξ⌋` there. Every surviving based return has at both ends an address `(r,i)` with

    min(r,i)=1,      p(1−1/J₀)/2 < x=ri ≤ (p−1)/2                    (10)

for p large. In fact (16) forces one of the initial runs larger than `⌊p(1−1/J₀)/2⌋`, by the argument of `FLOW` §9.2 at the first switch. For the full initial runs one has `(2r−1)(2i−1)<p`: realize the pair by a geodesic as in `EISEN` §10. After both switches the endpoint is beyond both slits of §8, hence projects horizontally inside both open intervals, implying the inequality. Thus the smaller index must be one and the larger is `<(p+1)/2`. The terminal statement follows by reversal.

Any six-run extraction keeping the *product* x would give an ES triple containing x by `WINDSEMI` §8. One might try to pay by I instead of II, refactor the two exponents, replace all other rays, or even perturb x by a constant times `p^{1−ξ}`. **None** of these schemes can succeed on those returns except at `≤N^{1−ξ+o(1)}` primes in `(N,2N]`, by the next theorem. Here perturbing x means using it within that tolerance for **one** output denominator, not demanding equality of the actual shear parameters. We make no statement about a construction not retaining any such denominator.

### 11.1. Rigidity at every fixed rational slope above 1/4

**Theorem (PROVED rel. prime ET parametrization).** Restrict to primes `p≡1 (4)`. Fix a rational `α>1/4`. There are finitely many explicit families with affine ET parameters below. Outside them, over **all** such primes, the number of primes with **any one denominator x in any positive integral ES triple**, not necessarily its least denominator or a p-unit, satisfying `|x−αp|≤H` is `≪_α H^{1+o(1)}` for `H≥2`, and every such p is `≪_α H²`. No uniformity in α is asserted. Exclusion is by triple, not by whether the prime also has an affine-family solution. No affine family here occurs at primes `1 mod M_α` for a suitable fixed modulus `M_α`. In particular for `α=1/2` **there are no affine exceptions anywhere**. The exponent in the corresponding shrinking-window bound on primes is sharp in §13. We do not treat the edge `α=1/4` by this theorem.

Use `WINDSEMI` (2) and the denominators of §2 here; take `(a,b)=1` by the ordinary prime ET normalization. We may suppose `p>C_α H` with a sufficiently large constant, since smaller primes already satisfy both bounds.

* A p-multiple x must equal `αp` with α an integer. It is not I: in I, `4Dab=pe+1`, `e=(a+b)/c` a positive integer. In II keep the fixed choices `Dac=α` (interchange a,b freely), with `b=(pc+a)/(4Dac−1)`; these are affine families.
* At a nonmultiple in II we have `x=Dab`, `a≤b`. Since `(4x−p)/x=(1/a+1/b)/(Dc)` is bounded below by a positive constant, `a,D,c` are bounded. More explicitly take `(4x−p)/x≥(4−1/α)/2`, hence `aDc≤4/(4−1/α)`. The preceding formula for b makes x affine with slope `Dac/(4Dac−1)`. Keep those with slope α; every other such formula forces `p≪_α H`.
* In I take `x=Dac`, `4α=1+u/v` for coprime positive u,v. Write `e=(a+b)/c=(4Dab−1)/p`, so `e≡3 (4)`. Then

      4x=(p+1/e)(a+b)/b,        t=v a−u b.

  Thus `a/b` is bounded above and away from zero, `b≍_α p/(Dc)`, and `Dc |t| ≪_α H` (here `|t|` is absolute value). For `t=0`, we have `(a,b)=(u,v)`. Keep the affine families with `e|u+v`, `c=(u+v)/e`, `D=(pe+1)/(4uv)` in the ET parameters (the actual p-multiple denominator can be quadratic in p). For nonzero t,

      e | 4D t²+(u+v)²,

  since `t≡−(u+v)b (e)` and `4D b²≡−1 (e)`. The integers `D,c,t,e` fix a,b and p. There are `O_α(H log² H)` choices for `D,c,t` by summing reciprocals, each permitting only `H^{o(1)}` choices for e by the divisor bound. Moreover `4ab≤(a+b)²` gives `p≤D c² e≪_α (Dc|t|)²` as claimed.

For I the integer e follows directly from `4Dab−1` being nonzero and the prime ET conditions, or by cancelling c since `p∤x`. The affine list refers to affine **parameters and x**, with the usual positivity and integrality guards. To avoid it impose `p≡1` at all finitely many `4Dac−1` from II and `4uv` from I: `0<a+c<4Dac−1` and `0<e≤u+v<4uv−1` in the respective cases. At `α=1/2` no II slope is possible and I would need `u=v=1`, `e|2` despite `e≡3 (4)`.

## 12. A sharp individual gap at half

**Theorem (PROVED rel. prime ET parametrization).** For every denominator x in **any** ES triple of a prime p in the Mordell classes `𝔐`,

    p+1 ≤ (23/22)(|p−2x|+1)².                                       (11)

The constant is attained. One can use `7/6` for all primes `p≡1 (8)` and `3/2` for all primes `p≡1 (4)`. This is a gap near half, not an upper bound on the gap near a quarter.

The p-multiples are immediate. For II, `4x−p≤a+b≤ab+1≤x+1`, so `p−2x≥(p−2)/3`, sufficient at `p≥13`; at 5 use oddness. For I write `x=Dac` as before and now use the signed difference `t=b−a≠0` (equality violates `e≡3 (4)` and primitivity). Put

    g=Dt²,   F=(g+1)/e,   h=p−2x,   H=|h|.

F is a positive integer by the same congruence `4D b²≡−1 (e)`. Substitution gives

    p=Dc² e−F,   h=Dct−F,   p=h²/F+2h+(h+F)²/(Fg).

If `F≥2`, then `g≥3F−1≥2F`, so `p≤H²/2+2H+(H/2+1)²/2`. This excludes `H=1` at `p≥5` and implies (11) already for `H≥2`. If `F=1` then `p+1=(1+1/g)(h+1)²`, with `g=e−1≥2`. At `p≡1 (8)`, `p+1=Dc² e≡2 (8)` forces `v₂(D)=1` and c odd; t is odd since `g≡2 (4)`. Hence `g(g+1)≡D e≡2 (8)`, so `g≡6 (8)`. At a hard prime g cannot be 6 or 14 since these squarefree g give `D=g` and `3|g(g+1)` while `p≡1 (3)`. This proves (11).

Equality: `D=22,t=1,c=85,e=23` give `a=977,b=978`, `p=506·85²−1=3655849` prime `169 mod 840` and `x=1826990`. Trial division and the full triple are in the replay. No unbounded equality sequence is claimed.

## 13. Sharp exponent in shrinking neighborhoods, unconditionally through FLOW's range

**Theorem (PROVED rel. the classical prime inputs below).** Fix a rational `α>1/4`, a positive integer M, real constants `0<c₁<c₂`, an exponent `0<ξ<1/6`, and **one** sign σ in `{−1,+1}`. For all sufficiently large N the number of primes `N<p≤2N`, `p≡1 (lcm(M,4))`, having **some** ES triple outside the affine-parameter families of §11.1 with **some denominator** x satisfying

    c₁ p^(1−ξ) < σ(x−αp) < c₂ p^(1−ξ)                               (12)

is `≥ const · N^(1−ξ)/log N` and `≤ N^{1−ξ+o(1)}`. Constants, onsets and the o-term may depend on all fixed parameters. Thus the **power exponent** is sharp on either side separately. There is no matching log factor claimed, no uniformity as α varies, and no assertion about both sides at the same prime. Relative to Dirichlet GRH (`STATUS.md` §1B, unrefereed) the same holds for `0<ξ<1/4`. On the lower side of half these examples have a legitimate **I** output in the seam shape `r=x,i=1` (use V=a below). Taking `c₂<1/2` gives the size restriction in (10), not a realization of such a seam by FLOW survivors.

The upper bound follows from §11.1 at `H=c₂(2N)^(1−ξ)`. For the lower bound enlarge M by `4uv` and `M_α` there, using lcm. Thus the primes we construct avoid **all** the listed families. Put `E=N^ξ`. Use I with `c=1` and

    (a,b)=(um−1,vm)  if σ=−1,   (um,vm−1)  if σ=+1,
    e=(u+v)m−1,      Q_m=4ab,    p≡−1/e (Q_m),    D=(pe+1)/Q_m,

where m runs through multiples of M in a fixed positive-length interval `[γ₁E,γ₂E]`, `0<γ₁<γ₂`. The congruence is a single reduced residue since `gcd(a,b)=1` and e is odd; it forces `p≡1 (M)`. Then `x=Da` has `4(x−αp)=−(p−1)/b` or `(pu/v+1)/b`, respectively. We may choose the interval for m and a fixed open subinterval of `(1,2)` for `p/N` so that (12) holds throughout for large N: at any fixed `p/N` the limiting scaled absolute difference is a positive constant divided by `m/E`. In the first half-slope case `4xa+1=4Da²+1≡0 (4x−p)` since `(4x−p)b=pa+1`. The width (12) therefore really permits the arithmetic I cut.

**Sparse prime transfer.** With a fixed nonnegative smooth bump g supported inside that subinterval, bounded by 1, integral I positive, we claim that for all but o(E) of the indicated m,

    Σ_{p≡−1/e (Q_m)} (log p) g(p/N) = (I+o(1)) N / φ(Q_m).

Under Dirichlet GRH the usual individual AP bound `O(√N log²N)` suffices in the extended range since `Q_m≍E²`. Unconditionally use the ordinary smoothed explicit formula, Siegel–Walfisz, and Montgomery's density bound in the full Ingham form (Montgomery–Vaughan, archived draft `sources/omega9/montgomery-mnt3.pdf`, Theorem 28.6 (28.30), not the weakened exponent in `notes/z79/WILD_ES.md` §9.3): over primitive Dirichlet characters of conductors ≤R, zeros with `β≥1−w, |γ|≤T` number `≪(R²T)^{3w/(1+w)} log⁶(2RT)` for `0≤w≤1/2`.

Choose `η>0` small and `ν<1/2` with

    2ξ+η<ν,       6ξ+3η<1,       max_{0≤w≤ν} [(12ξ+3η)w/(1+w)−w] < ξ.

This is possible by continuity at `η=0,ν=2ξ`. Indeed `w(1+w)−ξ(11w−1)>0` for `0≤w≤2ξ<1/3`: when `11w>1` bound below by `(1−3w)(1−2w)/6`, and otherwise it is immediate. Let `T=N^η`. Multiply the claim's prime sum by `φ(Q_m)` and expand by characters. The principal character gives `IN+o(N)`. For the others one counts a primitive inducer of conductor r once per `r|Q_m`, with no change at primes in the bump (`p>Q_m`). Conductors `≤log^{60} N` together cost `o(N)` per m by Siegel–Walfisz. By rapid decay of the Mellin transform the zero tail above T costs `O_A(N Q_m T^{1−A} log N)=o(N)` per m for sufficiently large A. The zeros below this height with `β≤1−ν` cost `O(N^{1−ν}Q_m T log N)=o(N)` by ordinary zero counting, and prime powers and explicit-formula lower-order terms cost `O(Q_m√N log² N)`.

In a dyadic conductor block `R<r≤2R` above `log^{60} N`, each r is used `≪R^{o(1)}(1+E/R)` times: remove the fixed factor `4u` or `4v` from `Q_m` and count roots of `m(Bm−1)` with B fixed, at most two per prime power by coprimality. Thus the average over m of the remaining absolute zero contribution from this block, divided by N, is

    ≪ (1/R+1/E) R^{o(1)} (log N)^10 max_{0≤w≤ν} (R⁶ T³)^{w/(1+w)} N^(−w).

Indeed partially sum `N^{−w}` against the stated density bound. For `R≤E` the maximum is one and the lower cutoff absorbs the logs. For `E<R≪E²` the last strict inequality on ν gives a power saving. The dyadic sum is o(1), proving the claim by Markov. This averaging is used **only for the lower-count family**, not to infer existence at a prescribed prime.

Summing gives `≫N/(E log N)` incidences. Distinct indices m,n with a common prime require `h=gcd(Q_m,Q_n)` to divide `(u+v)(m−n)`, by comparing the invertible residue prescriptions. For fixed m, summing h over compatible `n≠m` costs at most `O(E τ(Q_m))`: for each possible divisor h the nonzero differences are multiples of `h/gcd(h,u+v)`, giving `O_{u,v}(E/h)` choices. CRT bounds common-prime counts per pair by `O(1+N h/E⁴)`. The overlap total `O(E²+N E^{−2+o(1)})` is negligible, as required.

## 14. Escaping (10): cut **through** the unit fan

Here is a different move. It can start on the *surviving* words of FLOW, not just at the deleted slits. It consumes a long subpath, changes rays and can change type. Its two **unimodular** frames are fixed at a given p, up to the central sign. This is a block operation; the frames are changes of basis, **not** extra runs.

### 14.1. Exact two-frame identity

Suppose a positive input has, cyclically,

    A^n (B^(1/p) A^p)^L,       h₀=p−2n>0.

Choose integers `1≤s≤n, 1≤j≤L`. Split the first run, start at its last s steps and take the block `U=A^s (B^(1/p) A^p)^j`, with complement Z, so `UZ=I`. Use frames

    K=[[1,0],[1,−1]],     H_v=(−1)^v [[1,0],[−p,−1]].

Then

    K A^s (B^(1/p) A^p)^v H_v⁻¹ = A^((p+1)/2−s) B^(v/p),   0≤v≤j.   (13)

Indeed `K A^s H₀⁻¹=A^((p+1)/2−s)` and `H_v (B^(1/p) A^p) H_{v+1}⁻¹=B^(1/p)` by multiplication. Each individual pair of the fan becomes one legal positive step, preserving the intermediate frames, not just the final matrix. The new address is `r=(p+1)/2−s, i=j`; it can range over the full rectangle

    R₀=(h₀+1)/2 ≤ r ≤ (p−1)/2,           1≤j≤L.

The transformed complement must be the matrix `H_j Z K⁻¹`. For `p∤j`, **exactly** its positive alternating four-run fillings are given by §2 with `x=rj`, `B₀=4x−p>0` (if `B₀≤0`, x could not be an ES denominator). Indeed the two framed blocks still multiply to I, so use the inverse of `A^r B^(j/p)` and the seam lemma. We change the old complementary interior wholesale; there is no assertion that Z letter-by-letter would still be positive in this frame, or that its old winding is preserved. No signed or nonintegral triple counts.

**Radius theorem.** For `1≤H≤min(L, p/(4R₀))`, a payment by (13) with `j≤H` exists iff at least one of the following holds, with notation `WINDSEMI` (2):

* Type I with `c≤H`;
* Type II with `min(a,b)≤H`.

Both implications preserve the type. Indeed for I take `a≤b`, `j=c, r=Da, V=a`; then `B₀ b=pa+c`, `B₀ e=4Da²+1` with `e=(a+b)/c`. For II take `a≤b`, `j=a, r=Db, V=b`. In either case `p/4<rj≤(p−1)/2` (in I use `4Dac=(p+1/e)(a+b)/b` and `e≥3`, in II `Dab≤(p+1)/3`), so r is in range. Conversely for an I filling write `r=g b′, V=g a′` in reduced ratio. Since `V|rj`, `j=a′ c`; in §2 notation (s now the fifth run there) `s=(pV+j)/B₀=e j−V=a′(ec−g)`. Thus `4rs−1=pe` gives I at `(g,ec−g,c,a′b′)`. For a II filling write `j=g a,V=g b` in reduced ratio. Then `b|r, B₀|a+b` since `(B₀,g)=1`, giving II at `(a,b,(a+b)/B₀,g r/b)`. In particular the radius test is not a condition on only the (★) half or only López Type A.

### 14.2. Supply and exact limitations

**Explicit donor at every prime `p≡1 (4)`, p≥13.** Put `m=(p−1)/4`. In the actual cone use

    f=A B^m A^(2m),        g=B^(−m−1) (A⁻¹ B⁻¹)^(2m−1).

Direct multiplication gives `g=diag(p,1) f diag(p,1)⁻¹`; its winding is m by `EISEN` (6). In the combined rational nullword `n=2m,L=2m−1`, so `h₀=1`. At hard primes even radius `m−1` already covers every ET triple up to orientation. In II use `a≤√((p+1)/3)`; in I the smaller `Dac≤(p−1)/2`, and `D≥3` by the Jacobi constraint (`p≡1 (8)`), so `c≤(p−1)/6`. This full-radius statement is an equivalence, not a way to force a winning cut. The displayed winding is even at hard primes; to require an odd input, multiply on the left by any odd cone return from `EISEN` §8. The terminal runs used here are unaffected.

**At the small radius.** Relative to the reported Type A census in `B1_LINE.md` §2 and `notes/z75/DISPROOF_PUSH2.md` §3 (see `STATUS.md` §1F; two engines explicit in the latter extension), `j≤2` suffices at every prime `p≡1 (4)` from 13 through `2·10¹¹` in this donor, or in any donor with radius at least two. This is a deduction from an old restricted census plus three explicit rescues, not a new verification range. Indeed Type A is II with `min(a,b)=1`. At the three misses take `(j,r,V,type)=(1,50,5,I)` at 193, `(1,16637,131,I)` at 66529, `(2,318,159,II)` at 2521. The last gives `(636,70588,5611746)`. At 2521 exhaustive `j=1` fails even if the full rectangle of r's is available. The height range of r is not bounded independently of p.

**FLOW survivors.** At any return surviving (16) for sufficiently large p, orient the large end of (10) as the **terminal f** run by reflection and tape exchange. The proof at `b880ef9ed` §9.2 forces at least `J₀−O(1)` terminal consecutive unit exponents on g (here `J₀=⌊p^ξ⌋` is FLOW's integer). Even in the all-unit case the divisibility there makes that list long enough. Thus in the combined rational nullword we have the stated block with `n` from (10) and `L≥J₀/2−O(1)`. Since `R₀≤h₀≤p/J₀`, at least radius `⌊J₀/4⌋` is available. The old seam is retained only as part of a transformed **block**, not as a denominator.

**Positive transfer (PROVED rel. `notes/z79/LOWER_TAIL.md` §§7,9,10, especially their actual atom boxes and inputs there, incl. TQ, Gallagher, PNT, BV, BT and Shiu).** Fix `0<ξ≤1/10`. Except for `≪N exp(−c(log N)^{3/4})` primes `p≡1 (4)` in `(N,2N]`, **every** such survivor permits (13) producing `≫(log p)^{3/4}` distinct triples of each type, even requiring

    exp(c′(log p)^{1/4}) ≤ j ≤ exp(C′(log p)^{1/4})

for some fixed positive constants. These are long cuts releasing an old near-half product; the special cases are not deduced from mere sizes of the total counts. In z79 Theorem J with `s=3`, take the Type II atoms at `Y=exp(η(log N)^{1/4})`. The small parameter a is the atom u, between `K^{10}` and `Y^{1/6}`, `K=⌊Y^{1/480}⌋`, by `paper/es-threequarter-note.tex` “Blocks and atoms”. Use `j=a` without requiring `a≤b` (II always has `Dab≤(p+1)/3`). In z79 Theorem L take its possibly different such Y. Type I has `a=u≤Y^{1/50}`, `b=kℓ` with `k≤Y^{1/50}`, `√Y<ℓ≤Y`, `Y^{1/10}<e≤Y^{1/8}`, hence `Y^{3/8}<j=c=(a+b)/e≤2Y^{26/25}`. In each case `j≤J₀/4` for large p. Use the actual lower tails on the atoms proved there and their injection, allowing a bounded factor for ordering. The II outputs with `j≥2` use a first or last switch on g after exactly j inverse B letters, a **new slit forbidden by (15)** when that deletion is imposed. The I outputs leave the paired-cone grammar. This is an application of an existing exceptional estimate, not an improvement to it.

### 14.3. A full two-tape involution with no divisor or closing search

The frames of (13) also give a genuinely global positive shortening in one sector. Require in f that **every interior A-run is a single letter** and analogously for the A-runs in g (not imposing this on either exterior f run). On each tape write the B letters individually, ignoring the negative signs on g. There is either one A or nothing between consecutive B's. **Toggle every such separator**, on both tapes. Also replace each exterior f exponent u by `(p+1)/2−u`. This is a positive cone involution. If m is the total number of B letters on both tapes then

    ν_new = m/2 − ν,       ν_new ≡ ν (2).

In particular there is a direct search-free drop to one exactly when all f B-runs have size one and all g B-runs have size one except for one run of size two.

To check the rule write the combined cyclic list as `A^u P A^w Q`, with P starting and ending at B, and Q read from the inverse g tape scaled as usual (so its B letters have step `1/p`, A letters step p). Toggling commutes with reversal. Use `K,H=H₀` from (13). If `m₁,m₂` are the B counts, primes denote toggles, then

    K P K = (−1)^m₁ A P′,        H Q H = (−1)^m₂ Q′ A^p.

Indeed `K B K=−A B`, `H B^(1/p) H=−B^(1/p) A^p`, and each frame negates A powers. Further `K A^w H=A^((p+1)/2−w)` and `H A^u K=A^(−(p+1)/2−u)`. In the old cyclic product the top right modulo 8 in `ℤ[1/p]` is `−2(m₁+m₂/p)` by retaining terms linear in the off-diagonal entries; higher contributions use at least three. Thus `4|m₁+m₂`. Combine the identities cyclically: the exterior A powers adjust as stated, and remain positive by the two slit intervals in §11. The new Q cannot consist only of B: its exponent would be integral by equality to the inverse f matrix, contradicting integral positive freeness. Hence this is another cone return. With n B-runs in P and n′ A-runs in Q, the new counts are `m₁−n+1` and `m₂−n′−1`, proving the formula and criterion by `EISEN` (6).

**Limit and example.** The exit here is exactly (★) existentially: at winding one the unique g A-run has size one, forcing `c=1` by `EISEN` (7), and every (★) triple admits the split with this run of size one. Apply the involution backwards to see the converse. At 3361 an explicit input has exterior f powers `1647,1676`, five f B letters each separated by one A, and the scaled inverse g tape with 195 B letters, a single A between each consecutive pair except at the join after letter 170. The move sends degree 99 to 1, giving `(a,b,c,D)=(5,34,1,5)` up to orientation. On the explicit all-prime donor of §14.2 the degree does **not** change. At the fourteen (★) zeros this global exit cannot be forced; (13) with the separate complementary filling does not have that restriction.

## 15. Replay, scope and next lead

    ulimit -v 900000
    timeout 60 uv run --offline --no-project python -B scripts/z120_cuts.py

One lane engine, exact integer and Fraction checks (EVIDENCE), including the §§16.2,16.4 prime examples and their fan cuts. At `p=12K−11`, `K≡1 (22)`, `1≤K<200000`, trial-prime p having a split from §3: 865 words, 154 primes missing the window and 479 hitting it. At each hit both six-run splices preserving the seam are verified; the comparison tests all divisor residues of x. The 14 (★) controls have two (1) successes at shift 11, 23929 and 83449, both I; there is no such pair at 3361. The script also checks five values of t in (2), the §12 equality, examples of §13 on both sides, the two frame products in §14 including the full complement, the 2521 miss and the global toggle. It does not certify density statements or repeat the inherited Type A census.

**Next lead (Assessment).** The affordable fan radius is a real two-type escape from the failed half-product in (10). For instance, for `p≡1 (8)` a radius-two search only needs `j=1,2`; in the extra `j=2` case and V odd the test is `8r−p | V+2` (II) or `8r−p | pV+2` (I), with `V|r`. Even V reduces to a `j=1` arithmetic test after replacing `(r,V)` by `(2r,V/2)` when keeping the product x. Bounds on r must still be checked in a specific donor. The live problem is not finding enough ambient winding: find a single accessible lift through the fan with one of these divisibilities (or allow growing j within the radius), **without** importing an ET hit. The ordinary estimates and the new pointwise supplies here do not force that at every prime.

## 16. Follow-up: an actual U₇ → radius-two transfer at a smaller modulus

Here p is prime `1 mod 8`. At a modulus `F≡7 (8)` distinguish the **outer modulus** F from the **additive window** `S=4x−p`. They are usually different. In `Z60_LOPEZ.md` Lemma 7, U₇ at F means `R=(−p mod F)` in `[1,F−1]` divides `F+1`. Equivalently `p=XYZ−X−Z`, `F=XY−1`, on taking `X=R,Y=(F+1)/R,Z=(p+R)/F`. See also `Z68_U7F.md` Lemma 1.

### 16.1. The dyadic mismatch

The Type II outer-modulus test at `F=4Dac−1` is `p≡−4Da² (F)` with `acD=(F+1)/4`. This follows by solving for `b=(pc+a)/F`; no primitivity needed for sufficiency. At `a=1,2` together the targets are precisely `4d mod F` for `d|(F+1)/2`. Indeed `a=1` gives `d|(F+1)/4`, and `a=2` gives `d=4D` with `D|(F+1)/8`, providing the missing top 2-adic layer. Call this set of least positive residues T. Its exact difference from the U₇ targets, for `F+1=2^k h` with h odd, is

* U₇ only: `d,2d` for `1<d|h`;
* T only: `2(F+1)/d` for `1<d|h`.

In fact the two unreduced values `F+1, 2(F+1)` in `4d` give the shared residues 1 and 2. For instance the §14.2 rescue at 2521 uses `F=111,R=32=2(F+1)/7`, outside U₇ there, not the known U₇ modulus 87 (`notes/z81/S_U7_FORCE.md` §3). This accounts only for II read at F, not I or II read at other moduli. In particular every U₇ word not already paying the small radius by this test or its reversal may be assumed to be

    (X,Y,Z)=(2u,4D,w),      u,w odd,   u,w>1,
    p=8Duw−2u−w,          S=2u+w≡7 (8),       x=2Duw.                 (14)

Indeed if either endpoint is divisible by four we have Type A; otherwise use `8|XYZ` and reverse to place the even endpoint first. Then `4|Y` and an endpoint 1 or 2 is already small by the (★) tuple `(X,Z,1,Y/4)`. In (14) the associated (★) tuple is `(2u,w,1,D)`. The reduction to this shape is old; the transfer below does not assume that small radius follows from it.

### 16.2. The same denominator and same multiplier

**Proposition.** Keep x and D from (14), now trying the odd V in §15 with `r=x/2`, `r=D V`. There is a II transfer iff `u²≡1 (S)`, and an I transfer iff `D w⁴≡−1 (S)`. In the II case the new outer modulus is **strictly smaller** than `F=8Du−1`, is T-only at p, and the I transfer also works iff `p≡1 (S)`. We use the explicit donor of §14.2 or any donor of radius at least two: `S<4Duw` gives `p/4<x<p/2`.

Indeed `V=uw≡−2u² (S)` and `pV+2≡2(D w⁴+1) (S)`. Thus in the II case

    c=(V+2)/S=u−2(u²−1)/S,   q=8Dc−1,   p=qS−16D.

Here c is odd, positive and strictly below u. It cannot be one since `uw+2=2u+w` would force `(u−1)(w−2)=0`. Hence `16D<q` and `16D∤q+1` although `16D|2(q+1)`. This is a genuine change of arithmetic level, not a U₇ test at q. The two cuts coexist precisely when `−2p+2≡0 (S)`. Both give full positive triples by §2: their tuples are `(2,V,c,D)` for II and `(V,(pV+2)/S,2,D)` for I. In particular the sufficient condition for the two different exits uses an actual nontrivial square root of one at the **sum**, not a quadratic-character test at F. If S is a prime power this particular II link cannot help: `1<u<S/2`.

**Many simultaneous links.** Fix arbitrary positive integers M,J,L. On some reduced progression inside `1 mod lcm(M,8)`, every sufficiently large prime has at one and the same x **at least J** different links (14), each paying both new branches by the proposition. Yet any `j=1` payment at x must split each D nontrivially: for every such link and every decomposition of its test divisor as `d z` with `d|D, z|2uw`, both d and `D/d` must exceed L. This does not exclude other denominators.

To construct them let A be a product of distinct odd primes ℓ outside M with `2^{ω(A)}−1≥J` and `2Σ_{ℓ|A}1/ℓ<1/(16L)`. Choose S=AB arbitrarily large, B divisible by the odd part of M, `S≡−1 mod 2^k` for `k=max(3,v₂(M))`, and `B≡−(A/ℓ)⁻¹ (ℓ)` at those primes. These are compatible by CRT. For every nonempty subset of the primes take

    u=1+2Σ S/ℓ,       w=S−2u,       V=uw,

summing just over that subset. Then u is −1 at those primes and 1 at the remaining factors of S including B, so the roots are distinct, odd and satisfy `S−1>8u L` for large S. All V are units at S, and distinct since `u(S−2u)=u′(S−2u′)` for distinct arguments would require S even. Impose `8r≡1 (S)` and r divisible by `2^k` times the product of all V. Then `p=8r−S` runs through a reduced progression as claimed: it is 1 modulo S and the required power of two, and a unit at every prime of the product. Apply Dirichlet, or just check the construction at any sufficiently large prime in that progression. Each `D=r/V` now works, with distinct II ratios and distinct I p-multiple denominators.

For the splitting assertion the `j=1` test at x for either type requires `d z≡−1 (S)` since `p≡1 (S)`; any divisor of x splits as stated. Write `h=2uw/z`, so `h≡4d (S)`. If `d≤L`, then `dz≥S−1` implies `h≤2uw d/(S−1)<S`, giving `h=4d` contrary to `4∤2uw`. If `d′=D/d≤L`, `16D≡−1 (S)` gives `z≡16d′ (S)`, impossible at `z≤S`. Thus `h<2u`, but `4d′h≡−1 (S)` is now too small. This proves the assertion. As a finite example, `p=16559929≡169 (840)`, `u=43,w=145,D=332,S=231` has both transfers and **no** `j=1` at `x=4140040` even on splitting D (exact replay).

### 16.3. Infinitely many genuine same-window gains

**Theorem (PROVED rel. Siegel–Walfisz, Brun–Titchmarsh and PNT in a fixed progression).** Fix M and ε>0. For `≫_{M,ε} N/(log N)^{3+ε}` primes `N<p≤2N`, `p≡1 mod lcm(M,8)`, there is an x from (14) with **both** `j=2` transfers but **neither** `j=1` test at x, even allowing **every** divisor. Here `4x−p=(log N)^{1+δ+o(1)}` with any fixed `0<δ<ε/2`. We can require a `j=1` payment elsewhere. This is a separation at the specified denominator, not a prime missing a whole branch.

Take `T=(log N)^((1+δ)/2)` and `k=max(3,v₂(M))`. Fix a positive λ divisible by `2^k` and 1 modulo the odd part of M. Fix a prime `q≡7 (8)` larger than `10λM`. Take all primes `T<A≤2T`, `A≡1 mod 2^k M q`. Specialize the one-root construction of §16.2 to

    B=λA−1,    S=AB,    u=1+2B,    w=S−2u,    V=uw,    L=⌊A/40⌋.

In particular `S≍T², V≍T³`, `S−1>8uL` for large N. Impose

    p≡1 (S),       p≡−S (2^k V),       p≡−1 (q).

These give a reduced class of modulus `Q=2^k VSq≍T⁵` in the required progression: S is a unit at V, and q divides none of `S,u,w` by setting `A=1` modulo q. The q condition gives a radius-one II solution by §16.1. Write `p=8DV−S`. By Siegel–Walfisz we have `≫ N/(φ(Q) log N)` primes per A, uniformly. The two cuts work by §16.2 at `x=2DV`.

A `j=1` hit at x requires `d z≡−1 (S)`, `d|D, z|2V`. Write `m=min(d,D/d)`. By §16.2,

    L<m≤√D≪√N,           m≡−1/z or z/16 (S),

since `16D≡−1 (S)`. For each such m the prime must be `−S mod 8Vm` as well as `1 mod S`. By Brun–Titchmarsh at `8VmS≤N^{1/2+o(1)}`, relative to the preceding lower bound this costs `≪_M (log log N)/m`, using `n/φ(n)≪log log n` (q is fixed with M). The sum of `1/m` in either residue is `O(1/L+(log N)/S)`. Thus the proportion lost is

    ≪_M τ(2V)(log log N)(1/L+(log N)/S)=o(1)

by the divisor bound. This is why merely bounding the *number* of splittings would miss the issue: the forbidden very small divisors are removed arithmetically before applying distribution.

Finally discard for each A the primes with `p≡1 (A′)` for another candidate A′ not dividing Q. Again by Brun–Titchmarsh the lost proportion is `≪Σ 1/A′=o(1)`. A retained p can occur only boundedly often, since all its other indices A′ must divide the first Q and are >T. There are `≫_M T/log T` choices of A by the fixed progression PNT. This gives `≫_{M,δ} N/(T⁴ log T log N)` distinct primes, proving the theorem.

### 16.4. A second word can break the prime-power obstruction

With two words (14) at the same x, write their data as `(u,w)` and `(u′,w′)`, so `2u+w=2u′+w′=S`. The **crossed** choice `V=uw′` works in II iff `uw′|r` and `uu′≡1 (S)`, and in I iff `uw′|r` and `p uu′≡1 (S)`. This is just `uw′≡−2uu′ (S)`; the divisibility is automatic for `gcd(u,w′)=1`. Likewise exchange the two inputs. In contrast with §16.2 this can work at **prime S**, where the diagonal II transfers are impossible.

For example at the prime `p=5620566841≡1 (840)` take `S=479`, `x=1405141830`, `(u,w,D)=(9,461,169335)`, `(u′,w′,D′)=(213,53,62235)`. Here `p≡1 (S)` and `uu′=4S+1`. Neither diagonal works for either branch and `j=1` fails completely at x. Both crossed V's, 477 and 98193, pay both branches with `j=2` (exact replay), the II parameters c being 1 and 205 respectively. This is a sufficient two-input rule, not a necessity or an exclusion of other rules on either of these particular inputs.

## 17. Why no bounded arithmetic link can handle an arbitrary U₇ witness

**Isolation theorem (PROVED rel. §7 and its inputs).** Fix positive integers H,J,M with `8|M` and a finite computation tree as in §7. On some reduced progression inside `1 mod M`, **every sufficiently large prime** has J supplied U₇ words (14) and J supplied odd-V `j=2` II exits giving 2J distinct triples. Give the tree p and **one** of these inputs, even with its complete construction parameters. For each of the 2J choices:

* It cannot output **any other ES triple**, even with no size, type or radius constraint (up to permutation).
* From any of the J words it cannot produce a fan payment of radius ≤H. From any of the J exits it cannot recover **any U₇ word**. Both predicates can even be made true independently by a radius-one congruence.

Allow the terminal polynomial-root menus of §7 for all three denominators, for the three labels `j,r,V` of §14, or for all three word letters. An ordinary arithmetic tree outputting a U₇ modulus alone can recover the word by division with remainder before its terminal readings. Isolation concerns each supplied input *separately*, not a tree given several of them. Unlike an index lower bound (`Z60_LOPEZ.md` Prop D), here the algorithm already has an actual unbounded witness.

**Two versions of one polynomial.** Use independent positive variables u,v,w and set

    P=XYZ−X−Z,    X=A u,    Y=8v/A,    Z=w,    F=XY−1,    G=YZ−1.

* For the first assertion take `A=2`, u odd; this is (14) with `D=v`. At `P≡1 (8)` w is odd.
* For the converse take `A=16`, v odd. This is a **half-integral middle letter**, not an integral U₇ witness. At `P≡1 (8)`, `w≡7 (8)` and `V=v w−2`, `r=uV` give `8r−P=w`, `w|V+2`. For sufficiently large u,v,w at prime P these are legal cuts of the explicit donor: `w<P` and `r=(P+w)/8`.

**Realization.** The primes can be chosen by the §7 argument with the following details. Start the variable order at `u,v,w`, P affine in the last variable; no second prime variable is needed. The local pinning hypersurface is **P=1**: take the open chart where `F=8uv−1` is a unit, `w=(1+Au)/F`, imposing the indicated parity at 2. It is nonempty at every prime (at odd primes take u near zero), and the hypersurface is irreducible since `F,1+Au` are coprime polynomials. Thus the same simultaneous avoidance on the chart works by polynomial nonvanishing after clearing F. This allows imposing `P≡1` at every fixed modulus required in the polynomial argument below, after freezing all gcd's. In the Schur step only P need be a unit among the input values; every denominator factor independent of the last variable is coprime to P. The last-variable test and the coefficient-pair construction of §7.4 apply unchanged, omitting the auxiliary prime X. All additional variables added by floor steps are independent polynomial coordinates beside u,v,w. For the three fan labels include also the finitely many rational functions of polynomial roots giving the three denominators (§2, p times the adjacent products), in the denominator tests before choosing the fresh primes. The inputs here mean p and the u,v,w in the displayed construction (thus also their word, exit or triple as applicable), not the auxiliary choices made in trapping a given tree. Thus success requires polynomial identities with integral positive specializations.

To do this simultaneously, take both versions through gcd-freezing and polynomial preparation **before** choosing the Hilbert and Schur primes. Include in both base moduli all primes needed for either version, including the small-prime, constant and content exceptions for the final coprimality steps (§7.4 with `E=C∏H`, where `P=C u_n+D` in the final variable). The latter lists are known before choosing the fresh primes. Choose the fresh primes disjointly for the two versions and away from these base primes. At common base primes choose local representatives **exactly on P=1**, with `C≠0`: C cannot vanish identically on this chart since independent of the last variable. Approximate them to the precision U of §7.4 so each output prime progression is 1 locally modulo its own modulus part supported there. Each version uses the same W-classes for its J copies. Avoid the other version's fresh primes in E, and make the outside primes of E disjoint for all 2J copies as in §7.4, prescribing nonvanishing of E at the finitely many primes to be avoided. Hence CRT is compatible: the base residues are 1, each fresh prime affects only its own version with agreeing residues, and remaining modulus primes occur only once. The earlier variables u,v of the original chart are fixed before the last variable; choose `8uv−1` successively larger in the copies (u,v still admit arbitrary largeness). Finally impose `p≡−1` at another fresh prime `7 mod 8` for both U₇ and a radius-one II solution (residue 1 in §16.1). This remains a reduced progression.

**Polynomial test.** A polynomial triple satisfying the reciprocal identity with positive specialization is independent of the extra variables by §7.3. For a word identity the same holds by taking degree in an extra variable: if the degree of the product is positive it dominates both subtractions unless only one outer letter varies and the product of the other two is identically 1, which cannot give P. Work over `ℚ[X,Y,Z]`; the numerical evaluations still use the displayed scales.

One has `FG=1+YP`, and the quotient modulo P is `ℚ[X,Y,1/F]` by `Z=X/F`. Its units are constant multiples of powers of F. A representative of `λF^j` of degree ≤3 has `|j|≤1`: the leading monomial of `F^j` or `G^(−j)` omits one outer variable whereas a nonzero multiple of P has leading form divisible by XYZ. Consequently a unit of degree ≤3 which must specialize to a quadratic nonresidue mod p is, up to swapping X,Z,

    f=λF+κP,        λ∈ℚ*, κ∈ℚ,                                      (15)

since all fixed nonzero rational constants can be made residues by the prepared congruences. No such f divides `P+z` for constant z, by degree and `P≡−X (F)`. Moreover `f+1` is irreducible unless `f=F`: when `κ≠0` use linearity in Z with coefficients `κF, λF+1−κX` coprime, and otherwise use linearity in Y.

Apply the **polynomial ET reduction** and degree argument of §5, now with 3 replacing 2, ordering `deg a≤deg b`. It uses only irreducibility of P, its degree and the prime input, not integrality of a,b,c,d at specialization. Thus `deg(acd)≤3`, with d in I or `f=4acd−1` in II a unit modulo P specializing to a nonresidue. We classify the triples themselves to avoid any normalization issue.

**I.** Write d as in (15). Then `deg a≤1`, so a is constant as a unit modulo P. For c constant `4acd−P` cannot divide `aP+c` by the same form (15). Otherwise c is linear, `d=λF`, and `f=4acd−P` divides `4a²d+1`, so has degree at most two. Cancellation of the cubic term forces `c=Z/(4aλ)+C₀` for constant C₀, hence `f=4aλC₀F+X`. For `C₀≠0` the divisibility fails by comparing the X term. For `C₀=0` it requires `4a²λ=1`. Then `b=(aP+c)/X=aG` and `Pabd=PFG/4`, nonintegral in both versions: FG is odd or half an odd integer. No Type I survives.

**II.** Write f as in (15). If `f+1` were irreducible, a and c would be nonzero constants modulo f and `fb=a+cP` would contradict the nondivisibility above. Hence `f=F`. Now `4acd=XY` and `c≡aY (F)`. By distributing X and Y between a,c,d and setting `XY=1`, the only options are (i) a constant and `c=aY`, or (ii) c constant and `a=cX`. Indeed Y has exponent −1 in X on this hyperbola and only one of the two monomial factors can contribute to the exponent difference −1. Substitution gives respectively `b=aG` or `b=cZ`, hence the denominator lists

    (XG, PXY, PXYG)/4,         (XYZ, PXY, PYZ)/4.                     (16)

Return to the original orientation. At `A=2`, the first list fails in **either** orientation by its first entry, leaving only the second, the (★) input. At `A=16`, the second list fails by the YZ entry and the first fails when reversed by the ZF entry. The first list as written is exactly the supplied II triple `(a,b,c,d)=(2,vw−2,v,u)`. Within each version the triples from distinct copies differ: the normalized pair `(a,b)` for (★) is `(2u,w)` with `w=(p+2u)/F`, and for the other version `(2,vw−2)`; choose u distinct in the first version and `v/F` distinct in the second (take u sufficiently large). The pairs are coprime by the prime equation in the first case and by parity in the second. They identify the ratios of the two p-multiples. In particular the first version has `min(a,b)>H` for large enough choices, so §14.1 rules out a payment of radius ≤H for this same triple. This proves isolation and the forward obstruction.

Conversely suppose an integral U₇ word is obtained, with polynomial letters `X′,Y′,Z′`. Total product degree is three by the same dominance argument. Its `f=X′Y′−1` is a unit mod P by the word identity, and a nonresidue by `Z60_LOPEZ.md` Lemma 7(ii) and reciprocity. Thus (15) applies. As `f|P+X′`, irreducibility of `f+1` is impossible: X′ would be a nonzero constant modulo f. So `f=F`, and `X′|XY`, `X′≡X (F)` force `X′=X` and `Y′=Y`. In either orientation Y evaluates to a half-odd-integer. This proves the converse.

**Scope and live problem.** A universal transfer must use more than the §7 operations on a *supplied* witness. Selecting a different word or using unbounded divisor information is not ruled out. In particular at a hypothetical radius-one miss, look for a word (14) with `u²∈{1,1/p} mod S` or a pair with `uu′` there and the cross divisibility; §16.4 avoids the prime-power obstruction to the first II test. We do not know how to force such words, or U₇ itself; alternatively one can look directly on the T-only side of §16.1. Neither implication between the unrestricted prime predicates is refuted.
