# REVIEW_PORCH_OPUSB — hostile cross-lab review of z136 PORCH at `3996d8e4f`

Reviewer: Opus (Claude), the other lab from the Astra author. Object: `git show 3996d8e4f:notes/z136/PORCH.md`. I reviewed all of the new §3 (fixed reserve, flexible seed, marker, Chebotarev, LTE, fields) and every edit to §§0–2 since `48ff1204b`, checking them against the first review `c9fa3c286` (REVIEW_PORCH_OPUS.md). In `fe0055107..3996d8e4f` the lane adds only `notes/z136/PORCH.md`. The two z135 xreview files in that range are not lane work, and the lane has no scripts or data. Context read: HSUPPLY §§7–8 (labels (8) and the induction), LADDER §6, TOLL §§0,2 and z82 CAP_TO_ES §1 (the squareclass invariants), all at the same pin.

**Verdict: ACCEPT-WITH-FIXES (minor; form only).** I found no mathematical error in §3 or in the revised §§0–2. There is no CLAIMED proof of ES and no major flaw. Triage NULL and STATUS delta none are confirmed.

## 1. Edits to §§0–2 since `48ff1204b`, against the `c9fa3c286` required fixes

| fix requested by c9fa3c286 | status at 3996d8e4f |
|---|---|
| drop spurious `q≥7` | done (§1 Theorem, growth paragraph, §2 first sentence) ✓ |
| garbled nonsquare parenthetical | replaced by a correct sentence ✓ |
| second-root sentence: cite LADDER §6 and state the exclusion | done. The new argument is **stronger** than the one I proposed: it covers every odd i≥3, including i=3, with no condition on C. Check: the first update gives `t=C+p^{i−2}>p`, and t only increases (`h>t`). Since s≤t, `u≥(4BJ−1)t/p>4BJ−1≥3BJ`. Then `R>A·9B²J²>(A+B)J²` for both `{A,B}={1,C}`. LADDER §6 indeed gives `R′≤jc²+he²≤(h+j)S²` with `S=J`, `H=C` ✓ |
| relation to LADDER §6 / TOLL | new "Comparison" paragraph ✓. LADDER §6 with `S=J, H=C, d=1` is correct. TOLL §2 part 3 is the better pointer: TOLL §0 is at constructed primes, with roots on forced shifts ✓ |
| Exit: p≡5 (8) classical | added ✓ |
| §0 Review line | added. It accurately says that the wording fixes, the second-root exclusion and §3 were outside the first audit ✓ |

Optional: the Comparison paragraph could still say that the LADDER 2521 seed has integral `r=4`, so its sides are not both >1. Without that, "example at 2521" undersells the difference.

## 2. §3 line by line (all pass)

**Theorem hypotheses.** `p≡1 (8)`, `a≡3 (4)`, `a | p^{i₀}+1` with `i₀` odd, `C=2a`.
- For prime `a=ℓ` with `(ℓ/p)=−1`: `(p/ℓ)=−1`, so `p^{(ℓ−1)/2}≡−1 mod ℓ`, and `(ℓ−1)/2` is odd ✓.
- `v₂(p^i+1)=1` for p≡1 (8), so the 2 must be in C. `C | p^i+1` whenever `i/i₀` is odd ✓.

**Flexible seed.**
- `(p^i+1)/2≡1 (4)` (uses p≡1 (8)). With `a≡3`, this gives `Tq≡3 (4)`, so `{T,q}≡{1,3} mod 4`. Since `p²≡1 (8)`, `p²T+q≡T+q≡0 (4)` ✓.
- `p∤J`, since `p|J` would force `p|q|p^i+1` ✓.
- Identity: `4CJT = CT(p²T+q) = p²CT²+p^i+1` ✓.
- `(T,J)=1`: a common prime would divide q, and `(q,T)=1` ✓.
- Invariant at `(A,B,s,t,k)=(1,C,1,T,i)`: `1+p²CT²+p^i=4CJ·1·T` ✓. The gcd conditions follow from `(C,T)=1` ✓.
- §1 growth needs `s≤t` (initially `1≤T`) and `4BJ−1>p²`, which holds since `4J=p²T+q>p²` ✓.
- First update `h=(CT²+p^{i−2})/1>p` ✓, so both §2 exclusions follow as in §1.
- The final identity `4CJut=1+p(Au²+Bt²)` does not involve T, so (1), funding (`B(r)B(M)=Cut | N=CJut`) and `R≡3 (4)` carry over unchanged ✓.
- Interchanging to `M=C` inverts both r and M, consistently ✓.

**Marker (core new claim).**
- I re-derived the HSUPPLY (8) induction independently of the p-local start that HSUPPLY assumes. The induction step uses only (8) itself, so it holds from the non-p-local seed with labels `a=(1,C,1)`, `R=(1,T,1)`, `h=0`.
- `T−u_j=a_jR_jQ`. The new raw entry is `a_jQ²/p^{e_j}`. Q is coprime away from p to `a_ka_lJR_kR_l`, because a common prime would divide `R_j`. The new sum is `p^{h−e_j}KR_kR_lQ` ✓.
- Since λ|J, `Q≡−p^{e_j}R_j mod λ`. So `R_j′≡−p^{e_j−v_p(Q)}R_j`. With `(−1/λ)=(p/λ)=1` and `λ∤R_j` (because `(R_j,J)=1`), each `(R_j/λ)` is an orbit invariant.
  - Cleaner way to see it: λ divides the share sum, so mod λ the pivot `u_j↦(T−u_j)²/u_j≡u_j` is the identity up to p-power normalization.
- The C-slot root starts at T, a nonsquare, so it is never 1. The formula `X_j=p^{h+1−e_j}a_ka_lJR_kR_l/R_j`, with `R_j` coprime to the numerator, shows that p-local requires every `R_j=1` ✓.
- Hence the whole orbit, in both directions since pivots are involutions, avoids `ℤ[1/p]³`. In particular it contains no integral triple. Note that this **reproves** "no pivot word pays" for the §3 seed without HSUPPLY §7, which does not apply there because the seed is not p-local.
- Relation to z82: the z82 §1 squareclass invariants `[A_i]` cannot see `R_j`, since `R_j²` is a square. The marker is a finer character invariant. No priority is claimed, and none is needed.

**Forcing the marker (Chebotarev).**
- Up to squares, z is `−y`, where `y=(p^{i₀}+1)/C` is an integer ≡3 (4) (uses p≡1 (8)). Its squarefree part is therefore ≡3 (4), so it is not in `{1,−1,p,−p}·ℚ*²` ✓.
- `i∈K`, so `K(z^{1/4})/K` is Kummer. Its degree is 4 iff `z∉K*²`, because `−1∈K*²` ✓.
- `K(z^{1/4})` is Galois over ℚ: all roots `i^k z^{1/4}` lie in it. The unique order-2 element τ of the normal cyclic H is fixed by conjugation, so `{τ}` is a conjugacy class ✓.
- `Frob=τ` gives λ split in K, so `λ≡1 (4)` and `(p/λ)=1`. Since τ fixes `√z`, z is a square mod λ. Since τ acts by −1 on the four roots, `X⁴−z` has no root mod λ, so z is not a fourth power (Dedekind, λ unramified) ✓.
- Both roots ±r₀ are therefore nonsquares ✓.

**Choice of b and the LTE.**
- Congruences mod 4, p, λ and the odd primes of `λ−1`. If `p|λ−1`, the requirement `b≢1 mod p` is implied by `(b/p)=−1`, as the note says ✓. `(b−1)/2` is odd ✓.
- `b | p^v+1` by Euler, since `(p/b)=(b/p)=−1` ✓.
- `T=b^e` with `e≡1 (λ−1)` gives `T≡b≡r₀ (λ)` ✓.
- n: `n≡1 (λ−1)`, `dv|n`, `v_b(n)=e−e₀`. These are CRT-compatible because `gcd(dvb^{e−e₀},λ−1)=1`: `(v,λ−1)=1` by choice, `d∤λ−1`, and `b>λ`. n is odd because `λ−1` is even ✓.
- LTE for odd `i/v` with `b∤i₀,v`: `v_b(p^i+1)=e₀+v_b(n)=e` exactly ✓. Since `b∤C`, `q=(p^i+1)/(CT)` is coprime to T ✓.
- `i≡i₀ (λ−1)` and `Cp²T²≡−(p^{i₀}+1) (λ)` give `λ|4CJT`, and `λ∤4CT`, so `λ|J` ✓.
- "Avoids non-Wieferich": correct, since `e≥e₀` is adjustable ✓.

**Fields.**
- `(C/p)=(a/p)=(p/a)` (Jacobi). From `p^{i₀}≡−1 (a)` with `i₀` odd: `(p/a)^{i₀}=(−1/a)=−1` ✓.
- More simply, Δ is a nonsquare because `v₂(Δ)=1`: `v₂(C)=1` and `4CJ²−p²` is odd.
- `4T²Δ=(4CJT)²−4Cp²T²=(x^d+1+Cp²T²)²−4Cp²T²` ✓. This factors as `(x^d+(pT√C−1)²)(x^d+(pT√C+1)²)`, which is separable of degree 2d≥6. So `Dy²=f(x)` has genus ≥2, giving finitely many integral points (Siegel) ✓.
- d is needed: d=1 would give a Pell-type conic. x is integral and distinct for distinct n ✓.

**Scope sentences.** "Does not preclude different orbits from p-local triples at the same p or M" and "no height estimate or payment follows" are correct and adequate.

## 3. Independent replay

One `uv` process, `ulimit -v 1e6`, `timeout 40`, scratch `mktemp -d`, my own code (script reproduced below). For each case it asserts the following:
- **Chebotarev conditions on λ:** λ≡1 (4), p is a square mod λ, z is a square but not a fourth power mod λ, and b is a root of z mod λ that is a nonsquare.
- **LTE:** `v_b(p^i+1)=e` exactly.
- **Seed:** `(q,T)=1`, `Tq≡3 (4)`, J is an integer, λ|J, `(T,J)=1`, and the seed identity.
- **At every grade:** the invariant, the gcds, `s≤t`, both forms of h and u, `h>t`, `u>pt`, `t>1`.
- **Final identity:** `4N=pR+1`, `R≡3 (4)`, and `gcd(N,R)=1`.
- **First update and exclusions:** `t₁=CT²+p^{i−2}>p`; the payment ceiling and the second-root bound are both violated.
- **Marker and Δ:** the C-slot root is a nonsquare mod λ; Δ is a nonsquare with `v₂(Δ)=1`.
- **Pivot words:** 40 random words of length 5 on raw primitive integer shares from the seed. After every pivot the code extracts the C-slot root, checks that it is a nonsquare mod λ and ≠1, and directly tests that no `X_j` triple is p-local.

| p | a (C) | λ | b=T | n | i | all §3 conditions incl. d? | R |
|---|---|---|---|---|---|---|---|
| 41 | 11 (22) | 5 | 3 | 1 | 5 | no d (seed/marker only); J=440110 | 28 digits |
| 41 | 11 (22) | 5 | 3 | 5 | 25 | yes, d=5 | 941 digits |
| 89 | 3 (6) | 17 | 7 | 33 | 33 | no d | 2020 digits |
| 89 | 3 (6) | 17 | 7 | 225 | 225 | yes, d=5 | 97973 digits |

All pass, and every case ended with M=C. Deviation: I took b minimal subject to `b∤C i₀`, `b≠p,λ`, instead of the note's sufficient "b larger than C,p,λ,i₀". Only those non-divisibilities are used. Hand check of the first row: `41⁵+1=115856202=22·3·1755397`, `J=(1681·3+1755397)/4=440110≡0 mod 5`, and 3 is a nonsquare mod 5 ✓.

## 4. Challenges and residual weaknesses (none blocking)

1. **Motivation of §3 is thin.** The note never says what "no p-local start" buys. The real consequences are two:
   - It shows the §3 roots are not HSUPPLY §7 objects in disguise.
   - It reproves the pivot-word non-payment for a seed where HSUPPLY §7 itself does not apply.

   §2's paragraph "By HSUPPLY §7 no word …" covers only the §1 seed. One sentence in §3 should say the marker supersedes it there.
2. **§0 "Further result" overstates novelty slightly.** LADDER §6 already fixes M from one seed, in one field. The new content is a fixed M **together with** infinitely many fields and the orbit exclusion. Say so.
3. **Screens for §3 are absent.** They are easy:
   - F1 is automatic. At an odd square p, `p^{i₀}≡−1 (a)` would make −1 a square mod a, which is impossible for a≡3 (4).
   - F2: the marker argument is m-agnostic. It is a negative statement, so it is consistent with 8/131 and 8/241.

   Add one line.
4. **Optional simplifications.**
   - The nonsquareness of Δ follows from `v₂(Δ)=1` (both §1 and §3).
   - The marker invariance is "the pivot is the identity mod λ when λ divides the sum".
5. **Label.** "Chebotarev also in §3" should read "Dirichlet, Chebotarev and Siegel in §3". Dirichlet is used for b as well. Cosmetic.

## 5. Required fixes by location

- **§3, after the marker paragraph:** state that the orbit therefore contains no integral triple. This replaces §2's HSUPPLY §7 sentence for §3 seeds, which are not p-local. (Required, clarity.)
- **§0 Further result:** add "LADDER §6 already fixes M from one seed in one field; new is fixed M with infinitely many fields and the orbit exclusion". (Required before any WAVES wording.)
- **§3 end:** add a one-line F1/F2 screen as in §4.3. (Required per AGENTS screening norm; short.)
- **§0 Label:** "rel. Dirichlet, Chebotarev, Siegel in §3". (Optional.)
- **§0 Review:** point to this report as well. (Required.)

## 6. Triage

NULL (pointwise supply and an orbit invariant for a method). It is neither a payment nor a record, and there is no STATUS delta. The marker is a clean scoped orbit invariant. If it is exported at all, it belongs as one clause beside the existing FRONTIER §7 VEER/"which root supply?" item and not in STATUS. The scope must keep "doubled word, second copy missing".

## 7. Coverage and what was not checked

- **Checked:**
  - by hand: every identity, congruence, gcd, CRT compatibility, LTE step, Kummer/Chebotarev step and Siegel genus step of §3, and every §§0–2 edit since `48ff1204b`;
  - numerically: the four replays above.
- **Not checked:**
  - a full re-audit of HSUPPLY §7. Its (8) induction was re-derived; the one-zero/two-zero case analysis was not;
  - LADDER §6 beyond the quoted bound;
  - TOLL beyond §0/§2 part 3 for the comparison sentence;
  - field distinctness numerically (no factoring);
  - Chebotarev or Siegel effectivity;
  - the case `b>C,p,λ,i₀` as literally stated (my b were minimal);
  - pivot words beyond 40×5 random samples. The invariant is proved, so these samples are only a sanity check;
  - any literature priority search;
  - F3–4 for §3.

## Appendix: replay script (run3.py)

```python
import sys; sys.set_int_max_str_digits(0)
import random, math
from math import gcd
def leg(a,l):
    a%=l; return 0 if a==0 else (1 if pow(a,(l-1)//2,l)==1 else -1)
def vb(x,b):
    k=0
    while x%b==0: x//=b; k+=1
    return k
def pfree(x,p):
    while x%p==0: x//=p
    return x
def run(p,a,lam,b,n,words=40,wlen=5):
    i0=(a-1)//2; C=2*a; i=i0*n; assert i%2==1 and i>=3
    z=-(p**i0+1)*pow(C*p*p,-1,lam)%lam
    assert lam%4==1 and leg(p,lam)==1 and leg(z,lam)==1 and pow(z,(lam-1)//4,lam)!=1
    assert (b*b-z)%lam==0 and leg(b,lam)==-1
    v=(b-1)//2; e0=vb(p**v+1,b); e=e0
    while (e-1)%(lam-1): e+=1
    T=b**e; assert n%(lam-1)==1 and n%v==0 and vb(n,b)==e-e0
    P=p**i+1; assert vb(P,b)==e and P%C==0
    q=P//(C*T); assert gcd(q,T)==1 and (T*q)%4==3
    J=(p*p*T+q)//4; assert 4*J==p*p*T+q and J%lam==0 and gcd(T,J)==1
    assert 1+p*p*C*T*T+p**i==4*C*J*T
    A,B,s,t,k=1,C,1,T,i; firstt=None
    while k>=3:
        assert A*s*s+p*p*B*t*t+p**k==4*C*J*s*t and gcd(A*s,B*t)==1 and gcd(s*t,J)==1 and s*t%p and s<=t
        x=4*B*J*t-s; assert x%(p*p)==0; h=x//(p*p); assert h*A*s==B*t*t+p**(k-2) and h>t
        if firstt is None: firstt=h
        A,B,s,t,k=B,A,t,h,k-2
    x=4*B*J*t-s; assert x%p==0; u=x//p; assert u*A*s==p*B*t*t+1 and u>p*t and t>1
    N=C*J*u*t; R=A*u*u+B*t*t
    assert 4*N==p*R+1 and R%4==3 and gcd(N,R)==1 and gcd(u*t,J)==1 and gcd(A*u,B*t)==1
    assert firstt==C*T*T+p**(i-2) and firstt>p
    assert R>p*p+1 and R>(A+B)*J*J
    Rc=u if A==C else t; assert leg(Rc,lam)==-1
    Delta=C*(4*C*J*J-p*p); assert math.isqrt(Delta)**2!=Delta and vb(Delta,2)==1
    # independent pivot words on raw primitive integer shares from seed
    rng=random.Random(p*1000+n); maxd=0
    for wd in range(words):
        ww=[1,p*p*C*T*T,p**i]
        for st in range(wlen):
            j=rng.randrange(3); S=sum(ww); num=(S-ww[j])**2
            g=gcd(num,ww[j]); nn=num//g; dd=ww[j]//g
            ww=[w*dd for w in ww]; ww[j]=nn
            g=gcd(gcd(ww[0],ww[1]),ww[2]); ww=[w//g for w in ww]
            S=sum(ww)
            # root at slot with coefficient C
            w1=pfree(ww[1],p); assert w1%C==0; r2=w1//C; R2=math.isqrt(r2); assert R2*R2==r2
            assert R2!=1 and leg(R2,lam)==-1
            # direct p-locality test of X_j=p*S/(4*w_j)
            loc=all(pfree((4*ww[jj])//gcd(p*S,4*ww[jj]),p)==1 for jj in range(3))
            assert not loc
            maxd=max(maxd,len(str(S)))
    return dict(p=p,a=a,C=C,lam=lam,b=b,e=e,T=T,n=n,i=i,J=J if J<10**30 else ('%d digits'%len(str(J))),R_digits=len(str(R)),M='C' if B==C else '1/C',maxdigits=maxd)
for args in [(89,3,17,7,225)]:
    try: print(run(*args),flush=True)
    except AssertionError:
        import traceback; traceback.print_exc()
```
