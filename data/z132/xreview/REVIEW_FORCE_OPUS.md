# Hostile cross-lab review of z132 FORCE (`56c7c4578:notes/z132/FORCE.md`)

Reviewer: Claude Opus (z132-rforce side agent). Author: Astra. Diff reviewed: `471e59584..56c7c4578` (it only adds the note;
there are no scripts or data). Context read: `da8854de0:notes/z132/PUSH.md` §§1, 6 (the lift definitions and the quotient form (8)).
The later commit `967658814` on `side-agent/z132-force` was **not** reviewed.

## Verdict: ACCEPT-WITH-FIXES (form only; no mathematical gap found)

Label CONDITIONAL on qualitative Dickson (used twice), plus reciprocity, CRT and Dirichlet: **correct**. The sign lemma is
unconditional: **correct**. Triage BARRIER-SCOPED: **agreed**. It is a conditional fixed-input trap for one proposal, with the
price window `ab≤Jℓ` and J fixed. It goes to one FRONTIER §6 line (merge it with the z126/z127 WILD inverse-shift and HJ-payment
root cause if a line exists). STATUS delta none: agreed. This is not a CLAIMED proof and not a refutation of any master-file item.

## 1. Line-by-line check (by hand)

**Transfer (§1).** `ka=b+dy²` follows from `k=4Gdb−p` and `dm=ap+b`. ✓ `(m,ab)=1 ⇒ (b,y)=1` ✓. `(b,k)=1` holds, since
`(b,d)=1` because `d|ap+b`. Hence `k|p+4G(dy)²`: this is a Type II lift in the PUSH §1 sense with `F=G`, `a_PUSH=(dy,db)=d`, credit
`Gd` and debt y ✓. Full credit (b=1) reproduces PUSH (8) exactly, with quotient h = a ✓. Here `k≡3 (4)` is automatic.

**Common factors.** I checked `s²|m` and the reduction to `N≡−α(y/s)² mod 4(g/s)²AB`. The key unstated fact is
`(g/s,y/s)=1` (for each prime one of the two valuations is 0), and it gives `(N,g/s)=1`. Then `s²N|s(g/s)(Ap+B)` ⇒
`N|(g/s)(Ap+B)` ⇒ `N|Ap+B` ✓. No coprimality of m with g is assumed ✓.

**Sign lemma (2).** `(m,ab)=1` and `(m,p)=1` ✓. `χ(m)=(−ab/M)` by `p≡1 (8)` and Jacobi reciprocity ✓.
* y odd: `m≡3 (4)`. For odd r, `(r/m)=(−m/r)=(α/r)`. When `2|ab` we have `8|4ab`, so `m≡7 (8)` and `(2/m)=1`. This gives (2) ✓.
* y even: `4|m` with `(m,ab)=1` forces ab odd. `4|ap+b` with `p≡1 (4)` gives `ab≡−a²≡3 (4)`, so `(−ab/M)=(M/ab)`. When e is
  odd, `e≥3`, so `8|a+b` and `ab≡7 (8)` ✓.
* y=0 is consistent: only ab=1 survives coprimality, and `4∤p+1`.
* Every power of 2 is covered: e=1 is impossible, e even is trivial, and e odd ≥3 is handled.

**§2 (prime ℓ).**
* Coverage of active rays. Write `a+Cb=cℓ` with `ab≤Jℓ`. Then `c≤C(Jℓ+1)/ℓ`, hence `c≤CJ` for large ℓ. The minimum
  coordinate is at most `(C+1)J`, which I checked by both orderings ✓.
* The two coordinates cannot both be ≤N for large ℓ, so the representation in (4) is unique.
* Zeros at the `z_i`: second-kind sums and (5) have negative roots. A first-kind root `(C−1)e/c` is below `z=Ce/c`, so the
  incidence graph is acyclic, with no edge inside a tie ✓.
* Reciprocity for `r_i≡−1 mod 8∏q`: each `q≤B₀`, including C, is a square mod `r_i`. Both `r_i, r_j` are `≡3 (4)` and
  `r_j≡−1 (r_i)`, so `(r_i/r_j)=(−1/r_i)·(−1)=1` ✓.
* `S_i(z_i)=e_i` for both kinds ✓. `(5)` is never divisible by C since `0<2e+j≤3J<C` ✓.
* Admissibility: the slopes c, c/C, j are at most N, B₀ exceeds the number of forms, and the fixed valuations are frozen ✓.

**§3 (prime p).**
* `χ(ℓ)=(C/ℓ)=(ℓ/C)=(2/C)=−1` ✓. ℓ is the least nonresidue because `p≡1 mod q` for every `q≤B₁`, `q≠ℓ`, and `p≡1 (8)` ✓.
* (7) holds: `v_q(ap+b)=v_q(a+b)` by high-order `p≡1`. At ℓ the exact valuation is 1 after the mod-ℓ² refinement (boundedly
  many rays, and `ℓ∤a`) ✓.
* If `ℓ|a+b` but `ℓ∤a+Cb`, then `ℓ∤ap+b`. This is covered by the subscript ℓ′ and falls under case A ✓.
* Admissibility of `p,Q_{a,b}`: the fixed primes give units. Every other prime q exceeds B₁, so q is above `ab`, the slopes and
  the number of forms. Distinct coprime pairs give non-proportional forms ✓. f-planting: `aR>b`, so the values `b−aR` are
  nonzero mod f ✓.
* The ★ identity: `4R·B·(f+1)/(4R)−R−B = Bf−R = p` ✓, and `4/p=1/(uBC₀)+1/(puC₀)+1/(puB)` ✓.
* Case A: every prime of S, of ab and of Q has χ=+1, so (2) fails for both α ✓.
* Case B: `r_i|ab`, every prime of S is a square at `r_i`, ℓ is a square at `r_i` (`z_i=Ce/c` or `e/c`), and
  `Q≡1/ℓ (r_i)` (with `r_i∤a+b`). The condition `m≡−αy²` with `−1`, `−p≡−1` nonsquare at `r_i≡3 (4)` is impossible ✓.
  This case does not even need (2).
* Case C, `ℓ|a`: Q has χ=+1 and `Q≡1 (ℓ)`. α=1 is killed by (2), and α=p by `(−p/ℓ)=(C/ℓ)=−1` ✓.
  Case C, `ℓ|b`: Q has χ=−1 and `Q≡p (ℓ)`. Parity via (2) plus the residue mod ℓ kills both α ✓.
  `v_ℓ(b)≤1` since `b≤Jℓ<ℓ²` ✓.
* Minimal active price `(2ℓ−1)/C`:
  * Second kind: if `ec≥3` the price exceeds it once `ℓ>e²`. Of the cases with `ec≤2`, `(1,1)` fails `c≡2e (C)`, `(1,2)`
    attains it, and `(2,1)` would be *cheaper* (`2(ℓ−2)/C`) but needs `C|3`. This is excluded only because `C≥5`, which is
    implicit in `C>3J≥3`.
  * First kind: the price is at least `ℓ−CN`.
  * `ℓ|b` with ε=0: the pair is active with price at least ℓ.
  * Noncoprime pairs: `g≤√(Jℓ)<ℓ`, so every prime of g has χ=+1.
  * Result: `h=ℓ−C` is the first active inverse shift ✓.

## 2. Independent replay (scratch `/tmp/forcerev.EyIUuU/replay.py`, uv + sympy, `ulimit -v 2e6`, <60 s, one process)

1. **Sign lemma.** 60 random primes `p≡1 (8)` in `[10⁵,3·10⁵]`, all coprime `ab≤120`, every divisor m of `ap+b`, both α, and y over
   all residues mod 2ab. That is 270 412 (m,α) tests with 32 134 solutions of (1) (15 035 α=1, 17 099 α=p). **0 violations** of (2).
2. **Common-factor reduction.** 40 primes and all noncoprime `ab≤300`: 26 950 solutions of (1). For each, the derived
   `(A,B,N,y/s)` satisfies (1). **0 failures**.
3. **Ray coverage and minimal price.** `C∈{5,11,13,19,29,37}`, every J with `3J<C`, and two primes `ℓ∈[10⁴,1.4·10⁴]`
   with `ℓ≡1 (8)`, `2ℓ≡1 (C)`. For all coprime pairs with `ℓ|a+Cb`, `ab≤Jℓ`, the asserts `min(a,b)≤(C+1)J`, `c≤CJ` and
   `min ab=(2ℓ−1)/C` hold, and `C∤e+jℓ` ✓.
4. **Reciprocity chain.** 164 pairs of primes with `r≡−1 mod 8·3·5·7·11·13` and `r_j≡−1 (r_i)` all give `(r_i/r_j)=1`, and
   every `q≤13` is a square mod each r ✓.
5. The transfer identity was checked by hand (the script's check of it is trivial at a=1).

**Not checked:** the Dickson steps (they cannot be instantiated; I checked admissibility by hand only), an actual numerical instance
of the theorem, any lift notion beyond PUSH §§1, 6 at `da8854de0`, and commit `967658814`.

## 3. Challenges and debate

* **What it does and does not say.** The negative divisors exist (ℓ and Q at the first active shift). What fails is the local
  condition at one prime of `4ab`: `r_i` on the ℓ-rays, ℓ itself on the `ℓ|ab` rays. This is a genuine fixed-input trap, but only
  conditional, only for fixed J and only with prices `≤Jℓ`. The construction needs the ℓ-ray list (4) to be bounded (`N=(C+1)J`),
  so it says nothing at prices `ℓ^{1+δ}` or `ℓ·ω(ℓ)`. The Scope already states this correctly. It is also no evidence about
  prevalence; the note says so.
* **Is it new relative to FRONTIER?** The z58/z53 "bounded menus fail under Dickson" barriers concern fixed menus. Here the menu
  grows with ℓ, and the obstruction covers all m, including giant m, by characters, so it is a distinct scoped item. The root
  cause, however, is the same as the z126/z127 WILD sign and payment traps: a sign is necessary, but the local tests are not
  forced. Hence BARRIER-SCOPED, not BARRIER-BROAD.

## 4. Required fixes (form)

1. **§0 Result / §1:** "hard prime" is undefined in this note. State that it means `p≡1 (840)` here, with a pointer.
2. **§1 transfer paragraph:** the α=p, general-b case is excluded, but the note gives it no lift meaning. Add the one-line Type I
   analogue or say it is stronger than needed. The analogue: for `m=4abG−py²`, `F=G`, `u=dy`, we get `k|1+4G(dy)²` iff
   `ka=b+pdy²`, using `(b,k)=1`, with credit Gd and debt y.
3. **§1 Common factors:** state `(g/s,y/s)=1` and the chain `s²N|s(g/s)(Ap+B)` ⇒ `N|Ap+B`. The phrase "since g<p" alone hides
   this step.
4. **§1 Sign lemma, y even:** say that `(m,ab)=1` forces ab odd, and derive `ab≡3 (4)` from `4|ap+b`, `p≡1 (4)`.
5. **§2:** say that the bounds `c≤CJ` and `min(a,b)≤(C+1)J` and the uniqueness of the ray need ℓ large. Say explicitly that
   `(r_i/r_j)=1` uses `r_i,r_j≡3 (4)`.
6. **§3 last paragraph:** state explicitly that the `(e,c)=(2,1)` ray, which would be cheaper, is excluded only because
   `C≥5`, and that active pairs with `ℓ|b` have price `≥ℓ`.
7. **Screen paragraph:** rewrite the first-person and opaque prose ("I tried…", "The modulus of the final hit still moves") as a
   precise scope sentence.
8. **§0 Review field:** update it to cite this file.

## Appendix: replay script

```python
import random, math
from sympy import isprime, factorint, legendre_symbol as L, jacobi_symbol as Jc, divisors, primerange
random.seed(132)
def chi(n,p):
    n%=p
    return L(n,p) if n else 0
# 1. Sign lemma brute force: p≡1 mod 8 prime, coprime a,b, ab small; all divisors m, all y mod 2ab
ps=[q for q in range(10**5,3*10**5) if q%8==1 and isprime(q)]
viol=0; hits={1:0,'p':0}; tested=0
for p in random.sample(ps,60):
    for a in range(1,25):
        for b in range(1,25):
            if math.gcd(a,b)!=1 or a*b>120: continue
            n=a*p+b; M4=4*a*b
            sq=set((y*y)%M4 for y in range(2*a*b))
            for m in divisors(n):
                for al in (1,p):
                    if any((m+al*s)%M4==0 for s in sq):
                        hits[1 if al==1 else 'p']+=1
                        want=-1 if al==1 else -chi(a*b,p)
                        if chi(m,p)!=want: viol+=1
                    tested+=1
print("sign lemma: tested",tested,"hits",hits,"violations",viol)
# 2. common-factor reduction: noncoprime (a,b), check (1) for (a,b) implies (1) for (A,B)
bad=0; nh=0
for p in random.sample(ps,40):
    for a in range(2,30):
        for b in range(2,30):
            g=math.gcd(a,b)
            if g==1 or a*b>300: continue
            A,B=a//g,b//g; n=a*p+b; M4=4*a*b
            for m in divisors(n):
                for al in (1,p):
                    ys=[y for y in range(2*a*b) if (m+al*y*y)%M4==0]
                    if not ys: continue
                    nh+=1
                    y=ys[0]; s=math.gcd(g,y); N=m//(s*s)
                    ok = m%(s*s)==0 and (A*p+B)%N==0 and (N+al*(y//s)**2)%(4*A*B)==0
                    if not ok: bad+=1
print("common-factor reduction: hits",nh,"failures",bad)
# 3. transfer identities
fails=0
for _ in range(2000):
    a=random.randint(1,50); b=random.randint(1,50); G=random.randint(1,500); y=random.randint(0,60); d=random.randint(1,1000)
    m=4*a*b*G-y*y
    if m<=0: continue
    p=d*m-b  # so ap+b... use general: choose p with ap+b=d*m only if a=1
    if a!=1: continue
    x=G*d*b; k=4*x-p
    if k*a!=b+d*y*y: fails+=1
print("transfer identity fails",fails)
# 4. price combinatorics at l≡1 mod 8, l≡1/2 mod C
for C in (5,11,13,19,29,37):
  for J in range(1,(C-1)//3+1):
    if not C>3*J: continue
    cnt=0
    for l in primerange(10**4,10**4+4000):
        if l%8!=1 or (2*l)%C!=1: continue
        N=(C+1)*J; best=None
        for a in range(1,J*l+1):
            # b from a+Cb=c l
            for c in range(1,C*J+3):
                r=c*l-a
                if r<=0 or r%C: continue
                b=r//C
                if a*b>J*l or math.gcd(a,b)!=1: continue
                assert min(a,b)<=N and c<=C*J, (a,b,c)
                best=a*b if best is None or a*b<best else best
        assert best==(2*l-1)//C, (C,J,l,best)
        # (5) sums never divisible by C, and positive
        for e in range(1,J+1):
            for j in range(1,J+1):
                assert (e+j*l)%C!=0
        cnt+=1
        if cnt>=2: break
print("price/cover checks passed")
# 5. reciprocity for chained r's: r_i,r_j ≡ 3 mod 4, r_j≡-1 mod r_i ⇒ (r_i/r_j)=1 ; small primes squares mod r≡-1 mod 8*prod
P=8*3*5*7*11*13
rs=[r for r in range(P-1,P*400,P) if isprime(r)][:20]
assert all(L(q,r)==1 for r in rs for q in primerange(2,14))
cnt=0
for ri in rs[:5]:
    for rj in range(ri*P - 1, ri*P*200, ri*P):  # ≡ -1 mod ri and mod P (ri*P lcm)
        if isprime(rj):
            assert L(ri,rj)==1; cnt+=1
print("reciprocity checks",cnt)
```
