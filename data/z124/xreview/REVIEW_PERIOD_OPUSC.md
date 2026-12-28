# REVIEW_PERIOD_OPUSC — hostile cross-lab review of PERIOD §§7–8 (second round)

Reviewer: Opus 5.5 (Claude). Author: Astra (GPT). Object: `notes/z124/PERIOD.md` at `70eee92c1`; supplement S1 covers the updated pin `798b001a1` (**final verdict there: ACCEPT**).
**Scope of the review:** only the second-round contribution in `3bb6bda41..70eee92c1`: the §0 "Second result" and Label edit, and §§7–8 (cut theorem (6), gluing, run rules, parity (8), parabolic cases, mixed five-run case, short case, (9), Remaining gap). §§1–6 are taken as stated (separate reports); here only their interface with §§7–8 is checked, and there is very little of it. Upstream inputs (EISEN 5.1 parity/(5), EISEN 6.1 and (7), TWIST §1 generation) are taken as stated, not re-audited.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw. Theorem (6) is correct as stated: I checked every deduction in §§7–8 by hand and replayed it exhaustively on a finite family (below). The fixes are about completeness of one lemma and about scope/§0 form. Proposed triage of §§7–8: **METHOD-CX / BARRIER-SCOPED**, at most one FRONTIER §6 line. No STATUS delta.

## 1. What is claimed, in one sentence

Take all silent (ν=0) signed three-run pairs `X=[u,v,w]`, `Z=[s,t,z]` (normalized tapes, `H₀X=ZH₀`) and all simultaneous parabolics. A *cut* is any pair of independent letter prefixes `(P,Q)` of one such loop, labelled by the exact matrix `M=Q⁻¹H₀P`. Then two cuts with equal M have `ν(P₁P₂⁻¹)=0`. Hence any closed concatenation of pieces of these loops switched at equal M has zero period.

The §0 wording ("partial products … switched at exact two-tape cuts") matches this, though "partial products" should say "products of pieces between cuts" (F3).

## 2. Line-by-line checks (all by hand; all PASS unless noted)

**Gluing paragraph.** Equal M gives `H₀(P₁P₂⁻¹)H₀⁻¹=Q₁Q₂⁻¹` exactly, so `U∈Θ` and its second tape is `V=Q₁Q₂⁻¹`. A sequence of pieces `P_start⁻¹P_end` telescopes into differences at the switches. The final return to M=H₀ pairs with the empty base cut. The full loop is itself a cut with M=H₀, so wrap-around is covered. PASS. Exact versus projective M makes no difference: with diagonal-1-mod-4 lifts, `H₀UH₀⁻¹=−QQ′⁻¹` is impossible mod 4. The note may say this (optional).

**Run rules (7).** I derived `4us−p=u/t+s/v` from `t(p−4us)=−(u+w)` and `w/t=s/v`. I also checked the right-endpoint analogue `4wz−p=w/t+z/v` used in §8 ("reversal"). All of (7) is invariant under reflecting all six exponents, which the §8 notation needs: the reflected pair is the conjugate by diag(1,−1), which sends H₀ to −H₀. The rules `sgn s=sgn u` and `sgn z=sgn w=sgn(uvt)` hold, and silence means the sign sum of u,v,w,t is zero. PASS.

**General signed run count.** This is the formula `4ν(U)=Σ_U+Σ_V`, omitting end B-runs on U and end A-runs on V. *Gap in exposition (F1).* LOAN §3 and EISEN 6.1 state it only for their specific shapes. §7 asserts it for arbitrary reduced signed words, with the one-phrase justification "by the Φ product law". The missing step is a dominance lemma. For a reduced word with all exponents nonzero, `|d/c|<1` after an A-run and `|d/c|>1` (or `c=0`) after a B-run. Appending `A^m` after a B-run `B^k` therefore has product-law correction `+3 sgn k`. An initial B-run has `c=0` and so contributes 0. The `−` in `12ν=(Φ+2e)f−(Φ+2e)g` and `JAJ=B⁻¹`, `JBJ=A⁻¹` convert Y's interior B-runs into V's interior A-runs with the sign restored. I proved this by hand, and it is true. I also checked it numerically against an independent exact Rademacher/Dedekind-sum evaluation of EISEN (5) on 1200 random reduced words in Θ, with up to 9 runs and mixed signs, at p=13, 29, 37. All agree, as does `(−1)^ν=χ(d)`. The lemma should still be written into the note, since every case bound in §8 rests on it.

**Parity (8).** `d(P₁)≡d(U)d(P₂)` holds because `U₂₁≡0`. The same holds for V, and `χ(V₂₂)=χ(U₁₁)=χ(U₂₂)`. A prefix of 0 or 1 runs has `d=1`. Appending A does not change `d`, so a three-run prefix (even partial in run 3) has `d=d(X)`, which has `χ=+1` by silence. On Z, `d(Z)=X₁₁` has the same character. PASS. *Caveat (F2, optional):* a two-run prefix can have `d(P)≡0 mod p`, in which case (8) says nothing. I checked every use (parabolic d=1; both P three-run; both Q ≤1 run; an empty prefix). In each, one side is a known unit, so no use is affected. One clause in the note would close this off.

**Parabolic cases (end of §7).** Both parabolic types satisfy `H₀XH₀⁻¹=Z` (checked). An odd period against a parabolic forces two-run prefixes on both tapes. The B-merge then leaves two runs with a diagonal entry 1. For `(A^{pj},B^{−j})` this is `V₁₁=U₂₂=1`; for `(B^j,A^{−pj})` it is `U₁₁=1`. So the parity is even, the count is ≤6 (the note says ≤7, which is loose but fine), and ν=0. Two parabolics: trivial. PASS.

**Mixed five-run case.** I checked each step:
* Complements use the inverse loop, which is in the family, with the same M (`Q⁻¹H₀P=TH₀S⁻¹`) and `ν(X₁⁻¹UX₂)=ν(U)`.
* Run-length bookkeeping: more than 3 runs requires prefix lengths {3,2} or {3,3}. The complement-length correspondences are 2↔{1,2} and 3↔{0,1}.
* Neither comparison short forces the pattern "U>3 here, V>3 in the complement", hence original Q lengths ≤2 with one ≤1.
* V-count ≤1, U-count ≤5, |4ν|≤6.
* The P lengths {3,3} or Q lengths both ≤1 sub-cases are even by (8).
* In the (3,2)/(2,≤1) and (3,2)/(≤1,2) sub-cases, the sign sums are `0+(−v₂−u₂)` and `(±1)+(±1)` respectively. In both, `|4ν|≤2`, so ν=0.

The partition into cases is complete. PASS.

**Short case and (9).** These steps hold:
* A ≤3-run product of two A-leading prefixes has shape ABA, AB, BA or A. A leading B needs an empty or fully cancelled side. So `|Σ_V|≤1`, and ν≠0 forces U to be a constant-sign ABA. Its diagonals differ from 1, so V is ABA too, and after inversion the pair is positive (EISEN 6.1, or directly from the sign rules).
* No prefix is empty, by (8), including the case `P₁=∅` via `1≡d(U)d(P₂)`.
* (9) holds in all three sub-cases (both v's present, so `w₁+w₂=0`; only v₁; only v₂, symmetric). In the one-sided case, silence gives `w̄₁<0`.
* The final inequality: `g(x)=(4a_i−1/b)x−p` is increasing, `g(c_i)>0` and `s̄_i≥c_i` together give `s̄_i/b<s̄_i/v_i`, so `v_i<b`. This forces both v's positive. Symmetrically (`t_i<d` from `ū_i≥a_i`) both t's are positive. Then u, v, t are all positive in one pair, contradicting silence.

I redid the tape-exchanged inequality explicitly; it is symmetric as claimed. PASS.

**Portal remark.** `([u,−2s,u],[s,−2u,s])` with `4us=p−1` satisfies (7) and is silent. At p=13, u=1, s=3, the prefix cut `(AB⁻³, A³B⁻¹)` has `M=[0,13;1,0]`, the Δ′-type state (hand computation). PASS.

## 3. Independent replay (EVIDENCE, one engine, mine; not the lane's)

The engine is my own exact-integer code (appendix). It computes ν **from EISEN (5) via Rademacher Φ and Dedekind sums**, not from the run count under test, and checks `12 | 12ν`, `H₀U=VH₀` and `(−1)^ν=χ`. The family of signed three-run pairs is enumerated completely through the bounds `4|us|−|u|−|s|≤p` and `w=kt−u | su`. A brute-force box `|u|,|v|,|w|≤3p` reproduces the same sets at p=13, 17, 29 (24, 38, 48 pairs).

* **(6), all cuts:** p ∈ {13,17,29,37,41,53} with parabolics |j|≤2, and p ∈ {61,73,89,97,101} with |j|≤1. Every letter-prefix pair of every silent loop is included, from 1.5k to 215k cuts per prime, with up to 182k equal-M comparisons per prime. **Zero nonzero periods.**
* **Non-vacuity:** there are 147–1465 non-base M-classes that contain cuts from two loops not inverse to each other (p ≤ 53), so the theorem has many genuine collisions to control.
* **Teeth / negative control:** at the same primes I added the non-silent pairs, which exist at all tested primes, so II holds at each. This gives 254–3052 nonzero comparisons per prime, so the replay can detect failure. These failures are trivial (the loud loop itself), which is why silence is a real hypothesis.
* **Not covered:** |j|>2, primes >101, and primes where II fails (none in range). The proof covers these uniformly. Runtime is about 7 s for the largest batch, under `ulimit -v 1000000`.

## 4. Substance: how much does §§7–8 buy? (debate)

* **Strength.** The cut notion is a *superset* of geometric splicing: the prefixes are independent, with no retiming feasibility, and M is the SPLICE/LOAN relative state. So the no-go is stronger than "no physical splice of these legs pays". The non-trivial content is the short-case inequality. That inequality excludes a comparison equal to a genuine positive II pair, even at primes where such pairs exist. The replay confirms this at primes that do have II.
* **Weakness (why this is only METHOD-CX).** Every comparison here is short: at most 5 runs on one tape and at most 3 on the other. So |ν|≤1 is automatic, and the proof is a finite case analysis on single elementary legs. TWIST's actual generation of H produces *nested* products, and portal excursions whose pieces straddle several generators, are based at Δ′, or are matched on one tape only. All of these are explicitly excluded in "Remaining gap". The obstruction a proof would have to beat lives exactly there (cf. §6, "decomposition of an ambient period"). The result therefore rules out one cheap splicing route. It says nothing about the period on the normal closure in §6 or about any eventual-ES question. The note's own scoping in "Remaining gap" is honest, but §0 does not repeat it (F3).
* **Possible over-reading.** The heading "across the collection of tilts" and §0's "entire collection" could suggest a statement about all of H, or about all tilted groups. The statement concerns only pieces of individual *elementary generators*. This should be said in §0.

## 5. Required fixes (by location)

* **F1 (§7, "Run rules", required).** Add the dominance lemma: after an A-run `|d/c|<1`, after a B-run `|d/c|>1` or `c=0`, so the Φ-correction at a B→A junction is `+3·sgn(B-run)`. Also add the J-conjugation step for the V tape. Alternatively cite a place where the general signed count is proved; LOAN §3 and EISEN 6.1 prove only special shapes. The statement is true (hand proof, 1200-word numeric check).
* **F2 (§7, (8), optional but recommended).** State that (8) is a congruence, with characters multiplying only when one prefix diagonal is a unit, and that every use has `d=1` or a full-tape d on one side.
* **F3 (§0, required).** Extend Scope to §§7–8:
  * the result holds at every p≡1 (4), whatever the II status;
  * the cuts are single-leg pieces of elementary loops at one base, with exact M;
  * it does not cover multi-leg or straddling pieces, Δ′-based loops, or one-tape matching;
  * it says nothing about TWIST's nested generation or §6's normal closure.

  Reword "partial products of the entire collection" to "products of pieces of individual elementary loops, switched at equal exact cut labels". Add EISEN §6 (7) to the Label inputs. Give the §§7–8 triage explicitly as METHOD-CX / BARRIER-SCOPED (the current Triage line is about §§1–5).
* **F4 (§7 parabolic paragraph, cosmetic).** The count bound "at most seven" can be "at most six". Either works.
* **F5 (screens table, cosmetic).** One line saying that F1–F4 are moot for §§7–8, a vanishing statement valid at every p≡1 (4) with no II input. Or simply mark the table as §§1–5.

## 6. Coverage pin

Checked by hand: every sentence of §§7–8 and the §0 lines changed in `3bb6bda41..70eee92c1`. Checked numerically: (6) on the complete silent family at 11 primes ≤101; the general signed count on 1200 random Θ-words; pair enumeration against brute force at 3 primes.

Not checked:
* EISEN 5.1/6.1, TWIST generation, and the "Remaining gap" assertion that larger systems would need period control. The last is a heuristic remark, not a claim.
* Whether the TWIST generators at a tilt D are all elementary loops of this family, beyond the evident inclusion of signed three-run pairs and parabolics. Portal loops are excluded by the note itself.
* §§1–6.
* No Lean.

## S1. Supplement: author pin `798b001a1` (diff `70eee92c1..798b001a1`)

**Final verdict on `798b001a1` (§§7–8 and the related §0 lines): ACCEPT.** The original review above concerns `70eee92c1` and its verdict there stands (ACCEPT-WITH-FIXES). The new pin fixes all five findings. No new issue blocks acceptance.

The audit was scoped as instructed: the §7 signed-run proof, plus the edits answering F1–F5 in §0 and §7. The diff also changes §§1, 3, 4, 5 and 6 (the head-test union, `K≥1/5`, the 2521 relabelling, the distinct-primes count, and "within Θ"). Those changes answer the other review (REVIEW_PERIOD_OPUS) and were **not** audited here.

**F1, the general signed run count, now proved in §7: PASS.** I checked each step by hand:
* **Product law.** `Ω=(Φ+2e)/3` satisfies `Ω(WT)=Ω(W)+Ω(T)−sgn(c_W c_T c_WT)`. This is the EISEN Φ law divided by 3, with e additive.
* **Single runs.** `Ω(B^k)=0` because `Φ(B^k)=b/d=−2k`. Writing `A^m=S B^m S⁻¹` and applying the Φ law twice gives `Φ(A^m)=−2m+3 sgn m`:
  * `Φ(B^mS⁻¹)=−2m`, since `c_{B^m}=0`;
  * the second correction has sign `sgn(1·(−1)·2m)=−sgn m`, so it contributes `+3 sgn m`.
  * This matches my earlier direct Dedekind-sum value `3 sgn u−2u`. Also `Φ(S)=Φ(S⁻¹)=0` holds.
* **Bottom-row updates.** An A-run sends `(c,d)` to `(c+2md,d)` and a B-run sends it to `(c,d−2kc)`. These are right multiplications by `[1,0;2m,1]` and `[1,−2k;0,1]`.
* **Dominance.** By induction from `(0,1)`, `|c|>|d|` after an A-run and `|d|>|c|` after a B-run. The step is `|c+2md|≥2|d|−|c|>|d|`, and symmetrically for B. An initial B leaves `(0,1)` unchanged.
* **Corrections.** Appending a B-run gives none, because `c_T=0`. Appending `A^m` after a non-initial `B^k` gives `sgn d=−sgn(kc)` and `sgn(c+2md)=sgn(md)`, so the correction is `−sgn(c·m·md)=−sgn(cd)=sgn k`. If the B-run was initial, `c=0` and there is no correction.

  So each interior B-run is counted once with its sign, outer B-runs are never counted, and each A-run is counted through `Ω(A^m)=sgn m`.
* **Second tape.** `4ν=Ω(U)−Ω(JVJ)` is EISEN (5) divided by 3. `JAJ=B⁻¹` and `JBJ=A⁻¹` hold exactly, with no lift sign issue because the diagonals are 1 mod 4. So V's interior runs re-enter with their own signs, and V's outer A-runs are omitted. This agrees with my independent numerical check (1200 Θ-words, §2–3 above).

**F2, units in (8): PASS.** The added sentence states the unit condition correctly. My earlier check that every use has `d=1` or a full-tape d on one side is unchanged.

**F3, §0: PASS.**
* The second result is reworded to "pieces of individual … loops, switched at equal exact two-tape cut labels".
* The label now cites EISEN (5),(7), and the count proof is located in §7.
* The scope covers all `p≡1 (4)`, single-leg pieces at Δ, and the exclusions: straddling cuts, Δ′ loops, one-tape matching, TWIST nested generation and the §6 closure.
* The triage is split, with METHOD-CX / BARRIER-SCOPED for §§7–8, and the Review line cites this report correctly.

**F4: PASS.** The bound is now "at most six", with the right reason: a four-run alternating word has one omitted end on either tape.

**F5: PASS.** The screens table is now marked "(§§1–5)".

**Residual nits (optional, do not affect the verdict):**
* The §7 heading "A partial product test across the collection of tilts" still reads broader than §0's scoped wording. "…of single elementary legs at a common base" would match.
* The screens label "§§1–5" leaves §6 unmentioned. §6 makes no new claim, so this is harmless.

**Coverage for S1:** hand audit of the §7 proof and the F1–F5 edits only. Nothing new was replayed, because the earlier count and cut replays already cover the statement now proved. §§1–6 changes and upstream inputs were not audited.

## Appendix: replay scripts (copied verbatim from `/tmp/opusc/`, not committed separately)

Replay: `cd /tmp/opusc; ulimit -v 1000000; timeout 90 uv run --offline --no-project python cutenum.py 2 13 17 29 37 41 53; … cutenum.py 1 61 73 89 97 101; … stats.py 2 13 17 29 37 41 53; … count.py`.

### `cuts.py`
```python
# Independent replay of PERIOD (6): exact two-tape cuts with equal M have zero theta period.
import sys, random
from fractions import Fraction as Fr
def mul(X,Y):
    return (X[0]*Y[0]+X[1]*Y[2], X[0]*Y[1]+X[1]*Y[3], X[2]*Y[0]+X[3]*Y[2], X[2]*Y[1]+X[3]*Y[3])
def inv(X): return (X[3],-X[1],-X[2],X[0])
I=(1,0,0,1)
def Ap(n): return (1,0,2*n,1)
def Bp(n): return (1,-2*n,0,1)
def ded(h,k):  # Dedekind sum s(h,k), k>0
    h%=k
    if h==0: return Fr(0)
    # reciprocity
    return Fr(-1,4)+Fr(h*h+k*k+1,12*h*k)-ded(k,h)
def Phi(M):
    a,b,c,d=M
    if c==0: return Fr(b,d)
    sg=1 if c>0 else -1
    return Fr(a+d,c)-12*sg*ded(d,abs(c))
def word_e(w): return sum(n for _,n in w)
def wmat(w):
    M=I
    for L,n in w: M=mul(M, Ap(n) if L=='A' else Bp(n))
    return M
def reduce(w):
    out=[]
    for L,n in w:
        if n==0: continue
        if out and out[-1][0]==L:
            m=out[-1][1]+n; out.pop()
            if m: out.append((L,m))
        else: out.append((L,n))
    return out
def winv(w): return [(L,-n) for L,n in reversed(w)]
def nu(p,Uw):
    # 12 nu = (Phi+2e)(U) - (Phi+2e)(Y), Y = Delta U Delta^-1 with its word from J Y J = V
    U=wmat(Uw); a,b,c,d=U
    assert c%p==0
    Y=(a,p*b,c//p,d)
    # word of Y via reduction in Gamma(2): Y = J V J, V word = swap/invert. compute Y word directly by Euclid
    Yw=decomp(Y)
    v=(Phi(U)+2*word_e(Uw))-(Phi(Y)+2*word_e(Yw))
    assert v.denominator==1 and v.numerator%12==0, v
    return v.numerator//12
def decomp(M):
    # write M (diag 1 mod 4 lift in Gamma(2)) as A,B word; reduce first column
    a,b,c,d=M; w=[]
    X=M
    while X[2]!=0:
        a,b,c,d=X
        if abs(a)>abs(c):
            # left-multiply by B^n: B^n X has a-2n c
            n=round(Fr(a,2*c)); 
            if n==0: raise Exception
            X=mul(Bp(n),X); w.append(('B',-n))
        else:
            n=round(Fr(c,2*a)); X=mul(Ap(-n),X); w.append(('A',n))
    a,b,c,d=X
    if a==-1: X=tuple(-x for x in X)  # projective
    assert X[0]==1 and X[3]==1
    w.append(('B',-X[1]//2))
    # M = (product of w in order)
    res=reduce(w)
    assert wmat(res) in (M, tuple(-x for x in M))
    return res
```

### `cutenum.py`
```python
import sys
from cuts import *
def divisors(n):
    n=abs(n); r=[]
    i=1
    while i*i<=n:
        if n%i==0: r+= [i,n//i]
        i+=1
    return sorted(set(r))
def pairs(p):
    out=set()
    B=p+2
    for u in range(-B,B+1):
        for s in range(-B,B+1):
            if u==0 or s==0 or u*s<0: continue
            if 4*abs(u*s)-abs(u)-abs(s)>p: continue
            k=4*u*s-p
            for dd in divisors(s*u):
                for de in (dd,-dd):
                    if (de+u)%k: continue
                    t=(de+u)//k
                    if t==0 or (t*s)%de: continue
                    v=t*s//de; w=de
                    if v==0 or (u*v)%t: continue
                    z=u*v//t
                    if z==0: continue
                    assert v*w==t*s and v*u==t*z and p*t==4*u*v*w-u-w
                    X=wmat([('A',u),('B',v),('A',w)]); Z=wmat([('A',s),('B',t),('A',z)])
                    H0=(0,1,p,0)
                    assert mul(H0,X)==mul(Z,H0)
                    out.add((u,v,w,s,t,z))
    return sorted(out)
def prefixes(w):
    res=[[]]
    cur=[]
    for L,n in w:
        sg=1 if n>0 else -1
        for k in range(1,abs(n)+1):
            res.append(cur+[(L,sg*k)])
        cur=cur+[(L,n)]
    return res
def run(p,J):
    H0=(0,1,p,0)
    prs=pairs(p)
    sil=[x for x in prs if sum(1 if y>0 else -1 for y in (x[0],x[1],x[2],x[4]))==0]
    loud=[x for x in prs if x not in sil]
    loops=[]
    for (u,v,w,s,t,z) in sil:
        loops.append(('3', (u,v,w,s,t,z), [('A',u),('B',v),('A',w)], [('A',s),('B',t),('A',z)]))
    for j in range(-J,J+1):
        if j==0: continue
        loops.append(('pA',j,[('A',p*j)],[('B',-j)]))
        loops.append(('pB',j,[('B',j)],[('A',-p*j)]))
    classes={}
    ncuts=0
    for li,(kind,par,Xw,Zw) in enumerate(loops):
        Qs=[(q,inv(wmat(q))) for q in prefixes(Zw)]
        for P in prefixes(Xw):
            HP=mul(H0,wmat(P))
            for q,Qi in Qs:
                M=mul(Qi,HP)
                classes.setdefault(M,[]).append((li,P,q)); ncuts+=1
    # check
    nontriv=0; checked=0; maxloops=0
    for M,cl in classes.items():
        if len(cl)<2: continue
        ref=cl[0]
        lset=set(c[0] for c in cl)
        if len(lset)>1: nontriv+=1
        maxloops=max(maxloops,len(lset))
        for c in cl[1:]:
            Uw=reduce(c[1]+winv(ref[1]))
            n=nu(p,Uw) if Uw else 0
            # also second tape consistency
            Vm=mul(wmat(c[2]),inv(wmat(ref[2])))
            Um=wmat(Uw)
            assert mul(H0,Um)==mul(Vm,H0)
            checked+=1
            if n!=0:
                print('COUNTEREXAMPLE',p,M,c,ref,n); 
    # negative control: loud pairs' full loops vs base
    lv=[]
    for x in loud[:3]:
        lv.append(nu(p,[('A',x[0]),('B',x[1]),('A',x[2])]))
    print(f'p={p} silent={len(sil)} loud={len(loud)} loops={len(loops)} cuts={ncuts} classes>=2: {sum(1 for c in classes.values() if len(c)>1)} multi-loop classes={nontriv} max loops/class={maxloops} comparisons={checked} loud nu sample={lv}')
if __name__=='__main__':
    J=int(sys.argv[1])
    for p in map(int,sys.argv[2:]): run(p,J)
```

### `stats.py`
```python
import sys
from cutenum import *
def run2(p,J,include_loud):
    H0=(0,1,p,0)
    prs=pairs(p)
    sgn=lambda x: sum(1 if y>0 else -1 for y in (x[0],x[1],x[2],x[4]))
    fam=[x for x in prs if include_loud or sgn(x)==0]
    loops=[]
    for x in fam:
        u,v,w,s,t,z=x
        loops.append((x,[('A',u),('B',v),('A',w)],[('A',s),('B',t),('A',z)]))
    for j in range(-J,J+1):
        if j: loops+= [(('pA',j),[('A',p*j)],[('B',-j)]),(('pB',j),[('B',j)],[('A',-p*j)])]
    def invkey(k):
        if k[0] in('pA','pB'): return (k[0],-k[1])
        u,v,w,s,t,z=k; return (-w,-v,-u,-z,-t,-s)
    classes={}
    for li,(key,Xw,Zw) in enumerate(loops):
        Qs=[(q,inv(wmat(q))) for q in prefixes(Zw)]
        for P in prefixes(Xw):
            HP=mul(H0,wmat(P))
            for q,Qi in Qs:
                classes.setdefault(mul(Qi,HP),[]).append((li,P,q))
    nontriv=0; nz=0; nzex=None; odd_d=0
    for M,cl in classes.items():
        if M==H0: continue
        keys=set(loops[c[0]][0] for c in cl)
        # nontrivial: two loops not mutually inverse
        ks=list(keys)
        if not any(ks[i]!=invkey(ks[j]) for i in range(len(ks)) for j in range(i+1,len(ks))): continue
        nontriv+=1
        ref=cl[0]
        for c in cl[1:]:
            Uw=reduce(c[1]+winv(ref[1]))
            n=nu(p,Uw) if Uw else 0
            if n: 
                nz+=1
                if nzex is None: nzex=(loops[c[0]][0],c[1],c[2],loops[ref[0]][0],ref[1],ref[2],n)
    print(f'p={p} loud_incl={include_loud} nonbase multi-(non-inverse)-loop classes={nontriv} nonzero comparisons={nz} ex={nzex}')
for p in map(int,sys.argv[2:]):
    for inc in (False,True): run2(p,int(sys.argv[1]),inc)
```

### `count.py`
```python
from cuts import *
import random, sys
random.seed(7)
for p in (13,29,37):
    cnt=0
    while cnt<400:
        w=reduce([(random.choice('AB'),random.choice([-4,-3,-2,-1,1,2,3,5])) for _ in range(random.randint(1,9))])
        if not w: continue
        M=wmat(w)
        if M[2]%p: continue
        cnt+=1
        n=nu(p,w)
        Y=(M[0],p*M[1],M[2]//p,M[3])
        Vw=reduce([('B' if L=='A' else 'A',-k) for L,k in decomp(Y)])
        def c(w,omit): return sum((1 if k>0 else -1) for i,(L,k) in enumerate(w) if not (L==omit and i in (0,len(w)-1)))
        assert c(w,'B')+c(Vw,'A')==4*n,(w,n)
        assert (pow(M[3]%p,(p-1)//2,p)==1)==(n%2==0)
    print(p,'ok',cnt)
```
