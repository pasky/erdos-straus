# REVIEW_ORDER_OPUSF — hostile cross-model review of the ORDER §5 K4-anchor sharpening (`8708ace59`)

Reviewer: Claude Opus (side agent z127-rorderf), independent of the Astra author. Object: `git show 8708ace59:notes/z127/ORDER.md`,
diff `a7d9989d5..8708ace59` (12 added lines in §5, "Sharpening: no reduction hypothesis on K4"; the diff has no scripts or data).
I read §5 (setup, steps 1–3, chambers, one black cut, the K4 base (7)) only as far as the sharpening uses it.

**Verdict: ACCEPT-WITH-FIXES.** The deduction is correct as stated. It really does test the **original** cost-one K4 leg,
not only the reduced one, provided §5 steps 1–3 hold. Its ν=1 K4 case check is exhaustive and agrees with an exact replay.
The fixes below concern form and scope; none is substantive. No CLAIMED proof, no major flaw. Triage: NULL (structural), at
most a one-line BARRIER-SCOPED merge; STATUS delta none (I agree).

## 1. The logical skeleton, checked

Claim: in the W₂-orbit (all mirrors of §4, including T) of the terminal edge of a given cost-one cross leg K, with α fixed,
there is a directed cost-one O-return iff K's long tape (u,v,w,t) satisfies (7), `u|wt or t|uv`.

* (⇐) needs no reduction. (7) gives a passing cut on K itself (`i=L−wt/u, j=0`, or the reversal), and the §5 converse
  paragraph puts the (6) output in the same orbit with ν unchanged. That paragraph's seam argument is purely algebraic:
  the switch total changes by ≤2 and both totals are ≡0 mod 4 by MINWIND §1. I checked this.
* (⇒) Take any reduction path K=K₀→…→K_n (step 1, arbitrary separating walls). White folds keep the portal type, and
  ν is invariant (§4 angle). (a) If some fold is black, the first one is from a cross leg K_i to an O-return. The same
  local pre-sector argument as in "One black cut" gives a Uτ-fixed chart at the crossing cut on K_i, i.e. (6) on K_i,
  hence (7) on K_i. The implication (6)⇒(7) uses only the 3+3-run shape of cost-one O-returns and EISEN (7), not
  reduction. (b) If no fold is black, K_n=C is a cross leg and step 3 gives O-return ⇔ (6) on C ⇔ (7) on C. In both
  cases white-fold invariance of (7) transports the result to K. This is sound. It needs the invariance to hold as an
  iff, which the case check supplies: `t|uv ⇔ t|vv′ ⇔ t|Lv′`.
* White-fold invariance. A white fold happens at a path point, i.e. at a formal cut (i,j). Its chart is τ-fixed
  (`tr N=0` ⇔ `M₁₂=−M₂₁` for `M=EN`), and the output is `(f k, g h)`. Closure holds because `N²=pI` and `pH′⁻¹=H′`;
  I verified this algebraically. So it suffices to check every τ-fixed formal cut, which is a superset. The case split
  is exhaustive once the long cut is ≤ the end of v (WLOG by reversal with letter interchange: (u,v,w,t)→(t,w,v,u),
  (L,B₀)→(B₀,L), same P, clauses of (7) swapped; checked by hand). The cases are: f or g empty; both pure A; F has used
  B and the G prefix is below u (six runs); `A^i`/`A^uB^j` with 0<j<v (4+4 runs); `A^LB^i`/`A^uB^j`; `A^i`/`A^uB^v`
  (reduces to the previous case by reversal; index map checked). In the main case the dictionary forces `u=v′s−t`
  alongside `L=vs−t`: `(4v′w−1)t−v′ = v′s−t` identically. So `u,L ≥ s−t > wt` and the u-clause is false on both sides.
  The partner relation is symmetric in v↔v′, and `p=4(vs−t)(v′s−t)−s`.
* Hand checks: `s<2L` (⇔ `s>2t`), `p>L(4u−2)≥2L`, so all lower-left entries `2a`, `1≤a≤max(L,u)`, are nonzero mod p;
  `s−t>wt` ⇔ `3wt>t+1`; pure-A charts `M=[p−4ai,−2a;2i,1]`, τ-fixed iff `i=a`; example `(4,9,11,14)`: `s=615`,
  `L=5521`, `B₀=1569`, `p=87721`, `4∤154`, `14∤36`.

What the sharpening does **not** cover, correctly scoped in the note's last sentence: other legs or K4's at the same p (different
orbits), costs above one, and any statement about Type II at p. ν is in fact an orbit invariant of directed elements (every
directed element reduces to the same C with ν preserved), so "cost-one" in the claim is automatic. Saying so would help.

## 2. Independent exact replay (Python ints, `uv run --offline --no-project`, one process, each run <90 s, scratch `mktemp -d`)

Conventions as in §1/§5: `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `H=[0,1;p,0]`, `H′=[0,p;1,0]`, F=`A^L B^{B₀}`, G=`A^uB^vA^wB^t`.
I compute all formal cuts (i,j) with `N=g⁻¹Hf`. White: `tr N=0`, output `(fk,gh)`. Black: `N₁₂=N₂₁`, output `(fι(k),gι(h))`.
Every output is validated by its exact endpoint (`±GH` or `±GH′`), A-start and switch total. Results:

1. `HF=GH′` holds exactly for the dictionary (and with tapes exchanged) on every leg tested.
2. All (u,v,w,t) ∈ [1,39]⁴ with p ≤ 3000 prime gave **2911 legs at 211 primes**. On every leg: a nontrivial black cut
   exists ⇔ (7). Every nontrivial τ-fixed output is a valid cost-one cross leg (0 invalid, 0 with switch total ≠4) with
   (7) preserved (0 breaks). 290 legs admit a nontrivial white move, so the sharpening is not vacuous. A closure (BFS)
   under all formal cost-one white and black moves, capped at 200 states (max reached 4), contains an O-return ⇔ (7):
   0 mismatches.
3. A targeted run took partners `u=v′s−t`, v,w,t,v′ ≤ 7, p ≤ 2·10⁵ prime, for 189 legs. Every one has a white move. The
   orbit closure has ≤2 distinct K4's (1 when v′=v, i.e. a self-partner). (7) is constant along the orbits, and O-return
   ⇔ (7): 0 mismatches.
4. At 87721, (4,9,11,14): 269 420 cuts, 20 pass a test, all trivial (outputs equal to the input up to τ). So the leg is
   already reduced and has no O-return, as claimed.
5. Converse cut `i=L−wt/u, j=0` on 188 legs with `u|wt` (u ≤ 11, v,w,t ≤ 5, p prime) gives diagonal (1,1) and the output
   `(u,wt/u,B₀);(L−wt/u+v,w,t)` at O, matching the note.

**Coverage limits.** The replay checks only directed formal-cut moves, not the full W₂-orbit with nondirected intermediates.
It does not independently test §5's chamber, simple-transitivity or uniqueness theory, which I only read and found
plausible (perpendicularity, ≤2 mirrors per point and color homomorphism checked by hand). Other inputs not re-audited:
MINWIND §1, EISEN §§6,13 and the §4 angle invariance. Note that §§4–5 have no other cross-model review: the §0 Review line
covers §§0–1 only. The sharpening is therefore PROVED relative to §5 as written, and §5 itself is reviewed here only to that extent.

## 3. Required fixes (by location)

* **F1 §0 Result/Scope/Review.** The sharpening is the commit's main new claim but is absent from §0. Add one clause, for example:
  "At cost one, the whole two-colour orbit of a given K4 cross leg contains an O-return iff that K4 passes (7)
  (anchor invariance under white folds)". Give its scope (this orbit only; not other legs or K4's at p; ν=1). In Review, cite
  this file, and state that §§4–5 have no other cross-model review.
* **F2 §5 sharpening, ¶1, "This rules out … not payment via a different orbit."** The sentence is garbled. Write instead:
  "…; it does not exclude payment through a different orbit (another leg or K4 at p)."
* **F3 ¶3, "Neither prefix can be empty … `s<2L` since `L=vs−t`."** The referent of "It" is unclear. Rewrite as: "a
  nonempty prefix A^a or A^aB^b of either tape (long cut ≤ end of v) has lower-left entry 2a with 1≤a≤max(L,u)<p, since
  p>L(4u−2)". The `s<2L` detour is unnecessary.
* **F4 ¶2, "by the pre-sector argument".** Say explicitly that the "One black cut" local argument applies to *any* black fold
  of a directed leg, not only to the fold from a least O-return. Add that ν is an orbit invariant of directed elements.
* **F5 ¶3, "exchange just the remaining tapes at the common chart with τ".** Write instead "at a formal cut whose chart is
  τ-fixed, output (fk,gh)". Optionally record the symmetric partner relation `u=v′s−t, L=vs−t` (white moves exist in the tested
  range iff s|u+t, or q|u+w after reversal; EVIDENCE only).

Not required: no label change, and triage and STATUS delta as in §0.

## Appendix: replay core (`k4.py`; drivers built from it as described in §2)
```python
import sys, itertools
from collections import deque
def mul(X,Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
I=((1,0),(0,1)); A=((1,0),(2,1)); B=((1,-2),(0,1))
Ai=((1,0),(-2,1)); Bi=((1,2),(0,1))
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def letters(runs):  # runs start with A
    out=[]
    for k,r in enumerate(runs): out += ['A' if k%2==0 else 'B']*r
    return out
def runs(ls):
    if not ls: return ()
    if ls[0]!='A': return None
    out=[];cur=ls[0];n=0
    for c in ls:
        if c==cur: n+=1
        else: out.append(n);cur=c;n=1
    out.append(n); return tuple(out)
def word(ls):
    X=I
    for c in ls: X=mul(X,A if c=='A' else B)
    return X
def endpoint(Fl,Gl,p):
    H=((0,1),(p,0)); Hp=((0,p),(1,0))
    HF=mul(H,word(Fl)); G=word(Gl)
    for name,E in (('O',H),('X',Hp)):
        R=mul(G,E)
        if HF==R: return name
        if HF==tuple(tuple(-x for x in r) for r in R): return name+'-'
    return None
def cuts(Fl,Gl,p):
    H=((0,1),(p,0))
    res=[]
    f=I
    fs=[I]
    for c in Fl: f=mul(f,A if c=='A' else B); fs.append(f)
    gi=I; gis=[I]
    for c in Gl: gi=mul(Ai if c=='A' else Bi, gi); gis.append(gi)
    for i,f in enumerate(fs):
        Hf=mul(H,f)
        for j,g in enumerate(gis):
            N=mul(g,Hf)
            if N[0][0]+N[1][1]==0: res.append(('W',i,j))
            if N[0][1]==N[1][0]: res.append(('K',i,j))
    return res
iota={'A':'B','B':'A'}
def move(Fl,Gl,kind,i,j):
    f,h=Fl[:i],Fl[i:]; g,k=Gl[:j],Gl[j:]
    if kind=='W': return f+k, g+h
    return f+[iota[c] for c in k], g+[iota[c] for c in h]
def sw(ls): return sum(1 for a,b in zip(ls,ls[1:]) if a!=b)
def k4(u,v,w,t):
    s=4*w*t-1; L=v*s-t; B0=(4*v*w-1)*u-w; p=4*u*L-s
    return p,(L,B0),(u,v,w,t)
def pass7(K):
    u,v,w,t=K; return (w*t)%u==0 or (u*v)%t==0
```

Driver for §2 item 2 (`t2.py`, run as `python t2.py 3000`):
```python
from k4 import *
import sys
PMAX=int(sys.argv[1])
def key(F,G):
    a,b=tuple(F),tuple(G); return min((a,b),(b,a))
stats=dict(k4=0,withwhite=0,bfs_mismatch=0,black_mismatch=0,badout=0,nonone=0,w7break=0,maxstates=0)
examples=[]
seen_primes=set()
for u in range(1,40):
 for v in range(1,40):
  for w in range(1,40):
   for t in range(1,40):
    p,Fs,Gs=k4(u,v,w,t)
    if p>PMAX or not isprime(p): continue
    stats['k4']+=1; seen_primes.add(p)
    K=(u,v,w,t); P7=pass7(K)
    start=(tuple(letters(Fs)),tuple(letters(Gs)))
    # direct black test on start
    cs=cuts(list(start[0]),list(start[1]),p)
    hasK=False; hasW=False
    for kind,i,j in cs:
        F2,G2=move(list(start[0]),list(start[1]),kind,i,j)
        if key(F2,G2)==key(*start): continue
        ep=endpoint(F2,G2,p); r1,r2=runs(F2),runs(G2)
        if ep is None or r1 is None or r2 is None: stats['badout']+=1; examples.append(('bad',K,kind,i,j)); continue
        if sw(F2)+sw(G2)!=4: stats['nonone']+=1; examples.append(('sw',K,kind,i,j,r1,r2)); continue
        if kind=='K': hasK=True
        else:
            hasW=True
            # new K4: long tape (4 runs)
            lg=r1 if len(r1)==4 else r2
            if ep[0]!='X' or pass7(lg)!=P7: stats['w7break']+=1; examples.append(('w7',K,lg,ep))
            if len(examples)<40: examples.append(('white',K,p,(i,j),r1,r2))
    if hasK!=P7: stats['black_mismatch']+=1; examples.append(('bm',K,p,hasK,P7))
    if hasW: stats['withwhite']+=1
    # BFS over formal cost-one moves
    seen={key(*start)}; dq=[start]; foundO=False
    while dq and len(seen)<200:
        F,G=dq.pop()
        for kind,i,j in cuts(list(F),list(G),p):
            F2,G2=move(list(F),list(G),kind,i,j)
            kk=key(F2,G2)
            if kk in seen: continue
            ep=endpoint(F2,G2,p)
            if ep is None or runs(F2) is None or runs(G2) is None or sw(F2)+sw(G2)!=4:
                stats['badout']+=1; continue
            if ep[0]=='O': foundO=True
            seen.add(kk); dq.append((tuple(F2),tuple(G2)))
    stats['maxstates']=max(stats['maxstates'],len(seen))
    if foundO!=P7: stats['bfs_mismatch']+=1; examples.append(('bfs',K,p,foundO,P7,len(seen)))
print(stats, 'primes',len(seen_primes))
for e in examples[:40]: print(e)
```
