# Hostile cross-model review of z123 ORBIT (Opus 5.5)

Target: `notes/z123/ORBIT.md` at `740339b2a` (Astra lane; diff `d9d8e4c6e..740339b2a` = this one note, no scripts or data).
Reviewer: Opus 5.5 (Claude), side agent `z123-rorbit`. Internal review only; not external refereeing.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error. The fold theorem (2)–(5), its literal special case, the winding
formula (4), the one-turn reduction (7), the §2 Type II coverage, the 3361 and 21841 examples, the claim that 21841 has no
literal one-turn fold, the ending classification of §4, the row transfer (8) and the 21841 minimum check all hold. I
checked them by hand and replayed them with an independent engine (below). The required fixes are about wording,
notation, scope sentences and the triage class. **No CLAIMED proof of ES; no major flaw.**

Triage I agree with: **NULL** (a method plus certified examples; it forces nothing at a prescribed prime). STATUS delta:
**none**, as the note proposes. A FRONTIER §6 one-liner is optional ("squared-gcd tilted fold: transformation with an
explicit input test, no supply of passing cuts").

## 1. The fold theorem (§1): audited line by line

* **Matrix identity.** With `h_t(L)=T L T⁻¹`, `T=diag(1,t)`, and `rev L=E Lᵀ E` (true for A₀, B₀, since `E A₀ᵀ E=A₀` and
  `E B₀ᵀ E=B₀`), I recomputed `h_{1/λ}(rev F) H h_λ(rev G)⁻¹ = λ T_{1/λ} E Nᵀ E T_{1/λ} = diag(1,1/λ) E Nᵀ E diag(λ,1)`,
  using `E T_λ E · D T_λ = λD`. Entrywise this reads `[[λN₂₂, N₁₂],[N₂₁, N₁₁/λ]]`, so the condition is exactly
  `N₁₁=λN₂₂`, i.e. `M₂₁=λM₁₂`, since `N=EM`. The conjugation law `H h_t(L) H⁻¹=h_{1/t}(H L H⁻¹)` follows from
  `H T_t = t T_{1/t} H`. ✓
* **Exponent bookkeeping.** P carries `t·f_A, f_B/t, tλ·g_A, g_B/(tλ)`. R carries `g_A/t, t·g_B, f_A/(tλ), tλ·f_B`.
  Grouping gives exactly (5), with a the gcd over `{f_A}∪{g_B}` and b the gcd over `{f_B}∪{g_A}`. ✓
* **Local solvability.** The four inequalities `x≥−α, x≥−β−l, x≤β, x≤α−l` are compatible iff `−2β≤l≤2α`; that is (2). ✓
* **Necessity after merging.** An unmerged exponent appears once on each tape, and the product of its two copies is
  `u²/λ` (a-list) or `u²λ` (b-list). Only the join `(last of F, last of G)` can merge, and it merges identically on both
  tapes. The product of the two merged runs is `(Bi+Aj)²/(AB)`, which forces `A|i²` and `B|j²`; i is in the a-list and j
  in the b-list, as needed. The same holds with A and B exchanged. Since gcd of squares = square of gcd, (2) follows. ✓
  At `t=1` merging cannot help, because `i+λj ∈ ℤ ⟺ λj ∈ ℤ`. ✓
* **Positivity corners.** `λ>0` is a genuine hypothesis. For example the pure cut `F=(u), G=(s)` has `λ=−u/s<0`, and that
  is exactly the case in which neither tape would carry a B run. With `λ>0` every output exponent is positive, P and R
  begin and end with A, and some B run is present, so SPLICE §1's characterization of returns applies. The two gcd lists
  are nonempty, as claimed: an empty a-list forces `G=(s)`, F empty, `M₂₁=0`; an empty b-list forces `F=(u)`, G empty,
  `M₁₂=0`. ✓
* **Winding (4).** Each tape has `sw F+sw G+[last letters differ]` switches. The parity is consistent (each tape is A…A).
  Quarter of the total = (4). ✓
* **Validity of the output does not depend on the geometry.** The output is a return because it is a positive word pair
  with `HP=RH` (SPLICE §1 / EISEN §10). The note says this itself ("formal prefix pair"). The geometric "actual cut"
  claims matter only for the descent narrative.

Randomized replay: 554 actual cuts with `λ>0` at primes below 400 satisfy the `HP=RH` identity for random rational t. On
3000 formal instances with biased exponents and λ, a brute force over `t=n/m` with `n,m≤72` agrees with (2) every time
(1434 positive, 725 of them with a merged join, 0 mismatches). It also agrees with `A|a, B|b` at `t=1`, and with (4)
whenever an integral t exists.

## 2. §2: one turn and the Type II converse

* (6) recomputed by hand from `B₀^s D A₀^u B₀^v`. ✓ (7): `λ=u/w`, so (2) reads `w | gcd(u,w)·gcd(s,v)²`, which is
  equivalent to `w | u·gcd(s,v)²` (in the reverse direction use `gcd(wg²,ug²)=g²gcd(u,w)`). The literal version follows
  in the same way. ✓ The "arithmetic check" paragraph is correct. Its use of `p∤s` (SWITCH §1) is needed only for that
  remark.
* **Coverage (every Type II tuple has a literal fold at an open cell).** I re-derived the bounds `0<|t₀|<e/2`
  (`gcd(a,e) | p` and `e<p`) and `K≥4D₀|t₀|−1` (from `ab ≥ |t₀|(e−|t₀|)`). The signs give `M(1)>0>M(−1)`, so the image of
  the diagonal from −1 to 1 crosses the diagonal from 0 to ∞ inside Q. ✓ I replayed the claimed relative matrix, the
  opposite signs, `K∈ℤ`, the literal fold at `λ=D₀` and the fact that the output is the 3+3-run return on **all 6376
  ordered Type II tuples at primes `p≡1 (4)` below 3000**, with the corner cases `h=0` and `h=d` (zero runs omitted). ✓
  The fold reproduces the tuple's own return `(D₀b,d,D₀a),(a,D₀d,b)`, so this converse is essentially EISEN Thm 6.1 plus
  the overlap check. *Optional strengthening:* on 3736 returns at primes below 1200 (all tuples and all coprime splits
  `D₀=mk`), every winding-one return is a literal self-fold of one of its own cuts. This is algebraic only; I did not
  check overlap for `m>1`.
* **The EISEN (7) converse used in §3** (an initial block `(u,v)` needs `t′|uv` and `4uv−1 | pt′+u`). It follows from
  `vu=v′w′` and `pv′=4uvw−u−w`, i.e. `w(4uv−1)=pv′+u`. It holds for both tapes, because `(R,P)` is a return whenever
  `(P,R)` is (`EDED=pI`). The first-run test `e=4uu′−p`, `e | u/k+u′/m` is EISEN §6's `u=kb, u′=ma`. Allowing every
  `k|u, m|s` tests a superset, so it is a valid necessary condition. ✓

## 3. §3: 3361 and 21841

* **3361.** The cell `(67,18,55)` is valid (`67·55=3361+18²`, both ≡3 mod 4). Its matrix, the earlier cut
  `[−3,−58;−2,−1159]`, `λ=1/29` (`B=29 | b=29`, `A=1`), and the output `(29,290,1),(29,10,841)` (a return) are all ✓. The
  claim `r_M=3` relies on the absence of `II₁`. I checked that absence independently: a brute-force enumeration of Type II
  at 3361 gives exactly `(D₀,a,b,d)=(5,5,34,1),(29,1,29,10)`, with no `D₀=1`; this matches TWIST/UNWIND. The geodesic
  from 58/1159 to 3/2 crosses Re z=1 at height ≈0.69, inside Q. ✓ An exhaustive scan of all prefix cuts, partial runs
  included, finds 12 literal one-turn folds on this pair, all of them of the D₀=29 tuple. "Not a donor with the same
  central cell": I re-derived it. Split a return through the cell as `C=JV`. Then `(rev G′, rev F′)` approaches the same
  cell (its matrix is `Mᵀ=M`), and by the §4 ending rules the junction indicators match exactly in all three cases
  `U>K`, `K>U`, `U=K`. Hence `cost(C)=(cost JJ*+cost V*V)/2 ≥ r_M`. This is the additivity in THREE §8. ✓ (The note
  only gestures at this; see fix 4.)
* **21841.** The prime, the cell `(79,68,335)`, the approach matrix, the earlier cut `[−47,324;16,−575]`,
  `λ=4/81, a=8, b=18` (literal fails, squared holds), and the outputs at `t=9` → `(72,2,304),(76,8,18)` (D₀=4) and at
  `t=9/2` → `(36,4,152),(152,4,36)` (D₀=1, symmetric) are all ✓. The claim **"no literal one-turn fold anywhere on this
  pair, even formal"** is confirmed by an exhaustive scan of every prefix cut (partial runs and empty projections
  included) with `λ>0`: 0 literal one-turn folds. Exactly one cut passes (2) with an output of winding one, namely
  `(8,18),(684)`. The note's hand argument (complete initial block, otherwise `u=8, s∈{683,684}`) is also sound, and it
  correctly treats the corner cases with a merged second run and with an empty projection.
* **Positivity of e** (`4us>p`) is correct as a necessary condition on the two first output runs of any winding-one
  return.

## 4. §4: endings and row invariance

* I re-derived `x=(Ky−z)/(U−zy)`, the update rules and the ranges (`[0,1)` / `<−1` for F; `>1` / `(−1,0)` for Y), and
  also the three ending lemmas, including `y>U/z, −x>K/z` in the mixed case and hence `2i>K/z, 2j>U/z`. ✓ A brute force
  at p=41, 61, 89, 113 (at most 5 runs, small exponents) finds no z>0 violation. For z<0 the mixed ending is `(A₀,B₀)`;
  the note's "Use z>0" covers this, but see fix 5.
* **(8)** `M′=B₀^{δj} M B₀^{δi}` gives diagonals `−U−2zδj, −K−2zδi`, lower-left z and, by the determinant, upper-right
  z. ✓ `i′>K′/(2z)>0`, the inverse map is the same formula, the run counts are unchanged, and actuality holds because the
  fixed point is interior (THREE §8). ✓ Replayed on p=41 between `(3,2,15)` and `(15,2,3)`: `(1,4),(11) ↔ (1,1),(14)`. ✓
  Remark: the residue condition on U follows from the one on K (`p∤z` at a reduced cell, so `gcd(K,2z)=1`), as in HALF.
* **21841 minimum.** I redid the cost-one cases: mixed `(2,1)` needs `136i=336`; for `B₀B₀ (2,2)`,
  `(79j+34)(79i−34)=5480` has smallest values 5085 and 8640; `A₀A₀` is excluded by `U<K`. ✓

## 5. Priority

Inside the repo, a grep at `d9d8e4c6e` for tilted or rescaled folds turns up only THREE §8 (λ=1, Fricke) and SPLICE §1
(relative turns). The squared-gcd redistribution appears to be new to the repo. TWIST (`727e902cf`, 2 min earlier)
treats a fixed-scale subgroup `⟨A^k,B^m⟩`, a different statement; the note credits it for the "raw tilt". HALF
(`2a56a0ba0`, 3 min later) has the same row transfer as its (3), in symmetric form; the note credits it. These credits
are adequate. **External priority was not checked.** The Type II side is the standard parametrization (EISEN §6 /
DIFF_DEEP); the word-level fold is an elementary identity and should not be called "new" beyond the repo.

## 6. Required fixes (by location)

1. **§0 Result, sentence 2** ("This gives a strict descent on actual shortest approaches…"). It reads as a general
   theorem. Rephrase to "When a cut passes (2) with odd `c<r_M`, this lowers the cost; examples: …". The Scope line
   already says there is no supply, but the Result line should not contradict it.
2. **§0 Result, sentence 1 and the Fold theorem.** Say that the "iff" is for the two-parameter family (3) (common scale
   t, tilt λ fixed by the cut). It is not a characterization of all ways to fold.
3. **Triage.** "NULL on forcing; method and examples" is not an AGENTS §3 class. Use `NULL`, and put the method/examples
   wording in the WAVES line.
4. **§3, "any return through the original fixed cell has cost ≥r_M".** Add the one-line reason: split `C=JV`; then
   `(rev G′,rev F′)` approaches the same cell; by the §4 ending rules the junction indicators agree; so
   `cost C=(cost JJ*+cost V*V)/2` (THREE §8 additivity). At the moment this rests on §4, which comes later.
5. **§4, first line.** State the z<0 mirror explicitly (the mixed pair is then `A₀,B₀`), or say that z<0 is not treated.
6. **Notation clash, §§1–3.** a,b denote the gcds in §1 and the Type II parameters in §2 and §3. In §3 (21841)
   "a=8, b=18" is followed two lines later by "{a,b}={18,76}". Rename one pair (for example `g_A,g_B` for the gcds).
   Likewise `t₀` (§2) vs the scale t, and e (§2 Type II) vs e (6): these two e happen to agree, but say so.
7. **§3, 3361.** The output equals the §2 tuple's return **with the tapes exchanged** (§2 orientation gives
   `(29,10,841)` first). Add "up to tape exchange" (harmless, since `(R,P)` is a return iff `(P,R)` is).
8. **§3, 21841.** Say explicitly that the `t=9/2` output is **symmetric**, so 21841 has `II₁` (for example the Type II
   tuple `(1,36,152,4)`) and `r_sym=1` there. The example shows the mechanism at a cell with `r_M=3`; it does not lower
   a global minimum.
9. **§3, 21841 parenthetical** ("enters the strip, at positive height above the zero-height endpoint…") is garbled.
   Replace it with: "a geodesic with one endpoint in (−1,0) and the other below −1 crosses Re z=−1 at positive height, and
   just to the right of that point lies in Q".
10. **§2, "This requires the class, not only the sign."** This is unclear. Say what class is meant (the residue class of
    the pair `(w/g, s/g)` mod e), or delete the sentence.
11. **Label.** Add SPLICE §1 (characterization `HP=RH`, switches = 4ν), which the note uses throughout. Also add
    SWITCH §1 for the remark in §2. Give pins for TWIST and HALF, which are not yet on main.
12. **Review line.** Point it to this file.

## 7. What was and was not checked

Checked: every algebraic step in §§1–4 by hand; the author's replay, which runs (`ok`); and an independent engine below
(about 20 s plus 60 s, under 100 MB, one process). Its coverage:

* random fold identities;
* criterion (2) against brute-force t;
* the §2 coverage on all Type II tuples for p<3000;
* the self-fold of all coprime splits for p<1200;
* Type II enumeration at 3361 and 21841;
* exhaustive prefix-cut scans of both example pairs;
* small row-transfer and ending brute force.

**Not checked:**

* the geometric inputs: that overlap implies an actual directed path, that ordered cuts can be retimed and joined, and
  the THREE §8 fixed-cell interior and Fricke statements. These were accepted relative to EISEN §§8,10, MINWIND §5 and
  THREE §8, as in earlier reviews.
* the overlap of the 3361 and 21841 approaches beyond the interior fixed point.
* an exhaustive enumeration of all approaches at the two cells. `r_M` rests on the hand case analysis and on the absence
  of `II₁` at 3361.
* GEOM_LATTICE itself; I replaced it by a direct Type II enumeration.
* external literature priority.

## Appendix: independent replay (run with `ulimit -v 2000000; timeout 300 uv run --offline --no-project python -B`)

```python
# Independent replay for ORBIT review (Opus). Matrix products, Fractions; bounded.
from fractions import Fraction as Fr
from math import gcd, isqrt
import random, itertools
def mm(X,Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
                     [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def Ap(x): return [[1,0],[2*x,1]]
def Bp(x): return [[1,-2*x],[0,1]]
I=[[1,0],[0,1]]; E=[[0,1],[1,0]]
def word(L):  # run list starting with A
    W=I
    for j,x in enumerate(L): W=mm(W, Ap(x) if j%2==0 else Bp(x))
    return W
def inv(X):
    d=X[0][0]*X[1][1]-X[0][1]*X[1][0]
    return [[Fr(X[1][1],d),Fr(-X[0][1],d)],[Fr(-X[1][0],d),Fr(X[0][0],d)]]
def M_of(p,F,G):
    D=[[p,0],[0,1]]; Y=mm(mm(E,word(G)),E)
    return [[int(v) for v in r] for r in mm(inv(Y),mm(D,word(F)))]
def isprime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def sw(L): return max(len(L)-1,0)
def lastletter(L): return 'A' if len(L)%2 else 'B'
# tapes as letter-run lists [(letter,exp)] for general rational exps
def runs(L): return [('A' if j%2==0 else 'B',Fr(x)) for j,x in enumerate(L)]
def rev(R): return R[::-1]
def h(t,R): return [(c, x*t if c=='A' else x/t) for c,x in R]
def merge(R):
    out=[]
    for c,x in R:
        if out and out[-1][0]==c: out[-1]=(c,out[-1][1]+x)
        else: out.append((c,x))
    return out
def tomat(R):
    W=[[Fr(1),Fr(0)],[Fr(0),Fr(1)]]
    for c,x in R: W=mm(W, [[1,0],[2*x,1]] if c=='A' else [[1,-2*x],[0,1]])
    return W
def fold(F,G,lam,t):
    P=merge(h(t, runs(F)+h(lam,rev(runs(G)))))
    R=merge(h(1/t, runs(G)+h(1/lam,rev(runs(F)))))
    return P,R
def is_return(p,P,R):
    H=[[0,1],[p,0]]
    return mm(H,tomat(P))==mm(tomat(R),H)
def integral(R): return all(x.denominator==1 and x>0 for c,x in R)
def crit(F,G,M):
    lam=Fr(M[1][0],M[0][1]); A,B=lam.numerator,lam.denominator
    a=gcd(*([x for x in F[0::2]]+[x for x in G[1::2]]))
    b=gcd(*([x for x in F[1::2]]+[x for x in G[0::2]]))
    return lam,a,b,(a*a%A==0 and b*b%B==0),(a%A==0 and b%B==0)
def tcands(lam,a,b):
    # brute rational t=n/m, small, plus 1
    S=set()
    for n in range(1,61):
        for m in range(1,61): S.add(Fr(n,m))
    return S
random.seed(1)
ps=[q for q in range(5,400) if q%4==1 and isprime(q)]
nt=0; npos=0; bad=0
for trial in range(1500):
    p=random.choice(ps)
    F=[random.randint(1,6) for _ in range(random.randint(1,4))]
    G=[random.randint(1,6) for _ in range(random.randint(1,4))]
    M=M_of(p,F,G)
    if M[0][1]==0 or M[1][0]==0: continue
    lam=Fr(M[1][0],M[0][1])
    if lam<=0: continue
    nt+=1
    # identity with random rational t (formal)
    t=Fr(random.randint(1,9),random.randint(1,9))
    P,R=fold(F,G,lam,t); assert is_return(p,P,R)
    lam,a,b,sq,lit=crit(F,G,M)
    found=[t for t in tcands(lam,a,b) if all(integral(X) for X in fold(F,G,lam,t))]
    if sq!=bool(found): bad+=1; print('MISMATCH',p,F,G,M,lam,a,b,sq,found[:3])
    if sq: npos+=1
    lit1=all(integral(X) for X in fold(F,G,lam,Fr(1)))
    if lit1!=lit: bad+=1; print('LITMISMATCH',p,F,G)
    if found:
        P,R=fold(F,G,lam,found[0])
        c=(sw(F)+sw(G)+(lastletter(F)!=lastletter(G)))//2
        assert (len(P)-1+len(R)-1)==4*c, (F,G,P,R)
print('fold random: lam>0 trials',nt,'(2)-positive',npos,'mismatches',bad)
# examples
assert isprime(3361) and isprime(21841)
assert M_of(3361,[29,478],[29,10,2,2,2])==[[-67,18],[18,-55]]
assert M_of(3361,[29],[29,10])==[[-3,-58],[-2,-1159]]
P,R=fold([29],[29,10],Fr(1,29),Fr(1)); print('3361 literal',[int(x) for c,x in P],[int(x) for c,x in R],is_return(3361,P,R))
p=21841
assert M_of(p,[8,18,1,3],[684,1,5])==[[-79,68],[68,-335]]
M=M_of(p,[8,18],[684]); print('21841 cut M',M, crit([8,18],[684],M))
for t in (Fr(9),Fr(9,2)):
    P,R=fold([8,18],[684],Fr(4,81),t); print('t',t,[str(x) for c,x in P],[str(x) for c,x in R],is_return(p,P,R))
# Type II tuples p=4D0ab-(a+b)/d
def typeII(p):
    out=set()
    for D0 in range(1,p):
        if 4*D0>p+2: break
        for a in range(1,p):
            if 4*D0*a>p+a+1: break
            for b in range(a,p):
                e=4*D0*a*b-p
                if e>a+b: break
                if e>0 and (a+b)%e==0: out.add((D0,a,b,(a+b)//e))
    return sorted(out)
print('typeII 3361',typeII(3361))
t2=typeII(21841); print('typeII 21841 count',len(t2),'D0=1:',[x for x in t2 if x[0]==1][:5], 'has (4,18,76,2):',(4,18,76,2) in t2)
# exhaustive cuts incl. partial runs on the 21841 and 3361 pairs
def prefixes(L):
    out=[[]]
    for j in range(len(L)):
        for x in range(1,L[j]+1): out.append(L[:j]+[x])
    return out
def scan(p,F0,G0):
    lit1=[]; sq1=[]
    for F in prefixes(F0):
        for G in prefixes(G0):
            if not F and not G: continue
            M=M_of(p,F,G)
            if M[0][1]==0 or M[1][0]==0: continue
            lam=Fr(M[1][0],M[0][1])
            if lam<=0: continue
            P,R=fold(F,G,lam,Fr(1))
            if integral(P) and integral(R) and len(P)==3 and len(R)==3: lit1.append((F,G))
            if F and G:
                lam,a,b,sq,lit=crit(F,G,M)
                if sq and (sw(F)+sw(G)+(lastletter(F)!=lastletter(G)))==2: sq1.append((F,G,str(lam)))
    return lit1,sq1
for p,F0,G0 in [(21841,[8,18,1,3],[684,1,5]),(3361,[29,478],[29,10,2,2,2])]:
    l,s=scan(p,F0,G0); print(p,'literal one-turn folds:',l[:6],len(l),'| squared-gcd one-turn cuts:',s[:8],len(s))
# Section 2 coverage on all Type II tuples at some primes
cnt=0
for p in [q for q in range(5,3000) if q%4==1 and isprime(q)]:
    for D0,a0,b0,d in typeII(p):
        for a,b in {(a0,b0),(b0,a0)}:
            e=(a+b)//d; hh=round(Fr(a,e)); t0=hh*e-a
            assert 0<abs(t0)<Fr(e,2) and 0<=hh<=d
            F=[D0*b]+([hh] if hh>0 else []); G=[a]+([D0*(d-hh)] if d-hh>0 else [])
            K=Fr(p+4*D0*t0*t0,e); assert K.denominator==1
            M=M_of(p,F,G); assert M==[[-e,2*t0],[2*D0*t0,-int(K)]],(p,F,G,M)
            m1=Fr(-e+2*t0,2*D0*t0-int(K)); m2=Fr(e+2*t0,-2*D0*t0-int(K)); assert m1>0>m2
            P,R=fold(F,G,Fr(D0),Fr(1)); assert integral(P) and integral(R) and is_return(p,P,R) and len(P)==3
            cnt+=1
print('sec2 coverage checked on',cnt,'ordered tuples')
# Section 4: ending classification on random actual-matrix approaches is hard; check algebraic row transfer
def rowcells(p,z):
    N=p+z*z; return [(U,N//U) for U in range(z+1,N) if N%U==0 and N//U>z and U%4==3 and (N//U)%4==3]
print('row z=68 at 21841',rowcells(21841,68),' row z=18 at 3361',rowcells(3361,18))
```

Criterion brute force (append after the definitions of the script above, before `random.seed(1)`):

```python
random.seed(7); bad=0; pos=0; mergedpos=0; tot=0
T=[Fr(n,m) for n in range(1,73) for m in range(1,73) if gcd(n,m)==1]
for trial in range(3000):
    k1,k2=random.choice([1,2,3,4,6,9,12]),random.choice([1,2,3,4,6,9,12])
    F=[random.randint(1,3)*(k1 if j%2==0 else k2) for j in range(random.randint(1,4))]
    G=[random.randint(1,3)*(k2 if j%2==0 else k1) for j in range(random.randint(1,4))]
    if len(F)+len(G)<2: continue
    lam=Fr(random.choice([1,2,3,4,8,9,16,27,36]),random.choice([1,2,3,4,8,9,16,27,36]))
    A,B=lam.numerator,lam.denominator
    al=F[0::2]+G[1::2]; bl=F[1::2]+G[0::2]
    if not al or not bl: continue
    a=gcd(*al); b=gcd(*bl); sq=(a*a%A==0 and b*b%B==0)
    found=any(all(integral(X) for X in fold(F,G,lam,t)) for t in T)
    tot+=1; pos+=sq
    if sq and lastletter(F)==lastletter(G): mergedpos+=1
    if sq!=found: bad+=1; print('MISMATCH',F,G,lam,a,b)
print('formal criterion tests',tot,'positive',pos,'merged-end positive',mergedpos,'mismatch',bad)
```

Output: `fold random: lam>0 trials 554 (2)-positive 2 mismatches 0`; 3361 literal fold `[29,290,1] [29,10,841] True`;
21841 `t=9 → [72,2,304],[76,8,18]`, `t=9/2 → [36,4,152],[152,4,36]`; Type II at 3361 `[(5,5,34,1),(29,1,29,10)]`;
21841 has 13 Type II tuples, including D₀=1 ones such as `(1,36,152,4)`; 21841 literal one-turn folds `0`, squared-gcd
one-turn cuts `[([8,18],[684],4/81)]`; 3361 literal one-turn folds 12; §2 coverage on 6376 ordered tuples;
criterion brute force `3000 tests, 1434 positive, 725 merged-end positive, 0 mismatch`.
