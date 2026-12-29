# REVIEW_RANK_OPUSB — independent hostile cross-lab review of z131 RANK

Reviewer: Claude Opus (side agent z131-rrankb), reviewing Astra-authored `notes/z131/RANK.md` at `3545f7d20`
(the only file in `a0563abc2..3545f7d20`; no scripts or data in the diff).

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form or precision; I found no gap in the mathematics).
**Triage:** agree with NULL (partial descent only); STATUS delta none. No CLAIMED proof, nothing about ES itself.

## 1. Coverage
* Checked by hand, line by line: the §1 statement against §§2–3. All of §2: t₀ selection, the k₀ identity, (x₀,H)=1, the
  CHARGE §3 (2) exponents, the definition of λ,t, the Bourgain–Garaev exponent, Fourier completion, the sieve densities β,
  the large-prime and diagonal deletions, the rank reciprocity and deletion count. All of §3: the G choice, the f
  conditions and Type II exclusion, identities (2), the V sieve, the b/λ deletion, the credit/debt exactness, and the
  guard chain (3) through to uniqueness.
* Source check: BG Theorem 8, its statement and its proof skeleton (§10.2, Hölder plus Theorem 5), read in
  `sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf` (pdftotext).
* Toy replay (§4): the algebra of §§2(1)–3 only, with p planted last by CRT.
* **Not checked:** the proofs of BG Thm 8 or of the GRH/Ankeny/fundamental-lemma inputs. The analytic counts were checked
  only at the exponent level, and not numerically. That covers the BG equidistribution of λ, both sieves and the rank
  deletion. I also did not check onset or effectivity, priority, or the CHARGE §3 lock proof. That proof was reviewed
  earlier (CHARGE A–D) and I only checked its hypotheses here. I did not check other z131 notes.

## 2. Line-by-line findings (all verified unless flagged)
**§2 first level.**
* t₀ exists, because the conditions mod 8Q plus (t₀/p)=−1 give main weight ≍L¹²/(8Q) ≫ L¹⁰ against an error of O(L⁸)
  (modulus 8Qp). Note that (−p/t₀)=−(t₀/p) when t₀≡3 mod 4 and p≡1 mod 4.
* Q≥11, because the Mordell classes are squares mod 840. So 2, 3, 5 and 7 are residues.
* t₀x₀=p(t₀+1)/4+H² holds. A common prime of H and x₀ would divide (t₀+1)/4. Q∤t₀+1 since t₀≡1 (Q). The B primes are
  chosen to avoid t₀+1. The aᵢ are larger than t₀. So D=1.
* k₀≡3 mod 4.
* CHARGE §3 (2) with g=1, R=H², W=H: x₀/k₀≈(t₀+1)/4, so the left sides are ≤L²⁴p^{8α}=p^{16/19+o(1)}=o(k₀). Correct.
* A ≫ N²/L²⁶ holds (Siegel–Walfisz would already do, since t₀ is polylogarithmic).

**§2 (1) and BG.**
* 4Hλ=pt+1 gives t≡−p⁻¹ mod 4H, and t≡3 mod 4 because p≡1 mod 4.
* BG Thm 8 bound: (2k₁)^{45k₁²/k₂}(2k₂)^{45k₂²/k₁}(log p)^{2(k₁/k₂+k₂/k₁)} ∏ᵢ(Nᵢ^{kᵢ−1}/√p+√p/Nᵢ^{kᵢ})^{1/(2k₁k₂)}N₁N₂.
  It holds with arbitrary weights |αᵢ|≤1 on [1,Nᵢ], uniformly in kᵢ.
* With k₁=k₂=10 and N=p^{1/19}, each bracket is 2p^{−1/38}. The total saving is p^{−1/3800}=p^{−0.000263}, against a
  (log p)⁴ loss. So N²p^{−0.00025} is right.
* jλ=j(4P)⁻¹a₁*a₂*, which is a nonzero frequency.
* The restrictions mod t₀, mod a and to primes are product weights, which is legitimate.
* The completion of the AP {λ≡c (a)}∩(p^{1−δ},2p^{1−δ}] has L¹ Fourier mass O(L), since a is a unit mod p.
* Densities:
  * r∤2P: λ≡0 or λ≡(4H)⁻¹ (r), which are two distinct classes;
  * r|P: only λ≡0, since r∤t;
  * r=2: t is odd, so only λ even.

  So β is as stated, and r=t₀ is also fine.
* Error: a³·L·N²p^{−.00025} summed to p^{4η}. Then 4η+δ=0.00006<0.00025, a wide margin.
* a_i|λ forces pt≡−1 mod aᵢ². Since T₀=o(N²/4), this allows ≤1 t in range. ω_{>N/2}(pt+1)=O(1). So the loss is O(N).

**§2 rank.**
* (r/t)=(−t/r)=(p⁻¹/r)=χ(r), by Jacobi reciprocity with t≡3 mod 4. So (Q/t)=−1 and h≠t.
* The s=t/h branch uses Jacobi multiplicativity, which holds even for non-squarefree t.
* For fixed s mod 4, the profile per B prime is half the units. Two profiles give 2φ(B)/2^m.
* The loss is T₀L/(P2^m) against N²p^{−δ}/L²⁸, with 2^m=L^{69.3}. Fine.
* (Minor: the t-count per s is O(T₀/(sP)+1). The "+1" sums to O(√T₀), which is negligible but unstated.)

**§3.**
* G exists by full rank, and t-adic roots exist by Hensel (q odd, q∤GD).
* f:
  * f ranges over 2+ω(H)=m+5 projectors, all nonprincipal by independence mod squares;
  * main term L^{200}·2^{−m−5}≈L^{130} against the GRH error O(L^{102});
  * f lies in the dyad at L^{200}, so f∤H (H's primes are ≤2L⁴ or ≈p^{1/19}), and f∤λt since those are p^{2c}-rough;
  * (−G/f)=1, so f|k is available;
  * a Type II lift at k needs (−pG′/f)=+1, but it equals −1 for every G′ supported on H. Correct.
* Identities (2), checked:
  * 4H(λ+Db²)≡1+4GD²b²≡0 (t);
  * tx=H(λ+Db²);
  * k≡3 mod 4;
  * k≍H³/G=p^{6/19+o(1)}<p.
* V sieve:
  * ρ(r)≤2, ρ(2)=1 (λ and D odd), ρ(r)=0 for r|D;
  * the primes of M are automatic by the class hypothesis;
  * f is automatic because f|k, f∤x;
  * level p^η≪W=p^{4η−c}, so c<η is enough here. The first sieve needs η/(2c) large; see F2.
* (V,H)=1, because the primes of P are sifted and a₁a₂|D with λ a unit.
* q|b and q|V give q|tV=λ+Db², so q|λ. Each such q exceeds p^{2c} and is prime to tfM, with O_c(1) of them, and the
  cost is negligible. So d=D(b,V)=D, and credit=H, debt=b exactly.
* "M|b allowed", because (λ,M)=1 by roughness.
* **Guard chain:**
  * A credit coprime to V divides H, and H is squarefree.
  * Type II is excluded by f.
  * k≡−p (4C) gives t′≡−p⁻¹≡t (4C).
  * G′d′²≤C² and h≤b give 1+4C²b²≥t′k≥k>4H²b²/(Gt), so C²>H²/(Gt)−1/(4b²), that is C≳N√(P/G)p^{δ/2}≫PN.
  * Both aᵢ divide C, so C≥N²/4>Gt.
  * t′≤(1+4C²b²)/k ≤ tG(1+4H²b²)/(G+4H²b²) ≤ Gt <4C. So t′=t, and G′(d′h)²=G(Db)².
  * Squarefreeness then gives G′=G, d′h=Db, so the lift is identical.

  Unique, as claimed.
* The §3 closing limitations are honest. A single V prime in the credit breaks the "both aᵢ" step. That is real and
  essential (§3.F5).

## 3. Required fixes (by location)
* **F1 (§0 Result, last sentence).** "planting the next bank, not its sign" is undefined jargon. Replace it with, for
  example: "b may be prescribed in any admissible class mod M≤p^c (e.g. M|b); the quadratic data of b at p, such as
  χ(4bs−1), is not controlled."
* **F2 (§1 Theorem).** "absolute 0<c<η" should read "a sufficiently small absolute c>0". §2 needs η/(2c) large, not just
  c<η. Also define V (=x/H) at first use: it appears in "x=H V" before (2).
* **F3 (§1/§3 statement of guard class).** State the guard class as **credits coprime to V** (equivalently, dividing H).
  This is exactly what the proof uses. It subsumes both "supported on H" and "≤p^c", and makes plain that the clause about
  credits ≤p^c is the only use of the roughness of V. The proof is unchanged.
* **F4 (§0 Label).** Pin the CHARGE §3 commit, as SIGN does (`8c30c331b` or the reviewed later state).
* **F5 (§3 final paragraph).** Make the "square-root range" sentence precise. χ(4bs−1) over b in an AP of length
  ≍p^{δ/2} with modulus ≍t is a shifted short character sum of length p^{δ/2}, far below Burgess's p^{1/4+ε}. Dirichlet
  GRH gives no cancellation for such shifted short sums. State explicitly that the true (unrestricted) recipient minimum
  could be far below b via a credit containing one large prime of V. It is already implicit in Scope; the remark only
  makes the point visible.
* **F6 (minor, §2).**
  * Write O(T₀/(sP)+1) in the rank count.
  * t₀≡3 mod 8 is never used beyond t₀≡3 mod 4. Drop it or say why it is there.
  * "by the same GRH estimate" for A: Siegel–Walfisz suffices, so the label could note that this step is unconditional.
* **F7 (§0 Review).** "none". Update with this review and its sibling(s) when integrating.

No change is needed to the theorem's content, exponents, counts or triage.

## 4. Toy replay (algebra only)
Scratch was `mktemp -d` (`/tmp/tmp.EVdeeV7Iyk/toy2.py`, one process, `ulimit -v 2000000`, `timeout ≤88`, every run under
1 min). The full script is reproduced below.

**Design.** p is planted last, so it does **not** test BG equidistribution or either sieve.
* Choose letters 11·B₁·B₂, with B primes in [13,60).
* Choose t ≡3 mod 4, prime or a product of two primes, with (−t/11)=−1.
* Choose primes a₁,a₂ and set H.
* Then choose a prime p ≡ −t⁻¹ mod 4H in a Mordell class mod 840 (least nonresidue 11 checked). Check that λ=(4H)⁻¹ mod p
  gives back exactly t.
* Choose G by subset search and f by the §3 conditions, and pick b in the t, f and v-mod-M classes, with
  M∈{1,3,4,9,13}. Filter (V,H)=1 and (b,V)=1.
* Verify credit H and debt b, f|k, and identities (2).
* Then **exhaustively** enumerate all (T∈{1,p}, G′|C|H, d′=C/G′, 1≤h≤b) with k | T+4G′d′²h². This is done through the
  quotient t′ over its full possible range, using only the congruence t′k≡T mod 4G′d′² intrinsic to the equation, not
  the note's mod-4C argument.

**Results.** In total there were 2,200 recipient instances and 0 failures.

| run | instances | note's guard inequalities hold | unique minimizer = exhibited (G,Db) | competing lifts | Type II found |
|---|---|---|---|---|---|
| seed 2, a ≥3√(Pt) | 300 | 300 | 300 | 0 | 0 |
| seed 3, a ≥3√(Pt) | 1,500 | 1,500 | 1,500 | 0 | 0 |
| seed 4, small a | 400 | 117 | 400 | 0 | 0 |

The identity (r/t)=χ(r) was checked 7,059 times with no failures; this count includes pre-filter attempts. There were no
identity failures and no tt≠t. In the small-a run the guard hypotheses fail in 283 cases, yet no competitor appeared there
either. So the inequalities are sufficient and were not shown to be sharp. I did not plant a counterexample. No lock (k₀)
toy was run, since CHARGE §3's lock was replayed by its earlier reviewers and here I only checked its hypotheses' exponents.

```python
# Toy replay of RANK §§2-3 algebra with p chosen last (CRT), so that the small Type I primary t is planted.
# Checks: t=(4H lam-1)/p, t=3 mod 4, (r/t)=chi(r) for letters, G choice, f conditions, k,x,V identities,
# (V,H)=1,(b,V)=1, credit H / debt b, and EXHAUSTIVE search over all lifts (T in {1,p}, G'|C|H, d'=C/G',
# any h<=b) at k, by enumerating the quotient t'=(T+4G'd'^2h^2)/k (independent of the note's congruence trick).
import random, sys
from math import gcd, isqrt
from sympy import isprime, nextprime, jacobi_symbol as J, sqrt_mod, primerange, factorint
seed=int(sys.argv[1]); NI=int(sys.argv[2]); amode=sys.argv[3]   # amode: 'big' (guard hypotheses) or 'small'
random.seed(seed)
CL=[1,121,169,289,361,529]
st=dict(inst=0,jac=0,jacbad=0,idbad=0,Vh=0,bV=0,cond=0,uniq=0,fail=0,nocond=0,extra=0,II=0,tpbad=0,Q11bad=0,f_typeII_bad=0)
ex=[]
def crt(rs,ms):
    x,m=0,1
    for r,mm in zip(rs,ms):
        g=gcd(m,mm); assert g==1
        x=(x+m*((r-x)*pow(m,-1,mm)%mm))%(m*mm); m*=mm
    return x,m
while st['inst']<NI:
    B=random.sample(list(primerange(13,60)),2); P=11*B[0]*B[1]
    # t: prime or product of two primes, =3 mod 4, coprime to 2*3*5*7*11*B, with (-t/11)=-1
    while True:
        if random.random()<0.5: t=random.choice(list(primerange(200,3000)))
        else:
            q1,q2=random.sample(list(primerange(61,400)),2); t=q1*q2
        if t%4==3 and gcd(t,2*3*5*7*P)==1 and J((-t)%11,11)==-1: break
    if amode=='big': lo=3*isqrt(P*t)+10
    else: lo=max(61,isqrt(t)//4)
    pr=list(primerange(lo,3*lo+100)); pr=[a for a in pr if gcd(a,t*P)==1]
    a1,a2=random.sample(pr,2); H=P*a1*a2
    # p = -t^{-1} mod 4H, Mordell class mod 840 (residue at 2,3,5,7), p nonres mod 11 automatic from (-t/11)=-1
    r4H=(-pow(t,-1,4*H))%(4*H)
    c=random.choice(CL)
    if (r4H-c)%4: continue
    base,mod=crt([r4H, c%3, c%5, c%7, c%8],[H, 3,5,7,8]) if False else (None,None)
    # combine mod 4H and mod 840: they share 4 only
    base,mod=crt([r4H%(H), c%105],[H,105]); base,mod=crt([base, c%8],[mod,8])
    # consistent with r4H mod 4? r4H%4 == c%4 already checked
    assert (base-r4H)%4==0 or True
    X=10**(len(str(H))*3+8)
    p=base+mod*(X//mod+random.randrange(1,10**6))
    while not (isprime(p) and p%(4*H)==r4H): p+=mod
    if p%840 not in CL: continue
    # least nonresidue must be 11
    if not all(J(q,p)==1 for q in (2,3,5,7)) or J(11,p)!=-1: st['Q11bad']+=1; continue
    lam=pow(4*H,-1,p); tt=(4*H*lam-1)//p
    if tt!=t: st['tpbad']+=1; continue
    if gcd(lam,H)!=1 or gcd(lam,t)!=1: continue
    letters=[11]+B
    for r in letters:
        if J(r,t)==J(r,p): st['jac']+=1
        else: st['jacbad']+=1
    qs=list(factorint(t))
    G=None
    for mask in range(1,8):
        g=1
        for i,r in enumerate(letters):
            if mask>>i&1: g*=r
        if all(J((-g)%q,q)==1 for q in qs): G=g;break
    if G is None: continue
    D=H//G
    M=random.choice([1,3,9,4,13]) if True else 1
    f=5
    while not (f%4==1 and J(p%f,f)==-1 and all(J(r,f)==1 for r in letters+[a1,a2]) and t%f and lam%f and H%f and M%f): f=nextprime(f)
    # b classes
    rt=sqrt_mod((-pow(4*G*D*D,-1,t))%t,t,all_roots=True); rf=sqrt_mod((-pow(4*G*D*D,-1,f))%f,f,all_roots=True)
    if gcd(M,t*f)!=1: continue
    vs=[v for v in range(M) if gcd(lam+D*v*v,M)==1]
    v=random.choice(vs)
    b0,mod=crt([random.choice(rt),random.choice(rf),v],[t,f,M])
    b=b0 if b0>0 else mod
    found_ok=False
    for j in range(40):
        bb=b+j*mod
        num=1+4*G*D*D*bb*bb
        if num%t: st['idbad']+=1; break
        k=num//t
        if not (0<k<p and k%4==3): st['idbad']+=1; break
        x=(p+k)//4
        if t*x!=H*(lam+D*bb*bb): st['idbad']+=1; break
        V=x//H
        if gcd(V,H)!=1: st['Vh']+=1; continue
        if gcd(bb,V)!=1: st['bV']+=1; continue
        found_ok=True; b=bb; break
    if not found_ok: continue
    st['inst']+=1
    print(st['inst'],t,G,b,flush=True) if '-v' in sys.argv else None
    u=D*b; d=gcd(u,x//G)
    if G*d!=H or u//d!=b: st['idbad']+=1
    assert k%f==0
    amax=max(a1,a2)
    cond=(1+4*(P*amax)**2*b*b<k) and (G*t<4*a1*a2)
    # exhaustive
    hp=letters+[a1,a2]; found=[]
    for cm in range(1<<5):
        C=1; cps=[]
        for i,r in enumerate(hp):
            if cm>>i&1: C*=r; cps.append(r)
        for gm in range(1<<len(cps)):
            Gp=1
            for i,r in enumerate(cps):
                if gm>>i&1: Gp*=r
            dp=C//Gp; A=4*Gp*dp*dp
            for T in (1,p):
                tmax=(T+A*b*b)//k
                assert gcd(k,A)==1
                r0=(T*pow(k,-1,A))%A; lo0=max(1,-(-(T+A)//k)); start=lo0+((r0-lo0)%A)
                for tp in range(start,tmax+1,A):
                    w=tp*k-T
                    if w<=0 or w%A: continue
                    h2=w//A; h=isqrt(h2)
                    if h*h==h2 and 1<=h<=b: found.append((T==p,Gp,dp,h,tp))
    if any(z[0] for z in found): st['II']+=1
    ok=(len(found)==1 and found[0][:4]==(False,G,D,b))
    if cond:
        st['cond']+=1; st['uniq' if ok else 'fail']+=1
        if not ok: ex.append(('FAIL',p,H,G,t,b,found[:5]))
    else:
        st['nocond']+=1
        if not ok: st['extra']+=1; ex.append(('nocond',t,G,a1,a2,b,[z for z in found if z[:4]!=(False,G,D,b)][:3]))
print(st,flush=True)
for e in ex[:5]: print(e)
```

Runs: `toy2.py 2 300 big`, `toy2.py 3 1500 big`, `toy2.py 4 400 small` (under `uv run --offline --no-project --with sympy`).
