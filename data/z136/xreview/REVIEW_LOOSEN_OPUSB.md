# REVIEW — z136 LOOSEN (`notes/z136/LOOSEN.md` at `c44db6aeb`), independent hostile cross-lab (Opus, "B")

Reviewer: Claude Opus (Anthropic), reviewing work written by Astra (GPT). Object: `git show c44db6aeb:notes/z136/LOOSEN.md`.
`git diff fe0055107..c44db6aeb` touches that note only: no scripts or data were committed, so the only code is the
inline §1 script.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in anything I checked. The finite 2521 claim replays with two engines. Every exponent and
constant checks to the digits printed. The §§3–4 rank, degeneracy and rigidity arguments hold up line by line at the
level of detail given. The fixes below are about **scope and meaning, chiefly at σ=−1**, quantifiers in §0, and labels.
Nothing here is a CLAIMED proof of ES or comes close to one; the note itself says so (§7 "Gap").

Triage: agree **BARRIER-SCOPED / METHOD-CX**, STATUS delta none. It belongs in one FRONTIER §6 line, merged with the
RADIAL/ALLOY/OFFSET distinct-root line (same root cause: distinct funded roots are typical only up to a polylog label),
plus a WAVES line. It does not meet the STATUS test.

## Required fixes (by location)

1. **Meaning at σ=−1 (§0 Result, §1 Theorem A, Comparison, §7 Gap).** At minus, `x=r/s≡−1` *is already a payment*
   (`B(x)|B(r)B(s)|Z`). The reserve M and the second congruence `r²≡−M` add nothing to paying the row. So Theorem A's
   minus-sign maximum is the maximum of an artificially constrained object, not the largest label paid by a genuine
   minus pair. The actual minus-pair problem has **one** congruence on five blocks (a,b,c,d, unused). By the same
   heuristic, `c log c−c+1=c log 5` gives `c≈12.6`, `h≈20` (reviewer heuristic, unproved). The tail beyond that is
   only bounded by ALLOY §4/OFFSET (2). So at minus, scale (2) is not "the largest label" for paying with two genuine
   fractions. Required: one sentence in Scope and next to Theorem A saying that at σ=−1 the quantity is the (1)-structure
   threshold, M is redundant for payment, and genuine minus pairs alone are not analysed (and are expected to reach
   larger labels). At plus, M is essential (`w=rs/M`), so the plus reading stands as written. Theorem B's minus clause
   ("x avoids the reserve; every other payment needs both terms of M") is correctly scoped, but it should add that this
   presupposes a full (1)-triple was found, which a minus payment does not need.
2. **§0 Result quantifiers.** The second sentence reads as pointwise. Add: "for all but a relative o(1) of primes
   p≡1 (8) in (P,2P], at every R≥L^5.94"; define "heavily" as ">.003 log log P distinct primes, which may be taken
   >L^A, other than p"; and say "every payment" means every completion `w≡−1, B(w)|Z` of that row. Replace "if M can
   be chosen last / if M itself pays" by "(1) with `M≢−1` / with `M≡−1 (mod R)`". The first sentence should also say
   "outside a proportion η, for K=K(η)".
3. **Label.** Split it: **CERTIFIED** for the 2521 statement (one author engine; independently replayed in this
   review) and **PROVED** for A and B. The "rel." list cites ALLOY §4 and OFFSET §§1–4, which are *internal* notes
   (cross-reviewed ACCEPT-WITH-FIXES), not published theorems; say so. Note that the analytic steps of §2 (Shiu/Selberg
   applications), §5 (9) and §6 (the transfer) are given at sketch level, so cross-review is owed (Review: none). Drop
   the duplicated "Mertens".
4. **F1 screen line (§0).** "Keeping the X square intact, M cannot have Jacobi sign −1" is opaque. State it plainly, as
   OFFSET does: on substituting an odd square for p, every prime of Z (including p on X, since p≡4N) has Jacobi symbol
   +1 at R, so `(−M/R)=−1` because `R≡3 (4)`. Hence (1), and indeed every payment, is impossible: the method correctly
   fails F1.
5. **§1 2521 wording and coverage.** "No such genuine pair" should read "no genuine r,s (repeats allowed) admit any
   M". Genuine sign pairs exist in abundance: on X there are genuine pairs with `r≡±s` at 56 shifts `R<p` (see
   replay), and none extends to an M. Also state that Y completeness for unbounded R rests on the inverse-enumeration
   lemma (k<p). I verified that lemma algebraically, and brute force agrees below R<20000.
6. **§3 "Above the polylog range".** Cite the exact inputs: ALLOY §4 Theorem gives `P(log)^C/T^{1/3}` on X (stronger
   than `Q^−.0002`), and OFFSET (2) gives the Y bound. Say explicitly that OFFSET's escape (`r=V/2, s=1/2`) and ALLOY's
   exceptional (4) (`d=1`) are non-genuine. This is what the text means by "unit entry"; I checked both.

Optional (form): the note is very compressed. Sentences such as "Signs are automatic at prime powers given equal
squares" (it means: at odd prime powers `r²≡s²⇒r≡±s`) and "the balance in restriction 3 matters: 3^(6/7)<√7" need
one clause each. The asymptotic onset is astronomically large: for prime R, `T/K≥L^5.94` needs `L^.00022≫W^1.75K`,
i.e. W of order 10^5. The note does say "purely asymptotic"; a concrete order would help readers.

## What I checked (by hand unless stated)

**Payment and (1).** The X identity `1/N+R/Z=4/p` and the Y identity `1/(pN)+R/N=4/p` check. Integrality follows from
`u|Z, v|Z, R|u+v`. `gcd(R,Z)=1` on both rows. Plus gives `rs/M≡r²/M≡−1`; minus gives `r/s≡−1`. Every solution with
first denominator N (resp. pN) has this w-form, so "every payment on the row" is well defined.

**Constants (scripted, `num.py` below).** `c=6.10534/4.06619`, `h=5.94022/2.63748`, `u=.92973/.72085`. The identity
`c−1=h(du−1)` holds to 1e−15, so (8) is `(Q/T)^{1−du}`. The W-exponents of T are −1.745, −.582 (d=2) and −1.290, +.127
(d=3). The raw-moment exponents 6 and 3 confirm the "Comparison" claim. The derivation of (7) and its summation over n
to `(H_R/R^d)^u` are correct.

**§3 ranks.** The 7-column maps for d=2 and d=3 are surjective on units, including the X translation by a p-column and
the Y augmentation. The count `H_Rφ^{7−d−ρ}` is exact.

**§3 degeneracies.**
* Collinear triples in (6): exactly `abh₀, cdh₀, efh₀, acf, bde`; no four points are collinear.
* X without p: the relations `fc²+ed²`, `fa²+eb²` and `ad−σbc` each omit a whole line through h₀. The last is nonzero
  only by `r≠s`; this is where distinctness enters.
* X with p, derived from `p≡4N`: all seven omission relations listed, for `M=pe/f` and for `r=pa/b`. The only possible
  zero is `4a²d⁴e²h₀=c²`, which forces `d=1`, non-genuine.
* The collinear-omission principle (an orthogonal integral combination omits the whole line) is correct.
* Y: the OFFSET §2 table, nonzeroness, and the `a,e` exception (`c=1`, non-genuine under all symmetries).
* k=0 location of `z≫Q^.3` (degree ≤3 multiples of R ≥R) and its harmonic saving.
* d=3 planes: through 0, at most 5 points (a coordinate plane); off 0, at most 3. The projection
  `(x₁−x₂, 2x₁−x₃)` maps the signed axes onto (6) injectively, so the d=2 rules transfer.
* Power checks: `5−5.90`, `5−5.2`, `4−5.2`, `2−2.6` are all negative.

**§4 rigidity.**
* Restriction 2: exponent −.0083 at `Q=L^5.95`.
* Restriction 3: exponent −.00239 at `L^5.94`. This is tight but positive margin, and only W^C/L^{o(1)} losses are
  absorbed.
* Rank-3 count: exponent −.0471 at `Q²=L^11.88`. The weight bookkeeping (z=3 and 3/500, `θ=c/21`, `Σz=21+6/500`) is
  correct.
* The digit charging matches (3) exactly at squarefree large primes.
* τ argument: `|τ|=1` contradicts F's long zero-digit subslot via the opposite pairs. With `τ=0`, the condition
  `l_r+l_s+2l_M=0` with digits in {−1,0,1} has exactly the solutions 1, `x^{±1}`, `y^{±1}`. On X, `j=λ·z_p` matches the
  p-exponent, and v using p while p is unused in (1) is forced into rank 3.
* `v/v₀` is a ratio of short subslots with exponents ≤2, so only `L^{o(1)}` choices of R remain. Cost `L^6/Q²`.
* Both signs: at plus, x≡+1 is not a payment, so every payment spends ≥6 blocks. At minus, x pays with 4 blocks. The
  exception list is correct for both.

**§6 (15).** I enumerated all directions in (6) by hand.
* d=2, i=1: maximum `Σm_t log m_t = 6 log 3=6.592` (direction (1,1)) against `3.5 log 7=6.811`. The crude 19-pair count
  is correctly rejected.
* d=3, i=1: maximum `3 log 3`, against 4.540.
* d=3, i=2: maximum `5 log 5=8.047`, against 9.081.
* Rank-d diagonal exponents: `−.2h<0` in both cases.
* The rank-d identity argument via tags (`(κ,0)` cannot lie in a graph) is correct.

**§7.** Minimal budget `max(|a|,|b|)+[|a|>|b|, a≢b (2)]`, from `cost=max(|t|,|a|)+|t−b|`. The squarefree support
criterion holds. Also checked `|t|+|t−b|=max(|2t−b|,|b|)` and the `q²≢1` step rule.

**§1 inverse enumeration (Y).** `k=4Hat−p=(4Ha²+1)/R`, `0<k<p⇔4Ha(v−a)>2`, `k≡3 (4)`, `kv=pa+t`, `gcd(a,t)=1`,
`(p+k)/4=Hat`. The author's floor `//k` can only add spurious R; it cannot lose genuine ones.

**F1.** `(−R/l)=(p/l)` on both rows, and `(−R/l)=(l/R)` for `R≡3 (4)`. Then `2|N⇒R≡7 (8)`. This confirms fix 4.

## Replays (scratch `mktemp -d`, `ulimit -v 2000000`, uv, a single process, each under 1 s)

* **Author script** (inline §1), verbatim. Output: X `23:6, 31:0, 55:2, 87:0, 111:0, 471:2, 1583:0`; Y `15,27,35,83:
  0`. This matches the note.
* **Independent engine** (code below; factorization-based coprime-pair enumeration, no shared code):
  * X paid rows `[23,31,55,87,111,471,1583]`, matching the note.
  * (1) tested at **every** X shift `R<2521, R≡3 (4)` *without* the paid-row filter, with repeats allowed: genuine
    sign pairs occur at 56 shifts, including 23 (6), 55 (2) and 471 (2), but there are **zero** M-hits at any shift.
  * Y: own inverse enumeration with each candidate verified paid gives `[15,27,35,83]`; brute force over all
    `R<20000` gives the same list. (1) has zero pairs on all four.
* **Controls**, each confirmed (budget, sign, `r²≡−M`):
  * 2521: X `R=23`, `r=4, s=7563, M=53`. Exact budget `Z=2²·3·53·2521`; σ=−1; non-genuine.
  * 409: Y `R=119`, `r=s=2/3, M=26`. `N=2³3²13²`; σ=+1.
  * 3361: X `R=39`, `r=2/5, s=5/3361, M=17`. Budget equals Z exactly; σ=−1; genuine. This is a positive control showing
    the 2521 null is not vacuous.

**Not checked:**
* the internal details of the (4)/(5) proof (Selberg two-form sieve constants, Rankin smooth part, Shiu
  hypotheses/uniformity, the local `1/√W`);
* the §5 mass claims (9), (12) and the composite-label lower bounds;
* the (13)–(14) cross-moment derivation beyond its structure (distinct shifts share only primes dividing `R−S`; tags
  are unshared);
* the §6 transfer bookkeeping (fundamental lemma level, BV, multiplicities);
* the ALLOY §4 and OFFSET §§2–4 proofs beyond confirming that their exceptional zeros are non-genuine;
* the hard-class transfer;
* no priority search, no Lean, no other primes beyond the three controls.

## Appendix: independent engine (`indep.py`) and constants (`num.py`)

```python
from math import gcd, log
from itertools import product
def fac(n):
    f={};q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def coprime_pairs(f, lo):
    # all (a,b) coprime with a*b | Z given factorization dict f; yields (a,b,remaining dict)
    ps=list(f)
    opts=[]
    for q in ps:
        e=f[q]; o=[(0,0)]+[(i,0) for i in range(1,e+1)]+[(0,i) for i in range(1,e+1)]
        opts.append(o)
    for ch in product(*opts):
        a=b=1; rem={}
        for q,(i,j) in zip(ps,ch):
            a*=q**i; b*=q**j; rem[q]=f[q]-i-j
        if a>=lo and b>=lo: yield a,b,rem
def test(Z,R,need_distinct=False):
    f=fac(Z); hits=[]; npairs=0
    for a,b,r1 in coprime_pairs(f,2):
        for c,d,r2 in coprime_pairs(r1,2):
            if a*d<b*c: continue
            sg=[s for s in (1,-1) if (a*d-s*b*c)%R==0]
            if not sg: continue
            npairs+=1
            for e,g,_ in coprime_pairs(r2,1):
                if (a*a*g+b*b*e)%R==0: hits.append((a,b,c,d,e,g,sg))
    return npairs,hits
def paidX(p,R):
    N=(p+R)//4; Z=p*N; f=fac(Z)
    return any((u+v)%R==0 for u,v,_ in coprime_pairs(f,1))
def paidY(p,R):
    if (p*R+1)%4: return False
    N=(p*R+1)//4; f=fac(N)
    return any((u+v)%R==0 for u,v,_ in coprime_pairs(f,1))
p=2521
# X: test (1) at EVERY R<p, R≡3 mod 4, without paid-row filter
Xpaid=[R for R in range(3,p,4) if paidX(p,R)]
print("X paid:",Xpaid)
Xhits={}
for R in range(3,p,4):
    n,h=test(p*((p+R)//4),R)
    if n: Xhits[R]=(n,len(h))
print("X R with genuine sign-pairs (r>=s, incl r=s): (npairs, nM-hits)",Xhits)
# Y: independent inverse enumeration (own code), then verify each candidate is paid directly
cand=set()
for k in range(3,p,4):
    n=(p+k)//4
    for a in range(1,n+1):
        if n%a: continue
        for t in range(1,n//a+1):
            if (n//a)%t or gcd(a,t)!=1: continue
            H=n//(a*t)
            if (4*H*a*a+1)%k==0:
                R=(4*H*a*a+1)//k
                if R%4==3 and paidY(p,R): cand.add(R)
print("Y paid (inverse enum, verified):",sorted(cand))
brute=[R for R in range(3,20000,4) if paidY(p,R)]
print("Y paid brute R<20000:",brute)
for R in sorted(cand):
    n,h=test((p*R+1)//4,R); print("Y",R,n,len(h))
# controls
def chk(face,p,R,r,s,M):
    from fractions import Fraction as F
    r,s,M=F(r),F(s),F(M)
    Z=p*((p+R)//4) if face=='X' else (p*R+1)//4
    B=lambda t:t.numerator*t.denominator
    inv=lambda t:pow(t.denominator,-1,R)*t.numerator%R
    return Z%(B(r)*B(s)*B(M))==0, [sg for sg in(1,-1) if (inv(r)-sg*inv(s))%R==0], (inv(r)**2+inv(M))%R==0
from fractions import Fraction as F
print(chk('X',2521,23,4,7563,53), chk('Y',409,119,F(2,3),F(2,3),26), chk('X',3361,39,F(2,5),F(5,3361),17))
```

```python
from math import log
def root(d):
    lo,hi=1.0001,50
    f=lambda c:c*log(c)-c+1-c*log(7)/d
    for _ in range(200):
        m=(lo+hi)/2
        (lo,hi)=(m,hi) if f(m)<0 else (lo,m)
    return lo
for d in (2,3):
    c=root(d); h=c*log(7)/d; u=log(c)/log(7)
    print(d,round(c,5),round(h,5),round(u,5),"du",round(d*u,4),"c-1 vs h(du-1)",c-1,h*(d*u-1))
    for b in ((-1,0) if d==2 else (-1,2**u-1)): print("  T W-exp b=%.3f:"%b,(b-.5)/(d*u-1))
c=root(2);h=c*log(7)/2
print("restr2 exp (Q=L^5.95):",5.95+c-1-(c+.01)*log(c))
print("restr3 exp - 5.94:",c-1-.1*c/7+(c+.01)*log(7/c)+.79*log(10/9)-5.94)
th=c/21
print("rank3 exp - 2*5.94:",c-1+6*th/500+(c+.01)*log(21/c)-.79*log(3)+.006*log(500)-11.88)
print("3^(6/7)",3**(6/7),"sqrt7",7**.5,"19 vs 7^1.5",7**1.5)
print("15 bounds: d2i1",3.5*log(7),6*log(3),3*log(3)+4*log(2)," d3i1",7/3*log(7),3*log(3)," d3i2",14/3*log(7),5*log(5))
print("sec3 thresholds: L^5/Q at 5.90:",5-5.90," d3 L^5/Q^2 at 2.6:",5-5.2,"L^4/Q^2",4-5.2,"L^2/Q",2-2.6)
print("raw moment exps:",[6/(d-1) for d in (2,3)])
c3=root(3);h3=c3*log(7)/3
for (dd,hh) in ((2,h),(3,h3)): print("rank-d diag exp",dd,(.8-dd)*hh-hh+dd*hh)
```
