# REVIEW_CURL_OPUS — independent hostile review of `notes/z123/CURL.md` at `b59c1d8ad`

Reviewer: Claude Opus (cross-lab; the author lane is Astra). Object: `git show b59c1d8ad:notes/z123/CURL.md`. The diff
`d9d8e4c6e..b59c1d8ad` touches only that note (121 lines). There are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor or expository. I found no mathematical error in a main deduction.
No CLAIMED proof of ES is made or implied. The note's own triage, **NULL for ES forcing**, is correct, and so is its
STATUS delta of *none*.

## 1. What the note proves, restated

* **§1.** θ(M)=arg(a+d+i(c−b)) increases strictly, by less than π, on all four step types. These are f steps (right
  multiplication by A or B) and g steps (left multiplication by A or B). Its periods are 2πν. The shortest-angle
  potential h gives integral slacks σ≥0. The Fricke star transposes M.
* **§2.**
  * *Full index.* In-sector count k: Σ(k−1)=p−3, every k≤2, and exactly one saddle in each regular f tile and in each
    regular g tile.
  * *Tight index (4).* Σ_{M≠D}(t−1)+b+j=p−2.
  * *Component rule.* t counts the components of the shortest word pairs, two pairs being joined when they share a
    last letter on one tape.
* **§3.** If the lifted angle is at most π, each tape has at most two runs. For the two-run family (5), the angle is
  at most π exactly when U+V≥0.
* **§4.** The cells with 0<h≤π and t>1 are in bijection with adjacent divisors of n_E=(p+E)/4 in one residue class mod
  E, where E≡3 (4). At these cells t=2, h<π, and there are exactly two shortest pairs.
* **§5.** Such a tie lies on a degree-one O-return iff n_E has a divisor w≡−u mod E.

## 2. Line-by-line audit

### §1: the polar angle
* **Monotonicity: verified by hand.**
  * The cross products of the start vector with the increment are 2(p+b²+d²) for right A and 2(p+a²+c²) for right B.
  * For left A the increment is (2b,2a) and the cross product is 2(p+a²+b²). For left B the increment is (−2c,2d) and
    the cross product is 2(p+c²+d²).
  * Along a straight segment the cross product with the derivative is constant, so the angle rises strictly and by less
    than π.
  * The vector never vanishes, because (a+d)²+(c−b)²=(a−d)²+(b+c)²+4p.
* **Closedness on diamonds: correct.** The homotopy is A′(s)·N·A(t) in GL₂⁺(ℝ).
* **Periods: verified.**
  * The polar vector and the first column have positive dot product, a²+c²+p, so they give the same lifted degree.
  * D preserves the open half-turn intervals.
  * With WINDSEMI §6 (s=Ω on lifted words) and Ω=(Φ+2e)/3 with e=α+β, EISEN (5) gives Ω(X)−Ω(Y)=4ν.
  * The orientation is consistent: directed circuits get ν≥1. This *strengthens* EISEN §10's ν≥0 to ν>0 for free.
* **Numerical check: agrees.** h(M)≡θ(M) mod 2π, σ is integral, and m=1 at every tested prime (Type II exists there).
* **Fricke: verified numerically.** At p=13, 61 and 409 the shortest-return distance M→O equals h(Mᵀ) for every cell.
  So the formula (h(M)+h(Mᵀ))/2π holds.
* **Unstated fact behind the F4 aside.** θ(M)=π iff M=Mᵀ and tr M<0. The symmetric-cell remark and the F4 aside rest
  on this, but the note never says it (fix F5).

### §2: the indices
* **Euler identity: verified.**
  * χ(Y)=−(p+1). Compactifying the 6 cusps and removing two tree neighbourhoods gives χ(Z)=3−p.
  * Σk=L−C, because the link graph in each cell is a path forest with incoming edges as vertices.
* **The tile argument holds.**
  * Exactly four exceptional f tiles exist, by four distinct mod-p lines, each tile with one G-type vertex.
  * In a regular tile all four sides are private. Each corner has opposite signs; I checked this on the base
    quadrangle, which reads out, in, out, in.
  * The private g chords end in the open sides, since G-type ends cannot be F-type vertices.
  * Adding a chord adds +2 sign changes and +1 cell. I rechecked the case of a chord that crosses earlier chords: each
    cell split is independent.
  * So each regular tile contributes exactly 1 to Σ(k−1), and since k≥1, k≤2 follows.
* **Saddle orientation: symmetric.** Out-sector counts equal in-sector counts at every cell I tested (p=13, 409). This is
  expected, since every both-out corner is a crossing. The tight count t is *not* orientation-symmetric, which is fine.
* **Tight index (4): algebra correct.**
  * Each support segment starts either at a source (b) or at a crossing. A met crossing has at least one outgoing
    support segment, by conservation. Hence l=b+c+j.
  * The tight graph is a subforest with L−l vertices and C−c links. With t(D)=0 this gives (4).
  * The "mass (p−1)/2" is the boundary-circle period of the class (EISEN §§5,8,10). I did not recompute it.
* **Component rule: logic acceptable.**
  * Suppose a pair has both last edges. Then the fourth cell is feasible by LOAN §2's inverted rectangle, and the slits
    cross because all four quadrant intersections are nonempty. The diamond is fully tight, since every realization of
    a shortest pair is shortest. Then t≤2, because each cell has at most one incoming edge per (tape, letter); I
    asserted and checked this.
  * The joining step uses the median construction. The f median lies on the tree geodesic from each start to the
    terminal, so the concatenations are reduced and directed.
* **Caveat on the component rule.** It inherits LOAN §2's interval monotonicity. That step was checked "only for
  plausibility" in REVIEW_LOAN_OPUS. My numerics corroborate the rule only in the range h≤π (fix F6).

### §3: the first half-turn
* **(5) recomputed by hand.** M=A^j B^s D A^u B^i equals [−E,−2V;2U,−Q] as stated. In the rearranged homotopy the skew
  c−b is 2(σ+τ) and then 2(u+s)−2E(i′+j′); the bilinear term cancels. The reasoning that the lift stays within [0,π]
  or exceeds π is sound, given monotonicity on every step.
* **Third-run exclusion, case i,j≥1: correct.** It needs U≥0 when U≥V, which follows from U+V≥0 but is not stated
  (fix F2).
* **Third-run exclusion, case j=0.**
  * The chart [−E−4F,−2F;−2k,−Q] is correct. So are the four images 2F/Q, (E+4F)/2k, (E+2F)/(2k−Q) and (E+6F)/(2k+Q),
    and each exceeds 1 given F≥k and Q>k>Q/2. The bound k>Q/2 uses u≤(Q+1)/4.
  * A quadrangle with all vertices in (1,∞) is disjoint from Q₀; in the Klein model this is a separating axis.
  * **Wrong justification.** "E>−F as s is positive" is the wrong reason when E>0 and i≥2, where E+F=s−(i−1)E. The
    inequality still holds, because F≥k>0 gives E+F>F>0 for E>0, and s>0 covers E≤0 (fix F1).
* **Empty-tape case and tape exchange.** The empty-tape case follows from the SWITCH §2 portal geometry. The tape
  exchange M↦[a,−c;−b,d] fixes θ; numerically it maps cells to cells and preserves h at p=13, 61 and 409.

### §4: ties through π
* **Types.** d=1 holds exactly for the pure (A,A) and empty-tape types, and Q>0 otherwise. I checked all three
  sub-cases.
* **Matching (B,A) with (A,B).** This gives uz=xs=n_E, x=u+jE, z=s+iE and iu=js, and det gives p=EQ+4su. All checked.
* **The E<0 exclusion: correct.** The images 2s/Q, K/2u, (2s−K)/(Q−2u) and (2s+K)/(2u+Q) all lie in [0,1], using
  Q≥4max(u,s)−1 and K<min(u,s). The quadrangle then lies under the semicircle on [0,1].
* **Units.** gcd(n_E,E) divides p and E<p.
* **Converse.** Overlap holds because M(0)>0>M(∞).
* **(B,B) pairs correspond exactly to intermediate entries.** Q″=Q is forced by the determinant, and I checked this.
  So adjacency of the two entries is exactly the condition t=2.
* **Examples.** All 409 examples are hand-checked and replayed. At E=7, n=104 the class-6 pair (13,104) is paid by
  the divisors 1 and 8 in class 1. E=3 with n=103 is unpaid. E=135 with n=136 is unpaid, since 134 does not divide 136.

### §5: the opposite sign
* **Correct.** The reflected reverse of the continuation, (A^wB^k, A^yB^l), lands on [−E,2s;−2u,−Q] by (5). This gives
  wy=n_E, w=lE−u and y=kE−s. The converse works because the reflected matrix overlaps (M′(0)<0<M′(∞)).
* **Implicit step.** The note does not state *why* the prefix of a degree-one return through M must be one of the two
  shortest pairs. The reason: it is less than 2π, it is ≡h mod 2π, and h<π (fix F3).
* **What §5 actually says (substance, fix F4).** The paid condition {u,w | n_E, u+w≡0 mod E} is the **classical** E-level
  Type II witness: 4/p−1/n_E=E/(pn_E) splits as a sum of two unit fractions with denominators divisible by p, using
  u,w. §5 therefore says only that a tie is paid iff a classical witness *passes through that u*. It is also close kin
  to the MINWIND §5 "double divisor" event: q=E, H=n_E, and divisors in both classes ±u. Neither relation is cited. This
  is a framing omission, not an error.

## 3. Independent replay (exact geometry, one engine, this review only)
The engine builds the full directed overlap graph by breadth-first search on relative matrices from D.
* **Overlap** is tested exactly: images of the vertices of Q₀ go to the Klein disk by the rational map
  x↦((n²−d²),2nd,n²+d²), and the separating-axis test uses integer 3×3 orientation determinants. An edge M→MG
  (f step) or M→GM (g step) exists iff both cells overlap; adjacency follows by convexity of the hexagon, and common
  slits are excluded automatically.
* **Links** are bottom cells that exist; all four quadrants nonempty implies the slits cross.
* **Tiles:** the f tile is ker M mod p and the g tile is the left kernel. A tile is exceptional iff that line is one of
  ⟨(0,1)⟩, ⟨(1,1)⟩, ⟨(1,0)⟩ or ⟨(−1,1)⟩.
* **h** comes from Dijkstra in floating point, with σ checked integral to 1e−6.

Results:

| check | primes | result |
|---|---|---|
| V−L+C=3−p; Σ(k−1)=p−3; max k=2 | 5,13,17,29,37,41,53,61,73,89,97,101,409,3361 | all hold. At 3361: V=233702, 3358 saddles |
| exactly 1 saddle per regular f tile *and* per regular g tile, 0 in the exceptional tiles | same | all hold |
| in-sector count = out-sector count | 13, 409 | holds |
| σ integral, h≡θ mod 2π, m=1 | all above | hold |
| every shortest pair with h≤π has ≤2 runs per tape | all above | 0 violations |
| {t>1, 0<h≤π} = predicted adjacent-divisor matrices | all above | equal. Counts: 0 at 5,17,41; 7 at 409; 32 at 3361 |
| t=2 and exactly 2 shortest pairs at each tie | all above | hold |
| §5: h(M)+dist(M→O)=2π ⟺ some w≡−u mod E divides n_E | all ties above | all agree. Paid: 2/7 at 409, 1/32 at 3361 |
| t≤2 at all cells (not claimed) | 13, 409 | holds (240 cells with t=2 at 409) |
| F4 aside: a symmetric cell with tr<0 and h=π | 409, 3361 | 6 at 409 (II₁ present); 0 at 3361, where the minimum symmetric degree is 3 (II₁ zero) |

Resources: one process, under 400 MB and 12 s at 3361 (`ulimit -v`, `timeout`). The script is in the appendix.

**Not checked.**
* The mass (p−1)/2 and the separate values of b and j in (4). Only b+j=p−2−Σ(t−1) follows from my counts, and that is
  algebraically forced.
* The component rule beyond h≤π.
* The upstream inputs: EISEN (5) and §8 strong connectivity, WINDSEMI §6, LOAN §2 monotonicity, SWITCH portal lemma.
* Priority, beyond the remarks in fix F4.
* Primes above 3361, and any composite level.

## 4. Pressure and relevance (debate)
* **The full index is topological.** It is Poincaré–Hopf, or Novikov, for a nowhere-vanishing closed 1-form with flow
  from one boundary circle to the other. It gives #saddles=−χ(Z)=p−3 whether or not Type II exists. It cannot exert
  pressure towards payment; the note does not claim that it does.
* **The half-turn inventory is a tiny slice.** It holds 7 of the 240 tight-excess cells at 409 and 32 of the 2011 at
  3361. The inventory is purely same-class divisor collisions, and payment needs an opposite-class divisor of the
  *same* n_E, which is exactly the classical problem at that E. So the "Gap" paragraph is accurate and, if anything,
  understated.
* **Ties are not universal.** None exist at 5, 17 or 41, so ties alone cannot serve as a universal pivot.
* **One useful tool.** The polar potential is strict on all four step types, unlike the first-column angle of WINDSEMI
  §6, which is flat on right B. It also makes the Fricke centres the θ=π level set. It may be worth one line in
  FRONTIER as a tool, at the orchestrator's discretion.

## 5. Required fixes (all minor)
* **F1 (§3, case j=0).** Replace "E>−F as s is positive" with: "since F≥k>0, E+F>0 when E>0; when E≤0, E+F=s−(i−1)E≥s>0."
* **F2 (§3, case i,j≥1).** Add "(U≥V and U+V≥0 give U≥0)" before Q>2U, and the symmetric statement for V.
* **F3 (§5, first paragraph).** State the reason the prefix is one of the two shortest pairs: any prefix of a degree-one
  return to M is <2π and ≡h(M) mod 2π, and h(M)<π.
* **F4 (§5 and §0 Result).** Say that the paid condition is the classical E-level Type II witness, using u and w, and
  cite MINWIND §5's double-divisor event as its relative. "Requires an opposite divisor" adds no arithmetic beyond
  fixing u.
* **F5 (§1 and the F4 screen).** State θ(M)=π ⟺ M=Mᵀ with tr<0, so that h(M)=π at a cell gives II₁. Rewrite the
  cryptic F4 screen sentence about 3361 accordingly: 3361 is a II₁ zero, so no cell there has h=π.
* **F6 (Label/Review).**
  * Note that §2's component rule inherits LOAN §2's rectangle monotonicity, which was reviewed only for plausibility.
  * Update the `Review:` line to this file.
  * Optionally point to this appendix as an independent replay.
* **F7 (form).**
  * Make the §0 Result a single sentence, per AGENTS.
  * Rename the §3 auxiliary k=Q−u, which clashes with k(M) and with the §5 exponent k.
  * In §4, replace "every hard prime" with the exact condition "every p≡1 (12)", and say that ties can be absent
    altogether (e.g. 5, 17, 41).

**Triage.** I agree with NULL for ES forcing. The geometric lemmas are correct and modestly useful; they could go in
WAVES, with an optional FRONTIER §6 line if a dead end is declared ("first-half-turn ties = same-class divisor pairs;
payment = classical E-witness"). There is no STATUS change. If the polar potential is used downstream, cite §1–§2 as
PROVED (rel. the listed inputs) with this review.

## Appendix: replay script (`graph.py` + `check.py`, run as `ulimit -v 2500000; timeout 120 uv run --offline --no-project python check.py 13 409 3361`)
```python
# ---- graph.py ----
# Independent replay for CURL review: build full directed overlap graph from D by BFS on relative matrices.
import sys, math, heapq
from fractions import Fraction
from collections import defaultdict
A=((1,0),(2,1)); B=((1,-2),(0,1))
def mul(X,Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
def pt(n,d):
    return (n*n-d*d, 2*n*d, n*n+d*d)
def orient(P,Q,R):
    return (P[0]*(Q[1]*R[2]-Q[2]*R[1]) - P[1]*(Q[0]*R[2]-Q[2]*R[0]) + P[2]*(Q[0]*R[1]-Q[1]*R[0]))
V0=[(-1,1),(0,1),(1,1),(1,0)]
Q0=[pt(*v) for v in V0]
def img(M):
    out=[]
    for (n,d) in V0:
        a=M[0][0]*n+M[0][1]*d; c=M[1][0]*n+M[1][1]*d
        out.append(pt(a,c))
    return out
def sep(P,Qs):
    s=orient(P[0],P[1],P[2]); s=1 if s>0 else -1
    for i in range(4):
        a,b=P[i],P[(i+1)%4]
        if all(s*orient(a,b,v)<=0 for v in Qs): return True
    return False
def overlap(M):
    P=img(M)
    return not (sep(Q0,P) or sep(P,Q0))
def polar(M):
    return math.atan2(M[1][0]-M[0][1], M[0][0]+M[1][1])
def build(p):
    D=((p,0),(0,1))
    cells={D:0}; order=[D]; edges=[]  # (src,dst,tape,letter)
    i=0
    while i<len(order):
        M=order[i]; i+=1
        for tape,L in (('f','A'),('f','B'),('g','A'),('g','B')):
            G=A if L=='A' else B
            N=mul(M,G) if tape=='f' else mul(G,M)
            if overlap(N):
                if N not in cells: cells[N]=len(order); order.append(N)
                edges.append((M,N,tape,L))
    return D,order,edges
def delta(M,N):
    d=polar(N)-polar(M)
    while d<=0: d+=2*math.pi
    while d>=math.pi: d-=2*math.pi  # should land in (0,pi)
    assert 0<d<math.pi, d
    return d
# ---- check.py ----
import sys, math, heapq
sys.path.insert(0,'/tmp/curlrev')
from graph import *
def inv(M):
    return ((M[1][1],-M[0][1]),(-M[1][0],M[0][0]))
def run(p):
    D,cells,edges=build(p)
    inc=defaultdict(list); out=defaultdict(list)
    for e in edges: inc[e[1]].append(e); out[e[0]].append(e)
    cellset=set(cells)
    # labels unique per cell?
    for M in cells:
        labs=[(e[2],e[3]) for e in inc[M]]; assert len(labs)==len(set(labs))
        assert out[M] and inc[M]
    # links: f-incoming from L1 (M=L1*G) and g-incoming (M=G'*L2); bottom N=G'^-1 M G^-1
    def links(M,okedge=None):
        fs=[e for e in inc[M] if e[2]=='f']; gs=[e for e in inc[M] if e[2]=='g']
        res=[]
        for ef in fs:
            for eg in gs:
                G=A if ef[3]=='A' else B; Gp=A if eg[3]=='A' else B
                N=mul(mul(inv(Gp),M),inv(G))
                if N in cellset:
                    res.append((ef,eg,N))
        return res
    Ccount=0; ksum=0; saddles=[]
    for M in cells:
        lk=links(M); Ccount+=len(lk)
        k=len(inc[M])-len(lk); assert k>=1
        # forest check: at most 4 vertices; links bipartite f-g; path => no cycle: cycle needs 2f+2g all linked =4 links
        assert len(lk)<4
        if k>=2: saddles.append((M,k))
    V=len(cells); L=len(edges)
    print(f"p={p} V={V} L={L} C={Ccount} V-L+C={V-L+Ccount} (expect {3-p})  sum(k-1)={L-Ccount-V} (expect {p-3})  maxk={max(k for _,k in saddles) if saddles else 1} #saddles={len(saddles)}")
    # tile labels: f tile = ker M mod p line; g tile = left kernel
    def line(v):
        x,y=v[0]%p,v[1]%p
        if y: return (x*pow(y,-1,p)%p,1)
        return (1,0)
    def fker(M):
        a,b,c,d=M[0][0],M[0][1],M[1][0],M[1][1]
        # kernel mod p: (b,-a) or (d,-c)
        v=(b,-a) if (a%p or b%p) else (d,-c)
        return line(v)
    def gker(M):
        a,b,c,d=M[0][0],M[0][1],M[1][0],M[1][1]
        v=(c,-a) if (a%p or c%p) else (d,-b)
        return line(v)
    exc={line(v) for v in [(0,1),(1,1),(1,0),(-1,1)]}
    ftiles=defaultdict(int); gtiles=defaultdict(int)
    for M in cells: ftiles[fker(M)]+=0; gtiles[gker(M)]+=0
    for M,k in saddles: ftiles[fker(M)]+=1; gtiles[gker(M)]+=1
    print("  #ftiles",len(ftiles),"#gtiles",len(gtiles),
          " f: regular saddle counts",sorted(set(v for t,v in ftiles.items() if t not in exc)),"exceptional",sorted(v for t,v in ftiles.items() if t in exc),
          " g: regular",sorted(set(v for t,v in gtiles.items() if t not in exc)),"exceptional",sorted(v for t,v in gtiles.items() if t in exc))
    # shortest potentials
    h={M:math.inf for M in cells}; h[D]=0.0; pq=[(0.0,cells.index(D) if False else 0,D)]
    cnt=0; pq=[(0.0,0,D)]
    while pq:
        dd,_,M=heapq.heappop(pq)
        if dd>h[M]+1e-12: continue
        for e in out[M]:
            N=e[1]; nd=dd+delta(M,N)
            if nd<h[N]-1e-9:
                h[N]=nd; cnt+=1; heapq.heappush(pq,(nd,cnt,N))
    sig={}
    for e in edges:
        s=(h[e[0]]+delta(e[0],e[1])-h[e[1]])/(2*math.pi)
        r=round(s); assert abs(s-r)<1e-6 and r>=0,(s); sig[e]=r
    # m = min slack into O
    m=min(sig[e] for e in inc[D]); print("  min return degree m =",m)
    # check h(M) mod 2pi == polar(M)
    for M in cells:
        z=(h[M]-polar(M))/(2*math.pi); assert abs(z-round(z))<1e-6
    # tight index
    tsum=0; tvals={}
    for M in cells:
        ti=[e for e in inc[M] if sig[e]==0]
        lk=[x for x in links(M) if sig[x[0]]==0 and sig[x[1]]==0]
        full=[]
        for ef,eg,N in lk:
            # bottom edges N->L1 , N->L2 tight?
            L1=ef[0]; L2=eg[0]
            e1=[e for e in out[N] if e[1]==L2 and e[2]=='f' and e[3]==ef[3]]
            e2=[e for e in out[N] if e[1]==L1 and e[2]=='g' and e[3]==eg[3]]
            assert len(e1)==1 and len(e2)==1
            if sig[e1[0]]==0 and sig[e2[0]]==0: full.append(1)
        tvals[M]=len(ti)-len(full)
    from collections import Counter
    # out-sector count: outgoing edges minus bottom links
    kout={}
    for M in cells:
        fo=[e for e in out[M] if e[2]=='f']; go=[e for e in out[M] if e[2]=='g']
        lk=0
        for ef in fo:
            for eg in go:
                G=A if ef[3]=='A' else B; Gp=A if eg[3]=='A' else B
                if mul(mul(Gp,M),G) in cellset: lk+=1
        kout[M]=len(out[M])-lk
    kin={M:len(inc[M])-len(links(M)) for M in cells}
    print("  in-saddles == out-saddles:", all(kin[M]==kout[M] for M in cells), " t distribution:",sorted(Counter(tvals.values()).items()))
    assert tvals[D]==0 and all(tvals[M]>=1 for M in cells if M!=D)
    l=sum(1 for e in edges if sig[e]>0)
    # crossings met by support: count links (diamonds) not fully tight
    print("  sum_{M!=D}(t-1) =",sum(tvals[M]-1 for M in cells if M!=D)," l=",l)
    # ---- first half turn ----
    half=[M for M in cells if 0<h[M]<=math.pi+1e-9]
    ties={M for M in half if tvals[M]>1}
    # prediction
    pred={}
    for E in range(3,p,4):
        if (p+E)%4: continue
        n=(p+E)//4
        divs=[d for d in range(1,n+1) if n%d==0]
        cls=defaultdict(list)
        for d in divs: cls[d%E].append(d)
        for r,lst in cls.items():
            for u,x in zip(lst,lst[1:]):
                s=n//x; z=n//u; i=(z-s)//E; Q=4*i*u-1
                Mm=((-E,-2*s),(2*u,-Q))
                paid=any(n%w==0 and (w+u)%E==0 for w in divs)
                pred[Mm]=(E,u,x,paid)
    print("  #cells h<=pi:",len(half)," #ties:",len(ties)," #predicted:",len(pred)," equal:",ties==set(pred))
    if ties!=set(pred):
        print("   ties-pred",[ (M,h[M]) for M in ties-set(pred)][:5]); print("   pred-ties",list(set(pred)-ties)[:5], [M in cellset for M in list(set(pred)-ties)[:5]])
    # t values ==2 at ties
    assert all(tvals[M]==2 for M in ties)
    # word pairs: enumerate shortest pairs at half cells via tight DAG, check runs<=2
    # run-length encode words
    def push(w,L):
        if w and w[-1][0]==L: return w[:-1]+((L,w[-1][1]+1),)
        return w+((L,1),)
    pairs={D:{((),())}}
    for M in sorted(half,key=lambda M:h[M]):
        S=set()
        for e in inc[M]:
            if sig[e]==0:
                for (fw,gw) in pairs[e[0]]:
                    S.add((push(fw,e[3]),gw) if e[2]=='f' else (fw,push(gw,e[3])))
        pairs[M]=S
    bad=0; mx=0
    for M in half:
        for fw,gw in pairs[M]:
            if len(fw)>2 or len(gw)>2: bad+=1
            mx=max(mx,len(pairs[M]))
    print("  half-turn pairs with >2 runs on a tape (raw g letters):",bad," max #pairs at a cell:",mx)
    # check cells at ties have exactly two shortest pairs
    print("  ties with exactly 2 shortest pairs:",sum(1 for M in ties if len(pairs[M])==2),"/",len(ties))
    # section 5: degree-one return through tie iff h(M)+dist(M,O)=2pi
    # reverse dijkstra to D
    rin=defaultdict(list)
    for e in edges: rin[e[1]].append(e)
    dist={M:math.inf for M in cells}; dist[D]=0.0; pq=[(0.0,0,D)]; cnt=0
    while pq:
        dd,_,M=heapq.heappop(pq)
        if dd>dist[M]+1e-12: continue
        for e in rin[M]:
            N=e[0]; nd=dd+delta(N,M)
            if nd<dist[N]-1e-9: dist[N]=nd; cnt+=1; heapq.heappush(pq,(nd,cnt,N))
    agree=0; dis=[]
    for M in ties:
        deg1=abs(h[M]+dist[M]-2*math.pi)<1e-6
        if deg1==pred[M][3]: agree+=1
        else: dis.append((M,pred[M]))
    npaid=sum(1 for M in ties if pred[M][3])
    if p in (409,): print("   ties (E,u,x,paid):",sorted(pred[M] for M in ties))
    print("  sec5 agreement:",agree,"/",len(ties)," paid ties:",npaid, dis[:3])
    T=lambda M:((M[0][0],M[1][0]),(M[0][1],M[1][1]))
    X=lambda M:((M[0][0],-M[1][0]),(-M[0][1],M[1][1]))
    fr=max(abs(dist[M]-h[T(M)]) for M in cells)
    tx=all(X(M) in cellset and abs(h[X(M)]-h[M])<1e-9 for M in cells)
    # theta=pi exactly <=> symmetric with negative trace
    sym=[M for M in cells if M[0][1]==M[1][0] and M[0][0]+M[1][1]<0]
    pi_sym=[M for M in sym if abs(h[M]-math.pi)<1e-9]
    print("  symmetric cells with h==pi (=> II_1):",len(pi_sym), " min h/pi over neg sym cells:", min(h[M] for M in sym)/math.pi if sym else None)
    print("  Fricke max|dist(M->O)-h(M^T)| =",fr," tape-exchange preserves cells and h:",tx, " #sym neg-trace cells",len(sym))
    # Fricke: transposes are cells
    assert all(((M[0][0],M[1][0]),(M[0][1],M[1][1])) in cellset for M in cells)
    return
if __name__=="__main__":
    for p in map(int,sys.argv[1:]): run(p)
```
