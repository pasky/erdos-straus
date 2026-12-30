# Hostile review of CUSP §9 (+ §8.1 dependency), fd68eedff — Opus (Claude), cross-lab of Astra work

Target: `git show fd68eedff:notes/z133/CUSP.md`, diff `454ed1ff6..fd68eedff` (note only; no scripts/data in the diff).
New content reviewed: §0 "Separate unrestricted result (§9)" + revised Scope line; §9.1–9.3; and the §8.1
grouped-switch lemma as imported by §9.3.

**Verdict: ACCEPT-WITH-FIXES.** The §9 mathematics checks: I found no gap in the main deductions. All required fixes are
about framing, scope or labels. No CLAIMED proof of ES or of anything near it. Triage: NULL. STATUS delta: none.

## 1. What §9 actually proves (restated)
Take a hard p, `L=log p`, `w=log L`, `K=p^.8`, `m=⌊L/w²⌋`, `B=ℓD` (D = the primorial of the first n odd primes, n a
fixed absolute constant), Q = m primes q plus one `q_*` in `(L^30,2L^30]`. Then at `K^{1−o(1)}` levels `k=4Br−p` with r
prime, `x=Br` squarefree, `Q|k` and `N=k/Q` rough, the unrestricted minimum debt H(k) over all `G|x`, both types and all u
lies in `(Z_−,Z_+]`, `Z_±=K2^{−m}e^{±30m/√w}`. The r-credit-restricted minimum `H_r(k)` is at most `min(Z_+,2D·H(k))`.
The mechanism is the "long receiver": x has exactly one large prime r, so every lift falls into one of three rows with
r-free dividends.

## 2. Line-by-line checks (hand)
**(9) and the three rows (§9.1).** I re-derived (9) from `4Gde≡p (mod k)`. Results:
* Row 2: `4Ge²(1+4Gd²z²)≡4Ge²+p²z²` ✓.
* At `q_*` (≡1 mod 4, p nonsquare, all B-letters square), I with `de|B` is impossible and II with `G|B` is impossible ✓.
  This exclusion is *needed* for the lower bound too: otherwise row 2 II and row 3 II have dividends containing r.
* Row 3, I at q≡3 mod 4: −G must be a square at q, so G must be a nonresidue there. The only B-letter that is a
  nonresidue at q is ℓ, so `ℓ|G` and `d|D` ✓.
* Companion: `1+4Gd²z²=1+G(2dz)²` is the full-credit II test with g=G. I checked that the debt is exactly 2dz, since
  `(G·2dz, G)=G`, and that the credit is x, which contains r ✓. Hence C₀=2D ✓.
* Launch at t: `t|p+4r²` with G=1 gives credit `(r,(p+t)/4)`. This is 1 except for at most one r ✓. The root choice
  `4Ba−p≢0 (mod t)` works via ±a, because `t∤8Ba` ✓.

**Character supply.** Every nonempty product of the characters for χ₄, (p/·), (ℓ/·) and (s/·) is ramified at a distinct
prime (or is χ₄ itself), so none is principal ✓. The GRH error is `L^{15+o(1)}` against `L^30 2^{−n−3}` ✓.
`log Q≤(m+1)(30w+O(1))=O(L/w)` ✓. The condition `(p/q)=1` is never used in §9 (it is harmless, but see F5).

**Supply (22).** The prime count runs over an interval of length `K/4B` at height ≍p/B, in progressions of modulus
`≤Q²t·p^{.1}`. Under GRH the error is `O(√(p/B)L²)` per class, summing to `p^{.6+o(1)}`, against a main term of
`p^{.8−o(1)}` ✓. The local densities check out:
* `1/(j−1)` at primes of N's sieve;
* `1/q` at the q²-lift (this forces exact first powers at Q);
* impossible at `j|2Bt`, since `k≡−p (mod B)` and `k≢0 (mod t)`.

The dimension-one fundamental lemma applies with `s=.1/ζ`. The lower bound drops the factor `∏_{s|D}(1−1/(s−1))^{−1}≥1`,
so its constant is genuinely independent of n ✓. Distinct r give distinct k ✓.

**Rank with a fixed primorial (§9.2).** I checked the identities:
* `(s/k)=(p/s)` for odd s|x, using k≡3 mod 4;
* `(s/Q)=1`;
* `(−ℓ/k)=(−1)(p/ℓ)=1`;
* `(−ℓ/Q)=∏(−1)(−1)·1=1`.

So the target vector lies in ν^⊥, and if every (p/s)=+1 then all D-columns lie in ν^⊥ ✓. I also checked the
failure linear algebra:
* full-span case: an H with H=N would force N squarefree with every (s/N)=+1, which contradicts some (p/s)=−1;
* hyperplane case: the annihilator has dimension ≥2, so y∉{0,ν} exists. H=N would force ν=all-ones=y.
* ν=0 reduces to the full-span case.

Then `f=min(H,N/H)∈(p^ζ,√(2K/Q)]`, and its sign pattern is all + or (p/s) ✓. Reciprocity plus CRT gives an
admissible-class fraction of `2·2^{−n}` ✓. The progression `Qfz≡4Ba−p (mod 4Bt)` fixes z because the right side is a
unit ✓. The upper sieve has dimension 3, local density `3/j−2/j²` ✓. Omitting the D-primes costs
`∏_{s|D}(1−1/s)^{−3}≍(log n)³` ✓.

The lattice-point error in the hyperbolic region for a modulus M is relatively `O(M/U+M√(Q/K))`, with U≥p^ζ. Summed over
sieve divisors `≤p^{ζ/10}`, this is `p^{−4ζ/5+o(1)}` ✓. The note's "both lengths ≥p^{ζ/2}" is loose but sufficient. The
failure bound is `C_ζ2^{−n}(log 2n)³·K/(BQtL²)` against the supply `c_ζK/(BQtL²)`, with C_ζ and c_ζ independent of n.
Fixing n is therefore legitimate. **The "fixed parity rank" device is correct.**

**Position (§9.3, via §8.1).** I re-derived §8.1:
* the bound `E|μ̂(j)|²≤2^{−m′+m/(6w)}`, since the nonzero-residue mean of cos² is `(1−1/(q−1))/2` and q|j for at most
  `5m/(30w)` orders;
* the Parseval bound `𝔼|E|≲λ^{−1}2^{−m′+m/(6w)}+λ^{−2}e^{−5m}≤e^{−(20−2log2)m/√w+o}` ✓;
* Markov ✓;
* grid-point counting with `D_b≥e^{30m}≫2^{m′}` ✓;
* √w independent blocks giving `e^{−7m}`, then a union over an `O(1/λ)` mesh ✓.

The arc needed is `Z_+/k≥Z_+/(2K)=2^{−m}e^{30m/√w}/2>λ=2^{−m}e^{20m/√w}` ✓. The failure set depends only on k mod Q²;
counting it over one period mod 4BQ² costs `O(BQ)=p^{o(1)}` rounding per g, over 2^n values of g ✓. Every condition is
translation-invariant, so the root mod N needs no conditioning ✓.

**Lower bound and distinct values.** There are `3^{n+1}` allocations. Each dividend has at most `2^{m+1}` classes mod Q
(q∤ coefficients). Each z yields at most `2^{5/ζ}` rough-divisor levels. This gives
`≪2^m Z_−/Q+p^{o(1)}=K e^{−30m/√w}/Q`, and `e^{−30m/√w}·BtL²→0` ✓. The distinct-value claims for H and H_r follow from
the same bounded multiplicity per z ✓. The scale `k·2^{−(1+o(1))L/w²}` is correct ✓.

## 3. Independent replay (toy, exact)
I wrote a pure-Python brute-force check (appendix). It used `mktemp -d`, `ulimit -v 1e6`, `timeout 45`, one process and
under 1 s per run. Parameters:
* seeds 1,2,4,5,6: hard p≡1 (mod 840), p≈10^11–10^12;
* D=105 (n=3); ℓ the least prime ≥11 with (p/ℓ)=−1;
* Q=q·q_*, m=1, with q and q_* the least primes satisfying §9.1's sign conditions;
* every prime r with `Q|k=4Br−p<3·10^11` and `(N,2BQ)=1`.

At each such level I enumerated **every** lift exactly: every Gde=x, both types, all roots mod k by Tonelli+Hensel+CRT,
with (z,e)=1. Totals over 335 levels:
* type-exclusion violations: 0;
* row-3 minimizers without ℓ|G: 0;
* companion identity `k|1+G(2dz)²` failures: 0 (5541 row-3 lifts);
* `H_r>2D·H`: 0 (largest `H_r/H` was 30, against 2D=210);
* failures of `(s/k)=(p/s)` and `(−ℓ/N)=1`: 0;
* levels where the rank-found g lacked a root of `1+gz²`: 0.

`H_r=H` held at 222 of the 335 levels. Row 3 was the unique minimizer row at 104 levels, which confirms that the
"we do not show H_r=H" caveat is real. Twelve levels had no lift at all, and rank failed there, as expected. (One replay
note: `(ℓ/N)=−(p/ℓ)` only when m is odd. The note uses only `(−ℓ/·)` and the D-columns, so this is consistent.) The toy is
not in the asymptotic regime: it checks the algebra, signs and rows only, not the sieve, GRH or switch counts.

## 4. Findings and required fixes
* **F1 (framing, required) — §0 "Separate unrestricted result" and §9 theorem paragraph.** The "exhibited old prime
  debt" r at level `t≍L^12` is an artificially long representative of a root class mod t. The minimum debt at t is ≤t.
  Relative to the old *minimum*, both the debt and the level therefore **rise** by a power, from `L^{O(1)}` to
  `p^{.8−o(1)}`. The "decrease by a power" holds only relative to the chosen long lift. §0 says "Not from an old minimum",
  which is true but understates this. State it explicitly so that nobody reads §9 as descent.
* **F2 (scope, required) — §0 Scope.** "A count of (level, gcd, debt) triples, not of distinct debts at the same scale"
  now contradicts §9, which proves `K^{1−o(1)}` distinct values of H and H_r. Restrict that sentence to §§1–8. Also, the
  progression for §9 is `k≡−p (mod 4B)` (and mod 4Bt), not `mod 4g`.
* **F3 (label, required) — §0 §9 label.** Use "PROVED internally (unreviewed)", consistent with the main label line. The
  §8.1 dependency is an internal lemma, so name it as such. Add that GRH is genuinely needed: the ℓ, t and q supply at
  `L^{O(1)}` and r-primes at modulus `p^{.1}`.
* **F4 (constant, required) — §9.1/§9.2.** `C₀=2D` is absolute but uncomputed, since n comes from unquantified
  fundamental-lemma constants. Say "absolute, not computed; ineffective onset".
* **F5 (minor).** (a) `(p/q)=1` is unused in §9: drop it or say where it is used. (b) §9.2 writes "(s/p)=−1" but
  elsewhere uses (p/s); they are equal since p≡1 mod 4, so choose one. (c) The (22) modulus is `Q²tp^{.1}`, not
  `Qtp^{.1}`. (d) Replace "both intervals ≥p^{ζ/2}" with the actual relative error `O(M/U)`, U≥p^ζ.
* **F6 (triage).** The §0 Triage line predates §9; restate it to cover §9. My recommendation: still NULL (a statement
  about lift-debt minima at constructed levels; no ES, payment or barrier consequence). At most an optional FRONTIER §6
  one-liner: "at long receivers the unrestricted minimum debt is `k2^{−(1+o(1))L/w²}` at power-many levels".

## 5. Coverage
* **Checked:** §0 §9 paragraph and Scope; every line of §9.1–9.3; §8.1 in full, as imported; the §8.4 counting pattern
  as reused.
* **Not checked:** §§1–8 beyond §8.1 (prior reviews exist, e.g. `REVIEW_CUSP_OPUS.md`); the classical inputs themselves
  (fundamental lemma constants, GRH prime counts); numerical onset; priority.

## Appendix: replay script (python3, no deps; run `python3 toy5.py 300000000000 SEED`)
```python
import random, math, sys
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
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
def jac(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def tonelli(a,q):
    a%=q
    if a==0: return 0
    if pow(a,(q-1)//2,q)!=1: return None
    if q%4==3: return pow(a,(q+1)//4,q)
    s=0;Qq=q-1
    while Qq%2==0: Qq//=2;s+=1
    z=2
    while pow(z,(q-1)//2,q)!=q-1: z+=1
    M,c,t,R=s,pow(z,Qq,q),pow(a,Qq,q),pow(a,(Qq+1)//2,q)
    while t!=1:
        i=0;tt=t
        while tt!=1: tt=tt*tt%q;i+=1
        b=pow(c,1<<(M-i-1),q);M=i;c=b*b%q;t=t*c%q;R=R*b%q
    return R
def sqrtpp(a,q,e):
    if q==2: return [z for z in range(2**e) if (z*z-a)%(2**e)==0]
    z=tonelli(a,q)
    if z is None: return []
    m=q
    for _ in range(e-1):
        m2=m*q
        t=(((a-z*z)//m)*pow(2*z,-1,q))%q
        z=(z+t*m)%m2; m=m2
    assert (z*z-a)%m==0
    return sorted({z%m,(-z)%m})
def roots(cA,cB,k,fk):
    # z mod k with cA + cB z^2 = 0 mod k  (cA,cB units mod k)
    res=[(0,1)]
    for q,e in fk.items():
        qe=q**e
        tgt=(-cA*pow(cB,-1,qe))%qe
        rs=sqrtpp(tgt,q,e)
        new=[]
        for (z0,m0) in res:
            for z1 in rs:
                # CRT
                t=((z1-z0)*pow(m0,-1,qe))%qe
                new.append((z0+m0*t,m0*qe))
        res=new
        if not res: return []
    return [z for z,_ in res]
def divisors(primes):
    out=[1]
    for q in primes: out+= [d*q for d in out]
    return out
# setup
Dp=[3,5,7]; D=105; Cnst=2*D
p=None
while True:
    p=840*random.randrange(10**8,10**9)+1
    if isprime(p): break
ell=next(l for l in range(11,10**4) if isprime(l) and jac(p,l)==-1)
B=ell*D
def okq(q):
    return q%4==3 and jac(p,q)==1 and jac(ell,q)==-1 and all(jac(s,q)==1 for s in Dp)
def okqs(q):
    return q%4==1 and jac(p,q)==-1 and jac(ell,q)==1 and all(jac(s,q)==1 for s in Dp)
qs=[q for q in range(3,2000) if isprime(q) and q not in Dp+[ell] and okq(q)][:1]
qst=next(q for q in range(3,2000) if isprime(q) and q not in Dp+[ell] and okqs(q))
Q=qst
for q in qs: Q*=q
print("p",p,"ell",ell,"B",B,"qs",qs,"q*",qst,"Q",Q)
Bprimes=Dp+[ell]
stats=dict(levels=0,rows={1:0,2:0,3:0},excl_viol=0,C0_viol=0,recip_viol=0,rank_ok=0,rank_fail=0,g_root_viol=0,minr_eq=0,ratio_max=0)
# enumerate r with k=4Br-p, Q|k, 0<k<limit
inv=pow(4*B,-1,Q)
r0=(p*inv)%Q
rmin=p//(4*B)+1
r=rmin+((r0-rmin)%Q)
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 3*10**8
while 4*B*r-p<LIM:
    k=4*B*r-p
    if isprime(r) and r not in Bprimes and k%(Q)==0 and k>0:
        N=k//Q
        if math.gcd(N,Q*B*2)==1:
            fk=factor(k); x=B*r; assert 4*x==p+k
            stats['levels']+=1
            # all lifts
            best=None; bestr=None; bestrow=None
            allp=Bprimes+[r]
            for G in divisors(allp):
                rest=[q for q in allp if G%q]
                for d in divisors(rest):
                    e=x//(G*d)
                    row=1 if G%r==0 else (2 if d%r==0 else 3)
                    for typ,(cA,cB) in (("II",(e,d)),("I",(e,p*d))):
                        zs=roots(cA,cB,k,fk)
                        zs=[z if z>0 else k for z in zs]
                        zs=[z for z in zs if math.gcd(z,e)==1]
                        if not zs: continue
                        if (row==1 and typ=="I") or (row in(2,3) and typ=="II"):
                            stats['excl_viol']+=1
                        z=min(zs)
                        if row==3 and G%ell: stats['row3_noell']=stats.get('row3_noell',0)+1
                        if row==3 and bestr is not None: pass
                        credit=G*d
                        if best is None or z<best: best=z; bestrow=row
                        if credit%r==0 and (bestr is None or z<bestr): bestr=z
                        if row==3:
                            c=2*d*z
                            assert (1+G*c*c)%k==0
                            stats['comp_ok']=stats.get('comp_ok',0)+1
            stats['rows'][bestrow]=stats['rows'].get(bestrow,0)+1
            if best is None: r+=Q; continue
            if bestr>Cnst*best: stats['C0_viol']+=1
            if bestr==best: stats['minr_eq']+=1
            stats['ratio_max']=max(stats['ratio_max'],bestr/best)
            # reciprocity identities
            for s in Bprimes:
                if jac(s,k)!=jac(p,s): stats.setdefault('rv_sk',[]).append((s,jac(s,k),jac(p,s)))
                if jac(s,N)!=jac(p,s): stats.setdefault('rv_sN',[]).append((s,jac(s,N),jac(p,s),jac(s,Q)))
            if jac(-ell%N,N)!=1: stats.setdefault('rv_l',[]).append(1)
            # rank: find g=ell*S with -g square at all primes of N
            Np=[q for q in factor(N)]
            found=None
            for S in divisors(Dp):
                g=ell*S
                if all(jac(-g%q,q)==1 for q in Np): found=g;break
            if found:
                stats['rank_ok']+=1
                if not roots(1,found,k,fk): stats['g_root_viol']+=1
            else: stats['rank_fail']+=1
    r+=Q
print(stats)
```
