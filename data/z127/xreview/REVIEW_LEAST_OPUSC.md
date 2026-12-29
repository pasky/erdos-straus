# Hostile cross-lab review C: z127 `notes/z127/LEAST.md` §§5–8 (at d2ee8fbd5)

Reviewer: Opus (Claude), independent of the Astra author and of reviews `REVIEW_LEAST_OPUS.md`/`OPUSB.md` (those audited §§1–3 at 61a291a9c; not re-done here except where §§5–8 depend on §2). Object: `git show d2ee8fbd5:notes/z127/LEAST.md`. `git diff 61a291a9c..d2ee8fbd5` touches only the note (+85/−2): §0 adds the §§5–8 Result/Label/STATUS delta, the §2 Lemma's quantifier order is fixed, and §§5–8 are new. The commit has no scripts or data. Sources compared: `notes/z85/CAP.md` §§3–6, `notes/z120/SYNTHETIC.md` §§10–13, `notes/z116/REMDESC.md` §§19–21, `notes/z81/CAP_ZERO.md` Cor. P.

**Verdict: ACCEPT-WITH-FIXES.** **Triage: RECORD** (STATUS §1B capped relaxation, a repository record; no priority claim, external priority not checkable). I found no mathematical gap in §§5–8. The fixes concern form, the input list, notation and the export wording. No CLAIMED proof of ES; nothing is claimed about ES.

## 1. The claim and why it is new

At every sufficiently large prime `p≡1 (8)` there is a linked square-denominator packet with **simultaneously** shift `k=4x−p≤p^{θ+ε}` (`θ=1/(4√e)≈0.1516`) and `log(1+cap)≪_ε(log log p)^C`. No GRH is used, and effectivity is not claimed. Repository comparison:
* z85 B: same log-cap at `U=log q`, but unconditionally `log(4x−p)≪U²/log U` (`U=log q`), so the shift can be superpolynomial in p. The polylog shift there is relative to Dirichlet GRH.
* z120 P: same log-cap, ≤3 root primes, but shift `≤Q^M` with a large absolute M, so at `Q=ℓ≤p^{θ+ε}` it need not be `<p`.
* z116 §21 (16): shift `ℓ^{1+3θ+ε}`, but the cap is a **power** `ℓ^{1+2θ+ε}`.

So LEAST is the first internal result, without GRH, with shift below `p^{0.152+ε}` (so `x=p/4+O(p^{θ+ε})`) and a polylog log-cap together. It strictly improves the p-form of z116 (16), whose ℓ-form shift bound is not superseded. Scope check: it is not a bounded cap, has no ≤3-root-prime control at large ℓ and is not ES, all as stated.

## 2. Line-by-line check of §§5–8 (by hand)

**§5, small-ℓ branch.** κ is absolute, with `κM<θ/2`. For `Q₀<ℓ≤p^κ`, z120 P at `Q=ℓ` (p≡1 (8), `(ℓ/p)=−1`, uniform in p) gives `k=m≤ℓ^M<p^{θ/2}` and `log(1+cap)≪(log log ℓ)^C≤(log log p)^C`. ✓ For `ℓ≤Q₀`, z81 Cor. P with `s=ℓ` gives `m=q` or `qF_a`, where q is the least prime `≡3 (4)`, `≡−p (ℓ)`. That leaves finitely many classes, so m and the cap are bounded in terms of `Q₀`. ✓ (Dirichlet suffices; Linnik is not needed.)

**§2 reused at large ℓ.** For `ℓ>p^κ`, every negative prime is `>p^κ`, and Burgess + Mertens give `Σ_{p^κ<q≤y,(q/p)=−1}1/q≥1/2−log u−o(1)=:c₀>0` (`u<√e` iff `ξ<√eε/2`). ✓ Every auxiliary prime below (pool `≤2U^A`, b `≤U^{AB}`, `v_i≤U^{AE}`, u∈{3,7}) is `<p^κ<ℓ`, hence a square at p. This is the structural simplification over z85 B, which had `b≈q^B>q` and needed the `(b/p)` case split. ✓

**§6 parameters.**
* Bad conductors lie in the large-sieve range `[X^{100/γ},exp(U³)]`: `V₁/2≥X^{100/γ}` by `B>2000/γ`, and `log(b²D)≤(δAE+o(1))U<U³`. ✓
* b: there are `≫V₁/log V₁` primes in the fixed class mod 84 (b≡1 (4), b≡2 (3), b mod 7∈{3,5,6}), minus `≪V₁^{1−γ}` bad ones. ✓ (b=5 already qualifies.)
* Random v_i. A bad conductor involving j slots is `≤b²V₂^j` and is contained with probability `≤(n·O(log V₂/V₂))^j`. The sum `Σ_j b^{2}(O(n log V₂)V₂^{−γ})^j=o(1)`, since `b²≤X^{2B}<X^{Eγ/100}=V₂^{γ/100}` by `E>200B/γ`. ✓ Conductors with a `b²` component are included. ✓
* (4): `log D≤nE log X=⌊δU/log U⌋·EA log U≤δAE U`. ✓
* F₁,F₂. Here `(2X)^j≤b²/e`. Since `j≥2B−1−o(1)`, `j(.5+γ)log X≥(B+2Bγ−.5−γ)log X>log b+(2Bγ−1)log X`, so there are `>b` subset products (`2Bγ>4000`). Pigeonhole gives two equal mod b, and as distinct integers `<b²` they differ mod b². ✓ (Say this explicitly; fix 5.)
* Sign/parity bookkeeping. The required η-value of S is `η(−p/q)=(q/b)=(b/q)`, using b≡1 (4) and `(p/b)=1`. ✓ By (5), `qτ^ν≡3 (4)` in both cases of q mod 4. ✓ When `qτ^ν≡7 (8)`, `u≡5τ (8)` gives `u=7` (τ=3) or `u=3` (τ=7), and `qS≡5qτ^ν≡3 (8)`. ✓ `(b/u)=−1` because b is a nonsquare mod 3 and 7. ✓ For u=7, `3|T` (from Lemma S's `3|h`) and the quotient is odd. ✓
* Mod-b digit. The 1 and η terms each contribute +1 because `j'+j+[u≠1]≡ν`. The other `b−3` terms total `≤bX^{−ρj'/2}<1`. So the probability is `≥1/φ(b)`. ✓ A lift mod b² has probability `≥1/(bφ(b))` by pigeonhole; no conductor-`b²` uniformity is needed. ✓ At most one F makes `uFz₀≡−p/q (b²)`. ✓
* Joint D-digit. The error is `≤X^{−ρj'/2}<(b²D)^{−4}` (each `χψ` is nonprincipal on D), against a main term `≥1/(b²D)`. ✓ Pool means: η and its twists by non-bad characters hold relative means `≤(1/.45)X^{−ρ}+O(j/P)≤4X^{−ρ}`. The pool after deletions is `≥.4P`, as z85 §4 requires. ✓
* Size: `log S≤(8δAE/ρ+o(1))U=(.08ε+o(1))U<εU/2`, so `k=qS≤p^{θ+ε}`. ✓ Consequences (6): b∥x, D|x, x odd (`p+qS≡4 (8)`), S squarefree and prime to `qbD`. ✓

**§7.**
* Discards. Failure of (5) at all J b's fixes one sign per b given q mod 4. BT at the polylog modulus `4∏b` gives mass `≪2^{−J}log((θ+ε/2)/κ)`. ✓ "All of the first J₁ v_i are squares" similarly costs `≪J2^{−J₁}`. ✓ Constants are chosen in the order ε → J → J₁, all before p. ✓
* Collision count. Off-diagonal pairs give a nonzero integer of log-height `≤2R log D`, by unique factorization over distinct v_i. It has `≤2R log D/log Q≤2RδAE/κ=O(R)` prime factors `>Q`. With `N=R^n≥Q`, `Σ_q C_q≪QN+RN²≪RN²`. Markov leaves `≪Q/U³` exceptions per dyad, reciprocal mass `O(J/U²)=o(1)` over `O(U)` dyads. ✓ By Cauchy, `|image|≥Q/(RU³)`. ✓
* (7): `(x/q)=(p/q)=−1` and `(x/q)=(b/q)(W/q)`, so `(W/q)=(−1/q)` by (5). At `t|S`, `(x/t)=(p/t)=1` and `(b/t)=−1`, so `(W/t)=−1`. ✓
* Odd index. In a cyclic group, a subgroup has odd index iff it contains a nonsquare. Then `−1∈A₀` and `−1/W` is a square. `A₀∩G²=A₀²` because squaring is bijective on the odd quotient. ✓
* Diameter. The cube on `W²,v_i²` generates `A₀²` and contains the v-only cube (size `≥Q/(RU³)`). Balls every three steps on a geodesic are disjoint, so `(d/3)|Σ|≤|A₀²|<Q`. Then `d≤3RU³` (the note's `6RU³` is safe), the box radius is `≤6R²U³`, and the shift by `r₀` gives nonnegative digits `≤J₀`. ✓
* `R=⌈Q^{1/n}⌉≤U^{(1+o(1))/δ}`, so the note's `2U^{2/δ}` and `J₀≪U^{3+4/δ}` are generous (actually `U^{3+2/δ+o(1)}`). ✓

**§8.**
* `A₁≡−1 (q)` and T odd give `w≡−1 (q)`. At `t|S`, A₁ is a nonsquare (by (7)) and `T/((t−1)/2)` is odd, so `w≡−1 (t)`. So `qS|1+w`. ✓
* Identity: `1/x+(1+w)/Y=1/x+k/(px)=4/p`. ✓
* Every prime of w divides x (W | x/b, D | x) and is prime to `pk`, since `(x,k)|p`. Hence `v_l(Y)=v_l(x)`, and `v_l(w)=T·v_l(A₁)≡[l|W]≡v_l(x) (2)`, because b∥x makes W the odd-valuation kernel off b. ✓ So `den Z=r²`, `(r,2p)=1`, `rad r|Y`, and `cap≤(1+4J₀)T/2`.
* `log(1+cap)≤log T+O_ε(log U)≪_ε(log log p)^C`, with C absolute and the implied constant depending on ε through δ. ✓

**Theorem (3) as a whole.** Both branches cover all large `p≡1 (8)`. ✓ (Optional remark: for `p≢1 (8)`, Mordell windows `k≤3` give cap 0, so the statement extends to all large primes.)

## 3. Challenges considered and dismissed

* *Does S's dependence on q break the q-average?* No. b and `D=∏v_i` are fixed before q (the note insists on this). The collision count involves only the v_i, and W, which depends on q, enters only as an extra generator. Every exceptional set is defined from p-independent or pre-q data and measured by BT/Markov. ✓
* *Is "collision pairs instead of distinctness" (vs z116 §21.4) really enough?* Yes. Distinctness would force `R^n≤q^{1−δ}`. The energy bound only needs the image to be large up to a `RU³` loss, which the diameter step absorbs polynomially. This is the genuine new idea, and it replaces z85 B's GRH second-moment coverage at q by averaging over q.
* *Hidden use of minimality of ℓ at the aux primes?* Only `(p/·)=1` below ℓ is used, which holds since `ℓ>p^κ`. ✓
* *Too good?* The window is the Burgess exponent, the natural ceiling of §2. The cap still contains the common power T (`log T≍(log log p)^C`), so this is not a bounded or polylog cap. The note says so. ✓

## 4. Independent replay (algebra only)

Scratch `mktemp -d` (`/tmp/tmp.3J4wYQYRQf`), `uv run --offline --no-project`, `ulimit -v ≤1.5·10⁶`, `timeout 85`, one process; script in the appendix. For random primes `p≡1 (8)`, the script uses primes with `(p/t)=1` as stand-ins for "below ℓ". It picks a negative q, a b in the §6 class satisfying (5), τ, the pool `(t/b)=−1`, v's, and u by the §6 rule. It searches a squarefree S with `S≡−p/q (bD)` and `≢ (b²)`, then factors x, forms W and asserts (7). It finds (8) by BFS in `A₀²` with nonnegative digits, sets T to the lcm of the `(t−1)/2`, and asserts `qS|1+w` modularly. It checks the valuations (even excess, so den is a square) and, when small, the exact Fraction identity, the square denominator, `(r,2p)=1` and `rad r|Y`.
* Large runs: `p∈[8·10¹²,8·10¹³]`, `300<q<3000`, 3 v's. Seeds 1, 3, 5 gave 15+42+52=109 instances, 0 failures, with both q mod 4 classes and u≠1 represented.
* Small-T run: seed 11, `p<8·10⁵`, 26 instances, 6 with the full exact Fraction identity, 0 failures.
* An early assertion failure was **my** script's error: it added `Z` instead of `1/Z`. After the fix everything passes.

This checks the sign, parity, mod-8 and lift bookkeeping. It does **not** check the analytic inputs or asymptotics.

## 5. Not checked

* z85 Lemma S, Prop. D and the §4 bad-count and subset lemma: taken as inputs (previously Opus-reviewed).
* z120 P: taken as an input (Opus-reviewed).
* The Burgess, BT and Gallagher constants.
* External priority.
* §§1–4 beyond §2 (covered by reviews A and B).

## 6. Required fixes by location

1. **§0 Label (§§5–8).**
   * Add z81 CAP_ZERO Cor. P (Dirichlet suffices for bounded ℓ) and quadratic reciprocity.
   * Narrow the z85 import to "Lemma S (§§1–3 with its inputs) and the §4 bad-count and subset lemmas; §6's lift is re-proved here". TZ/Stark, z81 I/P and the z84 §6 algebra are not used.
   * Say "ineffective (Gallagher/exceptional zero via Lemma S and z120 P)" rather than only "no effectivity claim".
2. **§0 Review:** update from "none" to this review.
3. **§0 STATUS delta (§§5–8) and the §5 Comparison.**
   * State that the GRH-relative z85 B already gives a polylog shift with the same cap, so the record is the unconditional one.
   * Say it supersedes the p-form of z116 §21 (16) (WAVES z116 line, FRONTIER z81/z116 line) but not its ℓ-form shift.
   * Update STATUS l.28's "The shift need not be ≤2p" sentence, and l.92 accordingly.
   * Phrase the result as `x=p/4+O(p^{θ+ε})`.
4. **Notation (§§2–7).**
   * κ: §3's `κ=θ/(2L)` and §5's `κM<θ/2` are different. Rename one (say κ′) and say which is fed into §2.
   * M: `M=(p+k)/4` vs SYNTHETIC's exponent M.
   * Z: Burgess bound vs subset product vs the third fraction in (3).
   * B: §2's bound vs §6's exponent.
   * D: §2's `4∏b` vs `∏v_i`.
   * J: a set (§2), a count (§§6–7) and `J₀`.
5. **§6.** State that j ≥ 2B−1 and that F₁≠F₂ are integers `<b²`, hence distinct mod b².
6. **§7.** Say explicitly that the cube contains the v-only cube used for the size bound, that W enters only as a generator, and that `|A₀²|<Q`. Optional: the constants can be tightened to `d≤3RU³`, `J₀≪U^{3+2/δ}`.
7. **Optional.** Add a replay script like the appendix to `scripts/`, plus the remark that primes `p≢1 (8)` have trivial cap-0 windows.

## Appendix: replay script (`least_skel.py`)

```python
# Toy replay of the LEAST §§6-8 algebraic skeleton (not the analytic inputs).
import random, math, sys
from fractions import Fraction
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def isprime(n):
    if n<2: return False
    for s in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%s==0: return n==s
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n); d=1
        while d==1:
            x=f(x); y=f(f(y)); d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out):
    if n==1: return
    if isprime(n): out[n]=out.get(n,0)+1; return
    for s in range(2,1000):
        if n%s==0:
            out[s]=out.get(s,0)+1; factor(n//s,out); return
    d=rho(n); factor(d,out); factor(n//d,out)
primes=[t for t in range(3,3000) if isprime(t)]
stats=dict(inst=0,fail=0,skip=0,full=0)
def trial():
    while True:
        p=random.randrange(10**12,10**13)*8+1
        if isprime(p): break
    R=[t for t in primes if leg(p,t)==1]           # stand-ins for 'below ell'
    bs=[b for b in R if b%4==1 and b%3==2 and leg(b,7)==-1 and b<200]
    qs=[q for q in primes if 300<q<3000 and leg(q,p)==-1]
    if not bs or not qs: return 'skip'
    q=random.choice(qs); bq=[b for b in bs if leg(b,q)==-leg(-1,q)]   # (5)
    if not bq: return 'skip'
    b=bq[0]
    tau=random.choice([3,7])
    others=[t for t in R if t not in (3,7,b)]
    vs=[t for t in others if t%8!=tau][:3]          # v_i, small
    if not any(leg(v,q)==-1 for v in vs) and leg(-1,q)==1: return 'skip'
    Dv=math.prod(vs)
    pool=[t for t in others if t%8==tau and leg(t,b)==-1 and t not in vs][:60]
    if len(pool)<12: return 'skip'
    nu=0 if leg(b,q)==1 else 1
    assert (q*pow(tau,nu,8))%4==3
    u=1 if (q*pow(tau,nu,8))%8==3 else (7 if (5*tau)%8==7 else 3)
    if u!=1:
        if leg(p,u)!=1: return 'skip'               # u must be a square at p (u<ell)
        assert leg(b,u)==-1
    target=(-p*pow(q,-1,b*Dv))%(b*Dv)
    for _ in range(400000):
        kk=random.randrange(2,9)
        if (kk+(u!=1))%2!=nu: continue
        sub=random.sample(pool,kk); S=u*math.prod(sub)
        if S%(b*Dv)!=target: continue
        if (p+q*S)%(b*b)==0: continue
        break
    else: return 'skip'
    k=q*S; assert k%8==3
    x=(p+k)//4; assert 4*x==p+k and x%2==1
    assert x%b==0 and x%(b*b)!=0 and x%Dv==0 and math.gcd(x,k)==1
    fx={}; factor(x,fx)
    W=math.prod(l for l,e in fx.items() if l!=b and e%2==1)
    assert W%b!=0
    # (7)
    assert leg(W,q)==leg(-1,q)
    for t in sub+([u] if u!=1 else []): assert leg(W,t)==-1, (t,)
    # A0 odd index & (8) via BFS over A0^2 with positive steps
    gens=[W*W%q]+[v*v%q for v in vs]
    tgt=(-pow(W,-1,q))%q
    prev={1:None}; frontier=[1]
    while tgt not in prev and frontier:
        nf=[]
        for g in frontier:
            for i,h in enumerate(gens):
                y=g*h%q
                if y not in prev: prev[y]=(g,i); nf.append(y)
        frontier=nf
    assert tgt in prev, 'target not in A0^2'
    d=[0]*len(gens); g=tgt
    while prev[g] is not None:
        g0,i=prev[g]; d[i]+=1; g=g0
    A1=W**(1+2*d[0])*math.prod(v**(2*di) for v,di in zip(vs,d[1:]))
    assert A1%q==q-1
    T=1
    for t in sub+([u] if u!=1 else []): T=T*((t-1)//2)//math.gcd(T,(t-1)//2)
    assert T%2==1
    assert pow(A1,T,k)==k-1        # qS | 1+w
    # valuations: den Z = prod l^{max(0,T v_l(A1)-v_l(x))}
    fA={}
    for l,e in fx.items():
        if l!=b and e%2==1: fA[l]=fA.get(l,0)+(1+2*d[0])
    for v,di in zip(vs,d[1:]):
        if di: fA[v]=fA.get(v,0)+2*di
    cap=0
    for l,e in fA.items():
        ex=T*e-fx.get(l,0)
        assert (T*e-fx.get(l,0))%2==0
        if ex>0: cap=max(cap,ex//2)
    # full exact check when small
    if math.log10(A1)*T<20000:
        w=A1**T; Y=p*x*(1+w)//k; assert p*x*(1+w)%k==0
        Z=Fraction(Y,w); assert Fraction(1,x)+Fraction(1,Y)+1/Z==Fraction(4,p)
        den=Z.denominator; r=math.isqrt(den); assert r*r==den and math.gcd(r,2*p)==1
        assert all(Y%l==0 for l in fA if r%l==0)
        stats['full']+=1
    return ('ok',p,q,b,tau,u,len(sub),T,sum(d),cap)
out=[]
for i in range(int(sys.argv[2]) if len(sys.argv)>2 else 40):
    r=trial()
    if r=='skip': stats['skip']+=1
    else: stats['inst']+=1; out.append(r)
print(stats)
for r in out[:6]: print(r)
print('q mod 4 counts', {m:sum(1 for r in out if r[2]%4==m) for m in (1,3)}, 'u!=1:',sum(1 for r in out if r[5]!=1))
```

Small-T variant (`least_small.py`) = the above with: `p∈8·[10⁴,10⁵)+1`, `60<q<400`, one `v` below 60, pool `t<400` (≤14 primes, ≥4 required), subset size 1–3, full Fraction check when `T·log₁₀A₁<3·10⁵`.
