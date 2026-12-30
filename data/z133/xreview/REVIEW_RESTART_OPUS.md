# Hostile cross-lab review: RESTART (z133) at `5928746c6`

Reviewer: Claude Opus (side agent z133-rrestart), independent of the Astra author.
Object: `git show 5928746c6:notes/z133/RESTART.md` (the lane commit adds only this note; no scripts or data).
Interfaces read: HOP §§1–2, §6 at `05aa09888`; STABLE §§1–4, 8–9 (and §§10–12 skimmed) at `dab8415db`; CHARGE §3.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** agreed (a whole-transfer construction, no ES consequence). No CLAIMED proof, no major flaw.
The reset arithmetic, the guard, the chain congruences, the inverse-multiplicity bookkeeping, the hand-off to STABLE's
viable set and the polylogarithmic last move all check out, by hand and on toy replays. The fixes concern wording,
inputs and one ambiguous parameter identification (F4) that matters for the STABLE hand-off.

## 1. What I checked line by line (by hand)

**Interface (§1).** I rederived `kh=v+αdy²` and the identity `4/p=1/x+1/(phGd)+αy²/(pGvh)` from `k|T+4Gu²`,
`4x≡p (k)` and `(k,x)=1`. Both types are fine. The full-credit II reading (`v=1, G=x/d`) is consistent with HOP (1) and STABLE (3).

**Reset level (§2).** All of the following hold:
* `p+k(c)=Q(m+c²)/j`, so `x=QW`, `W=(m+c²)/(16l)`, and W is integral because k is integral and `≡3 mod 4`.
* `Qm=4pl+1≡Q mod Q²`, so `m≡1 (Q)`. Also `m≡1 (3)` (using `p≡l≡1, Q≡2 mod 3`), m is odd, and `χ_p(m)=χ_p(Q)=(p/Q)=−1`.
* `(−Q/l)=(l/Q)=(−1/Q)(p/Q)=1`, since `Q≡3 (4)` and `l≡−(4p)⁻¹ (Q)`. Also `(−Q/f)=1` (`f≡1 (8)`, `(Q/f)=1`).
* `k≡(1+Q)/4·l⁻¹≡−p+4Q≡3 (8)`, using `c≡1 (32)` and `Q≡3 (8)`. Hence x is odd, and `k≡−p (Q)`.
* W is a unit at l (one bad lift mod l²), at f (`f|k`), at Q (`Q|c`, `m≡1`), and at `ℓ₀` and the bank primes (`ℓ₀∤m`, `(B₀,m)=1`).
* The case `4c≡1 mod l` is impossible because `0<Q+16<l`.
* The third term `c²/(pWj)` is not a unit fraction because `Q|c` and `Q∤pWj`.

**Guard (§2).**
* W is X^ξ-rough, so `dv|Q`, i.e. `(d,v)∈{(1,1),(Q,1),(1,Q)}`.
* Type I fails at f: `−p≡vd·(dz)⁻²`, but `(−p/f)=−1` and `(vd/f)=1`. The case `f|z` forces `f|v`, which is impossible.
* In II the slope identity is correct. `a′=vj` gives `z∈{c,Qc}` or a non-square.
* Otherwise `|z/c−√σ|≤|κ|/(c²√σ)` with `|κ|≤Q+2` and `σ≥1/j`. Fractions with denominators ≤2X are `1/(4X²)`-spaced, and distinct c give distinct values.
* This gives `O(j)` tests times `O(Q√j)` bad c, i.e. `L^{O(1)}` in total, independent of history.
* There is no 2-adic tie of the STABLE §5 kind (`(2Q,2)`), because x is odd. This is a real difference from STABLE's B=2^eQ guard, and it is correct here.

**Tall chain (§3).**
* (6) gives `4Qz|p+q_i`, `b_i≡s (q_{i−1})`, `q_i≡3 (4)`, and `(−Q/q_i)=(q_i/Q)=(−p/Q)=1`.
* The lift at `q_{i−1}` has `G=x/Q`, `d=(Qb_i,Q)=Q`, `v=1`, and credit `x_{q_{i−1}}=Qz_{i−1}b_{i−1}`, which contains the old debt. So every move is whole.
* The class is reduced: one forbidden z-class per prime of `q_{i−1}`.
* Modulus `≤T_i^{.30}L^{O(1)}`. This uses `T_{i−1}=T_i^{1/4}`; for `i=1` it uses `q₀=L^{O(1)}≪T₁`.
* (7): `(Z_i/L)·T_i/(QZ_iq_{i−1}L)`. Inverse cost `O(L²)`.
* Per step `N_i≥N_{i−1}T_i/(T_{i−1}L^{24+O(1)})`, so `exp(−O(rw))=exp(−O(w²))` with `r≲w/log4`, which is also the T₁≥L^C limit.
* The HOP step `H→b₁` at `q₀` uses `d₀|P|x_{q₀}`, `H|x_{q₀}=PH` and `q₀|1+d₀b₁²`.
* Strictness: `Z₁≥L^{.05C}≫P`, `Z_i` increases, and `Z_r=X^{.00005}≪U`.

**§4 bridge.**
* `W≡(m+v₀²)/(4j) (q)` and `E≡W/s`, so `b_*≡s` and `q|1+Qb_*²`.
* `E|W⊂QW=x(c)`, so the move is whole. The incoming debt `b_*` divides the full new credit, and there is no need for QE to divide anything earlier.
* E-supply: the twisted progression main term is `U/(q log U)` against `√U L²`, which works because `U/q=X^{.009}`.
* Multiplicity: c determines E (O(L)), and E then determines q (O(L)).

**§5 hand-off to STABLE.**
* The state shape `(k′,c,V)` with `c=B₀n` and n, V, k′ rough is exactly STABLE (2)/(4) at i=0 with `b₀=c`. STABLE's negative letter is ℓ₀, and RESTART's Q is an ordinary bank prime in `(L²⁰,2L²⁰]`, which is allowed. STABLE puts no sign condition on those primes.
* Width: `log H′/L≈.011a`, so `e′≈.989a`, `η′≥.88η`, and `D′,A′≤p^{.5η}≤p^{η′}`.
* Main term against error: `p^{−η²−.5η}≫p^{−15.8η}`.
* §8.2 parameters at `(a,e′)`: λ≈19, d≈41, m=21≥11. This is the same (a_i,e_i)-type pair that STABLE handles at stages i>0.
* Sieve densities: ≤5/t generically (n: 0 and two W-roots; V: 0 and the k′-class). At t=5 the exact density is 19/25<1. At 3 there is no W-root (`m≡1`). At B₀ primes the density is `2/t−1/t²`. At 2, f, l only V-classes are lost.
* Error sum: `p^{.75η}·Xp^{−15.8η}`, which is negligible.
* Summation over (q,v₀,E): `N_r·K₀/(B₀N·2T_r·L⁶)/L²=(K₀/B₀)exp(−O(w²))`.
* STABLE's deletion `U₀≤exp(−.5L^{.1})` is normalised by the whole stage-0 space `K₀/B₀`. It is still negligible against `exp(−O(w²))`, because the RESTART states are a subset.
* There are `≤2^{1/ξ₀}` states per k′.
* Level sizes: `k′≤2Xp^{−η²}<k(c)^{.51}`, and `k′>q_r≈p^{.00005}`.

**§6 polylog end.**
* `M≤X^{.014}` for large A. `4c−1` is a unit mod M. `a′` lies in one unit class mod 4M, with a sign twist ramified at p.
* W is rough by a dimension-2 sieve over primes with GRH errors `X^{.55+o(1)}`. W is a unit at g, at S (`(16m+1,S)=1`, `c≡1/4`) and at 3.
* `S≤L^{.2+o(1)}`.
* CRT-cosine Fourier bound: I rederived the idempotent formula. `E cos²≤1/2`, so the mean is `≤exp(−.346J(1−o(1)))≤exp(−.33J)`. Markov plus the union over `i≤e^{.03J}` and `D≤e^{.001J}` gives `e^{−.199J}`. This is negligible against the `(Aw)^{−2}` sieve loss, because `w/log w≫log w`.
* Erdős–Turán and the arc length `≍e^{−.001J}/D≫e^{−.03J}` give the required y.
* The last move: K is integral (`4c≡1 (n)`, `y²≡−4pg`), `K≡3 (4)`, `x_K=cV`, `nV=p+(c/g)y²`, `(V,y)=1`, credit exactly c, debt y.
* CHARGE §3 applies with `t=n`, `R=c²y²/g`, `U=(c/g)y`, `D=c/g`, `W=y`. Both left sides of (2) are polylogarithmic.

**§7.** `c²|W` forces `c²|m`, which is impossible because `Q|c` and `m≡1 (Q)`. Correct.

## 2. Independent replays (toy scale; asserts all passed)

Scratch: `mktemp -d` → `/tmp/rrestart.U4pshO`, uv + sympy offline, `ulimit -v 2e6`, each run under 45 s, one process.
* `toy.py` (p≈1e17, hard class, Q=11, f=113, l=12433). The checks were:
  * the (3) congruences: `m≡1 (Q)`, `m≡1 (3)`, m odd, `χ_p(m)=−1`, `(−Q/l)=(−Q/f)=1`;
  * the (4)–(5) progression: k integral, `k≡−p+4Q (8)`, `x=QW`, W odd and a unit at f and Q, `k≡−p (Q)`;
  * the original lift congruence for `G=x/Q, u=Qc`.

  For 77 values of c, a brute-force guarded minimum (both types, `dv|Q`, all root classes) equalled c in 77/77 cases.
  In one case the brute-force **unrestricted** minimum also equalled c. That is more than claimed; at toy scale W happened to be rough enough.
* `toy2.py` seeds 3 and 5 (p≈1e50). The checks were:
  * the chain step (6) from `q₀≡−p (4Q)`: `q₀|1+Qb₁²`, `Q|x_{q₀}`, `(−Q/q₁)=1`;
  * the §4 bridge at `q=q₁` with prime E as in (9) and c as in (4)+(10): five c per seed with `E|W`, `b_*=W/E≡s (q)`, `q|1+Qb_*²`, `b_*|x(c)`, `b₁>b_*>c`.
* `toy2.py` §6 at p≈1e17, g=53, `Qg`-free toy c (S omitted), 6 cases:
  * K is integral and `≡3 (4)`, `x_K=cV`, `(V,y)=1`, exact credit c and debt y;
  * the brute-force unrestricted minimum at K equalled y in all 6 cases, with minimizer `G=g, d=c/g`, even though CHARGE (2) fails at toy size.

**Not checked:**
* any asymptotic-scale computation;
* the STABLE §8 Vinogradov/mean-value estimate (reused as an input), and STABLE's §4/§9 backward recursion beyond the interface;
* the HOP §2 sieve and rank deletion;
* the GRH/Ankeny inputs;
* the fundamental-lemma constants;
* the §6 Fourier/Markov step (hand only; no numeric test with S);
* the optional STABLE §§10–12 variant (only that its stated hypotheses are cited);
* priority.

## 3. Challenges considered and resolved

* *Is c a STABLE state?* Only if the RESTART roughness exponent equals STABLE's `ρ₀`. See F4.
* *Does STABLE's composite-modulus progression need q prime or rough?* No. §§2 and 8 use only the length and `(q,A)=1`. The small primes 2, f, l of H′ are excluded from the n-sieve and handled as V-classes.
* *Deletion normalisation.* STABLE's `U₀` is relative to the full space, and our population is `exp(−O(w²))` of it. This is fine only because `exp(−.5L^{.1})≪exp(−O(w²))`. It should be said explicitly (F6).
* *Uniformity in growing r.* C is fixed before r, and `r≲w/log4` is exactly the `T₁≥L^C` cap. The per-step losses are absolute.
* *Could q_i hit l, f, Q, E?* No: `q_i≡−p≢0 (Q)`, and sizes separate the rest (polylog: A large).

## 4. Required fixes (by location)

* **F1 §0 Triage.** "(prescribed-prime partial transfer)" is copied from HOP, but every move here is **whole**. Use e.g. "NULL (prescribed whole-transfer chain through a guarded reset)".
* **F2 §0 Label.** List the GRH least-nonresidue bound (`ℓ₀≪L²`, used in §2 and §5) and the STABLE §8 mean-value/van der Corput inputs explicitly, rather than only via "applicable inputs". Note that STABLE §§1–4 and 8–9 were reviewed at earlier pins (C at `85b81ec76`; E and F at `88a5d4474`), and that `dab8415db` itself was not re-audited.
* **F3 links.** At `5928746c6` the files `notes/z133/HOP.md` and `notes/z133/STABLE.md` are absent from the tree, so the links dangle. Add "(links resolve on integration)", as HOP does, or cite the pinned paths.
* **F4 §5 `ξ₀=η/s₀′`.** State that `s₀′` *is* STABLE's s, enlarged once for all of STABLE, so that `ξ₀=ρ₀`. If `s₀′>s` were a separate constant, states rough only to `p^{ξ₀}<p^{ρ₀}` would not be STABLE states, and the viability transfer would fail as written.
* **F5 §4 (9).** The reason given ("m odd nonsquare") is not the operative one. `(−m/·)` is never principal (−m<0), and its conductor divides 4m. Since q∤m, no character mod q cancels it. Wording only.
* **F6 §5.** Add the one-line comparison `U₀·K₀/B₀≤exp(−.5L^{.1})K₀/B₀=o((13))`, since `U₀` is normalised by the whole stage-0 space and not by the RESTART subpopulation.
* **F7 §1/§6 "label".** Define "complementary label" as `n=4c−1`, as in HOP §6. Then "coprime to that label" matches §6's `(D,S)=1` plus `D<a′`.
* **F8 §2 guard (optional).** Write out the test count `O(j)` and the total `O(j^{3/2}Q)` explicitly.

None of these changes the scope, the label class or the triage.

## Appendix: replay scripts (scratch copies)

`toy.py`:
```python
import random, sys
from math import gcd
from sympy import isprime, nextprime, legendre_symbol as leg, factorint, divisors
from sympy.ntheory import sqrt_mod
from sympy.ntheory.modular import crt
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
HARD={1,121,169,289,361,529}
def hardprime(lo):
    p=lo-lo%840+random.randrange(10**6)*840+random.choice(sorted(HARD))
    while not (isprime(p) and p%840 in HARD and leg(p%11,11)==-1): p+=840
    return p
def mindebt(p,k,guardQ=None):
    # brute force min debt at direct level k over both types; if guardQ, restrict dv | guardQ
    assert k%4==3 and 0<k<p; x=(p+k)//4; assert (p+k)%4==0 and gcd(k,x)==1
    best=None; arg=None
    pairs=[(d,v) for d,v in ((1,1),(guardQ,1),(1,guardQ)) if x%(d*v)==0] if guardQ else [(d,x//(G*d)) for G in divisors(x) for d in divisors(x//G)]
    for d,v in pairs:
            G=x//(d*v)
            for T in (1,p):
                a=(-T*pow(4*G*d*d,-1,k))%k
                rts=sqrt_mod(a,k,all_roots=True) or []
                for y in sorted(rts):
                    if y==0: continue
                    if gcd(y,v)==1:
                        assert (T+4*G*(d*y)**2)%k==0 and gcd(d*y,x//G)==d
                        if best is None or y<best: best=y; arg=(T==p and 'II' or 'I',G,d,v)
                        break
    return best,arg
p=hardprime(10**17)
L0=next(t for t in range(3,10**4) if isprime(t) and leg(p%t,t)==-1)
Q=next(q for q in range(11,10**5,24) if isprime(q) and leg(p%q,q)==-1)
f=next(q for q in range(17,10**6,8) if isprime(q) and leg(p%q,q)==-1 and leg(Q%q,q)==1)
# l: l=1 mod3, 4pl = Q-1 mod Q^2, l = ((1+Q)/4)(-p+4Q)^-1 mod 8
r1=((Q-1)*pow(4*p,-1,Q*Q))%(Q*Q); r8=(((1+Q)//4)*pow((-p+4*Q)%8,-1,8))%8
base,M=crt([3,Q*Q,8],[1,r1,r8]); base=int(base); M=int(M)
l=base
while not (isprime(l) and l>f and ((4*p*l+1)//Q)%L0!=0): l+=M
j=4*l; m=(j*p+1)//Q
chk=dict(p=p,Q=Q,f=f,l=l,L0=L0,m_modQ=m%Q,m_mod3=m%3,m_odd=m%2,chi_m=leg(m%p,p),negQ_l=leg((-Q)%l,l),negQ_f=leg((-Q)%f,f))
print(chk)
assert (j*p+1)%Q==0 and m%Q==1 and m%3==1 and m%2==1 and leg(m%p,p)==-1 and leg((-Q)%l,l)==1 and leg((-Q)%f,f)==1
rl=sqrt_mod((-pow(Q,-1,l))%l,l); rf=[r for r in sqrt_mod((-pow(Q,-1,f))%f,f,all_roots=True) if (4*r-1)%f]
found=0; tested=0; ok_guard=0
print("start c",flush=True)
for rr in [rl,l-rl]:
    c0,Mc=crt([32,Q,l,f],[1,0,rr,rf[0]]); c0=int(c0);Mc=int(Mc)
    c=c0+Mc*3
    for it in range(40):
        c+=Mc
        k,rem=divmod(1+Q*c*c,j)
        assert rem==0
        if k>=p: break
        W=(m+c*c)//(4*j); assert (m+c*c)%(4*j)==0
        if W%l==0: continue
        x=(p+k)//4
        assert k%8==(-p+4*Q)%8 and k%4==3 and x==Q*W and W%2==1 and W%f and W%Q and k%Q==(-p)%Q
        assert (p+4*(x//Q)*(Q*c)**2)%k==0 and gcd(Q*c,Q)==Q
        tested+=1
        g,arg=mindebt(p,k,guardQ=Q)
        if g==c: ok_guard+=1
        else: print('guard competitor',c,g,arg,'W small primes',[t for t in factorint(W) if t<10**4])
        if it<1 and found<1:
            found+=1;
            u,ua=mindebt(p,k); print('c',c,'k',k,'guarded min',g,arg,'unrestricted min',u,ua)
print('tested',tested,'guarded min == c in',ok_guard)
```

`toy2.py`:
```python
import random, sys
from math import gcd
from sympy import isprime, nextprime, legendre_symbol as leg, factorint, divisors, jacobi_symbol as jac
from sympy.ntheory import sqrt_mod
from sympy.ntheory.modular import crt
exec(open('toy.py').read().split('p=hardprime')[0])   # helpers
random.seed(int(sys.argv[1]))
# ---- chain step (6) and reset arithmetic (9),(10) at p~1e27 ----
p=hardprime(10**50)
L0=next(t for t in range(3,10**4) if isprime(t) and leg(p%t,t)==-1)
Q=11
f=next(q for q in range(17,10**6,8) if isprime(q) and leg(p%q,q)==-1 and leg(Q%q,q)==1)
r1=((Q-1)*pow(4*p,-1,Q*Q))%(Q*Q); r8=(((1+Q)//4)*pow((-p+4*Q)%8,-1,8))%8
base,M=map(int,crt([3,Q*Q,8],[1,r1,r8])); l=base
while not (isprime(l) and l>f and ((4*p*l+1)//Q)%L0!=0): l+=M
j=4*l; m=(j*p+1)//Q
# q0: prime = -p mod 4Q, root s0 of 1+Q s^2
q0=next(q for q in range(((-p)%(4*Q)),10**6,4*Q) if isprime(q) and q>200)
s0=sqrt_mod((-pow(Q,-1,q0))%q0,q0)
z=13
cls=(-p+4*Q*z*s0)%(4*Q*z*q0); Mq=4*Q*z*q0
q1=cls+Mq
while not isprime(q1): q1+=Mq
b1,rem=divmod(p+q1,4*Q*z); assert rem==0
x0=(p+q0)//4; assert x0%Q==0
assert (1+Q*b1*b1)%q0==0 and (p+4*(x0//Q)*(Q*b1)**2)%q0==0 and q1%4==3 and jac((-Q)%q1,q1)==1
print('chain: q0',q0,'q1',q1,'b1',b1,'q0|1+Qb1^2 ok, (-Q/q1)=1, Q|x_q0')
q=q1; s=sqrt_mod((-pow(Q,-1,q))%q,q); assert q%m!=0 and m%q
v0=next(v for v in range(2,q) if v%q and (4*v-1)%q and (m+v*v)%q)
tgt=((m+v0*v0)*pow(4*j*s,-1,q))%q
E=next(e for e in range(tgt+q,10**13,q) if isprime(e) and jac((-m)%e,e)==1 and (16*m+1)%e)
rE=[r for r in sqrt_mod((-m)%E,E,all_roots=True) if (4*r-1)%E][0]
rl=sqrt_mod((-pow(Q,-1,l))%l,l); rf=[r for r in sqrt_mod((-pow(Q,-1,f))%f,f,all_roots=True) if (4*r-1)%f][0]
c0,Mc=map(int,crt([32,Q,l,f,q,E],[1,0,rl,rf,v0,rE]))
c=c0; cnt=0
while cnt<5:
    c+=Mc
    k,rem=divmod(1+Q*c*c,j); assert rem==0 and k<p
    W=(m+c*c)//(4*j)
    if W%l==0: continue
    x=(p+k)//4; assert x==Q*W and k%4==3
    assert W%E==0; bs=W//E
    assert bs%q==s and (1+Q*bs*bs)%q==0 and ((p+q)//4)%Q==0 and (p+4*((p+q)//4//Q)*(Q*bs)**2)%q==0
    assert x%bs==0 and bs<b1 and c<bs
    cnt+=1
print('reset: q',q,'E',E,'5 c checked: E|W, b*=W/E = s mod q, q|1+Q b*^2, b*|x(c), b1>b*>c', 'c~%.2e b*~%.2e b1~%.2e'%(c,bs,b1))
# ---- §6 last move algebra + unrestricted min at K, p~1e17 ----
p=hardprime(10**17)
g=nextprime(50)
tries=0; done=0
c00=int(crt([32,g],[1,0])[0])
for c in range(c00+32*g*30, 10**7, 32*g):
    if c%g or c%32!=1: continue
    n=4*c-1; F=factorint(n)
    if any(t in (2,) or jac((-p*g)%t,t)!=1 for t in F): continue
    ys=sorted(y for y in sqrt_mod((-4*p*g)%n,n,all_roots=True) if y>1)
    y=ys[0]
    num=p+4*c*c*y*y//g; assert (4*c*c*y*y)%g==0
    K,rem=divmod(num,n); assert rem==0 and K%4==3
    xK=(p+K)//4; V,rem=divmod(xK,c); assert rem==0 and n*V==p+(c//g)*y*y and gcd(V,y)==1
    G=g;u=(c//g)*y; d=gcd(u,xK//G); assert G*d==c and u//d==y
    R=c*c*y*y//g
    lock=(1+16*xK**2*y**2/K**2+4*R<K) and (64*xK**2*R**2*y**4/K**2+4*R**2*y**2<K)
    mn,arg=mindebt(p,K)
    print('§6: c',c,'n',n,'y',y,'K',K,'credit',G*d,'debt',y,'CHARGE(2)',lock,'unrestricted min',mn,arg)
    assert (not lock) or mn==y
    done+=1
    if done>=3: break
```
