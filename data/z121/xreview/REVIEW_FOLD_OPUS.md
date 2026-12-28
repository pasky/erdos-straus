# Cross-lab hostile review: `notes/z121/FOLD.md` (Astra) — Opus 5.5

Reviewed: `git diff 11bdbc0f9..2c39ed526 -- notes/z121/FOLD.md` (author pin `2c39ed526adfc53645a429f4e8b869d74f22ae75`,
committed 2026-12-28 02:34 +0100). Review written 2026-12-28. The commit touches only the note: there are **no lane
scripts or data** to audit. Inputs read: `SPLICE` §§1–2, `UNWIND` §§12–13, `MINWIND` §§6–7, `EISEN` (5)–(7).

## Verdict: **ACCEPT-WITH-FIXES** (the fixes are about form and scope; I found no mathematical error)

Every algebraic identity, sign and Jacobi-symbol evaluation, and exponent bookkeeping step I could reach checks out, by hand
and by exact replay (below). The strongest claims are the §3 "at every large p" count and the §5 "no payment by either type
at the slot". Both hold relative to the cited inputs. I could not break them. The triage (BARRIER-SCOPED, STATUS delta
none) is right. This is a scoped no-go that closes, within the stated transports, the descent lead in `UNWIND` §13. It is
**not** an ES result, and the note does not claim one.

**Exact scope I endorse.** For prime `p≡1 (4)`, in the `UNWIND` §12.1 first-excess regime:
* (§2) A one-turn circuit through an overlapping chart `[[2e,r],[F,2C]]` (with `0<2e<r` and `F>2|C|+2r`) is equivalent
  to (2). It pays Type II whenever `b|α`.
* (§3) At every large p, a set of signed minimum cells of size `≫p^.4899` (with fixed `v,t≤p^.00001` and
  `a=⌊p^.00003⌋`) contains at most `O(p^.474)` cells carrying *any* local one-turn.
* (§4) On a sparse prime family where ★ holds, one specific positive descent reaches H with winding `1+2L`, and the first
  `⌊√r⌋` cells carry no local one-turn for all but a vanishing proportion of the primes in the family.
* (§5) On another such family, every one-turn through the cell shares `b=B` and the slot m, and none pays, based at its
  trace or by any ES triple containing m, again off a vanishing proportion.

All of this is PROVED relative to `EISEN`, `MINWIND`, `UNWIND` §12 and `SPLICE` §1 (the geometric realisation) and to
Siegel–Walfisz, which is ineffective. It makes no claim about other markers, slits, traces or denominators, or about
absence of ES solutions at p.

## What I checked independently

**Exact replays.** These used uv with sympy, 1 process, `ulimit -v 2000000`, total runtime under 20 s. The scripts are in
the appendix.
1. **§1 chart (1).** On 1171 random instances (s,t ≤30, v ≤6, prime `p≡1 (4)` with `200v²q²<p`) the following hold
   exactly: `(A^sB^t)⁻¹HA^uB^vA^a=±[[2e,r],[F,2C]]`, the preceding cut `−[[2w,q],[T,2s]]`, `rF−4eC=p`,
   `4tC=4vu+r−1`, `(q,w)=(r,e)=1`, `r≡1 (4)` and `F>2C+2r`. Primality matters: with composite p, `(q,w)=1` can fail.
2. **§2 local rule, exhaustively in a box.** The box: all primes `p≡1 (4)` below 700, odd `r≤11`, `0<2e<r` with
   `(e,r)=1`, `C∈[−3r,3r)` with `F>2|C|+2r`, and every fixed word with one run of each letter and exponents ≤14 for X and
   for Y (including the `B…A…B` shapes). This gives 2383 charts and 639 solutions. The solution set of `MX=±YM` equals the
   solution set of (2) exactly. No X ends in B, no Y has the shape `B…B`, and Y starts with B only when `C<0`.
3. **§4 descent.** Exact matrix replay with `(v,L)=(1,1),(1,1156),(1,2311)` and the algebra-only case `(1156,1156)`,
   two primes each in the stated progressions (`≡1 (840)`, `≡−1 (11)` and `≡−r (q)`).
   * `w` and `χ(q)=−1` hold, and v is minimal.
   * Every centred cell has `|2e|,|2C|<R` and the invariant `e=(R−1)/2`, with `n=I=1` and `R→R−2`.
   * The descent ends at ±H. The merged words satisfy `HP=±QH`; P has `3+8L` runs and Q has 3 runs, so the winding is
     `1+2L`.
4. **§5.**
   * **The note's illustration.** p=409992752401 is prime. The chart values q, u, r, e, C are as stated, and the `i=0`
     turn satisfies `MX=±YM` with the stated β, δ, j, λ. The factorisation of m is as stated. II and I resplits are both
     absent, tested as `u₁u₂|m` with `u₁+u₂≡0 (k)`, and as `u|m²` with `4u+1≡0 (k)`.
   * **A scaled-down copy of the actual construction.** All progressions imposed, with `v=t=1`, `ℓ=11`, `L=24255` and
     `B=509307`. For three primes p≈10²⁶ the following hold:
     * the chart, with `e=1`, `a=2`, `w=2r−1` and v minimal;
     * `p≡1 (8)`, `p≡1 (105)`, `χ(q)=−1`, and ★ with multiplier `(ℓ+1)/4`;
     * `y=D>C`, and the `i=0` turn with `b=B`, `β=LD`, `δ=L`, `γ=D`;
     * the switched-cut rows `(2,r−4β),(−B,2y)`;
     * no I or II resplit at `m=x₁D`.

     This is EVIDENCE only. The generic-D statements are asymptotic.

**By hand.**
* §1: the formulas for T, C and F, the overlap test (both directions), and the size chain giving `F>2C+2r`.
* §2: the ping-pong intervals and the shape proof, the rotated intertwiner `A^λMA^(−l)`, the full set of equations and
  the converse, (3) including `ar<3vq<T`, the "these suffice" congruences, `(gd,br)=1`, and the EISEN (7)-type payment
  identity `4/p=1/(gdX₀H₀)+1/(pk′gdX₀)+1/(pk′gdH₀)`.
* §3:
  * the supply interval `w/q=1/(4v−1/(a−θ))`, its length `≍1/(v²a²)`, and the count `p^.49/(tv³a²)`;
  * the ratio identity and the `5/8` bounds;
  * all the size exponents (.02008, .51004, .3365 and .472);
  * the factorisation `(KX₀−b)(KH₀−b)=4gdA₀²p+b²`, the form `X₀²−2nX₀H₀+H₀²=−pA₀B₀` (and why `n=1` is impossible),
    `4vu−1=Ur−4tdX₀`, and the divisibility of `(4vu−1)(Uq−1)` by the stated quantity.
* §4:
  * the centring and reduction matrices, and `0<R<r`;
  * the example's congruences: integrality of t, `q≡47 (1155)`, `pt≡−w (q)`, and `χ(q)=−1`, which uses `q≡3 (4)`,
    `r≡1 (8v)`;
  * the `β≥2` argument;
  * the divisor-sum bookkeeping, `(P/r²)(log P)⁴r^{o(1)}` per cell against a supply of `P/(vr log P)`, which leaves a
    margin `r^{−.35}`.
* §5:
  * compatibility of the progressions, including `(4vtB−1,q)=1` from `K|B`, and reducedness of the p progression;
  * the sign computation;
  * `b≠B ⇒ x₁|b−B` is impossible at `i=0`;
  * the `l≥2` and `l=1` counts, including `Ln≡j₀ (x₁) ⇒ n≫B`;
  * the I/II reduction via divisors of `(pm)²`, the `B^.2` size lemma (including the `c′` trick with `x₁²≡1 (B)`), and
    the CRT counts, whose worst margin is `B^{−.18}`;
  * the trace check against `MINWIND` (6), §7.1: packet `(C,D,g,r)=(gd,L,A₀,B)`, reducedness, and squarefree
    normalisation, which gives "pays ⇔ B|A₀" and hence a II resplit.

**Not independently checked** (accepted relative to the inputs):
* The geometric realisation steps: overlap ⇒ a generic geodesic realises the prescribed positive segments, and a cell
  equation ⇒ an actual circuit. These rest on `EISEN` §§8,10 and `MINWIND` §§5–6.
* The winding formula `EISEN` (6). I used the switch count/4.
* Reuse of the `UNWIND` §12.2 discrepancy bound on the new θ-interval. I accept it, since that bound is a uniform
  discrepancy, but did not re-derive it.
* The `O(log p)` generators-per-ideal step in §3, which I found plausible and standard.
* The applicability of Siegel–Walfisz: the moduli are `≍(log)^{O(1)}`, which looks fine.
* The tails-equation remark in §1 (`Fz+rZ−2CzZ=2e`). It is not used later.
* No large-scale brute force of the "every one-turn has `b=B`" claim was possible, because it is asymptotic in B.

## Attempts to break it, and the outcomes

* **Shape lemma, §2 (the base of everything).** If it missed a word shape, §§3–5 would undercount. The brute force with
  negative C and all `B…A…B` words found no counterexample.
* **Hidden coprimality in §3.** The `5/8` ratio bound is proved without coprimality, and `b<p` then gives `(gd,br)=1`.
  This is sound.
* **§5 "every one-turn shares b".** I looked for an escape through `i=0` with `l≥2`, but (3) forbids it. At `l=1` the
  constraint `b≡B (x₁)` together with `j₀|r` leaves only `b=B` or `n≫B`, and the second option is negligible.
* **§5 "either type at the slot".** The completion test covers every triple containing the denominator m: p-valuations 0,
  1 and 2 of the divisor of `(pm)²` map to I, II and I respectively, using `p≡4m (k)`. Both `p∤m` and `(m,k)=1` are
  justified.
* **Trace payment.** This is correctly reduced to "B|A₀", which is itself a II resplit. There is no circularity.
* **§4 being vacuous.** It is not vacuous, but it is *weaker than its headline sounds*. The note deliberately chooses
  primes where ★ holds, so winding-one based returns, and ES, exist at those p. What is shown is only that this
  particular descent, and local one-turns at its first `√r` cells, fail. The Scope line ("specified cusp transports")
  covers this. The §0 Result sentence should say so explicitly (fix 1).

## Required fixes

1. **§0 Result and the §4 Theorem.** State explicitly that at the §4 and §5 primes ★ holds, so ES and based winding-one
   returns exist at p. The obstruction concerns only the specified descent and cell, and the descent's winding `1+2L` is
   not a lower bound for based returns at p.
2. **§4 Theorem, second sentence.** Write "for all but a vanishing proportion of the primes in the progression, no
   unbased one-turn …". The proof is a union bound against the prime supply. The same applies to the first bullet of
   §5's "every one-turn" statement, which says "generic D" without that qualifier.
3. **§5 "Small slot check" (EVIDENCE).** Label it EVIDENCE in place and name its engine. Either commit a replay script
   (for instance under `scripts/` with output in `data/z121/`), or state that no lane script exists. At present the
   primality and exclusion claims ("trial division", "looping over z") have no replayable artefact. Both replayed
   correctly here.
4. **§0 Review line.** Update it to `cross-model (Opus 5.5, data/z121/xreview/REVIEW_FOLD_OPUS.md, pin 2c39ed526)`.
5. **Optional, for clarity.**
   * In the §2 "These suffice" sentence, add that `λ=(y−C)/r` and `j=(z+C)/r` are then non-negative integers and that
     `δ=lr/b` and `β=(y+z)/b`. It is complete but terse.
   * In §1, mark the tails equation as an unverified remark, or give its two-line derivation.

**Triage and export.** Keep BARRIER-SCOPED with STATUS delta none. At export, give FRONTIER §6 one line, merged into
the `UNWIND` §13 descent-lead entry if one exists. The line should read: "first-excess descent on `r=4vw−q`, within
transported cells: §3 local one-turns are rare at every large p; §4 an actual descent to H has winding `1+2L`; §5 a
unique translated one-turn pays at neither its trace nor its slot (FOLD)". It is not a TARGET and not for STATUS.

## Appendix: replay scripts (run with `uv run --offline --no-project --with sympy python …`)

`replay.py` covers §1 and §2. `replay2.py` covers §4. `replay3.py` covers §5. The latter two `exec` the helper header of
`replay.py`.

```python
# Independent replay of algebraic claims in notes/z121/FOLD.md @2c39ed526
import random, math, sys
from sympy import isprime, nextprime
def mul(X,Y):
    return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
            [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def Ap(n): return [[1,0],[2*n,1]]
def Bp(n): return [[1,-2*n],[0,1]]
def H(p): return [[0,1],[p,0]]
def inv(X):  # det +-1 or general adjugate (for det 1 words)
    return [[X[1][1],-X[0][1]],[-X[1][0],X[0][0]]]
def neg(X): return [[-a for a in r] for r in X]
def W(*ops):
    M=[[1,0],[0,1]]
    for o in ops: M=mul(M,o)
    return M
def eqpm(X,Y): return X==Y or X==neg(Y)
random.seed(1)
# --- §1 identity (1) and preceding cut, 4tC identity
cnt=0
for trial in range(3000):
    s=random.randint(1,30); t=random.randint(1,30); v=random.randint(1,6)
    q=4*s*t-1
    p=nextprime(random.randint(200*v*v*q*q+1, 400*v*v*q*q+10**6))
    while p%4!=1: p=nextprime(p)
    u=-(-p*t//q); w=q*u-p*t
    if not (0<2*w<q): continue
    r=4*v*w-q
    if r<=1: continue
    a=-(-w//r); e=a*r-w
    T=4*s*u-p; C=v*T-s; F=4*a*C-T
    assert q*T==p+4*s*w and q*C==v*p+s*r
    M=W(inv(W(Ap(s),Bp(t))),H(p),Ap(u),Bp(v),Ap(a))
    assert eqpm(M,[[2*e,r],[F,2*C]]), (M,e,r,F,C)
    assert r*F-4*e*C==p and 4*t*C==4*v*u+r-1
    M0=W(inv(W(Ap(s),Bp(t))),H(p),Ap(u))
    assert eqpm(M0,neg([[2*w,q],[T,2*s]]))
    assert math.gcd(q,w)==1 and math.gcd(r,e)==1 and r%4==1 and 0<e<r
    assert F>2*C+2*r
    cnt+=1
print("§1 identity checks passed:",cnt)
# --- §2 local rule: brute force over small charts
def local_brute(e,r,F,C,Emax):
    M=[[2*e,r],[F,2*C]]
    sols=set(); badshape=[]
    # all cyclic one-run-each words as fixed words: A^i B^b A^l (i+l>0), B^b1 A^a B^b2
    words=[]
    for i in range(0,Emax+1):
        for bb in range(1,Emax+1):
            for l in range(0,Emax+1-i):
                if i+l==0: continue
                words.append((('A',i),('B',bb),('A',l)))
    for b1 in range(1,Emax+1):
        for aa in range(1,Emax+1):
            for b2 in range(1,Emax+1-b1):
                words.append((('B',b1),('A',aa),('B',b2)))
    mats={}
    for wd in words:
        X=W(*[Ap(n) if c=='A' else Bp(n) for c,n in wd])
        mats.setdefault(2-(X[0][0]+X[1][1]),[]).append((wd,X))
    Minv_adj=inv(M)  # M^{-1} * det
    detM=M[0][0]*M[1][1]-M[0][1]*M[1][0]
    for tr,L in mats.items():
        for wx,X in L:
            MX=mul(M,X)
            # Y = M X M^{-1} = MX adj(M)/det
            Yn=mul(MX,Minv_adj)
            if any(c%detM for row in Yn for c in row): continue
            Y=[[c//detM for c in row] for row in Yn]
            for wy,Yc in L:
                if Yc==Y or Yc==neg(Y):
                    sols.add((wx,wy))
    return sols
def eq2_solutions(e,r,F,C,Emax,p):
    out=set()
    for i in range(0,Emax+1):
     for l in range(1,Emax+1-i):
      x=l*r-e; h=i*r+e; al=i+l
      for j in range(0,Emax+1):
       for lam in range(0,Emax+1-j):
        ga=j+lam
        if ga==0: continue
        y=C+lam*r; z=j*r-C
        if y<=0 or z<=0: continue
        if x*y!=h*z: continue
        m=x*y
        if (4*m-p)%r: continue
        b=(4*m-p)//r
        if b<=0: continue
        if (al*r)%b or (ga*r)%b: continue
        de=al*r//b; be=ga*r//b
        if de<1 or be<1 or de>Emax or be>Emax: continue
        out.add(((('A',i),('B',be),('A',l)),(('A',j),('B',de),('A',lam))))
    return out
nchart=0; nsol=0
ps=[p for p in range(5,700) if isprime(p) and p%4==1]
for p in ps:
    for r in range(3,12,2):
        for e in range(1,(r+1)//2):
            if 2*e>=r or math.gcd(e,r)>1: continue
            for C in range(-3*r,3*r):
                if (p+4*e*C)%r: continue
                F=(p+4*e*C)//r
                if not F>2*abs(C)+2*r: continue
                Emax=14
                S=local_brute(e,r,F,C,Emax)
                # shape check
                for wx,wy in S:
                    assert wx[0][0]=='A' and wx[2][1]>0, ("X shape",p,r,e,C,wx)
                    assert not (wy[0][0]=='B'), ("Y starts B (B..B)",p,r,e,C,wy)
                    if wy[0][1]==0 and wy[0][0]=='A': assert C<0
                E2=eq2_solutions(e,r,F,C,Emax,p)
                # normalize brute words with zero-length runs
                Sn=set()
                for wx,wy in S:
                    Sn.add((wx,wy))
                assert E2<=Sn, ("eq2 sol not matrix sol",p,r,e,C,E2-Sn)
                # brute sols with exponents in box must be eq2 sols
                assert Sn<=E2, ("matrix sol not in eq2",p,r,e,C,Sn-E2)
                nchart+=1; nsol+=len(S)
print("§2 local rule brute: charts",nchart,"solutions",nsol)
```

```python
import math
from sympy import isprime, factorint
exec(open('/tmp/foldrev/replay.py').read().split('# --- §1')[0])
def nearest(num,den):  # nearest integer to num/den, den>0, ties impossible for odd den
    return (2*num+den)//(2*den)
def descent(v,L,want_p_count=1,start_mult=1):
    r=8*L+1; e=4*L; w=12*L+2; a=2; q=(6*v-1)*r+2*v; s=v
    assert (q+1)%(4*v)==0; t=(q+1)//(4*v)
    assert q==4*s*t-1 and r==4*v*w-q and e==a*r-w and math.gcd(r,q)==1
    # find prime p ≡ -r mod q, 1 mod 840, -1 mod 11, p>200 v^2 q^2
    mod=q*840*11
    from sympy.ntheory.modular import crt
    c,_=crt([q,840,11],[(-r)%q,1,10])
    p=int(c)+mod*((200*v*v*q*q*start_mult)//mod+1)
    found=[]
    while len(found)<want_p_count:
        if isprime(p): found.append(p)
        p+=mod
    res=[]
    for p in found:
        u=-(-p*t//q); ww=q*u-p*t; assert ww==w, (ww,w)
        assert (pow(q,(p-1)//2,p)==p-1)  # chi(q)=-1
        assert -(-q//(4*w))==v  # v minimal
        T=4*s*u-p; C=v*T-s; F=4*a*C-T
        Pw=[('A',u),('B',v),('A',a)]; Qw=[('A',s),('B',t)]
        M=[[2*e,r],[F,2*C]]
        def word(ws): return W(*[Ap(n) if c=='A' else Bp(n) for c,n in ws])
        assert eqpm(W(inv(word(Qw)),H(p),word(Pw)),M)
        Qa=0; steps=0; cells=[]
        # center
        R=r; ee=e; CC=C
        j=nearest(CC,R); Qa+=j; M=mul(Ap(-j),M)
        while True:
            ee=M[0][0]//2; R=M[0][1]; CC=M[1][1]//2; FF=M[1][0]
            assert R>0 and abs(2*ee)<R and abs(2*CC)<R and FF>2*abs(CC)+2*R
            assert R*FF-4*ee*CC==p
            cells.append((R,ee,CC))
            if R==1: break
            assert ee==(R-1)//2 and 0<2*ee<R
            n=-(-R//(4*ee)); RR=4*n*ee-R
            I=nearest(ee,RR); J=nearest(n*FF-CC,RR)
            assert n==1 and I==1 and RR==R-2 and I>=0 and J>0
            M2=neg(mul(mul(Ap(-J),M),mul(Bp(n),Ap(I))))
            M=M2; Pw+= [('B',n),('A',I)]; Qa+=J; steps+=1
        assert M==H(p) or M==neg(H(p))
        Qw2=Qw+[('A',Qa)]
        # merge runs
        def merge(ws):
            o=[]
            for c,n in ws:
                if o and o[-1][0]==c: o[-1]=(c,o[-1][1]+n)
                else: o.append((c,n))
            return o
        P=merge(Pw); Q=merge(Qw2)
        HP=mul(H(p),word(P)); QH=mul(word(Q),H(p))
        assert HP==QH or HP==neg(QH)
        nu=((len(P)-1)+(len(Q)-1))//4
        assert ((len(P)-1)+(len(Q)-1))%4==0
        res.append((p,steps,len(P),len(Q),nu,1+2*L, P[0][0],P[-1][0],Q[0][0],Q[-1][0]))
    return res
for v,L in [(1,1),(1,1156),(1,2311),(1156,1156*1156*0+1156*1)]:
    try:
        print(v,L,descent(v,L,want_p_count=2))
    except AssertionError as ex:
        print("FAIL",v,L,ex)
```

```python
import math, itertools
from sympy import isprime, factorint
from sympy.ntheory.modular import crt
exec(open('/tmp/foldrev/replay.py').read().split('# --- §1')[0])
def word(ws): return W(*[Ap(n) if c=='A' else Bp(n) for c,n in ws])
def chart(p,s,t,v):
    q=4*s*t-1; u=-(-p*t//q); w=q*u-p*t; r=4*v*w-q; a=-(-w//r); e=a*r-w
    T=4*s*u-p; C=v*T-s; F=4*a*C-T
    M=word([('A',s),('B',t)]); M=W(inv(M),H(p),word([('A',u),('B',v),('A',a)]))
    assert eqpm(M,[[2*e,r],[F,2*C]])
    return dict(q=q,u=u,w=w,r=r,a=a,e=e,T=T,C=C,F=F,M=[[2*e,r],[F,2*C]])
def resplit(m,k,fac):
    # II: u1*u2 | m, coprime split, u1+u2 ≡ 0 mod k ; I: u | m^2, 4u+1 ≡ 0 mod k
    pr=list(fac.items())
    hitsII=0; hitsI=0
    def rec2(idx,u1,u2):
        nonlocal hitsII
        if idx==len(pr):
            if (u1+u2)%k==0: hitsII+=1
            return
        q_,a_=pr[idx]
        rec2(idx+1,u1,u2)
        for e_ in range(1,a_+1):
            rec2(idx+1,u1*q_**e_,u2); rec2(idx+1,u1,u2*q_**e_)
    rec2(0,1,1)
    divs=[1]
    for q_,a_ in pr:
        divs=[d*q_**e_ for d in divs for e_ in range(0,2*a_+1)]
    for u in divs:
        if (4*u+1)%k==0: hitsI+=1
    return hitsII,hitsI,len(divs)
# ---- note's small slot example
p=409992752401; assert isprime(p) and p%4==1
c=chart(p,8268,1,1); print({k:c[k] for k in 'q u r e C a'.split()})
assert c['q']==33071 and c['r']==4725 and c['e']==1 and c['C']==12398531 and c['u']==12397350
r=c['r']; e=1; C=c['C']; b=3; beta=34173296325; delta=1575; j=21695363; lam=1968
X=word([('B',beta),('A',1)]); Y=word([('A',j),('B',delta),('A',lam)])
assert eqpm(mul(c['M'],X),mul(Y,c['M'])); print("small-slot i=0 turn verified")
k=b*r; m=(p+b*r)//4; assert k==14175 and m==102498191644
fac=factorint(m); print("m=",fac)
print("resplit hits II,I,#div(m^2):",resplit(m,k,fac))
# ---- scaled-down §5 construction with all progressions (v=t=1, ell=11)
v=t=1; ell=11
L=3465*7; assert L%8==7 and L%(105*ell*3)==0
K=abs((8*v-1)*L-16*v*v*t)
B=K*3; assert B%4==3
r=L*B; q=(8*v-1)*r-4*v; assert (q+1)%(4*v*t)==0 and r%4==1
w=2*r-1; s=(q+1)//(4*t); x1=r-1; kk=B*r
assert math.gcd(q,105*ell*x1*kk)==1
# D progression: p=4 x1 D - kk; p ≡ -w/t (q), 1 (105), -1 (ell)
def Dclass(mod,target):
    # 4 x1 D ≡ target + kk (mod mod)
    return ((target+kk)*pow(4*x1,-1,mod))%mod
ts=[(q,(-w*pow(t,-1,q))%q),(105,1),(ell,ell-1)]
cl=[Dclass(mo,tg) for mo,tg in ts]
D0,Mod=crt([mo for mo,_ in ts],cl); D0=int(D0); Mod=int(Mod)
D=D0+Mod*((200*q*q)//(4*x1*Mod)+10)
cnt=0; out=[]
while cnt<3:
    p=4*x1*D-kk
    if isprime(p):
        cnt+=1
        assert p%8==1 and p%105==1 and p%ell==ell-1
        cc=chart(p,s,t,v)
        assert cc['q']==q and cc['r']==r and cc['e']==1 and cc['a']==2 and cc['w']==w
        assert -(-q//(4*w))==v and pow(q,(p-1)//2,p)==p-1
        C=cc['C']; assert D>C
        m=x1*D; assert (p+B*r)//4==m and (p+B*r)%4==0
        y=D; z=m; assert (y-C)%r==0 and (z+C)%r==0
        lam=(y-C)//r; jj=(z+C)//r; beta=L*D; delta=L
        X=word([('B',beta),('A',1)]); Y=word([('A',jj),('B',delta),('A',lam)])
        assert eqpm(mul(cc['M'],X),mul(Y,cc['M']))
        # switched cut rows
        Mj=mul(mul(Ap(-jj),cc['M']),Bp(beta))
        assert Mj==[[2,r-4*beta],[-B,2*y]] or Mj==neg([[2,r-4*beta],[-B,2*y]]), Mj
        # star: Type II with outer 1,(p+1)/ell, multiplier (ell+1)/4
        H0=(p+1)//ell; cm=(ell+1)//4; assert p==4*cm*H0-(1+H0)
        facD=factorint(D); facx=factorint(x1)
        fac={}
        for f_ in (facD,facx):
            for a_,b_ in f_.items(): fac[a_]=fac.get(a_,0)+b_
        out.append((p,resplit(m,kk,fac)))
    D+=Mod
print("§5 construction (v=t=1,ell=11,L=24255,B=%d): primes, (II hits, I hits, #div m^2)"%B)
for o in out: print(o)
```
