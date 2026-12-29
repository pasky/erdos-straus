# REVIEW_WILD4_OPUSD — independent hostile review of WILD4 R2 (§§8–11) at `cb492e8b4`

Reviewer: Claude Opus 5.5 (side agent z126-rwild4d), cross-lab review of Astra-authored work.
Object: `git show cb492e8b4:notes/z126/WILD4.md`; diff `9019e3b18..cb492e8b4`. The diff touches only the note. There are no new scripts or data.
Focus: R2 §§8–11, prime realization and independence of pins, Type II on/off and scope, and §0.

**Verdict: ACCEPT-WITH-FIXES.** I find no mathematical error in §§8–11. Every displayed identity in §8 was checked by hand
and by an exhaustive replay. The §10 sieve lemma and the §11 CRT/sieve construction hold up line by line, including
uniformity in the pins and the order of quantifiers. One toy instance of Theorem F with s=1 (p≈10^54–10^55)
reproduces exactly the claimed outcome: both sources fail, n has exactly one Type I completion, and a Type II completion
appears iff J=1. The required fixes are to §0 (triage class, label, wording) and to notation. **No CLAIMED proof of ES. No major flaw.**

## 1. §0 (form)

* **Triage "positive subfamily and transfer (R2)" is not a class from AGENTS §3.** Required: use **METHOD-CX** for R2.
  R2 is a constructed family that refutes the heuristic that signed carries from distinct failed windows are independent
  chances, and the heuristic that a success must use a successful window. It says nothing at a prescribed p. STATUS delta
  `none` is correct. It should go into FRONTIER §6 merged into the R1 WILD4 line, not as a new line.
* **Label.** §8 is purely elementary (I checked it; it needs no analytic input) and should be labelled so. §§9–11 use
  Bombieri–Vinogradov *directly* (§10, part 1), Jacobi reciprocity (§11 signs), the fundamental lemma and upper-bound sieve
  in fixed dimension, the divisor bound, and §5 (Maynard weights, BV, Mertens). Required: name BV and reciprocity
  explicitly in the R2 label. At present the label says only "relative also to …", which leaves them to be inherited from
  the R1 clause.
* **Result (R2) wording.**
  * "feed one and the same Type I triple": the §7 carry (17) is an algebraic identity attached to *any* prime divisor of b
    (checked; §2 below).
  * The content is that b of one Type I triple at n contains 2s negative primes q_i, the windows X_i=(p+k_i)/4 occur in no
    triple, and the carries are U_i=h_i.
  * Required: say this, and say "carries bounded by A=A(s,W₀), fixed before p→∞". As written, "bounded" can be read as
    absolute, but A=M·H₀ grows super-exponentially in s.
  * Also state in Result (not only in "R2 scope") that p is *constructed*: the markers and t are fixed first, and p is
    chosen afterwards.
* **Scope / R2 scope lines.** These are accurate: pointwise on the square-Δ branch, a supply result on constructed families,
  no claim that X itself fails, no claim of first solution. Suggested: add that only the 2s *retained* windows are claimed to
  fail. The levels k_j between them that were not retained (not prime at t) carry no claim.
* **Review line** must be updated to cite this report and the companion reports.
* The screens F1–F4 for R2 are adequate. I see no FRONTIER §4 screen that the construction trips: the "averaging over p"
  is used only to *construct* p, never to select classes for a prescribed p.

## 2. §8 (Theorem E, (12)–(17), the prime rules) — checked line by line, all correct

* **(12) and its converse.**
  * From (3): T=dc², n²/T=da², and f·dbc=pn+T.
  * Converse: v_ℓ(H²/T)≥0 casewise.
  * gcd(n,f) | p and n<p give (H,f)=(c,f)=1.
  * f(a+b)=c(4da²+1) gives e, and 4dab·f=f(pe+1).
* **(13)** follows directly from (10).
* **(14)–(16).**
  * (k,p)=1 because k≡3 mod 4, p≡1 mod 4 and k<3p. Then (k,X)=1 and (k,t)=1.
  * t | n² follows from t | X².
  * pn+kt=XN and N=4(n+t)−f hold identically.
  * The converse holds: √Δ is odd, the roots are positive, exactly one is odd and the other is divisible by 4, and
    J=gcd(f,X) gives f/J | N.
  * **J=1 ⇒ II**: uv | n holds by valuations, and f | u+v because (f,n)=1.
* **"k∤n ⇔ k∤x+y"**: n=Cx(x+y), and (k,Cx)=1.
* The statement matches [MINWIND §6](../../../notes/z115/MINWIND.md) eq. (5) (read).
* **(17).**
  * j_i=(k_ia−c)/q_i, from q_i | pa+c and p≡−k_i.
  * D_i=dcj_i<dca=n<p.
  * The carry identity reduces to k_i(f−k_i)/4−kt=(k_i−k)(4t−k_i)/4.
* **The two prime rules and "gap eight".**
  * Rule 1: k−k_i≡0 mod 4q_i, and k_i is the least residue.
  * Rule 2: v≥1, since 4t−k_i≡1 mod 4 cannot be 0, or negative and above −q_i.
  * +1 in rule 1 forces k_i=4t+1≡1 mod 4. Excluded.
  * +1 in rule 2 forces v=1 and k_i=k+4. Then 4t>k excludes −1 in rule 1, and rule 2 gives k_i=k−4. Gap 8.
  * Scope "same triple, square Δ" is stated correctly.

**Replay 1 (exhaustive).** Primes p≡1 mod 4 with 5≤p<4200, every slot n<p, every T | n² with f | pn+T:
* **9582** Type I completions (12). Each was turned into an actual triple and checked to satisfy 4/p.
* **237** have square Δ. For all of them the (14) data, (16), and f/gcd(f,X) | N were verified.
* **100** have f | N. Each gave an actual Type II triple, with p in both remaining denominators.
* **183** prime markers q | b with 0<k_i<q, k_in>T. For each, (17), (10), D_i∈(0,p) and the matching prime rule(s) were
  verified: 172 rule-1 incidences, 17 rule-2 incidences, and every marker lies in X or N.
* No failures. ~15 s, single engine, trial division (script in §6).

## 3. §10 sieve lemma — correct as stated, uniform in W

* **Part 1.**
  * There are m distinct reduced classes per ℓ∤W, because the d_j, their differences and all primes ≤2m+5 are in W, and the
    primes of C_j lie in W.
  * The remainders are handled by BV and Cauchy–Schwarz at level W·Y^{1/4}.
  * The fundamental lemma applies with s=1/(4δ) large. The density condition is uniform in W because g(ℓ)=0 on W and
    m/(ℓ−1)<1 off W.
  * The normalisation (W/φ(W))^{m+1}Y/(W log^{m+1}Y) is right: Y/φ(W) = (W/φ(W))·Y/W.
* **(19).**
  * P lies in one class mod W/(4C_j), because n₀ is a unit mod W.
  * The progression length is ≥Y^{δ/2}, since P≥Y^δ.
  * The m+1 roots −d_j, 0, −d_i are distinct off W.
  * Primes of n₀ exceed Y^δ>z, so dropping them costs nothing.
  * The remainder at level Y^{δ/4} is ≤Y^{δ/4+o(1)}, which is below the main term.
* **Charging.**
  * The identity ratio ≡ V_j^e∏Z_i^{i−e} holds.
  * With |i−e|∈{1,2} and M odd, there are ≤2^{ω(M)} classes.
  * The harmonic sum of rough Z in one class mod M, over dyadic blocks from Y^δ to Y, is O_m(1/φ(M)).
  * The other groups contribute O_m(1).
  * There are 6 choices of (e,i). Dividing by part 1 gives (18), with constants depending only on δ, η, i.e. on m.
* "Divide multiplicities": the exponents −1, 0, 1 per occurrence cover all d₁/d₂ with d₁,d₂ | V_j, including
  non-coprime pairs. This is fine.
* Minor (form): the log-saving letter B in `O_{m,W,B}` collides with B in §§1–7, and `n₀` collides with n. Rename.

## 4. §11 construction — prime realization and independence of pins (checked)

**Order of quantifiers.** The order is s, W₀ → M, P, H₀ → K₀ (levels k_i, K_c, r_c and (20)) → J_c → R → t (via §5, with
2s prime values; the cut c is fixed after t) → p (via §10).
* Each bound is chosen before the object it controls.
* R>10J_ckL² is needed *for every cut*. This is possible because there are only M−1 cuts, all fixed before t.
* The target deletion τ(tL)²2^{ω(f)}/φ(f)→0 as t→∞ uses only L, which is bounded over the cuts.
* The source deletion uses only k_i≥K₀.

**Admissibility of the t-forms 4t−k_i.**
* At primes of K_c, the classes are fine because the primes of K_c exceed P>10M+10. This matters: my first toy took k=99,
  where 3 | k, and no class for 4t was available.
* At primes of k_i, the forms are 2−k_j, which are units by (20).
* At primes ≤R, there are fewer than R classes to avoid.
* Primitivity holds because 4t₀−k_i is a unit at all primes of the modulus.

**Pairwise compatibility of the p-pins.** I checked every pair among H₀, k_i, primes of k, primes of t, f/J, J, q_i² and
the unpinned primes of k+q_i:
* t ⟂ f: gcd | k.
* t ⟂ (k+q_i): k−k_i=4h_i lies in H₀.
* f ⟂ (k+q_i): the difference is k_i, and f is a unit at k_i by (20).
* q_j ∤ k+q_i: equality would force k=k_i−k_j, which is even.
* J ⟂ everything: J is fresh.
* The overlap of f/J with the odd part of H₀ agrees: −4t≡1.
* Every V_i and G is a unit at every pinned prime. Here (20) does real work: in my second toy, 1+k₁≡0 mod a prime of k₂
  forced a fixed small factor into X₁, and no rough candidate existed.
* k_i≡3 mod 16, since 4H₀≡0 mod 32. Hence (2/k_i)=−1, and the sign chain (q_i/p)=…=(2/k_i)=−1 is correct, using
  q_i≡1 mod 4.
* "(17) with U_i=h_i": v=1, because q_i=4t−k_i.

**Sources fail.** The ratios on pq_iV_i are p^αq_i^β·(V-part). Here p≡1, q_i≡2 and V_i≡1/8 mod k_i. The trivial V-parts
give 2^e with |e|≤4, and k_i>17 excludes these. At most 9 classes are left (really 3) for (18).

**Target uniqueness, (21) and the following cases.**
* Clearing gives the bounds kL·t/R and L²t/R, both below f/J by the choice of R.
* The t-case: t≡−k/4 holds mod the whole f, since J | f as well. The sign forces e=0. The r-adic and 2-adic obstructions
  (r²∥k, r∥L, 2∥L) kill α=0 and both α=1 subcases.
* Proper divisors: a=b=1 by coprimality with kL, and e=±1.
  * α=0 gives n/t, which is ≡1 mod J (on iff J=1).
  * α=1, e=−1 gives v=kL∤L.
  * α=1, e=1 gives pn/(kt), which is (12).
* **Type II on/off is real and tied to the stated mechanism.**

**Replay 2 (toy Theorem F, s=1).** The parameters are k=275=5²·11 (r=5, L=110), k₁=131, k₂=419 (h=∓36), and
t=2670267517 prime.
* q₁=10681069937 and q₂=10681069649 are prime.
* f=10681070343, with J=19 ∥ f.
* p is pinned as in §11, except that the H₀ pins at the odd small primes are omitted and q_i is pinned to the first power.
  As exactness and roughness substitutes, p, V₁, V₂ and G are required to be prime, so every divisor ratio is trivial and
  (18) is not needed.
* Two distinct primes p were found, one for J=1 and one for J=19 (each found twice from different seeds).
* Results:
  * both sources: **0** completions;
  * J=1: completions at n = {one II (ratio 1 : n/t), one I};
  * J=19: {one I}.
  * The markers divide b, the carries are (−36, +36), and (q_i/p)=−1 is verified.
* ~17 s. Single engine, Miller–Rabin with 12 fixed bases (probable primes, not certified).

## 5. Required fixes (by location)
1. **§0 Triage:** use METHOD-CX for R2. Keep STATUS delta none. FRONTIER §6: merge into the WILD4 line.
2. **§0 Label:** split it as §8 elementary; §§9–11 PROVED rel. BV, Jacobi reciprocity, fundamental lemma/upper sieve
   (fixed dimension), divisor bound and §5; ineffective onset.
3. **§0 Result (R2):** replace "feed" with the precise statement (2s negative primes of b, failing windows X_i, carries
   U_i=h_i). Write "|U_i|≤A(s,W₀)". State that p is constructed after the markers.
4. **§0 Review:** update the line to cite the reviews of R2.
5. **Notation (§§5, 8, 10, 11):**
   * t is both §5's block parameter and the §8–11 shift;
   * M is the number of forms (§11), the modulus (§10) and M_{ij} (§4);
   * H is gcd(k,q+1) (§1) and gcd(T,n) (§8);
   * J is the split factor, J_c, and the integrals J_i;
   * A is the interval constant and ∫h²;
   * B is the log saving and the window multiplier.

   Rename at least the §10/§11 clashes.

## 6. Optional
* §9: "interval of length 8A": 4A suffices.
* §11: a one-sentence remark that (20) is *necessary* in general would help. Without "1+k_j unit mod k_i", X_j can be
  forced to have a fixed small factor (as in my second toy), and the sieve set is then empty.
* A replayable toy instance like Replay 2 could be added as EVIDENCE.

## 7. Coverage and what was not checked
* **Checked:**
  * all of §0;
  * §8, by hand and by Replay 1 (p<4200);
  * §9's statement against §11;
  * §10, by hand, at the level of standard sieve bookkeeping;
  * §11, by hand: all pins, pairwise compatibility, every case of the ratio analysis and the deletion counts;
  * one s=1 instance by Replay 2.
* **Not checked:**
  * §§1–7 and §5 (R1, reviewed in A/B), beyond their use in R2;
  * the BV/fundamental-lemma statements themselves (standard inputs);
  * any s≥2 instance;
  * a fully faithful replay of §11's H₀/W₀ pins or of rough (non-prime) V_i with the (18) deletion;
  * Lean.
* The replays are single-engine. Replay 2 uses probable primes.

## Replay scripts (run with `ulimit -v 900000; timeout 90 uv run --offline --no-project python FILE` in a `mktemp -d` dir)

Replay 1 was run as the two ranges 5..1600 and 1600..4200 by editing the `range`.
```python
from math import gcd, isqrt
def isprime(n):
    if n<2: return False
    for r in range(2,isqrt(n)+1):
        if n%r==0: return False
    return True
def divisors(n):
    ds=[]
    for i in range(1,isqrt(n)+1):
        if n%i==0: ds+= [i] if i*i==n else [i,n//i]
    return ds
stats=dict(sol=0,sq=0,E_ok=0,II=0,carry=0,rule1=0,rule2=0)
for p in range(1600,4200):
    if p%4!=1 or not isprime(p): continue
    for n in range(p//4+1,p):
        f=4*n-p
        if f<=0: continue
        for T in divisors(n*n):
            if (p*n+T)%f: continue
            stats['sol']+=1
            # build triple
            H=gcd(T,n); c=T//H; a=n//H; d=H*H//T; b=(p*n+T)//(H*f)
            assert H*H%T==0 and (p*n+T)%(H*f)==0
            x,y,z=d*a*c,d*b*c,p*d*a*b
            assert 4*x*y*z==p*(x*y+y*z+z*x) and x==n
            Dl=f*f-16*T
            if Dl<0: continue
            s=isqrt(Dl)
            if s*s!=Dl: continue
            stats['sq']+=1
            r1,r2=(f+s)//2,(f-s)//2
            k,t4=(r1,r2) if r1%2 else (r2,r1)
            assert k%2==1 and t4%4==0 and k>0 and t4>0; t=t4//4
            X=(p+k)//4; N=p+4*t
            assert (p+k)%4==0 and k%4==3 and T==k*t and n==X+t
            assert (X*X)%t==0 and (n*n)%k==0 and p*n+k*t==X*N
            J=gcd(f,X); assert N%(f//J)==0
            stats['E_ok']+=1
            if N%f==0:
                g=gcd(t,n); u=t//g; v=n//g
                assert n%(u*v)==0 and (u+v)%f==0
                Lp=p*n*(u+v)//(f*u*v); assert p*n*(u+v)%(f*u*v)==0
                y2,z2=Lp*u,Lp*v
                assert 4*n*y2*z2==p*(n*y2+y2*z2+z2*n) and y2%p==0 and z2%p==0
                stats['II']+=1
            # markers q | b prime
            for q in set(dd for dd in divisors(b) if dd>1 and isprime(dd)):
                ki=(-p)%(4*q)
                if not (0<ki<q and ki*n>T): continue
                Bi=(p+ki)//(4*q); j=(ki*a-c)
                assert j%q==0; j//=q; assert j>0
                Di=d*c*j; assert 0<Di<p and Di==(ki*n-T)//q
                Ui=Di-Bi*ki
                assert 4*q*Ui==(ki-k)*(4*t-ki)
                assert ki*f-4*T==ki*ki+4*Ui*q   # (10)
                stats['carry']+=1
                if X%q==0:
                    vv=(k-ki); assert vv%(4*q)==0 and vv>=0; assert Ui==vv//(4*q)*(ki-4*t); stats['rule1']+=1
                if N%q==0:
                    vv=4*t-ki; assert vv%q==0 and vv>0; vv//=q; assert 4*Ui==vv*(ki-k); stats['rule2']+=1
                assert X%q==0 or N%q==0
print(stats)
```

Replay 2 (`f.py`):
```python
import random, sys
from math import gcd, isqrt, prod
def mr(n):
    if n<2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%sp==0: return n==sp
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def crt(rs):
    x,m=0,1
    for r,mm in rs:
        g=gcd(m,mm); assert g==1,(m,mm)
        x=x+m*((r-x)*pow(m,-1,mm)%mm); m*=mm
    return x%m,m
k,r,L=275,5,110; k1,k2=131,419; ks=(k1,k2)
# find t
t0,mt=crt([(1,4),(2*pow(4,-1,131)%131,131),(2*pow(4,-1,419)%419,419)])
found=None
tt=t0+mt*(3*10**8//mt)
while found is None:
    tt+=mt
    if not mr(tt): continue
    if any((4*tt-x)%l==0 or (4*tt)%l==0 for l in (5,11) for x in ks): continue
    q1,q2=4*tt-k1,4*tt-k2
    if not(mr(q1) and mr(q2)): continue
    f=k+4*tt
    # small prime J exactly dividing f
    for J in range(7,2000,2):
        if mr(J) and f%J==0 and f%(J*J) and J not in (131,419) and f//J>4*10**7:
            found=(tt,J); break
t,J=found; sys.stdout.flush(); q1,q2=4*t-k1,4*t-k2; f=k+4*t
print("t",t,"q",q1,q2,"f",f,"J",J, "f fact small", [l for l in range(3,2000) if f%l==0])
qs=(q1,q2)
primorial=prod(l for l in range(3,3000) if mr(l))
def run(Jv,seed):
    rs=[(1,16),(1,131),(1,419),((-f+55)%3025,3025),((-k)%t,t),((-4*t)%q1,q1),((-4*t)%q2,q2)]
    if Jv==1: rs.append(((-4*t)%f,f))
    else: rs+= [((-4*t)%(f//Jv),f//Jv),((-k)%Jv,Jv)]
    a,W=crt(rs)
    i=random.Random(seed).randrange(10**6)
    tries=0
    while True:
        i+=1; p=a+W*i; tries+=1
        if gcd(p,primorial)!=1: continue
        n=(p+f)//4; G=n//(t*L); V=[(p+x)//(4*q) for x,q in zip(ks,qs)]
        assert n==G*t*L
        if any(gcd(v,primorial)!=1 for v in V+[G]): continue
        if mr(p) and mr(G) and all(mr(v) for v in V): return p,n,G,V,tries,W
def completions(D,pp,mod):
    # D: list of distinct primes (squarefree assumption checked by caller), count coprime pairs u<v... with uv|N, mod | u+v
    out=[]
    from itertools import product
    for ex in product((0,1,2),repeat=len(D)):
        u=prod(P for P,e in zip(D,ex) if e==1); v=prod(P for P,e in zip(D,ex) if e==2)
        if u<=v and (u+v)%mod==0: out.append((u,v))
    return out
for Jv,seed in ((1,1),(J,2),(1,3),(J,4)):
    p,n,G,V,tries,W=run(Jv,seed)
    assert p%4==1 and len({p,G,t,2,5,11})==6
    X=(p+k)//4; N=p+4*t; T=k*t
    assert (X*X)%t==0 and (n*n)%k==0 and n%k and n==X+t and (p*n+T)%f==0
    res={}
    for x,q,v in zip(ks,qs,V):
        Xi=(p+x)//4; assert Xi==q*v and len({p,q,v})==3
        res[x]=completions([p,q,v],p,x)
        assert pow(q,(p-1)//2,p)==p-1
    comp=completions([p,2,5,11,t,G],p,f)  # pn = p*2*5*11*t*G squarefree
    types=[]
    for u,v in comp:
        Lp=p*n*(u+v)//(f*u*v); y,z=Lp*u,Lp*v
        assert p*n*(u+v)%(f*u*v)==0 and 4*n*y*z==p*(n*y+y*z+z*n)
        types.append(('II' if (y%p==0 and z%p==0) else 'I', (u,v)))
    # Type I triple from (12) and markers in b
    Hh=gcd(T,n); c=T//Hh; aa=n//Hh; d=Hh*Hh//T; b=(p*n+T)//(Hh*f)
    assert all(b%q==0 for q in qs)
    U=[]
    for x,q in zip(ks,qs):
        Bi=(p+x)//(4*q); j=(x*aa-c)//q; U.append(d*c*j-Bi*x)
    print(f"J={Jv} p~1e{len(str(p))-1} tries={tries} sources={res} n-completions={types} carries={U}")
```
