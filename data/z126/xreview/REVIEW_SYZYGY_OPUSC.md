# Hostile cross-lab review: notes/z126/SYZYGY.md @ 134c727ee (§§9–11, assembly, escape, finite checks)

Reviewer: Claude Opus (author lab: Astra/GPT). Assigned scope: §9 (level moves with $j\ge2$), the closing assembly of the
Theorem, §10 (explicit escape), §11 (Assessment), and an independent replay of every finite claim. §§2–8 are the
complement and were reviewed separately. Here they are treated as black boxes, except for the algebraic identities
listed in B.

## Verdict

**ACCEPT-WITH-FIXES.** All the fixes are minor or about form. There is no CLAIMED ES proof, and I found no major flaw.
I agree with the triage: **BARRIER-SCOPED / METHOD-CX** (one FRONTIER §6 line), STATUS delta none.
Label: "PROVED (rel. …)" is acceptable for §9, §10 and the assembly *given* §§4–8. Mark it "cross-review owed" until
the complement review is also in (AGENTS §3).

## What was checked, and how

### A. Finite illustrations (§1, and §10 at 180289), replayed independently
* The committed engine runs as stated (`ulimit -v 500000; timeout 12 …`, 0.15 s), and its output matches §1.
* **Independent engine** (appendix A), using a different algorithm. For each remainder $m/N$ it enumerates *all*
  solutions of $1/X+h/Y=m/N$ from $(mX-N)(mY-hN)=hN^2$, over the divisors of $hN^2$ (sympy `factorint`). The note
  instead uses its coprime-split formula (1). The level candidates come from (1a), which I re-derived by hand and found
  complete: $p\nmid Z\Rightarrow4Z-jp=m$, and $p\mid Z$ splits into two sub-cases. The results are identical to the
  committed script:
  * **7681**, $u=153$, $v=2849$, $k=227$. Levels $\{227,275,3715,31762,429082\}$. There are exactly three extra adjacent
    rows, all of cost 2, and no cost-1 neighbour. This confirms "all nine faces miss" and "three more rows of cost 2".
  * **180289.** The input checks hold:
    * $180289\equiv529\pmod{840}$ and $180289$ is prime.
    * $\chi(u)=\chi(v)=-1$.
    * $E=22459$, $k=1643$, $W=24251$.
    * ★ holds with $f=11$, $y=16390$.

    Through cost 10 there is exactly one extra row: $1/13351068781323+1/40754223419+10/450723$, of cost 10. Hence the
    pair is a whole component through $H=9$ ✓.
  * **Escape at 10:**
    * the neighbour's term $10/450723$ has level 2;
    * the pivot $2/90145+\dots$ has level 2;
    * the pivot and the paid row $1/133193772203250+1/738779250+1/45075$ share a denominator;
    * all sums equal $4/p$.

    **"10 is the exact least ceiling" ✓.** The lower bound comes from the complete cost-≤10 neighbourhood, the upper
    bound from the explicit path.
  * **§10 at 180289** ("$m=1643$, $z=819$ gives exactly the new neighbour"):
    * $z\mid2Y_m^2$ and $z$ is odd;
    * $j=2m-4z=10$ and $C=(jp+2)/4=450723$;
    * the resulting row equals the cost-10 neighbour.

    Here $m=1643$ is the level $k$, reached through the common slot $pY_k=puv$. The text is correct but could say this.

### B. Symbolic identities (appendix B, sympy; every check returns True)
* **§3:**
  * $kL=16ab-1$ and $b=(aL\mu+1)/(2E)$;
  * both rows of (5);
  * $W=(2bp+1)/u$ and $4uv=pk+1$;
  * $A=2a$ and $B=2b$;
  * the §8 formula for $4C-jp$, hence $m_1$;
  * $m_2=4uT-2p=(up+1)/b$.
* **§9.2:** $(lnR-d_0x)(p+R)=n(lR^2-R+d_0j)$ and $(2Qm+1)^2-4lgQ(x-y)^2=1+4ljQ$, under $4gxy=pm+j$, $x+y=nm$, $d_0m=lp+1$.
* **§9.3:**
  * $4gn^2(Rm-j)=(p+R)^2$;
  * for $e=2$, the discriminant-type quantity is $n^2-AnE=4aun(jE-2n)$;
  * at $2n=jE$ one gets $A=j/2$ and right-hand side $(j/2)(p+E)^2$, i.e. $D_0y^2=(j/2)\mu s^2$.
* **§10:** identity (12); $4C-jp=2$; the level-2 row $2/M_0+1/(pdy)+1/(2pM_0d)$; the ★ row.
* **§11:** $E'W'=pL+4S\Rightarrow16X'Y'=4S(pk'+1)$, and $\alpha'=(E'+L)/4=k'S-Y'$.
* **§2:** $EW=pL+4S$.

### C. A toy instance of the §3 construction (exact arithmetic; *not* asymptotic)
**Parameters.**
* $a=107$: prime, $\equiv3\pmod8$, $\equiv2\pmod{105}$. Then $E=571$ and $L=285$.
* $\mu=361411$, the first admissible prime above $E^2$: $\mu\equiv3\pmod4$, $k=57972603\equiv3\pmod8$, $3\mid k$,
  $b=9650813$ is prime, $(k,E)=1$.
* $f$ is the first prime $\equiv3\pmod4$ above $4k$.
* $p=529129604642022052975088161$: $p\equiv1\pmod{840}$, $p\equiv-E\pmod{4u}$, $p\equiv L\pmod b$, $p\equiv-1\pmod f$.

**Verified:**
* $s$ and $T$ are integral and odd;
* both least-lift ceilings hold ($s=\lceil p/4u\rceil$, $t=1$), and both signs are $-1$;
* both rows (5) have cost 2;
* the levels of the two rows are exactly $(E,k,m_1)$ and $(W,k,m_2)$, with $E<k<W<p$ and $m_1\equiv m_2\equiv2\pmod4$;
* $(b,C_W)=1$ and $(k,ub)=1$;
* the §10 path is valid: root $\to$ (12) at $m=E$, $z=1$ (cost $2E-4=1138$) $\to$ the level-2 row (cost 2) $\to$ the ★ row
  (cost 1). Its adjacencies are by level $E$, by level 2, and by the denominator $pdy$.

Here $H=\lfloor a^{1/10}\rfloor=1$, so the toy cannot test isolation (see "Not checked").

### D. Line-by-line hand check of §9 and of the assembly
**§9 intro: are the level moves complete?** The five root levels are $E,k,m_1$ and $W,k,m_2$, with $k$ shared.
* $j=1$ at $E,k,W$ is handled in §§6–7.
* $j=1$ at $m_1,m_2\equiv2\pmod4$ is impossible, since a paid level is $\equiv3\pmod4$ ✓.
* $j\ge2$ forces $j\equiv-m\pmod4$ ✓, and $(j,m)=(j,4)$ ✓ (re-derived in all three cases of (1a)).
* §§7–8 cover all five root denominators for every $j$. $us$ and $v$ are below $p/2$, so they admit only $j=1$, which is a
  paid-level move.

Together the case split is exhaustive ✓.

**§9.1** ($m=E,k$; $j\equiv1\pmod4$, $5\le j\le H$).
* **Static side $D'=(m+j)/4$.** A $p$-free pair has $x+y\le D'+1<m$ ✓. A pair using $p$ fixes $p\bmod m$ for each of
  $m^{o(1)}$ splits, and $(m,840V)=1$ ✓ (checked $E$ against $a,\mu,b,f$, and $k$ against $u,b,f$). The loss is
  $\ll PHm^{o(1)}/(Vm)$ ✓.
* **$D$ and $D''$ are coprime to $V$.**
  * At the primes of $u$ ($p\equiv-E$, $k\equiv1/E$) the residues are exactly $E(1-j)$, $j-E^2$, $(1-jE^2)/E$ and $j-1$ ✓.
    They do not vanish at $a$ ($E^2\equiv1296$, $j\equiv1\pmod4$, size) or at $\mu$ (size, $\mu>E^2$) ✓.
  * At the primes of $b$ ($p\equiv L$, $k\equiv-1/L$) the residues are $E+jL$, $LE+j$, $jL^2-1$ and $j-1$. All are below
    $M^\eta$, hence below every prime of $b$, since $\lambda=\eta/10$ ✓.
  * At $f$ the residue is $\pm(m-j)$ ✓.
* **Elimination.** I re-derived the exponent bookkeeping: eliminating $x$ gives $(2,1)$, $y$ gives $(-2,-1)$, $d$ gives
  $(1,-1)$, with $|e|\le2$ and $|r|\le1$ ✓. Also $v_0\le D^{2/3}\ll(kP)^{2/3}$ ✓ and $(v_0,Vm)=1$ ✓. Divisibility by $v_0$ is
  one class of $p$ ✓, using $(j,D)=1$, resp. $(m,v_0)=1$.
* **$e\ne0$:** at most $2^{\omega(m)}$ classes modulo the odd $m$ ✓, a CRT modulus below $P$ ✓, and a harmonic sum over
  $v_0$ ✓.
* **$e=0$:**
  * clearing denominators gives $A+B\equiv0\pmod m$, with $A,B>0$ monomials and $A+B\le(H+4)\max(U)^4$ ✓;
  * the harmonic tail is $2^{\omega(m)}((H/m)^{1/4}+\log P/m)$ ✓;
  * the total is $\ll(P/V)H\,M^{o(1)}(H/E)^{1/4}=(P/V)M^{-\lambda/8+o(1)}$ ✓, since $H^5\asymp a^{1/2}$.

**§9.2** ($W$: $(l,d_0)=(2b,u)$, $j\equiv1\pmod4$; $m_2$: $(l,d_0)=(u,b)$, $j\equiv2\pmod4$).
* **Setup:**
  * $4lD\equiv-j$ and $4D'\equiv j$ ✓;
  * $D$ and $D'$ are prime to $p$ ✓, since $m\equiv1/d_0$ and $1+jd_0<p$;
  * the three orientations $(1,1)$, $(-1,l)$, $(l,-1)$ re-derived from $lp\equiv-1$ ✓.
* **Nonzero dividend.** The large variable is $\gg P/Z$ and the small part is $\ll HZ$. The dividend is then
  $O(Z^{O(1)})<m$, so it must vanish. This fails in every case:
  * on $D$, all six cases (orientation × which variable is large) fail by sign or by $4l>j$ ✓;
  * on $D'$ they fail by sign, by size, or by $lj\equiv2\pmod4$ ✓ ($2b$ times an odd $j$; $u\equiv1\pmod4$ times
    $j\equiv2$);
  * the case $(1,1)$ on $D'$ is in fact empty, since $x+y<m$.
* **Zero dividend** implies $l\mid N_0$. I re-derived all four exclusions ✓:
  * $b\mid j-1$;
  * $b\mid L-j$;
  * $u\mid j-2$, which forces $j=2$ and $D=uT$, the root's own denominator (§7);
  * $u\mid1+bj\Rightarrow u\mid2E+j$.
* **$D''$.**
  * The identities are verified symbolically (B).
  * $Q\ne0$, by parity, resp. by $(u,b)=1$ ✓.
  * The right-hand side is $\equiv1\pmod4$, so nonzero ✓.
  * $P\ll nZ^3R^2$, $x\ll P/(gn)$ and $R\ll P/(gn^2)$, which is stronger than stated and also holds for $m_2>p$. Hence
    $g^2n^3\ll PZ^{11}$ ✓.
  * The norm count is $P^{o(1)}$ per $(g,n,j)$ ✓, in the square, imaginary and real-unit cases.
  * The total, $\ll H^2\sqrt{PZ^{11}}P^{o(1)}$, is negligible ✓.

**§9.3** ($m_1\asymp2P^2/(5a)$, $j\equiv2\pmod4$).
* $D,D'\sim m/4$ force $p$ into the pair ✓. Both are prime to $p$ ✓. $D_0y\ll P$ ✓, because $y\le N_0<m/2$ gives
  $px\ge m/2$.
* $nm=jp^e+4D_0y^2$ ✓ with $n\ll Ha$ ✓.
* **$e=2$:**
  * $nk\ne4jau$ because $(k,4au)=1$, and positivity is forced by dominance ✓;
  * $D_0\ll au$ ✓;
  * vanishing happens only at $2n=jE$ (B) ✓, and gives $D_0y^2=(j/2)\mu s^2$ ✓;
  * any prime of the odd number $j/2$ would then divide $D_0y\mid D$, contradicting $(j,D)=1$. So $j=2$ and $D=C$, which is
    a §8 denominator move ✓.
* **$e=1$:** $kE=8a^2\mu+1$ is not a square ✓, since $\sqrt{kE}\pm1<\mu$.
* **$D''$:** $R\ll a/(gn^2)$. Comparing leading coefficients forces $gn^2Rk=au$, which $(k,au)=1$ rules out ✓.

**Assembly** (end of §9, and the Theorem in §1).
* $V=u^2b^2f\asymp M^{5+5\lambda}<M^6$ ✓.
* (8) gives at least $P^{1-6\theta}/\log^5P\ge P^{1-\epsilon}$ primes, since $\theta\le\epsilon/10$ ✓.
* $c=\theta\lambda/12$ gives $2\le p^c\le H$ for large $P$ ✓. So the $h\le p^c$ subgraph contains the roots and is a
  subgraph of the $h\le H$ one.
* $E,k,W$ are distinct and of the stated sizes ✓. The signs, the ceilings, $4uv=pk+1$ and ★ (the planted $f$) all hold ✓.
* The two roots are adjacent through $puv$ ✓.
* §§6–9 together cover every type of adjacency ✓.

**§10.**
* (12) is correct (B).
* The term is a unit fraction iff $z\mid2Y_m^2$ ✓; $(C,j)=1$ iff $z$ is odd ✓; the level of $j/C$ is 2 ✓.
* The interval $(\lfloor a^{1/10}\rfloor,2E-4]$ ✓. The lower end comes from isolation and the upper end from the explicit
  3-step path, which really needs ★.
* Cross-check: at $m=E$, $Y_E$ is a sieved rough tail. So $z=1$ is the only odd divisor of $2Y_E^2$ below $E/2$, and $2E-4$
  is the minimum of (12) there. This is consistent with §6.
* "Any two exposed levels communicate at cost $\le2\max-4$" ✓, through the common level 2.

**§11.** The refit algebra is verified (B). It is correctly labelled Assessment and makes no claim.

## Challenges and stress points (none fatal)
1. **What the theorem buys.** Four facts limit it:
   * $c=\theta\lambda/12<10^{-12}\epsilon$;
   * the onset needs $a^{1/10}\ge2$, i.e. an astronomically large $P$;
   * the selected primes are a density-zero subfamily (a fraction of about $P^{-\epsilon}$);
   * §10 caps the trap height at $2E-4\asymp10p^{\theta\lambda}$.

   So the content is: in this adjacency graph, *no fixed cost ceiling, nor even $p^{c(\epsilon)}$, makes every negative
   cost-2 opposite-owner start reach payment.* That is a correct METHOD-CX, not a barrier to ES. The note's Scope says
   this, but the §0 Result should state the window $(p^c,\,O(p^{\theta\lambda})]$ explicitly.
2. **Graph scope.** Rows have at most one non-unit numerator, and adjacency means a shared reduced denominator or a
   shared level. The theorem says nothing about moves through rows with two unpaid terms, or about other relaxations.
   §0 should say "in the §1 row graph (at most one non-unit term)".
3. **Dependence on the complement.** §9's counting reuses the §6 machinery: integer counts in the class mod $840V$, and
   tails coprime to $V$. It also relies on §§7–8 for the $j=2$ fall-backs. Any defect there propagates. Not assessed
   here.
4. **The asymptotic isolation cannot be tested empirically** at computable sizes: the toy has $H=1$. The finite
   illustrations are of a different, unconstrained kind, as the note says.

## Required fixes (by location)
* **§0 Review / Label:** record the reviews. Keep "PROVED (rel. …)", but add "cross-review owed" until both reviews land.
  The clause "EVIDENCE … no independent review" is now out of date: this file contains an independent replay.
* **§0 Result:**
  * replace "complementary numerator" with "common level" (the §1 term);
  * add "in the §1 row graph (≤1 non-unit term)";
  * add the escape window $(p^c,2E-4]$, where $2E-4\asymp p^{\theta\lambda}$.
* **§9.1, last sentence:** "well below $\sqrt E$" understates what is needed. The proof uses $H^5=o(E^{1-o(1)})$ here,
  and $H^2=o(E)$ in §6. State this.
* **§9.1, "prime to $Vm$":** $D$ is even when $j\equiv5\pmod8$, so $v_0$ can share the prime 2 (and possibly 3, 5, 7)
  with 840. This is harmless, costing a constant factor of at most 840 in the CRT count, but it should be said.
* **§9.3, $e=2$:** spell out "$j/2$ is odd, and any prime of $j/2$ divides $D_0y\mid D$". The text is currently too
  compressed.
* **§10:** say that the level $m=1643$ used at 180289 is $k$ (common slot $puv=pY_k$).
* **scripts/z126_syzygy.py:** add `assert p % 4 == 1` in `neighborhood`. The (1a) test `(m+j)%4` silently assumes it.

## Not checked
* the analytic content of §§2–8 beyond the identities in B. This covers:
  * zero-density pruning, the BV projection and the fundamental lemma;
  * the §5 digit uniqueness (6);
  * the §6 sieve and digit elimination;
  * the §7 faces of $W$ and $C=uT$, and §8;
* the §2 joint-rigidity bounds and the Burgess/GRH comparisons;
* "7681 has II" (DELETE §6);
* priority and the literature;
* Lean (none attempted).

## Appendix A — independent neighbourhood engine
Replay: `ulimit -v 1500000; timeout 90 uv run --offline --no-project --with sympy python -B indep.py` (0.7 s).
```python
# Independent replay of SYZYGY §1/§10 illustrations: different enumeration
# via (mX-N)(mY-hN)=hN^2 divisor method; sympy factorint.
from fractions import Fraction as F
from math import gcd
from sympy import factorint, isprime, legendre_symbol, divisors
import itertools, sys

def divs_of(fac):
    ps=list(fac.items())
    out=[1]
    for q,e in ps:
        out=[d*q**i for d in out for i in range(e+1)]
    return out

def level(p,t): return (F(4,p)-t).numerator

def pairs(m,N,h):
    """all (X,Y) positive with 1/X+h/Y=m/N; Y-term reduced numerator h"""
    fN=factorint(N); fh=factorint(h)
    fac={}
    for q,e in fN.items(): fac[q]=fac.get(q,0)+2*e
    for q,e in fh.items(): fac[q]=fac.get(q,0)+e
    tot=h*N*N; res=[]
    for d in divs_of(fac):
        if (N+d)%m: continue
        e=tot//d
        if (h*N+e)%m: continue
        X=(N+d)//m; Y=(h*N+e)//m
        assert F(1,X)+F(h,Y)==F(m,N)
        if gcd(h,Y)!=1: continue
        res.append((X,Y))
    return res

def neigh(p,roots,cap):
    D=set(); Lv=set()
    for r in roots:
        for t in r: D.add(t.denominator); Lv.add(level(p,t))
    found=set()
    for j in range(1,cap+1):
        Zs=set(D)
        for m in Lv:
            # brute: Z with level m and numerator j: 4Z-jp = m*g with g in {1,p} after reduction
            for Z in [(m+j*p)/4,p*(m+j)/4,p*(p*m+j)/4]:
                if Z==int(Z): Zs.add(int(Z))
        for Z in Zs:
            if gcd(j,Z)!=1 or 4*Z<=j*p: continue
            t=F(j,Z); rem=F(4,p)-t
            if Z not in D and level(p,t) not in Lv: continue
            for h in range(1,(cap if j==1 else 1)+1):
                for X,Y in pairs(rem.numerator,rem.denominator,h):
                    r=tuple(sorted([t,F(1,X),F(h,Y)]))
                    if max(x.numerator for x in r)<=cap: found.add(r)
    return Lv,found

def roots_of(p,u):
    v=pow(4*u,-1,p); k=(4*u*v-1)//p
    R=set()
    for w in (u,v):
        assert legendre_symbol(w,p)==-1
        c=-(-p//(4*w)); x=w*c
        d=F(4,p)-F(1,x)-F(1,p*u*v)
        R.add(tuple(sorted([F(1,x),F(1,p*u*v),d])))
    return v,k,R

out=[]
for p,u,cap in ((7681,153,2),(180289,7241,10)):
    assert isprime(p)
    v,k,R=roots_of(p,u)
    Lv,f=neigh(p,R,cap)
    assert R<=f
    ex=f-R
    out.append((p,u,v,k,sorted(Lv),[(max(x.numerator for x in r),r) for r in sorted(ex)]))
for o in out: print(o)
```
Output (abridged to rows):
```
7681: extra rows (cost 2): 1/3348124857+1/2954413+2/3843 ; 1/3348124857+2/1556775+1/1925 ; 1/3348124857+1/17017+2/4329
180289: extra rows through cost 10: 1/13351068781323+1/40754223419+10/450723 (cost 10)
```

## Appendix B — symbolic identity checks (all print True)
```python
from sympy import symbols, expand, simplify, sqrt
p,g,n,x,y,l,d0,j,R,a,mu,k,E,u,b,s,T,L,z,c1,c2,h,S,Ep,Wp,us_,vt_,t,kp,sp,tp=symbols('p g n x y l d0 j R a mu k E u b s T L z c1 c2 h S Ep Wp us vt t kp sp tp')
ok=lambda e: simplify(expand(e))==0
# 9.2: unknowns: choose g,n,x,R,l,d0 free; define p=4gnx-R, m=(lp+1)/d0, j=R m-4 g x^2
P=4*g*n*x-R; M=(l*P+1)/d0; J=R*M-4*g*x**2
print('9.2a', ok((l*n*R-d0*x)*(P+R)-n*(l*R**2-R+d0*J)))
# (2Qm+1)^2-4lgQ(x-y)^2=1+4ljQ, with y=n m - x, Q=l g n^2-d0, and 4 g x y = p m + j  (consistent with above)
Y=n*M-x; Qv=l*g*n**2-d0
print('9.2 4gxy=pm+j', ok(4*g*x*Y-(P*M+J)))
print('9.2b', ok((2*Qv*M+1)**2-4*l*g*Qv*(x-Y)**2-(1+4*l*J*Qv)))
# 9.3 D'': 4 g n^2 (R m - j) = (p+R)^2
print('9.3 Dpp', ok(4*g*n**2*(R*M-J)-(P+R)**2))
# §3 algebra: a, mu free; E=5a+36; k=(8a^2mu+1)/E; u=a mu; b=(k-u)/2; L=3a-36
Ev=5*a+36; Lv=8*a-Ev; uv=a*mu; kv=(8*a**2*mu+1)/Ev; bv=(kv-uv)/2
print('kL=16ab-1', ok(kv*Lv-(16*a*bv-1)), ' b=(aLmu+1)/(2E)', ok(bv-(a*Lv*mu+1)/(2*Ev)))
# with p free: s=(p+E)/(4u), T=(pk+1)/(4ub), v=bT
sv=(p+Ev)/(4*uv); Tv=(p*kv+1)/(4*uv*bv); vv=bv*Tv
print('(5a)', ok(1/(uv*sv)+1/(p*uv*vv)+2/(mu*sv*vv)-4/p))
print('(5b)', ok(1/vv+1/(p*uv*vv)+2/(uv*Tv)-4/p))
print('W', ok(4*vv-p-(2*bv*p+1)/uv), ' 4uv=pk+1', ok(4*uv*vv-p*kv-1))
Cv=mu*sv*vv
print('m1 formula', ok(4*Cv-j*p-(kv*p**2+(2+(8-4*j)*a*uv)*p+Ev)/(4*a*uv)))
print('m2 formula', ok(4*uv*Tv-2*p-(uv*p+1)/bv))
print('A=ks-v=2a', ok(kv*sv-vv-2*a), ' B=kt-u=2b', ok(kv-uv-2*bv))
# 9.3 e=2 zero-discriminant: 2n=jE => A=nk-4jau = j/2 and 16au D0 y^2 = (j/2)(p+E)^2
nn=j*Ev/2; Av=nn*kv-4*j*a*uv
print('9.3 A=j/2', ok(Av-j/2), ' rhs', ok(Av*p**2+2*nn*p+nn*Ev - (j/2)*(p+Ev)**2))
# discriminant e=2 general: n^2 - A n E = 4 a u n (jE-2n)
A2=n*kv-4*j*a*uv
print('9.3 disc', ok(n**2-A2*n*Ev-4*a*uv*n*(j*Ev-2*n)))
# §10 (12): Ym=(pm+1)/4, jj=2m-4z, C=2Ym-pz
m=symbols('m'); Ym=(p*m+1)/4; jz=2*m-4*z; C=2*Ym-p*z
print('(12)', ok(jz/C+1/(p*Ym)+z/(C*Ym)-4/p), ok(4*C-jz*p-2))
# ★ escape: p+1=f y, f=4d-1, M0=(p+1)/2
d=symbols('d'); yy=(p+1)/(4*d-1); M0=(p+1)/2
print('lvl2 row', ok(2/M0+1/(p*d*yy)+1/(2*p*M0*d)-4/p), ' star', ok(1/(p*d*yy)+1/(d*yy)+1/(p*d)-4/p))
# §11 refit: E'W'=pL+4S, X'=(p+E')/4, Y'=(p+W')/4, k'=(p+L+E'+W')/(4S): 16X'Y' = 4S(pk'+1)
Lq=(Ep*Wp-4*S)/p; kq=(p+Lq+Ep+Wp)/(4*S)
print('§11 refit', ok((p+Ep)*(p+Wp)-4*S*(p*kq+1)))
# alpha'=(E'+L)/4 equals k'S - Y'... with Y'=v't': alpha' = k'S - Y'
print('§11 alpha', ok((Ep+Lq)/4-(kq*S-(p+Wp)/4)))
# §2: EW = pL+4S for original
kk,uu,vv2,ss,tt=symbols('kk uu vv2 ss tt'); pv=(4*uu*vv2-1)/kk
Lo=pv+4*kk*ss*tt-4*uu*ss-4*vv2*tt
print('§2 EW', ok((4*uu*ss-pv)*(4*vv2*tt-pv)-pv*Lo-4*ss*tt))
```

## Appendix C — toy instance (all asserts pass)
```python
from fractions import Fraction as F
from math import gcd
from sympy import isprime, legendre_symbol, nextprime, factorint
from sympy.ntheory.modular import crt
def lev(p,t): return (F(4,p)-t).numerator
a=107; E=5*a+36; L=3*a-36; assert isprime(a) and a%8==3 and a%105==2 and E%8==3
mu=E*E
while True:
    mu=nextprime(mu)
    if mu%4!=3 or (8*a*a*mu+1)%E: continue
    k=(8*a*a*mu+1)//E; u=a*mu
    if (k-u)%2: continue
    b=(k-u)//2
    if b%2==0 or k%8!=3 or gcd(k,E)!=1: continue
    if any(b%q==0 for q in (3,5,7)) or any((k+1)%q==0 for q in (5,7)) or k%3: continue
    fb=factorint(b)
    if max(fb.values())>1 or min(fb)<50: continue
    break
print('a,mu,E,L,k,b,u',a,mu,E,L,k,b,u, 'b factors',fb)
f=nextprime(4*k)
while f%4!=3: f=nextprime(f)
assert f<8*k
mod=[840,4*u,b,f]; res=[1,(-E)%(4*u),L%b,f-1]
r0,M=crt(mod,res); r0=int(r0); M=int(M)
p=r0
while not isprime(p): p+=M
print('p',p, 'p mod 840',p%840)
s=(p+E)//(4*u); assert 4*u*s==p+E
T=(p*k+1)//(4*u*b); assert 4*u*b*T==p*k+1
v=b*T
assert s==-(-p//(4*u)) and 1==-(-p//(4*v)), 'ceilings'
assert legendre_symbol(u,p)==-1 and legendre_symbol(v,p)==-1 and (4*u*v-1)==p*k
r1=[F(1,u*s),F(1,p*u*v),F(2,mu*s*v)]; r2=[F(1,v),F(1,p*u*v),F(2,u*T)]
assert sum(r1)==sum(r2)==F(4,p)
assert all(t.numerator==(1 if i<2 else 2) for i,t in enumerate(r1)) and all(t.numerator==(1 if i<2 else 2) for i,t in enumerate(r2))
W=4*v-p; m1=(k*p*p+2*p+E)//(4*a*u); m2=(u*p+1)//b
L1=[lev(p,t) for t in r1]; L2=[lev(p,t) for t in r2]
print('levels r1',L1==[E,k,m1],' r2',L2==[W,k,m2], 'E<k<W<p', E<k<W<p, 'm1%4,m2%4',m1%4,m2%4)
print('s,T odd',s%2,T%2,' gcd(b,C_W)', gcd(b,(W+1)//4), ' (k,ub)',gcd(k,u*b))
# §10 escape: m=E, z=1
Ym=(p*E+1)//4; j=2*E-4; C=2*Ym-p
e1=[F(j,C),F(1,p*Ym),F(1,C*Ym)]; assert sum(e1)==F(4,p) and C%2==1 and e1[0].numerator==j
assert lev(p,e1[1])==E and lev(p,e1[0])==2
y=(p+1)//f; d=(f+1)//4; M0=(p+1)//2
e2=[F(2,M0),F(1,p*d*y),F(1,2*p*M0*d)]; e3=[F(1,p*d*y),F(1,d*y),F(1,p*d)]
assert sum(e2)==sum(e3)==F(4,p) and lev(p,e2[0])==2 and e2[0].numerator==2
print('escape path costs', j, 2, 1, ' 2E-4=',2*E-4, ' H=floor(a^0.1)=',int(a**0.1))
```
