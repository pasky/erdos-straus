# Opus hostile review of z122 LOAN §§1–4 (at `0cc1444e7`)

Reviewer: Claude Opus (side agent z122-rloan), cross-lab on Astra-authored work.
Object: `git show 0cc1444e7:notes/z122/LOAN.md`. The diff `b417d43b5..0cc1444e7` touches only that note: no scripts, no data.
Scope: §0 (labels, scope, screens) and §§1–4. **§5 (conditional sparsity, arithmetic lemma, application) and §6 are excluded**; a separate Opus audit covers §5.

**Verdict: ACCEPT-WITH-FIXES** (for §§1–4). I found no mathematical error. The fixes are about rigour and form: a broken citation, two loosely worded proof steps, and one undefined term.
**Triage:** BARRIER-SCOPED, as proposed. **STATUS delta:** none, as proposed. Nothing here is CLAIMED for ES. No major flaw.

## 1. Coverage

| item | how checked | outcome |
|---|---|---|
| §1 claim 1 (parity labelling of marked edges) | line by line | correct. Exchanging suffixes gives two directed O-returns whose cochain costs sum to `ν(W₁)+ν(W₂)<2r`. Both are odd, so each costs at least r. Contradiction. |
| §1 claims 2–3 (cancellation, Euler split, `r=2m−1`, `r<2m−1`) | line by line | correct. The O-component has at least 2 exits (P's exit plus net T exits). Each return in the split costs at most `r+1−m<r` because `m≥2`. At `r=2m−1` the split is exactly two cost-m returns and there are no other components. At `r<2m−1` a split is impossible. This is consistent with SWITCH §4. |
| §2 median and overlap geometry | read, argument reconstructed | correct. The separating side has at most one base lift beyond it, by the median property. The geodesic between the other two lifts must enter the g median tile, which is a contradiction. |
| §2 rectangle (incomparable a,b) | reconstructed | correct, given the interval and monotone properties. For `a_f<b_f, a_g>b_g` one has `l(i)≤l(b_f)≤b_g` and `h(i)≥h(a_f)≥a_g`. |
| §2 loan rule and `a≥b` exclusion | group identity checked; walk structure checked | correct. The walk is `D′·P[x,b]⁻¹·C″ = D P⁻¹ C`, with winding `ν(C)+ν(D)−r`. |
| §2 converse; "two loans" | read | correct, with the caveats F3 and F5 below. |
| §3 identities (4), all sign branches | **symbolic (sympy)**: G=A^S B^n A^j B^h A^Z is generic; p, u, w are solved from H F = G H | `HF−GH=0`. The equation `vp=RZ+qS−jRq`, both `vu`/`vw` lines, `d=pn−Ru=qw−ph=(hZ−nS)/v`, `q−R=4vd` and `w=h(4wZ−p)−d` hold identically for any signs. |
| §3 `d≠0`; normalising to `d>0` ⇒ `h>0`; the Type II exit | by hand | correct. The exit gives `4Daf=4Zw` and `(a+f)/b=(d+w)/h`, which is equivalent to the displayed identity for w. |
| §3 eight-run sign formula; "outer exponents positive" | reading only; one numerical instance (K e⁻¹ R) | the instance agrees: the formula gives 4, i.e. ν=1, and the independent ν from Φ is also 1. A brute-force test over small signed solutions **timed out, so this is unchecked in general.** |
| §4 example, every exact claim | **independent replay** at the first three admissible d: d=14330 (p=960121), d=1474250 (p=98774761), d=12423650 (p=832384561) | all pass (details below) |

**§4 replay details.** The script is my own; it does not reuse a LOAN script, because LOAN has none.
* The integrality conditions hold: `11L=d+3`, `11U=p+3`, `79t₀=5d+3`, `79a=20p+31`.
* The relative matrices G⁻¹HF are exactly the displayed X and Y, with `Y=A⁻¹X`. The leg K: O→Y reproduces Y.
* `H F = G H` holds for J R, for K e⁻¹ R (lists `(u,17,1)`, `(3,1,−1,1,Z)`), for K M K*, and for P, C, D, C* and D*.
* ν was computed **independently** from EISEN (5) as `12ν=Φ(fγ)−Φ(gγ)+2(e(fγ)−e(gγ))`. Φ is Rademacher's function, computed via Dedekind sums; its product law was spot-checked on 2000 random pairs. The original g tape was obtained by exchanging and inverting the letters. Results: P=3, C=D=C*=D*=2, K e⁻¹ R=1, K M K*=1. These agree with the quarter-switch counts 12, 8, 8.
* No internal O on either tape for P, C, D, C* or D*. In every A run I solved `c+2k·d_entry≡0 (p)` exactly. The B runs leave the lower-left entry unchanged.
* For K e⁻¹ R: §3's d equals the parameter d, `q−R=4·17·d`, `gcd(d,h)=1` and `d∤Z`. So the divisibility exit indeed fails.
* By hand: X(0)=11/28>0 and X(∞)<0; Y(0)=11/6>0 and Y(∞)<0. So the overlap criterion holds. Under the §2 loan rule with **maximal** matches, the pair (C,D*) gives a=(21+t₀, a+3) and b=(21, a+4). These are incomparable, x=(21,a+3), and the output is the same K e⁻¹ R. This is consistent with the note's remark about "displayed cuts".
* The "crossing" `D* P⁻¹ D` reduces to `K M K*` as words. This is consistent with §2's "two loans" statement, since `b₁≤a₂` and the costs of C and D are equal.

The replay script (pure Python 3, no dependencies, <100 MB, ~20 s) is reproduced in §4 of this review. Run it with `ulimit -v 1000000; timeout 900 uv run --offline --no-project python check4.py 3`.

## 2. Not checked

* The §§1–2 cited inputs, which I assumed: EISEN §§8,10 (dual graph, nonnegative directed circuits, reduced readings that cross no common slit), MINWIND §§5–6 (same relative state means same cell; cyclic tapes are mixed) and SPLICE §1 (paired positive words are realised).
* In §2, the monotonicity of feasible tile intervals and "ordered feasible visits can be realised together". I checked these only for plausibility.
* In §3, the general sign formula `4ν = …` for signed words, and positivity of the outer exponents. Only the one instance above was checked.
* The prime-density claims in §4: Dirichlet and the CRT reducedness were checked by reading only (`gcd(28553,67·869)=1` was not recomputed).
* All of §5 and §6.
* F-screens beyond reading.

## 3. Required fixes (by location)

* **F1 (§3, citation; required).** `[THREE](THREE.md)` does not exist at `0cc1444e7`. It lives on the unmerged branch `side-agent/z122-three`. "BRIDGE §4" has no link. Either pin THREE to a commit, or merge it first, or state that §3 is self-contained (it is: (4) and the exit are derived in place). Link `../z121/BRIDGE.md`.
* **F2 (§1 item 1, wording).** "Every directed O-walk in the marked graph ending at O" must say *starting and ending at O* (based at `O₊`). As literally stated, a walk from an arbitrary vertex is not covered by the proof.
* **F3 (§1 proof of 2; §2 converse).** The description "old prefix followed by T's final arm, T's first arm followed by old suffix" assumes that T traverses the reversed stretch as one consecutive backward run, `T=T₁·(stretch)⁻¹·T₂`. For the §1 conclusion this is unnecessary: P minus one contiguous stretch is a prefix and a suffix, each touching O, so it is connected to O anyway. Say so. The §2 converse ("every single-stretch target comes from a pair (1)") does need that form. Define "single-stretch target" accordingly.
* **F4 (§2 proof of the rule, "A reversed O exit costs at most one, so the net exits suffice").** This is unclear. Replace it with the direct argument: no O exit of P is ever reversed. That would need x=(0,0), hence b=(0,0) (since a≥(1,1) because all tapes start with A), hence D=D′P with ν(D)≥r, a contradiction. The net exit count is then that of D′ alone.
* **F5 (§2 "Two loans").** State explicitly that for a general supplied P the conclusion "`D₁P⁻¹C₂` is directed after reduction" is a free-group statement. A physical directed return then follows from SPLICE §1, if the reduced tapes are paired positive with the right exterior letters. Say which of these is claimed.
* **F6 (§0 Result).** "Two disjoint one-letter loans do pay on an infinite family of degree-three paths" should carry its scope in the sentence itself: P is not of minimum odd winding, and these primes already have Type II (★). Otherwise it reads stronger than the Scope line allows.
* **F7 (§4, ★).** ★ is used without definition in this note. Say that `K M K*` is itself a directed Type II return (3+3 runs, ν=1, verified), i.e. the payment is ordinary Type II.
* **F8 (§4 evidence, recommended).** The arithmetic is labelled PROVED by "direct multiplication", but no replay is committed. Cite this review's replay, or add a script. Note also that "d large" is not needed for the exact identities: all checks pass at the smallest admissible d=14330.

None of these changes a conclusion. F1 is the only item that would block an export as is.

## 4. Replay script (as run)

```python
# replay.py
from fractions import Fraction as Fr
def mul(X,Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
I=((1,0),(0,1))
def A(k): return ((1,0),(2*k,1))
def B(k): return ((1,-2*k),(0,1))
def inv(X): (a,b),(c,d)=X; assert a*d-b*c==1; return ((d,-b),(-c,a))
def word(runs, start='A'):
    M=I; L=start
    for e in runs:
        M=mul(M, A(e) if L=='A' else B(e)); L='B' if L=='A' else 'A'
    return M
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def dsum(h,k):
    def s_rec(a,b):
        a%=b
        if a==0: return Fr(0)
        return Fr(-1,4)+Fr(a*a+b*b+1,12*a*b)-s_rec(b,a)
    return s_rec(h,k)
def Phi(M):
    (a,b),(c,d)=M
    if c==0: return Fr(b,d)
    return Fr(a+d,c)-12*(1 if c>0 else -1)*dsum(d,abs(c))
def nu(Fruns,Gruns):   # normalized tapes; original g = letters exchanged and inverted
    Fm=word(Fruns); g=[-e for e in Gruns]; gm=word(g,'B')
    return (Phi(Fm)-Phi(gm)+2*(sum(Fruns)-sum(g)))/12
def closes(Fm,Gm,p):
    H=((0,1),(p,0)); return mul(H,Fm)==mul(Gm,H)
```

`check4.py` (abridged to the assertions; product-law spot check omitted):

```python
from replay import *; import sys
found=[]; d=426
while len(found)<int(sys.argv[1]):
    p=67*d+11
    if p%840==1 and is_prime(p): found.append(d)
    d+=869
for d in found:
    p=67*d+11; u=6*d+1; L=(d+3)//11; U=u+L; Z=17*d+3; t0=(5*d+3)//79; a=(20*p+31)//79
    assert 11*L==d+3 and 11*U==p+3 and 79*t0==5*d+3 and 79*a==20*p+31
    H=((0,1),(p,0)); rel=lambda F,G: mul(inv(G),mul(H,F))
    X=rel(word([1,20,t0]),word([a,1,1,1])); assert X==((2*d,-11),(-(d+1),-28))
    Y=rel(word([1,20,t0]),word([a,1,1,1,1])); assert Y==((2*d,-11),(-(5*d+1),-6))==mul(inv(A(1)),X)
    assert rel(word([u]),word([3,1]))==Y
    assert closes(word([1,20,t0,17,1]),word([a,1,1,2,Z]),p)
    assert closes(word([u,17,1]),word([3,1,-1,1,Z]),p) and closes(word([U,1,3]),word([3,1,U]),p)
    P=([1,20,t0+L+1,1,1,1,a],[a,1,1,1,t0+L+1,20,1]); C=([1,20,t0,17,1],[a,1,1,2,Z])
    D=([1,20,t0+L,1,3],[a,1,1,1,U+1]); star=lambda W:(W[1][::-1],W[0][::-1])
    for name,W in [('P',P),('C',C),('D',D),('C*',star(C)),('D*',star(D))]:
        assert closes(word(W[0]),word(W[1]),p)
        for tape in (0,1):              # no internal O: solve lower-left ≡ 0 inside each A run
            M=I; Lt='A'; pos=0; tot=sum(W[tape])
            for e in W[tape]:
                if Lt=='A':
                    c,dd=M[1][0],M[1][1]
                    if dd%p:
                        k=(-c*pow(2*dd,-1,p))%p; assert not (1<=k<=e and pos+k<tot)
                    else: assert c%p
                    M=mul(M,A(e))
                else: M=mul(M,B(e))
                pos+=e; Lt='B' if Lt=='A' else 'A'
        print(name, nu(*W))
    print(nu([u,17,1],[3,1,-1,1,Z]), nu([U,1,3],[3,1,U]), Z%d)   # 1, 1, 3
```

The output at all three d values is P 3, C/D/C*/D* 2, K e⁻¹ R 1, K M K* 1, with no assertion failures.
