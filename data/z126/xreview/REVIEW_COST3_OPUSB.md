# REVIEW_COST3_OPUSB — hostile cross-lab review of `notes/z126/COST3.md` @ 95a256832

Reviewer: Claude Opus (side agent z126-rcost3b), reviewing Astra-authored work. Internal review only; not a referee report.
Object: `git show 95a256832:notes/z126/COST3.md` (the commit c284767f2..95a256832 touches only this note: no scripts or data).
Assigned focus: §3 thin-digit planting + (6), §4 compressed-modulus BLIND extension/potential, §5 STEER transfer, §2 joint
height lemma (added at parent's request) and its use in the §6 height claims. §1 dictionary and §7 4545 control:
interfaces only.

## Verdict: **ACCEPT-WITH-FIXES** (fixes are scope and form; no mathematical error found in the reviewed sections)

Triage agreed: **BARRIER-SCOPED / METHOD-CX** → one FRONTIER §6 line; **STATUS delta: none** agreed. No claim of ES, no
CLAIMED-proof issue. Label PROVED rel. the listed inputs is acceptable for §§2–6 *conditional on* the §1/EISEN/SWITCH
dictionary interfaces (below), after F1–F3.

## 1. What was checked, line by line

**§2 Lemma (joint height ⇒ short period), both directions.** Checked every case by hand:
* II: `us=wz=abd≤p/2` (from `e≤a+b≤2ab`); small/large dichotomy for integers of height ≤L (`≤L` or `≥p/(2L)`, needs
  `p>2L`); both-small and both-large ⇒ II1 with `a,b≤D`; mixed ⇒ `k,m,b≤D`, `h(e)≤4D²`, then II3 (`4bde≤16D⁵`) or II2
  (`c≤8D²`, period `≤32D⁵`). The orientation swap (“b first”) is allowed by z78 §6 (both orders). I also checked that p
  cannot divide a or b in II (else `4abd≥2p(a+b)>p+e`), so h is evaluated on units.
* I: `bf=pa+c` (from `4abcd=p(a+b)+c`), `0<f≤p+2` (uses `c≤2b`, a≤b), `h(z)≤4h(w)`; the five cases I1/I2/I3/I4/impossible
  exhaust the possibilities and the period bounds (worst ≈`8.3·10⁴D⁵`) are `≤D^40` for D≥2. Impossible case: slopes are
  positive because a,b are large; coefficients of the cleared (3) are `≪10⁹D¹¹<D^60<p`; the constant term gives
  `4dA(0)B(0)=1`, and the linear coefficient equals `(μ/λ)A(0)+(λ/μ)B(0)≠0` since `4dcμ−1=μ/λ`, `4dcλ−1=λ/μ` and A(0),B(0)
  have the same sign. ✓.
* Use in §5: with `H₀=exp((log p)^κ)`, STEER's `H_ES(p)=f`, `log f≍(log p)^{1/(4+ε)}` and `κ<1/(4+ε)` give
  `f>H₀^40`, `p>H₀^100` eventually, so (1) holds for every tuple and every `k|d`. ✓.
* Use in §6: the label version and the integer version both use (1) only at `k=1`. The §6 derivation of the ET tuple from an
  ES triple (gcd g, `Z=abd`, `d|g`, `c=g/d`, `ce=a+b`) checked for both types, including `p∤Z/(ab)` in I and the “4>3”
  and clearing-denominator arguments. ✓.
* **Replay (EVIDENCE, sanity only):** `lemma2b.py` (Appendix C) implements the case analysis verbatim at
  `p=1000000000012421` on 98 actual ET tuples (generated from small I1/I2/I3/I4/II1/II2/II3 data) and all their `k|d`
  (745 (tuple,k) instances). It asserts the intermediate inequalities (`abd≤p/2`, `bf=pa+c`, `0<f≤p+2`, `h(z)≤4D`, the
  height dichotomies, `c≤8D²`, `b≤1000D³`), that the output atom is actually satisfied by p, and that the impossible case is
  never reached. All seven output rows occur; max `log(period)/log D = 3.00`. Coverage caveat: at this p the hypothesis
  `p>H₀^100` is *not* met for most instances, so the run tests the bookkeeping, not the size threshold.

**§3 planting.** Hand-checked: continuants `(37,26),(37,32),(7,4),(7,6)`; (5) gives K-value q and first-deleted `2x`;
evenness/positivity of the two new digits from `4x|C`, `2x≡−h (L)`, h even, L odd; all congruences `T,w≡1 (L)`,
`2·13²+32≡0 (37)`, `4xy=C` in each row; lengths give allocations (1,5),(3,3),(2,4); completions in (2) are even
automatically (a,b are continuants of odd length, hence even); symmetry exactly at w=1. Reduced classes ✓; Siegel–Walfisz
count `≫_J X/(Z²W)` ✓ (modulus polylog in X).
* **Nonsquare, independent proof.** Direct Legendre computation, not via EISEN (5): L=37: `q≡3 (4)` so
  `(−C/q)=(−1/q)=−1`. L=7: `q≡1 (8)`, `(r/q)=(−7/r)=(r/7)=(5/7)=−1`, `(s/q)=(4/7)=+1`, so `(−C/q)=−1`. Agrees with the note.
* **(6) small-cofactor elimination**: every row re-derived by hand, including the j₀,k₀ positivity in I1 (`f≠C` by parity,
  `Ce≠1`), the size step `j₀+Ck₀≥q` vs `O(C²n²)`, I2/I3/II3 parity and size, I4 `c=Cb ⇒ b(Ce−1)=qA ⇒ n=4b²t, Lt≡1 (s)`,
  II1 `b=Cc ⇒ s|n`, II2 three subcases. Unstated but trivial subcases (q dividing both a and b, or q|b in I4/II1) force
  `n≥q` or `q|c` with `c≪n`, so are excluded. The harmonic cost `O(W/Z)` of (6) is correct (`L>1` used for the least t).
* **Replay:** `plant.py` (Appendix A) reproduces both §7 examples exactly (including the tapes
  `(4,4,2,2,126,41724,3915203242)`, `(4,4,2,2,4762,1098,3918327906)` and the non-reverse partner) and 40 random instances
  (both L, J=1..3, random s,r,q,p with p≡1 (840)): checks (2) integrality/evenness, `aa′≡bb′≡1 (q)`, `HF=GH`, a diagonal
  `=±q`, symmetry exactly at w=1, the (i,j) counts, and `(−C/q)=−1`. `six.py` (Appendix B) enumerates **all** atoms of all
  seven rows (both orders, split I3 roots at q, over-generated: only the z78 coprimalities imposed) with period `qn`, `n≤48`,
  at `L=7,J=1,r=5,s=11,C=1760,q=10000000000313`: 7026 atoms, **zero** compatible with `P≡−C (q)`, consistent with (6)
  (which predicts at most II2 at n=8/n≡8 (11) and the third alternative only from n≥32, and these need `7n≡1 (4C)`-type
  congruences that fail). Caveat: this toy does not exercise the nonempty branches of (6).

**§4 extension lemma.** Checked the logic of: compression (`M_n≤N_n+N_{qn}`; q-tail Haar on ℤ_q costs `1/q^a`); (9) via
`m=qn`, the factor `2X/#q≪Z²W=W^{2B+1}`, and `#{q|m}≤log m/log X`; the smooth restriction via Rankin (10) and Cauchy
(sqrt of the moment is still ≤ the stated bound); the super-polynomial smallness of the Y-smooth part beyond `X^{1/10}`;
(11): Hölder `(Σ_{(6)}1/n)^{3/4}(Σ M_n⁴τ^{16}/n)^{1/4}` with `8^ω n/φ≤τ⁴` and Jensen in q, exponent `−B/4+O(1)` with the
O(1) independent of B (it comes from (8) only) ✓; the tail potential (12): expectation over the old history ≤ C₀×empty
bound by (7), the v-sum `(log l₀)^{O(1)}8^{ω(u)}τ(u)²/φ(u)` with constant factor 8, `Σ_b1/φ(l₀^b)≪1/l₀`, uniqueness of
the largest prime, giving `≪C₀V^{−1}W^{2B+1}(W+log V)^{O(1)}` and dyadic total `W^{2B+O(1)−D}=o(1)` with D chosen after B ✓.
Revealing step: `64w²≤1 ⇒ w≤1/8`, Markov discard 1/8, density ≤4/3 per coordinate (also at the q-tail with Haar on ℤ_q,
weights ≥ actual measures) ✓. New (7): factors 2 (initial conditioning), ≤4/3 per later coordinate, ≈q once at the pinned
prime, absorbed in the new constant; iteration only finitely (2J) many times, so non-uniform C₀ is harmless ✓. Key design
point confirmed: (6) is needed only for Y-smooth compressed n; non-smooth ones are paid by the `V^{−1}` large-prime gain.
Compactness corollary (nested nonempty closed sets; avoidance closed as complement of a union of clopens) ✓.

**§5 STEER transfer.** STEER §§3–4 use the old random path only through §2's two bullets: (a) no atom supported through Y
holds, (b) (3) for one prescription and for the compatible lcm of two. With R_q=8 these are exactly a.s.-avoidance and (7);
the pins (first digits at fixed q≤Q, eventually `<B₀<Y₀`) and 840 are digits of the chosen path, hence of the fibre, so
no forced atom is created; f, r, `p≡−1 (f)` are disjoint from all coordinates; implied constants depend on the fixed C₀,
absorbed into the clean-scale choice. The ★ witness formula `p=4·((p+1)/f)·((f+1)/4)−1−(p+1)/f` verified
(II2 with a=c=1, `b=(p+1)/f`, `e=b+1`). I did **not** re-audit STEER's own internals (local lemma, digit energy,
log-free density); they are inputs with their own review.

**§6 height claims.** Label version: `H_{i+1}≤2H_i²`, start ≤3R/2, so ≥`(κ−α)log₂log p−O(1)` layers ✓. Integer version:
checked the polynomial-representation induction (13): floor via pseudo-division with dominance and a constant-term
adjustment; gcd as `|G(p)|g₀/d` with `g₀|D` (resultant identity `PU+SV=D`); normalized Bézout via integral kernel
`ℤ(V/g₀,−U/g₀)` and multiplier reduced mod D; depth j gives `n≤e^{O(j)}`, `M≤e^{O(j²)}log R`, so `j≤c√(log log p)` keeps
`M=o((log p)^κ)` and the constant-coefficient mod-p height `≤e^M` contradicts (1) ✓. Preprocessing (run lengths of height
`≤32R²`, conjugation by H, ≤11 ceiling-division steps by the continuant inequality) ✓ in outline.

**Interfaces not checked (other reviewers / sources):** §1 claims that (2) exactly parametrizes winding-three based
returns with these allocations, the no-internal-portal/retiming claim, the turn-height bound `≤2q`; EISEN (5),(7) and SWITCH
§2 identifications of (a,b) with exterior A powers / opposite axis starts (used in Theorem item 2's reading of (1) and in the
§6 label version); “there is a winding-one return” from ★; §7 4545 control (I only ran the embedded snippet: passes).

## 2. Challenges (debate)

1. **What item 3 really obstructs.** The depth bound holds verbatim for the pool `{p} ∪ {integers ≤R^C}` alone; the planted
   threes enter only because their whole data is O(1)-depth from that pool. The mechanism is that factor-free gates map
   low-height polynomials in p to low-height polynomials in p, so **medium** integers (`e^M<|x|<p/e^{2M}`) are never
   produced; f is such an integer. But the actual payment at these primes is the ★ witness, which needs **one divisor of
   p+1** (f|p+1): a single divisor/factoring oracle call on a depth-0 register breaks item 3 at depth O(1). The note's
   “does not give all divisors of variable integers … dissection of a growing integer into factors” is correct but too
   buried; a reader may take “requires depth Ω(√log log p)” as an obstruction to descent in general. (F2.)
2. **Is the joint statement more than the sum of its parts?** Yes, mildly: the novelty is that the threes at fixed diagonals
   survive STEER's hardness (§4's thin-digit extension is genuinely needed because a single residue at q has measure
   `1/φ(q)`, far below BLIND/STEER's admissible density). The consequences in item 3 and §6, however, are essentially
   automatic from item 2 plus “threes at bounded diagonal have low-height data”. The Result line should foreground item
   1+2 jointly and present item 3 as a corollary.
3. **“Bounded-height family”** (Result line) is inaccurate: the pool is turn height `≤exp((log p)^α)`, superpolylogarithmic.
4. The Ω(√log log p) integer bound is far from the label bound `(κ−α)log₂log p`; the loss is from the resultant heights in
   gcd/Bézout. Not an error; worth one sentence that no attempt at optimality is made.
5. (6) third alternative is very lossy (the true condition is `7t≡1 (C)`-type); harmless, but the replay shows the toy is
   vacuous at small n — one nonvacuous constructed example per branch would be a better hostile check (optional).

## 3. Required fixes (by location)

* **F1 (§0 Label).** Add the inputs actually used but not listed: MINWIND §1 (§1 portal argument), z123 COST (4)
  (endpoint coordinates in (2)), Dirichlet (EISEN (5) nonsquare step and the CRT corollary in §5), Bertrand (via STEER).
  Change `Review: none` to the cross-review files once filed; until then mark “cross-review owed”.
* **F2 (§0 Result, Theorem item 3, §6 last paragraph).** State explicitly: (i) item 3 holds already with pool
  `{p}∪[−R^C,R^C]`; (ii) the obstruction is against factor-free gates; adding one divisor-of-a-register gate (e.g. a divisor
  of p+1) yields the ★ payment at depth O(1). Replace “bounded-height family” by “turn height ≤exp((log p)^α)”.
* **F3 (§3 nonsquare).** Either replace the EISEN (5)+Dirichlet route by the two-line Legendre computation above or add it
  as the primary proof (it removes a dependency on the §1 winding claim for this step).
* **F4 (§4 wording, non-mathematical).** “Draw the entire old profile through Y using (7)” → “draw the old law's marginal on
  primes ≤Y (independent of q); its prescription probabilities obey (7)”. In (12) say that at the q-tail the weights
  `8/φ(q^j)` dominate Haar measure `1/q^j` on ℤ_q, so the 1/8 factor and `w≤1/8` still hold.
* **F5 (§3 (6)).** Add the one-line exclusion of the subcases `q|a` and `q|b` simultaneously, and `q|b` in I4/II1
  (forces `n≥q` or `q|c` with `c≪n`).
* **Recommended (not required):** commit a replay script for the planting (Appendix A suffices) and note that the §7 L=7
  example p=1538093 is not ≡1 (840) (it is labelled illustrative, fine).

## 4. Replay commands (all run in `mktemp -d` scratch; each <2 s, <60 MB, one process)

    (ulimit -v 2000000; timeout 90  uv run --offline --no-project --with sympy python -B plant.py)   # A: ok, 40 random
    (ulimit -v 2000000; timeout 120 uv run --offline --no-project --with sympy python -B six.py)     # B: compatible: []
    (ulimit -v 2000000; timeout 90  uv run --offline --no-project --with sympy python -B lemma2b.py) # C: all 7 rows
    # plus the note's own §7 4545 snippet: passes.


## Appendix A — `plant.py`

```python
import random
from sympy import isprime, nextprime, legendre_symbol as leg
def K(z):
    a,b=0,1
    for w in z: a,b=b,w*b-a
    return b
def mat(z):
    M=[[1,0],[0,1]]
    for i,w in enumerate(z):
        assert w%2==0 and w>0
        t=w//2
        E=[[1,0],[2*t,1]] if i%2==0 else [[1,-2*t],[0,1]]
        M=[[M[0][0]*E[0][0]+M[0][1]*E[1][0],M[0][0]*E[0][1]+M[0][1]*E[1][1]],
           [M[1][0]*E[0][0]+M[1][1]*E[1][0],M[1][0]*E[0][1]+M[1][1]*E[1][1]]]
    return M
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
U=(2,2,4,4);V=(2,2,2,2,2,2,4,2);Sl=(2,4);W0=(2,2,2,2,2,2)
for M,Lh in [(U,(37,26)),(V,(37,32)),(Sl,(7,4)),(W0,(7,6))]:
    assert (K(M),K(M[1:]))==Lh
def D(M,x,q,L,h):
    assert (q+L)%(2*x)==0 and (2*x+h)%L==0
    return ((q+L)//(2*x),(2*x+h)//L)+tuple(M)
def pair(Xl,Yl,p,q):
    X=tuple(reversed(Xl)); Y=tuple(Yl)
    assert K(X)==q==K(Y) and len(X)%2==0 and len(Y)%2==0 and len(X)+len(Y)==12
    a,b=K(X[1:]),K(Y[1:]); a1,b1=K(X[:-1]),K(Y[:-1])
    assert (a*a1)%q==1 and (b*b1)%q==1
    assert (p*a+b)%q==0
    cF=(p*b1+a1)//q; assert (p*b1+a1)%q==0
    cG=(p*a+b)//q
    F=X+(cF,); G=(cG,)+Y
    MF,MG=mat(F),mat(G); H=[[0,1],[p,0]]
    assert mul(H,MF)==mul(MG,H), (MF,MG)
    nB=(len(X)//2, len(Y)//2)
    return F,G,MF,nB
def run(L,J,s,q,p,r=None):
    out=[]
    if L==37:
        T=38**J; C=4*(s*T)**2
        assert s%37==37-13
    else:
        T=8**J; C=4*r*s*T; assert s%7==4 and r%7==5
    assert (q+L)%C==0 and (p+C)%q==0 and isprime(q) and isprime(s)
    assert leg((-C)%q,q)==-1
    if L==37:
        pr=[(((q+1)//2,2), D(V,(s*T)**2,q,37,32),'15')]
        for i in range(J+1):
            w=38**i
            pr.append((D(U,s*T*w,q,37,26),D(U,s*T//w,q,37,26),'33s' if i==0 else '33a'))
    else:
        pr=[]
        for i in range(J+1):
            w=8**i
            pr.append((D(Sl,r*w,q,7,4),D(W0,s*T//w,q,7,6),'24'))
    for Xl,Yl,tag in pr:
        F,G,MF,nB=pair(Xl,Yl,p,q)
        sym = (G==tuple(reversed(F)))
        assert (tag=='33s')==sym or tag!='33s' and not sym
        assert abs(MF[1][1])==q or abs(MF[0][0])==q, MF
        out.append((tag,nB,sym,F if tag.startswith('33') else None))
    return out
# §7 examples
o=run(37,1,61,193432427,14485939529); print(o)
print(run(7,1,11,73561,1538093,r=19))
# random instances
random.seed(1)
cnt=0
for trial in range(40):
    L=random.choice([7,37]); J=random.randint(1,3)
    if L==37:
        s=random.choice([x for x in range(24,3000,37) if isprime(x)]); C=4*(s*38**J)**2; r=None
    else:
        s=random.choice([x for x in range(4,500,7) if isprime(x)]); r=random.choice([x for x in range(5,500,7) if isprime(x) and x!=s]); C=4*r*s*8**J
    k=random.randint(1,10**6)
    while not isprime(k*C-L): k+=1
    q=k*C-L
    m=random.randint(10**3,10**6)
    while not (isprime(m*q-C) and (m*q-C)%840==1): m+=1
    p=m*q-C
    run(L,J,s,q,p,r); cnt+=1
print("random ok",cnt)
```

## Appendix B — `six.py`

```python
# Brute-force replay of COST3 (6) at toy scale: L=7,J=1,r=5,s=11,C=1760.
from sympy import isprime, divisors, sqrt_mod
from math import gcd
L,r,s,T=7,5,11,8; C=4*r*s*T
k=10**13//C
while not isprime(k*C-L): k+=1
q=k*C-L; print("q",q,"C",C)
target=(-C)%q
NMAX=48
def in6(n):
    if n%s==0: return 's|n'
    if (L*n-1)%s==0: return 'Ln=1'
    for b in range(1,int((n/4)**.5)+2):
        if n%(4*b*b)==0 and (L*(n//(4*b*b))-1)%s==0: return 'n=4b2t'
    return None
hits=[];counts={}
def rec(row,n,res):
    counts[row]=counts.get(row,0)+1
    if res%q==target:
        hits.append((row,n,in6(n)))
for n in range(1,NMAX+1):
    m=q*n
    # rows with m=4h
    if m%4==0:
        h=m//4
        for a in divisors(h):
            d=h//a
            # I1: P=-f mod 4ad, f|4a^2d+1
            for f in divisors(4*a*a*d+1):
                rec('I1',n,(-f)%m)
            # I4, II1: 4ab=m (a,b both orders: symmetric)
            b=d
            for e in divisors(a+b):
                if gcd(e,m)!=1: continue
                rec('I4',n,(-pow(e,-1,m))%m)
                rec('II1',n,(-e)%m)
        # triples 4xyz=m: I2 (a,c,f), I3 (c,d,f), II3 (a,d,e)
        for x in divisors(h):
            for y in divisors(h//x):
                z=h//x//y
                # I2: a=x,c=y,f=z; P=-f mod 4ac, aP=-c mod f, (4ac,f)=1
                a,c,f=x,y,z
                if gcd(4*a*c,f)==1:
                    mod1=4*a*c; r1=(-f)%mod1
                    r2=(-c*pow(a,-1,f))%f if f>1 else 0
                    # residue mod q only needed: q divides exactly one of mod1,f
                    rq = r1%q if mod1%q==0 else r2%q
                    if mod1%q==0 or f%q==0: rec('I2',n,rq)
                # I3: c=x,d=y,f=z; P=-f mod 4cd, P^2=-4c^2d mod f
                c,d,f=x,y,z
                if gcd(4*c*d,f)==1:
                    if (4*c*d)%q==0: rec('I3',n,(-f)%q)
                    elif f%q==0:
                        for rt in sqrt_mod((-4*c*c*d)%q,q,all_roots=True) or []:
                            rec('I3',n,rt)
                # II3: a=x,d=y,e=z; P=-4a^2d-e mod 4ade, (4ad,e)=1
                a,d,e=x,y,z
                if gcd(4*a*d,e)==1: rec('II3',n,(-4*a*a*d-e)%m)
    # II2: 4acd-1=m
    if (m+1)%4==0:
        h=(m+1)//4
        for a in divisors(h):
            for c in divisors(h//a):
                d=h//a//c
                rec('II2',n,(-4*a*a*d)%m)
print("atoms enumerated per row",counts)
print("compatible:",hits)
assert all(x[2] for x in hits)
```

## Appendix C — `lemma2b.py`

```python
# Exercise COST3 §2 Lemma case analysis on actual ET tuples at a large prime.
from sympy import nextprime, divisors
from math import gcd
p=nextprime(10**15+12345)
def h(x):
    x%=p
    if x==0: return 1
    u,v=(p,0),(x,1)
    def n2(w): return w[0]*w[0]+w[1]*w[1]
    while True:
        if n2(u)<n2(v): u,v=v,u
        m=round((u[0]*v[0]+u[1]*v[1])/n2(v))
        if m==0: break
        u=(u[0]-m*v[0],u[1]-m*v[1])
    best=None
    for i in range(-3,4):
        for j in range(-3,4):
            A=i*u[0]+j*v[0]; B=i*u[1]+j*v[1]
            if B==0: continue
            if B<0: A,B=-A,-B
            if (A-x*B)%p: continue
            val=max(abs(A),B); best=val if best is None else min(best,val)
    return best
def atom_ok(row,P,a,b,c,d,e,f=None):
    if row=='I1': m=4*a*d; return (4*a*a*d+1)%f==0 and (P+f)%m==0, m
    if row=='I2': return (P+f)%(4*a*c)==0 and (a*P+c)%f==0, 4*a*c*f
    if row=='I3': return (P+f)%(4*c*d)==0 and (P*P+4*c*c*d)%f==0, 4*c*d*f
    if row=='I4': return (P*e+1)%(4*a*b)==0 and (a+b)%e==0, 4*a*b
    if row=='II1': return (P+e)%(4*a*b)==0 and (a+b)%e==0, 4*a*b
    if row=='II2': m=4*a*c*d-1; return (P+4*a*a*d)%m==0, m
    if row=='II3': m=4*a*d*e; return (P+4*a*a*d+e)%m==0, m
def lemma(T,a,b,c,d,e,k):
    m=d//k; u,w,s,z=k*a,k*b,m*b,m*a; D=max(h(u),h(w),2)
    small=lambda x,H: x<=H
    if T=='II':
        assert u*s==w*z==a*b*d<=p//2
        if u<=D and w<=D: r=('II1',a,b,c,d,e)
        elif u>=p/(2*D) and w>=p/(2*D): r=('II1',a,b,c,d,e)
        else:
            if w>=p/(2*D): a,b,u,w=b,a,w,u
            assert u>=p/(2*D) and w<=D and k<=D and m<=D and b<=D
            assert h(4*u*s-p)<=4*D*D
            r=('II3',b,a,c,d,e) if e<=4*D*D else ('II2',b,a,c,d,e)
            if r[0]=='II2': assert c<=8*D*D
        ok,per=atom_ok(r[0],p,*r[1:]); assert ok
        return r[0],per,D
    if a>b: a,b=b,a; u,w,s,z=k*a,k*b,m*b,m*a
    f=4*a*c*d-p; assert b*f==p*a+c and 0<f<=p+2 and h(z)<=4*D
    us,zs=u<=4*D,z<=4*D
    assert us or u>=p/(8*D); assert zs or z>=p/(8*D)
    if us and zs: row='I1'
    else:
        assert h(f)<=96*D*D
        if f<=96*D*D: row='I2' if (us or zs) else 'I3'
        else:
            assert f>=p/(192*D*D)
            assert us or zs, "impossible case reached"
            row='I4'; assert b<=1000*D**3
    ok,per=atom_ok(row,p,a,b,c,d,e,f); assert ok,(row,a,b,c,d,e,f)
    return row,per,D
tuples=set()
R=40
for a in range(1,R):
  for b in range(1,R):
    for e in divisors(a+b):
      c=(a+b)//e
      if (p+e)%(4*a*b)==0: tuples.add(('II',a,b,c,(p+e)//(4*a*b),e))
      if (p*e+1)%(4*a*b)==0: tuples.add(('I',a,b,c,(p*e+1)//(4*a*b),e))
for a in range(1,R):
  for c in range(1,R):
    for d in range(1,R):
      f=4*a*c*d-1
      if (p+4*a*a*d)%f==0:
        e=(p+4*a*a*d)//f; b=c*e-a
        if b>0: tuples.add(('II',a,b,c,d,e))
for a in range(1,R):
  for d in range(1,R):
    for f in divisors(4*a*a*d+1):
      if (p+f)%(4*a*d)==0:
        c=(p+f)//(4*a*d); e=(4*a*a*d+1)//f; b=c*e-a
        if b>0 and (4*a*b*d-p*e-1)==0: tuples.add(('I',a,b,c,d,e))

for a in range(1,R):
  for d in range(1,R):
    for e in range(1,4*R):
      if gcd(4*a*d,e)==1 and (p+4*a*a*d+e)%(4*a*d*e)==0:
        c=(p+4*a*a*d+e)//(4*a*d*e); b=c*e-a
        if b>0: tuples.add(('II',a,b,c,d,e))
for c in range(1,R):
  for d in range(1,R):
    for f in range(1,8*R):
      if gcd(4*c*d,f)==1 and (p+f)%(4*c*d)==0 and (p*p+4*c*c*d)%f==0:
        a=(p+f)//(4*c*d)
        if (4*a*a*d+1)%f==0:
          e=(4*a*a*d+1)//f; b=c*e-a
          if b>0: tuples.add(('I',a,b,c,d,e))
from collections import Counter
cnt=Counter(); worst=0
for t in tuples:
    T,a,b,c,d,e=t
    assert c*e==a+b and (4*a*b*d==p*e+1 if T=='I' else 4*a*b*d==p+e)
    for k in divisors(d):
        row,per,D=lemma(T,a,b,c,d,e,k)
        if D**100<p**2: pass
        cnt[(T,row)]+=1; worst=max(worst, __import__('math').log(per)/__import__('math').log(D))
print(p,len(tuples),dict(cnt),"max log(period)/log(D)=%.2f"%worst)
```
