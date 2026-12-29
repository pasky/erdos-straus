# Hostile review: z128 REMAINDER §5 (at `0dc963882`)

Reviewer: Claude Opus 5.5 (this is a cross-lab review of Astra-authored work). Date: z128.
Object: `git show 0dc963882:notes/z128/REMAINDER.md`, the commit's diff `d4f97ec32..0dc963882`, which adds §0 "Extension" and the whole of §5 (+66 lines, note only, with no scripts or data).
Inherited inputs consulted: REMDESC §§1–2, 17 (`notes/z116/REMDESC.md`), LIULIFT §10 (`notes/z120/LIULIFT.md`), its review `data/z120/xreview/REVIEW_LIULATE_OPUS.md` (G1 fix), and BANK §8 (`notes/z127/BANK.md`).

## Verdict

**ACCEPT-WITH-FIXES** for §5 (Theorem, Application, §§5.1–5.3), at careful-sketch level. All the fixes are local wording or scope fixes. I found no mathematical error and no claimed proof of ES. Triage: a partial move, so a **WAVES line only**. No STATUS delta, which matches the note. §§1–4 are not re-reviewed here; they were not changed by this commit.

## 1. What §5 actually proves (restated, and checked line by line)

Take an odd prime nonresidue q, any A ≥ 1 and Q = qA ≤ p^{2/5−η}. Suppose K ≡ −p (mod 4Q) is squarefree, every prime of K splits for −q, and K ≤ Y = Q^{3/2+η}. Put C = (p+K)/(4Q), let U < K/2 be a root of 4qA²U² ≡ −1 (mod K), and set u = AU, t = (1+4qu²)/K, j = ⌊C/U⌋, v = jt−u, e = A(C−jU). Then the following hold.

* **The Type I state equation.** uv + te = tAC − u², so 4q(uv+te) = (K+p)t − (Kt−1) = 1+pt. ✓ (by hand, and replayed below)
* **L_u = 4q(ju+e) − p = 4QC − p = K.** ✓ Also t ≡ 3 (mod 4), because K ≡ −p ≡ 7 (mod 8). ✓
* **u < v.** jt > 2u is equivalent, up to floors, to p > K + 4QU. Since 4QU < 2QK ≤ 2Q^{5/2+η} ≤ 2p^{1−2.1η−η²}, this holds with a power margin. ✓
* **Coprimality and payment.** Kt ≡ 1 (mod Q), so K and t are both prime to Q. Q | x′ = QC, and A divides both u and e. The cost satisfies e < u < AK/2 ≤ AQ^{3/2+η}/2. ✓
* **e = 0 iff U | C.** ✓ This is the only unpaid test.

So the real content is §5.1: at least (Y/Q)·Q^{−o(1)} such K exist, uniformly in arbitrary A (including 2 | A and q | A) and in q anywhere from bounded up to Q.

## 2. §5.1, the balanced classes and the sieve count (the priority)

**Genus compatibility (checked by hand).** Let m be an odd diagonal entry of a primitive reduced form of discriminant −4q, with m prime to q. Then b² ≡ −q (mod m), so (−q/m) = 1.

* *Case q ≡ 3 (mod 4).* Jacobi reciprocity gives (m/q) = (−q/m) = 1 on every class, and (−p/q) = (−1/q)(p/q) = (−1)(−1) = 1. Discriminant −4q with q ≡ 3 (mod 4) has a single genus (Cox's assigned characters: for n ≡ 3 (mod 4) only (·/q)). So the note's "all classes work" is right.
* *Case q ≡ 1 (mod 4).* (m/q) = (−1/m), and we need (m/q) = (p/q) = −1, so m ≡ 3 (mod 4). That is one of the two genera, half the classes. ✓
* *2-adic representation of −p ≡ 7 (mod 8).* Diagonalize over Z₂ as m y₁² + n y₂² with m, n odd. In both cases one of m, n is ≡ 3 (mod 4), and 7 (mod 8) is represented. ✓ Primitivity ensures an odd diagonal entry: if a and c were both even, 2 would divide (a, 2b, c).

**Class count and uniformity in q.** Siegel with discarded reduced minima below q^{1/2−ξ} gives at least q^{1/2−ξ/2} − q^{1/2−ξ+o(1)} balanced classes, with eigenvalues in q^{1/2±ξ}. The note's "take ξ arbitrarily small first" is the diagonal-ε fix G1 of REVIEW_LIULATE. ✓ At bounded q every genus is nonempty, so one class suffices. ✓ Nothing in the LIULIFT §10.1 class argument used that q is the *least* nonresidue or that q ≤ p^{.152}, so the extension to any odd prime nonresidue q ≤ Q is legitimate. **However, the reviewed scope of the inherited inputs was "q the least nonresidue, A ≈ p^{.42} coprime to 2q, L < A"** (LIULATE net verdict). The note should say explicitly that it re-uses them outside that reviewed scope (Fix F1).

**Parametrisation.**
* K(z) = F(w + Bz) = F(w) + q(2wᵀz + zᵀBz), using MB = qI and BMB = qB. So H = (K+p)/q is as displayed. ✓
* Choosing w = Bθ₀ with θ₀ ∈ [0,1)² is legitimate: translation by BZ² preserves F mod q. ✓
* K = q(z+θ₀)ᵀB(z+θ₀) lies in [Y·q^{−2ξ}/O(1), Y] by the eigenvalue bounds. ✓
* L² ≈ A^{3/2}Q^{η}. ✓

**Local sets V and (9).**
* *Odd primes l ∤ q:* identical to LIULIFT §10.2, since B is invertible there and the target −p is a unit. ✓
* *At 2^j:* I re-derived the valuation decomposition.
  * The z-sum vanishes unless 2^i | h.
  * The two lowered one-variable Gauss sums vanish for odd frequency once the modulus is ≥ 4, by half-period translation.
  * Completing squares leaves G(αm/q)·G(αn/q), which is 2^{k}·(a function of α mod 8), times e((αp/q − ᾱc)/2^k).
  * Expanding the mod-8 function shifts the odd coefficient p/q by c·2^{k−3}, which keeps it odd for k ≥ 4. Weil–Estermann then gives 2^{(j+i)/2}.
  * Summing over i gives (9), with a (j+1) factor that is harmless. ✓
* *At q^j:*
  * B mod q has rank 1 and w ∉ im B mod q (otherwise F(w) ≡ 0). Hence b is a unit, H_y = 2(qny+b) is a unit, and y(x) is a q-adic analytic function with Z_q Taylor coefficients.
  * y″ ≡ −m/b is a unit, so a stationary point exists only if q ∤ s, and then it is unique and nondegenerate.
  * Gauss gives the bound at j = 1, and standard p-adic stationary phase gives j ≥ 2, so |V̂| = q^{j/2}(q^j, h)^{1/2}.
  * |V_q| = q^j exactly. ✓
* *Numerical replay (Appendix, `local.py`).* Brute-force 2D FFT of 1_V at modulus 2^8 for q = 7, 11, 29 (all compatible reduced classes), 2^9 for q = 3, q³ = 343 for q = 7, q² for q = 11, 29, 3⁶ for q = 3 and 5⁴ for q = 5.
  * max |V̂(h)| / (N^{1/2}(N,h)^{1/2}) is **exactly 1.000** at every q-power modulus and **≤ 3.999** at 2^8 and 2^9.
  * |V|/N = 1 or 2.
  * This confirms (9), including the new 2-adic and q-adic cases, with a constant of 4 at 2.

**Lattice count and error terms (recomputed).** The normalized nonzero-frequency mass at gcd f is ≪ log²·(1/f² + L′/(Nf)) ≤ log²(1+L/N)/f, so the error per pair is N^{1/2}(1+L/N)Q^{o(1)}. ✓ I checked both regimes of L against N.

| regime | case | ratio of error to the main term L²/N |
|---|---|---|
| L < N | A large | N^{3/2}/L² = Q^{−η+o(1)} |
| L > N | A small, e.g. A = 1 with L ≈ Q^{η/2} and N = 4 | N^{1/2}/L ≤ Q^{−η/2} |

At sieve level D = Q^{η/10} the summed error is D^{2+o(1)} times the error for one pair. Relative to the main term this is Q^{η/5−η/2} = Q^{−0.3η} in the worse regime, still a power saving. ✓ The note does not spell out the D² accounting; it should (Fix F2).

The A = 1, q ≈ p^{.4} corner (only about Q^{η} box points per class) still works. The fundamental lemma needs only s = log D / log z → large, so c_η ≪ η. ✓

**Densities and the remaining removals.**
* σ(l) ≤ 5/9 and dimension ≤ 2. ✓
* The multiplicity across all classes is ≤ 6·Σ_{g²|K} τ = Q^{o(1)}. ✓
* *Square removals:* the progression costs Y/(Q^{1+c}) + Y^{1/3} and Q^{o(1)}(Y^{2/3}/Q + Y^{1/3}), against Y/Q = Q^{1/2+η}. Y^{1/3} = Q^{1/2+η/3} and Y^{2/3}/Q = Q^{2η/3}, both power-smaller. ✓
* A squarefree represented K has no inert prime factor (anisotropy mod l). ✓

**Conclusion on §5.1:** sound at careful-sketch level, uniformly for fixed or growing q and for arbitrary A.

## 3. Application, BANK §8, (8), §5.2, §5.3

* **Application size.**
  * θ = 1/(4√e) = 0.151633 and a = 1.222711.
  * θ(2a+θ+.03) = 0.39834 < .399 < 2/5 − .0005. ✓
  * G ≤ ℓ^{θ+η+δ} ≤ ℓ^{θ+ε}, using G = G₀D. ✓
  * **Unstated:** §5's hypothesis p ≡ 1 (mod 8) is automatic here: ℓ odd and large forces 2 to be a residue, and p ≡ 1 (mod 4) then gives p ≡ 1 (mod 8). This should be said (Fix F3).
* **(8):** from p = 4Gu(j₀k−u) + (4Ge−1)k. Checked by hand, and exactly as Fractions in `e2e.py`.
* **K ≠ k:** k ∤ K because K ≡ −p (mod k). ✓
* **BANK §8.**
  * T = kGu ≤ p^{2θ+3ε}, since u < k/2.
  * In the large-ℓ branch, k = qh with h < ℓ, so (h/p) = 1 and (p/k) = −1 force (q/p) = −1. ✓
  * In the small-ℓ branch, ℓ is odd since p ≡ 1 (mod 8), and Q = lcm(T, ℓ) ≤ p^{.34}.
  * Padding Q to [p^{.34}, 2p^{.34}] is fine because A is arbitrary. ✓
* **§5.2:** the identities of §1 above are verified. The non-iteration remark is fair, with one gap. For **every** donor in the Application, the new cost bound AQ^{3/2+η}/2 is polynomially *larger* than the donor's cost (< ℓ^{a+ε} for (1); < k/2 for BANK). The replay example (II (39, 34, 7, ·, 6) → new e′ = 1500590) illustrates this. So the Application is a cost-*increasing* transfer of divisibility, not a descent. The text never claims a descent, but §0's "strict drop … even if one has prescribed the paid factor A" next to the Application invites the misreading. Add one explicit sentence (Fix F4).
* **§5.3:**
  * Only O_{B,τ,η}(1) primes of R exceed Q^{c}. ✓
  * For t ∤ 0 mod l: at l | qA the numerator is a unit; otherwise there are ≤ 2 classes of i, since l ∤ K. ✓
  * L_v = K − 8qju + 4qj²t is a nonzero polynomial in j mod l, because its constant term K is a unit, so it has ≤ 2 classes of h. ✓
  * Inclusion–exclusion: error 3^{ω(R)} = p^{o(1)} against density ≥ 3^{−ω(R)}. ✓
  * The bounds e < (h+1)u and jt > 2u hold with the p^{2.1η} margin. ✓
  * Nonminimal lifts are allowed by REMDESC §1. ✓
  * Replayed: with R = ∏ primes ≤ 97 times two large primes, all three new labels were coprime to R at (i, h) = (0,0), (2,1) and (1,1).

## 4. Required fixes (by location)

* **F1 (§0 Extension label; §5.1, first paragraph).** State that REMDESC §17 and LIULIFT §§10.1–2 were reviewed only for q the least nonresidue, A coprime to 2q, and L < A. §5 re-uses the class count and the odd-l Fourier bound for arbitrary odd prime nonresidue q ≤ Q, and proves the 2^j and q^j local cases afresh. Also add "Hensel / q-adic stationary phase (elementary)" to the inputs, and Burgess and BANK §8 (rel. LEAST, Linnik) as inputs of the *Application* rather than of the Theorem.
* **F2 (§5.1, the error paragraph).** Make the summed sieve error explicit: Σ_{j≤D} j^{1+o(1)}·N^{1/2}(1+L/N) ≤ Q^{η/5+o(1)}N^{1/2}(1+L/N), which saves Q^{−0.3η} against L²/N in the worse (L > N) regime.
* **F3 (§5, Application).** Note that p ≡ 1 (mod 8) and the oddness of q = ℓ follow from "ℓ large" and p ≡ 1 (mod 4).
* **F4 (§0 Extension Scope; §5.2).** Add: "For every donor of the Application the new remainder bound exceeds the donor's own cost; this is a cost-increasing transfer of divisibility, and the new unpaid U < K/2 is not controlled below K." Without this, "fully installed" and "strict drop" read as more than they are.
* **F5 (screen table).** Add a §5 row or sentence.
  * §5 claims no hit.
  * Its only arithmetic use of p is (q/p) = −1 (so F1 squares are excluded by hypothesis) and p ∤ Q.
  * It runs verbatim for composite n with Jacobi (q/n) = −1, which is harmless since no mark is claimed (F3).
  * It uses numerator 4 throughout (F2).
* **F6 (§0 Review).** Update "none" to cite this review and any others, and record the scope as careful-sketch level.

## 5. Coverage

| item | how checked | result |
|---|---|---|
| §5 Theorem and (7), the state identities | by hand, plus exact replay on 28 K at 3 nontrivial (q, A) | ✓ |
| §5.1 genus, 2-adic representability and the class count | by hand (Cox's assigned characters, reciprocity) | ✓ |
| (9) at 2^j and q^j | by hand, plus a brute-force FFT replay | ✓, constant ≤ 4 |
| (9) at odd l ∤ q | inherited from LIULIFT and LIULATE; not re-proved | standard interface |
| the error terms, both regimes of L/N, and the sieve level | recomputed by hand | ✓ (F2) |
| the square removals and the multiplicity | recomputed | ✓ |
| Application exponents, (8) and BANK §8 branches | numerics, plus exact Fraction replay of (8) on a nontrivial II donor (e = 6, G = 34 even) | ✓ (F3, F4) |
| §5.3 disjointness | by hand, plus replay | ✓ |

**Replay examples.** p = 10000000001633, whose parameters were chosen by the script; (q, A) = (3, 2³·3²·5), (3, 2⁵), (7, 2·7²·11) and (3, 2²·3⁴). These were small sizes (Q ≤ 7546), so the replay checks the mechanics, not the asymptotic count.

**Not checked:** Siegel, Weil–Estermann and the fundamental lemma themselves; the Kloosterman bound at odd l inside LIULIFT, which LIULATE accepted; the effective constants; and whether the count exponent 1/2+η is sharp. No priority search was done (the note makes repository comparison claims only). §§1–4 were not reviewed.

## Appendix: replay scripts

Run with `ulimit -v 2000000; timeout 300 uv run --offline --no-project --with sympy --with numpy python <file>` in a `mktemp -d` scratch directory. Each finishes in under 60 s and uses under 1 GB.

`local.py` (sha256 d6ca5267…8b88):
```python
# Local check of (9): |V^(h)| <= C * N^{1/2} (N,h1,h2)^{1/2} at moduli 2^j and q^j,
# for reduced forms M of det q, with w integral, F(w) = -p mod q, B=adj M, H(z)=(F(w+Bz)+p)/q.
import numpy as np, math, itertools
from sympy import isprime, legendre_symbol as leg
def forms(q):
    out=[]
    for a in range(1,int(math.isqrt(4*q//3))+2):
        for b in range(-(a//2),a//2+1):
            if (q+b*b)%a==0:
                c=(q+b*b)//a
                if c>=a and math.gcd(math.gcd(a,2*b),c)==1: out.append((a,b,c))
    return out
def F(M,y1,y2):
    a,b,c=M; return a*y1*y1+2*b*y1*y2+c*y2*y2
def check(p,q,mod):
    worst=0
    for M in forms(q):
        a,b,c=M
        # odd unit diagonal m with genus condition
        m = a if a%2 else c
        if q%4==1 and m%4!=3: continue
        if leg(m%q,q)!=leg((-p)%q,q): continue
        # w with F(w)=-p mod q
        w=next((y1,y2) for y1 in range(q) for y2 in range(q) if (F(M,y1,y2)+p)%q==0)
        Bm=((c,-b),(-b,a))
        z1,z2=np.meshgrid(np.arange(mod,dtype=np.int64),np.arange(mod,dtype=np.int64),indexing='ij')
        Y1=w[0]+Bm[0][0]*z1+Bm[0][1]*z2; Y2=w[1]+Bm[1][0]*z1+Bm[1][1]*z2
        K=a*Y1*Y1+2*b*Y1*Y2+c*Y2*Y2
        assert ((K+p%q)%q==0).all()
        H=(K+(p%(q*mod)))//q
        V=((H%mod)==0).astype(float)
        sz=V.sum()
        Vh=np.abs(np.fft.fft2(V))
        h1,h2=np.meshgrid(np.arange(mod),np.arange(mod),indexing='ij')
        g=np.gcd(np.gcd(h1,h2),mod); g[0,0]=mod
        r=(Vh/np.sqrt(mod*g)).max()
        worst=max(worst,r)
        print(f"p={p} q={q} M={M} mod={mod} |V|/mod={sz/mod:.3f} max ratio={r:.3f}")
    return worst
p=10**13+1
while not (isprime(p) and p%8==1): p+=8
print("p",p)
qs=[l for l in range(3,60) if isprime(l) and leg(l,p)==-1][:4]
print("nonresidues",qs)
for q in qs[:3]:
    check(p,q,2**8)
    check(p,q,q**3 if q<10 else q**2)
p=10**13+1
while not (isprime(p) and p%8==1 and leg(3,p)==-1 and leg(5,p)==-1): p+=8
print('p',p); check(p,3,3**6); check(p,3,2**9); check(p,5,5**4)
```

`e2e.py` (sha256 3c824313…09c9):
```python
# End-to-end replay of REMAINDER §5 Theorem, §5.2 state, Application (8), §5.3 disjointness, on small examples.
import math, random
from sympy import isprime, factorint, legendre_symbol as leg, sqrt_mod, primerange
random.seed(1)
def sqfree_split_rough(K,q,Q,c):
    f=factorint(K)
    if any(e>1 for e in f.values()): return False
    return all(l>c and leg((-q)%l,l)==1 for l in f)
def typeI_check(p,q,t,u,v,e):
    G=q
    assert t%4==3 and u<v and (u+v)%t==0 and e>=0, (t,u,v,e)
    assert 4*G*(u*v+t*e)==1+p*t
def build(p,q,A,K,R=None):
    Q=q*A; C=(K+p)//(4*Q); assert 4*Q*C-p==K
    U=min(sqrt_mod((-pow(4*q*A*A,-1,K))%K,K,all_roots=True)); assert 0<U<K/2 and (1+4*q*A*A*U*U)%K==0
    u=A*U; t=(1+4*q*u*u)//K; j=C//U; v=j*t-u; e=A*(C-j*U)
    typeI_check(p,q,t,u,v,e); assert e<u and 4*q*(j*u+e)-p==K
    assert math.gcd(K,Q)==1 and math.gcd(t,Q)==1 and ((p+K)//4)%Q==0 and u%A==0 and e%A==0
    out=dict(C=C,U=U,u=u,e=e,t=t)
    if R is not None:
        r=U
        for i in range(0,10000):
            Ui=r+i*K; ti=(1+4*q*A*A*Ui*Ui)//K
            if math.gcd(ti,R)==1: break
        u=A*Ui; t=ti
        for h in range(0,10000):
            j=C//Ui-h; v=j*t-u; e=A*(C-j*Ui)
            Lv=4*q*(j*v+e)-p
            if math.gcd(Lv,R)==1: break
        typeI_check(p,q,t,u,v,e); assert Lv==K-8*q*j*u+4*q*j*j*t
        assert math.gcd(K,R)==1 and math.gcd(t,R)==1 and math.gcd(Lv,R)==1
        out.update(i=i,h=h,u5=u,e5=e)
    return out
p=10**13+1
while not (isprime(p) and p%8==1 and leg(3,p)==-1 and leg(7,p)==-1): p+=8
print("p",p, "p^.4=%.3g"%p**.4)
eta=0.05
for q,A in [(3,2**3*3**2*5),(3,2**5),(7,7**2*2*11),(7,1),(3,2**2*3**4)]:
    Q=q*A; Y=int(Q**(1.5+eta)); c=Q**0.1
    Ks=[K for K in range((-p)%(4*Q),Y+1,4*Q) if K>1 and math.gcd(K,2*Q)==1 and sqfree_split_rough(K,q,Q,c)]
    n=0
    for K in Ks: build(p,q,A,K); n+=1
    R=3*5*7*11*13*17*19*23*29*31*37*41*43*47*53*59*61*67*71*73*79*83*89*97*1000003*998244353
    Ks2=[K for K in Ks if math.gcd(K,R)==1]
    o=build(p,q,A,Ks2[0],R) if Ks2 else None
    print(f"q={q} A={A} Q={Q} Y={Y} classmembers={Y//(4*Q)} good K={len(Ks)} (all states verified) §5.3 sample={o}")
# Application: a Type II compact state with nonresidue q | k, price Q=kGu, check (8) and kGu | x'
q=3
for k in range(7,2000,4):
    if k%3: continue
    if not (k%4==3): continue
    x=(p+k)//4
    done=False
    for G in [g for g in range(1,200) if x%g==0 and all(e==1 for e in factorint(g).values())]:
        if math.gcd(G,k)!=1: continue
        rts=sqrt_mod((-p*pow(4*G,-1,k))%k,k,all_roots=True)
        if not rts: continue
        u=min(rts); 
        if u==0: continue
        j=(x//G+u*u)//(k*u); v=j*k-u; e=(x//G-u*v)//k
        if not (4*G*(u*v+k*e)==p+k and 0<e<u<v and u>1): continue
        Q=k*G*u; A=Q//q; Y=int(Q**(1.5+eta))
        K=next(K for K in range((-p)%(4*Q),Y*50,4*Q) if K>1 and math.gcd(K,2*Q)==1 and sqfree_split_rough(K,q,Q,Q**0.1))
        o=build(p,q,A,K); j0=(u+v)//k
        from fractions import Fraction as Fr
        assert Fr(o['C'])==j0-Fr(u,k)+Fr(e,u)-Fr(1,4*G*u)+Fr(K,4*Q)
        print(f"App: old II (k,G,u,v,e)=({k},{G},{u},{v},{e}) Q=kGu={Q} new K={K} C={o['C']} (8) verified, new cost e'={o['e']} < A*K/2={A*K//2}")
        done=True; break
    if done: break
```
