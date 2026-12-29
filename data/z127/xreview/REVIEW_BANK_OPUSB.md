# REVIEW_BANK_OPUSB — independent hostile cross-lab review of z127 BANK

Reviewer: Opus (Claude), side agent z127-rbankb. Object: `notes/z127/BANK.md` at `99ac3e9ce`, the only lane file in
`446540a69..99ac3e9ce` (no scripts or data were added). Context read: LEAST at `745dbcf8b` (§§1–8), H4_NOT_POLYLOG §5
Lemma 7b (G0)/(G1) and provenance, STATUS §1B/§1D rows, SYNTHETIC §0, CAP_TO_ZERO §6 diameter paragraph.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED ES proof, no major flaw. I find one real but easily repaired gap (R1: in the
small-ℓ branch the least nonresidue must be kept out of the planted list) and a few scope and wording fixes. The theorem
(§1) holds as stated once R1 is applied. **Triage:** a minor RECORD-type extension of the K_sub/LEAST row, worth at most one
clause. The capped packet is **not** a §1B cap record. It is much weaker than LEAST §5, z85 A and z120 P; only its
polylog root support is new.

## 1. What is claimed (my restatement)

At every sufficiently large prime `p≡1 (4)`, fix ε. Then there is a `k≡3 (4)`, `k≤p^{θ+ε}`, `θ=1/(4√e)`, which is either 3
(at `p≡5 (8)`) or a product of 2–3 distinct primes, and a set V of at most `4n=O(√(L/log L))` primes in `[L^100,2L^100]`
dividing `x=(p+k)/4`, such that every unit class mod k equals `W·∏_V v^{2j_v}`. Here `W|x` is squarefree, has the parity
of `v_v(x)` at each v∈V, and `j_v≤exp(O(√(L log L)))`. Consequences: H=G (full generation, p not adjoined), and a
linked square-denominator packet whose root is supported on polylog primes, with `log cap = O(√(log p·log₂p))`.
Ineffective or unquantified thresholds; (G) is used.

## 2. Line-by-line checks of the main deductions

**§1 algebra.** `1/x+1/y+1/z=1/x+(1+w)/y=1/x+k/(px)=4/p` ✓. y is an integer because `w≡−1 (k)` ✓. `(w,k)=1` and
`(1+w,w)=1` give `v_l(y)=v_l(x)` at every l|w ✓. At v∈V the excess `v_v(W)+2j_v−v_v(x)` is even by the parity rule. At
primes of W outside V the excess is ≤0 because W|x is squarefree. Hence `den z=r²`, `rad r⊆V`, `(r,2p)=1` ✓. Bound:
`log rad r≤4n log(2Y)=(400+o(1))L log L/D=(400+o(1))D` ✓ (`(200+o(1))D` in §4, where V is one bank). Replayed (A below).

**§2 banks.**
* The collision count is right: differences have size `exp(O(RD))`, hence `O(R)` prime factors above `P≥e^D`. The
  diagonal gives `≤PN≤N²` since `N≥P`. Markov at `RN²L^30/P` and Cauchy then bound the index of `⟨v_1..v_n⟩` by
  `2RL^30≤e^{2D}` ✓.
* Large sieve: `Σ|a_m|²≤j!M^j` (ordered tuples of primes) ✓. Lengths `(2Y)^j≤P²` and `Q=2P` ✓. The bad count
  `P²(jY^{.2}/M)^j`, with `jY^{.2}/M≤Y^{−.8}L^{1+o(1)}=Y^{−.79}` (L=Y^{.01}), and `j log Y≥2log P(1−o(1))−log Y` give
  `P^{.46+o(1)}L^{77}≤P^{.8}`, because `log P≥D≫log L` ✓. Every nontrivial character mod a prime is primitive ✓.
* Killing the index: in a cyclic group there is a unique subgroup of each prime index l. The hit probability is
  `1/l+((l−1)/l)Y^{−1/10}`. There are `ω(index)=O(D)` values of l and n independent draws. Markov per dyad, then a union
  over O(L) dyads, 4 banks and the repeat event ✓. Total exceptions `O(P/L^30)+P^{.8}+P/L^25` ✓.
* (2): the cube contains the first-n image, and the shortest-path argument gives diameter `≤3|G|/|S|+3` ✓. Translation
  gives nonnegative exponents `≤12R²L^30≤e^{3D}` ✓.

**§3 primes in progressions.** I checked (2) against H4_NOT_POLYLOG (G0)/(G1). The (G) hypothesis `U^{6c}≤x` holds for
C≥6cC₀. In (G1), `u=(1−β)log X<C/(κ_G C₀)`, so the error is `≪(C/C₀)e^{−C/C₀}X`, which is small ✓. The exceptional term
in a class with `ψ(a)=−1` is `+X^β/β` per endpoint difference, which is favourable ✓. Passing from induced to primitive
characters costs `O(φ(m)log m log X)` in total ✓. Deficient classes: `O(X/L^25)/(cX/(φ(m)log X))=O(φ(m)L^{−24})` ✓. The
B(t) bullets are BT at s and at ms (ms≤X^{.6}), plus the trivial count for `s>√X`; the cost
`O(B(q)·main)+O((1+log q/log X)√X)` ✓. The exceptional conductor →∞ because the odd part of a real primitive
conductor is squarefree, so its largest prime d→∞ as well ✓. This is used (implicitly) for d≥5 (§4) and d>13 (§5).

**§4 large ℓ (ℓ>X³).**
* Burgess and Mertens without the `p^κ` floor: every negative y-smooth n≤Z has a negative prime factor, which is
  automatically ≥ℓ. So `Σ_{ℓ≤q≤y,(q/p)=−1}1/q≥1/2−log u−o(1)` ✓. This is a legitimate strengthening of LEAST §2's
  counting; no new input is needed.
* Discards. Bank exceptions cost `O(L·L^{−25})` ✓. `q≡1` mod a list prime costs `O(n log L/Y)` ✓. Markov on Σ_dyad B
  costs `Σ 1/(log P·T log T)=O(1/log T)` ✓. Deficient h-classes: `q↦−p/q` is a bijection on units mod F, and BT mod F
  (F<q^{1/3}) gives `O(φ(U)L^{−24}log L)` ✓.
* Choice of h. Its U-class avoids 1 at every odd s≤T, has the right residue mod 4, and has ψ(h)=−1 via some s≥5 in the
  conductor ✓. `h≤2X<X³<ℓ≤q` ✓.
* Orders. `gcd((q−1)/2,(h−1)/2)` is odd because one of q,h is 1 mod 4. Odd common s≤T are killed by the U-class of h,
  s|F by the discard of q, and other s>T by §3 ✓. So G² is cyclic.
* Signs. `(x/q)=(p/q)=−1` and `(x/h)=(h/p)=+1` (h<ℓ) ✓. For v<ℓ with v|x, `(v/k)=(−k/v)=(p/v)=1` (k≡3 (4)) ✓. So b is
  (−,−), x is (−,+), and every list letter is (σ,σ) ✓.
* §6 W-options: `{ker x, ker x·b^{±1}}` gives (−,+),(+,−); the list kernel with and without b gives (σ,σ),(−σ,−σ). All
  four classes are reached, and the parity at V is respected ✓.
* Square part: the first-bank cube covers the squares at q, so its image has relative density ≥1/h in G². Diameter `≤3h+3`
  and translation give `exp(O(D))` ✓. h<ℓ is what makes x's sign at h free; it is the essential use of large ℓ.

**§5 small ℓ (ℓ≤X³).**
* The ψ-parity trick is correct: `ψ(k)=ψ(−p)` since cond|m, so requiring ψ(t_i)=−1 for all i forces `(−1)^j=ψ(−p)`. With
  j=2 at residues (3,1) mod 4 and j=3 at (3,3,3), `k≡3 (4)` and all `(t_i−1)/2` share no factor 2 ✓.
* d is set last; when d=ℓ the auxiliary products are `(a/p)=+1` (a<ℓ), so there is no circularity ✓.
* The ℓ column has product `(ℓ/k)=(−k/ℓ)=(p/ℓ)=−1`; auxiliary columns have product `(a/p)`. Prescribing the first j−1
  bits of the modified columns gives a basis of the even hyperplane, and with the ℓ column all of `F₂^j` ✓ (replay B, 60/60).
* All of 7,11,13, ℓ and F divide x because they divide m ✓. The probability of a single class `O(φ(U)/φ(m))`, including
  the last position via conditioning, makes all t_i non-deficient with probability `1−O(L^{−22})` ✓.
* Note: here k≤(2X′)³=exp(O(D))=p^{o(1)}. The Burgess window matters only in §4.

**§6.** In §5, reducing exponents mod |G²|≤k gives `exp(O(D))` ✓. Coprime orders together with local surjectivity give
generation of the product ✓. The §4 part was checked above.

## 3. Required fixes (by location)

* **R1 (§5, with §2; substantive but easy).** §5 never excludes ℓ from the planted lists; only §4 says "Use §2 excluding
  ℓ". In §4 that exclusion is vacuous, since `ℓ>X³>2Y`. In §5, however, ℓ can lie in `[Y,2Y]` (`ℓ≤X³=e^{3AD}≫L^100`).
  If ℓ∈V, the parity rule pins ℓ's membership of W and its squares carry no sign. The reachable sign classes are then a
  coset of `span(aux columns)` of dimension ≤j−1, so half of `G/G²` is missed and the "external sign basis" fails.
  Fix: in §5 also invoke §2 excluding ℓ (or always exclude ℓ in §2), and move the remark there.
* **R2 (Limit paragraph).** "Full coverage is therefore not a strategy for removing the excess" leans on k being of
  polynomial size. In the §5 branch `k=exp(O(√(log p log₂p)))`, while `d(x^c)` can reach `exp(c′log p/log₂p)≫k`, so
  the counting obstruction does not apply there. Restrict the sentence to the §4 branch, or to `log k≫log p/log₂p`.
* **R3 (§0/§1 labels and scope).**
  * Say explicitly that the result is for sufficiently large p only, with no finite fallback and no effective threshold.
    This contrasts with LEAST §3's effective every-p odd-index statement.
  * List Burgess and Mertens directly in the label (they are currently reached only through "LEAST §2").
  * Note that the LEAST §7 collision method is cited only as provenance: it is unreviewed (LEAST reviews cover §§0–4),
    but BANK reproves what it needs in §2.
* **R4 (§3).** State `C≥6cC₀` (the (G) range `U^{6c}≤x`) and write `(1−β)log X<C/(κ_G C₀)` rather than `O(C/C₀)`.
  State `A≥A₀(600)` with `m<X^{.1}` in §4, and A′ relative to `3A+600` in §5.
* **R5 (§§4–5).** Make explicit that d→∞ gives d≥5 (§4) and d>13 (§5), which is what guarantees j−1 auxiliary primes in
  {7,11,13}∖{ℓ,d} when j=3. Also state that T≥13 for large p.
* **R6 (STATUS delta).**
  * Keep LEAST's effective clause intact and append at most: "at some such window, for sufficiently large p, even
    `H=(ℤ/k)^×` (BANK §§1–6, additionally rel. Gallagher (G), BT, PNT, primitive large sieve; ineffective thresholds)".
  * Do **not** add the packet to STATUS §1B: its log-cap `O(√(log p log₂p))` is far weaker than z85 A, z120 P and
    LEAST §5. Its one new feature, root support on polylog primes inside a Burgess window, belongs in a FRONTIER line, if
    anywhere.
  * Triage: RECORD (minor clause) or FRONTIER-only. Cross-review is owed before export (this report is one).

Optional: (i) state in §1 that k=p^{o(1)} in the small-ℓ branch; (ii) the §0 phrase "subpower excess exponents" is
better written `exp(O(√(log p log₂p)))`; (iii) the comparison with LEAST §5 should note that LEAST §5 is itself not yet
reviewed.

## 4. Debate and challenges considered (resolved)

* *Do coprime local square orders suffice without joint surjectivity?* Yes. In `∏C_{a_i}` with pairwise coprime `a_i`,
  a subgroup surjecting on each factor is the whole group (Sylow decomposition). The sign part is handled separately by
  the explicit basis.
* *Is the unique index-l subgroup argument valid with "every nonprincipal character"?* Yes: `F_t^×` is cyclic, and the
  characters trivial on it are the powers of one order-l character.
* *Could (2) fail at the exceptional character?* Only for classes with ψ(a)=+1, which are never used. Lists are chosen so
  that cond∤F unless cond divides U (or lcm(U,ℓ)). Coprimality of the two alternatives forces this (F coprime to U).
* *Could q collide with list primes, or h with q?* No: q≥ℓ>X³>2Y, and h≤2X<q.
* *F1 falsifier.* At odd squares, Burgess at p, the negative q and ℓ itself are all unavailable, and all primes of x are
  Jacobi-positive at k ✓. F2/F3/F4 dispositions are accurate and claim nothing integral ✓.
* *Novelty.* Full generation follows by planting a bank of polylog primes into x via the CRT class of h. The real points
  are that F stays `p^{o(1)}` (so h does too) and the ψ-dependent choice of j. This is natural but not in LEAST. I have
  checked no external priority.

## 5. Independent replay (scratch `mktemp -d`, one process, `ulimit -v 2000000`, 1.6 s)

* **A** (§1 algebra): for 150 random primes `p≡1 (4)` <20000 and windows `k≡3 (4)` <120, I searched for
  `w=W∏v^{2j}≡−1 (k)` with V = (up to 3) odd primes of x, the parity rule, and j≤6. I found 1862 instances. All 1862 pass:
  the exact Fraction identity, `den z=r²`, `(r,2p)=1`, `rad r|y`, `rad r⊆V`, and `v_l(y)=v_l(x)` on primes of w.
* **B** (§5 class rules, toy scale): T=19, primes `p≡1 (8)` in `[10^5,3·10^6]`, 4 list primes in (23,200)∖{ℓ}, and a
  simulated real character ψ with conductor in lcm(U,ℓ) (d∉{7,11,13}). I followed the note's residue rules (avoid 1,
  ℓ column, auxiliary basis, d last, product −p), found primes t_i and required coprime `(t_i−1)/2`. 60/60 built, with
  j=3 in 19 cases. In all 60: `k≡3 (4)`, every prime of m divides x, ψ(t_i)=−1 for all i, and the signs of ℓ and the
  auxiliary primes span `F₂^j`. List generation of every `F_{t_i}^×` held in 48/60. That is expected at toy scale; the
  proof handles it via the exceptional sets. Case d=ℓ (needs ℓ>19) is not exercised.
* **C** (§4 signs, toy): 12 primes `p≡1 (8)` in `[10^6,6·10^6]` with ℓ≥29, banks of primes <ℓ, a negative q≥ℓ, and h in
  the note's class. Here `(h/p)=+1` is imposed in place of h<ℓ, which is infeasible at toy scale. 12/12: `(x/q)=−1`,
  `(x/h)=1`, `(b/k)=1`, `(b/h)=−1`, every list letter `(v/k)=1`, and the four W options hit all four sign classes.
  Bank 1 generated both local groups in 11/12.

**Not checked:**
* any numerical onset, and the asymptotic analytic inputs (Burgess, (G), large sieve, BT), which I took as stated;
* the (G) provenance beyond H4_NOT_POLYLOG's own audit;
* LEAST §§5–8, SYNTHETIC P, CAP_TO_ZERO beyond the cited paragraph;
* external priority;
* the d=ℓ branch numerically;
* any toy-scale analogue of §2's exceptional-set sizes.

## Appendix — replay script (as run)

```python
import random, math, sys
from fractions import Fraction
random.seed(127)
def isprime(n):
    if n<2: return False
    for s in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%s==0: return n==s
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n); d=1
        while d==1:
            x=f(x); y=f(f(y)); d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out=None):
    if out is None: out={}
    if n==1: return out
    for s in range(2,1000):
        while n%s==0: out[s]=out.get(s,0)+1; n//=s
        if n==1: return out
    def rec(n):
        if n==1: return
        if isprime(n): out[n]=out.get(n,0)+1; return
        d=rho(n); rec(d); rec(n//d)
    rec(n); return out
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def lnr(p):
    l=2
    while jac(l,p)==1: l+=1
    return l
def val(n,l):
    v=0
    while n%l==0: n//=l; v+=1
    return v
# ---------- Part A: identity / square denominator / linkage ----------
cntA=0; okA=0
P=[p for p in range(101,20000) if p%4==1 and isprime(p)]
for p in random.sample(P,150):
    for k in range(3,120,4):
        if math.gcd(k,p)!=1: continue
        x=(p+k)//4; fx=factor(x)
        V=[v for v in fx if v>2 and math.gcd(v,k)==1]
        if not V: continue
        V=V[:3]
        others=[l for l in fx if l not in V and math.gcd(l,k)==1]
        base=1
        for v in V:
            if fx[v]%2: base*=v
        found=None
        for mask in range(1<<len(others)):
            W=base
            for i,l in enumerate(others):
                if mask>>i&1: W*=l
            # squares of V with exponents up to 6
            def rec(i,acc,js):
                if i==len(V):
                    return js if (W*acc)%k==k-1 else None
                for j in range(7):
                    r=rec(i+1,acc*V[i]**(2*j),js+[j])
                    if r: return r
                return None
            js=rec(0,1,[])
            if js is not None: found=(W,js); break
        if not found: continue
        cntA+=1
        W,js=found; w=W
        for v,j in zip(V,js): w*=v**(2*j)
        y=p*x*(1+w); assert y%k==0; y//=k
        z=Fraction(y,w)
        ok = Fraction(4,p)==Fraction(1,x)+Fraction(1,y)+1/z
        d=z.denominator; r=math.isqrt(d); ok&= r*r==d and math.gcd(r,2*p)==1
        for l in factor(r): ok&= (y%l==0) and l in V
        for l in factor(w): ok&= val(y,l)==val(x,l)
        okA+=ok
print("A identity/linkage: instances",cntA,"ok",okA)
# ---------- Part B: §5 toy construction ----------
T=19; oddU=[3,5,7,11,13,17,19]; U=4*math.prod(oddU)
def legmatch(s,sign,avoid1=True):
    c=[r for r in range(1,s) if (not avoid1 or r!=1) and (sign is None or jac(r,s)==sign)]
    return random.choice(c)
Bstats=dict(tried=0,built=0,span=0,gen=0,psi=0,cong=0)
Pb=[p for p in range(10**5,3*10**6) if p%8==1 and isprime(p)]
random.shuffle(Pb)
def gens_full(gs,t):
    for l in factor(t-1):
        if all(pow(g,(t-1)//l,t)==1 for g in gs): return False
    return True
def span_full(vecs,j):
    # vectors over F2 as bitmasks
    basis=[]
    for v in vecs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return len(basis)==j
nb=0
for p in Pb:
    if nb>=60: break
    l=lnr(p)
    # simulated exceptional character: conductor product of primes from lcm(U,l)
    cand=sorted(set(oddU+[l])-{3})
    choice=random.choice([None,'U','L'])
    if choice=='L' and l<=T: choice='U'
    if choice is None: cond=[]
    elif choice=='U': cond=sorted(random.sample([5,17,19],random.randint(1,2))+random.sample([3,7],random.randint(0,1)))
    else: cond=sorted(set(random.sample([3,5,7],random.randint(0,2))+[l]))
    chi4=random.choice([0,1]) if cond else 0
    def psi(n):
        r=(-1 if (chi4 and n%4==3) else 1)
        for s in cond: r*=jac(n,s)
        return r
    d=max(cond) if cond else None
    if d is not None and d in (7,11,13): continue  # note: d->infinity, so d not aux
    j=3 if (cond and psi(-p)==-1) else 2
    aux=[a for a in (7,11,13) if a!=l and a!=d][:j-1]
    if len(aux)<j-1: continue
    Fl=[v for v in range(23,200) if isprime(v) and v!=l]
    F=random.sample(Fl,4)
    mods=sorted(set(oddU+([l] if l>T else [])+F))
    m=4*math.prod(mods)
    mod4=[3,3,3] if j==3 else [3,1]
    Bstats['tried']+=1
    built=False
    for attempt in range(40):
        res={s:[None]*j for s in mods}
        # l column first (if l not d): choose signs of (l/t_i) for i<j freely (via residues avoiding 1)
        for s in mods:
            if s==d: continue
            for i in range(j-1):
                res[s][i]=legmatch(s,None)
        # aux columns: choose so modified columns form basis of hyperplane
        def lsign_i(i):  # (l/t_i) from residues mod l and t_i mod 4
            r=res[l][i]; return jac(r,l)*((-1) if (l%4==3 and mod4[i]==3) else 1)
        for ai,a in enumerate(aux):
            target=[1 if i==ai else 0 for i in range(j-1)]  # basis bits (1 means sign -1)
            negprod = jac(a,p)==-1
            for i in range(j-1):
                bit=target[i]
                if negprod: bit^= (1 if lsign_i(i)==-1 else 0) if l!=d else 0
                want=-1 if bit else 1
                # (a/t_i) = (t_i/a)*(-1)^{(a-1)/2 (t_i-1)/2}
                flip=-1 if (a%4==3 and mod4[i]==3) else 1
                res[a][i]=legmatch(a,want*flip)
        if d is not None:
            for i in range(j-1):
                # set residue at d to make psi(t_i)=-1
                part=(-1 if (chi4 and mod4[i]==3) else 1)
                for s in cond:
                    if s!=d: part*=jac(res[s][i],s)
                res[d][i]=legmatch(d,-part)
        # last position by product = -p
        for s in mods:
            pr=1
            for i in range(j-1): pr=pr*res[s][i]%s
            res[s][j-1]=(-p)*pow(pr,-1,s)%s
        # CRT to classes mod m
        ts=[]
        for i in range(j):
            r=mod4[i]; M=4
            for s in mods:
                a=res[s][i]; r=r+M*(( (a-r)*pow(M,-1,s))%s); M*=s
            # find prime t = r mod m
            t=r+m*random.randrange(1,10**3)
            while not isprime(t) or t in ts: t+=m
            ts.append(t)
        if any(math.gcd((ts[a]-1)//2,(ts[b]-1)//2)!=1 for a in range(j) for b in range(a+1,j)): continue
        built=True; break
    if not built: continue
    nb+=1; Bstats["built"]+=1; Bstats["j3"]=Bstats.get("j3",0)+(j==3); Bstats["dl"]=Bstats.get("dl",0)+(d==l)
    k=math.prod(ts); x=(p+k)//4
    Bstats['cong']+= ((p+k)%4==0 and all(x%s==0 for s in mods) and k%4==3)
    Bstats['psi']+= all(psi(t)==-1 for t in ts) if cond else 1
    def vec(n): return sum((1<<i) for i,t in enumerate(ts) if jac(n,t)==-1)
    Bstats['span']+= span_full([vec(l)]+[vec(a) for a in aux],j)
    Bstats['gen']+= all(gens_full(F,t) for t in ts)
print("B §5 toy:",Bstats)
# ---------- Part C: §4 toy sign algebra ----------
Cst=dict(n=0,xq=0,xh=0,bk=0,list=0,cover=0,gen1=0)
for p in random.sample([p for p in range(10**6+1,6*10**6,8) if isprime(p)],4000):
    l=lnr(p)
    if l<29 or Cst['n']>=40: continue
    small=[v for v in range(5,l) if isprime(v)]
    bank1,bank2=small[:3],small[3:6]
    F=math.prod(bank1+bank2); Ulist=[3]
    qs=[q for q in range(l,5000) if isprime(q) and jac(q,p)==-1 and all(q%v!=1 for v in bank1+bank2)]
    q=random.choice(qs)
    m=4*3*F
    # h ≡ -q mod 4, h ≡ 2 mod 3, h ≡ -p/q mod F; toy substitute for h<l: impose (h/p)=1
    r4=(-q)%4; rF=(-p)*pow(q,-1,F)%F
    r=r4; M=4
    for s,a in ((3,2),(F,rF)):
        r=r+M*(((a-r)*pow(M,-1,s))%s); M*=s
    h=r+m
    while not (isprime(h) and jac(h,p)==1 and math.gcd((q-1)//2,(h-1)//2)==1): h+=m
    k=q*h; x=(p+k)//4
    assert k%4==3 and x%F==0
    b=[v for v in bank2 if jac(v,q)==-1]
    if not b: continue
    b=b[0]; Cst['n']+=1
    Cst['xq']+= jac(x,q)==-1; Cst['xh']+= jac(x,h)==1
    Cst['bk']+= jac(b,k)==1 and jac(b,h)==-1
    Cst['list']+= all(jac(v,k)==1 for v in bank1+bank2)
    fx=factor(x); ker=math.prod(l2 for l2 in fx if fx[l2]%2)
    lk=math.prod(l2 for l2 in fx if fx[l2]%2 and l2 in bank1+bank2)
    def tog(W): return W//b if W%b==0 else W*b
    opts=[ker,tog(ker),lk,tog(lk)]
    sv={(jac(W,q),jac(W,h)) for W in opts}
    Cst['cover']+= len(sv)==4
    Cst['gen1']+= gens_full(bank1,q) and gens_full(bank1,h)
print("C §4 toy:",Cst)
```
