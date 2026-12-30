# Hostile cross-lab review: z133 RELEASE at `2a483f9d0` (reviewer C, Opus)

Object: `git show 2a483f9d0:notes/z133/RELEASE.md`; diff `109214b5c..2a483f9d0` (4 commits `4409a69a1`, `9f482ce8a`,
`f114f4074`, `2a483f9d0`). The diff touches **only** `notes/z133/RELEASE.md` (+147/−2): no scripts or data were added,
so there was no lane computation to replay. Focus as requested: §3 swapped variant, §5 (arbitrary e), §6 (swapped
orientation, growing e) and every exponent claim; §§7–9 were also checked line by line because their exponents are in §0.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found. All required fixes are form/scope (notation clash in §0,
an unspelled one-line step, the Review line). No CLAIMED proof of ES; nothing here bears on ES at any prime.
**Triage:** BARRIER-SCOPED (as the note proposes). §8 is worth one FRONTIER §6 line (merged with HINGE/EIGHTH/SCALE):
"SCALE's middle slot `pA` cannot be retained with `y|x′` at any large p with SCALE's bank". STATUS delta: none (agree).

## 1. Line-by-line checks (hand)

**§1 base algebra (re-derived, needed for everything below).** (1): `k/(px)−1/(pC)=(kh−v)/(phGdv)=Y/(phGv)` ✓;
`nv=hp+dY`, `nk=p+4R` ✓. (2): `n/(pC)=t/(Cb)+a/(pCb)=1/(Fab)+1/(pFbt)`; `x′=Ck′−R′`, `p=4Fab−k′` ✓.

**§3 swapped variant.** `(b,a)=1` (§1) and `b=tk′−a`, `(a,t)=1` give `(b,at)=1` ✓. `h|t` in both rows (equal row:
`h²|t`; strict: `h=1`) ✓. Then `(C/h,Fb)=F·(at/h,b)=F`, so swapped loss `m′=at/h=a·m` ✓. Strict row: `F≤Fa²=R′<v/4`,
`C>p/(4v)` ⇒ `m′=at=C/F>p/v²≥p/Z²` ✓ (the note asserts this; see fix F3). Equal row: the converse/minimality proof
uses only `m≤p^.02` (via `Ew≤ymwh≤p^.14`) and `(5)`, never the orientation of coverage; `m≤m′` suffices ✓. Note (not
an error): since odd primes of y divide a (by (5)) and `(a,b)=1`, swapped coverage forces `y_odd|F`.

**§5 (arbitrary e), criterion (9).** Congruence chain re-derived: root `n|Y+4pe` (from `nv=p+dY`, ×4e, `4C≡1`);
`n|pt+a ⇔ n|tY−4ea ⇔ n|t−64eu²a ⇔ n|td−16u²a` (×16u², ×d; all units) ✓. `AB|C` via `lcm(a,d)|C` ✓. Case
`tB−16u²A≥n`: `C/B<t≤u`, dividend `t−64u²A(C/B)` negative, magnitude `<64u⁴<n`, nonzero ✓. Case
`16u²A−tB≥n`: `C/A<16u²`, both terms `tB(C/A)<256u⁵`, `4u²` below n, so `tdC/a=4u²` ✓. Converse: with `t=u/U`,
`a=dy/(4U)`, `F=4U²/d` one gets `Fat=yu=C` and the **exact identity** `tY=4ea` ✓; least-U exponent argument at odd ℓ
and at 2 (`v₂(d)≤2` vs `≥3`) ✓. Equality branch ⇒ `16e·(u/t)·a=y` ✓; §4's sufficiency `t=u, a=y/(16e)` gives
`t−64eu²a=−un` ✓. Fixed-p counts: `n|d+16pu²` (= (8)×d) ✓; `min(e,d)≤√C` gives `X^{1/2+o(1)}` ✓.

**§6.** `y|Fb ⇔ z|b ⇔ nz|pt+a` uses `(z,f)=1`, which holds valuation-wise for `g=(y,F)` ✓ (not stated; harmless).
`(z,D)=1`: `(z,f)=1`, `z|b`, `(a,b)=1`, `(b,t)|a` ✓. (10): ×`(4D)²`, `4Dg=4C≡1`, ÷t ✓; ×d with `ed=C` ✓.
Nonvanishing: `(z,D)=1` ⇒ `a=f=t=1` ⇒ `D=1`, `g=C|y` contradicts `y<C` ✓. (11): `|dividend|≤z²+64eD³≤X^{o(1)}z³`,
`n≍X` ⇒ `z≥X^{1/3−o(1)}` ✓. (12) first bound: C (X), divisors, `≤2^{ω(n)}` roots of `ty²≡4ea`, `X^{o(1)}` lifts ✓;
second bound: z, `D≤zC/y`, factorization, e (subpower integer), n | nonzero dividend ✓. One class mod nz (`(t,nz)=1`),
`nz≤X^{2+o(1)}≪P` so the `+1` is negligible ✓. `max_Z min(1/Z,Z/X)=X^{−1/2}`; `X=P^{.05}` ⇒ **`P^{.975}`** ✓.
Growing e: second dividend zero ⇒ `z²|16`; `dY=16CR′` (`=16g²f²a³t` both sides) ✓; `n(v−k′)=dY−4R′=4R′n` ⇒
`k′=v−4R′`, `Y=16eR′` ✓ (matches §2's strict row with `N=4R′`). Otherwise the dividend matched to `min(e,d)` is
nonzero and `≤X^{1/2+o(1)}z³` ⇒ `z≥X^{1/6−o(1)}` ✓; count `min(X, X^{1/2}Z²)/(XZ)` ⇒ `X^{−1/4}` ⇒ **`P^{.9875}`** ✓.
(With subpower e the strict alternative is impossible: it forces `D,d=X^{o(1)}`, `C=X^{o(1)}` — consistent with (11).)
"One fixed p": two smallest of F,a,t have product `≤C^{2/3}`; `n|pt+a`, `n|4pFt²+1` (×4Ft), `n|p+4Fa²` (×4Fa) ✓.

**§7.** Shape: `k=y²+q`, `x=Aq`, `p=nq−y²` ✓. (13): `n|ty²−a` from `p≡−y² mod n` ✓; `b=tq−j`,
`ty²=tr+4Fatj` ✓; `0≤j<t` (`a<n`, `y²<n`), `r≥0` (else `a≤j−t<0`) ✓. `r=0` branch ⇔ `2|y, y/2|A` ✓ (both directions;
`k′` invariant under reduction). `g|p+q` (`p+q=4qA−y²`), `g|r`, `β|a`, `β|j`, `gβ|r` ✓. (14): `A>Ft²r`, `t>zw/q`,
`Fr=g²fρ` ✓; SCALE value `pq/(4y²)≍L^{134}` ✓. (15) re-derived from `Hz²=4fJ(tHβρ+J)+ρ` ✓; `Hβ²J=gj<gt<√A` ✓.
Case `J≤H`: `(βJ)²≤Hβ²J` ⇒ `βJ≤P^{1/4}` ✓, H | nonzero RHS, ≤2 roots t ✓. Case `H<J`: `(Hβ)²<Hβ²J` ✓; quadratic
form, U, V, Δ re-expanded and `Δ>0` ✓; ideal count `≤τ(N)` (τ² is generous), unit gap ⇒ `O(log P)` ✓. **`P^{1/4+o(1)}`** ✓.

**§8.** Inputs match SCALE §3 (read at `2a483f9d0`): `n=⌊w³⌋`, `w=log L`; bank primes split for `−N` (so prime to
`N=(p+q)/4` and, via `4qA=p+q+y²`, to A); `9P|B`, `y=b=2B`; `q≡4−p mod 16`, `q≡3 mod 8`; condition 2 is SCALE's
second pattern verbatim ✓. Proof: `r≡−4 mod 16`; `Hρ/4≡−1 mod 4` (β odd) ✓; `Faj≡1`, `j≡a` ⇒ `F≡1 mod 4` ✓;
`s=qfρ/4≡−3Hf≡F≡1 mod 4`, s odd ✓. At ℓ | bank: `ℓ|b`, `k′≡a/t≡−p`, `A≡−Fpt²`, `r≡−(p+q)≡4qFpt²` ⇒
`β²ρ≡4fpqt²` ✓ ⇒ `s≡p(fqt/β)²` ⇒ `(ℓ/s)=(s/ℓ)=(p/ℓ)=(ℓ/p)` (s≡1, p≡1 mod 4) ✓. Square s via condition 1 ✓.

**§9.** `(y,Fab)=g(z,b)` ⇒ reduced denominator of `b/z` is exactly λ ✓; λ-versions of (14), (15), U, V, Δ re-derived
and `Δ>0` ✓; `#(λ,f,ρ,W)≤P^{3κ+o(1)}` (∑_W X/W² · log) ✓ ⇒ **`P^{1/4+3κ+o(1)}`** ✓; `κ=1/4−ε` ⇒ `P^{1−3ε}` ✓.
Bank version: `4|r` from `k′≡q≡3 mod 4`, `ρ/4≡−f`, `s≡−3f²≡1 mod 4`, `s≪L^{148}λ²` ✓; `λ≤exp(.004m₀)` keeps
`s≤exp(.01m₀)` ✓. Optional bank: mismatching ℓ | y, ℓ∤x′ ⇒ ℓ|λ ✓; `(L²⁰)^{.005m₀}=exp(.1m₀ log L)` ✓; tail
`.005·log(200e)+.995·log .51 = .0315−.6699 = −.638 < −.63` ✓; union over `exp(.60m₀)` s costs `exp(−.03m₀)` ✓.

## 2. Independent replay (exact arithmetic; exhaustive only where stated)

Scratch `mktemp -d` (`/tmp/relrev.puG51Q`), `uv run --offline --no-project python`, `ulimit -v 2000000`, `timeout 45`,
one process, each run ≤ 9 s. Script reproduced in the appendix.

| check | coverage | result |
|---|---|---|
| §5 ⇔ (9): ∃`(a,t)`, `at|C`, `t|u`, `n|tY−4ea` vs (9) | **all** `257≤C<30000`, `u∈{1,2}`, all `e|C`; plus all `62209≤C<64500`, `u∈{1,2,3}` | 546 359 cases under the hypothesis `n>1024u⁵`, **0 mismatches**; also 0/52 493 outside the hypothesis (u=2, small C) — the hypothesis may be wasteful, not wrong |
| §6: `y|Fb ⇔ nz|pt+a`; `(z,D)=1` on coverage; both congruences (10) | 400 random C≤3000 with a planted split, p≈10⁶·n, all `e|C`, all roots y<n | 7 996 (split, e, y) triples, 358 covered; **0 failures** |
| §7/§9: (13), `r=0` criterion, `gβ|r`, (14)λ, (15)λ, Δ>0, norm identity; bank congruence `β²ρ≡4fpqt²` at odd ℓ|(y,x′), ℓ∤pqA; §8/§9 mod-16/mod-4 claims on SCALE-like starts | **all** `2≤A<6000`, q∈{3,7,11,19,23,31,43,47}, all `y<√n` with p prime ≡1 mod 4, `y²∤A`; all reduced payments | 405 584 starts, 40 402 payments; 39 999 starts admit the `r=0` branch, matching the criterion `2|y, y/2|A` at **all** starts (0 mismatches); 11 full-coverage + 392 partial-coverage payments, **0 identity failures**; 64 bank-prime congruences, 0 failures; 18 SCALE-like payments, 0 failures of `4|ρ`, `s≡1 mod 4` (and of `r≡12 mod 16`, `F≡1 mod 4` when λ=1; how many of the 18 had λ=1 was not tallied) |

My first run flagged `A=315,q=43,y=16` (`r=4`); this was **my** check wrongly applying the λ=1 claim `r≡−4 mod 16`
to a partial-coverage payment (λ=16). §9 only claims `4|r`, `s≡1 mod 4` there, and both hold. Not a defect of the note.

**Not checked:** any asymptotic exponent numerically (impossible at these scales; checked by hand only); SCALE's
analytic bank existence and its GRH input; HUB §5's population claims; EIGHTH §5 and HINGE §§1–2 beyond what §2 re-uses;
§§1–4 text unchanged since `109214b5c` was not re-reviewed except where §§3,5,6 depend on it; the TAIL remark in §4.

## 3. Stress points considered and dismissed
* Reduction `(a,t)=1` in §6 is WLOG for swapped coverage: reducing by `g₀` multiplies `Fb` by `g₀`.
* §6's p-class count: fixing the tuple fixes p mod `nz` exactly once; the root condition is implied, not extra.
* §7 `j=0` case relies on "unpaid" (`y²∤A`); if it failed ES would already be solved at p, so no gap.
* §8 does not need `p≡1 mod 8`; `p≡1 mod 4`, `q≡3 mod 4`, `p+q≡4 mod 16`, `4|y` suffice.
* §9's optional bank only **adds** requirements to SCALE's bank, so SCALE §5's uses survive; union cost `o(1)`.

## 4. Required fixes (by location)
* **F1 (§0 Result, required).** "with the weaker condition `b|x′`": b is SCALE's debt, but in §§1–9 b is the split
  cofactor (`x′=Fab`). Write "`y|x′` (y = SCALE's b)". Also say "impossible" refers to payments **with `y|x′`**,
  not to every payment retaining `pA` (§6's fixed-p count shows uncovered retentions exist in general).
* **F2 (§0 Review line, required).** Cite this review file.
* **F3 (§3 swapped variant, required one line).** §2 computes only the original strict-row loss; add
  "swapped strict loss `m′=at=C/F>p/v²` since `F≤R′<v/4`".
* **F4 (§6, minor).** State `(z,f)=1` for the step `y|Fb ⇔ z|b`. Make "cannot work at each sufficiently large
  hard prime" conditional on the hard set having `≫P^{.975+ε}` members per dyad (true for residue-class
  definitions); define "hard prime" or point to its source.
* **F5 (§7 last paragraph / §6 end, minor).** "Congruences at subpower levels cannot give an every-prime payment…"
  and "therefore cannot close the second-slot route" are interpretations of the counts: tag as Assessment or
  rephrase as "power-exceptional set" statements.
* **F6 (falsifier table, optional).** Add a row saying §§5–9 are negative restrictions on one route and assert
  nothing at 409, 2521, 3361 or composite/square inputs.

## Appendix: replay script (verbatim)
```python
import math, random, sys
from math import gcd
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return ds
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
mode=sys.argv[1]
if mode=='s5':
    # §5: exists (a,t): a*t|C, t|u, n | t*y^2-4*e*a  <=>  16e|y or (d|4u^2 and 4|dy), when n>1024u^5
    lo,hi=int(sys.argv[2]),int(sys.argv[3]); usel=[int(v) for v in sys.argv[4].split(',')]
    tested=mism=mism_nohyp=tested_nohyp=0
    for C in range(lo,hi):
        n=4*C-1; dC=None
        for u in usel:
            if C%u: continue
            y=C//u
            if dC is None: dC=divisors(C)
            hyp = n>1024*u**5
            for e in dC:
                d=C//e
                crit = (y%(16*e)==0) or ((4*u*u)%d==0 and (d*y)%4==0)
                ex=False
                for t in divisors(u):
                    for a in dC:
                        if (C//t)%a==0 and (t*y*y-4*e*a)%n==0: ex=True;break
                    if ex: break
                if hyp:
                    tested+=1
                    if ex!=crit: mism+=1; print('MISMATCH',C,e,d,y,u,ex,crit)
                else:
                    tested_nohyp+=1
                    if ex!=crit: mism_nohyp+=1
    print('s5 tested',tested,'mismatch',mism,'| outside hyp tested',tested_nohyp,'mismatch',mism_nohyp)
elif mode=='s7':
    random.seed(int(sys.argv[2])); N=int(sys.argv[3])
    stats=dict(pay=0,r0=0,r0crit_bad=0,cov=0,cov_bad=0,part=0,part_bad=0,bank=0,bank_bad=0,scale_like=0,mod_bad=0)
    starts=0
    for A in range(2,N):
        n=4*A-1; dA=divisors(A)
        for q in (3,7,11,19,23,31,43,47):
            for y in range(2,int(math.isqrt(n-1))+1):
                if y*y>=n: break
                p=n*q-y*y
                if p<=4*A or p%4!=1 or not isprime(p): continue
                if A%(y*y)==0: continue
                starts+=1
                k=y*y+q; assert (p+k)%4==0 and (p+k)//4==A*q
                r0exists=False
                for t in dA:
                    for a in divisors(A//t):
                        if gcd(a,t)!=1: continue
                        F=A//(a*t)
                        if (p*t+a)%n: continue
                        stats['pay']+=1
                        b=(p*t+a)//n; kp=(a+b)//t; assert (a+b)%t==0
                        assert p==4*F*a*b-kp
                        j=(t*y*y-a)//n; assert (t*y*y-a)%n==0
                        assert b==t*q-j and 0<=j<t
                        r=kp-q; assert r*t==a-j and y*y==4*F*a*j+r and a==t*r+j and r>=0
                        if r==0: r0exists=True; continue
                        xp=F*a*b
                        g=gcd(y,F*a); H=gcd(g,F); beta=g//H; f=F//H; z=y//g
                        lam=y//gcd(y,xp)
                        assert z//gcd(z,b)==lam
                        assert r%(g*beta)==0 and j%beta==0
                        rho=r//(g*beta); J=j//beta
                        W=b//gcd(z,b)  # w=W/lam
                        lhs=H*(lam*lam*(t*q-beta*J)**2-4*f*beta*rho*W*W*t*J); rhs=W*W*(4*f*J*J+rho)
                        ok = lhs==rhs and f*rho*W*W*y*y < lam*lam*A*q*q and H*beta*beta*J*H*beta*beta*J<A
                        U=H*lam*lam*q*q; V=H*beta*(lam*lam*q+2*f*rho*W*W); D=V*V-U*(H*lam*lam*beta*beta-4*f*W*W)
                        ok = ok and D>0 and (U*t-V*J)**2-D*J*J==U*W*W*rho
                        key='cov' if lam==1 else 'part'
                        stats[key]+=1
                        if not ok: stats[key+'_bad']+=1; print('BAD',key,A,q,y,p,F,a,t)
                        # bank congruence at odd primes l | gcd(y,xp), l not | 2pqA
                        for l in divisors(gcd(y,xp)):
                            if l>2 and isprime(l) and A%l and q%l and p%l:
                                stats['bank']+=1
                                if (beta*beta*rho-4*f*p*q*t*t)%l: stats['bank_bad']+=1; print('BANKBAD',A,q,y,l)
                        if p%8==1 and (p+q)%16==4 and y%4==0:
                            stats['scale_like']+=1
                            s=q*f*rho//4
                            if rho%4 or s%4!=1 or (lam==1 and (r%16!=12 or F%4!=1)): stats['mod_bad']+=1; print('MODBAD',A,q,y,p,F,a,t,r,rho)
                crit=(y%2==0 and A%(y//2)==0)
                if crit!=r0exists: stats['r0crit_bad']+=1; print('R0BAD',A,q,y,p,crit,r0exists)
                if r0exists: stats['r0']+=1
    print('s7 starts',starts,stats)
elif mode=='s6':
    random.seed(int(sys.argv[2])); cnt=dict(spl=0,cov=0,eqbad=0,zDbad=0,c10bad=0)
    for trial in range(int(sys.argv[3])):
        C=random.randint(50,3000); n=4*C-1
        dC=divisors(C)
        t0=random.choice(dC); a0=random.choice(divisors(C//t0))
        if gcd(a0,t0)!=1: continue
        r0=(-a0*pow(t0,-1,n))%n
        p=r0+n*random.randrange(10**3,10**4)
        while p%4!=1 or not isprime(p) or gcd(p,C)!=1: p+=n

        for e in dC:
            d=C//e
            ys=[y for y in range(1,n) if (y*y+4*p*e)%n==0]
            for t in dC:
                for a in divisors(C//t):
                    if gcd(a,t)!=1 or (p*t+a)%n: continue
                    F=C//(a*t); b=(p*t+a)//n
                    for y in ys:
                        cnt['spl']+=1
                        g=gcd(y,F); z=y//g; f=F//g; D=f*a*t
                        cov=(F*b)%y==0
                        if cov!=((p*t+a)%(n*z)==0): cnt['eqbad']+=1
                        if cov:
                            cnt['cov']+=1
                            if gcd(z,D)!=1: cnt['zDbad']+=1
                        if (z*z-64*e*a**3*f*f*t)%n or (d*z*z-16*a**3*f*f*t)%n: cnt['c10bad']+=1
    print('s6',cnt)
```
Runs: `check.py s5 257 30000 1,2`; `check.py s5 62209 64500 1,2,3`; `check.py s6 1 400`; `check.py s7 1 6000`.
