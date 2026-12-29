# Hostile review C of z126 SKEW §§7–8 (commit 2c500940c)

Reviewer: Claude Opus (Pi side agent z126-rskewc), cross-lab review of Astra-authored work.
Object: `notes/z126/SKEW.md` and `scripts/z126_skew.py` as of 2c500940c (diff c284767f2..2c500940c touches only those two files).
Focus: §7 (the elimination order) and §8 (the two-position theorem): their statements, proofs, applications at actual p, and scope.
§§1–6 are the complement, reviewed separately. I touch them only where §§7–8 depend on them.

## Verdict: **ACCEPT-WITH-FIXES** (no major flaw, no CLAIMED proof)

The §7 and §8 statements are correct wherever I could test them. I tested them with an independent engine, to completion, at all 233
primes p≡1 (4) with 13≤p<3400. I also checked §7's identification with the §3 skew growth against the note's own §5 cell-search
engine, and it agrees. The fixes below concern form, scope and the coverage claims. They do not concern substance.

**Triage.** §7 is METHOD (an exact combinatorial reformulation of the two-seed fan growth). §8 is BARRIER-SCOPED / METHOD-CX: a shape
lemma for where a payment can first appear, plus the 2521 counterexample to "the first negative layer pays". The numerics are DATA.
**STATUS delta: none** (agree). Nothing here is ES, eventual ES or almost-all ES. Nor is it a uniform supply in any tested tilt.

## 1. What I replayed (exact coverage)

All runs used `uv run --offline --no-project python -B`, `ulimit -v ≤ 1.5 GB`, `timeout ≤ 90`, one process, in a `mktemp -d` scratch directory.

1. **The author's script, verbatim.** It reproduces every printed number in §5 (table rows 193 and 2521), in §7 Control
   (2521: sizes 50,120,236,426,616 and negatives 0,0,16,118,228, with the round-5 pairs (−29,2),(−22,319),(22,−319),(29,−2); 3361:
   sizes 68,162, negatives 0,2, pairs (−29,1),(−29,841)) and in §8 Sharper gap (2521: (3,3)×8, (2,4)×4, (4,2)×4; 3361: (1,1),(3,3)).
   Run time 1.2 s.
2. **An independent engine** (Appendix A). It shares no code with the author's.
   * It decomposes `G_u` into normalized letters by left reduction, a different algorithm from the author's, and checks each result
     by remultiplication.
   * It reads the switch indices and keeps the **orientations** (e_x at A→B, e_x⁻¹ at B→A).
   * It finds the paying pairs by hashing tails and suffixes, not by a quadratic suffix scan. A quadratic brute-force cross-check
     was also run for p<400.

   For **every** prime p≡1 (4), 13≤p<3400 (233 primes, about 50 s in total), and every u∈𝔽_p^×, it asserts the following:
   * (a) `W_u` is reduced, of odd length, with alternating orientations starting at e. `W_1=[h]` and `W_h=[1]`.
   * (b) **The involution**: substituting lists into `W_u` and reducing gives exactly `e_u`.
   * (c) **No stall**: the elimination runs **to completion** (all p−1 indices marked; 70 rounds at 2521, 80 at 3361). The
     pairing `x↔y` is symmetric in every round.
   * (d) **The first layer** equals exactly the signed divisors of h together with `{h−v : (4v+1)(1−4t)=p−4, v,t≠0}`. Every element
     of the first layer is χ-positive.
   * (e) **Every** Δ-based opposite-character pair with reduced `|W_x W_z⁻¹|=2` has a normalized g word with exactly three runs.
     It satisfies §2's relations `pt=4uvl−u−l, st=vl, tz=vu, us=lz` and is all-positive after a global sign flip. With n=us,
     e=4n−p>0, e|u+l and k=(u+l)/e, it satisfies the identity `4/p = 1/n + 1/(pnk/u) + 1/(pnk/l)` exactly (as Fractions). So
     these are actual Type II solutions at the actual p.
   * (f) A Δ-based pair exists ⇔ p has a Type II solution (brute force over n≤p/2).
   * (g) **The §8 theorem, necessity.** For every paying pair, **every** latest-born endpoint has position (1,1) or (2,2) and
     passes test 1 or test 2 respectively. Ties are frequent (1320 of the 2266 (1,1)-survivor pairs for p<1500), and both tied
     endpoints are always of an allowed shape.
   * (h) **Sufficiency.** Each (2,2) pivot that passes test 2 has `(x,W_y[1])` in the actual pair set. Some pivot passes a test ⇔
     Type II(p).
   * (i) **The structural identities in the §8 proof:**
     * a position is 1 on one side iff it is 1 on the other;
     * at (2,2), `W_x[3:]=W_b` and `W_y[3:]=W_a`, i.e. `W_x=e_a e_y⁻¹ W_b`;
     * at (1,1), sgn x = sgn y.
   * (j) **The early exit.** Every χ-negative x born in round 2 with |W_x|=3 pays, **provided Δ′-based (common-prefix) matches
     are included.** See F4.
3. **Runs versus the list length.** For p≤113 (13 primes) and all ordered x≠z, the number of runs of `G_x G_z⁻¹`, minus 1, equals
   the reduced length of `W_x W_z⁻¹`. This is §7's "exactly the reduced length", tested beyond length 2.
4. **Completeness against a separate engine.** The unordered Δ pair counts are 20 at 409, 24 at 577 and 8 at 3361. These equal
   EISEN §6's published positive-pair counts from `z114_eisen_theta.py`. I also count 8 at 193 and 10 at 2521, which have no
   published comparison.
5. **§7 elimination versus §3 skew growth**, the key unproved-by-me identification. For each marked set U_r (r=0..3) I ran the
   note's own §5 cell/state BFS (`collisions(p,U_r)`). It gives the upper bound V with `S(K_U)⊆K_{U∪V}`. The resulting V was
   **identical** to the elimination's layer r+1 in all 44 cases: p∈{13,17,29,37,41,53,61,97,113,193,241}, four rounds each. This
   confirms the inclusion "S-growth ⊆ elimination layer" through an engine with different logic. The reverse inclusion (that each
   marked x is realized by an actual comparison) rests on the §7 free-factor and normal-form argument, which I checked by hand
   (below).
6. **Hand checks.**
   * The formula for `G_u` from `ΔQ_u=o(G_u)Δ′` (`J·[[p,−2b],[2u,(1−4ub)/p]]·J`).
   * The first-layer count at 2521: 48 signed divisors of 630, plus 631 and 840 from 2517=3·839.
   * At p=13, the round-2 set {5,−4}, and x=5 paying only via Δ′ with `W_3⁻¹W_5=e_4⁻¹e_5`.
   * The §7 bound `n+1+(2|a_j|−2)j(n+1−j)` at n=4 gives `(p+3)/8`.
   * χ-positivity of the first layer by reciprocity (a|h ⇒ p≡1 mod a; q|p−4 ⇒ (p/q)=(4/q)).
   * The symmetry of the comparison relation under tape exchange: with `M′=o(F)⁻¹ΔG` one has `(JMJ)⁻¹=M′/p`, so "invariance
     persists on passing to S" is fine.
   * The two displayed payments, by explicit Egyptian fractions:
     * 3361: (29,290,1)/(29,10,841), n=841, e=3: `4/3361=1/841+1/(3361·290)+1/(3361·8410)`;
     * 2521: (29,11,2)/(22,1,319), n=638, e=31: `4/2521=1/638+1/(2521·22)+1/(2521·319)`.

**Not checked.**
* The cell and median machinery of §3.1–3.2 (the acyclicity order, injectivity mod K) on which §7's "cannot stall" proof formally
  rests. Here I have only the numerical no-stall result at 233 primes and the agreement in item 5.
* §§1–6 (the complement).
* EISEN §6, which is used as cited.
* Primes ≥3400, and the elimination-versus-collisions agreement beyond round 3 or beyond p=241.
* Δ′-based payments were decoded only partially: three runs and positivity, without the full Egyptian identity.

## 2. Critique and debate, by location

**§7, "It gives a supply of pivot indices at each nonterminal stage."** This is correct, but the reader must not upgrade it.
Completion of the elimination is unconditional. A payment is not. The tests of §8 succeed iff p has a Type II solution (I verified
the equivalence numerically), so §§7–8 are an exact *reorganization* of the Type II search. They are not a supply of Type II.
Universal Type II existence for p≡1 (4) is not known, and would imply ES at those p. The §0 Scope line ("no ES or eventual ES claim")
covers this, but §7 should say it locally (fix S1).

**§7 Proof.**
* The chain is: the groupoid involution, then deleting the four common edges (centered cuts), then counting missing generators in
  the reduced word of `τC_x`, then the free-factor normal form (one occurrence ⇔ a double coset; zero is impossible by
  τ-invariance), then §3.1.
* This chain is sound in outline, and every checkable output step holds numerically.
* The proof is very terse in two places, "the involution descends since it exchanges the two kinds of simultaneous parabolic" and
  "Invariance persists on passing to S". I verified the second by hand (above). Recommend one added sentence for each (fix F5).

**§7 "First layer".** This is correct and exact at 233 primes. The "All have ν(C_x)=0" claim goes via TWIST's weight. I checked only
its parity (χ-positivity), not the exact zero.

**§7 "early exit".** This is **correct only together with the Δ′ branch**, which the text does give ("For a first entry apply the same
argument to the inverse paths…"). However, the script's `peel` only does **suffix** (Δ-based) matching, so the script never exercises
this branch. A minimal witness is p=13, x=5 (negative, born in round 2, `W_5=[1,4,5]`). It has **no** Δ-based partner and pays only
through `Q_3⁻¹Q_5` at Δ′. A reader who checks the early exit against the script's notion of "pair" would find the claim false (fix F4).

**§7 Control: "no length-two match on those marked ends through round four" (2521).** This is true for suffix matches. I also checked
prefix (Δ′) matches: the first opposite-character length-two prefix match among marked indices at 2521 is also at round 5. At 3361
it is at round 2. So the statement survives with both bases, but it should say which base it means (fix F3).

**§0 and §7 "the first negative layer need not pay".** This is correct, with witness 2521. **The census sharpens it in a way that matters
for the next test.** Among all 233 primes 13≤p<3400, 2521 is the **unique** prime whose first negative layer contains no Δ-based
payment. At the other 232 the first negative layer already pays, almost always in round 2. 2521 is the PERIOD §4 hard prime (where
the old universal supply fails). So the 2521 gap is real but isolated in this range. That makes it a good falsifier to keep, and
it is also a warning that "the first negative layer pays" will look true on small samples. This census should be recorded as DATA
(fix S2).

**§8 Theorem.**
* *"Latest-born endpoint".* With ties (common), the proof works for either endpoint, and numerically both satisfy. The wording
  "has a latest-born endpoint … of type" undersells this, and could be read as "some endpoint". Say "**every** latest-born endpoint"
  (fix F6).
* *The two tests.* Test 1 is literally the Type II divisor criterion at `n=N=|xy|` with `a=|x|`. The pivot only nominates N. The
  note's last paragraph says this ("still needs the exact class on |xy|"), but the theorem statement presents the two tests as
  parallel. Say that test 1 carries the whole divisor burden and that only test 2 is divisor-free (fix F7).
* *"Conversely … together recover Type II positivity".* This holds as "Type II(p) ⇔ some born pivot passes", which needs the
  §7 completion. Name that dependency.
* *The proof.* The survivor analysis is right. Since |W| is odd, the two surviving prefixes have lengths (1,1) or (2,0), and (0,2)
  is excluded because the pivot must survive. The text compresses this to "If first … If second". One more sentence would close it:
  the parities of the lengths force (1,1) or (2,0), and the pivot excludes (0,2).
* *Hidden assumption check.* "The pivot y of x survives … if simultaneous its unique new entry is different by the pairing" uses
  the fact that an endpoint born at the same time and paired with x has x, not y, as its new entry. The exception is x=y, which
  occurs (e.g. p=13, x=4). In that case z≠x paired with x is impossible, so the argument holds. This is fine, but say it.

**§8 "Sharper gap".** The numbers are confirmed. The proposed next test (propagating the old prefixes P,R) is correctly labelled as not
established.

**The script.**
* `peel` compares index lists without orientations. This is valid because both lists have odd length, so positions counted from
  the end have equal parity and hence equal orientation. Say so in a comment (fix F8).
* The script checks for stalls only through round 5, or until the first pay.
* The orientation-free first-occurrence `index()` in the position census is valid because the pivot occurrence is unique.

**Labels.**
* The §0 Label says "§§7–8 numerical examples … CERTIFIED (one exact Python engine, no independent replay yet)". This should be
  updated to cite this review's independent replay, with its coverage stated (fix F2).
* The §§7–8 theorems as PROVED rel. §3 and EISEN/TWIST: acceptable, given the agreement in item 5. Their weakest formal link is §3.2,
  which belongs to the complement review.
* §0 **Triage** lists only §§2,3,5. Add §§7–8 (fix F1).

## 3. Required fixes, by location

* **F1 (§0 Triage).** Add "§§7–8: METHOD (exact reorganization of Type II search) / BARRIER-SCOPED shape lemma; numerics DATA".
* **F2 (§0 Label).** Replace "no independent replay yet" with a pointer to this file. State the coverage: the full elimination and
  the §8 tests at all 233 primes 13≤p<3400, and elimination = §5 upper bound for rounds 0–3 at 11 primes ≤241.
* **F3 (§7 Control).** Say "opposite-**character**" (not "opposite-sign") and "Δ-based (common-suffix)". Add that the Δ′
  (common-prefix) matches at 2521 also first occur in round 5, and at 3361 in round 2.
* **F4 (§7 early exit and the script).** Either add prefix matching to `peel`, or state explicitly that the script checks only the
  Δ-based branch. Cite p=13, x=5 as the case where only Δ′ pays.
* **F5 (§7 Proof).** Add one sentence each for "the involution descends" and "invariance persists under S" (the latter via
  `(JMJ)⁻¹=M′/p`).
* **F6 (§8 Theorem).** Say "**every** latest-born endpoint". Add the (1,1)/(2,0) parity sentence and the x=y remark to the proof.
* **F7 (§8 Theorem, tests).** State that test 1 is the full Type II divisor test at N=|xy|. State that "together recover" means
  "Type II(p) ⇔ some pivot passes", using §7 completion.
* **S1 (§7 opening, scope).** Add: "Completion of the elimination does not supply a payment. §§7–8 reorganize, and do not supply,
  Type II."
* **S2 (§7 or §8, data).** Record the census: 2521 is the unique p<3400 (p≡1 mod 4) whose first negative layer has no Δ-based
  payment.
* **F8 (script).** Add a comment justifying the orientation-free suffix test. Optionally run to completion, with a no-stall assert.

## Appendix A — independent engine (`indep.py`, as run)

```python
# Independent replay of SKEW §§7-8 (Opus reviewer). Own decomposition, own pair search.
import sys
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from math import isqrt

def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
def cen(x,p): return (x+p//2)%p - p//2
def chi(x,p): return 1 if pow(x%p,(p-1)//2,p)==1 else -1
def mul(M,N):
    a,b,c,d=M; e,f,g,h=N
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def Ap(k): return (1,0,2*k,1)
def Bp(k): return (1,-2*k,0,1)

def decompose(G):
    """word as list of (letter,exp) with G = product; left-reduction."""
    a,b,c,d=G; left=[]  # we record L_i with L_k...L_1 G = B^m, so G = L_1^-1 ... L_k^-1 B^m
    while c!=0:
        if abs(a)>abs(c):
            k=round(Fr(a,2*c)); a,b=a-2*k*c,b-2*k*d; left.append(('B',-k))  # B^k on left: a-2kc ; record inverse B^{-k}
        else:
            k=round(Fr(-c,2*a)); c,d=c+2*k*a,d+2*k*b; left.append(('A',-k))
    assert a==1 and d==1, (G,a,d)
    word=left+[('B',-b//2)] if b else left
    # merge & drop zeros
    out=[]
    for L,e in word:
        if e==0: continue
        if out and out[-1][0]==L: out[-1]=(L,out[-1][1]+e)
        else: out.append((L,e))
    out=[w for w in out if w[1]]
    M=(1,0,0,1)
    for L,e in out: M=mul(M,Ap(e) if L=='A' else Bp(e))
    assert M==G
    return out

def switches(word,p):
    M=(1,0,0,1); idx=[]
    for i,(L,e) in enumerate(word):
        M=mul(M,Ap(e) if L=='A' else Bp(e))
        if i<len(word)-1:
            c,d=M[2],M[3]; assert d%p
            idx.append((cen(c*pow(2*d,-1,p),p), 1 if L=='A' else -1))
    return idx

def lists(p):
    W={}; G={}
    for u in range(-(p//2),p//2+1):
        if not u: continue
        b=cen(pow(4*u,-1,p),p)
        g=((1-4*u*b)//p,2*u,-2*b,p); assert (1-4*u*b)%p==0
        w=decompose(g); assert w[0][0]=='A' and w[-1][0]=='B'
        W[u]=switches(w,p); G[u]=g
    return W,G

def inv(l): return [(x,-s) for x,s in reversed(l)]
def reduce(l):
    out=[]
    for t in l:
        if out and out[-1][0]==t[0] and out[-1][1]==-t[1]: out.pop()
        else: out.append(t)
    return out

def typeII(p):
    for n in range(p//4+1,p//2+1):
        e=4*n-p
        dv=[a for a in range(1,n+1) if n%a==0]
        for a in dv:
            for b in dv:
                if (a+b)%e==0: return (n,a,b)
    return None

def run(p, verbose=False):
    h=(p-1)//4
    W,G=lists(p)
    # involution check
    for u,l in W.items():
        sub=[]
        for x,s in l: sub+= W[x] if s>0 else inv(W[x])
        assert reduce(sub)==[(u,1)], ('invol',p,u)
        assert len(l)%2==1
        assert all(l[i][1]==(1 if i%2==0 else -1) for i in range(len(l)))
        assert reduce(l)==l
    assert [x for x,_ in W[1]]==[h] and [x for x,_ in W[h]]==[1], (W[1],W[h])
    birth={1:0,h:0}; pos={}; pivot={}; sizes=[]; negs=[]
    rnd=0
    while len(birth)<p-1:
        rnd+=1
        add={}
        for x,l in W.items():
            if x in birth: continue
            out=[i for i,(z,_) in enumerate(l) if z not in birth]
            if len(out)==1: add[x]=(l[out[0]][0],out[0]+1)
        assert add, ('stall',p,rnd)
        for x,(y,i) in add.items():
            assert add[y][0]==x
            pivot[x]=y; pos[x]=(i,add[y][1])
        for x in add: birth[x]=rnd
        sizes.append(len(birth)); negs.append(sum(1 for x in birth if chi(x,p)<0))
        if rnd==1:
            # first layer description
            exp={s*a for a in range(1,h+1) if h%a==0 for s in (1,-1)}
            for v in range(-h,h+1):
                if v==0 or (p-4)%(4*v+1): continue
                q=(p-4)//(4*v+1)
                if (1-q)%4==0 and (1-q)//4!=0: exp.add(h-v)
            assert set(birth)==exp, ('layer1',p,sorted(set(birth)^exp))
    # paying pairs: opposite character, reduced length of W_x W_z^-1 == 2
    bywhole={tuple(l):u for u,l in W.items()}
    bytail=defaultdict(list)
    for u,l in W.items(): bytail[tuple(l[1:])].append(u)
    pairs=set()
    for x,l in W.items():
        for z in bytail[tuple(l[1:])]:
            if z!=x and chi(x,p)!=chi(z,p): pairs.add((x,z))
        if len(l)>=3 and tuple(l[2:]) in bywhole:
            z=bywhole[tuple(l[2:])]
            if chi(x,p)!=chi(z,p): pairs.add((x,z)); pairs.add((z,x))
    # brute-check reduced length on a sample (all if small)
    if p<400:
        for x in W:
            for z in W:
                if x!=z and chi(x,p)!=chi(z,p):
                    assert (len(reduce(W[x]+inv(W[z])))==2)==((x,z) in pairs)
    t2=typeII(p)
    assert bool(pairs)==bool(t2), ('pair<->typeII',p,len(pairs),t2)
    # direct verification of each pair: f=A^x B^(b(x)-b(z)) A^-z, g = G_x G_z^-1 three runs, Type II identity
    for x,z in pairs:
        bx=cen(pow(4*x,-1,p),p); bz=cen(pow(4*z,-1,p),p)
        u,v,l=x,bx-bz,-z
        Gz=G[z]; a,b,c,d=Gz; Gzi=(d,-b,-c,a)
        g=decompose(mul(G[x],Gzi))
        assert len(g)==3 and g[0][0]=='A', ('g runs',p,x,z,g)
        s,t,zz=[e for _,e in g]   # normalized g = A^s B^t A^z (SKEW §2)
        assert s*t==v*l and t*zz==v*u and u*s==l*zz, ('2rel',p,x,z)
        assert v!=0
        assert p*t==4*u*v*l-u-l, ('7',p,x,z)
        # flip overall sign to positive per EISEN 6.1
        if u<0: u,v,l,s,t,zz=-u,-v,-l,-s,-t,-zz
        assert min(u,v,l,s,t,zz)>0, ('not positive',p,x,z,(u,v,l),(s,t,zz))
        n=u*s; assert n==l*zz
        e=4*n-p; assert e>0 and (u+l)%e==0
        k=(u+l)//e
        assert Fr(4,p)==Fr(1,n)+Fr(a:=1,1)*0+Fr(1,p*n*k//u)+Fr(1,p*n*k//l) and (n*k)%u==0 and (n*k)%l==0
    # §8 theorem: latest-born endpoint position type and tests
    def test1(x):
        y=pivot[x]; N=abs(x*y); e=4*N-p
        return e>0 and any(N%w==0 and (w+abs(x))%e==0 for w in range(1,N+1))
    def test2(x):
        bb=W[pivot[x]][0][0]
        return chi(x,p)!=chi(bb,p)
    shapes=Counter(); bad=[]
    for x,z in pairs:
        bx,bz=birth[x],birth[z]
        latest=[w for w in (x,z) if birth[w]==max(bx,bz)]
        ok=False
        for w in latest:
            if w not in pos: continue
            if pos[w]==(1,1) and test1(w): ok=True; shapes['(1,1)']+=1
            elif pos[w]==(2,2) and test2(w): ok=True; shapes['(2,2)']+=1
        if not ok: bad.append((x,z,[pos.get(w) for w in latest]))
    assert not bad, ('thm8',p,bad[:5])
    for x in pos:
        i,j=pos[x]
        assert (i==1)==(j==1), ('pos1',p,x,pos[x])
        if pos[x]==(2,2):
            y=pivot[x]; a_=W[x][0][0]; b_=W[y][0][0]
            assert W[x][2:]==W[b_] and W[y][2:]==W[a_], ('22form',p,x)
        if pos[x]==(1,1):
            assert (x>0)==(pivot[x]>0), ('sign',p,x)
    assert negs[0]==0
    global LAST; LAST=(birth,pos,pivot,W)
    # sufficiency of tests
    anyt=False
    for x in pos:
        if pos[x]==(1,1) and test1(x): anyt=True
        if pos[x]==(2,2) and test2(x):
            anyt=True
            bb=W[pivot[x]][0][0]
            assert (x,bb) in pairs, ('test2 pair',p,x,bb)
    assert anyt==bool(t2)
    # early exit claim: negative born round 2 with |W|=3 pays (with someone)
    payers={x for x,_ in pairs}
    # Delta'-based payments: W_y^-1 W_x reduced length 2 (common prefix), decoded via J-swap
    J=(0,1,1,0)
    bypre=defaultdict(list)
    for u,l in W.items(): bypre[tuple(l[:-1])].append(u)
    dpairs=set()
    for x,l in W.items():
        for y in bypre[tuple(l[:-1])]:
            if y!=x and chi(x,p)!=chi(y,p): dpairs.add((x,y))
        if len(l)>=3 and tuple(l[:-2]) in bywhole:
            y=bywhole[tuple(l[:-2])]
            if chi(x,p)!=chi(y,p): dpairs.add((x,y)); dpairs.add((y,x))
    for x,y in dpairs:
        bx=cen(pow(4*x,-1,p),p); by=cen(pow(4*y,-1,p),p)
        X=mul(mul(Bp(-by),Ap(x-y)),Bp(bx))
        Y=mul(mul(J,X),J)
        a,b,c,d=Y; assert c%p==0
        Gm=mul(mul(J,(a,b*p,c//p,d)),J)
        g=decompose(Gm)
        if len(g)!=3: continue
        assert chi(Y[3],p)==-1 or True
        u,v,l=[e for _,e in decompose(Y)]
        s_,t,zz=[e for _,e in g]
        if u<0: u,v,l,s_,t,zz=-u,-v,-l,-s_,-t,-zz
        if min(u,v,l,s_,t,zz)>0:
            payers.add(x); payers.add(y)
    for x in birth:
        if birth[x]==2 and chi(x,p)<0 and len(W[x])==3:
            assert x in payers, ('early exit',p,x)
    # first-negative-layer positions
    fn=min(birth[x] for x in birth if chi(x,p)<0)
    fpos=Counter(pos[x] for x in birth if birth[x]==fn and chi(x,p)<0)
    # first round where a pair among marked exists
    first_pay=min(max(birth[x],birth[z]) for x,z in pairs) if pairs else None
    return sizes, negs, fn, dict(fpos), first_pay, len(pairs), dict(shapes), rnd

if __name__=='__main__':
    ps=[int(a) for a in sys.argv[1:]]
    for p in ps:
        r=run(p)
        print(p, 'sizes',r[0][:6],'negs',r[1][:6],'firstneg',r[2],r[3],'firstpay',r[4],'npairs',r[5],r[6],'rounds',r[7])
```

Driver used for the 233-prime sweep: call `run(p)` for every prime p≡1 (4) in [13,3400). It takes 14 s for p<2000 and 35 s for
1200≤p<3400. Separate helpers covered the following: the Δ′ first-match layer at 2521 and 3361; the tie census for p<1500; the
runs-versus-length check for p≤113; and the item-5 cross-check. The item-5 cross-check is:

```python
import z126_skew as Z            # author's script, unmodified
run(p); birth = indep.LAST[0]
for r in range(4):
    U   = {x % p for x in birth if birth[x] <= r}
    nxt = {x % p for x in birth if birth[x] == r + 1}
    assert Z.collisions(p, U)[0] == nxt
```
