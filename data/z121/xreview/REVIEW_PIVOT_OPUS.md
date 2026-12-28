# Hostile cross-model review: z121 `notes/z121/PIVOT.md`

Reviewer: Claude Opus (side-agent `z121-rpivot`), independent of the Astra author lane. Date: 2026-12-28.
Author pin: `c6abecfe6` (diff `11bdbc0f9..c6abecfe6`: `notes/z121/PIVOT.md`, `scripts/z121_pivot.py`). The lane was read
with `git show` only; nothing under review was changed.

## Verdict: **ACCEPT-WITH-FIXES** (form-level fixes only; no mathematical gap found)

Scope that I accept:
* §2 (PROVED, elementary): the transfer to a second factorization of `(p+rd)/4=su+Gd` with `rd | x+U, y+S` gives a terminal
  and realizes `M=−WN` with a same-`s,u` row partner; the converse; the adjacent-factor and triangular special cases; the
  deep asymmetric exclusion of the same-`s,u` left row transfer on every UNWIND (27) start.
* §3–§4 (PROVED rel. z79 `ANALYTIC_PUSH` §2 (1), the divisor bound and Z57_BFII §1 factorizations; the comparison also rel.
  z120 `UNWIND` §12.2, itself cross-reviewed in `data/z120/xreview/REVIEW_UNWIND_OPUS.md`): for each prescribed `t,v≤p^η`, at
  most `O(p^.489)` launches (2) admit any of the four two-atom equations (1) with an arbitrary signed row/column partner of
  the same determinant, versus `≫p^.48988` UNWIND §12.2 launches in (2). So at most a `p^(−0.00088)` fraction of that
  supply can pivot, per `(t,v)`, at each large prime. It does not exclude one well-chosen start. The note says so.
* §5 finite claims: exact and reproduced by an independent engine (below). They can be relabelled CERTIFIED.
* Triage BARRIER-SCOPED / METHOD-CX, STATUS delta none: agreed. This is the direct answer to UNWIND §13's "descent on
  `r`" lead. It belongs in **one** FRONTIER §6 line, merged with the UNWIND §12/§13 descent lead if it has a line. It is not
  a STATUS item: it constrains one method and says nothing new about ES.

No claim of ES, of ES for large primes, or of new coverage is made. The scope wording is accurate.

## 1. What I independently checked

### 1.1 Algebra re-derived by hand (all correct)
* §1: `det M=1+4G`, `r=4vw−A`, `x=dt−u=Au−pt=w` (which the "deep" paragraph uses). Terminals are automatically column atoms.
  `e=4XY−p=X/T+Y/V`; `i|X`, `l|Y` follow from `gcd(i,l)=1`; `p=4Djk−(j+k)/g`; `Djk≤p/2`.
* §1 rule: the `+` sign is impossible mod 4 (`aC≡1`, `A≡−1`). The four orientations `M=−WN, −NW, −W⁻¹N, −NW⁻¹` are all
  tested. The scalar-normalized product remark is correct: `W⁻¹M=c·adj(N)` is integral and `adj(N)` is primitive (an odd
  diagonal is coprime to its tied slot), so `c∈ℤ`; primitivity of `M` then gives `c=±1`.
* §2: `xv=st+G`, `yt=uv+G`, `xy=su+Gd=(p+rd)/4`. For the transfer, `xV=ST`, `yT=UV`, `rd=x/T+y/V` and the terminal has
  determinant 1. `dτ−u=−U`, `dν−s=−S` and `G_N=G`. Adjacent step: `G≡s−u−d (mod r)` forces equality, and
  `(s−d)(u+d)=su+Gd`, `(4s+1)(4u−1)=4p−r`. Triangular step: `(s,r)=1` from `r≡1 (mod s)`. The 272329 example
  (`d=11,G=1`, `64·1064=256·266=68096=(p+55)/4`) and the Dirichlet example (`w=11,r=5`, `(215/p)=(p/5)(p/43)=−1`, least
  activating `v=⌈215/44⌉=5`, `T=55/5=11`, `V=1`) are right.
* §2 deep case: `U≥rd−x>x`; `0<S<d` together with `s<d/2` forces `S=s`. `(s,d)=(s,p)=1`. On UNWIND (27),
  `G/s≍4tv p^(−ρ)≤4p^(2η−ρ)→0` and `r≍vqp^(−ρ)≫v`, so `s∤G` and `r∤v`.
* §3: the transposition is `X↦S Xᵀ S⁻¹` with `S=diag(1,p)`, an anti-automorphism that swaps row and column ties. The
  inverse orientation is conjugation by `diag(1,−1)`. The set of terminals is closed under both, so the count in §4 is
  over all terminals. I checked `τ=TB−bf`, `ν=VA−ah`, `τ≡f (T)` (as `b≡−1 (4T)`) and `|τ|≤|T−f|` in the column case. I also
  checked `rT=τH+f` and `rV=νK+h` from `M adj(N)=−rW`, the congruences (3), odd and hence nonzero multipliers, `|m|,|n|≤r+p^η`,
  the exclusion of negative `f,h`, and `Am+(bf/T)n=r−fh/(TV)` (via `ab=1+4pTV`, `AB−4pfh=r`). (4) is exact:
  `HB=r+f(Hb−1)/T`, hence `B(A−H)=f[4ph+(1−Hb)/T]`; the same holds for `K`. Both sides are nonzero and polynomially bounded. Spacing:
  successive admissible `A` differ by `4t`, so `pt/A` moves by `≍pt²/A²≥p^.02 t²/4`. The dyad balance gives
  `L²=p^(.51+3η)/Z` and the sum `p^(.235+1.5η+o(1))/√Z`. The note's `+2η` is a harmless overestimate.
* §4: the terminal count `p^o(1)min(e,(p/e)^(2/3))≤p^(.4+o(1))` holds. The three divisor identities are
  `gp+j=k(4gDj−1)`, `(4gDj−1)(4gDk−1)=4g²Dp+1` and `(4Djk−p)(4Djg−1)=p+4Dj²`. The z79 bound is applied with `M=4g`,
  `n=gp`: `(gp)^(13/41)(4g)^(−11/41)` summed over a dyadic `g` gives `p^(13/41)g^(43/41)`. That bound counts all `a,b,d≥1`,
  so dropping `g|j+k` is an upper bound. The case split is correct:
  (i) `g≥p^.004`: `P²≤(TV/g)(p^(.49+2η)/T+p^(.51+2η)/V)≤2p^(.51+2η)Z/g`;
  (ii) `P/√Z≤p^.02 Z^(3/2)≤p^.251`;
  (iii) `13/41+.004·43/41−.077=.24427<.245`.
  Total `.235+2η+.253+η=.48803<.489<.48988=.49−ρ−2η`. The slack is about `10⁻³`; `p^o(1)` and the box count are absorbed for
  large `p`.
* F1: `a≡−1 (4gj)` gives Jacobi `(gj/a)=1` and `a|gp+j` gives `(p/a)=−1`. That is correct, and impossible at squares.

### 1.2 Independent finite replay (reviewer-written engine; cross-lab second engine)
I used a different enumeration throughout. Terminals come from the Type II parametrization (all `j,k` with `jk≤p/2`, `g|j+k`,
coprime splits `D=il`), asserted equal to a direct search over `s,u,t` for det-1 atoms. Det-5 atoms come from a direct
`t`-loop, with no divisor shortcut, using the bound `d≤s+u+G` re-derived from `dtv=G+st+uv≤tv(G+s+u)`. Partners use
genuine 2×2 integer matrices `N=−Y⁻¹M`, `N=−MY⁻¹` for `Y∈{W,W⁻¹}`, then check integrality and row/column ties. Run with
`ulimit -v 800000`, about 14 s, one process. Output:

| p | terminals | det-5 atoms | pivotable | χ(A)=−1 |
|---|---|---|---|---|
| 409 | 20 | 20 | 12 | 10 |
| 577 | 24 | 28 | 22 | 14 |
| 2521 | 10 | 24 | **0** | 12 |
| 3361 | 8 | 28 | 8 | 14 |
| 5569 | 50 | 50 | 16 | 20 |
| 33601 | 80 | 88 | 40 | 54 |

These match the note and the author script. The script itself was replayed in 0.5 s and gives identical output. The UNWIND
example `[11,1;1,12219]` at 33601 is a det-5 atom with no partner. `[111,14;7,8903]` is a terminal at 2521. All Type II
denominators `Djk,pgDj,pgDk` of every terminal at 409–5569 give exactly `4/p`.

### 1.3 Identity checks on every actual hit
At `p∈{409,577,3361,5569,33601}` and `r∈{5,9,13}` I normalized every hit to `M'=[A,f;h,B]=−W'N'` as in §3 and asserted the
following: `τ≡f (T)`; in the column case `|τ|≤|T−f|`; in the row case `Am+(bf/T)n=r−fh/(TV)`, `r=f/T+Hm=h/V+Kn`, both
congruences (3), and both identities (4). There were 504 hits and no failure: 94 L-row, 404 R-column, 4 R-both, 2 L-both. No
inverse-orientation hit occurred, which is consistent with the row-case exclusion of negative `f,h`. §2 forward transfer
(`W N=−M`, `dτ−u=−U`, `dν−s=−S`) passed on 54 synthetic second-factorization instances at 272329, 33601, 2521, 1009 and the
composite 4545. The §2 converse (`t−τ=rT`, `v−ν=rV`, `X=x`, `Y=y`) passed on all 106 same-`s,u` left row pivots at
`r≤17` on the panel.

### 1.4 Not independently checked
* z79 `ANALYTIC_PUSH` §2 (1) and UNWIND §12.2 (Burgess/Weil/ET discrepancy). I took them as cited. Both have prior Opus
  reviews (`data/z79/xreview/…`, `data/z120/xreview/REVIEW_UNWIND_OPUS.md`, §12 ACCEPT). I only checked that UNWIND's sites
  satisfy (2): `q=A∈[Z₀,2Z₀]`, `u=⌈pt/q⌉`, `r=1+4v(w−w₀)≍vqp^(−ρ)`, positive `s=vj`.
* No numeric test of §3–§4 in the asymptotic regime `A≍p^.49`, which is not feasible. The small-`p` hit statistics (for example
  22/28 at 577) are outside that regime and neither support nor contradict it.
* The F4 membership of 577, 3361 and 5569 in the 14 (★) zeros. 409 is the first (★) zero and 2521 a López-line zero, per
  FRONTIER.

## 2. Attempts to break the strongest claim (§4), and why they fail
1. *Missing orientation.* All four of `M=−WN, −NW, −W⁻¹N, −NW⁻¹` reduce to `M'=−W'N'` with `W'` a terminal: by `φ` for the
   right side and by `diag(1,−1)` for the inverse, and the terminal set is closed under both. Covered.
2. *Degenerate partner letters* (`τ=0` or `ν=0`). They give `|m|<1`, or `n=0`, which forces `|m|<1`. That costs `O(1)` per
   terminal by spacing. Covered.
3. *Column-tied partner with large letters.* `|τ|≤T+|f|` puts `B` in an interval of length `≤2+2p^η`, which holds `O(1)`
   launches. Covered.
4. *Multiplier zero, or a zero right side in (4).* Both multipliers are odd, and `A−H≠0` because `H=o(A)`, so the divisor
   step is legitimate.
5. *Exponent arithmetic.* Re-derived. The margin `.489−.48803` absorbs `p^ε`. The comparison `.489<.48988` holds. This is
   genuinely tight (a saving of `p^(−0.00088)`) but correct.
6. *Is the comparison set right?* The UNWIND supply is a subset of (2) at the same `(t,v)`, with distinct `u`, hence distinct
   `B`. Correct.

## 3. Required fixes (form; none changes a conclusion)
1. **§0 Result and the §4 Theorem.** Quantify "power-saving fraction". Say that at most `p^.489` of the `≫p^.48988` UNWIND
   launches can pivot, a fraction `≤p^(−0.00088)`, per prescribed `(t,v)`. Say that the upper bound covers all launches (2),
   not only UNWIND's. As written, "all but a power-saving fraction" hides how thin the margin is.
2. **§3, line "H=o(A) and K=o(B) from (3)".** `K=o(B)` needs (3) together with `|n|≍AL/B` (so that
   `|K|≪(r+p^η)B/A=o(B)`), not (3) alone. Add the clause.
3. **§5 label and §0 Label.** With this cross-lab second engine (§1.2), relabel the §5 finite statements CERTIFIED: exact,
   two engines, coverage the six primes listed. Alternatively keep EVIDENCE and cite this review.
4. **§0 Review line.** Point to this file.

Optional:
* (5) holds with `p^(.235+1.5η)`.
* Expand the one-line `c=±1` primitivity argument in §1 as in §1.1 above.
* In §0 Result, "misses every positive defect-five start at 2521" should carry "(finite, §5)" inline, so the PROVED label is
  not read as covering it.

## 4. Assessment of significance
The §2 transfer lemmas are correct, but none of them produces new coverage. The note concedes this for the triangular
example, and the deep case shows that the same-`s,u` transfer never fires on UNWIND's supply. §4 is a correct but marginal
incidence bound. It shows that a single two-atom determinant-one pivot cannot be a *generic* descent step from the UNWIND
supply. It says nothing about existence at one start, about longer words or defect-changing descents, or about Type I exits.
The note's gap paragraph states this correctly. The 2521 failure is the more vivid fact: there, no det-5 start pivots in any
orientation, although Type II holds at 2521 (10 terminals). So the one-step pivot is not a complete descent even at a prime
where ES is easy. Triage BARRIER-SCOPED / METHOD-CX is right.

## Appendix: core of the reviewer engine (replay `ulimit -v 800000; timeout 900 uv run --offline --no-project python -B indep.py`)
```python
from math import gcd, isqrt
def terminals_typeII(p):
    out=set(); j=1
    while 2*j<=p:
        k=1
        while 2*j*k<=p:
            s=j+k
            for g in range(1,s+1):
                if s%g: continue
                e=s//g
                if (p+e)%(4*j*k): continue
                D=(p+e)//(4*j*k)
                for i in range(1,D+1):
                    if D%i or gcd(i,D//i)!=1: continue
                    l=D//i; a,b=4*g*D*j-1,4*g*D*k-1
                    assert a*b-4*p*g*i*g*l==1; out.add((a,g*i,g*l,b))
            k+=1
        j+=1
    return out
def atoms(p,r):
    G=(r-1)//4; out=set(); s=1
    while 4*s-1<=p+G+s:
        u=p//(4*s)+1
        while True:
            d=4*s*u-p
            if d>s+u+G: break
            n=s*u+G*d; t=1
            while d*t-u<=n:
                x=d*t-u
                if x>=1 and (G+s*t)%x==0:
                    v=(G+s*t)//x; A,B=4*s*t-1,4*u*v-1
                    if A*B-4*p*t*v==r: out.add((A,t,v,B))
                t+=1
            u+=1
        s+=1
    return out
mat=lambda p,w:((w[0],2*w[1]),(2*p*w[2],w[3]))
mul=lambda X,Y:tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
neg=lambda X:tuple(tuple(-x for x in r) for r in X)
inv1=lambda X:((X[1][1],-X[0][1]),(-X[1][0],X[0][0]))
def is_atom(p,X):
    (C,e2),(f2p,F)=X
    if e2%2 or f2p%(2*p): return False
    tau,nu=e2//2,f2p//(2*p)
    tie=lambda c,z: c==-1 if z==0 else (c+1)%(4*abs(z))==0
    return (tie(C,tau) and tie(F,nu)) or (tie(C,nu) and tie(F,tau))
def pays(p,m,terms):
    M=mat(p,m)
    return any(is_atom(p,N) for w in terms for Y in (mat(p,w),inv1(mat(p,w)))
               for N in (neg(mul(inv1(Y),M)),neg(mul(M,inv1(Y)))))
# main: assert terminals_typeII(p)==atoms(p,1); count [m for m in atoms(p,5) if pays(p,m,T)]
```
