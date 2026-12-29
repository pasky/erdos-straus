# REVIEW_CHARGE_OPUSB — independent hostile cross-lab review of z129 CHARGE

Reviewer: Claude Opus (side agent z129-rchargeb), reviewing the Astra-authored `notes/z129/CHARGE.md` at `8c30c331b`
(diff `99168bf2a..8c30c331b`: only the note, 108 lines; **no scripts or data** in the lane).
Context read: `notes/z128/SWAP.md` §§1–4, `notes/z128/DEFECT.md` §§1–4, `notes/z128/SCARCITY.md` §1, REMDESC §1 (compact-state definition via SWAP §1).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every deduction in §§1, 3 and the arithmetic of §§2, 4 checks
line by line; the §4 sampling checks at exponent level relative to GRH. The fixes are about framing and scope: the size of
a "locked minimum" carries no information by itself (see F1 below), and the statement needs wording fixes. **Triage: NULL
(agree). STATUS delta: none (agree).**

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §1 ceiling lock | by hand; replay `ceil1` (1,862 levels `(p+4U²)/t`, p≈10⁹ Mordell classes, t≤29, U<300, largest admissible C) | correct, 0 violations |
| §3 unrestricted lock incl. (3), both cases, minimizer structure | by hand line by line; replay `lock3` (210 levels, p≈10¹², t<200, U<40, g∈{1,2,3,5,6,7}, (2) holding) | correct; 0 violations; every minimizer Type II with `Gu²=R` |
| §3 "x has no ES completion" | brute two-divisor test (coprime a,b, ab | px, k | a+b) on `lock3comp` (6 levels); and sanity that brute min-debt=1 ⇔ completion on 3,100 random direct levels | 6/6 none; 3,100/3,100 agree |
| (2) is not vacuous | `outside`: 442 levels violating (2), p≈10⁵ | lock fails at 43 of them, so the hypothesis matters |
| §2 old level: k₀≡3 (4), `t x₀=p(t+1)/4+W²`, D=1, (1), noncompactness | by hand | correct |
| §2 recipient (adaptation of SWAP §§3–4, (r,V)=1 inclusion–exclusion, exact credit PW, debt bound) | by hand against SWAP; exponents re-derived | correct relative to SWAP (inherits SWAP's review status) |
| §4 transfer identities (4): k₁≡3 (4), m | p+4H²b², `x₁=HI`, `mI=p+Hb²`, (b,I)=1, D at both ends, (2) at both ends | by hand; replay `sec4`+`sec4b` (39 toy instances; 16 with (2) at both ends, brute min debts) | correct; 0 violations; at k₀ unique minimizer `(II,G=1,u=H)`; at k₁ every minimizer credit divisible by H |
| §4 sampling (atom mass, L^−9 means, class probability, repeats, CRT cosines, n=J/8, PM bound, Markov/union/Erdős–Turán) | by hand at exponent level; compared with DEFECT §3 | correct; numbers .0225, .00625, .0196875, `(log 2)/16=.0433>.04` confirmed |

**Not checked:** SWAP §§3–4 internals (van der Corput, fundamental lemma, sign rank) beyond the adaptation points — taken
as reviewed in SWAP's three Opus reviews; the GRH explicit-formula estimate itself; numerical onset of any asymptotic
range; priority. Toy replays test algebra and the elementary lock only, never the asymptotic §2/§4 sizes or the sampling.

## 2. Line-by-line notes

**§1.** For credit ≤C, debt ≤W: `4Gu²=4Gd²h²≤4(Gd)²h²≤4C²W²<k−1` kills I. In II, `p+4Gu²≡0≡p+4U²` and both `4Gu²,4U²<k`
(the latter by D≤C) force `Gu²=U²`, so `G=b²`, `bu=U`; `bd | U` and `bd | x/b | x`, so `bd | D`, `h=U/(bd)≥W`. ✓

**§3.** `x≡−R mod k` from `4x=p+k`, k odd; `(Gd,k)=1` since `(x,k) | p`, k<p. (3) ✓ in both types (I: multiply
`1+4Gd²h²` by v and substitute `Gdv≡−R`). The I-dividend `v−4Rdh²≠0` since equality gives `x=4GRd²h²`, so `gU² | x`,
`U | x/g`, contradicting W>1 ✓. Case split: II gives `v≥k/2` or `d≥k/(2W²)`; I gives `v≥k` or `d≥k/(4RW²)`; the stated
`d≥k/(8RW²)` is a valid weakening ✓. Case 1: `d≤x/v≤2x/k` gives `4Gu²=4xdh²/v≤16x²W²/k²` ✓; then as in §1 with squarefree
g, `G=gb²`, `bd | D` ✓. Case 2: `Gv²=xv/d≤x²/d²≤64x²R²W⁴/k²` ✓; multiplying (3) by Gv gives the displayed congruences ✓;
II equality `Gv²=Rh²` gives `G=gb²`, `bv=Uh`, `x/g=b²dv=bdUh` ✓ contradiction. ∎ correct.
*Sharpening the note could state:* `h=W` forces `bd=D`, so every minimizer has credit `Gd=g·b·D`, a multiple of gD. Hence
at k₀ of §4 (D=1, g=1) the minimizer is unique, and at k₁ **every** minimizer's credit is a multiple of H (both
confirmed in `sec4`). This strengthens "the new minimum itself has paid the entire old price" from the exhibited
minimizer to all minimizers.
The closing compactness remark is consistent with SWAP §1's II state (`x/G=uv₀+ek`, `u<v₀`, `v₀≡−u mod k`), giving
`Gu≤2x/k₀`, so a compact state would have debt <W.

**§2.** t=3 is impossible anyway ((p/3)=1 in the Mordell classes), so "take t>3" is redundant; what is used is
`(W,(t+1)/4)=1`. k₀<p needs only t≥3. (1) holds with D=1 ✓. Recipient: since `(x,k)=1`, *no* prime of V divides k, so
"each prime of V not dividing k" is all primes of V (harmless). `2·4^s=p^{o(1)}` since `s≤(1+o(1))L/log L` ✓. Debt
`r≤2K p^{o(1)}<W p^{−ρ+o(1)}` ✓. Credit `Gd=G·(P/G)W(r,V)=PW≤p^{.07+o(1)}≤C` ✓. The SWAP adaptation (extra prime t in
J, out of B, no Z-sieve at t, t∤k by inclusion–exclusion, moduli ≤p^{2ρ}) is sound. "Distinct W give distinct recipient
levels" states the wrong direction: what SWAP supplies is that each k has O_c(1) W, so one thins by O_c(1).

**§4.** Verified: `4(p+4H²b²)≡4p+b²` mod m (using `16H²≡1`); `4mx₁=4H(p+Hb²)`; D(k₁)=H·(b,I)=H; D(k₀)=1 from
`tx₀=p(t+1)/4+H²` and the prescription mod rad((t+1)/4); the orientation `t∤4H−1` is exactly what makes the m-class a
unit mod t, and one of ±H works ✓; at 2 (if `2 | (t+1)/4`) the prescription H odd is m≡3 mod 8, which `M=4t·rad` covers ✓.
(2) at k₁: `x₁/k₁≈H`, `R=H²b²`, `W=b`, larger side `≈H⁶b⁸=p^{.7+o(1)}<k₁=p^{.95+o(1)}` ✓.
Sampling: `χ·χ_{−p}` is nonprincipal for p∤A, smooth weights give relative error `L^{10}·L/L^{20}=L^{−9}` ✓;
`(L^{−9})^{J}=p^{−9/400}=p^{−.0225}` ✓; class probability `(1+o(1))/φ(M)` and the repeat cost ✓. CRT: `b/m≡Σ b_i(m/ℓ_i)^{−1}/ℓ_i`,
sign-averaging gives the cosine product ✓. With the first n draws fixed, summing over the φ(P) unit classes of m' mod
PM compatible with the M-class gives the uniform-unit mean times `(1+o(1))/φ(M)`, which cancels against P(M-class) ✓.
Mean |cos| over units: `E cos²=1/2−1/(2(ℓ−1))` ✓; `2^{−(n−o(J))/2}=e^{−.0433J(1−o(1))}` ✓. Markov at `e^{−.02J}`,
union over `e^{.005J}` frequencies, Erdős–Turán discrepancy `O(e^{−.005J})≪e^{−.001J}` ✓.
`b/H<2(4H−1)e^{−.001J}/H<8e^{−.001J}≤e^{−.0008J}` needs `J≥10,397`, i.e. `log p≳7.5·10⁷` — an astronomical onset that is
not stated (DEFECT states its own).

## 3. Substantive critique (debate)

**F1 — the size of a locked minimum means nothing by itself (framing, required).** §3 applies to *any* small t and U.
Take the least prime t≡3 (4) with (p/t)=−1 and U<t/2 a root of `4U²≡−p mod t`. Then `k=(p+4U²)/t` satisfies (2) easily,
and its **exact unrestricted** minimum debt is `U/(U,x)≤(t−1)/2`. That is polylogarithmic under GRH and tiny in practice.
Replay `small` (60 Mordell-class p≈10¹², brute force): exact minima 2,3,4,5,…,14 at t≤43, all equal to `U/D` (W=1 when
`p≡−4U²` gives a solution). So §0's "lock the exact unrestricted minimum at both ends with an `exp(c log p/log log p)`
drop" and §2's "debt ≤W p^{−ρ/2}" are not progress on the size scale: both endpoints of §4 (`p^{.05+o(1)}`) are far above
minima that §3 gives for free at unrelated levels. The *only* content is the exact credit link (new credit = old price H,
forced by `m=4H−1` as in DEFECT §2) together with exactness at both ends. The note half-says this ("the second level
does not need to be smaller than the old debt"; "small recipient debt comes from its much smaller level"). It should
say explicitly, in §0 and §4, that cross-level comparisons of minima are not a descent measure.

**F2 — why there is no iteration (recommended).** Chaining with cumulative credit needs `m₂=4·(credit·debt)−1=4Hb−1`.
The sampled root is then `b′≈m₂e^{−cJ}≈Hb e^{−cJ}≫b`, so the debt *rises*. Chaining with the credit released
(`m₂=4b−1`, credit b, as in DEFECT §4) needs the already-determined b to have `4b−1` a product of J split primes carrying
a short root. That is a tied divisor event which the independent-prime sampling does not control. A single sentence
under "No iteration" would show the reader exactly where the next step fails.

**F3 — what is new relative to DEFECT §4/SWAP (assessment).** The real gain is that the old endpoint is read at the
complementary level `q=(p+4H²)/t` (DEFECT's q with t in the role of DEFECT's k), where §3 makes H the exact minimum,
whereas DEFECT says "neither decrease beats a minimum". That is a genuine but small and elementary reframing. It does not
change the FRONTIER picture, so NULL is right. FRONTIER §6 could get at most a merged clause under the existing
DEFECT/SWAP partial-transfer line ("exact at both ends via the complementary-quotient lock; locked minima are trivially
small elsewhere"). It should not become a new line.

**Falsifier screens.** F1–F4 are fine as written: no ES claim, and the §4 t requires (p/t)=−1, which fails at odd
squares. The primality uses in §3 (`(x,k) | p`, `(b,I)=1`) are correctly flagged under F3.

## 4. Required fixes (by location)

1. **§0 Result / §4 heading paragraph:** add F1. Locked levels with exact minimum ≤(t−1)/2 exist by §3 itself, so the
   drop H→b (`b=H^{1−o(1)}`, factor `exp(−2·10⁻⁶ log p/log log p)`) is a statement about the credit link and exactness,
   not about small minima. Same caveat for §2's comparison.
2. **§0 Result, first sentence:** "exact minimum debt W over … all credits" is §3, not §1, so cite §3. "has debt
   ≤W p^{−ρ/2}" should read "has an exhibited lift with credit exactly PW and debt ≤W p^{−ρ/2}; its minimum is not locked."
3. **§4 / §0 Label:** state the onset (`J≥≈1.04·10⁴`, `log p≳7.5·10⁷` for the displayed `b/H≤e^{−.0008J}`). Say
   "adapting DEFECT §3, re-derived here for M=4t·rad((t+1)/4) and halved J" rather than "rel. DEFECT §3", since the
   modulus and the J differ from what was reviewed there.
4. **§2:** "distinct W give distinct recipient levels" should become "after thinning by SWAP's O_c(1) multiplicity,
   distinct k with distinct W". Drop "take t>3" (automatic) and say `(W,(t+1)/4)=1`. "prime of V not dividing k" should
   become "prime of V (none divides k since (x,k)=1)".
5. **Review line:** cite this review and its replay coverage; the note has no toy checks of its own.

Recommended, not required: F2 sentence under "No iteration"; the all-minimizer strengthening in §3/§4 (credit `gbD`).

## 5. Replay

Scratch `mktemp -d`; `ulimit -v 2000000`, `timeout ≤600`, one process, each mode well under 90 s except `small`/`sec4b`
(a few minutes total). Pure Python (Miller–Rabin and Pollard rho). The min-debt search is exhaustive over `G | x`,
`d | x/G` and `h≤W` with `(h,x/(Gd))=1`, `k | T+4Gd²h²`, T∈{1,p}. Results: sanity 3100/3100; lock3 210/0 violations;
lock3comp 6/0 completions; outside-(2) 442 with 43 failures; ceil1 1862/0; sec4 14 (5 with (2)) /0; sec4b 25 (11)/0;
small 60 levels with min debt = U/D in all. Script:

```python
import math, random, sys
random.seed(129)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n);f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n);d=1
        while d==1:
            x=f(x);y=f(f(y));d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out=None):
    if out is None: out={}
    if n==1: return out
    for q in range(2,2000):
        while n%q==0: out[q]=out.get(q,0)+1; n//=q
        if n==1: return out
    def rec(n):
        if n==1: return
        if isprime(n): out[n]=out.get(n,0)+1; return
        d=rho(n); rec(d); rec(n//d)
    rec(n); return out
def divisors(f):
    ds=[1]
    for q,e in f.items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
def mindebt(p,k,hmax):
    """min debt h<=hmax over all G|x, d|x/G, (h,x/(Gd))=1, k|T+4Gd^2h^2, T in{1,p}. returns (h, list of minimizers)"""
    x=(p+k)//4; fx=factor(x); best=None; mins=[]
    for G in divisors(fx):
        for d in divisors(factor(x//G)):
            c=x//(G*d)
            for h in range(1,hmax+1):
                if best is not None and h>best: break
                if math.gcd(h,c)!=1: continue
                for T,ty in ((1,'I'),(p,'II')):
                    if (T+4*G*d*d*h*h)%k==0:
                        if best is None or h<best: best=h; mins=[]
                        mins.append((ty,G,d*h,G*d))
    return best,mins
def completion(p,k):
    x=(p+k)//4; N=p*x; ds=divisors(factor(N))
    for a in ds:
        for b in ds:
            if b<a: continue
            if (N//a)%b==0 and math.gcd(a,b)==1 and (a+b)%k==0: return (a,b)
    return None
def cond2(p,k,R,W):
    x=(p+k)//4
    return 1+16*x*x*W*W/k/k+4*R<k and 64*x*x*R*R*W**4/k/k+4*R*R*W*W<k
MOD=[1,121,169,289,361,529]
def mordell_primes(lo,cnt):
    out=[];n=lo-lo%840
    while len(out)<cnt:
        n+=840
        for r in MOD:
            if isprime(n+r): out.append(n+r)
    return out
mode=sys.argv[1]
if mode=='sanity':
    # min debt 1 <=> completion, on random direct levels
    agree=tot=0
    for p in mordell_primes(10**6,30):
        for k in range(3,400,4):
            if k>=p: break
            md,_=mindebt(p,k,1); c=completion(p,k)
            tot+=1; agree+= ((md==1)==(c is not None))
    print('sanity',agree,tot)
if mode=='lock3':
    # sec 3 lock with g=1 and also g>1; small t,U
    n=viol=nolockcases=0; ex=[]
    for p in mordell_primes(10**12,40):
        for t in [q for q in range(3,200) if isprime(q) and q%4==3]:
            for U in range(2,40):
                for g in (1,2,3,5,6,7):
                    R=g*U*U
                    if (p+4*R)%t: continue
                    k=(p+4*R)//t
                    if k%4!=3 or k>=p: continue
                    x=(p+k)//4
                    if x%g: continue
                    D=math.gcd(U,x//g); W=U//D
                    if W<2 or not cond2(p,k,R,W): continue
                    md,mins=mindebt(p,k,W)
                    n+=1
                    ok = md==W and all(m[0]=='II' and m[1]*m[2]**2==R for m in mins)
                    if not ok: viol+=1; print('VIOL',p,t,U,g,W,md,mins)
                    if len(ex)<3: ex.append((p,t,U,g,k,W,mins))
    print('lock3 instances',n,'violations',viol); print(ex)
if mode=='lock3comp':
    n=bad=0
    for p in mordell_primes(10**8,25):
        for t in [q for q in range(3,60) if isprime(q) and q%4==3]:
            for U in range(2,12):
                R=U*U
                if (p+4*R)%t: continue
                k=(p+4*R)//t
                if k%4!=3 or k>=p: continue
                x=(p+k)//4; D=math.gcd(U,x); W=U//D
                if W<2 or not cond2(p,k,R,W): continue
                n+=1
                if completion(p,k): bad+=1; print('COMPLETION',p,k)
    print('lock3comp',n,bad)
if mode=='sec4':
    # toy (4): t|p+4H^2 (t∤4H-1), m=4H-1, b root of b^2=-4p mod m, b<H; check identities, D's, min debts
    n=n2=viol=0; samp=[]
    for p in mordell_primes(10**15,15):
        for t in [q for q in range(3,60) if isprime(q) and q%4==3]:
            for H in range(2,40):
                if (p+4*H*H)%t or (4*H-1)%t==0: continue
                if math.gcd(H,(t+1)//4)!=1: continue
                m=4*H-1
                for b in range(2,H):
                    if (4*p+b*b)%m: continue
                    k0=(p+4*H*H)//t; k1=(p+4*H*H*b*b)//m
                    assert (p+4*H*H*b*b)%m==0 and k0%4==3 and k1%4==3 and 0<k1<p and 0<k0<p
                    x0=(p+k0)//4; x1=(p+k1)//4
                    I=(p+H*b*b)//m; assert (p+H*b*b)%m==0 and x1==H*I
                    assert math.gcd(H,x0)==1 and math.gcd(H*b,x1)==H
                    n+=1
                    c0=cond2(p,k0,H*H,H); c1=cond2(p,k1,H*H*b*b,b)
                    if not(c0 and c1): continue
                    n2+=1
                    md0,m0=mindebt(p,k0,H); md1,m1=mindebt(p,k1,b)
                    ok= md0==H and md1==b and m0==[('II',1,H,1)] and all(mm[3]%H==0 for mm in m1)
                    if not ok: viol+=1; print('VIOL',p,t,H,b,md0,m0,md1,m1)
                    if len(samp)<3: samp.append((p,t,H,b,k0,k1,m0,m1))
    print('sec4 identities',n,'with (2) both ends',n2,'violations',viol); print(samp)
if mode=='small':
    # critique: least t=3 mod4 prime with (p/t)=-1 and root U< t/2 gives level with exact min debt <= t/2
    import collections; st=collections.Counter(); n=0
    for p in mordell_primes(10**12,60):
        for t in [q for q in range(3,400) if isprime(q) and q%4==3]:
            if pow(p,(t-1)//2,t)!=t-1: continue
            # roots of 4U^2=-p mod t
            Us=[U for U in range(1,(t+1)//2) if (4*U*U+p)%t==0]
            U=Us[0]; k=(p+4*U*U)//t; x=(p+k)//4; D=math.gcd(U,x); W=U//D
            md,_=mindebt(p,k,max(W,1))
            st[(t,W,md)]+=1; n+=1
            break
    print('small', n, sorted(st.items())[:20])
if mode=='sec4b':
    n=n2=viol=0
    for p in mordell_primes(10**16,60):
        for t in [q for q in range(3,40) if isprime(q) and q%4==3]:
            for H in range(2,30):
                if (p+4*H*H)%t or (4*H-1)%t==0 or math.gcd(H,(t+1)//4)!=1: continue
                m=4*H-1
                for b in range(2,H):
                    if (4*p+b*b)%m: continue
                    k0=(p+4*H*H)//t; k1=(p+4*H*H*b*b)//m
                    n+=1
                    if not(cond2(p,k0,H*H,H) and cond2(p,k1,H*H*b*b,b)): continue
                    n2+=1
                    md0,m0=mindebt(p,k0,H); md1,m1=mindebt(p,k1,b)
                    if not(md0==H and md1==b and m0==[('II',1,H,1)] and all(mm[3]%H==0 for mm in m1)): viol+=1; print('VIOL',p,t,H,b,md0,m0,md1,m1)
    print('sec4b',n,n2,viol)
if mode=='outside':
    # levels k=(p+4U^2)/t violating (2): does lock survive? small p
    n=fail=0
    for p in mordell_primes(10**5,40):
        for t in [q for q in range(3,30) if isprime(q) and q%4==3]:
            for U in range(2,60):
                if (p+4*U*U)%t: continue
                k=(p+4*U*U)//t
                if k%4!=3 or k>=p or k<=0: continue
                x=(p+k)//4; D=math.gcd(U,x); W=U//D
                if W<2 or cond2(p,k,U*U,W): continue
                md,_=mindebt(p,k,W); n+=1
                if md!=W: fail+=1
    print('outside (2): instances',n,'lock fails',fail)
if mode=='ceil1':
    # sec 1: ceiling lock, credit<=C, with 1+4C^2W^2<k, D<=C, (2) not required
    n=viol=0
    for p in mordell_primes(10**9,30):
        for t in [q for q in range(3,30) if isprime(q) and q%4==3]:
            for U in range(2,300):
                if (p+4*U*U)%t: continue
                k=(p+4*U*U)//t
                if k%4!=3 or k>=p: continue
                x=(p+k)//4; D=math.gcd(U,x); W=U//D
                if W<2: continue
                C=int(math.isqrt((k-2)//(4*W*W)))
                while 1+4*C*C*W*W>=k: C-=1
                if C<D: continue
                fx=factor(x); best=None
                for G in divisors(fx):
                    for d in divisors(factor(x//G)):
                        if G*d>C: continue
                        c=x//(G*d)
                        for h in range(1,W+1):
                            if best is not None and h>=best: break
                            if math.gcd(h,c)!=1: continue
                            if (1+4*G*d*d*h*h)%k==0 or (p+4*G*d*d*h*h)%k==0: best=h
                n+=1
                if best!=W: viol+=1; print('VIOL',p,t,U,W,best)
    print('ceil1',n,viol)
```
