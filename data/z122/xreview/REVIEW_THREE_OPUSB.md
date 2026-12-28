# REVIEW — z122 THREE §§4–7 (turn isolation of a planted half pair), hostile cross-lab review

Reviewer: Claude Opus (side agent z122-rthreeb), independent of the Astra author.
Object: `git show 26b2ebbca:notes/z122/THREE.md`, §§4–7 only (§4 planting and theorem, §5 Type II at the labels, §6 private I, §7 unpaid half-pair competitors). `git diff b417d43b5..26b2ebbca` touches only the note: the lane added no scripts or data.
Inputs not re-audited (as instructed): §§1–3 of THREE (normal form (1)–(3), signs (5), switch (6), §3 rigidity), BRIDGE §§3–4 (incl. (7),(9)), SWITCH §§1–2,5–6, EISEN (7)/§6.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§4–7. Every main deduction I checked line by line holds, including the sharp spots: the §5 small-magnitude box count and its short-product exclusions, and the §7 large-shift (`Z*=x`) count with its extra exclusions. The fixes are about scope wording, presentation and two implicit trivial steps. None of them changes a claim. **Triage:** BARRIER-SCOPED / METHOD-CX, FRONTIER §6 one line, merged with SWITCH §6's line (same root cause: a planted progression in which large labels are rigid and small labels are killed by counting). STATUS delta none, which I agree with. No CLAIMED proof, no major flaw.

## 1. Replay (independent, exact; EVIDENCE for the identities only)

I wrote my own script (Appendix A, kept out of the repo per the brief). It finds primes W in the class mod 27720 forced by §4.1 (W=211, 111091, 277411). It then picks Z under the §4.1 coprimality, inverse-interval and `116Z≢1` conditions and an S-class mod E as required. Next it CRT-solves (11) plus the S-class, finds a prime p, and checks exactly, at 6 instances (p≈3.5·10¹⁸ … 1.1·10³¹):
* integrality of S,w,v,h; the parities S,w,h odd; (1) with n=1,d=2 including `S−Z>4v`; the candidate congruence; `t=5h+1`; `u,w≤(p−1)/2`, `v<p`;
* BRIDGE ceilings: `(S,E,J,c)=(S,E,3,W+4)`, `(Z,W,J′,c′)=(Z,W,2h,4)`; `Y_u,Y_w>v`; `Y_u<2v−1/(2w)` (exceptional); BRIDGE (9). `Y_u/v` = 1.1777 at W=211 and 1.19996 / 1.19998 at the larger W, matching →6/5;
* (2), (4), and the signs (5): `χ(q₀)=−1, χ(q₁)=+1, χ(Q)=−1`. (6) fails by exactly a factor two (`(d,h)=1`, hZ odd);
* (3) as a matrix identity, with `A=[[1,0],[2,1]]`, `B=[[1,−2],[0,1]]` (top row `(−Q,−2t)`, bottom right `−q`);
* the six turn labels (9), computed independently from the bottom rows `c/(2d)` of every prefix of both tapes and compared as classes up to sign and `x↦1/(4x)`: they agree with `u,w,S,Z,E/8,W/8`;
* the whole §5 table. Every entry is integral, lies in `(0,p/2)` and equals the claimed label class. The congruences `eE≡1 (4u)`, `Mp≡2 (E)`, `Lp≡−2 (W)` hold. Matching centered signs occur **exactly** in rows u and E/8, as §6 needs;
* §6: `F=e` on row u; `J₀` classes `1−116Z (W)`, `1−eW (Z)`; the closed form of F on row E/8. §5 classes of S mod WZ and w mod uW. `p=Eq₀+4dS`, `q₀E<p`.

Result: **no failures.** The script also tested lists 1–2 directly. At W=211, p=3549601172484771601, list 1 has a hit: `13·351640769045≡u (mod E)` divides uS. It reproduces every equality of (1) for a competitor with w retained (`n*=20873652957`, `S*=194123`) but fails `S*−Z*>4v*`, so it is not a half pair. So at small W the exclusions are not vacuous, and the asymptotic regime is really needed. That is no defect: the theorem is only asymptotic. Note also that this hit is harmless anyway because of the size inequality, so list 1's plus side is sufficient but probably not necessary.

**Not replayable:** the theorem itself (needs `X=exp(W^{1/100})`); any exhaustive Type II enumeration at the planted p (too large); the Weil–Estermann/Siegel–Walfisz counts.

## 2. Line-by-line findings

**§4 / §4.1 planting.** Checked by hand and by replay:
* The CRT compatibility of (11): mod 4 all three classes are ≡1; 3∥E (from W≡4 mod 9); E's only common prime with the combined modulus is 3, which forces S≡2 mod 3. Unit classes everywhere.
* S,w odd from p+E≡p+W≡4 (mod 8); h odd, so (6) fails by a factor of two; `hZ=S+2v`.
* The ceilings J=3, J′=2h and the signs.
* The Z-count: inclusion–exclusion over `W^{o(1)}` divisors; at most two excluded classes per prime, since 3∤u; `(Z−1,u)` and `(u−1,Z)` keep the `x−1` coprimality used in §7.
* (10)'s O(R²) cost.
* Siegel–Walfisz: modulus ≍W⁴=(log X)^{400}, ineffective, which is fine for existence.
* The ratio/approach consequence via BRIDGE (7).

**§5 large magnitudes.** The Δ argument is correct: Δ<0 is impossible; Δ=0 forces α=1, δ=+1, i.e. rows S, w only. Δ>0 gives `α=kDΔ`, `δA=kbΔ`, and Δ divides `(A,B)=1`. Only `(Lp+2)/W` has δ=+1 with B≡3 (4), and it dies since `Z≡(W+1)/(4L)≤(W+1)/4<W/2<Z`. I re-derived the identity `H(4Dmbk−1)=k(Dp+b)` from (12) and checked the polynomial bounds (`mb≪W`, then `kD≪W`) that justify the coefficient separation. The Δ=0 reductions to list 1 (divisor of uS ≡ −u mod E) and list 2 (divisor of Zw ≡ 2 mod W) are correct. For both lists the counts O(X/W⁴) and O(X/(W³R)) are correct: T≫W, R₁>R by (10) and oddness, and the class mod WZ resp. uW on the larger factor.

**§5 small magnitudes (sharp spot).** G=P+4xj is right, because 4Z>W makes W the least residue at x=Z. Also b≫DG, since u's least prime factor is ≥13. The congruence per largest variable is right in all three cases: m, j+1, and D (I checked the g₁g₂ split for D-largest: a common prime of m and G would divide p). So is the class-filter factor `min(1,W^.8/g)`, via `min(A,g)min(B,g)≥min(AB,g)`, and the total X·W^{−3.2+o(1)}log³X. I went through every short-product exclusion: case 1 (three sub-cases, incl. `10il≡1 mod u`); case 2 (x=u: `Z≡1+5j`, j≤W^.7 then D≪W^.5; x=Z: j≡2 mod W, j>2 and j=2 with `8D(Z/a)≡1`, the W^.85 count); case 3 (incl. the j=0 branch `ma≡2`, m odd from p≡1 mod 8, and `5ta≡u/g₁` with 5∤u). All of them are Z-conditions fixed before p, each costing ≤W^{.85+o(1)}. Correct.

**§6 private I.** The sign screen leaves rows u, E/8; replay confirms this. Row E/8: F, H/F→E/(4M) and J₀/F→2/3 are non-integral at distance ≫1/W, so b,c are polynomially bounded. The two coefficient identities are correct, and multiplying the first by `E/3+2/M` gives `0=8cME/3+6bE/M>0`. Row u: F=e, T≡−b₀ (e), `4b₀R₁≡−3 (e)` (it comes from `4uJ₀≡1 mod e`, not from `e|J₀+s`, which is automatic). The bounds T≫W, R₁≫√W hold and the count is X·W^{−3.5+o(1)}. Correct.

**§7 competitors (sharp spot).** Checked:
* `W*≤2q₀*`, `E*<1.4W*`, offsets O(√p). Size separation forces large H to be S or w, with partner u or Z.
* Three-run tape: `J_Z=2` is impossible; u gives J=3, hence n*=1, d*=2, W*=W, then list 2 gives Z*=Z. w gives h*=h, d*=2, then list 1 (plus side) gives u*=u. S is killed by S mod E∈(E/4,E/2): d*<E/14 for the odd side, and ⌈2S/E⌉ is odd for the even side.
* Five-run tape: n*≤R via BRIDGE (9) and `(log p)^{10}∼W^{.1}`. The case S*=x is polynomially many p.
* For Z*=x I re-derived (14) (`nB+VD=h*x` directly from (1); `p=(4nB−1)A+4D(VA−x)`), `(V,x)|n`, `(U,x)|n`, and the coprimality of g₁,g₂ (through `(x−1,N)=1`). The classes mod g₁,g₂ are right. In the regime A>W^{10} the D count is right *because* `D<A/(8n)` absorbs the factor (V,x)≤n; the note does not say this, but the bound stands. The bracket `[ng/H²+1/H+n/(Hx)+1/(xg)]≪W^{−.4}` is correct.
* Extra exclusions: W|g is forced; x=u gives one Z per (j,n). x=Z gives j∈{0,2L₀}. At j=0, D=2 and n≡1 mod g/W, which is exactly the planted pair. I checked that the planted pair has g=N>H²/W^.5, so it is *not* counted in the main regime. At j=2L₀, `A` or `A+2L₀` has a ≫W^.25 divisor of u.
* Inner turns: height lifting, reduced denominators divisible by 4 (needs `(E*,d*)=(W*,d*)=1`, from `(E,2u)=1`), so d*=2. The same-role and cross-role cases close by lists 1 and 2. Correct.

All exterior exponents of a winding-one pair are ≤(p+1)/3 and those of a half pair are <p/2. So "label magnitude = exponent" is legitimate, a point the note leaves implicit.

## 3. Required fixes (by location)

1. **§0 Result, sharpest sentence.** "isolated against **every change** keeping any one of its six turns" is broader than what is proved. Proved: no winding-one pair at p, no private I gap of SWITCH §2 (companion unbounded), and no other half pair with `min(Y_u,Y_w)/v>1+(log p)^{−10}` keeps one of the six labels. Not covered: non-half candidates, unpaid pairs below the threshold, higher-winding returns or loans keeping a turn, and non-private ways of paying I. Rewrite the clause with this list. §4's bullets already say it correctly.
2. **§4 theorem, last paragraph.** "cannot extend to d=2 by any sequence of label-sharing changes through half pairs above this weaker threshold": add "or winding-one pairs; the first move already fails". As written it could be read as also excluding detours through non-half candidates.
3. **§7, D count for A>W^{10}.** State that `D<A/(8n)` cancels the factor `(V,x)≤n` from the x-test. As written, `O(Hg/(Nx))` looks like it drops n.
4. **§5 small magnitudes.** Say explicitly that tuples are counted for each fixed g|N, with `W^{o(1)}` choices. Also say that boxes whose largest side is below N/g, or below N, contribute O(W^{O(1)}) in total. Both steps are trivial but missing.
5. **§5 case 2, x=Z, j=2.** The exclusion "l>W^.65 dividing 8(Z−1)" is vacuous, since `(Z−1,u)=1` was imposed in §4.1. So l=1 and g=W. Simplify, or note the redundancy.
6. **Notation collisions in §§5–7.** Each of these symbols has two meanings:
   * H: the table magnitude, and the dyadic scale of A in §7 (also the matrix in (3));
   * A, B, D: table numerator/denominator, (12)'s D, and §7's W*, S*, d*;
   * T: residue of p mod N, and a divisor in lists 1–2;
   * L: the inverse mod W, beside L₀;
   * M: the inverse mod E, and a box side;
   * R: W^{1/10}, beside R₁.

   §7's rebinding of A, B, D, H is the one most likely to mislead a reader. Rename it locally, or add a boxed "local notation" line.
7. **§5 table caption.** The sentence on "displayed subtraction signs" is hard to parse. Replace it with the explicit sign pattern: centered coordinate pairs (+,+) for u; (+,−) for w, S, Z; (−,−) for E/8; (−,+) for W/8. The replay confirms this pattern.
8. **§0 Review field.** Update with this review: Opus, §§4–7 line by line plus identity replay; §§1–3 not covered here.

## 4. Coverage pin

Checked by reading, line by line: §4 (theorem statement and scope), §4.1 (all conditions, compatibility and counting sketch), §5 (table, large and small magnitudes, all exclusion cases), §6, and §7 (all branches including the extra exclusions and the inner turns).

Independently replayed: every finite identity and congruence listed in §1 of this review, at 6 instances on 3 values of W.

Not checked:
* §§1–3, and the upstream BRIDGE, SWITCH, EISEN and SPLICE results. In particular, the claim that "turn label" and "keeping a turn" in SWITCH §5 correctly model the descent rule is taken as given.
* The ★ payment.
* The Weil–Estermann completion with progressions, which is standard but only sketched in the note.
* Siegel–Walfisz uniformity.
* Priority.
* Whether a *non-half* or sub-threshold move could leave the planted pair (outside the claim).

## Appendix A — replay script (run with `ulimit -v 1000000; timeout 900 uv run --offline --no-project python -B three_replay.py`; ≈1 min, <100 MB; output ends `FAILS: none`)

```python
# Independent replay of identities in THREE §§4-7 (z122) at explicit small planted instances.
# Not a test of the asymptotic exclusions (those need X=exp(W^(1/100))).
import random, math, sys
from fractions import Fraction as Fr
from math import gcd
random.seed(1)
def isprime(n):
    if n<2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%q==0: return n==q
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41]:
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def crt(rs):
    r,m=0,1
    for (a,n) in rs:
        g=gcd(m,n)
        assert (a-r)%g==0, (a,n,r,m)
        l=m//g*n
        t=((a-r)//g*pow(m//g,-1,n//g))%(n//g)
        r=(r+m*t)%l; m=l
    return r,m
def leg(a,p): 
    t=pow(a%p,(p-1)//2,p); return 1 if t==1 else -1
def mat(a,b): return [[a[0][0]*b[0][0]+a[0][1]*b[1][0],a[0][0]*b[0][1]+a[0][1]*b[1][1]],[a[1][0]*b[0][0]+a[1][1]*b[1][0],a[1][0]*b[0][1]+a[1][1]*b[1][1]]]
def pw(M,k):
    if M[0][1]==0 and M[0][0]==1 and M[1][1]==1: return [[1,0],[M[1][0]*k,1]]
    if M[1][0]==0 and M[0][0]==1 and M[1][1]==1: return [[1,M[0][1]*k],[0,1]]
    R=[[1,0],[0,1]]
    if k<0:
        a,b,c,d=M[0][0],M[0][1],M[1][0],M[1][1]; M=[[d,-b],[-c,a]]; k=-k
    for _ in range(k): R=mat(R,M)
    return R
def word(runs,A,B):
    R=[[1,0],[0,1]]; pref=[]
    for i,(L,e) in enumerate(runs):
        R=mat(R,pw(A if L=='A' else B,e)); pref.append(R)
    return R,pref
def centered(x,p):
    x%=p; return x if x<=p//2 else x-p
def labclass(x,p):  # label up to sign and x->1/(4x)
    x%=p; y=pow(4*x,-1,p)
    return frozenset({abs(centered(x,p)),abs(centered(y,p))})
fails=[]
def check(c,msg):
    if not c: fails.append(msg)
r,_=crt([(3,8),(4,9),(1,5),(1,7),(2,11)])
Ws=[]
W=r
while len(Ws)<3:
    if isprime(W) and W>200: Ws.append(W)
    W+=27720
out=[]
for W in Ws:
    u=W+10; E=W+8; e=(3*u-1)//2
    assert e%4==3 and u%8==5 and E%9 in (3,6) and E%3==0
    big=840*11*u*E*e*(e*W-1)*(u-1)
    Zs=[Z for Z in range(W//2+1,(3*W)//4) if gcd(Z,big)==1 and gcd(Z-1,u)==1 and 0<pow(4*Z,-1,W)<W/2 and (116*Z-1)%W]
    for trial in range(2):
        Z=random.choice(Zs); L=pow(4*Z,-1,W)
        s0s=[s for s in range(E//4+1,E//2+1) if gcd(s,E)==1 and s%3==2 and 0<pow(4*s,-1,E)<E/2]
        s0=random.choice(s0s)
        p0,Mod=crt([(1,840),(10,11),(-E%(4*u),4*u),(-W%(4*Z),4*Z),(-8*Z%W,W),(4*u*s0%E,E)])
        k=random.randrange(1,10**6); p=p0+k*Mod
        while not isprime(p): p+=Mod
        S=(p+E)//(4*u); w=(p+W)//(4*Z)
        assert (p+E)%(4*u)==0 and (p+W)%(4*Z)==0 and (5*S+Z-1)%W==0 and (w+2)%W==0
        v=(5*S+Z-1)//W; h=(w+2)//W; n=1; d=2
        M=pow(4*S,-1,E)
        check(S%E==s0 and 0<M<E/2,'S class')
        check(S%2==1 and w%2==1 and h%2==1,'parities')
        # (1)
        check(E==W+4*d and u==n*E+d and w==h*W-d and h*Z-n*S==v*d and v*W==(4*n+1)*S+Z-1 and S-Z>2*v*d,'(1)')
        check((4*u*v*w-u-w)%p==0,'candidate')
        t=(4*u*v*w-u-w)//p; check(t==4*n*h+n+h,'t')
        check(u<=(p-1)//2 and w<=(p-1)//2 and v<p,'ranges')
        # ceilings
        Sc=-(-p//(4*u)); Ec=4*u*Sc-p; J=-(-2*u//Ec); c=J*Ec-2*u
        Zc=-(-p//(4*w)); Wc=4*w*Zc-p; Jp=-(-2*w//Wc); cp=Jp*Wc-2*w
        check((Sc,Ec,J,c)==(S,E,3,W+2*d) and (Zc,Wc,Jp,cp)==(Z,W,2*h,2*d),'ceilings')
        Yu=Fr(2*S*J-1,c); Yw=Fr(2*Z*Jp-1,cp)
        check(Yu>v and Yw>v and Yu<2*v-Fr(1,2*w),'exceptional')
        check(Yu<Fr(2*J,2*J-1)*v,'BRIDGE(9)')
        q=4*v*w-1; Q=4*v*u-1
        check(q==4*S*t-(4*h+1) and Q==4*Z*t-(4*n+1),'(2)')
        q0=4*n*S-1; q1=4*h*Z-1
        check(q0*u==p*n-d and q1*w==p*h+d and q1-q0==4*v*d,'(4)')
        check(leg(q0,p)==-1 and leg(q1,p)==1 and leg(Q,p)==-1,'(5) signs')
        check(gcd(d,h)==1 and (h*Z)%2==1,'(6) fails by 2')
        # (3) with normalized letters A=[[1,0],[2,1]], B=[[1,-2],[0,1]] (top row (-Q,-2t))
        A=[[1,0],[2,1]]; B=[[1,-2],[0,1]]
        P,_=word([('A',u),('B',v),('A',w)],A,B)
        G5,_=word([('A',S),('B',n),('A',-1),('B',h),('A',Z)],A,B)
        Hc=[[P[1][1],Fr(P[1][0],p)],[p*P[0][1],P[0][0]]]
        ok3 = all(Hc[i][j]==G5[i][j] for i in range(2) for j in range(2)) or all(Hc[i][j]==-G5[i][j] for i in range(2) for j in range(2))
        check(ok3,'(3) conjugacy')
        # labels (9): c/(2d) of bottom rows at each turn (prefix through run i, i<last)
        _,prf=word([('A',u),('B',v),('A',w)],A,[[1,-2],[0,1]])
        _,prg=word([('A',S),('B',n),('A',-1),('B',h),('A',Z)],A,[[1,-2],[0,1]])
        labs=[]
        for X in prf[:-1]+prg[:-1]:
            cc,dd=X[1]; labs.append(labclass(cc*pow(2*dd,-1,p),p))
        inv8=pow(8,-1,p)
        claimed=[labclass(x,p) for x in [u,w,S,Z,E*inv8,W*inv8]]
        check(sorted(map(sorted,labs))==sorted(map(sorted,claimed)),'(9) labels')
        # table of §5
        tab={'u':(u,(e*p+1)//(4*u)),'w':((p+W)//(4*Z),((3*W-1)*p//8-Z)//W),'S':((p+E)//(4*u),(M*p-u)//E),
             'Z':(Z,((4*Z*L-1)*p//W-1)//(4*Z)),'E8':((3*p-E)//8,(M*p-2)//E),'W8':((3*p-W)//8,(L*p+2)//W)}
        xs={'u':u,'w':w,'S':S,'Z':Z,'E8':E*inv8,'W8':W*inv8}
        exact=[(e*p+1)%(4*u),((3*W-1)*p//8-Z)%W,(M*p-u)%E,((4*Z*L-1)*p//W-1)%(4*Z),(3*p-E)%8,(M*p-2)%E,(3*p-W)%8,(L*p+2)%W,((4*Z*L-1)*p)%W,(3*W-1)%8]
        check(all(x==0 for x in exact),'table integrality')
        signs={}
        for kk,(H1,H2) in tab.items():
            x=xs[kk]; y=pow(4*x,-1,p)
            check(0<H1<p/2 and 0<H2<p/2,'table range '+kk)
            check({H1,H2}==labclass(x,p),'table values '+kk)
            signs[kk]=(centered(x,p)>0)==(centered(y,p)>0)
        check([k for k in signs if signs[k]]==['u','E8'],'§6 matching signs')
        check((e*E)%(4*u)==1 and (M*p)%E==2 and (L*p)%W==W-2,'table congruences')
        # §6 row u data
        J0=(e*p+1)//(4*u); check((4*u*J0-1)//p==e and (4*u*J0-(1-116*Z))%W==0 and (4*u*J0-(1-e*W))%Z==0,'§6 J0 classes')
        # §6 E/8: F formula
        H1,H2=tab['E8']; check(Fr(4*H1*H2-1,p)==Fr(3*M*p-E*M-6,2*E),'§6 F')
        # §5 claimed classes: S mod W,Z ; w mod u,W
        check((5*S-(1-Z))%W==0 and (4*u*S-8)%Z==0 and (Z*w+2)%u==0 and (w+2)%W==0,'§5 classes')
        # §7 offsets bound and planted q0*E<p, p=E q0+4 d S
        check(p==E*q0+4*d*S and q0*E<p,'§3/§7 p=Ek+4dl')
        # list 1 / list 2 at this p (finite check of the needed exclusion at this instance)
        import itertools
        def divs(nn):
            fs=[];x=nn;f=2
            while f*f<=x:
                while x%f==0: fs.append(f); x//=f
                f+=1 if f==2 else 2
                if f>2*10**6: break
            if x>1: fs.append(x)
            ds={1}
            for f in fs: ds|={dd*f for dd in ds}
            return ds,(x>2*10**6 and not isprime(x))
        dS,badS=divs(S); dw,badw=divs(w); du,_=divs(u); dZ,_=divs(Z)
        l1=[(a,T) for a in du for T in dS if (a*T+u)%E==0 or ((a*T-u)%E==0 and a*T not in (u,2))]
        l2=[(a,T) for a in dZ for T in dw if (a*T-2)%W==0 or ((a*T-Z)%W==0 and a*T!=Z)]
        out.append(dict(W=W,Z=Z,p=p,S=S,w=w,v=v,h=h,Yu_over_v=float(Yu/v),list1=len(l1),list2=len(l2),factorization_incomplete=badS or badw))
for o in out: print(o)
print('FAILS:',fails if fails else 'none')
# detail of list-1 hits at the smallest instance, and whether they give an actual Type II keeping label S (Delta=0 route)
```
