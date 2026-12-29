# Hostile cross-lab review: `notes/z131/BACK.md` at `17efde840`

Reviewer: Opus (Claude), side agent z131-rback. Author: Astra. Pin: `17efde840` (diff `a0563abc2..17efde840` = this note only; no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** §1 (both tests, the order and tie claims, credit maximality) is correct as stated, and so are the
§2 identities (3)–(4). One sentence in §2 is misleading at a prime (F-1 below). Its "iff" is true but can never hold, and once
that is fixed the paragraph's conclusion is *stronger* than the note states. The label PROVED (elementary) and the triage NULL
are right. No CLAIMED proof and no major flaw.

## 1. What was checked line by line

**Set-up.** With `d=(u,x/G)`, the parametrization `x=Gdv`, `u=dh`, `(v,h)=1` is bijective onto the lifts (given (G,d,v,h),
`(dh,dv)=d`). The coprimality of a and c with k follows from (1) together with `(k,p)=1`. ✓

**Reduction to (2).** For I, multiplying `1+4Gd²h²` by v and using `4x≡p` gives `k|v+pdh²`, so `k|cv−adh²`. If these are
unequal, then `cv≥k` or `adh²≥k`, hence `max(v,d)≥k/(4P³)`, which is stronger than the stated `k/(8P³)`. For II,
`k|v+dh²` and positivity give `max(v,d)≥k/(8P²)`. ✓
* **v large.** `Gd²≤(Gd)²=(x/v)²<16p^.5`, sharper than the stated 64. I is impossible because `0<1+4Gd²h²<k`. II reduces to
  `k|4Gd²h²c−a`, which is nonzero because `c>1` and `(a,c)=1`, and smaller than k in absolute value. ✓
* **d large.** `Gv²≤(Gv)²<16p^.5`. The multiplied congruences are `k|4Gv²+p²h²` and `k|4Gv²+ph²` (from `4Gdv=4x≡p`). Clearing
  c gives `4Gv²c²+a²h²` (positive and `<k`, so I is impossible) and `4Gv²c−ah²` (so the second equality holds). ✓
* **Converse.** x is a unit mod k, because `(x,k)|p` and `k<p`. ✓

**The I test.** From `h²|c` we get `c=h²c′` and `(a,c′)=1`, so `d=c′n` and `v=an`. The condition `ac/h²|x` ⇔
`ac/(ac,x)|h²` ⇔ `I|h`. A valid h exists iff `I²|c`. The minimum is at `h=I`, and the credit `x/(an)` is maximal and
divisible-maximal at `n=1`. ✓

**The II test.** `4c|ah²` ⇔ `H|h`. The reduction `h→H` keeps the credit and the lift valid, since `(h/H)²|Gv²` and
`(h/H,v)=1`. At H, `v²|D` together with `(v,H)=1` ⇔ `v|V`, and integrality of d ⇔ `v₀|v`. ✓

**Order and ties.** `(4c,a)=(4,a)=g`, and `H=s(4c/g)≥√(4c/g)≥√c≥I`. I checked `D=(a/g)·sf(4c/g)` and `D|a·sf(c)` in all
three cases `g=1,2,4`. In the case `g=2`, c is odd because `(a,c)=1`. If I is present, then `a·sf(c)|ac/I²|x` gives
`v₀=1`. ✓ The bound `H≤2c` follows from the monotonicity of s under divisibility. ✓

**§2 identities.**
* (3) `kλ=v+db²`, `Nd=pλ+v` and `Nk=pb²+4Gv²` all follow by direct expansion. `t≡−1 mod 4Gd` because `k≡−p mod 4Gd`. `N>b²`
  because `p>k`. ✓
* (4), with its converse, `m≡−b (4)`, `(v,b)=1` and `k=v+db²≡3 (4)`. ✓
* `k<p`: since b is odd, `m≥b+2`, so `mp>bp+4v²`. ✓
* (1) holds with `a=4v², c=b`, and the quotient there is exactly `j=m`. `H=s(b)=b`. ✓
* The ★ word `(u,B,C)=(b,m,d)` at 4p. ✓
* The 4|d solution, made explicit with `e=d/4`: `4/p = 1/(bme) + 1/(4pme) + 1/(4pbe)`, because `4bme−p=v` and
  `v/(bme)=(b+m)/(4bme)`. ✓

## 2. Replays (scratch `mktemp -d`, uv + sympy, all <3 s, single process)

* **FAN §4 prime** (`p≈6.1·10⁵²`, `P=p^.05≈435.8`). For all three triples, the level k is integral and `≡3 mod 4`,
  `p^.9≤k<p`, `a,c≤P`, `(a,c)=1`, and `1024p^.65<k`. The tests give `(I,H)=(2,48),(absent,7),(5,5)` with `v₀=1` in every
  case. That matches the note. In each recorded entry I built the lift explicitly (I: `G=xI²/(ac)`, `d=c/I²`; II: `G=D/v₀²`,
  `d=xv₀/D`) and checked the congruence, `(u,x/G)=d` and the credit. ✓ Exactness at this p is **not** brute-forced, because x
  was not factored. It rests on the proof.
* **Brute force against the tests.** The brute force enumerates every `G|x`, every `d|x/G` and every h up to a bound, with
  `(h,v)=1`. For each type it takes the minimum debt and checks that the maximal credit divides all the others.
  * Exact hypotheses (1), 40 primes `p≡1 (4)` just above 10¹³, `h≤30>2P`: **184 levels, 0 mismatches**. The tests split as
    73 with no entry, 99 with I and II, and 12 with II only. In every "no entry" case, no lift exists with `h≤2P`.
  * Relaxed, with `a,c≤12` and `a,c≤25` at `p≈10¹⁴`: 275 levels, 0 mismatches.
  * Relaxed at `p≈10⁶` and `10⁸` with `a,c≤25`, `h≤60`: 276 levels, 0 mismatches.

  So the size hypotheses are slack, not sharp.
* **§2 family.** I tested odd squarefree `3≤b<40`, `m<400`, `d<400` with `p=(4bdm−b−m)/4` prime and `≡1 (4)`: **28,815
  instances**. For every instance I checked (3)–(4), `k|bp+4v²` with quotient m, a II debt of exactly b, and "I present at
  debt 1 ⇔ 4v|d". **I was never present.** All 7,156 cases with `4|d` satisfy the displayed ES identity exactly
  (Fractions). See F-1.

**Not checked:** exactness at the FAN prime by brute force; any asymptotic supply of levels (none is claimed); priority; the
§2 Assessment sentences about BIT §2 (opinion, not a theorem).

## 3. Required fixes

* **F-1 (§2, "but the I test can still beat it: it does so iff 4v|d").** At a prime p the condition never holds. From
  `p=bmd−v`, every common divisor of v and d divides p, so `(v,d)=1`. Also `v=(b+m)/4>1` for `b≥3`, so `4v∤d`. Hence **I is
  always absent** here.
  * The II debt b is the exact unrestricted minimum.
  * The maximal II credit is `x/v₀=bd(v,d)=bd`, so the "exhibited" credit is the full credit.

  Replace the sentence with this. The algebraic "iff" may stay as a remark, but it must be labelled vacuous at primes. As
  written it suggests a live competitor.
* **F-2 (§1 Lastly, `sf`).** `s(n)²/n` is the squarefree **part** (the product of the primes with odd exponent), not the
  squarefree *kernel* (usually the radical). Rename it, or say "squarefree part".
* **F-3 (§1 first line, §0).**
  * Replace "sufficiently large" by an explicit threshold. The proof's own constants need only `1024p^.65<p^.9`, i.e.
    `p>2^40`, and `P≥2`. With the sharper `16p^.5`, `p>2^32` suffices. This makes the FAN example a direct instance, not a
    separate check.
  * "Mordell classes" is not used: `p≡1 (4)` and primality suffice. Say so, or drop it.
  * Define "cheap", meaning debt `≤2P`, in §0.

## 4. Recommended (non-blocking)

* §2, "If 4|d it even gives a Type II solution": display the decomposition `4/p=1/(bme)+1/(4pme)+1/(4pbe)`, with `e=d/4`. It
  is supported by a different level (`4bme−p=v`), not by k.
* §2, "when (b,x)=1": the qualifier is needed only for the minimum to equal b. With `a=1` the credit is x in every case.
* §1 constants: `k/(4P³)` and `16p^.5` suffice. The stated constants are valid but loose.

## 5. Scope, labels, falsifiers, triage

* **Scope.** The note is accurate. It makes no claim to supply levels, makes no chain claim, and does not claim ES. The §0
  Result is correct once "cheap" is defined.
* **Screens.**
  * F1–F3 are adequate. The tests are pointwise classifications, so nothing positive is asserted at squares or composites.
  * F4 is fine.
* **Label.** PROVED (elementary) is confirmed for §1 and for the §2 identities. The rest of §2 is Assessment and should be
  tagged as such.
* **Triage.** NULL, STATUS delta none. Agreed. No master-file quotes are affected.
