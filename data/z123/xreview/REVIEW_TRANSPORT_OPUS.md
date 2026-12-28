# REVIEW_TRANSPORT_OPUS — hostile cross-lab review of z123 TRANSPORT §§1–3

Reviewer: Claude Opus 5.5 (author lab: Astra). Object: `notes/z123/TRANSPORT.md` at `34b5bf43e`, the whole diff
`d9d8e4c6e..34b5bf43e`, which is the note only (no scripts or data). Read via `git show`. Any math the author pins
separately later is **not** covered.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and no major flaw. §§1–2 (the one-turn completion
theorem) check line by line by hand. An exact exhaustive replay of all exceptional targets at the 298 primes
`p≡1 (4)`, `p≤6000`, that carry any, found **zero** mismatches between the predicted and the actual completion sets. The
§3 deductions are correct relative to LOAN §§2,7–10 and THREE §§3,8,12. The fixes are for wording, labels, one missing
justification and novelty scope.
**Triage:** BARRIER-SCOPED. Merge it into the LOAN R2 line of FRONTIER §6 ("opposite exceptional loans: synchronize; at
degree three the payment is the explicit test C or D"). **STATUS delta:** none (agrees with the note).

## 1. What is actually proved (restated)

Take an exceptional signed target (1), i.e. LOAN (5), oriented with `d>0`, with its single reverse `A` on g at f prefix
`A^u B^i`. Its two arms are U (before the reversal) and V (after it).
* **Theorem (§§1–2).** A winding-one directed O-return has suffix V iff `d | X`, where `X=(p+E)/4`. Then it is unique
  and given explicitly by (4C).
* A winding-one return has prefix U iff X has a divisor `H≡−d (mod E)` with `c=(n+ℓ)S/H≥i`. Such returns correspond
  bijectively to those H.
* **Corollary (§3).** If a degree-three P carries opposite exceptional loans that are ordered on the grid, the LOAN §10
  three-piece split has a winding-one piece. That piece has a prefix or suffix arm, so test C or D holds for at least
  one target at its original cut.
* For conflicting (incomparable) loans, LOAN §§8–10 force both sides to be the self-dual terminal configuration. This
  gives `d₁=S₂, d₂=S₁, n₁S₁=n₂S₂`, so **both** C tests hold, at any winding.
* **Shortest half.** If the reversed edge of an exceptional target lies on a shortest half-path J to a negative Fricke
  cell, then `I V` is a winding-one return, so C or D holds.

Each conclusion only identifies *which* explicit Type II solution pays. None of them supplies the loans.

## 2. Line-by-line audit

**§1 setup and (1).**
* `E=W+4d`, `u=nE+d`, `w=hW−d`, `hZ=nS+vd` and `vW=R+S+Z` are LOAN (4)/(6). Asserted in the replay for every target.
* `Y>2v/3 ⇔ R+4S>2Z+4vd`. Checked: `3(R+2S)>2(R+S+Z)+4vd`.
* `R>2vd` follows via `4S≤R+1`.
* **Observation (O1):** `W>2d` in (1) is **redundant**: `vW=R+S+Z>2vd`. The replay confirms this: dropping `W>2d`
  (RELAX=2) gives the identical target set up to 6000. LOAN (5) carries the same redundancy. This is harmless but
  worth one clause.
* Open edge. In the shifted chart the slit has endpoints `x₀=(R+4id)/(2d)>1` and `x₁=2i−Y`. Meeting the open standard
  quadrangle ⇔ `x₁<1` ⇔ `2i−1<Y`.
  * Independently replayed at the cell level: tail and head cells are available ⇔ `2i−1<Y`, for every `0≤i≤v`. This is
    the overlap test of REVIEW_LOAN_OPUSC on the relative matrix `G⁻¹HF`, run on 93 targets at all primes ≤1800 with
    total length ≤400.
  * At every such i, the U arm from O and the V arm to O are realized by monotone available grid paths (376 positions,
    0 failures).

**(2)–(4) and the sufficiency direction.**
* `X=uS=wZ+d`. Checked.
* The C list `(d,hZ/d,w; wZ/d,h,Z)` satisfies (5) identically: `4as−p=4fz−p=W`, `(a+f)/t=(d+w)/h=W`, `st=cf`, `tz=ca`.
* The D list `(u,tS/H,H; S,t,X/H)` with `t=n+ℓ` satisfies (5): `u+H=tE` and `4X−p=E`.
* Integrality in D: `H|tS` because `(H,E)=1`. That is `gcd(4X,E)=gcd(p,E)=1`. The script asserts `H|tS` and it never
  fails.
* `(d,E)=(u,E)=1`. Proof: `gcd(u,E)|p`, and `E<p/3` from `p=4uS−E>(4S−1)u>3E`. The note says only "E<p"; it is true, but
  the reason is not given. Asserted.
* The C-list B length `hZ/d=v+nS/d>v`. Correct.
* "Denominators `(p+W)/4`, `(p+E)/4`". Correct.

**Necessity for U.**
* `f=ℓE−d+j(4tS−1)` re-derived from `a+f=mt` with `m=E+4jS`.
* If `j≥1`: `f−tS≥ℓE−d+3tS−1>tS−1≥0` by `d<2nS≤2tS`. Hence `f>tS`, contradicting `cf=tS`. Correct.
* If `j=0`: then `f=H`, `ℓ≥1` and `z=X/H`, and the condition `c≥i` is exactly the prefix requirement. Correct,
  including the case `i=0`.

**§2, necessity for V. Every step re-derived by hand.**
* (6a) follows from `ca=tz` and `bδ=0`.
* (6b) is equivalent to `kW′+4d′m=p`. For `δ=0` this is `Wq−4dZ=4wZ−W=p`. For `b=0`, `δ≥1` it is
  `qW′−4Z(d+δq)=qW−4dZ=p`. The note does not show this, but it holds.
* (7) ⇔ `(2i−1)(W+2d)<R+2S`. Expanded.
* `ℓ=0` forces `δ=0` (`q>hZ`) and gives C.
* `ℓ,j≥1`: `2m+3W+2d≥1+2W>1` contradicts (7).
* `i=0` is excluded by `R=4ℓ(R+S)−1`.
* (8b) follows from `k=q−4bd`.
* (8c) follows from `R+4S>2Z+4vd` and `S≤nS=hZ−vd`. It gives `6vd<(4h−1)Z−½`.
* `b≥2`:
  * `((2b−1)h−1)/b=2h−(h+1)/b` is increasing in b and equals `(3h−1)/2≥(4h−1)/3` at `b=2`.
  * The contradiction also needs `(2b+2)d≤2vd`, i.e. `v≥b+1`. That was established just above, but the note leaves
    this step implicit.
* `ℓ≥2`: also uses `(5h−2)Z≥(4h−1)Z`, which is implicit.
* `b=ℓ=1`. All of these were re-derived:
  * the S formula;
  * `4vd<((5−v)h−v+1)Z`;
  * the exclusion of `v≥3`, which also works for `h=1`, where the right side is ≤0;
  * `(3n+1)S=(h+1)Z+1`;
  * `4S+5>(4h−2)Z` (via `16d=(8/3)(S+(2h−1)Z−1)`);
  * `(h−1)Z<2`. This allows `h=2, Z=1`, which `hZ≥3` correctly excludes;
  * `(n+1)S=4d+1` with `S≥2d`, which has no solution n.
* **The theorem is correct.**

**§3 Corollary, ordered branch.**
* The three pieces `P₀V₁, U₁P₁V₂, U₂P₂` have the correct endpoints: P traverses `e_j` from tail to head, and `T_j` goes
  O→head→tail→O.
* Total winding is 5, by edge-cochain cancellation. Each piece is nonempty and directed, so ≥1, so some piece has
  winding 1.
* That piece has no internal O, and by the sign formula it has 3+3 runs, so it lies in the class (5).
* Reorientation sends a prefix to a suffix. §1 needs only **necessity** (word level), which needs no geometry. Correct.
* The positions are the original cuts, since the ordered retiming of LOAN §2 moves nothing.

**§3 conflict branch.**
* The reading of LOAN §§8–10 is right. All conflicts are 1–1. After the B strip, both remaining words are `(AB)^s`
  with equal emptiness. §10 kills `s≥1`. So `C=N_g` and `N_f=pN_g⁻¹`.
* `det N=−p` (checked symbolically and asserted on every terminal matrix). This gives `d̂_f=−Ẑ_g`, `k_f=k_g`,
  `Ŵ_f=Ŵ_g`, `Ẑ_f=−d̂_g`.
* The `±` sign is forced by `k>0`.
* **Missing justification (F3):** "Both orientations are reversed from (1)" needs `d̂_j=−Ẑ_{j′}<0`, because Ẑ is a
  positive exponent in either orientation. The note does not say this. Once it is added, the rest follows:
  * `d₁=S₂` holds;
  * in the reversed terminal placement (current `i=v=1`), `k=q−4d=R`;
  * so `n₁S₁=n₂S₂`, and `d_j|n_jS_j`.
* C is i-independent, so it transfers to the original cut. Correct. The warning about moves off the B street is apt.
* Replay: I searched all terminal matrices (both orientations, `v=1`) for algebraic pairs `N₂=±pN₁⁻¹`. This is a
  superset of the true conflicts, since rectangle availability is not imposed. Up to 6000 the search finds 24 primes. The
  ones ≤1597 are exactly REVIEW_LOAN_OPUSC's nine conflict primes.
  * Every pair is rev/rev.
  * Every pair is the **same target paired with itself** (`d=S`).
  * Both C tests hold in every pair.
  * The positive-orientation terminal never pairs, as the missing argument predicts.

**Symmetric single loan.** `T*` is an exceptional loan on the opposite tape of `P*=P`, and its normalization returns
T's parameters and i. Correct. **But** THREE §12 already gives Type II at `r=3` for *any* single backwards edge on a
symmetric P. LOAN §7 also already gives Type II at degree three for opposite exceptional loans. So the corollary's new
content is only the identification of the test (see F4).

**Shortest half.**
* `UL` is directed O→M, so `ν(UL(UL)*)≥r`.
* `2ν(ULJ*)=ν(UL(UL)*)+r` by additivity and `c(J*)=c(J)`.
* `c(U)+c(V)=1+c(e)` and `c(J)=c(I)+c(e)+c(L)` give `ν(ULJ*)+ν(IV)=r+1`.
* Hence `ν(IV)=1` and UL is also shortest. Correct.
* The closing sentence also holds: on symmetric odd P, ordered T, T* with neither test require every piece ≥2, so
  `r+2≥6`, so `r≥5`. Conflicts pay by C anyway.
* It should say *exceptional* and point to THREE §12 "Gap for R2", where the shortest-half idea is proposed (F5).

## 3. Challenges

* **C1 (non-vacuity of the tests).**
  * Up to 6000 there are 744 targets and 7937 open positions.
  * C holds for 587 targets. C or D holds at 7546 positions, so 391 positions fail both.
  * 152 targets have **neither** C nor any D divisor. For those, no arm completion pays at any i. THREE §2's p=1217
    example is one of them.
  * The `c≥i` clause in D is load-bearing: at 2297 positions a D divisor exists but every `c<i`.
  * So the corollary has teeth: such targets can never be ordered opposite loans on a degree-three return. The actual
    supply of loans on any P remains untested (as in REVIEW_LOAN_OPUSC O2).
* **C2 (hypotheses carry weight).** I dropped `Y>2v/3` but kept the open edge and `W>2d` (RELAX=1). This gives 16
  mismatches. Examples:
  * p=229: a second suffix completion `(12,1,10;5,2,6)` beside C;
  * p=53 and p=857: prefix completions with no D divisor.

  Dropping both hypotheses gives 1024 mismatches. So the theorem is not a disguised identity.
* **C3 ("stronger" is ambiguous).** "C is in general stronger than LOAN §3's `d|(d,h)²Z`" is true as a *hypothesis*:
  with `d=gd′`, C is `d′|Z`, and LOAN (6) is `d′|gZ`. So C ⇒ (6), and the converse fails at 14 of the 744 targets. A
  reader may parse it the other way.
* **C4 (where the geometry enters).** The realization paragraph of §1 ("a retiming realizes the arm at the very same
  cut") is terse. It is only needed for the "exactly … in case" sufficiency direction, and the cell replay supports it.
  No §3 deduction uses it; they use word-level necessity only. The note should say so.
* **C5 (§0 wording).** "Even before checking what happens at the middle splice" is misleading. When the winding-one
  piece is the middle splice `U₁P₁V₂`, the proof uses exactly that splice, which then tests both targets. Presumably
  the intended meaning is "without deciding which of the three pieces pays".

## 4. Required fixes (by location)

1. **§0 Label:** add LOAN §2 (ordered retiming, used in §3) and MINWIND §5 (equal relative state ⇒ same cell). Cite
   EISEN (7)/BRIDGE (1) for (5). Note that §§1–2 are pure arithmetic plus the sign formula.
2. **§0 Review:** replace "none" with this review.
3. **§3 conflict branch:** add "since `d̂_j=−Ẑ_{j′}` and Ẑ>0, both loans are in the reversed orientation (the
   positive terminal placement cannot occur)". Optionally add that all observed conflicts are self-paired (`d=S`).
4. **§0 Result / §3 Corollary:** state that Type II at degree three is already given by LOAN §7 (opposite loans) and
   THREE §12 (a single edge on symmetric P). TRANSPORT adds which explicit solution pays (C or D at the original cut),
   plus the any-winding C for conflicts. Reword "even before checking … middle splice" (C5).
5. **§3 Shortest half:** say "exceptional target (1) whose reversed edge lies on J". Point to THREE §12 "Gap for R2" as
   the source of the idea. In the last sentence say "opposite exceptional loans T, T*".
6. **§1 wording:**
   * Clarify C3 ("C implies LOAN (6), not conversely").
   * Give the reason `E<p/3` for `(u,E)=1`.
   * Note that `W>2d` is implied by `Y>2v/3` (O1).
   * Add that only necessity is used downstream (C4).
7. **§2:** make the implicit steps `v≥b+1 ⇒ (2b+2)d≤2vd` and `(5h−2)Z≥(4h−1)Z` explicit, and state `kW′+4d′m=p` as
   the source of (6b).
8. **Notation (minor):** H is both LOAN's `[[0,1],[p,0]]` and the D divisor, and X clashes with LOAN's prefix words.
   Rename the divisor (e.g. `η`). The F2 screen line "The two widths give 4" is cryptic; spell it out or drop it.

## 5. Coverage

**Checked.**
* All of §§0–3 read line by line.
* §§1–2 algebra re-derived by hand.
* §3 deductions against LOAN §§2,7–10 and THREE §§3,8,12 (read at `d9d8e4c6e`).

**Replayed.** Exact integers, `uv run --offline --no-project`, `ulimit -v 2000000`, one process, each run <90 s, <100
MB.
* **T1** (`transport_replay.py`, embedded below):
  * enumerates **all** positive-d exceptional targets, which is provably exhaustive because `u∈(p/4S, p/(4S−1))`;
  * asserts `HF=GH` and all of (1);
  * computes **all** one-turn returns at p (exhaustive, since `m≤p`);
  * compares the actual prefix and suffix completion sets with the C/D predictions at every open position;
  * covers every prime `p≡1 (4)` up to 6000, in four relaxation modes.
* **X** (cross-check): T1's target set equals a brute-force `HF=GH` search in the box `nS,hZ≤2p`, for p<400.
* **T2** (`cells_check.py`): cell-level open-edge ⇔ `2i−1<Y`, and arm realizability. Primes ≤1800, total length ≤400.
* **T3** (`conflict_check.py`): algebraic terminal pairs `N₂=±pN₁⁻¹` up to 6000.

**Not checked.**
* LOAN §2's retiming/rectangle geometry and LOAN §§8–10, which are taken as reviewed (REVIEW_LOAN_OPUSC).
* The `c(J*)=c(J)` star symmetry, and the existence of shortest halves through an exceptional edge.
* Whether any P, minimal or not, actually admits an opposite exceptional pair.
* Edge-level (rather than cell-level) dual-graph validity in T2.
* No upstream re-audit.

### Embedded replay script (T1)

```python
# Independent replay for REVIEW_TRANSPORT_OPUS (z123 TRANSPORT §§1-3).
# Exact integer arithmetic. Usage: uv run --offline --no-project python transport_replay.py PMAX [RELAX]
# RELAX: 0 exact class (1); 1 drop Y>2v/3; 2 drop W>2d (keep W>0); 3 drop both.
import sys
from math import gcd
from collections import defaultdict

def mul(X, Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
def Ap(a): return ((1,0),(2*a,1))
def Bp(b): return ((1,-2*b),(0,1))
def word(lst):  # alternating A,B powers starting with A
    M = ((1,0),(0,1))
    for k,e in enumerate(lst):
        M = mul(M, Ap(e) if k%2==0 else Bp(e))
    return M
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def divisors(n):
    out=[]; i=1
    while i*i<=n:
        if n%i==0:
            out.append(i)
            if i*i!=n: out.append(n//i)
        i+=1
    return out

def targets(p, relax):
    H=((0,1),(p,0)); out=[]
    S=1
    while 4*S-1 < p:
        ulo = p//(4*S)+1
        for u in range(ulo, 10**9):
            if u*(4*S-1) >= p: break
            E = 4*u*S-p
            if E<=0: continue
            n=1
            while n*E < u:
                d = u-n*E; W = E-4*d
                n += 1
                if W<=0: continue
                if relax in (0,1) and not W>2*d: continue
                nn=n-1
                X = u*S
                if (X-d) <= 0: continue
                R=4*nn*S-1
                for w in divisors(X-d):
                    Z=(X-d)//w
                    if (w+d)%W: continue
                    h=(w+d)//W
                    if h<1: continue
                    if (R+S+Z)%W: continue
                    v=(R+S+Z)//W
                    if v<1 or h*Z!=nn*S+v*d: continue
                    q=4*h*Z-1
                    Y2v = 3*(R+2*S) > 2*v*(W+2*d)
                    if relax in (0,2) and not Y2v: continue
                    F=word([u,v,w]); G=word([S,nn,-1,h,Z])
                    assert mul(H,F)==mul(G,H),(p,u,v,w,S,nn,h,Z)
                    assert E==W+4*d and u==nn*E+d and w==h*W-d and v*W==R+S+Z and 4*w*Z-p==W
                    assert v*E==q+S+Z and q-R==4*v*d
                    out.append(dict(u=u,v=v,w=w,S=S,n=nn,h=h,Z=Z,d=d,E=E,W=W,R=R,q=q,X=X))
        S+=1
    return out

def oneturns(p):
    H=((0,1),(p,0)); out=[]
    for m in range(1,p+1):
        if (p+m)%4: continue
        X=(p+m)//4; D=divisors(X)
        for a in D:
            s=X//a
            for f in D:
                z=X//f
                if (a+f)%m or (s+z)%m: continue
                t=(a+f)//m; c=(s+z)//m
                if s*t!=c*f or t*z!=c*a: continue
                assert mul(H,word([a,c,f]))==mul(word([s,t,z]),H)
                out.append((a,c,f,s,t,z))
    return out

def main():
    PMAX=int(sys.argv[1]); relax=int(sys.argv[2]) if len(sys.argv)>2 else 0
    stats=defaultdict(int); bad=[]
    examples=[]
    for p in range(5,PMAX+1,4):
        if not isprime(p): continue
        T=targets(p,relax)
        if not T: continue
        O=oneturns(p)
        stats['primes_with_targets']+=1
        for t in T:
            stats['targets']+=1
            u,v,w,S,n,h,Z,d,E,W,R,q,X=(t[k] for k in 'u v w S n h Z d E W R q X'.split())
            # §1 gcd claims and LOAN §3 comparison
            assert gcd(d,E)==1 and gcd(u,E)==1 and E<p
            Cflag = X%d==0
            assert Cflag==((n*S)%d==0)==((h*Z)%d==0)
            g=gcd(d,h); loan3 = (g*g*Z)%d==0
            if Cflag: assert loan3
            if loan3 and not Cflag: stats['loan3_not_C']+=1
            stats['C_holds']+=Cflag
            Y_num=R+2*S; Y_den=W+2*d
            for i in range(0,v+1):
                if not (2*i-1)*Y_den < Y_num:   # open edge 2i-1<Y
                    continue
                stats['positions']+=1
                b=v-i
                # suffix V=(B^b A^w, B^h A^Z)
                suf=[o for o in O if o[5]==Z and o[4]>=h and
                     ((b>=1 and o[2]==w and o[1]>=b) or (b==0 and o[2]>=w))]
                predC=[(d,h*Z//d,w,w*Z//d,h,Z)] if Cflag else []
                if sorted(suf)!=sorted(predC):
                    bad.append(('V',p,t,i,suf,predC))
                # prefix U=(A^u B^i, A^S B^n)
                pre=[o for o in O if o[3]==S and o[4]>=n and
                     ((i>=1 and o[0]==u and o[1]>=i) or (i==0 and o[0]>=u))]
                predD=[]
                for Hd in divisors(X):
                    if (Hd+d)%E: continue
                    l=(Hd+d)//E
                    if (n+l)*S % Hd: raise AssertionError('c nonintegral')
                    c=(n+l)*S//Hd
                    if c>=i: predD.append((u,c,Hd,S,n+l,X//Hd))
                if sorted(pre)!=sorted(predD):
                    bad.append(('U',p,t,i,pre,predD))
                stats['D_holds_pos']+= bool(predD)
                stats['C_or_D_pos']+= bool(predD) or Cflag
                if not predD and not Cflag and len(examples)<5:
                    examples.append((p,t,i))
    print('PMAX',PMAX,'relax',relax,dict(stats))
    print('mismatches',len(bad))
    for x in bad[:8]: print(x)
    print('neither-test examples',examples)

main()
```

### T2 / T3 (helpers; they load T1's functions)

```python
# TRANSPORT §1 open-edge claim and arm realizability on the prefix grid (cell = overlap of Q0 and M(Q0), M=G^-1 H F,
# overlap test as in REVIEW_LOAN_OPUSC). Checks: loan edge (tail & head cells) available iff 2i-1<Y, 0<=i<=v;
# and monotone available grid paths realize U from O and V to O at every such i.
import sys
from fractions import Fraction as Fr
from math import gcd
sys.argv=['x','5']
src=open('transport_replay.py').read().replace('\nmain()\n','\n')
ns={}; exec(src,ns)
isprime,targets,mul=ns['isprime'],ns['targets'],ns['mul']
def img(M, pt):
    x, y = pt
    a = M[0][0]*x + M[0][1]*y; b = M[1][0]*x + M[1][1]*y
    if b < 0: a, b = -a, -b
    if b == 0: return (1, 0)
    g = gcd(a, b); return (a//g, b//g)
def key(pt): return (1, 0) if pt[1] == 0 else (0, Fr(pt[0], pt[1]))
Q0 = [(-1,1),(0,1),(1,1),(1,0)]
def in_closed_arc(x, a, b):
    kx, ka, kb = key(x), key(a), key(b)
    if ka <= kb: return ka <= kx <= kb
    return kx >= ka or kx <= kb
def separated(P1, P2):
    s = sorted(P1, key=key)
    for t in range(len(s)):
        a, b = s[t], s[(t+1) % len(s)]
        if all(in_closed_arc(x, a, b) for x in P2): return True
    return False
def avail(M):
    P2 = list({img(M, v) for v in Q0})
    return len(P2) == 4 and not separated(Q0, P2) and not separated(P2, Q0)
A1=((1,0),(2,1)); B1=((1,-2),(0,1)); Ai=((1,0),(-2,1))
def inv(M): return ((M[1][1],-M[0][1]),(-M[1][0],M[0][0]))
def prefixes(letters):
    out=[((1,0),(0,1))]
    for L in letters: out.append(mul(out[-1],L))
    return out
def path_exists(Fp,Gp,a0,b0,a1,b1,H):
    # monotone path through available cells from (a0,b0) to (a1,b1)
    ok={}
    for a in range(a0,a1+1):
        for b in range(b0,b1+1):
            if not avail(mul(mul(inv(Gp[b]),H),Fp[a])): ok[(a,b)]=False; continue
            if (a,b)==(a0,b0): ok[(a,b)]=True; continue
            ok[(a,b)]=(a>a0 and ok[(a-1,b)]) or (b>b0 and ok[(a,b-1)])
    return ok[(a1,b1)]
PMAX=int(sys.argv[1]) if len(sys.argv)>1 else 2000
stat=dict(pos=0,edge_mismatch=0,Ufail=0,Vfail=0,targets=0)
for p in range(5,1801,4):
    if not isprime(p): continue
    H=((0,1),(p,0))
    for t in targets(p,0):
        u,v,w,S,n,h,Z,R,W,d=(t[k] for k in 'u v w S n h Z R W d'.split())
        if u+v+w+S+n+h+Z>400: continue
        stat['targets']+=1
        Fl=[A1]*u+[B1]*v+[A1]*w; Gl=[A1]*S+[B1]*n+[Ai]+[B1]*h+[A1]*Z
        Fp=prefixes(Fl); Gp=prefixes(Gl)
        for i in range(0,v+1):
            a=u+i
            head=avail(mul(mul(inv(Gp[S+n]),H),Fp[a])); tail=avail(mul(mul(inv(Gp[S+n+1]),H),Fp[a]))
            open_=(2*i-1)*(W+2*d)<R+2*S
            if (head and tail)!=open_: stat['edge_mismatch']+=1; print('edge',p,t,i,head,tail,open_)
            if not open_: continue
            stat['pos']+=1
            if not path_exists(Fp,Gp,0,0,a,S+n,H): stat['Ufail']+=1
            if not path_exists(Fp,Gp,a,S+n+1,len(Fl),len(Gl),H): stat['Vfail']+=1
print(stat)
```

```python
# TRANSPORT §3 conflict branch: terminal loan matrices with N2 = ±p N1^{-1}; check orientation, identities, C tests.
import sys
sys.argv=['x','5']
src=open('transport_replay.py').read().replace('\nmain()\n','\n')
ns={}; exec(src,ns)
isprime,targets=ns['isprime'],ns['targets']
PMAX=int(sys.argv[1]) if False else 6000
found=0; ps=[]
for p in range(5,PMAX+1,4):
    if not isprime(p): continue
    Ns=[]
    for t in targets(p,0):
        if t['v']!=1: continue
        d,S,Z,W,E,R,q=(t[k] for k in 'd S Z W E R q'.split())
        # positive orientation, i=v=1 (needs 2i-1<Y i.e. Y>1)
        if (W+2*d) < R+2*S:
            Ns.append((((2*d,-q),(-W,2*Z)),'pos',t))
        # reversed orientation, current i=v=1 (original i=0, always open)
        Ns.append((((-2*d,-R),(-E,2*S)),'rev',t))
    for N1,o1,t1 in Ns:
        a,b=N1[0];c,dd=N1[1]
        det=a*dd-b*c; assert det==-p,(det,p)
        pinv=((-dd,b),(c,-a))  # p*N1^{-1} = (p/det)*adj = -adj
        for N2,o2,t2 in Ns:
            if N2==pinv or N2==tuple(tuple(-x for x in r) for r in pinv):
                found+=1; ps.append(p)
                C1=t1['X']%t1['d']==0; C2=t2['X']%t2['d']==0
                print(p,o1,o2,'same' if t1 is t2 else 'diff','C:',C1,C2,
                      'd1=S2',t1['d']==t2['S'],'n1S1=n2S2',t1['n']*t1['S']==t2['n']*t2['S'])
print('matches',found,sorted(set(ps)))
```
