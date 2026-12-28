# Hostile cross-model review, round 2: `notes/z123/COST.md` §§4–5 at `567667d7f`

Reviewer: Opus 5.5 (Claude), side session `z123-rcostc`. Author: Astra (GPT). Scope: only the second-round additions,
`git diff f9b20bf5c..567667d7f`. These are the §0 edits, §4 (CF donors), §5 (folding) and the new
`scripts/z123_cost.py`. §§1–3 come from round 1 (`REVIEW_COST_OPUS.md`, ACCEPT-WITH-FIXES) and are taken as stated.
I checked only their interface with §§4–5.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error, no CLAIMED proof of ES and no major flaw. The fixes are
citations, scope and wording. **Triage: agree with BARRIER-SCOPED plus partial donor supply.** The R2 content is a donor
construction for m, the even-allowed minimum, and not for r or ES. STATUS delta: none (agree). It deserves at most one
FRONTIER §6 line, merged with the existing COST line. It does have one clean corollary that the note omits (S1 below).

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| ordinary CF → HJ conversion rule; the `a₀=3` absorption; `[D]` case; length formulas `Σ_{odd}a_i+1[j even]`, `a₀−3+Σ_{even>0}a_i+1[j odd]`; (9) | by hand (parity bookkeeping of the rule, both orderings) + script | ✓ |
| all output digits even positive, both lengths odd | by hand (rule; continuant parity) + script | ✓ |
| `3U<D`, U odd | by hand (`a₀≥3`; `gcd(U,D)=1`, `4∣D`) | ✓ (one clause each; the note just asserts it) |
| mod-4 sign agreement: `K(L∖last)=U`, `K(M∖last)=T−U≡U (4)`; even-length even-digit K ≡ `(−1)^{len/2}` (4) | by hand | ✓. This also gives `|L|≡|M| (4)`, hence `4∣Σa_i`. The note leaves this implicit; it is needed for (7) to be an integer. |
| `K(L∖first)=X=U⁻¹ mod D` via the Dodgson identity | by hand | ✓ |
| `B=((D−X)T−2)/D`: integrality, `B=T−X+2c`, `B(T−U)≡1 (T)`, `0<B<T` for `T>2`, D=4 value 1 | by hand + script | ✓ |
| G entries `pT`, `(pTX+2)/D`, `(pT+D)/2`, F entries | by hand (two of them) + script | ✓ |
| **paired identity `H_tF=GH_t` identically in t**, `v=(t−1)/D` | independent exact polynomial-in-t engine, **all admissible (D,U), 4∣D≤1024: 1844 pairs** | 0 failures. This covers every prime p in each class at once, not just p<4000. |
| `K_n(0)=0`, `K_{n−1}(0)=2/D`, `K₁(0)=1−X/D`, `0<K_i(0)≤1` for i<n | same engine, all 1844 pairs; by hand: PD on (0,p] by the §3 lemma, PSD at 0, null-vector propagation, convexity (interior digits ≥2) | ✓ |
| **no-internal-portal core**: every partial-run prefix continuant in the M positions has `D·K(0)` a nonzero integer of size ≤D | same engine, every partial even digit of every M run, all 1844 pairs | ✓. With `D·K(p)≡D·K(0) (p)` and `D<p` this proves the M-run claim for **all** p in each class. |
| first run (`c=2,…,x<p`, `d=1`) and last run (step `2d`, `d≢0` by `ad≡1`, `z/2=1+(p−1)/4<p`) | by hand | ✓ |
| prefix tile ↔ portal: O iff `c≡0`, E iff `d≡0` (p) | read SWITCH §1 ("a zero in either order is a projected portal") and Θ=F∩Γ₀(p), cosets ↔ `[c:d]` | ✓, but the note cites only SWITCH §2 (fix C1) |
| retiming: f tiles are fixed by the f word; empty-f-prefix/suffix visits are excluded by nonempty tapes on O-returns and O→E legs | read EISEN §§8,13, MINWIND §1 | ✓ |
| parity: `(pTX+2)/D≡2D⁻¹`, `(q/p)=1` for odd `q∣D`, `(2D/p)=(2/p)^{k+1}`, EISEN (5) `(−1)^ν=χ` | by hand. Combinatorially, ν even ⇔ `8∣D` for all 1844 pairs | ✓ |
| (8): `D=16,U=3`, `[5;3]`, `X=11`, `T=10`, `L=[2,2,6]`, `M=[4,2,2]` | by hand + direct matrix check at p=12433 (identity, all proper letter-prefix rows nonzero mod p, ν=2) | ✓ |
| §5 fold: `(D−b)(D+b)+b²=D²` by splitting at the new middle; parity pattern preserved (`a` odd ≥3 ⇒ `a±1` even ≥2; ends `w₀`); digit sum doubles | by hand | ✓ |
| table seeds: `K⁺(5,3)=16`, `K⁺(3,8,5)=128`, `K⁺(3,2,14,5)=512`; costs 2, 4, 6; `[2^{k/2}−1,2^{k/2}+1]` numerator `2^k`, cost `2^{k/2−1}`; fallback `[2^k]` cost `2^{k−2}` | by hand | ✓ |
| lane script `scripts/z123_cost.py` | run under `ulimit -v 900000; timeout 25` | reproduces `§1 pairs: 1732 §4 pairs with internal portal check: 1230`, 0.4 s |
| **nonredundancy of the v₂=4 class** vs §1: primes p≡17 (32) where none of (2) with L∈{2,4} applies (no h≡3 (4) dividing p+1, p+4, 4p+1 and no h≡5 (8) dividing p+1, p+16, 16p+1) | own exhaustive divisor test, primes < 4·10⁵ | **24 of 2103** (first 12433, 33457, 34897, 42961, …). §4 is genuinely new there. Elsewhere §1 already gives m≤2. |

Engines: `/tmp/costrev2/chk.py` (exact `Fraction` polynomials in t), `wit.py` (witnesses, below), `red.py`
(redundancy). All ran with `uv run --offline --no-project`, `ulimit -v ≤2000000`, one process, each under 6 s. They are
not committed because the task permits only this file; the core checker is in the appendix.

**Not checked:** I did not re-audit the realization (EISEN §10 / COST §1: a positive A-ended pair with `H_pF=GH_p` is an
actual based return), the portal lemma itself, EISEN (5), or §§1–3. I computed no m or r and built no dual graph. I made
no external priority search; the repository has no earlier m≤2 statement for p≡17 (32) (`git grep`).

## 2. Substance

**§4 theorem.** Correct. The construction is EISEN §9's even-digit endpoint scheme, with the two denominators produced
from one ordinary CF by the classical ordinary→negative conversion. Stress points:
* "v odd" is necessary and sufficient for the parity of `x=1+Xv`, `y=1+(T/2)v` (X and T/2 are odd). So `D` is exactly
  the 2-part of `p−1` times an odd divisor. §5's `D=2^k, k=v₂(p−1)` is consistent with this.
* The proof is genuinely uniform in p: the identity holds in `ℚ[t]`, and every portal-relevant quantity is decided at
  `t=0` with denominator D. The `p<4000` replay is weaker than the proof. My polynomial check closes it for 4∣D≤1024.
* §3 consistency (a falsifier the note should state, C3): each §4 template has fixed D and lives only at `v₂(p−1)=v₂(D)`.
  §3's progression `1 mod M` with `2D∣M` escapes it. At `t=1`, `x(1)=1` is an odd doubled digit, so the exponents are
  positive and half-integral, exactly as the §3 lemma demands.

**No internal portal.** Correct and complete, with one citation gap (C1). The note's chain is: bottom row = (prefix
continuant, previous prefix continuant) up to sign; zero mod p ⇔ projected O/E tile; a proper nonempty f prefix never
hits it; empty f prefix/suffix visits are impossible. I verified every link. "On any retiming" holds because the
sequence of f tiles is determined by the f word alone.

**Parity.** Correct. A combinatorial cross-check (ν even ⇔ 8∣D on all 1844 pairs) is independent of EISEN (5).

**§5.** The fold identity and the table are correct. The sharpest claim, "cost O(v₂(p−1)) along infinitely many
valuations", is true. It is also **tight in order for this construction**, which the note does not say. For a regular CF
with digits ≥2, `K⁺≤∏(a_i+1)`, and `a/log₂(a+1)` is minimized at a=2. Hence every §4 donor has

    ν = Σa_i/4 ≥ log₂D/(4·log₂3/2) = log₂D/(2 log₂3) ≈ 0.315·log₂D ≥ 0.315·v₂(p−1).

So §4 can never give bounded m along growing valuation. The ambiguous last sentence of §5 should say this (C4).

## 3. Required fixes, by location

* **C1 (§4 "No internal portal", last paragraph; §0 Label).** Cite SWITCH §1 for the criterion "bottom row `[c:d]` of the
  prefix chart has a zero mod p ⇔ projected portal tile (c≡0: O, d≡0: E)". SWITCH §2 is the retiming lemma and does not
  state the criterion. Add MINWIND §1 and EISEN §13 (nonempty O→E legs) to the §0 Label inputs; they are used in the
  text.
* **C2 (§0 Review).** Replace "§§4–5 and replay unreviewed" with a pointer to this review. Name the coverage: symbolic
  identity and t=0 portal certificate for 4∣D≤1024, and lane replay.
* **C3 (§0 Scope).** Add the R2 scope:
  * each donor needs a specified divisor `4∣D∣p−1` with `(p−1)/D` odd, plus the CF parity pattern;
  * it bounds m only, not r, symmetric or centered minima;
  * the lower bound of C4;
  * the §3 compatibility sentence (fixed-D templates live at a fixed valuation, half-integral at t=1).
* **C4 (§5, sentence "A bounded cost on the unrestricted graph does not require the lists in §4").** Replace it by the
  lower bound `ν≥log₂D/(2log₂3)`: §4 donors are Θ(v₂) at best, so bounded m, if true, needs other returns. Disambiguate
  "no uniform logarithmic assertion": the claim is O(k) along the listed sequences, not for every k.
* **C5 (§4, minor form).**
  * Add one-clause reasons for "`3U<D`, U odd".
  * State `4∣Σa_i` explicitly (from `|L|≡|M| mod 4`).
  * Merge the duplicated D=4 caveats ("check directly" / "direct value is 1"). The general formula already gives B=1
    there; only the `0<B<T` argument needs `T>2`.

## 4. Suggestions (not required)

* **S1, a clean corollary.** §1 (p≡5 (8): m≤1), §2 (p≡9 (16)) and §4 (p≡17 (32)) together give **m≤2 for every prime
  p≡1 (4) with p≢1 (32)**. This is worth one sentence in §0.
* **S2, explicit witnesses (exact; with the §4 theorem PROVED for all p of each valuation).** These are the minimal-cost
  `D=2^k` lists. Each one was verified symbolically (identity in t and the t=0 portal certificate):

  | k | ν | list | k | ν | list |
  |---|---|---|---|---|---|
  | 4 | 2 | 5,3 | 13 | 6 | 3,2,6,2,2,2,4,3 |
  | 5 | 8 | 32 (only list) | 14 | 8 | 5,2,2,2,14,2,2,3 |
  | 6 | 4 | 9,7 | 15 | 8 | 5,2,6,8,4,4,3 |
  | 7 | 4 | 5,8,3 | 16 | 8 | 5,2,4,4,6,4,2,5 |
  | 8 | 4 | 5,2,4,5 | 17 | 10 | 7,2,6,10,6,4,5 |
  | 9 | 6 | 5,14,2,3 | 18 | 10 | 13,2,4,2,4,2,4,4,5 |
  | 10 | 8 | 9,16,7 | 19 | 10 | 9,4,8,4,2,2,2,2,2,5 |
  | 11 | 6 | 7,2,4,4,7 | 20 | 10 | 7,4,4,2,2,2,2,8,4,2,3 |
  | 12 | 8 | 9,6,8,9 | | | |

  Hence **m≤10 for all primes p≡1 (4) with v₂(p−1)≤20**, with D=2^k alone. The census is consistent with the 0.315k lower
  bound: the observed minimum is about k/2. The §5 seed table is far from optimal, e.g. cost 8 at k=16 against its 16.
  * **k=5 is a hole.** D=32 admits only `[32]`, so at p≡33 (64) §4 with D=2^k gives nothing beyond (3). An odd factor of
    `p−1` in D (divisor-dependent) is needed there.
* **S3.** State the redundancy fraction: §1's L≤4 tests already give m≤2 at 2079 of the 2103 primes p≡17 (32) below
  4·10⁵. The uniform statement matters only at the remaining primes (first 12433).
* **S4 (script).** In `check`, assert the odd tape lengths and that each tape contains B. Assert `4∣Σa`. In `folds`,
  also check the parity pattern. Replacing the p<4000 scan by the t-polynomial identity plus the t=0 certificate would
  make the replay cover the theorem rather than samples.

## 5. Triage and labels

* Labels: §4 PROVED, relative to the stated inputs plus SWITCH §1, MINWIND §1 and EISEN §13 (C1).
* Replay: EVIDENCE as labelled. My symbolic coverage makes the D≤1024 instances exact.
* BARRIER-SCOPED plus partial donor supply: agree. This is not HEADLINE or RECORD, since m is not ES or a listed
  relaxation.
* No STATUS change.
* At export, at most one FRONTIER §6 line, merged with COST's §3 line. It would read: "even portal-free donors from
  parity-restricted CFs of `D∣p−1`: m≤2 for p≢1 (32); cost Θ(v₂) intrinsic to the construction".

## Appendix: core checker (`chk.py`, run as `python chk.py 1024`)

```python
# Independent replay of COST §§4-5 (reviewer). Exact rationals; t symbolic as linear polys.
from fractions import Fraction as Fr
from math import gcd
import sys

def regcf(n,d):
    out=[]
    while d: out.append(n//d); n,d=d,n%d
    return out
def hj(n,d):  # negative CF digits by successive ceilings
    out=[]
    while d:
        a=-(-n//d); out.append(a); n,d=d,a*d-n
    return out
def K(ds):
    a,b=1,0   # K_{-1}=0? use K_0=1,K_{-1}=0
    prev,cur=0,1
    for x in ds: prev,cur=cur,x*cur-prev
    return cur
def admissible(D):
    res=[]
    for U in range(1,D//3+1,2):
        if gcd(U,D)!=1: continue
        a=regcf(D,U)
        if len(a)==1:
            res.append((U,a)); continue
        if a[0]%2==1 and a[0]>=3 and a[-1]%2==1 and a[-1]>=3 and all(x%2==0 and x>0 for x in a[1:-1]):
            res.append((U,a))
    return res
# polynomials in t: represent as (c0,c1) Fractions meaning c0+c1 t (all entries linear-ish? no: products) -> use dict deg->Fr
def padd(p,q):
    r=dict(p)
    for k,v in q.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v!=0}
def pmul(p,q):
    r={}
    for i,a in p.items():
        for j,b in q.items(): r[i+j]=r.get(i+j,0)+a*b
    return {k:v for k,v in r.items() if v!=0}
def pc(c): return {0:Fr(c)} if c else {}
def pev(p,t): return sum(v*t**k for k,v in p.items())
def mmul(X,Y):
    return [[padd(pmul(X[i][0],Y[0][j]),pmul(X[i][1],Y[1][j])) for j in range(2)] for i in range(2)]
def word(ds):  # doubled digits as polys; A^{e}=[[1,0],[2e,1]] -> lower-left = digit
    M=[[pc(1),{}],[{},pc(1)]]
    for i,d in enumerate(ds):
        S=[[pc(1),{}],[d,pc(1)]] if i%2==0 else [[pc(1),pmul(pc(-1),d)],[{},pc(1)]]
        M=mmul(M,S)
    return M

bad=[];npairs=0;costs={}
for D in range(4,int(sys.argv[1])+1,4):
    for U,a in admissible(D):
        X=pow(U,-1,D); T=D-2*U
        L=hj(D,U)[::-1]; M=hj(T,T-U)[::-1]
        assert K(L)==D and K(M)==T
        assert len(L)%2==1 and len(M)%2==1 and all(x%2==0 and x>0 for x in L+M), (D,U)
        assert len(L)+len(M)==sum(a)-2, (D,U)
        assert sum(a)%4==0
        cost=sum(a)//4
        assert (cost%2==0)==(D%8==0), (D,U,cost)
        v={0:Fr(-1,D),1:Fr(1,D)}
        x=padd(pc(1),pmul(pc(X),v)); y=padd(pc(1),pmul(pc(T//2),v)); z=padd(pc(2),pmul(pc(D//2),v))
        F=[x]+[pc(m) for m in M]+[z]; G=[pc(l) for l in L]+[y,pc(2)]
        WF=word(F); WG=word(G)
        tt={1:Fr(1)}
        # H_t F = G H_t : c = t g12, d = g11, a = g22, t b = g21
        a_,b_,c_,d_=WF[0][0],WF[0][1],WF[1][0],WF[1][1]
        ok = c_==pmul(tt,WG[0][1]) and d_==WG[0][0] and a_==WG[1][1] and pmul(tt,b_)==WG[1][0]
        if not ok: bad.append((D,U,'identity'))
        # prefix continuants at t=0
        Kv=[Fr(1)]; prev=Fr(0)
        for f in F:
            f0=pev(f,0); prev,cur=Kv[-1], f0*Kv[-1]-prev
            Kv.append(cur)
        n=len(F)
        assert Kv[n]==0 and Kv[n-1]==Fr(2,D) and Kv[1]==1-Fr(X,D), (D,U,Kv[n],Kv[n-1])
        assert all(0<k<=1 for k in Kv[:n]), (D,U)
        # partial runs in M positions 2..n-1 (1-indexed digits): value at 0 for each partial even digit e
        for i in range(2,n):
            m=M[i-2]
            for e in range(2,m+1,2):
                val=e*Kv[i-1]-Kv[i-2]
                N=val*D
                assert N.denominator==1 and N!=0 and abs(N)<=D, (D,U,i,e,val)
        # B formula
        Bv=((D-X)*T-2)
        assert Bv%D==0 and K(M[1:])==Bv//D and 0<Bv//D<T
        npairs+=1
        costs.setdefault(D,[]).append(cost)
print('pairs',npairs,'bad',bad[:5])
for k in range(2,13):
    D=2**k
    if D<=int(sys.argv[1]): print('k',k,'min cost',min(costs[D]),'one-digit',D//4,'#lists',len(costs[D]))
```
