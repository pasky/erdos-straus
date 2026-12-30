# Cross-lab hostile review of z133 RELEASE at `2a483f9d0` (Opus, review D)

Reviewer: Claude Opus (cross-lab vs. Astra author). Target: `notes/z133/RELEASE.md` at `2a483f9d0`, diff `109214b5c..2a483f9d0`
(only that note changed: §0 Result/Label, §3 "Swapped variant", new §§5–9). Focus requested: §§7–9 (SCALE obstruction).
SCALE read at `2a483f9d0:notes/z131/SCALE.md` for the input shape and bank.

## Verdict: **ACCEPT-WITH-FIXES**. Triage BARRIER-SCOPED agreed. STATUS delta none agreed. No CLAIMED proof/disproof; no major flaw.

All mathematical deductions in §§5–9 and the §3 swapped variant check out by hand; toy replays (below) found 0 violations.
The required fixes are about form and scope in §0. One is a real notation error (`b|x′`).

## Required fixes

1. **§0 Result, "the weaker condition `b|x′`"**. In RELEASE's notation (2), `x′=Fab`, so `b|x′` always holds and the
   sentence says nothing. The intended condition is `y|x′` (SCALE's b is RELEASE's y). Write `y|x′` (SCALE's `b`), or
   spell out the notation.
2. **§0 Result omits §9** (added in `2a483f9d0`). Add a clause. With uncovered part `λ≤p^κ` there are at most
   `P^{1/4+3κ+o(1)}` exceptional primes. On §8's inputs, if every bank prime divides x′ then `λ>exp(.004m₀)`; this lower
   bound is p^{o(1)}. A GRH-conditional optional bank gives `λ>exp(.29m₀)`. AGENTS §2 wants Result as one sentence; the
   current paragraph has five. Compress it, or move the detail to Scope.
3. **§0 / §8 scope of "impossible at every sufficiently large p with SCALE's actual bank"**. §8 proves an implication
   from the listed bank properties and is unconditional. That the SCALE middle shape with this bank exists is SCALE's
   theorem, which is CONDITIONAL on its CM count (1) and Dirichlet GRH. Say this in §0, e.g. "whenever SCALE's middle lift
   with its bank properties is present (SCALE: conditional on (1)+GRH)". The Label says "uses the input shape only, not
   the CM count", which is true but does not quite make this clear.

## Recommended (non-blocking)

4. §8: say that the start hypotheses of §7 hold automatically on SCALE's middle lift. `d=(b,q)=1` since `q∤b`. The
   lift is unpaid (`y²∤pAq`) because a bank prime ℓ divides y but not pqA. `y²<n` holds because `L¹²⁰≫L¹⁴`.
5. §9 "Quantitative bank version": state that `exp(.004m₀)=exp(.004(log log p)³)` is subpower, so this is much
   weaker than the density statement in the first paragraph. Rephrase "One no longer has `4|x′`" as "one no longer has
   `16|p+k′`", which is the fact §8 actually used.
6. Label: tag the §9 optional-bank sentence explicitly as CONDITIONAL (Dirichlet GRH). At present that is only implied
   by the word "only".
7. Notation clashes: the payment's `b` against SCALE's `b`, the `A/B` in §5's proof against the §7 `A`, and §7's `H`
   (already flagged in the text). A one-line glossary at the start of §7 would help.
8. Review line: update after reviews.

## Line-by-line audit (hand)

**§7 (balanced input).**
* Mapping to (1) with `d=h=1, G=C=A, v=q`: checks `x=Aq`, `k=y²+q`, `nv=p+y²`, `nk=p+4Ay²`, and (1) reduces to
  `(p+q+y²)/(pAq)=4/p` ✓. The SCALE middle lift (`x₁=qA`, `G=A`, `u=b`, `q∤b` so `d=1`) fits ✓.
* (13): from `nb=pt+a` and `p=nq−y²` we get `j=tq−b` integral, `r=(a−j)/t`, `y²=4Faj+r`, `a=tr+j` ✓. `j≥0` since `a≤A<n`.
  `j=0` forces `t=1, a=y²`, so `y²|A`, which contradicts unpaid ✓. `j<t` follows from `y²<n` ✓. `r≥0` because
  `a−j>−t` ✓.
* `r=0` branch: we get `F=l²`, `y=2la`, and the converse holds with `F=1, a=y/2, t=A/a, j=a` (with reduction) ✓. SCALE
  excludes it: `4qA=p+q+y²≡4 (16)` gives A odd, and `y/2` is even ✓.
* `r>0`: we have `z|b` from `(y/g,Fa/g)=1` ✓, `g|p+q` from `4qA=p+q+y²` ✓, `g|r` ✓, and `β=g/H|a` by valuations ✓. Then
  `β|j` and `gβ|r` follow ✓. Bound (14): `A>Ft²r`, `t>zw/q`, `Fr=g²fρ` give `fρw²<Aq²/y²≈qL¹²⁰/4`, so `O(L¹³⁴)` in
  SCALE ✓.
* Fixed-p count: choose q, `g|p+q`, `β|g`, ρ, then `y|p+q+r` ✓.
* (15): dividing `y²=4Faj+r` by `gβ=Hβ²` and using `a/β=tHβρ+J` gives `Hz²=4fJ(tHβρ+J)+ρ`; substituting
  `z=(tq−βJ)/w` gives (15) ✓. `Hβ²J=g·j<gt<√A` ✓.
* Case `J≤H`: `(βJ)²≤Hβ²J≤√P`. H divides the nonzero `w²(4fJ²+ρ)`, and the leading coefficient `Hq²≠0` leaves at most two
  values of t ✓.
* Case `H<J`: `(Hβ)²≤√P`. Expanding gives `Ut²−2VtJ+(Hβ²−4fw²)J²=w²ρ`, and completing the square gives exactly the
  displayed norm equation. `Δ=H²β²[(q+2fρw²)²−q²]+4Hfq²w²>0` ✓. For square Δ, use factor pairs of a nonzero integer ✓.
  For nonsquare Δ, the number of `𝒪_K`-ideals of norm N is at most τ(N) (the note's τ² is generous). Both embeddings lie
  in `[poly⁻¹,poly]` because their product is a positive integer. Unit ratios are at least φ², which gives
  `O(log P)` generators per ideal ✓. The element recovers `(J,t)`, and then `g,r,j,a,F,A,z,y,p` are determined ✓.
  Total `P^{1/4+o(1)}` ✓.
* The k′<p check and `p∤An` ✓. "Both orientations" is automatic because coverage in either orientation implies `y|x′`.

**§8 (pointwise, actual bank).** Every step was verified.
* `16|y²` and `y|x′` give `r≡−4 (16)`. Hence `ρ/4≡−H`, `Faj≡1`, `j≡a`, `F≡1 (4)`.
* `s=qfρ/4≡−3Hf≡F≡1 (4)` with `q≡3 (4)`; `s≪L¹⁴⁸<exp(.01m₀)` eventually ✓.
* At a bank prime: `ℓ|b` (since ℓ∤A), `k′≡a/t`, `p≡−k′`, `A≡−Fpt²`, and `4qA≡p+q≡−r`. Hence `β²ρ≡4fpqt²` and
  `s≡p(fqt/β)²` (a unit), so `(ℓ/s)=(s/ℓ)=(p/ℓ)=(ℓ/p)` by Jacobi reciprocity (`s≡1 (4)`, `p≡1 (4)`) ✓.
* Condition 2 excludes nonsquare s; condition 1 excludes square s ✓.
* The bank conditions do match SCALE §3: `9P|B`, `b=2B`, the split for `−N` gives `ℓ∤N`, `ℓ∈(L²⁰,2L²⁰]` gives `ℓ≠q`,
  and then `4qA=4N+y²` gives `ℓ∤A` ✓.

**§9.**
* Rational w: the denominator `z/(z,b)=y/(y,Fab)=λ` uses `(z,Fa/g)=1` ✓. `g|r` follows directly ✓, and `gβ|r` as
  before ✓.
* Bound: `fρW²<λ²Aq²/y²` ✓. The count of `(λ,f,ρ,W)` is `∑_{λ≤p^κ}λ^{2+o(1)}=p^{3κ+o(1)}` ✓.
* Cleared (15): `Hλ²(tq−βJ)²−4fβρW²HtJ=W²(4fJ²+ρ)`. The note's U, V, Δ, and the norm `UW²ρ` are all correct
  (re-derived) ✓. The step to "at almost all primes no sharing ≥p^{1/4+ε}" is correct: the exceptional set is
  `P^{1−3ε+o(1)}`, and the `k′=q` branch is impossible in §8's parity regime.
* Bank version: `4|r` from `k′≡q≡3 (4)`, then `ρ/4≡−f`, `s≡−3f²≡1 (4)`, `s≪L¹⁴⁸λ²` ✓. The `.004/.01` and `.29/.60`
  margins hold since `L¹⁴⁸=exp(O(m₀^{1/3}))`. The product of mismatching primes satisfies
  `≥L^{.1m₀}>exp(.29m₀)` ✓.
* Optional bank: the characters `χ·(s/·)` and their twist by `−N` keep the conductor prime p (`p∤sN`) ✓. The binomial
  tail is `log ≈ −0.6385 m₀` (computed numerically at `m₀=10⁶`) `<−.63m₀` ✓. The union over `s≤exp(.60m₀)` costs
  `exp(−.03m₀)=o(1)`; the margin is thin but asymptotically fine ✓.

**§§5–6 (also new in this range).**
* (9): all three cases are verified by hand. The second case is the exact equality `tY=4ea`. At the prime 2, the least U
  fits ✓.
* (10) ✓. Nonvanishing ✓. (11) ✓.
* (12): both bounds ✓. The `+1` term per class is `≤X`, which is negligible ✓. `P^{.975}` and `P^{.9875}` ✓.
* Strict-form identification `Y=16eR′`, `k′=v−4R′` ✓.
* Fixed-p `X^{2/3}` count via the three congruences ✓.

**§3 "Swapped variant".** `(C/h,Fb)=F` uses `(b,at)=1` and `h|t`, which gives `m′=at/h=am` ✓. In the strict row,
`m′≥t>p/Z²` ✓.

## Replays (reviewer-side; `uv run --offline --no-project`, `ulimit -v 2000000`, each <45 s, one process)

* **t7** (§§7–9 identities by enumeration). Primes `p<5·10⁵`, `p≡1 (8)`, primes `q≡3 (4)`, `q<120`, all y with
  `y²<n`, unpaid starts, and all payments with `C=A`.
  * Counts: 866009 starts, 37979 payments, of which 37549 are in the `r=0` branch, all satisfying `2|y, y/2|A`. None
    of these is in the parity regime.
  * The 430 payments with `r>0` all satisfy the (13) identities, `0<j<t`, `gβ|r`, the rational (14),
    `Hz²=…`, the λ-cleared (15), the norm equation with `Δ>0`, and `(Hβ²J)²≤A`.
  * In the parity regime: 28 cases, all with `s≡1 (4)`.
  * 0 violations.
* **t8** (Legendre lemma of §§8–9 on a targeted parametrisation). For `t<40, j<t, a≡j (t), a<400, F<200` with
  `4Faj+r` square, q is forced into `ℓ|tq−j` for an odd prime `ℓ|y` with `ℓ∤A`, and p is prime.
  * 7381 payments, 650 of them with full `y|x′` (13 in the regime).
  * 371 regime cases have `s≡1 (4)`.
  * 419 checks of `(s/ℓ)=(p/ℓ)` and `(ℓ/s)=(ℓ/p)` at shared primes ℓ, 406 of them with partial coverage `λ>1`.
  * 0 violations.
* **t5** (§5 criterion (9) and §6 algebra). Starts with `h=1`, `u∈{1,2,3,4,6,8}`, C near the `n>1024u⁵` threshold plus
  `C≤400`, all `e|C`, 30 values of v. Payments were brute-forced over all coprime splits.
  * 57722 starts. On the 45177 with `n>1024u⁵`, (9) agrees exactly with brute-force coverage. Sufficiency held on
    3256 smaller cases.
  * §6: the equivalence `y|Fb ⇔ nz|pt+a`, both congruences (10), and `(z,D)=1` held on 563 swapped coverages; the
    strict form held on the 412 with a vanishing second dividend.
  * 0 violations.

The scripts are reproduced below. Scratch dirs came from `mktemp -d`; no lane files were modified.

## Coverage pinned

* **Checked:** §0 (form and scope); §3's swapped variant; §§5–9 line by line by hand; the binomial constant numerically;
  the toy replays above.
* **Not checked:**
  * §§1–2 and the remainder of §3 (the §2 low-height theorem, the minimality lock, the Dirichlet/CRT separation), and
    §4, except that its sufficiency was used in t5.
  * SCALE's conditional inputs: the CM count (1), GRH bank existence, §2.
  * The asymptotic counts in §§6–7, which cannot be tested numerically at toy scale and were verified by hand only.
  * The GRH prime-estimate uniformity beyond nonprincipality and the conductor size.
  * Priority.
* §8 was not exercised with an actual SCALE-type bank, since toy sizes cannot reach `exp(.01m₀)`. Its local lemma was
  exercised (t8).

## Debate / challenge notes

* **Is §8 trivially implied by SCALE §5?** No. SCALE §5 uses the bank at a different level (`k₂`, the sign spanning of
  `k`). §8 reuses the same sign exclusion on a different quadratic residue `s=qfρ/4`. The reuse is clean, but it relies
  on s being polylog, and that comes from the §7 size bound (14). Without the shape's `y≈√p/L⁶⁰` it fails.
* **Robustness:** §9 shows that the obstruction is not just "fragile divisibility". Even at density level, sharing more
  than `p^{1/4+ε}` of y fails off a power-sparse set. The pointwise bank bound on the uncovered part is only subpower
  (`exp(c m₀)`), which is honest but weak. The note should not be read as saying that λ must be a power pointwise.
* **Scope is respected:** only payments that keep the exact denominator `pA` are treated. Level changes, SCALE §5's exit,
  and other shifts are explicitly not addressed. This is correctly a scoped barrier (FRONTIER §6, one line merged with
  HINGE/EIGHTH), not BARRIER-BROAD.

## Appendix: replay scripts
### t7.py
```python

# Toy replay of RELEASE §§7-9 identities on the shape p=(4A-1)q-y^2, plus §8/§9 Legendre lemma.
from math import gcd, isqrt
import sys
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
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
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for p,e in factor(n).items():
        ds=[d*p**k for d in ds for k in range(e+1)]
    return ds
def jacobi(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def issq(x): return x>=0 and isqrt(x)**2==x
PMAX=int(sys.argv[1]) if len(sys.argv)>1 else 60000
st=dict(starts=0,pays=0,branch0=0,branch0_ok=0,full=0,partial_checked=0,leg=0,s4=0,regime=0)
bad=[]
for p in range(17,PMAX,8):
    if not isprime(p): continue
    for q in range(3,120,4):  # q≡3 mod 4
        if not isprime(q): continue
        for y in range(1,isqrt(p//max(q-1,1))+2):
            if (p+q+y*y)%(4*q): continue
            A=(p+q+y*y)//(4*q); n=4*A-1
            if not (y*y<n and 1<A<p/4): continue
            if (p*A*q)%(y*y)==0: continue  # unpaid
            assert n*q==p+y*y
            st['starts']+=1
            regime=(p+q)%16==4 and y%4==0
            for a in divisors(A):
                for t in divisors(A//a):
                    if gcd(a,t)!=1: continue
                    if (p*t+a)%n: continue
                    F=A//(a*t); b=(p*t+a)//n
                    if (a+b)%t: bad.append(('kint',p,q,y,a,t));continue
                    kp=(a+b)//t; xp=F*a*b
                    assert p==4*xp-kp and kp<p and kp%4==3
                    st['pays']+=1
                    j=(t*y*y-a)//n; assert (t*y*y-a)%n==0 and b==t*q-j and 0<j<t
                    r=kp-q; assert r*t==a-j and y*y==4*F*a*j+r and r>=0
                    if r==0:
                        st['branch0']+=1
                        ok=(y%2==0 and A%(y//2)==0)
                        if not ok: bad.append(('br0',p,q,y))
                        if regime: bad.append(('br0regime',p,q,y))
                        continue
                    g=gcd(y,F*a);H=gcd(g,F);beta=g//H;f=F//H;z=y//g
                    assert a%beta==0 and j%beta==0 and r%(g*beta)==0
                    rho=r//(g*beta);J=j//beta
                    lam=y//gcd(y,xp)
                    # w=b/z rational = W/lam
                    assert (b*lam)%z==0; W=b*lam//z
                    assert gcd(W,lam)==1 or lam==1
                    assert f*rho*W*W*y*y < lam*lam*A*q*q   # (14) rational version
                    assert H*z*z==4*f*J*(t*H*beta*rho+J)+rho
                    assert H*lam*lam*(t*q-beta*J)**2-4*f*beta*rho*W*W*H*t*J==W*W*(4*f*J*J+rho)
                    assert H*beta*beta*J*H*beta*beta*J<=A  # (H b^2 J)^2<=A
                    U=H*lam*lam*q*q;V=H*beta*(lam*lam*q+2*f*rho*W*W);D=V*V-U*(H*lam*lam*beta*beta-4*f*W*W)
                    assert D>0 and (U*t-V*J)**2-D*J*J==U*W*W*rho
                    if lam==1: st['full']+=1
                    if regime:
                        st['regime']+=1
                        assert rho%4==0; s=q*f*rho//4
                        assert s%4==1; st['s4']+=1
                        if lam==1: assert F%4==1 and (rho//4+H)%4==0
                        for l in factor(gcd(y,xp)):
                            if l==2 or (p*q*A)%l==0: continue
                            st['leg']+=1
                            if jacobi(s,l)!=jacobi(p,l) or jacobi(l,s)!=jacobi(l,p): bad.append(('leg',p,q,y,l,s))
print(st); print('bad',len(bad),bad[:10])
```
### t8.py (prefix: header of t7.py up to `PMAX=`)
```python
exec(open('t7.py').read().split("PMAX=")[0])
st=dict(cand=0,tests=0,full=0,fullreg=0,s4=0); bad=[]
for t in range(2,40):
  for j in range(1,t):
    for a in range(j+t, 400, t):   # a≡j mod t, r>=1
      if gcd(a,t)!=1: continue
      r=(a-j)//t
      for F in range(1,200):
        y2=4*F*a*j+r
        if not issq(y2): continue
        y=isqrt(y2); A=F*a*t; n=4*A-1
        for l in factor(y):
          if l==2 or A%l==0 or t%l==0: continue
          q0=j*pow(t,-1,l)%l
          for q in range(q0, 3000, l):
            if q%4!=3 or not isprime(q): continue
            p=n*q-y2
            if p<=3*q or not isprime(p) or p%4!=1: continue
            if (p*A*q)%y2==0: continue
            b=t*q-j; xp=F*a*b; kp=(a+b)//t
            assert n*b==p*t+a and p==4*xp-kp and kp==q+r
            st['cand']+=1
            g=gcd(y,F*a);H=gcd(g,F);beta=g//H;f=F//H
            assert r%(g*beta)==0; rho=r//(g*beta)
            regime=(p+q)%16==4 and y%4==0
            if xp%y==0:
                st['full']+=1
                if regime: st['fullreg']+=1
            if not regime: continue
            assert rho%4==0; s=q*f*rho//4
            if s%4!=1: bad.append(('s4',p,q,y,F,a,t,j)); continue
            st['s4']+=1
            for ll in factor(gcd(y,xp)):
                if ll==2 or (p*q*A)%ll==0: continue
                st['tests']+=1
                if jacobi(s,ll)!=jacobi(p,ll) or jacobi(ll,s)!=jacobi(ll,p): bad.append(('leg',p,q,y,ll,s))
print(st,'bad',len(bad),bad[:5])
```
### t5.py (same prefix)
```python
exec(open('t7.py').read().split("PMAX=")[0])
import random
random.seed(1)
st=dict(starts=0,big=0,iff_ok=0,pos=0,suff_small=0,sw=0,strict=0); bad=[]
def pays(C,n,p):
    out=[]
    for a in divisors(C):
        for t in divisors(C//a):
            if gcd(a,t)==1 and (p*t+a)%n==0: out.append((C//(a*t),a,t,(p*t+a)//n))
    return out
for u in (1,2,3,4,6,8):
  for C in list(range(max(2,(1024*u**5)//4-50),(1024*u**5)//4+1500)) + list(range(20,400)):
    if C%u: continue
    y=C//u; n=4*C-1
    for e in divisors(C):
      d=C//e
      v0=(2*d*y*y)//(n-1)+1
      for v in range(v0,v0+30):
        if gcd(v,y)!=1: continue
        p=n*v-d*y*y; k=v+d*y*y
        if not (k<p and p%4==1 and isprime(p)): continue
        if (p*e*v)%(y*y)==0 or (C*n)%p==0 or not (1<C<p/4): continue
        assert (y*y+4*p*e)%n==0
        st['starts']+=1
        P=pays(C,n,p)
        cov=any((F*a)%y==0 for F,a,t,b in P)
        crit=(y%(16*e)==0) or ((4*u*u)%d==0 and (d*y)%4==0)
        if n>1024*u**5:
            st['big']+=1
            if cov!=crit: bad.append(('iff',p,C,e,y,v,cov,crit))
            else: st['iff_ok']+=1
        elif crit and not cov: bad.append(('suff',p,C,e,y,v))
        elif crit: st['suff_small']+=1
        if cov: st['pos']+=1
        # §6 swapped: exact condition and (10); strict-form when second dividend vanishes
        for F,a,t,b in P:
            g=gcd(y,F); z=y//g; f=F//g; D=f*a*t
            assert ((F*b)%y==0)==((p*t+a)%(n*z)==0)
            assert (z*z-64*e*a**3*f*f*t)%n==0 and (d*z*z-16*a**3*f*f*t)%n==0
            if (F*b)%y==0:
                st['sw']+=1; assert gcd(z,D)==1
                if d*z*z==16*a**3*f*f*t:
                    st['strict']+=1; Rp=F*a*a; kp=(a+b)//t
                    assert y*y==16*e*Rp and kp==v-4*Rp
print(st,'bad',len(bad),bad[:8])
```
