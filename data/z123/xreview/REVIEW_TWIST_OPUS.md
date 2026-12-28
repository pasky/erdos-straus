# REVIEW — `notes/z123/TWIST.md` at 727e902cf (independent hostile, Opus 5.5)

Reviewer: Opus 5.5 (Claude), cross-lab on Astra work. Scope: the whole note (§§0–4); EISEN inputs taken as previously
reviewed (REISEN) except where re-derived below. No edits to the note, master files or other agents' work.

## Verdict: **ACCEPT-WITH-FIXES** (fixes are form/labels/scope wording; no mathematical gap found)

* Main theorem (§1, D=km≥√p): the full signed equivalence 1⇔2⇔3⇔4, the left-stripping decomposition, the portal (5) legs,
  the weight bookkeeping and the freeness of the positive monoid all check, line by line, and survive an independent
  brute-force replay (below). **No CLAIMED proof of ES, no major flaw.**
* Triage **NULL** is acceptable; BARRIER-SCOPED (one FRONTIER §6 line: "signed periods on the large-tilt two-tape
  subgroups ≡ Type II with D|D₀; zero at 3361") would also be defensible. STATUS delta **none** — agreed.

## 1. Line-by-line checks of the main deductions (all by hand, then replayed)

**Setup.** With A=[1,0;2,1], B=[1,−2;0,1], ΔA^nΔ⁻¹=[1,0;2n/p,1], ΔB^nΔ⁻¹=B^{pn}; so H={X∈L: p|X₂₁, ΔXΔ⁻¹∈L}⊂Θ and
the 1-mod-4 lifts are preserved by Δ, Δ′ (p≡1 mod 4 makes V₁₁=pU₁₁, V₂₂=U₂₂/p stay 1 mod 4). ✓

**§2 rigidity.** Re-derived (2) from pX(z)=Y(Qz): with x=i−α, y=j−β one gets p=4Dab−a/y−b/x+1/(4Dxy), i.e. the
first line of (2); expanding e·xy=ax+by−1/(4D) gives the second line exactly. Identities (1) verified symbolically. Tail
bounds: on the imaginary axis an A-initial nonempty word has modulus ≤1/(2k−1), a B-initial one ≥2m−1 (induction via
1/A^n(x)=2n+1/x, B^n(x)=x−2n), so |α|,|β|≤ρ=1/(2D). ✓ (α,β are complex; only moduli are used — fine.) D≥√p≥√5 gives
D≥3 (not stated; F5). |e|/|ab|≤2/(1−ρ)+1/(4D(1−ρ)²)≤2.52<3 at ρ≤1/6 ✓; ab<0 would give |e|=4D|ab|+p ✓; then
p≥(4D−3)ab≥3Dab ✓. Second line: 2D|h|≤|C|+|F|+|e|ρ+½≤ab+|e||h|+3/2+|e|ρ, and with |e|<3ab, ab≥1, ρ≤1/6:
ab+3/2+3abρ≤3ab≤3ab|h|, so <6ab|h| ✓ ⇒ D<3ab<p/D ⇒ D²<p, contradiction ✓. Empty-tails case: Q=Δ impossible from
bottom-right (1−4Dai=1); Q=Δ′ gives i=−b, j=−a, p=4Dab+1, C=F=0 ✓.

**§3 stripping.** (i) Head compatibility: if X starts B and Y starts A then |pX(z)|≥pm>1/k≥|Y(Qz)| — contradiction; the
converse likewise; empty ⇒ both empty and equal markings (ΔΔ′⁻¹=diag(p,1/p) not integral) ✓. (ii) Parabolic strips
(B^{mi},B^{pmi}), (A^{pka},A^{ka}) are legs and reduce the run total strictly ✓. (iii) Pure heads excluded exactly as
stated (diagonal conjugation at equal markings; Y₂₂=1/p resp. X₁₁=1/p) ✓. (iv) h=0: (3) satisfies EISEN (7) with
(u,v,w,u′,v′,w′)=(ka,mi,kC,mb,kj,mF): vw=v′u′⇔iC=bj, vu=v′w′⇔ia=jF, and pj=4DaiC−a−C because a+C=ej and 4DaiC=4Dabj ✓;
h=0 forces C,F≠0 (iC=bj≠0) ✓. (v) CF=0: e|a or e|b ⇒ e|p; |e|<3ab<p, e≡3 (4) ⇒ e=−1 ✓ (primality and p≡1 (4) both
genuinely used). Leg (5) Δ→Δ′ checks by multiplication; C=0⇒j=−a, F=0⇒i=−b and run totals drop as claimed ✓.
(vi) T=[0,−m;k,0]: TA^kT⁻¹=B^m, TB^mT⁻¹=A^k, TΔT⁻¹∝Δ′, T²=−mk·I, so source-Δ′ steps reduce to source-Δ ✓.

**Weights.** Corrections in Φ(XY) cancel between tapes because V=PUQ⁻¹ with positive diagonal P,Q preserves the sign of
every lower-left entry ✓. Using Φ(A^y)=3−2y (y>0; Rademacher/Dedekind, consistent with the product law) I get
Ω(A^xB^yA^z)=sgn x+sgn y+sgn z (the correction is −sgn(xz(x+z−4xyz))=+sgn y since 4|xz|>|x+z|) and
Ω(B^xA^yB^z)=sgn y; hence (3) weighs (sgn a+sgn i+sgn C+sgn j)/4, its T-conjugate (sgn i+sgn b+sgn j+sgn F)/4, (5),
its T-conjugate and all parabolics 0 ✓. With h=0: sgn C=sgn F=sgn(aij), sgn a=sgn b, so the sum α+β+γ+αβγ is ±4 iff
all signs agree, else 0 ✓. A nonzero-weight leg found at Δ′ T-conjugates back to a genuine element of H at Δ ✓.
Hence 1→3; 3→4 and 4→3 (I=D₀/D, J=1; checked against (7) directly) hold for **every** D, and 3→2→1 by (−1)^ν=χ ✓.

**Positivity of the quotient / freeness.** Y₁(∞)∈(1,∞], so Y(∞)=2s−1/(2t−δ), δ∈[0,1) ✓; 1/Y(∞) is increasing in δ
(derivative 1/denominator²) so ≥2t/q ✓; w=A^n(X₂(∞))∈[1/(2n),1/(2n−1)) gives 2u−1/X(∞)=1/(2v−w)≥2n/(4vn−1) ✓;
qu−pt=k(ej−a)=kC ✓. F>0: conjugation by J=[0,1;1,0] (JAJ=B⁻¹, JBJ=A⁻¹, JΔJ=Δ′) turns (X,Y) into a positive pair
(Y′,X′) with k,m exchanged, and the same computation yields m(ei−b)=mF>0 ✓. vkC=st and monotonicity of x↦2x/(4vx−1)
give n≥kC ✓. Uniqueness of the first factor (first two runs on both tapes survive in positive products and fix
a,i,b,j hence C,F) ✓. The first/last-letter fact for positive pairs, which §1 imports from EISEN §§6,8,10, also has a
two-line proof: positive words map S=(−∞,−1)∪(0,1) into S (A-initial into (0,1), B-initial into (−∞,−1)), negative
words map N=(−1,0)∪(1,∞) into N (A⁻¹-initial into (−1,0)); evaluate pX(x)=Y(px) at x∈(1/p,1). (F4.)

## 2. Independent replay (my own code, not the lane's; appendix)

Engine: Python, exact integers/Fractions, `ulimit -v 2000000`, each run <5 s. Rademacher Φ via Dedekind sums by
reciprocity (cross-checked against the direct sum for k<25), ν from EISEN (5), reduced words by Euclidean decomposition
in Γ(2) (checked by re-multiplication). H elements found by **brute force over all reduced L-words** with ≤R runs and
unit exponents |x|≤E (plus A^{pk},B^m), filtered by p|X₂₁ and ΔXΔ⁻¹∈L, then 300–1500 random signed products of 2–4 of
them. The strip algorithm of §3 was implemented literally, asserting at every step: head compatibility, rigidity
(h=0 or CF=0), e=−1 in the CF=0 branch, PU=VQ for each leg, legs in L, strict decrease of the run total, final marking
Δ, Σweights=ν, and the leg-weight rule (nonzero iff an all-same-sign (3), |w|≤1; all other legs 0); also (−1)^ν=χ.

| p | (k,m) | R,E | H found | tested | ν≠0 | portal | nested Δ′ | mixed (3) | positive (3) |
|---|---|---|---|---|---|---|---|---|---|
| 5 | (3,1),(1,3),(2,2) | 4,8 / 5,4 | 2708 / 8 | 4208 / 288 | 0 | 0 | 0 | 0 | 0 |
| 13 | (4,1) | 4,13 | 6998 | 8498 | 0 | 0 | 0 | 0 | 0 |
| 13 | (2,2),(1,4) | 5,4 | 8 | 288 | 0 | 0 | 0 | 0 | 0 |
| 29 | (7,1) / (1,7) | 5,6 / 5,4 | 402 / 204 | 1902 / 504 | 0 | 512 / 153 | yes | 3961 / 875 | 0 |
| 29 | (3,2),(2,3) | 5,4 / 4,10 | 8 / 22 | 288 / 1469 | 0 | 0 | 0 | 0 | 0 |
| 37 | (9,1),(3,3) | 5,4 | 204 | 504 | 0 | 153 | yes | 875 | 0 |
| 41 | (5,2) | 5,5 | 296 | 1793 | 0 | 563 | yes | 3773 | 0 |
| 181 | (23,1),(1,23) | 6,3 | 334 | 1832 | 1489 | 0 | 0 | 0 | 6300 |
| 181 | (45,1) | 5,3 | 130 | 430 | 0 | 149 | yes | 757 | 0 |

All assertions passed. Predictions match: ν≡0 wherever no Type II D₀ is a multiple of D (5,13,29,37,41 and 181 at
D=45), ν≠0 at 181, D=23 (tuple (1,2,1,23)); portals exactly where D|(p−1)/4 (29: D=7; 37: D=9; 41: D=10; 181: D=45),
always weight 0, including nested Δ′ parabolic/three-run legs; mixed-sign (3) legs exist and always weigh 0. At 181
(23,1) all 9 positive pairs with ≤7 runs, |x|≤3 strip into positive winding-one legs only, with ν = number of legs.
**Necessity control:** the same harness at D=1 (p=13, 29) immediately trips the rigidity assertion (e.g. p=29,
X=A^{−6}B^{−6}A^{3}: e=−5, h=−5, C=1, F=31), so the test is not vacuous; for 1<D<√p (29:(2,2),(2,1),(1,2); 41:(2,3);
97:(3,3); 181:(4,3); 37:(2,2)) no failure appeared in this small search — §2's hypothesis is sufficient, its
sharpness is not claimed and not tested.

**§4 numbers.** UNWIND §6 enumeration replayed: max D₀ = 2,5,5,23,5,3,8,29 at 13,37,97,181,193,241,409,3361 ✓; the 3361
tuples are exactly (5,34,1,5),(1,29,10,29) ✓; 181 has D₀∈{2,2,2,23}, no II₁ ✓. CRT family: lcm(840,52)=10920, the
class is reduced, and 4/p=1/(13D)+1/(2pD)+1/(26pD) for p=52D−7 ✓. ⟨A^{pk},B^m⟩⊂H ✓. Extra datum: among the 147
primes p≡1 (4) below 2000, **38 have no Type II multiplier D₀≥√p**, so at those primes ν|H=0 for every k,m with km≥√p.

**Not checked:** EISEN (5) itself (ν as winding of J; taken from reviewed EISEN), EISEN §§8,10 (replaced by the elementary
argument above), the SPLICE §1 normalization beyond the J-conjugation used for F>0, the F-screen rows' cross-references
to LOAN/SPLICE, and any statement at composites.

## 3. Substance critique (vacuity, extrapolation)

* **Not vacuous**: nonzero ν on H occurs (181, D=23; the CRT family), portals and mixed signed legs occur and are
  handled; the D=1 control shows the rigidity input does real work.
* **But the target is strictly stronger than Type II and fails often.** The theorem is an exact *re-encoding*: on these
  thin subgroups signed periods buy nothing beyond Type II tuples with D|D₀, D≥√p, which forces √p≤D₀≤(p+2)/4. This
  fails at 3361 (note says so) and, in my replay, at 38/147 primes ≡1 (4) below 2000 — including 13,37,97,193,241,409 of
  the note's own list (7 of 8). "Misses some primes" (F4 row) understates this. There is no supply mechanism, and the
  note rightly says so; no extrapolation to supply is made. Good.
* The "positivity barrier removed" reading is correct only on H: the note's last paragraph (EISEN §5 is not surjective on
  this intersection; congruence conditions on L do not place a matrix in L) is the right caveat and should stay.

## 4. Required fixes (by location)

* **F1 (§0 Scope, §4 ¶1; labels).** "None in the stated range at 3361" and the max-multiplier list are finite
  computations: label them CERTIFIED (single engine; exhaustive bounds D₀≤(p+2)/4, (4D₀a−1)a≤p+a) or EVIDENCE as the
  text already does for the list, and give the actual replay command/prime list (the note only says "the same UNWIND §6
  code with p running over …"; no script or output is committed).
* **F2 (§4 ¶2).** "Hard primes" is misleading: p≡−7 (52) is solved by the polynomial Type II identity (1,13,2,D); the
  class is only Mordell-hard mod 840. Reword. In "p=4D₀a₀b₀−e≥2D₀a₀b₀" rename e (it clashes with §2's e=4Dab−p) and use
  the sharper D₀≤(p+2)/4 (UNWIND §6): D>(p+2)/4 already gives only zero winding.
* **F3 (§0 F4 row, §4).** Quantify the scope: the large-tilt condition fails at 7 of the 8 listed primes and at 38/147
  primes p≡1 (4) <2000 (reviewer replay); state plainly that "∃k,m with km≥√p and ν|H≠0" is a strictly stronger target
  than Type II, false at 3361.

Optional (clarity): **F4** inline the two-line ping-pong proof of the first/last letters (§1), reducing the dependence to
EISEN §§5–6; **F5** in §2 note D≥3 from p≥5, and in §1 that 3⇔4 and 3→2→1 hold for all D, while 1→3 and 2→3 need the size hypothesis (§4 relies
on 4→3 for the "smaller tilts 5 and 29"; see Erratum below); **F6** §0 Result: name the "three tests" (items 1–3).

## Erratum (reviewer, after author pin beae6876b)

The original F5 said "2⇔3⇔4 hold for all D". **That is false**: only 3⇔4 and 3→2→1 are D-free. 2→3 (and 1→3) need the
size hypothesis, as the §1 check above in fact shows. Counterexample, checked with the appendix engine: beae6876b §5
"Why not all D?". At p=3361 with (k,m)=(2,1), take X with scaled powers (1,−2,−4,−4,1,−3,395) in A²,B. Then
X₂₁=2pX₁₂, Y=ΔXΔ⁻¹=B^{−395}A^{6}B^{−1}A^{8}B^{4}A^{4}B^{−1}∈L, ν=−1 and χ=−1. So item 2 holds. The stripping step's
rigidity fails at (a,b,i,j,e,h,C,F)=(1,395,−2,−3,−201,−19,602,7). The 3361 multipliers are D₀∈{5,29}, both odd, so
items 3 and 4 fail at D=2. The verdict and F1–F3 are unchanged. The note's later pins (§§5–8) were not audited here.

## Appendix: replay code (reviewer's, run from /tmp; `uv run --offline --no-project python`)

<details><summary>strip.py (engine)</summary>

```python
# Independent replay of TWIST §§2-3: brute-force elements of H=L∩Δ^-1LΔ, strip, check weights vs EISEN (5).
import sys, itertools, random
from fractions import Fraction as Fr
def mul(X,Y): return (X[0]*Y[0]+X[1]*Y[2],X[0]*Y[1]+X[1]*Y[3],X[2]*Y[0]+X[3]*Y[2],X[2]*Y[1]+X[3]*Y[3])
I=(1,0,0,1)
def Apow(n): return (1,0,2*n,1)
def Bpow(n): return (1,-2*n,0,1)
def wmat(w):
    M=I
    for l,n in w: M=mul(M,Apow(n) if l=='A' else Bpow(n))
    return M
def red(w):
    out=[]
    for l,n in w:
        if n==0: continue
        if out and out[-1][0]==l:
            n2=out[-1][1]+n; out.pop()
            if n2: out.append((l,n2))
        else: out.append((l,n))
    # one pass may leave adjacent merges after pops; repeat
    return out if all(out[i][0]!=out[i+1][0] for i in range(len(out)-1)) else red(out)
def inv(w): return [(l,-n) for l,n in reversed(w)]
def decomp(M):
    a,b,c,d=M; w=[]
    while c!=0:
        if abs(a)>abs(c):
            n=round(Fr(a,2*c)); a,b=a-2*n*c,b-2*n*d; w.append(('B',-n))
        else:
            n=round(Fr(-c,2*a)); c,d=c+2*n*a,d+2*n*b; w.append(('A',-n))
    assert a==1 and d==1, M
    w.append(('B',-b//2)); assert b%2==0
    w=red(w); assert wmat(w)==M; return w
# Rademacher Phi via Dedekind sums (independent of product law)
def ded(h,k):
    h%=k; s=Fr(0)
    for r in range(1,k):
        x=Fr(r,k); y=Fr(h*r%k,k)
        if h*r%k: s+=(x-Fr(1,2))*(y-Fr(1,2))
    return s
def dedfast(h,k):
    # reciprocity, k>0, gcd=1
    h%=k
    if h==0: return Fr(0)
    return Fr(h*h+k*k+1,12*h*k)-Fr(1,4)-dedfast(k,h)
def Phi(M):
    a,b,c,d=M
    if c==0: return Fr(b,d)
    sg=1 if c>0 else -1
    return Fr(a+d,c)-12*sg*dedfast(d,abs(c))
assert all(dedfast(h,k)==ded(h,k) for k in range(1,25) for h in range(k) if __import__('math').gcd(h,k)==1)
def e(w): return sum(n for l,n in w)
def Om(w): return (Phi(wmat(w))+2*e(w))/3
def nu(X,p):
    Y=decomp(conj(wmat(X),p)); return (Phi(wmat(X))-Phi(wmat(Y))+2*(e(X)-e(Y)))/12
def conj(M,p):  # Δ M Δ^-1
    a,b,c,d=M; assert c%p==0; return (a,p*b,c//p,d)
def inL(w,k,m): return all(n%(k if l=='A' else m)==0 for l,n in w)
def runs(w): return len(w)
def Tc(w,k,m):  # w -> T w T^-1 with T A^k T^-1 = B^m : A^{k x}->B^{m x}, B^{m x}->A^{k x}
    return [('B',n//k*m) if l=='A' else ('A',n//m*k) for l,n in w]
def Tci(w,k,m):  # inverse: B^{m x}->A^{k x}, A^{k x}->B^{m x} ... T^-1 w T
    return [('B',n//k*m) if l=='A' else ('A',n//m*k) for l,n in w]
DEL='D'; DELP='Dp'
def mark(P,p): return (p,0,0,1) if P==DEL else (1,0,0,p)
def check_leg(P,U,V,Q,p):
    # P U = V Q  (rational matrices); multiply out with integer scaling
    MU=wmat(U); MV=wmat(V); Pm=mark(P,p); Qm=mark(Q,p)
    return mul(Pm,MU)==mul(MV,Qm)
def step0(X,Y,Q,k,m,p):
    """source Δ. returns (leg (U,V,target,kind,data), newX,newY, newsource)"""
    D=k*m
    if not X:
        assert not Y and Q==DEL; return None
    if X[0][0]=='B':
        assert Y and Y[0][0]=='B', ('B/A head',X,Y)
        n=X[0][1]; U=[('B',n)]; V=[('B',p*n)]
        return (U,V,DEL,'parB',None), X[1:], red(inv(V)+Y), DEL
    if Y[0][0]=='A':
        assert X[0][0]=='A'
        n=Y[0][1]; U=[('A',p*n)]; V=[('A',n)]
        return (U,V,DEL,'parA',None), red(inv(U)+X), Y[1:], DEL
    assert len(X)>=2 and len(Y)>=2, ('pure',X,Y)
    a=X[0][1]//k; i=X[1][1]//m; b=-Y[0][1]//m; j=-Y[1][1]//k
    ee=4*D*a*b-p; C=ee*j-a; F=ee*i-b; h=ee*i*j-a*i-b*j
    assert C*F==a*b+ee*h and i*C==b*j+h and j*F==a*i+h
    assert h==0 or C*F==0, ('RIGIDITY FAIL',a,b,i,j,ee,h,C,F)
    if h==0:
        U=[('A',k*a),('B',m*i),('A',k*C)]; V=[('B',-m*b),('A',-k*j),('B',-m*F)]
        return (U,V,DEL,'three',(a,b,i,j,C,F)), red(inv(U)+X), red(inv(V)+Y), DEL
    assert ee==-1, ('e',ee)
    U=[('A',k*a),('B',-m*b)]; V=[('B',-m*b),('A',k*a)]
    return (U,V,DELP,'portal',(a,b)), red(inv(U)+X), red(inv(V)+Y), DELP
def strip(X,Y,k,m,p):
    P=DEL; Q=DEL; legs=[]; guard=0
    while X or Y:
        r0=runs(X)+runs(Y)
        if P==DEL:
            res=step0(X,Y,Q,k,m,p); (U,V,tgt,kind,dat),X,Y,P2=res
        else:
            # conjugate: T X T^-1 at source Δ, target swapped; with L generated by A^m?? (T swaps roles k,m)
            Xt=Tc(X,k,m); Yt=Tc(Y,k,m)
            # after T-conj, A-runs divisible by k? T maps A^{kx}->B^{mx}: B runs now multiples of m, A runs multiples of k. same L.
            res=step0(Xt,Yt,DELP if Q==DEL else DEL,k,m,p); (Ut,Vt,tgt,kind,dat),Xt,Yt,P2=res
            U=Tc(Ut,k,m); V=Tc(Vt,k,m); X=Tc(Xt,k,m); Y=Tc(Yt,k,m)  # T is involutive on these words up to sign
            kind=kind+"'"; tgt=DELP if tgt==DEL else DEL; P2=DELP if P2==DEL else DEL
        assert check_leg(P,U,V,tgt,p), ('leg fails',P,U,V,tgt)
        assert inL(U,k,m) and inL(V,k,m)
        assert runs(X)+runs(Y)<r0
        legs.append((P,U,V,tgt,kind,dat)); P=P2
        guard+=1; assert guard<10000
    assert P==DEL
    return legs
```
</details>
<details><summary>run.py (enumeration driver; run2–run4 reuse it with the configs in §2)</summary>

```python
import sys, itertools, random, time
sys.setrecursionlimit(10000)
exec(open('/tmp/twrev/strip.py').read())
def words(k,m,R,E):
    for r in range(1,R+1):
        for st in 'AB':
            letters=[('A' if (st=='A')==(t%2==0) else 'B') for t in range(r)]
            for ex in itertools.product([x for x in range(-E,E+1) if x],repeat=r):
                yield [(l,(k if l=='A' else m)*x) for l,x in zip(letters,ex)]
def weight(U,V): return (Om(U)-Om(V))/4
def test(p,k,m,R,E,nprod=300,seed=1):
    t0=time.time(); D=k*m; Hs=[]
    for X in words(k,m,R,E):
        M=wmat(X)
        if M[2]%p: continue
        Y=decomp(conj(M,p))
        if inL(Y,k,m): Hs.append(X)
    rng=random.Random(seed); pool=list(Hs)
    for _ in range(nprod):
        if len(Hs)<2: break
        w=[]
        for _ in range(rng.randint(2,4)):
            z=rng.choice(Hs); w+= z if rng.random()<.5 else inv(z)
        w=red(w)
        if w: pool.append(w)
    stats={'H':len(Hs),'tested':0,'nu!=0':0,'portal':0,'mixed3':0,'pos3':0,'nested':0}
    for X in pool:
        Y=decomp(conj(wmat(X),p))
        legs=strip(X,Y,k,m,p)
        n=nu(X,p); s=sum(weight(U,V) for P,U,V,t,kd,dt in legs)
        assert n==s,(X,n,s)
        assert (-1)**int(n)== (1 if pow(wmat(X)[3]%p,(p-1)//2,p)==1 else -1)
        stats['tested']+=1
        if n: stats['nu!=0']+=1
        kinds=[kd for P,U,V,t,kd,dt in legs]
        if any('portal' in x for x in kinds): stats['portal']+=1
        if any(x.startswith('parA') or x.startswith('parB') or x.startswith('three') for x in kinds if x.endswith("'")): stats['nested']+=1
        for P,U,V,t,kd,dt in legs:
            w=weight(U,V)
            if kd.startswith('three'):
                a,b,i,j,C,F=dt; sg=lambda x:(x>0)-(x<0)
                same=len({sg(a),sg(b),sg(i),sg(j),sg(C),sg(F)})==1
                assert (w!=0)==same and abs(w)<=1
                stats['pos3' if same else 'mixed3']+=1
            else: assert w==0,(kd,w)
    print(p,(k,m),'R,E=',R,E,stats,'%.1fs'%(time.time()-t0)); return stats
cfg=[(5,3,1,5,4),(5,1,3,5,4),(5,2,2,5,4),(13,4,1,5,4),(13,2,2,5,4),(13,1,4,5,4),
     (29,7,1,5,4),(29,1,7,5,4),(29,3,2,5,4),(37,9,1,5,4),(37,3,3,5,4),(181,23,1,5,3),(181,1,23,5,3),(181,45,1,5,3)]
for c in cfg: test(*c)
```
run2.py:

```python
exec(open('/tmp/twrev/run.py').read().split('cfg=')[0])
import time
_old=test
def test2(p,k,m,R,E,nprod=600,seed=2):
    global Hs_extra
    return _old(p,k,m,R,E,nprod,seed)
# monkeypatch: include parabolic generators into Hs via words(): wrap
_w=words
def words(k,m,R,E):
    yield [('A',p_*k)]; yield [('B',m)]
    yield from _w(k,m,R,E)
for (p_,k,m,R,E) in [(5,3,1,4,8),(5,2,2,4,8),(13,4,1,4,13),(29,7,1,5,6),(29,2,3,4,10),(41,5,2,5,5),(181,23,1,6,3),(181,1,23,6,3)]:
    test(p_,k,m,R,E,1500,3)
```

run3.py / run4.py: positive-pair stripping at 181,(23,1) R=7,E=3, and the D<√p / D=1 controls listed in §2.
</details>
<details><summary>t2.py (Type II multipliers)</summary>

```python
import math
def tuples(p):
    ii=[]
    for D in range(1,(p+2)//4+1):
        a=1
        while (4*D*a-1)*a<=p+a:
            for b in range(max(a,p//(4*D*a)+1),(p+a)//(4*D*a-1)+1):
                if (a+b)%(4*D*a*b-p)==0:
                    ii.append((a,b,(a+b)//(4*D*a*b-p),D))
            a+=1
    return ii
for p in (5,13,29,37,41,97,181,193,241,409,3361):
    t=tuples(p); print(p, max(x[3] for x in t) if t else None, round(math.sqrt(p),2), t if p in (181,3361,29,41) else len(t))
# primes p=1 mod 4 < 2000 with a D>=sqrt(p) dividing both some D0 and (p-1)/4/(ab) for small search
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
cnt=0;tot=0;both=[]
for p in range(5,2000,4):
    if not isprime(p): continue
    tot+=1
    D0s={x[3] for x in tuples(p)}
    big=[d for d in D0s if d*d>=p]
    if big: cnt+=1
    port={d for d in range(1,p) if d*d>=p and (p-1)%(4*d)==0}
    com=[D for D in range(1,p) if D*D>=p and D in port and any(d0%D==0 for d0 in D0s)]
    if com and len(both)<5: both.append((p,com))
print('primes 1mod4 <2000 with big D0:',cnt,'of',tot); print('portal+typeII common D:',both)
```
</details>
