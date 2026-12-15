## §0
Result: At a moving nonstatic anchor the first two 2/p windows can pay a nonintegral Type I ratio beyond every individual donor’s raw charge group (not every lcm bank); away from marked words, two-window payment needs a cube-root-sized factor from outside the assigned initial slots at large relative levels. Label: PROVED (elementary inequalities and rigidity); CERTIFIED (12049 raw-group obstruction: Python and independent Opus lattice checks).
Scope: Signed products of one-odd 2/p donors as in `notes/z107/POTENTIAL.md` §6. The bound concerns p-free final ratios in two destination charts with two assigned initial slots. No assertion that this supplies a payment at arbitrary p.
Result (R2): On infinitely many hard primes of least nonresidue ≫log p, the first two 2/p windows admit a joint Y-chart jump whose nonword ratio, level, both reduced legs, common unsupported odd factor and bank-missing output factor are all ≥p^δ for some absolute δ>0. Label: PROVED (rel. PNT and Linnik). Necessity of both rows here is among those two, at every slot of this output.
Review: cross-model Opus, `data/z109/xreview/REVIEW_ANCHOR_OPUS.md` (`bef19638a` on `cf6acbcd0`, independent 12049 lattice check), `REVIEW_ANCHOR_OPUS2.md` (`f12cb3dcc` on `ebe798c5c`, R2 and R1 scope, B=71 arithmetic replay with probable prime only). Scope and priority fixes applied.
Triage: BARRIER-SCOPED
STATUS delta: none

# ANCHOR — moving both the ratio and the anchor

## 1. The jump and its price

Fix a prime p in a Mordell hard class. Use positive integral triples summing reciprocally to 2/p with one odd entry, not all-even triples encoding ES. Their charges are ratios of entries and `2·entry/p`, with inverses allowed. For odd `h≡3 mod 4` use either

    X=(p+h)/4,       Z=X,       N=pX,       p∤h;
    Y=(ph+1)/4,      Z=pY,      N=Y.

These are **not** the chart `Z=pC, h=4C−1, p∤h` of `notes/z108/DONOR.md` §5: in the second chart `4Y−1=ph`. In both `4/p−1/Z=h/N` in lowest terms. Take any product of charges reducing to ±1 individually modulo h, total sign minus. If its reduced ratio is `a/b`, the entire price condition is `ab|N`: then with `m=(a+b)/h`, use

    (Z, Nm/a, Nm/b).                                                  (1)

Conversely `gcd(m,ab)=1`, so both complementary slots being integral requires this price. We focus on `p∤ab`, hence need `ab|X` or `ab|Y`.

**Overlap.** `notes/z107/POTENTIAL.md` §§6–7 already gave a Y-chart two-donor nonword Type I jump at 21841 outside every individual raw charge group and even outside the entire donor lcm bank. Even an infinite two-row separation with a bank-missing prime is in POTENTIAL §6 (rel. Dirichlet). For a static anchor `notes/z108/DONOR.md` §4 already has a growing common excess ≥p/(log p)^O(1) (rel. Linnik and PNT). The point of §5 here is to use the **first two windows** via (2) with level, legs and their ratio ≥p^δ, not to improve that common-excess bound.

Here is a test starting with the **first two possible smallest slots** `U=(p+1)/2, V=(p+3)/2` of 2/p, when U and V are represented. Take `F=2u/p, G=2v/p` from their respective complementary p-multiple slots. Try all 3 mod 4 divisors of `gcd(F−ε,G+ε)`, `ε=±1`, and reduce `F/G` before charging (1). No successful 4/p slot is used to get the input list. The individual charges are allowed arbitrarily large prime powers outside N.

**Actual two-row separation.** At `p=12049` take

    (6025, 80125850, 772413194)      F=13300,
    (6026, 26327065, 299899610)      G=4370.

The signs are +,− at 31. Both carry 19, missing in `2pY`. Their gcd 190 cancels, leaving `70/23`, with `Y=93380=70·23·58` and `m=3`. The output is `(1125135620,4002,12180)`. No integer ratio of its two p-free slots, so not a marked-word output (the Type I formulas in `notes/z107/POTENTIAL.md` §4 have one). This also works starting with higher source windows when the same conditions hold, not a claim about their frequency.

**No single donor at any slot of this output**, even allowing arbitrary integer powers of all its charges without individual sign tests. Exact finite check (author engine; independent check in `REVIEW_ANCHOR_OPUS.md`): 170 distinct one-odd rows. At each row, each of the three complementary ratios must be tested separately. The three `2·entry/p` generate all raw charges. In 477 cases required prime support is missing; in 32 further cases adjoining the target increases valuation-column rank mod 2; in the last case it increases rank mod 3. Either rank increase contradicts integral multiplicative generation. This does not exclude other outputs via one donor, or other two-donor realizations of this output. Nor is it an lcm-bank obstruction (`notes/z107/POTENTIAL.md` §§1–2): as the reviewer notes, `(6072,770385,2250271240)` is a one-odd donor with lcm **22 times** that of the output. The two displayed donors’ own joint bank misses both 3 and 29.

Replay `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z109_anchor.py` (stdlib, trial division). Sorted smallest slot x satisfies `p/2<x≤3p/2`. With `n=px,k=2x−p`, `(ky−n)(kz−n)=n²`, giving a first positive factor ≤n. All divisors of `n²` are covered by products of two divisors of x times `1,p,p²`, also if x=p. The code deduplicates, checks the equations and performs the modular exclusions. Of the 51 eligible F or G entries only the displayed pair and level give a Y-hit with both reduced legs >1 and some common odd prime outside `pY` (counting entries in the stated orientations). This is a fixed small input, not a CRT construction.

## 2. A relative-height dichotomy for arbitrary charge chains

Permit **any** number of rows and both signs in (1). Assign to the final coprime a,b any two initial p-free slots `U=(p+k)/2, V=(p+l)/2` with positive k,l (they need not be the same and may even be assigned after forming the product). Measure the uncovered parts

    r=a/gcd(a,U),     q=b/gcd(b,V).

For instance with the two generators of §1, if the donor at U has complementary slots `pαRL,pβRL`, `αβR=U`, `kL=α+β`, then `F=2αRL` and `r|2L`. It is the **remaining** cost after common primes disappear that matters. At 12049 the two uncovered parts are 14 and 1, not the price of either unreduced charge.

**Theorem.** For any paid ratio as above, one of the following holds, up to simultaneous interchange of a,b and their assignments:

* `h ≤ 4kl r q max(r,q)`;
* in Y, `a=kh−1, b=1, r=2`;
* in X, `a=h−k, b=k, r=2`.

The last two exceptions are marked words. Thus away from those words the larger uncovered part is at least `(h/(4kl))^(1/3)`. This does not limit the number of sources whose factors are used to make up that part, or say it must be a single prime.

**Proof.** Assume the bound fails and `a≥b`, so `a≥h/2`. In the Y chart write

    t a=r(kh−1),       s b=q(lh−1).

These define positive integers t,s: `gcd(a,U)` divides both `ph+1` and `h(p+k)`, and similarly at b. In particular `t≤2kr`. Multiplying `a+b=mh` by st yields `h|rs+qt`. Thus `rs≥h−qt>h/2`, giving `s>h/(2r)`, `b<2lqr`, `tb<4klr²q<h`. But `tb≡r mod h`, with `r<h`, so `tb=r`. Since `r|a`, we have `b=1`, `t=r`, `a=kh−1`. Now `2Uh=4Y+a`, an odd multiple of a, and `(a,h)=1`, forcing `gcd(a,U)=a/2`.

In X the corresponding equations are

    t a=r(h−k),        s b=q(h−l),

positive since `h>4kl`; use `4X−2U=h−k`. Thus `t≤2r` and `h|krs+lqt`, giving `s>h/(2kr)`, `b<2krq`. It follows that `tb<4kr²q<h` and `tb≡rk mod h` with `rk<h`. So `tb=rk`, which implies `b|k` since `(b,r)=1`; also `a+b=rh/t`, so `t|r`, `k|b`. Therefore `b=k, t=r, a=h−k`, and `2U=4X−a` is an odd multiple of a.

In X, `p=4Dab−a−b` with `D=X/(ab)`. In Y write `Y=aD`; then `h|4D+1` and `p=hEk−E−k` with `E=(4D+1)/h`. The first is a middle mark and the second has `4|hE−1`, giving the same output as (1) by substitution. ∎

In particular exact cancellation back to **only** the two assigned windows does not buy arbitrary relative height, even with many auxiliary windows. For `k=1,l=3`, full coverage would force `h≤12`. The test still leaves all common-factor cancellations in which both the initial levels and the surviving costs can grow.

## 3. Why move the ratio at all?

**Rigidity.** Start with a strict one-odd 2/p donor and the ratio `a/b` of two slots having the same p-valuation; here strict means either one or two slots carrying p, each to exponent one. If it pays at any 4/p anchor with this complementary ratio, the two anchors must have opposite types and the **same reduced level `a+b`**, with

    (a+b)²=1+Jab,        J≡2 mod 4,       J≥6.

In particular a,b are neighbours of the recurrence starting `0,1` with next term `(J−2)·current−previous`. Every such transfer also certifies a marked word. This is a different Vieta equation from the two-negative donors of `notes/z96/SIGNS.md` §8.

Indeed the 2/p slot left out has form `abD` with `k=2abD−p` dividing `a+b`, or `pabD` with `pk=2abD−1` and `k|a+b`. This follows by reducing the residual as in (1): in the second case the two remaining slots are p-free so p must cancel. The complementary slots are respectively `pDa(a+b)/k,pDb(a+b)/k` or the same without p. Hence D is odd. At 4/p the same formulas apply with 4 replacing 2. A p-multiple anchor with no second p cancellation cannot work: it would have `Z=pC`, `ab|C`, `4C−1|a+b≤ab+1`. The p-free anchor gives `4Z−p` prime to p. Thus the two orientations exhaust the exits.

If the orientation stays the same, `k≡h mod 2ab` with `k,h≤a+b≤ab+1`, so equality and D even, impossible. Otherwise `kh=1+Jab` with `J≡2 mod 4`, by reducing the source equations modulo `4ab` (p and h odd). Write `M=(a+b)²/(kh)`; then

    a²+b²=(JM−2)ab+M.

For `J=2`, M=1 is impossible and M=2 gives `(a−b)²=2`. Otherwise `T=JM−2≥4` and `T≥M`. For `a≥b` the other root `a′=Tb−a=(b²−M)/a` is integral. It cannot be negative: then `a>Tb≥M` but `0<M−b²<a`. If positive it is strictly below b (the quadratic is negative at b). Descend, preserving coprimality, until the other root is zero: then `b²=M` and `a=Tb`, forcing `b=M=1`. This gives the recurrence and `k=h=a+b`. The 4/p X output is already a middle mark. If the target is Y, the source has `p=2Dab−a−b` with one endpoint divisible by 4 by the recurrence. More directly `4Y/(ab)=(ph+1)/(ab)=2Dh−J`, so the Y payment is also at charge one. The assertion here is that a marked-word **solution is available**, not necessarily identical to the Y output.

## 4. Decision and screens

I have no proof of sign supply from the first two windows, and the inequality alone does not force any new factor to occur. In particular no construction of either the needed large uncovered parts or a bounded-height alternative for an arbitrary p. In the actual two-row search the moving B2 condition is `ab|(ph+1)/4` after cancellation (or `ab|(p+h)/4` in X); no sign, average, signed-denominator solution or size bound is substituted for it. No density or priority claim.

|Screen (`data/z58/screens`)|Scope|
|---|---|
|F1 odd squares|No square-uniform supply statement. The positive example is a strict Type I solution at a prime; such a hit at unit parameters requires the negative sign of `notes/z99/RECORDS.md` §1.|
|F2 numerator|The distinction between 2 and 4 enters `J≡2 mod 4` and the price `4ab|ph+1` or `p+h`; there is no further factor of two for 8 in general. No inference at 131,241 or C-even zeros.|
|F3 composite zeros|The valuation orientations use primality. Nothing asserted about composite 4545 or other restricted failures.|
|F4 restricted zeros|The two-donor example does not need (★), a five-mark output, or a fresh-label collision. The bound does not imply any restricted-line positivity at the prime screen or solve 3361 by a static odd rule.|

## 5. R2: a growing cross-window payment with both rows necessary

**Theorem (relative to PNT and Linnik's least prime theorem in reduced progressions).** For infinitely many primes `p≡1 mod 840` of least nonresidue `≫log p`, a one-odd donor starting at `U=(p+1)/2` and another starting at `V=(p+3)/2` pay jointly at a Y anchor. The level h, both reduced legs and even their ratio (larger over smaller) are `≥p^δ` for some absolute δ>0. So are an odd factor common to the individual prices outside `2pY` and a divisor of the output lcm coprime to the entire two-row denominator bank. Neither donor alone, with arbitrary raw monomials, recovers the output at **any** of its slots. No claim excluding other donors at these primes (unlike the specific example in §1), or other outputs. The output is not marked. Here the two charges are slot ratios rather than the twice-slot generators in §1.

**A cross-window rule before choosing any primes.** Use a sufficiently large integer `t≡151 mod 576`. Put

    u=(t−1)/3,    v=3t−1,    s=uv,    h=s+t,    L=(h+1)/32.

Here `u≡2 mod 4`, `v≡4 mod 8`, `h≡31 mod 64`, `(s,t)=1`, `(u,v)=2`. In particular L is odd. The crucial placement is

    h−1=u(v+3),             3h−1=t v.                                (2)

Thus an assignment from **opposite** windows can buy a whole leg: if

    p≡1 mod 32,       u/2 | U,        t(v/4) | V,                    (3)

then **`st|Y`**. Indeed use `ph+1=(p+1)h−(h−1)=(p+3)h−(3h−1)` with (2) to buy the coprime odd parts `u/2, tv/4`, and `32|ph+1` for the twos. The factor `v/4` of the first leg comes from the second window. The other assignment does not fix that: each window sees only its own odd part since `(U,V)=1`. This is not a violation of §2. The exact locking (2) is stronger than both signs or a size comparison. One way to get it is to start with `s=1` in `(h−1)(3h−1)=(3t+2)st`, `h=s+t`, and take the other root in s.

To realize the jump suppose also `p≡1 mod h`, and with an integer `T≡3 mod 4`, `Ts≡−1 mod h`, take

    b=Ts−1 | U,      c=3Tt−1 | V,      R=U/b,      S=V/c.

Then b is odd and `2∥c` since `t≡3 mod 4`. Use

    (U, pR Ts, pU Ts),        (V, pS Tt, pV Tt).

Their last two reciprocals sum to `1/(pU), 3/(pV)` respectively. They are one-odd since R and S are odd; U and V are the smallest entries. Last over first gives `pTs≡−1, pTt≡+1 mod h`; division cancels pT and leaves `s/t`. Apply (3), writing `D=Y/(st)`, to get

    (pY, Dt, Ds).                                                     (4)

The nonintegral p-free ratio excludes a marked output. This supplies a pointwise test for a new ratio without asking for the last divisor of Y. It still needs actual divisors of U and V. We now make the test fire with growing prices; this is a constructed family, not a prime-uniform supply argument.

**Growing parameters.** Let B tend to infinity through integers ≥71, `M=∏_{5≤ℓ≤B} ℓ` over primes. Choose t in `(M,577M]` additionally congruent to `−1 mod M` by CRT. Then `s≡8/3, h≡5/3 mod M`; also `t≡1, s≡1, h≡2 mod 3`. All fractions here are modular. Use the least positive T satisfying

    T≡0 mod (M/5)(s/8)t(s−3t),     T≡3 mod 4,     Ts≡−1 mod hL.

For compatibility, s,t are units mod h; they are also units mod L because `u|h−1`, `tv|3h−1`. The factors of `M/5` are units mod hL since `h≡5/3, h+1≡8/3` there. Also `(s−3t,h)=1` since `s−3t=h−4t`. Since `s≡1` and `c≡−1 mod 3`, neither `s−3t` nor c is divisible by 3. At an odd prime dividing both `s−3t` and L we would have `4t≡−1` and `3(h+1)=3t²−t+4≡0`, forcing that prime to be 71, impossible since `71|M`. The modulus prescribing residue zero is odd. Consequently T is polynomially bounded in M.

We have `(b,c)=1` since a common prime divides `s−3t` and hence T. Neither b nor c has an odd factor in st, by the zero congruence on T. Both are units modulo h and L: modulo h they are `−2,2`; modulo L the first is `−2` and a common prime of c and L would give `s+3t≡0`, i.e. `2t≡1`, forcing 17 by the same quadratic, again impossible. At primes of `M/5` use T; at 5 use `5|h`. Finally `3∤c` and `3|L`, so `Ts≡−1 mod L` gives `b≡−2 mod 3`.

Choose distinct auxiliary primes `W₁,W₂` above all individual parameters so far and polynomial in M (PNT). Take a prime p by

    p≡ 1 mod 3M h(h+1),
    p≡−1 mod (u/2)b W₁,
    p≡−3 mod (v/4)t c W₂.

Here `u≡−2/3, v≡−4, t≡−1 mod M` and `u≡v≡2, t≡1 mod 3`. By (2), `u,vt` are coprime to h and their gcds with `h+1` divide 4. Thus by the preceding checks the sole common factor of any two moduli is 2 between the first and third, with compatible residues since `2∥c`. The class is reduced. Thus (3) and both actual donor conditions hold. By Linnik `p≤M^O(1)`, and `p>3M` since `p≡1 mod 3M`. PNT and reciprocity give the least-nonresidue claim by `p≡1 mod 8·3M`. All of `s,t,h,s/t` grow at least linearly in M. The common cancelled factor T includes `M/5`, coprime to `2pY` because `ph+1≡8/3 mod M`. Meanwhile `L|Y` since `p≡1 mod h+1`, and L is prime to `2pUVTst` by construction, so is absent from both complete donor rows. This proves the claimed sizes, decreasing δ if needed.

**Raw obstruction at every slot.** From the first row the whole group is generated by `2U/p, b, pTs`. From the second it is generated by `2V/p, c, pTt`. To get any of `s/t, ps, pt` or their inverses (all complementary ratios of (4)), the respective W prime kills the first exponent. The prime 7 of T, absent from `pstbc`, kills the third. The second exponent must also vanish since each of b,c has an odd factor outside pst (`c>2`, `2∥c`). This proves both donors necessary in the supplied pair. The screens in §4 apply; in particular this construction uses the exact factor 32, not a uniform assertion about other numerators.
