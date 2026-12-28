# REVIEW_EXIT_OPUSB — hostile cross-lab review (Opus) of z123 EXIT §§6–8 and the §7 p^(1/4) variant

**Reviewed:** `notes/z123/EXIT.md` at **7c69e0378** (diff `aabfde090..7c69e0378`: §0 changes and the new §§6–8), plus
the supplement diff **7c69e0378..cf24bb35c**, of which **only the §7 "Variant for shorter middle bounds"** is covered
here (the §0 Scope/Label/Triage additions for §9 and §9 itself are left to reviewer C, as directed).
**Final verdict is on cf24bb35c** (§§6–8 are word-for-word the same as at 7c69e0378 apart from the inserted variant paragraph).
Author: Astra lane (GPT). Reviewer: Claude Opus, other lab. Second specialist pass; §§1–5 were used as inputs, not re-reviewed.

## 0. Verdict

**ACCEPT-WITH-FIXES** for §§6–8 (Theorem (10)) and the §7 variant. No CLAIMED proof of ES. No major flaw found. All
required fixes are about form, label, and making the order of parameters explicit; none changes a statement.

* The lower half of (10) is elementary and correct. I replayed it on all enumerated odd returns at 15 small primes (§3 below).
* The upper half is a sound re-parametrisation of the FLOW §§3–8 cut machinery with anchor exponent δ=1/3. FLOW §§3–8 and
  MINWIND §8.1/§8.3 are used as black boxes, and they have prior cross-lab reviews. The new interface is correct as far as I
  checked line by line. That interface is the fourfold χ×parity cover and its spectral gap, the compact anchors with a
  prescribed B-run, the retention/direction tests, (12), the parameter substitution and the g-run extension bound.
* The exponent 1/6 is the honest balance point of the method. With displacement Δ=|u−√p/2|, the end excess is
  ≍Δ²/√p and the anchor supply is ≍Δ. FLOW's middle then costs p^((1−δ)/4) with δ=log Δ/log p, and Δ²/√p=p^((1−δ)/4)
  gives δ=1/3. The note should say this (fix F5). It also explains why the variant trades O(1) ends for a worse middle.
* The proposed triage needs tightening. The result is a RECORD for a **new quantity**, not an improvement of a listed
  record, and STATUS-worthiness is marginal (§5).

## 1. What was checked, line by line

**§6, the statement.** L counts the letters of γ∈C with χ(γ)=−1. A directed path's tape words are positive (respectively
negative) words, so they cannot backtrack in the tile trees, and they are therefore the reduced words of fγ, gγ. Hence
L = min{|fγ|+|gγ| : γ∈C, χ(γ)=−1}. This is a purely algebraic quantity, which made the small-p replay below exact.

**§6, lower bound (11).** The exterior pairs (u,s₀) and (w,v) satisfy 4us₀>p. Since 4us₀≡0 and p≡1 mod 4, we get
4us₀≥p+3, and so u+s₀≥⌈√(p+3)⌉. The interior runs number 4r−2 (EISEN (6)). Both claims are correct.

One point needs a sentence. §3 proves 4us₀>p for *dual O legs of T returns*, but the argument only uses an O→O leg with
H-normalised words. It therefore applies verbatim to every O return. Say so (F2). I confirmed it numerically together
with the reverse inequality (2u−1)(2s₀−1)<p that §8 uses.

**§6, cover and signs.**

* e mod 2 = (b+c)/2 mod 2. This holds on A and B. It is additive because, for odd a and even b′, a·b′≡b′ mod 4. It is also
  sign-invariant, since −b≡b mod 4 for even b.
* Θ₀ ⊇ Γ(4p).
* The characters are independent: B∈Θ gives (χ,e)=(+,1), and an element with χ=−1 exists. Hence Θ/Θ₀≅(ℤ/2)².
* Reflection z↦−z̄ preserves both χ (same top-left entry) and e mod 2, so it descends to the cover. The §7 backward arms
  need this, and the note uses it silently. Worth one clause.
* Uniform gap: Γ(4p) is a congruence subgroup of SL₂(ℤ). Selberg 3/16 gives property τ for the fixed generators A,B of
  Γ(2), and the Schreier graph on Θ₀\Γ is a quotient. This is standard, and Bourgain–Gamburd is not needed. Tape-length
  parity: e(W)≡e(X) because (p−1)b≡0 and (p−1)c/p≡0 mod 4. Correct.

**§6, T-side oddness.** The eigenvalue argument is plausible as written. I replayed it algebraically (§3 below).

**§7, arm matrix.** The identity
`B^s D A^u B^N = [p−4us, −2N(p−4us)−2s; 2u, 1−4uN]` is correct. So are `M_β(i)=β+(2N+i)/(1+4N²)` and the vertex claims.
The relative matrix has determinant p, is ≡I mod 2, and has both diagonals ≡1 mod 4, so the THREE §8 row-line criterion
applies.

* The f itinerary A^uB^N has no backtracking. The arm starts with the f letter A and the g letter B⁻¹, which are private
  at O.
* No common slit can be crossed by *any* path with positive f and negative g words. A common slit carries opposite f and g
  arrows, so a crossing that is directed on f is anti-directed on g. This is the real reason behind "no common side is
  crossed", and it would be better stated so (F3).

**§7, overlap at i (debate).** The anchor is fixed at the point i, and this forces |β−β*| ≲ y² with y=1/(1+4N²), a window
of width ≍N⁻⁴. The cell itself exists on the much wider range −1/(2N−1)<β<0, because M_β(Q) has vertices
β, β+1/(2N+1), β+1/(2N), β+1/(2N−1). The narrow window is legitimate: it only costs constants, which are ineffective
anyway. But it makes "sufficiently large p" very large. At p≈10¹² with N=3, all three i-window candidates still have
M(i)∉Q, because the deviation of M from M_β is ≍N·p^(−1/6). With N=1 all 178 candidates pass (§3). Not an error.

**§7, retention tests.**

* At the limit β₀∉ℚ the only rational row direction is (1,−2N). When m≠0 the slope −2N−m/(mβ₀+n) is irrational. So
  the limit lattice is not rational up to scaling, and it avoids all condition-2 centres.
* In the Schreier graph on rational directions, (1,0) carries the A-loop, and (1,−2N)=(1,0)·B^N lies at tree distance N
  from it. So N>l plus the §8.3 enlargement puts (1,±2N) outside B_l. Condition 3 at the limit is then a positive minimum
  over finitely many pairs (v,z), and it persists on a small β-interval.

**Order of choices (debate).** I checked that the order is consistent and non-circular:
l → §8.3 radius enlargement → N → β₀ and an interval I₁ (fixing the anchor compacts in both charts; the g point sits at
cusp height ≍4N²) → η → R → condition-2 centres → ρ → ε → I₂⊂I₁ (conditions 2 and 3 for all large p). Shrinking I₂
leaves the compacts unchanged. The note never writes this chain in one place, so a reader has to reconstruct it (F4).

**§7, counting.**

* β=−(4u/√p)(1−{p/(4u)}), and the integer step of {f(u)} is f′≍p^(−1/6) on the range. That gives ≍|I₂|·p^(1/3) usable u.
* u+s−√p=(u−√p/2)²/u+O(1)∈[2p^(1/6),8p^(1/6)]+O(1).
* Labels: the bottom row (2u,1−4uN) determines u mod p.
* Forward/backward collisions: 2(u+u′)≡16Nuu′ (mod p) determines u′ from u. A matching removes at most half of each list.

All correct, with numerical confirmation.

**§7 variant (cf24bb35c).** Δ∈[p^(1/4),2p^(1/4)] gives f(u)−√p∈[2,8]+o(1), so there are six whole phase periods. The
step is ≍p^(−1/4) and the supply is ≍p^(1/4). The limit lattices are unchanged. Confirmed numerically: range [2.00,8.00],
and 19 usable u against 20 expected at N=1.

Remark: if the variant is ever fed into FLOW §8, δ=1/4 gives T=p^(3/16+ε). FLOW's A,T<p^(0.2) then still holds, but only
for ε<1/80. No claim is made, so this is not a fix; note it if the variant is used.

**§8, (12).** The smaller retained side across a substantial cut has ≫p^(1/3) labels, because it contains either the
forward anchors inside or the backward anchors outside. MINWIND §8.1 then gives walk mass ≥|J|/4 to the other side. The
§8.3 strong paths have bounded reuse and all four determinants ≍√p. The constant-scale weight is ≫1 (FLOW §6, ¶1), and
O_l(1) walks touch common sides. Correct. The separation of the §7 direction tests (used only for (12)) from the FLOW §5
retained set (threshold η/√R) is stated correctly.

**§8, parameters.** With δ=1/3, T₀=p^(1/6+ε) and A₀=cT₀:

* E′=p^(1+ε)/A₀³=c⁻³p^(1/2−2ε), so E′/T₀=c⁻³p^(1/3−3ε)=o(p^(1/3)).
* The AB/T₀ imbalance term carries coefficient c.
* V(X)≪p^((b+2)ε)T₀B with b=64, giving p^(1/6+67ε)B.
* T₀<p^(0.2), and R^20/A₀=o(1) needs ε<1/120.

FLOW §8.5's ledger asks for ε<(1−δ)/1000=1/1500. The note only says "sufficiently small". Cite the ledger bound explicitly
(F4).

I grepped FLOW §§3–8 for every use of δ. They are B≫p^δ in (6), E/T and E′/T in (7) and (14), T=p^((1−δ)/4+ε), and the
ledger. None needs δ>9/11; that threshold enters only through FLOW §2's pressure anchors. So the substitution is legitimate.

**§8, growth.** With edge distance, every edge leaving the ball S_j has its tail at level j, so V_j−V_{j−1}≥Q_j. Every
ball that misses the backward set is substantial. If the backward set were unreachable, the reachable set would have
Q=0, which contradicts Q≫p^(1/3). Dyadic banding gives O(p^(1/6+67ε)log p) letters (edges = letters). Correct.

**§8, end runs and assembly.**

* The f exterior runs are pinned by B^N, and reflection plus reversal gives the terminal f run A^u.
* The g run extends by O(1), because s′<p/(4u−2)+1/2 and p/(4u−2)−p/(4u)≈1/2.
* Deck element (χ,e)=(−,0) gives odd winding and even tape lengths.
* Rotation to T gives t≤L/4 by (2), with t odd. Together with §3 this yields t_min=√p/2+O(p^(1/6+η)).

## 2. Failure points stressed and found not to bite

1. *Common-slit crossings on the arms.* Excluded by the opposite-arrow argument (F3), not by genericity.
2. *Circularity in the choice of the anchor interval versus R, ρ and ε.* None, given the order above.
3. *Hidden reliance of FLOW on δ>9/11 or on its O(log p)-switch anchor arms.* None. The arms are replaced by multi-source
   edge distance, and the cuts S_j are substantial by construction.
4. *Fourfold cover versus FLOW counts.* Every per-chart, crossing, cusp-pair and row-line multiplicity becomes "≤4".
   Clipped circulations lift, since U=±log p on lifted common slits. Strong connectivity is not assumed, and none is needed.
5. *Rotation at p≡5 (8).* The matrix relation, the portal names, (2) and the parity all hold on the replay (§3), using the
   displayed lift projectively.
6. *Collision of forward and backward labels.* Handled by the matching.

## 3. Independent replays (uv not needed; plain python3, ulimit −v 2 GB, each run <70 s, one process)

Scripts are reproduced in the appendix. They lived in a scratch directory outside the repository, so only this file is committed.

| check | coverage | result |
|---|---|---|
| `lmin.py`: enumerate γ∈C from f words X∈Γ₀(p) and decompose W=DXD⁻¹. Checks 4us₀>p and (2u−1)(2s₀−1)<p at both ends, \|X\|≡\|W\| mod 2, χ=(−1)^r, and (11) | p∈{13,17,29,37,41,53,61} with \|X\|≤20; p∈{73,…,113,137,149} with \|X\|≤23 (≈40k returns) | 0 violations |
| `rot.py` + driver: rotate every even/even return by (1) and test T·X′·T⁻¹ ∝ Y′. Checks positive f / negative g after reversal, portal names B…A / B…A, 4t=L−s, and t odd ⇔ χ=−1 | 860 returns at p∈{13,17,29,37,41,53,61}, including five primes ≡5 (8) | 0 failures |
| `sec7.py`: exact arm matrix (det p, diagonal ≡1 mod 4), M(i)∈Q, usable-u count, u+s−√p range, main range and variant | p=1000000000061, N∈{1,3} | counts 178/200 (main) and 19/20 (variant) at N=1; ranges [197,770] (≤8p^(1/6)=800) and [2,8]; at N=3 the finite-p deviation noted in §1 |

## 4. Required fixes (by location)

* **F1 (§0 Label; §6 Inputs).** The label says "relative to FLOW §§2–8". FLOW §2 contains the WINDSEMI §19.6 pressure
  check, the EISEN §11 Step 3 IFS anchors and Bourgain–Gamburd, and §6 itself disclaims the first two. Replace it with
  "FLOW §§3–8 cut machinery (not §2's pressure anchors), MINWIND §8.1 retention and §8.3 strong paths, EISEN §§8,12
  crossing calculus, Selberg's gap on the fourfold cover". Add "rel. EXIT §1 (rotation legality) for the t_min half".
* **F2 (§6 Lower bounds).** Add one sentence saying that §3's slope argument applies to every O→O return, not only to
  dual legs, and that (2u−1)(2s₀−1)<p is part of the same argument, since §8 relies on it.
* **F3 (§7, after "In particular no common side is crossed").** Give the reason: a common slit carries opposite f and g
  arrows, so it cannot be crossed by a path with positive f and negative g words. Also mention that reflection preserves χ
  and e mod 2, as the backward arms need.
* **F4 (§7/§8).** State the full order of constants in one place (§1 above). Cite FLOW §8.5's ε<(1−δ)/1000=1/1500. Note
  that the i-anchor confines β to a window of width ≍N⁻⁴, while the cell exists for −1/(2N−1)<β<0.
* **F5 (§6 or §8, short remark).** Record the Δ²/√p versus p^((1−δ)/4) balance that fixes the exponent 1/6, and the
  variant's trade-off.
* **F6 (notation).** In §8, B and B(S) clash with the generator B, and T₀ sits next to the portal T. In cf24bb35c, §9's
  equation tags (12a), (13) and (14) collide with §8's (12) and with "FLOW (14)". Rename them, e.g. B_cut and (15)–(17).

## 5. Triage and STATUS

* **Label:** PROVED, relative to the inputs as corrected in F1. Ineffective. Scope p≡1 (4). This is a relaxation (the odd
  winding cone), not Type II and not ES. Agreed.
* **Triage:** RECORD in the sense of a *new pointwise theorem about a quantity in a listed relaxation*. It is not an
  improved bound on any listed quantity: it says nothing better than FLOW's ν≪p^(1/23), and its byproduct ν≪p^(1/6+η) is
  weaker. Two-review requirement for published records: not applicable.
* **STATUS:** marginal by the AGENTS §3 test. If promoted, add at most one clause to the existing §1B odd-winding row:
  "least letter length of an odd return 2√p+O_η(p^(1/6+η)), i.e. ends saturate 4us>p; PROVED rel. EXIT §§6–8." Do not
  add a new row. Keep "cross-review owed" until the remaining reviewer's pass lands. WAVES gets one line. FRONTIER should
  mention it only if §9 (reviewer C) is accepted, since the combination is where it bites ("length descents must replace
  exterior runs").

## 6. Not checked

* The internal proofs of FLOW §§3–8, MINWIND §8.1 retention and §8.3, and EISEN §§8,12. These are prior cross-reviewed
  inputs and were used as black boxes, with only the δ-dependence audited.
* The transfer from Selberg's gap to combinatorial expansion. It is standard and was not re-derived.
* The cell-by-cell legality of rotated paths in EXIT §1, beyond the matrix algebra replayed above.
* EXIT §§2–5 and the cf24bb35c §9 together with its §0 additions (reviewer C).
* No priority search.

## Appendix: replay scripts (verbatim)

### lmin.py
```python
# Exact least total letter length of odd O returns at small p (algebraic: gamma in cone C).
# X positive A,B word starting/ending A, X in Gamma0(p); W=D X D^-1 must be a word in A^-1,B^-1
# starting/ending B^-1. Checks 4*u*s0>p, (2u-1)(2s0-1)<p at both ends, parity, lower bound (11).
import sys, math
A=(1,0,2,1); B=(1,-2,0,1)
def mul(M,N):
    a,b,c,d=M; e,f,g,h=N
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def decomp(M):
    # reduced word of M in Gamma(2) (projective) as list of (letter,exp), leftmost first
    a,b,c,d=M; word=[]
    while c!=0:
        if abs(a)>abs(c):
            k=round(a/(2*c))  # B^k M top row: a-2kc ... B^k=[1,-2k;0,1]
            # B^k M = [a-2kc, b-2kd; c, d]; we peel M = B^{-k} (B^k M)
            a,b=a-2*k*c,b-2*k*d; word.append(('B',-k))
        else:
            k=round(-c/(2*a))  # A^k M = [a,b; c+2ka, d+2kb]
            c,d=c+2*k*a,d+2*k*b; word.append(('A',-k))
        assert abs(a)!=abs(c)
    # now M = +-[1,b;0,1]
    if a<0: b=-b
    if b: word.append(('B',-b//2))
    # merge
    out=[]
    for l,e in word:
        if e==0: continue
        if out and out[-1][0]==l: out[-1]=(l,out[-1][1]+e)
        else: out.append((l,e))
    return [x for x in out if x[1]!=0]
def leg(a,p): 
    r=pow(a%p,(p-1)//2,p); return 1 if r==1 else -1
def run(p,Lmax):
    best={}; viol=[]; cnt=0
    # DFS over run-length encoded X: A^u1 B^v1 ... A^u_{n+1}
    sys.setrecursionlimit(10000)
    def rec(M,length,runs,last):
        nonlocal cnt
        # option: stop here if last letter A, at least one B-run
        if last=='A' and len(runs)>=3 and M[2]%p==0:
            a,b,c,d=M
            W=(a,p*b,c//p,d)
            w=decomp(W)
            if all(e<0 for _,e in w) and w[0][0]=='B' and w[-1][0]=='B':
                cnt+=1
                LW=-sum(e for _,e in w); L=length+LW
                nB=(len(runs)-1)//2; nA=(len(w)-1)//2; r2=nB+nA  # 2*nu
                chi=leg(a,p)
                u,wf=runs[0],runs[-1]; s0,v=-w[0][1],-w[-1][1]
                for (x,y) in ((u,s0),(wf,v)):
                    if not (4*x*y>p and (2*x-1)*(2*y-1)<p): viol.append((runs,w))
                if (length-LW)%2: viol.append(('parity',runs,w))
                if ((-1)**(r2//2))!=chi or r2%2: viol.append(('chi',runs,w,chi))
                r=r2//2
                lb=2*math.isqrt(p+3)+(0 if math.isqrt(p+3)**2==p+3 else 2)+4*r-2
                if L<lb: viol.append(('lb',runs,w,L,lb))
                key=(r%2, length%2)
                if L<best.get(key,(10**9,))[0]: best[key]=(L,r,runs,w)
        for nl in ('A','B'):
            if nl==last: continue
            G=A if nl=='A' else B
            P=M
            for k in range(1,Lmax-length+1):
                P=mul(P,G)
                if length+k>Lmax-2: break
                rec(P,length+k,runs+[k],nl)
    P=(1,0,0,1)
    for k in range(1,Lmax):
        P=mul(P,A); rec(P,k,[k],'A')
    return best,viol,cnt
if __name__=='__main__':
    for p in map(int,sys.argv[2:]):
        best,viol,cnt=run(p,int(sys.argv[1]))
        print(p, 'lb_r1=',2*math.ceil(math.sqrt(p+3))+2, 'returns',cnt,'viol',len(viol), viol[:2])
        for k in sorted(best): print('   (r mod2, |X| mod2)=',k,'L=',best[k][0],'r=',best[k][1],best[k][2],best[k][3])
```

### rot.py
```python
# Replay of EXIT §1 (1)-(2) and §6 parity on enumerated odd O returns with even tape lengths.
import math
from lmin import A,B,mul,decomp,leg
S=(0,-1,1,0)
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
def pw(M,k):
    P=(1,0,0,1)
    for _ in range(k%4): P=mul(P,M)
    return P
def letters(word):  # list of (name,exp) -> flat names (positive letters assumed, sign ignored)
    out=[]
    for l,e in word: out+= [l]*abs(e)
    return out
G={'A':A,'B':B}
def proj_eq(M,N):
    a,b,c,d=M; e,f,g,h=N
    return a*f==b*e and a*g==c*e and a*h==d*e and b*g==c*f and b*h==d*f and c*h==d*g and (a,b,c,d)!=(0,0,0,0)
def check(p,X,W):
    h=(p+1)//2; T=(h,h-1,h-1,h)
    fl=letters(X); gl=letters(W)
    L=len(fl)+len(gl)
    # rotated f element X' = prod_k S^(k-1) G_k^-1 S^-(k-1); g: Y' = prod_j S^j H_j S^-j
    Xp=(1,0,0,1)
    for k,n in enumerate(fl,1): Xp=mul(Xp,mul(mul(pw(S,k-1),inv(G[n])),pw(S,-(k-1)%4)))
    Yp=(1,0,0,1)
    for j,n in enumerate(gl,1): Yp=mul(Yp,mul(mul(pw(S,j),G[n]),pw(S,-j%4)))
    ok_rel=proj_eq(mul(mul(T,Xp),inv(T)),Yp)
    # reversed path: f element Xp^-1 positive, g element Yp^-1 negative
    fT=decomp(inv(Xp)); gT=decomp(inv(Yp))
    pos=all(e>0 for _,e in fT) and all(e<0 for _,e in gT)
    def cyc(w): # cyclic number of runs (switches) of a word given as runs
        n=len(w); 
        return n if w[0][0]!=w[-1][0] else n-1
    tsw=cyc(fT)+cyc(gT)
    s_int=(len(X)-1)+(len(W)-1)   # internal switches of O leg
    names=(fT[0][0],fT[-1][0],gT[0][0],gT[-1][0])
    # chi of T return: chart U0 with bottom row spanning row line of T mod p (left kernel of T)
    # find U0 in Gamma(2) with D U0 T^-1 integral: brute small search via row (h-1, -h)?? use generic: search U0 = word
    return ok_rel,pos,tsw,L-s_int,names
```

### rot_driver.py
```python
# driver used for the §1/(2)/§6-parity replay (run from the directory holding lmin.py, rot.py)
import lmin, rot
def collect(p,Lmax):
    res=[]; A,B,mul,decomp=lmin.A,lmin.B,lmin.mul,lmin.decomp
    def rec(M,length,runs,last):
        if last=='A' and len(runs)>=3 and M[2]%p==0:
            a,b,c,d=M; w=decomp((a,p*b,c//p,d))
            if all(e<0 for _,e in w) and w[0][0]=='B' and w[-1][0]=='B':
                res.append(([('A' if i%2==0 else 'B',k) for i,k in enumerate(runs)],w,lmin.leg(a,p)))
        for nl in ('A','B'):
            if nl==last: continue
            G=A if nl=='A' else B; P=M
            for k in range(1,Lmax-length-1): P=mul(P,G); rec(P,length+k,runs+[k],nl)
    P=(1,0,0,1)
    for k in range(1,Lmax): P=mul(P,A); rec(P,k,[k],'A')
    return res
for p in [13,17,29,37,41,53,61]:
    n=0; bad=[]
    for X,W,chi in collect(p,18):
        if sum(k for _,k in X)%2 or sum(e for _,e in W)%2: continue
        ok,pos,tsw,Ls,names=rot.check(p,X,W); n+=1
        if not(ok and pos and tsw==Ls and names==('B','A','B','A')): bad.append((X,W))
        if tsw%4 or ((tsw//4)%2==1)!=(chi==-1): bad.append(('parity',X,W))
    print(p,'even-even O returns checked',n,'bad',len(bad))
```

### sec7.py
```python
# Replay of EXIT §7 arithmetic at a concrete large prime: relative matrix, overlap at i, phase count, u+s.
from fractions import Fraction as Fr
import math, sys
def isprime(n):
    if n<2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%q==0: return n==q
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
p=10**12+1
while not (p%4==1 and isprime(p)): p+=4
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
sp=math.sqrt(p)
def inQ(x,y): return abs(x)<1 and (x-0.5)**2+y*y>0.25 and (x+0.5)**2+y*y>0.25
bstar=-2*N/(1+4*N*N); y0=1/(1+4*N*N)
win=0.5*y0*y0   # |x|<~y^2 keeps M(i) inside Q
print('p',p,'N',N,'beta* ',bstar,'window half-width',win)
for lo_exp,hi_mult,label in [(1/3,2,'main'),(1/4,2,'variant')]:
    lo=int(sp/2+p**lo_exp); hi=int(sp/2+hi_mult*p**lo_exp)
    cnt=0; maxexc=-1e9; minexc=1e9; badQ=0; overlap_wide=0
    for u in range(lo,hi+1):
        s=-(-p//(4*u))
        exc=u+s-sp; maxexc=max(maxexc,exc); minexc=min(minexc,exc)
        beta=(p-4*u*s)/sp
        if -1/(2*N-1)<beta<0: overlap_wide+=1
        if abs(beta-bstar)<win:
            cnt+=1
            # exact relative matrix B^s D A^u B^N
            M=(p-4*u*s, -2*N*(p-4*u*s)-2*s, 2*u, 1-4*u*N)
            assert M[0]*M[3]-M[1]*M[2]==p
            assert M[0]%4==1 and M[3]%4==1 and M[1]%2==0 and M[2]%2==0
            z=complex(0,1); w=(M[0]*z+M[1])/(M[2]*z+M[3])
            if not inQ(w.real,w.imag): badQ+=1
    ex_scale = p**(1/6) if label=='main' else 1
    print(label,'u range',hi-lo+1,'usable(i-window)',cnt,'expected~',round((hi-lo+1)*win,1),
          'badQ',badQ,'frac with any overlap',round(overlap_wide/(hi-lo+1),3),
          'u+s-sqrt p in [%.2f,%.2f]'%(minexc,maxexc),'scale',round(ex_scale,2))
```
